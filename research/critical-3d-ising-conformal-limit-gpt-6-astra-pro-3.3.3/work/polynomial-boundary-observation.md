# Fixed polynomial boundary predictors: the observation-time tail

Date: 2026-10-07. Unit: Ising 3.3.3. Author: the main research session, Lacia. The native-reflection reviewer proposed extending the pin comparison by coordinate oscillations; the author reconstructed the finite monotone coupling and all normalization powers below. This note extends only the late-time estimate of [markov-gaussian-observation.md](markov-gaussian-observation.md), whose frozen SHA256 is 81dc0bd2d0de9897042d439872321694ed51c01cd61bf9cac62fa47a8ea7c090 and Git blob is be79080b5aa80c42cdb35a0bc9a92ea74087428b. It does not change that manuscript.

**Conclusion.** Under the additional actual two-point bound (P) below, every fixed polynomial in finitely many smooth plane tests has a uniformly negligible response tail after a time proportional to its degree times \(\log(1/a)\). This keeps the nonlinear predictor in the exact signed gluing identity. The response on the retained interval is still uncontrolled. No non-Gaussianity, strong Markov approximation, fixed-power limit or conformal covariance is proved.

## 1. Oscillations and the finite pin comparison

On a finite ferromagnetic Ising graph \(\Gamma=(V,E)\), define, for an arbitrary real function R on its spin cube,
\[
\operatorname{osc}_i(R)
=\max_{\sigma_{V\setminus\{i\}}}
|R(\sigma_i=1,\sigma_{V\setminus\{i\}})
-R(\sigma_i=-1,\sigma_{V\setminus\{i\}})|.
\tag{PO1}
\]
The graph's zero-field two-point function is \(G_\Gamma^0\). All finite external fields h below can have either sign. For a fixed vertex z, let \(m_z=E_h\sigma_z\) and \(v_z=1-m_z^2\).

The single-pin consequence of [Ding–Song–Sun, Theorem 1.1](https://arxiv.org/html/2107.09243v3), with its arbitrary-background-field hypotheses, is
\[
0\le E_h[\sigma_i\mid\sigma_z=1]
-E_h[\sigma_i\mid\sigma_z=-1]\le2G_\Gamma^0(i,z).
\tag{PO2}
\]
For \(i=z\) it is the equality \(2=2G_\Gamma^0(z,z)\). The same primary statement was read for GF10 and the independent observation review; no signed Loewner comparison is imported here.

There is an ordered coupling \((\sigma^+,\sigma^-)\) of the two pinned measures, including their fixed z spins. To see this in the present finite setting, update the unpinned sites by common-uniform heat-bath updates. Ferromagnetic couplings make each update probability nondecreasing in the neighboring spins, even when h is signed. Start from an ordered pair of configurations. The joint chain preserves the order; a stationary subsequential average gives a coupling, and each marginal's unique finite heat-bath stationary measure is its pinned Gibbs law.

For ordered configurations, flip the coordinates where they disagree one at a time. The telescoping bound gives
\[
|R(\sigma^+)-R(\sigma^-)|
\le\sum_i\operatorname{osc}_i(R)
\mathbf1_{\{\sigma_i^+\ne\sigma_i^-\}}.
\]
In this coupling, the disagreement probability at i is half the corresponding pinned-mean difference, hence at most \(G_\Gamma^0(i,z)\). It follows that
\[
|E_h[R\mid\sigma_z=1]-E_h[R\mid\sigma_z=-1]|
\le\sum_i\operatorname{osc}_i(R)G_\Gamma^0(i,z).
\tag{PO3}
\]
Binary conditioning gives the exact identity
\(\operatorname{Cov}_h(R,\sigma_z)=\frac12v_z(E_h[R\mid+]-E_h[R\mid-])\). Thus
\[
\boxed{
|\operatorname{Cov}_h(R,\sigma_z)|
\le v_z(h)A_z(R),\qquad
A_z(R)=\frac12\sum_i\operatorname{osc}_i(R)G_\Gamma^0(i,z).
}
\tag{PO4}
\]
The factor \(1/2\) is essential. For a linear R with coefficients \(a_i\), \(\operatorname{osc}_i(R)=2|a_i|\), so PO4 reduces exactly to GF11. For a general R, PO4 is an inequality for its full nonlinear covariance, not a representation by two-point functions.

## 2. The same planted observation and its late-time bound

Observe a finite set B using the original experiment
\[
\sigma\sim\mu_\Gamma^0,\qquad Y_z(s)=s\sigma_z+W_z(s),\quad z\in B,
\]
with independent Brownian motions also independent of the complete spin configuration. The posterior remains the original graph with fields \(Y(s)\). The fully proved GF5 identity is
\[
\|E_\Gamma[R\mid\sigma_B]\|_2^2
=(E_\Gamma R)^2+
\int_0^\infty\mathbf E_\Gamma\sum_{z\in B}
\operatorname{Cov}_{Y(s)}(R,\sigma_z)^2\,ds.
\tag{PO5}
\]
This identity already permits arbitrary finite R; only its time-tail estimate is being extended.

Let \(J_*=\max_{z\in B}\sum_{i:iz\in E}K_{iz}\). The integrated single-spin field is \(Y_z+b_z\), with \(|b_z|\le J_*\). For \(s\ge4J_*\), the event \(|Y_z|\ge s/2\) gives \(v_z^2\le16e^{-s}\), while its complement has probability at most \(2e^{-s/8}\) under either planted value of \(\sigma_z\). Thus, also for the remaining small times,
\[
\mathbf E_\Gamma v_z(Y(s))^2\le C_{J_*}e^{-s/8},
\qquad C_{J_*}=18e^{J_*/2}.
\]
There is no independence assumption about \(b_z\) and \(Y_z\).

Using PO4 yields for every finite R
\[
\boxed{
\int_T^\infty\mathbf E_\Gamma\sum_{z\in B}
\operatorname{Cov}_{Y(s)}(R,\sigma_z)^2\,ds
\le8C_{J_*}e^{-T/8}K_\Gamma^{\rm osc}(R),
\quad
K_\Gamma^{\rm osc}(R)=\sum_{z\in B}A_z(R)^2.
}
\tag{PO6}
\]
The early interval is bounded by \(s_0K_\Gamma^{\rm osc}(R)\), since \(v_z\le1\). Both statements concern exactly the same planted experiment. For the original nearest-neighbor boxes, \(J_*\le6\beta_c\), independently of volume.

## 3. Fixed smooth trace polynomials and all powers of a

Now use the actual prescribed critical free Ising state and its finite symmetric free boxes \(\Lambda_N\), with separating plane \(B_N=\{x_1=0\}\cap\Lambda_N\). Adopt explicitly
\[
\text{(P)}\qquad G(x)\le C(1+|x|)^{-p},\qquad
p=2\Delta\in(1,2).
\tag{PO7}
\]
This power bound is an additional input; it has not been proved unconditionally here.

Fix \(c>0\), \(f\in C_c^\infty(\{x_1>0\})\) with a positive physical plane gap, and \(h_1,\ldots,h_m\in C_c^\infty(\mathbb R^2)\). The tests and c do not change with a or N. Set
\[
X_a=ca^{3-\Delta}\sum_i f(ai)\sigma_i,\qquad
T_a(h_j)=ca^{2-\Delta}\sum_{y\in\mathbb Z^2}h_j(ay)\sigma_{(0,y)}.
\]
Let P be a fixed real polynomial of total degree at most \(d\ge1\), and put
\[
R_a=X_a-P(T_a(h_1),\ldots,T_a(h_m)).
\tag{PO8}
\]
Zero or constant polynomials may use the harmless degree upper bound \(d=1\). At each fixed \(a\in(0,1)\), these observables have finite supports independent of the outer box.

The deterministic spin bound gives \(|T_a(h_j)|\le C_ja^{-\Delta}\). On the convex hull of all possible test vectors,
\[
|\partial_jP|\le C_Pa^{-(d-1)\Delta}.
\]
Flipping one plane spin changes \(T_a(h_j)\) by \(2ca^{2-\Delta}h_j(ay)\). The mean-value formula along this vector segment therefore gives
\[
\frac12\operatorname{osc}_{(0,y)}P(T_a)
\le C_Pa^{2-d\Delta}\sum_j|h_j(ay)|.
\tag{PO9}
\]
The bulk oscillations are \(2ca^{3-\Delta}|f(ai)|\); the two supports do not meet. Constants in PO9 are uniform for the coefficients of P in any fixed bounded set, with m,d and the tests fixed.

GKS bounds every finite-box \(G_{\Lambda_N}^0\) by the original infinite G. For a plane observation point z, the bulk contribution to \(A_z(R_a)\) is at most
\(C_fa^\Delta(1+|az|)^{-p}\), as in GF20. Summing PO9 against the plane two-point bound gives
\[
A_z(R_a)\le C_{P,f,h}a^{(2-d)\Delta}(1+|az|)^{-p}.
\tag{PO10}
\]
Indeed, near the fixed compact source supports the plane shell sum is at most \(Ca^{p-2}\), including the coincident site, so its power is \(a^{2-d\Delta}a^{p-2}=a^{(2-d)\Delta}\). Far from those supports, there are \(O(a^{-2})\) coefficients and every correlation is at most \(Ca^p(1+|az|)^{-p}\), giving the same estimate. The bulk term is no larger when \(d\ge1\) and \(a\le1\).

Squaring and summing over the two-dimensional plane proves
\[
\boxed{
K_{\Lambda_N}^{\rm osc}(R_a)
\le C_{P,f,h}a^{(2-d)p-2}.
}
\tag{PO11}
\]
Here \(p<2\) is used for the local plane convolution, and \(p>1\) for the squared far-field sum. The constant is independent of N, once the fixed finite supports fit inside its box.

For any fixed \(\varepsilon>0\), take
\[
T_{a,d}=8[\,2+(d-2)p+\varepsilon\,]\log(1/a).
\tag{PO12}
\]
Its coefficient is positive for every \(d\ge1\). Equations PO6 and PO11 give, uniformly in those outer boxes,
\[
\int_{T_{a,d}}^\infty\mathbf E_N\sum_{z\in B_N}
\operatorname{Cov}_{Y(s)}(R_a,\sigma_z)^2\,ds
\le C_{P,f,h,\beta}a^\varepsilon.
\tag{PO13}
\]
The exponent check is exact:
\(e^{-T_{a,d}/8}a^{(2-d)p-2}=a^\varepsilon\).
For d=1 this recovers the prior \(8(2-p+\varepsilon)\log(1/a)\) cutoff.

## 4. The actual outer-volume defect and the retained nonlinear criterion

Let \(m_{a,N}=E_N[X_a\mid\sigma_{B_N}]\) and \(P_a=P(T_a(h_1),\ldots,T_a(h_m))\). Reflection Markov factorization in the finite box gives
\[
D_{a,P,N}:=\|m_{a,N}-P_a\|_2^2
=E_N[X_aX_a^-]-2E_N[X_aP_a]+E_N[P_a^2].
\tag{PO14}
\]
At fixed a, all quantities on the right involve finitely many spins; their free-volume limit \(D_{a,P}^\infty\) exists. The mean \(b_{a,N}=E_NR_a\) also has its local limit \(b_a^\infty\). No infinite-plane posterior or conditional expectation convergence is assumed.

Write \(I_{a,P,N}(T)\) for the finite response integral through T in PO5. Equations PO5 and PO13 yield the exact one-sided enclosure
\[
\limsup_{N\to\infty}I_{a,P,N}(T_{a,d})
\le D_{a,P}^\infty-(b_a^\infty)^2
\le\liminf_{N\to\infty}I_{a,P,N}(T_{a,d})
+C_{P,f,h,\beta}a^\varepsilon.
\tag{PO15}
\]
The apparent order of the limsup and liminf is correct; it follows from a common vanishing late-time error, not from an asserted finite-time process limit.

If P is odd, then \(b_{a,N}=0\). There is no loss in keeping odd predictors when X is odd and the finite polynomial space is closed under global sign reversal: the even predictor component is orthogonal to the odd conditional mean. For any specified sequence of such fixed polynomials \(P_M\), finite degrees \(d_M\) and finite test lists, PO15 identifies
\[
\lim_{M\to\infty}\limsup_{a\downarrow0}D_{a,P_M}^\infty
\]
with the same ordered limit of the retained integrals, using \(T_{a,d_M}\). The equality holds whenever this outer M limit exists; the corresponding limsup or liminf version holds without that extra existence. Constants may depend on M because M is taken last. Along a prescribed field subsequence, every a limit is restricted to that same sequence.

In particular, small retained integrals for one such sequence of predictors would supply the strong gluing approximation SG4b. It has not been shown. The coefficients in this statement are fixed before changing a,N; an arbitrary minimizing polynomial with unbounded, mesh-dependent coefficients is not covered by a uniform constant. A fixed bounded coefficient family is covered by the finite estimates, but its limiting optimizer still needs its own Gram and moment argument.

The prior Riesz lower bound concerns linear predictors. For nonlinear P, their response can involve higher correlations and genuine cancellations inside \(U_X-PV\); PO4 does not identify it with a linear Riesz projection. Conversely, taking absolute oscillations proves only PO13 and does not make the retained integral small. The remaining problem is the actual signed nonlinear approximation, with the order outer volume, mesh, then predictor complexity preserved.

## 5. Source and proof boundary

The finite Bayes/Itô/gluing identity and the bounded-field-shift proof are imported from GF1–GF15 of the frozen same-unit observation manuscript and independently rechecked at the steps used above. Its [independent review](review-markov-gaussian-observation.md) specifies the primary DSS range, posterior law and mean term. The new argument is the ordered pin-coupling oscillation estimate PO3–PO4 and its polynomial scaling PO9–PO15.

No new graph is used for the posterior, no diagonal observation Gram is replaced by a coarse projection, and no uniformly bounded derivative of P in the growing spin-test cube is assumed without the explicit factor \(a^{-(d-1)\Delta}\). The full source and polynomial remain in the signed covariance throughout. Only this unit is modified.
