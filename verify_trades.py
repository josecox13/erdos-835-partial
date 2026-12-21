"""Arithmetic and small-design checks. Standard Python >=3.9. No downloads."""
from math import comb
from fractions import Fraction as Q
from itertools import combinations as choose
from collections import Counter
import random

def bounds(k):
    C=comb(k,k//2)
    s=(-1)**(k//2)
    return (Q(2**k-s*C,k+1)+C)/2**k

def tables():
    assert 2**16*bounds(16)==15968
    assert bounds(16)<Q(1,4) and bounds(18)<Q(1,4)
    for k in range(16,602,2):
        c=Q(comb(k,k//2),2**k)
        if k>=18:
            assert bounds(k)<=c+(1+c)/(k+1)<Q(1,4)
        scale=Q(1)
        for j in range(k//2):
            scale *= Q(-(k-2*j),2*(j+1))
            assert scale==(-1)**(j+1)*comb(k//2,j+1)
        assert 2*comb(k-2,k//2)+2*comb(k-2,k//2-1)==comb(k,k//2)
    assert 17*2**16//8==139264
    assert comb(32,16)//17==35357670
    assert 35357670//69632==507
    print("B/2^k", [(k,str(bounds(k))) for k in (16,18,20,64,256)])
    for r in range(1,5):
        lo,hi=8,8
        while Q(1,4**r)<=bounds(2*hi):
            hi*=2
        # Find a sufficient threshold by the decreasing envelope, not B itself.
        def ok(m):
            c=Q(comb(2*m,m),4**m)
            return c+(1+c)/(2*m+1)<Q(1,4**r)
        while not ok(hi):
            hi*=2
        while lo+1<hi:
            mid=(lo+hi)//2
            if ok(mid): hi=mid
            else: lo=mid
        print("r",r,"sufficient even k",16 if r==1 else 2*hi)

def designs(k):
    if k==4:
        return {frozenset((a,b,c,d)) for a,b,c,d in choose(range(8),4)
                if (a^b^c^d)==0}
    assert k==6
    # Orbit on the projective line over F_11. Test the design axiom directly.
    g=list(range(1,11))+[0,11]
    h=[11]+[(-pow(i,-1,11))%11 for i in range(1,11)]+[0]
    D=set()
    todo=[frozenset((1,3,4,5,9,11))]
    while todo:
        b=todo.pop()
        if b not in D:
            D.add(b)
            todo.extend(frozenset(p[i] for i in b) for p in (g,h))
    return D

def faces(D):
    return Counter(b-{i} for b in D for i in b)

def matchings(t):
    if not t:
        yield ()
    else:
        for i in sorted(t-{min(t)}):
            e=frozenset((min(t),i))
            for rest in matchings(t-e):
                yield (e,)+rest

def small(k):
    V=frozenset(range(2*k))
    D=designs(k)
    assert faces(D)==Counter(frozenset(x) for x in choose(V,k-1))
    assert {V-b for b in D}==D
    eps=(-1)**(k//2)
    c=Q(2**k-eps*comb(k,k//2),k+1)
    alls={}
    for M in matchings(V):
        T={b for b in D if all(len(e&b)==1 for e in M)}
        I=sum(all(len(e&b)!=1 for e in M) for b in D)
        assert len(T)==c+eps*I
        alls[frozenset(M)]=(T,I)
    tests=0
    for M,(T,I) in alls.items():
        for e,f in choose(M,2):
            R=M-{e,f}
            a,b=sorted(e)
            u,v=sorted(f)
            (U,J),(W,H)=(alls[R|{frozenset((a,i)),frozenset((b,j))}]
                         for i,j in [(u,v),(v,u)])
            assert 2*len(T&U)==len(T)+len(U)-len(W)
            assert abs(I+J-H)<=comb(k,k//2)
            assert 2*len(T&U)<=2**k*bounds(k)
            tests+=1
    print("k, blocks, matchings, switches",k,len(D),len(alls),tests)
    # Search for a connected bicoloured graph on two disjoint systems.
    rng=random.Random(835)
    p=list(range(2*k))
    for _ in range(5000):
        rng.shuffle(p)
        E={frozenset(p[i] for i in b) for b in D}
        if D&E: continue
        union=D|E
        reached=set()
        todo=[next(iter(D))]
        while todo:
            b=todo.pop()
            if b in reached: continue
            reached.add(b)
            todo.extend(x for x in union-reached if len(x&b)==k-1)
        if reached==union:
            assert faces(E)==faces(D)
            print("connected disjoint pair",k,p,len(reached))
            return
    print("no connected example found in sample",k)

if __name__=="__main__":
    if not __debug__: raise RuntimeError("Enable assertions")
    tables()
    small(4)
    small(6)

