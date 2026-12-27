# Evidence and code: comment on CBP docket USCBP-2026-1058

Supporting material for a public comment on U.S. Customs and Border Protection's advance notice of proposed rulemaking, *Heightened Import Disclosures for Supply Chain Visibility* (91 FR 56408, RIN 1685-AA47; comment deadline January 15, 2027). The ANPRM asks commenters for "sufficient information to recreate those calculations." This repository is that information.

Author: Alejandro Grenier, independent researcher. The views here are the author's own.

## What is here

| Path | Contents |
|---|---|
| `comment/comment.md`, `comment/Grenier_USCBP-2026-1058_comment.pdf` | The comment text and the PDF filed with it (built with `scripts/build_pdf.py`). |
| `figures/` | Figures 1 and 2 (SVG and 300-dpi PNG), made by `scripts/make_figures.py` from `analysis/G3_*.csv` and `analysis/H1_*.csv`. |
| `scripts/` | Every script used. Run from the repository root. |
| `analysis/` | Output tables (CSV) and the comment-coverage matrix (`J_comment_coverage_matrix.md`). |
| `research/verification_log.md` | Every factual claim in the comment, tagged verified `[V]`, secondary `[S]`, or unverified `[U]`, with the source. |
| `data/census/` | Cached Census Bureau API responses (imports by HS2 chapter: value and calculated duties). U.S. government data. |
| `data/gleif/` | LEI counts by legal-address country and status, pulled 2026-12-06. |
| `data/inline/` | The 166 public comment texts as posted on regulations.gov (public docket). |
| `data/raw/` | Comment index, attachment manifest, extraction report. |

## What is not here, and why

- **UN Comtrade cache (`data/comtrade/`).** The UN Comtrade license restricts re-dissemination of original data, so the raw responses are not redistributed. `scripts/pull_comtrade.py` re-creates them (free public preview API, no key; slow because of rate limits). Later revisions by reporting countries can change values slightly. The derived tables in `analysis/` are transformed outputs.
- **Comment attachments and their extracted text** (`data/attachments/`, `data/text/`). These belong to their authors. `scripts/download_attachments.ps1` re-downloads them from the public docket and `scripts/extract_text.py` extracts the text.
- **API keys.** The Census script reads `CENSUS_API_KEY` from the environment. Get a free key at api.census.gov/data/key_signup.html.

## Reproduce the findings

```
pip install -r requirements.txt
python scripts/pull_comtrade.py            # ~300 API calls, restartable (needed for findings 1-3)
python scripts/analyze_mirror.py           # A-E tables
python scripts/analyze_signal.py           # G1-G3: variance decomposition, rule enrichment
python scripts/robustness_signal.py        # G4: 24-specification robustness grid
set CENSUS_API_KEY=your_key                # PowerShell: $env:CENSUS_API_KEY="your_key"
python scripts/pull_census_duties.py       # effective duty rates by chapter
python scripts/analyze_tariff_dose.py      # H1-H3: dose-response
python scripts/robustness_extra.py         # K1-K2: out-of-sample persistence, dose-response variants
python scripts/simulate_sampling.py        # F: sampling-design simulation (self-contained, seeded)
python scripts/simulate_sensitivity.py     # K3: simulation across prevalence and risk-score quality
python scripts/pull_gleif_counts.py        # LEI counts (counts drift daily; archived pull is in data/gleif/)
python scripts/make_figures.py             # Figures 1-2
cd comment; python ../scripts/build_pdf.py comment.md Grenier_USCBP-2026-1058_comment.pdf   # PDF (needs Microsoft Edge)
```

Comment-coverage matrix: run `scripts/download_attachments.ps1` and `scripts/extract_text.py`, then `scripts/question_coverage.py`, `scripts/topic_overlap.py`, and `scripts/coverage_matrix.py`. `scripts/snip.py` prints matching passages for one comment.

## Findings and where they come from

| Finding | Result | Files |
|---|---|---|
| 1. The export-versus-import value gap is mostly structural | 58-97% of pre-2018 chapter-gap variance is a persistent partner-chapter effect (median about 88%; 13 partners); 2015-17 gap predicts 2019-24 gap, r = 0.79 | `analyze_signal.py`, `robustness_extra.py`, `analysis/G1_*.csv`, `K1_*.csv` |
| 2. A change-from-own-baseline rule is more selective than a level rule | At 25%: change rule flags China post-2018 chapters 5.6 times as often as comparison partners; level rule 3.3 times; range 3.8-9.2 over 24 specifications | `analysis/G2_*.csv`, `G4_*.csv` |
| 3. China's gap shift does not scale with chapter duty increases | Slope 0.000 (SE 0.005) per percentage point, 74 chapters; weighted, duty-level, and 2025-only variants also not significant | `analyze_tariff_dose.py`, `robustness_extra.py`, `analysis/H*.csv`, `K2_*.csv` |
| 4. Risk-ranked-only document requests bias the violation rate | Risk-ranked: +452% relative bias; random floor with inverse-probability weights: +0.7%; across 9 parameter settings, risk-ranked +160% to +840%, floor within +/-2.4% | `simulate_sampling.py`, `simulate_sensitivity.py`, `analysis/F_*.csv`, `K3_*.csv` (synthetic) |
| 5. Identifier coverage is uneven | Active/lapsed LEIs by country; MID collisions and fragmentation from a published study | `data/gleif/`, verification log rows 8, 22, 41 |

## Definitions

gap = ln(US-reported imports) - ln(partner-reported exports) - ln(1/(1-F)), with F = 4.5% (freight and insurance share; varied 0-8% in robustness). Chapter-years need at least $50 million on both sides. The level rule flags gap < -ln(1+T); the change rule flags gap minus the partner-chapter's own 2015-2017 mean < -ln(1+T). Effective duty rate = Census calculated duties / customs value of imports for consumption. Full details are in Appendix A of the comment.

## Limitations

HS2 chapter aggregates are far smoother than shipment-level records. There is no ground truth on evasion, so the enrichment test measures selectivity, not accuracy. China's post-2018 shift mixes tariff, VAT-rebate, valuation, and routing effects. The sampling simulation uses synthetic data. LEI counts cover all legal entities, not only manufacturers. For the docket review, all 166 comments and their attachments were extracted and searched with targeted patterns, every flagged passage was read, and the four scanned attachments were read visually (see Appendix A of the comment).

## Citation

See `CITATION.cff`. Code is MIT-licensed (`LICENSE`). Analysis tables and the comment text are offered under CC BY 4.0. Comment texts in `data/inline/` are public-docket submissions by their respective authors.
