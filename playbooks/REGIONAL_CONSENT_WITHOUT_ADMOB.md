# Regional consent without AdMob (research)

**Status:** Research complete — 2026-12-03. **No implementation.**  
**Superseding decision:** [FINAL_REGIONAL_CONSENT_DECISION.md](./FINAL_REGIONAL_CONSENT_DECISION.md) — Yandex first-party baseline locked; **do not** investigate further commercial CMPs.  
**Owner constraint:** AdMob registration unavailable → **Google UMP excluded** from current release.  
**Ads provider:** Yandex Mobile Ads only (`yandex-mobile-ads` **8.7.0**).  
**Commercial policy:** [ADS_MONETIZATION_POLICY.md](./ADS_MONETIZATION_POLICY.md) — maximize **lawful** ad availability; add restrictions only where required; no voluntary global ads kill switch.  
**Related:** [GOOGLE_UMP_YANDEX.md](./GOOGLE_UMP_YANDEX.md) (paused), [YANDEX_ADS_SDK_STANDARD.md](./YANDEX_ADS_SDK_STANDARD.md).

## Selection criteria (mandatory)

| Criterion | Requirement |
|-----------|-------------|
| Available to Russian developers | Signup + payment/legal use must be possible for RU publishers — **VERIFY** per vendor (sanctions/payment rails) |
| Free production tier | Preferred |
| Android / Expo React Native | Native Android SDK and/or maintained RN bridge usable from Expo |
| Automatic regional consent detection | Show mandatory UI only where required (no GPS permission) |
| No AdMob account | Hard requirement |
| Yandex Mobile Ads 8.7.0 | Must work with `setUserConsent` and/or IAB TCF SharedPreferences keys |
| Standard TCF signals | Preferred where a certified CMP is used |
| Consent / withdrawal only where required | Aligns with availability-first policy |
| No unnecessary global ads kill switch | Hard product rule |
| Portfolio reuse | One pattern for all ForestMusic RN apps |

---

## Verdict (short)

**No researched commercial CMP currently meets “free production + Expo/RN apps + auto regional detection + TCF + RU-friendly + no AdMob” simultaneously.**

| Path | Fit for ForestMusic now |
|------|-------------------------|
| **Yandex first-party consent** (`setUserConsent` + own UI) | **Best default** for Yandex-only monetization without AdMob — officially documented by Yandex |
| Paid app CMP (Usercentrics / Didomi / consentmanager Enterprise / iubenda mobile tiers) | Possible later if owner accepts **paid** cost and verifies RU registration/payment |
| Free web CMP tiers | Generally **web pageview** products — **not** a free in-app production CMP |
| Google UMP | **Excluded** (requires AdMob APPLICATION_ID) |
| Immature / niche OSS+hosted (e.g. Scruter) | Interesting; **not** portfolio-standard until maturity, TCF ops, and RU access are verified |

---

## Vendor research

Prices and plan gates change; re-check official pages before purchase. Dates reflect research **2026-12-03**.

### 1) consentmanager (consentmanager.net / by iubenda)

| Topic | Finding |
|-------|---------|
| Free production | **No.** 14-day trial of paid features; then paid |
| Published prices | Starter ~**€23**/mo (100k pageviews); Essential ~**€59**/mo; Enterprise custom |
| TCF | Starter: **no** TCF. Essential+: TCF |
| Android / RN | **inApp SDK only on Enterprise** (Android + iOS). Docs describe Android SDK + RN/Flutter/Unity bridges |
| Regional detection | Geo targeting / jurisdiction features; full multi-jurisdiction pack (incl. RPDL Russia listing) gated to **Enterprise** on feature matrix |
| AdMob | Not required |
| Yandex 8.7.0 | No first-party Yandex certification page found; any IAB-certified CMP that writes standard `IABTCF_*` keys is the Yandex-documented TCF path |
| RU developers | Public signup; **VERIFY** card/legal entity acceptance for RU residents |
| Portfolio | Enterprise custom pricing for many apps — likely costly |

**Fit:** Poor as free path; app SDK locked behind Enterprise.

### 2) iubenda Consent / Cookie Solution

| Topic | Finding |
|-------|---------|
| Free production | **Web-oriented Free** (~5k pageviews, branding, limited languages). **Native mobile app integration not included** on Free |
| Paid (indicative) | Essentials ~€4.99–5.99/mo; Advanced ~€19.99–21.99/mo; Ultimate ~€79.99–89.99/mo (pageview caps; VAT extra) |
| Mobile SDK | Listed on higher plans (comparison: native mobile from **Advanced** / Ultimate depending on matrix — **VERIFY** current comparison table at purchase time) |
| Geo-based consent rules | Not on Free; appears on Advanced+ in comparison tables |
| TCF | IAB-validated CMP (CMP ID **123** in Google CMP lists); TCF on **paid** plans per iubenda marketing |
| AdMob | Not required for iubenda itself |
| Expo / RN | Mobile SDK exists for apps on paid tiers — Expo requires native module / config plugin work |
| RU developers | Claims 200+ countries; **VERIFY** RU signup/payment |

**Fit:** Free tier is **not** an app CMP. Paid mobile possible; not free.

### 3) Usercentrics

| Topic | Finding |
|-------|---------|
| Free (web) | Published web Free (~1 domain / ~1k sessions) — **TCF not on free web tier** (TCF from Pro-class web plans in third-party price summaries) |
| App CMP | Official Apps SDK + **React Native** SDK ([Usercentrics/react-native-sdk](https://github.com/Usercentrics/react-native-sdk/)); account / **quote or trial** — **no published free production app tier** found |
| Regional / frameworks | GDPR, CCPA, LGPD, TCF 2.x supported in product docs; language + geolocation features marketed |
| GPS | Geolocation for CMP rules is typically **IP/network-based** via vendor — still **VERIFY** no ACCESS_FINE_LOCATION requirement in integrated SDK |
| AdMob | Not required |
| Yandex | No dedicated Yandex adapter required if TCF SharedPreferences are written; map choices to `setUserConsent` as well |
| RU developers | **VERIFY** account + invoicing for RU entities |

**Fit:** Strong **technical** RN story; fails **free production** criterion for apps.

### 4) Other alternatives

| Option | Free prod? | RN/Android | TCF | Notes |
|--------|------------|------------|-----|-------|
| **Didomi** | No permanent free CMP | `@didomi/react-native` | Yes (Console config; local JSON disables TCF) | Quote pricing; solid RN docs |
| **Sourcepoint** | No (commercial) | `@sourcepoint/react-native-cmp` | Yes | Enterprise-oriented |
| **Osano** | OSS **web** cookieconsent; hosted free for many **sites** | RN/Android SDKs need **Osano account** + published config | TCF when enabled in config | Mobile ≠ free OSS drop-in |
| **Scruter CMP** | MIT mobile SDKs; hosted CMP in France (CMP ID **528**) | Android + `@scruter/react-native-cmp` | TCF v2.2 claimed | **New / low adoption** — VERIFY reliability, RU access, hosted free limits before portfolio use |
| **Google UMP** | Free SDK | Android | Yes | **Excluded** — AdMob APPLICATION_ID / Privacy & messaging |

---

## Yandex first-party consent — is it enough without a certified CMP?

### What Yandex documents

1. Show a consent dialog for personal-data processing (sample UI in docs — labeled as sample, not a full legal product).  
2. Call `MobileAds.setUserConsent(boolean)` **every cold launch**.  
3. GDPR-country personal data processed only with consent ([RN GDPR](https://ads.yandex.com/helpcenter/en/dev/react-native/gdpr), [Android GDPR](https://ads.yandex.com/helpcenter/en/dev/android/gdpr)).  
4. **Optional:** If a **certified CMP** writes IAB TCF keys to SharedPreferences, Yandex **reads them automatically** ([TCF v2.0](https://ads.yandex.com/helpcenter/en/dev/android/tcf-2-0)). TCF is additive, not a Yandex hard requirement to use `setUserConsent`.

### Sufficiency assessment for ForestMusic

| Need | First-party Yandex path | Certified CMP |
|------|-------------------------|---------------|
| Satisfy Yandex SDK consent API | **Yes** | Yes (plus TCF) |
| No AdMob | **Yes** | Yes (if vendor chosen carefully) |
| Free | **Yes** | Rarely for apps |
| Automatic “show only in EEA/… ” | **No built-in** — must use store heuristics, explicit region config, or a CMP’s IP geo | Typical CMP strength |
| IAB TCF strings for broader ad-tech | **No** | Yes |
| Portfolio reuse | **Yes** (shared ForestMusic consent module pattern) | Yes if one paid account scales |
| Avoid global ads kill switch | **Yes** if UI separates analytics vs ads and keeps availability-first | Configure carefully — many CMPs default to blocking |

**Conclusion:** For **Yandex-only** monetization, Yandex’s documented first-party mechanism is the **supported, AdMob-free, zero-CMP-fee** path. It is **sufficient to drive `setUserConsent`**. It does **not** by itself provide certified regional detection or TCF. Gaps are product/legal process (when to show the dialog, disclosures, withdrawal), not a missing Yandex API.

Align with availability-first:

- **Ru / unrestricted:** monetization notice + `setUserConsent(true)` after ack; no extra GDPR wall.  
- **Known regulated (EEA/UK/CH, etc.):** mandatory personalization consent UI + withdrawal; keep serving contextual/non-personalized paths where lawful — do **not** invent a kill switch.  
- **UNKNOWN without GeoIP/CMP:** do not fake EEA; prefer lawful availability; use first-party answers the product already collects; optional later paid CMP for IP geo + TCF.

---

## Mapping to ForestMusic policy

| Policy rule | Implication |
|-------------|-------------|
| Maximize lawful ads | Prefer first-party Yandex consent over unpaid “refuse → no ads forever” walls |
| Restrictions only where required | Auto geo is nice-to-have via paid CMP; not a reason to block RU/CIS users |
| No GPS | Reject any CMP/SDK that demands location permission for jurisdiction |
| No AdMob / UMP | Stay on first-party or paid non-Google CMP |
| Portfolio reuse | Standardize on ForestMusic consent + `setUserConsent` / location false; optional CMP adapter interface later |

---

## Recommended stance (research — not an implementation order)

1. **Ship / keep** Yandex first-party consent as the **portfolio default** (no AdMob, no paid CMP required).  
2. **Do not** adopt consentmanager / iubenda / Usercentrics / Didomi solely for “free” — their **app + TCF + geo** capabilities are on **paid** tiers.  
3. If the owner later funds a CMP, shortlist for **re-evaluation** (VERIFY RU payment first):  
   - Usercentrics Apps + RN (geo + TCF + RN), or  
   - Didomi RN, or  
   - consentmanager **Enterprise** (only plan with inApp SDK on public matrix), or  
   - iubenda mobile-capable paid plan.  
4. Treat Scruter / experimental OSS as **lab only** until production evidence exists.  
5. Keep UMP docs paused; revisit only if AdMob registration becomes available.

---

## Open owner checks before any paid CMP

1. Can a Russian individual/IE/LLC complete signup and pay this vendor today?  
2. Quote for **N** Android apps (portfolio), not one website.  
3. Confirm Expo 57 / RN 0.86 autolinking and no GPS permission in the AAR.  
4. Confirm Yandex AC vendor **1033** / TCF purposes appear correctly after consent.  
5. Confirm CMP UI can avoid a global “disable all ads” control contrary to ForestMusic policy.

## Sources (primary)

- https://www.consentmanager.net/en/pricing/ · https://www.consentmanager.net/en/features/  
- https://www.iubenda.com/en/pricing/ · https://www.iubenda.com/app/en/pricing_comparison  
- https://docs.usercentrics.com/cmp_in_app_sdk/latest/ · https://github.com/Usercentrics/react-native-sdk/  
- https://developers.didomi.io/cmp/mobile-sdk/react-native  
- https://ads.yandex.com/helpcenter/en/dev/react-native/gdpr  
- https://ads.yandex.com/helpcenter/en/dev/android/tcf-2-0  
- https://github.com/yandexmobile/skills (AI skills — unrelated to free CMP; native integration helper only)
