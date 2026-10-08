# One bulk path law for occupations on many planes

2026-10-08 UTC. Unit Ising 3.3.2. Author: root. This is a new continuation of TDC/OCL, using their already published actual-kernel inputs. No author of those dependencies is thereby an author or independent reviewer of this new proof. A complete nonauthor review is pending at this authoring stage. The canonical links the [complete nonauthor review](review-multi-plane-bulk-path-occupation.md), which found no required mathematical, normalization or scope correction and requested 1 precisely stated source-provenance wording correction, incorporated below. Statements above about a pending review describe the author freeze; the completed review and subsequent immutable-object preservation are separate later acts.

The single-plane occupation compatibility extends to one actual auxiliary bulk path law. The same path supplies all plane occupation measures for any prescribed countable family of affine planes. Each fixed finite family has the full matrix resolvent Laplace functional, a strictly positive joint zero atom and the exact mean measures. For parallel planes the total masses have a jointly measurable version, and their Gaussian random-layer average satisfies a complete all-integer-moment anti-concentration estimate of the same type as RLS. Thus many positive random sections and positive avoidance of each fixed finite collection are jointly compatible at the actual covariance-kernel level.

This is an auxiliary construction for every actual NKO/PFI/TDC kernel. It does not assume or prove a vanishing original fourth deficit. In particular it does not identify the constructed paths with Ising currents, preserve nearest-neighbor connectivity under occupation convergence, or establish the source/rate comparison for a new multi-plane microscopic experiment. Those are separate original-model questions.

## 1. Actual kernel, bulk energy and normalization

Fix one actual NKO/PFI subsequential kernel on the prescribed SQ radii. Adopt the already proved TDC bulk form, with ordinary Fourier transform and the Bochner-density convention
\[
 \begin{gathered}
 \kappa(x)=\int_{\mathbb R^3}e^{ik\cdot x}F(k)\,dk,\qquad
 F(k)=\int_{[0,\infty)}\frac{\rho(d\lambda)}{|k|^2+\lambda},\\
 \Psi(|k|^2)=\frac{1}{(2\pi)^3F(k)},\qquad
 \mathcal E(u,z)=(2\pi)^{-6}
       \int \frac{\widehat u(k)\overline{\widehat z(k)}}{F(k)}\,dk .
 \end{gathered}
 \tag{MPO1}
\]
The form is a regular transient symmetric Dirichlet form on \(L^2(dx)\), with extended Hilbert space \(\mathcal H=\mathcal D_e\) and energy inner product \(\mathcal E\). It has a symmetric Hunt process \(X\), lifetime \(\zeta\), and Green kernel \(\kappa(x-y)\). Smooth compact functions belong to the ordinary form domain. These are TDC's paid assertions; radiality is not inferred merely from cubic symmetry.

Retain the original Gaussian and its energy potential:
\[
 w(x)=e^{-|x|^2/2},\qquad b=G w=\kappa*w,\qquad
 v=\int wb=\mathcal E(b,b)>0,\qquad
 b\in\mathcal H,\quad 0<b\le1,\quad
 \mathcal E(b,u)=\int wu.
 \tag{MPO2}
\]
The last pairing is the extended-energy pairing for every \(u\in\mathcal H\). A global ordinary \(L^2(dx)\) assumption on \(b\) is unnecessary and is not made. The actual kernel is nonnegative, continuous off zero, has the local bound \(C|x|^{-3/2}\), and is bounded outside any neighborhood of zero. Its genuine plane spectral marginal is
\[
 m(p)=\int_{\mathbb R}F(q,p)\,dq,\qquad
 0<m(p)\le C\max\{1,|p|^{-1}\}\quad(p\ne0).
 \tag{MPO3}
\]
These bounds suffice for every finite-energy and continuity calculation below.

Let \(a(y)=e^{-|y|^2/2}\), \(s=\sqrt a\), and let \(\theta>0\) be the same natural-plane constant as in NKO. For any affine plane with an isometric parametrization \(\iota_j:\mathbb R^2\to\mathbb R^3\), put
\[
 \mu_j=(\iota_j)_*\bigl(\theta^{-1}a(y)\,dy\bigr),\qquad
 B_j(y)=b(\iota_j y).
 \tag{MPO4}
\]
Fix one parametrization and its Gaussian weight for each physical plane; every repeated observation refers to that same choice. We may choose the origin of each parametrization at the point of the plane closest to the bulk origin. A different fixed center is allowed and changes only the weight. No lattice operator normalization is replaced by a source-dependent quantity.

For a list of \(n\) planes define \(\mathcal L_n=\bigoplus_{j=1}^nL^2(\mathbb R^2,dy)\) and
\[
 \begin{split}
 K_{ij}(y,z)&=\theta^{-1}s(y)\,
           \kappa(\iota_i y-\iota_j z)s(z),\\
 h_j(y)&=\frac{s(y)B_j(y)}{\sqrt{\theta v}},\qquad
 M_{\sqrt q}=\operatorname{diag}(M_{\sqrt{q_1}},\ldots,M_{\sqrt{q_n}}).
 \end{split}
 \tag{MPO5}
\]
The normalization of each diagonal block is \(\|K_{jj}\|=1\). A finite family has \(\|K\|\le n\); it need not have norm one. Intersections of distinct planes have zero surface measure. Repeated observations of an identically parametrized weighted plane may be kept as separate labels, but their occupation measures are the same random measure, not independent copies.

## 2. Precise joint law

**Theorem.** There is a probability law \(\mathbf Q_w\) on a bulk path with a finite sampled terminal time \(T\), depending only on \(\kappa,w\), with the following properties.

For every prescribed countable family of planes, finite positive Radon random measures \(\eta_j\) on their physical \(\mathbb R^2\) coordinates can be defined on this one probability space. For each fixed finite subfamily and every list of bounded nonnegative Borel \(q_j\), the same measures satisfy
\[
 \mathbf E_w\exp\!\left(-\sum_{j=1}^n\eta_j(q_j)\right)
 =1-\left\langle M_{\sqrt q}h,\,
          (I+M_{\sqrt q}KM_{\sqrt q})^{-1}M_{\sqrt q}h
          \right\rangle_{\mathcal L_n}.
 \tag{MPO6}
\]
Their mean measures are
\[
 \mathbf E_w\eta_j(dy)
   =\frac{a(y)B_j(y)^2}{\theta v}\,dy .
 \tag{MPO7}
\]
For each nonempty finite family its joint zero probability is
\[
 \mathbf Q_w(\eta_1=\cdots=\eta_n=0)
   =p_0(\mathcal P)
   =1-\|K^{-1/2}h\|^2\in(0,1).
 \tag{MPO8}
\]
The inverse-square-root norm always means the minimal solution on \((\ker K)^\perp\). It is finite; no ordinary inverse-source vector is assumed. For distinct planes \(K\) is injective. Repeating planes does not change the event in MPO8.

For the parallel family \(\iota_r(y)=(r,y)\), its total masses \(M_r=\eta_r(\mathbb R^2)\) admit a jointly measurable \(L^2(\mathbf Q_w)\)-continuous version. Set
\[
 \gamma(r)=e^{-r^2/2},\quad W_1=\int\gamma=\sqrt{2\pi},
 \quad A_0=\int a=2\pi,\qquad
 \varrho_\alpha=\frac1{W_1}\int_{\mathbb R}
       \gamma(r)(1-e^{-\alpha M_r})\,dr .
 \tag{MPO9}
\]
Let
\[
 Z_r=G(a\,dS_{P_r}),\quad
 K_0=\mathcal E(Z_r,Z_r)
       =\iint a(y)\kappa_P(y-z)a(z)\,dy\,dz,\quad
 D_0=\frac{W_1^2K_0-v}{v},\quad
 D_1=\frac{W_1^2\theta A_0}{v}.
 \tag{MPO10}
\]
Here \(Z_r\) is a deterministic bulk energy potential, whereas \(M_r\) is a random plane mass. Then \(D_0\ge0\), \(D_1>0\), and for every \(\alpha>0\) and positive integer \(N\),
\[
 \mathbf E_w(1-\varrho_\alpha)^N
       \le \frac{D_0+D_1/\alpha}{N}.
 \tag{MPO11}
\]
In particular \(\varrho_\alpha>0\) almost surely, simultaneously for all \(\alpha>0\) after selecting the common version below. Its small-value tail obeys the explicit bound
\[
 \mathbf Q_w(\varrho_\alpha\le c)
    \le 8(D_0+D_1/\alpha)c,\qquad 0<c\le\tfrac12 .
 \tag{MPO12}
\]
This auxiliary inequality does not adopt RLS as a hypothesis; it follows from the full joint Laplace functional and an explicit energy-space estimator.

## 3. The source-weighted path law and actual plane additive functionals

Choose a Hunt realization of the TDC form and define, for nonnegative measurable path/time functionals \(\Phi\),
\[
 \mathbf E_w\Phi
  :=\frac1v\int_{\mathbb R^3}w(x)\,
      E_x\!\left[\int_0^\zeta
        w(X_t)\Phi((X_s)_{0\le s\le t},t)\,dt\right]dx .
 \tag{MPO13}
\]
The total mass is \(\int wGw/v=1\) by Tonelli and MPO2. This defines a probability on a stopped path record and a finite positive real \(T\). There is no atom at \(T=\infty\): integration is over finite real times, with a finite normalizing mass. One need not prove that the mean of \(T\) is finite. The record is a prefix of a Hunt path; the selected \(T\) is not claimed to be a stopping time under the original \(E_x\) law.

Its ordered endpoints have the joint probability density
\[
 \mathbf Q_w(X_0\in dx,X_T\in dy)
      =v^{-1}w(x)\kappa(x-y)w(y)\,dx\,dy .
 \tag{MPO14}
\]
Indeed insert endpoint indicators in MPO13 and use the ordinary Green identity. This is a continuum source-pair density, not a statement that original current trajectories converge to these paths.

Each \(\mu_j\) is a finite positive smooth measure of finite energy for the bulk form. The actual estimate proving this is
\[
 I(\mu_j)=\iint\kappa(x-y)\mu_j(dx)\mu_j(dy)<\infty,
 \qquad
 \sup_x\int\kappa(x-y)\mu_j(dy)<\infty .
 \tag{MPO15}
\]
On a plane, the integral of the local singularity over a radius-\(\epsilon\) disk is \(O(\epsilon^{1/2})\), uniformly also for a point off that plane. Away from that disk the kernel is bounded and the Gaussian surface mass is finite. These estimates prove the second bound and the first follows. The finite-energy potential has the usual energy pairing against compact smooth functions and then their energy limits; applying the Dirichlet contraction to \(|u|\) gives the finite-energy-integral inequality. The standard finite-energy smooth-measure theorem therefore applies. Rotations/translations preserve the bulk form and the plane self-energy. Finite sums are again smooth of finite energy.

The precise external input here is the smooth-measure/PCAF correspondence for a regular symmetric Dirichlet form. Li's actual Section2.2 states the PCAF and associated trace construction and distinguishes quasi support from topological support. We use only the existence of a PCAF \(A^j\) with Revuz measure \(\mu_j\), its support on that plane up to exceptional sets, and its Green-potential identity
\[
 E_x\int_0^\zeta f(X_t)\,dA_t^j
       =\int\kappa(x-y)f(y)\,\mu_j(dy)
       \quad\hbox{quasi-everywhere}.
 \tag{MPO16}
\]
For the bounded functions used in the induction below, the ordinary right side is finite and continuous, by the same uniform local-singularity split as in MPO15. Thus it is a valid version of the energy potential, not just a formal kernel assigned to a singular surface source.

For a countable prescribed family take the union of its properly exceptional sets. It is still exceptional and has zero Lebesgue measure. The initial \(w(x)dx\) in MPO13 consequently sees none of it. On this common full-probability set define
\[
 \eta_j(H)=\int_0^T
       1_H\bigl(\iota_j^{-1}(X_t)\bigr)\,dA_t^j,
 \qquad H\in\mathcal B(\mathbb R^2).
 \tag{MPO17}
\]
Coordinates off the plane may be set arbitrarily: \(dA^j\) is supported on the plane. Positive continuous additive functionals yield positive Stieltjes measures, so this defines a Borel measure. Its finite expectation will be proved directly in the next section, and hence its total mass is finite almost surely. Finite Borel measures on \(\mathbb R^2\) are Radon. Evaluation on a countable determining class of compact continuous functions proves measurability as a finite Radon random measure. Different allowed PCAF versions give the same variables under \(\mathbf Q_w\).

The construction has chosen one path law before any \(q\), any finite subfamily or any observation strength. Later selections of those objects therefore use the same joint probability law.

## 4. Ordered Green moments with a terminal source weight

Let \(\sigma=\sum_{j=1}^n q_j\mu_j\) for bounded nonnegative Borel \(q_j\), and let \(A^\sigma=\sum_j\int q_j(X_t)\,dA_t^j\). Its Green operator is
\(G_\sigma f(x)=\int\kappa(x-y)f(y)\sigma(dy)\).
On finite families MPO15 makes this a bounded operator on bounded functions. No pointwise multiplication by a delta function is used.

The PCAF occupation identity in Fitzsimmons–Pitman Section3.1, Eq.(21), applies: the state space is complete separable and the Hunt paths are right-continuous. It permits conditional expectation of a future path functional after integration against \(dA^\sigma\). We give the terminal-source induction because the \(T\) selected in MPO13 is not assumed to be a stopping time.

For \(n\ge0\) put
\(u_n(x)=E_x\int_0^\zeta w(X_t)(A_t^\sigma)^n\,dt\).
Continuity of \(A^\sigma\) removes time diagonals in its ordered Stieltjes integral. Write \((A_t^\sigma)^{n+1}\) as the \((n+1)!\) integral over its ordered \(n+1\) insertion times. Split at the first insertion; all remaining insertions and the terminal integration are shifted future functionals. Tonelli and Eq.(21) give
\[
 u_0=b,\qquad u_{n+1}=(n+1)G_\sigma u_n,\qquad
 u_n=n!\,G_\sigma^n b .
 \tag{MPO18}
\]
This also follows by first using finite time cutoffs and nonnegative integrands, then increasing the cutoffs; the future integral still ends at the true lifetime \(\zeta\). It never applies a strong Markov assertion at the sampled terminal \(T\). The bounds in MPO15 and \(b\le1\) make every intermediate bounded function legitimate. The initial integration against \(w\) in MPO13 is finite by the symmetric Green calculation below.

On the surface direct sum, let \(B=(B_j)\), and use \(L^2(\mu_1)\oplus\cdots\oplus L^2(\mu_n)\) coordinates before multiplying by \(s/\sqrt\theta\). Kernel symmetry, one Green move of the initial \(w\), and MPO18 give for \(n\ge1\)
\[
 \begin{split}
 \mathbf E_w\left(\sum_j\eta_j(q_j)\right)^n
 &=\frac{n!}{v}
     \langle\sqrt q\,B,\,
       (\sqrt q\,G_\mu\sqrt q)^{n-1}\sqrt q\,B\rangle_{L^2(\mu)}\\
 &=n!\,
     \langle M_{\sqrt q}h,\,
       (M_{\sqrt q}KM_{\sqrt q})^{n-1}M_{\sqrt q}h
       \rangle_{\mathcal L_n}.
 \end{split}
 \tag{MPO19}
\]
Every exchange can first be done with nonnegative kernels; Tonelli applies. Boundedness of \(G_\mu\) on \(L^2(\mu)\), or equivalently of \(K\), then gives finite values. In particular \(n=1\) proves MPO7 including its total mass, and supplies the finiteness promised after MPO17.

Set \(C=M_{\sqrt q}KM_{\sqrt q}\) and \(r=M_{\sqrt q}h\). The moment bound
\(\mathbf E A^n\le n!\|r\|^2\|C\|^{n-1}\)
gives a positive exponential moment for sufficiently small strength, by monotone summation. Its convergent alternating series therefore yields
\[
 \mathbf E_w e^{-t\sum_j\eta_j(q_j)}
     =1-t\langle r,(I+tC)^{-1}r\rangle
 \tag{MPO20}
\]
near \(t=0\). Both sides are holomorphic for \(\operatorname{Re}t>0\). For the left side, boundedness on compact right half-planes justifies differentiating a Laplace transform; for the right, \(C\ge0\) gives the bounded resolvent. The identity theorem extends MPO20 to every positive \(t\), and \(t=1\) proves MPO6. If \(C=0\), the same reasoning or positivity gives \(r=0\) and \(A=0\); no division by \(\|C\|\) is necessary.

For several different functions, the same ordered-integral argument sums over their insertion permutations. In particular
\[
 \mathbf E_w[\eta_i(f)\eta_j(g)]
   =\frac{2}{v}\iint B_i(y)f(y)\,
       \kappa(\iota_i y-\iota_j z)\,
       B_j(z)g(z)\,\mu_i(dy)\mu_j(dz)
 \tag{MPO21}
\]
for nonnegative bounded \(f,g\), where each \(\mu_j(dy)\) denotes \(a(y)dy/\theta\) in plane coordinates. The factor two is from the two ordered insertions and the symmetric kernel, including \(i=j\). It is not an endpoint-orientation normalization.

## 5. Whole finite-union trace and the strict joint zero atom

Define the bulk-to-plane energy trace
\[
 \mathcal T_j u(y)=s(y)\,\widetilde u(\iota_j y)/\sqrt\theta,
 \qquad \mathcal T=(\mathcal T_1,\ldots,\mathcal T_n):
           \mathcal H\longrightarrow\mathcal L_n .
 \tag{MPO22}
\]
Here \(\widetilde u\) is the quasi-continuous energy version. Each trace is bounded with norm one, and
\[
 \mathcal T\mathcal T^*=K,\qquad
 h=\mathcal T b/\sqrt v,\qquad \|\mathcal T\|\le\sqrt n .
 \tag{MPO23}
\]
To check the domain rather than assume it, start with compact smooth plane forcing \(\xi\). Its potential is
\(U_\xi(x)=\int\kappa(x-\iota_j y)s(y)\xi(y)\,dy/\sqrt\theta\).
The energy is \(\langle\xi,K_{jj}\xi\rangle\), and its pairing with a compact smooth bulk \(u\) is \(\langle\xi,\mathcal T_j u\rangle\). Cauchy–Schwarz in \(\mathcal H\) and \(\|K_{jj}\|=1\) bound that functional by \(\|\xi\|\|u\|_\mathcal E\). This extends \(\mathcal T_j\) to all \(\mathcal H\). Smoothness of \(\mu_j\) identifies its limit with the actual quasi-continuous trace by the finite-energy convergence theorem. Density extends the potential/adjoint and the cross-block kernel identities, proving MPO23.

The diagonal \(K_{jj}\) is the already proved compact natural-plane covariance, transported by a bulk isometry. Since \(\mathcal T_j\mathcal T_j^*\) is compact, \(\mathcal T_j\) is compact; thus a finite \(\mathcal T\) and \(K\) are compact. For distinct planes \(K\) is faithful. Indeed zero energy of a plane forcing means
\(\int F(k)|\widehat\nu(k)|^2dk=0\),
where \(\nu=\sum_j(\iota_j)_*(s\xi_j\,dy/\sqrt\theta)\). Each signed measure is finite with all Gaussian exponential moments by Cauchy–Schwarz. Its Fourier transform, and their finite sum, are entire. The zero-energy implication can first be checked for compact smooth forcing by Gaussian spectral regularization and the plane contact bound. Approximate general forcing in the direct-sum L2 norm; its signed measures converge in total variation and hence their transforms uniformly, while their energies converge by boundedness of K. Fatou then gives the same zero spectral integral. Actual \(F\) is positive on an open set; consequently \(\widehat\nu\) vanishes there and hence everywhere. Fourier uniqueness gives \(\nu=0\). Distinct planes are mutually singular for their surface measures outside their pairwise intersection lines, so each \(\xi_j=0\). This uses the actual bulk spectral positivity, not a formal inverse of a pointwise covariance matrix.

Let \(\mathcal S=\overline{\operatorname{Ran}\mathcal T^*}\subset\mathcal H\) and let \(P_\mathcal S\) be its energy orthogonal projection. Hilbert polar decomposition, or the complete variational supremum, gives
\[
 \|K^{-1/2}h\|^2
  =\sup_{\xi\in\mathcal L_n}
       \{2\langle h,\xi\rangle-\langle\xi,K\xi\rangle\}
  =\frac{\|P_\mathcal S b\|_\mathcal E^2}{v}\le1 .
 \tag{MPO24}
\]
This also proves the finite-energy inverse-square-root assertion for repeated planes with a nontrivial kernel. Monotone convergence in MPO6 with \(q_j\equiv t\), followed by the spectral theorem, identifies the joint zero event:
\[
 p_0(\mathcal P)
     =\frac{\|(I-P_\mathcal S)b\|_\mathcal E^2}{v}.
 \tag{MPO25}
\]
No prelimit Ising zero-atom convergence is involved.

A finite union of affine planes leaves an open bulk ball. Choose a nonzero nonnegative \(u\in C_c^\infty\) supported in such a ball. Its actual trace on every plane is zero, so \(u\in\mathcal S^\perp\), while \(\mathcal E(b,u)=\int wu>0\). Hence
\[
 p_0(\mathcal P)\ge
       \frac{(\int wu)^2}{v\,\mathcal E(u,u)}>0 .
 \tag{MPO26}
\]
The denominator is finite and positive: smooth compact functions are in the form domain and transience makes energy a genuine norm. Conversely \(h\ne0\) since \(b>0\) and the family is nonempty. Therefore \(P_\mathcal S b\ne0\) and \(p_0(\mathcal P)<1\). These arguments apply whether the bulk generator has a diffusion part, a jump part or killing. They assert avoidance measured by plane occupation, not a deterministic statement about topological crossings.

For the original centered plane \(P_0=\{0\}\times\mathbb R^2\) with the prescribed Gaussian weight, MPO6 and MPO7 are exactly OCL's common functional and mean; uniqueness of Laplace functionals identifies that marginal with OCL's separately constructed plane Hunt occupation law. The other affine-plane marginals are supplied by the present MPO construction, without attributing that extension to OCL. No identification of individual realizations or sample paths is implied.

## 6. Parallel levels, common measurability and dense recovery

For parallel levels \(r,t\), MPO21 with constant tests says
\[
 \mathbf E_w(M_rM_t)=
  \frac{2}{v\theta^2}\iint
    a(y)b(r,y)\kappa(r-t,y-z)a(z)b(t,z)\,dy\,dz .
 \tag{MPO27}
\]
This is finite uniformly in \(r,t\). Near \(y=z\) the common majorant is \(C|y-z|^{-3/2}\); away from it the kernel is bounded. The two Gaussian weights are integrable and \(b\le1\). The corresponding first moment is
\((v\theta)^{-1}\int a(y)b(r,y)^2dy\).
Continuity of \(b\), off-diagonal continuity of \(\kappa\), and the uniform \(O(\epsilon^{1/2})\) contact bound give continuity of MPO27 in \((r,t)\), including \(r=t\). In particular
\[
 \mathbf E_w|M_r-M_t|^2\longrightarrow0\quad(t\to r),
 \qquad \sup_r\mathbf E_w M_r^2<\infty .
 \tag{MPO28}
\]

There is no uncountable exceptional-set assertion hidden here. First construct all rational-level variables on one common path space using Section3. Their \(L^2\) continuity extends uniquely to each real level. For any specified real \(r\), compare its own PCAF with a rational sequence using MPO27 on that countable family; this proves equality of the extension and that PCAF in \(L^2\).

For completeness a jointly measurable modification can be chosen using only the rational variables. On growing compact intervals choose rational step maps \(r_n(r)\) with uniform squared \(L^2\) approximation error at most \(2^{-4n}\); uniform continuity from MPO28 permits this. The random step functions \(M_{r_n(r)}\) are jointly measurable. For each fixed \(r\), Markov's inequality and Borel–Cantelli give convergence to the \(L^2\) extension almost surely. Define the new version by their finite limit when it exists and zero otherwise. It is jointly measurable, nonnegative, and agrees almost surely at every specified real \(r\); any fixed finite-dimensional PCAF law is preserved. This construction does not claim simultaneous pathwise continuity in \(r\).

The integral in MPO9 now exists as a bounded random variable. For every fixed \(\alpha>0\), \(r\mapsto1-e^{-\alpha M_r}\) is \(L^2\)-continuous by the Lipschitz bound \(\alpha|M_r-M_t|\); it is bounded by one. Gaussian weighted Riemann sums consequently converge to that integral in \(L^2(\mathbf Q_w)\), with Gaussian tails handled separately. This pays the random-layer measurability and quadrature limits used below.

There is a companion deterministic energy continuity. With \(\widehat a\) the two-dimensional Fourier transform,
\[
 \mathcal E(Z_r-Z_t,Z_r-Z_t)
 =\int_{\mathbb R^2}\int_{\mathbb R}
    |e^{-irq}-e^{-itq}|^2\,|\widehat a(p)|^2F(q,p)\,dq\,dp
 \longrightarrow0 .
 \tag{MPO29}
\]
The majorant is \(4|\widehat a(p)|^2m(p)\), integrable by MPO3. Thus \(Z_r\) is energy-continuous, has constant energy norm \(K_0^{1/2}\), and has the Bochner identity
\[
                  b=\int_{\mathbb R}\gamma(r)Z_r\,dr
                  \quad\hbox{in }\mathcal H .
 \tag{MPO30}
\]
Its norm integral is at most \(W_1K_0^{1/2}\). Pairing with any compact smooth bulk test verifies equality with \(G w\) by Fubini; density in \(\mathcal H\) gives the identity. In particular \(v\le W_1^2K_0\), proving \(D_0\ge0\).

If finite nested sets of parallel levels have dense union in \(\mathbb R\), their trace-potential span contains every \(Z_r\) in its closure, and then contains \(b\) by MPO30. Projection convergence therefore gives
\[
             p_0(P_{r_1},\ldots,P_{r_n})\downarrow0 .
 \tag{MPO31}
\]
All finite subfamilies still have strictly positive zero probabilities by MPO26. For the prescribed countable family their simultaneous zero event has probability zero, by continuity of probability under decreasing events. Neither assertion is inconsistent with the other.

## 7. An explicit random-plane estimator proves the all-N bound

Choose finitely many parallel levels \(r_j\) and positive weights \(c_j\), and write
\[
 W_c=\sum_jc_j,\qquad
 b_c=\sum_jc_j Z_{r_j},\qquad
 \epsilon_c=\frac{\|b-b_c\|_\mathcal E^2}{v},\qquad
 p_j=c_j/W_c,\qquad
 \varrho_{\alpha,c}=\sum_jp_j(1-e^{-\alpha M_{r_j}}).
 \tag{MPO32}
\]
Sample \(N\) independent levels \(S_i\) from this finite prior, independently of the bulk path. Conditional on that path,
\[
 E_{S_1,\ldots,S_N}
    \exp\{-\alpha\sum_{i=1}^N M_{S_i}\}
       =(1-\varrho_{\alpha,c})^N .
 \tag{MPO33}
\]
Repeated draws use the same \(M_{S_i}\); the exponent adds their strengths. The repeated-observation block kernel in MPO5 therefore has exactly the correct Laplace functional.

Use \(\beta=b/\sqrt v\in\mathcal H\), whose energy norm is one. For this observed list, the Schur expression in MPO6 has the variational identity
\[
 H_{\mathcal P}(\alpha)
 =\inf_{\xi\in\mathcal L_N}
       \left\{\|\beta-\mathcal T^*\xi\|_\mathcal E^2
                    +\alpha^{-1}\|\xi\|_{\mathcal L_N}^2\right\}.
 \tag{MPO34}
\]
Expansion of the square and minimization of the strictly positive operator \(K+\alpha^{-1}I\) proves the equality even for repeated planes. This is a Hilbert energy identity, requiring no Gaussian field assumption.

Choose for every observed plane
\(\xi_i(y)=W_c\sqrt\theta\,s(y)/(N\sqrt v)\).
Then \(\mathcal T^*\xi=(W_c/(N\sqrt v))\sum_i Z_{S_i}\). The expectation of its energy error and its noise penalty are exactly
\[
 \begin{split}
 E_S\|\beta-\mathcal T^*\xi\|_\mathcal E^2
 &=\epsilon_c+
     \frac{W_c^2K_0-\|b_c\|_\mathcal E^2}{Nv},\\
 \alpha^{-1}\|\xi\|^2&=\frac{W_c^2\theta A_0}{N\alpha v}.
 \end{split}
 \tag{MPO35}
\]
The first identity is the Hilbert-space variance of an independent sample average; its cross term with \(b-b_c\) vanishes because that sample average has mean \(b_c\). Its numerator is nonnegative. Thus
\[
 \mathbf E_w(1-\varrho_{\alpha,c})^N
 \le \epsilon_c+
       \frac{W_c^2K_0-\|b_c\|_\mathcal E^2}{Nv}
        +\frac{W_c^2\theta A_0}{N\alpha v}.
 \tag{MPO36}
\]

Take positive Gaussian quadrature weights on increasing compact intervals, with mesh tending to zero. MPO29–30 give \(W_c\to W_1\), \(b_c\to b\) in energy, and \(\epsilon_c\to0\). Section6 gives \(\varrho_{\alpha,c}\to\varrho_\alpha\) in \(L^2\). For each fixed integer \(N\), the bounded Lipschitz function \(x\mapsto(1-x)^N\) may therefore be passed to the limit, giving MPO11. No observation number is sent to infinity inside a prelimit source comparison.

Now let \(N\to\infty\) in that established inequality. Since \(0\le\varrho_\alpha\le1\), bounded convergence gives \(\mathbf Q_w(\varrho_\alpha=0)=0\). For \(\alpha=1\) this holds on one probability-one event, and the pointwise inequality
\(1-e^{-\alpha x}\ge\min\{1,\alpha\}(1-e^{-x})\)
makes \(\varrho_\alpha>0\) there for every positive \(\alpha\). To prove MPO12, take \(N=\lfloor(2c)^{-1}\rfloor\ge1\). Then \(N\ge(4c)^{-1}\) and \((1-c)^N\ge1-Nc\ge1/2\). Hence
\(\mathbf Q_w(\varrho_\alpha\le c)\le2(D_0+D_1/\alpha)/N\le8(D_0+D_1/\alpha)c\).
All constants are finite for the fixed actual kernel; no quantitative uniformity over all kernels is claimed.

## 8. Scope, attribution and the original-model boundary

This theorem makes a simultaneous compatibility statement for the actual continuum covariance kernels. It constructs more than separate single-profile or single-plane exponential mixtures: one source-weighted bulk path law, the actual ordered source endpoints, a prescribed countable collection of finite plane measures, the measurable parallel mass field, and its random-layer anti-concentration coexist. Fixed finite zero atoms and dense-family recovery are proved on that same probability space.

It does not show that this law is the joint limit of the original Ising marked currents. NPM/OCL's single-plane identification retains its original same-sequence defect-zero premise. A changed microscopic source or a finite multi-plane rate comparison requires its own source and descendant budgets. COT's separately derived cross-source thin-section consequence is not a premise of this paper. Likewise RLS's original-law theorem remains separately credited; MPO11 is a new derivation in the auxiliary law, not a replacement for it.

The bulk Hunt process can have jumps. The full matrix Laplace functional and all-N random-layer bounds therefore do not by themselves supply nearest-neighbor geometric connectivity, lower mass at a prescribed crossed plane, or control of the original complete current's negligible-mass connectors. No local Markov-field assertion, nonlinear conditional-prediction convergence, Binder floor, fixed pure-power normalization, all-real-mesh field law, Schwartz-moment completion or Möbius/SCT covariance follows.

### Sources and reading boundary

- Actual [NKO](natural-plane-continuum-operator-compactness.md) supplies the compact natural-plane covariance and normalization; [PFI](natural-plane-faithfulness-and-bulk-projection.md) supplies the genuine bulk/plane spectral densities, positivity and Fourier conventions. Their already published mathematical bodies and complete reviews remain their own work.
- [TDC](unconditional-plane-dirichlet-compatibility.md), canonical blob `27965b2fb4637e65c1615d1e7cc52c95d9871bd4`, supplies the actual bulk regular transient form, Gaussian finite-energy source, smooth plane measure and true trace. [OCL](natural-plane-common-occupation-law.md), canonical blob `b3343bbe1f96ac9d39ffe6aad159faa1c7e60ea4`, is used only to identify the one-plane marginal with its earlier full common law. Both are published in batch77 commit `9575a663867ce441d7bb52abc4175d653cc61dae`. Root's prior complete contributor reading is not a new independent vote.
- Liping Li, *Generalizing Dirichlet-to-Neumann operators*, actual [arXiv:2202.10914](https://arxiv.org/pdf/2202.10914), observed v1. Newly read Section2.1–2.2, extracted lines223–374: finite-energy Hilbert decomposition, smooth measure/PCAF, time change and the quasi-support/physical-support distinction. This adopts the standard correspondence stated there; it is not a full audit of that paper or its cited books.
- P. J. Fitzsimmons and J. Pitman, *Kac's moment formula and the Feynman–Kac formula for additive functionals of a Markov process*, SPA79 (1999),117–134, actual [author PDF](https://www.stat.berkeley.edu/~pitman/kac.pdf). Newly read extracted lines215–338 and403–550: ordered moment induction, PCAF occupation identity Eq.(21), mixed moments and terminal-weight version Eq.(32). Section4 had been separately read for OCL. The standard Eq.(21) applicability is explicit above; the source-weighted sampled-time calculation is derived here.
- Z.-Q. Chen, M. Fukushima and J. Ying, *Traces of symmetric Markov processes and their characterizations*, actual [author/reprint PDF](https://arxiv.org/pdf/math/0606784). Newly selected extracted lines3862–3946: exceptional sets and the symmetric process/Dirichlet-form framework. This does not claim a fresh full-paper reading. No simulation or numerical estimator is used.

All original mathematical derivations after these named inputs, including the source-weighted path law, countable-family construction, entire-transform faithfulness proof, strictly positive finite-union residual, measurable parallel masses, dense recovery and random-plane estimator, are part of this new author manuscript. The present authoring record precedes complete nonauthor review and any immutable-object publication. This final paragraph and the original author-date and pending-review statements retain the author's earlier freeze and source/execution scope; later completed independent review and preservation are recorded separately. The exact raw was subsequently saved as 61acec83f39ca06a703747d90669b8366184ac91 and fully read back at 2026-10-08 22:27:03 UTC. Its separately actual complete raw-review prefix is 28a88f112baf3cd9127c630826b1778531edd966, 29894 B /162 literal LF, SHA-256 18ff3886a425a1050b015a5507436cf762db0318aefd122252a1630afa2a890c, read back at 2026-10-08 22:39:19 UTC. Canonical binding and repository path/tree/commit/ref publication are distinct later operations. No later theorem is inserted as a premise of the frozen proof.
