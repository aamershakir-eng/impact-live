# Test results, arm64

```
Impact Live, test in the iPad simulator
machine:       arm64, macOS 26.7.3, run 88, commit f91b894
finished:      2027-01-01 04:02 UTC
job:           success
test reached:  19 of 19 steps were tried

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
-rw-r--r--  1 runner  staff   212878 Jan  1 03:50 control.html
-rw-r--r--  1 runner  staff    14377 Jan  1 03:50 fan-frame.png
-rw-r--r--  1 runner  staff    15653 Jan  1 03:50 fan-sign.png
-rw-r--r--  1 runner  staff   104081 Jan  1 03:50 friend.html
-rw-r--r--  1 runner  staff    12179 Jan  1 03:50 label-fans-big.png
-rw-r--r--  1 runner  staff     5212 Jan  1 03:50 label-fans.png
-rw-r--r--  1 runner  staff    13307 Jan  1 03:50 label-interview.png
-rw-r--r--  1 runner  staff     3136 Jan  1 03:50 label-live.png
-rw-r--r--  1 runner  staff    25230 Jan  1 03:50 overlay.html
-rw-r--r--  1 runner  staff  1463589 Jan  1 03:50 Replay-short-in.mp4
-rw-r--r--  1 runner  staff  1212404 Jan  1 03:50 Replay-short-out.mp4
-rw-r--r--  1 runner  staff   857389 Jan  1 03:50 scoreboard.html
-rw-r--r--  1 runner  staff  2829651 Jan  1 03:50 screens.html
-rw-r--r--  1 runner  staff     7022 Jan  1 03:50 tag-fans.png
-rw-r--r--  1 runner  staff     8299 Jan  1 03:50 tag-interview.png
-rw-r--r--  1 runner  staff     4706 Jan  1 03:50 tag-live.png
-rw-r--r--  1 runner  staff    26174 Jan  1 03:50 two-bg.jpg

Problems the test saw:
none
```

## What Twitch got
```
twitch-1.flv: 6.3 MB
Duration: 00:01:04.04, start: 0.000000, bitrate: 792 kb/s
Stream #0:0: Video: h264 (Main), yuv420p(tv, bt709, progressive), 854x480 [SAR 1:1 DAR 427:240], 512 kb/s, 30 fps, 30 tbr, 1k tbn
Stream #0:1: Audio: aac (LC), 48000 Hz, stereo, fltp, 65 kb/s
pieces older than live (replays): 0
BOOM tone (1000 Hz): never
iPad microphone (300 Hz, must never be there): never
sound of the fans' phone (1700 Hz, must never be there): never
GoPro sound (600 Hz, only while court sound is on): never
court sound around BOOM: nothing to compare
picture standing still for 0.3 s or more: 3 times, 21.3 s in all: 0:00.3 (0.8 s), 0:37.1 (1.9 s), 0:39.0 (18.6 s)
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

**pictures/06c-fault-with-a-phone.jpg**

![pictures/06c-fault-with-a-phone.jpg](pictures/06c-fault-with-a-phone.jpg)

**pictures/07-cannot-find.jpg**

![pictures/07-cannot-find.jpg](pictures/07-cannot-find.jpg)

**pictures/08-live-480.jpg**

![pictures/08-live-480.jpg](pictures/08-live-480.jpg)

**pictures/09-BOOM-480-2-pop-up.jpg**

![pictures/09-BOOM-480-2-pop-up.jpg](pictures/09-BOOM-480-2-pop-up.jpg)

**pictures/10-old-way-hidden-picture.jpg**

![pictures/10-old-way-hidden-picture.jpg](pictures/10-old-way-hidden-picture.jpg)

**pictures/20-ended.jpg**

![pictures/20-ended.jpg](pictures/20-ended.jpg)

**pictures/mac-desktop-at-end.jpg**

![pictures/mac-desktop-at-end.jpg](pictures/mac-desktop-at-end.jpg)

**pictures/mac-desktop-at-start.jpg**

![pictures/mac-desktop-at-start.jpg](pictures/mac-desktop-at-start.jpg)
