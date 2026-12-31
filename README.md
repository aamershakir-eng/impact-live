# Test results, arm64

```
Impact Live, test in the iPad simulator
machine:       arm64, macOS 15.8.3, run 43, commit a9758be
finished:      2026-12-31 06:38 UTC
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

Part extras
Files in ImpactWeb.bundle inside the built app:
    149452  control.html
      5283  overlay.html
    646036  scoreboard.html
   2151090  screens.html
     89645  friend.html
   1463589  Replay-short-in.mp4
   1212404  Replay-short-out.mp4

arm64

Tested with these web pages:
total 11192
-rw-r--r--  1 runner  staff   149584 Dec 31 06:27 control.html
-rw-r--r--  1 runner  staff    89645 Dec 31 06:27 friend.html
-rw-r--r--  1 runner  staff     5283 Dec 31 06:27 overlay.html
-rw-r--r--  1 runner  staff  1463589 Dec 31 06:27 Replay-short-in.mp4
-rw-r--r--  1 runner  staff  1212404 Dec 31 06:27 Replay-short-out.mp4
-rw-r--r--  1 runner  staff   646036 Dec 31 06:27 scoreboard.html
-rw-r--r--  1 runner  staff  2151090 Dec 31 06:27 screens.html

Problems the test saw:
none
```

## What Twitch got
```
twitch-1.flv: 35.7 MB
Duration: 00:03:23.22, start: 0.000000, bitrate: 1406 kb/s
Stream #0:0: Video: h264 (Main), yuv420p(tv, bt709, progressive), 1280x720 [SAR 1:1 DAR 16:9], 3072 kb/s, 30 fps, 30 tbr, 1k tbn
Stream #0:1: Audio: aac (LC), 48000 Hz, stereo, fltp, 131 kb/s
pieces older than live (replays): 2
   2:56.4 to 3:14.3: REPLAY from 2.7 s before live, camera clock 3:20.8 to 3:38.8
   3:18.3 to 3:21.2: REPLAY from 14.8 s before live, camera clock 3:30.7 to 3:33.5
BOOM tone (1000 Hz): 2:55.8 to 2:57.3 at -18 dB
iPad microphone (300 Hz, must never be there): never
GoPro sound (600 Hz, only while court sound is on): never
court sound around BOOM: nothing to compare
volumedetect 2:54.8 to 2:58.3: mean_volume: -91.0 dB, max_volume: -91.0 dB
picture standing still for 0.3 s or more: 8 times, 134.4 s in all: 0:00.2 (1.8 s), 0:02.0 (4.0 s), 0:50.5 (6.0 s), 0:56.6 (4.4 s), 1:01.0 (2.0 s), 1:03.0 (113.4 s), 3:15.0 (0.3 s), 3:15.8 (2.5 s)
volumedetect whole stream: mean_volume: -38.9 dB, max_volume: -14.8 dB

twitch-2.flv: 1.1 MB
Duration: 00:00:04.78, start: 0.000000, bitrate: 1767 kb/s
Stream #0:0: Video: h264 (Main), yuv420p(tv, bt709, progressive), 1280x720 [SAR 1:1 DAR 16:9], 1126 kb/s, 30 fps, 30 tbr, 1k tbn, start 0.166000
Stream #0:1: Audio: aac (LC), 48000 Hz, stereo, fltp, 131 kb/s
pieces older than live (replays): 0
BOOM tone (1000 Hz): never
iPad microphone (300 Hz, must never be there): never
GoPro sound (600 Hz, only while court sound is on): never
court sound around BOOM: nothing to compare
picture standing still for 0.3 s or more: 2 times, 4.0 s in all: 0:00.2 (2.0 s), 0:02.2 (2.0 s)
volumedetect whole stream: mean_volume: -91.0 dB, max_volume: -91.0 dB

twitch-3.flv: 2.7 MB
Duration: 00:00:23.23, start: 0.000000, bitrate: 929 kb/s
Stream #0:0: Video: h264 (Main), yuv420p(tv, bt709, progressive), 1920x1080 [SAR 1:1 DAR 16:9], 6144 kb/s, 30 fps, 30 tbr, 1k tbn, start 0.500000
Stream #0:1: Audio: aac (LC), 48000 Hz, stereo, fltp, 131 kb/s
pieces older than live (replays): 1
   0:15.7 to 0:19.3: REPLAY from 11.1 s before live, camera clock 4:41.6 to 4:45.2
BOOM tone (1000 Hz): 0:07.0 to 0:08.6 at -18 dB
iPad microphone (300 Hz, must never be there): never
GoPro sound (600 Hz, only while court sound is on): never
court sound around BOOM: nothing to compare
volumedetect 0:06.0 to 0:09.6: mean_volume: -20.9 dB, max_volume: -14.8 dB
picture standing still for 0.3 s or more: 1 times, 0.3 s in all: 0:10.5 (0.3 s)
volumedetect whole stream: mean_volume: -29.4 dB, max_volume: -14.8 dB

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

**twitch/look-10-ACE-pop-up-a.jpg**

![twitch/look-10-ACE-pop-up-a.jpg](twitch/look-10-ACE-pop-up-a.jpg)

**twitch/look-10-ACE-pop-up-b.jpg**

![twitch/look-10-ACE-pop-up-b.jpg](twitch/look-10-ACE-pop-up-b.jpg)

**twitch/look-10-ACE-replay-a.jpg**

![twitch/look-10-ACE-replay-a.jpg](twitch/look-10-ACE-replay-a.jpg)

**twitch/look-10-ACE-replay-b.jpg**

![twitch/look-10-ACE-replay-b.jpg](twitch/look-10-ACE-replay-b.jpg)

**twitch/look-18m-BOOM-after-camera-stop-pop-up-a.jpg**

![twitch/look-18m-BOOM-after-camera-stop-pop-up-a.jpg](twitch/look-18m-BOOM-after-camera-stop-pop-up-a.jpg)

**twitch/look-18m-BOOM-after-camera-stop-pop-up-b.jpg**

![twitch/look-18m-BOOM-after-camera-stop-pop-up-b.jpg](twitch/look-18m-BOOM-after-camera-stop-pop-up-b.jpg)

**twitch/look-22-BOOM-other-size-pop-up-a.jpg**

![twitch/look-22-BOOM-other-size-pop-up-a.jpg](twitch/look-22-BOOM-other-size-pop-up-a.jpg)

**twitch/look-22-BOOM-other-size-pop-up-b.jpg**

![twitch/look-22-BOOM-other-size-pop-up-b.jpg](twitch/look-22-BOOM-other-size-pop-up-b.jpg)

**twitch/look-22-BOOM-other-size-replay-a.jpg**

![twitch/look-22-BOOM-other-size-replay-a.jpg](twitch/look-22-BOOM-other-size-replay-a.jpg)

**twitch/look-22-BOOM-other-size-replay-b.jpg**

![twitch/look-22-BOOM-other-size-replay-b.jpg](twitch/look-22-BOOM-other-size-replay-b.jpg)

**twitch/look-camera-stopped-a.jpg**

![twitch/look-camera-stopped-a.jpg](twitch/look-camera-stopped-a.jpg)

**twitch/look-camera-stopped-b.jpg**

![twitch/look-camera-stopped-b.jpg](twitch/look-camera-stopped-b.jpg)

**twitch/look-court-a.jpg**

![twitch/look-court-a.jpg](twitch/look-court-a.jpg)

**twitch/look-court-b.jpg**

![twitch/look-court-b.jpg](twitch/look-court-b.jpg)

**twitch/look-intro-a.jpg**

![twitch/look-intro-a.jpg](twitch/look-intro-a.jpg)

**twitch/look-intro-b.jpg**

![twitch/look-intro-b.jpg](twitch/look-intro-b.jpg)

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

**twitch/stream-2-sheet-1.jpg**

![twitch/stream-2-sheet-1.jpg](twitch/stream-2-sheet-1.jpg)

**twitch/stream-3-sheet-1.jpg**

![twitch/stream-3-sheet-1.jpg](twitch/stream-3-sheet-1.jpg)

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

**pictures/10-ACE-1-just-tapped.jpg**

![pictures/10-ACE-1-just-tapped.jpg](pictures/10-ACE-1-just-tapped.jpg)

**pictures/10-ACE-2-pop-up.jpg**

![pictures/10-ACE-2-pop-up.jpg](pictures/10-ACE-2-pop-up.jpg)

**pictures/18i-stop-camera-one-tap.jpg**

![pictures/18i-stop-camera-one-tap.jpg](pictures/18i-stop-camera-one-tap.jpg)

**pictures/18j-camera-stopped.jpg**

![pictures/18j-camera-stopped.jpg](pictures/18j-camera-stopped.jpg)

**pictures/18k-camera-starting.jpg**

![pictures/18k-camera-starting.jpg](pictures/18k-camera-starting.jpg)

**pictures/18l-camera-back.jpg**

![pictures/18l-camera-back.jpg](pictures/18l-camera-back.jpg)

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

**pictures/mac-desktop-at-end.jpg**

![pictures/mac-desktop-at-end.jpg](pictures/mac-desktop-at-end.jpg)

**pictures/mac-desktop-at-start.jpg**

![pictures/mac-desktop-at-start.jpg](pictures/mac-desktop-at-start.jpg)
