# Distance from binary joint indicators to low-order functions

José Bernabeu Navarrete · 24 December 2026 · Partial results for Erdős 835

Use [the split notation](BINARY_PAIRS.md). For any $S(15,16,32)$ and
any split $P,Q$, let $w(X)=a(X\cup P)a(X\cup Q)$ on the 14-subsets
of the other 28 points. For a function $g$ on this layer with values
in $\mathbb F_5$, let $d(w,g)$ count the inputs where the values differ.

**Theorem.** The unique closest function to $w$ among functions of
difference order at most six is the zero function. More precisely,

| Comparison function | Disagreements at least |
|---|---:|
| Identically zero | 157,320 exactly |
| Nonzero, order at most six | 158,669 |
| Nonzero, order at most four | 300,728 |

In particular $w$ has order at least eight, since its order is even.
Every polynomial of degree at most six in the point membership
indicators belongs to the comparison class.

In the possible exceptional case of the
[intersection gcd test](INTERSECTION_GCD.md), any realisation of
the residues by one Steiner indicator would have to differ from
[the explicit degree-four construction](SHARED_LINKS.md) on at least
**30,308,625,600** of the **4,327,778,808,000** joint entries.
Here we count an unordered split and an outside 14-set once. We do
not identify complementary outside sets. This bound concerns that
particular formula. It leaves open whether the same aggregate
residues can come from some other realisation.

## 1. The support size is fixed

Write $A$ for the system and $I(A,D)$ for the number of common
blocks. The [transposition identity](SUBMISSION_TERNARY.md#1-an-exact-identity-for-a-transposition)
gives

$$
 I(A,D)+I(A,(x\,y)D)=|A|/31+6 I_{xy}(A,D),
$$

where $I_{xy}$ counts common blocks through $x,y$. Let $D=(u\,v)A$
for two further points. The common blocks of $A$ and $D$ are
exactly those containing both or neither of $u,v$. A block with
just one would give two blocks sharing fifteen points. Consequently
both $I(A,D)$ and $I_{xy}(A,D)$ are fixed by the design counts
through sets of size at most four. The intersection for any product
of two disjoint swaps is therefore constant.

For a fixed four-set, one double swap preserves the two pairs in
one split and exchanges the two pairs in each of the other two
splits. The contribution from fixed 16-sets is constant, by the
same design counts. A changed set contributes nothing if it moves
by just one exchange. Hence the remaining contribution is twice
the sum of the support sizes of $w$ for the other two splits.
The three possible double swaps force all three support sizes
to be equal, with the same value on every four-set.

Each 14-set $X$ gives nine matching edges on the remaining points
and therefore $\binom92$ splits. Thus for **every** split,

$$
         |\operatorname{supp}w|
           =\frac{\binom{32}{14}\binom92}{3\binom{32}4}
           =157\,320=:N.                                        \tag{1}
$$

The support is closed under complementation on 28 points. Two of
its members cannot be at exchange distance one, by the Steiner
axiom, nor at distance thirteen, by complementation.

## 2. A second-moment bound on random matchings

For the rest of the counting argument we use ordinary real numbers.
For a uniformly random perfect matching of the 28 points, its
transversals form a Boolean cube of dimension fourteen. For
**any subset** $Z$ of the support in (1), let $K$ be the number of
its members on this cube. We claim

$$
              \mathbb E K^2 \ \le\ L\,\mathbb E K,\qquad
              L=\frac{126\,618}{1\,105}<128.                    \tag{2}
$$

Condition on $B$ being a transversal. The matching is a uniform
bijection of $B$ with its complement. For $C$ at exchange distance
$i$ from $B$, it must match $B\setminus C$ onto $C\setminus B$
for $C$ also to be a transversal. This has probability
$1/\binom{14}i$. Consequently when $Z$ is nonempty,

$$
       \frac{\mathbb E K^2}{\mathbb E K}
           =\frac1{|Z|}\sum_{B,C\in Z}\frac{1}{\binom{14}{|B\setminus C|}}.
                                                                    \tag{3}
$$

Here is a rational certificate bounding (3). For $0\le j\le14$ set

$$
     P_j(i)=\frac{\sum_{\ell=0}^j(-1)^\ell\binom j\ell
                       \binom{14-j}{i-\ell}^2}{\binom{14}i^2},
$$

where a binomial coefficient outside its range is zero. Then

$$
                  \sum_{B,C\in Z}P_j(|B\setminus C|)\ge0.       \tag{4}
$$

Indeed take a random matching of $j$ oriented pairs, and give
each 14-set value zero unless it chooses one endpoint from each
pair, in which case give it the product of the signs. The expected
product of the values at $B,C$, divided by the positive probability
of a nonzero value at $B$, is $P_j(i)$. To see this, condition on
each pair crossing $B$ and orient it from $B$ to its complement,
which preserves the product. Of the $j$ sampled positions on
each side the positions that change membership on passing to $C$
must agree. A specified pattern of $\ell$ changes has probability
$\binom{14-j}{i-\ell}/\binom{14}i$ on each side independently.
Its product sign is $(-1)^\ell$. Summing the expected products
over $B,C$ gives a nonnegative expected square.

For $i=0,\ldots,14$ the following identity uses only rational
arithmetic. The [verifier](verify_binary_pairs.py) checks all fifteen
entries by substitution.

$$
\begin{aligned}
 \binom{14}i^{-1}
 &=\frac{653}{1679600}
   -\frac{19131}{129200}P_4(i)-\frac{203}{114}P_6(i)
   -\frac{6019}{816}P_8(i)\\
 &\quad-\frac{435}{38}P_{10}(i)-\frac{1349}{272}P_{12}(i)\\
 &\quad+\frac{1389}{52}\mathbf1_{\{0,14\}}(i)
       +\frac{1363}{728}\mathbf1_{\{1,13\}}(i).
\end{aligned}
$$

Use (4) in (3). Distances one and thirteen never occur. Each
$B$ has at most two choices of $C$ at distance zero or fourteen.
Since $|Z|\le N$, we get

$$
                \frac{653N}{1679600}+2\frac{1389}{52}
                  =\frac{126618}{1105}
$$

as an upper bound, proving (2).

## 3. From the cube estimate to disagreements

Take a nonzero $g$ of order at most $d$, where $d=4$ or $6$, and
put $U=\operatorname{supp}g$. On any matching cube, $g$ is represented
by a multilinear polynomial of degree at most $d$ in the fourteen
Boolean choices over $\mathbb F_5$. Indeed the coefficients of the
multilinear expansion at the zero vertex are the corresponding
iterated differences, up to orientation.

If a degree-at-most-$d$ function on this cube is nonzero, its support
has size at least $m=2^{14-d}$. Choose a monomial of greatest degree.
After assigning all variables outside it, its coefficient is unchanged,
so at least one choice of the remaining variables gives a nonzero
value for each assignment.

Apply (2) to $Z=U\cap\operatorname{supp}w$. If $K>0$ the cube meets
$U$ in at least $m$ vertices. By Cauchy-Schwarz, when $\mathbb E K>0$,

$$
        \mathbb E K\ \le\ L\Pr(K>0)
             \ \le\ \frac{L}{m}\mathbb E|U\cap\text{cube}|.
$$

Every 14-set has the same positive probability to lie on the cube.
Cancel it to get $|Z|\le L|U|/m$, also valid for $Z$ empty.
Counting just the symmetric difference of the supports now gives

$$
                 d(w,g)\ \ge\ N+(1-2L/m)|U|.                   \tag{5}
$$

The coefficient is positive even for $d=6$. For an explicit lower
bound, let $t\le d$ be the exact order of $g$. Some $t$-fold
difference is constant and nonzero on the remaining layer. For
each choice of the $14-t$ remaining points at least one transversal
must give a nonzero term, and different choices give different sets.
Thus

$$
              |U|\ge\binom{28-2t}{14-t}\ge\binom{28-2d}{14-d}.
$$

Substitution in (5) gives $96\,232\,739/320$ at $d=4$ and
$86\,315\,769/544$ at $d=6$. Rounding up proves the table.

## 4. Counting the corrections for the eight-point formula

For an exceptional system take its actual distance-two residue
tables $z(P,Q;T)$ from the [eight-point note](EIGHT_RESIDUES.md).
The [shared-moment construction](SHARED_LINKS.md) assigns

$$
                W_X(P,Q)=\sum_{T\in\binom X4}z(P,Q;T).
$$

For fixed $P,Q$ this is a polynomial of degree at most four in
membership of $X$. It is nonzero as a function whenever any
$z(P,Q;T)$ is nonzero, since summing its values over $X$ avoiding
$T$ recovers that residue.

Fix $P,c$ as in the [binary theorem](BINARY_PAIRS.md). For any
five-set $J$ outside them the eight-point equation gives

$$
                    \sum_{x\in J}z(P,\{c,x\};J-x)=1.
$$

At most four partners $x$ can have their entire residue function
identically zero. Counting each split four times gives at least
$25\cdot30\binom{32}2/4=93\,000$ splits with nonzero $W$.
This count is obtained from the residue equations independently
of the count of high-order splits.

By the table, the total number of disagreements between $W$ and $w$
is at least

$$
          93\,000\cdot300\,728+14\,880\cdot157\,320
                   =30\,308\,625\,600 .
$$

Both arrays produce the same aggregate residues under the stated
hypothesis. This shows how large a change in individual entries
can be invisible to those sums. It gives no contradiction to the
existence of a system.

## Reproduction and status

Run the [checks](verify_binary_pairs.py) with Python 3.10+ and
assertions enabled. Only the standard library and local files are
used.

    python -B verify_binary_pairs.py

The script checks the exact rational certificate and rounding, tests
the signed kernels and cube probabilities on eight points, and
counts every split in a Steiner system on twelve points.

OpenAI GPT-6 (Codex) developed the proof, implemented the checks
and ran them under José Bernabeu Navarrete's direction. The result
has not been independently reviewed or formalised in Lean. No priority
claim is made.
