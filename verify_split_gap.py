"""Cross-checks for SPLIT_GAP.md. No third-party dependencies."""
from collections import Counter
from itertools import combinations, permutations, product
from math import comb


def rank(rows):
    a = [list(row) for row in rows]
    r = 0
    for j in range(len(a[0])):
        pivot = next((i for i in range(r,len(a)) if a[i][j]%5),None)
        if pivot is None:
            continue
        a[r],a[pivot] = a[pivot],a[r]
        mul = pow(a[r][j],-1,5)
        a[r] = [mul*x%5 for x in a[r]]
        for k in range(r+1,len(a)):
            a[k] = [(x-a[k][j]*y)%5 for x,y in zip(a[k],a[r])]
        r += 1
    return r


def small_rows():
    # Matrices after transporting all entries to the first label.
    assert rank([[2,1],[1,2]]) == 2
    for sign in [1,-1]:
        a = [[2,1,1],[1,2,sign],[1,sign,2]]
        assert rank(a) == (3 if sign==1 else 2)
        if sign==-1:
            assert all((u-v-w)%5==0 for u,v,w in a)

    # Model t_ij;k in the five-label argument as scalars.
    labels = range(5)
    keys = [(i,j,k) for i,j in combinations(labels,2) for k in labels if k not in (i,j)]
    eq = []
    for i,j,k in permutations(labels,3):
        row = Counter()
        def inc(a,b,c):
            row[min(a,b),max(a,b),c] += 1
        inc(i,j,k)
        inc(i,k,j)
        for l in labels:
            if l not in (i,k):
                inc(i,l,k)
        eq.append([row[key] for key in keys])
    assert len(keys)==30 and rank(eq)==29
    assert all(sum(r)%5==0 for r in eq)
    print("Two-, three- and five-label calculations checked")


def sign(values):
    return (-1)**sum(a>b for a,b in combinations(values,2))


def example72():
    A,B = tuple(range(4)),tuple(range(4,8))
    for (a,b),(c,d) in combinations(product(A,B),2):
        if a==c or b==d:
            continue
        u = tuple(x for x in A if x not in (a,c))
        v = tuple(x for x in B if x not in (b,d))
        coeff = sign((a,c)+u)*sign((b,d)+v)
        assert coeff == sign((c,a)+u)*sign((d,b)+v)
        yield (a,b),(c,d),coeff,[u,v]


def example81():
    parts = [tuple(range(i,i+3)) for i in range(0,12,3)]
    for points in product(*parts):
        pairs = []
        coeff = 1
        for group,x in zip(parts,points):
            pair = tuple(t for t in group if t!=x)
            pairs.append(pair)
            coeff *= sign((x,)+pair)
        yield points[:2],points[2:],coeff,pairs


def verify_example(generator, size, inside):
    # The last (32-inside)/2 difference factors are identical in all
    # entries, so check the rows on every choice of the inside points.
    sums = Counter()
    seen = set()
    for P,Q,coeff,pairs in generator():
        split = frozenset((P,Q))
        assert split not in seen
        seen.add(split)
        pairs = pairs+[(i,i+1) for i in range(inside,32,2)]
        endpoints = P+Q+sum(pairs,())
        assert len(pairs)==14 and sorted(endpoints)==list(range(32))
        assert (coeff*2**14)%5 != 0
        local = [e for e in pairs if e[0]<inside]
        for bits in product(range(2),repeat=len(local)):
            picked = frozenset(e[i] for e,i in zip(local,bits))
            value = coeff*(-1)**sum(bits)
            for pair,other in ((P,Q),(Q,P)):
                for c in other:
                    sums[pair,c,picked] += value
    assert len(seen)==size and not any(sums.values())
    assert 14-4>0 and (-1)**14==1
    print("Support, nonempty row positions before cancellation",size,len(sums))


def binary_coefficients():
    # On a local matching, check the affine first-moment correction
    # and the contrast used to force order at least ten.
    for pair in [(0,1),(0,2)]:
        edges = {tuple(sorted(pair))}
        left = [i for i in range(18) if i not in pair]
        edges.update(zip(left[::2],left[1::2]))
        def match(i,j):
            return int(tuple(sorted((i,j))) in edges)
        for c in range(2,18):
            row=0
            for x in range(2,18):
                if x!=c:
                    cross = sum(match(i,j) for i in (0,1) for j in (c,x))
                    row += 3*(match(0,1)+match(c,x)-cross)+3
            assert row%5==(match(0,1)-3)%5
    for h in product(range(3),repeat=3):
        if sum(v>0 for v in h)>1:
            continue
        s,t,u=h
        ws,wt=int(s==2),int(t==2)
        r=ws-3*(s-t-u)-3
        assert (r*(s-t)-(ws-wt-s))%5==0
    assert 2*comb(24,14)//17%5==1
    assert 2*comb(32,4)==71920
    print("Local binary identities checked")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    small_rows()
    binary_coefficients()
    verify_example(example72,72,8)
    verify_example(example81,81,12)
