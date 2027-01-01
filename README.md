# Test results, arm64

```
Impact Live, test in the iPad simulator
machine:       arm64, macOS 26.7.3, run 88, commit f91b894
finished:      2027-01-01 04:29 UTC
job:           success
test reached:  17 of 17 steps were tried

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

Part sound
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
-rw-r--r--  1 runner  staff   212878 Jan  1 04:12 control.html
-rw-r--r--  1 runner  staff    14377 Jan  1 04:12 fan-frame.png
-rw-r--r--  1 runner  staff    15653 Jan  1 04:12 fan-sign.png
-rw-r--r--  1 runner  staff   104081 Jan  1 04:12 friend.html
-rw-r--r--  1 runner  staff    12179 Jan  1 04:12 label-fans-big.png
-rw-r--r--  1 runner  staff     5212 Jan  1 04:12 label-fans.png
-rw-r--r--  1 runner  staff    13307 Jan  1 04:12 label-interview.png
-rw-r--r--  1 runner  staff     3136 Jan  1 04:12 label-live.png
-rw-r--r--  1 runner  staff    25230 Jan  1 04:12 overlay.html
-rw-r--r--  1 runner  staff  1463589 Jan  1 04:12 Replay-short-in.mp4
-rw-r--r--  1 runner  staff  1212404 Jan  1 04:12 Replay-short-out.mp4
-rw-r--r--  1 runner  staff   857389 Jan  1 04:12 scoreboard.html
-rw-r--r--  1 runner  staff  2829651 Jan  1 04:12 screens.html
-rw-r--r--  1 runner  staff     7022 Jan  1 04:12 tag-fans.png
-rw-r--r--  1 runner  staff     8299 Jan  1 04:12 tag-interview.png
-rw-r--r--  1 runner  staff     4706 Jan  1 04:12 tag-live.png
-rw-r--r--  1 runner  staff    26174 Jan  1 04:12 two-bg.jpg

Problems the test saw:
none
```

## What Twitch got
```
twitch-1.flv: 44.3 MB
Duration: 00:06:27.29, start: 0.000000, bitrate: 914 kb/s
Stream #0:0: Video: h264 (Main), yuv420p(tv, bt709, progressive), 854x480 [SAR 1:1 DAR 427:240], 512 kb/s, 30 fps, 30 tbr, 1k tbn
Stream #0:1: Audio: aac (LC), 48000 Hz, stereo, fltp, 65 kb/s
pieces older than live (replays): 0
BOOM tone (1000 Hz): 1:26.8 to 1:28.4 at -18 dB; 1:46.3 to 1:47.9 at -18 dB; 1:59.6 to 2:01.2 at -18 dB
iPad microphone (300 Hz, only while it is chosen): 0:48.3 to 0:48.4 at -48 dB; 0:49.3 to 0:49.5 at -48 dB; 0:50.3 to 0:50.5 at -50 dB; 0:51.3 to 0:51.5 at -46 dB; 0:53.0 to 0:53.1 at -54 dB; 0:54.0 to 0:54.1 at -54 dB; 0:54.6 to 0:54.7 at -54 dB; 0:55.6 to 0:55.7 at -54 dB; 0:56.2 to 1:00.3 at -34 dB; 1:01.3 to 1:01.5 at -47 dB; 1:02.3 to 1:02.5 at -47 dB; 1:04.3 to 1:04.4 at -47 dB; 1:05.3 to 1:10.1 at -34 dB; 1:10.6 to 1:10.7 at -54 dB; 1:11.6 to 1:11.7 at -54 dB; 1:12.2 to 1:12.3 at -54 dB; 1:13.2 to 1:13.3 at -54 dB; 1:13.7 to 1:13.8 at -53 dB; 1:26.9 to 1:28.4 at -47 dB; 1:41.0 to 1:41.1 at -55 dB; 1:41.4 to 1:41.5 at -54 dB; 1:42.0 to 1:42.1 at -54 dB; 1:42.6 to 1:42.7 at -55 dB; 1:43.0 to 1:43.1 at -54 dB; 1:43.6 to 1:43.7 at -54 dB; 1:44.2 to 1:44.3 at -55 dB; 1:44.6 to 1:44.7 at -54 dB; 1:45.2 to 1:45.3 at -54 dB; 1:45.8 to 1:45.9 at -55 dB; 1:46.2 to 1:47.8 at -47 dB; 1:48.4 to 1:48.5 at -54 dB; 1:49.0 to 1:49.1 at -55 dB; 1:49.4 to 1:49.5 at -54 dB; 1:50.0 to 1:50.1 at -54 dB; 1:50.6 to 1:50.7 at -55 dB; 1:51.0 to 1:51.1 at -54 dB; 1:51.6 to 1:51.7 at -54 dB; 1:52.2 to 1:52.3 at -55 dB; 1:52.6 to 1:52.7 at -54 dB; 1:53.2 to 1:53.3 at -54 dB; 1:53.8 to 1:54.2 at -52 dB; 1:54.9 to 1:55.0 at -50 dB; 1:55.8 to 1:56.0 at -51 dB; 1:57.4 to 1:57.6 at -47 dB; 1:58.4 to 1:58.6 at -49 dB; 1:59.4 to 2:01.2 at -45 dB; 2:01.5 to 2:01.6 at -54 dB; 2:02.4 to 2:02.6 at -49 dB; 2:03.4 to 2:03.6 at -47 dB; 2:05.4 to 2:05.6 at -47 dB; 2:06.4 to 2:06.6 at -49 dB; 2:07.4 to 2:07.6 at -54 dB; 2:08.4 to 2:08.6 at -46 dB; 2:09.4 to 2:09.6 at -51 dB; 2:10.4 to 2:10.6 at -49 dB; 2:11.4 to 2:11.6 at -47 dB; 2:16.4 to 2:16.6 at -46 dB; 2:17.4 to 2:17.6 at -51 dB; 2:18.4 to 2:18.6 at -49 dB; 2:19.4 to 2:19.6 at -47 dB; 2:21.4 to 2:21.6 at -47 dB; 2:22.4 to 2:22.6 at -49 dB; 2:23.4 to 2:23.6 at -54 dB; 2:24.4 to 2:24.6 at -46 dB; 2:25.4 to 2:25.6 at -51 dB; 2:26.4 to 2:26.6 at -49 dB; 2:27.4 to 2:27.6 at -47 dB; 2:29.4 to 2:29.6 at -47 dB; 2:30.4 to 2:30.6 at -49 dB; 2:31.4 to 2:31.6 at -54 dB; 2:32.4 to 2:32.6 at -46 dB; 2:33.4 to 2:33.6 at -51 dB; 2:34.4 to 2:34.6 at -49 dB; 2:35.4 to 2:35.6 at -47 dB; 2:38.2 to 2:38.3 at -48 dB; 2:39.1 to 2:39.3 at -49 dB; 2:40.1 to 2:40.2 at -49 dB; 2:43.1 to 2:43.3 at -45 dB; 2:44.1 to 2:44.3 at -53 dB; 2:44.7 to 2:44.9 at -48 dB; 2:46.7 to 3:19.1 at -34 dB; 3:19.6 to 3:19.7 at -55 dB; 3:20.6 to 3:20.7 at -54 dB; 3:21.2 to 3:21.3 at -55 dB; 3:22.2 to 3:22.3 at -54 dB; 3:22.8 to 3:22.9 at -55 dB; 3:23.8 to 3:23.9 at -54 dB; 3:24.4 to 3:24.5 at -55 dB; 3:25.4 to 3:25.5 at -54 dB; 3:26.0 to 3:26.1 at -55 dB; 3:27.0 to 3:27.1 at -54 dB; 3:27.6 to 3:27.7 at -55 dB; 3:28.6 to 3:28.7 at -54 dB; 3:29.2 to 3:29.3 at -55 dB; 3:30.2 to 3:30.3 at -54 dB; 3:30.8 to 3:30.9 at -55 dB; 3:31.8 to 3:31.9 at -54 dB; 3:32.7 to 3:32.8 at -54 dB; 3:34.3 to 3:34.4 at -54 dB; 3:35.9 to 3:36.0 at -54 dB; 3:37.5 to 3:37.6 at -54 dB; 3:39.1 to 3:39.2 at -54 dB; 3:40.7 to 3:40.8 at -54 dB; 3:42.3 to 3:42.4 at -54 dB; 3:43.9 to 3:44.0 at -54 dB; 3:46.2 to 3:46.3 at -54 dB; 3:46.8 to 3:46.9 at -55 dB; 3:47.8 to 3:47.9 at -54 dB; 3:48.2 to 3:48.3 at -53 dB; 4:05.4 to 4:05.5 at -54 dB; 4:06.0 to 4:06.1 at -55 dB; 4:07.0 to 4:07.1 at -54 dB; 4:07.6 to 4:07.7 at -55 dB; 4:08.6 to 4:08.7 at -54 dB; 5:44.9 to 5:45.1 at -50 dB; 5:46.9 to 5:47.0 at -49 dB; 5:47.9 to 5:48.1 at -49 dB; 5:49.7 to 5:49.8 at -55 dB; 5:50.3 to 5:50.4 at -54 dB; 5:51.3 to 5:51.4 at -55 dB; 5:51.9 to 5:52.0 at -54 dB; 5:53.1 to 5:53.2 at -54 dB; 5:54.0 to 5:54.1 at -54 dB; 5:55.0 to 5:55.1 at -50 dB; 5:57.0 to 5:57.1 at -55 dB; 5:59.3 to 5:59.4 at -55 dB; 5:59.9 to 6:00.0 at -54 dB; 6:04.7 to 6:04.8 at -54 dB; 6:05.7 to 6:06.2 at -45 dB; 6:07.0 to 6:07.2 at -50 dB; 6:08.0 to 6:08.1 at -52 dB; 6:09.1 to 6:09.2 at -54 dB; 6:10.0 to 6:10.1 at -54 dB; 6:11.0 to 6:11.1 at -50 dB; 6:12.1 to 6:12.5 at -54 dB; 6:19.4 to 6:19.5 at -54 dB; 6:19.8 to 6:19.9 at -54 dB; 6:20.4 to 6:20.5 at -54 dB; 6:21.0 to 6:21.1 at -54 dB; 6:21.4 to 6:21.5 at -54 dB
sound of the fans' phone (1700 Hz, only while it is chosen): 0:52.4 to 0:56.5 at -10 dB; 1:09.9 to 1:13.8 at -10 dB; 1:26.9 to 1:28.2 at -49 dB; 1:40.8 to 1:54.2 at -10 dB; 1:59.7 to 2:01.1 at -48 dB; 3:18.8 to 3:48.3 at -10 dB; 4:05.3 to 4:08.9 at -10 dB; 4:20.8 to 4:22.9 at -10 dB; 5:48.9 to 5:52.4 at -10 dB; 5:58.5 to 6:00.6 at -10 dB; 6:04.2 to 6:06.0 at -10 dB; 6:11.3 to 6:12.5 at -10 dB; 6:19.0 to 6:21.9 at -10 dB
GoPro sound (600 Hz, only while court sound is on): 0:48.3 to 0:48.5 at -19 dB; 0:49.3 to 0:49.5 at -19 dB; 0:50.3 to 0:50.5 at -18 dB; 0:51.3 to 0:51.5 at -19 dB; 0:52.3 to 0:52.4 at -42 dB; 1:00.3 to 1:00.5 at -19 dB; 1:01.3 to 1:01.5 at -18 dB; 1:02.3 to 1:02.5 at -18 dB; 1:03.3 to 1:03.5 at -18 dB; 1:04.3 to 1:04.5 at -19 dB; 1:54.8 to 1:55.0 at -18 dB; 1:55.8 to 1:56.0 at -17 dB; 1:57.4 to 1:57.6 at -16 dB; 1:58.4 to 1:58.6 at -17 dB; 1:59.4 to 1:59.6 at -17 dB; 2:00.4 to 2:00.6 at -29 dB; 2:01.4 to 2:01.6 at -21 dB; 2:02.4 to 2:02.6 at -17 dB; 2:03.4 to 2:03.6 at -18 dB; 2:04.4 to 2:04.6 at -17 dB; 2:05.4 to 2:05.6 at -16 dB; 2:06.4 to 2:06.6 at -17 dB; 2:07.4 to 2:07.6 at -17 dB; 2:08.4 to 2:08.6 at -17 dB; 2:09.4 to 2:09.6 at -17 dB; 2:10.4 to 2:10.6 at -17 dB; 2:11.4 to 2:11.6 at -18 dB; 2:12.4 to 2:12.5 at -27 dB; 2:16.4 to 2:16.6 at -17 dB; 2:17.4 to 2:17.6 at -17 dB; 2:18.4 to 2:18.6 at -17 dB; 2:19.4 to 2:19.6 at -18 dB; 2:20.4 to 2:20.6 at -17 dB; 2:21.4 to 2:21.6 at -16 dB; 2:22.4 to 2:22.6 at -17 dB; 2:23.4 to 2:23.6 at -17 dB; 2:24.4 to 2:24.6 at -17 dB; 2:25.4 to 2:25.6 at -17 dB; 2:26.4 to 2:26.6 at -17 dB; 2:27.4 to 2:27.6 at -18 dB; 2:28.4 to 2:28.6 at -17 dB; 2:29.4 to 2:29.6 at -16 dB; 2:30.4 to 2:30.6 at -17 dB; 2:31.4 to 2:31.6 at -17 dB; 2:32.4 to 2:32.6 at -17 dB; 2:33.4 to 2:33.6 at -17 dB; 2:34.4 to 2:34.6 at -17 dB; 2:35.4 to 2:35.6 at -18 dB; 2:36.4 to 2:36.6 at -17 dB; 2:37.1 to 2:37.3 at -17 dB; 2:38.1 to 2:38.3 at -17 dB; 2:39.1 to 2:39.3 at -17 dB; 2:40.1 to 2:40.3 at -18 dB; 2:41.1 to 2:41.3 at -17 dB; 2:42.1 to 2:42.3 at -17 dB; 2:43.1 to 2:43.3 at -18 dB; 2:44.1 to 2:44.3 at -17 dB; 2:44.7 to 2:44.9 at -16 dB; 2:45.7 to 2:45.9 at -15 dB; 2:46.7 to 2:46.9 at -17 dB; 5:44.9 to 5:45.1 at -15 dB; 5:45.9 to 5:46.1 at -15 dB; 5:46.9 to 5:47.1 at -16 dB; 5:47.9 to 5:48.1 at -16 dB; 5:53.0 to 5:53.2 at -15 dB; 5:54.0 to 5:54.2 at -15 dB; 5:55.0 to 5:55.2 at -16 dB; 5:56.0 to 5:56.2 at -15 dB; 5:57.0 to 5:57.2 at -15 dB; 6:06.0 to 6:06.2 at -18 dB; 6:07.0 to 6:07.2 at -15 dB; 6:08.0 to 6:08.2 at -15 dB; 6:09.0 to 6:09.2 at -15 dB; 6:10.0 to 6:10.2 at -15 dB; 6:11.0 to 6:11.2 at -16 dB
court sound around BOOM at 1:59.6: -17 dB before, -29 dB during, -17 dB after: quieter and back
volumedetect 1:25.8 to 1:29.4: mean_volume: -21.2 dB, max_volume: -12.8 dB
volumedetect 1:45.3 to 1:48.9: mean_volume: -12.4 dB, max_volume: -4.0 dB
volumedetect 1:58.6 to 2:02.2: mean_volume: -20.2 dB, max_volume: -7.3 dB
picture standing still for 0.3 s or more: 6 times, 6.9 s in all: 0:00.2 (0.5 s), 0:00.7 (1.1 s), 0:02.0 (2.0 s), 0:04.0 (2.4 s), 1:30.6 (0.3 s), 1:56.9 (0.6 s)
volumedetect whole stream: mean_volume: -17.6 dB, max_volume: -4.0 dB

twitch-2.flv: 34.9 MB
Duration: 00:04:42.62, start: 0.000000, bitrate: 987 kb/s
Stream #0:0: Video: h264 (Main), yuv420p(tv, bt709, progressive), 854x480 [SAR 1:1 DAR 427:240], 512 kb/s, 30 fps, 30 tbr, 1k tbn, start 1.866000
Stream #0:1: Audio: aac (LC), 48000 Hz, stereo, fltp, 65 kb/s
pieces older than live (replays): 10
   1:44.0 to 1:45.1: REPLAY from 3.5 s before live, camera clock 0:34.6 to 0:36.0
   1:46.4 to 1:48.4: REPLAY from 3.4 s before live, camera clock 0:37.3 to 0:39.4
   1:51.5 to 1:52.8: REPLAY from 3.2 s before live, camera clock 0:42.6 to 0:44.0
   1:52.9 to 1:54.3: REPLAY from 3.0 s before live, camera clock 0:44.0 to 0:45.7
   1:57.2 to 1:58.3: REPLAY from 2.9 s before live, camera clock 0:48.6 to 0:49.8
   1:58.4 to 2:00.1: REPLAY from 2.7 s before live, camera clock 0:49.8 to 0:51.8
   2:03.4 to 2:05.1: REPLAY from 2.5 s before live, camera clock 0:55.1 to 0:57.0
   2:12.1 to 2:15.6: REPLAY from 4.5 s before live, camera clock 1:02.0 to 1:05.5
   2:43.4 to 2:47.6: REPLAY from 4.5 s before live, camera clock 1:33.2 to 1:37.5
   3:42.4 to 3:46.7: REPLAY from 1.6 s before live, camera clock 2:35.2 to 2:39.5
BOOM tone (1000 Hz): never
iPad microphone (300 Hz, only while it is chosen): 3:03.6 to 3:04.3 at -54 dB; 3:04.6 to 3:04.7 at -54 dB; 3:05.2 to 3:05.9 at -54 dB; 3:06.2 to 3:06.3 at -54 dB; 3:06.8 to 3:07.5 at -54 dB; 3:07.8 to 3:07.9 at -54 dB; 3:08.4 to 3:09.1 at -54 dB; 3:09.4 to 3:09.5 at -54 dB; 3:10.0 to 3:10.7 at -54 dB; 3:11.0 to 3:11.1 at -54 dB; 3:11.6 to 3:12.3 at -54 dB; 3:12.6 to 3:12.7 at -54 dB; 3:13.2 to 3:13.9 at -54 dB; 3:14.2 to 3:14.3 at -54 dB; 3:14.8 to 3:15.5 at -54 dB; 3:15.8 to 3:15.9 at -54 dB; 3:16.4 to 3:17.1 at -54 dB; 3:17.4 to 3:17.5 at -54 dB; 3:18.0 to 3:18.7 at -54 dB; 3:19.0 to 3:19.1 at -54 dB; 3:19.6 to 3:20.3 at -54 dB; 3:20.6 to 3:20.7 at -54 dB; 3:21.2 to 3:21.9 at -54 dB; 3:22.2 to 3:22.3 at -54 dB; 3:22.8 to 3:23.5 at -54 dB; 3:23.8 to 3:23.9 at -54 dB; 3:24.4 to 3:25.1 at -54 dB; 3:25.4 to 3:25.5 at -54 dB; 3:26.0 to 3:26.4 at -54 dB
sound of the fans' phone (1700 Hz, only while it is chosen): 3:03.0 to 3:26.5 at -10 dB
GoPro sound (600 Hz, only while court sound is on): never
court sound around BOOM: nothing to compare
picture standing still for 0.3 s or more: 19 times, 9.9 s in all: 1:04.5 (0.6 s), 1:05.1 (0.6 s), 1:05.7 (0.5 s), 1:06.2 (0.5 s), 1:06.7 (0.4 s), 1:07.1 (0.4 s), 1:07.4 (0.3 s), 1:35.0 (0.6 s), 1:37.5 (0.5 s), 1:39.9 (0.5 s), 1:43.7 (0.3 s), 2:06.4 (0.3 s), 2:10.0 (2.2 s), 4:15.9 (0.5 s), 4:16.4 (0.4 s), 4:16.8 (0.4 s), 4:17.2 (0.4 s), 4:17.6 (0.3 s), 4:17.9 (0.3 s)
volumedetect whole stream: mean_volume: -20.6 dB, max_volume: -4.3 dB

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

**pictures/01-home-no-camera.jpg**

![pictures/01-home-no-camera.jpg](pictures/01-home-no-camera.jpg)

**pictures/02-home-camera-on.jpg**

![pictures/02-home-camera-on.jpg](pictures/02-home-camera-on.jpg)

**pictures/04-live-soon.jpg**

![pictures/04-live-soon.jpg](pictures/04-live-soon.jpg)

**pictures/20-ended.jpg**

![pictures/20-ended.jpg](pictures/20-ended.jpg)

**pictures/mac-desktop-at-end.jpg**

![pictures/mac-desktop-at-end.jpg](pictures/mac-desktop-at-end.jpg)

**pictures/mac-desktop-at-start.jpg**

![pictures/mac-desktop-at-start.jpg](pictures/mac-desktop-at-start.jpg)

**pictures/n1-sound-off.jpg**

![pictures/n1-sound-off.jpg](pictures/n1-sound-off.jpg)

**pictures/n2-sound-gopro.jpg**

![pictures/n2-sound-gopro.jpg](pictures/n2-sound-gopro.jpg)

**pictures/n2-sound-ipad.jpg**

![pictures/n2-sound-ipad.jpg](pictures/n2-sound-ipad.jpg)

**pictures/n2-sound-phone.jpg**

![pictures/n2-sound-phone.jpg](pictures/n2-sound-phone.jpg)

**pictures/n6-the-phone-took-the-sound.jpg**

![pictures/n6-the-phone-took-the-sound.jpg](pictures/n6-the-phone-took-the-sound.jpg)

**pictures/n7-ended.jpg**

![pictures/n7-ended.jpg](pictures/n7-ended.jpg)

**pictures/n7-live-again.jpg**

![pictures/n7-live-again.jpg](pictures/n7-live-again.jpg)

**pictures/p02-phone-connected-buttons.jpg**

![pictures/p02-phone-connected-buttons.jpg](pictures/p02-phone-connected-buttons.jpg)

**pictures/s01-court.jpg**

![pictures/s01-court.jpg](pictures/s01-court.jpg)
