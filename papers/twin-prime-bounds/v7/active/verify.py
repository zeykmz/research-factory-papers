"""Check the entire fixed selection, optionally against the v6 source files."""
from pathlib import Path
import sys

here = Path(__file__).resolve().parent

def rows(path, width):
    data = []
    for line in path.read_text().splitlines():
        row = tuple(map(int, line.split()))
        assert len(row) == width, (path, line)
        data.append(row)
    return data

def amounts(path):
    data = rows(path, 4)
    table = {(i, j, k): value for i, j, k, value in data}
    assert len(table) == len(data) and all(v > 0 for v in table.values())
    return table

def check(source=None):
    old = amounts(here / "reference.txt")
    new = amounts(here / "revised.txt")
    assert len(old) == 3490 and old.keys() == new.keys()
    assert all(128 <= i < 160 and 80 <= j <= i and 28 <= k <= j and k < 88
               for i, j, k in old)
    if source is not None:
        selected = rows(source / "selected.txt", 3)
        full = amounts(source / "active16000.txt")
        assert selected == sorted(old) and len(full) == 19937
        assert old == {key: full[key] for key in selected}
        print("v6 selected.txt and active16000.txt matched")
    gains = {key: new[key] - old[key] for key in old}
    assert min(gains.values()) >= 0
    changes = sum(v > 0 for v in gains.values())
    a, b, d = sum(old.values()), sum(new.values()), sum(gains.values())
    assert (changes, a, b, d) == (476, 601757562726363, 601799878617553, 42315891190)
    print("selected", len(old), "improved", changes, "unchanged", len(old)-changes)
    print("previous", a, "revised", b, "gain", d)

if __name__ == "__main__":
    if not __debug__ or len(sys.argv) > 2:
        raise SystemExit("Run python3 verify.py [path/to/v6/third] without -O")
    check(Path(sys.argv[1]) if len(sys.argv) == 2 else None)
