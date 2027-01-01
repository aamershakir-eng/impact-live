# Test results, arm64

```
Impact Live, test in the iPad simulator
machine:       arm64, macOS 26.7.3, run 89, commit f91b894
finished:      2027-01-01 04:53 UTC
job:           success
test reached:  35 of 35 steps were tried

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

Part full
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
-rw-r--r--  1 runner  staff   212878 Jan  1 04:31 control.html
-rw-r--r--  1 runner  staff    14377 Jan  1 04:31 fan-frame.png
-rw-r--r--  1 runner  staff    15653 Jan  1 04:31 fan-sign.png
-rw-r--r--  1 runner  staff   104081 Jan  1 04:31 friend.html
-rw-r--r--  1 runner  staff    12179 Jan  1 04:31 label-fans-big.png
-rw-r--r--  1 runner  staff     5212 Jan  1 04:31 label-fans.png
-rw-r--r--  1 runner  staff    13307 Jan  1 04:31 label-interview.png
-rw-r--r--  1 runner  staff     3136 Jan  1 04:31 label-live.png
-rw-r--r--  1 runner  staff    25230 Jan  1 04:31 overlay.html
-rw-r--r--  1 runner  staff  1463589 Jan  1 04:31 Replay-short-in.mp4
-rw-r--r--  1 runner  staff  1212404 Jan  1 04:31 Replay-short-out.mp4
-rw-r--r--  1 runner  staff   857389 Jan  1 04:31 scoreboard.html
-rw-r--r--  1 runner  staff  2829651 Jan  1 04:31 screens.html
-rw-r--r--  1 runner  staff     7022 Jan  1 04:31 tag-fans.png
-rw-r--r--  1 runner  staff     8299 Jan  1 04:31 tag-interview.png
-rw-r--r--  1 runner  staff     4706 Jan  1 04:31 tag-live.png
-rw-r--r--  1 runner  staff    26174 Jan  1 04:31 two-bg.jpg

Problems the test saw:
none
```

## What Twitch got
```
twitch-1.flv: 95.2 MB
Duration: 00:15:05.34, start: 0.000000, bitrate: 840 kb/s
Stream #0:0: Video: h264 (Main), yuv420p(tv, bt709, progressive), 854x480 [SAR 1:1 DAR 427:240], 512 kb/s, 30 fps, 30 tbr, 1k tbn, start 1.966000
Stream #0:1: Audio: aac (LC), 48000 Hz, stereo, fltp, 65 kb/s
pieces older than live (replays): 19
   6:16.7 to 6:17.8: REPLAY from 1.8 s before live, camera clock 6:42.2 to 6:43.2
   6:57.4 to 6:59.9: REPLAY from 382.0 s before live, camera clock 1:02.6 to 1:05.0
   7:24.3 to 7:30.0: REPLAY from 8.2 s before live, camera clock 7:43.1 to 7:49.0
   7:36.6 to 7:41.0: REPLAY from 8.2 s before live, camera clock 7:55.6 to 7:59.9
   8:52.8 to 8:54.1: REPLAY from 266.2 s before live, camera clock 4:52.9 to 4:55.0
   8:56.1 to 8:57.3: REPLAY from 266.0 s before live, camera clock 4:57.1 to 4:58.5
   8:57.4 to 8:58.6: REPLAY from 265.9 s before live, camera clock 4:58.5 to 4:59.8
   9:41.9 to 9:43.5: REPLAY from 263.7 s before live, camera clock 5:45.1 to 5:46.9
   10:55.9 to 11:03.8: REPLAY from 262.7 s before live, camera clock 7:00.3 to 7:08.2
   11:05.0 to 11:11.4: REPLAY from 262.7 s before live, camera clock 7:09.3 to 7:15.8
   11:19.0 to 11:20.3: REPLAY from 262.7 s before live, camera clock 7:23.4 to 7:24.7
   11:22.7 to 11:32.6: REPLAY from 262.7 s before live, camera clock 7:27.1 to 7:37.0
   11:32.7 to 11:42.9: REPLAY from 261.7 s before live, camera clock 7:38.1 to 7:48.3
   12:03.5 to 12:05.1: REPLAY from 256.7 s before live, camera clock 0:13.8 to 0:15.6
   12:22.6 to 12:24.3: REPLAY from 255.6 s before live, camera clock 0:33.9 to 0:35.8
   12:31.9 to 12:33.0: REPLAY from 255.3 s before live, camera clock 0:43.7 to 0:44.8
   12:33.9 to 12:35.2: REPLAY from 255.1 s before live, camera clock 0:45.8 to 0:47.2
   14:42.6 to 14:56.9: REPLAY from 2.4 s before live, camera clock 7:07.3 to 7:21.6
   15:03.7 to 15:04.9: REPLAY from 1.9 s before live, camera clock 7:29.0 to 7:30.1
BOOM tone (1000 Hz): 0:39.8 to 0:41.4 at -18 dB; 1:12.6 to 1:14.2 at -18 dB; 1:33.2 to 1:34.8 at -18 dB; 1:53.5 to 1:55.1 at -18 dB; 2:15.3 to 2:16.8 at -18 dB; 5:00.7 to 5:02.3 at -18 dB; 5:18.5 to 5:20.1 at -18 dB; 5:53.0 to 5:54.6 at -18 dB; 10:33.4 to 10:35.0 at -18 dB; 11:31.3 to 11:32.9 at -18 dB; 14:12.1 to 14:13.7 at -18 dB
iPad microphone (300 Hz, must never be there): 0:39.8 to 0:41.4 at -47 dB; 1:12.7 to 1:14.2 at -47 dB; 1:33.3 to 1:34.8 at -47 dB; 1:53.6 to 1:55.1 at -47 dB; 2:15.3 to 2:16.8 at -47 dB; 5:00.8 to 5:02.3 at -47 dB; 5:10.6 to 5:10.7 at -55 dB; 5:12.5 to 5:12.7 at -50 dB; 5:13.6 to 5:13.7 at -53 dB; 5:14.5 to 5:14.7 at -51 dB; 5:15.5 to 5:15.6 at -52 dB; 5:16.5 to 5:16.7 at -47 dB; 5:17.5 to 5:17.7 at -48 dB; 5:18.6 to 5:20.1 at -47 dB; 5:20.6 to 5:20.7 at -50 dB; 5:21.6 to 5:21.7 at -53 dB; 5:22.5 to 5:22.7 at -51 dB; 5:23.5 to 5:23.6 at -52 dB; 5:24.5 to 5:24.7 at -47 dB; 5:25.5 to 5:25.7 at -48 dB; 5:26.6 to 5:26.7 at -55 dB; 5:28.5 to 5:28.7 at -50 dB; 5:29.5 to 5:29.6 at -52 dB; 5:41.8 to 5:42.0 at -52 dB; 5:42.8 to 5:43.0 at -51 dB; 5:43.8 to 5:44.0 at -48 dB; 5:44.8 to 5:45.0 at -50 dB; 5:45.8 to 5:46.0 at -49 dB; 5:46.8 to 5:47.0 at -47 dB; 5:47.9 to 5:48.0 at -52 dB; 5:49.8 to 5:50.0 at -52 dB; 5:50.8 to 5:51.0 at -51 dB; 5:51.8 to 5:52.0 at -48 dB; 5:52.8 to 5:54.5 at -47 dB; 5:54.8 to 5:55.0 at -52 dB; 5:55.9 to 5:56.0 at -52 dB; 5:57.8 to 5:58.0 at -51 dB; 5:58.8 to 5:59.0 at -51 dB; 5:59.8 to 6:00.0 at -48 dB; 6:00.8 to 6:01.0 at -49 dB; 6:01.8 to 6:02.0 at -49 dB; 6:03.2 to 6:03.4 at -52 dB; 6:04.1 to 6:04.2 at -54 dB; 10:33.4 to 10:35.0 at -47 dB; 11:31.3 to 11:32.9 at -47 dB; 14:12.1 to 14:13.7 at -47 dB
sound of the fans' phone (1700 Hz, must never be there): 0:40.2 to 0:41.2 at -49 dB; 1:12.7 to 1:14.1 at -49 dB; 1:33.3 to 1:34.6 at -49 dB; 1:53.6 to 1:55.0 at -49 dB; 2:15.4 to 2:16.8 at -49 dB; 5:00.8 to 5:02.2 at -49 dB; 5:18.6 to 5:19.9 at -49 dB; 5:53.1 to 5:54.5 at -49 dB; 10:33.6 to 10:34.8 at -49 dB; 11:31.5 to 11:32.7 at -49 dB; 14:12.2 to 14:13.6 at -49 dB
GoPro sound (600 Hz, only while court sound is on): 5:10.5 to 5:10.7 at -16 dB; 5:11.5 to 5:11.7 at -15 dB; 5:12.5 to 5:12.7 at -15 dB; 5:13.5 to 5:13.7 at -16 dB; 5:14.5 to 5:14.7 at -15 dB; 5:15.5 to 5:15.7 at -15 dB; 5:16.5 to 5:16.7 at -15 dB; 5:17.5 to 5:17.7 at -15 dB; 5:18.5 to 5:18.7 at -17 dB; 5:19.5 to 5:19.7 at -28 dB; 5:20.5 to 5:20.7 at -16 dB; 5:21.5 to 5:21.7 at -16 dB; 5:22.5 to 5:22.7 at -15 dB; 5:23.5 to 5:23.7 at -15 dB; 5:24.5 to 5:24.7 at -15 dB; 5:25.5 to 5:25.7 at -15 dB; 5:26.5 to 5:26.7 at -16 dB; 5:27.5 to 5:27.7 at -15 dB; 5:28.5 to 5:28.7 at -15 dB; 5:29.5 to 5:29.6 at -26 dB; 5:40.8 to 5:41.0 at -15 dB; 5:41.8 to 5:42.0 at -14 dB; 5:42.8 to 5:43.0 at -15 dB; 5:43.8 to 5:43.9 at -15 dB; 5:44.8 to 5:45.0 at -14 dB; 5:45.8 to 5:46.0 at -15 dB; 5:46.8 to 5:47.0 at -14 dB; 5:47.8 to 5:47.9 at -14 dB; 5:48.8 to 5:49.0 at -14 dB; 5:49.8 to 5:49.9 at -14 dB; 5:50.8 to 5:51.0 at -15 dB; 5:51.8 to 5:51.9 at -15 dB; 5:52.8 to 5:53.0 at -14 dB; 5:53.8 to 5:53.9 at -27 dB; 5:54.8 to 5:54.9 at -19 dB; 5:55.8 to 5:55.9 at -14 dB; 5:56.8 to 5:57.0 at -14 dB; 5:57.8 to 5:57.9 at -14 dB; 5:58.8 to 5:59.0 at -15 dB; 5:59.8 to 5:59.9 at -15 dB; 6:00.8 to 6:00.9 at -14 dB; 6:01.8 to 6:02.0 at -15 dB; 6:03.2 to 6:03.4 at -22 dB; 6:04.1 to 6:04.4 at -27 dB
court sound around BOOM at 5:18.5: -15 dB before, -28 dB during, -15 dB after: quieter and back
court sound around BOOM at 5:53.0: -14 dB before, -27 dB during, -14 dB after: quieter and back
volumedetect 0:38.8 to 0:42.4: mean_volume: -21.8 dB, max_volume: -11.2 dB
volumedetect 1:11.6 to 1:15.2: mean_volume: -21.8 dB, max_volume: -12.8 dB
volumedetect 1:32.2 to 1:35.8: mean_volume: -21.8 dB, max_volume: -12.8 dB
volumedetect 1:52.5 to 1:56.1: mean_volume: -21.8 dB, max_volume: -12.8 dB
picture standing still for 0.3 s or more: 53 times, 224.3 s in all: 0:02.0 (2.0 s), 0:04.0 (1.8 s), 4:44.8 (12.8 s), 5:37.1 (13.5 s), 6:10.3 (0.3 s), 6:10.6 (0.7 s), 6:18.5 (0.3 s), 6:19.6 (0.4 s), 6:20.1 (0.5 s), 6:21.3 (0.5 s), 6:24.5 (0.4 s), 6:26.5 (0.3 s), 6:31.0 (0.3 s), 6:34.0 (0.5 s), 7:09.4 (2.5 s), 7:41.0 (0.8 s), 7:41.8 (0.3 s), 7:42.3 (0.3 s), 7:42.6 (1.1 s), 7:43.7 (3.6 s), 7:50.9 (0.4 s), 7:51.3 (0.5 s), 7:51.9 (3.2 s), 8:05.9 (14.9 s), 8:49.4 (0.3 s), 8:49.9 (0.3 s), 9:55.9 (0.3 s), 10:07.2 (0.4 s), 10:11.1 (0.4 s), 10:14.3 (0.9 s), 10:17.4 (0.3 s), 10:18.6 (2.0 s), 10:22.2 (0.6 s), 10:22.8 (0.5 s), 10:23.3 (1.2 s), 10:24.8 (0.3 s), 10:25.2 (0.7 s), 10:25.9 (0.3 s), 10:26.3 (0.3 s), 10:28.2 (0.4 s), 10:29.9 (0.9 s), 10:34.9 (6.5 s), 10:41.4 (6.0 s), 10:52.6 (2.5 s), 11:43.1 (0.6 s), 11:43.7 (1.4 s), 11:45.1 (4.8 s), 12:17.9 (0.3 s), 12:24.9 (1.9 s), 12:26.8 (3.3 s), 12:37.8 (6.3 s), 12:44.1 (4.5 s), 12:48.5 (114.1 s)
   Looks off, turn 1: 0 times, 0.0 s of 21 s
   Looks on, turn 2: 0 times, 0.0 s of 20 s
   Looks off, turn 3: 0 times, 0.0 s of 22 s
   Looks on, turn 4: 0 times, 0.0 s of 19 s
volumedetect whole stream: mean_volume: -33.1 dB, max_volume: -6.8 dB

twitch-2.flv: 0.4 MB
Duration: 00:00:04.97, start: 0.000000, bitrate: 585 kb/s
Stream #0:0: Video: h264 (Main), yuv420p(tv, bt709, progressive), 854x480 [SAR 1:1 DAR 427:240], 512 kb/s, 30 fps, 30 tbr, 1k tbn
Stream #0:1: Audio: aac (LC), 48000 Hz, stereo, fltp, 65 kb/s
pieces older than live (replays): 0
BOOM tone (1000 Hz): never
iPad microphone (300 Hz, must never be there): never
sound of the fans' phone (1700 Hz, must never be there): never
GoPro sound (600 Hz, only while court sound is on): never
court sound around BOOM: nothing to compare
picture standing still for 0.3 s or more: 0 times, 0.0 s in all: 
   Looks off, turn 1: 0 times, 0.0 s of 21 s
   Looks on, turn 2: 0 times, 0.0 s of 20 s
   Looks off, turn 3: 0 times, 0.0 s of 22 s
   Looks on, turn 4: 0 times, 0.0 s of 19 s
volumedetect whole stream: mean_volume: -91.0 dB, max_volume: -91.0 dB

twitch-3.flv: 2.3 MB
Duration: 00:00:23.83, start: 0.000000, bitrate: 773 kb/s
Stream #0:0: Video: h264 (Main), yuv420p(tv, bt709, progressive), 1280x720 [SAR 1:1 DAR 16:9], 819 kb/s, 30 fps, 30 tbr, 1k tbn
Stream #0:1: Audio: aac (LC), 48000 Hz, stereo, fltp, 98 kb/s
pieces older than live (replays): 0
BOOM tone (1000 Hz): 0:06.0 to 0:07.5 at -18 dB
iPad microphone (300 Hz, must never be there): never
sound of the fans' phone (1700 Hz, must never be there): never
GoPro sound (600 Hz, only while court sound is on): never
court sound around BOOM: nothing to compare
volumedetect 0:05.0 to 0:08.5: mean_volume: -26.6 dB, max_volume: -14.7 dB
picture standing still for 0.3 s or more: 3 times, 1.0 s in all: 0:22.2 (0.3 s), 0:22.7 (0.4 s), 0:23.2 (0.3 s)
   Looks off, turn 1: 0 times, 0.0 s of 21 s
   Looks on, turn 2: 0 times, 0.0 s of 20 s
   Looks off, turn 3: 0 times, 0.0 s of 22 s
   Looks on, turn 4: 0 times, 0.0 s of 19 s
volumedetect whole stream: mean_volume: -27.1 dB, max_volume: -14.7 dB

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

**twitch/look-bracket-a.jpg**

![twitch/look-bracket-a.jpg](twitch/look-bracket-a.jpg)

**twitch/look-bracket-b.jpg**

![twitch/look-bracket-b.jpg](twitch/look-bracket-b.jpg)

**twitch/look-camera-stopped-a.jpg**

![twitch/look-camera-stopped-a.jpg](twitch/look-camera-stopped-a.jpg)

**twitch/look-camera-stopped-b.jpg**

![twitch/look-camera-stopped-b.jpg](twitch/look-camera-stopped-b.jpg)

**twitch/look-court-a.jpg**

![twitch/look-court-a.jpg](twitch/look-court-a.jpg)

**twitch/look-court-after-bracket-a.jpg**

![twitch/look-court-after-bracket-a.jpg](twitch/look-court-after-bracket-a.jpg)

**twitch/look-court-after-bracket-b.jpg**

![twitch/look-court-after-bracket-b.jpg](twitch/look-court-after-bracket-b.jpg)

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

**twitch/stream-1-sheet-23.jpg**

![twitch/stream-1-sheet-23.jpg](twitch/stream-1-sheet-23.jpg)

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

**pictures/11-BLOCK-2-pop-up.jpg**

![pictures/11-BLOCK-2-pop-up.jpg](pictures/11-BLOCK-2-pop-up.jpg)

**pictures/12-WOW-1-just-tapped.jpg**

![pictures/12-WOW-1-just-tapped.jpg](pictures/12-WOW-1-just-tapped.jpg)

**pictures/12-WOW-2-pop-up.jpg**

![pictures/12-WOW-2-pop-up.jpg](pictures/12-WOW-2-pop-up.jpg)

**pictures/12b-again.jpg**

![pictures/12b-again.jpg](pictures/12b-again.jpg)

**pictures/13-reel-1.jpg**

![pictures/13-reel-1.jpg](pictures/13-reel-1.jpg)

**pictures/13-reel-2.jpg**

![pictures/13-reel-2.jpg](pictures/13-reel-2.jpg)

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

**pictures/18c-ACE-set-2-1-just-tapped.jpg**

![pictures/18c-ACE-set-2-1-just-tapped.jpg](pictures/18c-ACE-set-2-1-just-tapped.jpg)

**pictures/18c-ACE-set-2-2-pop-up.jpg**

![pictures/18c-ACE-set-2-2-pop-up.jpg](pictures/18c-ACE-set-2-2-pop-up.jpg)

**pictures/18c-set-2-names.jpg**

![pictures/18c-set-2-names.jpg](pictures/18c-set-2-names.jpg)

**pictures/18d-deciding-set.jpg**

![pictures/18d-deciding-set.jpg](pictures/18d-deciding-set.jpg)

**pictures/18e-match-end.jpg**

![pictures/18e-match-end.jpg](pictures/18e-match-end.jpg)

**pictures/18f-best-plays.jpg**

![pictures/18f-best-plays.jpg](pictures/18f-best-plays.jpg)

**pictures/18f-bracket.jpg**

![pictures/18f-bracket.jpg](pictures/18f-bracket.jpg)

**pictures/18f2-share-while-live.jpg**

![pictures/18f2-share-while-live.jpg](pictures/18f2-share-while-live.jpg)

**pictures/18g-link.jpg**

![pictures/18g-link.jpg](pictures/18g-link.jpg)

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

**pictures/19-BOOM-after-drop-3-replay.jpg**

![pictures/19-BOOM-after-drop-3-replay.jpg](pictures/19-BOOM-after-drop-3-replay.jpg)

**pictures/19-BOOM-court-sound-on-2-pop-up.jpg**

![pictures/19-BOOM-court-sound-on-2-pop-up.jpg](pictures/19-BOOM-court-sound-on-2-pop-up.jpg)

**pictures/19-court-sound-on.jpg**

![pictures/19-court-sound-on.jpg](pictures/19-court-sound-on.jpg)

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

**pictures/mac-desktop-at-end.jpg**

![pictures/mac-desktop-at-end.jpg](pictures/mac-desktop-at-end.jpg)

**pictures/mac-desktop-at-start.jpg**

![pictures/mac-desktop-at-start.jpg](pictures/mac-desktop-at-start.jpg)
