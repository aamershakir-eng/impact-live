# Test results, arm64

```
Impact Live, test in the iPad simulator
machine:       arm64, macOS 26.7.3, run 88, commit f91b894
finished:      2027-01-01 03:58 UTC
job:           success
test reached:  15 of 15 steps were tried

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
twitch-1.flv: 17.6 MB
Duration: 00:03:23.10, start: 0.000000, bitrate: 692 kb/s
Stream #0:0: Video: h264 (Main), yuv420p(tv, bt709, progressive), 854x480 [SAR 1:1 DAR 427:240], 512 kb/s, 30 fps, 30 tbr, 1k tbn
Stream #0:1: Audio: aac (LC), 48000 Hz, stereo, fltp, 65 kb/s
pieces older than live (replays): 1
   3:00.5 to 3:14.2: REPLAY from 0.8 s before live, camera clock 3:26.6 to 3:40.3
BOOM tone (1000 Hz): 3:10.7 to 3:12.3 at -18 dB
iPad microphone (300 Hz, must never be there): 3:10.8 to 3:12.3 at -47 dB
sound of the fans' phone (1700 Hz, must never be there): 3:10.8 to 3:12.2 at -49 dB
GoPro sound (600 Hz, only while court sound is on): never
court sound around BOOM: nothing to compare
volumedetect 3:09.7 to 3:13.3: mean_volume: -25.5 dB, max_volume: -11.2 dB
picture standing still for 0.3 s or more: 10 times, 133.9 s in all: 0:00.3 (0.5 s), 0:00.8 (1.0 s), 0:02.0 (2.0 s), 0:04.0 (2.0 s), 0:44.5 (5.4 s), 0:57.6 (1.8 s), 0:59.5 (4.0 s), 1:03.5 (1.9 s), 1:05.5 (3.0 s), 1:08.5 (112.1 s)
volumedetect whole stream: mean_volume: -39.2 dB, max_volume: -11.2 dB

twitch-2.flv: 0.2 MB
Duration: 00:00:04.89, start: 0.000000, bitrate: 400 kb/s
Stream #0:0: Video: h264 (Main), yuv420p(tv, bt709, progressive), 854x480 [SAR 1:1 DAR 427:240], 512 kb/s, 30 fps, 30 tbr, 1k tbn
Stream #0:1: Audio: aac (LC), 48000 Hz, stereo, fltp, 65 kb/s
pieces older than live (replays): 0
BOOM tone (1000 Hz): never
iPad microphone (300 Hz, must never be there): never
sound of the fans' phone (1700 Hz, must never be there): never
GoPro sound (600 Hz, only while court sound is on): never
court sound around BOOM: nothing to compare
picture standing still for 0.3 s or more: 0 times, 0.0 s in all: 
volumedetect whole stream: mean_volume: -91.0 dB, max_volume: -91.0 dB

twitch-3.flv: 1.6 MB
Duration: 00:00:19.71, start: 0.000000, bitrate: 641 kb/s
Stream #0:0: Video: h264 (Main), yuv420p(tv, bt709, progressive), 1280x720 [SAR 1:1 DAR 16:9], 819 kb/s, 30 fps, 30 tbr, 1k tbn
Stream #0:1: Audio: aac (LC), 48000 Hz, stereo, fltp, 98 kb/s
pieces older than live (replays): 0
BOOM tone (1000 Hz): 0:08.2 to 0:09.8 at -18 dB
iPad microphone (300 Hz, must never be there): never
sound of the fans' phone (1700 Hz, must never be there): never
GoPro sound (600 Hz, only while court sound is on): never
court sound around BOOM: nothing to compare
volumedetect 0:07.2 to 0:10.8: mean_volume: -21.7 dB, max_volume: -14.7 dB
picture standing still for 0.3 s or more: 0 times, 0.0 s in all: 
volumedetect whole stream: mean_volume: -29.1 dB, max_volume: -14.7 dB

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

**twitch/look-22-BOOM-other-size-pop-up-a.jpg**

![twitch/look-22-BOOM-other-size-pop-up-a.jpg](twitch/look-22-BOOM-other-size-pop-up-a.jpg)

**twitch/look-22-BOOM-other-size-pop-up-b.jpg**

![twitch/look-22-BOOM-other-size-pop-up-b.jpg](twitch/look-22-BOOM-other-size-pop-up-b.jpg)

**twitch/look-22-BOOM-other-size-replay-a.jpg**

![twitch/look-22-BOOM-other-size-replay-a.jpg](twitch/look-22-BOOM-other-size-replay-a.jpg)

**twitch/look-22-BOOM-other-size-replay-b.jpg**

![twitch/look-22-BOOM-other-size-replay-b.jpg](twitch/look-22-BOOM-other-size-replay-b.jpg)

**twitch/look-bracket-a.jpg**

![twitch/look-bracket-a.jpg](twitch/look-bracket-a.jpg)

**twitch/look-bracket-b.jpg**

![twitch/look-bracket-b.jpg](twitch/look-bracket-b.jpg)

**twitch/look-camera-stopped-a.jpg**

![twitch/look-camera-stopped-a.jpg](twitch/look-camera-stopped-a.jpg)

**twitch/look-camera-stopped-b.jpg**

![twitch/look-camera-stopped-b.jpg](twitch/look-camera-stopped-b.jpg)

**twitch/look-court-a.jpg**

![twitch/look-court-a.jpg](twitch/look-court-a.jpg)

**twitch/look-court-after-bracket-a.jpg**

![twitch/look-court-after-bracket-a.jpg](twitch/look-court-after-bracket-a.jpg)

**twitch/look-court-after-bracket-b.jpg**

![twitch/look-court-after-bracket-b.jpg](twitch/look-court-after-bracket-b.jpg)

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

**pictures/10-ACE-1-just-tapped.jpg**

![pictures/10-ACE-1-just-tapped.jpg](pictures/10-ACE-1-just-tapped.jpg)

**pictures/18f-bracket.jpg**

![pictures/18f-bracket.jpg](pictures/18f-bracket.jpg)

**pictures/18i-stop-camera-one-tap.jpg**

![pictures/18i-stop-camera-one-tap.jpg](pictures/18i-stop-camera-one-tap.jpg)

**pictures/18j-camera-stopped.jpg**

![pictures/18j-camera-stopped.jpg](pictures/18j-camera-stopped.jpg)

**pictures/18k-camera-starting.jpg**

![pictures/18k-camera-starting.jpg](pictures/18k-camera-starting.jpg)

**pictures/18l-camera-back.jpg**

![pictures/18l-camera-back.jpg](pictures/18l-camera-back.jpg)

**pictures/18m-BOOM-after-camera-stop-2-pop-up.jpg**

![pictures/18m-BOOM-after-camera-stop-2-pop-up.jpg](pictures/18m-BOOM-after-camera-stop-2-pop-up.jpg)

**pictures/20-ended.jpg**

![pictures/20-ended.jpg](pictures/20-ended.jpg)

**pictures/20b-practice.jpg**

![pictures/20b-practice.jpg](pictures/20b-practice.jpg)

**pictures/21-other-size-court.jpg**

![pictures/21-other-size-court.jpg](pictures/21-other-size-court.jpg)

**pictures/22-BOOM-other-size-2-pop-up.jpg**

![pictures/22-BOOM-other-size-2-pop-up.jpg](pictures/22-BOOM-other-size-2-pop-up.jpg)

**pictures/22b-share.jpg**

![pictures/22b-share.jpg](pictures/22b-share.jpg)

**pictures/23-opened-again.jpg**

![pictures/23-opened-again.jpg](pictures/23-opened-again.jpg)

**pictures/mac-desktop-at-end.jpg**

![pictures/mac-desktop-at-end.jpg](pictures/mac-desktop-at-end.jpg)

**pictures/mac-desktop-at-start.jpg**

![pictures/mac-desktop-at-start.jpg](pictures/mac-desktop-at-start.jpg)
