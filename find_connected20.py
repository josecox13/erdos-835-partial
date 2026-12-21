from verify20 import *
from itertools import permutations
def components(systems):
    graph={}
    for system in systems:
        for B in system:
            for t in choose(B,3):
                graph.setdefault(t,set()).add(B)
    assert len(graph)==1140 and all(len(a)==len(systems) for a in graph.values())
    unseen=set.union(*systems)
    result=[]
    while unseen:
        todo=[unseen.pop()]
        size=1
        while todo:
            for t in choose(todo.pop(),3):
                group=graph[t]&unseen
                todo.extend(group)
                unseen-=group
                size+=len(group)
        result.append(size)
    return sorted(result)

from random import Random
import json
from pysat.solvers import Solver
rng=Random(835)
S=[set(red(i))|set(blue(i)) for i in range(2)]
U=set.union(*S)
def fill(X,Y=None):
    if Y is None:
        Q=list(choose(X,4))
    else:
        Q=[tuple(sorted(a+b)) for a in choose(X,2) for b in choose(Y,2)]
    T={t:[] for b in Q for t in choose(b,3)}
    with Solver(name='cd19') as s:
        for i,b in enumerate(Q,1):
            if b in U:
                s.add_clause([-i])
                continue
            for t in choose(b,3):T[t].append(i)
        for group in T.values():
            s.add_clause(group)
            for i,j in choose(group,2):s.add_clause([-i,-j])
        s.conf_budget(30000)
        if s.solve_limited():
            return {Q[i-1] for i in s.get_model() if i>0}

def fact(A,B):
    pairs=list(choose(B,2))
    with Solver(name='cd19') as s:
        match=[]
        for i in range(9):
            F=[(A[9],A[i])]+[(A[(i-j)%9],A[(i+j)%9]) for j in range(1,5)]
            match.append(F)
            for j,e in enumerate(pairs):
                if any(tuple(sorted(f+e)) in U for f in F):s.add_clause([-(1+45*i+j)])
            for x in B:
                row=[1+45*i+j for j,e in enumerate(pairs) if x in e]
                s.add_clause(row)
                for a,b in choose(row,2):s.add_clause([-a,-b])
        for j in range(45):
            s.add_clause([1+45*i+j for i in range(9)])
        if s.solve():
            return {tuple(sorted(f+pairs[(i-1)%45])) for i in s.get_model() if i>0 for f in match[(i-1)//45]}
def link_connected(P,G):
    for x in points:
        L=[{tuple(v for v in b if v!=x) for b in Z if x in b} for Z in [P,G]]
        if small_comp(L)!=[114]:return False
    return True
def small_comp(systems):
    graph={}
    for system in systems:
        for B in system:
            for t in choose(B,2):
                graph.setdefault(t,set()).add(B)
    assert len(graph)==171 and all(len(a)==len(systems) for a in graph.values())
    unseen=set.union(*systems)
    result=[]
    while unseen:
        todo=[unseen.pop()]
        size=1
        while todo:
            for t in choose(todo.pop(),2):
                group=graph[t]&unseen
                todo.extend(group)
                unseen-=group
                size+=len(group)
        result.append(size)
    return sorted(result)

found=False
for _ in range(800):
    A=sorted(rng.sample(list(points),10))
    B=sorted(set(points)-set(A))
    D=fill(A);E=fill(B)
    if not D or not E:continue
    for z in range(80):
        rng.shuffle(A)
        F=fact(A,B)
        if F:break
    if F:
        G=D|E|F
        if not all(components([P,G])==[570] for P in S):continue
        if not all(link_connected(P,G) for P in S):continue
        if not found:
            S=[S[0],G]
            U=set.union(*S)
            found=True
            continue
        print(json.dumps([sorted(S[1]),sorted(G)]))
        break
