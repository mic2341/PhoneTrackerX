#!/usr/bin/env bash
set -e

# 1. Create buildozer.spec in your home folder
cat << 'EOF' > ~/buildozer.spec
[app]
title = Phone TrackerX
package.name = phonetrackerx
package.domain = org.example
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 0.1
requirements = python3,kivy
android.permissions = INTERNET
android.api = 34
android.minapi = 21
android.sdk = 34
android.ndk = 25b
android.private_storage = True
fullscreen = 0
android.archs = arm64-v8a, armeabi-v7a
android.accept_sdk_license = True

[buildozer]
log_level = 2
warn_on_root = 1
EOF

# 2. Copy it into your phone's Downloads folder (skips termux-setup-storage since ~/storage already exists)
if [ -d "$HOME/storage/downloads" ]; then
  cp ~/buildozer.spec "$HOME/storage/downloads/buildozer.spec"
  echo "Saved to ~/storage/downloads/buildozer.spec"
elif [ -d "$HOME/storage/shared/Download" ]; then
  cp ~/buildozer.spec "$HOME/storage/shared/Download/buildozer.spec"
  echo "Saved to ~/storage/shared/Download/buildozer.spec"
else
  echo "Downloads folder not found under ~/storage. Your file is still saved at ~/buildozer.spec"
fi

ls -la ~/buildozer.spec
