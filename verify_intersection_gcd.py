"""Exact checks for INTERSECTION_GCD.md and THREE_GROUPS.md. Standard library only."""
from collections import Counter
from itertools import combinations, product
from math import comb, gcd, isqrt

from verify_trades import designs, faces, matchings
from verify_transposition import relabellings


def arithmetic():
    count = Counter()
    passing = []
    for k in range(16, 1001, 2):
        p = k+1
        if any(p % i == 0 for i in range(2, isqrt(p)+1)):
            continue
        b = comb(2*k, k)//p
        if b % 3:
            count["ternary excluded"] += 1
        elif b % 9:
            count["one factor of 3"] += 1
            passing.append(k)
        elif any(comb(2*k-i, k)//p % 3 for i in range(8)):
            count["extra via links"] += 1
            passing.append(k)
        else:
            count["undecided by both"] += 1
    assert count == {"ternary excluded": 25, "one factor of 3": 37,
                     "extra via links": 7, "undecided by both": 93}
    print(count, "Parameters meeting a sufficient condition", passing)
    b = comb(32, 16)//17
    assert b == 2*3**2*5*19*23*29*31 == 35357670
    assert comb(26, 16)//17 == 312455 and 312455 % 3 == 2
    for q in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31):
        for d in range(1, 80):
            zero = all(comb(d+r, r) % q == 0 for r in range(1, d+1))
            x = d+1
            while x % q == 0:
                x //= q
            assert zero == (x == 1)
    # The four-point output has three complementary pairs with sum zero.
    residues = [(a, b, -a-b) for a in range(9) for b in range(9) if (a-b) % 3 == 0]
    for v, w in product(residues, repeat=2):
        assert (2*sum(x*y for x, y in zip(v, w))+6*v[0]*w[0]) % 9 == 0


def small_null_example():
    # The exceptional factor 5 is possible on integer null designs.
    a = designs(4)
    assert len(a) == 14 and len(faces(a)) == 56 and set(faces(a).values()) == {1}
    h = {frozenset(x): 5*int(frozenset(x) in a)-1 for x in combinations(range(8), 4)}
    assert all(v % 5 == 4 for v in h.values())
    assert sum(v*v for v in h.values()) == 280
    assert (2**12*280) % 5 == 0 and (2**12*280) % 25 != 0
    for m in matchings(frozenset(range(8))):
        s = 0
        for bits in product(range(2), repeat=4):
            t = frozenset(sorted(e)[i] for e, i in zip(m, bits))
            s += (-1)**sum(bits)*h[t]
        assert s % 5 == 0


def three_partitions():
    # Six-point step. A linear function on triples is null mod 3 only
    # if the constant and the total of the labels vanish (use both sums).
    for c, s in product(range(3), repeat=2):
        if (4*c+s) % 3 == (20*c+10*s) % 3 == 0:
            assert c == s == 0
    for m in range(1, 6):
        for a, b in combinations(range(3), 2):
            assert ((m*a+(6-m)*b) % 3 == 0) == (m == 3)

    # Any further tuple has at most one new symbol per coordinate.
    initial = [(0, 0, 0), (1, 1, 0), (1, 0, 1)]
    further = [w for w in product(range(3), repeat=3)
               if all(sum(x != y for x, y in zip(v, w)) == 2 for v in initial)]
    assert further == [(0, 1, 1)]
    labels = initial+further
    # The rows consisting of 1 and the three signs form a Hadamard matrix.
    rows = [[1]*4]+[[(-1)**v[i] for v in labels] for i in range(3)]
    for a, b in product(rows, repeat=2):
        assert sum(x*y for x, y in zip(a, b)) == 4*(a == b)
    print("Six-point labels and three partitions checked")


def systems(k):
    n = 2*k
    v = frozenset(range(n))
    original = frozenset(designs(k))
    assert len(faces(original)) == comb(n, k-1) and set(faces(original).values()) == {1}
    ranks = {frozenset(x): i for i, x in enumerate(combinations(range(n), k))}

    def encode(a):
        return sum(1 << ranks[x] for x in a)

    a = encode(original)
    orbit = sorted(map(encode, relabellings(original, n)))
    assert len(orbit) == {4: 30, 6: 5040}[k]
    target = {4: 2, 6: 6}[k]
    partners = [z for z in orbit if not a & z]
    assert len(partners) == {4: 8, 6: 144}[k]
    print("k, copies, disjoint partners", k, len(orbit), len(partners))

    # Bounding the gcd from above needs only a subset of the involutions.
    # All relabellings of a are in the orbit, giving the lower bound.
    assert all((a & z).bit_count() % target == 0 for z in orbit)
    spectrum = Counter((a & z).bit_count() for z in orbit)
    print("Intersection distribution", spectrum, "gcd", gcd(*spectrum))
    assert gcd(*spectrum) == {4: 2, 6: 12}[k]
    target = gcd(*spectrum)
    upper = [(a & z).bit_count() for z in orbit]
    for i, j in combinations(range(n), 2):
        t = list(range(n))
        t[i], t[j] = j, i
        moved = encode([frozenset(t[y] for y in b) for b in original])
        upper = [gcd(g, (moved & z).bit_count()) for g, z in zip(upper, orbit)]
    print("GCD using identity and single swaps", Counter(upper))
    assert set(upper) == {target}
    if k != 6:
        return

    # Tests on all four-pair matchings for the fixed system on 12 points.
    # Include each disjoint partner until both projective signs have occurred.
    seen = {z: set() for z in partners}
    pending = set(partners)
    total = nonzero = 0
    for tail in combinations(range(n), 4):
        for edges in matchings(v-set(tail)):
            total += 1
            m = [tuple(sorted(e)) for e in edges]
            plus = [0]*6
            minus = [0]*6
            for bits in product(range(2), repeat=4):
                base = frozenset(e[i] for e, i in zip(m, bits))
                part = minus if sum(bits) % 2 else plus
                for j, pair in enumerate(combinations(tail, 2)):
                    part[j] |= 1 << ranks[base.union(pair)]

            def derivative(z):
                return [(z & u).bit_count()-(z & w).bit_count()
                        for u, w in zip(plus, minus)]

            h = derivative(a)
            assert len({x % 3 for x in h}) == 1
            if h[0] % 3 == 0:
                continue
            nonzero += 1
            if not pending:
                continue
            images = [a]
            for i, j in m:
                old = images.copy()
                t = list(range(n))
                t[i], t[j] = j, i
                mapping = [ranks[frozenset(t[y] for y in b)] for b in ranks]
                images += [sum(1 << mapping[r] for r in range(len(ranks)) if (z >> r) & 1)
                           for z in old]
            for z in pending.copy():
                l = derivative(z)
                assert len({x % 3 for x in l}) == 1
                alt = sum((-1)**i.bit_count()*(w & z).bit_count()
                          for i, w in enumerate(images))
                assert alt == sum(x*y for x, y in zip(h, l))
                assert (alt+6*h[0]*l[0]) % 18 == 0
                sign = (h[0]*l[0]) % 3
                if sign:
                    seen[z].add(sign)
                    if len(seen[z]) == 2:
                        pending.remove(z)
    assert not pending and total == 51975 and nonzero == 29700
    print("k=6 four-pair matchings, nonzero", total, nonzero)
    print("Both signs for all", len(seen), "disjoint partners")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    arithmetic()
    small_null_example()
    three_partitions()
    systems(4)
    systems(6)
