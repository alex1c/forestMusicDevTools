# Expo CNG — release metadata validation

**Status:** ForestMusic reusable standard (Phase 9.6).  
**Problem:** Continuous Native Generation trees may lack `android/` until `expo prebuild`. A single Jest that `readFileSync`s `android/app/build.gradle` throws `ENOENT` and tempts authors to soft-skip — which greenwashes release builds.

## Split validation

| Layer | When | What | Missing artifact |
|-------|------|------|------------------|
| **Source-level** | Always / pre-prebuild | `app.json` / `app.config` name, package, `version`, `versionCode`, icons, developer extras | Fail on wrong values; android/ not required |
| **Generated native** | After prebuild / release CI | `android/app/build.gradle` `versionName` / `versionCode` match Expo | **Must fail** — never skip |

## Rules

1. Do **not** `fs.existsSync` → `it.skip` for release native checks.
2. Regression-test both environments: present gradle (sync assert) and intentionally missing path (expect throw).
3. Store release config validators (`validate:release-config:*`) remain mandatory for each store flavor.
4. Do not auto-modify other application repositories when updating this playbook.

## Reference

Shift Calendar `tests/release/metadata.test.ts` (Phase 9.6).
