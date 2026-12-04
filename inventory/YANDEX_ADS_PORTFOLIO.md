# ForestMusic — Yandex Ads / AppMetrica portfolio inventory

**Audit date:** 2026-12-03  
**Method:** Read-only scan of local `D:\petProject\*RuStore*` (+ template). Versions from `package.json` and installed `node_modules` Gradle pins where present.  
**Standard:** [../playbooks/YANDEX_ADS_SDK_STANDARD.md](../playbooks/YANDEX_ADS_SDK_STANDARD.md)  
**Re-scan script:** [../scripts/inventory-yandex-ads-portfolio.py](../scripts/inventory-yandex-ads-portfolio.py)

## Compatibility snapshot

| Claim | Finding |
|-------|---------|
| Owner baseline RN plugin | **8.7.0** |
| Owner baseline native Android | **8.7.1** (listed as current on SDK hub / mediation docs) |
| RN 8.7.0 official native support | **8.7.0** only ([RN changelog 8.7.0](https://ads.yandex.com/helpcenter/en/dev/react-native/changelog-react-native)) |
| ForestMusic action | Target **plugin 8.7.0 → native 8.7.0**. **Do not override** to 8.7.1 until RN plugin documents support |
| AdMob / UMP / mediation | **Out of scope** |

## Recommended upgrade order

1. **Already at baseline:** `shiftCalendarRuStore` (RN/native **8.7.0**) — use as integration reference only; do not spread Play-international consent work.  
2. **Wave A — Low (from 8.5.0):** `crossMathRuStore`, `NonogramGameRuStore`, `numberMatchGameRuStore`, `WaterSortGameRuStore`.  
3. **Wave B — Low–Medium (from 8.4.0):** games/utilities on 8.4.x (see table). Prefer one diary (`babyDiaryRuStore`) + one game (`knifeHitGameRustore`) as wave pilots.  
4. **Wave C — Medium (from 8.3.0):** remaining 8.3.x apps, including `bloodPressureDiaryRuStore` (strong consent patterns; has manual-init plugin).  
5. **Deferred / separate:** `pharmacyRuStore` (no Yandex ads dep), `tapAwayGameRuStore` (Unity, not RN), `forestMusicCalculatorTemplate` (template — bump after Wave A pattern is proven).

## Portfolio table

Legend — **Complexity:** L = low, M = medium, H = high. **Formats** are code-presence heuristics (banner / interstitial / rewarded / app-open), not cabinet guarantees.

| Repo | Package ID | App ver | RN ads | Native ads (resolved) | AppMetrica RN | AppMetrica native | Manual init plugin | Formats (heuristic) | Init / consent notes | Migration to 8.7.0 | Complexity |
|------|------------|---------|--------|----------------------|---------------|-------------------|--------------------|---------------------|----------------------|--------------------|------------|
| shiftCalendarRuStore | com.calculatorplatform.shiftcalendar | 1.1.0 | **8.7.0** | **8.7.0** | ^4.2.0 → 4.2.0 | 8.4.1 | Yes | Banner, interstitial (rewarded reserved) | Consent bridge; location false; manual init; RuStore STANDARD | None (reference) | — |
| crossMathRuStore | com.calculatorplatform.crossmath | 1.0.0 | ^8.5.0 → 8.5.0 | 8.5.0 | ^4.2.0 → 4.2.0 | 8.4.1 | No | Banner, interstitial, rewarded | `MobileAds.initialize` via adapter | Bump plugin; smoke formats | L |
| NonogramGameRuStore | com.calculatorplatform.nonogram | 1.0.0 | ^8.5.0 → 8.5.0 | 8.5.0 | ^4.2.0 → 4.2.0 | 8.4.1 | No | Banner, interstitial, rewarded | service initialize | Bump + smoke | L |
| numberMatchGameRuStore | com.calculatorplatform.numbermatch | 1.0.1 | ^8.5.0 → 8.5.0 | 8.5.0 | ^4.2.0 → 4.2.0 | 8.4.1 | No | Banner, interstitial, rewarded | (game ads stack) | Bump + smoke | L |
| WaterSortGameRuStore | com.calculatorplatform.watersort | 1.0.0 | ^8.5.0 → 8.5.0 | 8.5.0 | ^4.2.0 → 4.2.0 | 8.4.1 | No | Banner, interstitial, rewarded, app-open | service initialize | Bump + smoke all formats | L |
| babyDiaryRuStore | com.calculatorplatform.babydiary | 1.0.1 | ^8.4.0 → 8.4.0 | 8.4.0 | ^4.2.0 → 4.2.0 | 8.4.1 | No | Banner, interstitial | setUserConsent + setLocationConsent + initialize | Bump; consider manual-init plugin | M |
| chemicalSprintGameRuStore | com.calculatorplatform.chemicalsprint | 1.0.0 | ^8.4.0 → 8.4.0 | 8.4.0 | ^4.2.0 → 4.2.0 | 8.4.1 | No | Game ads | Initialize path present | Bump + smoke | L–M |
| conectCellsRustore | ru.forestmusic.connectcells | 1.0.1 | ^8.4.0 → 8.4.0 | 8.4.0 | ^4.2.0 → 4.2.0 | 8.4.1 | Yes | Game ads | Manual init plugin present | Bump + smoke | L |
| killerSudokuGameRuStore | com.calculatorplatform.killersudoku | 1.0.0 | ^8.4.0 → 8.4.0 | 8.4.0 | ^4.2.0 → 4.2.0 | 8.4.1 | No | Game ads | Initialize path | Bump + smoke | L–M |
| knifeHitGameRustore | com.calculatorplatform.precisionthrow | 1.0.0 | ^8.4.0 → 8.4.0 | 8.4.0 | ^4.2.0 → 4.2.0 | 8.4.1 | No | Banner, interstitial, rewarded, app-open | nativeBridge initialize | Bump + multi-format smoke | M |
| logicGamesRuStore | _(no app.json package; ver 1.0.1)_ | 1.0.1 | ^8.4.0 → 8.4.0 | 8.4.0 | ^4.2.0 → 4.2.0 | 8.4.1 | No | Banner, interstitial, rewarded, app-open | MobileAds.initialize | Confirm package ID in native project; bump | M |
| morseCodeRuStore | com.calculatorplatform.morsecodetrainer | 1.0.0 | ^8.4.0 → 8.4.0 | 8.4.0 | ^4.2.0 → 4.2.0 | 8.4.1 | No | Utility ads | Initialize path | Bump + smoke | L–M |
| myBooksRuStore | com.calculatorplatform.mybooks | 1.0.1 | ^8.4.0 → 8.4.0 | 8.4.0 | ^4.2.0 → 4.2.0 | 8.4.1 | No | Utility ads | Initialize path | Bump + smoke | L–M |
| myFitnesRuStore | com.calculatorplatform.myfitness | 1.0.0 | 8.4.0 | 8.4.0 | ^4.2.0 → 4.2.0 | 8.4.1 | No | Banner, interstitial | locationConsent false; initialize | Bump + smoke | L–M |
| painDiaryRuStore | com.calculatorplatform.paindiary | 1.0.0 | ^8.4.0 → 8.4.0 | 8.4.0 | ^4.2.0 → 4.2.0 | 8.4.1 | No | Diary ads | Initialize path | Bump + consent smoke | M |
| bloodPressureDiaryRuStore | com.calculatorplatform.bpdiary | 1.0.2 | ^8.3.0 → 8.3.0 | 8.3.0 | ^4.2.0 → 4.2.0 | 8.4.1 | Yes | Banner, interstitial, app-open | Strong consent tests; manual init | Bump; keep consent semantics | M |
| ceramicTilesAppRuStore | com.calculatorplatform.tile | 1.0.0 | ^8.3.0 → 8.3.0 | 8.3.0 | ^4.2.0 → 4.2.0 | 8.4.1 | No | App ads | Initialize path | Bump + smoke | M |
| foundationCalcRuStore | com.calculatorplatform.foundation | 1.0.1 | ^8.3.0 → 8.3.0 | 8.3.0 | ^4.2.0 → 4.2.0 | 8.4.1 | No | Calc ads | Initialize path | Bump + smoke | M |
| fuelCalcRuStore | com.calculatorplatform.autojournal | 1.0.2 | ^8.3.0 → 8.3.0 | 8.3.0 | ^4.2.0 → 4.2.0 | 8.4.1 | No | Calc ads | Initialize path | Bump + smoke | M |
| gardenDiaryRuStore | com.calculatorplatform.gardendiary | 1.0.0 | ^8.3.0 → 8.3.0 | 8.3.0 | ^4.2.0 → 4.2.0 | 8.4.1 | No | Diary ads | Initialize path | Bump + smoke | M |
| knitCounterRuStore | com.calculatorplatform.knitcounter | 1.0.0 | ^8.3.0 → 8.3.0 | 8.3.0 | ^4.2.0 → 4.2.0 | 8.4.1 | No | Utility ads | Initialize path | Bump + smoke | M |
| myHomeRustore | com.calculatorplatform.myhome | 1.0.0 | ^8.3.0 → 8.3.0 | 8.3.0 | ^4.2.0 → 4.2.0 | 8.4.1 | No | Utility ads | Initialize path | Bump + smoke | M |
| myLearnRuStore | com.calculatorplatform.mylearn | 1.0.2 | ^8.3.0 → 8.3.0 | 8.3.0 | ^4.2.0 → 4.2.0 | 8.4.1 | No | Utility ads | Initialize path | Bump + smoke | M |
| petDiaryRustore | com.calculatorplatform.petdiary | 1.0.2 | ^8.3.0 → 8.3.0 | 8.3.0 | ^4.2.0 → 4.2.0 | 8.4.1 | No | Diary ads | Initialize path | Bump + smoke | M |
| wallpaperAppRustore | com.calculatorplatform.wallpaper | 1.0.1 | ^8.3.0 → 8.3.0 | 8.3.0 | ^4.2.0 → 4.2.0 | 8.4.1 | No | App ads | Initialize path | Bump + smoke | M |
| forestMusicCalculatorTemplate | com.calculatorplatform.template | 1.0.0 | ^8.3.0 → 8.3.0 | 8.3.0 | ^4.2.0 → 4.2.0 | 8.4.1 | No | Template | After Wave A | Bump for future apps | M |
| pharmacyRuStore | com.calculatorplatform.pharmacy | 1.0.0 | **—** | — | — | — | No | No Yandex ads dependency | Monetization not wired | New integration if product decides | H (new) |
| tapAwayGameRuStore | _(Unity project)_ | — | — | — | — | — | — | Unity ads track | Not RN plugin | Native/Unity baseline separately | H (other stack) |

## Aggregate counts

| RN ads major.minor (resolved native) | App count |
|--------------------------------------|-----------|
| 8.7.0 | 1 (shiftCalendar) |
| 8.5.0 | 4 |
| 8.4.0 | 11 |
| 8.3.0 | 11 (+ template) |
| No RN ads / non-RN | 2 (pharmacy, tapAway) |

## Common migration changes (all RN waves)

1. `package.json`: `yandex-mobile-ads` → **8.7.0**.  
2. Reinstall; confirm Gradle pin `mobileads:8.7.0`.  
3. Clean prebuild / native rebuild.  
4. Device smoke: integrate + initialize logs; existing formats only.  
5. Preserve block IDs / signing / user data.  
6. Optional: add manual-init plugin where consent gates race automatic init.  
7. VERIFY AppMetrica native vs Yandex “8.7.0+” note — do not mass-bump AppMetrica without release notes.

## AI skills note

Official skills (`npx skills add yandexmobile/skills/ads`) work with **Cursor and Codex**. Useful for 7→8 native migration text and format snippets; **not** a substitute for this inventory or ForestMusic consent/RuStore rules. Skills default to demo units — replace with real IDs.

## Re-audit

```bash
python scripts/inventory-yandex-ads-portfolio.py
```

Update this file when a wave completes.
