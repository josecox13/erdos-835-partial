"""Find and check simultaneous abstract residue tables on all eight-sets of 32 points."""
from collections import Counter
from itertools import combinations_with_replacement
from math import comb, factorial, prod

import numpy as np

from verify_eight_residues import CHOICES, S, basis, constraints, subs


def representatives(n):
    small = [u for u in combinations_with_replacement(range(5), 4) if sum(u) <= n]
    total = 0
    for a, b in combinations_with_replacement(small, 2):
        if sum(a)+sum(b) != n:
            continue
        def size(h):
            return factorial(4)//prod(factorial(i) for i in Counter(h).values())
        orbit = size(a)*size(b)*(1+(a != b))*prod(comb(4, i) for i in a+b)
        total += orbit
        points = tuple(4*j+i for j, k in enumerate(a+b) for i in range(k))
        yield points, orbit
    assert total == comb(32, n)


def key(u, v):
    # Both sides have four points. In each cell record the two multiplicities.
    def ordered(a, b):
        counts = [0]*8
        for i in a:
            counts[i//4] += 5
        for i in b:
            counts[i//4] += 1
        return tuple(sorted([tuple(sorted(counts[:4])), tuple(sorted(counts[4:]))]))
    return min(ordered(u, v), ordered(v, u))


def pick(points, mask):
    return tuple(x for i, x in enumerate(points) if mask >> i & 1)


def solve():
    checks = constraints()
    index = {}
    local = []
    for s, weight in representatives(8):
        def var(q):
            k = key(pick(s, q), pick(s, S ^ q))
            return index.setdefault(k, len(index))
        local.append((weight, [var(x | y) for x, y in CHOICES]))
    n = len(index)
    assert len(local) == 59 and n == 303
    print("Eight-set orbits and variables", len(local), n, flush=True)
    family = []
    for s, _ in representatives(7):
        for q in subs(127, 4):
            u, v = pick(s, q), pick(s, 127 ^ q)
            family.append([index[key(u, v+(j,))] for j in range(32) if j not in s])

    def collapse(m, columns):
        out = np.zeros((len(m), n+1), dtype=np.int32)
        for i, j in enumerate(columns+[-1]):
            out[:, j] += m[:, i]
        return basis(out)

    lhs = basis(np.vstack([collapse(checks, c) for _, c in local]))
    together = np.zeros((len(family), n+1), dtype=np.int32)
    for i, row in enumerate(family):
        for j in row:
            together[i, j] += 1
    reduced = basis(np.vstack((lhs, together)))
    assert (len(lhs), len(reduced)) == (229, 278)
    print("Ranks before and after the overlap equations", len(lhs), len(reduced))
    val = np.zeros(n, dtype=np.int32)
    for row in reduced:
        assert np.any(row[:-1])
        val[np.flatnonzero(row)[0]] = -row[-1] % 5

    # Check every original equation again, independently of row reduction.
    sizes = Counter()
    for weight, columns in local:
        values = val[columns]
        assert not np.any((checks @ np.append(values, 1)) % 5)
        sizes[int(np.count_nonzero(values))] += weight
    assert sum(sizes.values()) == comb(32, 8)
    assert (min(sizes), max(sizes)) == (66, 210)
    for row in family:
        assert len(row) == 25 and sum(int(val[j]) for j in row) % 5 == 0
    print("Verified", sum(sizes.values()), "tables up to the stated symmetry")
    print("Min and max support for this construction", min(sizes), max(sizes))
    return {k:int(val[i]) for k,i in index.items()}


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    solve()
