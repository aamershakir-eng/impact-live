# Test results, arm64

```
Impact Live, test in the iPad simulator
machine:       arm64, macOS 15.8.3, run 61, commit b677a60
finished:      2026-12-31 16:46 UTC
job:           success
test reached:  all 21 steps were tried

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

Part core
Files in ImpactWeb.bundle inside the built app:
    168173  control.html
      5356  overlay.html
    646854  scoreboard.html
   2152672  screens.html
     89843  friend.html
   1463589  Replay-short-in.mp4
   1212404  Replay-short-out.mp4

arm64

Tested with these web pages:
total 11232
-rw-r--r--  1 runner  staff   168173 Dec 31 16:35 control.html
-rw-r--r--  1 runner  staff    89843 Dec 31 16:35 friend.html
-rw-r--r--  1 runner  staff     5356 Dec 31 16:35 overlay.html
-rw-r--r--  1 runner  staff  1463589 Dec 31 16:35 Replay-short-in.mp4
-rw-r--r--  1 runner  staff  1212404 Dec 31 16:35 Replay-short-out.mp4
-rw-r--r--  1 runner  staff   646854 Dec 31 16:35 scoreboard.html
-rw-r--r--  1 runner  staff  2152672 Dec 31 16:35 screens.html

Problems the test saw:
none
```

## What Twitch got
```
twitch-1.flv: 38.5 MB
Duration: 00:04:47.87, start: 0.000000, bitrate: 1070 kb/s
Stream #0:0: Video: h264 (Main), yuv420p(tv, bt709, progressive), 854x480 [SAR 1:1 DAR 427:240], 512 kb/s, 30 fps, 30 tbr, 1k tbn
Stream #0:1: Audio: aac (LC), 48000 Hz, stereo, fltp, 65 kb/s
pieces older than live (replays): 9
   0:48.8 to 0:50.5: REPLAY from 11.3 s before live, camera clock 1:04.5 to 1:06.2
   0:51.1 to 0:54.1: REPLAY from 11.8 s before live, camera clock 1:06.3 to 1:09.3
   1:04.3 to 1:10.2: REPLAY from 10.2 s before live, camera clock 1:21.1 to 1:27.0
   1:32.3 to 1:44.3: REPLAY from 13.9 s before live, camera clock 1:45.5 to 1:57.4
   1:47.8 to 1:57.3: REPLAY from 33.3 s before live, camera clock 1:41.5 to 1:51.1
   1:57.4 to 2:03.7: REPLAY from 33.4 s before live, camera clock 1:51.1 to 1:57.4
   3:40.3 to 3:46.3: REPLAY from 9.9 s before live, camera clock 3:57.5 to 4:03.4
   3:59.1 to 4:05.0: REPLAY from 9.2 s before live, camera clock 4:17.0 to 4:22.8
   4:35.7 to 4:41.6: REPLAY from 10.3 s before live, camera clock 4:52.5 to 4:58.3
BOOM tone (1000 Hz): 0:42.5 to 0:44.1 at -18 dB; 3:35.9 to 3:37.5 at -18 dB; 3:54.9 to 3:56.5 at -18 dB; 4:30.6 to 4:32.2 at -18 dB
iPad microphone (300 Hz, must never be there): 0:42.6 to 0:44.1 at -47 dB; 3:36.0 to 3:37.5 at -47 dB; 3:46.6 to 3:46.7 at -53 dB; 3:47.6 to 3:47.7 at -53 dB; 3:49.7 to 3:49.8 at -51 dB; 3:50.6 to 3:50.8 at -52 dB; 3:51.6 to 3:51.8 at -51 dB; 3:52.6 to 3:52.8 at -49 dB; 3:53.7 to 3:53.8 at -55 dB; 3:54.6 to 3:56.5 at -47 dB; 3:57.7 to 3:57.8 at -52 dB; 3:58.6 to 3:58.8 at -52 dB; 3:59.6 to 3:59.8 at -50 dB; 4:00.6 to 4:00.8 at -49 dB; 4:01.7 to 4:01.8 at -55 dB; 4:02.6 to 4:02.7 at -53 dB; 4:03.6 to 4:03.7 at -53 dB; 4:05.7 to 4:05.8 at -50 dB; 4:06.6 to 4:06.8 at -52 dB; 4:17.9 to 4:18.0 at -53 dB; 4:18.8 to 4:19.0 at -47 dB; 4:19.8 to 4:20.0 at -52 dB; 4:20.8 to 4:21.0 at -51 dB; 4:21.8 to 4:22.0 at -49 dB; 4:22.8 to 4:23.0 at -52 dB; 4:23.8 to 4:24.0 at -46 dB; 4:24.8 to 4:25.0 at -48 dB; 4:25.8 to 4:26.0 at -51 dB; 4:26.8 to 4:27.0 at -47 dB; 4:27.8 to 4:28.0 at -52 dB; 4:28.8 to 4:29.0 at -51 dB; 4:29.8 to 4:30.0 at -49 dB; 4:30.7 to 4:32.2 at -47 dB; 4:32.8 to 4:33.0 at -48 dB; 4:33.8 to 4:34.0 at -52 dB; 4:34.8 to 4:35.0 at -47 dB; 4:35.8 to 4:36.0 at -52 dB; 4:36.8 to 4:37.0 at -51 dB; 4:37.8 to 4:38.0 at -49 dB; 4:38.8 to 4:38.9 at -52 dB; 4:39.8 to 4:40.0 at -46 dB; 4:40.8 to 4:41.0 at -48 dB; 4:41.8 to 4:42.0 at -52 dB; 4:42.8 to 4:43.0 at -47 dB; 4:43.8 to 4:44.0 at -52 dB
GoPro sound (600 Hz, only while court sound is on): 3:46.6 to 3:46.8 at -20 dB; 3:47.6 to 3:47.8 at -20 dB; 3:48.6 to 3:48.8 at -20 dB; 3:49.6 to 3:49.8 at -20 dB; 3:50.6 to 3:50.8 at -20 dB; 3:51.6 to 3:51.8 at -20 dB; 3:52.6 to 3:52.8 at -20 dB; 3:53.6 to 3:53.8 at -20 dB; 3:54.6 to 3:54.8 at -20 dB; 3:55.6 to 3:55.8 at -32 dB; 3:56.6 to 3:56.8 at -25 dB; 3:57.6 to 3:57.8 at -20 dB; 3:58.6 to 3:58.8 at -20 dB; 3:59.6 to 3:59.8 at -20 dB; 4:00.6 to 4:00.8 at -20 dB; 4:01.6 to 4:01.8 at -20 dB; 4:02.6 to 4:02.8 at -20 dB; 4:03.6 to 4:03.8 at -20 dB; 4:04.6 to 4:04.8 at -20 dB; 4:05.6 to 4:05.8 at -20 dB; 4:06.6 to 4:06.8 at -20 dB; 4:17.8 to 4:18.0 at -19 dB; 4:18.8 to 4:19.0 at -18 dB; 4:19.8 to 4:20.0 at -19 dB; 4:20.8 to 4:21.0 at -18 dB; 4:21.8 to 4:22.0 at -20 dB; 4:22.8 to 4:23.0 at -20 dB; 4:23.8 to 4:24.0 at -19 dB; 4:24.8 to 4:25.0 at -20 dB; 4:25.8 to 4:26.0 at -19 dB; 4:26.8 to 4:27.0 at -18 dB; 4:27.8 to 4:28.0 at -19 dB; 4:28.8 to 4:29.0 at -18 dB; 4:29.8 to 4:30.0 at -20 dB; 4:30.8 to 4:31.0 at -31 dB; 4:31.8 to 4:32.0 at -31 dB; 4:32.8 to 4:33.0 at -20 dB; 4:33.8 to 4:34.0 at -19 dB; 4:34.8 to 4:35.0 at -19 dB; 4:35.8 to 4:36.0 at -19 dB; 4:36.8 to 4:37.0 at -19 dB; 4:37.8 to 4:38.0 at -20 dB; 4:38.8 to 4:39.0 at -20 dB; 4:39.8 to 4:40.0 at -19 dB; 4:40.8 to 4:41.0 at -20 dB; 4:41.8 to 4:42.0 at -19 dB; 4:42.8 to 4:43.0 at -18 dB; 4:43.8 to 4:44.0 at -19 dB
court sound around BOOM at 3:54.9: -20 dB before, -32 dB during, -20 dB after: quieter and back
court sound around BOOM at 4:30.6: -19 dB before, -31 dB during, -19 dB after: quieter and back
volumedetect 0:41.5 to 0:45.1: mean_volume: -21.8 dB, max_volume: -11.2 dB
volumedetect 3:34.9 to 3:38.5: mean_volume: -21.8 dB, max_volume: -12.8 dB
volumedetect 3:53.9 to 3:57.5: mean_volume: -20.3 dB, max_volume: -6.8 dB
volumedetect 4:29.6 to 4:33.2: mean_volume: -21.1 dB, max_volume: -9.6 dB
picture standing still for 0.3 s or more: 16 times, 36.1 s in all: 0:00.2 (1.0 s), 0:01.2 (0.8 s), 0:02.0 (2.0 s), 0:04.0 (1.8 s), 0:48.5 (0.3 s), 0:50.6 (0.5 s), 2:07.5 (0.4 s), 2:07.9 (0.7 s), 2:08.9 (1.1 s), 2:10.2 (0.4 s), 2:26.5 (0.9 s), 3:12.4 (1.8 s), 3:14.1 (11.6 s), 4:08.0 (0.3 s), 4:08.4 (2.0 s), 4:10.3 (10.5 s)
volumedetect whole stream: mean_volume: -30.2 dB, max_volume: -6.7 dB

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

**pictures/10-ACE-2-pop-up.jpg**

![pictures/10-ACE-2-pop-up.jpg](pictures/10-ACE-2-pop-up.jpg)

**pictures/10-ACE-3-replay.jpg**

![pictures/10-ACE-3-replay.jpg](pictures/10-ACE-3-replay.jpg)

**pictures/11-BLOCK-1-just-tapped.jpg**

![pictures/11-BLOCK-1-just-tapped.jpg](pictures/11-BLOCK-1-just-tapped.jpg)

**pictures/11-BLOCK-2-pop-up.jpg**

![pictures/11-BLOCK-2-pop-up.jpg](pictures/11-BLOCK-2-pop-up.jpg)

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

**pictures/14b-fix-score.jpg**

![pictures/14b-fix-score.jpg](pictures/14b-fix-score.jpg)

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

**pictures/18-BOOM-again-3-replay.jpg**

![pictures/18-BOOM-again-3-replay.jpg](pictures/18-BOOM-again-3-replay.jpg)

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

**pictures/20-ended.jpg**

![pictures/20-ended.jpg](pictures/20-ended.jpg)

**pictures/mac-desktop-at-end.jpg**

![pictures/mac-desktop-at-end.jpg](pictures/mac-desktop-at-end.jpg)

**pictures/mac-desktop-at-start.jpg**

![pictures/mac-desktop-at-start.jpg](pictures/mac-desktop-at-start.jpg)
