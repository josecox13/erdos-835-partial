# A sharp gap for simultaneous changes to joint block counts

José Bernabeu Navarrete · 24 December 2026 · Partial results for Erdős 835

Work over $\mathbb F_5$ on a 32-set $V$. A **split** is an unordered
pair $P,Q$ of disjoint two-sets. There are 107,880 splits. Each
function $e_{P,Q}$ has as inputs the 14-sets $X$ outside $P\cup Q$.
The two block candidates are $X\cup P$ and $X\cup Q$.

Suppose that a change $e$ to the joint weights preserves the first
moments in the matching equations and respects complementation.
Explicitly we assume

$$
 \sum_{x\notin X\cup P\cup\{c\}} e_{P,\{c,x\}}(X)=0,\qquad
 e_{P,Q}(X)=e_{P,Q}(V\setminus(P\cup Q\cup X)).                  \tag{1}
$$

The row equation holds for each disjoint $X,P,\{c\}$.

**Theorem.** The number of splits with a nonzero change is either
**zero, exactly 72, or at least 81**. Both 72 and 81 occur, even
if all avoidance sums through four further points must be preserved.

The same alternatives hold for the number of splits with a change
of [difference order](BINARY_PAIRS.md#1-difference-notation-and-the-matching-equation)
at least $d$, for **each** $1\le d\le14$. The examples for both
endpoints have order fourteen on every changed split.

**Equality at 72.** There are disjoint four-sets $A,B$ such that
the active splits are exactly the pairs of disjoint edges of the
complete bipartite graph between $A$ and $B$. Each of 36 four-sets
supports two active splits. Their values are negatives of each
other, modulo terms below the chosen order when a threshold is used.

The [application to binary systems](SHARED_CORRECTIONS.md) includes
a restriction on actual Steiner systems. The examples here are
changes of modular weights. We make no claim that either is a
difference of two binary systems.

## 1. Transporting functions between splits

For a fixed $P,c$ put $T_j=e_{P,\{c,j\}}$. The variable $j$ runs
over the other 29 points. For a permutation $\sigma$, write
$\sigma T$ for the function on the relabelled domain with value
$T(\sigma^{-1}X)$ at $X$. All sums below bring the terms to
the same domain.

For every $j$,

$$
                  2T_j+\sum_{x\ne j}(j\,x)T_x=0.               \tag{2}
$$

Indeed for $X$ outside $P,\{c,j\}$ put
$Y=V\setminus(P\cup\{c,j\}\cup X)$. Add the two row equations (1)
at $X$ and $Y$. The terms with $j$ both equal $T_j(X)$. For
$x\in Y$ the contribution is $T_x(X)$. For $x\in X$ it is
$T_x(Y)=T_x((j\,x)X)$ by the complement law for $T_x$.
This proves (2).

The proof only needs (2). It works in any quotient by a subspace
of the input functions preserved under relabelling, with the
corresponding subspace used on every domain. In particular take
the quotient by all functions with zero $d$-fold differences.
Call a split active if its class is nonzero. For this choice it
means that its order is at least $d$. For unrestricted support
use the original function spaces.

One useful fact survives passage to the quotient. A function
alternating under all permutations of three input points is zero.
Indeed the alternating sum operator is identically zero on functions
of subsets, since each subset treats at least two of the three
points alike. On an alternating class the operator acts by six,
which is invertible in the field.

## 2. At least nine partners for every active pair

For a fixed $P$ form the graph $H_P$ whose edges are pairs $Q$ for
which $P,Q$ is active. Ignore isolated vertices. Every vertex $c$
has at least three neighbours. One nonzero $T_j$ is impossible
by (2), and two give after transport the equations $2u+v=0$ and
$u+2v=0$, with determinant three.

If $c$ has exactly three neighbours $a,b,d$, then

$$
                     T_b=-(a\,b)T_a,\qquad (b\,d)T_a=-T_a,      \tag{3}
$$

and similarly under permutations of their names. To prove this
take $U=T_a$, $W=(a\,b)T_b$, $Z=(a\,d)T_d$ and $s=(b\,d)$.
Equations (2) at the three points become

$$
                 2U+W+Z=0,\quad U+2W+sZ=0,\quad U+sW+2Z=0.
$$

On the plus eigenspace of $s$ the matrix is invertible, with
eigenvalues $4,1,1$. On the minus eigenspace the solution is
$W=Z=-U$. This gives (3).

Two consequences exclude small graphs.

* Three vertices of degree three cannot form a triangle. Follow
  its edges $ij,ik,jk,ij$ in that order. Formula (3) gives three
  minus signs and the permutation $(i\,k)(i\,j)(j\,k)$, which
  fixes every input point outside $\{i,j\}$. This would negate
  the nonzero class at $ij$.
* Two adjacent vertices of degree three cannot have exactly one
  common neighbour. Their edge value would be negated by swapping
  that neighbour with either of two distinct other neighbours.
  This makes it alternating on three input points, hence zero.

A graph on four active vertices would be complete and violate
the triangle test. On five vertices at least eight edges are
needed. At eight the graph is a complete graph missing two
disjoint edges. Two adjacent degree-three vertices then have
just one common neighbour. On six or more vertices the degree
bound alone gives nine edges. Thus every nonempty $H_P$ has at
least nine edges.

## 3. The graph of all pairs

Let $G$ have as edges all $P$ with $H_P$ nonempty. Use only its
$n$ nonisolated vertices and let $m$ be its edge count. By symmetry
of a split, $H_P$ is a subgraph of $G$ with the two endpoints of
$P$ deleted. Each active vertex of $G$ occurs in some $H_P$ and
therefore has degree at least three in $G$.

If $N$ is the number of active splits, then

$$
           2N=\sum_{P\in G}|E(H_P)|\ge9m.
$$

For any edge $uv$ in $G$ we have

$$
         d_u+d_v\le m-8,\qquad
         m-d_u-d_v+1\ \text{edges remain after deleting }u,v.   \tag{4}
$$

Here $d_u$ is the degree in $G$. At least nine of the remaining
edges must be usable in a graph of minimum degree three. In
particular any vertex left with degree one or two must lose all
its edges before obtaining such a graph. No vertex initially
outside the deleted edge loses all of its neighbours just from
the deletion, since its original degree was at least three.

If $m\ge18$ then $N\ge81$. Suppose $0<m\le17$. We show that
necessarily $G=K_{4,4}$. The average of $d_u+d_v$ over the edges
is $\sum_v d_v^2/m\ge4m/n$. Thus (4) and the minimum degree give

$$
                      14\le m\le17,\qquad 8\le n\le11.
$$

We give the short case analysis explicitly. The
[graph verifier](verify_split_graphs.py) also checks the conclusion
independently by vertex deletion.

### Eight vertices

The average bound gives $m\ge16$. At $m=16$ equality forces a
four-regular graph. After deleting any edge's endpoints, exactly
nine edges remain. Each remaining vertex must have degree three,
so the original endpoints have no common neighbour. A triangle-free
four-regular graph on eight vertices is $K_{4,4}$, as the four
neighbours of any vertex form an independent set and must all
join the other four. Every remaining edge after deletion is used,
so $N=16\cdot9/2=72$.

At $m=17$ the maximum degree is at most six by (4). A vertex of
degree six has six degree-three neighbours, which leaves too little
total degree for the required sum 34. There must therefore be at
least two vertices of degree five. Each has a neighbour of degree
four, since five neighbours of degree three would again give a
total below 34. Delete the ends of a degree-five to degree-four
edge. All six remaining vertices must have degree three as before.
Another degree-five vertex must have been adjacent to both deleted
ends, contradicting (4) for the two degree-five vertices.

### Nine vertices

An edge of degree sum $m-8$ would leave exactly nine edges covering
seven still nonisolated vertices, too few for minimum degree three.
Thus $d_u+d_v\le m-9$. For $m\le15$ this contradicts the average
bound. For $m=16$ there would be five degree-four vertices that
can join only the four degree-three vertices, exceeding their
total capacity.

For $m=17$ the maximum degree is five. If there are $t$ degree-three
vertices, the number of degree-five vertices is $t-2$. Each vertex
of degree five can join only those of degree three. If any exists,
$t\ge5$ and $5(t-2)\le3t$, forcing $t=5$. All degree-three vertices
would be saturated by those of degree five, leaving the last vertex
of degree four with no possible neighbours.

The remaining case has seven degree-four vertices and two of degree
three. There are at least eleven edges joining degree-four vertices.
Deleting the ends of any such edge leaves ten edges on seven
nonisolated vertices. At most one further edge can be discarded,
and at least one vertex must be isolated. That vertex had degree
three originally and was adjacent to both ends of the deleted edge.
The two degree-three vertices can account for at most six such
edges, a contradiction.

### Ten vertices

An edge of degree sum $m-8$ is again impossible. Consider one
of sum $m-9$. It leaves ten edges on eight nonisolated vertices.
At least two of these vertices must be isolated to obtain $H_P$
and at most one edge can be discarded. Thus two vertices form an
isolated edge after deletion. Originally they had degree three and
formed a complete four-set with the deleted endpoints.

Neither endpoint can have a further neighbour outside the four-set.
Otherwise delete that endpoint and the further neighbour instead.
The two degree-three vertices each retain two neighbours. At
least three distinct edges incident with them must be discarded.
This is impossible if the endpoint has degree at least four, since
at most $17-4-3+1=11$ edges remain and nine are needed. Hence the
four-set is a component, and both endpoints had degree three.

For $m=15$ this would make every component a complete four-set,
impossible on ten vertices. For $m=16$ the degree sum along every
edge would be at most six, also impossible. For $m=17$ it would be
at most seven. There must be four vertices of degree four and six
of degree three, with no two of degree four adjacent. There is
just one edge joining two degree-three vertices. Delete a degree-four
vertex and one of its neighbours. Its other three neighbours now have
degree at most two and must lose all their remaining edges. Originally
they had degree three and there was at most one edge among the four
neighbours. Thus at least five distinct edges must be discarded
after deletion, whereas only two can be spared.

### Eleven vertices

Here $m=17$ and only one vertex $a$ has degree four. Delete $a$
and a neighbour. Its other three neighbours have degree at most
two and must lose all remaining edges. The number of distinct
edges incident to them after deletion is six minus the number of
edges originally among the four neighbours of $a$. Since only two
edges can be discarded, at least four must join these neighbours.
There are exactly four, exhausting their degrees. This gives
a five-vertex component with eight edges, and a cubic graph on
six other vertices.

Deleting the ends of an edge of the cubic graph leaves only four
edges on its other four vertices. They cannot support a nonempty
graph of minimum degree three. The first component supplies only
eight edges, too few. This completes the case analysis.

### Cancellation at equality

In $K_{4,4}$ each $H_P$ is $K_{3,3}$, so (3) permits changing one
endpoint of a split to another unused point on its side, introducing
a minus sign and transporting by that swap. For $a,c$ on one side,
$b,d$ on the other and a spare point $k$ on the latter, follow

$$
             ab|cd,\quad ak|cd,\quad ak|cb,\quad ad|cb .
$$

The three swaps compose to $(b\,d)$, fixing the whole input domain
of the original split. Hence the two active values at this four-set
are negatives of one another.

## 4. Two explicit changes preserving the residues

For an ordered pair $i,j$ write $D_{ij}(X)=\mathbf1_{i\in X}-
\mathbf1_{j\in X}$. The following changes use products of fourteen
differences with all endpoints distinct in the 28-point input
domain. Such a product is complement invariant. Its signed sum
on the same matching is $2^{14}$, nonzero modulo five. Summing
over $X$ avoiding at most four specified points gives zero by
cancellation on a free pair. In particular every eight-point
residue is unchanged.

**72 active splits.** Choose two ordered groups $A,B$ of four
points and fix a matching of the remaining 24. Let $F$ be the
product of the twelve corresponding differences. For
$P=\{a,b\},Q=\{c,d\}$ with $a,c\in A$ and $b,d\in B$, let $i,j$
and $k,l$ be the two unused points of $A$ and $B$ respectively.
Use the value

$$
     \operatorname{sgn}_A(a,c,i,j)\operatorname{sgn}_B(b,d,k,l)
                    D_{ij}(X)D_{kl}(X)F(X).
$$

The signs refer to the chosen orders. Reordering an unused pair
changes two signs, and interchanging $P,Q$ changes both group signs.
Use zero on all other splits. There are $2\binom42^2=72$ active
splits.

**81 active splits.** Take four disjoint ordered triples and a
matching of the remaining twenty points. Choose one point $a_j$
from each triple, form the pairs $\{a_1,a_2\},\{a_3,a_4\}$, and
in triple $j$ name the unused two points $b_j,c_j$. Multiply

$$
          \prod_{j=1}^4\operatorname{sgn}_j(a_j,b_j,c_j)
                               D_{b_j c_j}(X)
$$

by the ten differences from the matching. Use zero elsewhere.
There are $3^4=81$ choices.

In either example, in a nonempty row of (1) the missing partner
ranges over three possible points of one group. For a nonzero term
exactly one of those three points must be in $X$, since the missing
partner must be outside $X$ and the remaining difference must be
nonzero. The two possible partners give opposite signs. This proves
all row equations. Section 3 rules out every support size from 73 through 80.

## Reproduction and status

Use Python 3.10+ and the standard library with assertions enabled.

    python -B verify_split_gap.py
    python -B verify_split_graphs.py

The [local checks](verify_split_gap.py) test the small matrices,
both changes and all their affected rows after factoring out the
common external differences. The [graph search](verify_split_graphs.py)
orders vertices by degree, generates degree sequences with the
stated bounds and chooses neighbours in vertex order. Among vertices
still to be processed, those with equal degrees and identical earlier
neighbours are interchangeable, so a prefix of each class suffices.
Some isomorphic graphs can still occur more than once. For every edge
the program deletes its endpoints and repeatedly strips vertices of
remaining degree below three. At least nine edges must survive.
Of 32,396 candidate graphs tested, only $K_{4,4}$ passes.
The proof above is independent of the enumeration.

OpenAI GPT-6 (Codex) developed the proof, implemented the checks
and ran them under José Bernabeu Navarrete's direction. No independent
review, Lean formalisation or priority claim is asserted.
