# Positive heat-bath response and Gaussian memory

The actual critical free Ising heat-bath response is nonnegative at every spatial displacement. The accepted block relaxation estimate consequently bounds its **total spatial mass**, not only its action on smooth observables. Under the explicit hypothesis \(G(x)\le C(1+|x|)^{-p}\), \(1<p<3\), put \(\nu=(p-1)/2\in(0,1)\). Then

\[
 \sum_x\bigl(G(x)-C_t(x)\bigr)
       \le\min\{qt,Ct^{1-\nu}\},\qquad
 \sum_xK_t(x)\le\min\{q,Ct^{-\nu}\},\qquad t>0,
 \tag{1}
\]

where \(C_t(x)=\mathbb E[\sigma_0(0)\sigma_x(t)]\) and \(K_t=-\partial_tC_t\). Combined with the already proved freezing below diffusive time, positivity excludes nonconstant, continuous, homogeneous, rotation-invariant **jointly Gaussian Markov** dynamical limits with this static power. It does not exclude a Gaussian static limit. A reversible Gaussian field built from local massive Ornstein–Uhlenbeck modes has exactly the static power, diffusive scaling, response-mass exponent, and correction tradeoff, while its observed field has temporal memory.

This note uses [the accepted block estimate](dynamic-block-corrector.md), with its [independent review](dynamic-block-review.md), and the [heat-bath convention](dynamic-locality.md). The stronger envelope \(p>1\) is a hypothesis of the candidate branch; the unconditional infrared envelope has \(p=1\) and does not give positive response-mass decay. All native assertions below refer to the prescribed infinite-volume state \(\mu_{\beta_c}^{\mathrm f}\). Repository state at preparation: `106510537936080ed3701604fb98899b6e2a5aa5`.

## Native response

Let \(H=-L\), \(S_t=e^{-tH}\), and use

\[
 m_x=\tanh\!\left(\beta_c\sum_{y\sim x}\sigma_y\right),\quad
 v_x=1-m_x^2,\quad \eta_x=\sigma_x-m_x,\quad q=\mathbb E v_0.
 \tag{2}
\]

The stationary infinite-volume rate-one heat-bath process is reversible. Its usual coupling, which uses the same clocks and uniform update variables for two initial configurations, preserves the coordinate order: the conditional probability of a plus spin is increasing in the neighbors. Thus \(S_t\sigma_x\) is an increasing bounded function. Since \(H\sigma_0=\eta_0\), self-adjointness and the binary conditional identity give, including the right derivative at zero,

\[
 K_t(x)=-\partial_t\langle\sigma_0,S_t\sigma_x\rangle
       =\langle\eta_0,S_t\sigma_x\rangle
       =\mathbb E[v_0D_0S_t\sigma_x]\ge0.
 \tag{3}
\]

Here \(D_0F=(F(\sigma_0=+1)-F(\sigma_0=-1))/2\). FKG, together with the zero means of \(\sigma_0\) and \(S_t\sigma_x\), gives \(C_t(x)\ge0\). Therefore

\[
 0\le C_t(x)\le G(x),\qquad
 D_t(x):=G(x)-C_t(x)=\int_0^tK_s(x)\,ds\ge0,
 \qquad K_0(x)=q\mathbf1_{\{x=0\}}.
 \tag{4}
\]

No monotonicity of each individual \(K_t(x)\) in time is asserted.

For finitely supported real \(h\), set \(F_h=\sum_xh_x\sigma_x\). Translation invariance and reversibility identify the quadratic forms of the convolution kernels:

\[
 \sum_{x,y}h_xh_yD_t(y-x)=\langle F_h,(I-S_t)F_h\rangle,
 \qquad
 \sum_{x,y}h_xh_yK_t(y-x)=\langle F_h,HS_tF_h\rangle.
 \tag{5}
\]

The block relaxation theorem and the exact bare energy \(\mathcal E(F_h,F_h)=q\|h\|_{\ell^2}^2\) imply

\[
 0\le\langle F_h,(I-S_t)F_h\rangle
       \le\min\{qt,Ct^{1-\nu}\}\|h\|_{\ell^2}^2.
 \tag{6}
\]

Indeed the block estimate gives \(C(1+t)^{1-\nu}\) for all times and hence \(Ct^{1-\nu}\) for \(t\ge1\); for \(0<t\le1\), the bare bound is at most \(qt^{1-\nu}\). The scalar inequalities \(te^{-t\lambda}\lambda\le1-e^{-t\lambda}\) and \(\lambda e^{-t\lambda}\le\lambda\) give

\[
 0\le\langle F_h,HS_tF_h\rangle
       \le\min\{q,Ct^{-\nu}\}\|h\|_{\ell^2}^2.
 \tag{7}
\]

To convert (6)–(7) into spatial sums, take \(h_n=n^{-3/2}\mathbf1_{\{1,\ldots,n\}^3}\). For either nonnegative kernel \(J=D_t,K_t\), its quadratic form is

\[
 \sum_zJ(z)\prod_{j=1}^3\left(1-\frac{|z_j|}{n}\right)_+.
 \tag{8}
\]

The weights increase to one. Monotone convergence proves (1), including summability. These growing boxes specify **observables in the fixed infinite-volume state**. They are not finite-box Gibbs measures, and no interchange between a boundary limit and a long-time limit is involved. Tonelli additionally gives

\[
 \sum_xD_t(x)=\int_0^t\sum_xK_s(x)\,ds.
 \tag{9}
\]

The total response mass is nonincreasing: for each \(h_n\), \(\langle F_{h_n},HS_tF_{h_n}\rangle\) is nonincreasing by spectral calculus, and (8) passes this order to its spatial sum. The exact microscopic bound is \(\sum K_t\le q\); the power decay in (1) concerns large time.

## Conditional Gaussian Markov exclusion

Suppose \(1<p<3\), the same native envelope holds, and a sequence of the accelerated fields

\[
 \Phi_a(t,f)=ca^{3-p/2}\sum_x f(ax)\sigma_x(a^{-z}t),\qquad z>0,
 \tag{10}
\]

has joint finite-dimensional limits. Consider a putative limit with all of the following properties:

* It is centered, stationary, and jointly Gaussian in space and time, with static covariance multiplier \(A|k|^{-\alpha}\), where \(A>0\) and \(\alpha=3-p\in(0,2)\).
* It is Markov with respect to its own complete field at each time, and its covariance is continuous in time after every smooth smearing.
* Its joint law is invariant under spatial translations and rotations and under time reversal.
* Its covariance has exact space-time homogeneity \(C_{\lambda^zt}(\lambda x)=\lambda^{-p}C_t(x)\) for every \(\lambda>0\).

Then the limiting field is constant in time. In particular, a nonconstant dynamical limit in this class is impossible. Gaussianity of individual time marginals alone would not suffice for this conclusion.

First, covariance convergence does follow from the stipulated native finite-dimensional law convergence. For compact smooth \(f\), the static envelope uniformly bounds the variance of the positive-envelope smear \(\Phi_a(0,|f|)\). The zero-field Ising four-spin pairing bound gives

\[
 \mathbb E|\Phi_a(t,f)|^4
 \le3\left[\mathbb E\Phi_a(0,|f|)^2\right]^2\le C_f,
 \tag{11}
\]

uniformly in the accelerated time, by stationarity. Products of any two such smears are consequently uniformly integrable. For nonnegative compact smooth \(f,g\), (4) passes to the limit as

\[
 (C_0-C_t)(f,g)\ge0.
 \tag{12}
\]

In distribution language, the translation-invariant kernel \(C_0-C_t\) is positive. To see this directly from the two-test statement, take \(g\) to be a nonnegative approximate identity and use arbitrary nonnegative \(f\); the convolutions in (12) tend to \(f\). The pairing estimate used in (11) is the same positive-envelope estimate underlying [the native compactness argument](../../critical-3d-ising-conformal-limit/work/compactness-route.md).

For clarity, the Gaussian Markov classification required here can be seen on the first Gaussian chaos. Normalize its covariance Hilbert space by the static multiplier. Gaussian conditional expectation onto the field at time zero is a linear contraction on that chaos. The Markov property makes the resulting operators \(B_t\) a semigroup. Translation invariance makes \(B_t\) a Fourier multiplier, rotation invariance makes that multiplier radial, and reversibility makes it self-adjoint. Smearwise continuity makes the semigroup strongly continuous. Hence, for almost every \(k\ne0\),

\[
 B_t(k)=e^{-t\omega(k)},\qquad \omega(k)\ge0.
\]

Homogeneity gives \(\omega(\lambda k)=\lambda^z\omega(k)\); radiality therefore gives \(\omega(k)=D|k|^z\) with one constant \(D\ge0\). Equivalently,

\[
 \widehat C_t(k)=A|k|^{-\alpha}e^{-Dt|k|^z}.
 \tag{13}
\]

Here and below a hat on a covariance means its convolution-operator multiplier, using the unitary Fourier transform on test functions. No pointwise random Fourier modes are needed in this classification.

If \(z<2\), the accepted relaxation estimate applied to (10) gives

\[
 \mathbb E|\Phi_a(t,f)-\Phi_a(0,f)|^2
       \le C_f[a\sqrt{1+a^{-z}t}]^{3-p}\longrightarrow0.
 \tag{14}
\]

Thus the limit is constant in time. It remains to exclude \(D>0\) in (13) when \(z\ge2\). For this range \(r:=z-\alpha>0\). The distributional right derivative at zero exists, since

\[
 0\le A|k|^{-\alpha}\frac{1-e^{-Dt|k|^z}}t
       \le AD|k|^r,
\]

and dominated convergence against every Schwartz test gives

\[
 Q:=\lim_{t\downarrow0}\frac{C_0-C_t}{t},
 \qquad \widehat Q(k)=AD|k|^r.
 \tag{15}
\]

By (12), \(Q\) is a positive distribution and hence a positive locally finite Radon measure. Its multiplier is homogeneous of degree \(r\), so the measure has scaling

\[
 Q(\lambda E)=\lambda^{-r}Q(E).
 \tag{16}
\]

A positive locally finite measure with this scaling and \(r>0\) must vanish. Indeed its mass on a closed ball is finite, while (16) makes the mass of shrinking concentric balls grow as \(\lambda^{-r}\) unless that mass is zero. All centered balls therefore have zero mass. This contradicts the nonzero multiplier in (15) when \(D>0\). Thus \(D=0\), proving the assertion.

This theorem requires a jointly Gaussian Markov **dynamical** limit with the stated symmetry, continuity, and exact scaling. None of these dynamical properties follows merely from a Gaussian static limit or from locality of the microscopic generator. The argument does not produce a nonconstant limit at any later scale. It also does not cover logarithmically modified accelerations through the pure-power statement (10).

## Local massive-mode comparison

The following is a continuum Gaussian comparison, not an Ising construction. Let \(\kappa>0\) and let

\[
 h_s(x)=(4\pi s)^{-3/2}e^{-|x|^2/(4s)},\qquad
 C_t^{\mathrm G}(x)=\kappa\int_{|t|}^{\infty}s^{-\nu}h_s(x)\,ds.
 \tag{17}
\]

At time zero, interpreted as a locally integrable covariance distribution,

\[
 C_0^{\mathrm G}(x)
 =\frac{\kappa 4^{\nu-1}\Gamma(\nu+1/2)}{\pi^{3/2}}
       |x|^{-(1+2\nu)}
 =A_{\nu,\kappa}|x|^{-p}.
 \tag{18}
\]

For every \(t>0\),

\[
 K_t^{\mathrm G}(x)=\kappa t^{-\nu}h_t(x)\ge0,
 \quad
 \int_{\mathbb R^3}K_t^{\mathrm G}(x)\,dx=\kappa t^{-\nu},
 \quad
 \int_{\mathbb R^3}(C_0^{\mathrm G}-C_t^{\mathrm G})(x)\,dx
       =\frac{\kappa}{1-\nu}t^{1-\nu}.
 \tag{19}
\]

The response has Gaussian spatial tails, and the full covariance obeys exact diffusive scaling

\[
 C_{\lambda^2t}^{\mathrm G}(\lambda x)=\lambda^{-p}C_t^{\mathrm G}(x).
 \tag{20}
\]

To check that this is a valid joint Gaussian covariance, write its multiplier as

\[
 \widehat C_t^{\mathrm G}(k)
 =\kappa\int_{|t|}^{\infty}s^{-\nu}e^{-s|k|^2}\,ds
 =\frac{\kappa}{\Gamma(\nu)}
      \int_0^{\infty}\frac{u^{\nu-1}}{|k|^2+u}
            e^{-(|k|^2+u)|t|}\,du.
 \tag{21}
\]

The second equality follows by inserting
\(s^{-\nu}=\Gamma(\nu)^{-1}\int_0^\infty u^{\nu-1}e^{-su}\,du\).
For each \(u>0\), the last integrand is the covariance of a stationary massive Ornstein–Uhlenbeck field with local equation

\[
 d\psi_u=(\Delta-u)\psi_u\,dt+\sqrt2\,dW_u.
 \tag{22}
\]

Take the Gaussian direct integral of these independent mass modes with intensity \(\kappa u^{\nu-1}du/\Gamma(\nu)\). This means the Gaussian random measure with the covariance integral (21), not an ordinary sum over an uncountable family of random variables. Every smooth spatial smear has finite variance. The integral proves positive definiteness in space and time and constructs a stationary reversible jointly Gaussian observed field \(\phi_t\). The full mass-indexed system is Markov and its spatial drift is local.

The observed field \(\phi_t\) is not Markov. At almost every fixed \(k\ne0\), its normalized temporal covariance \(b_t(k)=\widehat C_t^{\mathrm G}(k)/\widehat C_0^{\mathrm G}(k)\) is a nondegenerate probability mixture of \(e^{-t(|k|^2+u)}\). Strict Cauchy–Schwarz gives

\[
 b_{2t}(k)>b_t(k)^2,\qquad t>0,
 \tag{23}
\]

contradicting the covariance semigroup identity required for a stationary Gaussian Markov field. One can read this inequality on any Fourier annulus to avoid exceptional frequencies. The hidden local modes therefore provide a memory mechanism fully consistent with the preceding exclusion theorem.

## Correction tradeoff and scope

Let \(\phi^{\le\Lambda}\) retain the mass modes \(0<u\le\Lambda\) in this common Gaussian construction, and put \(\Lambda=\varepsilon^{-2}\). The omitted covariance multiplier satisfies

\[
 \frac{\kappa}{\Gamma(\nu)}\int_\Lambda^\infty
        \frac{u^{\nu-1}}{|k|^2+u}\,du
 \le\frac{\kappa}{(1-\nu)\Gamma(\nu)}\Lambda^{\nu-1}.
\]

Consequently, for the unitary test-function Fourier convention,

\[
 \mathbb E|\phi(f)-\phi^{\le\varepsilon^{-2}}(f)|^2
       \le C\varepsilon^{2-2\nu}\|f\|_2^2
       =C\varepsilon^{3-p}\|f\|_2^2,
\]

\[
 \mathcal E_{\mathrm{mass}}\bigl(\phi^{\le\varepsilon^{-2}}(f),
                         \phi^{\le\varepsilon^{-2}}(f)\bigr)
       =\frac{\kappa}{\nu\Gamma(\nu)}\varepsilon^{-2\nu}\|f\|_2^2
       =C_{\nu,\kappa}\varepsilon^{1-p}\|f\|_2^2.
 \tag{24}
\]

The second line follows because the linear energy of each rate-\((|k|^2+u)\) stationary mode with covariance \((|k|^2+u)^{-1}\) is one per Fourier coordinate. These are exactly the error and energy exponents of the native local correction at **diffusive** acceleration \(a^{-2}\), with physical radius \(\varepsilon=am\): the block estimates become \(C\varepsilon^{3-p}\) and \(C\varepsilon^{1-p}\), respectively. At the natural acceleration \(a^{-(3-p)}\), the native corrected energy instead vanishes as already proved in the block note.

Mass truncation acts at the same spatial point in the enlarged mass-indexed system; it need not be recoverable as a local observable of the projected field \(\phi\). The comparison therefore matches the numerical correction tradeoff, not the full native measurability statement. It also imposes neither finite spins, the nearest-neighbor Ising Gibbs law, the actual microscopic equal-time force identity, nor the force/martingale cancellation theorem. In particular \(\int K_t^{\mathrm G}\) diverges as \(t\downarrow0\), whereas the native microscopic response mass is bounded by \(q\). Equations (19) model the macroscopic and large-time exponents, not the microscopic time-zero regime. The observed Gaussian field has nonlocal static precision; spatial locality belongs to its enlarged massive-mode realization.

The actual response constraint and the conditional dynamical exclusion sharpen what a possible later scaling limit must respect. The explicit memory model prevents promotion of local microscopic dynamics and these exponents alone into either a Markov property for the observed continuum field or a contradiction to a Gaussian static law.

The [independent full review](dynamic-response-memory-review.md) passed equations (1)–(24), including the native spatial sums, covariance convergence, conditional Gaussian Markov classification and exclusion, massive-mode construction, and correction tradeoff. Its one wording clarification about Gaussian time marginals is incorporated above. The coordinator also independently checked the complete argument; no mathematical correction was requested.
