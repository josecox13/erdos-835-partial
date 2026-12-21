"""Attempt direct extension of an SQS(20) to S(4,5,21). No proof from a timeout."""
from verify20 import red,blue
from itertools import combinations as C
from pysat.solvers import Solver
from pathlib import Path
import json

def extend(D,budget):
    T={t:[] for t in C(range(20),4) if t not in D}
    P=[p for p in C(range(20),5) if all(t in T for t in C(p,4))]
    assert len(T)==4560
    for i,p in enumerate(P,1):
        for t in C(p,4): T[t].append(i)
    print("permitted pentads",len(P),"row lengths",sorted(set(map(len,T.values()))),flush=True)
    with Solver(name='cd19') as s:
        for vs in T.values():
            s.add_clause(vs)
            for x,y in C(vs,2):s.add_clause([-x,-y])
        s.conf_budget(budget)
        ans=s.solve_limited()
        print("result",ans,s.accum_stats(),flush=True)
        if ans:
            model=set(s.get_model())
            out=[p for i,p in enumerate(P,1) if i in model]+[b+(20,) for b in D]
            assert sorted(t for b in out for t in C(b,4))==list(C(range(21),4))
            print(json.dumps(out))

if __name__=='__main__':
    data=json.loads(Path(__file__).with_name('connected20.json').read_text(encoding="utf-8-sig"))
    for d in [set(red(0))|set(blue(0))]+[set(map(tuple,b)) for b in data]:
        extend(d,10000)

