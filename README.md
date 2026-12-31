# Test results, x86_64

```
Impact Live, test in the iPad simulator
machine:       x86_64, macOS 26.7.3, run 76, commit d026ee0
finished:      2026-12-31 20:48 UTC
job:           success
test reached:  all 16 steps were tried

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
-rw-r--r--  1 runner  staff   185220 Dec 31 20:34 control.html
-rw-r--r--  1 runner  staff    89843 Dec 31 20:34 friend.html
-rw-r--r--  1 runner  staff    13307 Dec 31 20:34 label-interview.png
-rw-r--r--  1 runner  staff     3136 Dec 31 20:34 label-live.png
-rw-r--r--  1 runner  staff     8610 Dec 31 20:34 overlay.html
-rw-r--r--  1 runner  staff  1463589 Dec 31 20:34 Replay-short-in.mp4
-rw-r--r--  1 runner  staff  1212404 Dec 31 20:34 Replay-short-out.mp4
-rw-r--r--  1 runner  staff   845754 Dec 31 20:34 scoreboard.html
-rw-r--r--  1 runner  staff  2466761 Dec 31 20:34 screens.html

Problems the test saw:
none
```

## What Twitch got
```
twitch-1.flv: 38.3 MB
Duration: 00:06:09.47, start: 0.000000, bitrate: 829 kb/s
Stream #0:0: Video: h264 (Main), yuv420p(tv, bt709, progressive), 854x480 [SAR 1:1 DAR 427:240], 512 kb/s, 30 fps, 30 tbr, 1k tbn
Stream #0:1: Audio: aac (LC), 48000 Hz, stereo, fltp, 65 kb/s
pieces older than live (replays): 1
   5:42.1 to 5:43.2: REPLAY from 17.7 s before live, camera clock 5:47.6 to 5:49.0
BOOM tone (1000 Hz): 0:53.2 to 0:54.7 at -18 dB; 1:15.3 to 1:16.9 at -18 dB; 1:35.6 to 1:37.2 at -18 dB; 1:57.8 to 1:59.3 at -18 dB
iPad microphone (300 Hz, must never be there): 0:53.2 to 0:54.7 at -47 dB; 1:15.3 to 1:16.8 at -47 dB; 1:35.6 to 1:37.2 at -47 dB; 1:57.8 to 1:59.3 at -48 dB
GoPro sound (600 Hz, only while court sound is on): never
court sound around BOOM: nothing to compare
volumedetect 0:52.2 to 0:55.7: mean_volume: -91.0 dB, max_volume: -91.0 dB
volumedetect 1:14.3 to 1:17.9: mean_volume: -91.0 dB, max_volume: -91.0 dB
volumedetect 1:34.6 to 1:38.2: mean_volume: -91.0 dB, max_volume: -91.0 dB
volumedetect 1:56.8 to 2:00.3: mean_volume: -91.0 dB, max_volume: -91.0 dB
picture standing still for 0.3 s or more: 39 times, 31.3 s in all: 0:00.2 (0.9 s), 0:01.1 (0.9 s), 0:02.0 (4.5 s), 0:48.0 (0.3 s), 0:48.3 (0.4 s), 0:48.7 (0.4 s), 0:49.1 (0.3 s), 0:49.4 (0.3 s), 2:22.0 (0.3 s), 2:22.6 (0.3 s), 4:09.9 (0.4 s), 4:10.3 (0.4 s), 4:10.7 (0.4 s), 4:11.1 (0.3 s), 4:11.4 (0.3 s), 4:11.7 (0.3 s), 5:16.7 (1.0 s), 5:18.2 (0.4 s), 5:18.8 (0.6 s), 5:19.4 (0.3 s), 5:19.7 (0.3 s), 5:20.0 (0.3 s), 5:20.4 (1.0 s), 5:21.5 (0.3 s), 5:21.8 (2.2 s), 5:24.2 (1.8 s), 5:26.0 (2.6 s), 5:28.8 (5.8 s), 5:36.0 (0.4 s), 5:36.5 (0.3 s), 5:37.8 (0.3 s), 5:38.1 (0.3 s), 5:40.2 (0.4 s), 5:48.5 (0.3 s), 5:48.9 (0.4 s), 5:50.3 (0.4 s), 6:02.0 (0.4 s), 6:02.9 (0.4 s), 6:04.8 (0.5 s)
   Looks off, turn 1: 0 times, 0.0 s of 23 s
   Looks on, turn 2: 0 times, 0.0 s of 23 s
   Looks off, turn 3: 0 times, 0.0 s of 22 s
   Looks on, turn 4: 2 times, 0.6 s of 22 s
volumedetect whole stream: mean_volume: -35.5 dB, max_volume: -11.2 dB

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

**pictures/10-ACE-3-replay.jpg**

![pictures/10-ACE-3-replay.jpg](pictures/10-ACE-3-replay.jpg)

**pictures/14c-message-box.jpg**

![pictures/14c-message-box.jpg](pictures/14c-message-box.jpg)

**pictures/14e-sun-mode.jpg**

![pictures/14e-sun-mode.jpg](pictures/14e-sun-mode.jpg)

**pictures/18a-set-winner.jpg**

![pictures/18a-set-winner.jpg](pictures/18a-set-winner.jpg)

**pictures/18b-replays-by-themselves.jpg**

![pictures/18b-replays-by-themselves.jpg](pictures/18b-replays-by-themselves.jpg)

**pictures/18c-set-2-names.jpg**

![pictures/18c-set-2-names.jpg](pictures/18c-set-2-names.jpg)

**pictures/18e-match-end.jpg**

![pictures/18e-match-end.jpg](pictures/18e-match-end.jpg)

**pictures/20-ended.jpg**

![pictures/20-ended.jpg](pictures/20-ended.jpg)

**pictures/mac-desktop-at-end.jpg**

![pictures/mac-desktop-at-end.jpg](pictures/mac-desktop-at-end.jpg)

**pictures/mac-desktop-at-start.jpg**

![pictures/mac-desktop-at-start.jpg](pictures/mac-desktop-at-start.jpg)
