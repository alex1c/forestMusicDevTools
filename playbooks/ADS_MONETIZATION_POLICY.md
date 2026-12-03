# ForestMusic advertising monetization policy

**Status:** Owner-approved commercial policy (2026-12-02).  
**2026-12-02 update:** Owner paused Google UMP / AdMob setup. **Yandex Mobile Ads remains the only advertising provider.** International monetization research: [YANDEX_INTERNATIONAL_MONETIZATION.md](./YANDEX_INTERNATIONAL_MONETIZATION.md). UMP plan preserved but not active: [GOOGLE_UMP_YANDEX.md](./GOOGLE_UMP_YANDEX.md).  
**2026-12-03 update:** CMP research without AdMob — [REGIONAL_CONSENT_WITHOUT_ADMOB.md](./REGIONAL_CONSENT_WITHOUT_ADMOB.md). Portfolio default remains Yandex first-party `setUserConsent`; no free production app CMP met the mandatory criteria.  
**2026-12-03 final decision:** [FINAL_REGIONAL_CONSENT_DECISION.md](./FINAL_REGIONAL_CONSENT_DECISION.md) — Yandex first-party baseline locked; stop CMP shopping; optional ephemeral Play Billing `countryCode` only for regulatory consent UI gating (never ads targeting / profiling / persistent country storage).  
**2026-12-03 implementation:** [YANDEX_FIRST_PARTY_CONSENT_IMPLEMENTATION.md](./YANDEX_FIRST_PARTY_CONSENT_IMPLEMENTATION.md) — Phase 9.5 reusable wiring (Shift Calendar reference).  
**Applies to:** all future ForestMusic Android apps (RuStore and Google Play) that ship Yandex Mobile Ads (or equivalent).  
**Companion:** layout rules remain in [ADS_AND_BOTTOM_LAYOUT.md](./ADS_AND_BOTTOM_LAYOUT.md).  
**App-specific plan example:** Shift Calendar `docs/google-play/ADS_AVAILABILITY_FIRST_POLICY_PLAN.md`.

## Commercial principle — availability first

Maximize **lawful** advertising availability. Do **not** add voluntary universal consent-before-ads or a voluntary advertising kill switch.

| Case | Rule |
|------|------|
| Russia | Ads enabled by default. No voluntary ads disable switch. |
| Countries without applicable advertising consent restrictions | Ads enabled by default. No voluntary ads disable switch. |
| UNKNOWN region | Ads enabled by default wherever legally and technically permissible. Do **not** treat UNKNOWN as EEA solely as a precaution. No voluntary ads disable switch. Document any mandatory SDK/legal blockers. |
| Known regulated countries | Apply that jurisdiction’s **mandatory** requirements only. Do not invent extra voluntary restrictions. Preserve contextual / non-personalized advertising after personalization refusal wherever permitted. |
| Analytics | Independent from advertising. Disabling analytics must not disable ads. |

## Technical principles

- Separate **advertising availability**, **personalization consent**, and **analytics consent** in storage, gates, and UI.
- **Advertising provider:** Yandex Mobile Ads only (owner 2026-12-02). No AdMob ad-serving SDK / units unless the owner later reverses this.
- **Google Play consent (current):** do **not** configure AdMob or activate UMP while paused. Use Yandex-documented `setUserConsent` (+ optional future certified CMP). See [YANDEX_INTERNATIONAL_MONETIZATION.md](./YANDEX_INTERNATIONAL_MONETIZATION.md) §5.
- **Google UMP:** architecture preserved for possible future use ([GOOGLE_UMP_YANDEX.md](./GOOGLE_UMP_YANDEX.md)) — **paused**; requires AdMob APPLICATION_ID even without AdMob units.
- **RuStore:** keep STANDARD monetization; do not require UMP.
- No GPS / custom GeoIP for jurisdiction.
- Do not use device language / UI locale as proof of jurisdiction.
- Do not bypass mandatory consent or SDK requirements.
- Do not assume `setUserConsent(false)` eliminates regulated data processing; still pass an honest value every cold launch.
- Do not treat UMP `OBTAINED` as unconditional personalization consent if/when UMP is resumed — use TCF purpose/vendor signals.

## Privacy UI

- Show only controls required by applicable rules and actual processing.
- Do **not** introduce a universal advertising kill switch.
- Where consent or withdrawal is mandatory (e.g. personalization in EEA when jurisdiction is known), use accurate wording and accessible controls.
- Do not label an ads kill switch as “personalization.”

## Yandex SDK notes (verify current docs each release)

- Pass `setUserConsent` on every cold launch before init / first request.
- Official GDPR docs require honest consent for personal-data processing in GDPR countries; they do **not** document “refuse → never initialize / never request ads.”
- Yandex Ads privacy policy distinguishes personalized ads (consent) from non-personalized ads (legitimate interest). Fill after refuse is not guaranteed; demo fill is not production proof.
- Keep location consent denied unless the product intentionally supports location ads (ForestMusic default: denied).

## Implementation discipline

1. Encode the regional matrix in a single policy module with tests.
2. Bump consent **policy version** when UX/legal meaning of controls changes.
3. Re-check Play Data Safety and the live privacy policy before shipping monetization changes.
4. Physical QA: personalization ON/OFF × analytics ON/OFF; confirm analytics never kills ads; confirm no voluntary ads kill switch on UNKNOWN/RU.

## Related playbooks

- [YANDEX_ADS_SDK_STANDARD.md](./YANDEX_ADS_SDK_STANDARD.md) — SDK version baseline + integration shape.
- [YANDEX_WEB_ADS_PRIVACY.md](./YANDEX_WEB_ADS_PRIVACY.md) — web Autoplacement privacy controls vs isolation.
- [WEB_ADS_PRIVACY_CHECKLIST.md](../checklists/WEB_ADS_PRIVACY_CHECKLIST.md) — web route privacy checklist.
- [YANDEX_ADS_PORTFOLIO.md](../inventory/YANDEX_ADS_PORTFOLIO.md) — portfolio version inventory.
- [YANDEX_ADS_SDK_UPGRADE.md](../checklists/YANDEX_ADS_SDK_UPGRADE.md) — per-app upgrade QA.
- [YANDEX_INTERNATIONAL_MONETIZATION.md](./YANDEX_INTERNATIONAL_MONETIZATION.md) — Yandex/Yango international demand research + OPPO VPN plan.
- [FINAL_REGIONAL_CONSENT_DECISION.md](./FINAL_REGIONAL_CONSENT_DECISION.md) — locked baseline + Play Country / `setUserConsent(false)` answers.
- [REGIONAL_CONSENT_WITHOUT_ADMOB.md](./REGIONAL_CONSENT_WITHOUT_ADMOB.md) — CMP alternatives research (closed).
- [GOOGLE_UMP_YANDEX.md](./GOOGLE_UMP_YANDEX.md) — paused UMP + Yandex TCF architecture (preserved).
- [ADS_AND_BOTTOM_LAYOUT.md](./ADS_AND_BOTTOM_LAYOUT.md) — banner geometry.
- [GOOGLE_PLAY_PUBLICATION.md](./GOOGLE_PLAY_PUBLICATION.md) — Play gates, Data Safety.
- [PRIVACY_POLICY_CENTER.md](./PRIVACY_POLICY_CENTER.md) — published privacy pages.
