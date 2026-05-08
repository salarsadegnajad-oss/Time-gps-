[app]
title = Android Status
package.name = androidstatus
package.domain = org.example

source.dir = .
source.include_exts = py,kv

version = 1.0

requirements = python3,kivy,pyjnius

orientation = portrait
fullscreen = 0

android.api = 33
android.minapi = 21
android.arch = arm64-v8a

[buildozer]
log_level = 2
warn_on_root = 1
