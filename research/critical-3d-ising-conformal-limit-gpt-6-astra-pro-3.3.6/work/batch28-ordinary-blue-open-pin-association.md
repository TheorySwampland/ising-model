# Ordinary blue association with membership and open-edge pins

Unit **Ising 3.3.6**. Author: **/root**. Date: **2026-10-12 UTC**. Complete author manuscript awaiting a separate full nonauthor review. The original non-Gaussian conformal scaling-limit problem remains **OPEN**.

## 1. Exact finite ordinary law and the result

Let \(H=(V,E)\) be a finite graph with finite nonnegative original strengths \(J_e\) and zero external field. Inverse temperature is included in \(J_e\); the original cubic specialization has \(J_e=\beta_c\). Take two independent samples \(\sigma,\sigma'\) from the original free Ising law. Set

\[
q_x=(\sigma_x-\sigma'_x)/2,\qquad
t_x=(\sigma_x+\sigma'_x)/2,\qquad
D=\{x:q_x\ne0\}.
\tag{WB1}
\]

Given the spins, append independent edge coins, with

\[
p_e=1-e^{-4J_e}.
\tag{WB2}
\]

The q-blue edge \(\omega^-_e\) is open with probability \(p_e\) if its endpoints carry equal nonzero q signs, and otherwise is closed. Independently use the same rule for the t-blue edge \(\omega^+_e\). Because a site belongs to just one sign sector, the two colors cannot have incident open edges at the same site. Separate coins can be supplied for the two colors even though an edge cannot be eligible for both. Write \(\mathbb P_H\) for this **ordinary** pair-plus-coins law. There is no root, current source, endpoint bias or magnetic tilt.

Fix disjoint site sets \(U_-,U_+\subset V\), and edge sets \(F_-,F_+\subset E\). Condition on

\[
\mathcal P=
\{U_-\subset D,\ U_+\subset D^c,
\ \omega^-_e=1\ (e\in F_-),
\ \omega^+_e=1\ (e\in F_+)\}.
\tag{WB3}
\]

We require \(\mathbb P_H(\mathcal P)>0\). In particular, the forced endpoint sets

\[
M_-=U_-\cup V(F_-),\qquad M_+=U_+\cup V(F_+)
\tag{WB4}
\]

are disjoint, and all forced-open edges have positive strengths. Empty sets of pins are allowed. The theorem does **not** condition any blue edge to be closed.

Use the following order on triples:

\[
(D,\omega^-,\omega^+)\preceq
(\widetilde D,\widetilde\omega^-,\widetilde\omega^+)
\quad\Longleftrightarrow\quad
D\subset\widetilde D,\quad
\omega^-\le\widetilde\omega^-,\quad
\omega^+\ge\widetilde\omega^+.
\tag{WB5}
\]

**Finite theorem.** Under \(\mathbb P_H(\cdot\mid\mathcal P)\), any two real increasing functions \(f,g\) for WB5 satisfy

\[
\operatorname{Cov}(f,g\mid\mathcal P)\ge0.
\tag{WB6}
\]

The configuration space is finite, so these real functions are bounded. In particular, each individual color marginal is associated, and if \(A\) is an increasing q-blue test and \(B\) an increasing t-blue test, then

\[
\operatorname{Cov}(A(\omega^-),B(\omega^+)\mid\mathcal P)\le0.
\tag{WB7}
\]

The theorem also holds for bounded cylinder tests in the actual infinite critical free-state construction, with any fixed finite positive-probability pins of WB3. Monotone limits of cylinder tests inherit it when their expectations and products converge, for example for bounded monotone limits. The finite theorem, not an unproved infinite conditional-state identification, supplies this passage.

This identifies an available association class after the B26 finite-path strong-FKG obstruction. It is a direct development of the classical duplicate-sector partition mechanism and finite FK association, with explicit open-pin conditioning. No historical priority is claimed for those methods or for ordinary association.

## 2. Conditional sectors and exact partition factors

Use normalized spin counting measure and write

\[
Z_A(K)=2^{-|A|}\sum_{s\in\{-1,1\}^A}
\exp\left(\sum_{e\in E(A)}K_es_us_v\right),\qquad Z_\varnothing=1.
\tag{WB8}
\]

The elementary bijection WB1 gives the exact exponent

\[
\sum_eJ_e(\sigma_u\sigma_v+\sigma'_u\sigma'_v)
=2\sum_eJ_e(q_uq_v+t_ut_v).
\tag{WB9}
\]

Conditional on \(D=A\), the signs in the two sectors are independent free zero-field Ising systems on \(A\) and \(A^c\), each at strength \(2J\). Counting the \(2^{|V|}\) sign assignments for each allocation in the original pair with prefactor \(2^{-2|V|}\) yields

\[
\rho_H(A)=\mathbb P_H(D=A)
=\frac{2^{-|V|}Z_A(2J)Z_{A^c}(2J)}{Z_V(J)^2}.
\tag{WB10}
\]

Every allocation has positive probability. The conditional coin rule WB2 is exactly Edwards–Sokal for those two sectors: each conditional edge law is free FK with cluster weight 2. These statements are finite algebra, also recorded in the earlier GS construction. They do not say that the blue marginal after forgetting A is a single FK law.

For \(F\subset E(A)\), define the equality-constrained normalized partition

\[
Z_A^{F}(2J)=2^{-|A|}\sum_s
e^{\sum_{e\in E(A)}2J_es_us_v}
\prod_{\{u,v\}\in F}\mathbf1_{\{s_u=s_v\}}.
\tag{WB11}
\]

Given A, independence of the eligible edge coins gives

\[
\mathbb P_H(\omega^-_e=1\ \forall e\in F\mid D=A)
=\left(\prod_{e\in F}p_e\right)
\frac{Z_A^{F}(2J)}{Z_A(2J)}.
\tag{WB12}
\]

If an endpoint lies outside A the left side is zero; we apply WB12 only with all endpoints in A. The same formula holds for the t sector on \(A^c\). Thus the exact posterior allocation law under WB3 is

\[
\rho_H^{\mathcal P}(A)=
\frac{\mathbf1_{\{M_-\subset A\subset V\setminus M_+\}}
Z_A^{F_-}(2J)Z_{A^c}^{F_+}(2J)}
{\displaystyle\sum_{M_-\subset B\subset V\setminus M_+}
Z_B^{F_-}(2J)Z_{B^c}^{F_+}(2J)}.
\tag{WB13}
\]

The common factors \(2^{-|V|}/Z_V(J)^2\) and \(\prod_{F_-\cup F_+}p_e\) cancel. This cancellation occurs after the actual ordinary law and its pins are specified; it is not a choice of a new domain law. Forced-open edge sets with cycles cause only redundant equality constraints and do not alter the formula.

## 3. Why the open-pin allocation law is FKG

We first supply the finite partition inequality used here, rather than relying on damaged typeset indices in a primary renderer. For arbitrary finite nonnegative pair strengths K, normalized partitions satisfy

\[
Z_A(K)Z_B(K)\le Z_{A\cup B}(K)Z_{A\cap B}(K).
\tag{WB14}
\]

To prove it, put \(C=A\cap B\), \(X=A\setminus B\), \(Y=B\setminus A\). Work temporarily with unnormalized partitions. In the graph on \(C\cup X\cup Y\), keep all other interactions and multiply the C–Y and X–Y interactions by \(s\in[0,1]\); on \(C\cup Y\), multiply the C–Y interactions by the same s. Define

\[
\mathcal L(s)=\log Z_{CXY,s}-\log Z_{CX}
-\log Z_{CY,s}+\log Z_C.
\tag{WB15}
\]

At \(s=0\), Y is independent of CX in the first graph and independent of C in the third, so \(\mathcal L(0)=0\). The derivative contributed by a C–Y edge is its nonnegative strength times the difference between its correlations in CXY and CY at the same s. Finite GKS makes that difference nonnegative, since the former is obtained by adding X and its nonnegative interactions. An X–Y edge contributes only its strength times its correlation in CXY, also nonnegative by GKS. Hence \(\mathcal L(1)\ge0\). The powers of two cancel because \(|A|+|B|=|A\cup B|+|A\cap B|\), proving WB14 for normalized partitions. Empty pieces and zero strengths are included.

For fixed F whose endpoints are required to belong to A, the constrained partition is the finite limit

\[
Z_A^{F}(2J)=\lim_{\lambda\to\infty}
e^{-\lambda|F|}Z_A(2J+\lambda\mathbf1_F).
\tag{WB16}
\]

Indeed, each edge contributes \(e^{\lambda(s_us_v-1)}\), which tends to its equality indicator. This holds also for redundant cycle edges. On any interval of allocations that all contain \(V(F)\), WB14 applies before the limit and the normalizing multiplier in WB16 is constant in A. Consequently \(A\mapsto Z_A^F(2J)\) is log-supermodular on that interval.

Apply this fact to the first factor of WB13. For the second factor use complements, which interchange intersection and union and leave the product inequality unchanged. Their product is log-supermodular on the finite lattice

\[
\mathcal I=\{A:M_-\subset A\subset V\setminus M_+\}.
\tag{WB17}
\]

All its weights are positive: assigning one common sign to every component of each prescribed equality graph is possible. Thus the finite FKG lattice theorem gives positive association under \(\rho_H^{\mathcal P}\). Membership pins alone are the case \(F_-=F_+=\varnothing\). The statement is about this posterior **allocation** law, not the lattice condition for the full blue-edge marginal.

## 4. Conditional pinned FK kernels and their order

Given A and WB3, the two sector edge laws remain independent. The first is free FK on A conditioned on \(F_-\) open; the second is free FK on \(A^c\) conditioned on \(F_+\) open. This follows either from the two independent conditional sectors and coins, or directly from the product in WB12. Conditioning one sector's event does not introduce dependence between the two kernels once A is fixed.

A finite FK law conditioned on fixed edges F being open is the FK law on the graph with F contracted, keeping those edge coordinates fixed at one. Loops and parallel edges after contraction are allowed. In its remaining coordinates, one-edge conditional probabilities are

\[
\phi(\omega_e=1\mid\omega_{E\setminus\{e\}})=
\begin{cases}
p_e,&\text{the endpoints are already connected after the fixed wiring},\\
p_e/[p_e+2(1-p_e)],&\text{otherwise}.
\end{cases}
\tag{WB18}
\]

The formula follows by comparing the two FK weights: opening the edge either changes the component count by zero or by minus one. Both branches increase in \(p_e\), and the first is at least the second. Ordered common-uniform heat-bath updates therefore preserve the edge order under increased parameters or additional wiring. For strictly interior parameters, the finite chains are irreducible and converge to their unique FK laws. Zero parameters follow by finite continuity; already forced edges are contracted first. This proves the inhomogeneous version of the standard finite FK comparison needed here.

Finite FK is associated for cluster weight 2, including fixed contractions. One direct operating proof conditions it on a nonempty increasing event and runs the upper common-uniform chain from all open. Its upward-closed support is connected through the all-open configuration; when an open value is forced by the event the conditional opening probability becomes one, and otherwise WB18 applies. The ordered comparison therefore proves that conditioning on the increasing event raises every increasing expectation. This is the FKG covariance inequality. Nonnegative and then arbitrary bounded increasing functions follow from their level sets and additive constants. Again finite continuity handles zero parameters. This is the classical finite proof recorded in [FK], not a blue-marginal identification.

For \(A\subset B\) in \(\mathcal I\), embed the q-sector graphs on the same ambient V, fixing every unavailable edge to zero and using the same contraction \(F_-\). Isolated extra vertices contribute a constant component-count factor that cancels from the law. Enlarging A to B increases the remaining edge parameters from zero to their prescribed values, so WB18 gives

\[
\phi_{A,2}^{\mathrm f}(\cdot\mid F_-\text{ open})
\preceq_{\rm st}
\phi_{B,2}^{\mathrm f}(\cdot\mid F_-\text{ open}).
\tag{WB19}
\]

The forced endpoints are in both graphs by WB17. In the t sector the inclusion reverses, because \(B^c\subset A^c\), with the same fixed contraction \(F_+\). Taking independent ordered couplings in the two sectors yields a conditional product kernel \(K_A\) which is stochastically increasing in A for the mixed order WB5.

Each \(K_A\) is associated in that mixed order. Reversing all edge coordinates of one associated law preserves association, since two decreasing functions have the same nonnegative covariance as their negatives. Products of independent associated laws are associated: condition first on one factor, use its association, and then apply association in the other factor to the increasing conditional means. This two-step argument applies to any bounded mixed-order test of both sectors, not only to factored functions.

## 5. Total covariance and pin-by-pin consequences

For increasing f and g in WB5, define \(\bar f(A)=E_{K_A}f(A,\omega^-,\omega^+)\), and similarly \(\bar g\). The coupling just proved, and monotonicity of f in its first coordinate, show that both conditional means increase with A. The exact total-covariance decomposition is

\[
\operatorname{Cov}_{\mathbb P_H(\cdot\mid\mathcal P)}(f,g)
=E_{\rho_H^{\mathcal P}}\operatorname{Cov}_{K_A}(f,g)
+\operatorname{Cov}_{\rho_H^{\mathcal P}}(\bar f,\bar g).
\tag{WB20}
\]

The first term is nonnegative by the conditional product association; the second is nonnegative by WB17's allocation FKG. This proves WB6. Taking f to be a q-blue increasing test and g to be minus a t-blue increasing test gives WB7. Taking no pins proves the ordinary single-color association claimed at the beginning.

There is also an exact comparison when pins are **added**, within the same original physical law. Under any existing positive-probability pin event WB3, let E prescribe additional q-blue edges to be open and additional sites to belong to D. Its indicator is increasing in WB5. When \(\mathbb P_H(E\mid\mathcal P)>0\), WB6 gives

\[
E[f\mid\mathcal P,E]\ge E[f\mid\mathcal P]
\quad\text{for every mixed-order increasing }f.
\tag{WB21}
\]

Additional t-blue open pins and sites required to lie in \(D^c\) instead form a decreasing event and reverse this inequality. This is a comparison of the specified conditional laws of one fixed original model. It is not a comparison of two different original models under an exterior coupling change. Blue closed-edge conditions are absent from both deductions.

## 6. Actual infinite critical free-state passage

Now take the specified original critical zero-field free state on \(\mathbb Z^3\), its ordinary two independent replicas, and the WB2 edge coins. This is the same ordinary colored construction used in GS and BT, with both q and t colors retained. Let finite free boxes H exhaust the lattice. Original finite-dimensional spin convergence, independence of the replicas and the local coin rule imply convergence of every cylinder probability of \((D,\omega^-,\omega^+)\).

A fixed finite compatible pin event WB3 has a positive limiting probability. To see this directly, choose a compatible spin-pair pattern on its finitely many constrained vertices, using constant signs on the forced equality components. Every such finite spin pattern has positive conditional probability uniformly over outside spins: only finitely many finite-strength incident edges enter its finite-volume conditional Boltzmann weights. The same positive lower bound holds in the finite free boxes and in their original infinite free-state limit. Multiply the two replica bounds and the finitely many positive forced-open coin probabilities. This pays the pin denominator without a tail-state or ergodicity assumption.

If f and g are bounded cylinder functions, all four expectations in the conditional covariance can therefore be passed to the limit, with the positive pin denominator retained. Applying WB6 in each sufficiently large H proves

\[
\operatorname{Cov}_{\mathbb P_{\infty}}(f,g\mid\mathcal P)\ge0
\quad\text{for bounded mixed-order increasing cylinder }f,g.
\tag{WB22}
\]

The same argument passes WB7 and WB21. Bounded monotone limits of cylinder tests then follow by bounded convergence, including their products. No assertion for a more general limiting operation is needed here. This proof never assumes uniqueness of a Gibbs state at \(2\beta_c\) on an arbitrary infinite allocation, nor that allocation clusters are finite. The infinite conditional FK law does not have to be identified anew to pass the finite association inequality.

## 7. Strong-FKG boundary and remaining research scope

The existing B26 SF theorem is compatible with WB6 and WB22. On the actual finite free four-vertex path, write \(\zeta=\tanh J\in(0,1)\) and let A,B,C denote its successive q-blue edge indicators. SF proves

\[
\operatorname{Cov}(A,C\mid B=0)
=-\frac{\zeta^3(1-\zeta)^2}{2(2-\zeta)^2}<0.
\tag{WB23}
\]

This pin is excluded from WB3. Ordinary association need not survive conditioning an edge to be closed. The present theorem does not assert the FKG lattice condition for the joint triple or the blue marginal, does not satisfy the full all-other-edges monotonicity hypothesis of DIV by implication, and does not decide strong FKG for the actual infinite critical blue marginal.

The physical reason the proof treats open pins differently is explicit in WB11–16: an open pin inserts a same-sign equality and has a positive-strength limiting realization inside its forced sector. A closed blue pin retains the interaction of the underlying spin pair; it is not a deleted physical edge. The exact finite-path calculation in SF already shows that one cannot silently extend this open-pin posterior construction to arbitrary closed pins.

The original independent-domain comparison problem also remains separate. An exterior physical coupling change modifies \(\rho_H\); WB20 proves association inside each fixed posterior law. It does not stochastically order those different allocation laws, whose zero-field one-site membership marginals are always one half. No general cyclic native-loss comparison, polynomial ordinary blue arm bound, positive revealed covariance, critical exponent, full-mesh uniqueness or conformal limit follows from this paper alone.

## 8. Sources and formation

[L] J. L. Lebowitz, [GHS and other Inequalities, CMP 35 (1974), 87–92](https://sites.math.rutgers.edu/~lebowitz/PUBLIST/jll.pub_101.pdf). Root read the complete returned renderer LF0–201, including the duplicate-sector factorization and set-partition argument. Several formula glyphs are damaged, and returned screenshot references had no image payload. The classical finite GKS/FKG inputs and duplicate-method attribution are retained; WB8–20 give this manuscript's particular finite formulas and complete operating proof. No PDF-byte identity, visual-page audit, or new classical-method priority is claimed.

[FK] H. Duminil-Copin, [2017 PIMS lectures](https://www.ihes.fr/~/duminil/publi/2017PIMS.pdf), finite Lemma 1.5 and Theorem 1.6. Root read the complete operating proof, renderer LF650–889, with adjacent finite coupling and context through LF979. This URL's renderer reports 102 pages / 8845 lines. The prospective reviewer independently prepared the related author-hosted `2017_PIMS.pdf` version, reported as 101 pages / 8797 lines; that is a separate source version, not a byte-identity assertion. WB18–19 write the required finite inhomogeneous/contraction argument directly. No full-lecture reading is claimed by root.

[GS] Ising 3.3.6, [B25 complete ordinary Gaussian-domain construction](https://github.com/TheorySwampland/ising-model/blob/caa91ce1cf9ef2bfb3d282befe9c7894eb095a3c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch25-gaussian-domain-reveal.md), together with its complete paired review. Root's prior complete source/development and reception reads are retained at their exact byte identities. GS identifies the original law and supplies context; the finite identities and the cylinder-limit association used here are proved above. No new independent GS vote is supplied by this author or by its other prior author.

[SF] Ising 3.3.6, [B26 finite-path strong-FKG boundary](https://github.com/TheorySwampland/ising-model/blob/43c18c3e168d3ccb5f65cf6a1e1b3ed02f383a70/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch26-blue-fkg-boundary.md), together with its complete paired review. The complete previously read frozen texts are retained. WB23 imports precisely the original finite-path calculation; no infinite strong-FKG conclusion is added.

The source ledger records exact canonical copies, original read scopes and the prospective reviewer's source-only preparation. Root alone developed the new argument. No prospective reviewer saw this manuscript or its candidate formulas before the author freeze. Earlier source authorship or review roles must be disclosed separately in the eventual full nonauthor review.

No mathematical program, enumeration, simulation, fit or numerical scan was used. Python, if used for formation, is invoked only through uv for byte/hash/LF and JSON bookkeeping. This manuscript adds no edits to a frozen earlier source, another unit or the Forum. The later author freeze binds this complete text and its source records; independent review remains a separate required step.
