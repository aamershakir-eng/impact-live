# Test results, arm64

```
Impact Live, test in the iPad simulator
machine:       arm64, macOS 26.7.3, run 88, commit f91b894
finished:      2027-01-01 04:45 UTC
job:           failure
test reached:  9 of 9 steps were tried

Steps of the job (success, failure, skipped):
  success    ready
  success    app
  success    inside
  success    tools
  failure    play
  success    look

Exit codes:
look 0

Part long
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
from the GoPro to the viewer it takes 0.5 s at first and 3.7 s in the last 5 minutes
```

## What Twitch got
```
twitch-1.flv: 50.4 MB
Duration: 00:12:34.16, start: 0.000000, bitrate: 534 kb/s
Stream #0:0: Video: h264 (Main), yuv420p(tv, bt709, progressive), 854x480 [SAR 1:1 DAR 427:240], 512 kb/s, 30 fps, 30 tbr, 1k tbn, start 0.699000
Stream #0:1: Audio: aac (LC), 48000 Hz, stereo, fltp, 65 kb/s
pieces older than live (replays): 30
   0:35.6 to 0:36.8: REPLAY from 1.8 s before live, camera clock 0:56.2 to 0:57.6
   0:41.5 to 0:50.6: REPLAY from 1.4 s before live, camera clock 1:02.6 to 1:11.7
   1:18.9 to 1:22.1: REPLAY from 2.8 s before live, camera clock 1:38.5 to 1:41.8
   1:30.8 to 1:38.9: REPLAY from 2.9 s before live, camera clock 1:50.5 to 1:58.6
   1:39.0 to 1:45.5: REPLAY from 2.1 s before live, camera clock 1:59.5 to 2:06.0
   1:45.8 to 1:47.0: REPLAY from 8.2 s before live, camera clock 2:00.2 to 2:01.3
   1:47.1 to 1:50.6: REPLAY from 8.3 s before live, camera clock 2:01.3 to 2:04.8
   1:51.5 to 1:59.0: REPLAY from 2.1 s before live, camera clock 2:12.0 to 2:19.5
   1:59.1 to 2:11.0: REPLAY from 1.1 s before live, camera clock 2:20.6 to 2:32.4
   2:15.5 to 2:16.9: REPLAY from 1.6 s before live, camera clock 2:36.4 to 2:37.9
   2:32.3 to 2:39.5: REPLAY from 1.2 s before live, camera clock 2:53.8 to 3:00.9
   2:41.1 to 2:46.1: REPLAY from 2.7 s before live, camera clock 3:01.0 to 3:06.0
   2:55.2 to 3:00.0: REPLAY from 2.7 s before live, camera clock 3:15.1 to 3:19.9
   3:11.8 to 3:19.9: REPLAY from 2.7 s before live, camera clock 3:31.7 to 3:39.8
   3:20.0 to 3:31.7: REPLAY from 1.7 s before live, camera clock 3:40.9 to 3:52.5
   4:11.2 to 4:12.8: REPLAY from 153.7 s before live, camera clock 2:00.2 to 2:01.7
   4:13.1 to 4:15.9: REPLAY from 153.9 s before live, camera clock 2:01.8 to 2:04.6
   4:34.3 to 4:35.8: REPLAY from 10.8 s before live, camera clock 4:45.8 to 4:47.5
   4:48.6 to 4:50.3: REPLAY from 11.8 s before live, camera clock 4:59.2 to 5:01.1
   4:52.9 to 4:54.0: REPLAY from 11.5 s before live, camera clock 5:03.7 to 5:05.1
   5:03.5 to 5:12.4: REPLAY from 13.3 s before live, camera clock 5:12.7 to 5:21.7
   5:37.4 to 5:42.2: REPLAY from 13.2 s before live, camera clock 5:46.6 to 5:51.5
   5:42.3 to 5:59.0: REPLAY from 12.7 s before live, camera clock 5:52.2 to 6:08.9
   6:08.7 to 6:12.4: REPLAY from 27.2 s before live, camera clock 6:04.0 to 6:07.7
   8:27.1 to 8:28.2: REPLAY from 203.4 s before live, camera clock 5:26.1 to 5:27.4
   8:45.6 to 8:47.0: REPLAY from 202.5 s before live, camera clock 5:45.5 to 5:47.1
   8:50.2 to 8:51.5: REPLAY from 204.0 s before live, camera clock 5:48.6 to 5:50.1
   9:02.3 to 9:03.5: REPLAY from 205.8 s before live, camera clock 5:59.0 to 6:00.3
   9:04.8 to 9:06.0: REPLAY from 205.7 s before live, camera clock 6:01.6 to 6:02.9
   12:22.6 to 12:24.0: REPLAY from 26.8 s before live, camera clock 4:18.2 to 4:19.8
BOOM tone (1000 Hz): 0:25.0 to 0:26.6 at -18 dB
iPad microphone (300 Hz, only while it is chosen): 0:25.0 to 0:26.5 at -47 dB; 2:20.0 to 2:24.2 at -34 dB; 4:56.4 to 5:15.2 at -34 dB; 6:25.2 to 6:49.7 at -34 dB; 8:22.4 to 9:00.2 at -34 dB
sound of the fans' phone (1700 Hz, only while it is chosen): 0:25.1 to 0:26.5 at -49 dB
GoPro sound (600 Hz, only while court sound is on): never
court sound around BOOM: nothing to compare
volumedetect 0:24.0 to 0:27.6: mean_volume: -20.9 dB, max_volume: -11.2 dB
picture standing still for 0.3 s or more: 79 times, 84.7 s in all: 1:15.8 (0.4 s), 1:16.2 (0.3 s), 1:16.5 (0.3 s), 1:16.8 (0.3 s), 2:39.6 (1.5 s), 3:00.2 (3.3 s), 3:03.4 (4.0 s), 3:07.4 (4.5 s), 3:35.1 (0.3 s), 3:35.4 (0.8 s), 3:36.5 (0.6 s), 3:41.8 (0.5 s), 3:42.8 (0.4 s), 3:45.3 (0.3 s), 3:47.5 (0.3 s), 3:52.3 (0.3 s), 3:53.4 (0.3 s), 4:00.0 (0.5 s), 4:16.4 (0.3 s), 4:17.2 (0.3 s), 4:17.6 (0.7 s), 4:21.6 (0.3 s), 4:38.1 (0.6 s), 4:38.8 (0.8 s), 4:43.2 (0.3 s), 5:34.4 (0.4 s), 5:34.8 (0.4 s), 5:35.2 (0.3 s), 5:35.6 (0.3 s), 5:35.9 (0.3 s), 6:13.1 (1.7 s), 6:14.8 (6.0 s), 7:00.3 (0.4 s), 7:00.6 (0.3 s), 7:01.0 (0.3 s), 8:02.5 (22.8 s), 8:48.4 (0.3 s), 8:48.7 (0.4 s), 8:49.8 (0.4 s), 8:53.6 (0.4 s), 8:59.7 (0.7 s), 9:00.6 (0.3 s), 9:01.0 (0.3 s), 9:56.1 (0.6 s), 9:56.7 (0.3 s), 9:57.3 (0.8 s), 10:35.9 (0.5 s), 10:36.4 (0.4 s), 10:36.9 (0.4 s), 10:37.3 (0.4 s), 10:37.6 (0.3 s), 10:38.0 (0.3 s), 11:05.9 (0.4 s), 11:07.7 (0.5 s), 11:08.2 (0.4 s), 11:08.6 (0.4 s), 11:09.2 (0.5 s), 11:17.3 (0.3 s), 11:37.5 (0.3 s), 11:42.2 (0.4 s)
volumedetect whole stream: mean_volume: -40.3 dB, max_volume: -11.2 dB

twitch-2.flv: 51.9 MB
Duration: 00:11:18.42, start: 0.000000, bitrate: 612 kb/s
Stream #0:0: Video: h264 (Main), yuv420p(tv, bt709, progressive), 854x480 [SAR 1:1 DAR 427:240], 512 kb/s, 30 fps, 30 tbr, 1k tbn
Stream #0:1: Audio: aac (LC), 48000 Hz, stereo, fltp, 65 kb/s
pieces older than live (replays): 20
   0:02.4 to 0:29.6: REPLAY from 20.1 s before live, camera clock 4:47.1 to 5:14.3
   0:30.4 to 0:31.7: REPLAY from 33.7 s before live, camera clock 5:01.5 to 5:02.8
   0:33.2 to 0:35.9: REPLAY from 34.7 s before live, camera clock 5:03.3 to 5:06.0
   0:37.6 to 0:43.7: REPLAY from 35.5 s before live, camera clock 5:06.9 to 5:13.0
   0:44.4 to 0:56.7: REPLAY from 19.1 s before live, camera clock 5:30.1 to 5:42.4
   0:57.0 to 0:59.7: REPLAY from 26.1 s before live, camera clock 5:35.6 to 5:38.4
   1:00.4 to 1:02.7: REPLAY from 26.2 s before live, camera clock 5:38.9 to 5:41.3
   1:03.4 to 1:20.5: REPLAY from 18.3 s before live, camera clock 5:49.8 to 6:06.9
   1:23.3 to 1:25.5: REPLAY from 27.2 s before live, camera clock 6:00.9 to 6:03.0
   1:25.8 to 1:29.6: REPLAY from 27.4 s before live, camera clock 6:03.2 to 6:06.9
   1:31.8 to 1:40.6: REPLAY from 17.5 s before live, camera clock 6:19.0 to 6:27.9
   1:40.7 to 1:52.8: REPLAY from 16.0 s before live, camera clock 6:29.5 to 6:41.6
   4:02.6 to 4:11.5: REPLAY from 245.7 s before live, camera clock 5:01.7 to 5:10.5
   4:29.1 to 4:30.4: REPLAY from 108.8 s before live, camera clock 7:44.9 to 7:46.3
   4:41.2 to 4:44.5: REPLAY from 110.5 s before live, camera clock 7:55.5 to 7:58.8
   6:31.3 to 6:37.0: REPLAY from 8.2 s before live, camera clock 3:27.8 to 3:33.6
   8:59.7 to 9:28.8: REPLAY from 6.8 s before live, camera clock 5:57.7 to 6:26.7
   9:51.6 to 9:52.7: REPLAY from 113.2 s before live, camera clock 5:03.1 to 5:04.3
   9:54.3 to 10:01.1: REPLAY from 113.7 s before live, camera clock 5:05.3 to 5:12.1
   10:21.0 to 10:27.3: REPLAY from 4.1 s before live, camera clock 7:21.7 to 7:28.0
BOOM tone (1000 Hz): 4:13.1 to 4:14.6 at -18 dB
iPad microphone (300 Hz, only while it is chosen): 4:13.1 to 4:14.6 at -47 dB; 7:33.2 to 8:11.2 at -34 dB; 9:47.0 to 10:18.6 at -34 dB
sound of the fans' phone (1700 Hz, only while it is chosen): 4:13.5 to 4:14.6 at -49 dB
GoPro sound (600 Hz, only while court sound is on): never
court sound around BOOM: nothing to compare
volumedetect 4:12.1 to 4:15.6: mean_volume: -91.0 dB, max_volume: -91.0 dB
picture standing still for 0.3 s or more: 29 times, 45.7 s in all: 0:00.1 (1.9 s), 0:02.0 (0.5 s), 2:53.9 (1.1 s), 2:55.0 (0.9 s), 2:55.9 (2.8 s), 3:40.4 (5.6 s), 5:00.9 (0.3 s), 5:21.6 (1.8 s), 5:23.4 (0.7 s), 5:24.1 (4.5 s), 5:28.6 (3.0 s), 6:44.9 (1.9 s), 6:46.9 (1.0 s), 6:47.9 (3.6 s), 6:51.4 (2.4 s), 7:36.3 (0.3 s), 8:25.5 (0.6 s), 8:26.0 (0.5 s), 8:26.6 (0.5 s), 8:27.1 (0.5 s), 8:27.6 (0.5 s), 8:28.1 (0.4 s), 8:28.5 (0.4 s), 8:28.8 (0.3 s), 8:29.2 (0.3 s), 10:03.6 (0.3 s), 10:11.9 (1.8 s), 10:13.7 (2.8 s), 10:16.5 (4.5 s)
volumedetect whole stream: mean_volume: -40.5 dB, max_volume: -11.2 dB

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

**twitch/stream-1-sheet-17.jpg**

![twitch/stream-1-sheet-17.jpg](twitch/stream-1-sheet-17.jpg)

**twitch/stream-1-sheet-18.jpg**

![twitch/stream-1-sheet-18.jpg](twitch/stream-1-sheet-18.jpg)

**twitch/stream-1-sheet-19.jpg**

![twitch/stream-1-sheet-19.jpg](twitch/stream-1-sheet-19.jpg)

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

**twitch/stream-2-sheet-1.jpg**

![twitch/stream-2-sheet-1.jpg](twitch/stream-2-sheet-1.jpg)

**twitch/stream-2-sheet-10.jpg**

![twitch/stream-2-sheet-10.jpg](twitch/stream-2-sheet-10.jpg)

**twitch/stream-2-sheet-11.jpg**

![twitch/stream-2-sheet-11.jpg](twitch/stream-2-sheet-11.jpg)

**twitch/stream-2-sheet-12.jpg**

![twitch/stream-2-sheet-12.jpg](twitch/stream-2-sheet-12.jpg)

**twitch/stream-2-sheet-13.jpg**

![twitch/stream-2-sheet-13.jpg](twitch/stream-2-sheet-13.jpg)

**twitch/stream-2-sheet-14.jpg**

![twitch/stream-2-sheet-14.jpg](twitch/stream-2-sheet-14.jpg)

**twitch/stream-2-sheet-15.jpg**

![twitch/stream-2-sheet-15.jpg](twitch/stream-2-sheet-15.jpg)

**twitch/stream-2-sheet-16.jpg**

![twitch/stream-2-sheet-16.jpg](twitch/stream-2-sheet-16.jpg)

**twitch/stream-2-sheet-17.jpg**

![twitch/stream-2-sheet-17.jpg](twitch/stream-2-sheet-17.jpg)

**twitch/stream-2-sheet-2.jpg**

![twitch/stream-2-sheet-2.jpg](twitch/stream-2-sheet-2.jpg)

**twitch/stream-2-sheet-3.jpg**

![twitch/stream-2-sheet-3.jpg](twitch/stream-2-sheet-3.jpg)

**twitch/stream-2-sheet-4.jpg**

![twitch/stream-2-sheet-4.jpg](twitch/stream-2-sheet-4.jpg)

**twitch/stream-2-sheet-5.jpg**

![twitch/stream-2-sheet-5.jpg](twitch/stream-2-sheet-5.jpg)

**twitch/stream-2-sheet-6.jpg**

![twitch/stream-2-sheet-6.jpg](twitch/stream-2-sheet-6.jpg)

**twitch/stream-2-sheet-7.jpg**

![twitch/stream-2-sheet-7.jpg](twitch/stream-2-sheet-7.jpg)

**twitch/stream-2-sheet-8.jpg**

![twitch/stream-2-sheet-8.jpg](twitch/stream-2-sheet-8.jpg)

**twitch/stream-2-sheet-9.jpg**

![twitch/stream-2-sheet-9.jpg](twitch/stream-2-sheet-9.jpg)

**pictures/01-home-no-camera.jpg**

![pictures/01-home-no-camera.jpg](pictures/01-home-no-camera.jpg)

**pictures/02-home-camera-on.jpg**

![pictures/02-home-camera-on.jpg](pictures/02-home-camera-on.jpg)

**pictures/20-ended.jpg**

![pictures/20-ended.jpg](pictures/20-ended.jpg)

**pictures/mac-desktop-at-end.jpg**

![pictures/mac-desktop-at-end.jpg](pictures/mac-desktop-at-end.jpg)

**pictures/mac-desktop-at-start.jpg**

![pictures/mac-desktop-at-start.jpg](pictures/mac-desktop-at-start.jpg)
