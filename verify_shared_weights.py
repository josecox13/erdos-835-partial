"""Verify the marginal counts for the shared-link construction in SHARED_LINKS.md."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, combinations_with_replacement
from math import comb

import numpy as np

from verify_residue_overlap import representatives, solve


@lru_cache(None)
def profiles(n):
    return [tuple(t.count(j) for j in range(8)) for t in
            combinations_with_replacement(range(8), n)]


def lookup(a,b):
    def pack(u,v):
        h = tuple(5*x+y for x,y in zip(u,v))
        return tuple(sorted((tuple(sorted(h[:4])),tuple(sorted(h[4:])))))
    return min(pack(a,b),pack(b,a))


def coeff(counts, choices):
    # Number of subsets of each requested cell profile.
    row = np.ones(len(choices), dtype=np.int32)
    for i, n in enumerate(counts):
        row *= BINOM[n,choices[:, i]]
    return row


BINOM = np.array([[comb(i,j) for j in range(5)] for i in range(5)], dtype=np.int32)


def symbolic():
    # Fix P and c. Label the 29 other points, with symbols indexed
    # by the distinguished partner x and the unordered four-set K.
    # No relation between different partitions of these points is used.
    pool = frozenset(range(29))
    X = frozenset(range(14))

    def local(J):
        return Counter((x, J-{x}) for x in J)

    def overlap(x, T):
        return Counter((x, T|{y}) for y in pool-T-{x})

    def add_rows(rows):
        total = Counter()
        for row in rows:
            total.update(row)
        return total

    K = frozenset(range(4))
    lhs = add_rows(local(K|{y}) for y in pool-K)
    lhs.subtract(add_rows(overlap(x,K-{x}) for x in K))
    assert lhs == Counter((x,K) for x in pool-K)
    assert len(pool-K) % 5 == 0

    # Equation (5) after replacing each W by its definition (4).
    all_K = [frozenset(k) for k in combinations(X,4)]
    lhs = Counter((x,k) for k in all_K for x in pool-X)
    lhs.update(add_rows(local(frozenset(j)) for j in combinations(X,5)))
    assert lhs == Counter((x,k) for k in all_K for x in pool-k)
    assert -comb(len(X),5) % 5 == 3

    # Converse. Each elementary coefficient depends only on how
    # many points of J a common 14-set contains.
    assert 3*comb(25,14) % 5 == 0 and 3*comb(24,14) % 5 == 3
    for m in range(6):
        via_exclusion = sum((-1)**i * comb(5-m,i) for i in range(6))
        assert via_exclusion == (m == 5)
    J = frozenset(range(5))
    lhs = Counter((x, J-{j}) for j in J for x in pool-J)
    lhs.update(local(J))
    assert lhs == Counter((x, J-{j}) for j in J for x in pool-(J-{j}))
    assert 2*3 % 5 == 1
    print("Row and converse identities checked without split symmetry", flush=True)


def verify():
    table = solve()
    four = profiles(4)
    indices = {u:i for i,u in enumerate(four)}
    choices = np.array(four, dtype=np.int32)
    z = np.zeros((len(four),len(four)), dtype=np.int32)
    for i,u in enumerate(four):
        for j,t in enumerate(four):
            if all(x+y <= 4 for x,y in zip(u,t)):
                z[i,j] = table[lookup(u,t)]
    assert np.array_equal(z,z.T)
    for i,u in enumerate(four):
        for r in range(5):
            # Sum W(X,U) directly over 14-sets X avoiding the specified T.
            # For K subset of X, ten more points are selected outside U,T,K.
            for t in profiles(r):
                rem = tuple(4-x-y for x,y in zip(u,t))
                if min(rem)<0:
                    continue
                actual = comb(24-r,10)*int(z[i] @ coeff(rem,choices))
                expected = z[i,indices[t]] if r==4 else 0
                assert actual%5 == expected
    print("All avoidance counts through four points verified", flush=True)

    def W(x,u):
        return int(z[indices[u]] @ coeff(x,choices)) % 5

    checked = 0
    for points, size in representatives(14):
        x = tuple(sum(p//4 == i for p in points) for i in range(8))
        rest = tuple(4-i for i in x)
        values = {}
        for u in four:
            y = tuple(i-j for i,j in zip(rest,u))
            if min(y)<0:
                continue
            values[u] = W(x,u)
            assert values[u] == W(y,u)
        for t in profiles(3):
            r = tuple(i-j for i,j in zip(rest,t))
            if min(r)<0:
                continue
            # A triple can enter the four-set in all its 15 possible ways.
            total = 0
            for i,n in enumerate(r):
                if n:
                    total += n*values[t[:i]+(t[i]+1,)+t[i+1:]]
            assert total%5 == 3
        checked += size
    assert checked == comb(32,14)
    print("Complement symmetry and triple sums at",checked,"cores up to symmetry")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    symbolic()
    verify()
