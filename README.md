# Test results, x86_64

```
Impact Live, test in the iPad simulator
machine:       x86_64, macOS 26.7.3, run 80, commit 81911e9
finished:      2027-01-01 01:38 UTC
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
    207272  control.html
     18921  overlay.html
    845754  scoreboard.html
   2466761  screens.html
    104081  friend.html
   1463589  Replay-short-in.mp4
   1212404  Replay-short-out.mp4

x86_64

Tested with these web pages:
total 12552
-rw-r--r--  1 runner  staff   207272 Jan  1 01:17 control.html
-rw-r--r--  1 runner  staff    14377 Jan  1 01:17 fan-frame.png
-rw-r--r--  1 runner  staff    15653 Jan  1 01:17 fan-sign.png
-rw-r--r--  1 runner  staff   104081 Jan  1 01:17 friend.html
-rw-r--r--  1 runner  staff    12179 Jan  1 01:17 label-fans-big.png
-rw-r--r--  1 runner  staff     5212 Jan  1 01:17 label-fans.png
-rw-r--r--  1 runner  staff    13307 Jan  1 01:17 label-interview.png
-rw-r--r--  1 runner  staff     3136 Jan  1 01:17 label-live.png
-rw-r--r--  1 runner  staff    18921 Jan  1 01:17 overlay.html
-rw-r--r--  1 runner  staff  1463589 Jan  1 01:17 Replay-short-in.mp4
-rw-r--r--  1 runner  staff  1212404 Jan  1 01:17 Replay-short-out.mp4
-rw-r--r--  1 runner  staff   845754 Jan  1 01:17 scoreboard.html
-rw-r--r--  1 runner  staff  2466761 Jan  1 01:17 screens.html
-rw-r--r--  1 runner  staff     7022 Jan  1 01:17 tag-fans.png
-rw-r--r--  1 runner  staff     8299 Jan  1 01:17 tag-interview.png

Problems the test saw:
none
```

## What Twitch got
```
twitch-1.flv: 5.8 MB
Duration: 00:01:19.40, start: 0.000000, bitrate: 589 kb/s
Stream #0:0: Video: h264 (Main), yuv420p(tv, bt709, progressive), 854x480 [SAR 1:1 DAR 427:240], 512 kb/s, 30 fps, 30 tbr, 1k tbn
Stream #0:1: Audio: aac (LC), 48000 Hz, stereo, fltp, 65 kb/s
pieces older than live (replays): 0
BOOM tone (1000 Hz): never
iPad microphone (300 Hz, must never be there): never
sound of the fans' phone (1700 Hz, must never be there): never
GoPro sound (600 Hz, only while court sound is on): never
court sound around BOOM: nothing to compare
picture standing still for 0.3 s or more: 19 times, 27.5 s in all: 0:00.0 (0.4 s), 0:00.6 (0.8 s), 0:01.4 (0.3 s), 0:02.3 (0.3 s), 0:05.8 (0.3 s), 0:06.2 (0.4 s), 0:06.6 (0.4 s), 0:07.0 (0.4 s), 0:07.4 (0.4 s), 0:07.7 (0.4 s), 0:08.1 (0.3 s), 0:08.4 (0.3 s), 0:08.8 (0.3 s), 0:09.1 (0.3 s), 0:09.4 (0.3 s), 0:14.3 (0.3 s), 0:51.5 (0.4 s), 0:52.0 (2.0 s), 0:54.0 (19.1 s)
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

**pictures/10-old-way-hidden-picture.jpg**

![pictures/10-old-way-hidden-picture.jpg](pictures/10-old-way-hidden-picture.jpg)

**pictures/20-ended.jpg**

![pictures/20-ended.jpg](pictures/20-ended.jpg)

**pictures/mac-desktop-at-end.jpg**

![pictures/mac-desktop-at-end.jpg](pictures/mac-desktop-at-end.jpg)

**pictures/mac-desktop-at-start.jpg**

![pictures/mac-desktop-at-start.jpg](pictures/mac-desktop-at-start.jpg)
