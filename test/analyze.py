"""Looks at what the pretend Twitch received: contact sheets, which camera moment was on air when, sound, small video.

Usage: analyze.py <results folder> <work folder> <ffmpeg>
"""
import json
import os
import re
import subprocess
import sys
import traceback
from pathlib import Path

OUT, WORK, FFMPEG = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
STREAM = OUT / "twitch"
STREAM.mkdir(parents=True, exist_ok=True)
try:
    import numpy as np
    from PIL import Image, ImageDraw, ImageFont
except ImportError as problem:
    print("no numpy or Pillow:", problem)
    np = None
CELLS, BARCODE_RATE = 20, 10
# In these parts he chooses what viewers hear. In all others only the GoPro may be heard, and only when it is switched on
CHOSEN = os.environ.get("IMPACT_PART", "") in ("sound", "fans", "stage", "long", "phone")
known = {"events": [], "twitch": [], "camera": None}
if (WORK / "events.json").exists():
    known = json.loads((WORK / "events.json").read_text())


def ffmpeg(*arguments, timeout=400):
    done = subprocess.run([FFMPEG, "-hide_banner", "-nostdin", *[str(a) for a in arguments]], capture_output=True,
                          timeout=timeout)
    return done.stdout, done.stderr.decode("utf8", "replace")


def clock(seconds):
    sign = "-" if seconds < 0 else ""
    tenths = round(abs(seconds) * 10)
    return f"{sign}{tenths // 600}:{tenths % 600 / 10:04.1f}"


def font(size):
    return ImageFont.load_default(size=size)


def stream_events(zero):
    if zero is None:
        return []
    return [(e["time"] - zero, e["kind"], e["text"].split("\n")[0].split(" {")[0][:150]) for e in known["events"]]


def contact_sheets(video, name, zero):
    width, height, columns, rows = 384, 216, 5, 8
    raw, _ = ffmpeg("-v", "error", "-i", video, "-vf", f"fps=1:round=down,scale={width}:{height}", "-f", "rawvideo",
                    "-pix_fmt", "rgb24", "-")
    size = width * height * 3
    count = len(raw) // size
    taps = [(t, text.split("   [")[0]) for t, kind, text in stream_events(zero) if kind in ("tap", "camera")]
    for sheet in range((count + columns * rows - 1) // (columns * rows)):
        picture = Image.new("RGB", (columns * (width + 6) + 6, rows * (height + 30) + 6), (20, 22, 28))
        draw = ImageDraw.Draw(picture)
        for place in range(columns * rows):
            index = sheet * columns * rows + place
            if index >= count:
                break
            x, y = 6 + place % columns * (width + 6), 6 + place // columns * (height + 30)
            picture.paste(Image.frombytes("RGB", (width, height), raw[index * size:(index + 1) * size]), (x, y + 22))
            label = ", ".join(text for t, text in taps if index <= t < index + 1)
            draw.text((x, y + 1), f"{clock(index)[:-2]}  {label}"[:52], font=font(16),
                      fill=(255, 210, 90) if label else (220, 220, 220))
        picture.save(STREAM / f"{name}-sheet-{sheet + 1}.jpg", quality=80)
    print("contact sheet pictures:", count)


def camera_moments(video):
    """Reads the bar code in the pretend GoPro picture. One value per 0.1 s: camera time in seconds, or None."""
    raw, _ = ffmpeg("-v", "error", "-i", video, "-vf",
                    f"fps={BARCODE_RATE}:round=down,crop=iw*1280/1920:ih*40/1080:iw*320/1920:ih*900/1080,"
                    f"scale={CELLS * 4}:1:flags=area,format=gray", "-f", "rawvideo", "-")
    cells = np.frombuffer(raw, dtype=np.uint8)[:len(raw) // (CELLS * 4) * CELLS * 4].reshape(-1, CELLS, 4)
    cells = cells[:, :, 1:3].mean(axis=2)
    moments = []
    for row in cells:
        white, black = row[0], row[1]
        if white - black < 60:
            moments.append(None)
            continue
        level = (row - black) / (white - black)
        bits = [int(v > 0.5) for v in level]
        value, parity = int("".join(map(str, bits[2:18])), 2), sum(bits[2:18]) & 1
        clear = all(abs(v - 0.5) > 0.2 for v in level)
        moments.append(value / 30 if clear and bits[18] == parity and bits[19] == 1 - parity else None)
    return moments


def pieces(moments, zero):
    """Joins the values to pieces that run without a jump."""
    result = []
    for index, moment in enumerate(moments):
        t = index / BARCODE_RATE
        last = result[-1] if result else None
        if moment is None:
            if last and last["kind"] == "none":
                last["end"] = t
            else:
                result.append({"kind": "none", "start": t, "end": t})
            continue
        if last and last["kind"] != "none":
            moved, passed = moment - last["to"], t - last["end"]
            kind = "still" if abs(moved) < 0.02 else "run" if abs(moved - passed) < 0.25 else ""
            if kind and last["kind"] in (kind, "new"):
                last.update(kind=kind, end=t, to=moment)
                continue
        result.append({"kind": "new", "start": t, "end": t, "from": moment, "to": moment})
    result = [p for p in result if p["kind"] != "none" or p["end"] - p["start"] >= 0.2]
    running = [p for p in result if p["kind"] == "run"]
    if not running:
        return result, None
    # Live = the piece kind (difference between stream time and camera time) that is on air longest.
    lengths = {}
    first = running[0]["end"] - running[0]["to"]
    for piece in running:
        piece["late"] = piece["end"] - piece["to"]
        # The test film is 8 minutes long and starts again.
        while piece["late"] - first > 400:
            piece["late"] -= 480
        lengths[round(piece["late"])] = lengths.get(round(piece["late"]), 0) + piece["end"] - piece["start"]
    live = max(lengths, key=lengths.get)
    exact = sorted(p["late"] for p in running if abs(p["late"] - live) <= 1)
    live = exact[len(exact) // 2]
    for piece in running:
        piece["behind"] = piece["late"] - live
    return result, live


def describe(piece):
    if piece["kind"] == "none":
        return "no camera picture that can be read (screen, clip over it, away or zoom)"
    span = f"camera clock {clock(piece['from'])} to {clock(piece['to'])}"
    if piece["kind"] == "still":
        return f"STANDING STILL, {span}"
    if "behind" not in piece:
        return span
    if abs(piece["behind"]) < 0.8:
        return f"LIVE, {span}"
    return f"REPLAY from {piece['behind']:.1f} s before live, {span}"


def sound(video):
    """Level of the whole sound and of four tones, every 0.1 s, in dB."""
    raw, _ = ffmpeg("-v", "error", "-i", video, "-vn", "-ac", "1", "-ar", "16000", "-f", "s16le", "-")
    samples = np.frombuffer(raw[:len(raw) // 3200 * 3200], dtype=np.int16).reshape(-1, 1600) / 32768
    if len(samples) == 0:
        return {}
    levels = {"all": np.sqrt((samples ** 2).mean(axis=1))}
    time = np.arange(1600) / 16000
    for tone in (1000, 300, 600, 1700):
        levels[tone] = np.abs(samples @ np.exp(-2j * np.pi * tone * time)) * 2 / 1600 / np.sqrt(2)
    return {key: 20 * np.log10(np.maximum(value, 1e-5)) for key, value in levels.items()}


def times_above(levels, limit):
    result = []
    for index, level in enumerate(levels):
        if level > limit:
            if result and index - result[-1][1] <= 3:
                result[-1][1] = index
            else:
                result.append([index, index])
    return [(a / 10, (b + 1) / 10, float(max(levels[a:b + 1]))) for a, b in result]


def quieter(levels):
    """How much the GoPro sound (a beep every second) goes down while the BOOM tone plays, and when it is back."""
    boom, court = levels.get(1000, []), levels.get(600, [])
    lines = []
    for a, b, _ in times_above(boom, -40):
        if b - a < 0.8:
            continue
        i, j = int(a * 10), int(b * 10)
        before = [float(max(court[k:k + 10])) for k in range(i - 50, i - 9, 10) if k >= 0]
        after = [float(max(court[k:k + 10])) for k in range(j + 10, j + 50, 10) if k + 10 <= len(court)]
        if len(before) < 3 or len(after) < 3 or min(sorted(before)[1:]) < -50:
            continue  # court sound was off
        during, normal, later = float(max(court[i + 3:max(j - 1, i + 4)])), sorted(before)[len(before) // 2], sorted(after)[len(after) // 2]
        good = normal - during >= 5 and later > normal - 4
        lines.append(f"court sound around BOOM at {clock(a)}: {normal:.0f} dB before, {during:.0f} dB during, {later:.0f} dB after: "
                     + ("quieter and back" if good else "PROBLEM, not quieter or not back"))
    return lines or ["court sound around BOOM: nothing to compare"]


def freezes(video, zero):
    """When the whole picture stood still for 0.3 s or more, and how much in every turn with the new looks on and off."""
    _, text = ffmpeg("-i", video, "-an", "-vf", "scale=640:-2,freezedetect=n=0.0005:d=0.3", "-f", "null", "-")
    starts = [float(v) for v in re.findall(r"freeze_start: ([\d.]+)", text)]
    lengths = [float(v) for v in re.findall(r"freeze_duration: ([\d.]+)", text)]
    found = list(zip(starts, lengths))
    lines = [f"picture standing still for 0.3 s or more: {len(found)} times, {sum(l for _, l in found):.1f} s in all: "
             + ", ".join(f"{clock(a)} ({l:.1f} s)" for a, l in found[:60])]
    turns = [(t, text) for t, kind, text in stream_events(zero) if kind == "step" and "=== Looks " in text]
    for (a, title), (b, _) in zip(turns, turns[1:]):
        inside = [l for start, l in found if a <= start < b]
        lines.append(f"   {title[4:]}: {len(inside)} times, {sum(inside):.1f} s of {b - a:.0f} s")
    return lines


def looks(video, name, zero):
    """What viewers saw at the moments that the test marked."""
    count = 0
    for t, kind, text in stream_events(zero):
        if kind != "look" or t < 0:
            continue
        what = re.sub(r"[^\w-]+", "-", text.split("   [")[0].removeprefix("Look ")).strip("-")
        for part, late in (("a", 0.6), ("b", 1.8)):
            picture = STREAM / f"look-{what}-{part}.jpg"
            if not picture.exists():
                ffmpeg("-v", "error", "-y", "-ss", f"{t + late:.2f}", "-i", video, "-frames:v", "1", "-vf", "scale=1280:-2", "-q:v", "4", picture)
                count += picture.exists()
    print("looks:", count)


def graph(name, moments, levels, zero):
    seconds = max(len(moments) / BARCODE_RATE, len(levels.get("all", [])) / 10, 1)
    scale = max(4, min(8, 2000 / seconds))
    width = int(seconds * scale) + 100
    picture = Image.new("RGB", (width, 900), (255, 255, 255))
    draw = ImageDraw.Draw(picture)
    small, grey = font(15), (150, 150, 150)
    top = max([m for m in moments if m is not None], default=1)
    for t in range(0, int(seconds) + 1, 10):
        x = 60 + t * scale
        draw.line((x, 60, x, 880), fill=(232, 232, 232))
        draw.text((x - 10, 882), clock(t)[:-2], font=small, fill=grey)
    draw.text((60, 5), "Up: camera moment on air (a dip = replay, a gap = no camera picture). Down: sound in dB, black = all, "
                       "red = BOOM tone, blue = iPad microphone, green = GoPro sound, pink = the phone", font=small, fill=(0, 0, 0))
    for t, kind, text in stream_events(zero):
        if kind == "tap" and 0 <= t < seconds:
            x = 60 + t * scale
            draw.line((x, 60, x, 880), fill=(255, 200, 90))
            draw.text((x + 2, 28 + 15 * (int(t) // 2 % 2)), text.split(" ")[1].rstrip(":"), font=font(12), fill=(170, 100, 0))
    for index, moment in enumerate(moments):
        if moment is not None:
            x, y = 60 + index / BARCODE_RATE * scale, 500 - 430 * moment / top
            draw.rectangle((x - 1, y - 1, x + 1, y + 1), fill=(20, 40, 90))
    for db in range(-80, 1, 20):
        y = 540 - db * 4
        draw.line((60, y, width, y), fill=(232, 232, 232))
        draw.text((10, y - 8), f"{db}", font=small, fill=grey)
    for key, color in (("all", (0, 0, 0)), (600, (20, 150, 70)), (300, (40, 110, 230)), (1700, (225, 60, 190)), (1000, (220, 40, 50))):
        values = levels.get(key, [])
        points = [(60 + i / 10 * scale, 540 - max(-85.0, float(v)) * 4) for i, v in enumerate(values)]
        if len(points) > 1:
            draw.line(points, fill=color, width=1)
    picture.save(STREAM / f"{name}-graph.png")


def look_at(video, number):
    name = f"stream-{number}"
    zero = next((t["time"] for t in known["twitch"] if t["file"] == video.name), None)
    lines = [f"{video.name}: {video.stat().st_size / 1e6:.1f} MB"]
    _, text = ffmpeg("-i", video)
    lines += [l.strip() for l in text.splitlines() if "Stream #" in l or "Duration" in l]
    if np is not None:
        for job in (lambda: contact_sheets(video, name, zero), lambda: looks(video, name, zero)):
            try:
                job()
            except Exception:
                traceback.print_exc()
        moments, levels = [], {}
        try:
            moments = camera_moments(video)
            parts, live = pieces(moments, zero)
            rows = [(p["start"], f"{clock(p['start'])} to {clock(p['end'])}   {describe(p)}") for p in parts]
            rows += [(t, f"{clock(t)}              >> {text}") for t, kind, text in stream_events(zero)
                     if kind in ("tap", "camera", "step", "problem") and t > -5]
            title = [f"What viewers got, second by second, and what was tapped (>>). Times are stream times (about 0.5 s exact).",
                     "The big clock in the test picture is the camera clock, so a replay shows an older clock than live.", ""]
            (STREAM / f"{name}-what-was-on-air.txt").write_text("\n".join(title + [r[1] for r in sorted(rows)]) + "\n")
            replays = [p for p in parts if p.get("behind", 0) >= 0.8 and p["end"] - p["start"] > 1]
            lines.append(f"pieces older than live (replays): {len(replays)}")
            lines += [f"   {clock(p['start'])} to {clock(p['end'])}: {describe(p)}" for p in replays]
        except Exception:
            traceback.print_exc()
        try:
            levels = sound(video)
            for tone, title, limit in ((1000, "BOOM tone (1000 Hz)", -40),
                                       (300, f"iPad microphone (300 Hz, {'only while it is chosen' if CHOSEN else 'must never be there'})", -55),
                                       (1700, f"sound of the fans' phone (1700 Hz, {'only while it is chosen' if CHOSEN else 'must never be there'})", -50),
                                       (600, "GoPro sound (600 Hz, only while court sound is on)", -50)):
                found = times_above(levels.get(tone, []), limit)
                lines.append(f"{title}: " + ("; ".join(f"{clock(a)} to {clock(b)} at {db:.0f} dB" for a, b, db in found) or "never"))
            lines += quieter(levels)
            for start, end, _ in times_above(levels.get(1000, []), -40)[:4]:
                _, text = ffmpeg("-ss", max(0, start - 1), "-t", end - start + 2, "-i", video, "-vn", "-af", "volumedetect",
                                 "-f", "null", "-")
                lines.append(f"volumedetect {clock(start - 1)} to {clock(end + 1)}: " + ", ".join(re.findall(r"(?:mean|max)_volume: \S+ dB", text)))
        except Exception:
            traceback.print_exc()
        try:
            graph(name, moments, levels, zero)
        except Exception:
            traceback.print_exc()
    else:
        ffmpeg("-v", "error", "-y", "-i", video, "-vf", "fps=1,scale=384:-2,tile=5x8", STREAM / f"{name}-sheet-%d.jpg")
    try:
        lines += freezes(video, zero)
    except Exception:
        traceback.print_exc()
    _, text = ffmpeg("-i", video, "-vn", "-af", "volumedetect", "-f", "null", "-")
    lines.append("volumedetect whole stream: " + ", ".join(re.findall(r"(?:mean|max)_volume: \S+ dB", text)))
    # small copy, under 20 MB
    match = re.search(r"Duration: (\d+):(\d+):([\d.]+)", ffmpeg("-i", video)[1])
    seconds = int(match[1]) * 3600 + int(match[2]) * 60 + float(match[3]) if match else 0
    if seconds <= 0:
        copy = WORK / f"fixed-{number}.mkv"
        _, text = ffmpeg("-y", "-i", video, "-c", "copy", copy)
        times = re.findall(r"time=(\d+):(\d+):([\d.]+)", text)
        seconds = int(times[-1][0]) * 3600 + int(times[-1][1]) * 60 + float(times[-1][2]) if times else 300
    rate = int(min(900, 17 * 8000 / max(seconds, 10) - 64))
    _, text = ffmpeg("-v", "error", "-y", "-i", video, "-vf", "scale=960:-2", "-r", "30", "-c:v", "libx264", "-preset",
                     "veryfast", "-b:v", f"{rate}k", "-maxrate", f"{rate * 3 // 2}k", "-bufsize", f"{rate * 2}k", "-pix_fmt",
                     "yuv420p", "-c:a", "aac", "-b:a", "64k", "-movflags", "+faststart", STREAM / f"{name}.mp4", timeout=600)
    if text.strip():
        lines.append("small copy: " + text.strip()[-300:])
    return lines


def main():
    videos = sorted((p for p in WORK.rglob("*") if p.suffix in (".flv", ".mp4") and p.stat().st_size > 20000),
                    key=lambda p: p.stat().st_mtime)
    lines = []
    for number, video in enumerate(videos[:4], 1):
        try:
            lines += look_at(video, number) + [""]
        except Exception:
            lines += [f"{video.name}: {traceback.format_exc()}"]
    if not videos:
        lines = ["The pretend Twitch received nothing."]
    (STREAM / "summary.txt").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


main()
