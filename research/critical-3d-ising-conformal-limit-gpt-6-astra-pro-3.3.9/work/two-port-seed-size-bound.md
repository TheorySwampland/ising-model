# A uniform vertex-count bound for two-port seed networks

**Unit:** Ising 3.3.9. **Date:** 2026-10-12 UTC.  
**Author:** /root/repeated_sector_bounds.  
**Status at freeze:** complete author candidate; the new size bound has not been independently reviewed. The composition corollary is conditional on the separately frozen TPA theorem, whose designated review is pending.  
**Original problem:** OPEN.

## 1. Result and exact scope

Let B be an arbitrary finite simple two-port ferromagnetic Ising network, with distinct terminals u,v, zero field, free boundary and finite nonnegative couplings. Let
\[
q_B=\langle\sigma_u\sigma_v\rangle_B,
\]
and let alpha_B be the probability that two independent double-vacuum components rooted at u and v intersect, conditional on each component failing to reach the opposite terminal. This is exactly SOR8/TPA2, including the full positive current support and both separate port-closure conditions.

If M=|V(B)|-2>=1 and q_B>0, then
\[
\boxed{\quad
\frac{\alpha_B}{q_B}\le c_M,\qquad
c_M=\frac{\sqrt M+\sqrt{M+4}}2.
\quad}
\tag{TPS1}
\]
The constant is uniform over all finite nonnegative couplings and the topology of B with that vertex bound. At q_B=0, alpha_B=0. At M=0, alpha_B=0 for every allowed coupling, including positive q_B. The expression c_0=1 will be used only as a convenient common composition constant; it is not a claim of sharpness for a two-vertex seed.

The proof is a finite union bound using the original double-current one-point switching identity and the ordinary spin GKS inequality. It does not require any positive association of current supports. It does not establish the possible sharp constant for arbitrary networks of a given size.

Conditional on TPA's separately frozen composition theorem, the same c_M bounds every network built by arbitrary finite series and parallel composition from seeds with at most M internal vertices. Arbitrarily large one-port decorations on those seeds may also be added without changing q or alpha. This composition claim uses the precise disjointness and port hypotheses of TPA; arbitrary edge refinements inside a seed are not a composition step in this statement.

## 2. Actual current law and zero cases

For n in the nonnegative integer edge counts, use
\[
W_B(n)=\prod_e J_e^{n_e}/n_e!,
\quad Z_B^A=\sum_{\partial n=A}W_B(n),
\quad Z_B=Z_B^\varnothing,
\quad
P_B^\varnothing(n)=\mathbf 1_{\{\partial n=\varnothing\}}W_B(n)/Z_B.
\]
The vacuum partition is positive. Every current with positive probability is supported on positive-coupling edges. Four independent currents have this same vacuum law. Define
\[
C_u=C_u(n_1+n_2),
\qquad C'_v=C_v(n_3+n_4).
\]
Their roots remain physical vertices, and strictly positive even edge counts are retained.

The finite switching identity gives
\[
P(z\in C_u)=G_B(u,z)^2,\qquad
P(z\in C'_v)=G_B(v,z)^2.
\tag{TPS2}
\]
At z equal to its root, each side is one. In particular the two port-closure events
\[
E_u=\{v\notin C_u\},\qquad E_v=\{u\notin C'_v\}
\]
are independent and each has probability 1-q_B^2. All finite spin configurations have strictly positive probability, so q_B<1 and their intersection always has positive probability.

The finite two-source current partition is positive exactly when u and v have a path of positive couplings. If they are in different such components, q_B=0 and C_u and C'_v belong to disjoint deterministic vertex sets. Thus alpha_B=0. This is a direct statement under the original conditional probability law, not a limit of a quotient alpha/q.

If M=0, the graph consists of the two terminals with at most one edge. Under E_u and E_v the two specified components are the distinct singleton terminals. They cannot intersect, so alpha_B=0 whether the edge is absent, has zero coupling, or has a positive finite coupling.

For the ratio statements below define R_B=alpha_B/q_B when q_B>0, and assign R_B=0 at q_B=0. This assignment records the already-proved zero case; no normalized current source law or conditioning on a null event is introduced.

## 3. The closed-port vertex-hit bound

On E_u intersect E_v, an intersection of C_u and C'_v cannot occur at u or v. A union bound over the M other vertices, followed by deletion only of the closure indicators in each positive summand, gives
\[
\begin{aligned}
\alpha_B(1-q_B^2)^2
&=P(C_u\cap C'_v\ne\varnothing,\ E_u,\ E_v)\\
&\le\sum_{z\ne u,v}P(z\in C_u,\ z\in C'_v,\ E_u,\ E_v)\\
&\le\sum_{z\ne u,v}G_B(u,z)^2G_B(v,z)^2.
\end{aligned}
\tag{TPS3}
\]
The last equality for the unconditioned two hits uses independence of the two current experiments and TPS2. It does not assert that a port closure is independent of its own component's hit.

For each internal z, the ordinary finite zero-field GKS inequality for the two spin products sigma_u sigma_z and sigma_z sigma_v gives
\[
G_B(u,z)G_B(z,v)
\le E[(\sigma_u\sigma_z)(\sigma_z\sigma_v)]
=G_B(u,v)=q_B.
\tag{TPS4}
\]
The equality uses sigma_z^2=1. Every correlation here is nonnegative. This is a correlation inequality of the ferromagnetic spin measure; no association property of integer-current edges is used.

Combining TPS3–TPS4 and alpha_B<=1 gives the exact elementary envelope
\[
\boxed{\quad
\alpha_B\le
\min\left(1,\frac{M q_B^2}{(1-q_B^2)^2}\right).
\quad}
\tag{TPS5}
\]
It is valid also at q_B=0. If some internal vertices lie outside the positive-coupling component of the terminals, their summands vanish; counting them in M only weakens the bound. One may use the number of eligible internal vertices instead, but no reduction of that count is required below.

## 4. Optimizing the elementary envelope

Assume M>=1 and q=q_B>0. After dividing TPS5 by q, the two scalar bounds are
\[
R_B\le \min\{g(q),f_M(q)\},
\qquad
g(q)=q^{-1},\qquad
f_M(q)=\frac{Mq}{(1-q^2)^2}.
\tag{TPS6}
\]
On (0,1), g decreases strictly, while
\[
f_M'(q)=\frac{M(1+3q^2)}{(1-q^2)^3}>0.
\]
They meet at the unique point satisfying
\[
(1-q^2)^2=Mq^2.
\]
Both 1-q^2 and q are positive, so this equation is equivalently
\[
q^2+\sqrt M q-1=0,
\qquad
q_*=\frac{\sqrt{M+4}-\sqrt M}{2}=\frac1{c_M}.
\]
For q<=q_*, the smaller-bound estimate R_B<=f_M(q)<=f_M(q_*)=c_M applies; for q>=q_*, use R_B<=g(q)<=g(q_*)=c_M. This proves TPS1.

Thus c_M is the largest value of the particular envelope in TPS6. No assertion is made that an Ising network attains that envelope or that c_M is the best true network constant. In particular the separate M=0 result is alpha=0.

The function c_M increases with M and satisfies c_M>=1 for M>=0. For integer M>=1, c_M<=2 sqrt M, recovering the simpler threshold estimate in the preceding working notes. These facts follow directly from the displayed expression, with no asymptotic or numerical input.

A useful inverse implication is also literal. If R_B>=1, then TPS1 and the increasing function x-1/x on (0,infinity) give
\[
\boxed{\quad
M\ge (R_B-R_B^{-1})^2.
\quad}
\tag{TPS7}
\]
Here c_M-c_M^{-1}=sqrt M. Consequently an actual family with R_B tending to infinity must have an unbounded number of internal vertices. The statement has no content at the already-settled R_B=0 endpoint and is used only for R_B>=1.

## 5. Conditional closure corollary for bounded seed sizes

The separately frozen TPA1–TPA17 proves the following proposed composition input:

> If every two-port seed obeys alpha_i<=C q_i for one C>=1, then any finite series/parallel composition of the seeds with the specified disjoint interiors obeys alpha_B<=C q_B. A one-port decoration preserves both quantities.

That input is TPA14, with its exact conditional-law proofs in TPA4–TPA13 and its one-port discussion after TPA15. At the drafting time of this note it is awaiting its designated independent review. The claims in this section are explicitly conditional on that input; they are not represented as having already received a PASS.

Let each seed B_i have at most M internal vertices. For M>=1, TPS1 and monotonicity of c_M give alpha_i<=c_M q_i. A seed with q_i=0 satisfies that inequality by its exact zero case. If M=0, each seed has alpha_i=0, so it satisfies the same inequality with c_0=1. Since c_M>=1 in all cases, the quoted composition input gives
\[
\boxed{\quad
\alpha_B\le c_M q_B
\quad\text{for every admitted finite composition of such seeds.}
\quad}
\tag{TPS8}
\]
The composed graph can have an arbitrarily large number of vertices, cycles and composition steps. Its constant still depends only on the common internal-vertex bound of the seeds. Edge couplings and the number of seeds may vary between members of a family.

A seed may be enlarged by a finite graph which shares exactly one attachment vertex with it and has no other connection to it. All currents in the present experiment are vacuum. Restricting any one current to the seed leaves its original vacuum law: the one-vertex interface forces even parity in the attached graph and its partition factor cancels. If the two root components intersect inside the attached graph, both contain its attachment vertex and were already intersecting in the seed. The two opposite-port hit events are likewise unchanged. Hence these additions preserve q and alpha, even when their sizes and couplings vary. A finite number of such attachments, or disconnected vacuum components, can therefore be ignored when checking the retained seed size bound.

For any supplied admissible decomposition with seed bounds M_i, put M=max_i M_i after these explicitly removable decorations have been removed. If its resulting R_B>=1, the same inverse calculation as in TPS7 gives
\[
\max_i M_i\ge(R_B-R_B^{-1})^2.
\tag{TPS9}
\]
Thus divergence cannot be generated solely by increasing the depth, multiplicity or number of these operations while keeping all retained seed sizes bounded.

This is a statement about a supplied decomposition of the network. It is not a graph-minor classification or a theorem that every graph has such a bounded-seed decomposition. Replacing arbitrary edges inside a nontrivial seed by other networks is not automatically a series or parallel composition of that whole seed with another seed. No bound for that different operation is inferred here.

## 6. Consequence for the still-unpaid SOR mechanism

SOR20–SOR24 give a sufficient conditional mechanism: if an actual two-port family has alpha_B/q_B tending to infinity, an explicit weakly coupled complete-graph construction turns it into a true same-positive-source four-current counterfamily for CO1. All ordered source-pair sectors remain in that constructed experiment. SOR does not produce the required two-port family.

TPS1–TPS7 show unconditionally at the author-proof level that no uniformly bounded-vertex two-port seed family can supply that premise, irrespective of its finite nonnegative couplings. Conditional on the separate TPA input, TPS8–TPS9 also exclude arbitrary series/parallel assemblies of uniformly bounded retained seeds and their one-port decorations.

These exclusions do not show that the SOR mechanism is necessary for every possible failure of CO1. Nor do they prove that an unbounded seed family violates any inequality: growing size is only a necessary condition for the contemplated divergence. The global all-network alpha/q comparison remains unresolved.

No new four-vertex sharp comparison is attempted in this manuscript. The unreviewed five-edge formulas in the separate working file two-port-size-and-core-notes.md are not a premise, do not add any covered class here, and are not included in the proposed review object.

## 7. Provenance and original-target boundary

The actual same-law fixed-mark switching interface and finite spin GKS inequality come from the fully read prior route. In particular the SOR main, its complete designated review and this author's full reception are the following unchanged objects:

| Object | Bytes | SHA256 | Git blob |
| --- | ---: | --- | --- |
| same-source-overlap-revisit.md | 33,577 | d1a78146d5979570206f6c40c5aa07d9880ab5fa508063af727c464065e426c0 | 79851db16751bad231740225e0c1405f0baaf86b |
| same-source-overlap-revisit-review.md | 28,793 | c628268551a3bddf478882f14efc9c78b448e3be1cdc843b8f6fdfe8fb553e48 | 7682b7200faa8dae713b7f199523344eee3ad9b6 |
| same-source-overlap-revisit-acceptance.md | 3,647 | 94ce0617e771140930319d0e75c2e129da8f53a01972216cd191b8a5bb6640a1 | 77f340b75f73d9eff8bcec983af39f5ed3fce64a |

The separately frozen conditional composition input is two-port-overlap-bound-attempt.md, 26,042 bytes, 343 LF, SHA256 e7a666322e4b239ec8290c5e788ab8333e71a59c5b5f716988e7109153f51b46, Git blob 86525e222a20595249b556535ab1c679c0ffaf00. Its designated reviewer is /root/source_split_review. It was written by the present author, so this note is not an independent review of it. Its pending review status is retained rather than silently adopted as completed.

TPS1–TPS9 were derived analytically by /root/repeated_sector_bounds. The root received the first size-envelope observation and requested the bounded follow-up, but did not provide a mathematical step of this new proof. The sharp optimization of the elementary envelope is a scalar argument, not a numerical search. No simulation, current enumeration, floating-point scan, symbolic checker or old mathematical checker has been run. No frozen predecessor, TPA manuscript, review or peer-unit file has been changed.

The present q and alpha are finite auxiliary-network quantities. The source priors, currents and normalization in CO1 are different objects and are only related by the exact conditional SOR mechanism. In particular the two distinct fixed vacuum roots here are not substituted for CO1's same-source pair prior or the magnetic-response Qresp.

All statements concern finite graphs. Uniformity of the stated bounds across finite members of a family does not assert convergence of those graphs or their current laws. Couplings tending to zero or infinity along a family remain finite in every theorem application; no infinite-coupling or infinite-volume measure is silently introduced.

The original three-dimensional nearest-neighbor critical problem still requires all real Schwartz tests, in addition to any selected positive Gaussian probe. This note pays no original positive fourth amplitude, non-Gaussian limit, fixed pure-power normalization, full real-mesh uniqueness, all mixed-moment convergence, complete OS/clustering property, smooth separated kernel or finite-image Möbius/SCT covariance. The general alpha/q bound, universal same-source CO1 and the original problem remain **OPEN**.
