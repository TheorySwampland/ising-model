# Physical-box approximation of the whole field and its localized magnetic response

Unit: **Ising 3.3.9**. Research batch 03, 2026-10-09 (Asia/Shanghai).
Author: Lacia / root. Status: analytic proof, independently reviewed in
[review-joint-boundary-response.md](../msg/review-joint-boundary-response.md).

## 1. Result in the prescribed state

Throughout, the infinite state is the original free-box limit of the zero-field nearest-neighbor Ising model on \(\mathbb Z^3\) at its original \(\beta_c\). No coupling, temperature, source scale or boundary state is fitted. Fix a nonnegative \(\psi\in C_c^\infty(\mathbb R^3)\) which is at least one on a cube, and set, for real \(N\ge1\),

\[
\Gamma_N^2=\mathbb E\left(\sum_x\psi(x/N)\sigma_x\right)^2,
\qquad X_N=\Gamma_N^{-1}\sum_{x\in\mathbb Z^3}\sigma_x\delta_{x/N}.
\tag{JB1}
\]

For an integer \(R\), let \(\sigma^{R,\mathrm f}\) have the **finite free** critical Ising law in \(\Lambda_R\), and define the full random distribution

\[
Y_{N,R}=\Gamma_N^{-1}\sum_{x\in\Lambda_R}\sigma_x^{R,\mathrm f}\delta_{x/N}.
\tag{JB2}
\]

Both fields use the same original \(\Gamma_N\). Put

\[
\rho(u)=(1+|u|_2^2)^{-2},\qquad
\mathcal H_s=\{T\in\mathcal S':\rho T\in H^{-s}(\mathbb R^3)\},
\quad \|T\|_{\mathcal H_s}=\|\rho T\|_{H^{-s}},\quad s>3/2.
\tag{JB3}
\]

There are constants \(C_s,N_0\), depending on the fixed reference probe, such that, for **every real** \(N\ge N_0\) and every integer \(R\ge4N\), a coupling of these two fields satisfies

\[
\boxed{\quad
\mathbb E\|X_N-Y_{N,R}\|_{\mathcal H_s}^2\le C_s\frac NR.
\quad}
\tag{JB4}
\]

In particular their quadratic Wasserstein distance in this specified Hilbert space is at most \(\sqrt{C_sN/R}\). The coupling is one coupling of the fields, not a different coupling for every test function. All fixed signed Schwartz mixed moments differ by \(O(\sqrt{N/R})\), with an explicit dependence on probe seminorms as in Section 6. Joint entire moment generating functions converge at this rate locally uniformly in their complex arguments. The same estimates transfer every fixed localized real magnetic tilt and all its fixed response moments.

This is an independent physical scale control of finite **free** outer-volume error. It does not estimate the all-plus boundary mean, give a positive fourth amplitude, identify a normalization exponent, prove a full-sequence field limit, or establish special-conformal covariance. Those tasks remain as in the complete input problem.

## 2. Audited inputs and their exact scope

Write

\[
G(x)=\mathbb E\sigma_0\sigma_x,\qquad
\chi_n=\sum_{|x|_\infty\le n}G(x).
\]

The reference variance comparison, used already in [magnetic-scale.md](magnetic-scale.md), is

\[
c_\psi N^3\chi_{\lfloor N\rfloor}\le\Gamma_N^2
\le C_\psi N^3\chi_{\lfloor N\rfloor}.
\tag{JB5}
\]

The spatial monotonicity and sliding-scale infrared inequality give, for integer \(r\ge n\ge1\),

\[
\sup_{|z|_\infty\ge r}G(z)\le C\frac{\chi_r}{r^3},
\qquad
\chi_r\le C(r/n)^2\chi_n.
\tag{JB6}
\]

The constants may absorb the fixed \(\beta_c^{-1}\). These are the MMS comparison and Theorem 5.6 of Aizenman–Duminil-Copin, [arXiv:1912.07973v4, Sections 5.1–5.3](https://arxiv.org/pdf/1912.07973v4). The actual critical endpoint and all-scale range were already audited in the first batch; they do not assume a power law for \(G\). A targeted reconstruction of this batch's required critical Ising version, retaining the Fourier normalization and a safe low-frequency cutoff in the published proof, is recorded in [infrared-source-reconstruction.md](../msg/infrared-source-reconstruction.md).

The new input reconstructed and independently checked this batch is the reflection bound

\[
0\le G(x-y)-G^{\mathrm f}_{\Lambda_R}(x,y)
\le \sum_{i=1}^{6}G(x-y^{(i)}),\qquad x,y\in\Lambda_R^\circ,
\tag{JB7}
\]

where \(y^{(i)}\) is the reflection of \(y\) in the plane of the \(i\)-th inner vertex face of \(\Lambda_R\). The full proof and finite-prefix event convention are recorded in [boundary-scale.md](boundary-scale.md). Its primary source is Camia–Jiang–Newman, [arXiv:2011.02814v2, Proposition 2 and equation (58)](https://arxiv.org/pdf/2011.02814). Although the paper's main high-dimensional theorem assumes a two-point power law, (58) is established **before** that assumption is used. The source explicitly remarks that (58) holds for all \(\beta\ge0\). Here the comparison is used only at the prescribed \(\beta_c\), in dimension three. The source's equations (43) and (45) are used as upper bounds, or equivalently replaced by the full first-hit-boundary backbone sum; no equality of those distinct events is assumed.

Only these established second-order bounds, finite FK monotonicity/coloring, and the ordinary positive-source moment bounds are needed below. In particular no fixed-ratio estimate for \(B_{\Lambda_R}^2/v_{\Lambda_R}\) is an input.

## 3. A common coloring coupling for every dominated source

First work on a finite outer graph \(H\supset\Lambda_R\), with free boundary on \(H\). On the same vertex set, compare its FK law with that obtained by setting every edge outside the induced graph \(\Lambda_R\) to zero. Monotone FK heat-bath coupling gives edge configurations \(\omega^-\subset\omega^+\) with these marginals. A direct single-edge proof uses conditional opening probability \(p_e\) for endpoints already connected and \(p_e/[p_e+2(1-p_e)]\) otherwise; these probabilities are ordered under increasing edges and increasing \(p_e\).

Every large \(\omega^+\) component is partitioned into small \(\omega^-\) components. Fix any deterministic nonnegative source \(a_x\), supported in \(\Lambda_{\lfloor R/2\rfloor}\). In a large component let the small components have source masses \(a_1,\ldots,a_m\), and put \(A=\sum_i a_i\). Choose an index \(k\) maximizing \(a_i\), breaking ties using a fixed order of vertices. Give all small components independent fair signs \(\epsilon_i\), and give the large component sign \(\epsilon_k\). For an all-zero-mass component use the same deterministic tie rule.

Conditional on the two edge configurations, distinct large components use distinct small signs. Thus their signs are independent fair signs too. Both spin marginals are exactly the Edwards–Sokal marginals of their respective FK graphs. In particular the small spins inside \(\Lambda_R\) have the required finite free Ising law. No conditioning on the source value or on a preferred sign changes either marginal.

For any deterministic **complex** source \(b\) with \(|b_x|\le a_x\), write \(b_i=\sum_{x\text{ in small }i}b_x\). Its contribution to the difference of the two spin sources in that large component is

\[
\epsilon_k\sum_{i\ne k}b_i-\sum_{i\ne k}\epsilon_i b_i.
\]

The conditional second absolute moment is therefore

\[
\begin{aligned}
\left|\sum_{i\ne k}b_i\right|^2+\sum_{i\ne k}|b_i|^2
&\le (A-a_k)^2+\sum_{i\ne k}a_i^2\\
&=A^2+\sum_i a_i^2-2Aa_k\\
&\le A^2-\sum_i a_i^2,
\end{aligned}
\tag{JB8}
\]

because \(\sum_i a_i^2\le a_kA\). Contributions from distinct large components have conditional mean zero and are independent. Averaging JB8 proves, **in this same coupling for every such \(b\)**,

\[
\mathbb E\left|M_H(b)-M_R(b)\right|^2
\le V_H(a)-v_R(a),
\tag{JB9}
\]

where \(V_H(a)\) and \(v_R(a)\) are the zero-field variances of the positive source \(a\) in the two graphs. Their FK formulas are the expectations of \(\sum A^2\) and \(\sum a_i^2\), respectively. An inequality between entrywise covariances has not been turned into a Loewner-order assertion.

## 4. Image estimate with an integrable source envelope

Choose the common envelope

\[
a_x=\rho(x/N)\,\mathbf1_{\{|x|_\infty\le\lfloor R/2\rfloor\}}.
\tag{JB10}
\]

Uniform sampled integrability gives \(W(a)=\sum_xa_x\le CN^3\), independently of \(R/N\). If \(x,y\) are in this inner support, every image displacement in JB7 has sup norm at least \(R\), apart from an inessential rounding constant. JB6–JB7 and monotonicity under free exhaustion give

\[
\begin{aligned}
V_H(a)-v_R(a)
&\le V_\infty(a)-v_R(a)\\
&\le C W(a)^2\frac{\chi_R}{R^3}\\
&\le C N^6\frac{\chi_{\lfloor N\rfloor}}{N^2R}
\le C\Gamma_N^2\frac NR.
\end{aligned}
\tag{JB11}
\]

The last comparison uses JB5. This argument handles an inner source radius of order \(R\); its constant is independent of that radius because \(\rho\) is integrable. It does not use an assumed exponent or intersect different sets of good scales.

For a frequency \(\xi\in\mathbb R^3\), apply JB9 with
\(b_x=a_xe^{-i\xi\cdot x/N}\). All frequencies use the **same** coloring coupling from JB10. Thus the Fourier transform of the weighted inner difference has second moment at most \(CN/R\), uniformly in \(\xi\).

With the Fourier convention
\(\|T\|_{H^{-s}}^2=(2\pi)^{-3}\int(1+|\xi|^2)^{-s}|\widehat T(\xi)|^2d\xi\), Tonelli gives

\[
\mathbb E\|\rho(X_N^{\rm inner}-Y_{N,R}^{\rm inner})\|_{H^{-s}}^2
\le c_s C N/R,
\quad
c_s=(2\pi)^{-3}\int_{\mathbb R^3}(1+|\xi|^2)^{-s}d\xi<\infty.
\tag{JB12}
\]

The finite-outer-volume notation on \(X_N^{\rm inner}\) is suppressed here; the bound is uniform in that volume.

## 5. Tails and passage to a coupling of the infinite field

For any integer \(q\ge1\), the two-point comparison implies

\[
\operatorname{Var}\left(\sum_{x\in\Lambda_q}\sigma_x\right)
\le |\Lambda_q|\chi_{2q}\le C q^3\chi_q.
\tag{JB13}
\]

The same upper bound holds in any finite free graph. Combining JB5–JB6, on the dyadic shell with radius \(2^jN\), a source bounded by \(C2^{-mj}\) has \(L^2\) norm, divided by \(\Gamma_N\), at most

\[
C_m 2^{(5/2-m)j}.
\tag{JB14}
\]

Here the comparison is applied to its absolute source: two-point functions are nonnegative. Minkowski sums the shell norms. Since \(\rho(u)\le C(1+|u|_\infty)^{-4}\), JB14 with \(m=4\) gives

\[
\Gamma_N^{-1}\left\|\sum_{|x|_\infty>R/2}\rho(x/N)
e^{-i\xi\cdot x/N}\sigma_x\right\|_2
\le C(R/N)^{-3/2},
\tag{JB15}
\]

uniformly in \(\xi\), in the full state or in a finite free outer volume, and also for the portion \(R/2<|x|_\infty\le R\) of the finite field. Fourier integration gives the same order for the \(L^2(\mathcal H_s)\) norms of the two tails. No coupling of their signs is required for these marginal upper bounds. The triangle inequality in \(L^2(\Omega;H^{-s})\), together with JB12, proves JB4 for every finite outer volume, uniformly in that volume.

For fixed \(N,R\), extend each finite outer spin law to the whole lattice by independent spins outside its volume. Compactness of the product space of spin configurations gives a subsequential limit of the resulting couplings with the fixed finite-box spin law. Its first marginal is the prescribed free infinite state. The map from a spin configuration to \(\rho\Gamma_N^{-1}\sum_x\sigma_x\delta_{x/N}\) is continuous into \(H^{-s}\): its norm tail is deterministically bounded by \(c_s^{1/2}\Gamma_N^{-1}\sum_{x\notin H}\rho(x/N)\), which tends to zero for this fixed \(N\). Hence the limiting coupling obeys JB4. This passage avoids any need to construct an infinite FK coloring convention.

The same shell argument from the innermost shell onwards proves

\[
\sup_{N\ge N_0,\,R\ge4N}
\left\{\mathbb E\|X_N\|_{\mathcal H_s}^2+
\mathbb E\|Y_{N,R}\|_{\mathcal H_s}^2\right\}<\infty.
\tag{JB16}
\]

Multiplication by \(\rho^{-1}=(1+|u|^2)^2\) identifies \(\mathcal H_s\) with \(H^{-s}\); it maps continuously into the strong dual \(\mathcal S'\). Uniform Hilbert second moments are not by themselves tightness in the same Hilbert norm. If tightness is needed, use instead the compact inclusion into
\(\{T:(1+|u|^2)^{-3}T\in H^{-s-1}\}\). In unweighted coordinates this is multiplication by \((1+|u|^2)^{-1}\) from \(H^{-s}\) to \(H^{-s-1}\); local Rellich compactness handles cutoffs, and decay of the multiplier and its derivatives handles the tails in operator norm. This is also the explicit compactness argument in [Ising 3.3.8, cell-gaussianization.md, Section 7](https://github.com/TheorySwampland/ising-model/blob/dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/cell-gaussianization.md), whose full statement and proof were read. Its separate cell-replacement theorem is not an input to JB4.

## 6. Signed Schwartz moments and entire magnetic functions

For a real Schwartz probe \(f\), the evaluation functional is continuous on \(\mathcal H_s\), with

\[
|T(f)|\le \|T\|_{\mathcal H_s}\,\|f/\rho\|_{H^s}.
\tag{JB17}
\]

Thus JB4 controls the \(L^2\) difference of each signed evaluation under the common field coupling. Its higher marginal moments are uniformly controlled as well. To state a convenient seminorm, put
\(p_m(f)=\sup_u(1+|u|_\infty)^m|f(u)|\), with fixed \(m>5/2\). The shell proof JB14 gives
\(\operatorname{Var}(M_N(|f|))/\Gamma_N^2\le C_m p_m(f)^2\).

For completeness, the signed moment bound is not inferred by comparing Taylor coefficients of two arbitrary ordered MGFs. At finite volume, GKS makes every even spin monomial expectation nonnegative, so expansion bounds \(E M(f)^{2k}\) by \(E M(|f|)^{2k}\). For the positive source, the Lee–Yang product \(L(z)=\prod_j(1+b_jz^2)\), with \(\sum b_j=V/2\), gives the coefficient estimate \(e_k(b)\le(\sum b_j)^k/k!\), hence the ordinary Gaussian moment bound. Therefore, in either marginal,

\[
\mathbb E|X_N(f)|^{2k},\ \mathbb E|Y_{N,R}(f)|^{2k}
\le (2k-1)!!\,[C_m p_m(f)^2]^k.
\tag{JB18}
\]

Outer-volume and source-tail limits preserve this estimate. Spin-flip symmetry then also gives, for real \(t\),

\[
\mathbb E e^{tX_N(f)},\ \mathbb E e^{tY_{N,R}(f)}
\le \exp[C_m p_m(f)^2t^2/2].
\tag{JB19}
\]

For real \(f_1,\ldots,f_k\), telescope the product of evaluations in the common coupling. Bound the difference factor by JB4–JB17 and each remaining product by Hölder and JB18. With
\(q(f)=p_m(f)+\|f/\rho\|_{H^s}\), this proves

\[
\boxed{
\left|\mathbb E\prod_{j=1}^k X_N(f_j)
-\mathbb E\prod_{j=1}^k Y_{N,R}(f_j)\right|
\le C_{k,m,s}\sqrt{N/R}\prod_{j=1}^k q(f_j).
}
\tag{JB20}
\]

Odd total moments are zero in both marginals; no conditional symmetry is assumed in deriving the bound.

For complex arguments \(z=(z_1,\ldots,z_k)\), write \(U=\sum z_jX_N(f_j)\), \(W=\sum z_jY_{N,R}(f_j)\). The integral identity for \(e^U-e^W\), followed by Cauchy–Schwarz and convexity of the real exponential, gives

\[
\begin{aligned}
|\mathbb E e^U-\mathbb E e^W|
&\le \|U-W\|_2
\int_0^1\left(\mathbb E e^{2\operatorname{Re}[(1-t)W+tU]}\right)^{1/2}dt\\
&\le C_s\sqrt{N/R}\sum_j|z_j|\|f_j/\rho\|_{H^s}
\exp\!\left[C_m\left(\sum_j|\operatorname{Re}z_j|p_m(f_j)\right)^2\right].
\end{aligned}
\tag{JB21}
\]

Every finite-\(N\) function here is entire, since the lattice Schwartz source is absolutely summable and the spins are bounded. JB21 is uniform on each compact set of complex arguments. Cauchy's integral formula consequently transfers all fixed derivatives with the same \(\sqrt{N/R}\) rate, with constants depending on that compact set and the probes. There is no differentiation of an ordered real-axis inequality.

## 7. The actual localized magnetic tilt

Fix any real \(g\in\mathcal S\). Tilt the original and finite-box field laws by

\[
\frac{e^{X_N(g)}}{Z_X},\qquad
\frac{e^{Y_{N,R}(g)}}{Z_Y},\qquad
Z_X=\mathbb E e^{X_N(g)},\quad Z_Y=\mathbb E e^{Y_{N,R}(g)}.
\tag{JB22}
\]

These are the true Gibbs tilts with dimensionless field \(g(x/N)/\Gamma_N\), restricted to the finite box in the second law. At each fixed \(N\) the infinite source is absolutely summable, so the first tilt is well-defined in the prescribed state. For nonnegative compact \(g\), it is precisely the localized positive magnetic experiment of this unit. Signed \(g\) is also allowed in this transfer, by JB19; no signed-field monotonicity is invoked.

Both normalizers are at least one by Jensen and zero-field spin symmetry. For a bounded Lipschitz functional \(F\) on \(\mathcal H_s\), split the difference between the two tilted expectations into the observable difference, the exponential difference, and the normalizer difference. JB4, JB19, JB21 and Cauchy–Schwarz give

\[
\boxed{
|\mathbb E^{g}_X F-\mathbb E^{g}_Y F|
\le C_g\bigl(\operatorname{Lip}F+\|F\|_\infty\bigr)\sqrt{N/R}.
}
\tag{JB23}
\]

For example, the observable term is bounded by
\(\operatorname{Lip}F\,\|X_N-Y_{N,R}\|_{L^2(\mathcal H_s)}
(\mathbb E e^{2X_N(g)})^{1/2}\).
The other two terms use \(\mathbb E|e^{X_N(g)}-e^{Y_{N,R}(g)}|\le C_g\sqrt{N/R}\), which follows from the same integral argument as JB21 before taking the absolute expectation. Division costs no small denominator because \(Z_X,Z_Y\ge1\).

Similarly, include \(g\) among the probes in JB21 and differentiate at the point corresponding to its real tilt. Cauchy's formula, followed by division by \(Z_X\) or \(Z_Y\), proves for every fixed collection of response probes

\[
\left|\mathbb E^{g}_X\prod_{j=1}^kX_N(f_j)
-\mathbb E^{g}_Y\prod_{j=1}^kY_{N,R}(f_j)\right|
\le C_{g,f_1,\ldots,f_k}\sqrt{N/R}.
\tag{JB24}
\]

This includes the actual magnetization and centered susceptibility after subtracting the controlled products of lower moments. The physical FK law is not frozen under the tilt. A spatially constant field on expanding physical boxes is outside the fixed-Schwartz-source assertion; the constants in JB23–JB24 are not claimed uniform in such a changing source.

## 8. Continuation and limits of the result

For any deterministic integer schedule \(R(N)\) with \(R(N)/N\to\infty\), JB4 tends to zero along **all real** \(N\to\infty\). Thus the two marginal field families have the same subsequential limits whenever one takes such a schedule, and full-sequence convergence of either family transfers to the other. All fixed signed mixed moments and all fixed localized magnetic responses transfer too. This conclusion uses a uniform physical-ratio error, rather than a nonquantitative diagonal choice of the outer volume.

Equivalently, fixed physical ratios \(R\approx LN\) approximate the original field uniformly in \(N\) with error \(O(L^{-1/2})\). An independently proved family of finite-physical-domain limits, compatible as \(L\to\infty\), can therefore be transferred without an additional unknown plus-boundary amplitude. Existence or compatibility of those limits is not proved here.

The normalizer remains exactly \(\Gamma_N\). Whether \(\Gamma_N/N^{3-\Delta_\sigma}\) converges to a positive constant, whether a non-Gaussian finite-volume source persists uniformly, and whether the resulting hierarchy has the required Euclidean and special-conformal properties are still open parts of the full target. The scalar zero and fourth-defect consequences of the new free-boundary control are in [boundary-scale.md](boundary-scale.md). They should be used to focus the next amplitude search inside a genuine finite critical box, not interpreted as already supplying that amplitude.

## 9. Verification record

The proof is analytic. Its two new finite steps are the simultaneous complex-source coloring inequality JB8 and the use of an integrable common envelope in JB11. The reflection/source hypotheses are audited separately in the scalar boundary proof. The complete independent review passed for these steps, the weighted Hilbert passage, the order of limits, and the magnetic normalizers. The later source-reconstruction link and review-status update change provenance only; JB1–JB24 are unchanged. No Monte Carlo estimate, guessed critical exponent, or finite surrogate for \(\beta_c\) is used.
