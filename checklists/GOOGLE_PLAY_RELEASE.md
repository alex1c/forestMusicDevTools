# Google Play release gate — ForestMusic

Follow [Google Play publication playbook](../playbooks/GOOGLE_PLAY_PUBLICATION.md),
[Platform compliance and business-first](../playbooks/PLATFORM_COMPLIANCE_AND_BUSINESS_FIRST.md)
and [Independent review](INDEPENDENT_REVIEW.md). Required before **each app's** first Google Play release, including Hexonica.

## Gate classification (business-first)

Use these labels; do **not** collapse them:

| Label | Use when | Blocks upload? |
|-------|----------|----------------|
| **PASS** | Verified against code/device/docs | No |
| **FAIL** | Confirmed binding requirement failed | **Yes** |
| **NOT VERIFIED** | Check not executed yet | Only if the check is itself mandatory before upload (e.g. signed AAB identity) |
| **OWNER ACTION** | Console paste, signing secrets, business choice | Until owner completes |
| **EXTERNAL RISK** | Residual uncertainty; no confirmed violation | **No** — escalate; owner decides |
| **RECOMMENDED / OPTIONAL** | Non-binding guidance | **No** — adopt only for net business value |

Unresolved external risks and AI “safer” preferences are **not** automatic blockers.
Every proposed mandatory restriction needs an official URL + exact requirement
([PLATFORM_COMPLIANCE_AND_BUSINESS_FIRST.md](../playbooks/PLATFORM_COMPLIANCE_AND_BUSINESS_FIRST.md)).

## 0. Policy/account check — before build and listing

- [ ] Developer account type (personal/organization) recorded.
- [ ] Actual features reviewed against organization-only categories and specialized Play policies (**mandatory** Play Console requirements only — cite current official text).
- [ ] Medical/finance/VPN/government/sensitive cases clarified before committing to launch when features trigger **documented** specialized policies.
- [ ] Target audience, ads/content and country restrictions classified truthfully; do not invent geographic cuts.
- [ ] **POLICY ELIGIBILITY: PASS / NEEDS CLARIFICATION / BLOCKED.** Stop only for unresolved **mandatory** eligibility conflicts.

## 1. Source and configuration

- [ ] Exact Git SHA, branch and clean tracked tree recorded.
- [ ] Independent Codex audit complete for substantial app/game.
- [ ] `APP_STORE=googleplay` and store-specific links/SDKs/consent checked.
- [ ] Package/applicationId, title, versionName/versionCode, target SDK and manifest/permissions verified.
- [ ] Data Safety categories assessed from *this app's* code and all third-party SDKs.
- [ ] Public privacy policy accurately describes collection, sharing, opt-out and deletion workflow.
- [ ] Store listing, screenshots, localization, category, content ratings, ads declarations verified.

## 2. Signed production artifact

- [ ] JKS/secure build settings checked locally; no secret exposure.
- [ ] Google Play App Signing vs upload key chosen with cross-store signing implications understood.
- [ ] Production AAB built, inspected (bundletool if available), signed; SHA256, package, version verified.
- [ ] Typecheck, lint, tests, Android device/AVD QA and consent/ads/offline tests PASS.
- [ ] R8 mapping/proguard diagnostics addressed if applicable.

## 3. Closed testing and submission

- [ ] Track, chosen countries, real tester opt-in method and feedback contact configured.
- [ ] Console testing requirement for this account verified (12 opted-in / 14 continuous days in 2026 BP Diary case; recheck).
- [ ] AAB processed, localized release notes complete, warnings analyzed.
- [ ] Publishing overview reviewed; preview checks complete; submitted for review.
- [ ] Approval, live closed-test opt-in link and actual tester enrollments confirmed (draft != live).
- [ ] Review status and any policy rejection recorded before next action.

## 4. Final proof

- [ ] Release report stored in app repo with evidence and outstanding risks (risks labeled EXTERNAL RISK vs FAIL).
- [ ] No declaration altered to sidestep policy; no fake tester counts; no secrets in Git.
- [ ] No speculative monetization/geography restrictions without evidence template.
- [ ] Verdict: READY / BLOCKED / REVIEW PENDING / REJECTED, with next exact action.
