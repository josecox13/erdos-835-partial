"""Centres of the 19- through 32-point links. Python 3.10+ and PowerShell 7.4+."""
from itertools import combinations
from pathlib import Path
from tempfile import TemporaryDirectory

from verify_asymmetric19 import (ORBIT, R, STARTERS, FIXED, bits, check,
                                 instance, read, run, write)
from verify_overlaps20 import build

LABELS = list(combinations(range(15), 3))


def table(row):
    t = [[i if i == j else None for j in R] for i in R]
    for c in R:
        for x, y in row:
            a, b = (x+c) % 17, (y+c) % 17
            assert t[a][b] is None
            t[a][b] = t[b][a] = c
    assert all(v is not None for r in t for v in r)
    return t


def maps(a, b):
    # The images of 0 and 1 force every image by table evaluation.
    steps = []
    use = [0, 1]
    while True:
        old = len(use)
        for x in use.copy():
            for y in use.copy():
                v = a[x][y]
                if v not in use:
                    use.append(v)
                    steps.append((x, y, v))
        if old == len(use):
            break
    assert len(use) == 17
    for d in range(1, 17):
        m = [0, d]+[None]*15
        for x, y, z in steps:
            m[z] = b[m[x]][m[y]]
        if len(set(m)) == 17 and all(m[a[x][y]] == b[m[x]][m[y]] for x in R for y in R):
            yield tuple(m)


def symmetries():
    tabs = [table(row) for row in STARTERS]
    found = {(i, j, m) for i, a in enumerate(tabs) for j, b in enumerate(tabs)
             for m in maps(a, b)}
    assert found == {(i, i, tuple(R)) for i in range(15)} | {
        (12, 14, tuple((14*x) % 17 for x in R)),
        (14, 12, tuple((11*x) % 17 for x in R))}
    print("Normalised table isomorphisms", len(found))


def catalogue(work):
    jobs = {}
    for e in combinations(range(15), 2):
        if e in FIXED:
            continue
        file = work/f"edge{e[0]:02d}_{e[1]:02d}.instance"
        write(file, ([i]+r for i, r in instance(e, FIXED).items()))
        jobs[e] = file
    run(work, "Enumerate19")
    out = {}
    for e, file in jobs.items():
        out[e] = []
        for ids in read(file):
            check(e, ids)
            assert len({ORBIT[i] for i in ids}) == 40
            out[e].append(sum(1 << i for i in ids))
        assert len(out[e]) == len(set(out[e]))
        out[e].sort()
    return out


def edge(i, j):
    return min(i, j), max(i, j)


def local_bounds(cat):
    # Bit sets of catalogue entries incident with each triple.
    by = {}
    for e, lst in cat.items():
        by[e] = [0]*680
        for j, mask in enumerate(lst):
            for i in bits(mask):
                by[e][i] |= 1 << j

    def allowed(mask, e):
        ans = (1 << len(cat[e]))-1
        for i in bits(mask):
            ans &= ~by[e][i]
            if not ans:
                break
        return ans

    number = {t: j for j, t in enumerate(LABELS)}
    out = []
    degrees = []
    for i in range(15):
        nodes = [(j, mask) for j in range(15) if j != i for mask in cat[edge(i, j)]]
        good = []
        higher = [0]*len(nodes)
        tags = {}
        # Which entries on the opposite edge can close this triangle?
        side = [{k: allowed(mask, edge(j, k)) for k in range(15) if k not in (i, j)}
                for j, mask in nodes]
        for x, (j, a) in enumerate(nodes):
            compatible = 0
            for y in range(x):
                k, b = nodes[y]
                if j != k and not a & b:
                    compatible |= 1 << y
                    if side[x][k] & side[y][j]:
                        higher[y] |= 1 << x
                        tags[x, y] = 1 << number[tuple(sorted((i, j, k)))]
            good.append(compatible)
        patterns = set()
        degree = 0

        def search(pool, sel, score):
            nonlocal degree
            degree = max(degree, sel.bit_count())
            patterns.add(score)
            for x in bits(pool):
                added = sum(tags[y, x] for y in bits(higher[x] & sel))
                search(pool & good[x], sel | (1 << x), score | added)

        search((1 << len(nodes))-1, 0, 0)
        maximal = []
        for pattern in sorted(patterns, key=int.bit_count, reverse=True):
            if all(p & pattern != pattern for p in maximal):
                maximal.append(pattern)
        print(i, "degree, maximal profiles, triangles", degree, len(maximal),
              max(p.bit_count() for p in maximal), flush=True)
        degrees.append(degree)
        out.append(maximal)
    assert sum(degrees)//2 == 32
    return out


def candidates(profiles):
    used = sorted({x for pp in profiles for p in pp for x in bits(p)})
    assert len(used) == 138
    contains = [sum(1 << x for x in used if i in LABELS[x]) for i in range(15)]

    def allowed_at(i, selection):
        return any(s & selection == selection for s in profiles[i])

    adj = {x: sum(1 << y for y in used if x != y and
                  all(allowed_at(i, (1 << x) | (1 << y))
                      for i in set(LABELS[x]) & set(LABELS[y]))) for x in used}

    def find(pool, sel):
        if sel.bit_count() + pool.bit_count() < 9:
            return
        if sel.bit_count() == 9:
            yield sel
            return
        while pool:
            x = pool.bit_length()-1
            pool ^= 1 << x
            ss = sel | (1 << x)
            if all(allowed_at(i, contains[i] & ss) for i in LABELS[x]):
                yield from find(pool & adj[x], ss)

    yield from find(sum(1 << x for x in used), 0)


def feasible(domain, comp):
    if not domain:
        return True
    e = min(domain, key=lambda k: domain[k].bit_count())
    rest = {f: r for f, r in domain.items() if f != e}
    constraints = [(f, comp[e, f]) for f in rest if (e, f) in comp]
    for i in bits(domain[e]):
        sub = rest.copy()
        for f, arr in constraints:
            sub[f] &= arr[i]
            if not sub[f]:
                break
        else:
            if feasible(sub, comp):
                return True
    return False


def verify(catalogues):
    assert set(catalogues) == set(combinations(range(15), 2))-FIXED.keys()
    assert sum(map(len, catalogues.values())) == 4178
    cat = dict(catalogues)
    for e, ids in FIXED.items():
        cat[e] = [sum(1 << j for j in ids)]
    profiles = local_bounds(cat)
    masks, comp = build(catalogues)

    def works(sets):
        need = {e for s in sets for e in combinations(s, 2)}-FIXED.keys()
        return feasible({e: masks[e] for e in sorted(need)}, comp)

    nine = list(candidates(profiles))
    assert len(nine) == len(set(nine)) == 533
    assert not any(works(LABELS[x] for x in bits(s)) for s in nine)
    print("Ruled out all", len(nine), "remaining sets of nine triangles")
    quads = [s for s in combinations(range(15), 4) if works([s])]
    assert quads == [(0, 1, 9, 11), (0, 1, 10, 12), (0, 1, 11, 12), (9, 10, 11, 12)]
    assert not any(works(pair) for pair in combinations(quads, 2))
    print("Possible four-sets, no two together", quads)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    symmetries()
    with TemporaryDirectory() as name:
        verify(catalogue(Path(name).resolve()))
