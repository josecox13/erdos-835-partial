"""Exact checks for BINARY_PAIRS.md and CUBE_BOUND.md. Python 3.10+."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import ceil, comb, factorial

from verify_trades import designs, faces


def subsets(points, size):
    return (frozenset(c) for c in combinations(points, size))


def arithmetic():
    total = comb(32, 4)*3
    assert total == 107880
    assert comb(32,14)*comb(9,2) == total*157320
    assert comb(28,14) == 255*157320
    pattern = [comb(29-i,14)//17 for i in range(6)]
    assert all(comb(29-i,14) == 17*pattern[i] for i in range(6))
    assert [a % 5 for a in pattern] == [0]*5 + [3]
    assert 17*16*43263 == 11767536 and comb(24,16) == 17*43263
    assert 11767536 % 5 == 1
    assert [comb(32,2)*30*d//4 for d in (25,5)] == [93000,18600]
    assert (comb(32,2)-16)*ceil(29/2)//2 == 3600
    print("Fixed-pattern counts", pattern)

    # Sum the ten equations indexed by pairs D with sign -1 if i in D.
    # A coefficient on a complementary pair of D's survives only for x=i.
    J = frozenset(range(5))
    for i in J:
        def sign(d):
            return 1-2*(i in d)
        assert sum(sign(d) for d in subsets(J,2)) == 2
        for x in J:
            for d in subsets(J-{x},2):
                assert sign(d)+sign(J-{x}-d) == 2*(x==i)

    # The symmetrised tests on four remaining points.
    for u,v in product(range(5), repeat=2):
        w = (-u-v)%5
        assert (2*(u-v)+2*(u-w)-6*u)%5 == 0
    # Alternating over permutations of three membership bits always kills them.
    for word in product(range(2),repeat=3):
        val = Counter()
        for p in permutations(range(3)):
            inv = sum(p[i]>p[j] for i,j in combinations(range(3),2))
            val[tuple(word[i] for i in p)] += (-1)**inv
        assert not any(val.values())
    print("Pair counts and the five- and three-point identities checked")


def kernel_identity(f, S, k, expected):
    # Sparse input on k-sets of a 2k-set. For each B, calculate the row
    # pairing directly and compare with the squared norm through S.
    r = len(S)//2
    H = Counter()
    for block, value in f.items():
        if len(block & S) == r:
            H[block-S] += value
    norm = sum(v*v for block,v in f.items() if S <= block)
    assert norm == expected
    check = Counter()
    for block, value in f.items():
        B = block & S
        if len(B)==r:
            check[B] += value * H[block-S]
    assert check == Counter({b:norm for b in subsets(S,r)})
    outside = frozenset(range(2*k))-S
    assert all(H[outside-y]==H[y] for y in H)
    return len(H)


def kernel():
    # A genuine 12-point design and a signed test vector on 32 points.
    V = frozenset(range(12))
    A = designs(6)
    f = {b:7*(b in A)-1 for b in subsets(V,6)}
    kernel_identity(f,frozenset(range(4)),6,7*6*4)
    big = {frozenset(2*i+v for i,v in enumerate(word)):(-1)**sum(word)
           for word in product(range(2),repeat=16)}
    S = frozenset(range(0,16,2))
    n = kernel_identity(big,S,16,256)
    assert n == comb(8,4)*2**8
    # Average the four-pair difference vectors over all bijections.
    left = tuple(range(4))
    right = tuple(range(4,8))
    entries = Counter()
    for p in permutations(right):
        for bits in product(range(2),repeat=4):
            W = frozenset((left[i],p[i])[v] for i,v in enumerate(bits))
            entries[W] += (-1)**sum(bits)
    assert len(entries)==70
    for W,v in entries.items():
        j=len(W.intersection(right))
        assert v==(-1)**j*factorial(j)*factorial(4-j)
        assert v%5==4
    print("Kernel pairings on 12 and 32 points and all 70 averaging coefficients checked")


def small_design():
    V = frozenset(range(12))
    A = designs(6)
    assert faces(A)==Counter(subsets(V,5))
    assert {V-b for b in A}==A
    by_core = {X:{b-X for b in A if X<=b} for X in subsets(V,4)}
    for X,edges in by_core.items():
        assert Counter(i for e in edges for i in e) == Counter(V-X)
    counts = Counter(frozenset((p,q)) for edges in by_core.values()
                     for p,q in combinations(edges,2))
    assert len(counts)==3*comb(12,4) and set(counts.values())=={2}
    for split in counts:
        p,q=split
        R=V-p-q
        xs=[x for x in subsets(R,4) if x|p in A and x|q in A]
        assert len(xs)==2 and xs[0]==R-xs[1]
        i,j=sorted(p)
        k,l=sorted(q)
        for x in xs:
            contrast = int(x|p in A)+int(x|q in A)
            contrast -= int(x|{i,l} in A)+int(x|{j,k} in A)
            assert contrast==2
    print("All",len(counts),"splits on the 12-point design checked")


def kernel_value(k,j,i):
    # The normalized expected product of signs at distance i.
    return F(sum((-1)**l*comb(j,l)*comb(k-j,i-l)**2
                 for l in range(min(i,j)+1)), comb(k,i)**2)


def cube_checks():
    # Test the probability and sign formulas by enumerating labelled matchings.
    k = 4
    V = frozenset(range(2*k))
    X = frozenset(range(k))
    for i in range(k+1):
        Y = frozenset(range(i,k+i))
        for j in range(1,k+1):
            values = []
            for p in permutations(range(k,2*k),j):
                for q in permutations(range(k),j):
                    val = 1
                    for a,b in zip(q,p):
                        val *= int(a in Y)-int(b in Y)
                    values.append(val)
            assert F(sum(values),len(values)) == kernel_value(k,j,i)
            if j==k:
                assert F(sum(map(abs,values)),len(values)) == F(1,comb(k,i))
    k=14
    coeff = {0:F(653,1679600),4:-F(19131,129200),6:-F(203,114),
             8:-F(6019,816),10:-F(435,38),12:-F(1349,272)}
    for i in range(15):
        rhs = sum(c*kernel_value(k,j,i) for j,c in coeff.items())
        if i in (0,14):
            rhs += F(1389,52)
        if i in (1,13):
            rhs += F(1363,728)
        assert rhs == F(1,comb(k,i))
    L = 157320*coeff[0]+2*F(1389,52)
    assert L==F(126618,1105) and L<128
    def distance(d):
        return 157320 + comb(28-2*d,14-d)*(1-2*L/2**(14-d))
    assert distance(4)==F(96232739,320)
    assert ceil(distance(4))==300728 and ceil(distance(6))==158669
    assert 93000*300728+(107880-93000)*157320==30308625600
    assert 107880*comb(28,14)==4327778808000
    print("Exact cube certificate",L,"distances",ceil(distance(4)),ceil(distance(6)))
    print("Disagreements for the degree-four construction",30308625600)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    arithmetic()
    kernel()
    small_design()
    cube_checks()
