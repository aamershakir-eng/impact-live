# Test results, x86_64

```
Impact Live, test in the iPad simulator
machine:       x86_64, macOS 26.7.3, run 73, commit d026ee0
finished:      2026-12-31 20:15 UTC
job:           success
test reached:  all 14 steps were tried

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

Part link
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
-rw-r--r--  1 runner  staff   185220 Dec 31 19:57 control.html
-rw-r--r--  1 runner  staff    89843 Dec 31 19:57 friend.html
-rw-r--r--  1 runner  staff    13307 Dec 31 19:57 label-interview.png
-rw-r--r--  1 runner  staff     3136 Dec 31 19:57 label-live.png
-rw-r--r--  1 runner  staff     8610 Dec 31 19:57 overlay.html
-rw-r--r--  1 runner  staff  1463589 Dec 31 19:57 Replay-short-in.mp4
-rw-r--r--  1 runner  staff  1212404 Dec 31 19:57 Replay-short-out.mp4
-rw-r--r--  1 runner  staff   845754 Dec 31 19:57 scoreboard.html
-rw-r--r--  1 runner  staff  2466761 Dec 31 19:57 screens.html

Problems the test saw:
none
```

## What Twitch got
```
twitch-1.flv: 13.8 MB
Duration: 00:04:22.31, start: 0.000000, bitrate: 419 kb/s
Stream #0:0: Video: h264 (Main), yuv420p(tv, bt709, progressive), 854x480 [SAR 1:1 DAR 427:240], 512 kb/s, 30 fps, 30 tbr, 1k tbn
Stream #0:1: Audio: aac (LC), 48000 Hz, stereo, fltp, 65 kb/s
pieces older than live (replays): 0
BOOM tone (1000 Hz): 0:18.0 to 0:19.5 at -18 dB; 1:21.9 to 1:23.5 at -18 dB
iPad microphone (300 Hz, must never be there): 0:18.0 to 0:19.5 at -47 dB; 1:22.0 to 1:23.5 at -47 dB
GoPro sound (600 Hz, only while court sound is on): never
court sound around BOOM: nothing to compare
volumedetect 0:17.0 to 0:20.5: mean_volume: -91.0 dB, max_volume: -91.0 dB
volumedetect 1:20.9 to 1:24.5: mean_volume: -91.0 dB, max_volume: -91.0 dB
picture standing still for 0.3 s or more: 213 times, 127.1 s in all: 0:00.3 (0.4 s), 0:00.7 (1.4 s), 0:02.1 (3.9 s), 0:11.0 (1.6 s), 0:12.5 (0.8 s), 0:13.3 (0.6 s), 0:29.3 (0.4 s), 0:31.4 (0.7 s), 0:32.3 (0.3 s), 0:33.7 (0.7 s), 0:34.5 (0.3 s), 0:35.4 (0.6 s), 0:36.2 (0.5 s), 0:38.3 (0.3 s), 0:40.8 (0.5 s), 0:41.7 (0.4 s), 0:42.1 (0.5 s), 0:42.6 (0.5 s), 0:43.1 (0.5 s), 0:43.6 (0.5 s), 0:44.1 (0.4 s), 0:44.5 (0.4 s), 0:44.8 (0.3 s), 0:45.2 (0.3 s), 0:51.0 (0.4 s), 0:54.7 (0.3 s), 0:55.3 (0.3 s), 0:55.6 (0.3 s), 0:55.9 (0.3 s), 0:56.2 (0.3 s), 0:56.5 (0.9 s), 0:57.4 (1.4 s), 1:00.9 (0.5 s), 1:01.4 (0.5 s), 1:02.6 (0.5 s), 1:03.3 (0.5 s), 1:03.9 (0.3 s), 1:04.4 (0.3 s), 1:04.7 (0.5 s), 1:05.2 (0.3 s), 1:05.9 (0.8 s), 1:06.6 (0.4 s), 1:07.0 (0.4 s), 1:07.4 (0.4 s), 1:07.9 (0.4 s), 1:08.3 (0.4 s), 1:08.6 (0.4 s), 1:09.0 (0.6 s), 1:09.6 (0.5 s), 1:11.3 (0.5 s), 1:11.7 (0.9 s), 1:13.4 (0.3 s), 1:14.4 (0.4 s), 1:15.3 (0.3 s), 1:16.4 (0.3 s), 1:17.0 (0.4 s), 1:17.4 (0.5 s), 1:18.9 (0.5 s), 1:19.8 (0.6 s), 1:20.6 (0.5 s)
volumedetect whole stream: mean_volume: -32.8 dB, max_volume: -11.2 dB

```
- [twitch/stream-1.mp4](twitch/stream-1.mp4)
- [twitch/stream-1-what-was-on-air.txt](twitch/stream-1-what-was-on-air.txt)
- [steps.txt](steps.txt)

## Pictures

**twitch/stream-1-graph.png**

![twitch/stream-1-graph.png](twitch/stream-1-graph.png)

**twitch/look-09-BOOM-pop-up-a.jpg**

![twitch/look-09-BOOM-pop-up-a.jpg](twitch/look-09-BOOM-pop-up-a.jpg)

**twitch/look-09-BOOM-pop-up-b.jpg**

![twitch/look-09-BOOM-pop-up-b.jpg](twitch/look-09-BOOM-pop-up-b.jpg)

**twitch/look-09-BOOM-replay-a.jpg**

![twitch/look-09-BOOM-replay-a.jpg](twitch/look-09-BOOM-replay-a.jpg)

**twitch/look-09-BOOM-replay-b.jpg**

![twitch/look-09-BOOM-replay-b.jpg](twitch/look-09-BOOM-replay-b.jpg)

**twitch/look-court-a.jpg**

![twitch/look-court-a.jpg](twitch/look-court-a.jpg)

**twitch/look-court-b.jpg**

![twitch/look-court-b.jpg](twitch/look-court-b.jpg)

**twitch/look-intro-a.jpg**

![twitch/look-intro-a.jpg](twitch/look-intro-a.jpg)

**twitch/look-intro-b.jpg**

![twitch/look-intro-b.jpg](twitch/look-intro-b.jpg)

**twitch/look-match-end-two-sets-a.jpg**

![twitch/look-match-end-two-sets-a.jpg](twitch/look-match-end-two-sets-a.jpg)

**twitch/look-match-end-two-sets-b.jpg**

![twitch/look-match-end-two-sets-b.jpg](twitch/look-match-end-two-sets-b.jpg)

**twitch/look-next-a.jpg**

![twitch/look-next-a.jpg](twitch/look-next-a.jpg)

**twitch/look-next-b.jpg**

![twitch/look-next-b.jpg](twitch/look-next-b.jpg)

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

**twitch/stream-1-sheet-6.jpg**

![twitch/stream-1-sheet-6.jpg](twitch/stream-1-sheet-6.jpg)

**twitch/stream-1-sheet-7.jpg**

![twitch/stream-1-sheet-7.jpg](twitch/stream-1-sheet-7.jpg)

**pictures/01-home-no-camera.jpg**

![pictures/01-home-no-camera.jpg](pictures/01-home-no-camera.jpg)

**pictures/02-home-camera-on.jpg**

![pictures/02-home-camera-on.jpg](pictures/02-home-camera-on.jpg)

**pictures/05-live-court.jpg**

![pictures/05-live-court.jpg](pictures/05-live-court.jpg)

**pictures/19b-match-list.jpg**

![pictures/19b-match-list.jpg](pictures/19b-match-list.jpg)

**pictures/20-ended.jpg**

![pictures/20-ended.jpg](pictures/20-ended.jpg)

**pictures/mac-desktop-at-end.jpg**

![pictures/mac-desktop-at-end.jpg](pictures/mac-desktop-at-end.jpg)

**pictures/mac-desktop-at-start.jpg**

![pictures/mac-desktop-at-start.jpg](pictures/mac-desktop-at-start.jpg)
