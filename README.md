# Test results, x86_64

```
Impact Live, test in the iPad simulator
machine:       x86_64, macOS 26.7.3, run 69, commit 2e61423
finished:      2026-12-31 19:38 UTC
job:           failure
test reached:  all 9 steps were tried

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
-rw-r--r--  1 runner  staff   185220 Dec 31 18:53 control.html
-rw-r--r--  1 runner  staff    89843 Dec 31 18:53 friend.html
-rw-r--r--  1 runner  staff    13307 Dec 31 18:53 label-interview.png
-rw-r--r--  1 runner  staff     3136 Dec 31 18:53 label-live.png
-rw-r--r--  1 runner  staff     8610 Dec 31 18:53 overlay.html
-rw-r--r--  1 runner  staff  1463589 Dec 31 18:53 Replay-short-in.mp4
-rw-r--r--  1 runner  staff  1212404 Dec 31 18:53 Replay-short-out.mp4
-rw-r--r--  1 runner  staff   845754 Dec 31 18:53 scoreboard.html
-rw-r--r--  1 runner  staff  2466761 Dec 31 18:53 screens.html

Problems the test saw:
the time-out replays stopped by themselves
```

## What Twitch got
```
twitch-1.flv: 60.9 MB
Duration: 00:13:55.31, start: 0.000000, bitrate: 583 kb/s
Stream #0:0: Video: h264 (Main), yuv420p(tv, bt709, progressive), 854x480 [SAR 1:1 DAR 427:240], 512 kb/s, 30 fps, 30 tbr, 1k tbn
Stream #0:1: Audio: aac (LC), 48000 Hz, stereo, fltp, 65 kb/s
pieces older than live (replays): 28
   0:29.5 to 0:31.3: REPLAY from 3.8 s before live, camera clock 0:44.1 to 0:46.0
   0:42.8 to 0:44.0: REPLAY from 3.6 s before live, camera clock 0:58.0 to 0:59.0
   0:49.8 to 0:52.3: REPLAY from 2.5 s before live, camera clock 1:05.6 to 1:08.4
   1:19.6 to 1:20.7: REPLAY from 5.3 s before live, camera clock 1:32.8 to 1:34.0
   1:26.2 to 1:28.0: REPLAY from 5.2 s before live, camera clock 1:39.4 to 1:41.3
   1:28.1 to 1:31.3: REPLAY from 5.2 s before live, camera clock 1:41.3 to 1:44.6
   1:31.4 to 1:42.8: REPLAY from 5.2 s before live, camera clock 1:44.6 to 1:56.1
   2:15.4 to 2:17.8: REPLAY from 2.9 s before live, camera clock 2:31.0 to 2:33.5
   2:20.6 to 2:23.4: REPLAY from 2.9 s before live, camera clock 2:36.2 to 2:39.0
   2:23.5 to 2:32.4: REPLAY from 2.3 s before live, camera clock 2:39.7 to 2:48.6
   2:41.4 to 2:43.9: REPLAY from 2.4 s before live, camera clock 2:57.6 to 3:00.1
   4:32.9 to 5:05.7: REPLAY from 6.5 s before live, camera clock 4:44.8 to 5:17.7
   5:06.3 to 5:09.2: REPLAY from 5.4 s before live, camera clock 5:19.4 to 5:22.4
   5:11.7 to 5:14.3: REPLAY from 5.3 s before live, camera clock 5:24.8 to 5:27.5
   5:20.7 to 5:24.1: REPLAY from 5.4 s before live, camera clock 5:33.8 to 5:37.3
   6:03.9 to 6:05.1: REPLAY from 5.4 s before live, camera clock 6:17.2 to 6:18.3
   6:06.6 to 6:07.8: REPLAY from 5.3 s before live, camera clock 6:19.4 to 6:21.0
   6:11.2 to 6:12.3: REPLAY from 6.5 s before live, camera clock 6:22.7 to 6:24.4
   6:16.2 to 6:17.3: REPLAY from 6.2 s before live, camera clock 6:28.4 to 6:29.6
   6:20.9 to 6:22.1: REPLAY from 6.0 s before live, camera clock 6:33.3 to 6:34.6
   6:23.4 to 6:24.6: REPLAY from 5.9 s before live, camera clock 6:35.9 to 6:37.3
   6:28.5 to 6:38.5: REPLAY from 7.4 s before live, camera clock 6:39.7 to 6:49.7
   7:05.6 to 7:06.8: REPLAY from 43.9 s before live, camera clock 6:40.2 to 6:41.5
   7:09.3 to 7:10.6: REPLAY from 0.9 s before live, camera clock 7:26.9 to 7:28.2
   7:14.4 to 7:16.3: REPLAY from 0.9 s before live, camera clock 7:32.0 to 7:34.0
   8:45.8 to 8:47.3: REPLAY from 3.3 s before live, camera clock 1:01.1 to 1:02.6
   8:48.5 to 8:50.5: REPLAY from 2.5 s before live, camera clock 1:04.3 to 1:06.6
   13:52.4 to 13:53.6: REPLAY from 12.2 s before live, camera clock 5:58.7 to 6:00.0
BOOM tone (1000 Hz): 0:33.2 to 0:34.7 at -18 dB
iPad microphone (300 Hz, must never be there): 0:33.2 to 0:34.7 at -47 dB; 4:10.3 to 4:42.2 at -34 dB; 7:50.7 to 8:22.7 at -34 dB
GoPro sound (600 Hz, only while court sound is on): never
court sound around BOOM: nothing to compare
volumedetect 0:32.2 to 0:35.7: mean_volume: -91.0 dB, max_volume: -91.0 dB
picture standing still for 0.3 s or more: 365 times, 221.3 s in all: 0:00.3 (0.3 s), 0:00.6 (1.2 s), 0:07.0 (0.3 s), 0:07.4 (0.4 s), 0:08.9 (0.5 s), 0:11.8 (0.3 s), 0:16.2 (1.0 s), 0:19.3 (0.5 s), 0:23.8 (0.5 s), 0:34.7 (0.4 s), 0:36.7 (0.3 s), 0:37.5 (0.4 s), 0:41.2 (0.3 s), 0:44.5 (0.4 s), 0:53.2 (0.3 s), 0:54.5 (0.7 s), 0:55.7 (0.4 s), 0:56.1 (0.3 s), 0:56.7 (0.7 s), 1:00.7 (0.4 s), 1:01.6 (1.5 s), 1:04.6 (0.3 s), 1:20.8 (0.3 s), 1:21.1 (0.3 s), 1:22.2 (0.3 s), 1:22.5 (0.3 s), 1:22.9 (0.4 s), 1:23.2 (0.3 s), 1:23.6 (0.3 s), 1:23.9 (0.3 s), 1:44.6 (0.3 s), 1:44.9 (0.3 s), 1:54.7 (0.3 s), 1:55.0 (0.4 s), 1:55.4 (0.5 s), 1:55.9 (0.5 s), 1:56.4 (0.5 s), 1:56.8 (0.5 s), 1:57.3 (0.5 s), 1:57.8 (0.5 s), 1:58.3 (0.5 s), 1:58.8 (0.5 s), 1:59.3 (0.6 s), 1:59.9 (0.7 s), 2:00.5 (0.7 s), 2:01.2 (0.6 s), 2:01.8 (0.5 s), 2:02.3 (0.5 s), 2:02.8 (0.5 s), 2:03.3 (0.5 s), 2:03.8 (0.4 s), 2:04.2 (0.4 s), 2:04.6 (0.4 s), 2:05.0 (0.3 s), 2:05.4 (0.3 s), 2:05.7 (0.3 s), 2:06.2 (0.3 s), 2:06.5 (0.3 s), 2:06.8 (0.3 s), 2:07.4 (0.3 s)
volumedetect whole stream: mean_volume: -40.8 dB, max_volume: -11.2 dB

twitch-2.flv: 51.0 MB
Duration: 00:10:12.86, start: 0.000000, bitrate: 665 kb/s
Stream #0:0: Video: h264 (Main), yuv420p(tv, bt709, progressive), 854x480 [SAR 1:1 DAR 427:240], 512 kb/s, 30 fps, 30 tbr, 1k tbn, start 0.200000
Stream #0:1: Audio: aac (LC), 48000 Hz, stereo, fltp, 65 kb/s
pieces older than live (replays): 10
   0:01.1 to 0:08.5: REPLAY from 14.4 s before live, camera clock 6:17.7 to 6:25.2
   0:13.3 to 0:18.2: REPLAY from 14.3 s before live, camera clock 6:29.9 to 6:34.9
   0:19.3 to 0:22.1: REPLAY from 14.3 s before live, camera clock 6:35.9 to 6:38.8
   2:59.1 to 3:00.3: REPLAY from 8.4 s before live, camera clock 1:21.4 to 1:22.9
   3:35.9 to 3:37.1: REPLAY from 12.7 s before live, camera clock 1:54.2 to 1:55.4
   3:39.5 to 3:40.8: REPLAY from 13.5 s before live, camera clock 1:57.0 to 1:58.3
   3:59.3 to 4:00.6: REPLAY from 16.2 s before live, camera clock 2:14.0 to 2:15.5
   4:04.8 to 4:05.9: REPLAY from 15.9 s before live, camera clock 2:19.8 to 2:21.0
   7:27.6 to 7:46.6: REPLAY from 0.8 s before live, camera clock 5:57.8 to 6:16.8
   8:50.1 to 9:07.9: REPLAY from 1.5 s before live, camera clock 7:19.6 to 7:37.4
BOOM tone (1000 Hz): 3:34.1 to 3:35.6 at -18 dB
iPad microphone (300 Hz, must never be there): 0:25.2 to 1:12.8 at -34 dB; 3:34.1 to 3:35.6 at -47 dB; 4:44.9 to 5:00.0 at -34 dB; 5:37.1 to 6:12.1 at -34 dB; 7:54.8 to 7:55.6 at -34 dB; 7:56.0 to 7:57.1 at -34 dB
GoPro sound (600 Hz, only while court sound is on): never
court sound around BOOM: nothing to compare
volumedetect 3:33.1 to 3:36.6: mean_volume: -91.0 dB, max_volume: -91.0 dB
picture standing still for 0.3 s or more: 144 times, 90.9 s in all: 1:28.1 (0.9 s), 1:29.0 (2.6 s), 1:31.8 (1.8 s), 1:33.6 (16.0 s), 2:25.5 (0.3 s), 2:26.5 (0.3 s), 2:28.8 (0.3 s), 2:29.8 (0.4 s), 2:31.4 (0.8 s), 2:32.2 (0.5 s), 2:32.7 (0.5 s), 2:33.1 (0.4 s), 2:33.6 (0.4 s), 2:34.0 (0.4 s), 2:34.3 (0.3 s), 2:34.7 (0.3 s), 2:35.0 (0.3 s), 2:35.3 (1.1 s), 2:36.6 (0.6 s), 2:38.0 (0.3 s), 2:38.8 (0.4 s), 2:39.6 (0.4 s), 2:42.1 (0.4 s), 2:42.7 (0.6 s), 2:43.4 (0.6 s), 2:45.9 (0.3 s), 2:55.4 (0.7 s), 2:56.2 (0.3 s), 3:03.1 (0.3 s), 3:05.1 (0.3 s), 3:07.2 (0.4 s), 3:09.4 (0.3 s), 3:11.0 (0.4 s), 3:14.6 (0.3 s), 3:17.8 (0.3 s), 3:18.2 (0.4 s), 3:19.2 (0.5 s), 3:20.2 (0.3 s), 3:26.8 (0.6 s), 3:28.1 (0.3 s), 3:35.2 (0.3 s), 3:35.6 (0.3 s), 3:37.2 (0.4 s), 3:38.3 (0.3 s), 3:39.2 (0.3 s), 3:41.3 (0.3 s), 3:42.5 (0.3 s), 3:43.2 (0.4 s), 3:45.5 (0.3 s), 3:46.1 (0.3 s), 3:47.2 (0.4 s), 3:49.2 (0.4 s), 3:54.2 (0.3 s), 3:55.7 (0.4 s), 3:57.2 (0.3 s), 4:07.1 (0.3 s), 4:07.7 (0.4 s), 4:11.2 (0.5 s), 4:14.2 (0.5 s), 4:15.2 (0.3 s)
volumedetect whole stream: mean_volume: -38.7 dB, max_volume: -12.8 dB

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

**twitch/stream-1-sheet-20.jpg**

![twitch/stream-1-sheet-20.jpg](twitch/stream-1-sheet-20.jpg)

**twitch/stream-1-sheet-21.jpg**

![twitch/stream-1-sheet-21.jpg](twitch/stream-1-sheet-21.jpg)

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
