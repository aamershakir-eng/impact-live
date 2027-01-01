# Test results, arm64

```
Impact Live, test in the iPad simulator
machine:       arm64, macOS 26.7.3, run 88, commit f91b894
finished:      2027-01-01 04:07 UTC
job:           failure
test reached:  8 of 8 steps were tried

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
    212878  control.html
     25230  overlay.html
    857389  scoreboard.html
   2829651  screens.html
    104081  friend.html
   1463589  Replay-short-in.mp4
   1212404  Replay-short-out.mp4

arm64

Tested with these web pages:
total 13376
-rw-r--r--  1 runner  staff   212878 Jan  1 03:59 control.html
-rw-r--r--  1 runner  staff    14377 Jan  1 03:59 fan-frame.png
-rw-r--r--  1 runner  staff    15653 Jan  1 03:59 fan-sign.png
-rw-r--r--  1 runner  staff   104081 Jan  1 03:59 friend.html
-rw-r--r--  1 runner  staff    12179 Jan  1 03:59 label-fans-big.png
-rw-r--r--  1 runner  staff     5212 Jan  1 03:59 label-fans.png
-rw-r--r--  1 runner  staff    13307 Jan  1 03:59 label-interview.png
-rw-r--r--  1 runner  staff     3136 Jan  1 03:59 label-live.png
-rw-r--r--  1 runner  staff    25230 Jan  1 03:59 overlay.html
-rw-r--r--  1 runner  staff  1463589 Jan  1 03:59 Replay-short-in.mp4
-rw-r--r--  1 runner  staff  1212404 Jan  1 03:59 Replay-short-out.mp4
-rw-r--r--  1 runner  staff   857389 Jan  1 03:59 scoreboard.html
-rw-r--r--  1 runner  staff  2829651 Jan  1 03:59 screens.html
-rw-r--r--  1 runner  staff     7022 Jan  1 03:59 tag-fans.png
-rw-r--r--  1 runner  staff     8299 Jan  1 03:59 tag-interview.png
-rw-r--r--  1 runner  staff     4706 Jan  1 03:59 tag-live.png
-rw-r--r--  1 runner  staff    26174 Jan  1 03:59 two-bg.jpg

Problems the test saw:
not seen: live
```

## What Twitch got
```
twitch-1.flv: 6.5 MB
Duration: 00:01:00.89, start: 0.000000, bitrate: 852 kb/s
Stream #0:0: Video: h264 (Main), yuv420p(tv, bt709, progressive), 854x480 [SAR 1:1 DAR 427:240], 512 kb/s, 30 fps, 30 tbr, 1k tbn, start 1.966000
Stream #0:1: Audio: aac (LC), 48000 Hz, stereo, fltp, 65 kb/s
pieces older than live (replays): 0
BOOM tone (1000 Hz): never
iPad microphone (300 Hz, must never be there): never
sound of the fans' phone (1700 Hz, must never be there): never
GoPro sound (600 Hz, only while court sound is on): never
court sound around BOOM: nothing to compare
picture standing still for 0.3 s or more: 3 times, 1.2 s in all: 0:17.6 (0.3 s), 0:45.0 (0.3 s), 0:45.4 (0.6 s)
volumedetect whole stream: mean_volume: -91.0 dB, max_volume: -91.0 dB

twitch-2.flv: 2.4 MB
Duration: 00:00:23.45, start: 0.000000, bitrate: 805 kb/s
Stream #0:0: Video: h264 (Main), yuv420p(tv, bt709, progressive), 854x480 [SAR 1:1 DAR 427:240], 512 kb/s, 30 fps, 30 tbr, 1k tbn
Stream #0:1: Audio: aac (LC), 48000 Hz, stereo, fltp, 65 kb/s
pieces older than live (replays): 0
BOOM tone (1000 Hz): never
iPad microphone (300 Hz, must never be there): never
sound of the fans' phone (1700 Hz, must never be there): never
GoPro sound (600 Hz, only while court sound is on): never
court sound around BOOM: nothing to compare
picture standing still for 0.3 s or more: 1 times, 1.5 s in all: 0:04.7 (1.5 s)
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

**pictures/40-extras.jpg**

![pictures/40-extras.jpg](pictures/40-extras.jpg)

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
