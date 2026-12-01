# Google Play — visual assets & screenshot automation

Status: requirements verified **2026-12-01** against official Google sources.
Policies change — re-check the URLs below before every new ForestMusic listing.

This playbook complements [GOOGLE_PLAY_PUBLICATION.md](./GOOGLE_PLAY_PUBLICATION.md)
and [RUSTORE_SCREENSHOTS.md](./RUSTORE_SCREENSHOTS.md). Do not duplicate their
release/signing/account gates here.

## Official sources (verify before each release)

| Topic | URL | Notes |
|-------|-----|--------|
| Preview assets (icon, feature graphic, screenshots, captions) | https://support.google.com/googleplay/android-developer/answer/9866151 | Distinguishes **Requirements** (mandatory) vs **Highly recommended** |
| High-res listing icon design | https://developer.android.com/distribute/google-play/resources/icon-design-specifications | Full square; Play applies mask + outer shadow |

Last verification date recorded in this file: **2026-12-01**.

## Listing icon vs launcher icon

- **Launcher / adaptive icon** ships inside the APK/AAB (`mipmap`, adaptive layers).
- **Google Play listing icon** is a separate Console upload: **512×512**, 32-bit PNG
  (alpha allowed), sRGB, ≤ **1024 KB**, **full square background**, **no** pre-applied
  outer corner rounding, **no** external drop shadow, **no** promotional badges/text.
- Google Play dynamically applies ~30% corner radius and drop shadow after upload.
- Do not stretch artwork. If rounded art sits on black/transparent corners and blue
  (or brand) fill cannot be extended cleanly, stop and request a new graphical source.

## Feature graphic (mandatory for store listing)

- Exactly **1024×500**.
- JPEG or **24-bit PNG without alpha**.
- Keep focal content in the center safe area (avoid cutoff zones).
- Highly recommended: avoid pure white/dark-gray full bleeds; no rankings, awards,
  store badges, CTAs like “download now”, or misleading claims.
- Prefer a language-independent composition when one universal graphic is used.
- Do **not** simply enlarge/duplicate the app icon as the only focal element.

## Phone screenshots (mandatory minimum)

- Minimum **2** screenshots to publish; highly recommended ≥ **4** at ≥1080px for
  large promotional formats.
- JPEG or 24-bit PNG **no alpha**; each side 320–3840 px; max side ≤ 2.3× min side;
  ≤ **8 MB** each.
- ForestMusic canonical framed size: **1080×1920** (9:16 portrait).
- Screenshots must show **actual** in-app UI. Taglines ≤ ~20% of image height.
- First three frames should prioritize authentic UI.

## Localization workflow

1. Capture raw UI with the app’s real localization (do not photoshop translated text).
2. Compose framed assets with localized captions from a single design system.
3. Prepare alt text ≤ **140** characters per image.
4. Validate dimensions/mode/size/naming automatically; **visual** review is separate.

## Synthetic demo data

Use a **QA package** with deterministic synthetic schedules:

- Rotating day/night shifts, multiple profiles, common days off, vacation/overtime.
- Realistic salary **estimates** with local currency; never imply payroll accuracy.
- Configured reminders and representative home-screen widgets when capturing those slots.

Preserve the installed production app and its data on shared devices.

## QA overlay exclusion

Remove from publication frames:

- Debug gear / developer overlays / QA badges
- Demo advertising creatives (`[DEMO AD]`, test labels)
- Consent dialogs, keyboards, loading spinners
- Personal information and unrelated system notifications

Do **not** change production ads architecture solely for screenshots. Prefer QA builds
and crop/composition that exclude the banner creatives while keeping honest UI.

## Automation pattern (reusable)

Canonical helpers live in each app repo under `scripts/google-play/` (Shift Calendar
reference) and DevTools `scripts/android/android-screenshot.ps1` for binary-safe capture:

1. Locale selection in-app (QA package).
2. Demo data preparation on device.
3. `screencap` → device file → `adb pull` (never PowerShell redirect of PNG bytes).
4. Localized caption composition → 1080×1920 RGB PNG.
5. `validate_play_assets.py` → `validation-report.json`.
6. Human visual inspection of samples.

## Owner design approval gate

**STOP** after producing:

- Listing icon candidate
- Feature graphic candidate (or exact image-generation brief)
- Three English + three Russian sample framed screenshots (calendar, compare, salary)

Do **not** generate the full localized batch (e.g. 10×8) until the owner approves the
visual design system.
