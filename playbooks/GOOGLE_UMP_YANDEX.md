# Google UMP + Yandex Mobile Ads (ForestMusic) — PRESERVED / PAUSED

**Status:** **PAUSED** by owner (2026-12-02) — Yandex-only international monetization; **do not** register AdMob apps or add Google advertising dependencies.  
**Preserved for possible future use** after owner approval.  
**Active research track:** [YANDEX_INTERNATIONAL_MONETIZATION.md](./YANDEX_INTERNATIONAL_MONETIZATION.md)  
**CMP alternatives without AdMob:** [REGIONAL_CONSENT_WITHOUT_ADMOB.md](./REGIONAL_CONSENT_WITHOUT_ADMOB.md) (research closed)  
**Active portfolio baseline:** [FINAL_REGIONAL_CONSENT_DECISION.md](./FINAL_REGIONAL_CONSENT_DECISION.md)  
**Commercial rules:** [ADS_MONETIZATION_POLICY.md](./ADS_MONETIZATION_POLICY.md)  
**Reference implementation (paused):** Shift Calendar Phase 9.3 code may exist on branch; **do not** continue AdMob owner setup or treat UMP as the live Play policy until re-approved.  
**Owner AdMob steps (RU, unused while paused):** `shiftCalendarRuStore/docs/google-play/ADMOB_UMP_OWNER_GUIDE_RU.md`

## Why this doc still exists

Google UMP remains a viable future path when the owner wants a free IAB-certified CMP. It historically required an **AdMob APPLICATION_ID** + Privacy & messaging even when **not** serving AdMob units — which conflicts with the current **no AdMob** decision.

## Why UMP (when resumed)

Use Google’s User Messaging Platform to decide whether consent / privacy options are required, instead of building a custom country-detection or GeoIP service.

- No GPS.
- No paid third-party CMP (UMP itself is free; AdMob registration was the blocker for this pause).
- No duplicate first-party GDPR dialogs alongside UMP on Play.
- RuStore keeps STANDARD monetization without UMP.

## Official compatibility (unchanged)

- Yandex Mobile Ads SDK 8 reads IAB TCF v2 from SharedPreferences:  
  https://ads.yandex.com/helpcenter/en/dev/android/tcf-2-0  
- Google UMP setup:  
  https://developers.google.com/admob/android/privacy  
- `ConsentStatus`: `UNKNOWN`, `NOT_REQUIRED`, `REQUIRED`, `OBTAINED`  
  (`OBTAINED` = consent obtained; **personalized vs non-personalized undefined**).

## Decision matrix (for future implementation)

| UMP status | Ads availability | `MobileAds.setUserConsent` |
|------------|------------------|----------------------------|
| `NOT_REQUIRED` | Enable ordinary Yandex ads | `true` |
| `REQUIRED` + form outstanding + `canRequestAds` false | Wait for Google form | `false` |
| `OBTAINED` / prior `canRequestAds` | Serve ads | `true` only if TCF purposes + Yandex AC/vendor allow personalization; else `false` while still serving |
| `UNKNOWN` + prior `canRequestAds` | Reuse previous session | From TCF if present; else conservative |
| `UNKNOWN` / UMP unavailable | Maximum lawful SDK-supported fallback: **serve** | `false` — never treat as consent-free proof |

**Never:**

- Interpret `UNKNOWN` as consent.
- Treat `setUserConsent(false)` as proof of consent-free processing.
- Treat `OBTAINED` alone as personalization grant.
- Block all Yandex ads solely because personalization was refused (availability-first).

Analytics remains **independent** of UMP ads consent.

## Minimal reusable shape (when owner re-approves)

1. Expo / Gradle: `com.google.android.ump:user-messaging-platform` + Play-only AdMob app id meta-data.
2. Thin native façade (request update, show form, privacy options, status, `canRequestAds`).
3. JS bootstrap before Yandex `initialize`.
4. Settings entry for `showPrivacyOptionsForm` when required.
5. Tests + physical QA with UMP debug geography; strip debug ids before release.

## Do not (while paused)

- Configure AdMob / Privacy & messaging.
- Invent APPLICATION_IDs.
- Resume UMP as the preferred Play architecture in new apps without owner approval.
- Serve AdMob creatives “to justify” UMP unless product chooses AdMob mediation later.
