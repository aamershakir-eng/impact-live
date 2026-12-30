#!/bin/bash
# Builds Impact Live for the iPad simulator. Usage: build.sh <results folder>
# Needs: moblin/ (our code, patched), spm/ (Swift packages), DEVELOPER_DIR. Makes: simapp/Moblin.app
set +e -uo pipefail
results=$1
top=$GITHUB_WORKSPACE
machine=$(uname -m)
log=$RUNNER_TEMP/build.log
: > "$log"
mkdir -p "$results/build"
cd "$top/moblin" || exit 1

# Same small fix as in build.yml: one formula in VRMKit is too heavy to check on GitHub's machine.
python3 - "$top/spm/checkouts/VRMKit/Sources/VRMKitRuntime/GLTFAssetReader.swift" <<'EOF'
import os, re, sys
path = sys.argv[1]
text = open(path).read()
new = """let first: SIMD4<Float> = jointMatrices[Int(joints.x)] * position
            let second: SIMD4<Float> = jointMatrices[Int(joints.y)] * position
            let third: SIMD4<Float> = jointMatrices[Int(joints.z)] * position
            let fourth: SIMD4<Float> = jointMatrices[Int(joints.w)] * position
            var rested: SIMD4<Float> = first * weights.x
            rested += second * weights.y
            rested += third * weights.z
            rested += fourth * weights.w
"""
text, count = re.subn(r"let rested = jointMatrices.*?\* weights\.w\n", lambda _: new, text, flags=re.S)
print("VRMKit formula split:", count)
if count:
    os.chmod(path, 0o644)
    open(path, "w").write(text)
EOF
sed -i '' 's/-disable-dynamic-actor-isolation/& -Xfrontend -solver-expression-time-threshold=600/' Config/Base.xcconfig
python3 "$top/ours/test/simulator_fixes.py" "$top/moblin" "$top/spm" "$machine" || exit 1

# The simulator system must be there, for the build (icons) and for the test.
if [[ "$(xcrun simctl list runtimes available)" != *'iOS 26'* ]]; then
  echo "::warning::No iPad simulator on this machine, downloading it"
  xcodebuild -downloadPlatform iOS || true
fi

run_build() {
  # Release, as on the iPad, but not optimized: that makes the build shorter.
  xcodebuild build \
    -IDEBuildingContinueBuildingAfterErrors=YES \
    -project Moblin.xcodeproj \
    -scheme Moblin \
    -configuration Release \
    -sdk iphonesimulator \
    -destination 'generic/platform=iOS Simulator' \
    -derivedDataPath "$RUNNER_TEMP/dd" \
    -clonedSourcePackagesDirPath "$top/spm" \
    -skipPackagePluginValidation \
    -skipMacroValidation \
    ARCHS="$machine" \
    ONLY_ACTIVE_ARCH=NO \
    CODE_SIGNING_ALLOWED=NO \
    CODE_SIGNING_REQUIRED=NO \
    CODE_SIGN_IDENTITY="" \
    SWIFT_OPTIMIZATION_LEVEL=-Onone \
    DEBUG_INFORMATION_FORMAT=dwarf \
    COMPILER_INDEX_STORE_ENABLE=NO \
    "$@" >> "$log" 2>&1 &
  local pid=$! start=$SECONDS shown=0
  while kill -0 "$pid" 2>/dev/null; do
    sleep 5
    if [ $(( (SECONDS - start) / 60 )) -ne "$shown" ]; then
      shown=$(( (SECONDS - start) / 60 ))
      printf '%3s min  %s\n' "$shown" "$(grep -E '^[A-Z][A-Za-z]+ ' "$log" | tail -1 | cut -c1-110)"
    fi
  done
  wait "$pid"
}

run_build
code=$?
if [ $code -ne 0 ] && ! grep -q ': error: ' "$log" && grep -qE 'Killed: 9|signal 9|SIGKILL' "$log"; then
  echo "::warning::The machine ran out of memory. Trying again file by file."
  run_build SWIFT_COMPILATION_MODE=singlefile
  code=$?
fi

short() { sed -e "s#$top/moblin/##g" -e "s#$top/##g" -e "s#$RUNNER_TEMP/##g" | awk '!seen[$0]++'; }
grep -E '(^|: )(fatal )?error: ' "$log" | short | head -300 > "$results/build/errors.txt"
grep -E 'Moblin/Impact/.*: (warning|error): ' "$log" | short > "$results/build/our-files-warnings-and-errors.txt"
grep -A30 -E 'Undefined symbols|ld: ' "$log" | short | head -200 > "$results/build/linker.txt"
echo "Build ended with $code after $((SECONDS / 60)) min" | tee "$results/build/result.txt"
if [ $code -ne 0 ]; then
  grep -v '^$' "$log" | tail -200 | cut -c1-600 | short > "$results/build/last-lines.txt"
  gzip -9 -c "$log" > "$results/build/build-log.txt.gz"
  head -60 "$results/build/errors.txt"
  head -8 "$results/build/errors.txt" | cut -c1-300 | while IFS= read -r line; do echo "::error::$line"; done
  exit 1
fi

app=$RUNNER_TEMP/dd/Build/Products/Release-iphonesimulator/Moblin.app
[ -d "$app" ] || { echo "::error::Moblin.app was not made"; find "$RUNNER_TEMP/dd/Build/Products" -maxdepth 2 | head -40; exit 1; }
rm -rf "$top/simapp"
mkdir -p "$top/simapp"
cp -R "$app" "$top/simapp/"
# Are our web pages inside, put there by the build itself?
bad=0
{
  echo "Files in ImpactWeb.bundle inside the built app:"
  for name in control.html overlay.html scoreboard.html screens.html friend.html Replay-short-in.mp4 Replay-short-out.mp4; do
    file=$app/ImpactWeb.bundle/$name
    if [ -s "$file" ]; then printf '%10s  %s\n' "$(wc -c < "$file" | tr -d ' ')" "$name"; else echo "   MISSING  $name"; bad=1; fi
  done
  echo; lipo -archs "$app/Moblin"
} > "$top/simapp/what-is-inside.txt"
[ $bad = 0 ] || { cat "$top/simapp/what-is-inside.txt"; cp "$top/simapp/what-is-inside.txt" "$results/build/"; echo "::error::ImpactWeb.bundle is not complete in the app"; exit 1; }
