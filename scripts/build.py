"""Build data/*.csv from archive/faostat-extract.csv (FAOSTAT "Crops and livestock products").
    python3 scripts/build.py        (standard library only)

countries.csv   one row per country and year (former states such as the USSR are marked)
regions.csv     world, continents, subregions and country groups, yearly
summary.csv     one row per country: latest figure, share of the world, change over ten years, peak, last year with a figure

scripts/areas.csv says which kind each FAO area is, so a new or renamed area stops the build until someone
classes it. The build also stops if columns or units change, a key repeats, the world series has gaps, ends
early or jumps, the countries don't add up to FAO's world total, too many big producers are missing from the newest year, or
figures already published in data/ disappear. If FAO really has withdrawn figures, check them and run
    python3 scripts/build.py --allow-shrink
"""
import csv, json, pathlib, sys
from collections import defaultdict

ROOT = pathlib.Path(__file__).resolve().parent.parent
CFG = json.loads((ROOT / "scripts" / "items.json").read_text())
COLS = CFG["columns"]  # [{name, item, element, unit}], the headline measure first
MAIN = COLS[0]["name"]
HEADER = ["Area Code", "Area Code (M49)", "Area", "Item Code", "Item Code (CPC)", "Item", "Element Code", "Element",
          "Year Code", "Year", "Unit", "Value", "Flag", "Note"]
STATUS = {"A": "official", "E": "estimated", "I": "imputed", "X": "external", "M": "missing"}


def stop(msg):
    raise SystemExit(f"build: {msg}")


def fmt(v):
    return "" if v is None else f"{v:.2f}".rstrip("0").rstrip(".")


with open(ROOT / "scripts" / "areas.csv", newline="", encoding="utf-8") as f:
    areas = {int(r["fao_code"]): r for r in csv.DictReader(f)}
want = {(c["item"], c["element"]): c for c in COLS}
val, flag = defaultdict(dict), {}  # (area, year) -> column -> value; (area, year) -> headline status
seen = set()
with open(ROOT / "archive" / "faostat-extract.csv", newline="", encoding="utf-8") as f:
    reader = csv.reader(f)
    if next(reader) != HEADER:
        stop("columns changed")
    for row in reader:
        r = dict(zip(HEADER, row))
        c = want.get((r["Item Code"], r["Element Code"]))
        if not c:
            continue
        if r["Unit"] != c["unit"]:
            stop(f"unit changed: {r}")
        a, y = int(r["Area Code"]), int(r["Year"])
        if a not in areas or areas[a]["name"] != r["Area"]:
            stop(f"area not in scripts/areas.csv or renamed: {a} {r['Area']}")
        if (a, y, c["name"]) in seen:
            stop(f"repeated key {r['Area']} {y} {c['name']}")
        seen.add((a, y, c["name"]))
        if r["Flag"] not in STATUS:
            stop(f"unknown flag: {r}")
        v = float(r["Value"]) if r["Value"] else None
        if v is not None and v < 0:
            stop(f"negative value: {r}")
        val[a, y][c["name"]] = v
        if c["name"] == MAIN:
            flag[a, y] = STATUS[r["Flag"]]

kind = lambda a: areas[a]["kind"]
world = next(a for a in areas if kind(a) == "world")
years = sorted(y for a, y in val if a == world and val[a, y].get(MAIN) is not None)
first, last = years[0], years[-1]
if years != list(range(first, last + 1)):
    stop("the world series has gaps")
span = (min(y for _, y in val), max(y for _, y in val))
if (first, last) != span:
    stop(f"the world series covers {first}-{last}, but the file has rows for {span[0]}-{span[1]}")
for y in years[1:]:
    change = val[world, y][MAIN] / val[world, y - 1][MAIN] - 1
    if abs(change) > CFG["max_world_change"]:
        stop(f"the world total changed by {change:.0%} in {y}: wrong units?")
for c in COLS:
    if val[world, last].get(c["name"]) is None:
        stop(f"no world figure for {c['name']} in {last}")
worst = 0
for y in years:
    total = sum(val[a, y].get(MAIN) or 0 for a in areas if kind(a) in ("country", "former") and (a, y) in val)
    gap = abs(total / val[world, y][MAIN] - 1)
    worst = max(worst, gap)
    if gap > CFG["tolerance"]:
        stop(f"{y}: countries add to {total}, world is {val[world, y][MAIN]}")


# A country with a figure last year but none this year is normal when small; a big gap means a half-finished release.
prod = lambda a, y: val[a, y].get(MAIN) if (a, y) in val else None
absent = [a for a in areas if kind(a) == "country" and prod(a, last) is None and prod(a, last - 1)]
if sum(prod(a, last - 1) for a in absent) > CFG["max_absent_share"] * val[world, last - 1][MAIN]:
    stop(f"no {last} figure yet for {[areas[a]['name'] for a in absent]}")


# Leave out places where FAO's figures are always zero or blank. Zeros in other places are kept as FAO gives them.
def ever(a):
    return any((val[k].get(MAIN) or 0) > 0 for k in val if k[0] == a)


used = {a for a, _ in val}
used = {a for a in used if ever(a)}
names = [c["name"] for c in COLS]


def write(name, header, rows):
    (ROOT / "data").mkdir(exist_ok=True)
    with open(ROOT / "data" / name, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)
    print(f"data/{name}: {len(rows)} rows")


# Nothing already published may vanish: compare with the data/ files from the last build.
def check_shrink():
    old = ROOT / "data" / (CFG["file"] + ".csv")
    if not old.exists() or "--allow-shrink" in sys.argv:
        return
    now = {(areas[a]["name"], str(y)): v.get(MAIN) for (a, y), v in val.items() if a in used and kind(a) in ("country", "former")}
    lost, blanked = [], {}
    with open(old, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            k = (r["country"], r["year"])
            if k not in now:
                lost.append(k)
            elif r[MAIN] and now[k] is None:
                blanked[k[1]] = blanked.get(k[1], 0) + float(r[MAIN])
    if lost:
        stop(f"{len(lost)} published rows are gone, such as {lost[:5]}")
    big = {y: round(t) for y, t in blanked.items() if t > 0.001 * val[world, int(y)][MAIN]}
    if big:
        stop(f"published figures are now blank, tonnes lost by year: {big}")


check_shrink()
order = lambda ks: sorted((a for a in used if kind(a) in ks), key=lambda a: areas[a]["name"])
write(CFG["file"] + ".csv", ["country", "iso3", "type", "year", *names, "status"],
      [[areas[a]["name"], areas[a]["iso3"], "country" if kind(a) == "country" else "former state", y, *(fmt(val[a, y].get(n)) for n in names), flag.get((a, y), "")]
       for a in order(("country", "former")) for y in sorted(y for b, y in val if b == a)])
write("regions.csv", ["region", "region_type", "year", *names],
      [[areas[a]["name"], kind(a), y, *(fmt(val[a, y].get(n)) for n in names)]
       for k in ("world", "continent", "subregion", "country group", "combined area") for a in order((k,)) for y in sorted(y for b, y in val if b == a)])
summary = []
for a in order(("country",)):
    s = {y: val[a, y][MAIN] for b, y in val if b == a and val[a, y].get(MAIN) is not None}
    now, then = s.get(last), s.get(last - 10)
    top = max(s.values())
    summary.append([areas[a]["name"], areas[a]["iso3"], last, fmt(now), "" if now is None else f"{100 * now / val[world, last][MAIN]:.2f}",
                    fmt(then), "" if now is None or not then else f"{100 * (now / then - 1):.1f}", max(y for y in s if s[y] == top), fmt(top), max(s), flag.get((a, last), "")])
summary.sort(key=lambda r: -float(r[3] or -1))
write("summary.csv", ["country", "iso3", "year", MAIN, "share_of_world_percent", "ten_years_earlier", "change_over_ten_years_percent", "peak_year", "peak", "last_year_with_figure", "status"], summary)
print(f"{first}-{last}; countries match the world total to within {worst:.3%}")
