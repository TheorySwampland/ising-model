# Continuation of the original source across observation strength

Date: 2026-10-06. This follow-up uses the covariance-matched bounds at baseline `aa4b5d81f1a492f187cbe9f315c20b46a1846d06` and the subsequent spatial source criterion. The root entry and input documents were read in full earlier in this task. Old units remain read only. No commit is made by this route.

## Result

Convergence of the **original source posterior** to its optimal linear predictor on a nonempty open interval of positive observation strengths does propagate to every fixed finite strength, under the uniform matched marked \(W^{1,p}\) bounds already proved. Full likelihood convergence is unnecessary.

The proof retains the complete source residual when changing strength. An extra fixed isotropic Gaussian smoothing makes this residual a uniformly bounded Hilbert-valued holomorphic function of strength. Its norm vanishes on the anchor interval, hence everywhere in the connected continuation domain. The inherited backward Sobolev lemma removes the extra smoothing. This avoids identifying a source anchor with a density anchor or dropping the score term in the change-of-strength identity.

For the natural plane readout, the existing Schatten-three estimate supplies the required marked bounds when \(1/2<\Delta<2/3\). Thus the spatial criterion, if proved for every strength in a small open interval, would yield the original-source posterior theorem at every fixed finite strength in that range. The spatial modulus itself and the separate uniform microscopic boundary-saturation estimate remain unproved. No exchange of the limits in lattice mesh and observation strength is asserted.

The subsequent [auxiliary bulk-record theorem](source-filtering-anchor.md), using [matched-Hessian control](wick-hessian-control.md), establishes the original-source conclusion directly at every fixed strength under the Gaussian branch in that same range. It does not require the spatial modulus or this continuation theorem. The continuation implication proved here remains valid with its more general source-anchor hypotheses; neither route supplies uniform microscopic saturation.

## Finite setup and assumption

For each \(N\), let \(X_N\in\mathbb R^{n_N}\) be centered and let \(U_N\) be the unchanged centered source, with \(\sup_N\mathbb E U_N^4<\infty\). Write

\[
C_N=\operatorname{Cov}(X_N),\qquad
Y_{N,\alpha}=\sqrt\alpha X_N+Z,
\qquad R_{N,\alpha}=I+\alpha C_N,
\]
\[
z_{N,\alpha}=R_{N,\alpha}^{-1/2}Y_{N,\alpha},
\qquad c_N=\mathbb E[U_NX_N],\qquad
d_{N,\alpha}=\sqrt\alpha R_{N,\alpha}^{-1/2}c_N.
\tag{1}
\]

Relative to standard Gaussian measure \(\gamma_{n_N}\), let \(h_{N,\alpha}\) be the whitened output density and let

\[
g_{N,\alpha}(z)=h_{N,\alpha}(z)\mathbb E[U_N\mid z_{N,\alpha}=z],
\qquad \ell_{N,\alpha}(z)=d_{N,\alpha}\cdot z.
\]

The latter is the exact optimal linear predictor. Define the numerator residual and true prediction error by

\[
b_{N,\alpha}=g_{N,\alpha}-\ell_{N,\alpha}h_{N,\alpha},
\qquad
e_{N,\alpha}=\mathbb E[U_N\mid Y_{N,\alpha}]-\ell_{N,\alpha}(z_{N,\alpha}).
\tag{2}
\]

Assume \(\sup_N\|C_N\|<\infty\). For each fixed finite \(\alpha>0\), assume some \(p_\alpha>1\) gives

\[
\sup_N\bigl(\|h_{N,\alpha}\|_{W^{1,p_\alpha}(\gamma)}+
\|g_{N,\alpha}\|_{W^{1,p_\alpha}(\gamma)}\bigr)<\infty.
\tag{3}
\]

Also assume the exact linear predictors have uniformly bounded fourth moments under the true output at each fixed strength. In the Ising application this follows from the output log-Sobolev bound and \(|d_{N,\alpha}|^2\le\mathbb E U_N^2\); alternatively, its fourth moment follows from the positive-envelope Wick bound for the corresponding linear spin functional and the Gaussian noise. These are existing inputs, not a new assumption on the source target.

Suppose a nonempty open interval \(J\subset(0,\infty)\) satisfies

\[
\mathbb E e_{N,\alpha}^2\longrightarrow0
\quad\hbox{for every fixed }\alpha\in J.
\tag{4}
\]

Then

\[
\boxed{\mathbb E e_{N,\alpha}^2\longrightarrow0
\quad\hbox{for every fixed }\alpha\in(0,\infty).}
\tag{5}
\]

The exponent and constants in (3) may depend on the chosen finite strength. The proof does not need a common exponent for unbounded strengths. In the Ising application, (3) follows from bounded operator and Schatten-three covariance budgets by [the matched-Sobolev audit](matched-sobolev-audit.md).

## Exact degradation and the score term

Fix a terminal strength \(B\), and suppress \(N\). Put \(K=BC_N\), and write \(h,g,d\) for the quantities at strength \(B\). For \(0<s\le1\), set

\[
T_s=\sqrt s\,(I+K)^{1/2}(I+sK)^{-1/2},
\qquad a_s=T_sd=d_{N,sB}.
\tag{6}
\]

All matrix factors commute. Coupling the physical observations by
\(Y_{sB}=\sqrt s\,Y_B+\sqrt{1-s}\,Z'\) gives the whitened channel

\[
z_{sB}=T_sz_B+(I-T_s^2)^{1/2}Z',
\qquad I-T_s^2=(1-s)(I+sK)^{-1}.
\]

Let \(\Gamma(T)\) denote the Gaussian Mehler operator, equivalently second quantization on Hermite chaos. For real symmetric \(T\) with \(0\preceq T\preceq I\), the Gaussian reference joint law is reversible, so the exact density and source-mark identities are

\[
h_{N,sB}=\Gamma(T_s)h,\qquad
g_{N,sB}=\Gamma(T_s)g,
\]
\[
b_{N,sB}=\Gamma(T_s)g-(a_s\cdot z)\Gamma(T_s)h.
\tag{7}
\]

For comparison, Gaussian integration by parts gives

\[
b_{N,sB}=\Gamma(T_s)
\left[b_{N,B}+\bigl((I-T_s^2)d\bigr)\cdot\nabla h\right].
\tag{8}
\]

Consequently a small source residual at one weak strength does not by itself give a smoothed anchor for \(b_{N,B}\). The added projected score in (8) must be retained. The proof below uses the whole expression (7) as an analytic family; it does not bound that extra score by the source error or set it to zero.

## From the source anchor to a smoothed residual anchor

Fix any target strength \(\alpha_*>0\). Choose a closed nondegenerate interval \(J_0\) inside \(J\), and choose \(B>\max\{\alpha_*,\sup J_0\}\). Use the terminal exponent \(p=p_B\) in (3).

The real Mehler operators in (7) contract every \(L^p(\gamma)\), and \(|a_s|\le|d|\le(\mathbb E U_N^2)^{1/2}\). Gaussian moments of \(a_s\cdot z\) and Hölder therefore give, for every fixed \(1<q<p\),

\[
\sup_N\sup_{0<s\le1}\|b_{N,sB}\|_{L^q(\gamma)}<\infty.
\tag{9}
\]

The source error has the exact first-moment identity

\[
\|b_{N,\alpha}\|_{L^1(\gamma)}
=\mathbb E|e_{N,\alpha}|.
\tag{10}
\]

Thus (4) and interpolation between (9) and (10) imply
\(\|b_{N,\alpha}\|_{L^r(\gamma)}\to0\) for every \(\alpha\in J_0\), where choose once and for all

\[
1<r<q<\min\{p,2\}.
\]

Let \(P_\rho=\Gamma(\rho I)\). Choose \(0<\eta<1\) with \(\eta^2\le r-1\), choose \(0<\theta<1\), and set \(\rho=\eta\theta\). Gaussian hypercontractivity gives

\[
h_0=P_\eta h,\quad g_0=P_\eta g,
\qquad \sup_N(\|h_0\|_2+\|g_0\|_2)<\infty,
\tag{11}
\]
\[
\|P_\rho b_{N,\alpha}\|_2\longrightarrow0
\quad(\alpha\in J_0).
\tag{12}
\]

The choice \(\eta^2\le r-1\) is deliberate: choosing smoothing solely for the terminal \(L^p\) exponent would not necessarily map the smaller anchor exponent \(r\) into \(L^2\).

## Uniform holomorphic continuation after extra smoothing

The scalar Mehler product identity is

\[
P_\rho[(a\cdot z)f]
=\rho(a\cdot z)P_\rho f
+\frac{1-\rho^2}{\rho}\,a\cdot\nabla P_\rho f.
\tag{13}
\]

Using (7), commutation of scalar smoothing with \(\Gamma(T_s)\), and (11), define

\[
\begin{aligned}
F_N(s):=P_\rho b_{N,sB}
={}&\Gamma(\theta T_s)g_0
-\rho(a_s\cdot z)\Gamma(\theta T_s)h_0\\
&-\frac{1-\rho^2}{\rho}\,
a_s\cdot\nabla\Gamma(\theta T_s)h_0.
\end{aligned}
\tag{14}
\]

This identity initially holds for real \(0<s\le1\). It also constructs the needed analytic extension without a complex-parameter \(L^p\) Mehler theorem.

Choose \(\varepsilon>0\) below both \(\alpha_*/B\) and \(\inf J_0/B\). The eigenvalues of \(T_s\) are

\[
t_\lambda(s)=\sqrt{\frac{s(1+\lambda)}{1+s\lambda}},
\qquad 0\le\lambda\le\sup_N\|K_N\|<\infty.
\tag{15}
\]

Use the branch positive on the positive real axis. On a sufficiently small complex neighborhood \(\Omega\) of \([\varepsilon,1]\), these functions are analytic, their denominators stay away from zero, and

\[
\sup_N\sup_{s\in\Omega}\|\theta T_s\|\le\tau<1,
\qquad
\sup_N\sup_{s\in\Omega}|a_s|<\infty.
\tag{16}
\]

The neighborhood and \(\tau\) are independent of \(N\). This follows from compactness of the parameter rectangle \([\varepsilon,1]\times[0,\sup_N\|K_N\|]\), since \(\|T_s\|\le1\) on its real part and \(\theta<1\).

On the \(n\)-th Hermite chaos, \(\Gamma(\theta T_s)\) acts by \((\theta T_s)^{\otimes n}\). Its norm is at most \(\tau^n\); the norm after one Gaussian derivative is at most \(\sqrt n\,\tau^n\). Multiplication by \(a_s\cdot z\) is the sum of creation and annihilation operators, with bounds of order \(|a_s|\sqrt{n+1}\) between adjacent chaoses. Consequently all three operators in (14) are bounded from \(L^2\) to \(L^2\), uniformly in \(s\in\Omega\) and \(N\), with constants depending only on \(\tau\) and the bound on \(|a_s|\). Their chaos truncations converge in operator norm because \(\sqrt{n+1}\tau^n\to0\).

Each finite chaos truncation is holomorphic in \(s\). Operator-norm convergence makes the full operators holomorphic, so

\[
F_N:\Omega\longrightarrow L^2(\gamma_{n_N};\mathbb C)
\quad\hbox{is holomorphic},\qquad
\sup_N\sup_{s\in\Omega}\|F_N(s)\|_2<\infty.
\tag{17}
\]

Only one spatial derivative of the smoothed density occurs. No Hessian bound for the original unsmoothed likelihood is assumed; the spare smoothing \(\theta<1\) supplies all needed operator bounds.

For precision, the norm-continuation step remains valid when the Hilbert spaces vary with \(N\). Suppose \(\|F_N(s_*)\|_2\) failed to tend to zero at a point of the connected domain. Choose a subsequence and complex norm-one linear functionals \(L_N\) with \(|L_NF_N(s_*)|\) bounded below. The scalar holomorphic functions \(L_NF_N(s)\) are uniformly bounded. Montel gives a locally uniformly convergent subsequence. By (12), its limit vanishes on the nondegenerate real interval \(J_0/B\), hence is identically zero by the identity theorem, contradicting the lower bound at \(s_*\). Thus

\[
\|P_\rho b_{N,\alpha_*}\|_2\longrightarrow0.
\tag{18}
\]

This proves strong norm convergence, not merely weak convergence of individual fixed tests. The same argument works if the anchor set has an accumulation point strictly inside the positive-strength axis; an interval is a convenient sufficient hypothesis.

## Remove smoothing and return to the true source

At the target strength, choose any \(1<v<\min\{p_{\alpha_*},2\}\). The matched marked bound (3), Gaussian moments of the linear form \(\ell_{N,\alpha_*}\), and Hölder give

\[
\sup_N\|b_{N,\alpha_*}\|_{W^{1,v}(\gamma)}<\infty.
\tag{19}
\]

Indeed \(\nabla(\ell h)=d h+\ell\nabla h\), and the scalar coefficient satisfies \(|d|^2\le\mathbb E U_N^2\). Multiplication by \(\ell\) costs only the decrease from \(p_{\alpha_*}\) to \(v\), rather than a derivative of \(h\) beyond the first.

The [inherited backward OU lemma](https://github.com/TheorySwampland/ising-model/blob/4d2fa58b608b6e7172f8bcff68783c5971e24c5b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/all-strength-gaussian-posterior.md#3-a-precise-backward-stability-lemma-for-ou-smoothing) now applies to (18) and (19). It states that uniform \(W^{1,v}\) control and a strongly convergent image under one fixed positive OU time imply strong \(L^v\) convergence before smoothing. In its zero-anchor case the limit is zero by OU injectivity. Finite Gaussian spaces can be embedded cylindrically into a common isonormal space; no nesting of the observation grids is required. Hence

\[
\|b_{N,\alpha_*}\|_{L^v(\gamma)}\longrightarrow0,
\qquad
\mathbb E|e_{N,\alpha_*}|\longrightarrow0
\tag{20}
\]

by (10). Posterior Jensen and the uniform true fourth moments of \(U_N\) and its linear predictor bound \(\mathbb E e_{N,\alpha_*}^4\). Hölder then yields

\[
\mathbb E e_{N,\alpha_*}^2
\le\bigl(\mathbb E|e_{N,\alpha_*}|\bigr)^{2/3}
\bigl(\mathbb E e_{N,\alpha_*}^4\bigr)^{1/3}
\longrightarrow0,
\]

proving (5). No lower bound on the matched density and no convergence \(h_{N,\alpha}\to1\) enter this last passage.

## Consequence and limitation

Under the hypothetical Gaussian pure-power branch, the [spatial posterior criterion](matched-tensor-control.md) proves the anchor (4) at a strength where its spatial modulus holds and \(\alpha\|C_N\|<1\). If that modulus is established throughout any nonempty small-strength interval, the present theorem extends the original source's linear sufficiency to every fixed finite strength when \(1/2<\Delta<2/3\). A uniform-in-strength version of the spatial modulus is unnecessary: pointwise convergence at each strength of the interval suffices.

This removes the missing all-strength source continuation step from that conditional program. It does not prove the spatial modulus, extend the available Schatten-three budget to \(\Delta\ge2/3\), or provide uniform approximation to the complete microscopic boundary as \(\alpha\to\infty\). Any later saturation argument must retain its own order of limits and quantitative or uniform hypothesis.

## Review

The [independent full review](source-strength-review.md) passed the exact degradation and score identity, isotropic smoothing formula, dimension-free holomorphic chaos bound, strong norm-continuation argument, backward Sobolev step, and return to true mean-square source error. Its smoothing-exponent clarification is incorporated in (11)–(12). The coordinator also independently read the complete proof. The review retains the stated interval hypothesis, finite-strength scope, and outstanding spatial and saturation assumptions. No commit is made by this route.
