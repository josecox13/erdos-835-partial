"""Direct construction and verification for LINKS20.md. Python 3.9+, no dependencies."""
from collections import Counter
from itertools import combinations as choose, product
from math import comb

groups=range(5)
points=range(20)
def red(round_id):
    # In a round the fixed group is round_id. Other groups pair by reflection.
    r=round_id
    yield tuple(range(4*r,4*r+4))
    for i,j in choose(groups,2):
        def a(x):return 4*i+x
        def b(x):return 4*j+x
        paired=(3*(i+j))%5 # inverse of 2 modulo five
        if paired==r:
            for x in range(4):
                yield tuple(a(y) for y in range(4) if y!=x)+(b(x),)
                yield (a(x),)+tuple(b(y) for y in range(4) if y!=x)
            for x,y in choose(range(4),2):
                yield a(x),a(y),b(x),b(y)
        else:
            shift=(r-paired)%3 if paired<3 else r
            for x,y in choose(range(4),2):
                for z,w in choose(range(4),2):
                    if (z^w)==1+((x^y)-1+shift)%3:
                        yield a(x),a(y),b(z),b(w)

def form(i,l,m,x):
    order=[j for j in groups if j!=i]
    mask=order.index(l)^order.index(m)
    return bin(x&mask).count('1')%2

def blue(r):
    steps=({1,2},{4,2},{1,3})[r]
    for l in groups:
        rest=[i for i in groups if i!=l]
        for xs in product(range(4),repeat=4):
            if all(sum(form(i,l,m,x) for i,x in zip(rest,xs) if i!=m)%2
                   ==int((m-l)%5 in steps) for m in rest):
                yield tuple(4*i+x for i,x in zip(rest,xs))

def check_sqs():
    seen=set()
    target=Counter(choose(points,3))
    for r in range(3):
        R=list(red(r))
        B=list(blue(r))
        blocks=R+B
        assert len(blocks)==285
        assert all(tuple(sorted(set(x)))==x for x in blocks)
        assert not seen.intersection(blocks)
        seen.update(blocks)
        assert Counter(t for x in blocks for t in choose(x,3))==target
        for X,expected in [(R,False),(B,True)]:
            for x in X:
                assert all((len({i//4 for i in t})==3)==expected for t in choose(x,3))
        print("system",r,"red",len(R),"blue",len(B))
    assert len(seen)==855

def check_grid():
    diffs={1,2,4,7,8,11,13,14}
    for i,j in choose(range(15),2):
        assert ((i-j)%15 in diffs)==(i%3!=j%3 and i%5!=j%5)
    def mark(t):
        (a,x),(b,y),(c,z)=map(lambda v:divmod(v,5),t)
        return len({a,b,c})==3 and ((b-a)*(z-x)-(c-a)*(y-x))%5!=0
    for v in points:
        a,x=divmod(v,5)
        def label(u):
            b,y=divmod(u,5)
            if a!=b:return (b,(y-x)*pow(b-a,-1,5)%5)
        others=set(points)-{v}
        assert len({label(u) for u in others if label(u)!=None})==15
        for u,w in choose(others,2):
            A,B=label(u),label(w)
            assert mark((v,u,w))==(A!=None and B!=None and A[0]!=B[0] and A[1]!=B[1])
    print("20 grid links verified, marks only")

def arithmetic():
    assert 17*16%(5*4)
    assert comb(9,2)//3==12 and 2*(9//2)<12
    assert (comb(8,3)//4)==14
    assert (5*4)*comb(4,3)==80
    print("arithmetic checks passed")

if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions")
    check_sqs()
    check_grid()
    arithmetic()

