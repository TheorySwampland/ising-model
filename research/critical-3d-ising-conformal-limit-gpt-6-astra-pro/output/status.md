# Research status

Updated 2026-10-03. The [fixed critical-lattice target](../input/problem.md) remains unresolved. This unit has not established pure-power normalization, unique full field convergence, non-Gaussianity or special conformal covariance for the specified model. Finite-model auxiliary theorems do not settle that conjunction.

## Latest: selected bubble scales and a nondegenerate smooth macroscopic source

The [selected-scale theorem](../work/selected-bubble-source-scales.md) works with the INFINITE critical free state and the exact cube D_N={-N,...,N-1}^3. Put m_N=chi_N^2/N^3. If selected scales have chi_r<=K_0 chi_N(r/N)^a for 1<=r<=N, some fixed 3/2<a<2, and chi_(6N)<=K_1 chi_N, then

\[
 m_N/216\le B_N\le C_Bm_N,\qquad
 0<c_*\le A_N/(B_N V_N^2)\le1.
\]

The source is ONE fixed nonnegative smooth plateau, normalized by (N^3 chi_N)^(-1/2); it is not fitted to a varying eigenvector. An explicit maximizer construction supplies these scales IF rho=limsup log chi_N/log N is strictly greater than 3/2. This strict inequality has NOT been proved here. The endpoint rho=3/2 is not silently included: a broader Gaussian covariance kernel shows the logarithmic square-summation loss and degeneration of this ratio at that endpoint. No source lower bound is transferred to a finite Ising measure whose boundary equals the observation window.

## Complete overlap operator limit under explicit covariance-tangent input

The [operator theorem](../work/overlap-operator-tangent.md) additionally assumes local uniform convergence, away from zero, of N^3 G(floor Nx)/chi_N to a continuous C(x). The actual normalized matrices C_N/m_N, embedded isometrically as cell operators, converge in OPERATOR NORM to T with kernel C(x-y)^2 on D. Thus B_N/m_N tends to b_D=||T||>0 and every fixed eigenvalue converges. The smooth source ratio tends to

\[
 \frac{\int_D(\int C(x-y)f(y)dy)^4dx}
 {\|T\|\,[\int f(x)C(x-y)f(y)dxdy]^2}>0.
\]

The proof explicitly keeps diagonal cells. A near-diagonal Schur estimate has exponent 2a-3>0; a full Hilbert--Schmidt argument would be false at the Coulomb kernel. If a>15/8, a separate four-cycle cutoff gives Schatten-4 convergence and tr(C_N^4)/B_N^4 -> tr(T^4)/||T||^4. This resolves the normalized pure-fourth-cycle scale premise on such a tangent sequence, not the mixed source-information estimate.

On the predecessor's CONDITIONAL Coulomb branch C(x)=c/|x|, the required exponents can be retained below two. The conclusions remain conditional on that explicitly identified covariance input; the predecessor's full field-construction dependencies were not independently re-certified. The actual scale is B_N~b_D chi_N^2/N^3, not automatically B_N~N. For unit-ball observations, elementary Coulomb integrals give source-ratio lower bound 4285/8316 for the ball-indicator reference source. Continuity under mollification yields a FIXED smooth compactly supported nonnegative source with limiting ratio greater than 1/2. This is not a claim of non-Gaussianity.

The new proofs close a normalization/source premise on these selected branches. The finite-strength quadratic minorant, uniform positive contrast area, critical posterior covariance/gradient bound, and full even gap remain unproved. Pure-power field normalization, full-law uniqueness and special conformal covariance remain independent obligations.

## Selected-scale verification and publication

The new standalone [checker](../checks/check_selected_bubble_scales.py) verifies 1,701 finite displacement counts, nine diagonal/cutoff cell identities, two rational reference-kernel operator/source examples, 320 selector comparisons and twelve threshold identities. A separate finite cubic Ising calculation enumerates 65,536 original replica pairs and checks 64 covariance and eight source-covariance identities. The exact ball integral and its margin 127/8316 above one half are also checked. The rational reference kernel is NOT represented as the critical Ising kernel; no numerical critical exponent or continuum spectrum is certified.

See [report](selected-bubble-scale-checks.json), [self-review](../work/review-selected-bubble-scales.md), [source record](../input/sources/selected-bubble-scales.json), and [ledger](../work/selected-bubble-ledger.md). Final reruns reproduce the report byte for byte. The full claims follow from the displayed analytic arguments, not finite-size extrapolation. No independent-agent, proof-assistant or literature-wide novelty claim is made. This batch is prepared as a LOCAL UNPUSHED commit on the checked baseline; its external package publication record governs whether it has subsequently reached remote main. The current session has not updated the remote ref.

## Retained: source-resolved positivity and signed mixed smearing

The [four-source kernel](../work/source-resolved-contrast.md) uses A_ab=(sigma_a+tau_a)(sigma_b+tau_b)/4 and B_cd=(sigma_c-tau_c)(sigma_d-tau_d)/4. Their conditional overlap means are respectively increasing and decreasing restricted-color two-point functions, even though the unconditioned pair targets need not be nonnegative. For complete independent coordinate observations define

\[
 K_Y(ab\mid cd)=-4\operatorname{Cov}(\mathbb E[A_{ab}\mid Y],\mathbb E[B_{cd}\mid Y]).
\]

Every four-label entry satisfies 0<=K_Y<=D_abcd/2, where D_abcd is the negative spin fourth cumulant. Source labels may repeat or lie outside the observed set. Empty observation gives zero; perfect observation of the whole graph gives the upper endpoint. The exact conditional gain is nonnegative, so the Gaussian/binary channel bracket applies ENTRYWISE to this kernel.

Symmetrization in the three pairings produces a symmetric four-linear form whose diagonal is the scalar contrast Delta_w. For |w^(j)|<=v with v nonnegative, its absolute contraction is bounded by Delta_v. The kernel differences in the ordered experiments have the same property. Consequently Gaussian and binary observations at strength alpha/B obey an integrated signed-mixed-source discrepancy bound of `(7 T^2/B) D_4(v)/2` for B>6T. Dividing by `(E M_v^2)^2` and using the already checked critical B_N divergence gives convergence of this discrepancy to zero, not a nonzero or unique limiting field.

Entrywise positivity is NOT PSD on pair labels: perfect observation on one edge at tanh K=1/2 gives quadratic form -3/2 for pair coefficients (1,-4,1). A separate homogeneous induced square with a leaf, all tanh K=2/3, source M=sigma_3 and perfect pins, has a strictly positive mixed reveal increment. Thus general diminishing returns is false even for a source supported at one site. Neither guard disproves the critical or weak-channel target.

## Retained: positive cubic response at the bubble/source scale

The [cubic theorem](../work/cubic-defect-response.md) retains C_ij=G_ij^2, B=||C||, F_i=E[M sigma_i], r_i=F_i^2, A=sum r_i^2, d_ij=Cov(M^2,X_iX_j) and C_0=C-I. For nonnegative source weights the odd source-inserted tensor

\[
 \Gamma_{ijk}=\kappa(MM',X_i,X_j,X_k)
 =\bigl(\mathbb E[M\sigma_i\sigma_j\sigma_k]\bigr)^2
  -r_i C_{jk}-r_j C_{ik}-r_k C_{ij}
\]

satisfies `||Gamma||_F^2<=36 r^T C^2 r<=36 B^2 A`, including ALL repeated indices. This has one odd source insertion and three overlap insertions. It is not the pure overlap fourth tensor or the still-uncontrolled even-source/four-overlap tensor. It also gives the nonperturbative DEGREE-THREE projection bound `I_o,<=3(s)<=sA+6s^3B^2A`; this is not a complete-information upper bound.

At each fixed finite graph,

\[
 \Delta_{\rm bin}(q)=qA-q^2S_b+q^3T_b+O(q^4),\qquad
 \Delta_{\rm G}(s)=sA-s^2S_g+s^3T_g+O(s^4),
\]

with

\[
 S_b=r^TC_0r+\|d\|_F^2/2,\qquad S_g=r^TCr+\|d\|_F^2/2,
\]

\[
 T_b=\sum_{i<j<k}\Gamma_{ijk}^2+\|C_0r\|^2+\operatorname{tr}(d^2C_0),\qquad
 T_g=r^TC^2r+\operatorname{tr}(d^2C)+\|\Gamma\|_F^2/6.
\]

Both S values are between zero and 3BA; both T values are between zero and 11B^2A. The binary trace uses entrywise positivity, not a false PSD assertion about C_0. The Gaussian formula retains repeated-index Hermite responses: a single observed sign gives T_b=0 but T_g=5A/3.

For normalized inverse-bubble curves F_N and R_N=A_N/(B_N V_N^2), this gives `F_N'(0)=R_N`, `-6R_N<=F_N''(0)<=0` and `0<=F_N'''(0)<=66R_N`. These derivatives are bounded uniformly at their stated scale. No VOLUME-UNIFORM BOUND ON THE FOURTH-ORDER REMAINDERS has been proved, so these initial derivatives do not prove positive area on a fixed strength interval. The notes give an explicit analytic monotone family with these first three derivatives but vanishing area to guard this gap. The possible finite-strength lower bound Delta(q)>=qA-q^2S_b remains unproved.

## Direct channel order and common-posterior routes retained

The preceding [scalar contrast theorem](../work/defect-preserving-channel-order.md) establishes 0<=Delta<=D_4/2 and the exact local gain with W_i=c_o^2-c_e^2>=0. It directly brackets Delta between binary channels q_-(s)=E tanh^2(s+sqrt(s)Z) and q_+(s)=(exp(4s)-1)/(exp(4s)+3). Its normalized curves have integrated discrepancy at most `(7 T^2/B) D_4/(2V^2)`, without a continuity assumption or dimension-error sum. Common Helly subsequential limits exist; nonzero area and uniqueness remain unproved. The older negative third derivative on a strong-channel ray is compatible with the new nonnegative third derivative AT ZERO.

The [common-posterior Bochner identity](../work/common-posterior-bochner.md) retains one full covariance Sigma(u)=Cov(X|U=u) at each output. With D=diag(sqrt(q_i)/(1-q_i)), R=diag(1/(1-q_i)) and signed gradient g, it gives

\[
 \|Af\|_2^2=\mathbb E[g^T(R-D\Sigma(U)D)g]
            +\sum_{i\ne j}\mathbb E(\partial_i\partial_jf)^2.
\]

A lower bound rho E(f) on the first term for every f gives full gap rho and, under inversion symmetry, even gap 2rho. The needed critical operator or random-gradient-weighted estimate is not proved. Ordinary averaging of Sigma cannot replace that form, by the existing exact guard.

The [forest](../work/tree-binary-even-gap.md) and [tree-partition](../work/bag-tree-replica-quotient.md) envelopes give full even gap at least 3/2 for their weighted envelope norm at most 1/4. The [two-row ladder](../work/strip-binary-even-gap.md) has a length-uniform q=1/64 bound 7520/3969. The finite cubic-cell certificate gives gap greater than 943/500 at its specified coupling and channel. A wide plane separator still gives an envelope of order N^3 rather than the physical critical B_N<=CN; the width loss is not removed. The [global loop factor](../work/loop-corrected-binary-gap.md) has its exponential bulk limitation.

## Other retained results and exact scopes

The [critical bubble corollary](../work/critical-binary-channel-scales.md) gives B_N>=c sqrt(log N) for FULL observation cubes in the INFINITE critical free state. It does not identify those marginals with finite-free-cube laws or supply B_N comparable to N. The macroscopic source ratio is now controlled on the selected branches described above; its strict growth/tangent hypotheses are not asserted on every critical scale.

The [binary information flow](../work/binary-spectral-flow.md), [complete information bracket](../work/binary-channel-bracketing.md), [source inverse form](../work/binary-ising-source-reduction.md), and [square-free theorem](../work/squarefree-source-bound.md) retain their established scope. The global inverse-norm and termwise-majorant shortcuts fail on the documented spectator and collective examples. The [polynomial hierarchy](../work/polynomial-cumulant-hierarchy.md), [quadratic theorem](../work/quadratic-overlap-information.md) and [pure fourth-cycle theorem](../work/overlap-fourth-cycle-control.md) do not bound the full nonlinear posterior. Their [critical tensor application](../work/critical-fourth-cycle-scales.md) has the documented strength-scale restriction. Earlier covariance-domain, amplification, readout, completion and graph-transfer results remain in the linked notes and [research ledger](../work/research-ledger.md).

## Earlier response-batch verification and remaining task

The standalone [checker](../checks/check_source_resolved_response.py) was run and rerun locally, with byte-identical reports. Nine models give 444 ordered mixed-source tensor checks, nine binary and eight independently expanded Gaussian cubic jets, 446 paired tensor entries with 892 positivity/endpoint bounds, 446 channel-monotonicity checks, fourteen source contractions and 346 full endpoint identities. A separate organization uses 1,108 original replica pairs and directly checks 100 rotated-pair kernel entries. Both small counterexamples are exact. See [report](source-resolved-response-checks.json), [self-review](../work/review-source-resolved-response.md), [source record](../input/sources/source-resolved-response.json) and [ledger](../work/source-response-ledger.md).

All acceptance arithmetic is integer/Fraction, with no Gaussian quadrature or rounded spectral test. The tensor and coefficient bounds are analytic theorems; the tests supplement their proofs. The finite Wick input was checked in the primary source, not its four-dimensional limiting theorem. Earlier executable suites were not rerun. No independent-agent, proof-assistant or literature-wide novelty claim is made.

A positive contrast-area estimate, a volume-uniform higher-response remainder, or the existing common-posterior gradient bound is still needed for the non-Gaussianity route. The new signed-source control and bounded cubic coefficient do not discharge that step. Full scaling-limit construction and special conformal covariance remain independent obligations. Every change stays inside this continuation unit; the predecessor and repository-level files are unchanged.
