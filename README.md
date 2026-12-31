# Test results, arm64

```
Impact Live, test in the iPad simulator
machine:       arm64, macOS 15.8.3, run 61, commit b677a60
finished:      2026-12-31 16:41 UTC
job:           success
test reached:  all 12 steps were tried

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

Part added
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
-rw-r--r--  1 runner  staff   168173 Dec 31 16:33 control.html
-rw-r--r--  1 runner  staff    89843 Dec 31 16:33 friend.html
-rw-r--r--  1 runner  staff     5356 Dec 31 16:33 overlay.html
-rw-r--r--  1 runner  staff  1463589 Dec 31 16:33 Replay-short-in.mp4
-rw-r--r--  1 runner  staff  1212404 Dec 31 16:33 Replay-short-out.mp4
-rw-r--r--  1 runner  staff   646854 Dec 31 16:33 scoreboard.html
-rw-r--r--  1 runner  staff  2152672 Dec 31 16:33 screens.html

Problems the test saw:
none
```

## What Twitch got
```
twitch-1.flv: 10.7 MB
Duration: 00:02:06.89, start: 0.000000, bitrate: 676 kb/s
Stream #0:0: Video: h264 (Main), yuv420p(tv, bt709, progressive), 854x480 [SAR 1:1 DAR 427:240], 512 kb/s, 30 fps, 30 tbr, 1k tbn
Stream #0:1: Audio: aac (LC), 48000 Hz, stereo, fltp, 65 kb/s
pieces older than live (replays): 3
   0:56.4 to 1:10.9: REPLAY from 1.0 s before live, camera clock 1:20.1 to 1:34.4
   1:11.8 to 1:13.3: REPLAY from 1.9 s before live, camera clock 1:34.6 to 1:35.9
   1:57.8 to 2:06.5: REPLAY from 5.6 s before live, camera clock 2:16.7 to 2:25.4
BOOM tone (1000 Hz): 1:07.0 to 1:08.6 at -18 dB; 1:35.2 to 1:36.8 at -18 dB
iPad microphone (300 Hz, must never be there): 1:07.0 to 1:08.6 at -47 dB; 1:35.2 to 1:36.8 at -47 dB
GoPro sound (600 Hz, only while court sound is on): never
court sound around BOOM: nothing to compare
volumedetect 1:06.0 to 1:09.6: mean_volume: -21.8 dB, max_volume: -11.2 dB
volumedetect 1:34.2 to 1:37.8: mean_volume: -91.0 dB, max_volume: -91.0 dB
picture standing still for 0.3 s or more: 18 times, 16.8 s in all: 0:00.3 (1.0 s), 0:01.3 (0.7 s), 0:02.0 (2.0 s), 0:04.0 (2.5 s), 0:30.5 (0.3 s), 0:36.0 (0.4 s), 0:43.2 (1.8 s), 0:45.0 (3.6 s), 0:56.0 (0.5 s), 1:17.0 (0.4 s), 1:22.7 (0.8 s), 1:34.6 (0.3 s), 1:35.5 (0.5 s), 1:40.5 (0.4 s), 1:42.3 (0.4 s), 1:46.7 (0.3 s), 1:52.8 (0.3 s), 1:55.1 (0.7 s)
volumedetect whole stream: mean_volume: -34.0 dB, max_volume: -11.2 dB

```
- [twitch/stream-1.mp4](twitch/stream-1.mp4)
- [twitch/stream-1-what-was-on-air.txt](twitch/stream-1-what-was-on-air.txt)
- [steps.txt](steps.txt)

## Pictures

**twitch/stream-1-graph.png**

![twitch/stream-1-graph.png](twitch/stream-1-graph.png)

**twitch/look-24f-BOOM-his-own-pop-up-a.jpg**

![twitch/look-24f-BOOM-his-own-pop-up-a.jpg](twitch/look-24f-BOOM-his-own-pop-up-a.jpg)

**twitch/look-24f-BOOM-his-own-pop-up-b.jpg**

![twitch/look-24f-BOOM-his-own-pop-up-b.jpg](twitch/look-24f-BOOM-his-own-pop-up-b.jpg)

**twitch/look-24f-BOOM-his-own-replay-a.jpg**

![twitch/look-24f-BOOM-his-own-replay-a.jpg](twitch/look-24f-BOOM-his-own-replay-a.jpg)

**twitch/look-24f-BOOM-his-own-replay-b.jpg**

![twitch/look-24f-BOOM-his-own-replay-b.jpg](twitch/look-24f-BOOM-his-own-replay-b.jpg)

**twitch/look-court-a.jpg**

![twitch/look-court-a.jpg](twitch/look-court-a.jpg)

**twitch/look-court-b.jpg**

![twitch/look-court-b.jpg](twitch/look-court-b.jpg)

**twitch/look-intro-a.jpg**

![twitch/look-intro-a.jpg](twitch/look-intro-a.jpg)

**twitch/look-intro-b.jpg**

![twitch/look-intro-b.jpg](twitch/look-intro-b.jpg)

**twitch/look-intro-his-own-a.jpg**

![twitch/look-intro-his-own-a.jpg](twitch/look-intro-his-own-a.jpg)

**twitch/look-intro-his-own-b.jpg**

![twitch/look-intro-his-own-b.jpg](twitch/look-intro-his-own-b.jpg)

**twitch/look-next-his-own-a.jpg**

![twitch/look-next-his-own-a.jpg](twitch/look-next-his-own-a.jpg)

**twitch/look-next-his-own-b.jpg**

![twitch/look-next-his-own-b.jpg](twitch/look-next-his-own-b.jpg)

**twitch/stream-1-sheet-1.jpg**

![twitch/stream-1-sheet-1.jpg](twitch/stream-1-sheet-1.jpg)

**twitch/stream-1-sheet-2.jpg**

![twitch/stream-1-sheet-2.jpg](twitch/stream-1-sheet-2.jpg)

**twitch/stream-1-sheet-3.jpg**

![twitch/stream-1-sheet-3.jpg](twitch/stream-1-sheet-3.jpg)

**twitch/stream-1-sheet-4.jpg**

![twitch/stream-1-sheet-4.jpg](twitch/stream-1-sheet-4.jpg)

**pictures/01-home-no-camera.jpg**

![pictures/01-home-no-camera.jpg](pictures/01-home-no-camera.jpg)

**pictures/02-home-camera-on.jpg**

![pictures/02-home-camera-on.jpg](pictures/02-home-camera-on.jpg)

**pictures/04-live-soon.jpg**

![pictures/04-live-soon.jpg](pictures/04-live-soon.jpg)

**pictures/05-live-court.jpg**

![pictures/05-live-court.jpg](pictures/05-live-court.jpg)

**pictures/06-zoom-back.jpg**

![pictures/06-zoom-back.jpg](pictures/06-zoom-back.jpg)

**pictures/06-zoom.jpg**

![pictures/06-zoom.jpg](pictures/06-zoom.jpg)

**pictures/18g-link.jpg**

![pictures/18g-link.jpg](pictures/18g-link.jpg)

**pictures/20-ended.jpg**

![pictures/20-ended.jpg](pictures/20-ended.jpg)

**pictures/22b-share.jpg**

![pictures/22b-share.jpg](pictures/22b-share.jpg)

**pictures/23-opened-again.jpg**

![pictures/23-opened-again.jpg](pictures/23-opened-again.jpg)

**pictures/24a-add-match.jpg**

![pictures/24a-add-match.jpg](pictures/24a-add-match.jpg)

**pictures/24c-add-match-filled-in.jpg**

![pictures/24c-add-match-filled-in.jpg](pictures/24c-add-match-filled-in.jpg)

**pictures/24e-next-with-his-own.jpg**

![pictures/24e-next-with-his-own.jpg](pictures/24e-next-with-his-own.jpg)

**pictures/24f-BOOM-his-own-1-just-tapped.jpg**

![pictures/24f-BOOM-his-own-1-just-tapped.jpg](pictures/24f-BOOM-his-own-1-just-tapped.jpg)

**pictures/mac-desktop-at-end.jpg**

![pictures/mac-desktop-at-end.jpg](pictures/mac-desktop-at-end.jpg)

**pictures/mac-desktop-at-start.jpg**

![pictures/mac-desktop-at-start.jpg](pictures/mac-desktop-at-start.jpg)
