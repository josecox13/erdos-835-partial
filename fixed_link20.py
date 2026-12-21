"""Supplementary SAT experiment only. Install python-sat. Not used in proof."""
import json
from itertools import combinations as C
from pathlib import Path
from pysat.solvers import Solver

def run(first,n,blue):
    data=json.loads(Path(__file__).with_name('link19.json').read_text(encoding="utf-8-sig"))
    stars=[set(tuple(sorted([4*(x%4)+x//4 if x<16 else x for x in t]+[19]))
               for t in s) for s in data['systems'][first:first+n]]
    def mark(t):return len({x//4 for x in t})==3
    assert all(len(s)==57 for s in stars)
    triples=[t for t in C(range(20),3) if mark(t)==blue]
    assert all(all(len({mark(t) for t in C(b,3)})==1 for b in star) for star in stars)
    candidates=[b for b in C(range(20),4) if all(mark(t)==blue for t in C(b,3))]
    covers={t:[] for t in triples}
    for i,b in enumerate(candidates):
        for t in C(b,3):covers[t].append(i)
    def lit(i,c):return 1+i*n+c
    with Solver(name='cd19') as solver:
        for i,b in enumerate(candidates):
            for c,d in C(range(n),2):
                solver.add_clause([-lit(i,c),-lit(i,d)])
        for ids in covers.values():
            for c in range(n):
                solver.add_clause([lit(i,c) for i in ids])
                for i,j in C(ids,2):
                    solver.add_clause([-lit(i,c),-lit(j,c)])
        for c,star in enumerate(stars):
            for b in star:
                if mark(b[:3])==blue:
                    solver.add_clause([lit(candidates.index(b),c)])
        solver.conf_budget(600000)
        outcome=solver.solve_limited()
        if outcome:
            M=set(solver.get_model())
            used=set()
            for c in range(n):
                selected={b for i,b in enumerate(candidates) if lit(i,c) in M}
                assert not used.intersection(selected)
                used.update(selected)
                assert {b for b in selected if 19 in b}=={b for b in stars[c] if mark(b[:3])==blue}
                faces=[t for b in selected for t in C(b,3)]
                assert sorted(faces)==triples
        print(first,n,'blue' if blue else 'red',{None:'unknown',False:'UNSAT',True:'SAT'}[outcome],flush=True)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    run(0,3,False)
    for r in range(3):run(r,1,True)
    run(0,3,True)
