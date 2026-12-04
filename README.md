# ForestMusic DevTools

Canonical development playbook, Android physical-device QA, reusable scripts,
bootstrap rules, layout/monetization guidance and release checklists for
ForestMusic Android/RuStore projects.

## Who uses it

- Cursor: **default** implementation, UI, integration, and routine verification.
- Codex: reserved for **major** phase/release audits and genuinely difficult
  technical problems (see [Independent Review](checklists/INDEPENDENT_REVIEW.md)).
- Git checkpoints do **not** automatically require Codex; additional audits
  outside the agreed plan need owner approval; do not repeat completed audits
  without material changes.
- GitHub: source of truth for the project and for this DevTools repository.

## Start a new project

For a project such as `myNewAppRuStore`:

1. Reference this repository: <https://github.com/alex1c/forestMusicDevTools>.
2. Follow [PROJECT_BOOTSTRAP](checklists/PROJECT_BOOTSTRAP.md).
3. Copy [android-device-qa.ps1](scripts/android/android-device-qa.ps1) and
   [android-screenshot.ps1](scripts/android/android-screenshot.ps1) to the
   <project>/scripts/android/, preserving project-root inference or passing
   ProjectPath.
4. Work from [the canonical Playbook](playbooks/FORESTMUSIC_DEV_PLAYBOOK.md).
5. Use [the Android QA guide](playbooks/ANDROID_DEVICE_QA.md) before physical
   device validation.

Projects should record the exact version used, for example:
ForestMusic DevTools: v1.5.8.

## Owner policy (mandatory)

Before proposing compliance restrictions or monetization cuts, agents must follow
[PLATFORM_COMPLIANCE_AND_BUSINESS_FIRST.md](playbooks/PLATFORM_COMPLIANCE_AND_BUSINESS_FIRST.md)
and [AGENTS.md](AGENTS.md).

## Windows PowerShell 5.1 compatibility

Canonical Android helpers are written for **Windows PowerShell 5.1** (Desktop),
the standard ForestMusic QA workstation shell. PowerShell 7 (`pwsh`) is **not**
required and must not be assumed.

Executable `.ps1` helpers under `scripts/` must stay **encoding-safe for PS 5.1**:
prefer ASCII-safe punctuation in script source (plain `-` instead of em/en dashes,
`->` instead of Unicode arrows, ASCII quotes). On many Windows installs,
PowerShell 5.1 loads UTF-8-without-BOM `.ps1` files using a legacy code page; a
single typographic character can turn into mojibake and cascade into
`ParserError` failures before any QA logic runs.

Validate helpers after edits:

```powershell
powershell -NoProfile -File .\scripts\android\validate-ps51-encoding.ps1
```

## Normal Android startup

```powershell
.\scripts\android\android-device-qa.ps1
```

Use `-Build` after native/config/dependency changes and `-Logcat` for a
bounded PID-filtered diagnostic snapshot. Tracked source changes, unexpected
files, or uncertain device/Metro ownership stop with a diagnostic. Recognized
local release artifacts do not block QA. The script never kills an unknown
process.

## RuStore screenshots

Use the canonical screenshot workflow at
playbooks/RUSTORE_SCREENSHOTS.md to capture clean source masters before
production ads, capture device screens without binary redirection, and prepare
reviewed 9:16 assets. The helper only captures the current screen; the
operator chooses and opens the app state.

## Google Play publication (mandatory policy gate)

Before preparing **any** Google Play release (including Hexonica), run the
[Google Play release checklist](checklists/GOOGLE_PLAY_RELEASE.md) and read the
[Google Play publication playbook](playbooks/GOOGLE_PLAY_PUBLICATION.md).
The first BP Diary closed-test AAB passed technical checks but was **rejected**
because its medical declarations required an organization developer account.
Account/category eligibility must therefore be validated **before building**.

## Repository map

- [Playbook](playbooks/FORESTMUSIC_DEV_PLAYBOOK.md): full operational rules.
- [Android QA](playbooks/ANDROID_DEVICE_QA.md): startup layers and fallback
  diagnostics.
- [RuStore screenshots](playbooks/RUSTORE_SCREENSHOTS.md): clean capture,
  binary-safe physical screenshots and final listing asset QA.
- [Ads monetization policy](playbooks/ADS_MONETIZATION_POLICY.md):
  availability-first commercial rules for Yandex ads across ForestMusic apps.
- [Yandex Ads SDK standard](playbooks/YANDEX_ADS_SDK_STANDARD.md):
  portfolio RN 8.7.0 / native 8.7.0 baseline, no forced 8.7.1 override, AI skills note.
- [Yandex Ads SDK upgrade checklist](checklists/YANDEX_ADS_SDK_UPGRADE.md):
  per-app upgrade and QA procedure.
- [Yandex Ads portfolio inventory](inventory/YANDEX_ADS_PORTFOLIO.md):
  read-only version matrix and recommended upgrade order.
- [Yandex web ads privacy](playbooks/YANDEX_WEB_ADS_PRIVACY.md):
  Partner Support 2026-12-03 record; controls vs isolation; route categories.
- [Yandex mobile support clarification 2026-12-04](playbooks/YANDEX_MOBILE_SUPPORT_CLARIFICATION_2026-12-04.md):
  availability ≠ personalization consent; honest `setUserConsent`; no ads kill switch.
- [Android Developer Verification ownership APK](playbooks/ANDROID_DEVELOPER_VERIFICATION_OWNERSHIP_APK.md):
  minimal package-ownership APK procedure for future ForestMusic apps.
- [Web ads privacy checklist](checklists/WEB_ADS_PRIVACY_CHECKLIST.md):
  route classification and Phase 7 gate for sensitive tools.
- [Yandex international monetization](playbooks/YANDEX_INTERNATIONAL_MONETIZATION.md):
  Yandex/Yango demand research, demo vs commercial fill, OPPO VPN plan.
- [Platform compliance and business-first](playbooks/PLATFORM_COMPLIANCE_AND_BUSINESS_FIRST.md):
  owner decision hierarchy; evidence template; EXTERNAL RISK ≠ auto-blocker; ads by default.
- [AGENTS.md](AGENTS.md): mandatory agent entry points for compliance/monetization.
- [Final regional consent decision](playbooks/FINAL_REGIONAL_CONSENT_DECISION.md):
  locked Yandex first-party baseline; Play Billing countryCode Q&A; architecture.
- [Yandex first-party consent implementation](playbooks/YANDEX_FIRST_PARTY_CONSENT_IMPLEMENTATION.md):
  reusable Phase 9.5 wiring standard for ForestMusic apps.
- [Regional consent without AdMob](playbooks/REGIONAL_CONSENT_WITHOUT_ADMOB.md):
  CMP vendor matrix (consentmanager, iubenda, Usercentrics, OSS); closed —
  no further commercial CMP research.
- [Google UMP + Yandex](playbooks/GOOGLE_UMP_YANDEX.md): **paused** /
  preserved UMP+TCF architecture (no AdMob while Yandex-only).
- [Ads and bottom layout](playbooks/ADS_AND_BOTTOM_LAYOUT.md): banner slots,
  safe area and physical layout rules.
- [Project bootstrap](checklists/PROJECT_BOOTSTRAP.md): new-project setup.
- [UX/ads checklist](checklists/UX_ADS_CHECKLIST.md): screen-by-screen review.
- [Android QA checklist](checklists/ANDROID_QA.md): repeatable device QA.
- [RuStore release checklist](checklists/RUSTORE_RELEASE.md): release gate.
- [Google Play publication](playbooks/GOOGLE_PLAY_PUBLICATION.md): policy eligibility, App Signing, Data Safety, closed testing, lessons from rejection.
- [Privacy Policy Center](playbooks/PRIVACY_POLICY_CENTER.md): one ForestMusicLanding deployment for all app privacy policies, EN/RU URLs, app update steps and safe Timeweb release.
- [Google Play release checklist](checklists/GOOGLE_PLAY_RELEASE.md): mandatory preflight and submission gates.
- [Android screenshot helper](scripts/android/android-screenshot.ps1):
  capture the currently visible device screen.
- [PS 5.1 encoding validator](scripts/android/validate-ps51-encoding.ps1):
  ASCII-safe / parser check for executable helpers.
- [React Native/Expo template notes](templates/react-native-expo/README.md).

## Version 1.5.8

See [VERSION](VERSION). Phase 9.8.1 lessons: stale async generations must not
mutate current state (including failure paths); store-native prepare must be
transactional with recoverable exact `package.json` rollback.
[ADS_MONETIZATION_POLICY.md](playbooks/ADS_MONETIZATION_POLICY.md).

## Version 1.5.7

See [VERSION](VERSION). Phase 9.8 release-blocker lessons: advertising
availability ≠ personalization consent; verify native `setUserConsent`
arguments; check Play Billing support deadlines; store-exclusive native
modules via dependency graphs; banner impression dedupe across SDK refresh.
Playbooks: [ADS_MONETIZATION_POLICY.md](playbooks/ADS_MONETIZATION_POLICY.md),
[YANDEX_ADS_SDK_STANDARD.md](playbooks/YANDEX_ADS_SDK_STANDARD.md),
[YANDEX_FIRST_PARTY_CONSENT_IMPLEMENTATION.md](playbooks/YANDEX_FIRST_PARTY_CONSENT_IMPLEMENTATION.md).

## Version 1.5.6

See [VERSION](VERSION). Platform compliance and business-first owner policy:
binding MUST/SHALL only; recommendations evaluated commercially; unresolved
external risks escalate to owner; advertising available by default
([PLATFORM_COMPLIANCE_AND_BUSINESS_FIRST.md](playbooks/PLATFORM_COMPLIANCE_AND_BUSINESS_FIRST.md)).

## Version 1.5.4

See [VERSION](VERSION). Phase 9.5 implementation standard: reusable Yandex
first-party consent + Play Billing country gating pattern for ForestMusic apps
([YANDEX_FIRST_PARTY_CONSENT_IMPLEMENTATION.md](playbooks/YANDEX_FIRST_PARTY_CONSENT_IMPLEMENTATION.md)).

## Version 1.5.3

See [VERSION](VERSION). Final regional consent decision: Yandex first-party
baseline locked; optional ephemeral Play Billing `countryCode` for regulatory
UI gating only (no store/target/profile); `setUserConsent(false)` still allows
ad requests per Yandex personalized vs non-personalized bases; no further CMP
shopping.

## Version 1.5.2

See [VERSION](VERSION). Regional consent without AdMob research: CMP matrix
(consentmanager, iubenda, Usercentrics, Didomi, Scruter/Osano); no free
production app CMP met mandatory criteria; Yandex first-party `setUserConsent`
documented as sufficient for Yandex-only monetization; UMP remains excluded.

## Version 1.5.1

See [VERSION](VERSION). Yandex web ads privacy standard from Partner Support
reply 2026-12-03: no global disableGrab / context-off; URL exclusions and
data-ap-blacklist documented as advertising controls only; route categories;
first-calc sensitive isolation held until Phase 7.

## Version 1.5.0

See [VERSION](VERSION). Portfolio Yandex Mobile Ads audit: SDK standard
(RN 8.7.0 → native 8.7.0; do not force 8.7.1), upgrade checklist, inventory
matrix, recommended wave order. No production app upgrades in this release.

## Version 1.4.0

See [VERSION](VERSION). Research release: Yandex-only international monetization
playbook; Google UMP path paused/preserved; no AdMob while awaiting owner
approval of country priorities and consent approach.

## Version 1.2.0

See [VERSION](VERSION). Minor release: mandatory independent Codex review
checkpoint before RuStore release preparation for substantial apps/games
(persistence, ads, analytics, lifecycle). See
[Independent Review Checkpoint](checklists/INDEPENDENT_REVIEW.md).

## Version 1.1.1

See [VERSION](VERSION). Patch release: Windows PowerShell 5.1 encoding-safe
canonical `.ps1` helpers (remove typographic punctuation that broke PS 5.1
UTF-8-without-BOM parsing), plus an encoding/parser validation script and
explicit PS 5.1 support documentation.

## Version 1.1.0

See [VERSION](VERSION). This release consolidates reusable lessons for
project-aware Metro checks, white-screen diagnosis, binary-safe screenshot
capture, early clean masters and deterministic 9:16 assets, DEV Screenshot QA
Mode, reminder permission/deep-link QA, release permission and AAB audits,
RuStore signing, and local release-artifact handling.
