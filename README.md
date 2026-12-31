# Test results, x86_64

```
Impact Live, test in the iPad simulator
machine:       x86_64, macOS 26.7.3, run 73, commit d026ee0
finished:      2026-12-31 20:08 UTC
job:           success
test reached:  all 8 steps were tried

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

Part both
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
-rw-r--r--  1 runner  staff   185220 Dec 31 19:58 control.html
-rw-r--r--  1 runner  staff    89843 Dec 31 19:58 friend.html
-rw-r--r--  1 runner  staff    13307 Dec 31 19:58 label-interview.png
-rw-r--r--  1 runner  staff     3136 Dec 31 19:58 label-live.png
-rw-r--r--  1 runner  staff     8610 Dec 31 19:58 overlay.html
-rw-r--r--  1 runner  staff  1463589 Dec 31 19:58 Replay-short-in.mp4
-rw-r--r--  1 runner  staff  1212404 Dec 31 19:58 Replay-short-out.mp4
-rw-r--r--  1 runner  staff   845754 Dec 31 19:58 scoreboard.html
-rw-r--r--  1 runner  staff  2466761 Dec 31 19:58 screens.html

Problems the test saw:
none
```

## What Twitch got
```
youtube-1.flv: 0.6 MB
Duration: 00:00:09.96, start: 0.000000, bitrate: 450 kb/s
Stream #0:0: Video: h264 (Main), yuv420p(tv, bt709, progressive), 854x480 [SAR 1:1 DAR 427:240], 512 kb/s, 30 fps, 30 tbr, 1k tbn, start 1.933000
Stream #0:1: Audio: aac (LC), 48000 Hz, stereo, fltp, 65 kb/s
pieces older than live (replays): 0
BOOM tone (1000 Hz): never
iPad microphone (300 Hz, must never be there): never
GoPro sound (600 Hz, only while court sound is on): never
court sound around BOOM: nothing to compare
picture standing still for 0.3 s or more: 1 times, 2.0 s in all: 0:01.9 (2.0 s)
volumedetect whole stream: mean_volume: -91.0 dB, max_volume: -91.0 dB

twitch-1.flv: 0.8 MB
Duration: 00:00:09.83, start: 0.000000, bitrate: 622 kb/s
Stream #0:0: Video: h264 (Main), yuv420p(tv, bt709, progressive), 854x480 [SAR 1:1 DAR 427:240], 512 kb/s, 30 fps, 30 tbr, 1k tbn
Stream #0:1: Audio: aac (LC), 48000 Hz, stereo, fltp, 65 kb/s
pieces older than live (replays): 0
BOOM tone (1000 Hz): never
iPad microphone (300 Hz, must never be there): never
GoPro sound (600 Hz, only while court sound is on): never
court sound around BOOM: nothing to compare
picture standing still for 0.3 s or more: 4 times, 4.0 s in all: 0:00.3 (0.4 s), 0:00.7 (0.9 s), 0:01.6 (0.7 s), 0:02.3 (2.0 s)
volumedetect whole stream: mean_volume: -91.0 dB, max_volume: -91.0 dB

youtube-2.flv: 1.4 MB
Duration: 00:00:15.53, start: 0.000000, bitrate: 726 kb/s
Stream #0:0: Video: h264 (Main), yuv420p(tv, bt709, progressive), 854x480 [SAR 1:1 DAR 427:240], 512 kb/s, 30 fps, 30 tbr, 1k tbn
Stream #0:1: Audio: aac (LC), 48000 Hz, stereo, fltp, 65 kb/s
pieces older than live (replays): 0
BOOM tone (1000 Hz): never
iPad microphone (300 Hz, must never be there): never
GoPro sound (600 Hz, only while court sound is on): never
court sound around BOOM: nothing to compare
picture standing still for 0.3 s or more: 0 times, 0.0 s in all: 
volumedetect whole stream: mean_volume: -91.0 dB, max_volume: -91.0 dB

twitch-2.flv: 3.6 MB
Duration: 00:00:35.24, start: 0.000000, bitrate: 810 kb/s
Stream #0:0: Video: h264 (Main), yuv420p(tv, bt709, progressive), 854x480 [SAR 1:1 DAR 427:240], 512 kb/s, 30 fps, 30 tbr, 1k tbn
Stream #0:1: Audio: aac (LC), 48000 Hz, stereo, fltp, 65 kb/s
pieces older than live (replays): 0
BOOM tone (1000 Hz): never
iPad microphone (300 Hz, must never be there): never
GoPro sound (600 Hz, only while court sound is on): never
court sound around BOOM: nothing to compare
picture standing still for 0.3 s or more: 0 times, 0.0 s in all: 
volumedetect whole stream: mean_volume: -91.0 dB, max_volume: -91.0 dB

```
- [twitch/stream-1.mp4](twitch/stream-1.mp4)
- [twitch/stream-2.mp4](twitch/stream-2.mp4)
- [twitch/stream-3.mp4](twitch/stream-3.mp4)
- [twitch/stream-4.mp4](twitch/stream-4.mp4)
- [twitch/stream-1-what-was-on-air.txt](twitch/stream-1-what-was-on-air.txt)
- [twitch/stream-2-what-was-on-air.txt](twitch/stream-2-what-was-on-air.txt)
- [twitch/stream-3-what-was-on-air.txt](twitch/stream-3-what-was-on-air.txt)
- [twitch/stream-4-what-was-on-air.txt](twitch/stream-4-what-was-on-air.txt)
- [steps.txt](steps.txt)

## Pictures

**twitch/stream-1-graph.png**

![twitch/stream-1-graph.png](twitch/stream-1-graph.png)

**twitch/stream-2-graph.png**

![twitch/stream-2-graph.png](twitch/stream-2-graph.png)

**twitch/stream-3-graph.png**

![twitch/stream-3-graph.png](twitch/stream-3-graph.png)

**twitch/stream-4-graph.png**

![twitch/stream-4-graph.png](twitch/stream-4-graph.png)

**twitch/stream-1-sheet-1.jpg**

![twitch/stream-1-sheet-1.jpg](twitch/stream-1-sheet-1.jpg)

**twitch/stream-2-sheet-1.jpg**

![twitch/stream-2-sheet-1.jpg](twitch/stream-2-sheet-1.jpg)

**twitch/stream-3-sheet-1.jpg**

![twitch/stream-3-sheet-1.jpg](twitch/stream-3-sheet-1.jpg)

**twitch/stream-4-sheet-1.jpg**

![twitch/stream-4-sheet-1.jpg](twitch/stream-4-sheet-1.jpg)

**pictures/01-home-no-camera.jpg**

![pictures/01-home-no-camera.jpg](pictures/01-home-no-camera.jpg)

**pictures/02-home-camera-on.jpg**

![pictures/02-home-camera-on.jpg](pictures/02-home-camera-on.jpg)

**pictures/33-youtube-live.jpg**

![pictures/33-youtube-live.jpg](pictures/33-youtube-live.jpg)

**pictures/35-both-live.jpg**

![pictures/35-both-live.jpg](pictures/35-both-live.jpg)

**pictures/36-youtube-dropped.jpg**

![pictures/36-youtube-dropped.jpg](pictures/36-youtube-dropped.jpg)

**pictures/37-twitch-dropped.jpg**

![pictures/37-twitch-dropped.jpg](pictures/37-twitch-dropped.jpg)

**pictures/38-BOOM-both-1-just-tapped.jpg**

![pictures/38-BOOM-both-1-just-tapped.jpg](pictures/38-BOOM-both-1-just-tapped.jpg)

**pictures/39-youtube-lost.jpg**

![pictures/39-youtube-lost.jpg](pictures/39-youtube-lost.jpg)

**pictures/mac-desktop-at-end.jpg**

![pictures/mac-desktop-at-end.jpg](pictures/mac-desktop-at-end.jpg)

**pictures/mac-desktop-at-start.jpg**

![pictures/mac-desktop-at-start.jpg](pictures/mac-desktop-at-start.jpg)
