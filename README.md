# PhoneTrackerX Android project

A small dark-themed Android app for **offline phone-number format and numbering-plan checks**.

## Safety and privacy

- No IP tracking or social-engineering link feature.
- No live location tracking.
- No API key is needed. The public-IP lookup sends a request to ipapi.co only after you tap its button.
- Internet access is used only when you tap the public-IP lookup button. The app requests your own current public IP and approximate network-location details from ipapi.co.
- Numbering-plan region/time-zone data is not a person's current location. IP geolocation is approximate and may show an ISP/network location rather than your exact address.
- Carrier labels can be unavailable or outdated.

## Build the APK using GitHub Actions

1. Create a new empty GitHub repository.
2. Upload the contents of this folder to the repository (including `.github/workflows/build-apk.yml`).
3. Open the repository's **Actions** tab.
4. Select **Build PhoneTrackerX APK** and tap **Run workflow** (or push to `main`).
5. When the workflow finishes, open its run and download the `PhoneTrackerX-debug-apk` artifact.
6. Extract the downloaded artifact ZIP on your phone and install the APK. Android may ask you to allow installation from the browser or file manager you used.

## Files

- `main.py` — Kivy app and offline phone-number checks.
- `buildozer.spec` — Android packaging settings.
- `.github/workflows/build-apk.yml` — cloud APK build workflow.

## Local development

Install Python, Kivy and phonenumbers in a supported desktop environment, then run:

```bash
python main.py
```

The project folder is a source project, not an already-built APK. The APK is produced by the GitHub Actions workflow.
