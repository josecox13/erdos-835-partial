"""Recount the transposition and signed sum laws of SUBMISSION_TERNARY.md."""

from itertools import combinations
from math import comb

from verify_trades import designs, faces


def relabellings(original, n):
    """Generate the labelled copies via a full cycle and an adjacent swap."""
    unit = tuple(range(n))
    generators = (unit[-1:] + unit[:-1], unit[:-2] + (n-1, n-2))
    orbit = {original}
    todo = [original]
    while todo:
        system = todo.pop()
        for g in generators:
            copy = frozenset(frozenset(g[x] for x in b) for b in system)
            if copy not in orbit:
                orbit.add(copy)
                todo.append(copy)
    return orbit


def audit(k):
    n = 2 * k
    N = comb(n, k)
    B = N // (k + 1)
    c, rem = divmod(B, n - 1)
    assert rem == 0 and (c - 2 * N) % 3 == 0
    blocks = list(combinations(range(n), k))
    rank = {sum(1 << x for x in b): j for j, b in enumerate(blocks)}
    original = frozenset(designs(k))
    assert len(original) == B
    assert len(faces(original)) == comb(n, k - 1) and set(faces(original).values()) == {1}
    orbit = relabellings(original, n)
    assert len(orbit) == {4: 30, 6: 5040}[k]

    def encode(system):
        return sum(1 << rank[sum(1 << x for x in b)] for b in system)

    # Keep D fixed and move its labels, evaluating intersections by bitsets.
    D = encode(original)
    switches = []
    for x, y in combinations(range(n), 2):
        p = list(range(n))
        p[x], p[y] = p[y], p[x]
        moved = encode([tuple(p[j] for j in b) for b in original])
        both = encode([b for b in original if x in b and y in b])
        switches.append((moved, both))

    def signed(system):
        return sum((-1) ** sum(j % 2 for j in b) for b in system
                   if len({j // 2 for j in b}) == k)

    s = signed(original)
    for system in orbit:
        A = encode(system)
        common = (A & D).bit_count()
        assert (signed(system) * s - (common - N)) % 3 == 0
        for moved, both in switches:
            local = (A & both).bit_count()
            lhs = common + (A & moved).bit_count()
            assert lhs == c + 6 * local
    print("k =", k, "direct transposition checks", len(orbit) * len(switches))


def arithmetic():
    # Generate the digit-restricted list directly, without evaluating binomials.
    primes = set(range(2, 1002))
    for d in range(2, 32):
        primes.difference_update(range(2*d, 1002, d))
    possible = {p - 1 for p in primes if p >= 17}
    sums = {0}
    for power in (1, 3, 9, 27, 81, 243, 729):
        sums |= {s + power for s in sums}
    excluded = sorted(sums & possible)
    assert len(possible) == 162 and len(excluded) == 25
    assert excluded == sorted(k for k in possible if comb(2*k, k) % 3)
    print("Digit test", excluded)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    arithmetic()
    audit(4)
    audit(6)
