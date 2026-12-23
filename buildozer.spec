 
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

# Pin python-for-android to a Python 3.11-compatible revision.
# The newer develop revision was selecting Python 3.14 and failed
# while compiling preadv/pwritev for Android.
p4a.branch = develop
p4a.commit = 3762c88c56e3443efb8eba2a02a2604b680240fd

[buildozer]
log_level = 2
warn_on_root = 1
