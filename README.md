# ClickAndPerk Android app

Trusted Web Activity for https://clickandperk.com (package `com.clickandperk.app`).
The app shows the live website full-screen, so website fixes reach app users instantly.

## Automation
* **build.yml** – every push to `main`: checks the website is app-ready, lints, builds a signed AAB/APK, verifies signatures and publishes to Google Play (once the `PLAY_SERVICE_ACCOUNT_JSON` secret exists). Weekly health build too.
* **maintenance.yml** – monthly: moves to the newest stable Android API level, proves it builds + passes lint, then releases. If it fails, nothing changes and an issue is opened.
* **Dependabot + dependency-automerge.yml** – library updates are merged and released only after a full lint + build passes.
* Any failure opens an issue with an AI diagnosis (if `OPENAI_API_KEY` secret is set).

## Secrets
`KEYSTORE_B64`, `KEYSTORE_PASSWORD` (upload key, alias `upload`), `PLAY_SERVICE_ACCOUNT_JSON`, optional `OPENAI_API_KEY`.
Optional repo variables: `PLAY_TRACK` (default `production`), `PLAY_STATUS` (default `completed`).
