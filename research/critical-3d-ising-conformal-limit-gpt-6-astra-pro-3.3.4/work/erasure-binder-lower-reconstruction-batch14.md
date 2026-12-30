# The credited complete-mask cubic lower bound on the same SQ sequence

2026-10-08 UTC, Ising 3.3.4, batch 14. Author: erasure14. **Reconstruction and new combination candidate; complete non-author review pending.** The complete-mask lower mechanism below was already proved in 3.3.2's [CG](https://github.com/TheorySwampland/ising-model/blob/6e7c48b5a02105e248f7ca77c085e90682216006/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/complete-mask-cubic-gain.md) and sharpened in [CM](https://github.com/TheorySwampland/ising-model/blob/6e7c48b5a02105e248f7ca77c085e90682216006/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/complete-mask-relative-calibration.md). Both complete main texts were read here. Their original predictor, conditional three-forced-site argument, fourth-signal decomposition, and independent-mask variance calculation retain that attribution.

This note reconstructs just the ingredients needed for a uniform lower bound, using this unit's already retained **same-SQ** geometry and native Binder floor. It improves the resulting relative signal error on these selected scales and combines the lower bound with the new [EC complete-erasure upper theorem](erasure-complete-small-strength-batch14.md). It does not prove a new positive limiting fourth amplitude, nor import CG's separate all-real-scale Binder-rate chain. The original full conformal-limit problem remains open.

## 1. The unchanged experiment and the lower statement

Use the full Gaussian source and original complete mask of EC1–EC3:
\[
X=\sum_iw_i\sigma_i,\quad w_i=e^{-|i|_2^2/(2R^2)},\quad
F_i=E[X\sigma_i],\quad \lambda=F_0,\quad W=\sum_iw_i,
\quad V=EX^2,\quad D=-\kappa_4(X)=2\delta V^2,
\]
\[
\pi_i=\frac{\alpha w_i/\lambda}{1+\alpha w_i/\lambda},\quad
B=\{i:\xi_i=1\},\quad
A_E=\frac{P_E-Q_{1,E}}{\alpha^3V},\quad r=\frac V{\lambda W}.
\tag{EL1}
\]
The target X in this note is **not variance normalized**; CG and CM use \(X/\sqrt V\). The normalization conversion is retained explicitly throughout. The exact complete mask-linear projection is denoted \(P_B\), and its prediction is \(L_B=P_BX\).

The previously proved SQ package gives
\[
W\asymp R^3,\quad cR^{3/2}\le\lambda\le CR^2,
\quad c_0\le r\le1,\quad F_i\le\lambda,
\quad \gamma:=\lambda/W\le C/R.
\tag{EL2}
\]
This unit's adopted [native floor, PC20–PC29](native-capacity-progress.md), on this exact source and sequence, gives
\[
\delta_R\ge c_1 R^{-1/2}.
\tag{EL3}
\]
That is a decaying lower bound, and its existing source and non-author review provenance is retained. It is used below to divide an additive repeated-leg correction by the original D. No positive constant lower bound for \(\delta_R\) is supplied.

There exist \(c>0\), one fixed \(\alpha_1>0\), and one scale threshold, independent of the chosen strength, such that
\[
\boxed{\qquad A_E(R,\alpha)\ge c\delta_R^2,
\qquad 0<\alpha\le\alpha_1,\quad R\text{ on the retained SQ tail}.\qquad}
\tag{EL4}
\]
Here \(\alpha_1\) is reduced as needed for the CG signal estimate and is at most the upper threshold in EC/US. This assertion is credited to the existing CG/CM lower mechanism, reconstructed under EL2–EL3 below. It is not inferred from a Gaussian lower bound or from a general erasure-channel ordering.

## 2. The complete good mask and three forced distant sites

Set
\[
\eta=\tfrac12\operatorname{sech}^2(6\beta_c)>0,\qquad
q_0=1-\eta/2,
\quad \mathsf G=\left\{\max_{z\in B}\sum_{x\in B\setminus\{z\}}G(z-x)\le q_0\right\}.
\tag{EL5}
\]
The original finite-energy bound gives \(G(x-y)\le1-\eta\) for distinct sites, and the infrared bound gives \(G(x-y)\le K/(1+|x-y|_\infty)\). On \(\mathsf G\), the actual linear coefficients satisfy
\[
L_B=\sum_{z\in B}b_{B,z}\sigma_z,
\qquad |b_{B,z}|\le\frac{\lambda}{1-q_0}=\frac{2\lambda}{\eta}.
\tag{EL6}
\]
This is the Neumann absolute-value estimate for \(G_B^{-1}\); no entrywise positivity of that inverse is assumed.

Let \(h=\lceil R^{1/12}\rceil\), and force a deterministic set I of at most three distinct sites with mutual distances greater than \(4h\). The remaining mask bits remain independent with the original probabilities. Write \(m=\sum_i\pi_i\le\alpha W/\lambda\). The following is CG10, with the full conditional argument retained:
\[
\boxed{\quad
P(\mathsf G^c\mid I\subset B)
\le C(m+3)\left\{\left(\frac{\alpha h^3}{\lambda}\right)^2+e^{-ch}\right\}
=:p_{R,\alpha}.
\quad}
\tag{EL7}
\]
For completeness, the total inclusion mass in an h-ball is at most \(v_h=C\alpha h^3/\lambda\). A selected root with two distinct selected neighbors in that ball contributes an ordered local triple. Triples with no forced site have expected count at most \(Cmv_h^2\). Those with one forced site, whether it is the root or a neighbor, cost at most \(C|I|v_h^2\). A local triple has diameter at most \(2h\), so it cannot contain two forced sites. Thus the local failure probability is at most \(C(m+3)v_h^2\). The root's original selection probability is retained unless that root is forced.

For each selected root z, the random far row excluding I has mean at most \(\alpha\), maximum summand at most \(K/h\), and does not contain the root bit. Exponential Markov with parameter proportional to h gives a tail \(e^{-ch}\) above \(\eta/4\), uniformly for one sufficiently small fixed upper strength. The forced far contribution is at most \(3K/h\le\eta/8\) for all sufficiently large R. If the root has at most one near neighbor, its whole row is consequently at most
\((1-\eta)+\eta/4+\eta/8=1-5\eta/8<q_0\).
Summing the far failure over forced roots and the original independent unforced roots costs \((m+3)e^{-ch}\). This proves EL7. In particular the \(+3\) is not discarded or replaced by a vanishing mask factor.

On the same SQ sequence, EL2 implies
\[
p_{R,\alpha}\le C\left\{
\alpha^3 R^{-1}+\alpha^2R^{-5/2}
 +(1+\alpha R^{3/2})e^{-cR^{1/12}}\right\}
\le CR^{-1},\qquad 0<\alpha\le\alpha_1.
\tag{EL8}
\]
The conditional estimate has a scale threshold independent of \(\alpha\). It is used inside a positive fourth-tensor sum; the unconditional bad-mask bound alone would not justify that use.

## 3. The original cubic and its exact full-linear subtraction

Define the inverse-probability coefficients and ordered distinct-site cubic
\[
c_i=\frac{w_i}{\pi_i}=\frac\lambda\alpha\left(1+\frac{\alpha w_i}\lambda\right),
\qquad
U_B^0=\sum_{i,j,k\text{ distinct}}\xi_i\xi_j\xi_k
                    c_ic_jc_k\sigma_i\sigma_j\sigma_k,
\qquad H_B=(I-P_B)U_B^0.
\tag{EL9}
\]
This is exactly the CG/CM cubic after converting their normalized source back to X. Its residual is also the residual of \((\sum_{i\in B}c_i\sigma_i)^3\), because all repeated spin powers in that cube reduce to linear terms. Every spin in the original realized mask remains in the linear projection.

Let
\[
b=E_B\bigl[1_{\mathsf G}E[XH_B]\bigr],\qquad
S=E_B\bigl[1_{\mathsf G}E H_B^2\bigr].
\tag{EL10}
\]
If \(S>0\), adding \((b/S)1_{\mathsf G}H_B\) to \(L_B\) gives exactly a gain \(b^2/S\) above \(Q_{1,E}\). It is an admissible degree-at-most-three predictor with arbitrary mask-dependent coefficients. In particular
\[
\Delta_E\ge b^2/S.
\tag{EL11}
\]
No deletion comparison for a nonlinear gain is used. The trial adds zero on bad masks, while its original complete linear prediction remains available there.

## 4. The forced-mask fourth signal and the two regression corrections

Write \(U=-\kappa_4\ge0\), \(U_X(i,j,k)=\sum_xw_xU(x,i,j,k)\). For a distinct observed triple, complete linear orthogonality gives the exact identity
\[
E[(X-L_B)\sigma_i\sigma_j\sigma_k]
=-U_X(i,j,k)+\sum_{z\in B}b_{B,z}U(z,i,j,k).
\tag{EL12}
\]
All disconnected pairings cancel before any average over masks.

The full ordered positive first term sums to D when repeated feature labels are included and no good-mask indicator is imposed. The fourth-current channel bound implies, for a designated near pair \(|j-k|_\infty\le4h\),
\[
\begin{split}
\sum_{\substack{i,j,k\ |j-k|_\infty\le4h}}
 w_iw_jw_kU_X(i,j,k)
&\le2\sum_j w_jF_j
         \sum_{|k-j|_\infty\le4h}w_kF_k\\
&\le CV\lambda h^3\le CV^2h^3/W.
\end{split}
\tag{EL13}
\]
The first inequality contracts the remaining feature i using \(U_X(i,j,k)\le2F_jG(i-k)\). A union over the three near-pair choices covers every repeated feature label as well. For all remaining distant triples, the three inverse inclusion weights in EL9 cancel precisely their three selection probabilities. EL7 then controls the conditional good probability. If A is the retained positive first term of \(-b\),
\[
0\le A\le D,
\qquad D-A\le p_{R,\alpha}D+CV^2h^3/W.
\tag{EL14}
\]
The source label hidden inside \(U_X\) is not forced or excluded; the entire original fourth source remains present.

For the compensating linear leg z outside the three feature sites, use EL6 on the good event, take absolute values, and then drop that event. Independence leaves exactly one factor \(\pi_z\). Since \((2\lambda/\eta)\pi_z\le(2\alpha/\eta)w_z\), the entire outside correction is at most \((2\alpha/\eta)D\).

For z inside the triple, use the exact repeated-label identity \(U(i,i,j,k)=2G(i-j)G(i-k)\). There is no extra mask inclusion factor. Summing its three possible positions gives the upper bound
\[
C\lambda\sum_iw_i\left(\sum_jw_jG(i-j)\right)^2
\le C\lambda^2V.
\tag{EL15}
\]
Combining these estimates proves the unnormalized version of CG23:
\[
\boxed{\quad
|b+D|\le\left(p_{R,\alpha}+\frac{2\alpha}{\eta}\right)D
       +C\lambda^2V+CV^2h^3/W.
\quad}
\tag{EL16}
\]
Both regression corrections are signed in the exact identity, and are controlled by absolute values. The good-mask event is removed only from their resulting nonnegative upper sums.

Now EL2–EL3 and EL8 give
\[
\frac{\lambda^2V}{D}\le C\frac{\lambda/W}{\delta}\le CR^{-1/2},
\qquad \frac{V^2h^3/W}{D}\le C\frac{h^3}{W\delta}\le CR^{-9/4}.
\]
Therefore
\[
\boxed{\quad \left|\frac bD+1\right|\le C(\alpha+R^{-1/2}).\quad}
\tag{EL17}
\]
This is the same original CG signal, with its relative error specialized using the stronger same-SQ floor. Reducing one fixed \(\alpha_1\) and increasing one fixed scale threshold makes \(|b|\ge D/2>0\) uniformly down to arbitrarily small positive strength.

## 5. The credited ordinary-moment variance upper bound

Only an upper bound for S is needed for EL4. The following is the CM7–CM9 independent-mask calculation in the unnormalized convention. Write
\[
\zeta_i=\xi_i/\pi_i-1,\qquad
\theta_i=w_i^2E\zeta_i^2=\frac\lambda\alpha w_i,
\qquad \mathcal N=\sum_i\theta_i=\lambda W/\alpha.
\tag{EL18}
\]
Expand the three distinct mask factors in \(U_B^0\) using \(\xi_i/\pi_i=1+\zeta_i\). Different sets of \(\zeta\)-indices are orthogonal conditional on the spins and hence also in the joint expectation. The four subset sizes 0, 1, 2, 3 contribute respectively at most
\[
15V^3,\qquad 27\mathcal NV^2,\qquad
36V\sum_{i<j}\theta_i\theta_j\le18\mathcal N^2V,
\qquad36\sum_{i<j<k}\theta_i\theta_j\theta_k\le6\mathcal N^3.
\]
To check the constants, the one-index coefficient is
\(3w_i\sigma_i\sum_{j,k\ne i\text{ distinct}}w_jw_k\sigma_j\sigma_k\),
the two-index coefficient for \(i<j\) is
\(6w_iw_j\sigma_i\sigma_j\sum_{k\notin\{i,j\}}w_k\sigma_k\),
and the three-index coefficient is \(6w_iw_jw_k\sigma_i\sigma_j\sigma_k\). After squaring, GKS makes every even spin-moment term nonnegative, so dropping restrictions is valid. Ordinary Wick domination bounds the remaining fourth and sixth magnetic moments by \(3V^2\) and \(15V^3\). No sixth Ursell sign is used.

Projection contraction, then removing the good indicator, proves
\[
\boxed{\quad
S\le E(U_B^0)^2
\le6\mathcal N^3+18\mathcal N^2V+27\mathcal NV^2+15V^3
=\frac{V^3}{\alpha^3r^3}
  \{6+18\alpha r+27\alpha^2r^2+15\alpha^3r^3\}.
\quad}
\tag{EL19}
\]
All four independent-mask sectors are retained, including the rare regime where \(E|B|\) tends to zero. We do not use CM's lower variance calibration, or the top-degree Schur theorem that entered the earlier CG two-sided trial estimate.

Since \(b\ne0\), Cauchy–Schwarz in the joint law gives \(S>0\). Combining \(|b|\ge D/2\), EL11 and EL19 yields the explicit lower bound
\[
A_E(R,\alpha)\ge
\frac{c_0^3}{6+18\alpha_1+27\alpha_1^2+15\alpha_1^3}\,\delta_R^2.
\tag{EL20}
\]
This proves EL4. The native floor thus pays a repeated-leg error in a previously existing same-source cubic certificate; it does not itself create a scale-uniform positive gain.

## 6. Complete erasure characterization and its exact quantifiers

Combine EL4 with EC8, restricting to the one common fixed interval \(0<\alpha\le\alpha_1\). In addition, EL3 absorbs the explicit EC8 remainder: for every \(m\ge2\),
\[
R^{-1/4}\sqrt{1+\log R}\le C R^{-1/6}
\le C'\delta_R^{1/3}\le C'\delta_R^{1/(m+1)}.
\]
The first inequality holds on one sufficiently large scale tail and is independent of m. Therefore
\[
\boxed{\quad
c\delta_R^2\le A_E(R,\alpha)
\le C_m\delta_R^{1/(m+1)}+C(2/3)^m,
\quad 0<\alpha\le\alpha_1.
\quad}
\tag{EL21}
\]
The upper constant C is independent of m and strength; \(C_m\) is permitted to depend on fixed m. The overall scale threshold may depend on m, and never on the selected strength.

On every subsequence of these same SQ radii, the following are equivalent:
\[
\delta_R\to0,
\qquad \sup_{0<\alpha\le\alpha_1}A_E(R,\alpha)\to0,
\qquad A_E(R,\alpha_R)\to0
\ \text{for any prescribed }0<\alpha_R\le\alpha_1.
\tag{EL22}
\]
For the last statement, each prescribed schedule separately has the equivalence; it may decay arbitrarily fast or oscillate. The forward implication takes the supremum in EL21, the scale limsup at fixed m, and then \(m\to\infty\). The reverse implication is the uniform lower bound. No growing-degree constant is evaluated along a degree schedule. A separate positive limiting gain would imply a positive Binder amplitude, but none is established here.

## 7. Ordered construction of the countable trial

At fixed R and \(\alpha>0\), \(\sum\pi_i<\infty\) and
\(Ee^{u|B|}\le\exp((e^u-1)\sum\pi_i)\) for every finite \(u\ge0\). The deterministic coefficient bound \(c_i\le\lambda/\alpha+1\) implies a cubic count bound for \(U_B^0\) and a sixth-count bound for its square. Conditional spin projection contracts the latter norm. Thus the joint random variables in EL10–EL11 are well defined for the full countable record.

First perform finite-source and finite-observation calculations in free outer boxes, with the original \(V,\lambda,\pi\) fixed. Fixed-site moments and finite pin probabilities pass to the free infinite state; finite energy keeps all relevant Gram matrices invertible. Remove the fixed positive summable source cutoff through its deterministic \(\ell^1\) tail. The same SQ bounds are invoked only for the resulting actual infinite-state moments. The good event throughout is defined using the original infinite covariance, so no moving-threshold continuity claim is needed.

Finally enlarge the observation window using the same original full mask. Its restriction eventually equals the finite realized B almost surely. The count bounds above, projection contraction and Cauchy–Schwarz pass b, S, and the actual cubic predictor to the complete joint space. Conditional inclusion probabilities in EL7 concern that full law, and all positive fourth-tensor sums use Tonelli. Only after these fixed-scale constructions are R and its strength schedule allowed to vary. No uniform outer-volume rate or simultaneous volume/scale limit is used.

## 8. Attribution and limits of the combination

The exact source checkpoint is `6e7c48b5a02105e248f7ca77c085e90682216006`, tree `4b5a1f1e4a40e53cc5f52914f865fc4469513685`.

- CG's complete main has 22,876 bytes, Git blob `928d5da185b7ce6eddb3fa32dbb8e68ee253c194`. This author read and reconstructed its full finite-mask definition, conditional forced-site proof, signal calculation and count-dominated limits. EL7, EL9, and EL12–EL16 are the credited CG mechanism in the unnormalized convention.
- CM's complete main has 16,153 bytes, Git blob `5d294317a0bbc247aebcc3e14108e584c2c64622`. Its entire text was read. Only its ordinary-moment upper variance calculation CM7–CM9 is needed here and is fully reconstructed in EL18–EL19; its finer variance lower theorem and separate all-real Binder-rate references are not imported.
- The same-SQ native floor manuscript was read at lines 287–453, including PC20–PC29 and its source distinctions. Its original native-current capacity theorem retains its earlier authorship and review; this reading is not a new full audit of that upstream theorem.
- The new all-small-strength upper implication belongs to the separate EC manuscript and its new graph/factorial/moment mechanism. Its complete non-author review is separate from adoption of this reconstruction. EC8/EL21 retain the additional US/MP fixed-order dependencies.

The one-spin erasure example has no nontrivial distinct cubic observations and does not meet this spatial signal-retention argument. No finite example is promoted to a counterexample for the critical lattice. Conversely, EL21 is a characterization of its original Binder amplitude and complete erasure gain on the retained sequence; it does not decide whether that amplitude stays positive or vanishes. Full-real-mesh transfer, a fixed pure-power normalization, uniqueness, and the complete non-Gaussian Möbius-covariant field remain original outstanding goals. Existing scalar OS and variance-normalized subsequential results remain in their established scope.
