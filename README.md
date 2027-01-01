# Test results, arm64

```
Impact Live, test in the iPad simulator
machine:       arm64, macOS 26.7.3, run 88, commit f91b894
finished:      2027-01-01 04:08 UTC
job:           success
test reached:  18 of 18 steps were tried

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

Part stage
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
-rw-r--r--  1 runner  staff   212878 Jan  1 03:59 control.html
-rw-r--r--  1 runner  staff    14377 Jan  1 03:59 fan-frame.png
-rw-r--r--  1 runner  staff    15653 Jan  1 03:59 fan-sign.png
-rw-r--r--  1 runner  staff   104081 Jan  1 03:59 friend.html
-rw-r--r--  1 runner  staff    12179 Jan  1 03:59 label-fans-big.png
-rw-r--r--  1 runner  staff     5212 Jan  1 03:59 label-fans.png
-rw-r--r--  1 runner  staff    13307 Jan  1 03:59 label-interview.png
-rw-r--r--  1 runner  staff     3136 Jan  1 03:59 label-live.png
-rw-r--r--  1 runner  staff    25230 Jan  1 03:59 overlay.html
-rw-r--r--  1 runner  staff  1463589 Jan  1 03:59 Replay-short-in.mp4
-rw-r--r--  1 runner  staff  1212404 Jan  1 03:59 Replay-short-out.mp4
-rw-r--r--  1 runner  staff   857389 Jan  1 03:59 scoreboard.html
-rw-r--r--  1 runner  staff  2829651 Jan  1 03:59 screens.html
-rw-r--r--  1 runner  staff     7022 Jan  1 03:59 tag-fans.png
-rw-r--r--  1 runner  staff     8299 Jan  1 03:59 tag-interview.png
-rw-r--r--  1 runner  staff     4706 Jan  1 03:59 tag-live.png
-rw-r--r--  1 runner  staff    26174 Jan  1 03:59 two-bg.jpg

Problems the test saw:
none
```

## What Twitch got
```
twitch-1.flv: 29.3 MB
Duration: 00:04:37.99, start: 0.000000, bitrate: 844 kb/s
Stream #0:0: Video: h264 (Main), yuv420p(tv, bt709, progressive), 854x480 [SAR 1:1 DAR 427:240], 512 kb/s, 30 fps, 30 tbr, 1k tbn
Stream #0:1: Audio: aac (LC), 48000 Hz, stereo, fltp, 65 kb/s
pieces older than live (replays): 3
   2:54.8 to 2:55.9: REPLAY from 7.2 s before live, camera clock 3:12.1 to 3:13.1
   2:56.2 to 3:00.7: REPLAY from 7.4 s before live, camera clock 3:13.2 to 3:17.7
   3:16.9 to 3:21.3: REPLAY from 9.2 s before live, camera clock 3:32.2 to 3:36.6
BOOM tone (1000 Hz): never
iPad microphone (300 Hz, only while it is chosen): 0:22.8 to 0:30.1 at -34 dB; 1:07.9 to 1:16.6 at -34 dB; 1:23.6 to 1:23.8 at -45 dB; 1:25.6 to 1:25.8 at -47 dB; 1:26.6 to 1:26.8 at -47 dB; 1:28.6 to 1:28.7 at -49 dB; 1:29.6 to 1:29.8 at -54 dB; 1:30.6 to 1:30.8 at -50 dB; 1:31.6 to 1:31.8 at -45 dB; 1:33.1 to 1:39.1 at -34 dB; 1:39.6 to 1:39.8 at -45 dB; 1:41.6 to 1:41.8 at -47 dB; 2:14.6 to 2:24.8 at -34 dB; 3:58.8 to 4:06.3 at -34 dB; 4:14.7 to 4:30.3 at -34 dB; 4:32.7 to 4:34.1 at -34 dB
sound of the fans' phone (1700 Hz, only while it is chosen): never
GoPro sound (600 Hz, only while court sound is on): 1:23.6 to 1:23.8 at -19 dB; 1:24.6 to 1:24.8 at -18 dB; 1:25.6 to 1:25.8 at -19 dB; 1:26.6 to 1:26.8 at -18 dB; 1:27.6 to 1:27.8 at -19 dB; 1:28.6 to 1:28.8 at -19 dB; 1:29.6 to 1:29.8 at -18 dB; 1:30.6 to 1:30.8 at -19 dB; 1:31.6 to 1:31.8 at -19 dB; 1:32.6 to 1:32.8 at -18 dB; 1:39.6 to 1:39.8 at -19 dB; 1:40.6 to 1:40.8 at -18 dB; 1:41.6 to 1:41.8 at -19 dB
court sound around BOOM: nothing to compare
picture standing still for 0.3 s or more: 13 times, 24.4 s in all: 0:00.3 (0.4 s), 0:00.7 (1.1 s), 0:02.0 (2.0 s), 0:04.0 (1.6 s), 2:17.0 (4.2 s), 2:40.1 (0.3 s), 3:16.6 (0.4 s), 4:10.7 (0.3 s), 4:11.0 (1.5 s), 4:12.5 (4.2 s), 4:16.8 (0.3 s), 4:24.8 (1.7 s), 4:26.5 (6.3 s)
volumedetect whole stream: mean_volume: -35.5 dB, max_volume: -6.9 dB

twitch-2.flv: 0.2 MB
Duration: 00:00:04.65, start: 0.000000, bitrate: 348 kb/s
Stream #0:0: Video: h264 (Main), yuv420p(tv, bt709, progressive), 854x480 [SAR 1:1 DAR 427:240], 512 kb/s, 30 fps, 30 tbr, 1k tbn
Stream #0:1: Audio: aac (LC), 48000 Hz, stereo, fltp, 65 kb/s
pieces older than live (replays): 0
BOOM tone (1000 Hz): never
iPad microphone (300 Hz, only while it is chosen): never
sound of the fans' phone (1700 Hz, only while it is chosen): never
GoPro sound (600 Hz, only while court sound is on): never
court sound around BOOM: nothing to compare
picture standing still for 0.3 s or more: 0 times, 0.0 s in all: 
volumedetect whole stream: mean_volume: -91.0 dB, max_volume: -91.0 dB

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

**twitch/look-back-on-court-a.jpg**

![twitch/look-back-on-court-a.jpg](twitch/look-back-on-court-a.jpg)

**twitch/look-back-on-court-b.jpg**

![twitch/look-back-on-court-b.jpg](twitch/look-back-on-court-b.jpg)

**twitch/look-both-a.jpg**

![twitch/look-both-a.jpg](twitch/look-both-a.jpg)

**twitch/look-both-b.jpg**

![twitch/look-both-b.jpg](twitch/look-both-b.jpg)

**twitch/look-ipad-a.jpg**

![twitch/look-ipad-a.jpg](twitch/look-ipad-a.jpg)

**twitch/look-ipad-b.jpg**

![twitch/look-ipad-b.jpg](twitch/look-ipad-b.jpg)

**twitch/look-s09-replay-with-box-a.jpg**

![twitch/look-s09-replay-with-box-a.jpg](twitch/look-s09-replay-with-box-a.jpg)

**twitch/look-s09-replay-with-box-b.jpg**

![twitch/look-s09-replay-with-box-b.jpg](twitch/look-s09-replay-with-box-b.jpg)

**twitch/look-s10-replay-without-box-a.jpg**

![twitch/look-s10-replay-without-box-a.jpg](twitch/look-s10-replay-without-box-a.jpg)

**twitch/look-s10-replay-without-box-b.jpg**

![twitch/look-s10-replay-without-box-b.jpg](twitch/look-s10-replay-without-box-b.jpg)

**twitch/look-side-by-side-a.jpg**

![twitch/look-side-by-side-a.jpg](twitch/look-side-by-side-a.jpg)

**twitch/look-side-by-side-b.jpg**

![twitch/look-side-by-side-b.jpg](twitch/look-side-by-side-b.jpg)

**twitch/look-time-out-with-box-a.jpg**

![twitch/look-time-out-with-box-a.jpg](twitch/look-time-out-with-box-a.jpg)

**twitch/look-time-out-with-box-b.jpg**

![twitch/look-time-out-with-box-b.jpg](twitch/look-time-out-with-box-b.jpg)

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

**twitch/stream-2-sheet-1.jpg**

![twitch/stream-2-sheet-1.jpg](twitch/stream-2-sheet-1.jpg)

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

**pictures/s01-court.jpg**

![pictures/s01-court.jpg](pictures/s01-court.jpg)

**pictures/s02-ipad-buttons.jpg**

![pictures/s02-ipad-buttons.jpg](pictures/s02-ipad-buttons.jpg)

**pictures/s02-ipad.jpg**

![pictures/s02-ipad.jpg](pictures/s02-ipad.jpg)

**pictures/s03-ipad-with-board.jpg**

![pictures/s03-ipad-with-board.jpg](pictures/s03-ipad-with-board.jpg)

**pictures/s04-both-buttons.jpg**

![pictures/s04-both-buttons.jpg](pictures/s04-both-buttons.jpg)

**pictures/s04-both.jpg**

![pictures/s04-both.jpg](pictures/s04-both.jpg)

**pictures/s05-side-by-side.jpg**

![pictures/s05-side-by-side.jpg](pictures/s05-side-by-side.jpg)

**pictures/s06-back.jpg**

![pictures/s06-back.jpg](pictures/s06-back.jpg)

**pictures/s07-after-boom.jpg**

![pictures/s07-after-boom.jpg](pictures/s07-after-boom.jpg)

**pictures/s08-camera-failed-buttons.jpg**

![pictures/s08-camera-failed-buttons.jpg](pictures/s08-camera-failed-buttons.jpg)

**pictures/s08-camera-failed.jpg**

![pictures/s08-camera-failed.jpg](pictures/s08-camera-failed.jpg)

**pictures/s09-replay-box-at-the-bottom.jpg**

![pictures/s09-replay-box-at-the-bottom.jpg](pictures/s09-replay-box-at-the-bottom.jpg)

**pictures/s09-replay-with-box.jpg**

![pictures/s09-replay-with-box.jpg](pictures/s09-replay-with-box.jpg)

**pictures/s10-replay-without-box.jpg**

![pictures/s10-replay-without-box.jpg](pictures/s10-replay-without-box.jpg)

**pictures/s11-time-out-buttons.jpg**

![pictures/s11-time-out-buttons.jpg](pictures/s11-time-out-buttons.jpg)

**pictures/s11-time-out-with-box.jpg**

![pictures/s11-time-out-with-box.jpg](pictures/s11-time-out-with-box.jpg)

**pictures/s12-after-stop.jpg**

![pictures/s12-after-stop.jpg](pictures/s12-after-stop.jpg)

**pictures/s13-gopro-lost-buttons.jpg**

![pictures/s13-gopro-lost-buttons.jpg](pictures/s13-gopro-lost-buttons.jpg)

**pictures/s13-gopro-lost-on-both.jpg**

![pictures/s13-gopro-lost-on-both.jpg](pictures/s13-gopro-lost-on-both.jpg)

**pictures/s14-away.jpg**

![pictures/s14-away.jpg](pictures/s14-away.jpg)

**pictures/s15-no-gopro.jpg**

![pictures/s15-no-gopro.jpg](pictures/s15-no-gopro.jpg)

**pictures/s16-gopro-back.jpg**

![pictures/s16-gopro-back.jpg](pictures/s16-gopro-back.jpg)

**pictures/s17-ended.jpg**

![pictures/s17-ended.jpg](pictures/s17-ended.jpg)

**pictures/s18-live-again.jpg**

![pictures/s18-live-again.jpg](pictures/s18-live-again.jpg)
