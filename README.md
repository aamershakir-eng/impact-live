# Test results, arm64

```
Impact Live, test in the iPad simulator
machine:       arm64, macOS 26.7.3, run 16, commit f91b894
finished:      2027-01-01 04:08 UTC
job:           success
test reached:  everything was tried

Steps of the job (success, failure, skipped):
  success    ready
  success    old
  skipped    buildold
  success    new1
  skipped    new2
  skipped    new3
  skipped    buildnew
  success    inside
  success    tools
  success    play

Exit codes:
play 0

Build 13 first, then commit f91b894 on top
Files in ImpactWeb.bundle inside the built app:
    212878  control.html
     25230  overlay.html
    857389  scoreboard.html
   2829651  screens.html
    104081  friend.html
   1463589  Replay-short-in.mp4
   1212404  Replay-short-out.mp4

arm64

With these web pages:
total 13376
-rw-r--r--  1 runner  staff   212878 Jan  1 04:00 control.html
-rw-r--r--  1 runner  staff    14377 Jan  1 04:00 fan-frame.png
-rw-r--r--  1 runner  staff    15653 Jan  1 04:00 fan-sign.png
-rw-r--r--  1 runner  staff   104081 Jan  1 04:00 friend.html
-rw-r--r--  1 runner  staff    12179 Jan  1 04:00 label-fans-big.png
-rw-r--r--  1 runner  staff     5212 Jan  1 04:00 label-fans.png
-rw-r--r--  1 runner  staff    13307 Jan  1 04:00 label-interview.png
-rw-r--r--  1 runner  staff     3136 Jan  1 04:00 label-live.png
-rw-r--r--  1 runner  staff    25230 Jan  1 04:00 overlay.html
-rw-r--r--  1 runner  staff  1463589 Jan  1 04:00 Replay-short-in.mp4
-rw-r--r--  1 runner  staff  1212404 Jan  1 04:00 Replay-short-out.mp4
-rw-r--r--  1 runner  staff   857389 Jan  1 04:00 scoreboard.html
-rw-r--r--  1 runner  staff  2829651 Jan  1 04:00 screens.html
-rw-r--r--  1 runner  staff     7022 Jan  1 04:00 tag-fans.png
-rw-r--r--  1 runner  staff     8299 Jan  1 04:00 tag-interview.png
-rw-r--r--  1 runner  staff     4706 Jan  1 04:00 tag-live.png
-rw-r--r--  1 runner  staff    26174 Jan  1 04:00 two-bg.jpg

Problems the test saw:
none
```
- [steps.txt](steps.txt)

## Pictures

**pictures/01-build-13.jpg**

![pictures/01-build-13.jpg](pictures/01-build-13.jpg)

**pictures/02-old-BOOM-replay.jpg**

![pictures/02-old-BOOM-replay.jpg](pictures/02-old-BOOM-replay.jpg)

**pictures/04-build-13-filled-in.jpg**

![pictures/04-build-13-filled-in.jpg](pictures/04-build-13-filled-in.jpg)

**pictures/05-new-app-on-top.jpg**

![pictures/05-new-app-on-top.jpg](pictures/05-new-app-on-top.jpg)

**pictures/06-new-sounds-page.jpg**

![pictures/06-new-sounds-page.jpg](pictures/06-new-sounds-page.jpg)

**pictures/07-old-replay-in-new-app.jpg**

![pictures/07-old-replay-in-new-app.jpg](pictures/07-old-replay-in-new-app.jpg)

**pictures/08-new-BOOM-replay.jpg**

![pictures/08-new-BOOM-replay.jpg](pictures/08-new-BOOM-replay.jpg)

**pictures/09-new-ACE-replay.jpg**

![pictures/09-new-ACE-replay.jpg](pictures/09-new-ACE-replay.jpg)

**pictures/10-added-match-after-one-more-install.jpg**

![pictures/10-added-match-after-one-more-install.jpg](pictures/10-added-match-after-one-more-install.jpg)
