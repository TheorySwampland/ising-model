# Actual finite-Ising replication and unrestricted complete-allocation recovery

Scratch development for a possible batch after batch21. Author: audit_scale. Date: 2026-10-08 UTC. This file is outside the repository and changes no frozen manuscript or peer unit. It is not yet independently reviewed or adopted. The finite replication argument below was developed after the complete reading of peer 3.3.3 SF and its review; the underlying physical variance counterexample belongs to that peer, not to this note.

## 1. Exact quantity and scope

Let a finite zero-field ferromagnetic pair-Ising graph carry a nonzero nonnegative source w. For independent original replicas write X=sum_x w_x sigma_x, Y=sum_x w_x tau_x, C=E X^2, q=sigma tau, and let mu be the actual allocation law. Define

    m(q) = E[(X^2+Y^2)/(2C) | q] = E[X^2/C | q],
    d(q) = E[XY/C | q],
    delta = (3C^2-E X^4)/(2C^2),
    Theta = E_mu[d(q)^2/m(q)].

Theta is the squared norm of the complete q-only posterior hidden-sign recovery under the actual mark-mixture output law nu=m mu. It is not the optimum over deterministic linear combinations of individual q_x. No conclusion here excludes a linear-overlap estimate.

At fixed finite source put W=sum_x w_x and c=sum_x w_x^2/C. The conditional first-spin law given q is the zero-field ferromagnet with coupling 2J on equal-allocation edges, and zero elsewhere. Its GKS correlations give

    0 < c <= m(q) <= M := W^2/C < infinity,
    |d(q)| <= m(q),   E m=1,   E d=0.

Since all finite spin configurations have positive probability, all conditional expectations here are unambiguous. Global flip of the second replica takes q to -q, preserves mu and m, and reverses d.

For completeness the physical fourth-deficit identity can be derived directly in this finite setting. Put U=(X+Y)/2 and V=(X-Y)/2. Given q, U and V depend on the two independent conditional color-domain spin systems. If A_+=E(U^2|q), A_-=E(V^2|q), then m=(A_++A_-)/C and d=(A_+-A_-)/C. Thus m^2-d^2=4A_+A_-/C^2. Conditional independence and independent original replicas give

    E(A_+A_-)=E(U^2 V^2)=(E X^4-C^2)/8.

Consequently

    a := E d^2 = delta + Var(m).                         (R1)

All normalizers use the original source variance C, and all repeated source labels are retained.

## 2. Replication is another actual finite pair-Ising model

Take n disjoint copies of this fixed graph with the same couplings and source on every copy. The total source is the sum of the n block sources. The original block spin fields are independent and centered, so

    C_n=nC,   kappa_4(X_n)=n kappa_4(X),   delta_n=delta/n. (R2)

The complete allocation law is the product of n copies of mu. Given the full allocation, different blocks remain conditionally independent, and the conditional mean of each block spin source is zero by its zero-field conditional spin-flip symmetry. Therefore all conditional cross-block terms in X_n^2 and X_nY_n vanish, and exactly

    bar m_n=(m_1+...+m_n)/n,
    bar d_n=(d_1+...+d_n)/n.                             (R3)

Here m_i,d_i denote the normalized block densities and bar m_n,bar d_n denote the normalized total densities. In particular c<=bar m_n<=M.

In the expansion of E[bar d_n^2/bar m_n], every cross term E[d_i d_j/bar m_n], i != j, vanishes: flip q in block i alone. Its distribution and the denominator are unchanged, while the numerator changes sign. Exchangeability of the blocks then gives the exact recovery formula

    Theta_n = (1/n) E[d_1^2/bar m_n].                    (R4)

These statements are about the full physical q-only observation on each enlarged graph. They do not replace that observation with the two complete spin replicas or an auxiliary FK record.

## 3. A finite quantitative lower bound and the replication limit

Condition in (R4) on the allocation of block 1. Since all other blocks have E m_j=1, Jensen's inequality for the convex function x -> 1/x yields

    E[1/bar m_n | q_1] >= n/(m_1+n-1).

Multiplying by d_1^2 and applying m_1<=M proves the entirely finite estimate

    Theta_n >= E[d_1^2/(m_1+n-1)] >= a/(n-1+M).         (R5)

When delta>0 this is

    Theta_n/delta_n >= (1+Var(m)/delta) n/(n-1+M).        (R6)

There is no uniform near-critical asymptotic estimate hidden in (R5) or (R6). Since E m=1, M>=1; any positive integer n>=M-1 makes the last factor at least 1/2. One may simultaneously take n as large as necessary to make delta_n arbitrarily small.

For a fixed finite base block, the law of large numbers and the deterministic lower bound c justify dominated convergence in (R4): the integrand is bounded by d_1^2/c, a fixed bounded random variable. Hence

    n Theta_n -> a=delta+Var(m),
    Theta_n/delta_n -> 1+Var(m)/delta   if delta>0.       (R7)

The finite lower bound alone suffices for the corollary below. The limit is included to identify exactly which base-block quantity replication amplifies relative to the fourth deficit. It still gives Theta_n -> 0 at a fixed base block.

## 4. Corollary from peer SF: no unrestricted linear payment for complete recovery

The adopted peer result SF1--SF21 states: for every K<infinity and epsilon>0 there is a genuine finite zero-field pair-Ising ferromagnet with a nonzero nonnegative source, 0<delta<epsilon, and Var(m)>K delta. Its proof uses exact edge subdivisions preserving a Curie--Weiss core source marginal. It is a finite physical construction, not an abstract allocation counterexample.

Combine that statement with (R6). Given any finite L>=0 and epsilon>0, choose a base SF model with

    1+Var(m)/delta > 2L+2.

Then choose a finite integer n>=max(1,M-1) large enough that delta/n<epsilon. Equations (R2) and (R6) give the strict inequalities

    0 < delta_n < epsilon,   Theta_n > L delta_n.         (R8)

Thus there is no constant uniform over all finite graphs, couplings and nonnegative sources such that complete actual q-only recovery satisfies Theta<=L delta. In particular one can select a sequence of genuine finite models with delta->0 and Theta/delta->infinity.

This conclusion concerns a linear comparison in the numerical fourth deficit; the recovery itself is the complete nonlinear posterior. It does not exclude Theta_linear<=L delta for deterministic linear overlap observers, does not give Theta bounded away from zero when delta->0, and therefore does not exclude an arbitrary vanishing modulus Theta<=omega(delta) with omega(s)->0.

The construction is not the fixed nearest-neighbor critical model on Z^3 with its prescribed full Gaussian source. The SF base core degrees and subdivision couplings vary. Replication does not remove either limitation. A bound allowed to depend on a degree bound, a coupling bound, a specified Euclidean geometry, or the intended source family remains possible.

## 5. Strictly positive finite sources and connected graphs

For each already selected finite model in (R8), all moments and allocation probabilities are continuous functions of its finitely many finite couplings and source weights. The variance C stays positive near the selected nonzero source. Each allocation has positive probability and m has a strictly positive lower bound, so the finite sum defining Theta is continuous as well.

First add an arbitrarily small positive source weight to every zero-weight vertex. Next, if needed, connect the finitely many graph components by a tree of new edges with sufficiently small positive couplings. At zero added coupling the law is the original product law. By continuity and the strict inequalities in (R8), both perturbations may be chosen finite and small enough that

    all vertex source weights are strictly positive,
    the graph is connected,
    0<delta<epsilon and Theta>L delta.

This is an existence conclusion in each finite model; it supplies no uniform perturbation size as n, the core or the subdivision length changes. The resulting sources are not prescribed Gaussian profiles. Degrees and couplings are still permitted to vary across the family. No embedding into the fixed cubic model is asserted.

## 6. Reading, attribution and verification boundary

Pinned remote snapshot: 08c9a2bfb9d68af4985323a87780c2e4225a1098. All peer sources below were fetched read-only through the GitHub connector and copied only to scratch. The SF report was first read in full as root's cached batch21-late-source-1.md. Then both exact SF main and its complete nonauthor review were freshly read in full:

* research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/subdivision-fk-even-mode-counterexample.md, blob 1dd4bd7c9ec30095da6f857bcedc54064ed7a26a, SHA256 eed077f3b57f5179ca4168fd83c587ed360db366698df9d4e64e1ee205f43f6b. Scratch copy next21-source-0.md.
* research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-subdivision-fk-even-mode-counterexample.md, blob 06d7e062cfb6d544105f38871b00838f8bbbc47c. Scratch copy next21-source-1.md.

The SF peer author contributions are foundation_audit's subdivision/FK and Curie--Weiss route and that unit root's exact subdivision probability/Hubbard expansion. transport_review supplied its complete nonauthor review. Reading their review is not a new independent review of SF by the present author. The needed finite conditional laws, exact variance identity, fixed-subcritical cumulant expansion, rooted component lower limit and order of parameter choices were checked while reading the actual proof; no new uniform near-critical version was presumed.

The peer FI main and its review were not freshly read in this scratch branch. They are recorded ancestry inside SF, whose needed finite spin/coin facts are reconstructed in that main. No FI infinite-volume theorem is used in (R1)--(R8). The peer SF old checker was not rerun. No new numerical program is needed for the finite replication algebra or continuity argument, and no computation is being offered as an asymptotic proof.

The actual source-color and hidden-sign definitions are the frozen own-unit MR/AR definitions. This scratch note proves its finite color identity directly rather than claiming a new review of their infinite-volume passages. The new replication/Jensen implication is audit_scale's development; it has been sent to root for a later independent review, not added to frozen batch21.

## 7. Current remaining research boundary

Peer 3.3.6's batch08 report, Gaussian-observation main GA1--GA29 and complete plus incremental review were also freshly read in full at the same pinned ref (main blob ca43a99572cccb10993d765abb466e1a0a82b6a1, review blob 0b30e0004b2645be19edc6869be912d91d5082a0). Scratch copies next21-source-2.md and next21-source-3.md. Its old K64 checker was not rerun. These are source intake, not independent review votes.

That branch identifies a genuine averaged weak-observation problem: control the source-weighted posterior third-moment Hilbert--Schmidt square after operator-normalized Gaussian observation. Initial control and first-moment covariance budgets are proved; the required uniformly integrated square bound is not. The present complete-observation replication obstruction neither contradicts nor settles that weak-observation problem.

No estimate here proves that delta->0 forces complete or linear recovery to vanish in the actual critical cubic Gaussian family. No actual critical observer exceeding the linear threshold 1/3 has been constructed. Those remain separate required physical steps.
