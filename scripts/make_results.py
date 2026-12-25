"""Recompute results/ (consistency checks, reference values for R and Kotlin) and the page data.

    python scripts/make_results.py
"""

import csv
import json
import re
from pathlib import Path

import youthneeds as ys

ROOT = Path(__file__).resolve().parents[1]
C = ys.load_claims()


def v(key):
    return ys.value(C, key)


def checks():
    """Rows: check, worked out, reported, unit, reading."""
    return [
        ("Protein need of a man of 65 kg, at 0.83 g per kg", f"{0.83 * 65:.0f}", "54", "g a day",
         "agrees"),
        ("Protein need of a woman of 55 kg, at 0.83 g per kg", f"{0.83 * 55:.0f}", "46", "g a day",
         "agrees"),
        ("Say they know their protein need but do not",
         f"{v('protein_know') - v('protein_right'):.0f}", "", "% of adults, at least",
         "derived: 74 minus 44"),
        ("Distrust or do not believe sustainability claims",
         f"{v('green_distrust') + v('green_accurate'):.0f}", "", "% at most",
         "25 plus 20: more than half said neither"),
    ]


def reference():
    """Rows: function, arguments separated by spaces, value."""
    rows = []

    def add(name, args, result):
        rows.append((name, " ".join(repr(float(x)) for x in args), repr(float(result))))

    add("wilson_low", (0.65, 121), ys.wilson(0.65, 121)[0])
    add("wilson_low", (0.74, 1250), ys.wilson(0.74, 1250)[0])
    add("wilson_low", (0, 50), ys.wilson(0, 50)[0])
    add("wilson_low", (1, 50), ys.wilson(1, 50)[0])
    add("wilson_high", (0.65, 121), ys.wilson(0.65, 121)[1])
    add("wilson_high", (0.74, 1250), ys.wilson(0.74, 1250)[1])
    add("wilson_high", (0, 50), ys.wilson(0, 50)[1])
    add("wilson_high", (1, 50), ys.wilson(1, 50)[1])
    add("difference_low", (0.34, 14384, 0.3, 8211), ys.difference(0.34, 14384, 0.3, 8211)[0])
    add("difference_low", (0.6, 40, 0.5, 30), ys.difference(0.6, 40, 0.5, 30)[0])
    add("difference_high", (0.34, 14384, 0.3, 8211), ys.difference(0.34, 14384, 0.3, 8211)[1])
    add("difference_high", (0.6, 40, 0.5, 30), ys.difference(0.6, 40, 0.5, 30)[1])
    return rows


def write(name, header, rows):
    path = ROOT / "results" / name
    with open(path, "w", encoding="utf-8", newline="") as handle:
        out = csv.writer(handle, lineterminator="\n")
        out.writerow(header)
        out.writerows(rows)
    print(f"{path.relative_to(ROOT)}: {len(rows)} rows")


def embed():
    """Put the claims into docs/index.html, which must work as a single file."""
    keep = ("id", "topic", "region", "group", "metric", "value", "low", "high", "unit", "period",
            "n", "source", "check", "check_url", "note")
    data = [{k: r[k] for k in keep if r[k] not in ("", None)} for r in C.values()]
    text = ",\n".join(json.dumps(d, ensure_ascii=False) for d in data).replace("</", "<\\/")
    path = ROOT / "docs" / "index.html"
    page = path.read_text(encoding="utf-8")
    page, found = re.subn(r"/\*claims\*/.*?/\*end\*/", lambda _: f"/*claims*/[{text}]/*end*/", page,
                          count=1, flags=re.S)
    if not found:
        raise SystemExit("docs/index.html has no place for the claims")
    path.write_text(page, encoding="utf-8")
    print(f"docs/index.html: {len(data)} claims")


if __name__ == "__main__":
    write("checks.csv", ("check", "worked_out", "reported", "unit", "reading"), checks())
    write("reference.csv", ("function", "arguments", "value"), reference())
    embed()
