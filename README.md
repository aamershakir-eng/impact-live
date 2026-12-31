# Test results, arm64

```
Impact Live, test in the iPad simulator
machine:       arm64, macOS 26.7.3, run 31, commit 8a6562a
finished:      2026-12-31 00:47 UTC
job:           failure
test reached:  all 33 steps were tried

Steps of the job (success, failure, skipped):
  success    ready
  success    app
  success    code
  success    metal
  success    packages
  success    download
  success    build
  success    inside
  success    tools
  failure    play
  success    look

Exit codes:
build 0
look 0

Build ended with 0 after 5 min
Files in ImpactWeb.bundle inside the built app:
    139958  control.html
      5202  overlay.html
    645286  scoreboard.html
   2150633  screens.html
     89559  friend.html
   1463589  Replay-short-in.mp4
   1212404  Replay-short-out.mp4

arm64

Tested with these web pages:
total 11176
-rw-r--r--  1 runner  staff   139958 Dec 31 00:23 control.html
-rw-r--r--  1 runner  staff    89559 Dec 31 00:23 friend.html
-rw-r--r--  1 runner  staff     5202 Dec 31 00:23 overlay.html
-rw-r--r--  1 runner  staff  1463589 Dec 31 00:23 Replay-short-in.mp4
-rw-r--r--  1 runner  staff  1212404 Dec 31 00:23 Replay-short-out.mp4
-rw-r--r--  1 runner  staff   645286 Dec 31 00:23 scoreboard.html
-rw-r--r--  1 runner  staff  2150633 Dec 31 00:23 screens.html

Problems the test saw:
tap share: NOT THERE
```

## What Twitch got
```
twitch-1.flv: 159.7 MB
Duration: 00:13:29.41, start: 0.000000, bitrate: 1578 kb/s
Stream #0:0: Video: h264 (Main), yuv420p(tv, bt709, progressive), 1280x720 [SAR 1:1 DAR 16:9], 3072 kb/s, 30 fps, 30 tbr, 1k tbn
Stream #0:1: Audio: aac (LC), 48000 Hz, stereo, fltp, 131 kb/s
pieces older than live (replays): 38
   0:50.8 to 0:53.5: REPLAY from 10.3 s before live, camera clock 1:08.1 to 1:10.8
   1:28.6 to 1:29.8: REPLAY from 11.4 s before live, camera clock 1:44.7 to 1:46.0
   1:29.9 to 1:34.2: REPLAY from 11.4 s before live, camera clock 1:46.0 to 1:50.4
   1:53.2 to 1:58.4: REPLAY from 10.6 s before live, camera clock 2:10.2 to 2:15.4
   1:59.0 to 2:16.0: REPLAY from 0.8 s before live, camera clock 2:25.8 to 2:42.8
   2:16.8 to 2:22.7: REPLAY from 11.5 s before live, camera clock 2:32.9 to 2:38.8
   2:23.2 to 2:34.2: REPLAY from 0.8 s before live, camera clock 2:50.0 to 3:01.0
   2:40.8 to 2:45.1: REPLAY from 11.7 s before live, camera clock 2:56.7 to 3:01.0
   2:45.2 to 2:46.7: REPLAY from 10.9 s before live, camera clock 3:01.9 to 3:03.4
   3:15.9 to 3:17.0: REPLAY from 1.0 s before live, camera clock 3:42.3 to 3:43.6
   3:17.7 to 3:19.3: REPLAY from 0.9 s before live, camera clock 3:44.3 to 3:46.0
   3:24.2 to 3:26.5: REPLAY from 16.2 s before live, camera clock 3:35.7 to 3:37.9
   3:31.7 to 3:33.1: REPLAY from 17.1 s before live, camera clock 3:42.1 to 3:43.6
   3:36.7 to 3:39.3: REPLAY from 1.3 s before live, camera clock 4:03.0 to 4:05.6
   3:40.1 to 3:41.9: REPLAY from 36.0 s before live, camera clock 3:31.8 to 3:33.5
   3:42.0 to 3:46.2: REPLAY from 35.9 s before live, camera clock 3:33.5 to 3:37.9
   3:51.4 to 3:52.9: REPLAY from 36.9 s before live, camera clock 3:41.9 to 3:43.6
   3:56.5 to 3:57.9: REPLAY from 1.4 s before live, camera clock 4:22.8 to 4:24.1
   5:45.6 to 5:47.7: REPLAY from 11.3 s before live, camera clock 6:02.0 to 6:04.0
   5:48.3 to 5:51.5: REPLAY from 11.3 s before live, camera clock 6:04.7 to 6:07.8
   6:42.3 to 6:48.2: REPLAY from 10.2 s before live, camera clock 6:59.7 to 7:05.6
   8:11.9 to 8:13.3: REPLAY from 159.8 s before live, camera clock 5:59.5 to 6:01.1
   8:25.5 to 8:27.0: REPLAY from 159.1 s before live, camera clock 6:13.7 to 6:15.5
   8:27.1 to 8:28.8: REPLAY from 159.0 s before live, camera clock 6:15.5 to 6:17.4
   8:48.5 to 8:49.9: REPLAY from 158.0 s before live, camera clock 6:37.8 to 6:39.5
   9:14.9 to 9:16.1: REPLAY from 156.7 s before live, camera clock 7:05.7 to 7:07.0
   9:18.5 to 9:19.9: REPLAY from 156.5 s before live, camera clock 7:09.4 to 7:11.0
   9:20.5 to 9:21.9: REPLAY from 156.4 s before live, camera clock 7:11.5 to 7:13.1
   9:22.7 to 9:24.5: REPLAY from 156.3 s before live, camera clock 7:13.8 to 7:15.8
   9:42.6 to 9:45.2: REPLAY from 65.0 s before live, camera clock 1:05.2 to 1:07.8
   10:20.7 to 10:21.9: REPLAY from 153.4 s before live, camera clock 0:14.8 to 0:16.1
   10:29.5 to 10:30.8: REPLAY from 152.9 s before live, camera clock 0:23.9 to 0:25.5
   10:39.3 to 10:41.1: REPLAY from 162.7 s before live, camera clock 0:23.9 to 0:26.0
   10:41.7 to 10:43.4: REPLAY from 162.6 s before live, camera clock 0:26.4 to 0:28.4
   10:48.8 to 10:49.9: REPLAY from 152.1 s before live, camera clock 0:44.2 to 0:45.4
   10:54.8 to 10:55.9: REPLAY from 151.7 s before live, camera clock 0:50.7 to 0:51.8
   13:02.3 to 13:20.5: REPLAY from 1.3 s before live, camera clock 5:28.6 to 5:46.8
   13:23.0 to 13:27.2: REPLAY from 13.4 s before live, camera clock 5:37.2 to 5:41.4
BOOM tone (1000 Hz): 0:39.8 to 0:41.3 at -18 dB; 1:11.5 to 1:13.1 at -18 dB; 1:29.6 to 1:31.2 at -18 dB; 1:50.5 to 1:52.1 at -18 dB; 2:08.5 to 2:10.1 at -18 dB; 4:46.7 to 4:48.3 at -18 dB; 5:05.4 to 5:07.0 at -18 dB; 5:40.0 to 5:41.5 at -18 dB; 9:16.2 to 9:17.8 at -18 dB; 11:53.2 to 11:54.8 at -18 dB
iPad microphone (300 Hz, must never be there): 4:58.3 to 4:58.4 at -53 dB; 5:00.2 to 5:00.3 at -50 dB; 5:01.1 to 5:01.2 at -53 dB; 5:02.0 to 5:02.2 at -52 dB; 5:02.9 to 5:03.2 at -52 dB; 5:03.9 to 5:04.0 at -54 dB; 5:04.8 to 5:04.9 at -48 dB; 5:07.6 to 5:07.8 at -52 dB; 5:08.6 to 5:08.7 at -48 dB; 5:10.8 to 5:10.9 at -53 dB; 5:11.4 to 5:11.6 at -52 dB; 5:12.4 to 5:12.5 at -50 dB; 5:13.1 to 5:13.2 at -55 dB; 5:13.8 to 5:13.9 at -49 dB; 5:14.5 to 5:14.7 at -53 dB; 5:16.4 to 5:16.6 at -51 dB; 5:28.1 to 5:28.2 at -53 dB; 5:29.1 to 5:29.2 at -53 dB; 5:30.0 to 5:30.2 at -52 dB; 5:31.0 to 5:31.2 at -53 dB; 5:32.0 to 5:32.2 at -51 dB; 5:33.0 to 5:33.2 at -51 dB; 5:34.0 to 5:34.2 at -53 dB; 5:35.0 to 5:35.2 at -50 dB; 5:36.0 to 5:36.2 at -53 dB; 5:36.9 to 5:37.1 at -51 dB; 5:37.9 to 5:38.1 at -53 dB; 5:38.9 to 5:39.1 at -54 dB; 5:39.9 to 5:40.0 at -53 dB; 5:43.7 to 5:43.9 at -53 dB; 5:44.5 to 5:44.6 at -52 dB; 5:45.1 to 5:45.2 at -54 dB; 5:45.7 to 5:45.9 at -52 dB; 5:46.3 to 5:46.5 at -51 dB; 5:46.9 to 5:47.0 at -48 dB; 5:47.6 to 5:47.8 at -53 dB; 5:48.5 to 5:48.7 at -50 dB; 5:49.3 to 5:49.5 at -53 dB; 5:50.3 to 5:50.5 at -50 dB; 5:51.3 to 5:51.5 at -53 dB
GoPro sound (600 Hz, only while court sound is on): 4:58.3 to 4:58.4 at -28 dB; 4:59.2 to 4:59.3 at -27 dB; 5:00.2 to 5:00.3 at -27 dB; 5:01.1 to 5:01.2 at -27 dB; 5:02.0 to 5:02.2 at -27 dB; 5:02.9 to 5:03.2 at -29 dB; 5:03.9 to 5:04.0 at -24 dB; 5:04.8 to 5:04.9 at -23 dB; 5:06.7 to 5:06.8 at -41 dB; 5:07.6 to 5:07.8 at -26 dB; 5:08.6 to 5:08.7 at -26 dB; 5:09.5 to 5:09.6 at -25 dB; 5:10.2 to 5:10.3 at -38 dB; 5:10.8 to 5:10.9 at -31 dB; 5:11.4 to 5:11.6 at -17 dB; 5:12.1 to 5:12.5 at -20 dB; 5:13.1 to 5:13.3 at -18 dB; 5:13.8 to 5:13.9 at -27 dB; 5:14.5 to 5:14.7 at -17 dB; 5:15.5 to 5:15.7 at -17 dB; 5:16.4 to 5:16.6 at -19 dB; 5:28.0 to 5:28.2 at -14 dB; 5:29.0 to 5:29.1 at -14 dB; 5:30.0 to 5:30.1 at -14 dB; 5:31.0 to 5:31.1 at -14 dB; 5:32.0 to 5:32.2 at -15 dB; 5:33.0 to 5:33.1 at -14 dB; 5:34.0 to 5:34.1 at -14 dB; 5:35.0 to 5:35.2 at -15 dB; 5:36.0 to 5:36.2 at -14 dB; 5:36.9 to 5:37.1 at -18 dB; 5:37.9 to 5:38.1 at -18 dB; 5:38.9 to 5:39.1 at -18 dB; 5:39.9 to 5:40.1 at -21 dB; 5:40.8 to 5:41.0 at -29 dB; 5:41.8 to 5:42.0 at -18 dB; 5:42.8 to 5:43.0 at -17 dB; 5:43.7 to 5:43.9 at -15 dB; 5:44.5 to 5:44.7 at -26 dB; 5:45.1 to 5:45.3 at -24 dB; 5:45.7 to 5:45.9 at -23 dB; 5:46.3 to 5:46.5 at -18 dB; 5:46.8 to 5:47.0 at -22 dB; 5:47.6 to 5:47.8 at -14 dB; 5:48.5 to 5:48.7 at -20 dB; 5:49.3 to 5:49.5 at -18 dB; 5:50.3 to 5:50.5 at -18 dB; 5:51.3 to 5:51.5 at -18 dB
court sound around BOOM at 5:05.4: -27 dB before, -41 dB during, -25 dB after: quieter and back
court sound around BOOM at 5:40.0: -18 dB before, -29 dB during, -17 dB after: quieter and back
volumedetect 0:38.8 to 0:42.3: mean_volume: -91.0 dB, max_volume: -91.0 dB
volumedetect 1:10.5 to 1:14.1: mean_volume: -91.0 dB, max_volume: -91.0 dB
volumedetect 1:28.6 to 1:32.2: mean_volume: -91.0 dB, max_volume: -91.0 dB
volumedetect 1:49.5 to 1:53.1: mean_volume: -91.0 dB, max_volume: -91.0 dB
volumedetect whole stream: mean_volume: -32.8 dB, max_volume: -6.4 dB

twitch-2.flv: 0.7 MB
Duration: 00:00:04.80, start: 0.000000, bitrate: 1144 kb/s
Stream #0:0: Video: h264 (Main), yuv420p(tv, bt709, progressive), 1280x720 [SAR 1:1 DAR 16:9], 1227 kb/s, 30 fps, 30 tbr, 1k tbn, start 1.933000
Stream #0:1: Audio: aac (LC), 48000 Hz, stereo, fltp, 131 kb/s
pieces older than live (replays): 0
BOOM tone (1000 Hz): never
iPad microphone (300 Hz, must never be there): never
GoPro sound (600 Hz, only while court sound is on): never
court sound around BOOM: nothing to compare
volumedetect whole stream: mean_volume: -91.0 dB, max_volume: -91.0 dB

twitch-3.flv: 2.4 MB
Duration: 00:00:25.24, start: 0.000000, bitrate: 751 kb/s
Stream #0:0: Video: h264 (Main), yuv420p(tv, bt709, progressive), 1920x1080 [SAR 1:1 DAR 16:9], 6144 kb/s, 30 fps, 30 tbr, 1k tbn, start 1.966000
Stream #0:1: Audio: aac (LC), 48000 Hz, stereo, fltp, 131 kb/s
pieces older than live (replays): 0
BOOM tone (1000 Hz): 0:07.2 to 0:08.7 at -18 dB
iPad microphone (300 Hz, must never be there): never
GoPro sound (600 Hz, only while court sound is on): never
court sound around BOOM: nothing to compare
volumedetect 0:06.2 to 0:09.7: mean_volume: -26.7 dB, max_volume: -14.8 dB
volumedetect whole stream: mean_volume: -29.2 dB, max_volume: -14.8 dB

```
- [twitch/stream-1.mp4](twitch/stream-1.mp4)
- [twitch/stream-2.mp4](twitch/stream-2.mp4)
- [twitch/stream-3.mp4](twitch/stream-3.mp4)
- [twitch/stream-1-what-was-on-air.txt](twitch/stream-1-what-was-on-air.txt)
- [twitch/stream-2-what-was-on-air.txt](twitch/stream-2-what-was-on-air.txt)
- [twitch/stream-3-what-was-on-air.txt](twitch/stream-3-what-was-on-air.txt)
- [steps.txt](steps.txt)

## Pictures

**twitch/stream-1-graph.png**

![twitch/stream-1-graph.png](twitch/stream-1-graph.png)

**twitch/stream-2-graph.png**

![twitch/stream-2-graph.png](twitch/stream-2-graph.png)

**twitch/stream-3-graph.png**

![twitch/stream-3-graph.png](twitch/stream-3-graph.png)

**twitch/look-09-BOOM-pop-up-a.jpg**

![twitch/look-09-BOOM-pop-up-a.jpg](twitch/look-09-BOOM-pop-up-a.jpg)

**twitch/look-09-BOOM-pop-up-b.jpg**

![twitch/look-09-BOOM-pop-up-b.jpg](twitch/look-09-BOOM-pop-up-b.jpg)

**twitch/look-09-BOOM-replay-a.jpg**

![twitch/look-09-BOOM-replay-a.jpg](twitch/look-09-BOOM-replay-a.jpg)

**twitch/look-09-BOOM-replay-b.jpg**

![twitch/look-09-BOOM-replay-b.jpg](twitch/look-09-BOOM-replay-b.jpg)

**twitch/look-10-ACE-pop-up-a.jpg**

![twitch/look-10-ACE-pop-up-a.jpg](twitch/look-10-ACE-pop-up-a.jpg)

**twitch/look-10-ACE-pop-up-b.jpg**

![twitch/look-10-ACE-pop-up-b.jpg](twitch/look-10-ACE-pop-up-b.jpg)

**twitch/look-10-ACE-replay-a.jpg**

![twitch/look-10-ACE-replay-a.jpg](twitch/look-10-ACE-replay-a.jpg)

**twitch/look-10-ACE-replay-b.jpg**

![twitch/look-10-ACE-replay-b.jpg](twitch/look-10-ACE-replay-b.jpg)

**twitch/look-11-BLOCK-pop-up-a.jpg**

![twitch/look-11-BLOCK-pop-up-a.jpg](twitch/look-11-BLOCK-pop-up-a.jpg)

**twitch/look-11-BLOCK-pop-up-b.jpg**

![twitch/look-11-BLOCK-pop-up-b.jpg](twitch/look-11-BLOCK-pop-up-b.jpg)

**twitch/look-11-BLOCK-replay-a.jpg**

![twitch/look-11-BLOCK-replay-a.jpg](twitch/look-11-BLOCK-replay-a.jpg)

**twitch/look-11-BLOCK-replay-b.jpg**

![twitch/look-11-BLOCK-replay-b.jpg](twitch/look-11-BLOCK-replay-b.jpg)

**twitch/look-12-WOW-pop-up-a.jpg**

![twitch/look-12-WOW-pop-up-a.jpg](twitch/look-12-WOW-pop-up-a.jpg)

**twitch/look-12-WOW-pop-up-b.jpg**

![twitch/look-12-WOW-pop-up-b.jpg](twitch/look-12-WOW-pop-up-b.jpg)

**twitch/look-12-WOW-replay-a.jpg**

![twitch/look-12-WOW-replay-a.jpg](twitch/look-12-WOW-replay-a.jpg)

**twitch/look-12-WOW-replay-b.jpg**

![twitch/look-12-WOW-replay-b.jpg](twitch/look-12-WOW-replay-b.jpg)

**twitch/look-18-BOOM-again-pop-up-a.jpg**

![twitch/look-18-BOOM-again-pop-up-a.jpg](twitch/look-18-BOOM-again-pop-up-a.jpg)

**twitch/look-18-BOOM-again-pop-up-b.jpg**

![twitch/look-18-BOOM-again-pop-up-b.jpg](twitch/look-18-BOOM-again-pop-up-b.jpg)

**twitch/look-18-BOOM-again-replay-a.jpg**

![twitch/look-18-BOOM-again-replay-a.jpg](twitch/look-18-BOOM-again-replay-a.jpg)

**twitch/look-18-BOOM-again-replay-b.jpg**

![twitch/look-18-BOOM-again-replay-b.jpg](twitch/look-18-BOOM-again-replay-b.jpg)

**twitch/look-18c-ACE-set-2-pop-up-a.jpg**

![twitch/look-18c-ACE-set-2-pop-up-a.jpg](twitch/look-18c-ACE-set-2-pop-up-a.jpg)

**twitch/look-18c-ACE-set-2-pop-up-b.jpg**

![twitch/look-18c-ACE-set-2-pop-up-b.jpg](twitch/look-18c-ACE-set-2-pop-up-b.jpg)

**twitch/look-18c-ACE-set-2-replay-a.jpg**

![twitch/look-18c-ACE-set-2-replay-a.jpg](twitch/look-18c-ACE-set-2-replay-a.jpg)

**twitch/look-18c-ACE-set-2-replay-b.jpg**

![twitch/look-18c-ACE-set-2-replay-b.jpg](twitch/look-18c-ACE-set-2-replay-b.jpg)

**twitch/look-18m-BOOM-after-camera-stop-pop-up-a.jpg**

![twitch/look-18m-BOOM-after-camera-stop-pop-up-a.jpg](twitch/look-18m-BOOM-after-camera-stop-pop-up-a.jpg)

**twitch/look-18m-BOOM-after-camera-stop-pop-up-b.jpg**

![twitch/look-18m-BOOM-after-camera-stop-pop-up-b.jpg](twitch/look-18m-BOOM-after-camera-stop-pop-up-b.jpg)

**twitch/look-19-BOOM-after-drop-pop-up-a.jpg**

![twitch/look-19-BOOM-after-drop-pop-up-a.jpg](twitch/look-19-BOOM-after-drop-pop-up-a.jpg)

**twitch/look-19-BOOM-after-drop-pop-up-b.jpg**

![twitch/look-19-BOOM-after-drop-pop-up-b.jpg](twitch/look-19-BOOM-after-drop-pop-up-b.jpg)

**twitch/look-19-BOOM-after-drop-replay-a.jpg**

![twitch/look-19-BOOM-after-drop-replay-a.jpg](twitch/look-19-BOOM-after-drop-replay-a.jpg)

**twitch/look-19-BOOM-after-drop-replay-b.jpg**

![twitch/look-19-BOOM-after-drop-replay-b.jpg](twitch/look-19-BOOM-after-drop-replay-b.jpg)

**twitch/look-19-BOOM-court-sound-on-pop-up-a.jpg**

![twitch/look-19-BOOM-court-sound-on-pop-up-a.jpg](twitch/look-19-BOOM-court-sound-on-pop-up-a.jpg)

**twitch/look-19-BOOM-court-sound-on-pop-up-b.jpg**

![twitch/look-19-BOOM-court-sound-on-pop-up-b.jpg](twitch/look-19-BOOM-court-sound-on-pop-up-b.jpg)

**twitch/look-19-BOOM-court-sound-on-replay-a.jpg**

![twitch/look-19-BOOM-court-sound-on-replay-a.jpg](twitch/look-19-BOOM-court-sound-on-replay-a.jpg)

**twitch/look-19-BOOM-court-sound-on-replay-b.jpg**

![twitch/look-19-BOOM-court-sound-on-replay-b.jpg](twitch/look-19-BOOM-court-sound-on-replay-b.jpg)

**twitch/look-22-BOOM-other-size-pop-up-a.jpg**

![twitch/look-22-BOOM-other-size-pop-up-a.jpg](twitch/look-22-BOOM-other-size-pop-up-a.jpg)

**twitch/look-22-BOOM-other-size-pop-up-b.jpg**

![twitch/look-22-BOOM-other-size-pop-up-b.jpg](twitch/look-22-BOOM-other-size-pop-up-b.jpg)

**twitch/look-22-BOOM-other-size-replay-a.jpg**

![twitch/look-22-BOOM-other-size-replay-a.jpg](twitch/look-22-BOOM-other-size-replay-a.jpg)

**twitch/look-22-BOOM-other-size-replay-b.jpg**

![twitch/look-22-BOOM-other-size-replay-b.jpg](twitch/look-22-BOOM-other-size-replay-b.jpg)

**twitch/look-after-best-plays-a.jpg**

![twitch/look-after-best-plays-a.jpg](twitch/look-after-best-plays-a.jpg)

**twitch/look-after-best-plays-b.jpg**

![twitch/look-after-best-plays-b.jpg](twitch/look-after-best-plays-b.jpg)

**twitch/look-after-time-out-a.jpg**

![twitch/look-after-time-out-a.jpg](twitch/look-after-time-out-a.jpg)

**twitch/look-after-time-out-b.jpg**

![twitch/look-after-time-out-b.jpg](twitch/look-after-time-out-b.jpg)

**twitch/look-camera-stopped-a.jpg**

![twitch/look-camera-stopped-a.jpg](twitch/look-camera-stopped-a.jpg)

**twitch/look-camera-stopped-b.jpg**

![twitch/look-camera-stopped-b.jpg](twitch/look-camera-stopped-b.jpg)

**twitch/look-court-a.jpg**

![twitch/look-court-a.jpg](twitch/look-court-a.jpg)

**twitch/look-court-b.jpg**

![twitch/look-court-b.jpg](twitch/look-court-b.jpg)

**twitch/look-deciding-set-a.jpg**

![twitch/look-deciding-set-a.jpg](twitch/look-deciding-set-a.jpg)

**twitch/look-deciding-set-b.jpg**

![twitch/look-deciding-set-b.jpg](twitch/look-deciding-set-b.jpg)

**twitch/look-intro-a.jpg**

![twitch/look-intro-a.jpg](twitch/look-intro-a.jpg)

**twitch/look-intro-b.jpg**

![twitch/look-intro-b.jpg](twitch/look-intro-b.jpg)

**twitch/look-match-end-a.jpg**

![twitch/look-match-end-a.jpg](twitch/look-match-end-a.jpg)

**twitch/look-match-end-b.jpg**

![twitch/look-match-end-b.jpg](twitch/look-match-end-b.jpg)

**twitch/look-message-a.jpg**

![twitch/look-message-a.jpg](twitch/look-message-a.jpg)

**twitch/look-message-b.jpg**

![twitch/look-message-b.jpg](twitch/look-message-b.jpg)

**twitch/look-next-a.jpg**

![twitch/look-next-a.jpg](twitch/look-next-a.jpg)

**twitch/look-next-b.jpg**

![twitch/look-next-b.jpg](twitch/look-next-b.jpg)

**twitch/look-set-2-names-a.jpg**

![twitch/look-set-2-names-a.jpg](twitch/look-set-2-names-a.jpg)

**twitch/look-set-2-names-b.jpg**

![twitch/look-set-2-names-b.jpg](twitch/look-set-2-names-b.jpg)

**twitch/look-set-end-a.jpg**

![twitch/look-set-end-a.jpg](twitch/look-set-end-a.jpg)

**twitch/look-set-end-b.jpg**

![twitch/look-set-end-b.jpg](twitch/look-set-end-b.jpg)

**twitch/look-set-end-replays-a.jpg**

![twitch/look-set-end-replays-a.jpg](twitch/look-set-end-replays-a.jpg)

**twitch/look-set-end-replays-b.jpg**

![twitch/look-set-end-replays-b.jpg](twitch/look-set-end-replays-b.jpg)

**twitch/look-set-winner-a.jpg**

![twitch/look-set-winner-a.jpg](twitch/look-set-winner-a.jpg)

**twitch/look-set-winner-b.jpg**

![twitch/look-set-winner-b.jpg](twitch/look-set-winner-b.jpg)

**twitch/look-time-out-a.jpg**

![twitch/look-time-out-a.jpg](twitch/look-time-out-a.jpg)

**twitch/look-time-out-b.jpg**

![twitch/look-time-out-b.jpg](twitch/look-time-out-b.jpg)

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

**twitch/stream-3-sheet-1.jpg**

![twitch/stream-3-sheet-1.jpg](twitch/stream-3-sheet-1.jpg)

**pictures/01-home-no-camera.jpg**

![pictures/01-home-no-camera.jpg](pictures/01-home-no-camera.jpg)

**pictures/02-home-camera-on.jpg**

![pictures/02-home-camera-on.jpg](pictures/02-home-camera-on.jpg)

**pictures/03-sounds-page.jpg**

![pictures/03-sounds-page.jpg](pictures/03-sounds-page.jpg)

**pictures/03b-switches.jpg**

![pictures/03b-switches.jpg](pictures/03b-switches.jpg)

**pictures/04-live-soon.jpg**

![pictures/04-live-soon.jpg](pictures/04-live-soon.jpg)

**pictures/05-live-court.jpg**

![pictures/05-live-court.jpg](pictures/05-live-court.jpg)

**pictures/05a-intro.jpg**

![pictures/05a-intro.jpg](pictures/05a-intro.jpg)

**pictures/06-zoom-back.jpg**

![pictures/06-zoom-back.jpg](pictures/06-zoom-back.jpg)

**pictures/06-zoom.jpg**

![pictures/06-zoom.jpg](pictures/06-zoom.jpg)

**pictures/06b-sounds-while-live.jpg**

![pictures/06b-sounds-while-live.jpg](pictures/06b-sounds-while-live.jpg)

**pictures/07-points-on-their-way.jpg**

![pictures/07-points-on-their-way.jpg](pictures/07-points-on-their-way.jpg)

**pictures/08-points-shown.jpg**

![pictures/08-points-shown.jpg](pictures/08-points-shown.jpg)

**pictures/09-BOOM-2-pop-up.jpg**

![pictures/09-BOOM-2-pop-up.jpg](pictures/09-BOOM-2-pop-up.jpg)

**pictures/09-BOOM-3-replay.jpg**

![pictures/09-BOOM-3-replay.jpg](pictures/09-BOOM-3-replay.jpg)

**pictures/10-ACE-1-just-tapped.jpg**

![pictures/10-ACE-1-just-tapped.jpg](pictures/10-ACE-1-just-tapped.jpg)

**pictures/10-ACE-2-pop-up.jpg**

![pictures/10-ACE-2-pop-up.jpg](pictures/10-ACE-2-pop-up.jpg)

**pictures/11-BLOCK-1-just-tapped.jpg**

![pictures/11-BLOCK-1-just-tapped.jpg](pictures/11-BLOCK-1-just-tapped.jpg)

**pictures/11-BLOCK-3-replay.jpg**

![pictures/11-BLOCK-3-replay.jpg](pictures/11-BLOCK-3-replay.jpg)

**pictures/12-WOW-2-pop-up.jpg**

![pictures/12-WOW-2-pop-up.jpg](pictures/12-WOW-2-pop-up.jpg)

**pictures/12-WOW-3-replay.jpg**

![pictures/12-WOW-3-replay.jpg](pictures/12-WOW-3-replay.jpg)

**pictures/12b-again.jpg**

![pictures/12b-again.jpg](pictures/12b-again.jpg)

**pictures/13-reel-1.jpg**

![pictures/13-reel-1.jpg](pictures/13-reel-1.jpg)

**pictures/13-reel-2.jpg**

![pictures/13-reel-2.jpg](pictures/13-reel-2.jpg)

**pictures/14-reel-stopped.jpg**

![pictures/14-reel-stopped.jpg](pictures/14-reel-stopped.jpg)

**pictures/14b-fix-score.jpg**

![pictures/14b-fix-score.jpg](pictures/14b-fix-score.jpg)

**pictures/14c-message-box.jpg**

![pictures/14c-message-box.jpg](pictures/14c-message-box.jpg)

**pictures/14d-message.jpg**

![pictures/14d-message.jpg](pictures/14d-message.jpg)

**pictures/14e-sun-mode.jpg**

![pictures/14e-sun-mode.jpg](pictures/14e-sun-mode.jpg)

**pictures/15-after-undo.jpg**

![pictures/15-after-undo.jpg](pictures/15-after-undo.jpg)

**pictures/16-camera-lost.jpg**

![pictures/16-camera-lost.jpg](pictures/16-camera-lost.jpg)

**pictures/17-camera-back.jpg**

![pictures/17-camera-back.jpg](pictures/17-camera-back.jpg)

**pictures/18-BOOM-again-1-just-tapped.jpg**

![pictures/18-BOOM-again-1-just-tapped.jpg](pictures/18-BOOM-again-1-just-tapped.jpg)

**pictures/18-BOOM-again-2-pop-up.jpg**

![pictures/18-BOOM-again-2-pop-up.jpg](pictures/18-BOOM-again-2-pop-up.jpg)

**pictures/18a-set-winner.jpg**

![pictures/18a-set-winner.jpg](pictures/18a-set-winner.jpg)

**pictures/18b-replays-by-themselves.jpg**

![pictures/18b-replays-by-themselves.jpg](pictures/18b-replays-by-themselves.jpg)

**pictures/18c-ACE-set-2-3-replay.jpg**

![pictures/18c-ACE-set-2-3-replay.jpg](pictures/18c-ACE-set-2-3-replay.jpg)

**pictures/18c-set-2-names.jpg**

![pictures/18c-set-2-names.jpg](pictures/18c-set-2-names.jpg)

**pictures/18d-deciding-set.jpg**

![pictures/18d-deciding-set.jpg](pictures/18d-deciding-set.jpg)

**pictures/18e-match-end.jpg**

![pictures/18e-match-end.jpg](pictures/18e-match-end.jpg)

**pictures/18f-best-plays.jpg**

![pictures/18f-best-plays.jpg](pictures/18f-best-plays.jpg)

**pictures/18g-link.jpg**

![pictures/18g-link.jpg](pictures/18g-link.jpg)

**pictures/18h-from-the-phone.jpg**

![pictures/18h-from-the-phone.jpg](pictures/18h-from-the-phone.jpg)

**pictures/18i-stop-camera-one-tap.jpg**

![pictures/18i-stop-camera-one-tap.jpg](pictures/18i-stop-camera-one-tap.jpg)

**pictures/18j-camera-stopped.jpg**

![pictures/18j-camera-stopped.jpg](pictures/18j-camera-stopped.jpg)

**pictures/18k-camera-starting.jpg**

![pictures/18k-camera-starting.jpg](pictures/18k-camera-starting.jpg)

**pictures/18l-camera-back.jpg**

![pictures/18l-camera-back.jpg](pictures/18l-camera-back.jpg)

**pictures/18m-BOOM-after-camera-stop-2-pop-up.jpg**

![pictures/18m-BOOM-after-camera-stop-2-pop-up.jpg](pictures/18m-BOOM-after-camera-stop-2-pop-up.jpg)

**pictures/19-BOOM-after-drop-1-just-tapped.jpg**

![pictures/19-BOOM-after-drop-1-just-tapped.jpg](pictures/19-BOOM-after-drop-1-just-tapped.jpg)

**pictures/19-BOOM-after-drop-2-pop-up.jpg**

![pictures/19-BOOM-after-drop-2-pop-up.jpg](pictures/19-BOOM-after-drop-2-pop-up.jpg)

**pictures/19-BOOM-after-drop-3-replay.jpg**

![pictures/19-BOOM-after-drop-3-replay.jpg](pictures/19-BOOM-after-drop-3-replay.jpg)

**pictures/19-BOOM-court-sound-on-2-pop-up.jpg**

![pictures/19-BOOM-court-sound-on-2-pop-up.jpg](pictures/19-BOOM-court-sound-on-2-pop-up.jpg)

**pictures/19-BOOM-court-sound-on-3-replay.jpg**

![pictures/19-BOOM-court-sound-on-3-replay.jpg](pictures/19-BOOM-court-sound-on-3-replay.jpg)

**pictures/19-court-sound-on.jpg**

![pictures/19-court-sound-on.jpg](pictures/19-court-sound-on.jpg)

**pictures/19b-match-list.jpg**

![pictures/19b-match-list.jpg](pictures/19b-match-list.jpg)

**pictures/19c-next.jpg**

![pictures/19c-next.jpg](pictures/19c-next.jpg)

**pictures/19d-next-countdown.jpg**

![pictures/19d-next-countdown.jpg](pictures/19d-next-countdown.jpg)

**pictures/20-ended.jpg**

![pictures/20-ended.jpg](pictures/20-ended.jpg)

**pictures/20b-practice.jpg**

![pictures/20b-practice.jpg](pictures/20b-practice.jpg)

**pictures/21-other-size-court.jpg**

![pictures/21-other-size-court.jpg](pictures/21-other-size-court.jpg)

**pictures/22b-share.jpg**

![pictures/22b-share.jpg](pictures/22b-share.jpg)

**pictures/23-opened-again.jpg**

![pictures/23-opened-again.jpg](pictures/23-opened-again.jpg)

**pictures/mac-desktop-at-end.jpg**

![pictures/mac-desktop-at-end.jpg](pictures/mac-desktop-at-end.jpg)

**pictures/mac-desktop-at-start.jpg**

![pictures/mac-desktop-at-start.jpg](pictures/mac-desktop-at-start.jpg)
