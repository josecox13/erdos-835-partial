# Four-point parity and double transpositions in Erdős 835

**Partial result at k = 16.** Let $A,D$ be two disjoint systems
$S(15,16,32)$ on the same points. At least **52,080 of the 107,880**
products $\pi$ of two disjoint transpositions satisfy
$$
                 |A\cap\pi D|\equiv 6\pmod{12}.
$$
On each four-set either two or none of its three permutations give
residue 6. The others give residue zero. There is an exact formula
for the excess over the lower bound.

In the colouring sought in Erdős 835, all extensions of a fixed
15-set have distinct colours, so the colour classes would give
17 pairwise disjoint systems. The result above applies to each of
the 136 pairs. It requires no point symmetries.
For the earlier reductions see the [working report on 835](https://erdosproblemaday.com/report/835).

A further necessary condition concerns the parity of counts on triples
of points. It rules out a balanced sign table on all 32 points.
When every imbalance has absolute value one, the point signs for
each colour pair must come from a skew conference matrix. Such
matrices do exist. A conditional bound in Section 5 describes a
limitation of trying to realize the counts with actual faces.
The existence of a colouring remains open here.

## 1. Counting an intersection in two orders

For systems $A,E$ on the same 32 points, write $I(A,E)=|A\cap E|$.
Write $I_{xy}(A,E)$ for the number of common blocks through both
$x$ and $y$. Each system has $B=\binom{32}{16}/17=35{,}357{,}670$
blocks and $\lambda=B\cdot15/62$ of them through any two given points,
by counting 15-sets. Put $L=B/62=570285$.

We use the transposition identity from the companion submission
8n2wrv on the ternary obstruction. Here is a derivation to make the
count self-contained. For $\tau=(x\,y)$,
$$
             I(A,E)+I(A,\tau E)=2L+6I_{xy}(A,E).              \tag{1}
$$
Systems are closed under complementation. Indeed $17\mathbf1_A-1$
sums to zero over the extensions of any 15-set and hence of any
smaller set by summation. Inclusion-exclusion over subsets of a
16-set gives the same value at its complement since 16 is even.

Remove $x,y$ from the ground set. Let $A_2$ be the 14-sets extending
to $A$ by adjoining both. Each 13-set in the remaining 30 points
is in exactly one member of $A_2$. For a 15-set $P$ on these points,
let $b_A(P)$ count its 14-subsets in $A_2$. Completing the complement
of $P$ in the 30 points and then complementing the block gives
$$
       \mathbf1_A(P+x)+\mathbf1_A(P+y)=1-b_A(P),
$$
where $P+x$ denotes adjoining $x$. Define $E_2,b_E$ similarly.
Put $J=I_{xy}(A,E)$. The left side of (1) is
$4J+\sum_P(1-b_A(P))(1-b_E(P))$ by complement closure.
Here $\sum_P b_A(P)=\sum_P b_E(P)=16\lambda$, and
$$
          \sum_P b_A(P)b_E(P)=16J+\binom{30}{13}-14J.
$$
Equal members contribute $16J$. Distinct ones in the same $P$
meet in a 13-set and uniquely determine $P$. Each 13-set specifies
one member of each system, with $14J$ exceptions where these coincide.
This proves (1) since the constant term is $B-4\lambda=2L$,
as also follows by taking $E=A$.

For the disjoint pair $A,D$ define
$$
 \mathcal P_{xy}=\{P: |P|=15,\ x,y\notin P,\ P+x\in A,\ P+y\in D\}.
$$
Complementation on the 30 points interchanges $\mathcal P_{xy}$ and
$\mathcal P_{yx}$. The common blocks of $A,(x\,y)D$ are precisely
the two kinds $P+x$ and $P'+y$ with $P,P'$ in these respective
families. Hence (1) gives $|\mathcal P_{xy}|=L$.

For distinct $x,y,z,w$ let $m_{xy|zw}$ count $P\in\mathcal P_{xy}$
with $z,w$ either both in $P$ or both outside it. Then
$$
 I_{zw}(A,(x\,y)D)=m_{xy|zw}.
$$
Indeed the $P+x$ blocks count the first possibility and the $P'+y$
blocks count the second after complementation. Apply (1) again, now
with the swap $(z\,w)$ and $E=(x\,y)D$. Since $I(A,E)=2L$, we get
$$
 I(A,(x\,y)(z\,w)D)=6m_{xy|zw}=6m_{zw|xy}.                    \tag{2}
$$
The second equality uses commutativity. This symmetry compares
two different families of actual 15-sets.

## 2. Parity and the lower bound

Let $t_{xyz}$ count $P\in\mathcal P_{xy}$ avoiding $z$ and put
$F_{xyz}=2t_{xyz}-L$. Complementation gives $t_{xyz}+t_{yxz}=L$.
Also $t_{xyz}+t_{xzy}=L$. To see this, count faces $P$ avoiding
$x,y,z$ with $P+x\in A$. Of these, discard the ones completing in
$D$ outside the triple. They correspond bijectively to $D$-blocks
disjoint from the triple. For such a block $Q$, the 17-set $Q+x$
contains a unique $A$-block by complement closure, and this block
must include $x$ by disjointness. The remaining count is
$(B/2-2\lambda+\lambda_3)-\lambda_3=L$, where $\lambda_3$
counts blocks through three prescribed points. Thus $F$ is alternating.
For fixed $x,y$ the sum of $F_{xyz}$ over $z$ vanishes since each
$P$ avoids 15 of the remaining 30 points.

Counting the cases of equal membership modulo two gives
$$
 m_{xy|zw}\equiv L+t_{xyz}+t_{xyw}\pmod2.
$$
By (2) and cyclic invariance of $t$ this implies, for $i<j<l<r$,
$$
              t_{ijl}+t_{ijr}+t_{ilr}+t_{jlr}\equiv0\pmod2.   \tag{3}
$$
The sum of $m_{xy|zw},m_{xz|yw},m_{xw|yz}$ is even, because the
six $t$ terms pair up into three sums of $L$. This proves the
assertion about the three permutations on a four-set.

Fix an unordered pair $x,y$ in one order. Let $d_{xy}$ count the
$z$ with $t_{xyz}$ odd. Since $L$ is odd, $m_{xy|zw}$ is odd
precisely when $t_{xyz}$ and $t_{xyw}$ have the same parity. The
number of unordered choices of $z,w$ giving this is
$$
 \binom{d_{xy}}2+\binom{30-d_{xy}}2=210+(d_{xy}-15)^2.
$$
Each double transposition is counted twice. The exact number giving
residue 6 modulo 12 is therefore
$$
       52080+\tfrac12\sum_{x<y}(d_{xy}-15)^2,
       \qquad 52080=\tfrac12\binom{32}2\cdot210.                \tag{4}
$$
The total number is $3\binom{32}4=107880$. In particular at least
26,040 four-sets give two such permutations.

## 3. A balanced table that fails

On distinct integer labels set
$$
 \epsilon(i_1,\ldots,i_s)=
 (-1)^{\sum i_j+\#\{(j,l): j<l,\ i_j>i_l\}}.
$$
Consider $F_{xyz}=\epsilon(x,y,z)$ or its negative on points 0
through 31. It is alternating and sums to zero over $z$ for fixed
$x,y$. In fact after factoring out the fixed sign the alternating
sum omits $x,y$ and reverses signs strictly between them, leaving
the full alternating sum unchanged.

But (3) requires the product of the four $F$'s on the increasing
triples of a four-set to be $+1$ when all $F$'s are signs. Indeed
$t=(L+F)/2$ takes consecutive values for opposite signs. The product
in this example is $(-1)^{i+j+l+r}$. Thus $2\cdot16\binom{16}3=17920$
four-sets fail. At least 1,120 unordered triple parities must change
in any repair, even allowing larger imbalances. A fixed triple lies
in at most 16 of the failing four-sets, since the parity of the
fourth point is prescribed.

## 4. What replaces the signs

Suppose $|F_{xyz}|=1$ throughout for one pair of systems. Choose
a point $o$. Let $S$ have zero diagonal, $s_{oi}=1$, $s_{io}=-1$
for $i\ne o$, and $s_{ij}=F_{oij}$ for other distinct points.
By (3),
$$
                  F_{xyz}=s_{xy}s_{xz}s_{yz}.                  \tag{5}
$$
Indeed the product condition on four triples is unchanged by
reordering the four points, since an adjacent swap changes two signs.
Apply it to $o,x,y,z$. The zero sums over $z$ now give
$SS^{\mathsf T}=31I$. Thus $S$ is a skew conference matrix.
Conversely any such matrix gives signs satisfying (3) and balance.

For a concrete matrix use $o=31$ and take $s_{ij}=+1$ on the
other points if $j-i$ is a nonzero square modulo 31, and $-1$
for other nonzero differences. This is the usual quadratic residue
construction. Skewness and the row inner products can be checked
directly by the short code below. These are consistent numbers.
They give $d_{xy}=15$ for every pair and hence equality in (4)
at the level of signs. Existence of the corresponding sets of faces
does not follow.

## 5. A restriction on actual faces for a particular choice of signs

Assume a full colouring, with colours numbered 0 through 16, has
$$
       F_{ab}(x,y,z)=\epsilon(a,b)s_{xy}s_{xz}s_{yz}
$$
for a single skew conference matrix $S$. Here $F_{ab}$ uses systems
$a,b$ in that order. This factorization across colours is an extra
hypothesis. It is not a consequence of (5).

Fix any 15-set $P$. Let $R$ be its 17-point complement and let
$x_a$ be the point completing $P$ in colour $a$. The $x_a$ run
over $R$ exactly once. For $a<b$ put $Q=R\setminus\{x_a,x_b\}$.
Let $m$ count points $z$ of $Q$ with $F_{ab}(x_a,x_b,z)=-1$.
Then **at least 25 of the 136 pairs have odd $m$ at every $P$**.
In particular a prescription requiring $m$ to be 6 or 8 everywhere
cannot realize this numerical table.

To prove this put $\beta_x=\prod_{z\in R\setminus\{x\}}s_{xz}$.
Taking the product of the 15 signs gives
$$
 (-1)^m=-(-1)^{a+b}\beta_{x_a}\beta_{x_b}s_{x_a x_b}=H_{ab}
 \quad(a<b).
$$
The minus sign uses $s_{xy}s_{yx}=-1$. Extend $H$ by skew symmetry
with zero diagonal. It is a principal submatrix of $-S$ after
permuting labels and changing matching row and column signs.
Consequently $|u^{\mathsf T}Hv|\le\sqrt{31}\,\|u\|\|v\|$.

Here is an integer certificate for the bound. Use the four vectors
$u,v,w,z$ in the code below. Their squared norms are 83009, 83602,
83009, 83602. Hence $7u^{\mathsf T}Hv+w^{\mathsf T}Hz$ is at most
$8\lfloor\sqrt{31\cdot83009\cdot83602}\rfloor=3710576$.
The coefficient of $H_{ij}$ for $i<j$ is
$7(u_i v_j-u_j v_i)+w_i z_j-w_j z_i$.
The 136 coefficients sum to 6585756 and their maximum is 59895.
With at most 24 negative entries above the diagonal, the expression
would be at least $6585756-48\cdot59895=3710796$, a contradiction.

## Reproduction

The following Python code checks the example matrix and the
arithmetic of the certificate. No search is needed.

~~~python
from itertools import combinations
from math import comb, isqrt
squares = {i*i % 31 for i in range(1, 31)}
def s(i, j):
    if i == j:
        return 0
    if 31 in (i, j):
        return 1 if i == 31 else -1
    return 1 if (j-i) % 31 in squares else -1
for i in range(32):
    for j in range(32):
        assert s(i,j) == -s(j,i)
        assert sum(s(i,t)*s(j,t) for t in range(32)) == 31*(i == j)
assert min(comb(d,2)+comb(30-d,2) for d in range(31)) == 210
assert comb(32,2)*210//2 == 52080
def odd(i,j,k,l):
    return int(s(i,k)*s(j,k) == s(i,l)*s(j,l))
hits = [odd(i,j,k,l)+odd(i,k,j,l)+odd(i,l,j,k)
        for i,j,k,l in combinations(range(32),4)]
assert hits.count(0) == 9920 and hits.count(2) == 26040
u = [9,27,44,60,73,84,92,97,99,97,92,84,73,60,44,27,9]
v = [-99,-95,-89,-79,-67,-52,-36,-18,0,18,36,52,67,79,89,95,99]
w = [-27,-73,-97,-92,-60,-9,44,84,99,84,44,-9,-60,-92,-97,-73,-27]
z = [95,67,18,-36,-79,-99,-89,-52,0,52,89,99,79,36,-18,-67,-95]
assert [sum(x*x for x in a) for a in (u,v,w,z)] == [83009,83602]*2
c = [7*(u[i]*v[j]-u[j]*v[i])+w[i]*z[j]-w[j]*z[i]
     for i,j in combinations(range(17),2)]
assert sum(c)-48*max(c) == 3710796
assert 8*isqrt(31*83009*83602) == 3710576
~~~

No assertion of priority is made for the identities, the matrix
construction or the norm argument. In particular the matrix example
only witnesses consistency of the indicated sign constraints.
