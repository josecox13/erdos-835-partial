"""Exact arithmetic and direct incidence checks for ODD_FACES.md. Python 3.10+."""

from fractions import Fraction
from itertools import combinations
from math import comb, prod
from random import Random

from verify_four_points import conference
from verify_transposition import relabellings
from verify_trades import designs


def coefficient(k, h):
    """Unrestricted signed sum, then the lower bound on a system."""
    total = sum((-1)**i * comb(h, i) * comb(2*k-h, k-i) for i in range(min(h, k)+1))
    expected = 0 if h % 2 else Fraction((-1)**(h//2) * comb(k, h//2)
                                       * comb(2*k, k), comb(2*k, h))
    assert total == expected
    return Fraction(total - (1 << k)*(h == k), k+1)


def arithmetic():
    for k in range(8, 102, 2):
        n = 2*k
        b = comb(n, k)//(k+1)
        c = [coefficient(k, h) for h in range(k+1)]
        rho = max(Fraction(15, (n-1)*(n-3)*(n-5)), -c[k]/b)
        assert c[2] == -Fraction(b, n-1)
        assert all(x >= -rho*b for h, x in enumerate(c) if h != 2)
        assert rho <= Fraction(3, (n-1)*(n-3))
        assert 1 - Fraction(6, n-1) - (n-7)*rho > 0
        if k >= 16:
            assert 2**(k+1)*(n-1)*(n-3)*(n-5) <= 15*comb(n, k)
    k = 16
    c = [coefficient(k, h) for h in range(k+1)]
    assert c[::2] == [35357670, -1140570, 117990, -21850, 6118, -2394,
                     1254, -858, -3098]
    bound = (c[0]+6*c[2]+25*min(c[3:]))/2
    balanced = (c[0]+31*c[16])/2
    assert bound == 13984000 and balanced == 17630816
    assert 136*bound > 3*comb(32, 15) and 136*balanced > 4*comb(32, 15)
    s = conference()
    h = [[int(i == j)-x for j, x in enumerate(row)] for i, row in enumerate(s)]
    assert all(sum(x != y for x, y in zip(a, b)) == 16 for a, b in combinations(h, 2))
    print("k = 16, lower bounds for each parity", bound, balanced)


def audit(k):
    v = frozenset(range(2*k))
    a = frozenset(designs(k))
    d = next(system for system in relabellings(a, 2*k) if not a & system)
    complete = {block-{y}: y for block in d for y in block}
    assert len(complete) == comb(2*k, k-1)
    rng = Random(835+k)
    for trial in range(24):
        s = [[0]*(2*k) for _ in v]
        for i, j in combinations(sorted(v), 2):
            s[i][j] = 1 if trial == 0 else rng.choice((-1, 1))
            s[j][i] = -s[i][j]
        h = [[int(i == j)-x for j, x in enumerate(row)] for i, row in enumerate(s)]
        moment = 0
        totals = [0, 0]
        for block in a:
            n = v-block
            assert n in a
            w = [prod(s[i][z] for z in n if z != i) for i in v]
            diff = sum(w[i] for i in block) - sum(w[j] for j in n)
            assert diff == sum(prod(row[z] for z in n) for row in h)
            moment += diff**2
            local = [0, 0]
            assert {complete[block-{x}] for x in block} == n
            for x in block:
                y = complete[block-{x}]
                m = sum(s[x][y]*s[x][z]*s[y][z] < 0 for z in n-{y})
                assert (-1)**m == w[x]*w[y]
                local[m % 2] += 1
            assert 2*local[1] >= abs(diff)
            assert 4*k*local[1] >= diff**2
            totals = [x+y for x, y in zip(totals, local)]
        assert sum(totals) == comb(2*k, k-1)
        predicted = 2*k*len(a)
        degree = [0]*(2*k)
        for i, j in combinations(sorted(v), 2):
            cut = frozenset(z for z in v if h[i][z] != h[j][z])
            if len(cut) in (2, 2*k-2):
                degree[i] += 1
                degree[j] += 1
            signed = sum((-1)**len(block & cut) for block in a)
            assert signed == coefficient(k, len(cut)) + (1 << k)*(cut in a)
            predicted += 2*signed
        assert max(degree) <= 6 and predicted == moment <= 4*k*totals[1]
    print("Direct matching and moment checks, k =", k, "matrices", trial+1)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    arithmetic()
    audit(4)
    audit(6)
