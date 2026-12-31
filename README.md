# Test results, arm64

```
Impact Live, test in the iPad simulator
machine:       arm64, macOS 15.8.3, run 61, commit b677a60
finished:      2026-12-31 16:34 UTC
job:           success
test reached:  all 18 steps were tried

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

Part gopro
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
-rw-r--r--  1 runner  staff   168173 Dec 31 16:23 control.html
-rw-r--r--  1 runner  staff    89843 Dec 31 16:23 friend.html
-rw-r--r--  1 runner  staff     5356 Dec 31 16:23 overlay.html
-rw-r--r--  1 runner  staff  1463589 Dec 31 16:23 Replay-short-in.mp4
-rw-r--r--  1 runner  staff  1212404 Dec 31 16:23 Replay-short-out.mp4
-rw-r--r--  1 runner  staff   646854 Dec 31 16:23 scoreboard.html
-rw-r--r--  1 runner  staff  2152672 Dec 31 16:23 screens.html

Problems the test saw:
none
```

## What Twitch got
```
twitch-1.flv: 6.0 MB
Duration: 00:01:09.58, start: 0.000000, bitrate: 689 kb/s
Stream #0:0: Video: h264 (Main), yuv420p(tv, bt709, progressive), 854x480 [SAR 1:1 DAR 427:240], 512 kb/s, 30 fps, 30 tbr, 1k tbn
Stream #0:1: Audio: aac (LC), 48000 Hz, stereo, fltp, 65 kb/s
pieces older than live (replays): 3
   0:19.3 to 0:20.7: REPLAY from 11.9 s before live, camera clock 4:59.3 to 5:00.7
   0:22.1 to 0:25.2: REPLAY from 12.4 s before live, camera clock 5:01.6 to 5:04.7
   0:27.7 to 0:28.8: REPLAY from 3.5 s before live, camera clock 5:15.9 to 5:17.2
BOOM tone (1000 Hz): never
iPad microphone (300 Hz, must never be there): never
GoPro sound (600 Hz, only while court sound is on): never
court sound around BOOM: nothing to compare
picture standing still for 0.3 s or more: 9 times, 23.1 s in all: 0:00.2 (0.5 s), 0:16.5 (0.6 s), 0:21.7 (0.4 s), 0:30.2 (0.5 s), 0:36.8 (0.3 s), 0:37.7 (0.6 s), 0:38.3 (0.4 s), 0:43.6 (1.8 s), 0:45.4 (18.0 s)
volumedetect whole stream: mean_volume: -91.0 dB, max_volume: -91.0 dB

```
- [twitch/stream-1.mp4](twitch/stream-1.mp4)
- [twitch/stream-1-what-was-on-air.txt](twitch/stream-1-what-was-on-air.txt)
- [steps.txt](steps.txt)

## Pictures

**twitch/stream-1-graph.png**

![twitch/stream-1-graph.png](twitch/stream-1-graph.png)

**twitch/look-09-BOOM-480-pop-up-a.jpg**

![twitch/look-09-BOOM-480-pop-up-a.jpg](twitch/look-09-BOOM-480-pop-up-a.jpg)

**twitch/look-09-BOOM-480-pop-up-b.jpg**

![twitch/look-09-BOOM-480-pop-up-b.jpg](twitch/look-09-BOOM-480-pop-up-b.jpg)

**twitch/look-09-BOOM-480-replay-a.jpg**

![twitch/look-09-BOOM-480-replay-a.jpg](twitch/look-09-BOOM-480-replay-a.jpg)

**twitch/look-09-BOOM-480-replay-b.jpg**

![twitch/look-09-BOOM-480-replay-b.jpg](twitch/look-09-BOOM-480-replay-b.jpg)

**twitch/look-live-at-480-a.jpg**

![twitch/look-live-at-480-a.jpg](twitch/look-live-at-480-a.jpg)

**twitch/look-live-at-480-b.jpg**

![twitch/look-live-at-480-b.jpg](twitch/look-live-at-480-b.jpg)

**twitch/stream-1-sheet-1.jpg**

![twitch/stream-1-sheet-1.jpg](twitch/stream-1-sheet-1.jpg)

**twitch/stream-1-sheet-2.jpg**

![twitch/stream-1-sheet-2.jpg](twitch/stream-1-sheet-2.jpg)

**pictures/01-connecting.jpg**

![pictures/01-connecting.jpg](pictures/01-connecting.jpg)

**pictures/02-camera-on.jpg**

![pictures/02-camera-on.jpg](pictures/02-camera-on.jpg)

**pictures/04-second-tap.jpg**

![pictures/04-second-tap.jpg](pictures/04-second-tap.jpg)

**pictures/05-no-wifi.jpg**

![pictures/05-no-wifi.jpg](pictures/05-no-wifi.jpg)

**pictures/06-no-picture-help.jpg**

![pictures/06-no-picture-help.jpg](pictures/06-no-picture-help.jpg)

**pictures/06b-clock-ahead.jpg**

![pictures/06b-clock-ahead.jpg](pictures/06b-clock-ahead.jpg)

**pictures/07-cannot-find.jpg**

![pictures/07-cannot-find.jpg](pictures/07-cannot-find.jpg)

**pictures/08-live-480.jpg**

![pictures/08-live-480.jpg](pictures/08-live-480.jpg)

**pictures/10-old-way-hidden-picture.jpg**

![pictures/10-old-way-hidden-picture.jpg](pictures/10-old-way-hidden-picture.jpg)

**pictures/20-ended.jpg**

![pictures/20-ended.jpg](pictures/20-ended.jpg)

**pictures/mac-desktop-at-end.jpg**

![pictures/mac-desktop-at-end.jpg](pictures/mac-desktop-at-end.jpg)

**pictures/mac-desktop-at-start.jpg**

![pictures/mac-desktop-at-start.jpg](pictures/mac-desktop-at-start.jpg)
