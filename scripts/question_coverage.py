"""Count which ANPRM questions (Q1-Q64) each comment cites. Reads data/inline/*.txt and data/text/*.txt.
Writes data/raw/question_coverage.csv (comment x question) and prints per-question counts."""
import re, csv, sys
from pathlib import Path
from collections import defaultdict
root = Path(__file__).resolve().parent.parent
texts = defaultdict(str)
for p in (root/"data"/"inline").glob("*.txt"):
    texts[p.stem[:20]] += "\n" + p.read_text(encoding="utf-8", errors="replace")
for p in (root/"data"/"text").glob("*.txt"):
    m = re.match(r"(USCBP-2026-1058-\d{4})", p.name)
    if m: texts[m.group(1)] += "\n" + p.read_text(encoding="utf-8", errors="replace")
pat = re.compile(r"\b(?:Q(?:uestions?|s)?\.?\s*#?\s*|questions?\s+(?:no\.?\s*)?)(\d{1,2})((?:\s*(?:,|and|&|through|to|[-–])\s*(?:Q\.?\s*)?\d{1,2})*)", re.I)
cov = defaultdict(set)
for cid, t in texts.items():
    for m in pat.finditer(t):
        nums = [int(m.group(1))]
        rest = m.group(2)
        nums += [int(x) for x in re.findall(r"\d{1,2}", rest)]
        # ranges "12-15" / "through"
        rng = re.findall(r"(\d{1,2})\s*(?:through|to|[-–])\s*(?:Q\.?\s*)?(\d{1,2})", m.group(0), re.I)
        for a, b in rng:
            a, b = int(a), int(b)
            if a < b <= 64: nums += list(range(a, b + 1))
        for n in nums:
            if 1 <= n <= 64: cov[cid].add(n)
with open(root/"data"/"raw"/"question_coverage.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(["comment"] + [f"Q{i}" for i in range(1, 65)])
    for cid in sorted(texts): w.writerow([cid] + [1 if i in cov[cid] else 0 for i in range(1, 65)])
per_q = {i: sum(1 for c in cov.values() if i in c) for i in range(1, 65)}
print("comments with text:", len(texts), "| citing any Q:", sum(1 for c in cov.values() if c))
print("per-question comment counts:")
print(" ".join(f"Q{i}:{per_q[i]}" for i in range(1, 65)))
