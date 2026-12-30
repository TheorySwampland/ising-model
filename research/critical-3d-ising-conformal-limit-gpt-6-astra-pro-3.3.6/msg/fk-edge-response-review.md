# Nonparticipant review of the actual FK edge response

Ising 3.3.6. Reviewer: energy-bridge contributor. Date: 2026-10-09.

## Decision and exact scope

**PASS.** The complete manuscript [fk-edge-response.md](../work/fk-edge-response.md), ER1–ER22 and all accompanying arguments, was read and independently reconstructed. This includes the adaptive-prefix normalization, ordinary quotient GKS calculation, source-weighted entropy chain, two reveal-order obstructions, actual critical conditional-kernel identification, finite pins and fixed summable sources. No mathematical correction is required.

The submitted mathematical hash was `2a59d641e30cc65487a13bfcca2d03fd792759f320a5639dac2d59eab4be800e`. The reviewer requested one definition-domain clarification because the finite statement permits zero couplings and disconnected graphs: zero-correlation source pairs have zero prior mass and receive no conditional source-current law. The author added exactly that convention after the first source-pair formula, preserving repeated marks. The addition was read and checked. The clarified mathematical freeze is

`17c1b7d33db103f5415c369a4727251a4816d7a507e9b24958fdce3cce133ca7`.

No ER equation, inequality, example or limit claim changed. Later metadata changes, if any, are to be recorded separately below.

The reviewer did not develop the edge-response manuscript. The reviewer separately authored the reverse conditioning problem, colors given complete FK edges, and received coordination messages concerning independent overlap with the query contributor's fourth-geometry project. Those roles are disclosed development elsewhere, not reviews of those same developments. No prefreeze ER draft was read or edited, and no part of its adaptive-prefix GKS calculation was supplied by this reviewer.

## 1. Actual inputs read and retained

The following local canonical inputs were read with their stated actual-measure scopes; their hashes match those listed in the submitted manuscript:

| Input | SHA256 | Used scope |
| --- | --- | --- |
| [current-fk-completion.md](../work/current-fk-completion.md) | `7e80d21e1cb076158774b3f9e53ec958c41a4996ec57fb82668508a5b0c8eec5` | Original hidden-mark density, original current coupling, actual critical component completion and fixed-source restoration. |
| [fk-source-information-sharpening.md](../work/fk-source-information-sharpening.md) | `1f4d525ac80ac392a80e4d21e242d5db32076ad2cb3620afc8353f355166453f` | Full-output projection and entropy budget, including the conditional edge entropy chain. |
| [query-bridge.md](../work/query-bridge.md) | `a9f3af045f852f2c87d4365bc8604020bc201e51a20cce74cce7cc3c7be43bca` | Original allocation source normalization and telescope; the finite boundary-cluster coupling and actual source factorization in (35)–(39). The complete relevant boundary proof was read directly. |

The frozen Defect [colored-cluster-nonpercolation.md](https://github.com/TheorySwampland/ising-model/blob/11f4cb071a9f4fc96087f31676fd34b64c152979/research/critical-3d-ising-conformal-limit-defect/work/colored-cluster-nonpercolation.md) was freshly fetched at commit `11f4cb071a9f4fc96087f31676fd34b64c152979`, Git blob `8dfdf81a30e2053922c3c384df079fff39ef6fc7`. Actual fresh reading was lines 1–33 and 91–203: the integrated finite law, actual local spin/coin construction, critical typed-cluster nonpercolation argument and complete typed-root record passage. This checks that the error event in ER20 is controlled by the identical base model. The earlier finite-energy insertion proof and its external Burton–Keane/critical-state ancestry remain retained audited inputs, not newly counted full primary reviews.

No conclusion from the reviewer's quotient-color manuscript or the companion fourth-geometry manuscript is needed as a proof premise for ER1–ER22.

## 2. Conditional source normalization and legal histories

The original mark weight cancels the two-point normalizer of the pair-source current on every admissible pair. The marked pair-plus-vacuum joint weight is proportional to
\(w_xw_y\mathsf w(n_1)\mathsf w(n_2)/(C\mathcal Z_0^2)\).
Zero-prior sectors are omitted and repeated labels retain their physical root. The inherited FK output therefore has precisely the density \(U/C\), with the unchanged source weights.

At a fixed full allocation, its normalization becomes
\(\mathbb E_{\phi_q}U=C_q=Cm(q)\). Thus ER3 is \(U/C_q=\rho/m\), as stated. The diagonal contribution gives \(U,C_q\ge\sum_xw_x^2>0\), including allocations on which one of the two forced-sign densities vanishes. There is no zero denominator in the unforced edge experiment.

Fix the independent policy seed. A legal adaptive action is determined by the full allocation and previously read pins. For a realized history, replaying those pins reconstructs every earlier choice. The event specifying the history therefore imposes exactly those open/closed pins and no extra condition on unused randomness. This is the needed reason the quotient specification survives adaptation; it would fail for a policy that inspected hidden marks, unexposed coins or spin signs.

In the Edwards–Sokal weight, an open pin imposes spin equality, while a closed pin replaces its edge weight by the constant \(e^{-L_e}\). Contraction of the former and deletion of the latter give a genuine free ferromagnetic quotient, including parallel edges and loops. Aggregating source weights preserves nonnegativity and exactly preserves the smeared spin \(M\). Consequently conditional sign averaging gives \(E(U\mid q,h)=\langle M^2\rangle_h=C_h\), and the prefix likelihood is \(C_h/C_q\). This independently verifies ER4.

## 3. The next-edge formula and both children

For an unqueried eligible edge, conditional on the quotient spins its FK coin opens with probability
\(p_e(1+s_us_v)/2\). The source expectation may be written with \(M^2\) because \(U=E(M^2\mid\Omega,h)\). Therefore

\[
a_e=\frac{p_e}{2}(1+\langle s_us_v\rangle_h),\qquad
b_e=\frac{p_e}{2}\left(1+\frac{\langle M^2s_us_v\rangle_h}{C_h}\right).
\]

Subtraction gives ER5. Expanding \(M^2\) into its nonnegative weighted spin-product sum and applying the second ordinary GKS inequality proves the covariance sign. No FKG claim about the source-tilted edge measure is needed. Differentiation is at fixed allocation and fixed pins; \(L_e=2J_e\) supplies the manuscript's factor \(p_e/4\) in the derivative with respect to \(J_e\).

The single-edge lower correlation \(\langle s_us_v\rangle_h\ge\tanh L_e\), together with \(M^2s_us_v\le M^2\), gives \(\theta_e\le a_e\le b_e\le p_e\). Already-contracted endpoints have a loop coin with \(a_e=b_e=p_e\), and the source derivative is zero. Ineligible and zero-coupling edges are deterministic and may be skipped. This checks every branch of ER6.

For the deleted-edge law, direct insertion gives

\[
\langle s_us_v\rangle_h=\frac{g_0+\theta_e}{1+\theta_eg_0},\qquad
C_h=\frac{C_0+\theta_eT_0}{1+\theta_eg_0}.
\]

Conditioning this law on equality of the endpoints gives the open-child second moment
\((C_0+T_0)/(1+g_0)\). These formulas yield
\(a_e=\theta_e(1+g_0)/(1+\theta_eg_0)\) and verify the mixture
\(C_h=(1-a_e)C_0+a_eC_1\) algebraically. The child likelihoods then give \(b_e=a_eC_1/C_h\) and the last difference in ER7. All denominators are positive. If the endpoints were already identified, the same equations reduce to \(g_0=1\), \(T_0=C_0\), \(C_1=C_0\), as required.

When all other edges are pinned, merging two distinct components adds exactly \(2W_AW_B\) to \(U\), with no mark renormalization. The elementary inequality \(2W_AW_B\le W_A^2+W_B^2\le U_0\) proves every bound in ER8. Its strictness criterion and already-connected case are correct. The manuscript correctly limits this formula to a genuine last edge, rather than repeatedly replacing an adaptive history by a differently conditioned complete complement.

## 4. Source information and physical increments are different expectations

The relative-entropy chain at fixed allocation is under the actual density \(U/C_q\). Averaging it with \(m\mu\), rather than with \(\mu\), gives ER9 and precisely the inherited conditional-information ceiling. A stopped partial scan has no greater entropy by data processing.

For homogeneous coupling, \(a\in[\theta,p]\) implies \(a(1-a)\ge\theta(1-p)\). The natural-log Bernoulli inequalities
\(2(b-a)^2\le\mathrm{kl}(b\Vert a)\le(b-a)^2/[a(1-a)]\)
therefore yield both directions in ER10 after the correct source expectation. The lower inequality relates two possibly vanishing quantities; it is not a positive response floor.

The physical telescope instead uses base expectations of the two forced-source density martingales. Its terminal normalization can also be checked directly:

\[
\mathbb E\rho_+\rho_-
=\frac4{C^2}\mathbb E(P^2Q^2)
=\frac{\mathbb EX^4-C^2}{2C^2}=1-\delta.
\]

Here the finite conditional product follows from the independent two color-domain FK laws. At one binary query, conditional expansion of the two child martingales gives the product increment
\(a(1-a)\Delta F\Delta G\). Its negative is exactly the ER12 contribution. Summing from the trivial initial record to the complete joint record proves the displayed normalization and sign convention.

With complete allocation already given, every legal prefix still pins the plus and minus factors separately. On a plus query the minus predictor has identical child values, and conversely for a minus query. The cross product is therefore zero at every query, proving ER13. The forced-source drift formulation is consistent: an opposite-color query has its base transitions under that forced-source law. A positive unforced opening bias does not change this zero physical contribution.

If uncoloured edges are observed first, the global overlap reversal preserves the whole history and exchanges the two forced densities. Thus both predictors equal the common martingale \(M_t=E(\rho\mid\mathscr H_t)\). Each contribution is minus its conditional squared increment. The total is \(-\operatorname{Var}\rho\). Once all geometry is known, the sum of the predictors is the constant \(2\rho\), so each subsequent color contribution is nonnegative and the total is \(\delta+\operatorname{Var}\rho\). This verifies ER14–ER16 without assuming any association property of colors conditional on geometry.

Conditional color-domain independence also gives equal conditional variances of \((\rho_+-\rho_-)/2\) and \((\rho_++\rho_-)/2\). The ordinary total-variance decompositions and the preceding terminal identity give all four lines of ER17.

## 5. Actual one-edge calibration

For two vertices with weight one, \(C=2(1+t)\) and \(\mathbb EX^4=8(1+t)\), which give the stated \(\delta\). An FK edge can open only when both original replicas agree across it. Its probability is

\[
\left(\frac{1+t}{2}\right)^2(1-e^{-4J})=t.
\]

The uncoloured density is \(1/(1+t)\) when closed and \(2/(1+t)\) when open. Its tilted opening probability is \(2t/(1+t)\), while the physical geometry-first product contribution is \(-t(1-t)/(1+t)^2\). This proves ER18 analytically, with the same actual source and physical coupling. No enumeration was used. It is a finite calibration of the sign mistake, with the restricted scope stated by the author.

## 6. Critical conditional-kernel identification

This is the main scope check. For each deterministic infinite allocation, free FK measures on increasing induced agreement graphs form a monotone family on edge configurations. All-open cylinder probabilities converge; inclusion-exclusion gives arbitrary finite patterns. This yields a measurable probability kernel \(\phi_q^0\). The finite plus/minus factors pass to a product kernel for this prescribed free construction, without claiming uniqueness for every deterministic allocation graph.

The previously reviewed boundary exploration can be used for an entire finite edge cylinder, not just a connection event. Take its endpoint set \(T\) strictly inside the inner box. In the monotone coupling of the larger law and the free inner law, explore the upper clusters attached to the inner interface. Their final cut is closed in both copies. The remaining complement has the identical free specification and may be sampled identically. If no endpoint in \(T\) belongs to that interface cluster, every tested edge is in the common complement. The probability of disagreement on the cylinder is therefore bounded by the upper root-to-interface event, giving ER19 even for a nonmonotone edge pattern.

The first-hit version of this error event uses only inner-box edges. Multiplication by an arbitrary bounded allocation-cylinder test and integration gives ER20. With the inner box fixed, both terms and the error are local in the original spins and coins. Sending the outer free box to infinity is therefore legitimate. Only afterward does the inner box increase. Actual typed-cluster nonpercolation makes the error tend to zero; bounded convergence applies to \(\phi_{q,L}(D)\). This proves the conditional identity against every allocation-cylinder test.

The countable collection of edge cylinders permits one common full-measure set of allocations, and monotone class identifies the actual conditional probability measure. Thus ER21 follows. This argument never assumes convergence of finite conditional probabilities at a fixed complete infinite allocation under changing outer laws; it identifies the actual disintegration by tested identities.

For a fixed positive-probability finite pin event, conditional cylinder probabilities are ratios with a positive limiting denominator. The finite contraction/deletion specification holds once all pins are inside the box. Its increasing modified-domain exhaustion is the corresponding limiting pinned kernel. Countably many finite histories again allow one common null set. The base/source allocation laws at a fixed source are equivalent because \(m\) has a positive diagonal lower bound, so the same statements cover the actual source experiment.

For finite source support, free quotient root connection partitions converge: in a monotone FK coupling every connection has a finite witness, and a finite set of root equivalence relations eventually stabilizes. Equivalently the required second/fourth spin correlations have their free ferromagnetic limits. This passes the finite source moments, child formulas and GKS signs after each fixed legal prefix. Local edge insertion also retains the displayed derivative interpretation. The conditional factorization used in ER11/ER13/ER17 is consequently justified for the actual critical law, rather than being inherited from a formal finite expression.

## 7. Countable reveals and fixed summable sources

At fixed source, the densities and their unforced conditional normalizers have uniform positive lower and finite upper bounds. Bounded density-martingale convergence therefore passes countable edge entropy chains and their \(z\log z\) expectations. Nonnegative relative-entropy terms and squared-response terms give the stated countable budgets. For the physical two-stage reveals, bounded \(L^2\) martingale convergence gives the exact variance debit and its repayment. The text correctly distinguishes a full-allocation initial sigma-field from a finite-time completion of an infinite scan.

For \(w\in\ell^1\), expanding the cluster numerators into ordered source pairs proves ER22 uniformly in the common background. The same argument bounds their conditional expectations. Open-pin aggregation can only increase the positive diagonal contribution, so all eventual prefix normalizers remain bounded below after retaining a fixed positive part of the source. Absolute uniform tail bounds for \(M^2\) and \(M^2s_us_v\) pass the finite-history ratios and covariances. The original common-background source restoration retains the current-source law, and the allowed outer/source/scale order is explicit.

No uniformity over a subsequently growing physical source scale is asserted. No argument extends the fixed-complete-allocation quotient GKS sign to a mixed history in which allocation bits remain hidden. The manuscript accurately preserves that unresolved possibility.

## Final status

ER1–ER22 pass in their complete written finite and critical fixed-source scopes. The only requested amendment was the zero-prior conditional-law convention, now verified. No numerical test or repeated generic graph check is needed.

The author's subsequent header and closing review/provenance edits were read. They record this review and independently overlapping development in the fourth-geometry manuscript, with each overlapping conclusion counted once and neither parallel development treated as a nonparticipant review. These are metadata only; the mathematical freeze above is unchanged. The final canonical manuscript SHA-256 is `12f1b86a8390a985bc62044924edc74eea9a26f1372e76cfce63dc3d1b14165d`.
