<div class="eyebrow">Before U.S. Customs and Border Protection · Department of Homeland Security</div>

# Comment on Heightened Import Disclosures for Supply Chain Visibility

<div class="meta" markdown="1">
**Docket:** USCBP-2026-1058 · RIN 1685-AA47 · Advance notice of proposed rulemaking, 91 FR 56408 (September 2, 2026); comment period extended to January 15, 2027, 91 FR 76652  
**Submitted by:** Alejandro Grenier, independent researcher  
**Date:** December 6, 2026  
</div>

*The views in this comment are my own and do not represent any employer, university, or government organization.*

## Summary

The notice asks commenters to support their answers with data and to provide "sufficient information to recreate those calculations." This comment tries to do that. It tests, on public data, three ideas that run through the notice: comparing export and import values to find misreporting, choosing which entries to examine at random or by risk, and replacing the Manufacturer Identification Code (MID) with global business identifiers. All code, data, and a claim-by-claim source log are public at https://github.com/Jandro22/uscbp-2026-1058-comment-evidence.

The main findings are these.

1. **Most of the gap between what a country says it exported to the United States and what the United States says it imported is a stable feature of that country and product, not a sign of misconduct.** In UN Comtrade data for thirteen trading partners, a persistent partner-and-chapter effect explains a median of 88 percent of the variation in the gap before 2018. A chapter's 2015–2017 gap predicts its 2019–2024 gap with a correlation of 0.79.
2. **A rule that compares each supplier country and product with its own history picks out a real change far better than a rule that flags large gaps.** Against China after the 2018–2019 tariffs, a 25 percent threshold applied to the change from baseline flags China's chapters 5.6 times as often as comparison countries'. The same threshold applied to the raw gap does so only 3.3 times as often. China ranks first among fourteen countries on the change rule, with more than twice the flag rate of the next country.
3. **China's post-2018 shift is not concentrated in the chapters where duties rose most.** The shift averages about −0.23 log points (roughly −20 percent) across 74 chapters, but it has no measurable relationship to each chapter's duty increase (slope 0.000 per percentage point, standard error 0.005). Value-weighted and 2025-only versions give the same answer. A gap rule should not be presented as a tariff-evasion detector.
4. **If CBP requests documents only from entries its risk model ranks highest, it cannot measure how much non-compliance it is missing.** In a simulation, risk-ranked requests find five and a half times as many violations as random requests but overstate the overall violation rate by about 450 percent. A design that spends a fifth of the budget on a random floor and weights results by selection probability stays within one percent of the true rate and still finds 1.7 times as many violations as pure random sampling. Across nine combinations of prevalence and risk-score quality, the floor design's bias never exceeds 2.4 percent.
5. **The same bias applies to any AI targeting model trained on past examinations.** A random floor with recorded selection probabilities is the cheapest source of unbiased training and evaluation data.
6. **Identifier coverage is thinnest where CBP most needs it.** Among eight countries I checked in the Global LEI Index, active Legal Entity Identifiers range from 12 in Cambodia to 343,172 in India, and lapsed LEIs outnumber active ones in China by forty to one. A published Federal Reserve study shows the MID fails in both directions. Different Chinese exporters share codes, and single exporters spread across many codes.

The recommendations that follow from these findings are listed at the start of each section and collected in Appendix B by question number.

## How this comment was prepared

I read all 166 comments posted to the docket as of December 6, 2026, including their attachments. Where another commenter has already made a point, I name the comment and add only what is new. No other comment computes an export–import gap, tests a flagging rule, compares sampling designs, or reports identifier coverage by country, so those analyses are the core of this one. Each factual claim is tagged in the repository's verification log as checked against a primary source, taken from a secondary source, or unverified. Only checked claims appear here, except where the text says otherwise.


## 1. Comparing export and import values (Q1, Q10, Q11, Q20–21)

**Recommendations.** If CBP compares foreign export values with U.S. entry values, it should judge each supplier country and product against its own history rather than against a fixed tolerance. It should treat a flagged difference as a reason to ask a question, not as evidence of a violation. It should also not describe the comparison as a way to detect tariff evasion without a second, independent signal.

### 1.1 Data

I used UN Comtrade annual data at the two-digit Harmonized System (chapter) level for 2015–2025 and fourteen partners: China, Vietnam, Mexico, Thailand, Malaysia, India, South Korea, Cambodia, Indonesia, Japan, Germany, Canada, the Philippines, and Turkey. For each partner and chapter I compared the partner's reported exports to the United States, valued free on board, with the United States' reported imports from that partner, valued with cost, insurance, and freight. The gap is the log difference between the two, less an assumed 4.5 percent freight-and-insurance share. A chapter-year enters only if both sides exceed $50 million. This is aggregate data. Shipment-level comparisons of the kind the notice contemplates would be noisier, so the results here are, if anything, a favorable case for gap-based screening.

### 1.2 The gap is mostly structural

Before the 2018–2019 tariff actions, a persistent partner-and-chapter effect explains most of the variation in the gap across chapters and years. Its share is 89 percent for China, 90 percent for Vietnam, 96 percent for Canada, and 97 percent for Mexico. The lowest shares are South Korea at 77 percent and Turkey at 58 percent. The median across the thirteen partners with enough data is 88 percent. (Cambodia has too few chapter-years above the value cutoff in 2015–2017.) The transitory component is small, with a standard deviation between 0.05 and 0.18 in log terms.

The persistence holds out of sample. For comparison partners, a chapter's average gap in 2015–2017 predicts its average gap in 2019–2024 with a correlation of 0.79 across 523 partner-chapters. Removing each country's overall level leaves a correlation of 0.78, so this is not simply a few countries with large gaps.

The level of the gap differs sharply by country for reasons unrelated to compliance. Malaysia's aggregate gap was roughly +80 percent in 2015–2017, while Canada, Mexico, and Germany ran below zero. Malaysia's figure is consistent with the international convention that importers record goods by country of origin and exporters by country of last known destination (UN IMTS 2010, para. 6.25), which makes goods routed through regional hubs appear in one country's statistics and not the other's. I did not test that explanation on these data. Whatever the cause, a single tolerance applied to every country will flag some countries every year and others never. Under a fixed 25 percent threshold, the share of post-2018 chapters flagged ranges from zero for Cambodia and Indonesia to 40 percent for China.

Several commenters make the qualitative point that export and import values legitimately differ because of valuation rules, Incoterms, and intermediary pricing (comments 0071, 0082, 0100, and 0101). These figures put numbers on it.

### 1.3 Comparing a lane with its own history works better

Because the gap is stable, a change in it is informative. I compared two rules on the one case where a large real shift is documented, China after 2018.

- A *level* rule flags a chapter-year when the gap falls more than a threshold T below zero.
- A *change* rule flags it when the gap falls more than T below the same chapter's own 2015–2017 average.

The test is selectivity. How much more often does each rule flag China after 2018 than the comparison partners? At a 25 percent threshold, the change rule flags 47.8 percent of China's chapter-years against 8.5 percent for comparison partners, a ratio of 5.6. The level rule flags 40.4 percent against 12.4 percent, a ratio of 3.3. The flagged Chinese chapters carry 56 percent of China's import value under the change rule, against 5 percent for comparison partners. At thresholds of 10 and 50 percent the change rule's ratios are 3.4 and 6.6, against 2.0 and 4.2 for the level rule. Across 24 specifications that vary the freight share from zero to 8 percent, the value cutoff from $10 million to $150 million, and the baseline years, the change rule's ratio ranges from 3.8 to 9.2 (mean 6.3) and the level rule's from 2.4 to 4.4 (mean 3.3). China's flag rate under the change rule stays between 47.1 and 48.3 percent in every specification.

A placebo ranking makes the same point. Applying the change rule at 25 percent to every partner, China's flag rate of 47.8 percent is more than twice that of the next country, Cambodia (22.9 percent). All other partners fall between 2.1 and 16.1 percent. Under the level rule, the next-highest countries after China are Germany and Mexico, two partners with no particular reason to be suspected, which is what a rule driven by structural gaps would produce. I note without drawing any conclusion that comment 0153 reports an affirmative circumvention determination involving Cambodia.

<figure><img src="../figures/fig1_placebo_flag_rates.svg" alt="Flag rates by partner under the change and level rules"><figcaption><b>Figure 1.</b> Share of each partner’s 2019–2024 chapter-years flagged at a 25 percent threshold. The change rule ranks China first by a wide margin; under the level rule the next-highest partners are Germany and Mexico. Source: UN Comtrade, author’s calculations (<code>analysis/G3_per_partner_flag_rates_25pct.csv</code>).</figcaption></figure>

This is a test of selectivity, not accuracy. There is no ground truth on evasion. Comparison partners may themselves include evasion, which would understate the change rule's advantage. China's shift also reflects factors other than tariffs, as the next subsection shows. Excluding Malaysia, whose gap is the most likely to be a recording artifact, barely changes the result (5.6 becomes 5.8 at the 25 percent threshold).

### 1.4 The China shift is not concentrated where tariffs rose

If the post-2018 fall in China's gap reflected under-declaration to avoid tariffs, the fall should be larger in chapters where duties rose more. I measured each chapter's effective duty rate from Census Bureau data as calculated duties divided by the customs value of imports for consumption. China's overall effective rate rose from 2.7 percent in 2017 to 9.0 percent in 2019, 10.9 percent in 2024, and 30.6 percent in 2025.

China's chapter gaps fell by an average of 0.23 log points against their own 2015–2017 baselines, while comparison partners' gaps were unchanged on average. But across 74 chapters, the size of the fall is unrelated to the size of the duty increase. The slope is 0.000 log points per percentage point (standard error 0.005), with a correlation of 0.005. By duty increase, the average shift is −0.38 log points for chapters whose rate rose 2 points or less (five chapters), −0.22 for 2 to 6 points, −0.14 for 6 to 12 points, and −0.25 for more than 12 points. The result does not depend on specification:

| Specification | Slope per percentage point | Standard error | Chapters |
|---|---|---|---|
| Shift 2019–2024 vs. duty change (main) | 0.000 | 0.005 | 74 |
| Weighted by import value | +0.009 | 0.006 | 74 |
| Duty level instead of duty change | +0.001 | 0.004 | 74 |
| 2025 shift vs. 2025 duty change | −0.006 | 0.005 | 72 |

<figure><img src="../figures/fig2_china_dose_response.svg" alt="China chapter gap shift against duty increase"><figcaption><b>Figure 2.</b> China’s 74 HS chapters: change in the export–import gap against the chapter’s own 2015–2017 baseline, plotted against the change in effective duty rate. The fitted line is flat; the shaded area is the 95 percent confidence band. Source: UN Comtrade and Census Bureau, author’s calculations (<code>analysis/H1_gap_shift_vs_duty_change.csv</code>).</figcaption></figure>

Only the 2025 estimate has the negative sign that tariff-driven under-recording would produce. It is not statistically distinguishable from zero, and 2025 values are the most likely to be revised. In 2025, China's chapter duty rates stood an average of 32.9 points above their 2015–2017 levels, and its chapter gaps averaged 0.42 log points below baseline, so a dose effect may be emerging, and it is worth re-testing when final 2025 data are published.

This does not show that there was no tariff evasion. Clark and Wong (Federal Reserve FEDS Notes, June 21, 2021) decompose the narrowing of the aggregate gap between U.S.-reported and China-reported trade from $95.4 billion in 2017 to $7.5 billion in 2020. They attribute $55.3 billion to U.S. tariff evasion, $12.4 billion to Chinese misreporting connected to export VAT rebates, and $20.2 billion to other factors. Their estimate is aggregate and rests on its own identifying assumptions. Mine is narrower. At the chapter level, the observed shift does not scale with the duty increase, so the shift in a given lane cannot by itself be read as tariff avoidance. With 74 chapters, the data cannot rule out a modest effect; the 95 percent interval on the main slope corresponds to about ±0.2 log points across a 20-point range of duty increases.

### 1.5 What this means for the rule

The notice asks how CBP should reconcile differences between export and import values (Q10) and what controls importers should use (Q11). The evidence supports three answers.

- **Use each lane's own baseline.** A fixed tolerance will be dominated by country-level recording conventions and will flag the same countries year after year.
- **Ask, then decide.** A flagged difference should prompt a request for explanation. The difference by itself does not show a violation; comment 0089 makes the same procedural point.
- **Pair the gap signal with something independent of it.** That can be the random baseline in Section 2 or the document-level checks the notice proposes. Without one, CBP cannot estimate how many flags are false.


## 2. Random document requests (Q3, Q20)

**Recommendations.** CBP should reserve part of every request cycle for entries drawn at random with known, recorded selection probabilities, and should weight what it finds by the inverse of those probabilities. A random floor of about a fifth of the budget, combined with risk-weighted selection for the rest, keeps the estimate of overall non-compliance unbiased while preserving most of the detection power of pure targeting. CBP should publish the method and the achieved sample size, and it should protect the random draw from override.

### 2.1 Why targeting alone cannot measure compliance

Q3 asks whether CBP should randomize requests "both to ensure compliance... and to assess the extent of non-compliance." These goals need different samples. Entries selected because a model ranked them as high-risk tell CBP about high-risk entries. They cannot be generalized to entries that were never selected, and the violation rate measured on them overstates the rate in the whole population. The lowest-risk entries, where a model's blind spots would show up, are never observed at all.

The Internal Revenue Service faced the same problem with audit selection. In a study using historical IRS data, Henderson and co-authors found that a purely greedy selection rule estimated population non-compliance with a 16.4 percent error, while a design with a random component cut the error to 0.4 percent. They report that "even a 10% random sample" can reduce the bias by more than 2.5 times (Henderson et al., arXiv 2204.11910, Table 1; a simulation on historical data, not a field trial).

### 2.2 What a random floor costs

I simulated a population of 400,000 entries with a 3 percent violation rate and a noisy risk score, and a budget of 4,000 document requests (1 percent), over 300 replications. These are synthetic data that show how the designs behave, not estimates of real violation rates.

| Design | Violations found | Estimated overall rate (true 3.0%) | Relative bias | Relative RMSE | Low-risk rate measurable? |
|---|---|---|---|---|---|
| Risk-ranked only | 661 | 16.5% | +452% | 452% | No |
| Pure random | 120 | 3.00% | +0.1% | 9.3% | Yes |
| 20% random, 80% top-ranked, weighted | 577 | 2.98% | −0.7% | 20.3% | Yes |
| Risk-weighted with a 20% random floor, weighted | 208 | 3.02% | +0.7% | 10.1% | Yes |

*Relative bias and relative RMSE are percentages of the true rate. A relative RMSE of 10.1 percent on a 3 percent rate is about 0.3 percentage points.*

The trade-offs are clear. Risk-ranking finds the most violations, but it cannot say how common violations are. Pure random sampling measures the rate well but finds few violations. Splitting the budget, with 20 percent random and the rest top-ranked, keeps most of the detection power (577 violations, 13 percent fewer than risk-ranking alone) and stays unbiased. Its estimate is about twice as variable as pure random, though, because each random draw carries a large weight. Spreading selection probabilities smoothly across the risk distribution, with a floor that gives every entry some chance, keeps the estimate almost as precise as pure random sampling while finding 1.7 times as many violations.

These conclusions do not depend on the particular parameters. Across prevalences of 1, 3, and 10 percent and three levels of risk-score quality (100 replications each), risk-ranked estimates were biased upward by 160 to 840 percent. The floor design's bias stayed within ±2.4 percent and its relative RMSE between 5 and 20 percent, compared with 5 to 17 percent for pure random sampling. The floor design found 1.4 to 2.0 times as many violations as random sampling, and the split design was consistently about twice as variable as pure random.

### 2.3 How large the random sample needs to be

- To estimate a 5 percent violation rate within ±1 percentage point at 95 percent confidence takes about 1,825 randomly drawn requests.
- To have a 95 percent chance of finding at least one violation when the true rate is 1 percent takes 299.
- Zero violations in 300 random requests bounds the true rate below 1 percent at 95 percent confidence.

These sizes are small relative to annual entry volumes, so a random floor can be run separately for priority commodity groups.

### 2.4 Protecting the draw

A published random rule is only as good as its implementation. In a study of Madagascar's main port, Chalendard, Fernandes, Raballand, and Rijkers found that about 10 percent of declarations were handled by inspectors whose assignment contravened the prescribed random assignment. When randomization was moved to a third party, 7.2 percent of declarations were withheld from it ("Corruption in Customs," *Quarterly Journal of Economics* 138(1), 2023; figures from the 2021 CESifo working paper 9489). CBP should log the random seed and each draw, record every override with a reason, and audit overrides periodically.

### 2.5 Where this stands in the docket

Several commenters support a random baseline, a "statistically valid" sample, or stratification (comments 0048, 0089, 0095, 0097, 0099, 0117, and 0142). Others oppose randomized requests (0101, 0137, 0149), and 0153 prefers risk-based selection. Comment 0048 states that it lacks the expertise to recommend a sample size, and 0089 asks CBP to "publish the method and sample size." This section is meant to supply those numbers. For Q20, the same design applies within any category designated as a grave national-security risk. If CBP requires documents for every entry in such a category, a random floor is unnecessary there, but it still needs one to judge whether the designation itself is working.


## 3. Artificial intelligence in targeting (Q48)

**Recommendation.** Any AI model CBP uses to select entries should be trained and evaluated on data that include a documented random sample, weighted by selection probability.

A targeting model trained on enforcement outcomes learns from the entries CBP chose to examine, not from all entries. If past examinations were selected by risk score, the outcome labels are selective, and the bias described in Section 2 enters the model. It learns what CBP historically inspected and can grow more confident in its own blind spots. Henderson and co-authors address this problem for IRS audit selection and propose a design with a randomized component and known selection probabilities that keeps population estimates unbiased. The same weighting applies to training and evaluating a model. The random floor in Section 2 therefore does double duty. It measures compliance, and it is the unbiased calibration sample for any model CBP adopts.

Comments 0100, 0056, and 0118 make the related point that AI output is only as reliable as its data and should lead to human review rather than a determination. None raises selective labels. This section argues from the simulation and the IRS study; it is not a test on CBP's data.


## 4. Legal and administrative design of a document requirement (Q2, Q5, Q8, Q9, Q12, Q13)

**Recommendations.** CBP should prefer a reference number and core data fields to copies of foreign export declarations. It should verify through customs-to-customs channels where a binding agreement exists, and say what it will do where none exists. It should frame the importer's duty as reasonable care in running a process, not as a guarantee of a foreign document's authenticity. Retention should not exceed five years.

### 4.1 The treaty constraint

Article 10.2.3 of the WTO Trade Facilitation Agreement provides that a Member "shall not require an original or copy of export declarations submitted to the customs authorities of the exporting Member as a requirement for importation." Footnote 11 preserves requirements for certificates, permits, or licenses for controlled or regulated goods, which is the closest textual basis for Q9's question about foreign agencies that are not customs authorities. Article 24.7 makes all GATT 1994 exceptions available. Comments 0040, 0048, and 0099 raise Article 10.2.3 and propose a reference number with government-to-government verification under Article 12. The Chamber of Commerce (0137) adds China's data-security law and the risk of reciprocal demands on U.S. exporters. I agree with those points and add three.

### 4.2 Where customs-to-customs verification is possible today

Comments 0068, 0082, 0099, and 0101 recommend verification through Customs Mutual Assistance Agreements or customs-to-customs cooperation but do not say with whom. CBP's own list, last modified November 9, 2026, shows 78 agreements. They include China, Vietnam, Mexico, Malaysia, Indonesia, India, South Korea, Japan, the Philippines, Turkey, the Taipei Economic and Cultural Representative Office (through the American Institute in Taiwan), and the European Community. Hong Kong and Australia are marked non-binding. **Thailand, Cambodia, and Switzerland have no listed agreement, and Italy appears only through the European Community.** A reference-number system would therefore rest on a binding agreement in some major sourcing countries and not in others, including Thailand and Cambodia, which comment 0153 reports were the subject of affirmative evasion and circumvention determinations. Absence from the list does not rule out other arrangements, but CBP should say how it would verify documents from countries without one (Q13).

### 4.3 Recordkeeping is not a safe harbor from the treaty question

Q2 asks whether export documentation should be submitted with entry or kept as a record. Under 19 U.S.C. 1509(a)(1)(A) CBP may demand listed records. Under 1509(g) a willful failure to produce them carries a penalty of up to $100,000 or 75 percent of the merchandise's appraised value, whichever is less. Comment 0099 proposes adding core export data to the list of 1509(a)(1)(A) records, with a truthful statement that a document does not exist satisfying a demand. Comment 0149 warns that importers could be penalized for failing to produce documents they never had. I add a narrower point. Once export data are listed as records that must be produced on demand, under penalty, the argument that recordkeeping is not a "requirement for importation" under Article 10.2.3 becomes harder to make. This is my reading, not a holding. It is a caution about relying on the recordkeeping route to avoid the treaty question, not an objection to 0099's safe harbor, which I support.

### 4.4 Reasonable care and authenticity (Q5, Q12)

CBP's own guidance already describes what reasonable care means for documents prepared outside the importer's organization. It means having "a reliable system in place to ensure that you receive copies of the information as submitted to CBP; that it is reviewed for accuracy; and that CBP is timely apprised of any needed corrections" (Reasonable Care, Informed Compliance Publication, September 2017). That is a duty to run a process. Reasonable care is an appropriate standard for Q5 only if Q12's "exact, unmodified document" is not turned into a certification that a foreign government's filing is authentic, which no importer can give. Comment 0025 makes the related point that an importer cannot compel a foreign exporter or customs authority to correct a record. Authenticity is best established government to government (Section 4.2).

### 4.5 Retention (Q8)

Any retention period CBP sets under 19 U.S.C. 1508 may not exceed five years from the date of entry (19 U.S.C. 1508(c)(1)), as comments 0089 and 0117 also note.


## 5. National-security designations (Q20–21)

**Recommendations.** If CBP designates categories of imports as grave national-security risks based on trade-data signals, it should use deviation from baseline rather than gap levels (Section 1.3). It should not treat post-2018 shifts in China's gap as evidence of tariff avoidance (Section 1.4), and it should pair any designation with a random baseline so it can estimate false positives and false negatives (Section 2).

Article 24.7 of the Trade Facilitation Agreement makes the GATT security exception available. WTO panels have held that GATT Article XXI(b) is not wholly self-judging, in *Russia – Measures Concerning Traffic in Transit* (WT/DS512/R, adopted April 26, 2019, paragraphs 7.101–7.103) and *United States – Certain Measures on Steel and Aluminium Products* (WT/DS544/R, circulated December 9, 2022; the United States notified an appeal on January 26, 2023). The United States contests that view. I take no position on the exception's scope, but a designation backed by a documented, testable method would be easier to defend under either reading.


## 6. Identifying manufacturers and other parties (Q24–28, Q32, Q37–44)

**Recommendations.** CBP should treat global business identifiers as additional keys, not replacements. It should keep and clean up the MID while adding an identifier field. It should set an explicit rule for parties with no identifier or a lapsed one, and create a process for a party to dispute or correct its identifier record. At the end of the current test, it should publish match and non-match rates.

### 6.1 The MID fails in both directions

Many commenters say the MID is not unique (for example 0100, 0137, and 0141), but none gives numbers. A Federal Reserve study measures both kinds of failure (Kamal and Monarch, International Finance Discussion Paper 1142r).

- **Collisions.** MIDs constructed from the names and addresses of about 75,000 exporters in China's 2005 industrial survey were unique for only 63.4 percent of them, or 95.7 percent on average within a sector.
- **Fragmentation.** U.S. import records for 2005 contained about 173,000 distinct Chinese MIDs, more than twice the number of exporters in the Chinese data.

The study uses 2005 data and MIDs constructed from transliterated names, not CBP's current records, so it shows the mechanism rather than today's error rate. CBP could measure today's rate directly from its own data.

### 6.2 LEI coverage is thin where it matters

I counted Legal Entity Identifiers by legal-address country in the Global LEI Index on December 6, 2026. The counts cover all legal entities, not only manufacturers.

| Country | Active (issued) | Lapsed |
|---|---|---|
| India | 343,172 | 69,490 |
| United States | 138,698 | 207,373 |
| Mexico | 4,537 | 3,201 |
| China | 2,457 | 98,305 |
| Malaysia | 1,357 | 914 |
| Thailand | 892 | 1,465 |
| Vietnam | 205 | 176 |
| Cambodia | 12 | 26 |

In China, lapsed LEIs outnumber active ones forty to one. Active coverage in Vietnam and Cambodia is negligible next to their export volumes. An LEI mandate would be hard for many foreign suppliers to meet, and any identifier requirement needs a rule for parties without one. Dun and Bradstreet (0100) states that most foreign manufacturers already have a D-U-N-S Number and that it is free to obtain, citing 650 million entities in more than 220 countries. It gives no country-level counts. My figures are for LEIs, not D-U-N-S Numbers, so they neither confirm nor contradict that claim. Country-level coverage for every identifier in the test is exactly what CBP should publish. Sayari (0141) adds that LEI parent data are self-attested and stop at the first parent without an LEI.

### 6.3 Correcting an identifier record (Q37–44)

The test notice (90 FR 38479) requires identity management companies to give CBP access to the version history of a party's identifier. I found no provision in it for a party to dispute or correct its own record. Comment 0025 asks for a dispute and correction process with a response deadline before any requirement is proposed. I agree, and the need is greatest where a lapsed or mismatched identifier could hold an entry. The test runs through February 23, 2027, which leaves time to publish match rates before a proposed rule.

### 6.4 Confidentiality (Q32)

Under 19 U.S.C. 1431(c)(1)(A), the names and addresses of the importer or consignee and of the shipper on a vessel or aircraft manifest are available for public disclosure unless the importer or consignee files a biennial certification claiming confidential treatment. The statute names the importer or consignee and the shipper, not the manufacturer. If CBP collects new manufacturer or sub-tier party fields, it should state which of them it treats as manifest information subject to public disclosure and how the certification applies to them.


## 7. CTPAT and covered logistics platforms (Q57–58, Q60–61)

The notice describes CTPAT as a voluntary program under 6 U.S.C. 961 et seq. New tracing or security criteria in CTPAT therefore bind participants, and they cannot by themselves require tracing technology of importers who are not members (Q57–58). For Q60–61, the term "covered logistics platform" already has a statutory definition in 46 U.S.C. 50309(e)(1), added by section 825(b)(1) of Public Law 118-31. It covers LOGINK, other national transportation logistics information platforms provided or sponsored by the People's Republic of China or a controlled commercial entity, and similar systems provided by Chinese state-affiliated entities. CBP should adopt that definition or explain why it departs from it, as comment 0088 also recommends. I have no cost data for Q61.


## 8. Costs (Q62)

**Recommendation.** The regulatory flexibility analysis should report burden by filing frequency, and any benefit estimate should state the false-positive rate of the targeting signal it relies on.

The 2008 Importer Security Filing rule is the closest public precedent (73 FR 71730). Its regulatory assessment estimated annualized costs of $890 million to $6.6 billion at a 3 percent discount rate and an average paperwork burden of 52.3 hours per respondent per year. After small-business comments it added a $25,000 one-time cost. Its Table 9 shows how unevenly the burden fell. Under the lower-bound estimate, the filing cost was 0.02 percent of the average shipment's value for daily filers and 4.73 percent for importers filing from twice a year to less than monthly. The accompanying text describes this as "less than 4.7 percent." A similar table for export-document requirements would show who bears the cost. Comments in this docket offer single-firm figures, such as $120 per entry for retrieval and translation (0129) and a $250 broker fee per entry (0055), but none is tiered by filing frequency. On the benefit side, Sections 1 and 2 show why a targeting signal's false-positive rate can be high and how a random baseline can measure it.


## Questions not addressed

I do not answer Q4, Q6–7, Q14–19, Q22–23, Q29–31, Q33–36, Q45–47, Q49–56, Q59, or Q63–64. I have no original evidence on them and would rather leave them to commenters who do.


<div class="signature" markdown="1">
Respectfully submitted,

Alejandro Grenier  
Independent researcher  
December 6, 2026
</div>

## Appendix A. Methods and reproducibility

All scripts, cached Census and GLEIF data, output tables, and the verification log are at https://github.com/Jandro22/uscbp-2026-1058-comment-evidence. UN Comtrade data are not redistributed because of its license; the scripts re-create them from the free public API.

- **Mirror data.** UN Comtrade, annual, HS chapter level, 2015–2025. Exports reported by each partner to the United States and imports reported by the United States from each partner. Missing partner-years: Vietnam 2024–2025, Indonesia 2023–2025, Japan 2015.
- **Gap.** ln(U.S. imports) − ln(partner exports) − ln(1/(1−F)), with F = 0.045. Chapter-years need both values of at least $50 million.
- **Rules.** The level rule flags gap < −ln(1+T). The change rule flags gap minus the partner-chapter's 2015–2017 mean (at least two years) < −ln(1+T). T = 10, 25, and 50 percent. Comparison partners are all non-China partners, with and without Malaysia. The robustness grid varies F (0 to 8 percent), the value cutoff ($10 million to $150 million), and the baseline end year (2016 or 2017).
- **Persistence.** The variance decomposition uses 2015–2017 chapter-years. The out-of-sample test regresses the 2019–2024 mean gap on the 2015–2017 mean gap by partner-chapter.
- **Duties.** Census Bureau international trade API, imports by HS chapter, December year-to-date values. Effective rate = calculated duty ÷ customs value of imports for consumption (CAL_DUT_YR ÷ CON_VAL_YR). An earlier run using general imports as the denominator gave the same slope.
- **Simulation.** Latent risk z ~ N(0,1); violation probability logistic in z, calibrated to the target prevalence; risk score = z + noise. The floor design uses Poisson sampling with inclusion probability equal to a floor (20 percent of the budget spread evenly) plus a term rising with the cube of the score's rank, and Horvitz–Thompson estimation. Seeds 20261206 (main) and 20261207 (sensitivity).
- **Identifier counts.** GLEIF API, filtered by legal-address country and registration status, pulled December 6, 2026. Counts change daily.
- **Docket review.** All 166 comments and their attachments were extracted and searched with targeted patterns, and every flagged passage was read. Four attachments that were scanned images were read visually. Three contained no substantive text (two images and an unrelated letter); the fourth was superseded by a readable replacement (0153).

## Appendix B. Answers by question

| Question | Section |
|---|---|
| Q1 | 1 |
| Q2 | 4.3 |
| Q3 | 2 |
| Q5 | 4.4 |
| Q8 | 4.5 |
| Q9 | 4.1 |
| Q10, Q11 | 1.5 |
| Q12 | 4.4 |
| Q13 | 4.2 |
| Q20, Q21 | 1, 2.5, 5 |
| Q24–28 | 6.1–6.2 |
| Q32 | 6.4 |
| Q37–44 | 6.2–6.3 |
| Q48 | 3 |
| Q57–58, Q60–61 | 7 |
| Q62 | 8 |

## Appendix C. Principal sources

- Advance notice of proposed rulemaking, Heightened Import Disclosures for Supply Chain Visibility, 91 FR 56408 (Sept. 2, 2026); extension, 91 FR 76652.
- Global Business Identifier test, 90 FR 38479 (Aug. 8, 2025).
- Importer Security Filing and Additional Carrier Requirements, interim final rule, 73 FR 71730 (Nov. 25, 2008).
- 19 U.S.C. 1431, 1508, 1509; 6 U.S.C. 961 et seq.; 46 U.S.C. 50309.
- WTO Agreement on Trade Facilitation, Articles 10.2.3 (with footnote 11), 12, and 24.7.
- Panel Reports, WT/DS512/R (2019) and WT/DS544/R (2022).
- U.S. Customs and Border Protection, *Reasonable Care*, Informed Compliance Publication (September 2017); Customs Mutual Assistance Agreements list (cbp.gov, last modified November 9, 2026).
- United Nations, *International Merchandise Trade Statistics: Concepts and Definitions 2010*, Series M No. 52, Rev. 3.
- H. Clark and A. Wong, "Did the U.S. Bilateral Goods Deficit with China Increase or Decrease during the US-China Trade Conflict?" FEDS Notes, Board of Governors of the Federal Reserve System (June 21, 2021).
- F. Kamal and R. Monarch, "Identifying Foreign Suppliers in U.S. Import Data," International Finance Discussion Papers 1142r, Board of Governors of the Federal Reserve System (October 2017), https://doi.org/10.17016/IFDP.2017.1142r.
- P. Henderson, B. Chugg, B. Anderson, K. Altenburger, A. Turk, J. Guyton, J. Goldin, and D. E. Ho, "Integrating Reward Maximization and Population Estimation: Sequential Decision-Making for Internal Revenue Service Audit Selection," Thirty-Seventh AAAI Conference on Artificial Intelligence (AAAI-23); arXiv:2204.11910.
- C. Chalendard, A. Fernandes, G. Raballand, and B. Rijkers, "Corruption in Customs," *Quarterly Journal of Economics* 138(1), 2023; CESifo Working Paper 9489 (2021).
- Data: UN Comtrade; U.S. Census Bureau international trade API; Global LEI Index (GLEIF).
