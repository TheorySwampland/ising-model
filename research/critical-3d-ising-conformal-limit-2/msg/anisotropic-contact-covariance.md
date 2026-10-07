# Contact covariance of the anisotropic bond field

Date: 2026-10-07. In the actual infinite-volume free critical nearest-neighbor Ising state on \(\mathbb Z^3\), the symmetric trace-free directional bond field has a strictly positive constant covariance multiplier plus an \(O(|k|^2)\) remainder at zero momentum. The corresponding exact covariance estimate subtracts the contact term and bounds the remainder by the product of the two coefficient arrays' discrete gradient norms. For a fixed smooth source at a positive physical reflection gap, the unnormalized squared OS norm is \(O(N)\) for the symmetric or midpoint convention and \(O(N^2)\) for the common-anchor outgoing convention. The proof also identifies the covariance limit at normalization \(N^{-3/2}\) as a nonzero contact distribution.

This is a statement about actual covariances. It does not assert Gaussian convergence, convergence of higher moments, or identification of second moments of an arbitrary subsequential field law without uniform integrability.

The [completed independent review](anisotropic-contact-covariance-review.md) reconstructs the full proof and both supplements, equations (1)–(73), including the representative and alias passages, axial second-order coefficient, transverse-first reflection limit, and intrinsic midpoint source equivalence.

## Statement

All expectations below are in the same critical free state \(\mu_c\). Write
\[
 B_i(x)=\sigma_x\sigma_{x+e_i},\qquad
 K_i(x)=\tfrac12[B_i(x)+B_i(x-e_i)],\qquad
 Q_i(x)=K_i(x)-\tfrac13\sum_{j=0}^2K_j(x),
 \tag{1}
\]
and let \(P=I-\mathbf1\mathbf1^{\mathsf T}/3\). Thus \(Q=PK\), \(\sum_iQ_i=0\), and \(E Q_i=0\). Set \(S_{ij}=K_i-K_j\).

There is a bounded matrix Fourier multiplier \(\mathsf F(k)\), \(k\in[-\pi,\pi]^3\), for the covariance of \(Q\), and a constant \(\kappa\) such that
\[
 0<\operatorname{sech}^4(6\beta_c)\le\kappa<\infty,
 \qquad
 \underset{|k|_\infty<\delta}{\operatorname{ess\,sup}}
 \|\mathsf F(k)-\kappa P\|\longrightarrow0
 \quad(\delta\downarrow0).
 \tag{2}
\]
For fixed real Schwartz vector profiles \(h,g\), define actual spin observables
\[
 Z_N(h)=N^{-3/2}\sum_x h(x/N)^{\mathsf T}Q(x).
 \tag{3}
\]
Their series converge absolutely at each fixed \(N\), and
\[
 \boxed{
 \operatorname{Cov}(Z_N(h),Z_N(g))
 \longrightarrow\kappa\int_{\mathbb R^3}h(y)^{\mathsf T}Pg(y)\,dy.
 }
 \tag{4}
\]
The same conclusion holds with cell-average coefficients. In particular, the scalar difference \(S_{ij}\) has contact coefficient \(2\kappa\), since \(|e_i-e_j|^2=2\).

For \(f\in C_c^1(\{y_0>0\})\), all three centered sources
\[
 \begin{aligned}
 D_N^{\rm sym}(f)&=\sum_x f(x/N)S_{12}(x),\\
 D_N^{\rm out}(f)&=\sum_x f(x/N)[B_1(x)-B_2(x)],\\
 D_N^{\rm mid}(f)&=\sum_x\big[
 f((x+e_1/2)/N)(B_1(x)-E B_1(x))\\
 &\hspace{39mm}
 -f((x+e_2/2)/N)(B_2(x)-E B_2(x))\big]
 \end{aligned}
 \tag{5}
\]
satisfy, for the unchanged site reflection \(\theta(y_0,y_1,y_2)=(-y_0,y_1,y_2)\),
\[
 \boxed{
 0\le E[(\theta D_N^\bullet(f))D_N^\bullet(f)]
 =o(N^3),\qquad
 \bullet\in\{\mathrm{sym},\mathrm{out},\mathrm{mid}\}.
 }
 \tag{6}
\]
The first two sources are already mean zero by cubic symmetry. The explicit midpoint centering in (5) is part of the statement. Every endpoint remains in the positive half-space for all sufficiently large \(N\), since the compact physical support has a positive gap from the plane. The quantitative part below strengthens (6) to the gradient estimate (43), and to \(O(N)\) for symmetric \(C_c^1\) or midpoint \(C_c^2\) profiles and \(O(N^2)\) for outgoing \(C_c^1\) profiles.

## Bounded lattice covariance

The [anisotropic variance theorem](anisotropic-bond-variance.md), proved at commit `e5e97186074353518184aeba25dcbd3ef11e53d9`, applies to \(S_{ij}\) by the same argument. Indeed, the diagonal reflection exchanging coordinates \(i,j\) sends \(S_{ij}(x)\) to \(-S_{ij}(\vartheta x)\); its support still has only the three normal levels \(q(x)-1,q(x),q(x)+1\), where \(q=x_i-x_j\). Thus its lag matrices have the identical negative sign for lags at least two, and the matrix slicing inequality retains the same factor \(12\). The identity \(S_{12}=S_{10}-S_{20}\) permits the second slicing. Finally, its finitely many bond terms have a summable covariance bound on each body-diagonal line by the actual infrared estimate and Lebowitz inequality. No new decay assumption is introduced.

It follows that, for arbitrary finite real vector coefficient arrays \(h\),
\[
 \operatorname{Var}\Big(\sum_xh_x^{\mathsf T}Q(x)\Big)
 \le C\sum_x|Ph_x|^2.
 \tag{7}
\]
To see the passage from differences to (7), replace \(h\) by \(Ph\), write its contraction with \(K\) as \((Ph)_1S_{10}+(Ph)_2S_{20}\), and use variance subadditivity. The estimate extends to complex arrays by their real and imaginary parts, and to \(\ell^2\) arrays by completion.

Translation invariance and (7) give a bounded positive convolution operator on \(\ell^2(\mathbb Z^3;\mathbb C^3)\). Its Fourier representation is a measurable multiplier satisfying
\[
 0\preceq\mathsf F(k)\preceq CP
 \quad\hbox{almost everywhere}.
 \tag{8}
\]
Every \(K_i\), and hence every \(Q_i\), is a scalar under each axial coordinate reflection: reversing the axis of its bond exchanges its two summands in (1). Therefore \(\mathsf F\) is even in each momentum coordinate and is real symmetric. Coordinate permutations act simultaneously on momentum and on the three components of \(Q\).

It suffices initially to fix a real polarization \(a\perp\mathbf1\), put \(X_a(x)=a^{\mathsf T}K(x)\), and study the scalar multiplier
\[
 f_a(k)=a^{\mathsf T}\mathsf F(k)a,
 \qquad 0\le f_a\le C_a:=C|a|^2.
 \tag{9}
\]
The field \(X_a\) is even under every axial reflection and has support in normal layers \(-1,0,1\) along every axis.

## Positive transfer in the actual state

The critical-state construction needed here is the site- and bond-reflection argument in [the peer normal-regularity proof, Section 2](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/normal-regularity.md), at commit `d61b33ea525c15c8392e678a069a67374d2029d7`. Section 2 was read and independently reconstructed for this use. Its construction is reproduced below; none of its later regularity results is used.

Fix an axis \(e_j\). On cylinders supported in the closed half-space \(x_j\ge0\), site-plane reflection gives the positive form \((F,G)_\theta=E[(\Theta F)G]\), with \(\Theta\) antilinear. This remains valid when the observable uses plane spins: condition on those spins in a symmetric finite free box, then exhaust while keeping the cylinder fixed. Bond-plane positivity follows by expanding each crossing factor as \(\cosh\beta[1+\tanh\beta\,\sigma_-\sigma_+]\), a sum of nonnegative reflected squares. Both limits are the same critical free state.

Let \(U\) translate a cylinder by \(+e_j\), and take the Hilbert quotient of the site form. Translation invariance gives
\[
 (UF,G)_\theta=(F,UG)_\theta,
 \qquad \|U^nF\|_\theta^2=(F,U^{2n}F)_\theta,
 \qquad \|U^nF\|_\theta^2\le E|F|^2.
 \tag{10}
\]
Reflection Cauchy–Schwarz, iterated at times \(1,2,4,\ldots\), yields
\[
 \|UF\|_\theta\le
 \|F\|_\theta^{1-2^{-m}}
 (E|F|^2)^{2^{-m}/2}.
 \tag{11}
\]
A zero-norm cylinder stays null under \(U\); otherwise let \(m\to\infty\). Thus translation induces a bounded self-adjoint contraction \(T\). Bond-plane positivity gives \((F,TF)_\theta\ge0\), hence
\[
 0\le T\le I.
 \tag{12}
\]
This operator is defined directly on the actual critical reflection quotient; no auxiliary or unweighted transfer matrix is substituted.

For finite complex coefficients \(b_z\) on the tangential plane \(z_j=0\), take
\[
 F_b=\sum_z b_zX_a(z+e_j).
\]
Its normal support lies in \([0,2]\), so it is a legitimate closed-half observable. Axial evenness of \(X_a\) gives
\[
 c_{n+2}[b]:=\sum_{z,w}\overline b_zb_w
 E[X_a(z)X_a(w+(n+2)e_j)]
 =(F_b,T^nF_b)_\theta
 \qquad(n\ge0).
 \tag{13}
\]
In particular, every Hausdorff difference is nonnegative:
\[
 \sum_{q=0}^m(-1)^q\binom mq c_{n+2+q}[b]
 =(F_b,T^n(I-T)^mF_b)_\theta\ge0
 \quad(n,m\ge0).
 \tag{14}
\]
All observables used to establish (13)–(14) are finite cylinders.

## Tangential fiber and Poisson decomposition

Separate the chosen momentum coordinate as \(\omega=k_j\), and denote the other two by \(k'\). For almost every \(k'\), let
\[
 c_n(k')=\frac1{2\pi}\int_{-\pi}^{\pi}
 e^{in\omega}f_a(\omega,k')\,d\omega.
 \tag{15}
\]
These are real because \(f_a\) is even in \(\omega\), and \(|c_n(k')|\le C_a\). Expressing (14) through the tangential Fourier transform of \(b\), and testing every trigonometric polynomial, shows that its corresponding bounded fiber function is nonnegative almost everywhere. There are only countably many pairs \((n,m)\), so one full-measure set of tangential momenta satisfies all the Hausdorff inequalities simultaneously.

The Hausdorff moment theorem therefore gives, for each such fiber, a finite positive measure \(\mu_{k'}\) on \([0,1]\) with
\[
 c_n(k')=\int_{[0,1]}\lambda^{n-2}\,d\mu_{k'}(\lambda)
 \quad(n\ge2),\qquad
 \mu_{k'}([0,1])=c_2(k')\le C_a.
 \tag{16}
\]
Moment uniqueness makes this a measurable kernel: polynomial integrals are measurable, and uniform polynomial approximation determines every continuous integral. The Riemann–Lebesgue lemma applied to the bounded function in (15) gives \(c_n(k')\to0\), so \(\mu_{k'}\) has no atom at \(1\). This argument needs neither infinite-plane conditional independence nor a uniform estimate on finite cylinders of different widths.

For \(0\le\lambda<1\), write
\[
 P_\lambda(\omega)
 =\frac{1-\lambda^2}{1-2\lambda\cos\omega+\lambda^2}
 =1+2\sum_{n\ge1}\lambda^n\cos(n\omega).
 \tag{17}
\]
Split \(\mu_{k'}\) at \(\lambda=1/2\). The high part gives
\[
 g_j(\omega,k')=
 \int_{[1/2,1)}\lambda^{-2}P_\lambda(\omega)
 \,d\mu_{k'}(\lambda).
 \tag{18}
\]
This is integrable in \(\omega\), is nonnegative, and is nonincreasing for \(0<\omega<\pi\). Its normalized integral is at most \(4C_a\).

Define \(\ell_n(k')=\int_{[0,1/2)}\lambda^{n-2}d\mu_{k'}\) for \(n\ge2\). Matching Fourier coefficients gives the \(L^1\) identity
\[
 \begin{aligned}
 f_a(\omega,k')&=g_j(\omega,k')+R_j(\omega,k'),\\
 R_j&=c_0+2c_1\cos\omega
 -\int_{[1/2,1)}\lambda^{-2}
       [1+2\lambda\cos\omega]d\mu_{k'}\\
 &\hspace{6mm}+2\sum_{n\ge2}\ell_n\cos(n\omega).
 \end{aligned}
 \tag{19}
\]
All terms on the second and third lines define an even periodic \(C^2\) function, uniformly in the tangential fiber. Indeed,
\[
 |\ell_n|\le C_a2^{-(n-2)},\qquad
 \sum_{n\ge2}n^2 2^{-(n-2)}=22.
\]
Using \(|\sin(n\omega)|\le n\sin\omega\) on \([0,\pi]\), its derivative obeys
\[
 |\partial_\omega R_j(\omega,k')|
 \le(2+4+44)C_a\sin\omega
 =50C_a\sin\omega.
 \tag{20}
\]
The three contributions are the \(c_1\) term, the finite high-part correction, and the low-part series. Thus one constant works for every fiber and every coordinate axis.

## Essential limit at zero momentum

Set \(A_a=50C_a\) and, on the positive momentum octant, define
\[
 \widetilde f_a(k)
 =f_a(k)-A_a\sum_{j=0}^2(1-\cos k_j).
 \tag{21}
\]
Equations (18)–(20) imply that \(\widetilde f_a\) is nonincreasing in each positive coordinate for almost every fixed choice of the other coordinates. Equivalently, all three of its distributional coordinate derivatives are nonpositive. The sign of the correction in (21) matters: the bounded remainder may increase, so its maximal increase is subtracted.

Here is a direct resolution of the representative issue. Positive mollification preserves these distributional inequalities on every interior box. Hence, at any two Lebesgue points \(x,y\) with \(x_j<y_j\) for every \(j\), passing the same mollifier to zero gives \(\widetilde f_a(x)\ge\widetilde f_a(y)\). Let \(L_a\) be its essential supremum in \((0,\pi)^3\). Given \(\epsilon>0\), choose a Lebesgue point \(y\) with \(\widetilde f_a(y)>L_a-\epsilon\). Every Lebesgue point in a sufficiently small positive cube lies coordinatewise below \(y\), and therefore has value in \([L_a-\epsilon,L_a]\).

The correction in (21) tends uniformly to zero in that cube. Axial evenness extends the conclusion to all octants. We have proved an essential uniform limit, not a value chosen on a measure-zero diagonal:
\[
 \underset{|k|_\infty<\delta}{\operatorname{ess\,sup}}
 |f_a(k)-L_a|\longrightarrow0.
 \tag{22}
\]
In particular \(L_a\ge0\).

Apply this argument to a basis of the two-dimensional trace-free space and to the sums needed for polarization. The resulting entry limits give a real symmetric matrix \(\Sigma\), with \(\mathsf F(k)\to\Sigma\) in the same essential uniform sense. It annihilates \(\mathbf1\). Permutation covariance of the lattice field makes \(\Sigma\) commute with all coordinate permutations. Its diagonal entries are therefore equal, as are its off-diagonal entries, and \(\Sigma\mathbf1=0\) yields
\[
 \Sigma=\kappa P,\qquad \kappa\ge0.
 \tag{23}
\]
This proves existence and uniqueness of the zero-momentum covariance limit for the fixed critical lattice law. No continuum rotational or dilation invariance was assumed.

## Covariance scaling

For \(h_N(x)=h(x/N)\), lattice Parseval gives
\[
 N^{-3}\sum_x|h_N(x)|^2\longrightarrow\int|h|^2,
 \qquad
 N^{-3}\sum_x|h_N(x+e_j)-h_N(x)|^2\longrightarrow0.
 \tag{24}
\]
These hold for fixed smooth compact or Schwartz profiles, and also for fixed \(C_c^1\) profiles. Thus the proof of (4) extends to that last class, as needed in (28). The second statement makes the normalized Fourier \(L^2\) mass outside every fixed neighborhood of the origin tend to zero, since \(\sum_j|e^{ik_j}-1|^2\) is bounded below there.

The covariance in (4) has the exact representation
\[
 \operatorname{Cov}(Z_N(h),Z_N(g))
 =\frac{N^{-3}}{(2\pi)^3}\int_{[-\pi,\pi]^3}
 \widehat h_N(k)^*\mathsf F(k)\widehat g_N(k)\,dk.
 \tag{25}
\]
Inside a sufficiently small momentum cube, replace \(\mathsf F\) by \(\kappa P\) with an arbitrarily small uniform essential error using (22)–(23). Outside that cube, (8), (24), and Cauchy–Schwarz make the contribution vanish. Parseval for the constant matrix then gives (4).

For cell coefficients \(h_N(x)=N^3\int_{x/N+[0,1/N)^3}h\), the same argument applies. Jensen bounds their squared sum by \(N^3\|h\|_2^2\); their cell interpolants converge to \(h\) in \(L^2\), and translated-cell differences are bounded by the corresponding \(L^2\) translation differences of \(h\). Thus the limit does not depend on these two source conventions.

## Positive contact coefficient

A simple conditional-variance bound holds for every finite real nearest-neighbor bond polynomial
\[
 F=\sum_{e=\{x,y\}}c_e\sigma_x\sigma_y:
 \qquad
 \operatorname{Var}F\ge
 s_\beta^2\sum_ec_e^2,
 \qquad s_\beta=\operatorname{sech}^2(6\beta_c).
 \tag{26}
\]
To prove it, let \(I\) be the finite set of even-parity endpoints of its nonzero bonds. Conditional on all spins outside \(I\), the spins in \(I\) are independent, and each has conditional variance at least \(s_\beta\). Writing
\[
 F=\sum_{x\in I}\sigma_x A_x,\qquad
 A_x=\sum_{y\sim x}c_{\{x,y\}}\sigma_y,
\]
gives \(\operatorname{Var}F\ge s_\beta\sum_{x\in I}E A_x^2\). For each fixed \(x\), its six neighbors are odd and have no nearest-neighbor edges among themselves. Condition instead on the complement of that finite neighbor set. Their conditional independence and the same variance lower bound imply
\[
 E A_x^2\ge E\operatorname{Var}(A_x\mid\hbox{outside those neighbors})
 \ge s_\beta\sum_{y\sim x}c_{\{x,y\}}^2.
\]
Every nonzero edge has exactly one even endpoint, proving (26). Both conditional laws are finite-set DLR laws in the actual state.

Choose a nonzero smooth compact scalar \(f\) and a nonzero \(a\perp\mathbf1\). The observable \(\sum_x f(x/N)X_a(x)\) has physical bond coefficient
\[
 c_{\{x,x+e_i\}}=
 \tfrac12a_i[f(x/N)+f((x+e_i)/N)].
 \tag{27}
\]
Its squared coefficient sum divided by \(N^3\) tends to \(|a|^2\int f^2\). Combining (26) with (4) therefore gives \(\kappa\ge s_\beta^2>0\), completing (2).

## Positive-gap reflected source

For the symmetric source in (5), axial evenness gives \(\theta D_N^{\rm sym}(f)=D_N^{\rm sym}(f\circ\theta)\). Since the two compact supports are disjoint, (4) gives
\[
 N^{-3}E[(\theta D_N^{\rm sym}(f))D_N^{\rm sym}(f)]
 \longrightarrow2\kappa\int(f\circ\theta)f=0.
 \tag{28}
\]
The reflection form is nonnegative by actual site-plane positivity.

The coefficient of \(B_i(x)\) in the corresponding symmetric source, apart from the sign \(+\) for \(i=1\) and \(-\) for \(i=2\), is
\[
 \tfrac12[f(x/N)+f((x+e_i)/N)].
\]
Its difference from either the outgoing coefficient \(f(x/N)\) or the midpoint coefficient \(f((x+e_i/2)/N)\) is \(O(N^{-1})\) for fixed \(f\in C_c^1\). The centered remainder has \(O(N^3)\) coefficients in a fixed enlarged physical compact set. The actual infrared and Lebowitz bounds therefore give
\[
 \operatorname{Var}R_N
 \le CN^{-2}\sum_{x,y\in Q_{CN}}(1+|x-y|)^{-2}
 \le CN^2.
 \tag{29}
\]
This estimate concerns centered remainders; it does not assert a small uncentered midpoint mean. All original and comparison observables remain in the same positive-half algebra for large \(N\). Consequently \(\|R_N\|_\theta^2\le\operatorname{Var}R_N\), and the triangle inequality in that Hilbert quotient transfers (28) to the other two sources. This proves (6) with the original coefficients and normalization.

## Quantitative diagonal reflection

The same lattice structures give a rate for the multiplier, and hence a stronger separated bound:
\[
 \boxed{
 \|\mathsf F(k)-\kappa P\|
 \le C\sum_{j=0}^2(1-\cos k_j)
 \quad\hbox{almost everywhere on }[-\pi,\pi]^3.
 }
 \tag{30}
\]
The argument must keep the index-two diagonal sublattice and its high-momentum alias.

Fix distinct \(i,j,l\), and write
\[
 u_{ij}=e_i-e_j,\qquad
 f_{ij}(k)=u_{ij}^{\mathsf T}\mathsf F(k)u_{ij},\qquad
 v=e_i-e_j,\quad w=e_i+e_j.
\]
In \(u_{ij}\), the vectors index field components; in \(v,w\), they index spatial translations. The sublattice
\[
 \Lambda_{ij}=\mathbb Zv+\mathbb Zw+\mathbb Ze_l
 =\{x:x_i-x_j\hbox{ is even}\}
\]
has index two. The multiplier for the restriction of \(S_{ij}\) to it is
\[
 \begin{aligned}
 H_{ij}(\alpha,\eta,\zeta)
 =\tfrac12\big[&f_{ij}(k_i,k_j,\zeta)\\
 &+f_{ij}(k_i+\pi,k_j+\pi,\zeta)\big],\\
 k_i&=(\eta+\alpha)/2,\qquad
 k_j=(\eta-\alpha)/2.
 \end{aligned}
 \tag{31}
\]
All momenta are read modulo \(2\pi\). Formula (31) follows from the two preimages of normalized Haar measure under \((k_i,k_j)\mapsto(k_i-k_j,k_i+k_j)\); in particular the factor \(1/2\) is required. Here \(\alpha\) is conjugate to translation by \(v\), and \(\eta\) is conjugate to translation by \(w\).

The diagonal reflections \(\vartheta_cx=\rho_{ij}x+cv\), with fixed plane \(x_i-x_j=c\), are site-plane positive. Translation by \(v\) induces a positive contraction on the diagonal reflection quotient: the dyadic argument (10)–(12) applies unchanged, and positivity of its one-step quadratic form uses the site reflection at \(c=1\). No half-lattice translation is used.

For finite tangential coefficients on \(\mathbb Zw+\mathbb Ze_l\), shift \(S_{ij}\) by \(v\). Its support has diagonal normal levels \(1,2,3\), so it is in the positive-half algebra for the plane \(c=0\). Since \(S_{ij}\) is odd under this reflection, its diagonal covariance coefficients satisfy
\[
 -c_{n+2}[b]=(F_b,T_v^nF_b)_{\vartheta_0}\ge0,
 \qquad n\ge0.
 \tag{32}
\]
The complete Hausdorff inequalities hold with the same minus sign. Apply the fiber construction used in (15)–(19) to the bounded multiplier \(H_{ij}\). Its large-lag part now has the opposite sign. Thus, for almost every tangential fiber,
\[
 H_{ij}(\alpha,\eta,\zeta)
 =-g_{ij}(\alpha,\eta,\zeta)
   +R_{ij}(\alpha,\eta,\zeta),
\]
where \(g_{ij}\) is nonnegative and nonincreasing on \(0<\alpha<\pi\), and \(|\partial_\alpha R_{ij}|\le C\sin\alpha\). The normal limit at zero exists after the bounded monotone correction. Consequently
\[
 H_{ij}(\alpha,\eta,\zeta)
 \ge H_{ij}(0,\eta,\zeta)-C(1-\cos\alpha)
 \quad(0\le\alpha\le\pi).
 \tag{33}
\]
The value at zero denotes this fiber limit, not an unproved choice of value on a null set.

## Removal of the alias

The axial decomposition (18)–(20) gives more than monotonicity. On any fixed region \(\delta\le|k_r|\le\pi\), its first two derivatives in \(k_r\) are uniformly bounded, independently of the other momenta: the Poisson denominator stays away from zero and the measure mass is uniformly bounded. In particular the bound is uniform near \(k_r=\pi\). Even periodicity makes the first derivative vanish at \(\pi\).

For almost every fixed \(\zeta\), the multiplier has a jointly continuous representative in \((k_i,k_j)\) wherever neither coordinate is zero. Indeed, the separate first-derivative bounds give bounded weak derivatives on each rectangle away from those axes, and hence a locally Lipschitz representative there. Near the alias corner, apply the one-coordinate second-derivative bound successively in the two coordinates. This gives
\[
 \left|f_{ij}(\pi+s,\pi+t,\zeta)
       -f_{ij}(\pi,\pi,\zeta)\right|
 \le C(s^2+t^2)
 \tag{34}
\]
for small \(s,t\), uniformly in the good \(\zeta\) fibers. No mixed derivative is needed.

Let \(L_{ij}(\zeta)\) be the essential limit of \(f_{ij}(s,t,\zeta)\) as \((s,t)\downarrow(0,0)\). It exists by the two-coordinate version of the monotone-corner argument following (21). To use (33), first fix a good \(\zeta\), then choose good nonzero fibers \(\eta\to0\). For such \(\eta\), the point \(\alpha=0\) corresponds to \((k_i,k_j)=(\eta/2,\eta/2)\), away from the two coordinate axes. Local continuity therefore identifies the fiber value in (33) with the actual continuous representative of (31). Similarly, for a fixed small positive \(t\), the point \(\alpha=2t\) stays away from those axes when \(|\eta|<t\).

Apply (33) at \(\alpha=2t\) and then let these good \(\eta\) tend to zero. Local continuity handles its left side; the pair-corner limit handles the low-momentum part on its right side. Equation (34) controls the difference of the alias terms. This proves
\[
 f_{ij}(t,-t,\zeta)\ge L_{ij}(\zeta)-Ct^2.
 \tag{35}
\]
One can first perform this passage for rational \(t\), then extend by local continuity. Thus no representation was specialized directly to the possibly exceptional fiber \(\eta=0\).

Axial evenness gives \(f_{ij}(t,-t,\zeta)=f_{ij}(t,t,\zeta)\). The axial monotone correction gives the reverse bound by \(L_{ij}(\zeta)+Ct^2\). Finally, for arbitrary small \(k_i,k_j\), sandwich the corrected function between its pair-corner value and its value at \((r,r)\), where \(r=\max(|k_i|,|k_j|)\). We obtain the uniform pair estimate
\[
 \left|f_{ij}(k_i,k_j,\zeta)-L_{ij}(\zeta)\right|
 \le C(k_i^2+k_j^2).
 \tag{36}
\]

## Third coordinate and matrix order

The axial correction is valid in matrix order. Specifically, one constant \(A\), independent of the polarization, makes
\[
 \mathsf M(k)=\mathsf F(k)
 -A\sum_r(1-\cos k_r)P
 \tag{37}
\]
nonincreasing in each positive coordinate in Loewner order. This follows by applying (20) to a countable dense set of polarizations, with its bound proportional to \(|a|^2\), and then using continuity of quadratic forms.

Here is the boundary convention used in this step. On the open positive octant, the axial derivative bounds give a locally Lipschitz representative of \(\mathsf F\), so the monotonicity of \(\mathsf M\) holds pointwise there. At a point on the closed octant define its right limit by \(\lim_{\epsilon\downarrow0}\mathsf M(k+\epsilon\mathbf1)\). This limit exists by bounded Loewner monotonicity. The interior derivative bounds remain uniform when a specified positive coordinate is kept away from zero, so right limits commute with fixing those positive coordinates. Uniform inequalities such as (36) therefore pass to this convention, including a zero remaining coordinate. At the origin the right limit is \(\Sigma=\kappa P\), by (22)–(23).

In particular, on this representative,
\[
 \mathsf A(k)=\Sigma-\mathsf F(k)
 +A\sum_r(1-\cos k_r)P\succeq0
 \tag{38}
\]
near the closed positive corner. Fix \(k=t e_l\). Estimate (36) for the differences \(u_{il}\) and \(u_{jl}\), whose controlled pairs both include the \(l\)-th coordinate, gives
\[
 u_{il}^{\mathsf T}\mathsf A(t e_l)u_{il}
 +u_{jl}^{\mathsf T}\mathsf A(t e_l)u_{jl}
 \le Ct^2.
 \tag{39}
\]
Their pair-corner values at the zero remaining coordinate are their entries of \(\Sigma\). Since \(u_{ij}=u_{il}-u_{jl}\), positivity in (38) gives
\[
 u_{ij}^{\mathsf T}\mathsf A(t e_l)u_{ij}
 \le2u_{il}^{\mathsf T}\mathsf A(t e_l)u_{il}
   +2u_{jl}^{\mathsf T}\mathsf A(t e_l)u_{jl}
 \le Ct^2.
 \tag{40}
\]
Equations (38) and (40) control the previously missing coordinate of \(L_{ij}\). Together with (36), they yield
\[
 |f_{ij}(k)-u_{ij}^{\mathsf T}\Sigma u_{ij}|
 \le C|k|^2
 \tag{41}
\]
near the origin. The three difference quadratic forms determine the full symmetric matrix on the two-dimensional trace-free space, so the same estimate holds for \(\|\mathsf F(k)-\Sigma\|\). Away from the origin, boundedness of the multiplier and a positive lower bound on \(\sum_r(1-\cos k_r)\) extend it to (30).

## Gradient bound and physical source

For a finite vector array \(h\), put
\[
 \mathcal D(h)=\sum_{x,r}|h_{x+e_r}-h_x|^2,
 \qquad Q(h)=\sum_xh_x^{\mathsf T}Q(x).
\]
Equation (30), Fourier Cauchy–Schwarz, and Parseval give the exact lattice estimate
\[
 \boxed{
 \left|\operatorname{Cov}(Q(h),Q(g))
       -\kappa\sum_x h_x^{\mathsf T}Pg_x\right|
 \le C\sqrt{\mathcal D(Ph)\mathcal D(Pg)}.
 }
 \tag{42}
\]
The identity \(\int\sum_r(1-\cos k_r)|\widehat h|^2\,dk/(2\pi)^3=\mathcal D(h)/2\) fixes the gradient normalization; its constant is absorbed in \(C\).

Suppose every anchor with \(Ph_x\ne0\), together with all endpoints of the local bonds used at that anchor, lies strictly on the positive side of the unchanged time plane. The reflected projected coefficient array has the same \(\mathcal D\), and its anchor support is disjoint from that of \(Ph\). Thus the contact term in (42) is exactly zero and
\[
 0\le\|Q(h)\|_\theta^2\le C\mathcal D(Ph).
 \tag{43}
\]
For \(h_x=(e_1-e_2)f(x/N)\), with fixed \(f\in C_c^1(\{y_0>0\})\), the right side is \(O(N)\). Therefore
\[
 \|D_N^{\rm sym}(f)\|_\theta^2\le C_fN.
 \tag{44}
\]

For a fixed \(f\in C_c^2(\{y_0>0\})\), the midpoint convention retains this order. The coefficient difference between \(\tfrac12[f(x/N)+f((x+e_i)/N)]\) and \(f((x+e_i/2)/N)\) is now \(O(N^{-2})\). The centered remainder estimate used in (29) improves to \(\operatorname{Var}R_N\le CN^{-4}N^4\le C\). Combining it with (44) in the positive reflection quotient gives
\[
 \boxed{\|D_N^{\rm mid}(f)\|_\theta^2\le C_fN.}
 \tag{45}
\]
For the common-anchor outgoing convention, the coefficient error is only \(O(N^{-1})\). Its proved conclusion from (29) and (44) is
\[
 \|D_N^{\rm out}(f)\|_\theta^2\le C_fN^2
 \qquad(f\in C_c^1(\{y_0>0\})).
 \tag{46}
\]
The source convention, baseline centering, and positive physical support gap are retained in each statement. No replacement of the original forward source by a midpoint source is implicit.

## Scope

The contact-subtracted gradient estimate (42) holds for every finite vector coefficient array. It improves the previous volume-order reflected bound to \(O(N)\) for the stated symmetric or midpoint smooth source, with its original positive physical gap. The outgoing convention has the distinct proved bound \(O(N^2)\). In mesh notation these are \(O(a^{-1})\) and \(O(a^{-2})\), respectively.

These upper bounds still diverge and prove neither divergence nor uniform boundedness of the actual separated norm. No nonzero mixed response to the scalar packet or positive lower bound on the normalization-invariant certificate ratio has been obtained. The N/F target remains open.

The multiplier and covariance statements are unconditional for the specified critical model. They do not use a stronger two-point power upper bound, a Gaussian scaling premise, or a different lattice law. The positive ordinary contact coefficient does not give a positive separated OS norm: disjoint reflected supports annihilate precisely this contribution.

## Second-order axial supplement

Date: 2026-10-07. The preceding proof has a further consequence for each canonical axial restriction. Its quadratic coefficient exists, its positive covariance tail has a finite second moment, and the resulting nearest-neighbor derivative contact can be identified. These are statements in the same actual critical state. They do not establish a joint quadratic Taylor expansion of the three-dimensional multiplier.

Fix an axis \(j\), use the closed-octant representative specified after (37), and define
\[
 \mathsf F_j(t)=\mathsf F(t e_j),\qquad
 C_n^{(j)}=\frac1{2\pi}\int_{-\pi}^{\pi}
 e^{int}\mathsf F_j(t)\,dt.
 \tag{47}
\]
The negative half of the axis is defined by evenness and the endpoints periodically. These coefficients are Fourier coefficients of the canonical transverse zero mode. No absolute convergence of a transverse covariance sum is being assumed.

First, the axial density in (47) is a legitimate limit of the good tangential fibers from (15). On every region \(\delta\le |t|\le\pi\), the normal first-derivative bound following (33) is uniform in the tangential momenta. Loewner monotonicity of (37) gives a path-independent tangential corner limit for each fixed nonzero \(t\). Equicontinuity then gives uniform convergence on that region. On \(|t|\le\delta\), (30) bounds both a nearby fiber and its canonical axial value by \(C\delta^2\) from \(\kappa P\), once both tangential coordinates are at most \(\delta\). Thus convergence of the complete one-dimensional density is uniform as the tangential coordinates tend to zero through good fibers. Axial evenness handles their signs. The same reasoning applies to every axis.

Every Fourier coefficient therefore converges, and all the matrix Hausdorff inequalities pass to (47). In particular, there is a finite positive matrix measure \(M_j\) on \([0,1]\), annihilating \(\mathbf1\), such that
\[
 C_n^{(j)}=\int_{[0,1]}\lambda^{n-2}\,dM_j(\lambda)
 \succeq0\quad(n\ge2).
 \tag{48}
\]
One may construct this measure by polarization of the scalar Hausdorff measures; uniqueness of their moments makes the resulting matrix measure positive. It has no atom at \(1\), since the Fourier coefficients of the continuous density \(\mathsf F_j\) tend to zero. This passage never specializes the original almost-everywhere representation to an unverified exceptional fiber.

### Weighted covariance sum

Abel convergence of the continuous density at \(t=0\), combined with positivity in (48), gives the positive matrix sum
\[
 \sum_{n\ge2}C_n^{(j)}
 =\tfrac12\big[\kappa P-C_0^{(j)}-2C_1^{(j)}\big].
 \tag{49}
\]
Indeed the Abel weights increase to one, so monotone convergence applies to every nonnegative quadratic form. Taking traces shows that the series converges absolutely in matrix norm. Its Fourier series consequently represents \(\mathsf F_j\) uniformly. Subtracting its value at zero gives
\[
 2\sum_{n\ge2}(1-\cos nt)C_n^{(j)}
 =\kappa P-\mathsf F_j(t)
   -2(1-\cos t)C_1^{(j)}.
 \tag{50}
\]
The left side is positive semidefinite and the right side is \(O(t^2)\) by (30). Divide any finite partial sum on the left by \(t^2\), bound it by the full sum, and let \(t\to0\). The resulting partial sums of \(\sum n^2C_n^{(j)}\) are bounded in matrix order. Positivity and the finite-dimensional trace therefore prove
\[
 \begin{aligned}
 &\sum_{n\ge2}n^2\|C_n^{(j)}\|<\infty,\\
 D_j:=\sum_{n\ge2}n^2 C_n^{(j)}
 &=\int_{[0,1)}
   \frac{4-3\lambda+\lambda^2}{(1-\lambda)^3}
   \,dM_j(\lambda).
 \end{aligned}
 \tag{51}
\]
The scalar kernel at \(\lambda=0\) equals \(4\), as required for the lag-two term. The equality follows by summing the nonnegative series \(\sum_{n\ge2}n^2\lambda^{n-2}\).

In the Poisson decomposition, (51) is precisely the finiteness of the high-part inverse-third moment:
\[
 I_j:=\int_{[1/2,1)}
 \frac{1+\lambda}{\lambda(1-\lambda)^3}
 \,dM_j(\lambda)
 <\infty.
 \tag{52}
\]
Here finiteness means a finite positive matrix, equivalently a finite trace integral. For the matrix high Poisson part \(g_j(t)=\int_{[1/2,1)}\lambda^{-2}P_\lambda(t)\,dM_j(\lambda)\), the loss quotient is
\[
 \frac{g_j(0)-g_j(t)}{2(1-\cos t)}
 =\int_{[1/2,1)}
 \frac{1+\lambda}
 {\lambda(1-\lambda)[(1-\lambda)^2+2\lambda(1-\cos t)]}
 \,dM_j(\lambda),
\]
which increases to \(I_j\) as \(t\downarrow0\). The kernel in (51) equals the kernel in (52) minus \(1/\lambda\) on this high part; its low part is uniformly bounded. Thus both formulations give the same integrability statement, with all short-lag corrections retained.

The weighted norm convergence in (51) allows twice differentiating the axial Fourier series uniformly. In particular \(\mathsf F_j\) is \(C^2\) on the circle, and
\[
 \boxed{
 \mathsf F(t e_j)=\kappa P+t^2 B_j+o(t^2),\qquad
 B_j=-C_1^{(j)}-D_j.
 }
 \tag{53}
\]
Thus its second derivative at zero is \(2B_j\), including the unconstrained lag-one contribution. The Hausdorff representation also makes \(C_n^{(j)}\) nonincreasing in Loewner order for \(n\ge2\). For \(\lceil n/2\rceil\le r\le n\), one has \(C_r^{(j)}\succeq C_n^{(j)}\). Comparison with this block of the vanishing weighted tail in (51) proves
\[
 \boxed{n^3\|C_n^{(j)}\|\longrightarrow0.}
 \tag{54}
\]
This is an actual decay statement for the transverse zero-mode coefficients defined in (47).

### Cubic coefficient and derivative contact

The permutation fixing the spatial axis \(j\) and exchanging the other two axes also fixes \(B_j\) by conjugation on field components. Its two one-dimensional eigenspaces in the trace-free component space are spanned by \(Pe_j\) and by the difference of the other two component vectors. Since \(|Pe_j|^2=2/3\), put
\[
 R_j=\tfrac32(Pe_j)(Pe_j)^{\mathsf T},\qquad
 B_j=b_LR_j+b_T(P-R_j).
 \tag{55}
\]
Here \(R_j\) is an orthogonal rank-one projection. Permuting the three axes shows that the same two finite real coefficients \(b_L,b_T\) work for every \(j\). No sign for either coefficient is asserted.

A canonical finite-range contact multiplier is therefore
\[
 \mathsf J(k)=\kappa P+
 2\sum_{j=0}^2 B_j(1-\cos k_j).
 \tag{56}
\]
It is the unique correction of this specified nearest-neighbor cosine form with the axial jets (53). Adding a finite-range term of order \(|k|^4\), for example, preserves those jets; no uniqueness among all finite-range corrections is asserted. Its real-space bilinear form is
\[
 \kappa\sum_x h_x^{\mathsf T}Pg_x
 +\sum_{x,j}(h_{x+e_j}-h_x)^{\mathsf T}
 B_j(g_{x+e_j}-g_x).
 \tag{57}
\]
The Fourier kernel in (56) is supported at displacement zero and at the six nearest neighbors. Hence (57) vanishes exactly between two coefficient supports whose lattice distance exceeds one, in particular between the reflected compact sources at the fixed positive physical gap for all sufficiently large \(N\).

Subtracting (56) is justified. The proved remainder is still globally \(O(\sum_j(1-\cos k_j))\), and is \(o(t^2)\) on each individual axis. No joint \(o(|k|^2)\) statement follows here. In particular, the argument does not justify exchanging (51) with a tangential momentum tending to zero: uniform convergence of the unweighted densities does not imply uniform integrability of their inverse-third spectral moments. An angular degree-two remainder has not been eliminated for the actual bond field.

### Transverse zero-mode reflection estimate

There is a restricted separated-source consequence of (51). Fix a real bounded vector profile \(h\) with compact support in \((\delta,M)\), where \(0<\delta<M<\infty\). Let \(W_L\) be the square \(\{-L,\ldots,L\}^2\) in the integer plane perpendicular to \(e_j\), and use reflection \(\theta_j\) in the plane \(x_j=0\). Define the actual finite observable
\[
 H_{N,L}=|W_L|^{-1/2}
 \sum_{z\in W_L}\sum_{n\in\mathbb Z}
 h(n/N)^{\mathsf T}Q(z+n e_j).
 \tag{58}
\]
Its full local support lies in the positive half-space for large \(N\). For each fixed \(N\), the normalized transverse square produces a product Fejér kernel. The uniform boundary passage before (48) therefore gives
\[
 \begin{aligned}
 J_N&:=\lim_{L\to\infty}\|H_{N,L}\|_{\theta_j}^2\\
 &=\sum_{n,m}h(n/N)^{\mathsf T}
 C_{n+m}^{(j)}h(m/N)\ge0.
 \end{aligned}
 \tag{59}
\]
This formula is a limit of finite observables, not an assertion that an unsmeared infinite-plane observable exists. Every contributing \(n+m\) is at least \(2\delta N\), and there are at most \(C_hN\) pairs with a prescribed sum. Consequently
\[
 \begin{aligned}
 0\le J_N
 &\le C_hN\sum_{r\ge2\delta N}\|C_r^{(j)}\|\\
 &\le \frac{C_h}{N}
       \sum_{r\ge2\delta N}r^2\|C_r^{(j)}\|
 =o(N^{-1}),\\
 \boxed{\lim_{N\to\infty}N\lim_{L\to\infty}
 \|H_{N,L}\|_{\theta_j}^2=0.}
 \end{aligned}
 \tag{60}
\]
The integer lower cutoff can be rounded up without affecting the estimate. The order of limits is essential. For a smooth profile this improves the corresponding transverse-limit bound \(O(N^{-1})\) obtained from (43), but it supplies no uniform approximation at \(L\asymp N\). The fixed compact three-dimensional source bound remains \(O(N)\), and no new nonzero mixed response or N/F certificate is proved by this supplement.

## Midpoint source equivalence

Date: 2026-10-07. This supplement compares exactly the centered midpoint and symmetric sources in (5), at their original unnormalized coefficients. It gives an intrinsic sufficient condition for their difference to vanish. Neither a point-field limit nor a global two-point power envelope is needed.

Write
\[
 G(z)=E[\sigma_0\sigma_z],\qquad
 \Lambda_N=\{z\in\mathbb Z^3:|z|_\infty\le N\},\qquad
 \chi_N=\sum_{z\in\Lambda_N}G(z),\qquad
 r_N=\frac{\chi_N}{N^2},\quad N\ge1.
 \tag{61}
\]
The scale \(N\) may be real. Fix \(f\in C_c^2(\{y_0>0\})\), keep the time reflection \(\theta\) from (6), and set
\[
 R_N=D_N^{\rm mid}(f)-D_N^{\rm sym}(f).
 \tag{62}
\]
For all sufficiently large \(N\), there is a constant depending on the model and this fixed profile such that
\[
 \boxed{
 E R_N^2=\operatorname{Var}R_N\le C_f r_N^{1/2},
 \qquad
 0\le\|R_N\|_\theta^2\le C_f r_N^2.
 }
 \tag{63}
\]
These inequalities are unconditional. Thus along any sequence for which \(\chi_N=o(N^2)\), both the ordinary \(L^2\) norm and the reflection norm of this difference tend to zero. The condition \(\chi_N=o(N^2)\) is not asserted unconditionally here.

### Susceptibility and bubble comparison

For every fixed \(A\ge1\),
\[
 \chi_{AN}\le C_A\chi_N,
 \qquad
 \sum_{z\in\Lambda_{AN}}G(z)^2\le C_A\sqrt{\chi_N}.
 \tag{64}
\]
The first inequality has a direct covariance proof. Let \(M=\lceil AN\rceil\). In the variance of the spin sum over \(\Lambda_M\), each displacement in \(\Lambda_M\) occurs at least \((M+1)^3\) times, so
\[
 \operatorname{Var}\Big(\sum_{x\in\Lambda_M}\sigma_x\Big)
 \ge (M+1)^3\chi_M.
\]
Partition \(\Lambda_M\) into \(J\le C_A\) boxes, each of \(\ell^\infty\) diameter at most \(N\). By \(G\ge0\), the variance of the spin sum on a box \(U\) is at most \(|U|\chi_N\). Covariance Cauchy–Schwarz for the sum of these \(J\) variables gives an upper bound \(J|\Lambda_M|\chi_N\). Since \(|\Lambda_M|/(M+1)^3\le8\), this proves the first part of (64), including integer rounding.

For the second part use the actual infrared estimate \(G(z)\le C(1+|z|_\infty)^{-1}\) already used in the main proof. Put \(L=\sqrt{\chi_M}\ge1\). The contribution of \(|z|_\infty\le L\) to the squared-correlation sum is at most \(CL\). On the remaining sites, \(G(z)^2\le (C/L)G(z)\), so their contribution is at most \(C\chi_M/L\). This remains valid if \(L>M\), when the remaining region is empty. The first part of (64) now yields the claimed square-root bound.

MMS also gives, for every fixed \(\delta>0\),
\[
 \sup_{|z|_\infty\ge\delta N}G(z)
 \le C_\delta\frac{\chi_N}{N^3}
 \qquad\hbox{for all sufficiently large }N.
 \tag{65}
\]
Indeed, [Proposition 5.1, equation (5.4), of Aizenman–Duminil-Copin](https://arxiv.org/html/1912.07973v4) gives \(G(u)\ge G(z)\) when \(|z|_\infty\ge3|u|_\infty\). Average over the box of radius \(\lfloor\min(\delta/4,1/2)N\rfloor\), which lies in \(\Lambda_N\) and has at least \(c_\delta N^3\) sites for large \(N\). This proves (65) directly in the actual critical state. It is a susceptibility estimate, not an inference from a pointwise field limit.

### Exact centered remainder

Reindexing the two symmetric bonds in (5) gives the exact expression
\[
 \begin{aligned}
 R_N&=\sum_x\big[
 a_{N,1}(x)(B_1(x)-E B_1)
 -a_{N,2}(x)(B_2(x)-E B_2)\big],\\
 a_{N,i}(x)
 &=f((x+e_i/2)/N)
 -\tfrac12\big[f(x/N)+f((x+e_i)/N)\big].
 \end{aligned}
 \tag{66}
\]
The symmetric source itself is already centered; its total directional coefficient sum is zero after this reindexing. Thus (66) retains precisely the midpoint centering in (5), and \(E R_N=0\).

Taylor's theorem for this fixed \(C_c^2\) function gives
\[
 \sup_{x,i}|a_{N,i}(x)|\le C_fN^{-2},\qquad
 \#\{(x,i):a_{N,i}(x)\ne0\}\le C_fN^3,
 \qquad
 \sum_{x,i}|a_{N,i}(x)|\le C_fN.
 \tag{67}
\]
All anchors lie in a fixed enlarged physical compact set. Since the original support has a positive time gap and every reindexing moves an endpoint by at most one lattice step, the full remainder support stays strictly positive for large \(N\).

Apply the ordinary Lebowitz bond bound to (66). Its two products of correlations have endpoint shifts of at most two lattice units. The inequality \(2ab\le a^2+b^2\), followed by summing the displacement and enlarging a fixed box, gives
\[
 \operatorname{Var}R_N
 \le C_fN^{-4}N^3
       \sum_{z\in\Lambda_{AN}}G(z)^2
 \le C_fN^{-1}\sqrt{\chi_N}
 =C_fr_N^{1/2}.
 \tag{68}
\]
The fixed \(A\) depends only on the source compact set; constants absorb the finite endpoint shifts. This proves the first part of (63) without using any reflected covariance comparison.

For the reflection form, every pair of spin endpoints from the remainder and its reflection is separated by at least \(\delta_f N\), for a fixed \(\delta_f>0\). Apply (65) to both correlations in each Lebowitz product. The squared total coefficient mass in (67) then gives
\[
 0\le\|R_N\|_\theta^2
 \le C_f N^2\left(\frac{\chi_N}{N^3}\right)^2
 =C_f r_N^2.
 \tag{69}
\]
Nonnegativity comes from actual site-reflection positivity for the centered remainder. This proves the second part of (63), at the original plane and physical support gap.

### Fixed-power law subsequence

Suppose an already existing subsequence \(N_k\to\infty\) has a fixed normalization
\[
 \Phi_N(\varphi)=cN^{\Delta-3}
 \sum_x\sigma_x\varphi(x/N),\qquad c>0,
 \tag{70}
\]
with \(\Delta>1/2\), and the random distributions converge in law along that subsequence. In fact, only tightness of one fixed nonnegative smooth compact plateau test \(\varphi\ge1\) on \([-1,1]^3\) is needed below.

For this test the ordinary Ising Wick bound gives
\(E\Phi_N(\varphi)^4\le3(E\Phi_N(\varphi)^2)^2\). Paley–Zygmund applied to its square gives probability at least \(1/12\) of reaching half its second moment. Tightness therefore forces \(\sup_k E\Phi_{N_k}(\varphi)^2<\infty\): an unbounded subsequence of second moments would put this fixed positive probability at arbitrarily large values. Positivity of \(G\) and the same block pair count as above give
\[
 E\Phi_N(\varphi)^2
 \ge c^2N^{2\Delta-6}(\lfloor N\rfloor+1)^3\chi_N,
 \qquad
 \chi_N\le C N^{3-2\Delta}
 \quad\hbox{along the given subsequence}.
 \tag{71}
\]
No convergence of a pointwise two-point kernel, no additional moment-convergence premise, and no global power envelope were used in this implication.

Consequently (63) yields on that same subsequence
\[
 \boxed{
 \operatorname{Var}R_N\le C_f N^{(1-2\Delta)/2}\longrightarrow0,
 \qquad
 \|R_N\|_\theta^2\le C_f N^{2-4\Delta}\longrightarrow0.
 }
 \tag{72}
\]
The constants may depend on the fixed profile, the fixed normalization, and the bound for this one test on the chosen subsequence.

### Response and scope

For any actual positive-half observable \(F_N\) with uniformly bounded reflection norm, the difference of the two reflected responses obeys
\[
 \left|(D_N^{\rm mid}(f),F_N)_\theta
       -(D_N^{\rm sym}(f),F_N)_\theta\right|
 \le C_f r_N\|F_N\|_\theta.
 \tag{73}
\]
Thus it tends to zero under the intrinsic condition, and is \(O(N^{1-2\Delta})\) on the law subsequence above. Reflection-norm triangle inequalities also show that the two source norms differ by at most \(C_fr_N\). The ordinary response difference against any uniformly \(L^2\)-bounded observable tends to zero by the first bound in (63).

This comparison retains the original unnormalized source coefficients, the midpoint baseline centering, and the fixed reflection gap. It concerns only the midpoint and symmetric definitions in (5). The outgoing convention has a first-order coefficient remainder and is not covered by this vanishing assertion. No nonzero separated response, uniform compact stress norm, identification of an arbitrary global Ward score, or N/F lower certificate follows from source equivalence alone.

## Uniform fiber moment and finite-width reflection bound

Date: 2026-10-08. The positive-transfer second moment in (51) is uniformly bounded over every tangential momentum, using the subsequently adopted pointwise covariance and center-difference estimates. A smooth finite tangential window also gives an explicit error in the transverse limit (60). In particular, that reflection estimate now holds in a simultaneous limit when the tangential width grows faster than the normal scale. The bound for a fixed compact three-dimensional profile remains \(O(N)\).

### Additional covariance input

Keep exactly the symmetric field \(Q\) in (1), in the same infinite-volume free critical state, and write \(\mathsf C(x)=E[Q(0)Q(x)^{\mathsf T}]\). The additional input is equation (4) of the [anisotropic fusion adoption review](anisotropic-fusion-adoption-review.md): for each fixed lattice direction \(v\) and nonnegative integer \(m\),
\[
 \|\nabla_v^m\mathsf C(x)\|
 \le C_{m,v}(1+|x|)^{-5-m},
 \qquad
 \nabla_v\mathsf C(x)=\mathsf C(x+v)-\mathsf C(x).
 \tag{74}
\]
Its proof is the peer Dirichlet transfer theorem (DF4), with the actual hypothesis (HQ) supplied by (42). The adoption review pins the fully reconstructed transfer proof and its review; its own blob is a0bc42f1bbc8a8862aa6892c0e8a21fd1af27506, and the audited transfer-proof blob is a51e8ffcc5823000693a74635c7f653fd8845463. This supplement uses the zero-order case and the case of two differences in one tangential coordinate. The general fixed-order version is recorded below for completeness. These are differences of the bond center, not of the internal spin separation. No bound uniform in the differentiation order is required.

Fix an axis \(j\), identify its perpendicular integer plane \(H_j\) with \(\mathbb Z^2\), and take \(p\in[-\pi,\pi]^2\). Define
\[
 \begin{aligned}
 \mathsf K_n^{(j)}(p)
 &=\sum_{z\in H_j}e^{-ip\cdot z}\mathsf C(ne_j+z),\\
 \mathsf F(te_j+p)
 &=\sum_{n\in\mathbb Z}e^{-int}\mathsf K_n^{(j)}(p),\\
 \mathsf K_n^{(j)}(0)&=C_n^{(j)}.
 \end{aligned}
 \tag{75}
\]
All sums in the first two lines converge absolutely by (74). In particular, the first line is continuous in \(p\), and the full covariance multiplier has a continuous Fourier representative. It agrees almost everywhere with the multiplier already constructed, and agrees with its canonical axial restriction (47): the uniform tangential passage preceding (48) identifies the same continuous boundary value. The final equality in (75) therefore follows by taking the normal Fourier coefficient. Absolute transverse summation is a consequence of the new input here; it was not an assumption in (47).

Every coordinate reflection acts on \(Q\) as an even scalar without a component shift. Consequently \(\mathsf C(ne_j+z)\) is even in each tangential coordinate. The matrices in (75) are real symmetric and annihilate \(\mathbf1\).

### Tangential difference and weighted sum

In this subsection \(n\ge2\), and constants may depend on the fixed order but not on \(n,p\). Summing (74) over the two-dimensional plane gives
\[
 \begin{aligned}
 \sum_{z\in H_j}\|\mathsf C(ne_j+z)\|&\le Cn^{-3},\\
 \sum_{z\in H_j}|z|^2\|\mathsf C(ne_j+z)\|&\le Cn^{-1},\\
 \sum_{z\in H_j}\|\nabla_v^m\mathsf C(ne_j+z)\|
 &\le C_m n^{-3-m}
 \quad(v\hbox{ a tangential coordinate direction}).
 \end{aligned}
 \tag{76}
\]
These bounds follow by two-dimensional shell summation, or comparison with the corresponding radial integrals. For example, the second sum is bounded by a constant times \(\int_0^\infty r^3(n^2+r^2)^{-5/2}\,dr=C/n\). The finitely many central terms obey the same bound. The first tangential moment is absolutely summable and vanishes by evenness.

Put \(q=|p|\), with the Euclidean norm of the displayed torus representative. Subtract the vanishing first moment from the Fourier difference and use \(|e^{-iu}-1+iu|\le u^2/2\). For the second estimate below, choose a tangential coordinate with \(|p_\ell|\ge q/\sqrt2\) and sum by parts \(m\) times. Its Fourier factor satisfies \(|e^{ip_\ell}-1|\ge2|p_\ell|/\pi\). Combining this with the zero-order bound in (76) proves
\[
 \begin{aligned}
 \|\mathsf K_n^{(j)}(p)-\mathsf K_n^{(j)}(0)\|
 &\le Cq^2 n^{-1},\\
 \|\mathsf K_n^{(j)}(p)\|
 &\le C_m n^{-3}(1+nq)^{-m}.
 \end{aligned}
 \tag{77}
\]
The second line at \(q=0\) is just the zero-order estimate. At \(q>0\), summation by parts first gives \(C_mq^{-m}n^{-3-m}\); taking the smaller of this and \(Cn^{-3}\) gives the displayed form. Absolute convergence in (76) justifies the summation by parts. Only \(m=2\) will be needed for the weighted tail.

The resulting full-fiber improvement of (51) is
\[
 \boxed{
 \sup_{j=0,1,2}\ \sup_{p\in[-\pi,\pi]^2}
 \sum_{n\ge2}n^2\|\mathsf K_n^{(j)}(p)\|<\infty.
 }
 \tag{78}
\]
To prove it, set \(\mathcal B_j=\sum_{n\ge2}n^2\|C_n^{(j)}\|<\infty\), using (51). At \(p=0\), (78) is precisely this estimate. For \(0<q\le1\), split the sum at the real threshold \(q^{-1}\), without requiring it to be an integer:
\[
 \begin{aligned}
 \sum_{2\le n\le q^{-1}}n^2\|\mathsf K_n^{(j)}(p)\|
 &\le \mathcal B_j+Cq^2\sum_{2\le n\le q^{-1}}n
 \le \mathcal B_j+C,\\
 \sum_{\substack{n\ge2\\n>q^{-1}}}n^2
       \|\mathsf K_n^{(j)}(p)\|
 &\le Cq^{-2}\sum_{\substack{n\ge2\\n>q^{-1}}}n^{-3}
 \le C.
 \end{aligned}
 \tag{79}
\]
The first sum may be empty. For \(1\le q\le\sqrt2\pi\), the same \(m=2\) bound applies directly to every \(n\ge2\), and \(q^{-2}\sum n^{-3}\le C\). These three regimes prove (78). There are only three normal axes, so their finite constants can be maximized.

### Positive matrix measure and normal derivative

The matrix Hausdorff inequalities underlying (14) and (48) hold almost everywhere in \(p\). Each of their finite linear combinations is continuous by (75), so positivity extends to every \(p\). The Hausdorff theorem and polarization therefore give a finite positive matrix measure \(\mathcal M_{j,p}\), annihilating \(\mathbf1\), such that
\[
 \mathsf K_n^{(j)}(p)
 =\int_{[0,1]}\lambda^{n-2}\,d\mathcal M_{j,p}(\lambda)
 \succeq0,\qquad n\ge2.
 \tag{80}
\]
There is no atom at \(1\), since (76) implies \(\mathsf K_n^{(j)}(p)\to0\). As in (51), positive partial sums and monotone convergence give
\[
 \begin{aligned}
 \mathsf D_j(p)
 &:=\sum_{n\ge2}n^2\mathsf K_n^{(j)}(p)\\
 &=\int_{[0,1)}
 \frac{4-3\lambda+\lambda^2}{(1-\lambda)^3}
 \,d\mathcal M_{j,p}(\lambda),\\
 \sum_{n\ge2}n^2\|\mathsf K_n^{(j)}(p)\|
 &\le\operatorname{tr}\mathsf D_j(p)
 \le2\|\mathsf D_j(p)\|.
 \end{aligned}
 \tag{81}
\]
The last line uses positivity term by term and the fact that \(\mathsf D_j(p)\) acts on the two-dimensional trace-free component space. Conversely, \(\|\mathsf D_j(p)\|\le\sum n^2\|\mathsf K_n^{(j)}(p)\|\). Thus no dimension-dependent tangential cutoff enters the matrix-norm argument. Since \(2\le4-3\lambda+\lambda^2\le4\) on \([0,1]\), (78) and (81) imply
\[
 \sup_{j,p}\int_{[0,1)}(1-\lambda)^{-3}
       \,d\operatorname{tr}\mathcal M_{j,p}(\lambda)<\infty.
 \tag{82}
\]
The high-part Poisson moment from (52) is uniformly bounded as well: on \([1/2,1)\), its kernel is at most \(3(1-\lambda)^{-3}\). This is uniform boundedness of the weighted measures, not uniform integrability near \(\lambda=1\).

For each fixed \(p\), the normal cosine series in (75) is twice continuously differentiable. Equation (78), together with the uniformly bounded lag-one coefficient, gives
\[
 \begin{aligned}
 \partial_t^2\mathsf F(te_j+p)
 &=-2\mathsf K_1^{(j)}(p)\cos t
   -2\sum_{n\ge2}n^2\mathsf K_n^{(j)}(p)\cos(nt),\\
 \sup_{j,p,t}\|\partial_t^2\mathsf F(te_j+p)\|&<\infty.
 \end{aligned}
 \tag{83}
\]
The differentiation is uniform in \(t\) for each fixed \(p\). The bound is uniform in \(p\), but the proof does not give uniform convergence of the differentiated tails as \(p\to0\), or joint continuity of these second derivatives at zero momentum.

### Smooth finite tangential window

Fix a real bounded vector profile \(h\), supported in \([\delta,M]\) for \(0<\delta<M<\infty\), and a real \(g\in C_c^1(\mathbb R^2)\). Let \(N,L\ge1\) be real scales. On the same lattice and with the same site reflection \(\theta_j\), define
\[
 \begin{aligned}
 b_L(z)&=L^{-1}g(z/L),\qquad h_n=h(n/N),\\
 A_{N,L}
 &=\sum_{z\in H_j}\sum_{n\in\mathbb Z}
 b_L(z)h_n^{\mathsf T}Q(z+ne_j),\\
 m_{N,L}^2&=\|A_{N,L}\|_{\theta_j}^2.
 \end{aligned}
 \tag{84}
\]
The factor \(L^{-1}\) is the square-root area normalization in two tangential dimensions. Every sum is finite. All contributing centers have normal coordinate at least \(\delta N\), while every bond endpoint is at normal distance at most one from its center. Thus the full source is strictly in the positive half-space once \(\delta N>1\), for every \(L\). Its expectation is zero because \(EQ=0\). No regularity of \(h\) beyond boundedness and this support condition is needed.

Set \(\widehat b_L(p)=\sum_z b_L(z)e^{-ip\cdot z}\). Fourier inversion of the finite tangential sums gives
\[
 \begin{aligned}
 J_N(p)&=\sum_{n,m}h_n^{\mathsf T}
      \mathsf K_{n+m}^{(j)}(p)h_m,\\
 m_{N,L}^2
 &=\int_{[-\pi,\pi]^2}
       |\widehat b_L(p)|^2J_N(p)\,\frac{dp}{(2\pi)^2},\\
 J_N(0)&=J_N\quad\hbox{from (59)}.
 \end{aligned}
 \tag{85}
\]
Reflection sends \(Q(z+ne_j)\) to \(Q(z-ne_j)\) without a component shift, so the normal separation is exactly \(n+m\). All these separations are at least \(2\delta N\). In particular, (80) also makes \(J_N(p)\ge0\) for large \(N\): its quadratic form is the integral of the square of the finite vector polynomial \(\sum_n\lambda^{n-1}h_n\) against \(\mathcal M_{j,p}\). Positivity of \(m_{N,L}^2\) already follows from the actual reflection form.

There are \(O_h(N^2)\) contributing pairs \((n,m)\), each with \(n+m\ge2\delta N\). The first line of (77) therefore gives
\[
 |J_N(p)-J_N(0)|
 \le Cq^2\sum_{n,m}
       \frac{|h_n|\,|h_m|}{n+m}
 \le C_hNq^2.
 \tag{86}
\]
On the tangential torus, \(q^2\le C\sum_{\ell=1}^2|e^{ip_\ell}-1|^2\). Discrete Parseval and the mean-value bound for the fixed \(C_c^1\) function \(g\) imply, uniformly for \(L\ge1\),
\[
 \begin{aligned}
 \|b_L\|_{\ell^2}^2&\le C_g,\\
 \int q^2|\widehat b_L(p)|^2\,\frac{dp}{(2\pi)^2}
 &\le C\sum_{z,\ell}|b_L(z+e_\ell)-b_L(z)|^2
 \le C_gL^{-2}.
 \end{aligned}
 \tag{87}
\]
Indeed each coefficient difference is \(O_g(L^{-2})\), and only \(O_g(L^2)\) sites can contribute. Combining (85)–(87) proves the quantitative finite-width comparison
\[
 \boxed{
 \left|m_{N,L}^2-\|b_L\|_{\ell^2}^2J_N(0)\right|
 \le C_{h,g}\frac{N}{L^2}.
 }
 \tag{88}
\]
The constants are independent of both real scales, once \(N\) is large enough for the fixed normal support gap.

For completeness, the weighted axial tail from (51) makes the first term explicit. For each prescribed integer \(r=n+m\), at most \(C_hN\) pairs contribute. Hence (60) gives
\[
 \begin{aligned}
 0\le J_N(0)
 &\le\frac{C_h}{N}
   \sum_{\substack{r\ge2\\r\ge2\delta N}}
        r^2\|C_r^{(j)}\|
 =:\frac{\varepsilon_h(N)}{N},
 \qquad \varepsilon_h(N)\longrightarrow0,\\
 0\le m_{N,L}^2
 &\le\frac{C_g\varepsilon_h(N)}{N}
       +C_{h,g}\frac{N}{L^2},\\
 \boxed{\quad
 N m_{N,L_N}^2\longrightarrow0
 \quad\hbox{for every }L_N/N\longrightarrow\infty.
 \quad}
 \end{aligned}
 \tag{89}
\]
The lower cutoff is the displayed condition on integer \(r\), equivalently a ceiling. This proves a simultaneous limit of finite positive-half observables, with no mesh-dependent infinite-plane conditioning.

### Scope of the improvement

Equation (60) used a hard transverse square and first sent its width to infinity at fixed \(N\). Equations (88)–(89) instead use a smooth finite window, give its error uniformly in both scales, and allow any simultaneous growth with \(L_N/N\to\infty\). They do not assert the same error for a hard indicator window.

Uniform boundedness in (78) and (82) leaves the scale window \(n|p|\asymp1\) uncontrolled by a vanishing bound. Thus it does not justify exchanging the weighted moment with \(p\to0\), removing the possible angular degree-two remainder, or asserting a joint quadratic Taylor expansion. For \(L\asymp N\), (89) still gives only \(m_{N,L}^2=O(N^{-1})\) at the square-root area normalization. Multiplying the source back by \(L\) gives \(O(N)\) for the unnormalized product profile, exactly the existing compact-source order. No nonzero separated response or uniform compact stress norm follows from this supplement.

## Logarithmic cutoff and signed plane response

Date: 2026-10-08. A finite tangential logarithmic cutoff retains unit amplitude on a disk of radius proportional to \(N\) and improves the squared reflection norm to \(o(N)\). The accompanying response estimate controls the signed scalar response summed over the whole tangential plane, with an explicit susceptibility normalization for any finite quadratic packet. This gives a response upper bound, not a nonzero response or a bounded compact stress insertion.

### Arbitrary tangential coefficient

Fix the axis \(j\), the site reflection \(\theta_j\), and the bounded real vector profile \(h\) supported in \([\delta,M]\) from (84). Retain \(J_N(p)\) from (85). For any real finitely supported function \(b\) on \(H_j\), put
\[
 \begin{aligned}
 A_N(b)&=\sum_{z\in H_j}\sum_n
       b(z)h(n/N)^{\mathsf T}Q(z+ne_j),\\
 \mathcal E_\perp(b)&=\sum_{z\in H_j}\sum_{\ell=1}^2
       |b(z+e_\ell)-b(z)|^2,\\
 d_N&=NJ_N(0)\ge0,\qquad d_N\longrightarrow0.
 \end{aligned}
 \tag{90}
\]
Here \(e_1,e_2\) in the energy denote the two tangential coordinate vectors, regardless of the name of the normal axis. The last limit is (89). Every observable is finite, centered, and strictly in the positive half-space once \(\delta N>1\), independently of the tangential support size.

The Fourier identity (85), the bound (86), and discrete Parseval now give
\[
 \begin{aligned}
 \left|\|A_N(b)\|_{\theta_j}^2
       -J_N(0)\|b\|_{\ell^2}^2\right|
 &\le C_hN\mathcal E_\perp(b),\\
 0\le\|A_N(b)\|_{\theta_j}^2
 &\le \frac{d_N}{N}\|b\|_{\ell^2}^2
       +C_hN\mathcal E_\perp(b).
 \end{aligned}
 \tag{91}
\]
This uses the same comparison \(|p|^2\le C\sum_\ell|e^{ip_\ell}-1|^2\) as (87). No smooth interpolation or normalization of \(b\) is required.

### Finite logarithmic cutoff

Fix \(a\ge2\), let \(R\ge e\), and use the Euclidean norm on \(H_j\). Define
\[
 b_{N,R}(z)=
 \begin{cases}
 1,&|z|\le aN,\\
 \displaystyle\frac{\log(aNR/|z|)}{\log R},
       &aN<|z|<aNR,\\
 0,&|z|\ge aNR.
 \end{cases}
 \qquad A_{N,R}^{\rm cap}=A_N(b_{N,R}).
 \tag{92}
\]
This is an actual finite source, with its original unit amplitude on the central disk. Uniformly for real \(N\ge1\) and \(R\ge e\),
\[
 \mathcal E_\perp(b_{N,R})\le\frac{C}{\log R},
 \qquad
 \|b_{N,R}\|_{\ell^2}^2
 \le C_aN^2\left(1+\frac{R^2}{(\log R)^2}\right).
 \tag{93}
\]
For the first bound, the clipped logarithm is constant off the annulus. Every nonzero nearest-neighbor difference is bounded by
\(C/[\max(aN,|z|)\log R]\), with the annulus enlarged by one lattice step. Summing its square over two-dimensional shells gives \(C\log R/(\log R)^2\); the two enlarged boundary shells contribute at most \(C/(\log R)^2\). For the second bound, count the core and compare the annulus with
\[
 \frac{C}{(\log R)^2}
 \int_{aN}^{aNR}
       r\big[\log(aNR/r)\big]^2\,dr
 \le\frac{C(aNR)^2}{(\log R)^2}.
\]
The lattice boundary terms obey the same estimate. Constants are independent of the real radii and their rounding.

Combining (91) and (93) proves
\[
 \boxed{
 \|A_{N,R}^{\rm cap}\|_{\theta_j}^2
 \le C_{h,a}N
 \left[
 d_N\left(1+\frac{R^2}{(\log R)^2}\right)
       +\frac1{\log R}
 \right].
 }
 \tag{94}
\]
In particular, any choice \(R_N\to\infty\) with \(d_NR_N^2\to0\) gives \(\|A_{N,R_N}^{\rm cap}\|_{\theta_j}^2=o(N)\). Such a choice exists because \(d_N\to0\), including when some \(d_N\) vanish. This statement alone does not compare the response of the enlarged source with that of a prescribed compact source.

### Actual quadratic packet and its far response

Fix a compact set \(K\subset\{y_j>0\}\). For each sufficiently large \(N\), let
\[
 \begin{aligned}
 P_N&=\sum_{u,v}c_{uv}^{(N)}
       [\sigma_u\sigma_v-G(u-v)],
       \qquad u/N,v/N\in K,\\
 M_N&=\sum_{u,v}|c_{uv}^{(N)}|,
       \qquad \nu_N=\frac{\chi_N}{N^3}M_N.
 \end{aligned}
 \tag{95}
\]
The pair list is finite, with arbitrary real signed coefficients. Repeated pairs and internal coincidences are permitted; a coincident centered pair is zero. The definition of \(M_N\) refers to the displayed pair list and need not be minimal. The susceptibility \(\chi_N\) is exactly (61). Since \(\chi_N\ge1\), the case \(\nu_N=0\) means that this list has all coefficients zero.

The centered-pair Lebowitz bound and (65) imply
\[
 \|P_N\|_{\theta_j}\le C_K\nu_N.
 \tag{96}
\]
Indeed every cross-reflection endpoint distance is at least \(c_KN\), so the squared norm of each centered pair is at most \(C_K(\chi_N/N^3)^2\). The triangle inequality in the actual reflection seminorm then proves (96), without a sign assumption on the coefficients.

There is a constant \(a_0\), depending only on \(K,\delta,M\), for which the following far estimate holds:
\[
 \left|\operatorname{Cov}
       (Q_i(z+ne_j),\theta_jP_N)\right|
 \le C_K\nu_N|z|^{-5/2},
 \quad
 |z|\ge a_0N,\quad \delta N\le n\le MN.
 \tag{97}
\]
The estimate concerns the whole finite packet. To verify its geometry, enclose the reflected packet endpoints in a fixed box of diameter \(O_K(N)\), and take a source box of radius a sufficiently small multiple of \(|z|\) around \(z+ne_j\). Once \(|z|/N\) exceeds the fixed constant \(a_0\), the three native normals in (DF8) of the [Dirichlet transfer proof](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/dirichlet-fusion-transfer.md) separate both entire boxes with gap proportional to \(|z|\). The same remains true after each prescribed inward translation. Equivalent Euclidean and maximum norms change only constants. All of the packet endpoints stay on the required side of each cut, including those in every pair in (95).

In each of these reflection forms, including each inward translate, the same centered-pair triangle argument gives packet norm at most \(C_K\nu_N\): every cross-reflection distance is at least \(c|z|\ge c a_0N\), so (65) again applies at scale \(N\). Translations and native reflections preserve the internal centering \(G(u-v)\). The one-sided argument in Section 7 of the transfer proof is linear in the external observable and depends on it only through these reflection norms. Repeating that argument with \(P_N\) in place of one centered pair replaces its external \(R^{-1}\) cost by \(C_K\nu_N\). Its source point cost is still \(|z|^{-5/2}\), proving (97).

More explicitly, each fixed source-center difference of order \(q\) has the signed form bound \(C_q\nu_N|z|^{-q}\mathcal D(f)^{1/2}\) for a finite source \(f\) in the source box. The same cutoff and \((|z|^{-2}I+L)^{-1/2}\) filtering used in (DF26)–(DF28), with fixed order three for the point test, gives (97). Different native transfer operators are used separately and are never multiplied. The hypotheses are exactly the adopted (HQ) and the finite packet norms just proved; no pointwise scaling limit or internal fusion regularity is used.

### Absolute plane sum and cutoff error

Increase the fixed constant \(a\) in (92), if necessary, so that \(a\ge a_0\). Define the scalar response
\[
 \begin{aligned}
 \mathcal B_N
 &=\sum_{z\in H_j}\sum_n h(n/N)^{\mathsf T}
       \operatorname{Cov}(Q(z+ne_j),\theta_jP_N),\\
 \mathcal B_{N,R}^{\rm cap}
 &=(A_{N,R}^{\rm cap},P_N)_{\theta_j}.
 \end{aligned}
 \tag{98}
\]
For each fixed \(N\), the first sum is absolutely convergent: there are only \(O_h(N)\) normal coordinates, the bounded tangential region is finite, and (97) is summable at infinity in two tangential dimensions. It defines only a scalar response. No infinite-plane spin observable or its reflection norm is asserted.

For every real \(T\ge a\), shell summation of (97) gives
\[
 \sum_{|z|\ge TN}\sum_n
 \left|h(n/N)^{\mathsf T}
       \operatorname{Cov}(Q(z+ne_j),\theta_jP_N)\right|
 \le C_{h,K}\nu_N\sqrt N\,T^{-1/2}.
 \tag{99}
\]
There are \(O_h(N)\) normal terms, and the tangential tail is bounded by \(C(TN)^{-1/2}\). This estimate is uniform in the coefficients and the length of the pair list except through \(\nu_N\).

The logarithmic transition gives a sharper comparison than simply discarding the region outside the central disk:
\[
 \boxed{
 |\mathcal B_N-\mathcal B_{N,R}^{\rm cap}|
 \le \frac{C_{h,K,a}\nu_N\sqrt N}{\log R},
 \qquad R\ge e.
 }
 \tag{100}
\]
On \(aN<|z|<aNR\), the missing coefficient is \(\log(|z|/(aN))/\log R\). Summing this times the bound in (97) is at most a constant times
\[
 \frac{\nu_NN(aN)^{-1/2}}{\log R}
       \int_1^R u^{-3/2}\log u\,du
 \le \frac{C_a\nu_N\sqrt N}{\log R}.
\]
Lattice shells satisfy the same bound. Outside \(aNR\), (99) gives \(C_a\nu_N\sqrt N R^{-1/2}\), which is also bounded by the right side of (100) for \(R\ge e\). Inside \(aN\) the coefficient is exactly one. Taking absolute values only for this error estimate is legitimate for arbitrary signed packet and source coefficients.

### Optimized signed response bound

For large \(N\) with \(0<d_N\le e^{-4}\), choose \(R=d_N^{-1/4}\). Then (94) gives
\[
 \|A_{N,d_N^{-1/4}}^{\rm cap}\|_{\theta_j}^2
 \le \frac{C_{h,a}N}{1+\log(1/d_N)}.
 \tag{101}
\]
The terms \(d_N\) and \(d_N^{1/2}/(\log(1/d_N))^2\) in (94) are bounded by a constant times \((1+\log(1/d_N))^{-1}\). Reflection Cauchy–Schwarz, (96), and (100) consequently yield
\[
 \boxed{
 |\mathcal B_N|
 \le C_{h,K,a}\nu_N
       \sqrt{\frac{N}{1+\log(1/d_N)}}
 \quad(0<d_N\le e^{-4}).
 }
 \tag{102}
\]
Here the cutoff error is \(O(\nu_N\sqrt N/\log(1/d_N))\), which is no larger than the displayed bound. If \(d_N=0\) at a sufficiently large fixed \(N\), (94) gives \(\|A_{N,R}^{\rm cap}\|_{\theta_j}^2\le C_{h,a}N/\log R\). Letting \(R\to\infty\) in Cauchy–Schwarz and (100) then proves \(\mathcal B_N=0\). This is a limit of finite-source estimates for the already absolutely convergent scalar sum, without introducing an infinite-source reflection vector.

Thus, whenever \(\nu_N>0\),
\[
 \frac{|\mathcal B_N|}{\nu_N\sqrt N}\longrightarrow0.
 \tag{103}
\]
Zero values of \(\nu_N\) give \(\mathcal B_N=0\) separately. The bound is unconditional with the displayed susceptibility normalization. In particular, along the fixed-power law subsequence (70)–(71), a centered packet \(\Phi_N(\varphi)\Phi_N(\psi)-E[\Phi_N(\varphi)\Phi_N(\psi)]\), with fixed smooth tests supported in \(K\), has \(M_N\le C N^{2\Delta}\) and \(\nu_N\le C\). The same holds for any fixed finite real linear combination of such packets. Therefore \(\mathcal B_N=o(\sqrt N)\) there. Only the susceptibility consequence of the stated tightness assumption is needed; no pointwise two-point power envelope or four-point limit is added.

### Scope

The source in (92) is finite and retains its central coefficients while its lateral support grows. Its \(o(N)\) squared-norm bound accompanies an actual signed-response estimate: (99)–(100) control the whole-plane scalar response, and (102) improves its previous \(O(\nu_N\sqrt N)\) upper bound by a factor tending to zero.

This does not show that the logarithmic source preserves a prescribed compact source's response. The added annulus can contribute on the original \(\nu_N\sqrt N\) scale, and no lower bound for either response is proved. No uniform \(O(1)\) compact stress norm or N/F certificate follows. The spatial response-tail bound (99) is also distinct from uniform integrability of the weighted transfer measures in (82); the spectral transition \(n|p|\asymp1\) and joint second-derivative continuity remain unresolved.
