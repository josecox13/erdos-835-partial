"""Exact cover enumeration for OVERLAPS20.md. Python 3.10+ and PowerShell 7.4+."""
from itertools import combinations
from pathlib import Path
from tempfile import TemporaryDirectory
import shutil
import subprocess

from verify_local_parities import R, PAIRS, STARTERS, LAYERS

TRIPLES = list(combinations(R, 3))
FIXED = {(p, q): set(ids) for p, q, ids in LAYERS}
FIVE = (2, 4, 5, 7, 8)
ALL_PAIRS = list(combinations(range(15), 2))
TEST = [e for e in ALL_PAIRS if e not in FIXED and
        sum(bool(set(e) & set(f)) for f in FIXED) >= 2]


def rep(t):
    return min(tuple(sorted((y-x) % 17 for y in t)) for x in t)


ORBITS = sorted({rep(t) for t in TRIPLES})


def banned(e, fixed):
    return set().union(*(s for f, s in fixed.items() if set(f) & set(e)))


def instance(e, fixed):
    p, q = e
    allowed = [x for x in PAIRS if x not in STARTERS[p]+STARTERS[q]]
    assert len(allowed) == 120
    omit = banned(e, fixed)
    rows = {}
    for i, t in enumerate(TRIPLES):
        if i in omit:
            continue
        edges = list(combinations(t, 2))
        if all(x in allowed for x in edges):
            rows[i] = [allowed.index(x) for x in edges] + [120+ORBITS.index(rep(t))]
    return rows


def check_layer(e, ids, fixed):
    p, q = e
    assert len(ids) == len(set(ids)) == 40
    assert not set(ids) & banned(e, fixed)
    assert sorted(list(STARTERS[p]+STARTERS[q]) +
                  [x for i in ids for x in combinations(TRIPLES[i], 2)]) == PAIRS
    translates = {tuple(sorted((x+c) % 17 for x in TRIPLES[i])) for i in ids for c in R}
    assert len(translates) == 680


def whole_catalogue(work):
    jobs = {}
    for mode, domain, fixed in (("free", combinations(FIVE, 2), {}),
                                 ("fixed", TEST, FIXED)):
        for p, q in domain:
            file = work / f"{mode}_{p:02d}_{q:02d}.instance"
            jobs[mode, (p, q)] = file
            rows = instance((p, q), fixed)
            file.write_text("".join(" ".join(map(str, [i]+row))+"\n"
                                    for i, row in rows.items()), encoding="ascii")
    shutil.copyfile(Path(__file__).with_name("Enumerate19.cs"), work/"Enumerate19.cs")
    command = ("$ErrorActionPreference='Stop'\n"
               "Add-Type -Path (Resolve-Path ./Enumerate19.cs) -CompilerOptions '/optimize'\n"
               "[Enumerate19]::Run()")
    subprocess.run(["pwsh", "-NoProfile", "-NonInteractive", "-Command", command],
                   cwd=work, check=True)
    cats = {"fixed": {}, "free": {}}
    for (mode, e), file in jobs.items():
        answers = []
        for line in Path(str(file)+".solutions").read_text(encoding="ascii").splitlines():
            ids = [int(x) for x in line.split()]
            check_layer(e, ids, FIXED if mode == "fixed" else {})
            answers.append(sum(1 << x for x in ids))
        assert len(set(answers)) == len(answers)
        cats[mode][e] = sorted(answers)
    return cats


def bits(x):
    while x:
        bit = x & -x
        yield bit.bit_length()-1
        x ^= bit


def build(cat):
    """For each layer option, precompute compatible options on incident pairs."""
    masks = {e: (1 << len(lst))-1 for e, lst in cat.items()}
    incl = {}
    for e, values in cat.items():
        by = [0]*680
        for i, v in enumerate(values):
            for t in bits(v):
                by[t] |= 1 << i
        incl[e] = by
    comp = {}
    for e, f in combinations(cat, 2):
        if not set(e) & set(f):
            continue
        for a, b in [(e, f), (f, e)]:
            compatible = []
            for v in cat[a]:
                avail = masks[b]
                for t in bits(v):
                    avail &= ~incl[b][t]
                compatible.append(avail)
            comp[a, b] = compatible
    return masks, comp


def count(domain, comp):
    if not domain:
        return 1
    e = min(domain, key=lambda k: domain[k].bit_count())
    if len(domain) == 1:
        return domain[e].bit_count()
    rest = {f: r for f, r in domain.items() if f != e}
    constraints = [(f, comp[e, f]) for f in rest if (e, f) in comp]
    total = 0
    for i in bits(domain[e]):
        sub = rest.copy()
        for f, arr in constraints:
            sub[f] &= arr[i]
            if not sub[f]:
                break
        else:
            total += count(sub, comp)
    return total


def maxima(cat):
    """Bron-Kerbosch. Also score triangles on the 15 point labels."""
    vertices = [(e, m) for e, layers in cat.items() for m in layers]
    adj = [sum(1 << j for j, (f, t) in enumerate(vertices)
               if e != f and (not set(e) & set(f) or not m & t))
           for e, m in vertices]
    assert len(adj) == 100 and sum(a.bit_count() for a in adj) == 2*3599
    base = [0]*15
    for i, j in ALL_PAIRS:
        if (i, j) not in cat:
            base[i] |= 1 << j
            base[j] |= 1 << i
    start = sum((base[i] & base[j]).bit_count() for i, j in ALL_PAIRS
                if base[i] >> j & 1)//3
    assert start == 60
    size = score = 0

    def visit(options, excluded, length, triangles):
        nonlocal size, score
        if not (options | excluded):
            size = max(size, length)
            score = max(score, triangles)
            return
        pivot = max(bits(options | excluded), key=lambda u: (adj[u] & options).bit_count())
        for i in bits(options & ~adj[pivot]):
            (p, q), _ = vertices[i]
            gain = (base[p] & base[q]).bit_count()
            base[p] |= 1 << q
            base[q] |= 1 << p
            visit(options & adj[i], excluded & adj[i], length+1, triangles+gain)
            base[p] ^= 1 << q
            base[q] ^= 1 << p
            options ^= 1 << i
            excluded |= 1 << i

    visit((1 << len(vertices))-1, 0, 0, start)
    return size, score


def partitions(n, top):
    if n == 0:
        yield ()
    for k in range(min(n, top), 0, -1):
        for tail in partitions(n-k, k):
            yield (k,) + tail


def possible_omissions(part):
    # Each type must be absent in some block orbit. That orbit has to
    # be tiled by copies of the other types.
    for i in range(len(part)):
        sums = {0}
        for k in part[:i]+part[i+1:]:
            sums = {s+j*k for s in sums for j in range((17-s)//k+1)}
        if 17 not in sums:
            return False
    return True


def check_gap():
    cases = [p for p in partitions(17, 6)
             if sum(x*x for x in p) >= 81 and possible_omissions(p)]
    assert set(cases) == {(6, 6, 3, 1, 1), (6, 5, 5, 1)}

    def shift(s, d):
        return {(x+d) % 17 for x in s}

    def profile(s):
        return [len(s & shift(s, d)) for d in range(1, 9)]

    # Two copies of the six-set tile an orbit together with a translate
    # of one five-set. Normalise their difference to 1 and put 0 in A.
    for tail in combinations(R[1:], 5):
        a = {0, *tail}
        pa = profile(a)
        if pa[0]:
            continue
        leftover = set(R) - a - shift(a, 1)
        for d in R:
            b = shift(leftover, d)
            if a & b or min(profile(b)):
                continue
            pb = profile(b)
            for singleton in set(R) - a - b:
                c = set(R) - a - b - {singleton}
                pc = profile(c)
                if not min(pc):
                    assert min(x+y+z for x, y, z in zip(pa, pb, pc)) <= 3
    print("Translation gap checked", 14 * 2**15)


def verify(cats):
    check_gap()
    free, fixed = cats["free"], cats["fixed"]
    assert sorted(free) == list(combinations(FIVE, 2))
    assert sorted(fixed) == TEST and len(TEST) == 60
    assert sum(not v for v in fixed.values()) == 21
    assert [len(free[e]) for e in sorted(free)] == [
        488, 505, 506, 477, 451, 492, 458, 478, 421, 496]
    for e, values in free.items():
        if e in fixed:
            forbidden = sum(1 << t for t in banned(e, FIXED))
            assert [v for v in values if not v & forbidden] == fixed[e]
    for i, p, q in ((2, 5, 7), (7, 2, 8), (4, 13, 14)):
        e = (p, q)
        nearby = {k: v for k, v in FIXED.items() if i in k}
        assert len(nearby) == 2
        if e in free:
            mask = sum(1 << t for t in banned(e, nearby))
            local = sum(not v & mask for v in free[e])
        else:
            assert banned(e, nearby) == banned(e, FIXED)
            local = len(fixed[e])
        print("Missing pair, local and fixed", e, local, len(fixed[e]), flush=True)
        assert (local, len(fixed[e])) == {2: (5, 0), 7: (3, 0), 4: (2, 2)}[i]
    masks, comp = build(free)
    four = [count({e: masks[e] for e in combinations(s, 2)}, comp)
            for s in combinations(FIVE, 4)]
    print("Four labels", four, flush=True)
    assert four == [61, 48, 61, 65, 62]
    for k in (9, 8):
        counts = [count({e: masks[e] for e in edges}, comp)
                  for edges in combinations(sorted(free), k)]
        print(k, "layers", counts, flush=True)
        assert sum(counts) == {9: 0, 8: 12}[k]
    result = maxima(fixed)
    print("Maximum number of layers and maximum triangle count", result)
    assert result == (11, 94)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    with TemporaryDirectory() as work:
        verify(whole_catalogue(Path(work).resolve()))
