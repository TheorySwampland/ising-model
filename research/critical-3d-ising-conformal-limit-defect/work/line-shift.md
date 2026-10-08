# Finite translation of a straight twist segment

Research date: 2026-10-08. This note proves a discrete shape identity, a sublinear segment-shift free-energy bound, and a positive summable interaction of the two endpoint extensions. It uses the actual critical signed state and no continuum translation generator. The resulting spectral measure describes a finite segment shifted by one lattice step; it is distinct from the vector spectral measure in [vector-response.md](vector-response.md).

The subsequent [periodic shape theorem](periodic-shape-cost.md) strengthens the finite unit-strength cost to \(-\log H_N=O(\log N)\), and the endpoint interaction to \(\mathcal E_N\le8\beta_c^2K_{\rm IR}^2/(N+1)^2\). Its proof uses the zero pressure established here and the later general signed energy comparison. A polynomial lower bound on \(H_N\) still does not imply a positive limiting overlap.

## Geometry and statement

Write \(\beta=\beta_c\), and use the straight twist of [vector-response.md](vector-response.md): the negative bonds are

\[
\{(x,0,z),(x,1,z)\},\qquad x\ge1.
\]

Let \(e(k)=\{(1,0,k),(1,1,k)\}\) and

\[
Q(k)=e^{2\beta\sigma_{(1,0,k)}\sigma_{(1,1,k)}},
\qquad
H_N=\mu_\eta\!\left(\prod_{k=1}^NQ(k)\right),
\qquad H_0=1.
\tag{1}
\]

Flipping precisely these \(N\) bonds moves the corresponding segment of the dual line from \(x=1/2\) to \(x=3/2\), with one transverse connector at each endpoint. Adjacent elementary bulges cancel their shared transverse edge modulo two. The product in (1) is therefore one segment displacement with two endpoint bends, rather than \(N\) unrelated bulges. Its thermodynamic partition ratio is well defined by the finite-deformation theorem. Set \(q=H_1\), which is also the normalization in the vector note.

There is a probability measure \(\nu\) on \((0,1]\) such that

\[
H_N=\int_{(0,1]}\lambda^N\,d\nu(\lambda),\qquad N\ge0.
\tag{2}
\]

Its support reaches \(1\), and it is not a point mass. More quantitatively, put

\[
R_\beta=\frac{1+\sqrt{\tanh\beta}}{1-\sqrt{\tanh\beta}},
\qquad
\delta_\beta=(1-e^{-2\beta})\tanh\beta,
\qquad
m_c(r)=\langle\sigma_0\rangle^+_{B_r(0),\beta_c}.
\]

For every integer \(r\ge0\), let

\[
W_r=\{-r,\ldots,r+2\}\times\{-r-1,\ldots,r+2\},
\qquad n_r=|W_r|=(2r+3)(2r+4).
\]

Then

\[
\boxed{\quad
0\le-\log H_N
\le2n_r\log R_\beta+8\beta N m_c(r),
\qquad
\frac{-\log H_N}{N}\longrightarrow0.
\quad}
\tag{3}
\]

The positive cost of one elementary bulge satisfies the uniform strict bound

\[
e^{-2\beta}\le q\le1-\delta_\beta^2<1.
\tag{4}
\]

The endpoint mixed response

\[
\mathcal E_N=
\log\frac{H_{N+2}H_N}{H_{N+1}^2}
\tag{5}
\]

obeys the exact positive sum rule

\[
\boxed{\quad
\mathcal E_N>0\quad(N\ge0),\qquad
\sum_{N=0}^\infty\mathcal E_N=-\log q,
\qquad
-\log(1-\delta_\beta^2)\le\sum_N\mathcal E_N\le2\beta.
\quad}
\tag{6}
\]

These estimates do not prove that \(\lim_NH_N\) is positive, or give a power law. Their proof handles transverse boundaries before using translation symmetry.

## Symmetric transverse strip

First take any finite transverse set \(W\subset\mathbb Z^2\) invariant under \(r(x,y)=(2-x,y)\), containing \((1,0),(1,1)\), with free transverse boundary and infinite longitudinal extent. Let \(D_0\) and \(B\) be the diagonal transverse weight and longitudinal kernel from [line-spectral.md](line-spectral.md):

\[
D_0(s)=\exp\!\left(\beta\sum_{e\subset W}\eta_es_{\partial e}\right),
\qquad
B(s,t)=\exp\!\left(\beta\sum_{u\in W}s_ut_u\right).
\]

Removing the negative bond at \(x=1\) in every longitudinal slice replaces \(D_0\) by \(D_1=D_0Q\). Define the configuration permutation

\[
(Us)_{(x,y)}=g_y s_{(2-x,y)},\qquad
g_y=\begin{cases}-1,&y\ge1,\\+1,&y\le0.\end{cases}
\tag{7}
\]

It is an involution. It preserves all longitudinal interactions, so \(UBU=B\). On the transverse seam, reflection changes the original condition \(x\ge1\) to \(x\le1\), and the gauge factor changes its complement; the resulting negative seam is exactly \(x\ge2\). Other transverse edge signs are unchanged. Thus

\[
UD_0U=D_1.
\tag{8}
\]

Both the boundary shape and the free transverse condition are essential here. An arbitrary fixed box need not have identical original and shifted transfer eigenvalues. A periodic transverse geometry with a second twist would require treating that second twist as well; no assertion about moving only one partner in such a finite geometry is used.

The positive definite longitudinal kernel has the tensor product form

\[
B=\bigotimes_{u\in W}
\begin{pmatrix}e^\beta&e^{-\beta}\\e^{-\beta}&e^\beta\end{pmatrix}.
\]

Let \(T_0=D_0^{1/2}BD_0^{1/2}\), with normalized positive Perron vector \(\psi\) and largest eigenvalue \(\Lambda\). Use instead the two symmetric transfer matrices

\[
S_i=B^{1/2}D_iB^{1/2},\qquad
P_i=S_i/\Lambda,\qquad i=0,1.
\tag{9}
\]

The matrices \(T_0\) and \(S_0\) have the same eigenvalues. By (8), \(S_1=US_0U\). Hence both \(P_i\) are strictly positive definite contractions, with simple largest eigenvalue \(1\). A normalized positive Perron vector of \(S_0\) is

\[
\chi=\Lambda^{-1/2}B^{1/2}D_0^{1/2}\psi.
\tag{10}
\]

The Perron vector of \(S_1\) is \(U\chi\), also positive. The positivity of the entries of \(B^{1/2}\) follows from its one-spin factor displayed below.

## Segment transfer identity

Let \(H_{N,W}\) denote (1) in the stationary infinite-strip state. Then the exact identity is

\[
\boxed{\quad H_{N,W}=\langle\chi,P_1^N\chi\rangle,
\qquad N=0,1,\ldots.\quad}
\tag{11}
\]

For verification, the stationary slice-transfer formula gives

\[
H_{N,W}
=\Lambda^{-(N-1)}
\langle\psi,Q T_0 Q\cdots T_0 Q\psi\rangle
\quad(N\ge1),
\]

with \(N\) factors of \(Q\). On the other hand,

\[
B^{1/2}\chi
=\Lambda^{-1/2}B D_0^{1/2}\psi
=\Lambda^{1/2}D_0^{-1/2}\psi.
\]

Expanding \(S_1^N\) between these endpoint vectors gives exactly the same expression. At \(N=0\), normalization gives 1. Therefore the spectral measure

\[
\nu_W(E)=\langle\chi,\mathbf1_E(P_1)\chi\rangle
\tag{12}
\]

is a probability measure on \((0,1]\), and its moments are \(H_{N,W}\). In particular \(H_{N,W}\le1\), and

\[
\lim_{N\to\infty}H_{N,W}
=\nu_W(\{1\})=|\langle\chi,U\chi\rangle|^2>0.
\tag{13}
\]

Equation (13) is a finite-width fidelity formula for the original and translated Perron states. It does not provide a width-uniform positive overlap.

For the stated quantitative lower bound, the one-spin square-root kernel is

\[
B_1^{1/2}=
\begin{pmatrix}a&b\\b&a\end{pmatrix},\quad
a=\tfrac12\left(\sqrt{2\cosh\beta}+\sqrt{2\sinh\beta}\right),\quad
b=\tfrac12\left(\sqrt{2\cosh\beta}-\sqrt{2\sinh\beta}\right)>0.
\]

The ratio \(a/b\) is \(R_\beta\). Any two rows of \(B^{1/2}\) have pointwise ratios between \(R_\beta^{-|W|}\) and \(R_\beta^{|W|}\). In (10), this matrix acts on a positive vector. Thus every ratio of coordinates of \(\chi\) obeys the same bound, and

\[
\langle\chi,U\chi\rangle
\ge R_\beta^{-|W|}\sum_s\chi(s)^2
=R_\beta^{-|W|}.
\]

Consequently, uniformly in \(N\),

\[
R_\beta^{-2|W|}\le H_{N,W}\le1.
\tag{14}
\]

No estimate for the finite-width spectral gap is used.

## Strict elementary cost and inverse moment

The operator

\[
A=B^{1/2}QB^{-1/2}
\]

acts on only the two spins at the endpoints of the flipped edge, despite the size of the transfer space. Commutation of \(D_0\) with \(Q\) gives \(S_1=AS_0\), and hence

\[
P_1\chi=A\chi.
\tag{15}
\]

For that two-spin factor, \(\operatorname{cond}(B^{1/2})=\coth\beta\). The diagonal matrix \(I-Q\) has smallest singular value \(1-e^{-2\beta}\), so

\[
\sigma_{\min}(I-A)
\ge(1-e^{-2\beta})\tanh\beta=\delta_\beta.
\]

Since \(0\le I-P_1\le I\),

\[
1-q_W
=\langle\chi,(I-P_1)\chi\rangle
\ge\|(I-P_1)\chi\|^2
=\|(I-A)\chi\|^2
\ge\delta_\beta^2.
\tag{16}
\]

The pointwise lower bound on \(Q\) gives \(q_W\ge e^{-2\beta}\).

There is also a local inverse identity:

\[
P_1^{-1}\chi
=P_1^{-1}P_0\chi
=B^{-1/2}Q^{-1}B^{1/2}\chi.
\tag{17}
\]

The two-spin norm on its right is at most \(e^{2\beta}\coth\beta\). Thus

\[
\int\lambda^{-2}\,d\nu_W(\lambda)
\le e^{4\beta}\coth^2\beta.
\tag{18}
\]

Using (10) and the Perron equation in (17) also gives the exact first inverse moment

\[
\int\lambda^{-1}\,d\nu_W(\lambda)
=\langle\psi,Q^{-1}\psi\rangle
=2\cosh(2\beta)-q_W.
\tag{19}
\]

The last equality uses \(Q+Q^{-1}=2\cosh(2\beta)\) pointwise. These are actual local operator bounds, independent of transverse width.

## Width limit and sublinear cost

The unique critical signed Gibbs state and the strip convergence established in [thermodynamic-limit.md](thermodynamic-limit.md) and [line-spectral.md](line-spectral.md) give \(H_{N,W_r}\to H_N\) for every fixed \(N\). Compactness of probability measures on \([0,1]\) and uniqueness from all their moments give a unique weak limit \(\nu\), proving (2). The inverse-second-moment bound (18) passes by lower semicontinuity and excludes an atom at zero. It also gives uniform integrability of \(\lambda^{-1}\), so (19) passes with equality:

\[
\int\lambda^{-2}\,d\nu\le e^{4\beta}\coth^2\beta,
\qquad
\int\lambda^{-1}\,d\nu=2\cosh(2\beta)-q.
\tag{20}
\]

Equivalently,

\[
\int\frac{(1-\lambda)^2}{\lambda}\,d\nu(\lambda)
=2\cosh(2\beta)-2=4\sinh^2\beta.
\tag{21}
\]

The strict elementary-cost bound (16) passes directly and proves (4).

For the estimate uniform in segment length, interpolate the \(N\) flipped bonds by multiplying the base weight by \(\exp[t\sum_{k=1}^N\log Q(k)]\), \(0\le t\le1\), in both the strip and the full lattice. All dimensionless coupling magnitudes remain at most \(\beta_c\). The conditional specifications in \(U=B_r(V(e(k)))\) agree, and the choice of \(W_r\) ensures \(U\cup\partial U\subset W_r\times\mathbb Z\). The common-mixture theorem gives

\[
|\langle\sigma_{\partial e(k)}\rangle_{t,W_r}
-\langle\sigma_{\partial e(k)}\rangle_t|
\le4m_c(r).
\]

This remains valid near a segment endpoint: the two compared specifications contain exactly the same partial seam there. Differentiating the two logarithmic partition ratios and integrating over \(t\) yields

\[
|\log H_N-\log H_{N,W_r}|
\le8\beta N m_c(r).
\tag{22}
\]

Combining (14) and (22) proves the bound in (3). For each fixed \(r\), divide by \(N\) and let \(N\to\infty\); then let \(r\to\infty\), using the proved critical fact \(m_c(r)\to0\). This proves the zero cost per shifted lattice segment. Alternatively, \(r=\lfloor N^{1/4}\rfloor\) in (3) gives an explicit sublinear envelope without requiring a decay exponent for \(m_c\).

For a probability moment sequence, \(\lim_NH_N^{1/N}\) equals the supremum of the spectral support: the upper bound is immediate, and any positive mass above a smaller threshold gives the reverse bound after taking \(N\)-th roots. Equation (3) therefore proves \(\sup\operatorname{supp}\nu=1\). It does not prove an atom at 1. Since \(q<1\), this measure cannot be \(\delta_1\); nor can it be a point mass below 1. This proves the non-Dirac assertion in the statement.

The noncommutation that remains possible is now precise: every finite strip has the positive overlap in (13), but that overlap can tend to zero with width, even though the limiting spectral support reaches 1. No interchange of the long-segment and infinite-width limits has been assumed.

## Endpoint sum rule

The moment representation gives complete monotonicity and strict log convexity:

\[
(-1)^k\Delta^kH_N\ge0,
\qquad H_{N+1}^2<H_NH_{N+2}.
\tag{23}
\]

For the second inequality, use Cauchy–Schwarz for \(\lambda^{N/2}\) and \(\lambda^{(N+2)/2}\); equality would force \(\lambda\) constant on the support. The measure is non-Dirac and has no atom at zero, so equality cannot occur, even for \(N>0\).

Set \(r_N=H_{N+1}/H_N\). These ratios are strictly increasing and at most 1. Their limit is 1: if it were less than 1, the Cesàro mean of \(\log r_N\) would give a nonzero exponential cost, contrary to (3). Thus

\[
\sum_{N=0}^M\mathcal E_N
=\sum_{N=0}^M\log\frac{r_{N+1}}{r_N}
=\log r_{M+1}-\log q
\longrightarrow-\log q.
\]

This proves (6). It also yields the tail identity and estimate, for \(N\ge1\),

\[
\sum_{k=N}^\infty\mathcal E_k
=-\log r_N
\le\frac{-\log H_N}{N}
\le\frac{2n_r\log R_\beta}{N}+8\beta m_c(r).
\tag{24}
\]

The first inequality follows because \(-\log r_N\) is decreasing and its first \(N\) terms sum to \(-\log H_N\). This is integrated spatial control of an actual family of deformation interactions; it is stronger than knowing only that each interaction tends to zero.

To identify the geometry exactly, start with the background whose segment \(1,\ldots,N\) is shifted. Flip \(e(0)\) or \(e(N+1)\) to extend its left or right endpoint. Longitudinal translation gives the same single-extension ratio \(H_{N+1}/H_N\) for either endpoint. The double-extension ratio is \(H_{N+2}/H_N\). Their mixed logarithmic response is precisely (5). The two extension bonds are distinct also at \(N=0\).

The distant-endpoint terms cancel the specified local geometric subtractions from [lattice-response.md](lattice-response.md), when no subtraction neighborhood meets both changes. The full sum in (6) includes the microscopic contact region and is not renormalization independent. For example, a local perimeter subtraction changes the cost of the two new endpoint connectors for every \(N\ge1\); its effect on the complete sum can be concentrated at small \(N\). The positivity and exact normalization above are statements for the bare lattice partition ratios.

## Softened-seam susceptibility

There is also an integrated estimate for the real-coupling interpolation, with a precise limitation at its endpoints. For \(t\in[0,1]\), replace the coupling on \(e(k)\), at every \(k\in\mathbb Z\), by \(\beta(2t-1)\). All other couplings remain those of \(\eta\). Denote the canonical infinite-volume state by \(\mu_t\), and put

\[
X(k)=\sigma_{(1,0,k)}\sigma_{(1,1,k)},\qquad
C_t(n)=\operatorname{Cov}_{\mu_t}(X(0),X(n)),
\qquad
a_\beta=\frac{\cosh(2\beta)-q}{\sinh(2\beta)}=-\mu_0(X(0))>0.
\]

These are genuine nearest-neighbor real-coupling models with magnitudes at most \(\beta_c\). At intermediate \(t\), they are not specified as geometric translations of the twist.

The longitudinal transfer construction applies unchanged: all couplings crossing a longitudinal reflection plane are still positive and independent of \(t\). In particular \(C_t(-n)=C_t(n)\ge0\), and each \(C_t(n)\), \(n\ge0\), is the moment of a finite positive measure \(\rho_t\) on \([0,1]\). The integrated susceptibility satisfies

\[
\boxed{\quad
\int_0^1\left[C_t(0)+2\sum_{n=1}^\infty C_t(n)\right]dt
\le\frac{a_\beta}{\beta}<\infty.
\quad}
\tag{25}
\]

Equivalently, by the nonnegative geometric series and Tonelli,

\[
\int_0^1\int_{[0,1]}
\frac{1+\lambda}{1-\lambda}\,d\rho_t(\lambda)\,dt
\le\frac{a_\beta}{\beta}.
\tag{26}
\]

The susceptibility is therefore finite for almost every interpolating coupling. Equations (25)–(26) alone do not establish finiteness at \(t=0\) or \(t=1\). The later [physical-slice theorem](physical-slice-response.md) proves it at both endpoints using allocation positivity and the spatial-folding vector bound. The subsequent [pressure regularity theorem](softened-pressure-regularity.md), using the general signed energy comparison along the entire path, now proves uniform susceptibility, \(p\in C^2([0,1])\), and equality in the integrated susceptibility bound. Its derivatives at the two endpoints are one-sided; fidelity still requires a different inverse-gap estimate.

Here is the full finite-width derivation and limit. Write

\[
D_t=D_0Q^t,\qquad
S_t=B^{1/2}D_tB^{1/2},\qquad
p_W(t)=\log\Lambda_W(t)-\log\Lambda_W(0),
\]

where \(\Lambda_W(t)\) is the simple Perron eigenvalue of \(S_t\). The same involution has \(UQU=Q^{-1}\), hence \(US_tU=S_{1-t}\). Therefore

\[
p_W(t)=p_W(1-t),\qquad p_W(0)=p_W(1)=0.
\]

Differentiating the simple eigenvalue, or the finite-cylinder weights before removing their ends, gives

\[
p_W'(t)=2\beta\mu_{t,W}(X(0)),
\qquad
p_W''(t)=4\beta^2
\left[C_{t,W}(0)+2\sum_{n=1}^\infty C_{t,W}(n)\right]\ge0.
\tag{27}
\]

For the second identity, the cumulant of \(\sum_{k=1}^NX(k)\), divided by \(N\), is

\[
C_{t,W}(0)+2\sum_{n=1}^{N-1}(1-n/N)C_{t,W}(n).
\]

At fixed width the positive finite transfer matrix has a spectral gap, so this converges to the absolutely summable expression in (27). Finite-dimensional analytic eigenvalue perturbation justifies the same limit of the second derivative of pressure. The gap is used only at fixed width; no uniform gap is needed.

Put \(a_{\beta,W}=(\cosh(2\beta)-q_W)/\sinh(2\beta)\). Symmetry gives \(p_W'(1)=-p_W'(0)=2\beta a_{\beta,W}\). Integrating (27) proves the exact finite-width identity

\[
\int_0^1\left[C_{t,W}(0)+2\sum_{n=1}^\infty C_{t,W}(n)\right]dt
=\frac{a_{\beta,W}}{\beta}.
\tag{28}
\]

For every fixed \(t,n\), the canonical-state theorem and the strip exhaustion argument give \(C_{t,W_r}(n)\to C_t(n)\). These bounded pointwise limits are measurable in \(t\). For each finite partial sum in (28), dominated convergence in \(t\) passes to the width limit. The summands are nonnegative, so the integral of that partial sum is at most \(a_\beta/\beta\). Monotone convergence in the number of terms proves (25). This argument alone concludes an inequality: susceptibility mass could concentrate in the interpolation parameter or escape to longer longitudinal scales. The later pressure regularity theorem excludes both losses by a uniform summable covariance bound and joint parameter-and-width convergence.

There is a well-defined full-lattice line pressure along this path,

\[
p(t)=\lim_{N\to\infty}\frac1N
\log\mu_0\!\left(\exp\left[2\beta t\sum_{k=1}^NX(k)\right]\right).
\tag{29}
\]

To verify existence, compare the finite-segment logarithm in (29) with its width-\(W_r\) version by the interpolation proof of (22); the error divided by \(N\) is at most \(8\beta t m_c(r)\). The fixed-width long-segment limit is \(p_{W_r}(t)\). In addition, the common-mixture comparison for the two stationary softened backgrounds gives

\[
|p_{W_r}'(t)-2\beta\mu_t(X(0))|\le8\beta m_c(r),
\]

uniformly in \(t\). Thus the finite-width derivatives converge uniformly, and integration from zero shows uniform convergence of \(p_{W_r}\) to a continuously differentiable function. The long-segment comparison identifies that function with (29). It follows that

\[
p(t)=p(1-t),\quad p(0)=p(1)=0,\quad
p'(t)=2\beta\mu_t(X(0)),\quad
p'(0)=-2\beta a_\beta<0.
\tag{30}
\]

The function is convex. Its strict negative endpoint derivative rules out the identically zero function; convexity with equal endpoint values then gives \(p(t)<0\) for every \(0<t<1\). In free-energy language, every strictly intermediate softened seam has a positive excess free energy per unit length, although the original and completely translated straight seams have equal line pressure. This is a concrete obstruction to treating this particular coupling interpolation as a family of cost-free spatial translations.

The strict inequality has an explicit bound. Conditioning one endpoint spin of the bond \(X\) on every other spin bounds its local field by \(6\beta\), so \(|\mu_{t,W}(X)|\le\tanh(6\beta)\) and \(C_{t,W}(0)\ge\operatorname{sech}^2(6\beta)\). The nonnegative terms in (27) give \(p_W''(t)\ge4\beta^2\operatorname{sech}^2(6\beta)\). Subtracting the quadratic with this second derivative, and using convexity and the zero endpoint values, proves

\[
\boxed{\quad
p(t)\le-2\beta^2\operatorname{sech}^2(6\beta)\,t(1-t),
\qquad 0\le t\le1.
\quad}
\tag{30a}
\]

The width limit preserves this uniform bound. The separate [softened-seam review](../msg/softened-seam-review.md) checks both this strengthening and (25)–(30).

The [strict junction contraction](strict-junction-contraction.md) strengthens the midpoint pressure bound; its [dense kink consequence](dense-kink-pressure.md) gives a uniform positive cost per shifted run after the separate plateau pressures are removed, including one-row gaps.

## Scope of the mechanism

The reflection and gauge transformation compare two entire straight line positions on a finite strip with matching boundary shape. They force equal transfer maxima. The critical boundary comparison then turns that finite-width equality into a sublinear cost for shifting an arbitrarily long finite segment in the full lattice. This is a rigorous discrete translation mechanism and a telescoping endpoint sum rule. It is not a Ward identity for an infinitesimal continuum displacement.

In particular, the probability measure \(\nu\) in (2) is the spectral measure of a boundary-changing segment insertion. The centered vector covariance uses the different measure \(\rho\) in [line-spectral.md](line-spectral.md). No inequality here transfers the support, sum rule, or inverse moment from \(\nu\) to the low-energy tail of \(\rho\). A continuous interpolation of the flipped coupling is a line with weakened real couplings at intermediate values, not a geometrically translated lattice line. Treating its derivative as the physical displacement would add an unproved matching premise.

What remains unresolved is a width-uniform positive lower bound on the endpoint overlap, an asymptotic power law for \(H_N\), a comparison to the straight-line vector channel, and the continuum shape derivative. The later polynomial lower bound controls one side of the possible decay but does not identify its asymptotic form. The exact finite-width overlap (13) supplies a concrete object for that next comparison; (3) and (6) are already unconditional critical-lattice estimates.

The subsequent [free-cylinder affinity theorem](../msg/cylinder-perron-affinity.md) improves the finite-width overlap bound to a polynomial in the transverse area. It retains the cylinder's longitudinal cutoff inside the weighted endpoint-response sum and proves the exact bridge \(\langle\chi_0,\chi_1\rangle=\cosh\beta\langle\psi_0,\psi_1\rangle\) for this binary unit shift. It also bounds the scalar seam fidelity susceptibility by \(O(\log|W|)\). These are full physical-slice statements for compatible finite free cylinders; they neither give a positive infinite-width overlap nor bounds for growing restrictions of the canonical infinite-width slice.

Separately, the [segment spectral endpoint theorem](segment-spectral-endpoint.md) uses the actual infinite-width polynomial moment and ratio estimates to prove \(\nu([1-\varepsilon,1])\ge c_b\varepsilon^b\), with \(b=8\beta_c^2K_{\rm IR}^2\). Its inverse-gap moments of every order at least \(b\) diverge. This concerns the uncentered segment insertion measure alone; it neither produces an atom at one nor transfers that lower bound to the centered energy or vector spectrum.

## Review and dependency

The symmetric-strip construction, transfer identity, endpoint-overlap estimate, strict \(q\) bound, negative spectral moment, and endpoint geometry were independently checked by a delegated reviewer. The reviewer subsequently approved the complete written proof, including the coefficient and limit passage in (25), uniform convergence of the pressure derivatives, and strict interior negativity in (30); only a prose typo was identified and corrected. The boundary comparison and its normalization are imported from the already reviewed [thermodynamic note](thermodynamic-limit.md), ultimately using Newman's signed FK comparison and critical vanishing of ferromagnetic magnetization; their source audit is linked there. All new transfer and discrete-shape arguments are given here directly. Historical novelty is not asserted, and no defect-CFT premise is used.
