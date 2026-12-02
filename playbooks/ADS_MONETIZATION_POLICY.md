# ForestMusic advertising monetization policy

**Status:** Owner-approved commercial policy (2026-12-02).  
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
- **Google Play:** prefer **Google UMP** to decide whether consent / privacy options are required (see [GOOGLE_UMP_YANDEX.md](./GOOGLE_UMP_YANDEX.md)). Do not build a custom GeoIP / country-detection service for this.
- **RuStore:** keep STANDARD monetization; do not require UMP.
- UMP may ship **without serving AdMob ads**, but an AdMob application id + Privacy & messaging config are required for UMP messages.
- No GPS permissions for jurisdiction.
- No paid third-party CMP (UMP is Google’s free certified CMP SDK).
- Do not use device language / UI locale as proof of jurisdiction.
- Do not bypass mandatory consent or SDK requirements.
- Do not assume `setUserConsent(false)` eliminates regulated data processing; still pass an honest value every cold launch.
- Do not treat UMP `OBTAINED` as unconditional personalization consent — use TCF purpose/vendor signals.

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

- [GOOGLE_UMP_YANDEX.md](./GOOGLE_UMP_YANDEX.md) — UMP + Yandex TCF integration rules.
- [ADS_AND_BOTTOM_LAYOUT.md](./ADS_AND_BOTTOM_LAYOUT.md) — banner geometry.
- [GOOGLE_PLAY_PUBLICATION.md](./GOOGLE_PLAY_PUBLICATION.md) — Play gates, Data Safety.
- [PRIVACY_POLICY_CENTER.md](./PRIVACY_POLICY_CENTER.md) — published privacy pages.
