"""Direct certificate for SIX_COLOURS.md using the Python standard library."""
from collections import Counter, defaultdict
from itertools import combinations
import json
from pathlib import Path

from verify_local_parities import V, P, R, patch
from verify_overlaps20 import TRIPLES, FIXED, rep, check_layer


def verify(data):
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

    full = 0
    links = {}
    for pair, section in data.items():
        p, q = map(int, pair.split(","))
        assert 0 <= p < q < 15
        core = P-{17+p, 17+q}
        if isinstance(section, list):
            assert all(0 <= j < 680 for j in section)
            rows = {c: [tuple(sorted((x+c) % 17 for x in TRIPLES[i]))
                        for i in section] for c in R}
            full += 1
        else:
            assert (p, q) in ((5, 7), (2, 8))
            assert all(0 <= j < 680 for ids in section.values() for j in ids)
            rows = {int(c): [TRIPLES[i] for i in ids] for c, ids in section.items()}
            defects = Counter(40-len({rep(t) for t in ts}) for ts in rows.values())
            assert defects[1] >= 6 and not defects[0]
            print(pair, "colours by defect", defects)
        links[p, q] = (core, set(rows))
        for c, ts in rows.items():
            assert len(ts) == 40
            for t in ts:
                add(core | set(t), c, True)

    if len(links) != full:
        assert len(links[5, 7][1]) == 11 and len(links[2, 8][1]) == 12
        assert len(links) == full+2
    for core, colours in links.values():
        groups = defaultdict(list)
        for b, c in assigned.items():
            if core <= b:
                groups[c].append(b-core)
        required = list(combinations(sorted(V-core), 2))
        for c in colours:
            assert len(groups[c]) == 57
            assert sorted(e for t in groups[c] for e in combinations(sorted(t), 2)) == required

    faces = defaultdict(int)
    for b, c in assigned.items():
        assert assigned[V-b] == c
        for x in b:
            f = b-{x}
            assert not (faces[f] >> c & 1)
            faces[f] |= 1 << c
    complete = sum(v == (1 << 17)-1 for v in faces.values())
    print("New cyclic layers, total blocks and complete faces", full, len(assigned), complete)
    assert len(assigned) == 13634+2*40*sum(len(cols) for _, cols in links.values())
    assert complete == 1344+136*full
    return full


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    data = json.loads(Path(__file__).with_name("six_witness.json").read_text())
    assert verify(data) == 13
    optimum = json.loads(Path(__file__).with_name("cyclic_layers.json").read_text())
    assert verify(optimum) == 16
    assert all(isinstance(row, list) for row in optimum.values())
    selected = dict(FIXED)
    for pair, ids in optimum.items():
        e = tuple(map(int, pair.split(",")))
        check_layer(e, ids, selected)
        selected[e] = set(ids)
    assert len(selected) == 23
    cyclic = json.loads(Path(__file__).with_name("cyclic_triangles.json").read_text())
    assert verify(cyclic) == 12
    chosen = dict(FIXED)
    for pair, ids in cyclic.items():
        e = tuple(map(int, pair.split(",")))
        check_layer(e, ids, chosen)
        chosen[e] = set(ids)
    for s, total in ((3, 8), (4, 1)):
        complete = [a for a in combinations(range(15), s)
                    if all(e in chosen for e in combinations(a, 2))]
        assert len(complete) == total
        print("All pairs cyclic", complete)
