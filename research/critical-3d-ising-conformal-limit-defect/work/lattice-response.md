# Finite-lattice twist and separated deformation response

Status: the finite-graph statements below are proved directly. The continuum displacement interpretation in the final section is a research target, not an input. The graph, topology, insertion convention, and deformation supports are part of every statement.

## Model

Let \(G=(V,E)\) be a finite graph with free boundary, \(K_e\geq0\), and \(\eta_e\in\{-1,1\}\). Set

\[
Z_\eta(K)=\sum_{\sigma\in\{-1,1\}^V}
\exp\!\left(\sum_{e=uv}K_e\eta_e\sigma_u\sigma_v\right),
\qquad \sigma_e=\sigma_u\sigma_v.
\]

The measure is a positive probability measure even when couplings have negative signs. “Signed coupling” does not mean a signed Gibbs measure. On a cubic free box, the critical model has \(K_e=\beta_c\). For a dual plaquette surface \(\Sigma\), take \(\eta_e=-1\) exactly when \(e\) crosses \(\Sigma\), counting intersections modulo two. All surfaces and lines below are chains with coefficients in \(\mathbb Z_2\).

The original finite-box expression is

\[
D_\Sigma=\exp\!\left(-2\sum_{e\in E_\Sigma}K_e\sigma_e\right),
\qquad
Z_\eta/Z_+=\langle D_\Sigma\rangle_+,
\qquad
\langle O\rangle_\eta=
\frac{\langle O D_\Sigma\rangle_+}{\langle D_\Sigma\rangle_+}.
\]

This identity by itself supplies no continuum renormalization.

## Gauge theorem

For \(g:V\to\{-1,1\}\), define \(\eta^g_{uv}=g_u\eta_{uv}g_v\). Then

\[
Z_{\eta^g}=Z_\eta,
\qquad
\langle O(\sigma)\rangle_{\eta^g}
=\langle O(g\sigma)\rangle_\eta.
\tag{1}
\]

In particular, for a multiset of spin insertion vertices \(X\),

\[
\langle \prod_{x\in X}\sigma_x\rangle_{\eta^g}
=\left(\prod_{x\in X}g_x\right)
\langle \prod_{x\in X}\sigma_x\rangle_\eta.
\tag{2}
\]

**Proof.** Substitute \(\sigma_x=g_x\tau_x\) in the finite sum. The transformation is a bijection, and each interaction becomes \(K_e\eta_e\tau_u\tau_v\). This proves both identities. With fixed boundary spins \(b\), the same substitution transforms the boundary value to \(gb\); it preserves a prescribed boundary condition only when its boundary action does so. The present unit uses free boundary, for which no such restriction is needed.

Two sign assignments are gauge equivalent if and only if they have identical holonomy around every graph cycle:

\[
\prod_{e\in C}\eta_e=\prod_{e\in C}\eta'_e
\quad\text{for every cycle }C.
\tag{3}
\]

Necessity follows because every vertex gauge factor occurs twice on a cycle. For sufficiency, write \(\rho_e=\eta'_e\eta_e\), choose one root in each component, and define \(g_x\) as the product of \(\rho\) along a root-to-\(x\) path. Condition (3) makes this path independent; it gives \(\rho_{uv}=g_ug_v\).

For a cubical box with its full contractible cell complex, equal plaquette fluxes \(\prod_{e\in\partial p}\eta_e\) suffice, because the plaquette boundaries generate the cycle space. Thus two surface representatives with the same complete dual boundary line describe the same partition function. In a domain with a hole or with periodic topology, equal local fluxes alone do not suffice: noncontractible cycle holonomies must also agree. If surfaces meet the finite boundary, their boundary data must be compared as well; equality of only the visible interior line is insufficient.

The spin correlator is covariant, rather than invariant, under a sheet change. The sign in (2) tracks the branch convention. Equivalently, attaching a primal path \(\gamma:x\to y\) makes

\[
\left(\prod_{e\in\gamma}\eta_e\right)
\langle\sigma_x\sigma_y\rangle_\eta
\]

gauge invariant, although changing \(\gamma\) can still detect holonomy. There is no sheet-independent unadorned charged insertion without a convention.

## Actual local deformation

If \(e\) is a primal bond, let \(p_e^*\) be the crossing dual plaquette. Flipping \(\eta_e\) replaces

\[
\Sigma\longmapsto\Sigma\mathbin\triangle p_e^*,
\qquad
L\longmapsto L\mathbin\triangle\partial p_e^*.
\tag{4}
\]

This changes the plaquette flux and is generally a physical line modification. When the original line shares a suitable arc with \(\partial p_e^*\), it moves that arc; when it is disjoint, it inserts a small additional loop. A move must therefore be classified geometrically before it is called a shape deformation. A pure sheet gauge change has no change of line or holonomy and gives zero change of \(\log Z\).

For an edge set \(A\), write \(\eta^A_e=(-1)^{1_A(e)}\eta_e\), and put

\[
H_A(\sigma)=-2\sum_{e\in A}K_e\eta_e\sigma_e,
\qquad W_A=e^{H_A},\qquad
\kappa_A=\sum_{e\in A}K_e.
\]

The exact first difference and observable response are

\[
\log Z_{\eta^A}-\log Z_\eta=\log\langle W_A\rangle_\eta,
\tag{5}
\]

\[
\langle O\rangle_{\eta^A}-\langle O\rangle_\eta
=\frac{\operatorname{Cov}_\eta(O,W_A)}{\langle W_A\rangle_\eta}.
\tag{6}
\]

Both hold for arbitrary finite \(A\), including moves that change topology.

## Separated mixed response

Let \(A\cap B=\varnothing\). Define the mixed logarithmic response

\[
\mathcal M_\eta(A,B)
=\log\frac{Z_{\eta^{A\cup B}}Z_\eta}
{Z_{\eta^A}Z_{\eta^B}}.
\tag{7}
\]

It is a ratio of four genuine positive partition functions. The identities

\[
\mathcal M_\eta(A,B)
=\log\frac{\langle W_AW_B\rangle_\eta}
{\langle W_A\rangle_\eta\langle W_B\rangle_\eta}
=\log\left(1+
\frac{\operatorname{Cov}_\eta(W_A,W_B)}
{\langle W_A\rangle_\eta\langle W_B\rangle_\eta}
\right)
\tag{8}
\]

show that it is a connected response, with no small-perturbation assumption. To obtain the derivative representation, interpolate the real couplings by

\[
J_e(s,t)=K_e\eta_e
\bigl(1-2s1_A(e)-2t1_B(e)\bigr),
\quad (s,t)\in[0,1]^2.
\]

Then

\[
\mathcal M_\eta(A,B)
=\int_0^1\!\int_0^1
\operatorname{Cov}_{J(s,t)}(H_A,H_B)\,ds\,dt.
\tag{9}
\]

**Proof.** Differentiating the finite sum gives \(\partial_s\log Z=\langle H_A\rangle\) and \(\partial_s\partial_t\log Z=\operatorname{Cov}(H_A,H_B)\). Integrate over the unit square. Since the supports are disjoint, all interpolation magnitudes obey \(|J_e(s,t)|\leq K_e\), and its four corners are the four intended sign-flipped models.

For intersecting flip sets, the endpoint of this additive interpolation is wrong on the intersection: two literal sign flips restore the original coupling, while adding their two changes gives \(-3K_e\eta_e\). Formula (9) must not be used for that operation without an amended interpolation.

For distinct individual bonds \(e,f\), writing \(\xi_e=\eta_e\sigma_e\), \(u_e=\tanh(2K_e)\), gives the exact specialization

\[
\mathcal M_\eta(e,f)
=\log\left[
1+\frac{u_eu_f\operatorname{Cov}_\eta(\xi_e,\xi_f)}
{(1-u_e\langle\xi_e\rangle_\eta)
(1-u_f\langle\xi_f\rangle_\eta)}
\right].
\tag{10}
\]

Here the displayed denominator is a product, and each factor is positive because \(u_e<1\) at finite coupling. Equation (10) follows by writing \(W_e=\cosh(2K_e)(1-u_e\xi_e)\).

The free-energy convention \(F=-\log Z\) reverses the sign of every mixed difference above.

## Uniform finite-deformation bound

Without ferromagnetism, a thermodynamic limit, or any spatial decay assumption,

\[
|\mathcal M_\eta(A,B)|
\leq
2\log\frac{\cosh(\kappa_A+\kappa_B)}
{\cosh(\kappa_A-\kappa_B)}
\leq\min\{4\kappa_A\kappa_B,4\kappa_A,4\kappa_B\}.
\tag{11}
\]

This controls every fixed-size local move uniformly in box volume, defect geometry, and coupling signs. It gives no decay with separation and need not remain bounded when the number of flipped bonds diverges.

**Proof of the first inequality.** The following elementary fact applies to any probability space. If \(\operatorname{osc}U\leq2a\) and \(\operatorname{osc}V\leq2b\), then

\[
\left|\log\frac{\mathbb E e^{U+V}}
{\mathbb E e^U\mathbb E e^V}\right|
\leq2\log\frac{\cosh((a+b)/2)}{\cosh((a-b)/2)}.
\tag{12}
\]

Constants in \(U,V\) cancel. Thus take \(X=e^U\in[1,r]\), \(Y=e^V\in[1,s]\), where \(r=e^{2a}\), \(s=e^{2b}\). Independently round \(X,Y\), conditionally on their original values, to their respective endpoints with the same conditional means. This preserves \(\mathbb EX\), \(\mathbb EY\), and \(\mathbb EXY\). The problem reduces to a four-point distribution. For fixed high-endpoint marginals \(p,q\), the numerator is increasing in the joint high-endpoint probability, whose extreme values are \(\min(p,q)\) and \(\max(0,p+q-1)\). For the upper extreme, varying the larger marginal down to the smaller increases the ratio; optimizing along \(p=q\) gives \(p=(1+\sqrt{rs})^{-1}\). For the lower extreme, increasing the marginals until \(p+q=1\), or decreasing them to that boundary from the other side, decreases the ratio; the optimizer is \(p=\sqrt{s}/(\sqrt r+\sqrt s)\). Consequently

\[
\frac{(\sqrt r+\sqrt s)^2}{(1+\sqrt{rs})^2}
\leq\frac{\mathbb EXY}{\mathbb EX\mathbb EY}
\leq\frac{(1+\sqrt{rs})^2}{(\sqrt r+\sqrt s)^2}.
\]

These extremizers also show that (12) is sharp given only the two ranges. In the Ising application, \(\operatorname{osc}H_A\leq4\kappa_A\), so take \(a=2\kappa_A\), \(b=2\kappa_B\). The product bound in (11) also follows directly from (9) and \(|\operatorname{Cov}(H_A,H_B)|\leq4\kappa_A\kappa_B\). The two linear bounds follow from the range of one log moment under two different probability measures.

## Local subtraction theorem

Suppose the four lines \(L_{st}\), \(s,t\in\{0,1\}\), differ by independent shape modifications in disjoint regions \(U_A,U_B\). Let a proposed additive renormalization of \(\log Z\) be

\[
C_a(L)=\sum_z c_{a,z}\bigl(L\cap N_z\bigr),
\tag{13}
\]

where no neighborhood \(N_z\) meets both modification regions. The coefficients may diverge with lattice spacing, and the local function may depend on orientations, corners, or any other local geometric data. Then

\[
C_a(L_{11})+C_a(L_{00})
-C_a(L_{10})-C_a(L_{01})=0.
\tag{14}
\]

**Proof.** Each summand depends on at most one of \(s,t\), so its mixed difference vanishes separately.

Thus (7) is exactly unchanged by any additive ultraviolet subtraction of the stated local form. Perimeter, local corner, and finite-range bending terms fall within this class. The same argument applies to local continuum integrals for disjoint deformation supports. If every neighborhood has radius at most \(\rho_a\), it suffices that \(\operatorname{dist}(U_A,U_B)>2\rho_a\).

The theorem does not cancel a bilocal finite renormalization coupling \(U_A\) to \(U_B\), a global topology-dependent term that changes under the chosen moves, or an unspecified subtraction merely called “local.” The renormalization class must be stated. It also does not prove that (7) converges, is nonzero, or is independent of the microscopic line approximation.

## Positivity scope

Positive Gibbs weights justify Cauchy–Schwarz, variance positivity, the positive-semidefinite Hessian of \(\log Z\) as a function of all real couplings, and (11). They do not imply that different energy responses have positive covariance. The frustrated square calculation in [FK domination](fk-domination.md) supplies an explicit negative covariance and a negative mixed deformation response. Ordinary spin FKG already fails for a single negative edge: \(\operatorname{Cov}(\sigma_u,\sigma_v)=-\tanh K\).

Ordinary reflection positivity also does not follow from positive Gibbs weights. With reflection exchanging the endpoints of that negative edge and \(F=\sigma_u\), one has \(\langle F\theta F\rangle=-\tanh K<0\). A particular twist geometry may admit a reflection combined with a gauge transformation and a valid positivity theorem; that is an additional construction with its own reflection action. No such theorem is assumed here.

## Thermodynamic statement for a fixed finite defect

Let free boxes exhaust \(\mathbb Z^3\), and let their ordinary ferromagnetic measures converge to the prescribed \(\mu_{\beta_c}^{\mathrm f}\). If the flipped sheet and all deformation sets are fixed finite bond sets, then every bounded cylinder observable in the twisted model has the limit

\[
\langle O\rangle_\eta
=\frac{\mu_{\beta_c}^{\mathrm f}(OD_\Sigma)}
{\mu_{\beta_c}^{\mathrm f}(D_\Sigma)}.
\tag{15}
\]

Indeed, numerator and denominator are cylinder expectations, and the denominator is at least \(e^{-2\kappa_\Sigma}>0\). All four ratios in (7), the first difference (5), and the gauge identities pass to this limit. This establishes the finite-loop and finite-deformation objects in precisely the state's free-box prescription. It is not a limit for a line whose physical size is fixed while its lattice diameter diverges.

The separate [thermodynamic-limit argument](thermodynamic-limit.md) proves more: every deterministic nearest-neighbor signed background, and every weakening with \(|J_e|\leq\beta_c\), has a unique Gibbs state. Its local deformation ratio is the limit of the finite-box ratio even when the background sheet is infinite. Thus (7)–(9) have an unambiguous infinite-volume meaning for fixed finite \(A,B\). For (9), finite-volume local convergence holds at each \((s,t)\), and the uniform integrable bound \(4\kappa_A\kappa_B\) passes the identity to the limit by dominated convergence.

## Critical separated-response estimate

Let \(K_e\leq\beta_c\), and put

\[
m_c(r)=\langle\sigma_0\rangle^+_{B_r(0),\beta_c},
\]

where \(B_r\) is a lattice ball. The critical magnetization theorem gives \(m_c(r)\to0\). The comparison theorem proved in [the thermodynamic-limit note, (11)–(12)](thermodynamic-limit.md) implies, for any signed or weakened background with magnitudes at most \(\beta_c\),

\[
|\operatorname{Cov}(\eta_e\sigma_e,\eta_f\sigma_f)|
\leq4m_c(r)
\tag{16}
\]

whenever the endpoint sets of \(e,f\) have lattice distance greater than \(r\). In a finite volume \(\Lambda\), require \(U\cup\partial U\subset\Lambda\), where \(U=B_r(V(e))\) and \(\partial U\) is its exterior nearest-neighbor boundary. Its hypotheses hold throughout the interpolation in (9). Expanding the covariance there bond by bond proves the volume- and background-uniform bound

\[
\boxed{\quad
|\mathcal M_\eta(A,B)|
\leq16\kappa_A\kappa_B\,m_c(r)
\xrightarrow[r\to\infty]{}0
\quad}
\tag{17}
\]

for fixed-size moves with \(\operatorname{dist}(V(A),V(B))>r\). It also holds in the canonical infinite-volume signed state. The same bound follows with the sharper available boundary-connection probabilities before replacing them by \(2m_c(r)\) for each bond.

This is a controllable, subtraction-insensitive separated deformation estimate at the actual critical temperature: it is not just the definition of a connected response. It does not rely on FKG in the signed measure. Its ingredients are a comparison to the ferromagnetic wired boundary cluster and vanishing ferromagnetic critical magnetization, as established and sourced in the linked note. The coefficient in (17) comes from \(H_A=-2\sum_AK_e\eta_e\sigma_e\), the corresponding expression for \(H_B\), and (16).

The estimate has no power-law rate. A macroscopic lattice shape change can involve a diverging number of flipped bonds, so the factor \(\kappa_A\kappa_B\) prevents applying the displayed limit in that regime. A microscopic flip at separation \(r\) has \(\mathcal M=o(1)\); neither \(r^4\mathcal M\) nor any displacement normalization is controlled.

## Concrete continuum question

Take a smooth closed macroscopic line, a family of lattice approximations, and two smooth normal deformation fields supported in separated arcs. Form the four finite-box partition functions using corresponding lattice deformations, with a common exterior approximation, and then form (7). A useful initial target is convergence of this mixed ratio, independent of the approximation and the local subtraction (13), first at fixed deformation amplitudes and then with sufficient uniform differentiability to pass to the mixed shape derivative.

The missing input is spatially and scale-dependent control of the covariance in (9), strong enough for the diverging number of bonds required by a macroscopic deformation, together with matching of the microscopic geometric response to a continuum operator. Uniform boundedness for a fixed number of flips and unnormalized decay at large separation do not provide this control.

If a continuum defect theory and its stress-tensor Ward identity have independently been constructed, the conventional displacement relation is

\[
\partial_\mu T^{\mu i}=\delta^{(2)}(x_\perp)D^i,
\qquad
\langle D_i(z)D_j(w)\rangle
=C_D\delta_{ij}|z-w|^{-4}
\]

for a straight conformal line. Under these assumptions the mixed shape derivative for disjoint supports is the double integral of the connected displacement two-point function against the two normal deformation fields. These are continuum hypotheses, not consequences of (9). [Billó et al., §2](https://arxiv.org/html/1304.4110#S2) give the Ward identity and protected dimension; their paper tests the conformal-defect hypothesis numerically rather than constructing this lattice scaling limit.

A single elementary plaquette flip should not be declared a pure displacement insertion. It can change microscopic length and corners and mix with scalar or other defect operators. The [opposite-bulge vector construction](vector-response.md) now supplies a precise lattice reflection with its compensating gauge action and removes the scalar sector exactly. A proved operator-matching statement and control of mixing within that vector representation are still required. Even a finite, nonzero displacement coefficient would not by itself establish a non-Gaussian bulk field: free scalar theories can support twist defects.

## Verification record

The gauge/topology statement, disjoint-support condition, sharp oscillation bound, and negative-response counterexample received an independent algebraic check by a delegated reviewer on 2026-10-08. The same reviewer approved the written note, local-subtraction scope, and coefficient in (17), conditional on the separately reviewed signed-background comparison theorem; the finite-volume collar requirement was made explicit following that review. The exact finite sums and endpoint optimization above carry the argument; no Monte Carlo estimate or unproved defect-CFT input is used in the finite-graph results. [Billó et al., §3](https://arxiv.org/html/1304.4110#S3) was consulted as the original source for the surface realization; the topology and charged-insertion qualification are established explicitly here.
