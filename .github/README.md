# Stock Launcher

A Pixel-style home screen for Android 8 and newer, built on [Lawnchair](https://github.com/LawnchairLauncher/lawnchair) 16 Beta 1.

[ROADMAP.md](../ROADMAP.md) lists what it does already and what comes next.

## Install it

1. On your phone, open the [Releases page](https://github.com/Anujith1998/stock-launcher/releases) and download `StockLauncher.apk`.
2. Open the file. If Android asks, allow your browser to install apps.
3. Go to Settings > Apps > Default apps > Home app and pick Stock Launcher.

Play Protect may offer to scan the app first, because it hasn't seen it before.

From January 2027 Google is [rolling out developer verification](https://developer.android.com/developer-verification) worldwide. Once it reaches your phone, an app from a developer who isn't registered needs Android's "advanced flow" (a one-time setup with a 24-hour wait) or an install over ADB. Hobbyists can register for free and share an app with up to 50 devices.

Every push to `main` builds a new APK and puts it on the Releases page. It installs over the old one and keeps your home screen.

## Change it

| To change | Edit |
| --- | --- |
| The name | `brand/brand.properties`, then run `python3 brand/set_name.py` |
| The icon | `brand/res/drawable/brand_icon_foreground.xml` and `brand_icon_background.xml` |
| The one-color icon for themed icons | `brand/res/drawable/ic_launcher_home_monochrome.xml` |
| Default settings | `brand/res/values/config.xml` |
| Settings screens, search, gestures, suggestions | `lawnchair/src` (Kotlin) |
| Home screen, folders, app drawer, widgets | `src` (mostly Java, from Android itself) |

To build on a computer you need JDK 21 and the Android SDK:

```
git clone --recursive https://github.com/Anujith1998/stock-launcher
cd stock-launcher
./gradlew assembleLawnWithQuickstepGithubDebug
```

## Get a newer Lawnchair

`main` starts from Lawnchair's `v16.0.0-beta1.0` tag. When a newer version comes out:

```
git remote add lawnchair https://github.com/LawnchairLauncher/lawnchair.git
git fetch lawnchair --tags
git merge <the new tag>
git submodule update --init
python3 brand/set_name.py
```

What makes this app different from Lawnchair is in `brand/`, plus one line at the end of `build.gradle` that loads it. That keeps merges simple until you start changing the code itself.

## Before you share the app

**Use a private signing key.** The key in `brand/test.keystore` is public, so anyone can sign an app that Android accepts as an update to this one. Until you replace it, install only the builds from this repo.

1. Make a key and keep a backup. If you lose it, you can't update the app anymore.

   ```
   keytool -genkeypair -keystore key.jks -alias launcher -keyalg RSA -keysize 4096 -validity 10950
   base64 -w0 key.jks
   ```

2. In the repo's Settings > Secrets and variables > Actions, add `KEYSTORE` (the base64 text), `KEYSTORE_PASSWORD`, `KEY_ALIAS` (`launcher`) and `KEY_PASSWORD`.
3. Back up your home screen in the launcher's settings, then uninstall the old build once. Android refuses an update signed with a different key.

**Change the About page.** Its support, donation and privacy links still go to Lawnchair. They are in `lawnchair/src/app/lawnchair/ui/preferences/about`.

## Credits and license

This app is built on [Lawnchair](https://lawnchair.app), which is built on Launcher3 from the Android Open Source Project. Both use the Apache License 2.0, and so does this app. See [LICENSE.txt](../LICENSE.txt).

Stock Launcher is a separate project. Lawnchair and Google don't make or endorse it.

Changed from Lawnchair 16 Beta 1: one line in `build.gradle`. Added: `brand/`, `ROADMAP.md`, `.github/README.md` and `.github/workflows/build.yml`.
