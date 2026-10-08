# Canonical physical junction bridge

Research date: 2026-10-08. Normalized local Perron bridge insertions have an actual canonical infinite-width limit even when the unnormalized Perron overlaps have no proved positive limit. The reason is an exact physical representation: their finite-cylinder laws are ordinary critically dominated Ising junctions. This also gives convergent ratios between the two transfer normalizations, a local formula for the canonical line pressure difference, and exact bond means next to an actual unit kink.

## Physical junction

Put \(\beta=\beta_c\). Let \(\kappa_0,\kappa_1\) be two nearest-neighbor transverse coupling fields on \(\mathbb Z^2\), with \(|\kappa_i(e)|\le\beta\), whose difference is supported on a fixed finite edge set \(E_*\). The corresponding three-dimensional plateau fields repeat the transverse field on every longitudinal slice and have common positive vertical couplings \(\beta\). Define the finite local row source

\[
\delta_e=\kappa_1(e)-\kappa_0(e),
\qquad
V(s)=\sum_{e\in E_*}\delta_e\sigma_e(s),
\qquad b=\sum_{e\in E_*}|\delta_e|.
\tag{1}
\]

Two deterministic three-dimensional junction fields will be used:

* The midpoint junction has transverse field \(\kappa_0\) at \(z<0\), \((\kappa_0+\kappa_1)/2\) at \(z=0\), and \(\kappa_1\) at \(z>0\).
* The sharp junction has transverse field \(\kappa_0\) at \(z\le0\) and \(\kappa_1\) at \(z\ge1\).

Both retain the original vertical interactions \(\beta\). All their couplings have magnitude at most \(\beta_c\), so the [signed uniqueness theorem](../work/thermodynamic-limit.md) gives canonical Gibbs states \(\mu_{\rm mid}\) and \(\mu_{\rm sh}\). Write \(\nu\) for the row-zero marginal of \(\mu_{\rm mid}\). The midpoint field is an explicit physical interpolation at the joining row; the sharp field is the actual full-strength kink when the two plateaus differ by literal bond flips.

For a finite transverse set \(W\) containing the endpoints of \(E_*\), use free transverse boundary and write

\[
\begin{gathered}
D_i(s)=\exp\!\left(\sum_{e\subset W}\kappa_i(e)\sigma_e(s)\right),
\qquad B(s,t)=\exp\!\left(\beta\sum_{a\in W}s_at_a\right),\\
T_i=D_i^{1/2}BD_i^{1/2},\qquad
S_i=B^{1/2}D_iB^{1/2}.
\end{gathered}
\tag{2}
\]

Let \(\psi_{i,W}\) and \(\chi_{i,W}\) be their respective positive Euclidean unit Perron vectors, with eigenvalue \(\Lambda_{i,W}\). Put

\[
a_{\psi,W}=\langle\psi_{0,W},\psi_{1,W}\rangle,
\quad
a_{\chi,W}=\langle\chi_{0,W},\chi_{1,W}\rangle,
\quad
p_W=\log\frac{\Lambda_{1,W}}{\Lambda_{0,W}}.
\tag{3}
\]

## Exact midpoint and sharp law

The midpoint junction's physical row-zero law in the free cylinder is exactly

\[
\boxed{\quad
\nu_W(s)=\frac{\psi_{0,W}(s)\psi_{1,W}(s)}{a_{\psi,W}}.
\quad}
\tag{4}
\]

The sharp junction's physical one-row laws, with both rows expressed in the same transverse spin coordinates, are

\[
\boxed{\quad
\mu_{{\rm sh},W}(\sigma_0\in ds)
=\frac{e^{-V(s)/2}}{\nu_W(e^{-V/2})}\nu_W(ds),
\qquad
\mu_{{\rm sh},W}(\sigma_1\in ds)
=\frac{e^{V(s)/2}}{\nu_W(e^{V/2})}\nu_W(ds).
\quad}
\tag{5}
\]

These formulas describe original physical spins. In particular, the normalized product in (4) is not being treated as a Gibbs law for the auxiliary coordinates of \(B^{1/2}\).

**Proof.** At fixed width, the limiting cavity weight of a homogeneous half-cylinder with endpoint slice spin \(s\), excluding that slice's own transverse weight, is proportional to

\[
\phi_i(s)=D_i(s)^{-1/2}\psi_{i,W}(s).
\tag{6}
\]

Indeed \(BD_i\phi_i=\Lambda_{i,W}\phi_i\), which is precisely the half-cylinder recursion. These positive vectors are obtained by ordinary finite free half-cylinder limits.

The central transverse weight in the midpoint junction is \(D_{\rm mid}=\sqrt{D_0D_1}\). Multiplying its two cavity weights gives

\[
D_{\rm mid}(s)\phi_0(s)\phi_1(s)
=\psi_{0,W}(s)\psi_{1,W}(s),
\]

proving (4) after normalization. Changing just that central row from \(D_{\rm mid}\) to \(D_0\) multiplies its weight by \(e^{-V/2}\), producing the sharp junction and the first formula in (5). Centering the same midpoint construction at row one and changing its central weight to \(D_1\) gives the second formula. \(\square\)

There is also an exact two-row formula retaining the physical interaction across the sharp join. With \(s=\sigma_0\) and \(t=\sigma_1\),

\[
\boxed{\quad
\mu_{{\rm sh},W}(s,t)
=
\frac{
\psi_{0,W}(s)D_0(s)^{1/2}B(s,t)D_1(t)^{1/2}\psi_{1,W}(t)
}{
\sqrt{\Lambda_{0,W}\Lambda_{1,W}}\,a_{\chi,W}
}.
\quad}
\tag{7}
\]

Multiplying the two cavity weights with \(D_0(s)B(s,t)D_1(t)\) gives the numerator. The normalization follows from

\[
\chi_{i,W}=\Lambda_{i,W}^{-1/2}B^{1/2}D_i^{1/2}\psi_{i,W}.
\]

For a precise fixed-window version, take integers \(\ell\le0<r\), let \(D_z=D_0\) for \(z\le0\) and \(D_z=D_1\) for \(z\ge1\), and let \(F\) be an observable of the original spins in rows \(\ell,\ldots,r\). Define the matrix insertion

\[
\begin{aligned}
\mathscr K_{\ell,r}^{F}(\xi,\eta)
={}&\sum_{s_\ell,\ldots,s_r}
B^{1/2}(\xi,s_\ell)
\left[\prod_{z=\ell}^{r}D_z(s_z)\right]
\left[\prod_{z=\ell}^{r-1}B(s_z,s_{z+1})\right]\\
&\hspace{25mm}\cdot B^{1/2}(s_r,\eta)
F(s_\ell,\ldots,s_r).
\end{aligned}
\tag{7a}
\]

In particular, \(\mathscr K_{\ell,r}^{1}=S_0^{\,1-\ell}S_1^{\,r}\). Finite transfer multiplication gives exactly

\[
\boxed{\quad
\mu_{{\rm sh},W}(F)
=
\frac{\langle\chi_{0,W},\mathscr K_{\ell,r}^{F}\chi_{1,W}\rangle}
{\Lambda_{0,W}^{\,1-\ell}\Lambda_{1,W}^{\,r}a_{\chi,W}}.
\quad}
\tag{7b}
\]

Every fixed local physical observable fits such a window by adding ignored rows. The summed variables \(s_z\) are the original physical slice spins; \(\xi,\eta\) only index the finite matrix multiplication. Thus (7b) retains the exact sharp \(S\)-product and its bulk factors. No infinite-dimensional Perron vector or Gibbs interpretation of the auxiliary square-root kernel is needed.

## Canonical limit of the bridge

Let \(W\) exhaust \(\mathbb Z^2\), not necessarily through reflection-compatible sets. The finite-cylinder midpoint and sharp fields agree with the respective full-space fields in every fixed neighborhood once the free transverse boundary is sufficiently far away. The established local-agreement comparison consequently gives, for a finite observed physical set \(A\),

\[
\operatorname{TV}\bigl(\mu_{{\rm mid},W}|_A,\mu_{\rm mid}|_A\bigr),
\quad
\operatorname{TV}\bigl(\mu_{{\rm sh},W}|_A,\mu_{\rm sh}|_A\bigr)
\le |A|m_c(r),
\tag{8}
\]

whenever the \(r\)-neighborhood of \(A\), together with its adjacent edges, is retained in \(W\times\mathbb Z\). Here \(m_c(r)=\langle\sigma_0\rangle^+_{B_r(0),\beta_c}\downarrow0\), using lattice \(\ell^1\) balls. The [Hamming-to-entropy comparison](../work/cylinder-observation-transfer.md), equation (7), also gives

\[
J\bigl(\mu_{{\rm mid},W}|_A,\mu_{\rm mid}|_A\bigr),
\quad
J\bigl(\mu_{{\rm sh},W}|_A,\mu_{\rm sh}|_A\bigr)
\le24\beta|A|m_c(r).
\tag{9}
\]

In particular, for every bounded local row observable \(F\),

\[
\boxed{\quad
\lim_{W\nearrow\mathbb Z^2}
\frac{\langle\psi_{0,W},F\psi_{1,W}\rangle}{a_{\psi,W}}
=\nu(F).
\quad}
\tag{10}
\]

The analogous normalized physical insertion in (7), and every fixed-window sharp \(S\)-product insertion described after it, converges to \(\mu_{\rm sh}(F)\). There is no reciprocal-affinity factor in (8)–(9), because the normalized expressions have already been identified with actual physical Gibbs laws. These estimates also permit growing observed sets whenever \(|A_W|m_c(r_W)\to0\).

Passing the finite local tilts in (5) through this limit gives the canonical one-row identities

\[
\mu_{\rm sh}(F(\sigma_0))
=\frac{\nu(Fe^{-V/2})}{\nu(e^{-V/2})},
\qquad
\mu_{\rm sh}(F(\sigma_1))
=\frac{\nu(Fe^{V/2})}{\nu(e^{V/2})}.
\tag{11}
\]

The earlier [mixed-slab theorem](../work/mixed-slab-entropy.md) supplies a finite-source midpoint identity. Here the plateau fields extend to opposite infinite half-cylinders, and (8) identifies the infinite-width limits of their normalized Perron insertions with explicit canonical junction states.

## Local limit of the normalization ratio

The exact unequal-pressure bridge from [cylinder-local-affinity.md](cylinder-local-affinity.md) reads

\[
a_{\chi,W}
=e^{-p_W/2}\langle\psi_{0,W},e^{V/2}\psi_{1,W}\rangle
=e^{p_W/2}\langle\psi_{0,W},e^{-V/2}\psi_{1,W}\rangle.
\tag{12}
\]

Using (4) in both forms yields

\[
\boxed{\quad
p_W=\log\frac{\nu_W(e^{V/2})}{\nu_W(e^{-V/2})},
\qquad
\frac{a_{\chi,W}}{a_{\psi,W}}
=\sqrt{\nu_W(e^{V/2})\nu_W(e^{-V/2})}.
\quad}
\tag{13}
\]

Since \(V\) has fixed finite support, these are bounded local expectations. Therefore

\[
\boxed{\quad
p_W\longrightarrow p_J:=
\log\frac{\nu(e^{V/2})}{\nu(e^{-V/2})},
\qquad
\frac{a_{\chi,W}}{a_{\psi,W}}
\longrightarrow c_J:=
\sqrt{\nu(e^{V/2})\nu(e^{-V/2})}.
\quad}
\tag{14}
\]

Both limits are independent of the free transverse exhaustion. They satisfy \(|p_J|\le b\) and

\[
1\le c_J\le\frac{\cosh(b/2)}{\cosh(p_J/2)}\le\cosh(b/2).
\tag{15}
\]

The lower bound follows by Cauchy–Schwarz applied to \(e^{V/4}\) and \(e^{-V/4}\). For the upper bound, the two positive expectations in (14) give
\(c_J\cosh(p_J/2)=\nu(\cosh(V/2))\le\cosh(b/2)\).

There is a direct quantitative form. Let \(A_V\) be the endpoint set of \(E_*\), embedded in row zero. Under the buffer condition of (8), put \(q=|A_V|m_c(r)\). Each expectation \(\nu_W(e^{\pm V/2})\) differs from its limit by at most \(2\sinh(b/2)q\), and each is at least \(e^{-b/2}\). Hence

\[
|p_W-p_J|\le2(e^b-1)q,
\qquad
\left|\log\frac{a_{\chi,W}}{a_{\psi,W}}-\log c_J\right|
\le(e^b-1)q.
\tag{16}
\]

These conclusions do not require either overlap separately to converge to a nonzero number.

## Canonical line pressure

The limit \(p_J\) is the actual canonical pressure difference per changed row. To identify it, let \(\mu_0\) be the full-space homogeneous-in-\(z\) state with transverse field \(\kappa_0\), and define

\[
H_N=\mu_0\exp\!\left(\sum_{z=1}^NV(\sigma_z)\right).
\tag{17}
\]

Its free-cylinder counterpart \(H_{N,W}\) has pressure \(p_W\) by the exact \(S_1\) segment identity. The [periodic packet endpoint bound](../work/periodic-shape-cost.md), equation (13), applies with the same full-lattice comparison kernel in every free cylinder. Since the packet lies in one transverse slice, its kernel at longitudinal separation \(r\ge1\) is at most \(2b^2K_{\rm IR}^2/r^2\). Thus, uniformly in \(W\),

\[
\left|\log H_{N,W}-Np_W\right|
\le2b^2K_{\rm IR}^2(H_N^{\rm harm}+1),
\qquad H_N^{\rm harm}=\sum_{r=1}^N\frac1r.
\tag{18}
\]

At fixed \(N\), the bounded local insertion in (17) converges through free-cylinder exhaustion. Taking that limit in (18), then dividing by \(N\) and sending \(N\to\infty\), proves

\[
\boxed{\quad
\lim_{N\to\infty}\frac1N\log H_N
=p_J
=\log\frac{\nu(e^{V/2})}{\nu(e^{-V/2})}.
\quad}
\tag{19}
\]

This identifies the pressure by a finite local expectation in the canonical physical junction. The existing packet theorem supplies the finite-size estimate; no unrenormalized infinite-width overlap enters the passage.

## Actual relocation and one-bond anchor

Let \(\mu_{{\rm sh},h}\) be the sharp junction shifted vertically so that its \(\kappa_0\) rows end at \(z=h\), for an integer \(h\ge0\). The change from \(h=0\) to \(h=1\) removes \(V\) at row one. Formula (11) gives its actual canonical local normalization:

\[
\mu_{\rm sh}(e^{-V(\sigma_1)})
=\frac{\nu(e^{-V/2})}{\nu(e^{V/2})}
=e^{-p_J}.
\tag{20}
\]

The exact finite-change Gibbs identity and vertical translation covariance identify the normalized tilt with \(\mu_{{\rm sh},1}\). Iterating gives

\[
\boxed{\quad
\mu_{\rm sh}\exp\!\left[-\sum_{z=1}^hV(\sigma_z)\right]
=e^{-hp_J},
\qquad
\frac{d\mu_{{\rm sh},h}}{d\mu_{\rm sh}}
=\exp\!\left[hp_J-\sum_{z=1}^hV(\sigma_z)\right].
\quad}
\tag{21}
\]

The changed set is finite for every \(h\). This is the exact isolated-kink baseline; interaction corrections for repositioning kinks in an array are treated separately in [kink-reposition-response.md](kink-reposition-response.md).

For one changed transverse bond, write \(V=\delta X\), \(X=\sigma_e\in\{\pm1\}\), and assume \(\delta\ne0\). Put \(m_J=\nu(X)\). Formula (19) becomes

\[
\boxed{\quad
m_J=\frac{\tanh(p_J/2)}{\tanh(\delta/2)},
\qquad
c_J=\frac{\cosh(\delta/2)}{\cosh(p_J/2)}.
\quad}
\tag{22}
\]

The sharp adjacent-row means are obtained from (11):

\[
\mu_{\rm sh}(X_0)
=\frac{m_J-\tanh(\delta/2)}{1-m_J\tanh(\delta/2)},
\qquad
\mu_{\rm sh}(X_1)
=\frac{m_J+\tanh(\delta/2)}{1+m_J\tanh(\delta/2)}.
\tag{23}
\]

For the actual unit translation of the straight twist, orient the changed bond so that \(\kappa_0(e)=-\beta\), \(\kappa_1(e)=+\beta\). Then \(\delta=2\beta\), and the established [straight-line pressure identity](../work/softened-pressure-regularity.md), equation (4) and its endpoint symmetry, gives \(p_J=0\). Consequently

\[
\boxed{\quad
\nu(\sigma_e)=0,
\qquad
\mu_{\rm sh}(\sigma_{e,0})=-\tanh\beta,
\qquad
\mu_{\rm sh}(\sigma_{e,1})=+\tanh\beta,
\qquad
c_J=\cosh\beta.
\quad}
\tag{24}
\]

Every finite vertical relocation of this isolated physical kink has partition ratio exactly one by (21). Reversing the orientation exchanges the two adjacent-row signs. The two-row and larger-window laws remain those of the sharp physical junction, not a substituted softened kink.

## Scope

The conclusions concern canonical fixed-lattice junction Gibbs states, normalized original-spin bridge insertions, and local conversion factors between finite-cylinder transfer normalizations. The finite change set \(E_*\) is essential for the local limits in (14) and the relocation identity in (21).

The normalized product law in (4) has a canonical local limit even if the affinities themselves vanish. This does not identify that limit with a normalized Hellinger product of two entire infinite-plane measures when their affinity is zero, assert positive infinite-width Perron overlap, or construct infinite-width transfer vectors. Sharp physical products always use the common vertical interactions and the original spin variables.

## Review

The complete actual file, including the physical-window insertion (7a)–(7b), passed the [independent junction review](canonical-junction-bridge-review.md) and the research lead's full source and input check. The audits verified the cavity factors, exact sharp transfer order, canonical width passage, quantitative conversion factors, packet-pressure identification, and the signs in the relocation and one-bond identities. No mathematical correction was required.
