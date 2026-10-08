# Batch 09

Unit: Ising 3.3.6. Date: 2026-10-09, Asia/Shanghai. This batch advances the normalized observation bridge through a connected filtering hierarchy, a thermal source-tensor decomposition and a bounded source-detecting channel. It includes a complete independent classical sixth-order proof intake and a failed general-monotonicity intake with the subsequently identified prior source. The original three-dimensional non-Gaussian conformal scaling-limit proposition remains unresolved.

## 1. Original source and the still-open positive-time bridge

Keep the two original independent spin replicas, the nonnegative source X in the first copy and the same smearing X' in the second, \(C=EX^2\), and \(q=\sigma\tau\). The original source functions are
\[
m=E(X^2/C\mid q),\quad
d=E(XX'/C\mid q),\quad f=m+d,\quad g=m-d,
\]
with \(\delta=Ed^2-\operatorname{Var}m\).
For a finite observation set, let
\[
s_i=(EX\sigma_i)^2/C,\quad
M_{ij}=u_i u_jG_{ij}^2,\quad
0\preceq M\preceq I,\quad
A=\sum_i u_i^2s_i^2.
\]
Here A is the weak-observation coefficient. It is not the earlier augmented-current collision probability.

The published eighth batch proves, for its actual binary and Gaussian channels,
\[
0\le Ed_t^2-\operatorname{Var}(m_t)\le\delta,\qquad
Ed_t^2\ge\frac{tA}{1+t}.
\]
For the Gaussian channel, with its actual posterior source Hessian \(H_m(s)\), it gives
\[
\delta\ge\frac{tA}{1+t}
-\int_0^t(t-s)E\|H_m(s)\|_{\rm HS}^2\,ds.
\tag{B9-open}
\]
The positive-time averaged square, or an adequate directly normalized even-variance estimate, remains open. This batch does not turn finitely many Taylor coefficients into a uniform remainder.

## 2. Exact connected reduction and the next filtering derivative

The [connected hierarchy](../work/connected-observation-hierarchy.md) first handles independent components exactly. If \(p_b=C_b/C\) is a component's source-variance share, conditional component spin-flip symmetry removes all quadratic cross-source terms. The original source functions decompose with weights \(p_b\), and the actual base observation outputs are independent between components. Hence
\[
\delta=\sum_b p_b^2\delta_b,\qquad
A=\sum_b p_b^2A_b,\qquad
V_m(t)=\sum_b p_b^2V_{m_b}(t).
\]
The source-tilted output is not assumed to be a product. Zero-source components contribute no even variance. The normalized ratio \(V_m(t)/(t^2A)\), when A>0, is a convex combination of connected-component ratios. Thus a uniform all-finite-graph estimate reduces to connected models; unrelated output factors need not be bounded separately.

The same manuscript derives the complete connected source-cumulant filtering recursion. Write \(Z_i=u_iq_i\), with zero-field covariance M, and at zero time let
\[
H_{ij}=\operatorname{cum}(m,Z_i,Z_j),\qquad
L_{ijkl}=\operatorname{cum}(m,Z_i,Z_j,Z_k,Z_l).
\]
The original source gives \(H_{ii}=0\), \(H_{ij}\ge0\) and \(\|H\|_{\rm HS}^2\le4A\).
Exact Gaussian filtering and parity yield
\[
V_m'''(0)=-6\operatorname{tr}(MH^2)\in[-24A,0].
\]
Thus the cubic correction to the even variance is nonpositive. The corresponding binary cubic coefficient is also explicitly nonpositive, with its different diagonal covariance term retained.

For the Gaussian fourth derivative, write \(Q=\operatorname{cum}(Z,Z,Z,Z)\). The exact formula is
\[
\begin{aligned}
V_m''''(0)
={}&\|L\|_{\rm HS}^2
+24\operatorname{tr}(M^2H^2)
+12\operatorname{tr}(MHMH)-6Q[H,H].
\end{aligned}
\]
The identity
\[
Q[H,H]=\operatorname{Var}(Z^THZ)-2\operatorname{tr}(MHMH)
\]
requires no sign of the overlap fourth cumulant. It gives the unconditional reduction
\[
\boxed{V_m''''(0)\le\|L\|_{\rm HS}^2+192A.}
\tag{B9-1}
\]
All derivatives have their fixed finite-experiment meaning.

## 3. Every repeated observation index is controlled

The [repeated-index appendix](../work/source-cumulant-repeated-indices.md) expands the exact cumulant with formal derivative positions. Its nontrivial repeated types are
\[
\begin{aligned}
L_{iiii}&=0,\\
L_{iiij}&=-2M_{ii}H_{ij},\\
L_{iijj}&=-4H_{ij}M_{ij},\\
L_{iijk}&=-2(H_{ij}M_{ik}+H_{ik}M_{ij})
\end{aligned}
\]
with the indicated unequal labels in the last three rows. The ordered-tensor multiplicities are respectively 4,6,12 for types 31,22,211. Keeping the negative correction when combining those classes and using \(M^2\preceq I\) gives
\[
\boxed{\sum_{\rm repeated}L_{ijkl}^2
\le96\|H\|_{\rm HS}^2\le384A.}
\]
Consequently
\[
V_m''''(0)\le S_{\rm distinct}+576A,
\]
where \(S_{\rm distinct}\) is the squared mass over four pairwise distinct observations. This appendix does not claim a bound for that last mass.

## 4. Thermal decomposition and a dimension-independent chain budget

The [thermal manuscript](../work/source-cumulant-thermal-decomposition.md) works with the single-spin fourth cumulant \(U_4\), retaining baseline C. For a four-position tuple J, set
\[
e_{ab}=\operatorname{Cov}(X^2,\sigma_a\sigma_b)/C,\qquad
D_XU_4(J)=
\left.\partial_\lambda U_{4,\lambda}(J)\right|_{\lambda=0},
\quad d\mu_\lambda\propto e^{\lambda X^2}\,d\mu.
\]
The direction adds \(2\lambda w_xw_y\) to each unordered pair coupling. It remains zero-field ferromagnetic for \(\lambda\ge0\); the baseline variance denominator is not differentiated.

An exact substitution before taking any bound yields
\[
L_J=P_J+R_J,
\]
\[
P_J=u_J\sum_{\text{six position pairs }ab}
e_{ab}G_{cd}(G_J-G_{ab}G_{cd}),\qquad
R_J=\frac{u_JG_J}{C}D_XU_4(J).
\tag{B9-2}
\]
Here cd is the complementary pair and \(u_J=\prod_{a\in J}u_a\).
GKS and Lebowitz give \(0\le e_{ab}\le2\sqrt{s_as_b}\).

Define one oriented chain
\[
T_{ijkl}=u_i u_j u_k u_l\sqrt{s_i s_l}\,
G_{ij}G_{jk}G_{kl},
\]
and let S sum its 24 formal permutations. For \(x_i=u_is_i\),
\[
\|T\|_{\rm HS}^2=x^TM^3x\le A,\qquad
\|S\|_{\rm HS}\le24\sqrt A.
\]
Applying the pair covariance bound inside the exact expression for P gives precisely these 24 chains:
\[
\boxed{0\le P_J\le S_J,\qquad \|P\|_{\rm HS}^2\le576A.}
\tag{B9-3}
\]
All physical repeated labels are included through formal positions. This is an unconditional bound.

## 5. The classical sign input restores the negative part, not full monotonicity

The source-leg identity is
\[
D_XU_4(J)=U_6(X,X,\sigma_J)
+2\sum_{a\in J}(EX\sigma_a)\,
U_4(X,\sigma_{J\setminus a}).
\]
Its generic product-cumulant form is a known identity, also appearing in the primary Appendix A discussed below. The new application is to the exact allocation decomposition and its chain budget.

An independently read and reconstructed proof of the needed classical assertion
\[
U_6(\sigma_{x_1},\ldots,\sigma_{x_6})\ge0
\]
has been supplied from Sylvester 1975, Theorem 3.1. The [intake](../msg/shlosman-ursell-sign-intake.md) contains the complete relevant proof with three replica Fourier modes. The [nonparticipant review](../msg/sixth-ursell-sign-independent-review.md) checks all eight local states, the coefficient \(1/3\), the local charge rule, global parity, convergence for arbitrary nonnegative couplings, and repeated formal labels. Nonnegative smearing gives the required \(U_6(X,X,\sigma_J)\ge0\). This is a verified classical premise, not a newly claimed sign theorem.

The four-point current bound gives
\[
0\le-U_4(X,\sigma_a,\sigma_b,\sigma_c)
\le2\min\{F_aG_{bc},F_bG_{ac},F_cG_{ab}\}.
\]
Together with the sixth-order sign, the 24-chain count yields \(-R\le2S\). Hence the entrywise negative part satisfies the unconditional result
\[
\boxed{\|L_-\|_{\rm HS}^2\le2304A.}
\tag{B9-4}
\]
It is not a bound on the full tensor norm.

A later separately reviewed short extension gives the sharper formulation of the missing part:
\[
\boxed{\|R_+\|_{\rm HS}\le\|L\|_{\rm HS}
\le\|R_+\|_{\rm HS}+48\sqrt A.}
\tag{B9-5}
\]
Indeed \(P\ge0\) gives \(R_+\le L_+\). On \(R\ge0\), \(L\le S+R_+\); on \(R<0\), \(|L|\le2S\). This proves (B9-5). Thus the full \(O(A)\) squared tensor bound is equivalent, up to explicit constants, to an \(O(A)\) bound for its positive thermal part.

If the latter were \(\|R_+\|_{\rm HS}^2\le K_+A\), then (B9-1) would give
\[
V_m''''(0)\le\big((48+\sqrt{K_+})^2+192\big)A.
\]
That positive-part estimate is unproved. The stronger pointwise input
\(D_XU_4\le0\), denoted M4, would give \(K_+=0\), the full tensor constant 2304 and derivative constant 2496. These full constants remain conditional.

## 6. The general monotonicity intake is blocked, with prior credit

The fixed Camia–Jiang–Newman arXiv v2 states the desired coupling monotonicity. A full relevant source-proof audit before adoption found that its auxiliary Proposition 2, equation (43), fails under its written separation-constraint hypotheses. The [audit](../msg/source-cumulant-thermal-decomposition-review.md), [query reconstruction](../msg/cjn-ursell-source-note.md) and [coordinator review](../msg/cjn-proposition2-independent-review.md) retain the entire finite argument.

For k=2, take source labels u,a,b,c, distinguished endpoints u,v, and unit current edges
\[
ua,\ ub,\ vc,\ uz,\ zv,\ uw,\ wv.
\]
The underlying graph also contains uv with zero current. Require \(\{uz,ua\}\) and \(\{uw,ub\}\) to have different subgraph colours. No constrained edge is a loop or direct uv edge. Degree-two parity makes both subdivided paths monochromatic. The unrestricted partition list has one term of weight +1 and three of weight -1; both constraints retain only the +1 term. Thus the restricted assertion has the wrong sign, while the unrestricted sum -2 has the correct sign. Smoothing the paths transports a legal constraint to a direct uv edge and leaves the stated induction domain.

A subsequent stronger search found this exact counterexample already public in Borgnia–Chung–Shapiro, [arXiv:2609.25348v1](https://arxiv.org/html/2609.25348v1), Appendix A, (A.1)–(A.3). The earlier source receives priority credit. The present unit independently reconstructed and checked an existing obstruction. It has not disproved CJN's unrestricted proposition or its main theorem. The exact [certificate](../check/query_cjn_subdivision_certificate.py) and [output](../check/query_cjn_subdivision_certificate.json) support the manual proof and were independently replayed once; no broad scan was run.

Shlosman's full general sign proof could not be acquired in the bounded retrieval window. The complete Sylvester sixth-order proof was obtained instead and suffices for S6. No inaccessible theorem proof is silently treated as read. The [bounded intake](../msg/batch09-literature-and-forum-intake.md) records the alternative sources and their precise use.

The [direct M4 attempt](../work/fourth-ursell-derivative-attempt.md) proves all repeated observation cases from
\[
-U_4=2,\quad2G_{ab},\quad2G_{ab}^2,\quad2G_{ab}G_{ac}
\]
and GKS. For four distinct labels, the original current identity gives
\[
-U_4=2N/Z_\varnothing^2,\qquad
\partial_{J_e}(-U_4)
=\frac{2}{Z_\varnothing^2}
\big(\partial_{J_e}N-2G_eN\big).
\]
The normalized-current bracket, or its source-weighted sum, is the exact remaining target. The attempt does not infer it from increase of N or from the usual four-point sign. In particular \(R_+\) in (B9-5) vanishes on repeated observation tuples, and its unresolved mass lies on four distinct observations.

## 7. A bounded channel detects the source uniformly

The [low-dimensional manuscript](../work/low-dimensional-allocation-observation.md) uses the source-aligned vector \(v_i=u_is_i/\sqrt A\), for A>0, and \(T=\sum_i u_iv_iq_i\). The earlier coefficientwise directional comparison gives
\[
E(dT)=\sqrt A,\qquad 0\le E(dT^3)\le9\sqrt A.
\]
Original allocation FKG gives a nonnegative tail function
\(B(s)=E[d\,\mathbf1_{\{T>s\}}]\).
The tail identity and \(\operatorname{sech}^2x\ge1-x^2\) prove
\[
b_\theta:=E[d\tanh(\theta T)]
\ge\theta(1-3\theta^2)\sqrt A.
\]
This argument does not assume the unsupported pointwise sign \(dT\ge0\).

For the actual normalized logistic bit
\[
P(Y=y\mid q)=\frac{1+y\tanh(T/3)}2,
\]
base outputs are balanced and parity gives
\[
m_Y=1,\qquad d_Y=yb,\qquad
b=b_{1/3}\ge\frac29\sqrt A.
\]
Consequently
\[
\boxed{
\|\operatorname{Law}_f(Y)-\operatorname{Law}_g(Y)\|_{\rm TV}
\ge\frac29\sqrt A,\qquad
\chi^2(\operatorname{Law}_f(Y)\Vert\operatorname{Law}(Y))
\ge\frac4{81}A.}
\]
There is no observation-dimension or source-size factor under the operator assumption.

The exact remaining physical covariance is
\[
\boxed{\operatorname{Cov}(f,g\mid Y=y)=b^2-\delta.}
\]
The signal therefore does not yet imply \(\delta\ge4A/81\). The missing nonpositive sign is a specific property of the original two source functions in this posterior.

The same manuscript tests generic posterior preservation inside the actual critical cubic allocation. Pin a finite checkerboard pattern around two centers at graph distance at least five, keeping the centers unpinned. Finite energy makes this event have positive probability. In every sufficiently large free box, the agreement spin partition function factors into the two isolated stars and an exterior factor. Each center has an independent bias determined by \(\cosh(2\beta_c)^6\), and the formula passes through the fixed local critical limit.

On this product face, the logistic likelihood contains the negative of a strictly convex log normalizer, yielding negative posterior cross covariance between the two centers. Scalar Poisson likelihoods have the same face obstruction. Thus posterior lattice-condition preservation fails for these actual critical observations. This does not prove nonassociation of the unpinned posterior, nor does it determine the special source covariance above.

A single randomly chosen and revealed coordinate does preserve FKG. Its exact gain is \(\lambda^2\sum_i\pi_i s_i^2\). With the natural weights \(\pi_i=u_i^2/\sum_j u_j^2\), it is \(\lambda^2 A/\sum_i u_i^2\); the trace cost remains. Hiding the index cannot improve that gain.

## 8. Critical scope, review record and next investment

The physical statements pass to the actual critical free state at each fixed finite observation set and fixed nonnegative source. Fixed nonnegative summable sources follow from uniform source truncation and the positive baseline variance. All tensor positive/negative-part operations occur on finite arrays and are continuous under those limits. No uniform source-scale restoration, a new infinite conditional Gibbs law, or a positive-time Taylor remainder is assumed.

| Object | Development or reconstruction | Complete nonparticipant review |
|---|---|---|
| Connected hierarchy CH1–CH18 | Query; disclosed development overlaps retained | [Coordinator](../msg/connected-observation-hierarchy-review.md) |
| Repeated tensor RN1–RN5 | Query; coordinator later reported overlapping elementary identities | [Energy](../msg/source-cumulant-repeated-indices-review.md) |
| Thermal TD1–TD19 and later TD20 | Coordinator/query; TD20 later by coordinator | [Endpoint, with separate increment and S6 scope-composition record](../msg/thermal-decomposition-manuscript-review.md) |
| Low-dimensional observation LD1–LD22 | Energy | [Endpoint](../msg/low-dimensional-allocation-observation-review.md) |
| Direct derivative attempt MA1–MA11 | Query | [Coordinator](../msg/fourth-ursell-derivative-attempt-review.md) |
| Classical Sylvester sixth-order proof intake SI1–SI13 | Energy's primary-proof reconstruction | [Query](../msg/sixth-ursell-sign-independent-review.md); not counted as a thermal review |
| Existing auxiliary CJN obstruction | Endpoint independently reconstructed; query supplied directed certificate; BCS prior credited | [Coordinator's full manual and directed-certificate review](../msg/cjn-proposition2-independent-review.md) |

Each review retains its mathematical freeze, any clarification and the final canonical version. Repeated derivations are disclosed as development agreement, not extra independent reviews. The classical sign and auxiliary counterexample have prior attribution; this unit's new results are the original-source tensor and observation deductions.

A separate release-summary consistency check by the query contributor verified these scope distinctions. It caught an omitted \(\lambda^2\) factor in the continuation record's one-coordinate sampling summary; that summary was corrected to match LD21–LD22. No frozen proof changed, no new theorem-review vote is counted, and no additional test or source search was performed for that correction.

The preferred next estimates are now concrete: an \(O(A)\) squared budget for the four-distinct positive thermal response; the actual positive-time averaged \(H_m\) square or directly normalized even variance; or the logistic channel's specific source covariance. The separate nonvanishing spatial ratio from the full Gaussian-source theorem is still needed for the intended macroscopic application. None of these is replaced by a power-law assumption or an altered scaling-limit target.

This natural batch changes only the explicitly frozen files in Ising 3.3.6 and its continuation records. The original three instruction files, every prior or peer unit, and any later work remain outside the mutation list. Publication takes a freshly observed main parent and advances by a nonforced expected-parent update, preserving all intervening peer commits. The earlier [B8 publication receipt](publication.md) is included; this batch's own content-derived identifier is supplied by repository history and a later natural receipt.
