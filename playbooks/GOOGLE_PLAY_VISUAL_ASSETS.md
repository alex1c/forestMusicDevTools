# Google Play — visual assets & screenshot automation

Status: requirements verified **2026-12-01** against official Google sources.
Proven end-to-end on Shift Calendar Phase 7.2 (Pixel_10 AVD, 10 locales × 8 shots).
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

### Verified technical requirements (2026-12-01)

| Asset | Spec |
|-------|------|
| Listing icon | 512×512, 32-bit PNG (alpha OK), ≤1024 KB, **full square**, no pre-applied outer corner mask, no Play badges/rankings |
| Feature graphic | 1024×500, JPEG or 24-bit PNG **without alpha** |
| Phone screenshots | JPEG or 24-bit PNG **without alpha**; ForestMusic canonical **1080×1920**; taglines ≤ ~20% height; real app UI dominant |
| Content | No misleading claims/rankings/CTAs; no test ads/debug overlays/PII in published frames |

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
- Do **not** stretch, reconstruct, or artificially enhance application UI.

## Capture device profile (proven)

Use a dedicated AVD (reference: **Pixel_10**):

```text
adb shell wm size 1080x1920
adb shell wm density 320
adb shell cmd uimode night no
adb shell settings put system font_scale 1.0
```

Notes from Shift Calendar:

- Physical OPPO / density 480 masters made UI too large and clipped the month grid.
- Density **320** + **1080×1920** kept a complete current-month calendar and readable chrome.
- Always capture from the **QA package**, never production data.

## Localization workflow

1. Switch language **inside the QA app** (do not photoshop translated chrome).
2. Apply locale demo fixtures: profile names, currency code, hourly rate.
   - Set currency **explicitly** in fixtures. Never invent FX conversion or change
     production currency behavior for marketing.
3. Use **natural marketing captions** (not literal machine translations).
4. Compose framed assets with a single design system (caption band + cropped UI).
5. Prepare alt text ≤ **140** characters per image.
6. Validate dimensions/mode/size/naming automatically; **visual** review is separate.

### Recommended 8-slot order

1. Shift calendar (full current month)
2. Today + upcoming work
3. Compare schedules / common days off (complete graphical calendar)
4. Home-screen widgets (real Android widgets)
5. Estimated earnings + night premiums
6. Work statistics
7. Flexible shift patterns / customization
8. Schedule sharing / export

## Synthetic demo data

Use a **QA package** with deterministic synthetic schedules:

- Two profiles with **different** realistic rotations so compare cells are not identical.
- Common days off highlighted in the compare month grid.
- Realistic salary **estimates** with local currency; never imply payroll accuracy.
- Configured home-screen widgets (Small / Compact / Monthly) when capturing that slot.

Preserve the installed production app and its data on shared devices.
Do **not** store personal data or signing credentials in the asset pipeline.

## QA overlay exclusion

Remove from publication frames:

- Debug gear / developer overlays / QA badges
- Demo advertising creatives (`[DEMO AD]`, test labels)
- Consent dialogs, keyboards, loading spinners
- Personal information and unrelated system notifications

Do **not** change production ads architecture solely for screenshots. Prefer QA builds
and crop/composition that exclude the banner creatives while keeping honest UI.

Reference crop (1080×1920 AVD with bottom demo banner): cut status bar ~72px top and
~420px bottom before fitting UI under the caption band.

## Caption composition (proven)

- Light store theme; brand blue caption band (~11–13% height; reference **220px** on 1920).
- Small gap under the band (reference **12px**) — avoid a large empty void above the UI.
- Top-align the scaled UI under the band; never stretch aspect.
- Auto-shrink long DE/FR/PT/PL captions to stay within two lines.
- Output 24-bit RGB PNG, no alpha.

## Widgets

- Place real launcher widgets from the QA app (Pixel/Nexus picker → Browse/`Обзор` →
  app row → expand → long-press preview → drop).
- Widget size labels may be stacked vertically (`Shift — Today` / `Upcoming` / `Month`).
- Prefer a home page that shows **Compact + Monthly** together for the widgets slot.
- Widget chrome strings may stay English if the module has only `values/strings.xml`;
  still show live schedule data from the QA snapshot.

## Automation pattern (reusable)

Canonical helpers live in each app repo under `scripts/google-play/` (Shift Calendar
reference) and DevTools `scripts/android/android-screenshot.ps1` for binary-safe capture:

| Script / artifact | Role |
|-------------------|------|
| `captions.json` | Localized marketing captions + slot order |
| `locale-fixtures.json` | Per-locale names, language label, currency, rate |
| `ui-labels.json` / `build_ui_labels.py` | In-app chrome strings for automation |
| `place_widgets.py` | Best-effort launcher widget placement |
| `capture_play_batch.py` | Locale setup + slot navigation + screencap |
| `compose_play_screenshots.py` | Caption band + ad crop → 1080×1920 RGB |
| `contact_sheets.py` | Per-locale sheets + overall `INDEX.png` |
| `validate_play_assets.py` | Icon / FG / screenshot technical checks |
| `prepare_play_icon.py` / `prepare_feature_graphic.py` | Listing masters |

Stable capture notes:

1. Force-stop + start the QA app before each navigation root to clear pushed screens.
2. Click bottom tabs by **bottom-most** text/content-desc (Calendar has its own “Today”).
3. `screencap` via uiautomator2 or `adb` device file → pull (never PowerShell byte redirect).
4. Compose → validate → contact sheets → **visual** inspection of all frames.

## Contact sheets & visual inspection checklist

Generate `contact-sheets/<locale>.png` plus `contact-sheets/INDEX.png`.

Visually check every frame (automation alone is insufficient):

- [ ] Caption not truncated; glyphs present (especially DE/FR/PT-BR/PL)
- [ ] No mixed-language chrome (except unavoidable system/widget edge cases)
- [ ] No demo ads, debug overlays, or PII
- [ ] Full current-month calendar where required
- [ ] Compare: graphical month + highlighted common offs
- [ ] Salary: estimate, paid hours, premium breakdown
- [ ] Widgets: real working launcher widgets
- [ ] App UI remains the dominant area; no stretched UI
- [ ] Icon 512 square fill; feature graphic 1024×500 RGB

## Owner design approval gate

**STOP** after producing samples of:

- Listing icon candidate
- Feature graphic candidate
- Representative framed screenshots in the approved design system

Do **not** generate the full localized batch until the owner approves the visual design
system (theme, caption band, icon, feature graphic, AVD geometry).

After approval, run the full locale batch without further intermediate design gates
unless the owner reopens the design.

## Out of scope for this playbook

- Production advertising activation
- RuStore production behavior changes
- AAB release builds / Play Console upload
- Storing secrets, keystores, or personal data in the repo
