# Research log — 2026-12-21

Partial. Full statement and proof in README.md. The question remains open.
The contribution proposed for review is the odd prime cycle table,
faithfulness and order restriction for the point group at k=16.
No priority claim for the exclusion of involutions or primes above 17.

* https://erdosproblemaday.com/board?lean=0&state=finite and https://github.com/teorth/erdosproblems — selection
* https://erdosproblemaday.com/report/835 — previous work
* https://erdosproblems.ai/wiki/problems/set_systems/E0835 — prior exclusions, including large primes
* https://aixiv.online/abs/2612.00309 — Yi Yu, involutions, December 2026
* https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/835.lean — formulation

Stable stars alone leave 11 and 13 as well as primes above 17. An odd
matching obstruction and consecutive cycle segments remove them.
The pair recurrence by itself permits many distributions. No argument
forces a nonidentity symmetry. Next investigate the order-17 case by
encoding all sets meeting the 17-cycle in two points as translated
edge colourings and checking consistency across the 15 fixed points.

GPT-6 Codex coordinated and derived the group argument. GPT-6 agents
searched prior work, developed the pair recurrence and challenged the
proof. The reviewer flagged missing prime exclusions and checked the
repaired argument and involution appendix. No independent human check
claimed. Run python verify.py for the finite arithmetic only.
2026-12-21. Partial submission 244742f confirmed in queue. External review pending. Future page https://erdosproblemaday.com/submission/x5xkzf
Correction 2026-12-21. The original reviewer and verifier missed a recurrence error. The original test checked only an inequality with a wrong coefficient. The revised test derives each coefficient. The corrected proof uses complements. The order list is already recorded in cwgex5, see also qeqmx9 and y8p5dn. No novelty claimed. Next seek an obstruction independent of symmetries.

## Separation argument — 2026-12-21

The correction to x5xkzf was sent privately as 2nyz9h. The receipt is
a queue acknowledgement, not an external ruling.

New manuscript TRADES.md. The separation theorem uses no symmetry
assumption and is independent of the earlier group calculation. The
first question is still open. Priority has not been established.
See https://arxiv.org/abs/1810.02296 (Ghorbani, Kamali, Khosrovshahi,
Krotov, Lemmas 2, 11 and Corollaries 25, 30) for the small-trade
classification and https://erdosproblemaday.com/submission/kyjrfw
for the previously recorded matching identity.

The proposed additional steps are the capacity estimate for two
matchings, the strict descent on Steiner links, the separation theorem
and its consequence for all bicoloured components. A single matching
alone does not give the needed numerical exclusion for a degree-two
link at k=16. Complementing the lifted flat and switching two partners
fixes that loss. Counting signs in local Latin squares and considering
only modular inner products had not produced a contradiction.

GPT-6 Codex developed the argument with GPT-6 agents checking literature,
trade structure, capacity inequalities and numerical constants. The
agents share a model. No independent human review has been reported.
The Python checks recompute the recurrence, build two small systems,
verify every face and test every matching plus one crossing per choice
of two pairs. The run covered 105 and 10,395 matchings respectively.
The spectrum theorem is invoked from the paper, not verified by code.

Obstacle. For k=16, even one connected component of size 70,715,340
per pair of colours would meet the new bound. The two small examples
give actual connected pairs of sizes 28 and 264. They are outside the
theorem and do not constitute full colourings. A proof by forcing small
components needs additional information about simultaneous colour classes.
Next step is to couple three or more colours. For each triple, count
how the neighbours in the third colour join components of the first
two. Test inequalities first on the small pair examples with an unknown
third class, then compare with the k=16 three-block relaxation ztd629.

2026-12-21. Separation manuscript 9a185fb submitted as partial. Queue receipt uycxxj. External verdict pending. Prospective page https://erdosproblemaday.com/submission/uycxxj
