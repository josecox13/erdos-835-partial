"""Small test of the simultaneous extension criterion. Standard library only."""
from itertools import combinations as choose
from collections import deque

def graph(k,seed):
    n=k-1
    V=frozenset(range(2*n))
    palette=set(range(k+1))
    assert set(seed)==set(map(frozenset,choose(V,n-1)))
    for W in (map(frozenset,choose(V,n-2)) if n>=2 else []):
        assert {seed[W|{i}] for i in V-W}==palette
    G={}
    def edge(u,v):
        G.setdefault(u,set()).add(v)
        G.setdefault(v,set()).add(u)
    for U in map(frozenset,choose(V,n)):
        a,b=sorted(palette-{seed[U-{i}] for i in U})
        edge((U,a),(U,b))
    for T,a in seed.items():
        for b in palette-{a}:
            x,y=[(T|{i},b) for i in V-T if (T|{i},b) in G]
            edge(x,y)
    assert all(len(adj)==k for adj in G.values())
    return G

def test(G,mono=False):
    colour={}
    components=0
    for v in G:
        if v in colour:continue
        components+=1
        colour[v]=0
        Q=deque([[v]])
        paths={v:[v]}
        while Q:
            path=Q.popleft()
            for u in G[path[-1]]:
                if mono and u[1]!=v[1]:continue
                if u not in colour:
                    colour[u]=len(path)%2
                    paths[u]=path+[u]
                    Q.append(paths[u])
                elif colour[u]==colour[path[-1]]:
                    walk=path+paths[u][::-1]
                    while walk[1]==walk[-2]:
                        walk=walk[1:-1]
                    assert walk[0]==walk[-1] and len(walk)%2==0
                    assert all(b in G[a] for a,b in zip(walk,walk[1:]))
                    return [(tuple(sorted(A)),c) for A,c in walk]
    return components

if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions")
    G=graph(2,{frozenset():0})
    assert test(G)==1
    print("k=2",len(G),"vertices and two extensions")
    seed={frozenset((i,j)):(i if j==5 else 3*(i+j)%5) for i,j in choose(range(6),2)}
    G=graph(4,seed)
    assert test(G,True)==5
    cycle=test(G)
    assert isinstance(cycle,list)
    print("k=4",len(G),"vertices, five separate bipartite layers, odd cycle",cycle)

