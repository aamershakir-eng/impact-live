# Test results, arm64

```
Impact Live, test in the iPad simulator
machine:       arm64, macOS 26.7.3, run 88, commit f91b894
finished:      2027-01-01 04:03 UTC
job:           success
test reached:  16 of 16 steps were tried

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

Part looks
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
twitch-1.flv: 31.1 MB
Duration: 00:06:31.10, start: 0.000000, bitrate: 637 kb/s
Stream #0:0: Video: h264 (Main), yuv420p(tv, bt709, progressive), 854x480 [SAR 1:1 DAR 427:240], 512 kb/s, 30 fps, 30 tbr, 1k tbn, start 1.966000
Stream #0:1: Audio: aac (LC), 48000 Hz, stereo, fltp, 65 kb/s
pieces older than live (replays): 9
   1:58.6 to 2:04.0: REPLAY from 1.1 s before live, camera clock 2:17.6 to 2:23.0
   2:11.0 to 2:25.5: REPLAY from 1.2 s before live, camera clock 2:30.0 to 2:44.4
   2:31.5 to 2:36.5: REPLAY from 1.1 s before live, camera clock 2:50.5 to 2:55.5
   3:04.7 to 3:06.2: REPLAY from 1.0 s before live, camera clock 3:23.7 to 3:25.4
   4:04.3 to 4:10.5: REPLAY from 9.5 s before live, camera clock 4:14.9 to 4:21.1
   4:17.7 to 4:33.8: REPLAY from 9.6 s before live, camera clock 4:28.2 to 4:44.3
   4:38.5 to 4:42.5: REPLAY from 11.1 s before live, camera clock 4:47.6 to 4:51.6
   5:07.1 to 5:08.8: REPLAY from 14.5 s before live, camera clock 5:12.5 to 5:14.4
   5:43.1 to 5:58.6: REPLAY from 15.5 s before live, camera clock 5:47.7 to 6:03.2
BOOM tone (1000 Hz): 0:52.1 to 0:53.7 at -18 dB; 1:13.8 to 1:15.4 at -18 dB; 1:33.9 to 1:35.5 at -18 dB; 1:51.8 to 1:53.4 at -18 dB
iPad microphone (300 Hz, must never be there): 0:52.1 to 0:53.7 at -48 dB; 1:13.9 to 1:15.4 at -47 dB; 1:34.0 to 1:35.5 at -47 dB; 1:51.8 to 1:53.4 at -47 dB
sound of the fans' phone (1700 Hz, must never be there): 0:52.5 to 0:53.6 at -49 dB; 1:13.9 to 1:15.3 at -49 dB; 1:34.1 to 1:35.3 at -49 dB; 1:52.0 to 1:53.2 at -49 dB
GoPro sound (600 Hz, only while court sound is on): never
court sound around BOOM: nothing to compare
volumedetect 0:51.1 to 0:54.7: mean_volume: -21.8 dB, max_volume: -11.2 dB
volumedetect 1:12.8 to 1:16.4: mean_volume: -23.2 dB, max_volume: -12.8 dB
volumedetect 1:32.9 to 1:36.5: mean_volume: -91.0 dB, max_volume: -91.0 dB
volumedetect 1:50.8 to 1:54.4: mean_volume: -91.0 dB, max_volume: -91.0 dB
picture standing still for 0.3 s or more: 31 times, 17.4 s in all: 0:02.0 (2.0 s), 0:04.0 (2.0 s), 1:02.9 (0.4 s), 1:08.3 (0.3 s), 1:08.7 (0.3 s), 1:17.3 (0.3 s), 1:18.6 (0.5 s), 1:19.2 (0.9 s), 1:56.1 (0.3 s), 1:56.4 (0.3 s), 1:56.9 (1.4 s), 1:58.3 (0.3 s), 2:06.4 (0.3 s), 2:07.2 (0.5 s), 2:07.8 (0.3 s), 3:04.5 (0.3 s), 3:09.4 (0.7 s), 3:14.4 (0.3 s), 3:15.4 (0.3 s), 3:19.7 (0.3 s), 3:24.2 (0.3 s), 3:30.2 (0.3 s), 3:59.8 (0.4 s), 4:34.4 (0.3 s), 5:03.6 (0.4 s), 5:06.0 (0.3 s), 5:06.7 (0.4 s), 5:10.5 (0.3 s), 5:35.5 (0.4 s), 5:38.6 (1.8 s), 6:23.9 (0.4 s)
   Looks off, turn 1: 3 times, 1.1 s of 22 s
   Looks on, turn 2: 3 times, 1.7 s of 24 s
   Looks off, turn 3: 3 times, 2.0 s of 22 s
   Looks on, turn 4: 4 times, 1.4 s of 22 s
volumedetect whole stream: mean_volume: -35.8 dB, max_volume: -11.2 dB

```
- [twitch/stream-1.mp4](twitch/stream-1.mp4)
- [twitch/stream-1-what-was-on-air.txt](twitch/stream-1-what-was-on-air.txt)
- [steps.txt](steps.txt)

## Pictures

**twitch/stream-1-graph.png**

![twitch/stream-1-graph.png](twitch/stream-1-graph.png)

**twitch/look-10-ACE-pop-up-a.jpg**

![twitch/look-10-ACE-pop-up-a.jpg](twitch/look-10-ACE-pop-up-a.jpg)

**twitch/look-10-ACE-pop-up-b.jpg**

![twitch/look-10-ACE-pop-up-b.jpg](twitch/look-10-ACE-pop-up-b.jpg)

**twitch/look-10-ACE-replay-a.jpg**

![twitch/look-10-ACE-replay-a.jpg](twitch/look-10-ACE-replay-a.jpg)

**twitch/look-10-ACE-replay-b.jpg**

![twitch/look-10-ACE-replay-b.jpg](twitch/look-10-ACE-replay-b.jpg)

**twitch/look-18c-ACE-set-2-pop-up-a.jpg**

![twitch/look-18c-ACE-set-2-pop-up-a.jpg](twitch/look-18c-ACE-set-2-pop-up-a.jpg)

**twitch/look-18c-ACE-set-2-pop-up-b.jpg**

![twitch/look-18c-ACE-set-2-pop-up-b.jpg](twitch/look-18c-ACE-set-2-pop-up-b.jpg)

**twitch/look-18c-ACE-set-2-replay-a.jpg**

![twitch/look-18c-ACE-set-2-replay-a.jpg](twitch/look-18c-ACE-set-2-replay-a.jpg)

**twitch/look-18c-ACE-set-2-replay-b.jpg**

![twitch/look-18c-ACE-set-2-replay-b.jpg](twitch/look-18c-ACE-set-2-replay-b.jpg)

**twitch/look-court-a.jpg**

![twitch/look-court-a.jpg](twitch/look-court-a.jpg)

**twitch/look-court-b.jpg**

![twitch/look-court-b.jpg](twitch/look-court-b.jpg)

**twitch/look-deciding-set-a.jpg**

![twitch/look-deciding-set-a.jpg](twitch/look-deciding-set-a.jpg)

**twitch/look-deciding-set-b.jpg**

![twitch/look-deciding-set-b.jpg](twitch/look-deciding-set-b.jpg)

**twitch/look-intro-a.jpg**

![twitch/look-intro-a.jpg](twitch/look-intro-a.jpg)

**twitch/look-intro-b.jpg**

![twitch/look-intro-b.jpg](twitch/look-intro-b.jpg)

**twitch/look-match-end-a.jpg**

![twitch/look-match-end-a.jpg](twitch/look-match-end-a.jpg)

**twitch/look-match-end-b.jpg**

![twitch/look-match-end-b.jpg](twitch/look-match-end-b.jpg)

**twitch/look-message-a.jpg**

![twitch/look-message-a.jpg](twitch/look-message-a.jpg)

**twitch/look-message-b.jpg**

![twitch/look-message-b.jpg](twitch/look-message-b.jpg)

**twitch/look-set-2-names-a.jpg**

![twitch/look-set-2-names-a.jpg](twitch/look-set-2-names-a.jpg)

**twitch/look-set-2-names-b.jpg**

![twitch/look-set-2-names-b.jpg](twitch/look-set-2-names-b.jpg)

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

**twitch/look-time-out-a.jpg**

![twitch/look-time-out-a.jpg](twitch/look-time-out-a.jpg)

**twitch/look-time-out-b.jpg**

![twitch/look-time-out-b.jpg](twitch/look-time-out-b.jpg)

**twitch/stream-1-sheet-1.jpg**

![twitch/stream-1-sheet-1.jpg](twitch/stream-1-sheet-1.jpg)

**twitch/stream-1-sheet-10.jpg**

![twitch/stream-1-sheet-10.jpg](twitch/stream-1-sheet-10.jpg)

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

**pictures/03b-switches.jpg**

![pictures/03b-switches.jpg](pictures/03b-switches.jpg)

**pictures/04-live-soon.jpg**

![pictures/04-live-soon.jpg](pictures/04-live-soon.jpg)

**pictures/05-live-court.jpg**

![pictures/05-live-court.jpg](pictures/05-live-court.jpg)

**pictures/05a-intro.jpg**

![pictures/05a-intro.jpg](pictures/05a-intro.jpg)

**pictures/06-zoom-back.jpg**

![pictures/06-zoom-back.jpg](pictures/06-zoom-back.jpg)

**pictures/06-zoom.jpg**

![pictures/06-zoom.jpg](pictures/06-zoom.jpg)

**pictures/06b-sounds-while-live.jpg**

![pictures/06b-sounds-while-live.jpg](pictures/06b-sounds-while-live.jpg)

**pictures/10-ACE-1-just-tapped.jpg**

![pictures/10-ACE-1-just-tapped.jpg](pictures/10-ACE-1-just-tapped.jpg)

**pictures/10-ACE-2-pop-up.jpg**

![pictures/10-ACE-2-pop-up.jpg](pictures/10-ACE-2-pop-up.jpg)

**pictures/14c-message-box.jpg**

![pictures/14c-message-box.jpg](pictures/14c-message-box.jpg)

**pictures/18a-set-winner.jpg**

![pictures/18a-set-winner.jpg](pictures/18a-set-winner.jpg)

**pictures/18b-replays-by-themselves.jpg**

![pictures/18b-replays-by-themselves.jpg](pictures/18b-replays-by-themselves.jpg)

**pictures/18c-ACE-set-2-2-pop-up.jpg**

![pictures/18c-ACE-set-2-2-pop-up.jpg](pictures/18c-ACE-set-2-2-pop-up.jpg)

**pictures/18c-set-2-names.jpg**

![pictures/18c-set-2-names.jpg](pictures/18c-set-2-names.jpg)

**pictures/18d-deciding-set.jpg**

![pictures/18d-deciding-set.jpg](pictures/18d-deciding-set.jpg)

**pictures/18e-match-end.jpg**

![pictures/18e-match-end.jpg](pictures/18e-match-end.jpg)

**pictures/18f-best-plays.jpg**

![pictures/18f-best-plays.jpg](pictures/18f-best-plays.jpg)

**pictures/20-ended.jpg**

![pictures/20-ended.jpg](pictures/20-ended.jpg)

**pictures/mac-desktop-at-end.jpg**

![pictures/mac-desktop-at-end.jpg](pictures/mac-desktop-at-end.jpg)

**pictures/mac-desktop-at-start.jpg**

![pictures/mac-desktop-at-start.jpg](pictures/mac-desktop-at-start.jpg)
