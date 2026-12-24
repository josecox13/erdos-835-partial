# A cycle whose powers change most blocks, even after relabelling the colours

José Bernabeu Navarrete · 24 December 2026 · Partial result for Erdős 835

**Theorem for 32 points.** Suppose $f$ properly colours all 16-subsets of
32 points with 17 colours. Choose *any* 15 points to fix. There exists
a cycle $g$ on the other 17 points such that for every $1\le d\le16$
and every permutation $\sigma$ of the colours,

$$
 \#\{X:f(g^d X)\ne \sigma(f(X))\}\ \ge\ 385\,579\,250 .
$$

This is over 64% of the $601\,080\,390$ blocks. More than 54% of all
cycles on the chosen 17 points simultaneously guarantee at least
**300 million** disagreements for every such $d$ and $\sigma$.

No starter data or symmetry hypothesis is required. The cycle may
depend on the colouring and the fixed points. This leaves open both
the existence question and the possibility that a different cycle
is an exact symmetry. The [fixed-cycle test](OVERLAPS20.md#4-a-gap-for-translation-symmetry)
has a different quantifier.

## 1. General statement

Let $p$ be an odd prime, $k=p-1$, $N=\binom{2k}{k}$ and $B=N/p$.
Split the points arbitrarily into $P$ of size $p-2$ and $R$ of size
$p$. Write $d(v,j)=\binom vj-\binom v{j-1}$ with a zero binomial
coefficient for a negative lower index. Put

$$
 S=\sum_{j=1}^{(p-1)/2} d(p,j)d(p-2,j-1)^2,\qquad
 L=\frac{p(p-1)^4}{2}S .
$$

For any proper $p$-colouring of the $k$-sets, some $p$-cycle on $R$,
fixing $P$ pointwise, gives at least $N-B-\lfloor\sqrt L\rfloor$
disagreements simultaneously for every nonidentity power and
every colour permutation. For a uniform random $p$-cycle, the probability
that some such choice has fewer than $N-B-t$ disagreements is at most
$L/t^2$ for every $t>0$.

The error $\sqrt L/N$ tends to zero exponentially in $p$. Indeed
$\sum_j d(p,j)d(p-2,j-1)=B$ by Section 3, so $S\le 2^{p-2}B$.
Use $N\ge4^{p-1}/(2p-1)$. The baseline $N-B$ is an upper bound on any
guarantee against arbitrary colour permutations, since a uniformly
random relabelling has mean $B$ agreements.

## 2. Operators on subsets

Give each subset space the ordinary Euclidean inner product. On
functions on the $r$-sets of $R$ let $U$ sum over the immediate
subsets of an $(r+1)$-set and let $D=U^*$ sum over the immediate
supersets of an $(r-1)$-set. We use zero spaces beyond the two ends.
Counting exchanges of one point gives $DU-UD=(p-2r)I$ at level $r$.
In particular $U$ is injective below the middle, since
$\|Uv\|^2=\|Dv\|^2+(p-2r)\|v\|^2$.

Put $H_j=\ker D$ at level $j\le(p-1)/2$. Its dimension is $d(p,j)$
by injectivity one level below. At level $r$ there is an orthogonal
decomposition into the subspaces

$$
 V_{r,j}=U^{r-j}H_j,\qquad 0\le j\le\min(r,p-r).
$$

For completeness the commutator gives, by induction for $h\in H_j$,

$$
 D U^a h=a(p-2j-a+1)U^{a-1}h \qquad(a\ge1).
$$

Thus these copies have full dimension, have distinct eigenvalues
$(r-j)(p-r-j+1)$ of $UD$, and their dimensions sum to $\binom pr$.
The operators $U,D$ preserve the index $j$ whenever the target exists
and give zero at the respective end of a string.

We need one fact about averaging matrices that commute with every
permutation of $R$. At level $m=(p-1)/2$, such a matrix has entries
depending only on the intersection size of the two $m$-sets.
The space of such matrices has dimension $m+1$, since these are
exactly the orbits of ordered pairs. The $m+1$ orthogonal projections
onto $V_{m,j}$ commute with all permutations and already form a basis.
Hence a commuting map between two distinct summands is zero, and
on one summand it is scalar. To see this, extend the map by zero
to the other summands and use the basis just described. Normalising
the powers of $U$ from $H_j$ gives isometric identifications across
levels, by the formula for $DU^a$. The same conclusion holds between
any two copies, even if they occur at different levels.

## 3. The energy in each summand is determined

Use the real $N$ by $p$ matrix $F$ with entries
$F(X,c)=\mathbf1_{\{f(X)=c\}}-1/p$. Every $(k-1)$-set lies in
one block of each colour and every $(k+1)$-set contains one block
of each colour, since in each case the $p$ candidate blocks are
pairwise adjacent. So the up and down sums of every column vanish.

Let $F_r$ denote the slice with $r$ points in $R$ and $k-r$ in $P$,
setting $F_0=F_p=0$. Use subscripts on the operators for the two
ground sets. The equations just obtained give

$$
 D_R F_r=-D_P F_{r-1},\qquad U_P F_r=-U_R F_{r-1}.
$$

Apply the decomposition in Section 2 to the $R$ coordinate of each
slice, keeping all choices on $P$ and all colours. Denote the
$j$ component by $F_{r,j}$, taking it zero outside its range.
Both equations hold componentwise. The constant component vanishes
by the first equation starting at $r=1$, since $D_R$ is injective
on the constant component for $r>0$.

For $j<r\le p-j$ the squared Frobenius norms at levels $r$ and
$r-1$ **are equal**. Indeed, suppressing the common $j$ subscript,
the two equations give
$U_P D_P F_{r-1}=-U_P D_R F_r=D_R U_R F_{r-1}$. Hence

$$
 \|D_R F_r\|^2=\|D_P F_{r-1}\|^2=\|U_R F_{r-1}\|^2 .
$$

By Section 2 the outer quantities are the respective squared norms
at levels $r$ and $r-1$ times the same positive factor
$(r-j)(p-r-j+1)$. This proves the assertion.

Every row of $F$ has squared norm $(p-1)/p$. Write
$A_r=\binom pr\binom{p-2}{k-r}$. At $r=j$ we gain exactly one new
summand over the previous level, and the old energies are unchanged.
There are $p+1-2j$ levels carrying this summand. Its total squared
norm, summed over all copies and all colours, is therefore

$$
 E_j=\frac{p-1}{p}(p+1-2j)(A_j-A_{j-1})
     =(p-1)d(p,j)d(p-2,j-1).
$$

The last equality follows by expanding the binomials, using
$A_j=\binom pj\binom{p-2}{j-1}$. Summing gives
$\sum_j E_j=N(p-1)/p$.

## 4. Mean square over the symmetric group

Let $\pi$ permute $R$ while fixing $P$, and write $Q_\pi$ for the
permutation matrix on blocks acting by $(Q_\pi F)(X,c)=F(\pi X,c)$.
The matrix $J(\pi)=F^* Q_\pi F$ counts transitions between colours,
with $N/p^2$ subtracted in each entry. Here every colour has $B$
blocks by counting through $(k-1)$-sets. The row and column sums of
$J$ vanish. The number of agreements for any colour permutation
is at most

$$
 B+\sqrt{p-1}\,\|J(\pi)\|_{\rm F}.
$$

Indeed the excess over $B$ is the inner product with a permutation
matrix after subtracting $1/p$ from each entry of that matrix.
Its squared norm is $p-1$.

Set $K=FF^*$ and let $M$ be the uniform average of
$Q_\pi K Q_\pi^*$ over **all** permutations of $R$. By cyclicity
of trace and invariance of $M$ under conjugation,

$$
 \mathbb E_\pi\|J(\pi)\|_{\rm F}^2
   =\operatorname{tr}(KM)=\operatorname{tr}(M^2).
$$

By Section 2, on the sum of the copies with index $j$, the matrix
$M$ has the form $C_j\otimes I_{d(p,j)}$, with no cross terms
between different indices. Here copies are indexed by the level and
the subset on $P$. The matrix $C_j$ is positive semidefinite because
$M$ is. The trace on this whole summand is $E_j$, since conjugation
preserves the summand and its trace in $FF^*$ equals the squared norm
of the corresponding rows in an adapted orthonormal basis. Thus
$d(p,j)\operatorname{tr}(C_j)=E_j$. For nonnegative eigenvalues
the sum of squares is at most the square of the sum, giving

$$
 \mathbb E_\pi\|J(\pi)\|_{\rm F}^2
 \le\sum_j \frac{E_j^2}{d(p,j)}=(p-1)^2 S .
$$

## 5. All powers of one cycle

A fraction $1/p$ of the permutations of $R$ are $p$-cycles.
Conditioning on this event costs at most a factor $p$ in the last
bound, by nonnegativity. For a uniform $p$-cycle $g$, every
nonidentity power is again uniform on the cycles by primality.
Inverse powers have transposed transition matrices. Consequently

$$
 Z(g)=(p-1)\sum_{a=1}^{(p-1)/2}\|J(g^a)\|_{\rm F}^2
 \quad\text{satisfies}\quad \mathbb E_g Z(g)\le L.
$$

For every nonidentity power and every relabelling, the excess of
agreements over $B$ is at most $\sqrt{Z(g)}$. Choosing a cycle with
$Z(g)\le L$ proves the existence bound by integrality. Markov's
inequality gives the probability bound. Independence of the powers
is unnecessary.

At $p=17$ we have

$$
 B=35\,357\,670,\quad S=58\,255\,668\,900,\quad
 L=32\,451\,669\,894\,758\,400 .
$$

Thus $\lfloor\sqrt L\rfloor=180\,143\,470$ and
$N-B-\lfloor\sqrt L\rfloor=385\,579\,250$. Taking
$t=N-B-300\,000\,000$ gives $L/t^2<0.46$.

## Reproduction and scope

Run [verify_powers.py](verify_powers.py) with Python 3.10+ and assertions
enabled. It uses only integer and rational arithmetic for the checks.

    python -B verify_powers.py

In addition to the formulas, the script tests the mean-square estimate
on the three perfect matchings on four points. It also checks one
$S(3,4,8)$, where only one column is used. In that case the slice
energies are divided by $p$ since the design takes exactly $1/p$ of
each slice, checked directly in the example. These small tests are
consistency checks. Sections 2 through 5 give the general proof.

OpenAI GPT-6 (Codex) developed the argument and ran the arithmetic
under José Bernabeu Navarrete's direction. This note has not been
independently reviewed or formalised in Lean. No priority claim is made.
