# Google Play — international ASO workflow

Status: reusable ForestMusic playbook (seeded from Shift Calendar Phase 8, 2026-12-02).  
Verify current Play Console limits before each campaign: [Create and set up your app](https://support.google.com/googleplay/android-developer/answer/9859152).

Use together with [GOOGLE_PLAY_PUBLICATION.md](./GOOGLE_PLAY_PUBLICATION.md) and [GOOGLE_PLAY_VISUAL_ASSETS.md](./GOOGLE_PLAY_VISUAL_ASSETS.md). Do not duplicate visual-asset or account-eligibility gates here.

## 1. Local keyword research

1. List the product’s real features in the default language.
2. For each target locale, collect **verified** phrases from public competitor Play titles/descriptions and from the app’s own UI dictionary.
3. Separate **verified listing language** from **qualitative hypotheses**. Never invent search volumes or difficulty scores.
4. Prefer worker vocabulary over literal translation (e.g. DE `Dienstplan`, FR `planning` / `horaires`, PT-BR `escala` / `plantão`, RU `график смен`).

## 2. Competitor analysis

1. Open 3–5 direct competitors on Play in the target language.
2. Record title patterns, short-description hooks, monetization labels (ads / IAP), and feature claims.
3. Note install bands only as public Play ranges, not as forecasts.
4. Identify claims you **cannot** copy (cloud sync, payroll accuracy, ad-free) if the product does not implement them.

## 3. Metadata localization

Prepare per locale:

- App name ≤ 30
- Short description ≤ 80
- Full description ≤ 4000

Rules:

- Do not merely translate the English listing.
- Put primary intent in the title and first short-description clause.
- Salary / pay language must say **estimate** unless payroll integration is real.
- Disclose that ads or optional analytics may appear when that is true.
- No rankings, “#1”, or unattributed testimonials ([store listing best practices](https://support.google.com/googleplay/android-developer/answer/13393723)).

Store paste-ready files under the app repo, e.g. `release-artifacts/google-play/listing/<locale>/`.

## 4. Character-limit validation

Automate checks for:

- Missing locale folders or empty fields
- Title / short / full over limit (Unicode length)
- Drift from the canonical copy module
- Prohibited claim patterns (ad-free, cloud sync, ranking, guaranteed payroll)

Reference implementation: Shift Calendar `scripts/google-play/validate_listing_metadata.py`.

## 5. Evidence-based marketing claims

Before paste:

1. Map every bullet in the full description to an implemented screen or module.
2. Reject features that are roadmap-only.
3. Keep screenshot captions aligned with the same claims (visual pack playbook).

## 6. Post-launch ASO measurement

After closed test or production:

1. Play Console acquisition: visitors → installers by country and language.
2. Search vs explore mix.
3. D1/D7 retention for organic installs.
4. Dated manual SERP notes for primary keywords (no fake rank trackers required).
5. Change **one** major metadata hypothesis at a time (title **or** short description), using Play listing experiments when available.

## Deliverable checklist per app

- [ ] Research note distinguishing verified vs hypothesis keywords
- [ ] Strategy: default language, category, tags, audience, country tiers
- [ ] Listing files for every supported locale
- [ ] Automated validator green
- [ ] Owner paste guide (local language of the owner is fine)
- [ ] No publication until the publication playbook gates pass
