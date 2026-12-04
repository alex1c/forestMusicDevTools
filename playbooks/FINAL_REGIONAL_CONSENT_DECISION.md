# Final regional consent decision (portfolio baseline)

**Status:** Owner decision recorded **2026-12-03**. Implementation standard: [YANDEX_FIRST_PARTY_CONSENT_IMPLEMENTATION.md](./YANDEX_FIRST_PARTY_CONSENT_IMPLEMENTATION.md) (Phase 9.5).  
**Decisions locked:**

1. AdMob registration is unavailable → **Google UMP excluded**.  
2. No suitable **free production** CMP was found → **stop commercial CMP shopping** ([REGIONAL_CONSENT_WITHOUT_ADMOB.md](./REGIONAL_CONSENT_WITHOUT_ADMOB.md)).  
3. **Yandex first-party consent** is the **portfolio baseline** for all ForestMusic Android apps that ship Yandex Mobile Ads.  
4. Commercial policy unchanged: [ADS_MONETIZATION_POLICY.md](./ADS_MONETIZATION_POLICY.md) — maximize **lawful** advertising availability; restrict only where required; no voluntary global ads kill switch.  
5. Compliance hierarchy: [PLATFORM_COMPLIANCE_AND_BUSINESS_FIRST.md](./PLATFORM_COMPLIANCE_AND_BUSINESS_FIRST.md) — do not invent CMP/UMP/geo restrictions without a binding source.

This document answers the remaining technical questions with **official documentation references** and states the simplest supported architecture.

---

## Q1 — May `getBillingConfigAsync().countryCode` be used only for regulatory consent gating?

**Answer: Yes, when used strictly within Google’s published restrictions.**

Official integrate guide ([Query user's billing configuration](https://developer.android.com/google/play/billing/integrate)):

> `getBillingConfigAsync()` provides the country the user uses for Google Play.
>
> **Note:** Don't store any data that `getBillingConfigAsync()` returns; this data is designed to be used only once and can change at any time. You may not use `getBillingConfigAsync()` data to create or enhance a user profile or to target or track customers for advertising or marketing purposes.

API surface:

- [`BillingClient.getBillingConfigAsync`](https://developer.android.com/reference/com/android/billingclient/api/BillingClient#getBillingConfigAsync(com.android.billingclient.api.GetBillingConfigParams,com.android.billingclient.api.BillingConfigResponseListener))
- [`BillingConfig.getCountryCode()`](https://developer.android.com/reference/com/android/billingclient/api/BillingConfig#getCountryCode()) — ISO-3166-1 alpha-2; “Note: This data can change and should not be cached.”

**Allowed ForestMusic interpretation (compliance ≠ targeting):**

| Use | Allowed? |
|-----|----------|
| Ephemeral session use to decide whether a **mandatory personalization / GDPR-style consent UI** is required | **Yes** (regulatory UX gating) |
| Persist `countryCode` / build a country profile / analytics segment | **No** (violates “don’t store”) |
| Feed country into ad request targeting, bid logic, or marketing audiences | **No** (explicitly forbidden) |
| Infer “user consented” from country alone | **No** |

Do **not** conflate Play Country with advertising targeting. The signal may only gate **whether consent UI is required**, never **what ads to show**.

---

## Q2 — Can this API work in a free app with no in-app purchases?

**Answer: Technically yes — the API does not require SKUs or a purchase flow.**

- `getBillingConfigAsync(GetBillingConfigParams, …)` takes empty/default params; no product ID is required in the official snippet ([Integrate Billing](https://developer.android.com/google/play/billing/integrate)).
- Google Play’s [Payments policy](https://support.google.com/googleplay/android-developer/answer/10281818) requires Play’s billing system when the app **sells** digital goods/services — it does **not** state that `BillingClient` is forbidden in free apps that sell nothing.
- The integrate guide frames Billing Library as the way to **sell** products; that is the primary product narrative, not a published ban on calling `getBillingConfigAsync` without catalog items.

**Caveats (honest):**

- Google does **not** publish a one-line blessing that says “free apps may ship BillingClient solely for consent geography.” Residual Play-review risk is **VERIFY**, not proven-blocked.
- BillingClient needs a successful `startConnection` against Play services; sideload / non-Play installs / RuStore-only builds will typically **fail** → treat as **UNKNOWN** (see architecture).
- Expo/RN apps would need a Billing native module / config plugin on **Play flavors only** — implementation deferred; this doc is research.

---

## Q3 — Is there another official Google Play API for regulatory jurisdiction detection?

**Answer: No dedicated Play “regulatory country / GDPR jurisdiction” API was found besides Play Country via BillingConfig.**

| API | What it returns | Fit for country consent gating |
|-----|-----------------|--------------------------------|
| `getBillingConfigAsync` → `countryCode` | User’s **Play Country** | **Only** documented Play country signal suitable for ephemeral compliance gating under advertising bans |
| [Play Age Signals API](https://developer.android.com/google/play/age-signals/overview) | Age-related signals | **Not** jurisdiction; ToS: may only provide age-appropriate experiences; **may not** use for advertising, marketing, profiling, or analytics |
| Google UMP `requestConsentInfoUpdate` | Consent requirement / form | Geography-aware CMP — **excluded** (AdMob APPLICATION_ID / Privacy & messaging) |
| GPS / custom GeoIP | Physical / IP location | ForestMusic policy: **no GPS**; no custom GeoIP |

---

## Q4 — Limitations when Play account country ≠ user’s actual jurisdiction

**What `countryCode` is:** the country the user uses for **Google Play** (“Play Country”), not GPS location, citizenship, or IP ([Integrate Billing](https://developer.android.com/google/play/billing/integrate); [BillingConfig](https://developer.android.com/reference/com/android/billingclient/api/BillingConfig)).

**Official Play Country change rules** ([How to change your Google Play country](https://support.google.com/googleplay/answer/7431675)):

- Changing Play country requires being in that location and a payment method from that country.  
- At least **90 days** between Play country changes (additional restrictions may apply).  
- Profile updates can take up to **48 hours**.  
- Family group members may be unable to change country.

**Practical mismatches:**

| Situation | Effect on consent gating |
|-----------|--------------------------|
| Traveler with home Play Country | Consent UI follows **account**, not hotel GPS |
| Stale Play Country (≤90-day lock) | May under- or over-require consent UI vs current residence |
| BillingConfig error / Play unavailable | **UNKNOWN** — must not invent EEA or invent consent |
| RuStore / non-Play install | No Play Country → first-party baseline only |

Play Country is a **compliance heuristic**, not proof of GDPR applicability or “affirmative consent.”

---

## Q5 — Does Yandex support ad requests with `setUserConsent(false)`, and what is restricted?

**Answer: Yes — refusal is an official SDK path; ads are not documented as globally forbidden after decline.**

### Official SDK / help

- [GDPR — React Native SDK 8](https://ads.yandex.com/helpcenter/en/dev/react-native/gdpr): pass consent every launch; “you can restrict data collection from users located in the EEA and Switzerland who haven't given their consent”; `MobileAds.setUserConsent(...)`.
- [GDPR — Android SDK 8](https://ads.yandex.com/helpcenter/en/dev/android/gdpr): sample UI includes **Decline** → `userConsent = false`; “Data collected from users in GDPR countries is only processed with the user's consent.” Sample is labeled **not** a step-by-step compliance guide.
- [SDK integration FAQ](https://ads.yandex.com/helpcenter/en/support/faq/sdk-integration): same every-launch + `setUserConsent` requirement.
- [Android quick start](https://ads.yandex.com/helpcenter/en/dev/android/quick-start): configure privacy policies **before** SDK initialize; lack of ad ID may impact revenue (less relevant ads) — not a ban on requests.

### Official Ads privacy policy (processing bases)

[Yandex Ads Privacy Policy](https://yandex.com/legal/international_ads_privacy_policy/en/) §3:

| Purpose | Legal basis |
|---------|-------------|
| Display **personalized** advertisements | **Consent** |
| Display **non personalized** advertisements | **Legitimate interest** |

So Yandex’s own controller policy contemplates serving **non-personalized** ads without personalization consent.

### What the SDK does **not** document

- It does **not** say `setUserConsent(false)` → “never request ads” / “initialize forbidden.”  
- It does **not** guarantee fill after refuse.  
- It does **not** make `false` proof of zero ad-related processing (device/IP may still be used under other bases — see privacy policy purposes such as fraud/security).  
- ForestMusic must still pass an **honest** boolean every cold launch; pending/null → **`false`** (never treat UNKNOWN as consent).

Partner GDPR expectations for publishers: [GDPR Compliance — Yandex Advertising Network](https://yandex.com/support/partner/en/gdpr-yan) (privacy policy notices, consents, DPA) — process/legal, not an ads kill switch.

---

## Recommended architecture (simplest supported; maximize lawful ads)

**Name:** Yandex first-party + optional ephemeral Play Country gating (Play builds only).

```
Cold start (Play flavor)
  → connect BillingClient (if available)
  → getBillingConfigAsync once (do not persist countryCode)
  → map ISO country → consent_ui_required? (EEA/UK/CH/… matrix)
  → if required and no stored personalization answer: show first-party dialog
  → else if RU / unrestricted: monetization notice path (no GDPR wall)
  → if Billing fails / UNKNOWN: do NOT invent EEA; do NOT invent consent;
       use stored answer if any, else setUserConsent(false) and still allow ad requests
  → MobileAds.setUserConsent(honestBoolean) every launch
  → setLocationConsent / location tracking false (ForestMusic default)
  → initialize / request ads (true or false — no ads kill switch)

RuStore / non-Play
  → skip BillingClient
  → first-party STANDARD path only
```

### Rules that must stay hard

1. **Consent boolean** may be stored (user’s choice). **`countryCode` must not.**  
2. Play Country → **UI requirement only**, never ad targeting / profiling / marketing.  
3. **`UNKNOWN` ≠ consent** and **`UNKNOWN` ≠ force-EEA.** Prefer availability; pass `false` until the user answers when a dialog is shown.  
4. `setUserConsent(false)` → keep requesting ads (non-personalized path); do not add a voluntary global disable.  
5. Analytics consent remains **independent** of ads.  
6. No AdMob, no UMP, no further free-CMP research spiral.  
7. Optional TCF only if owner later funds a certified CMP — out of scope.

### Why this is the simplest maximum-lawful path

- Uses Yandex’s **documented** consent API (no paid CMP).  
- Uses Google’s **only** documented Play country signal, within its advertising bans, solely to avoid showing GDPR walls where Play Country says not required — and to show them where it says EEA-class.  
- Avoids GPS and custom GeoIP.  
- Keeps fill path open after refusal per Yandex’s personalized vs non-personalized bases.

---

## Owner / implementation notes (deferred)

- Implementation, Expo Billing module, APK/AAB, and Codex audit are **out of scope** for this research update.  
- Before coding Play Country gating: confirm Expo 57 BillingClient packaging on Play flavor only; confirm Data Safety disclosures if Billing Library is added without IAP.  
- Re-read Billing integrate note and Yandex GDPR pages on each SDK bump.

## Related

- [ADS_MONETIZATION_POLICY.md](./ADS_MONETIZATION_POLICY.md)  
- [REGIONAL_CONSENT_WITHOUT_ADMOB.md](./REGIONAL_CONSENT_WITHOUT_ADMOB.md)  
- [YANDEX_INTERNATIONAL_MONETIZATION.md](./YANDEX_INTERNATIONAL_MONETIZATION.md)  
- [GOOGLE_UMP_YANDEX.md](./GOOGLE_UMP_YANDEX.md) (paused)  
- [YANDEX_ADS_SDK_STANDARD.md](./YANDEX_ADS_SDK_STANDARD.md)
