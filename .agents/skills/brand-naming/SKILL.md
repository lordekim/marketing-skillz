---
name: brand-naming
description: >-
  Generates, scores, and conducts deep brand availability & trademark clearance
  research for brand names, product names, and taglines. Evaluates phonetic
  clarity (Radio Test), phonetic/wildcard collision variants, Nice Classification
  (Classes 1-45), official trademark databases (USPTO, EUIPO, TURKPATENT, WIPO,
  UK IPO, TMview), common-law & corporate entity usage (Google, App Stores,
  Amazon/Etsy, OpenCorporates, Secretary of State, MERSIS, Wayback Machine),
  mark statuses (Live/Pending vs Dead/Abandoned), bulk screening APIs, and
  TLD/GitHub/npm/PyPI namespaces via scripts/naming_checker.py. Use when asked
  to name a brand/product, research whether a brand name is available, check
  trademarks or Nice classes, or write taglines.
user-invocable: true
argument-hint: "[generate | research | compare | taglines] [name-or-brief]"
metadata:
  version: "1.3.0"
  category: brand
---

# Brand Naming, Tagline Studio & Brand Availability Research

Great brand names compress positioning into a single high-recall word that passes the **Podcast/Radio Test**, resists typos, owns clean digital handles, and survives both **official trademark examination** and **common-law commercial conflict checks**.

This skill operates via 4 economical step commands (or runs end-to-end by default):
- `/brand-naming generate [brief]` — Brainstorm 12–15 globally parsable candidates across 5 territories and automatically run `naming_checker.py` + preliminary Nice-class & common-law screens in one pass.
- `/brand-naming research [name(s)]` — Deep trademark clearance across regional registries (USPTO, EUIPO, TÜRKPATENT, WIPO, UK IPO, TMview), Nice Classes 1–45, phonetic wildcards, corporate entities, and common-law usage.
- `/brand-naming compare [territories]` — Spin up parallel naming/etymology ideas in dedicated `concepts/<idea-slug>/` parent folders (nesting any variations of an idea under `concepts/<idea-slug>/variations/<variation-slug>/`) with a side-by-side comparison board.
- `/brand-naming taglines [name]` — Pair a locked name with 3 sharp tagline architectures (Category Redefinition, Imperative Mechanism, Quantified Contrast).

---

## Anti-Cliche Naming Bans & Quality Gates

Never pad a shortlist with lazy startup tropes unless explicitly requested:
- **Ban dropped-vowel desperation:** `Flckr`-style `Vndrr`, `Kstlr`, `Qckly` (fails spoken word-of-mouth every time).
- **Ban generic `-ify` / `-ly` / `-Hub` / `-Stack` / `-AI` suffixes** glued onto bland nouns (`Workflowify`, `SyncHubAI`).
- **Ban generic or merely descriptive dictionary words inside the exact same Nice trademark class:** Naming a cloud database *"Database"* or a coffee trader *"GreenBeanCo"* is shallow and legally unprotectable on principal registers.
- **Global Parsability & Per-Idea Folder Gate:** For international brands, every candidate must be effortlessly readable and pronounceable across regions—avoid dense consonant clusters, ambiguous silent letters, or visual double-letter collisions. When exploring multiple ideas/territories, give each distinct idea its own parent folder `concepts/<idea-slug>/` and keep any variations of that idea inside `concepts/<idea-slug>/variations/<variation-slug>/` (never flat `concepts/<idea>-<variation>/` pile-ups).
- **Zero-Lazy-Pass Research Mandate:** Never present an unverified shortlist and ask *"should I check domains and trademarks too?"* Always run `scripts/naming_checker.py` + Nice class mapping + official registry queries + common-law/domain sweeps automatically in the same pass before presenting finalists.

---

## Part 1: Creative Naming & Programmatic Namespace Scoring

### Step 1: Anchor on Strategy & Clearance Scope
Read `brand/brand-ssot.md` if present, and confirm (or infer from context) 4 scoping parameters:
1. **Target Jurisdictions:** Every country/region where you plan to operate, sell, or manufacture (e.g., **United States, European Union, Türkiye, United Kingdom, Global/Madrid**).
2. **Industry & Target Nice Class(es):** Specific goods/services categories (Nice Classes `1–45`) so searches target overlapping commercial channels rather than unrelated industries.
3. **Screening Scale:** Deep single-name clearance vs. batch screening across dozens of candidates.
4. **TLD & Metaphor Goals:** Exact `.com` vs. `.ai` / `.dev` / `.io` / `.app` / regional ccTLDs (`.com.tr`, `.co.uk`, `.eu`), plus core brand feeling.

### Step 2: Generate 12–15 Candidates Across 5 Distinct Territories
*(Skip directly to **Part 2** if the user already provided specific candidate name(s) to research.)*

| Territory | Mechanism | Iconic Benchmarks | Strength |
| :--- | :--- | :--- | :--- |
| **1. Evocative / Metaphorical** | Real word borrowed from physics, nature, navigation, architecture, or craft—out of category | *Linear, Stripe, Figma, Ramp, Harbor, Lattice* | High emotional resonance, effortless spelling, legally arbitrary/distinctive out-of-class |
| **2. Compound / Telescoped** | Two crisp monosyllabic roots fused with rhythmic cadence | *Cloudflare, PostHog, Raycast, Mailchimp, Basecamp* | Hints at domain while creating a distinctive composite mark |
| **3. Classical / Etymological** | Latin, Greek, Turkic, Nordic, or scientific roots with clean modern phonetics | *Vercel, Anthropic, Asana, Supabase, Palantir* | Cross-border authority, strong `.com` availability, high trademark strength |
| **4. Kinetic / Action** | Short imperative verbs or momentum nouns | *Loom, Notion, Slack, Plaid, Warp, Fly* | Conversational verb potential (*"Loom me that bug"*) |
| **5. Coined / Phonetic** | Newly minted 4–7 letter CVCV/CVCCV words with crisp plosives (`k`, `p`, `t`, `v`, `z`) | *Kodak, Brex, Okta, Roku, Zora* | Maximum `.com`, GitHub, npm, and Nice Class 9/42 availability *(fanciful = strongest trademark tier)* |

### Step 3: Run `scripts/naming_checker.py` (Linguistics, Phonetic Wildcards & Digital Namespaces)
Execute the bundled stdlib script to compute the **Radio Test Score (`0–100`)**, auto-generate **phonetic/wildcard trademark search queries**, and probe live TLD DNS + developer registries:

```bash
python scripts/naming_checker.py CandidateOne CandidateTwo --tlds com,ai,io,dev,co,app,com.tr,co.uk
```
*(Add `--trademark-links` to print direct registry & common-law search URLs/queries, or `--offline` in air-gapped sandboxes.)*

---

## Part 2: Trademark & Common-Law Brand Availability Research Playbook

Checking whether a brand name is truly available requires clearing **both** official trademark registries (for identical *and* confusingly similar marks) **and** unregistered commercial usage (for enforceable common-law rights).

### 1. Official Trademark Databases (By Jurisdiction)

Check the primary registry for **every** jurisdiction where the brand will operate, sell, or manufacture:

| Region / Scope | Official Database | Primary Portal | What to Check |
| :--- | :--- | :--- | :--- |
| **United States** | **USPTO Trademark Search** & **TSDR** | `tmsearch.uspto.gov` · `tsdr.uspto.gov` | Live & dead marks, goods/services IDs, owner info, specimens of use, and Office Action prosecution history. |
| **European Union** | **EUIPO eSearch plus** | `euipo.europa.eu` | EU-wide registered & pending EUTM trademarks and Registered Community Designs across all 27 member states. |
| **Türkiye** | **TÜRKPATENT Marka Araştırma** | `turkpatent.gov.tr` | National filings, Nice classes (`Sınıf`), bulletin publications, and Turkish phonetic/root similarity matches. |
| **Global / Multi-Country** | **WIPO Global Brand Database** | `branddb.wipo.int` | International Madrid System filings plus national collections across 70+ participating IP offices. |
| **United Kingdom** | **UK IPO Trademark Search** | `trademarks.ipo.gov.uk` | UK national marks and post-Brexit cloned/international designations. |
| **70+ Offices Unified** | **TMview** | `tmdn.org` | Aggregates USPTO, EUIPO, UKIPO, TÜRKPATENT, and 70+ offices with built-in fuzzy-matching & Nice class filters. |

#### A. Map & Check Nice Classifications (Classes 1–45), Not Just Exact Text
Trademarks are registered against specific goods and services under the **Nice Classification (Classes 1–45)**. Two identical names can legally coexist in completely unrelated industries (*Delta* airlines vs. *Delta* faucets)—**unless** one is a *famous/well-known mark* enjoying cross-class dilution protection—while **similar** names in overlapping or coordinated classes will trigger a *Likelihood of Confusion* refusal.

Common Nice Classes to map before searching:
- **Software, AI & Tech:** **Class 9** *(downloadable software, mobile apps, CLI binaries, firmware, hardware)* + **Class 42** *(SaaS, cloud computing, APIs, AI-as-a-service, platform hosting, technical design)* — **always check both Class 9 and Class 42 together** because examiners treat them as coordinated classes!
- **Commerce, Marketing & Finance:** **Class 35** *(e-commerce marketplaces, retail store services, advertising/marketing agencies, business analytics)* · **Class 36** *(fintech, payments, banking, insurance, crypto/financial exchange)*.
- **Media, Telecom & Legal/Security:** **Class 38** *(telecom, messaging, streaming transmission)* · **Class 41** *(education, training, newsletters, podcasts, gaming/entertainment)* · **Class 45** *(cybersecurity monitoring, identity verification, legal services, social networking)*.
- **Physical Consumer Goods:** **Class 3** *(cosmetics/skincare)* · **Class 5** *(supplements/pharma)* · **Class 25** *(apparel/footwear)* · **Classes 29–33** *(food, coffee/tea, beverages, spirits)*.

#### B. Search Phonetic & Visual Equivalents (Wildcards & Sound-Alikes)
Examiners reject marks based on **sight, sound, and commercial impression (`DuPont` / confusion factors)**—deliberate misspellings (`Koffe` vs `Coffee`, `Lyft` vs `Lift`) do **not** avoid infringement!
- Use wildcards (`*`, `?`) and phonetic filters to catch prefixes, suffixes, plurals, and consonant/vowel swaps:
  - Example for `coffee` / `kestrel`: search `*coff*`, `*koff*`, `*kestr*`, `*cestr*`.
  - Test systematic equivalences: `c <-> k <-> q`, `ph <-> f`, `s <-> z`, `x <-> ks`, `i <-> y`, dropped/doubled vowels.
- `scripts/naming_checker.py` automatically outputs phonetic & wildcard search patterns for every candidate.

---

### 2. Common-Law & Unregistered Commercial Use Checks

In common-law jurisdictions (such as the **United States, United Kingdom, Canada, and Australia**), businesses acquire enforceable **common-law trademark rights** simply by using a mark in commerce—even if they never filed a government registration. An earlier unregistered user can oppose, block, or petition to cancel a federal filing (or freeze expansion in their geographic/market zone).

Always run all three unregistered-use sweeps (using `search_web` when available):
1. **Web, App Store & Marketplace Sweep:**
   - Search exact-match quotes combined with category terms: `"<Brand Name>" <product category / SaaS / app>` across **Google**, **Apple App Store**, **Google Play**, **Amazon**, **Etsy**, **Product Hunt**, and **GitHub**.
2. **Corporate & Business Entity Registries:**
   - Check active LLCs, corporations, and trade names / DBAs via:
     - **OpenCorporates** (`opencorporates.com`) for global corporate registrations.
     - **US State Secretary of State** business entity portals (especially Delaware, California, New York, Texas).
     - **MERSİS** (`mersis.ticaret.gov.tr`) & Trade Registry Gazette (*Ticaret Sicili Gazetesi*) for Türkiye commercial entities.
     - **UK Companies House** (`find-and-update.company-information.service.gov.uk`) for UK entities.
3. **Domains, ccTLDs & Social Handles:**
   - Check `.com`, tech TLDs (`.ai`, `.io`, `.dev`, `.app`), target country-code TLDs (`.com.tr`, `.co.uk`, `.eu`, `.de`), and major social handles (X, Instagram, LinkedIn, YouTube, TikHub/TikTok via Instant Domain Search or Namechk).
   - Distinguish between an **active commercial product** on a domain (high collision risk) vs. a **dormant registrar-parked lander** (acquirable asset, low common-law signal).

---

### 3. Interpreting Mark Statuses Accurately

When evaluating trademark search hits, inspect the exact legal lifecycle status and dates:
- **`LIVE` / `REGISTERED`:** Active statutory barrier in identical, overlapping, or coordinated Nice classes. Check the exact *Goods & Services* specification (not just the class number) and owner litigation/enforcement posture.
- **`LIVE` / `PENDING` (Published or Under Examination):** Active barrier! Pending applications hold **constructive priority back to their filing date** (or earlier foreign Paris Convention priority date). Even an *Intent-to-Use* (`Section 1(b)` in the US) filing blocks later filers once it matures to registration.
- **`DEAD` / `ABANDONED` / `CANCELLED` / `EXPIRED`:** No longer blocks you on the statutory register—**HOWEVER**, a dead registration does **not** prove the business stopped selling! Always verify via **Google** and the **Wayback Machine (`web.archive.org`)** whether the former registrant is still actively trading under the name and retaining **common-law rights**.

---

### 4. Bulk & Automated Screening Options (For Large Shortlists)

When screening dozens or hundreds of candidates programmatically rather than auditing 1–3 finalists by hand:
- **TMview (`tmdn.org`):** Fastest free multi-office screening interface—aggregates **70+ IP offices** (including USPTO, EUIPO, UKIPO, and TÜRKPATENT) with fuzzy phonetic matching and multi-class filtering in one query.
- **USPTO Open Data & APIs (`data.uspto.gov` / TSDR API):** Official USPTO bulk daily/annual XML datasets and TSDR status/document endpoints for large-scale local indexing or automated status checks.
- **Third-Party Programmatic APIs:** Commercial wrappers such as **Marker API** or **RapidAPI** trademark search endpoints when building automated batch-screening pipelines.

> **Agent Browser & Disclaimer Guardrail:** Never attempt to bypass CAPTCHAs or anti-bot gates on government trademark portals; if an official portal presents a bot challenge during live browsing, stop and provide the exact pre-formatted wildcard queries, Nice classes, and direct search links for the user to open directly. Always note that agent clearance research is a **preliminary commercial risk screen**, not formal legal advice from a licensed trademark attorney.

---

## Part 3: Tagline Engineering (Pair With Top Finalists)

Never pair an evocative name with a vague tagline. If the name is **abstract** (*Linear*), the tagline must be **hyper-literal** (*"Purpose-built for modern product development"*). Craft 3 tagline variants per finalist:
1. **Category Redefinition:** `The [sharp adjective] [category noun] for [specific ICP].`
2. **Imperative Mechanism:** `[Verb] [high-value outcome] without [hated status-quo tax].`
3. **Quantified Contrast:** `[Old timeline/cost] -> [New timeline/cost].`

---

## Deliverable Format: Brand Naming & Availability Clearance Report

Output a structured scorecard covering every dimension researched:

1. **Clearance Scope Summary:** Target Jurisdictions · Mapped Nice Class(es) · Exact + Phonetic Wildcard Strings Tested (`*root*`, sound-alikes).
2. **Candidate Decision & Risk Matrix:**

| Candidate | Territory | Radio Test | Target Nice Classes & Registry Findings | Common-Law / App Store / Corporate Check | Domains & Handles | Risk Tier |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Kestrel** | Evocative | `92/100` | Class 9 & 42: [Summary / Queries] | Google, App Stores, OpenCorporates, GitHub/npm | `.com` / `.dev` / `.com.tr` | `LOW` / `MODERATE` / `HIGH-CONFLICT` |

3. **Exact Registry Query Pack:** Copy-pasteable wildcard queries (`*...*`) + direct portal links for any manual attorney/founder sign-off across USPTO, EUIPO, TÜRKPATENT, WIPO, UK IPO, and TMview.
4. **SSOT Update:** Once the user locks a cleared name, write the official Brand Name, Legal Entity note, Primary URL, and Tagline into `brand/brand-ssot.md` (Section 1).
