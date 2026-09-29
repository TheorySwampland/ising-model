# Two-power mirror rigidity

Written 2026-09-29. This note extends the [spectral regularity argument](spectral-density-regularity.md) and [mirror radiality argument](mirror-radiality.md) to different bounds at zero and infinity. It removes the need for a homogeneous normalization in the [selected Ising field construction](radial-tangent-field.md). The argument concerns the covariance only.

## Theorem

Let \(C\) be a real positive-definite tempered distribution on \(\mathbb R^3\), represented by a locally integrable function with

\[
|C(x)|\le A\bigl(|x|^{\alpha-3}+|x|^{\beta-3}\bigr),
\qquad 1<\alpha\le\beta<3.
\tag{1}
\]

Assume invariance under signed coordinate permutations and reflection positivity for every mirror with normal in

\[
\mathcal N=\{e_i:1\le i\le3\}
\cup\{(e_i\pm e_j)/\sqrt2:1\le i<j\le3\}.
\tag{2}
\]

The reflection form is tested on smooth functions supported strictly on the positive side of the mirror, as in the spectral regularity note. Then \(C\) is rotationally invariant. With the Bochner convention

\[
C(x)=\int e^{ik\cdot x}\,d\gamma(k),
\]

its entire spectral measure has a density

\[
d\gamma(k)=F(k)\,dk,\qquad
0\le F(k)\le C_{\alpha,\beta}A
\bigl(|k|^{-\alpha}+|k|^{-\beta}\bigr).
\tag{3}
\]

The density is real analytic away from zero and radial. If \(C\ne0\), then \(F(k)>0\) at every \(k\ne0\). For a covariance continuous away from zero, the rotational invariance is pointwise there. Neither covariance homogeneity nor a field scaling limit is assumed.

## Density construction

The two spatial exponents \(p_1=3-\alpha\) and \(p_2=3-\beta\) lie in \((0,2)\). The [spectral regularity proof](spectral-density-regularity.md#spectral-mass-bound) uses its original restriction \(1<p<2\) only through integrability at a transverse origin, decay at large normal time, and the indicated Gaussian estimates. All these steps hold for each \(0<p<2\); their upper bounds add for (1). The changes are made explicit here to exclude a tacit density or trace assumption.

Gaussian testing first gives

\[
\gamma(B(0,R))
\le C_{\alpha,\beta}A
\bigl(R^{3-\alpha}+R^{3-\beta}\bigr).
\tag{4}
\]

Since \(\beta<3\), this excludes an atom at zero. For a positive transverse Gaussian \(g\), with \(K_g=g*\widetilde g\), the transversely smoothed covariance satisfies almost everywhere

\[
|H_g(t,0)|
\le A\int_{\mathbb R^2}K_g(u)
\bigl(|u|^{\alpha-3}+|u|^{\beta-3}\bigr)\,du<\infty.
\tag{5}
\]

Here \(\alpha>1\) ensures integrability in two transverse dimensions. Pairing in normal time with a normalized Gaussian and taking its width to zero proves that the spectral measure weighted by \(|\widehat g|^2\) is finite. Only after this step is its Fourier transform used as a continuous representative. For \(t>0\),

\[
|H_g(t,0)|
\le A\|g\|_1^2
\bigl(t^{\alpha-3}+t^{\beta-3}\bigr)\longrightarrow0
\quad(t\to\infty).
\tag{6}
\]

The measurable disintegration and one-dimensional reflection representation from [Neeb–Ólafsson, Proposition 3.1](https://arxiv.org/html/1206.2039v2#S3.SS1), exactly as detailed in the preceding note, now give, for each \(n\in\mathcal N\),

\[
\gamma(B)=\int_{(0,\infty)\times n^\perp}
\int_{\mathbb R}\mathbf1_B(qn+k)
\frac{E}{\pi(q^2+E^2)}\,dq\,d\mu_n(E,k).
\tag{7}
\]

The zero-energy contribution is absent by (6). This is an identity of measures before any density has been established.

The resolvent comparison under translations along \(n\), away from zero normal momentum, is unchanged. Around any \(k_0\ne0\), three independent normals in (2) can be chosen with \(|k_0\cdot n|\ge |k_0|/\sqrt6\) and uniformly bounded basis inverse. Composing their local comparisons and averaging translations proves absolute continuity on the patch. The density bound supplied by this averaging is

\[
F(k)\le C|k_0|^{-3}\gamma(B(0,2|k_0|))
\le C_{\alpha,\beta}A
\bigl(|k_0|^{-\alpha}+|k_0|^{-\beta}\bigr)
\tag{8}
\]

there. Patching and (4) identify the full measure, including the origin. The same comparison makes the support open and closed in punctured momentum space; hence a nonzero measure has full support there and the local averaged lower bound is strictly positive.

Finally, the almost-everywhere Stieltjes fibers from (7) admit the same bounded separate complex extensions on each patch. The tensor Chebyshev reconstruction in [the analytic reconstruction proof](spectral-density-regularity.md#analytic-reconstruction) gives a jointly analytic representative. Its local bound is now the right side of (8); none of the reconstruction steps uses a single scaling exponent. This proves all the assertions in (3) except radiality.

## Uniform logarithmic continuation

Put \(s=\alpha/2\) and \(t=\beta/2\). Thus

\[
\tfrac12<s\le t<\tfrac32.
\]

For a nonzero transverse momentum, the normal fiber of \(F\) is integrable because \(\alpha>1\). Reflection positivity and continuity therefore give a Stieltjes representation in the squared normal momentum, with

\[
|S(re^{i\theta})|\le\sec(\theta/2)S(r),
\qquad r>0,\quad |\theta|<\pi.
\tag{9}
\]

Fix a real third momentum \(u\), and write

\[
f(x,y;u)=F(\sqrt x,\sqrt y,u),\qquad x,y>0.
\]

For \(L\ge1\), define

\[
G_L(a,b)=e^{-a^2-b^2}L^s f(Le^a,Le^b;u).
\tag{10}
\]

On the real plane, (3) gives

\[
\begin{aligned}
L^s f(Le^a,Le^b;u)
&\le C A\left[
(e^a+e^b+u^2/L)^{-s}
+L^{s-t}(e^a+e^b+u^2/L)^{-t}\right]\\
&\le C A e^{t(|a|+|b|)}.
\end{aligned}
\tag{11}
\]

The second term is uniformly controlled because \(s\le t\) and \(L\ge1\). Applying (9) in either variable and including the Gaussian factor proves

\[
\|G_L(\cdot+i\theta,\cdot)\|_2,\quad
\|G_L(\cdot,\cdot+i\theta)\|_2
\le\frac{C_{\alpha,\beta}A}{\pi-|\theta|}.
\tag{12}
\]

These constants are independent of \(L\ge1\) and \(u\). Gaussian decay on every smaller strip justifies separate contour shifts. Four applications of Plancherel then give

\[
\int e^{2\eta\max(|\xi_1|,|\xi_2|)}
|\widehat G_L(\xi)|^2\,d\xi
\le \frac{C_{\alpha,\beta}A^2}{(\pi-\eta)^2},
\qquad 0<\eta<\pi.
\tag{13}
\]

Fourier inversion and Cauchy–Schwarz, using
\(\int_{\mathbb R^2}e^{-2h\max(|\xi_1|,|\xi_2|)}\,d\xi=2h^{-2}\),
give a jointly holomorphic extension and the bound

\[
|G_L(z_1,z_2)|\le C_{\alpha,\beta}A\delta^{-2},
\qquad
\delta=\pi-|\operatorname{Im}z_1|-|\operatorname{Im}z_2|>0.
\tag{14}
\]

This is exactly the joint diamond continuation needed in the mirror proof. It yields, with principal logarithms,

\[
|f(x,y;u)|
\le C_{\alpha,\beta}A L^{-s}\delta^{-2}
\left|\exp\bigl((\log(x/L))^2+(\log(y/L))^2\bigr)\right|,
\tag{15}
\]

on \(|\arg x|+|\arg y|<\pi\), where \(\delta=\pi-|\arg x|-|\arg y|\). The restriction \(L\ge1\) is harmless: continuations from different \(L\)'s agree on their connected common domain by uniqueness from the positive real quadrant.

## Rotation rigidity

For fixed \(R>0\), use the complex rotation curve

\[
x(w)=\frac{R(w+1)^2}{4w},\qquad
y(w)=-\frac{R(w-1)^2}{4w}.
\tag{16}
\]

The coordinate frame gives a chart off the real \(w\)-axis; the frame rotated by \(\pi/4\) gives a chart off the imaginary axis. The second frame's two normals belong to (2), and its independent sign symmetries follow from the original signed permutations. The charts agree on every physical unit-circle arc in their overlap, and so glue into a holomorphic function \(H\) on \(\mathbb C^\times\), as in [the complete chart argument](mirror-radiality.md#complex-rotation-and-cubic-cancellation).

Let \(M=\max(|w|,|w|^{-1})\). For large \(M\), choose one of these two frames away from its cut. Its squared momenta satisfy \(|x|\asymp|y|\asymp RM\), and the angular margin satisfies \(\delta\ge c/M\). Set \(L=RM\), which is at least one when \(M\) is sufficiently large for this fixed \(R\). Equation (15) gives

\[
|H(w)|\le C_{\alpha,\beta,A,R}M^{2-\alpha/2}.
\tag{17}
\]

Because \(\alpha>0\), the exponent is strictly less than two. Laurent coefficient estimates at zero and infinity allow only the powers \(w^{-1},1,w\). The inherited quarter-turn symmetry gives \(H(-w)=H(w)\), first on the physical circle and then everywhere. It removes the two odd powers. Thus \(H\) is constant.

This proves rotational invariance in each coordinate plane, including at every fixed nonzero offset \(u\). Such rotations generate \(SO(3)\), so \(F\) is radial. Uniqueness of the Fourier transform gives rotational invariance of \(C\), completing the theorem.

## Application and review

The [selected susceptibility-normalized Ising covariance](radial-tangent-field.md) obeys (1) with \(\alpha=3/2\), \(\beta=2\). It therefore has a radial covariance without an assumed critical exponent or homogeneous profile. The result does not identify that profile as a Riesz kernel and does not give rotations of any higher moment.

The research lead derived the two-power extension and checked its finite-smoothing, spectral-mass, logarithmic-strip, and Laurent estimates. The conformal-route owner independently checked the derivation. Both the conformal-route and compactness-route owners then read and passed the complete written proof, including the full exponent range, the order of finite smoothing and continuity, the absence of a spectral atom, the uniform restriction to \(L\ge1\), and the Laurent estimate at both ends of the rotation curve.
