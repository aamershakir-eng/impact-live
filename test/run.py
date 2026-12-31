"""Runs Impact Live in an iPad simulator with a pretend GoPro and a pretend Twitch, taps through a match and
keeps pictures, times and logs. Only the Python that is on every Mac is needed.

Usage: run.py <Moblin.app> <results folder> <ffmpeg> <arm64|x86_64>
"""
import json
import os
import plistlib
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
import urllib.request
from pathlib import Path

APP, OUT, FFMPEG, MACHINE = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3], sys.argv[4]
HERE = Path(__file__).resolve().parent
BUNDLE = "sa.impactsport.live"
CAMERA_URL = "rtmp://127.0.0.1:1935/live/gopro"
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


camera, twitch = Camera(), Twitch()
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
    keys = ["names", "calm", "intro", "ending", "winner", "colors", "gold", "flip", "tag", "snames", "dot", "duck"]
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


LOOKS = ("calm", "winner", "ending", "tag", "snames", "dot", "colors", "gold", "flip")


def looks(on):
    app.ask("control", """(()=>{%s.forEach(k=>{if(!!D[k]!==%s)act.opt(k)});draw();return 'ok'})()""" % (json.dumps(LOOKS), "true" if on else "false"))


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
    if "بعد 44:" not in str(first[1]) or first == second:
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
    app.tap("golive")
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
    app.tap("golive")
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
    app.tap("golive")
    app.wait("live on Twitch", lambda s: s["live"] and s["connected"], 25)
    time.sleep(3)
    answer("connection twitch off")
    app.wait("the app says that the internet dropped", lambda s: s["net"] == "lost", 15)
    time.sleep(12)
    answer("connection twitch on")
    app.wait("it comes back by itself", lambda s: s["net"] not in ("lost", "key") and s["connected"], 25)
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


START_LIVE = [s_open, s_camera, s_sound, s_switches, s_live, s_court]
# Every part starts from its own clean iPad, so the parts can run at the same time on several Macs.
PARTS = {
    "": START_LIVE + [
        s_points, s_boom, s_ace, s_side_by_side, s_block, s_wow, s_again, s_reel, s_reel_stop, s_note, s_undo, s_camera_lost,
        s_boom_again, s_mute, s_set_end, s_set_2, s_set_3, s_share_live, s_schedule, s_link, s_added, s_camera_stop, s_end, s_practice,
        s_picture, s_reopen],
    "core": START_LIVE + [
        s_points, s_boom, s_ace, s_block, s_wow, s_again, s_reel, s_reel_stop, s_undo, s_camera_lost, s_boom_again, s_mute, s_end],
    "looks": START_LIVE + [s_ace, s_side_by_side, s_dot, s_note, s_set_end, s_set_2, s_set_3, s_end],
    "technical": START_LIVE + [s_technical, s_set_end, s_end],
    "extras": START_LIVE + [s_ace, s_camera_stop, s_end, s_practice, s_picture, s_reopen],
    "link": START_LIVE + [s_boom, s_two_sets, s_share_live, s_schedule, s_link, s_end],
    "gopro": [g_open, g_first, g_restart, g_old_by_itself, g_old_tap, g_leave, g_wifi, g_no_picture, g_ahead, g_decoder, g_off, g_closed, g_480, s_end, g_old_way, g_old_clock],
    "both": [s_open, s_camera, t_youtube, t_both, t_drop],
    "more": [s_open, s_camera, t_feed, t_check, t_copy, t_copy_killed],
    "added": START_LIVE + [s_added, s_link, s_end, s_reopen],
}


def main():
    threading.Thread(target=watch_machine, daemon=True).start()
    if PART not in PARTS:
        problem(f"there is no part called {PART}")
        return
    say(f"Machine {MACHINE}, stream height {HEIGHT}, part {PART or 'full'}")
    step(s_boot)
    step(s_install)
    if app.documents is None:
        return
    twitch.start()
    steps = PARTS[PART]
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
