# Yandex Web Ads — privacy controls vs isolation

**Status:** ForestMusic web standard (documentation only) — 2026-12-03.  
**Checklist:** [../checklists/WEB_ADS_PRIVACY_CHECKLIST.md](../checklists/WEB_ADS_PRIVACY_CHECKLIST.md)  
**Related:** [ADS_MONETIZATION_POLICY.md](./ADS_MONETIZATION_POLICY.md) (apps); first-calc.com sensitive-route isolation remains in force until **Phase 7** investigation.

## 1. Official Partner Support record (2026-12-03)

**Provider:** Yandex Partner Support (Партнёрская сеть / реклама на сайтах).  
**Date:** 3 December 2026.  
**Scope:** Website Autoplacement / context collection — **not** Mobile Ads SDK.

### Confirmed statements (English summary)

| Topic | Confirmed |
|-------|-----------|
| Global `disableGrab` for all automatic placements | **No** such global option |
| Global website-level context-collection disable | **No** such setting |
| URL-based automatic placement exclusions | **Available** |
| `data-ap-blacklist` for DOM exclusions | **Available** |
| Access to user input values / site-owned `localStorage` | Yandex states advertising scripts **should not** access user input values or website-owned `localStorage` |
| Interactive calculator websites | **No** specific official recommendations |

### Оригинальная русская запись ответа поддержки

> **Зафиксированный ответ службы поддержки Партнёрской сети Яндекса от 3 декабря 2026 г.**  
> (архивная запись подтверждённых формулировок для ForestMusic)

1. Глобальной опции `disableGrab` для всех автоматических рекламных размещений **нет**.  
2. Глобальной настройки на уровне сайта, которая полностью отключает сбор контекста для рекламы, **нет**.  
3. Для автоматических размещений доступны **исключения по URL**.  
4. Для исключения отдельных элементов DOM доступен атрибут **`data-ap-blacklist`**.  
5. По заявлению Яндекса, рекламные скрипты **не должны получать доступ** к значениям пользовательского ввода и к данным `localStorage`, принадлежащим сайту.  
6. Отдельных официальных рекомендаций именно для интерактивных сайтов-калькуляторов **не предоставлено**.

---

## 2. Documented advertising controls ≠ technical data isolation

| Mechanism | What it is (documented / stated) | What it is **not** |
|-----------|----------------------------------|--------------------|
| URL exclusions (Autoplacement) | Partner UI control: skip auto units on listed paths | Not a browser security boundary; does not encrypt or sandbox `localStorage` |
| `data-ap-blacklist` | Markup hint to exclude DOM nodes from auto/context grab | **Not** a security boundary; same-origin JS can still read the DOM/`localStorage` |
| `disableGrab` (manual unit APIs, where supported) | Limits **visible page-text** context for **that** manual render path | **Not** global; **not** proven to cover all Autoplacement loaders; **not** isolation of storage |
| Provider statement “scripts should not access inputs / site localStorage” | Policy / intended product behavior claim | **Not** a guarantee against bugs, misconfiguration, future SDK changes, or same-origin script capabilities |

**ForestMusic rule:** Do **not** treat `data-ap-blacklist`, URL exclusions, or `disableGrab` as a **security boundary**. They are **advertising-configuration controls**. Residual same-origin risk (any same-origin script *can* read `localStorage` / DOM) remains a documented architectural fact until a stronger isolation design is verified (Phase 7).

Revenue optimization remains a priority **wherever privacy requirements can be satisfied** — prefer monetizing low-sensitivity surfaces first; do not invent “safe” claims for high-sensitivity routes.

---

## 3. Route categories (web)

Use these categories when deciding Autoplacement, manual units, analytics, and isolation.

| Category | Examples | Default advertising posture (until Phase 7 closes) |
|----------|----------|-----------------------------------------------------|
| **A. Public SEO / informational** | Landing, learn articles, static SEO pages | Prefer Autoplacement + normal YAN controls after consent where required; URL exclusions only if needed |
| **B. Ordinary calculators** | Generic math / unit / everyday tools without durable personal profiles | Monetize when controls + consent + disclosure match; use blacklist on input widgets; do not claim storage isolation |
| **C. Personal schedules** | Shift calendars, duty planners, saved schedules | **Sensitive-route isolation** on first-calc.com until Phase 7; no vendor ads/analytics while isolated |
| **D. Financial / salary** | Salary, tax, loan, compensation calculators with saved figures | Treat as elevated sensitivity; prefer isolation or Phase 7 verified manual placements only |
| **E. Medical / sensitive personal data** | Pain, BP, pharmacy-adjacent, health diaries on web | **Highest** caution; keep isolated from ad tags unless a later owner-approved design is verified |

**first-calc.com:** Existing sensitive-route isolation (no Metrika / no YAN on privacy / Shift Work–class roots) **remains unchanged until Phase 7**. Do not weaken it based solely on the 2026-12-03 support reply.

---

## 4. Phase 7 investigation (planned — not started here)

When Phase 7 opens for web monetization of currently isolated tools, investigate **without** assuming Autoplacement is safe:

1. **Manually controlled placements** — visible units, consent-gated, `disableGrab` where the manual API supports it.  
2. **Isolated advertising contexts** — e.g. dedicated chrome/iframes/cross-origin designs only after threat-model review (not started by this doc).  
3. **Network payload verification** — capture real requests on interactive pages; confirm absence of input values / schedule / salary / medical payloads in ad traffic.  
4. Re-check URL exclusions + `data-ap-blacklist` as **layering**, never as sole proof.  
5. Update privacy disclosures to match the chosen runtime.  
6. Keep revenue goals aligned with verified privacy — expand monetization on categories A–B first.

No production activation is authorized by this documentation pass alone.

---

## 5. Operational defaults (ForestMusic web)

1. Record provider answers in this playbook when tickets close (date + archive Russian text).  
2. Prefer monetizing **A** (and carefully **B**) before **C–E**.  
3. Never claim “ads cannot read localStorage” in user-facing privacy copy based only on support wording — describe actual script loading and isolation.  
4. Mobile apps follow [YANDEX_ADS_SDK_STANDARD.md](./YANDEX_ADS_SDK_STANDARD.md); this playbook is **web Autoplacement / site tags**.  
5. No AdMob requirement for Yandex web Autoplacement decisions.
