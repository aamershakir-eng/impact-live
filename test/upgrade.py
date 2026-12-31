"""Installs build 13 in the iPad simulator, fills it in as he did, then installs the new app on top without deleting
anything, and checks that all of it is still there and works.

Usage: upgrade.py <new Moblin.app> <results folder> <ffmpeg> <arm64|x86_64> <old Moblin.app>
All names, passwords and numbers in here are made up for the test.
"""
import hashlib
import json
import os
import plistlib
import re
import subprocess
import sys
import threading
import time
import traceback
from pathlib import Path

# The pretend GoPro, the pretend Twitch and the way to talk to the app are the ones of the big test.
exec(compile((Path(__file__).resolve().parent / "run.py").read_text().split("\ndef step(function)")[0], "run.py", "exec"))
NEW, OLD = Path(sys.argv[1]), Path(sys.argv[5])
DEADLINE = START + 30 * 60
WIFI = {"wifiSsid": "Dummy test wifi", "wifiPassword": "dummy-test-password",
        "bluetoothPeripheralName": "GoPro 0000", "bluetoothPeripheralId": "00000000-0000-4000-8000-000000000010"}
STREAM = {"twitchChannelName": "dummy_test_channel"}
SOUNDS = {1: ("ace-sound", 440), 2: ("block-sound", 660), 3: ("boom-sound", 880), 4: ("wow-sound", 550)}
OPTIONS = {1: (35, 9), 2: (55, 8), 3: (95, 7), 4: (65, 15)}  # volume, seconds of replay


def problem(text):
    failures.append(text)
    say(f"PROBLEM: {text}", "problem")


def container():
    return app.documents.parent


def settings_file():
    return container() / "Library" / "SimpleStorage" / "settings"


def end_app():
    run("xcrun", "simctl", "terminate", app.device, BUNDLE, timeout=30)
    app.pid = None
    time.sleep(3)


def open_app():
    app.launch()
    app.wait_page("the buttons page and the scoreboard are ready", lambda p: p["score"] and p["buttons"] > 5, 60)
    time.sleep(3)


def on_disk():
    """What the app keeps as files, read while the app is closed."""
    found = {}
    data = json.loads(settings_file().read_text())
    device = data["goPro"]["devices"][0]
    found["GoPro"] = {key: device.get(key) for key in [*WIFI, "id", "name", "resolution", "bitrate"]}
    stream = data["streams"][0]
    found["stream"] = {key: stream.get(key) for key in ("id", "name", "url", "resolution", "bitrate", *STREAM)}
    folder = container() / "Library" / "Application Support" / "Impact"
    found["sound files"] = {p.name: hashlib.sha256(p.read_bytes()).hexdigest()[:12] for p in sorted((folder / "sounds").glob("*.wav"))}
    found["replay files"] = sorted(p.name for p in (folder / "reel").glob("*.mp4"))
    index = folder / "reel" / "index.json"
    library = json.loads(index.read_text()) if index.exists() else {"clips": []}
    found["replay list"] = [{key: clip.get(key) for key in ("id", "k", "match", "set", "start", "duration", "bytes")} for clip in library["clips"]]
    time.sleep(10)  # the simulator writes the saved values to the file a little later
    path = container() / "Library" / "Preferences" / f"{BUNDLE}.plist"
    values = plistlib.loads(path.read_bytes()) if path.exists() else {}
    for key in ("impactPicture", "impactZoom", "impactReelEnabled"):
        found[key] = values.get(key)
    for key in ("impactClips", "impactStore"):
        found[key] = json.loads(values[key]) if key in values else None
    return found


def on_screen():
    """What the open app shows."""
    status, page = app.status(), app.page()
    return {
        "app: sounds": status.get("sounds"), "app: picture": status.get("resolution"), "app: replays of this set": status.get("reelSet"),
        "app: replays of this match": status.get("reelAll"), "page: score": page.get("score"), "page: match": page.get("match"),
        "page: sound names": page.get("sounds"), "page: camera delay": app.js("O.delay"), "page: teams": app.js("[O.A,O.B]"),
        "page: zoom": app.js("N.zoom"), "page: settings": app.js("D"),
    }


def compare(old, new, where=""):
    """Everything old must still be there with the same value. New things may be added."""
    lost = []
    if isinstance(old, dict) and isinstance(new, dict):
        for key, value in old.items():
            if key not in new:
                lost.append(f"{where}{key} is gone (was {json.dumps(value, ensure_ascii=False)[:120]})")
            else:
                lost += compare(value, new[key], f"{where}{key} > ")
    elif isinstance(old, list) and isinstance(new, list) and len(old) == len(new):
        for index, pair in enumerate(zip(old, new)):
            lost += compare(*pair, f"{where}{index} > ")
    elif old != new:
        lost.append(f"{where.rstrip(' >')}: was {json.dumps(old, ensure_ascii=False)[:160]}, now {json.dumps(new, ensure_ascii=False)[:160]}")
    return lost


def check(what, old, new):
    (OUT / f"{what.replace(' ', '-')}-before.json").write_text(json.dumps(old, indent=1, ensure_ascii=False, default=str))
    (OUT / f"{what.replace(' ', '-')}-after.json").write_text(json.dumps(new, indent=1, ensure_ascii=False, default=str))
    for key, value in old.items():
        lost = compare(value, new.get(key))
        if lost:
            for line in lost:
                problem(f"{what}, {key}: {line}")
        else:
            say(f"KEPT {what}, {key}: {json.dumps(value, ensure_ascii=False, default=str)[:200]}")


def bundle(path):
    with open(path / "Info.plist", "rb") as file:
        values = plistlib.load(file)
    return values["CFBundleIdentifier"], values.get("CFBundleVersion"), values.get("CFBundleShortVersionString")


def go_live():
    app.tap("golive")
    twitch.connected = time.time() + 0.3
    app.wait("connected to the pretend Twitch", lambda s: s["live"] and s["connected"], 25)
    time.sleep(3)
    app.tap("scr:court")
    time.sleep(14 if app.js("D.intro") else 3)


def end_live():
    app.ask("control", "send({t:'end'});'ok'")
    app.wait("the stream is ended", lambda s: not s["live"], 10)
    time.sleep(2)


def press(button, name, length):
    """Returns when it was tapped. The replay comes by itself."""
    tapped = time.time()
    if not app.tap(button):
        return tapped
    app.wait(f"{name} replay on stream", lambda s: "playing" in s["replay"], 20)
    app.picture(f"{name}-replay")
    app.wait(f"{name} replay over", lambda s: s["replay"] == "idle", length + 12)
    return tapped


def camera_on():
    camera.start()
    app.wait("camera pictures arrive", lambda s: s["cameraActive"] and s["cameraFramesArriving"], 40)
    app.wait("the recorder keeps the last seconds", lambda s: s["recordingSegments"] >= 5, 60)
    time.sleep(8)


def loudest(start, end):
    """The loudest moment that Twitch got between two times, in dB. The court is muted, so only our sounds are heard."""
    latest = twitch.starts[-1]
    path = next(p for p in twitch.files() if p.name == latest["file"])
    done = subprocess.run([FFMPEG, "-hide_banner", "-nostdin", "-i", str(path), "-vn", "-af",
                           f"atrim=start={max(0, start - latest['time']):.1f}:end={max(0, end - latest['time']):.1f},volumedetect", "-f", "null", "-"], capture_output=True, text=True, timeout=90)
    match = re.search(r"max_volume: (-?[\d.]+|-?inf) dB", done.stderr)
    return float(match[1]) if match else None


def check_sound(name, tapped):
    before, after = loudest(tapped - 4, tapped - 0.5), loudest(tapped, tapped + 9)
    say(f"{name} on Twitch: loudest before the tap {before} dB, after it {after} dB")
    if after is None or after < -40 or (before is not None and after < before + 15):
        problem(f"{name}: the sound is not heard on Twitch")


def fill_in_old_app():
    say("=== Fill in build 13 as he did", "step")
    app.install()
    open_app()
    app.picture("01-build-13")
    for k, (name, tone) in SOUNDS.items():
        subprocess.run([FFMPEG, "-v", "error", "-nostdin", "-y", "-f", "lavfi", "-i", f"sine=frequency={tone}:duration=1.5:sample_rate=48000",
                        str(app.documents / f"{name}.wav")], timeout=30)
        say(f"Sound {k}: {app.ask(f'sound {k} {name}.wav')}")
        app.wait_page(f"the page shows {name}", lambda p, k=k, name=name: p["sounds"][k - 1] == name, 8)
    for k, (volume, length) in OPTIONS.items():
        app.ask("control", f"D.marks[{k}].vol={volume};D.marks[{k}].len={length};store();'ok'")
    app.ask("control", "D.marks[2].replay=false;D.first='next';D.event='DUMMY EVENT';D.auto=false;D.title='Dummy title';D.reel.to=45;store();draw();'ok'")
    app.tap("open:matches")
    time.sleep(0.5)
    other = app.js("[...document.querySelectorAll('[data-a^=\"match:\"]')].map(b=>b.dataset.a).find(a=>a!=='match:'+O.match)")
    app.tap(other)
    time.sleep(1.5)
    app.tap_if_there("close")
    for _ in range(3):
        app.ask("control", "act.delay(-1);'ok'")
        time.sleep(0.4)
    app.ask("control", "act.zoom(2);'ok'")
    time.sleep(1)
    say(f"Settings now: {app.js('D')}")
    end_app()
    data = json.loads(settings_file().read_text())
    data["goPro"]["devices"][0].update(WIFI)
    data["streams"][0].update(STREAM)
    settings_file().write_text(json.dumps(data))
    open_app()
    # The simulator always uses its own stream key, so the key itself is only checked in the code.
    say("Live with build 13")
    camera_on()
    go_live()
    app.tap("pt:0")
    time.sleep(1.5)
    app.tap("pt:1")
    time.sleep(6)
    press("pt:0:3", "02-old-BOOM", OPTIONS[3][1])
    press("pt:1:1", "03-old-ACE", OPTIONS[1][1])
    app.wait("two replays are saved", lambda s: s["reelSet"] >= 2, 10)
    time.sleep(3)
    end_live()
    say(f"Picture 1080: {app.ask('picture 1080')}")
    time.sleep(6)
    app.picture("04-build-13-filled-in")
    screen = on_screen()
    camera.stop()
    end_app()
    return screen, on_disk()


def main():
    global APP
    old, new = bundle(OLD), bundle(NEW)
    say(f"Build 13: {old}, new: {new}")
    if old[0] != new[0] or new[0] != BUNDLE:
        problem(f"the app has another identity: {old[0]}, {new[0]}")
    app.boot()
    twitch.start()
    APP = OLD
    screen, disk = fill_in_old_app()
    folder = container()

    say("=== Install the new app on top, nothing deleted", "step")
    (OUT / "reached.txt").write_text("the new app on top of build 13\n")
    APP = NEW
    app.install()
    say(f"The same data folder: {folder == container()}")
    open_app()
    app.picture("05-new-app-on-top")
    check("on screen", screen, on_screen())
    switches = app.js("({names:D.names,calm:D.calm,intro:D.intro,ending:D.ending,winner:D.winner,duck:D.duck,auto:D.reel.auto})") or {}
    say(f"New switches: {switches}")
    if not switches or not all(switches.values()):
        problem(f"new things are not on after the update: {switches}")
    app.tap("open:marks")
    time.sleep(1)
    app.picture("06-new-sounds-page")
    time.sleep(1.5)
    app.tap("close")
    end_app()
    after = on_disk()
    before = dict(disk)
    check("on disk", before, after)
    saved = plistlib.loads((container() / "Library" / "Preferences" / f"{BUNDLE}.plist").read_bytes()).get("impactStreamKeyTwitch")
    was = str(disk["stream"]["url"]).rsplit("/", 1)[-1]
    if was and saved == was:
        say("KEPT the stream key: the new app took it along")
    else:
        problem(f"the stream key was not taken along: was {was!r}, now {saved!r}")

    say("=== Live with the new app", "step")
    open_app()
    app.ask("picture 720")
    camera_on()
    count = app.status().get("reelSet")
    go_live()
    if count:
        app.tap("brk")
        time.sleep(0.5)
        app.tap_if_there("tm:0")
        app.wait("the replays of build 13 play in the time-out", lambda s: s["reelOnStream"], 18)
        time.sleep(2)
        app.picture("07-old-replay-in-new-app")
        app.tap("rstop")
        app.wait("the time-out replays stop", lambda s: s["reel"] == "idle" and not s["reelOnStream"], 8)
        time.sleep(6)
    else:
        problem("no replay of build 13 is left to play")
    tapped = press("pt:0:3", "08-new-BOOM", OPTIONS[3][1])
    check_sound("BOOM", tapped)
    app.wait("the new replay is saved too", lambda s: s["reelSet"] >= (count or 0) + 1, 10)
    time.sleep(3)
    tapped = press("pt:1:1", "09-new-ACE", OPTIONS[1][1])
    check_sound("ACE", tapped)
    ok, text = app.ask("events")
    say(f"Times: {str(text).splitlines()[:6]}")
    if "BOOM" not in str(text):
        problem("the times do not have the BOOM")
    app.log_all()
    end_live()

    say("=== Add a match, then install once more on top", "step")
    app.tap("open:matches")
    if app.tap_if_there("add"):
        for button in ("tms:0", "team:alnoor-A", "team:radwa-A"):
            app.tap(button)
        app.ask("control", "act.fday(riyadhDay(1));draw();'ok'")
        app.tap("save")
        added = app.js("D.added")
        say(f"Added: {json.dumps(added, ensure_ascii=False)[:300]}")
        app.tap(f"match:{added[0]['id']}")
        app.tap_if_there(f"match:{added[0]['id']}")
        time.sleep(3)
        camera.stop()
        before = on_screen()
        end_app()
        app.install()
        open_app()
        check("added match", before, on_screen())
        app.picture("10-added-match-after-one-more-install")
        if not added or app.js("D.added") != added or not app.js(f"MATCHES.some(m=>m[0]==={added[0]['id']})"):
            problem("his own match is gone after installing on top")
    (OUT / "reached.txt").write_text("everything was tried\n")


try:
    main()
except Exception as error:
    failures.append(f"the test script stopped: {error}")
    say(traceback.format_exc(), "problem")
finally:
    for thread in app.cameras:
        thread.join(30)
    camera.stop()
    twitch.stop()
    app.keep_logs()
    unique = list(dict.fromkeys(failures))
    (OUT / "problems.txt").write_text("\n".join(unique) + "\n" if unique else "none\n")
    say(f"Finished with {len(unique)} problems")
    os._exit(1 if unique else 0)
