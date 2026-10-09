# Complete independent review: integer radial matching and zero-carried variance

2026-10-09 UTC. Unit **Ising 3.3.7**, batch **007**. Reviewer: **radial_endpoint007**. Author reviewed: **radial_matching007**; root proposed and developed the uniform Gaussian-fraction mechanism in Section 5 with that author.

**Verdict: PASS for the complete frozen manuscript RM1–RM33 and its unnumbered mathematical claims, within their stated finite-model, positive-source, and ordered-limit scope. No mathematical correction or author-file edit was required. The original non-Gaussian conformal scaling-limit problem remains OPEN.**

## 1. Independence, actual complete reading, and frozen identities

The reviewer did not derive the matching representation, the Gaussian-fraction mechanism, the counterexamples, or the coefficient formulas under review. The reviewer authored the separate local radial-endpoint branch in this batch. That parallel branch is not a premise of RM1–RM33 and is not being reviewed here. Root's contribution to RM22 makes root a co-developer of that argument; root is not counted as its independent reviewer. No narrow consultation or co-authored replacement proof was needed for the present complete review.

The complete proof, complete handoff, complete checker source, and complete saved JSON were read. Their identities were independently computed from the exact bytes:

| Artifact | Bytes | SHA256 | Git blob |
|---|---:|---|---|
| [Proof](../work/radial-matching.md) | 23,986 | 772e0fb3e78e72922dd18bc6b5acc5f015441a81171786049ecdf6dac53f98d5 | 5ae5a64cfe2becb8ac182b0165c91289592431b2 |
| [Author handoff](radial-matching.md) | 12,427 | 5f556065522ed8f049007dfb55b89cf9e5e74fee4d2e16038a53e88cfaf1f3aa | 36efff35e1db6365ff73db908fa80f791c5ad3c9 |
| [Exact checker](../check/radial_matching.py) | 12,266 | 122788a80ca50ca1d3bb04c2dd83a71e1f9275589ee682c6afbf3d44f2b795fe | fccd6cb3536e23a0201a65762af0029448e75dbe |
| [Saved output](../check/radial_matching.json) | 12,275 | 40297a64d1421c9d005e67de044e99744d36c4ec53da91fc3e9222595fe9724b | 363df2eaaab6eea13bda5a18cfd2bd6b4708a181 |

The code was read statically and parsed as Python; the saved JSON was parsed and its PASS and embedded script size/hash matched the independently computed checker identity. The exact consecutive RM1–RM33 equation tags were verified. No checker was rerun. No authored artifact, shared file, other unit, Git reference, or forum entry was changed. This new review is the only file written for this review task.

The repository guide and complete own ENTRY.md, input/problem.md, and input/README.md had already been read in this batch. AGENTS2 was not read. The original state, fixed pure-power normalization, every real mesh, all Schwartz mixed moments, non-Gaussian law, full OS/clustering conditions, smooth separated kernels, and complete finite-domain Möbius covariance remain the required joint target.

## 2. Verdict map

| Part | Verdict | Essential scope |
|---|---|---|
| RM1–RM8 | PASS | Finite positive Gaussian precision; covariance at the actual even-integer parameter; labeled copies include same-site covariance edges |
| RM9–RM12 | PASS | Common open right or left external-field half-plane; nonnegative source for the univariate zero claim; signed-source failure exact |
| RM13–RM20 | PASS | Finite positive zero factors and actual-variance normalization; Gaussian factor retained in variance and monomer responses |
| RM21–RM25 | PASS | Actual retained-diagonal nearest-neighbor \(Q_H\); uniform in finite containing set and nonzero nonnegative source |
| RM26–RM29 | PASS | Hard limit first at fixed \(H,N\), then original free volume limit at fixed \(N\), then real source scale; matching gap explicitly unproved |
| RM30–RM33 | PASS | Independent-coordinate triangular array, every integer sequence \(n_m\ge1\); does not claim an original-critical counterexample |
| Unnumbered finite-cumulant diagnostic | PASS | Exact one-site coefficient identity; no noninteger classification is adopted in this manuscript |

## 3. Exact Gaussian reference, normalization, and labeled Wick expansion

At \(t=2n\), both GC and PT add a nonnegative diagonal \(\tau(2n)\) to the original positive matrix \(Q\). Thus \(A_n>0\), and the ordinary Gaussian covariance is exactly \(C=A_n^{-1}\). Multiplying its density by \(\prod_x\phi_x^{2n}\) produces the pinned law, including the absence of absolute-value sign factors because every exponent is even. Neither \(Q^{-1}\) nor the covariance of the tilted law can be substituted for \(C\).

The entrywise positivity argument is correct. For \(c\ge\max_x(A_n)_{xx}\), \(B=cI-A_n\) is symmetric and entrywise nonnegative. Its Perron eigenvalue is \(c-\lambda_{\min}(A_n)<c\), and equals its spectral radius. The geometric inverse expansion converges. The diagonal of \(C\) is strictly positive, and a positive weighted path of \(J\) supplies a positive term in the expansion for every pair in the same component. No uniform lower bound is inferred.

Completing the Gaussian square gives the source prefactor \(e^{h^TCh/2}\) and the mean shift \(Ch\). There are \(2n\) labeled factors at each original site. In expanding their product, the selected monomers use their shifted means, and Wick's formula pairs all remaining labels. Every pairing appears once in the sum over labeled matchings. No additional factorial or replica normalization is missing.

Two different labels belonging to the same original site have weight \(C(x,x)\). They are ordinary edges in a loopless copy graph. Pairing all copies within each original site proves \(P_I(0)>0\), and also shows why deleting these edges would give the wrong denominator. At zero source the Gaussian polynomial moment is exactly that perfect-matching sum. Multiplying by the unnormalized Gaussian integral produces
\((2\pi)^{|V|/2}(\det C)^{1/2}P_I(0)\), as in RM8.

The source identity first follows for real fields; polynomial times Gaussian domination gives entire functions of all complex source coordinates. Successive one-variable identity theorems extend it to every complex field. Unequal even exponents merely change the number of labels at each site and do not alter this reasoning.

## 4. Primary half-plane source and the external-field transfer

The complete Section 10.1, printed pages 61–63, of Choe–Oxley–Sokal–Wagner, *Homogeneous Multivariate Polynomials with the Half-Plane Property*, arXiv:math/0202034v2, was freshly read at https://www.math.lsu.edu/~oxley/ycjoasdw.pdf . It includes definitions (10.1)–(10.2), recursions (10.3)–(10.6), Theorem 10.1 and its proof, and the half-plane/provenance remarks. The retrieved PDF identifies v2, 4 December 2002. Session references are turn219view0 and turn220view0–turn220view1. The historical Heilmann–Lieb original was not read by this reviewer; its attribution is inherited through this primary presentation.

The convention agrees exactly. Deleting one vertex in the complementary matching polynomial gives \(P_I=z_iP_{I-i}+\sum_jw_{ij}P_{I-i-j}\). Induction on induced subgraphs makes every denominator nonzero and every ratio \(P_{I-i}/P_{I-i-j}\) have positive real part. Reciprocals preserve that half-plane, and the strictly positive real part of \(z_i\) makes \(P_I/P_{I-i}\) strictly positive in real part. Empty and singleton graphs start the proof. Zero edge weights cause no problem. The source's remarks about unrelated rotated half-planes are not broadened in RM9–RM10.

For the actual external fields, \(\operatorname{Re}(Ch)_x>0\) follows from \(C\ge0\), \(C(x,x)>0\), and all \(\operatorname{Re}h_x>0\). Hence the artificial independent copy variables are not being mistaken for physical fields. Global field reversal gives the left-half-plane statement. This proves the claim for the **continuous pinned field**; it does not prove an annealed-sign Lee–Yang statement.

For a nonzero nonnegative source, every site in a component reached by that source has \((Cb)_x>0\). Components not reached have zero monomer variables and contribute the same positive perfect-matching factor to numerator and denominator, so they cancel. On the remaining graph the all-monomer term is positive, giving exact degree \(2n|S|\), and the constant term is positive. Parity is even because the copy count is even. The common half-planes then force every zero onto the imaginary axis, away from zero. These facts justify the precise positive finite product in RM13, including multiplicities.

## 5. Independent calculation of the signed-source failure

The stated matrix is positive: \(Q\) has eigenvalues \(2/3\) and \(6\). At GC parameter \(t=2\), its reference covariance is
\[
 C=\begin{pmatrix}1/4&1/8\\1/8&1/4\end{pmatrix},
 \qquad C(1,-1)^T=(1/8,-1/8)^T.
\]
For the two-copy-per-site polynomial, direct expansion gives
\[
 a_0=E\psi_1^2\psi_2^2
 =\frac1{16}+\frac2{64}=\frac3{32},
\]
while its quadratic coefficient is
\[
 2\cdot\frac1{64}\cdot\frac14
   +4\cdot\left(-\frac1{64}\right)\cdot\frac18=0.
\]
The quartic coefficient is \(1/4096\), so \(a_2/a_0=1/384\). Since \(b^TCb=1/4\), this independently recovers
\[
 e^{z^2/8}(1+z^4/384).
\]
The polynomial zeros solve \(z^4=-384\), so none lies on the imaginary axis. The fourth logarithmic coefficient is \(1/384\), giving \(\kappa_4=24/384=1/16\), and \(-\kappa_4/V^2=-1\). This checks every numerical constant and normalization in RM12 without running the checker. The example is at a positive integer parameter and uses a signed source. It does not contradict the common-half-plane theorem or the signed-source derivative at the different endpoint \(t=0\).

## 6. Zero products, moment bounds, and monomer response

Factoring the even real polynomial by its imaginary zero pairs gives \(p_b(z)/p_b(0)=\prod_j(1+\theta_jz^2)\), with \(\theta_j>0\). Its constant normalization removes any extra scalar. Differentiating the full logarithmic MGF gives
\[
 V_b=v_0+2\sum_j\theta_j,
 \qquad \gamma_b+2\sum_j\lambda_j=1.
\]
Here \(v_0>0\), \(V_b>0\), and at least one positive zero factor exists, so \(0<\gamma_b<1\). For \(k\ge2\), the logarithmic coefficient of \(u^{2k}\) is \((-1)^{k-1}\sum_j\lambda_j^k/k\). Multiplication by \((2k)!\) gives exactly RM15, and in particular \(D=12\sum_j\lambda_j^2\). The Gaussian exponential contributes to the second cumulant only; it cannot be silently absorbed into zero mass.

The complex bound follows from \(|e^{\gamma u^2/2}|\le e^{\gamma|u|^2/2}\) and \(|1+\lambda u^2|\le e^{\lambda|u|^2}\). For moments, the degree-\(2k\) coefficient of the finite product is at most \((\sum_j\lambda_j)^k/k!\). Convolution with the nonnegative Gaussian coefficients is bounded coefficientwise by \(e^{u^2/2}\). Odd moments vanish by global sign symmetry. Thus RM16 is normalized by the actual positive-source variance, with the claimed factorial constant at every order.

The monomer coefficient formula RM17 chooses precisely the \(2k\) unpaired labels and then a perfect matching on their complement. It counts neither ordered monomer lists nor ordered pairs, so no factorial is missing. The first two coefficients of the logarithm give
\[
 V_b=v_0+2a_1/a_0,
 \quad \kappa_4=24\left(a_2/a_0-a_1^2/(2a_0^2)\right),
\]
which reproduces RM18 and the strict inequality \(a_1^2>2a_0a_2\). The convention \(a_2=0\) when \(L=1\) is correct.

Under a real positive monomer field \(h\), \(h\partial_h\log p_b(h)=EU_h\), and \(\partial_hEU_h=\operatorname{Var}(U_h)/h\). Keeping the Gaussian logarithm gives both terms in RM19, including the subtraction \(-EU_h/h^2\) in the susceptibility. This matching law is explicitly different from physical nearest-neighbor FK.

Finally, Cauchy–Schwarz and positivity give
\(\sum\lambda_j^2\ge(\sum\lambda_j)^2/L\) and \(\sum\lambda_j^2\le(\sum\lambda_j)^2\). Bounding it below by \(\lambda_{\max}^2\) and above by \(\lambda_{\max}\sum\lambda_j\) checks both pairs in RM20. These bounds are intentionally insufficient to fix a macroscopic zero scale.

## 7. Complete check of the original-coupling Gaussian fraction

The matrix in RM21 is the principal lattice Laplacian multiplied by \(\beta_c\), with retained diagonal \(d=6\beta_c\). It is positive on every finite containing set. At pinned unit radii its diagonal contributes only a sign-independent constant, and its internal edges are precisely the original free Ising couplings. Replacing it by a graph-degree Gaussian Laplacian would create a different covariance or a zero mode; the manuscript does not do this.

The conditional-radius lower bound is valid with the stipulated conditioning order. Given every other **signed real coordinate**, the remaining scalar density is \(|u|^t e^{-q_xu^2/2+h_xu}\). Summing its two signs makes its radius density proportional to
\(r^t e^{-q_xr^2/2}\cosh(h_xr)\). For any real \(h_x\), the last factor is increasing on \(r>0\). The covariance of that factor with \(r^2\) under the un-tilted scalar law is nonnegative by the two-copy identity. Both functions are integrable under the Gaussian tail. Thus the tilt raises the second moment from \((t+1)/q_x\), which follows by the half-line integration-by-parts recurrence. Averaging over the other signed coordinates proves RM23.

Conditioning instead on a full sign pattern would produce an exponential with a potentially negative linear radial field and could lower that moment. The proof expressly avoids that invalid substitution.

Given all radii, the spin law is finite, zero-field, and ferromagnetic. Expanding each edge Boltzmann factor as \(\cosh K_e(1+\sigma_x\sigma_y\tanh K_e)\) shows the two-spin numerator has nonnegative surviving terms and the partition denominator is positive. Hence \(E\phi_x\phi_y\ge0\). For \(b\ge0\), dropping off-diagonal terms gives
\[
 V_b\ge\sum_xb_x^2E\phi_x^2
       \ge(t+1)q_{\max}^{-1}\|b\|_2^2.
\]
This is the exact role of source positivity in the lower variance estimate; no uniform off-diagonal lower bound is needed.

For GC, \(Q_H>0\) implies \((Q_H+tI)^{-1}\le t^{-1}I\), while \(q_{\max}=t+d\). Thus
\[
 \gamma_{\rm GC}\le\frac{t+d}{t(t+1)}.
\]
For PT, the Gaussian conditional variance at a site is \(d^{-1}\). The law of total variance therefore gives \(g_{H,x}\ge d^{-1}\), without any volume-dependent spectral estimate. Consequently
\[
 \tau_x(t)\ge t^2/(t+1),\qquad
 q_x\le(t^2+2dt+d)/(t+1).
\]
The first inequality gives \(C\le(t+1)t^{-2}I\). Dividing this upper variance by the preceding lower bound yields
\[
 \gamma_{\rm PT}\le\frac{t^2+2dt+d}{t^2(t+1)}.
\]
All constants and factors agree with RM22. The minimum with one uses the finite positive product at even integer parameters. The elementary conditional and operator inequalities themselves also hold at positive real parameters; the zero-factor interpretation and \(0<\gamma<1\) invoked here are used in their proved even-integer scope. No infinite-volume positive-time path or numerical value of \(\beta_c\) enters.

## 8. Hard endpoint, complex convergence, and the exact missing gap

The actual GC24 and PT9 finite-graph hard-endpoint proofs, including the PT bounded-negative-diagonal Laplace majorant in its independent review, were checked in the inherited dependency material. They give all polynomial moments at fixed \(H\). For fixed nonzero positive source, the limiting Ising variance is strictly positive, since the diagonal contribution is positive and every off-diagonal correlation is nonnegative. Thus division by the variance commutes with this fixed finite endpoint limit.

At every integer parameter, RM16 bounds each normalized even MGF coefficient by \(1/(2^kk!)\). On \(|u|\le R\), its entire-series tail is bounded uniformly by the tail of \(\sum_k R^{2k}/(2^kk!)\). Convergence of each moment and variance then proves locally uniform convergence on the whole complex plane. Hurwitz applies separately on each open half-plane; the positive limiting MGF on the positive real axis rules out an identically zero limit, and symmetry handles the other side. This is a valid recovery of a finite Ising Lee–Yang consequence, with no claim to a new classical theorem.

The effective count satisfies
\[
 \mathcal R=\frac{(\sum_j\lambda_j)^2}{\sum_j\lambda_j^2}
 =\frac{a_1^2}{a_1^2-2a_0a_2}\in[1,L],
\]
so \(D=3(1-\gamma)^2/\mathcal R\) exactly. The uniform estimate makes \(\gamma\to0\) for any positive source and any finite containing sets as \(n\to\infty\), but it does not bound \(\mathcal R\).

For RM29, first fix \(H,N\), then let \(n\to\infty\). The ratio in RM29 tends to \(D_H^{\mathrm I}(b_{H,N})/3\). At fixed real \(N\), the Gaussian spatial profile is in \(\ell^1(\mathbb Z^3)\). Truncate it to a fixed finite set; bounded spins control every fixed moment of the tail by the corresponding \(\ell^1\) norm. The finite-support free-state moments converge by the prescribed free-volume construction. This justifies the subsequent containing-volume moment limit, and the positive diagonal contribution prevents a zero variance denominator. Only after these two steps is the real source scale sent to infinity.

It follows that the positive liminf claimed in RM29 would indeed yield a positive original normalized fourth deficit, but the ratio is exactly one third of that deficit in this ordered limit. The manuscript correctly records the matching inequality as unproved. Dense covariance-weighted copy graphs are not replaced by nearest-neighbor or independent matching models. The uniform Gaussian fraction does not eliminate the endpoint cost for growing-source fourth moments.

## 9. Independent-coordinate triangular array and diagnostic cumulants

For one coordinate with \(Q=1\), \(t=2n\), the reference precision is \(2n+1\). The scalar Gamma-moment recurrence gives variance one and fourth moment \((2n+3)/(2n+1)\), hence
\[
 D_{\rm one}=4n/(2n+1),\qquad \gamma_{\rm one}=1/(2n+1).
\]
For a normalized sum of \(m\) independent copies, cumulants add and the fourth normalization contributes \(m^{-2}\), so the deficit is divided by \(m\), while the Gaussian fraction stays unchanged. Substitution into the exact effective-count identity gives \(3mn/(2n+1)\), including its value \(m\) when \(n=1\). This verifies RM30–RM32.

For the complex convergence, each one-site \(\lambda_j\le1/2\) and \(\sum_j\lambda_j\le1/2\). On \(|u|\le1\), every factor has \(|\lambda_ju^2|\le1/2\); its logarithm is analytic there and its remainder after the quadratic term is bounded by \(C\lambda_j^2|u|^4\). Summing gives an absolute uniform \(O(|u|^4)\) remainder. Setting \(u=z/\sqrt m\) and using independence yields RM33 uniformly on each fixed disk and for every choice \(n_m\ge1\). Characteristic convergence gives the law limit, while locally uniform entire convergence gives every moment by coefficient convergence. Letting \(n_m\to\infty\) also makes \(\gamma\to0\), proving the stated general failure without involving the original critical model.

The unnumbered one-site diagnostic was checked independently from
\[
 \begin{split}
 \kappa_4&=-2t(t+1)/q^2,\\
 \kappa_6&=8t(t+1)(2t+1)/q^3,\\
 \kappa_8&=-16t(t+1)(17t^2+17t+3)/q^4.
 \end{split}
\]
Thus
\[
 p_2=\frac{t(t+1)}{6q^2},\quad
 p_3=\frac{t(t+1)(2t+1)}{30q^3},\quad
 p_4=\frac{t(t+1)(17t^2+17t+3)}{630q^4}.
\]
Taking the determinant gives the manuscript's coefficient: after common denominator 18,900, the remaining polynomial is
\(5(17t^2+17t+3)-21(2t+1)^2=(t-2)(t+3)\). This validates the finite identity. Root's separate canonical-product argument and noninteger classification are not premises or additional conclusions of this RM review.

## 10. Static checker assessment

The two main checker calculations use distinct recursions. The copy-mask recurrence selects the least remaining labeled copy and either leaves it as a monomer or pairs it with each remaining copy. It counts each matching once and includes same-site pair weights. The Gaussian-moment recurrence removes one occurrence of a site and contracts it with every remaining occurrence, with the correct multiplicity. A separate multinomial expansion inserts the source moment before dividing by the tilted Gaussian normalizer. Their comparison therefore checks the important replica multiplicities and source Gaussian prefactor.

The exact matrix inversion and GC/PT coefficient construction are consistent with the manuscript. The finite nearest-neighbor test matrices keep diagonal \(6\beta\), with illustrative rational \(\beta=1/5\). The source list includes a single-site nonnegative source as well as fully positive unequal weights. The checker evaluates source degrees zero through eight, inclusive. The saved counts agree with the static loops:

- 32 positive-source cases and 288 direct/matching source-moment equalities;
- 128 actual-variance moment inequalities;
- 74 coordinate lower bounds and 32 original-shape Gaussian-fraction inequalities;
- 32 matching normalizers, 32 parity identities, and 32 fourth-coefficient/strict-deficit checks;
- 9 signed-source moment identities and the exact signed-source failure;
- 20 independent-site formula cases.

The saved run time is 2026-10-09T04:42:54.596484+00:00 and the reported Python version is 3.12.14. These are saved-run metadata, not a new reviewer execution. No finite test is counted as proof of multivariate stability or a thermodynamic statement. No numerical root finder, old-checker run, or new optional scan was needed.

## 11. Inherited dependencies and final disposition

The actual GC finite kernel GC1–GC2 and adjoining moment argument, and GC23–GC44 with their complete endpoint proofs and limits, were read. The entire 39,494-byte GC review was read in this batch. The complete 14,055-byte PT manuscript and 17,511-byte PT review were also read. Their checked identities are:

- GC proof SHA256 43dc04db079e75efec5b650263ba970f3f70178b025bfbf1ab06766f58e8e846.
- GC review SHA256 6548f0a203859ecee3f35663d2392923e6118c0f578dc1ca09cc8ad6b6290683.
- PT proof SHA256 dae4248120f2ef5bbc0553c2fb57427dcc4308c39c03e2d694222116e617ce0d.
- PT review SHA256 f185df11b33dd7b073313d6883d4d3bb49146f6f325da95b1b3a899581650354.

The adopted endpoint facts have the exact finite or fixed-cylinder scope stated there. The auxiliary fractional sign-field limit, IF half-space theorem, later radial-endpoint improvement, and other-unit results are not mathematical premises of RM1–RM33. The COSW reading and the author's failed historical-source attempts are accurately distinguished in the handoff; no unobserved historical proof reading is inferred.

The retained result is an exact even-integer matching representation and positive-source finite-product control for the continuous pinned field, together with a genuine original-coupling bound forcing the explicit Gaussian variance fraction to vanish uniformly in finite volume and source. The necessary new macroscopic input remains concentration of the zero-factor variance, expressed by RM28–RM29. The triangular array proves that total zero-carried variance alone cannot provide that input.

**Final PASS:** all claims reviewed above are valid at the frozen identities in Section 1. No correction, author-file mutation, or test rerun is requested. Original-Ising non-Gaussian amplitude, fixed normalization/exponent, full real-mesh field and mixed-moment convergence, OS/clustering, separated regularity, and full Möbius covariance remain unproved by this manuscript.
