# Comment coverage matrix vs. our five findings (docket USCBP-2026-1058)

Built 2026-12-06 from 166 comments plus 142 extracted attachments (1,674 pages). Method: regex triage on every comment (`scripts/coverage_matrix.py`, `scripts/snip.py`, counts in `analysis/I_comment_features.csv`), then reading the matching passages. **Limits:** four attachments were scanned images; I read them by eye on 2026-12-06 (see the last section); tier-1 filings were read at the passages the triage flagged, not every page; "None" means no hit in the extracted text.

Our findings: **F1** mirror-gap is mostly structural (Q1, Q10, Q11); **F2** change-from-baseline rule beats level rule; **F3** China gap shift does not scale with tariff exposure; **F4** risk-ranked-only requests bias the violation rate, a random floor with weights fixes it (Q3, Q20); **F5** identifier coverage/MID uniqueness is uneven (Q24-28, Q37-44). Also tracked: TFA 10.2.3 vs. 19 USC 1508/1509, CMAA coverage, Q62 tiered costs.

## Tier 1: filers read in detail

| ID | Filer | Questions covered | Overlap | Exact claim / number to cite or differentiate from |
|---|---|---|---|---|
| 0100 | Dun & Bradstreet | Q3, Q10, Q24-45, CTPAT | F5 Partial (qualitative) | MID "not unique to an entity... same manufacturer can have many MIDs, and different manufacturers can share one" (matches Kamal & Monarch, no numbers). Q10: differences between export and import values "are expected and often legitimate" (F1, qualitative). Claims 650M+ entities in 220+ countries; "most foreign manufacturers... already have a D-U-N-S Number"; free to obtain. **No per-country coverage figures.** Cross-references DUNS to LEI/GLN/EORI/VAT. |
| 0101 | AAEI | Q3, Q10, Q13, Q20, Q62 | F1 Partial (qualitative); F4 None | "Differences in reported values do not inherently indicate customs violations." Opposes randomized requests; Q20: no randomization within a defined high-risk category. Points to CMAAs for focused requests. Disruption costs $200,000-$500,000 per container. No data. |
| 0094 | Aerospace Industries Association | Q20-23, Q62 | None | Calls for quantified cost analysis; no numbers; no mirror, sampling, or identifier content. |
| 0137 | U.S. Chamber of Commerce | Q3, Q12-13, Q19-21, Q24-45 | F5 Partial (qualitative); TFA/China law Direct (non-quantitative) | MID "neither unique nor readily verifiable, and lacks a registry or validation mechanism." Opposes randomization; China Data Security Law barrier; reciprocity. No numbers. |
| 0141 | Sayari | Q24, Q37-46 | F5 Partial (qualitative) | MID varies with name rendering and transliteration; LEI Level 2 parent data "self-attested," reported only above the accounting-consolidation threshold, stops at first parent without an LEI. Argues identifiers establish continuity, not control. No coverage counts. |
| 0162 | GS1 US | Q25, 26, 28, 29, 37-42, 45, 49, 53, 55 | F5 None (no data) | GLN identifies legal entity, function, or physical location depending on assignment; asks CBP to define use case first. No coverage or collision statistics. |
| 0099 | AEBA | Q2-3, Q9, Q12-13, Q16 | TFA/1509 **Direct**; CMAA Partial; F4 Partial | Proposes core export data plus reference number at entry, "keep the record, for all importers," added "to CBP's published list of entry records (19 U.S.C. 1509(a)(1)(A) and (e); 19 CFR part 163)" with a truthful-statement safe harbor so "no penalty under 19 U.S.C. 1509(g) arises for a document the importer never had"; asks CBP to test it "against Article 10.2.3." Random review "gives CBP a baseline non-compliance rate." Cites CMAAs (credits 0068, 0082). **No sample sizes.** |
| 0089 | The Native Claim Firm | Q1-13, statutory table | F4 Partial; 1509 Partial | "Publish the method and sample size"; random sample is "a statistical tool" that "works only if... the sample is large enough." Statutory-source table for each proposed requirement; says CBP already has 1509 production power. TFA cited "as consistency points, not as a legal bar." |
| 0048 | Ron Capranos | Q3, Q9, Q12-13 | F4 Partial; TFA Direct | Random review as supplement; "I do not have sufficient statistical... expertise to recommend... sample size." Reference number plus government-to-government verification "consistent with WTO TFA Articles 10.2.3 and 12." |
| 0117 | Alec Snelling | Q3, Q62 | F4 Partial | "Randomly select a statistically valid sample each quarter, stratified by country, commodity, and importer risk," publish design and aggregate discrepancy rate. No numbers. |
| 0097 | CENCIT | Q3, Q12-13 | F4 Partial; TFA Partial | Separates recordkeeping verification ("requires only small samples") from measuring non-compliance ("statistically valid samples"); publish aggregate results. No numbers. |
| 0149 | Outdoor Industry Association | Q3, Q4, Q12 | 1509 Partial; F4 None | Making export declarations produce-on-demand records "would expose importers to penalties under 19 U.S.C. 1509(g) for failing to produce documents they never had." Randomization "adds unpredictability" without helping. |
| 0040 | Anonymous | Q9-13 | TFA Direct | Cites TFA 10.2.3 as a provision the US proposed. |
| 0136 | Anonymous | general | TFA Partial | One line: rule "violates the Trade Facilitation Agreement." |
| 0068 | Anonymous | Q9, Q12-13 | CMAA Partial | Verification should go through "existing CMAAs." No partner list. |
| 0082 | Jac. Vandenberg | Q10, Q13 | F1 Partial (qualitative); CMAA Partial | Value differences "may reflect legitimate differences in what the two countries ask filers to report"; use customs-to-customs cooperation. |
| 0071 | HNI Corporation | Q10 | F1 Partial (qualitative) | "Discrepancies between export and import values should not automatically be treated as indicators of noncompliance." |
| 0092 | PCPC | trade statistics | None | Uses Comtrade/DataWeb only for cosmetics export totals; not a mirror-gap analysis. |
| 0013 | Anonymous | Q1-3, Q10 | F4 Partial (idea) | Suggests CBP review "a representative sample of prior matters" to learn how often declarations were produced. Different design question. |
| 0142 | Intel | Q3 | F4 Partial | Opposes randomization as a condition of entry; offers "a limited, statistically valid sample... post-entry review" for a baseline. |
| 0095 | Bernhardt Furniture | Q3 | F4 Partial | "Randomized requests should be statistically valid, be limited to a small percentage." |
| 0026 | EcoWise Logistics | Q24-28, Q62 | Q62 Partial | Claims "$3,500-$8,000 per year for a D-U-N-S or LEI identifier plus $15-$40 per shipment to get documents." **Contradicts D&B's "free to obtain."** Unsourced. |
| 0129, 0055, 0051 | De Maison; Center for Modern Commerce Policy; LOG-NET | Q62 | Q62 Partial | $120 per entry for translation (about $43,485 per year); broker fee $250 per entry; tracking tools $2-$50 per container. Single-firm anecdotes; none tiered by filing frequency. |

## Tier 2: targeted scan of the remaining comments (feature hits across all 166)

| Feature | Comments with a hit | Reading |
|---|---|---|
| Mirror data or trade-data discrepancies | 5 (0060, 0071, 0092, 0100, 0101) | Only qualitative statements that differences are expected; **none computes a gap**. |
| Baseline-change flagging rule | 0 real hits (0014, 0088, 0102 matched "baseline" in other senses) | **None.** |
| Tariff or duty-rate dose-response | 0 | **None.** |
| Inverse-probability weighting, sample sizes, selective-labels bias | 8 pattern hits, 0 substantive | Conceptual calls for "statistically valid" samples only. **None gives a design comparison or bias magnitudes.** |
| Stratified sampling | 0041, 0077, 0100, 0114, 0117 | Mentioned as a goal, no parameters. |
| TFA 10.2.3 | 0040, 0048, 0089, 0097, 0099, 0136 | Covered; 0040/0048/0099 are the substantive ones. |
| 19 USC 1509(a)(1)(A) | 0099 (proposes it), 0149 (penalty risk), 0089 (statutory table), 0164, 0028, 0117 | **Not novel**: see note below. |
| MID uniqueness | 0013, 0041, 0123, 0129, 0130, 0137, 0140, 0141, 0144, 0148, 0149 | Echo the ANPRM wording or make qualitative points. **No collision or fragmentation statistics.** |
| LEI | 38 comments | No country coverage numbers; no lapse statistics. |
| GBI vendors (DUNS, GLN, GS1, Altana, Sayari) | 47 comments | Vendor claims are global totals (D&B 650M entities). **No filing from Altana or GLEIF found among filer names.** |
| Tiered small-entity ISF-style costs | 0 | Only anecdotal per-entry figures (see 0129, 0055, 0051, 0026, 0101). |

## What this changes in the draft

1. **TFA/1509 point is not unique.** AEBA (0099) already proposes listing core export data under 1509(a)(1)(A) with a truthful-statement safe harbor and asks CBP to test against Art. 10.2.3; OIA (0149) flags 1509(g) exposure. Our narrower inference (a 1509(a)(1)(A) listing makes the record "required," weakening the "not a requirement for importation" defense) is a counter-reading to AEBA, and should be framed that way and credit both.
2. **CMAA is mentioned** by 0068, 0082, 0099, 0101. Our addition is the verified partner list and the gaps (no entry for Thailand, Cambodia, Switzerland, Italy except via the EC).
3. **No one has quantified** F1-F4 or the LEI coverage; D&B/GS1/Sayari make global or qualitative claims.
4. **Vendor contrast to flag:** D&B ("most foreign manufacturers already have a D-U-N-S Number," "free to obtain") is a global claim with no per-country figures; our LEI counts show thin active coverage in Vietnam (206) and Cambodia (12) for LEIs specifically. D&B's claim concerns D-U-N-S, not LEIs, so it is a gap in evidence, not a contradiction. 0026's cost claim ($3,500-$8,000 per year for a D-U-N-S or LEI) conflicts with D&B's "free" and with GLEIF's published fees, which I have not verified.
5. **Scanned attachments, now read (no change to conclusions):** 0006 att. 2 is a photograph of shipping containers; 0018 att. 1 is a diagram of a container-inspection camera system (IP cameras, license-plate reader, "SecurOS server"); 0121 att. 5 is an unrelated June 2025 housing-grant non-selection letter to the CNMI Growers Association; 0108 (M&B Metal Products) is a real comment whose original upload was corrupted and was replaced by 0153 (readable text, already in the corpus). M&B (0153) favors risk-based selection over random document requests (Q3) and documentation for every shipment in a designated high-risk category (Q20); it describes EAPA/evasion cases involving Malaysia, Laos, India, Thailand, and Cambodia. It contains no mirror-gap, sampling-design, identifier-statistics, or cost-tier content. The other 0108 attachment pages (2-11 of each PDF) were not read separately because 0153 replaces them.
