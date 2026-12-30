# Independent audit of the lattice contact-gradient theorem

Research batch 8, 2026-10-07. The complete now-published unit-2 HQ proof, including its axial supplement, passes independent reconstruction. HQ is now an independently checked actual-model input here, rather than an unavailable or merely announced premise. The original non-Gaussian, fixed-power, full-scale conformal target remains unresolved.

The root subsequently read and checked this complete reconstruction. The new Hessian-orthogonal deductions in §§8–9 have a further [non-author review](review-hq-audit.md), whose scope is stated explicitly. A later pinned source refresh found the HQ proof through (60) unchanged and separately audited the new midpoint-equivalence supplement; see [late-hq-refresh.md](late-hq-refresh.md).

## 1. Source identity and certification scope

The current reads are pinned at [ebb004c0d9f62e2e27cd89c79249941493201241](https://github.com/TheorySwampland/ising-model/commit/ebb004c0d9f62e2e27cd89c79249941493201241):

- [anisotropic-contact-covariance.md](https://github.com/TheorySwampland/ising-model/blob/ebb004c0d9f62e2e27cd89c79249941493201241/research/critical-3d-ising-conformal-limit-2/msg/anisotropic-contact-covariance.md), complete equations (1)–(60), blob b40f98171767a6d13992d307873b901de4184b8b;
- [anisotropic-contact-covariance-review.md](https://github.com/TheorySwampland/ising-model/blob/ebb004c0d9f62e2e27cd89c79249941493201241/research/critical-3d-ising-conformal-limit-2/msg/anisotropic-contact-covariance-review.md), including its dated supplement, blob 25723314cc9e57e100a8c8f8433086dcbe091f7b;
- [anisotropic-bond-variance.md](https://github.com/TheorySwampland/ising-model/blob/ebb004c0d9f62e2e27cd89c79249941493201241/research/critical-3d-ising-conformal-limit-2/msg/anisotropic-bond-variance.md), completely reread. Its main argument was already independently reconstructed in [bond-reflection.md](bond-reflection.md).

The displayed blob reads and commit-path reads returned identical content strings. This checks source identity separately from mathematical correctness.

The only imported transfer construction is [normal-regularity.md §2 at d61b33ea525c15c8392e678a069a67374d2029d7](https://github.com/TheorySwampland/ising-model/blob/d61b33ea525c15c8392e678a069a67374d2029d7/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/normal-regularity.md). That entire section was reread and reconstructed. None of its later regularity conclusions is needed for HQ. The scalar infrared estimate and Lebowitz bound are the same actual-model inputs already reviewed for the variance theorem: \(G(x)\le C/(1+|x|)\) in dimension three at \(\beta_c\). No stronger power law or Gaussian scaling premise enters.

The peer review is not used as a substitute for a proof. The matrix monotone representative, both diagonal aliases, exceptional fibers, and source conventions are checked independently below.

## 2. Checked conclusion and the ordinary/OS distinction

In the specified infinite-volume critical free nearest-neighbor state, write

\[
B_i(x)=\sigma_x\sigma_{x+e_i},\qquad
K_i(x)=\tfrac12[B_i(x)+B_i(x-e_i)],\qquad
P=I-\tfrac13\mathbf1\mathbf1^{\mathsf T},\qquad Q=PK.
\tag{H1}
\]

There is a bounded positive covariance multiplier \(\mathsf F\) and a constant
\(\operatorname{sech}^4(6\beta_c)\le\kappa<\infty\) such that, almost everywhere on the Brillouin torus,

\[
\boxed{\ \|\mathsf F(k)-\kappa P\|\le Cw(k),\qquad
w(k)=\sum_j(1-\cos k_j).\ }
\tag{HQ}
\]

The constant \(\kappa\) is the essential uniform zero-momentum limit of the covariance multiplier of the **fixed actual state**. It is not a subsequence-dependent parameter.

For arbitrary finite real vector arrays, let

\[
Q(h)=\sum_xh_x^{\mathsf T}Q(x),\qquad
\mathcal D(h)=\sum_{x,j}|h_{x+e_j}-h_x|^2.
\]

Then the exact ordinary bilinear estimate is

\[
\boxed{\left|\operatorname{Cov}(Q(h),Q(g))
 -\kappa\sum_xh_x^{\mathsf T}Pg_x\right|
 \le C\sqrt{\mathcal D(Ph)\mathcal D(Pg)}.}
\tag{H2}
\]

Its remainder is not asserted to be a positive covariance. If all active anchors and their bond endpoints are strictly in the positive time half-space, actual RP and disjoint reflected supports imply

\[
0\le\|Q(h)\|_\theta^2\le C\mathcal D(Ph).
\tag{H3}
\]

This applies (H2) to \(g=\theta h\), with the contact term exactly zero. It does not insert a second reflection into the ordinary slicing argument ruled out in bond-reflection.md.

For a fixed \(C_c^1\) profile at positive physical gap, the symmetric difference has squared OS norm \(O(N)\). The midpoint convention has \(O(N)\) for \(C_c^2\) profiles. The common-anchor outgoing convention has the distinct proved bound \(O(N^2)\). These upper bounds assert neither actual divergence nor boundedness.

## 3. Bounded covariance and positive axial transfer

The variance proof applies to \(S_{ij}=K_i-K_j\). A diagonal exchange sends it to its negative, and its support still occupies normal levels \(q-1,q,q+1\). Its negative lag matrices begin at lag two. Thus the same two-parity slicing factor \(12\), the identity \(S_{12}=S_{10}-S_{20}\), and a second slicing reduce the variance to body-diagonal lines. Expanding the finitely many bonds and using Lebowitz with \(G(x)\le C/(1+|x|)\) gives a summable line bound \(C(1+|n|)^{-2}\). Consequently

\[
\operatorname{Var}Q(h)\le C\sum_x|Ph_x|^2.
\tag{H4}
\]

No full three-dimensional absolute covariance summability is assumed. Translation invariance gives \(0\preceq\mathsf F\preceq CP\). Every symmetric \(K_i\) is even under every coordinate reflection, so the multiplier is even separately in each momentum and real symmetric. Permutations act on both coordinates and directional labels.

Site-plane RP allows plane spins in a closed-half cylinder: condition on the plane in a symmetric finite free box before forming a reflected square. Bond-plane RP follows from

\[
e^{\beta\sigma_-\sigma_+}
=\cosh\beta[1+\tanh\beta\,\sigma_-\sigma_+].
\]

Fixed-cylinder free exhaustion passes both forms to the same actual critical free state. GKS monotonicity makes this limit independent of the cofinal symmetric boxes.

On the site-reflection quotient, normal translation is symmetric and

\[
\|U^nF\|_\theta^2=(F,U^{2n}F)_\theta\le\mathbb E|F|^2.
\]

Iterated reflection Cauchy–Schwarz gives
\(\|UF\|_\theta\le\|F\|_\theta^{1-2^{-m}}
(\mathbb E|F|^2)^{2^{-m}/2}\).
It preserves null vectors and extends to a self-adjoint contraction \(T\).
Bond-plane RP gives \((F,TF)_\theta\ge0\), hence \(0\le T\le I\).
No spectral gap, auxiliary transfer matrix, or growing-cylinder estimate is used.

Fix \(a\perp\mathbf1\), \(X_a=a^{\mathsf T}K\), and
\(f_a=a^{\mathsf T}\mathsf F a\le C|a|^2=:C_a\).
A finite tangential sum shifted to normal center one has support in layers \(0,1,2\). Its lag-\((n+2)\) covariance is exactly \((F_b,T^nF_b)_\theta\). The shift by two is essential.

Tangential Fourier localization against squared trigonometric polynomials makes all Hausdorff differences nonnegative almost everywhere. Intersecting the countably many full-measure sets, the scalar Hausdorff theorem gives

\[
c_n(k')=\int_{[0,1]}\lambda^{n-2}\,d\mu_{k'}(\lambda)
\quad(n\ge2),\qquad
\mu_{k'}([0,1])=c_2(k')\le C_a.
\tag{H5}
\]

Moment uniqueness and polynomial approximation give measurability of the measure kernel. Riemann–Lebesgue excludes an atom at one because the original normal density is bounded. Thus the fiber representation is proved, rather than presupposed.

## 4. Poisson decomposition and essential contact limit

Split the measure in (H5) at \(\lambda=1/2\). With

\[
P_\lambda(t)=\frac{1-\lambda^2}{1-2\lambda\cos t+\lambda^2},
\qquad
g(t,k')=\int_{[1/2,1)}\lambda^{-2}P_\lambda(t)\,d\mu_{k'}(\lambda),
\]

\(g\) is nonnegative, integrable, and decreasing on \(0<t<\pi\).
The Fourier coefficients of orders zero and one of this high part must be removed:

\[
\begin{split}
f_a(t,k')&=g(t,k')+R(t,k'),\\
R&=c_0+2c_1\cos t
-\int_{[1/2,1)}\lambda^{-2}(1+2\lambda\cos t)\,d\mu\\
&\qquad+2\sum_{n\ge2}
\left(\int_{[0,1/2)}\lambda^{n-2}\,d\mu\right)\cos nt.
\end{split}
\tag{H6}
\]

Fourier uniqueness proves this in \(L^1\). The low part is uniformly \(C^2\).
The identity \(\sum_{n\ge2}n^2\,2^{-(n-2)}=22\), together with
\(|\sin nt|\le n\sin t\), gives the derivative contributions
\(2C_a\), \(4C_a\), and \(44C_a\), each times \(\sin t\). Hence

\[
|\partial_tR|\le50C_a\sin t.
\tag{H7}
\]

Thus \(f_a(k)-50C_aw(k)\) decreases in every positive coordinate in the distributional sense. The correction has a minus sign because it removes possible short-lag increases.

Positive mollification preserves these derivative signs. At two strictly coordinatewise ordered Lebesgue points, passing the same mollifier to zero preserves order. Choose a Lebesgue point within \(\epsilon\) of the essential supremum of the corrected function. Every sufficiently small positive Lebesgue point lies below it in coordinate order and hence has value within \(\epsilon\) of that supremum. The correction tends uniformly to zero. Evenness extends this essential uniform corner limit to every octant.

Finite polarization gives a matrix limit \(\Sigma\). It commutes with all permutations and annihilates \(\mathbf1\), so \(\Sigma=\kappa P\). This identifies a limit of the actual multiplier, rather than a value assigned on a null ray.

For sampled smooth profiles, Parseval controls total normalized Fourier mass and a discrete-gradient bound makes the mass outside any fixed origin neighborhood vanish. The essential multiplier limit therefore gives

\[
N^{-3}\operatorname{Cov}(Q(h(\cdot/N)),Q(g(\cdot/N)))
\longrightarrow\kappa\int h^{\mathsf T}Pg.
\tag{H8}
\]

Cell averages obey the same argument by Jensen and \(L^2\) translation continuity. This is covariance convergence; it alone asserts no Gaussian law or higher-moment uniform integrability.

## 5. Diagonal aliases and the third coordinate

Let \(u_{ij}=e_i-e_j\) index components, \(f_{ij}=u_{ij}^{\mathsf T}\mathsf F u_{ij}\), and let \(v=e_i-e_j,w=e_i+e_j,e_l\) index spatial translations. The latter basis spans an index-two sublattice. With \(\alpha=k_i-k_j,\eta=k_i+k_j\), its restricted multiplier is exactly

\[
\begin{split}
H_{ij}(\alpha,\eta,\zeta)=\tfrac12\big[
&f_{ij}((\eta+\alpha)/2,(\eta-\alpha)/2,\zeta)\\
&+f_{ij}((\eta+\alpha)/2+\pi,(\eta-\alpha)/2+\pi,\zeta)\big].
\end{split}
\tag{H9}
\]

The factor \(1/2\) is normalized Haar disintegration over the two preimages. Both it and the high alias are required.

Diagonal site reflections at \(x_i-x_j=0\) and \(1\) give positive transfer for translation by \(v\); one step moves the normal coordinate by two. The shifted \(S_{ij}\) has normal support \(1,2,3\) and is odd. Thus
\(-c_{n+2}[b]=(F_b,T_v^nF_b)_{\vartheta_0}\ge0\).
The high Poisson part now has negative sign, so

\[
H(\alpha,\eta,\zeta)\ge H(0,\eta,\zeta)-C(1-\cos\alpha).
\tag{H10}
\]

The zero value is the proved fiber limit, not an arbitrary representative.

Axial Poisson decomposition gives uniform first and second derivatives whenever the differentiated coordinate stays away from zero. For almost every remaining \(\zeta\), bounded weak derivatives yield a jointly locally Lipschitz representative in the other two coordinates away from their axes. Near \((\pi,\pi)\), even periodicity makes each corresponding first derivative vanish at \(\pi\). Moving one coordinate at a time proves

\[
|f_{ij}(\pi+s,\pi+t,\zeta)-f_{ij}(\pi,\pi,\zeta)|
\le C(s^2+t^2).
\tag{H11}
\]

No mixed derivative is needed.

Fix a good \(\zeta\), apply (H10) at \(\alpha=2t\), and approach zero through good nonzero \(\eta\). At \(\alpha=0\), the low point is \((\eta/2,\eta/2)\), where local continuity identifies the fiber limit. At \(\alpha=2t\), neither low coordinate is zero when \(|\eta|<t\). Local continuity, the two-coordinate essential corner limit \(L_{ij}(\zeta)\), and (H11) give
\(f_{ij}(t,-t,\zeta)\ge L_{ij}(\zeta)-Ct^2\).
One first uses rational \(t\) and then continuity. The exceptional fiber \(\eta=0\) is never assumed good.

Evenness changes this value to \(f_{ij}(t,t,\zeta)\). The axial decreasing correction gives the reverse bound. Sandwich a general pair between its corner and \((r,r)\), where \(r=\max(|k_i|,|k_j|)\). This proves

\[
|f_{ij}(k_i,k_j,\zeta)-L_{ij}(\zeta)|
\le C(k_i^2+k_j^2).
\tag{H12}
\]

The remaining coordinate needs matrix order. Uniformity in \(a/|a|\), first on a countable dense set, gives a common \(A\) such that
\(\mathsf M=\mathsf F-AwP\) decreases in every positive coordinate in Loewner order. Its interior representative is locally Lipschitz. Define boundary values by
\(\lim_{\epsilon\downarrow0}\mathsf M(k+\epsilon\mathbf1)\).
Bounded matrix monotonicity gives existence. Uniform derivatives in coordinates kept positive make this convention commute with fixing those coordinates. Therefore (H12) passes to boundary faces, with origin value \(\Sigma\).

The matrix
\(\mathsf A(k)=\Sigma-\mathsf F(k)+Aw(k)P\)
is positive semidefinite. At \(k=t e_l\), (H12) for \(u_{il},u_{jl}\) bounds their \(\mathsf A\)-quadratic forms by \(Ct^2\), because their pair corners are at the full origin. Since \(u_{ij}=u_{il}-u_{jl}\),

\[
u_{ij}^{\mathsf T}\mathsf A(t e_l)u_{ij}
\le2u_{il}^{\mathsf T}\mathsf A(t e_l)u_{il}
+2u_{jl}^{\mathsf T}\mathsf A(t e_l)u_{jl}\le Ct^2.
\]

This controls the missing-coordinate dependence of \(L_{ij}\). Combining it with (H12), the three difference quadratic forms determine the matrix on the trace-free plane and prove the local \(O(|k|^2)\) bound. Boundedness away from zero gives the global torus version (HQ).

## 6. Positive contact and exact source conventions

Put \(s=\operatorname{sech}^2(6\beta_c)\). For a finite physical bond polynomial \(F=\sum_e c_e\sigma_x\sigma_y\), condition outside its even endpoints. They are conditionally independent, each with variance at least \(s\). Write \(F=\sum_{x\ {\rm even}}\sigma_xA_x\), with \(A_x=\sum_{y\sim x}c_{xy}\sigma_y\). Then
\(\operatorname{Var}F\ge s\sum_x\mathbb E A_x^2\).
For each \(x\), condition instead outside its finite set of odd neighbors. Those neighbors have no internal edges, so
\(\mathbb E A_x^2\ge s\sum_{y\sim x}c_{xy}^2\).
Every edge has one even endpoint. Therefore

\[
\operatorname{Var}F\ge s^2\sum_e c_e^2.
\tag{H13}
\]

For \(\sum f(x/N)a^{\mathsf T}K(x)\), the physical edge coefficient is
\(\tfrac12a_i[f(x/N)+f((x+e_i)/N)]\).
Its squared sum divided by \(N^3\) tends to \(|a|^2\int f^2\).
Together with (H8), this proves \(\kappa\ge s^2\).
Symmetric averaging is not asserted to preserve arbitrary lattice coefficient norms.

The gradient normalization is
\(\int w|\widehat h|^2\,dk/(2\pi)^3=\mathcal D(h)/2\).
Fourier Cauchy–Schwarz applied to HQ proves (H2), and exact contact cancellation at positive reflection gap proves (H3).

For fixed positive-gap profiles, all following differences are centered and remain in the same positive-half algebra:

\[
\begin{aligned}
\operatorname{Var}(D_N^{\rm out}-D_N^{\rm sym})&\le C_fN^2,
&&f\in C_c^1,\\
\operatorname{Var}(D_N^{\rm mid}-D_N^{\rm sym})&\le C_f,
&&f\in C_c^2.
\end{aligned}
\tag{H14}
\]

The first edge-coefficient error is \(O(N^{-1})\). The second compares an endpoint average with a midpoint value and is \(O(N^{-2})\). Each occupies \(O(N^3)\) edges. The unsigned Lebowitz/infrared sum is
\(\sum_{x,y\in Q_{CN}}(1+|x-y|)^{-2}=O(N^4)\),
giving exactly the displayed two powers. For merely \(C_c^1\) midpoint profiles this argument gives only the \(N^2\) error.

Ordinary Cauchy–Schwarz bounds each remainder's squared OS norm by its variance. The OS triangle inequality yields

\[
\|D_N^{\rm sym}\|_\theta^2=O(N),\qquad
\|D_N^{\rm mid}\|_\theta^2=O(N),\qquad
\|D_N^{\rm out}\|_\theta^2=O(N^2),
\tag{H15}
\]

with exactly the regularities above. The midpoint mean is subtracted; no small uncentered mean is assumed. The fixed physical gap survives all one-site shifts for sufficiently large real \(N\).

Ordinary variance instead satisfies

\[
\operatorname{Var}D_N^{\rm sym}(f)
=2\kappa\sum_xf(x/N)^2+O(N)
\sim2\kappa N^3\int f^2.
\tag{H16}
\]

HQ gives an \(O(N^{-2})\) error in the normalized symmetric covariance when compared with its discrete contact sum. Riemann-sum accuracy must separately match the stated profile regularity when replacing that sum by an integral. For outgoing and midpoint sources, (H14) preserves the leading white covariance limit. It does not by itself preserve this \(N^{-2}\) error: ordinary Cauchy–Schwarz with the midpoint error gives only \(O(N^{-3/2})\) after covariance normalization, and with the outgoing error only \(O(N^{-1/2})\). Sharper mixed-covariance estimates are a separate source-bridge task. No such rate is silently imported into this audit.

## 7. Axial supplement and its order of limits

The canonical axis \(\mathsf F_j(t)=\mathsf F(t e_j)\) is a legitimate limit of good tangential fibers. Away from zero, uniform normal derivatives give equicontinuity; monotone boundary convergence and a finite covering make it uniform. Near zero, HQ controls both the nearby fiber and axial value by their distance from \(\kappa P\). Thus the complete normal circle converges uniformly.

Its Fourier coefficients
\(C_n^{(j)}=(2\pi)^{-1}\int e^{int}\mathsf F_j(t)\,dt\)
inherit all Hausdorff inequalities. There is a positive matrix measure \(M_j\), annihilating \(\mathbf1\), with
\(C_n^{(j)}=\int\lambda^{n-2}\,dM_j(\lambda)\succeq0\) for \(n\ge2\).
A fresh Riemann–Lebesgue argument excludes an atom at one; it is not inferred from atom-free approximating measures.

Abel summation at zero and positive monotone convergence first give

\[
\sum_{n\ge2}C_n^{(j)}
=\tfrac12[\kappa P-C_0^{(j)}-2C_1^{(j)}].
\]

Taking traces proves absolute norm convergence. Only then subtract the uniformly convergent Fourier series from its value at zero:

\[
2\sum_{n\ge2}(1-\cos nt)C_n^{(j)}
=\kappa P-\mathsf F_j(t)-2(1-\cos t)C_1^{(j)}.
\]

The left side is positive and bounded by \(Ct^2P\). Divide a finite partial sum by \(t^2\), let \(t\to0\), then increase the partial sum. This gives

\[
D_j:=\sum_{n\ge2}n^2C_n^{(j)}
=\int\frac{4-3\lambda+\lambda^2}{(1-\lambda)^3}\,dM_j(\lambda),
\qquad \sum_{n\ge2}n^2\|C_n^{(j)}\|<\infty.
\tag{H17}
\]

The high-part inverse-third Poisson kernel
\((1+\lambda)/[\lambda(1-\lambda)^3]\)
differs from the displayed kernel by \(1/\lambda\), integrable on \([1/2,1)\). At zero the displayed kernel is four, accounting for lag two. All short-lag corrections are retained.

Uniform twice differentiation now gives

\[
\mathsf F(t e_j)=\kappa P+t^2B_j+o(t^2),\qquad
B_j=-C_1^{(j)}-D_j.
\tag{H18}
\]

No sign for \(B_j\) follows. Hausdorff monotonicity and the weighted tail imply \(n^3\|C_n^{(j)}\|\to0\). These are canonical transverse-zero-mode coefficients, not an assumed absolutely convergent transverse spatial sum.

Cubic symmetry gives \(B_j=b_LR_j+b_T(P-R_j)\), with
\(R_j=\tfrac32(Pe_j)(Pe_j)^{\mathsf T}\)
and the same two real numbers for every axis. The multiplier

\[
\mathsf J(k)=\kappa P+2\sum_jB_j(1-\cos k_j)
\tag{H19}
\]

is a nearest-neighbor derivative contact. Its bilinear form is
\(\kappa\sum h^{\mathsf T}Pg+\sum_{x,j}\nabla_jh_x^{\mathsf T}B_j\nabla_jg_x\),
and it vanishes between supports at lattice distance greater than one.
After subtraction the remainder is globally \(O(w)\), and \(o(t^2)\) on each individual axis. Uniform integrability of the inverse-third moment in tangential momentum has not been proved. There is no joint \(o(|k|^2)\) conclusion.

For peer (58), first fix \(N\) and send the transverse square size \(L\) to infinity. The normalized square produces a product Fejér kernel, giving

\[
J_N=\sum_{n,m}h(n/N)^{\mathsf T}C_{n+m}^{(j)}h(m/N)\ge0.
\]

For bounded profiles supported in \((\delta,M)\), at most \(O(N)\) pairs have a given sum, and that sum is at least \(2\delta N\). Therefore

\[
J_N\le C_hN\sum_{r\ge2\delta N}\|C_r^{(j)}\|
\le\frac{C_h}{N}\sum_{r\ge2\delta N}r^2\|C_r^{(j)}\|
=o(N^{-1}).
\tag{H20}
\]

This proves precisely
\(\lim_{N\to\infty}N\lim_{L\to\infty}\|H_{N,L}\|_\theta^2=0\).
No uniform approximation at \(L\asymp N\) is supplied. The fixed compact three-dimensional bound (H15) is unchanged. The supplement passes with this order of limits.

## 8. Hessian-orthogonal sources and the remaining Dirichlet cost

Let

\[
\mathcal L_i=2-\tau_{e_i}-\tau_{-e_i},\qquad q_N(x)=q(x/N),
\]

and, for \(q\in C_c^\infty(\{x_0>c>0\})\), define

\[
h_N=N^2\big((\mathcal L_1-\mathcal L_2)q_N,\,
            (\mathcal L_2-\mathcal L_0)q_N,\,
            (\mathcal L_0-\mathcal L_1)q_N\big).
\tag{H21}
\]

Commutativity gives the exact finite identities

\[
\sum_i h_{N,i}=0,\qquad \sum_i\mathcal L_i h_{N,i}=0.
\tag{H22}
\]

Thus for every scalar lattice field \(\phi\), summation by parts gives

\[
\sum_{x,i}h_{N,i}(x)\Delta_i\phi(x)=0.
\tag{H23}
\]

This kills the scalar Hessian comparison in bond-reflection.md exactly.

The Dirichlet budget still has order \(N\). Set

\[
\mathcal Hq=
((\partial_2^2-\partial_1^2)q,\,
 (\partial_0^2-\partial_2^2)q,\,
 (\partial_1^2-\partial_0^2)q).
\]

Uniform Taylor expansion and Riemann sums yield

\[
N^{-3}\sum_x|h_N(x)|^2\to\int|\mathcal Hq|^2,\qquad
N^{-1}\mathcal D(h_N)\to\int|\nabla\mathcal Hq|^2.
\tag{H24}
\]

The second integral is positive for nonzero compact smooth \(q\): if it vanished, compact support would force \(\mathcal Hq=0\). Fourier transformation then makes \(\widehat q\) vanish wherever not all of \(k_0^2,k_1^2,k_2^2\) coincide, a dense open set. Continuity forces \(q=0\). The first integral is positive by the same argument.

The actual theorem therefore gives

\[
\operatorname{Var}Q(h_N)
=\kappa\sum_x|h_N(x)|^2+O(N)
\sim\kappa N^3\int|\mathcal Hq|^2,\qquad
0\le\|Q(h_N)\|_\theta^2\le C_qN.
\tag{H25}
\]

Hessian cancellation does not improve this proved budget. A stronger estimate must use additional structure of the actual remainder on this coefficient subspace, or an actual favorable mixed-response-to-norm ratio. Rescaling alone leaves that ratio unchanged.

The continuum diagonal tensor \(H_{ij}=\delta_{ij}(\mathcal Hq)_i\) is trace-free and has zero **double divergence**, but generally nonzero divergence. A smooth compact diagonal tensor with true transversality satisfies \(\partial_iH_{ii}=0\) for every \(i\); each component is constant along its own axis and compactly supported, hence zero. Nonzero compact fully transverse-traceless probes require off-diagonal components. One cannot invoke a full TT Ward identity for (H21) solely from its two cancellations.

## 9. Positive contact does not provide a strict reflected response

A comparison makes this limitation precise. Take independent unbiased spins \(\eta_x\), an independent massless nearest-neighbor GFF \(\phi\), and define

\[
\mathcal K_i=K_i^\eta+c\Delta_i\phi,\qquad
\mathcal Q=P\mathcal K .
\]

Both factors have native RP and the directional transformation law, and the product preserves them. Distinct unoriented i.i.d. spin edges are uncorrelated, so

\[
\mathsf F_{\rm iid}(k)
=P\,\operatorname{diag}((1+\cos k_i)/2)\,P.
\]

Writing \(\lambda_i=2(1-\cos k_i)\), the total multiplier is

\[
\mathsf F_{\rm cmp}(k)=\mathsf F_{\rm iid}(k)
+c^2\frac{(P\lambda)(P\lambda)^{\mathsf T}}{\sum_i\lambda_i}.
\tag{H26}
\]

It has positive contact coefficient \(\kappa=1\), satisfies HQ, and consists of a finite-range part and the previously proved \(r^{-5}\) Hessian tail. For (H21), the Hessian insertion is zero by (H23). The i.i.d. bond observable and its reflected copy depend on disjoint independent spins at a fixed positive physical gap. Therefore

\[
\|\mathcal Q(h_N)\|_\theta^2=0
\]

for large \(N\), despite nonzero ordinary contact and order-\(N^3\) variance. Every OS pairing of that vector is then zero by reflection Cauchy–Schwarz.

This is not critical Ising and does not retain the physical identity between magnetic spins and their bond observables. It shows only that positive contact, HQ, and native RP do not force a nonzero Hessian-orthogonal reflection vector or mixed response. One can even declare the independent \(\phi\) factor even under the global spin flip of \(\eta\); parity alone does not enforce the missing spin-product relation. This example is not an obstruction to a sharper universal **upper** bound on such sources.

## 10. Adoption boundary

HQ, the actual unique positive contact coefficient, the exact lattice gradient estimate, all three source-convention rates, and the axial supplement through peer (60) are independently certified here. Earlier statements that the full text was unavailable or HQ remained unreviewed retain only their historical reading scope.

A previously conditional theorem whose sole extra hypothesis was exactly HQ can now discharge that hypothesis after its remaining assumptions are checked. This does not automatically certify the rest of that theorem.

The actual symmetric and midpoint squared OS norm is now bounded by \(O(N)\); the outgoing bound from this source comparison is \(O(N^2)\). Neither is the desired \(O(1)\) certificate norm. Positive contact vanishes at reflected separation. Hessian-orthogonal sources remove one descendant mechanism but retain an order-\(N\) available Dirichlet budget and no proved nonzero response. The next actual input is a sharper estimate on that projected remainder or a directly favorable mixed-response ratio.
