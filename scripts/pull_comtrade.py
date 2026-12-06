"""Pull HS2-chapter mirror trade data (partner-reported exports to US vs US-reported imports).

Source: UN Comtrade public preview API (no key). Cached per call in data/comtrade/raw/.
Usage: python scripts/pull_comtrade.py
Outputs: data/comtrade/panel.csv (long: partner, year, chapter, flow, value fields)
"""
import csv
import json
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "comtrade" / "raw"
RAW.mkdir(parents=True, exist_ok=True)

PARTNERS = {
    156: "China", 704: "Vietnam", 484: "Mexico", 764: "Thailand", 458: "Malaysia",
    699: "India", 410: "South Korea", 116: "Cambodia", 360: "Indonesia", 392: "Japan",
    276: "Germany", 124: "Canada", 608: "Philippines", 792: "Turkey",
}
YEARS = range(2015, 2026)
US = 842
BASE = "https://comtradeapi.un.org/public/v1/preview/C/A/HS"


def fetch(reporter, partner, year, flow):
    f = RAW / f"{reporter}_{partner}_{year}_{flow}.json"
    if f.exists():
        return json.loads(f.read_text(encoding="utf-8")), False
    url = (f"{BASE}?reporterCode={reporter}&period={year}&partnerCode={partner}"
           f"&flowCode={flow}&cmdCode=AG2")
    for attempt in range(8):
        try:
            with urllib.request.urlopen(url, timeout=90) as r:
                d = json.load(r)
            f.write_text(json.dumps(d), encoding="utf-8")
            return d, True
        except Exception as e:  # 429 or transient
            time.sleep(4 + 4 * attempt)
    return None, True


rows = []
for pc, name in PARTNERS.items():
    for y in YEARS:
        # partner-reported exports to the US (FOB-type), and US-reported imports from partner
        for rep, par, flow, label in ((pc, US, "X", "partner_exports"), (US, pc, "M", "us_imports")):
            d, hit_net = fetch(rep, par, y, flow)
            if hit_net:
                time.sleep(2.2)
            if not d:
                print("FAILED", name, y, label, flush=True)
                continue
            for r in d.get("data", []):
                rows.append([name, pc, y, label, r["cmdCode"], r.get("primaryValue"),
                             r.get("cifvalue"), r.get("fobvalue"), r.get("netWgt")])
    print("done", name, flush=True)

out = ROOT / "data" / "comtrade" / "panel.csv"
with open(out, "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["partner", "code", "year", "series", "chapter", "value", "cif", "fob", "netwgt"])
    w.writerows(rows)
print("rows", len(rows))
