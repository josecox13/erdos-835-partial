"""Verify the generators in SWITCHES20.md. Standard library only."""
from collections import Counter
from itertools import combinations, product
from math import comb

QUADS = """
0123 0145 0167 0189 0246 0258 0279 0349 0478 0357
0368 0569 1247 1268 1259 1348 1356 1379 1469 1578
2345 2489 2378 2369 2567 3467 3589 4568 4579 6789
""".split()


def faces(design, n, k):
    seen = Counter(tuple(sorted(b-{x})) for b in design for x in b)
    assert seen == Counter(combinations(range(n), k-1))


def lifts(q, parity):
    for bits in product(range(2), repeat=len(q)):
        if sum(bits) % 2 == parity:
            yield frozenset(2*i+v for i, v in zip(sorted(q), bits))


def doubled(changes):
    blocks = {frozenset((2*i, 2*i+1, 2*j, 2*j+1)) for i, j in combinations(range(10), 2)}
    for q in QUADS:
        blocks.update(lifts(list(map(int, q)), int(q in changes)))
    faces(blocks, 20, 4)
    assert len(blocks) == 285
    return blocks


def mixed_difference(first, second, d):
    states = {(i, j): doubled(({first} if i else set()) | ({second} if j else set()))
              for i, j in product(range(2), repeat=2)}
    u = set(map(int, first))
    v = set(map(int, second))
    assert len(u-v) == len(v-u) == d
    all_blocks = set.union(*states.values())
    for b in all_blocks:
        assert sum((-1)**(i+j) * (b in blocks) for (i, j), blocks in states.items()) == 0

    # Compare every changed pair with the claimed product of signs at distance d.
    actual = Counter()
    for (i, j), blocks in states.items():
        for a,b in combinations(sorted(blocks, key=sorted), 2):
            actual[frozenset((a,b))] += (-1)**(i+j)
    actual = {k:c for k,c in actual.items() if c}
    assert len(actual) == 16*16
    assert min(len(a-b) for a,b in actual) == d
    leading = {k:c for k,c in actual.items() if len(frozenset.intersection(*k)) == 4-d}
    want = {}
    for common in product(range(2), repeat=4-d):
        core = frozenset(2*i+x for i,x in zip(sorted(u & v), common))
        for i,j in product(range(2), repeat=2):
            for a,b in product(lifts(u-v, i), lifts(v-u, j)):
                want[frozenset((a|core,b|core))] = (-1)**(i+j)
    assert leading == want
    print("Distance", d, "leading entries", len(leading), "all changed entries", len(actual))


def isolate():
    # r=1. The sum of two pair indicators minus the third gives twice a singleton.
    a,b,c = (Counter({i:1}) for i in range(3))
    unit = (a+b)+(a+c)
    unit.subtract(b+c)
    assert unit == Counter({0:2})
    # r=2. Three complete bipartite graphs on four points isolate one matching.
    def effect(e, f):
        return Counter(tuple(sorted((x,y))) for x in e for y in f)
    def matching(e, f):
        i,j = e
        k,l = f
        s = effect((i,k),(j,l)) + effect((i,l),(j,k))
        s.subtract(effect(e,f))
        assert s == Counter({e:2,f:2})
        return s
    p,q,r = (0,1),(2,3),(4,5)
    ans = matching(p,q)+matching(p,r)
    ans.subtract(matching(q,r))
    assert ans == Counter({p:4})


def test_leading_terms():
    # Test the stack-count identity for greedy pairing on short words.
    seen = 0
    for a,b in ((1,1),(2,2),(3,3)):
        n=2*(a+b)
        universe=range(n)
        for A in combinations(universe,a):
            for B in combinations([x for x in universe if x not in A],b):
                C=set(universe)-set(A)-set(B)
                stack=[]
                assigned={}
                for j in universe:
                    if j in C:
                        stack.append(j)
                    if j in A:
                        if not stack:
                            break
                        assigned[j]=stack.pop()
                else:
                    for j in B:
                        count=sum(x<j for x in stack)+sum(x<j for x in A)
                        through=min(sum(x<=u for x in C)-sum(j<x<=u for x in A)
                                    for u in range(j,n))
                        assert count==through
                    seen+=1
    return seen


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    faces([frozenset(map(int,q)) for q in QUADS],10,4)
    for d, q in ((2, "0145"), (3, "0478"), (4, "4568")):
        mixed_difference("0123", q, d)
    isolate()
    print("Balanced test words with a valid first pairing", test_leading_terms())
    print("12-point cores on 32 points", comb(32,12))
