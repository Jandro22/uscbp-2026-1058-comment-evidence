"""Pull US imports by HS2 chapter, value and calculated duties, for the 14 partners (Census intltrade API).
Key is read from env CENSUS_API_KEY (never stored in the project). Output: data/census/duties_hs2.csv
Effective duty rate = CAL_DUT_YR / CON_VAL_YR (both imports for consumption) (December cumulative row). Re-run: set CENSUS_API_KEY, python scripts/pull_census_duties.py"""
import csv, json, os, time, urllib.request
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data/census"; OUT.mkdir(parents=True, exist_ok=True)
KEY = os.environ["CENSUS_API_KEY"]
CTY = {"China": 5700, "Vietnam": 5520, "Mexico": 2010, "Thailand": 5490, "Malaysia": 5570, "India": 5330,
       "South Korea": 5800, "Cambodia": 5550, "Indonesia": 5600, "Japan": 5880, "Germany": 4280,
       "Canada": 1220, "Philippines": 5650, "Turkey": 4890}
rows = []
for name, code in CTY.items():
    for yr in range(2015, 2026):
        f = OUT / f"{code}_{yr}.json"
        if not f.exists():
            u = (f"https://api.census.gov/data/timeseries/intltrade/imports/hs?get=CTY_CODE,CTY_NAME,I_COMMODITY,GEN_VAL_YR,CON_VAL_YR,CAL_DUT_YR"
                 f"&COMM_LVL=HS2&CTY_CODE={code}&time={yr}-12&key={KEY}")
            for t in range(4):
                try:
                    f.write_text(urllib.request.urlopen(u, timeout=60).read().decode("utf-8")); break
                except Exception as e:
                    time.sleep(3 * (t + 1))
            time.sleep(0.5)
        if not f.exists() or not f.stat().st_size:
            print("missing", name, yr); continue
        d = json.loads(f.read_text(encoding="utf-8"))
        h = d[0]
        for r in d[1:]:
            x = dict(zip(h, r)); rows.append(dict(partner=name, year=yr, ch=x["I_COMMODITY"], cty_name=x["CTY_NAME"],
                                                    val=x["GEN_VAL_YR"], conval=x["CON_VAL_YR"], duty=x["CAL_DUT_YR"]))
with open(OUT / "duties_hs2.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=["partner", "year", "ch", "cty_name", "val", "conval", "duty"]); w.writeheader(); w.writerows(rows)
print(len(rows), "rows")
