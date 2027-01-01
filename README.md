# Test results, arm64

```
Impact Live, test in the iPad simulator
machine:       arm64, macOS 26.7.3, run 88, commit f91b894
finished:      2027-01-01 04:33 UTC
job:           success
test reached:  14 of 14 steps were tried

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
-rw-r--r--  1 runner  staff   212878 Jan  1 04:22 control.html
-rw-r--r--  1 runner  staff    14377 Jan  1 04:22 fan-frame.png
-rw-r--r--  1 runner  staff    15653 Jan  1 04:22 fan-sign.png
-rw-r--r--  1 runner  staff   104081 Jan  1 04:22 friend.html
-rw-r--r--  1 runner  staff    12179 Jan  1 04:22 label-fans-big.png
-rw-r--r--  1 runner  staff     5212 Jan  1 04:22 label-fans.png
-rw-r--r--  1 runner  staff    13307 Jan  1 04:22 label-interview.png
-rw-r--r--  1 runner  staff     3136 Jan  1 04:22 label-live.png
-rw-r--r--  1 runner  staff    25230 Jan  1 04:22 overlay.html
-rw-r--r--  1 runner  staff  1463589 Jan  1 04:22 Replay-short-in.mp4
-rw-r--r--  1 runner  staff  1212404 Jan  1 04:22 Replay-short-out.mp4
-rw-r--r--  1 runner  staff   857389 Jan  1 04:22 scoreboard.html
-rw-r--r--  1 runner  staff  2829651 Jan  1 04:22 screens.html
-rw-r--r--  1 runner  staff     7022 Jan  1 04:22 tag-fans.png
-rw-r--r--  1 runner  staff     8299 Jan  1 04:22 tag-interview.png
-rw-r--r--  1 runner  staff     4706 Jan  1 04:22 tag-live.png
-rw-r--r--  1 runner  staff    26174 Jan  1 04:22 two-bg.jpg

Problems the test saw:
none
```

## What Twitch got
```
twitch-1.flv: 22.5 MB
Duration: 00:03:12.64, start: 0.000000, bitrate: 934 kb/s
Stream #0:0: Video: h264 (Main), yuv420p(tv, bt709, progressive), 854x480 [SAR 1:1 DAR 427:240], 512 kb/s, 30 fps, 30 tbr, 1k tbn
Stream #0:1: Audio: aac (LC), 48000 Hz, stereo, fltp, 65 kb/s
pieces older than live (replays): 5
   1:17.8 to 1:32.5: REPLAY from 1.1 s before live, camera clock 1:41.8 to 1:56.4
   1:53.0 to 1:55.2: REPLAY from 84.0 s before live, camera clock 0:54.1 to 0:56.3
   2:39.2 to 2:52.3: REPLAY from 5.4 s before live, camera clock 2:58.9 to 3:12.0
   2:59.7 to 3:01.0: REPLAY from 5.4 s before live, camera clock 3:19.3 to 3:20.6
   3:03.3 to 3:12.2: REPLAY from 5.4 s before live, camera clock 3:22.9 to 3:31.8
BOOM tone (1000 Hz): 0:33.3 to 0:34.8 at -18 dB; 2:45.3 to 2:46.9 at -18 dB
iPad microphone (300 Hz, must never be there): 0:33.3 to 0:34.8 at -47 dB; 2:45.4 to 2:46.9 at -47 dB
sound of the fans' phone (1700 Hz, must never be there): 0:33.7 to 0:34.7 at -49 dB; 2:45.5 to 2:46.8 at -49 dB
GoPro sound (600 Hz, only while court sound is on): never
court sound around BOOM: nothing to compare
volumedetect 0:32.3 to 0:35.8: mean_volume: -21.7 dB, max_volume: -11.2 dB
volumedetect 2:44.3 to 2:47.9: mean_volume: -91.0 dB, max_volume: -91.0 dB
picture standing still for 0.3 s or more: 17 times, 25.7 s in all: 0:00.3 (1.0 s), 0:01.3 (0.7 s), 0:02.0 (2.0 s), 0:04.0 (2.3 s), 1:16.9 (0.6 s), 2:02.1 (0.6 s), 2:02.9 (0.3 s), 2:03.2 (0.7 s), 2:03.9 (1.2 s), 2:07.0 (1.8 s), 2:08.9 (0.4 s), 2:09.4 (0.3 s), 2:16.6 (1.8 s), 2:18.5 (3.7 s), 2:22.2 (7.0 s), 2:37.1 (0.3 s), 2:38.4 (0.9 s)
volumedetect whole stream: mean_volume: -35.9 dB, max_volume: -11.2 dB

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

**pictures/06-zoom-back.jpg**

![pictures/06-zoom-back.jpg](pictures/06-zoom-back.jpg)

**pictures/06-zoom.jpg**

![pictures/06-zoom.jpg](pictures/06-zoom.jpg)

**pictures/09-BOOM-1-just-tapped.jpg**

![pictures/09-BOOM-1-just-tapped.jpg](pictures/09-BOOM-1-just-tapped.jpg)

**pictures/09-BOOM-3-replay.jpg**

![pictures/09-BOOM-3-replay.jpg](pictures/09-BOOM-3-replay.jpg)

**pictures/18e2-match-end-two-sets.jpg**

![pictures/18e2-match-end-two-sets.jpg](pictures/18e2-match-end-two-sets.jpg)

**pictures/18f2-share-while-live.jpg**

![pictures/18f2-share-while-live.jpg](pictures/18f2-share-while-live.jpg)

**pictures/18g-link.jpg**

![pictures/18g-link.jpg](pictures/18g-link.jpg)

**pictures/19b-match-list.jpg**

![pictures/19b-match-list.jpg](pictures/19b-match-list.jpg)

**pictures/19c-next.jpg**

![pictures/19c-next.jpg](pictures/19c-next.jpg)

**pictures/19d-next-countdown.jpg**

![pictures/19d-next-countdown.jpg](pictures/19d-next-countdown.jpg)

**pictures/20-ended.jpg**

![pictures/20-ended.jpg](pictures/20-ended.jpg)

**pictures/mac-desktop-at-end.jpg**

![pictures/mac-desktop-at-end.jpg](pictures/mac-desktop-at-end.jpg)

**pictures/mac-desktop-at-start.jpg**

![pictures/mac-desktop-at-start.jpg](pictures/mac-desktop-at-start.jpg)
