# Gaussian sign cluster and radial pinning

Date: 2026-10-09 Asia/Shanghai. Unit Ising 3.3.7, batch006. Author: gaussian_cluster006. The uniform local hard-pinning theorem in Section 8 was proposed and proved by root, then checked independently by this author. **Research draft; independent review pending.** The immutable starting snapshot is 4c5ab3950fe35f0e3679c61fe2e936183966ab2c. The complete ENTRY, problem and input README were read. Existing published files and every other unit were read only.

## 1. Contribution and scope

Two different statements are retained.

**GC-A, a spatial obstruction.** For every fixed \(\Delta\in(1/2,1)\), a translation-invariant field of exact signs \(\varsigma_x\in\{-1,1\}\) on \(\mathbb Z^3\) has a fixed pure-power, full real-mesh Gaussian scaling limit with covariance \(|x-y|^{-2\Delta}\). Convergence holds in the strong tempered-distribution topology and for all Schwartz mixed moments. The microscopic law is positively associated and reflection positive. It admits finite-volume amplitude-conditioned FK coloring and a countable fair-color partition representation. Its Gaussian branch is compatible with positive collective tail variance beyond every fixed cluster rank. The limiting generalized free field satisfies the Gaussian OS and full Möbius covariance clauses.

This is an auxiliary model, **not** the nearest-neighbor critical Ising state. A finite-observable conditional-covariance witness proves the difference: conditioning the six neighbor signs does not screen a more distant sign. No Lee–Yang, GHS, Lebowitz four-point sign, or deterministic-coupling FK DLR property is asserted for the annealed sign law.

**GC-B, an original-model connection.** A finite-graph logarithmic radial pinning path starts from a ferromagnetic Gaussian field and ends exactly at the Ising measure with the same edge couplings. Its Gaussian-endpoint normalized fourth-deficit derivative is a strictly positive local four-point insertion. For the actual three-dimensional nearest-neighbor coupling \(\beta_c\), its infinite-box response to the variance-normalized Gaussian spatial probe grows like \(cN\), for every real scale \(N\to\infty\). The hard-pinning endpoint converges to the prescribed critical free Ising state on every fixed cylinder uniformly in the free containing volume. Neither endpoint theorem controls the critical-scale fourth deficit along the whole path.

The construction distinguishes a local four-point interaction from two weaker observations: spins having fixed magnitude, and a field being a fair coloring of positive cluster weights. The [previous compensation theorem](cluster-compensation.md) is not contradicted; its remaining infinite-rank possibility is realized at the level of the constraints considered here.

## 2. Finite Gaussian conditioning and an all-moment estimate

Let \(V\) be finite and
\[
 Q=D-J>0,\qquad D_{xx}=d_x>0,\qquad J_{xy}=J_{yx}\ge0,\quad J_{xx}=0.
 \tag{GC1}
\]
Write \(G=Q^{-1}\), let \(\phi\sim N(0,G)\), and write \(\phi_x=r_x\varsigma_x\), with \(r_x>0\) almost surely. Directly from its density,
\[
 P(\varsigma\mid r)
 =Z(r)^{-1}\exp\!\left(\sum_{\{x,y\}}J_{xy}r_xr_y\varsigma_x\varsigma_y\right).
 \tag{GC2}
\]
Thus the conditional edge coupling is \(K_{xy}(r)=J_{xy}r_xr_y\). Given \(r\), the usual finite Edwards–Sokal construction opens equal-sign edges with probability \(1-e^{-2K_{xy}(r)}\); conditional on its uncolored partition, signs are independent fair cluster colors. Setting every radius to one in this explicitly continuous conditional kernel gives the Ising measure with couplings \(J\). This is a statement about a conditional-density version at a probability-zero radius configuration, not conditioning on an event of positive probability.

The elementary sign/radius relation is classical; see Lupu–Werner [LW], Section 2. Radius \(r=|\phi|\) is used consistently here. The square/radius notation in that preprint is not copied.

### 2.1 Gaussian-current moment domination

For nonnegative integers \(n_x\) with \(\sum_xn_x=2k\),
\[
 0\le E\prod_x\varsigma_x^{n_x}
 \le \left(\prod_xd_x^{n_x/2}\right)E\prod_x\phi_x^{n_x}.
 \tag{GC3}
\]
In particular, for real finitely supported \(b\), with \(d_*=\max_xd_x\),
\[
 E\left(\sum_xb_x\varsigma_x\right)^{2k}
 \le (2k-1)!!\left(d_*\sum_{x,y}|b_x||b_y|G(x,y)\right)^k.
 \tag{GC4}
\]
This is a moment bound with the displayed Gaussian variance majorant. It is not a Wick bound with the actual sign variance.

**Proof.** Expand each interaction exponential in nonnegative edge currents \(\ell_e\). Let \(m_x=\sum_{e\ni x}\ell_e\). Summing orthant signs imposes \(m_x+n_x\) even at each vertex. After this sum, every surviving term is nonnegative. The Gaussian numerator with insertions \(\prod\phi_x^{n_x}\) has the same parity constraint as the sign numerator, but its half-line radial moment at \(x\) has order \(m_x+n_x\), rather than \(m_x\).

For a standard normal \(Z\), let \(a_j=E|Z|^j\). The recurrence \(a_{j+2}=(j+1)a_j\), together with \(a_1=\sqrt{2/\pi}<1=a_0=a_2\), shows
\[
 a_m\le a_{m+n}\quad\text{whenever }m+n\text{ is even},\quad m,n\ge0.
\]
If \(n\) is odd, then \(m\) is odd and at least one; the ratio \(a_{m+1}/a_m\) is at least \(a_2/a_1>1\), by log convexity of absolute moments. If \(n\) is even, use the recurrence. Rescaling the bare one-site normal by \(d_x^{-1/2}\) gives the factor \(d_x^{n_x/2}\). The partition denominator is identical in both expansions, proving GC3.

Absolute convergence follows from \(Q>0\): replacing all interaction signs by plus bounds the orthant integrand by a polynomial times \(\exp(-r^TQr/2)\), which is integrable. Thus the expansion and integrations are justified. Expanding the even power of \(\sum b_x\varsigma_x\), taking absolute coefficient values, applying GC3, and using the Gaussian Wick moment formula proves GC4. Spin-flip symmetry makes all odd moments zero. Summing the even series also gives
\[
 E\exp\!\left(t\sum_xb_x\varsigma_x\right)
 \le\exp\!\left(\frac{t^2d_*}{2}\sum_{x,y}|b_x||b_y|G(x,y)\right).
 \tag{GC5}
\]
\(\square\)

## 3. The fractional lattice field

Fix \(\Delta\in(1/2,1)\), set \(s=3/2-\Delta\in(1/2,1)\), and define
\[
 q(k)=2\sum_{j=1}^3(1-\cos k_j),\qquad
 G_s(z)=\int_{[-\pi,\pi]^3}e^{ik\cdot z}q(k)^{-s}\frac{dk}{(2\pi)^3}.
 \tag{GC6}
\]
The singularity is integrable because \(2s<3\). This is the covariance of a stationary real Gaussian lattice field \(\phi\). Put \(g_s=G_s(0)>0\) and \(\varsigma_x=\operatorname{sign}\phi_x\).

### 3.1 Ferromagnetic precision and finite-volume approximation

The scalar identity
\[
 u^s=\frac{s}{\Gamma(1-s)}\int_0^\infty(1-e^{-tu})t^{-1-s}\,dt
 \tag{GC7}
\]
follows by integration by parts and the Gamma integral. The Fourier coefficients of \(e^{-tq}\) are the nonnegative continuous-time nearest-neighbor walk probabilities \(p_t(z)\). Therefore the precision \(q^s\) has diagonal \(d_s\), and strictly negative off-diagonal coefficients \(-J_s(z)\), where
\[
 J_s(z)=\frac{s}{\Gamma(1-s)}
          \int_0^\infty p_t(z)t^{-1-s}\,dt>0,\qquad z\ne0.
 \tag{GC8}
\]
Here \(\sum_{z\ne0}J_s(z)=d_s<\infty\). The sum identity follows by Tonelli from \(\sum_zp_t(z)=1\); finiteness follows from \(1-p_t(0)=O(t)\) near zero and \(s\in(0,1)\).

For a finite set \(H\), take the principal precision matrix \(Q_H\), retaining diagonal \(d_s\). It is positive definite: its Fourier quadratic form is strictly positive for every nonzero finitely supported vector. It is a ferromagnetic matrix of the form GC1. Its inverse has the nonnegative killed-walk expansion
\[
 G_{s,H}=\frac1{d_s}\sum_{n\ge0}P_H^n,\qquad
 P(x,y)=J_s(x-y)/d_s\quad(x\ne y).
\]
As \(H\uparrow\mathbb Z^3\), every finite path is eventually included, and monotone convergence gives \(G_{s,H}(x,y)\uparrow G_s(x-y)\). The walk is transient, since its Green Fourier integral is precisely GC6. Thus the finite Gaussian laws and their sign marginals converge on every finite set. GC3–GC5 pass with the constant \(d_s\). This argument also proves \(G_s(z)\ge0\).

For later use, any finite marginal covariance \(G_s|_A\) has an inverse with nonpositive off-diagonal entries. Indeed, in a finite containing volume its marginal precision is the Schur complement
\[
 (Q_H)_{AA}-(Q_H)_{A B}(Q_H)_{BB}^{-1}(Q_H)_{BA},\quad B=H\setminus A.
\]
The subtracted matrix has nonnegative entries, by the killed-walk expansion. For \(x\ne y\) its off-diagonal entry is at most \(-J_s(x-y)<0\). The finite covariance on \(A\) is positive definite, so inversion is continuous in the infinite-volume limit; the same strict inequality remains.

### 3.2 A kernel bound with its required proof

There is a finite \(C_s\) such that
\[
 0\le G_s(z)\le C_s(1+|z|)^{-2\Delta}.
 \tag{GC9}
\]
To verify the decay, use a smooth dyadic partition around \(k=0\) on the torus. On an annulus of radius \(2^{-j}\), the symbol \(q^{-s}\) and its derivatives of order \(m\) are bounded by \(C_m2^{j(2s+m)}\); this follows by rescaling from \(q(k)\asymp |k|^2\) and the analytic derivatives of \(q\). The annular Fourier integral is therefore bounded both by \(C2^{-j(3-2s)}\) and, after integrating by parts \(M\) times in a coordinate with \(|z_i|\ge|z|/\sqrt3\), by
\[
 C_M2^{-j(3-2s)}(2^{-j}|z|)^{-M}.
\]
Choose an integer \(M>3-2s\), split the sum at \(2^{-j}|z|=1\), and sum the two geometric series. The result is \(C(1+|z|)^{-(3-2s)}\). The smooth part away from zero has arbitrarily fast Fourier decay. This proves GC9 without a heat-kernel asymptotic input.

For a positive envelope \(w(u)=(1+|u|)^{-M}\), \(M>3\), the elementary split according to which of \(x,x+z\) has norm at least \(|z|/2\) yields
\[
 \sum_xw(ax)w(a(x+z))
 \le Ca^{-3}(1+a|z|)^{-M},\qquad0<a\le1.
 \tag{GC10}
\]
Combining GC9 and dyadic annuli gives
\[
 a^{6-2\Delta}\sum_{x,y}|f(ax)||f(ay)|G_s(x-y)
 \le C_{s,M}\left[\sup_u(1+|u|)^M|f(u)|\right]^2.
 \tag{GC11}
\]
In particular the sign fields at the stated scaling have uniformly bounded moments of every fixed order by GC4, and uniformly bounded exponential moments for every fixed real Schwartz source by GC5.

## 4. Full real-mesh Gaussian limit

Use Fourier convention \(\widehat f(p)=\int e^{-ip\cdot u}f(u)\,du\). Define
\[
 A_s=\sqrt{\frac{2}{\pi g_s}},\qquad
 c_s^{\mathrm R}=
 \frac{\Gamma(\Delta)}{4^s\pi^{3/2}\Gamma(s)},\qquad
 c_\Delta=(A_s^2c_s^{\mathrm R})^{-1/2}.
 \tag{GC12}
\]
Then
\[
 \boxed{\quad
 c_\Delta a^{3-\Delta}\sum_{x\in\mathbb Z^3}\varsigma_x f(ax)
 \ \Longrightarrow\ \Psi_\Delta(f),\qquad a\downarrow0,
 \quad}
 \tag{GC13}
\]
in strong \(\mathcal S'(\mathbb R^3)\), with every Schwartz mixed moment converging, where \(\Psi_\Delta\) is centered Gaussian and
\[
 E\Psi_\Delta(f)\Psi_\Delta(h)
 =\iint f(u)h(v)|u-v|^{-2\Delta}\,du\,dv.
 \tag{GC14}
\]
Every limit below is along all positive real meshes, not a preselected integer sequence.

### 4.1 The Gaussian linear part

The Poisson identity gives
\[
 \sum_x f(ax)e^{ik\cdot x}
 =a^{-3}\sum_{n\in\mathbb Z^3}\widehat f((2\pi n-k)/a).
\]
On the torus, the sum over \(n\ne0\) is \(O_M(a^M)\), uniformly for every chosen \(M>3\). Indeed \(|2\pi n-k|\ge c(1+|n|)\) for \(n\ne0\). In the covariance of \(a^{3-\Delta}\sum_xf(ax)\phi_x\), its quadratic contribution is \(O(a^{2M-2\Delta})\); the cross term tends to zero by Cauchy–Schwarz. For the main term put \(k=ap\). Since \(3-2\Delta=2s\),
\[
 a^{2s}q(ap)^{-s}\longrightarrow |p|^{-2s},\qquad
 a^{2s}q(ap)^{-s}\le C_s|p|^{-2s}
\]
on the expanding rescaled torus. The dominating product with Schwartz Fourier functions is integrable at zero and infinity. Hence the Gaussian covariance converges to
\[
 \int_{\mathbb R^3}\overline{\widehat f(p)}\widehat h(p)
                  |p|^{-2s}\frac{dp}{(2\pi)^3}.
 \tag{GC15}
\]
Using \(|p|^{-2s}=\Gamma(s)^{-1}\int_0^\infty t^{s-1}e^{-t|p|^2}\,dt\), Fourier inversion of the heat kernel and the substitution \(v=|u|^2/(4t)\) identify its kernel as \(c_s^{\mathrm R}|u|^{-2\Delta}\). This proves the constant in GC12.

### 4.2 The sign remainder

Set \(\zeta_x=\varsigma_x-A_s\phi_x\). Gaussian regression gives \(E[\zeta_x\phi_y]=0\) for every \(x,y\). The elementary two-dimensional Gaussian angular calculation gives
\[
 E[\varsigma_0\varsigma_z]=\frac2\pi\arcsin\rho_z,\qquad
 \rho_z=G_s(z)/g_s\in[0,1].
\]
Consequently
\[
 E[\zeta_0\zeta_z]
 =\frac2\pi(\arcsin\rho_z-\rho_z)
 \le C\rho_z^3.
 \tag{GC16}
\]
The bound follows because \((\arcsin u-u)/u^3\) extends to a bounded nonnegative function on \([0,1]\). By GC9 and \(6\Delta>3\), this covariance is absolutely summable. Young's convolution inequality and a Schwartz lattice-sum bound therefore give
\[
 E\left|a^{3-\Delta}\sum_xf(ax)\zeta_x\right|^2
 \le C_f a^{3-2\Delta}\longrightarrow0.
 \tag{GC17}
\]
All fixed-mesh sums are well defined. Sign sums converge absolutely, and Gaussian and remainder sums converge in every \(L^p\), for example by Minkowski and the fixed-mesh \(\ell^1\) coefficients. The sign and Gaussian sums have uniformly bounded moments of every order by GC11 and Gaussianity. Interpolating these higher bounds with GC17 gives convergence of the remainder in every finite \(L^p\). Hölder and the ordinary Gaussian moment formula now prove all finite Schwartz mixed-moment limits in GC13.

### 4.3 The distribution topology

Each sign field is a measurable tempered distribution: at a fixed mesh its coefficients are bounded, and the absolute source sum is bounded by a Schwartz seminorm. The limiting quadratic form GC15 is continuous on Schwartz space, by the same integrable Fourier majorant. GC17 and the Gaussian calculation give pointwise convergence of characteristic functionals to this continuous Gaussian functional.

Biermé–Durieu–Wang [BDW], Theorem 2.3, applies to give convergence in law for the strong topology of \(\mathcal S'\). Their Proposition 3.8 identifies the cylindrical and strong Borel sigma fields. Apply the sequential theorem to every arbitrary sequence \(a_n\downarrow0\); the same characteristic functional and limit arise for every sequence, which is exactly the full real-mesh assertion. No continuum sign-cluster convergence theorem is used.

### 4.4 Reflection positivity and the Gaussian conformal law

For \(0<s<1\),
\[
 \lambda^{-s}=\frac{\sin(\pi s)}{\pi}
       \int_0^\infty\frac{u^{-s}}{\lambda+u}\,du .
 \tag{GC18}
\]
This follows by scaling from the Euler beta integral. The continuum covariance is a positive mixture of massive free-field covariances. At tangential momentum \(k\in\mathbb R^2\), the reflected half-space quadratic form for each mass \(u\) is
\[
 \frac1{2\sqrt{|k|^2+u}}
 \left|\int_0^\infty e^{-t\sqrt{|k|^2+u}}\widehat f(t,k)\,dt\right|^2\ge0.
\]
Integrating this expression proves covariance reflection positivity. For Gaussian fields it implies full reflection positivity: the kernel of exponential cylinder observables is a positive diagonal factor times the entrywise exponential of a positive reflected covariance matrix; its power series has positive coefficients and Schur products preserve positivity. Exponential cylinders are dense in Gaussian \(L^2\), and reflection is an isometry, so the inequality extends to the usual positive-half-space observable class.

The lattice proof is the same: in the one-dimensional normal momentum the massive resolvent has kernel \(e^{-\eta|n|}/(2\sinh\eta)\), with \(2\cosh\eta=2+q_\parallel(k)+u\). Its reflected site- or link-plane kernel factors as a positive multiple of exponentials in the two heights. GC18 gives Gaussian lattice reflection positivity. Since taking signs is a coordinatewise measurable operation preserving each half-space, the sign field inherits it. Positive association follows from the finite ferromagnetic Gaussian FKG argument detailed in Section 6, and then finite-marginal limits.

The normalized continuum two-point kernel is GC14. Every even Schwinger function is its Wick pairing sum, and every odd one is zero. These kernels are smooth off coincident points. For a Möbius transformation on its finite domain,
\[
 |gu-gv|^2=\Omega_g(u)\Omega_g(v)|u-v|^2;
\]
the identity follows directly for translations, rotations, dilations and inversion, hence their compositions. Each Wick term therefore has precisely the product factor \(\prod_i\Omega_g(u_i)^{-\Delta}\), including special conformal transformations and the exact finite-domain restriction in the original problem. Euclidean invariance, symmetry and Gaussian regularity follow directly. For translated Schwartz groups, cross covariance tends to zero by the Riemann–Lebesgue lemma applied to the integrable spectral product in GC15; Wick expansion proves clustering. Thus the Gaussian limit has the stated OS and conformal structure. The non-Gaussian clause fails by construction.

## 5. Fair coloring and the infinite-rank compatibility

No identification of a three-dimensional continuum sign cluster is needed. A precise countable partition statement is available already from the finite construction.

For each finite containing volume use GC2 and its genuine finite FK partition. Regard that partition as an equivalence relation on \(\mathbb Z^3\), with unused vertices singleton, and extend unused spins and radii arbitrarily. The space of equivalence relations on a countable set, with the topology of their pair indicators, is a compact closed subspace of a countable product of two-point spaces. The finite-coordinate Gaussian radius laws are tight. Hence a joint subsequential limit of radius, sign and partition exists.

For every finite marked set, the conditional fair-color identity can be tested against any bounded continuous function of finitely many radii and finitely many partition indicators. It passes to the joint limit. A monotone-class argument then shows that, conditional on the entire radius field and the limiting partition, every finite family of distinct blocks has independent fair colors. Equivalently, enumerate blocks by the first vertex in a fixed enumeration and use countably many independent fair signs. This representation is of the actual auxiliary infinite sign law.

This compactness statement does **not** identify the limiting partition with the connected components of limiting open edges, rule out infinite blocks, select a unique partition law, or assert a quenched infinite-volume FK DLR statement. Those additional facts are unnecessary here.

For any deterministic nonnegative \(\ell^1\) source \(b\), its cluster masses are \(W_C=\sum_{x\in C}b_x\). Thus, after variance normalization,
\[
 ES_2=1,\qquad 3-EY^4=2ES_4-3\operatorname{Var}S_2,
 \quad S_j=\sum_CW_C^j.
 \tag{GC19}
\]
The source sums pass by deterministic \(\ell^1\) truncation. The same identity holds at every lattice scale for this auxiliary representation, although its annealed partition law is not the original fixed-coupling FK measure.

Let \(b_{N,x}=e^{-|x|^2/(2N^2)}/\sqrt{\operatorname{Var}\sum_xe^{-|x|^2/(2N^2)}\varsigma_x}\), and rank the associated \(W_C\). For every fixed \(m\),
\[
 \boxed{\quad
 \liminf_{N\to\infty}
 E\left[S_2-\sum_{j=1}^mW_{(j)}^2\right]>0 ,
 \qquad 3-EY_N^4\longrightarrow0.
 \quad}
 \tag{GC20}
\]
Here and throughout the rank conclusion is collective tail variance, not a lower bound for an individual cluster.

**Proof of the tail assertion.** The full field limit just proved provides \(p=m+2\) positive, unit-variance Gaussian probes with arbitrarily small pair correlations: choose narrow smooth Gaussian profiles whose centers are separated by many profile widths. Their limiting Riesz correlations tend to zero as separation divided by width tends to infinity, by GC14 and dominated convergence. Each chosen profile lies under a fixed multiple of the broad positive Gaussian envelope. Their variance ratios converge to finite positive constants by GC13, so the same fixed source envelope works for all sufficiently large real \(N\).

Suppose the displayed tail tends to zero along a sequence. At each scale write the \(i\)-th full probe as \(Y_i=L_i+T_i\), where \(L_i\) is its contribution from the selected first \(m\) clusters and \(T_i\) is the remainder. The common positive envelope and independent coloring bound each \(ET_i^2\) by a fixed multiple of that tail. Let \(A\) be the event that all selected cluster signs are plus. Its conditional probability is at least \(2^{-m}\), and \(L_i\ge0\) on \(A\). Consequently, for \(t>0\),
\[
 P(A\cap\{L_i\le2t\})
 \le P(|Y_i|\le3t)+P(|T_i|>t).
\]
Indeed, on \(A\cap\{L_i\le2t\}\cap\{|T_i|\le t\}\), one has \(|Y_i|\le3t\). The union bound therefore gives
\[
 P(Y_i>0\ \forall i)
 \ge2^{-m}-\sum_iP(|Y_i|\le3t)-2\sum_iP(|T_i|>t).
\]
After the sequence limit and then \(t\downarrow0\), this gives a limiting joint positive-orthant probability at least \(2^{-m}\).

But the actual joint probe law converges to a nondegenerate Gaussian vector whose orthant probability is arbitrarily close to \(2^{-p}=2^{-m}/4\). This is a contradiction. All limiting moments and small-interval probabilities used here were proved in Section 4. In particular no Lee–Yang or Lebowitz implication is being borrowed for this model. The second assertion of GC20 is just its normalized Gaussian fourth-moment convergence. \(\square\)

GC20 supplies the promised spatial compatibility with every fixed-rank restriction. It does not establish a positive limiting \(ES_4\), nor does it prove that infinitely many individually macroscopic clusters exist.

## 6. An exact failure of nearest-neighbor screening

Let \(x\in\mathbb Z^3\), let \(B\) be its six nearest neighbors, and choose \(z\notin B\cup\{x\}\). In the fractional sign model,
\[
 \boxed{\quad
 \operatorname{Cov}(\varsigma_x,\varsigma_z\mid
                         \varsigma_y=+1\text{ for all }y\in B)>0 .
 \quad}
 \tag{GC21}
\]
The conditioning event has strictly positive probability, since the finite Gaussian covariance is nonsingular. For **every** nearest-neighbor Ising Gibbs state at any finite coupling and field, the same covariance is zero: the conditional law of \(\sigma_x\) given every other spin already depends only on its six neighbors. In the original zero-field unit model, its conditional mean is \(\tanh(\beta_c\sum_{y\sim x}\sigma_y)\), which is constant on the event in GC21. Thus GC21 proves a finite-observable difference from the original model.

**Proof.** Consider only the Gaussian marginal on \(A=\{x,z\}\cup B\). Its precision is a ferromagnetic matrix with strictly negative \(xz\) entry, by the Schur-complement argument in Section 3. Write this entry as \(-j\), \(j>0\).

A finite ferromagnetic Gaussian density is log supermodular: each mixed second derivative of its log density is a nonnegative coupling. Restriction to any coordinate rectangle preserves that property. Approximate a bounded rectangle by a finite product grid, apply the finite FKG theorem [FKG, Proposition 1], pass by Riemann sums, and then let the rectangle exhaust its domain. This proves positive association for the Gaussian density restricted to \(\{\phi_y>0:y\in B\}\). Consequently the marginal of \(\phi_B\) under that restriction is associated.

Given \(\phi_B=h\), the remaining pair \((\phi_x,\phi_z)\) is a two-dimensional Gaussian with positive covariance and nonsingular covariance matrix. Its two sign variables have strictly positive covariance even at arbitrary finite means: condition on the first Gaussian variable; the conditional expectation of the second sign is a strictly increasing continuous function of the first, and its covariance with the first sign is strictly positive by the two-copy covariance formula.

The conditional pair means are increasing linear functions of \(h\), because the pair precision inverse has nonnegative entries and its couplings to \(B\) are nonnegative. Hence both conditional sign means \(m_x(h),m_z(h)\) are increasing in every component of \(h\). The total-covariance identity gives
\[
 \operatorname{Cov}(\varsigma_x,\varsigma_z\mid\phi_B>0)
 =E[\operatorname{Cov}(\varsigma_x,\varsigma_z\mid\phi_B)\mid\phi_B>0]
   +\operatorname{Cov}(m_x(\phi_B),m_z(\phi_B)\mid\phi_B>0).
\]
The first term is strictly positive; the second is nonnegative by the association just proved. This proves GC21. The same grid argument establishes the unconditional positive association used earlier. \(\square\)

### 6.1 A nearest-neighbor Gaussian path witness

The hidden-radius effect exists even when the *Gaussian* precision is nearest neighbor. Let \(Z,Z_1,Z_3\) be independent standard normals and
\[
 \phi_2=Z,\qquad
 \phi_1=\tfrac12Z+\tfrac{\sqrt3}{2}Z_1,\qquad
 \phi_3=\tfrac12Z+\tfrac{\sqrt3}{2}Z_3.
\]
Its precision is
\[
 Q=\begin{pmatrix}4/3&-2/3&0\\-2/3&5/3&-2/3\\0&-2/3&4/3\end{pmatrix}.
\]
Conditioning all radii to one produces the Ising chain with edge couplings \(2/3\). Nevertheless its unconditioned signs satisfy
\[
 \operatorname{Cov}(\varsigma_1,\varsigma_3\mid\varsigma_2=+)
 =\frac2\pi\arcsin(1/4)-\frac19>\frac1{72}>0.
 \tag{GC22}
\]
The equality uses the Gaussian sign formula, the correlations \(1/2,1/2,1/4\), and global sign symmetry. For the strict rational bound use \(\arcsin(1/4)>1/4\) and \(\pi<4\). Alternatively the covariance is the strictly positive variance of \(2\mathop{\rm P}\{Z_1>-Z/\sqrt3\}-1\) conditional on \(Z>0\). Every Ising chain has exactly zero endpoint covariance conditional on its middle spin.

## 7. Logarithmic radial pinning and the positive four-point insertion

Return to the arbitrary finite matrix GC1. For \(t\ge0\), define
\[
 d\nu_t(\phi)=Z_t^{-1}
 \exp\!\left(\sum_{\{x,y\}}J_{xy}\phi_x\phi_y
             -\frac12\sum_xd_x\phi_x^2
             +t\sum_x\left[\log|\phi_x|-\frac12\phi_x^2\right]\right)
 \prod_xd\phi_x .
 \tag{GC23}
\]
It is normalizable because the original quadratic form is positive and the additional quadratic term is nonpositive. The logarithmic factor is \(\prod_x|\phi_x|^t\), which is locally integrable. In every finite graph, differentiating at \(t=0\) is legitimate, including from a small two-sided neighborhood: Gaussian tails dominate the quadratic perturbation and coordinate powers with exponent greater than \(-1\), multiplied by any fixed logarithmic power, are locally integrable.

The conditional sign kernel remains exactly GC2 for every \(t\). In radial variables the pinning potential
\[
 \psi(r)=\log r-r^2/2
\]
has its unique maximum at \(r=1\), with \(\psi''(1)=-2\). Finite-dimensional Laplace concentration therefore gives
\[
 \nu_t\Longrightarrow
 Z_J^{-1}\sum_{\sigma\in\{-1,1\}^V}
       \exp\!\left(\sum_{\{x,y\}}J_{xy}\sigma_x\sigma_y\right)\delta_\sigma,
 \qquad t\to\infty.
 \tag{GC24}
\]
All polynomial moments converge. To justify the concentration directly, restrict first to a small fixed neighborhood of \((1,\ldots,1)\), where the pinning exponent loses at least a constant times \(t\sum_x(r_x-1)^2\). Outside that neighborhood but inside a fixed compact set, it loses \(ct\). At large radii it is bounded above by \(-t\sum r_x^2/4\), after enlarging the compact set. The remaining Gaussian interaction factor has uniform integrable polynomial tails, since \(\phi^TQ\phi\ge c|\phi|^2\). The leading radial integral in each orthant is the common factor \(e^{-|V|t/2}(\pi/t)^{|V|/2}\) times its remaining density at radius one. That density has the same diagonal factor in every orthant, leaving precisely GC24.

### 7.1 An exact positive derivative

For any nonzero real \(b\), write
\[
 X=\sum_xb_x\phi_x,\quad
 V_t=E_{\nu_t}X^2,\quad
 D_t=3-\frac{E_{\nu_t}X^4}{V_t^2}.
\]
At \(t=0\), \(V_0=b^TGb>0\) and \(D_0=0\). The exact response is
\[
 \boxed{\qquad
 D'_0=
 \frac{2}{(b^TGb)^2}
       \sum_x\frac{(Gb)_x^4}{G(x,x)^2}>0 .
 \qquad}
 \tag{GC25}
\]
The formula holds for signed \(b\) as well. It is unchanged by any differentiable quadratic counterterm at \(t=0\), provided the corresponding finite-volume path is defined near zero.

**Proof.** Let \(U=\sum_x[\log|\phi_x|-\phi_x^2/2]\). Differentiation of normalized expectations gives \(dE_tF/dt|_0=\operatorname{Cov}_0(F,U)\). At a Gaussian point,
\[
 \left.\frac{d}{dt}(3V_t^2-E_tX^4)\right|_0
 =-E_0[(X^4-6V_0X^2+3V_0^2)U].
 \tag{GC26}
\]
Let \(g_x=G(x,x)\), \(c_x=(Gb)_x\), and \(Z_x=\phi_x/\sqrt{g_x}\). Gaussian regression and the fourth Wick polynomial give
\[
 E_0[X^4-6V_0X^2+3V_0^2\mid\phi_x]
 =\frac{c_x^4}{g_x^2}(Z_x^4-6Z_x^2+3).
\]
For a standard normal \(Z\), differentiating its absolute moment integral shows
\[
 E[\log|Z|(Z^2-1)]=1,\qquad
 E[\log|Z|(Z^4-6Z^2+3)]=-2.
 \tag{GC27}
\]
One can verify the second identity without differentiating a special function: if \(m=E\log|Z|\), integration by parts in the half-normal density gives \(E[Z^2\log|Z|]=m+1\) and \(E[Z^4\log|Z|]=3m+4\); their displayed combination is \(-2\). Constants and quadratic terms are orthogonal to the fourth Wick polynomial. Substitution in GC26 yields \(2\sum_xc_x^4/g_x^2\). Division by \(V_0^2\) proves GC25; the normalization derivative has no extra term because the deficit is zero at the Gaussian endpoint. A quadratic counterterm is again orthogonal to fourth Gaussian chaos, which proves the counterterm assertion. Positivity is strict because \(Gb\ne0\). \(\square\)

This derivative is a local four-point insertion caused by radial pinning. It is not a derivative of the original Ising state with respect to \(\beta\).

### 7.2 Gaussian radial variance is a distinct compensation channel

For a fixed positive source \(b\), put
\[
 X_r=\sum_xb_xr_x\sigma_x,\quad
 v(r)=E[X_r^2\mid r],\quad
 F(r)=3v(r)^2-E[X_r^4\mid r].
\]
Under the Gaussian endpoint, the law of total fourth cumulants gives exactly
\[
 E F(r)=3\operatorname{Var}(v(r)).
 \tag{GC28}
\]
No sign of a covariance is needed for this equality. Indeed \(E[X_r\mid r]=0\), \(EX_r^4=3(EX_r^2)^2\), and expansion of \(E v(r)^2\) proves it.

For the nested conditional FK representation with masses \(W_C(r)=\sum_{x\in C}b_xr_x\), the corresponding identity is
\[
 2ES_4
 =3E\operatorname{Var}(S_2\mid r)
  +3\operatorname{Var}(v(r)).
 \tag{GC29}
\]
Thus freezing all radii removes an explicit radial-variance contribution to Gaussian cancellation. It does not remove the remaining FK geometry variance conditional on those radii. At \(r\equiv1\), that conditional geometry is exactly the original finite Ising FK law. An average over Gaussian radii gives no pointwise bound at \(r=1\).

The conditional variance also has a useful exact radial response:
\[
 \partial_{r_x}v(r)
 =2b_xE[\sigma_xX_r\mid r]
  +\sum_{y}J_{xy}r_y
     \operatorname{Cov}(X_r^2,\sigma_x\sigma_y\mid r).
 \tag{GC30}
\]
It follows by differentiating the explicit conditional Gibbs kernel and the observable. At \(r=1\) it is an actual Ising energy-star insertion. For \(b\ge0\), GKS makes its terms nonnegative, but no lower bound on a macroscopic four-point deficit follows from this monotonicity alone.

### 7.3 A first variation that grows on the actual three-dimensional Gaussian endpoint

Let \(L_{\rm lat}\) have symbol \(q\). For a finite free Ising vertex set \(H\subset\mathbb Z^3\), take the Gaussian precision
\[
 Q_H=\beta_c(L_{\rm lat})_{HH},
 \quad d_x=6\beta_c,\quad
 J_{xy}=\beta_c\mathbf1_{\{x,y\}\subset H,\ x\sim y}.
 \tag{GC31}
\]
It is positive definite. Its hard-pinning signs in GC24 are **exactly** the free-boundary Ising measure on \(H\), with the original unit edge coupling at inverse temperature \(\beta_c\).

Let \(w_N(x)=e^{-|x|^2/(2N^2)}\). Compute the derivative GC25 with \(b=w_N\mathbf1_H\), first at finite \(H\), and then let \(H\uparrow\mathbb Z^3\) at fixed \(N\). This limit exists and equals
\[
 T_N=\frac2{g^2}\sum_x(Gb_N)_x^4,\qquad
 G=\beta_c^{-1}G_1,\quad g=G(0),\quad
 b_N=\frac{w_N}{\sqrt{w_N^TGw_N}}.
 \tag{GC32}
\]
To justify this order of limits, \(G_H\uparrow G\), \(G_H(x,x)\ge(6\beta_c)^{-1}\), and \(w_N\in\ell^1\). The numerator is bounded by a constant times \(\sum_x(G|w_N|)_x^4<\infty\), by GC9 with \(s=1,\Delta=1/2\) and Gaussian source decay. The denominators converge to a strictly positive number. Dominated convergence now proves GC32.

More generally, take \(G=\kappa^{-1}G_s\), with \(s=3/2-\Delta\in(1/2,1]\), allowing the endpoint \(\Delta=1/2\) for this Gaussian response. Define
\[
 {\cal V}_s
 =c_s^{\mathrm R}\iint w(u)w(v)|u-v|^{-2\Delta}\,du\,dv,\quad
 h_s(u)=\frac{c_s^{\mathrm R}}{{\cal V}_s^{1/2}}
              \int|u-v|^{-2\Delta}w(v)\,dv,
 \quad w(u)=e^{-|u|^2/2}.
\]
Then
\[
 \boxed{\quad
 T_N=C_\Delta N^{3-4\Delta}(1+o(1)),\qquad
 C_\Delta=\frac2{g_s^2}\int_{\mathbb R^3}h_s(u)^4\,du\in(0,\infty).
 \quad}
 \tag{GC33}
\]
In particular the true nearest-neighbor Gaussian endpoint in GC31 has
\[
 T_N=C_{1/2}N(1+o(1)).
 \tag{GC34}
\]
Uniform multiplication of the Gaussian precision by \(\kappa\) cancels from GC25, so the constant in GC33 is independent of \(\kappa\).

**Proof.** The Poisson/Fourier argument in Section 4 also works at \(s=1\) for the Gaussian part, and gives
\[
 w_N^TG_sw_N=N^{6-2\Delta}({\cal V}_s+o(1)).
\]
The same Fourier calculation for the convolution rather than its quadratic form gives, uniformly for \(x/N\) in compact sets,
\[
 N^\Delta\left(G_s\frac{w_N}{(w_N^TG_sw_N)^{1/2}}\right)_x
       -h_s(x/N)\longrightarrow0.
\]
Indeed the rescaled Fourier multiplier times \(\widehat w\) converges in \(L^1\), by domination at zero and Gaussian decay; the Poisson aliases vanish in that norm. The kernel bound GC9 and a split of the Gaussian convolution into \(|y|\le |x|/2\) and its exponentially small complement give the uniform bound
\[
 N^\Delta\left| \left(G_s\frac{w_N}{(w_N^TG_sw_N)^{1/2}}\right)_x\right|
 \le C(1+|x|/N)^{-2\Delta}.
\]
Its fourth power is Riemann-summable uniformly in real \(N\), since \(8\Delta>3\). Dominated Riemann-sum convergence proves GC33. The constant is positive because \(h_s\) is a positive nonzero convolution, and finite by this tail bound. \(\square\)

GC33 gives a precise relevance threshold \(3-4\Delta\) for this radial perturbation of a Gaussian lattice field. It is not a necessary exponent bound for the original Ising model. No assertion of a new original-Ising exponent restriction is made.

## 8. A volume-uniform local return to the original critical state

**Attribution:** root proposed the following theorem and its proof after the finite radial construction and GC25 were communicated. The present author checked its one-dimensional integration by parts, the uniform conditioning estimates, and the order of limits.

Let \(H\subset\mathbb Z^3\) be finite, use exactly GC31 and GC23, and let \(\sigma=\operatorname{sign}\phi\). For every fixed finite \(K\subset\Lambda_R=[-R,R]^3\cap\mathbb Z^3\), every \(H\supset\Lambda_{R+1}\), and \(t\ge1\),
\[
 \boxed{\quad
 \|\operatorname{Law}_{\nu_{t,H}}(\sigma_K)
        -\mu_{\beta_c}^{\mathrm f}|_K\|_{\rm TV}
 \le C_{\beta_c}\frac{|\Lambda_{R+1}|}{\sqrt t}
       +\sum_{x\in K}\langle\sigma_x\rangle_{\Lambda_R}^{+}.
 \quad}
 \tag{GC35}
\]
The TV convention is the supremum over events. Consequently, **any** joint limit \(t\to\infty\), \(H\uparrow\mathbb Z^3\) through free finite containing sets converges on every fixed spin cylinder to the prescribed critical free state.

The last term in GC35 tends to zero at fixed \(K\) as \(R\to\infty\), by the already approved critical continuity input; its exact use and provenance are recorded in [information-flow.md, IF3](information-flow.md). No quantitative rate for it is assumed.

### 8.1 Uniform concentration of each radius

Condition first on the full finite sign configuration. Given all other radii, the law of \(R_x=|\phi_x|\) has density on \(r>0\)
\[
 p_h(r)\ \propto\ r^t\exp(-qr^2/2+hr),\qquad
 q=t+6\beta_c,\quad
 h=\beta_c\sum_{\substack{y\in H\\y\sim x}}\sigma_x\sigma_yR_y.
 \tag{GC36}
\]
Let \(m(h)=E_hR\). For \(V_h(r)=qr^2/2-hr-t\log r\), one-dimensional integration by parts yields
\[
 E_h V'_h(R)=0,\qquad
 \operatorname{Cov}_h(R,V'_h(R))=1.
\]
The boundary term at zero vanishes for \(t\ge1\); the Gaussian tail handles infinity. Only integrability of \(V'_h\) and \(RV'_h\) is used, not square integrability of \(V'_h\). Since \(V''_h\ge q\), the two-copy covariance formula gives
\[
 \operatorname{Var}_h(R)\le q^{-1},\qquad
 m'(h)=\operatorname{Var}_h(R)\le q^{-1}.
 \tag{GC37}
\]
At \(h=0\), another integration by parts gives \(E_0R^2=(t+1)/q\). Therefore
\[
 \sqrt{t/q}\le m(0)\le\sqrt{(t+1)/q},
 \qquad |m(0)-1|\le C_{\beta_c}/t.
 \tag{GC38}
\]

Fix the sign configuration, and put \(M=\max_{x\in H}\|R_x\|_2\) under its conditional radial law. This is finite in a finite graph. Conditional centering, Minkowski and GC37 give
\[
 M\le q^{-1/2}+m(0)+(6\beta_c/q)M.
\]
Since \(q-6\beta_c=t\), it follows that \(M\le C_{\beta_c}\), uniformly in signs, volume and \(t\ge1\). Similarly,
\[
 \|R_x-1\|_2
 \le q^{-1/2}+|m(0)-1|+(6\beta_c/q)M
 \le C_{\beta_c}t^{-1/2}.
 \tag{GC39}
\]
This holds conditional on every sign pattern, hence also without conditioning. For every present nearest-neighbor edge,
\[
 E|R_xR_y-1|
 \le \|R_x-1\|_2\|R_y\|_2+\|R_y-1\|_2
 \le C_{\beta_c}t^{-1/2}.
 \tag{GC40}
\]

### 8.2 Comparison of the local sign kernels

Condition on all radii and on the signs outside \(\Lambda_R\). The sign law in \(\Lambda_R\) is an Ising kernel with edge strengths \(\beta_cR_xR_y\), including edges to the fixed outer sign layer. Compare it with the exact \(\beta_c\) kernel with the same outer signs. Differentiating along the line segment of edge strengths bounds the TV distance by
\[
 \beta_c\sum_{\substack{\{x,y\}:x\sim y\\
                  \{x,y\}\cap\Lambda_R\ne\varnothing}}
                  |R_xR_y-1|.
\]
Indeed the derivative of any event probability is a covariance with the energy perturbation, bounded by the sum of the absolute edge-strength derivatives. The containing-set assumption ensures that every edge touching \(\Lambda_R\) is present. Average and apply GC40; there are at most \(C|\Lambda_{R+1}|\) such edges.

Any deterministic outer-sign \(\beta_c\) kernel, and the restriction of the infinite free critical state, lie between the finite plus and minus kernels. A common monotone coupling and a union bound on disagreements in \(K\) bound their marginal TV difference by \(\sum_{x\in K}\langle\sigma_x\rangle_{\Lambda_R}^{+}\). This proves GC35.

For its joint-limit consequence, first fix \(K,R\). Every exhausting \(H\) eventually contains \(\Lambda_{R+1}\), and the first term tends to zero as \(t\to\infty\), independently of the containing volume. Then let \(R\to\infty\). No growing source has been inserted into this order of limits. \(\square\)

## 9. What radial annealing generates near the hard endpoint

A finite-graph expansion makes the failure of fixed-coupling locality visible before taking any scaling limit. Write
\[
 E_x(\sigma)=\sum_yJ_{xy}\sigma_x\sigma_y,\qquad
 B_x(\sigma)=E_x(\sigma)-d_x.
\]
For the sign marginal of GC23, uniformly over the finitely many sign patterns,
\[
 \log P_t(\sigma)
 =\text{constant}+\sum_{\{x,y\}}J_{xy}\sigma_x\sigma_y
   +\frac1{4t}\sum_x\big[E_x(\sigma)^2+(1-2d_x)E_x(\sigma)\big]
   +o(t^{-1}).
 \tag{GC41}
\]
The error is for a fixed finite graph; no volume-uniform error is asserted here.

**Proof.** For a smooth factor \(g\), the one-dimensional radial Laplace integral has first correction
\[
 \int_0^\infty e^{t\psi(r)}g(r)\,dr
 =e^{-t/2}\sqrt{\pi/t}
 \left[g(1)+t^{-1}\{g''(1)/4+g'(1)/4-g(1)/12\}+o(t^{-1})\right].
\]
To check the coefficients, set \(r=1+u/\sqrt t\) and use
\[
 t\psi(r)=-t/2-u^2+u^3/(3\sqrt t)-u^4/(4t)+O(t^{-3/2}|u|^5).
\]
Odd Gaussian terms integrate to zero. The \(g'\) term uses the fourth moment of the density proportional to \(e^{-u^2}\), and the constant correction is \(-3/16+5/48=-1/12\). Taylor expansion on a shrinking neighborhood, with its Gaussian domination, and the exponentially small complement described after GC24 justify the remainder.

For the product integral, sum this differential correction over coordinates. Here \(g_\sigma(r)=\exp[-\sum d_xr_x^2/2+\sum J_{xy}\sigma_x\sigma_yr_xr_y]\), so \(g'_x/g=B_x\) and \(g''_{xx}/g=B_x^2-d_x\) at radius one. Drop the sign-independent terms and take the logarithm; this gives GC41. \(\square\)

Expanding the square in GC41 shows that, to first order, an original edge \(\{x,y\}\) receives the correction
\[
 \frac{J_{xy}(1-d_x-d_y)}{2t},
\]
and every pair \(y,z\) of distinct neighbors of a common vertex \(x\) receives the **positive** interaction
\[
 \frac{J_{xy}J_{xz}}{2t}\,\sigma_y\sigma_z.
 \tag{GC42}
\]
On the cubic nearest-neighbor graph, these latter pairs are at distance two and are not original edges. Hence even near the hard endpoint, annealed amplitude fluctuations generate interactions beyond a single temperature change. GC42 does not determine their net effect on the original macroscopic fourth deficit.

## 10. Failure record and the next missing estimate

### 10.1 Fair coloring does not determine a partition law

On three marked vertices, define partition law A by probability \(1/4\) for one triple block and \(3/4\) for three singletons. Define law B by probability \(1/4\) for each of the three partitions consisting of one pair and a singleton, and probability \(1/4\) for three singletons. Under fair coloring, both sign laws have zero odd moments and all three pair correlations equal to \(1/4\). These are all the nonconstant even Fourier coefficients on the three-spin cube, so the colored sign laws coincide exactly. Their partition laws are different.

For equal unit marks their common spin-source variance is \(9/2\), but their unnormalized \(ES_4\) values are respectively \(45/2\) and \(27/2\). The difference is exactly balanced by their different \(\operatorname{Var}S_2\) in GC19. This elementary example is a source-audit warning about a general reading of the partition-characterization sentence in [LW, Section 1]; the conditional Gaussian/Ising kernel and the actual FK edge construction are used here, not any claim that coloring alone reconstructs a partition. This small example is supplementary and is not the spatial counterexample of Sections 3–6.

### 10.2 A universal pinning-monotonicity shortcut is false

Already for two independent coordinates in GC23 with \(d_1=1,d_2=100\) and source \(X=2\phi_1+\phi_2\),
\[
 D_t=\frac{2t}{t+1}
 \frac{16/(t+1)^2+1/(t+100)^2}
      {[4/(t+1)+1/(t+100)]^2}
 =\frac{34}{25}+\frac{4582}{125t}+O(t^{-2}).
 \tag{GC43}
\]
Thus \(D'_t<0\) for all sufficiently large \(t\), despite GC25 being positive at zero and the Ising hard endpoint being exact. The formula follows from \(E_t\phi_i^2=(t+1)/(t+d_i)\) and the one-site normalized deficit \(2t/(t+1)\). This rules out graph- and diagonal-uniform monotonicity of the normalized deficit along this path. It does not rule out a useful inequality for the original uniform diagonal and its specific spatial source.

### 10.3 The retained research interface

GC25–GC35 provide an actual-coupling interpolation and both a local positive response and a volume-uniform fixed-cylinder endpoint. What remains is a **scale-uniform signed response estimate along an appropriately tuned pinning path**, or another estimate preventing later radial/cluster compensation. The exact identity at finite volume is
\[
 D_T-D_0=\int_0^T
 \left[-\frac{\operatorname{Cov}_t(X^4,U)}{V_t^2}
       +\frac{2E_tX^4}{V_t^3}\operatorname{Cov}_t(X^2,U)\right]dt .
 \tag{GC44}
\]
A positive Gaussian endpoint derivative alone does not control this integral. GC43 supplies an explicit failure of the most general proposed sign rule.

There is also a genuine mass issue at the weak-pinning endpoint. The first identity in GC27 shows that \(\log|\phi_x|\) has a nonzero quadratic Gaussian component. A local quadratic counterterm can cancel it without changing GC25, but the tuning of a critical path and its higher-order control are extra work. In three dimensions the quartic response scale is \(tN\), while a residual quadratic term has a different scaling. Treating the positive first derivative as uniform in \(t\) and \(N\), without such control, would be invalid.

The already documented continuum boundary-sufficiency route in [information-flow.md](information-flow.md) and [plane-projection-review.md](../msg/plane-projection-review.md) was checked by targeted reading and was not redeveloped as a new result. Its missing interchange is distinct from the radial response integral above.

The original Ising non-Gaussianity, fixed exponent and normalization, all-mesh uniqueness, and full conformal scaling-limit theorem remain open. The auxiliary generalized free field cannot settle them. Its role is to make the necessary microscopic discriminator explicit, while radial pinning supplies a different concrete positive insertion at the original couplings.

## 11. Source and verification

- **[LW]** T. Lupu and W. Werner, *A note on Ising random currents, Ising-FK, loop-soups and the Gaussian free field*, arXiv:1511.05524v1, 17 November 2015, [primary PDF](https://arxiv.org/pdf/1511.05524). The complete six-page text, including the finite coupling proof and Section 2, was read. Only the finite sign/radius/FK dictionary is adopted; it is independently derived in GC2. No loop-soup isomorphism, inversion dynamics, continuum cluster theorem, or partition-uniqueness statement is imported.
- **[BDW]** H. Biermé, O. Durieu and Y. Wang, *Generalized random fields and Lévy's continuity theorem on the space of tempered distributions*, arXiv:1706.09326v1, [primary PDF](https://arxiv.org/pdf/1706.09326). Strong/weak topology and generalized-field definitions, Theorem 2.3, Proposition 3.8 with proof, and the complete Section 5 proof through Lemma 5.3 were read. The adopted input is the stated strong-topology continuity theorem and cylindrical/Borel identification; the rest of GC13 is proved above.
- **[FKG]** C. M. Fortuin, P. W. Kasteleyn and J. Ginibre, *Correlation inequalities on some partially ordered sets*, CMP 22 (1971), 89–103, [primary article PDF](https://math.bme.hu/~balint/oktatas/perkolacio/percolation_papers/fortuin_kasteleyn_ginibre.pdf). Proposition 1, its distributive-lattice lemma and complete proof, pp. 91–93, were read. The only new use is the finite-product-grid approximation to log-supermodular Gaussian densities and their coordinate-rectangle restrictions.
- The critical continuity input in GC35 is inherited from the unit's approved [information-flow.md, IF3](information-flow.md), ultimately Aizenman–Duminil-Copin–Sidoravicius, arXiv:1311.1937. The complete local passage around IF1–IF3 was read for the exact fixed-\(K\), free-state use. No new quantitative boundary-decay theorem is imported.
- A. Lodhia, S. Sheffield, X. Sun and S. S. Watson, *Fractional Gaussian fields: a survey*, arXiv:1407.5598v2, [primary PDF](https://arxiv.org/pdf/1407.5598), was consulted only for the object and background terminology in its abstract and opening definition. No scaling or cluster theorem from that survey is a premise. The spectral model, constants, convergence and positivity needed here were derived explicitly.

The [exact checker](../check/gaussian_cluster.py) and [stored output](../check/gaussian_cluster.json) check the finite Gaussian chain precision, the color-invisible partition difference, the log-radial Hermite moment identity, the Gaussian regression coefficients, the first hard-pinning spin-interaction correction, and the independent-site monotonicity failure. All checks use exact rational arithmetic. They do not numerically approximate \(\beta_c\), prove a continuum limit, or replace the analytic derivations above.

