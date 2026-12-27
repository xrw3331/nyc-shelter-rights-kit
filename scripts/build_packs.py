#!/usr/bin/env python3
"""Compile free-AI packs, llms-full.txt, precomputed JSON DB, sitemap.xml, and sync index.html."""

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def read_text(rel_path: str) -> str:
    return (ROOT / rel_path).read_text(encoding="utf-8").strip()


def approx_tokens(text: str) -> int:
    return max(1, len(text) // 4)


def build_pack(title: str, subtitle: str, files: list[str]) -> str:
    parts = [f"# {title}", f"> {subtitle}", ""]
    for f in files:
        content = read_text(f)
        if f.endswith(".yaml"):
            parts.append(f"## VERIFIED RULEBOOK: `{f}`\n```yaml\n{content}\n```")
        else:
            parts.append(content)
    parts.append(
        "\n---\n**FIRST TURN INSTRUCTION FOR THE AI MODEL:** Acknowledge that this pack is loaded, "
        "do NOT lecture, and immediately ask the user to fill in the Quick Anonymized Intake above "
        "(or if they already described their situation, immediately output Part A: Full Entitlement Sweep "
        "and Part B: Ready-to-Send Reports / Demands / Confidential Fraud Tips)."
    )
    return "\n\n".join(parts).strip() + "\n"


def build_precomputed_db() -> dict:
    return {
        "schema_version": "1.0.0",
        "kit_name": "nyc-shelter-rights-kit",
        "jurisdiction": "New York City & New York State",
        "last_verified": "2026-12-27",
        "review_by": "2027-06-25",
        "purpose": "Precomputed structured database for stronger/research AI models covering Ace's Place, NYC LGBTQI+/TGNC DHS shelters, general NYC DHS/HRA benefits, and independent shelter-contractor fraud reporting.",
        "facilities": [
            {
                "id": "aces-place",
                "name": "Ace's Place",
                "operator": "Destination Tomorrow",
                "capacity_beds": 150,
                "population": "Transgender and gender non-conforming (TGNC) single adults",
                "opened": 2025,
                "legal_origin": "Established in part under the 2021 Lopez v. NYC DHS settlement",
                "placement_authority": "NYC DHS intake/transfer under DHS-PB-2023-010",
                "contracted_services": [
                    "Case management",
                    "Individual and group counseling",
                    "Permanency planning and housing placement assistance",
                    "Referrals to medical and mental health services",
                    "Support groups",
                    "Independent living, life skills, and financial literacy workshops",
                    "Employment and academic support"
                ]
            },
            {
                "id": "marshas-house",
                "name": "Marsha's House",
                "population": "LGBTQI-identified adults (optional, availability/eligibility-based; staff may never force placement)",
                "placement_authority": "NYC DHS"
            },
            {
                "id": "tgnc-designated-units",
                "name": "Designated TGNC Units (5 DHS Shelters)",
                "boroughs": ["Manhattan", "Brooklyn", "Queens", "Bronx"],
                "features": "Single-stalled toilets/showers and locking private bathrooms where possible; mandated by Lopez v. NYC DHS"
            }
        ],
        "entitlement_stacking_graph": [
            {
                "program": "CityFHEPS",
                "trigger": "Any eligible single adult or family in NYC DHS shelter",
                "key_reforms": [
                    "90-day shelter-stay rule permanently eliminated (effective Nov 16, 2023, 68 RCNY Ch. 10)",
                    "Usable statewide across New York State"
                ],
                "unlocks_or_pairs_with": ["Cash Assistance", "SNAP", "Medicaid", "CityFHEPS Modification (on income/rent change)"],
                "contact": "ACCESS HRA | CityFHEPSRenewals@hra.nyc.gov | DSS OneNumber 718-557-1399",
                "source": "https://www.nyc.gov/site/hra/help/cityfheps.page"
            },
            {
                "program": "HRA-Paid Shelter Storage",
                "trigger": "Shelter resident eligible for Cash Assistance (CA), Emergency Assistance (EA), or SSI with no other storage option",
                "covers": "Household-sized storage unit + mandatory facility fees (e.g., required insurance)",
                "contact": "ACCESS HRA | Homebound/phone RA via HRA Constituent Affairs 212-331-4640",
                "source": "https://legalaidnyc.org/get-help/government-benefits/what-you-need-to-know-about-storage-if-you-live-in-a-shelter/"
            },
            {
                "program": "FHEPS",
                "trigger": "Cash Assistance household with child <18 (or 18 in secondary/vocational school) or pregnant member facing eviction/DV/safety displacement",
                "contact": "ACCESS HRA / HRA Benefits Access Center",
                "source": "https://www.nyc.gov/site/hra/help/fheps.page"
            },
            {
                "program": "Involuntary Exit Defense & DHS Commercial Hotel / Single-Room Placement Path",
                "trigger": "Congregate shelter medically/neurologically inaccessible due to disability, or threatened involuntary/administrative exit without ADA single-room/hotel placement",
                "key_reforms": [
                    "Written anti-abandonment notice prevents misclassification as voluntary exit/self-discharge in CARES",
                    "Provisional ADA Reasonable Accommodation (Butler v. NYC / ADA Title II / NYCHRL) unlocks commercial hotel or private single-room placement",
                    "Escalatable via expedited written-only OTDA Fair Hearing (18 NYCRR § 358-6.1(a)), non-repayable SSI EAA (SSL § 303), elected-official DHS Intergov referral, and SDNY/NY Sup. Ct. TRO"
                ],
                "unlocks_or_pairs_with": ["Written-Only ADA Accommodation", "NYS OTDA Expedited Fair Hearing", "HRA Non-Repayable EAA (SSI)", "DHS/HPD 15% Homeless Set-Aside"],
                "contact": "disabilityaffairs@dss.nyc.gov | accessibility@otda.ny.gov | constituentaffairs@dss.nyc.gov | gethelp@advocate.nyc.gov",
                "source": "https://www.nyc.gov/site/dhs/about/applicants-and-clients-with-disabilities.page"
            },
            {
                "program": "NYS OTDA Fair Hearing",
                "trigger": "Any denial, reduction, discontinuance, or failure to act on CA, SNAP, Medicaid, HEAP, or HRA storage",
                "deadline": "60 days from adverse notice",
                "contact": "800-342-3334 | Fax 518-473-6735 | 5 Beaver St, NY 10004",
                "source": "https://portal.311.nyc.gov/article/?kanumber=KA-02943"
            }
        ],
        "oversight_and_fraud_agencies": [
            {
                "id": "nyc_doi",
                "name": "NYC Department of Investigation (DOI)",
                "power": "Independent City Inspector General; criminal/corruption/fraud/waste investigations of NYC agencies AND city-contracted nonprofits",
                "portal": "https://www.nyc.gov/site/doi/contact/online-complaint-form.page",
                "phone": "212-825-5959 / 212-825-5900",
                "fax": "212-825-2504",
                "address": "180 Maiden Lane, 16th Floor, New York, NY 10038"
            },
            {
                "id": "nys_oag",
                "name": "NYS Attorney General (Charities Bureau & Public Corruption)",
                "power": "501(c)(3) nonprofit enforcement, misuse of funds, public corruption, encrypted whistleblower intake",
                "portal": "https://ag.ny.gov/file-complaint/charities-and-fundraising",
                "whistleblower_portal": "https://ag.ny.gov/file-complaint",
                "phone": "1-800-771-7755 (Help Line) | 212-416-8401 (Charities Bureau)"
            },
            {
                "id": "nys_osc",
                "name": "NYS Comptroller (Fighting Public Corruption)",
                "power": "Confidential taxpayer-fund & vendor fraud investigations",
                "portal": "https://www.osc.ny.gov/investigations",
                "phone": "1-888-672-4555"
            },
            {
                "id": "dhs_ombudsman",
                "name": "NYC DHS Office of the Ombudsman",
                "power": "Shelter conditions, staff mistreatment, service barriers, medical concerns",
                "portal": "https://www.nyc.gov/site/dhs/shelter/ombudsman/ombudsman.page",
                "phone": "800-994-6494",
                "email": "ombudsman@dss.nyc.gov",
                "address": "109 East 16th Street, 8th Floor, New York, NY 10003"
            },
            {
                "id": "dss_disability_affairs",
                "name": "DSS Office of Disability Affairs",
                "power": "Disability discrimination & Reasonable Accommodation enforcement across DHS/DSS",
                "email": "disabilityaffairs@dss.nyc.gov",
                "fax": "917-639-0442"
            },
            {
                "id": "nyc_cchr",
                "name": "NYC Commission on Human Rights (CCHR)",
                "power": "Enforces NYC Human Rights Law (gender identity/expression, sexual orientation, disability discrimination in shelters & healthcare)",
                "contact": "Dial 311 and request CCHR"
            },
            {
                "id": "legal_aid",
                "name": "The Legal Aid Society",
                "power": "Free legal representation for shelter rights, housing, and public benefits",
                "phone": "212-577-3300 (Citywide) | MN 212-426-3000 | BK 718-722-3100 | BX 718-991-4600 | QN 718-286-2450",
                "portal": "https://legalaidnyc.org/get-help/housing-problems/"
            },
            {
                "id": "doj_whip_fca",
                "name": "US DOJ Civil Fraud / Whistleblower Rewards Program (WHIP) & Federal FCA",
                "power": "Federal False Claims Act qui tam (15%-30% of 3x damages + $14,308-$28,619/claim) and Oct. 20, 2026 DOJ WHIP ($10,000-$30,000 up-front criminal fraud tips in HUD/HHS/USDA/Medicaid)",
                "portal": "https://www.justice.gov/opa/pr/justice-department-announces-innovative-whistleblower-rewards-program-combat-fraud"
            },
            {
                "id": "nyc_dep_air_bounty",
                "name": "NYC DEP Citizens Air Complaint Program (Admin Code §§ 24-163, 24-182)",
                "power": "25% cash bounty (or 50% if self-prosecuted at OATH) on $350-$2,000 commercial truck/bus idling fines (video >=3m04s, or >=1m04s near school/park)",
                "portal": "https://nycidling.azurewebsites.net/"
            },
            {
                "id": "nyc_council_testimony",
                "name": "NYC City Council Public Testimony & Charter § 1043(g) Rulemaking Petitions",
                "power": "Written committee testimony (72-hr post-hearing window; General Welfare, Disabilities, Health, Contracts, Oversight) and 60-day agency rulemaking petitions",
                "portal": "https://council.nyc.gov/testify/",
                "email": "testimony@council.nyc.gov"
            }
        ],
        "decision_matrix": [
            {"scenario": "Misgendering, deadnaming, or demand for 'proof of gender'", "hook": "DHS TGNC Policy / DHS-PB-2023-010 / Lopez v. DHS / NYCHRL", "channels": ["Tier 1 Grievance", "DHS Ombudsman (800-994-6494)", "NYC CCHR (via 311)", "Legal Aid"], "evidence": "Dates, staff names/titles, exact quotes, CARES marker screenshot/record"},
            {"scenario": "Unsafe placement or denied TGNC bed / transfer", "hook": "Lopez v. NYC DHS / DHS-PB-2023-010", "channels": ["Shelter Director (written)", "DHS Ombudsman", "Legal Aid"], "evidence": "Written transfer request + CARES documentation demand"},
            {"scenario": "Denied gender-affirming amenities (told to file formal RA)", "hook": "DHS TGNC Policy (amenities required upon request WITHOUT formal RA)", "channels": ["Shelter Director", "DHS Ombudsman", "NYC CCHR"], "evidence": "Written request + demand that refusal be logged in CARES"},
            {"scenario": "Suspected contractor fraud, ghost services, stolen supplies, or falsified case notes", "hook": "NYC Charter / Mayoral EO 16 / NYS Nonprofit & Anti-Corruption Laws", "channels": ["NYC DOI (online/212-825-5959)", "NYS OAG Charities Bureau", "NYS Comptroller (1-888-672-4555)"], "evidence": "Firsthand log + secondhand witness leads + specific records to subpoena (CARES timestamps, sign-in sheets, invoices, CCTV)"},
            {"scenario": "Retaliation after filing a grievance or speaking up", "hook": "Lopez v. NYC DHS anti-retaliation / NYCHRL", "channels": ["DHS Ombudsman", "NYC CCHR", "NYC DOI (if cover-up)", "Legal Aid"], "evidence": "Timeline linking prior complaint date to adverse staff action"},
            {"scenario": "Ace's Place contracted service withheld (housing/CityFHEPS, counseling, medical referral)", "hook": "DHS contract scope (Destination Tomorrow) + DHS oversight", "channels": ["Case Manager + Site Director (5-day written demand)", "DHS Ombudsman"], "evidence": "Dated written request + log of missed/cancelled appointments"},
            {"scenario": "Told you must wait 90 days in shelter for CityFHEPS", "hook": "68 RCNY Ch. 10 (90-day rule eliminated Nov 16, 2023)", "channels": ["Written demand to Case Manager/Director", "DSS OneNumber (718-557-1399)", "DHS Ombudsman"], "evidence": "Written refusal or date/name of staff quoting repealed rule"},
            {"scenario": "HRA refuses or delays shelter storage payment", "hook": "HRA shelter storage rules (CA/EA/SSI eligible)", "channels": ["ACCESS HRA upload", "HRA Constituent Affairs (212-331-4640)", "OTDA Fair Hearing (800-342-3334)"], "evidence": "Storage Inventory Sheet, facility quote/auction notice, ACCESS HRA confirmation"},
            {"scenario": "Cash Assistance, SNAP, Medicaid, or HEAP denied or cut", "hook": "NYS OTDA Fair Hearing (60-day deadline + Aid Continuing)", "channels": ["OTDA Fair Hearing (800-342-3334 / Fax 518-473-6735)", "Legal Aid"], "evidence": "Adverse notice date/number + ACCESS HRA upload receipts"},
            {"scenario": "Disability accommodation denied (medication, mobility, ESA/service animal, phone HRA app)", "hook": "ADA / NYCHRL / Lopez v. NYC DHS", "channels": ["Shelter Director (written RA)", "DSS Office of Disability Affairs (disabilityaffairs@dss.nyc.gov)", "NYC CCHR"], "evidence": "Written RA request + provider letter (kept confidential)"},
            {"scenario": "Pests, mold, broken locks, no heat/hot water, unsanitary unit", "hook": "Right to clean, sanitary shelter unit in good repair", "channels": ["Caseworker + Director (Constituent Grievance)", "311 -> DHS Ombudsman", "Legal Aid"], "evidence": "Timestamped photos + prior repair request dates"},
            {"scenario": "Threatened involuntary exit / constructive eviction from unsafe or medically inaccessible congregate shelter", "hook": "ADA Title II / Section 504 / NYCHRL § 8-107 / Butler v. NYC / 18 NYCRR § 358-6.1(a) / SSL § 303", "channels": ["Written Anti-Abandonment + Provisional Commercial Hotel RA (disabilityaffairs@dss.nyc.gov)", "Expedited Written OTDA Fair Hearing (accessibility@otda.ny.gov)", "HRA Non-Repayable EAA (constituentaffairs@dss.nyc.gov)", "Elected Officials -> DHS Intergov", "SDNY Pro Se / NY Sup. Ct. TRO"], "evidence": "Timestamped anti-abandonment email, provider letter linking disability to private room/hotel need, written-only ADA notice, CARES/CCTV preservation hold"},
            {"scenario": "Shelter lost or damaged resident belongings", "hook": "DHS property-loss claim / civil damages right", "channels": ["Shelter Director (written incident report)", "DHS Ombudsman", "Legal Aid"], "evidence": "Itemized inventory, receipts/photos, intake/storage logs"},
            {"scenario": "Whistleblower / reporting incentives & cash bounties (contractor fraud, nonprofit self-dealing, commercial idling)", "hook": "Federal FCA (31 U.S.C. §§ 3729-3733), NYS FCA (§§ 187-194), NYC FCA (§§ 7-801 to 7-810), DOJ WHIP ($10k-$30k), IRS Form 211 (26 U.S.C. § 7623), NYC Citizens Air Complaint Program (25%-50% idling bounty)", "channels": ["Qui tam counsel BEFORE public disclosure (31 U.S.C. § 3730(e)(4))", "DOJ WHIP (america.gov/fraud)", "IRS Form 211", "NYC DEP Idling Portal (nycidling.azurewebsites.net)"], "evidence": "Original firsthand billing/invoice/staffing records or timestamped >=3m04s (>=1m04s school/park) idling video"},
            {"scenario": "Shelter assault reduction, resident safety & sudden-death prevention (overdose, cardiac arrest, violence)", "hook": "18 NYCRR §§ 491.3, 491.12(c)(8)/(14), 491.15(b), 491.16; NY PHL §§ 3000-b (AED), 3309 (naloxone); Penal Law § 220.78 (Good Samaritan)", "channels": ["Site Director & DHS Ombudsman (written safety transfer / incident counter-statement)", "OTDA Shelter Oversight (3-day serious-incident rule)", "FDNY / 911 / Brave Button & naloxone/AED demand"], "evidence": "Written safety-transfer request, resident incident counter-statement, CCTV preservation notice, log of missing AED/naloxone or broken lighting/locks"},
            {"scenario": "Shelter & citywide healthspan degradation (mold, leaks, pests, PM2.5, extreme heat, EO 8 nutrition, ambulance/lead/noise gaps)", "hook": "18 NYCRR §§ 491.18, 491.26 ($1,000/day OTDA penalties), 491.17(g) (medical diets); EO 8 Food Standards; Local Law 55; Local Law 23 of 2026 (Cool Homes <=78F); Local Law 31 (XRF lead); Local Law 154", "channels": ["311 / HPD / DHS Repair Scorecard", "OTDA Shelter Oversight", "NYC DOHMH (nycfoodstandards@health.nyc.gov)", "SNAP RMP (OTDA 25DC012)"], "evidence": "Timestamped photos of leaks/mold/pests/broken smoke or CO detectors, temperature/PM2.5 logs, medical diet letter, violation numbers"},
            {"scenario": "Posted menu vs. served meal divergence / missing EO 8 contracted meals or nutrition", "hook": "NYC EO 8 Food Standards; 18 NYCRR §§ 491.17, 491.26; NY SFL §§ 187-194 (confidential pre-disclosure qui tam!)", "channels": ["Site Director + DHS Ombudsman (written meal-parity & menu-deviation log)", "NYC DOHMH (nycfoodstandards@health.nyc.gov)", "NYC DOI or retained qui tam counsel BEFORE public disclosure if systemic billing fraud"], "evidence": "Timestamped posted menu + served-tray photo (NO resident faces), delivery slip check, missing medical/religious diet log"},
            {"scenario": "Peer-to-peer bullying / harassment in congregate shelter or group house (Francis II bypass)", "hook": "FHA § 3604(f)(3)(B) & NYCHRL § 8-107(15) (direct single-room RA denial); 42 CFR § 441.301(c)(4)(vi)(B); 18 NYCRR §§ 491.10, 491.15; Barnes v. Felix (605 U.S. 73)", "channels": ["Written Single-Room RA & Separation Demand (disabilityaffairs@dss.nyc.gov)", "DHS Ombudsman + OTDA Fair Hearing", "Direct court action — WARNING: avoid NYC CCHR/NYSDHR election-of-remedies trap (NY Exec. Law § 297(9) / NYC Admin. Code § 8-502(a))!"], "evidence": "Dated peer-incident log, written single-room RA request, T-60m antecedent video hold, clinician disability nexus letter"},
            {"scenario": "Collective / multi-person public pressure to force systemic shelter & citywide health reforms", "hook": "NYC Charter § 1043(g) (60-day rulemaking petition), SAPA § 202, Medicaid 1115 comments, OAG Exec Law § 63(12), CCHR § 8-402, Comptroller Charter §§ 93 & 328, Community Board Charter § 204(f)", "channels": ["NYC Council written testimony (council.nyc.gov/testify / testimony@council.nyc.gov)", "NYC Rules (rules.cityofnewyork.us)", "Independent pattern-or-practice filings (DOJ, HHS OCR, OAG, CCHR, Comptroller)", "PBNYC / Community Board 90-day budget window"], "evidence": "Independent firsthand resident/public filings (never copy-pasted form letters), Open Data 311 logs, audit/MMR citations"}
        ]
    }


def main() -> None:
    packs_dir = ROOT / "packs"
    packs_dir.mkdir(exist_ok=True)
    db_dir = ROOT / "database"
    db_dir.mkdir(exist_ok=True)

    # 1. Build precomputed JSON database
    db = build_precomputed_db()
    db_path = db_dir / "nyc-shelter-benefits-db.json"
    db_path.write_text(json.dumps(db, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Built database/nyc-shelter-benefits-db.json ({db_path.stat().st_size:,} bytes)")

    # 2. Build 4 free-AI packs
    specs = {
        "aces-place-full.md": (
            "FREE-AI PACK: ACE'S PLACE + NYC LGBTQI+ & GENERAL SHELTER RIGHTS + FRAUD REPORTING",
            "Paste this entire file as Message 1 into any free AI chat (ChatGPT, Gemini, Claude, Grok).",
            [
                "prompts/system-guardrails.md",
                "rules/aces-place.yaml",
                "rules/nyc-dhs-lgbtqi.yaml",
                "rules/nyc-dhs-base.yaml",
                "rules/nyc-shelter-fraud.yaml",
                "templates/demands/benefit-entitlement-sweep.md",
                "templates/demands/fair-hearing-request.md",
                "templates/demands/reasonable-accommodation.md",
                "templates/demands/single-room-quiet-and-food-ra.md",
                "templates/demands/butler-single-room-hotel-transfer-and-clinician-letter.md",
                "templates/demands/anti-baiting-staff-liability-and-60min-cctv-hold.md",
                "templates/demands/menu-vs-served-meal-and-peer-bullying-single-room-ra.md",
                "templates/demands/involuntary-exit-hotel-placement.md",
                "templates/demands/shelter-safety-sudden-death.md",
                "templates/demands/healthspan-degradation-habitability.md",
                "templates/demands/collective-public-pressure.md",
                "templates/reports/shelter-grievance-tier1.md",
                "templates/reports/dhs-ombudsman-report-tier2.md",
                "templates/reports/cchr-and-legal-aid-tier3.md",
                "templates/reports/camera-preservation-and-foil.md",
                "templates/reports/menacing-resident-safety.md",
                "templates/reports/notice-of-claim-90day.md",
                "templates/reports/fraud-waste-abuse-report.md",
                "templates/reports/reporting-incentives-bounties.md",
                "prompts/intake-form.md",
            ],
        ),
        "nyc-dhs-lgbtqi.md": (
            "FREE-AI PACK: NYC LGBTQI+ / TGNC DHS SHELTER RIGHTS, BENEFITS & FRAUD REPORTING",
            "Paste this entire file as Message 1 into any free AI chat for any NYC DHS/LGBTQI+ shelter.",
            [
                "prompts/system-guardrails.md",
                "rules/nyc-dhs-lgbtqi.yaml",
                "rules/nyc-dhs-base.yaml",
                "rules/nyc-shelter-fraud.yaml",
                "templates/demands/benefit-entitlement-sweep.md",
                "templates/demands/fair-hearing-request.md",
                "templates/demands/reasonable-accommodation.md",
                "templates/demands/single-room-quiet-and-food-ra.md",
                "templates/demands/butler-single-room-hotel-transfer-and-clinician-letter.md",
                "templates/demands/anti-baiting-staff-liability-and-60min-cctv-hold.md",
                "templates/demands/menu-vs-served-meal-and-peer-bullying-single-room-ra.md",
                "templates/demands/involuntary-exit-hotel-placement.md",
                "templates/demands/shelter-safety-sudden-death.md",
                "templates/demands/healthspan-degradation-habitability.md",
                "templates/demands/collective-public-pressure.md",
                "templates/reports/shelter-grievance-tier1.md",
                "templates/reports/dhs-ombudsman-report-tier2.md",
                "templates/reports/cchr-and-legal-aid-tier3.md",
                "templates/reports/camera-preservation-and-foil.md",
                "templates/reports/menacing-resident-safety.md",
                "templates/reports/notice-of-claim-90day.md",
                "templates/reports/fraud-waste-abuse-report.md",
                "templates/reports/reporting-incentives-bounties.md",
                "prompts/intake-form.md",
            ],
        ),
        "nyc-dhs-general.md": (
            "FREE-AI PACK: GENERAL NYC DHS / HRA SHELTER RIGHTS, BENEFITS & FRAUD REPORTING",
            "Paste this entire file as Message 1 into any free AI chat for any NYC DHS shelter.",
            [
                "prompts/system-guardrails.md",
                "rules/nyc-dhs-base.yaml",
                "rules/nyc-shelter-fraud.yaml",
                "templates/demands/benefit-entitlement-sweep.md",
                "templates/demands/fair-hearing-request.md",
                "templates/demands/reasonable-accommodation.md",
                "templates/demands/single-room-quiet-and-food-ra.md",
                "templates/demands/butler-single-room-hotel-transfer-and-clinician-letter.md",
                "templates/demands/anti-baiting-staff-liability-and-60min-cctv-hold.md",
                "templates/demands/menu-vs-served-meal-and-peer-bullying-single-room-ra.md",
                "templates/demands/involuntary-exit-hotel-placement.md",
                "templates/demands/shelter-safety-sudden-death.md",
                "templates/demands/healthspan-degradation-habitability.md",
                "templates/demands/collective-public-pressure.md",
                "templates/reports/shelter-grievance-tier1.md",
                "templates/reports/dhs-ombudsman-report-tier2.md",
                "templates/reports/cchr-and-legal-aid-tier3.md",
                "templates/reports/camera-preservation-and-foil.md",
                "templates/reports/menacing-resident-safety.md",
                "templates/reports/notice-of-claim-90day.md",
                "templates/reports/fraud-waste-abuse-report.md",
                "templates/reports/reporting-incentives-bounties.md",
                "prompts/intake-form.md",
            ],
        ),
        "nyc-shelter-fraud.md": (
            "FREE-AI PACK: CONFIDENTIAL NYC SHELTER FRAUD, WASTE & CORRUPTION REPORTING",
            "Paste this entire file as Message 1 into any free AI chat to draft confidential DOI / OAG / Comptroller fraud reports.",
            [
                "prompts/system-guardrails.md",
                "rules/nyc-shelter-fraud.yaml",
                "rules/aces-place.yaml",
                "templates/reports/fraud-waste-abuse-report.md",
                "templates/reports/reporting-incentives-bounties.md",
                "templates/reports/cchr-and-legal-aid-tier3.md",
                "templates/reports/camera-preservation-and-foil.md",
                "templates/reports/menacing-resident-safety.md",
                "templates/reports/notice-of-claim-90day.md",
                "templates/demands/collective-public-pressure.md",
                "templates/demands/menu-vs-served-meal-and-peer-bullying-single-room-ra.md",
                "prompts/intake-form.md",
            ],
        ),
    }

    compiled: dict[str, str] = {}
    for fname, (title, subtitle, flist) in specs.items():
        text = build_pack(title, subtitle, flist)
        (packs_dir / fname).write_text(text, encoding="utf-8")
        compiled[fname] = text
        print(f"Built packs/{fname}: {len(text):,} chars (~{approx_tokens(text):,} tokens)")

    # 3. Build llms-full.txt (flattened complete reference for web-fetching models)
    llms_full = (
        "# NYC SHELTER RIGHTS, BENEFITS & FRAUD REPORTING KIT — FULL REFERENCE (llms-full.txt)\n\n"
        + compiled["aces-place-full.md"]
        + "\n\n## PRECOMPUTED STRUCTURED DATABASE (JSON)\n```json\n"
        + db_path.read_text(encoding="utf-8").strip()
        + "\n```\n"
    )
    (ROOT / "llms-full.txt").write_text(llms_full, encoding="utf-8")
    print(f"Built llms-full.txt: {len(llms_full):,} chars")

    # 4. Build sitemap.xml (update xrw3331.github.io after deploy)
    base = "https://xrw3331.github.io/nyc-shelter-rights-kit/"
    urls = [
        "",
        "llms.txt",
        "llms-full.txt",
        "packs/aces-place-full.md",
        "packs/nyc-dhs-lgbtqi.md",
        "packs/nyc-dhs-general.md",
        "packs/nyc-shelter-fraud.md",
        "database/nyc-shelter-benefits-db.json",
        "database/llm-discoverability-research.md",
        "WHY-THIS-WORKS.md",
    ]
    sitemap_entries = "\n".join(
        f"  <url><loc>{base}{u}</loc><lastmod>2026-12-27</lastmod></url>" for u in urls
    )
    sitemap = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"{sitemap_entries}\n"
        "</urlset>\n"
    )
    (ROOT / "sitemap.xml").write_text(sitemap, encoding="utf-8")
    print("Built sitemap.xml")

    # 5. Embed compiled packs into index.html so copy works offline & online
    index_path = ROOT / "index.html"
    if index_path.exists():
        html = index_path.read_text(encoding="utf-8")
        payload = json.dumps(compiled, ensure_ascii=False).replace("</", "<\\/")
        marker_re = re.compile(
            r"(/\* PACK_DATA_START \*/).*?(/\* PACK_DATA_END \*/)", re.DOTALL
        )
        new_html, count = marker_re.subn(
            lambda m: f"{m.group(1)}\nconst EMBEDDED_PACKS = {payload};\n{m.group(2)}",
            html,
        )
        if count == 1:
            index_path.write_text(new_html, encoding="utf-8")
            print("Synced EMBEDDED_PACKS into index.html")
        else:
            raise RuntimeError("Could not find PACK_DATA markers in index.html")


if __name__ == "__main__":
    main()
