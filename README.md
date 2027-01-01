# Test results, x86_64

```
Impact Live, test in the iPad simulator
machine:       x86_64, macOS 26.7.3, run 80, commit 81911e9
finished:      2027-01-01 01:48 UTC
job:           failure
test reached:  16 of 17 steps were tried; SKIPPED, no time left: 19 End the stream by holding the button

Steps of the job (success, failure, skipped):
  success    ready
  success    app
  success    inside
  success    tools
  failure    play
  success    look

Exit codes:
look 0

Part sound
Files in ImpactWeb.bundle inside the built app:
    207272  control.html
     18921  overlay.html
    845754  scoreboard.html
   2466761  screens.html
    104081  friend.html
   1463589  Replay-short-in.mp4
   1212404  Replay-short-out.mp4

x86_64

Tested with these web pages:
total 12552
-rw-r--r--  1 runner  staff   207272 Jan  1 01:05 control.html
-rw-r--r--  1 runner  staff    14377 Jan  1 01:05 fan-frame.png
-rw-r--r--  1 runner  staff    15653 Jan  1 01:05 fan-sign.png
-rw-r--r--  1 runner  staff   104081 Jan  1 01:05 friend.html
-rw-r--r--  1 runner  staff    12179 Jan  1 01:05 label-fans-big.png
-rw-r--r--  1 runner  staff     5212 Jan  1 01:05 label-fans.png
-rw-r--r--  1 runner  staff    13307 Jan  1 01:05 label-interview.png
-rw-r--r--  1 runner  staff     3136 Jan  1 01:05 label-live.png
-rw-r--r--  1 runner  staff    18921 Jan  1 01:05 overlay.html
-rw-r--r--  1 runner  staff  1463589 Jan  1 01:05 Replay-short-in.mp4
-rw-r--r--  1 runner  staff  1212404 Jan  1 01:05 Replay-short-out.mp4
-rw-r--r--  1 runner  staff   845754 Jan  1 01:05 scoreboard.html
-rw-r--r--  1 runner  staff  2466761 Jan  1 01:05 screens.html
-rw-r--r--  1 runner  staff     7022 Jan  1 01:05 tag-fans.png
-rw-r--r--  1 runner  staff     8299 Jan  1 01:05 tag-interview.png

Problems the test saw:
the sound is phone: viewers do not hear the GoPro: not so in 30 s, the tone of 600 Hz is at [-51, -51, -51, -51, -51] dB
with the sound on off viewers hear BOOM: not so in 36 s, the tone of 1000 Hz is at [-100, -100, -100] dB
After BOOM the sound is still phone: viewers do not hear the GoPro: not so in 30 s, the tone of 600 Hz is at [-51, -51, -51, -51, -51] dB
After BOOM the sound is still phone: viewers do not hear the iPad's microphone: only after 26.4 s, not in 3 s (load of this Mac 64)
with the sound on gopro viewers hear BOOM: not so in 36 s, the tone of 1000 Hz is at [-53, -100, -60] dB
the sound is ipad: viewers hear the iPad's microphone: only after 5.1 s, not in 1.5 s (load of this Mac 40)
the sound is phone: viewers hear the phone: only after 9.6 s, not in 1.5 s (load of this Mac 35)
the sound is phone: viewers do not hear the GoPro: not so in 30 s, the tone of 600 Hz is at [-51, -52, -51, -51, -51] dB
the sound is phone: viewers do not hear the iPad's microphone: only after 9.2 s, not in 1.5 s (load of this Mac 33)
the sound is phone: viewers hear the phone: only after 8.7 s, not in 1.5 s (load of this Mac 28)
the phone is back within 20 s and heard again, and nobody tapped: not so in 32 s, the tone of 1700 Hz is at [-100, -100, -100] dB
the sound is still on the phone: {"soundBefore": "off", "muted": true, "wait": false, "shown": "court", "cameraActive": true, "sound": "off", "auto": false, "boomFans": false, "breakFans": false, "attached": false, "box": true, "phone": true, "phonePictures": 20490, "phoneConnected": true, "replayThree": false, "board": false, "phoneMic": true, "seen": "court", "pictures": 1432, "v": "court", "ok": true, "three": false, "side": f
that took about 20 s (1 s): 0.7738697528839111
there is a square (QR code) for the phone: ""
the phone's own page has no address, so taking the sound from there can't be tried
```

## What Twitch got
```
twitch-1.flv: 71.1 MB
Duration: 00:13:40.79, start: 0.000000, bitrate: 692 kb/s
Stream #0:0: Video: h264 (Main), yuv420p(tv, bt709, progressive), 854x480 [SAR 1:1 DAR 427:240], 512 kb/s, 30 fps, 30 tbr, 1k tbn
Stream #0:1: Audio: aac (LC), 48000 Hz, stereo, fltp, 65 kb/s
pieces older than live (replays): 22
   1:11.6 to 1:14.4: REPLAY from 3.1 s before live, camera clock 1:33.4 to 1:36.2
   1:18.1 to 1:19.2: REPLAY from 2.8 s before live, camera clock 1:40.0 to 1:41.3
   1:24.8 to 1:25.9: REPLAY from 2.5 s before live, camera clock 1:47.1 to 1:48.3
   1:26.8 to 1:28.9: REPLAY from 2.3 s before live, camera clock 1:49.2 to 1:51.5
   1:29.3 to 1:31.1: REPLAY from 2.2 s before live, camera clock 1:51.9 to 1:53.8
   1:36.9 to 1:38.2: REPLAY from 1.8 s before live, camera clock 1:59.8 to 2:01.3
   1:58.8 to 2:03.8: REPLAY from 3.8 s before live, camera clock 2:19.9 to 2:24.9
   2:04.3 to 2:17.2: REPLAY from 3.8 s before live, camera clock 2:25.3 to 2:38.4
   2:17.7 to 2:20.0: REPLAY from 3.8 s before live, camera clock 2:38.8 to 2:41.2
   2:20.1 to 2:24.7: REPLAY from 3.8 s before live, camera clock 2:41.2 to 2:45.9
   2:24.8 to 2:26.7: REPLAY from 3.8 s before live, camera clock 2:45.9 to 2:47.9
   2:26.8 to 2:28.7: REPLAY from 3.8 s before live, camera clock 2:47.9 to 2:49.9
   2:34.8 to 2:36.2: REPLAY from 3.8 s before live, camera clock 2:55.9 to 2:57.3
   2:36.9 to 2:40.7: REPLAY from 2.5 s before live, camera clock 2:59.3 to 3:03.2
   2:43.3 to 2:46.6: REPLAY from 2.4 s before live, camera clock 3:05.7 to 3:09.1
   2:52.2 to 2:56.2: REPLAY from 2.4 s before live, camera clock 3:14.6 to 3:18.7
   3:02.2 to 3:05.3: REPLAY from 1.5 s before live, camera clock 3:25.6 to 3:28.8
   3:05.8 to 3:09.7: REPLAY from 1.5 s before live, camera clock 3:29.2 to 3:33.2
   3:09.8 to 3:12.7: REPLAY from 1.4 s before live, camera clock 3:33.2 to 3:36.2
   3:12.8 to 3:19.3: REPLAY from 1.5 s before live, camera clock 3:36.2 to 3:42.7
   8:49.3 to 9:12.5: REPLAY from 1.0 s before live, camera clock 1:13.1 to 1:36.4
   9:13.7 to 9:35.2: REPLAY from 0.8 s before live, camera clock 1:37.5 to 1:59.3
BOOM tone (1000 Hz): 3:32.5 to 3:34.1 at -18 dB; 4:17.6 to 4:19.2 at -18 dB; 5:23.6 to 5:25.2 at -18 dB
iPad microphone (300 Hz, only while it is chosen): 0:55.9 to 0:56.0 at -52 dB; 0:58.9 to 0:59.1 at -45 dB; 0:59.9 to 1:00.1 at -50 dB; 1:00.9 to 1:01.0 at -51 dB; 1:01.4 to 1:01.5 at -54 dB; 1:02.0 to 1:02.1 at -55 dB; 1:03.0 to 1:03.1 at -54 dB; 1:03.6 to 1:03.7 at -55 dB; 1:04.6 to 1:04.7 at -54 dB; 1:05.2 to 1:05.3 at -55 dB; 1:06.2 to 1:06.3 at -54 dB; 1:06.8 to 1:06.9 at -55 dB; 1:07.8 to 1:07.9 at -54 dB; 1:08.4 to 1:08.8 at -53 dB; 1:11.5 to 1:11.7 at -52 dB; 1:13.9 to 1:14.0 at -55 dB; 1:14.6 to 1:15.1 at -52 dB; 1:15.6 to 1:16.0 at -53 dB; 1:16.3 to 1:16.4 at -55 dB; 1:17.2 to 1:17.3 at -54 dB; 1:18.9 to 1:19.0 at -54 dB; 1:19.8 to 1:19.9 at -54 dB; 1:20.8 to 1:27.8 at -34 dB; 1:29.6 to 1:29.7 at -52 dB; 1:30.5 to 1:30.7 at -49 dB; 1:31.4 to 1:31.5 at -50 dB; 1:33.3 to 1:33.5 at -48 dB; 1:34.2 to 1:54.4 at -34 dB; 1:57.4 to 1:57.5 at -55 dB; 1:59.0 to 1:59.1 at -55 dB; 2:00.6 to 2:00.7 at -55 dB; 2:02.2 to 2:02.3 at -55 dB; 2:03.8 to 2:03.9 at -55 dB; 2:05.4 to 2:05.5 at -55 dB; 2:07.0 to 2:07.1 at -55 dB; 2:08.6 to 2:09.6 at -54 dB; 2:10.2 to 2:10.9 at -54 dB; 2:11.8 to 2:12.8 at -54 dB; 2:13.4 to 2:13.5 at -54 dB; 2:14.3 to 2:14.4 at -55 dB; 2:15.0 to 2:15.1 at -54 dB; 2:15.6 to 2:16.0 at -55 dB; 2:16.6 to 2:16.7 at -55 dB; 2:17.2 to 2:17.6 at -55 dB; 2:18.2 to 2:18.3 at -55 dB; 2:18.8 to 2:19.2 at -55 dB; 2:19.8 to 2:19.9 at -55 dB; 2:20.4 to 2:20.8 at -55 dB; 2:21.4 to 2:21.5 at -55 dB; 2:22.0 to 2:22.1 at -55 dB; 2:23.0 to 2:23.1 at -55 dB; 2:23.9 to 2:24.0 at -54 dB; 2:25.5 to 2:25.6 at -54 dB; 2:27.1 to 2:27.2 at -54 dB; 2:28.1 to 2:28.2 at -54 dB; 2:28.7 to 2:28.8 at -54 dB; 2:29.7 to 2:29.8 at -54 dB; 2:30.3 to 2:30.4 at -54 dB; 2:31.3 to 2:31.4 at -54 dB; 2:31.9 to 2:32.0 at -54 dB; 2:32.9 to 2:33.0 at -54 dB; 2:33.5 to 2:33.6 at -54 dB; 2:34.5 to 2:34.6 at -54 dB; 2:35.1 to 2:35.2 at -54 dB; 2:36.1 to 2:36.2 at -54 dB; 2:36.7 to 2:36.8 at -54 dB; 2:37.7 to 2:37.8 at -54 dB; 2:38.3 to 2:38.4 at -54 dB; 2:39.3 to 2:39.4 at -54 dB; 2:39.9 to 2:40.0 at -54 dB; 2:40.9 to 2:41.0 at -54 dB; 2:41.5 to 2:41.6 at -54 dB; 2:42.5 to 2:42.6 at -54 dB; 2:43.1 to 2:43.2 at -54 dB; 2:43.8 to 2:43.9 at -55 dB; 2:45.4 to 2:45.5 at -55 dB; 2:47.0 to 2:47.1 at -55 dB; 2:48.7 to 2:48.8 at -55 dB; 2:49.6 to 2:50.0 at -53 dB; 2:50.6 to 2:50.7 at -54 dB; 2:51.4 to 2:51.5 at -53 dB; 2:51.8 to 2:51.9 at -54 dB; 2:52.4 to 2:52.5 at -54 dB; 2:53.0 to 2:53.1 at -54 dB; 2:53.4 to 2:53.5 at -54 dB; 3:32.6 to 3:34.1 at -47 dB; 4:17.6 to 4:19.2 at -47 dB; 4:21.1 to 4:21.4 at -54 dB; 4:22.0 to 4:22.1 at -54 dB; 4:23.2 to 4:23.3 at -54 dB; 4:24.1 to 4:24.4 at -50 dB; 4:26.0 to 4:26.1 at -54 dB; 4:27.4 to 4:27.5 at -54 dB; 4:28.4 to 4:28.5 at -54 dB; 4:29.0 to 4:29.1 at -54 dB; 4:30.0 to 4:30.1 at -54 dB; 4:30.6 to 4:30.7 at -54 dB; 4:31.6 to 4:31.7 at -54 dB; 4:32.2 to 4:32.3 at -54 dB; 4:33.2 to 4:33.3 at -54 dB; 4:33.8 to 4:33.9 at -54 dB; 4:34.8 to 4:34.9 at -54 dB; 4:35.4 to 4:35.5 at -54 dB; 4:36.4 to 4:36.5 at -54 dB; 4:37.0 to 4:37.1 at -54 dB; 4:38.0 to 4:38.1 at -54 dB; 4:38.6 to 4:38.7 at -54 dB; 4:39.6 to 4:39.7 at -54 dB; 4:40.2 to 4:40.3 at -54 dB; 4:41.2 to 4:41.3 at -54 dB; 4:41.8 to 4:41.9 at -54 dB; 4:42.8 to 4:42.9 at -54 dB; 4:43.4 to 4:43.5 at -54 dB; 4:44.4 to 4:44.5 at -54 dB; 4:45.0 to 4:45.1 at -54 dB; 4:46.0 to 4:46.1 at -54 dB; 4:46.6 to 4:46.7 at -54 dB; 4:47.6 to 4:47.7 at -54 dB; 4:48.2 to 4:48.3 at -54 dB; 4:49.2 to 4:49.3 at -54 dB; 4:49.8 to 4:49.9 at -54 dB; 4:50.8 to 4:50.9 at -54 dB; 4:51.4 to 4:51.5 at -54 dB; 4:52.4 to 4:52.5 at -54 dB; 4:53.0 to 4:53.1 at -54 dB; 4:54.0 to 4:54.1 at -54 dB; 4:54.6 to 4:54.7 at -54 dB; 4:55.6 to 4:55.7 at -54 dB; 4:56.2 to 4:56.3 at -54 dB; 4:57.2 to 4:57.3 at -54 dB; 4:57.8 to 4:57.9 at -54 dB; 4:58.8 to 4:58.9 at -54 dB; 4:59.4 to 4:59.5 at -54 dB; 5:00.4 to 5:00.5 at -54 dB; 5:01.0 to 5:01.1 at -54 dB; 5:02.0 to 5:02.1 at -54 dB; 5:02.6 to 5:02.7 at -54 dB; 5:03.6 to 5:03.7 at -54 dB; 5:04.2 to 5:04.3 at -54 dB; 5:05.2 to 5:05.6 at -53 dB; 5:07.1 to 5:07.2 at -54 dB; 5:08.7 to 5:08.8 at -54 dB; 5:10.3 to 5:10.4 at -54 dB; 5:11.9 to 5:12.0 at -54 dB; 5:13.5 to 5:13.6 at -54 dB; 5:14.6 to 5:14.7 at -55 dB; 5:15.1 to 5:15.2 at -54 dB; 5:16.7 to 5:16.8 at -54 dB; 5:17.7 to 5:18.1 at -54 dB; 5:18.4 to 5:18.6 at -46 dB; 5:20.4 to 5:20.6 at -47 dB; 5:21.4 to 5:21.6 at -48 dB; 5:23.4 to 5:25.6 at -47 dB; 5:26.4 to 5:26.6 at -46 dB; 5:28.4 to 5:28.6 at -47 dB; 5:29.4 to 5:29.6 at -48 dB; 5:31.4 to 5:31.5 at -47 dB; 5:32.4 to 5:32.6 at -48 dB; 5:33.4 to 5:33.6 at -50 dB; 5:34.4 to 5:34.6 at -46 dB; 5:36.4 to 5:36.6 at -47 dB; 5:37.4 to 5:37.6 at -48 dB; 5:39.4 to 5:39.5 at -47 dB; 5:40.4 to 5:40.6 at -48 dB; 5:41.4 to 5:41.6 at -50 dB; 5:42.4 to 5:42.6 at -46 dB; 5:45.0 to 5:45.2 at -47 dB; 5:46.0 to 5:46.2 at -53 dB; 5:47.0 to 5:47.2 at -50 dB; 5:48.0 to 5:48.2 at -44 dB; 5:50.5 to 5:50.6 at -53 dB; 5:51.6 to 5:51.7 at -55 dB; 5:52.5 to 5:52.6 at -47 dB; 5:53.6 to 5:53.7 at -54 dB; 5:54.5 to 5:54.7 at -49 dB; 5:55.5 to 5:55.7 at -47 dB; 5:56.5 to 5:56.7 at -48 dB; 5:57.5 to 5:57.7 at -49 dB; 5:58.5 to 5:58.6 at -53 dB; 5:59.6 to 5:59.7 at -55 dB; 6:00.5 to 6:00.6 at -47 dB; 6:01.6 to 6:01.7 at -54 dB; 6:02.5 to 6:02.7 at -49 dB; 6:03.5 to 6:03.7 at -47 dB; 6:04.5 to 6:04.7 at -48 dB; 6:05.5 to 6:05.7 at -49 dB; 6:06.5 to 6:06.6 at -52 dB; 6:07.2 to 6:07.3 at -53 dB; 6:10.3 to 6:10.4 at -46 dB; 6:11.3 to 6:11.4 at -55 dB; 6:12.2 to 6:12.3 at -54 dB; 6:13.3 to 6:13.4 at -49 dB; 6:14.2 to 6:14.4 at -50 dB; 6:15.2 to 6:15.4 at -52 dB; 6:18.3 to 6:18.4 at -46 dB; 6:19.3 to 6:19.4 at -55 dB; 6:20.2 to 6:20.3 at -54 dB; 6:21.3 to 6:21.4 at -49 dB; 6:22.2 to 6:22.4 at -50 dB; 6:23.2 to 6:23.4 at -52 dB; 6:26.3 to 6:26.4 at -46 dB; 6:27.3 to 6:27.4 at -55 dB; 6:28.2 to 6:28.3 at -54 dB; 6:29.3 to 6:29.4 at -49 dB; 6:30.2 to 6:30.4 at -50 dB; 6:31.2 to 6:31.4 at -52 dB; 6:34.3 to 6:34.4 at -46 dB; 6:35.3 to 6:35.4 at -55 dB; 6:36.2 to 6:36.3 at -54 dB; 6:37.3 to 6:37.4 at -49 dB; 6:38.2 to 6:38.4 at -50 dB; 6:39.2 to 6:39.4 at -52 dB; 6:42.3 to 6:42.4 at -46 dB; 6:43.3 to 6:43.4 at -55 dB; 6:44.2 to 6:44.3 at -54 dB; 6:45.3 to 6:45.4 at -49 dB; 6:46.2 to 6:46.4 at -46 dB; 6:47.2 to 6:47.4 at -51 dB; 6:48.3 to 6:48.4 at -53 dB; 6:49.3 to 6:49.4 at -48 dB; 6:51.9 to 6:52.0 at -52 dB; 6:53.8 to 7:33.2 at -34 dB; 7:33.7 to 7:33.9 at -52 dB; 7:35.3 to 7:35.4 at -54 dB; 7:35.8 to 7:36.0 at -53 dB; 7:36.9 to 7:37.0 at -54 dB; 7:37.5 to 7:37.6 at -54 dB; 7:38.5 to 7:38.6 at -54 dB; 7:39.1 to 7:39.2 at -54 dB; 7:40.1 to 7:40.2 at -54 dB; 7:40.7 to 7:40.8 at -54 dB; 7:41.7 to 7:41.8 at -54 dB; 7:42.3 to 7:42.4 at -54 dB; 7:43.3 to 7:43.4 at -54 dB; 7:43.9 to 7:44.0 at -54 dB; 7:44.9 to 7:45.0 at -54 dB; 7:45.5 to 7:45.6 at -54 dB; 7:46.5 to 7:46.6 at -54 dB; 7:47.1 to 7:47.2 at -54 dB; 7:48.1 to 7:48.2 at -54 dB; 7:48.7 to 7:48.8 at -54 dB; 7:49.7 to 7:49.8 at -54 dB; 7:50.3 to 7:50.4 at -54 dB; 7:51.3 to 7:51.4 at -54 dB; 7:51.9 to 7:52.0 at -54 dB; 7:52.9 to 7:53.0 at -54 dB; 7:53.5 to 7:53.6 at -54 dB; 7:54.5 to 7:54.6 at -54 dB; 7:55.1 to 7:55.2 at -54 dB; 7:56.1 to 7:56.2 at -54 dB; 7:56.7 to 7:56.8 at -54 dB; 7:57.7 to 7:57.8 at -54 dB; 7:58.3 to 7:58.4 at -54 dB; 7:59.2 to 7:59.4 at -54 dB; 8:00.9 to 8:01.0 at -55 dB; 8:01.5 to 8:01.6 at -55 dB; 8:02.5 to 8:02.6 at -55 dB; 8:04.1 to 8:04.2 at -55 dB; 8:05.7 to 8:05.8 at -55 dB; 8:07.3 to 8:07.4 at -55 dB; 8:08.9 to 8:09.0 at -55 dB; 8:15.3 to 8:15.4 at -55 dB; 8:16.9 to 8:17.0 at -55 dB; 8:18.5 to 8:18.6 at -55 dB; 8:19.8 to 8:20.2 at -53 dB; 8:20.7 to 8:20.8 at -54 dB; 8:21.7 to 8:21.8 at -55 dB; 8:22.3 to 8:22.4 at -54 dB; 8:23.3 to 8:23.4 at -55 dB; 8:23.9 to 8:24.0 at -54 dB; 8:24.9 to 8:25.0 at -55 dB; 8:25.5 to 8:25.6 at -54 dB; 8:26.5 to 8:26.6 at -55 dB; 8:27.1 to 8:27.2 at -54 dB; 8:28.1 to 8:28.2 at -55 dB; 8:28.7 to 8:28.8 at -54 dB; 8:29.7 to 8:29.8 at -55 dB; 8:30.3 to 8:30.4 at -54 dB; 8:31.3 to 8:31.4 at -55 dB; 8:31.9 to 8:32.0 at -54 dB; 8:32.9 to 8:33.0 at -55 dB; 8:33.5 to 8:33.6 at -54 dB; 8:34.8 to 8:35.5 at -54 dB; 8:35.8 to 8:35.9 at -54 dB; 8:36.4 to 8:37.1 at -54 dB; 8:37.4 to 8:37.6 at -51 dB; 8:38.6 to 8:38.7 at -54 dB; 8:40.2 to 8:40.3 at -54 dB; 8:41.8 to 8:41.9 at -54 dB; 8:43.4 to 8:43.5 at -54 dB; 8:45.0 to 8:45.1 at -54 dB; 8:46.6 to 8:46.7 at -54 dB; 8:47.8 to 8:47.9 at -55 dB; 8:48.2 to 8:48.3 at -55 dB; 8:48.6 to 8:48.7 at -54 dB; 8:49.2 to 8:49.9 at -54 dB; 8:50.2 to 8:50.3 at -54 dB; 9:11.3 to 9:11.4 at -55 dB; 9:12.9 to 9:13.0 at -55 dB; 9:14.8 to 9:14.9 at -54 dB; 9:15.4 to 9:15.5 at -54 dB; 9:16.4 to 9:16.5 at -54 dB; 9:17.0 to 9:17.1 at -54 dB; 9:18.0 to 9:18.1 at -54 dB; 9:18.6 to 9:18.7 at -54 dB; 9:19.6 to 9:19.7 at -54 dB; 9:20.2 to 9:20.3 at -54 dB; 9:21.2 to 9:21.3 at -54 dB; 9:21.8 to 9:21.9 at -54 dB; 9:22.8 to 9:22.9 at -54 dB; 9:23.4 to 9:23.5 at -54 dB; 9:23.9 to 9:24.0 at -55 dB; 9:24.4 to 9:24.6 at -54 dB; 9:25.0 to 9:25.1 at -54 dB; 9:25.5 to 9:25.6 at -55 dB; 9:26.0 to 9:26.1 at -54 dB; 9:26.5 to 9:26.6 at -55 dB; 9:26.9 to 9:27.1 at -54 dB; 9:27.6 to 9:27.7 at -55 dB; 9:28.2 to 9:28.3 at -55 dB; 9:28.6 to 9:28.7 at -54 dB; 9:29.2 to 9:29.3 at -54 dB; 9:30.5 to 9:30.6 at -55 dB; 9:31.1 to 9:31.2 at -54 dB; 9:32.1 to 9:32.2 at -55 dB; 9:32.7 to 9:32.8 at -54 dB; 9:33.7 to 9:33.8 at -55 dB; 9:34.3 to 9:34.4 at -54 dB; 9:35.3 to 9:35.4 at -55 dB; 9:35.9 to 9:36.0 at -54 dB; 9:36.9 to 9:37.0 at -55 dB; 9:37.5 to 9:37.6 at -54 dB; 9:38.5 to 9:38.6 at -55 dB; 9:39.1 to 9:39.2 at -54 dB; 9:40.1 to 9:40.2 at -55 dB; 9:40.7 to 9:40.8 at -54 dB; 9:41.7 to 9:41.8 at -55 dB; 9:42.3 to 9:42.4 at -54 dB; 9:43.3 to 9:43.7 at -53 dB; 9:44.2 to 9:44.3 at -55 dB; 9:44.9 to 9:45.0 at -55 dB; 9:46.5 to 9:46.6 at -55 dB; 9:48.1 to 9:48.2 at -55 dB; 12:03.8 to 12:03.9 at -55 dB; 12:05.4 to 12:05.5 at -55 dB; 12:07.0 to 12:07.1 at -55 dB; 12:07.6 to 12:07.7 at -54 dB; 12:08.2 to 12:08.3 at -54 dB; 12:08.6 to 12:08.7 at -54 dB; 12:09.2 to 12:09.3 at -54 dB; 12:09.8 to 12:09.9 at -54 dB; 12:10.2 to 12:10.3 at -54 dB; 12:10.8 to 12:10.9 at -54 dB; 12:11.4 to 12:11.5 at -54 dB; 12:11.8 to 12:11.9 at -54 dB; 12:12.4 to 12:12.5 at -54 dB
sound of the fans' phone (1700 Hz, only while it is chosen): 1:01.2 to 1:08.8 at -10 dB; 1:09.9 to 1:20.7 at -14 dB; 1:56.6 to 2:53.7 at -10 dB; 3:32.6 to 3:34.0 at -49 dB; 4:17.6 to 4:26.1 at -15 dB; 4:27.3 to 5:18.1 at -10 dB; 5:23.7 to 5:25.0 at -49 dB; 7:33.5 to 8:50.5 at -10 dB; 9:09.9 to 9:49.1 at -10 dB; 12:03.3 to 12:12.8 at -10 dB
GoPro sound (600 Hz, only while court sound is on): 0:55.9 to 0:56.1 at -16 dB; 0:56.9 to 0:57.1 at -16 dB; 0:57.9 to 0:58.1 at -15 dB; 0:58.9 to 0:59.1 at -17 dB; 0:59.9 to 1:00.1 at -16 dB; 1:00.9 to 1:01.1 at -15 dB; 1:27.7 to 1:28.0 at -26 dB; 1:28.7 to 1:28.9 at -32 dB; 1:29.6 to 1:29.8 at -26 dB; 1:30.5 to 1:30.7 at -28 dB; 1:31.4 to 1:31.5 at -33 dB; 1:32.4 to 1:32.5 at -23 dB; 1:33.3 to 1:33.5 at -19 dB; 1:34.2 to 1:34.4 at -21 dB; 5:18.4 to 5:18.6 at -20 dB; 5:19.4 to 5:19.6 at -20 dB; 5:20.4 to 5:20.6 at -19 dB; 5:21.4 to 5:21.6 at -19 dB; 5:22.4 to 5:22.6 at -19 dB; 5:23.4 to 5:23.6 at -21 dB; 5:24.4 to 5:24.6 at -32 dB; 5:25.4 to 5:25.6 at -22 dB; 5:26.4 to 5:26.6 at -20 dB; 5:27.4 to 5:27.6 at -20 dB; 5:28.4 to 5:28.6 at -19 dB; 5:29.4 to 5:29.6 at -19 dB; 5:30.4 to 5:30.6 at -19 dB; 5:31.4 to 5:31.6 at -21 dB; 5:32.4 to 5:32.6 at -20 dB; 5:33.4 to 5:33.6 at -19 dB; 5:34.4 to 5:34.6 at -20 dB; 5:35.4 to 5:35.6 at -20 dB; 5:36.4 to 5:36.6 at -19 dB; 5:37.4 to 5:37.6 at -19 dB; 5:38.4 to 5:38.6 at -19 dB; 5:39.4 to 5:39.6 at -21 dB; 5:40.4 to 5:40.6 at -20 dB; 5:41.4 to 5:41.6 at -19 dB; 5:42.4 to 5:42.6 at -20 dB; 5:43.4 to 5:43.5 at -32 dB; 5:44.0 to 5:44.2 at -17 dB; 5:45.0 to 5:45.2 at -17 dB; 5:46.0 to 5:46.2 at -16 dB; 5:47.0 to 5:47.2 at -16 dB; 5:48.0 to 5:48.2 at -17 dB; 5:49.0 to 5:49.2 at -16 dB; 5:50.5 to 5:50.7 at -15 dB; 5:51.5 to 5:51.7 at -15 dB; 5:52.5 to 5:52.7 at -16 dB; 5:53.5 to 5:53.7 at -15 dB; 5:54.5 to 5:54.7 at -15 dB; 5:55.5 to 5:55.7 at -16 dB; 5:56.5 to 5:56.7 at -15 dB; 5:57.5 to 5:57.7 at -15 dB; 5:58.5 to 5:58.7 at -15 dB; 5:59.5 to 5:59.7 at -15 dB; 6:00.5 to 6:00.7 at -16 dB; 6:01.5 to 6:01.7 at -15 dB; 6:02.5 to 6:02.7 at -15 dB; 6:03.5 to 6:03.7 at -16 dB; 6:04.5 to 6:04.7 at -15 dB; 6:05.5 to 6:05.7 at -15 dB; 6:06.5 to 6:06.7 at -15 dB; 6:07.2 to 6:07.3 at -34 dB; 6:10.2 to 6:10.4 at -18 dB; 6:11.2 to 6:11.4 at -17 dB; 6:12.2 to 6:12.4 at -17 dB; 6:13.2 to 6:13.4 at -17 dB; 6:14.2 to 6:14.4 at -16 dB; 6:15.2 to 6:15.4 at -18 dB; 6:16.2 to 6:16.4 at -17 dB; 6:17.2 to 6:17.4 at -17 dB; 6:18.2 to 6:18.4 at -18 dB; 6:19.2 to 6:19.4 at -17 dB; 6:20.2 to 6:20.4 at -17 dB; 6:21.2 to 6:21.4 at -17 dB; 6:22.2 to 6:22.4 at -16 dB; 6:23.2 to 6:23.4 at -18 dB; 6:24.2 to 6:24.4 at -17 dB; 6:25.2 to 6:25.4 at -17 dB; 6:26.2 to 6:26.4 at -18 dB; 6:27.2 to 6:27.4 at -17 dB; 6:28.2 to 6:28.4 at -16 dB; 6:29.2 to 6:29.4 at -17 dB; 6:30.2 to 6:30.4 at -16 dB; 6:31.2 to 6:31.4 at -18 dB; 6:32.2 to 6:32.4 at -17 dB; 6:33.2 to 6:33.4 at -16 dB; 6:34.2 to 6:34.4 at -18 dB; 6:35.2 to 6:35.4 at -17 dB; 6:36.2 to 6:36.4 at -17 dB; 6:37.2 to 6:37.4 at -17 dB; 6:38.2 to 6:38.4 at -16 dB; 6:39.2 to 6:39.4 at -18 dB; 6:40.2 to 6:40.4 at -17 dB; 6:41.2 to 6:41.4 at -17 dB; 6:42.2 to 6:42.4 at -18 dB; 6:43.2 to 6:43.4 at -17 dB; 6:44.2 to 6:44.4 at -17 dB; 6:45.2 to 6:45.4 at -17 dB; 6:46.2 to 6:46.4 at -15 dB; 6:47.2 to 6:47.4 at -17 dB; 6:48.2 to 6:48.4 at -16 dB; 6:49.3 to 6:49.4 at -29 dB; 6:49.8 to 6:50.0 at -16 dB; 6:50.8 to 6:51.0 at -15 dB; 6:51.8 to 6:52.0 at -15 dB; 6:52.8 to 6:53.0 at -15 dB
court sound around BOOM at 5:23.6: -19 dB before, -32 dB during, -19 dB after: quieter and back
volumedetect 3:31.5 to 3:35.1: mean_volume: -91.0 dB, max_volume: -91.0 dB
volumedetect 4:16.6 to 4:20.2: mean_volume: -91.0 dB, max_volume: -91.0 dB
volumedetect 5:22.6 to 5:26.2: mean_volume: -10.1 dB, max_volume: -4.4 dB
picture standing still for 0.3 s or more: 206 times, 96.1 s in all: 0:00.3 (1.1 s), 0:01.3 (0.7 s), 0:02.0 (2.0 s), 0:04.0 (1.9 s), 1:08.3 (3.4 s), 1:41.3 (0.3 s), 1:43.0 (0.3 s), 1:49.1 (0.5 s), 1:49.9 (0.3 s), 1:51.0 (0.4 s), 1:51.6 (0.3 s), 1:52.3 (0.3 s), 1:54.8 (0.3 s), 1:56.2 (2.7 s), 2:56.3 (0.4 s), 2:56.7 (0.4 s), 2:57.1 (0.4 s), 2:57.5 (0.4 s), 2:57.9 (0.4 s), 2:58.3 (0.3 s), 2:58.6 (0.3 s), 2:58.9 (0.3 s), 3:41.4 (0.3 s), 3:41.7 (0.3 s), 3:42.0 (0.3 s), 3:42.4 (0.3 s), 3:42.7 (0.3 s), 3:47.6 (0.3 s), 3:48.5 (0.5 s), 3:52.0 (0.4 s), 3:52.4 (0.4 s), 3:52.7 (0.3 s), 3:53.1 (0.3 s), 3:53.4 (0.3 s), 3:53.7 (0.3 s), 3:54.1 (0.4 s), 3:54.5 (0.4 s), 3:54.9 (0.4 s), 3:55.3 (0.4 s), 3:55.7 (0.3 s), 3:56.0 (0.3 s), 3:56.3 (0.3 s), 3:56.6 (0.3 s), 3:56.9 (0.3 s), 3:57.2 (0.4 s), 3:57.6 (0.4 s), 3:58.0 (0.3 s), 3:58.3 (0.3 s), 3:58.6 (0.4 s), 3:59.0 (0.5 s), 3:59.5 (0.4 s), 3:59.9 (0.4 s), 4:00.3 (0.4 s), 4:00.7 (0.4 s), 4:01.1 (0.4 s), 4:01.5 (0.3 s), 4:01.8 (0.3 s), 4:02.2 (0.3 s), 4:03.8 (0.3 s), 4:17.2 (0.3 s)
volumedetect whole stream: mean_volume: -14.8 dB, max_volume: -3.8 dB

twitch-2.flv: 38.2 MB
Duration: 00:06:43.99, start: 0.000000, bitrate: 757 kb/s
Stream #0:0: Video: h264 (Main), yuv420p(tv, bt709, progressive), 854x480 [SAR 1:1 DAR 427:240], 512 kb/s, 30 fps, 30 tbr, 1k tbn, start 1.133000
Stream #0:1: Audio: aac (LC), 48000 Hz, stereo, fltp, 65 kb/s
pieces older than live (replays): 11
   2:33.6 to 2:56.1: REPLAY from 10.8 s before live, camera clock 0:32.5 to 0:55.1
   2:56.2 to 3:02.3: REPLAY from 10.8 s before live, camera clock 0:55.1 to 1:01.3
   3:03.6 to 3:07.2: REPLAY from 10.8 s before live, camera clock 1:02.5 to 1:06.2
   3:10.2 to 3:18.9: REPLAY from 10.1 s before live, camera clock 1:09.8 to 1:18.5
   3:53.5 to 4:05.8: REPLAY from 7.8 s before live, camera clock 1:55.4 to 2:07.7
   5:05.7 to 5:11.4: REPLAY from 5.0 s before live, camera clock 3:10.4 to 3:16.2
   5:11.5 to 5:24.0: REPLAY from 4.2 s before live, camera clock 3:17.1 to 3:29.6
   6:01.1 to 6:04.0: REPLAY from 2.0 s before live, camera clock 4:08.7 to 4:11.7
   6:14.1 to 6:15.6: REPLAY from 0.9 s before live, camera clock 4:22.9 to 4:24.4
   6:16.1 to 6:19.8: REPLAY from 0.9 s before live, camera clock 4:24.8 to 4:28.6
   6:19.9 to 6:32.8: REPLAY from 0.9 s before live, camera clock 4:28.6 to 4:41.6
BOOM tone (1000 Hz): never
iPad microphone (300 Hz, only while it is chosen): 3:41.4 to 3:41.5 at -54 dB; 3:42.0 to 3:42.1 at -55 dB; 3:43.0 to 3:43.1 at -54 dB; 3:43.6 to 3:43.7 at -55 dB; 3:44.6 to 3:44.7 at -54 dB; 3:45.2 to 3:45.3 at -55 dB; 3:46.2 to 3:46.3 at -54 dB; 3:46.8 to 3:46.9 at -55 dB; 3:47.4 to 3:47.7 at -52 dB; 3:48.0 to 3:48.1 at -54 dB; 3:49.9 to 3:50.3 at -52 dB; 3:50.7 to 3:50.9 at -55 dB; 3:51.5 to 3:51.6 at -54 dB; 3:52.5 to 3:52.6 at -53 dB; 3:53.7 to 3:53.8 at -55 dB; 3:54.2 to 3:54.3 at -54 dB
sound of the fans' phone (1700 Hz, only while it is chosen): 3:40.4 to 3:54.5 at -10 dB
GoPro sound (600 Hz, only while court sound is on): never
court sound around BOOM: nothing to compare
picture standing still for 0.3 s or more: 100 times, 51.9 s in all: 1:16.2 (0.6 s), 1:16.8 (0.6 s), 1:17.5 (0.7 s), 1:18.1 (0.6 s), 1:18.7 (0.5 s), 1:19.2 (0.5 s), 1:19.8 (0.5 s), 1:20.3 (0.5 s), 1:20.8 (0.7 s), 1:21.5 (0.7 s), 1:22.2 (0.7 s), 1:22.9 (0.6 s), 1:23.5 (0.7 s), 1:24.2 (0.6 s), 1:24.8 (0.6 s), 1:25.3 (0.5 s), 1:25.8 (0.4 s), 1:26.3 (0.7 s), 1:27.0 (0.3 s), 1:28.0 (0.4 s), 1:36.2 (0.5 s), 1:36.7 (0.3 s), 1:37.0 (0.3 s), 1:37.3 (0.3 s), 1:37.7 (0.4 s), 1:38.0 (0.5 s), 1:38.5 (0.5 s), 1:39.0 (0.5 s), 1:39.5 (0.5 s), 1:40.0 (0.5 s), 1:40.5 (0.4 s), 1:41.0 (0.4 s), 1:41.4 (0.4 s), 1:41.7 (0.4 s), 1:42.1 (0.3 s), 1:42.4 (0.3 s), 1:42.7 (0.3 s), 1:43.0 (0.3 s), 1:44.1 (0.4 s), 1:45.0 (0.4 s), 1:45.4 (0.4 s), 1:45.8 (0.4 s), 1:46.2 (0.4 s), 1:46.6 (0.7 s), 1:47.6 (0.3 s), 1:47.9 (0.4 s), 1:48.3 (0.4 s), 1:48.7 (0.4 s), 1:49.1 (0.9 s), 1:51.1 (0.4 s), 1:51.7 (1.7 s), 1:53.5 (0.7 s), 1:54.2 (0.7 s), 1:54.9 (0.7 s), 1:55.6 (0.7 s), 1:56.3 (0.7 s), 1:57.0 (0.7 s), 1:57.7 (0.7 s), 1:58.4 (0.7 s), 1:59.1 (0.7 s)
volumedetect whole stream: mean_volume: -25.1 dB, max_volume: -4.4 dB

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

**twitch/stream-1-sheet-1.jpg**

![twitch/stream-1-sheet-1.jpg](twitch/stream-1-sheet-1.jpg)

**twitch/stream-1-sheet-10.jpg**

![twitch/stream-1-sheet-10.jpg](twitch/stream-1-sheet-10.jpg)

**twitch/stream-1-sheet-11.jpg**

![twitch/stream-1-sheet-11.jpg](twitch/stream-1-sheet-11.jpg)

**twitch/stream-1-sheet-12.jpg**

![twitch/stream-1-sheet-12.jpg](twitch/stream-1-sheet-12.jpg)

**twitch/stream-1-sheet-13.jpg**

![twitch/stream-1-sheet-13.jpg](twitch/stream-1-sheet-13.jpg)

**twitch/stream-1-sheet-14.jpg**

![twitch/stream-1-sheet-14.jpg](twitch/stream-1-sheet-14.jpg)

**twitch/stream-1-sheet-15.jpg**

![twitch/stream-1-sheet-15.jpg](twitch/stream-1-sheet-15.jpg)

**twitch/stream-1-sheet-16.jpg**

![twitch/stream-1-sheet-16.jpg](twitch/stream-1-sheet-16.jpg)

**twitch/stream-1-sheet-17.jpg**

![twitch/stream-1-sheet-17.jpg](twitch/stream-1-sheet-17.jpg)

**twitch/stream-1-sheet-18.jpg**

![twitch/stream-1-sheet-18.jpg](twitch/stream-1-sheet-18.jpg)

**twitch/stream-1-sheet-19.jpg**

![twitch/stream-1-sheet-19.jpg](twitch/stream-1-sheet-19.jpg)

**twitch/stream-1-sheet-2.jpg**

![twitch/stream-1-sheet-2.jpg](twitch/stream-1-sheet-2.jpg)

**twitch/stream-1-sheet-20.jpg**

![twitch/stream-1-sheet-20.jpg](twitch/stream-1-sheet-20.jpg)

**twitch/stream-1-sheet-21.jpg**

![twitch/stream-1-sheet-21.jpg](twitch/stream-1-sheet-21.jpg)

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

**twitch/stream-2-sheet-1.jpg**

![twitch/stream-2-sheet-1.jpg](twitch/stream-2-sheet-1.jpg)

**twitch/stream-2-sheet-10.jpg**

![twitch/stream-2-sheet-10.jpg](twitch/stream-2-sheet-10.jpg)

**twitch/stream-2-sheet-11.jpg**

![twitch/stream-2-sheet-11.jpg](twitch/stream-2-sheet-11.jpg)

**twitch/stream-2-sheet-2.jpg**

![twitch/stream-2-sheet-2.jpg](twitch/stream-2-sheet-2.jpg)

**twitch/stream-2-sheet-3.jpg**

![twitch/stream-2-sheet-3.jpg](twitch/stream-2-sheet-3.jpg)

**twitch/stream-2-sheet-4.jpg**

![twitch/stream-2-sheet-4.jpg](twitch/stream-2-sheet-4.jpg)

**twitch/stream-2-sheet-5.jpg**

![twitch/stream-2-sheet-5.jpg](twitch/stream-2-sheet-5.jpg)

**twitch/stream-2-sheet-6.jpg**

![twitch/stream-2-sheet-6.jpg](twitch/stream-2-sheet-6.jpg)

**twitch/stream-2-sheet-7.jpg**

![twitch/stream-2-sheet-7.jpg](twitch/stream-2-sheet-7.jpg)

**twitch/stream-2-sheet-8.jpg**

![twitch/stream-2-sheet-8.jpg](twitch/stream-2-sheet-8.jpg)

**twitch/stream-2-sheet-9.jpg**

![twitch/stream-2-sheet-9.jpg](twitch/stream-2-sheet-9.jpg)

**pictures/01-home-no-camera.jpg**

![pictures/01-home-no-camera.jpg](pictures/01-home-no-camera.jpg)

**pictures/02-home-camera-on.jpg**

![pictures/02-home-camera-on.jpg](pictures/02-home-camera-on.jpg)

**pictures/04-live-soon.jpg**

![pictures/04-live-soon.jpg](pictures/04-live-soon.jpg)

**pictures/mac-desktop-at-start.jpg**

![pictures/mac-desktop-at-start.jpg](pictures/mac-desktop-at-start.jpg)

**pictures/n1-sound-off.jpg**

![pictures/n1-sound-off.jpg](pictures/n1-sound-off.jpg)

**pictures/n2-sound-gopro.jpg**

![pictures/n2-sound-gopro.jpg](pictures/n2-sound-gopro.jpg)

**pictures/n2-sound-ipad.jpg**

![pictures/n2-sound-ipad.jpg](pictures/n2-sound-ipad.jpg)

**pictures/n2-sound-phone.jpg**

![pictures/n2-sound-phone.jpg](pictures/n2-sound-phone.jpg)

**pictures/n7-ended.jpg**

![pictures/n7-ended.jpg](pictures/n7-ended.jpg)

**pictures/n7-live-again.jpg**

![pictures/n7-live-again.jpg](pictures/n7-live-again.jpg)

**pictures/p02-phone-connected-buttons.jpg**

![pictures/p02-phone-connected-buttons.jpg](pictures/p02-phone-connected-buttons.jpg)

**pictures/s01-court.jpg**

![pictures/s01-court.jpg](pictures/s01-court.jpg)
