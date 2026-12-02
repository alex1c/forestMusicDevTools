# Google UMP + Yandex Mobile Ads (ForestMusic)

**Status:** Preferred Play regional consent path (owner 2026-12-02).  
**Docs-only until each app’s integration plan is approved.**  
**Commercial rules:** [ADS_MONETIZATION_POLICY.md](./ADS_MONETIZATION_POLICY.md)  
**Shift Calendar plan:** `shiftCalendarRuStore/docs/google-play/UMP_YANDEX_INTEGRATION_PLAN.md`

## Why UMP

Use Google’s User Messaging Platform to decide whether consent / privacy options are required, instead of building a custom country-detection or GeoIP service.

- No GPS.
- No paid third-party CMP.
- No duplicate first-party GDPR dialogs alongside UMP on Play.
- RuStore keeps STANDARD monetization without UMP.

## Official compatibility

- Yandex Mobile Ads SDK 8 reads IAB TCF v2 from SharedPreferences:  
  https://ads.yandex.com/helpcenter/en/dev/android/tcf-2-0  
- Google UMP setup:  
  https://developers.google.com/admob/android/privacy  
- `ConsentStatus`: `UNKNOWN`, `NOT_REQUIRED`, `REQUIRED`, `OBTAINED`  
  (`OBTAINED` = consent obtained; **personalized vs non-personalized undefined**).

## Rules for ForestMusic apps

1. Call `requestConsentInfoUpdate` every Play cold launch.
2. Use Google’s `loadAndShowConsentFormIfRequired` when forms are required.
3. When status is `NOT_REQUIRED`, enable ordinary Yandex advertising (availability-first).
4. Let UMP write TCF / AC strings; ensure Yandex is included in AdMob Privacy & messaging partners (VERIFY; Yandex bidding docs cite AC vendor **1033**).
5. UMP may be used **without serving AdMob ad units**, but an **AdMob APPLICATION_ID** and Privacy & messaging config are required.
6. Still call Yandex `setUserConsent` every launch. Map it from TCF / `NOT_REQUIRED`; never treat `OBTAINED` alone as personalization grant.
7. When personalization is refused but ads remain lawful, keep serving with `setUserConsent(false)` — do not add a voluntary ads kill switch.
8. Analytics (e.g. AppMetrica) stays independent of UMP ads consent.
9. On UMP failure: prefer previous-session `canRequestAds()`; else availability-first fallback with honest `setUserConsent(false)` when GDPR may apply — no custom GeoIP wall.
10. Gate UMP + AdMob meta-data to the **Google Play** flavor only.

## Minimal reusable shape

1. Expo / Gradle: `com.google.android.ump:user-messaging-platform` + Play-only AdMob app id meta-data.
2. Thin native façade (request update, show form, privacy options, status, `canRequestAds`).
3. JS bootstrap before Yandex `initialize`.
4. Settings entry for `showPrivacyOptionsForm` when required.
5. Tests + physical QA with UMP debug geography (EEA vs not-EEA); strip debug ids before release.

## Do not

- Serve AdMob just to “justify” UMP unless product chooses AdMob mediation later.
- Hand-craft fake IAB TC strings.
- Use device language as jurisdiction.
- Block all Yandex ads solely because personalization was refused.
- Run UMP on RuStore STANDARD builds.
