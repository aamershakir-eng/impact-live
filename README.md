# Test results, x86_64

```
Impact Live, test in the iPad simulator
machine:       x86_64, macOS 26.7.3, run 76, commit d026ee0
finished:      2026-12-31 20:38 UTC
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
    184248  control.html
      8610  overlay.html
    845754  scoreboard.html
   2466761  screens.html
     89843  friend.html
   1463589  Replay-short-in.mp4
   1212404  Replay-short-out.mp4

x86_64

Tested with these web pages:
total 12320
-rw-r--r--  1 runner  staff   185220 Dec 31 20:23 control.html
-rw-r--r--  1 runner  staff    89843 Dec 31 20:23 friend.html
-rw-r--r--  1 runner  staff    13307 Dec 31 20:23 label-interview.png
-rw-r--r--  1 runner  staff     3136 Dec 31 20:23 label-live.png
-rw-r--r--  1 runner  staff     8610 Dec 31 20:23 overlay.html
-rw-r--r--  1 runner  staff  1463589 Dec 31 20:23 Replay-short-in.mp4
-rw-r--r--  1 runner  staff  1212404 Dec 31 20:23 Replay-short-out.mp4
-rw-r--r--  1 runner  staff   845754 Dec 31 20:23 scoreboard.html
-rw-r--r--  1 runner  staff  2466761 Dec 31 20:23 screens.html

Problems the test saw:
not seen: live
not seen: one clip is saved, the undone one is not
```

## What Twitch got
```
twitch-1.flv: 7.9 MB
Duration: 00:01:36.85, start: 0.000000, bitrate: 655 kb/s
Stream #0:0: Video: h264 (Main), yuv420p(tv, bt709, progressive), 854x480 [SAR 1:1 DAR 427:240], 512 kb/s, 30 fps, 30 tbr, 1k tbn
Stream #0:1: Audio: aac (LC), 48000 Hz, stereo, fltp, 65 kb/s
pieces older than live (replays): 0
BOOM tone (1000 Hz): never
iPad microphone (300 Hz, must never be there): never
GoPro sound (600 Hz, only while court sound is on): never
court sound around BOOM: nothing to compare
picture standing still for 0.3 s or more: 52 times, 21.3 s in all: 0:21.0 (0.3 s), 0:21.3 (0.3 s), 0:21.9 (0.3 s), 0:30.0 (0.3 s), 0:30.3 (0.5 s), 0:30.8 (0.5 s), 0:31.3 (0.5 s), 0:31.7 (0.4 s), 0:32.2 (0.4 s), 0:32.6 (0.4 s), 0:33.0 (0.4 s), 0:33.3 (0.5 s), 0:33.8 (0.4 s), 0:34.3 (0.4 s), 0:34.7 (0.4 s), 0:35.1 (0.4 s), 0:35.4 (0.4 s), 0:35.8 (0.3 s), 0:36.1 (0.3 s), 0:36.5 (0.3 s), 0:36.8 (0.4 s), 0:37.1 (0.3 s), 0:37.5 (0.3 s), 0:37.8 (0.3 s), 0:38.1 (0.4 s), 0:38.5 (0.5 s), 0:39.0 (0.5 s), 0:39.4 (0.5 s), 0:39.9 (0.4 s), 0:40.3 (0.5 s), 0:40.8 (0.4 s), 0:41.2 (0.5 s), 0:41.8 (0.5 s), 0:42.3 (0.6 s), 0:42.9 (0.6 s), 0:43.5 (0.6 s), 0:44.1 (0.6 s), 0:44.7 (0.5 s), 0:45.2 (0.5 s), 0:45.7 (0.5 s), 0:46.2 (0.4 s), 0:46.6 (0.4 s), 0:47.0 (0.4 s), 0:47.4 (0.3 s), 0:47.7 (0.3 s), 0:58.3 (0.3 s), 1:20.9 (0.3 s), 1:24.0 (0.4 s), 1:28.0 (0.3 s), 1:28.3 (0.3 s), 1:29.4 (0.3 s), 1:32.9 (0.4 s)
volumedetect whole stream: mean_volume: -91.0 dB, max_volume: -91.0 dB

twitch-2.flv: 2.4 MB
Duration: 00:00:26.05, start: 0.000000, bitrate: 736 kb/s
Stream #0:0: Video: h264 (Main), yuv420p(tv, bt709, progressive), 854x480 [SAR 1:1 DAR 427:240], 512 kb/s, 30 fps, 30 tbr, 1k tbn, start 1.966000
Stream #0:1: Audio: aac (LC), 48000 Hz, stereo, fltp, 65 kb/s
pieces older than live (replays): 0
BOOM tone (1000 Hz): never
iPad microphone (300 Hz, must never be there): never
GoPro sound (600 Hz, only while court sound is on): never
court sound around BOOM: nothing to compare
picture standing still for 0.3 s or more: 1 times, 0.9 s in all: 0:02.0 (0.9 s)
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

**twitch/look-45-BOOM-with-copy-pop-up-a.jpg**

![twitch/look-45-BOOM-with-copy-pop-up-a.jpg](twitch/look-45-BOOM-with-copy-pop-up-a.jpg)

**twitch/look-45-BOOM-with-copy-pop-up-b.jpg**

![twitch/look-45-BOOM-with-copy-pop-up-b.jpg](twitch/look-45-BOOM-with-copy-pop-up-b.jpg)

**twitch/look-45-BOOM-with-copy-replay-a.jpg**

![twitch/look-45-BOOM-with-copy-replay-a.jpg](twitch/look-45-BOOM-with-copy-replay-a.jpg)

**twitch/look-45-BOOM-with-copy-replay-b.jpg**

![twitch/look-45-BOOM-with-copy-replay-b.jpg](twitch/look-45-BOOM-with-copy-replay-b.jpg)

**twitch/stream-1-sheet-1.jpg**

![twitch/stream-1-sheet-1.jpg](twitch/stream-1-sheet-1.jpg)

**twitch/stream-1-sheet-2.jpg**

![twitch/stream-1-sheet-2.jpg](twitch/stream-1-sheet-2.jpg)

**twitch/stream-1-sheet-3.jpg**

![twitch/stream-1-sheet-3.jpg](twitch/stream-1-sheet-3.jpg)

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

**pictures/46-closed-while-live.jpg**

![pictures/46-closed-while-live.jpg](pictures/46-closed-while-live.jpg)

**pictures/mac-desktop-at-end.jpg**

![pictures/mac-desktop-at-end.jpg](pictures/mac-desktop-at-end.jpg)

**pictures/mac-desktop-at-start.jpg**

![pictures/mac-desktop-at-start.jpg](pictures/mac-desktop-at-start.jpg)
