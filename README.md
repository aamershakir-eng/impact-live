# Test results, arm64

```
Impact Live, test in the iPad simulator
machine:       arm64, macOS 26.7.3, run 88, commit f91b894
finished:      2027-01-01 03:58 UTC
job:           success
test reached:  11 of 11 steps were tried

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

Part technical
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
-rw-r--r--  1 runner  staff   212878 Jan  1 03:50 control.html
-rw-r--r--  1 runner  staff    14377 Jan  1 03:50 fan-frame.png
-rw-r--r--  1 runner  staff    15653 Jan  1 03:50 fan-sign.png
-rw-r--r--  1 runner  staff   104081 Jan  1 03:50 friend.html
-rw-r--r--  1 runner  staff    12179 Jan  1 03:50 label-fans-big.png
-rw-r--r--  1 runner  staff     5212 Jan  1 03:50 label-fans.png
-rw-r--r--  1 runner  staff    13307 Jan  1 03:50 label-interview.png
-rw-r--r--  1 runner  staff     3136 Jan  1 03:50 label-live.png
-rw-r--r--  1 runner  staff    25230 Jan  1 03:50 overlay.html
-rw-r--r--  1 runner  staff  1463589 Jan  1 03:50 Replay-short-in.mp4
-rw-r--r--  1 runner  staff  1212404 Jan  1 03:50 Replay-short-out.mp4
-rw-r--r--  1 runner  staff   857389 Jan  1 03:50 scoreboard.html
-rw-r--r--  1 runner  staff  2829651 Jan  1 03:50 screens.html
-rw-r--r--  1 runner  staff     7022 Jan  1 03:50 tag-fans.png
-rw-r--r--  1 runner  staff     8299 Jan  1 03:50 tag-interview.png
-rw-r--r--  1 runner  staff     4706 Jan  1 03:50 tag-live.png
-rw-r--r--  1 runner  staff    26174 Jan  1 03:50 two-bg.jpg

Problems the test saw:
none
```

## What Twitch got
```
twitch-1.flv: 15.4 MB
Duration: 00:02:49.77, start: 0.000000, bitrate: 726 kb/s
Stream #0:0: Video: h264 (Main), yuv420p(tv, bt709, progressive), 854x480 [SAR 1:1 DAR 427:240], 512 kb/s, 30 fps, 30 tbr, 1k tbn, start 1.966000
Stream #0:1: Audio: aac (LC), 48000 Hz, stereo, fltp, 65 kb/s
pieces older than live (replays): 2
   2:32.3 to 2:34.2: REPLAY from 77.5 s before live, camera clock 1:37.8 to 1:39.7
   2:34.3 to 2:35.7: REPLAY from 76.7 s before live, camera clock 1:40.6 to 1:41.9
BOOM tone (1000 Hz): 0:56.3 to 0:57.8 at -18 dB; 1:18.4 to 1:20.0 at -18 dB
iPad microphone (300 Hz, must never be there): 0:56.3 to 0:57.8 at -47 dB; 1:18.4 to 1:19.9 at -47 dB
sound of the fans' phone (1700 Hz, must never be there): 0:56.4 to 0:57.8 at -49 dB; 1:18.5 to 1:19.9 at -49 dB
GoPro sound (600 Hz, only while court sound is on): never
court sound around BOOM: nothing to compare
volumedetect 0:55.3 to 0:58.8: mean_volume: -21.6 dB, max_volume: -11.2 dB
volumedetect 1:17.4 to 1:21.0: mean_volume: -22.1 dB, max_volume: -12.8 dB
picture standing still for 0.3 s or more: 8 times, 7.4 s in all: 0:02.0 (2.0 s), 0:04.0 (2.5 s), 0:10.6 (0.3 s), 0:36.0 (0.3 s), 0:36.6 (0.4 s), 0:37.0 (0.4 s), 1:56.7 (0.8 s), 2:17.3 (0.7 s)
volumedetect whole stream: mean_volume: -35.2 dB, max_volume: -11.2 dB

```
- [twitch/stream-1.mp4](twitch/stream-1.mp4)
- [twitch/stream-1-what-was-on-air.txt](twitch/stream-1-what-was-on-air.txt)
- [steps.txt](steps.txt)

## Pictures

**twitch/stream-1-graph.png**

![twitch/stream-1-graph.png](twitch/stream-1-graph.png)

**twitch/look-13b-BOOM-21-pop-up-a.jpg**

![twitch/look-13b-BOOM-21-pop-up-a.jpg](twitch/look-13b-BOOM-21-pop-up-a.jpg)

**twitch/look-13b-BOOM-21-pop-up-b.jpg**

![twitch/look-13b-BOOM-21-pop-up-b.jpg](twitch/look-13b-BOOM-21-pop-up-b.jpg)

**twitch/look-13b-BOOM-21-replay-a.jpg**

![twitch/look-13b-BOOM-21-replay-a.jpg](twitch/look-13b-BOOM-21-replay-a.jpg)

**twitch/look-13b-BOOM-21-replay-b.jpg**

![twitch/look-13b-BOOM-21-replay-b.jpg](twitch/look-13b-BOOM-21-replay-b.jpg)

**twitch/look-13c-BOOM-21-again-pop-up-a.jpg**

![twitch/look-13c-BOOM-21-again-pop-up-a.jpg](twitch/look-13c-BOOM-21-again-pop-up-a.jpg)

**twitch/look-13c-BOOM-21-again-pop-up-b.jpg**

![twitch/look-13c-BOOM-21-again-pop-up-b.jpg](twitch/look-13c-BOOM-21-again-pop-up-b.jpg)

**twitch/look-13c-BOOM-21-again-replay-a.jpg**

![twitch/look-13c-BOOM-21-again-replay-a.jpg](twitch/look-13c-BOOM-21-again-replay-a.jpg)

**twitch/look-13c-BOOM-21-again-replay-b.jpg**

![twitch/look-13c-BOOM-21-again-replay-b.jpg](twitch/look-13c-BOOM-21-again-replay-b.jpg)

**twitch/look-court-a.jpg**

![twitch/look-court-a.jpg](twitch/look-court-a.jpg)

**twitch/look-court-b.jpg**

![twitch/look-court-b.jpg](twitch/look-court-b.jpg)

**twitch/look-intro-a.jpg**

![twitch/look-intro-a.jpg](twitch/look-intro-a.jpg)

**twitch/look-intro-b.jpg**

![twitch/look-intro-b.jpg](twitch/look-intro-b.jpg)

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

**twitch/look-technical-time-out-a.jpg**

![twitch/look-technical-time-out-a.jpg](twitch/look-technical-time-out-a.jpg)

**twitch/look-technical-time-out-b.jpg**

![twitch/look-technical-time-out-b.jpg](twitch/look-technical-time-out-b.jpg)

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

**pictures/01-home-no-camera.jpg**

![pictures/01-home-no-camera.jpg](pictures/01-home-no-camera.jpg)

**pictures/02-home-camera-on.jpg**

![pictures/02-home-camera-on.jpg](pictures/02-home-camera-on.jpg)

**pictures/03b-switches.jpg**

![pictures/03b-switches.jpg](pictures/03b-switches.jpg)

**pictures/04-live-soon.jpg**

![pictures/04-live-soon.jpg](pictures/04-live-soon.jpg)

**pictures/05-live-court.jpg**

![pictures/05-live-court.jpg](pictures/05-live-court.jpg)

**pictures/06-zoom-back.jpg**

![pictures/06-zoom-back.jpg](pictures/06-zoom-back.jpg)

**pictures/06-zoom.jpg**

![pictures/06-zoom.jpg](pictures/06-zoom.jpg)

**pictures/06b-sounds-while-live.jpg**

![pictures/06b-sounds-while-live.jpg](pictures/06b-sounds-while-live.jpg)

**pictures/13b-BOOM-21-1-just-tapped.jpg**

![pictures/13b-BOOM-21-1-just-tapped.jpg](pictures/13b-BOOM-21-1-just-tapped.jpg)

**pictures/13b-BOOM-21-2-pop-up.jpg**

![pictures/13b-BOOM-21-2-pop-up.jpg](pictures/13b-BOOM-21-2-pop-up.jpg)

**pictures/13c-BOOM-21-again-1-just-tapped.jpg**

![pictures/13c-BOOM-21-again-1-just-tapped.jpg](pictures/13c-BOOM-21-again-1-just-tapped.jpg)

**pictures/13c-BOOM-21-again-2-pop-up.jpg**

![pictures/13c-BOOM-21-again-2-pop-up.jpg](pictures/13c-BOOM-21-again-2-pop-up.jpg)

**pictures/13c-technical-time-out.jpg**

![pictures/13c-technical-time-out.jpg](pictures/13c-technical-time-out.jpg)

**pictures/18a-set-winner.jpg**

![pictures/18a-set-winner.jpg](pictures/18a-set-winner.jpg)

**pictures/18b-replays-by-themselves.jpg**

![pictures/18b-replays-by-themselves.jpg](pictures/18b-replays-by-themselves.jpg)

**pictures/20-ended.jpg**

![pictures/20-ended.jpg](pictures/20-ended.jpg)

**pictures/mac-desktop-at-end.jpg**

![pictures/mac-desktop-at-end.jpg](pictures/mac-desktop-at-end.jpg)

**pictures/mac-desktop-at-start.jpg**

![pictures/mac-desktop-at-start.jpg](pictures/mac-desktop-at-start.jpg)
