# Independent review: fixed polynomial boundary observation tails

Date: 2026-10-07. Unit: Ising 3.3.3. Reviewer: the independent old-unit/proof-audit session. This file records a full independent check of PO1–PO15 in [polynomial-boundary-observation.md](polynomial-boundary-observation.md). The author manuscript was kept fixed during the review:

- SHA256: 78a3463f49e9e9fc6755404ec6ab10d721dac91b1d6bb4b67482fed24b98568e.
- Git blob: faa3f5f14465c05e5c1ebc72b6a4305efb233c95.
- Size: 11,876 bytes.

The finite observation identity and linear comparison are in the frozen [markov-gaussian-observation.md](markov-gaussian-observation.md), SHA256 81dc0bd2d0de9897042d439872321694ed51c01cd61bf9cac62fa47a8ea7c090, Git blob be79080b5aa80c42cdb35a0bc9a92ea74087428b. I independently reconstructed its GF1–GF15 observation and pin-comparison steps and its GF19–GF21 power counting as used here. This review does not newly certify unrelated later source-comparison arguments in that file.

**Verdict.** There is no blocking mathematical error in PO1–PO15. The arbitrary-observable covariance comparison retains the necessary factor \(v_z=1-m_z^2\); the polynomial oscillation estimate retains the growth of its derivative on the expanding spin-test cube; the resulting late-time error is uniform in the finite outer box. The statement is conditional on the explicitly assumed global actual two-point bound (P). It does not prove small response on the retained interval, approximation by macroscopic nonlinear plane observations, or the original non-Gaussian conformal-limit target.

## 1. Primary comparison and the pin-coupling argument

The primary result checked directly is [Ding–Song–Sun, Theorem 1.1, version 3](https://arxiv.org/html/2107.09243v3). On a finite ferromagnetic graph it permits an arbitrary signed background field, together with a nonnegative perturbation, and compares the difference of the two magnetizations with opposite perturbations to the corresponding zero-background difference. It permits infinite pinning perturbations provided the background at those sites is finite. These are exactly the conditions needed here: all actual background fields are finite, and the added perturbation is an infinite field at the single site z.

For \(i\ne z\), zero-field spin-flip symmetry gives
\[
E_0[\sigma_i\mid\sigma_z=1]=G_\Gamma^0(i,z),\qquad
E_0[\sigma_i\mid\sigma_z=-1]=-G_\Gamma^0(i,z).
\]
The primary comparison therefore proves the upper bound \(2G_\Gamma^0(i,z)\) in PO2. Ferromagnetic monotonicity proves the lower bound zero. For \(i=z\) the difference is exactly 2 and \(G_\Gamma^0(z,z)=1\). Arbitrarily signed finite fields in the planted posterior are consequently permitted. This use of Theorem 1.1 is stronger than dropping the single-site variance factor in a pointwise covariance bound; a signed matrix or Loewner comparison is neither used nor obtained.

For completeness, the ordered coupling in PO3 is valid in this finite setting. Fix the spin at z to its two opposite values. Update the same unpinned vertex in both systems with the same uniform random variable. Each heat-bath success probability is increasing in its neighboring spins because the couplings are nonnegative; the sign of its external field does not affect this monotonicity. Thus an initially ordered pair stays ordered. Cesàro averages of the joint finite-state chain have stationary subsequential limits. Each marginal has the unique pinned Gibbs law as its stationary distribution, since all remaining fields and couplings are finite and its heat-bath chain is irreducible. This supplies a coupling of the required two laws, with the order preserved almost surely.

For any ordered pair of configurations, change their disagreeing coordinates one at a time. R is a function on the entire finite spin cube, so every intermediate value is defined. The absolute telescoping bound is
\[
|R(\sigma^+)-R(\sigma^-)|
\le \sum_i\operatorname{osc}_i(R)
       \mathbf 1_{\{\sigma_i^+\ne\sigma_i^-\}}.
\tag{PR1}
\]
Because the pair is ordered,
\[
\mathbb P(\sigma_i^+\ne\sigma_i^-)
=\frac12\left(E_h[\sigma_i\mid\sigma_z=1]
              -E_h[\sigma_i\mid\sigma_z=-1]\right)
\le G_\Gamma^0(i,z).
\tag{PR2}
\]
The estimate holds for all real R, without monotonicity of R. It also includes the possible contribution at the pinned coordinate itself.

Writing \(\alpha=\mathbb P_h(\sigma_z=1)\), direct binary conditioning gives
\[
\operatorname{Cov}_h(R,\sigma_z)
=2\alpha(1-\alpha)\big(E_h[R\mid+]-E_h[R\mid-]\big)
=\frac{v_z}{2}\big(E_h[R\mid+]-E_h[R\mid-]\big).
\tag{PR3}
\]
Combining PR1–PR3 gives exactly PO4. In particular, a linear observable \(\sum_i a_i\sigma_i\) has \(\operatorname{osc}_i=2|a_i|\), and PO4 becomes \(v_z\sum_i|a_i|G_\Gamma^0(i,z)\). There is no lost factor of 2. The general nonlinear covariance on the left remains intact; the right is only a deterministic upper bound.

## 2. The arbitrary-observable observation identity

The finite identity in PO5 genuinely applies to nonlinear R. Under the planted experiment
\[
Y_z(s)=s\sigma_z+W_z(s),\qquad z\in B,
\]
the likelihood for a proposed spin configuration \(\tau\), relative to the zero-drift path law, is
\[
\exp\left(\sum_{z\in B}\tau_zY_z(s)
          -\frac{s}{2}\sum_{z\in B}\tau_z^2\right).
\]
The second term is constant over configurations. Thus the posterior is exactly the original finite Ising graph with the fields \(Y_z(s)\), including when they have mixed signs.

Let \(F_R(h)=E_hR\), \(m_z=E_h\sigma_z\), and \(r_z=\operatorname{Cov}_h(R,\sigma_z)\). Direct differentiation of the finite partition function gives
\[
\partial_zF_R=r_z,\qquad
\partial_z^2F_R=-2m_zr_z.
\tag{PR4}
\]
This second identity remains valid if R itself depends on \(\sigma_z\), since \(\sigma_z^2=1\). The innovations
\[
\overline W_z(s)=Y_z(s)-\int_0^sE[\sigma_z\mid Y(u):u\le v]\,dv
\]
are Brownian motions in the observation filtration: the conditional-drift calculation gives the martingale property, and their quadratic covariations are \(\delta_{zz'}s\). In Itô's formula for \(M_s=F_R(Y(s))\), the drift \(m_zr_z\) cancels \(\frac12\partial_z^2F_R\). Hence
\[
dM_s=\sum_{z\in B}r_z(Y(s))\,d\overline W_z(s).
\tag{PR5}
\]
R is bounded on the finite cube. Therefore \(M_s\) is a bounded martingale, its stochastic integral satisfies the \(L^2\) isometry, and it converges in \(L^2\).

Almost surely \(Y_z(s)/s\to\sigma_z\). The full observation history consequently reveals \(\sigma_B\); after this recovery it also reveals W. Conversely that history is generated by \((\sigma_B,W)\). Since W is independent of the complete spin configuration, the limiting conditional mean is \(E[R\mid\sigma_B]\). Integrating PR5 proves PO5 with the mean-square term \((ER)^2\). No infinite-volume posterior, infinite-plane filtering process, or interchange of a volume limit with stochastic integration is needed.

## 3. The late-time decay and its constants

Integrate out every spin other than \(\sigma_z\) while holding the other fields fixed. The effective field is \(h_z+b_z\). In the two partial partition sums, each fixed configuration of the remaining spins has a weight ratio between \(e^{-2J_*}\) and \(e^{2J_*}\). The same bounds hold for the ratio of the two sums, so \(|b_z|\le J_*\). The bound is pointwise in all the other fields.

For \(s\ge4J_*\), on the event \(|Y_z(s)|\ge s/2\),
\[
|Y_z(s)+b_z|\ge s/4,\qquad
v_z(Y(s))^2=\operatorname{sech}^4(Y_z(s)+b_z)\le16e^{-s}.
\]
Under either planted value of \(\sigma_z\), the complement of this event is contained in a Gaussian tail of size at most \(2e^{-s/8}\). Thus
\[
\mathbf E\,v_z(Y(s))^2\le18e^{-s/8}
\]
for these times. For \(s<4J_*\), the bound \(v_z^2\le1\) is covered by \(18e^{J_*/2}e^{-s/8}\). In particular the manuscript's uniform constant is valid. No independence of \(b_z\) from \(Y_z\), or from the planted spins, has been assumed.

The deterministic quantity \(A_z(R)\) in PO4 is formed from the zero-field graph. Squaring PO4, averaging, and integrating the exponential gives
\[
\int_T^\infty\mathbf E\sum_{z\in B}
          \operatorname{Cov}_{Y(s)}(R,\sigma_z)^2\,ds
\le 8C_{J_*}e^{-T/8}\sum_{z\in B}A_z(R)^2.
\tag{PR6}
\]
The factor 8 comes from the time integral. The early-time estimate uses only \(v_z\le1\) and is \(s_0\sum_zA_z^2\). For finite nearest-neighbor critical boxes, \(J_*\le6\beta_c\), uniformly in the outer box. These are estimates for the original planted experiment and full nonlinear response.

## 4. Independent polynomial power count

Now assume the actual infinite-volume bound \(G(x)\le C(1+|x|)^{-p}\), with \(p=2\Delta\in(1,2)\). The bulk test has a fixed positive physical gap from the plane, and every plane test is smooth and compactly supported. The test list, polynomial coefficients, and degree upper bound \(d\ge1\) are fixed before a or the outer volume changes.

There are \(O(a^{-2})\) sites in each plane test support. Hence the deterministic estimate is
\[
|T_a(h_j)|\le C_ja^{-\Delta}.
\]
For a degree-at-most-d polynomial, the derivative on the convex hull of the possible test vectors is bounded by \(C_Pa^{-(d-1)\Delta}\). Flipping a single plane spin changes each test by \(2ca^{2-\Delta}h_j(ay)\). The mean-value formula along the segment joining the two test vectors therefore proves
\[
\frac12\operatorname{osc}_{(0,y)}P(T_a)
\le C_Pa^{2-d\Delta}\sum_j|h_j(ay)|.
\tag{PR7}
\]
The growth \(a^{-(d-1)\Delta}\) is essential. A uniform derivative bound on an a-independent compact set would not be justified. The constants in PR7 are uniform when the polynomial coefficients range over a fixed bounded set with fixed degree and test list.

The bulk and plane supports are disjoint. The bulk coordinate oscillations are \(2ca^{3-\Delta}|f(ai)|\). GKS compares every finite free-box covariance with the actual infinite G. For a plane point z near the fixed physical supports, the bulk-plane gap makes each relevant correlation at most \(Ca^p\), and there are \(O(a^{-3})\) bulk sites. Far from the supports the additional factor is \((1+|az|)^{-p}\). Thus the bulk contribution to \(A_z\) is at most
\[
C_fa^\Delta(1+|az|)^{-p}.
\tag{PR8}
\]

For the plane contribution, near its fixed physical support the shell sum is
\[
\sum_{|y-z|\le C/a}(1+|y-z|)^{-p}\le Ca^{p-2}.
\]
This includes the coincident site; \(p<2\) ensures that the upper bound dominates that term. Multiplication by the coefficient bound in PR7 gives \(Ca^{(2-d)\Delta}\). Far from the support, its \(O(a^{-2})\) sites each contribute a correlation at most \(Ca^p(1+|az|)^{-p}\), giving the same power. For \(d\ge1\) and \(a\le1\), the bound in PR8 is no larger. Therefore PO10 follows.

Finally,
\[
\sum_{z\in\mathbb Z^2}(1+|az|)^{-2p}\le Ca^{-2}
\]
because \(p>1\). This proves, independently of the outer box,
\[
K_{\Lambda_N}^{\mathrm{osc}}(R_a)
\le Ca^{2(2-d)\Delta-2}
=Ca^{(2-d)p-2}.
\tag{PR9}
\]
Both endpoints of the range \(1<p<2\) have a specific role: the upper endpoint is used in the local plane convolution and the lower endpoint in the squared far-field sum.

The coefficient of the proposed time cutoff is positive: its minimum over \(d\ge1\) is \(2-p+\varepsilon>0\). Its multiplication with PR9 is exactly
\[
e^{-T_{a,d}/8}a^{(2-d)p-2}
=a^{\,2+(d-2)p+\varepsilon+(2-d)p-2}
=a^\varepsilon.
\tag{PR10}
\]
This verifies PO11–PO13, including the d=1 specialization. No estimate uniform in a growing degree is asserted.

## 5. The mean term and all limit orders

In a finite symmetric free box, nearest-neighbor separation across the complete plane makes the two sides conditionally independent given the plane spins. Reflection identifies their two conditional means. Writing \(m=E[X_a\mid\sigma_{B_N}]\), one obtains \(E[m^2]=E[X_aX_a^-]\). Since \(P_a\) is plane measurable, \(E[mP_a]=E[X_aP_a]\). These facts prove PO14.

For each fixed a and fixed polynomial, all observables on the right of PO14 have finite supports independent of N. The free-volume limit of those local moments, and of \(E_NR_a\), exists. Thus \(D_{a,P,N}\to D_{a,P}^\infty\) and \(b_{a,N}\to b_a^\infty\) without requiring conditional expectations on different boxes to converge.

At each finite box, PO5 and PO13 give
\[
D_{a,P,N}-b_{a,N}^2
=I_{a,P,N}(T_{a,d})+E_{a,P,N},
\qquad 0\le E_{a,P,N}\le Ca^\varepsilon .
\tag{PR11}
\]
Consequently
\[
\limsup_N I_{a,P,N}(T_{a,d})
\le D_{a,P}^\infty-(b_a^\infty)^2
\le \liminf_N I_{a,P,N}(T_{a,d})+Ca^\varepsilon.
\tag{PR12}
\]
The limsup and liminf are in the correct order. This does not claim that the finite-time integrals have a volume limit. Their possible oscillation is bounded by the common tail error.

For an arbitrary nonodd polynomial the mean-square term in PR12 must be retained. For an odd polynomial it vanishes exactly by spin-flip symmetry. Since \(m\) is odd, decomposing \(P=P_{\mathrm{odd}}+P_{\mathrm{even}}\) gives
\[
\|m-P\|_2^2
=\|m-P_{\mathrm{odd}}\|_2^2+\|P_{\mathrm{even}}\|_2^2.
\tag{PR13}
\]
Thus restriction to odd predictors loses no approximation power in a polynomial class stable under spin flip. The author's subsequent phrase “such fixed polynomials \(P_M\)” is correctly read in this immediately preceding odd-predictor setting. For a general nonodd sequence its retained-integral formulation would need to keep the means from PR12.

For each fixed complexity M, its degree, test list and coefficients are fixed while first \(N\to\infty\) and then a tends to zero along the prescribed sequence. Its constant \(C_M\) is allowed to grow with M because \(C_Ma^\varepsilon\to0\) for every fixed M. Taking M last then preserves the equality of the ordered limiting defects and retained integrals, with limsup or liminf in M if the outer limit does not exist. This argument does not justify a diagonal choice \(M=M(a)\), a polynomial with uncontrolled a-dependent coefficients, or convergence of a minimizing coefficient vector.

## 6. What is, and is not, established

The new finite inequality applies to arbitrary real observables; its late-time consequence applies uniformly in finite outer boxes to each fixed smooth trace polynomial under (P). This is a useful extension beyond a linear predictor, since the signed covariance of the complete nonlinear residual remains inside the exact observation identity.

The absolute oscillation envelope is used only to bound the late tail and the elementary early-time budget. It supplies no smallness on the interval left between them. In particular, it supplies no estimate for the cancellations needed to approximate the microscopic conditional mean by macroscopic nonlinear observations. The existing Riesz defect for linear prediction cannot be transferred to a nonlinear polynomial through this bound: nonlinear responses involve higher correlations, while the oscillation estimate is merely a one-sided envelope.

The original strong gluing problem therefore remains open after this extension. No fixed-power existence, Gaussianity exclusion, conformal covariance, or arbitrary mesh-dependent optimal-predictor conclusion follows from PO1–PO15. Within these stated boundaries the manuscript's conclusions and its order of limits are supported by the full proof above.
