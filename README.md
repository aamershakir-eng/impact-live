# Test results, arm64

```
Impact Live, test in the iPad simulator
machine:       arm64, macOS 15.8.3, run 40, commit c5155ff
finished:      2026-12-31 05:50 UTC
job:           success
test reached:  all 14 steps were tried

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

Part link
Files in ImpactWeb.bundle inside the built app:
    140077  control.html
      5202  overlay.html
    645286  scoreboard.html
   2150633  screens.html
     89559  friend.html
   1463589  Replay-short-in.mp4
   1212404  Replay-short-out.mp4

arm64

Tested with these web pages:
total 11192
-rw-r--r--  1 runner  staff   149452 Dec 31 05:42 control.html
-rw-r--r--  1 runner  staff    89645 Dec 31 05:42 friend.html
-rw-r--r--  1 runner  staff     5283 Dec 31 05:42 overlay.html
-rw-r--r--  1 runner  staff  1463589 Dec 31 05:42 Replay-short-in.mp4
-rw-r--r--  1 runner  staff  1212404 Dec 31 05:42 Replay-short-out.mp4
-rw-r--r--  1 runner  staff   646036 Dec 31 05:42 scoreboard.html
-rw-r--r--  1 runner  staff  2151090 Dec 31 05:42 screens.html

Problems the test saw:
none
```

## What Twitch got
```
twitch-1.flv: 42.9 MB
Duration: 00:03:09.29, start: 0.000000, bitrate: 1811 kb/s
Stream #0:0: Video: h264 (Main), yuv420p(tv, bt709, progressive), 1280x720 [SAR 1:1 DAR 16:9], 3072 kb/s, 30 fps, 30 tbr, 1k tbn, start 1.966000
Stream #0:1: Audio: aac (LC), 48000 Hz, stereo, fltp, 131 kb/s
pieces older than live (replays): 5
   0:37.8 to 0:43.7: REPLAY from 9.8 s before live, camera clock 0:55.5 to 1:01.4
   1:47.3 to 1:49.4: REPLAY from 79.2 s before live, camera clock 0:55.7 to 0:57.8
   2:37.0 to 2:46.0: REPLAY from 1.1 s before live, camera clock 3:03.4 to 3:12.4
   2:48.8 to 2:52.7: REPLAY from 12.9 s before live, camera clock 3:03.5 to 3:07.3
   2:59.6 to 3:08.9: REPLAY from 1.1 s before live, camera clock 3:26.1 to 3:35.4
BOOM tone (1000 Hz): 0:29.2 to 0:30.7 at -18 dB; 2:17.6 to 2:19.2 at -18 dB
iPad microphone (300 Hz, must never be there): never
GoPro sound (600 Hz, only while court sound is on): never
court sound around BOOM: nothing to compare
volumedetect 0:28.2 to 0:31.7: mean_volume: -91.0 dB, max_volume: -91.0 dB
volumedetect 2:16.6 to 2:20.2: mean_volume: -91.0 dB, max_volume: -91.0 dB
picture standing still for 0.3 s or more: 11 times, 20.3 s in all: 0:02.0 (3.9 s), 1:58.7 (0.3 s), 1:59.1 (0.4 s), 2:03.4 (0.4 s), 2:06.8 (2.0 s), 2:08.8 (3.8 s), 2:12.6 (6.5 s), 2:35.9 (1.1 s), 2:47.7 (1.1 s), 2:57.9 (0.3 s), 2:58.4 (0.4 s)
volumedetect whole stream: mean_volume: -35.2 dB, max_volume: -14.8 dB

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

**twitch/look-court-a.jpg**

![twitch/look-court-a.jpg](twitch/look-court-a.jpg)

**twitch/look-court-b.jpg**

![twitch/look-court-b.jpg](twitch/look-court-b.jpg)

**twitch/look-intro-a.jpg**

![twitch/look-intro-a.jpg](twitch/look-intro-a.jpg)

**twitch/look-intro-b.jpg**

![twitch/look-intro-b.jpg](twitch/look-intro-b.jpg)

**twitch/look-match-end-two-sets-a.jpg**

![twitch/look-match-end-two-sets-a.jpg](twitch/look-match-end-two-sets-a.jpg)

**twitch/look-match-end-two-sets-b.jpg**

![twitch/look-match-end-two-sets-b.jpg](twitch/look-match-end-two-sets-b.jpg)

**twitch/look-next-a.jpg**

![twitch/look-next-a.jpg](twitch/look-next-a.jpg)

**twitch/look-next-b.jpg**

![twitch/look-next-b.jpg](twitch/look-next-b.jpg)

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

**pictures/03-sounds-page.jpg**

![pictures/03-sounds-page.jpg](pictures/03-sounds-page.jpg)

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

**pictures/09-BOOM-2-pop-up.jpg**

![pictures/09-BOOM-2-pop-up.jpg](pictures/09-BOOM-2-pop-up.jpg)

**pictures/09-BOOM-3-replay.jpg**

![pictures/09-BOOM-3-replay.jpg](pictures/09-BOOM-3-replay.jpg)

**pictures/18e2-match-end-two-sets.jpg**

![pictures/18e2-match-end-two-sets.jpg](pictures/18e2-match-end-two-sets.jpg)

**pictures/18f2-share-while-live.jpg**

![pictures/18f2-share-while-live.jpg](pictures/18f2-share-while-live.jpg)

**pictures/18g-link.jpg**

![pictures/18g-link.jpg](pictures/18g-link.jpg)

**pictures/19c-next.jpg**

![pictures/19c-next.jpg](pictures/19c-next.jpg)

**pictures/19d-next-countdown.jpg**

![pictures/19d-next-countdown.jpg](pictures/19d-next-countdown.jpg)

**pictures/20-ended.jpg**

![pictures/20-ended.jpg](pictures/20-ended.jpg)

**pictures/mac-desktop-at-end.jpg**

![pictures/mac-desktop-at-end.jpg](pictures/mac-desktop-at-end.jpg)

**pictures/mac-desktop-at-start.jpg**

![pictures/mac-desktop-at-start.jpg](pictures/mac-desktop-at-start.jpg)
