
[app]

# APPLICATION
title = NEXUS Study AI
package.name = nexusstudy
package.domain = org.syntaxerror
version = 1.0.0

# SOURCE
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,json,txt
source.exclude_dirs = .github,.buildozer,bin,__pycache__,.git

# DEPENDENCIES
requirements = python3,kivy,charset-normalizer==3.4.0

# DISPLAY
orientation = portrait
fullscreen = 0

# BRANDING
icon.filename = %(source.dir)s/logo.png

# ANDROID
android.api = 35
android.minapi = 24
android.ndk_api = 24
android.archs = arm64-v8a

# SDK CONFIGURATION
android.accept_sdk_license = True
android.skip_update = True

# PYTHON FOR ANDROID
p4a.branch = master

[buildozer]

log_level = 2
warn_on_root = 1
