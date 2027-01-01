# Test results, arm64

```
Impact Live, test in the iPad simulator
machine:       arm64, macOS 26.7.3, run 88, commit f91b894
finished:      2027-01-01 04:15 UTC
job:           success
test reached:  21 of 21 steps were tried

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
-rw-r--r--  1 runner  staff   212878 Jan  1 04:03 control.html
-rw-r--r--  1 runner  staff    14377 Jan  1 04:03 fan-frame.png
-rw-r--r--  1 runner  staff    15653 Jan  1 04:03 fan-sign.png
-rw-r--r--  1 runner  staff   104081 Jan  1 04:03 friend.html
-rw-r--r--  1 runner  staff    12179 Jan  1 04:03 label-fans-big.png
-rw-r--r--  1 runner  staff     5212 Jan  1 04:03 label-fans.png
-rw-r--r--  1 runner  staff    13307 Jan  1 04:03 label-interview.png
-rw-r--r--  1 runner  staff     3136 Jan  1 04:03 label-live.png
-rw-r--r--  1 runner  staff    25230 Jan  1 04:03 overlay.html
-rw-r--r--  1 runner  staff  1463589 Jan  1 04:03 Replay-short-in.mp4
-rw-r--r--  1 runner  staff  1212404 Jan  1 04:03 Replay-short-out.mp4
-rw-r--r--  1 runner  staff   857389 Jan  1 04:03 scoreboard.html
-rw-r--r--  1 runner  staff  2829651 Jan  1 04:03 screens.html
-rw-r--r--  1 runner  staff     7022 Jan  1 04:03 tag-fans.png
-rw-r--r--  1 runner  staff     8299 Jan  1 04:03 tag-interview.png
-rw-r--r--  1 runner  staff     4706 Jan  1 04:03 tag-live.png
-rw-r--r--  1 runner  staff    26174 Jan  1 04:03 two-bg.jpg

Problems the test saw:
none
```

## What Twitch got
```
twitch-1.flv: 28.2 MB
Duration: 00:04:40.33, start: 0.000000, bitrate: 805 kb/s
Stream #0:0: Video: h264 (Main), yuv420p(tv, bt709, progressive), 854x480 [SAR 1:1 DAR 427:240], 512 kb/s, 30 fps, 30 tbr, 1k tbn, start 1.966000
Stream #0:1: Audio: aac (LC), 48000 Hz, stereo, fltp, 65 kb/s
pieces older than live (replays): 6
   0:44.1 to 0:45.5: REPLAY from 2.0 s before live, camera clock 1:07.1 to 1:08.7
   0:57.7 to 0:59.1: REPLAY from 4.3 s before live, camera clock 1:18.4 to 1:20.0
   0:59.2 to 1:01.1: REPLAY from 4.2 s before live, camera clock 1:20.0 to 1:22.1
   1:08.7 to 1:10.6: REPLAY from 3.7 s before live, camera clock 1:29.9 to 1:32.1
   1:20.1 to 1:26.5: REPLAY from 5.5 s before live, camera clock 1:39.7 to 1:46.2
   3:04.3 to 3:07.9: REPLAY from 1.7 s before live, camera clock 3:27.7 to 3:31.4
BOOM tone (1000 Hz): 0:44.7 to 0:46.2 at -18 dB; 3:12.5 to 3:14.0 at -18 dB; 3:31.9 to 3:33.4 at -18 dB; 4:04.2 to 4:05.8 at -18 dB
iPad microphone (300 Hz, must never be there): 0:44.7 to 0:46.2 at -47 dB; 3:12.5 to 3:14.0 at -47 dB; 3:24.3 to 3:24.4 at -47 dB; 3:26.3 to 3:26.5 at -50 dB; 3:27.3 to 3:27.5 at -48 dB; 3:28.3 to 3:28.5 at -51 dB; 3:29.3 to 3:29.5 at -47 dB; 3:30.3 to 3:30.5 at -52 dB; 3:31.3 to 3:31.5 at -52 dB; 3:31.9 to 3:33.4 at -47 dB; 3:34.3 to 3:34.5 at -50 dB; 3:35.4 to 3:35.8 at -51 dB; 3:36.9 to 3:37.0 at -52 dB; 3:38.6 to 3:38.7 at -55 dB; 3:40.2 to 3:40.3 at -53 dB; 3:41.1 to 3:41.2 at -55 dB; 3:52.1 to 3:52.2 at -53 dB; 3:53.0 to 3:53.2 at -49 dB; 3:54.1 to 3:54.2 at -51 dB; 3:55.0 to 3:55.2 at -48 dB; 3:56.0 to 3:56.2 at -54 dB; 3:57.0 to 3:57.2 at -48 dB; 3:58.0 to 3:58.2 at -47 dB; 3:59.0 to 3:59.2 at -50 dB; 4:00.0 to 4:00.2 at -53 dB; 4:01.0 to 4:01.2 at -49 dB; 4:02.1 to 4:02.2 at -51 dB; 4:03.0 to 4:03.2 at -48 dB; 4:04.0 to 4:05.7 at -47 dB; 4:06.0 to 4:06.2 at -51 dB; 4:07.0 to 4:07.2 at -50 dB; 4:08.0 to 4:08.2 at -53 dB; 4:09.0 to 4:09.2 at -49 dB; 4:10.1 to 4:10.2 at -51 dB; 4:11.0 to 4:11.2 at -48 dB; 4:12.0 to 4:12.2 at -53 dB; 4:12.6 to 4:12.8 at -48 dB; 4:13.6 to 4:13.8 at -52 dB; 4:14.7 to 4:14.8 at -51 dB
sound of the fans' phone (1700 Hz, must never be there): 0:45.1 to 0:46.2 at -49 dB; 3:12.5 to 3:13.9 at -49 dB; 3:32.0 to 3:33.3 at -49 dB; 4:04.3 to 4:05.7 at -49 dB
GoPro sound (600 Hz, only while court sound is on): 3:23.4 to 3:23.5 at -27 dB; 3:24.3 to 3:24.5 at -18 dB; 3:25.3 to 3:25.5 at -20 dB; 3:26.3 to 3:26.5 at -20 dB; 3:27.3 to 3:27.5 at -21 dB; 3:28.3 to 3:28.5 at -20 dB; 3:29.3 to 3:29.5 at -20 dB; 3:30.3 to 3:30.5 at -20 dB; 3:31.3 to 3:31.5 at -19 dB; 3:32.3 to 3:32.5 at -32 dB; 3:33.3 to 3:33.5 at -33 dB; 3:34.3 to 3:34.5 at -20 dB; 3:35.4 to 3:35.8 at -28 dB; 3:36.9 to 3:37.0 at -29 dB; 3:37.6 to 3:37.7 at -28 dB; 3:38.6 to 3:38.7 at -46 dB; 3:39.4 to 3:39.5 at -28 dB; 3:40.2 to 3:40.3 at -36 dB; 3:41.1 to 3:41.3 at -38 dB; 3:52.0 to 3:52.2 at -21 dB; 3:53.0 to 3:53.2 at -19 dB; 3:54.0 to 3:54.2 at -19 dB; 3:55.0 to 3:55.2 at -19 dB; 3:56.0 to 3:56.2 at -19 dB; 3:57.0 to 3:57.2 at -20 dB; 3:58.0 to 3:58.2 at -19 dB; 3:59.0 to 3:59.2 at -19 dB; 4:00.0 to 4:00.2 at -19 dB; 4:01.0 to 4:01.2 at -19 dB; 4:02.0 to 4:02.2 at -19 dB; 4:03.0 to 4:03.2 at -19 dB; 4:04.0 to 4:04.2 at -19 dB; 4:05.0 to 4:05.2 at -32 dB; 4:06.0 to 4:06.2 at -23 dB; 4:07.0 to 4:07.2 at -19 dB; 4:08.0 to 4:08.2 at -19 dB; 4:09.0 to 4:09.2 at -19 dB; 4:10.0 to 4:10.2 at -19 dB; 4:11.0 to 4:11.2 at -19 dB; 4:12.0 to 4:12.2 at -19 dB; 4:12.6 to 4:12.8 at -19 dB; 4:13.6 to 4:13.8 at -19 dB; 4:14.6 to 4:14.8 at -18 dB
court sound around BOOM at 3:31.9: -20 dB before, -32 dB during, -28 dB after: PROBLEM, not quieter or not back
court sound around BOOM at 4:04.2: -19 dB before, -32 dB during, -19 dB after: quieter and back
volumedetect 0:43.7 to 0:47.2: mean_volume: -21.6 dB, max_volume: -11.2 dB
volumedetect 3:11.5 to 3:15.0: mean_volume: -91.0 dB, max_volume: -91.0 dB
volumedetect 3:30.9 to 3:34.4: mean_volume: -21.6 dB, max_volume: -12.8 dB
volumedetect 4:03.2 to 4:06.8: mean_volume: -91.0 dB, max_volume: -91.0 dB
picture standing still for 0.3 s or more: 28 times, 37.3 s in all: 0:02.0 (2.0 s), 0:04.0 (2.3 s), 0:32.2 (0.3 s), 0:36.9 (0.3 s), 0:41.1 (0.4 s), 0:45.5 (0.4 s), 0:47.2 (0.3 s), 0:48.6 (0.7 s), 0:50.1 (1.1 s), 0:55.6 (0.4 s), 1:29.9 (0.3 s), 1:31.5 (0.3 s), 1:49.8 (0.3 s), 1:58.6 (0.3 s), 1:58.9 (0.3 s), 2:24.6 (0.4 s), 2:24.9 (0.3 s), 2:25.3 (0.3 s), 3:00.4 (0.5 s), 3:00.9 (0.5 s), 3:01.4 (0.4 s), 3:01.8 (0.4 s), 3:02.2 (0.3 s), 3:02.5 (0.3 s), 3:08.3 (2.0 s), 3:10.3 (10.0 s), 4:03.6 (2.0 s), 4:05.6 (10.0 s)
volumedetect whole stream: mean_volume: -30.5 dB, max_volume: -6.8 dB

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

**pictures/07-points-on-their-way.jpg**

![pictures/07-points-on-their-way.jpg](pictures/07-points-on-their-way.jpg)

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

**pictures/19-BOOM-after-drop-1-just-tapped.jpg**

![pictures/19-BOOM-after-drop-1-just-tapped.jpg](pictures/19-BOOM-after-drop-1-just-tapped.jpg)

**pictures/19-BOOM-after-drop-2-pop-up.jpg**

![pictures/19-BOOM-after-drop-2-pop-up.jpg](pictures/19-BOOM-after-drop-2-pop-up.jpg)

**pictures/19-BOOM-court-sound-on-2-pop-up.jpg**

![pictures/19-BOOM-court-sound-on-2-pop-up.jpg](pictures/19-BOOM-court-sound-on-2-pop-up.jpg)

**pictures/19-court-sound-on.jpg**

![pictures/19-court-sound-on.jpg](pictures/19-court-sound-on.jpg)

**pictures/20-ended.jpg**

![pictures/20-ended.jpg](pictures/20-ended.jpg)

**pictures/mac-desktop-at-end.jpg**

![pictures/mac-desktop-at-end.jpg](pictures/mac-desktop-at-end.jpg)

**pictures/mac-desktop-at-start.jpg**

![pictures/mac-desktop-at-start.jpg](pictures/mac-desktop-at-start.jpg)
