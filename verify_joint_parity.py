"""Arithmetic and direct checks for JOINT_PARITY.md. Python 3.10+."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import comb, prod
from random import Random

from verify_four_points import conference
from verify_transposition import relabellings
from verify_trades import designs


N = comb(32, 15)
B = comb(32, 16)//17


def moment_bounds():
    # Compute the design sums by expanding the sign product, independently
    # of the Krawtchouk polynomial evaluation in verify_odd_faces.py.
    low = [sum((-2)**i*comb(h, i)*comb(32-i, 16-i)//17
               for i in range(min(h+1, 16))) for h in range(17)]
    high = low[:]
    high[16] += 2**16
    assert min(low) == low[2] == -1140570 and min(low[3:]) == -21850
    assert high[4] == 117990 and max(high[1:4]+high[5:]) == 62438
    assert [r for r in range(32) if comb(r, 2) <= r][-1] == 3
    assert [r for r in range(33) if comb(r, 2) <= 4*r][-1] == 9
    assert [r for r in range(33) if comb(r, 2) <= 3*r][-1] == 7
    closed = 32*max(30//2, 1+3*(3-1))//4
    near = comb(32, 3)*(9+7)//4
    rest = comb(32, 4)-closed-near
    assert (closed, near, rest) == (120, 19840, 16000)
    total = closed*B + near*high[4] + rest*high[16]
    m2 = 32*(B+6*low[2]+25*min(low[3:]))
    constant = (3*32**2-2*32-184*32)*B + 24*total
    assert (m2, constant) == (894976000, 80158310400)
    for x in range(33):
        score = F(768*x*x-x**4, 16384)
        assert score <= min(F(x, 2), 9)
    bound = F((768-184)*m2-constant, 16384)
    assert bound == 27008525
    assert 136*bound > 6*N
    print("Second moment lower bound / fourth moment constant", m2, constant)
    print("Lower bound per pair, for each parity", bound)
    return bound


def local_checks():
    # Opposite majorities on a clean complementary pair cannot occur.
    for l in range(17):
        for m in range(17):
            if l*(16-m) > 2*(l+16-m) or m*(16-l) > 2*(m+16-l):
                continue
            assert max(l, m) <= 2 or min(l, m) >= 14
            if max(l, m) <= 2:
                assert 14*l*m <= l*(16-m)+m*(16-l)
    # Exceptional faces and the load in a group of comparisons.
    for a in range(18):
        for m in range(3, 18-a):
            h = 17-a-m
            if a*m > 2*(a+m):
                continue
            incoming = max(0, 7*m-2)
            assert a <= 2*F(incoming, 103) + 3*F(h, 4)
    for d in range(17):
        for h in range(35):
            if d >= 12-h:
                assert 3*max(0, d-4) >= 2*d-h
    # The complement-even subspace has gap 62.
    spectrum = [(16-j)**2-j for j in range(0, 17, 2)]
    assert spectrum[0]-max(spectrum[1:]) == 62


def contradiction(bound):
    q = F(1, 50000)
    b = 32*q
    e = 2+66*q
    h = 17*b
    loss = 2*e/103 + 3*h/4
    z = (12*272*b + 240*loss + F(255, 2)*h)/9
    assert z == (480*e/103 + F(16983, 2)*b)/9
    alpha = F(26, 1000)
    assert z < F(33, 20) < 62*F(17, 16)*alpha*(1-alpha)
    upper = 2*e*F(15, 14)/136 + F(9, 16)*(alpha+b)
    assert upper < F(47, 1000) < bound/N
    assert N*q > 11314 and N*q < 11315
    print("Boundary upper bound", z, "score upper bound", upper)
    print("Required mixed faces at least", int(N*q)+1)


def check_matrix(s):
    # Directly enumerate all four-row products by symmetric difference.
    n = len(s)
    masks = [sum(1 << j for j, v in enumerate(row) if v > 0) for row in s]
    counts = Counter()
    closed = []
    for group in combinations(range(n), 4):
        i, j, u, v = group
        h = (masks[i] ^ masks[j] ^ masks[u] ^ masks[v]).bit_count()
        counts[min(h, n-h)] += 1
        if h in (0, n):
            closed.append(set(group))
    assert all(len(a & b) % 2 == 0 for a, b in combinations(closed, 2))
    assert counts[0] <= 120 and counts[4] <= 19840
    return counts[0], counts[4]


def audit_pair(k, rng):
    n = 2*k
    v = frozenset(range(n))
    a = frozenset(designs(k))
    b = next(d for d in relabellings(a, n) if not d & a)
    systems = (a, b)
    completion = [{x-{i}: i for x in d for i in x} for d in systems]
    for trial in range(6):
        s = [[0]*n for _ in v]
        for x, y in combinations(sorted(v), 2):
            s[x][y] = 1 if not trial else rng.choice((-1, 1))
            s[y][x] = -s[x][y]
        # Make the off-diagonal row products equal. There are an even
        # number of negative products as k is even. Each flip fixes two.
        bad = [i for i in v if prod(s[i][j] for j in v-{i}) < 0]
        assert len(bad) % 2 == 0
        for i, j in zip(bad[::2], bad[1::2]):
            s[i][j] *= -1
            s[j][i] *= -1
        assert all(prod(s[i][j] for j in v-{i}) == 1 for i in v)
        h = [[int(i == j)-x for j, x in enumerate(row)] for i, row in enumerate(s)]
        parity = {}
        for face, x in completion[0].items():
            y = completion[1][face]
            q = v-face-{x, y}
            assert completion[0][q] == y and completion[1][q] == x
            parity[face] = prod(s[x][y]*s[x][z]*s[y][z] for z in q)
        assert all(parity[p] == parity[v-p-{completion[0][p], completion[1][p]}]
                   for p in parity)
        m2 = m4 = four = 0
        for block in a:
            w = [prod(row[z] for z in v-block) for row in h]
            d = sum(w)
            assert abs(d) <= 2*sum(parity[block-{i}] < 0 for i in block)
            m2 += d*d
            m4 += d**4
            four += sum(prod(t) for t in combinations(w, 4))
        assert m4 == ((3*n*n-2*n)*len(a)+(6*n-8)*(m2-n*len(a))+24*four)
    print("Direct complementary faces and fourth moments, k =", k)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    local_checks()
    contradiction(moment_bounds())
    s = conference()
    t = [[(j > i)-(j < i) for j in range(32)] for i in range(32)]
    print("Closed / near four-sets, Paley and ordered matrices", check_matrix(s),
          check_matrix(t))
    rng = Random(835)
    audit_pair(4, rng)
    audit_pair(6, rng)
