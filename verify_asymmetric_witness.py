"""Direct check of the asymmetric 11-colour examples. Standard library only."""
import json
from collections import defaultdict, Counter
from itertools import combinations
from pathlib import Path

from verify_local_parities import V, P, R, patch
from verify_overlaps20 import TRIPLES, rep


def verify():
    data = json.loads(Path(__file__).with_name("asymmetric19.json").read_text())
    assigned = {}

    def add(x, c, new):
        for b in (x, V-x):
            assert len(b) == 16 and c in R
            if new:
                assert b not in assigned
            assert assigned.setdefault(b, c) == c

    for rest, at in patch():
        for c, x in enumerate(at):
            add((V-rest) | {x}, c, False)
    assert len(assigned) == 13634
    for p, q in ((5, 7), (2, 8), (13, 14)):
        core = P-{17+p, 17+q}
        if (p, q) == (13, 14):
            rows = {c: [tuple(sorted((x+c) % 17 for x in TRIPLES[i]))
                        for i in data["13,14"]] for c in R}
        else:
            rows = {int(c): [TRIPLES[i] for i in ids]
                    for c, ids in data[f"{p},{q}"].items()}
            assert len(rows) == 11
        defects = Counter()
        for c, ts in rows.items():
            assert len(ts) == 40
            defects[40-len({rep(t) for t in ts})] += 1
            for t in ts:
                add(core | set(t), c, True)
            link = [b-core for b, d in assigned.items() if d == c and core <= b]
            assert len(link) == 57
            assert sorted(e for t in link for e in combinations(sorted(t), 2)) == list(
                combinations(sorted(V-core), 2))
        if len(rows) == 11:
            assert defects[1] >= 7 and not defects[0]
        print((p, q), "colours by defect", defects)

    faces = defaultdict(set)
    for b, c in assigned.items():
        for x in b:
            colours = faces[b-{x}]
            assert c not in colours
            colours.add(c)
    full = sum(len(v) == 17 for v in faces.values())
    print("Combined blocks and full faces", len(assigned), full)
    assert (len(assigned), full) == (16754, 1480)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    verify()
