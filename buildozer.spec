[app]

# Aplikācijas pamatinformācija
title = Gramatu izsekotajs
package.name = booktracker
package.domain = lv.konst.booktracker

# Avota faili
source.dir = .
source.include_exts = py,png,jpg,jpeg,kv,atlas,ttf,json
source.include_patterns = assets/*,kv/*,core/*,screens/*
source.exclude_dirs = tests,bin,venv,build,dist,__pycache__,.buildozer
source.exclude_patterns = license,books.db,*.spec,*.bat,*.zip

# Versija
version = 1.0.0

# Atkarības - SVARĪGI: secība un versijas
# python3, kivy ir obligāti pirmie
# Matplotlib uz Android - ja neizdosies, izmetīsim un izmantosim alternatīvu
requirements = python3,kivy==2.3.0,kivymd==1.1.1,pillow,requests,certifi,urllib3,charset-normalizer,idna,sdl2_ttf==2.0.15

# KivyMD 1.1.1 vietā 1.2.0, jo 1.2.0 dažkārt nesakompilējas Android
# Ja gribi 1.2.0 - mainīt uz: kivymd==1.2.0
# Matplotlib NAV iekļauts - to pievienosim atsevišķi vēlāk

# Orientācija un izskats
orientation = portrait
fullscreen = 0

# Ikona un splash screen
# icon.filename = %(source.dir)s/assets/icon.png
# presplash.filename = %(source.dir)s/assets/presplash.png

# Atļaujas
android.permissions = INTERNET,WRITE_EXTERNAL_STORAGE,READ_EXTERNAL_STORAGE

# Android API versijas
android.api = 33
android.minapi = 21
android.ndk_api = 21

# Arhitektūras - 64-bit ir obligāts Google Play Store
# armeabi-v7a = 32-bit (vecaki tālruņi)
# arm64-v8a = 64-bit (Galaxy S20+, jaunie tālruņi)
android.archs = arm64-v8a, armeabi-v7a

# Ļauj backup
android.allow_backup = True

# Pieņem licences automātiski (vajadzīgs CI vidē)
android.accept_sdk_license = True

# Bootstrap - kā kompilēt
p4a.bootstrap = sdl2

# Kopēšana - paliek noklusējumā
[buildozer]

# Logu līmenis (2 = INFO, kas ir piemērots CI)
log_level = 2

# Brīdinājums uz root - izslēgts CI vidē
warn_on_root = 0
