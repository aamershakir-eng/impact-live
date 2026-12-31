# Test results, arm64

```
Impact Live, test in the iPad simulator
machine:       arm64, macOS 15.8.3, run 43, commit a9758be
finished:      2026-12-31 06:50 UTC
job:           failure
test reached:  all 34 steps were tried

Steps of the job (success, failure, skipped):
  success    ready
  success    app
  success    inside
  success    tools
  failure    play
  success    look

Exit codes:
look 0

Part full
Files in ImpactWeb.bundle inside the built app:
    149452  control.html
      5283  overlay.html
    646036  scoreboard.html
   2151090  screens.html
     89645  friend.html
   1463589  Replay-short-in.mp4
   1212404  Replay-short-out.mp4

arm64

Tested with these web pages:
total 11192
-rw-r--r--  1 runner  staff   149584 Dec 31 06:26 control.html
-rw-r--r--  1 runner  staff    89645 Dec 31 06:26 friend.html
-rw-r--r--  1 runner  staff     5283 Dec 31 06:26 overlay.html
-rw-r--r--  1 runner  staff  1463589 Dec 31 06:26 Replay-short-in.mp4
-rw-r--r--  1 runner  staff  1212404 Dec 31 06:26 Replay-short-out.mp4
-rw-r--r--  1 runner  staff   646036 Dec 31 06:26 scoreboard.html
-rw-r--r--  1 runner  staff  2151090 Dec 31 06:26 screens.html

Problems the test saw:
18c-ACE-set-2: replay missed
18c-ACE-set-2: the app does not know the player (محمد الشهري), it says ''
```

## What Twitch got
```
twitch-1.flv: 182.8 MB
Duration: 00:14:15.72, start: 0.000000, bitrate: 1709 kb/s
Stream #0:0: Video: h264 (Main), yuv420p(tv, bt709, progressive), 1280x720 [SAR 1:1 DAR 16:9], 3072 kb/s, 30 fps, 30 tbr, 1k tbn
Stream #0:1: Audio: aac (LC), 48000 Hz, stereo, fltp, 131 kb/s
pieces older than live (replays): 29
   0:44.9 to 0:50.9: REPLAY from 10.4 s before live, camera clock 1:03.1 to 1:09.0
   1:21.3 to 1:27.2: REPLAY from 9.5 s before live, camera clock 1:40.3 to 1:46.2
   1:43.6 to 1:49.5: REPLAY from 9.4 s before live, camera clock 2:02.7 to 2:08.6
   2:05.7 to 2:11.6: REPLAY from 9.5 s before live, camera clock 2:24.7 to 2:30.6
   2:28.3 to 2:34.2: REPLAY from 9.6 s before live, camera clock 2:47.2 to 2:53.1
   3:09.4 to 3:20.5: REPLAY from 15.5 s before live, camera clock 3:22.4 to 3:33.5
   3:23.3 to 3:39.3: REPLAY from 34.3 s before live, camera clock 3:17.6 to 3:33.5
   5:28.1 to 5:34.1: REPLAY from 11.1 s before live, camera clock 5:45.5 to 5:51.5
   5:49.6 to 5:55.5: REPLAY from 11.7 s before live, camera clock 6:06.4 to 6:12.3
   6:26.2 to 6:32.1: REPLAY from 10.3 s before live, camera clock 6:44.4 to 6:50.3
   7:05.3 to 7:08.6: REPLAY from 390.6 s before live, camera clock 1:03.2 to 1:06.5
   7:37.7 to 7:38.9: REPLAY from 391.7 s before live, camera clock 1:34.6 to 1:35.7
   7:56.3 to 7:57.6: REPLAY from 187.5 s before live, camera clock 5:17.1 to 5:18.6
   8:09.4 to 8:11.6: REPLAY from 186.9 s before live, camera clock 5:30.9 to 5:33.2
   8:34.6 to 8:36.1: REPLAY from 185.6 s before live, camera clock 5:57.3 to 5:59.0
   9:30.3 to 9:33.5: REPLAY from 55.5 s before live, camera clock 1:03.2 to 1:06.5
   10:06.2 to 10:24.3: REPLAY from 184.5 s before live, camera clock 7:30.2 to 7:48.3
   10:27.0 to 10:31.0: REPLAY from 195.1 s before live, camera clock 7:40.3 to 7:44.4
   10:41.7 to 10:43.2: REPLAY from 182.0 s before live, camera clock 0:08.0 to 0:09.7
   10:45.7 to 10:47.5: REPLAY from 181.7 s before live, camera clock 0:12.2 to 0:14.3
   10:47.9 to 10:49.5: REPLAY from 181.6 s before live, camera clock 0:14.8 to 0:16.4
   10:51.5 to 10:52.7: REPLAY from 181.5 s before live, camera clock 0:18.4 to 0:19.7
   10:55.9 to 10:57.0: REPLAY from 181.2 s before live, camera clock 0:23.0 to 0:24.3
   10:57.1 to 10:58.4: REPLAY from 181.1 s before live, camera clock 0:24.3 to 0:25.8
   11:08.1 to 11:10.2: REPLAY from 180.6 s before live, camera clock 0:35.8 to 0:38.1
   11:16.7 to 11:18.9: REPLAY from 180.2 s before live, camera clock 0:44.8 to 0:47.2
   11:37.7 to 11:38.8: REPLAY from 179.2 s before live, camera clock 1:06.8 to 1:08.1
   13:48.2 to 14:06.4: REPLAY from 1.0 s before live, camera clock 6:15.7 to 6:33.9
   14:07.2 to 14:13.1: REPLAY from 13.1 s before live, camera clock 6:22.6 to 6:28.5
BOOM tone (1000 Hz): 0:39.4 to 0:41.0 at -18 dB; 1:13.5 to 1:15.1 at -18 dB; 1:35.2 to 1:36.8 at -18 dB; 1:56.4 to 1:58.0 at -18 dB; 2:17.8 to 2:19.4 at -18 dB; 5:01.6 to 5:03.2 at -18 dB; 5:16.9 to 5:18.4 at -18 dB; 5:50.9 to 5:52.4 at -18 dB; 9:09.6 to 9:11.2 at -18 dB; 10:04.2 to 10:05.7 at -18 dB; 12:35.1 to 12:36.7 at -18 dB
iPad microphone (300 Hz, must never be there): 5:09.3 to 5:09.5 at -50 dB; 5:10.3 to 5:10.5 at -52 dB; 5:11.3 to 5:11.5 at -51 dB; 5:12.3 to 5:12.5 at -53 dB; 5:13.3 to 5:13.4 at -55 dB; 5:16.1 to 5:16.3 at -52 dB; 5:18.9 to 5:19.1 at -53 dB; 5:19.6 to 5:19.7 at -49 dB; 5:20.4 to 5:20.6 at -53 dB; 5:21.5 to 5:21.6 at -53 dB; 5:22.0 to 5:22.2 at -48 dB; 5:22.5 to 5:22.7 at -52 dB; 5:26.5 to 5:26.6 at -55 dB; 5:27.3 to 5:27.4 at -54 dB; 5:28.1 to 5:28.2 at -53 dB; 5:40.1 to 5:40.2 at -53 dB; 5:41.0 to 5:41.2 at -51 dB; 5:41.8 to 5:41.9 at -52 dB; 5:42.6 to 5:42.8 at -52 dB; 5:45.6 to 5:45.7 at -53 dB; 5:48.2 to 5:48.3 at -55 dB; 5:50.1 to 5:50.3 at -52 dB; 5:53.3 to 5:53.5 at -53 dB; 5:54.0 to 5:54.2 at -52 dB; 5:54.6 to 5:54.7 at -47 dB; 5:55.5 to 5:55.6 at -54 dB; 5:56.1 to 5:56.2 at -53 dB; 5:56.5 to 5:56.6 at -53 dB; 5:57.1 to 5:57.2 at -51 dB; 5:57.6 to 5:57.7 at -53 dB; 5:58.2 to 5:58.4 at -51 dB; 5:59.1 to 5:59.3 at -53 dB
GoPro sound (600 Hz, only while court sound is on): 5:09.3 to 5:09.5 at -17 dB; 5:10.3 to 5:10.5 at -17 dB; 5:11.3 to 5:11.5 at -16 dB; 5:12.3 to 5:12.5 at -17 dB; 5:13.2 to 5:13.4 at -15 dB; 5:14.2 to 5:14.4 at -19 dB; 5:15.2 to 5:15.4 at -19 dB; 5:16.1 to 5:16.3 at -18 dB; 5:17.1 to 5:17.3 at -31 dB; 5:18.0 to 5:18.2 at -28 dB; 5:18.9 to 5:19.1 at -15 dB; 5:19.6 to 5:19.8 at -32 dB; 5:20.4 to 5:20.6 at -15 dB; 5:21.4 to 5:21.6 at -16 dB; 5:22.0 to 5:22.2 at -32 dB; 5:22.5 to 5:22.7 at -22 dB; 5:26.5 to 5:26.6 at -19 dB; 5:27.2 to 5:27.4 at -16 dB; 5:28.0 to 5:28.2 at -15 dB; 5:40.0 to 5:40.2 at -15 dB; 5:41.0 to 5:41.2 at -15 dB; 5:41.8 to 5:42.0 at -24 dB; 5:42.6 to 5:42.8 at -18 dB; 5:43.6 to 5:43.8 at -15 dB; 5:44.6 to 5:44.8 at -14 dB; 5:45.5 to 5:45.7 at -20 dB; 5:46.5 to 5:46.7 at -19 dB; 5:47.3 to 5:47.5 at -14 dB; 5:48.2 to 5:48.4 at -19 dB; 5:49.1 to 5:49.3 at -15 dB; 5:50.1 to 5:50.3 at -16 dB; 5:51.0 to 5:51.2 at -29 dB; 5:51.9 to 5:52.0 at -26 dB; 5:52.6 to 5:52.8 at -28 dB; 5:53.3 to 5:53.5 at -20 dB; 5:54.0 to 5:54.2 at -20 dB; 5:54.6 to 5:54.7 at -32 dB; 5:55.1 to 5:55.2 at -26 dB; 5:55.6 to 5:55.7 at -20 dB; 5:56.0 to 5:56.2 at -18 dB; 5:56.5 to 5:56.7 at -16 dB; 5:57.1 to 5:57.2 at -19 dB; 5:57.6 to 5:57.7 at -22 dB; 5:58.2 to 5:58.4 at -19 dB; 5:59.1 to 5:59.3 at -15 dB
court sound around BOOM at 5:16.9: -18 dB before, -28 dB during, -16 dB after: quieter and back
court sound around BOOM at 5:50.9: -16 dB before, -26 dB during, -18 dB after: quieter and back
volumedetect 0:38.4 to 0:42.0: mean_volume: -21.6 dB, max_volume: -14.8 dB
volumedetect 1:12.5 to 1:16.1: mean_volume: -91.0 dB, max_volume: -91.0 dB
volumedetect 1:34.2 to 1:37.8: mean_volume: -91.0 dB, max_volume: -91.0 dB
volumedetect 1:55.4 to 1:59.0: mean_volume: -91.0 dB, max_volume: -91.0 dB
picture standing still for 0.3 s or more: 35 times, 182.0 s in all: 0:00.2 (1.8 s), 0:02.0 (4.0 s), 3:09.0 (0.5 s), 5:00.1 (1.7 s), 5:01.8 (10.5 s), 5:58.6 (0.3 s), 5:58.9 (2.0 s), 6:00.9 (10.5 s), 7:39.5 (0.5 s), 9:39.6 (0.5 s), 9:40.1 (1.2 s), 9:42.2 (0.4 s), 9:44.4 (0.6 s), 9:45.8 (0.3 s), 9:46.1 (0.7 s), 9:47.3 (0.4 s), 9:48.1 (0.3 s), 9:51.9 (1.0 s), 9:53.2 (1.3 s), 9:54.7 (0.5 s), 9:55.2 (1.4 s), 9:56.6 (2.5 s), 9:59.2 (7.1 s), 10:25.4 (0.7 s), 10:35.0 (0.4 s), 10:36.6 (1.9 s), 10:59.9 (1.9 s), 11:01.8 (3.3 s), 11:06.4 (0.3 s), 11:26.0 (0.3 s), 11:26.5 (0.3 s), 11:45.7 (1.9 s), 11:47.6 (4.0 s), 11:51.7 (4.5 s), 11:56.2 (112.1 s)
   Looks off, turn 1: 0 times, 0.0 s of 23 s
   Looks on, turn 2: 0 times, 0.0 s of 22 s
   Looks off, turn 3: 0 times, 0.0 s of 22 s
   Looks on, turn 4: 0 times, 0.0 s of 21 s
volumedetect whole stream: mean_volume: -32.8 dB, max_volume: -6.7 dB

twitch-2.flv: 1.0 MB
Duration: 00:00:04.69, start: 0.000000, bitrate: 1629 kb/s
Stream #0:0: Video: h264 (Main), yuv420p(tv, bt709, progressive), 1280x720 [SAR 1:1 DAR 16:9], 3072 kb/s, 30 fps, 30 tbr, 1k tbn
Stream #0:1: Audio: aac (LC), 48000 Hz, stereo, fltp, 131 kb/s
pieces older than live (replays): 0
BOOM tone (1000 Hz): never
iPad microphone (300 Hz, must never be there): never
GoPro sound (600 Hz, only while court sound is on): never
court sound around BOOM: nothing to compare
picture standing still for 0.3 s or more: 3 times, 3.7 s in all: 0:00.4 (0.9 s), 0:01.2 (0.8 s), 0:02.1 (2.0 s)
   Looks off, turn 1: 0 times, 0.0 s of 23 s
   Looks on, turn 2: 0 times, 0.0 s of 22 s
   Looks off, turn 3: 0 times, 0.0 s of 22 s
   Looks on, turn 4: 0 times, 0.0 s of 21 s
volumedetect whole stream: mean_volume: -91.0 dB, max_volume: -91.0 dB

twitch-3.flv: 4.9 MB
Duration: 00:00:22.42, start: 0.000000, bitrate: 1753 kb/s
Stream #0:0: Video: h264 (Main), yuv420p(tv, bt709, progressive), 1920x1080 [SAR 1:1 DAR 16:9], 6144 kb/s, 30 fps, 30 tbr, 1k tbn, start 0.833000
Stream #0:1: Audio: aac (LC), 48000 Hz, stereo, fltp, 131 kb/s
pieces older than live (replays): 2
   0:13.3 to 0:15.0: REPLAY from 10.7 s before live, camera clock 7:33.1 to 7:34.8
   0:16.2 to 0:19.3: REPLAY from 10.7 s before live, camera clock 7:35.9 to 7:39.0
BOOM tone (1000 Hz): 0:07.7 to 0:09.3 at -18 dB
iPad microphone (300 Hz, must never be there): never
GoPro sound (600 Hz, only while court sound is on): never
court sound around BOOM: nothing to compare
volumedetect 0:06.7 to 0:10.3: mean_volume: -21.4 dB, max_volume: -14.8 dB
picture standing still for 0.3 s or more: 2 times, 1.0 s in all: 0:15.1 (0.7 s), 0:15.9 (0.3 s)
   Looks off, turn 1: 0 times, 0.0 s of 23 s
   Looks on, turn 2: 0 times, 0.0 s of 22 s
   Looks off, turn 3: 0 times, 0.0 s of 22 s
   Looks on, turn 4: 0 times, 0.0 s of 21 s
volumedetect whole stream: mean_volume: -29.1 dB, max_volume: -14.8 dB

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

**twitch/look-24f-BOOM-his-own-pop-up-a.jpg**

![twitch/look-24f-BOOM-his-own-pop-up-a.jpg](twitch/look-24f-BOOM-his-own-pop-up-a.jpg)

**twitch/look-24f-BOOM-his-own-pop-up-b.jpg**

![twitch/look-24f-BOOM-his-own-pop-up-b.jpg](twitch/look-24f-BOOM-his-own-pop-up-b.jpg)

**twitch/look-24f-BOOM-his-own-replay-a.jpg**

![twitch/look-24f-BOOM-his-own-replay-a.jpg](twitch/look-24f-BOOM-his-own-replay-a.jpg)

**twitch/look-24f-BOOM-his-own-replay-b.jpg**

![twitch/look-24f-BOOM-his-own-replay-b.jpg](twitch/look-24f-BOOM-his-own-replay-b.jpg)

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

**twitch/look-intro-his-own-a.jpg**

![twitch/look-intro-his-own-a.jpg](twitch/look-intro-his-own-a.jpg)

**twitch/look-intro-his-own-b.jpg**

![twitch/look-intro-his-own-b.jpg](twitch/look-intro-his-own-b.jpg)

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

**twitch/look-next-his-own-a.jpg**

![twitch/look-next-his-own-a.jpg](twitch/look-next-his-own-a.jpg)

**twitch/look-next-his-own-b.jpg**

![twitch/look-next-his-own-b.jpg](twitch/look-next-his-own-b.jpg)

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

**twitch/stream-1-sheet-22.jpg**

![twitch/stream-1-sheet-22.jpg](twitch/stream-1-sheet-22.jpg)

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

**pictures/10-ACE-3-replay.jpg**

![pictures/10-ACE-3-replay.jpg](pictures/10-ACE-3-replay.jpg)

**pictures/11-BLOCK-1-just-tapped.jpg**

![pictures/11-BLOCK-1-just-tapped.jpg](pictures/11-BLOCK-1-just-tapped.jpg)

**pictures/11-BLOCK-2-pop-up.jpg**

![pictures/11-BLOCK-2-pop-up.jpg](pictures/11-BLOCK-2-pop-up.jpg)

**pictures/11-BLOCK-3-replay.jpg**

![pictures/11-BLOCK-3-replay.jpg](pictures/11-BLOCK-3-replay.jpg)

**pictures/12-WOW-1-just-tapped.jpg**

![pictures/12-WOW-1-just-tapped.jpg](pictures/12-WOW-1-just-tapped.jpg)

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

**pictures/14c-message-box.jpg**

![pictures/14c-message-box.jpg](pictures/14c-message-box.jpg)

**pictures/14d-message.jpg**

![pictures/14d-message.jpg](pictures/14d-message.jpg)

**pictures/14e-sun-mode.jpg**

![pictures/14e-sun-mode.jpg](pictures/14e-sun-mode.jpg)

**pictures/15-after-undo.jpg**

![pictures/15-after-undo.jpg](pictures/15-after-undo.jpg)

**pictures/17-camera-back.jpg**

![pictures/17-camera-back.jpg](pictures/17-camera-back.jpg)

**pictures/18-BOOM-again-1-just-tapped.jpg**

![pictures/18-BOOM-again-1-just-tapped.jpg](pictures/18-BOOM-again-1-just-tapped.jpg)

**pictures/18-BOOM-again-2-pop-up.jpg**

![pictures/18-BOOM-again-2-pop-up.jpg](pictures/18-BOOM-again-2-pop-up.jpg)

**pictures/18-BOOM-again-3-replay.jpg**

![pictures/18-BOOM-again-3-replay.jpg](pictures/18-BOOM-again-3-replay.jpg)

**pictures/18a-set-winner.jpg**

![pictures/18a-set-winner.jpg](pictures/18a-set-winner.jpg)

**pictures/18b-replays-by-themselves.jpg**

![pictures/18b-replays-by-themselves.jpg](pictures/18b-replays-by-themselves.jpg)

**pictures/18c-ACE-set-2-1-just-tapped.jpg**

![pictures/18c-ACE-set-2-1-just-tapped.jpg](pictures/18c-ACE-set-2-1-just-tapped.jpg)

**pictures/18c-set-2-names.jpg**

![pictures/18c-set-2-names.jpg](pictures/18c-set-2-names.jpg)

**pictures/18d-deciding-set.jpg**

![pictures/18d-deciding-set.jpg](pictures/18d-deciding-set.jpg)

**pictures/18e-match-end.jpg**

![pictures/18e-match-end.jpg](pictures/18e-match-end.jpg)

**pictures/18f-best-plays.jpg**

![pictures/18f-best-plays.jpg](pictures/18f-best-plays.jpg)

**pictures/18f2-share-while-live.jpg**

![pictures/18f2-share-while-live.jpg](pictures/18f2-share-while-live.jpg)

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

**pictures/19d-next-countdown.jpg**

![pictures/19d-next-countdown.jpg](pictures/19d-next-countdown.jpg)

**pictures/20-ended.jpg**

![pictures/20-ended.jpg](pictures/20-ended.jpg)

**pictures/20b-practice.jpg**

![pictures/20b-practice.jpg](pictures/20b-practice.jpg)

**pictures/21-other-size-court.jpg**

![pictures/21-other-size-court.jpg](pictures/21-other-size-court.jpg)

**pictures/22-BOOM-other-size-2-pop-up.jpg**

![pictures/22-BOOM-other-size-2-pop-up.jpg](pictures/22-BOOM-other-size-2-pop-up.jpg)

**pictures/22b-share.jpg**

![pictures/22b-share.jpg](pictures/22b-share.jpg)

**pictures/23-opened-again.jpg**

![pictures/23-opened-again.jpg](pictures/23-opened-again.jpg)

**pictures/24a-add-match.jpg**

![pictures/24a-add-match.jpg](pictures/24a-add-match.jpg)

**pictures/24c-add-match-filled-in.jpg**

![pictures/24c-add-match-filled-in.jpg](pictures/24c-add-match-filled-in.jpg)

**pictures/24d-matches-with-his-own.jpg**

![pictures/24d-matches-with-his-own.jpg](pictures/24d-matches-with-his-own.jpg)

**pictures/24e-next-with-his-own.jpg**

![pictures/24e-next-with-his-own.jpg](pictures/24e-next-with-his-own.jpg)

**pictures/24f-BOOM-his-own-1-just-tapped.jpg**

![pictures/24f-BOOM-his-own-1-just-tapped.jpg](pictures/24f-BOOM-his-own-1-just-tapped.jpg)

**pictures/24f-BOOM-his-own-2-pop-up.jpg**

![pictures/24f-BOOM-his-own-2-pop-up.jpg](pictures/24f-BOOM-his-own-2-pop-up.jpg)

**pictures/24f-BOOM-his-own-3-replay.jpg**

![pictures/24f-BOOM-his-own-3-replay.jpg](pictures/24f-BOOM-his-own-3-replay.jpg)

**pictures/mac-desktop-at-end.jpg**

![pictures/mac-desktop-at-end.jpg](pictures/mac-desktop-at-end.jpg)

**pictures/mac-desktop-at-start.jpg**

![pictures/mac-desktop-at-start.jpg](pictures/mac-desktop-at-start.jpg)
