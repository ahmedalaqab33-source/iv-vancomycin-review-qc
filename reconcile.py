"""Compare two binary-endpoint extraction snapshots without pooling or editing."""
import csv
import re
import sys
from pathlib import Path

FIELDS = "study arm endpoint window events total source_locator".split()


def snapshot(stream):
    rows = csv.reader(stream, strict=True)
    if next(rows, None) != FIELDS:
        raise ValueError("Unexpected column names or order")
    data = {}
    for line, cells in enumerate(rows, 2):
        cells = [x.strip() for x in cells]
        if len(cells) != len(FIELDS) or not all(cells):
            raise ValueError(f"Invalid record {line}")
        key = tuple(x.casefold() for x in cells[:4])
        if key in data:
            raise ValueError(f"Duplicate study-arm-endpoint-window at record {line}")
        if not all(re.fullmatch("[0-9]+", x) for x in cells[4:6]):
            raise ValueError(f"Counts must be whole numbers at record {line}")
        events, total = map(int, cells[4:6])
        if total < 1 or events > total:
            raise ValueError(f"Invalid binary event counts at record {line}")
        data[key] = (events, total, cells[6], line)
    if not data:
        raise ValueError("No records")
    return data


def changes(old, new):
    for key in sorted(old.keys() | new.keys()):
        if key not in old:
            yield ("added", None, new[key][-1])
        elif key not in new:
            yield ("removed", old[key][-1], None)
        else:
            for i, field in enumerate(FIELDS[4:]):
                if old[key][i] != new[key][i]:
                    yield (field, old[key][-1], new[key][-1])


def read(path):
    with Path(path).open(encoding="utf-8-sig", newline="") as stream:
        return snapshot(stream)


def main(old, new):
    differences = list(changes(read(old), read(new)))
    for field, before, after in differences:
        print(f"{field}: before record {before}, after record {after}")
    print(f"{len(differences)} differences")
    return int(bool(differences))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Usage: python reconcile.py before.csv after.csv")
    try:
        sys.exit(main(*sys.argv[1:]))
    except (ValueError, csv.Error, OSError) as exc:
        sys.exit(f"Check input ({type(exc).__name__})")
