# Mobile test suite

Appium-based UI tests against the Sauce Labs "My Demo App".

## Prerequisites

- Node.js 20+ and Appium 2.x or 3.x: `npm install -g appium`
- Platform driver:
  - Android: `appium driver install uiautomator2`, Android SDK + a booted emulator (AVD)
  - iOS: `appium driver install xcuitest`, Xcode + a booted Simulator (macOS only)

## Configuration

Base capabilities live in `config/android.caps.json` and `config/ios.caps.json`. Override
device-specific values with environment variables instead of editing the JSON files:

| Env var | Overrides |
|---|---|
| `APPIUM_ANDROID_DEVICE_NAME` | `appium:deviceName` (Android) |
| `APPIUM_ANDROID_PLATFORM_VERSION` | `appium:platformVersion` (Android) |
| `APPIUM_ANDROID_APP_PATH` | `appium:app` (Android) |
| `APPIUM_ANDROID_UDID` | `appium:udid` (Android) |
| `APPIUM_IOS_DEVICE_NAME` | `appium:deviceName` (iOS) |
| `APPIUM_IOS_PLATFORM_VERSION` | `appium:platformVersion` (iOS) |
| `APPIUM_IOS_APP_PATH` | `appium:app` (iOS) |
| `APPIUM_IOS_UDID` | `appium:udid` (iOS) |
| `APPIUM_SERVER_URL` | Appium server URL (default `http://127.0.0.1:4723`) |

## Running

1. Start the Appium server: `appium`
2. Boot the emulator/simulator for your target platform.
3. Download the demo app binary into `mobile/apps/` (gitignored):
   - Android: `mda-<version>-<build>.apk`, e.g. `mobile/apps/mda-2.2.0-25.apk`
   - iOS: unzip `SauceLabs-Demo-App.Simulator.zip` and place the `.app` here, e.g.
     `mobile/apps/SauceLabs-Demo-App.app`
4. Point the app-path env var at the binary and run the suite:

```bash
export APPIUM_ANDROID_APP_PATH="$(pwd)/mobile/apps/mda-2.2.0-25.apk"
uv run pytest mobile -m mobile --platform android

export APPIUM_IOS_APP_PATH="$(pwd)/mobile/apps/SauceLabs-Demo-App.app"
uv run pytest mobile -m mobile --platform ios
```

## Notes

- Locators in `pages/login_page.py` and `pages/catalog_page.py` are placeholders based on
  the published Sauce Labs "My Demo App" accessibility ids. Confirm them against the actual
  app build with Appium Inspector before removing the `in_dev` marker.
- Tests carry `in_dev` until locators are verified against a real Appium session — run
  `uv run pytest mobile -m "not in_dev"` to skip them in a combined `api`+`ui`+`mobile` run.
- CI should run this suite as its own job (emulator/simulator setup), not folded into the
  default `pytest` invocation used for `api`/`ui`. See design doc §9.
