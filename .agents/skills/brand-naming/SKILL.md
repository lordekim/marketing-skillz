---
name: brand-naming
description: >-
  Generates, scores, and validates brand names, product names, and taglines across
  5 distinct naming frameworks. Executes scripts/naming_checker.py to evaluate
  phonetic clarity (Radio Test score), syllable cadence, spelling friction,
  TLD DNS availability (.com, .ai, .io, .dev, .co, .app), and GitHub/npm/PyPI
  namespace collisions. Use when asked to name a startup, product, feature, or
  rebrand, or to write high-recall taglines and check domain/handle availability.
user-invocable: true
argument-hint: "[product-description-or-candidates]"
metadata:
  version: "1.0.0"
  category: brand
---

# Brand Naming & Tagline Studio

Great brand names compress positioning into a single high-recall word that passes the **Podcast/Radio Test**, resists typos, owns clean digital handles, and avoids trademark landmines.

---

## Anti-Cliche Naming Bans

Never pad a shortlist with lazy startup tropes unless explicitly requested:
- **Ban dropped-vowel desperation:** `Flckr`-style `Vndrr`, `Kstlr`, `Qckly` (fails spoken word-of-mouth every time).
- **Ban generic `-ify` / `-ly` / `-Hub` / `-Stack` / `-AI` suffixes** glued onto bland nouns (`Workflowify`, `SyncHubAI`).
- **Ban generic dictionary words inside the exact same Nice trademark class:** Naming a cloud database *"Database"* or a shipping app *"Parcel"* is legally unprotectable (merely descriptive).

---

## Step-by-Step Naming Workflow

### Step 1: Anchor on Strategy Constraints
Read `brand/brand-ssot.md` if present, or confirm 4 fast parameters:
1. **Core Metaphor / Feeling:** Speed, cryptographic trust, warm craft, surgical precision, playful simplicity?
2. **TLD Requirement:** Must have exact `.com`, or open to `.ai` / `.dev` / `.io` / `.app` + clean `[verb][brand].com` (`useX.com`, `getX.com`, `Xhq.com`)?
3. **Geography / Languages:** Any secondary markets where phonetic meaning must be checked for unintended slang?
4. ** Longevity Horizon:** Ensure the name isn't wedded to one narrow feature you'll outgrow in 18 months.

### Step 2: Generate 12–15 Candidates Across 5 Distinct Territories
Generate at least 2–3 strong options in each territory so the user reacts to meaningfully different creative vectors:

| Territory | Mechanism | Iconic Benchmarks | Strength |
| :--- | :--- | :--- | :--- |
| **1. Evocative / Metaphorical** | Real English word borrowed from physics, nature, navigation, architecture, or craft—out of category | *Linear, Stripe, Figma, Ramp, Harbor, Lattice* | High emotional resonance, effortless spelling, legally distinctive out-of-class |
| **2. Compound / Telescoped** | Two crisp monosyllabic roots fused with rhythmic cadence | *Cloudflare, PostHog, Raycast, Mailchimp, Basecamp* | Immediately hints at domain while creating a unique coined mark |
| **3. Classical / Etymological** | Latin, Greek, Nordic, or scientific roots with clean modern phonetics | *Vercel, Anthropic, Asana, Supabase, Palantir* | Global authority, strong `.com` availability, high trademark strength |
| **4. Kinetic / Action** | Short imperative verbs or momentum nouns | * Loom, Notion, Slack, Plaid, Warp, Fly* | Conversational verb potential (*"Loom me that bug"*) |
| **5. Coined / Phonetic** | Newly minted 4–7 letter CVCV/CVCCV words with crisp plosives (`k`, `p`, `t`, `v`, `z`) | *Kodak, Brex, Wix, Okta, Roku, Zora* | Maximum `.com`, GitHub, npm, and USPTO Class 9/42 availability |

### Step 3: Programmatic Scoring & Namespace Check (Mandatory)
Run the bundled zero-dependency checker against your top candidates before showing them to the user:

```bash
python scripts/naming_checker.py CandidateOne CandidateTwo CandidateThree CandidateFour
```
*(Use `--offline` only if running in a network-restricted sandbox.)*

Discard or flag any candidate that:
- Scores `< 75/100` on the **Radio Test** without an overriding strategic reason.
- Collides directly with an active open-source package on `npm` / `PyPI` or major GitHub org in the **same developer ecosystem**.

### Step 4: Commercial & Trademark Screening Heuristics
For the top 3–5 winners from Step 3, run a quick web search (`search_web` when available) for:
- `"<CandidateName>"` + `[target industry / SaaS / software]` to catch existing direct-category competitors (USPTO Nice **Class 9** downloadable software & **Class 42** SaaS/cloud services).
- Remind the user: DNS checks (`no-dns (check-whois)`) are fast engineering signals—always confirm registrar WHOIS availability and run a formal USPTO TESS / EUIPO / WIPO trademark clearance before incorporation.

### Step 5: Tagline Engineering (Pair With Top 3 Finalists)
Never pair an evocative name with a vague tagline. If the name is **abstract** (*Linear*), the tagline must be **hyper-literal** (*"Purpose-built for modern product development"*). Craft 3 tagline variants per finalist:

1. **Category Redefinition:** `The [sharp adjective] [category noun] for [specific ICP].`
2. **Imperative Mechanism:** `[Verb] [high-value outcome] without [hated status-quo tax].`
3. **Quantified Contrast:** `[Old timeline/cost] -> [New timeline/cost].`

---

## Deliverable Format

Present a clean **Naming Decision Matrix**:

| Rank | Candidate | Territory | Radio Test | `.com` / Key TLDs | GitHub / npm / PyPI | Paired Literal Tagline |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **#1 (Rec)** | **Kestrel** | Evocative | `92/100` | `kestrel.dev` (no-dns), `usekestrel.com` | check results | *Sub-5ms edge config sync without polling.* |

Once the user chooses a name, immediately write the official Brand Name, Slug, Primary URL, and Tagline into `brand/brand-ssot.md` (Section 1).
