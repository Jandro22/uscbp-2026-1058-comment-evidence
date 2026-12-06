"""Which comments discuss each planned angle? Reads data/inline and data/text. Prints counts and comment IDs."""
import re, csv, sys
from pathlib import Path
from collections import defaultdict
root = Path(__file__).resolve().parent.parent
T = defaultdict(str)
for p in (root/"data"/"inline").glob("*.txt"): T[p.stem[:20]] += p.read_text(encoding="utf-8", errors="replace")
for p in (root/"data"/"text").glob("*.txt"):
    m = re.match(r"(USCBP-2026-1058-\d{4})", p.name)
    if m: T[m.group(1)] += "\n" + p.read_text(encoding="utf-8", errors="replace")
names = {r["id"]: r["title"] for r in csv.DictReader(open(root/"data/raw/comment_index.csv", encoding="utf-8"))}
topics = {
 "TFA Art 10.2.3 / export declarations as a condition of importation": r"(Trade Facilitation Agreement|\bTFA\b|Article 10\.2|10\.2\.3)",
 "WTO (any)": r"\bWTO\b|World Trade Organi[sz]ation",
 "randomization / random sampling": r"randomi[sz]|random(ly)? (sampl|select|audit|inspect)|statistically valid",
 "mirror statistics / Comtrade / partner-reported": r"mirror (data|statistic|trade)|Comtrade|partner[- ]reported|trade (data )?discrepanc",
 "LEI / GLEIF": r"\bLEI\b|Legal Entity Identifier|GLEIF",
 "MID uniqueness / consistency problem": r"\bMID\b.{0,200}(not (always )?(unique|consistent)|duplicate|collision|inconsisten|non-unique)",
 "China Data Security Law / foreign data-sharing bar": r"Data Security Law|\bPIPL\b|Decree 834|blocking statute",
 "CMAA / customs mutual assistance": r"\bCMAA\b|[Mm]utual [Aa]ssistance",
 "eCERT": r"eCERT",
 "ISF / 10+2 as cost precedent": r"10\s?\+\s?2|Importer Security Filing|\bISF\b",
 "Compliance Measurement / random compliance program": r"Compliance Measurement|Trade Compliance Measurement|random compliance",
 "dispute / correction process for identifiers": r"(dispute|correct(ion)?|appeal|challenge).{0,80}(identifier|GBI|DUNS|D-U-N-S|LEI|record)",
 "reciprocity / foreign retaliation": r"retaliat|reciproc",
 "de minimis / low-value (Section 321)": r"de minimis|Section 321|low-value",
 "false positives / legitimate value discrepancies": r"(legitimate|valid|innocent|lawful).{0,100}(discrepanc|difference)|FOB.{0,40}CIF|CIF.{0,40}FOB|first sale",
}
out = {}
for k, pat in topics.items():
    hits = sorted(c for c, t in T.items() if re.search(pat, t, re.I | re.S))
    out[k] = hits
    print(f"{k}: {len(hits)}")
    print("   ", ", ".join(f"{h[-4:]} {names.get(h,'')[:28]}" for h in hits[:14]), "..." if len(hits) > 14 else "")
