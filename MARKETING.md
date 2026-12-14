# Master Autonomous Brand & Marketing Specification (`MARKETING.md`)

> Governing architectural specification for all 13 skills in `marketing-skillz`.
> Sibling specification to `SEO.md` in [lordekim/SEO](https://github.com/lordekim/SEO).

---

## 1. System Philosophy

Most AI marketing outputs fail for three structural reasons:
1. **Context Amnesia:** Every prompt restarts from zero, forcing users to re-explain their ICP, differentiator, pricing, and banned buzzwords.
2. **Adjective Inflation ("AI Slop"):** Models substitute vague puffery (*"seamless, next-generation, all-in-one"*) for concrete mechanisms and verifiable benchmarks.
3. **Disconnected Design & Code:** "Brand guidelines" are delivered as static prose disconnected from WCAG contrast physics, CSS custom properties, Tailwind tokens, and live landing-page components.

`marketing-skillz` solves all three through a **shared Single Source of Truth (`brand/brand-ssot.md`)**, **deterministic stdlib Python linters (`scripts/`)**, and **dual-mode execution** (shipping direct code diffs inside software repositories or standalone executive Markdown + interactive HTML deliverables in non-code workspaces).

---

## 2. End-to-End Architecture

```mermaid
flowchart TB
    subgraph Brand_Genesis["0-to-1 Brand Creation & Identity Suite (5 Skills)"]
        BC["brand-creation\n(0-to-1 Genesis Orchestrator)"]
        BS["brand-strategy\n(Category, Onlyness, Archetype)"]
        BN["brand-naming\n(5 Angles + naming_checker.py)"]
        BV["brand-voice\n(Sliders, Lexicon, Messaging Matrix)"]
        BI["brand-identity\n(Option Cards -> WCAG Tokens + SVGs + HTML Board)"]
        BC --> BS --> BN --> BV --> BI
    end

    subgraph Shared_SSOT["Persistent Project State (brand/)"]
        SSOT["brand/brand-ssot.md\n(Superset of lordekim/SEO brand-ssot.md)"]
        GUIDE["brand/BRAND-GUIDELINES.md\n+ brand/brand-board.html"]
        TOK["brand/design-tokens.json\n+ CSS & Tailwind Exports"]
    end

    BI --> SSOT
    BI --> GUIDE
    BI --> TOK

    subgraph Marketing_Execution["Revenue-First Marketing & Growth Suite (8 Skills)"]
        MO["marketing\n(Master Orchestrator)"]
        POS["positioning-strategy\n(April Dunford, ICP, Battlecards)"]
        CPY["copywriting\n(7-Block Pages + copy_voice_linter.py)"]
        CRO["cro-roast\n(Fatal-First Teardown + cro_auditor.py)"]
        PRC["pricing-strategy\n(Value Metrics, Reverse Trials, Tiers)"]
        GTM["launch-gtm\n(Show HN, Product Hunt, Launch Weeks)"]
        EML["email-lifecycle\n(Behavioral Activation & Churn Rescue)"]
        ADS["paid-and-social\n(3x3 Ad Matrices & Founder Distribution)"]
        MO --> POS & CPY & CRO & PRC & GTM & EML & ADS
    end

    SSOT --> MO
    TOK --> CPY & CRO & ADS
    MO -.->|"Search, GEO, llms.txt, Schema.org"| SEO["Sibling Skillset:\nlordekim/SEO"]
```

---

## 3. Invariant Operating Rails

1. **Zero Hallucinated Proof:** Never invent fake customer logos, latency benchmarks, revenue figures, or SOC2/HIPAA certifications. Pull verified facts strictly from `brand/brand-ssot.md` (or `seo/kb/brand-ssot.md`). Mark missing proof explicitly as `[TODO: Insert verified metric]`.
2. **Option Cards Before Visual Commitment:** `brand-identity` must always present **2–3 distinct Visual Direction Option Cards** and confirm user direction before generating final guidelines, tokens, and SVGs.
3. **Programmatic Verification Gates:**
   - Color tokens must pass `python scripts/brand_tokens_wcag.py <tokens.json> --strict` (`0` WCAG 2.2 failures).
   - Candidate names must be scored with `python scripts/naming_checker.py <names...>`.
   - Public copy, emails, launch posts, and positioning docs must pass `python scripts/copy_voice_linter.py <target> --ssot brand/brand-ssot.md --strict` (`100/100` Copy Clarity Score).
   - Landing and pricing pages must be triaged with `python scripts/cro_auditor.py <target>` (`FATAL -> REVENUE -> COMPOUNDING -> FLUFF`).
   - Multi-concept explorations must pass `python scripts/concepts_organizer.py concepts --strict` (`0` flat `<idea>-<variation>` pile-ups at the root of `concepts/`).
4. **Seamless `lordekim/SEO` Interoperability:** Keep Sections 1–4 of `brand/brand-ssot.md` backward-compatible with `seo/kb/brand-ssot.md`, and delegate all technical SEO, Schema.org JSON-LD, `llms.txt` / GEO, programmatic SEO, and `[Brand] vs [Competitor]` search pages to [lordekim/SEO](https://github.com/lordekim/SEO).

---

## 4. Target Project Artifact Layout (`brand/` & `concepts/`)

When executed inside a user's project workspace, locked brand deliverables live in `brand/`, while pre-lock explorations isolate **each distinct brand idea in its own `concepts/<idea-slug>/` folder** (with all variations and comparison boards of that idea nested inside it):

```text
brand/
├── brand-ssot.md                  # Verifiable facts, Onlyness, ICP, JTBD, Voice Lexicon, Messaging
├── messaging-matrix.md            # Persona x Awareness-Stage hooks, proof receipts & CTAs
├── battlecard-<competitor>.md     # Honest win/loss conditions, mechanism table & landmine questions
├── BRAND-GUIDELINES.md            # Complete visual & verbal brand manual
├── BRAND-IDENTITY.pdf             # Landscape print-ready brand book (visually page-audited)
├── design-tokens.json             # W3C-format source tokens + WCAG pair assertions
├── brand-board.html               # Self-contained interactive Light/Dark HTML showcase
├── assets/
│   ├── logo-lockup.svg            # Primary horizontal wordmark lockup
│   └── icon-square-*.svg          # Isolated 1:1 compact square marks (light, dark, transparent, print)
└── tokens/
    ├── tokens.css                 # Compiled :root & [data-theme="dark"] CSS variables
    ├── tailwind.tokens.css        # Tailwind CSS v4 @theme block
    └── tailwind.tokens.js         # Tailwind CSS v3 theme.extend export

concepts/
├── <idea-slug>/                   # One dedicated parent folder per distinct brand idea / candidate name
│   ├── variations/
│   │   ├── <variation-a>/         # Mark angles, colorways, or typography variations of THIS idea
│   │   └── <variation-b>/
│   └── comparisons/               # Comparison HTML, 2x PNG proof sheets & PDFs for THIS idea
└── <second-idea-slug>/            # Separate parent folder for another distinct brand idea
```
