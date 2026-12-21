"""Exact modular obstruction to a third class, on small labelled designs.
Python 3.9+, numpy. The final certificate checks use ordinary integers.
"""
from itertools import combinations
from verify_trades import designs, faces
import numpy as np


def act(D,p):
    return frozenset(frozenset(p[i] for i in b) for b in D)


def orbits(A,n):
    # A cycle and a transposition generate S_n. Store a witness permutation
    # per image. A collision produces an automorphism of A.
    unit=tuple(range(n))
    gens=[unit[1:]+(0,),(1,0)+unit[2:]]
    seen={A:unit}
    autos=set()
    todo=[A]
    while todo:
        B=todo.pop()
        for g in gens:
            C=act(B,g)
            p=tuple(g[i] for i in seen[B])
            if C not in seen:
                seen[C]=p
                todo.append(C)
            else:
                q=seen[C]
                autos.add(tuple(q.index(i) for i in p))
    rest={B for B in seen if not A&B}
    print('labelled systems and disjoint partners',len(seen),len(rest))
    while rest:
        B=rest.pop()
        orbit={B}
        todo=[B]
        for g in autos:
            assert act(A,g)==A
        while todo:
            D=todo.pop()
            for g in autos:
                E=act(D,g)
                if E not in orbit:
                    rest.remove(E)
                    orbit.add(E)
                    todo.append(E)
                if not rest:
                    todo.clear()
                    break
        yield B,len(orbit)


def certificate(A,B,k):
    # The unknown system is closed under complementation. One variable
    # for each remaining complementary pair, all rows must sum to 1.
    p=k-1
    V=frozenset(range(2*k))
    rows=sorted(faces(A),key=lambda a:tuple(sorted(a)))
    pairs=[frozenset(x) for x in combinations(range(2*k),k)
           if 0 in x and frozenset(x) not in A|B]
    rowid={x:i for i,x in enumerate(rows)}
    # Columns in representation of the transpose are face weights.
    mat=np.zeros((len(pairs)+1,len(rows)+1),dtype=np.int32)
    for i,x in enumerate(pairs):
        for y in (x,V-x):
            for j in y:
                mat[i,rowid[y-{j}]]=1
    mat[-1,:]=1
    piv=[]
    for j in range(len(rows)):
        r=len(piv)
        opts=np.flatnonzero(mat[r:,j])
        if not len(opts): continue
        i=r+opts[0]
        mat[[i,r]]=mat[[r,i]]
        mat[r]=mat[r]*pow(int(mat[r,j]),-1,p)%p
        z=np.flatnonzero(mat[:,j])
        z=z[z!=r]
        mat[z]=(mat[z]-mat[z,j,None]*mat[r])%p
        piv.append(j)
    w={x:0 for x in rows}
    for i,j in enumerate(piv):
        w[rows[j]]=int(mat[i,-1])
    assert sum(w.values())%p==1
    for x in pairs:
        assert sum(w[y-{j}] for y in (x,V-x) for j in y)%p==0
    return sum(bool(v) for v in w.values())


if __name__=='__main__':
    if not __debug__: raise RuntimeError('Assertions required')
    for k in (4,6):
        A=frozenset(designs(k))
        assert faces(A)=={frozenset(x):1 for x in combinations(range(2*k),k-1)}
        for B,m in orbits(A,2*k):
            assert not A&B and faces(A)==faces(B)
            print('k, orbit size, nonzero weights',k,m,certificate(A,B,k))

