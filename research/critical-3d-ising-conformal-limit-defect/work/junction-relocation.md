# Canonical junction and kink relocation

Research date: 2026-10-08. Normalized physical Perron bridge insertions have a canonical infinite-width local limit, even without a positive limit for the unnormalized overlaps. Their junction representation gives an exact isolated-kink relocation cost. Comparing other kinks with that isolated junction then controls the actual relative partition ratio uniformly in transverse width. This proves a growing-geometry limit for full-strength kinks and a summable remote interaction for a translated compact excursion.

The result concerns relative costs with the local kink transitions retained. It does not give a generic one-logarithm ribbon tension or a continuum normalization of individual kinks.

## Physical junction

Put \(\beta=\beta_c\), \(K=K_{\rm IR}\ge1\). Let two transverse coupling fields \(\kappa_0,\kappa_1\) on \(\mathbb Z^2\) satisfy \(|\kappa_i(e)|\le\beta\) and agree outside a finite edge set \(E_*\). Vertical couplings are positive and equal to \(\beta\). Write

\[
V=\sum_{e\in E_*}[\kappa_1(e)-\kappa_0(e)]\sigma_e,
\qquad
b=\sum_{e\in E_*}|\kappa_1(e)-\kappa_0(e)|.
\tag{1}
\]

The midpoint junction has field \(\kappa_0\) at \(z<0\), \((\kappa_0+\kappa_1)/2\) at \(z=0\), and \(\kappa_1\) at \(z>0\). The sharp junction has \(\kappa_0\) at \(z\le0\) and \(\kappa_1\) at \(z\ge1\). Both are actual critically dominated Ising fields, so [signed uniqueness](thermodynamic-limit.md) gives canonical states \(\mu_{\rm mid}\), \(\mu_{\rm sh}\). Let \(\nu\) be the midpoint state's row-zero marginal.

In a finite free cross-section \(W\) containing the endpoints of \(E_*\), use the [sharp transfer convention](cylinder-kink-response.md#actual-sharp-product)

\[
D_i(s)=\exp\!\left(\sum_{e\subset W}\kappa_i(e)\sigma_e(s)\right),
\quad B(s,t)=\exp\!\left(\beta\sum_{a\in W}s_at_a\right),
\quad T_i=D_i^{1/2}BD_i^{1/2},
\quad S_i=B^{1/2}D_iB^{1/2}.
\]

Denote their positive unit Perron vectors by \(\psi_i,\chi_i\), their eigenvalues by \(\Lambda_i\), and put
\(a_{\psi,W}=\langle\psi_0,\psi_1\rangle\),
\(a_{\chi,W}=\langle\chi_0,\chi_1\rangle\),
\(p_W=\log(\Lambda_1/\Lambda_0)\).
The exact original-spin laws are

\[
\boxed{\quad
\nu_W(ds)=\frac{\psi_0(s)\psi_1(s)}{a_{\psi,W}}\,ds,
\qquad
\mu_{{\rm sh},W}(\sigma_0\in ds)
=\frac{e^{-V(s)/2}\nu_W(ds)}{\nu_W(e^{-V/2})},
\qquad
\mu_{{\rm sh},W}(\sigma_1\in ds)
=\frac{e^{V(s)/2}\nu_W(ds)}{\nu_W(e^{V/2})}.
\quad}
\tag{2}
\]

Here \(ds\) denotes counting measure on the finite spin space. The half-cylinder cavity vector, excluding the observed slice's transverse weight, is \(\phi_i=D_i^{-1/2}\psi_i\): it solves \(BD_i\phi_i=\Lambda_i\phi_i\). Thus the midpoint weight \(\sqrt{D_0D_1}\phi_0\phi_1\) equals \(\psi_0\psi_1\). Changing the joining row to either full plateau field gives the two tilts in (2).

The sharp two-row law retains exactly one original vertical factor:

\[
\mu_{{\rm sh},W}(s,t)
=\frac{\psi_0(s)D_0(s)^{1/2}B(s,t)D_1(t)^{1/2}\psi_1(t)}
{\sqrt{\Lambda_0\Lambda_1}\,a_{\chi,W}}.
\tag{3}
\]

The correspondence \(\chi_i=\Lambda_i^{-1/2}B^{1/2}D_i^{1/2}\psi_i\) verifies its normalization. More generally, an original-spin observable \(F\) in rows \(\ell,\ldots,r\), with \(\ell\le0<r\), has an exact matrix insertion \(\mathscr K_{\ell,r}^F\) obtained by retaining \(F\) inside the physical path sum. Its insertion-free kernel is \(S_0^{1-\ell}S_1^r\), and

\[
\mu_{{\rm sh},W}(F)
=\frac{\langle\chi_0,\mathscr K_{\ell,r}^F\chi_1\rangle}
{\Lambda_0^{1-\ell}\Lambda_1^r a_{\chi,W}}.
\tag{4}
\]

The [complete path sum](../msg/canonical-junction-bridge.md#exact-midpoint-and-sharp-law), equations (7a)–(7b), specifies this insertion without assigning physical meaning to the auxiliary square-root coordinates.

## Canonical bridge limit

For a finite observed physical set \(A\), assume its radius-\(r\) neighborhood and every adjacent edge are retained in \(W\times\mathbb Z\). The [local-agreement coupling and entropy bound](cylinder-observation-transfer.md#finite-energy-converts-transport-to-entropy) give, for either junction,

\[
\operatorname{TV}(\mu_{j,W}|_A,\mu_j|_A)
\le |A|m_c(r),
\qquad
J(\mu_{j,W}|_A,\mu_j|_A)
\le24\beta|A|m_c(r),
\quad j\in\{{\rm mid},{\rm sh}\},
\tag{5}
\]

where \(J\) is the sum of the two directed relative entropies and
\(m_c(r)=\langle\sigma_0\rangle^+_{B_r(0),\beta_c}\downarrow0\), using lattice \(\ell^1\) balls. Consequently

\[
\lim_{W\nearrow\mathbb Z^2}
\frac{\langle\psi_0,F\psi_1\rangle}{a_{\psi,W}}
=\nu(F)
\tag{6}
\]

for every bounded local row observable. The normalized sharp insertions (3)–(4) converge to \(\mu_{\rm sh}(F)\). Growing observations are also allowed when \(|A_W|m_c(r_W)\to0\). There is no reciprocal-affinity error: these normalized expressions have already been identified as physical Gibbs expectations.

The exact unequal-pressure bridge implies

\[
\boxed{\quad
p_W=\log\frac{\nu_W(e^{V/2})}{\nu_W(e^{-V/2})},
\qquad
\frac{a_{\chi,W}}{a_{\psi,W}}
=\sqrt{\nu_W(e^{V/2})\nu_W(e^{-V/2})}.
\quad}
\tag{7}
\]

Both have canonical limits \(p,c\), obtained by replacing \(\nu_W\) with \(\nu\). They obey \(|p|\le b\) and
\(1\le c\le\cosh(b/2)/\cosh(p/2)\).
If \(A_V\) is the endpoint set of \(E_*\), the same buffer condition gives

\[
|p_W-p|\le2(e^b-1)|A_V|m_c(r),
\qquad
\left|\log\frac{a_{\chi,W}}{a_{\psi,W}}-\log c\right|
\le(e^b-1)|A_V|m_c(r).
\tag{8}
\]

Indeed each exponential has oscillation at most \(2\sinh(b/2)\) and expectation at least \(e^{-b/2}\); applying (5) and taking logarithms proves (8).

The limit \(p\) is the canonical pressure difference per changed row. For the stationary plateau-zero state, set \(H_N=\mu_0\exp(\sum_{z=1}^NV_z)\). The [periodic packet theorem](periodic-shape-cost.md#pressure-and-its-finite-size-error) applies uniformly in every free cylinder, with row kernel at most \(2b^2K^2/n^2\). Hence

\[
\left|\log H_{N,W}-Np_W\right|
\le2b^2K^2\left(\sum_{n=1}^N\frac1n+1\right).
\tag{9}
\]

First take the transverse limit at fixed \(N\), then divide by \(N\) and take \(N\to\infty\). This proves \(p=\lim N^{-1}\log H_N\). Neither overlap separately needs to have a nonzero limit.

## Exact isolated relocation

Moving the sharp interface from after row zero to after row \(h\ge0\) removes \(V\) on rows \(1,\ldots,h\). The sharp row-one law in (2) gives the one-row normalization \(e^{-p}\). Finite-tilt composition and canonical uniqueness therefore yield

\[
\boxed{\quad
\mu_{\rm sh}\exp\!\left(-\sum_{z=1}^hV_z\right)=e^{-hp},
\qquad
\frac{d\mu_{{\rm sh},h}}{d\mu_{\rm sh}}
=\exp\!\left(hp-\sum_{z=1}^hV_z\right).
\quad}
\tag{10}
\]

The finite-cylinder version uses \(p_W\). Negative shifts follow by reversing the replacement. This is a partition-ratio identity, not a claim that the two junction measures are close.

For one changed bond \(V=\delta X\), with \(\delta\ne0\), the midpoint mean is
\(\nu(X)=\tanh(p/2)/\tanh(\delta/2)\).
At the oriented straight unit shift, \(\delta=2\beta\) and the established translation pressure is \(p=0\). Thus

\[
\nu(X)=0,\qquad
\mu_{\rm sh}(X_0)=-\tanh\beta,\qquad
\mu_{\rm sh}(X_1)=+\tanh\beta,\qquad
c=\cosh\beta.
\tag{11}
\]

Every finite isolated relocation then has partition ratio one. The means in (11) belong to the sharp junction's adjacent rows.

The [junction response theorem](junction-ward-response.md) uses this exact relocation density to obtain a positive junction susceptibility, optimal transport for the entire energy column, and a convergent formula for the stationary energy covariance. That formula retains a half-diagonal third-response term; it does not identify the native vector's spectral tail.

## Interacting relocation

Fix a finite palette of transverse fields of magnitude at most \(\beta\), agreeing outside \(E_*\), with the same positive vertical coupling \(\beta\), and put
\(B_*=\max_{a,b}\sum_{e\in E_*}|\kappa^a(e)-\kappa^b(e)|\).
Choose an actual field word \(\kappa^0,\ldots,\kappa^m\) with cuts \(t_1<\cdots<t_m\): field \(\kappa^i\) occupies \(t_i<z\le t_{i+1}\), where \(t_0=-\infty\), \(t_{m+1}=+\infty\). Call the resulting coupling field \(\kappa_{\mathbf t}\). Let \(b_j\) be the total coupling change at kink \(j\), and let \(\ell_{a,W}=\log\Lambda_{a,W}\).

For a second ordered cut vector \(t'_j=t_j+h_j\), the actual finite insertion ratio is

\[
\mathcal R_W
=\mu_{\kappa_{\mathbf t},W}
\exp\!\left[\sum_{z,e}
(\kappa_{\mathbf t'}(e,z)-\kappa_{\mathbf t}(e,z))\sigma_{e,z}\right].
\]

Define

\[
g_i=\min\{t_{i+1}-t_i,t'_{i+1}-t'_i\}\quad(1\le i<m),
\quad g_0=g_m=\infty,
\qquad
\Pi_W=\sum_{j=1}^m h_j(\ell_{j-1,W}-\ell_{j,W}).
\]

Then

\[
\boxed{\quad
|\log\mathcal R_W-\Pi_W|
\le\mathcal E:=
2K^2B_*\sum_{j=1}^m b_j|h_j|
\left(g_{j-1}^{-1}+g_j^{-1}\right).
\quad}
\tag{12}
\]

The bound is uniform in free transverse width and holds in full space with canonical plateau pressure differences. All actual slice sign fields are retained. A closed excursion requires \(\kappa^m=\kappa^0\); returning only to the same marked line position does not remove a possible closed dual chain.

To prove (12), first move one kink by \(h>0\), with initial adjacent gaps \(L,R\). The isolated ratio is exactly \(\exp[h(\ell_{j-1,W}-\ell_{j,W})]\), because the Perron overlap cancels between \(\langle\chi_{j-1},S_{j-1}^h\chi_j\rangle\) and \(\langle\chi_{j-1},S_j^h\chi_j\rangle\). The actual background differs from that isolated junction only beyond the two adjacent plateaus. Interpolate these remote row couplings and the changed finite slab independently. Their supports are disjoint and all couplings stay admissible. The signed energy comparison bounds the mixed row response by \(2K^2b_jB_*/|z-w|^2\).

Summing the two remote half-lines and the \(|h|\) source rows gives the sharper error

\[
2K^2b_jB_*\left|
\log(1+h/L)-\log(1-h/R)
\right|,
\qquad -L<h<R.
\tag{13}
\]

For example, \(\sum_{n\ge d}n^{-2}\le(d-1/2)^{-1}\), and integration of the subsequent midpoint reciprocal sum gives the logarithms. The [complete proof](../msg/kink-reposition-response.md#remote-response-and-the-logarithmic-gap-factor) includes negative \(h\) and the finite-volume passage. Perform rightward moves in decreasing index order, then leftward moves in increasing order. Every intermediate gap is at least its corresponding \(g_i\), so each logarithmic gap change is bounded by \(|h_j|(g_{j-1}^{-1}+g_j^{-1})\). Finite-tilt composition now proves (12).

The pressure differences have canonical limits \(\pi_a-\pi_b\) by (9). A fixed relocation is a finite source, so local convergence passes (12) to full space. For actual translates of one straight axis line, these canonical pressure differences vanish, including finite transverse gauge changes. Thus (12) directly bounds the unsubtracted physical ratio in that geometry.

## Growing geometry

For any sequence with fixed palette and \(\mathcal E_R\to0\), the pressure-subtracted ratio tends to one uniformly in free transverse width and in the full-space canonical state. A concrete closed word has \(2R\) alternating full-strength unit kinks at \(t_j=jR^2\), moved by arbitrary \(|h_j|\le1\). For \(R\ge2\), \(b_j=B_*=2\beta\), and

\[
\left|\log\mathcal R_\infty\right|
\le\frac{32\beta^2K^2R}{R^2-2}\longrightarrow0.
\tag{14}
\]

There is an explicit simultaneous free-width criterion. If the endpoints \(A_*\) of \(E_*\) have a retained radius-\(r_W\) buffer, (8) bounds each palette pressure mismatch by \(C_*m_c(r_W)\), with \(C_*=2(e^{B_*}-1)|A_*|\). Therefore

\[
\boxed{\quad
|\log\mathcal R_W-\Pi_\infty|
\le\mathcal E_R+C_*m_c(r_W)\sum_j|h_j|,
\qquad
\Pi_\infty=\sum_jh_j(\pi_{j-1}-\pi_j).
\quad}
\tag{15}
\]

For (14), any free transverse exhaustion with \(R m_c(r_W)\to0\) gives an uncorrected physical ratio tending to one. One sufficient buffer is \(r_W\ge\min\{r\ge R:m_c(r)\le R^{-2}\}\), finite by critical uniqueness. In the [reflection-compatible straight unit-shift cylinders](../msg/cylinder-perron-affinity.md), the two eigenvalues agree exactly, so no additional buffer condition is needed to remove \(\Pi_W\). For unrestricted free transverse growth, (12) keeps the finite-cylinder pressure term explicit.

The [strict junction contraction](strict-junction-contraction.md) gives a uniform positive excess cost per maximal shifted run after its actual plateau pressure is subtracted. The [dense-kink pressure theorem](dense-kink-pressure.md) applies this to arbitrary binary kink density and records the resulting raw microscopic-zigzag obstruction. Its periodic response section also controls the signed sum of unit shape-pressure increments and the inverse-square duty-cycle response of a balanced binary word.

## Compact excursion and infinite array

Use two palette fields with row change \(V_z\) and norm \(b\). Let \(I\) be an interval of \(N\) rows, \(I_h=I+h\), and \(D=I\triangle I_h\), so \(|D|=2\min\{N,|h|\}\). The external field \(\kappa^J\) uses \(\kappa^1\) on a set \(J\) disjoint from \(I\cup I_h\), and \(\kappa^0\) elsewhere. In that canonical background define the finite probe insertion

\[
H_I(J)=\mu_{\kappa^J}\exp\!\left(\sum_{z\in I}V_z\right),
\qquad
\mathcal M_I(h;J)=H_{I_h}(J)/H_I(J).
\]

The source moving the existing excursion is \(+V\) on \(I_h\setminus I\) and \(-V\) on \(I\setminus I_h\). Without \(J\), its ratio is exactly one by longitudinal translation invariance. Applying the same signed mixed comparison gives

\[
\boxed{\quad
|\log\mathcal M_I(h;J)|
\le2K^2b^2\sum_{p\in D}\sum_{q\in J}|p-q|^{-2}.
\quad}
\tag{16}
\]

For finite \(J\) at row separation at least \(g+1\) from \(I\cup I_h\), this is at most
\(4K^2b^2\min\{N,|h|\}|J|/(g+1)^2\).
The sum in (16) is finite even for infinite \(J\). Moreover, replacing \(J\) by \(J_0\subset J\) changes the logarithm by at most the same sum restricted to \(J\setminus J_0\). Canonical local convergence identifies this summable exhaustion limit with the actual infinite-background probe response.

For the positive-density array \(J=\bigcup_{j\ne0}(I+jM)\), with \(M\ge2(N+|h|)\), each remote interval has distance at least \(M|j|/2\). Consequently

\[
|\log\mathcal M_I(h;J)|
\le\frac{64K^2b^2N\min\{N,|h|\}}{M^2},
\tag{17}
\]

and retaining only \(0<|j|\le r\) changes it by at most
\(32K^2b^2N\min\{N,|h|\}/(M^2r)\).
These estimates hold uniformly in every free transverse cylinder and in full space. The finite-source definition and the uniform remote tail permit interchange of the two exhaustions. For a unit-shifted axis line, these are actual compact full-strength excursions in an infinite periodically meandering sign field.

The inverse-square estimate concerns translating a bounded excursion. It does not give a summable force for an increasingly long or wide isolated ribbon. The canonical normalized bridge law likewise does not assert positive infinite-plane affinity or construct an infinite-dimensional Perron vector.

## Source and review

The [junction source](../msg/canonical-junction-bridge.md) supplies the exact physical window, pressure conversion, and relocation density; its [independent review](../msg/canonical-junction-bridge-review.md) passed all equations. The [relocation source](../msg/kink-reposition-response.md) gives the complete gap summation, legal move order, growing-width criterion, and infinite-array passage; its [independent review](../msg/kink-reposition-response-review.md) also passed every equation. A separate [actual-file review](../msg/junction-relocation-review.md) passed all seventeen equations of this canonical consolidation, including the pressure bridge and both infinite-array limits. This consolidation introduces no additional claim.
