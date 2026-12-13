---
name: brand-strategy
description: >-
  Defines foundational 0-to-1 brand strategy, category design, Marty Neumeier
  Onlyness positioning, strategic enemy framing, 70/30 Jungian brand archetype
  calibration, and Andy Raskin strategic narratives. Writes verified positioning
  into brand/brand-ssot.md. Use when the user asks for brand strategy, brand
  positioning, mission/vision, brand architecture, category creation, rebranding
  strategy, or competitive differentiation.
user-invocable: true
argument-hint: "[product-or-repo-path]"
metadata:
  version: "1.1.0"
  category: brand
---

# Brand Strategy: Category Framing, Onlyness & Strategic Narrative

A brand is not a logo or a hex code; it is a **gut-level strategic wedge** that makes one specific group of buyers choose you over the status quo in five seconds. Most "brand strategy" decks fail because they output interchangeable corporate platitudes (*"Values: Innovation, Integrity, Customer Obsession"*).

**Rule #1 of `brand-strategy`:** If a strategic statement remains true when you swap in your top competitor's name, delete it. Its opposite must be a plausible strategy another real company could pursue.

---

## Execution Workflow

### Step 1: Context & Enemy Audit
1. Check for existing `brand/brand-ssot.md` or `seo/kb/brand-ssot.md`, and scan the codebase (`README.md`, landing pages, pricing) if present.
2. Identify the **Real Enemy (The Status Quo)**:
   - In 80% of B2B and consumer categories, your #1 competitor is **not** Venture-Backed Startup B—it is **duct-taped spreadsheets, legacy manual workflows, internal bash scripts, or doing nothing**.
   - Name the exact cost of that status quo in hours lost, revenue leaked, or career risk incurred.

### Step 2: Category Frame Decision
Choose one deliberate category play—never drift accidentally between them:

| Category Play | When to Choose It | Messaging Anchor | Risk to Mitigate |
| :--- | :--- | :--- | :--- |
| **1. Win an Existing Category** | Buyers already search active commercial queries (e.g., *"Postgres hosting"*, *" payroll API"*) | Anchor to known category noun + radical speed/cost/architecture delta | Getting dragged into feature-checklist parity wars |
| **2. Carve a Niche Sub-Category** | Incumbent horizontally dominates (e.g., HubSpot, Jira, Shopify) and Underserves a high-value vertical/persona | `"[Familiar Category] built specifically for [Underserved Persona/Stack]"` | Defining the pond too tiny to scale |
| **3. Reframe a New Category** | New technical shift makes old category assumptions obsolete | Name the *old broken paradigm* first before introducing the new category noun | Zero existing search demand; requires founder-led evangelism |

### Step 3: Marty Neumeier's Onlyness Stress Test
Construct and stress-test the single sharpest sentence in branding:

```text
[Brand Name] is the ONLY [Category Noun]
that [Radical Mechanism / Differentiator]
for [Best-Fit Buyer Segment]
in [Geography / Stack / Market Era]
who [Urgent Trigger / Core Belief].
```

**Stress-Test Checklist:**
- **Singular:** Does it claim *one* unmistakable wedge rather than "and also X, Y, and Z"?
- **Falsifiable:** Can we back the `"that [...]"` clause with a concrete mechanism or benchmark in Section 2 of `brand/brand-ssot.md`?
- **Exclusionary:** Does the `"for [...] who [...]"` clause clearly disqualify bad-fit buyers?

### Step 4: 70 / 30 Brand Archetype Calibration
Select a **70% Primary Archetype** (core identity) paired with a **30% Secondary Modifier** (edge that prevents cliché):

| Common Product Type | Cliche Trap to Avoid | High-Signal 70 / 30 Pairing Examples |
| :--- | :--- | :--- |
| Developer Tool / Infra | Cold, robotic documentation voice | **70% Creator/Magician** (craft & speed) + **30% Outlaw** (kills bloated enterprise complexity) |
| FinTech / Security / Compliance | Fear-mongering corporate jargon | **70% Sage/Ruler** (verifiable precision) + **30% Caregiver/Everyman** (calm clarity under pressure) |
| Productivity / Consumer SaaS | Toxic positivity & cartoon confetti | **70% Hero/Explorer** (mastery & momentum) + **30% Jester** (dry, self-aware wit) |
| Agency / High-Ticket Advisory | Pretentious academic abstraction | **70% Sage** (receipts & pattern recognition) + **30% Magician** (transformative execution) |

### Step 5: Andy Raskin 5-Move Strategic Narrative
Structure the brand story for pitch decks, about pages, manifesto posts, and homepage arcs—never open by talking about yourself:
1. **Name a Big, Undeniable Shift in the World:** Cite a technological, regulatory, or buyer-behavior shift already happening.
2. **Show There Will Be Winners and Losers:** Prove how adapting vs. clinging to the old way impacts survival/revenue.
3. **Tease the Promised Land:** Paint the concrete end-state outcome (before mentioning your product features).
4. **Introduce Capabilities as "Magic Gifts":** Frame your 3 core mechanisms solely as obstacles-breakers to reach that Promised Land.
5. **Present Hard Evidence:** Close with undeniable receipts from `brand/brand-ssot.md`.

### Step 6: Brand Architecture Rule (Multi-Product Guardrail)
If the user asks about sub-brands or feature names:
- **Default to Branded House (`[Brand] + Descriptive Noun`):** e.g., *Stripe Billing*, *Stripe Radar*, *Cloudflare Workers*. Do **not** invent cute trademarked sub-brands (*"Acme Nebula™"*) that force a small team to educate the market twice.

---

## Output & Persistence

1. Create or update `brand/brand-ssot.md` using `templates/brand-ssot.md.template` (populating Sections 1–6 and 9). If the user pivots or widens market/geographic scope mid-session, immediately purge all stale narrow-scope wording across the Onlyness statement, narrative, and SSOT rather than leaving legacy assumptions behind.
2. If `seo/kb/brand-ssot.md` exists in the workspace, keep Sections 1–4 synchronized so [lordekim/SEO](https://github.com/lordekim/SEO) always pulls current facts.
3. Present a scannable **1-Page Brand Strategy Brief** summarizing:
   - Category Play & Status-Quo Enemy
   - Verified Onlyness Statement
   - 70/30 Archetype & Anti-Values (3 things the brand refuses to be, even if profitable)
   - 5-Move Strategic Narrative Summary
4. Offer the natural next step: `brand-naming` (if unnamed), `brand-voice` (verbal system), or `brand-identity` (visual system).
