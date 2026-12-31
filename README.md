# Test results, arm64

```
Impact Live, test in the iPad simulator
machine:       arm64, macOS 15.8.3, run 61, commit b677a60
finished:      2026-12-31 16:54 UTC
job:           failure
test reached:  all 8 steps were tried

Steps of the job (success, failure, skipped):
  success    ready
  success    app
  success    inside
  success    tools
  failure    play
  success    look

Exit codes:
look 0

Part more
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
-rw-r--r--  1 runner  staff   168173 Dec 31 16:44 control.html
-rw-r--r--  1 runner  staff    89843 Dec 31 16:44 friend.html
-rw-r--r--  1 runner  staff     5356 Dec 31 16:44 overlay.html
-rw-r--r--  1 runner  staff  1463589 Dec 31 16:44 Replay-short-in.mp4
-rw-r--r--  1 runner  staff  1212404 Dec 31 16:44 Replay-short-out.mp4
-rw-r--r--  1 runner  staff   646854 Dec 31 16:44 scoreboard.html
-rw-r--r--  1 runner  staff  2152672 Dec 31 16:44 screens.html

Problems the test saw:
not seen: live
```

## What Twitch got
```
twitch-1.flv: 6.6 MB
Duration: 00:01:02.14, start: 0.000000, bitrate: 849 kb/s
Stream #0:0: Video: h264 (Main), yuv420p(tv, bt709, progressive), 854x480 [SAR 1:1 DAR 427:240], 512 kb/s, 30 fps, 30 tbr, 1k tbn
Stream #0:1: Audio: aac (LC), 48000 Hz, stereo, fltp, 65 kb/s
pieces older than live (replays): 2
   0:20.6 to 0:24.5: REPLAY from 11.1 s before live, camera clock 2:04.9 to 2:08.8
   0:56.3 to 1:01.1: REPLAY from 0.9 s before live, camera clock 2:50.8 to 2:55.6
BOOM tone (1000 Hz): never
iPad microphone (300 Hz, must never be there): never
GoPro sound (600 Hz, only while court sound is on): never
court sound around BOOM: nothing to compare
picture standing still for 0.3 s or more: 2 times, 1.5 s in all: 0:18.9 (0.5 s), 0:55.4 (1.0 s)
volumedetect whole stream: mean_volume: -91.0 dB, max_volume: -91.0 dB

twitch-2.flv: 1.9 MB
Duration: 00:00:27.56, start: 0.000000, bitrate: 551 kb/s
Stream #0:0: Video: h264 (Main), yuv420p(tv, bt709, progressive), 854x480 [SAR 1:1 DAR 427:240], 512 kb/s, 30 fps, 30 tbr, 1k tbn
Stream #0:1: Audio: aac (LC), 48000 Hz, stereo, fltp, 65 kb/s
pieces older than live (replays): 0
BOOM tone (1000 Hz): never
iPad microphone (300 Hz, must never be there): never
GoPro sound (600 Hz, only while court sound is on): never
court sound around BOOM: nothing to compare
picture standing still for 0.3 s or more: 0 times, 0.0 s in all: 
volumedetect whole stream: mean_volume: -91.0 dB, max_volume: -91.0 dB

```
- [twitch/stream-1.mp4](twitch/stream-1.mp4)
- [twitch/stream-2.mp4](twitch/stream-2.mp4)
- [twitch/stream-1-what-was-on-air.txt](twitch/stream-1-what-was-on-air.txt)
- [twitch/stream-2-what-was-on-air.txt](twitch/stream-2-what-was-on-air.txt)
- [steps.txt](steps.txt)

## Pictures

**twitch/stream-1-graph.png**

![twitch/stream-1-graph.png](twitch/stream-1-graph.png)

**twitch/stream-2-graph.png**

![twitch/stream-2-graph.png](twitch/stream-2-graph.png)

**twitch/stream-1-sheet-1.jpg**

![twitch/stream-1-sheet-1.jpg](twitch/stream-1-sheet-1.jpg)

**twitch/stream-1-sheet-2.jpg**

![twitch/stream-1-sheet-2.jpg](twitch/stream-1-sheet-2.jpg)

**twitch/stream-2-sheet-1.jpg**

![twitch/stream-2-sheet-1.jpg](twitch/stream-2-sheet-1.jpg)

**pictures/01-home-no-camera.jpg**

![pictures/01-home-no-camera.jpg](pictures/01-home-no-camera.jpg)

**pictures/02-home-camera-on.jpg**

![pictures/02-home-camera-on.jpg](pictures/02-home-camera-on.jpg)

**pictures/41-new-match-in-the-list.jpg**

![pictures/41-new-match-in-the-list.jpg](pictures/41-new-match-in-the-list.jpg)

**pictures/42-after-the-check.jpg**

![pictures/42-after-the-check.jpg](pictures/42-after-the-check.jpg)

**pictures/44-live-with-copy.jpg**

![pictures/44-live-with-copy.jpg](pictures/44-live-with-copy.jpg)

**pictures/45-BOOM-with-copy-3-replay.jpg**

![pictures/45-BOOM-with-copy-3-replay.jpg](pictures/45-BOOM-with-copy-3-replay.jpg)

**pictures/46-closed-while-live.jpg**

![pictures/46-closed-while-live.jpg](pictures/46-closed-while-live.jpg)

**pictures/mac-desktop-at-end.jpg**

![pictures/mac-desktop-at-end.jpg](pictures/mac-desktop-at-end.jpg)

**pictures/mac-desktop-at-start.jpg**

![pictures/mac-desktop-at-start.jpg](pictures/mac-desktop-at-start.jpg)
