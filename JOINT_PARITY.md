# Simultaneous face parities for the 17 colours in Erdős 835

José Bernabeu Navarrete · 23 December 2026 · Partial result

Suppose the 16-sets of a 32-set $V$ are partitioned into 17 Steiner
systems $S(15,16,32)$. Call each 15-set $P$ a face, and let $x_a$
be the unique point completing it in colour $a$. The $x_a$ are
a bijection from the colours onto $V\setminus P$.

For each pair $a<b$ choose a skew-symmetric matrix $S^{ab}$ on $V$
with entries $\pm1$ off the diagonal. The choices can be unrelated.
Writing $s$ for its entries, define

$$
 m_{ab}(P)=\#\{z\in V\setminus(P\cup\{x_a,x_b\}):
                     s_{x_a x_b}s_{x_a z}s_{x_b z}=-1\}.
$$

**Theorem.** Suppose within each matrix the off-diagonal row products
are all equal. Then at least **11,315 faces** have
**at least three odd and at least three even** values among the
136 numbers $m_{ab}(P)$ on the same face. Each individual colour pair
has at least **27,008,525 faces of each parity**. The latter bound
requires just two disjoint systems and holds even without the row
product condition.

Replacing one matrix by its negative changes $m$ to $15-m$ for that
pair. Thus, for any fixed prescription of a parity per pair, at least
11,315 faces have between 3 and 133 disagreements with it. The faces
can depend on the prescription.

This includes the intrinsic signs of the systems without any
minimal-imbalance assumption. Indeed for any two colours, let $t_{xyz}$
count faces completing at $x,y$ in the given order and avoiding $z$.
By [the four-point identity](FOUR_POINTS.md) and
[the sign construction](ODD_FACES.md#5-intrinsic-signs-at-32-points),
the triangle sign above can be chosen positive for odd $t_{xyz}$ and
negative for even $t_{xyz}$. For fixed $x,y$ the sum of $t_{xyz}$
over the 30 free points is $15\cdot570285$, which is odd. Hence the
product of the 30 triangle signs is $-1$. Writing $r_i$ for the
product of off-diagonal entries in row $i$, the same product equals
$-r_xr_y$. This proves the required row product condition for every
pair of systems.

The theorem is a necessary condition. It leaves open the existence of
the partition. We give an analytic proof, with an arithmetic check
at the end.

## 1. A score for each block of an ordered pair

Let $N=\binom{32}{15}=565\,722\,720$, $B=N/16=35\,357\,670$ and
$M=\binom{32}{16}=17B$. Each colour has $B$ blocks. For the reversed
order use $S^{ba}=-S^{ab}$, so exchanging the two colours and their
completing points preserves the triangle sign.

Fix an ordered pair of systems $A,D$ and its matrix $S$. We first
score odd faces. For a block $X\in A$ put $Y=V\setminus X$ and

$$
 H=I-S,\qquad d(Y)=\sum_{i\in V}\prod_{z\in Y} H_{iz},\qquad
 p(u)=\frac{768u^2-u^4}{16384}.
$$

If $o(X)$ counts the odd faces in $X$, we will use **both** bounds

$$
 p(d(Y))\le \min\{o(X),9\},\qquad
             \sum_{X\in A}p(d(Y))\ge27\,008\,525.              \tag{1}
$$

The first follows from the [matching at a block](ODD_FACES.md).
Indeed each $x\in X$ is matched to the point $y\in Y$ completing
$X\setminus\{x\}$ in $D$. Repeated images would give two blocks of
$D$ sharing a face. Put $w_i=\prod_{z\in Y\setminus\{i\}}s_{iz}$.
The sign $(-1)^m$ of this face is $w_xw_y$, while
$d(Y)=\sum_{x\in X}w_x-\sum_{y\in Y}w_y$. Hence $|d(Y)|\le2o(X)$.
For $u\ge0$, $8192u-768u^2+u^4=u(u-16)^2(u+32)\ge0$.
Completing the square in $u^2$ gives $p(u)\le9$.

We now prove the sum bound. The complementary sets $Y$ also run over
$A$ by complement closure. For $C\subseteq V$ put
$T(C)=\sum_{Y\in A}(-1)^{|Y\cap C|}$. Replace $C$ by its complement
if necessary, so $h=|C|\le16$. Expansion of the sign product gives

$$
 T(C)=\sum_{i=0}^{\min(h,15)}
      (-2)^i\binom hi\frac{\binom{32-i}{16-i}}{17}
      +2^{16}\mathbf1_{C\in A}.                                \tag{2}
$$

Here each $i$-set with $i<16$ lies in exactly the indicated number
of blocks by counting faces. Write $C_J$ for the columns where the
product of the rows of $H$ indexed by $J$ is negative. Use the
smaller size of $C_J$ and its complement below.

For $M_j=\sum_{Y\in A}d(Y)^j$, the second moment calculation in
[the earlier note](ODD_FACES.md#3-at-most-six-exceptional-distances-per-row)
gives

$$
 M_2\ge32(B-6\cdot1\,140\,570-25\cdot21\,850)=894\,976\,000 .
$$

Indeed each row has at most six partners at smaller distance two.
To see this, conjugate $H$ by a diagonal sign matrix making that
row positive. After deleting its index the other rows form a
tournament, with the original distances equal to one plus indegree.
At most three vertices have indegree one and at most three have
outdegree one, by counting internal edges. Equation (2) gives the
two lower bounds used for the exceptional and remaining distances.

Expanding the fourth power by multiplicities of row indices gives

$$
 M_4=3008B+184(M_2-32B)+24\sum_{|J|=4}T(C_J).                 \tag{3}
$$

The constant counts four equal indices and two equal pairs. For each
unordered row pair the terms of types $3+1$ and $2+1+1$ contribute
$8+12\cdot30=368$ times its signed sum.

### Bounding the four-row terms

* At most 120 four-sets give a constant product. Write $R$ for the
  binary matrix indicating negative entries of $H$. Over the field
  of two elements, $R+R^{\mathsf T}$ has ones off the diagonal and
  zero diagonal. For the indicator row $v$ of any constant-product
  four-set, $vR$ is constant. Thus any two such indicators $v,w$
  satisfy $vw^{\mathsf T}=v(R+R^{\mathsf T})w^{\mathsf T}=0$.
  Distinct four-sets through one point therefore meet in exactly two
  points. Deleting the fixed point gives triples meeting pairwise
  in exactly one point. If they share a point there are at most 15,
  by disjointness of the remaining pairs. Otherwise each point of
  a fixed triple is in at most three triples, since a triple missing
  that point must meet all of them at distinct points. This gives
  at most seven triples in this case. Count incidences to get
  $32\cdot15/4=120$.
* At most 19,840 four-sets give smaller size four. Fix three rows
  and let $v$ be their entrywise product. Conjugate $H$ by the
  diagonal matrix with diagonal $v$. Each new row is, up to sign,
  its old row multiplied entrywise by $v$. Thus each candidate
  fourth row has 4 or 28 negatives. The corresponding tournament
  has at most nine vertices of indegree four and at most seven of
  outdegree three, since $\binom r2\le dr$ for $r$ vertices of
  indegree $d$ or of outdegree $d$. This gives
  $\binom{32}3(9+7)/4=19\,840$.

By (2) the respective upper bounds on $T$ are $B$, $117\,990$
and, for all other cases, $62\,438$. The last bound includes the
possible term $2^{16}$ at size 16. In (3) this gives

$$
 M_4\le184M_2+80\,158\,310\,400 .
$$

Indeed use at most $120B+19\,840\cdot117\,990+16\,000\cdot62\,438$
in the four-row sum. Substitution into $(768M_2-M_4)/16384$ proves
(1). The same proof with $-S$ scores even faces.

## 2. A graph shared by all colour pairs

Join disjoint faces $P,Q$. This graph has degree $\binom{17}2=136$.
If $x,y$ are the remaining points, $P+x$ and $P+y$ have two
different colours $a,b$. The complementary blocks $Q+y,Q+x$ have
the same respective colours. The two faces give the same parity for
this pair. Indeed $Q$ and $P$ split the 30 free points, and
$U(y,x,z)=-U(x,y,z)$ for the triangle sign $U$. The product over all
30 points is $-r_xr_y=-1$. Reversal on the 15 points of $P$
supplies another factor $-1$, so the two parity signs agree.

Mark each edge by this common parity. Each face sees all 136 colour
pairs once. A **mixed face** will mean one incident with at least
three edges of each mark. Let $q$ be their fraction. Give each
face its majority mark $f(P)$, breaking ties arbitrarily. Count
an error at an endpoint when its mark differs from the edge mark.
The total number of errors is at most $EN$, where

$$
                         E=2+66q .                             \tag{4}
$$

Every edge joining unlike face marks uses one error.

Each 16-set $X$ and its complement $Y$ give a complete bipartite
graph between their 16 faces on each side. Every edge occurs in
exactly two such graphs, corresponding to the two ways of pairing
its remaining points with its endpoints.

Call a block clean if neither it nor its complement contains a
mixed face. The fraction $b$ of other blocks is at most $32q$,
by counting the 17 blocks through each mixed face and their
complements. For a clean pair, both sides have the same majority
mark and at most two exceptions each. Indeed, if the counts of
one mark are $l,m$, the two rectangles of unlike marks require

$$
 l(16-m)\le2(l+16-m),\qquad m(16-l)\le2(m+16-l).
$$

Choose the mark with $l+m\le16$ and exchange sides to take $l\ge m$.
If $l\ge3$ then $16-m\ge8$ and $l(16-m)>2(l+16-m)$.
Assign the common majority mark $g(X)=g(Y)$ to this block pair.
On the other complementary pairs assign any common mark.

## 3. Comparing neighbouring blocks

Let $Z$ be the number of unordered adjacent 16-sets with different
$g$, divided by $N$. Adjacent blocks share a face. We will prove

$$
             9Z\le \frac{480E}{103}+\frac{16983}{2}b .          \tag{5}
$$

All counts below are unnormalised unless divided by $N$.

For a face $A$, let $h_A$ count its extensions to nonclean blocks,
and let $a_A,m_A$ count clean extensions agreeing and disagreeing
with $f(A)$ respectively. Their sum is 17 and
$\sum_A h_A=17bN$. Call $A$ exceptional if $m_A\ge3$. Then

$$
      \sum_{A\ {\rm exceptional}}a_A
      \le N\left(\frac{2E}{103}+\frac34\cdot17b\right).          \tag{6}
$$

To see this, write $a,m,h$ for the three counts in the order
$a_A,m_A,h_A$. We have $am\le2(a+m)$. Indeed for every pair of
clean extensions $A+x,A+y$ with different marks, the face outside
$A\cup\{x,y\}$ lies in both complementary blocks. It disagrees
with one of their majorities, and for each fixed extension these
faces are distinct as the other extension varies. If $a,m\ge3$,
then $(a-2)(m-2)\le4$ gives $a\le6$ and $a+m\le9$.
Thus $h\ge8$ and $a\le3h/4$.

Suppose $1\le a\le2$ and $m\ge3$. Each of the $m$ disagreeing
extensions has at least 14 faces in its complementary block
opposite to $f(A)$. A disjoint neighbour occurs at most twice,
so at least $7m$ neighbours have opposite marks. Since $A$ lies
in a clean block, at most two of these edges incur their error
at $A$. At least $7m-2\ge103-7h$ incur it at the other endpoint.
Calling that latter count $e_A$, we have
$a\le2e_A/103+3h/4$. Each such error can be charged only once.
Summing, with the case $a=0$ immediate, proves (6).

### Counting a change of block mark from both sides

There are $ZN$ comparisons of the form
$X=P+x,\ Y=P+y$ with $g(X)\ne g(Y)$, using unordered $\{x,y\}$.
At least $(Z-272b)N$ have both blocks clean, since the degree on
16-sets is 256 and $256M=272N$.

For each clean comparison and $i\in P$, put
$T=P\setminus\{i\}$, $A=T+x$, $D=T+y$. Retain the incidence if

* $f(A)=g(X)$ and $f(D)=g(Y)$,
* neither $A$ nor $D$ is exceptional.

At least 12 choices pass the first test. Of the at most four
minority faces across $X,Y$, one is already $P$. For the second
test, each agreeing clean extension of an exceptional face costs
at most $15\cdot16=240$ incidences. Given $A$ and $X=A+i$,
choose the point $x$ in $A$ and $y$ outside $X$. Consequently
the number $J$ retained satisfies

$$
 J\ge12(Z-272b)N-240\sum_{A\ {\rm exceptional}}a_A .            \tag{7}
$$

Now group them by $T,\{x,y\}$. In any nonempty group the fixed
faces $A,D$ have opposite marks. There are 16 candidate points
$i$ outside $T\cup\{x,y\}$. Since each of $A,D$ has at most two
disagreeing clean extensions, the number $d$ retained satisfies
$d\ge12-h_A-h_D$. For each retained $i$ the face

$$
 Q=V\setminus(T\cup\{i,x,y\})
$$

is adjacent to both $A$ and $D$. At least one of the two edges
incurs an error at some endpoint. As $i$ varies these $Q$ are
distinct and $A,D$ can pay for at most four choices between them.
Thus at least $d-4$ errors occur at the $Q$ endpoints.

For fixed $P,\{x,y\}$ the face $Q$ is fixed, lies in a clean
block, and all its neighbours $A,D$ used as $i$ runs through $P$
are distinct. Hence at most two such errors occur per comparison.
Summing over the groups gives

$$
 2ZN\ge\sum(d-4)\ge \frac23 J-\frac13\sum(h_A+h_D).
$$

In the last sum each face belongs to at most $15\cdot17=255$
groups, obtained by exchanging one point. Therefore
$J\le3ZN+(255/2)\cdot17bN$. Combining with (6) and (7) gives (5).

## 4. A spectral bound and the contradiction

Let $\alpha\le1/2$ be the fraction of blocks bearing the less
frequent mark under $g$. Complement symmetry implies

$$
                 Z\ge62\frac{17}{16}\alpha(1-\alpha).           \tag{8}
$$

Here is a short derivation. On the 16-sets let $U_j$ be the span
of the indicators $u_T(X)=\mathbf1_{T\subseteq X}$ for $|T|=j$.
These spaces are nested by summing over extensions, and $U_{16}$
is the whole space. The adjacency operator $K$ on blocks satisfies

$$
 Ku_T=((16-j)^2-j)u_T+(17-j)\sum_{i\in T}u_{T\setminus\{i\}} .
$$

Indeed a neighbouring block can contain $T$ only if $X$ misses
at most one point of $T$. Complementation acts by $(-1)^j$ modulo
$U_{j-1}$ by inclusion-exclusion. Both operators are symmetric, so
these scalars are the eigenvalues on $U_j\cap U_{j-1}^{\perp}$.
After centring the indicator of the rarer block mark, only positive
even $j$ remain. The largest corresponding adjacency eigenvalue is
194, giving a gap of $256-194=62$. Its Laplacian quadratic form
counts exactly the changes of mark, and its squared norm is
$M\alpha(1-\alpha)$. This proves (8).

Assume $q\le1/50000$. Then $b\le32/50000$ and $E\le2+66/50000$.
From (5) we have $Z<1.65$, so (8) implies $\alpha<0.026$.

Score the rarer **block** mark as the target parity in (1), negating
the matrices if the mark is even. Average the block scores over all
272 ordered colour pairs and all $B$ blocks of their first colour,
dividing each score by 16. The result is at least $27\,008\,525/N$.
Each block occurs 16 times. On the rarer blocks and on nonclean
blocks the contribution to this average is at most
$9(\alpha+b)/16$.

On every remaining complementary pair, let $l,m\le2$ be the counts
of faces bearing the target mark on the two sides. There are
$C=l(16-m)+m(16-l)$ edges between unlike marks. At most $lm$
edges have both endpoints marked with the target, and $14lm\le C$.
Every other edge marked with the target incurs at least one error.
Since the $C$ crossing edges each incur an error, the number of edges
marked with the target is at most $15/14$ times the number of errors
in this bipartite graph.

For clarity, each edge of this graph counts twice toward the face
incidences for the first colour of the complementary blocks, once
in each block. The second colour is determined by the other
completion. Across all such graphs every disjoint pair occurs twice.
Thus there are four incidences overall per edge of the disjointness
graph, consistent with $272N=4\cdot136N/2$. By (1) and (4),

$$
 \frac{27\,008\,525}{N}\le
 \frac9{16}(\alpha+b)+\frac{15}{14}\frac{2E}{136}
 <0.047<\frac{27\,008\,525}{N}.
$$

This contradiction gives $q>1/50000$, hence at least 11,315 mixed
faces. The proof does not assert that these bounds are sharp.

## Checks and scope

Run [verify_joint_parity.py](verify_joint_parity.py) with Python 3.10+
and assertions enabled. It verifies the numerical bounds with exact
arithmetic, checks the finite inequalities on local counts, enumerates
four-row products in two example matrices, and tests the complementary
face and moment identities on disjoint systems at $k=4,6$. It does
not construct or assume a known example at 16.

OpenAI GPT-6 (Codex) developed the argument, drafted this note and
ran the checks under José's direction. No independent human review,
formal verification or priority is claimed.
