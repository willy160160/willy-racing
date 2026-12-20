[app]
title = Willy
package.name = willy
package.domain = ug.willygames
source.dir = .
source.include_exts = py,kv,png,jpg,json
version = 1.0.0
requirements = python3,kivy
orientation = portrait
fullscreen = 1

[buildozer]
log_level = 2
warn_on_root = 1

[app]
android.minapi = 23
android.api = 34
android.archs = arm64-v8a, armeabi-v7a
