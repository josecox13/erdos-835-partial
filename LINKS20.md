# Marked Steiner quadruple systems on 20 points and the next extension

José Bernabeu Navarrete · 21 December 2026 · Partial results for Erdős 835

## Scope and theorem

[Erdős 835](https://erdosproblemaday.com/problem/835) asks whether, for
some integer k>2, the k-subsets of a 2k-set admit k+1 colours with every
(k+1)-set displaying all colours on its k-subsets. Two blocks differing
by one exchange must have different colours. The k+1 extensions of
every (k−1)-set then have all colours, giving a partition into Steiner
systems S(k−1,k,2k). Here S(t,t+1,v) means every t-set occurs in exactly
one block of size t+1 on v points.

At k=16, choose s≥3 colours and suppose their exchange graph has a
nontrivial component cut. Mark one side blue, the other red. Each
15-set inherits a single mark because its selected extensions form a
clique. Fixing 12 points and deleting them from the blocks through them
leaves s disjoint S(3,4,20), called quadruple systems. Each triple has
a mark, and all four triples of every selected quadruple agree in mark.
Fixing 11 points instead gives the analogous S(4,5,21) problem.

On 20 points, the link at a point x marks each edge yz by the triple
xyz. Consider the following two nonconstant link types, with arbitrary
relabelling and interchange of marks allowed separately in each link.

* A: one mark gives the complete four-partite graph with parts of size
  four, plus three isolated vertices.
* B: one mark gives a 3 by 5 grid with adjacency when **both** coordinates
  differ, plus four isolated vertices. Equivalently, on the 15 active
  vertices the cyclic differences are ±1, ±2, ±4, ±7 by reduction
  modulo 3 and 5.

These are the two local witnesses in [the earlier note](CONNECTIVITY.md).
We prescribe the marks, not the particular decompositions in the old files.

**Theorem.** Suppose the marks are nonconstant, the s≥3 quadruple systems
are pairwise disjoint, the four triples in each of their blocks share
a mark, and every point link is constant, A or B. Then
s=3. The ground set splits into five groups of size four and, up to a
global interchange of marks, blue triples are exactly the triples from
three distinct groups. Conversely this pattern is attainable with three
systems. On 21 points there is no nonconstant marking of the 4-sets
constant on each selected 5-block of s≥3 disjoint S(4,5,21) with all
two-point links constant, A or B.

The conclusion concerns a restricted class of cuts. It neither forces a
cut to exist nor exhausts the possible link types. Disjoint quadruple
systems themselves are classical, see [Etzion and Hartman](https://etzion.net.technion.ac.il/files/2016/02/P16.pdf).
Our claims concern the marks and the simultaneous link restrictions.

## 1. Propagation and the grid obstruction

Call a pair mixed when its 18 completing points give both marks. The
mixed-pair graph has degree 16 at type A points, 15 at type B points
and zero at constant links. Across a mixed pair the split is 12:6 for
A and 8:10 for B. Hence its endpoints have the same type and agree
which mark represents the displayed graph. Two nontrivial components
would need at least 32 points. There is at least one mixed pair by
connectivity of triples under single exchanges. Call the common displayed
mark blue. Nonmixed pairs are red, since at a nonconstant endpoint
they correspond to an isolated vertex, and any constant point sees a
nonconstant one.

In B, each blue edge in a link has exactly three common blue neighbours.
For a blue triple, the three systems require three distinct completions.
Thus whenever three faces of a four-set are blue, the fourth is blue:
the three faces share a vertex, and in its link every triangle must be
used. This already rules out s>3 in B.

Fix a mixed pair xy and let T be its eight blue completions. For a point
z outside T and distinct from x,y, count the t in T with xzt blue.
In the grid at x the count is 6 for the four points in the row of y
other than y, 4 for the two in its column other than y, and 0 for the
four isolates. The corresponding sets of t obtained at x and y are
disjoint since xyz is red and three blue faces would force it blue.
Hence the four count-six points at x are precisely the four isolates
at y. No constant point is possible, since it would be isolated in both.

Pairs not mixed, together with equality, now define an equivalence
relation: two points with a common nonmixed neighbour cannot be a mixed
pair. There are four classes of five, and the rows at x are the other
three classes. For two points from distinct classes there is exactly
one red completion in each other class, given by the same column.
Choose a red triple on three classes in this way. In the fourth class
at most three points give a red triple with any of its pairs. Any other
point produces three blue faces with a red fourth, a contradiction.

Without quadruple systems the grids do fit. Take points (i,j) with
i in {0,1,2,3} and j in the field of five elements. Mark a triple blue
when it uses three first coordinates and is noncollinear in the affine
plane. At x use the other first coordinates as rows and the five slopes
from x as columns. This gives B at every point.

## 2. Type A and the possible active sets

Let v be the number of points with nonconstant link, so 17≤v≤20.
Two such points x,w not mixed with each other have a common mixed
neighbour y by their degrees. In the link at y they lie in the same part.
More generally this holds at every common mixed neighbour. If z is mixed
with x but not w, choose a point t mixed with both x and w such that
xzt is blue. This is possible since xz has 12 blue completions and w
has just three nonmixed partners. In the link at t, x and w lie in
the same part, giving wzt blue, impossible. Thus x,w have identical
mixed neighbourhoods.

The active points therefore split into classes of size v−16, with exactly
the cross-class pairs mixed. Each part of a link on its active neighbours
is a union of classes. Thus v−16 divides four, leaving v=17,18,20.
On the classes, declare the line through two classes to consist of the
first and the classes in the link part of the second seen from the first.
This is well-defined: replacing a representative by a classmate preserves
every blue triple by the same-part property in the link of another point.
For three distinct classes, a triple is red exactly when the third class
lies on the line through the first two. Any two classes on a line give
that same line: for a pair including the defining first class this is
the part partition, and changing the first class to any other on the
line preserves the line through those two by symmetry of red triples.

At v=17 this gives lines of five on 17 points with each pair on one line,
impossible since 17·16/(5·4) is not integral. At v=20 we obtain precisely
the claimed partition and marking. It remains to rule out v=18.

## 3. Excluding 18 active points

There are nine groups of two on twelve lines of three groups, each pair
of groups on exactly one line. Write p,q for the inactive points. For
a fixed line take its six points together with p,q, a set W of size eight.
In one selected system retain the blocks inside W except blocks consisting
of p,q and a whole group. Every triple in W meeting two distinct active
groups is covered inside W: it is red, and a fourth point in a group
off the line would give a blue face. None of the omitted blocks is needed
for these triples.

For each group {i,i'} the four exceptional triples inside {p,q,i,i'}
are therefore either all covered by retained blocks or all uncovered.
Indeed at each pair consisting of one of p,q and one of i,i' there are
six possible triples inside W, four already covered, and each retained
block through the pair covers two. This equates the two remaining
coverage indicators at each of the four pairs.

Call a group participating on this line when those four triples are
covered. Then pqi is covered with a member of a different group of that
line, which must also participate. Moreover the block through pqi fixes
the line uniquely, so a group participates on at most one line. At most
four lines have any participation per system.

Two systems therefore share a line with no participation in either.
For each system add the three omitted-pattern blocks formally to the
retained blocks, obtaining an S(3,4,8). Such a system is complement-closed:
for a block indicator centred by subtracting 1/5 the sums through all
proper subsets of a 4-set vanish by the design equations. Inclusion-exclusion
then gives the same value at its complement. Hence the complements of
the three added blocks were retained in both systems. This contradicts
disjointness.

## 4. Sharpness in 20 points

Write A,B for distinct groups of four in the five-group pattern. Every
red block has group multiplicities 4, 3+1 or 2+2, and every blue block
has four distinct groups, by inspecting its triples. Across four systems
let X count blocks with three points of A and one of B and Y those with
two of each. Counting the 24 triples of pattern AAB per system gives
3X+2Y=96. Since Y≤36, X≥8. Summing over the four choices of B gives
at least 32 blocks using three points of A, whereas only 16 triples
inside A are available counting the four systems. So s≤3.

Here is a direct construction for s=3, implemented in verify20.py.
Index groups by residues modulo five and points within each group by
two-bit labels 0,1,2,3. Write XOR for bitwise addition. Use rounds
r=0,1,2, each round constructing one system.

**Red blocks.** Include group r itself. Pair the four other groups by
reflection i+j=2r modulo five. For paired groups A,B include each triple
of A with the point of B carrying the omitted label and conversely.
Include also both copies of each two-label subset together as a 2+2
block. A triple with labels x,y in A and z in B uses the latter rule if
z is x or y, otherwise it uses the omitted-label rule.

For each unpaired pair i,j, set p=(i+j)/2 modulo five, represented by
0 through 4. The three perfect matchings within a group are indexed by
the nonzero XOR of the endpoints. Use every 2+2 block for which the
second XOR is the first shifted cyclically on (1,2,3) by r−p modulo
three if p<3, or by r otherwise, ordering groups by index. This pairs
matchings bijectively and covers every two-group triple exactly once.
Across rounds, the shifts for each group pair are distinct, with the
zero shift reserved for the reflection round when one exists. The 3+1
and single-group blocks also do not repeat.

**Blue blocks.** For each i, number the four other groups 0 through 3
in increasing order. For distinct l,m other than i, let L_i(l,m)
be the binary linear form with mask the XOR of their numbers, evaluated
by binary dot product. For fixed i,l the three choices of m give the
three nonzero linear forms, whose sum is zero.

In the respective rounds take the step sets {1,2}, {4,2}, {1,3}
modulo five. Let β(l,m) indicate that m−l belongs to the step set.
Each row has two ones and β(l,m)+β(m,l)=1.
For a four-group transversal omitting l, include it exactly when, for
each m different from l, the following holds modulo two:

    sum over i outside {l,m} of L_i(l,m)(label in group i) = β(l,m).

For a triple missing l,m exactly one of those groups can be the omitted
group by the common left side and opposite right sides. With l chosen
as omitted, the three remaining equations on the new label in m have
a unique solution. Their forms are the three nonzero ones and their
consistency follows by summing all four equations, each label contributing
zero and the row having even weight. Since the three rounds have different
rows for every l, no blue block repeats. This finishes the construction.

## 5. The 21-point obstruction

Suppose a nonconstant marking as in the theorem exists. There is a
nonconstant point link by adjacency of 4-sets. The 20-point result
makes every two-point link through that point nonconstant of type A.
Hence all point links are nonconstant and the 20-point result applies
to each. Their orientations agree since the common link distinguishes
the displayed mark by degree 12.

A triple is pure, meaning all its completions have one mark, exactly
when in the link of one of its points the other two are in the same
group. In a link at x choose y,z together and t in a different group.
Then xyz is pure, while xyt and xzt are mixed. In the link at y this
places x,z together and t apart, so yzt is mixed. In the link at t,
x,y,z are consequently in three different groups. Thus xyzt is red
at x and blue at t, impossible.

For a nontrivial component cut with s≥3 at k=16 some 21-point restriction is
nonconstant: take adjacent differently marked 15-sets and fix any 11
of their 14 common points. It follows that at least one of the original
19-point links must be nonconstant of a type other than A or B.

## 6. Scope of the experiments

Run python verify20.py and python verify_connected20.py with assertions
enabled. No packages are needed. The first checks all 1,140 triples
in each round and disjointness of all 855 blocks. The second checks a
separate example using connected20.json: three disjoint systems with
all three two-colour exchange graphs connected, still connected in each
of their 20 point links. This shows why disjointness alone cannot force
a local cut. It is not a full colouring.

The construction in Section 4 need not reproduce the individual triangle
partitions of link19.json. In a separate experiment fixing those partitions
at point 19, fixed_link20.py found each blue layer separately feasible,
all red layers jointly feasible, and reported UNSAT for the three blue
layers together in the prescribed five-group pattern. This last solver
report is not an independently certified impossibility claim and is not
used above. See RESEARCH.md for further experiments and limitations.
