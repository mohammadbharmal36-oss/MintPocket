<div align="center">

# MintPocket

[![Checks](https://github.com/mohammadbharmal36-oss/MintPocket/actions/workflows/checks.yml/badge.svg)](https://github.com/mohammadbharmal36-oss/MintPocket/actions/workflows/checks.yml) · [Contributing](CONTRIBUTING.md)

**Track spending, money you’ve lent and what you owe.**

[![Download APK](https://img.shields.io/badge/Download_APK-v1.0-08785E?style=for-the-badge&logo=android&logoColor=white)](https://github.com/mohammadbharmal36-oss/MintPocket/raw/refs/heads/main/MintPocket.apk)

Android 8.0+ &nbsp; · &nbsp; Indian rupees (₹) &nbsp; · &nbsp; Works offline &nbsp; · &nbsp; No account

[Install](#install) &nbsp; · &nbsp; [User guide](#using-the-ledger) &nbsp; · &nbsp; [Build from source](#build-a-development-apk) &nbsp; · &nbsp; [Verify download](SHA256SUMS)

</div>

## Inside MintPocket

| Monthly overview | Add an expense | Track repayments |
| :---: | :---: | :---: |
| [![Dashboard showing ₹5,812 spent in December and two outstanding balances](docs/screenshots/overview.png)](docs/screenshots/overview.png) | [![Recording a ₹350 dinner under Food](docs/screenshots/entry.png)](docs/screenshots/entry.png) | [![A ₹600 repayment leaves ₹1,200 outstanding on a textbook loan](docs/screenshots/repayment.png)](docs/screenshots/repayment.png) |

*Tap a screenshot to enlarge it. These are mobile browser captures of the app interface with fictional entries.*

## Install

1. Download the signed APK on your Android phone and open it from Downloads.
2. If prompted, allow installation from the app that opened the file. You can turn this permission off again after installation.
3. Open MintPocket and tap **Add entry**. No account or internet connection is required.

To check the download on Linux, place the APK and SHA256SUMS in the same directory and run `sha256sum -c SHA256SUMS`.

## Using the ledger

| Choose | What to enter | Where it appears |
| --- | --- | --- |
| Expense | Amount, category, date and optional note | Monthly spending and daily chart |
| I lent | Person, amount, date and purpose | Owed to me |
| I owe | Person, amount, date and purpose | I owe |

The month arrows change the spending chart. The loan balances and activity list cover all dates. Search by person, category or note. Tap any entry to edit or delete it.

**Example**  
You lend ₹800 to a friend for books. Open that entry when they return ₹300, enter the payment amount and date, then tap **Record repayment**. The outstanding balance drops to ₹500. Record the remaining ₹500 and the entry appears under **Settled**. You can undo a payment from the entry details. Loans and repayments stay separate from spending.

## Privacy and data loss

The Android app stores ledger entries as JSON in private SharedPreferences. It requests no internet permission and has no cloud sync, export or additional app-level encryption. **Clearing app data or uninstalling MintPocket can permanently erase the ledger.** Keep a separate copy of important records.

## Build a development APK

Use Linux with Bash, Java 21 (including keytool), zip, Android SDK Platform 35, Build Tools 35.0.0 and [Eclipse ECJ 3.33.0](https://repo.maven.apache.org/maven2/org/eclipse/jdt/ecj/3.33.0/ecj-3.33.0.jar). From the repository root, adjust the paths and run

```bash
export ANDROID_HOME="$HOME/Android/Sdk"
export ECJ_JAR="$HOME/Downloads/ecj-3.33.0.jar"
bash build.sh
```

The script compiles Java, packages the assets and vector icon, then signs and verifies `build/MintPocket-dev.apk`. It generates a local development key with a public test password. Never use that key for production. The distributed APK uses a separate private key. Test development builds on a separate device or emulator because Android will reject an update signed by a different key.

## Code and tests

- [Main.java](Main.java) hosts the local WebView, handles Android Back and provides storage access.
- [assets/index.html](assets/index.html) contains the interface, chart and ledger logic. Amounts are stored as integer paise.
- [AndroidManifest.xml](AndroidManifest.xml) defines the launcher, Android compatibility and backup settings.
- [res/drawable/icon.xml](res/drawable/icon.xml) defines the wallet icon.

Run the browser smoke test in a Python virtual environment.

```bash
python -m pip install playwright
python -m playwright install chromium
python smoke.py
```

The test covers all three entry types, reload persistence, partial and full repayment, and chart containment at 320, 360, and 390 pixels for every month length (including leap February). It uses browser local storage and simulates a failed native save to ensure the draft stays open and totals remain unchanged. Android installation and the actual native storage bridge still need device testing.


## Data flow and verification

```mermaid
flowchart TD
Form --> Validation --> Ledger
Ledger --> Bridge[Android JS bridge]
Bridge --> Preferences[Private SharedPreferences]
Ledger --> Browser[Browser test storage]
```

Checks runs browser tests and builds a verified development APK. Download **MintPocket-dev** from a successful Actions run. Each clean runner creates a fresh signing key. Use a disposable emulator with synthetic entries. Uninstalling erases the ledger. For a versioned release, bump both manifest version fields, test upgrades with the original signing key, verify the signature and publish the signed APK with its SHA-256 digest. Never publish the development key.
