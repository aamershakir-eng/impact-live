# Test results, x86_64

```
Impact Live, test in the iPad simulator
machine:       x86_64, macOS 26.7.3, run 77, commit 831c870
finished:      2026-12-31 20:58 UTC
job:           success
test reached:  all 11 steps were tried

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
-rw-r--r--  1 runner  staff   185220 Dec 31 20:49 control.html
-rw-r--r--  1 runner  staff    89843 Dec 31 20:49 friend.html
-rw-r--r--  1 runner  staff    13307 Dec 31 20:49 label-interview.png
-rw-r--r--  1 runner  staff     3136 Dec 31 20:49 label-live.png
-rw-r--r--  1 runner  staff     8610 Dec 31 20:49 overlay.html
-rw-r--r--  1 runner  staff  1463589 Dec 31 20:49 Replay-short-in.mp4
-rw-r--r--  1 runner  staff  1212404 Dec 31 20:49 Replay-short-out.mp4
-rw-r--r--  1 runner  staff   845754 Dec 31 20:49 scoreboard.html
-rw-r--r--  1 runner  staff  2466761 Dec 31 20:49 screens.html

Problems the test saw:
none
```

## What Twitch got
```
twitch-1.flv: 18.0 MB
Duration: 00:02:56.32, start: 0.000000, bitrate: 817 kb/s
Stream #0:0: Video: h264 (Main), yuv420p(tv, bt709, progressive), 854x480 [SAR 1:1 DAR 427:240], 512 kb/s, 30 fps, 30 tbr, 1k tbn, start 1.966000
Stream #0:1: Audio: aac (LC), 48000 Hz, stereo, fltp, 65 kb/s
pieces older than live (replays): 0
BOOM tone (1000 Hz): 0:59.7 to 1:01.2 at -18 dB; 1:22.8 to 1:24.3 at -18 dB
iPad microphone (300 Hz, must never be there): 0:59.7 to 1:01.2 at -47 dB; 1:22.8 to 1:24.3 at -47 dB
GoPro sound (600 Hz, only while court sound is on): never
court sound around BOOM: nothing to compare
volumedetect 0:58.7 to 1:02.2: mean_volume: -21.7 dB, max_volume: -11.2 dB
volumedetect 1:21.8 to 1:25.3: mean_volume: -25.1 dB, max_volume: -12.8 dB
picture standing still for 0.3 s or more: 21 times, 15.9 s in all: 0:02.0 (4.0 s), 1:59.1 (0.5 s), 1:59.7 (0.5 s), 2:00.2 (0.5 s), 2:00.6 (0.4 s), 2:01.1 (0.4 s), 2:01.5 (0.4 s), 2:01.8 (0.3 s), 2:02.2 (0.3 s), 2:13.0 (0.3 s), 2:13.9 (0.3 s), 2:14.2 (0.5 s), 2:14.7 (0.4 s), 2:15.2 (2.9 s), 2:18.1 (0.4 s), 2:18.5 (1.7 s), 2:22.7 (0.3 s), 2:24.1 (0.3 s), 2:42.8 (0.5 s), 2:43.6 (0.6 s), 2:44.4 (0.3 s)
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

**pictures/13b-BOOM-21-1-just-tapped.jpg**

![pictures/13b-BOOM-21-1-just-tapped.jpg](pictures/13b-BOOM-21-1-just-tapped.jpg)

**pictures/13b-BOOM-21-3-replay.jpg**

![pictures/13b-BOOM-21-3-replay.jpg](pictures/13b-BOOM-21-3-replay.jpg)

**pictures/13c-BOOM-21-again-1-just-tapped.jpg**

![pictures/13c-BOOM-21-again-1-just-tapped.jpg](pictures/13c-BOOM-21-again-1-just-tapped.jpg)

**pictures/13c-BOOM-21-again-3-replay.jpg**

![pictures/13c-BOOM-21-again-3-replay.jpg](pictures/13c-BOOM-21-again-3-replay.jpg)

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
