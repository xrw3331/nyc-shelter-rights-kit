# NYC Shelter Rights, Benefits & Fraud Reporting Kit (Free-AI & Frontier-AI Ready)

A zero-backend, public-domain (`CC0-1.0`) toolkit engineered for **two audiences at once**:

1. **Free AI Models** (ChatGPT Free, Gemini Free, Claude Free, Grok Free): Compact, single-paste packs (`packs/*.md`), `llms.txt`, and a 1-tap mobile copy page (`index.html`) so residents get zero-hallucination benefits sweeps, grievance letters, and confidential fraud reports.
2. **Stronger / Research Models**: A precomputed structured JSON database (`database/nyc-shelter-benefits-db.json`) with decision matrices, benefit-stacking links, oversight jurisdictions, and primary `.gov` citations so models skip repetitive searching and go straight to high-precision drafting.

## Scope Covered
- **Ace's Place** (Destination Tomorrow, 150-bed NYC DHS TGNC shelter)
- **NYC LGBTQI+ / TGNC DHS System** (TGNC units, Marsha's House, intake, safe havens, drop-ins, *Lopez v. NYC DHS*, `DHS-PB-2023-010`, NYC Commission on Human Rights)
- **General NYC DHS / HRA Homeless System** (CityFHEPS with 90-day rule eliminated & statewide use, FHEPS, Cash Assistance, SNAP, Medicaid, HEAP, HRA-paid storage, Reasonable Accommodations, 60-day NYS OTDA Fair Hearings)
- **Confidential Shelter Fraud, Waste & Abuse Reporting** (NYC Department of Investigation / DOI, NYS Attorney General Charities Bureau & Public Corruption, NYS Comptroller, NYC Comptroller)

## Quick Start (Residents & Advocates)
1. Open `index.html` (or open any pack in `packs/`):
   - `packs/aces-place-full.md` — Ace's Place + LGBTQI+ DHS + General NYC Shelter + Fraud Reporting
   - `packs/nyc-dhs-lgbtqi.md` — All NYC LGBTQI+ / TGNC DHS Shelters + General + Fraud Reporting
   - `packs/nyc-dhs-general.md` — General NYC DHS / HRA Shelter System + Fraud Reporting
   - `packs/nyc-shelter-fraud.md` — Focused Confidential Fraud, Waste, Abuse & Retaliation Pack
2. Tap **Copy Pack**, paste it as Message 1 into any free AI chat, and answer the anonymized intake (never paste SSNs or raw legal deadnames).
3. Copy the drafted benefits sweep, grievance, Ombudsman email, Fair Hearing request, or DOI/OAG fraud tip, fill in `[BRACKETED]` fields offline, and submit.

## Make It Easily Findable by Free AI Models (60-Second Deploy)
See `DEPLOY-AND-INDEX.md` for the exact checklist:
1. **GitHub + GitHub Pages** (Settings -> Pages -> Deploy from `main` / `/ (root)`) OR drag this zip straight onto **Netlify Drop** / **Cloudflare Pages**.
2. Add GitHub **Topics** (`nyc-dhs`, `aces-place`, `cityfheps`, `nyc-homeless-rights`, `lgbtqi-shelter`, `llms-txt`, `nyc-doi`).
3. Submit your live URL + `sitemap.xml` to **Google Search Console** AND **Bing Webmaster Tools** (ChatGPT Search and several free models pull directly from Bing + Google).

*Not legal advice. Built from verified NYC.gov, NYS OTDA, NYS OAG, NYS Comptroller, Legal Aid Society, and Center for Constitutional Rights public sources.*

## Architecture & Civic-Ops Engineering
- **Deterministic Build Pipeline (`scripts/build_packs.py`):** Compiles structured YAML rulebooks (`rules/*.yaml`) and modular Markdown templates (`templates/**/*.md`) into four single-paste LLM packs (`packs/*.md`), a flat `llms-full.txt`, a machine-readable JSON database (`database/nyc-shelter-benefits-db.json`), `sitemap.xml`, and an offline-capable static UI (`index.html`).
- **Zero-Backend, Zero-Tracker Privacy:** Self-hosted static assets only, `<meta name="referrer" content="no-referrer">`, strict Content Security Policy (`<meta http-equiv="Content-Security-Policy">`), and zero third-party analytics or external CDN calls.
- **Search & AI Discoverability:** `robots.txt` explicitly permits search and AI retrieval crawlers (`Googlebot`, `Google-Extended`, `OAI-SearchBot`, `GPTBot`, `Claude-SearchBot`, `Claude-User`, `ClaudeBot`, `PerplexityBot`), paired with `llms.txt`, Schema.org `Dataset` JSON-LD, Google Search Console, and Bing IndexNow support.

## GitHub Pages Privacy & Legal Safe-Harbor Checklist
- **Commit Hygiene:** Enable *Keep my email addresses private* and *Block command line pushes that expose my email* in GitHub Email Settings, and commit exclusively with your ID-based `@users.noreply.github.com` address (zero PII in git history).
- **NY UPL Safe Harbor (`NY Judiciary Law § 478`):** General statutory summaries and blank self-help templates only (*NYCLA v. Dacey*); do not offer individualized legal advice or case strategy via GitHub Issues or email.
- **Fair Report & Whistleblower Notice (`NY Civil Rights Law § 74`, `NY Labor Law § 740`):** Anchor any named-entity facts strictly to official public records; this static site is not a government agency or "public body" and does not toll statutory deadlines.


## v3.0 Interactive Client-Side Modules (Zero-Backend, Zero-Telemetry)
- `modules/cityfheps-calc.html` + `data/cityfheps-2026.json`: 2026 `DSS-8r (E)` payment standards, utility deductions, active supplements, and expired signing-bonus flag (`connect-src 'none'`).
- `modules/hazard-lookup.html`: Live NYC Planning GeoSearch v2 + Socrata Open Data audit (`wvxf-dwi5`, `ygpa-z7cr`, `eabe-havv`, `erm2-nwe9`, `wz6d-d3jb`, `5uac-w243`).
- `modules/fare-soi-logger.html`: Local Web Crypto SHA-256 FARE Act (`Local Law 119`) & SOI discrimination evidence logger (`connect-src 'none'`).
- `modules/ada-notice-gen.html`: Written-only ADA Title II / Section 504 / NYCHRL `§ 8-107(15)` accommodation notice generator with `N.Y. Judiciary Law § 478` safe-harbor footer (`connect-src 'none'`).


## v4.0 Update (Dec. 25, 2026) — Live Browser Mirror & $0 Butler Single-Room -> Hotel Transfer
- **Live Web App (GitHub Pages):** https://xrw3331.github.io/nyc-shelter-rights-kit/
- **New Template:** `templates/demands/butler-single-room-hotel-transfer-and-clinician-letter.md` (included inside `aces-place-full.md`, `nyc-dhs-lgbtqi.md`, and `nyc-dhs-general.md` packs).
- **Updated Rulebooks (`last_verified: 2026-12-25`):** `Form DSS-8r` gross-vs-net electric utility deduction, 12-mo vs. 14-mo lease trap, `WholeYouNYC` `1115 HRSN` RTT/dual-condition routing, 2027 NY SSI/SSP (`$1,116/mo`) + Jan. 4 HEAP -> `$306/mo` max SNAP, `NY POL § 87(1)(c)` `<2-hr = $0.00` electronic FOIL rule, and Marsha's House + CAMBA Magnolia House public identifiers.

## v4.1 Update (Dec. 26, 2026) — Anti-Baiting, Personal Staff/Guard Liability & `T-60m` CCTV Hold
- **New Template:** `templates/demands/anti-baiting-staff-liability-and-60min-cctv-hold.md` (included in `aces-place-full.md`, `nyc-dhs-lgbtqi.md`, and `nyc-dhs-general.md`).
- **Covers:** Provocation-to-transfer defense (`18 NYCRR § 491.12`), individual NYS DOS security-guard card revocation (`NY GBL Art. 7-A, §§ 89-g, 89-l`), non-indemnified individual retaliation exposure (`42 U.S.C. § 3617`, `NYC Admin. Code § 8-107(6)–(7)`), and the blank `T-60m` to `T+15m` pre-incident CCTV/food/pass preservation hold under *Barnes v. Felix*, `605 U.S. 73 (2025)`, `FRCP 37(e)`, and `CPLR § 3126`.
- **Companion Repo (Psych / K-12 / Payday Extortion / Ambient-AI-Scribe Shield):** https://xrw3331.github.io/institutional-autonomy-shield/

## v4.2 Update (Dec. 27, 2026) — Menu-vs-Served-Tray Parity, Anti-Peer-Bullying Single-Room RA, CCHR Guardrail & Global 11-Region Network
- **New Template:** `templates/demands/menu-vs-served-meal-and-peer-bullying-single-room-ra.md` (included in all 4 compiled packs: `aces-place-full.md`, `nyc-dhs-lgbtqi.md`, `nyc-dhs-general.md`, `nyc-shelter-fraud.md`).
- **Election-of-Remedies Guardrail:** Updated `rules/nyc-dhs-lgbtqi.yaml`, `prompts/system-guardrails.md`, and `templates/reports/cchr-and-legal-aid-tier3.md` highlighting the permanent court-bar risk under `NY Exec. Law § 297(9)` / `NYC Admin. Code § 8-502(a)` before filing administrative CCHR/NYSDHR charges.
- **Peer-Harassment Bypass (*Francis II*):** Documents direct `FHA § 3604(f)(3)(B)` / `NYCHRL § 8-107(15)` single-room RA denial, `42 CFR § 441.301(c)(4)(vi)(B)`, and `18 NYCRR §§ 491.10, 491.15` duties.

### Global 11-Region Citizen-Shield Directory (CC0-1.0)

| Region / Hub | Live Offline-Ready Web App | Public Google Doc Guide |
| :--- | :--- | :--- |
| **Universal 50-State & Global Hub** | [Institutional Autonomy Shield v2.2](https://xrw3331.github.io/institutional-autonomy-shield/) | [GitHub Source](https://github.com/xrw3331/institutional-autonomy-shield) |
| **NYC & New York State (`US-NY`)** | [nyc-shelter-rights-kit v4.2](https://xrw3331.github.io/nyc-shelter-rights-kit/) | [NYC Public Guide Doc](https://docs.google.com/document/d/11RgFC3c6n6eGHvLrOtFt5uGN_9n92c6k8PunnwDD3T4/edit) |
| **Chicago & Illinois (US-IL)** | [chicago-il-shelter-autonomy-kit](https://xrw3331.github.io/chicago-il-shelter-autonomy-kit/) | [Public Guide Doc](https://docs.google.com/document/d/1aOMhPvshvsx5Z7eGVnP97cTSHcp52rGSCtZ92zJzsIM/edit) |
| **California — SF & LA (US-CA)** | [california-shelter-autonomy-kit](https://xrw3331.github.io/california-shelter-autonomy-kit/) | [Public Guide Doc](https://docs.google.com/document/d/13ArwHyB38XQgXTOofUtVdvCF-nc7xuLtR7BkFumgbxk/edit) |
| **Texas (US-TX)** | [texas-shelter-autonomy-kit](https://xrw3331.github.io/texas-shelter-autonomy-kit/) | [Public Guide Doc](https://docs.google.com/document/d/1QXpSsuwoUyI5sQqd750ANMcyyokiVBD0GeAoSoCgt0g/edit) |
| **Seattle, WA & Oregon (US-WA-OR)** | [seattle-wa-shelter-autonomy-kit](https://xrw3331.github.io/seattle-wa-shelter-autonomy-kit/) | [Public Guide Doc](https://docs.google.com/document/d/1VFGfC7QDTq0uhqdmn3ccVx2t92fTOfUyOLVcYWuqlgo/edit) |
| **Colorado (US-CO)** | [colorado-shelter-autonomy-kit](https://xrw3331.github.io/colorado-shelter-autonomy-kit/) | [Public Guide Doc](https://docs.google.com/document/d/1w2-532DkdXoGr7jun6EfQAfcO5phhoGILZtZnYUxmgk/edit) |
| **D.C., Philadelphia & Boston (US-DC-PA-MA)** | [dc-pa-ma-shelter-autonomy-kit](https://xrw3331.github.io/dc-pa-ma-shelter-autonomy-kit/) | [Public Guide Doc](https://docs.google.com/document/d/1OYm2yvzDqNWIN_KPWkTy_BfSYhxTJtPQsf9pVw6ttVw/edit) |
| **European Union & EEA (EU-EEA)** | [eu-eea-autonomy-and-housing-kit](https://xrw3331.github.io/eu-eea-autonomy-and-housing-kit/) | [Public Guide Doc](https://docs.google.com/document/d/1Wk6RAKxgWHsP1bMnUgZBFcPqZ1kF57UPtRqXfOCJvBc/edit) |
| **United Kingdom (UK)** | [uk-shelter-and-mha-autonomy-kit](https://xrw3331.github.io/uk-shelter-and-mha-autonomy-kit/) | [Public Guide Doc](https://docs.google.com/document/d/1nRq7VZrTiojefQ_-tthYKyzOxej7Pn7IN4wpKBJNReE/edit) |
| **Canada (CA)** | [canada-housing-and-phipa-autonomy-kit](https://xrw3331.github.io/canada-housing-and-phipa-autonomy-kit/) | [Public Guide Doc](https://docs.google.com/document/d/103-s7hyfU4rMb01srozznxp74YN9-An0IT-e4xmsn0Y/edit) |
| **Australia & NZ (AU-NDIS)** | [australia-ndis-and-housing-autonomy-kit](https://xrw3331.github.io/australia-ndis-and-housing-autonomy-kit/) | [Public Guide Doc](https://docs.google.com/document/d/1Fxswl9eh0gnCUOjKENSTpX6wRbPjAF6igeW1qfMg_wU/edit) |
