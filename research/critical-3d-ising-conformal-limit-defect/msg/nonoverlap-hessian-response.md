# Identification of the nonoverlapping source Hessian

Research date: 2026-10-08. The scaled nonlinear interaction of two nonoverlapping sources agrees with its baseline Hessian in a larger amplitude window than the previously controlled one-source contact subtraction. The approximation holds with both first and second real source derivatives, for the actual signed Gibbs laws, and requires no spectral-tail assumption. Along every accepted spectral subsequence, the interaction therefore converges to the corresponding bilinear separated kernel.

The new condition is \(\varepsilon_a\log(e/a)=o(\sqrt a)\). It permits \(\varepsilon_a=a^p\) for every fixed \(p>1/2\), whereas the earlier general contact-subtracted source window required \(p>3/4\). It does not reach contact amplitude \(\varepsilon_a=\sqrt a\), prove \(n^2C(n)\to0\), or identify a unique or nonzero kernel.

## Actual source and statement

Use the original straight-twist vector and baseline state from [the joint theorem](../work/vector-joint-contact.md), with

\[
V_x=b(E_R+E_L),\qquad V_y=b(E_B-E_T),
\qquad b=\frac{\sinh(2\beta_c)}{2q_0}>0,
\qquad B=2K_{\rm IR}.
\tag{1}
\]

The normalization \(q_0\) stays fixed. Let \(f,g\in\mathcal S(\mathbb R;\mathbb R^2)\) be real, and put

\[
F=|f_x|+|f_y|,\qquad G=|g_x|+|g_y|,
\qquad F(x)G(x)=0\quad\text{for every }x.
\tag{2}
\]

Closed supports may touch. The functions \(F,G\) lie in \(W^{1,1}\cap H^1\); their derivatives below are almost-everywhere derivatives. Define the raw evaluations and their baseline pairing by

\[
Y_a(h)=\sum_k h(ak)\cdot V(k),\qquad
\mathcal B_a(f,g)=\operatorname{Cov}_{\mu_\eta}(Y_a(f),Y_a(g)).
\]

For \(0<a\le1/2\) and \(\varepsilon_a>0\), let

\[
\begin{aligned}
\Phi_a(s,t)&=\log\mu_\eta
e^{\varepsilon_a[sY_a(f)+tY_a(g)]},\\
J_a(s,t)&=\varepsilon_a^{-2}
[\Phi_a(s,t)-\Phi_a(s,0)-\Phi_a(0,t)].
\end{aligned}
\tag{3}
\]

Every fixed-mesh source is bounded and absolutely summable. Its normalized exponential density gives the actual unique Gibbs state \(\mu_{a;s,t}\), including outward coupling increments, by the accepted bounded forward and inverse tilt. All derivatives below are real derivatives of this actual partition function.

Write

\[
\ell_a=\log(e/a),\qquad
\delta_a=\frac{\varepsilon_a\ell_a}{\sqrt a}.
\tag{4}
\]

**Theorem.** Suppose \(\varepsilon_a\ell_a\to0\). For every finite \(S,T>0\), all sufficiently small meshes satisfy

\[
\boxed{
\|J_a(s,t)-st\,\mathcal B_a(f,g)\|_{C^2([-S,S]\times[-T,T])}
\le C_{f,g,S,T}\delta_a.
}
\tag{5}
\]

The norm includes all partial derivatives of order at most two. In particular, if \(\delta_a\to0\), the actual nonlinear interaction is identified with its baseline Hessian up to a vanishing \(C^2\) error. No convergence of \(\mathcal B_a(f,g)\) is assumed in (5).

## Logarithmic difference estimate

For a real \(H\in H^1(\mathbb R)\), use its continuous representative and set

\[
M(H)=16\|H\|_2^2+5\|H'\|_2^2,
\qquad
Q_a^{\log}(H)=
\sum_{n\ge1}\frac{1+\log(1+n)}{n^2}
\sum_i[H(a(i+n))-H(ai)]^2.
\]

Then

\[
\boxed{Q_a^{\log}(H)\le2\ell_a M(H).}
\tag{6}
\]

To verify it, let \(N=\lfloor1/a\rfloor\). The difference estimate
\(\sum_i[H(a(i+n))-H(ai)]^2\le an^2\|H'\|_2^2\)
and \(1+\log(1+N)\le2\ell_a\) bound the part \(n\le N\) by \(2\ell_a\|H'\|_2^2\). The decreasing tail weight satisfies

\[
\sum_{n>N}\frac{1+\log(1+n)}{n^2}
\le\frac{2+\log(1+N)}N
\le4a\ell_a.
\]

The first inequality follows by integration, using
\(\log(1+1/N)\le1/N\). For the second use \(N\ge1/(2a)\), \(N+1\le2/a\), and \(a\le1/2\). The tail difference is at most four times the sampled square norm, and

\[
\sum_iH(ai)^2\le\frac2a\|H\|_2^2+2a\|H'\|_2^2.
\]

Its contribution is therefore at most \(32\ell_a\|H\|_2^2+8\ell_a\|H'\|_2^2\). Adding the near part proves (6).

Let

\[
w(n)=\frac{1+\log(1+|n|)}{(1+|n|)^2}.
\]

The pointwise nonoverlap in (2) gives the exact weighted cross-difference identity, and then Cauchy–Schwarz gives

\[
\begin{aligned}
\sum_{i,j}F(ai)G(aj)w(i-j)
&\le\sum_{i\ne j}F(ai)G(aj)
\frac{1+\log(1+|i-j|)}{(i-j)^2}\\
&=-\sum_{n\ge1}\frac{1+\log(1+n)}{n^2}
\sum_i(F(a(i+n))-F(ai))(G(a(i+n))-G(ai))\\
&\le\sqrt{Q_a^{\log}(F)Q_a^{\log}(G)}
\le2\ell_a\sqrt{M(F)M(G)}.
\end{aligned}
\tag{7}
\]

The diagonal is zero. The two translated cross terms count the two displacement orientations once each. Nonnegative sums and (6) justify the infinite identity. No positive support gap or translation invariance of a tilted state is used.

## Spatial third response in the actual tilt

Fix a real rectangle \(|s|\le S,|t|\le T\). The coefficient envelope of the two sources has weighted potential \(O_{f,g,S,T}(\varepsilon_a\ell_a)\), by [the nonoverlap source estimate](separated-vector-source-response.md#a-uniform-real-source-rectangle). Equivalently, this follows directly by splitting the kernel \((1+|i-j|)^{-1}\) at \(\lfloor1/a\rfloor\), as in equation (7) of that source. Thus the same finite positive reference dominates every signed source field in the rectangle and has endpoint propagator at most \(2B(1+|i-j|)^{-1}\), once the mesh is small enough.

The inherited logarithmic fiber estimate in [symmetric-bundle-response.md](symmetric-bundle-response.md#inherited-logarithmic-tail) consequently applies with four bond types and reference constant \(2B\). Write its constant as \(\mathcal L_3=L_{4,2B}\). At every signed tilt in the rectangle,

\[
\left(\sum_{k,\zeta}
|\operatorname{cum}(E_{i\alpha},E_{j\gamma},E_{k\zeta})|^2
\right)^{1/2}
\le\mathcal L_3 w(i-j).
\tag{8}
\]

The positive reference is only a finite-volume comparison. For fixed mesh, uniform convergence of the absolutely summable source Hamiltonians and free-box local convergence pass the estimate to the actual \(\mu_{a;s,t}\). Raw source observables may also be truncated uniformly at that mesh. Thus no infinite enhanced comparison state or bounded coefficient square mass is assumed.

For a raw vector profile \(h\), its four coefficient types have slice absolute sum \(2b(|h_x|+|h_y|)\), and sampling gives

\[
\|d_a^h\|_{\ell^2}
=\left(2b^2\sum_k|h(ak)|^2\right)^{1/2}
\le2b a^{-1/2}\|h\|_{H^1}.
\]

For fixed first and second bond labels in the third cumulant, contract the remaining label by \(\ell^2\) Cauchy–Schwarz in (8). Sum the two other absolute coefficient arrays by their slice sums and use (7). The result is

\[
\boxed{
|\operatorname{cum}_{\mu_{a;s,t}}(Y_a(f),Y_a(g),Y_a(h))|
\le K_{f,g}\,a^{-1/2}\ell_a\|h\|_{H^1},
}
\tag{9}
\]
\[
K_{f,g}=16b^3\mathcal L_3\sqrt{M(F)M(G)}.
\]

The \(H^1\) norm is the sum-of-squares vector norm. The constant in (9) is independent of \(a,s,t\); only the threshold for the common rectangle depends on \(S,T\). Full cumulant symmetry permits the separated profiles \(f,g\) to occupy the first two positions even when the third profile equals one of them.

## Identification through two source derivatives

Put
\(C_a(s,t)=\operatorname{Cov}_{\mu_{a;s,t}}(Y_a(f),Y_a(g))\).
Differentiation along the radial segment from \((0,0)\) to \((s,t)\) gives

\[
\frac{d}{dr}C_a(rs,rt)
=\varepsilon_a\operatorname{cum}_{\mu_{a;rs,rt}}
\bigl(Y_a(f),Y_a(g),sY_a(f)+tY_a(g)\bigr).
\]

Equation (9), integrated for \(0\le r\le1\), proves

\[
\boxed{
|C_a(s,t)-\mathcal B_a(f,g)|
\le K_{f,g}\delta_a
(|s|\|f\|_{H^1}+|t|\|g\|_{H^1}).
}
\tag{10}
\]

Since the two sources are bounded at fixed mesh,

\[
\partial_s\partial_tJ_a=C_a(s,t),\qquad
J_a(s,0)=J_a(0,t)=0.
\]

Integrating (10) over the oriented source rectangle gives the explicit zeroth-order estimate

\[
\boxed{
|J_a(s,t)-st\mathcal B_a(f,g)|
\le\frac{K_{f,g}}2\delta_a|st|
(|s|\|f\|_{H^1}+|t|\|g\|_{H^1}).
}
\tag{11}
\]

One integration gives the analogous first-derivative bounds. For the pure second derivatives, the exact identities are

\[
\begin{aligned}
\partial_s^2J_a(s,t)
&=\operatorname{Var}_{\mu_{a;s,t}}Y_a(f)
-\operatorname{Var}_{\mu_{a;s,0}}Y_a(f)\\
&=\varepsilon_a\int_0^t
\operatorname{cum}_{\mu_{a;s,v}}(Y_a(f),Y_a(f),Y_a(g))\,dv,
\end{aligned}
\]

and the corresponding formula with the source labels exchanged. Cumulant symmetry and (9) therefore give

\[
|\partial_s^2J_a(s,t)|\le K_{f,g}\delta_a|t|\|f\|_{H^1},
\qquad
|\partial_t^2J_a(s,t)|\le K_{f,g}\delta_a|s|\|g\|_{H^1}.
\tag{12}
\]

Equations (10)–(12), together with the axis identities, prove every derivative required in (5). Both signs of \(s,t\) are covered. The proof does not use odd-vector symmetry to discard a nonlinear remainder; its gain comes from retaining the separated pair inside the spatial fiber bound.

## Kernel identification with touching supports

Take an arbitrary mesh sequence and a spectral subsequence furnished by [the noncontact theorem](vector-noncontact-response.md). Its notation uses the actual diagonal covariance \(C(n)\), susceptibility \(\chi=\sum_{n\in\mathbb Z}C(|n|)\), positive Laplace interpolation \(c\), and rescaled kernels \(k_a(r)=a^{-2}c(r/a)\). Along this subsequence, for every real vector Schwartz profile,

\[
Q_a(h)\longrightarrow
\mathcal E_k(h)=\int_0^\infty k(r)\|h(\cdot+r)-h\|_2^2\,dr,
\qquad 0\le k(r)\le A/r^2,
\tag{13}
\]

where \(k\) is a completely monotone Laplace kernel. The nonoverlap in (2) makes the lattice contact pairing \(\chi\sum_i f(ai)\cdot g(ai)\) vanish. Polarizing (13) therefore gives a limit for \(\mathcal B_a(f,g)\).

This limit has an ordinary integral representation even when supports touch. Define
\(\mathcal E_0(H)=\int_0^\infty r^{-2}\|H(\cdot+r)-H\|_2^2dr\),
which is finite on \(H^1\). The continuum cross-difference identity gives

\[
\int_{\mathbb R^2}\frac{F(x)G(y)}{|x-y|^2}\,dx\,dy
=-\mathcal E_0(F,G)
\le\sqrt{\mathcal E_0(F)\mathcal E_0(G)}<\infty.
\tag{14}
\]

Here the bilinear form is the polarization of \(\mathcal E_0\). For each positive translation, the same-point products vanish, so the two cross terms are nonnegative after changing sign. Tonelli followed by the difference-form Cauchy–Schwarz proves (14), including absolute integrability at a touching boundary. Since \(|f(x)\cdot g(y)|\le F(x)G(y)\) and \(k(r)\le A/r^2\), polarization of (13) now yields

\[
\mathcal B_a(f,g)\longrightarrow
\mathcal B_k(f,g):=
\int_{\mathbb R^2} f(x)\cdot g(y)k(|x-y|)\,dx\,dy.
\tag{15}
\]

Consequently, under the enlarged condition \(\delta_a\to0\),

\[
\boxed{
J_a(s,t)\longrightarrow st\,\mathcal B_k(f,g)
\quad\text{in }C^2_{\rm loc}(\mathbb R^2)
}
\tag{16}
\]

along every such spectral subsequence. This identifies the formerly undetermined nonlinear interaction in this window. It does not select which spectral subsequence occurs.

## A single positive pair detects the zero case

Fix nonzero nonnegative scalar Schwartz profiles \(f_0,g_0\) with \(f_0g_0=0\), and use \(f=(f_0,0)\), \(g=(g_0,0)\). Under \(\delta_a\to0\), for any fixed real \(s,t\ne0\),

\[
\boxed{
J_a(s,t)\longrightarrow0
\quad\Longleftrightarrow\quad
n^2C(n)\longrightarrow0.
}
\tag{17}
\]

If the covariance tail tends to zero in this sense, the accepted noncontact criterion makes every limiting kernel zero; (16) proves the forward source conclusion. Conversely, suppose the displayed actual source interaction tends to zero. Every mesh sequence has a spectral subsequence, and (16) gives \(st\mathcal B_k(f,g)=0\). A nonzero positive Laplace measure makes \(k(r)>0\) at every \(r>0\). Because both scalar profiles are nonnegative and nonzero, their finite integral in (15) would then be strictly positive. Thus every spectral subsequential kernel is zero. Spectral compactness gives full convergence of \(k_a(1)\) to zero; at \(a=1/n\), this is exactly \(n^2C(n)\to0\).

Likewise, convergence of \(J_a(1,1)\) for **every** nonoverlapping Schwartz pair is equivalent to existence of \(\lim_n n^2C(n)=\kappa\). One implication follows from (16). For the other, (5) passes that convergence to all baseline pairings. Disjoint compact tests identify every positive-distance value of any kernel cluster point; the accepted exact mesh-scaling identity then forces a unique kernel \(\kappa/r^2\). This is an observable criterion, not an assertion that the actual criterion is met.

## Scope and review

The unconditional gain is the quantitative approximation (5), derived from the actual signed source covariance and spatial third response. It applies to touching nonoverlapping Schwartz sources and identifies their scaled interaction in the window \(\varepsilon_a\log(e/a)=o(\sqrt a)\), without adding a spectral-tail premise. The previously proved \(O(\varepsilon_a^2)\) interaction bound and real compactness remain valid in the wider regime \(\varepsilon_a\log(e/a)\to0\); this note does not identify those limits throughout that wider regime.

At contact amplitude \(\varepsilon_a=\sqrt a\), the error bound in (5) is of order \(\log(e/a)\), so it does not identify the order-\(a\) interaction coefficient there. The one-source contact subtraction has a different remainder and a smaller proved quadratic window. No unique or nonzero spectral kernel, vanishing actual tail, second inverse-gap endpoint, ordinary displacement field, or shape Ward identity is established. The accepted sign constraint for a real contact-subtracted one-source functional remains unchanged.

The logarithmic cross-difference estimate was independently derived during development. The [complete written-file audit](nonoverlap-hessian-response-review.md) passed equations (1)–(17) and the full-pair criterion, with that developmental contribution distinguished from its review role. The actual saved review was read in full. The research lead separately read and reconstructed the complete proof, including the logarithmic constants, all second derivatives, touching-support integral, and observable criteria. No old numerical scan, navigation edit, or commit was used.
