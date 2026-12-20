# Runs harness-manager-android's Gradle unit-test gate in the current directory.
#
# A task worktree cuts from git and so has no local.properties (gitignored, holds sdk.dir),
# and the driver's gate process has no ANDROID_HOME; the bare gradle command then fails with
# "SDK location not found" (measured 2026-12-20 10:51 in work/qr-pairing-payload-parser).
# The same command with ANDROID_HOME/GRADLE_USER_HOME set is BUILD SUCCESSFUL (exit 0,
# measured 2026-12-20 11:2x in that worktree and in the main checkout, which has local.properties).
$ErrorActionPreference = 'Continue'
$env:ANDROID_HOME = 'D:\android-sdk'
if (-not $env:GRADLE_USER_HOME) { $env:GRADLE_USER_HOME = 'D:\gradle-home' }
& 'D:\gradle\gradle-8.7\bin\gradle.bat' --no-daemon :app:testDebugUnitTest
exit $LASTEXITCODE
