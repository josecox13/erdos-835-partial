"""Exact finite checks for CONNECTIVITY.md. Python 3.9+, standard library."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations as choose
from pathlib import Path
import json


def mixed_link_types():
    survivors=[]
    for m in range(9,20):
        u=19-m
        for j in range(m+1):
            b=[10]*j+[8]*(m-j)
            h=[m-1-x for x in b]
            if min(h)<0 or sum(h)<u*(m-u+1):
                continue
            if sum(x*z for x,z in zip(b,h))>sum(
                x*(x-1-6)+z*(z-1-max(0,6-u)) for x,z in zip(b,h)):
                continue
            survivors.append((m,j))
    assert survivors==[(9,0)]
    return survivors


def check_constants():
    def l(y):
        return y*(1-3*y)/(1+y)
    assert Q(9,35)+Q(1,10)<Q(36,100)
    assert Q(1,5)+l(Q(1,5))>Q(9,35)
    assert min(l(Q(1,10)),l(Q(1,5)))>Q(6,100)
    tau=Q(115,1000)
    assert Q(16,140)<tau
    for end,ratio in [(Q(1,20),Q(1,2)),(Q(1,10),Q(42,100)),(Q(1,5),Q(1,4))]:
        assert 1-tau-2*(end+Q(1,10))/Q(11,10)>(1+tau)*ratio


def witness(alt=False):
    obj=json.loads(Path(__file__).with_name("link19_alt.json" if alt else "link19.json").read_text(encoding="utf-8-sig"))
    m,ds=obj["m"],obj["ds"]
    assert (m,ds)==((15,[1,2,4,7]) if alt else (16,[1,2,3,5,6,7]))
    def blue(i,j):
        return i<m and j<m and min(abs(i-j),m-abs(i-j)) in ds
    systems=obj["systems"]
    assert len(systems)==3
    used=set()
    for system in systems:
        cnt=Counter()
        for triple in system:
            t=tuple(sorted(triple))
            assert t not in used and len(t)==len(set(t))==3
            used.add(t)
            assert len({blue(i,j) for i,j in choose(t,2)})==1
            cnt.update(choose(t,2))
        assert cnt==Counter(choose(range(19),2))
    for v in range(m):
        B={i for i in range(19) if blue(v,i)}
        R=set(range(19))-B-{v}
        assert (len(B),len(R))==((8,10) if alt else (12,6))
        assert sum(blue(i,j) for i in B for j in R)==(32 if alt else 36)
    print(len(used),"distinct triples verified")


if __name__=="__main__":
    if not __debug__: raise RuntimeError("Enable assertions")
    print("surviving (m, number of degree-10 vertices)",mixed_link_types())
    check_constants()
    witness()
    witness(True)

