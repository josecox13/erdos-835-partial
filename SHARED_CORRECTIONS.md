# Simultaneous restrictions on the binary corrections

José Bernabeu Navarrete · 24 December 2026 · Partial results for Erdős 835

Suppose $a$ is the block indicator of one $S(15,16,32)$ on $V$.
For disjoint pairs $P,Q$ and a 14-set $X$ outside them write

$$
       w_{P,Q}(X)=a(X\cup P)a(X\cup Q).
$$

All orders below are [orders of disjoint differences](BINARY_PAIRS.md)
modulo five. In particular order fourteen means a nonzero signed sum
over the transversals of some perfect matching of the remaining 28
points. We obtain three restrictions.

* For a system passing the [exceptionality test](INTERSECTION_GCD.md),
  the number of splits $P,Q$ on which $w_{P,Q}$ has order fourteen
  is **zero, exactly 72, or at least 81**. At 72 the splits come
  from two four-sets, with the two surviving terms on each affected
  four-set cancelling at order fourteen.
* For **any** system, forget the split and let $q_U(X)$ indicate
  that the four points in $U$ are paired internally in the matching
  through $X$. The number of four-sets $U$ on which $q_U$ has
  order fourteen is **zero, exactly 35, or at least 42**. At 35
  they are all four-sets of a single seven-set.
* There is a common correction $r$ defined below for every system.
  At least **71,920** of its split functions have order at least ten.
  For every split at least one of $w$ and $r$ has order at least
  twelve. At each positive threshold, the number
  of corrections reaching it is zero, 72, or at least 81.

These alternatives are necessary conditions. In particular we do
not know if the zero cases for order fourteen are possible. The
sharp examples in [the gap theorem](SPLIT_GAP.md) are modular
changes and do not establish binary realisability.

## 1. Subtracting the part determined by single blocks

Write $s=P|Q$ and denote by $t,u$ the other splits of $U=P\cup Q$.
On a fixed input $X$, put

$$
 h_s=a(X\cup P)+a(X\cup Q),\qquad
 b_s=\tfrac12(h_s-h_t-h_u)+3,\qquad
 r_s=w_s-b_s .                                                   \tag{1}
$$

The functions are complement invariant on the other 28 points.
For each fixed $X$, the pairs $P$ with $a(X\cup P)=1$ form a
perfect matching on the remaining eighteen points. The constant
$3$ is $1/17$ in the field. For $c$ outside $X\cup P$ we have

$$
                 \sum_{x\notin X\cup P\cup\{c\}} r_{P|cx}(X)=3. \tag{2}
$$

Indeed the row of $w$ sums to $a(X\cup P)$. Write $p=a(X\cup P)$
and let $C$ count the two possible matching edges from $c$ into $P$
that are present. In the fifteen terms the sum of $h_s$ is
$15p+1-C$, and the sum of $h_t+h_u$ is $15C+2-2p-C$. Thus
the row of $b$ sums to $p-3$ modulo five.

Adding the two complementary rows as in
[the transport identity](SPLIT_GAP.md#1-transporting-functions-between-splits)
now gives $2r_j+\sum_{x\ne j}(j\,x)r_x=6$ with $r_j=r_{P|cj}$.
The right side is constant, so it vanishes in the quotient by
functions of order below any positive threshold. The gap theorem
applies because its proof only uses the transported identity.

For an exceptional system there is also a direct link to the
[degree-four formula](SHARED_LINKS.md). That formula $W$ has the
same row sums as $r$. The sum of $b_s$ over $X$ avoiding any set
of at most four further points is zero. Indeed each of the six
individual block indicators in (1) averages to $1/17$ in this sum,
in the sense that its count is the number of inputs divided by 17
over the integers. This follows by prescribing two present and
at most six absent points. The coefficients in the linear part
of $b_s$ sum to $-1$. Consequently

$$
                          w=b+W+e
$$

where $e$ has zero row sums, is complement invariant and has zero
avoidance sums through four points. Here the vanishing through
sizes below four uses [the exceptional-system counts](EIGHT_RESIDUES.md#1-why-the-first-informative-size-is-eight).
At orders above four, $e$ and $r$ agree modulo the lower orders.

### At the highest order

Take a perfect matching $M$ outside $U$. The layer
left by $\Delta_M a$ consists of the pairs of $U$. Opposite
pairs have equal values by complementation. Call the three values
$v_s,v_t,v_u$. Their sum is zero by the null-design equation.
Consequently

$$
               \Delta_M b_s=v_s-v_t-v_u=2v_s.                    \tag{3}
$$

For an exceptional system all 13-fold and higher differences of
$a$ vanish modulo five by the [order gap](INTERSECTION_GCD.md#what-the-factor-five-would-imply).
Thus $w_s$ and $r_s$ have the same order-fourteen tests. This proves
the first assertion. In addition the [earlier conditional result](BINARY_PAIRS.md#5-a-conditional-bound-at-the-maximum-order)
requires at least 3,600 such splits when the system is not exceptional.
Hence the alternatives zero, 72, or at least 81 also hold for $w$
without the exceptionality hypothesis. A positive count below 3,600
would force exceptionality.

For arbitrary $a$, (3) gives $\Delta_M(b_s+b_t+b_u)=0$.
Only one split of $U$ can use two edges of the matching through $X$.
Therefore $q_U=w_s+w_t+w_u$ really is a binary indicator and its
order-fourteen tests coincide with those of $r_s+r_t+r_u$.

## 2. A stronger condition after forgetting the split

Let $Z_U$ be the class of $r_s+r_t+r_u$ modulo functions of order
below fourteen. Equivalently, take the class of $q_U$. Fix three
points and add the three transported equations, one for each choice
of the distinguished point $c$ among the three. With $j$ the fourth
point, the resulting classes satisfy

$$
                    2Z_j+\sum_{x\ne j}(j\,x)Z_x=0.               \tag{4}
$$

Here $Z_j$ uses the four-set formed by the three fixed points and
$j$, and $x$ ranges over the other 28 points. Here there is a single
class per four-set. Call a four-set
active if its class is nonzero.

For each pair $P$ lying in an active four-set, form the graph $H_P$
of pairs $ij$ with $P\cup\{i,j\}$ active. By
[the local graph argument](SPLIT_GAP.md#2-at-least-nine-partners-for-every-active-pair)
it has at least nine edges and at least five nonisolated vertices.
We need the following refinement.

### If only five vertices occur, all ten edges occur

Fix the five labels and let $T_{ij}=Z_{P\cup\{i,j\}}$ on them,
including zero values. All terms outside the five labels vanish.
For distinct $i,j,k$, transport the remaining three labels to
three standard positions with $k$ first. Average the two possible
orders of the last two positions, fixing the other input labels.
Denote the result by $t_{ij;k}=t_{ji;k}$. All these vectors now
lie in one space. This uses only relabellings on the five labels
and division by two.

Apply this averaging to (4) with $P,i$ fixed and fourth point $j$.
The term with $x=k$ distinguishes $j$ after transport. Every other
term in the sum still distinguishes $k$. We get

$$
 t_{ij;k}+t_{ik;j}+C_{ik}=0,\qquad
 C_{ik}=\sum_{\ell\ne i,k} t_{i\ell;k},
$$

where the sum is within the five labels. Interchanging $j,k$
shows $C_{ik}$ is independent of $k$, say $C_i$. The three equations
from permuting $i,j,k$ give

$$
                       2t_{ij;k}=C_k-C_i-C_j .
$$

Summing over the three choices of $j$ yields
$4(C_k-C_i)=\sum_\ell C_\ell$. Interchanging $i,k$ now shows
all $C_i$ are equal. Hence every $t_{ij;k}$ is identical.

If one $T_{ij}$ is zero all these averages vanish. Then every
$T_{ij}$ changes sign on exchanging any two of the remaining three
labels. This is impossible for a nonzero class of subset functions,
by the alternating-sum argument of the gap theorem.
This proves the refinement.

### Counting the active four-sets

Make a graph $G$ on their union by joining two vertices whenever
they occur together in an active four-set. Every vertex $v$ has
degree at least six. Indeed for any neighbour $j$, the graph
$H_{\{v,j\}}$ supplies at least five more neighbours of $v$.

If $v$ has degree six, then for every neighbour $j$ the five-label
refinement applies to $H_{\{v,j\}}$. Thus all $\binom63=20$
four-sets formed by $v$ and three neighbours are active. In
particular its six neighbours form a clique. If $v$ has degree
at least seven, it occurs in at least $7\cdot9/3=21$ active
four-sets by summing the edge counts of $H_{\{v,j\}}$ over $j$.

A nonempty union therefore has size at least seven. At seven
all 35 four-sets occur. With nine or more vertices the count is
at least $9\cdot20/4=45$. On eight vertices, at most one edge
can be missing. Indeed a vertex missing a neighbour has six
neighbours forming a clique, and its sole non-neighbour must join
all six. This leaves at least six vertices of degree seven, giving
at least $\lceil(6\cdot21+2\cdot20)/4\rceil=42$ active four-sets.
This proves the second assertion. No sharpness is claimed at 35
or 42 for actual systems.

## 3. Lower bounds on the corrections forced by binary values

### At least two of the three corrections reach order ten

At any given input, at most one of $h_s,h_t,h_u$ is positive,
since edges in different splits meet. Also $h_s^2=h_s+2w_s$.
Using (1), or just the seven possible triples of values, gives

$$
                      r_s(h_s-h_t)=w_s-w_t-h_s
                                  \quad\text{in }\mathbb F_5.    \tag{5}
$$

The contrast $h_s-h_t$ is a two-fold point difference of $a$,
hence an integer null design on the 14-sets of the remaining
28 points. It is an integer combination of signed transversal
vectors on fourteen pairs, by
[integral generation](INTERSECTION_GCD.md#2-null-designs-and-a-gap-in-the-possible-orders).

Suppose $r_s$ has order below ten. Sum (5) over $X$ avoiding
any given four-set $K$ outside $U$. In each transversal vector
the avoidance restriction either kills every term or leaves at
least ten free pair choices. Hence the left side vanishes.
The sum of $h_s$ is $2\binom{24}{14}/17=1$ modulo five by the
design counts. Writing $z_s(K)$ for the avoidance sum of $w_s$,
we obtain

$$
                    z_s(K)-z_t(K)=z_s(K)-z_u(K)=1.              \tag{6}
$$

If another correction had order below ten the opposite difference
would also have to equal one. This is impossible modulo five.
Thus at least $2\binom{32}4=71\,920$ corrections have order at
least ten. Identity (6) also gives an explicit test for ruling
out a lower order at a particular split.

### For each split at least one of the two functions reaches order twelve

Fix $U$ and any additional four points, together forming an eight-set
$S$. Let $D$ be a pair among the additional points. Use the
[kernel pairing](BINARY_PAIRS.md#3-a-nonzero-pairing-for-every-eight-set)
on $Y\in\binom{V\setminus S}{12}$, with

$$
                  H(Y)=\sum_{B\in\binom S4}(17a(Y\cup B)-1).
$$

Modulo five this is a combination of twelve-pair signed transversal
vectors. Its total is zero and its pairing with every individual
$a(Y\cup B)$ for $B\in\binom S4$ is three. Consequently

$$
           \sum_Y H(Y)b_s(Y\cup D)=\tfrac12(2-4)3=2
                                  \quad\text{in }\mathbb F_5.
$$

Since $w_s-r_s=b_s$, the two functions $w_s$ and $r_s$ cannot both
have order below twelve. In fact their pairings differ by two
for every choice of the additional four points and $D$.

## Reproduction and status

Use Python 3.10+ and the standard library with assertions enabled.

    python -B verify_split_gap.py
    python -B verify_binary_pairs.py

The [local verifier](verify_split_gap.py) checks (2) for the two
possible statuses of $P$ in a matching up to relabelling, (5) on
all seven input patterns and the rank 29 of the five-label equations
on 30 scalar variables. The [pairing verifier](verify_binary_pairs.py)
checks the arithmetic and examples for the kernel identity.

OpenAI GPT-6 (Codex) developed the arguments, implemented the checks
and ran them under José Bernabeu Navarrete's direction. No independent
review, Lean formalisation or priority claim is asserted.
