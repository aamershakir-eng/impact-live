# Test results, arm64

```
Impact Live, test in the iPad simulator
machine:       arm64, macOS 26.7.3, run 88, commit f91b894
finished:      2027-01-01 04:22 UTC
job:           success
test reached:  12 of 12 steps were tried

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
-rw-r--r--  1 runner  staff   212878 Jan  1 04:15 control.html
-rw-r--r--  1 runner  staff    14377 Jan  1 04:15 fan-frame.png
-rw-r--r--  1 runner  staff    15653 Jan  1 04:15 fan-sign.png
-rw-r--r--  1 runner  staff   104081 Jan  1 04:15 friend.html
-rw-r--r--  1 runner  staff    12179 Jan  1 04:15 label-fans-big.png
-rw-r--r--  1 runner  staff     5212 Jan  1 04:15 label-fans.png
-rw-r--r--  1 runner  staff    13307 Jan  1 04:15 label-interview.png
-rw-r--r--  1 runner  staff     3136 Jan  1 04:15 label-live.png
-rw-r--r--  1 runner  staff    25230 Jan  1 04:15 overlay.html
-rw-r--r--  1 runner  staff  1463589 Jan  1 04:15 Replay-short-in.mp4
-rw-r--r--  1 runner  staff  1212404 Jan  1 04:15 Replay-short-out.mp4
-rw-r--r--  1 runner  staff   857389 Jan  1 04:15 scoreboard.html
-rw-r--r--  1 runner  staff  2829651 Jan  1 04:15 screens.html
-rw-r--r--  1 runner  staff     7022 Jan  1 04:15 tag-fans.png
-rw-r--r--  1 runner  staff     8299 Jan  1 04:15 tag-interview.png
-rw-r--r--  1 runner  staff     4706 Jan  1 04:15 tag-live.png
-rw-r--r--  1 runner  staff    26174 Jan  1 04:15 two-bg.jpg

Problems the test saw:
none
```

## What Twitch got
```
twitch-1.flv: 13.1 MB
Duration: 00:01:57.59, start: 0.000000, bitrate: 890 kb/s
Stream #0:0: Video: h264 (Main), yuv420p(tv, bt709, progressive), 854x480 [SAR 1:1 DAR 427:240], 512 kb/s, 30 fps, 30 tbr, 1k tbn
Stream #0:1: Audio: aac (LC), 48000 Hz, stereo, fltp, 65 kb/s
pieces older than live (replays): 3
   1:42.9 to 1:44.2: REPLAY from 2.4 s before live, camera clock 2:07.1 to 2:08.4
   1:47.6 to 1:55.3: REPLAY from 2.4 s before live, camera clock 2:11.9 to 2:19.5
   1:56.0 to 1:57.1: REPLAY from 3.0 s before live, camera clock 2:19.6 to 2:20.7
BOOM tone (1000 Hz): 1:05.9 to 1:07.5 at -18 dB; 1:29.2 to 1:30.7 at -18 dB
iPad microphone (300 Hz, must never be there): 1:06.0 to 1:07.5 at -47 dB; 1:29.2 to 1:30.7 at -47 dB
sound of the fans' phone (1700 Hz, must never be there): 1:06.0 to 1:06.1 at -49 dB; 1:06.4 to 1:07.4 at -49 dB; 1:29.3 to 1:30.7 at -49 dB
GoPro sound (600 Hz, only while court sound is on): never
court sound around BOOM: nothing to compare
volumedetect 1:04.9 to 1:08.5: mean_volume: -20.9 dB, max_volume: -11.2 dB
volumedetect 1:28.2 to 1:31.7: mean_volume: -91.0 dB, max_volume: -91.0 dB
picture standing still for 0.3 s or more: 11 times, 14.7 s in all: 0:00.3 (0.4 s), 0:00.7 (1.2 s), 0:02.0 (2.0 s), 0:04.0 (2.4 s), 0:41.4 (5.5 s), 1:09.1 (0.5 s), 1:10.0 (0.4 s), 1:19.1 (0.3 s), 1:19.4 (0.4 s), 1:35.3 (0.8 s), 1:55.4 (0.7 s)
volumedetect whole stream: mean_volume: -33.7 dB, max_volume: -11.2 dB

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

**pictures/24b-choose-a-team.jpg**

![pictures/24b-choose-a-team.jpg](pictures/24b-choose-a-team.jpg)

**pictures/24c-add-match-filled-in.jpg**

![pictures/24c-add-match-filled-in.jpg](pictures/24c-add-match-filled-in.jpg)

**pictures/24d-matches-with-his-own.jpg**

![pictures/24d-matches-with-his-own.jpg](pictures/24d-matches-with-his-own.jpg)

**pictures/24e-next-with-his-own.jpg**

![pictures/24e-next-with-his-own.jpg](pictures/24e-next-with-his-own.jpg)

**pictures/24f-BOOM-his-own-1-just-tapped.jpg**

![pictures/24f-BOOM-his-own-1-just-tapped.jpg](pictures/24f-BOOM-his-own-1-just-tapped.jpg)

**pictures/mac-desktop-at-end.jpg**

![pictures/mac-desktop-at-end.jpg](pictures/mac-desktop-at-end.jpg)

**pictures/mac-desktop-at-start.jpg**

![pictures/mac-desktop-at-start.jpg](pictures/mac-desktop-at-start.jpg)
