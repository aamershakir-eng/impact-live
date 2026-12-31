# Test results, x86_64

```
Impact Live, test in the iPad simulator
machine:       x86_64, macOS 26.7.3, run 76, commit d026ee0
finished:      2026-12-31 20:43 UTC
job:           failure
test reached:  all 21 steps were tried

Steps of the job (success, failure, skipped):
  success    ready
  success    app
  success    inside
  success    tools
  failure    play
  success    look

Exit codes:
look 0

Part core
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
-rw-r--r--  1 runner  staff   185220 Dec 31 20:28 control.html
-rw-r--r--  1 runner  staff    89843 Dec 31 20:28 friend.html
-rw-r--r--  1 runner  staff    13307 Dec 31 20:28 label-interview.png
-rw-r--r--  1 runner  staff     3136 Dec 31 20:28 label-live.png
-rw-r--r--  1 runner  staff     8610 Dec 31 20:28 overlay.html
-rw-r--r--  1 runner  staff  1463589 Dec 31 20:28 Replay-short-in.mp4
-rw-r--r--  1 runner  staff  1212404 Dec 31 20:28 Replay-short-out.mp4
-rw-r--r--  1 runner  staff   845754 Dec 31 20:28 scoreboard.html
-rw-r--r--  1 runner  staff  2466761 Dec 31 20:28 screens.html

Problems the test saw:
not seen: 12-WOW replay on stream
```

## What Twitch got
```
twitch-1.flv: 28.1 MB
Duration: 00:05:20.79, start: 0.000000, bitrate: 700 kb/s
Stream #0:0: Video: h264 (Main), yuv420p(tv, bt709, progressive), 854x480 [SAR 1:1 DAR 427:240], 512 kb/s, 30 fps, 30 tbr, 1k tbn, start 2.033000
Stream #0:1: Audio: aac (LC), 48000 Hz, stereo, fltp, 65 kb/s
pieces older than live (replays): 5
   0:45.1 to 0:46.3: REPLAY from 1.4 s before live, camera clock 0:59.8 to 1:01.0
   0:47.3 to 0:51.7: REPLAY from 1.5 s before live, camera clock 1:01.9 to 1:06.3
   1:03.4 to 1:04.6: REPLAY from 1.4 s before live, camera clock 1:18.0 to 1:19.3
   1:08.0 to 1:09.8: REPLAY from 1.4 s before live, camera clock 1:22.6 to 1:24.5
   1:10.4 to 1:11.6: REPLAY from 1.4 s before live, camera clock 1:25.0 to 1:26.3
BOOM tone (1000 Hz): 0:32.0 to 0:33.6 at -18 dB; 3:13.1 to 3:14.7 at -18 dB; 3:31.2 to 3:32.8 at -18 dB; 4:09.2 to 4:10.8 at -18 dB
iPad microphone (300 Hz, must never be there): 0:32.1 to 0:33.6 at -47 dB; 3:13.1 to 3:14.7 at -47 dB; 3:26.2 to 3:26.3 at -49 dB; 3:27.2 to 3:27.6 at -46 dB; 3:29.4 to 3:29.6 at -49 dB; 3:30.4 to 3:30.6 at -47 dB; 3:31.2 to 3:32.7 at -47 dB; 3:33.4 to 3:33.6 at -49 dB; 3:34.4 to 3:34.6 at -54 dB; 3:35.4 to 3:35.6 at -49 dB; 3:37.4 to 3:37.6 at -49 dB; 3:38.6 to 3:38.7 at -52 dB; 3:39.5 to 3:39.7 at -51 dB; 3:40.5 to 3:40.7 at -46 dB; 3:41.5 to 3:41.7 at -51 dB; 3:42.5 to 3:42.7 at -48 dB; 3:43.5 to 3:43.7 at -47 dB; 3:45.0 to 3:45.2 at -47 dB; 3:56.7 to 3:56.8 at -48 dB; 3:57.6 to 3:57.8 at -45 dB; 3:58.6 to 3:58.8 at -51 dB; 3:59.6 to 3:59.8 at -47 dB; 4:00.6 to 4:00.8 at -50 dB; 4:02.6 to 4:02.8 at -45 dB; 4:03.6 to 4:03.8 at -51 dB; 4:04.6 to 4:04.8 at -48 dB; 4:05.6 to 4:05.8 at -45 dB; 4:06.6 to 4:06.8 at -51 dB; 4:07.6 to 4:07.8 at -47 dB; 4:08.6 to 4:08.8 at -51 dB; 4:09.2 to 4:10.8 at -46 dB; 4:11.6 to 4:11.8 at -51 dB; 4:12.6 to 4:12.8 at -48 dB; 4:14.0 to 4:14.2 at -51 dB; 4:15.0 to 4:15.2 at -52 dB; 4:16.0 to 4:16.2 at -49 dB; 4:18.0 to 4:18.1 at -52 dB; 4:19.0 to 4:19.2 at -48 dB; 4:20.0 to 4:20.1 at -54 dB; 4:21.0 to 4:21.3 at -52 dB; 4:22.0 to 4:22.2 at -51 dB; 4:23.0 to 4:23.2 at -52 dB
GoPro sound (600 Hz, only while court sound is on): 3:25.2 to 3:25.4 at -20 dB; 3:26.2 to 3:26.4 at -20 dB; 3:27.2 to 3:27.6 at -20 dB; 3:28.4 to 3:28.6 at -16 dB; 3:29.4 to 3:29.6 at -16 dB; 3:30.4 to 3:30.6 at -16 dB; 3:31.4 to 3:31.6 at -28 dB; 3:32.4 to 3:32.6 at -29 dB; 3:33.4 to 3:33.6 at -17 dB; 3:34.4 to 3:34.6 at -16 dB; 3:35.4 to 3:35.6 at -17 dB; 3:36.4 to 3:36.6 at -16 dB; 3:37.4 to 3:37.6 at -16 dB; 3:38.5 to 3:38.7 at -16 dB; 3:39.5 to 3:39.7 at -16 dB; 3:40.5 to 3:40.7 at -17 dB; 3:41.5 to 3:41.7 at -16 dB; 3:42.5 to 3:42.7 at -16 dB; 3:43.5 to 3:43.7 at -17 dB; 3:45.0 to 3:45.2 at -17 dB; 3:56.6 to 3:56.7 at -15 dB; 3:57.6 to 3:57.8 at -15 dB; 3:58.6 to 3:58.8 at -14 dB; 3:59.6 to 3:59.7 at -14 dB; 4:00.6 to 4:00.8 at -14 dB; 4:01.6 to 4:01.8 at -14 dB; 4:02.6 to 4:02.8 at -15 dB; 4:03.6 to 4:03.7 at -15 dB; 4:04.6 to 4:04.7 at -14 dB; 4:05.6 to 4:05.8 at -15 dB; 4:06.6 to 4:06.8 at -14 dB; 4:07.6 to 4:07.7 at -14 dB; 4:08.6 to 4:08.8 at -14 dB; 4:09.6 to 4:09.7 at -26 dB; 4:10.6 to 4:10.7 at -27 dB; 4:11.6 to 4:11.7 at -15 dB; 4:12.6 to 4:12.7 at -14 dB; 4:14.0 to 4:14.2 at -15 dB; 4:15.0 to 4:15.2 at -15 dB; 4:16.0 to 4:16.2 at -15 dB; 4:17.0 to 4:17.2 at -15 dB; 4:18.0 to 4:18.2 at -16 dB; 4:19.0 to 4:19.2 at -16 dB; 4:20.0 to 4:20.2 at -15 dB; 4:21.0 to 4:21.2 at -16 dB; 4:22.0 to 4:22.2 at -15 dB; 4:23.0 to 4:23.2 at -15 dB
court sound around BOOM at 3:31.2: -16 dB before, -28 dB during, -16 dB after: quieter and back
court sound around BOOM at 4:09.2: -14 dB before, -26 dB during, -15 dB after: quieter and back
volumedetect 0:31.0 to 0:34.6: mean_volume: -91.0 dB, max_volume: -91.0 dB
volumedetect 3:12.1 to 3:15.7: mean_volume: -91.0 dB, max_volume: -91.0 dB
volumedetect 3:30.2 to 3:33.8: mean_volume: -91.0 dB, max_volume: -91.0 dB
volumedetect 4:08.2 to 4:11.8: mean_volume: -91.0 dB, max_volume: -91.0 dB
picture standing still for 0.3 s or more: 121 times, 86.7 s in all: 0:02.0 (2.0 s), 0:04.0 (2.0 s), 0:06.0 (0.6 s), 0:09.1 (0.5 s), 0:12.8 (0.3 s), 0:13.1 (0.4 s), 0:13.5 (0.4 s), 0:14.5 (0.5 s), 0:15.1 (0.3 s), 0:19.3 (0.3 s), 0:24.4 (0.3 s), 0:43.4 (1.7 s), 1:11.7 (0.3 s), 1:12.3 (0.3 s), 1:12.6 (0.3 s), 1:12.9 (0.3 s), 1:13.2 (0.3 s), 1:13.5 (0.3 s), 1:13.8 (0.3 s), 1:49.9 (0.4 s), 1:50.3 (0.3 s), 1:50.6 (0.4 s), 1:51.0 (0.3 s), 1:51.3 (0.3 s), 1:51.9 (0.3 s), 1:52.2 (0.3 s), 2:28.5 (0.3 s), 2:28.8 (0.4 s), 2:29.2 (0.4 s), 2:29.6 (0.4 s), 2:30.0 (0.4 s), 2:30.4 (0.4 s), 2:30.7 (0.3 s), 2:31.1 (0.3 s), 2:31.4 (0.3 s), 2:46.9 (0.3 s), 2:47.3 (0.4 s), 2:47.7 (0.6 s), 2:48.3 (0.5 s), 2:48.8 (0.5 s), 2:49.3 (0.4 s), 2:49.7 (0.4 s), 2:50.1 (0.4 s), 2:50.5 (0.4 s), 2:51.0 (0.4 s), 2:51.3 (0.3 s), 2:51.7 (0.3 s), 2:52.0 (0.3 s), 2:52.3 (0.3 s), 2:54.3 (0.4 s), 2:54.7 (0.5 s), 2:55.2 (0.5 s), 2:55.7 (0.5 s), 2:56.2 (0.4 s), 2:56.6 (0.4 s), 2:57.0 (0.4 s), 2:57.4 (0.4 s), 2:57.8 (0.3 s), 2:58.1 (0.3 s), 2:58.4 (0.3 s)
volumedetect whole stream: mean_volume: -29.9 dB, max_volume: -6.9 dB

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

**twitch/look-after-time-out-a.jpg**

![twitch/look-after-time-out-a.jpg](twitch/look-after-time-out-a.jpg)

**twitch/look-after-time-out-b.jpg**

![twitch/look-after-time-out-b.jpg](twitch/look-after-time-out-b.jpg)

**twitch/look-court-a.jpg**

![twitch/look-court-a.jpg](twitch/look-court-a.jpg)

**twitch/look-court-b.jpg**

![twitch/look-court-b.jpg](twitch/look-court-b.jpg)

**twitch/look-intro-a.jpg**

![twitch/look-intro-a.jpg](twitch/look-intro-a.jpg)

**twitch/look-intro-b.jpg**

![twitch/look-intro-b.jpg](twitch/look-intro-b.jpg)

**twitch/look-time-out-a.jpg**

![twitch/look-time-out-a.jpg](twitch/look-time-out-a.jpg)

**twitch/look-time-out-b.jpg**

![twitch/look-time-out-b.jpg](twitch/look-time-out-b.jpg)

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

**twitch/stream-1-sheet-8.jpg**

![twitch/stream-1-sheet-8.jpg](twitch/stream-1-sheet-8.jpg)

**pictures/01-home-no-camera.jpg**

![pictures/01-home-no-camera.jpg](pictures/01-home-no-camera.jpg)

**pictures/02-home-camera-on.jpg**

![pictures/02-home-camera-on.jpg](pictures/02-home-camera-on.jpg)

**pictures/05-live-court.jpg**

![pictures/05-live-court.jpg](pictures/05-live-court.jpg)

**pictures/07-points-on-their-way.jpg**

![pictures/07-points-on-their-way.jpg](pictures/07-points-on-their-way.jpg)

**pictures/09-BOOM-3-replay.jpg**

![pictures/09-BOOM-3-replay.jpg](pictures/09-BOOM-3-replay.jpg)

**pictures/10-ACE-3-replay.jpg**

![pictures/10-ACE-3-replay.jpg](pictures/10-ACE-3-replay.jpg)

**pictures/12-WOW-1-just-tapped.jpg**

![pictures/12-WOW-1-just-tapped.jpg](pictures/12-WOW-1-just-tapped.jpg)

**pictures/12b-again.jpg**

![pictures/12b-again.jpg](pictures/12b-again.jpg)

**pictures/13-reel-1.jpg**

![pictures/13-reel-1.jpg](pictures/13-reel-1.jpg)

**pictures/13-reel-2.jpg**

![pictures/13-reel-2.jpg](pictures/13-reel-2.jpg)

**pictures/17-camera-back.jpg**

![pictures/17-camera-back.jpg](pictures/17-camera-back.jpg)

**pictures/19-BOOM-after-drop-1-just-tapped.jpg**

![pictures/19-BOOM-after-drop-1-just-tapped.jpg](pictures/19-BOOM-after-drop-1-just-tapped.jpg)

**pictures/19-court-sound-on.jpg**

![pictures/19-court-sound-on.jpg](pictures/19-court-sound-on.jpg)

**pictures/20-ended.jpg**

![pictures/20-ended.jpg](pictures/20-ended.jpg)

**pictures/mac-desktop-at-end.jpg**

![pictures/mac-desktop-at-end.jpg](pictures/mac-desktop-at-end.jpg)

**pictures/mac-desktop-at-start.jpg**

![pictures/mac-desktop-at-start.jpg](pictures/mac-desktop-at-start.jpg)
