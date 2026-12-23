# Mixed signs and a covering problem on 30 points

José Bernabeu Navarrete · Erdős 835 · 23 December 2026

This note separates three tests for numerical data at $k=16$.
There are tables passing the three-colour count equations and a
covering test at **all 496 pairs of points** which still fail to
assign the colours simultaneously on one face. We classify the
covers by four balanced cuts and give an explicit larger example.

The restriction to six or eight negative signs below is an **extra
condition** on a proposed construction. The [two-system theorem](ODD_FACES.md)
now rules it out in general. The local tests here explain how far
one can get while ignoring parts of the incidence structure. The
covering classification itself is independent of Steiner systems.

## 1. Numerical data and a lift to triples of colours

In a partition of the 16-sets on $V=\{0,\ldots,31\}$ into 17 systems
$S(15,16,32)$, every 15-set $P$ has completions $P+x_a$ of each
colour $a=0,\ldots,16$. The $x_a$ give a bijection onto $V\setminus P$.
For distinct colours and distinct points put

$$
 t_{ab}(x,y,z)=\#\{P:x_a=x,\ x_b=y,\ z\notin P\},\quad
 L=570285,\quad F_{ab}=2t_{ab}-L.
$$

By [the four-point calculation](FOUR_POINTS.md), before excluding
$z$ the count is $L$. The array $F$ is skew in $a,b$, alternating in
$x,y,z$ and sums to zero over $z$. It also sums to zero over $b$.
Indeed summing $t_{ab}$ over $b\ne a$ just counts blocks of $a$
through $x$ avoiding $y,z$. This is independent of the labels by
the design property, so the sum of $F_{ab}$ is constant and hence
zero by alternation.

Consider the minimal case in which every $F_{ab}$ is a sign.
For each colour pair separately, it then has the form

$$
 U(x,y,z)=s_{xy}s_{xz}s_{yz},\qquad S=-S^{\mathsf T},\quad
 SS^{\mathsf T}=31I,
$$

where off-diagonal entries are signs. We allow different matrices
at different colour pairs. Such point signs satisfy the four-point
parity identity.

**Numerical extension.** Every sign array with the two symmetries
and the two zero sums above admits integer entries $B_{abc}(x,y,z)$
with values 19,009 or 19,010, invariant under simultaneous
permutation of the three slots, satisfying

$$
 \sum_{c\ne a,b} B_{abc}(x,y,z)=t_{ab}(x,y,z),\qquad
 \sum_{z\ne x,y} B_{abc}(x,y,z)=L .
$$

These are necessary margins for counting faces with the three
specified completions. To prove the assertion, fix a balanced
alternating point sign $U_*$, for example $F_{01}$. Define $H$
alternating separately on colours and points by

$$
 H_{ab,16}=F_{ab}\quad(a,b<16),\qquad
 H_{abc}=(-1)^{a+b+c+\operatorname{inv}(a,b,c)}U_*
 \quad(a,b,c<16),
$$

where $\operatorname{inv}$ counts inversions. For two colours below
16, the sum on the other colours below 16 vanishes. Indeed after
omitting $a,b$ the inversion factor flips signs strictly between
them, giving alternating signs on the remaining 14 entries.
For $a<16$, summing $H_{a,16,c}$ gives
$-\sum_{c\ne a,16}F_{ac}=F_{a,16}$. Thus $\sum_c H_{abc}=F_{ab}$.
The point sum vanishes. Put $M=L/15=38019$ and $B=(M+H)/2$.
This proves both margins, with total over ordered colour triples
$17\cdot16\cdot15M/2=\binom{29}{15}$ for fixed points.

## 2. Balanced cuts

Fix $x,y$ and put $W=V\setminus\{x,y\}$. Every $Q\subset W$ of
size 15 corresponds to a face $P=W\setminus Q$. Write $a,b$ for
its colours completing at $x,y$ respectively. The profile of
interest requires

$$
              m=\#\{z\in Q:F_{ab}(x,y,z)<0\}\in\{6,8\}.       \tag{1}
$$

The signs for any colour pair cut $W$ into two 15-sets, up to
reversing sides. Some orientation permits (1) exactly when $Q$
meets one side in 6, 7, 8 or 9 points. Call this **covering** $Q$.
For (1) to hold everywhere, the cuts offered by all 136 pairs
must cover every $Q$ at each $x,y$.

**Exhaustive classification.** The minimum numbers missed by
one, two and three arbitrary balanced cuts are respectively
22,199,020, 2,753,016 and 254,270 out of 155,117,520 sets. Exactly
two covers by four cuts exist up to permuting points and cuts and
reversing individual sides. Encode each point by the four bits of
its side memberships, with the first cut in the low bit. Here are
the multiplicities in order from 0 to 15.

~~~text
A   0 0 0 3 4 0 4 4 4 4 0 4 3 0 0 0
B   0 0 0 4 3 1 4 3 4 3 0 4 4 0 0 0
~~~

**Exhaustion algorithm.** Start with $(15,15)$. Given a histogram
$t$, split each atom by a side occupancy $v$ satisfying
$0\le v_i\le t_i$ and $\sum v_i=15$. The new histogram is
$(t-v,v)$. Retain the lexicographically least histogram in each
orbit under bit permutations and bit flips. This loses no possible
extension since each representative permits every split. Including
repetitions gives 8 two-cut and 159 three-cut types. For a test set
of occupancy $u$, its multiplicity is $\prod_i\binom{t_i}{u_i}$.
Sum these weights over missed occupancies. The unique minimizing
triple has histogram $(0,5,5,5,5,5,5,0)$.

To try a fourth side of occupancy $v$, it suffices to check whether
some $u$ missed by the first three has $\sum_i|u_i-v_i|\le10$.
The largest attainable intersection is
$\sum_i\min(u_i,v_i)=15-\frac12\sum_i|u_i-v_i|$. Intersection
at most five is equivalent to at least ten on complementing
the missed set. Thus the absence of such a witness is necessary
and sufficient. Of 993,328 refinements, 18 survive, six in A
and twelve in B. The [cut verifier](verify_sign_cuts.py) also checks
the two covers directly by summing over four-cut occupancies.

## 3. Colour degrees forced by a four-cut cover

Suppose there are exactly four distinct cuts at $x,y$, and impose
(1) on every $Q$ there. Choose row signs $v_1,\ldots,v_4$ for the
four cuts. In the complete graph on the 17 colours, put edge
$\{a,b\}$ in class $i$ and orient it from $a$ to $b$ when
$F_{ab}(x,y,\cdot)=v_i$. Every class has equal indegree and
outdegree at each colour. Indeed the four rows are linearly
independent, as their Gram determinants are 196,608 and 250,880
in A and B. Apply the zero sum over $b$.

For each $i$ there are two adjacent 15-sets such that **both sets
and every one-exchange neighbour of either are covered only by
class $i$**. To verify this from the histograms, choose the unique
$j$ with $|v_i\cdot v_j|=2$. Take the positive side of $v_j$.
The absolute row sums on it are 1 for $i$, 15 for $j$ and at least
7 for the others, by halving the absolute inner products with $v_j$.
Exchange two points whose codes differ only at bit $j$, which exist
in both histograms. Only the sum for $j$ changes, to 13. One further
exchange changes any sum by at most two, and coverage is equivalent
to an absolute sum at most three.

Let $Q$ be such a centre, with colours $\alpha,\beta$ on $Q+x,Q+y$.
By complement closure this is the same unordered colour pair as the
one assigned at $P=W\setminus Q$. For each $q\in Q$ consider the
16 sets $Q'$ of size 15 in $W$ containing $Q\setminus\{q\}$.
All use class $i$. The colours on $Q'+x$ run through all except
$d_q$, the colour on $(Q\setminus\{q\})\cup\{x,y\}$. The same
holds for $Q'+y$. This follows by completing the corresponding
14-set together with $x$ or $y$. As $q$ varies, the $d_q$ are all
colours except $\alpha,\beta$, since the 16-subsets of
$Q\cup\{x,y\}$ have distinct colours. Thus no colour is isolated
in class $i$, and every degree is at least two by balance.

**With one more condition**, every class is 4-regular, with two
edges in and two out at every colour. Suppose adjacent $Q'$ always
have different unordered pairs. Then the 16 edges for fixed $q$
form a simple 2-regular graph on the colours other than $d_q$.
A degree-two vertex in the entire class would need both of its
neighbours in $\{\alpha,\beta\}$, since either other neighbour
could be omitted by a choice of $q$. The second adjacent centre
has a different unordered pair, a contradiction. All four degrees
are therefore at least four and sum to 16 at each vertex.

The extra condition follows, for example, if distinct sets assigned
the same **ordered** pair always intersect in at least two points.
Equal ordered pairs on adjacent sets already violate the Steiner
condition. Reversed pairs on adjacent sets give, on complementing
one set in $W$, equal ordered pairs on sets intersecting in one point.

## 4. A table with 51 point patterns

Use the matrix with $s_{31,i}=1$ for $i<31$ and $s_{ij}=+1$ for
distinct $i,j<31$ exactly when $j-i$ is a square modulo 31.
The [matrix check](verify_four_points.py) verifies the row products.
All patterns below are relabellings of its triangle sign $U$.
Distinctness is on the fixed labels, up to global reversal.

For $r=0,\ldots,15$ let $U_r$ use the permutation taking $x$ to
$x$ exclusive-or bit $\lfloor x/8\rfloor$ of $r$, counting bits
from zero. Write $e_r=(-1)^{\text{number of set bits in }r}$.
Every triple misses one group of eight, so
$\sum_r e_r U_r=0$ by pairing terms. Put

$$
 F_{01}=U_0,\qquad
 F_{0,r+1}=e_rU_r,\qquad F_{1,r+1}=-e_rU_r\quad(1\le r\le15).
$$

For the remaining colours subtract one from their labels, obtaining
the nonzero four-bit vectors. The 35 triples $a<b<c$ with
$a\mathbin{\mathrm{xor}}b=c$ partition the edges into triangles.
For each such triangle choose a new relabelling of $U$ and assign
it cyclically on $a\to b\to c\to a$, restoring the colour labels.
Use negatives on reverse edges throughout. Each triangle cancels
at every vertex, and the first 16 patterns cancel as above.

For reproducibility use lexicographic triangle order and start with
seed 835. For each triangle start a fresh identity permutation on
$0,\ldots,31$. For $i=31,\ldots,1$ update the seed to
$48271$ times its value modulo $2147483647$, and swap positions $i$
and the seed modulo $i+1$. Carry the seed between triangles.

The [mixed-sign verifier](verify_mixed_signs.py) checks that the 51
patterns are distinct up to sign and that the lift in Section 1
works. The 35 triangle patterns alone cover every 15-set at every
point pair. Counting all 51 patterns, the distribution is

| Distinct cuts at a point pair | 43 | 45 | 47 | 48 | 49 | 51 |
|---|---:|---:|---:|---:|---:|---:|
| Number of point pairs | 6 | 4 | 52 | 4 | 136 | 294 |

For this test one need only consider misses of the first cut, up to
complementation. From its positive side remove $e\le5$ points and
add $e$ from the other side. For each removal the verifier keeps
the set of all possible additions as a bit vector, removing those
covered by each subsequent cut. All vectors become empty.

## 5. Failure at a specified face

Take $R=\{0,\ldots,16\}$ and $P=V\setminus R$. Any actual completion
must assign distinct $x_a\in R$ to the 17 colours. Ask how many
colours can be placed with **all pairs among them** satisfying a
given rule on $m$ in (1), using $Q=R\setminus\{x_a,x_b\}$.

Two smaller comparison tables use histograms A and B at $x=0,y=1$.
Assign codes in increasing order to the points $2,\ldots,31$.
For each bit, fix 0 and 1 and map the points in order to the
largest unused label of the required sign $U(0,1,\cdot)$, taking
bit one as positive. Assign pattern $\lceil d/2\rceil$ to
$a\to a+d$ modulo 17 for $1\le d\le8$ and negatives on reverse
edges. These tables have the required balance and lift. Their
four-cut cover is asserted only at the specified pair.

| Table | Maximum with even $m$ | Maximum with $m\in\{6,8\}$ |
|---|---:|---:|
| 51 patterns | 11 | 9 |
| Four patterns A | 10 | 8 |
| Four patterns B | 10 | 8 |

In the first table every bijection therefore has at least six odd
pairs and at least eight pairs outside $\{6,8\}$. Removing one
endpoint of each failing pair leaves a compatible subset. These
are lower bounds on the number of failures.

**Exhaustive check.** Form the graph on 289 vertices $(a,x)$.
Two vertices are adjacent exactly when both entries differ and
the pair satisfies the rule. A compatible placement is a clique.
At each search node partition the candidates greedily into
independent sets. The union of the first $j$ sets admits at most
$j$ further clique vertices. Visit vertices in reverse order,
intersecting with their neighbours on inclusion and deleting each
after its branch. Discard a prefix if its bound cannot improve
the best witness. The verifier checks the witnesses directly.

A shorter check for failure alone counts compatible injections on
colours $0,\ldots,r-1$ for $r=0,\ldots,9$, requiring even $m$.
For the 51-pattern table the counts are
$1,17,136,514,1069,984,370,56,1,0$. Thus the obstruction already
appears when just nine specified colours need to agree at this face.

## Reproduction

Run the following with Python 3.10+ and assertions enabled.

~~~text
python -B verify_sign_cuts.py
python -B verify_mixed_signs.py
~~~

OpenAI GPT-6 (Codex) developed the arguments, drafted the note and
ran the checks under José's direction. No independent human
verification or priority is claimed.
