# Yandex-only international monetization (research)

**Status:** Research baseline + **Phase 9.4 practical verification procedure** (owner VPN on OPPO).  
**Date:** 2026-12-02  
**Owner decision:** Pause Google UMP / AdMob path. **Yandex Mobile Ads remains the only advertising provider.** No separate Yango onboarding.  
**App procedure:** `shiftCalendarRuStore/docs/google-play/PHASE_9_4_INTERNATIONAL_ADS_VERIFICATION.md`  
**Preserved for later:** [GOOGLE_UMP_YANDEX.md](./GOOGLE_UMP_YANDEX.md) (paused; excluded from release config).  
**Commercial policy:** [ADS_MONETIZATION_POLICY.md](./ADS_MONETIZATION_POLICY.md)

## Evidence rules

- Prefer **official** Yandex / Yango docs and partner help.
- Cite **publisher / case** material only when clearly labeled as marketing or third-party experience.
- **Do not invent** country fill rates, eCPM, or revenue forecasts.
- Where public sources lack a country number, mark **NOT PUBLIC / VERIFY** via partner Statistics + physical VPN QA.

---

## 1. Product map (Yandex vs Yango)

| Brand | What public materials say | Implication for ForestMusic |
|-------|---------------------------|-----------------------------|
| **Yandex Advertising Network (YAN) / Yandex Mobile Ads SDK** | Publisher monetization via `ads.yandex.com`, Mobile Ads SDK, Direct + DSP demand; claims monetization in **80+ countries** | **Current stack** (SDK already in apps). Keep using existing partner account + `R-M-…` units unless owner opens a different product. |
| **Yango Ads Ad Network** | Global publisher brand: **100+ countries**; strongest markets named as **USA, Mexico, South Korea, Turkey, CIS, Brazil, Argentina, Asia**; formats include banner + interstitial; USD payouts with **$150 / €100** threshold on Yango FAQ | Appears as **international-facing brand** of the same AdTech family. **Do not assume** existing RU YAN login automatically equals a separate Yango publisher account — **VERIFY** with partner manager before any re-registration. |
| **Easy Monetization / Yango App Monetization** | Managed mediation; Yandex Easy Monetization FAQ: **10% of ad revenue**; can connect other networks; helps with consent forms | **Out of scope** while owner requires **Yandex-only** and **no new advertising SDK**. |

Official / brand sources:

- Yandex Mobile Ads SDK 8 landing (80+ countries): https://yandex.com/inapp/sdk8?lang=en  
- Yandex news — global DSP / US & Turkey targeting (2025-09-29): https://yandex.com/adv/news/what-s-new-in-yandex-mobile-ads-sdk-better-ad-targeting-for-global-users-and-improved-ad-formats  
- Yandex news — US / South Korea reach via bidding (2025-05-12): https://yandex.com/adv/news/fresh-updates-to-yandex-mobile-ads-sdk-for-app-monetization  
- Yango Ad Network: https://yango-ads.com/adnetwork  
- IndieZ / RU–CIS case (marketing): https://ads.yandex/mobile_monetization/success-cases/indiez-global  

---

## 2. Demo fill vs commercial demand (mandatory distinction)

| Signal | Meaning | Paid? |
|--------|---------|-------|
| Demo unit IDs (`demo-banner-yandex`, `demo-interstitial-yandex`, …) | Guaranteed **test creatives** for integration | **No** — official warning to replace before store publish |
| App status **Testing** / **Under moderation** | Units may show **test** ads | **No** remuneration |
| App status **Active** + real `R-M-…` unit IDs | **Commercial** demand path | Yes (viewable impressions per partner payment rules) |

Sources:

- Demo units: https://ads.yandex.com/helpcenter/en/dev/android/demo-blocks  
- App statuses: https://ads.yandex.com/helpcenter/en/monetization/app/status  

**OPPO VPN rule:** Only treat results as commercial evidence when the installed build uses **production `R-M-…` blocks**, the YAN app is **Active**, and Partner Statistics show **served / viewable impressions** for that geo window — not merely that an ad creative appeared.

---

## 3. Formats (banner / interstitial)

- Yandex Mobile Ads SDK documents banner, interstitial, rewarded, native, app open, feed (product docs / SDK 8).
- Yango Ad Network FAQ lists the same major formats including **banner** and **interstitial**.
- ForestMusic already ships banner + interstitial on existing units — **no new block types required** to *probe* international fill; country demand is the unknown.

Fill-rate mechanics (network-wide, not country-specific): partner help states fill rate = served impressions / requests; with **Maximum revenue** CPM, fill can approach **100%**; floors / category blocks / technical errors reduce it.  
https://yandex.com/support/partner/en/efficiency/fill-rate  
https://ads.yandex.com/helpcenter/en/monetization/statistics/metrics  

**Country-level fill / eCPM:** not published as an official per-country table for the markets below → **VERIFY** in Partner Statistics after geo-QA.

Yango FAQ publishes **global Android marketing ranges** (not ForestMusic measured, not per-country): rewarded ~$1.39–$5.43, interstitial ~$1.19–$4.27, banner ~$0.07–$0.15. Treat as **vendor marketing**, not a forecast.

Yandex Sep 2025 news claims average eCPMs **up ~30% across several countries and formats** after DSP work — **aggregate marketing claim**, not a country spreadsheet.

---

## 4. Personalized vs contextual

Yandex Ads international privacy policy (controller: Yandex Europe AG):

| Purpose | Legal basis (policy table) |
|---------|----------------------------|
| Display **personalized** advertisements | **Consent** |
| Display **non-personalized** advertisements | **Legitimate interest** |

Source: https://yandex.com/legal/international_ads_privacy_policy/en/

SDK:

- Pass `setUserConsent` **every cold launch** (GDPR docs).  
  https://ads.yandex.com/helpcenter/en/dev/android/gdpr  
- Optional IAB **TCF v2** via SharedPreferences if a **certified CMP** writes IAB keys.  
  https://ads.yandex.com/helpcenter/en/dev/android/tcf-2-0  

`setUserConsent(false)` is **not** documented as proof of consent-free processing of all ad-related data.

---

## 5. Consent / CMP **without AdMob**

| Option | Free? | AdMob registration? | Certified CMP? | Notes |
|--------|-------|---------------------|----------------|-------|
| Yandex sample GDPR dialog + `setUserConsent` | Yes (sample code) | No | **No** | Official sample; **not** a step-by-step compliance product; Yandex labels it as sample |
| IAB TCF via third-party certified CMP | Usually paid / vendor-dependent | No (unless that CMP is Google UMP) | Yes | Yandex reads IAB keys; does **not** ship the CMP |
| Google UMP | Free SDK | **Yes** (APPLICATION_ID + Privacy & messaging) | Yes (Google CMP) | **Paused** by owner — plan preserved in [GOOGLE_UMP_YANDEX.md](./GOOGLE_UMP_YANDEX.md) |
| Easy Monetization “help create consent form” | Service takes **~10%** revenue | N/A | Unspecified as free CMP SDK | Conflicts with Yandex-only / no-new-SDK posture if it pulls other networks |

**Finding:** Yandex does **not** provide a documented **free, IAB-certified CMP SDK** of its own. Without AdMob/UMP, the documented first-party path is **sample dialog + `setUserConsent`**, plus optional paid/third-party CMP for TCF. Partner GDPR page also asks publishers to update privacy policy, consents, and DPA: https://yandex.com/support/partner/en/gdpr-yan  

**Deep dive (2026-12-03):** consentmanager / iubenda / Usercentrics / Didomi / OSS — none met free production + Expo RN + auto geo + RU-ready + TCF together. Full matrix: [REGIONAL_CONSENT_WITHOUT_ADMOB.md](./REGIONAL_CONSENT_WITHOUT_ADMOB.md).  
**Final decision:** [FINAL_REGIONAL_CONSENT_DECISION.md](./FINAL_REGIONAL_CONSENT_DECISION.md) — first-party baseline locked; optional Play Billing `countryCode` for consent UI only.  

---

## 6. Payments & Russian publisher constraints

Official partner payments overview: https://yandex.com/support/partner/en/payments/

| Partner residence | Typical payout (official table) | Threshold (without VAT, as published) |
|-------------------|----------------------------------|----------------------------------------|
| Russia (self-employed / LE / IE) | RUB bank / SBP | **3000 RUB** |
| Other countries (individuals / LE) | USD or EUR bank (individuals may use Payoneer where eligible) | **$150 or €100** |

- Russian residents are paid in **RUB** under the RU offer; international impressions on an Active RU partner app are still settled under that partner contract (no public “block international traffic for RU publishers” inventory rule found).
- Offer / legal texts treat certain **sanctions / settlement restrictions** as force-majeure class events — **VERIFY** banking/settlement with the partner accountant if cross-border issues appear; do not invent a country denylist.
- Separate payment docs exist for Belarus / Ukraine; new individual partners from Ukraine have been reported as suspended in secondary sources — **not** in the target list below.
- Yango FAQ separately advertises **USD** automatic payouts ($150 / €100) for its Ad Network product — confirm which contract the ForestMusic account actually uses.

**Additional account / block config for international probe**

- Usually **same** Active app + existing banner/interstitial `R-M-…` units; demand is geo-selected server-side.
- Strongly recommended: keep **app-ads.txt** updated so new DSPs can buy (Yandex Sep 2025 news).
- New units only if owner wants geo-split reporting — **not required** to test fill.
- Do **not** create AdMob apps or AdMob units.

---

## 7. Target-market matrix

Legend: **Claimed** = named or covered by official “80+/100+ countries” / strong-market lists.  
**Evidence** = what exists publicly. **Fill / eCPM** = public numeric evidence for that country.

| Market | Advertising availability (public) | Local demand evidence | Banner / interstitial | Fill evidence | eCPM evidence | Personalized / contextual | Regional privacy (high level) | RU publisher restrictions (public) | Payment | Extra Yandex config? |
|--------|-----------------------------------|-----------------------|------------------------|---------------|---------------|---------------------------|-------------------------------|--------------------------------------|---------|----------------------|
| **Russia + CIS** | Core YAN market; Direct-heavy | Strong: Direct scale + IndieZ RU/CIS case | Supported | Network fill docs only; **VERIFY** in RU Statistics | IndieZ marketing: +30% eCPM with Yandex SOV in RU game — **not** transferable | Consent / LI per policy + 152-FZ partner duties | RU personal-data + partner offer | Standard RU payout path | Existing account sufficient |
| **USA** | Explicit Yandex 2025 DSP / reach updates; Yango “strongest” | Marketing + product news | Supported | **NOT PUBLIC** | **NOT PUBLIC** (global Yango ranges only) | Consent for personalized; US state privacy may add opt-out duties — **VERIFY** legal | No public “RU publisher blocked” for US inventory | Via partner contract | Same units; app-ads.txt |
| **Turkey** | Explicit Yandex DSP news; Yango strongest | Marketing | Supported | **NOT PUBLIC** | **NOT PUBLIC** | Local ads / privacy rules — **VERIFY** | None found specific | Via partner contract | Same units |
| **Brazil** | Yango strongest; LATAM named in case demographics | Marketing / case geo list | Supported | **NOT PUBLIC** | **NOT PUBLIC** | **LGPD** consent/notice duties — **VERIFY** | None found specific | Via partner contract | Same units |
| **Indonesia** | Yango “Asia”; case geos; IndieZ manager quote on future promo | Thin marketing | Supported | **NOT PUBLIC** | **NOT PUBLIC** | Local PD rules — **VERIFY** | None found specific | Via partner contract | Same units |
| **UK** | Inside 80+/100+ claim; **not** named as strongest | Thin | Supported | **NOT PUBLIC** | **NOT PUBLIC** | UK GDPR + PECR — consent for personalized; **VERIFY** | None found specific | Via partner contract | Same units |
| **Germany** | Inside 80+/100+; **not** named strongest | Thin | Supported | **NOT PUBLIC** | **NOT PUBLIC** | GDPR + German enforcement culture — **VERIFY** | None found specific | Via partner contract | Same units |
| **France** | Inside 80+/100+ | Thin | Supported | **NOT PUBLIC** | **NOT PUBLIC** | GDPR + CNIL practice — **VERIFY** | None found specific | Via partner contract | Same units |
| **Spain** | Inside 80+/100+ | Thin | Supported | **NOT PUBLIC** | **NOT PUBLIC** | GDPR — **VERIFY** | None found specific | Via partner contract | Same units |
| **Italy** | Inside 80+/100+ | Thin | Supported | **NOT PUBLIC** | **NOT PUBLIC** | GDPR — **VERIFY** | None found specific | Via partner contract | Same units |
| **Poland** | Inside 80+/100+ | Thin | Supported | **NOT PUBLIC** | **NOT PUBLIC** | GDPR — **VERIFY** | None found specific | Via partner contract | Same units |

**Apo dual / “largest network in Eastern & Western Europe…”** claims appear in older Yandex marketing case pages (2021–2022 study citations) — treat as **historical marketing**, not current fill proof.

---

## 8. Recommended **initial** country priorities (monetization only)

Priority is for **measurement order**, not a revenue guarantee.

1. **Russia / CIS** — already the proven demand core; baseline for Statistics comparison.  
2. **USA** — explicitly called out in 2025 Yandex SDK/DSP updates and Yango “strongest markets”.  
3. **Turkey** — same explicit 2025 targeting mention + Yango strongest list.  
4. **Brazil** — Yango strongest + LATAM case presence.  
5. **Indonesia** — named in expansion/marketing; validate whether commercial fill is real vs sparse.  
6. **UK → Germany → Poland → France / Spain / Italy** — GDPR cluster; test **after** stronger-market probes because public demand evidence is thinner and privacy obligations are heavier.

Stop / deprioritize a geo if Partner Statistics show sustained **zero or near-zero served impressions** on production units under VPN (after ruling out demo IDs, CPM floors, category blocks, and SDK errors).

---

## 9. Practical OPPO VPN testing plan (existing Yandex blocks)

**Device:** OPPO physical only (no routine emulator).  
**Build:** Existing QA/production-capable build that already embeds **real** `R-M-…` units (Shift Calendar example family `R-M-20020358-*`). **No rebuild required for this research phase** if such a build is already installed; if only demo IDs are active, results are **not** commercial evidence.  
**No AdMob. No GeoIP feature. No AAB.**

### 9.1 Preconditions checklist

1. YAN app status = **Active**.  
2. Banner + interstitial use **production** unit IDs (not `demo-*-yandex`).  
3. Partner Statistics accessible for the test window.  
4. Note `setUserConsent` value used for each run (true / false).  
5. Airplane ↔ VPN transitions recorded (exit country, VPN provider, protocol).  
6. Prefer **Maximum revenue** (no aggressive CPM floor) while probing fill.

### 9.2 Per-country run (repeat for priority list)

| Step | Action | Pass / fail notes |
|------|--------|-------------------|
| A | Connect VPN exit in target country; force kill app; cold start | Record IP/geo check outside the app if needed |
| B | Open screens with **sticky banner**; wait ≥2s viewable | Creative shown? Error code? |
| C | Trigger **interstitial** (share/launch path per app policy) | Loaded / failed / no-fill |
| D | Capture logcat slice for Yandex ads errors (bounded) | Technical vs no-fill |
| E | Leave VPN on 10–15 min of normal navigation | Avoid click fraud; no artificial click inflation |
| F | In Partner interface, filter Statistics by country if available | Requests, served, viewable, eCPM Served |

### 9.3 Matrix to record (owner spreadsheet)

For each geo: `VPN country | consent true/false | banner result | interstitial result | partner requests | served | viewable | eCPM Served | notes`.

### 9.4 Interpretation guards

- Creative while on **demo** ID → **integration only**.  
- Creative on **Active + R-M** → candidate commercial demand; confirm in Statistics.  
- No-fill → check floors, blocks, SDK errors, VPN quality, then mark geo **weak / unverified**.  
- Analytics off must not be required to test ads (policy: analytics independent).

---

## 10. Owner decisions still open

1. Confirm whether ForestMusic stays on **classic YAN** contract only, or also evaluates **Yango** publisher onboarding (still Yandex-family demand, possibly different payout UX).  
2. Accept **Yandex sample + `setUserConsent`** for GDPR geos vs revisit **paused UMP** later vs paid IAB CMP — **no AdMob for now**.  
3. Approve OPPO VPN measurement order in §8.  
4. Optional: ask Yandex partner manager for **non-public** country pack (fill/eCPM) — do not invent numbers while waiting.

---

## 11. Related docs

- [ADS_MONETIZATION_POLICY.md](./ADS_MONETIZATION_POLICY.md) — availability-first commercial rules (UMP preference **paused**).  
- [GOOGLE_UMP_YANDEX.md](./GOOGLE_UMP_YANDEX.md) — preserved UMP architecture (paused).  
- [ADS_AND_BOTTOM_LAYOUT.md](./ADS_AND_BOTTOM_LAYOUT.md) — banner geometry.  
- Shift Calendar plan (preserved): `shiftCalendarRuStore/docs/google-play/UMP_YANDEX_INTEGRATION_PLAN.md`.
