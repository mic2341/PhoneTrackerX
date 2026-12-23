[app]
title = Phone TrackerX
package.name = phonetrackerx
package.domain = org.example
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 0.1
requirements = python3,kivy,phonenumbers,requests
android.permissions = INTERNET
android.api = 34
android.minapi = 21
android.sdk = 34
android.ndk = 25b
android.private_storage = True
fullscreen = 0
android.archs = arm64-v8a, armeabi-v7a
android.accept_sdk_license = True

# Pin python-for-android to the fixed version
p4a.branch = develop
p4a.commit = 9562d1b4f306d0af1e76991c711114010dea4152

[buildozer]
log_level = 2
warn_on_root = 1
