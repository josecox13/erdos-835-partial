# Three disjoint Steiner systems and the Catalan number

José Bernabeu Navarrete · 23 December 2026

Supplement to [submission 8n2wrv](https://erdosproblemaday.com/submission/8n2wrv)
on Erdős 835 · [Original proof](SUBMISSION_TERNARY.md) · [Lean source](Steiner835.lean)

**Theorem.** For $k>2$, three pairwise disjoint $S(k-1,k,2k)$ on the
same points imply $3\mid B$, where $B=\binom{2k}{k}/(k+1)$.
A colouring as in Erdős 835 would give $k+1$ such systems.
The condition leaves $k=16$ and the existence question open.

## What the literature search found

The search on 23 December 2026 covered indexed articles and accessible
texts on disjoint Steiner systems, their intersections, large sets,
integral and null designs, and Catalan congruences. Parameter searches
included both $S(k-1,k,2k)$ and $S(t,t+1,2t+2)$. We found the following
antecedents. **We did not locate an earlier explicit statement of the
three-system implication above.** The search was selective and does
not establish priority.

* [N. S. Mendelsohn, *A theorem on Steiner systems* (1970)](https://doi.org/10.4153/CJM-1970-117-0),
  §4, Lemma 3, proves the complement closure used in the original
  submission. Theorem 1 relates these parameters to the preceding
  derived system.
* [J. E. Graver and W. B. Jurkat, *The module structure of integral designs* (1973)](https://www.sciencedirect.com/science/article/pii/009731657390037X)
  give generators for integral null designs. The precise result used
  below was checked in [R. L. Graham, S.-Y. R. Li and W.-C. W. Li,
  *On the structure of t-designs* (1980)](https://mathweb.ucsd.edu/~ronspubs/80_02_t_designs.pdf#page=2),
  Theorem 1 on page 9, which credits Graver and Jurkat.
* [E. S. Kramer and D. M. Mesner, *Intersections among Steiner systems* (1974)](https://doi.org/10.1016/0097-3165(74)90054-5)
  determine, in particular, that at most two $S(5,6,12)$ can be
  mutually disjoint. This is stronger at $k=6$, where $B=132$ is
  divisible by three.
* [E. Deutsch and B. E. Sagan, *Congruences for Catalan and Motzkin numbers and related sequences* (2006)](https://users.math.msu.edu/users/bsagan/papers/old/ccm.pdf#page=15),
  Theorem 5.2, treats Catalan residues modulo three. Here $3\nmid k+1$
  as shown below. In this range the equivalent digit test follows
  immediately by counting carries in $k+k$ in base three.

The distinction is between a known arithmetic test on $B$ and a
reason that three disjoint systems must pass that test. The next
proof shows how close the latter is to classical design theory.

## A short proof from integral null designs

Write $p=k+1$. Counting through a fixed $(k-3)$-set gives
$\binom{k+3}{2}/3$ blocks in any one system. Hence $3\nmid p$,
since otherwise $(k+3)(k+2)$ would be nonzero modulo three.

An integral null design is an integer vector on the $k$-sets whose
coefficients sum to zero over the extensions of each $(k-1)$-set.
By the Graver–Jurkat theorem with $t=k-1$ and $v=2k$, these vectors
are generated over the integers by the coefficient vectors $v_M$ of

$$
 \prod_{i=1}^k (X_{a_i}-X_{b_i}),
$$

where $M=((a_i,b_i))$ is an ordered, oriented perfect matching.
Let $\epsilon_M$ be the sign of the permutation listing its endpoints
in this order against a fixed order of the points.

If $M,N$ form $c$ alternating cycles, counting a shared edge as a
two-cycle, there are $2^c$ common transversals. On each one the
product of the two coefficients is
$\epsilon_M\epsilon_N(-1)^{k-c}$. Indeed orient each edge from the
transversal to its complement. Each reversal multiplies both the
matching sign and its coefficient by $-1$. Order the pairs by their
first endpoints, which does not change either sign. The permutation
of the second endpoints has $c$ cycles. Consequently

$$
 \langle v_M,v_N\rangle
   = \epsilon_M\epsilon_N(-1)^{k-c}2^c
   \equiv (-1)^k\epsilon_M\epsilon_N\pmod3.
$$

By bilinearity, a null design $f$ with $\langle f,f\rangle=0\bmod3$
is orthogonal modulo three to every integral null design. Indeed the
self-product is a signed square of the corresponding linear combination
of the $\epsilon_M$.

Now use $A,D,E$ for the three block indicators and $\mathbf1$ for
the all-ones vector on $k$-sets. The two vectors

$$
 f=A+D-2E,\qquad g=pA-\mathbf1
$$

are integral null designs. Every system has $B$ blocks, so disjointness
gives $\langle f,f\rangle=6B$ and $\langle f,g\rangle=pB$. Thus
$3\mid pB$, proving $3\mid B$.

## What Lean checks

Run the following command using Lean 4.19.0. Only the standard
library is needed.

    lean -DwarningAsError=true Steiner835.lean

Subsets are binary words. The block vector is supported in weight
$k$, and summing it over all one-point extensions gives the indicator
of weight $k-1$. The theorem **Steiner835.ternary** assumes three
such binary vectors, pointwise disjointness, $n=2k$ and $k>2$.
It proves the divisibility above. The binomial coefficient is defined
by Pascal's recurrence. **massBinom** and **blocksFormula** prove the
count and exact divisibility by $k+1$ before integer division is used.

The formal argument proves the needed orthogonality by taking
successive paired differences, independently of the generator
theorem. It also checks the submitted identity (1) separately.
The first two bits are the distinguished points $x,y$. Here $n$
in **Design** counts the remaining points. **transposition_exact**
proves

$$
 (2k-1)\big(I(A,D)+I(A,(x\,y)D)-6I_{xy}(A,D)\big)=|A|,
$$

and **transposition_identity** gives the divided form. The file
prints the axioms of all three theorems. In the checked run they
were `propext`, `Classical.choice` and `Quot.sound`.

The portal's VERIFIED assessment concerned the earlier written
proof. This supplement and the Lean file were produced afterwards
with OpenAI GPT-6 (Codex) under José Bernabeu Navarrete's direction.
The formalisation covers the two mathematical results identified
above. The literature assessment and the generator-based proof are
separate from the Lean verification.
