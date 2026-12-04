# Yandex first-party consent — implementation standard

**Status:** Portfolio implementation standard — Phase 9.5 (2026-12-03).  
**Baseline research:** [FINAL_REGIONAL_CONSENT_DECISION.md](./FINAL_REGIONAL_CONSENT_DECISION.md) (DevTools v1.5.3 / `179d13e`).  
**Reference app:** Shift Calendar (`shiftCalendarRuStore`) Phase 9.5.

## Locked decisions

- Yandex Mobile Ads only; **no AdMob / UMP / paid CMP / GeoIP / GPS**.
- Ads **availability-first**; personalization consent separate from “show ads”.
- **No global advertising kill switch.**
- `UNKNOWN` ≠ EEA; `UNKNOWN` ≠ affirmative consent.
- `setUserConsent(false)` still allows ad requests; **not** proof of consent-free processing.

## Google Play regional signal

1. Link local Expo module `play-billing-country` **only** on Google Play builds.  
2. Call `BillingClient.getBillingConfigAsync` → `countryCode` (ISO-3166-1 alpha-2).  
3. Keep code in **session RAM only** — never AsyncStorage, logs, analytics, or ad requests.  
4. Map to region → consent UI mode only.  
5. Null / Billing failure → `UNKNOWN`.  
6. **Exclude** Billing module from RuStore by default; include only for Google Play via a **reproducible** prepare/restore script (Shift Calendar: `scripts/prepare-store-native.cjs`). Tracked `package.json` must stay RuStore-safe. Validate with dependency graphs + merged manifests — not manual one-off edits.
7. Pin Play Billing Library to a **supported stable** release (see [deprecation FAQ](https://developer.android.com/google/play/billing/deprecation-faq)); document the publication deadline. Phase 9.8 reference: **8.3.0** (PBL 8 update deadline **2027-08-31**, extension **2027-11-01**).

Official restrictions: [Play Billing integrate](https://developer.android.com/google/play/billing/integrate) — do not store; do not target/track/profile for advertising.

## Policy matrix (summary)

| Signal | Mode | First-run | `setUserConsent` | Ads after refuse |
|--------|------|-----------|------------------|------------------|
| RuStore / Play `RU` | STANDARD | Monetization notice | `true` after ack | N/A (default on) |
| Play EEA/UK/CH | CONSENT_REQUIRED | Personalization + analytics | `true` only if granted | **Yes** (`false` consent) |
| Play `US` | OPT_OUT | Notice; personalization default on | `true` after ack; withdraw → `false` | **Yes** |
| Play OTHER/TR / UNKNOWN | AVAILABILITY_FIRST | Notice; personalization default off | `false` until grant | **Yes** |

## SDK wiring (every cold start)

1. Resolve ephemeral Play Country (Play only).  
2. Resolve regional policy.  
3. Restore durable personalization + analytics purposes (policy version gate).  
4. `setUserConsent(honestBoolean)` then location consent `false` then `initialize` when ads allowed.  
5. Analytics independent.
6. **Never** derive `setUserConsent(true)` from `adsAllowed` alone. Re-apply the authoritative personalization signal after async `initialize` so refusal wins races.
7. QA: assert the native `setUserConsent` argument (mock or QA-only diag). UI appearance is not enough.

## Reuse checklist for new ForestMusic apps

- [ ] Copy / share `play-billing-country` module + Play-only autolink toggle.  
- [ ] Port regional policy engine + consent modal / privacy settings patterns.  
- [ ] Bump `CONSENT_POLICY_VERSION` when UX/legal meaning changes.  
- [ ] Keep Yandex block IDs and placements app-specific; policy reusable.  
- [ ] Document residual Play-review risk for BillingClient without IAP.  
- [ ] Never claim `setUserConsent(false)` = consent-free processing without evidence.

## Related

- [ADS_MONETIZATION_POLICY.md](./ADS_MONETIZATION_POLICY.md)  
- [YANDEX_ADS_SDK_STANDARD.md](./YANDEX_ADS_SDK_STANDARD.md)  
- [REGIONAL_CONSENT_WITHOUT_ADMOB.md](./REGIONAL_CONSENT_WITHOUT_ADMOB.md) (CMP research closed)
