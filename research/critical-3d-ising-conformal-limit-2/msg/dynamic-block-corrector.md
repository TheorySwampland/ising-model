# Local correction and diffusive relaxation

For the specified critical free state, a polynomial in alternating heat-bath updates gives a local approximation of every linear spin observable with an explicit reduced energy. The estimate depends on the actual state's truncated susceptibility. Under \(G(x)\le C(1+|x|)^{-p}\), it yields

\[
 \boxed{\quad
 \|(I-T_m)F_h\|_2^2\le C m^{3-p}\|h\|_{\ell^2}^2,
 \qquad
 \mathcal E(T_mF_h,T_mF_h)
       \le C m^{1-p}\|h\|_{\ell^2}^2,
 \quad F_h=\sum_xh_x\sigma_x.
 \quad}
 \tag{1}
\]

Here \(h\) is any finitely supported real weight, \(m\ge1\) is an integer, and \(T_m\sigma_x\) depends only on spins within lattice distance \(3m\) of \(x\). The operator \(T_m\) can be chosen translation covariant. No Gaussianity, spectral-gap premise, or dynamical scaling limit is assumed.

The consequence for stationary rate-one heat-bath dynamics is an observable relaxation bound:

\[
 \boxed{\qquad
 \mathbb E\left|F_h(\sigma_t)-F_h(\sigma_0)\right|^2
 \le C(1+t)^{(3-p)/2}\|h\|_{\ell^2}^2,
 \qquad t\ge0.
 \qquad}
 \tag{2}
\]

For the pure-power field normalization \(\Phi_a(f)=ca^{3-p/2}\sum_xf(ax)\sigma_x\), every time scale \(t_a=o(a^{-2})\) therefore has vanishing smooth-field increments. In particular, throughout the surviving candidate interval \(1<p\le3/2\), the natural acceleration \(a^{-(3-p)}\) from the bare cylinder energy gives a frozen path limit. The local approximation has zero limiting rescaled energy, including for bounded Lipschitz cylinders of the field. Nevertheless, at that natural acceleration the update martingale and integrated force converge to the same Brownian motion: their contributions to the field cancel. This strengthens the fixed energy reduction in [the force note](dynamic-locality.md); it does not exclude a Gaussian static limit or identify a later nontrivial time scale.

## Native setup and provenance

All expectations and norms refer to \(\mu=\mu_{\beta_c}^{\mathrm f}\). Write

\[
 E_xF=\mathbb E[F\mid\sigma_{\{x\}^c}],\qquad
 H_x=I-E_x,\qquad
 L=-\sum_xH_x,
 \qquad
 \mathcal E(F,F)=\sum_x\|H_xF\|_2^2.
 \tag{3}
\]

Each \(E_x\) is an orthogonal conditional-expectation projection, and \([E_x,E_y]=0\) for nonadjacent distinct sites. On cylinder functions all sums are finite. Formula (3) is exactly the rate-one heat-bath form used in the force note. Its polarized version is

\[
 \mathcal E(F,G)=\sum_x\mathbb E[v_xD_xF D_xG],
 \qquad v_x=1-\tanh^2\!\left(\beta_c\sum_{y\sim x}\sigma_y\right).
 \tag{4}
\]

The layer energy inequality and finite-cone argument are the elementary mechanisms used in [Masaoka–Soejima–Watanabe, arXiv:2502.09908v2, Appendix E](https://arxiv.org/html/2502.09908v2#A5) and [Gosset–Huang, arXiv:1509.06360v3, proof of Theorem 1](https://arxiv.org/html/1509.06360v3). The former establishes a periodic finite-volume gap upper bound \(C(\log L/L)^2\). That gap theorem is not substituted for the observable estimate (2). Below the projection argument is proved directly in the prescribed infinite-volume Gibbs space, and spatial block localization supplies (1).

The only static input for the power form of (1)–(2) is the displayed two-point upper envelope, for \(0<p<3\). The known critical infrared/MMS estimate supplies \(p=1\) unconditionally, as recorded in [the scale note](scale-conformal.md#provenance). The stronger envelope with \(p>1\) remains an explicit hypothesis, satisfied by the hypothetical pure-power branch under investigation. No free-box susceptibility is substituted for the susceptibility of \(\mu\). Repository state at preparation: `f07f62a288540b765f99ea7da088bd83cee9e577`.

## Projection layer

Partition the cubic lattice into even and odd sites. Let

\[
 E=\mathbb E[\,\cdot\mid\text{all odd spins}],\qquad
 O=\mathbb E[\,\cdot\mid\text{all even spins}],\qquad
 P=OE,\qquad A=P^*P=EOE.
 \tag{5}
\]

Conditional on one parity, the spins of the other parity are independent. Thus on every cylinder \(E\) and \(O\) equal finite products of their single-site projections. A parity layer enlarges the cylinder support by at most one lattice step and introduces no new variables of the parity it updates. In particular all ensuing computations involve finitely many effective projections despite being formulated in infinite volume. The operator \(A\) is a positive self-adjoint contraction.

For every cylinder \(F\),

\[
 \boxed{\qquad
 \mathcal E(AF,AF)
 \le36\bigl(\|PF\|_2^2-\|AF\|_2^2\bigr)
 =36\langle F,A(1-A)F\rangle.
 \qquad}
 \tag{6}
\]

Here is a direct proof. Put \(V=PF\), which is measurable in the even spins, so \(H_yV=0\) for all odd \(y\). Enumerate the active even sites \(x_1,\ldots,x_N\), and successively set \(V_j=E_{x_j}V_{j-1}\), \(V_0=V\). Write \(\delta_j=V_{j-1}-V_j\). Orthogonality gives

\[
 \sum_j\|\delta_j\|_2^2=\|V\|_2^2-\|EV\|_2^2.
 \tag{7}
\]

If \(x_j\) is not adjacent to an odd \(y\), commuting projections show \(\|H_yV_j\|_2\le\|H_yV_{j-1}\|_2\). At a neighboring update the triangle inequality instead gives \(\|H_yV_j\|_2\le\|H_yV_{j-1}\|_2+\|\delta_j\|_2\). Starting from zero,

\[
 \|H_yEV\|_2\le\sum_{j:x_j\sim y}\|\delta_j\|_2.
\]

There are at most six summands, and each even site has six odd neighbors. Squaring and summing yields at most \(36\sum_j\|\delta_j\|_2^2\). The even terms of the energy vanish after applying \(E\). Equations (7) and \(EV=AF\) prove (6), with no gap or uniqueness assumption for the dynamics.

## Positive polynomial correction

Let \(U_{m-1}\) be the Chebyshev polynomial of the second kind and define

\[
 R_m(s)=\left[\frac{U_{m-1}(\sqrt s)}m\right]^2,
 \qquad Q_m(s)=sR_m(s).
 \tag{8}
\]

Squaring removes the parity of \(U_{m-1}\), so \(R_m\) is a polynomial in \(s\) of degree \(m-1\), and \(Q_m\) has degree \(m\). For \(0\le s\le1\), the identity \(U_{m-1}(\cos\theta)=\sin(m\theta)/\sin\theta\) gives

\[
 0\le R_m(s)\le1,\qquad
 (1-s)R_m(s)\le m^{-2},\qquad
 Q_m(1)=1,
\]

\[
 0\le Q_m(s)\le1,\qquad
 s(1-s)R_m(s)^2\le m^{-2}.
 \tag{9}
\]

Apply (6) to \(R_m(A)F\). Functional calculus proves

\[
 \mathcal E(Q_m(A)F,Q_m(A)F)
 \le\frac{36}{m^2}\|F\|_2^2.
 \tag{10}
\]

For centered \(F\), the right side is its variance. The same conclusion follows after subtracting the mean because all these operators preserve constants.

There are two useful exact locality statements. First, \(Q_m(A)\sigma_y\) is supported within distance \(3m\) of \(y\). Second, for any degree-at-most-\(m\) polynomial \(Q\) with \(Q(1)=1\),

\[
 \langle\sigma_x,(I-Q(A))\sigma_y\rangle=0
 \quad\text{if }|x-y|_1>3m.
 \tag{11}
\]

To prove the second statement, write \(A^k\sigma_y\), \(k\le m\), as at most \(3k\) parity layers. Each effective single-site projection is centered inside the corresponding growing neighborhood of \(y\). For the stated separation its center never equals \(x\). Move these self-adjoint projections to the left in the scalar product; every one fixes \(\sigma_x\). Therefore \(\langle\sigma_x,A^k\sigma_y\rangle=\langle\sigma_x,\sigma_y\rangle\). Summing polynomial coefficients gives (11). This is an identity in equilibrium scalar products, not a finite propagation claim for the continuous-time dynamics.

One may use \(Q_m(A)\) throughout. To obtain translation covariance, use the symmetric choice

\[
 T_m=\frac12\bigl(Q_m(EOE)+Q_m(OEO)\bigr).
 \tag{12}
\]

An odd translation exchanges the two parity orders, while an even translation preserves each. Thus \(T_m\) commutes with every lattice translation. It is a positive self-adjoint contraction fixing constants, has the same support radius and cancellation (11), and satisfies (10) by convexity of the form. Put \(D_m=I-T_m\); then \(0\le D_m\le I\).

## Block estimate

For the prescribed state define its truncated susceptibility

\[
 \chi_m=\sum_{|z|_\infty\le m}G(z),\qquad
 G(z)=\mathbb E[\sigma_0\sigma_z].
 \tag{13}
\]

Partition the lattice into cubes \(B\) of integer side \(m\), and write \(F_h=\sum_BF_B\), \(F_B=\sum_{x\in B}h_x\sigma_x\). These are centered because the specified free state is spin-flip symmetric. The nonnegative covariance kernel and its row-sum bound give

\[
 \|F_B\|_2^2\le\chi_m\sum_{x\in B}h_x^2.
 \tag{14}
\]

By (11), \(\langle F_B,D_mF_C\rangle=0\) whenever the cubes have distance greater than \(3m\). Each cube has only a fixed number of potential neighbors, uniformly in \(m\). For the other pairs, positivity gives

\[
 |\langle F_B,D_mF_C\rangle|
 \le\langle F_B,D_mF_B\rangle^{1/2}
       \langle F_C,D_mF_C\rangle^{1/2}.
\]

Since \(D_m^2\le D_m\le I\), summation and (14) imply

\[
 \|(I-T_m)F_h\|_2^2
 \le\langle F_h,D_mF_h\rangle
 \le C\sum_B\|F_B\|_2^2
 \le C\chi_m\|h\|_{\ell^2}^2.
 \tag{15}
\]

A second block localization sharpens the global energy estimate (10). The support of \(T_mF_B\) lies in the distance-\(3m\) enlargement of \(B\). By (4), the form cross term for two such functions is exactly zero when these enlarged coordinate supports are disjoint. Their overlap graph again has uniformly bounded degree. Cauchy–Schwarz for the form, followed by (10) and (14), gives

\[
 \mathcal E(T_mF_h,T_mF_h)
 \le C\sum_B\mathcal E(T_mF_B,T_mF_B)
 \le\frac{36C}{m^2}\sum_B\|F_B\|_2^2
 \le C\frac{\chi_m}{m^2}\|h\|_{\ell^2}^2.
 \tag{16}
\]

The vanishing cross term uses disjoint sets of spin coordinates in the discrete derivatives. It needs no statistical independence between the two functions. Equations (15)–(16) are the basic actual-state result. The envelope \(G(z)\le C(1+|z|)^{-p}\), \(0<p<3\), gives \(\chi_m\le Cm^{3-p}\) and proves (1).

## Stationary relaxation

Let \((\sigma_t)_{t\ge0}\) be the stationary infinite-volume rate-one heat-bath process with marginal \(\mu\), and let \(S_t=e^{tL}\) be its reversible contraction semigroup. This standard finite-range process does not require a scaling-limit hypothesis. For a cylinder \(Y\), spectral calculus gives

\[
 \mathbb E|Y(\sigma_t)-Y(\sigma_0)|^2
 =2\langle Y,(I-S_t)Y\rangle
 \le2t\,\mathcal E(Y,Y).
 \tag{17}
\]

Take \(Y=T_mF_h\). Stationarity, the squared triangle inequality, and (17) imply

\[
 \mathbb E|F_h(\sigma_t)-F_h(\sigma_0)|^2
 \le8\|F_h-Y\|_2^2+4t\,\mathcal E(Y,Y)
 \le C\chi_m\left(1+\frac t{m^2}\right)\|h\|_{\ell^2}^2.
 \tag{18}
\]

This susceptibility bound holds before imposing a power law. Under the upper envelope choose \(m=\lceil\sqrt{1+t}\rceil\); then \(m\le2\sqrt{1+t}\) and (18) yields (2). The bare form additionally gives \(2qt\|h\|_{\ell^2}^2\), useful at small \(t\). At \(p=1\), (2) has the same large-time order as that elementary bound. For \(p>1\), its time exponent is strictly smaller than one.

For fixed \(f\in C_c^\infty(\mathbb R^3)\), put \(h_{a,x}=ca^{3-p/2}f(ax)\). Then \(\|h_a\|_{\ell^2}^2\le C_fa^{3-p}\), and

\[
 \mathbb E\left|\Phi_a(f;\sigma_{t_a})-
                       \Phi_a(f;\sigma_0)\right|^2
 \le C_f\,[a\sqrt{1+t_a}]^{3-p}.
 \tag{19}
\]

Thus every \(t_a=o(a^{-2})\) gives vanishing increments. At the natural time \(t_a=t\tau_a\), \(\tau_a=a^{-(3-p)}\), with fixed \(t>0\) and \(p>1\),

\[
 \mathbb E\left|\Phi_a(f;\sigma_{t\tau_a})-
                       \Phi_a(f;\sigma_0)\right|^2
 =O\!\left(a^{(p-1)(3-p)/2}\right).
 \tag{20}
\]

Stationarity applies the same estimate to any two fixed rescaled times. Along any subsequence with a static finite-dimensional field limit, the corresponding finite list of time evaluations therefore converges to repeated copies of that same random field. The martingale argument below upgrades the natural-time conclusion to uniform convergence on bounded time intervals. No such path conclusion is claimed here for every acceleration \(t_a=o(a^{-2})\).

## Zero limiting energy for the field cylinder

Let \(1<p<3\), keep the upper envelope, and choose any integers \(m(a)\to\infty\) with \(am(a)\to0\). For \(X_{a,j}=\Phi_a(f_j)\) and \(Y_{a,j}=T_{m(a)}X_{a,j}\), (1) gives

\[
 \sum_j\|Y_{a,j}-X_{a,j}\|_2^2
 \le C(am(a))^{3-p}\longrightarrow0,
\]

\[
 \tau_a\sum_j\mathcal E(Y_{a,j},Y_{a,j})
 \le C m(a)^{1-p}\longrightarrow0.
 \tag{21}
\]

Each \(Y_{a,j}\) is built from local functions with physical radius at most \(3am(a)\). Thus the approximation is local on a radius tending to zero, despite using increasingly many lattice sites. There is no assumption about equilibration inside those neighborhoods.

Let \(\psi:\mathbb R^n\to\mathbb R\) be bounded and Lipschitz, with Lipschitz constant \(K\). Define the actual lattice observables \(F_a=\psi(X_a)\) and \(\widetilde F_a=\psi(Y_a)\). The pointwise Lipschitz inequality and its two-spin-value version imply

\[
 \|\widetilde F_a-F_a\|_2^2
 \le K^2\sum_j\|Y_{a,j}-X_{a,j}\|_2^2\longrightarrow0,
\]

\[
 \mathcal E(\widetilde F_a,\widetilde F_a)
 \le K^2\sum_j\mathcal E(Y_{a,j},Y_{a,j}),
 \qquad
 \tau_a\mathcal E(\widetilde F_a,\widetilde F_a)\longrightarrow0.
 \tag{22}
\]

The second inequality follows directly from (4), since \(|D_x\psi(Y_a)|\le K(\sum_j|D_xY_{a,j}|^2)^{1/2}\). It is not a differentiability or chain-rule assumption. Likewise, (19) immediately gives frozen increments of \(\psi(X_a)\) by its pointwise Lipschitz bound.

Equations (21)–(22) provide zero-energy recovery sequences for every bounded Lipschitz field cylinder at the natural acceleration. Whenever a static limiting law and its varying-\(L^2\) identification make the uncorrected cylinders converge strongly, these corrected cylinders have exactly the same strong limit. Any putative limiting closed form satisfying the Mosco lower-bound inequality must then assign them zero energy. No existence of such a form limit is asserted.

In particular, a nondegenerate Gaussian Ornstein–Uhlenbeck process with any fixed positive white-noise mobility cannot be the finite-dimensional dynamical limit at \(\tau_a\) when \(p>1\): such a process has a strictly positive variance of a nonzero smear's time increment, contrary to (20). Allowing a smaller fixed positive mobility does not change that conclusion. A frozen process is compatible with both Gaussian and non-Gaussian static laws. The original non-Gaussian conformal scaling-limit problem remains unresolved; the result identifies a genuine dynamical restriction and its explicit microscopic correction.

## Martingale and integrated force

Keep \(1<p<3\), the same covariance envelope, and the natural acceleration \(\tau_a=a^{-(3-p)}\). For a finite list of compact smooth tests, write \(X_{a,j}(t)=\Phi_a(f_j;\sigma_{t\tau_a})\), and define

\[
 D_{a,j}(t)=\int_0^{t\tau_a}L\Phi_a(f_j;\sigma_s)\,ds,
 \qquad
 M_{a,j}(t)=X_{a,j}(t)-X_{a,j}(0)-D_{a,j}(t),
 \qquad I_{a,j}(t)=-D_{a,j}(t).
 \tag{23}
\]

For every fixed horizon \(T\), the vector \(M_a\) converges in the càdlàg path space \(D([0,T],\mathbb R^n)\) to Brownian motion with covariance matrix

\[
 \Sigma_{ij}=2c^2q\int f_i(x)f_j(x)\,dx,
 \qquad q=\mathbb E v_0.
 \tag{24}
\]

Moreover,

\[
 \boxed{\qquad
 \mathbb E\sup_{0\le t\le T}|X_a(t)-X_a(0)|^2\longrightarrow0,
 \qquad
 (M_a,I_a,X_a-X_a(0))\ \Longrightarrow\ (B,B,0).
 \qquad}
 \tag{25}
\]

The integrated force \(I_a\) has continuous paths, and its convergence also holds in \(C([0,T],\mathbb R^n)\). Along any subsequence with a limiting initial static field vector, the Brownian motion in (25) is independent of that vector. Neither static Gaussianity nor static moment convergence is needed for this implication. The signed integrated drift \(D_a\) converges jointly to \(-B\).

To prove these assertions, distinguish the actual predictable jump bracket from the averaged Dirichlet form. Put \(m_x=\tanh(\beta_c\sum_{y\sim x}\sigma_y)\) and

\[
 \kappa_x=1-\sigma_xm_x,\qquad 0\le\kappa_x\le2,
 \qquad \mathbb E\kappa_x=q.
\]

The spin-flip rate is \(\kappa_x/2\), so the exact bracket is

\[
 \langle M_{a,i},M_{a,j}\rangle_t
 =2c^2\int_0^t a^3\sum_xf_i(ax)f_j(ax)
                 \kappa_x(\sigma_{u\tau_a})\,du.
 \tag{26}
\]

In particular \(\kappa_x\), rather than \(v_x\), appears before averaging. Their means agree by the Gibbs conditional identity.

For a bounded local function such as \(\kappa_x\), choose a positive finite spin sum \(A_x\) with \(A_x\pm\kappa_x\) increasing. The four FKG inequalities give \(|\operatorname{Cov}(\kappa_x,\kappa_y)|\le\operatorname{Cov}(A_x,A_y)\), a fixed finite sum of translated two-point functions. The envelope therefore bounds the variance of each compact weighted average in (26) by \(Ca^p\). Stationarity and Cauchy–Schwarz for its time integral, followed by the ordinary Riemann-sum error, prove

\[
 \mathbb E\sup_{t\le T}
 \left|\langle M_{a,i},M_{a,j}\rangle_t-t\Sigma_{ij}\right|^2
 \le C_T(a^p+a^2)\longrightarrow0.
 \tag{27}
\]

This step uses no temporal mixing estimate. Each martingale jump has magnitude at most \(\epsilon_a=C_fa^{3-p/2}\to0\), and every scalar bracket rate is bounded by a deterministic constant, uniformly in \(a\). The latter follows directly from \(\kappa_x\le2\) and \(a^3\sum_x f_j(ax)^2\le C_f\). The stopping-time second-moment estimate and the vanishing jump bound give continuous-limit tightness of \(M_a\). Equation (27) then gives the Brownian limit; the following characteristic-function argument also verifies its independence property explicitly.

Fix \(\theta\in\mathbb R^n\), put \(N_a=\theta\cdot M_a\), and denote its jump compensator by \(\nu_a(du,dz)\). On a deterministic interval \([s,t]\), the bounded complex exponential martingale is

\[
 Z_{a,s,t}=
 \exp\left(i[N_a(t)-N_a(s)]
       -\int_s^t\!\int(e^{iz}-1-iz)\,\nu_a(du,dz)\right).
 \tag{28}
\]

Its modulus is at most \(\exp(C_\theta T/2)\), because \(1-\cos z\le z^2/2\) and the bracket rate is uniformly bounded. Hence \(\mathbb E[Z_{a,s,t}\mid\mathcal F_{a,s}]=1\). Taylor's formula bounds the difference between the compensator integral in (28) and \(-\tfrac12[\langle N_a\rangle_t-\langle N_a\rangle_s]\) by \(C\epsilon_a\). Together with (27), this gives, for every bounded \(\mathcal F_{a,s}\)-measurable random variable \(H_a\),

\[
 \left|\mathbb E\left[H_a e^{i\theta\cdot(M_a(t)-M_a(s))}\right]
 -\mathbb E H_a\,
  e^{-(t-s)\theta^{\mathsf T}\Sigma\theta/2}\right|
 \le C_{T,\theta}\|H_a\|_\infty
       (a^{p/2}+a+\epsilon_a).
 \tag{29}
\]

Iterating over finitely many intervals proves the independent Brownian increment law. Allowing \(H_a\) to include a bounded function of the initial static field vector proves joint independence from every available limit of that vector. Combined with continuous-limit tightness, this establishes the functional martingale convergence claimed above.

It remains to pass from the martingale to the force integral. Stationary reversibility supplies the missing path control for the field. Fix the rescaled horizon \(T\), form the càdlàg reversed chain using \(\widehat\sigma_u=\sigma_{\tau_a(T-u)-}\) with the usual deterministic endpoint convention, and let \(\widehat M_a\) be its heat-bath martingale. It has the same distributional bounds as \(M_a\). The exact forward/backward identity is

\[
 X_a(t)-X_a(0)
 =\frac12\left[M_a(t)+\widehat M_a((T-t)-)-\widehat M_a(T)\right],
 \quad 0\le t\le T,
 \tag{30}
\]

where \(\widehat M_a(0-)=0\). To check the sign and the left limit, the forward identity is \(M_a(t)=X_a(t)-X_a(0)-D_a(t)\), while reversal gives \(\widehat M_a(T)-\widehat M_a((T-t)-)=-[X_a(t)-X_a(0)]-D_a(t)\). Subtraction proves (30). Deterministic endpoints are almost surely not jump times.

Time reversal with this left-limit convention is continuous at continuous limiting paths. Thus the continuous-limit tightness of both martingales in (30) gives the same tightness for \(X_a-X_a(0)\). Its finite-dimensional limit is zero by (20), so its supremum tends to zero in probability. Bounded bracket rates and vanishing jump maxima give uniform fourth moments of both martingale suprema by the standard martingale moment inequality. Equation (30) consequently supplies uniform integrability of the squared field supremum, proving the first assertion of (25).

Finally \(I_a=M_a-[X_a-X_a(0)]\) by (23), so uniform vanishing of the field increment gives the joint functional limit in (25), with the same initial independence. This exhibits cancellation of a nondegenerate update martingale by the integrated drift. The proof of the time-supremum statement uses the uniformly bounded bracket rate at \(\tau_a\); it does not extend that statement automatically to every longer subdiffusive acceleration covered by (19).

## Review

Two independent derivations checked the projection loss estimate, polynomial bounds, infinite-volume conditional products, exact covariance cancellation, and both block localizations before this note was written. The final proof, quantitative relaxation estimate, nonlinear-cylinder extension, martingale limit, and time-reversal upgrade are checked in [the independent review](dynamic-block-review.md). No numerical computation or assumed critical dynamic exponent is used as proof.

The later [positive-response theorem](dynamic-response-memory.md), with [independent review](dynamic-response-memory-review.md), uses these block bounds to control the total spatial heat-bath response and exclude a nonconstant homogeneous Gaussian Markov dynamical candidate under its explicit additional hypotheses. An explicit Gaussian memory process matches the resulting diffusive exponents and numerical correction tradeoff, so no static Gaussian exclusion follows.
