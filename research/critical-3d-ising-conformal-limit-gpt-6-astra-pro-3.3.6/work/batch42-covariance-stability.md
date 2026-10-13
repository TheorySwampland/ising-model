# Covariance stability under a positive cavity field

Unit: **Ising 3.3.6**. Batch: **B42 candidate**, 2026-10-13. Author: Lacia. **Complete author derivation; independent nonauthor review pending.** The original critical non-Gaussian conformal-limit target remains OPEN.

This increment builds on the explicitly author-checked B41 manuscript at commit `ae0148cf26a9362701715334589999b34846cbd6`, not on an independent acceptance vote. It proves a two-detector covariance estimate with fourth-deficit exponent one half, then identifies the exact cut-variance scale needed by a physical cavity-variance lower route. A conditional finite-dimensional Gaussian statement describes what a hypothetical Binder-collapse family would imply; it neither constructs such a family nor solves the original field problem.

## 1. Finite statement and operative input

On a finite free zero-field ferromagnetic Ising graph, all pair couplings are finite and nonnegative. For nonnegative deterministic coefficient vectors a,b,c define spin sums A,B,T and
\[
 k_A=-\operatorname{cum}_0(A,A,A,A),\quad
 k_B=-\operatorname{cum}_0(B,B,B,B),\quad
 k_T=-\operatorname{cum}_0(T,T,T,T).
\]
The subscript h denotes the actual normalized Gibbs tilt by the spin source h, with the original pair couplings unchanged. Define
\[
 D_t(A,B)=\operatorname{Cov}_0(A,B)-\operatorname{Cov}_{tT}(A,B).
 \tag{CS1}
\]
Then for every t>=0,
\[
 \boxed{\quad 0\le D_t(A,B)
       \le\frac98 t^2 k_A^{1/4}k_B^{1/4}k_T^{1/2}.\quad}
 \tag{CS2}
\]
The constant 9/8 is not claimed optimal. The nonnegative source cone is part of the theorem.

Two operative B41 facts are the fourth-cumulant Holder inequality and the all-amplitude marked-response remainder. With \(K=-\operatorname{cum}_4\), they read
\[
 |K(A,B,C,D)|\le[k_Ak_Bk_Ck_D]^{1/4},\qquad
 0\le\langle AU\rangle_0-\langle A\rangle_U
       \le K(A,U,U,U)/6
 \tag{CS3}
\]
for nonnegative sources. In CS3 all expectations on the left retain their specified zero-field or U-tilted normalizers. These facts are derived, including degeneracies and source/volume passages, in [MC Sections 2-7](batch41-mixed-cavity-response.md). Their publication and calibration do not replace independent review.

The additional classical input is GHS in its inhomogeneous form:
\[
 \operatorname{cum}_h(\sigma_i,\sigma_j,\sigma_k)\le0
 \quad\hbox{whenever every }h_x\ge0,
 \tag{CS4}
\]
including repeated vertices. Its exact finite formulation is stated in Ding and Peres, [arXiv:0909.5162v2, Section 2, immediately after (2.2)](https://arxiv.org/html/0909.5162v2), which attributes the theorem to Griffiths-Hurst-Sherman and the later proofs by Lebowitz and Ellis-Monroe. The model there allows arbitrary nonnegative pair strengths and individual nonnegative fields. The original GHS paper is J. Math. Phys. 11 (1970), 790-795, DOI 10.1063/1.1665211. This work verifies and uses the stated theorem; it does not claim a new proof of GHS.

The DSS input is [Corollary 1.3, (1.4), arXiv:2107.09243v2](https://arxiv.org/html/2107.09243v2): each spin covariance at an arbitrary real field is at most its zero-field value. Ferromagnetic association also gives nonnegative spin covariances at arbitrary real fields. No concavity at arbitrary mixed-sign fields or Loewner ordering is assumed.

## 2. Auxiliary-source proof of CS2

For u>=0 put U(u)=uB+tT and
\[
 F(u)=\langle AU(u)\rangle_0-\langle A\rangle_{U(u)}.
\]
Differentiation on the finite spin space gives
\[
 F'(u)=\operatorname{Cov}_0(A,B)-\operatorname{Cov}_{uB+tT}(A,B).
\]
By GHS, \(d\operatorname{Cov}_{uB+tT}(A,B)/du
=\operatorname{cum}_{uB+tT}(A,B,B)\le0\). Therefore
\[
 uD_t(A,B)\le F(u)-F(0)\le F(u),\qquad u>0.
 \tag{CS5}
\]
The second inequality uses F(0)>=0 from CS3. This step is the reason that an upper mean-error bound can control a derivative here: the derivative is monotone along an explicitly nonnegative auxiliary source. No derivative is taken of an inequality without this argument.

Let \(\alpha=k_A^{1/4}\), \(\gamma=k_B^{1/4}\), \(\varepsilon=k_T^{1/4}\). Expand K(A,U,U,U) multilinearly and use the Holder inequality on its four terms, or on the full expansion with repeated terms. This gives
\[
 0\le D_t(A,B)\le\frac{\alpha}{6u}
                              (u\gamma+t\varepsilon)^3.
 \tag{CS6}
\]
If t,gamma,epsilon are positive, choose u=t epsilon/(2 gamma). Equivalently, the minimum of (1+x)^3/x for x>0 occurs at x=1/2 and equals 27/4. CS6 becomes CS2. If alpha=0 the bound is immediate. If gamma=0 take u to infinity in CS6; if epsilon=0 take u down to zero. If t=0 the covariance difference is exactly zero. Thus no division by a vanishing fourth defect is hidden.

D_t>=0 can be obtained by DSS with positive source coefficients, or by integrating GHS along the tT ray. Symmetry in A and B is preserved in the optimized result even though the auxiliary proof singles out B.

## 3. The critical hole with the original normalization

Use the actual critical free state of the unit-coupling nearest-neighbor model on Z^3 and its original source
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\quad
 M_R=\sum_xw_R(x)\sigma_x,\quad
 V_R=\langle M_R^2\rangle,\quad
 \delta_R=\frac{3V_R^2-\langle M_R^4\rangle}{2V_R^2}.
 \tag{CS7}
\]
Here R>=1 is real. Let K be any finite deleted set and H its true induced complement, with the zero-field free prescription. For real deterministic detector profiles a,b on H assume
\[
 |a_x|\le C_a w_R(x),\qquad |b_x|\le C_b w_R(x).
\]
Let T be any nonnegative finitely supported spin source on H, and put Q=<T^2>_H. For Q>0, write <.>_s for the genuine tilt by sT/sqrt(Q), and let M_a=sum a_x sigma_x, similarly for b. Then
\[
 \boxed{\quad
 \frac{|\operatorname{Cov}_H(M_a,M_b)
              -\operatorname{Cov}_s(M_a,M_b)|}{V_R}
 \le \frac94 C_aC_b s^2\sqrt{\delta_R},\qquad s\ge0.
 \quad}
 \tag{CS8}
\]
For a,b nonnegative the covariance difference is nonnegative. For signed detectors only the absolute estimate is claimed.

For completeness, put d_ij=G_H(i,j)-Cov_s(sigma_i,sigma_j). DSS gives d_ij>=0 entrywise, so
\[
 \left|\sum_{i,j}a_i b_j d_{ij}\right|
 \le\sum_{i,j}|a_i||b_j|d_{ij}.
\]
Apply CS2 to the absolute profiles. The credited raw four-point order, proved in B41 Section 7, gives
\[
 k_{|a|}\le2C_a^4\delta_RV_R^2,\quad
 k_{|b|}\le2C_b^4\delta_RV_R^2,
 \qquad 0\le k_T\le2Q^2.
 \tag{CS9}
\]
The last inequality uses <T^4> >= Q^2 and the fourth sign. Substitute t=s/sqrt(Q) in CS2. The product of the numerical fourth-root factors in CS9 is 2, giving 9/4 in CS8. No positive-semidefinite ordering of the matrices (d_ij) is asserted.

All passages are at fixed R,K,T and field amplitude. First truncate the detector profiles and exhaust H by finite free volumes. Fixed-source spin products and tilted expectations converge; the finite T tilt has bounded positive density. Then restore the summable detector tails, which bound the omitted spin sums uniformly. The full-source tilted variants used below are obtained by also truncating their summable field source; at fixed parameters the densities and numerators converge uniformly. The constants survive these passages, after which the theorem holds for every finite hole. No moving-hole limit is exchanged with a volume supremum.

If Q=0, T is identically zero and the field and covariance difference are defined to be zero without division by Q. Compactly supported scaled test profiles f(x/R) admit a Gaussian envelope with a constant depending on f. Arbitrary Schwartz functions need not admit such an envelope, so CS8 alone is not the original all-Schwartz moment conclusion.

In particular, for X=M_H/sqrt(V_R), where M_H is the full Gaussian restricted to H, and v=<X^2>_H<=1,
\[
 \boxed{\quad 0\le v-\operatorname{Var}_s(X)
               \le\min\{v,\tfrac94 s^2\sqrt{\delta_R}\}.\quad}
 \tag{CS10}
\]
The constant v is the hole variance in the original unit, not a replacement normalization. The upper bound by v uses nonnegativity of variance.

## 4. Conditional finite-dimensional Gaussian stability

This section is an implication under a hypothetical collapse family. It is not an assertion that delta_R tends to zero for the prescribed critical model.

For fixed m choose nonnegative detector profiles a_i<=C_i w_R on H and write X_i=M_{a_i}/sqrt(V_R), Z=T/sqrt(Q), Sigma_ij=Cov_H(X_i,X_j). At nonnegative base field sZ define the centered logarithmic moment generating function
\[
 \Psi_s(\boldsymbol u)=
 \log\langle\exp\{\sum_i u_i(X_i-\langle X_i\rangle_s)\}\rangle_s.
\]
For u_i>=0 put c=sum_i C_i u_i. Then
\[
 \boxed{\quad
 0\le\tfrac12\boldsymbol u^T\Sigma\boldsymbol u-\Psi_s(\boldsymbol u)
 \le\frac94\sqrt\delta
   \left(\frac{s^2c^2}{2}
        +\frac{s\delta^{1/4}c^3}{3}
        +\frac{\delta^{1/2}c^4}{12}\right).
 \quad}
 \tag{CS11}
\]
Here delta=delta_R. To prove it, set Y=sum_i u_i X_i and interpolate through fields sZ+theta Y, 0<=theta<=1. The Holder bound gives
\[
 k_Y^{1/4}\le 2^{1/4}c\delta^{1/4},\qquad
 k_{sZ+\theta Y}^{1/4}\le2^{1/4}(s+\theta c\delta^{1/4}).
\]
Apply CS2 with detector pair Y,Y, field source sZ+theta Y and amplitude 1. This bounds the difference between Var_H(Y) and Var_{sZ+theta Y}(Y) by
\((9/4)c^2\sqrt\delta(s+\theta c\delta^{1/4})^2\).
Integrate with weight 1-theta. Its three elementary integrals are 1/2, 1/6, 1/12, giving CS11. The left inequality follows from DSS, and centering makes the zeroth and first Taylor terms vanish. GHS is used only where the total field is nonnegative.

For every real vector u, even outside the positive orthant, DSS and association still give the uniform bound
\[
 0\le\Psi_s(\boldsymbol u)
 \le\tfrac12\bigl(\sum_i C_i|u_i|\bigr)^2.
 \tag{CS12}
\]
Indeed at any real field h, Cov_h(sigma_i,sigma_j) lies between zero and G_H(i,j). The variance of the possibly signed spin sum sum_i u_i X_i is at most the zero-field variance of its coefficientwise absolute source, hence at most (sum_i C_i|u_i|)^2 by positive-source domain order. Integration along the real interpolation and Jensen prove CS12. A matching lower Gaussian estimate outside the positive orthant is not being assumed.

Now take any sequence R_n tending to infinity with delta_Rn tending to zero, finite holes K_n, finite nonnegative T_n, uniformly bounded s_n>=0, fixed envelope constants C_i, and zero-field covariance matrices Sigma_n tending to Sigma_*. Under the actual normalized spin tilt s_n T_n/sqrt(Q_n),
\[
 (X_{n,i}-\langle X_{n,i}\rangle_{s_n})_{i=1}^m
 \ \Longrightarrow\ N(0,\Sigma_*),
 \tag{CS13}
\]
and every polynomial mixed moment converges, including when Sigma_* is singular.

Here is the full compactness/identification argument. CS12 applied to individual coordinates gives centered sub-Gaussian tails with fixed constants, hence tightness and uniform integrability of every polynomial. Applying it at multiples of arbitrary linear probes also gives uniform exponential integrability. Every subsequential weak limit therefore has its moment generating function equal, on the open positive orthant, to exp(u^T Sigma_* u/2), by CS11 and uniform integrability. Those moment generating functions extend to entire functions: exponential integrability of the sum of coordinate absolute values follows by Holder from the coordinate bounds. Fixing all but one real coordinate in an open positive interval and applying one-variable analytic uniqueness, then repeating over coordinates, identifies the whole moment generating function with the Gaussian one. This identifies every subsequential limit and proves CS13 for the full stated triangular sequence. The uniform polynomial bounds give all its mixed moments.

Signed envelope-dominated detector profiles can be split into positive and negative parts. Whenever the enlarged zero-field covariance matrix of those parts converges, CS13 and their linear differences give the corresponding signed-vector statement. No S'-tightness, all-Schwartz quantifier, pure-power amplitude or base covariance convergence is supplied here. If the holes themselves are random, a random covariance mixture cannot be silently replaced by the deterministic Sigma_* in CS13.

## 5. The physical cut and its necessary energy scale

For the actual finite root K, use every true cut-edge incidence:
\[
 T_K=\sum_{e\in\partial_EK}\sigma_{u_e},\qquad
 Q_K=\langle T_K^2\rangle_H.
\]
Repeated exterior endpoints retain their edge multiplicity. Define the dimensionless physical spin-cavity variance loss
\[
 d_R(K)=\frac{\operatorname{Var}_H(M_H)
                -\operatorname{Var}_{H,\beta_c T_K}(M_H)}{V_R}.
\]
The field here is the usual finite-cut plus-pinning field, treated only as a deterministic function of K. It is not identified with the conditional law under a complete current record. Since s=beta_c sqrt(Q_K), CS10 proves
\[
 \boxed{\quad
 0\le d_R(K)\le\min\{1,c_0\sqrt{\delta_R}Q_K\},
 \qquad c_0=9\beta_c^2/4.
 \quad}
 \tag{CS14}
\]
This is polynomial cut-energy control instead of an untracked fixed-root Taylor remainder. It does not bound Q_K.

Keep any original current-record probability P_R and any nonnegative record weight Y_R with mu_R(whole)=E_P Y_R<=C<infinity. No conditional moments or renormalized selected probability are introduced. Let D_R=E_P[Y_R d_R(K)]. For every ell>0,
\[
 D_R\le c_0\ell C
           +\mu_R(\sqrt{\delta_R}Q_K>\ell).
 \tag{CS15}
\]
This is obtained by splitting the pointwise bound CS14, not by changing the sampled root. Consequently, if sqrt(delta_R) Q_K tends to zero in mu_R-measure, then D_R tends to zero. Alternatively, sqrt(delta_R) E_P[Y_R Q_K] tending to zero suffices whenever that moment is finite.

Conversely, a hypothesized liminf D_R>=d_*>0 forces
\[
 \liminf_R\mu_R(\sqrt{\delta_R}Q_K>\ell)
 \ge d_*-c_0\ell C.
 \tag{CS16}
\]
For C>0 choose ell=d_*/(2c_0 C). Then the right side is d_*/2. Under a putative Binder-collapse family, a positive cavity-variance floor must therefore be carried by positive original weighted mass of cuts with Q_K of order at least delta_R^{-1/2}. Neither that floor nor that energy tail is proved. These conclusions concern d_R, not the full-pool scalar J_R, root-coalescence functional, or an arbitrary actual observer.

At bounded normalized field, a proved variance gap e=v-Var_s(X)>0 would instead give the direct certificate
\[
 \delta_R\ge\left(\frac{4e}{9s^2}\right)^2,
 \qquad s>0.
 \tag{CS17}
\]
The missing critical-model task is still to obtain an actual nonvanishing amount, not to replace it by an auxiliary finite-graph example.

## 6. Power sharpness and source boundary

The one-half power in CS10 cannot be uniformly increased over all finite free ferromagnets and nonnegative sources. Take independent spins sigma_0,...,sigma_{k^4},
\[
 M=k^{-1}\sigma_0+k^{-2}\sum_{i=1}^{k^4}\sigma_i,
 \quad T=\sigma_0,\quad V=1+k^{-2},
 \quad\delta=\frac{2}{k^4(1+k^{-2})^2}.
\]
At field sT, Q=1 and all but sigma_0 are unaffected. Therefore
\[
 \frac{\operatorname{Var}_0(M)-\operatorname{Var}_{sT}(M)}V
 =\frac{\tanh^2s}{k^2(1+k^{-2})}
 =\frac{\sqrt\delta}{\sqrt2}\tanh^2s.
 \tag{CS18}
\]
This exact family is not the critical cubic Gaussian source or a current-root cut, so no sharpness within that specific class is asserted.

The proof never requires nonnegative fourth deficits for arbitrary signed sources. Such a claim fails already for T=sigma_1-sigma_2 on a bond with tanh(J)=9/10, where cum4(T)=17/25. Signed detector control in CS8 instead comes solely from entrywise domination by absolute detector coefficients.

## 7. Verification and remaining obligation

The local checker uses exact Fraction arithmetic for finite spin probabilities at fields tT with t=q log(2) and integer nonnegative T. Exact rational lower and upper bounds for log(2) come from its atanh series. The fourth power of CS2 and the squared original-normalizer bound CS8 are certified using the lower bound for t, so the transcendental constant is not rounded into an exact claim. It also checks the GHS auxiliary derivative and signed-detector domination. Finite-dimensional logarithmic moment-generating comparisons are separate high-precision diagnostics, not interval certificates. The precise counts and hashes are recorded in the saved check result.

This is an author test and proof audit, with no independent nonauthor PASS. B41's marked-response and Holder derivations remain explicitly required candidate dependencies. The source audit checked the exact GHS/DSS scopes, not the entirety of the papers' proofs. No historical novelty is claimed.

B41 is remotely published as ae0148cf26a9362701715334589999b34846cbd6; its prior branch-update failure was reconciled against an actual concurrent main parent. This batch changes only this unit. It does not prove a critical positive variance gap, the required original cut-energy distribution, a non-Gaussian limiting field, pure-power normalization, full-mesh convergence or full OS/Mobius closure.
