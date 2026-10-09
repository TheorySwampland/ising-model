# Independent review of radial-local-comparison.md

**Unit:** Ising 3.3.9. **Batch:** 10. **Reviewer:** multi_terminal. **Author:** root. **Date:** 2026-10-09 UTC.

**Final verdict: PASS for RLC1--RLC20 and all unnumbered finite, source-window, mixed-source and stated thermodynamic-limit arguments.** The author completed the requested untilted-mean and source-pointer clarifications. No mathematical estimate or proof required revision, and no unresolved revision request remains. This record binds the final bytes below.

## 1. Version and independence

The complete initial [radial-local-comparison.md](../work/radial-local-comparison.md) was read in two contiguous parts, LF1--240 and LF241--393, and every proof was independently reconstructed.

Initial complete version: 23,246 B / 393 LF, SHA256 39f9e85259ff58da30db56d97655f2e68a95cf103ff9e1fae8dd20c629905db2, blob 2bc5aca4265e200aa66cf5f5d32e1006c0d05959.

Final author version after both clarifications:

| Identity | Value |
|---|---|
| Bytes / LF / CR | 23,499 / 393 / 0 |
| SHA256 | 918e41bad4973fb9f414dbeb9be67282fd32dfe3ffca5b80ccd579600e68a5df |
| Git blob | a784e0ef34451e4958d5cd46dd85d67bd337a9b6 |

The author changed only the explanatory sentence following the mean/variance bounds in RLC3 and the original-source provenance paragraph in Section 12. Both final passages were reread. Reversing exactly those two edits in memory reproduces the initial byte count and SHA256, so the remainder of the entire reviewed manuscript is unchanged. No displayed equation changed. The intermediate mean-only version had 23,335 B / 393 LF, SHA256 fcb171344721de2cbd942f6d7bf6734c8a7ab84845af439dec3dc6d5c86ff8dc, blob 9f270a7831b85f155439d6f35ab738a25b6f80ec.

I supplied no RLC proof step, local-odds construction, coupling, complex comparison or limit argument before the assigned review. My separate authorship of pinned-curvature.md does not affect this audit: PC is not a premise of RLC. The post-reading clarification requests below are review work, not an additional author role. This is one complete nonauthor review of RLC, with no additional vote on its already reviewed RS ancestor.

## 2. The inherited RS input and the clarified field scope

I reread the actual RS text through LF315, including all of Sections 1--4, its signed conditional-matrix calculation, and RS23--RS24 for the original source convention. I also read its complete existing 109-LF nonauthor review by patch_response. The identities are:

- RS main: 17,585 B / 350 LF, SHA256 5cb66b1cbef2b2ab89afe8c8ae37f8bae2c371c54d4cf85cc9a4b9121a765eea, blob c6ef89e45d61e6128df3100fa21e0e5cd4a1a0c7.
- Existing RS review: 15,014 B / 109 LF, SHA256 8aa99e224f0b196bc5309cd8aa5774ff3adebbe53cc439b67a88e8f538000440, blob b52ed8c2055d8e23355a04250511f85dfa5b0a49.

The required interface is exactly the one already proved there: for every real symmetric conditional matrix \(K\) with absolute row sums at most \(B\), the Hessian lower bound is \(sI=(T-D-B)I\), the untilted coordinate mean differs from one by at most \(\epsilon_T\), and every real linear tilt has variance bound \(\|c\|_2^2/s\). An arbitrary such \(K\) is covered by the signed-J RS model with all signs positive; it need not be a sign conjugate of the particular J in the new comparison.

I requested that the phrase following the two RLC3 bounds explicitly distinguish their scopes. The mean estimate is **untilted only**. The variance bound holds under every real linear tilt. The author made that clarification without changing a formula. This matters when physical continuous fields are considered later.

At zero radial tilt,
\[
 |E_K(r_xr_y)-1|
 \le |\operatorname{Cov}_K(r_x,r_y)|
      +|E_Kr_x\,E_Kr_y-1|
 \le s^{-1}+2\epsilon_T+\epsilon_T^2=\delta_T.
\]
No sign of the covariance is required. The global sign-Hamiltonian oscillation bound in RS18--RS22 is not a premise of the new proof. No fresh primary BL proof or optional even-pinning matching proof was needed or audited here.

## 3. RLC4--RLC5: the signed interpolation and the factor two

For fixed signs, the actual sign mass is proportional to \(I(K_\sigma)\). Factoring out the Ising energy gives the normalized density involving R exactly as displayed. No uncontrolled approximation of either partition function occurs.

Flipping the sign at x changes each undirected incident interaction \(K_{xy}\) by
\(-2J_{xy}\sigma_x\sigma_y\). In the linear interpolation its magnitude is multiplied by \(|1-2\lambda|\le1\); all other entries remain unchanged. Thus every row keeps its absolute sum at most B, including rows neighboring x. The intermediate matrix need not arise from a sign configuration, which is why the signed-matrix interface checked above is necessary.

Differentiating the finite radial log partition yields one term \(E(r_xr_y)\) per undirected incident edge. Subtracting the corresponding Ising-energy change gives
\[
 R(\sigma^x)-R(\sigma)
 =\int_0^1\sum_{y\ne x}
 -2J_{xy}\sigma_x\sigma_y
 [E_{K_\lambda}(r_xr_y)-1]\,d\lambda.
\]
The finite dimensional coercive quadratic form justifies differentiation even after inserting \(r_xr_y\). Therefore the absolute change is at most \(2\delta_T\sum_y|J_{xy}|\). There is no extra factor two from the symmetric-matrix notation, because the energy sums over \(x<y\).

Conditional odds compare precisely the two full configurations sharing the same outside spins. Half their log-ratio is
\(\sum_yJ_{xy}\eta_y+a_x(\eta)\), with
\(|a_x(\eta)|\le\delta_T\sum_y|J_{xy}|\le B\delta_T\).
Normalization cancels in the odds. This completes the local estimate with no outer-volume term. These two assertions permit signed J; later stochastic order does not.

## 4. RLC6--RLC7: a simultaneous coupling without attractiveness of P_T

Here J is nonnegative. A sign-source tilt \(e^{\zeta\cdot S}\) changes the conditional local field by \(\zeta_x\) exactly. It leaves the unknown correction \(a_x\) unchanged. This is a tilt of signs, not a physical tilt \(e^{\zeta\cdot\phi}\).

For ordered outside configurations \(\eta^-\le\eta^S\),
\[
 \sum_yJ_{xy}\eta_y^-+\zeta_x-\varepsilon
 \le \sum_yJ_{xy}\eta_y^S+\zeta_x+a_x(\eta^S).
\]
The corresponding upper inequality holds when \(\eta^S\le\eta^+\). Applying the increasing logistic probability \(p(b)=(1+\tanh b)/2\) proves the cross-process update inequalities. They hold for arbitrary signed \(\zeta\). Monotonicity of \(a_x\) is not needed.

The common-site, common-uniform heat-bath chain therefore preserves the lower/P/upper order. At \(\zeta=0\), add the zero-field Ising process between the same extremal configurations. Its update field lies between those of the lower and upper Ising processes. Thus the four-process state set
\[
 \sigma^-\le S\le\sigma^+,\qquad
 \sigma^-\le\sigma^0\le\sigma^+
\]
is preserved, even though no order between S and \(\sigma^0\) is imposed.

All finite sign configurations have positive mass, so each marginal heat-bath chain is irreducible and has its asserted law as its unique stationary marginal. A stationary joint law is obtained by a Cesaro subsequential limit on the finite preserved state set. This establishes the simultaneous coupling itself, not merely two pairwise stochastic-order statements. No mixing-time bound, spectral gap, or attractive specification for P_T is assumed.

## 5. RLC8--RLC10: weighted L1 error and real exponential moments

For \(w\ge0\), coordinate order implies
\[
 |M_S-M_{\sigma^0}|
 \le\sum_xw_x(\sigma_x^+-\sigma_x^-).
\]
The positive and negative uniform-field Ising laws are sign reversals, so its expectation divided by \(\sqrt V\) is \(2\alpha\). This proves the exact coefficient in RLC9. An arbitrary real source is bounded with its absolute-value source; no signed-source monotonicity is asserted.

GHS is used only in the original finite Ising model, at componentwise nonnegative fields. The directional derivative of \(\operatorname{Var}(M_w)\) in any nonnegative field direction is a contraction of third cumulants with nonnegative coefficients and is nonpositive. This compares the variance at \(\varepsilon{\bf1}+t w\) to its zero-field value for every \(t\ge0\), including the initial offset \(\varepsilon{\bf1}\).

Integrating the log MGF second derivative under \(\mu_{J,\varepsilon{\bf1}}\) gives
\[
 \log E_{\mu_{J,\varepsilon{\bf1}}}e^{rM_w/\sqrt V}
 \le \alpha r+vr^2/2,\qquad r\ge0.
\]
The upper stochastic bracket applies to this increasing exponential. Global sign symmetry of P_T supplies negative r; the same GHS argument at zero offset supplies the Y bound. Thus RLC10 is correct for all real r. Zero mean and Jensen give \(L_X(r),L_Y(r)\ge1\).

Neither a variance bound for P_T nor a radial GHS statement substitutes for these exponential estimates. The term \(\alpha|r|\) is a permissible upper envelope, not a differentiability claim about the pressure at zero.

## 6. RLC11: independent reconstruction of the complex constant

On the simultaneous coupling put \(D_0=|X-Y|\) and \(U=|X|+|Y|\). The exponential integral formula gives
\[
 |e^{zX}-e^{zY}|\le R D_0e^{RU}\qquad(|z|\le R).
\]
Weighted Cauchy--Schwarz and \(D_0\le U\le e^U\) give
\[
 E(D_0e^{RU})
 \le(2\alpha)^{1/2}[Ee^{(2R+1)U}]^{1/2}.
\]
For \(q\ge0\), \(e^{q|x|}\le e^{qx}+e^{-qx}\), symmetry, RLC10 and Cauchy--Schwarz imply
\[
 Ee^{qU}
 \le [Ee^{2q|X|}Ee^{2q|Y|}]^{1/2}
 \le2e^{\alpha q+2vq^2}.
\]
Taking \(q=2R+1\) proves exactly
\[
 |L_X(z)-L_Y(z)|
 \le2R\sqrt\alpha\,
 e^{\alpha(2R+1)/2+v(2R+1)^2}.
\]
If \(\alpha=0\), RLC9 gives \(X=Y\) almost surely on this coupling, so the zero right side is valid.

This transports all fixed complex disks under \(\alpha_N\to0\) and bounded \(v_N\). It never divides by a complex transform and makes no claim about the location of zeros. Uniform convergence of fixed derivatives and moments follows from Cauchy's formula.

## 7. RLC12--RLC15: the actual continuous law and its physical field

After constructing the four sign processes, sampling the exact radius law conditional on S reconstructs \(\nu_T\) exactly. It does not change the previously coupled sign or Ising marginals. For \(g=E(M_\phi\mid S)\), RS8 gives
\[
 |g-M_S|\le\epsilon_TW,\qquad
 E[e^{h(M_\phi-g)}\mid S]\le e^{h^2Q/(2s)}.
\]
The sign factors in the conditional coefficient vector have squared norm Q, including for a signed source.

In the stated common normalization, the deterministic error is
\(a=\epsilon_TW/\sqrt V\), and the conditional variance proxy is \(b=Q/(sV)\). Multiplying the conditional exponential bound by \(e^{rg/\sqrt V}\), using the mean error pointwise, and then RLC10 proves
\[
 L_{X_\phi}(r)\le e^{(a+\alpha)|r|+(b+v)r^2/2}.
\]
It is valid at every allowed real T. Neither the sign marginal nor the physical continuous-field tilt has been assigned a Lee--Yang or GHS property.

I checked the use of RS14 in normalized coordinates: \(v_0/V=b\), \(a_0/\sqrt V=a\), and the real prefactor is the actual \(L_{X_\phi}(\operatorname{Re}z)\). Its bound by the last display gives the first line of RLC14. RLC11 is the second line. In particular the factors \(2R^2b\,e^{R^2b}\) and \(Ra\,e^{Ra}\) have the correct normalization.

The conditions \(a_N,b_N,\alpha_N\to0\) and bounded \(v_N\) therefore prove entire-transform transport. The already proved RS9--RS10 give radial/sign convergence in every fixed \(L^p\). For sign/Ising, L1 convergence plus a uniformly bounded higher moment gives fixed \(L^p\) convergence by interpolation. The latter does not assert a quantitative L2 rate directly from L1.

## 8. RLC16--RLC17 and the actual response functions

With \(a,b,\alpha,v\le1\), the three terms of RLC14 are bounded respectively by
\[
 2R^2b\,e^{2R^2+2R},\qquad
 Ra\,e^{R^2+3R},\qquad
 2R\sqrt\alpha\,e^{4R^2+5R+3/2}.
\]
Their sum is bounded by the stated
\(C(1+R^2)(a+b+\sqrt\alpha)e^{4R^2+5R+2}\).
The same larger envelope covers the sign/Ising comparison. Thus the constants in RLC16 suffice without optimizing them.

If \(R_N^2=o(\log(1/e_N))\), the same estimate at \(R_N+1\) tends to zero; the added radius one is harmless. Cauchy circles of radius one give every fixed transform derivative uniformly on the real window. At identically zero error the transforms already agree, so there is no logarithmic-window obstruction.

For the real pressures, every relevant transform is at least one. The differences of \(L'/L\), \(L''/L-(L'/L)^2\), and log L are consequently bounded by transform/derivative differences times factors with at most \(\exp(C(R_N+1)^2)\) growth. Cauchy's formula and the real exponential bounds provide those factors. Multiplication by t in \(H=tp'-p\) adds only a polynomial window factor. The same little-o condition absorbs all of them.

This is a legitimate comparison of actual tilted pressures, magnetizations, susceptibilities and relative entropies. It does not differentiate an order inequality, nor select an unproved zero-free complex branch of log L.

## 9. The finite-list signed-source extension

Let \(\sum_i|b^{(i)}_x|\le w_x\). The common four-process coupling controls every sign/Ising difference in the same normalization by \(2\alpha(w)\).

For a single real b, write \(b=b_+-b_-\). Cauchy--Schwarz at fields \(2t\) and \(-2t\), followed by the positive-source exponential bounds, gives
\[
 E_{P_T}e^{tM_b/\sqrt V}
 \le\exp\!\left[
 \alpha(|b|)|t|
 +\frac{V_{\mu_J}(b_+)+V_{\mu_J}(b_-)}Vt^2
 \right].
\]
The two variance terms sum to at most \(V_{\mu_J}(w)\): all zero-field correlations are nonnegative and \(b_++b_-\le w\). This yields the stated variance proxy \(2v(w)\), with the coefficient of the linear term unchanged. Signed-source radial mean and conditional variance errors are bounded by the same envelope a and b.

For bounded complex parameters, set \(U\) to the sum of the absolute values of all finitely many coupled source variables. Hölder at finitely enlarged parameters controls \(Ee^{qU}\). Telescope the difference of multivariate exponentials. Each term is bounded by a source difference times this common exponential; weighted Cauchy--Schwarz as in Section 6 makes it vanish. The continuous/sign contribution is handled by the same construction and RS bounds. The variables are coupled jointly, not by inconsistent pairwise couplings.

This proves local uniform joint-transform convergence and every fixed mixed moment by multidimensional Cauchy formulas. The finite list, common reference normalization, nonnegative envelope and RLC15 are explicit hypotheses. No arbitrary Schwartz-family or distribution-valued limit is concluded.

## 10. RLC18--RLC20: the actual critical small-field modulus

I independently opened the primary [ADCS preprint, arXiv:1311.1937v3](https://arxiv.org/pdf/1311.1937v3). The actual extracted definitions (1.1)--(1.4), C1--C4, Theorem 1.2, Corollaries 1.4--1.5 and adjacent nearest-neighbor applicability discussion were read. This is a targeted primary scope check, not a new reading of the full 33-page proof.

The Hamiltonian there contains \(-h_{\rm Ham}\sum_x\sigma_x\), and the probability has exponent \(-\beta H\). Thus RLC's exponent field h corresponds to \(h_{\rm Ham}=h/\beta_c\), exactly as stated. Its positive-field limit is the plus state; the stated nearest-neighbor three-dimensional critical-continuity result makes that limiting magnetization zero. No quantitative rate follows from this use. No fresh proof audit of the underlying infinite-current argument is claimed.

For finite H and \(\varepsilon\ge0\), adding missing sites at the same nonnegative field and increasing the pair coefficients increases each original Ising magnetization by GKS. Exhaustion gives
\[
 E_{\mu_{J,\varepsilon{\bf1}}}\sigma_x\le m_c(\varepsilon),
 \qquad
 \alpha\le (W/\sqrt V)m_c(B\delta_T).
\]
At \(\varepsilon=0\), both sides are zero in the stated critical prescription. With V the infinite free-state source variance, coupling/source comparison gives \(v\le1\). This is independent of the containing depth.

RS23--RS24 explicitly display the original retained diagonal, full finite source support, all-real-N convention and \(W,Q,V,\chi\) scales. Substituting them and \(s\asymp T\), \(\epsilon_T,\delta_T=O(T^{-1})\) gives all three RLC20 errors. In particular the square-root factor is \(\sqrt{N^3/\chi_{\lceil N\rceil}}\), not \(N^3/\sqrt{\chi}\).

The nonquantitative choice \(T_n\ge n^8\) with \(m_c(C/T_n)\le n^{-8}\) is legitimate because the actual modulus tends to zero; T can be increased recursively. With \(T_N=T_{\lceil N\rceil}\) and \(\chi_n\ge1\), all three errors vanish for the whole real mesh. It is an existence choice of source-dependent T, with no polynomial upper bound on T_n. The source and field convention do not depend on the outer graph.

I requested that the source-scale citation point to the actual displayed RS23--RS24 and CCR7/MT29 interfaces rather than describe magnetic-scale.md as displaying Q_N, which it does not. The author made that provenance correction and explicitly noted the direct positive-plateau/compact-support count for the two-sided W,Q bounds. The final source paragraph was reread; no mathematical change was needed.

## 11. Fixed-T tightness and no atom at a continuous-coordinate zero

The thermodynamic statement is restricted to zero-exterior approximants of the unmodified nearest-neighbor interaction with the retained diagonal \(d_x=6\beta_c\). It does not assert the same limiting law for an exhaustion with persistent deleted internal bonds.

At fixed allowed T, RLC13 for a coordinate source with reference V=1 gives a bound independent of the containing graph: \(v=1\), \(\alpha\le1\), and a,b depend only on T,B,D. Hence all coordinate exponential moments are uniformly bounded. Hölder gives uniform exponential moments of every fixed finite linear combination. Local tightness of the joint continuous/sign/four-process laws follows; the spin coordinates are compact.

The possible discontinuity of sign at zero is addressed quantitatively. The actual one-coordinate conditional density has the displayed form
\[
 Z(b_x)^{-1}|z|^T e^{-(T+d_x)z^2/2+b_xz}.
\]
For \(|b_x|\le L\), its denominator is at least the zero-tilt integral by evenness and cosh positivity. Uniformity over \(|d_x|\le D\) follows by using the coefficient \(T+D\) in that lower integral. On \(|z|<\eta\le1\), its numerator is at most
\(2e^L\eta^{T+1}/(T+1)\).
Thus the conditional small-ball bound is uniform in volume.

Moreover
\[
 E|b_x|^2
 =E\left|\sum_yJ_{xy}\phi_y\right|^2
 \le B^2\sup_yE\phi_y^2
 \le B^2m_2.
\]
Chebyshev gives the additional \(B^2m_2/L^2\) term. For every limiting marginal, Portmanteau for the open interval \((-\eta,\eta)\) gives the same upper bound. First send \(\eta\downarrow0\), then \(L\to\infty\), to obtain zero mass at the origin.

Consequently the sign map is almost surely continuous at every limiting coordinate. The joint limiting S is the actual sign of phi. No auxiliary nonpercolation, atomless-law assumption, or fixed-T uniqueness is needed.

## 12. The finite-set DLR passage and order of limits

For a fixed finite set \(\Lambda\), the conditional kernel depends on only finitely many exterior neighbor coordinates. Once the containing set includes \(\Lambda\) and its neighbors, its kernel is exactly the original nearest-neighbor zero-exterior kernel with the retained diagonal. No boundary-degree diagonal is substituted.

For bounded continuous interior observables, the kernel is continuous in those boundary coordinates. On every compact boundary set, the interior quadratic form remains uniformly coercive, and a Gaussian times a polynomial dominates the integrand after the bounded linear boundary field is absorbed. The denominator is positive and continuous, hence bounded away from zero on compact sets. This proves continuity of the normalized kernel, not only its unnormalized numerator.

The finite DLR identity can therefore be passed against bounded continuous exterior cylinders under local weak convergence. Both sides are bounded. Standard monotone-class/uniqueness-of-measures extensions give the full finite-set DLR identities. This argument requires neither a specification for arbitrary sign marginals nor a uniqueness theorem for radial Gibbs states.

The \(\sigma^0\) marginal has the prescribed ordinary critical free exhaustion limit. Uniform exponential moments give uniform integrability for every fixed source polynomial and complex exponential in the joint limit, so the already uniform finite-source transform comparisons pass. Coupling inequalities and weighted errors pass in the same finite-coordinate limits.

The order is fixed T and fixed finite source, then the thermodynamic limit; after that, choose T_N for growing finite sources. Since the bounds hold for every subsequential zero-exterior limit and do not contain the outer volume, different choices of auxiliary limiting states do not change the comparison conclusion. No claim is made for every possible radial Gibbs state, or about an auxiliary critical phase boundary.

## 13. Remaining assertions and exact mathematical boundary

Under RLC15, local uniform entire-transform differences tend to zero. Thus an independently established limit for any of the three actual probes is shared by the others. The theorem does not create such a limit. If \(v_N\to1\), Cauchy's formula gives convergence of second moments to one for all three probes. Replacing the common reference scale by each actual standard deviation then preserves every fixed compact-transform limit.

Rouche transport needs an explicit contour on which the comparison error is below the reference transform's minimum modulus. RLC14 supplies an error, not that lower contour modulus or a bounded zero location. An entire Gaussian limit remains compatible with all statements.

The proof pays the old sign-law comparison by a real Ising small-field modulus and supplies the formerly conditional RS17 exponential-moment input when RLC20 is paid. It contains no positive lower fourth amplitude, radial/noninteger-T Lee--Yang theorem, auxiliary phase-stability theorem, critical equation of state, pure-power normalization, full Schwartz field limit, OS completion or conformal covariance.

The author's read-only peer radial-phase comparison is not a premise. I did not newly read its RP/GC/RE/FSS/Wells ancestry, and the author's source-reading record does not become mine. The proof audited here stands on the finite RS interface, classical finite Ising inequalities and the targeted original critical-continuity scope recorded above.

## 14. Verification cost and disposition

All mathematical reconstruction was analytic. No numerical program, graph enumeration, old diagnostic or previous checker was executed. Metadata code only read byte identities, checked control bytes and reconstructed the initial hash after reversing the author's two scope/provenance clarifications. The author's source files were not edited by this reviewer.

**Final disposition: PASS, with both requested scope/provenance clarifications completed and no unresolved mathematical revision.** The final manuscript identity is verified above. This adds one RLC nonauthor review and no ancestor or PC review vote. The original conformal-limit problem remains open.
