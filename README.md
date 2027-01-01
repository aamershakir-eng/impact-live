# Test results, arm64

```
Impact Live, test in the iPad simulator
machine:       arm64, macOS 26.7.3, run 88, commit f91b894
finished:      2027-01-01 04:28 UTC
job:           failure
test reached:  15 of 15 steps were tried

Steps of the job (success, failure, skipped):
  success    ready
  success    app
  success    inside
  success    tools
  failure    play
  success    look

Exit codes:
look 0

Part fans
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
-rw-r--r--  1 runner  staff   212878 Jan  1 04:09 control.html
-rw-r--r--  1 runner  staff    14377 Jan  1 04:09 fan-frame.png
-rw-r--r--  1 runner  staff    15653 Jan  1 04:09 fan-sign.png
-rw-r--r--  1 runner  staff   104081 Jan  1 04:09 friend.html
-rw-r--r--  1 runner  staff    12179 Jan  1 04:09 label-fans-big.png
-rw-r--r--  1 runner  staff     5212 Jan  1 04:09 label-fans.png
-rw-r--r--  1 runner  staff    13307 Jan  1 04:09 label-interview.png
-rw-r--r--  1 runner  staff     3136 Jan  1 04:09 label-live.png
-rw-r--r--  1 runner  staff    25230 Jan  1 04:09 overlay.html
-rw-r--r--  1 runner  staff  1463589 Jan  1 04:09 Replay-short-in.mp4
-rw-r--r--  1 runner  staff  1212404 Jan  1 04:09 Replay-short-out.mp4
-rw-r--r--  1 runner  staff   857389 Jan  1 04:09 scoreboard.html
-rw-r--r--  1 runner  staff  2829651 Jan  1 04:09 screens.html
-rw-r--r--  1 runner  staff     7022 Jan  1 04:09 tag-fans.png
-rw-r--r--  1 runner  staff     8299 Jan  1 04:09 tag-interview.png
-rw-r--r--  1 runner  staff     4706 Jan  1 04:09 tag-live.png
-rw-r--r--  1 runner  staff    26174 Jan  1 04:09 two-bg.jpg

Problems the test saw:
viewers do not see it: The visit before a new BOOM: viewers see the fans, in 30 s
```

## What Twitch got
```
twitch-1.flv: 62.4 MB
Duration: 00:10:40.53, start: 0.000000, bitrate: 779 kb/s
Stream #0:0: Video: h264 (Main), yuv420p(tv, bt709, progressive), 854x480 [SAR 1:1 DAR 427:240], 512 kb/s, 30 fps, 30 tbr, 1k tbn
Stream #0:1: Audio: aac (LC), 48000 Hz, stereo, fltp, 65 kb/s
pieces older than live (replays): 15
   2:12.2 to 2:13.8: REPLAY from 2.3 s before live, camera clock 2:31.9 to 2:33.6
   2:22.7 to 2:24.0: REPLAY from 1.8 s before live, camera clock 2:42.6 to 2:44.3
   2:40.2 to 3:00.7: REPLAY from 3.6 s before live, camera clock 2:58.4 to 3:19.2
   3:15.5 to 3:16.9: REPLAY from 6.5 s before live, camera clock 3:30.8 to 3:32.5
   3:25.7 to 3:26.9: REPLAY from 6.0 s before live, camera clock 3:41.6 to 3:42.9
   3:44.6 to 3:59.2: REPLAY from 7.7 s before live, camera clock 3:59.0 to 4:13.6
   4:39.2 to 4:53.3: REPLAY from 5.9 s before live, camera clock 4:55.3 to 5:09.4
   5:06.6 to 5:19.3: REPLAY from 4.7 s before live, camera clock 5:23.9 to 5:36.6
   5:19.4 to 5:22.9: REPLAY from 4.0 s before live, camera clock 5:37.5 to 5:41.0
   5:39.6 to 5:48.3: REPLAY from 2.9 s before live, camera clock 5:58.8 to 6:07.4
   6:03.7 to 6:19.9: REPLAY from 1.9 s before live, camera clock 6:23.8 to 6:40.0
   6:20.0 to 6:34.6: REPLAY from 1.1 s before live, camera clock 6:41.0 to 6:55.6
   7:27.2 to 7:28.4: REPLAY from 0.9 s before live, camera clock 7:48.4 to 7:49.5
   8:11.8 to 8:41.4: REPLAY from 1.5 s before live, camera clock 0:32.1 to 1:01.9
   10:33.9 to 10:36.3: REPLAY from 127.4 s before live, camera clock 0:48.6 to 0:51.0
BOOM tone (1000 Hz): never
iPad microphone (300 Hz, only while it is chosen): 1:35.8 to 1:35.9 at -53 dB; 1:36.8 to 1:36.9 at -51 dB; 1:39.8 to 1:39.9 at -54 dB; 1:41.8 to 1:42.0 at -50 dB; 1:44.8 to 1:44.9 at -51 dB; 1:46.9 to 1:47.0 at -53 dB; 1:48.0 to 1:48.1 at -49 dB; 1:51.0 to 1:51.1 at -48 dB; 1:51.6 to 1:51.7 at -53 dB; 1:52.2 to 1:52.3 at -55 dB; 1:53.0 to 1:53.1 at -54 dB; 1:55.5 to 1:55.7 at -53 dB; 1:56.4 to 1:56.5 at -55 dB; 1:57.3 to 1:57.4 at -49 dB; 1:58.1 to 1:58.3 at -47 dB; 1:58.9 to 1:59.0 at -54 dB; 8:42.0 to 8:42.1 at -52 dB; 8:44.8 to 8:44.9 at -51 dB
sound of the fans' phone (1700 Hz, only while it is chosen): 8:39.4 to 8:42.1 at -10 dB; 8:44.8 to 8:46.1 at -10 dB
GoPro sound (600 Hz, only while court sound is on): 1:35.7 to 1:35.9 at -15 dB; 1:36.7 to 1:36.9 at -15 dB; 1:37.7 to 1:37.9 at -15 dB; 1:38.7 to 1:38.9 at -15 dB; 1:39.7 to 1:39.9 at -15 dB; 1:40.7 to 1:40.9 at -15 dB; 1:41.7 to 1:41.9 at -15 dB; 1:42.7 to 1:42.9 at -15 dB; 1:43.7 to 1:43.9 at -15 dB; 1:44.7 to 1:44.9 at -15 dB; 1:45.7 to 1:45.9 at -14 dB; 1:46.9 to 1:47.1 at -33 dB; 1:47.5 to 1:47.6 at -28 dB; 1:48.0 to 1:48.1 at -25 dB; 1:48.6 to 1:48.7 at -28 dB; 1:49.9 to 1:50.0 at -34 dB; 1:50.4 to 1:50.6 at -32 dB; 1:51.0 to 1:51.2 at -31 dB; 1:51.6 to 1:51.8 at -40 dB; 1:52.2 to 1:52.3 at -27 dB; 1:52.9 to 1:53.1 at -24 dB; 1:54.0 to 1:54.1 at -37 dB; 1:54.7 to 1:54.8 at -27 dB; 1:55.5 to 1:55.7 at -31 dB; 1:56.4 to 1:56.6 at -29 dB; 1:57.2 to 1:57.4 at -29 dB; 1:58.1 to 1:58.3 at -24 dB; 1:58.9 to 1:59.1 at -28 dB
court sound around BOOM: nothing to compare
picture standing still for 0.3 s or more: 32 times, 38.6 s in all: 0:00.2 (0.7 s), 0:00.9 (1.1 s), 0:02.0 (2.0 s), 0:04.0 (1.8 s), 0:49.3 (0.3 s), 1:00.1 (0.5 s), 1:16.6 (1.2 s), 1:36.7 (0.3 s), 2:00.9 (0.4 s), 2:07.1 (0.7 s), 2:07.9 (0.6 s), 2:17.7 (0.3 s), 2:19.9 (0.6 s), 2:37.5 (2.7 s), 3:02.7 (0.5 s), 3:08.7 (0.7 s), 3:09.3 (0.5 s), 3:20.1 (0.3 s), 3:34.1 (0.4 s), 3:39.2 (1.0 s), 5:05.0 (1.1 s), 5:35.4 (1.8 s), 5:37.2 (2.5 s), 6:35.3 (2.0 s), 6:37.3 (10.8 s), 7:21.7 (0.5 s), 7:22.2 (1.0 s), 7:25.4 (0.3 s), 7:49.8 (0.3 s), 7:55.0 (1.1 s), 8:01.2 (0.3 s), 10:37.6 (0.4 s)
volumedetect whole stream: mean_volume: -31.4 dB, max_volume: -4.3 dB

```
- [twitch/stream-1.mp4](twitch/stream-1.mp4)
- [twitch/stream-1-what-was-on-air.txt](twitch/stream-1-what-was-on-air.txt)
- [steps.txt](steps.txt)

## Pictures

**twitch/stream-1-graph.png**

![twitch/stream-1-graph.png](twitch/stream-1-graph.png)

**twitch/stream-1-sheet-1.jpg**

![twitch/stream-1-sheet-1.jpg](twitch/stream-1-sheet-1.jpg)

**twitch/stream-1-sheet-10.jpg**

![twitch/stream-1-sheet-10.jpg](twitch/stream-1-sheet-10.jpg)

**twitch/stream-1-sheet-11.jpg**

![twitch/stream-1-sheet-11.jpg](twitch/stream-1-sheet-11.jpg)

**twitch/stream-1-sheet-12.jpg**

![twitch/stream-1-sheet-12.jpg](twitch/stream-1-sheet-12.jpg)

**twitch/stream-1-sheet-13.jpg**

![twitch/stream-1-sheet-13.jpg](twitch/stream-1-sheet-13.jpg)

**twitch/stream-1-sheet-14.jpg**

![twitch/stream-1-sheet-14.jpg](twitch/stream-1-sheet-14.jpg)

**twitch/stream-1-sheet-15.jpg**

![twitch/stream-1-sheet-15.jpg](twitch/stream-1-sheet-15.jpg)

**twitch/stream-1-sheet-16.jpg**

![twitch/stream-1-sheet-16.jpg](twitch/stream-1-sheet-16.jpg)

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

**twitch/stream-1-sheet-8.jpg**

![twitch/stream-1-sheet-8.jpg](twitch/stream-1-sheet-8.jpg)

**twitch/stream-1-sheet-9.jpg**

![twitch/stream-1-sheet-9.jpg](twitch/stream-1-sheet-9.jpg)

**pictures/01-home-no-camera.jpg**

![pictures/01-home-no-camera.jpg](pictures/01-home-no-camera.jpg)

**pictures/02-home-camera-on.jpg**

![pictures/02-home-camera-on.jpg](pictures/02-home-camera-on.jpg)

**pictures/04-live-soon.jpg**

![pictures/04-live-soon.jpg](pictures/04-live-soon.jpg)

**pictures/20-ended.jpg**

![pictures/20-ended.jpg](pictures/20-ended.jpg)

**pictures/f1-ready-with-phone.jpg**

![pictures/f1-ready-with-phone.jpg](pictures/f1-ready-with-phone.jpg)

**pictures/f1-ready-without-gopro.jpg**

![pictures/f1-ready-without-gopro.jpg](pictures/f1-ready-without-gopro.jpg)

**pictures/f3-back.jpg**

![pictures/f3-back.jpg](pictures/f3-back.jpg)

**pictures/f3-fans-after-boom.jpg**

![pictures/f3-fans-after-boom.jpg](pictures/f3-fans-after-boom.jpg)

**pictures/f5-fans-in-the-time-out.jpg**

![pictures/f5-fans-in-the-time-out.jpg](pictures/f5-fans-in-the-time-out.jpg)

**pictures/f6-between-sets.jpg**

![pictures/f6-between-sets.jpg](pictures/f6-between-sets.jpg)

**pictures/f7-commentator.jpg**

![pictures/f7-commentator.jpg](pictures/f7-commentator.jpg)

**pictures/f7-interview-name.jpg**

![pictures/f7-interview-name.jpg](pictures/f7-interview-name.jpg)

**pictures/mac-desktop-at-end.jpg**

![pictures/mac-desktop-at-end.jpg](pictures/mac-desktop-at-end.jpg)

**pictures/mac-desktop-at-start.jpg**

![pictures/mac-desktop-at-start.jpg](pictures/mac-desktop-at-start.jpg)

**pictures/p02-phone-connected-buttons.jpg**

![pictures/p02-phone-connected-buttons.jpg](pictures/p02-phone-connected-buttons.jpg)

**pictures/PROBLEM-The-visit-before-a-new-BOOM-viewers-see-the-fans.jpg**

![pictures/PROBLEM-The-visit-before-a-new-BOOM-viewers-see-the-fans.jpg](pictures/PROBLEM-The-visit-before-a-new-BOOM-viewers-see-the-fans.jpg)

**pictures/s01-court.jpg**

![pictures/s01-court.jpg](pictures/s01-court.jpg)
