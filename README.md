# Test results, x86_64

```
Impact Live, test in the iPad simulator
machine:       x86_64, macOS 26.7.3, run 13, commit a9f1de9
finished:      2026-12-31 19:32 UTC
job:           failure
test reached:  everything was tried

Steps of the job (success, failure, skipped):
  success    ready
  success    old
  success    buildold
  success    new1
  skipped    new2
  skipped    new3
  skipped    buildnew
  success    inside
  success    tools
  failure    play

Exit codes:
build old app 0

Build 13 first, then commit a9f1de9 on top
Files in ImpactWeb.bundle inside the built app:
    184248  control.html
      8610  overlay.html
    845754  scoreboard.html
   2466761  screens.html
     89843  friend.html
   1463589  Replay-short-in.mp4
   1212404  Replay-short-out.mp4

x86_64

With these web pages:
total 12320
-rw-r--r--  1 runner  staff   185220 Dec 31 19:21 control.html
-rw-r--r--  1 runner  staff    89843 Dec 31 19:21 friend.html
-rw-r--r--  1 runner  staff    13307 Dec 31 19:21 label-interview.png
-rw-r--r--  1 runner  staff     3136 Dec 31 19:21 label-live.png
-rw-r--r--  1 runner  staff     8610 Dec 31 19:21 overlay.html
-rw-r--r--  1 runner  staff  1463589 Dec 31 19:21 Replay-short-in.mp4
-rw-r--r--  1 runner  staff  1212404 Dec 31 19:21 Replay-short-out.mp4
-rw-r--r--  1 runner  staff   845754 Dec 31 19:21 scoreboard.html
-rw-r--r--  1 runner  staff  2466761 Dec 31 19:21 screens.html

Problems the test saw:
not seen: two replays are saved
```
- [steps.txt](steps.txt)

## Pictures

**pictures/01-build-13.jpg**

![pictures/01-build-13.jpg](pictures/01-build-13.jpg)

**pictures/02-old-BOOM-replay.jpg**

![pictures/02-old-BOOM-replay.jpg](pictures/02-old-BOOM-replay.jpg)

**pictures/03-old-ACE-replay.jpg**

![pictures/03-old-ACE-replay.jpg](pictures/03-old-ACE-replay.jpg)

**pictures/04-build-13-filled-in.jpg**

![pictures/04-build-13-filled-in.jpg](pictures/04-build-13-filled-in.jpg)

**pictures/05-new-app-on-top.jpg**

![pictures/05-new-app-on-top.jpg](pictures/05-new-app-on-top.jpg)

**pictures/06-new-sounds-page.jpg**

![pictures/06-new-sounds-page.jpg](pictures/06-new-sounds-page.jpg)

**pictures/07-old-replay-in-new-app.jpg**

![pictures/07-old-replay-in-new-app.jpg](pictures/07-old-replay-in-new-app.jpg)

**pictures/09-new-ACE-replay.jpg**

![pictures/09-new-ACE-replay.jpg](pictures/09-new-ACE-replay.jpg)

**pictures/10-added-match-after-one-more-install.jpg**

![pictures/10-added-match-after-one-more-install.jpg](pictures/10-added-match-after-one-more-install.jpg)
