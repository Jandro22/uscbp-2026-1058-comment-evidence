"""Per-comment overlap features against the five findings. Corpus = inline comment text + extracted attachment text.
Outputs analysis/I_comment_features.csv. Regexes are deliberately specific; hits are a triage signal, then read the text."""
import re, glob, os
from pathlib import Path
import pandas as pd
ROOT = Path(__file__).resolve().parent.parent
idx = pd.read_csv(ROOT/"data/raw/comment_index.csv")
ext = pd.read_csv(ROOT/"data/raw/extraction_report.csv")
pages = ext.assign(id=ext.file.str.extract(r'(USCBP-2026-1058-\d{4})')[0]).groupby("id").pages.sum()
PAT = {
 "mirror": r"mirror (trade|statistic|data)|trade (data )?discrepanc|comtrade|misinvoic|under-?invoic|partner[- ]reported|export (and|vs\.?|versus) import (value|statistic)",
 "gap_rule": r"(deviat|change|shift)[^.]{0,60}(baseline|own history|historical (norm|average))|baseline[^.]{0,60}(exporter|supplier|partner)",
 "tariff_dose": r"effective (duty|tariff) rate|dose[- ]response|tariff[^.]{0,80}(discrepanc|gap)[^.]{0,80}chapter",
 "random": r"random(ly)? (sampl|select|audit|document request|baseline)|randomi[sz]",
 "ipw": r"inverse[- ]probability|horvitz|inclusion probabilit|selection bias|selective labels|sampling weight|sample size|statistically (valid|representative|significant)|confidence (level|interval)",
 "stratified": r"stratif",
 "tfa": r"10\.2\.3|trade facilitation agreement|\bTFA\b",
 "s1509": r"1509|1508\(",
 "mid_stats": r"(MID)[^.]{0,120}(duplicate|collision|unique|fragment|inconsisten|misspell)|kamal",
 "lei": r"\bLEI\b|legal entity identifier|gleif",
 "gbi_vendors": r"d-?u-?n-?s|dun ?& ?bradstreet|\bGLN\b|\bGS1\b|altana|sayari|open supply hub",
 "isf_cost": r"importer security filing|\bISF\b|per[- ](entry|shipment|filing) cost|small (entit|business)[^.]{0,80}(cost|burden)|regulatory flexibility",
 "numbers": r"\d+(\.\d+)?\s?%|\$\s?[\d,.]+\s?(million|billion|per)",
}
rows=[]
for cid in idx.id:
    texts=[]
    for f in [ROOT/f"data/inline/{cid}.txt"]+[Path(p) for p in glob.glob(str(ROOT/f"data/text/{cid}_attachment_*.txt"))]:
        if f.exists(): texts.append(f.read_text(encoding="utf-8",errors="replace"))
    t="\n".join(texts); tl=t
    r=dict(id=cid, filer=idx.set_index("id").title[cid], chars=len(t), att_pages=int(pages.get(cid,0)))
    for k,p in PAT.items(): r[k]=len(re.findall(p,tl,flags=re.I))
    rows.append(r)
d=pd.DataFrame(rows); d.to_csv(ROOT/"analysis/I_comment_features.csv",index=False)
core=["mirror","gap_rule","tariff_dose","ipw","stratified","tfa","s1509","mid_stats","lei","gbi_vendors","isf_cost"]
print("comments with any hit by feature:"); print((d[core+["random"]]>0).sum().to_string())
