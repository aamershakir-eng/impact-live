#!/bin/bash
# Puts the results folder, as one commit, on its own branch. Usage: push.sh <results folder> <branch>
# Needs GH_TOKEN, STEPS (json of the steps), JOB_STATUS. Changes nothing on main.
set +e -uo pipefail
results=$1 branch=$2
mkdir -p "$results/logs"
cd "$results" || exit 1

# Crash reports of today.
mkdir -p crashes
find "$HOME/Library/Logs/DiagnosticReports" -type f -mmin -90 \
  \( -name 'Moblin*' -o -name 'com.apple.WebKit*' \) 2>/dev/null | head -12 | while IFS= read -r file; do
  cp "$file" crashes/
done
rmdir crashes 2>/dev/null

# The app's own log: ours and the errors as text, all of it zipped.
if [ -f logs/app-log-full.txt ]; then
  grep -iE 'impact|error|fail|rtmp|recorder|encoder|decoder|audio|stream:' logs/app-log-full.txt \
    | awk 'length($0) > 700 {$0 = substr($0, 1, 700)} {print}' | tail -4000 > logs/app-log-our-lines.txt
  gzip -9 -f logs/app-log-full.txt
fi
for file in logs/*.txt; do
  [ -f "$file" ] && [ "$(wc -c < "$file")" -gt 1500000 ] && gzip -9 -f "$file"
done

{
  echo "Impact Live, test in the iPad simulator"
  echo "machine:       $(uname -m), macOS $(sw_vers -productVersion 2>/dev/null), run $GITHUB_RUN_NUMBER, commit ${GITHUB_SHA:0:7}"
  echo "finished:      $(date -u '+%Y-%m-%d %H:%M UTC')"
  echo "job:           $JOB_STATUS"
  echo "test reached:  $(cat reached.txt 2>/dev/null || echo 'the test did not start')"
  echo
  echo "Steps of the job (success, failure, skipped):"
  python3 -c '
import json, os
for name, step in json.loads(os.environ.get("STEPS") or "{}").items():
    print("  %-10s %s" % (step.get("outcome"), name))'
  echo
  echo "Exit codes:"
  cat exit-codes.txt 2>/dev/null
  echo
  cat build/result.txt build/what-is-inside.txt 2>/dev/null
  echo
  echo "Problems the test saw:"
  cat problems.txt 2>/dev/null || echo "(no list)"
} > status.txt
rm -f reached.txt exit-codes.txt problems.txt

# A page that GitHub shows by itself on the branch.
{
  echo "# Test results, $(uname -m)"
  echo; echo '```'; cat status.txt; echo '```'
  if [ -s build/errors.txt ]; then echo; echo "## Build errors"; echo '```'; head -40 build/errors.txt | cut -c1-400; echo '```'; fi
  if [ -f twitch/summary.txt ]; then echo; echo "## What Twitch got"; echo '```'; cat twitch/summary.txt; echo '```'; fi
  for file in twitch/*.mp4; do [ -f "$file" ] && echo "- [$file]($file)"; done
  for file in twitch/*-what-was-on-air.txt steps.txt; do [ -f "$file" ] && echo "- [$file]($file)"; done
  echo; echo "## Pictures"
  for file in twitch/*.png twitch/*.jpg pictures/*.jpg; do
    [ -f "$file" ] && { echo; echo "**$file**"; echo; echo "![$file]($file)"; }
  done
} > README.md

# GitHub refuses files over 100 MB; ours should all be far smaller.
find . -type f -size +45M -print -delete
du -sh .
cat status.txt

rm -rf .git
git init -q -b "$branch"
git add -A
git -c user.name=impact-test -c user.email=impact-test@users.noreply.github.com commit -q -m "Test results, run $GITHUB_RUN_NUMBER"
header="AUTHORIZATION: basic $(printf 'x-access-token:%s' "$GH_TOKEN" | base64 | tr -d '\n')"
for try in 1 2 3; do
  git -c http.extraheader="$header" -c http.postBuffer=157286400 push -q --force \
    "https://github.com/$GITHUB_REPOSITORY.git" "HEAD:refs/heads/$branch" && { echo "On branch $branch"; exit 0; }
  sleep $((try * 10))
done
echo "::error::The results could not be put on branch $branch"
exit 1
