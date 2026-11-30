# Android home-screen widgets

Reference: alex1c/shiftCalendarRuStore, commit 80898e4, docs/google-play/WIDGET_ARCHITECTURE.md. Owner-reported physical acceptance on OPPO Android 16 / ColorOS, 2026-11-30.

## Architecture
- Prefer a local Expo Android module with classic AppWidgetProvider and RemoteViews when a small native-readable snapshot suffices. Persist native integration through autolinking/config plugins; never depend on manual edits to generated android directories.
- Generate snapshots from the existing domain engine, not a duplicate native business algorithm. Native providers render offline without RN or SDK initialization. Minimize snapshot fields and keep them in app-private storage.
- Size the horizon for the UI and offline use. Shift Calendar adopted -45/+400 civil days; reported Jest measurements ~130 KB/60 ms for one profile and ~373 KB/62 ms for three. These are not native-device benchmarks. Show a localized refresh-required state on expiry.
- Refresh on relevant mutations, date/timezone changes and boot where supported; use platform periodic fallback. Never promise exact midnight updates under OEM battery restrictions.
- Coordinate snapshot writes, deletion and stale generation checks with the existing shared wipe gate. Clear instance bindings and visible old data as appropriate; test reset and re-onboarding.
- Widgets are ad-free; no advertising or analytics initialization from providers. Safe package-specific deep links without sensitive parameters. Bind PendingIntent to clickable children as needed (ColorOS RemoteViews clicks may not bubble).
- Audit exported receivers/activities, permissions and backup behavior; do not copy manifest exposure blindly.

## Visual and physical QA
Use explicit high-contrast structural text and neutral surfaces, soft shift chips with contrast-aware foregrounds, readable typography, full labels where width permits, distinct today marker, complete month grid and locale-aware headings. Test launcher resizing, multiple instances/profile binding, language and schedule refresh, process termination, tap navigation, wipe/re-onboarding. Capture actual screenshots; registration in dumpsys alone is not acceptance.
Use standalone QA APK with separate package, preserve production data, record source SHA and artifact hash. Do not wait indefinitely for offline ADB (30-second bounded check). Record PASS/FAIL/NOT RUN per scenario.
Reference implementation uses forced light cream chrome after ColorOS contrast issues; dark appearance is not verified by this acceptance. Final brief confirms language refresh, force-stop, deep links, wipe and re-onboarding; resize and multi-profile binding require explicit evidence review at Checkpoint B.
