"""Residues for the exceptional case in INTERSECTION_GCD.md. Python 3.10+ and NumPy."""
from collections import Counter
from math import comb
from itertools import combinations
from functools import lru_cache

import numpy as np


S = 255
P = [1 << i for i in range(8)]


@lru_cache(None)
def subs(x, k):
    return [sum(c) for c in combinations([p for p in P if p & x], k)]


def pair(x, y):
    return (x, y) if x < y else (y, x)


def crossing(x):
    if not x:
        yield [(0, 1)]
        return
    a, *others = subs(x, 1)
    for b in others:
        for m in crossing(x ^ a ^ b):
            yield [(y | z, u*v) for y, u in m for z, v in ((a, 1), (b, -1))]


def basis(matrix):
    a = np.array(matrix, dtype=np.int32) % 5
    i = 0
    for j in range(a.shape[1]):
        pivots = np.flatnonzero(a[i:, j])
        if not len(pivots):
            continue
        b = i+int(pivots[0])
        a[[i, b]] = a[[b, i]]
        a[i] = a[i] * pow(int(a[i, j]), -1, 5) % 5
        touched = np.flatnonzero(a[:, j])
        other = touched[touched != i]
        a[other] = (a[other] - a[other, j, None]*a[i]) % 5
        i += 1
    return a[:i]


E = sorted(subs(S, 2))
CHOICES = [(x, y) for x in E for y in E if x < y and not x & y]
COLS = [(i, p) for i in E for p in P if not i & p]


def constraints():
    # Coordinates are the 210 residues followed by a constant column.
    unit = np.eye(211, dtype=np.int32)
    one = unit[-1]
    h = {(0, 0): one}
    for x, y in combinations(P, 2):
        h[x, y] = one
    for q, u in zip(CHOICES, unit):
        h[q] = 4*u-one

    def g(i, j):
        c = i & j
        return (-1)**c.bit_count() * h[pair(i ^ c, j ^ c)]

    eq = []
    for i, p in COLS:
        eq.append(sum(h[pair(i, p | a)] for a in subs(S ^ i ^ p, 1))-4*one)
    initial = basis(eq)
    assert len(initial) == 140
    # Solve the unsigned inclusion matrix from pairs to triples on five points.
    for i in subs(S, 3):
        pairs, trips = subs(S ^ i, 2), subs(S ^ i, 3)
        mat = [[int(j & t == j) for t in trips] for j in pairs]
        rhs = [2*sum(g(i ^ p, j) for p in subs(i, 1)) for j in pairs]
        aug = basis(np.hstack((mat, rhs)))
        assert np.array_equal(aug[:, :10], np.eye(10))
        for t, val in zip(trips, aug[:, 10:]):
            q = pair(i, t)
            if q in h:
                eq.append(h[q]-val)
            else:
                h[q] = val
    for i in subs(S, 4):
        for j in subs(S ^ i, 3):
            val = 2*sum(g(i ^ p, j) for p in subs(i, 1))
            q = pair(i, S ^ i)
            if q in h:
                eq.append(h[q]-val)
            else:
                h[q] = val
    assert len(basis(eq)) == 140
    # Each matching vector must map to a constant on the 70 four-sets.
    sets = subs(S, 4)
    gram = np.array([[g(i, j) for j in sets] for i in sets])
    for m in crossing(S):
        image = sum(sign*gram[:, sets.index(j)] for j, sign in m)
        eq.extend(image[1:]-image[0])
    reduced = basis(eq)
    assert len(reduced) == 153 and np.any(reduced[-1, :-1])
    return reduced


def minima():
    # A row (two disjoint pairs) covers four requirements (pair, third point).
    ix = {v: i for i, v in enumerate(COLS)}
    rows = [[ix[x, p] for p in subs(y, 1)]+[ix[y, p] for p in subs(x, 1)]
            for x, y in CHOICES]
    cols = [0]*168
    for r, cs in enumerate(rows):
        for c in cs:
            cols[c] |= 1 << r
    clear = [sum(1 << c for c in cs) for cs in rows]
    exclude = [cols[a] | cols[b] | cols[c] | cols[d] for a, b, c, d in rows]

    def grow(need, available, selected):
        if not need:
            yield selected
            return
        best = 6
        rest = need
        while rest:
            bit = rest & -rest
            rest -= bit
            pool = available & cols[bit.bit_length()-1]
            size = pool.bit_count()
            if size < best:
                which, best = pool, size
                if size <= 1:
                    break
        while which:
            bit = which & -which
            which -= bit
            r = bit.bit_length()-1
            yield from grow(need ^ clear[r], available & ~exclude[r], selected + (r,))

    return grow((1 << 168)-1, (1 << 210)-1, ())


def verify():
    assert all(comb(32-i, 16)//17 % 5 == 0 for i in range(8))
    assert comb(24,16)//17 == 43263
    tests = constraints()
    print("Local rank and free entries", len(tests), 210-len(tests), flush=True)
    stats = Counter()
    survivors = []
    for selected in minima():
        assert len(selected) == 42
        occ = Counter(CHOICES[r][0] | CHOICES[r][1] for r in selected)
        key = tuple(list(occ.values()).count(i) for i in (1, 2, 3))
        passed = not np.any((tests[:, selected].sum(axis=1)+tests[:, -1]) % 5)
        stats[key, passed] += 1
        if passed:
            assert key == (0, 0, 14)
            assert all(sum(t & u == u for t in occ) == 1 for u in subs(S, 3))
            survivors.append(frozenset(occ))
    print("Minimum supports grouped by quadruple multiplicities and pass status", stats)
    assert stats == {((42,0,0), False): 1080, ((30,6,0), False): 1680,
                     ((20,8,2), False): 2520, ((8,8,6), False): 630,
                     ((12,12,2), False): 420, ((0,0,14), True): 30}
    assert sum(stats.values()) == 6360
    assert len(set(survivors)) == len(survivors) == 30
    return tests


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    verify()
