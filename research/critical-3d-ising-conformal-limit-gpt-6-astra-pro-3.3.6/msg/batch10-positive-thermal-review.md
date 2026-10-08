# Nonparticipant review of the positive thermal response manuscript

Unit: Ising 3.3.6. Batch 10. Reviewer: endpoint-bridge. **Verdict: PASS, PT1–PT26 in full.** No mathematical revision is requested.

Reviewed manuscript: [batch10-positive-thermal-response.md](../work/batch10-positive-thermal-response.md).

Mathematical freeze SHA256:

753e126a2f5523a1d7c83637ab331149c932a28a268fbf4cb0f132c268617757

The energy contributor developed the manuscript; the coordinator contributed the source-first six-point organization. The reviewer did not participate in either development and began this review only after receiving the complete frozen text. The reviewer's previous work on the frozen thermal manuscript is disclosed below and is not counted as a new independent review of those inputs. All computations in this review were reconstructed by hand; no numerical test, scan or repeated certificate was used.

## 1. Exact frozen inputs and adopted scope

The following existing inputs were identified at their actual canonical versions:

| Input | SHA256 | Use in this review |
|---|---|---|
| [Thermal decomposition](../work/source-cumulant-thermal-decomposition.md) | ffa08da999f7ac7efa0dbc572bfb8f99f0e8731968cd338e4b5ccf221f658dc5 | Definitions, source-product identity, 24-chain budget and TD20 |
| [Direct derivative attempt](../work/fourth-ursell-derivative-attempt.md) | 9aefe1d53114df1a3ee26557e9c5416eaf7920360b907b3f6ff21099df5c3833 | Vacuum normalization, connected numerator and repeated-label formulas |
| [Directional Laplace proof](../work/allocation-directional-laplace.md) | 8e8690fa3dfc5496ce5eb97654b798e385b3c59b439d2e2f49170484f985ef36 | DL7 first-root inequality, including repeated formal labels |
| [Classical sixth-sign intake](shlosman-ursell-sign-intake.md) | cc513f95c1aa277bbff661b18afa5faf133e95337eb120a6fe42234b33cd861f | Already independently reviewed Sylvester S6 input for TD20 |

The reviewer previously completed the thermal manuscript review and the subsequent S6-to-TD composition check. This review uses that accepted interface. It does not claim a second new primary audit of Sylvester or repair the blocked CJN monotonicity proof. The exact DL7 proof and the current normalization formulas were reread for the present application.

The new manuscript retains a finite zero-field Ising model with nonnegative pair couplings, an actual nonnegative source, its original variance \(C\), and two independent original replicas for the allocation. The final critical extension uses fixed observer and source windows before source truncation. These are the appropriate scopes for every input just listed.

## 2. Current numerator, signs and source response

Write \(h_{xy}=2w_xw_y\) for \(x<y\). The normalized source tilt differs from the original Hamiltonian by the pair-coupling direction \(h\); the diagonal terms of \(X^2\) are constant and cancel in its normalized density. Starting from
\[
U_4=-2N/Z_\varnothing^2,\qquad
\partial_{J_{xy}}\log Z_\varnothing=G_{xy},
\]
the derivative is
\[
D_XU_4=\frac2{Z_\varnothing^2}
\sum_{x<y}h_{xy}(2G_{xy}N-\partial_{J_{xy}}N).
\]
Multiplication by \(u_JG_J/C\), with the baseline \(C\) held fixed, gives PT4 and, for \(N>0\), PT5. There is no omitted derivative of \(C\). The score at positive coupling is the conditional mean total occupancy divided by that coupling. At zero coupling only the analytic series derivative is used.

If \(N=0\), its right directional derivative is nonnegative since its coefficient series is nonnegative and the direction is nonnegative. This suffices for \(R_J\le0\), without defining a zero-mass conditional law. The repeated observation cases reduce to products of ordinary two-point correlations with a negative factor, and GKS proves their nonpositive response. Neither case asserts the unresolved derivative sign on four distinct observations with \(N>0\).

I also checked that the prefactor \(u_JG_J/C\) is nonnegative for every formal four-position list. Thus subsequent entrywise comparisons of \(D_XU_4\) transfer to the stated \(R\) comparison even when the four-point moment vanishes.

## 3. Six-position cancellation and its source normalization

At zero field the six-spin moment has the exact expansion
\[
G_{123456}
=U_6+\sum_{\{a,b\}\subset\{1,\dots,6\}}G_{ab}U_4(\text{complement})
+\sum_{\text{15 pairings}}\prod_{\text{3 pairs}}G.
\]
The five terms of the DL7 upper bound each contain one four-spin moment. Expanding those moments produces every pure pairing exactly once, since the partner of formal position 1 determines its term. It also produces exactly the five pair-times-fourth-cumulant terms whose pair contains position 1. The remaining ten such terms therefore give PT8 with the stated minus sign.

Upon smearing formal positions 1 and 2 with the same nonnegative source, the ten terms split into six observer pairs and four pairs joining source position 2 to an observer. Dividing by \(C\) gives respectively
\[
\sum_{ab\subset J}G_{ab}K_{cd}
\quad\hbox{and}\quad
\sum_{a\in J}b_a h_{J,a}.
\]
The exact product-cumulant identity contributes a further
\[
2\sum_a F_a U_4(X,\sigma_{J\setminus a})/C
=-2\sum_a b_a h_{J,a}.
\]
This establishes PT9–PT11, including the coefficient one of the retained negative term. Formal labels may coincide throughout; no simplification of their partition multiplicities was made.

For PT7 I independently expanded
\[
U_4(X,X,\sigma_c,\sigma_d)
=\operatorname{Cov}(X^2,\sigma_c\sigma_d)-2F_cF_d.
\]
The fourth-cumulant sign and GKS therefore yield precisely
\(0\le K_{cd}=2b_cb_d-e_{cd}\le2b_cb_d\).
The six-cumulant nonnegative sign is unnecessary for this upper argument. The manuscript correctly reserves it for the lower-side TD20 composition.

## 4. The chain part and the exact six-term norm

Substituting \(G_J=G_{ab}G_{cd}+(G_J-G_{ab}G_{cd})\) separately in each of the six terms gives the exact decomposition \(\mathcal U=D+Q-T\). All three pieces are entrywise nonnegative, using GKS in \(Q\) and the fourth-cumulant sign in \(T\).

The elementary estimate \(K_{cd}\le2\sqrt{s_cs_d}\) gives
\[
\|B\|_{\rm HS}^2
\le4\sum_{c,d}u_c^2u_d^2G_{cd}^2s_cs_d
=4(us)^TM(us)\le4A.
\]
No positive-semidefinite property of \(B\) is needed.

For each observer pair \(ab\), Lebowitz bounds its contribution to \(Q\) by the sum of the two chains joining the complementary endpoints \(c,d\) through \(a,b\), with coefficient two. The six choices and these two chains, with their two endpoint orientations, are the 24 formal chains of \(S\). Thus \(Q\le S\) and \(\|Q\|_{\rm HS}\le24\sqrt A\), with all repeated positions still included.

I independently expanded the squared norm of the six terms \(M_{ab}B_{cd}\). There are:

- six diagonal terms \(\|M\|_{\rm HS}^2\|B\|_{\rm HS}^2\);
- three unordered complementary-exchange pairs, each counted twice, giving \((\operatorname{Tr}MB)^2\);
- twelve remaining unordered pairs, each counted twice, giving \(\operatorname{Tr}(M^2B^2)\).

For example,
\[
\sum_{i,j,k,l}M_{ij}B_{kl}M_{ik}B_{jl}
=\sum_{j,k}(M^2)_{jk}(B^2)_{kj}.
\]
This checks the coefficients \(6,6,24\) in PT17 without assuming that \(M\) and \(B\) commute. For symmetric matrices,
\(\operatorname{Tr}(M^2B^2)=\|MB\|_{\rm HS}^2\ge0\).
Cauchy–Schwarz and \(\|M\|_{\rm op}\le1\) then yield
\[
\|D\|_{\rm HS}^2
\le(12\operatorname{Tr}M^2+24)\|B\|_{\rm HS}^2
\le(48\operatorname{Tr}M^2+96)A.
\]
Since \(R_+\le\mathcal U_+\le D+S\), PT1 follows. Adding the \(48\sqrt A\) from the already established TD20 gives the constant \(72+\sqrt{48\operatorname{Tr}M^2+96}\) in PT19. The unbounded trace has not been suppressed by the operator-norm normalization.

## 5. Disjoint and connected spectator examples

For the source edge \((c,d)\), direct computation gives
\[
C=2(1+t),\quad s_c=s_d=(1+t)/2,\quad
A=u^2(1+t)^2/2,\quad u^2=(1+t^2)^{-1}.
\]
Each disjoint spectator edge contributes the same \(2\times2\) block to the allocation covariance and has zero \(s\). The repeated-label cumulants give
\[
U_4(X,X,\sigma_c,\sigma_d)
=-2t-4t^2-2t=-4t(1+t),
\]
so \(K_{cd}=2t\).

For \(J=(c,d,a_r,b_r)\), all mixed-source fourth cumulants vanish by independence. The only nonzero term in the upper tensor is the spectator-pair \(G_{a_rb_r}\) times \(K_{cd}\). Hence
\[
G_J=t^2,\qquad \mathcal U_J=D_J=2u^4t^4,\qquad Q_J=T_J=S_J=0.
\]
The 24 permutations for each of the \(N\) spectator dimers therefore contribute
\[
24N(2u^4t^4)^2/A
=192Nu^6t^8/(1+t)^2.
\]
This verifies PT24 and its precise constant. The actual \(R_+\) is zero: every distinct tuple splits across independent components, and every repeated tuple has the already proved nonpositive response.

For the connected extension, at each fixed \(N\) all finite-spin moments and the top covariance eigenvalue are continuous at joining coupling \(\varepsilon=0\). The top eigenvalue is positive even when it has multiplicity, so its inverse square root is continuous. Also \(A(0)>0\). Thus choosing \(\varepsilon_N>0\) separately for each \(N\) preserves at least half the displayed diverging lower bound; no uniform choice of \(\varepsilon\) is claimed.

On a path, independence of its bond spins gives
\[
G_{r_1r_2r_3r_4}=t_{12}t_{34},\qquad
G_{r_1r_3}G_{r_2r_4}
=G_{r_1r_4}G_{r_2r_3}
=t_{12}t_{23}^2t_{34}.
\]
Subtracting the three pairings proves PT25. The tilt \(X^2=2+2\sigma_c\sigma_d\) changes only the existing edge \(cd\), by \(2\lambda\). Every factor in \(-U_4\) is nondecreasing, so the actual positive response remains zero exactly in these connected examples.

The model is a finite induced path with nonuniform couplings and absent surrounding cubic bonds. The manuscript does not transfer its counterexample to the prescribed homogeneous full critical lattice. It only refutes a universal \(O(A)\) estimate for this particular intermediate upper tensor, even on connected graphs.

## 6. The pair-index positivity counterexample

Expanding the displayed two-spin log moment generating function independently gives, for \(j\) copies of \(A_0\) among six arguments, the table
\[
(16,\ 16t,\ 16t^2,\ 4t+12t^3,\ 16t^2,\ 16t,\ 16).
\]
For instance the \(h^2k^4\) coefficient is \(t^2/3\), giving \(16t^2\) after differentiation, and the \(h^3k^3\) coefficient is \(t/9+t^3/3\), giving \(4t+12t^3\).

Expanding the four \(Y=A_0-2tB_0\) arguments gives
\[
\begin{aligned}
U_6(B_0,B_0,Y,Y,Y,Y)
&=256t^4-512t^4+384t^4\\
&\quad-32t^2-96t^4+16t^2\\
&=16t^2(2t^2-1).
\end{aligned}
\]
This is negative for \(0<t<1/\sqrt2\) and equals \(-2\) at \(t=1/2\).
It is indeed a quadratic form of the ordered-pair flattening, evaluated on the rank-one pair vector formed from the signed coefficients of \(Y\). The source is \(X=B_0\), which has nonnegative source weights. Thus the example distinguishes entrywise sixth-cumulant positivity from matrix positivity. Since \(X^2=1\), the actual thermal response is zero; the manuscript makes the correct narrower counterexample claim.

## 7. Critical passage and final verdict

For fixed source and finite \(I\), the new cumulant tensors and normalized expressions are continuous functions of finitely many bounded spin moments with \(C>0\). A vector \(u\) admissible in the limiting state remains admissible in every inner free box: entrywise nonnegative covariance domination gives the operator-norm comparison by the absolute-vector Rayleigh quotient. No Loewner comparison between different-volume covariances is used. The trace budget passes because
\[
\operatorname{Tr}M_\Lambda^2
=\sum_{i,j}M_{\Lambda,ij}^2
\le\sum_{i,j}M_{ij}^2.
\]
The source truncation passage is at fixed \(I,u\), with uniform convergence of the bounded spin sums and positive limiting variance. It does not assert differentiability of a bulk critical Gibbs state, a growing-window uniform trace bound, or a positive-time posterior estimate. The conditional current score formulas remain finite-volume diagnostics; no new infinite conditioned-current law is needed to pass the tensor bounds.

All PT1–PT26 formulas, signs, constants, source factors, repeated-label conventions and stated scopes pass this full review. The trace-dependent bound is a real estimate. The two counterexamples invalidate only the indicated intermediate upper bound and matrix-positivity shortcut. They leave the uniform bound on the actual \(\|R_+\|_{\rm HS}^2/A\) open, and yield no new constant non-Gaussian deficit or resolution of the original scaling-limit problem.

## Coordinator publication binding

The coordinator records the final canonical manuscript SHA256 as `122a44784844ead121ad5db7a545772aa09c517a66463e500c2b44128f2a7759`. The authors identify the changes after the reviewed mathematical freeze as the header and Section 7 review-status metadata only. The endpoint contributor's complete mathematical review and PASS above remain attached to `753e126a2f5523a1d7c83637ab331149c932a28a268fbf4cb0f132c268617757`.

This publication binding is supplied by the coordinator, not attributed to a subsequent endpoint review of the canonical version. It changes no mathematical verdict and is not an additional independent review. The complete proof-review object and the final published object are both identified explicitly.
