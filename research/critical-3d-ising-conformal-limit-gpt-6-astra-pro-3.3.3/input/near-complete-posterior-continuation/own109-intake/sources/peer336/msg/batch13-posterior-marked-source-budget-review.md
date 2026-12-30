# B13 full nonparticipant review: the marked complete-posterior budget

Unit: Ising 3.3.6. Reviewer: root / Lacia. Date: 2026-10-09 UTC.

**Verdict: PASS.** This review covers all six sections, PS1–PS24, both stated observation channels, every unnumbered limiting and scope statement, and the complete provenance paragraph in [the current PS manuscript](../work/batch13-posterior-marked-source-budget.md). The reviewed current file has **22,288 bytes**, SHA256 **d2cfd00d715da054ee27cd81f1b1266719998d9f2ebaefac08862844fc450f6e**. Its complete all-degree source calculation and actual posterior denominator are valid. Its extra spin-covariance cost is essential to the proved estimate; no overlap-only, uniform critical, or Hessian-square estimate follows here.

The original freeze has SHA256 bbd8a9cc239a4283f2ac03c1dce71a3efb5e5421b42d621d34edd68216e387b8 and 22,285 bytes. Its exact full bytes are preserved in [the v1 record](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/batch13-posterior-marked-source-budget-v1.md). The only change adds the missing backslash to three spacing commands; the complete single diff and byte identity are in [the formatting amendment](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/batch13-posterior-formatting-amendment.md). The coordinator initially counted four such commands, but the frozen bytes contained three. The corrected count, exact diff and both hashes are retained. This change contains no mathematical step, constant, hypothesis, numbering or source alteration.

## 1. Independence, reading and prior inputs

The posterior contributor developed the marked-source argument and sent its formula announcement after deriving it. Root subsequently received the complete freeze and did not supply any new step in that proof before the freeze. The post-freeze request concerned the three spacing bytes only. Root independently reconstructed the new coefficient combinatorics, Gaussian determinant, analytic bridge, constants and limiting arguments. The distinct CB note was developed later by root as a consequence and boundary check, and is being reviewed by a different nonparticipant; it is not a mathematical revision of PS.

Root previously developed DL and GA and the WS source bounds. Those ancestral contributions are disclosed and are not counted as fresh independent review votes for those older objects. The present review is the full nonparticipant review of the new PS argument. AP was read with its complete existing review for the separate two-terminal research; it supplies no PS theorem premise.

Actual new source reading for this review:

| Object | Complete or limited reading, exact use |
| --- | --- |
| PS first freeze and the complete subsequent diff | Full PS1–24 and all six sections; no mathematical omission in the current binding |
| Peer QNB main and full review | Both complete, from the fixed archive; reconstruct the curvature/entropy, moving-reference norm flow, negative exponent, signed target and full density limit |
| Peer QAB main and full review | Both complete, from the fixed archive; verify the exact subset coefficients and identify precisely the source factor discarded in its older bound |
| [DL](../work/allocation-directional-laplace.md) | The complete source definitions and first-root proofs in Sections 1–2, including DL7–10, were reread; the remainder was not all newly reread in this review |
| DL complete preserved review | Full review newly read; confirms the already adopted all-formal-list source interface, including repetitions |
| [GA](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/gaussian-allocation-observation.md) | Complete manuscript newly read; its actual allocation posterior, FKG monotonicity and odd linear projection are retained prior inputs, not new PS claims |
| Other peer raw posterior, GP, NCS and QNC work | Their PS author's full reading and attribution are recorded separately; root does not claim a new full reading or independent ancestor review of these comparison-only objects |

The complete QNB/QAB source and review bytes are in [the fixed peer intake](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/input/batch13-posterior-peer-intake.json) at commit ed22ecdeca7b5bc0ad36ad5cde4c2b12efe612e0. Their SHA256 identifiers are:

* QNB main: a84ee5a73313906beb3112336a0f0e4ad860e4ffecb48601b90ccab85a4a6a0b; full review: 966fa22d8b82c4e1573b438e926b4c607943105b391d4a9021b8607375d2a9b4.
* QAB main: be121b8f3d236d87696347db3012cd559cdf62660597a24eb49bc0f45342b65c; full review: ef4a7bfb597fb885680c63bb617119eac526d032fbfffe49b70b5b195af03dd6.

The archived content, UTF-8 length and Git blob checks are source identity checks, not mathematical tests. Some larger retrieval displays were truncated; omitted QNB/QAB ranges and the DL review were then read in bounded ranges. No proof acceptance uses a truncated report in place of the missing text.

## 2. PS1–PS6: original model, channels and normalizers

The original spin law is a finite free zero-field pair ferromagnet with finite nonnegative couplings and a nonnegative source. Thus every finite spin configuration has positive probability, C is strictly positive for a nonzero source, and X and all source observables are bounded. Two independent original replicas define q, m and d before any observation. Every appearance of C in PS is this original variance.

For direct Gaussian allocation, the ratio between the conditional density at q_i and the balanced mixture is

\[
\frac{e^{\sqrt{r_i}q_i y_i}}{\cosh(\sqrt{r_i}y_i)}
=1+q_i\tanh(\sqrt{r_i}y_i).
\]

For the physical quotient, summing the two raw Gaussian densities over their simultaneous-sign orbit leaves the ratio \(1+q_i T_i\), with T_i the product of the two scalar hyperbolic tangents. The independent simultaneous-sign orientations can be summed at each observation copy because that quotient kernel depends on the original spin pair only through q_i. Even when two copies share a physical site, their noises remain independent conditional on that q, and each local factor remains correct. This is not an independence assertion about the unquotiented two-spin record or about the original q coordinates.

Multiplying these conditional kernels and averaging against the actual q prior gives exactly D. Inserting the centered h gives N. Bayes' rule then gives the full actual second moment as \(\int N^2/D\,d\mu\), since the actual output density is D times the reference. The reference product measure never replaces that actual output law in the posterior claim.

The copied spin matrix G is positive semidefinite, with all entries in [0,1]. Diagonal congruence proves the same two properties for K. A strict operator bound on K is the stated Gaussian integrability condition. J is allowed to exceed one, and it is explicitly paid through the determinant; no small-J assumption is silently introduced. All parameters use observation strength, not a restriction on the physical spin coupling.

## 3. PS7–PS11: reconstructing the changing-reference norm bridge

Both the true output measure and the balanced-mixture reference are mixtures of unit-variance Gaussians. Applying a common Ornstein–Uhlenbeck transition multiplies their means by e to the power minus v and keeps unit variance. Thus their precisions become \(r_i(v)=e^{-2v}r_i^+\). In the quotient case the same transition on both raw coordinates commutes with simultaneous reversal, so it descends to the stated quotient. The signed target measure follows that same forward equation. This verifies the direct-channel extension of the credited QNB mechanism instead of identifying two distinct posterior laws.

For the product reference, the one-coordinate potential is \(y^2/2-\log\cosh(\sqrt r\,y)\). Its second derivative is at least \(1-r\ge c=1-r_0>0\); the number of coordinates does not appear. At any fixed flow time the curvature proof of logarithmic Sobolev gives \(\operatorname{Ent}(g^2)\le(2/c)E|\nabla g|^2\). The actual analytic proof was checked in QNB8 and its full review: the diffusion with this frozen reference has gradient contraction \(e^{-cs}\); integrate its entropy dissipation, use \(|\nabla P_s a|^2/(P_s a)\le e^{-2cs}P_s(|\nabla a|^2/a)\), then put a equal to g squared. Gaussian confinement and truncation justify the entropy limit. This is a theorem for the balanced Gaussian reference, not an Ising or allocation covariance domination statement.

There is a separate time dependence of the reference in the norm calculation. If both a and mu solve the common Fokker–Planck equation, differentiating f equal to a divided by mu and integrating by parts yields

\[
\frac d{dv}E_{\mu_v}f^p
=-p(p-1)E_{\mu_v}f^{p-2}|\nabla f|^2.
\]

The derivative of the logarithmic p norm therefore contains precisely the entropy term in PS9. Substituting the above log-Sobolev inequality and \(p'=2c(p-1)\) makes it nonpositive for p greater than one. For p less than one, p prime is negative, so multiplying the entropy inequality reverses its direction; the logarithmic norm derivative is then nonnegative. This sign reversal is the necessary reverse-norm step.

At the stated time \(v_*=(\log6)/(2c)\), the exponent starting at one half becomes minus two, while the exponent starting at two becomes seven. For every finite experiment,

\[
0<D\le2^{|I|},\qquad
D\ge\prod_i(1-|T_i|)\ge
\exp\!\left(-2\sum_i\sqrt{r_i^+}|y_i|\right),
\]

with one selected raw coordinate per quotient copy. All required positive and negative moments and logarithmic moments are finite under the Gaussian-mixture tails. Thus the reverse curve crosses zero via the continuous geometric norm, rather than evaluating the PS9 formula at p equal to zero. Integration by parts can first be done with smooth truncations and then completed by those same tails.

For a signed N, the propagated positive majorant starting from \(\sqrt{N^2+\varepsilon^2}\) dominates the propagated absolute N by conditional Jensen. Forward norm monotonicity, the seven-to-four norm inclusion under a probability measure, and epsilon tending to zero give \(\|N_-\|_4\le\|N_+\|_2\). If \(\mathcal B=ED_+^2\), interpolation at mean one gives

\[
1=ED_+\le(E\sqrt{D_+})^{2/3}\mathcal B^{1/3},
\qquad (E\sqrt{D_+})^2\ge\mathcal B^{-1}.
\]

The reverse norm inequality implies \(ED_-^{-2}\le\mathcal B^2\). Hölder on the actual integral then gives

\[
\int N_-^2/D_-\,d\mu_-
\le(EN_-^4)^{1/2}(ED_-^{-2})^{1/2}
\le\mathcal S\mathcal B.
\]

Additional coordinatewise OU degradation is legitimate for each original kernel; Jensen contracts inverse density moments under the reference and posterior energy under the actual output law. Zero precisions are included by the same degradation. These checks establish all of PS10 with its actual denominator. Finally the scalar innovation formula \(dz_t=(1-z_t^2)dW_t\) gives \((Ez_t^2)'=E(1-z_t^2)^2\le1\); together with boundedness this proves PS11. The reference expectation b is not promoted to a pointwise conditional bound.

## 4. PS12–PS17: every coefficient and the marked combinatorial factor

Products of the independent symmetric reference reliabilities form an orthogonal family indexed by subsets of observation copies. Replica independence gives the density coefficient \(Eq_S=G_S^2\), and the centered source coefficient

\[
E[(m-1)q_S]=G_S\operatorname{Cov}(X^2,\sigma_S)/C.
\]

Squaring and summing yields exactly PS12. Formal copies are distinct in this orthogonality computation; repeated physical labels are reduced only inside the spin moments. The empty centered coefficient is zero and odd formal degree has G_S equal to zero.

The retained DL first-root recursion bounds G_S by its Wick sum. Its centered two-source insertion bounds the covariance divided by C by twice the sum over marked pairs of \(\sqrt{s_a s_b}G_{S\setminus\{a,b\}}\). These are valid for repeated formal lists and use the original source. The proof and the complete existing review of this precise interface were checked; no new higher-Ursell sign is imported.

For a formal list of even length n and \(L=\binom n2\), Cauchy–Schwarz over exactly the L possible marked pairs gives the factor 4L in PS14. Since spin correlations lie in [0,1], replacing \(G_S^2G_{S\setminus\{a,b\}}^2\) by \(G_SG_{S\setminus\{a,b\}}\) is in the upper-bound direction. There are now exactly two unsquared Wick sums, one with all n vertices and one with the n minus two unmarked vertices. The source weights at the two marks are s_a and s_b. No third or fourth Wick sum is introduced.

For each fixed pair of marked positions, summing over all ordered labels gives \(E[L_s^2Z^{n-2}]\), with the Gaussian variables and e weights exactly as in PS15. In particular the two marked factors contribute \(e_i s_i\) and \(e_j s_j\), and only the first Gaussian has those two additional slots. Distinct ordered labels divided by n factorial equal the original subset sum. Dropping distinctness is an upper bound because every Wick summand and every source weight is nonnegative. Counting the L choices of marked positions leaves

\[
\frac{4L^2}{n!}=\frac{n(n-1)}{(n-2)!}.
\]

Writing m equal to n minus two, the differential operator \(\mathcal D''+4\mathcal D'+2\mathcal D\) contributes \(m(m-1)+4m+2=(m+1)(m+2)\), exactly the same coefficient. Odd m vanish. This proves PS16 with no missing factorial, including the n equal to two term. Likewise \(G_S^4\le G_S^2\le\operatorname{Wick}(S)^2\) gives PS17 by the same ordered-label extension. The unrestricted Gaussian variables are a positive comparison device for coefficient sums; they are not an asserted physical Gaussian law for X.

## 5. PS18–PS20: determinant, source norm and derivatives

Set \(U=D_{\sqrt e}\phi\), \(V=D_{\sqrt e}\psi\) and \(a_i=\sqrt{e_i}s_i\). Then U and V are independent with covariance K, Z equals their inner product, \(L_s=a^TU\), and \(\|a\|^2=A_e\). Conditional Gaussian integration over V and then U gives

\[
\mathcal Z(z)=\det(I-z^2K^2)^{-1/2},\qquad
\mathcal D(z)=\mathcal Z(z)a^TK(I-z^2K^2)^{-1}a.
\]

This computation is valid on the covariance support if K is singular, so repeated physical observations do not invalidate it. If \(|z|\kappa<1\), the corresponding precision is positive. Exponential integrability follows also from \(|Z|\le(\|U\|^2+\|V\|^2)/2\). A neighborhood of z equal to one is within that domain, which justifies all polynomial insertions, derivatives, and nonnegative series sums in the preceding section.

The resolvent derivatives in PS19 follow directly by spectral calculus. Independently expanding them gives

\[
P'=2z\,a^TK^3(I-z^2K^2)^{-2}a,
\quad
P''=2a^TK^3(I-z^2K^2)^{-2}a
+8z^2a^TK^5(I-z^2K^2)^{-3}a.
\]

For ell equal to log Z, \(\ell'=z\operatorname{Tr}[K^2(I-z^2K^2)^{-1}]\); differentiating gives the two claimed ell-double-prime terms. The determinant bound is \(-\log(1-\lambda^2)\le\lambda^2/(1-\kappa^2)\), summed over eigenvalues. Thus the scalar upper bounds hold with exactly \(h_0=1-\kappa^2\), \(J=\operatorname{Tr}K^2\), and source norm A_e.

The product derivative is

\[
\mathcal D''+4\mathcal D'+2\mathcal D
=\mathcal Z\{P''+(2\ell'+4)P'
+[\ell''+(\ell')^2+4\ell'+2]P\}.
\]

Factoring the bound \(A_e\kappa/h_0\) leaves precisely

\[
2+\frac{10\kappa^2+5J}{h_0}
+\frac{8\kappa^4+6\kappa^2J+J^2}{h_0^2}.
\]

For example the first-order numerator 10 kappa squared comes from two plus eight; the mixed coefficient 6 comes from four in the P-prime contribution and two in ell-double-prime. Multiplying by the second determinant factor from \(\mathcal B\le\mathcal Z\) yields the exponential in PS6. No division by a vanishing A_e or kappa is needed; the un-factored inequalities have zero right side in the zero-information case. This verifies the complete theorem including its constants.

## 6. PS21–PS24: actual Gaussian allocation and the finite deficit consequence

For the direct channel with \(r_i^-=tu_i^2\) and \(r_i^+=36tu_i^2\), choosing \(r_0=1/2\) makes PS3 exactly the factor one over 36. The per-coordinate strong-dose hypothesis is therefore the stated one. Since \(e_i\le36tu_i^2\), the matrix K is a diagonal contraction of \(36tK_0\), with \(K_0=D_uGD_u\). This proves its operator bound without a false Loewner comparison between K and K_0. Its squared Hilbert–Schmidt norm is bounded by nonnegative entrywise summation. These steps prove every part of PS22.

All terms in the displayed scalar budget increase with the indicated nonnegative costs, so the substitutions \(x=(36t\rho)^2\), \(y=(36t)^2\Xi\) give PS23 with prefactor 1296. It is a bound on the full V_m(t), on every stated positive time interval. It neither differentiates an upper bound to control a Hessian nor transfers single-copy DSS to allocation.

The claimed independent-edge example is an exact block computation: each K_0 block is \(N^{-1/2}\begin{pmatrix}1&g\\g&1\end{pmatrix}\). Its largest eigenvalue is \((1+g)/\sqrt N\), the total squared trace is \(2(1+g^2)\), and the sum of squared amplitudes is \(2\sqrt N\). This separates the cost assumptions and can contain a nonconstant even source. It makes no critical-lattice claim.

For PS24, \(\Xi>0\) gives \(\max u_i^2\le\rho\le\sqrt\Xi=L\). The entrywise inequality \(G^2\le G\), applied to the absolute values of arbitrary vectors, gives \(\|M\|\le\rho\). Thus t equal to one over 20000L pays the individual dose bound, x and y are below one thousandth, and \(t\|M\|\le1/20000\). The claimed coefficient below 3000 can be checked without a numerical program: with x and y at most one thousandth, the braces are below 2.017, the reciprocal denominator is below 1.002, and the exponential is below 1.003 by \(e^z\le(1-z)^{-1}\). Multiplying by 1296 is below 3000. Hence

\[
V_m(t)\le3000t^2A\rho\le(3/20)tA.
\]

The old exact GA linear-projection formula is \(Ed_t^2\ge t(us)^T(I+tM)^{-1}(us)\ge tA/(1+t\|M\|)\); the norm-one version in GA19 was only its convenient specialization. Actual posterior FKG and the retained increasing/decreasing source pair give \(\delta\ge\delta_t=Ed_t^2-V_m(t)\). The preceding slack is more than sufficient for \(\delta_t\ge tA/2\). This proves PS24 under its general finite hypotheses, without adding \(\|M\|\le1\). At Xi equal to zero all observation amplitudes vanish, and no ratio is asserted.

## 7. Fixed source, critical completion and countably many copies

At fixed finite source and observation window the coefficient identities involve only finite original spin moments, hence pass through the prescribed free-box limit. The output kernel is a finite Gaussian mixture with the uniform finite-source exponential denominator lower bound from Section 3. Source moments and finite mixture integrals pass by Gaussian-tail domination. Restoring a fixed summable source makes X and X squared converge uniformly, with eventual original variance bounded away from zero. These steps keep the actual source and its denominator; no quenched infinite allocation posterior is inferred merely from local convergence.

The already completed infinite allocation interface also permits the finite-window argument directly in the actual critical state. The GA deficit comparison is valid there because its retained source versions and allocation FKG are already available; PS does not claim to derive them from the determinant calculation.

For countably many independent observation copies, the finite reference densities D form a positive mean-one martingale. PS17 bounds their L2 norms uniformly under the stated strict operator and finite J bounds. The signed N martingale is likewise L2 bounded by PS20 and the bound on A_e. Consequently their limits preserve the full actual density and the signed cylinder law in L1. Weak-reference D is also L2 bounded by the reference Markov Jensen inequality. Fatou and the uniform inverse-square estimate make its limit strictly positive almost everywhere; no mass is lost in a singular remainder. Actual conditional expectations of the bounded fixed-source target then converge in L2 by martingale projection, which passes PS6 with the barred costs.

For a direct profile with finite Xi and A, PS22 supplies those uniform finite-restriction hypotheses at every permitted t. This justifies PS23–24 for that countable profile. The argument uses finite-dimensional noises and consistent cylinder laws, not an infinite white Gaussian vector in an ordinary Hilbert space. It does not make a uniform assertion in R without uniform control of the displayed costs.

## 8. Consequence boundaries, attribution and verdict

The moving-reference curvature and forward/reverse norm mechanism belong to QNB, including the signed target and negative exponent. PS checks their application to the direct allocation channel in full. The all-subset factorial organization is informed by QAB. The new calculation here is the retained marked-source Gaussian product and derivative budget with source norm exactly A_e; it changes the paid matrix to one built from G. Comparisons with GP, NCS and QNC preserve their existing source-factor and determinant attribution and are not needed as unverified premises of the proof.

Three quantities must remain distinct: the original observation operator \(D_uG^{\circ2}D_u\), the spin operator \(D_uGD_u\), and their different Hilbert–Schmidt costs containing respectively \(G^4\) and \(G^2\). PS does not infer control of the last two from the first. The independent CB consistency check concerns the explicit cost and the particular PS24 certificate; it is not included here as an assumed PS premise or as a negation of the fuller PS23 time bound.

Every finite and countable theorem retains the original source, original C and actual posterior denominator. The theorem controls V_m, not its pointwise second derivative. A bounded-cost family yields a finite uniform positive-time bound; constructing an appropriate family at critical spatial scales is a separate question. No scale-uniform positive critical deficit, anomalous dimension, unique full real-mesh law, OS completion or Möbius covariance has been proved.

**PASS for the complete bound stated in PS1–24 and all its declared completions.** Apart from the preserved three-byte spacing amendment, no correction is required. No mathematical program, symbolic checker, graph scan, numerical quadrature or old test replay was run in this review. The arithmetic and determinant checks above are direct analytic reconstruction; byte/hash checks are administrative only.
