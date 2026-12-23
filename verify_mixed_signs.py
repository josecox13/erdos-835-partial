"""Numerical lifts and simultaneous tests for SIGN_CUTS.md. Standard Python 3.10+."""

from collections import Counter
from itertools import combinations, permutations
from math import comb

from verify_four_points import alternating, conference, L, M
from verify_sign_cuts import EXCEPTIONS


V = range(32)
COLOURS = range(17)
TRIPLES = list(combinations(V, 3))
BASE = conference()


def triangle(p, i, j, k):
    a, b, c = p[i], p[j], p[k]
    return BASE[a][b]*BASE[a][c]*BASE[b][c]


def edge(edges, a, b, r):
    assert a != b and (a, b) not in edges
    edges[a, b], edges[b, a] = r, -r


def mixed():
    # Each bit switches four pairs within its own eight points.
    labels = [tuple(x ^ ((r >> (x//8)) & 1) for x in V) for r in range(16)]
    edges = {}
    edge(edges, 0, 1, 1)
    for r in range(1, 16):
        j = (-1)**r.bit_count() * (1+r)
        edge(edges, 0, r+1, j)
        edge(edges, 1, r+1, -j)

    seed = 835
    for a, b, c in combinations(range(1, 16), 3):
        if a ^ b != c:
            continue
        p = list(V)
        for i in range(31, 0, -1):
            seed = 48271*seed % 2147483647
            j = seed % (i+1)
            p[i], p[j] = p[j], p[i]
        labels.append(tuple(p))
        for x, y in ((a, b), (b, c), (c, a)):
            edge(edges, x+1, y+1, len(labels))
    assert len(labels) == 51 and len(edges) == 272
    return labels, edges


def four(t):
    # Realize the chosen four cuts at x=0, y=1 by relabelling the free points.
    codes = [i for i, count in enumerate(t) for _ in range(count)]
    labels = []
    for j in range(4):
        pools = {v: [z for z in range(2, 32) if triangle(V, 0, 1, z) == v]
                 for v in (-1, 1)}
        labels.append((0, 1) + tuple(pools[1 if code & (1 << j) else -1].pop()
                                    for code in codes))
    edges = {}
    for d in range(1, 9):
        for a in COLOURS:
            edge(edges, a, (a+d) % 17, (d+1)//2)
    return labels, edges


def validate_lift(labels, edges):
    # One row per point triple, one column per signed conference pattern.
    for p in labels:
        assert sorted(p) == list(V)
        assert all(sum(triangle(p, i, j, k) for k in V if k != i and k != j) == 0
                   for i, j in combinations(V, 2))
    arrays = [tuple(triangle(p, *t) for t in TRIPLES) for p in labels]
    assert len({tuple(a[0]*x for x in a) for a in arrays}) == len(labels)
    assert set(map(abs, edges.values())) == set(range(1, len(labels)+1))
    assert all(edges[a, b] == -edges[b, a] for a, b in permutations(COLOURS, 2))
    # Expand the signed sum over the third colour as coefficients of the
    # patterns. Check all ordered colour pairs before evaluating the rows.
    def third(a, b, c):
        if c == 16:
            return edges[a, b]
        if b == 16:
            return edges[c, a]
        if a == 16:
            return edges[b, c]
        return alternating(a, b, c)  # signed index of the first pattern

    for a, b, c in permutations(COLOURS, 3):
        assert third(a, b, c) == third(b, c, a) == -third(b, a, c)
    equations = set()
    for a in COLOURS:
        equations.add(tuple(edges[a, b] for b in COLOURS if b != a))
        for b in COLOURS:
            if a != b:
                equations.add(tuple(third(a, b, c) for c in COLOURS if c not in (a, b))
                              + (-edges[a, b],))
    for equation in equations:
        counts = Counter(equation)
        weights = [(i-1, counts[i]-counts[-i]) for i in range(1, len(labels)+1)
                   if counts[i] != counts[-i]]
        if weights:
            assert all(sum(w*arrays[i][t] for i, w in weights) == 0
                       for t in range(len(TRIPLES)))
    assert (M-1)//2 == 19009 and 15*M == L and 17*16*15*M//2 == comb(29, 15)
    print("Validated the lift with", len(labels), "distinct patterns up to sign")


def face_tables(labels, edges, points, parity=True):
    """Allowed images at a single face, indexed by ordered colour pairs."""
    masks = {}
    for a, b in permutations(COLOURS, 2):
        r = edges[a, b]
        p = labels[abs(r)-1]
        rows = []
        for i, x in enumerate(points):
            allowed = 0
            for j, y in enumerate(points):
                if i == j:
                    continue
                m = sum(triangle(p, x, y, z)*r < 0 for z in points if z not in (x, y))
                if (m % 2 == 0 if parity else m in (6, 8)):
                    allowed |= 1 << j
            rows.append(allowed)
        masks[a, b] = rows
    return masks


def injections(masks, colours):
    """Count all compatible injections of the ordered colour prefixes."""
    nodes = [0]*(len(colours)+1)

    def rec(t, free, used):
        nodes[t] += 1
        if t == len(colours):
            return
        b = colours[t]
        allowed = free
        for i, j in enumerate(used):
            allowed &= masks[colours[i], b][j]
        while allowed:
            bit = allowed & -allowed
            allowed ^= bit
            rec(t+1, free ^ bit, used + (bit.bit_length()-1,))
    rec(0, (1 << 17)-1, ())
    return nodes


SUBSETS = [[sum(1 << i for i in c) for c in combinations(range(15), e)]
           for e in range(6)]


def cover_pair(cuts):
    """Return a missed 15-set, or None if the cuts cover the whole layer."""
    first = cuts[0]
    top = sorted(first)
    bottom = sorted(set(range(30))-first)
    parts = [(sum(1 << i for i in range(15) if top[i] in cut),
              sum(1 << i for i in range(15) if bottom[i] in cut))
             for cut in cuts[1:]]
    for e, subsets in enumerate(SUBSETS):
        # Misses of the first cut, up to complementation, replace e <= 5 points.
        # For each possible deletion mask store all possible additions at once.
        all_add = (1 << len(subsets)) - 1
        states = [(u, all_add) for u in subsets]
        for high, low in parts:
            if not states:
                break
            buckets = [0]*(e+1)
            for idx, add in enumerate(subsets):
                buckets[(add & low).bit_count()] |= 1 << idx
            retain = [sum(bits for j, bits in enumerate(buckets) if not 6 <= i+j <= 9)
                      for i in range(16-e)]
            states = [(u, keep) for u, bits in states
                      if (keep := bits & retain[(high & ~u).bit_count()])]
        if states:
            u, bits = states[0]
            v = subsets[(bits & -bits).bit_length()-1]
            q = ({top[i] for i in range(15) if not u & (1 << i)}
                 | {bottom[i] for i in range(15) if v & (1 << i)})
            assert len(q) == 15 and all(not 6 <= len(q & c) <= 9 for c in cuts)
            return q
    return None


def cuts_at(labels, x, y):
    free = [z for z in V if z not in (x, y)]
    return [{i for i, z in enumerate(free) if triangle(p, x, y, z) > 0} for p in labels]


def largest_compatible(masks):
    """Maximum clique on the 289 (colour, image) vertices."""
    adj = [sum(masks[a, b][i] << (17*b) for b in COLOURS if b != a)
           for a in COLOURS for i in COLOURS]
    assert all(not masks[a, b][i] & (1 << i) for a, b in masks for i in COLOURS)
    assert all((masks[a, b][i] >> j) & 1 == (masks[b, a][j] >> i) & 1
               for a, b in masks for i in COLOURS for j in COLOURS)
    best = ()

    def search(chosen, available):
        nonlocal best
        if not available:
            if len(chosen) > len(best):
                best = chosen
            return
        # Greedily partition the candidates into independent sets. Every
        # prefix through set k has clique number at most k.
        todo = available
        order = []
        k = 0
        while todo:
            k += 1
            pool = todo
            while pool:
                bit = pool & -pool
                v = bit.bit_length()-1
                todo ^= bit
                pool &= ~(adj[v] | bit)
                order.append((v, k))
        for v, bound in reversed(order):
            if len(chosen) + bound <= len(best):
                return
            search(chosen + (v,), available & adj[v])
            available ^= 1 << v

    search((), (1 << len(adj))-1)
    return sorted(divmod(v, 17) for v in best)


def check_face(labels, edges, prefixes, maxima):
    points = range(17)
    for parity, optimum in zip((True, False), maxima):
        masks = face_tables(labels, edges, points, parity)
        if parity:
            counts = injections(masks, range(9))
            assert counts == prefixes
            print("Even injections, prefix sizes 0 to 9", counts)
        witness = largest_compatible(masks)
        assert len(witness) == optimum
        for (a, x), (b, y) in combinations(witness, 2):
            assert a != b and x != y
            r = edges[a, b]
            p = labels[abs(r)-1]
            m = sum(r*triangle(p, x, y, z) < 0 for z in points if z not in (x, y))
            assert m % 2 == 0 if parity else m in (6, 8)
        print("Even" if parity else "6 or 8", "maximum", optimum, "witness", witness)


def check_all_pairs(labels):
    counts = Counter()
    for x, y in combinations(V, 2):
        cuts = cuts_at(labels, x, y)
        assert all(len(c) == 15 for c in cuts)
        # The 35 patterns from the triangles already suffice.
        assert cover_pair(cuts[16:]) is None
        distinct = {frozenset(c if 0 in c else set(range(30))-c) for c in cuts}
        counts[len(distinct)] += 1
    assert counts == {51: 294, 49: 136, 47: 52, 43: 6, 45: 4, 48: 4}
    print("All 496 pairs covered. Distinct cuts per pair", sorted(counts.items()))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    labels, edges = mixed()
    validate_lift(labels, edges)
    check_face(labels, edges, [1, 17, 136, 514, 1069, 984, 370, 56, 1, 0], (11, 9))
    check_all_pairs(labels)
    for t, prefixes in zip(EXCEPTIONS, ([1, 17, 136, 508, 882, 669, 182, 25, 3, 0],
                                        [1, 17, 136, 508, 866, 688, 249, 39, 3, 0])):
        labels, edges = four(t)
        validate_lift(labels, edges)
        cuts = cuts_at(labels, 0, 1)
        assert cover_pair(cuts[:3]) is not None
        assert cover_pair(cuts) is None
        check_face(labels, edges, prefixes, (10, 8))
