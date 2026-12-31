"""Why is the stream smoother with Moblin? Plays Impact Live and Moblin itself, unchanged, one after the other in the same
iPad simulator: the same pretend GoPro, the same slow upload, about a minute live each. Keeps what the viewer would get.

Usage: smooth.py <Impact Live Moblin.app> <results folder> <ffmpeg> <arm64|x86_64> <plain Moblin.app>
SMOOTH_SPEEDS (0.8,0.5,1.5,dip,unlimited) picks other speeds or another order.

Results: smooth.txt and smooth.csv (one line for each run), seconds/*.csv (every second of each run), steps.txt.
"""
import csv
import json
import os
import re
import signal
import socket
import statistics
import subprocess
import sys
import threading
import time
import traceback
from collections import deque
from pathlib import Path

# The pretend GoPro, the simulator and the way to talk to our app are the ones of the big test.
exec(compile((Path(__file__).resolve().parent / "run.py").read_text().split("\ndef step(function)")[0], "run.py", "exec"))
OURS, PLAIN = Path(sys.argv[1]), Path(sys.argv[5])
PLAIN_BUNDLE = "test.moblin.plain"
DEADLINE = START + 38 * 60
APP_PORT, SERVER_PORT = 1936, 1946  # the apps send to the first one, ffmpeg as pretend Twitch waits behind the second one
WINDOW = 60  # seconds that count
SETTLE = 5  # seconds live before they count
FPS = 30
DELAY = 0.06  # more way to the server, in seconds
PLAYER_BUFFER, PLAYER_AGAIN = 2.0, 1.0  # seconds in hand of a viewer's player at the start, and after it had to stop
GAPS = (0.15, 0.5, 2.0)
RATES = {"0.5": [(0, 0.5)], "0.8": [(0, 0.8)], "1.5": [(0, 1.5)], "unlimited": [(0, None)],
         "dip": [(0, 1.5), (15, 0.3), (30, 1.0)]}  # seconds since the start of the minute, Mbps
FOUR = [("ours", 720), ("ours", 480), ("moblin", 480), ("moblin", 720)]
MOBLIN_BITRATE = {480: 1_000_000, 720: 3_000_000}
SIZE = {480: "854x480", 720: "1280x720"}
WORDS = {"ours": "Impact Live", "moblin": "Moblin"}
RUNS, SECONDS, VIDEOS = WORK / "smooth", OUT / "seconds", OUT / "twitch"
for folder in (RUNS, SECONDS, VIDEOS):
    folder.mkdir(parents=True, exist_ok=True)


# ---- the slow upload
class RtmpReader:
    """Reads along in one direction of an RTMP connection. Gives every whole message: kind, time in ms, content."""

    def __init__(self, on_message):
        self.data, self.on_message = bytearray(), on_message
        self.to_skip, self.chunk_size, self.streams = 1 + 2 * 1536, 128, {}

    def feed(self, data):
        self.data += data
        if self.to_skip:
            count = min(self.to_skip, len(self.data))
            del self.data[:count]
            self.to_skip -= count
        while not self.to_skip and self._chunk():
            pass

    def _chunk(self):
        data = self.data
        if len(data) < 3:
            return False
        kind, number, place = data[0] >> 6, data[0] & 63, 1
        if number == 0:
            number, place = 64 + data[1], 2
        elif number == 1:
            number, place = 64 + data[1] + 256 * data[2], 3
        size = (11, 7, 3, 0)[kind]
        if len(data) < place + size:
            return False
        stream = self.streams.setdefault(number, {"time": 0, "delta": 0, "length": 0, "type": 0, "long": False, "body": bytearray()})
        head = data[place:place + size]
        place += size
        stamp = int.from_bytes(head[:3], "big") if kind < 3 else 0
        is_long = stamp == 0xFFFFFF if kind < 3 else stream["long"]
        if is_long:
            if len(data) < place + 4:
                return False
            if kind < 3:
                stamp = int.from_bytes(data[place:place + 4], "big")
            place += 4
        length = int.from_bytes(head[3:6], "big") if kind < 2 else stream["length"]
        body = stream["body"]
        count = min(length - len(body), self.chunk_size)
        if len(data) < place + count:
            return False
        stream["long"], stream["length"] = is_long, length
        if kind < 2:
            stream["type"] = head[6]
        if not body:
            if kind == 0:
                stream["time"], stream["delta"] = stamp, 0
            else:
                if kind < 3:
                    stream["delta"] = stamp
                stream["time"] += stream["delta"]
        body += data[place:place + count]
        del data[:place + count]
        if len(body) >= length:
            message, stream["body"] = bytes(body), bytearray()
            if stream["type"] == 1 and len(message) >= 4:
                self.chunk_size = int.from_bytes(message[:4], "big") & 0x7FFFFFFF
            self.on_message(stream["type"], stream["time"], message)
        return True


def picture_kind(body):
    """None for no picture, else True for a key picture and False for the others."""
    if len(body) < 2:
        return None
    if body[0] & 0x80:  # the newer way, for HEVC
        return (body[0] >> 4) & 7 == 1 if body[0] & 15 in (1, 3) else None
    return body[0] >> 4 == 1 if body[1] == 1 else None


class Run:
    """All that came out of the slow upload in one run."""

    def __init__(self, name, plan):
        self.name, self.plan, self.mark, self.closed = name, plan, None, False
        self.messages = []  # arrival, time in ms, video or audio, bytes, key picture, connection
        self.delivered = []  # arrival, bytes of everything
        self.connections, self.answers, self.files, self.sockets = 0, 0, [], []
        self.samples = []  # time, what the app says about itself
        self.camera_zero = None

    def rate(self, now):
        passed = max(0, now - self.mark) if self.mark else 0
        return [mbps for start, mbps in self.plan if start <= passed][-1]

    def first_picture(self):
        return next((m[0] for m in list(self.messages) if m[2] == "v"), None)


class Link:
    """Stands between the app and the pretend Twitch, and passes everything on as slowly as a weak upload would: each
    piece leaves after the ones before it, at the set speed. Little fits in, so the app feels it as in real life."""

    def __init__(self):
        self.run = None
        self.server = socket.socket()
        self.server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        # Small, but with room for some whole packets, and small packets. Otherwise the connection itself stands still for
        # moments whenever it is full, and the upload would be slower than it says.
        self.server.setsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF, 64 * 1024)
        try:
            self.server.setsockopt(socket.IPPROTO_TCP, socket.TCP_MAXSEG, 1400)
        except OSError as error:
            say(f"The packets keep their size: {error}")
        self.server.bind(("127.0.0.1", APP_PORT))
        self.server.listen(8)
        threading.Thread(target=self._serve, daemon=True).start()

    def _serve(self):
        while True:
            app_side, _ = self.server.accept()
            run = self.run
            if run is None or run.closed:
                app_side.close()
                continue
            threading.Thread(target=self._connect, args=(run, app_side), daemon=True).start()

    def _connect(self, run, app_side):
        end = time.time() + 8
        while True:
            try:
                far_side = socket.create_connection(("127.0.0.1", SERVER_PORT), timeout=5)
                break
            except OSError:
                if time.time() > end:
                    say("The pretend Twitch does not answer", "problem")
                    app_side.close()
                    return
                time.sleep(0.2)
        far_side.settimeout(None)
        for one in (app_side, far_side):
            one.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
        run.connections += 1
        run.sockets += [app_side, far_side]
        queue, change = deque(), threading.Condition()
        state = {"bytes": 0, "open": True}
        threading.Thread(target=self._back, args=(run, far_side, app_side), daemon=True).start()
        threading.Thread(target=self._send, args=(run, far_side, app_side, queue, change, state, run.connections), daemon=True).start()
        try:
            while True:
                mbps = run.rate(time.time())
                most = 1_000_000 if mbps is None else mbps * 125_000 * DELAY + 32_000
                with change:
                    while state["open"] and state["bytes"] >= most:
                        change.wait(0.5)
                    if not state["open"]:
                        break
                data = app_side.recv(16384 if mbps is None else 1400)
                if not data:
                    break
                with change:
                    queue.append((time.time() + DELAY, data))
                    state["bytes"] += len(data)
                    change.notify_all()
        except OSError:
            pass
        with change:
            state["open"] = False
            change.notify_all()

    def _send(self, run, far_side, app_side, queue, change, state, connection):
        path = RUNS / f"{run.name}-{connection}.flv"
        file = open(path, "wb")
        file.write(b"FLV\x01\x05\x00\x00\x00\x09\x00\x00\x00\x00")
        run.files.append(path)
        now = 0.0

        def message(kind, stamp, body):
            if kind not in (8, 9):
                return
            file.write(bytes([kind]) + len(body).to_bytes(3, "big") + (stamp & 0xFFFFFF).to_bytes(3, "big")
                       + bytes([(stamp >> 24) & 255, 0, 0, 0]) + body + (len(body) + 11).to_bytes(4, "big"))
            is_key = picture_kind(body) if kind == 9 else False
            if is_key is not None:
                run.messages.append((now, stamp, "v" if kind == 9 else "a", len(body), is_key, connection))
        reader = RtmpReader(message)
        free = 0.0
        try:
            while True:
                with change:
                    while not queue and state["open"]:
                        change.wait(0.5)
                    if not queue:
                        break
                    ready, data = queue.popleft()
                start = max(free, ready)
                mbps = run.rate(start)
                free = start if mbps is None else start + len(data) * 8 / (mbps * 1_000_000)
                pause = free - time.time()
                if pause > 0:
                    time.sleep(pause)
                if run.closed:
                    break
                far_side.sendall(data)
                now = time.time()
                run.delivered.append((now, len(data)))
                with change:
                    state["bytes"] -= len(data)
                    change.notify_all()
                if reader:
                    try:
                        reader.feed(data)
                    except Exception as error:
                        say(f"The stream can't be read along any more: {error!r}", "problem")
                        reader = None
        except OSError:
            pass
        with change:
            state["open"] = False
            change.notify_all()
        file.close()
        for one in (far_side, app_side):
            try:
                one.shutdown(socket.SHUT_RDWR)
            except OSError:
                pass
            one.close()

    @staticmethod
    def _back(run, far_side, app_side):
        def message(kind, _, __):
            if kind == 3:
                run.answers += 1
        reader = RtmpReader(message)
        try:
            while data := far_side.recv(16384):
                app_side.sendall(data)
                try:
                    reader.feed(data)
                except Exception:
                    reader = RtmpReader(message)
        except OSError:
            pass
        for one in (app_side, far_side):
            try:
                one.shutdown(socket.SHUT_RDWR)
            except OSError:
                pass

    def finish(self, run):
        run.closed = True
        for one in run.sockets:
            try:
                one.shutdown(socket.SHUT_RDWR)
            except OSError:
                pass
        time.sleep(1)


class Server:
    """The pretend Twitch. It answers as a server does and throws the stream away: the slow upload has kept it."""

    def __init__(self):
        self.process, self.stopping = None, False
        threading.Thread(target=self._loop, daemon=True).start()

    def _loop(self):
        while not self.stopping:
            log = open(LOGS / "pretend-twitch.txt", "a")
            self.process = subprocess.Popen(
                [FFMPEG, "-hide_banner", "-nostats", "-loglevel", "info", "-listen", "1", "-analyzeduration", "2M", "-i",
                 f"rtmp://127.0.0.1:{SERVER_PORT}/app/testkey", "-map", "0:v?", "-map", "0:a?", "-c", "copy", "-f", "null", "-"],
                stdin=subprocess.DEVNULL, stdout=log, stderr=log)
            self.process.wait()
            log.close()
            time.sleep(0.3)

    def stop(self):
        self.stopping = True
        if self.process:
            self.process.kill()


# ---- how busy the Mac is
class Load:
    def __init__(self):
        self.values, self.pid = [], None  # time, load, idle %, the app's processor %
        threading.Thread(target=self._loop, daemon=True).start()

    def _loop(self):
        while True:
            idle, process = None, None
            try:
                found = re.findall(r"([\d.]+)% idle", run("top", "-l", "2", "-n", "0", "-s", "3", timeout=40)) if sys.platform == "darwin" else []
                idle = float(found[-1]) if found else None
                if self.pid:
                    text = run("ps", "-o", "%cpu=", "-p", self.pid, timeout=10).strip()
                    process = float(text) if text else None
            except Exception:
                pass
            self.values.append((time.time(), os.getloadavg()[0], idle, process))
            time.sleep(4)

    def between(self, start, end):
        rows = [v for v in self.values if start <= v[0] <= end + 4]
        return [mean([r[i] for r in rows if r[i] is not None]) for i in (1, 2, 3)]


def mean(values):
    values = list(values)
    return sum(values) / len(values) if values else None


# ---- what the numbers mean is written under the table
def camera_numbers(path, connection):
    """The number of the GoPro picture in every picture, read from the bar code: {(connection, ms): number or None}."""
    done = subprocess.run(
        [FFMPEG, "-hide_banner", "-nostdin", "-copyts", "-i", str(path), "-an", "-fps_mode", "passthrough", "-vf",
         "crop=iw*1280/1920:ih*40/1080:iw*320/1920:ih*900/1080,scale=80:1:flags=area,format=gray,showinfo", "-f", "rawvideo", "-"],
        capture_output=True, timeout=240)
    stamps = [round(float(t) * 1000) for t in re.findall(r"pts_time:\s*(-?[\d.]+)", done.stderr.decode("utf8", "replace"))]
    size = re.search(r"Video: (\w+).*?, (\d{3,4}x\d{3,4})", done.stderr.decode("utf8", "replace"))
    numbers = {}
    for index, stamp in enumerate(stamps):
        row = done.stdout[index * 80:index * 80 + 80]
        if len(row) < 80:
            break
        cells = [(row[c * 4 + 1] + row[c * 4 + 2]) / 2 for c in range(20)]
        white, black = cells[0], cells[1]
        number = None
        if white - black >= 60:
            level = [(c - black) / (white - black) for c in cells]
            bits = [int(v > 0.5) for v in level]
            if all(abs(v - 0.5) > 0.15 for v in level) and bits[18] == sum(bits[2:18]) & 1 and bits[19] == 1 - bits[18]:
                number = int("".join(map(str, bits[2:18])), 2)
        numbers[(connection, stamp)] = number
    return numbers, f"{size[1]} {size[2]}" if size else "?"


def gaps(times):
    """How often and how long the time between two of them is too long."""
    steps = [b - a for a, b in zip(times, times[1:])]
    return {**{f">{g}": sum(s > g for s in steps) for g in GAPS}, "seconds": sum(s for s in steps if s > GAPS[0]),
            "longest": max(steps, default=0)}


def one_line_of_time(messages):
    """After a new connection the times start at 0 again. They go on here where the clock on the wall says."""
    shift, last, connection, result = 0, None, None, []
    for arrival, stamp, kind, size, is_key, number in messages:
        if number != connection:
            shift = last[1] + (arrival - last[0]) * 1000 - stamp if last else 0
            connection = number
        last = (arrival, stamp + shift)
        result.append((arrival, (stamp + shift) / 1000, kind, size, is_key, (number, stamp)))
    return result


def player(pictures, start, end):
    """A viewer's player: starts with some seconds in hand. When the next picture is not there in time, it stands still
    until it has one second in hand again. Gives how often and how long, between start and end."""
    if not pictures:
        return 0, 0.0
    shift = pictures[0][0] - pictures[0][1] + PLAYER_BUFFER
    count, seconds, ahead = 0, 0.0, 0
    for index, (arrival, stamp, *_) in enumerate(pictures):
        due = stamp + shift
        if due >= end:
            return count, seconds
        if arrival <= due:
            continue
        ahead = max(ahead, index)
        while ahead < len(pictures) and pictures[ahead][1] < stamp + PLAYER_AGAIN:
            ahead += 1
        again = max(pictures[ahead][0], due) if ahead < len(pictures) else end
        stood = min(again, end) - max(due, start)
        if stood > 0.05:
            count, seconds = count + 1, seconds + stood
        shift = again - stamp
    due = pictures[-1][1] + shift
    if due < end:
        count, seconds = count + 1, seconds + end - max(due, start)
    return count, seconds


def analyze(one, load=None):
    start = one.mark
    end = start + WINDOW
    messages = one_line_of_time(sorted(list(one.messages), key=lambda m: (m[5], m[0])))
    pictures = [m for m in messages if m[2] == "v"]
    inside = [p for p in pictures if start <= p[0] < end]
    numbers, video = {}, "?"
    for path in one.files:
        try:
            found, looks = camera_numbers(path, int(path.stem.rsplit("-", 1)[1]))
            numbers.update(found)
            video = looks if looks != "?" else video
        except Exception as error:
            say(f"{path.name} can't be looked at: {error}", "problem")
    row = {"video": video, "pictures": len(inside), "per_second": len(inside) / WINDOW, "share": 100 * len(inside) / WINDOW / FPS}
    before = [p for p in pictures if p[0] < start][-1:]
    # In the time of the stream: pictures that the app left out.
    row["left_out"] = gaps([p[1] for p in before + inside])
    # On the clock on the wall: nothing came in.
    row["nothing_came"] = gaps([start] + [p[0] for p in inside] + [end])
    # What moves: new GoPro pictures only, in the time of the stream.
    new, latest, readable = [], None, 0
    for p in before + inside:
        number = numbers.get(p[5])
        if number is None:
            continue
        readable += 1
        if number != latest:
            new.append(p[1])
            latest = number
    enough = readable > 0.8 * len(inside) and readable > 0
    row["readable"] = 100 * readable / max(1, len(before + inside))
    row["new_per_second"] = max(0, len(new) - len(before)) / WINDOW if enough else None
    row["frozen"] = gaps(new) if enough else None
    least = min((p[0] - p[1] for p in pictures), default=0)
    behind = [p[0] - p[1] - least for p in inside]
    row["behind_most"] = max(behind, default=0)
    row["behind_end"] = end - inside[-1][1] - least if inside else WINDOW
    ages = [p[0] - one.camera_zero - numbers[p[5]] / FPS for p in inside if one.camera_zero and numbers.get(p[5]) is not None]
    row["age_start"], row["age_end"] = (statistics.median(ages[:30]), statistics.median(ages[-30:])) if ages else (None, None)
    row["stops"], row["stopped"] = player(pictures, start, end)
    data = [d for d in one.delivered if start <= d[0] < end]
    row["kbps"] = sum(d[1] for d in data) * 8 / WINDOW / 1000
    row["video_kbps"] = sum(p[3] for p in inside) * 8 / WINDOW / 1000
    row["sound_kbps"] = sum(m[3] for m in messages if m[2] == "a" and start <= m[0] < end) * 8 / WINDOW / 1000
    each = [0] * WINDOW
    for arrival, size in data:
        each[int(arrival - start)] += size * 8 / 1000
    row["kbps_lowest"] = min(sum(each[i:i + 5]) / 5 for i in range(WINDOW - 4))
    wanted = [s for s in one.samples if start <= s[0] < end]
    row["wanted_kbps"] = mean([s[1].get("videoBitrate", 0) / 1000 for s in wanted])
    row["app_fps"] = mean([s[1].get("fps", 0) for s in wanted])
    left = [s[1].get("droppedVideo") for s in wanted if s[1].get("droppedVideo") is not None]
    row["app_left_out"] = left[-1] - left[0] if left else None
    row["failed"] = max((s[1].get("failedEncodings", 0) for s in wanted), default=None)
    row["connections"], row["answers"] = one.connections, one.answers
    row["load"], row["idle"], row["app_cpu"] = load.between(start, end) if load else (None, None, None)
    with open(SECONDS / f"{one.name}.csv", "w", newline="") as file:
        table = csv.writer(file)
        table.writerow(["second", "link_mbps", "arrived_kbps", "pictures", "seconds_behind", "app_wants_kbps", "app_fps", "app_left_out"])
        for second in range(WINDOW):
            now = start + second
            got = [p for p in inside if now <= p[0] < now + 1]
            said = next((s[1] for s in reversed(wanted) if s[0] < now + 1), {})
            table.writerow([second, one.rate(now) or "", round(each[second]), len(got),
                            f"{max(p[0] - p[1] - least for p in got):.2f}" if got else "",
                            round(said.get("videoBitrate", 0) / 1000) if said else "", said.get("fps", ""), said.get("droppedVideo", "")])
    return row


def number(value, digits=1):
    return "?" if value is None else f"{value:.{digits}f}"


def three(value):
    return "?" if value is None else "/".join(str(value[f">{g}"]) for g in GAPS)


COLUMNS = [  # title for the tables, title in the csv, value, which table
    ("upload", "upload", lambda r: r["speed"], 0),
    ("app", "app", lambda r: r["app"], 0),
    ("set to", "set_to", lambda r: r["height"], 0),
    ("moving pics/s", "new_camera_pictures_per_second", lambda r: number(r["new_per_second"]), 1),
    ("freezes", "freezes_over_0.15_0.5_2_s", lambda r: three(r["frozen"]), 1),
    ("frozen s", "frozen_seconds", lambda r: number(r["frozen"] and r["frozen"]["seconds"]), 1),
    ("longest s", "longest_freeze_seconds", lambda r: number(r["frozen"] and r["frozen"]["longest"], 2), 1),
    ("player stops", "player_stops", lambda r: r["stops"], 1),
    ("stopped s", "player_stopped_seconds", lambda r: number(r["stopped"]), 1),
    ("behind most s", "behind_most_seconds", lambda r: number(r["behind_most"]), 1),
    ("behind at end s", "behind_at_end_seconds", lambda r: number(r["behind_end"]), 1),
    ("kbps", "kbps", lambda r: number(r["kbps"], 0), 1),
    ("lowest 5 s", "kbps_lowest_5_s", lambda r: number(r["kbps_lowest"], 0), 1),
    ("Mac idle %", "mac_idle_percent", lambda r: number(r["idle"], 0), 1),
    ("pics/s", "pictures_per_second", lambda r: number(r["per_second"]), 2),
    ("% of 30", "percent_of_30_fps", lambda r: number(r["share"], 0), 2),
    ("holes", "holes_in_stream_over_0.15_0.5_2_s", lambda r: three(r["left_out"]), 2),
    ("holes s", "holes_seconds", lambda r: number(r["left_out"]["seconds"]), 2),
    ("nothing came", "nothing_came_over_0.15_0.5_2_s", lambda r: three(r["nothing_came"]), 2),
    ("longest wait s", "longest_wait_seconds", lambda r: number(r["nothing_came"]["longest"], 2), 2),
    ("age start>end s", "age_of_picture_start_end_seconds", lambda r: f"{number(r['age_start'])}>{number(r['age_end'])}", 2),
    ("video kbps", "video_kbps", lambda r: number(r["video_kbps"], 0), 2),
    ("sound kbps", "sound_kbps", lambda r: number(r["sound_kbps"], 0), 2),
    ("app aims at", "app_aims_at_video_kbps", lambda r: number(r["wanted_kbps"], 0), 2),
    ("app fps", "app_makes_fps", lambda r: number(r["app_fps"]), 2),
    ("app left out", "app_left_out_pictures", lambda r: "-" if r["app_left_out"] is None else r["app_left_out"], 2),
    ("failed", "failed_encodings", lambda r: "?" if r["failed"] is None else r["failed"], 3),
    ("video", "video", lambda r: r["video"], 2),
    ("connections", "connections", lambda r: r["connections"], 2),
    ("answers", "server_answers", lambda r: r["answers"], 3),
    ("bar code read %", "bar_code_read_percent", lambda r: number(r["readable"], 0), 3),
    ("load", "mac_load", lambda r: number(r["load"], 0), 2),
    ("app cpu %", "app_cpu_percent", lambda r: number(r["app_cpu"], 0), 2),
]
LEGEND = f"""What the numbers mean (each line: {WINDOW} seconds live, from {SETTLE} seconds after the first picture came)

First table, what a viewer sees
  moving pics/s    different GoPro pictures that arrived in each second, 30 is perfect. Read from the bar code in the
                   picture, so a picture that is only repeated does not count. This is the best number for "smooth".
  freezes          how often the same picture stays for more than 0.15 / 0.5 / 2 seconds inside the stream, because
                   pictures were left out or repeated
  frozen s         all those freezes together, longest s = the longest one
  player stops     a player that starts with {PLAYER_BUFFER:.0f} seconds in hand runs dry so often, stopped s = seconds it stands still
                   (after a stop it waits until it has 1 second in hand again)
  behind           how many seconds the picture comes later than the fastest one of this run. Growing = the upload is too slow
                   for what the app sends
  kbps             all that got through the slow upload, on average and in the lowest 5 seconds
  Mac idle %       near 0 = the Mac could not keep up, then trust only big differences. Look at the lines "unlimited":
                   what is not smooth there comes from the slow Mac, not from the upload.

Second table, why
  pics/s, % of 30  pictures that arrived, also repeated ones, and their share of 30 a second
  holes            times between two pictures inside the stream over 0.15 / 0.5 / 2 seconds: the app left pictures out
  nothing came     the same on the clock on the wall: nothing arrived for so long
  age              how old the GoPro picture is when it arrives, at the start and at the end of the minute
  app aims at      the video kbps that the app chose by itself, app fps = pictures that it says it makes
  app left out     pictures that Impact Live left out on purpose. Moblin never does that.
  connections      more than 1 = the stream broke and came back

The upload "dip": 1.5 Mbps, after 15 seconds 0.3 Mbps, after 30 seconds 1.0 Mbps.
In both apps the simulator uses an average bitrate, as it can't make a constant one. On the iPad both use constant.
"""


def write_results(rows):
    with open(OUT / "smooth.csv", "w", newline="") as file:
        table = csv.writer(file)
        table.writerow([c[1] for c in COLUMNS] + ["note"])
        for row in rows:
            table.writerow([c[2](row) if "per_second" in row or c[3] == 0 else "" for c in COLUMNS] + [row.get("note", "")])
    parts = ["Impact Live against Moblin itself, same pretend GoPro, same slow upload\n"]
    for which in (1, 2):
        chosen = [c for c in COLUMNS if c[3] in (0, which)]
        lines = [[c[0] for c in chosen]]
        lines += [[str(c[2](r)) if "per_second" in r or c[3] == 0 else "-" for c in chosen] + [r.get("note", "")] for r in rows]
        widths = [max(len(line[i]) for line in lines) for i in range(len(chosen))]
        text = "\n".join("  ".join(cell.ljust(w) if i < 3 else cell.rjust(w) for i, (cell, w) in enumerate(zip(line, widths)))
                         + ("  " + line[-1] if len(line) > len(chosen) else "") for line in lines)
        parts.append(text + "\n")
    text = "\n".join(parts) + "\n" + LEGEND
    (OUT / "smooth.txt").write_text(text)
    (VIDEOS / "summary.txt").write_text(text)  # push.sh shows this one on the page of the branch
    return text


# ---- the apps
def make_busy_camera():
    """The test film is so simple that it fits through any upload. Its clock and its bar code stay, the rest gets a moving
    pattern, so that it needs about as much as sand, a net and players: 4 Mbps from the GoPro."""
    film, busy = HERE / "gopro.mp4", WORK / "busy.mp4"
    run(FFMPEG, "-v", "error", "-nostdin", "-y", "-t", "170", "-i", film, "-filter_complex",
        "color=gray:s=240x108:r=30,noise=all_seed=7:alls=90,scale=960:430:flags=bicubic,trim=end_frame=1,loop=-1:1,setpts=N/30/TB,"
        "scroll=h=0.003:v=0.001,format=yuva420p,colorchannelmixer=aa=0.4[t];[0:v]scale=960:540[p];"
        "[p][t]overlay=0:0:shortest=1,format=yuv420p[v]", "-map", "[v]", "-map", "0:a", "-c:v", "libx264", "-preset", "ultrafast",
        "-profile:v", "main", "-x264-params", "cabac=1", "-bf", "0", "-g", "30", "-crf", "23", "-c:a", "copy", busy, timeout=240)
    if busy.exists() and busy.stat().st_size > 10_000_000:
        shutil.move(busy, film)
        say(f"The pretend GoPro has a busy picture now, {film.stat().st_size * 8 / 170 / 1e6:.1f} Mbps")
    else:
        say("The busy picture could not be made. With the simple one the upload is hardly ever too slow.", "problem")


def camera_on():
    camera.zero, camera.limit, camera.restarts = None, 1000, 0  # every run sees the same film from its start
    camera.start()


def install_plain():
    run("xcrun", "simctl", "install", app.device, PLAIN, timeout=150, check=True)
    for service in ("microphone", "photos-add", "motion"):
        run("xcrun", "simctl", "privacy", app.device, "grant", service, PLAIN_BUNDLE, timeout=30)
    return Path(run("xcrun", "simctl", "get_app_container", app.device, PLAIN_BUNDLE, "data", timeout=60, check=True).strip()) / "Documents"


def plain_status():
    try:
        return json.loads((plain_documents / "moblin-test-status.json").read_text())
    except (OSError, ValueError):
        return {}


def launch_plain(height, start_after=8, again=True):
    plain_documents.mkdir(parents=True, exist_ok=True)
    (plain_documents / "moblin-test-status.json").unlink(missing_ok=True)
    # As Moblin's own guide for Twitch sets it: H.264, adaptive bitrate on, 2 s for the camera. The rest is Moblin's own.
    config = {"name": "Twitch", "url": TWITCH_URL, "resolution": SIZE[height], "fps": FPS, "bitrate": MOBLIN_BITRATE[height],
              "codec": "H.264/AVC", "startAfter": start_after}
    launches = len(list(LOGS.glob("moblin-*.txt"))) + 1
    done = subprocess.run(["xcrun", "simctl", "launch", f"--stdout={LOGS.resolve()}/moblin-{launches}.txt",
                           f"--stderr={LOGS.resolve()}/errors-moblin-{launches}.txt", app.device, PLAIN_BUNDLE],
                          capture_output=True, text=True, timeout=120, env=dict(os.environ, SIMCTL_CHILD_MOBLIN_TEST=json.dumps(config)))
    match = re.search(r": (\d+)", done.stdout)
    app.pid = int(match[1]) if match else None
    say(f"Moblin opened, process {app.pid} {done.stderr.strip()[-300:]}")
    try:
        until("Moblin answers", lambda: plain_status(), 15 if again else 60)
    except RuntimeError:
        if not again:
            raise
        # The simulator sometimes opens the second app without starting it. It always starts the next time.
        say("Moblin was opened but not started by the simulator. Once more.")
        run("xcrun", "simctl", "terminate", app.device, PLAIN_BUNDLE, timeout=30)
        time.sleep(1.5)
        launch_plain(height, start_after, False)


def until(what, test, timeout):
    started = time.time()
    while time.time() - started < timeout:
        if test():
            say(f"OK {what}, after {time.time() - started:.1f} s")
            return
        if app.pid and not app.is_alive():
            raise RuntimeError(f"the app closed by itself while waiting: {what}")
        time.sleep(0.2)
    raise RuntimeError(f"not seen in {timeout} s: {what}")


def launch_ours(height):
    app.launch()
    app.wait_page("the buttons page and the scoreboard are ready", lambda p: p["score"] and p["buttons"] > 5, 60)
    app.ask("dismiss")
    # Straight to the court, without the intro: the GoPro picture is on stream at once, as in Moblin.
    app.ask("control", "D.first='court';D.intro=false;store();draw();'ok'")
    say(f"Picture {height}: {app.ask(f'picture {height}')}")
    until(f"the picture is {height}", lambda: str(app.status().get("resolution")).endswith(f"x{height}"), 15)


def close_app(bundle):
    if bundle == BUNDLE and app.is_alive() and app.status().get("live"):
        app.ask("control", "send({t:'end'});'ok'", 4)
        time.sleep(2)
    run("xcrun", "simctl", "terminate", app.device, bundle, timeout=30)
    app.pid = load.pid = None
    time.sleep(1.5)


def play(which, height, speed, name):
    """One run. Returns its line for the table."""
    one = link.run = Run(name, RATES[speed])
    bundle = BUNDLE if which == "ours" else PLAIN_BUNDLE
    status = app.status if which == "ours" else plain_status
    try:
        if which == "ours":
            launch_ours(height)
            camera_on()
            until("camera pictures arrive", lambda: (s := app.status()).get("cameraActive") and s.get("cameraFramesArriving"), 45)
            # The simulator needs up to 40 s for its microphone after each start. Going live waits for that in both apps.
            until("the simulator is ready for the microphone", lambda: app.status().get("recordingSegments", 0) >= 4, 90)
            time.sleep(3)
            if not app.tap("golive"):
                raise RuntimeError("Go live could not be tapped")
        else:
            launch_plain(height)
            camera_on()
            until("camera pictures arrive", lambda: plain_status().get("camera"), 45)
        load.pid = app.pid
        one.camera_zero = camera.zero
        until("the first picture is at Twitch", one.first_picture, 45)
        time.sleep(max(0, one.first_picture() + SETTLE - time.time()))
        one.mark = time.time()
        while time.time() < one.mark + WINDOW:
            now = time.time()
            one.samples.append((now, status()))
            if not app.is_alive():
                raise RuntimeError("the app closed by itself while live")
            time.sleep(max(0, now + 1 - time.time()))
        time.sleep(0.3)
    finally:
        (LOGS / f"last-status-{name}.json").write_text(json.dumps(status() if app.pid else {}))
        if not list(PICTURES.glob(f"{which}-{height}*")):
            app.picture(f"{which}-{height}-{speed}")
        for thread in app.cameras:
            thread.join(30)
        link.finish(one)
        camera.stop()
        close_app(bundle)
    row = analyze(one, load)
    if which == "ours" and str(one.samples[-1][1].get("resolution")) != SIZE[height]:
        row["note"] = f"set to {one.samples[-1][1].get('resolution')}"
    for index, path in enumerate(one.files):
        if index == 0:  # twenty seconds to look at
            run(FFMPEG, "-v", "error", "-nostdin", "-y", "-ss", str(SETTLE + 20), "-i", path, "-t", "20", "-c", "copy", VIDEOS / f"{name}.mp4", timeout=60)
        path.unlink(missing_ok=True)
    return row


def main():
    global plain_documents
    wanted = [s.strip() for s in (os.environ.get("SMOOTH_SPEEDS") or "0.8,0.5,1.5,dip,unlimited").split(",") if s.strip()]
    plan = [(which, height, speed) for speed in wanted
            for which, height in ([("ours", 480), ("moblin", 480)] if speed == "dip" else FOUR)]
    say(f"Machine {MACHINE}, {len(plan)} runs: {plan}")
    make_busy_camera()
    app.boot()
    app.install()
    plain_documents = install_plain()
    say("Moblin is installed")
    # Once each before it counts. The first start after installing is always slow.
    app.launch()
    time.sleep(8)
    close_app(BUNDLE)
    try:
        launch_plain(480, 1000)
        time.sleep(8)
    finally:
        close_app(PLAIN_BUNDLE)
    app.wait_for_calm("before the first run", 120)
    longest = 140
    for index, (which, height, speed) in enumerate(plan, 1):
        if time.time() + longest > DEADLINE - 15:
            say(f"No time left for {len(plan) - index + 1} more runs")
            break
        name = f"{index:02d}-{speed.replace('.', '')}-{which}-{height}"
        say(f"=== {index} of {len(plan)}: {WORDS[which]} at {height}, upload {speed}", "step")
        (OUT / "reached.txt").write_text(f"run {index} of {len(plan)}\n")
        started = time.time()
        row = {"speed": speed, "app": WORDS[which], "height": height}
        try:
            row.update(play(which, height, speed, name))
            say(f"   {json.dumps({k: v for k, v in row.items()}, default=str)}")
        except Exception as error:
            row["note"] = f"did not work: {error}"
            failures.append(f"{name}: {error}")
            say(f"PROBLEM in this run: {error}\n{traceback.format_exc()}", "problem")
        rows.append(row)
        write_results(rows)
        longest = max(longest if index > 1 else 0, time.time() - started + 5)
    say("\n" + (write_results(rows) if rows else "no results"))


rows, plain_documents = [], None
if __name__ == "__main__":
    link, server, load = Link(), Server(), Load()
    try:
        main()
    except Exception as error:
        failures.append(f"the test script stopped: {error}")
        say(traceback.format_exc(), "problem")
    finally:
        camera.stop()
        server.stop()
        app.keep_logs()
        unique = list(dict.fromkeys(failures))
        (OUT / "problems.txt").write_text("\n".join(unique) + "\n" if unique else "none\n")
        say(f"Finished: {sum('per_second' in r for r in rows)} runs with results, {len(unique)} problems")
        os._exit(0 if any("per_second" in r for r in rows) else 1)
