from pathlib import Path
import csv
from statistics import median

root = Path(__file__).resolve().parent


def records(filename):
    with (root / filename).open(newline="") as source:
        return list(csv.DictReader(source))



def chart(title, items, fmt):
    """Write a horizontal bar chart. Values must be nonnegative."""
    h = 96 + len(items) * 41
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 {h}" font-family="Arial,sans-serif">',
           '<rect width="100%" height="100%" rx="12" fill="#10283b"/>',
           f'<text x="28" y="43" fill="white" font-size="21" font-weight="bold">{title}</text>']
    peak = max(value for _, value in items) or 1
    for i, (label, value) in enumerate(items):
        y = 72 + 41 * i
        width = 448 * value / peak
        svg.extend([f'<text x="28" y="{y+16}" font-size="16" fill="#dcebf4">{label}</text>',
                    f'<rect x="210" y="{y}" width="448" height="20" fill="#203e51" rx="3"/>',
                    f'<rect x="210" y="{y}" width="{width:.2f}" height="20" fill="#5bd4bc" rx="3"/>',
                    f'<text x="766" y="{y+16}" text-anchor="end" font-size="16" fill="white">{value:{fmt}}</text>'])
    (root / "results.svg").write_text("\n".join(svg + ["</svg>"]), encoding="utf-8")


from collections import defaultdict

runs = defaultdict(list)
for record in records("clusters.csv"):
    key = record["unit"], int(record["actual"])
    runs[key].append(int(record["count"]))

items = []
for (unit, k), counts in sorted(runs.items()):
    assert len(counts) == k
    shares = [n / sum(counts) for n in counts]
    effective = 1 / sum(p ** 2 for p in shares)
    print(unit, k, "observations", sum(counts), "largest share", max(shares), "effective", effective)
    items.append((f"{unit.title()} / {k} groups", effective))
chart("ISO Cluster  /  Effective number of groups", items, ".2f")
