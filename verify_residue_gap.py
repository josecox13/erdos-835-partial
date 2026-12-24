"""Search for small supports in EIGHT_RESIDUES.md. Run with assertions enabled."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, groupby, permutations, product
import numpy as np
from verify_eight_residues import CHOICES, E, P, S, constraints, pair, subs

N = len(E)
EDGE = {u:i for i,u in enumerate(E)}
COL = {v:i for i,v in enumerate(CHOICES)}
NEIGH = [[j for j,y in enumerate(E) if not y & x] for x in E]
LOC = list(combinations(range(6),2))


def canonical(graph):
    # Assign consecutive numbers in decreasing order of degree.
    deg = {v:sum(bool(e & v) for e in graph) for v in P}
    order = sorted((v for v in P if deg[v]), key=deg.get, reverse=True)
    orders = [list(permutations(list(g))) for _,g in groupby(order,key=deg.get)]
    edges = [subs(e,1) for e in graph]
    best = None
    for blocks in product(*orders):
        mp = {v:1<<i for i,v in enumerate(v for b in blocks for v in b)}
        name = tuple(sorted(mp[x]+mp[y] for x,y in edges))
        if best is None or name < best:
            best = name
    return best


def types(upto):
    graphs = {()}
    for n in range(1,upto+1):
        more = set()
        for g in graphs:
            used = max(g,default=0).bit_length()
            for e in E:
                if e in g:
                    continue
                new = [p for p in subs(e,1) if p >= 1<<used]
                if new == P[used:used+len(new)]:
                    more.add(canonical(g+(e,)))
        graphs = more
        yield n, sorted(graphs)


@lru_cache(None)
def all_stars():
    # Prescribe 9 values among the ten edges on the first five points.
    # Their ten-edge sum has to be 2, by the equation at the last point.
    free = [i for i,e in enumerate(LOC) if 5 not in e]
    rows = np.zeros((5**9,15),dtype=np.int8)
    seq = np.arange(len(rows),dtype=np.int32)
    for i in free[:-1]:
        rows[:,i] = seq%5
        seq //= 5
    rows[:,free[-1]] = (2-rows.sum(axis=1))%5
    for v in range(5):
        e = [i for i in free if v in LOC[i]]
        rows[:,LOC.index((v,5))] = (1-rows[:,e].sum(axis=1))%5
    for v in range(6):
        assert np.all(rows[:,[i for i,e in enumerate(LOC) if v in e]].sum(axis=1)%5==1)
    cost = np.count_nonzero(rows,axis=1)-3
    mask = (rows>1).astype(np.int32) @ (1<<np.arange(15,dtype=np.int32))
    assert np.all((cost==0)==(mask==0)) and not np.any(cost==1)
    order = np.argsort(mask,kind="stable")
    start = np.searchsorted(mask[order],np.arange(2**15+1))
    return rows[order],cost[order],start


@lru_cache(1024)
def stars(allowed, cap, bad):
    library,values,start = all_stars()
    candidate = []
    m = allowed
    while True:
        if bool(m)==bad:
            for j in range(start[m],start[m+1]):
                if values[j] <= cap-3:
                    candidate.append((int(values[j]),tuple(library[j].tolist())))
        if not m:
            break
        m=(m-1)&allowed
    candidate.sort()
    masks = [[0]*5 for _ in LOC]
    for j,(_,r) in enumerate(candidate):
        for i,x in enumerate(r):
            masks[i][x] |= 1<<j
    return candidate, masks


def data_for(graph, extra):
    bad = {EDGE[x] for x in graph}
    ds = []
    for i,x in enumerate(E):
        # The local indexing is the increasing bit-mask order on edges.
        v = subs(S^x,1)
        local = [EDGE[v[a]+v[b]] for a,b in LOC]
        allowed = sum(1<<k for k,j in enumerate(local) if j in bad and i in bad)
        data = stars(allowed, 3+2*(extra-len(bad)+1) if i in bad else 3,i in bad)
        if not data[0]:
            return
        rows,masks=data
        remap = [local.index(j) for j in NEIGH[i]]
        cost = [w for w,_ in rows]
        choices = [tuple(r[k] for k in remap) for _,r in rows]
        support = {j:masks[k] for j,k in zip(NEIGH[i],remap)}
        ds.append((cost,choices,support))
    return ds

def search(ds,extra):
    cost,choices,support = zip(*ds)
    def visit(dom,left,selected):
        if not dom:
            yield selected
            return
        best=min(dom,key=lambda i:dom[i].bit_count())
        rest=dict(dom)
        opts=rest.pop(best)
        left_min=sum(cost[j][(d & -d).bit_length()-1] for j,d in rest.items())
        while opts:
            bit=opts & -opts
            opts-=bit
            k=bit.bit_length()-1
            r=left-cost[best][k]
            if r < left_min:
                break
            row=choices[best][k]
            sub=dict(rest)
            for j,x in zip(NEIGH[best],row):
                if j in sub:
                    sub[j] &= support[j][best][x]
                    if not sub[j]:
                        break
            else:
                yield from visit(sub,r,selected+[(best,row)])
    return visit({i:(1<<len(cost[i]))-1 for i in range(N)},2*extra,[])


def verify_gap(extra, tests):
    checked = 0
    counts = Counter()
    types_seen = 0
    for n,graphs in types(extra):
        types_seen += len(graphs)
        got=0
        count=Counter()
        passed=Counter()
        for graph in graphs:
            ds=data_for(graph,extra)
            if not ds:
                continue
            got+=1
            for selection in search(ds,extra):
                x=np.full(211,-1,dtype=np.int32)
                x[-1]=1
                for i,row in selection:
                    for j,v in zip(NEIGH[i],row):
                        c=COL[pair(E[i],E[j])]
                        assert x[c] in (-1,v)
                        x[c]=v
                assert min(x)>=0
                w=int(np.count_nonzero(x[:-1]))
                count[w]+=1
                assert 43 <= w <= 42+extra
                if not np.any((tests@x)%5):
                    passed[w] += 1
        checked += sum(count.values())
        counts.update(count)
        assert not passed, (n, passed)
        print(n,len(graphs),got,count,passed,flush=True)

    print("Tables checked after graph reduction", checked)
    if extra == 12:
        assert types_seen == 3792 and checked == 41207
        assert counts == {46:432, 48:2916, 49:72, 50:4131, 51:464,
                          52:5050, 53:6809, 54:21333}


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    verify_gap(12,constraints())
