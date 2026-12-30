# Batch 13 complete nonparticipant review: the posterior cost boundary

**Reviewer:** Batch 13 cycle contributor. **Unit:** Ising 3.3.6. **Date:** 2026-10-09 UTC.

**Verdict: PASS.** I read and independently reconstructed the complete frozen [CB manuscript](../work/batch13-posterior-cost-boundary.md), all five sections and CB1–CB16. Its 12,094 bytes have SHA256 **ce8e783ebd0ba32bf6a71120b262fa3f07ab59c5a8a492702cf6707d3d60db3e**, verified directly. No correction or change to that manuscript is requested.

The author is the coordinator. I received the complete freeze and review assignment without having supplied or received a proof step during its development. The direct source/cost inequality and its critical consequence are checked here independently of the posterior theorem. The interpretation of PS24 as a valid deficit lower bound uses the PS theorem, whose complete review is assigned separately, in exactly its stated scope. This review is not a complete independent review of PS.

## 1. Inspected sources and the original odd variable

The following source boundaries were actually read; the byte hashes were recomputed.

| Input | Actual read scope for this review | SHA256 |
| --- | --- | --- |
| [PS](../work/batch13-posterior-marked-source-budget.md) | Complete Section 1 and Sections 5–6: source and channel definitions, PS21–PS24, their restrictions, and the stated critical/countable completion. Sections 2–4 are outside this review's proof certification. | d2cfd00d715da054ee27cd81f1b1266719998d9f2ebaefac08862844fc450f6e |
| [WS](../work/weak-observation-gaussian-source.md) | Complete manuscript, including the exact WS4–WS5 convolution bounds and the odd-variable argument in WS10. | 0fbd8b4b89148c296f70a4780185a1bfe14edff27be1926a6e76e501030b7939 |
| [WS review](weak-observation-gaussian-source-review.md) | Complete preserved review, including its distinction between the mathematical freeze and later review metadata. | 9f716f2aa443b06befd520da0cdf11da5aa355d69c7453b791b64223445186e8 |
| [Gaussian allocation](../work/gaussian-allocation-observation.md) | Complete Section 1, especially GA1–GA3 and the actual allocation channel. | 11e330c27ac42e7e7aebde514a6883d0f0c1ac93cf928083429f2c649dec239c |
| [Original allocation source](../work/query-bridge.md) | The normalization and delayed-mark construction, in particular (1)–(6); the later query-budget theorem is not needed here. | a9f3af045f852f2c87d4365bc8604020bc201e51a20cce74cce7cc3c7be43bca |

The retained older unit sources belong to published checkpoint [009526ef8b64a2f777a3fdf6db9b485290c2c8dd](https://github.com/TheorySwampland/ising-model/commit/009526ef8b64a2f777a3fdf6db9b485290c2c8dd). No new independent review of an old source is claimed by rereading its used argument.

The original source definitions give
\[
f=\frac2C E\!\left[\left(\frac{X+X'}2\right)^2\middle|q\right],
\qquad
g=\frac2C E\!\left[\left(\frac{X-X'}2\right)^2\middle|q\right].
\]
Their odd part is
\[
\frac{f-g}{2}=E(XX'/C\mid q).
\]
Thus CB's \(d\) is GA's \(r\), with the original variance \(C=EX^2\). The source marks, source variance, and two original replicas have not changed. The identities needed below follow directly from this conditional expectation; no infinite allocation-domain factorization is invoked.

For the quantitative critical input I reopened [Duminil-Copin–Panis, arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2), the model definition and introduction through (1.6). The model has nearest-neighbor ferromagnetic interaction, the symmetric two-point Ising single-site law, and no exterior boundary interaction or field. Its infinite-state notation is the free exhaustion limit. Equation (1.6) applies for every \(\beta\le\beta_c\) and nonzero site in dimension \(d\ge3\). At \(d=3\), equivalence of its maximum norm and the Euclidean Gaussian norm, together with \(G(0)=1\), gives precisely CB11 after a fixed constant enlargement. This checks the established statement and hypotheses; it is not a new proof of the infrared theorem.

## 2. Finite and infinite source identities, with repeated observations

For independent original replicas, zero field gives \(EX=EX'=0\) and \(Eq_x=0\). Conditional expectation and independence yield
\[
Ed=0,\qquad
Ed^2\le E(X^2X'^2)/C^2=1.
\]
The covariance identity is exact:
\[
E(dq_x)=E(XX'q_x)/C
=E(X\sigma_x)E(X'\tau_x)/C=s_x.
\]

Now use \(T=\sum_i a_iq_{x_i}\), with \(a_i=u_i^2\ge0\). Its second moment is
\[
ET^2=\sum_{i,j}a_i a_j
E(\sigma_{x_i}\sigma_{x_j})E(\tau_{x_i}\tau_{x_j})
=\sum_{i,j}a_i a_jG_{ij}^2=\Xi.
\]
This is exactly \(\operatorname{Tr}(D_uGD_u)^2\). In contrast, the square trace of \(D_uG^{\circ2}D_u\) contains \(G_{ij}^4\). Neither quantity is substituted for the other.

If two labels coincide, their off-diagonal copy term uses \(G(x_i,x_j)^2=1\), just like the physical diagonal. It is not removed as if the corresponding allocation variables were independent. Splitting a fixed coefficient among copies of one site preserves its total coefficient in \(T\), and hence preserves these covariance terms. Independent observation noise does not imply independence of the underlying copied \(q\)'s.

Since \(s_x=F_x^2/C\ge0\),
\[
A=\sum_i a_i s_{x_i}^2
\le s_I\sum_i a_i s_{x_i}
=s_I E(dT)
\le s_I\sqrt{Ed^2\,\Xi}
\le s_I\sqrt\Xi.
\]
This proves CB3–CB6 with no overlap norm restriction. The final Cauchy–Schwarz is an upper bound, and all preceding signs have the required direction. If \(\Xi=0\), the nonnegative sum includes every \(a_i^2G_{ii}^2=a_i^2\), so every coefficient vanishes. The zero-profile conclusions do not divide by zero.

For any fixed nonnegative summable source in the actual infinite critical state, \(X\) is bounded by its finite total weight and is the uniform limit of finite source sums. The diagonal contribution gives \(C\ge\sum_xw_x^2>0\). Both independent replicas, the countable allocation vector, and the conditional expectation exist directly on the original probability space. The same L2 calculation therefore proves CB3 there without a limit of posterior disintegrations.

## 3. Full Gaussian normalization and all real scales

The source remains \(w_R(x)=e^{-|x|^2/(2R^2)}\) on every lattice site, at each fixed real \(R\ge1\). WS4 supplies \(F_R(i)\le F_R(0)=\lambda_R\); its Fourier proof uses a nonnegative sampled-Gaussian multiplier against the positive spectral measure of the actual covariance. No radial monotonicity is assumed.

For the opposite convolution inequality, pairing \(y\) and \(-y\) gives
\[
F_R(i)=w_R(i)\sum_yG(y)w_R(y)\cosh(i\cdot y/R^2)
\ge w_R(i)\lambda_R.
\]
Summing against the original \(w_R(i)\) yields
\[
C_R\ge\lambda_R\sum_iw_R(i)^2
=\lambda_R W_{R/\sqrt2}.
\]
The scale \(R/\sqrt2\) lies inside the subscript; the expression is not \(W_R/\sqrt2\). This proves the exact CB8 normalization.

Consequently
\[
s_*(R)=\sup_i F_R(i)^2/C_R
=\lambda_R^2/C_R
\le\lambda_R/W_{R/\sqrt2}.
\]
The origin attains the supremum. Thus the finite-profile inequality is uniform over every possible physical placement, finite copy count, and strength choice, proving CB9–CB10.

CB11 and the elementary shell upper count give
\[
\lambda_R
\le C\sum_{k\ge0}(k+1)e^{-k^2/(2R^2)}
\le C'R^2.
\]
After separating the initial term, the Gaussian sums are bounded by constants times \(R+R^2\), which is \(O(R^2)\) for all \(R\ge1\). For the lower Gaussian mass, retain a cube of radius a fixed positive fraction of \(R\); it contains at least \(cR^3\) sites with a uniformly positive weight in \(w_{R/\sqrt2}\). The bounded initial range is covered by the onsite term. Hence \(W_{R/\sqrt2}\ge cR^3\) uniformly for real \(R\ge1\).

These bounds prove CB12–CB13:
\[
A_R(u)\le s_*(R)\sqrt{\Xi_R(u)}
\le C_*R^{-1}\sqrt{\Xi_R(u)}.
\]
All constants are independent of the observation window, its location and repetitions, and real \(R\). No Gaussian tail has been removed from \(X_R,F_R,\lambda_R\), or \(C_R\). The statement uses each actual real scale and does not select integer scales or a subsequence.

## 4. The two PS consequences have different logical meanings

Rearranging the positive quantities in CB10 gives, for \(A_R(u)\ge a_0>0\),
\[
\Xi_R(u)\ge a_0^2\,C_R^2/\lambda_R^4
\ge a_0^2W_{R/\sqrt2}^2/\lambda_R^2
\ge c_*a_0^2R^2.
\]
This is CB14. It is an unconditional cost obstruction for the actual source and every profile in the stated class. A family with bounded \(\Xi_R\) has \(A_R=O(R^{-1})\); it cannot retain a fixed positive \(A_R\). Adding an overlap norm constraint only restricts this already covered class.

The imported PS23 statement uses \(M=D_uG^{\circ2}D_u\), \(K_0=D_uGD_u\), \(\rho=\|K_0\|\), and \(\Xi=\operatorname{Tr}K_0^2\). Its allowed times satisfy \(36t\max u_i^2\le1/2\) and \(x=(36t\rho)^2<1\), with determinant parameter \(y=(36t)^2\Xi\). These are the objects that CB names. In particular, the bounded-\(\Xi\) application described by PS23 is subject to the genuine obstruction just proved.

PS24 separately chooses \(t=(20000\sqrt\Xi)^{-1}\) and states
\(\delta_R\ge A_R/(40000\sqrt\Xi)\) for a nonzero finite profile, without requiring \(\|M\|\le1\). CB15 defines the right-hand side as \(\mathcal L_R(u)\). Dividing CB10 by the positive \(40000\sqrt\Xi\) gives
\[
\mathcal L_R(u)\le s_*(R)/40000
\le C_*/(40000R).
\]
This holds for every admissible profile in the supremum, so it proves CB16.

The distinction is correctly maintained. CB14 bounds the physical cost needed for a positive coefficient. CB16 bounds the numerical certificate furnished by this particular PS24 formula. From
\(\delta_R\ge\mathcal L_R(u)\) and a small upper bound on \(\mathcal L_R(u)\), one cannot infer any upper bound on \(\delta_R\). The manuscript does not do so.

Nor does the argument identify every time choice in PS23 with the one used for PS24. The fuller bound retains \(\rho\) in addition to \(\Xi\), and its time-dependent factors differ when \(\rho/\sqrt\Xi\) is small. CB claims no obstruction to every possible use of that information and no source-sensitive determinant cancellation. That reserved scope is justified: the inequalities proved in CB alone do not provide such an exclusion.

## 5. Countable profiles, audit boundary, and final verdict

At a fixed real \(R\), let the copies be countable and \(\Xi<\infty\). Since every summand \(a_i a_jG_{ij}^2\) is nonnegative, the variance of any tail
\[
E(T_m-T_n)^2
=\sum_{n<i,j\le m}a_i a_jG_{ij}^2
\]
tends uniformly to zero as \(n\) grows. Thus \(T_n\) is Cauchy in L2. Its limit \(T\) is centered and has \(ET^2=\Xi\).

L2 continuity gives \(E(dT_n)\to E(dT)\). The identity \(E(dT_n)=\sum_{i\le n}a_i s_{x_i}\) has a nonnegative increasing right-hand side, so this sum converges to the displayed finite covariance. The partial \(A_n\) also increase and are bounded by \(s_*(R)\sqrt\Xi\). Their limit is finite and obeys the same inequality. This proves the countable versions of CB10, CB13, and CB14.

For \(\Xi>0\), the finite costs \(\Xi_n\) converge to \(\Xi\) and \(A_n\) to \(A\). Consequently their certificate ratios converge to \(A/(40000\sqrt\Xi)\), and the same ceiling follows. Indeed, the lower-bound interpretation for this ratio already follows by passing the finite PS24 inequalities to the limit while keeping the original \(\delta_R\) fixed. It need not assume a Hilbert-space-valued Gaussian noise vector. This is consistent with the separate countable completion stated in PS Section 6.

The zero source is excluded because its normalization is undefined; the zero observation profile is included in the inequalities and excluded from the ratio. The source is fixed and restored in full before varying its scale. These are the correct boundary conventions for all CB1–CB16.

No numerical, symbolic, graph, posterior, or current program was run. The only code operations were source reads and byte hashing. One initial lookup used an incorrect PS filename and failed; its actual filename was then taken from CB's link. A truncated aggregate source display was followed by targeted source reads and is not counted as a complete read. Only this new review file was written. The CB, PS, CQ, SD, earlier manuscripts, peer records, and navigation files remain unchanged.

The complete CB manuscript is accepted with its stated limits. Its contribution is the exact all-profile source/cost obstruction and the ceiling on the PS24 certificate. It does not prove that the critical deficit vanishes, exclude every use of PS23, solve the general cactus deficit budget, or close any of the original non-Gaussian conformal-limit obligations.
