# Both parities are necessary for two disjoint Steiner systems

José Bernabeu Navarrete · Erdős 835 · 23 December 2026

**Partial result.** For even $k\ge 8$, let $A,D$ be disjoint Steiner
systems $S(k-1,k,2k)$ on $V$. Each face $P$ of size $k-1$ has unique
completions $P+x\in A$ and $P+y\in D$, where $x\ne y$. Choose **any**
skew-symmetric matrix $S$ on $V$ with off-diagonal entries in $\{-1,1\}$.
Define

$$
 U(x,y,z)=s_{xy}s_{xz}s_{yz},\qquad
 m(P)=\#\{z\in V\setminus(P\cup\{x,y\}): U(x,y,z)=-1\}.
$$

Then **both parities of $m$ occur**. For $k=16$, among the
565,722,720 faces, each parity occurs at least

* **13,984,000 times** for arbitrary $S$,
* **17,630,816 times** if $SS^{\mathsf T}=31I$.

Section 4 gives a bound for every even $k\ge8$. Section 5 applies
the result to the parity of the systems' own three-point counts.
In particular, at $k=16$ the construction prescribing six or eight
negative signs on each face cannot extend even to **two** full
systems with the corresponding signs. No common matrix across
colour pairs is required. Other distributions of $m$ remain possible.
This leaves the existence question in Erdős 835 open.

## 1. Exchanges at one block

Write $n=2k$ and $B=\binom{n}{k}/(k+1)$ for the size of one system.
For every set $T$ of size less than $k$, the number of blocks
containing $T$ is $\binom{n-|T|}{k-|T|}/(k+1)$, by counting extensions
of the faces containing $T$. In particular both systems are closed
under complementation. Indeed $f=(k+1)\mathbf1_A-1$ sums to zero over
all $k$-sets containing any such $T$. Inclusion-exclusion over subsets
of a $k$-set $X$ gives $f(V\setminus X)=(-1)^k f(X)=f(X)$.

Fix $X\in A$ and put $N=V\setminus X$. For each $x\in X$ let $y$
complete $X\setminus\{x\}$ in $D$. Then $y\in N$ by disjointness.
Two deletions cannot give the same $y$, since the resulting blocks
of $D$ would share a face. This is a perfect matching of $X$ to $N$.

Put $w_i=\prod_{z\in N\setminus\{i\}}s_{iz}$. For a matched pair,

$$
 (-1)^{m(X\setminus\{x\})}
 =\prod_{z\in N\setminus\{y\}}s_{xy}s_{xz}s_{yz}
 =w_x w_y.
$$

Here $k-1$ is odd, so the factor $s_{xy}$ supplies the missing term
of $w_x$. Put $H=I-S$. Since $k$ is even,

$$
 d(N)=\sum_{i\in V}\prod_{z\in N}H_{iz}
     =\sum_{x\in X}w_x-\sum_{y\in N}w_y .
$$

Only mismatched signs contribute to this difference, each by
$\pm 2$. Thus the number of odd faces in $X$ is at least
$|d(N)|/2\ge d(N)^2/(4k)$. Every face occurs once, and $N$ runs
over $A$. Writing $O$ for the total number of odd faces gives

$$
                    4kO\ \ge\ \sum_{N\in A}d(N)^2.             \tag{1}
$$

## 2. A second moment determined by row distances and block membership

For two distinct rows $i,j$ of $H$, let $C_{ij}$ be their set of
disagreements, with size $h_{ij}$. Squaring gives

$$
 \sum_{N\in A}d(N)^2=nB+\sum_{i\ne j}T_A(C_{ij}),\qquad
 T_A(C)=\sum_{N\in A}(-1)^{|N\cap C|}.                          \tag{2}
$$

All sums over $i\ne j$ are ordered. Define

$$
 K(h)=\sum_{r=0}^{\min(h,k)}(-1)^r\binom hr\binom{n-h}{k-r}.
$$

For $h=|C|\le k$,

$$
 T_A(C)=\frac{K(h)-2^k\mathbf1_{h=k}}{k+1}
                 +2^k\mathbf1_{C\in A}.                       \tag{3}
$$

Indeed expand $\prod_{z\in C}(1-2\mathbf1_{z\in N})$ and sum over
$N$. Every term of degree less than $k$ is $1/(k+1)$ of its sum on
the full layer. At degree $k$ the correction is
$2^k(\mathbf1_{C\in A}-1/(k+1))$. For $h>k$ use the complement of
$C$ since $k$ is even.

The ratio $K(h)/\binom nk$ is zero for odd $h$ and is
$(-1)^j\binom kj/\binom n{2j}$ for $h=2j$. To see this, average the
sign over both a uniform $k$-set and a uniform $h$-set, counting the
latter second. The numerator in the second count is the coefficient
of degree $h$ in $(1-t)^k(1+t)^k$.

## 3. At most six exceptional distances per row

In each row $i$ there are at most six other rows at distance $2$
or $n-2$. Conjugate $H$ by a diagonal sign matrix so that row $i$
is all positive. This preserves all distances, and column $i$ is
negative away from the diagonal. After deleting $i$, the positive
off-diagonal entries describe a tournament. Row $j$ has distance
one plus its indegree in this tournament. The exceptional vertices
therefore have indegree one or outdegree one. A set of $r$ vertices
of indegree one has $\binom r2\le r$ internal edges, so $r\le3$.
The same argument applies to outdegree one.

At $k=16$ the lower bounds from (3), dropping its last term, are

| Smaller of $h,32-h$ | 0 | 2 | 4 | 6 | 8 | 10 | 12 | 14 | 16 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Lower bound | 35,357,670 | −1,140,570 | 117,990 | −21,850 | 6,118 | −2,394 | 1,254 | −858 | −3,098 |

Odd distances contribute zero. From (1) and (2),

$$
 O\ge\frac{35\,357\,670-6\cdot1\,140\,570-25\cdot21\,850}{2}
    =13\,984\,000.
$$

If $SS^{\mathsf T}=31I$, then $HH^{\mathsf T}=32I$ and all
distances are 16. This gives
$O\ge(35\,357\,670-31\cdot3098)/2=17\,630\,816$.
Replacing $S$ by $-S$ replaces $m$ by $k-1-m$, proving the same
bounds for even faces.

## 4. General bound

For even $k\ge8$, put

$$
 \rho=\max\left\{
 \frac{15}{(n-1)(n-3)(n-5)},
 \frac{2^k-(-1)^{k/2}\binom{k}{k/2}}{\binom nk}\right\}.
$$

At distance two or its complement, $T_A(C)/B=-1/(n-1)$.
At every other distance it is at least $-\rho$. Indeed up to $h=k$
the absolute ratios for successive even $h$ in Section 2 decrease
by the factor $(h+1)/(n-h-1)$ from $h$ to $h+2$. The first negative
term after distance two is at six. The second term in the maximum
accounts for the correction at $k$.

We have $\rho\le3/((n-1)(n-3))$. For $k=8,10,12,14$ the second
term is respectively $186/12870$, $1276/184756$, $3172/2704156$,
$19816/40116600$, which gives the claim directly. For $k\ge16$,
$2^{k+1}/\binom{2k}k$ is at most the first term in the maximum.
This holds at 16, and the ratio of
$\binom{2k}k/(2^{k+1}(2k-1)(2k-3)(2k-5))$ at $k+1$ to its value
at $k$ is $2(2k-5)/(2(k+1))$.

Thus **each parity** occurs at least

$$
 \frac B2\left(1-\frac6{n-1}-(n-7)\rho\right)
$$

times. The parenthesis is positive since the subtracted terms sum
to less than $9/(n-1)$ and $n\ge16$.

## 5. Intrinsic signs at 32 points

For $k=16$, let $t_{xyz}$ count faces whose completions in $A,D$
are $x,y$ and which avoid $z$. By [the four-point identity](FOUR_POINTS.md)
the imbalance $F_{xyz}=2t_{xyz}-570285$ is alternating, and the
sum of $t$ on the increasing triples of each four-set is even.

Choose $U_{xyz}=+1$ for odd $t_{xyz}$ and $-1$ for even $t_{xyz}$.
Equivalently, $U_{xyz}\equiv F_{xyz}\pmod4$. These signs are
alternating and the product on every four-set is $+1$. They have
the form used in the theorem. To see it fix $o\in V$, take
$s_{oi}=1$, $s_{io}=-1$ and $s_{ij}=U_{oij}$ away from $o$ and
the diagonal. The product identity on $o,x,y,z$ gives the formula
for $U(x,y,z)$. Reordering the four points preserves that identity
because each adjacent swap changes two signs.

Consequently, even with arbitrary imbalances, on at least 13,984,000
faces the number of remaining points $z$ with **even** $t_{xyz}$ is
odd, and on at least as many it is even. If all $|F_{xyz}|=1$, then
$U=F$ and $\sum_z F_{xyz}=0$ over the 30 free points. This makes the
rows of $S$ orthogonal, giving the stronger bound.

In a full partition there would be 136 pairs of colours. Summing
over them and averaging over the faces gives **some face with at
least four odd pairs**, or at least five if all imbalances are
minimal. This averaging conclusion concerns one face. The bound
for a single pair above holds separately for every pair of systems.

## Verification

Run [verify_odd_faces.py](verify_odd_faces.py) with Python 3.10+
and assertions enabled. It checks the arithmetic, and independently
counts the matchings and both sides of (2) for actual disjoint
systems at $k=4,6$ with 24 matrices each. These examples test the
identities used in the proof. The positivity bound starts at $k=8$.

OpenAI GPT-6 (Codex) developed the proof, drafted the note and ran
the checks under José's direction. No independent human verification
or priority is claimed.
