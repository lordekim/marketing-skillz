---
name: positioning-strategy
description: >-
  Executes April Dunford B2B/B2C product positioning, Ideal Customer Profile (ICP)
  and buyer committee mapping, Jobs-to-be-Done (JTBD) 4-forces switching analysis,
  verbatim customer language mining, and factual competitor battlecards. Updates
  brand/brand-ssot.md and generates brand/battlecard-<competitor>.md. Use when
  asked to define ICP, buyer personas, product positioning, competitive analysis,
  sales battlecards, value proposition, or go-to-market wedge.
user-invocable: true
argument-hint: "[product-or-competitor]"
metadata:
  version: "1.0.0"
  category: marketing
---

# Positioning Strategy, ICP & Competitive Battlecards

Weak positioning tries to sell to *"anyone who wants to save time."* Strong positioning makes a narrow, high-intent buyer segment say within five seconds: **"Finally—someone built this specifically for our exact bottleneck."**

---

## Core Frameworks & Execution Steps

### Step 1: April Dunford's 5-Step Positioning Sequence
Never start by brainstorming taglines. Walk strictly in causal order:

1. **Competitive Alternatives (Reality Check):**
   - What would your best customers *actually* use tomorrow if you vanished? (Usually: Excel + Slack + a junior ops person, an internal cron script, or Market Leader X—rarely the obscure seed-stage startup you obsess over.)
2. **Unique Attributes (Factual Capabilities):**
   - List *only* technical, architectural, workflow, or commercial attributes the alternatives lack (e.g., *"runs locally via WebAssembly with zero data upload"*, *"flat $49/mo unlimited seats"*).
3. **Value & Proof (So What?):**
   - Translate every Unique Attribute into a concrete business metric (`Attribute -> Mechanism -> Business Value -> Proof Receipt`):
     - *Attribute:* Local WebAssembly execution
     - *Mechanism:* Zero server round-trips or third-party data processors
     - *Business Value:* Passes enterprise InfoSec review in 24 hours instead of 4 months
     - *Proof Receipt:* `[Receipt]` Approved by 3 Fortune-500 security teams without a DPA redline
4. **Best-Fit Customers (High-Velocity ICP):**
   - Identify the exact characteristics that make a buyer care *10x more than average* about that value.
5. **Market Category Frame:**
   - Pick the reference shelf that makes your unique attributes obvious at a glance.

### Step 2: ICP & Buyer Committee Definition (Anti-Persona Fluff)
Ban useless fictional demographics (*"Marketing Mary, 34, drinks oat lattes and walks her golden retriever"*). Define ICPs strictly by **situational triggers, tech stack, and economic authority**:

- **Trigger Event ("Why Now — Not Next Quarter?"):** Newly hired VP, compliance audit deadline, AWS bill crossing $20k/mo, failed launch, competitor price hike.
- **Disqualifiers (Anti-ICP):** Explicitly name who you *should not* market or sell to (saves CAC and prevents roadmap pollution).
- **Buyer Committee Split (B2B):**
  - **The Champion / Practitioner:** Cares about daily workflow friction, DX/UX speed, and not getting paged at 2 AM.
  - **The Economic Buyer:** Cares about payback period (< 3–6 months), consolidation cost savings, and headcount leverage.
  - **The Technical / Security Veto:** Cares about SOC2, SSO/SAML, data residency, migration reversibility, and SLA uptime.

### Step 3: Jobs-to-be-Done (JTBD) Four Forces of Switching
Map all four forces driving or blocking conversion—because reducing **Anxiety** and **Habit** often lifts conversion faster than adding new features:

```text
          PROMOTING SWITCH                             BLOCKING SWITCH
┌───────────────────────────────────┐        ┌───────────────────────────────────┐
│ 1. PUSH of the Current Pain       │        │ 3. ANXIETY of the New Solution    │
│ "Our Friday deploys break for 3h" │   vs.  │ "Will migration break production?"│
├───────────────────────────────────┤        ├───────────────────────────────────┤
│ 2. PULL of the New Mechanism      │        │ 4. HABIT / Allegiance to Current  │
│ "Zero-downtime preview branches"  │        │ "Our team already knows Jenkins"  │
└───────────────────────────────────┘        └───────────────────────────────────┘
```

Every landing page and onboarding sequence must amplify **Push + Pull** while explicitly disarming **Anxiety + Habit** (via 1-click importers, dual-running modes, sandboxes, or guarantees).

### Step 4: Verbatim Customer Language Mining
Extract 5–10 exact phrases real buyers type when frustrated (from GitHub issues, Reddit threads, G2 2-star reviews of competitors, sales call transcripts, or support tickets) and write them into Section 6 of `brand/brand-ssot.md`.

### Step 5: Factual Competitor Battlecards
For each key competitor, populate `templates/competitor-battlecard.md.template` $\to$ `brand/battlecard-<competitor-slug>.md`:
- **Honest Disqualification:** State clearly when the competitor *is* the better choice (e.g., *"If you need on-prem Mainframe COBOL connectors, buy IBM"*). Buyers instantly trust every word that follows.
- **Discovery Landmine Questions:** Neutral diagnostic questions that expose the competitor's structural weakness without trash-talking.
- **SEO Money-Page Handoff:** Remind the user they can convert `brand/battlecard-<competitor>.md` into an indexable `[Brand] vs [Competitor]` comparison page with Schema.org markup via `/seo vs-pages` in [lordekim/SEO](https://github.com/lordekim/SEO).

---

## Verification Gate
1. Ensure Sections 5, 6, 8, and 9 of `brand/brand-ssot.md` are updated.
2. Run `python scripts/copy_voice_linter.py brand/ --ssot brand/brand-ssot.md` to confirm zero puffery or weasel superlatives slipped into positioning docs.
