---
name: brand-creation
description: >-
  Unified 0-to-1 Brand Genesis pipeline and brand orchestrator. Guides founders,
  developers, and marketers from a raw product idea or existing codebase to a
  complete, verified brand foundation: positioning & Onlyness strategy, brand
  naming, trademark/Nice-class & common-law availability research, verbal
  identity & anti-slop voice lexicon, visual identity & WCAG-verified design
  tokens, and the persistent brand/brand-ssot.md Single Source of Truth. Use
  when asked to create a brand from scratch, research brand/trademark
  availability, rebrand a product, build a brand kit, or orchestrate
  brand-strategy, brand-naming, brand-voice, and brand-identity.
user-invocable: true
argument-hint: "[create | research | rebrand | audit | strategy | name | voice | identity] [target]"
metadata:
  version: "1.1.0"
  category: brand
---

# Brand Creation: Unified 0-to-1 Brand Genesis Orchestrator

`brand-creation` turns an unnamed repo, raw startup thesis, or dated product into a coherent, verifiable brand system—bridging **strategy**, **naming & trademark/common-law availability research**, **verbal identity**, and **visual/code execution** without generic agency fluff.

Every artifact produced feeds into `brand/brand-ssot.md`—a Single Source of Truth natively shared by all marketing skills (`copywriting`, `cro-roast`, `launch-gtm`, `paid-and-social`) and 100% backward-compatible with `seo/kb/brand-ssot.md` in [lordekim/SEO](https://github.com/lordekim/SEO).

---

## Command & Sub-Skill Routing Matrix

Run the full 0-to-1 sequence end-to-end, or route directly to a specialized module:

| Command / Intent | Scope | Delegated Skill | Primary Deliverable |
| :--- | :--- | :--- | :--- |
| `/brand-creation create` | Full 0-to-1 guided genesis pipeline (Stages 1–5) | All 4 brand modules | Complete `brand/` directory |
| `/brand-creation research [name]` | Deep trademark (USPTO/EUIPO/TÜRKPATENT/WIPO/UKIPO/TMview), Nice Class 1–45, phonetic wildcard & common-law clearance | `brand-naming` | Brand Availability & Trademark Clearance Report |
| `/brand-creation rebrand` | Audit existing brand/codebase, keep equity, rebuild positioning & identity | `brand-strategy` $\to$ `brand-identity` | Updated `brand/` + code token diff |
| `/brand-creation strategy` | Category design, Onlyness statement, archetype, strategic narrative | `brand-strategy` | `brand/brand-ssot.md` (Sections 1–6, 9) |
| `/brand-creation name` | Multi-angle naming studio, radio test, trademark/common-law & domain checks | `brand-naming` | Scored shortlist + clearance matrix & tagline |
| `/brand-creation voice` | Voice sliders, channel tone matrix, We Say / Never Say lexicon | `brand-voice` | `brand/brand-ssot.md` (Sections 7–8) + `brand/messaging-matrix.md` |
| `/brand-creation identity` | 2–3 visual direction cards $\to$ tokens, SVGs, HTML board, guidelines | `brand-identity` | `brand/BRAND-GUIDELINES.md`, `design-tokens.json`, `brand-board.html` |
| `/brand-creation audit` | Validate existing brand consistency, WCAG tokens, and copy voice | Scripts + `brand-voice` | Scored gap report & remediation plan |

---

## Dual-Mode Workspace Detection (Code-First vs. Non-Code)

Before asking the user a single question, inspect the workspace:

```text
Inspect Workspace Root
├─ Existing SSOT Found (`brand/brand-ssot.md` or `seo/kb/brand-ssot.md`)
│  └─ Load immediately. Never re-ask facts already documented. Sync both if `seo/kb/` exists.
├─ Codebase Detected (`package.json`, `pyproject.toml`, `Cargo.toml`, `app/`, `src/`)
│  └─ MODE: CODE-AWARE BUILDER
│     1. Read README, routes, pricing components, Tailwind/CSS globals, and meta tags.
│     2. Extract existing product mechanics, pricing, benchmarks, and current tokens.
│     3. Present extracted findings and ask ONLY the missing strategic delta questions.
│     4. Wire final design tokens and voice directly into codebase CSS/Tailwind & hero copy.
└─ Empty or Docs-Only Workspace
   └─ MODE: STRATEGIC STUDIO
      1. Run the focused Founder/Client Discovery Intake (max 5 high-leverage questions).
      2. Output standalone Markdown deliverables + interactive `brand/brand-board.html`.
```

---

## The 5-Stage Brand Genesis Pipeline

```mermaid
flowchart LR
    S1["1. Discovery Intake"] --> S2["2. Brand Strategy\n(Onlyness & Category)"]
    S2 --> S3["3. Naming & Clearance\n(Trademarks, Common-Law & DNS)"]
    S3 --> S4["4. Brand Voice\n(Lexicon & Messaging)"]
    S4 --> S5["5. Brand Identity\n(Option Cards -> Kit)"]
    S5 --> SSOT["Verified brand/ Kit\n+ Codebase Integration"]
```

### Stage 1: High-Signal Discovery Intake
Extract from the codebase—or interview the user succinctly (one turn, never a 30-question form)—on five pillars:
1. **The Hair-on-Fire Problem & Enemy:** What broken status quo, manual spreadsheet, or bloated incumbent are you replacing?
2. **The Hard Mechanism:** *How* does your product or service solve it differently under the hood (architecture, speed, workflow, business model)?
3. **The Best-Fit Buyer & Target Jurisdictions:** Who pays first, and in which primary markets/countries (e.g., US, EU, Türkiye, UK, Global) must the brand clear trademarks?
4. **Hard Receipts:** What verifiable numbers exist today (latency, setup minutes, cost delta, founder background, early customer wins)?
5. **Aesthetic & Cultural Taste:** Name 1–2 brands (inside or outside your industry) you admire and 1 aesthetic cliché in your industry you despise.

> **Checkpoint Gate:** Do not invent fake metrics, SOC2 certifications, or customer logos. Mark unverified placeholders explicitly as `[TODO: Verify metric]` in `brand/brand-ssot.md`.

### Stage 2: Strategy & Positioning (`skills/brand-strategy/SKILL.md`)
- Lock in the **Category Strategy** (win existing category vs. carve sub-category vs. reframe new game).
- Draft and stress-test **Marty Neumeier's Onlyness Statement**.
- Select the **70/30 Archetype Blend** and strategic narrative arc.
- Populate Sections 1–6 and 9 of `brand/brand-ssot.md` using `templates/brand-ssot.md.template`.

### Stage 3: Naming, Trademark & Common-Law Clearance (`skills/brand-naming/SKILL.md`)
*(If the brand name is already chosen, still run the trademark/common-law conflict check and refine the tagline.)*
- Generate 12–15 candidates across 5 distinct naming angles.
- Run `python scripts/naming_checker.py <candidates...> --trademark-links` to evaluate the **Radio Test Score**, generate **phonetic/wildcard trademark queries**, and check `.com`/`.ai`/`.io`/`.dev`/ccTLD DNS signals + GitHub/npm/PyPI collisions.
- Screen top finalists across **mapped Nice Classes (1–45)**, **Official Trademark Databases** (`USPTO`, `EUIPO`, `TÜRKPATENT`, `WIPO`, `UK IPO`, `TMview`), and **Common-Law / Corporate Entity Use** (Google, App Store, Google Play, Amazon/Etsy, OpenCorporates, Secretary of State, MERSİS, and Wayback Machine checks on `Dead/Abandoned` marks).
- Pause for user selection before locking the official brand name and tagline.

### Stage 4: Verbal Identity & Messaging (`skills/brand-voice/SKILL.md`)
- Calibrate the 4 Voice Dimension Sliders (`1–10`) and channel tone shifts.
- Define the **We Say / Never Say Lexicon** inside `brand/brand-ssot.md` (Section 7).
- Draft the 5-Second Hero Headline, Subheadline, Primary CTA, and 3 Proof-Backed Value Pillars (Section 8) plus `brand/messaging-matrix.md`.
- Validate generated copy with `python scripts/copy_voice_linter.py brand/ --ssot brand/brand-ssot.md`.

### Stage 5: Visual Identity & Token Kit (`skills/brand-identity/SKILL.md`)
- **Pause Point (Option Cards):** Present **2–3 distinct Visual Direction Cards** before generating final files.
- Once the user picks a direction:
  1. Generate `brand/design-tokens.json` (from `templates/design-tokens.json.template`).
  2. Run `python scripts/brand_tokens_wcag.py brand/design-tokens.json --export-dir brand/tokens --strict` to verify WCAG 2.2 AA/AAA contrast ratios and compile `tokens.css`, `tailwind.tokens.css`, and `tailwind.tokens.js`.
  3. Generate clean geometric SVG marks (`brand/assets/logo-lockup.svg`, `brand/assets/mark.svg`).
  4. Write `brand/BRAND-GUIDELINES.md` and interactive `brand/brand-board.html` (from `templates/`).
  5. If in a codebase, offer/apply token wiring into CSS/Tailwind; if `image-generator` is available, offer art-directed moodboard or hero asset rendering.

---

## Final Handover Checklist

Before completing a `brand-creation` run, verify every item exists and passes validation:
- [ ] `brand/brand-ssot.md` populated with zero hallucinated claims (and synced to `seo/kb/brand-ssot.md` if `seo/kb/` exists).
- [ ] Selected brand name screened for Nice-class trademark & common-law commercial conflicts across target jurisdictions.
- [ ] `brand/messaging-matrix.md` maps buyer personas across awareness stages.
- [ ] `brand/design-tokens.json` passes `brand_tokens_wcag.py --strict` with 0 WCAG failures.
- [ ] `brand/BRAND-GUIDELINES.md` and `brand/brand-board.html` reflect the exact tokens, fonts, SVGs, and voice rules.
- [ ] `copy_voice_linter.py` reports 0 AI-slop or banned-lexicon violations across `brand/`.
- [ ] Recommend next GTM actions (`/marketing` for `copywriting`, `launch-gtm`, or [lordekim/SEO](https://github.com/lordekim/SEO) for `/seo schema` and `/seo geo` `llms.txt`).
