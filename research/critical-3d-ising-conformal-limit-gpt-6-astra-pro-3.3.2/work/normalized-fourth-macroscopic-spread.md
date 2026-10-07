# Macroscopic spread of the normalized fourth defect on a positive density of scales

Research batch 22, unit **Ising 3.3.2**, 2026-10-07 UTC. The model is the prescribed free, zero-field, critical nearest-neighbor Ising state on \(\mathbb Z^3\), and every observation width below is real. The original non-Gaussian conformal-limit proposition remains unresolved.

The normalized four-point defect cannot concentrate near the **full four-point diagonal at every large scale**. There is a set of real widths of lower logarithmic density at least \(5/12\) on which it assigns at least \(1/128\) mass to a fixed macroscopically spread region. Consequently at least one of the positive tempered fourth-kernel tangents obtained in batch 21 has mass off the full diagonal.

This is a consequence of the old Gaussian scale-flow mean interval, the old common-center reduction and the reviewed exponential source-tail estimate. The values \(1/6\) and \(49/144\) are not new estimates. The addition is their quantitative macroscopic-spread and kernel-support consequence. No positive lower bound for the amplitude \(B_N\), exclusion of every partial diagonal, prescribed Gaussianizing subsequence, or unique tangent is claimed.

## 1. Original source and statement

Let
\[
w_N(x)=e^{-|x|^2/(2N^2)},\qquad
V_N=E(w_N\cdot\sigma)^2,\qquad
B_N=-\kappa_4(w_N\cdot\sigma)/V_N^2>0.
\tag{MS1}
\]
Write
\[
K_4(x_1,x_2,x_3,x_4)
=-\kappa_4(\sigma_{x_1},\sigma_{x_2},\sigma_{x_3},\sigma_{x_4}),
\qquad
\mathcal K_N=V_N^2B_N.
\]
The finite switching formula, passed through the free-state spin correlations at each fixed tuple, gives \(0\le K_4\le2\), with every repeated label retained and \(K_4(x,x,x,x)=2\). The actual ordered four-source probability is
\[
\Pi_N(x_1,x_2,x_3,x_4)
=\frac{\prod_{i=1}^4w_N(x_i)\,K_4(x_1,x_2,x_3,x_4)}
       {\mathcal K_N}.
\tag{MS2}
\]
It is a defect-weighted endpoint law. It is not the unconditioned sourced-plus-vacuum component law controlled by the weighted-clock theorem.

Define the translation-invariant relative radius and its mean by
\[
U_N=\frac1{4N^2}\sum_{1\le i<j\le4}|X_i-X_j|^2
=\frac1{N^2}\sum_{i=1}^4|X_i-\overline X|^2,\qquad
q_N=E_{\Pi_N}U_N.
\tag{MS3}
\]
For a measurable set \(E\) of widths, write
\[
\underline d_{\log}(E)
=\liminf_{T\to\infty}\frac1{T-t_0}
\int_{t_0}^T\mathbf1_E(e^t)\,dt.
\tag{MS4}
\]
Changing a finite lower endpoint has no effect.

**Theorem.** For every \(0<a<59/12\), put \(E_a=\{N\ge N_0:q_N\ge a\}\). Then
\[
\boxed{\underline d_{\log}(E_a)
\ge\frac{59/12-a}{9-a}.}
\tag{MS5}
\]
In particular \(\underline d_{\log}(E_2)\ge5/12\). At every \(N\in E_2\),
\[
\boxed{\Pi_N(U_N\ge1)\ge\frac1{128}.}
\tag{MS6}
\]
Thus at least this mass has one endpoint pair at Euclidean distance at least \(\sqrt{2/3}\,N\).

Let \(\mathfrak T_N\) be the batch-21 normalized positive four-kernel measure,
\[
\mathfrak T_N
=\frac1{V_N^2B_N}
\sum_{x_1,\ldots,x_4}K_4(x_1,\ldots,x_4)
\delta_{(x_1/N,\ldots,x_4/N)}.
\tag{MS7}
\]
There is an unbounded sequence of widths in \(E_2\) and a further subsequence along which \(\mathfrak T_N\) converges on Schwartz tests to a nonzero positive tempered measure \(\mathfrak T\), and
\[
\boxed{
\int_{\{U(u)\ge1\}}\prod_{i=1}^4g(u_i)\,
\mathfrak T(du_1\cdots du_4)\ge\frac1{128},
\quad
U(u)=\frac14\sum_{i<j}|u_i-u_j|^2,\quad
g(u)=e^{-|u|^2/2}.}
\tag{MS8}
\]
The full diagonal is \(D_{\rm full}=\{u_1=u_2=u_3=u_4\}=\{U=0\}\). Therefore \(\mathfrak T\) is not supported on \(D_{\rm full}\).

## 2. Exact common-center identity for the actual law

Put \(v_1=0\), \(v_j=x_j-x_1\), \(\bar v=\frac14\sum_i v_i\), and
\[
\mathcal R(v)=\sum_{i=1}^4|v_i-\bar v|^2
=\frac14\sum_{i<j}|v_i-v_j|^2.
\]
The change of variables \(x_i=a+v_i\) is exact on ordered lattice tuples. Translation invariance and Gaussian square completion give
\[
\mathcal K_N
=\sum_{v_2,v_3,v_4}
K_4(0,v_2,v_3,v_4)e^{-\mathcal R(v)/(2N^2)}
\Theta_N(\bar v),
\quad
\Theta_N(b)=\sum_{a\in\mathbb Z^3}
e^{-2|a+b|^2/N^2}.
\tag{MS9}
\]
Conditional on the relative tuple under \(\Pi_N\), the common translate has exactly the discrete Gaussian weight in \(\Theta_N\). It is not replaced by a continuous center.

The full Poisson expansion is
\[
\Theta_N(b)
=\left(\frac\pi2\right)^{3/2}N^3
\left[1+\sum_{m\ne0}
e^{-\pi^2N^2|m|^2/2}e^{2\pi i m\cdot b}\right].
\tag{MS10}
\]
For every sufficiently large real \(N\), the nonzero-mode sum and its logarithmic derivative are bounded uniformly in \(b\) by \(Ce^{-cN^2}\) and \(CN^2e^{-cN^2}\). The denominator is uniformly away from zero. Hence
\[
\partial_{\log N}\log\Theta_N(b)=3+\zeta_N(b),
\qquad
\sup_b|\zeta_N(b)|\le Ce^{-c'N^2}.
\tag{MS11}
\]
The left side is the conditional mean of \(4|a+b|^2/N^2\). On the other hand, direct differentiation of the original positive source sum gives
\[
\partial_{\log N}\log\mathcal K_N
=E_{\Pi_N}\sum_i|X_i|^2/N^2.
\]
The Gaussian sums and derivatives converge absolutely on every compact positive interval of widths: \(K_4\le2\) suffices for domination. Splitting total radius into common-center and relative parts yields
\[
\boxed{\partial_{\log N}\log\mathcal K_N
=3+q_N+\xi_N,\qquad
|\xi_N|\le Ce^{-cN^2}.}
\tag{MS12}
\]
The expectation defining \(\xi_N\) is under the true relative-tuple marginal, including its \(\Theta_N\) factor. Its uniform bound uses MS11, so no change of endpoint law or relative-normalizer estimate is hidden in this formula.

To compare explicitly with the old rooted relative law in UD4–UD7, let \(\widehat\Pi_N\) have weights proportional to \(K_4(0,v)e^{-\mathcal R(v)/(2N^2)}\), without \(\Theta_N\). If \(a_N(v)=\Theta_N(\bar v)/[(\pi/2)^{3/2}N^3]-1\), the actual relative marginal has density
\[
\frac{d\Pi_N^{\rm rel}}{d\widehat\Pi_N}(v)
=\frac{1+a_N(v)}{1+E_{\widehat\Pi_N}a_N},
\qquad
\left\|\frac{d\Pi_N^{\rm rel}}{d\widehat\Pi_N}-1\right\|_\infty
\le Ce^{-cN^2}.
\tag{MS12a}
\]
The rooted normalizer is at least two, and \(K_4\le2\); the nine-dimensional Gaussian sum therefore bounds \(E_{\widehat\Pi_N}(\mathcal R/N^2)\) by \(CN^9\). Multiplying this polynomial bound by the displayed relative error shows that the old rooted relative mean and \(q_N\) differ by at most \(Ce^{-c'N^2}\). Thus neither the old UD7 mean nor its law is silently identified with the full \(\Pi_N\) mean. The direct conditional-center proof of MS12 already supplies the identity needed here.

## 3. The credited scale-flow mean interval forces spread

Use the old notation \(d_N\) for the nonnegative fourth gradient response. Concretely, for \(X_N(a)=V_N^{-1/2}\sum_xw_N(x-a)\sigma_x\), it is
\[
d_N=-\sum_{i=1}^3
\kappa_4\bigl(N\partial_{a_i}X_N(0),
N\partial_{a_i}X_N(0),X_N(0),X_N(0)\bigr).
\]
Its nonnegativity is the retained fixed-pair Hessian theorem, not entrywise four-point negativity applied to signed gradient weights.

The already proved raw fourth-defect flow is
\[
\partial_{\log N}\log\mathcal K_N
=12-12\frac{d_N}{B_N}+\frac{e_N}{B_N},
\qquad |e_N|\le Ce^{-cN}.
\tag{MS13}
\]
The retained actual-model estimate
\(N^{3/4}\log(2+N)B_N\to\infty\)
makes \(e_N/B_N\) absolutely integrable against \(dN/N\).

The exact old law-flow proof, §6, equations (6.2a)–(6.3), gives
\[
\frac16\le
\liminf_{T\to\infty}\frac1{T-t_0}
\int_{t_0}^T\frac{d_{e^t}}{B_{e^t}}\,dt
\le
\limsup_{T\to\infty}\frac1{T-t_0}
\int_{t_0}^T\frac{d_{e^t}}{B_{e^t}}\,dt
\le\frac{49}{144}.
\tag{MS14}
\]
The upper constant uses the old \(V_N/N^{13/3}\to\infty\) and Binder lower bound; the lower constant uses \(V_N\le CN^5\) and \(B_N\le2\). Neither numerical endpoint is improved or newly attributed here.

Combining MS12 and MS13 gives, for the actual endpoint mean,
\[
q_N=9-12\frac{d_N}{B_N}+\eta_N,\qquad
\eta_N=\frac{e_N}{B_N}-\xi_N,\qquad
\int_{N_0}^\infty|\eta_N|\frac{dN}{N}<\infty.
\tag{MS15}
\]
Thus \(0\le q_N\le9+|\eta_N|\), and MS14 implies
\[
\frac{59}{12}
\le\liminf_{T\to\infty}\frac1{T-t_0}
\int_{t_0}^Tq_{e^t}\,dt
\le\limsup_{T\to\infty}\frac1{T-t_0}
\int_{t_0}^Tq_{e^t}\,dt
\le7.
\tag{MS16}
\]
The lower endpoint is \(9-12(49/144)=59/12\).

The function \(q_N\) is continuous in \(N>0\) by the locally dominated Gaussian sums and the positive denominator, so \(E_a\) is measurable. Pointwise,
\[
q_N\le a+(9-a)\mathbf1_{E_a}(N)+|\eta_N|.
\]
Average this inequality over logarithmic scale. The averaged last term tends to zero. The lower limit in MS16 then proves MS5. For \(a=2\), the coefficient is
\((59/12-2)/(9-2)=5/12\).

## 4. A mean cannot be carried only by a vanishing far tail

The source-tail input is the already reviewed Gaussian comparison
\[
E_{\Pi_N}\exp\left(\frac14\sum_i|X_i|^2/N^2\right)\le81
\qquad(N\ge1).
\tag{MS17}
\]
For completeness its normalizer cancellation is short. With \(p_N=w_N/\sum w_N\), exact square completion gives
\[
(p_N*w_N)(x)=w_{\sqrt2N}(x)
\frac{\sum_y e^{-|y-x/2|^2/N^2}}
     {\sum_y e^{-|y|^2/(2N^2)}}.
\]
The complete one-dimensional Gaussian Fourier sums bound the ratio of the three-dimensional numerator and denominator below by \(1/3\) for \(N\ge1\), uniformly in \(x\). Therefore \(w_{\sqrt2N}\le3p_N*w_N\). The credited monotonicity and triangle inequality for the positive fourth-defect norm imply
\(\mathcal K_{\sqrt2N}\le81\mathcal K_N\).
Multiplying each original source leg by \(e^{|x_i|^2/(4N^2)}\) gives exactly this raw numerator ratio. This is MS17; no normalized Binder comparison or \(B_N^{-1}\) loss appears.

Since \(0\le U_N\le\sum_i|X_i|^2/N^2\), MS17 also bounds \(Ee^{U_N/4}\) by 81. For \(L\ge4\), the function \(u e^{-u/4}\) decreases on \([L,\infty)\), so
\[
E_{\Pi_N}[U_N;U_N>L]\le81L e^{-L/4}.
\tag{MS18}
\]
At \(L=64\) the right side is less than \(1/2\). For \(N\in E_2\), splitting below one, between one and 64, and above 64 gives
\[
2\le q_N
\le1+64\,\Pi_N(U_N\ge1)+\frac12.
\]
This proves MS6. The constants were deliberately weakened; no numerical approximation is required, since the elementary exponential series already gives \(81\cdot64e^{-16}<1/2\).

There are six endpoint pairs. If every squared pair distance were smaller than \(2N^2/3\), their sum divided by \(4N^2\) would be smaller than one. Hence the stated pair-separation consequence follows.

## 5. Passage to a normalized kernel off the full diagonal

The set \(E_2\) has positive lower logarithmic density and therefore contains an unbounded sequence. Apply the batch-21 uniform tempered-kernel compactness to any such sequence, and pass to a further subsequence. The positive measures \(\mathfrak T_N\) converge on Schwartz tests to \(\mathfrak T\), with
\[
\int \prod_i g(u_i)\,\mathfrak T(du)=1.
\]
The rescaled endpoint probabilities are exactly
\[
\mu_N(du)=\prod_i g(u_i)\,\mathfrak T_N(du).
\tag{MS19}
\]
For compactly supported continuous tests their convergence follows by smooth approximation and the uniform local mass bound. MS17 controls their tails uniformly. Thus \(\mu_N\) converge weakly as probability measures to \(\mu=\prod_i g\,\mathfrak T\), rather than merely vaguely to a subprobability.

The set \(F=\{u:U(u)\ge1\}\) is closed. The closed-set direction of the weak-convergence inequality gives
\[
\mu(F)\ge\limsup_N\mu_N(F)\ge1/128.
\]
This is MS8. It is compatible with simultaneous continuum translations and cubic symmetries of \(\mathfrak T\); \(\mu\) itself has the original Gaussian weighting.

One may obtain a compactly supported witness separated from \(D_{\rm full}\). First choose a fixed large cube whose omitted probability under all \(\mu_N\) is below \(1/256\), using MS17. The limiting measure assigns at least \(1/256\) mass to the intersection of that cube and \(F\). Choose a nonnegative smooth cutoff which equals one on this compact set and whose support lies in \(\{U>1/2\}\). Its integral against \(\mu\) is positive. Multiplying that cutoff by \(\prod_i g\) gives a Schwartz test on \(\mathbb R^{12}\) witnessing that \(\mathfrak T\) has mass away from the full diagonal.

If \(B_N\to0\) on the complete tail, the sequence can also be chosen Gaussianizing, and this noncontact kernel is a first correction to a Gaussian field tangent in the precise batch-21 sense. If only one unspecified Gaussianizing subsequence is known, it need not meet \(E_2\). The theorem does not make that extra claim.

## 6. Remaining gap and bounded novelty comparison

Macroscopic spread means that at least one pair separates. It does not mean that all six pairs separate. A configuration with two coincident pairs can have arbitrarily large \(U\). No vanishing mass for a particular pair diagonal, or for the union of proper partial diagonals, follows from MS6–MS8.

The old complete-source separation theorem already controls near coincidences at mesoscopic radii by \(C(1+R)^3/(N^3B_N)\), with its actual ordered marks and stronger complete-Taylor versions. Those estimates and their \(N^{3/4}\)-scale consequences are not claimed new. At a fixed continuum radius \(\varepsilon N\), that bound still has the factor \(B_N^{-1}\). The present positive-density lower spread does not remove it or prove
\[
\lim_{\varepsilon\downarrow0}\limsup_{N\to\infty}
\Pi_N(|X_i-X_j|\le\varepsilon N)=0.
\]

The weighted-clock theorem supplies lower tails for original source mass in a sourced-plus-vacuum component. It has not been used to change the law in MS2 or to infer native odd-component capacity. The known useful collision comparison concerns a native component and an independent augmented component; a new macroscopic native-capacity or surviving-covariance lower estimate remains necessary on that route.

Finally, the amplitude \(B_N\) has been divided out in \(\Pi_N\) and \(\mathfrak T_N\). Their macroscopic geometry, even on a positive density of scales, need not bound \(B_N\) away from zero. The theorem supplies neither all-scale non-Gaussianity nor convergence of the normalized kernels, scalar law, pure-power amplitude or conformal hierarchy.

The bounded check for overlap read the old mean-interval proof, the common-center proof, the full source-tail proof and the complete-source separation statements and selected-index derivation. It found the source ingredients explicitly present, but not this density bound and off-full-diagonal tangent consequence. No claim of literature-wide priority is made.

| Input | Exact blob | Used portion |
|---|---|---|
| own gaussian-law-flow-gradient-energy.md | 40df2e0064ab7415e42bf4893a81209dc0cc439c | §6, (6.2a)–(6.3), the old mean interval |
| own uniform-real-tilt-cumulant-control.md | 270f374874618814535de6ba772aaec37ca1dda6 | fixed-pair sign and UD1–UD7, including relative integrable errors |
| own signed-cumulant-current-response.md | fafd932a14bc0fdf3802e24edbad2d1cff3b8357 | repeated-label switching and §5 common-center identity |
| 3.3.3 gaussian-heat-scale-bridge.md | e6ef035f99f0058436c54cf3563d6a8c9a8a991e | GHSC5–GHSC10, the constant 81 and actual endpoint law |
| own complete-source-separation.md | 88943b1c8af6720db554adff6dc7441f037b48b7 | prior mesoscopic separation, retained as existing |
| own schwartz-defect-tangent.md | 27ef8230523c78b41ca443801188119f90d42d78 | SD19–SD23, positive tempered kernel and its correction interpretation |

The peer source and pre-batch-21 own inputs above were read from the frozen main 18cfbfb38e5737cf6ed73278376a59634ab1a7a2. The batch-21 SD file is bound by its displayed blob and SHA256 119352355451b4ae3c70dffff9f93532454b38445d1d94556b9e86f4b8eabf79. No numerical fit, critical simulation or independent current-geometry assumption enters the proof.
