"""Cross-check the small graphs in SPLIT_GAP.md. Python 3.10+."""


def degrees(total, n, maximum):
    if n==0:
        if total==0:
            yield ()
        return
    for d in range(min(total-3*(n-1),maximum),2,-1):
        if n*d>=total:
            for rest in degrees(total-d,n-1,d):
                yield (d,)+rest


def graphs(seq):
    # Representatives up to possible repetitions. Order vertices by degree.
    n=len(seq)
    limit=sum(seq)//2 - 8
    adj=[0]*n
    def step(v):
        if v==n:
            yield tuple(adj)
            return
        need=seq[v]-adj[v].bit_count()
        classes={}
        # Equal degree and identical earlier neighbours leave vertices
        # interchangeable. Use one prefix for each number of choices.
        for i in range(v+1,n):
            rem=seq[i]-adj[i].bit_count()
            if rem>n-v-1:
                return
            if rem and seq[i]+seq[v] <= limit:
                classes.setdefault((seq[i],adj[i]),[]).append(i)
        groups=list(classes.values())
        if sum(map(len,groups))<need:
            return

        def pick(j,r):
            if not r:
                yield from step(v+1)
                return
            if j==len(groups):
                return
            group=groups[j]
            yield from pick(j+1,r)
            for k,i in enumerate(group[:r],1):
                adj[v]|=1<<i
                adj[i]|=1<<v
                yield from pick(j+1,r-k)
            for i in group[:r]:
                adj[v]^=1<<i
                adj[i]^=1<<v
        yield from pick(0,need)
    yield from step(0)


def bits(mask):
    while mask:
        m=mask&-mask
        yield m.bit_length()-1
        mask^=m


def edges(adj):
    for i,mask in enumerate(adj):
        for j in bits(mask):
            if i<j:
                yield i,j


def peel(adj):
    # In a valid subgraph all active vertices have degree at least three.
    alive=(1<<len(adj))-1
    while True:
        keep=sum(1<<i for i in bits(alive) if (adj[i]&alive).bit_count() >=3)
        if keep==alive:
            return tuple(m&keep if keep>>i&1 else 0 for i,m in enumerate(adj))
        alive=keep


def survives(adj):
    # For every edge, remove both endpoints and strip edges touching
    # a vertex of degree one or two. H_P must fit in the remaining graph.
    n = len(adj)
    for a,b in edges(adj):
        other = ((1<<n)-1) ^ (1<<a) ^ (1<<b)
        cand = [m&other if other>>i&1 else 0 for i,m in enumerate(adj)]
        if sum(m.bit_count() for m in peel(cand)) < 18:
            return False
    return True


def complete_bipartite_44(adj):
    if len(adj) != 8 or adj[0].bit_count() != 4:
        return False
    right = adj[0]
    left = 255^right
    return all(m == (left if right>>i&1 else right) for i,m in enumerate(adj))


def verify():
    counts = []
    winners = 0
    for m in range(14,18):
        for n in range(8,2*m//3+1):
            tried = passed = 0
            for seq in degrees(2*m,n,n-1):
                for G in graphs(seq):
                    assert tuple(e.bit_count() for e in G) == seq
                    tried += 1
                    if survives(G):
                        assert m==16 and complete_bipartite_44(G)
                        passed += 1
            counts.append(tried)
            winners += passed
            print("Edges, vertices, tested, passed",m,n,tried,passed,flush=True)
    assert counts == [0,0,0,32,256,35,3350,2186,25,8075,16320,2117]
    assert winners == 1
    print("Graphs tested up to the stated reductions",sum(counts))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    verify()
