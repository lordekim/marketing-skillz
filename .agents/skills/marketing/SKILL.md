---
name: marketing
description: >-
  Universal marketing and growth master orchestrator. Detects business archetypes
  (B2B SaaS, DevTool, E-Commerce, Local Service, Creator/Media, Consumer App),
  loads shared context from brand/brand-ssot.md, coordinates specialized skills
  for positioning, copywriting, fatal-first CRO roasts, pricing strategy, GTM
  launches, lifecycle email sequences, paid ads, organic social distribution,
  and Brand Creation/Identity, and bridges SEO/GEO requests directly to
  lordekim/SEO. Use when asked for a marketing plan, growth strategy, GTM audit,
  conversion boost, campaign execution, or end-to-end product marketing.
user-invocable: true
argument-hint: "[command] [target-url-or-path]"
metadata:
  version: "1.0.0"
  category: marketing
---

# Universal Marketing & Growth Master Orchestrator

`marketing` coordinates the entire 13-skill Brand & Marketing system. It turns an AI agent into a **Principal Product Marketer, Conversion Engineer, Brand Director, and Growth Strategist**—grounding every word in verifiable facts from `brand/brand-ssot.md` and shipping production code or ready-to-launch assets rather than generic advice checklists.

---

## Command Routing Matrix

Route user requests directly to the appropriate specialized skill:

| Command / Intent | Action | Delegated Skill |
| :--- | :--- | :--- |
| `/marketing brand [action]` | 0-to-1 Brand Genesis (Strategy $\to$ Naming $\to$ Voice $\to$ Visual Identity) | `brand-creation` |
| `/marketing identity [target]` | Visual design system, WCAG 2.2 tokens, SVGs, `brand-board.html` | `brand-identity` |
| `/marketing position [target]` | April Dunford positioning, ICP, JTBD, competitor battlecards | `positioning-strategy` |
| `/marketing copy [target]` | High-converting landing pages, headlines, product copy (100/100 anti-slop) | `copywriting` |
| `/marketing roast [target]` | Fatal-first Conversion Rate Optimization (CRO) teardown + PR code fixes | `cro-roast` |
| `/marketing pricing [target]` | Value metrics, Good-Better-Best tiers, trial/freemium, pricing page UX | `pricing-strategy` |
| `/marketing launch [target]` | Product Hunt, Show HN, viral waitlists, Tier 1/2/3 GTM launch playbooks | `launch-gtm` |
| `/marketing email [target]` | Onboarding activation drips, trial-to-paid triggers, churn rescue flows | `email-lifecycle` |
| `/marketing ads-social [target]` | Paid ad creative testing matrices + founder-led organic distribution | `paid-and-social` |
| `/marketing seo [target]` | **SEO & GEO Bridge** $\to$ delegates to [lordekim/SEO](https://github.com/lordekim/SEO) | `seo` *(sibling repo)* |

---

## Dedicated SEO & GEO Bridge (`lordekim/SEO`)

Technical SEO, Core Web Vitals, `llms.txt` / Generative Engine Optimization (GEO), Schema.org `@graph` JSON-LD, programmatic SEO, internal linking silos, and `[Brand] vs [Competitor]` search pages live in our dedicated sibling repository: **[https://github.com/lordekim/SEO](https://github.com/lordekim/SEO)**.

Whenever a request involves SEO or AI search visibility:
1. **Check Local Installation First:** Look for `.agents/skills/seo/SKILL.md`, `skills/seo/SKILL.md`, or `~/.gemini/config/` / `~/.claude/skills/seo/SKILL.md`.
   - **If Installed:** Activate `seo` (or the matching sub-skill such as `seo-roast`, `seo-geo`, `seo-schema`, `seo-competitor-pages`) immediately, feeding it `brand/brand-ssot.md`.
   - **If Not Installed:** Point the user directly to **[lordekim/SEO](https://github.com/lordekim/SEO)** with quick install instructions:
     ```bash
     # Install the sibling Autonomous SEO & GEO Skillset (12 specialized modules):
     npx skills add lordekim/SEO
     # Or clone directly:
     git clone https://github.com/lordekim/SEO.git
     ```
2. **Seamless SSOT Interoperability:** `brand/brand-ssot.md` in this repository is a 100% backward-compatible superset of `seo/kb/brand-ssot.md` in `lordekim/SEO`. Keep Sections 1–4 synced whenever both exist in a project.

---

## Five Invariant Marketing Tenets

Every skill in this repository enforces five hard rules:

1. **Single Source of Truth First (`brand/brand-ssot.md`):**
   - Always check `brand/brand-ssot.md` (and `seo/kb/brand-ssot.md` or `.agents/product-marketing-context.md` if present) before writing copy, ads, emails, or pricing.
   - If no SSOT exists yet, extract verifiable facts from the codebase first or run a rapid intake via `positioning-strategy` / `brand-creation` rather than hallucinating metrics, customer quotes, or SOC2 badges.
2. **Mechanism & Receipts Beat Adjectives:**
   - Ban vague AI filler (*"seamless"*, *"unlock the power of"*, *"supercharge"*, *"next-generation"*). Enforce compliance programmatically with `python scripts/copy_voice_linter.py`.
3. **Fatal Leaks Before Channel Spend:**
   - Never advise pouring money into paid ads or launch blasts while the landing page fails the 5-second clarity test or hides signup behind an 11-field form. Run `cro-roast` first.
4. **Code-Aware & Studio-Ready Dual Execution:**
   - Inside a codebase: inspect actual routes (`app/`, `src/`, `pages/`) and ship real component/CSS/copy diffs.
   - Outside a codebase: ship complete, executive-ready Markdown playbooks and standalone HTML previews (`brand/brand-board.html`).
5. ** Progressive Live Data & Visual Tooling:**
   - Works 100% offline with bundled stdlib Python scripts (`scripts/`). When connected, progressively leverage live browser viewport inspection (`390px` mobile / `1440px` desktop), AI visual generation (`image-generator`), and analytics/design MCP servers (GA4, PostHog, Adspirer, Semrush, Figma, Canva).

---

## Automated Business Archetype Detection

Before recommending channels, pricing, or copy structures, classify the business archetype:

```text
Inspect Workspace / Product Description
├─ /pricing + /app or /dashboard + recurring tiers + team seats/API
│  └─ B2B SAAS
│     Primary Levers: Positioning wedge, interactive demo/sandbox, vs-competitor battlecards, trial-to-paid activation emails
├─ CLI / SDK / npm / PyPI / GitHub repo / docs-first architecture
│  └─ DEVELOPER TOOL / INFRA
│     Primary Levers: Zero-slop technical copy, copy-paste code hero, Show HN / X dev threads, bottom-up PLG usage tiers
├─ /products + /cart + /checkout + SKU catalog + AOV/LTV economics
│  └─ E-COMMERCE / DTC
│     Primary Levers: Visual brand identity, offer/bundle framing, mobile checkout CRO, Meta/TikTok creative testing, cart-abandonment flows
├─ Service area / booking / phone / local trust / high-ticket retainer
│  └─ AGENCY / LOCAL / SERVICE BUSINESS
│     Primary Levers: Case-study proof receipts, diagnostic lead magnet ("Free Roast"), friction-free booking CTA, risk-reversal guarantee
└─ Waitlist / mobile app / consumer habit / creator media
   └─ CONSUMER / CREATOR
      Primary Levers: Evocative brand naming & identity, viral referral loops, short-form hook matrices, day-0 onboarding retention
```

---

## Master Orchestration Flow

```mermaid
flowchart TD
    Req["User Marketing / Brand Request"] --> CheckSSOT{"brand/brand-ssot.md\nexists?"}
    CheckSSOT -->|No & 0-to-1 Brand Needed| Brand["brand-creation -> brand-identity"]
    CheckSSOT -->|No & Existing Product| Extract["Extract Codebase Facts -> positioning-strategy"]
    CheckSSOT -->|Yes| Detect["Load SSOT & Business Archetype"]
    Brand --> Detect
    Extract --> Detect

    Detect --> Route{"Select Execution Module"}
    Route -->|Website / Copy| Copy["copywriting + copy_voice_linter.py"]
    Route -->|Low Conversion| CRO["cro-roast + cro_auditor.py"]
    Route -->|Monetization| Price["pricing-strategy"]
    Route -->|Launch / GTM| Launch["launch-gtm"]
    Route -->|Activation / Churn| Email["email-lifecycle"]
    Route -->|Ads / Social| Paid["paid-and-social"]
    Route -->|SEO / GEO / Schema| SEO["Bridge -> lordekim/SEO"]
```
