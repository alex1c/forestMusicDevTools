# Yandex Mobile Ads SDK — ForestMusic standard

**Status:** Portfolio standard (docs only) — 2026-12-03.  
**Inventory:** [../inventory/YANDEX_ADS_PORTFOLIO.md](../inventory/YANDEX_ADS_PORTFOLIO.md)  
**Upgrade checklist:** [../checklists/YANDEX_ADS_SDK_UPGRADE.md](../checklists/YANDEX_ADS_SDK_UPGRADE.md)  
**Commercial policy:** [ADS_MONETIZATION_POLICY.md](./ADS_MONETIZATION_POLICY.md)

## Official baseline (verify on every upgrade)

| Layer | Baseline (2026-12-03) | Source |
|-------|----------------------|--------|
| React Native plugin `yandex-mobile-ads` | **8.7.0** | [RN changelog](https://ads.yandex.com/helpcenter/en/dev/react-native/changelog-react-native), [npm](https://www.npmjs.com/package/yandex-mobile-ads) |
| Native Android SDK pulled by RN 8.7.0 | **8.7.0** (`com.yandex.android:mobileads:8.7.0`) | Plugin `android/build.gradle` + RN changelog (“Supported Android … 8.7.0”) |
| Native Android “current” mediation unified build (docs hub) | **8.7.1.0** listed | [SDK hub](https://ads.yandex.com/helpcenter/en/dev/) |
| AppMetrica RN (portfolio) | `@appmetrica/react-native-analytics` **^4.2.0** → resolved **4.2.0** | package.json / node_modules |
| AppMetrica native (via current RN plugin) | `io.appmetrica.analytics:analytics:` **8.4.1** | plugin Android Gradle |

### Compatibility rule (do not override blindly)

1. **ForestMusic RN apps must follow the React Native plugin’s supported native version.**  
   RN **8.7.0** officially supports Android **8.7.0**, not 8.7.1.
2. **Do not force** `com.yandex.android:mobileads:8.7.1` (or mediation `8.7.1.0`) on top of RN 8.7.0 unless Yandex documents that pairing for the RN plugin and a clean prebuild + device QA proves it.
3. When a newer RN plugin ships that supports Android 8.7.1+, bump the **plugin first**; let it resolve native.
4. **No AdMob. No UMP activation. No mediation adapters** in the ForestMusic standard unless the owner explicitly re-opens those tracks.

Android native docs also note: if AppMetrica is used, keep AppMetrica **8.7.0+ within the same major** when integrating current Mobile Ads ([Android quick start](https://ads.yandex.com/helpcenter/en/dev/android/quick-start)). Portfolio today resolves AppMetrica native **8.4.1** via RN 4.2.0 while Shift Calendar already runs ads **8.7.0**. Treat AppMetrica bump as a **VERIFY** item on each upgrade — do not invent a required package version; check the latest `@appmetrica/react-native-analytics` release notes before changing apps.

## Reference implementation

**`shiftCalendarRuStore`** is the SDK integration reference for:

- Expo config plugins: Yandex Maven repo, **manual SDK init** (disable automatic ContentProvider init), blocked permissions.
- JS façade: consent → `setUserConsent` / `setLocationConsent(false)` → `MobileAds.initialize`.
- Sticky banner + interstitial placements; demo vs production unit separation.
- RuStore STANDARD monetization notice path.

**Do not copy** Shift Calendar’s unresolved Google Play international / UMP consent experiments into other apps. Portfolio default is Yandex first-party STANDARD + honest `setUserConsent` ([FINAL_REGIONAL_CONSENT_DECISION.md](./FINAL_REGIONAL_CONSENT_DECISION.md)). UMP stays paused ([GOOGLE_UMP_YANDEX.md](./GOOGLE_UMP_YANDEX.md)).

## Required integration shape (new work / upgrades)

1. **Dependency:** `yandex-mobile-ads@8.7.0` (exact or caret only after lockfile review).  
2. **Maven:** Yandex ads Maven (`ads.maven.yandex.net`) via config plugin.  
3. **Init:** Prefer **manual** init after consent gates (`AUTOMATIC_SDK_INITIALIZATION=false`).  
4. **Every cold start:** `setUserConsent(...)` then `setLocationConsent(false)` then `initialize()` when ads are allowed.  
5. **Formats:** Only formats the product already monetizes — preserve existing `R-M-…` block IDs.  
6. **Demo:** `demo-*-yandex` in `__DEV__` / ordinary QA only; never ship demo IDs in store builds.  
7. **Preserve:** ad unit IDs, placement geometry ([ADS_AND_BOTTOM_LAYOUT.md](./ADS_AND_BOTTOM_LAYOUT.md)), signing, user data / wipe rules.

## Consent & location (portfolio default)

| Setting | Standard |
|---------|----------|
| `setUserConsent` | Pass every launch; null/pending → **false** |
| `setLocationConsent` | Always **false** (ForestMusic zero-location) |
| RuStore | Monetization notice / STANDARD; no UMP |
| Google Play | App-specific; do **not** activate UMP/AdMob from this playbook |
| Analytics | Independent of ads consent |

Official GDPR / TCF:  
https://ads.yandex.com/helpcenter/en/dev/android/gdpr  
https://ads.yandex.com/helpcenter/en/dev/android/tcf-2-0  

## Official AI skills (Cursor / Codex)

Yandex publishes agent skills for Mobile Ads (native Android/iOS oriented):

- Repo: https://github.com/yandexmobile/skills  
- Install in an **app** root: `npx skills add yandexmobile/skills/ads`  
- Update: `npx skills update`  
- Documented for Claude Code, **Cursor**, and **Codex** ([Android quick start — AI-assisted integration](https://ads.yandex.com/helpcenter/en/dev/android/quick-start)).

**Reuse guidance for ForestMusic:**

| Use | Do not use for |
|-----|----------------|
| Remind agents of current native API / 7→8 migration skill text | Silent mass upgrades across the portfolio |
| Draft format wiring when adding a **new** format the product already chose | Adding mediation / AdMob / extra networks |
| Cross-check changelog wording | Replacing ForestMusic consent / wipe / RuStore rules |

Skills insert **demo** units when no block ID is given — always replace with the app’s real `R-M-…` before release. Prefer ForestMusic DevTools + `shiftCalendarRuStore` patterns for RN/Expo; treat Yandex skills as an optional accelerator, not a superseding policy.

## Banner retry & refresh (Phase 9.6)

1. Sticky banners auto-refresh after a successful load — **do not** rebuild the view solely to “refresh.”
2. Failed loads: optional **bounded** remount retry only (e.g. 30/60/120s, max 3). Cancel timers on blur, unmount, background, disposal, or loss of ads eligibility.
3. Wire `onAdImpression` for banner analytics; do not invent impressions from layout mount alone.
4. Interstitial: attach `onAdShown` / `onAdImpression` / `onAdDismissed` / `onAdFailedToShow` **before** `show()`; wait for dismiss/fail — `show()` Promise is **not** dismiss.
5. **Impression dedupe is per loaded creative:** each `onAdLoaded` opens a new impression window; duplicate `onAdImpression` for the same load emits once; SDK refresh → second legitimate impression. Stale generations must not emit.

See [ADS_MONETIZATION_POLICY.md](./ADS_MONETIZATION_POLICY.md) § Phase 9.6 / 9.8.

## Out of scope

- AdMob registration or UMP enablement.  
- Yango separate onboarding.  
- Mediation / multi-network Easy Monetization.  
- Mass dependency upgrades without per-app QA.  
- Changing production apps from this documentation pass alone.
