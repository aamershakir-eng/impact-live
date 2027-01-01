# Test results, arm64

```
Impact Live, test in the iPad simulator
machine:       arm64, macOS 26.7.3, run 88, commit f91b894
finished:      2027-01-01 04:47 UTC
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

Part ideas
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
-rw-r--r--  1 runner  staff   212878 Jan  1 04:28 control.html
-rw-r--r--  1 runner  staff    14377 Jan  1 04:28 fan-frame.png
-rw-r--r--  1 runner  staff    15653 Jan  1 04:28 fan-sign.png
-rw-r--r--  1 runner  staff   104081 Jan  1 04:28 friend.html
-rw-r--r--  1 runner  staff    12179 Jan  1 04:28 label-fans-big.png
-rw-r--r--  1 runner  staff     5212 Jan  1 04:28 label-fans.png
-rw-r--r--  1 runner  staff    13307 Jan  1 04:28 label-interview.png
-rw-r--r--  1 runner  staff     3136 Jan  1 04:28 label-live.png
-rw-r--r--  1 runner  staff    25230 Jan  1 04:28 overlay.html
-rw-r--r--  1 runner  staff  1463589 Jan  1 04:28 Replay-short-in.mp4
-rw-r--r--  1 runner  staff  1212404 Jan  1 04:28 Replay-short-out.mp4
-rw-r--r--  1 runner  staff   857389 Jan  1 04:28 scoreboard.html
-rw-r--r--  1 runner  staff  2829651 Jan  1 04:28 screens.html
-rw-r--r--  1 runner  staff     7022 Jan  1 04:28 tag-fans.png
-rw-r--r--  1 runner  staff     8299 Jan  1 04:28 tag-interview.png
-rw-r--r--  1 runner  staff     4706 Jan  1 04:28 tag-live.png
-rw-r--r--  1 runner  staff    26174 Jan  1 04:28 two-bg.jpg

Problems the test saw:
Thanks: it is in the recorded stream at x 0.100 y 0.250 w 0.800 h 0.500: 0.25
```

## What Twitch got
```
twitch-1.flv: 70.3 MB
Duration: 00:11:14.62, start: 0.000000, bitrate: 833 kb/s
Stream #0:0: Video: h264 (Main), yuv420p(tv, bt709, progressive), 854x480 [SAR 1:1 DAR 427:240], 512 kb/s, 30 fps, 30 tbr, 1k tbn
Stream #0:1: Audio: aac (LC), 48000 Hz, stereo, fltp, 65 kb/s
pieces older than live (replays): 28
   1:38.1 to 1:58.5: REPLAY from 0.8 s before live, camera clock 2:01.3 to 2:21.7
   2:35.8 to 2:43.4: REPLAY from 0.8 s before live, camera clock 2:59.0 to 3:06.6
   2:50.8 to 2:54.0: REPLAY from 10.2 s before live, camera clock 3:04.8 to 3:07.8
   2:54.1 to 2:57.1: REPLAY from 10.3 s before live, camera clock 3:07.8 to 3:10.8
   2:58.3 to 2:59.4: REPLAY from 11.0 s before live, camera clock 3:11.4 to 3:12.4
   3:31.3 to 3:33.3: REPLAY from 2.4 s before live, camera clock 3:52.7 to 3:54.9
   3:33.8 to 3:35.2: REPLAY from 2.3 s before live, camera clock 3:55.4 to 3:56.9
   3:45.5 to 4:19.1: REPLAY from 4.6 s before live, camera clock 4:04.9 to 4:38.5
   4:19.2 to 4:21.2: REPLAY from 3.4 s before live, camera clock 4:39.7 to 4:41.8
   4:58.3 to 4:59.8: REPLAY from 278.1 s before live, camera clock 0:44.2 to 0:45.7
   5:19.5 to 5:21.4: REPLAY from 277.2 s before live, camera clock 1:06.4 to 1:08.2
   5:21.5 to 5:29.6: REPLAY from 277.3 s before live, camera clock 1:08.2 to 1:16.3
   5:29.7 to 5:31.1: REPLAY from 169.1 s before live, camera clock 3:04.5 to 3:06.0
   5:31.2 to 5:32.7: REPLAY from 169.3 s before live, camera clock 3:06.0 to 3:07.4
   6:06.4 to 6:07.8: REPLAY from 31.2 s before live, camera clock 5:59.0 to 6:00.6
   6:10.7 to 6:12.3: REPLAY from 31.0 s before live, camera clock 6:03.6 to 6:05.3
   6:37.1 to 6:38.5: REPLAY from 47.3 s before live, camera clock 6:13.8 to 6:15.2
   6:57.5 to 6:59.0: REPLAY from 33.2 s before live, camera clock 6:48.2 to 6:49.8
   7:00.4 to 7:03.0: REPLAY from 33.1 s before live, camera clock 6:51.1 to 6:53.9
   7:22.5 to 7:35.2: REPLAY from 35.4 s before live, camera clock 7:11.1 to 7:23.8
   8:04.1 to 8:05.8: REPLAY from 44.3 s before live, camera clock 7:43.8 to 7:45.5
   8:05.9 to 8:07.1: REPLAY from 44.5 s before live, camera clock 7:45.5 to 7:46.6
   8:12.2 to 8:13.3: REPLAY from 45.2 s before live, camera clock 7:50.9 to 7:52.1
   9:12.2 to 9:21.8: REPLAY from 31.7 s before live, camera clock 1:04.5 to 1:14.1
   9:21.9 to 9:41.8: REPLAY from 30.7 s before live, camera clock 1:15.1 to 1:35.1
   9:41.9 to 9:58.0: REPLAY from 29.7 s before live, camera clock 1:36.2 to 1:52.3
   10:18.5 to 10:22.8: REPLAY from 28.8 s before live, camera clock 2:13.7 to 2:18.0
   10:22.9 to 10:39.1: REPLAY from 28.2 s before live, camera clock 2:18.6 to 2:34.9
BOOM tone (1000 Hz): never
iPad microphone (300 Hz, must never be there): never
sound of the fans' phone (1700 Hz, must never be there): never
GoPro sound (600 Hz, only while court sound is on): never
court sound around BOOM: nothing to compare
picture standing still for 0.3 s or more: 64 times, 64.9 s in all: 0:00.3 (0.7 s), 0:01.0 (1.0 s), 0:02.0 (2.0 s), 0:04.0 (2.0 s), 0:27.4 (0.3 s), 1:37.3 (0.9 s), 2:57.6 (0.6 s), 3:30.2 (0.3 s), 4:22.9 (0.5 s), 4:23.9 (0.4 s), 4:24.6 (0.4 s), 4:25.7 (0.6 s), 4:32.2 (0.3 s), 4:33.8 (0.4 s), 4:34.5 (0.5 s), 4:38.4 (0.4 s), 4:41.1 (0.4 s), 4:42.5 (0.3 s), 4:44.8 (1.0 s), 4:49.2 (0.3 s), 4:51.1 (0.4 s), 4:53.0 (0.5 s), 4:54.6 (1.5 s), 4:56.1 (0.4 s), 4:57.2 (0.3 s), 5:04.6 (0.3 s), 5:06.2 (0.5 s), 5:09.3 (0.4 s), 5:11.2 (0.3 s), 5:15.3 (0.8 s), 5:18.4 (0.3 s), 5:32.7 (2.7 s), 5:38.0 (0.3 s), 5:38.7 (0.6 s), 5:47.9 (0.4 s), 5:48.4 (0.7 s), 5:49.0 (0.5 s), 5:52.2 (0.4 s), 5:52.7 (1.0 s), 5:53.8 (4.0 s), 5:57.8 (3.8 s), 6:02.8 (0.4 s), 6:06.1 (0.3 s), 6:10.1 (0.3 s), 6:20.2 (2.4 s), 7:03.1 (0.3 s), 7:04.1 (0.3 s), 7:11.1 (0.3 s), 7:15.3 (0.3 s), 7:21.0 (0.6 s), 7:21.8 (0.6 s), 8:24.7 (1.0 s), 8:25.7 (0.3 s), 8:26.2 (0.4 s), 8:29.4 (0.9 s), 8:30.3 (0.3 s), 8:30.6 (9.6 s), 8:44.3 (1.9 s), 8:46.2 (4.0 s), 8:52.3 (0.7 s)
volumedetect whole stream: mean_volume: -91.0 dB, max_volume: -91.0 dB

```
- [twitch/stream-1.mp4](twitch/stream-1.mp4)
- [twitch/stream-1-what-was-on-air.txt](twitch/stream-1-what-was-on-air.txt)
- [steps.txt](steps.txt)

## Pictures

**twitch/stream-1-graph.png**

![twitch/stream-1-graph.png](twitch/stream-1-graph.png)

**twitch/look-thanks-with-the-switch-off-a.jpg**

![twitch/look-thanks-with-the-switch-off-a.jpg](twitch/look-thanks-with-the-switch-off-a.jpg)

**twitch/look-thanks-with-the-switch-off-b.jpg**

![twitch/look-thanks-with-the-switch-off-b.jpg](twitch/look-thanks-with-the-switch-off-b.jpg)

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

**pictures/i01-switches.jpg**

![pictures/i01-switches.jpg](pictures/i01-switches.jpg)

**pictures/i02-name-tag-page.jpg**

![pictures/i02-name-tag-page.jpg](pictures/i02-name-tag-page.jpg)

**pictures/i02-name-tag.jpg**

![pictures/i02-name-tag.jpg](pictures/i02-name-tag.jpg)

**pictures/i03-comeback-buttons.jpg**

![pictures/i03-comeback-buttons.jpg](pictures/i03-comeback-buttons.jpg)

**pictures/i03-comeback.jpg**

![pictures/i03-comeback.jpg](pictures/i03-comeback.jpg)

**pictures/i04-set-numbers-buttons.jpg**

![pictures/i04-set-numbers-buttons.jpg](pictures/i04-set-numbers-buttons.jpg)

**pictures/i04-set-numbers.jpg**

![pictures/i04-set-numbers.jpg](pictures/i04-set-numbers.jpg)

**pictures/i05-star.jpg**

![pictures/i05-star.jpg](pictures/i05-star.jpg)

**pictures/i06-bracket-buttons.jpg**

![pictures/i06-bracket-buttons.jpg](pictures/i06-bracket-buttons.jpg)

**pictures/i06-bracket-countdown.jpg**

![pictures/i06-bracket-countdown.jpg](pictures/i06-bracket-countdown.jpg)

**pictures/i06-bracket-winner-moved.jpg**

![pictures/i06-bracket-winner-moved.jpg](pictures/i06-bracket-winner-moved.jpg)

**pictures/i06-bracket.jpg**

![pictures/i06-bracket.jpg](pictures/i06-bracket.jpg)

**pictures/i07-bracket-second-match-buttons.jpg**

![pictures/i07-bracket-second-match-buttons.jpg](pictures/i07-bracket-second-match-buttons.jpg)

**pictures/i07-bracket-second-match-winner-moved.jpg**

![pictures/i07-bracket-second-match-winner-moved.jpg](pictures/i07-bracket-second-match-winner-moved.jpg)

**pictures/i07-bracket-second-match.jpg**

![pictures/i07-bracket-second-match.jpg](pictures/i07-bracket-second-match.jpg)

**pictures/i08-back-soon-buttons.jpg**

![pictures/i08-back-soon-buttons.jpg](pictures/i08-back-soon-buttons.jpg)

**pictures/i08-back-soon.jpg**

![pictures/i08-back-soon.jpg](pictures/i08-back-soon.jpg)

**pictures/i08-court-again.jpg**

![pictures/i08-court-again.jpg](pictures/i08-court-again.jpg)

**pictures/i09-thanks-switch-off.jpg**

![pictures/i09-thanks-switch-off.jpg](pictures/i09-thanks-switch-off.jpg)

**pictures/i09-thanks.jpg**

![pictures/i09-thanks.jpg](pictures/i09-thanks.jpg)

**pictures/i10-all-off-7-7.jpg**

![pictures/i10-all-off-7-7.jpg](pictures/i10-all-off-7-7.jpg)

**pictures/i10-all-off-match-end.jpg**

![pictures/i10-all-off-match-end.jpg](pictures/i10-all-off-match-end.jpg)

**pictures/i10-all-off-set-end.jpg**

![pictures/i10-all-off-set-end.jpg](pictures/i10-all-off-set-end.jpg)

**pictures/mac-desktop-at-end.jpg**

![pictures/mac-desktop-at-end.jpg](pictures/mac-desktop-at-end.jpg)

**pictures/mac-desktop-at-start.jpg**

![pictures/mac-desktop-at-start.jpg](pictures/mac-desktop-at-start.jpg)
