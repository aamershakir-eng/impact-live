# Test results, arm64

```
Impact Live, test in the iPad simulator
machine:       arm64, macOS 26.7.3, run 88, commit f91b894
finished:      2027-01-01 04:34 UTC
job:           failure
test reached:  19 of 19 steps were tried

Steps of the job (success, failure, skipped):
  success    ready
  success    app
  success    inside
  success    tools
  failure    play
  success    look

Exit codes:
look 0

Part phone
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
-rw-r--r--  1 runner  staff   212878 Jan  1 04:08 control.html
-rw-r--r--  1 runner  staff    14377 Jan  1 04:08 fan-frame.png
-rw-r--r--  1 runner  staff    15653 Jan  1 04:08 fan-sign.png
-rw-r--r--  1 runner  staff   104081 Jan  1 04:08 friend.html
-rw-r--r--  1 runner  staff    12179 Jan  1 04:08 label-fans-big.png
-rw-r--r--  1 runner  staff     5212 Jan  1 04:08 label-fans.png
-rw-r--r--  1 runner  staff    13307 Jan  1 04:08 label-interview.png
-rw-r--r--  1 runner  staff     3136 Jan  1 04:08 label-live.png
-rw-r--r--  1 runner  staff    25230 Jan  1 04:08 overlay.html
-rw-r--r--  1 runner  staff  1463589 Jan  1 04:08 Replay-short-in.mp4
-rw-r--r--  1 runner  staff  1212404 Jan  1 04:08 Replay-short-out.mp4
-rw-r--r--  1 runner  staff   857389 Jan  1 04:08 scoreboard.html
-rw-r--r--  1 runner  staff  2829651 Jan  1 04:08 screens.html
-rw-r--r--  1 runner  staff     7022 Jan  1 04:08 tag-fans.png
-rw-r--r--  1 runner  staff     8299 Jan  1 04:08 tag-interview.png
-rw-r--r--  1 runner  staff     4706 Jan  1 04:08 tag-live.png
-rw-r--r--  1 runner  staff    26174 Jan  1 04:08 two-bg.jpg

Problems the test saw:
From the iPad and the phone to the match and back in the middle: jumps at [(440.63, 'm', 0.89, 0.79)] (time, camera, from, to), 19 pictures a second
The phone drops in a replay: the phone's picture could not be read before it stopped
```

## What Twitch got
```
twitch-1.flv: 116.6 MB
Duration: 00:17:20.21, start: 0.000000, bitrate: 896 kb/s
Stream #0:0: Video: h264 (Main), yuv420p(tv, bt709, progressive), 854x480 [SAR 1:1 DAR 427:240], 512 kb/s, 30 fps, 30 tbr, 1k tbn, start 1.966000
Stream #0:1: Audio: aac (LC), 48000 Hz, stereo, fltp, 65 kb/s
pieces older than live (replays): 17
   0:20.3 to 0:21.4: REPLAY from 2.0 s before live, camera clock 0:41.9 to 0:43.2
   0:23.1 to 0:24.8: REPLAY from 1.8 s before live, camera clock 0:44.9 to 0:46.8
   0:39.4 to 1:17.8: REPLAY from 3.3 s before live, camera clock 0:59.9 to 1:38.3
   1:17.9 to 1:37.8: REPLAY from 2.5 s before live, camera clock 1:39.2 to 1:59.1
   1:37.9 to 1:57.5: REPLAY from 1.6 s before live, camera clock 2:00.2 to 2:19.7
   12:02.0 to 12:03.1: REPLAY from 54.2 s before live, camera clock 3:31.4 to 3:32.7
   12:08.5 to 12:09.7: REPLAY from 53.9 s before live, camera clock 3:38.2 to 3:39.6
   12:37.7 to 12:39.1: REPLAY from 59.9 s before live, camera clock 4:01.4 to 4:03.0
   12:46.8 to 12:53.9: REPLAY from 60.6 s before live, camera clock 4:10.2 to 4:17.1
   13:06.4 to 13:12.7: REPLAY from 61.7 s before live, camera clock 4:28.5 to 4:34.8
   13:20.0 to 13:26.3: REPLAY from 61.8 s before live, camera clock 4:42.0 to 4:48.3
   13:27.3 to 13:41.8: REPLAY from 62.8 s before live, camera clock 4:48.4 to 5:02.8
   15:05.1 to 15:07.8: REPLAY from 59.8 s before live, camera clock 6:29.0 to 6:31.8
   15:07.9 to 15:22.5: REPLAY from 58.7 s before live, camera clock 6:33.0 to 6:47.6
   15:37.3 to 15:46.3: REPLAY from 57.7 s before live, camera clock 7:03.4 to 7:12.4
   16:39.8 to 16:42.3: REPLAY from 12.3 s before live, camera clock 0:51.3 to 0:53.8
   17:01.4 to 17:05.3: REPLAY from 8.2 s before live, camera clock 1:17.0 to 1:20.9
BOOM tone (1000 Hz): never
iPad microphone (300 Hz, only while it is chosen): never
sound of the fans' phone (1700 Hz, only while it is chosen): never
GoPro sound (600 Hz, only while court sound is on): never
court sound around BOOM: nothing to compare
picture standing still for 0.3 s or more: 108 times, 73.4 s in all: 0:02.0 (2.0 s), 0:04.0 (3.0 s), 0:08.7 (0.8 s), 0:12.2 (0.3 s), 0:29.6 (0.3 s), 0:37.3 (2.1 s), 3:21.8 (0.6 s), 3:22.4 (0.6 s), 3:23.0 (0.5 s), 3:23.5 (0.5 s), 3:24.0 (0.4 s), 3:24.4 (0.4 s), 3:24.8 (0.4 s), 3:25.2 (0.3 s), 3:25.5 (0.3 s), 3:51.7 (0.7 s), 3:52.3 (0.6 s), 3:52.9 (0.6 s), 3:53.5 (0.5 s), 3:54.0 (0.5 s), 3:54.5 (0.4 s), 3:55.0 (0.4 s), 3:55.4 (0.4 s), 3:55.7 (0.3 s), 3:56.1 (0.3 s), 5:02.9 (0.7 s), 5:03.6 (0.7 s), 5:04.3 (0.6 s), 5:04.9 (0.6 s), 5:05.5 (0.6 s), 5:06.1 (0.5 s), 5:06.6 (0.5 s), 5:07.0 (0.4 s), 5:07.4 (0.4 s), 5:07.8 (0.3 s), 5:08.1 (0.3 s), 5:08.4 (0.3 s), 6:11.6 (0.3 s), 7:41.3 (0.3 s), 7:41.7 (0.3 s), 9:47.7 (0.6 s), 9:48.7 (0.7 s), 9:58.8 (0.3 s), 9:59.9 (0.6 s), 10:00.8 (0.7 s), 10:02.9 (0.6 s), 10:05.9 (0.5 s), 10:09.7 (0.3 s), 10:10.9 (0.4 s), 10:16.9 (0.3 s), 10:19.9 (0.4 s), 10:33.5 (0.3 s), 10:40.6 (0.6 s), 10:45.1 (0.5 s), 10:50.0 (0.3 s), 10:50.5 (0.5 s), 10:51.0 (0.4 s), 10:51.4 (0.4 s), 10:52.2 (0.9 s), 10:54.6 (0.3 s)
volumedetect whole stream: mean_volume: -91.0 dB, max_volume: -91.0 dB

twitch-2.flv: 0.8 MB
Duration: 00:00:10.20, start: 0.000000, bitrate: 662 kb/s
Stream #0:0: Video: h264 (Main), yuv420p(tv, bt709, progressive), 854x480 [SAR 1:1 DAR 427:240], 512 kb/s, 30 fps, 30 tbr, 1k tbn, start 1.933000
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

**twitch/look-court-phone-a.jpg**

![twitch/look-court-phone-a.jpg](twitch/look-court-phone-a.jpg)

**twitch/look-court-phone-b.jpg**

![twitch/look-court-phone-b.jpg](twitch/look-court-phone-b.jpg)

**twitch/look-ipad-phone-a.jpg**

![twitch/look-ipad-phone-a.jpg](twitch/look-ipad-phone-a.jpg)

**twitch/look-ipad-phone-b.jpg**

![twitch/look-ipad-phone-b.jpg](twitch/look-ipad-phone-b.jpg)

**twitch/look-p01-three-without-phone-a.jpg**

![twitch/look-p01-three-without-phone-a.jpg](twitch/look-p01-three-without-phone-a.jpg)

**twitch/look-p01-three-without-phone-b.jpg**

![twitch/look-p01-three-without-phone-b.jpg](twitch/look-p01-three-without-phone-b.jpg)

**twitch/look-p06-three-a.jpg**

![twitch/look-p06-three-a.jpg](twitch/look-p06-three-a.jpg)

**twitch/look-p06-three-b.jpg**

![twitch/look-p06-three-b.jpg](twitch/look-p06-three-b.jpg)

**twitch/look-p06-three-block-a.jpg**

![twitch/look-p06-three-block-a.jpg](twitch/look-p06-three-block-a.jpg)

**twitch/look-p06-three-block-b.jpg**

![twitch/look-p06-three-block-b.jpg](twitch/look-p06-three-block-b.jpg)

**twitch/look-p08-phone-is-back-a.jpg**

![twitch/look-p08-phone-is-back-a.jpg](twitch/look-p08-phone-is-back-a.jpg)

**twitch/look-p08-phone-is-back-b.jpg**

![twitch/look-p08-phone-is-back-b.jpg](twitch/look-p08-phone-is-back-b.jpg)

**twitch/look-p11-box-off-a.jpg**

![twitch/look-p11-box-off-a.jpg](twitch/look-p11-box-off-a.jpg)

**twitch/look-p11-box-off-b.jpg**

![twitch/look-p11-box-off-b.jpg](twitch/look-p11-box-off-b.jpg)

**twitch/look-p11-box-on-a.jpg**

![twitch/look-p11-box-on-a.jpg](twitch/look-p11-box-on-a.jpg)

**twitch/look-p11-box-on-b.jpg**

![twitch/look-p11-box-on-b.jpg](twitch/look-p11-box-on-b.jpg)

**twitch/look-phone-a.jpg**

![twitch/look-phone-a.jpg](twitch/look-phone-a.jpg)

**twitch/look-phone-b.jpg**

![twitch/look-phone-b.jpg](twitch/look-phone-b.jpg)

**twitch/look-time-out-three-a.jpg**

![twitch/look-time-out-three-a.jpg](twitch/look-time-out-three-a.jpg)

**twitch/look-time-out-three-b.jpg**

![twitch/look-time-out-three-b.jpg](twitch/look-time-out-three-b.jpg)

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

**twitch/stream-1-sheet-24.jpg**

![twitch/stream-1-sheet-24.jpg](twitch/stream-1-sheet-24.jpg)

**twitch/stream-1-sheet-25.jpg**

![twitch/stream-1-sheet-25.jpg](twitch/stream-1-sheet-25.jpg)

**twitch/stream-1-sheet-26.jpg**

![twitch/stream-1-sheet-26.jpg](twitch/stream-1-sheet-26.jpg)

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

**pictures/p01-set-up-the-phone.jpg**

![pictures/p01-set-up-the-phone.jpg](pictures/p01-set-up-the-phone.jpg)

**pictures/p01-three-without-phone.jpg**

![pictures/p01-three-without-phone.jpg](pictures/p01-three-without-phone.jpg)

**pictures/p02-phone-connected-buttons.jpg**

![pictures/p02-phone-connected-buttons.jpg](pictures/p02-phone-connected-buttons.jpg)

**pictures/p03-back.jpg**

![pictures/p03-back.jpg](pictures/p03-back.jpg)

**pictures/p03-phone-buttons.jpg**

![pictures/p03-phone-buttons.jpg](pictures/p03-phone-buttons.jpg)

**pictures/p03-phone-with-board.jpg**

![pictures/p03-phone-with-board.jpg](pictures/p03-phone-with-board.jpg)

**pictures/p03-phone-with-frame.jpg**

![pictures/p03-phone-with-frame.jpg](pictures/p03-phone-with-frame.jpg)

**pictures/p03-phone.jpg**

![pictures/p03-phone.jpg](pictures/p03-phone.jpg)

**pictures/p04-court-phone-buttons.jpg**

![pictures/p04-court-phone-buttons.jpg](pictures/p04-court-phone-buttons.jpg)

**pictures/p04-court-phone.jpg**

![pictures/p04-court-phone.jpg](pictures/p04-court-phone.jpg)

**pictures/p04-ipad-phone-buttons.jpg**

![pictures/p04-ipad-phone-buttons.jpg](pictures/p04-ipad-phone-buttons.jpg)

**pictures/p04-ipad-phone.jpg**

![pictures/p04-ipad-phone.jpg](pictures/p04-ipad-phone.jpg)

**pictures/p06-three-block.jpg**

![pictures/p06-three-block.jpg](pictures/p06-three-block.jpg)

**pictures/p06-three.jpg**

![pictures/p06-three.jpg](pictures/p06-three.jpg)

**pictures/p07-after-stop.jpg**

![pictures/p07-after-stop.jpg](pictures/p07-after-stop.jpg)

**pictures/p07-time-out-buttons.jpg**

![pictures/p07-time-out-buttons.jpg](pictures/p07-time-out-buttons.jpg)

**pictures/p07-time-out-three.jpg**

![pictures/p07-time-out-three.jpg](pictures/p07-time-out-three.jpg)

**pictures/p08-phone-is-back.jpg**

![pictures/p08-phone-is-back.jpg](pictures/p08-phone-is-back.jpg)

**pictures/p09-court-phone-dropped.jpg**

![pictures/p09-court-phone-dropped.jpg](pictures/p09-court-phone-dropped.jpg)

**pictures/p09-court-phone-gone.jpg**

![pictures/p09-court-phone-gone.jpg](pictures/p09-court-phone-gone.jpg)

**pictures/p09-ipad-phone-dropped.jpg**

![pictures/p09-ipad-phone-dropped.jpg](pictures/p09-ipad-phone-dropped.jpg)

**pictures/p09-ipad-phone-gone.jpg**

![pictures/p09-ipad-phone-gone.jpg](pictures/p09-ipad-phone-gone.jpg)

**pictures/p09-phone-dropped.jpg**

![pictures/p09-phone-dropped.jpg](pictures/p09-phone-dropped.jpg)

**pictures/p09-phone-gone.jpg**

![pictures/p09-phone-gone.jpg](pictures/p09-phone-gone.jpg)

**pictures/p10-away.jpg**

![pictures/p10-away.jpg](pictures/p10-away.jpg)

**pictures/p10-gopro-back.jpg**

![pictures/p10-gopro-back.jpg](pictures/p10-gopro-back.jpg)

**pictures/p10-gopro-lost-beside-the-fans.jpg**

![pictures/p10-gopro-lost-beside-the-fans.jpg](pictures/p10-gopro-lost-beside-the-fans.jpg)

**pictures/p10-phone-without-gopro.jpg**

![pictures/p10-phone-without-gopro.jpg](pictures/p10-phone-without-gopro.jpg)

**pictures/p11-box-off.jpg**

![pictures/p11-box-off.jpg](pictures/p11-box-off.jpg)

**pictures/p11-box-on.jpg**

![pictures/p11-box-on.jpg](pictures/p11-box-on.jpg)

**pictures/p11-moves.jpg**

![pictures/p11-moves.jpg](pictures/p11-moves.jpg)

**pictures/p13-ended.jpg**

![pictures/p13-ended.jpg](pictures/p13-ended.jpg)

**pictures/p13-live-again.jpg**

![pictures/p13-live-again.jpg](pictures/p13-live-again.jpg)

**pictures/PROBLEM-From-the-iPad-and-the-phone-to-the-match-and-back--jump.jpg**

![pictures/PROBLEM-From-the-iPad-and-the-phone-to-the-match-and-back--jump.jpg](pictures/PROBLEM-From-the-iPad-and-the-phone-to-the-match-and-back--jump.jpg)

**pictures/s01-court.jpg**

![pictures/s01-court.jpg](pictures/s01-court.jpg)
