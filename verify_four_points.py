"""Checks for FOUR_POINTS.md. Python 3.10+ and the local design generators."""

from collections import Counter
from itertools import combinations, permutations
from math import comb, isqrt

from verify_transposition import relabellings
from verify_trades import designs


L = comb(32, 16) // (17*62)
M = L // 15


def alternating(*values):
    return (-1) ** (sum(values) + sum(i > j for i, j in combinations(values, 2)))


def small(k):
    """Direct incidence checks, using no transposition formula."""
    V = range(2*k)
    A = frozenset(designs(k))
    D = next(d for d in relabellings(A, 2*k) if not d & A)
    families = {(i, j): [X - {i} for X in A if i in X and j not in X
                         and (X - {i}) | {j} in D] for i, j in permutations(V, 2)}
    t = {(i, j, z): sum(z not in P for P in families[i, j])
         for i, j, z in permutations(V, 3)}
    counts = Counter()
    for quad in combinations(V, 4):
        assert sum(t[u] for u in combinations(quad, 3)) % 2 == 0
        scores = []
        for i, j, z, w in permutations(quad):
            m = sum((z in P) == (w in P) for P in families[i, j])
            assert m == sum((i in P) == (j in P) for P in families[z, w])
            assert m % 2 == (len(families[i, j]) + t[i, j, z] + t[i, j, w]) % 2
            swap = {i: j, j: i, z: w, w: z}
            moved = sum(frozenset(swap.get(x, x) for x in b) in D for b in A)
            assert moved == 6*m
            if i == quad[0] and z < w:
                scores.append(m)
        counts[tuple(sorted(scores))] += 1
    expected = {4: {(0, 0, 0): 28, (0, 1, 1): 42},
                6: {(0, 4, 4): 165, (2, 2, 4): 330}}
    assert counts == expected[k]
    print("Direct incidence checks, k =", k, dict(counts))


def conference():
    squares = {i*i % 31 for i in range(1, 31)}

    def entry(i, j):
        if i == j:
            return 0
        if 31 in (i, j):
            return 1 if i == 31 else -1
        return 1 if (j-i) % 31 in squares else -1

    v = range(32)
    s = [[entry(i, j) for j in v] for i in v]
    for i in v:
        for j in v:
            assert s[i][j] == -s[j][i]
            assert sum(a*b for a, b in zip(s[i], s[j])) == 31*(i == j)
    return s


def check_signs():
    v = range(32)
    s = conference()
    U = {(i, j, z): s[i][j]*s[i][z]*s[j][z] for i, j, z in permutations(v, 3)}
    for i, j in permutations(v, 2):
        assert Counter(U[i, j, z] for z in v if z not in (i, j)) == {-1: 15, 1: 15}
    for i, j, z in permutations(v, 3):
        assert U[i, j, z] == U[j, z, i] == -U[j, i, z]
    failed = Counter()
    for q in combinations(v, 4):
        triples = list(combinations(q, 3))
        for sign in (-1, 1):
            old = sum((L + sign*alternating(*p))//2 for p in triples)
            assert old % 2 == sum(q) % 2
            failed[sign] += old % 2
            assert sum((L + sign*U[p])//2 for p in triples) % 2 == 0
    assert failed == {-1: 17920, 1: 17920}
    histogram = Counter()
    for i, j, k, l in combinations(v, 4):
        hits = sum(U[i, a, b] == U[i, a, c] for a, b, c in
                   ((j, k, l), (k, j, l), (l, j, k)))
        histogram[hits] += 1
    assert histogram == {2: 26040, 0: 9920}
    assert 2*histogram[2] == 52080 == comb(32, 2)*210//2
    assert 17920 == 2*16*comb(16, 3) == 16*1120
    # Both signs occur for each ordered pair. Check the two margins directly.
    for a, b in permutations(range(17), 2):
        for sign in (-1, 1):
            total = sum((M + sign*alternating(a, b, c))//2
                        for c in range(17) if c not in (a, b))
            assert 2*total == L + sign*alternating(a, b)
    assert 15*M == L
    print("Old sign failures per colour pair", failed[1], "repaired failures 0")
    return s, U


def certificate():
    u = [9, 27, 44, 60, 73, 84, 92, 97, 99, 97, 92, 84, 73, 60, 44, 27, 9]
    v = [-99, -95, -89, -79, -67, -52, -36, -18, 0, 18, 36, 52, 67, 79, 89, 95, 99]
    w = [-27, -73, -97, -92, -60, -9, 44, 84, 99, 84, 44, -9, -60, -92, -97, -73, -27]
    z = [95, 67, 18, -36, -79, -99, -89, -52, 0, 52, 89, 99, 79, 36, -18, -67, -95]
    assert [sum(a*a for a in b) for b in (u, v, w, z)] == [83009, 83602]*2
    cap = isqrt(31*83009*83602)
    coeffs = [7*(u[i]*v[j]-u[j]*v[i]) + w[i]*z[j]-w[j]*z[i]
              for i, j in combinations(range(17), 2)]
    assert (cap, sum(coeffs), max(coeffs)) == (463822, 6585756, 59895)
    required = (sum(coeffs) - 8*cap - 1)//(2*max(coeffs)) + 1
    assert required == 25
    assert required * comb(32, 15) == 14143068000
    assert comb(32, 15) == 32*31*L and (required*L + 135)//136 == 104832
    print("24 errors exceed the bound by", sum(coeffs) - 48*max(coeffs) - 8*cap)


def examples(s, U):
    """Check signs against actual products over Q for sample bijections."""
    from math import prod
    for step in range(1, 32, 2):
        R = [(step*i + step//2) % 32 for i in range(17)]
        beta = [prod(s[x][y] for y in R if x != y) for x in R]
        odd = 0
        for i, j in combinations(range(17), 2):
            x, y = R[i], R[j]
            parity = prod(alternating(i, j)*U[x, y, a] for a in R if a not in (x, y))
            assert parity == -((-1)**(i+j))*beta[i]*beta[j]*s[x][y]
            odd += parity == -1
        assert odd >= 25


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    small(4)
    small(6)
    S, signs = check_signs()
    certificate()
    examples(S, signs)
