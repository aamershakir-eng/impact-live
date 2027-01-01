# Test results, arm64

```
Impact Live, test in the iPad simulator
machine:       arm64, macOS 26.7.3, run 88, commit f91b894
finished:      2027-01-01 04:11 UTC
job:           success
test reached:  8 of 8 steps were tried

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
-rw-r--r--  1 runner  staff   212878 Jan  1 04:03 control.html
-rw-r--r--  1 runner  staff    14377 Jan  1 04:03 fan-frame.png
-rw-r--r--  1 runner  staff    15653 Jan  1 04:03 fan-sign.png
-rw-r--r--  1 runner  staff   104081 Jan  1 04:03 friend.html
-rw-r--r--  1 runner  staff    12179 Jan  1 04:03 label-fans-big.png
-rw-r--r--  1 runner  staff     5212 Jan  1 04:03 label-fans.png
-rw-r--r--  1 runner  staff    13307 Jan  1 04:03 label-interview.png
-rw-r--r--  1 runner  staff     3136 Jan  1 04:03 label-live.png
-rw-r--r--  1 runner  staff    25230 Jan  1 04:03 overlay.html
-rw-r--r--  1 runner  staff  1463589 Jan  1 04:03 Replay-short-in.mp4
-rw-r--r--  1 runner  staff  1212404 Jan  1 04:03 Replay-short-out.mp4
-rw-r--r--  1 runner  staff   857389 Jan  1 04:03 scoreboard.html
-rw-r--r--  1 runner  staff  2829651 Jan  1 04:03 screens.html
-rw-r--r--  1 runner  staff     7022 Jan  1 04:03 tag-fans.png
-rw-r--r--  1 runner  staff     8299 Jan  1 04:03 tag-interview.png
-rw-r--r--  1 runner  staff     4706 Jan  1 04:03 tag-live.png
-rw-r--r--  1 runner  staff    26174 Jan  1 04:03 two-bg.jpg

Problems the test saw:
none
```

## What Twitch got
```
youtube-1.flv: 0.8 MB
Duration: 00:00:10.33, start: 0.000000, bitrate: 588 kb/s
Stream #0:0: Video: h264 (Main), yuv420p(tv, bt709, progressive), 854x480 [SAR 1:1 DAR 427:240], 512 kb/s, 30 fps, 30 tbr, 1k tbn, start 1.966000
Stream #0:1: Audio: aac (LC), 48000 Hz, stereo, fltp, 65 kb/s
pieces older than live (replays): 0
BOOM tone (1000 Hz): never
iPad microphone (300 Hz, must never be there): never
sound of the fans' phone (1700 Hz, must never be there): never
GoPro sound (600 Hz, only while court sound is on): never
court sound around BOOM: nothing to compare
picture standing still for 0.3 s or more: 1 times, 2.0 s in all: 0:02.0 (2.0 s)
volumedetect whole stream: mean_volume: -91.0 dB, max_volume: -91.0 dB

twitch-1.flv: 0.8 MB
Duration: 00:00:10.05, start: 0.000000, bitrate: 624 kb/s
Stream #0:0: Video: h264 (Main), yuv420p(tv, bt709, progressive), 854x480 [SAR 1:1 DAR 427:240], 512 kb/s, 30 fps, 30 tbr, 1k tbn
Stream #0:1: Audio: aac (LC), 48000 Hz, stereo, fltp, 65 kb/s
pieces older than live (replays): 0
BOOM tone (1000 Hz): never
iPad microphone (300 Hz, must never be there): never
sound of the fans' phone (1700 Hz, must never be there): never
GoPro sound (600 Hz, only while court sound is on): never
court sound around BOOM: nothing to compare
picture standing still for 0.3 s or more: 3 times, 3.6 s in all: 0:00.5 (0.8 s), 0:01.3 (0.8 s), 0:02.1 (2.0 s)
volumedetect whole stream: mean_volume: -91.0 dB, max_volume: -91.0 dB

youtube-2.flv: 1.2 MB
Duration: 00:00:15.23, start: 0.000000, bitrate: 630 kb/s
Stream #0:0: Video: h264 (Main), yuv420p(tv, bt709, progressive), 854x480 [SAR 1:1 DAR 427:240], 512 kb/s, 30 fps, 30 tbr, 1k tbn, start 0.033000
Stream #0:1: Audio: aac (LC), 48000 Hz, stereo, fltp, 65 kb/s
pieces older than live (replays): 0
BOOM tone (1000 Hz): never
iPad microphone (300 Hz, must never be there): never
sound of the fans' phone (1700 Hz, must never be there): never
GoPro sound (600 Hz, only while court sound is on): never
court sound around BOOM: nothing to compare
picture standing still for 0.3 s or more: 0 times, 0.0 s in all: 
volumedetect whole stream: mean_volume: -91.0 dB, max_volume: -91.0 dB

twitch-2.flv: 3.3 MB
Duration: 00:00:35.14, start: 0.000000, bitrate: 747 kb/s
Stream #0:0: Video: h264 (Main), yuv420p(tv, bt709, progressive), 854x480 [SAR 1:1 DAR 427:240], 512 kb/s, 30 fps, 30 tbr, 1k tbn, start 0.033000
Stream #0:1: Audio: aac (LC), 48000 Hz, stereo, fltp, 65 kb/s
pieces older than live (replays): 0
BOOM tone (1000 Hz): never
iPad microphone (300 Hz, must never be there): never
sound of the fans' phone (1700 Hz, must never be there): never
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

**pictures/31-youtube-setup.jpg**

![pictures/31-youtube-setup.jpg](pictures/31-youtube-setup.jpg)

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
