# Heat-bath force and the local correction

The specified critical free Ising state has an exact local heat-bath force whose covariance vanishes beyond nearest neighbors. Its covariance sum is nevertheless strictly positive. Consequently, at the time acceleration suggested by smooth-field Dirichlet energies, the drift of every nonzero compact smooth smear diverges in squared `L2` norm. A local correction vanishing in `L2` also lowers the rescaled energy by a fixed positive amount. These are actual-model statements, with no Gaussian limit or critical dynamical hypothesis. Under a two-point power envelope, an exact conditional identity additionally identifies the normalized force smears as Gaussian white noise asymptotically independent of any limiting smooth static field.

Under the hypothetical Gaussian pure-power branch, the energies of uncorrected smooth cylinders converge to the usual Gaussian gradient form. That form permits a fractional precision operator. The local correction shows why convergence on those cylinders alone cannot identify the limiting dynamics. This note neither excludes that Gaussian branch nor constructs a dynamical scaling limit.

The inherited [lattice Ward calculation](../../critical-3d-ising-conformal-limit/work/lattice-ward-route.md) and [projected Ward theorem](../../critical-3d-ising-conformal-limit/work/projected-ward-score.md), at the input version `5318328d10ccb2f469af4134f4d691abe71783bb`, concern a signed spatial-transformation operator and its score. The present residual is the ordinary reversible heat-bath drift. Its exact nearest-neighbor covariance, positive covariance sum, and energy-lowering correction are proved below without importing the Ward estimates. Repository state when this note was prepared: `4917f1ac9dfad68cad8026fd87d8695ad9f17660`.

## Exact force covariance

Write \(\mu=\mu_{\beta_c}^{\mathrm f}\). For the local argument, any translation- and cubic-invariant zero-field nearest-neighbor Gibbs state at a fixed finite \(\beta\ge0\) has the same conclusions. Put

\[
 m_x=\tanh\!\left(\beta\sum_{y\sim x}\sigma_y\right),\qquad
 v_x=1-m_x^2,\qquad
 \eta_x=\sigma_x-m_x,\qquad q=\mathbb E v_0.
 \tag{1}
\]

Use the rate-one heat-bath generator and form

\[
 LF=\sum_x\bigl(\mathbb E[F\mid\sigma_{\{x\}^c}]-F\bigr),
 \qquad
 \mathcal E(F,G)=-\mathbb E[F LG]
 =\sum_x\mathbb E\operatorname{Cov}(F,G\mid\sigma_{\{x\}^c}).
 \tag{2}
\]

All sums in this note initially act on cylinder functions, so the Gibbs conditional identities justify (2) directly in the prescribed infinite-volume state. In particular \(L\sigma_x=-\eta_x\). For the half-difference \(D_xF=(F(\sigma_x=+1)-F(\sigma_x=-1))/2\),

\[
 \mathcal E(F,G)=\sum_x\mathbb E[v_xD_xF D_xG].
 \tag{3}
\]

The conditional mean of \(\eta_x\) given all other spins is zero. Therefore

\[
 \mathbb E[\eta_x\sigma_y]=q\mathbf1_{\{x=y\}},
 \qquad
 \mathbb E[\eta_x\eta_y]=
 \begin{cases}
 q,&x=y,\\
 -b,&x\sim y,\\
 0,&\text{otherwise},
 \end{cases}
 \tag{4}
\]

where

\[
 b=\mathbb E[v_0D_0m_e]\ge0
 \quad(e\text{ any nearest neighbor of }0).
 \tag{5}
\]

Indeed, for a neighbor \(y\), \(\mathbb E\eta_x\eta_y=-\mathbb E\eta_xm_y=-\mathbb E[v_xD_xm_y]\); the half-difference is nonnegative. If \(x\ne y\) are not neighbors, \(\eta_y\) is measurable without \(\sigma_x\), giving zero. Cubic invariance makes (5) independent of the chosen neighbor. Thus for every finitely supported real weight \(h\),

\[
 \boxed{\quad
 \mathbb E\left(\sum_xh_x\eta_x\right)^2
 =r_0\sum_xh_x^2+b\sum_{\{x,y\}:x\sim y}(h_x-h_y)^2,
 \qquad r_0=q-6b.
 \quad}
 \tag{6}
\]

The edge sum includes edges leaving the support, with zero exterior weights.

## Strict covariance sum

Define

\[
 p_\beta=(1+e^{12\beta})^{-1},\qquad
 v_*=\operatorname{sech}^2(6\beta).
\]

Finite energy gives every prescribed spin value conditional probability at least \(p_\beta\) and conditional variance at least \(v_*\). In fact

\[
 \boxed{\qquad
 r_0\ge\frac{v_*p_\beta^{18}}{112}>0.
 \qquad}
 \tag{7}
\]

To prove this, let \(F_\Lambda=\sum_{x\in\Lambda}\eta_x\) for growing cubic boxes. Select interior sites

\[
 I_\Lambda=\{z\in\Lambda:z_1+2z_2+3z_3=0\pmod7,
 \ \operatorname{dist}_1(z,\Lambda^c)>1\}.
\]

The selected set has asymptotic density \(1/7\), and distinct selected sites have lattice distance at least three: the residues of the six unit directions are exactly the six nonzero residues modulo seven, and no nonzero vector of lattice length two has residue zero. Conditional on every spin outside \(I_\Lambda\), its spins are independent. Each summand of \(F_\Lambda\) involves at most one selected spin, so

\[
 F_\Lambda=C+\sum_{z\in I_\Lambda}a_z\sigma_z,
 \qquad
 a_z=1-\frac12\sum_{y\sim z}
 \left[\tanh\bigl(\beta(S_y^{\setminus z}+1)\bigr)
       -\tanh\bigl(\beta(S_y^{\setminus z}-1)\bigr)\right],
 \tag{8}
\]

where \(S_y^{\setminus z}=\sum_{u\sim y,\,u\ne z}\sigma_u\), and all coefficients in (8) are fixed by that conditioning.

If the eighteen sites at lattice distance two from \(z\) all have spin \(+1\), then

\[
 a_z=A_\beta:=1-3(\tanh6\beta-\tanh4\beta)\ge\frac14.
 \tag{9}
\]

For the last inequality, monotonicity of \(\operatorname{sech}^2t\), \(\cosh^2t\ge1+t^2\), and an elementary quadratic bound give

\[
 \tanh6\beta-\tanh4\beta
 \le2\beta\operatorname{sech}^2(4\beta)
 \le\frac{2\beta}{1+16\beta^2}\le\frac14.
\]

The event in (9) has probability at least \(p_\beta^{18}\), by successive conditioning. Conditional variance and independence now yield

\[
 \operatorname{Var}(F_\Lambda)
 \ge\sum_{z\in I_\Lambda}\mathbb E\!\left[
 a_z^2\operatorname{Var}(\sigma_z\mid\sigma_{I_\Lambda^c})\right]
 \ge |I_\Lambda|\,v_*p_\beta^{18}/16.
\]

On the other hand, (4) gives \(\operatorname{Var}(F_\Lambda)=q|\Lambda|-2b|E(\Lambda)|\). Divide by \(|\Lambda|\) and pass to growing boxes to obtain (7). No decay, critical exponent, spectral-gap bound, or mixing estimate enters this proof.

## Smooth drift and energy

Fix \(0<p<3\), \(c>0\), and real nonzero \(f\in C_c^\infty(\mathbb R^3)\). Write

\[
 w_a=ca^{3-p/2},\qquad X_a=\Phi_a(f)=w_a\sum_xf(ax)\sigma_x,
 \qquad \tau_a=a^{-(3-p)}.
 \tag{10}
\]

The exact energy and (6) imply

\[
 \tau_a\mathcal E(X_a,X_a)
 =c^2q\,a^3\sum_xf(ax)^2\longrightarrow c^2q\int f^2,
 \tag{11}
\]

\[
 \|LX_a\|_2^2
 =w_a^2\left[r_0\sum_xf(ax)^2
       +b\sum_{\{x,y\}:x\sim y}(f(ax)-f(ay))^2\right]
 \sim c^2r_0a^{3-p}\int f^2.
 \tag{12}
\]

The edge term is \(O(a^{-1})\), whereas the first sum is asymptotic to \(a^{-3}\int f^2\). Consequently the drift of the accelerated generator obeys

\[
 \boxed{\qquad
 \|\tau_aLX_a\|_2^2
 \sim c^2r_0a^{p-3}\int f^2\longrightarrow\infty.
 \qquad}
 \tag{13}
\]

For the proposed Gaussian branch, \(p=2\Delta_\sigma\in(1,3/2]\). Equation (13) covers that whole interval. It rules out direct `L2` convergence of these unprojected drifts. It is not a proof that their time integrals fail to converge, that stationary trajectories are not tight, or that no renormalized dynamics exists.

There is also a strict local correction. For every finitely supported \(h\), the local derivative satisfies

\[
 \left|D_zL\left(w_a\sum_xh_x\sigma_x\right)\right|
 \le w_a\left(|h_z|+\sum_{x\sim z}|h_x|\right).
\]

The convolution on the right has `l2` operator norm at most seven. Using \(v_z\le1\),

\[
 \mathcal E(LX_a,LX_a)\le49w_a^2\sum_xf(ax)^2.
 \tag{14}
\]

Set \(\epsilon=r_0/49\) and \(\widetilde X_a=X_a+\epsilon LX_a\). This correction is a sum of functions of single nearest-neighbor stars. Equation (12) proves \(\|\widetilde X_a-X_a\|_2\to0\). Self-adjointness gives \(\mathcal E(X_a,LX_a)=-\|LX_a\|_2^2\), and (6), (11), and (14) give the finite-mesh bound

\[
 \boxed{\quad
 \tau_a\mathcal E(\widetilde X_a,\widetilde X_a)
 \le c^2\left(q-\frac{r_0^2}{49}\right)
             a^3\sum_xf(ax)^2.
 \quad}
 \tag{15}
\]

Thus the corrected sequence has limiting upper energy at least \(c^2r_0^2\int f^2/49\) below the bare value (11), while the two observables are arbitrarily close in `L2`. Whenever a static limiting field and a varying-`L2` identification make \(X_a\) strongly converge to \(\Phi(f)\), the correction has the same strong limit. Equation (15) then contradicts the Mosco lower-bound inequality for a candidate whose linear-observable energy is \(c^2q\int f^2\). This argument does not identify the correct relaxed form or show that its coefficient vanishes.

## Conditional cylinder limit

For clarity, suppose now that the static field has the hypothetical Gaussian joint moment limit and the physical two-point power envelope from the [bulk theorem](bulk-hessian-control.md). Only the resulting static convergence and \(G(x)\le C(1+|x|)^{-p}\) are needed here. For fixed smooth compact tests \(f_i,g_j\) and smooth functions \(\psi,\chi\) with bounded first three derivatives, put

\[
 F_a=\psi((\Phi_a(f_i))_i),\qquad
 H_a=\chi((\Phi_a(g_j))_j).
\]

Taylor expansion in one spin, (3), and \(\tau_aw_a^2=c^2a^3\) give

\[
 \tau_a\mathcal E(F_a,H_a)
 =c^2\sum_{i,j}\mathbb E\left[
 \partial_i\psi\,\partial_j\chi\;
 a^3\sum_xv_xf_i(ax)g_j(ax)\right]+O(w_a).
 \tag{16}
\]

The weighted averages in (16) converge in `L2` to \(q\int f_ig_j\). Here is a direct static justification. For any fixed local bounded function \(V\), choose a positive spin sum \(A\) on its support so that \(A+V\) and \(A-V\) are increasing. For two translates, the four FKG inequalities for these increasing functions, added in opposite-sign pairs, give

\[
 |\operatorname{Cov}(V_x,V_y)|
 \le\operatorname{Cov}(A_x,A_y).
\]

For \(V_x=v_x\), the last expression is bounded by a fixed finite sum of translated two-point functions. The power envelope therefore gives variance \(O(a^p)\) for each compact weighted average. Cauchy–Schwarz removes that average from the bounded derivative factor in (16). Static convergence then proves

\[
 \lim_{a\downarrow0}\tau_a\mathcal E(F_a,H_a)
 =m\,\mathbb E\int_{\mathbb R^3} D_xF\,D_xH\,dx,
 \qquad m=c^2q,
 \tag{17}
\]

where \(D_xF=\sum_i f_i(x)\partial_i\psi\), and the expectation is under the hypothetical limiting Gaussian field. This is convergence for the displayed uncorrected cylinder sequences. Equation (15) is a concrete obstruction to promoting it to convergence of closed forms with the same coefficient.

Even independently of (15), the form on the right of (17) does not force a local spatial precision. Use the unitary Fourier convention. If the Gaussian covariance has Fourier density

\[
 \widehat C(\xi)=A|\xi|^{p-3},\qquad A>0,
\]

the centered stationary Gaussian process with covariance

\[
 \mathbb E[\Phi_t(f)\Phi_s(g)]
 =\int \widehat f(\xi)\overline{\widehat g(\xi)}
 A|\xi|^{p-3}
 \exp\!\left[-\frac mA|t-s|\,|\xi|^{3-p}\right]d\xi
 \tag{18}
\]

has precisely this cylinder form: taking the negative right derivative at \(t=s+\) gives \(m\int fg\), and Gaussian integration by parts gives its cylinder extension. Each frequency kernel in (18) is a stationary scalar Ornstein–Uhlenbeck covariance, so (18) defines a positive Gaussian covariance. Its formal drift is \(-mC^{-1}\Phi\), with precision multiplier \(A^{-1}|\xi|^{3-p}\), which is nonlocal for \(1<p\le3/2\). Thus independent local noise in field coordinates and the gradient form in (17) are compatible with fractional static precision. This comparison process is not asserted to be the limit of the Ising dynamics.

## Equal-time force limit

The same local calculation identifies the leading force fluctuation. This result needs the two-point power envelope \(G(x)\le C(1+|x|)^{-p}\), with \(0<p<3\), but no Gaussian assumption for the static field. For \(h\in C_c^\infty(\mathbb R^3)\), define

\[
 R_a(h)=a^{3/2}\sum_xh(ax)\eta_x.
 \tag{19}
\]

Fix real compact smooth \(h,f_1,\ldots,f_n\) and \(\theta\in\mathbb R^n\). Put \(X_a=(\Phi_a(f_j))_j\), with the normalization (10), and

\[
 \chi_a(t,\theta)
 =\mathbb E\exp\bigl(i[tR_a(h)+\theta\cdot X_a]\bigr).
\]

For every fixed \(T<\infty\),

\[
 \boxed{\quad
 \sup_{|t|\le T}\left|
 \chi_a(t,\theta)
 -e^{-t^2r_0\|h\|_2^2/2}\chi_a(0,\theta)\right|
 \le C\left(a^{p/2}+a^{(3-p)/2}+a\right).
 \quad}
 \tag{20}
\]

In particular, along every subsequence on which the static vector \(X_a\) converges in law, every finite collection of force smears converges jointly to centered Gaussian white-noise smears with covariance \(r_0\int h_i h_j\), independent of that limiting static vector. The conclusion concerns equal-time finite-dimensional distributions, not time-white noise or a dynamical scaling limit. No static moment convergence is needed for this implication.

For the force alone, the native critical infrared/MMS bound \(G(x)\le C(1+|x|)^{-1}\), recorded in [the scale note's provenance](scale-conformal.md#provenance), permits \(p=1\) and \(\theta=0\) in (20); since the normalization of \(R_a\) contains no \(p\), its white-noise smear limit therefore holds unconditionally in the specified critical free state, with characteristic-function error \(O(a^{1/2})\).

Here is the proof with the dependence on the actual Gibbs law retained. The binary conditional identity is

\[
 \mathbb E[\eta_xF]=\mathbb E[v_xD_xF].
 \tag{21}
\]

Set \(H_a=tR_a(h)+\theta\cdot X_a\), and abbreviate \(h_x=h(ax)\), \(f_{j,x}=f_j(ax)\). Its half-difference is

\[
 D_xH_a=t a^{3/2}B_{a,x}
             +w_a\sum_j\theta_jf_{j,x},
 \qquad
 B_{a,x}=h_x-\sum_{y\sim x}h_yD_xm_y.
 \tag{22}
\]

All local half-differences of \(m_y\) are bounded by one. Since \(w_a=O(a^{3/2})\) for \(p<3\), (22) is uniformly \(O(a^{3/2})\) for \(|t|\le T\). The elementary two-value expansion gives, at the actual spin configuration,

\[
 D_xe^{iH_a}=i e^{iH_a}D_xH_a+O(a^3).
\]

Use (21), multiply by \(ia^{3/2}h_x\), and sum. The bounded support has \(O(a^{-3})\) sites, so

\[
 \partial_t\chi_a(t,\theta)
 =-t\,\mathbb E\left[e^{iH_a}
           a^3\sum_xh_xv_xB_{a,x}\right]
       +O\left(a^{3/2}+a^{(3-p)/2}\right).
 \tag{23}
\]

The second error term is the static-field cross term \(a^{3/2}w_a\sum_xh_xv_x\sum_j\theta_jf_{j,x}\); its magnitude has the stated bound without any independence premise.

Smoothness of \(h\) replaces neighboring weights by \(h_x\) with deterministic error \(O(a)\). Define the bounded radius-two local function

\[
 K_x=v_x\left(1-\sum_{y\sim x}D_xm_y\right),
 \qquad \mathbb E K_x=q-6b=r_0.
 \tag{24}
\]

The local-function FKG comparison used after (16) applies to \(K_x\) as well; its sign is immaterial. Thus

\[
 \left\|a^3\sum_xh_xv_xB_{a,x}
       -r_0\int h^2\right\|_2
 \le C(a^{p/2}+a).
 \tag{25}
\]

Combining (23)–(25) gives the uniform approximate equation
\(\partial_t\chi_a=-t r_0\|h\|_2^2\chi_a+
O(a^{p/2}+a^{(3-p)/2}+a)\).
Integrating this scalar equation proves (20), including negative \(t\). Replace \(h\) by any real linear combination of finitely many tests to obtain the joint Gaussian characteristic function and its independence from the static vector.

For the surviving critical interval \(1<p\le3/2\), the error in (20) is \(O(a^{p/2})\). The normalized accelerated drift satisfies the exact identity

\[
 a^{(3-p)/2}\tau_aL\Phi_a(f)=-cR_a(f).
\]

Accordingly, its leading equal-time divergence in (13) is an explicitly identified Gaussian noise, independent of any convergent smooth field at that same time. For every nonzero \(f\), \(|\tau_aL\Phi_a(f)|\to\infty\) in probability under the power envelope: for each fixed \(M\), its probability of lying in \([-M,M]\) is the probability that \(R_a(f)\) lies in an interval shrinking to zero, whereas the limiting nondegenerate Gaussian has no atom there. Projecting or integrating the force can remove such noise; the calculation gives no right to retain its microscopic spatial locality after doing so.

## Review scope

The subsequent [local block-correction theorem](dynamic-block-corrector.md), with [independent review](dynamic-block-review.md), resolves a further part of the integration question under the same upper power envelope with \(p>1\). Growing local corrections make the natural rescaled energy vanish. At that acceleration, every fixed finite vector of smooth spin smears is frozen uniformly in time, while its update martingale and negative integrated drift converge jointly to the same Brownian motion. This is a dynamical cancellation result; it supplies no static Gaussian exclusion.

The positive covariance-sum argument was derived independently by a subagent, including the density-seven selection, all eighteen finite-energy sites, the factor \(112\), and the weighted covariance identity. A separate review of the complete note is recorded in [the audit](dynamic-locality-review.md). The proof uses finite Gibbs conditioning and elementary inequalities; no numerical simulation is evidence for the infinite-volume or scaling statements. The target's full static convergence, non-Gaussianity, and Möbius covariance remain unresolved.
