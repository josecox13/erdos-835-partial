# Connectivity of unions of Steiner systems in the middle layer

José Bernabeu Navarrete · 21 December 2026 · Partial result for Erdős 835

## Results

Let k be even, k ≥ 16. Take s pairwise disjoint Steiner systems
S(k−1,k,2k) on one ground set V. Each is a family of k-sets, called
blocks, with precisely one block through every (k−1)-set. On the union
of the s families join blocks differing by one exchange.

**Theorem.** This graph is connected whenever s ≥ 9k/20.
At k=16 it is connected already for s ≥ 6.

[Erdős 835](https://erdosproblemaday.com/problem/835) asks whether for
some k > 2 one can colour all k-sets of a 2k-set with k+1 colours so
that each (k+1)-set contains all colours on its k-subsets. This is proper
colouring for the adjacency above. All k+1 extensions of any (k−1)-set
are then differently coloured, giving the systems in the theorem.
Thus in a hypothetical 17-colouring for k=16, any six colour classes
induce a connected graph. The proof does not assume a full colouring
or any symmetry. It leaves existence open.

## 1. From components to a binary labelling

Suppose the graph is disconnected. Mark one component red and all others
blue. These two marks are distinct from the original s colours.
Every (k−1)-set, called a face, has a well-defined mark because its s
extensions in our families form a clique. Both marks occur.

Every block and its complement belong to the same component. Indeed,
choose its colour and a second colour. On just this component put weight
+1 on blocks of the first colour and −1 on blocks of the second, with
zero elsewhere. The sum through each face vanishes. Summing over faces
through any prescribed set of size j<k counts every containing block
k−j times, so the sum there vanishes too. Inclusion-exclusion over a
k-set Z gives weight at its complement equal to (−1)^k times its weight.

Let g(Z) count blue faces inside any k-set Z. The number of blue blocks
Y counted with multiplicity binom(|Z ∩ Y|,k−1) sums to s g(Z), by
counting faces first. Complementing both sets preserves intersection
size and the set of blue blocks is complement-closed. Therefore

    g(Z) = g(V minus Z).                                           (1)

Call a (k−2)-set R mixed if the faces through it have both marks. Such
an R exists by connectivity of the graph of all faces under exchanges.
On H=V minus R, each selected colour gives a perfect matching of pairs
xy for which R ∪ {x,y} is a block of that colour. Each pair stays within
one mark of the partition given by R ∪ {x}. Consequently both sides at a
mixed R are even and have size at least s+1. This alone rules out s>k/2.

Hereafter assume s≤k/2. For x and z on opposite sides, both marks occur
at least s−1 times among the k−2 faces

    (R minus {j}) ∪ {x,z},    j in R.                             (2)

Indeed z has s distinct matching partners w on its side. The complement
of R ∪ {z,w} is a block of the same mark, so H minus {x,z,w} is a face
of that mark in H minus {x,z}. The same holds for x. Now apply (1) to
R ∪ {x,z}, which has two more faces, one of each mark.

## 2. A local count on k+3 points

Fix a (k−3)-set Q and mark each edge xy on V minus Q by the face
Q ∪ {x,y}. Each selected colour partitions the edges into triangles
from its blocks through Q. These triangles are monochromatic in the
marks and no triangle repeats across colours. Every edge thus has at
least s common neighbours in its own mark.

Only nonconstant links matter. A mixed vertex v is one seeing both
marks, corresponding to a mixed R=Q ∪ {v}. The other vertices are pure.
All pure vertices have a common mark, since any two share an edge.
**Locally** call that mark red, choosing either orientation if there are
no pure vertices. Write u for the number of pure vertices, m=k+3−u for
the number of mixed vertices. For a mixed vertex write b for its blue
degree, r for its red degree, h=r−u=m−1−b for its red degree within
the mixed vertices. Sums in this section are over mixed vertices.

In the red triangle partition given by any single colour, the um edges
between pure and mixed vertices occur two at a time, consuming um/2
distinct internal edges. There are binom(u,2) + (sum h)/2 available.
Hence

    sum h ≥ u(m−u+1).                                             (3)

A second bound is

    sum bh ≤ sum [ b(b−1−s) + h(h−1−max(0,s−u)) ].                 (4)

Within the mixed vertices, count for each oriented edge vw the neighbours
of v joined to v in the edge's mark but joined to w in the other mark.
Each nonmonochromatic triangle contributes twice, exactly as in sum bh
by counting its vertices incident to both marks. A blue edge has at
least s common blue neighbours here and a red one at least max(0,s−u)
common red neighbours. This proves (4).

## 3. Six colours at k=16

It suffices to prove the result for exactly six. Adding a further class
attaches every new block via a face. Each mixed vertex has degrees 8
and 10 by parity and the lower bound seven. In each nonconstant link
take 9≤m≤19 and 0≤j≤m vertices of blue degree 10, the other m−j of
blue degree 8. The only possibility satisfying (3), (4) and h≥0 is
(m,j)=(9,0). Here is the full finite test, also in check_connectivity.py.

    for m in range(9,20):
        u = 19-m
        for j in range(m+1):
            b = [10]*j + [8]*(m-j)
            h = [m-1-x for x in b]
            if min(h)<0 or sum(h)<u*(m-u+1): continue
            if sum(x*z for x,z in zip(b,h)) > sum(
                x*(x-7)+z*(z-1-max(0,6-u)) for x,z in zip(b,h)): continue
            print(m,j)

Thus each nonconstant link consists of a blue clique on nine mixed
vertices, all remaining edges red in the local orientation. Fix a mixed
R and choose x,z on its sides of size 10 and 8 respectively. For every
j in R the link Q=R minus {j} has j mixed, so x is pure in that link.
The edge xz always has the mark of R ∪ {x}, irrespective of local naming.
This contradicts (2).

## 4. General bound by summing incidences

Assume 9k/20 ≤ s ≤ k/2. Write c=(k+2)/2, D=k−2s and τ=D/(k−2).
Then D≤k/10, τ≤0.115. At each mixed vertex put δ=c−b, so r=c+δ
and |δ|≤D/2≤0.1c. The sign of δ depends on the local orientation.

Consider the br edges between blue and red neighbours of v. Each blue
neighbour sends at most D blue edges across, since its blue degree is
at most k+1−s and it needs v and at least s common blue neighbours
with v. Each mixed red neighbour similarly sends at most D red edges
across. Hence h(b−D)≤bD, and

    h/c ≤ 9/35

by b≥0.9c and D≤0.2c. Put y=(m−1−c)/c, so h/c=y+δ/c.
Thus y≤9/35+0.1<0.36. Write F=sum max(δ,0), G=sum max(−δ,0)
within this link.

If y<0 all δ are positive. Otherwise set a=1/c. Substituting
m=c(1+y)+1 and u=c(1−y) into (3) gives

    (F−G)/(mc) ≥ (1−y)(2y+2a)/(1+y+a) − y
               > l(y) = y(1−3y)/(1+y).

The strict difference is 2a(1−y)/((1+y+a)(1+y)). Thus
2y(1−y)/(1+y)=y+l(y)<9/35. The left side increases up to
sqrt(2)−1 and is 4/15 at y=0.2, so y<0.2. In all cases F>0.
For y=0 we have G=0. For y>0, put z=min(y,0.1).
Since −δ/c≤y, the counts of positive and negative terms give

    F/(0.1c) + G/(zc) ≤ m,
    G/F ≤ (1−10l(y))/(1+l(y)/z).

For 0<y≤0.1 the latter expression is (1−9y+30y²)/(2−2y),
decreasing from 1/2 and below 0.42 at 0.05. On [0.1,0.2], concavity
gives l(y)≥0.06. Thus the following bounds hold.

| Range | Upper bound on G/F | Upper bound on h/r when δ>0 |
|---|---:|---:|
| y≤0.05 | 0.50 | 0.15/1.1 |
| 0.05<y≤0.1 | 0.42 | 0.20/1.1 |
| 0.1<y<0.2 | 0.25 | 0.30/1.1 |

The last column uses h/r=(y+δ/c)/(1+δ/c). In each row direct
substitution with τ≤0.115 gives the strict local inequality

    F−G > τ(F+G) + 2 sum max(δ,0) h/r.                            (5)

Now sum over incidences (Q,v), equivalently (R,j) with R mixed and j in
R. For fixed R the absolute value t=|δ| is constant. If t>0, consider
all pairs x,z from opposite sides, calling the mark on the larger side
the majority mark. By (2), summing over j the fraction of these pairs
giving a majority mark in (2) gives at most k−2−(s−1).
When δ>0 the majority mark is locally red, and at least 1−h/r of the
pairs give it, since the pure neighbours on that side force it.
Consequently

    sum_{j:δ>0} (1−h/r) ≤ k−2−(s−1).

Multiplying by 2t and subtracting (k−2)t gives

    sum_j δ ≤ τ sum_j |δ| + 2 sum_j max(δ,0) h/r.

This also holds for t=0. Summing over mixed R contradicts the sum of
(5), since at least one mixed R exists. This proves the theorem.

## 5. What the local argument leaves open

The supplied link19.json is a counterexample to the claim that a single
nonconstant link is impossible for three colours at k=16. On 19 vertices,
mark an edge blue when both ends are among 0 through 15 and their residues
modulo 4 differ. The remaining edges are red. The file lists three disjoint
triangle decompositions of the complete graph, each respecting both marks.
At each mixed vertex exactly half the cross edges are blue. This is a
local example only. It does not glue links together or supply a colouring
of the middle layer.

Run python check_connectivity.py for a standard-library verification.
The optional search_link.py uses python-sat to search for such examples.
The numeric checks supplement the proof. See RESEARCH.md for provenance
and related experiments.
## 6. The four-part example cannot occur throughout a cut

Here is a further obstruction directly at s=3, k=16. In any nontrivial
component cut as in Section 1, **at least one nonconstant link must differ
from the four-part example**, even allowing arbitrary vertex relabelling
and interchange of marks. Here the type specifies just the marked edges,
not the particular triangle partitions.

Assume the contrary. Choose a mixed 14-set R and a face F through R with
the mark occurring 12 times there. Call this mark blue globally. For any
j in R the link on Q=R minus {j} has j mixed, so the complete four-partite
graph in that link must be blue (degree 12 versus 6). The edge for F
is blue, so both its endpoints are mixed with the same blue majority.
Thus every 14-subset of F is mixed with blue majority. This propagates
to every blue face adjacent to F by one exchange and hence throughout
its connected component P of blue faces.

For any 13-set Q contained in a member of P, its link in P is exactly
the complete four-partite graph with parts of size four and three isolated
vertices. Indeed all blue edges in that link are joined by chains of
edges sharing endpoints, giving paths in P.

### A basis exchange argument

P is the set of bases of a rank-15 matroid. To see the exchange axiom,
take a shortest path of faces from A to B in P. Two successive exchanges
must act on four different elements, since otherwise the path shortens.
Omitting the common 13-set, the steps have the form

    ab → cb → cd.

We can make the deletion of b occur first. At least one of ac, ad
is an edge, since c and d belong to different parts and a is not isolated.
Either available intermediate face works. The modified path remains
shortest. Thus any deletion can be moved earlier as long as its element
was present. An element inserted and later deleted would let us move
its deletion to immediately after its insertion, contradicting shortest
length. Consequently every inserted element belongs to B. For each
element of A minus B, advance its deletion to the first step, obtaining
the required exchange with an element of B minus A.

### Flat sizes give a contradiction

We use standard matroid facts. A flat contains all elements in its
closure. Above a flat X, the rank-one extensions in the lattice of flats
partition the elements outside X after removing X from each extension.
Indeed an element e outside X determines the unique such extension
cl(X ∪ {e}). The partition restricts to any larger flat containing X.
Equivalently, contract X, calling the resulting parallel classes points,
weighted by their cardinalities. Lines and planes are flats two and three
ranks above X, with weight equal to their size minus |X|. Two points
determine a unique line, and three noncollinear points a unique plane.

All rank-14 flats have size 20, because any independent 14-set extends
to a basis in exactly 12 ways. All rank-13 flats have size 16, because
the 16 nonisolated vertices in its basis link are exactly the elements
outside the closure of an independent 13-set.

* For a rank-12 flat of size x, the partition inside a rank-14 flat
  gives 16−x dividing 20−x. Thus x is 12, 14 or 15. If x=15, contraction
  leaves 17 points of weight one and lines of size five, impossible
  since 17·16/(5·4) is not integral.
* Suppose x=12 occurs. Take a rank-11 flat inside that flat, necessarily
  of size 11. After contracting it the point weights are 1 or 3, lines
  have weight 5 and planes weight 9. In a plane through the specified
  weight-one point there are exactly two lines through that point,
  each containing weight four outside it. Choose one other point from
  each line. Their joining line avoids the original point and can meet
  each of the two lines only once. Since the two lines cover the plane,
  the joining line has just two points of odd weights, impossible.
* Now all rank-12 flats have size 14. For a rank-11 flat of size y,
  14−y divides 16−y, so y is 12 or 13. At y=13 contraction gives 19
  points of weight one, lines of size three and planes of size seven.
  There are 57 lines, seven per plane. The count of planes by
  noncollinear triples would be (binom(19,3)−57)/(binom(7,3)−7)
  = 912/28, not integral.
* Thus rank-11 flats all have size 12. Rank-10 flats have size 10 or
  11. Contracting one of size 11 gives a plane of five unit points
  with lines of size three, impossible by pair counting. So all have
  size 10. Every rank-9 flat therefore has size nine, and contracting
  one again gives a plane of five unit points with lines of size three.

This contradiction proves the assertion. It does not show that even a
single four-part link is forbidden. A second verified local example,
link19_alt.json, has four pure vertices and on the other 15 vertices
uses the cyclic differences ±1, ±2, ±4, ±7 for blue edges. It has three
disjoint triangle decompositions respecting the marks. The blue graph
has degree eight and is not complete multipartite (0 is nonadjacent to
3 and 5, which are adjacent). The exchange argument above therefore
cannot simply be applied to that graph.
