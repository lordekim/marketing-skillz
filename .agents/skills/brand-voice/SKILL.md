---
name: brand-voice
description: >-
  Architects a brand's verbal identity, 4-axis voice sliders, channel-specific
  tone modulation matrix, signature "We Say / Never Say" anti-slop lexicon,
  core messaging hierarchy, and buyer persona x funnel messaging matrix.
  Enforces voice rules programmatically via scripts/copy_voice_linter.py.
  Use when asked to define brand voice, tone of voice, brand messaging, style
  guides, banned buzzword lists, or value proposition pillars.
user-invocable: true
argument-hint: "[brand-or-repo-path]"
metadata:
  version: "1.1.0"
  category: brand
---

# Brand Voice & Messaging Architecture

Most "Brand Voice" sections fail because they pick three adjectives every company picks: *"Friendly, Professional, Innovative."* Two writers reading *"Friendly & Professional"* will produce completely incompatible landing pages.

**Operational Voice Rule:** Every voice dimension must be expressed as a **measurable slider (`1–10`)**, a **syntactic writing rule**, and a **side-by-side "Not This / Write This" rewrite**.

---

## Execution Workflow

### Step 1: Load Brand Strategy & Customer Verbatims
1. Read `brand/brand-ssot.md` (or scan existing docs, commits, founder posts, and landing pages in the workspace).
2. Extract real customer nouns and verbs. **Your buyers' exact words belong in your headlines; internal PM jargon belongs nowhere near public copy.**

### Step 2: Calibrate the 4-Axis Voice Sliders (`1–10`)
Set each slider deliberately based on the 70/30 Archetype and ICP from `brand-strategy`:

| Axis | `1` Extreme | `10` Extreme | Operational Grammar & Rhythm Rule |
| :--- | :--- | :--- | :--- |
| **1. Formality** (`Casual <-> Formal`) | Contractions, fragments, first-person `we/you` | Zero contractions, institutional third-person | Define contraction policy, sentence length cap (e.g., avg 14 words), and pronoun rule. |
| **2. Gravity** (`Playful <-> Serious`) | Dry wit, unexpected asides | High-stakes precision, zero jokes | Specify where humor is permitted (404s, changelogs) and strictly banned (security, billing errors). |
| **3. Technicality** (`Accessible <-> Technical`) | Plain Grade-7 metaphors, zero acronyms | Exact protocol specs, CLI flags, p99 latencies | Rule: Never use complexity to sound smart; use technical specificity to prove competence. |
| **4. Posture** (`Measured <-> Opinionated`) | Neutral, diplomatic comparisons | Sharp point of view, names broken industry habits | State what the brand openly calls out as broken in the status quo. |

### Step 3: Channel Tone Modulation Matrix
Voice stays constant; **tone adapts to the user's emotional state**. Document exact rules across 5 surfaces:

> **Localized Tone Calibration (Zero Tone Bleed):** When a user requests a specific tonal flourish (e.g., dry wit, cheeky aside, or sharp opinion) for *one* specific callout or element, confine it strictly to that single element while keeping surrounding technical specifications, headings, and documentation neutral and precise. Never let a one-off stylistic cue leak across the entire document.

| Surface | User's Emotional State | Tone Shift | Syntactic Rule |
| :--- | :--- | :--- | :--- |
| **Homepage & Ads** | Skeptical, hurried (5-sec window) | Crisp, concrete, proof-forward | Lead with outcome/mechanism verb; zero throat-clearing preambles. |
| **Product UI & CLI** | Focused, mid-task | Invisible, unambiguous | Button labels = `Verb + Object` (*"Create API Key"*, never *"Proceed"*). |
| **Docs & Onboarding** | Learning, potentially stuck | Patient peer engineer | Show working copy-paste snippet within first 6 lines. |
| **Billing / Error / Outage** | Frustrated or anxious | Direct accountability, zero cute humor | State: (1) What failed, (2) Whether data/money is safe, (3) Exact recovery action. |
| **Founder Social / Launch** | Browsing feed | Candid, behind-the-scenes, receipt-heavy | Share real numbers, trade-offs, and architecture diffs—not corporate PR announcements. |

### Step 4: Build the "We Say / Never Say" Lexicon
Populate Section 7 of `brand/brand-ssot.md`. Note that `scripts/copy_voice_linter.py` **automatically parses** every bullet under `### Banned Terms & Phrases (Never Say)`!

- **Signature Vocabulary (`We Say`):** 5–8 domain-specific terms, rhythms, or proof structures unique to the brand (e.g., *"receipts over adjectives"*, *"zero-egress"*, *"shipped in this PR"*).
- **Banned Vocabulary (`Never Say`):** Combine universal AI-slop bans (*seamless, unlock the power of, supercharge, next-generation, delve, revolutionize, all-in-one*) with 5+ **category-specific clichés** your competitors overuse.

### Step 5: Construct the Messaging Hierarchy & Persona Matrix
1. Write **Section 8 of `brand/brand-ssot.md`**:
   - **5-Second Hero Headline** (`<= 10` words, concrete outcome or mechanism)
   - **Hero Subheadline** (`18–28` words: *How* it works + *Who* it's for + *Quantified result*)
   - **Primary CTA + Friction-Killer Microcopy**
   - **3 Value Pillars** (each structured strictly as `Claim -> Mechanism -> Verifiable Proof Receipt`)
   - **25-Word & 50-Word Boilerplates**
2. Create `brand/messaging-matrix.md` from `templates/messaging-matrix.md.template`, mapping **Practitioner/Champion** vs. **Economic Buyer** across the 4 Eugene Schwartz awareness stages (*Problem-Aware $\to$ Solution-Aware $\to$ Product-Aware $\to$ Most-Aware*).

### Step 6: Programmatic Voice Linter Verification (Mandatory)
Run the voice and anti-slop linter against all generated brand and copy files:

```bash
python scripts/copy_voice_linter.py brand/ --ssot brand/brand-ssot.md --strict
```

Fix every flagged `AI-SLOP`, `BRAND-LEXICON`, `WEASEL`, or `WEAK-CTA` violation until the Copy Clarity Score hits **100/100**.
