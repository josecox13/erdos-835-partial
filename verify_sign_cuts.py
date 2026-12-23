"""Exhaustive balanced cut checks for SIGN_CUTS.md. Standard Python 3.10+."""

from collections import Counter
from itertools import combinations, permutations
from math import comb, prod


EXCEPTIONS = (
    (0, 0, 0, 3, 4, 0, 4, 4, 4, 4, 0, 4, 3, 0, 0, 0),
    (0, 0, 0, 4, 3, 1, 4, 3, 4, 3, 0, 4, 4, 0, 0, 0),
)


def actions(r):
    """Relabel the cuts and independently exchange the sides of each."""
    for order in permutations(range(r)):
        for flips in range(1 << r):
            yield tuple(sum((((x ^ flips) >> j) & 1) << i for i, j in enumerate(order))
                        for x in range(1 << r))


def canonical(t, group):
    return min(tuple(t[i] for i in perm) for perm in group)


def halves(t):
    """Occupancies of a labelled 15-set, once per possible vector."""
    suffix = [sum(t[i:]) for i in range(len(t) + 1)]

    def rec(k, need, chosen):
        if k == len(t) - 1:
            assert 0 <= need <= t[k]
            yield chosen + (need,)
            return
        for c in range(max(0, need - suffix[k+1]), min(t[k], need) + 1):
            yield from rec(k+1, need-c, chosen + (c,))
    yield from rec(0, 15, ())


def split(t, v):
    return tuple(n-x for n, x in zip(t, v)) + v


def types(r, previous):
    group = list(actions(r))
    return {canonical(split(t, v), group) for t in previous for v in halves(t)}


def misses_three(u):
    a, b, c, d, e, f, g, h = u
    return not (5 < b+d+f+h < 10 or 5 < c+d+g+h < 10 or 5 < e+f+g+h < 10)


def weight(t, u):
    return prod(comb(n, x) for n, x in zip(t, u))


def near(u, v):
    # Twice the minimum number of exchanges between the two occupancies.
    a, b, c, d, e, f, g, h = u
    i, j, k, l, m, n, o, p = v
    return (abs(a-i) + abs(b-j) + abs(c-k) + abs(d-l) +
            abs(e-m) + abs(f-n) + abs(g-o) + abs(h-p)) <= 10


def fourth(vectors, missed):
    """Try previous witnesses first, then all possible witnesses."""
    recent = []
    for v in vectors:
        if any(near(u, v) for u in recent):
            continue
        witness = next((u for u in missed if near(u, v)), None)
        if witness is None:
            yield v
        else:
            recent.append(witness)


def exhaust():
    pairs = types(2, [(15, 15)])
    triples = types(3, pairs)
    assert (len(pairs), len(triples)) == (8, 159)
    # One or two cuts. Repeat the last one to reuse the three-cut predicate.
    two = []
    for p in sorted(pairs):
        t = p[:2] + (0,)*4 + p[2:]
        two.append(sum(weight(t, u) for u in halves(t) if misses_three(u)))
    assert two[0] == 2*sum(comb(15, j)**2 for j in range(6)) == 22199020
    assert min(two) == 2753016
    scores = []
    calls = 0
    covers = Counter()
    group = list(actions(4))
    for t in sorted(triples):
        vectors = list(halves(t))
        missed = list(filter(misses_three, vectors))
        scores.append((sum(weight(t, u) for u in missed), t))
        calls += len(vectors)
        for v in fourth(vectors, missed):
            covers[canonical(split(t, v), group)] += 1
    assert calls == 993328
    assert min(scores) == (254270, (0, 5, 5, 5, 5, 5, 5, 0))
    assert sum(n == 254270 for n, t in scores) == 1
    assert covers == dict(zip(EXCEPTIONS, (6, 12)))
    print("Minimum missed with 1, 2, 3 cuts", two[0], min(two), min(scores)[0])
    print("Triple types / fourth refinements / survivors / orbits",
          len(triples), calls, sum(covers.values()), len(covers))


def determinant(m):
    if not m:
        return 1
    return sum((-1)**i * x * determinant([r[:i] + r[i+1:] for r in m[1:]])
               for i, x in enumerate(m[0]))


def check_cover(t, expected_det):
    # Independent positive check. Enumerate labelled counts in the nonempty
    # atoms of all four cuts together, without the near() reduction.
    support = [i for i, n in enumerate(t) if n]
    sizes = [t[i] for i in support]
    total = 0
    for v in halves(sizes):
        assert any(6 <= sum(x for i, x in zip(support, v) if i & (1 << j)) <= 9
                   for j in range(4))
        total += weight(sizes, v)
    assert total == comb(30, 15)

    labels = [i for i, n in enumerate(t) for _ in range(n)]
    cuts = [{a for a, code in enumerate(labels) if code & (1 << j)} for j in range(4)]
    assert all(len(q) == 15 for q in cuts)
    gram = [[30-2*len(q ^ r) for q in cuts] for r in cuts]
    assert determinant(gram) == expected_det
    for i, cut in enumerate(cuts):
        j, = [l for l in range(4) if abs(gram[i][l]) == 2]
        center = cuts[j]
        x, y = next((x, y) for x in center for y in range(30)
                    if labels[x] ^ labels[y] == 1 << j)
        for q in (center, (center - {x}) | {y}):
            for a, b in combinations(range(30), 2):
                r = q ^ {a, b} if (a in q) != (b in q) else q
                assert [l for l in range(4) if 6 <= len(r & cuts[l]) <= 9] == [i]
    print("Direct cover and forced neighbourhoods, Gram determinant", expected_det)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    exhaust()
    for example, det in zip(EXCEPTIONS, (196608, 250880)):
        check_cover(example, det)
