"""Check the fixed blocks and the swaps in FIVE_CYCLES.md. Standard library only."""
from itertools import combinations, product
from math import comb


def main():
    for q in (5, 7, 11, 13, 17, 19, 23, 29, 31):
        assert comb(4*q+1, q)*pow(3*q+2, -1, q) % q == 2
        assert comb(6*q+2, 3*q+1)*pow(3*q+2, -1, q) % q == 20 % q
    for cycles in range(1, 6):
        fixed = 32 - 5*cycles
        a = 0 if cycles <= 3 else cycles-3
        t = 15-5*a
        assert t >= 1 and t+1 < fixed < 2*t+2
    assert comb(21, 16)//17 == 1197
    pairs = list(combinations(range(6), 2))
    universe = frozenset(range(6))
    triples = [frozenset(t) for t in combinations(universe, 3) if 0 in t]
    designs = []
    for bits in product(range(2), repeat=len(triples)):
        blocks = {universe-t if bit else t for bit, t in zip(bits, triples)}
        if all(sum(set(e) <= t for t in blocks) == 2 for e in pairs):
            designs.append(blocks)
    assert len(designs) == 12

    fixed = {30, 31}
    cycle = [frozenset(range(5*i, 5*i+5)) for i in range(6)]
    perm = [5*(j//5)+(j+1) % 5 for j in range(30)]+[30,31]
    swaps = set()
    for a,b in pairs:
        for d in range(5):
            p = list(range(32))
            for i in range(5):
                x,y = 5*a+i,5*b+(i+d) % 5
                p[x],p[y] = p[y],p[x]
            assert all(p[p[i]] == i and p[perm[i]] == perm[p[i]] for i in range(32))
            assert sum(i != j for i,j in enumerate(p)) == 10
            swaps.add(tuple(p))
    assert len(swaps) == 75

    v = frozenset(range(32))
    for blocks in designs:
        a = {frozenset({30}).union(*(cycle[i] for i in t)) for t in blocks}
        a |= {v-x for x in a}
        b = {frozenset((x-fixed) | (fixed-x)) for x in a}
        assert len(a) == len(b) == 20 and not a & b
        assert all(len(x & y) < 15 for x,y in combinations(a,2))
        for p in swaps:
            moved = {frozenset(p[i] for i in x) for x in a}
            assert len(a & moved) == 12 and len(b & moved) == 8
    print(len(designs), "fixed-block patterns and", len(swaps), "swaps per pattern")
    print("Fixed intersections 12 and 8, residues 12 and 18 modulo 30")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    main()
