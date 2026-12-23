"""Exact maximum number of square-free links for the cyclic star. Python 3.10+."""

from itertools import combinations


def starters(free=frozenset(range(1, 17)), gaps=frozenset(range(1, 9))):
    if not free:
        yield ()
        return
    a = min(free)
    for b in sorted(free-{a}):
        d = min(b-a, 17-b+a)
        if d in gaps:
            for tail in starters(free-{a, b}, gaps-{d}):
                yield ((a, b),) + tail


def square_free(row):
    # The extra vertex is 17. It pairs with the colour itself.
    mate = [0]*18
    mate[0] = 17
    for a, b in row:
        mate[a], mate[b] = b, a
    for d in range(1, 9):
        other = [0]*18
        other[d], other[17] = 17, d
        for a, b in row:
            x, y = (a+d) % 17, (b+d) % 17
            other[x], other[y] = y, x
        if any(other[mate[other[mate[x]]]] == x for x in range(18)):
            return False
    return True


def representative(row):
    return min(tuple(sorted(tuple(sorted((d*a % 17, d*b % 17))) for a, b in row))
               for d in range(1, 17))


EDGES = list(combinations(range(1, 17), 2))
BIT = {e: 1 << i for i, e in enumerate(EDGES)}
FULL = (1 << len(EDGES))-1
ROWS = list(starters())
MASK = [sum(BIT[e] for e in row) for row in ROWS]
GOOD = [i for i, row in enumerate(ROWS) if square_free(row)]
REPS = [i for i in GOOD if ROWS[i] == representative(ROWS[i])]
ADJ = [sum(1 << j for j, t in enumerate(GOOD) if not MASK[s] & MASK[t]) for s in GOOD]
BAD = ((1 << len(ROWS))-1) ^ sum(1 << i for i in GOOD)
OPTIONS = [sum(1 << i for i, row in enumerate(ROWS) if e in row) & BAD for e in EDGES]
CONFLICT = []
for row in ROWS:
    hits = 0
    for e in row:
        hits |= OPTIONS[EDGES.index(e)]
    CONFLICT.append(hits)


def complete(left, available):
    """Cover every remaining edge once, using only links with a square."""
    if not left:
        return True
    z = left
    best = len(ROWS)+1
    while z:
        bit = z & -z
        z ^= bit
        possible = available & OPTIONS[bit.bit_length()-1]
        if not possible:
            return False
        if possible.bit_count() < best:
            todo = possible
            best = possible.bit_count()
    while todo:
        bit = todo & -todo
        todo ^= bit
        i = bit.bit_length()-1
        if complete(left ^ MASK[i], available & ~CONFLICT[i]):
            return True
    return False


def extend(z, left, available, need):
    """Choose exactly need more square-free starters, then cover the rest."""
    if not need:
        return complete(left, available)
    if z.bit_count() < need:
        return False
    # Greedy independent sets in the compatibility graph. Any prefix
    # through the j-th set has clique number at most j.
    order = []
    rest = z
    j = 0
    while rest:
        j += 1
        pool = rest
        while pool:
            bit = pool & -pool
            i = bit.bit_length()-1
            rest ^= bit
            pool &= ~(ADJ[i] | bit)
            if j >= need:
                order.append(i)
    for i in reversed(order):
        s = GOOD[i]
        if extend(z & ADJ[i], left ^ MASK[s], available & ~CONFLICT[s], need-1):
            return True
        z ^= 1 << i
    return False


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    assert (len(ROWS), len(GOOD), len(REPS)) == (3857, 257, 17)
    witness = (20, 3856, 3436, 2163, 1681, 1310, 1006, 989, 279,
               1833, 2415, 2724, 2836, 594, 3250)
    assert sorted(e for i in witness for e in ROWS[i]) == EDGES
    assert sum(i in GOOD for i in witness) == 9
    for k in range(15, 9, -1):
        for i in REPS:
            assert not extend(ADJ[GOOD.index(i)], FULL ^ MASK[i], BAD & ~CONFLICT[i], k-1)
        print("Excluded exactly", k, "square-free links")
    print("Maximum 9 of 15, with a direct witness")
