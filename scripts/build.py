"""Build data/canada-unemployment-by-province.csv from Statistics Canada table 14-10-0287-01 (archive/lfs.zip).
    python3 scripts/build.py   (standard library only; streams the 1.2 GB CSV inside the zip)

One row per month since January 1976 and area (Canada and the ten provinces): unemployment, employment and
participation rates and the labour force, employed and unemployed in thousands. Seasonally adjusted estimates for
people aged 15 and over, all genders. Stops if a column or area is missing, a value repeats, or a row is incomplete.
"""
import csv, io, pathlib, zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
AREAS = ["Canada", "Newfoundland and Labrador", "Prince Edward Island", "Nova Scotia", "New Brunswick", "Quebec",
         "Ontario", "Manitoba", "Saskatchewan", "Alberta", "British Columbia"]
MEASURES = {"Unemployment rate": "unemployment_rate", "Participation rate": "participation_rate",
            "Employment rate": "employment_rate", "Labour force": "labour_force_thousands",
            "Employment": "employed_thousands", "Unemployment": "unemployed_thousands"}
FIELDS = ["month", "area"] + list(MEASURES.values())


def fail(msg):
    raise SystemExit(f"build: {msg}")


cells = {}
with zipfile.ZipFile(ROOT / "archive" / "lfs.zip") as z, z.open("14100287.csv") as raw:
    rd = csv.DictReader(io.TextIOWrapper(raw, encoding="utf-8-sig"))
    need = {"REF_DATE", "GEO", "Labour force characteristics", "Gender", "Age group", "Statistics", "Data type", "VALUE"}
    if not need <= set(rd.fieldnames):
        fail(f"columns changed: missing {need - set(rd.fieldnames)}")
    for r in rd:
        m = MEASURES.get(r["Labour force characteristics"])
        if (m and r["Gender"] == "Total - Gender" and r["Age group"] == "15 years and over"
                and r["Statistics"] == "Estimate" and r["Data type"] == "Seasonally adjusted"):
            k = (r["REF_DATE"], r["GEO"], m)
            if k in cells:
                fail(f"duplicate value for {k}")
            cells[k] = r["VALUE"]
months = sorted({k[0] for k in cells})
areas = {k[1] for k in cells}
if areas != set(AREAS):
    fail(f"areas changed: {sorted(areas ^ set(AREAS))}")
out = []
for mo in months:
    for a in AREAS:
        row = {"month": mo, "area": a}
        for m in MEASURES.values():
            v = cells.get((mo, a, m), "")
            if v == "":
                fail(f"{mo} {a}: no {m}")
            row[m] = v
        out.append(row)
with open(ROOT / "data" / "canada-unemployment-by-province.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=FIELDS, lineterminator="\n")
    w.writeheader()
    w.writerows(out)
print(f"data/canada-unemployment-by-province.csv: {len(out)} rows, {months[0]} to {months[-1]}")
