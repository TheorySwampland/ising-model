# Independent review: complete moving-source posterior tensors

2026-10-09 UTC. Ising 3.3.5. Reviewer: moving_completion_review27 (/root/moving_completion_review27). This is an independent, nonauthor, nonblind review of the frozen [complete moving-source manuscript](../../author-packet/sources/CM/complete-moving-posterior-budget.md). The author is root. I first received this manuscript after its recorded freeze and supplied no construction, estimate, example or proof before that freeze.

## 1. Verdict and exact reviewed object

**PASS for CM1–CM28 and the intervening arguments, with their stated original-law hypotheses, parameter ranges and restricted equivalence. No mandatory mathematical or source-scope amendment was found.** The complete moving-source budget is now well defined and independent of a deterministic observation exhaustion. The displayed cutoff approximates it with error relative to the original \(J_3(R)\). Neither the relative budget itself nor the original non-Gaussian conformal scaling-limit conjunction is proved.

The frozen author object has:

| Identity | Value |
|---|---|
| Scratch body | batch27-complete-moving-posterior-budget.md |
| Intended canonical body | work/complete-moving-posterior-budget.md |
| UTF-8 bytes / literal LF | 19854 / 320 |
| SHA256 | def24e4e960b812d3c81a0d3657f953fba7c2cd5680dacdaceb4aba01757f34d |
| Git blob SHA-1 | 5feb6c6401b3125112a34fa39cbd1d166cb79919 |
| Author freeze | batch27-complete-moving-posterior-freeze.json |
| Freeze bytes / LF | 4576 / 61 |
| Freeze SHA256 | ea2ffd6488a518e9a75788317209f0e3746c97759c98008b9dce6f4500611559 |
| Freeze Git blob | 2955e78c1bda681ac423c78ae4d89c74357ab548 |

I read all 320 LF of the exact author main in one complete display and all 61 LF of its freeze. I subsequently reconstructed the operators, projection, source convergence, conditional-moment estimates, time integral and every numerical constant analytically. The verdict applies to this exact body, not to a future revision. The frozen main's pending-review sentence is historical; this separate review supplies the present disposition.

The main's 26/75 fixed-source completion is credited to the equal-standing peer Ising 3.3.3. I read its complete main and complete review, and reconstructed the self-contained PFT3–PFT4 and PFT7–PFT10 proof. Reading its remaining smoothing statements does not constitute a fresh review of their DO/SHF/HC ancestry. Those statements are not premises of CM1–CM28.

## 2. Original rates, trace class and coefficient convergence: CM1–CM8

The source and rates are exactly the full original Gaussian ones. At fixed real \(R\ge1\), \(|X|\le W<\infty\), \(G(0,0)=1\), and \(0\le G(0,x)\le1\). Therefore
\[
1\le\lambda\le W,\qquad
Q=W/\lambda\ge1,\qquad
\|s\|_{\ell^2}^2=\sum_xq_x=Q
\]
hold with deterministic finite \(Q\). In particular \(s\) is a strongly measurable \(\ell^2\)-valued signal. This says nothing about a white-noise sample being \(\ell^2\)-valued.

For each signal realization the rank-one positive operator \(s\otimes s\) is trace class with trace norm \(Q\). Its expectation is consequently a positive trace-class operator \(A\) with \(\operatorname{Tr}A=Q\). Equivalently the diagonal trace is \(\sum_xE s_x^2=Q\). The vector \(f=E[Xs]\) is well defined in \(\ell^2\), and \(\|f\|_2\le W\sqrt Q\). Thus CM3 uses actual Hilbert-space expectations, rather than a merely formal covariance matrix.

I checked the original-rate interface in PM and the selected FD passage. Its Gaussian convolution argument is specific to the original full source: the stationary covariance has a positive spectral measure, the lattice Gaussian has a nonnegative Fourier transform, and their product represents \(G*w\). Hence \(G*w\) is positive definite and
\[
0\le F_x=(G*w)_x\le (G*w)_0=\lambda.
\]
The finite-restriction Schur calculation with vector \(\sqrt w\) gives
\[
(A_I\sqrt w)_i
=\frac{\sqrt{w_i}}{\lambda}\sum_{j\in I}G(i,j)w_j
\le\sqrt{w_i}.
\]
It yields \(\|A_I\|_{\rm op}\le1\), and passage through finitely supported test vectors yields \(\|A\|_{\rm op}\le1\). Also \(q_xF_x\le w_x\). These are the inherited all-real FD/PM bounds in CM4, with unchanged \(\lambda\). No SQ comparison or new estimate for a critical exponent is needed.

Both \(1+TA\) and \(1+TA_I\) are bounded below by the identity for \(T\ge0\). Their inverse norms are at most one. Because the extended \(A_I\) has no cross-block entries and \(f_I\) is supported in \(I\), \(b_{T,I}\) is supported there and agrees with the finite-window coefficient in PM. CM5–CM6 do not invert \(A\).

Writing \(s_{\rm tail}=s-P_Is\), the exact rank-one difference is
\[
s\otimes s-P_Is\otimes P_Is
=s_{\rm tail}\otimes s+P_Is\otimes s_{\rm tail}.
\]
The respective signal norms are \(\sqrt{Q_{\rm tail}},\sqrt Q,\sqrt{Q_I}\) on every realization. Thus the operator estimate and the vector estimate in CM7 follow before any random operator-norm interchange is contemplated.

The resolvent difference has the correct order:
\[
(1+TA_I)^{-1}-(1+TA)^{-1}
=T(1+TA_I)^{-1}(A-A_I)(1+TA)^{-1}.
\]
Using its two contraction norms and \(\|f\|_2\le W\sqrt Q\) gives
\[
\|b_{T,I}-b_T\|_2
\le W\sqrt{Q_{\rm tail}}
 +TW\sqrt{Q_{\rm tail}}(\sqrt Q+\sqrt{Q_I})\sqrt Q
\le W\sqrt{Q_{\rm tail}}(1+2TQ).
\]
This verifies CM8, including uniform convergence for \(T\) in each bounded interval at fixed \(R\). It is not a scale-uniform bound with \(W,Q\) omitted.

## 3. The whole linear span and moving source: CM9–CM11

At fixed \(T>0\), finite coefficient vectors satisfy
\[
E|v\cdot Y(T)|^2=\|v\|_2^2+T\langle v,Av\rangle.
\]
The map from coefficients to random variables therefore extends continuously to \(\ell^2\), is bounded below by the identity norm, and has closed range. Since finitely supported vectors are dense in \(\ell^2\), its range is exactly the closed linear span of the complete countable record.

Accordingly
\[
L_T=\sqrt T\,b_T\cdot Y(T)
\]
means an \(L^2\)-convergent series. Its normal equations are
\[
E[(X-L_T)Y_x(T)]
=\sqrt T\{f_x-[(1+TA)b_T]_x\}=0.
\]
This establishes the actual best linear predictor for every coordinate and hence for the whole closed span. The finite optimal predictors converge to it by CM8 and the same norm identity. In particular this is not merely convergence to some linear candidate.

For the deterministic signal correction, Cauchy–Schwarz gives
\[
\sum_x\sqrt{q_x}|b_x|\le\sqrt Q\|b\|_2.
\]
The signal series is therefore absolutely convergent uniformly over all spin configurations, with the same assertion for the finite-window vector.

The nonnegative source bounds also pass correctly to the full operator. Entrywise \(A\ge0\), \(f\ge0\), and
\[
(Af)_i=\sqrt{q_i}\sum_jG(i,j)q_jF_j
\le\sqrt{q_i}\sum_jG(i,j)w_j=f_i.
\]
All terms are nonnegative and dominated by the finite right side. The same estimate holds for \(A_If_I\). For \(0\le T<1\) the grouped Neumann expansion converges in operator norm and has nonnegative summands. Hence \(b_T\ge0\), and \(f-b_T=TA b_T\ge0\). The positive cone of \(\ell^2\) is closed; norm continuity of the resolvent extends both inequalities to \(T=1\). This argument does not require convergence of the Neumann series at that endpoint.

Multiplication by \(\sqrt{q_x}\) gives
\[
0\le\sqrt{q_x}(b_T)_x\le q_xF_x\le w_x.
\]
Thus every coefficient in the moving source lies between \((1-T+u)w_x\) and \(w_x\) for \(0\le u\le T\le1\). Outside \(I\) the finite source coefficient is exactly \(w_x\), which satisfies the same bounds. The uniform source bound and its difference in CM11 follow:
\[
\|X_{T,u,I}-X_{T,u}\|_\infty
\le(T-u)\sqrt Q\,\|b_{T,I}-b_T\|_2.
\]
This is a deterministic coefficient comparison. No sign or monotonicity of a posterior fourth cumulant follows from it, and none is used.

## 4. The credited conditional increment and tensor completion: CM12–CM15

The increment estimate permits a bounded spin function depending on the entire original configuration; it need not have finite support. Conditional on the existing record \(\mathcal O\), the joint law of that bounded target and finitely many added signals is an arbitrary bounded prior. The new noises must be independent of both this prior and the existing record, as explicitly required in the frozen text.

For the finite additional process \(H_a=a s_J+B_a\), normalized Bayes differentiation gives the posterior-mean martingale
\[
dm_a=\sum_{j\in J}
\operatorname{Cov}(B,s_j\mid\mathcal O,H_a)\,dW_{a,j}.
\]
Conditional variance bounds are \(\operatorname{Var}(B\mid\cdot)\le1\) and \(\operatorname{Var}(s_j\mid\cdot)\le q_j\). Itô isometry therefore bounds its complete squared increment by \(u\sum_{j\in J}q_j\). The endpoint is sufficient for the finite Brownian observation path. At \(u=0\) the increment is zero.

For \(\mathcal O=\mathcal O_I(u)\), the complement noises in the original product experiment have exactly the required independence. Increasing finite subsets of \(I^c\) and bounded conditional-expectation convergence in \(L^2\) prove CM12 for the entire complement. No ferromagnetic property of a conditional prior is asserted or needed.

For four occurrence-labelled variables normalized by \(M,\sqrt{q_i},\sqrt{q_j},\sqrt{q_k}\), each conditional moment has absolute value at most one. Partitions into one through four blocks have counts \(1,7,6,1\); the absolute coefficients are \(1,1,2,6\). Their weighted sum is
\[
1+7+12+6=26.
\]
This proves CM13 for any deterministic bounded source. If that source is zero the assertion is immediate without normalization.

Between the two records, telescope each moment product through its number of blocks. Apply CM12 to each changed normalized moment and bound the other factors by one. Minkowski's inequality yields the count
\[
1+2\cdot7+3\cdot12+4\cdot6=75,
\]
which proves CM14. All partitions are of occurrences; coincident physical sites remain in the formulas.

The inside and outside triple sets are orthogonal coordinate subspaces. Their squared costs therefore add without a factor two:
\[
M^2\{75^2uQ_{\rm tail}Q_I^3
       +26^2(Q^3-Q_I^3)\}.
\]
The full ordered weight sum is \(Q^3\), including repeats. It is finite. This both proves CM15 and establishes that the complete tensor belongs to \(L^2(\Omega;\ell^2)\). These are the displayed self-contained PFT3–PFT4/PFT7–PFT10 mechanisms, correctly credited as earlier peer results.

## 5. Moving-source convergence and measurable time integration: CM16–CM20

The tensor in CM16 has the exact PM source \(X_{T,u,I}\), original rates and original denominator \(6V\). Insert the finite-record tensor for \(X_{T,u}\) between the two tensors. Multilinearity and CM13 bound the source change by
\[
26(T-u)\sqrt Q\,Q_I^{3/2}\epsilon_I(T).
\]
Applying CM15 to the unchanged deterministic source \(X_{T,u}\), with bound \(W\), gives the second term of CM17. Their sum is the triangle inequality in the same tensor Hilbert space, so no comparison of posterior signs is hidden here.

Replacing \(T-u\) by \(T\) and \(u\) by \(T\) gives CM18. In conjunction with CM8 it tends to zero along every deterministic exhaustion at each fixed \(R\), uniformly for \(0<T\le1\). The statement is precisely a supremum of \(L^2\) norms. It does not estimate a pathwise maximum or place a supremum inside expectation.

The time-measurability argument is sufficient for the integral claimed. Use countably many independent Brownian channels. For a fixed \(T\) and finite \(I\), finite-record posterior moments of the bounded deterministic source are jointly measurable in \((u,\omega)\); the source is affine in \(u\). On a fixed countable exhaustion, for each fixed positive \(u\), bounded conditional-moment martingales converge to conditioning on the full endpoint record. Fubini then gives joint measurable versions for almost every \(u\). Defining arbitrary values on a remaining time-null set does not alter the integral. At a separately fixed \(u\), the usual conditional-expectation \(L^2\) class supplies the stated tensor and CM17. Time zero can be handled directly by the independent-noise/prior tensor and does not require division by \(\sqrt u\).

No joint measurability in a scale limit or construction of a countable-dimensional innovation SDE is used. The whole conditional record at a fixed time is sufficient for these comparisons.

For fixed \(T>0\), equip time with the probability measure \(3u^2T^{-3}\,du\) on \([0,T]\). Each tensor has norm at most \(26WQ^{3/2}\), so it belongs to the resulting product Hilbert space. Its norm divided by \(\sqrt{6V}\) is exactly the square root of the corresponding integrated budget. The reverse triangle inequality yields
\[
\left|\sqrt{\overline{\mathcal Q}_4(T;I)}
-\sqrt{\overline{\mathcal Q}^{\rm all}_4(T)}\right|
\le \frac{E_I(T)}{\sqrt{6V}}.
\]
This proves CM20 and hence actual convergence, not merely a lower semicontinuity statement. It identifies the same complete value for every deterministic exhaustion. There is no exchange of a liminf with the time integral.

## 6. Both complete-record conversions: CM21

I checked the relevant terminal-martingale and parity conversions in the complete PM/PP input. The former has the finite-window constant \(e^{T^2/2}/(1-T)^2\), with the \(3\) in the time integral canceled by its normalization. Its source is the same terminal- and window-dependent source in CM16. The finite nonlinear posterior projections and finite best linear projections converge separately in \(L^2\); their difference in energies need not be monotone. The coefficient description in CM9 agrees with that complete linear projection.

Consequently CM20 identifies PM21's lower limit with \(\overline{\mathcal Q}_{4,R}^{\rm all}(T)\). This proves the first inequality of CM21 with all original normalizers retained.

For the fixed-source inequality, PP's even-output argument gives
\[
N_{R,I}(t)\le
\frac{t^3}{6(1-t)^3}
E\|\kappa_4(X_R,s^3\mid\mathcal O_I(t))\|^2.
\]
Its factor \(1/6\) comes from removing the whole linear projection in the odd-function derivative inequality; the relevant centering is the gradient of a Poisson solution, not the mean gradient of the residual. Division by \(V_R\) and the definition of \(\mathcal Q_4\) cancel that \(6\). The credited fixed-source strong completion then identifies PP6's lower limit and proves the second inequality of CM21 with coefficient \((1-t)^{-3}\).

Thus using coefficient one rather than the older PFT5 coefficient six is justified by the distinct PP input. Neither inequality is extended to \(t=1\) or \(T=1\), where the displayed curvature denominators vanish. The tensor convergence itself remains valid at those endpoints. CM21 pays an upper conversion, not a relative upper budget.

## 7. The single repeated-index normalization and all constants: CM22–CM24

At zero field, \(EX=E\sigma_0=0\) and \(\sigma_0^2=1\). Direct expansion gives
\[
\kappa_4(X,\sigma_0,\sigma_0,\sigma_0)
=E[X\sigma_0]-3E[X\sigma_0]E[\sigma_0^2]
=-2\lambda.
\]
Since \(q_0=1/\lambda\), the weighted \(000\) entry is \(-2/\sqrt\lambda\) and its square is \(4/\lambda\). This is one term of the complete ordered triple norm, with no permutation factor and no omission of a repeated index. Therefore
\[
6VJ_3(R)\ge4/\lambda,\qquad
J_3(R)\ge2/(3\lambda V)\ge2/(3W^3)>0.
\]
The last step uses only \(V\le W^2\) and \(\lambda\le W\). It gives no lower bound uniform in \(R\).

For CM23, \(T\le1\) and \(Q\ge1\) give
\[
\epsilon_I(T)\le3WQ\sqrt{Q_{\rm tail}}.
\]
The first term of CM18 is thus at most \(78WQ^3\sqrt{Q_{\rm tail}}\). The squared second term is at most
\[
W^2Q_{\rm tail}(5625Q^3+2028Q^2)
\le7653W^2Q^3Q_{\rm tail}.
\]
Here \(2028=3\cdot26^2\), obtained from \(Q^3-Q_I^3\le3Q^2Q_{\rm tail}\). Using the scalar two-term square bound and \(Q^3\le Q^6\) yields
\[
E_I(T)^2\le2(78^2+7653)W^2Q^6Q_{\rm tail}
=27474W^2Q^6Q_{\rm tail}.
\]
The fixed-source error is only the second term and satisfies the same looser common bound.

Dividing the square of CM20 by \(J_3(R)\) and using CM22 gives
\[
\frac{E_I(T)^2}{6VJ_3(R)}
\le\frac{27474}{4}\lambda W^2Q^6Q_{\rm tail}
=\frac{27474}{4}W^2Q^6W_{\rm tail}.
\]
Since \(Q=W/\lambda\le W\), this is at most
\[
(27474/4)W^8W_{\rm tail}<83^2W^8W_{\rm tail}.
\]
Taking square roots gives CM24 exactly. The constant \(83\), the power \(W^4\) in the square-root error, and the power \(W^8\) in its square are consistent. The same derivation covers the fixed-source error for \(0\le t\le1\), including \(t=0\).

## 8. Gaussian tail and the explicit relative cube: CM25–CM26

For a decreasing positive Gaussian,
\[
\sum_{n\in\mathbb Z}e^{-n^2/(2R^2)}
\le1+\sqrt{2\pi}\,R
\le(1+\sqrt{2\pi})R
\quad(R\ge1).
\]
Taking the product of three one-dimensional sums proves \(W\le C_1R^3\) with the stated \(C_1\).

Outside the physical cube \(I_L\), \(|x|>L\). Splitting the original Gaussian into two factors with denominator \(4R^2\) bounds one by \(e^{-L^2/(4R^2)}\); summing the other over all of \(\mathbb Z^3\) gives
\[
W_{\rm tail}(I_L)\le
(1+2\sqrt\pi)^3R^3e^{-L^2/(4R^2)}.
\]
This proves CM25 for all \(L\ge0\) without introducing an untracked polynomial in \(L/R\).

The error from CM24 is consequently at most
\[
83C_1^4\sqrt{C_2}\,R^{12+3/2}e^{-L^2/(8R^2)}
=C_*R^{27/2}e^{-L^2/(8R^2)}.
\]
CM26's ceiling guarantees
\[
\frac{L^2}{8R^2}
\ge\frac{27}{2}\log(2+R)+\log(C_*/\eta).
\]
Substitution gives \(\eta[R/(2+R)]^{27/2}\le\eta\), as asserted. The numerical exponent \(27\) inside the square root and the factor \(2R\) are correct.

For each fixed \(0<\eta\le1\), this is a deterministic finite family of physical cubes of size \(O_\eta(R\sqrt{\log(2+R)})\). It is independent of \(T,t\), and of the observed data. The approximation remains under the original infinite spin state and full source, with only the observation record restricted. A scale-dependent decreasing \(\eta(R)\) enlarges the specified family and is not covered by the fixed-\(\eta\) size claim without retaining that dependence.

## 9. Precise equivalence and remaining OPEN targets: CM27–CM28

The error estimate compares square roots. Thus a bound \(\overline{\mathcal Q}_4(T;I_L)\le C_\tau J_3(R)\) on the one specified cube family gives
\[
\sqrt{\overline{\mathcal Q}^{\rm all}_4(T)}
\le(\sqrt{C_\tau}+\eta)\sqrt{J_3(R)},
\]
and hence CM28. The reverse comparison gives the same constant transformation. The factor is \((\sqrt{C_\tau}+\eta)^2\), not \(C_\tau+\eta\) or an additive error independent of \(J_3\).

For each fixed \(\tau\in(0,1)\) and fixed \(\eta\in(0,1]\), this proves equivalence of the existence of finite uniform constants, independent of \(R,T\), for the complete moving-source budget and the specified finite-cube budget. CM20 identifies the complete budget with PM22's lower limit along every deterministic exhaustion; consequently it also establishes the stated equivalence with PM22. It does not require the cubes in CM26 themselves to be an observation exhaustion at each fixed \(R\).

The source in the cube problem is still the full original \(X_R\) with its exact finite-window terminal correction. A proof for a truncated source, recalibrated \(\lambda\), different spin domain, or different posterior law would not prove CM27.

The fixed-source argument gives the corresponding equivalence between its complete-budget criterion and the specified cubes. The frozen PF18 quantifies over every finite observation set. The displayed tail comparison alone does not recover a scale-uniform constant for all such sets from the complete bound: \(W_{\rm tail}\) can be large for an arbitrary set, and the resulting error includes \(W^4\). The manuscript correctly avoids claiming equivalence with that stronger finite-window supremum. It likewise does not prove that PF18 and the complete criterion are mathematically inequivalent by some other method.

CM27 and its fixed-source counterpart remain OPEN. The cutoff approximates the desired budget relative to \(J_3\); it does not estimate the size of that budget relative to \(J_3\). CM22 only makes the normalization legitimate and pays the tail calculation; it cannot supply a fixed positive Binder, native-capacity or \(J_3\) amplitude.

The separate PFT same-SQ small-strength modulus is credited as such. Its all-real extension, linear-in-\(J_3\) strengthening and DO/SHF ancestor chain are not adopted here. No finite-star result is used in CM1–CM28. The original fixed pure-power normalization, unique nonzero full-real-mesh law, all mixed Schwartz moments, non-Gaussianity, OS/clustering, smooth separated kernels and full finite-admissible Möbius/SCT covariance remain the unresolved original conjunction.

## 10. Sources, independence and execution boundary

The following source bodies were actually read in this review:

| Body | Reading | Bytes / LF | Git blob |
|---|---|---:|---|
| Exact CM main | Complete LF1–320 | 19854 / 320 | 5feb6c6401b3125112a34fa39cbd1d166cb79919 |
| Exact CM freeze | Complete LF1–61 | 4576 / 61 | 2955e78c1bda681ac423c78ae4d89c74357ab548 |
| Own PM/PP main | Complete LF1–300, 301–600, 601–857 | 44596 / 857 | ac18ce1658750fbb4e1071f61c1de743b9381451 |
| Own complete PM/PP review | Complete LF1–168 and 169–332 | 32905 / 332 | a47768e3e259838e40087695c72d9911b0f09947 |
| Own FD main | Selected LF180–273 only | 16779 / 273 | 8f3f6ab6b46b35a64af11e5e6fbd081345caed0f |
| Peer PFT main | Complete LF1–288 | 19195 / 288 | fbdf1850722664e903b53bd8c92b7606f8a4f42a |
| Peer complete PFT review | Complete LF1–219 | 23370 / 219 | 26e633fced7165ab08d2cc3c484fb3a85d1cf550 |
| Root AGENTS.md | Complete LF1–31 | 998 / 31 | 7420ad91d0284bae8b03d6ade14b414c04de92a6 |

The first combined PFT display was truncated by the aggregate output limit. I repaired this with separate complete displays of both files before completing the review. The peer raw container was parsed only for exact-string comparison and provenance. Both cache files match its full UTF-8 content strings and the recorded immutable pin 1234c931550c853691e306f335d25ef4360f3d4b. The companion records their SHA256 identities and URLs. I did not independently refetch that remote pin, and these local identity checks do not claim a new remote publication audit.

The PM/PP body has SHA256 bd585083bc056f8cf1f26aab30feb04fe9c83711c05c093bf406fe323693e84e. Its received publication provenance is eeeeef26595647ea2fd6322d13f3ef4658443740. Its complete existing review has SHA256 e65b54150a6b8c7d7a25e8a4acd3560c514b01320917ee41457565346b23ae17. I used PM's original-rate and terminal-integral interface and PP's conversion, not the old review verdict as a replacement for checking those steps. No new complete review of PM's unused cumulant-flow/two-spin claims, FD's full current construction, or their ancestry is claimed.

The peer main is [PFT at the received immutable pin](https://github.com/TheorySwampland/ising-model/blob/1234c931550c853691e306f335d25ef4360f3d4b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/complete-posterior-fourth-tensor-and-small-strength-budget.md). Its SHA256 is 663e912525db460a09eb2cd504510420b703ff72b54aae809f34cbff54e8712c. The full received review has SHA256 a47f2c4d9e484dd5e46792f02d5722399c15f33cb145276b38c2a4369af7ba8c. Only the explicitly reconstructed self-contained completion portions are direct mathematical inputs to this CM review. All units have equal standing; source adoption follows the stated law, hypotheses and proof.

No new primary-paper reading or literature-priority survey was undertaken. The older primary references in PM and the separate source chains in PFT remain attributed at their documented scopes. In particular a whole-body reading of PFT's main and review does not claim that I freshly fetched or proved DO, SHF, HC, DSS or every quoted source.

I read no AGENTS2 contents. Mathematical programs, symbolic checkers, simulations, enumerations, quadrature and legacy-helper replays: zero. Shell and uv Python were used only for source reading, exact-string/metadata checks and writing this permitted scratch review with its identity companion. There were no author-body changes, repository writes, peer edits, remote operations or person-directed external messages in this review task.

The review companion binds this finalized review and all stated local source identities. This review does not contain the companion's hash, and the companion does not contain its own hash, so the identity graph has no self-reference. **Required amendments: none.**

