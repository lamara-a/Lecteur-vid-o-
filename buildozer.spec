[app]
title = Lecteur Video
package.name = lecteurvideo
package.domain = org.test

source.dir = .
source.include_exts = py,png,jpg,kv,atlas,ttf,mp4
version = 1.0

requirements = python3,kivy==2.3.0,kivymd==1.2.0,pillow,ffpyplayer,ffpyplayer_codecs,android

orientation = portrait
fullscreen = 0

android.permissions = READ_EXTERNAL_STORAGE, READ_MEDIA_VIDEO
android.api = 34
android.minapi = 24
android.archs = arm64-v8a
android.accept_sdk_license = True

[buildozer]
log_level = 2
warn_on_root = 1
