# Google UMP + Yandex Mobile Ads (ForestMusic)

**Status:** Preferred Play regional consent architecture (implemented in Shift Calendar Phase 9.3).  
**Commercial rules:** [ADS_MONETIZATION_POLICY.md](./ADS_MONETIZATION_POLICY.md)  
**Reference app:** `shiftCalendarRuStore` (`feature/google-play-adaptation`)  
**Owner AdMob steps (RU):** `shiftCalendarRuStore/docs/google-play/ADMOB_UMP_OWNER_GUIDE_RU.md`

## Why UMP

Use Google User Messaging Platform to decide whether consent / privacy options are required — not custom GeoIP, GPS, or a paid CMP.

- No GPS / no custom GeoIP.
- No paid third-party CMP.
- No duplicate first-party GDPR ads dialog on Play (analytics stays first-party).
- RuStore keeps STANDARD monetization **without** UMP.

## Official compatibility

- Yandex Mobile Ads SDK 8 reads IAB TCF v2 from SharedPreferences:  
  https://ads.yandex.com/helpcenter/en/dev/android/tcf-2-0  
- Google UMP: https://developers.google.com/admob/android/privacy  
- `ConsentStatus`: `UNKNOWN` | `NOT_REQUIRED` | `REQUIRED` | `OBTAINED`  
  (`OBTAINED` ≠ unconditional personalization).
- Yandex AC vendor id commonly cited: **1033** (verify live partner list).

## Decision matrix (must implement)

| UMP status | Ads availability | `MobileAds.setUserConsent` |
|------------|------------------|----------------------------|
| `NOT_REQUIRED` | Enable ordinary Yandex ads | `true` |
| `REQUIRED` + form outstanding + `canRequestAds` false | Wait for Google form; do not invent consent | `false` |
| `OBTAINED` / prior `canRequestAds` | Serve ads | `true` only if TCF purposes + Yandex AC/vendor allow personalization; else `false` while still serving |
| `UNKNOWN` + prior `canRequestAds` | Reuse previous session | From TCF if present; else conservative |
| `UNKNOWN` / UMP unavailable | Maximum lawful SDK-supported fallback: **serve** | `false` — never treat as consent-free proof |

**Never:**

- Interpret `UNKNOWN` as consent.
- Treat `setUserConsent(false)` as proof of consent-free processing.
- Treat `OBTAINED` alone as personalization grant.
- Block all ads solely because personalization was refused (availability-first).

Analytics (AppMetrica etc.) remains **independent** of UMP ads consent.

## Reusable implementation shape (preferred)

### 1. Native Expo module (Play-linked)

`modules/google-ump-consent/`

- Dependency: `com.google.android.ump:user-messaging-platform` (standalone).
- **Do not** add Google Mobile Ads ad-serving SDK or AdMob units unless product chooses AdMob mediation later.
- API: `gatherConsent(debugGeography)`, `getConsentSnapshot`, `showPrivacyOptionsForm`, `readTcfSignals`, `resetForDebug`.
- Read IAB keys from default SharedPreferences for diagnostics / `setUserConsent` mapping.

### 2. Config plugin (Play-only)

`plugins/withGoogleUmpPlayOnly.js`

- Writes `com.google.android.gms.ads.APPLICATION_ID` **only** when `storeId === googleplay` **and** owner-supplied id exists.
- Sources: `EXPO_PUBLIC_ADMOB_APPLICATION_ID` or `expo.extra.admobApplicationId`.
- RuStore / missing id → remove meta-data (no invented placeholders).

### 3. JS policy + bootstrap

- Pure mapper: status + TCF → `{ adsAllowed, yandexUserConsent, reason }`.
- Bootstrap **before** Yandex `MobileAds.initialize`.
- Call `setUserConsent` / `setLocationConsent(false)` every cold launch.
- Settings: Google `showPrivacyOptionsForm` when `privacyOptionsRequirement === REQUIRED`.
- Remove first-party ads kill switch on Play when UMP is primary.

### 4. Store isolation

| Flavor | UMP | Ads consent UI |
|--------|-----|----------------|
| Google Play | Yes | Google forms + privacy options; analytics optional first-party |
| RuStore | No | STANDARD monetization notice + `setUserConsent(true)` after ack |

### 5. Locales

Ship privacy-options / “ads managed by Google consent” copy in **all app locales**.

### 6. QA

- Physical device only for routine ads/UMP QA (e.g. OPPO).
- VPN + `EXPO_PUBLIC_UMP_DEBUG_GEOGRAPHY=EEA|NOT_EEA` on **QA** package.
- Strip debug geography / test device ids before store release.
- Cover: all statuses, accept, refuse, withdrawal (analytics + privacy options), network failure, previous-session reuse, analytics independence.

## Owner prerequisites (do not invent)

1. AdMob app registration → real `APPLICATION_ID`.
2. Privacy & messaging GDPR message **Published**.
3. Yandex enabled as advertising partner; verify AC **1033** / live list.
4. Play Console Ads + Data safety declarations updated.

Until `APPLICATION_ID` is set, keep code paths compiling with honest UMP-unavailable fallback.

## Copy into a new ForestMusic Play app

1. Copy `modules/google-ump-consent` + `plugins/withGoogleUmpPlayOnly.js`.
2. Add plugin to `app.json` plugins list.
3. Wire `resolveConsentRequirement(...).usesGoogleUmp` for Play production only.
4. Port `src/privacy/ump/*` mapper + bootstrap; call before ads init.
5. Add i18n keys: `privacy.umpPrivacyOptions`, `privacy.umpAdsManagedHelp`, `privacy.umpAdmobIdMissing`.
6. Follow owner guide for AdMob; never commit invented app ids.
7. Keep RuStore path free of UMP meta-data and native gather.

## Do not

- Serve AdMob creatives only to “justify” UMP.
- Hand-craft fake IAB TC strings.
- Use device language / timezone as jurisdiction.
- Run UMP on RuStore STANDARD builds.
- Add a voluntary Play ads kill switch that contradicts availability-first + UMP.
