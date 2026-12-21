"""Validate the separate connected example without SAT or numerical linear algebra."""
from itertools import combinations as choose
from collections import Counter
import json
from pathlib import Path
from verify20 import red,blue

def check(systems,V,w):
    for S in systems:
        assert all(len(b)==w and tuple(sorted(set(b)))==b for b in S)
        assert Counter(t for b in S for t in choose(b,w-1))==Counter(choose(V,w-1))
    for X,Y in choose(systems,2):
        assert not X&Y
        # Independent direct graph search, stepping between the two systems.
        remain=[set(X),set(Y)]
        todo=[(0,remain[0].pop())]
        while todo:
            i,b=todo.pop()
            neighbours={a for a in remain[1-i] if len(set(b).intersection(a))==w-1}
            remain[1-i]-=neighbours
            todo.extend((1-i,a) for a in neighbours)
        assert not any(remain)

if __name__=="__main__":
    if not __debug__:raise RuntimeError('Enable assertions')
    data=json.loads(Path(__file__).with_name('connected20.json').read_text(encoding="utf-8-sig"))
    assert len(data)==2
    S=[set(red(0))|set(blue(0))]+[set(map(tuple,blocks)) for blocks in data]
    check(S,range(20),4)
    for x in range(20):
        links=[{tuple(y for y in b if y!=x) for b in layer if x in b} for layer in S]
        check(links,sorted(set(range(20))-{x}),3)
    print("3 connected pairs on 20 points and 60 connected pairs on 19 points")

