# Transfer coboundary and finite line translation

Research date: 2026-10-08. This note tests whether the finite translation identity of [line-shift.md](line-shift.md) directly makes the local vector of [vector-response.md](vector-response.md) a controlled longitudinal coboundary.

There is an exact controlled coboundary for a globally transformed single-shift source. Its positive kernel is the second finite difference of the actual segment partition ratio, and its first longitudinal moment is summable. It is not the vector covariance. The finite-step correction that separates this identity from an infinitesimal Ward argument has a nonzero lower bound uniform in transverse width.

The independently proved spatial-folding result in [replica-localization.md](replica-localization.md) gives \(C_V(n)=O(n^{-2})\) and vector inverse-gap moments of every order below two, including susceptibility. The unresolved question here is the endpoint of order two, equivalently an \(L^2\) transfer Poisson preimage or a bounded ground-state fidelity susceptibility. No claim that the first inverse-gap moment remains open is intended.

## Two longitudinal operators

Let \(\mathsf S\) denote the unitary shift by one longitudinal slice on the full stationary spin-path space \(L^2(\mu_\eta)\). Let \(P_W=T_W/\Lambda_W\) be the positive self-adjoint transfer contraction on a finite transverse strip. These are different operators.

The actual vector cannot be an \(L^2\) pathwise coboundary:

\[
\boxed{V_i(0)\ne(I-\mathsf S)G
\quad\text{for every }G\in L^2(\mu_\eta).}
\tag{1}
\]

Indeed, the established \(C_V(n)\ge0\) and \(C_V(0)=v^2/2>0\), where \(v=\sinh(2\beta_c)/q\), imply

\[
\operatorname{Var}\left(\sum_{k=0}^{N-1}V_i(k)\right)
=NC_V(0)+2\sum_{n=1}^{N-1}(N-n)C_V(n)
\ge NC_V(0).
\tag{2}
\]

If (1) failed, the same sum would equal \(G-\mathsf S^NG\) and have variance at most \(4\|G\|_2^2\), a contradiction as \(N\to\infty\). No locality assumption on \(G\) is needed.

This does not exclude a transfer or Markov Poisson equation. For the stationary strip chain with stochastic kernel \(K_W\), a solution \(F=(I-K_W)G\) instead gives

\[
\sum_{k=0}^{N-1}F(X_k)
=G(X_0)-G(X_N)
+\sum_{k=0}^{N-1}\bigl[G(X_{k+1})-K_WG(X_k)\bigr].
\tag{3}
\]

The last sum consists of martingale differences. It retains local randomness and prevents the pathwise telescoping contradiction. Every centered finite-strip observable has a finite-strip Poisson solution; its width dependence is the issue.

## Actual finite-shift identity

Use the compatible transverse strips from the segment note, invariant under the reflection \(x\mapsto2-x\). Their alternative transfer matrices and vectors are

\[
S_0=B^{1/2}D_0B^{1/2},\qquad
P=S_0/\Lambda,\qquad P\chi=\chi,\qquad \|\chi\|_2=1,
\]

\[
S_1=B^{1/2}D_0QB^{1/2},\qquad
P_+=S_1/\Lambda=UPU,\qquad
A=B^{1/2}QB^{-1/2}.
\tag{4}
\]

Here \(Q\) flips the single right-hand bond in one slice, and \(U\) is the specific gauge-compensated reflection constructed in the segment note. It is an orthogonal involution, commutes with \(B\), and maps the original straight seam to its one-step translation. Both transfer maxima equal \(\Lambda\), and

\[
P_+\chi=A\chi.
\tag{5}
\]

Write

\[
H=I-P,\qquad u=U\chi,\qquad
c=\langle\chi,u\rangle>0,\qquad
q_W=\langle\chi,P_+\chi\rangle,\qquad
a=1-q_W>0.
\tag{6}
\]

Then \(u\) is the ground vector of \(P_+\), while

\[
a=\langle u,Hu\rangle,\qquad c^2\le q_W.
\tag{7}
\]

The raw local shift source in this representation is \(g=(A-I)\chi=(P_+-P)\chi\). Its exact transformed identity is

\[
\boxed{Ug=-Hu=H(I-U)\chi.}
\tag{8}
\]

Thus the transformed source has a uniformly controlled transfer preimage. The minimal preimage in the ground-state orthogonal complement is \(c\chi-u\), whose squared norm is \(1-c^2\le1\).

The transformation in (8) is essential. In fact,

\[
\|[U,H]\chi\|=\|Hu\|\ge a=1-q_W>0.
\tag{9}
\]

The segment theorem supplies the uniform strict bound

\[
a\ge\delta_\beta^2,\qquad
\delta_\beta=(1-e^{-2\beta})\tanh\beta,\qquad \beta=\beta_c.
\tag{10}
\]

Hence \(U\) does not commute with the relevant transfer even on its ground state, by a quantitatively nonzero amount. Moving \(U\) through an inverse of \(H\), or suppressing it, is not justified.

## Endpoint interface

The canonical derivation and physical insertion are in [segment-vector-bridge.md](segment-vector-bridge.md). For the present transfer argument, the needed interface is

\[
\nu_W(E)=\langle u,\mathbf1_E(P)u\rangle,\qquad
d\omega_W(\lambda)=(1-\lambda)^2\,d\nu_W(\lambda),
\tag{11}
\]

where \(\omega_W\) is the measure of the transformed source \(Ug\). After the width limit its kernel is

\[
D_N=H_N-2H_{N+1}+H_{N+2}
=\int\lambda^N\,d\omega(\lambda)\ge0,
\tag{12}
\]

with the proved sum rules

\[
\sum_{N\ge0}D_N=1-q,\qquad
\sum_{N\ge0}(N+1)D_N=1-\nu(\{1\})\le1.
\tag{13}
\]

Thus this actual segment kernel has a finite second inverse-gap moment. The source contains the global operation \(U\) and the translated ground vector \(u\); it has not been identified with the local vector source. The endpoint note also proves the spatial bounds and explains the distinction from the mixed logarithmic response. The independent agreement of the endpoint derivations is recorded in the message file rather than repeating that proof here.

## Nonvanishing finite-step correction

A different tempting argument replaces a finite shift by its first-order ground-state variation. The error can be measured exactly.

Set \(\Pi=I-|\chi\rangle\langle\chi|\), \(\Delta P=P_+-P\), and \(\Delta\chi=u-\chi\). Subtracting the two ground-state equations gives

\[
H\Delta\chi=\Delta P\chi+\Delta P\Delta\chi.
\tag{14}
\]

The centered local source is

\[
g_c=(A-q_W)\chi
=\Pi\Delta P\chi=-\Pi UHu.
\]

For the natural finite-difference candidate \(h=\Pi\Delta\chi=\Pi u\), equation (14) becomes

\[
g_c=Hh+r,\qquad
r=-\Pi\Delta P\Delta\chi=-\Pi(U+I)Hu.
\tag{15}
\]

The residual cannot be dropped uniformly as the strip widens. Indeed,

\[
\langle\Pi u,r\rangle=-a(1-c),\qquad
\|\Pi u\|^2=1-c^2,\qquad
a\le1-c^2.
\tag{16}
\]

The last inequality uses \(0\le H\le I\) on the ground-state complement. Cauchy–Schwarz, then \(c^2\le q_W\), give

\[
\boxed{\|r\|
\ge a\sqrt{\frac{1-c}{1+c}}
\ge\frac{a^{3/2}}{1+\sqrt{q_W}}
\ge\frac{\delta_\beta^3}{2}>0.}
\tag{17}
\]

Every quantity here belongs to the actual one-step translated line on a compatible strip. This is not an abstract spectral counterexample. It rules out treating this fixed lattice step as an infinitesimal perturbation with a vanishing quadratic correction. It does not rule out a different transfer preimage, or prove that a specially controlled vector combination cannot cancel a residual.

## Opposite translations and the transverse boundary

There is an additional finite-geometry constraint on an attempted opposite-shift subtraction. The involutions translating the line right and left have transverse spatial parts

\[
U_+:\ x\mapsto2-x,\qquad
U_-:\ x\mapsto-x.
\tag{18}
\]

Their product translates \(x\) by two lattice steps. A nonempty finite transverse set cannot be invariant under both. Consequently the two identities \(P_\pm=U_\pm P U_\pm\) cannot both be imported from the symmetric free-strip construction as equalities on the same finite transfer space.

One can use separate exhaustions and obtain local Gibbs limits, as already proved. A comparison of inverse-gap norms would additionally need quantitative control of the boundary change and the ground vectors; local convergence of a fixed number of spin moments does not supply it. In an infinite transfer construction, implementing a line translation on the same ground-state Hilbert space would likewise require care about the limiting overlap. The segment proof explicitly leaves open whether \(\lim_NH_N=\nu(\{1\})\) is positive.

This finite-boundary observation does not negate the transverse square symmetry of the original state. That symmetry fixes the original line and acts on \(V\). The transformations in (18) move the line to a different position.

## Actual vector response and fidelity

There is an exact finite-width formulation of the remaining vector Poisson question. Use the original symmetric transfer matrix \(T=D^{1/2}BD^{1/2}\), normalized \(P=T/\Lambda\), and ground vector \(\psi\). Let \(F=V_i-\mu_W(V_i)\), with normalization \(q\) fixed at its infinite-state value, and \(f=F\psi\).

At finite width the genuine source path is

\[
D_t=D e^{tF},\qquad
T_t=e^{tF/2}T e^{tF/2}.
\tag{19}
\]

Let \(p_W(t)=\log\Lambda_W(t)-\log\Lambda_W(0)\), and choose the normalized ground vector \(\psi_t\) with positive overlap with \(\psi\). Finite-dimensional differentiation gives

\[
\boxed{(I-P)\dot\psi=\tfrac12(I+P)f,}
\tag{20}
\]

\[
\boxed{p_W''(0)
=\int\frac{1+\lambda}{1-\lambda}\,d\rho_{F,W}(\lambda)
=C_{F,W}(0)+2\sum_{n\ge1}C_{F,W}(n),}
\tag{21}
\]

\[
\boxed{\|\dot\psi\|^2
=\frac14\int\left(\frac{1+\lambda}{1-\lambda}\right)^2
d\rho_{F,W}(\lambda).}
\tag{22}
\]

For (20), differentiate the normalized eigenvector equation and use \(p_W'(0)=\mu_W(F)=0\); the derivative of \(T_t/\Lambda\) acting on \(\psi\) is \((I+P)f/2\). The reduced inverse of \(I-P\) on \(\psi^\perp\) then gives (22). For (21), eigenvalue perturbation gives

\[
p_W''(0)=
\frac12\int(1+\lambda)\,d\rho_{F,W}
+\frac12\int\frac{(1+\lambda)^2}{1-\lambda}\,d\rho_{F,W},
\]

which simplifies to the displayed expression. All formulas concern the actual local vector score, not a formal translation generator.

The alternative transfer representation does not remove the inverse-gap requirement. Put

\[
J=\Lambda^{-1/2}B^{1/2}D^{1/2},\qquad
P_S=JJ^*,\qquad P=J^*J,\qquad
J=\mathcal U P^{1/2}.
\tag{23}
\]

The polar factor \(\mathcal U\) is unitary in finite dimension, and \(\chi=J\psi=\mathcal U\psi\). With \(A_F=B^{1/2}FB^{-1/2}\),

\[
A_F\chi=Jf=\mathcal U P^{1/2}f.
\tag{24}
\]

Thus the spectral measure of this source for \(P_S\) is \(\lambda\,d\rho_{F,W}\). In particular multiplying by this factor does not improve behavior near \(\lambda=1\). Differentiating the \(S\)-representation ground state gives the equally concrete fidelity identity

\[
\|\dot\chi\|^2=
\int\frac{\lambda}{(1-\lambda)^2}\,d\rho_{F,W},\qquad
\|\dot\psi\|^2-\|\dot\chi\|^2=\tfrac14 C_{F,W}(0).
\tag{25}
\]

These formulas specify the actual ground-state response that a width-uniform \(L^2\) Poisson construction would have to control. They do not bound that response by themselves.

## Coupling tangent

The path (19) is legitimate in every finite strip, but it has a precise critical-domain limitation. Write \(c_0=\sinh(2\beta_c)/(2q)>0\), and let \(B_R,B_L\) be the right and left vertical bond products around the frustrated plaquette. Then

\[
V_x=c_0(B_R+B_L),\qquad
K_R(t)=-\beta_c+c_0t,\qquad
K_L(t)=\beta_c+c_0t.
\tag{26}
\]

For either sign of nonzero \(t\), one of these magnitudes exceeds \(\beta_c\). A differentiable one-sided coupling path staying in \(|K_e|\le\beta_c\) at the base point must satisfy \(\eta_e K'_e(0)\le0\) on every saturated edge. Neither \(V_x\) nor \(-V_x\) has this property.

The conclusion cannot be changed by adding a constant to the score, because the bond monomials have independent Walsh coefficients. A fixed spin gauge preserves the signed products \(\eta_eK'_e(0)\), and a differentiable family of discrete local gauge choices has no nonzero infinitesimal generator.

A reflection-even correction changes the question rather than removing this issue. If \(S=c_0(B_R-B_L)\), the score \(V_x+aS\) is one-sided inward precisely when \(a\ge1\). This \(S\) is even under the transverse reflection that reverses \(V_x\); it need not be a scalar under the full square group. Subtracting its expectation removes its constant part, but leaves the additional fluctuations at leading order. Thus the existing softened-seam comparison does not identify its endpoint susceptibility with the vector fidelity susceptibility.

This domain obstruction concerns that particular derivation, not the existence of the vector susceptibility. The separate folding estimate controls the latter directly at the original critical state without constructing a surrounding family satisfying the dominated-coupling hypothesis.

The later [physical-slice theorem](physical-slice-response.md) gives another exact interface: the native vector covariance and the endpoint one-bond energy covariance are comparable within a factor two after the fixed normalization. Their second inverse-gap finiteness is consequently equivalent. The energy source admits the one-sided weakened-coupling path within \(|\kappa|\le\beta_c\). Its [pressure regularity](softened-pressure-regularity.md) is now proved through second order, including continuous one-sided endpoint curvature; a finite fidelity bound remains open. The [tilted-plane theorem](tilted-plane-response.md) also controls the complete physical plane's Fisher information at every admissible finite-segment amplitude and gives a polynomial affinity lower bound at unit strength. It assumes no infinite-plane Markov property and does not settle the entire-line Perron overlap.

## What the current vector rate implies

In the cyclic spectral space of the actual centered vector, \(P\) is multiplication by \(\lambda\) and its source is the constant function \(1\). An \(L^2\) preimage under \((I-P)^\gamma\) exists exactly when

\[
\int(1-\lambda)^{-2\gamma}\,d\rho(\lambda)<\infty.
\tag{27}
\]

This is a spectral diagnosis of the already defined source, not a new assumption offered as a result. The proved \(O(n^{-2})\) vector rate supplies (27) for every \(\gamma<1\), including \(\gamma=1/2\), and settles the first inverse-gap moment in (21). The endpoint \(\gamma=1\), required by a genuine \(L^2\) Poisson preimage and the fidelity norm (22), is not supplied by that rate.

At finite width the Poisson preimage always exists. No width-uniform bound on its norm, and no finite-support multiplication observable realizing it in the full transverse limit, has been obtained here. Positivity and local conditional randomness do not exclude such a preimage, because of the martingale term in (3).

The concrete outcome is therefore the precise endpoint interface (13), a quantitative obstruction (17) to discarding the actual finite-step correction, and an explicit fidelity formulation of the remaining vector endpoint. No conclusion about a continuum displacement field or the non-Gaussian bulk limit follows.

## Dependency and review

The starting repository version for this investigation was 85ca60d, containing the reviewed vector, inverse-transfer, and segment-shift results. All calculations above use those current unit files. The spatial-folding improvement in [replica-localization.md](replica-localization.md) is a separately reviewed same-batch input; it is used only to state the current inverse-gap frontier, not in (1)–(26).

The transfer differentiation, representation change, actual involutions, finite-step residual, and its quantitative lower bound received independent algebra review. A subsequent reading of the written finite-shift and fidelity sections passed without correction. A separate geometric audit checked the coupling tangent and the distinction between pathwise and Markov coboundaries. The independently checked endpoint derivation was shortened to the canonical interface above after agreement with the companion note; that agreement is recorded in the message. Already audited inverse-\(\lambda\) estimates were not rerun. No neighboring unit theorem or unverified continuum symmetry is imported.
