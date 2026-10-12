# Complete independent nonauthor review of OC21

Reviewer: /root/peer_survey_early. Date: 2026-10-12 UTC.
Reviewed author: /root/own_unit_audit.

**Decision: PASS. Mandatory mathematical corrections: 0. Mandatory source or scope corrections: 0.**

This review covers the complete frozen main, OC1--OC25, the full exact checker, its frozen output, and the author-freeze receipt. I did not develop OC21 with its author and supplied no mathematical amendment before its freeze. My development role in the separate HC/cavity branch is explicitly separate and prevents me from independently reviewing HC; it does not supply a review vote or an input to this OC review.

## 1. Exact bodies reviewed

| Artifact | Bytes | SHA256 |
| --- | ---: | --- |
| current-occupancy.md | 20234 | e85683d686fe3d2c477e38546128ea50e2f8259601ae0f6aa0fe02749413cfd6 |
| finite-cycle-check.py | 6236 | d91cd217853d3b0ac81c9e0de65acd11cfca1fd4104174b11014e77e9705851e |
| finite-cycle-check.json | 2682 | 24db9062edecd2630b3081828da662cd5a51978a5902623b9b020f67a4b34f15 |
| author-freeze.json | — | 8f685e233e81f0a8c97214f62f0fe0d8162dda757ccca8b5347368c1bc1b6a95 |

All identities were rechecked after the mathematical review; the frozen author files remained unchanged. I reran an exact byte copy of the checker in review-run/ so its output could not overwrite the frozen author result. The independent execution passed all 14 checks and reproduced the output byte for byte, with the same SHA256 above. The standard-library interpreter command was python3 review-run/finite-cycle-check.py. No extra graph or parameter scan was performed.

The numerical program is an exact finite verification, not the proof of the infinite-volume, Gaussian-source, or one-dimensional limiting statements. I separately derived the cycle fractions from partition sums and the limiting distribution from its endpoint and geometric-tail law, as recorded below.

## 2. Primary and repository source scope

I directly opened the primary [Aizenman--Duminil-Copin paper, arXiv:1912.07973v4](https://arxiv.org/pdf/1912.07973v4), the 58-page version whose header identifies v4, 17 June 2021. I read Appendix A.1--A.2, including Lemma A.1, Corollary A.2, Proposition A.3, its proof, and Remarks A.4--A.5; the proposition/proof pages 50--51 were also retrieved as page images. This is a direct primary check, not reliance on a later paper's quotation or the author's source summary. I did not reread the entire ADC paper.

The primary gives the one-visit identity, the two possible three-edge chain upper terms, and the comparison with a subtracted vacuum connection probability in A.13. Its A.17--A.18 give the lower and target-set comparisons. The mixed auxiliary labels in A.14--A.16 are indeed present. OC4--OC7 provides a valid finite derivation that avoids adopting those labels. The paper expressly leaves the extension to arbitrary visit order unproved, and OC does not assume it.

The fixed-subcritical current process and complete-component passage remain the explicit P332 EFNR18--EFNR21 input at immutable main 7ba29d5ef91d706ed84c3a845880e4b312dd9a67. I had completely read that EFNR main and checked this passage in the preceding IW review. It is reused at the same source depth; no new independent certification of its whole primary ancestry is claimed. The Gaussian geometry and original-normalization interface in IW were also checked in that review. No new theorem from the separate HC candidate is used to certify OC.

As an optional editorial clarification only, the first sentence of OC Section 2 could refer to “Appendix A.1--A.2, through Proposition A.3” rather than “Appendix A.1--A.3”; Section A.3 of the paper is the spectral representation. The manuscript's precise source paragraph and numbered references already remove the ambiguity, so this is not a mandatory correction.

## 3. Original current law and susceptibility normalization

OC1 is the exact switching identity with the original source partitions. Moving the pair \(xz\) between the two colors preserves the union sum, and on the event that \(z\) belongs to the physical \(x\)-component gives source sets \(xz\) and \(zy\). Consequently the normalizer is exactly \(G_H(x,z)G_H(z,y)/G_H(x,y)\).

Physical marks are correctly retained when labels repeat. For example, at \(x=y\), OC1 becomes the vacuum-pair connection identity \(P(z\in C_x)=G_H(x,z)^2\). At \(z=x\) or \(z=y\), it reduces to the certain-membership case. Terms with zero original source denominator are correctly excluded before defining a conditional law.

Summing the finite identity with the stated prior gives
\[
 P_H^\chi(z\in C)
 =\frac{G_H(0,z)\chi_H(z)}{\chi_H(0)}.
\]
Thus the finite-box row correction in OC2 is essential and correct. Only after the fixed-subcritical infinite-volume passage may translation invariance make the susceptibility rows equal. This proves OC3, including \(E^\chi|C|=\chi\) by monotone convergence.

The fixed-source total variation passage from EFNR, followed by domination by \(G_\beta(0,y)\), suffices for these summed identities because \(\beta<\beta_c\) is fixed first. No critical infinite-susceptibility endpoint probability has been defined or silently substituted.

## 4. Two-source comparison and its retained negative term

I reconstructed OC4--OC7 from the finite partition sums. Let \(T\) be the union of the complete vacuum-pair components meeting the fixed target set, and restrict to \(E=\{u\notin T\}\). If an endpoint \(v\) is in \(T\), a current with sources \(uv\) cannot realize this configuration: its restriction to \(T\) would have one source. Otherwise the extra sourced partition is entirely in \(H\setminus T\).

For each exact internal two-current configuration of \(T\), the ratio of the sourced and vacuum outside weights is therefore
\[
 q_a(T)q_b(T)
 =\frac{G_{H\setminus T}(u,a)}{G_H(u,a)}
  \frac{G_{H\setminus T}(u,b)}{G_H(u,b)},
\]
with zero factors for endpoints in \(T\). The corresponding one-source changes have one factor. The complete cut has both counts zero, and there is no additional exterior conditioning. This proves the three equalities OC5 with the same vacuum measure, including repeated-root sources.

GKS gives \(q_a,q_b\in[0,1]\). Expanding
\[
 (1-q_a)(1-q_b)\ge0
\]
gives exactly the remainder in OC6. In particular the subtraction of the vacuum connection probability and the sign of the remaining expectation are correct. The inequality \(q_aq_b\le q_a,q_b\) gives OC7. Neither argument asserts FKG or stochastic monotonicity of complete current supports.

For OC8 the switch at \(z\) also preserves the union component and its membership event for \(w\). Multiplying the two-source comparison by its exact prefactor yields the two chain terms in OC9. The vacuum term is \(G_H(z,w)^2\), so the subtracted coefficient is
\[
 G_H(0,z)G_H(z,y)G_H(z,w)^2.
\]
The lower comparison gives OC10. At fixed subcritical parameters, sum over \(y\) before using translation invariance. Applying the two choices of pivot then gives exactly
\[
 g\max(a,b)\le P^\chi(z,w\in C)
 \le g(a+b)-g^2\max(a,b).
\]
The repeated-site cases \(z=w\), \(z=0\), and \(w=0\) reduce to equality, which independently checks the physical-mark convention.

OC12 is also valid. Switching the pair \(zw\) gives the factor \(G_H(0,y,z,w)G_H(z,w)\) for the unrestricted event \(z\leftrightarrow w\). Either both vertices lie in the root component, or both are outside. Conditional on the complete root component, the actual complement has two independent vacuum currents; its connection probability is \(G_{H\setminus C}(z,w)^2\). No additional term occurs and no hole correction may be dropped. The formula remains correct at \(z=w\), where the inside and outside alternatives sum to one.

## 5. Gaussian mass and the stated full-loss quantile

Expanding \(M_f^2\), applying the two chain upper terms, and using Tonelli gives
\[
 E^\chi M_f^2
 \le 2\sum_z f_zG_\beta(0,z)
                  \sum_wf_wG_\beta(z,w).
\]
No independence of membership indicators is used. For the Gaussian, its positive Fourier transform multiplies the positive spectral measure of the covariance sequence. The resulting convolution is positive definite, and hence is bounded in absolute value by its value at the origin. It is already nonnegative, so its supremum is \(\mu_R\). This proves the exact constant \(2\) in OC14.

The second-moment argument supplies only
\[
 P^\chi(M_R\ge\theta\mu_R)\ge(1-\theta)^2/2.
\]
It does not supply a probability tending to one. The manuscript preserves that distinction throughout.

The full deletion variance splits into its nonnegative exterior loss and its touch portion. If \(\alpha=\sum_{z\in C}w_R(z)F_R(z)\), the internal double sum is at most \(\alpha\), because \(F_R\) includes all nonnegative source terms. Thus the touch portion is at least \(\alpha\). Reflection symmetry and the Gaussian identity give
\[
 F_R(z)=w_R(z)\sum_vG_\beta(0,v)w_R(v)
                  \cosh(z\cdot v/R^2)
 \ge w_R(z)\mu_R.
\]
Consequently \(\Delta_{\beta,C}(w_R)\ge\mu_RM_{R/\sqrt2}(C)\), as claimed in OC16.

The pointwise Fourier comparison
\[
 \widehat w_R\le2^{3/2}\widehat w_{R/\sqrt2}
\]
follows term by term from the Poisson expression. Integrating against the positive covariance spectral measure gives \(\mu_{R/\sqrt2}\ge2^{-3/2}\mu_R\). Applying OC14 at radius \(R/\sqrt2\) proves OC17. In particular \(\theta=1/2\) yields probability at least \(1/8\) and threshold \(2^{-5/2}\mu_R^2/C_R\); both constants are correct.

The denominator remains the original critical \(C_R\), whereas both means \(\mu\) are at the stated subcritical temperature. OC18 correctly bounds the threshold produced by this proof by \(8q_R^{\rm vol}\), using the original Gaussian comparison and infrared source estimate. It does not bound the random loss from above.

Therefore this result supplies neither a fixed positive loss threshold nor the small low-loss probability required by IW21. The manuscript explicitly says so. No expectation or Paley--Zygmund conclusion is promoted to high-probability control.

## 6. The volume Laplace differential inequality

The random target-set argument is legitimate. Mark a finite set independently with probability \(1-e^{-t}\), use OC6, then exhaust the marking set. Conditional avoidance becomes \(e^{-t|C|}\); all relevant components are finite at the fixed subcritical temperature. Taking complements of OC6 yields the lower bound OC19 for the two-source Laplace functional, with the correct direction.

Differentiation of \(L_\chi\) is justified by \(E^\chi|C|=\chi<\infty\). Inserting the membership sum and switching at \(z\) preserves the extra factor \(e^{-t|C|}\), so
\[
 -L_\chi'(t)=\chi^{-1}\sum_{z,y}G(0,z)G(z,y)
                  L_{0z,zy}^{(z)}(t).
\]
The first one-source term from OC19 sums to \(\chi L_\chi\), since its component contains both \(0\) and \(z\). The second term gives the same answer after translation invariance of the infinite-volume law. The vacuum term is \(\chi L_{00}\). This proves
\[
 L_\chi'+2\chi L_\chi\le\chi L_{00}\le\chi e^{-t}.
\]
The root is always present, which justifies the last inequality.

Integrating the scalar inequality gives the first upper bound in OC20 exactly. Its further relaxation follows from
\[
 2\chi(1-e^{-t})\ge1-e^{-2\chi t}
 \quad(\chi\ge1,t\ge0);
\]
the difference vanishes at zero and has derivative
\(2\chi(e^{-t}-e^{-2\chi t})\ge0\). Jensen supplies the lower bound \(e^{-\chi t}\). The manuscript correctly identifies the retained positive constant in the upper relaxation at fixed \(t\chi\) and large \(\chi\).

## 7. Exact six-cycle calculation and checker audit

The six displayed lattice vertices form an induced nearest-neighbor six-cycle: no nonconsecutive pair is at lattice distance one. Its coupling \(J=\log2\) is a finite calibration parameter, not the physical three-dimensional \(\beta_c\).

For \(\tau=3/5\), the cycle partition and source formulas give
\[
 G(0,1)=\frac{5295}{8177},\qquad
 \chi=\frac{29792}{8177},\qquad
 P^\chi(C=\{0\})=\frac{781250}{7612787}.
\]
The singleton can arise only in the repeated-root source sector. Both colors must have zero counts on the two incident edges; the remaining path partitions give OC21. Since avoiding both neighbors makes the rooted cycle component a singleton, inclusion-exclusion then gives
\[
 P^\chi(1,5\in C)=\frac{3027753}{7612787},
\]
\[
 P^\chi(1,5\in C)-G(0,1)^2
 =-\frac{1344533994}{62249759299}<0.
\]
I checked the subtraction in rational integers, not from a decimal sign.

There is also an independent closed FK calculation. At \(p=3/4\), use open-edge weight \(3\), closed-edge weight \(1\), and cluster weight \(2\). The cycle partition is \(5^6+3^6=16354\). Forcing the two edges at the root closed gives weight \(2500\), hence FK singleton probability \(1250/8177\). Its two-neighbor joint probability is
\[
 2(5295/8177)-1+1250/8177
 =3663/8177=99/221,
\]
which differs from the current joint probability despite identical one-site marginals.

The checker implements these actual laws. At \(J=\log2\), the complete factorial edge sums are \(1\), \(\cosh J-1=1/4\), and \(\sinh J=3/4\). The common factor \(4\) per edge cancels; there is no current-count cutoff. The 65 vacuum states consist of \(2^6\) even-sector support choices and the all-odd cycle. The 189 source-mixture states include the repeated-root vacuum sector and both source-path parities for every other endpoint.

The checker pools source states with raw factorial weight, which is precisely justified by cancellation of the susceptibility endpoint prior against its source partition. Its normalization test is the correct identity \(Z^\varnothing\sum_yZ^{0y}\). The independent spin weights \(4,1\), FK weights \(3^{|E_{\rm open}|}2^{k}\), component traversal, and all probability sums were checked against their model definitions before rerunning the program.

Thus OC22 is an exact failure of membership association in the stated finite current mixture. It is not an infinite critical cubic counterexample, and the manuscript does not present it as one.

## 8. The one-dimensional law and limiting normalization

On the infinite free chain, a vacuum current has even parity on each edge. A fixed \(0Y\)-source current has odd parity exactly on the unique finite path between its endpoints. Conditional factorial weights factor over edges; off that path the two even counts have a zero union with probability \(\operatorname{sech}^2\beta=1-\tau^2\).

Hence the two outside positive runs have the independent geometric laws in OC23, also at \(Y=0\). Their conditional law does not depend on \(Y\), which proves the stated independence in the endpoint mixture. Direct summation gives
\[
 E|Y|=\frac{2\tau}{1-\tau^2},\qquad
 EL=ER=\frac{\tau^2}{1-\tau^2},\qquad
 E|C|=\frac{1+\tau}{1-\tau}=\chi.
\]

Let \(\varepsilon=1-\tau\). The exact endpoint tail converges under scaling \(\varepsilon|Y|\) to the exponential law of rate \(1\), and each geometric tail under \(\varepsilon L,\varepsilon R\) converges to rate \(2\). Independence is retained, while \(\varepsilon\chi\to2\). Dividing by \(\chi\) therefore gives the independent sum
\[
 Z=\operatorname{Exp}(2)+\operatorname{Gamma}(2,4)
\]
with the rate convention stated in the manuscript. Its Laplace transform is exactly OC24.

For a separate check, the transform factors as
\[
 \frac{32}{(t+2)(t+4)^2}
 =\frac8{t+2}-\frac8{t+4}-\frac{16}{(t+4)^2}.
\]
Its integrated density gives
\[
 P(Z\le a)=1-4e^{-2a}+(3+4a)e^{-4a}.
\]
The law is continuous, so weak convergence justifies the strict moving threshold \(|C|<\chi/2\). Evaluating at \(a=1/2\) gives exactly \(1-4/e+5/e^2>0\), proving OC25.

This family has a varying one-dimensional coupling and concerns total component mass. It is not the original three-dimensional critical Gaussian-source deletion-loss family. The author's restricted conclusion about the limits of the general concentration inputs is correct.

## 9. Final disposition

All numbered assertions OC1--OC25, their laws and normalizers, their finite-to-infinite passages, the exact finite fractions, and the one-dimensional scaling normalization pass this review. The new deductions keep their credited classical inputs distinct. The Gaussian mass estimate gives a fixed-probability statement at a vanishing guaranteed loss threshold, and the remaining IW21 requirement stays open.

The frozen author main, checker, and output identified in Section 1 are accepted with zero mandatory changes. Any later mathematical amendment needs its own review; a formula-preserving publication integration may be checked and bound separately. This acceptance does not certify HC, higher-order current path inequalities, a Binder floor, or the original non-Gaussian conformal-limit target.
