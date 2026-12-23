# A ternary obstruction for three disjoint Steiner systems in Erdős 835

**Partial result.** Let $k>2$. If three pairwise disjoint Steiner systems
$S(k-1,k,2k)$ exist on the same points, then
$$
3\mid B,\qquad B=\binom{2k}{k}/(k+1).
$$
Consequently any solution of Erdős 835 must have a digit 2 in the
base-three expansion of $k$. This excludes, for example, $k=28,30,36,40$
although $k+1$ is prime in each case. No symmetry is assumed.

There is also a restriction at $k=16$. If two systems on the same 32
points exist, their intersection has size divisible by six, even when
one is a relabelling of the other. The argument leaves $k=16$ and
the existence question open.

## Setting and prior work

Put $p=k+1$ and $N=\binom{2k}{k}$. In the required colouring, extensions
of a fixed $(k-1)$-set have distinct colours, as any two lie in a common
$(k+1)$-set. Thus each colour is a system in which every $(k-1)$-set
lies in exactly one block. It has $B=N/p$ blocks by counting incidences.
The partition would give $p$ pairwise disjoint systems.

The primality of $p$ is the obstruction of
[Ma and Tang](https://github.com/QuanyuTang/erdos-problem-835/blob/main/On_Problem_835.pdf).
Indeed if $p$ is composite, take a prime divisor $q<p$. Counting through
a fixed $(k-q)$-set in one system gives $\binom{k+q}{q-1}/q$ blocks.
The numerator is 1 modulo $q$ by expanding the factors $k+2$ through
$k+q$ over $(q-1)!$. This is impossible. Hence $k$ is even and $p$ is
coprime to 3. See also the [earlier report](https://erdosproblemaday.com/report/835)
for background and the exclusions up to 15.

The proposed additional step is a restriction on several systems
via an exact intersection count and an alternating sum. No priority
claim is made for the underlying identities or the digit calculation.

## 1. An exact identity for a transposition

Let $A,D$ be any two systems, allowing equality. Write $I(A,D)$ for
the number of common blocks and $I_{xy}(A,D)$ for the number of these
containing both $x,y$. For $\tau=(x\,y)$ we claim
$$
 I(A,D)+I(A,\tau D)=\frac{B}{2k-1}+6I_{xy}(A,D).                 \tag{1}
$$

Every system is closed under complementation. To see this, set
$f=p\mathbf1_A-1$ on the $k$-sets. The sum of $f$ over all extensions
of each $(k-1)$-set vanishes. The same holds for any smaller set by
summing and dividing by the positive multiplicity. For a $k$-set $X$,
inclusion-exclusion over its subsets gives
$f(X^c)=(-1)^k f(X)=f(X)$.

Let $W$ be the remaining $2k-2$ points. Let $A_2$ consist of the
$(k-2)$-sets in $W$ which, with $x,y$ added, are blocks of $A$.
Every $(k-3)$-set of $W$ lies in exactly one member of $A_2$.
Write $\lambda=|A_2|=B(k-1)/(2(2k-1))$, by counting pairs in blocks.
Use the same notation for $D$, and put $J=|A_2\cap D_2|=I_{xy}(A,D)$.

For each $(k-1)$-set $U$ in $W$ put
$$
 h_A(U)=\mathbf1_A(U+x)+\mathbf1_A(U+y),\qquad
 b_A(U)=|\{R\in A_2:R\subset U\}|.
$$
Here $U+x$ means adjoining $x$. We have $h_A(U)=1-b_A(U)$.
Indeed complete $W\setminus U$ in $A$ and complement the block.
The possibilities are $U+x$, $U+y$, or a block through both points
obtained by removing one element of $U$ and adding $x,y$.

In the left side of (1), blocks with both or neither of $x,y$
contribute $4J$ by complement closure. The other contribution is
$\sum_U h_A(U)h_D(U)$. Now $\sum_U b_A(U)=k\lambda$ and likewise
for $D$. Also
$$
 \sum_U b_A(U)b_D(U)
 = kJ+\binom{2k-2}{k-3}-(k-2)J.
$$
Equal members of $A_2,D_2$ give $kJ$. Distinct ones in the same $U$
meet in a $(k-3)$-set and determine $U$ by their union. Each such
intersection determines the two members, except that $(k-2)J$
of the possible intersections give equal members already counted.

Expanding the product of the two $h$'s now gives a constant depending
only on $k$, plus $2J$. The full left side is therefore a constant
plus $6J$. Evaluate it at $D=A$. We have $I(A,\tau A)=2\lambda$
because swapping a block with just one of $x,y$ gives a different
block candidate sharing $k-1$ points with it. Hence the constant is
$B-4\lambda=B/(2k-1)$, as claimed.

## 2. A signed count modulo three

Since $2k-1\equiv-p$ and $p^2\equiv1\pmod3$, the constant in (1)
is $2N$ modulo 3. Thus $I(A,D)-N$ changes sign modulo 3 under
every transposition of the labels of $D$.

Fix any partition $M$ of the points into $k$ ordered pairs. A
transversal takes one endpoint of each pair. Give it sign $(-1)^j$
if it takes $j$ second endpoints. Let $s_A$ be the sum of signs of
the transversals in $A$. For $S$ a subset of the pairs let $\tau_S$
swap the endpoints in precisely those pairs. Then
$$
 \sum_{S\subseteq M}(-1)^{|S|}I(A,\tau_S D)=s_A s_D.
$$
Indeed, for a block of $D$ with zero or two points in some pair the
terms cancel by toggling that swap. For a transversal of $D$ each
target transversal in $A$ occurs once, with sign equal to the
product of the two signs.

Subtracting $N$ inside the sum has no effect. Modulo 3 the sign
change just proved makes every signed summand equal to $I(A,D)-N$.
Since $2^k\equiv1\pmod3$, we get
$$
 I(A,D)\equiv N+s_A s_D,\qquad s_A^2\equiv B-N\pmod3.            \tag{2}
$$

If $3\nmid B$ then $N$ is also nonzero modulo 3. For three pairwise
disjoint systems, all three pairwise products of their signs modulo
3 would be the same nonzero value $-N$. Thus the three residues
would be equal. Their common square would be both $-N$ and $B-N$,
a contradiction. This proves the theorem.

If $3\mid B$ then every $s_A$ vanishes modulo 3 by (2), and so
does every intersection. Complement closure makes intersections
even. In particular $B=35{,}357{,}670$ at $k=16$, giving the
stated multiple of six.

## 3. Arithmetic and scope

Since $3\nmid p$, divisibility of $B$ by 3 is equivalent to that of
$N$. Write $k=\sum_i d_i3^i$. If all digits are 0 or 1, reducing
$(1+z)^{2k}$ modulo 3 gives $\prod_i(1+z^{3^i})^{2d_i}$. Its
coefficient of $z^k$ is $2^{\sum_i d_i}$, nonzero modulo 3.
If some digit is 2 then the lowest such position has digit 1
in $2k$. Using the ternary digits of $2k$ in the same factorization
shows that $z^k$ cannot occur modulo 3.

For a reproducible count, this Python code finds 25 exclusions among
162 values with $16\le k\le1000$ and $k+1$ prime.

~~~python
from math import comb, isqrt
K = [k for k in range(16, 1001)
     if all((k+1) % d for d in range(2, isqrt(k+1)+1))]
E = [k for k in K if (comb(2*k, k)//(k+1)) % 3]
assert (len(K), len(E)) == (162, 25)
assert E[:4] == [28, 30, 36, 40]
print(E)
~~~

The proof does not depend on the computation. It gives a necessary
condition and makes no assertion about infinitely many primes of
any prescribed digit pattern.
