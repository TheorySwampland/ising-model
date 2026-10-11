# Many local magnetic modes and the full change-of-law cost

Written 2026-10-12, starting from repository commit \(b0ef8932\). The unit entry was reread in full. This note constructs perturbations of the exact original state \(\mu=\mu_{\beta_c}^{\mathrm f}\) and computes their cost. It establishes a limitation of a growing-rank quadratic strategy; it does not settle the original non-Gaussian scaling-limit problem.

The new statement is a native critical-model separation. For arbitrarily many sufficiently remote, mutually separated nearest-neighbor edges, add a common coupling \(\varepsilon_n\downarrow0\). The covariance-weighted operator norm of the perturbation tends to zero. Its full-spin relative entropy can nevertheless tend to zero, to a nonzero finite value, or to infinity, with an explicit limiting overlap in all three cases. At the same time the whole rescaled field can be coupled to its original law at vanishing cost in every fixed Wasserstein distance in a fixed weighted Sobolev dual, and every fixed Schwartz mixed-moment difference vanishes.

Spatial escape is part of the construction. This does not establish a comparable statement for perturbations filling one fixed macroscopic observation region. Its use is to identify which inference fails: raw partition growth or a divergent full-spin information cost does not, by itself, imply a changed macroscopic field law when the rank grows.

## Statement in the prescribed critical state

Fix a lattice coordinate vector \(e\), and write

\[
\rho=\mu(\sigma_0\sigma_e),\qquad v=1-\rho^2>0,
\qquad
\psi(t)=\log(\cosh t+\rho\sinh t).
\tag{1}
\]

Spin-flip symmetry makes the two-spin marginal
\(\pi(s,t)=(1+\rho st)/4\). Finite energy gives \(\rho<1\): conditional on the other spins, either sign at one vertex has probability bounded below by \(1/(1+e^{12\beta_c})\). Griffiths positivity gives \(\rho\ge0\). No numerical value of \(\beta_c\) or \(\rho\) is used.

Let \(m_n\to\infty\) be any sequence of positive integers and let \(\varepsilon_n\downarrow0\). Independently prescribe any meshes \(a_n\downarrow0\) and deterministic normalizations \(b_n\ne0\), and define the original field

\[
\Phi_n=b_n\sum_{x\in\mathbb Z^3}\sigma_x\delta_{a_nx}.
\tag{2}
\]

There exist sets of \(m_n\) pairwise disjoint translated nearest-neighbor edges
\(E_n=\{\{x_{n,j},x_{n,j}+e\}:1\le j\le m_n\}\) such that the actual changed law

\[
\frac{dQ_n}{d\mu}
=\frac{\exp\{\varepsilon_n T_n\}}{Z_n},
\qquad
T_n=\sum_{j=1}^{m_n}\sigma_{x_{n,j}}\sigma_{x_{n,j}+e},
\qquad
Z_n=\mu(e^{\varepsilon_nT_n})
\tag{3}
\]

has the following properties.

* In one fixed weighted Sobolev dual \(H^*\), \(W_p(\operatorname{Law}_{Q_n}\Phi_n,\operatorname{Law}_\mu\Phi_n)\to0\) for every fixed \(1\le p<\infty\). Every fixed real Schwartz mixed-moment difference also tends to zero. No existence of an original scaling limit is assumed.
* The exact full-law reverse entropy satisfies

    \[
    D_{\mathrm{KL}}(\mu\Vert Q_n)
    =m_n[\psi(\varepsilon_n)-\rho\varepsilon_n]+o(1),
    \qquad
    D_{\mathrm{KL}}(\mu\Vert Q_n)
    \sim \frac{v}{2}m_n\varepsilon_n^2.
    \tag{4}
    \]

    The product-approximation accuracy below is chosen sufficiently small to make the asymptotic equivalence valid even when the right side tends to zero.
* If \(v m_n\varepsilon_n^2\to\lambda\in[0,\infty)\), then

    \[
    1-\|\mu-Q_n\|_{\mathrm{TV}}
    \longrightarrow 2\overline\Phi(\sqrt\lambda/2),
    \tag{5}
    \]

    where \(\overline\Phi\) is the standard Gaussian upper tail. If \(v m_n\varepsilon_n^2\to\infty\), then \(\|\mu-Q_n\|_{\mathrm{TV}}\to1\).

Here and below \(\|P-Q\|_{\mathrm{TV}}=\sup_A|P(A)-Q(A)|\). Every perturbation changes only finitely many original nearest-neighbor couplings at each \(n\), all upwards. The reference law in (3) is always the original infinite-volume critical free state. In particular, this is not a substitution of an independent-spin system for the target model.

## Finite product approximation from the original correlation

The only spatial decay input is

\[
G(x):=\mu(\sigma_0\sigma_x)\le \frac{C}{1+|x|},
\qquad\text{hence }G(x)\longrightarrow0.
\tag{6}
\]

The nearest-neighbor \(d=3\) critical scope follows from the infrared and MMS bound recorded in [Duminil-Copin–Panis, equation (1.6)](https://arxiv.org/html/2404.05700v2). The model definition and this upper-bound statement were checked. No lower bound, critical exponent or quantitative mixing rate is imported.

For finite disjoint spin supports \(F,G\), the current pairing inequality proved in [this unit's conformal-route note](conformal-route.md#finite-graph-inequality) bounds every covariance between two spin monomials by sums containing a cross correlation. Odd/odd products have at least one cross pair; even/even covariances have at least two. Consequently, for every fixed pair of finite supports and local functions \(u,w\),

\[
\operatorname{Cov}_\mu(u(\sigma_F),w(\sigma_{z+G}))
\longrightarrow0\qquad(|z|\to\infty).
\tag{7}
\]

Indeed, expand local functions in the finite Walsh basis of spin monomials. There are only finitely many terms, and (6) makes every cross-pair bound vanish. Applied to the atom indicators
\(2^{-|F|}\prod_{x\in F}(1+\eta_x\sigma_x)\), this proves total-variation convergence of the joint finite spin marginal to the product of its two marginals. There is no assertion uniform in growing supports.

That finite statement suffices. Fix \(n\), a finite observation box \(\Lambda_n\), and any accuracy \(\delta_n>0\). Place the first edge far from \(\Lambda_n\), then the second far from the accumulated finite support, and continue for \(m_n\) steps. At each step demand error at most \(\delta_n/m_n\). The triangle inequality and contraction of total variation under tensoring give

\[
\left\|
\operatorname{Law}_\mu(\sigma_{\Lambda_n},
(\sigma_{x_{n,j}},\sigma_{x_{n,j}+e})_{j\le m_n})
-\mu_{\Lambda_n}\otimes\pi^{\otimes m_n}
\right\|_{\mathrm{TV}}
\le\delta_n.
\tag{8}
\]

Additional finite lower bounds on all distances can be imposed when placing each edge. The supports therefore escape any prescribed box. This recursive selection is deterministic and uses existence from (7); it asserts no efficient computable distance bound.

## Paying the exponential tilt before using the approximation

Set \(s_n=m_n\varepsilon_n\). On the finite marginal in (8), the tilting function \(f_n=e^{\varepsilon_nT_n}\) lies between \(e^{-s_n}\) and \(e^{s_n}\). If two probability laws are within total variation \(\delta\), tilting both by the same positive \(f\in[\ell,u]\) changes this distance to at most \(2(u/\ell)\delta\). To verify it, write the difference of the normalized densities as the sum of a numerator difference and a normalizer difference, then integrate their absolute values.

For (8), this gives

\[
\left\|
\operatorname{Law}_{Q_n}(\sigma_{\Lambda_n},\text{edge spins})
-\mu_{\Lambda_n}\otimes\pi_{\varepsilon_n}^{\otimes m_n}
\right\|_{\mathrm{TV}}
\le 2e^{2s_n}\delta_n,
\tag{9}
\]

where \(d\pi_\varepsilon(s,t)\) is proportional to \(e^{\varepsilon st}d\pi(s,t)\). The reference observation-box marginal remains precisely \(\mu_{\Lambda_n}\).

The reference normalizer is \(e^{m_n\psi(\varepsilon_n)}\). The same bounded-function comparison gives

\[
\left|Z_n-e^{m_n\psi(\varepsilon_n)}\right|
\le2e^{s_n}\delta_n.
\tag{10}
\]

Since both normalizers are at least \(e^{-s_n}\), if \(2e^{2s_n}\delta_n\le1/2\), then

\[
\left|\log Z_n-m_n\psi(\varepsilon_n)\right|
\le4e^{2s_n}\delta_n.
\tag{11}
\]

The freedom to choose edge locations permits any positive \(\delta_n\), including one much smaller than \(e^{-2s_n}\). This exponential price is paid explicitly, even in the regime \(m_n\varepsilon_n\to\infty\).

## Whole-field coupling and every fixed mixed moment

Use the same weighted Sobolev space as the inherited [sparse upward response theorem, Section 4](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/sparse-upward-response.md#4-the-same-budget-controls-the-entire-random-field):

\[
\|f\|_H^2
=\sum_{|\alpha|\le2}\int_{\mathbb R^3}
(1+|z|^2)^{m_0}|\partial^\alpha f(z)|^2\,dz,
\qquad m_0>3.
\tag{12}
\]

The fixed local point-evaluation estimate is
\(\|\delta_z\|_{H^*}\le C(1+|z|^2)^{-m_0/2}=:\rho_H(z)\).
This follows from the usual local \(H^2(\mathbb R^3)\) evaluation bound, with the weight comparable throughout a unit neighborhood. In particular, every Schwartz test lies continuously in \(H\), and at each fixed \(n\)

\[
B_n:=|b_n|\sum_x\rho_H(a_nx)<\infty,
\qquad
\|\Phi_n\|_{H^*}\le B_n
\quad\text{for every spin configuration}.
\tag{13}
\]

The spin series is absolutely convergent in \(H^*\). Let \(K_n=\max\{1,B_n\}\). Choose the finite box \(\Lambda_n\) so large that its deterministic field tail is at most

\[
\tau_n:=|b_n|\sum_{x\notin\Lambda_n}\rho_H(a_nx)
\le n^{-1}K_n^{-n}.
\tag{14}
\]

Choose the accuracy in (8) so small that

\[
\zeta_n:=2e^{2s_n}\delta_n\le n^{-1}K_n^{-2n},
\qquad
e^{2s_n}\delta_n=o\!\left(\min\{1,m_n\varepsilon_n^2\}\right),
\qquad m_n\delta_n\to0.
\tag{15}
\]

All requirements are compatible because they involve only finitely many positive quantities at a fixed \(n\). The edges are selected after \(\Lambda_n\) and \(\delta_n\) are fixed.

Equation (9) makes the two observation-box marginals differ in total variation by at most \(\zeta_n\). Maximally couple these finite spin marginals, then extend the coupling to whole configurations by their regular conditional distributions given the box. These conditional laws exist on the countable-spin standard Borel space. With probability at least \(1-\zeta_n\), the fields agree inside \(\Lambda_n\); their difference then has \(H^*\) norm at most \(2\tau_n\). Always its norm is at most \(2B_n\). Hence, for every fixed \(p\ge1\),

\[
W_p(\operatorname{Law}_{Q_n}\Phi_n,
    \operatorname{Law}_\mu\Phi_n;H^*)^p
\le(2\tau_n)^p+(2B_n)^p\zeta_n\longrightarrow0.
\tag{16}
\]

For a fixed degree \(k\) and Schwartz tests \(f_1,\ldots,f_k\), telescope the product under this coupling. Its expectation difference is at most

\[
2k\left(\prod_{i=1}^k\|f_i\|_H\right)
K_n^{k-1}(\tau_n+B_n\zeta_n)\longrightarrow0.
\tag{17}
\]

Thus this is a comparison for the whole field and all fixed moments, for arbitrary prescribed normalizations. It supplies no new original tightness, exponent or scaling limit. Whenever an original field limit exists in the compatible distribution topology, (16) preserves it. In particular it preserves an original Gaussian candidate and also preserves an original non-Gaussian candidate.

The assertion is weak/Wasserstein comparison of the full field, not total variation of exact noncompact source sums. Such real-valued sums can encode remote spin information, so a deterministic tail approximation does not justify that stronger claim. At a fixed mesh the entire field itself recovers every spin by a compact test supported around its lattice point; its total-variation distance therefore equals the full-spin distance. This is compatible with (16), whose topology assigns small norm to sufficiently remote changes.

## Exact entropy and the overlap transition

Translation invariance gives \(\mu(T_n)=m_n\rho\) exactly, regardless of the edge spacing. Therefore

\[
D_{\mathrm{KL}}(\mu\Vert Q_n)
=\log Z_n-\varepsilon_nm_n\rho.
\tag{18}
\]

Equations (11) and (15), together with
\(\psi(t)=\rho t+vt^2/2+O(t^3)\), prove (4).
The full likelihood ratio depends only on the edge-product vector. Consequently the full-spin total variation is exactly the total variation between the two edge-product marginals. Equations (8) and (9) approximate these by the product laws

\[
\nu_\rho^{\otimes m_n},
\qquad
(\nu_\rho)_{\varepsilon_n}^{\otimes m_n},
\qquad
\nu_\rho(\pm1)=(1\pm\rho)/2,
\tag{19}
\]

with an error tending to zero.

Under the first reference law the log likelihood ratio is

\[
\ell_n
=\varepsilon_n\sum_{j=1}^{m_n}(Y_j-\rho)
-m_n[\psi(\varepsilon_n)-\rho\varepsilon_n].
\tag{20}
\]

If \(v m_n\varepsilon_n^2\to\lambda>0\), the central limit theorem for the bounded independent \(Y_j\) gives
\(\ell_n\Rightarrow N(-\lambda/2,\lambda)\).
The overlap is \(E\min\{1,e^{\ell_n}\}\). This bounded continuous function permits passage to the limit, and a Gaussian integral gives \(2\overline\Phi(\sqrt\lambda/2)\). If \(\lambda=0\), the reference reverse entropy tends to zero and Pinsker's inequality gives overlap tending to one.

If \(v m_n\varepsilon_n^2\to\infty\), the reference Hellinger affinity is exactly

\[
\exp\left\{
m_n[\psi(\varepsilon_n/2)-\tfrac12\psi(\varepsilon_n)]
\right\}
=\exp\left\{-\frac{v}{8}m_n\varepsilon_n^2(1+o(1))\right\}
\longrightarrow0.
\tag{21}
\]

Overlap is at most affinity. This proves full-spin singularity in that regime and completes (5). No unbounded likelihood moment is passed through weak convergence without the explicit finite-product error control.

## Positive quadratic representation and the spectral budget

For each selected edge put

\[
X_{n,j}
=\frac{\sigma_{x_{n,j}}+\sigma_{x_{n,j}+e}}{\sqrt{2(1+\rho)}},
\qquad
C_n=\mu(X_nX_n^{\mathsf T}),\qquad
A_n=2(1+\rho)\varepsilon_n I_{m_n}.
\tag{22}
\]

Every coordinate has variance one. Equation (8) makes the off-diagonal entries \(O(\delta_n)\), so (15) and a row-sum bound give \(\|C_n-I\|_{\mathrm{op}}\to0\). The positive quadratic exponent satisfies the exact identity

\[
\frac12X_n^{\mathsf T}A_nX_n
=m_n\varepsilon_n+\varepsilon_nT_n.
\tag{23}
\]

The first term is constant and cancels from the normalized law. Thus this is a positive finite-rank quadratic perturbation built from nonnegative local sources, producing precisely the physical nearest-neighbor changes in (3).

Let \(M_n=C_n^{1/2}A_nC_n^{1/2}\). Then

\[
\begin{aligned}
\|M_n\|_{\mathrm{op}}
&=2(1+\rho)\varepsilon_n(1+o(1))\longrightarrow0,\\
\operatorname{tr}M_n
&=2(1+\rho)m_n\varepsilon_n,\\
\operatorname{tr}M_n^2
&=4(1+\rho)^2m_n\varepsilon_n^2(1+o(1)).
\end{aligned}
\tag{24}
\]

The inherited all-rank Gaussian determinant bound, after subtracting the exact first moment, has cost

\[
F_n=-\tfrac12\log\det(I-M_n)-\tfrac12\operatorname{tr}M_n
=\tfrac14\operatorname{tr}M_n^2(1+o(1)).
\tag{25}
\]

For this actual family its relation to the true reverse entropy is

\[
D_{\mathrm{KL}}(\mu\Vert Q_n)
\sim \frac{1-\rho}{2(1+\rho)}\,F_n.
\tag{26}
\]

Thus the square-sum budget has the correct order here, while the trace is only a first-order normalization contribution. The constant in (26) is specific to this displayed quadratic representation; adding a diagonal constant to an Ising quadratic energy does not change its law but can change a Gaussian comparison budget.

For the simple choice \(m_n=n\), \(\varepsilon_n=n^{-\alpha}\), one obtains:

| Range | Operator norm | Reverse entropy | Full-spin overlap |
| --- | --- | --- | --- |
| \(1/2<\alpha<1\) | tends to zero | tends to zero | tends to one |
| \(\alpha=1/2\) | tends to zero | tends to \(v/2\) | tends to \(2\overline\Phi(\sqrt v/2)\) |
| \(0<\alpha<1/2\) | tends to zero | diverges | tends to zero |

In every row the trace in (24) diverges, and the entire-field comparison (16)–(17) holds. Thus growing rank invalidates both an inference from raw partition divergence to singularity and an inference from full-spin singularity to a changed field law. The fixed-rank result in [magnetic-route.md](magnetic-route.md#finite-rank-gaussian-threshold-in-the-actual-ising-class) has no such gap: it assumes tightness and Gaussian convergence of its fixed-dimensional source vector, and its critical directions remain visible in that vector.

## Projected cost and the next magnetic obligation

For an observation \(U\), the exact induced likelihood ratio is

\[
\frac{d(Q_n)_U}{d\mu_U}(U)
=E_\mu\!\left[\left.\frac{dQ_n}{d\mu}\right|U\right].
\tag{27}
\]

For the finite observation box in this construction, (9) makes this ratio tend to one in \(L^1(\mu_{\Lambda_n})\). Both projected relative entropies can also be made to vanish. Indeed the ratio lies in \([e^{-2s_n},e^{2s_n}]\); the sum of the two entropies is at most \(4s_n\) times their total variation. Shrink \(\delta_n\) further, if necessary, so that \(s_n\zeta_n\to0\). The entropy chain rule then assigns the diverging full reverse entropy to the conditional spin law beyond the recorded observation.

The useful general source-resolvent and mixed-moment removal bounds already exist in [sparse-upward-response.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/sparse-upward-response.md) and [moment-dose-response.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/moment-dose-response.md). Their actual positive upward part and absolute downward part also retain a thermal counterterm after the physical coefficients have been combined. The present note does not claim those bounds anew. The all-rank determinant and centered trace budget are likewise inherited from [thermal-geometry.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/thermal-geometry.md).

A local growing-rank proposal aimed at original non-Gaussianity must therefore control the induced likelihood on source-relevant observations, or pay an applicable original-correlation resolvent budget. A global trace, a full-spin entropy divergence, or an accumulation of microscopic non-Gaussian tilted modes is not enough. The unresolved case remains a collectively effective local perturbation in the actual macroscopic source region, with a non-Gaussian response and a proved removal cost in the original state.

All statements above are analytical. No simulation, exact enumeration, broad re-audit or further test was needed. The new result is the actual-state construction (3)–(26), with its explicitly paid approximation and whole-field coupling. It preserves the full target's distinctions: no pure-power normalization, original field existence, original fourth-deficit floor, or Möbius covariance is proved. The construction may be made at every sufficiently small real mesh by replacing the error index \(n\) with \(\lceil a^{-1}\rceil\) and making the finite choices separately at that mesh; it still does not provide an original scaling limit.
