from itertools import combinations as C
from pysat.solvers import Solver
from pysat.formula import IDPool
from collections import Counter
import json,sys
def solve(E,layers=3):
 pool=IDPool()
 s=Solver(name="cd19")
 def v(t,l):return pool.id((t,l))
 T=[t for t in C(range(19),3) if all(e in E for e in C(t,2))]
 by={e:[] for e in E}
 for t in T:
    for e in C(t,2):by[e].append(t)
    for i,j in C(range(layers),2):s.add_clause([-v(t,i),-v(t,j)])
 if min(map(len,by.values()))<layers:return
 for L in by.values():
    for l in range(layers):
        vs=[v(t,l) for t in L]
        s.add_clause(vs)
        for x,y in C(vs,2):s.add_clause([-x,-y])
 s.conf_budget(3000)
 if s.solve_limited():
    M=set(s.get_model())
    return [[t for t in T if v(t,i) in M] for i in range(layers)]
for m in range(18,8,-1):
 for d in range(2,min((m-1)//2,7)+1):
    if (m*d)%3:continue
    for ds in C(range(1,(m-1)//2+1),d):
        if "--alt" in sys.argv and m==16 and ds==(1,2,3,5,6,7):continue
        B={e for e in C(range(m),2) if min(e[1]-e[0],m-e[1]+e[0]) in ds}
        R=set(C(range(19),2))-B
        A=[x for x in range(1,19) if (0,x) in B]
        X=sum(tuple(sorted((x,y))) in B for x in A for y in range(1,19) if y not in A)
        if not 2*len(A)*(18-len(A))<=14*X<=12*len(A)*(18-len(A)): continue
        U=solve(B)
        if not U:continue
        V=solve(R)
        if V:
            print(m,ds,X,len(A)*(18-len(A)))
            print(json.dumps(dict(m=m,ds=ds,systems=[u+v for u,v in zip(U,V)])))
            exit()
print("miss")
