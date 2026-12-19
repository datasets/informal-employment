"""Build informal employment as a share of total employment, by country, region and year, from ILOSTAT
(SDG indicator 8.3.1, SDG_0831_SEX_ECO_RT_A: proportion of informal employment in total employment by sex and
economic activity), with names from ILOSTAT's area dictionary.

Keeps, for each area and year: all workers, men, women, and the agriculture, industry and services sectors (both
sexes). Country figures come from national household surveys in the years they were run; regional and world
figures (codes starting X) are ILO estimates, including projections for the latest years.
Writes data/informal-employment.csv. Standard library only. Run: python3 scripts/build.py
"""
import csv
import io
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
R = "https://rplumber.ilo.org"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
KEEP = {("SEX_T", "ECO_SECTOR_TOTAL"): "informal_share", ("SEX_M", "ECO_SECTOR_TOTAL"): "informal_share_men",
        ("SEX_F", "ECO_SECTOR_TOTAL"): "informal_share_women", ("SEX_T", "ECO_SECTOR_AGR"): "informal_share_agriculture",
        ("SEX_T", "ECO_SECTOR_IND"): "informal_share_industry", ("SEX_T", "ECO_SECTOR_SER"): "informal_share_services"}


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    return list(csv.DictReader(io.StringIO(urllib.request.urlopen(req, timeout=300).read().decode("utf-8-sig"))))


def main():
    names = {r["ref_area"]: r["ref_area.label"] for r in get(f"{R}/metadata/dic/?var=ref_area&lang=en&format=.csv")}
    rows = {}
    for r in get(f"{R}/data/indicator/?id=SDG_0831_SEX_ECO_RT_A&format=.csv"):
        col = KEEP.get((r["sex"], r["classif1"]))
        if not col or r["obs_value"] == "":
            continue
        area, year = r["ref_area"], int(r["time"])
        row = rows.setdefault((area, year), {"area_code": area, "area": names[area], "area_type": "region" if area.startswith("X") else "country",
                                             "year": year, "source": "", "status": ""})
        row[col] = f"{float(r['obs_value']):.1f}"
        if col == "informal_share":
            row["source"], row["status"] = r["source"], r["obs_status"]
    out = sorted(rows.values(), key=lambda r: (r["area_type"] == "region", r["area"], r["year"]))
    assert any(r["area_code"] == "X01" for r in out) and len({r["area_code"] for r in out}) > 150
    cols = ["area_code", "area", "area_type", "year", *KEEP.values(), "source", "status"]
    with open(ROOT / "data" / "informal-employment.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(cols)
        for r in out:
            w.writerow([r.get(c, "") for c in cols])
    print(f"{len(out)} rows, {len({r['area_code'] for r in out})} areas, {min(r['year'] for r in out)}..{max(r['year'] for r in out)}")


if __name__ == "__main__":
    main()
