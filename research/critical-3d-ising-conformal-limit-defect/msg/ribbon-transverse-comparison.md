# Uniform transverse comparison for a rational ribbon

Research date: 2026-10-08. This note proves a uniform comparison of the actual strip pressure when one boundary line is translated by a vector that may grow with the ribbon width. It uses finite ribbon gluing, the zero pressure of an isolated-line translation, and the critical local boundary modulus. No sum of positive patch free-energy prices is used to estimate the transverse response.

The longitudinal word and direction remain fixed. The conclusion is uniform local flatness in the transverse displacement, not rotational isotropy between different longitudinal directions and not an \(O(\log M)\) absolute tension bound.

## Pressure for every displacement

Fix a finite nearest-neighbor word \(P\) from \(0\) to \(v\in\mathbb Z^3\setminus\{0\}\), and write \(L_P=|P|\) for its traversal length. For every \(d\in\mathbb Z^3\), choose a finite connector word \(U_d\) from \(0\) to \(d\). Define

\[
\Gamma_N(P,U_d)
=P^N\oplus(U_d+Nv)\oplus(P^N+d)\oplus U_d,
\]

\[
T_P(d)=\lim_{N\to\infty}\frac1N F(\Gamma_N(P,U_d)).
\tag{1}
\]

All edge and plaquette chains are reduced over \(\mathbb F_2\). The pressure exists for every \(d\), including \(d\) parallel to \(v\): choose any finite filling of the cell commutator \([P,U_d]\), repeat it along \(v\), and apply the already established fixed-cell periodic-pressure theorem. Equivalently, disorder composition gives subadditivity in \(N\), while the finite cell area supplies a finite upper bound. In particular \(T_P(d)\ge0\).

The pressure is independent of the connector. If \(U_d,U'_d\) have the same endpoint, choose a finite plaquette chain \(E\) with \(\partial E=U_d\oplus U'_d\). The two ribbon cycles differ by

\[
\partial E\oplus(\partial E+Nv).
\]

Disorder composition and finite energy therefore give

\[
|F(\Gamma_N(P,U_d))-F(\Gamma_N(P,U'_d))|
\le4\beta_c|E|,
\tag{2}
\]

which vanishes after division by \(N\). Different finite fillings likewise give identical physical fluxes and differ by a finite gauge transformation.

## Exact transverse algebra

For arbitrary \(d,e\in\mathbb Z^3\), concatenate \(U_d\) with \(U_e+d\). The common intermediate long side cancels, giving the finite identity

\[
\Gamma_N(P,U_d*(U_e+d))
=\Gamma_N(P,U_d)
\oplus\bigl(\Gamma_N(P,U_e)+d\bigr).
\tag{3}
\]

Hence

\[
\boxed{\quad
T_P(d+e)\le T_P(d)+T_P(e),\qquad
T_P(-d)=T_P(d),\qquad T_P(0)=0.
\quad}
\tag{4}
\]

Evenness follows by translating the negative-displacement ribbon and reversing its connector. These statements need no reflection of the cubic lattice.

For \(k\in\mathbb Z\), take the connector along \(k\) copies of the periodic word \(P\), using its reverse for negative \(k\). Then \([P^N,P^k]\) is identically zero as a chain: the four intervals of translates of \(P\) cancel. Thus

\[
T_P(kv)=0,
\qquad
\boxed{T_P(d+kv)=T_P(d).}
\tag{5}
\]

The second equality follows from (4) in both directions. Consequently \(T_P\) is a nonnegative symmetric subadditive cost on \(\mathbb Z^3/\mathbb Zv\), and

\[
|T_P(d)-T_P(e)|\le T_P(d-e).
\tag{6}
\]

The quotient may have torsion when \(v\) is not primitive; equation (5) does not discard that distinction.

## A translation cell of controlled size

For \(u\in\mathbb Z^3\), choose a coordinate connector \(U_u\) of minimal length \(L=|u|_1\). Sweep every unit step of \(P\) along every unit step of \(U_u\). A pair of perpendicular steps contributes one unit plaquette, and a pair of parallel steps contributes zero. Telescoping the boundaries of this finite grid of commutations gives a plaquette chain \(A_u\) with

\[
\partial A_u
=P\oplus(U_u+v)\oplus(P+u)\oplus U_u,
\]

\[
|A_u|\le L_P|u|_1.
\tag{7}
\]

Its vertices lie among sums of vertices of \(P\) and \(U_u\). Thus the endpoint set of its crossing primal bonds lies in a ball of radius

\[
R_P+|u|_1+2,
\tag{8}
\]

where \(R_P\) is a fixed bound for the vertices of \(P\). The harmless fixed allowance accounts for dual-primal conversion.

Normalize this finite chain along \(v\):

\[
A_u=D_u\oplus E_u\oplus(E_u+v),
\tag{9}
\]

where \(D_u\) contains at most one plaquette in each translation orbit under \(v\). The representative for every odd orbit can be chosen from the original support of \(A_u\). Therefore

\[
D_u\subset A_u,\qquad
d_u:=|D_u|\le L_P|u|_1,
\tag{10}
\]

and the radius bound (8) is preserved. The translated primal masks of \(D_u\) are disjoint. Repetition over \(N\) periods telescopes (9) to

\[
(A_u)_N=(D_u)_N\oplus E_u\oplus(E_u+Nv).
\tag{11}
\]

In any signed background, the endpoint correction changes the logarithm of a full-flip ratio by at most \(4\beta_c|E_u|\). Its size need not be uniform in \(u\); the longitudinal pressure limit is always taken first, at fixed \(u\), and removes it.

As a simple finite bound, (7) and repetition imply

\[
T_P(d)\le2\beta_cL_P|d|_1.
\tag{12}
\]

This bound is not the mesoscopic response estimate below.

## Isolated translation pressure, including a torsion phase

Let \(\mathcal L_P=\bigoplus_{i\in\mathbb Z}(P+iv)\). Choose any periodic half-sheet with this boundary, and let \(\kappa_+\) be its canonical critically dominated signed field. Define \(p_P(u)\) to be the pressure of the actual finite insertion \((A_u)_N\), or equivalently of its packet \((D_u)_N\), in this isolated-line background.

This pressure is gauge independent. Two half-sheets with the same boundary have a quotient sign field with trivial elementary plaquette holonomy on the full cubic lattice, hence are related by a vertex gauge. Canonical signed uniqueness carries that gauge to the states, and a full sign-flip insertion is gauge covariant with its source signs. Changing the connector in \(A_u\) only contributes the two fixed endpoint corrections from (2).

For \(u\) linearly independent of \(v\), the previously proved generic translation theorem gives

\[
p_P(u)=0.
\tag{13}
\]

Here is the extension needed when the moving displacement is parallel to \(v\). Isolated translation pressures obey the exact additive law

\[
p_P(u+z)=p_P(u)+p_P(z).
\tag{14}
\]

To see it, first translate \(N\) periods by \(u\), then translate the resulting segment by \(z\). One may choose the cell for the combined translation to be \(A_u\oplus(A_z+u)\), with the concatenated endpoint connector. The finite partition ratios multiply exactly. Away from the two longitudinal ends, the intermediate coupling field agrees locally with the fully translated isolated-line field. The established interior pressure identity therefore identifies the second factor's pressure with that of a \(z\)-translation in this translated field. Translation invariance and gauge covariance make that pressure \(p_P(z)\). Fixed endpoint corrections vanish after division by \(N\). This proves (14) without an infinite partition-function ratio.

An integer-period translation has \(p_P(kv)=0\), by the same exact cancellation used in (5). If \(u\) is parallel to \(v\), there are integers \(q\ge1\) and \(k\) such that \(qu=kv\). Equation (14) then gives

\[
q\,p_P(u)=p_P(qu)=p_P(kv)=0.
\]

Thus, including any nontrivial torsion phase in \(\mathbb Z^3/\mathbb Zv\),

\[
\boxed{p_P(u)=0\qquad\text{for every }u\in\mathbb Z^3.}
\tag{15}
\]

This is a statement about translating one isolated periodic line. It does not assert that the two-line cost \(T_P(u)\) vanishes for every such displacement.

## A balanced connector for an arbitrary displacement

Write

\[
\delta_v(d)=\inf_{t\in\mathbb R}\|d+tv\|_\infty,
\tag{16}
\]

for distance to the real line parallel to \(v\). It is homogeneous and 1-Lipschitz. The next construction makes the comparison uniform in \(d\), not only along a previously fixed transverse ray.

There is a minimal nearest-neighbor connector \(Q_d\) from \(0\) to any integer \(d\) whose entire path lies in the sup-norm \(1/2\)-neighborhood of the straight segment \([0,d]\). For each nonzero coordinate \(d_i\), order its signed unit increments by the rounding times

\[
t=(k-1/2)/|d_i|,\qquad 1\le k\le |d_i|,
\]

and merge the three lists in increasing order, breaking ties arbitrarily. At every event, each coordinate of the intermediate vertex is within \(1/2\) of the corresponding coordinate of \(td\); ties preserve this statement. Every edge remains in the same tube because \([0,d]+[-1/2,1/2]^3\) is convex. The connector length is \(|d|_1\).

Use the product-grid sweep of \(P\) and \(Q_d\) to fill their commutator by \(B_d\). Every point of every plaquette lies in the sum of an edge of \(P\) and an edge of \(Q_d\). Thus

\[
|B_d|\le L_P|d|_1,
\]

and its physical support, including crossing-bond endpoints, lies within a constant \(C_P\), depending only on \(P\), of \([0,d]\). This constant is independent of the length or direction of \(d\).

Whenever \(\delta_v(d)>0\), define the bilateral band and its half-sheet extension by

\[
S_d=\bigoplus_{i\in\mathbb Z}(B_d+iv),
\qquad
S_+^d=\bigoplus_{\substack{i\in\mathbb Z\\j\ge0}}
(B_d+iv+jd).
\tag{17}
\]

They are locally finite because \(v,d\) are linearly independent. Their fluxes are respectively the pair of periodic lines at \(0,d\), and the single line at \(0\). Let \(\kappa_d,\kappa_+^d\) be their periodic critically dominated signed fields.

The omitted cells in the difference of these fields have \(j\ge1\). Their points are within \(C_P\) of vectors

\[
iv+(j+t)d,\qquad 0\le t\le1.
\]

Consequently their quotient distance from the \(v\)-axis is at least

\[
(j+t)\delta_v(d)-C_P\ge\delta_v(d)-C_P.
\tag{18}
\]

This remains true even when \(d\) has a very large longitudinal component. No norm of \(d\) enters the separation estimate.

## Uniform band and half-sheet comparison

For the translation packet \(D_u\), let \(p_{d,u}\) be its full-flip pressure in \(\kappa_d\). The exact finite ribbon geometry gives

\[
\boxed{\quad p_{d,u}=T_P(d)-T_P(d-u).\quad}
\tag{19}
\]

Indeed, adding \((A_u)_N\) to the finite ribbon shifts only its bottom long side from \(0\) to \(u\). After translating the result by \(-u\), its two long sides are at \(0\) and \(d-u\). The resulting fixed endpoint connector is immaterial by (2). Taking the longitudinal pressure, and using (11), identifies the ratio with the packet pressure in the bilateral band by the established interior pressure identity. The order is first fixed \(d,u\), then \(N\to\infty\).

There is a fixed constant \(C_0=C_0(P)\) such that the following radius works whenever it is at least one:

\[
r_{d,u}=\left\lfloor
\frac{\delta_v(d)-C_0-|u|_1}{2}
\right\rfloor\ge1.
\tag{20}
\]

The fields \(\kappa_d\) and \(\kappa_+^d\) agree on a neighborhood large enough for the critical radius-\(r_{d,u}\) boundary comparison around every source bond of \(D_u\). In fact a source endpoint has quotient distance at most \(R_P+|u|_1+2\) by (8), while an endpoint of a possibly different coupling has quotient distance at least (18). Since \(\delta_v\) is 1-Lipschitz, the distance between these endpoints is at least

\[
\delta_v(d)-C_P-R_P-|u|_1-2.
\]

Choose \(C_0\) to include the fixed radii and an extra incident-edge margin. Equation (20) then leaves more than twice the stated comparison radius. Cancellations of cells only shrink the possible disagreement support.

The signs of all source bonds agree between the two fields. Apply the same fully periodic softening to both: on every translate of the packet replace the original coupling by \((1-2t)\) times itself, with \(0\le t\le1\), leaving all other edges unchanged. Local agreement persists throughout this path, and all coupling magnitudes stay at most \(\beta_c\). Periodicity makes the agreement statement valid on every source translate, not only on the chosen representatives.

The periodic pressure identity and the critical even boundary lemma give

\[
\begin{aligned}
|p_{d,u}-p_P(u)|
&\le\int_0^1\sum_{e\in D_u}2\beta_c
\big|\mu_{\kappa_{d,t}}(\sigma_e)
-\mu_{\kappa_{+,t}^d}(\sigma_e)\big|\,dt\\
&\le4\beta_cd_u\,m_c(r_{d,u}).
\end{aligned}
\tag{21}
\]

Here

\[
m_c(r)=\langle\sigma_0\rangle^+_{B_r,\beta_c}\longrightarrow0
\]

is the already established critical boundary modulus. It is not replaced by an unproved power law. Each displacement \(d\) uses its own half-sheet gauge; that causes no loss of uniformity because the isolated pressure is zero in every such gauge and the boundary modulus is uniform over critically dominated signed fields.

Combining (10), (15), (19), and (21) proves

\[
\boxed{\quad
|T_P(d-u)-T_P(d)|
\le4\beta_cL_P|u|_1\,m_c(r_{d,u}),
\qquad r_{d,u}\ge1.
\quad}
\tag{22}
\]

All constants depend only on the fixed longitudinal word and the critical model. The displacement \(d\) may vary in direction as well as magnitude. The dependence on the moving offset \(u\) appears only through its displayed length and radius loss.

By exact periodicity (5), one may replace \(u\) in this result by any \(u-kv\). Thus the same estimate holds with \(|u|_1\) replaced everywhere by

\[
\ell_v(u)=\min_{k\in\mathbb Z}|u-kv|_1.
\tag{23}
\]

This refinement retains any bounded torsion phase when \(v\) is not primitive.

## A growing transverse neighborhood

Let \(R\to\infty\), put \(R_*=\lfloor R/8\rfloor\), and choose integers \(q(R)=o(R)\). For sufficiently large \(R\), every displacement and offset satisfying

\[
\delta_v(d)\ge R,\qquad |u|_1\le q(R)
\]

has \(r_{d,u}\ge R_*\). Monotonicity of \(m_c\) therefore gives the uniform estimate

\[
\boxed{\quad
\sup_{\substack{d\in\mathbb Z^3:\,\delta_v(d)\ge R\\|u|_1\le q(R)}}
|T_P(d-u)-T_P(d)|
\le4\beta_cL_P q(R)m_c(R_*).
\quad}
\tag{24}
\]

It tends to zero whenever \(q(R)m_c(R_*)\to0\). There always exists a diverging integer choice, for example

\[
q(R)=\left\lfloor
\min\left\{\sqrt R,\;m_c(R_*)^{-1/2}\right\}
\right\rfloor\longrightarrow\infty.
\tag{25}
\]

If the modulus vanishes at a finite radius, the second quantity can be read as infinity. For (25), the right side of (24) is at most \(4\beta_cL_P\sqrt{m_c(R_*)}\).

One may equivalently take the supremum over \(\ell_v(u)\le q(R)\), by (23). This controls a growing neighborhood in the two-dimensional transverse quotient, uniformly outside a widening cylinder around the longitudinal line. In particular, for a fixed transverse \(w\), setting \(d=Mw\) gives the proposed growing-offset comparison with \(R=M\delta_v(w)\).

No claim is made about changing the longitudinal direction, offsets of fixed positive proportion of \(\delta_v(d)\), or an explicit polynomial growth rate for the neighborhood.

## Interface and scope

The inputs are the existing disorder composition identity, finite-energy insertion bound, translation-orbit normal form, normalized periodic pressure identity, generic isolated-line translation theorem, and critical signed boundary comparison. The last three interfaces are recorded in [ribbon-mixed-response.md](ribbon-mixed-response.md) and its cited work notes.

The dependence on \(u\) is controlled only where it survives the pressure limit: the packet has at most \(L_P|u|_1\) bonds and lies within distance \(O_P(1+|u|_1)\) of the original line. Endpoint corrections may grow with \(u\), but their contribution vanishes when \(N\to\infty\) at fixed \(d,u\). The proof does not interchange that limit with a growing-\(u\) finite-ribbon remainder.

The transverse triangle inequality is exact but does not compare different longitudinal directions. Swapping the two finite ribbon sides changes which side is sent to infinity in the pressure; the existing fixed-width endpoint estimates are not uniform enough to interchange those limits. Accordingly, no \(O(\log M)\) absolute strip tension or summable force is deduced. The new actual result is the uniform growing-offset comparison (22)–(25).
