#!/usr/bin/env bash
# Device smoke test (v0.32): installs the APK on a running Android emulator or phone (adb) and checks that the app
# starts, survives rotation and dark mode, leaves on Back from Home, starts again, and logs no crash.
# Screenshots, the accessibility tree and the log go to the output folder for a person to look at.
# Used by CI (tests.yml device job, release.yml before publishing). Run: tests/device/smoke.sh <apk> [output-folder]
set -u
APK=${1:?usage: smoke.sh <apk> [output-folder]}; OUT=${2:-device-shots}; PKG=com.insula.neuroscore
mkdir -p "$OUT"
fail() { echo "::error::Device test: $1"; adb logcat -d > "$OUT/logcat.txt" 2>/dev/null; exit 1; }
alive() { [ -n "$(adb shell pidof $PKG 2>/dev/null | tr -d '\r')" ]; }
shot() { adb exec-out screencap -p > "$OUT/$1.png" 2>/dev/null || true; }
start() { adb shell am start -W -n $PKG/.MainActivity >/dev/null; sleep "${1:-10}"; }

adb wait-for-device
until [ "$(adb shell getprop sys.boot_completed 2>/dev/null | tr -d '\r')" = "1" ]; do sleep 2; done
echo "Android $(adb shell getprop ro.build.version.release | tr -d '\r') (API $(adb shell getprop ro.build.version.sdk | tr -d '\r'))"
adb install -r "$APK" >/dev/null || fail "the APK did not install"
adb logcat -c

start 12
alive || fail "the app is not running after it was started"
shot 01-start
adb shell uiautomator dump /sdcard/ui.xml >/dev/null 2>&1 && adb pull /sdcard/ui.xml "$OUT/ui-start.xml" >/dev/null 2>&1
if grep -q "Calculate" "$OUT/ui-start.xml" 2>/dev/null; then echo "Home screen text found"
else echo "::warning::Home screen text was not found in the accessibility tree; check 01-start.png"; fi

adb shell settings put system accelerometer_rotation 0
adb shell settings put system user_rotation 1; sleep 4
alive || fail "the app stopped when the screen turned to landscape"
shot 02-landscape
adb shell settings put system user_rotation 0; sleep 3

adb shell cmd uimode night yes >/dev/null 2>&1; sleep 4
alive || fail "the app stopped when dark mode was turned on"
shot 03-dark
adb shell cmd uimode night no >/dev/null 2>&1; sleep 3

adb shell input keyevent KEYCODE_BACK; sleep 4
focus=$(adb shell dumpsys window 2>/dev/null | grep -E "mCurrentFocus" | tr -d '\r')
echo "After Back on Home: $focus"
case "$focus" in *"$PKG"*) shot 04-after-back; fail "Back on Home did not leave the app";; esac

start 8
alive || fail "the app did not start again after Back"
shot 05-again

adb logcat -d > "$OUT/logcat.txt"
if grep -E "FATAL EXCEPTION|ANR in $PKG" "$OUT/logcat.txt" | grep -q .; then grep -E -A5 "FATAL EXCEPTION|ANR in $PKG" "$OUT/logcat.txt" | head -40; fail "a crash or freeze was logged"; fi
echo "Device smoke test passed"
