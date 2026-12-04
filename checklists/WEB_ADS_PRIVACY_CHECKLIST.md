# Checklist — ForestMusic web ads privacy

**Use with:** [YANDEX_WEB_ADS_PRIVACY.md](../playbooks/YANDEX_WEB_ADS_PRIVACY.md)  
**Provider record:** Yandex Partner Support **2026-12-03** (no global `disableGrab`; no global context-off; URL exclusions + `data-ap-blacklist` available; scripts *should not* read inputs / site `localStorage`; no calculator-specific guidance).

## A. Classify the route

- [ ] Assign category: **A** SEO/info · **B** ordinary calculator · **C** personal schedules · **D** financial/salary · **E** medical/sensitive.
- [ ] first-calc.com **C–E / Shift Work–class** routes: keep **existing isolation** until Phase 7 — do not enable YAN/Metrika on those roots from this checklist alone.

## B. Documented controls (not security boundaries)

- [ ] If Autoplacement is used on the host: configure **URL exclusions** for paths that must not get automatic units.
- [ ] Mark interactive widgets / inputs with **`data-ap-blacklist`** where Autoplacement runs on the same document.
- [ ] For **manual** units only: pass `disableGrab` when the render API supports it.
- [ ] Explicitly record: URL exclusions / `data-ap-blacklist` / `disableGrab` are **advertising controls**, **not** a security boundary against same-origin script access.

## C. Consent & disclosure

- [ ] Non-essential advertising tags load only after the product’s consent rules for that market.
- [ ] Privacy policy describes actual script presence; does **not** over-claim that ads cannot access `localStorage`.
- [ ] Analytics remains independently controllable from advertising where the product offers both.

## D. Revenue vs privacy

- [ ] Prefer monetizing **A** (and verified **B**) before opening **C–E**.
- [ ] Do not disable all ads site-wide solely because high-sensitivity routes exist — isolate those routes instead.
- [ ] Do not invent provider guarantees beyond the 2026-12-03 record.

## E. Phase 7 gate (before ads on currently isolated tools)

- [ ] Owner opens Phase 7 investigation.
- [ ] Evaluate manual placements vs isolated ad contexts.
- [ ] Capture and review **real network payloads** on interactive flows (inputs, schedules, salary, medical — must not appear in ad traffic).
- [ ] Decide Autoplacement-on-tools vs controlled-manual-only.
- [ ] Update disclosures; owner GO before enabling flags.

## F. Regression

- [ ] Sensitive isolated layouts still ship **without** Autoplacement / Metrika loaders.
- [ ] Tracked public pages still eligible for monetization where policy allows.
- [ ] No AdMob / UMP / mediation introduced for web as a side effect of this work.
