# Checklist — Yandex Mobile Ads SDK upgrade (per app)

**Use with:** [YANDEX_ADS_SDK_STANDARD.md](../playbooks/YANDEX_ADS_SDK_STANDARD.md), [YANDEX_ADS_PORTFOLIO.md](../inventory/YANDEX_ADS_PORTFOLIO.md)  
**Rule:** One app at a time. No mass upgrades. No AdMob / UMP / mediation. Preserve block IDs, placements, signing, user data.

## 0. Preflight

- [ ] Confirm target: RN plugin **8.7.0** (native **8.7.0** via plugin). Do **not** force native **8.7.1** unless officially paired.
- [ ] Read current [RN changelog](https://ads.yandex.com/helpcenter/en/dev/react-native/changelog-react-native) and [Android quick start](https://ads.yandex.com/helpcenter/en/dev/android/quick-start).
- [ ] Record starting versions (RN plugin, resolved `mobileads`, AppMetrica RN + native).
- [ ] Confirm existing `R-M-…` IDs and placements will not be rewritten.
- [ ] Branch from app’s current release branch; no AAB/publication in the upgrade PR unless owner asks.

## 1. Dependency change

- [ ] Bump `yandex-mobile-ads` to **8.7.0** in `package.json`.
- [ ] `npm install` / lockfile update for **this app only**.
- [ ] Verify `node_modules/yandex-mobile-ads/android/build.gradle` resolves `com.yandex.android:mobileads:8.7.0`.
- [ ] VERIFY AppMetrica: if Yandex docs require analytics ≥8.7.0 for this pairing, plan `@appmetrica/react-native-analytics` bump separately — do not invent versions.
- [ ] Keep ForestMusic Maven plugin / repo wiring; do not add mediation AARs.

## 2. API / init alignment (reference: shiftCalendarRuStore)

- [ ] Ensure **manual** init path if consent gates exist (`withYandexAdsManualInit` or equivalent).
- [ ] Cold start order: `setUserConsent` → `setLocationConsent(false)` → `MobileAds.initialize` when ads allowed.
- [ ] Fix any 8.0+ API breaks (`AdRequest` / banner `adRequest` shape) if the app still uses 7.x-era wrappers (unlikely if already on 8.3–8.5).
- [ ] Do **not** import Shift Calendar UMP / Play-international consent experiments.

## 3. Preserve product surface

- [ ] Banner / interstitial / rewarded / app-open placements unchanged.
- [ ] Production unit IDs unchanged; demo IDs only in DEV/ordinary QA.
- [ ] Bottom layout / safe-area rules unchanged ([ADS_AND_BOTTOM_LAYOUT.md](../playbooks/ADS_AND_BOTTOM_LAYOUT.md)).
- [ ] Signing configs untouched.
- [ ] No wipe / backup / privacy persistence regressions.

## 4. Verification (physical device preferred)

- [ ] Clean Expo prebuild (or native rebuild) after dependency change.
- [ ] Logcat: `Yandex Ads` / `Yandex Mobile Ads … integrated` / `initialized` ([RN quick start testing](https://ads.yandex.com/helpcenter/en/dev/react-native/quick-start)).
- [ ] Banner loads on a normal screen (demo units in DEV OK).
- [ ] Interstitial (if product uses it) loads once via natural trigger — no click fraud / refresh loops.
- [ ] Consent deny → `setUserConsent(false)` still applied; location remains denied.
- [ ] Analytics toggle independent of ads (if app has both).
- [ ] RuStore STANDARD path still shows monetization notice where applicable.
- [ ] Unit/integration tests green for ads/consent modules.

## 5. Optional AI skills assist

- [ ] If using Yandex skills: `npx skills add yandexmobile/skills/ads` in **this** app root only.
- [ ] Review every AI diff; reject mediation/AdMob/demo IDs left in production maps.
- [ ] `npx skills update` before a major migration wave.

## 6. Done criteria

- [ ] Portfolio inventory row updated (versions + date).
- [ ] No store submission unless owner schedules a release.
- [ ] Rollback plan noted (previous plugin version + lockfile).

## Complexity heuristic

| Starting RN plugin | Typical complexity | Notes |
|--------------------|--------------------|-------|
| 8.7.0 already | None / maintenance | Reference: shiftCalendar |
| 8.5.x | **Low** | Same major; bump + rebuild + smoke |
| 8.4.x / 8.3.x | **Low–Medium** | Confirm init/consent wrappers; add manual-init plugin if missing |
| 7.x | **High** | Use official 7→8 migration skill/docs; API renames |
| No ads yet / Unity | **Separate track** | pharmacy (no ads); tapAway (Unity) |
