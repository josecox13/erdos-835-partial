# Binary joint indicators require high-order differences

José Bernabeu Navarrete · 24 December 2026 · Partial results for Erdős 835

Let $A$ be any $S(15,16,32)$ on $V$, with block indicator $a$.
For disjoint pairs $P,Q$ define a Boolean function on the 14-subsets
of the other 28 points by

$$
             w_{P,Q}(X)=a(X\cup P)a(X\cup Q).
$$

We call the unordered pair of pairs a split. There are
$3\binom{32}4=107\,880$ splits. The order of a function here is the
greatest number of disjoint point differences that can have a nonzero
value modulo five. We include the zero function in every class
defined by an upper bound on order. An order of at least $d$ rules out representing
the function on its layer by a polynomial of degree below $d$ in
the point membership indicators.

**Theorem.** For every single system $A$ the following bounds hold.

| Order at least | Number of splits at least | Hypothesis |
|---:|---:|---|
| 8 | 107,880 | Any system |
| 10 | 93,000 | Any system |
| 12 | 18,600 | Any system |
| 14 | 3,600 | Some full signed transversal sum of $A$ is nonzero modulo five |

For the first line we prove a stronger
[distance bound](CUBE_BOUND.md). For the second and third lines,
fix any pair $P$ and any $c\notin P$. Of the 29 possible partners
$x$ for $c$, at least 25 give order at least ten for
$w_{P,\{c,x\}}$, and at least five give order at least twelve.

The last line is conditional on failing the
[exceptionality test](INTERSECTION_GCD.md). An exceptional system
could still have high-order joint indicators. We have no exclusion
of such systems on this basis.

## 1. Difference notation and the matching equation

For points $i,j$ take the difference of the values at $Y+i$ and
$Y+j$, with $Y$ avoiding both. A matching $M$ of $t$ oriented pairs
gives the iterated difference $\Delta_M$, a signed sum over the
$2^t$ transversals, with a minus for each second endpoint used.
The remaining argument is a set of size $k-t$ outside $M$ on an
original layer of size $k$. The differences commute. Each difference
reduces polynomial degree by at least one, since a surviving monomial
must use exactly one endpoint.

At the greatest nonzero order, every output is constant on its
remaining layer. Indeed its one-exchange differences vanish and
the exchange graph is connected. For functions invariant under
complementation on a middle layer the order is even. Complementing
the remaining argument multiplies the output by $(-1)^t$.
This applies to $w_{P,Q}$ since $A$ is complement closed.

We use the [null-design facts](INTERSECTION_GCD.md#2-null-designs-and-a-gap-in-the-possible-orders)
for $f=17a-\mathbf1$. Sums of $f$ through any set of size below sixteen
vanish over the integers. This gives complement closure by
inclusion-exclusion, and the same zero-sum property passes to
differences. An integer null design on the $k$-sets of $2k$ points
is an integer combination of signed transversal vectors on $k$
pairs. These facts also apply to any positive-order difference of
$a$, since its first difference already has zero extension sums.

For a fixed $X$ of size fourteen the pairs $P$ with $a(X\cup P)=1$
form a perfect matching of the remaining eighteen points, by
unique completion of $X+c$. Hence for $R=P\cup\{c\}$ disjoint
from $X$,

$$
        \sum_{x\notin X\cup R} w_{P,\{c,x\}}(X)=a(X\cup P).       \tag{1}
$$

In this argument the right side is an actual zero or one.

## 2. At most four partners can have order at most eight

First, if $w=w_{P,Q}$ has order at most eight, then for every
set $T$ of at most five points outside $P\cup Q$,

$$
                   \sum_{X\cap T=\varnothing}w(X)=0
                   \quad\text{in }\mathbb F_5.                  \tag{2}
$$

Indeed write $P=\{i,j\},Q=\{k,l\}$. The function
$v=\Delta_{ik}\Delta_{jl}a$ is an integer null design on the
14-sets of the 28 remaining points. On the support of $w$ the
two positive terms equal one, and the two negative terms vanish
because they share fifteen points with a block. Thus $wv=2w$.
Pair $v$ with $w$ times the indicator of avoiding $T$. In each
signed transversal generator of $v$, avoiding $T$ leaves either
no terms or at least nine pairs free. This gives zero modulo five
by the order assumption. Divide by two to obtain (2).

Now suppose five partners $x$ of $c$ all give order at most eight,
and call their set $J$. For each $T\subseteq J$, sum (1) over $X$
avoiding $R\cup T$. All terms with $x\in J$ vanish by (2), using
$T\setminus\{x\}$ when necessary. Write $F(T)$ for the sum of
the remaining terms. By counting blocks with $P$ present and
$\{c\}\cup T$ absent,

$$
                  F(T)=\frac{\binom{29-|T|}{14}}{17}
                      \pmod5.
$$

This count follows by inclusion-exclusion from the design counts
through sets of size at most eight. It is zero for $|T|<5$ and
three for $T=J$.

For each remaining $x$, complementation on the 28 points outside
$R\cup\{x\}$ preserves $w_{P,\{c,x\}}$ and changes avoidance of
$J$ to containment. By inclusion-exclusion,

$$
                    F(J)=\sum_{T\subseteq J}(-1)^{|T|}F(T).
$$

This would give $3=-3$ in the field. Thus at least 25 partners
give order at least ten, using evenness.

## 3. A nonzero pairing for every eight-set

Take any eight-set $S$, write $L=V\setminus S$ and define, on
12-sets $Y$ in $L$,

$$
                H(Y)=\sum_{W\in\binom S4} f(Y\cup W).
$$

For **every** four-set $B$ of $S$ there is an exact identity

$$
 \sum_{Y\in\binom L{12}} f(Y\cup B)H(Y)
     =\sum_{Z\in\binom L8}f(S\cup Z)^2
     =17\cdot16\cdot43\,263\equiv1\pmod5 .                       \tag{3}
$$

To prove it, fix $Y$. The four-set function $W\mapsto f(Y\cup W)$
on its remaining twenty points has zero sums through all smaller
sets. Inclusion-exclusion shows that its sum over four-sets
disjoint from $S$ equals its sum over four-sets inside $S$.
Complementing the original 16-sets therefore gives

$$
                  H(Y)=\sum_{Z\in\binom{L\setminus Y}8}f(S\cup Z).
$$

Substitute this and sum first over $Y$ disjoint from $Z$. With $B$
fixed, the null design on the remaining 12-sets is summed over sets
avoiding $(S\setminus B)\cup Z$, a set of size twelve. The only
surviving inclusion-exclusion term is $f(S\cup Z)$, proving the
first equality. For the second, exactly $\binom{24}{16}/17=43\,263$
blocks contain $S$.

Two properties of $H$ will be useful. First, $H(L\setminus Y)=H(Y)$
by complementing both parts of the block. Second, modulo five $H$
is a linear combination of signed transversal vectors of twelve
pairs in $L$. To see this, split $S$ into two four-sets and sum
the four-fold differences of $f$ for all 24 bijections between the
two parts, orienting from the first to the second. The coefficient
on a four-set using $j$ points of the second part is
$(-1)^j j!(4-j)!\equiv-1\pmod5$. Thus the sum reduces to $-H$.
Each difference is an integer null design on the 12-sets of $L$,
so integral generation applies.

In particular $\sum_Y H(Y)=0$ modulo five and (3) implies

$$
              \sum_Y a(Y\cup B)H(Y)=1/17=3
                    \quad\text{in }\mathbb F_5.                 \tag{4}
$$

Some twelve-pair difference on $L$ evaluated at $B$ must be nonzero
modulo five, for every choice of $S,B$.

## 4. At least five partners have order at least twelve

For fixed $P,c$ suppose at most four partners have order at least
twelve. Take a five-set $J$ containing all of them and let $i\in J$
be a partner of order at most ten. Set $S=R\cup J$ and use $H$
from Section 3.

For each pair $D\subset J$ insert $X=Y\cup D$ into (1), multiply
by $H(Y)$ and sum over $Y\in\binom L{12}$. The right side is three
by (4) with $B=P\cup D$. For $x\notin S$, the sum over $Y$ must
avoid $x$. In each signed transversal generator for $H$ this fixes
one of the twelve choices. The eleven remaining differences give
zero since the order for this $x$ is at most ten. For $x\in J$
of order at most ten all twelve differences are available when
$x\notin D$, again giving zero.

For $x\in J\setminus D$ put

$$
             b_x(D)=\sum_Y H(Y)w_{P,\{c,x\}}(Y\cup D).
$$

We have obtained

$$
      \sum_{x\in J\setminus D} b_x(D)=3,\qquad
      b_x(D)=b_x(J\setminus(D\cup\{x\})).
$$

The second identity follows by complementing $Y$ in $L$ and
using both complement symmetries. Add the ten equations with
sign minus when $i\in D$ and plus otherwise. Every $x\ne i$
cancels by the second identity. The terms with $x=i$ vanish by
the choice of $i$. But the right side is $(6-4)3=1$ in the field.
This is a contradiction.

For either partner bound, the number of ordered choices of $P,c$
is $\binom{32}2\cdot30$. Each split is counted four times after
selecting the partner, by choosing the first pair and the distinguished
point of the other pair. This proves the claimed counts for orders
ten and twelve.

## 5. A conditional bound at the maximum order

Let $F(M)=\Delta_M a$ modulo five on oriented perfect matchings
of $V$. Assume $F$ is not identically zero. Point permutations act
on the labels of the ordered endpoints. We call $P=\{i,j\}$
antisymmetric for $F$ if $(i\,j)F=-F$.

### Two small permutation facts

For any nonzero functional $G$ given by evaluating signed transversal
vectors against an integer null design modulo five, there cannot
be four points on which all permutations preserve $G$. In fact,
if a matching pairs two of these four points together, exchanging
those two reverses its sign, forcing zero. Otherwise the four are
paired to four distinct partners. Average by summing over the 24
permutations of the four points. Orient the four pairs consistently
from the chosen points. As in Section 3 the coefficient is $-1$
on every four-set of these eight points modulo five. Contracting
the other twelve pairs first leaves a null design whose entries
sum to zero. Thus $24G(M)=0$, a contradiction to nonvanishing
somewhere. This argument applies to $F$ since $17F$ comes from $f$,
and also to sums of relabellings of $F$.

Also, at most 16 pairs are antisymmetric for $F$. Two such pairs
sharing a point would make $F$ transform by sign under all permutations
of three points. The alternating sum of a transversal vector over
those permutations is zero. Indeed each 16-set contains either both
or neither of some two of the three points, and the corresponding
terms cancel. This would give $6F=0$. Hence antisymmetric pairs are
disjoint.

### Isolated vertices in a graph of partners

Fix $P=\{i,j\}$, and on the thirty other points draw edge $cx$
precisely when $w_{P,\{c,x\}}$ has order fourteen. If $c$ is isolated,
take any fourth point $d$ and a perfect matching $N$ of the other
28 points. Then

$$
                        \Delta_N a(P)=0.                        \tag{5}
$$

Indeed sum (1) with signs over the transversals $X$ of $N$. The
term with $x=d$ uses fourteen differences. Every other partner
fixes one choice to avoid $x$, leaving thirteen differences. All
vanish by isolation and evenness of the order.

Consider $G=F+(i\,j)F$. We claim that if $c$ is isolated, $G$ is
invariant under all permutations of $i,j,c$. For the four points
$i,j,c,d$ left after contracting $N$, the function $\Delta_N a$
on their pairs is equal on complementary pairs, with three values

$$
       u=\Delta_N a(ij),\quad v=\Delta_N a(ic),\quad
       w=\Delta_N a(jc),\qquad u+v+w=0.
$$

These facts follow from complementation and the null sums. Evaluating
$G$ at the matching completed by $(i,c),(j,d)$ gives
$2(u-w)+2(u-v)=6u=0$ by (5). This covers every matching using
$ic$, up to orientations. The same holds for $jc$ by symmetry,
and for $ij$ by cancellation.

For clarity, vanishing on all matchings containing a given pair
implies invariance under swapping that pair. For endpoints in
different pairs this follows by subtracting the two products

$$
 (X_i-X_a)(X_c-X_b)-(X_c-X_a)(X_i-X_b)
                   =(X_i-X_c)(X_a-X_b).
$$

For endpoints already paired the assertion follows from the
vanishing itself. This proves the claim.

If two vertices were isolated, $G$ would therefore be invariant
under all permutations of four points, since the two triples share
$i,j$. The first permutation fact gives $G=0$, so $P$ would be
antisymmetric. For at least $496-16=480$ choices of $P$ there is
consequently at most one isolated vertex. Each of these graphs
has at least $\lceil29/2\rceil=15$ edges. Each split is counted
in at most two such graphs, giving $480\cdot15/2=3\,600$.

## Reproduction and status

Run the [checks](verify_binary_pairs.py) with Python 3.10+ and
assertions enabled.

    python -B verify_binary_pairs.py

The script checks the counts, the cancellations and the coefficients
of the 24 bijections. It tests the kernel pairing on a Steiner system
on twelve points and on a signed transversal vector on 32 points,
and checks all 1,485 splits in the twelve-point example. The signed
vector is only a test of the null-design identity. No example of an
$S(15,16,32)$ is assumed available for computation.

OpenAI GPT-6 (Codex) developed the arguments, implemented the checks
and ran them under José Bernabeu Navarrete's direction. The result
has not been independently reviewed or formalised in Lean. No priority
claim is made.
