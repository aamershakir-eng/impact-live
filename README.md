# Test results, x86_64

```
Impact Live, test in the iPad simulator
machine:       x86_64, macOS 26.7.3, run 76, commit d026ee0
finished:      2026-12-31 20:49 UTC
job:           failure
test reached:  all 15 steps were tried

Steps of the job (success, failure, skipped):
  success    ready
  success    app
  success    inside
  success    tools
  failure    play
  success    look

Exit codes:
look 0

Part extras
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
-rw-r--r--  1 runner  staff   185220 Dec 31 20:33 control.html
-rw-r--r--  1 runner  staff    89843 Dec 31 20:33 friend.html
-rw-r--r--  1 runner  staff    13307 Dec 31 20:33 label-interview.png
-rw-r--r--  1 runner  staff     3136 Dec 31 20:33 label-live.png
-rw-r--r--  1 runner  staff     8610 Dec 31 20:33 overlay.html
-rw-r--r--  1 runner  staff  1463589 Dec 31 20:33 Replay-short-in.mp4
-rw-r--r--  1 runner  staff  1212404 Dec 31 20:33 Replay-short-out.mp4
-rw-r--r--  1 runner  staff   845754 Dec 31 20:33 scoreboard.html
-rw-r--r--  1 runner  staff  2466761 Dec 31 20:33 screens.html

Problems the test saw:
not seen: the match intro plays
```

## What Twitch got
```
twitch-1.flv: 17.0 MB
Duration: 00:03:46.46, start: 0.000000, bitrate: 601 kb/s
Stream #0:0: Video: h264 (Main), yuv420p(tv, bt709, progressive), 854x480 [SAR 1:1 DAR 427:240], 512 kb/s, 30 fps, 30 tbr, 1k tbn
Stream #0:1: Audio: aac (LC), 48000 Hz, stereo, fltp, 65 kb/s
pieces older than live (replays): 2
   0:31.1 to 0:33.6: REPLAY from 10.2 s before live, camera clock 0:45.4 to 0:48.0
   0:35.8 to 0:37.3: REPLAY from 10.0 s before live, camera clock 0:50.0 to 0:51.9
BOOM tone (1000 Hz): 3:02.7 to 3:04.2 at -18 dB
iPad microphone (300 Hz, must never be there): 3:02.7 to 3:04.2 at -47 dB
GoPro sound (600 Hz, only while court sound is on): never
court sound around BOOM: nothing to compare
volumedetect 3:01.7 to 3:05.2: mean_volume: -91.0 dB, max_volume: -91.0 dB
picture standing still for 0.3 s or more: 33 times, 152.9 s in all: 0:00.2 (0.4 s), 0:00.6 (1.2 s), 0:02.0 (6.9 s), 0:09.2 (0.3 s), 0:10.1 (0.6 s), 0:10.7 (6.2 s), 0:17.6 (1.5 s), 0:19.1 (3.4 s), 0:27.3 (0.4 s), 0:29.6 (0.3 s), 0:46.3 (0.5 s), 0:47.4 (0.4 s), 0:48.7 (0.8 s), 0:50.0 (0.6 s), 0:51.3 (0.4 s), 0:52.1 (0.3 s), 0:52.8 (0.3 s), 0:54.0 (0.4 s), 0:55.9 (0.3 s), 0:56.9 (0.5 s), 0:59.2 (0.3 s), 1:02.5 (0.3 s), 1:02.9 (0.3 s), 1:03.2 (0.4 s), 1:03.6 (0.4 s), 1:03.9 (0.3 s), 1:04.3 (0.3 s), 1:05.1 (0.6 s), 1:10.8 (0.3 s), 1:14.0 (6.9 s), 1:20.9 (4.1 s), 1:25.0 (112.6 s), 3:35.5 (0.3 s)
volumedetect whole stream: mean_volume: -39.1 dB, max_volume: -11.2 dB

twitch-3.flv: 1.3 MB
Duration: 00:00:24.32, start: 0.000000, bitrate: 414 kb/s
Stream #0:0: Video: h264 (Main), yuv420p(tv, bt709, progressive), 1280x720 [SAR 1:1 DAR 16:9], 408 kb/s, 30 fps, 30 tbr, 1k tbn
Stream #0:1: Audio: aac (LC), 48000 Hz, stereo, fltp, 98 kb/s
pieces older than live (replays): 0
BOOM tone (1000 Hz): 0:08.2 to 0:09.8 at -18 dB
iPad microphone (300 Hz, must never be there): never
GoPro sound (600 Hz, only while court sound is on): never
court sound around BOOM: nothing to compare
volumedetect 0:07.2 to 0:10.8: mean_volume: -21.1 dB, max_volume: -14.7 dB
picture standing still for 0.3 s or more: 5 times, 2.2 s in all: 0:16.4 (0.4 s), 0:16.8 (0.5 s), 0:17.3 (0.5 s), 0:17.8 (0.4 s), 0:18.2 (0.4 s)
volumedetect whole stream: mean_volume: -29.5 dB, max_volume: -14.7 dB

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

**pictures/01-home-no-camera.jpg**

![pictures/01-home-no-camera.jpg](pictures/01-home-no-camera.jpg)

**pictures/02-home-camera-on.jpg**

![pictures/02-home-camera-on.jpg](pictures/02-home-camera-on.jpg)

**pictures/10-ACE-3-replay.jpg**

![pictures/10-ACE-3-replay.jpg](pictures/10-ACE-3-replay.jpg)

**pictures/18k-camera-starting.jpg**

![pictures/18k-camera-starting.jpg](pictures/18k-camera-starting.jpg)

**pictures/18l-camera-back.jpg**

![pictures/18l-camera-back.jpg](pictures/18l-camera-back.jpg)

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
