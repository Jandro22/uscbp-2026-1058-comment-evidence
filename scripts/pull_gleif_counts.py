"""LEI counts by legal-address country and registration status (GLEIF API, free, no key). Output data/gleif/lei_counts_<date>.csv
Counts are all legal entities, not only manufacturers. Counts drift daily; the comment uses the 2026-12-06 pull."""
import csv, datetime, json, time, urllib.request
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data/gleif"; OUT.mkdir(parents=True, exist_ok=True)
CTY = {"CN": "China", "VN": "Vietnam", "MX": "Mexico", "IN": "India", "US": "United States", "KH": "Cambodia", "TH": "Thailand", "MY": "Malaysia"}
def total(c, status):
    u = f"https://api.gleif.org/api/v1/lei-records?filter[entity.legalAddress.country]={c}&filter[registration.status]={status}&page[size]=1"
    return json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"Accept": "application/vnd.api+json"}), timeout=60))["meta"]["pagination"]["total"]
today = datetime.date.today().isoformat()
rows = []
for c, n in CTY.items():
    rows.append(dict(country=n, iso=c, issued=total(c, "ISSUED"), lapsed=total(c, "LAPSED"), pulled=today)); time.sleep(0.5)
with open(OUT / f"lei_counts_{today}.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
for r in rows: print(r)
