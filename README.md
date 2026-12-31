# Test results, arm64

```
Impact Live, test in the iPad simulator
machine:       arm64, macOS 15.8.3, run 61, commit b677a60
finished:      2026-12-31 16:50 UTC
job:           success
test reached:  all 11 steps were tried

Steps of the job (success, failure, skipped):
  success    ready
  success    app
  success    inside
  success    tools
  success    play
  success    look

Exit codes:
play 0
look 0

Part technical
Files in ImpactWeb.bundle inside the built app:
    168173  control.html
      5356  overlay.html
    646854  scoreboard.html
   2152672  screens.html
     89843  friend.html
   1463589  Replay-short-in.mp4
   1212404  Replay-short-out.mp4

arm64

Tested with these web pages:
total 11232
-rw-r--r--  1 runner  staff   168173 Dec 31 16:42 control.html
-rw-r--r--  1 runner  staff    89843 Dec 31 16:42 friend.html
-rw-r--r--  1 runner  staff     5356 Dec 31 16:42 overlay.html
-rw-r--r--  1 runner  staff  1463589 Dec 31 16:42 Replay-short-in.mp4
-rw-r--r--  1 runner  staff  1212404 Dec 31 16:42 Replay-short-out.mp4
-rw-r--r--  1 runner  staff   646854 Dec 31 16:42 scoreboard.html
-rw-r--r--  1 runner  staff  2152672 Dec 31 16:42 screens.html

Problems the test saw:
none
```

## What Twitch got
```
twitch-1.flv: 21.6 MB
Duration: 00:02:48.36, start: 0.000000, bitrate: 1024 kb/s
Stream #0:0: Video: h264 (Main), yuv420p(tv, bt709, progressive), 854x480 [SAR 1:1 DAR 427:240], 512 kb/s, 30 fps, 30 tbr, 1k tbn
Stream #0:1: Audio: aac (LC), 48000 Hz, stereo, fltp, 65 kb/s
pieces older than live (replays): 5
   1:05.4 to 1:09.8: REPLAY from 12.0 s before live, camera clock 1:20.4 to 1:24.9
   1:18.4 to 1:20.2: REPLAY from 2.2 s before live, camera clock 1:42.9 to 1:45.2
   1:21.9 to 1:23.1: REPLAY from 2.1 s before live, camera clock 1:46.8 to 1:48.2
   1:25.7 to 1:26.8: REPLAY from 2.1 s before live, camera clock 1:50.8 to 1:51.9
   1:57.6 to 2:18.8: REPLAY from 2.9 s before live, camera clock 2:21.9 to 2:43.1
BOOM tone (1000 Hz): 0:57.7 to 0:59.3 at -18 dB; 1:23.9 to 1:25.5 at -18 dB
iPad microphone (300 Hz, must never be there): 0:57.7 to 0:59.3 at -47 dB; 1:24.0 to 1:25.5 at -47 dB
GoPro sound (600 Hz, only while court sound is on): never
court sound around BOOM: nothing to compare
volumedetect 0:56.7 to 1:00.3: mean_volume: -21.8 dB, max_volume: -11.2 dB
volumedetect 1:22.9 to 1:26.5: mean_volume: -22.4 dB, max_volume: -12.8 dB
picture standing still for 0.3 s or more: 13 times, 9.5 s in all: 0:00.3 (1.0 s), 0:01.3 (0.7 s), 0:02.0 (2.0 s), 0:04.0 (2.2 s), 1:05.1 (0.4 s), 1:14.2 (0.4 s), 1:16.2 (0.8 s), 1:24.3 (0.3 s), 1:26.8 (0.4 s), 1:34.3 (0.3 s), 1:37.9 (0.4 s), 1:44.9 (0.3 s), 1:50.9 (0.3 s)
volumedetect whole stream: mean_volume: -35.3 dB, max_volume: -11.2 dB

```
- [twitch/stream-1.mp4](twitch/stream-1.mp4)
- [twitch/stream-1-what-was-on-air.txt](twitch/stream-1-what-was-on-air.txt)
- [steps.txt](steps.txt)

## Pictures

**twitch/stream-1-graph.png**

![twitch/stream-1-graph.png](twitch/stream-1-graph.png)

**twitch/look-13b-BOOM-21-pop-up-a.jpg**

![twitch/look-13b-BOOM-21-pop-up-a.jpg](twitch/look-13b-BOOM-21-pop-up-a.jpg)

**twitch/look-13b-BOOM-21-pop-up-b.jpg**

![twitch/look-13b-BOOM-21-pop-up-b.jpg](twitch/look-13b-BOOM-21-pop-up-b.jpg)

**twitch/look-13b-BOOM-21-replay-a.jpg**

![twitch/look-13b-BOOM-21-replay-a.jpg](twitch/look-13b-BOOM-21-replay-a.jpg)

**twitch/look-13b-BOOM-21-replay-b.jpg**

![twitch/look-13b-BOOM-21-replay-b.jpg](twitch/look-13b-BOOM-21-replay-b.jpg)

**twitch/look-13c-BOOM-21-again-pop-up-a.jpg**

![twitch/look-13c-BOOM-21-again-pop-up-a.jpg](twitch/look-13c-BOOM-21-again-pop-up-a.jpg)

**twitch/look-13c-BOOM-21-again-pop-up-b.jpg**

![twitch/look-13c-BOOM-21-again-pop-up-b.jpg](twitch/look-13c-BOOM-21-again-pop-up-b.jpg)

**twitch/look-13c-BOOM-21-again-replay-a.jpg**

![twitch/look-13c-BOOM-21-again-replay-a.jpg](twitch/look-13c-BOOM-21-again-replay-a.jpg)

**twitch/look-13c-BOOM-21-again-replay-b.jpg**

![twitch/look-13c-BOOM-21-again-replay-b.jpg](twitch/look-13c-BOOM-21-again-replay-b.jpg)

**twitch/look-court-a.jpg**

![twitch/look-court-a.jpg](twitch/look-court-a.jpg)

**twitch/look-court-b.jpg**

![twitch/look-court-b.jpg](twitch/look-court-b.jpg)

**twitch/look-intro-a.jpg**

![twitch/look-intro-a.jpg](twitch/look-intro-a.jpg)

**twitch/look-intro-b.jpg**

![twitch/look-intro-b.jpg](twitch/look-intro-b.jpg)

**twitch/look-set-end-a.jpg**

![twitch/look-set-end-a.jpg](twitch/look-set-end-a.jpg)

**twitch/look-set-end-b.jpg**

![twitch/look-set-end-b.jpg](twitch/look-set-end-b.jpg)

**twitch/look-set-end-replays-a.jpg**

![twitch/look-set-end-replays-a.jpg](twitch/look-set-end-replays-a.jpg)

**twitch/look-set-end-replays-b.jpg**

![twitch/look-set-end-replays-b.jpg](twitch/look-set-end-replays-b.jpg)

**twitch/look-set-winner-a.jpg**

![twitch/look-set-winner-a.jpg](twitch/look-set-winner-a.jpg)

**twitch/look-set-winner-b.jpg**

![twitch/look-set-winner-b.jpg](twitch/look-set-winner-b.jpg)

**twitch/look-technical-time-out-a.jpg**

![twitch/look-technical-time-out-a.jpg](twitch/look-technical-time-out-a.jpg)

**twitch/look-technical-time-out-b.jpg**

![twitch/look-technical-time-out-b.jpg](twitch/look-technical-time-out-b.jpg)

**twitch/stream-1-sheet-1.jpg**

![twitch/stream-1-sheet-1.jpg](twitch/stream-1-sheet-1.jpg)

**twitch/stream-1-sheet-2.jpg**

![twitch/stream-1-sheet-2.jpg](twitch/stream-1-sheet-2.jpg)

**twitch/stream-1-sheet-3.jpg**

![twitch/stream-1-sheet-3.jpg](twitch/stream-1-sheet-3.jpg)

**twitch/stream-1-sheet-4.jpg**

![twitch/stream-1-sheet-4.jpg](twitch/stream-1-sheet-4.jpg)

**twitch/stream-1-sheet-5.jpg**

![twitch/stream-1-sheet-5.jpg](twitch/stream-1-sheet-5.jpg)

**pictures/01-home-no-camera.jpg**

![pictures/01-home-no-camera.jpg](pictures/01-home-no-camera.jpg)

**pictures/02-home-camera-on.jpg**

![pictures/02-home-camera-on.jpg](pictures/02-home-camera-on.jpg)

**pictures/03b-switches.jpg**

![pictures/03b-switches.jpg](pictures/03b-switches.jpg)

**pictures/04-live-soon.jpg**

![pictures/04-live-soon.jpg](pictures/04-live-soon.jpg)

**pictures/05-live-court.jpg**

![pictures/05-live-court.jpg](pictures/05-live-court.jpg)

**pictures/05a-intro.jpg**

![pictures/05a-intro.jpg](pictures/05a-intro.jpg)

**pictures/06-zoom-back.jpg**

![pictures/06-zoom-back.jpg](pictures/06-zoom-back.jpg)

**pictures/06-zoom.jpg**

![pictures/06-zoom.jpg](pictures/06-zoom.jpg)

**pictures/13b-BOOM-21-1-just-tapped.jpg**

![pictures/13b-BOOM-21-1-just-tapped.jpg](pictures/13b-BOOM-21-1-just-tapped.jpg)

**pictures/13b-BOOM-21-2-pop-up.jpg**

![pictures/13b-BOOM-21-2-pop-up.jpg](pictures/13b-BOOM-21-2-pop-up.jpg)

**pictures/13b-BOOM-21-3-replay.jpg**

![pictures/13b-BOOM-21-3-replay.jpg](pictures/13b-BOOM-21-3-replay.jpg)

**pictures/13c-BOOM-21-again-1-just-tapped.jpg**

![pictures/13c-BOOM-21-again-1-just-tapped.jpg](pictures/13c-BOOM-21-again-1-just-tapped.jpg)

**pictures/13c-BOOM-21-again-2-pop-up.jpg**

![pictures/13c-BOOM-21-again-2-pop-up.jpg](pictures/13c-BOOM-21-again-2-pop-up.jpg)

**pictures/13c-BOOM-21-again-3-replay.jpg**

![pictures/13c-BOOM-21-again-3-replay.jpg](pictures/13c-BOOM-21-again-3-replay.jpg)

**pictures/13c-technical-time-out.jpg**

![pictures/13c-technical-time-out.jpg](pictures/13c-technical-time-out.jpg)

**pictures/18a-set-winner.jpg**

![pictures/18a-set-winner.jpg](pictures/18a-set-winner.jpg)

**pictures/18b-replays-by-themselves.jpg**

![pictures/18b-replays-by-themselves.jpg](pictures/18b-replays-by-themselves.jpg)

**pictures/20-ended.jpg**

![pictures/20-ended.jpg](pictures/20-ended.jpg)

**pictures/mac-desktop-at-end.jpg**

![pictures/mac-desktop-at-end.jpg](pictures/mac-desktop-at-end.jpg)

**pictures/mac-desktop-at-start.jpg**

![pictures/mac-desktop-at-start.jpg](pictures/mac-desktop-at-start.jpg)
