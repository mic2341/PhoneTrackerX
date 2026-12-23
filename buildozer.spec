
[app]
title = Phone TrackerX
package.name = phonetrackerx
package.domain = org.example
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 0.1

requirements = python3,kivy,phonenumbers,requests

android.permissions = INTERNET
android.api = 35
android.minapi = 23
android.ndk = 25b
android.build_tools_version = 35.0.0
android.skip_update = True
android.private_storage = True
fullscreen = 0
android.archs = arm64-v8a
android.accept_sdk_license = True

p4a.branch = develop
p4a.commit = 9562d1b4f306d0af1e76991c711114010dea4152

[buildozer]
log_level = 2
warn_on_root = 1
