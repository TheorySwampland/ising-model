# The original Gaussian source: defect geometry, heat mass and the scale budget

Date: 2026-10-07. Unit: Ising 3.3.3. The complete non-author [review](../../../../../../../../work/review-gaussian-heat-scale-bridge.md) independently checks GHSC1–GHSC33, including GHSC10a–c, the fixed observation window and the source/limit scope.

The new conclusions are actual-model estimates for every real source scale N≥1: a global two-sided Gaussian envelope for the normalized endpoint vector; a uniform exponential moment and a definite symmetric-core mass for the probability measure defined by the positive four-point defect; and a reverse comparison of the exact localized spatial heat gap with the original Binder defect. They also give an exact radial-moment expression for the logarithmic scale budget, with explicit bounded endpoint corrections for the previously defined real-tilt budget.

The magnetic source and the spatial observation cutoff in the heat comparison are exactly those of the fixed peer Gaussian theorem. Narrowed or widened sources occur only in auxiliary inequalities for the original source's probability weights. The exact heat gap is not the certificate's smaller energy-bound bracket. No scale-uniform positive Binder defect, strong nonlinear plane approximation, fixed-power field limit or conformal covariance is proved.

## 1. Fixed sources and the unchanged model

The complete primary manuscript and review of 3.3.4's Gaussian heat extension were read at main [52d694c8b02206c991d8d7483f129b8eeddcbb41](https://github.com/TheorySwampland/ising-model/commit/52d694c8b02206c991d8d7483f129b8eeddcbb41). The complete own-unit logarithmic comparison was also read. Their exact main-source records are:

| Source | Fixed Git blob | SHA256 of the bytes read | Adopted scope |
|---|---|---|---|
| `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/gaussian-linear-heat.md` | `69d3fdd2268db928b815f1b003e0f630e01c5d3d` | `3f6adc9db66a65813450f8dc2a3c0da4ddf9fb7b8e7c0bb7bf90b833a9e260b3` | §§2–6: complete original-source matrix, its positivity and exact contraction, finite observation heat, energy bound and linear certificate |
| `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/gaussian-source-logarithmic-comparison.md`, published in [89dfea4590614f873591fe4e6b86fdb3be9fc2f5](https://github.com/TheorySwampland/ising-model/commit/89dfea4590614f873591fe4e6b86fdb3be9fc2f5) | `643e6f11dca64694caf0532582f3bb62423025d3` | `cd1a3cc7b8859749f0166a2e688d4fadfa734918270b2f6f7314474ee7380656` | A3a–d: positive quartic source comparison at the original normalization; A5 and A12: real-tilt comparison and signed logarithmic balance |

The matrix and the original Gaussian extension retain their peer attribution. The signed lattice balance retains its 3.3.2 attribution recorded in the own-unit source. Neither lifetime bounds nor historical defect supermartingale inputs are used here. [Ding–Song–Sun, arXiv:2107.09243v3, Corollary 1.3, (1.4)](https://arxiv.org/html/2107.09243v3) was reopened: its finite-graph, arbitrary signed-field covariance maximum is the input to the finite fourth-Hessian deduction below.

Expectations in this note refer to the prescribed infinite-volume free, zero-field nearest-neighbor Ising state on Z³ at β_c. In particular, the state is translation invariant and

\[
G(x)=E[\sigma_0\sigma_x]\ge0,\qquad G(0)=1.
\]

For every real N≥1, write

\[
\begin{split}
w_N(x)&=\exp[-|x|_2^2/(2N^2)],&
M_N&=\sum_xw_N(x)\sigma_x,\\
V_N&=E M_N^2,&F_N(x)&=E(M_N\sigma_x),\\
f_N&=V_N^{-1/2}w_N,&X_N&=M_N/\sqrt{V_N},\\
\mathcal K_N&=-\kappa_4(M_N),&
B_N&=\mathcal K_N/V_N^2,\qquad \delta_N=B_N/2.
\end{split}
\tag{GHSC1}
\]

The symbol \(\mathcal K_N\) in this note is the unnormalized fourth defect, not a heat generator. At fixed N all these spin sums are uniformly bounded by the source's ℓ¹ norm. The strictly positive diagonal fourth-cumulant contribution ensures \(\mathcal K_N>0\).

All finite Ising inequalities used below are first applied with finite magnetic supports, then passed through the free-volume limit, and then through ℓ¹ source truncation at the fixed real N. Translation invariance is used only in the resulting infinite state. The new spatial probability laws are defined directly from its moments; no growing-source current limit or random-hole comparison is assumed.

## 2. A global endpoint envelope without an exponent assumption

Let \(W_{j,N}=\sum_xw_N(x)^j\). The following estimates hold at every lattice point, including arbitrarily far into the Gaussian tails:

\[
w_N(x)F_N(0)\le F_N(x)\le F_N(0),
\qquad
F_N(0)W_{2,N}\le V_N\le F_N(0)W_{1,N}.
\tag{GHSC2}
\]

For the upper bound, G is positive definite: its quadratic forms are spin variances. Its finite positive spectral measure \(\mathfrak m\) on the torus has mass one. The Gaussian Fourier series is strictly nonnegative by periodizing its Fourier integral:

\[
\widehat w_N(k)=(2\pi)^{3/2}N^3
\sum_{j\in\mathbb Z^3}
\exp[-N^2|k+2\pi j|^2/2]>0.
\]

Thus \(F_N=G*w_N\) is also positive definite, with spectral measure \(\widehat w_N\mathfrak m\), and \(|F_N(x)|\le F_N(0)\). All Fourier interchanges use \(w_N\in\ell^1\) and the finite measure \(\mathfrak m\). For the lower bound, evenness of G and the exact Gaussian identity give

\[
F_N(x)=w_N(x)\sum_yG(y)w_N(y)
\cosh(x\cdot y/N^2)\ge w_N(x)F_N(0).
\]

Multiplication by \(w_N(x)\) and summation proves the remaining inequalities in GHSC2.

Set \(\psi_N(x)=\sqrt{w_N(x)F_N(x)/V_N}\). Then

\[
\boxed{
\frac{w_N(x)^2}{W_{1,N}}
\le\psi_N(x)^2
\le\frac{w_N(x)}{W_{2,N}}.
}
\tag{GHSC3}
\]

In particular there are absolute positive constants c,C with

\[
cN^{-3}e^{-|x|^2/N^2}
\le\psi_N(x)^2
\le CN^{-3}e^{-|x|^2/(2N^2)}.
\tag{GHSC4}
\]

The elementary Gaussian sums satisfy \(W_{1,N}\le16N^3\) and \(W_{2,N}\ge\pi^{3/2}N^3\) for N≥1. The latter follows from the positive terms of the periodized Gaussian at zero; the former follows from the same geometric-series bound used just below. These global endpoint estimates use no critical exponent, susceptibility comparison, MMS monotonicity or continuum field hypothesis.

## 3. The positive four-source law has uniform Gaussian tails

### 3.1 The same-source widening comparison

Write

\[
\mathcal U(x_1,x_2,x_3,x_4)
=-\kappa_4(\sigma_{x_1},\sigma_{x_2},\sigma_{x_3},\sigma_{x_4})\ge0.
\]

The ordinary finite four-point sign includes repeated labels. For a positive source g define
\(\mathfrak q(g)=[-\kappa_4(M_g)]^{1/4}\).
The verified A3a–d source comparison gives, for every probability convolution p,

\[
\mathfrak q(p*g)\le\mathfrak q(g),
\qquad
0\le g\le h\Longrightarrow\mathfrak q(g)\le\mathfrak q(h).
\tag{GHSC5}
\]

Here is the relevant finite proof, to specify the strength of the input. Differentiating the DSS covariance maximum twice along an arbitrary signed field v gives
\(-\kappa_4(\sigma_x,\sigma_y,M_v,M_v)\ge0\).
Contracting x,y against nonnegative g shows that the quartic source functional has a nonnegative Hessian on the positive cone. Its convexity and degree-four homogeneity imply subadditivity of its fourth root there. Translation invariance and the triangle inequality then give the convolution assertion. Coordinatewise monotonicity follows separately from \(\mathcal U\ge0\). Countable mixtures pass in ℓ¹. No higher-order spectator inequality is used.

Let \(p_N=w_N/W_{1,N}\). Completing the square gives exactly

\[
(p_N*w_N)(x)=w_{\sqrt2N}(x)
\frac{\sum_y e^{-|y-x/2|^2/N^2}}
     {\sum_y e^{-|y|^2/(2N^2)}}.
\tag{GHSC6}
\]

The ratio in GHSC6 is at least 1/3, uniformly in x and every real N≥1. One fully uniform elementary check is the one-dimensional Fourier-series estimate

\[
\sum_{n\in\mathbb Z}e^{-(n-a)^2/N^2}
\ge\frac{999}{1000}\sqrt\pi N,
\quad
\sum_{n\in\mathbb Z}e^{-n^2/(2N^2)}
\le\frac{1001}{1000}\sqrt{2\pi}N.
\]

Indeed the nonzero Fourier tails are bounded respectively by
\(2e^{-\pi^2}/(1-e^{-3\pi^2})\) and
\(2e^{-2\pi^2}/(1-e^{-6\pi^2})\), both less than 1/1000. Taking three products yields
\([999/(1001\sqrt2)]^3>1/3\).
Consequently, at the original source normalization,

\[
w_{\sqrt2N}\le3(p_N*w_N),\qquad
V_{\sqrt2N}\le9V_N,
\qquad
\mathcal K_{\sqrt2N}\le81\mathcal K_N.
\tag{GHSC7}
\]

The variance inequality is the ordinary L² triangle inequality for translated sources; the quartic inequality uses GHSC5. The occurrences of V or \(\mathcal K\) at the wider width in GHSC7 are unnormalized functionals. This does not assume a comparison of normalized Binder defects, let alone a positive limiting defect.

### 3.2 Actual probability measures and their compactness

Define two probability measures on ordered lattice points by

\[
\begin{split}
\Pi_N^{(2)}(x_1,x_2)
&=\frac{w_N(x_1)w_N(x_2)G(x_1-x_2)}{V_N},\\
\Pi_N^{(4)}(x_1,x_2,x_3,x_4)
&=\frac{\prod_{i=1}^4w_N(x_i)\,
\mathcal U(x_1,x_2,x_3,x_4)}{\mathcal K_N}.
\end{split}
\tag{GHSC8}
\]

All repeated-point configurations are retained. Nonnegative convergence gives total mass one. The denominator \(\mathcal K_N\) is strictly positive at each N, even if the normalized defect tends to zero. This is a defect-weighted law; it is not asserted to be the original unconditioned current source-sampling law \(Q_{w_N}\).

For \(s\in\{2,4\}\), let
\(S_{s,N}=\sum_{i=1}^s|X_i|_2^2/N^2\) under \(\Pi_N^{(s)}\). Multiplication of each Gaussian leg by \(e^{|x|^2/(4N^2)}\) changes it exactly to \(w_{\sqrt2N}\). GHSC7 therefore proves the amplitude-independent estimate

\[
\boxed{
E_{\Pi_N^{(2)}}e^{S_{2,N}/4}\le9,
\qquad
E_{\Pi_N^{(4)}}e^{S_{4,N}/4}\le81.
}
\tag{GHSC9}
\]

In particular

\[
\Pi_N^{(4)}\!\left(\max_{1\le i\le4}|X_i|_\infty>RN\right)
\le81e^{-R^2/4}.
\tag{GHSC10}
\]

No factor \(1/B_N\) remains in this bound. The rescaled laws of
\((X_1/N,\ldots,X_s/N)\) are therefore relatively compact in every finite Wasserstein order, simultaneously for s=2,4 along a further subsequence of any real \(N_j\to\infty\). Uniform exponential moments give uniform integrability of every polynomial moment, so weak convergence on this finite-dimensional space also transfers all such moments. This statement concerns the normalized source geometries. It neither constructs nor selects a scaling law of the spin field.

### 3.3 Every fixed symmetric core retains a definite fraction of the defect

There is also a lower bound inside every centered core, rather than only an upper tail bound. Let \(0\le\zeta(x)\le1\) be any even lattice mask, \(\zeta(-x)=\zeta(x)\), and set

\[
g(x)=w_N(x)\zeta(x),\qquad
a_N(\zeta)=\frac{\sum_x\zeta(x)w_N(x)^2}{W_{1,N}}.
\]

Completing the Gaussian product, now without changing its width, gives

\[
(p_N*g)(x)
=\frac{w_N(x)}{W_{1,N}}\sum_y\zeta(y)w_N(y)^2
\cosh(x\cdot y/N^2)
\ge a_N(\zeta)w_N(x).
\tag{GHSC10a}
\]

Consequently GHSC5 yields
\(\mathfrak q(g)\ge a_N(\zeta)\mathfrak q(w_N)\).
The corresponding variance-square-root convolution bound gives the degree-two version. By the definitions of the two original source laws,

\[
\boxed{
E_{\Pi_N^{(s)}}\prod_{i=1}^s\zeta(X_i)
\ge a_N(\zeta)^s,\qquad s=2,4.
}
\tag{GHSC10b}
\]

If the mask is zero this is immediate. Otherwise both source norms are positive and the displayed comparison applies. No independent endpoints or positive association of the defect law has been assumed.

For \(\zeta=\mathbf1_{\{|x|_\infty\le RN\}}\), the core is even and

\[
a_N(\zeta)\ge \frac{R^3e^{-3R^2}}{16},\qquad R>0,\ N\ge1.
\tag{GHSC10c}
\]

Indeed \(w_N^2\ge e^{-3R^2}\) there, \(2\lfloor RN\rfloor+1\ge RN\), and \(W_{1,N}\le16N^3\). In particular the four-source probability that every endpoint belongs to the original observation core \([-N,N]^3\) is at least \((e^{-3}/16)^4\). The auxiliary source g was used only to prove this event bound for the full original \(\Pi_N^{(4)}\); it does not replace M_N, V_N, F_N or the heat response below.

## 4. The exact localized heat gap is comparable to the full defect

Use the full-source matrix from the fixed peer manuscript:

\[
L_N(x,y)=-\frac{\kappa_4(M_N,M_N,\sigma_x,\sigma_y)}{2V_N},
\quad
A_N(x,y)=\sqrt{\frac{w_N(x)w_N(y)}{F_N(x)F_N(y)}}L_N(x,y).
\tag{GHSC11}
\]

Its finite signed-field Hessian deduction, the four-point sign, and the repeated-spin diagonal imply

\[
A_N\succeq0,\quad A_N(x,y)\ge0,\quad A_N(x,x)=\psi_N(x)^2,\quad
\operatorname{Tr}A_N=1,\quad
\langle\psi_N,A_N\psi_N\rangle=\delta_N.
\tag{GHSC12}
\]

These are trace-class assertions on ℓ²(Z³); finite compressions first give the positive operator with a summable diagonal. The two-coordinate marginal \(\Pi_{N,12}^{(4)}\) of GHSC8 satisfies the stronger exact entry identity

\[
\boxed{
\psi_N(x)A_N(x,y)\psi_N(y)
=\delta_N\Pi_{N,12}^{(4)}(x,y).
}
\tag{GHSC13}
\]

To check every normalization, the left side is
\(w_N(x)w_N(y)L_N(x,y)/V_N\); expanding the two M_N entries yields GHSC13 because \(\mathcal K_N=2\delta_NV_N^2\).

Use exactly the peer's observation geometry: fix one smooth cutoff \(\chi\), with \(0\le\chi\le1\), equal to one on \([-1,1]^3\) and supported in \((-2,2)^3\). Its shape never depends on N or \(\delta_N\); the cutoff itself need not be even, since its even inner core will be used below. Set

\[
\ell_N=\lceil3N\rceil,
\quad \Lambda_N^{\rm obs}=[-\ell_N,\ell_N]^3\cap\mathbb Z^3,
\quad \mathsf H_N=N^2\Delta_{\Lambda_N^{\rm obs}}^{\mathrm D},
\quad K_{N,t}=e^{-t\mathsf H_N},
\tag{GHSC14}
\]

where the positive Dirichlet Laplacian has diagonal 6 and internal nearest-neighbor entries −1. The heat operator is an auxiliary spatial operator; the spin law and its full Gaussian source remain unchanged. Put

\[
\chi_N(x)=\chi(x/N),\quad
P_{N,t}=\operatorname{diag}(\chi_N)K_{N,t}\operatorname{diag}(\chi_N),
\quad h_N(t)=\operatorname{Tr}(P_{N,t}A_N).
\tag{GHSC15}
\]

**Theorem.** There are constants \(c_*>0\) and \(C_\chi<\infty\), independent of every real N≥1, such that

\[
\boxed{
c_*\delta_N\le h_N(t)
\le C_\chi t^{-3/2}\delta_N
\qquad(0<t\le1).
}
\tag{GHSC16}
\]

The lower constant can be taken to be

\[
c_*=
\left(\frac{e^{-3}}{16}\right)^4
\frac{27\pi^{3/2}}{64\cdot5^3}
e^{-\pi^2/12}>0.
\tag{GHSC17}
\]

**Upper bound.** Killed-walk domination and its Fourier integral give
\(0\le K_{N,t}(x,y)\le CN^{-3}t^{-3/2}\).
On the fixed observation support, GHSC3 gives
\(\psi_N(x)^2\ge c_\chi N^{-3}\).
Thus \(P_{N,t}(x,y)\le C_\chi t^{-3/2}\psi_N(x)\psi_N(y)\).
Multiply entrywise by the nonnegative entries of A_N and sum, using GHSC12. This reconstructs the peer's upper estimate at exactly its original observation cutoff.

**Lower bound.** It is unnecessary to prove a pointwise lower heat-kernel estimate. The normalized positive ground state of \(\mathsf H_N\) is

\[
v_N(x)=(\ell_N+1)^{-3/2}
\prod_{i=1}^3\cos\!\left(\frac{\pi x_i}{2\ell_N+2}\right),
\quad
\lambda_{1,N}=6N^2\left[1-\cos\!\left(\frac{\pi}{2\ell_N+2}\right)\right].
\tag{GHSC18}
\]

The one-dimensional squared norm is \(\ell_N+1\), by summing the cosine-square identity. Direct application of the Dirichlet difference operator verifies its eigenvalue. In particular

\[
\lambda_{1,N}\le\pi^2/12,
\qquad
v_N(x)^2\ge\frac{27}{64\cdot5^3}N^{-3}
\quad\text{if }|x|_\infty\le N.
\tag{GHSC19}
\]

Indeed \(\ell_N+1\ge3N\), \(\ell_N+1\le5N\), and each core cosine is at least \(\sqrt3/2\). GHSC3 and \(\sum w_N^2\ge\pi^{3/2}N^3\) therefore give on that core

\[
v_N(x)\ge a_*\psi_N(x),
\qquad a_*^2=\frac{27\pi^{3/2}}{64\cdot5^3}.
\]

The genuine spectral Loewner inequality is

\[
K_{N,t}\succeq e^{-t\lambda_{1,N}}v_Nv_N^{\mathsf T}.
\]

Congruence by \(\operatorname{diag}(\chi_N)\), followed by the trace pairing with \(A_N\succeq0\), gives

\[
\begin{split}
h_N(t)
&\ge e^{-t\lambda_{1,N}}
\langle\chi_Nv_N,A_N\chi_Nv_N\rangle\\
&\ge e^{-\pi^2/12}a_*^2\delta_N
\Pi_{N,12}^{(4)}\{|X_1|_\infty,|X_2|_\infty\le N\}\\
&\ge e^{-\pi^2/12}a_*^2
\left(\frac{e^{-3}}{16}\right)^4\delta_N.
\end{split}
\tag{GHSC20}
\]

In the second step the restriction to the core uses entrywise positivity of A_N, as well as positivity of the ground state and cutoff. In the last step the event that the first two coordinates lie in the core contains the event that all four do, and GHSC10b–c apply. Thus the lower Loewner estimate and the upper entrywise estimate have distinct valid reasons; there is no unproved upper rank-one Loewner domination.

### 4.1 Exact gap versus the smaller certificate bracket

Define the same full-source even response as the peer:

\[
\eta_N(x,y)=
\frac{\operatorname{Cov}(M_N^2,\sigma_x\sigma_y)}{F_N(x)F_N(y)},
\quad
b_N(t)=\langle\chi_N\psi_N,K_{N,t}\chi_N\psi_N\rangle,
\quad
\mu_N=\|\chi_N\psi_N\|_2^2,
\]

\[
\mathcal F_N(t)=
\sum_{x,y}K_{N,t}(x,y)\chi_N(x)\psi_N(x)
\chi_N(y)\psi_N(y)\eta_N(x,y).
\tag{GHSC21}
\]

The cumulant expansion gives exactly

\[
\boxed{h_N(t)=b_N(t)-\tfrac12\mathcal F_N(t).}
\tag{GHSC22}
\]

The peer's full-tail energy proof applies to every fixed smooth cutoff: its entire-lattice estimate \(\sum|\nabla\sqrt{w_NF_N}|^2\le CN^{-2}V_N\) is unchanged, and multiplication by the chosen \(\chi_N\) adds at most \(C_\chi N^{-2}V_N\). The present support is strictly inside \(\Lambda_N^{\rm obs}\). Hence

\[
\mu_N-C_\chi t\le b_N(t)\le\mu_N.
\]

Consequently the certificate uses
\(g_N(t)=\mu_N-C_\chi t-\mathcal F_N(t)/2\le h_N(t)\), and GHSC16 does not assert a positive uniform lower bound for g_N at any fixed t. Quantitatively,

\[
c_*\delta_N-C_\chi t\le g_N(t)\le h_N(t).
\tag{GHSC23}
\]

Thus one may guarantee \(g_N(t)\ge c_*\delta_N/2\) at times
\(0<t\le\min(1,c_*\delta_N/(2C_\chi))\).
This defect-dependent time and defect-dependent positive value do not satisfy the peer's fixed-time, scale-uniform positive-gap hypothesis. No planted Brownian observation time appears anywhere in this section.

### 4.2 A nonzero locally finite normalized spatial spectral measure

Let E_N be the spectral resolution of \(\mathsf H_N\) on its finite auxiliary box and set

\[
\alpha_N(I)=\operatorname{Tr}\bigl[
A_N\operatorname{diag}(\chi_N)E_N(I)
\operatorname{diag}(\chi_N)\bigr].
\tag{GHSC24}
\]

This is a positive finite measure with mass \(\mu_N\) and Laplace transform h_N. The proof of GHSC20 gives
\(\alpha_N([0,\pi^2/12])\ge a_*^2(e^{-3}/16)^4\delta_N\).
For every L≥0, take \(t=\min(1,1/L)\), with t=1 when L=0, in GHSC16. Since \(\alpha_N([0,L])\le e^{tL}h_N(t)\),

\[
c_0\le\frac{\alpha_N([0,\pi^2/12])}{\delta_N},
\qquad
\frac{\alpha_N([0,L])}{\delta_N}
\le C_\chi(1+L)^{3/2}.
\tag{GHSC25}
\]

Thus \(\alpha_N/\delta_N\) has nonzero, locally finite vague subsequential limits along every scale sequence after extraction. A compactly supported function equal to one on the displayed low-energy interval prevents a zero limit. These are not probability measures: their total mass may diverge when \(\delta_N\to0\). The normalization remains by the unknown original defect, so GHSC25 is not an absolute positive macroscopic amplitude.

## 5. Exact real-scale transport and the original signed budget

Let \(\mathcal D=N\partial_N=\partial_{\log N}\). In this section all derivatives are of the original smooth Gaussian magnetic source, never of the rounded auxiliary heat box. Since \(\mathcal D w_N(x)=(|x|^2/N^2)w_N(x)\), termwise bounded multilinearity gives

\[
\mathcal D\log V_N=E_{\Pi_N^{(2)}}S_{2,N},
\qquad
\mathcal D\log\mathcal K_N=E_{\Pi_N^{(4)}}S_{4,N}.
\]

Therefore the exact original-source radial budget is

\[
\boxed{
\mathcal D\log B_N=\mathcal D\log\delta_N
=j_N^{\mathrm{rad}}
:=E_{\Pi_N^{(4)}}S_{4,N}
-2E_{\Pi_N^{(2)}}S_{2,N}.
}
\tag{GHSC26}
\]

Every differentiation is legitimate locally in real N because a fixed-order source derivative is a polynomial times a summable Gaussian. GHSC9 supplies uniform normalized moment bounds; it is not used to exchange an infinite critical-pressure derivative.

The new geometric tightness gives also a useful uniform regularity statement. Differentiating a normalized probability weight yields its centered radial score. The explicit derivative of S is \(\mathcal D S_{s,N}=-2S_{s,N}\). Hence

\[
\mathcal D E_{\Pi_N^{(s)}}S_{s,N}
=\operatorname{Var}_{\Pi_N^{(s)}}S_{s,N}
-2E_{\Pi_N^{(s)}}S_{s,N},\qquad s=2,4,
\]

\[
\mathcal D^2\log B_N
=\operatorname{Var}_{\Pi_N^{(4)}}S_{4,N}
-2\operatorname{Var}_{\Pi_N^{(2)}}S_{2,N}
-2j_N^{\mathrm{rad}}.
\tag{GHSC27}
\]

All terms on the right have absolute uniform bounds by GHSC9. In particular
\(|\mathcal D\log B_N|+|\mathcal D^2\log B_N|\le C\)
for all real N≥1. The first estimate agrees with the existing A7; the formulas identify its precise positive source geometries and add a uniform second logarithmic derivative.

More generally, for a smooth test \(\varphi\) of the rescaled s endpoints whose value and gradient have polynomial growth,

\[
\mathcal D E_{\Pi_N^{(s)}}\varphi(X_1/N,\ldots,X_s/N)
=\operatorname{Cov}_{\Pi_N^{(s)}}(\varphi,S_{s,N})
-E_{\Pi_N^{(s)}}\sum_i (X_i/N)\cdot\nabla_i\varphi.
\tag{GHSC28}
\]

The uniform exponential moments justify all terms. Taking smooth 1-Lipschitz tests with \(\varphi(0)=0\) bounds the right side uniformly. Smooth approximation and the finite first moments extend the bound to all 1-Lipschitz tests; the dual characterization therefore gives Wasserstein-one modulus at most \(C|\log(M/N)|\) for the two rescaled source-law families. This does not assert total-variation continuity of lattice supports at incommensurate mesh sizes.

### 5.1 The real-tilt budget differs only by controlled endpoint terms

Retain exactly the earlier own-unit definitions

\[
H_N(z)=z^2/2-\log E e^{zX_N},\qquad z\in\mathbb R\setminus\{0\},
\]

and \(J_N(z)=\lambda_ND_N(z)/H_N(z)-N^2\mathscr D(|z|f_N)/H_N(z)\).
This J_N is the original integer-translation budget, not a deletion-clock jump. Its verified A12 identity is

\[
\mathcal D\log H_N(z)=J_N(z)+\eta_N^{\mathrm{lat}}(z),
\qquad |\eta_N^{\mathrm{lat}}(z)|\le C_zN^{-2}.
\tag{GHSC29}
\]

Define the exact scalar ratio

\[
r_N(z)=\frac{24H_N(z)}{z^4B_N}.
\]

The previously proved real Lee–Yang comparison A5 and \(B_N\le2\) give

\[
\frac1{1+z^2\sqrt{B_N/12}}\le r_N(z)\le1,
\qquad
|\log r_N(z)|\le\log(1+z^2/\sqrt6).
\tag{GHSC30}
\]

For every real R≥N₀≥1, subtract GHSC26 from GHSC29 and integrate to obtain the exact identity

\[
\boxed{
\int_{N_0}^{R}J_N(z)\frac{dN}{N}
=\int_{N_0}^{R}j_N^{\mathrm{rad}}\frac{dN}{N}
+\log\frac{r_R(z)}{r_{N_0}(z)}
-\int_{N_0}^{R}\eta_N^{\mathrm{lat}}(z)\frac{dN}{N}.
}
\tag{GHSC31}
\]

The difference of the two signed primitives is uniformly bounded for all R, by \(2\log(1+z^2/\sqrt6)+C_z/(2N_0^2)\). No bound on the derivative of r_N is required. Along a branch with \(B_R\to0\), its endpoint ratio r_R tends to one, so that part of the correction actually has a limit.

For one fixed spatial t∈(0,1], define \(\vartheta_N(t)=h_N(t)/\delta_N\). GHSC16 places it between c_* and \(C_\chi t^{-3/2}\). Thus one may equally write

\[
\begin{split}
\int_{N_0}^{R}J_N(z)\frac{dN}{N}
={}&\log\frac{h_R(t)}{h_{N_0}(t)}
-\log\frac{\vartheta_R(t)}{\vartheta_{N_0}(t)}
+\log\frac{r_R(z)}{r_{N_0}(z)}\\
&-\int_{N_0}^{R}\eta_N^{\mathrm{lat}}(z)\frac{dN}{N}.
\end{split}
\tag{GHSC32}
\]

Every correction after the first term is bounded independently of R at fixed t,z. The possible changes of the rounded auxiliary heat box cause no issue: h_N is never differentiated. This is a quantitative same-source connection between the spatial exact gap and the original signed scale budget, not an interchange of two heat or observation evolutions.

It follows that the following four tail conditions are equivalent for the original Gaussian source:

1. \(\inf_{N\ge N_0}\delta_N>0\) for some N₀.
2. The primitive of \(j_N^{\mathrm{rad}}\), or equivalently of J_N(z) at one fixed nonzero real z, is bounded below for all sufficiently large upper endpoints.
3. For one fixed t∈(0,1], the exact gap \(h_N(t)=b_N(t)-\mathcal F_N(t)/2\) has a positive scale-uniform lower bound.
4. There exist one fixed t₀∈(0,1] and one d₀>0 for which the peer's smaller bracket \(g_N(t_0)=\mu_N-C_\chi t_0-\mathcal F_N(t_0)/2\) is at least d₀ at every sufficiently large real N.

For the only additional implication, if \(\delta_N\ge d>0\) on a tail, choose once and for all
\(t_0=\min(1,c_*d/(2C_\chi))\).
GHSC23 gives \(g_N(t_0)\ge c_*d/2\). Conversely a positive lower bracket is at most h_N, so the upper side of GHSC16 implies a positive uniform lower bound for \(\delta_N\). Thus the existing sufficient bracket test is also necessary in its **existence of one fixed time** formulation. This does not imply that the smaller bracket is positive at every prescribed fixed time. None of the four equivalent conditions has been established for the actual critical model.

The equivalence rests on the actual reverse heat comparison and source-geometry estimates. Its fixed-time choice is not a varying-time substitution into the peer's criterion, and it does not assert that the time or positive gap can be found without controlling the original defect.

## 6. What estimate is still genuinely missing

GHSC26 identifies a concrete potential input: the accumulated signed difference between the four-defect radial energy and twice the original two-point radial energy must be bounded below. Uniform endpoint tails bound both positive terms and provide smooth scale transport. They do not determine that difference's sign or its integral over arbitrarily many logarithmic scales. Even a pointwise limit \(j_N^{\mathrm{rad}}\to0\) would not suffice; a drift of size \(-1/\log N\) still has a negatively divergent primitive.

There is a direct mathematical screen on what the general new bounds can prove. For independent zero-field Ising spins on Z³ (outside the present critical model),

\[
V_N=\sum_xw_N(x)^2,\qquad
\mathcal K_N=2\sum_xw_N(x)^4,
\]

\[
B_N=\frac{1}{\sqrt2\,\pi^{3/2}}N^{-3}
\left(1+O(e^{-cN^2})\right),
\qquad j_N^{\mathrm{rad}}=-3+O(N^2e^{-cN^2}).
\tag{GHSC33}
\]

These expressions follow by applying the Gaussian Fourier-series identity separately to the two sums. Both positive source geometries obey GHSC9; the full matrix is positive and the same heat comparison proof applies. Nevertheless the radial primitive tends to minus infinity. This is not a counterexample to critical three-dimensional Ising or to its target limit. It shows precisely why the established positivity, Gaussian tightness and heat-scale comparison alone cannot supply the missing critical lower budget.

The usable additions are the full endpoint envelope, the normalized four-source exponential moment, symmetric-core lower bound and scale transport, the reverse exact heat bound at the original observation window, and the explicit same-source primitive identity. The next critical estimate must control that radial drift cumulatively or prove an absolute positive spatial exact gap by an additional property of the actual critical correlations. None of LP's nonlinear plane energy, planted observation-time truncation, or an unrelated plane-clearing experiment has been substituted for it.
