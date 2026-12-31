"""Runs Impact Live in an iPad simulator with a pretend GoPro and a pretend Twitch, taps through a match and
keeps pictures, times and logs. Only the Python that is on every Mac is needed.

Usage: run.py <Moblin.app> <results folder> <ffmpeg> <arm64|x86_64>
"""
import array
import base64
import bisect
import json
import math
import operator
import os
import plistlib
import random
import re
import shutil
import signal
import socket
import subprocess
import sys
import threading
import time
import traceback
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

APP, OUT, FFMPEG, MACHINE = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3], sys.argv[4]
HERE = Path(__file__).resolve().parent
BUNDLE = "sa.impactsport.live"
CAMERA_URL = "rtmp://127.0.0.1:1935/live/gopro"
PHONE_URL = "rtmp://127.0.0.1:1935/live/phone"  # the second camera, for the fans. The same port as the GoPro
TWITCH_URL = "rtmp://127.0.0.1:1936/app/testkey"
HEIGHT = os.environ.get("IMPACT_TEST_HEIGHT") or "app"
PART = os.environ.get("IMPACT_PART", "").strip()  # empty or full = the whole match in one go
if PART == "full":
    PART = ""
START = time.time()
DEADLINE = START + 32 * 60  # the whole script, simulator start included
PICTURES, LOGS, WORK = OUT / "pictures", OUT / "logs", OUT.parent / "work"
for folder in (PICTURES, LOGS, WORK):
    folder.mkdir(parents=True, exist_ok=True)
events, failures = [], []
lock = threading.Lock()


def say(text, kind="note"):
    now = time.time()
    line = f"{time.strftime('%H:%M:%S', time.localtime(now))}.{int(now * 1000) % 1000:03d} +{now - START:6.1f}s {text}"
    with lock:
        print(line, flush=True)
        with open(OUT / "steps.txt", "a") as file:
            file.write(line + "\n")
        events.append({"time": now, "kind": kind, "text": text})
        (WORK / "events.json").write_text(json.dumps({"events": events, "twitch": twitch.starts, "camera": camera.zero}))


def run(*command, timeout=30, check=False):
    try:
        done = subprocess.run([str(c) for c in command], capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        say(f"TIMEOUT after {timeout} s: {' '.join(str(c) for c in command[:5])}")
        if check:
            raise
        return ""
    if done.returncode and check:
        raise RuntimeError(f"{' '.join(str(c) for c in command[:5])}: {done.stderr.strip()[-600:]}")
    return done.stdout


class Camera:
    """The pretend GoPro. The clock in its picture always shows the time since it was first started."""

    def __init__(self):
        self.zero, self.process, self.wanted, self.restarts, self.url, self.limit = None, None, False, 0, CAMERA_URL, 30
        self.ahead = 0  # seconds that its clock is ahead, as after a reconnection
        threading.Thread(target=self._keep_on, daemon=True).start()

    def _keep_on(self):
        """If the app drops the connection, the pretend GoPro tries again, as the real one does."""
        while True:
            time.sleep(1)
            process = self.process
            if self.wanted and process and process.poll() is not None and self.restarts < self.limit:
                self.restarts += 1
                say(f"The pretend GoPro lost its connection (code {process.returncode}), trying again", "problem")
                self.start()

    def start(self):
        offset = 0
        if self.zero is None:
            self.zero = time.time()
        else:
            offset = int(time.time() - self.zero) + 1
            time.sleep(max(0, self.zero + offset - time.time()))
        log = open(LOGS / "pretend-gopro.txt", "a")
        self.process = subprocess.Popen(
            [FFMPEG, "-hide_banner", "-loglevel", "warning", "-re", "-stream_loop", "-1", "-ss", str(offset % 480), "-i", str(HERE / "gopro.mp4"),
             "-c:v", "copy", "-c:a", "aac", "-ac", "2", "-b:a", "96k", *(["-output_ts_offset", str(self.ahead)] if self.ahead else []),
             "-f", "flv", self.url], stdin=subprocess.DEVNULL, stdout=log, stderr=log)
        self.wanted = True
        say(f"Pretend GoPro on, its clock shows {offset // 60}:{offset % 60:02d}", "camera")

    def stop(self):
        self.wanted = False
        if self.process:
            self.process.send_signal(signal.SIGKILL)
            self.process.wait(10)
            self.process = None
            say(f"Pretend GoPro off, its clock was at {self.clock()}", "camera")

    def clock(self):
        if self.zero is None:
            return "-"
        seconds = time.time() - self.zero
        return f"{int(seconds) // 60}:{seconds % 60:04.1f}"


class Phone:
    """The pretend phone for the fans' picture: strong pink, a white bar that goes from right to left, black squares, and a bar
    code with its clock. It sends as Moblin on an iPhone does: 1280x720, 30 pictures and 2.5 Mbit a second, a key picture
    every second, and a loud tone of its own that viewers must never hear. The film is made here, so nobody has to keep it."""
    WIDTH, HEIGHT, RATE, SECONDS, TONE = 1280, 720, 30, 102.4, 1700
    # The bar code: white, black, 10 bits of 0.1 s, parity, not parity. In the middle, so it can be read side by side too
    CODE_LEFT, CODE_TOP, CODE_CELL, CODE_HIGH, CODE_CELLS = 392, 216, 40, 56, 14
    MARKS = [(60, 60), (1220, 60), (60, 660), (1220, 660), (384, 144), (896, 144), (384, 576), (896, 576)]
    PINK, WHITE, BLACK = (78, 214, 214), (235, 128, 128), (16, 128, 128)  # light, blue, red

    def __init__(self):
        self.zero, self.process, self.wanted, self.restarts, self.hung = None, None, False, 0, []
        self.url, self.film, self.made, self.limit = PHONE_URL, WORK / "phone.film", threading.Event(), 30  # not .mp4, those belong to the pretend Twitch
        self.failed = ""
        threading.Thread(target=self._keep_on, daemon=True).start()

    def _keep_on(self):
        while True:
            time.sleep(1)
            process = self.process
            if self.wanted and process and process.poll() is not None and self.restarts < self.limit:
                self.restarts += 1
                say(f"The pretend phone lost its connection (code {process.returncode}), trying again", "problem")
                self.start()

    def picture(self, number):
        """One picture of the film, as yuv420p. All rows of a kind are the same, so this is quick."""
        def row(width, scale, plane, marks=(), code=None):
            line = bytearray([self.PINK[plane]]) * width
            span = self.WIDTH - 32
            left = (span - int(number % 120 / 120 * span)) // 2 * 2 // scale
            line[left:left + 32 // scale] = bytes([self.WHITE[plane]]) * (32 // scale)
            for x in marks:
                line[(x - 20) // scale:(x + 20) // scale] = bytes([self.BLACK[plane]]) * (40 // scale)
            if code:
                for index, bit in enumerate(code):
                    a, b = (self.CODE_LEFT + index * self.CODE_CELL) // scale, (self.CODE_LEFT + (index + 1) * self.CODE_CELL) // scale
                    line[a:b] = bytes([(self.WHITE if bit else self.BLACK)[plane]]) * (b - a)
            return bytes(line)
        value = number // 3 % 1024
        bits = [value >> place & 1 for place in range(9, -1, -1)]
        code = [1, 0] + bits + [sum(bits) & 1, 1 - (sum(bits) & 1)]
        # What every row shows, from the top. "noise" is a strip that costs bits, as real people do
        plan, tops = [], sorted({y for _, y in self.MARKS})
        borders = [(y - 20, y + 20, [x for x, line in self.MARKS if line == y], None) for y in tops]
        borders += [(self.CODE_TOP, self.CODE_TOP + self.CODE_HIGH, (), code), (600, 636, "noise", None)]
        at = 0
        for top, bottom, marks, bars in sorted(borders, key=lambda b: b[0]):
            plan += [(at, top, (), None), (top, bottom, marks, bars)]
            at = bottom
        plan.append((at, self.HEIGHT, (), None))
        planes = []
        for plane, scale in ((0, 1), (1, 2), (2, 2)):
            for top, bottom, marks, bars in plan:
                high = (bottom - top) // scale
                if marks == "noise":
                    base = row(self.WIDTH // scale, scale, plane) * high
                    if plane == 0:
                        base = bytes(map(operator.add, base, os.urandom(len(base)).translate(self.GRAIN)))
                    planes.append(base)
                else:
                    planes.append(row(self.WIDTH // scale, scale, plane, marks, bars) * high)
        return b"".join(planes)

    GRAIN = bytes(value % 20 for value in range(256))

    def make_film(self):
        started, numbers = time.time(), range(int(self.SECONDS * self.RATE))
        try:
            with open(LOGS / "pretend-phone.txt", "a") as log:
                maker = subprocess.Popen(
                    [FFMPEG, "-hide_banner", "-loglevel", "warning", "-y", "-f", "rawvideo", "-pix_fmt", "yuv420p", "-s", f"{self.WIDTH}x{self.HEIGHT}",
                     "-r", str(self.RATE), "-colorspace", "bt709", "-color_range", "tv", "-i", "-",
                     "-f", "lavfi", "-t", str(self.SECONDS), "-i", f"sine=frequency={self.TONE}:sample_rate=48000,volume=14dB",
                     "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "ultrafast", "-profile:v", "main", "-pix_fmt", "yuv420p",
                     "-x264-params", "cabac=1:keyint=30:min-keyint=30:scenecut=0:bframes=0:nal-hrd=cbr:force-cfr=1",
                     "-b:v", "2500k", "-minrate", "2500k", "-maxrate", "2500k", "-bufsize", "2500k",
                     "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv",
                     "-c:a", "aac", "-ac", "2", "-b:a", "128k", "-f", "mp4", self.film], stdin=subprocess.PIPE, stdout=log, stderr=log)
                for number in numbers:
                    maker.stdin.write(self.picture(number))
                maker.stdin.close()
                code = maker.wait(120)
            if code or not self.film.exists():
                raise RuntimeError(f"ffmpeg ended with {code}, see pretend-phone.txt")
            say(f"The film of the pretend phone is ready: {self.film.stat().st_size / 1e6:.0f} MB for {self.SECONDS:.0f} s, after {time.time() - started:.0f} s")
        except Exception as error:
            self.failed = str(error)
            say(f"The film of the pretend phone could not be made: {error}", "problem")
        self.made.set()

    def start(self):
        """Go live on the phone. Every connection starts with the first picture of the film, so its clock starts at 0. (To go on
        in the middle of the film and to repeat it does not work together in ffmpeg: the times jump back at the end.)"""
        if not self.made.wait(240) or self.failed:
            raise RuntimeError(f"there is no film for the pretend phone: {self.failed or 'not ready in 240 s'}")
        log = open(LOGS / "pretend-phone.txt", "a")
        self.zero = time.time()
        self.process = subprocess.Popen(
            [FFMPEG, "-hide_banner", "-loglevel", "warning", "-re", "-stream_loop", "-1", "-i", self.film, "-c", "copy", "-f", "flv", self.url],
            stdin=subprocess.DEVNULL, stdout=log, stderr=log)
        self.wanted = True
        say("Pretend phone on, its clock starts at 0", "camera")

    def stop(self, quiet=False):
        """The phone's app is closed: the connection ends at once."""
        self.wanted = False
        if self.process:
            self.process.send_signal(signal.SIGKILL)
            self.process.wait(10)
            self.process = None
            if not quiet:
                say("Pretend phone off", "camera")

    def hang(self):
        """The phone is too far from the Wi-Fi: nothing comes any more, but nobody tells the iPad."""
        self.wanted = False
        if self.process:
            self.process.send_signal(signal.SIGSTOP)
            self.hung.append(self.process)
            self.process = None
            say("Pretend phone out of reach: its connection stays open, but nothing comes", "camera")

    def let_go(self):
        """The old connection of a phone that was out of reach ends at last."""
        for process in self.hung:
            process.send_signal(signal.SIGKILL)
            process.wait(10)
        self.hung = []


class Follower:
    """Only in the part gopro. The app's pretend Bluetooth GoPro says where it sends its picture (a small file), and the
    picture is really sent there. An address where the iPad is not gets the picture too, and it arrives nowhere."""

    def __init__(self):
        self.url, self.ahead, self.gone = "", 0, None  # gone = an address that does not reach the iPad any more

    def start(self):
        camera.limit = 10000
        threading.Thread(target=self._loop, daemon=True).start()

    def _loop(self):
        while True:
            time.sleep(0.2)
            try:
                state = json.loads((app.documents / "impact-gopro.json").read_text())
            except (OSError, ValueError, TypeError):
                continue
            url = state["url"] if state["status"] in (3, 6) else ""
            if url and url == self.gone:
                url = ""
            ahead = state.get("ahead", 0)
            if (url, ahead) != (self.url, self.ahead):
                self.url, self.ahead = url, ahead
                camera.stop()
                if url:
                    camera.url, camera.ahead = url, ahead
                    camera.start()


class Twitch:
    """The pretend Twitch: ffmpeg waits for the app and keeps all it gets. If nothing comes, MediaMTX is tried."""

    def __init__(self, url=TWITCH_URL, name="twitch"):
        self.starts, self.process, self.stopping, self.mediamtx = [], None, False, None
        self.connected, self.url, self.name = None, url, name

    def start(self):
        threading.Thread(target=self._loop, daemon=True).start()
        threading.Thread(target=self._watch, daemon=True).start()

    def _loop(self):
        number = 0
        while not self.stopping and self.mediamtx is None:
            number += 1
            log = open(LOGS / f"pretend-{self.name}.txt", "a")
            log.write(f"--- waiting for stream {number}\n")
            log.flush()
            self.process = subprocess.Popen(
                [FFMPEG, "-hide_banner", "-nostats", "-loglevel", "info", "-listen", "1", "-analyzeduration", "2M", "-i", self.url,
                 "-map", "0:v?", "-map", "0:a?", "-c", "copy", "-flush_packets", "1", "-f", "flv", str(WORK / f"{self.name}-{number}.flv")],
                stdin=subprocess.DEVNULL, stdout=log, stderr=log)
            self.process.wait()
            time.sleep(0.5)
            if number > 40:
                return

    def _watch(self):
        seen = set()
        while not self.stopping:
            for path in self.files():
                if path.name not in seen and path.stat().st_size > 1000:
                    seen.add(path.name)
                    self.starts.append({"file": path.name, "time": self.connected or time.time()})
                    self.connected = None
                    say(f"Pretend {self.name} gets pictures: {path.name}", self.name)
            time.sleep(0.2)

    def files(self):
        mine = self.name == "youtube"
        return sorted(p for p in WORK.rglob("*") if p.suffix in (".flv", ".mp4") and p.name.startswith("youtube") == mine)

    def got(self):
        return sum(p.stat().st_size for p in self.files())

    def use_mediamtx(self):
        say("ffmpeg as pretend Twitch got nothing, trying MediaMTX")
        tools = OUT.parent / "mediamtx"
        tools.mkdir(exist_ok=True)
        run("brew", "install", "-q", "mediamtx", timeout=120)
        (tools / "test.yml").write_text(
            "rtsp: no\nhls: no\nwebrtc: no\nsrt: no\nrtmp: yes\nrtmpAddress: :1936\npaths:\n  all_others:\n"
            f"    record: yes\n    recordPath: {WORK}/mediamtx-%Y-%m-%d_%H-%M-%S-%f\n    recordFormat: fmp4\n")
        self.mediamtx = "starting"
        self.process.kill()
        time.sleep(1)
        log = open(LOGS / "pretend-twitch.txt", "a")
        self.mediamtx = subprocess.Popen(["mediamtx", tools / "test.yml"], stdin=subprocess.DEVNULL,
                                         stdout=log, stderr=log)

    def stop(self):
        self.stopping = True
        for process in (self.process, self.mediamtx):
            if isinstance(process, subprocess.Popen) and process.poll() is None:
                process.terminate()
                try:
                    process.wait(10)
                except subprocess.TimeoutExpired:
                    process.kill()


camera, twitch, phone = Camera(), Twitch(), Phone()
youtube = Twitch("rtmp://127.0.0.1:1937/live2/aaaa-bbbbcccc-dddd", "youtube")


class App:
    def __init__(self):
        self.device, self.documents, self.pid, self.number, self.crashes, self.launches = "", None, None, 0, 0, 0
        self.latest, self.cameras, self.extra = {}, [], {}

    # ---- simulator
    def choose_device(self):
        devices = json.loads(run("xcrun", "simctl", "list", "-j", "devices", "available", timeout=120) or "{}")
        found = []
        for runtime, items in devices.get("devices", {}).items():
            match = re.search(r"iOS-(\d+)-(\d+)", runtime)
            if match:
                for item in items:
                    if "iPad" in item["name"] and "11" in item["name"]:
                        found.append(((int(match[1]), int(match[2])), "Air" in item["name"], item))
        if found:
            version, _, item = max(found, key=lambda f: (f[0], f[1]))
            say(f"iPad simulator: {item['name']}, iPadOS {version[0]}.{version[1]}")
            return item["udid"]
        types = json.loads(run("xcrun", "simctl", "list", "-j", "devicetypes", timeout=60) or "{}").get("devicetypes", [])
        pads = [t["identifier"] for t in types if "iPad" in t["name"] and "11" in t["name"]]
        say(f"No ready 11-inch iPad, making one: {pads[-1:]}")
        return run("xcrun", "simctl", "create", "Impact test iPad", pads[-1], timeout=90, check=True).strip()

    def boot(self):
        self.device = self.choose_device()
        (WORK / "device.txt").write_text(self.device)
        self.switch_off_services()
        run("xcrun", "simctl", "boot", self.device, timeout=240)
        run("xcrun", "simctl", "bootstatus", self.device, "-b", timeout=360)
        say("The iPad simulator is on")
        run("xcrun", "simctl", "ui", self.device, "appearance", "light", timeout=30)
        self.count_services()
        self.wait_for_calm("after the start of the simulator", 480)

    def switch_off_services(self):
        """News, health, Siri and so on keep GitHub's small Mac busier than the app itself. The simulator reads this
        list when it starts."""
        lines = (HERE / "not_needed_services.txt").read_text().splitlines()
        names = [line.strip() for line in lines if line.startswith("com.apple.")]
        store = Path("/private/var/tmp") / f"com.apple.CoreSimulator.SimDevice.{self.device}" / "disabled.plist"
        store.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
        old = plistlib.loads(store.read_bytes()) if store.exists() else {}
        store.write_bytes(plistlib.dumps({**old, **{name: True for name in names}}))
        say(f"{len(names)} services of the simulated iPad are switched off")

    def count_services(self):
        text = run("xcrun", "simctl", "spawn", self.device, "launchctl", "print-disabled", "system", timeout=60)
        count = len(re.findall(r"=> (?:true|disabled)", text))
        running = len([line for line in run("ps", "-A", "-o", "comm", timeout=20).splitlines() if "RuntimeRoot" in line])
        say(f"The simulator says {count} services are off, {running} of its programs are running")

    def wait_for_calm(self, when, longest):
        """A new simulator is very busy with itself for some minutes. A match on top of that proves nothing."""
        started, calm = time.time(), 0
        while time.time() - started < longest and calm < 3:
            lines = run("top", "-l", "2", "-n", "0", "-s", "4", timeout=40)
            idle = [float(n) for n in re.findall(r"([\d.]+)% idle", lines)]
            calm = calm + 1 if idle and idle[-1] > 45 else 0
            time.sleep(1)
        say(f"The Mac is {'calm' if calm >= 3 else 'STILL BUSY'} {when}, after {time.time() - started:.0f} s")

    def open_the_page(self):
        """The buttons page keeps its names to itself. In the test copy only, the test may look at them."""
        page = APP / "ImpactWeb.bundle" / "control.html"
        text = page.read_text()
        end = "})()</script></body>"
        if "impactTest" not in text:
            assert text.count(end) == 1, "the end of control.html is not as expected"
            names = ",".join(f"{name}:{{get:()=>{name}}}" for name in ("N", "O", "D", "sheet", "act", "send", "store", "draw", "F", "MATCHES", "title", "riyadhDay", "TO", "TQ", "WT"))
            page.write_text(text.replace(end, f"/*impactTest*/Object.defineProperties(window,{{{names}}});" + end))

    def install(self):
        self.open_the_page()
        for attempt in range(3):
            try:
                run("xcrun", "simctl", "install", self.device, APP, timeout=150, check=True)
                break
            except Exception as error:
                say(f"Install try {attempt + 1} failed: {error}")
                time.sleep(5)
        else:
            raise RuntimeError("The app could not be installed")
        for service in ("microphone", "photos-add", "motion"):
            run("xcrun", "simctl", "privacy", self.device, "grant", service, BUNDLE, timeout=30)
        self.documents = Path(run("xcrun", "simctl", "get_app_container", self.device, BUNDLE, "data", timeout=60,
                                  check=True).strip()) / "Documents"
        self.documents.mkdir(parents=True, exist_ok=True)
        say("The app is installed")

    def launch(self):
        self.launches += 1
        environment = dict(os.environ, SIMCTL_CHILD_IMPACT_TEST_HEIGHT=HEIGHT, **self.extra)
        command = ["xcrun", "simctl", "launch", f"--stdout={LOGS.resolve()}/console-{self.launches}.txt",
                   f"--stderr={LOGS.resolve()}/console-errors-{self.launches}.txt", self.device, BUNDLE]
        done = subprocess.run(command, capture_output=True, text=True, timeout=120, env=environment)
        match = re.search(r": (\d+)", done.stdout)
        self.pid = int(match[1]) if match else None
        say(f"App opened (time {self.launches}), process {self.pid} {done.stderr.strip()[-300:]}")
        self.wait("the app answers", lambda s: s.get("overlayPage") is not None, 90)

    def is_alive(self):
        if self.pid is None:
            return False
        try:
            os.kill(self.pid, 0)
            return True
        except ProcessLookupError:
            return False
        except PermissionError:
            return True

    def check_alive(self):
        if self.is_alive():
            return True
        self.crashes += 1
        failures.append("the app closed by itself")
        say(f"PROBLEM: the app closed by itself (number {self.crashes})", "problem")
        if self.crashes <= 3:
            self.pid = None
            self.launch()
        return False

    # ---- talking to the app
    def ask(self, target, text="", timeout=8):
        self.number += 1
        answer = self.documents / "impact-test-out.txt"
        answer.unlink(missing_ok=True)
        temporary = self.documents / "impact-test.tmp"
        temporary.write_text(f"//impact {self.number} {target}\n{text}")
        temporary.rename(self.documents / "impact-test.js")
        end = time.time() + timeout
        while time.time() < end:
            try:
                reply = json.loads(answer.read_text())
                if reply["id"] == str(self.number):
                    return reply["ok"], reply["value"]
            except (FileNotFoundError, ValueError):
                pass
            time.sleep(0.05)
        return False, "no answer"

    def status(self):
        ok, value = self.ask("status")
        self.latest = value if ok and isinstance(value, dict) else {}
        return self.latest

    def page(self):
        """What the buttons page knows (N from the app, O from the scoreboard)."""
        ok, value = self.ask("control", """JSON.stringify({gopro:N.gopro,help:N.goproHelp||'',net:N.net,mbps:+(N.mbps||0).toFixed(2),muted:N.muted,
            replay:N.replay,reel:N.reel,clips:N.clips,live:N.live,twitch:N.twitch,mic:N.mic,sounds:[1,2,3,4].map(k=>D.marks[k].sound),
            screen:O&&O.screen,score:O&&O.S.pts,shown:O&&O.shown,wait:O&&O.wait,match:O&&O.match,sheet,
            intro:!!(O&&O.intro),dots:O&&O.dots||null,note:O&&O.note||'',viewers:N.viewers??null,link:N.link&&{on:N.link.on,url:N.link.url,phones:N.link.phones,err:N.link.err},
            buttons:document.querySelectorAll('[data-a]').length})""")
        try:
            return json.loads(value) if ok else {"error": value}
        except ValueError:
            return {"error": value}

    def tap(self, button, timeout=8):
        ok, value = self.ask("control", """(s=>{const b=document.querySelector('[data-a="'+s+'"]');if(!b)return 'NOT THERE';
            if(b.disabled)return 'DISABLED';b.click();return 'ok'})(%s)""" % json.dumps(button), timeout)
        good = ok and value == "ok"
        say(f"Tap {button}: {value}   [GoPro clock {camera.clock()}]", "tap" if good else "problem")
        if not good:
            failures.append(f"tap {button}: {value}")
        return good

    def has(self, button):
        return self.ask("control", "!!document.querySelector('[data-a=\"%s\"]')" % button)[1] in (1, True, "1", "true")

    def tap_if_there(self, button):
        """For buttons of newer versions. Says so when the button is not there, and does not count it as a problem."""
        if self.has(button):
            return self.tap(button)
        say(f"No button {button} on this page")
        return False

    def js(self, script):
        """A value from the buttons page, as JSON."""
        ok, value = self.ask("control", f"JSON.stringify({script})")
        try:
            return json.loads(value) if ok else None
        except (TypeError, ValueError):
            return None

    def viewers_text(self):
        """All words that viewers can see now, and the words of the replay tag alone."""
        ok, value = self.ask("overlay", """(()=>{const d=sb.contentDocument,w=sb.contentWindow,out=[],g=d.getElementById('tag');
            const seen=e=>{for(;e&&e.nodeType===1;e=e.parentElement){const c=w.getComputedStyle(e);
                if(c.display==='none'||c.visibility==='hidden'||+c.opacity<.2)return false}return true};
            const walk=d.createTreeWalker(d.body,4);while(walk.nextNode()){const t=walk.currentNode,p=t.parentElement;
                if(!t.data.trim()||/^(SCRIPT|STYLE)$/.test(p.tagName))continue;const r=p.getBoundingClientRect();
                if(r.width>0&&r.right>0&&r.left<1920&&r.bottom>0&&r.top<1080&&seen(p))out.push(t.data.trim())}
            const m=document.getElementById('nt');if(m&&getComputedStyle(m).visibility!=='hidden')out.push(m.textContent.trim());return JSON.stringify({all:out.join(' '),tag:g?g.textContent:''})})()""")
        try:
            return json.loads(value) if ok else {"all": "", "tag": "", "error": value}
        except (TypeError, ValueError):
            return {"all": "", "tag": "", "error": str(value)}

    def look(self, name):
        """The finished picture that viewers got at this moment is cut out of the recorded stream later."""
        say(f"Look {name}   [GoPro clock {camera.clock()}]", "look")

    def wait(self, what, test, timeout, needed=True):
        end = time.time() + min(timeout, max(3, DEADLINE - time.time()))
        started = time.time()
        while time.time() < end:
            status = self.status()
            if status and test(status):
                say(f"OK {what}, after {time.time() - started:.1f} s")
                return True
            if not self.is_alive():
                break
            time.sleep(0.2)
        say(f"NOT SEEN: {what}, in {time.time() - started:.0f} s. {json.dumps(self.latest)}", "problem" if needed else "note")
        if needed:
            failures.append(f"not seen: {what}")
        return False

    def wait_page(self, what, test, timeout):
        end = time.time() + timeout
        started = time.time()
        page = {}
        while time.time() < end:
            page = self.page()
            try:
                if test(page):
                    say(f"OK {what}, after {time.time() - started:.1f} s")
                    return page
            except (KeyError, TypeError):
                pass
            time.sleep(0.2)
        say(f"NOT SEEN: {what}, in {timeout} s. {json.dumps(page)}", "problem")
        failures.append(f"not seen: {what}")
        return page

    def picture(self, name):
        if any(thread.is_alive() for thread in self.cameras):
            say(f"Picture {name} left out, the Mac is still busy with the one before")
            return

        def take(path):
            png = WORK / f"{name}.png"
            run("xcrun", "simctl", "io", self.device, "screenshot", "--type=png", png, timeout=25)
            if not png.exists():
                say(f"No picture {name}", "problem")
                return
            size = run("sips", "-g", "pixelWidth", "-g", "pixelHeight", png, timeout=15)
            numbers = [int(n) for n in re.findall(r"pixel\w+: (\d+)", size)]
            turn = []
            if len(numbers) == 2 and numbers[1] > numbers[0]:
                turn = ["-r", "90" if self.latest.get("orientation") == 4 else "270"]
            run("sips", *turn, "-Z", "1600", "-s", "format", "jpeg", "-s", "formatOptions", "75", png, "--out", path, timeout=25)
            png.unlink(missing_ok=True)
        say(f"Picture {name}   [GoPro clock {camera.clock()}]", "picture")
        thread = threading.Thread(target=take, args=(PICTURES / f"{name}.jpg",))
        thread.start()
        self.cameras.append(thread)

    def log_all(self):
        say(f"   app:  {json.dumps(self.status())}")
        say(f"   page: {json.dumps(self.page())}")

    def keep_logs(self):
        source = self.documents and self.documents / "impact-test-log.txt"
        if source and source.exists():
            shutil.copy(source, LOGS / "app-log-full.txt")


app = App()
follower = Follower()


def step(function):
    if time.time() > DEADLINE:
        say(f"SKIPPED {function.__doc__}: no time left", "problem")
        return
    if app.launches and not app.is_alive():
        app.check_alive()
    say(f"=== {function.__doc__}", "step")
    (OUT / "reached.txt").write_text(function.__doc__ + "\n")
    try:
        function()
    except Exception as error:
        failures.append(f"{function.__doc__}: {error}")
        say(f"PROBLEM in this step: {error}\n{traceback.format_exc()}", "problem")


def problem(text):
    failures.append(text)
    say(f"PROBLEM: {text}", "problem")


def mark(button, name, length, player=None):
    """Taps ACE, BLOCK, BOOM or WOW and follows its pop-up and replay."""
    if not app.tap(button):
        return
    app.picture(f"{name}-1-just-tapped")
    if player is not None:
        app.tap(f"who:{button.split(':')[1]}:{player}")
    app.wait(f"{name} pop-up starts (replay waits)", lambda s: "waiting" in s["replay"] or "playing" in s["replay"], 9)
    time.sleep(0.8)
    app.look(f"{name}-pop-up")
    app.picture(f"{name}-2-pop-up")
    shown = app.wait(f"{name} replay on stream", lambda s: "playing" in s["replay"] or "missed" in s["replay"], 10)
    if shown and "missed" in app.latest["replay"]:
        failures.append(f"{name}: replay missed")
        say(f"PROBLEM: {name} replay was missed", "problem")
    time.sleep(1.5)
    app.look(f"{name}-replay")
    if player is not None:
        team = int(button.split(":")[1])
        who = app.js(f"[O.A,O.B][{team}].p{player + 1}") or ""
        told = app.status().get("replayTag")
        if told is None:
            say("No name on the replay in this version")
        elif who and who not in told:
            problem(f"{name}: the app does not know the player ({who}), it says '{told}'")
        elif who and app.js("D.tag"):
            text = app.viewers_text()
            say(f"On the replay: {text}")
            if not any(word in text["tag"] for word in who.split()):
                problem(f"{name}: the player's name ({who}) is not on the replay tag")
    app.picture(f"{name}-3-replay")
    app.wait(f"{name} replay over", lambda s: s["replay"] == "idle", length + 8)
    app.log_all()


def s_boot():
    """1 Start the iPad simulator"""
    app.boot()


def s_install():
    """2 Install the app"""
    app.install()


def s_open():
    """3 Open the app, no camera yet"""
    app.launch()
    app.wait_page("the buttons page and the scoreboard are ready", lambda p: p["score"] and p["buttons"] > 5, 40)
    time.sleep(2)
    app.picture("01-home-no-camera")
    app.log_all()


def s_camera():
    """4 Pretend GoPro on"""
    camera.start()
    app.wait("camera pictures arrive", lambda s: s["cameraActive"] and s["cameraFramesArriving"], 30)
    app.wait_page("the page says the camera is on", lambda p: p["gopro"] == "on", 10)
    app.wait("the recorder keeps the last seconds", lambda s: s["recordingSegments"] >= 3, 25)
    app.picture("02-home-camera-on")
    app.log_all()


def s_sound():
    """5 Give BOOM a sound"""
    shutil.copy(HERE / "boom-tone.wav", app.documents / "boom-tone.wav")
    say(f"Import: {app.ask('sound 3 boom-tone.wav')}")
    app.wait_page("the page shows the sound on BOOM", lambda p: p["sounds"][2] == "boom-tone", 8)
    app.tap("open:marks")
    time.sleep(0.7)
    app.picture("03-sounds-page")
    time.sleep(1)
    app.tap("close")


def s_switches():
    """5b Every new look has its own switch, and all of them are on"""
    keys = ["names", "calm", "intro", "ending", "winner", "colors", "gold", "flip", "tag", "snames", "dot", "duck", "k1"]
    values = app.js("({%s})" % ",".join(f"{key}:D.{key}" for key in keys)) or {}
    say(f"Switches: {values}")
    missing = [key for key in keys if key not in values]
    off = [key for key in keys if values.get(key) is False]
    if missing:
        say(f"Not in this version: {missing}")
    if off:
        problem(f"off at the start: {off}")
    app.tap("open:look")
    time.sleep(0.7)
    app.picture("03b-switches")
    if app.tap_if_there("opt:calm"):
        time.sleep(0.3)
        if app.js("D.calm") == values.get("calm"):
            problem("the switch for the calm moves does nothing")
        app.tap("opt:calm")
    app.tap("close")


def s_live():
    """6 Go live, on Soon"""
    app.tap("golive")
    twitch.connected = time.time() + 0.3
    if not app.wait("connected to the pretend Twitch", lambda s: s["live"] and s["connected"], 20):
        twitch.use_mediamtx()
        app.wait("connected to MediaMTX", lambda s: s["live"] and s["connected"], 25)
    time.sleep(5)
    app.picture("04-live-soon")
    app.log_all()


def s_court():
    """7 Court, and zoom for a moment"""
    app.tap("scr:court")
    if app.js("D.intro"):
        app.wait_page("the match intro plays", lambda p: p["intro"], 12)
        time.sleep(2.5)
        app.look("intro")
        app.picture("05a-intro")
        app.wait_page("the match intro is over", lambda p: not p["intro"], 20)
    time.sleep(4)
    app.look("court")
    app.picture("05-live-court")
    for button, wanted, name in (("zoom:2", "1.20×", "06-zoom"), ("zoom:-2", "1.00×", "06-zoom-back")):
        for _ in range(2):
            app.tap(button)
            time.sleep(0.6)
        time.sleep(1.5)
        ok, value = app.ask("control", "document.querySelector('.zm b').innerText.trim()")
        say(f"Zoom on the live screen: {value}")
        if wanted not in str(value):
            failures.append(f"{name}: the live screen shows {value}, not {wanted}")
        app.picture(name)
    app.tap("open:marks")
    time.sleep(0.6)
    app.picture("06b-sounds-while-live")
    app.tap("delay:1")
    app.tap("delay:-1")
    app.tap("close")
    say(f"GoPro picture: {app.ask('camera 1080')}")
    app.wait("the GoPro is set to 1080", lambda s: s["camRes"] == "1080", 4)
    app.ask("camera 720")
    app.log_all()


def s_points():
    """8 Three plain points"""
    for button in ("pt:0", "pt:1", "pt:0"):
        app.tap(button)
        time.sleep(1.2)
    app.picture("07-points-on-their-way")
    app.wait_page("viewers see 2-1", lambda p: p["shown"]["pts"] == [2, 1], 10)
    time.sleep(0.8)
    app.picture("08-points-shown")


def s_boom():
    """9 BOOM: pop-up, sound, replay"""
    mark("pt:0:3", "09-BOOM", 6)


def s_ace():
    """10 ACE"""
    mark("pt:1:1", "10-ACE", 6, 0)


def s_block():
    """11 BLOCK"""
    mark("pt:0:2", "11-BLOCK", 5, 1)


def s_wow():
    """12 WOW"""
    mark("pt:1:4", "12-WOW", 12)


LOOKS = ("calm", "winner", "ending", "tag", "snames", "dot", "colors", "gold", "flip", "k1")


def looks(on):
    app.ask("control", """(()=>{%s.forEach(k=>{if(k in D&&!!D[k]!==%s)act.opt(k)});draw();return 'ok'})()""" % (json.dumps(LOOKS), "true" if on else "false"))


def s_side_by_side():
    """12a The same points with the new looks off and on, twice, to see if they cost pictures on the stream"""
    for number, on in enumerate((False, True, False, True)):
        looks(on)
        time.sleep(1)
        say(f"=== Looks {'on' if on else 'off'}, turn {number + 1}", "step")
        for button in ("pt:0", "pt:1", "pt:0"):
            app.tap(button)
            time.sleep(1.5)
        app.tap("pt:1:3")
        app.wait("its replay is on stream", lambda s: "playing" in s["replay"], 16)
        app.wait("its replay is over", lambda s: s["replay"] == "idle", 16)
        time.sleep(1)
    say("=== Looks compared", "step")
    for _ in range(16):
        app.tap("undo")
        time.sleep(0.3)
    looks(True)
    time.sleep(1)


def s_again():
    """12b The slider, and the same point again from further back"""
    clips = app.status().get("reelSet", 0)
    app.ask("control", """(()=>{const b=document.querySelector('[data-back]');b.value=16;
        b.dispatchEvent(new Event('input',{bubbles:true}));b.dispatchEvent(new Event('change',{bubbles:true}));return 'ok'})()""")
    app.tap("again")
    app.wait("the longer replay is on stream", lambda s: "playing" in s["replay"], 12)
    time.sleep(1.5)
    app.picture("12b-again")
    started = time.time()
    app.wait("the longer replay is over", lambda s: s["replay"] == "idle", 24)
    say(f"It played {time.time() - started:.0f} s more")
    if time.time() - started < 9:
        failures.append("the longer replay was not longer")
    app.wait("still as many saved replays", lambda s: s["reelSet"] == clips, 8)
    app.ask("control", "D.back=8;store();draw();'ok'")


def s_reel():
    """13 Time-out: all replays again and again, until STOP"""
    app.wait("the four replays are saved", lambda s: s["reelSet"] >= 4, 8)
    app.tap("brk")
    time.sleep(0.4)
    if app.tap_if_there("tm:0"):
        page = app.wait_page("the time-out dot of the first team", lambda p: p["dots"] == [True, False], 5)
    app.wait("reel on stream", lambda s: s["reelOnStream"], 14)
    app.look("time-out")
    app.picture("13-reel-1")
    seen, started = [], time.time()
    while time.time() - started < 56:
        value = str(app.status().get("reel"))
        if not seen or seen[-1] != value:
            seen.append(value)
        if value == "idle":
            failures.append("the time-out replays stopped by themselves")
            break
        time.sleep(0.5)
    say(f"Replays in the time-out: {seen}")
    app.picture("13-reel-2")
    app.log_all()


def s_reel_stop():
    """14 STOP, then play on"""
    app.tap("rstop")
    app.wait("reel stopped", lambda s: s["reel"] == "idle" and not s["reelOnStream"], 8)
    time.sleep(2.5)
    app.look("after-time-out")
    app.picture("14-reel-stopped")
    if app.page().get("dots"):
        app.wait_page("the dot stays for the rest of the set", lambda p: p["dots"] == [True, False], 3)
        app.tap("open:fix")
        time.sleep(0.5)
        app.picture("14b-fix-score")
        if app.tap_if_there("dot:0"):
            app.wait_page("the dot is taken away by hand", lambda p: p["dots"] == [False, False], 4)
            app.tap("dot:0")
        app.tap("close")


def s_note():
    """14c His own short message, shown and hidden. Sun mode"""
    if not app.has("open:note"):
        say("No message box in this version")
    else:
        app.tap("open:note")
        time.sleep(0.5)
        app.picture("14c-message-box")
        words = "Back in 5 minutes"
        app.ask("control", """(()=>{const b=document.querySelector('[data-txt="msg"]');b.value=%s;
            b.dispatchEvent(new Event('input',{bubbles:true}));return 'ok'})()""" % json.dumps(words))
        app.tap("note")
        app.wait_page("the message is on", lambda p: p["note"] == words, 5)
        time.sleep(2)
        app.look("message")
        text = app.viewers_text()
        if words not in text["all"]:
            problem(f"viewers do not see the message: {text}")
        app.picture("14d-message")
        time.sleep(2)
        if not app.has("hide"):
            app.tap("open:note")
            time.sleep(0.5)
        app.tap("hide")
        app.ask("control", "act.close&&act.close();draw();'ok'")
        app.wait_page("the message is off", lambda p: p["note"] == "", 5)
        time.sleep(1.5)
        if words in app.viewers_text()["all"]:
            problem("the message does not go away")
    button = next((b for b in ("sun", "opt:sun") if app.has(b)), None)
    if button is None:
        app.tap("open:look")
        time.sleep(0.4)
        button = next((b for b in ("sun", "opt:sun") if app.has(b)), None)
    if button is None:
        say("No sun mode in this version")
        app.tap_if_there("close")
        return
    app.tap(button)
    time.sleep(0.4)
    app.tap_if_there("close")
    time.sleep(1.5)
    app.picture("14e-sun-mode")
    app.ask("control", "act.sun&&act.sun();draw();'ok'")


def s_dot():
    """14a A short time-out, for the dot that the new set has to clear"""
    app.tap("brk")
    time.sleep(0.4)
    if app.tap_if_there("tm:0"):
        app.wait_page("the time-out dot of the first team", lambda p: p["dots"] == [True, False], 5)
    app.wait("reel on stream", lambda s: s["reelOnStream"], 14)
    app.look("time-out")
    time.sleep(4)
    app.tap("rstop")
    app.wait("reel stopped", lambda s: s["reel"] == "idle" and not s["reelOnStream"], 8)
    time.sleep(2)
    if app.page().get("dots"):
        app.wait_page("the dot stays for the rest of the set", lambda p: p["dots"] == [True, False], 3)


def finish_set(team):
    for _ in range(70):
        if app.ask("control", "O.over?'over':'open'")[1] == "over":
            return
        app.ask("control", f"act.pt({team});'ok'")
        time.sleep(0.25)
    problem("the set does not end")


def reel_must_stop(why):
    app.wait(f"the replays stop {why}", lambda s: s["reel"] == "idle" and not s["reelOnStream"], 6)


def score_to_20():
    """Points for both teams in turn, until they have 20 together in this set."""
    for _ in range(60):
        total = app.js("O.S.pts[O.S.cur][0]+O.S.pts[O.S.cur][1]")
        if total == 20:
            return bool(app.wait_page("viewers see 20 points", lambda p: p["wait"] == [] and sum(p["shown"]["pts"]) == 20, 14))
        if total is None or total > 20:
            break
        app.ask("control", f"act.pt({total % 2});'ok'")
        time.sleep(0.45)
    problem("the score does not get to 20 points")
    return False


def technical_starts(name):
    """The 21st point is a BOOM. The time-out may only come after its replay."""
    app.ask("control", "window.early=0;window.watch21=setInterval(()=>{if(TO&&N.replay.s!=='idle')early=1},100);'ok'")
    mark("pt:0:3", name, 6)
    app.wait("the technical time-out is on stream by itself", lambda s: s["reelOnStream"], 20)
    if app.js("window.early"):
        problem("the technical time-out started before the BOOM replay was over")
    app.ask("control", "clearInterval(watch21);'ok'")
    now = app.js("({TO,TQ,WT,dots:O.dots,pts:O.S.pts[O.S.cur]})") or {}
    say(f"At 21: {now}")
    if not now.get("TO") or not now.get("TQ") or now.get("WT"):
        problem(f"it is not a technical time-out: {now}")
    return now


def s_technical():
    """13b The technical time-out starts by itself at 21 points together, in set 1, while live on the court"""
    if app.js("O.S.cur") != 0 or not score_to_20():
        return
    dots = app.page().get("dots")
    technical_starts("13b-BOOM-21")
    app.tap("undo")
    reel_must_stop("when the 21st point is taken back")
    if app.js("TO"):
        problem("the time-out is still on after Undo")
    time.sleep(3)
    technical_starts("13c-BOOM-21-again")
    if app.page().get("dots") != dots:
        problem(f"the technical time-out set a dot: {app.page().get('dots')}, before {dots}")
    time.sleep(3)
    app.look("technical-time-out")
    app.picture("13c-technical-time-out")
    text = app.viewers_text()
    if "TECHNICAL" not in text["all"]:
        problem(f"viewers do not read technical time-out: {text}")
    time.sleep(12)
    if not app.js("TO"):
        problem("the technical time-out ended by itself")
    app.tap("rstop")
    reel_must_stop("with STOP")
    time.sleep(8)
    if app.js("TO") or app.status().get("reel") != "idle":
        problem("the technical time-out started a second time")


def s_set_end():
    """18a The set ends: winner, summary, then replays by themselves until STOP"""
    finish_set(0)
    app.wait_page("viewers see the end of the set", lambda p: p["wait"] == [], 12)
    time.sleep(1.5)
    app.look("set-winner")
    app.picture("18a-set-winner")
    time.sleep(6)
    app.look("set-end")
    app.wait("the replays start by themselves", lambda s: s["reelOnStream"], 45)
    time.sleep(3)
    app.look("set-end-replays")
    app.picture("18b-replays-by-themselves")
    app.tap("rstop")
    reel_must_stop("with STOP")
    time.sleep(12)
    if app.status().get("reel") != "idle":
        problem("the replays started again after STOP")


def s_set_2():
    """18b Set 2: names, then undo of the last point and Start next set both stop the replays"""
    app.tap("next")
    app.wait_page("viewers see set 2", lambda p: p["shown"]["cur"] == 1, 10)
    time.sleep(1.5)
    app.look("set-2-names")
    app.picture("18c-set-2-names")
    if any(app.page().get("dots") or []):
        problem("the time-out dots are not cleared in the new set")
    time.sleep(5)
    mark("pt:0:1", "18c-ACE-set-2", 6, 0)
    finish_set(1)
    app.wait("the replays start by themselves", lambda s: s["reelOnStream"], 45)
    app.tap("undo")
    reel_must_stop("when the last point is undone")
    time.sleep(1)
    finish_set(1)
    app.wait("the replays start by themselves again", lambda s: s["reelOnStream"], 45)
    time.sleep(1)


def s_set_3():
    """18c The deciding set and the end of the match"""
    app.tap("next")
    reel_must_stop("when the next set starts")
    time.sleep(6)
    app.look("deciding-set")
    app.picture("18d-deciding-set")
    finish_set(0)
    app.wait_page("the match is over", lambda p: p["wait"] == [], 12)
    time.sleep(6)
    app.look("match-end")
    app.picture("18e-match-end")
    app.wait("the best plays start by themselves", lambda s: s["reelOnStream"], 45)
    time.sleep(3)
    app.picture("18f-best-plays")
    app.tap("rstop")
    reel_must_stop("with STOP")
    time.sleep(2.5)
    app.look("after-best-plays")
    app.log_all()


def s_two_sets():
    """18c1 A quick match in two sets, with the best plays at the end"""
    finish_set(0)
    app.wait_page("viewers see the end of the set", lambda p: p["wait"] == [], 12)
    time.sleep(3)
    app.tap("next")
    app.wait_page("viewers see set 2", lambda p: p["shown"]["cur"] == 1, 10)
    time.sleep(3)
    finish_set(0)
    app.wait_page("the match is over", lambda p: p["wait"] == [], 12)
    time.sleep(5)
    app.look("match-end-two-sets")
    app.picture("18e2-match-end-two-sets")
    app.wait("the best plays start by themselves", lambda s: s["reelOnStream"], 45)
    time.sleep(2)
    app.tap("rstop")
    reel_must_stop("with STOP")
    time.sleep(2)


def bytes_sent():
    return app.status().get("sentBytes", 0)


def s_share_live():
    """18c2 Share times while live, right after the match: the stream must not notice"""
    if not app.has("share"):
        app.tap("open:matches")
        time.sleep(0.5)
    before = bytes_sent()
    if not app.tap("share"):
        return
    time.sleep(3)
    app.picture("18f2-share-while-live")
    middle = bytes_sent()
    time.sleep(3)
    after = bytes_sent()
    state = app.status()
    say(f"Sent while the share page is open: {before} {middle} {after}, live {state.get('live')}, fps {state.get('fps')}")
    if not (before < middle < after) or not state.get("live") or not state.get("connected"):
        problem("the stream stops while the times are shared")
    app.ask("dismiss")
    time.sleep(1.5)
    app.tap_if_there("close")
    ok, text = app.ask("events")
    head = str(text).splitlines()[:4]
    say(f"The file: {head}")
    if "Match" not in head[0]:
        problem("the file does not say the match")


def s_camera_stop():
    """18d2 Stop camera while live, a wait longer than the app's own 95 s, then start again"""
    if not app.has("camstop"):
        say("No Stop camera in this version")
        return
    app.tap("scr:court")
    time.sleep(1)
    app.tap("camstop")
    time.sleep(1)
    if app.status().get("camStopped"):
        problem("one tap stops the camera")
    app.picture("18i-stop-camera-one-tap")
    app.tap("camstop")
    app.wait("the camera is stopped", lambda s: s["camStopped"], 4)
    app.wait_page("viewers see 'back in a moment' at once", lambda p: p["screen"] == "away", 3)
    time.sleep(2)
    if app.page()["screen"] != "away":
        problem("the court comes back while the GoPro is still stopping")
    camera.stop()
    time.sleep(3)
    app.look("camera-stopped")
    app.picture("18j-camera-stopped")
    app.tap("scr:next")
    time.sleep(4)
    if app.page()["screen"] != "next":
        problem("Next does not stay on while the camera is stopped")
    app.tap("scr:court")
    app.wait_page("Court shows 'back in a moment' while the camera is stopped", lambda p: p["screen"] == "away", 4)
    sent = []
    for _ in range(10):
        time.sleep(10)
        state = app.status()
        sent.append(state.get("sentBytes", 0))
        if not state.get("live") or not state.get("connected") or not state.get("camStopped"):
            problem(f"while the camera is stopped: {state}")
            break
    say(f"Sent every 10 s with no camera: {[b - a for a, b in zip(sent, sent[1:])]}")
    if any(b <= a for a, b in zip(sent, sent[1:])):
        problem("Twitch gets nothing while the camera is stopped")
    app.tap("pt:0")
    app.wait_page("the score still works", lambda p: p["wait"] == [], 10)
    app.tap("gopro")
    time.sleep(3)
    app.picture("18k-camera-starting")
    if app.page()["screen"] != "away":
        problem("the court shows before the camera is back")
    camera.start()
    app.wait_page("viewers see the court again", lambda p: p["screen"] == "court" and p["gopro"] == "on", 30)
    time.sleep(8)
    app.picture("18l-camera-back")
    mark("pt:0:3", "18m-BOOM-after-camera-stop", 6)


def http(method, url, body=None, timeout=6):
    """What a phone would do. Gives the status (0 = nobody answers) and the text."""
    request = urllib.request.Request(url, method=method, data=None if body is None else json.dumps(body).encode())
    try:
        with urllib.request.build_opener(urllib.request.ProxyHandler({})).open(request, timeout=timeout) as answer:
            return answer.status, answer.read().decode("utf8", "replace")
    except urllib.error.HTTPError as error:
        return error.code, ""
    except Exception as error:
        return 0, str(error)


def link_address():
    """The page's own address, but always through this Mac itself."""
    link = app.js("N.link") or {}
    match = re.match(r"https?://[^/:]+:?(\d*)(/\S*)", link.get("url") or "")
    return f"http://127.0.0.1:{match[1] or 80}{match[2].rstrip('/')}" if match else ""


def s_link():
    """18d The friend's link: right code, wrong code, one tap counted once, undo, new code, off"""
    if not app.has("open:link"):
        app.tap("open:marks")
        time.sleep(0.4)
    if not app.has("open:link"):
        say("No friend's link in this version")
        app.tap_if_there("close")
        return
    app.tap("open:link")
    time.sleep(0.5)
    if (app.js("N.link") or {}).get("on"):
        problem("the friend's link is on without being switched on")
    app.tap("link")
    app.wait_page("the link has an address", lambda p: p["link"]["on"] and p["link"]["url"] and not p["link"]["err"], 12)
    time.sleep(0.6)
    app.picture("18g-link")
    base = link_address()
    if not base:
        problem("the friend's link has no address")
        app.tap("close")
        return
    root = base.rsplit("/", 1)[0]
    status, text = http("GET", base)
    say(f"Right code: {status}, {len(text)} letters")
    if status != 200 or "<" not in text or len(text) < 500:
        problem(f"the friend's page does not open: {status}")
    status, _ = http("GET", root + "/wrongcod")
    say(f"Wrong code: {status}")
    if status == 200:
        problem("a wrong code opens the friend's page")
    status, _ = http("POST", root + "/wrongcod/tap", {"id": "test-wrong-1", "a": "pt:0:0"})
    if status == 200:
        problem("a wrong code can score")
    status, text = http("GET", base + "/state")
    say(f"State for the phone: {status} {text[:400]}")
    if status != 200:
        problem("the phone gets no score")
    app.tap("close")
    app.ask("control", "act.close&&act.close();draw();'ok'")
    score = lambda p: p["score"][p["shown"]["cur"]]
    before = score(app.page())

    def tap(number, action):
        started = time.time()
        status, text = http("POST", base + "/tap", {"id": f"test-tap-{number}", "a": action})
        say(f"Phone taps {action} (id {number}): {status} {text[:120]}, {time.time() - started:.2f} s", "tap")
        return status, text

    tap(1, "pt:0:0")
    app.wait_page("one point from the phone", lambda p: score(p) == [before[0] + 1, before[1]], 5)
    app.picture("18h-from-the-phone")
    tap(1, "pt:0:0")
    time.sleep(2)
    if score(app.page()) != [before[0] + 1, before[1]]:
        problem("the same tap of the phone counts twice")
    if tap(2, "match:120")[0] == 200:
        problem("the phone can do more than score")
    tap(3, "undo")
    app.wait_page("undo from the phone", lambda p: score(p) == before, 5)
    tap(4, "pt:1:3")
    app.wait("BOOM from the phone shows its replay", lambda s: "playing" in s["replay"], 20)
    app.wait("the replay is over", lambda s: s["replay"] == "idle", 16)
    tap(5, "timeout:1")
    app.wait("time-out from the phone plays the replays", lambda s: s["reelOnStream"], 16)
    say(f"Dots: {app.page().get('dots')}")
    tap(6, "playon")
    reel_must_stop("with Play on from the phone")
    http("GET", base + "/state")
    time.sleep(1.2)
    say(f"Link: {app.page().get('link')}")
    app.tap("open:link") if app.has("open:link") else (app.tap("open:marks"), time.sleep(0.4), app.tap("open:link"))
    time.sleep(0.5)
    if app.tap_if_there("linknew"):
        time.sleep(0.3)
        app.tap("linknew")
        app.wait_page("a new code", lambda p: p["link"]["url"] and not p["link"]["url"].endswith(base.rsplit("/", 1)[1]), 8)
        time.sleep(1)
        if http("GET", base)[0] == 200:
            problem("the old code still works after a new one")
        if http("GET", link_address())[0] != 200:
            problem("the new code does not work")
    app.tap("link")
    app.wait_page("the link is off", lambda p: not p["link"]["on"], 6)
    time.sleep(1)
    status, _ = http("GET", base, timeout=3)
    say(f"After switching off: {status}")
    if status:
        problem("the friend's page still answers after switching off")
    app.tap("close")


def s_practice():
    """19b Practice: a private stream that nobody sees"""
    ok, text = app.ask("events")
    (OUT / "events.csv").write_text(str(text))
    lines = str(text).splitlines()
    say(f"Saved tap times: {len(lines)} lines, first {lines[:3]}, last {lines[-2:]}")
    if len(lines) < (6 if PART else 20) or "ACE" not in str(text):
        failures.append("the tap times are not all there")
    app.tap("practice")
    twitch.connected = time.time() + 0.3
    app.wait("practice is live", lambda s: s["live"] and s["connected"], 25)
    app.wait("the app says practice", lambda s: str(s["practice"]).lower() in ("1", "true"), 4)
    time.sleep(3)
    app.picture("20b-practice")
    app.ask("control", """(()=>{const b=document.querySelector('.end');
        b&&b.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}));return 'ok'})()""")
    app.wait("practice is ended", lambda s: not s["live"], 8)
    time.sleep(2)


def s_undo():
    """15 Undo: a plain point, then WOW"""
    before = app.page()
    app.tap("pt:0")
    time.sleep(1.2)
    app.tap("undo")
    app.wait_page("the plain point is gone", lambda p: p["score"] == before["score"], 6)
    clips = app.status().get("reelSet", 0)
    app.tap("undo")
    app.wait("the WOW replay is gone too", lambda s: s["reelSet"] == clips - 1, 6)
    app.picture("15-after-undo")
    app.log_all()


def s_camera_lost():
    """16 GoPro off for 8 s and on again"""
    camera.stop()
    lost = time.time()
    app.wait_page("viewers see 'back in a moment'", lambda p: p["screen"] == "away", 9)
    time.sleep(1.5)
    app.picture("16-camera-lost")
    time.sleep(max(0, lost + 8 - time.time()))
    camera.start()
    app.wait_page("viewers see the court again", lambda p: p["screen"] == "court" and p["gopro"] == "on", 25)
    app.picture("17-camera-back")
    app.log_all()


def s_boom_again():
    """17 BOOM after the camera came back"""
    time.sleep(6)
    mark("pt:0:3", "18-BOOM-again", 6)


def s_mute():
    """18 Court sound on: BOOM over it, then the GoPro drops and comes back (GoPro 600 Hz, iPad microphone 300 Hz)"""
    app.tap("mute")
    time.sleep(4)
    app.picture("19-court-sound-on")
    mark("pt:0:3", "19-BOOM-court-sound-on", 6)
    time.sleep(2)
    camera.stop()
    time.sleep(8)
    camera.start()
    app.wait_page("viewers see the court again", lambda p: p["screen"] == "court" and p["gopro"] == "on", 25)
    time.sleep(6)
    mark("pt:0:3", "19-BOOM-after-drop", 6)
    time.sleep(2)
    app.tap("mute")
    app.wait("muted again", lambda s: s["muted"], 5)
    time.sleep(1.5)


def s_schedule():
    """18b Thursday's match list, the Next screen and its countdown"""
    app.tap("open:matches")
    app.tap("day:2026-12-31")
    time.sleep(0.6)
    ok, value = app.ask("control", "JSON.stringify([...document.querySelectorAll('.list button')].map(b=>b.innerText.replace(/\\s+/g,' ').trim()))")
    say(f"Match list: {value}")
    app.picture("19b-match-list")
    time.sleep(2)
    app.tap("match:118")
    time.sleep(0.4)
    app.tap("match:118")
    app.wait_page("the match is changed, 0-0", lambda p: p["match"] == 118 and p["score"][0] == [0, 0], 6)
    app.tap("scr:next")
    read = "sc.contentDocument.getElementById('s').innerText.replace(/\\s+/g,' ')"
    time.sleep(3)
    say(f"Next, now: {app.ask('overlay', read)}")
    app.picture("19c-next")
    time.sleep(2)
    app.ask("overlay", "{const w=sc.contentWindow,t=Date.now(),z=Date.parse('2026-12-31T10:45:00+03:00');"
                       "w.realNow=w.Date.now;w.Date.now=()=>z+(Date.now()-t);'ok'}")
    time.sleep(3)
    first = app.ask("overlay", read)
    say(f"Next, with the clock on Thursday 10:45 AM: {first}")
    app.picture("19d-next-countdown")
    time.sleep(3)
    second = app.ask("overlay", read)
    say(f"Next, three seconds later: {second}")
    app.look("next")
    # In the look "under the lights" every digit of the countdown stands alone: 4 4 : 5 8
    if "بعد 44:" not in re.sub(r"(?<=[\d:]) (?=[\d:])", "", str(first[1])) or first == second:
        failures.append("the countdown on Next is not right")
    app.ask("overlay", "{const w=sc.contentWindow;w.Date.now=w.realNow;'ok'}")
    app.tap("scr:court")
    time.sleep(2)
    app.wait_page("no intro any more", lambda p: not p["intro"], 20)
    viewers = app.page().get("viewers")
    say(f"Viewer count without a Twitch sign-in: {viewers}")
    if viewers not in (None, -1):
        problem(f"the viewer count is {viewers} without a sign-in")


def s_end():
    """19 End the stream by holding the button"""
    ok, value = app.ask("control", """(()=>{const b=document.querySelector('.end');if(!b)return 'NOT THERE';
        b.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}));return 'ok'})()""")
    say(f"Hold 'Hold to end': {value}")
    app.wait("the stream is ended", lambda s: not s["live"], 8)
    time.sleep(1.5)
    app.picture("20-ended")
    app.log_all()


def s_picture():
    """20 Change the picture to the other size, go live again for a few seconds, change it back"""
    old = app.status().get("resolution")
    new = "1080" if "720" in str(old) else "720"
    say(f"Now {old}, changing to {new}: {app.ask('picture ' + new)}")
    app.wait("the picture has the other size", lambda s: s["resolution"].endswith("x" + new), 8)
    app.wait("the recorder starts again", lambda s: s["recordingSegments"] < 15, 60)
    app.wait("the camera and the recorder still work", lambda s: s["cameraFramesArriving"] and s["recorderRunning"]
             and 4 <= s["recordingSegments"] and float(s["recordingAge"]) < 4, 60)
    app.wait("still muted", lambda s: s["muted"], 3)
    app.tap("golive")
    twitch.connected = time.time() + 0.3
    app.wait("live again", lambda s: s["live"] and s["connected"], 45)
    if str(app.status().get("practice")).lower() in ("1", "true"):
        failures.append("a real stream says practice")
    app.tap("scr:court")
    time.sleep(3)
    app.picture("21-other-size-court")
    mark("pt:1:3", "22-BOOM-other-size", 6)
    say(f"Changing while live must do nothing: {app.ask('picture ' + ('720' if new == '1080' else '1080'))}")
    app.wait("the size did not change while live", lambda s: s["resolution"].endswith("x" + new), 3)
    app.ask("control", """(()=>{const b=document.querySelector('.end');
        b&&b.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}));return 'ok'})()""")
    app.wait("the stream is ended", lambda s: not s["live"], 8)


# ---- the part gopro: the pretend GoPro also has a Bluetooth side, and everything that went wrong at the court happens here
OLD_PLACE = "rtmp://127.0.0.1:1999/live/gopro"  # nobody is there


def gopro(what=""):
    ok, value = app.ask("gopro " + (what or "status"))
    return value if ok and isinstance(value, dict) else {}


def picture_back(what, seconds, before=None):
    """The picture must come back by itself, with a new address given to the GoPro."""
    if before is not None:
        end = time.time() + 12
        while time.time() < end and app.status().get("cameraFramesArriving"):
            time.sleep(0.3)
    started = time.time()
    good = app.wait(what, lambda s: s["cameraActive"] and s["cameraFramesArriving"], seconds)
    now = gopro()
    say(f"   {what}: {'picture' if good else 'NO PICTURE'} after {time.time() - started:.0f} s, GoPro {json.dumps(now)}")
    if before is not None and good and now.get("configurations", 0) <= before.get("configurations", 0):
        problem(f"{what}: the GoPro did not get a new address")
    if good and now.get("text") != "Streaming":
        problem(f"{what}: the picture is there, but Status says {now.get('text')}")
    return good


def g_open():
    """3 Open the app with a chosen GoPro that is off"""
    app.extra = {"SIMCTL_CHILD_IMPACT_TEST_GOPRO": "1"}
    follower.start()
    app.launch()
    app.wait_page("the buttons page and the scoreboard are ready", lambda p: p["score"] and p["buttons"] > 5, 40)
    app.log_all()


def g_first():
    """4 Start camera the first time"""
    app.tap("gopro")
    time.sleep(2)
    app.picture("01-connecting")
    picture_back("the first picture", 40)
    app.picture("02-camera-on")
    app.ask("setup")
    time.sleep(1.5)
    app.picture("03-setup-status-streaming")
    time.sleep(1)
    app.ask("dismiss")


def g_restart():
    """5 Restart with the picture on"""
    before = gopro()
    app.tap("gopro")
    picture_back("picture after Restart", 45, before)


def g_old_by_itself():
    """6 The fault of Dec 31: the GoPro is still live to an old address, and the app starts it again by itself"""
    before = gopro("live " + OLD_PLACE)
    picture_back("picture after an old stream", 50, before)
    if gopro().get("stopsWhileLive", 0) <= before.get("stopsWhileLive", 0):
        problem("the old stream was not stopped first")


def g_old_tap():
    """7 The same, but he taps the button himself, and once more right after"""
    before = gopro("live " + OLD_PLACE)
    app.wait_page("the page says connecting", lambda p: p["gopro"] == "try", 12)
    app.tap("gopro")
    time.sleep(2)
    app.tap("gopro")
    time.sleep(1.5)
    app.picture("04-second-tap")
    time.sleep(1)
    app.ask("dismiss")
    picture_back("picture after his tap", 45, before)


def leave(seconds):
    say(f"He opens the iPad's Settings for {seconds} s")
    run("xcrun", "simctl", "launch", app.device, "com.apple.Preferences", timeout=30)
    time.sleep(seconds)
    done = run("xcrun", "simctl", "launch", app.device, BUNDLE, timeout=60)
    say(f"Back in the app {done.strip()}")
    time.sleep(1)
    app.ask("orient")


def g_leave():
    """8 Leave the app while the camera is on, come back: once long, once short, once while it is starting"""
    for seconds in (15, 2):
        leave(seconds)
        picture_back(f"picture after {seconds} s in Settings", 50)
    app.tap("gopro")
    time.sleep(6)
    leave(8)
    picture_back("picture after leaving during the start", 60)


def g_wifi():
    """9 The iPad's Wi-Fi goes away and comes back with another address"""
    address = run("ipconfig", "getifaddr", "en0").strip() or run("ipconfig", "getifaddr", "en1").strip()
    say(f"The Mac has {'an address' if address else 'NO address'} on its network")
    before = gopro()
    follower.gone = before.get("url")
    gopro("wifi")
    page = app.wait_page("the page says that the iPad is not on Wi-Fi", lambda p: p["gopro"] == "try" and p["help"] == "nowifi", 15)
    app.picture("05-no-wifi")
    time.sleep(3)
    now = gopro("wifi " + (address or "localhost"))
    picture_back("picture on the new address", 50, now)
    if (address or "localhost") not in gopro().get("url", ""):
        problem("the GoPro still has the old address")
    follower.gone = None


def g_no_picture():
    """10 The GoPro says that it is live, but no picture comes"""
    gopro("mute")
    app.tap("gopro")
    end = time.time() + 40
    texts, wrong = [], 0
    while time.time() < end:
        now = gopro()
        if now.get("text") not in texts:
            texts.append(now.get("text"))
        wrong = wrong + 1 if now.get("text") == "Streaming" and not app.status().get("cameraFramesArriving") else 0
        if wrong == 3:
            problem("Status says Streaming without a picture")
        if app.page().get("help") == "nopic":
            break
        time.sleep(1)
    say(f"Status said: {texts}")
    app.wait_page("the page says that no picture comes", lambda p: p["help"] == "nopic", 15)
    app.picture("06-no-picture-help")
    time.sleep(2)
    gopro("unmute")
    picture_back("picture when the GoPro sends again", 70)
    app.wait_page("the help is gone", lambda p: p["help"] == "" and p["gopro"] == "on", 8)


def g_ahead():
    """10b The GoPro reconnects by itself, and its clock goes on from two minutes"""
    before = gopro("ahead 120")
    say("The clock of the pretend GoPro is 120 s ahead")
    time.sleep(1.5)
    app.wait("the picture is shown", lambda s: s["cameraActive"] and s["cameraFramesArriving"], 25)
    app.wait_page("the page says that the camera is on", lambda p: p["gopro"] == "on", 5)
    time.sleep(3)
    app.picture("06b-clock-ahead")
    now = gopro()
    if now.get("configurations") != before.get("configurations"):
        problem("the camera was started again although its picture was there")


def g_decoder():
    """10c The iPad's video decoder can't start at first"""
    gopro("nodecoder 3")
    app.tap("gopro")
    picture_back("picture although the decoder failed three times", 50, gopro())


def g_off():
    """11 The GoPro is off, then on"""
    gopro("off")
    app.wait_page("the page says that it can't find the GoPro", lambda p: p["help"] == "find", 50)
    app.picture("07-cannot-find")
    time.sleep(2)
    gopro("on")
    picture_back("picture when the GoPro is on again", 50)


def g_closed():
    """12 The app is swiped away while the GoPro stays live, then opened again"""
    say(f"Before: {json.dumps(gopro())}")
    run("xcrun", "simctl", "terminate", app.device, BUNDLE, timeout=30)
    time.sleep(4)
    app.launch()
    picture_back("picture after opening the app again", 50)


def g_480():
    """13 The small Twitch picture, live, and leaving the app while live"""
    app.ask("picture 480")
    app.wait("the picture is 480", lambda s: s["resolution"] == "854x480", 8)
    picture_back("picture after the change to 480", 50)
    app.wait("the recorder works", lambda s: s["recorderRunning"] and s["recordingSegments"] >= 4 and float(s["recordingAge"]) < 4, 70)
    app.tap("golive")
    twitch.connected = time.time() + 0.3
    app.wait("live", lambda s: s["live"] and s["connected"], 25)
    app.tap("scr:court")
    time.sleep(8)
    app.picture("08-live-480")
    app.look("live at 480")
    mark("pt:1:3", "09-BOOM-480", 6)
    before = gopro()
    leave(6)
    time.sleep(3)
    now = gopro()
    if now.get("configurations") != before.get("configurations"):
        say("The camera was started again after leaving while live")
    picture_back("picture after leaving while live", 40)
    app.wait("still live", lambda s: s["live"] and s["connected"], 20)
    say("The GoPro falls back to an old address while live")
    before = gopro("live " + OLD_PLACE)
    picture_back("picture while live after an old stream", 50, before)
    time.sleep(6)


def g_old_way():
    """14 Proof: the old way of starting gets stuck, as it did at the court"""
    gopro("live " + OLD_PLACE)
    run("xcrun", "simctl", "terminate", app.device, BUNDLE, timeout=30)
    time.sleep(3)
    app.extra["SIMCTL_CHILD_IMPACT_TEST_OLD_START"] = "1"
    app.launch()
    end, since = time.time() + 30, None
    now = {}
    while time.time() < end and not (since and time.time() - since > 8):
        now = gopro()
        stuck = now.get("state") == "streaming" and now.get("status") != 3 and now.get("configurations") == 0
        since = (since or time.time()) if stuck else None
        time.sleep(0.5)
    say(f"With the old way: {json.dumps(now)}")
    if since:
        say("OK the old way is stuck: the app thinks it streams, the GoPro got no address")
    else:
        problem("the old way did not get stuck, so this test does not show the fault")


def g_old_clock():
    """15 Proof: with the old way a picture with a clock ahead arrives, but is never shown"""
    good = gopro().get("url", "")
    gopro("live " + CAMERA_URL)
    app.wait("the picture is there with a normal clock", lambda s: s["cameraActive"] and s["cameraFramesArriving"], 40)
    say(f"GoPro before: {json.dumps(gopro())} {good}")
    gopro("ahead 120")
    time.sleep(4)
    seen = []
    for _ in range(12):
        time.sleep(1.5)
        state = app.status()
        seen.append((bool(state.get("cameraFramesArriving")), bool(state.get("cameraActive")), app.page().get("gopro")))
    say(f"Pictures arrive, shown, page: {seen}")
    app.picture("10-old-way-hidden-picture")
    time.sleep(2)
    hidden = [one for one in seen if one == (True, False, "try")]
    if len(hidden) >= 6 and seen[0] == (True, False, "try"):
        say(f"OK the old way hides a picture that arrives, for {len(hidden)} looks of about 2 s")
    else:
        problem("the old way did not hide the picture, so this test does not show the fault")


# ---- the part both: YouTube alone, then Twitch and YouTube together
YOUTUBE_URL = "rtmp://127.0.0.1:1937/live2/"


def answer(command):
    ok, value = app.ask(command)
    return ok, value if isinstance(value, dict) else {"value": value}


def check(what, good, got=""):
    if good:
        say(f"OK {what}")
    else:
        problem(f"{what}: {json.dumps(got, ensure_ascii=False)[:400]}")


def go_live():
    """The red button. On YouTube, far from the time of a match, it wants a second tap."""
    app.tap("golive")
    time.sleep(0.6)
    if app.js("document.querySelector('.golive')?.innerText.includes('Tap again')"):
        check("one tap far from a match does not start YouTube", not app.status().get("live"), app.latest.get("live"))
        app.tap("golive")
        return 2
    return 1


def hold_to_end():
    app.ask("control", """(()=>{const b=document.querySelector('.end');
        b&&b.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}));return 'ok'})()""")


def t_youtube():
    """Y1 YouTube alone: its own key, live, and the Twitch key stays"""
    youtube.start()
    ok, v = answer("destination youtube")
    check("YouTube starts without a key", v.get("destination") == "youtube" and v.get("url") == YOUTUBE_URL and v.get("twitch") == "testkey", v)
    app.wait_page("the page asks for the YouTube key", lambda p: p["twitch"] == "" and app.js("N.dest") == "youtube", 5)
    app.picture("30-youtube-no-key")
    time.sleep(2)
    app.ask("setup")
    time.sleep(2)
    app.picture("31-youtube-setup")
    time.sleep(1)
    app.ask("dismiss")
    time.sleep(1)
    ok, v = answer("key youtube rtmps://a.rtmps.youtube.com/live2")
    check("an address is not taken as a key", not ok, v)
    ok, v = answer("key youtube  rtmps://a.rtmps.youtube.com/live2/aaaa-bbbb cccc-dddd ")
    check("the YouTube key is saved", ok and v.get("url") == YOUTUBE_URL + "aaaa-bbbbcccc-dddd", v)
    app.wait_page("the page knows the key", lambda p: p["twitch"] == "key", 5)
    check("no practice button on YouTube", not app.has("practice"))
    app.ask("control", "webkit.messageHandlers.impact.postMessage(JSON.stringify({t:'go',title:'x',practice:true}));'ok'")
    time.sleep(2)
    check("a practice never goes to YouTube", not app.status().get("live"), app.latest)
    go_live()
    app.wait("live on YouTube", lambda s: s["live"] and s["connected"] and not s["practice"], 25)
    ok, v = answer("destination twitch")
    check("no change while live", v.get("destination") == "youtube", v)
    time.sleep(8)
    app.picture("33-youtube-live")
    check("YouTube gets pictures", youtube.got() > 200000, youtube.got())
    check("Twitch gets nothing", twitch.got() == 0, twitch.got())
    hold_to_end()
    app.wait("YouTube is ended", lambda s: not s["live"], 8)
    ok, v = answer("destination twitch")
    check("the Twitch key is still there", v.get("url") == TWITCH_URL, v)


def t_both():
    """Y2 Both at once: each one drops and comes back alone, and End ends both for good"""
    ok, v = answer("destination both")
    check("both can be chosen", v.get("destination") == "both", v)
    app.picture("34-both-home")
    time.sleep(3)
    old = youtube.got()
    app.tap("practice")
    app.wait("practice is live", lambda s: s["live"] and s["connected"], 25)
    time.sleep(8)
    check("a practice sends nothing to YouTube", youtube.got() == old, youtube.got() - old)
    hold_to_end()
    app.wait("practice is ended", lambda s: not s["live"], 8)
    time.sleep(2)
    go_live()
    twitch.connected = time.time() + 0.3
    app.wait("live on both", lambda s: s["live"] and s["net"] not in ("lost", "key") and s["second"] == "ok", 30)
    app.tap("scr:court")
    time.sleep(8)
    app.picture("35-both-live")

    def grows(seconds=6):
        a = twitch.got(), youtube.got()
        time.sleep(seconds)
        b = twitch.got(), youtube.got()
        return b[0] - a[0], b[1] - a[1]
    got = grows()
    check("both get pictures", min(got) > 50000, got)
    answer("connection youtube off")
    app.wait("the app says that YouTube dropped", lambda s: s["second"] == "lost", 12)
    time.sleep(1)
    app.picture("36-youtube-dropped")
    got = grows()
    check("Twitch goes on without YouTube", got[0] > 50000 and app.status().get("net") not in ("lost", "key"), got)
    answer("connection youtube on")
    app.wait("YouTube is back", lambda s: s["second"] == "ok", 25)
    time.sleep(3)
    got = grows()
    check("both get pictures again", min(got) > 50000, got)
    answer("connection twitch off")
    app.wait("the app says that Twitch dropped", lambda s: s["net"] == "lost", 15)
    time.sleep(1)
    app.picture("37-twitch-dropped")
    got = grows()
    check("YouTube goes on without Twitch", got[1] > 50000 and app.status().get("second") == "ok", (got, app.latest))
    answer("connection twitch on")
    app.wait("Twitch is back", lambda s: s["net"] not in ("lost", "key"), 25)
    mark("pt:0:3", "38-BOOM-both", 6)
    answer("connection youtube cut")
    answer("connection twitch cut")
    time.sleep(1)
    hold_to_end()
    app.wait("both are ended", lambda s: not s["live"], 8)
    time.sleep(3)
    a = len(youtube.files()), len(twitch.files()), youtube.got(), twitch.got()
    time.sleep(14)
    b = len(youtube.files()), len(twitch.files()), youtube.got(), twitch.got()
    check("nothing goes live again after End", a == b, (a, b))


def t_drop():
    """Y3 Twitch alone drops for 12 s and comes back"""
    answer("destination twitch")
    go_live()
    app.wait("live on Twitch", lambda s: s["live"] and s["connected"], 25)
    time.sleep(3)
    answer("connection twitch off")
    app.wait("the app says that the internet dropped", lambda s: s["net"] == "lost", 15)
    time.sleep(12)
    answer("connection twitch on")
    app.wait("it comes back by itself", lambda s: s["net"] not in ("lost", "key") and s["connected"], 25)
    hold_to_end()
    app.wait("the stream is ended", lambda s: not s["live"], 8)


def t_youtube_drop():
    """Y4 YouTube alone, as on the match day: picked with one tap, a wrong key is refused, it drops for 12 s and comes back by itself"""
    answer("destination twitch")
    app.wait_page("the page is on Twitch, before a stream", lambda p: app.js("N.dest") == "twitch" and app.has("golive"), 8)
    if app.has("golive") and app.tap("dest:youtube"):
        app.wait_page("one tap picks YouTube", lambda p: app.js("N.dest") == "youtube", 5)
        app.tap("dest:twitch")
        app.wait_page("one tap goes back to Twitch", lambda p: app.js("N.dest") == "twitch", 5)
        app.tap("dest:youtube")
        app.wait_page("and to YouTube again", lambda p: app.js("N.dest") == "youtube", 5)
    else:
        answer("destination youtube")
    for wrong in ("live_12345_abcdefghijklmnop", "ImpactSport", "https://www.youtube.com/@someone"):
        ok, v = answer(f"key youtube {wrong}")
        check(f"this is not taken as a YouTube key: {wrong}", not ok and v.get("url") == YOUTUBE_URL + "aaaa-bbbbcccc-dddd", v)
    go_live()
    app.wait("live on YouTube", lambda s: s["live"] and s["connected"], 25)
    app.tap("scr:court")
    time.sleep(6)
    check("no Twitch words on the page", "TWITCH" not in str(app.js("document.querySelector('#app').innerText")).upper(), app.js("document.querySelector('#app').innerText"))
    old = twitch.got()
    answer("connection youtube off")
    app.wait("the app says that the internet dropped", lambda s: s["net"] == "lost", 15)
    app.picture("39-youtube-lost")
    time.sleep(12)
    before = youtube.got()
    answer("connection youtube on")
    app.wait("YouTube comes back by itself", lambda s: s["net"] not in ("lost", "key") and s["connected"], 25)
    time.sleep(6)
    check("YouTube gets pictures again", youtube.got() - before > 100000, youtube.got() - before)
    check("still nothing on Twitch", twitch.got() == old, twitch.got() - old)
    app.tap("scr:thanks")
    time.sleep(2)
    say(f"Thank you: {app.ask('overlay', 'sc.contentDocument.body.innerText')[1]}")
    app.look("thanks-youtube")
    time.sleep(2)
    hold_to_end()
    app.wait("the stream is ended", lambda s: not s["live"], 8)


# ---- the part more: new matches, the internet check, the clear copy and the ready clips
class Web:
    """What the app loads and sends to, on this Mac."""

    def __init__(self):
        self.page, self.speed, self.got = b"", 0, 0

    def start(self):
        door = socket.socket()
        door.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        door.setsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF, 16384)
        door.bind(("127.0.0.1", 8099))
        door.listen(20)

        def loop():
            while True:
                one, _ = door.accept()
                threading.Thread(target=self._serve, args=(one,), daemon=True).start()
        threading.Thread(target=loop, daemon=True).start()

    def _serve(self, one):
        try:
            head = b""
            while b"\r\n\r\n" not in head:
                part = one.recv(4096)
                if not part:
                    return
                head += part
            head, body = head.split(b"\r\n\r\n", 1)
            if head.startswith(b"GET"):
                one.sendall(b"HTTP/1.1 200 OK\r\nContent-Type: application/json\r\nConnection: close\r\nContent-Length: %d\r\n\r\n" % len(self.page) + self.page)
                return
            length = int(re.search(rb"(?i)content-length: *(\d+)", head)[1])
            count = len(body)
            if b"100-continue" in head.lower():
                one.sendall(b"HTTP/1.1 100 Continue\r\n\r\n")
            began, taken = time.time(), 0
            while count < length:
                part = one.recv(4096)
                if not part:
                    return
                count += len(part)
                taken += len(part)
                self.got += len(part)
                if self.speed:
                    time.sleep(max(began + taken * 8 / self.speed - time.time(), 0))
            one.sendall(b"HTTP/1.1 200 OK\r\nConnection: close\r\nContent-Length: 0\r\n\r\n")
        except OSError:
            pass
        finally:
            one.close()


web = Web()


def t_feed():
    """M1 New matches load by themselves, a broken file changes nothing"""
    web.start()
    day = time.strftime("%Y-%m-%d", time.gmtime(time.time() + 3 * 3600))
    page = {"v": 1, "updated": "2027-01-01T09:00:00+03:00", "title": "Saudi Beach Volleyball Tour", "foot": "المرحلة الثالثة | الرجال | جدة",
            "matches": [[501, day, "11:50 PM", 1, "alnoor-A", "radwa-A"], [118, "2026-12-31", "5:15 PM", 2, "alkhuwaildiyah-A", "qilwah-A"]], "teams": []}
    web.page = json.dumps(page, ensure_ascii=False).encode()
    say(f"Feed: {answer('feed http://127.0.0.1:8099/matches.json')}")
    app.wait_page("the page has the new match", lambda p: app.js("MATCHES.some(m=>m[0]===501)"), 12)
    check("a match with a new time is not there twice", app.js("MATCHES.filter(m=>m[0]===118).length") == 1, app.js("MATCHES.filter(m=>m[0]===118)"))
    app.tap("open:extras")
    time.sleep(0.8)
    app.picture("40-extras")
    time.sleep(1.5)
    app.tap("close")
    web.page = b'{"v":1,"matches":[[501,"tomorrow"]]}'
    answer("feed now")
    time.sleep(3)
    check("a broken file changes nothing", app.js("MATCHES.some(m=>m[0]===501)"), answer("feed"))
    app.tap("open:matches")
    time.sleep(0.4)
    app.tap_if_there(f"day:{day}")
    time.sleep(0.5)
    app.picture("41-new-match-in-the-list")
    time.sleep(1.5)
    app.tap("match:501")
    if app.has("match:501"):
        app.tap("match:501")
    app.wait_page("the new match is on", lambda p: p["match"] == 501, 6)
    app.tap_if_there("close")


def t_check():
    """M2 The internet check picks the picture"""
    for speed, wanted in ((300_000, "480"), (1_300_000, "720")):
        web.speed, web.got, started = speed, 0, time.time()
        say(f"Check at 3 x {speed / 1e6} Mbps: {answer('check http://127.0.0.1:8099/up')}")
        time.sleep(1.5)
        end = time.time() + 20
        v = {}
        while time.time() < end:
            v = answer("check")[1]
            if v.get("s") in ("done", "fail"):
                break
            time.sleep(0.5)
        real = web.got * 8 / 1e6 / max(time.time() - started, 1)
        say(f"   after {time.time() - started:.0f} s: {v}, this Mac got {real:.2f} Mbps")
        if real < 0.7 * 3 * speed / 1e6:
            wanted = "480" if real < 1.5 else wanted
            say(f"   this Mac is too busy to take 3 x {speed / 1e6} Mbps, so {wanted} is right")
        check(f"the check picks {wanted}", v.get("s") == "done" and str(v.get("pick")) == wanted, v)
        time.sleep(1)
        check(f"the picture is {wanted}", app.status().get("resolution", "").endswith("x" + wanted), app.latest.get("resolution"))
    app.picture("42-after-the-check")
    app.ask("days 2")
    time.sleep(1.5)
    app.picture("43-two-days-left")
    app.ask("days")
    app.ask("picture 480")
    app.wait("the camera and the recorder work", lambda s: s["cameraFramesArriving"] and s["recorderRunning"] and s["recordingSegments"] >= 4, 60)


def media(path, name):
    (OUT / "clips").mkdir(exist_ok=True)
    copy = OUT / "clips" / name
    shutil.copy(path, copy)
    done = subprocess.run([FFMPEG, "-hide_banner", "-i", copy, "-f", "null", "-"], capture_output=True, text=True, timeout=120)
    lines = [line.strip() for line in done.stderr.splitlines() if re.search("Duration|Video:|Audio:|frame=|rror", line)]
    say(f"{name}, {copy.stat().st_size} bytes: " + " | ".join(lines)[:700])
    return done.stderr


def t_copy():
    """M3 Live at 480 with the clear copy and the ready clips on"""
    app.ask("clipSave on")
    app.ask("copy on")
    time.sleep(1)
    say(f"Both on: {app.status().get('clipSave')} {app.latest.get('copy')}")
    app.tap("golive")
    twitch.connected = time.time() + 0.3
    app.wait("live", lambda s: s["live"] and s["connected"], 60)
    app.wait("the copy is recording", lambda s: s["copy"].get("rec"), 12)
    app.tap("scr:court")
    time.sleep(14)
    app.picture("44-live-with-copy")
    mark("pt:0:3", "45-BOOM-with-copy", 6)
    app.tap("pt:1:2")
    time.sleep(8)
    app.tap("undo")
    app.wait("one clip is saved, the undone one is not", lambda s: s["clipSave"].get("saved") == 1 and not s["clipSave"].get("waiting"), 45)
    clip = app.latest.get("clipSave", {})
    say(f"The clip: {clip}")
    check("the clip is long enough", 11 <= float(clip.get("seconds") or 0) <= 16 and not clip.get("err"), clip)
    app.tap("pt:0:3")
    time.sleep(0.8)
    if app.tap_if_there("stop"):
        time.sleep(11)
        check("No replay really stops the replay before it starts", app.status().get("replay") == "idle", app.latest.get("replay"))
    hold_to_end()
    app.wait("the stream is ended", lambda s: not s["live"], 8)
    time.sleep(9)
    files = app.status().get("copy", {}).get("files") or []
    say(f"The files: {files}")
    check("there is one copy", len(files) == 1 and files[0]["bytes"] > 1_000_000, files)
    for path in sorted((app.documents / "Matches").glob("*.mp4"))[:1]:
        text = media(path, "copy-1.mp4")
        check("the copy is bigger than the stream", "1280x720" in text or "1920x1080" in text, text[-300:])


def t_copy_killed():
    """M4 The app is closed while live: the copy can be played, and the app says what happened"""
    app.tap("golive")
    app.wait("live", lambda s: s["live"] and s["connected"], 25)
    app.wait("the copy is recording", lambda s: s["copy"].get("rec"), 12)
    time.sleep(20)
    run("xcrun", "simctl", "terminate", app.device, BUNDLE, timeout=30)
    time.sleep(3)
    app.launch()
    app.wait("the app says that it closed while live", lambda s: "while you were live" in s.get("notice", ""), 10)
    app.picture("46-closed-while-live")
    time.sleep(1.5)
    app.ask("dismiss")
    files = sorted((app.documents / "Matches").glob("*.mp4"), key=lambda p: p.stat().st_mtime)
    check("there are two copies", len(files) == 2, [f.name for f in files])
    if files:
        text = media(files[-1], "copy-2-closed.mp4")
        check("the cut copy can be played", "Video:" in text and "moov atom not found" not in text, text[-300:])
    say(f"Switches after opening again: {app.status().get('clipSave')} {app.latest.get('copy')}")
    check("the switches stay on", app.latest["copy"].get("on") and app.latest["clipSave"].get("on"))


# ---- the part stage: the iPad's own camera on air, and the replay with the match in a small box
WIDE, HIGH = 854, 480  # the size in which the pictures are looked at
WHOLE = (0, 0, 1, 1)  # places are parts of the picture: left, top, width, height
BOARD, LOGO, SCORE = (0.475, 0.035, 0.5, 0.15), (0.02, 0.03, 0.29, 0.16), (0.645, 0.037, 0.15, 0.115)
# The scoreboard in the look "under the lights": the two white plates with the points, the dark wings, the dark ribbon below
PLATES, WINGS, RIBBON = SCORE, ((0.525, 0.037, 0.08, 0.115), (0.84, 0.037, 0.085, 0.115)), (0.475, 0.165, 0.49, 0.03)
MIDDLE_BOARD = -0.222  # so far to the left the scoreboard stands in the middle, with the two pictures side by side
# What the logo and the scoreboard cover of the picture below them, in both looks
COVERED, COVERED_SIDE = ((0, 0, 0.33, 0.172), (0.44, 0, 0.56, 0.21)), ((0.218, 0, 0.56, 0.21),)
# The replay's box is at the bottom right too. The test puts it higher, or it hides the bar code of the replay.
SMALL, REPLAY_SMALL = (0.672, 0.648, 0.297, 0.297), (0.672, 0.215, 0.297, 0.297)
SIDE_COURT, SIDE_IPAD = (0, 0, 0.497, 1), (0.503, 0, 0.497, 1)
NEAR = 0.03
COLOR_PART = 573 / 720  # the upper part of the pretend GoPro picture has a color, below it is dark
# The black squares in the picture of the pretend iPad camera (1280x720), see ImpactPretendIpadCamera.swift
MARKERS = [(60, 60), (1220, 60), (60, 660), (1220, 660), (384, 144), (896, 144), (384, 576), (896, 576)]
MIC, COURT_SOUND, BOOM_TONE, FANS_SOUND = 300, 600, 1000, Phone.TONE
BUTTONS = {name: f'.cams [data-a="stage:{name}"]' for name in ("court", "ipad", "both", "phone")}


def kind(pixel):
    """g = the green of the pretend iPad camera, m = the strong pink of the pretend phone, w = white, d = dark, c = any other
    color (the pretend GoPro's, which has a weaker pink)."""
    r, g, b = pixel
    if r > 150 and b > 150 and g < 120 and r + b > 2 * g + 180:
        return "m"
    if g > 150 and b < 110 and r < 90:
        return "g"
    if r > 190 and g > 190 and b > 190:
        return "w"
    if g > 185 and g >= r and g >= b:
        return "g"  # between white and green
    if r < 70 and g < 70 and b < 70:
        return "d"
    return "g" if r < 60 and b < 0.4 * g else "c"


def middle(values):
    return sorted(values)[len(values) // 2] if values else None


class Shot:
    """One picture that viewers got. time = stream time in ms."""

    def __init__(self, stamp, data):
        self.time, self.data = stamp, data

    def rows(self, area, step=2):
        x, y, w, h = area
        left, right = max(0, round(x * WIDE)), min(WIDE, round((x + w) * WIDE))
        for line in range(max(0, round(y * HIGH)), min(HIGH, round((y + h) * HIGH)), step):
            row = self.data[(line * WIDE + left) * 3:(line * WIDE + right) * 3]
            yield list(zip(row[0::3 * step], row[1::3 * step], row[2::3 * step]))

    def share(self, kinds, area=WHOLE, step=2):
        found = [kind(p) in kinds for row in self.rows(area, step) for p in row]
        return sum(found) / max(len(found), 1)

    def color(self, area):
        """The usual color there, without the white letters."""
        pixels = [p for row in self.rows(area) for p in row if kind(p) != "w"]
        return tuple(middle([p[i] for p in pixels]) for i in range(3)) if len(pixels) > 20 else None

    def place(self, test, area=WHOLE):
        """Where the pixels are that pass the test, as one block: the longest run of columns and of rows."""
        grid = [[test(p) for p in row] for row in self.rows(area)]
        if not grid or not grid[0]:
            return None

        def run(counts):
            most = sorted(counts)[len(counts) * 9 // 10]
            if most < 6:
                return None
            best, start, last = (0, 0), None, None
            for index, count in enumerate(counts):
                if count < 0.4 * most:
                    continue
                if start is None or index - last > 3:
                    start = index
                last = index
                if last + 1 - start > best[1] - best[0]:
                    best = (start, last + 1)
            return best
        across = run([sum(column) for column in zip(*grid)])
        down = across and run([sum(row[across[0]:across[1]]) for row in grid])
        if not down:
            return None
        return (max(0, round(area[0] * WIDE)) + across[0] * 2) / WIDE, (max(0, round(area[1] * HIGH)) + down[0] * 2) / HIGH, \
            (across[1] - across[0]) * 2 / WIDE, (down[1] - down[0]) * 2 / HIGH

    def code(self, area=WHOLE):
        """The time in the bar code of a pretend GoPro picture that fills this place, in seconds, or None."""
        x, y, w, h = area
        left, cell, top = (x + w / 6) * WIDE, w * WIDE / 30, (y + h * 920 / 1080) * HIGH
        thick = max(0, int(h * HIGH * 40 / 1080 / 2) - 1)
        for down in (0, -1, 1, -2, 2, -3, 3):
            for aside in (0, -1, 1, -2, 2, -3, 3):
                cells = []
                for number in range(20):
                    a, b = round(left + aside + (number + 0.25) * cell), round(left + aside + (number + 0.75) * cell)
                    values = [self.data[(line * WIDE + spot) * 3 + 1] for line in range(round(top + down) - thick, round(top + down) + thick + 1)
                              if 0 <= line < HIGH for spot in range(max(a, 0), min(max(b, a + 1), WIDE))]
                    cells.append(sum(values) / max(len(values), 1))
                white, black = cells[0], cells[1]
                if white - black < 60:
                    continue
                level = [(v - black) / (white - black) for v in cells]
                bits = [int(v > 0.5) for v in level]
                if all(abs(v - 0.5) > 0.2 for v in level) and bits[18] == sum(bits[2:18]) & 1 and bits[19] == 1 - bits[18]:
                    return int("".join(map(str, bits[2:18])), 2) / 30
        return None

    def fans_code(self, area=WHOLE):
        """The time in the bar code of a pretend phone picture that fills this place (its sides may be cut off), from 0 to
        102.3 s, or None."""
        x, y, w, h = area
        if self.share("m", area, 4) < 0.35:
            return None
        size = max(w * WIDE / Phone.WIDTH, h * HIGH / Phone.HEIGHT)
        left = (x + w / 2) * WIDE + (Phone.CODE_LEFT - Phone.WIDTH / 2) * size
        center = (y + h / 2) * HIGH + (Phone.CODE_TOP + Phone.CODE_HIGH / 2 - Phone.HEIGHT / 2) * size
        cell, thick = Phone.CODE_CELL * size, max(1, int(Phone.CODE_HIGH * size / 2) - 3)
        for down in (0, -1, 1, -2, 2):
            for aside in (0, -1, 1, -2, 2):
                cells = []
                for number in range(Phone.CODE_CELLS):
                    a, b = round(left + aside + (number + 0.25) * cell), round(left + aside + (number + 0.75) * cell)
                    values = [self.data[(line * WIDE + spot) * 3 + 1] for line in range(round(center + down) - thick, round(center + down) + thick + 1)
                              if 0 <= line < HIGH for spot in range(max(a, 0), min(max(b, a + 1), WIDE))]
                    cells.append(sum(values) / max(len(values), 1))
                white, black = cells[0], cells[1]
                if white - black < 60:
                    continue
                level = [(v - black) / (white - black) for v in cells]
                bits = [int(v > 0.5) for v in level]
                if all(abs(v - 0.5) > 0.2 for v in level) and bits[12] == sum(bits[2:12]) & 1 and bits[13] == 1 - bits[12]:
                    return int("".join(map(str, bits[2:12])), 2) / 10
        return None

    def digit(self, number, area=WHOLE):
        """One of the big digits of the pretend GoPro's clock as 10 x 14 values from 0 (background) to 1 (white)."""
        x, y, w, h = area
        middle_x, wide, top, high = (505 + 181.4 * number) / 1920, 160 / 1920, 280 / 1080, 240 / 1080
        values = []
        for row in range(14):
            for column in range(10):
                a, b = (x + w * (middle_x + wide * (column / 10 - 0.5))) * WIDE, (x + w * (middle_x + wide * ((column + 1) / 10 - 0.5))) * WIDE
                c, d = (y + h * (top + high * row / 14)) * HIGH, (y + h * (top + high * (row + 1) / 14)) * HIGH
                spots = [min(self.data[(line * WIDE + spot) * 3:(line * WIDE + spot) * 3 + 3])
                         for line in range(round(c), max(round(d), round(c) + 1)) for spot in range(round(a), max(round(b), round(a) + 1))]
                values.append(sum(spots) / len(spots))
        low, up = sorted(values)[len(values) // 10], max(values)
        return None if up - low < 60 else [(v - low) / (up - low) for v in values]

    def clock(self, area=WHOLE, before=None):
        """The time on the big clock of a pretend GoPro picture, for when something hides its bar code. In seconds, exact to
        0.1 s, or to 0.5 s when only the last digit is hidden. When the minute is hidden too, it is the last such time before
        the given one. None if it can't be read."""
        found = []
        for name, number in (("minute", 0), ("ten", 2), ("one", 3), ("tenth", 5)):
            seen, known = self.digit(number, area), clock_digits().get(name, [])
            rank = sorted((sum(abs(a - b) for a, b in zip(seen, like)) / len(like), value) for value, like in enumerate(known)) if seen else []
            found.append(rank[0][1] if rank and rank[0][0] < 0.2 and rank[1][0] - rank[0][0] > 0.03 else None)
        minute, ten, one, tenth = found
        if None in (ten, one) or (minute is None and before is None):
            return None
        if minute is None:
            minute = math.floor((before + 1 - 10 * ten - one) / 60)
        return 60 * minute + 10 * ten + one + (0.5 if tenth is None else tenth / 10)

    def bar(self, area=WHOLE):
        """Where the white bar of the pretend iPad camera is, from 0 to 1 of this place. It needs 4 s for its way."""
        x, y, w, h = area
        columns = list(zip(*self.rows((x, y + 0.42 * h, w, 0.16 * h))))
        white = [i for i, column in enumerate(columns) if sum(kind(p) == "w" for p in column) > 0.6 * len(column)]
        return (sum(white) / len(white) + 0.5) / len(columns) if white else None

    def markers(self, area=WHOLE, hidden=None, covered=()):
        """How many black squares are where they belong if the iPad's picture fills this place and keeps its form, and how
        far away the worst one is. Squares near the hidden place or under a covered place do not count."""
        x, y, w, h = area
        size = max(w * WIDE / 1280, h * HIGH / 720)
        left, top = (x + w / 2) * WIDE - 640 * size, (y + h / 2) * HIGH - 360 * size
        found, worst = 0, 0.0
        for mx, my in MARKERS:
            px, py, half = left + mx * size, top + my * size, 20 * size
            if not (x * WIDE + half < px < (x + w) * WIDE - half and y * HIGH + half < py < (y + h) * HIGH - half):
                continue
            if hidden and hidden[0] - 0.05 < px / WIDE < hidden[0] + hidden[2] + 0.05 and hidden[1] - 0.05 < py / HIGH < hidden[1] + hidden[3] + 0.05:
                continue
            if any(a - 0.01 < px / WIDE < a + c + 0.01 and b - 0.01 < py / HIGH < b + d + 0.01 for a, b, c, d in covered):
                continue
            reach = int(half * 2.2)
            dark = [(spot, line) for line in range(max(0, int(py) - reach), min(HIGH, int(py) + reach + 1))
                    for spot in range(max(0, int(px) - reach), min(WIDE, int(px) + reach + 1))
                    if max(self.data[(line * WIDE + spot) * 3:(line * WIDE + spot) * 3 + 3]) < 90
                    and not any(a <= spot / WIDE < a + c and b <= line / HIGH < b + d for a, b, c, d in covered)]
            if len(dark) < 0.4 * (2 * half) ** 2:
                worst = 1.0
                continue
            found += 1
            worst = max(worst, abs(sum(s for s, _ in dark) / len(dark) - px + 0.5) / WIDE, abs(sum(l for _, l in dark) / len(dark) - py + 0.5) / HIGH)
        return found, round(worst, 3)

    def small(self, area, amount=2):
        return [sum(p) // 3 for row in self.rows(area, amount) for p in row]


known_digits = {}


def clock_digits():
    """How the digits of the pretend GoPro's clock look, cut from its own film."""
    if not known_digits:
        wanted = {"minute": (0, [60 * m for m in range(8)]), "ten": (2, [10 * t for t in range(6)]),
                  "one": (3, list(range(10))), "tenth": (5, [t / 10 for t in range(10)])}
        found = {}
        for name, (number, times) in wanted.items():
            looks = []
            for at in times:
                try:
                    done = subprocess.run([FFMPEG, "-v", "error", "-nostdin", "-ss", f"{at + 0.034:.3f}", "-i", HERE / "gopro.mp4", "-frames:v", "1", "-an",
                                           "-vf", f"scale={WIDE}:{HIGH}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, timeout=60).stdout
                except subprocess.TimeoutExpired:
                    done = b""
                looks.append(Shot(0, done).digit(number) if len(done) == WIDE * HIGH * 3 else None)
            found[name] = looks if None not in looks else []
        known_digits.update(found)
        if not all(found.values()):
            say(f"The big clock can't be read, only the bar code: {[name for name, looks in found.items() if not looks]}", "problem")
    return known_digits


class Air:
    """What viewers get right now. Reads the file that the pretend Twitch writes, while it grows."""

    def __init__(self):
        self.path, self.position, self.tags, self.live = None, 13, [], None

    def update(self):
        files = [p for p in twitch.files() if p.suffix == ".flv" and p.stat().st_size > 1000]
        if not files:
            return
        path = max(files, key=lambda p: int(re.search(r"(\d+)\.flv", p.name)[1]))
        if path != self.path:
            self.path, self.position, self.tags, self.live = path, 13, [], None
        with open(path, "rb") as file:
            file.seek(self.position)
            data = file.read()
        place = 0
        while place + 11 <= len(data):
            size = int.from_bytes(data[place + 1:place + 4], "big")
            if place + 11 + size + 4 > len(data):
                break
            stamp = int.from_bytes(data[place + 4:place + 7], "big") | data[place + 7] << 24
            body = data[place + 11:place + 11 + min(size, 5)]
            tag = {"kind": data[place], "time": stamp, "at": self.position + place, "size": size + 15, "key": False, "head": False}
            if tag["kind"] == 9 and len(body) == 5:
                if body[0] & 0x80:  # the newer way, for HEVC
                    tag["key"], tag["head"] = (body[0] >> 4) & 7 == 1, body[0] & 15 == 0
                    tag["none"] = body[0] & 15 not in (0, 1, 3)
                else:
                    tag["key"], tag["head"], tag["none"] = body[0] >> 4 == 1, body[1] == 0, body[1] > 1
                    late = int.from_bytes(body[2:5], "big")
                    tag["time"] += late - (1 << 24) if late >> 23 else late
            elif tag["kind"] == 8 and len(body) >= 2:
                tag["head"] = body[0] >> 4 == 10 and body[1] == 0
            else:
                tag["none"] = True
            if not tag.get("none"):
                self.tags.append(tag)
            place += tag["size"]
        self.position += place

    def now(self):
        """The time of the newest picture that has arrived, in ms."""
        self.update()
        return next((t["time"] for t in reversed(self.tags) if t["kind"] == 9 and not t["head"]), 0)

    def _cut(self, tags, name):
        """These pictures or sounds as an own small file."""
        head = next((t for t in reversed(self.tags) if t["head"] and t["kind"] == tags[0]["kind"] and t["at"] < tags[0]["at"]), None)
        path = WORK / f"{name}.cut"  # not .flv, those belong to the pretend Twitch
        with open(self.path, "rb") as source, open(path, "wb") as target:
            target.write(b"FLV\x01\x05\x00\x00\x00\x09\x00\x00\x00\x00")
            for tag in ([head] if head else []) + tags:
                source.seek(tag["at"])
                target.write(source.read(tag["size"]))
        return path

    def shots(self, start, end, every=200):
        """The pictures between two stream times, one for every so many ms."""
        self.update()
        pictures = [t for t in self.tags if t["kind"] == 9 and not t["head"]]
        keys = [i for i, t in enumerate(pictures) if t["key"]]
        if not keys or end < start:
            return []
        first = max([i for i in keys if pictures[i]["time"] <= start], default=keys[0])
        pictures = [t for t in pictures[first:] if t["time"] <= end]
        times, wanted = sorted(t["time"] for t in pictures), []
        every = max(every, (end - start) / 100)
        for number, stamp in enumerate(times):
            if stamp >= start and (not wanted or stamp - times[wanted[-1]] >= every):
                wanted.append(number)
        if not wanted:
            return []
        select = "+".join(f"eq(n,{number})" for number in wanted)
        try:
            done = subprocess.run(
                [FFMPEG, "-v", "error", "-nostdin", "-f", "flv", "-i", self._cut(pictures, "look"), "-an", "-vf",
                 f"select='{select}',scale={WIDE}:{HIGH}", "-fps_mode", "passthrough", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                capture_output=True, timeout=90)
        except subprocess.TimeoutExpired:
            say("The pictures could not be read in 90 s")
            return []
        size = WIDE * HIGH * 3
        return [Shot(times[number], done.stdout[i * size:(i + 1) * size]) for i, number in enumerate(wanted) if len(done.stdout) >= (i + 1) * size]

    def newest(self):
        now = self.now()
        return (self.shots(now, now) or [None])[-1]

    def sound(self, start, end):
        """For every 0.1 s: stream time, and the level of the four tones in dB."""
        self.update()
        tags = [t for t in self.tags if t["kind"] == 8 and not t["head"] and start - 200 <= t["time"] <= end]
        if len(tags) < 12:
            return []
        try:
            done = subprocess.run([FFMPEG, "-v", "error", "-nostdin", "-f", "flv", "-i", self._cut(tags, "listen"), "-vn", "-ac", "1", "-ar", "8000",
                                   "-f", "s16le", "-"], capture_output=True, timeout=90)
        except subprocess.TimeoutExpired:
            say("The sound could not be read in 90 s")
            return []
        samples = array.array("h", done.stdout[:len(done.stdout) // 1600 * 1600])
        rows = []
        for place in range(0, len(samples), 800):
            stamp = tags[min(place * 6 // 1024, len(tags) - 1)]["time"]
            if stamp < start:
                continue
            part, row = samples[place:place + 800], {"time": stamp}
            for tone, (sine, cosine) in WAVES.items():
                a, b = sum(map(operator.mul, part, sine)), sum(map(operator.mul, part, cosine))
                row[tone] = 20 * math.log10(max(math.hypot(a, b) * 2 / 800 / 32768 / math.sqrt(2), 1e-5))
            rows.append(row)
        return rows

    def behind(self, shot, code):
        """How many seconds older than live a pretend GoPro picture is. The test film is 8 minutes long."""
        if self.live is None or code is None:
            return None
        return (shot.time / 1000 - code - self.live + 240) % 480 - 240


WAVES = {tone: ([math.sin(2 * math.pi * tone * i / 8000) for i in range(800)], [math.cos(2 * math.pi * tone * i / 8000) for i in range(800)])
         for tone in (MIC, COURT_SOUND, BOOM_TONE, FANS_SOUND)}
air = Air()


def ipad_full(shot):
    """The iPad's picture alone: no scoreboard, no logo, no box."""
    return shot.share("g", WHOLE, 6) > 0.9 and shot.share("g", BOARD) > 0.8 and shot.share("g", LOGO) > 0.75


def ipad_and_box(shot):
    inside = (SMALL[0] + 0.03, SMALL[1] + 0.03, SMALL[2] - 0.06, SMALL[3] - 0.06)
    return shot.share("g", (0, 0.25, 0.64, 0.6), 4) > 0.85 and shot.share("g", inside) < 0.15


def board_there(shot, aside=0.0):
    """The scoreboard. The older look is mostly white. The look "under the lights" (k1) has two white plates for the points
    in the middle, dark wings on both sides and a dark ribbon below."""
    def at(area):
        return area[0] + aside, *area[1:]
    if shot.share("w", at(BOARD)) > 0.25:
        return True
    return shot.share("w", at(PLATES)) > 0.4 and all(shot.share("d", at(area)) > 0.45 for area in (WINGS[0], WINGS[1], RIBBON))


def court_full(shot):
    return shot.code() is not None and board_there(shot)


def away_there(shot):
    """The screen "back in a moment" is white over the whole lower half. In the look "under the lights" it is a white panel
    with a red strip on top, in the middle of a dark arena."""
    if shot.share("w", (0.13, 0.36, 0.74, 0.3), 4) > 0.55 and shot.share("wd", (0.13, 0.36, 0.74, 0.3), 4) > 0.85:
        red = [p for row in shot.rows((0.13, 0.25, 0.74, 0.055), 4) for p in row]
        around = shot.share("d", (0.02, 0.4, 0.06, 0.28)) > 0.7 and shot.share("d", (0.92, 0.4, 0.06, 0.28)) > 0.7
        if around and sum(r > 150 and g < 110 and b < 120 for r, g, b in red) > 0.5 * len(red):
            return True
    return shot.share("wd", (0.02, 0.52, 0.96, 0.34), 4) > 0.9 and shot.share("w", (0.02, 0.52, 0.96, 0.34), 4) > 0.5


def is_near(place, wanted, near=NEAR):
    return place is not None and all(abs(a - b) <= near for a, b in zip(place, wanted))


def in_words(place):
    return "nowhere" if place is None else "x %.3f y %.3f w %.3f h %.3f" % tuple(place)


def court_place(shot, area):
    """Where a pretend GoPro picture is on another background. Its dark lower part is counted from its color part."""
    place = shot.place(lambda p: kind(p) == "c", area)
    return place and (place[0], place[1], place[2], place[3] / COLOR_PART)


def keep(shot, name):
    """The picture that viewers got, as a file."""
    path = PICTURES / f"{name}.jpg"
    subprocess.run([FFMPEG, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{WIDE}x{HIGH}", "-i", "-", "-q:v", "4", path],
                   input=shot.data, capture_output=True, timeout=60)
    say(f"   {name}.jpg is what viewers got at {shot.time / 1000:.1f} s")


def too_late(what, took, limit):
    """Late on a busy Mac is not a fault of the app. Very late is."""
    if took <= limit:
        return
    load = os.getloadavg()[0]
    text = f"{what}: only after {took:.1f} s, not in {limit} s (load of this Mac {load:.0f})"
    if load > 25 and took < 3 * limit:
        say(f"SLOW MACHINE, {text}")
    else:
        problem(text)


def wait_air(what, test, limit, since, name=""):
    """Waits until viewers see it. Counts in stream time from the tap on, and looks for the first picture that shows it."""
    end, seen, shot, path = time.time() + max(4 * limit, 30), since, None, air.path
    while time.time() < end:
        shot = air.newest() or shot
        if air.path != path:  # a new stream begins at 0
            path, since, seen = air.path, 0, 0
        if shot and shot.time > seen:
            if test(shot):
                first = next((s for s in air.shots(seen, shot.time, 150) if s.time > since and test(s)), shot)
                took = (first.time - since) / 1000
                say(f"OK {what}, viewers see it after {took:.1f} s")
                too_late(what, took, limit)
                if name:
                    keep(shot, name)
                return shot, first.time
            seen = shot.time
        if not app.is_alive():
            break
        time.sleep(0.3)
    problem(f"viewers do not see it: {what}, in {max(4 * limit, 30)} s")
    if shot:
        keep(shot, "PROBLEM-" + re.sub(r"[^\w]+", "-", what)[:50])
    else:
        say("There is no picture from the pretend Twitch at all")
    return None, None


def tone_on(rows, tone):
    rows = [row for row in rows if tone == BOOM_TONE or row[BOOM_TONE] < -40]
    if tone == COURT_SOUND:  # a short beep every second
        return any(row[tone] > -50 for row in rows)
    return len(rows) >= 5 and sum(row[tone] > -45 for row in rows) >= 0.8 * len(rows)


def tone_off(rows, tone):
    # The beep of the court starts so suddenly that a little of it is in every tone. That is not the microphone.
    rows = [row for row in rows if row[BOOM_TONE] < -40 and (tone != MIC or row[COURT_SOUND] < -50)]
    return len(rows) >= 5 and all(row[tone] < -53 for row in rows)


def wait_sound(what, tone, on, limit, since):
    """Waits until viewers hear a tone, or do not hear it any more. Gives the stream time when that began."""
    long = 2600 if tone == COURT_SOUND else 1200
    end, rows, path = time.time() + max(4 * limit, 30), [], air.path
    while time.time() < end:
        now = air.now()
        if air.path != path:
            path, since = air.path, 0
        if now - since >= long:
            rows = air.sound(now - long, now)
            if (tone_on if on else tone_off)(rows, tone):
                all_rows = air.sound(since, now)
                loud = [row["time"] for row in all_rows if row[tone] > -50 and row[BOOM_TONE] < -40
                        and (tone != MIC or on or row[COURT_SOUND] < -50)]
                began = (loud[0] if on else loud[-1] + 100) if loud else since
                say(f"OK {what}, after {(began - since) / 1000:.1f} s of the stream")
                too_late(what, (began - since) / 1000, limit)
                return began
        if not app.is_alive():
            break
        time.sleep(0.4)
    levels = [round(max(row[tone] for row in rows[i:i + 5])) for i in range(0, len(rows), 5)]
    problem(f"{what}: not so in {max(4 * limit, 30)} s, the tone of {tone} Hz is at {levels} dB")
    return None


def stage(command=""):
    ok, value = app.ask(f"stage {command}".strip())
    return value if ok and isinstance(value, dict) else {}


def wait_stage(what, test, seconds=8):
    end, started, now = time.time() + seconds * 3, time.time(), {}
    while time.time() < end:
        now = stage()
        if now and test(now):
            took = time.time() - started
            say(f"OK {what}, after {took:.1f} s")
            too_late(what, took, seconds)
            return now
        time.sleep(0.2)
    problem(f"{what}: not so in {seconds * 3} s: {json.dumps(now)}")
    return now


missing_buttons = set()


def view(name, note=True):
    """One tap on the buttons page: court, ipad, both or phone. Gives the stream time of the tap."""
    since = air.now()
    ok, value = app.ask("control", """(()=>{const b=document.querySelector(%s);if(!b)return 'NOT THERE';
        if(b.disabled)return 'DISABLED';const seen=b.getClientRects().length;b.click();return seen?'ok':'ok, but hidden'})()""" % json.dumps(BUTTONS[name]))
    good = ok and str(value).startswith("ok")
    say(f"Tap #{BUTTONS[name]}: {value}   [GoPro clock {camera.clock()}]", "tap" if good else "problem")
    if not good or value != "ok":
        if name not in missing_buttons:
            missing_buttons.add(name)
            problem(f"the button #{BUTTONS[name]} on the page: {value}")
    if not good:
        now = stage(name)
        if now.get("v") != name:  # an older test copy does not know this word, the page's own message always works
            now = app.ask("control", f"send({{t:'stage',v:{json.dumps(name)}}});'sent'")[1]
        say(f"Without the button: {json.dumps(now)}")
    if note:
        wait_stage(f"the app is on {name}", lambda s: s.get("v") == name)
    return since


def go_home():
    """Every step begins on the court, whatever happened in the step before."""
    now = stage()
    if now.get("v") != "court" or now.get("mic"):
        say(f"Back to the court for the next step: {json.dumps(now)}")
        stage("court")
        wait_stage("viewers see the court", lambda s: s.get("shown") == "court" and not s.get("mic"), 10)
        time.sleep(2)
    stage("unmute")


def lines():
    """The two connections: the pretend Twitch got one stream, and the pretend GoPro still sends with the same process."""
    return {"streams": len(twitch.files()), "gopro": camera.process.pid if camera.process else None, "again": camera.restarts}


def check_lines(before, when):
    now = lines()
    if now["streams"] != before["streams"]:
        problem(f"{when}: the app connected to Twitch again ({now['streams']} streams, before {before['streams']})")
    if now["gopro"] != before["gopro"] or now["again"] != before["again"] or (camera.process and camera.process.poll() is not None):
        problem(f"{when}: the connection of the GoPro was dropped: {before} {now}")
    first = app.status()
    time.sleep(2)
    second = app.status()
    say(f"{when}: {now}, sent {first.get('sentBytes')} then {second.get('sentBytes')}, fps {second.get('fps')}")
    if not second.get("live") or not second.get("connected") or not first.get("sentBytes", 0) < second.get("sentBytes", 0):
        problem(f"{when}: the stream does not go on: {second}")
    if camera.process and not second.get("cameraActive"):
        problem(f"{when}: the app lost the GoPro's picture")


def court_again(since, name="", limit=6):
    """The GoPro alone, with the scoreboard. Also learns how old a live GoPro picture is."""
    shot, first = wait_air("the GoPro full screen with the scoreboard", court_full, limit, since, name)
    if shot:
        learn_live(shot)
    return shot, first


def learn_live(shot):
    code = shot.code()
    if code is not None and app.status().get("replay") == "idle":
        air.live = shot.time / 1000 - code


def same_score(shot, wanted):
    """The same digits. The noise of a weak picture changes a pixel a little, another digit changes some of them a lot."""
    a, b = shot.small(SCORE), wanted.small(SCORE)
    return sum(abs(x - y) > 60 for x, y in zip(a, b)) / len(a) < 0.015


def moves(what, read):
    """The picture runs: the time in it changes."""
    for _ in range(5):  # a busy Mac can stand still for some seconds
        now = air.now()
        values = [v for v in (read(s) for s in air.shots(now - 3000, now, 300)) if v is not None]
        if len(set(round(v, 2) for v in values)) > 1:
            say(f"OK {what} moves: {[round(v, 2) for v in values]}")
            return
        time.sleep(2)
    if os.getloadavg()[0] > 25 and len(values) < 3:
        say(f"SLOW MACHINE, can't see if {what} moves: {values}")
    else:
        problem(f"{what} stands still: {values}")


def v_open():
    """3 Open the app with the small picture"""
    s_open()
    app.ask("picture 480")
    app.wait("the picture is 480", lambda s: s["resolution"] == "854x480", 8)
    say(f"The stage at the start: {json.dumps(stage())}")
    if stage().get("v") != "court" or stage().get("mic"):
        problem(f"the app does not start on the court: {stage()}")
    # No intro here, it only costs time.
    app.ask("control", "(()=>{if(D.intro)act.opt('intro');draw();return 'ok'})()")


def v_court():
    """7 Court, one point, and what viewers see and hear before anything else"""
    app.tap("scr:court")
    since = air.now()
    if app.js("D.intro"):
        app.wait_page("the match intro is over", lambda p: not p["intro"], 25)
    app.wait("the app is muted", lambda s: s["muted"], 4)
    app.tap("pt:0")
    app.wait_page("viewers see 1-0", lambda p: p["shown"]["pts"] == [1, 0], 12)
    time.sleep(2.5)
    court_again(since, "s01-court", 20)
    wait_sound("the court is silent", COURT_SOUND, False, 6, air.now() - 1000)
    wait_sound("the iPad's microphone is silent", MIC, False, 6, air.now() - 1000)


def v_ipad():
    """S1 One tap: the iPad camera full screen, with its microphone, without the scoreboard"""
    go_home()
    before = lines()
    since = view("ipad")
    wait_air("the iPad camera full screen, no scoreboard", ipad_full, 6, since, "s02-ipad")
    app.look("ipad")
    app.picture("s02-ipad-buttons")
    wait_sound("viewers hear the iPad's microphone", MIC, True, 6, since)
    now = stage()
    say(f"The stage: {json.dumps(now)}")
    check("the app says that the microphone is on air", now.get("mic") is True and not now.get("micMuted"), now)
    check("the app says that viewers see the iPad camera", now.get("shown") == "ipad" and now.get("attached") is True, now)
    wait_sound("the court sound stays off", COURT_SOUND, False, 6, air.now() - 1000)
    shot = air.newest()
    if shot and ipad_full(shot):
        found, worst = shot.markers()
        check("the iPad's picture fills the screen and keeps its form", found == len(MARKERS) and worst < 0.02, (found, worst))
    moves("the iPad's picture", lambda s: s.bar())
    check_lines(before, "On the iPad camera")
    say("The scoreboard over the iPad camera, if he wants it")
    since = air.now()
    stage("switch camBoard on")
    wait_air("the scoreboard over the iPad camera", lambda s: board_there(s) and s.share("g", (0, 0.3, 1, 0.7), 6) > 0.85, 6, since, "s03-ipad-with-board")
    since = air.now()
    stage("switch camBoard off")
    wait_air("the scoreboard is gone again", ipad_full, 6, since)


def wide(place):
    """The scoreboard and the labels stand on both halves, so only the left and right edges are measured."""
    return place and (place[0], 0, place[2], 1)


def panels(what, test, limit, since, places, name):
    """Waits for a view with two pictures and measures them: the middle of up to 5 looks."""
    shot, _ = wait_air(what, test, limit, since, name)
    if not shot:
        return
    time.sleep(2.5)
    now = air.now()
    shots = [s for s in air.shots(now - 2000, now, 400) if test(s)]
    if not shots:
        problem(f"{what}: it does not stay")
        return
    for title, wanted, measure in places:
        found = [p for p in (measure(s) for s in shots) if p]
        place = tuple(middle([p[i] for p in found]) for i in range(4)) if found else None
        if is_near(place, wanted):
            say(f"OK {title}: {in_words(place)}")
        else:
            problem(f"{title} is at {in_words(place)}, it should be at {in_words(wanted)}")
    return shots[-1]


def v_both():
    """S2 Both: the GoPro in a small box, then side by side"""
    go_home()
    before = lines()
    since = view("both")
    shot = panels("the iPad camera with the GoPro in a box", ipad_and_box, 6, since,
                  [("the GoPro's box", SMALL, lambda s: court_place(s, (0.5, 0.5, 0.5, 0.48)))], "s04-both")
    app.look("both")
    app.picture("s04-both-buttons")
    if shot:
        found, worst = shot.markers(hidden=SMALL, covered=COVERED)
        check("the iPad's picture behind the box fills the screen", found >= 3 and worst < 0.02, (found, worst))
        if not board_there(shot):
            problem("the scoreboard is not there on Both")
        moves("the GoPro in the box", lambda s: s.code(SMALL))
        late = [air.behind(s, s.code(SMALL)) for s in air.shots(air.now() - 2500, air.now(), 300)]
        late = middle([v for v in late if v is not None])
        if late is None:
            say("The GoPro's clock in the box can't be read")
        elif abs(late) > 3:
            problem(f"the GoPro in the box is {late:.1f} s older than live")
    wait_sound("viewers hear the iPad's microphone on Both", MIC, True, 6, since)
    since = air.now()
    stage("switch stageSide on")

    def side(shot):
        return shot.share("g", (0.53, 0.3, 0.45, 0.4)) > 0.8 and shot.share("g", (0.02, 0.3, 0.45, 0.4)) < 0.1
    shot = panels("the two pictures side by side", side, 6, since,
                  [("the GoPro on the left", SIDE_COURT, lambda s: wide(s.place(lambda p: kind(p) == "c", (0, 0.25, 1, 0.4)))),
                   ("the iPad camera on the right", SIDE_IPAD, lambda s: wide(s.place(lambda p: kind(p) in "gw", (0.35, 0.3, 0.65, 0.5))))], "s05-side-by-side")
    app.look("side-by-side")
    if shot:
        middle_board = {kinds: round(shot.share(kinds, (0.27, 0.035, 0.46, 0.1)), 2) for kinds in "wd"}
        right = shot.share("wd", (0.8, 0.035, 0.18, 0.1))
        check("the scoreboard is in the middle", board_there(shot, MIDDLE_BOARD) and right < 0.25, (middle_board, round(right, 2)))
        found, worst = shot.markers(SIDE_IPAD, covered=COVERED_SIDE)
        check("the iPad's picture is cut, not squeezed", found >= 2 and worst < 0.02, (found, worst))
    since = air.now()
    stage("switch stageSide off")
    wait_air("the box again", ipad_and_box, 6, since)
    check_lines(before, "On Both")
    since = view("court")
    court_again(since)


def v_back():
    """S3 One tap back to the court: the scoreboard with the right score at once, the microphone off"""
    go_home()
    wanted, _ = court_again(air.now(), limit=10)
    score = app.page().get("shown")
    before = lines()
    since = view("ipad")
    wait_air("the iPad camera", ipad_full, 6, since)
    wait_sound("the microphone", MIC, True, 6, since)
    since = view("court")
    _, first = court_again(since, "s06-back", 3)
    app.look("back-on-court")
    ended = wait_sound("the microphone is off again", MIC, False, 4, since)
    if first and ended:
        too_late("the microphone is off after the court is back", max(0, ended - max(first, since)) / 1000, 1)
    if wanted and first:
        wait_air("the scoreboard shows the right score", lambda s: court_full(s) and same_score(s, wanted), 3, first - 1)
    check("the score is as before", app.page().get("shown") == score, (score, app.latest))
    now = stage()
    check("the court is still muted", now.get("muted") is True and now.get("mic") is False, now)
    wait_sound("the court is still silent", COURT_SOUND, False, 4, air.now() - 1000)
    check_lines(before, "Back on the court")


def v_sound_on():
    """S4 With the court sound on: the interview has only the iPad's microphone, its own mute button, and the court sound comes back"""
    go_home()
    since = air.now()
    app.tap("mute")
    wait_sound("viewers hear the court", COURT_SOUND, True, 6, since)
    since = view("ipad")
    wait_sound("viewers hear the iPad's microphone", MIC, True, 6, since)
    wait_sound("the court is not heard during the interview", COURT_SOUND, False, 6, since)
    since = air.now()
    app.tap("mute")
    wait_sound("the mute button silences the iPad's microphone", MIC, False, 6, since)
    now = stage()
    check("the app says that the microphone is muted", now.get("micMuted") is True, now)
    since = air.now()
    app.tap("mute")
    wait_sound("the iPad's microphone is heard again", MIC, True, 6, since)
    since = view("court")
    _, first = court_again(since)
    ended = wait_sound("the microphone is off", MIC, False, 4, since)
    if first and ended:
        too_late("the microphone is off after the court is back", max(0, ended - max(first, since)) / 1000, 1)
    wait_sound("the court is heard again", COURT_SOUND, True, 6, since)
    check("the court sound is on as before", app.status().get("muted") is False, app.latest.get("muted"))
    since = view("ipad")
    wait_sound("the iPad's microphone once more", MIC, True, 6, since)
    app.tap("mute")
    since = view("court")
    wait_sound("the court is heard although the microphone was muted", COURT_SOUND, True, 6, since)
    check("the mute of the interview does not mute the court", app.status().get("muted") is False, app.latest.get("muted"))
    app.tap("mute")
    app.wait("the court is muted for the rest", lambda s: s["muted"], 6)
    if stage().get("micMuted"):
        say("The microphone stays muted from the last interview, so it is switched on again")
        view("ipad")
        if stage().get("micMuted"):
            app.tap("mute")
        view("court")


def v_quick():
    """S5 Four quick taps end on the court"""
    go_home()
    before, since = lines(), air.now()
    for name in ("ipad", "court", "ipad", "court"):
        view(name, note=False)
        time.sleep(0.15)
    wait_stage("the app is on the court with the microphone off", lambda s: s.get("v") == "court" and s.get("shown") == "court" and not s.get("mic"))
    court_again(since, limit=10)
    time.sleep(4)
    now = air.now()
    wrong = [s.time for s in air.shots(now - 3000, now, 300) if s.share("g", WHOLE, 6) > 0.1]
    if wrong:
        problem(f"after the quick taps the iPad camera shows again at {wrong}")
    wait_sound("the microphone is off after the quick taps", MIC, False, 6, now - 1500)
    now = stage()
    check("it stays on the court", now.get("v") == "court" and now.get("shown") == "court" and not now.get("mic"), now)
    check_lines(before, "After the quick taps")


def v_boom():
    """S6 BOOM while the iPad camera is on: nothing breaks, the score goes on"""
    go_home()
    before, score = lines(), app.page()["shown"]["pts"]
    since = view("ipad")
    wait_air("the iPad camera", ipad_full, 6, since)
    began = air.now()
    app.tap("pt:0:3")
    app.wait_page("the point counts", lambda p: p["wait"] == [] and p["shown"]["pts"] == [score[0] + 1, score[1]], 14)
    time.sleep(4)
    app.wait("no replay is left over", lambda s: s["replay"] in ("idle", "missed"), 25)
    now = air.now()
    other = [round(s.time / 1000, 1) for s in air.shots(began, now, 500) if not ipad_full(s)]
    say(f"Moments without the iPad camera alone during the BOOM: {other or 'none'}")
    if other:
        problem(f"BOOM shows something over the interview at {other[:12]}")
    check("still on the iPad camera with the microphone", stage().get("v") == "ipad" and stage().get("mic") is True, stage())
    check_lines(before, "After BOOM on the iPad camera")
    since = view("court")
    court_again(since, "s07-after-boom")
    pts = app.page()["shown"]["pts"]
    check("the score is right after the interview", pts == [score[0] + 1, score[1]], pts)


def v_camera_fails():
    """S7 The iPad camera gives no pictures any more: back to the GoPro by itself"""
    go_home()
    since = view("ipad")
    wait_air("the iPad camera", ipad_full, 6, since)
    wait_sound("the microphone", MIC, True, 6, since)
    first = stage().get("pictures")
    since = air.now()
    say("The iPad camera gives no pictures any more")
    stage("mute")
    time.sleep(1)
    if (stage().get("pictures") or 0) - (first or 0) > 150:
        say("The pretend camera does not stop, so this step proves nothing", "problem")
    wait_stage("the app goes back to the court by itself", lambda s: s.get("v") == "court" and not s.get("mic"), 8)
    court_again(since, "s08-camera-failed", 10)
    wait_sound("the microphone is off", MIC, False, 10, since)
    app.picture("s08-camera-failed-buttons")
    stage("unmute")
    time.sleep(1)
    since = view("ipad")
    wait_air("the iPad camera works again afterwards", ipad_full, 6, since)
    since = view("court")
    court_again(since)


def boxes(start, end, every=250):
    """Every picture with a replay: how old the replay is, and what is in the place of the small box. The pretend GoPro has
    another color every second, and the same one again after 8 s."""
    result = []
    for shot in air.shots(start, end, every):
        around = air.behind(shot, shot.code())
        if around is None or around < 2:
            continue
        code = shot.code(REPLAY_SMALL)
        inside = air.behind(shot, code)
        if inside is not None and not -4 < inside < around - 1.5:
            inside, code = None, None  # the replay itself, or no bar code at all
        color, other = shot.color((0.80, 0.27, 0.15, 0.15)), shot.color((0.72, 0.54, 0.25, 0.06))
        differs = bool(color and other and max(abs(a - b) for a, b in zip(color, other)) > 35)
        place = None
        if differs:
            def mine(p):
                near, far = (max(abs(a - b) for a, b in zip(p, c)) for c in (color, other))
                return near < 45 and near < far
            place = shot.place(mine, (0.55, 0.203, 0.45, 0.392))  # the scoreboard ends just above
            place = place and (place[0], place[1], place[2], place[3] / COLOR_PART)
        result.append({"shot": shot, "around": around, "inside": inside, "code": code, "box": inside is not None or is_near(place, REPLAY_SMALL, 0.05),
                       "place": place, "unsure": inside is None and not differs and round(around) % 8 == 0})
    return result


def judge_boxes(what, start, end, wanted, name):
    found = boxes(start, end)
    sure = [b for b in found if not b["unsure"]]
    with_box = [b for b in sure if b["box"]]
    say(f"{what}: {len(found)} looks at the replay, {len(with_box)} with the match in the box, {len(found) - len(sure)} unsure, the replay is "
        f"{[round(b['around']) for b in found[:3]]} s old, the box {[round(b['inside'], 1) for b in found if b['inside'] is not None][:8]} s")
    if with_box:
        keep(with_box[len(with_box) // 2]["shot"], name)
    elif found:
        keep(found[len(found) // 2]["shot"], name)
    if not sure:
        if found or os.getloadavg()[0] > 25:
            say(f"{what}: can't tell from the pictures if the match is in a box")
        else:
            problem(f"{what}: viewers see no replay")
        return
    if not wanted:
        if len(with_box) > 1:
            problem(f"{what}: the match is in a box although the switch is off")
        return
    if len(with_box) < 0.5 * len(sure):
        problem(f"{what}: the match is not in the small box ({len(with_box)} of {len(sure)} looks)")
        return
    places = [b["place"] for b in with_box if b["place"]]
    place = tuple(middle([p[i] for p in places]) for i in range(4)) if places else None
    if place is None:
        say(f"{what}: the box has the right place by its bar code, its edges could not be measured")
    elif is_near(place, REPLAY_SMALL):
        say(f"OK {what}: the box is at {in_words(place)}")
    else:
        problem(f"{what}: the box is at {in_words(place)}, it should be at {in_words(REPLAY_SMALL)}")
    codes = [b["code"] for b in with_box if b["code"] is not None]
    late = middle([b["inside"] for b in with_box if b["inside"] is not None])
    if late is not None and late > 4:
        problem(f"{what}: the match in the box is {late:.1f} s late")
    if len(set(codes)) > 1:
        say(f"OK {what}: the match in the box goes on: {[round(c, 1) for c in codes[:10]]}")
    elif len(codes) < 3 or os.getloadavg()[0] > 25:
        say(f"{what}: can't see well if the match in the box goes on: {codes}")
    else:
        problem(f"{what}: the match in the box stands still: {codes}")


def play_boom(what, wanted, name):
    shot = air.newest()
    if shot and court_full(shot):
        learn_live(shot)
    if air.live is None:
        court_again(air.now())
    app.tap("pt:0:3")
    if not app.wait(f"{what}: the replay is on stream", lambda s: "playing" in s["replay"] or "missed" in s["replay"], 16):
        return
    if "missed" in app.latest["replay"]:
        problem(f"{what}: the replay was missed")
        return
    start = air.now()
    time.sleep(1.5)
    app.look(name)
    app.wait(f"{what}: the replay is over", lambda s: s["replay"] == "idle", 24)
    end = air.now()
    time.sleep(1.5)
    judge_boxes(what, start, end, wanted, name)
    court_again(end)
    now = air.now()
    left = [b for b in boxes(now - 1000, now) if b["box"]]
    if left:
        problem(f"{what}: the box is still there after the replay")


def v_replay_box():
    """S8 The replay plays big and the match goes on in a small box, then the same without it"""
    go_home()
    app.wait("the recorder has enough", lambda s: s["recordingSegments"] >= 4 and float(s["recordingAge"]) < 5, 60)
    say(f"liveBox on: {json.dumps(stage('switch liveBox on'))}")
    app.tap("pt:0:3")
    if app.wait("the replay with the box at the bottom", lambda s: "playing" in s["replay"], 16):
        time.sleep(3)
        shot = air.newest()
        if shot:
            keep(shot, "s09-replay-box-at-the-bottom")
            red = shot.share("w", (SMALL[0] - 0.004, SMALL[1] - 0.006, SMALL[2] + 0.008, 0.006), 1)
            say(f"The white edge over the box at the bottom: {red:.2f}")
        app.wait("that replay is over", lambda s: s["replay"] == "idle", 24)
        court_again(air.now(), limit=10)
    stage("high on")
    play_boom("BOOM with the box", True, "s09-replay-with-box")
    time.sleep(2)
    say(f"liveBox off: {json.dumps(stage('switch liveBox off'))}")
    play_boom("BOOM without the box", False, "s10-replay-without-box")


def v_time_out():
    """S9 A time-out with the box, until STOP"""
    go_home()
    stage("switch liveBox on")
    app.wait("a replay is saved", lambda s: s["reelSet"] >= 1, 20)
    app.tap("brk")
    time.sleep(0.4)
    app.tap_if_there("tm:0")
    app.wait("reel on stream", lambda s: s["reelOnStream"], 16)
    start = air.now()
    time.sleep(9)
    app.look("time-out-with-box")
    app.picture("s11-time-out-buttons")
    judge_boxes("The time-out", start, air.now(), True, "s11-time-out-with-box")
    since = air.now()
    app.tap("rstop")
    reel_must_stop("with STOP")
    court_again(since, "s12-after-stop", 8)
    time.sleep(1.5)
    now = air.now()
    if [b for b in boxes(now - 1200, now) if b["box"]]:
        problem("the box is still there after STOP")
    stage("switch liveBox off")


def v_gopro_lost():
    """S10 The GoPro goes away during Both, then no GoPro at all"""
    go_home()
    since = view("both")
    wait_air("both", ipad_and_box, 6, since)
    since = air.now()
    camera.stop()
    inside = (SMALL[0] + 0.03, SMALL[1] + 0.03, SMALL[2] - 0.06, SMALL[3] - 0.06)
    wait_air("the box goes away when the GoPro is lost", lambda s: s.share("g", inside) > 0.7 and s.share("g", (0, 0.25, 0.64, 0.6), 4) > 0.85, 10, since, "s13-gopro-lost-on-both")
    time.sleep(5)
    covered = [round(s.time / 1000, 1) for s in air.shots(since, air.now(), 400) if s.share("g", (0, 0.25, 0.64, 0.6), 6) < 0.8]
    if covered:
        problem(f"something covers the interview when the GoPro is lost: {covered[:12]}")
    now = stage()
    check("still on the iPad camera with its microphone", now.get("v") in ("both", "ipad") and now.get("mic") is True, now)
    app.picture("s13-gopro-lost-buttons")
    since = view("court")
    app.wait_page("the court says 'back in a moment'", lambda p: p["screen"] == "away", 12)
    wait_air("viewers see 'back in a moment'", away_there, 8, since, "s14-away")
    wait_sound("the microphone is off", MIC, False, 6, since)
    if not app.has("camstop"):
        say("Stop camera is not there without a GoPro, so the GoPro comes back first")
        camera.start()
        app.wait_page("viewers see the court again", lambda p: p["screen"] == "court" and p["gopro"] == "on", 40)
    app.tap("camstop")
    time.sleep(1)
    app.tap("camstop")
    app.wait("the GoPro is stopped by hand", lambda s: s["camStopped"], 8)
    camera.stop()
    time.sleep(2)
    since = view("ipad")
    wait_air("the iPad camera with no GoPro at all", ipad_full, 8, since, "s15-no-gopro")
    wait_sound("viewers hear the iPad's microphone with no GoPro", MIC, True, 6, since)
    moves("the iPad's picture with no GoPro", lambda s: s.bar())
    before = bytes_sent()
    time.sleep(3)
    check("the stream goes on with no GoPro", bytes_sent() > before and app.latest.get("connected"), app.latest)
    since = view("court")
    wait_air("viewers see 'back in a moment' again", away_there, 8, since)
    app.tap("gopro")
    time.sleep(2)
    since = air.now()
    camera.start()
    app.wait_page("the court is back", lambda p: p["screen"] == "court" and p["gopro"] == "on", 40)
    court_again(since, "s16-gopro-back", 40)


def v_end():
    """S11 End while the iPad camera is on, then live again on the court"""
    go_home()
    since = view("ipad")
    wait_air("the iPad camera", ipad_full, 6, since)
    hold_to_end()
    app.wait("the stream is ended", lambda s: not s["live"], 10)
    wait_stage("after End the app is on the court, the microphone and the iPad camera are off",
               lambda s: s.get("v") == "court" and not s.get("mic") and not s.get("attached"), 8)
    count = stage().get("pictures")
    time.sleep(1.5)
    check("the iPad camera really stopped", stage().get("pictures") == count, (count, stage().get("pictures")))
    app.picture("s17-ended")
    time.sleep(2)
    air.update()
    old = air.path
    app.tap("golive")
    twitch.connected = time.time() + 0.3
    app.wait("live again", lambda s: s["live"] and s["connected"], 30)
    app.tap("scr:court")
    end = time.time() + 40
    while air.path == old and time.time() < end:
        time.sleep(0.5)
        air.update()
    now = stage()
    check("the new stream starts on the court", now.get("v") == "court" and not now.get("mic"), now)
    court_again(0, "s18-live-again", 40)
    wait_sound("no microphone in the new stream", MIC, False, 40, 0)
    loud = [row["time"] for row in air.sound(0, air.now()) if row[MIC] > -45 and row[BOOM_TONE] < -40]
    if loud:
        problem(f"the iPad's microphone is heard in the new stream at {loud[:5]} ms")


def keep_clips():
    """The newest saved replay as it is in the app, to look at its colors."""
    clips = sorted((app.documents.parent / "Library").rglob("reel/*.mp4"), key=lambda p: p.stat().st_mtime)
    say(f"{len(clips)} saved replays")
    (OUT / "clips").mkdir(exist_ok=True)
    for number, clip in enumerate(clips[:1] + clips[-1:]):
        copy = OUT / "clips" / f"clip-{number + 1}.mp4"
        shutil.copy(clip, copy)
        done = subprocess.run([FFMPEG, "-hide_banner", "-i", copy], capture_output=True, text=True, timeout=30)
        say(f"{copy.name}: " + " ".join(line.strip() for line in done.stderr.splitlines() if "Video:" in line))


def s_bracket():
    """18f The knockout bracket on stream, in versions that have it"""
    if not app.has("scr:bracket"):
        say("No knockout bracket in this version")
        return
    app.tap("scr:bracket")
    app.wait_page("the bracket is on", lambda p: p["screen"] == "bracket", 8)
    time.sleep(2)
    app.picture("18f-bracket")
    app.look("bracket")
    time.sleep(2.5)
    if not app.has("scr:court"):
        app.tap_if_there("close")
    app.tap("scr:court")
    app.wait_page("the court is back after the bracket", lambda p: p["screen"] == "court", 8)
    time.sleep(2)
    app.look("court-after-bracket")
    time.sleep(2)


def s_reopen():
    """21 Close the app and open it again: score and sound still there"""
    before, added = app.page(), app.js("D.added")
    keep_clips()
    time.sleep(2)
    app.tap("share")
    time.sleep(3)
    app.picture("22b-share")
    time.sleep(2)
    run("xcrun", "simctl", "terminate", app.device, BUNDLE, timeout=30)
    say("App closed")
    time.sleep(2)
    app.launch()
    after = app.wait_page("the page is ready again", lambda p: p["score"] and p["buttons"] > 5, 40)
    same = {key: before.get(key) == after.get(key) for key in ("score", "sounds", "match")}
    say(f"Still the same after opening again: {json.dumps(same)}", "note" if all(same.values()) else "problem")
    if not all(same.values()):
        failures.append(f"after opening again: {same}")
    if added != app.js("D.added"):
        problem(f"his own matches changed after opening again: {app.js('D.added')}")
    elif added:
        app.tap("open:matches")
        app.tap(f"day:{added[0]['day']}")
        app.tap(f"chg:{added[0]['id']}")
        app.tap("addx")
        app.tap("close")
        say(f"OK his own {len(added)} match is still there after opening again")
    time.sleep(4)
    app.picture("23-opened-again")
    app.log_all()


def s_added():
    """18e A match he adds himself: two teams, a day, a time, one changed player. Then it must work like the tour's own"""
    app.tap("open:matches")
    time.sleep(0.5)
    if not app.tap_if_there("add"):
        return
    time.sleep(0.5)
    app.picture("24a-add-match")
    app.tap("save")
    if not app.js("F&&F.bad"):
        problem("a match without teams can be saved")
    app.tap("tms:0")
    time.sleep(0.8)
    app.picture("24b-choose-a-team")
    time.sleep(1.5)
    app.tap("team:alnoor-A")
    app.tap("team:radwa-A")
    days = app.js("[...document.querySelectorAll('[data-a^=\"fday:\"]')].map(b=>b.dataset.a.slice(5))") or [""]
    tomorrow = days[1] if len(days) > 1 else ""
    app.tap(f"fday:{tomorrow}")
    app.tap("fmin:h:1")
    app.tap("fmin:m:1")
    app.ask("control", "(()=>{const e=document.querySelector('[data-f=\"0:p1\"]');e.value='سالم التجربة';"
                       "e.dispatchEvent(new Event('input',{bubbles:true}));return 'ok'})()")
    time.sleep(0.6)
    app.picture("24c-add-match-filled-in")
    app.tap("save")
    time.sleep(0.8)
    saved = app.js("D.added") or []
    say(f"Added: {json.dumps(saved, ensure_ascii=False)[:500]}")
    if len(saved) != 1 or saved[0]["day"] != tomorrow or saved[0]["id"] < 100000:
        problem("the added match is not saved as it was filled in")
        return
    number, clock = saved[0]["id"], app.js(f"MATCHES.find(m=>m[0]==={saved[0]['id']})[2]")
    app.picture("24d-matches-with-his-own")
    time.sleep(1.5)
    app.tap(f"match:{number}")
    if app.has(f"match:{number}"):
        app.tap(f"match:{number}")
    app.wait_page("his own match is on, 0-0", lambda p: p["match"] == number and p["score"][0] == [0, 0], 6)
    names = app.js("[O.A,O.B].map(t=>[t.name,t.letter,t.p1,t.p2].join(' '))")
    title = app.js("title()")
    say(f"On the scoreboard: {names}, the title: {title}")
    if "سالم التجربة" not in str(names) or "Alnoor A vs Radwa A" not in str(title):
        problem(f"his own match has the wrong names or title: {names} {title}")
    app.tap("scr:next")
    time.sleep(3)
    text = app.ask("overlay", "sc.contentDocument.getElementById('s').innerText.replace(/\\s+/g,' ')")[1]
    say(f"Next: {text}")
    if clock.split(" ")[0] not in str(text) or "سالم" not in str(text):
        problem("Next does not show his own match and its time")
    app.picture("24e-next-with-his-own")
    app.look("next-his-own")
    time.sleep(2)
    app.tap("scr:court")
    app.wait_page("the intro of his own match plays", lambda p: p["intro"], 14)
    time.sleep(3)
    app.look("intro-his-own")
    time.sleep(6)
    app.tap("pt:1")
    time.sleep(5)
    mark("pt:0:3", "24f-BOOM-his-own", 6, 0)
    lines = str(app.ask("events")[1]).splitlines()
    say(f"The last times: {lines[-2:]}")
    if "النور A x رضوى A" not in lines[-1]:
        problem("the times do not have the name of his own match")
    app.tap("open:matches")
    app.tap(f"day:{tomorrow}")
    app.tap(f"chg:{number}")
    app.ask("control", "(()=>{const e=document.querySelector('[data-f=\"1:p2\"]');e.value='ماجد التجربة';"
                       "e.dispatchEvent(new Event('input',{bubbles:true}));return 'ok'})()")
    time.sleep(0.4)
    app.tap("save")
    time.sleep(1)
    page = app.page()
    if app.js("O.B.p2") != "ماجد التجربة" or page["score"][0] != [1, 1]:
        problem(f"a change during the match: {app.js('O.B.p2')}, the score is {page['score'][0]}")
    else:
        say("OK a player changed during the match, the score stayed")
    app.tap_if_there("close")
    time.sleep(1.5)


def watch_machine():
    """How busy the Mac is, every 5 s."""
    told = 0
    with open(LOGS / "how-busy-the-mac-is.txt", "a") as file:
        while True:
            top = run("ps", "-A", "-o", "%cpu,rss,comm", "-r", timeout=10).splitlines()[1:8]
            short = " | ".join(re.sub(r"\S*/", "", " ".join(line.split())) for line in top)
            swap = run("sysctl", "-n", "vm.swapusage", timeout=5).split("free")[0].strip()
            free = run("memory_pressure", "-Q", timeout=5).strip().split(":")[-1].strip()
            file.write(f"+{time.time() - START:.0f}s load {os.getloadavg()[0]:.1f}, memory free {free}, swap {swap}: {short}\n")
            file.flush()
            if time.time() - told > 20:
                told = time.time()
                say(f"   Mac: load {os.getloadavg()[0]:.0f}, memory free {free}, swap {swap}: {short[:230]}")
            app.keep_logs()
            time.sleep(5)


def desktop(name):
    run("screencapture", "-x", "-t", "jpg", PICTURES / f"mac-desktop-{name}.jpg", timeout=15)


# ---- the part phone: a phone on the same Wi-Fi is a second camera, for the fans
LIVE3, FANS3 = (0.031, 0.648, 0.297, 0.297), (0.672, 0.648, 0.297, 0.297)  # a replay with three pictures: the match at the left, the fans at the right
LIVE3_HIGH, FANS3_HIGH = (0.031, 0.215, 0.297, 0.297), (0.672, 0.215, 0.297, 0.297)  # when cards fill the bottom
BIG_LABEL, SIDE_LABEL = (0.031, 0.89, 0.064), (0.529, 0.89, 0.064)  # left, top and height of the label of the second camera
UNDER_LABEL = ((0.02, 0.87, 0.25, 0.1),)  # what the label covers of the picture below it
GONE_LIMIT = 2.5  # seconds from the phone's last new picture until viewers do not have it any more: it is still for about 1 s, then it fades
MOVES = {"liveBox": "box", "threeBox": "three", "stageSide": "side", "camBoard": "board"}  # button and its word in the stage status
heard = {"path": None, "time": 0}


def phone_full(shot):
    """The phone's picture alone: no scoreboard, no logo, no box."""
    return shot.share("m", WHOLE, 6) > 0.8 and shot.share("m", BOARD) > 0.8 and shot.share("m", LOGO) > 0.75


def inner(area):
    return area[0] + 0.03, area[1] + 0.03, area[2] - 0.06, area[3] - 0.06


def upper(area):
    """The upper part of a small box, between its label and its bar code. No dark part of the GoPro's picture is there."""
    return area[0] + 0.45 * area[2], area[1] + 0.04 * area[3], 0.5 * area[2], 0.24 * area[3]


def phone_and_box(shot):
    return shot.share("m", (0, 0.25, 0.64, 0.6), 4) > 0.7 and shot.share("m", inner(SMALL)) < 0.15


def phone_side(shot):
    return shot.share("m", (0.53, 0.42, 0.45, 0.34)) > 0.75 and shot.share("m", (0.02, 0.3, 0.45, 0.4)) < 0.1


def all_black(shot):
    return shot.share("d", WHOLE, 6) > 0.85


labels = {}


def label_picture(name, height):
    """A label of the app as it is on the stream: its size and the light of every pixel, None where it is not solid."""
    if (name, height) not in labels:
        path, high = APP / "ImpactWeb.bundle" / name, round(height * HIGH)
        found = None
        try:
            head = path.read_bytes()[16:24]
            wide = round(int.from_bytes(head[:4], "big") * high / int.from_bytes(head[4:], "big"))
            data = subprocess.run([FFMPEG, "-v", "error", "-nostdin", "-i", path, "-vf", f"scale={wide}:{high}:flags=area", "-f", "rawvideo", "-pix_fmt", "rgba", "-"],
                                  capture_output=True, timeout=60).stdout
            if len(data) == wide * high * 4:
                found = wide, high, [sum(data[i:i + 3]) / 3 if data[i + 3] > 230 else None for i in range(0, len(data), 4)]
        except (OSError, subprocess.TimeoutExpired):
            pass
        if found is None:
            say(f"The label {name} is not in the app or can't be read", "problem")
        labels[name, height] = found
    return labels[name, height]


def label_score(shot, name, place):
    """How well the picture shows this label there: 1 is exactly, about 0 is something else."""
    left, top, height = place
    label = label_picture(name, height)
    if not label or not shot:
        return 0.0
    wide, high, wanted = label
    spots = [(i % wide, i // wide, v) for i, v in enumerate(wanted) if v is not None]
    mean = sum(v for _, _, v in spots) / len(spots)
    power, best = sum((v - mean) ** 2 for _, _, v in spots), 0.0
    for down in range(-2, 3):
        for aside in range(-2, 3):
            x0, y0 = round(left * WIDE) + aside, round(top * HIGH) + down
            seen = [sum(pixel_at(shot, x0 + x, y0 + y)) / 3 for x, y, _ in spots]
            usual = sum(seen) / len(seen)
            other = sum((v - usual) ** 2 for v in seen)
            if other > 1:
                best = max(best, sum((a - usual) * (v - mean) for a, (_, _, v) in zip(seen, spots)) / math.sqrt(other * power))
    return best


def pixel_at(shot, x, y):
    if not (0 <= x < WIDE and 0 <= y < HIGH):
        return 0, 0, 0
    return shot.data[(y * WIDE + x) * 3:(y * WIDE + x) * 3 + 3]


def in_box(area):
    """Where the small label of a box is."""
    return area[0] + 0.0085, area[1] + 0.015, 0.041


def check_label(what, shots, name, place, other=None):
    """At least one of up to 4 looks must show the label, and better than the other one."""
    shots = [s for s in shots if s][-4:]
    score = max([label_score(s, name, place) for s in shots], default=0)
    wrong = max([label_score(s, other, place) for s in shots], default=0) if other else 0
    text = f"{what} ({score:.2f}{f', {other} would be {wrong:.2f}' if other else ''})"
    if score > 0.6 and score > wrong:
        say(f"OK {text}")
    elif shots:
        problem(f"{text}: the label is not there")
        keep(shots[-1], "PROBLEM-" + re.sub(r"[^\w]+", "-", what)[:50])
    else:
        problem(f"{what}: there is no picture to look at")


def fans_behind(match, fans):
    """How many seconds the phone's picture is older than the GoPro's picture beside it."""
    if match is None or fans is None or phone.zero is None:
        return None
    return (camera.zero + match - phone.zero - fans + Phone.SECONDS / 2) % Phone.SECONDS - Phone.SECONDS / 2


def longest_still(rows):
    """rows = (time in ms, value). The longest time in s with the same value, looks without a value do not count."""
    best, first, last = 0.0, None, None
    for stamp, value in rows:
        if value is None:
            continue
        if value != last:
            first, last = stamp, value
        best = max(best, (stamp - first) / 1000)
    return best


def longest_run(rows):
    """rows = (time in ms, True or False). The longest time in s that it was true."""
    best, first = 0.0, None
    for stamp, value in rows:
        if not value:
            first = None
            continue
        first = stamp if first is None else first
        best = max(best, (stamp - first) / 1000)
    return best


def quiet(microphone=True):
    """Everything that viewers heard since the last look: never the phone's own tone, and not the iPad's microphone either."""
    now = air.now()
    if air.path != heard["path"]:
        heard.update(path=air.path, time=0)
    rows = air.sound(heard["time"], now)
    heard["time"] = now
    for title, tone, wanted in (("the phone's own sound", FANS_SOUND, True), ("the iPad's microphone", MIC, microphone)):
        # A beep that starts suddenly has a little of every tone in it. A real tone is there for longer.
        loud = [(row["time"], row[tone] > -50 and row[BOOM_TONE] < -40 and row[COURT_SOUND] < -50) for row in rows]
        long_enough = longest_run(loud)
        if wanted and long_enough >= 0.3:
            problem(f"viewers hear {title} for {long_enough:.1f} s, at {[t for t, there in loud if there][:5]} ms")
        elif wanted and rows:
            say(f"OK {title} is not heard in {(rows[-1]['time'] - rows[0]['time']) / 1000:.0f} s, at most {max(row[tone] for row in rows):.0f} dB")
    if not rows:
        say("There is no sound to listen to")


def phone_link():
    """The phone's connection as the pretend phone feels it."""
    return {"phone": phone.process.pid if phone.process else None, "again": phone.restarts}


def page_knows(word, value, seconds=5):
    """The app tells the page a moment later, and a tap before that would mean something else."""
    end = time.time() + seconds
    while time.time() < end:
        if app.js(f"N.stage.{word}") == value:
            return True
        time.sleep(0.2)
    problem(f"the page does not know after {seconds} s that '{word}' is {value}: {app.js('N.stage')}")
    return False


def phone_on():
    """The phone sends, and the app and its page say so."""
    if phone.process is None:  # if the app hung up, the pretend phone is already trying again by itself
        phone.start()
    now = wait_stage("the phone's pictures arrive", lambda s: s.get("phone") is True, 12)
    page_knows("phone", True)
    return now


def set_switch(key, on):
    """A switch the short way, only to get ready for a step. The buttons on the page are tested by p_moves and used by move()."""
    if stage().get(MOVES[key]) is not on:
        stage(f"switch {key} {'on' if on else 'off'}")
        wait_stage(f"{key} is {'on' if on else 'off'}", lambda s: s.get(MOVES[key]) is on, 4)


def move(key, on):
    """One tap on a Moves button on the live page. He must not have to open anything for it."""
    if app.page().get("sheet"):
        app.tap("close")
        time.sleep(0.4)
    if stage().get(MOVES[key]) is on:
        say(f"{key} is already {'on' if on else 'off'}")
        return
    page_knows(MOVES[key], not on)
    ok, value = app.ask("control", """(()=>{const all=[...document.querySelectorAll('[data-a="set:%s"]')],b=all.find(e=>{const r=e.getBoundingClientRect();
        return r.width>40&&r.height>30&&r.top>=0&&r.bottom<=innerHeight&&r.left>=0&&r.right<=innerWidth});if(!b)return all.length?'hidden':'NOT THERE';
        if(b.disabled)return 'DISABLED';b.click();return 'ok'})()""" % key)
    good = ok and value == "ok"
    say(f"Tap Moves {key}: {value}   [GoPro clock {camera.clock()}]", "tap" if good else "problem")
    if not good:
        problem(f"the Moves button {key} on the live page: {value}")
        stage(f"switch {key} {'on' if on else 'off'}")
    wait_stage(f"{key} is {'on' if on else 'off'}", lambda s: s.get(MOVES[key]) is on, 4)


def ready(three=False, box=True, side=False, board=False, high=False, wants_phone=True):
    """How a step begins: on the court, with these switches, the GoPro on, and the phone too."""
    stage(f"high {'on' if high else 'off'}")
    phone.let_go()
    if app.page().get("sheet"):
        app.tap("close")
    if camera.process is None:
        camera.start()
    go_home()
    for key, on in (("threeBox", three), ("liveBox", box), ("stageSide", side), ("camBoard", board)):
        set_switch(key, on)
    app.wait_page("viewers see the court", lambda p: p["screen"] == "court" and p["gopro"] == "on", 40)
    if wants_phone:
        phone_on()


def enough_recorded():
    app.wait("the recorder has enough", lambda s: s["recordingSegments"] >= 4 and s["recordingAge"] != "none" and float(s["recordingAge"]) < 5, 60)


def gopro_time(shot, area=WHOLE):
    """The time in a pretend GoPro picture, from its bar code, or from its big clock when something hides the code."""
    code = shot.code(area)
    return shot.clock(area) if code is None else code


def three_looks(start, end, high=False, every=250):
    """Every picture between two stream times: the big one, the live match at the left and the fans at the right."""
    live_at, fans_at = (LIVE3_HIGH, FANS3_HIGH) if high else (LIVE3, FANS3)
    result = []
    for shot in air.shots(start, end, every):
        live, fans = gopro_time(shot, live_at), shot.fans_code(fans_at)
        big = shot.clock(before=live)  # not its bar code: the tag in the middle stands on that and can turn it into another time
        around, late = air.behind(shot, big), air.behind(shot, live)
        if late is not None and not -4 < late < 6:
            live = late = None  # that was a part of the big picture
        result.append({"shot": shot, "big": big, "around": around, "live": live, "late": late, "fans": fans,
                       "pink": shot.share("m", upper(fans_at)), "replay": around is not None and around >= 2})
    return result


def edges(shot, area, test):
    """Where a box is, looked for only around the place where it should be."""
    x, y, w, h = area
    if board_low(shot):  # only the part above the scoreboard
        place = shot.place(test, (max(0, x - 0.03), y - 0.03, w + 0.05, 0.16))
        return place and (place[0], place[1], place[2], h)
    left, top = max(0, x - 0.03), max(0.2, y - 0.03)
    return shot.place(test, (left, top, min(1, x + w + 0.03) - left, min(1, y + h + 0.03) - top))


def board_low(shot):
    """In a time-out the scoreboard stands at the bottom, in front of the boxes. Its two white plates are there then."""
    return shot.share("w", (0.42, 0.8, 0.16, 0.12)) > 0.35


def live_edges(shot, area):
    """The color of the match in the box differs from the color of the replay around it most of the time."""
    x, y, w, h = area
    color, other = shot.color((x + 0.55 * w, y + 0.05 * h, 0.4 * w, 0.12 * h)), shot.color((0.36, 0.53, 0.28, 0.05))
    if not color or not other or max(abs(a - b) for a, b in zip(color, other)) < 40:
        return None

    def mine(pixel):
        near, far = (max(abs(a - b) for a, b in zip(pixel, c)) for c in (color, other))
        return near < 45 and near < far
    if board_low(shot):
        place = shot.place(mine, (max(0, x - 0.03), y - 0.03, w + 0.06, 0.16))
        return place and (place[0], place[1], place[2], h)
    place = shot.place(mine, (max(0, x - 0.03), max(0.2, y - 0.03), w + 0.06, h + 0.05))
    return place and (place[0], place[1], place[2], place[3] / COLOR_PART)


def usual_place(places):
    places = [p for p in places if p]
    return tuple(middle([p[i] for p in places]) for i in range(4)) if places else None


def judge_three(what, looks, high, name):
    """The replay is big, the match goes on at the left and the fans at the right, and all three move."""
    live_at, fans_at = (LIVE3_HIGH, FANS3_HIGH) if high else (LIVE3, FANS3)
    seen = [l for l in looks if l["replay"]]
    full = [l for l in seen if l["live"] is not None and l["fans"] is not None]
    ages = [l["around"] for l in seen]
    say(f"{what}: {len(looks)} looks, {len(seen)} with a replay ({min(ages, default=0):.0f} to {max(ages, default=0):.0f} s old), {len(full)} with all three pictures, "
        f"the match in the box is {[round(l['late'], 1) for l in full][:6]} s old, the phone's clock {[l['fans'] for l in full][:6]}")
    if full:
        keep(full[len(full) // 2]["shot"], name)
    elif looks:
        keep(looks[len(looks) // 2]["shot"], f"PROBLEM-{name}")
    if not seen:
        (say if os.getloadavg()[0] > 25 and len(looks) < 5 else problem)(f"{what}: viewers see no replay")
        return full
    if len(full) < 0.5 * len(seen):
        problem(f"{what}: not all three pictures are there ({len(full)} of {len(seen)} looks, the match in {sum(l['live'] is not None for l in seen)}, "
                f"the fans in {sum(l['fans'] is not None for l in seen)})")
    if not full:
        return full
    for title, values in (("the replay", [l["big"] for l in full]), ("the live match at the left", [l["live"] for l in full]), ("the fans at the right", [l["fans"] for l in full])):
        if len(set(values)) > 1:
            say(f"OK {what}: {title} moves: {[round(v, 1) for v in values[:8]]}")
        elif len(values) < 3 or os.getloadavg()[0] > 40:
            say(f"{what}: can't see well if {title} moves: {values}")
        else:
            problem(f"{what}: {title} stands still: {values}")
    for title, key in (("the live match", "live"), ("the fans' picture", "fans")):
        still = longest_still([(l["shot"].time, l[key]) for l in full])
        if still > 1.5:
            (say if os.getloadavg()[0] > 25 else problem)(f"{what}: {title} stood still for {still:.1f} s")
    late = middle([l["late"] for l in full])
    if late > 4:
        problem(f"{what}: the match in the box is {late:.1f} s late")
    lag = middle([fans_behind(l["live"], l["fans"]) for l in full])
    say(f"{what}: the phone's picture is {lag:+.1f} s older than the match beside it")
    if abs(lag) > 4:
        problem(f"{what}: the phone's picture and the match are {abs(lag):.1f} s apart")
    some = full[::max(1, len(full) // 8)]
    for title, wanted, place in (("the live match", live_at, usual_place([live_edges(l["shot"], live_at) for l in some])),
                                 ("the fans", fans_at, usual_place([edges(l["shot"], fans_at, lambda p: kind(p) in "mw") for l in some]))):
        if place is None:
            say(f"{what}: {title}: the right place by the bar code, the edges could not be measured")
        elif is_near(place, wanted, 0.04 if title == "the live match" else NEAR):
            say(f"OK {what}: {title} at {in_words(place)}")
        else:
            problem(f"{what}: {title} at {in_words(place)}, should be at {in_words(wanted)}")
    shots = [l["shot"] for l in full]
    check_label(f"{what}: LIVE on the match", shots, "label-live.png", in_box(live_at), "label-fans.png")
    check_label(f"{what}: FANS on the phone's picture", shots, "label-fans.png", in_box(fans_at), "label-live.png")
    return full


def words_on_stream():
    """Every word of the scoreboard page that viewers see, with its place in parts of the picture, and if it belongs to the replay tag."""
    ok, value = app.ask("overlay", """(()=>{const d=sb.contentDocument,w=sb.contentWindow,g=d.getElementById('tag'),out=[];
        const seen=e=>{for(;e&&e.nodeType===1;e=e.parentElement){const c=w.getComputedStyle(e);if(c.display==='none'||c.visibility==='hidden'||+c.opacity<.2)return false}return true};
        const box=r=>[r.left/1920,r.top/1080,r.width/1920,r.height/1080].map(v=>+v.toFixed(4));
        const walk=d.createTreeWalker(d.body,4);while(walk.nextNode()){const t=walk.currentNode,p=t.parentElement;if(!t.data.trim()||/^(SCRIPT|STYLE)$/.test(p.tagName)||!seen(p))continue;
          const k=d.createRange();k.selectNodeContents(t);const r=k.getBoundingClientRect();if(r.width>1&&r.right>0&&r.left<1920&&r.bottom>0&&r.top<1080)out.push([t.data.trim().slice(0,30),!!(g&&g.contains(p)),box(r)])}
        const all=g?[g,...g.querySelectorAll('*')].map(e=>e.getBoundingClientRect()).filter(r=>r.width>1&&r.height>1):[];
        return JSON.stringify({words:out,on:!!g&&seen(g),tag:all.length?box({left:Math.min(...all.map(r=>r.left)),top:Math.min(...all.map(r=>r.top)),
          width:Math.max(...all.map(r=>r.right))-Math.min(...all.map(r=>r.left)),height:Math.max(...all.map(r=>r.bottom))-Math.min(...all.map(r=>r.top))}):null})})()""")
    try:
        return json.loads(value) if ok else {}
    except (TypeError, ValueError):
        return {}


def overlap(a, b, spare=0.002):
    return min(a[0] + a[2], b[0] + b[2]) - max(a[0], b[0]) > spare and min(a[1] + a[3], b[1] + b[3]) - max(a[1], b[1]) > spare


def check_tag(what, high):
    """The replay tag and the name above it stand between the two boxes, and nothing covers them."""
    now = {}
    for _ in range(8):  # it slides in
        now = words_on_stream()
        if now.get("on") and now.get("tag"):
            time.sleep(0.6)
            now = words_on_stream()
            break
        time.sleep(0.3)
    tag, words = now.get("tag"), now.get("words") or []
    if not tag or not now.get("on"):
        problem(f"{what}: the replay tag is not there: {json.dumps(now, ensure_ascii=False)[:300]}")
        return
    say(f"{what}: the tag {[w[0] for w in words if w[1]]} is at {in_words(tag)}")
    if tag[0] < 0.33 or tag[0] + tag[2] > 0.67 or tag[1] + tag[3] > 1:
        problem(f"{what}: the tag is not in the middle between the boxes: {in_words(tag)}")
    for title, box in zip(("live match", "fans"), (LIVE3_HIGH, FANS3_HIGH) if high else (LIVE3, FANS3)):
        if overlap(tag, box):
            problem(f"{what}: the box of the {title} and the replay tag are at the same place: {in_words(tag)}")
    on_it = [w[0] for w in words if not w[1] and overlap(tag, w[2])]
    if on_it:
        problem(f"{what}: the replay tag stands on these words: {on_it}")


def replay_plays(what, button="pt:0:3"):
    """Taps a point with a replay and waits until it is on stream. Gives the stream time, or None."""
    shot = air.newest()
    if shot and court_full(shot):
        learn_live(shot)
    if air.live is None:
        court_again(air.now(), limit=10)
    enough_recorded()
    app.tap(button)
    if not app.wait(f"{what}: the replay is on stream", lambda s: "playing" in s["replay"] or "missed" in s["replay"], 20):
        return None
    if "missed" in app.latest["replay"]:
        problem(f"{what}: the replay was missed")
        return None
    return air.now()


def three_boom(what, high, name, button="pt:0:3"):
    """A point with a replay, and all three pictures in it."""
    start = replay_plays(what, button)
    if start is None:
        return
    time.sleep(1)
    check_tag(what, high)
    app.look(name)
    app.wait(f"{what}: the replay is over", lambda s: s["replay"] == "idle", 26)
    end = air.now()
    time.sleep(2)
    judge_three(what, three_looks(start, end + 1000, high), high, name)
    court_again(end)
    now = air.now()
    left = [s for s in air.shots(now - 1200, now, 300) if s.share("m", WHOLE, 6) > 0.03 or not court_full(s)]
    if left:
        problem(f"{what}: something is still there after the replay")
        keep(left[-1], f"PROBLEM-{name}-after")


def phone_gone(what, since, read, there, name, until=None):
    """The phone's pictures stopped. Viewers may have the last one for about 1 s, and never a black one."""
    until = until or air.now()
    rows = [(s.time, read(s), there(s), all_black(s), s) for s in air.shots(since - 1500, until, 100)]
    codes = [(stamp, code) for stamp, code, *_ in rows if code is not None]
    if not codes:
        problem(f"{what}: the phone's picture could not be read before it stopped")
        return
    newest = codes[-1][1]
    last = next(stamp for stamp, code in codes if code == newest)
    end = next((stamp for number, (stamp, *_) in enumerate(rows) if stamp > last and not any(r[2] for r in rows[number:number + 5])), None)
    black = longest_run([(stamp, dark) for stamp, _, _, dark, _ in rows])
    if end is None:
        problem(f"{what}: the phone's last picture is still there after {(until - last) / 1000:.1f} s")
        keep(rows[-1][4], f"PROBLEM-{name}")
    else:
        took = (end - last) / 1000
        say(f"OK {what}: the phone's last picture is gone after {took:.1f} s")
        too_late(f"{what}: the phone's last picture is gone", took, GONE_LIMIT)
        keep(next(r[4] for r in rows if r[0] == end), name)
    if black > 0.5:
        problem(f"{what}: the picture is black for {black:.1f} s")


def gopro_stays(what, seconds):
    """The phone comes or goes, and the app must not think for a moment that it is the GoPro."""
    end, rows = time.time() + seconds, []
    while time.time() < end:
        status, page = app.status(), app.page()
        if status and page.get("gopro"):
            rows.append((time.time() * 1000, not (status.get("cameraActive") and status.get("cameraFramesArriving")) or page["gopro"] != "on" or page.get("screen") == "away"))
        time.sleep(0.2)
    lost = longest_run(rows)
    if sum(bad for _, bad in rows) and (lost > 1 or os.getloadavg()[0] < 25):
        problem(f"{what}: the app lost the GoPro for {lost:.1f} s, in {sum(bad for _, bad in rows)} of {len(rows)} looks: {app.latest.get('cameraFramesArriving')} {app.page()}")
    else:
        say(f"OK {what}: the GoPro stays on in all {len(rows)} looks")


def no_other_picture(what, since, until, good):
    """Between two cameras viewers see neither the court nor black."""
    shots = air.shots(since, until, 100)
    court = [round(s.time / 1000, 1) for s in shots if s.code() is not None or s.code(SMALL) is not None or board_there(s) or (s.clock() is not None)]
    black = [round(s.time / 1000, 1) for s in shots if s.share("d", WHOLE, 6) > 0.5]
    check(f"{what}: no court in between ({len(shots)} looks)", not court, court[:10])
    check(f"{what}: no black in between", not black, black[:10])


def picture_delay(read, film_start, length):
    """From the camera to the viewer. The smallest of some looks, because the looking itself takes time."""
    found = []
    for _ in range(4):
        shot = air.newest()
        code = shot and read(shot)
        now = time.time()
        air.update()
        came = next((t["time"] for t in reversed(air.tags) if t["kind"] == 9 and not t["head"]), 0)
        if code is not None:
            found.append((now - (came - shot.time) / 1000 - film_start - code + length / 2) % length - length / 2)
        time.sleep(0.5)
    return min(found) if found else None


# ---- the steps
def p_open():
    """3 Open the app with the small picture, the phone's switch is off"""
    v_open()
    now = stage()
    check("three pictures are off in a new app", now.get("three") is False, now)
    check("no phone is there yet", now.get("phone") is False, now)


def p_no_phone():
    """P1 Three pictures are on but there is no phone: the replay is as before, and the button Phone changes nothing for viewers"""
    ready(three=True, high=True, wants_phone=False)
    before = lines()
    play_boom("BOOM with three pictures on, but no phone", True, "p01-three-without-phone")
    stage("high off")
    since = air.now()
    ok, value = app.ask("control", "(()=>{const b=document.querySelector(%s);if(!b)return 'NOT THERE';b.click();return 'ok'})()" % json.dumps(BUTTONS["phone"]))
    say(f"Tap #{BUTTONS['phone']} without a phone: {value}", "tap")
    check("there is a button for the phone", ok and value == "ok", value)
    time.sleep(3)
    app.picture("p01-set-up-the-phone")
    page, link = app.page(), app.js("({url:N.phoneLink&&N.phoneLink.url,err:N.phoneLink&&N.phoneLink.err,qr:((N.phoneLink&&N.phoneLink.qr)||'').length})") or {}
    say(f"The page is on '{page.get('sheet')}', the phone's address: {link}")
    check("the button opens the page that says how to set up the phone", page.get("sheet") == "phone", page.get("sheet"))
    if not link.get("url"):
        app.ask("control", "send({t:'phone'});'sent'")
        time.sleep(2)
        link = app.js("({url:N.phoneLink&&N.phoneLink.url,err:N.phoneLink&&N.phoneLink.err,qr:((N.phoneLink&&N.phoneLink.qr)||'').length})") or {}
    check("the address for the phone has the GoPro's port and the word phone",
          bool(re.fullmatch(r"rtmp://(?!127\.|localhost)[^/:]+:1935/live/phone", link.get("url") or "")) or link.get("err") == "wifi", link)
    if link.get("err") != "wifi":
        read_square(link.get("url") or "")
    if app.page().get("sheet"):
        app.tap("close")
    time.sleep(5)
    wrong = [round(s.time / 1000, 1) for s in air.shots(since, air.now(), 400) if not court_full(s)]
    check("viewers see only the court when there is no phone", not wrong, wrong[:10])
    now = stage()
    check("the app stays on the court without a phone", now.get("v") == "court" and not now.get("mic"), now)
    since = air.now()
    say("Both without a phone uses the iPad camera, as before")
    view("both")
    wait_air("the iPad camera with the GoPro in a box", ipad_and_box, 6, since)
    check("the second camera is the iPad's", stage().get("src") == "ipad", stage())
    since = view("court")
    court_again(since)
    check_lines(before, "Without a phone")
    quiet(microphone=False)  # it was on with the iPad camera, as it should


SQUARE = """import CoreImage
import Foundation
let small = CIImage(contentsOf: URL(fileURLWithPath: CommandLine.arguments[1]))!
let size = max(1, (900 / small.extent.width).rounded(.up))
let image = small.samplingNearest().transformed(by: CGAffineTransform(scaleX: size, y: size))
let paper = CIImage(color: .white).cropped(to: image.extent.insetBy(dx: -120, dy: -120))
let detector = CIDetector(ofType: CIDetectorTypeQRCode, context: nil, options: [CIDetectorAccuracy: CIDetectorAccuracyHigh])!
for found in detector.features(in: image.composited(over: paper)) {
    if let square = found as? CIQRCodeFeature, let text = square.messageString { print(text) }
}
"""


def read_square(url):
    """What the iPhone's camera reads in the square on the page. The Mac reads it with its own tool."""
    data = app.js("(N.phoneLink&&N.phoneLink.qr)||''") or ""
    match = re.fullmatch(r"data:image/png;base64,([A-Za-z0-9+/=]+)", data)
    check("there is a square (QR code) for the phone", bool(match), data[:60])
    if not match:
        return
    (PICTURES / "p01-square.png").write_bytes(base64.b64decode(match[1]))
    (WORK / "square.swift").write_text(SQUARE)
    text = run("xcrun", "--sdk", "macosx", "swift", WORK / "square.swift", PICTURES / "p01-square.png", timeout=120).strip()
    if not text:
        say("The Mac could not read the square, so what is in it is not checked here. The picture is p01-square.png")
        return
    say(f"In the square: {urllib.parse.unquote(text)}")
    try:
        settings = json.loads(urllib.parse.unquote(text.split("?", 1)[1]))
        stream = settings["streams"][0]
    except (IndexError, KeyError, ValueError, TypeError) as error:
        problem(f"Moblin on the phone can't read the square ({error}): {text[:200]}")
        return
    video = stream.get("video") or {}
    check("the square opens Moblin", text.startswith("moblin://"), text[:40])
    check("the square has the right address", stream.get("url") == url, (stream.get("url"), url))
    check("the square has a name and is chosen in Moblin", stream.get("name") == "Impact Live fans" and stream.get("selected") is True, stream)
    check("the square has the small picture for the phone", (video.get("resolution"), video.get("fps"), video.get("bitrate"), video.get("codec"), video.get("maxKeyFrameInterval"))
          == ("1280x720", 30, 2500000, "H.264/AVC", 1), video)


def p_connects():
    """P2 The phone connects while the GoPro runs: nothing changes for viewers"""
    ready(wants_phone=False)
    shot, _ = court_again(air.now(), limit=10)
    before, since = lines(), air.now()
    configurations = app.status()
    phone_on()
    gopro_stays("While the phone connects", 6)
    shots = air.shots(since, air.now(), 250)
    wrong = [round(s.time / 1000, 1) for s in shots if not court_full(s) or s.share("m", WHOLE, 6) > 0.02]
    check(f"viewers see only the court while the phone connects ({len(shots)} looks)", not wrong, wrong[:10])
    if shot and shots:
        check("the score is the same", same_score(shots[-1], shot))
    late = [air.behind(s, s.code()) for s in shots]
    late = [round(v, 1) for v in late if v is not None]
    check("the GoPro's picture does not jump", bool(late) and max(late) - min(late) < 1.5, late)
    app.wait("the recorder goes on", lambda s: s["recordingSegments"] >= min(4, configurations.get("recordingSegments", 0)) and float(s["recordingAge"]) < 5, 30)
    now = stage()
    check("the phone does not take the picture by itself", now.get("v") == "court" and now.get("shown") == "court" and not now.get("mic"), now)
    app.picture("p02-phone-connected-buttons")
    check_lines(before, "With the phone")
    quiet()


def p_full():
    """P3 One tap: the phone full screen with its label, no scoreboard, no microphone. One tap back"""
    ready()
    wanted, _ = court_again(air.now(), limit=10)
    score, before, link = app.page().get("shown"), lines(), phone_link()
    gopro_delay = picture_delay(lambda s: s.code(), camera.zero, 480)
    since = view("phone")
    shot, _ = wait_air("the phone full screen, no scoreboard", phone_full, 6, since, "p03-phone")
    app.look("phone")
    app.picture("p03-phone-buttons")
    time.sleep(2)
    now = air.now()
    shots = [s for s in air.shots(now - 1500, now, 400) if phone_full(s)]
    if shot:
        check_label("the label FANS on the phone's picture", shots, "label-fans-big.png", BIG_LABEL, "label-interview.png")
        found, worst = shot.markers(covered=UNDER_LABEL)
        check("the phone's picture fills the screen and keeps its form", found >= len(MARKERS) - 1 and worst < 0.02, (found, worst))
    moves("the phone's picture", lambda s: s.fans_code())
    delay = picture_delay(lambda s: s.fans_code(), phone.zero, Phone.SECONDS)
    say(f"From the camera to the viewer: the GoPro {gopro_delay if gopro_delay is None else round(gopro_delay, 1)} s, the phone {delay if delay is None else round(delay, 1)} s")
    if delay is not None and gopro_delay is not None and delay - gopro_delay > 3:
        (say if os.getloadavg()[0] > 40 else problem)(f"the phone's picture is {delay - gopro_delay:.1f} s later than the GoPro's")
    now = stage()
    check("the app says that viewers see the phone, and the microphone is off", now.get("shown") == "phone" and now.get("mic") is False and now.get("attached") is not True, now)
    wait_sound("the iPad's microphone is silent on the phone", MIC, False, 6, since)
    wait_sound("the court stays silent", COURT_SOUND, False, 6, air.now() - 1000)
    say("The court sound works as always while the phone shows")
    since = air.now()
    app.tap("mute")
    wait_sound("viewers hear the court under the phone's picture", COURT_SOUND, True, 6, since)
    check("the mute button is the court's, not the microphone's", app.status().get("muted") is False and not stage().get("micMuted") and not stage().get("mic"), stage())
    app.tap("mute")
    app.wait("the court is muted again", lambda s: s["muted"], 6)
    check_lines(before, "On the phone")
    say("The scoreboard over the phone's picture, if he wants it")
    since = air.now()
    move("camBoard", True)
    wait_air("the scoreboard over the phone's picture", lambda s: board_there(s) and s.share("m", (0, 0.4, 1, 0.45), 6) > 0.85, 6, since, "p03-phone-with-board")
    since = air.now()
    move("camBoard", False)
    wait_air("the scoreboard is gone again", phone_full, 6, since)
    since = view("court")
    _, first = court_again(since, "p03-back", 3)
    if wanted and first:
        wait_air("the scoreboard shows the right score", lambda s: court_full(s) and same_score(s, wanted), 3, first - 1)
    check("the score is as before", app.page().get("shown") == score, (score, app.page().get("shown")))
    check("the phone kept its connection", phone_link() == link, (link, phone_link()))
    check_lines(before, "Back from the phone")
    quiet()


def p_both():
    """P4 Both with the phone: the GoPro in a small box, then side by side"""
    ready()
    before, link = lines(), phone_link()
    since = view("both")
    shot = panels("the phone with the GoPro in a box", phone_and_box, 6, since,
                  [("the GoPro's box", SMALL, lambda s: court_place(s, (0.5, 0.5, 0.5, 0.48)))], "p04-both")
    app.look("both-phone")
    app.picture("p04-both-buttons")
    now = stage()
    check("Both from the court uses the phone, without the microphone", now.get("src") == "phone" and now.get("mic") is False, now)
    if shot:
        found, worst = shot.markers(hidden=SMALL, covered=COVERED + UNDER_LABEL)
        check("the phone's picture behind the box fills the screen", found >= 2 and worst < 0.02, (found, worst))
        check("the scoreboard is there on Both", board_there(shot))
        check_label("the label FANS on Both", [shot], "label-fans-big.png", BIG_LABEL, "label-interview.png")
        check_label("the label LIVE on the GoPro's box", [shot], "label-live.png", in_box(SMALL), "label-fans.png")
        lag = fans_behind(gopro_time(shot, SMALL), shot.fans_code())
        say(f"On Both the phone's picture is {'?' if lag is None else f'{lag:+.1f}'} s older than the GoPro's")
    moves("the GoPro in the box", lambda s: gopro_time(s, SMALL))
    moves("the phone behind it", lambda s: s.fans_code())
    since = air.now()
    move("stageSide", True)
    shot = panels("the GoPro and the phone side by side", phone_side, 6, since,
                  [("the GoPro on the left", SIDE_COURT, lambda s: wide(s.place(lambda p: kind(p) == "c", (0, 0.25, 1, 0.4)))),
                   ("the phone on the right", SIDE_IPAD, lambda s: wide(s.place(lambda p: kind(p) in "mw", (0.35, 0.42, 0.65, 0.4))))], "p04-side-by-side")
    app.look("side-by-side-phone")
    if shot:
        check("the scoreboard is in the middle", board_there(shot, MIDDLE_BOARD))
        found, worst = shot.markers(SIDE_IPAD, covered=COVERED_SIDE + ((0.52, 0.87, 0.25, 0.1),))
        check("the phone's picture is cut, not squeezed", found >= 2 and worst < 0.02, (found, worst))
        check_label("the label FANS side by side", [shot], "label-fans-big.png", SIDE_LABEL, "label-interview.png")
    moves("the phone side by side", lambda s: s.fans_code(SIDE_IPAD))
    since = air.now()
    move("stageSide", False)
    wait_air("the box again", phone_and_box, 6, since)
    check_lines(before, "On Both with the phone")
    check("the phone kept its connection", phone_link() == link, (link, phone_link()))
    since = view("court")
    court_again(since)
    quiet()


def p_ipad_and_back():
    """P5 From the phone to the iPad camera and back: no court and no black picture in between"""
    ready()
    before = lines()
    since = view("phone")
    wait_air("the phone full screen", phone_full, 6, since)
    time.sleep(1)
    quiet()
    since = view("ipad")
    _, first = wait_air("the iPad camera after the phone", ipad_full, 6, since, "p05-ipad-after-phone")
    wait_sound("viewers hear the iPad's microphone", MIC, True, 6, since)
    time.sleep(1)
    if first:
        no_other_picture("From the phone to the iPad camera", since, first + 500, ipad_full)
    since = view("both")
    wait_air("Both after the iPad camera keeps the iPad camera", ipad_and_box, 6, since)
    check("the second camera is still the iPad's", stage().get("src") == "ipad" and stage().get("mic") is True, stage())
    since = view("phone")
    _, first = wait_air("the phone after the iPad camera", phone_full, 6, since, "p05-phone-after-ipad")
    wait_sound("the iPad's microphone is off again on the phone", MIC, False, 4, since)
    since = view("ipad")
    wait_air("the iPad camera again", ipad_full, 6, since)
    time.sleep(1)
    since = view("phone")
    _, first = wait_air("the phone again", phone_full, 6, since)
    time.sleep(1)
    if first:
        no_other_picture("From the iPad camera to the phone", since, first + 500, phone_full)
    wait_sound("the iPad's microphone is off on the phone", MIC, False, 4, since)
    now = stage()
    check("the app is on the phone, the microphone is off", now.get("v") == "phone" and now.get("mic") is False, now)
    quiet(microphone=False)
    check_lines(before, "Between the two cameras")
    since = view("court")
    court_again(since)
    time.sleep(2)
    quiet()


def p_three():
    """P6 BOOM with three pictures: the replay big, the match at the bottom left, the fans at the bottom right. Then with the boxes high"""
    ready()
    before, link, score = lines(), phone_link(), app.page()["shown"]["pts"]
    check("the switch for three pictures is off before", stage().get("three") is False, stage())
    move("threeBox", True)
    three_boom("BOOM with three pictures", False, "p06-three")
    pts = app.page()["shown"]["pts"]
    check("the point counts", pts == [score[0] + 1, score[1]], (score, pts))
    stage("high on")
    three_boom("BOOM with the boxes high", True, "p06-three-high")
    stage("high off")
    check_lines(before, "After the replays with three pictures")
    check("the phone kept its connection", phone_link() == link, (link, phone_link()))
    quiet()


def time_out_plays(what):
    """Tap Time-out and wait for its replays. Gives the stream time, or None."""
    app.wait("a replay is saved", lambda s: s["reelSet"] >= 1, 20)
    app.tap("brk")
    time.sleep(0.4)
    app.tap_if_there("tm:0")
    return air.now() if app.wait(f"{what}: the replays are on stream", lambda s: s["reelOnStream"], 20) else None


def p_time_out():
    """P7 A time-out with three pictures, until STOP"""
    ready(three=True)
    before = lines()
    start = time_out_plays("The time-out")
    if start is None:
        app.tap_if_there("rstop")
        return
    time.sleep(3)
    check_tag("The time-out", False)
    app.look("time-out-three")
    app.picture("p07-time-out-buttons")
    time.sleep(12)
    end = air.now()
    full = judge_three("The time-out", three_looks(start, end, every=300), False, "p07-time-out-three")
    if full:
        shot = full[len(full) // 2]["shot"]
        pink = shot.share("m", (0.672, 0.81, 0.08, 0.13))
        check("the scoreboard at the bottom stands in front of the boxes", board_low(shot) and pink < 0.15, (board_low(shot), round(pink, 2)))
        words = [w for w in words_on_stream().get("words") or [] if "TIME-OUT" in w[0]]
        say(f"The words TIME-OUT: {words}")
        check("the words TIME-OUT are on", bool(words))
    check("the time-out goes on until STOP", app.status().get("reel") != "idle", app.latest.get("reel"))
    since = air.now()
    app.tap("rstop")
    reel_must_stop("with STOP")
    court_again(since, "p07-after-stop", 8)
    time.sleep(1.5)
    now = air.now()
    left = [s for s in air.shots(now - 1200, now, 300) if s.share("m", WHOLE, 6) > 0.03]
    check("no box is left after STOP", not left, len(left))
    check_lines(before, "After the time-out")
    quiet()


def p_drop_in_replay():
    """P8 The phone drops in the middle of a replay with three pictures, and comes back by itself"""
    ready(three=True)
    before, start = lines(), replay_plays("WOW before the phone drops", "pt:1:4")
    if start is None:
        return
    if not wait_air("all three pictures", lambda s: s.fans_code(FANS3) is not None and gopro_time(s, LIVE3) is not None, 6, start)[0]:
        return
    since = air.now()
    phone.stop()
    gopro_stays("The phone drops in a replay", 4)
    playing = "playing" in str(app.status().get("replay"))
    looks = three_looks(since, air.now())
    phone_gone("The phone drops in a replay", since, lambda s: s.fans_code(FANS3), lambda s: s.share("m", upper(FANS3)) > 0.2, "p08-dropped-in-replay")
    black = longest_run([(l["shot"].time, l["shot"].share("d", upper(FANS3)) > 0.8) for l in looks])
    check("no black box where the fans were", black < 1, round(black, 1))
    seen = [l for l in looks if l["replay"]]
    if playing and seen:
        with_match = [l["live"] for l in seen if l["live"] is not None]
        check(f"the replay and the match go on without the phone ({len(with_match)} of {len(seen)} looks)", len(set(with_match)) > 1 or len(seen) < 3, with_match[:8])
    else:
        say("The replay was over too soon to see how it goes on")
    app.wait("the replay is over", lambda s: s["replay"] == "idle", 26)
    court_again(air.now())
    wait_stage("the app says that there is no phone", lambda s: s.get("phone") is False, 5)
    check_lines(before, "After the phone dropped in a replay")
    say("The phone goes live again. Nothing is tapped on the iPad")
    phone_on()
    three_boom("BOOM after the phone is back", False, "p08-phone-is-back")
    quiet()


def back_to_court_alone(what, since, name, limit=5):
    """The phone dropped while it showed: the GoPro with the scoreboard comes back, and nobody had to tap."""
    wait_air(f"{what}: the GoPro with the scoreboard comes back by itself", court_full, limit, since, name)
    now = wait_stage(f"{what}: the app is on the court", lambda s: s.get("v") == "court" and not s.get("mic"), 5)
    check(f"{what}: the microphone stays off", now.get("mic") is False, now)


def phone_returns(what):
    """The phone sends again. Viewers keep a good picture, whatever the app shows."""
    since = air.now()
    phone_on()
    time.sleep(4)
    now = stage()
    say(f"{what}, the phone is back: {json.dumps(now)}")
    good = {"court": court_full, "phone": phone_full, "both": phone_and_box}.get(now.get("v"), court_full)
    wrong = [round(s.time / 1000, 1) for s in air.shots(since, air.now(), 300) if not (good(s) or court_full(s) or s.share("m", WHOLE, 6) > 0.1)]
    check(f"{what}: viewers always have a picture while the phone comes back", not wrong, wrong[:10])
    since = air.now()
    if now.get("v") != "phone":
        view("phone")
    wait_air(f"{what}: the phone can be shown again", phone_full, 6, since)
    since = view("court")
    court_again(since)


def p_drop_in_both():
    """P9 The phone drops during Both, then while it is full screen because it is too far from the Wi-Fi"""
    ready()
    before = lines()
    since = view("both")
    wait_air("the phone with the GoPro in a box", phone_and_box, 6, since)
    time.sleep(2)
    since = air.now()
    phone.stop()
    gopro_stays("The phone drops on Both", 3)
    back_to_court_alone("The phone drops on Both", since, "p09-dropped-on-both")
    phone_gone("The phone drops on Both", since, lambda s: s.fans_code(), lambda s: s.share("m", (0.03, 0.42, 0.6, 0.3), 4) > 0.2, "p09-both-gone")
    app.picture("p09-dropped-buttons")
    check_lines(before, "After the phone dropped on Both")
    phone_returns("After Both")
    before = lines()
    since = view("phone")
    wait_air("the phone full screen", phone_full, 6, since)
    time.sleep(2)
    since = air.now()
    phone.hang()
    gopro_stays("The phone is out of reach", 3)
    back_to_court_alone("The phone is out of reach", since, "p09-out-of-reach", 7)  # its pictures wait for about 2 s in the app
    phone_gone("The phone is out of reach", since, lambda s: s.fans_code(), lambda s: s.share("m", (0.03, 0.42, 0.9, 0.3), 4) > 0.2, "p09-full-gone")
    check_lines(before, "After the phone was out of reach")
    say("The phone connects again, but its old connection is still open")
    phone_returns("After it was out of reach")
    phone.let_go()
    say("The old connection of the phone ends at last. The new one must stay")
    link = phone_link()
    time.sleep(4)
    now = stage()
    check("the phone still sends when its old connection ends", now.get("phone") is True and phone_link() == link, (now, link, phone_link()))
    quiet()


def p_gopro_lost():
    """P10 The GoPro drops while the phone shows, and the phone does not hide a lost GoPro"""
    ready()
    link = phone_link()
    since = view("phone")
    wait_air("the phone full screen", phone_full, 6, since)
    since = air.now()
    camera.stop()
    time.sleep(6)
    wrong = [round(s.time / 1000, 1) for s in air.shots(since, air.now(), 400) if not phone_full(s)]
    check("viewers keep the phone's picture when the GoPro is lost", not wrong, wrong[:10])
    moves("the phone's picture without a GoPro", lambda s: s.fans_code())
    status = app.status()
    check("the app knows that the GoPro is lost although the phone sends", not status.get("cameraFramesArriving") and app.page().get("gopro") != "on",
          (status.get("cameraFramesArriving"), app.page().get("gopro")))
    since = view("both")
    time.sleep(3)
    now = air.now()
    box = [s for s in air.shots(now - 1500, now, 300) if s.share("m", inner(SMALL)) < 0.6]
    check("Both without a GoPro has no empty box", not box, len(box))
    if box:
        keep(box[-1], "PROBLEM-p10-empty-box")
    since = view("court")
    app.wait_page("the court says 'back in a moment'", lambda p: p["screen"] == "away", 12)
    wait_air("viewers see 'back in a moment'", away_there, 8, since, "p10-away")
    check("the phone still sends", stage().get("phone") is True and phone_link() == link, (stage(), link, phone_link()))
    wait_sound("the iPad's microphone is off", MIC, False, 6, air.now() - 1000)
    since = view("phone")
    wait_air("the phone can be shown with no GoPro at all", phone_full, 8, since, "p10-phone-without-gopro")
    camera.start()
    app.wait_page("the GoPro is back", lambda p: p["gopro"] == "on", 40)
    check("still on the phone when the GoPro is back", stage().get("v") == "phone", stage())
    since = view("court")
    court_again(since, "p10-gopro-back", 15)
    say("The GoPro drops on the court while the phone goes on sending")
    since, started = air.now(), time.time()
    camera.stop()
    app.wait("the app notices that the GoPro's pictures stopped", lambda s: not s["cameraFramesArriving"], 12)
    too_late("the app notices the lost GoPro", time.time() - started, 8)
    app.wait_page("the page says so", lambda p: p["screen"] == "away" and p["gopro"] != "on", 15)
    wait_air("viewers see 'back in a moment', not the phone", away_there, 12, since)
    check("the phone went on all the time", stage().get("phone") is True and phone_link() == link, (stage(), link, phone_link()))
    camera.start()
    app.wait_page("the court is back", lambda p: p["screen"] == "court" and p["gopro"] == "on", 40)
    court_again(air.now(), limit=20)
    quiet()


def p_moves():
    """P11 The four Moves buttons on the live page change the next replay or view"""
    ready()
    page = app.js("""Object.fromEntries(['liveBox','threeBox','stageSide','camBoard'].map(k=>{const b=document.querySelector('.mvs [data-a="set:'+k+'"]'),r=b&&b.getBoundingClientRect();
        return [k,b?{text:b.innerText.trim(),on:b.classList.contains('on'),size:[Math.round(r.width),Math.round(r.height)],seen:r.bottom<=innerHeight&&r.right<=innerWidth&&r.top>=0}:null]}))""") or {}
    say(f"The Moves buttons: {json.dumps(page, ensure_ascii=False)}")
    check("all four Moves buttons are on the live page", len(page) == 4 and all(b and b["seen"] and min(b["size"]) >= 40 for b in page.values()), page)
    now = stage()
    check("the buttons say what is on", all(page.get(k) and page[k]["on"] == bool(now.get(word)) for k, word in MOVES.items()), (page, now))
    app.picture("p11-moves")
    stage("high on")
    move("liveBox", False)
    play_boom("BOOM with the small box off", False, "p11-box-off")
    move("liveBox", True)
    play_boom("BOOM with the small box on", True, "p11-box-on")
    move("threeBox", True)
    three_boom("BOOM with Three on", True, "p11-three-on")
    move("threeBox", False)
    stage("high off")
    say("Side by side and the scoreboard, set on the court, count for the next view")
    move("stageSide", True)
    move("camBoard", True)
    since = view("both")
    wait_air("Both begins side by side", phone_side, 6, since)
    since = view("phone")
    wait_air("the phone begins with the scoreboard", lambda s: board_there(s) and s.share("m", (0, 0.4, 1, 0.45), 6) > 0.85, 6, since)
    move("stageSide", False)
    since = air.now()
    move("camBoard", False)
    wait_air("the phone without the scoreboard", phone_full, 6, since)
    app.picture("p11-moves-on-the-phone")
    since = view("court")
    court_again(since)
    app.wait("the score and the stream are right", lambda s: s["live"] and s["connected"], 5)
    quiet()


PHONE_LOAD = [("", None, 0), ("seconds", "seconds", 0), ("pics/s", "fps", 1), ("longest gap s", "gap", 2), ("app fps", "app", 1), ("repeated/s", "repeated", 1), ("left out", "dropped", 0),
              ("kbps", "kbps", 0), ("memory MB", "memory", 0), ("web MB", "web", 0), ("cpu %", "cpu", 0), ("threads", "threads", 0), ("Mac load", "load", 0)]
phone_load = {}


def measure(what, seconds=25):
    """Pictures that viewers get in every second, memory and processor of the app, in this situation."""
    time.sleep(3)
    start, began, first, rows = air.now(), time.time(), app.status(), []
    _, _, busy, _ = long.process(app.pid)
    while time.time() - began < seconds:
        memory, _, _, threads = long.process(app.pid)
        rows.append({"memory": memory, "threads": threads, "web": long.web_memory(), "load": os.getloadavg()[0], "app": app.status().get("fps")})
        time.sleep(3)
    end, spent, last = air.now(), time.time() - began, app.status()
    _, _, later, _ = long.process(app.pid)
    pictures = sorted(t["time"] for t in air.tags if t["kind"] == 9 and not t["head"] and start < t["time"] <= end)
    seconds = max((end - start) / 1000, 0.1)

    def usual(key):
        return middle([r[key] for r in rows if r.get(key) is not None])

    def more(key):
        return max(0, (last.get(key) or 0) - (first.get(key) or 0))
    phone_load[what] = {"seconds": seconds, "fps": len(pictures) / seconds, "gap": max([b - a for a, b in zip([start] + pictures, pictures + [end])], default=0) / 1000,
                        "app": usual("app"), "repeated": more("repeatedPictures") / spent, "dropped": more("droppedVideo"),
                        "kbps": sum(t["size"] for t in air.tags if start < t["time"] <= end) * 8 / 1000 / seconds,
                        "memory": usual("memory"), "web": usual("web"), "threads": usual("threads"),
                        "cpu": 100 * (later - busy) / spent if busy is not None and later is not None else None,
                        "load": sum(r["load"] for r in rows) / len(rows) if rows else None}
    say(f"Measured, {what}: " + ", ".join(f"{title} {phone_load[what][key]:.{digits}f}" for title, key, digits in PHONE_LOAD[1:] if phone_load[what][key] is not None))


def load_table(rows):
    lines = [[t[0] for t in PHONE_LOAD]] + [[name] + ["-" if row.get(key) is None else f"{row[key]:.{digits}f}" for _, key, digits in PHONE_LOAD[1:]] for name, row in rows.items()]
    widths = [max(len(line[i]) for line in lines) for i in range(len(PHONE_LOAD))]
    return ["  ".join(cell.ljust(w) if i == 0 else cell.rjust(w) for i, (cell, w) in enumerate(zip(line, widths))) for line in lines]


def load_verdict(rows):
    """The same with and without a phone. Gives (is it a problem, text)."""
    found = []
    for title, names, others in (("plain court", ["court, with the phone"], ["court, no phone", "court, no phone again"]),
                                 ("Both", ["Both, with the phone"], ["Both, iPad camera"]),
                                 ("replays", ["replays, three pictures"], ["replays, small box"])):
        with_phone, without = [rows[n] for n in names if n in rows], [rows[n] for n in others if n in rows]
        if not with_phone or not without:
            found.append((False, f"{title}: not measured with and without the phone"))
            continue
        a, b = sum(r["fps"] for r in without) / len(without), with_phone[0]["fps"]
        if min(a, b) < 1:
            found.append((True, f"{title}: there are no pictures to count ({a:.1f} and {b:.1f} per second)"))
            continue
        load_a, load_b = sum(r["load"] or 0 for r in without) / len(without), with_phone[0]["load"] or 0
        text = f"{title}: {a:.1f} pictures per second without the phone, {b:.1f} with it (load of this Mac {load_a:.0f} and {load_b:.0f})"
        slower = b < 0.8 * a
        slow_mac = slower and (load_b > 25 or load_b > 1.6 * load_a + 4)
        found.append((slower and not slow_mac, f"SLOW MACHINE, {text}" if slow_mac else text))
        a, b = max((r["memory"] or 0 for r in without), default=0), with_phone[0]["memory"] or 0
        if a and b:
            found.append((b > 1.3 * a and b - a > 150, f"{title}: the app has {a:.0f} MB without the phone, {b:.0f} MB with it"))
    return found


def p_load():
    """P12 What the phone costs: pictures per second and memory, the same with and without it"""
    ready(three=False, wants_phone=False)
    long.read = long_libproc()
    phone.stop()
    wait_stage("the phone is off for the first numbers", lambda s: s.get("phone") is False, 8)
    court_again(air.now(), limit=10)

    def replays(what):
        if time_out_plays(what) is not None:
            measure(what)
        since = air.now()
        app.tap("rstop")
        reel_must_stop("with STOP")
        court_again(since, limit=8)

    def both(what, test):
        since = view("both")
        wait_air(what, test, 6, since)
        measure(what)
        since = view("court")
        court_again(since)
        time.sleep(2)  # the iPad's camera goes off a moment later
    measure("court, no phone")
    both("Both, iPad camera", ipad_and_box)
    replays("replays, small box")
    quiet(microphone=False)
    phone_on()
    set_switch("threeBox", True)
    measure("court, with the phone")
    both("Both, with the phone", phone_and_box)
    since = view("phone")
    wait_air("the phone full screen", phone_full, 6, since)
    measure("phone full screen")
    since = view("court")
    court_again(since)
    replays("replays, three pictures")
    phone.stop()
    wait_stage("the phone is off again", lambda s: s.get("phone") is False, 8)
    measure("court, no phone again")
    text = load_table(phone_load)
    say("\n" + "\n".join(text))
    (OUT / "phone-load.txt").write_text("\n".join(text) + "\n")
    for bad, line in load_verdict(phone_load):
        problem(line) if bad else say(line if line.startswith("SLOW") else f"OK {line}")
    quiet()


def p_end():
    """P13 End while the phone shows, then live again on the court"""
    ready()
    link = phone_link()
    since = view("phone")
    wait_air("the phone full screen", phone_full, 6, since)
    quiet()
    hold_to_end()
    app.wait("the stream is ended", lambda s: not s["live"], 10)
    wait_stage("after End the app is on the court with the microphone off", lambda s: s.get("v") == "court" and not s.get("mic"), 8)
    app.picture("p13-ended")
    app.wait("the GoPro stays on after End", lambda s: s["cameraActive"] and s["cameraFramesArriving"], 5)
    time.sleep(2)
    air.update()
    old = air.path
    app.tap("golive")
    twitch.connected = time.time() + 0.3
    app.wait("live again", lambda s: s["live"] and s["connected"], 30)
    app.tap("scr:court")
    end = time.time() + 40
    while air.path == old and time.time() < end:
        time.sleep(0.5)
        air.update()
    now = stage()
    check("the new stream starts on the court", now.get("v") == "court" and not now.get("mic"), now)
    court_again(0, "p13-live-again", 40)
    pink = [round(s.time / 1000, 1) for s in air.shots(0, air.now(), 400) if s.share("m", WHOLE, 6) > 0.02]
    check("the new stream never shows the phone by itself", not pink, pink[:10])
    say(f"The phone's connection before and after End: {link}, {phone_link()}")
    phone_on()
    since = view("phone")
    wait_air("the phone in the new stream", phone_full, 6, since)
    since = view("court")
    court_again(since)
    quiet()


def g_phone():
    """10d A phone sends its pictures too, and the GoPro has the fault of Dec 31: the phone must not hide it"""
    app.wait("the GoPro's picture is there", lambda s: s["cameraActive"] and s["cameraFramesArriving"], 40)
    phone.url = re.sub(r"/live/.*", "/live/phone", camera.url)
    before = gopro()
    phone.start()
    wait_stage("the phone's pictures arrive", lambda s: s.get("phone") is True, 15)
    time.sleep(4)
    now = gopro()
    check("the GoPro goes on when the phone connects", now.get("configurations") == before.get("configurations") and now.get("text") == "Streaming", now)
    say("From now on the GoPro sends to an old address. The phone goes on")
    before, started = gopro("live " + OLD_PLACE), time.time()
    noticed = app.wait("the app notices that the GoPro's pictures stopped, although the phone's keep coming", lambda s: not s["cameraFramesArriving"], 15)
    if noticed:
        too_late("the app notices the GoPro's fault", time.time() - started, 8)
    check("the phone's pictures keep coming", stage().get("phone") is True and phone.process and phone.process.poll() is None, (stage(), phone_link()))
    app.wait_page("the page says that the GoPro is not there", lambda p: p["gopro"] != "on", 12)
    app.picture("06c-fault-with-a-phone")
    picture_back("picture after an old stream with a phone connected", 60, before)
    if gopro().get("stopsWhileLive", 0) <= before.get("stopsWhileLive", 0):
        problem("with a phone connected the old stream was not stopped first")
    say(f"The phone after the GoPro started again: {phone_link()}, {json.dumps(stage())}")
    wait_stage("the phone's pictures arrive after the GoPro started again", lambda s: s.get("phone") is True, 20)
    before = gopro()
    phone.stop()
    gopro_stays("The phone goes away", 8)
    now = gopro()
    check("the GoPro is not started again when the phone goes away", now.get("configurations") == before.get("configurations"), (before, now))


START_LIVE = [s_open, s_camera, s_sound, s_switches, s_live, s_court]
# Every part starts from its own clean iPad, so the parts can run at the same time on several Macs.
PARTS = {
    "": START_LIVE + [
        s_points, s_boom, s_ace, s_side_by_side, s_block, s_wow, s_again, s_reel, s_reel_stop, s_note, s_undo, s_camera_lost,
        s_boom_again, s_mute, s_set_end, s_set_2, s_set_3, s_share_live, s_schedule, s_link, s_added, s_bracket, s_camera_stop, s_end, s_practice,
        s_picture, s_reopen],
    "core": START_LIVE + [
        s_points, s_boom, s_ace, s_block, s_wow, s_again, s_reel, s_reel_stop, s_undo, s_camera_lost, s_boom_again, s_mute, s_end],
    "looks": START_LIVE + [s_ace, s_side_by_side, s_dot, s_note, s_set_end, s_set_2, s_set_3, s_end],
    "technical": START_LIVE + [s_technical, s_set_end, s_end],
    "extras": START_LIVE + [s_ace, s_bracket, s_camera_stop, s_end, s_practice, s_picture, s_reopen],
    "link": START_LIVE + [s_boom, s_two_sets, s_share_live, s_schedule, s_link, s_end],
    "gopro": [g_open, g_first, g_restart, g_old_by_itself, g_old_tap, g_leave, g_wifi, g_no_picture, g_ahead, g_decoder, g_phone, g_off, g_closed, g_480, s_end, g_old_way, g_old_clock],
    "both": [s_open, s_camera, t_youtube, t_both, t_drop, t_youtube_drop],
    "more": [s_open, s_camera, t_feed, t_check, t_copy, t_copy_killed],
    "added": START_LIVE + [s_added, s_link, s_end, s_reopen],
    "stage": [v_open, s_camera, s_live, v_court, v_ipad, v_both, v_back, v_sound_on, v_quick, v_boom, v_camera_fails, v_replay_box, v_time_out,
              v_gopro_lost, v_end, s_end],
    "phone": [p_open, s_camera, s_live, v_court, p_no_phone, p_connects, p_full, p_both, p_ipad_and_back, p_three, p_time_out, p_drop_in_replay, p_drop_in_both,
              p_gopro_lost, p_moves, p_load, p_end, s_end],
}
PHONE_STEPS = (p_connects, g_phone)  # a part with one of these needs the film of the pretend phone


# ---- the part long: about 24 minutes live in one go, everything mixed, faults on purpose, measured all the time
LONG_SEED = int(os.environ.get("IMPACT_LONG_SEED") or 2027)  # the same number = the same taps in the same order
LONG_MINUTES = 24
LONG_PORT = 1946  # the pretend Twitch waits here, the app sends to 1936, and the upload in between can be made weak
LONG_COLUMNS = ["seconds_live", "situation", "pictures_per_second", "longest_gap_s", "nothing_came_s", "behind_s", "picture_delay_s", "app_fps",
                "repeated_per_second", "left_out", "upload_kbps", "app_wants_kbps", "memory_mb", "rss_mb", "cpu_percent", "threads", "web_memory_mb",
                "live", "connected", "mac_load"]
LONG_SITUATIONS = ["plain court", "replay with live box", "time-out replays", "Both", "iPad camera", "screens", "weak upload", "Twitch away", "GoPro away"]


class LongLink:
    """The way from the app to the pretend Twitch. It can be slow (rate in Mbps) or away. When it is slow it takes little at a
    time, so that the app feels it as a weak upload in real life."""

    def __init__(self):
        self.rate, self.away, self.sockets, self.passed, self.connections = None, False, [], [], 0

    def start(self):
        threading.Thread(target=self._serve, daemon=True).start()

    def _serve(self):
        while True:
            if self.away:
                time.sleep(0.1)
                continue
            server = socket.socket()
            server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            server.setsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF, 64 * 1024)
            try:
                server.setsockopt(socket.IPPROTO_TCP, socket.TCP_MAXSEG, 1400)
            except OSError:
                pass
            server.settimeout(0.3)
            try:
                server.bind(("127.0.0.1", 1936))
                server.listen(8)
                while not self.away:
                    try:
                        app_side, _ = server.accept()
                    except socket.timeout:
                        continue
                    app_side.settimeout(None)
                    threading.Thread(target=self._connect, args=(app_side,), daemon=True).start()
            except OSError as error:
                say(f"The way to the pretend Twitch can't be opened: {error}")
                time.sleep(1)
            finally:
                server.close()

    def _connect(self, app_side):
        end = time.time() + 8
        while True:
            try:
                far_side = socket.create_connection(("127.0.0.1", LONG_PORT), timeout=5)
                break
            except OSError:
                if time.time() > end or self.away:
                    app_side.close()
                    return
                time.sleep(0.2)
        far_side.settimeout(None)
        for one in (app_side, far_side):
            one.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
        self.connections += 1
        self.sockets = [app_side, far_side]
        threading.Thread(target=self._pass, args=(far_side, app_side, False), daemon=True).start()
        self._pass(app_side, far_side, True)

    def _pass(self, source, target, is_upload):
        free = 0.0
        try:
            while True:
                rate = self.rate if is_upload else None
                data = source.recv(65536 if rate is None else 1400)
                if not data:
                    break
                if rate is not None:
                    free = max(free, time.time() - 0.1) + len(data) * 8 / (rate * 1_000_000)
                    time.sleep(max(0, min(free - time.time(), 2)))
                target.sendall(data)
                if is_upload:
                    self.passed.append((time.time(), len(data)))
                    if len(self.passed) > 60000:
                        del self.passed[:30000]
        except OSError:
            pass
        for one in (source, target):
            try:
                one.shutdown(socket.SHUT_RDWR)
            except OSError:
                pass
            one.close()

    def kbps(self, seconds=20):
        now = time.time()
        return sum(size for at, size in list(self.passed) if at > now - seconds) * 8 / 1000 / seconds

    def go_away(self):
        self.away = True
        for one in self.sockets:
            try:
                one.shutdown(socket.SHUT_RDWR)
            except OSError:
                pass

    def come_back(self):
        self.away = False


class LongAir(Air):
    """Reads along on its own, so that it does not disturb the checks. Only the times of the pictures, nothing is decoded."""

    def __init__(self):
        super().__init__()
        self.streams, self.seen, self.latest_at = [], 0, None  # a stream = {"base": wall clock of its time 0, "times": [ms]}

    def update(self):
        before = self.path
        super().update()
        if self.path is None:
            return
        if self.path != before:
            self.streams.append({"base": None, "times": []})
            self.seen = 0
        now, stream = time.time(), self.streams[-1]
        new = [t["time"] for t in self.tags[self.seen:] if t["kind"] == 9 and not t["head"]]
        self.seen = len(self.tags)
        if new:
            base = now - max(new) / 1000
            stream["base"] = base if stream["base"] is None else min(stream["base"], base)
            stream["times"] += new
            self.latest_at = now

    def _cut(self, tags, name):
        return super()._cut(tags, f"long-{name}")

    def behind(self):
        """How many seconds later than the fastest ones the newest picture came."""
        stream = self.streams[-1] if self.streams else None
        return time.time() - stream["base"] - max(stream["times"][-60:]) / 1000 if stream and stream["times"] else None

    def pictures(self):
        """The wall clock of every picture, stream by stream."""
        return [[stream["base"] + t / 1000 for t in sorted(stream["times"])] for stream in self.streams if stream["times"]]


def long_libproc():
    """The Mac's own numbers of a process, without stopping it for a moment as vmmap does."""
    try:
        import ctypes
        library = ctypes.CDLL("/usr/lib/libproc.dylib")

        def read(pid):
            usage = (ctypes.c_uint8 * 1024)()  # rusage_info_v0: 16 bytes id, then 64-bit numbers. The 8th is the physical footprint
            task = (ctypes.c_uint8 * 96)()  # proc_taskinfo: 6 64-bit numbers, then 32-bit ones. The 10th is the number of threads
            footprint = threads = None
            if library.proc_pid_rusage(int(pid), 0, ctypes.byref(usage)) == 0:
                footprint = int.from_bytes(bytes(usage)[16 + 7 * 8:16 + 8 * 8], "little") / 1e6
            if library.proc_pidinfo(int(pid), 4, ctypes.c_uint64(0), ctypes.byref(task), 96) == 96:
                threads = int.from_bytes(bytes(task)[48 + 9 * 4:48 + 10 * 4], "little")
            return footprint, threads
        return read
    except Exception as error:
        say(f"No libproc here, memory is read with ps: {error}")
        return lambda pid: (None, None)


def long_cpu_seconds(text):
    """The time column of ps, as 12:34.56 or 1-02:03:04."""
    days, _, rest = text.rpartition("-")
    total = 0.0
    for piece in rest.split(":"):
        total = total * 60 + float(piece)
    return total + (int(days) * 86400 if days else 0)


class LongMonitor:
    """Writes a line into long.csv every 5 s. The main thread says with now_is() what viewers should see."""

    def __init__(self):
        self.air, self.link, self.reading, self.asking = LongAir(), LongLink(), threading.Lock(), threading.RLock()
        self.labels, self.rows, self.zero, self.stop = [(0.0, "screens", False)], [], None, False
        self.excused = 0.0  # until then pictures may be missing, on purpose
        self.fault, self.counts, self.trouble, self.failed = False, {}, {}, set()

    # ---- what is going on
    def now_is(self, situation):
        if self.labels[-1][1:] != (situation, self.fault):
            self.labels.append((time.time(), situation, self.fault))

    def label(self, at):
        return next((one for one in reversed(self.labels) if one[0] <= at), self.labels[0])

    def count(self, what):
        self.counts[what] = self.counts.get(what, 0) + 1

    # ---- the measuring
    def start(self):
        self.zero = time.time()
        original = app.ask

        def ask(*arguments, **words):  # two threads ask the app now, one after the other
            with self.asking:
                return original(*arguments, **words)
        app.ask = ask
        self.read = long_libproc()
        threading.Thread(target=self._safely, args=(self._watch_pictures, 0.5), daemon=True).start()
        threading.Thread(target=self._safely, args=(self._write_row, 5), daemon=True).start()

    def _safely(self, function, every):
        next_time = time.time() + every
        while not self.stop:
            time.sleep(max(0, next_time - time.time()))
            next_time = max(next_time + every, time.time())
            try:
                function()
            except Exception as error:
                if str(error) not in self.failed:
                    self.failed.add(str(error))
                    say(f"The measuring stumbled: {error}\n{traceback.format_exc()}")

    def _watch_pictures(self):
        with self.reading:
            self.air.update()
        now, latest = time.time(), self.air.latest_at
        if latest is None:
            return
        gap, since = now - latest, self.trouble.get("gap")
        if gap > 5 and now > self.excused and not since:
            self.trouble["gap"] = latest
        elif since and gap <= 5:
            self.trouble["gap"] = None
            self.no_pictures(latest - since, since)

    def no_pictures(self, seconds, since):
        load = os.getloadavg()[0]
        text = f"viewers got no pictures for {seconds:.0f} s, {since - self.zero:.0f} s after the start ({self.label(since)[1]}, load of this Mac {load:.0f})"
        if load > 25 and seconds < 15:
            say(f"SLOW MACHINE, {text}")
        else:
            problem(text)

    def process(self, pid):
        """Memory (as the iPad counts it), rss, processor seconds so far, threads."""
        words = run("ps", "-o", "rss=", "-o", "time=", "-p", pid, timeout=10).split()
        rss, seconds = (float(words[0]) / 1000, long_cpu_seconds(words[1])) if len(words) >= 2 else (None, None)
        footprint, threads = self.read(pid)
        if threads is None:
            threads = max(0, len(run("ps", "-M", "-p", pid, timeout=10).splitlines()) - 1) or None
        return footprint or rss, rss, seconds, threads

    def web_memory(self):
        """The two web pages (buttons and scoreboard) run in programs of their own."""
        total = 0.0
        for line in run("ps", "-A", "-ww", "-o", "pid=", "-o", "rss=", "-o", "comm=", timeout=10).splitlines():
            words = line.split(None, 2)
            if len(words) == 3 and "com.apple.WebKit" in words[2] and ("RuntimeRoot" in words[2] or "CoreSimulator" in words[2]):
                total += self.read(words[0])[0] or float(words[1]) / 1000
        return total or None

    def _write_row(self):
        now, row, last = time.time(), dict.fromkeys(LONG_COLUMNS), self.rows[-1] if self.rows else {}
        since = last.get("at", now - 5)
        spent = max(now - since, 0.1)
        row.update({"at": now, "pid": app.pid, "seconds_live": round(now - self.zero, 1), "mac_load": round(os.getloadavg()[0], 1)})
        row.update(long_pictures(self.air.pictures()[-2:], since - 1, now - 1))
        row["nothing_came_s"] = round(now - self.air.latest_at, 1) if self.air.latest_at else None
        behind = self.air.behind()
        row["behind_s"] = round(max(behind, 0), 1) if behind is not None else None
        parts = [(min(b[0], now - 1) - max(a[0], since - 1), a[1], a[2]) for a, b in zip(self.labels, self.labels[1:] + [(now, "", False)])]
        _, row["situation"], row["fault"] = max(parts)
        if app.pid and app.is_alive():
            memory, rss, seconds, threads = self.process(app.pid)
            row.update({"memory_mb": memory and round(memory), "rss_mb": rss and round(rss), "threads": threads, "cpu_seconds": seconds})
            if seconds is not None and last.get("cpu_seconds") is not None and last.get("pid") == app.pid:
                row["cpu_percent"] = round(100 * (seconds - last["cpu_seconds"]) / spent)
            web = self.web_memory()
            row["web_memory_mb"] = web and round(web)
            self._ask_the_app(now, row, last, spent)
        if len(self.rows) % 6 == 5 and row["situation"] == "plain court" and self.label(now - 2)[1:] == ("plain court", False):
            row["picture_delay_s"] = self.delay()
        self.rows.append(row)
        self.write_all([row])

    def write_all(self, new=None):
        """All lines, or only new ones at the end."""
        with open(OUT / "long.csv", "a" if new else "w") as file:
            if new is None or len(self.rows) == 1:
                file.write(",".join(LONG_COLUMNS) + "\n")
            for row in new or self.rows:
                file.write(",".join("" if row[c] is None else str(row[c]) for c in LONG_COLUMNS) + "\n")

    def _ask_the_app(self, now, row, last, spent):
        ok, status = app.ask("status")
        if not ok or not isinstance(status, dict) or not status:
            self.trouble["silent"] = self.trouble.get("silent", 0) + 1
            if self.trouble["silent"] == 5:
                (say if os.getloadavg()[0] > 25 else problem)(f"the app has not answered for 25 s, {now - self.zero:.0f} s after the start")
            return
        self.trouble["silent"] = 0
        row.update({"app_fps": status.get("fps"), "live": int(bool(status.get("live"))), "connected": int(bool(status.get("connected"))),
                    "app_wants_kbps": round((status.get("videoBitrate") or 0) / 1000), "upload_kbps": round(self.link.kbps(5)),
                    "repeated": status.get("repeatedPictures"), "dropped": status.get("droppedVideo")})
        for name, source, turn in (("repeated_per_second", "repeated", lambda v: round(v / spent, 1)), ("left_out", "dropped", int)):
            if row[source] is not None and last.get(source) is not None and row[source] >= last[source]:
                row[name] = turn(row[source] - last[source])
        bad = not row["live"] or (not row["connected"] and time.time() > self.excused)
        self.trouble["off"] = self.trouble.get("off", 0) + 1 if bad else 0
        if self.trouble["off"] == 2:
            problem(f"the stream is not live, {now - self.zero:.0f} s after the start: live {status.get('live')}, connected {status.get('connected')}, {status.get('net')}")

    def delay(self):
        """From the pretend GoPro to the viewer, from the bar code. One picture, so it costs little."""
        with self.reading:
            shot, now = self.air.newest(), time.time()
            came = self.air.streams[-1]["base"] + shot.time / 1000 if shot else now
        code = shot and shot.code()
        return None if code is None or camera.zero is None else round((came - camera.zero - code + 240) % 480 - 240, 1)


long = LongMonitor()


def long_pictures(streams, start, end):
    """Pictures per second and the longest time between two of them, between two moments on the wall clock."""
    inside, before = [], []
    for times in streams:
        first = bisect.bisect_left(times, start)
        inside += times[first:bisect.bisect_left(times, end)]
        before += times[max(first - 1, 0):first]
    inside.sort()
    points = [max(before + [start - 5])] + inside + [end]
    return {"pictures_per_second": round(len(inside) / max(end - start, 0.1), 1), "longest_gap_s": round(max(b - a for a, b in zip(points, points[1:])), 2)}


def long_table(rows, streams, labels, zero, end):
    """By situation and by time. Every picture counts for what was on at its moment. Gives the lines and the numbers."""
    marks = labels + [(end, "", False)]
    pieces = [(max(a[0], zero), min(b[0], end), a[1], a[2]) for a, b in zip(marks, marks[1:]) if b[0] > zero and a[0] < end]
    pictures = sorted(at for times in streams for at in times)

    def numbers(wanted, rows_wanted, trim=1.0):
        seconds, count, longest = 0.0, 0, 0.0
        for start, stop, what, fault in pieces:
            for a, b in wanted(start, stop, what, fault):
                a += trim  # the change itself belongs to neither
                if b - a < 1:
                    continue
                inside = pictures[bisect.bisect_left(pictures, a):bisect.bisect_left(pictures, b)]
                seconds, count = seconds + b - a, count + len(inside)
                longest = max([longest] + [y - x for x, y in zip([a] + inside, inside + [b])])
        mine = [r for r in rows if rows_wanted(r)]

        def usual(key):
            return middle([r[key] for r in mine if r.get(key) is not None])

        def average(key):
            values = [r[key] for r in mine if r.get(key) is not None]
            return sum(values) / len(values) if values else None
        return {"seconds": seconds, "fps": count / seconds if seconds else None, "gap": longest if seconds else None, "delay": usual("picture_delay_s"),
                "behind": max([r["behind_s"] for r in mine if r.get("behind_s") is not None], default=None), "late": usual("behind_s"), "repeated": average("repeated_per_second"),
                "memory": usual("memory_mb"), "web": usual("web_memory_mb"), "cpu": average("cpu_percent"), "threads": usual("threads"), "load": average("mac_load")}

    result = {}
    for name in LONG_SITUATIONS:
        on_purpose = name in LONG_SITUATIONS[-3:]  # the time after a fault is no plain court yet
        result[name] = numbers(lambda a, b, what, fault: [(a, b)] if what == name and fault == on_purpose else [],
                               lambda r: r["situation"] == name and bool(r.get("fault")) == on_purpose)

    def between(first, last, only=None):
        def times(a, b, what, fault):
            return [] if fault or (only and what != only) else [(max(a, first), min(b, last))]
        calm = lambda r: first <= r["at"] <= last and not any(f and a - 1 <= r["at"] <= b + 5 for a, b, _, f in pieces)
        return numbers(times, lambda r: calm(r) and (not only or r["situation"] == only))
    result["first 5 minutes"] = between(zero, zero + 300)
    result["minutes 5 to 10"] = between(zero + 300, zero + 600)
    result["last 5 minutes"] = between(end - 300, end)
    result["first 5, plain court"] = between(zero, zero + 300, "plain court")
    result["last 5, plain court"] = between(end - 300, end, "plain court")
    for name, first, last in (("minutes 5 to 10", zero + 300, zero + 600), ("last 5 minutes", end - 300, end)):
        for key, source in (("memory", "memory_mb"), ("web", "web_memory_mb")):  # memory counts in every situation, also after a fault
            result[name][key] = middle([r[source] for r in rows if first <= r["at"] <= last and r.get(source) is not None])
    titles = [("", None, 0), ("seconds", "seconds", 0), ("pics/s", "fps", 1), ("longest gap s", "gap", 2), ("delay s", "delay", 1), ("behind most s", "behind", 1),
              ("repeated/s", "repeated", 1), ("memory MB", "memory", 0), ("web MB", "web", 0), ("cpu %", "cpu", 0), ("threads", "threads", 0), ("Mac load", "load", 0)]
    lines = [[t[0] for t in titles]] + [[name] + ["-" if row[key] is None else f"{row[key]:.{digits}f}" for _, key, digits in titles[1:]]
                                        for name, row in result.items()]
    widths = [max(len(line[i]) for line in lines) for i in range(len(titles))]
    text = ["  ".join(cell.ljust(w) if i == 0 else cell.rjust(w) for i, (cell, w) in enumerate(zip(line, widths))) for line in lines]
    return text, result


def long_verdict(result, minutes):
    """Did it get worse with time? Gives (is it a problem, text)."""
    found, early, first, last = [], result["minutes 5 to 10"], result["first 5 minutes"], result["last 5 minutes"]
    if minutes < 15:
        return [(False, f"Only {minutes:.0f} minutes were live, too short to compare the start with the end")]
    for key, name in (("memory", "the app"), ("web", "the app's web pages")):
        a, b = early[key], last[key]
        if a and b:
            found.append((b > 1.25 * a and b - a > 150, f"memory of {name}: {a:.0f} MB in minutes 5 to 10, {b:.0f} MB in the last 5 minutes"))
    pairs = [(first["fps"], last["fps"], "everything"), (result["first 5, plain court"]["fps"], result["last 5, plain court"]["fps"], "plain court")]
    pairs = [p for p in pairs if p[0] and p[1]]
    worse = bool(pairs) and all(b < 0.88 * a for a, b, _ in pairs)
    text = "pictures per second in the first and in the last 5 minutes: " + ", ".join(f"{name} {a:.1f} then {b:.1f}" for a, b, name in pairs)
    load_a, load_b = first["load"] or 0, last["load"] or 0
    if worse and (load_b > 25 or load_b > 1.6 * load_a + 4):
        worse, text = False, f"SLOW MACHINE, {text} (load of this Mac {load_a:.0f} then {load_b:.0f})"
    found.append((worse, text))
    if last["late"] is not None:
        found.append((last["late"] > 3 and load_b <= 25, f"in the last 5 minutes the picture usually comes {last['late']:.1f} s later than the fastest"))
    if first["delay"] is not None and last["delay"] is not None:
        found.append((last["delay"] - first["delay"] > 2 and load_b <= 25, f"from the GoPro to the viewer it takes {first['delay']:.1f} s at first and {last['delay']:.1f} s in the last 5 minutes"))
    return found


class LongFault:
    """with LongFault("GoPro away"): what happens in it is on purpose. pictures = pictures may be missing in it, and some time after."""

    def __init__(self, name, pictures=False, after=30):
        self.name, self.pictures, self.after = name, pictures, after

    def __enter__(self):
        say(f"--- fault on purpose: {self.name}   [{time.time() - long.zero:.0f} s live]", "step")
        long.count(f"fault: {self.name}")
        long.fault = True
        if self.pictures:
            long.excused = time.time() + 600
        long.now_is(self.name)

    def __exit__(self, *_):
        long.excused = time.time() + self.after if self.pictures else long.excused
        long.fault = False
        long.now_is("plain court")
        say(f"--- the fault is over: {self.name}", "step")


def l_state():
    return app.js("({to:TO,tq:TQ,over:O.over,mo:O.matchOver,cur:O.S.cur,pts:O.S.pts[O.S.cur],reel:N.reel.s,set:N.reel.set,all:N.reel.all,rep:N.replay.s,v:N.stage.v,scr:O.screen,"
                  "intro:!!O.intro,sheet})") or {}


def l_court(since, limit=6):
    """Viewers have the GoPro alone and the scoreboard, and the microphone is off."""
    long.now_is("plain court")
    shot, _ = court_again(since, limit=limit)
    return shot


def l_recorder():
    """A replay needs some seconds of the GoPro."""
    app.wait("the recorder has enough", lambda s: s["recordingSegments"] >= 4 and s["recordingAge"] != "none" and float(s["recordingAge"]) < 5, 60)


def l_stop_replays():
    since = air.now()
    app.tap("rstop")
    reel_must_stop("with STOP")
    return since


def l_settle(dice):
    """Before every action: the app is open and live, on the court, without a page over it and without old replays."""
    if not app.is_alive():
        app.check_alive()
        if app.pid is None or not app.is_alive():
            raise RuntimeError("the app does not stay open")
        app.wait("camera pictures arrive", lambda s: s["cameraActive"] and s["cameraFramesArriving"], 45)
        stage("high on")
        l_go_live()
    now = l_state()
    if now.get("sheet"):
        app.tap("close")
    if now.get("v") != "court":
        view("court")
    if now.get("over"):
        return l_a_set(dice)
    if now.get("to") or now.get("reel") == "play":
        l_court(l_stop_replays(), 8)
    if now.get("scr") != "court":
        l_back_to_court()


def l_back_to_court():
    since = air.now()
    app.tap("scr:court")
    time.sleep(1)
    app.wait_page("the court without an intro", lambda p: p["screen"] == "court" and not p["intro"], 30)
    l_court(max(since, air.now() - 2000), 20)


def l_point(dice, k=0):
    """One point. The 21st brings the technical time-out by itself, a set or a match can end with it."""
    team = dice.randrange(2)
    app.tap(f"pt:{team}:{k}" if k else f"pt:{team}")
    long.count(["point", "ACE", "BLOCK", "BOOM", "WOW"][k])
    return team


def l_technical_due(now):
    return not now.get("over") and now.get("cur", 2) < 2 and sum(now.get("pts") or [0]) == 21 and app.js("D.tech!==false")


def l_quiet():
    """The next point brings no technical time-out and does not end the set."""
    points = l_state().get("pts") or [0]
    return sum(points) != 20 and max(points) < 13


def l_after_point():
    now = l_state()
    if now.get("over"):
        return False
    if l_technical_due(now):
        end = time.time() + 45
        while time.time() < end and not app.js("TO"):
            time.sleep(0.5)
        if app.js("TO"):
            say("The technical time-out came by itself")
            long.count("technical time-out")
            long.now_is("time-out replays")
            time.sleep(10)
            l_court(l_stop_replays(), 8)
        else:
            say("No technical time-out at 21 points this time")
    return True


def l_a_points(dice):
    """Plain points"""
    for _ in range(dice.randint(2, 4)):
        l_point(dice)
        time.sleep(dice.uniform(1.5, 4))
        if not l_after_point():
            return
    app.wait_page("viewers have the right score", lambda p: p["wait"] == [] and p["shown"]["pts"] == p["score"][p["shown"]["cur"]], 20)


def l_replay_on(what, seconds=18):
    """Waits until the replay is on stream. Says False when there is none."""
    if not app.wait(f"{what}: the replay is on stream", lambda s: "playing" in s["replay"] or "missed" in s["replay"], seconds):
        return False
    if "missed" in app.latest["replay"]:
        problem(f"{what}: the replay was missed")
        return False
    long.now_is("replay with live box")
    return True


def l_replay_over(what):
    """Looks once at the replay with the live box, then waits for its end."""
    time.sleep(2.5)
    now = air.now()
    looks = [b for b in boxes(now - 900, now, 300) if not b["unsure"]] if air.live is not None else []
    if looks:
        good = any(b["box"] for b in looks)
        say(f"{what}: the replay is {looks[-1]['around']:.0f} s old, the match in the box: {good}, {looks[-1]['inside']}")
        long.count("replay seen with the box" if good else "replay seen without the box")
    else:
        long.count("replay not readable in the one look")
    app.wait(f"{what}: the replay is over", lambda s: s["replay"] == "idle", 26)
    now = l_state()
    if l_technical_due(now) or now.get("over"):  # other replays follow by themselves
        long.now_is("screens")
    else:
        l_court(air.now())


def l_a_mark(dice):
    """ACE, BLOCK, BOOM or WOW with its replay and the live box"""
    l_recorder()
    k = dice.choice([1, 2, 3, 3, 4])
    name, team = ["", "ACE", "BLOCK", "BOOM", "WOW"][k], l_point(dice, k)
    who = dice.randrange(-1, 2)
    if k < 4 and app.has(f"who:{team}:{who}"):
        app.tap(f"who:{team}:{who}")
    if l_state().get("over"):
        return
    if l_replay_on(name):
        l_replay_over(name)
    l_after_point()


def l_a_now(dice):
    """Replay now, without a point"""
    l_recorder()
    if app.has("rnow") and app.tap("rnow") and l_replay_on("Replay now"):
        l_replay_over("Replay now")


def l_time_out(dice):
    if app.status().get("reelSet", 0) < 1:
        say("No replay in this set yet, so one comes first")
        l_a_mark(dice)
        if l_state().get("over"):
            return False
    if not app.tap("brk"):
        return False
    long.count("time-out")
    time.sleep(0.5)
    who = f"tm:{dice.randrange(-1, 2)}"
    if app.has(who):
        app.tap(who)
    if app.wait("time-out: the replays are on stream", lambda s: s["reelOnStream"], 18):
        long.now_is("time-out replays")
    return True


def l_a_time_out(dice):
    """A time-out with replays until STOP"""
    if l_time_out(dice):
        time.sleep(dice.uniform(15, 25))
        if app.status().get("reel") == "idle":
            problem("the time-out replays stopped by themselves")
        l_court(l_stop_replays(), 8)


LONG_VIEWS = {"ipad": ("iPad camera", ipad_full), "both": ("Both", ipad_and_box)}


def l_show(name, dice, point=False):
    since = view(name)
    long.now_is(LONG_VIEWS[name][0])
    long.count(LONG_VIEWS[name][0])
    wait_air(f"{LONG_VIEWS[name][0]}", LONG_VIEWS[name][1], 6, since)
    if point:
        l_point(dice)
    time.sleep(dice.uniform(6, 11))
    return since


def l_from_camera():
    since = view("court")
    l_court(since)
    wait_sound("the iPad's microphone is off on the GoPro", MIC, False, 6, since)


def l_a_cameras(dice):
    """The camera buttons: iPad camera and Both in turn, sometimes over the GoPro, then back"""
    names = dice.choice([["ipad"], ["both"], ["ipad", "both"], ["both", "ipad"], ["both", "ipad", "both"]])
    point = dice.random() < 0.5 and l_quiet()
    for number, name in enumerate(names):
        since = l_show(name, dice, point and number == 0)
        if number == 0:
            wait_sound("viewers hear the iPad's microphone", MIC, True, 6, since)
    l_from_camera()


def l_a_quick(dice):
    """The camera buttons twice, quickly"""
    names = dice.choice([["ipad", "court", "ipad", "court"], ["both", "court", "both", "court"], ["ipad", "both", "ipad", "court"], ["both", "ipad", "court"]])
    since = air.now()
    long.now_is("screens")  # changes too fast to count for one of them
    for name in names:
        view(name, note=False)
        time.sleep(dice.uniform(0.1, 0.5))
    long.count("quick camera taps")
    wait_stage("after the quick taps the app is on the GoPro, the microphone off", lambda s: s.get("v") == "court" and s.get("shown") == "court" and not s.get("mic"))
    l_court(since, 10)
    time.sleep(3)
    now = air.now()
    wrong = [round(s.time / 1000, 1) for s in air.shots(now - 2000, now, 400) if s.share("g", WHOLE, 6) > 0.1]
    if wrong:
        problem(f"after the quick taps the picture is on the wrong camera again at {wrong}")
    wait_sound("the iPad's microphone is off after the quick taps", MIC, False, 6, now - 1500)


def l_a_screens(dice):
    """The screens Soon, Next and Thanks, then Court"""
    names = ["soon", "next", "thanks"]
    dice.shuffle(names)
    long.now_is("screens")
    for name in names[:dice.randint(2, 3)]:
        app.tap(f"scr:{name}")
        long.count("screen")
        app.wait_page(f"the screen {name}", lambda p: p["screen"] == name, 10)
        time.sleep(dice.uniform(2, 4))
    l_back_to_court()


def l_a_message(dice):
    """A message to viewers, shown and hidden"""
    words = dice.choice(["Back in 5 minutes", "المباراة القادمة بعد قليل", "Next match soon"])
    app.tap("open:note")
    time.sleep(0.5)
    app.ask("control", """(()=>{const b=document.querySelector('[data-txt="msg"]');b.value=%s;
        b.dispatchEvent(new Event('input',{bubbles:true}));return 'ok'})()""" % json.dumps(words))
    app.tap("note")
    long.count("message")
    app.wait_page("the message is on", lambda p: p["note"] == words, 8)
    time.sleep(dice.uniform(3, 6))
    if not app.has("hide"):
        app.tap("open:note")
        time.sleep(0.5)
    app.tap("hide")
    app.ask("control", "act.close&&act.close();draw();'ok'")
    app.wait_page("the message is off", lambda p: p["note"] == "", 8)


def l_a_undo(dice):
    """A point by mistake, and Undo"""
    before = app.page().get("score")
    l_point(dice)
    time.sleep(dice.uniform(0.6, 2.5))
    app.tap("undo")
    long.count("undo")
    app.wait_page("the point is gone", lambda p: p["score"] == before, 8)
    time.sleep(1)


def l_a_zoom(dice):
    """Zoom in, some seconds, zoom out"""
    steps = dice.randint(1, 4)
    for _ in range(steps):
        app.tap("zoom:2")
        time.sleep(0.6)
    long.count("zoom")
    time.sleep(dice.uniform(3, 6))
    for _ in range(steps):
        app.tap("zoom:-2")
        time.sleep(0.6)
    shown = app.ask("control", "document.querySelector('.zm b').innerText.trim()")[1]
    if "1.00" not in str(shown):
        problem(f"the zoom does not go back: {shown}")


def l_a_set(dice):
    """The set ends, its replays start by themselves, STOP, then the next set or a new match"""
    if not l_state().get("over"):
        finish_set(dice.randrange(2))
    long.count("end of a set")
    app.wait_page("viewers see the end of the set", lambda p: p["wait"] == [], 20)
    now = l_state()
    if now.get("all" if now.get("mo") else "set"):
        app.wait("the replays start by themselves", lambda s: s["reelOnStream"], 50)
        long.now_is("time-out replays")
        time.sleep(dice.uniform(8, 14))
        l_stop_replays()
    else:
        time.sleep(8)
    long.now_is("screens")
    if now.get("mo"):
        return l_new_match(dice)
    app.tap("next")
    app.wait_page("viewers see the next set", lambda p: p["shown"]["cur"] == now["cur"] + 1, 14)
    time.sleep(5)
    l_court(air.now(), 10)


def l_new_match(dice):
    long.count("end of a match")
    app.tap("open:matches")
    time.sleep(0.7)
    current = app.page().get("match")
    read = "[...document.querySelectorAll('[data-a^=\"match:\"]')].map(b=>+b.dataset.a.slice(6))"
    numbers = [n for n in app.js(read) or [] if n != current]
    if not numbers:
        days = app.js("[...document.querySelectorAll('[data-a^=\"day:\"]')].map(b=>b.dataset.a)") or []
        for day in days:
            app.tap(day)
            time.sleep(0.4)
            numbers = [n for n in app.js(read) or [] if n != current]
            if numbers:
                break
    if not numbers:
        problem("there is no other match in the list")
        app.tap("close")
        return
    number = dice.choice(numbers)
    app.tap(f"match:{number}")
    time.sleep(0.4)
    if app.has(f"match:{number}"):
        app.tap(f"match:{number}")
    app.wait_page("the new match is on, 0-0", lambda p: p["match"] == number and p["score"][0] == [0, 0], 10)
    for name in ("next", "soon"):
        app.tap(f"scr:{name}")
        time.sleep(4)
    l_back_to_court()


# ---- the faults
def l_gopro_returns(since_lost, seconds):
    """The GoPro was off for some seconds. Waits until the app has its picture again."""
    time.sleep(max(0, since_lost + seconds - time.time()))
    camera.start()
    app.wait_page("the app has the GoPro again", lambda p: p["gopro"] == "on", 45)


def l_gopro_off():
    camera.stop()
    return time.time()


def l_court_after_fault():
    app.wait_page("viewers see the court again", lambda p: p["screen"] == "court" and p["gopro"] == "on", 45)
    l_court(air.now(), 15)
    l_recorder()


def l_f_replay(dice):
    """F1 The GoPro drops during a replay with the live box"""
    if not l_quiet():
        l_a_set(dice)
    l_recorder()
    l_point(dice, 4)
    if not l_replay_on("WOW before the drop"):
        return
    time.sleep(2.5)
    with LongFault("GoPro away"):
        l_gopro_returns(l_gopro_off(), 9)
        app.wait("the replay is over", lambda s: s["replay"] == "idle", 30)
        l_court_after_fault()


def l_f_both(dice):
    """F3 The GoPro drops during Both"""
    l_show("both", dice)
    with LongFault("GoPro away"):
        since, lost = air.now(), l_gopro_off()
        inside = (SMALL[0] + 0.03, SMALL[1] + 0.03, SMALL[2] - 0.06, SMALL[3] - 0.06)
        wait_air("the box goes away when the GoPro is lost", lambda s: s.share("g", inside) > 0.7 and s.share("g", (0, 0.25, 0.64, 0.6), 4) > 0.85, 10, since)
        l_gopro_returns(lost, 10)
        since = air.now()
        if stage().get("v") == "both":
            wait_air("the GoPro is in the box again", ipad_and_box, 15, since)
        since = view("court")
        l_court_after_fault()
        wait_sound("the iPad's microphone is off on the GoPro", MIC, False, 6, since)


def l_f_ipad(dice):
    """F5 The GoPro drops during an interview on the iPad camera"""
    l_show("ipad", dice)
    with LongFault("GoPro away"):
        since = air.now()
        l_gopro_returns(l_gopro_off(), 10)
        time.sleep(2)
        covered = [round(s.time / 1000, 1) for s in air.shots(since, air.now(), 500) if not ipad_full(s)]
        if covered:
            problem(f"something else than the interview is on while the GoPro is lost, at {covered[:10]}")
        check("still on the iPad camera with its microphone", stage().get("v") == "ipad" and stage().get("mic") is True, stage())
        since = view("court")
        l_court_after_fault()
        wait_sound("the iPad's microphone is off on the GoPro", MIC, False, 6, since)


def l_f_time_out(dice):
    """F6 The GoPro drops during a time-out"""
    if not l_time_out(dice):
        return
    time.sleep(5)
    with LongFault("GoPro away"):
        l_gopro_returns(l_gopro_off(), 9)
        time.sleep(3)
        now = l_state()
        if now.get("to") or now.get("reel") == "play":
            l_stop_replays()
        l_court_after_fault()


def l_f_weak(dice):
    """F2 The upload gets weak for 40 s"""
    usual = long.link.kbps(20) / 1000
    # The test film is so simple that it may need less than 0.5 Mbps. Then that would not be weak.
    rate = max(0.15, min(0.5, 0.5 * usual))
    with LongFault("weak upload", pictures=True, after=20):
        say(f"The app sends {usual:.2f} Mbps, from now on only {rate:.2f} Mbps get through")
        long.link.rate, end = rate, time.time() + 40
        while time.time() < end:
            if l_quiet():
                l_point(dice)
            time.sleep(min(6, max(0.1, end - time.time())))
        behind = long.air.behind() or 0
        long.link.rate = None
        say(f"The upload is good again. Viewers were {behind:.1f} s behind at the end of it")
        started = time.time()
        while time.time() - started < 60 and (long.air.behind() or 0) > 3:
            time.sleep(0.5)
        took = time.time() - started
        if (long.air.behind() or 0) > 3:
            problem(f"60 s after the weak upload viewers are still {long.air.behind():.1f} s behind")
        else:
            say(f"OK viewers are not behind any more, after {took:.1f} s")
        status = app.status()
        check("live and connected after the weak upload", status.get("live") and status.get("connected"), {k: status.get(k) for k in ("live", "connected", "net")})
        l_court(air.now(), 10)
    say(f"Connections to the pretend Twitch so far: {long.link.connections}")


def l_f_twitch(dice):
    """F4 Twitch goes away for 15 s"""
    with LongFault("Twitch away", pictures=True, after=10):
        before = long.link.connections
        long.link.go_away()
        time.sleep(4)
        say(f"The app says {app.status().get('net')}, connected {app.latest.get('connected')}")
        time.sleep(11)
        long.link.come_back()
        started, old = time.time(), air.path
        twitch.connected = None
        if app.wait("the app connects to Twitch again by itself", lambda s: s["live"] and s["connected"] and long.link.connections > before, 60):
            too_late("Twitch again", time.time() - started, 25)
        while air.path == old and time.time() < started + 90:
            air.update()
            time.sleep(0.5)
        if air.path == old:
            problem("the pretend Twitch gets no new stream after it was away")
        else:
            say(f"OK viewers have pictures again {time.time() - started:.1f} s after Twitch came back")
        l_court(0 if air.path != old else air.now(), 40)


# ---- the part itself
def l_open():
    """3 Open the app"""
    s_open()
    if HEIGHT == "app":  # the small picture, as in the part stage: the Mac makes in software what the iPad has parts for
        app.ask("picture 480")
        app.wait("the picture is 480", lambda s: s["resolution"] == "854x480", 8)
    stage("switch liveBox on")
    stage("high on")


def l_connect():
    app.tap("golive")
    twitch.connected = time.time() + 0.3
    app.wait("connected to the pretend Twitch", lambda s: s["live"] and s["connected"], 40)


def l_go_live():
    l_connect()
    l_back_to_court()


def l_live():
    """6 Go live, court. From here on everything is measured"""
    l_connect()
    long.start()
    l_back_to_court()
    app.wait("the app is muted", lambda s: s["muted"], 4)


LONG_DECK = [l_a_points, l_a_points, l_a_points, l_a_mark, l_a_mark, l_a_mark, l_a_cameras, l_a_cameras, l_a_quick, l_a_time_out, l_a_screens, l_a_message,
             l_a_undo, l_a_zoom, l_a_now]
LONG_FIXED = [(3.0, l_a_set), (5.5, l_f_replay), (7.5, l_f_weak), (9.5, l_f_both), (11.0, l_a_set), (12.5, l_f_twitch), (14.5, l_f_ipad), (15.5, l_a_set),
              (16.5, l_f_time_out), (21.5, l_a_set)]  # minutes live. No fault in the first and in the last 5 minutes


def long_order(rounds=600):
    """The actions in their order, always the same for the same seed. Each has its own dice."""
    dice, order = random.Random(LONG_SEED), []
    while len(order) < rounds:
        deck = LONG_DECK[:]
        dice.shuffle(deck)
        order += deck
    return order[:rounds]


def l_play():
    """8 The long match: everything mixed, with faults on purpose"""
    end = min(long.zero + LONG_MINUTES * 60, DEADLINE - 110)
    say(f"Seed {LONG_SEED}, live until {(end - long.zero) / 60:.1f} minutes")
    if end - long.zero < 20 * 60:
        say("The start took long, so this part is shorter than planned")
    order, fixed, number = long_order(), LONG_FIXED[:], 0
    while time.time() < end:
        live = (time.time() - long.zero) / 60
        if fixed and live >= fixed[0][0]:
            name, dice = fixed.pop(0)[1], random.Random(LONG_SEED * 1000 + 900 + len(fixed))
        else:
            name, dice = order[number], random.Random(LONG_SEED * 1000 + number)
            number += 1
        if end - time.time() < 25:
            time.sleep(max(0, end - time.time()))
            break
        try:
            l_settle(dice)
            say(f"--- {live:.1f} min, action {number}: {name.__doc__}", "step")
            name(dice)
        except Exception as error:
            problem(f"{name.__doc__}: {error}")
            say(traceback.format_exc())
            if not app.is_alive() and app.crashes >= 3:
                raise RuntimeError("the app closed too often, the long match stops here")
            long.link.rate, long.fault = None, False
            long.link.come_back()
            if camera.process is None:
                camera.start()
        long.now_is("plain court")
        time.sleep(dice.uniform(1, 3))


def l_table():
    """9 What was measured"""
    end, long.stop = time.time(), True
    time.sleep(1)
    if long.trouble.get("gap"):
        long.no_pictures(end - long.trouble["gap"], long.trouble["gap"])
    minutes = (end - long.zero) / 60
    pictures = long.air.pictures()
    for row in long.rows:  # again, now that also the late pictures are there
        row.update(long_pictures(pictures, row["at"] - 6, row["at"] - 1))
    long.write_all()
    text, result = long_table(long.rows, pictures, long.labels, long.zero, end - 2)
    say(f"Done in {minutes:.1f} minutes live (seed {LONG_SEED}): {json.dumps(long.counts, ensure_ascii=False)}")
    say("\n" + "\n".join(text))
    say("Faults on purpose do not count in the lines by time. longest gap = between two pictures in the stream, behind = the picture came so much later than "
        "the fastest, repeated = the app sent the same GoPro picture again, web = the programs that draw the buttons and the scoreboard")
    for bad, line in long_verdict(result, minutes):
        problem(line) if bad else say(line if line.startswith(("Only", "SLOW")) else f"OK {line}")
    boxed, plain = (long.counts.get(f"replay seen {how} the box", 0) for how in ("with", "without"))
    if plain > 1 and plain > boxed:
        problem(f"the match is not in the small box of the replays: {plain} replays without, {boxed} with it")
    (OUT / "long.txt").write_text("\n".join(text) + "\n")


PARTS["long"] = [l_open, s_camera, s_sound, l_live, l_play, l_table, s_end]
if PART == "phone":  # many steps, and every one waits for what viewers see
    DEADLINE = START + 41 * 60
if PART == "long":
    twitch.url = f"rtmp://127.0.0.1:{LONG_PORT}/app/testkey"
    long.link.start()
    DEADLINE = START + 41 * 60


def main():
    threading.Thread(target=watch_machine, daemon=True).start()
    if PART not in PARTS:
        problem(f"there is no part called {PART}")
        return
    say(f"Machine {MACHINE}, stream height {HEIGHT}, part {PART or 'full'}")
    steps = PARTS[PART]
    if any(one in steps for one in PHONE_STEPS):  # it takes a while, and the simulator needs one for itself now anyway
        threading.Thread(target=phone.make_film, daemon=True).start()
    step(s_boot)
    step(s_install)
    if app.documents is None:
        return
    twitch.start()
    for number, one in enumerate(steps):
        step(one)
        if number == 0:
            desktop("at-start")
            if not app.is_alive():
                say("The app does not stay open, the rest makes no sense", "problem")
                break
    desktop("at-end")
    (OUT / "reached.txt").write_text(f"all {len(steps) + 2} steps were tried\n")


try:
    main()
except Exception as error:
    failures.append(f"the test script stopped: {error}")
    say(traceback.format_exc(), "problem")
finally:
    for thread in app.cameras:
        thread.join(30)
    camera.stop()
    phone.stop(quiet=True)
    phone.let_go()
    twitch.stop()
    youtube.stop()
    app.keep_logs()
    if app.device:
        with open(LOGS / "system-log.txt", "w") as file:
            try:
                subprocess.run(["xcrun", "simctl", "spawn", app.device, "log", "show", "--last", "30m", "--style", "compact",
                                "--predicate", 'process == "Moblin" AND (messageType == error OR messageType == fault)'],
                               stdout=file, stderr=subprocess.STDOUT, timeout=100)
            except Exception as error:
                file.write(f"\n{error}\n")
    unique = list(dict.fromkeys(failures))
    (OUT / "problems.txt").write_text("\n".join(unique) + "\n" if unique else "none\n")
    say(f"Finished with {len(unique)} problems")
    os._exit(1 if unique else 0)
