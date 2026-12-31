# Test results, arm64

```
Impact Live, test in the iPad simulator
machine:       arm64, macOS 26.7.3, run 3, commit 9933718
finished:      2026-12-31 16:31 UTC
job:           success
test reached:  run 15 of 18

Steps of the job (success, failure, skipped):
  success    ready
  success    ours1
  success    plain
  skipped    code
  skipped    build
  skipped    ours2
  skipped    ours3
  skipped    buildnew
  success    inside
  success    tools
  success    play

Exit codes:
play 0

Impact Live of commit 9933718 against Moblin d98050f

Problems the test saw:
none
```

## What Twitch got
```
Impact Live against Moblin itself, same pretend GoPro, same slow upload

upload     app          set to  moving pics/s  freezes  frozen s  longest s  player stops  stopped s  behind most s  behind at end s  kbps  lowest 5 s  Mac idle %
0.8        Impact Live  720              25.8    1/1/1       6.8       6.83             5        5.7            6.8              2.3   799         784          24  
0.8        Impact Live  480              30.0    0/0/0       0.0       0.03             0        0.0            0.9              0.2   681         584          20  
0.8        Moblin       480              29.9    0/0/0       0.0       0.03             0        0.0            0.9              0.1   659         472          59  
0.8        Moblin       720              30.4    0/0/0       0.0       0.03             0        0.0            1.3              0.3   800         786          60  
0.5        Impact Live  720              14.9    4/4/4      26.8       7.07             4        5.5            7.5              3.7   500         488          30  
0.5        Impact Live  480              30.0    0/0/0       0.0       0.03             0        0.0            1.3              1.0   500         485          35  
0.5        Moblin       480              30.3    0/0/0       0.0       0.07             0        0.0            1.6              0.2   479         405          60  
0.5        Moblin       720              18.9    0/0/0       0.0       0.03            14       22.0           24.8             25.1   500         491          59  
1.5        Impact Live  720              29.9    0/0/0       0.0       0.07             0        0.0            1.1              0.1  1232        1043          21  
1.5        Impact Live  480              29.9    0/0/0       0.0       0.03             0        0.0            0.3              0.1  1206        1087          25  
1.5        Moblin       480              30.0    0/0/0       0.0       0.07             0        0.0            0.3              0.1  1019         967          64  
1.5        Moblin       720              29.9    0/0/0       0.0       0.07             0        0.0            0.7              0.2  1287         887          28  
dip        Impact Live  480              29.9    0/0/0       0.0       0.07             3        7.4            9.2              0.1   751         296           6  
dip        Moblin       480              30.0    0/0/0       0.0       0.07             3        5.8            7.5              0.0   642         296          65  
unlimited  Impact Live  720              30.0    0/0/0       0.0       0.03             0        0.0            0.2              0.1  2805        1563          25  

upload     app          set to  pics/s  % of 30  holes  holes s  nothing came  longest wait s  age start>end s  video kbps  sound kbps  app aims at  app fps  app left out          video  connections  load  app cpu %
0.8        Impact Live  720       25.8       86  1/1/1      6.8        48/0/0            0.33          4.8>6.1         791           3          150     30.0           204  h264 1280x720            1    17        145  
0.8        Impact Live  480       30.0      100  0/0/0      0.0        67/0/0            0.44          2.6>2.5         673           3          654     30.0             0   h264 854x480            1     7        126  
0.8        Moblin       480       29.9      100  0/0/0      0.0        40/0/0            0.43          2.3>2.2         631          23          583     30.0             -   h264 854x480            1     5         49  
0.8        Moblin       720       30.4      101  0/0/0      0.0        47/0/0            0.27          4.6>3.7         798           0           50     30.0             -  h264 1280x720            1     3         64  
0.5        Impact Live  720       16.0       53  4/4/4     26.8       116/0/0            0.44          9.1>7.7         493           3          150     30.0           828  h264 1280x720            1     6        142  
0.5        Impact Live  480       30.0      100  0/0/0      0.0       116/2/0            0.57          3.3>3.2         492           3          414     30.0             0   h264 854x480            1     5        112  
0.5        Moblin       480       30.3      101  0/0/0      0.0        83/0/0            0.41          3.7>2.4         477           0          238     29.8             -   h264 854x480            1     3         48  
0.5        Moblin       720       18.9       63  0/0/0      0.0       102/0/0            0.46         7.3>28.8         497           0           50     30.0             -  h264 1280x720            1     3         64  
1.5        Impact Live  720       29.9      100  0/0/0      0.0        73/0/0            0.38          2.1>2.2        1224           3         1215     30.0             0  h264 1280x720            1     6        154  
1.5        Impact Live  480       29.9      100  0/0/0      0.0        67/0/0            0.28          2.2>2.2        1197           3         1194     30.0             0   h264 854x480            1     9        141  
1.5        Moblin       480       30.0      100  0/0/0      0.0        91/0/0            0.29          2.2>2.2        1017           0         1000     30.0             -   h264 854x480            1     3         51  
1.5        Moblin       720       29.9      100  0/0/0      0.0        73/0/0            0.40          2.1>2.4        1285           0         1330     29.9             -  h264 1280x720            1     4         65  
dip        Impact Live  480       29.9      100  0/0/0      0.0       101/1/0            1.14          2.1>2.2         745           3          691     29.9             0   h264 854x480            1    12        124  
dip        Moblin       480       30.0      100  0/0/0      0.0        97/1/0            1.02          2.2>2.2         641           0          521     30.0             -   h264 854x480            1     5         45  
unlimited  Impact Live  720       30.0      100  0/0/0      0.0       160/0/0            0.20          2.3>2.2        2797           3         2859     30.0             0  h264 1280x720            1     7        154  

What the numbers mean (each line: 60 seconds live, from 5 seconds after the first picture came)

First table, what a viewer sees
  moving pics/s    different GoPro pictures that arrived in each second, 30 is perfect. Read from the bar code in the
                   picture, so a picture that is only repeated does not count. This is the best number for "smooth".
  freezes          how often the same picture stays for more than 0.15 / 0.5 / 2 seconds inside the stream, because
                   pictures were left out or repeated
  frozen s         all those freezes together, longest s = the longest one
  player stops     a player that starts with 2 seconds in hand runs dry so often, stopped s = seconds it stands still
                   (after a stop it waits until it has 1 second in hand again)
  behind           how many seconds the picture comes later than the fastest one of this run. Growing = the upload is too slow
                   for what the app sends
  kbps             all that got through the slow upload, on average and in the lowest 5 seconds
  Mac idle %       near 0 = the Mac could not keep up, then trust only big differences. Look at the lines "unlimited":
                   what is not smooth there comes from the slow Mac, not from the upload.

Second table, why
  pics/s, % of 30  pictures that arrived, also repeated ones, and their share of 30 a second
  holes            times between two pictures inside the stream over 0.15 / 0.5 / 2 seconds: the app left pictures out
  nothing came     the same on the clock on the wall: nothing arrived for so long
  age              how old the GoPro picture is when it arrives, at the start and at the end of the minute
  app aims at      the video kbps that the app chose by itself, app fps = pictures that it says it makes
  app left out     pictures that Impact Live left out on purpose. Moblin never does that.
  connections      more than 1 = the stream broke and came back

The upload "dip": 1.5 Mbps, after 15 seconds 0.3 Mbps, after 30 seconds 1.0 Mbps.
In both apps the simulator uses an average bitrate, as it can't make a constant one. On the iPad both use constant.
```
- [twitch/01-08-ours-720.mp4](twitch/01-08-ours-720.mp4)
- [twitch/02-08-ours-480.mp4](twitch/02-08-ours-480.mp4)
- [twitch/03-08-moblin-480.mp4](twitch/03-08-moblin-480.mp4)
- [twitch/04-08-moblin-720.mp4](twitch/04-08-moblin-720.mp4)
- [twitch/05-05-ours-720.mp4](twitch/05-05-ours-720.mp4)
- [twitch/06-05-ours-480.mp4](twitch/06-05-ours-480.mp4)
- [twitch/07-05-moblin-480.mp4](twitch/07-05-moblin-480.mp4)
- [twitch/08-05-moblin-720.mp4](twitch/08-05-moblin-720.mp4)
- [twitch/09-15-ours-720.mp4](twitch/09-15-ours-720.mp4)
- [twitch/10-15-ours-480.mp4](twitch/10-15-ours-480.mp4)
- [twitch/11-15-moblin-480.mp4](twitch/11-15-moblin-480.mp4)
- [twitch/12-15-moblin-720.mp4](twitch/12-15-moblin-720.mp4)
- [twitch/13-dip-ours-480.mp4](twitch/13-dip-ours-480.mp4)
- [twitch/14-dip-moblin-480.mp4](twitch/14-dip-moblin-480.mp4)
- [twitch/15-unlimited-ours-720.mp4](twitch/15-unlimited-ours-720.mp4)
- [steps.txt](steps.txt)

## Pictures

**pictures/moblin-480-0.8.jpg**

![pictures/moblin-480-0.8.jpg](pictures/moblin-480-0.8.jpg)

**pictures/moblin-720-0.8.jpg**

![pictures/moblin-720-0.8.jpg](pictures/moblin-720-0.8.jpg)

**pictures/ours-480-0.8.jpg**

![pictures/ours-480-0.8.jpg](pictures/ours-480-0.8.jpg)

**pictures/ours-720-0.8.jpg**

![pictures/ours-720-0.8.jpg](pictures/ours-720-0.8.jpg)
