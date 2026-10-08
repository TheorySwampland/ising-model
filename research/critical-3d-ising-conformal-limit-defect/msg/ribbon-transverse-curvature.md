# Transverse curvature and mesoscopic flatness of a rational ribbon

Research date: 2026-10-08. This note extends the actual ribbon curvature and vanishing-force estimates from a fixed transverse ray to all lattice displacements, uniformly in their longitudinal phase. A mixed estimate also permits both boundary changes to grow, with a constant depending only on the fixed periodic word. The estimates concern the original nearest-neighbor critical model. They do not improve the absolute logarithm-squared growth bound or prove a summable force.

The analytic input is the normalized full-flip comparison in [periodic-shape-cost.md, equation (10)](../work/periodic-shape-cost.md), whose proof applies to arbitrary disjoint finite masks and does not require a periodic baseline. Its underlying theorem is [signed-energy-product.md](../work/signed-energy-product.md). The finite ribbon and pressure interfaces are those of [growing-ribbon-response.md](../work/growing-ribbon-response.md) and [ribbon-mixed-response.md](ribbon-mixed-response.md). No new covariance comparison is assumed.

## Pressure and radial distance

Fix a finite nearest-neighbor dual-lattice word \(P\) from \(0\) to \(v\ne0\). All chains below are reduced modulo two. For \(d\in\mathbb Z^3\), choose a finite connector \(U_d\) from \(0\) to \(d\), and a finite plaquette chain \(C_d\) with

\[
\partial C_d=P\oplus(P+d)\oplus U_d\oplus(U_d+v).
\]

Put

\[
\Sigma_{N,d}=\bigoplus_{i=0}^{N-1}(C_d+iv),
\qquad
T_P(d)=\lim_{N\to\infty}\frac{F(\partial\Sigma_{N,d})}{N}.
\tag{1}
\]

The limit exists, is finite and nonnegative, and is independent of the connector and finite filling. For example, disorder composition makes the finite costs subadditive in \(N\), so their infimum per period is their limit. Changing a connector changes the repeated boundary only by two fixed finite end loops, one translated by \(Nv\). Their cost is bounded independently of \(N\), and hence disappears in (1). The previously established packet theorem supplies the stronger fixed-cell logarithmic endpoint remainder, but that remainder is not needed below.

Define the intrinsic transverse distance

\[
\delta(d)=\operatorname{dist}_{\ell^\infty}(d,\mathbb Rv).
\tag{2}
\]

The elementary pressure properties used here are

\[
T_P(d+kv)=T_P(d),\quad k\in\mathbb Z,
\qquad T_P(-d)=T_P(d),
\tag{3}
\]

\[
0\le T_P(d)\le B_P\log^2(2+\delta(d))
\tag{4}
\]

with a fixed finite \(B_P\). These properties do not identify all real longitudinal shifts when \(v\) is nonprimitive; (3) is the exact integer-period quotient.

For completeness, period shifting changes only end loops: if \(P_N=\bigoplus_{i=0}^{N-1}(P+iv)\), then for \(k\ge0\),

\[
(P_N+kv)\oplus P_N=P_k\oplus(P_k+Nv).
\]

Combining this identity with the two connectors proves the first equality in (3); reversing the comparison gives negative \(k\). Translation exchanges the two ribbon sides and proves the second equality. To obtain (4), choose a minimizing real longitudinal shift in (2) and round its coefficient to the nearest integer. The resulting representative \(d_0=d-kv\) satisfies

\[
\|d_0\|_\infty\le\delta(d)+\tfrac12\|v\|_\infty.
\]

Choose a ribbon length \(n\asymp_P1+\|d_0\|_\infty\), use a shortest connector, and apply the established general loop bound to its boundary of length \(O_P(n)\). Subadditivity gives \(T_P(d)=T_P(d_0)\le F(\partial\Sigma_{n,d_0})/n\), proving (4). No growing width is substituted into a fixed-width endpoint remainder.

## Uniform line sum

For every nonzero integer vector \(v\) and every \(d\),

\[
\boxed{\quad
\sum_{r\in\mathbb Z}
\frac1{(1+\|d+rv\|_\infty)^2}
\le\frac{20}{1+\delta(d)}.
\quad}
\tag{5}
\]

To verify the phase uniformity, choose a coordinate with \(a=|v_j|=\|v\|_\infty\ge1\). The summand's norm is at least both \(\delta(d)\) and \(a|r+\theta|\), where \(\theta=d_j/v_j\). Reindex the sum so that \(|\theta|\le1/2\). Thus

\[
\frac1{(1+\|d+rv\|_\infty)^2}
\le\frac4{(1+\delta(d)+a|r+\theta|)^2}.
\]

The \(r=0\) term is at most \(4/(1+\delta)^2\). For \(|r|\ge1\), use \(|r+\theta|\ge|r|/2\), then bound the decreasing series by its integral. The remaining sum is at most \(16/[a(1+\delta)]\). This proves (5). Fixed endpoint offsets are absorbed by increasing the minimum separation threshold; no direction-dependent longitudinal phase is lost.

## Two opposite boundary changes

Fix \(u\in\mathbb Z^3\), choose a connector \(U_u\), and choose a finite plaquette chain \(A_u\) with

\[
\partial A_u=P\oplus(P+u)\oplus U_u\oplus(U_u+v).
\]

Write \((A_u)_N=\bigoplus_{i=0}^{N-1}(A_u+iv)\). Starting from the finite ribbon with sides \(0,d\), add the two source chains

\[
(A_u)_N-u,\qquad (A_u)_N+d.
\tag{6}
\]

The four physical line pairs are respectively

\[
(0,d),\quad(-u,d),\quad(0,d+u),\quad(-u,d+u).
\]

Their costs per period are therefore

\[
T_P(d),\quad T_P(d+u),\quad T_P(d+u),\quad T_P(d+2u).
\tag{7}
\]

The endpoint connectors in the two middle cases can differ: one travels through the shifts in the order \(u,d\), the other in the order \(d,u\). At fixed \(d,u\), each discrepancy is a pair of fixed finite end loops. Its cost vanishes after division by \(N\). There is no assertion that those endpoint constants are uniform in \(d\), and no such assertion is needed to obtain a final bound whose comparison constant is uniform in \(d\).

Let \(E_u\) be the finite primal bond set crossing \(A_u\), let \(b_u=|E_u|\), and let \(B_u\) bound all vectors \(u+y-x\), where \(x,y\) are endpoints of bonds in \(E_u\). If

\[
\delta(d)\ge2B_u+2,
\tag{8}
\]

the two complete source tracks in (6) are disjoint. An endpoint separation at period difference \(r\) is \(d+rv+\xi\), with \(\|\xi\|_\infty\le B_u\). Its norm is at least \(\tfrac12\|d+rv\|_\infty\).

Apply the existing two-parameter full-flip inequality to these actual finite masks in the actual finite-ribbon baseline. Their true signs are used; every source coefficient has magnitude \(2\beta_c\). The sources may overlap their own translates, but their reduced supports are contained in the unions of those translates. The nonnegative comparison sum can therefore be bounded by counting all translated cell pairs, with multiplicity. No orbit normal form or periodic-baseline replacement is necessary for this step.

Using the infrared estimate \(G_c(x)\le K_{\rm IR}/\|x\|_\infty\) for \(x\ne0\), the mixed logarithmic response is at most

\[
128\beta_c^2K_{\rm IR}^2b_u^2
\sum_{i,j=0}^{N-1}
\frac1{(1+\|d+(j-i)v\|_\infty)^2}.
\tag{9}
\]

All propagator arguments here are nonzero by (8), so no value of the infrared constant at the origin is needed. The deliberately generous constant accounts for both propagator pairings, the full-flip source magnitudes, and both fixed endpoint offsets. Divide by \(N\), pass the four fixed-width pressure limits in (7), and use (5). This proves

\[
\boxed{\quad
|T_P(d+2u)-2T_P(d+u)+T_P(d)|
\le\frac{C_{P,u}}{1+\delta(d)}
\quad}
\tag{10}
\]

for all sufficiently large \(\delta(d)\). One admissible constant is
\(C_{P,u}=2560\beta_c^2K_{\rm IR}^2b_u^2\), with the threshold (8). Empty sources give the trivial zero estimate.

The order of limits is fixed: first establish the finite-change comparison in free boxes and take their ambient thermodynamic limit at fixed \(N,d,u\); next take \(N\to\infty\) at fixed \(d,u\). The resulting threshold and constant depend only on the fixed source, so (10) holds uniformly for all eligible displacements. No simultaneous growing-width pressure limit is used.

## Growing boundary changes

There is a source choice whose cost is controlled uniformly for every displacement. Let \(L=|P|\). Choose a shortest unit-step connector \(U_u\) of length \(\|u\|_1\), and take the product-grid surface between the two words. Its vertices are sums of a prefix vertex of \(P\) and a prefix vertex of \(U_u\). Each pair of orthogonal steps gives one unit plaquette; parallel step pairs have zero boundary and contribute nothing. Summing the cells gives exactly the required commutator boundary. Consequently

\[
|A_u|\le L\|u\|_1.
\tag{10a}
\]

There is a fixed \(D_P\) such that every endpoint of a primal bond crossing this source lies within \(D_P+\|u\|_1\) of the origin. For example, a radius covering all prefix vertices of \(P\), enlarged by two lattice units, suffices. This construction works for every sign and direction of \(u\).

Now change the bottom line by \(u\) and the top line by an independently chosen \(z\), using sources \((A_u)_N\) and \((A_z)_N+d\). The four line pairs are

\[
(0,d),\quad(u,d),\quad(0,d+z),\quad(u,d+z),
\]

so their pressures are \(T_P(d),T_P(d-u),T_P(d+z),T_P(d+z-u)\). The preceding full-flip proof applies with \(b_u^2\) replaced by \(|A_u||A_z|\). All endpoint offsets have norm at most \(2D_P+\|u\|_1+\|z\|_1\). It follows that there are constants \(c_P,C_P^{\rm H}<\infty\), depending only on \(P\) and the fixed critical comparison constants, such that

\[
\boxed{\quad
\left|T_P(d+z-u)-T_P(d-u)-T_P(d+z)+T_P(d)\right|
\le\frac{C_P^{\rm H}\|u\|_1\|z\|_1}{1+\delta(d)}
\quad}
\tag{10b}
\]

whenever

\[
\delta(d)\ge c_P+2(\|u\|_1+\|z\|_1).
\tag{10c}
\]

One may take \(c_P=4D_P+2\) and \(C_P^{\rm H}=2560\beta_c^2K_{\rm IR}^2L^2\). Zero displacements give zero mixed differences. Taking \(u=z=a\) proves the centered pure estimate

\[
|T_P(d+a)-2T_P(d)+T_P(d-a)|
\le\frac{C_P^{\rm H}\|a\|_1^2}{1+\delta(d)}
\]

under the threshold \(\delta(d)\ge c_P+4\|a\|_1\). Taking the two boundary shifts to be \(-a,a\) gives the forward version. These are inequalities for every eligible triple \((d,u,z)\); the offsets may therefore grow with \(d\). The pressure limit is still taken with each particular triple fixed. No uniform finite-length endpoint error in growing offsets is required.

## Discrete interpolation

Fix \(u\ne0\), let \(\delta=\delta(d)\), and consider

\[
a_j=T_P(d+ju).
\]

The distance in (2) is 1-Lipschitz in \(\ell^\infty\). If \(h\|u\|_\infty\le\delta/2\), then every point used for \(0\le j\le h\) has transverse distance between \(\delta/2\) and \(3\delta/2\). Equations (4) and (10) consequently give

\[
0\le a_j\le B'_P\log^2(2+\delta),
\qquad
|a_{j+2}-2a_{j+1}+a_j|
\le\frac{2C_{P,u}}{1+\delta}.
\]

The elementary finite-sum identity

\[
a_h-a_0=h(a_1-a_0)
+\sum_{j=0}^{h-2}(h-1-j)
(a_{j+2}-2a_{j+1}+a_j)
\]

therefore implies

\[
|T_P(d+u)-T_P(d)|
\le\frac{B'_P\log^2(2+\delta)}h
+\frac{C_{P,u}h}{1+\delta}.
\tag{11}
\]

Choose \(h=\lfloor\sqrt{1+\delta}\log(2+\delta)\rfloor\). For every fixed \(u\), this window stays within transverse distance \(\delta/2\) once \(\delta\) is sufficiently large. The floor has no effect on the rate. Thus

\[
\boxed{\quad
|T_P(d+u)-T_P(d)|
\le C'_{P,u}\,
\frac{\log(2+\delta(d))}{\sqrt{1+\delta(d)}}.
\quad}
\tag{12}
\]

The estimate also applies when \(u\) is longitudinal: the interpolation then stays at the same transverse distance. Integer-period shifts already give exact equality by (3). No collinearity between \(d\) and one prescribed width vector is required in (10) or (12).

## Longitudinal phase

There is a sharper consequence for an integer displacement \(u\) parallel to \(v\). Choose integers \(q\ge1\), \(k\) with \(qu=kv\). By (3), the sequence \(a_j=T_P(d+ju)\) is \(q\)-periodic, and its transverse distance is constant. Put \(b_j=a_{j+1}-a_j\). Equation (10) gives

\[
|b_{j+1}-b_j|\le\frac{C_{P,u}}{1+\delta(d)},
\qquad \sum_{j=0}^{q-1}b_j=0.
\]

Averaging \(b_0-b_j\), and bounding each difference by \(jC_{P,u}/(1+\delta)\), proves the following for the same sufficiently large transverse distances as (10), explicitly \(\delta(d)\ge2B_u+2\):

\[
\boxed{\quad
|T_P(d+u)-T_P(d)|
\le\frac{(q-1)C_{P,u}}{2(1+\delta(d))}.
\quad}
\tag{12a}
\]

When \(q=1\), this is the exact period invariance. For a nonprimitive \(v\), it controls the remaining finite longitudinal phase classes at order \(1/\delta\), sharper than (12). No new response estimate is used.

## Mesoscopic comparison

Apply (12) to the finitely many unit coordinate steps, and telescope along a shortest lattice path. If

\[
\|a\|_1\le\delta(d)/2,
\]

all intermediate displacements remain at transverse distance at least \(\delta(d)/2\). Hence, for sufficiently large \(\delta(d)\),

\[
\boxed{\quad
|T_P(d+a)-T_P(d)|
\le C_P\|a\|_1
\frac{\log(2+\delta(d))}{\sqrt{1+\delta(d)}}.
\quad}
\tag{13}
\]

In particular, the absolute pressure difference tends to zero uniformly whenever
\(\|a\|_1=o(\sqrt{\delta(d)}/\log(2+\delta(d)))\). This is a comparison throughout the transverse lattice quotient, including arbitrary longitudinal phases, rather than a statement only along multiples of one chosen width word.

The mixed theorem also controls the variation of the discrete gradient. Let \(e_i\) be a coordinate unit vector and write \(\Delta_{e_i}T(d)=T(d+e_i)-T(d)\). In (10b), take the bottom shift \(u=-e_i\) and top shift \(z=a\). This gives

\[
\boxed{\quad
|\Delta_{e_i}T_P(d+a)-\Delta_{e_i}T_P(d)|
\le\frac{C_P^{\rm H}\|a\|_1}{1+\delta(d)},
\qquad
\delta(d)\ge c_P+2(1+\|a\|_1).
\quad}
\tag{14}
\]

Thus both the force and its variation are controlled in a genuine two-dimensional transverse neighborhood, rather than only on a single prescribed ray.

The rate in (12) is not summable along a transverse ray. Equations (10)–(14) therefore do not prove a finite limiting tension, \(O(\log\delta)\) absolute growth, or isotropy between directions separated by a macroscopic angle. They give actual mesoscopic flatness while retaining the existing \(O(\log^2\delta)\) growth bound.
