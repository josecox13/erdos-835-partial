"""Direct checks of the 28-point extension and a 29-point obstruction."""
from itertools import combinations, permutations
from math import comb, factorial, perm

import numpy as np

from verify_eight_residues import CHOICES, constraints, pair


def example_tables():
    # Use two valid tables on sorted points, allowing different splits
    # of one four-set to have different values.
    m = constraints()
    pv = [int(np.flatnonzero(row)[0]) for row in m]
    free = sorted(set(range(210))-set(pv))
    assert len(free) == 57
    rng = np.random.default_rng(835)
    val = np.zeros((2,211),dtype=np.int32)
    val[:,-1] = 1
    val[:,free] = rng.integers(0,5,(2,len(free)))
    val[:,pv] = -val @ m.T % 5
    assert not np.any(m @ val.T % 5)
    assert any(len({int(val[0,i]) for i,(p,q) in enumerate(CHOICES) if p|q==u})>1
               for u in range(256))
    z = np.zeros((2,256,256),dtype=np.int32)
    for i,(p,q) in enumerate(CHOICES):
        z[:,p,q] = z[:,q,p] = val[:,i]
    return z


def coefficients():
    for b in range(5):
        c = [(-1)**k*pow(perm(b,k),-1,5)%5 for k in range(b+1)]
        for k in range(b+1):
            assert c[k]*perm(24-b+k,k)%5 == 1
            if k<b:
                assert (c[k]+(b-k)*c[k+1])%5 == 0
            if b==4:
                assert c[k]*factorial(k)%5 == 1
        for q in range(b+1):
            h = b+1-q
            if not q and h>4:
                continue
            assert perm(25,b+1)%5 == 0
            if h == 4 and q:
                assert q==1 and factorial(4)*comb(25,5)%5 == 0
            elif q:
                assert (1+h)%5 != 0
    print("All normalization, cancellation and boundary coefficients checked")


def batches(fixed, n):
    # All n-sets of available labels. The last n columns are then
    # permuted to sum over ordered replacements, including the new point.
    pool = sorted(set(range(28))-set(fixed))
    select = np.array(list(combinations(pool,n)),dtype=np.int32)
    labels = np.column_stack((np.tile(fixed,(len(select),1)),select))
    assert labels.shape == (comb(20+n,n),8)
    rank = labels.argsort(axis=1).argsort(axis=1)
    # Choose the table by the underlying eight-set only.
    ix = (labels**2 + labels//3).sum(axis=1)%2
    return (1 << rank), ix


def row_sum(z, a, b, t, fixed, columns, ix):
    # a,b,t are the numbers of outside points in P,Q,T.
    k = a+b+t
    m = len(fixed)
    total = 0
    for new in permutations(range(m,8)):
        p = list(range(2-a))+list(new[:a])
        q = list(range(2-a,4-a-b))+list(new[a:a+b])
        x = columns[:,p[0]] + columns[:,p[1]]
        y = columns[:,q[0]] + columns[:,q[1]]
        total += int(z[ix,x,y].sum())
    assert len(ix)*factorial(k+1) == perm(21+k,k+1)
    # The internal addition distinguishes the last free slot.
    # An external addition has all k+1 slots replaced in order.
    inside = total * pow(factorial(k),-1,5)
    outside = (4-k)*total*pow(factorial(k+1),-1,5) if k<4 else 0
    assert (inside+outside)%5 == 0
    return len(ix)*factorial(k+1)


def check_rows(z):
    count = 0
    cases = 0
    for k in range(5):
        fixed = [1,6,13,16,19,23,26][:7-k]
        columns, ix = batches(fixed,k+1)
        for a in range(3):
            for b in range(a+1):
                t = k-a-b
                if 0<=t<=3:
                    count += row_sum(z,a,b,t,fixed,columns,ix)
                    cases += 1
    print("Overlap placement types", cases, "ordered substitutions", count)


def sharpness():
    # On a labelled eight-set, a split is chosen precisely when the
    # xor of the four labels in the two pairs is zero.
    tests = constraints()
    def design(labels):
        def selected(mask):
            v=0
            for i,j in enumerate(labels):
                if mask >> i & 1:
                    v ^= j
            return int(v==0)
        data = np.array([selected(p|q) for p,q in CHOICES]+[1],dtype=np.int32)
        assert not np.any(tests @ data % 5)
        assert data[:-1].sum()==42
        return int(data[CHOICES.index(pair(3,12))])
    yes = design([0,1,2,3,4,5,6,7])
    no = design([0,1,2,4,3,5,6,7])
    assert (yes,no)==(1,0)
    assert (yes + (comb(25,4)-1)*no)%5 == 1
    print("29-point counterexample",comb(25,4),"terms, sum 1 instead of 0")
    print("28-point independent tables",comb(28,8),"dimension bound",57*comb(28,8))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    coefficients()
    z = example_tables()
    check_rows(z)
    sharpness()
