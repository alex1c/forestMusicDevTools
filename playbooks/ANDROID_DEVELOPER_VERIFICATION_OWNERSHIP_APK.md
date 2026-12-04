# Android Developer Verification — package ownership APK

**Status:** Portfolio procedure (documentation only) — 2026-12-04.
**Reference app:** Shift Calendar (`com.calculatorplatform.shiftcalendar`).
**Goal:** Prove Play Console / ADI package ownership without changing production sources.

## What Google asks for

A minimal APK that:

1. Uses the **same applicationId / package** as the production app.
2. Embeds `assets/adi-registration.properties` whose **entire file body** is the
   Console registration token (single line; no invented keys).
3. Is signed with the **same upload / production signing certificate** that
   owns the package (alias must match the expected SHA-256).

Official shape: properties file contains only the token string (see Google’s
ADI sample). Do not invent property keys.

## Safe procedure (ForestMusic)

1. Create a **temporary** minimal Android project **outside** the git worktree
   (for example `D:\petProject\qa-tmp\<app>-adi-ownership`).
2. Set `applicationId` / namespace to the production package.
3. Write `app/src/main/assets/adi-registration.properties` with the Console
   token only (UTF-8, no BOM).
4. Add a trivial exported `MAIN`/`LAUNCHER` activity.
5. Sign `assembleRelease` with the existing production keystore via the app’s
   external signing properties file (never embed passwords in tracked source).
6. Copy the APK to a release-artifacts path such as
   `release-artifacts/google-play/<app>-ownership-verification.apk`.
7. Verify with build-tools:
   - `aapt dump badging` → package name
   - unzip → asset text equals the token
   - `apksigner verify --print-certs` → SHA-256 matches the production upload cert

## Hard rules

- **Do not** create a new keystore or rotate keys for ADI.
- **Do not** commit the Console token, the temp project, or signing secrets.
- **Do not** modify production app source / AAB solely for ADI.
- **Do not** install the ownership APK over a user’s production data without
  explicit owner approval (prefer a throwaway device / emulator).
- **Do not** upload the ownership APK as a store release binary.

## Shift Calendar evidence (example)

| Item | Value |
|------|--------|
| Package | `com.calculatorplatform.shiftcalendar` |
| Alias | `shift-calendar` |
| Cert SHA-256 | `A6:15:C2:0F:A6:1E:4A:70:46:70:3C:FF:E9:9F:E0:E5:86:1E:0D:C9:57:5B:AB:5A:14:06:FB:15:9A:25:F6:93` |
| Output (local) | `release-artifacts/google-play/shiftcalendar-ownership-verification.apk` |
| Temp project | Outside repo under `qa-tmp/` (untracked) |

## Checklist for the next ForestMusic app

- [ ] Token received from Console (real, not placeholder).
- [ ] Temp project outside git.
- [ ] Same package + same production cert.
- [ ] Asset content verified.
- [ ] Cert SHA-256 verified.
- [ ] Token / temp project never committed.
