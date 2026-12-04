# Yandex Mobile Ads — owner-applied support clarification (2026-12-04)

**Status:** Documentation only — portfolio binding for ForestMusic Android apps.
**Owner date:** 2026-12-04
**Applies to:** RuStore and Google Play builds that ship Yandex Mobile Ads (Shift Calendar reference).
**Not legal advice.** Official SDK / privacy pages override this note when stricter.

## Purpose

Record the owner-applied clarification for mobile monetization so agents do not
re-invent voluntary ads restrictions or treat a monetization notice as
personalization consent.

Companion baselines (already locked):

- [FINAL_REGIONAL_CONSENT_DECISION.md](./FINAL_REGIONAL_CONSENT_DECISION.md) Q5
- [ADS_MONETIZATION_POLICY.md](./ADS_MONETIZATION_POLICY.md)
- [PLATFORM_COMPLIANCE_AND_BUSINESS_FIRST.md](./PLATFORM_COMPLIANCE_AND_BUSINESS_FIRST.md)
- Official: [GDPR — React Native SDK 8](https://ads.yandex.com/helpcenter/en/dev/react-native/gdpr)
- Official: [Yandex Ads Privacy Policy](https://yandex.com/legal/international_ads_privacy_policy/en/)

## Binding product rules (2026-12-04)

1. **Advertising availability ≠ personalization consent.** A store channel flag,
   monetization notice, or `adsAllowed` must **not** be treated as affirmative
   personalization / interest-based consent where regional mode requires a real
   personalization decision.
2. Pass an **honest** `MobileAds.setUserConsent(boolean)` on every cold launch
   from the personalization decision (`yandexUserConsent`), never from
   “ads may serve”.
3. `setUserConsent(false)` **does not** document a ban on ad requests. Prefer
   continued lawful serving on the non-personalized / legitimate-interest path
   where the regional policy allows; fill is not guaranteed.
4. `setUserConsent(false)` is **not** proof of consent-free / zero SDK processing.
5. **No voluntary global advertising kill switch** in-app.
6. **App analytics consent stays independent** of advertising availability and
   personalization.
7. RuStore remains **STANDARD** (no Play Billing country). Play may use
   ephemeral Billing `countryCode` for consent UI gating only.

## Web vs mobile

The Partner Support reply dated **2026-12-03** in
[YANDEX_WEB_ADS_PRIVACY.md](./YANDEX_WEB_ADS_PRIVACY.md) covers **website**
Autoplacement / context controls. Do **not** copy web Autoplacement mechanics
into the Mobile Ads SDK path. This 2026-12-04 note is the mobile application
clarification layer.

## Agent checklist

- [ ] Never derive `setUserConsent(true)` from `adsAllowed` alone.
- [ ] Verify native consent arguments in QA (mock / QA-only diag).
- [ ] Keep analytics toggle independent.
- [ ] Do not invent AdMob / UMP / paid CMP requirements without a binding source.
