"""Arithmetic checks for the proof, Python >=3.8, standard library."""
from math import comb, prod
from itertools import combinations

rows = []
for p in range(2, 33):
    if any(p % d == 0 for d in range(2,p)):
        continue
    for r in range(1,32//p+1):
        f = 32-p*r
        # Enumerate stable stars by choosing the fixed points first.
        tests = {f-b for b in range(min(f,15)+1)
                 if (15-b)%p == 0 and (15-b)//p <= r}
        if p == 2:
            assert len(tests)>1 or r in (15,16)
            if r == 15:
                assert tests == {1}
            continue
        if p > 17:
            continue  # consecutive segment obstruction in the proof
        for F in range(17,-1,-p):
            if tests <= {F}:
                rows.append((p,r,f,F))
print(rows)
assert rows == [(3,10,2,2),(5,6,2,2),(7,4,4,3),
                (11,2,10,6),(13,2,6,4),(17,1,15,0)]
from fractions import Fraction
A = Fraction(1)
for j in range(8):
    A *= Fraction(-(16-2*j), 2*(j+1))
    assert A == (-1)**(j+1)*comb(8,j+1)
assert A == 1
assert divmod(2**16-comb(16,8),17)==(3098,0)
fixed = {}
for p,r,f,F in rows:
    h = f//2
    if r==2 and f==2*h and h>=2 and h%2 and F==h+1:
        continue
    assert r%p and (32+(p*p-1)*f)%(p*p)
    fixed[p]=f
orders = []
for size in range(len(fixed)+1):
    for primes in combinations(fixed,size):
        if any((q-1)%p and ((q==17 and fixed[p]<17) or
                            (fixed[p]<fixed[q]<p))
               for p,q in combinations(primes,2)):
            continue
        orders.append(prod(primes))
print(sorted(orders))
assert sorted(orders)==[1,3,5,7,15,17,21]
