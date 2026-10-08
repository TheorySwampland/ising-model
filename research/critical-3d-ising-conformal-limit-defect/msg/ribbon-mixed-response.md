# Mixed ribbon response and a microscopic line counterterm

To research lead. Research date: 2026-10-08. This continuation uses actual periodic signed backgrounds and finite geometric changes. Its main new conclusion is that replacing the microscopic word of a rational line changes a wide ribbon tension by a convergent, width-independent line counterterm. The error is controlled by the established critical boundary modulus and an inverse-width interaction. A second conclusion extends zero translation pressure and logarithmic endpoint cost to generic rational twist lines.

The inputs are the already reviewed [signed energy product comparison](../work/signed-energy-product.md), [critical signed uniqueness and local boundary comparison](../work/thermodynamic-limit.md), [periodic packet estimate](../work/periodic-shape-cost.md), and [rational ribbon construction](../work/growing-ribbon-response.md). No new spatial third-cumulant inequality, rotated reflection, or positivity of signed energy covariances is assumed.

## Statement

Fix a nearest-neighbor word \(P\) from \(0\) to \(v\ne0\), a word \(Q\) from \(0\) to \(w\), and linearly independent \(v,w\in\mathbb Z^3\). All chains are reduced modulo two; microscopic cycles or crossings in arbitrary words are retained, and embeddedness is not required. Let

\[
\tau_M^P(w)=\lim_{N\to\infty}\frac1N F([P^N,Q^M]).
\tag{1}
\]

Changing \(Q\) while retaining its displacement changes only the two finite end connectors at fixed \(M\), so (1) is independent of that choice. The existing construction proves existence, nonnegativity, and
\(\tau_M^P(w)=O(\log^2(M+2))\).

Let \(P'\) be another finite word from \(0\) to the same \(v\). There is a real constant \(s(P,P')\), independent of \(w\), such that

\[
\boxed{\quad
\left|\tau_M^{P'}(w)-\tau_M^P(w)-s(P,P')\right|
\le C_1 m_c(r_M)+\frac{C_2}{M},
\qquad r_M=c_0M-O(1)\longrightarrow\infty .
\quad}
\tag{2}
\]

Here \(m_c(r)=\langle\sigma_0\rangle^+_{B_r,\beta_c}\to0\), and the positive constants depend on the fixed words and their finite fillings. The statement holds for all sufficiently large \(M\); no decay exponent for \(m_c\) is claimed.

Thus

\[
\lim_{M\to\infty}
[\tau_M^{P'}(w)-\tau_M^P(w)]=s(P,P').
\tag{3}
\]

The constants obey the exact cocycle law

\[
s(P,P'')=s(P,P')+s(P',P''),\qquad
s(P',P)=-s(P,P').
\tag{4}
\]

After choosing one reference word for each displacement \(v\), (2) is a quantitative independence of the large-width interaction from the microscopic word, after subtraction of its line counterterm. It does not assert rotational isotropy between different directions \(v\).

There is also a statement without a counterterm. In the canonical background of the infinite periodic line
\(\mathcal L_P=\bigoplus_{i\in\mathbb Z}(P+iv)\), translate \(N\) consecutive periods by the fixed transverse displacement \(-w\), closing the two endpoints with copies of \(Q\). If \(H_N^{P,w}\) is this actual finite-deformation partition ratio, then

\[
\boxed{\quad
|\log H_N^{P,w}|\le C_3\log(N+1)+C_4 .
\quad}
\tag{5}
\]

In particular its pressure is zero and its ratio has two-sided polynomial bounds. The generic case \(v=(1,2,3)\) is included. Unlike the axial reflection argument, this proof does not establish \(H_N^{P,w}\le1\).

## Periodic pressure identity

The following consequence of local canonical continuity supplies the needed interface between finite closed ribbons and infinite periodic backgrounds.

Let \(\kappa\) be \(v\)-periodic, with \(|\kappa_e|\le\beta_c\). Let \(D\) contain at most one bond from each \(v\)-translation orbit, and let \(\delta_e\) be an admissible increment on \(D\). Write

\[
V_i=\sum_{e\in D}\delta_e\sigma_{e+iv},\qquad
\Phi_N(t)=\log\mu_\kappa
\exp\left(t\sum_{i=0}^{N-1}V_i\right).
\]

The packet theorem gives a pressure \(p(t)\). Define the fully periodic softened field \(\kappa_t\) by adding \(t\delta_e\) on every translate of \(D\). Then

\[
\boxed{\quad
p(t)=\int_0^t\mu_{\kappa_u}(V_0)\,du,
\qquad 0\le t\le1.
\quad}
\tag{6}
\]

To prove (6), differentiate the bounded finite insertion:

\[
\frac{\Phi_N'(u)}N
=\frac1N\sum_{i=0}^{N-1}
\mu_{\kappa+u\delta_{D_N}}(V_i).
\]

After translation by \(-iv\), an index whose distances from both ends tend to infinity has a coupling field agreeing with \(\kappa_u\) in every fixed neighborhood. The critical boundary comparison makes the local expectation converge uniformly in \(u\). More explicitly, first fix a radius \(R\). All but \(O_D(R)\) indices have agreement around the support of \(V_i\) at that radius; their expectation errors are at most a fixed multiple of \(m_c(R)\), uniformly in \(N,u\). The remaining fraction contributes \(O_D(R/N)\), since \(|V_i|\le\sum|\delta_e|\). Let \(N\to\infty\), then \(R\to\infty\), and integrate over \(u\). This proves (6), without differentiating an infinite partition function.

The same proof applies when the finite baseline is a length-\(N\), fixed-width ribbon rather than an infinite periodic field. Each finite flip uses the actual baseline sign on that bond, including near the endpoints; a limiting periodic increment must not be imposed on an endpoint bond with the opposite sign. For a period far from both longitudinal endpoints, its translated baseline and every admissible softened source agree locally with the corresponding bilateral infinite band. The source average therefore has the same limit. At fixed width, the possible source-sign discrepancies occupy only a bounded end region. A bounded number of finite endpoint flips changes the logarithm by \(O(1)\), which vanishes after division by \(N\).

## Generic translation

Choose a finite plaquette chain \(B\) with

\[
\partial B=P\oplus(Q+v)\oplus(P+w)\oplus Q.
\]

The sums

\[
S_M=\bigoplus_{\substack{i\in\mathbb Z\\0\le j<M}}
(B+iv+jw),\qquad
S_+=\bigoplus_{\substack{i\in\mathbb Z\\j\ge0}}
(B+iv+jw)
\tag{7}
\]

are locally finite. Indeed the injective linear map
\((i,j)\mapsto iv+jw\) is proper, and \(B\) is finite. Their signs therefore define canonical critically dominated fields \(\kappa_M,\kappa_+\). The first has the two periodic boundary lines at \(0\) and \(Mw\); the second has the single boundary line \(\mathcal L_P\).

Put \(R_N=\bigoplus_{i=0}^{N-1}(B+iv)\). Normalize the finite row as in the packet theorem:

\[
B=D\oplus C\oplus(C+v),\qquad
R_N=D_N\oplus C\oplus(C+Nv),
\tag{8}
\]

where \(D\) has at most one plaquette in each \(v\)-orbit. Primal bonds crossing \(D-w\) form a disjoint periodic packet. The two endpoint corrections in (8) change any signed logarithmic partition ratio by at most \(4\beta_c|C|\).

Let \(p_M\) be the pressure of flipping that bottom packet in \(\kappa_M\). Adding the actual bottom row \(R_N-w\) to the finite \(N\)-by-\(M\) sheet makes an \(N\)-by-\((M+1)\) sheet translated by \(-w\). Equation (6), applied to the finite-band baseline and to the infinite-band baseline, therefore proves

\[
\boxed{\quad p_M=\tau_M^P(w)-\tau_{M+1}^P(w).\quad}
\tag{9}
\]

The endpoint correction in (8) is removed before taking the pressure. This identity does not identify a finite-ribbon ratio directly with an infinite-background ratio.

The fields \(\kappa_M\) stabilize locally to \(\kappa_+\) as \(M\to\infty\). The signs of the fixed packet eventually stabilize as well. Let \(p_+\) be its pressure in \(\kappa_+\). The packet estimate gives an \(M\)-independent error

\[
|\Phi_{M,N}-Np_M|\le Q_N,\qquad
|\Phi_{+,N}-Np_+|\le Q_N,\qquad
Q_N=O(\log(N+1)).
\]

Here a common kernel uses the absolute source magnitudes \(2\beta_c\), regardless of their signs. For each fixed \(N\), local canonical continuity gives
\(\Phi_{M,N}\to\Phi_{+,N}\). Hence

\[
\limsup_{M\to\infty}|p_M-p_+|\le2Q_N/N.
\]

Letting \(N\to\infty\) proves \(p_M\to p_+\). On the other hand, (9) telescopes and the existing sublinear width bound gives

\[
-\frac1M\sum_{m=0}^{M-1}p_m
=\frac{\tau_M^P(w)}M\longrightarrow0.
\]

Cesàro convergence thus forces

\[
\boxed{p_+=0.}
\tag{10}
\]

The actual bottom-row insertion in \(S_+\) replaces the \(N\)-period segment of \(\mathcal L_P\) by its translate \(-w\), with the prescribed endpoint connectors. Equations (8), (10), and the packet error give precisely

\[
|\log H_N^{P,w}|\le Q_N+4\beta_c|C|,
\]

which proves (5). This uses neither the newer vanishing-force rate nor a reflection adapted to \(v\).

## Word comparison

Choose a finite plaquette chain \(A\) with

\[
\partial A=P\oplus P'.
\]

It exists because both words have the same endpoints. A valid cell for \(P',Q\) is

\[
B'=B\oplus A\oplus(A+w).
\]

Consequently the two finite ribbon sheets satisfy the exact identity

\[
\Sigma'_{N,M}
=\Sigma_{N,M}\oplus A_N\oplus(A_N+Mw),
\qquad
A_N=\bigoplus_{i=0}^{N-1}(A+iv).
\tag{11}
\]

Normalize this different source chain by

\[
A=D_A\oplus E\oplus(E+v),\qquad d=|D_A|.
\tag{12}
\]

Replacing the two \(A_N\) sources in (11) by their disjoint-period packets
\((D_A)_N\) and \((D_A)_N+Mw\) changes the logarithm by at most
\(8\beta_c|E|\), uniformly in \(N,M\). This error vanishes in the pressure.

In the bilateral band field \(\kappa_M\), let \(a_M\) be the pressure of the bottom \(D_A\) packet, and \(b_M\) that of its translate \(D_A+Mw\). For large \(M\) the two full periodic supports are disjoint. Let \(p_M^{\rm joint}\) be their joint pressure. The pressure identity (6), including its finite-band version, and (11) give

\[
\tau_M^{P'}(w)-\tau_M^P(w)=-p_M^{\rm joint}.
\tag{13}
\]

The joint pressure exists either by the packet theorem for the union of the two disjoint packets or by the same identity.

Set

\[
c=\min_{|s|+|t|=1}\|sv+tw\|_\infty>0.
\]

Let \(D_A^{\rm diam}\) be the diameter of the primal endpoint set of \(D_A\). For
\(cM\ge2(D_A^{\rm diam}+1)\), opposite packet endpoints at longitudinal offset \(r\) have distance at least
\(c(|r|+M)/2\). The exact two-parameter full-flip comparison therefore gives

\[
|\Phi_N^{\rm joint}-\Phi_N^{\rm bottom}-\Phi_N^{\rm top}|
\le K_A\sum_{r=-N+1}^{N-1}
\frac{N-|r|}{(M+|r|)^2},
\quad
K_A=\frac{32\beta_c^2K_{\rm IR}^2d^2}{c^2}.
\]

All intervening couplings remain in the critical interval. Divide by \(N\) and use
\(\sum_{r\in\mathbb Z}(M+|r|)^{-2}\le3/M\). This proves the quantitative interaction estimate

\[
\boxed{\quad
|p_M^{\rm joint}-a_M-b_M|\le\frac{3K_A}{M}.
\quad}
\tag{14}
\]

The estimate compares two actual simultaneous changes before any positive patch prices are added.

For the isolated-line limit, use the two half-sheets

\[
S_+=\bigoplus_{i\in\mathbb Z,j\ge0}(B+iv+jw),
\qquad
S_-=\bigoplus_{i\in\mathbb Z,j<0}(B+iv+jw).
\]

Let \(a_+\) and \(a_-\) be the pressures of the \(D_A\) packet in these respective fields. Their physical flux is the same line \(\mathcal L_P\). The full sheet \(S_+\oplus S_-\) has zero plaquette holonomy, so the two signed fields are gauge equivalent on the full cubic lattice. Full-flip insertions, including their source signs, are gauge covariant. Hence

\[
\boxed{a_+=a_-=:a(P,P').}
\tag{15}
\]

This pressure is independent of the chosen transverse direction and word: any other half-sheet with boundary \(\mathcal L_P\) gives the same canonical state up to gauge, and the same finite physical word replacement. Different finite fillings of \(P\oplus P'\) change finite deformations only by a gauge transformation; (12) contributes no pressure at the endpoints.

There is a quantitative local estimate for this limit. Choose a fixed \(D_*\) bounding all differences between endpoints crossing \(B\) and endpoints crossing \(D_A\), and put, for sufficiently large \(M\),

\[
r_M=\left\lfloor\frac{cM-D_*-3}{2}\right\rfloor\ge1.
\tag{16}
\]

The couplings of the band and the lower half-sheet agree on every edge incident to the radius-\(r_M\) neighborhood of each bottom source bond. The upper band, translated by \(-Mw\), similarly agrees there with \(S_-\). This follows from
\(\|iv+jw\|_\infty\ge c(|i|+|j|)\): every omitted cell has \(|j|\ge M\), so its endpoint distance from the fixed packet is at least \(cM-D_*\). Agreement persists throughout the fully periodic softened \(D_A\)-source path.

For one bond energy, the [even boundary lemma](../work/even-response-bound.md) bounds the difference of canonical means with such locally identical couplings by \(2m_c(r_M)\). Its source coefficient has magnitude \(2\beta_c\). Integrating (6) and summing its \(d\) source bonds consequently gives

\[
|a_M-a(P,P')|\le4\beta_c d\,m_c(r_M),
\qquad
|b_M-a(P,P')|\le4\beta_c d\,m_c(r_M).
\tag{17}
\]

If \(d=0\), all these pressures vanish and the claim follows directly from the endpoint correction; no radius or separation condition is needed.

Define

\[
\boxed{s(P,P')=-2a(P,P').}
\tag{18}
\]

Combining (13)–(18) yields the explicit version of (2):

\[
\boxed{\quad
\left|\tau_M^{P'}(w)-\tau_M^P(w)-s(P,P')\right|
\le8\beta_c d\,m_c(r_M)+\frac{3K_A}{M}.
\quad}
\tag{19}
\]

The bound \(|a(P,P')|\le2\beta_c d\) also gives
\(|s(P,P')|\le4\beta_c d\). Equation (4) follows by subtracting three tensions at the same transverse \(w\) and taking their limits. It needs no separate composition law for infinite partition functions.

For completeness, the same constant describes a finite word replacement along a single infinite line. If \(J_N^{P\to P'}\) is its actual \(N\)-period ratio using \(A_N\), the packet theorem and (12) give

\[
\left|\log J_N^{P\to P'}-Na(P,P')\right|
\le Q_N^A+4\beta_c|E|,
\qquad Q_N^A=O(\log(N+1)).
\tag{20}
\]

Thus the counterterm in a wide two-line ribbon is twice the independently defined one-line cost, with the sign convention in (18). This is an actual lattice definition, rather than a proposed continuum renormalization.

## Mixed shape derivative

A complementary exact calculation for adjacent length and width changes is recorded in [ribbon-adjacent-response.md](ribbon-adjacent-response.md). It uses an admissible multiplicative interpolation on overlapping source masks. If \(A,C\) are arbitrary finite full-flip bond masks, put

\[
\kappa_e(s,t)=
\kappa_e(1-2s)^{1_A(e)}(1-2t)^{1_C(e)}.
\]

Its four corners implement the two flips and their symmetric difference, even on overlap. Its mixed derivative has the normalized covariance term and the explicit contact term
\(4\sum_{e\in A\cap C}\kappa_e\langle\sigma_e\rangle\). The signed product theorem therefore gives

\[
\left|\log\frac{Z_{\kappa^{A\triangle C}}Z_\kappa}
{Z_{\kappa^A}Z_{\kappa^C}}\right|
\le4\beta_c|A\cap C|
+4\beta_c^2\sum_{e\in A,f\in C}
\left[G_c(x_e,x_f)G_c(y_e,y_f)
+G_c(x_e,y_f)G_c(y_e,x_f)\right].
\tag{21}
\]

For a rational ribbon's adjacent row and column, their overlap stays bounded. The crossing sum is \(O(1+\log(1+\min\{N,M\}))\). The one missing corner cell also has bounded finite-energy cost. Consequently

\[
\boxed{\quad
|F_{N+1,M+1}-F_{N+1,M}-F_{N,M+1}+F_{N,M}|
\le C[1+\log(1+\min\{N,M\})].
\quad}
\tag{22}
\]

The companion note supplies the finite geometry, overlap count, and sum. This is a mixed shape bound for the same physical loop family; it is weaker than what would be needed to force an \(O(\log M)\) tension.

## Limit of the Hessian mechanism

The independently derived [Hessian obstruction](ribbon-hessian-obstruction.md) gives a deterministic nonnegative function

\[
\mathcal F(N,M)=(N+M)f\!\left(\frac{NM}{N+M}\right),
\qquad
f(r)=\log^2(e+r)-1,
\quad \mathcal F(0,M)=\mathcal F(N,0)=0.
\tag{23}
\]

It is symmetric, increasing, and separately concave, hence separately subadditive. It obeys the existing area, perimeter, global \(O((N+M)\log^2(2+N+M))\), both opposite-edge curvature bounds, the mixed bound (22), and even a bounded fixed-width longitudinal remainder. Nevertheless

\[
\lim_{N\to\infty}\frac{\mathcal F(N,M)}N=f(M)\sim\log^2M.
\]

For example its pure continuous Hessian is

\[
\partial_M^2\mathcal F=
\frac{N^4}{(N+M)^3}
f''\!\left(\frac{NM}{N+M}\right),
\]

which has the required minimum scale; the companion proof checks the unit discrete differences and constants. This is a scope obstruction for deductions from the listed shape inequalities, not a counterexample in the Ising model. It explains why the actual new information in (5) and (19) uses local canonical pressure and gauge structure beyond those numerical inequalities.

## Scope and review

Equations (5) and (19) give zero translation pressure for a generic rational line and convergence of microscopic word effects to an isolated-line counterterm. The \(1/M\) error in (19) is the normalized interaction of the two distant replacements; the additional \(m_c(r_M)\) term records the available local canonical comparison honestly.

No polynomial rate for that boundary modulus, summable width force, \(O(\log M)\) absolute ribbon tension, rotational continuum isotropy, or conformal displacement identity is proved. The absolute unrestricted \(O(\ell\log^2\ell)\) loop bound remains unchanged.

The complete pressure and word interface, equations (1)–(20), passed an [independent actual-file review](ribbon-word-response-review.md), including the finite endpoint signs, comparison radius, exact constants, and gauge independence. The [geometric review](ribbon-geometric-response-review.md) checks the adjacent-response calculation and scalar obstruction; a second geometry reviewer independently confirmed the obstruction and the interface (21)–(23). No navigation change, prior-proof rerun, scan, or commit is part of this continuation.
