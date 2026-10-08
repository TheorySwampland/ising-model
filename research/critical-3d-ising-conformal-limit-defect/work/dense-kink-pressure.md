# Dense kink cost and periodic force

Research date: 2026-10-08. A full transverse bond flip has a uniform positive interface cost in an actual binary row word, including one-row spacing, after the two plateau pressures are retained. For the canonical straight unit shift, the plateau pressure difference is zero. This yields a positive cost per compact excursion and a microscopic zigzag whose support approaches a straight line while its bare ratio vanishes exponentially.

A separate finite-difference argument controls the signed sum of periodic unit kink-pressure increments by an inverse-square kernel. In the balanced two-position geometry, symmetry gives an inverse-square bound for one fixed-period duty-cycle change. Neither result supplies a generic one-logarithm ribbon upper bound.

## Strict transfer input

Put \(\beta=\beta_c\) and \(K=K_{\rm IR}\ge1\). Fix a transverse nearest-neighbor bond \(e\), with coupling \(-\beta\) in \(\kappa_-\) and \(+\beta\) in \(\kappa_+\). All other transverse couplings are fixed signed values of magnitude at most \(\beta\), and every vertical coupling is positive and equal to \(\beta\). Write

\[
X_z=\sigma_{e,z},\qquad
H_I=\mu_-\exp\!\left(2\beta\sum_{z\in I}X_z\right)
\tag{1}
\]

for a finite row set \(I\), in the canonical stationary \(\kappa_-\) background.

In a finite free transverse set \(W\) containing \(e\), use the exact sharp matrices

\[
S_\pm=\mathsf B_W^{1/2}D_\pm\mathsf B_W^{1/2},
\quad
A=S_-/\Lambda_{-,W},
\quad
B=S_+/\Lambda_{+,W},
\quad
p_W=\log\frac{\Lambda_{+,W}}{\Lambda_{-,W}}.
\tag{2}
\]

Here \(\mathsf B_W\) is the common positive vertical kernel. Both \(A,B\) are positive self-adjoint contractions with positive entries. Their Perron eigenvalues are normalized separately.

The [strict junction theorem](strict-junction-contraction.md) proves

\[
0\le(A+B)/2\le qI,\qquad q<1,
\tag{3}
\]

uniformly in \(W\) and the allowed signed background. One explicit constant is

\[
\begin{gathered}
t=\tanh\beta,\qquad
c_1=\frac{t^2\operatorname{sech}^4(6\beta)}{(1+t)^2},
\qquad a=\sqrt{1+2c_1},
\qquad \kappa_*=\operatorname{artanh}(t^2),\\
q=
\frac{\sinh(a(\beta+\kappa_*))}{\sinh(\beta+\kappa_*)}
\frac{\sinh(2\beta)}{\sinh(2a\beta)},
\qquad c=-\log q>0.
\end{gathered}
\tag{4}
\]

The input uses the actual one-step energy covariance and an admissible seam interpolation; it assumes neither equal endpoint pressures nor reflection symmetry. In the reflection-compatible straight unit-shift strips, it also gives the sharper \(q_{\rm sym}=\cosh\beta/\cosh(a\beta)\).

## Exact product and finite excursion

For positive contractions satisfying (3),

\[
\begin{aligned}
(BA)^*(BA)
&=AB^2A
\le ABA
\le2qA^2-A^3\\
&=q^2A-A(A-qI)^2
\le q^2I.
\end{aligned}
\]

The square is a polynomial in \(A\), so its product with \(A\) is nonnegative. Hence

\[
\boxed{\quad
\|B^mA^n\|\le q,\qquad m,n\ge1,
\quad}
\tag{5}
\]

by factoring off the contractive outer powers. No commutation or projector replacement is used.

Let \(I\) have \(r\) nonempty maximal shifted runs of lengths \(m_i\ge1\), separated by \(n_i\ge1\) unchanged rows. Let \(u\) be the unit Perron vector of \(A\). The exact physical ratio is

\[
e^{-p_W|I|}H_{I,W}
=\langle u,B^{m_r}A^{n_{r-1}}\cdots
B^{m_2}A^{n_1}B^{m_1}u\rangle.
\tag{6}
\]

Since \(Au=u\), insert one \(A\) at the right exterior. The product becomes
\((B^{m_r}A^{n_{r-1}})\cdots(B^{m_2}A^{n_1})(B^{m_1}A)\),
with exactly \(r\) blocks controlled by (5). Thus

\[
\boxed{\quad
0<e^{-p_W|I|}H_{I,W}\le q^r.
\quad}
\tag{7}
\]

The additional exterior factor changes neither the scalar nor the number of physical kinks. Adjacent shifted intervals must be merged before counting \(r\).

The [canonical junction pressure theorem](junction-relocation.md#canonical-bridge-limit) gives \(p_W\to p\), the actual pressure per row for replacing the entire straight plateau by \(\kappa_+\). At fixed finite \(I\), local convergence also gives \(H_{I,W}\to H_I\). The pointwise source bound \(H_I\ge e^{-2\beta|I|}\) then yields

\[
\boxed{\quad
c r\le-\log H_I+p|I|
\le(2\beta+p)|I|,
\qquad |p|\le2\beta.
\quad}
\tag{8}
\]

The same statement holds at each finite free width with \(p_W\). It is valid for arbitrary run lengths and every positive gap.

For the actual straight twist, take the negative bonds \(\{(x,0,z),(x,1,z)\}\), \(x\ge1\), and flip \(e_z=\{(1,0,z),(1,1,z)\}\). A shifted run moves the dual line one transverse step and retains its two endpoint connectors. Every excursion returns to the complete original sign field, with common positive vertical bonds. The established canonical translation pressure is \(p=0\). Therefore

\[
c r\le-\log H_I\le2\beta|I|.
\tag{9}
\]

In the straight unit-shift strips with \(W\) invariant under \((x,y)\mapsto(2-x,y)\), \(p_W=0\) exactly. In other free cross-sections, (7) retains the actual pressure term.

## Dense periodic pressure

Take a nonconstant cyclic binary word of period \(T\), with \(r\) shifted runs of lengths \(m_i\ge1\) and \(r\) unchanged runs of lengths \(n_i\ge1\). Put \(M=\sum_i m_i\), so \(\sum_i(m_i+n_i)=T\). Cut the period in an unchanged run. The normalized period product is, in one longitudinal orientation,

\[
\mathcal P_W=(B^{m_r}A^{n_r})\cdots(B^{m_1}A^{n_1}).
\]

It has positive entries, and its actual per-period pressure relative to the stationary \(\kappa_-\) cylinder is

\[
p_{T,W}=M p_W+\log\rho(\mathcal P_W),
\qquad
\rho(\mathcal P_W)\le\|\mathcal P_W\|\le q^r.
\tag{10}
\]

This uses only its Perron eigenvalue and norm, not a self-adjoint gap for the nonsymmetric period product.

Repeat the shifted pattern over \(N\) finite periods. The insertion has \(Nr\) maximal shifted runs and \(NM\) changed rows. The periodic packet theorem gives \(p_T=\lim_{N\to\infty}N^{-1}\log H_{I_N}\). Applying (8) before this limit proves

\[
\boxed{\quad
c r\le M p-p_T\le(2\beta+p)M.
\quad}
\tag{11}
\]

The excess cost per longitudinal row is at least \(cr/T\), or \(c/2\) times the kink density. In the canonical straight unit-shift case, \(p=0\), so this is the uncorrected pressure cost.

The canonical proof first passes each finite insertion to full space and then takes its packet pressure limit. At fixed period, the common packet endpoint estimate also gives \(p_T=\lim_Wp_{T,W}\). The term \(M p_W\) in (10) retains every plateau factor. The two constant words have no interface cost and relative pressures \(0\) and \(Tp\); both vanish in the canonical straight unit-shift geometry.

The [dilute normalization theorem](dilute-kink-normalization.md) complements this lower bound with a logarithmic upper cost for a two-block period. It extracts the canonical isolated-excursion self-cost monotonically as the other gap grows, gives a quadratic dilution rate, and controls growing periodic and finite words after their specified isolated self-costs are removed.

For annealed averages of full-strength masks, the [dense-mask normalization theorem](dense-mask-normalization.md) identifies a susceptibility-dependent finite factor for a balanced occupancy constraint and proves that the weighted masks have linearly many kinks. It retains the exact all-mask denominator and leaves the large-length single-interval cost unresolved.

## Bare zigzag obstruction

In that actual straight geometry, let \(I_N=\{1,3,\ldots,2N-1\}\). There are \(N\) unit bulges separated by one unchanged row, with complete sign-field closure at each bulge. Equation (9) gives

\[
e^{-2\beta N}\le H_{I_N}\le q^N,
\qquad cN\le-\log H_{I_N}\le2\beta N.
\tag{12}
\]

Embed the same critical lattice model at spacing \(\varepsilon\), with \(2N(\varepsilon)\varepsilon\to L>0\). The deformed segment and its transverse connectors lie within distance \(\varepsilon\) of the corresponding straight segment. Nevertheless

\[
H_{I_{N(\varepsilon)}}\le
\exp\!\left[-\frac{cL+o(1)}{2\varepsilon}\right]\to0,
\tag{13}
\]

and

\[
\frac{cL}{2}
\le\liminf_{\varepsilon\downarrow0}
\varepsilon[-\log H_{I_{N(\varepsilon)}}]
\le\limsup_{\varepsilon\downarrow0}
\varepsilon[-\log H_{I_{N(\varepsilon)}}]
\le\beta L.
\tag{14}
\]

This proves failure of bare continuity under Hausdorff closeness alone. There are \(2N\) extra transverse connector bonds, diverging in lattice units, while their total physical length tends to \(L\). The kink count diverges as well. The sequence is not a smooth tangent approximation and does not have vanishing extra length. The estimate permits perimeter or corner counterterms and a renormalized continuum limit; it does not determine such a counterterm.

## Periodic finite-difference response

The following argument is separate from the strict contraction. Fix a closed period-\(T\) word \(\kappa^0,\ldots,\kappa^k=\kappa^0\) from a finite palette of critically dominated transverse fields agreeing outside \(E_*\), with common positive vertical couplings \(\beta\). Let its kink-source phases be \(z_i=t_i+1\pmod T\), where the kink is after row \(t_i\), and cyclically label them so \(0\le z_1<\cdots<z_k<T\). Assume the minimum cyclic gap is \(d\ge2\). At kink \(i\), the unit rightward motion adds

\[
V_{i,n}=\sum_{e\in E_*}
[\kappa^{i-1}(e)-\kappa^i(e)]\sigma_{e,z_i+nT},
\qquad
b_i=\sum_e|\kappa^{i-1}(e)-\kappa^i(e)|,
\quad b_{\max}=\max_i b_i.
\]

The gap condition preserves the ordered complete sign-field word for every subset of these motions. Let \(P(S)\) be the canonical pressure per period obtained by repeating the sources for \(i\in S\), relative to the original periodic field:

\[
P(S)=\lim_{N\to\infty}\frac1N
\log\mu_\kappa
\exp\!\left(\sum_{n=0}^{N-1}\sum_{i\in S}V_{i,n}\right).
\]

Write \(P_W(S)\) for the free-cylinder counterpart, the difference of the two actual period Perron log eigenvalues. The packet theorem gives existence and \(P_W(S)\to P(S)\) at fixed period. Define

\[
\mathcal K_{ij}
=2K^2b_i b_j\sum_{r\in\mathbb Z}
|z_j-z_i+rT|^{-2},\qquad i\ne j.
\tag{15}
\]

For disjoint index sets \(C,I,J\), the finite two-source comparison, first over \(N\) repeated periods, gives

\[
|P(C\cup I\cup J)-P(C\cup I)-P(C\cup J)+P(C)|
\le\sum_{i\in I,j\in J}\mathcal K_{ij}.
\tag{16}
\]

Indeed all sources occupy distinct phase rows and interpolate between allowed palette fields. The two propagator products are bounded by \(K^2/|z_j-z_i+rT|^2\), and the number of period pairs at shift \(r\) is \((N-|r|)_+\le N\). Integrate in finite free volumes, remove those boundaries at fixed sources, divide by \(N\), and take the packet pressure limits. This proves (16) uniformly in transverse width without an infinite pressure derivative.

Write \(F_i=P(\{i\})\). Adding the indices of \(S\) one by one counts each unordered pair once, so

\[
\left|P(S)-\sum_{i\in S}F_i\right|
\le\sum_{\substack{i<j\\i,j\in S}}\mathcal K_{ij}
\le\frac{2\zeta(2)K^2b_{\max}^2|S|}{d^2}.
\tag{17}
\]

For the last inequality, the ordered periodic point set has its \(n\)-th point in either direction at distance at least \(nd\). Thus each kernel row sum is at most \(4\zeta(2)K^2b_{\max}^2/d^2\); divide the sum of row bounds by two.

Moving all kinks one row translates the full field. In finite width the sharp period products are cyclic rotations of invertible row factors and have identical Perron eigenvalues. Hence \(P(\{1,\ldots,k\})=0\), first in finite width and then canonically. Equation (17) proves

\[
\boxed{\quad
\left|\sum_{i=1}^kF_i\right|
\le\sum_{i<j}\mathcal K_{ij}
\le\frac{2\zeta(2)K^2b_{\max}^2k}{d^2}.
\quad}
\tag{18}
\]

This is the absolute value of a signed sum, not a bound on \(\sum_i|F_i|\). With \(\ell_{i,W}=\log\Lambda_{\kappa^i,W}\), the individual plateau increments \(\ell_{i-1,W}-\ell_{i,W}\) sum to zero around the closed word; so do their canonical limits. Thus (18) also holds for the sum after these actual plateau terms are subtracted. General individual forces retain the inverse-gap bound.

Likewise,

\[
|P(S)+P(S^{\rm c})|
\le\sum_{i\in S,j\notin S}\mathcal K_{ij}.
\tag{19}
\]

If \(S\) preserves every palette occupancy, its complement does also, and both pressure increments have exactly zero plateau contribution.

## Balanced duty cycle

For the actual straight unit-shift pair, take period \(2d\) with \(d\) rows at each line position, \(d\ge2\). The transverse line-shift involution followed by longitudinal translation by \(d\) preserves the background and exchanges its two rightward unit kink moves. Their pressure increments are therefore equal, in compatible free cylinders and in the canonical full-space state.

The simultaneous motion has zero pressure. Applying (16) to the two source types gives

\[
\begin{aligned}
|F_1|=|F_2|
&\le\mathcal K_{12}/2\\
&=K^2(2\beta)^2
\sum_{r\in\mathbb Z}|d+2dr|^{-2}
=\frac{\pi^2\beta^2K^2}{d^2}.
\end{aligned}
\tag{20}
\]

The series is \(\sum_r(2r+1)^{-2}=\pi^2/4\). Thus the actual pressure change from duty cycle \((d,d)\) to \((d+1,d-1)\), at fixed total period \(2d\), is inverse-square and absolutely summable over these balanced backgrounds. The compatible plateau pressures agree, and their canonical difference vanishes, so (20) is uncorrected by a bulk term.

This individual-force improvement uses the stated field-exchange symmetry. It does not compare the pressures of two different balanced periods, extend to every periodic word, or bound an isolated ribbon force. The general collective bound (18) remains valid in arbitrary free transverse widths.

## Source and review

The [dense source](../msg/dense-kink-pressure.md) supplies the exact finite and periodic product arguments and the geometric obstruction; its [independent review](../msg/dense-kink-pressure-review.md) passed every equation. The [periodic response source](../msg/periodic-kink-ward.md) supplies the complete finite-difference construction and balanced symmetry; its [independent review](../msg/periodic-kink-ward-review.md) also passed every equation. The strict mean-transfer input is the separately proved [strict junction theorem](strict-junction-contraction.md). This canonical consolidation adds no new claim.

The complete canonical file, equations (1)–(20), passed its separate [independent actual-file audit](../msg/dense-kink-pressure-canonical-review.md), including the pressure normalization, physical product counting, periodic cancellation, balanced force, and raw geometric scope. The research lead's full read also passed.
