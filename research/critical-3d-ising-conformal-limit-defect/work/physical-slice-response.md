# Physical spin response of a slice

Research date: 2026-10-08. This note retains the physical spin orientations that are lost by projecting to the folded allocation field. It proves two actual estimates: the straight-line bond-energy susceptibility at the two geometric endpoints is finite, and the Fisher information of the complete physical spin slice under a length-\(2N+1\) infinitesimal segment source is at most logarithmic in \(N\). The latter is an entropy and affinity response of the physical spin marginal, not its allocation projection.

The finite-amplitude comparison of the two entire straight-line ground states remains unproved. The conditional-color calculation below identifies the extra orientation entropy and gives uniform local bounds for it, while an exact cube shows why that term cannot simply be omitted.

The later [physical-color transport theorem](homogeneous-physical-color-transport.md) retains all physical orientations and bounds the sum of both relative entropies for the homogeneous unit shift by \(O_{\beta,K,R}(\log(L+1))\) on a slice strip of fixed depth range \(0\le r\le R\) and transverse half-width \(L\). The same bound is uniform in finite segment length and amplitude \(0\le\theta\le1\). Uniform entropy bounds for the infinite strip and complete physical plane remain open.

## Endpoint energy estimate

Use the folded straight twist and the notation of [boundary-step-response.md](boundary-step-response.md):

\[
\alpha_{r,y,z}=\sigma_{r,y,z}\tau_{r,y,z}=2I_{r,y,z}-1,
\qquad p_k=(0,0,k),\quad q_k=(0,1,k).
\]

Write \(\beta=\beta_c\), \(v=\sinh(2\beta)/q\), where \(q\) is the elementary bulge normalization. The physical vector has the allocation form

\[
V_y(k)=\frac v2(\alpha_{p_k}+\alpha_{q_k}).
\tag{1}
\]

At the original step, put

\[
A(n)=\operatorname{Cov}(\alpha_{q_0},\alpha_{q_n}),
\qquad B(n)=\operatorname{Cov}(\alpha_{p_0},\alpha_{q_n}).
\]

The reflection \(y\mapsto1-y\) combined with reversal of the \(\tau\) layer sends \(\alpha_{p_k}\) to \(-\alpha_{q_k}\) and conversely. Thus the two same-row covariances agree, and the two cross-row covariances agree. Allocation positive association gives \(A(n),B(n)\ge0\). Expanding (1) proves

\[
C_V(n)=\frac{v^2}{2}[A(n)+B(n)],
\qquad
0\le A(n)\le\frac{2}{v^2}C_V(n).
\tag{2}
\]

The propagator bound in [replica-localization.md](replica-localization.md) therefore gives the actual endpoint estimate

\[
\boxed{\quad
0\le A(n)
\le2\big[G_c(0,0,n)^2+G_c(0,1,n)^2\big]
\le\frac{4K_{\rm IR}^2}{n^2},\qquad n\ge1.
\quad}
\tag{3}
\]

The variable \(\alpha_{q_k}\) is minus the original physical upper horizontal bond product. Its covariance is unchanged by that sign. The compensated square symmetry transfers the result to every one of the four bond energies adjacent to the twist plaquette. The translated straight endpoint has the same source covariance: reflection about \(y=1\) combined with the layer reversal exchanges the two entire straight steps and sends \(\alpha_{q_k}\) to its negative.

Since \(A(0)\le1\),

\[
\boxed{\quad
\chi_A:=A(0)+2\sum_{n=1}^\infty A(n)
\le1+\frac{4\pi^2}{3}K_{\rm IR}^2<\infty.
\quad}
\tag{4}
\]

The energy's own positive longitudinal spectral measure consequently has inverse-gap moments of every order below two. This resolves the finiteness of the original energy source's endpoint susceptibility using additional folding structure. The earlier softened-seam integral alone did not prove it. Finiteness of (4) by itself does not justify twice differentiating the infinite-line pressure at the endpoint. The subsequent [pressure regularity theorem](softened-pressure-regularity.md) supplies the required uniform parameter-limit control through the general signed energy bound, and proves continuous one-sided endpoint curvature.

There is also a useful reverse comparison. The exact square-group decomposition in [segment-vector-bridge.md, (13)–(14)](segment-vector-bridge.md) gives \(\rho_V\le v^2\rho_A\), where \(\rho_A\) is the centered energy measure. Combining its moment inequality with (2) yields

\[
\boxed{\quad
\frac1{v^2}C_V(n)\le A(n)\le\frac2{v^2}C_V(n),
\qquad n\ge0.
\quad}
\tag{4a}
\]

Thus every nonnegative longitudinal weighted sum of the two kernels is comparable. In particular,

\[
\sum_{n\ge0}(n+1)A(n)<\infty
\quad\Longleftrightarrow\quad
\sum_{n\ge0}(n+1)C_V(n)<\infty.
\tag{4b}
\]

This transfers the unresolved second inverse-gap finiteness question to the single energy source along the one-sided softened path, whose couplings remain within the critical dominated range. It does not assert two-sided domination of their spectral measures, nor interchange a susceptibility limit with differentiation in that coupling parameter.

For later use, (3) also holds uniformly on finite transverse square strips centered on the defect, after sending their free longitudinal ends to infinity. One fold proves allocation association and (2); the perpendicular fold, or the exact compensated quarter-turn of those square strips, supplies the vector product bound. Its comparison propagators are bounded by the same full critical \(G_c\). No transverse-width-dependent constant is needed. Arbitrary asymmetric strips are not being used for this intermediate claim.

## Logarithmic physical-slice Fisher information

Let \(\mathscr P\) be the sigma-algebra of all original physical spins in the plane \(z=0\), on both sides of the fold. For an integer \(N\ge1\), define the finite geometric segment score

\[
\mathcal B_N=2\beta\sum_{k=-N}^{N}\alpha_{q_k},
\qquad
\frac{d\mu_{\theta,N}}{d\mu_0}
=\frac{e^{\theta\mathcal B_N}}{\mu_0(e^{\theta\mathcal B_N})}.
\tag{5}
\]

For \(0\le\theta\le1\), this is the literal finite-segment interpolation of the boundary rung from \(-\beta\) to \(+\beta\). At \(\theta=1\), the indicated segment of the twist is displaced by one transverse lattice unit. The bounded finite tilt in (5) is well defined on the actual canonical state. Let \(P_{\theta,N}\) be its complete physical \(z=0\) slice marginal.

The score at zero and its Fisher information are

\[
\ell_N=\mathbb E_{\mu_0}[\mathcal B_N\mid\mathscr P]
-\mathbb E_{\mu_0}\mathcal B_N,
\qquad
\mathcal I_N=\mathbb E_{\mu_0}\ell_N^2.
\tag{6}
\]

Then

\[
\boxed{\quad
\mathcal I_N\le4\beta^2
\left[1+\frac{8\pi^2}{3}K_{\rm IR}^2
+16K_{\rm IR}^2\log(2N)\right].
\quad}
\tag{7}
\]

This bound observes the full physical slice. It does not follow by applying data processing to an allocation affinity lower bound.

**Finite-strip proof.** On a symmetric square strip let \(K_W\) be the stationary reversible physical-slice Markov kernel and \(P_W\) its positive self-adjoint transfer representative. Center the local energy using its strip mean, \(a=\alpha_q-\mu_W(\alpha_q)\). Reversibility gives

\[
\mathbb E_W[\alpha_{q_k}-\mu_W(\alpha_q)\mid X_0]
=K_W^{|k|}a(X_0).
\]

Hence the exact physical-slice score is

\[
\ell_{N,W}=2\beta\left(I+2\sum_{k=1}^NK_W^k\right)a,
\]

and, with \(\rho_{A,W}\) its positive centered energy measure,

\[
\begin{aligned}
\mathcal I_{N,W}
&=4\beta^2\int
\left(1+2\sum_{k=1}^N\lambda^k\right)^2d\rho_{A,W}(\lambda)\\
&=4\beta^2\left[A_W(0)+4\sum_{k=1}^NA_W(k)
+4\sum_{j,k=1}^NA_W(j+k)\right].
\end{aligned}
\tag{8}
\]

Use the width-uniform bound \(A_W(n)\le4K_{\rm IR}^2/n^2\), \(A_W(0)\le1\), and

\[
\sum_{j,k=1}^N\frac1{(j+k)^2}
\le\sum_{m=2}^{2N}\frac1m\le\log(2N).
\]

Equation (7) follows at every strip width.

**Passage to the full physical plane.** First hold \(N\) and a finite observed set \(D\subset\{z=0\}\) fixed. The Fisher information for observing only \(D\) is bounded by that for the complete strip slice, since conditional expectation is an \(L^2\) contraction. Its finite expression depends on the joint local probabilities of \(D\) and every source site in (5). These probabilities converge in the strip exhaustion, and every observed spin configuration has positive probability by the finite-energy property. The finite observed Fisher information therefore converges and inherits (7).

Now exhaust the full plane by increasing \(D\). Since \(\mathcal B_N\) is bounded at this fixed \(N\), the conditional expectations converge in \(L^2\) to the one in (6). This proves (7) for the complete infinite physical slice. No Markov representation on an infinite transverse configuration space, and no exchange of an infinite-width limit with an inverse transfer operator, has been assumed.

For each fixed \(N\), bounded tilting also proves the actual relative-entropy and affinity expansions

\[
\operatorname{Ent}(P_{\theta,N}\mid P_{0,N})
=\frac12\mathcal I_N\theta^2+O_N(|\theta|^3),
\qquad
\mathcal A(P_{\theta,N},P_{0,N})
=1-\frac18\mathcal I_N\theta^2+O_N(|\theta|^3).
\tag{9}
\]

The slice density is \(\mathbb E[e^{\theta\mathcal B_N}\mid\mathscr P]/\mathbb E e^{\theta\mathcal B_N}\); its bounded Taylor expansion justifies both formulas even for the full plane. The remainder depends on \(N\). Consequently (7) is a logarithmic bound on the quadratic response coefficient, not a finite-amplitude \(O(\log N)\) entropy bound and not a positive limiting overlap of two entire translated straight lines.

The subsequent [finite-amplitude theorem](finite-segment-amplitude.md) gives an explicit remainder through the scale \(|\theta|\le cN^{-1/2}\), using convex-order moment bounds for the energy score. It controls both physical-slice entropy directions and affinity in that window. It does not extend the estimate to a unit-strength shift of an arbitrarily long segment.

The later [conditional reflection-positive argument](segment-slice-decoupling.md) proves that the entire physical-plane law converges back in total variation and both entropy directions at fixed normalized amplitude. Keeping the Gaussian comparison's finite matrix norm then gives [uniform decoupling](segment-moderate-amplitude.md) through an explicit interval of order \(\sqrt{\log N/N}\). Neither argument requires the infinite-slice Markov property or a tilted-state energy covariance bound.

The newer [tilted-plane theorem](tilted-plane-response.md) applies the general energy bound in the actual tilted state. It proves a logarithmic Fisher bound at every amplitude in \([0,1]\), together with \(-\log\mathcal A(P_s,P_t)\le C(t-s)^2\log(2N)\) for every pair of such amplitudes. In particular a literal unit-strength shift through the observed plane has a polynomial affinity lower bound. This controls finite-source Rényi divergence of order one half; it does not establish a positive infinite-line overlap or a logarithmic bound on either relative entropy.

## What complete allocation retains

On a finite folded graph \(H=(W,E)\), write \(\alpha=\sigma\tau\) and retain \(s=\sigma\), so \(\tau_a=\alpha_as_a\). The full law has the exact decomposition

\[
P_h(\alpha,s)=\nu_h(\alpha)K_\alpha(s),
\qquad
K_\alpha(s)\propto
\exp\left[\sum_{ab\in E}J_{ab}(1+\alpha_a\alpha_b)s_as_b\right].
\tag{10}
\]

The color kernel is independent of the rung field \(h\). Therefore complete-configuration information is preserved exactly:

\[
\operatorname{Ent}(P_{h^0}\mid P_{h^1})
=\operatorname{Ent}(\nu_{h^0}\mid\nu_{h^1}),
\qquad
\mathcal A(P_{h^0},P_{h^1})
=\mathcal A(\nu_{h^0},\nu_{h^1}).
\tag{11}
\]

Equations (10)–(11) concern the allocation on the entire graph. They do not identify the reconstruction kernel from allocations observed only on one slice.

For a finite observed set \(D\), denote that slice kernel by

\[
K_{h,D}^{\alpha}=P_h(s_D\in\cdot\mid\alpha_D=\alpha),
\qquad p_i=\nu_{h^i}|_D.
\]

The full observed law is \(P_i^D(\alpha,s)=p_i(\alpha)K_{h^i,D}^{\alpha}(s)\). Its exact symmetric entropy decomposition is

\[
\boxed{\quad
J(P_0^D,P_1^D)=J(p_0,p_1)+\mathcal R_D,
\quad}
\tag{12}
\]

\[
\mathcal R_D=
\sum_\alpha p_0(\alpha)\operatorname{Ent}(K_{h^0,D}^{\alpha}\mid K_{h^1,D}^{\alpha})
+\sum_\alpha p_1(\alpha)\operatorname{Ent}(K_{h^1,D}^{\alpha}\mid K_{h^0,D}^{\alpha}),
\tag{13}
\]

where \(J(P,Q)=\operatorname{Ent}(P\mid Q)+\operatorname{Ent}(Q\mid P)\). The allocation theorem bounds the first term by \(24\beta\sum_{r\le R}g_r\) in a slice of depth \(R\). It does not bound \(\mathcal R_D\).

There is one useful exact finite-source case. If \(h^1-h^0\) is supported inside \(D\), the likelihood ratio of the complete models is a function of \(\alpha_D\) alone. Then the two observed conditional kernels agree, \(\mathcal R_D=0\), and (11) holds for the observed marginals. For an entire straight-line translation, however, source rungs outside the observed slice remain; this exception does not apply.

## Conditional color estimate

Although changing the rung field can change the slice kernel, changing the conditioned allocation at a fixed field has a uniform local cost. Suppose \(\alpha,\alpha'\) differ precisely on \(U\subset D\), and write \(\partial_H U\) for the intralayer edges with exactly one endpoint in \(U\). Then

\[
\boxed{\quad
J(K_{h,D}^{\alpha},K_{h,D}^{\alpha'})
\le4\beta|\partial_H U|\le24\beta|U|.
\quad}
\tag{14}
\]

The same bound holds for either directional entropy, and

\[
\mathcal A(K_{h,D}^{\alpha},K_{h,D}^{\alpha'})
\ge e^{-\beta|\partial_H U|}.
\tag{15}
\]

**Proof.** Flip \(\tau_a\) for every \(a\in U\), leaving \(s_D=\sigma_D\) fixed. This maps the two allocation conditioning events bijectively and preserves all other allocations. Its rung-energy change is constant under that conditioning and therefore cancels on normalizing the conditional orientation law. Only the intralayer \(\tau\) edges crossing \(\partial_H U\) contribute a variable change. Their total exponent changes by at most \(2\beta|\partial_H U|\) in either direction. Summing the unobserved spins preserves that ratio bound, so the log ratio of the two normalized kernels has oscillation at most \(4\beta|\partial_H U|\).

For any positive probability laws \(P,Q\), their symmetric entropy equals \(E_P f-E_Q f\), \(f=\log(P/Q)\), and is at most \(\operatorname{osc}f\). This proves (14). The two Jensen entropy-affinity inequalities prove \(\mathcal A\ge e^{-J/4}\), giving (15). The half-space degree is at most six. \(\square\)

The proof begins in finite free graphs. For fixed finite \(D\), local convergence of the joint spin and allocation probabilities, together with strict positivity of each allocation conditioning event, passes (14)–(16) to the canonical states. This does not assert a free color law conditional on an entire infinite allocation.

Averaging (14) over the allocation coupling from [boundary-step-response.md](boundary-step-response.md) gives a genuine logarithmic bound on this same-field conditional response:

\[
\mathbb E_{(\alpha^0,\alpha^1)}
J(K_{h,D}^{\alpha^0},K_{h,D}^{\alpha^1})
\le24\beta\sum_{r\le R}g_r.
\tag{16}
\]

The field \(h\) in both kernels of (16) is the same. The actual residual (13) compares different fields at the same allocation, so (16) does not remove it.

## A nonzero orientation residual in the actual cube

Take the finite folded square

\[
a=(0,0,0),\quad b=(0,1,0),\quad
c=(0,0,1),\quad d=(0,1,1),
\]

with intralayer edges \(ab,ac,cd,db\), all of coupling \(\beta>0\). Its unfolding is the free \(2\times2\times2\) twist box. Observe \(D=\{a,b\}\), and condition on \(\alpha_a=\alpha_b=+1\). Put \(K=2\beta\), \(C=\cosh K\), \(t=\tanh K\). Summing the spins and allocations on \(c,d\) gives

\[
K_{h,D}^{++}(s_a,s_b)
\propto e^{Ks_as_b}(A_h+B_hs_as_b),
\]

\[
A_h=e^{h_c+h_d}C^2+e^{h_c-h_d}+e^{-h_c+h_d}+e^{-h_c-h_d},
\qquad B_h=e^{h_c+h_d}C^2t^3.
\tag{17}
\]

Indeed, when both outside allocations are plus, the two extra vertical edges and the edge \(cd\) supply \(C^2(1+t^3s_as_b)\); the other three allocation choices supply the other three scalar terms. Common positive factors cancel.

For the literal restricted step shift, \((h_c,h_d)=(\beta,-\beta)\) becomes \((\beta,\beta)\). The ratio

\[
\frac{B_h}{A_h}
=\frac{C^2t^3}
{C^2+e^{-2h_d}+e^{-2h_c}+e^{-2(h_c+h_d)}}
\]

strictly increases. Thus the conditional orientation law changes even though the observed allocation has been held fixed. Equivalently, with \(x=e^{2h_c}\), \(y=e^{2h_d}\), and \(L=C^2(1+t^4)\),

\[
\mathbb E_h[s_as_b\mid\alpha_D=++]
=t+\frac{xy\,t^3}{xyL+x+y+1},
\qquad
\partial_{h_d}\mathbb E_h[s_as_b\mid\alpha_D=++]
=\frac{2xy\,t^3(x+1)}{(xyL+x+y+1)^2}>0.
\tag{18}
\]

This proves \(\mathcal R_D>0\) in a literal finite cubic step geometry, for every \(\beta>0\), including the prescribed critical value. It disproves the field-independent slice reconstruction shortcut, not a possible quantitative infinite-volume bound on the residual.

The separate [ordered color-coupling obstruction](../msg/color-coupling-obstruction.md) tests another shortcut. On a free induced L-shaped half-space graph carrying the restricted step profile, an increasing physical pair event decreases under the ordered allocation-field change. Thus one cannot generally couple the two physical laws by changing only the pairs whose allocation changes. Extra orientation changes at unchanged allocation sites must be allowed. This finite-graph statement does not rule out a different coupling or an entropy estimate in the full infinite straight geometry.

## A finite-window physical entropy bound

There is an unconditional upper bound on the residual, but its geometry does not give the desired uniform slice limit. Begin in a finite free folded graph and let \(E_D=|\partial_H D|\). Removing both layers over \(D\), normalize the exterior Gibbs measure. It is invariant under simultaneous reversal of all exterior spins. For fixed physical spins \(s_D,t_D\), the interactions across the cut form an odd exterior function \(B_{s,t}\) with

\[
|B_{s,t}|\le2\beta E_D.
\]

Its exterior contribution therefore satisfies

\[
M_i(s_D,t_D)=\mathbb E_{{\rm ext},i}e^{B_{s,t}}
=\mathbb E_{{\rm ext},i}\cosh B_{s,t}
\in[1,\cosh(2\beta E_D)].
\tag{19}
\]

Conditional on a fixed \(\alpha_D\), the internal orientation Hamiltonian is common to both fields. The log ratio of the two conditional kernels thus has oscillation at most
\(L_D=2\log\cosh(2\beta E_D)\). Applying the symmetric-entropy bound and then accounting for the two different allocation weights in (13) gives

\[
\mathcal R_D\le L_D[1+\operatorname{TV}(p_0,p_1)]
\le4\log\cosh(2\beta E_D)\le8\beta E_D.
\tag{20}
\]

A direct comparison of the full physical marginal is sharper:

\[
\boxed{\quad
J(P_0^D,P_1^D)
\le2\sum_{a\in D}|h_a^1-h_a^0|
+2\log\cosh(2\beta E_D).
\quad}
\tag{21}
\]

To verify (21), the variable part of the log likelihood ratio is
\(\sum_{a\in D}(h_a^0-h_a^1)\alpha_a+\log(M_0/M_1)\). Its oscillation is bounded by the right side. These statements pass from finite free folded graphs to the actual canonical marginals for fixed finite \(D\), using local convergence and strictly positive finite probabilities.

For a physical slice window \(D=\{0\le r\le R,-M\le y\le M,z=0\}\), with \(M\ge1\), the line-shift contribution in (21) is only \(4\beta\), but

\[
E_D=2(R+1)(2M+1)+(2M+1)+2(R+1).
\]

The two longitudinal cut faces already contain \(2|D|\) edges. Consequently this rigorous full-spin bound grows with the \(y\) window and does not turn the allocation's polynomial affinity bound into a full-spin or Perron bound.

## Where orientation information remains

There is an exact graphical form of the remaining information on every finite free folded graph. Given the complete allocation, sample the two free ferromagnetic FK systems at coupling \(2\beta\) on its color domains. Assign one independent fair root sign to each FK cluster. On an observed set \(D\), the conditional physical spin law depends only on \(\alpha_D\) and on the partition of \(D\) induced by those color clusters. The root-sign kernel from this pair to the observed spins is common to the two rung fields.

Therefore data processing bounds full observed spin entropy by the entropy of the allocation together with this cluster partition, in the useful direction. A cluster that meets \(D\) at only one vertex carries no relative orientation information among observed spins. Changes of the trace partition, which merge or split groups of at least two observed vertices, are the relevant missing part.

The annealed probability that two sites lie in one color-FK cluster is \(S(a,b)+T(a,b)=L_h(a,b)\), the normalized original intralayer spin correlation. For the critical fold it is bounded by \(G_c\). This fact does not yet bound the change of the trace partition between coupled allocation domains. In particular, a two-contact event need not consist of independent arms, and comparison through hybrid color domains must retain its normalization. The present work obtains no such entropy estimate.

The controlled result of this note is the actual energy susceptibility (4), the logarithmic full physical-slice Fisher response (7), and the conditional-color bounds (14)–(21). The subsequent decoupling and tilted-plane theorems add shrinking-amplitude convergence and polynomial unit-strength finite-segment affinity. A positive entire-line physical overlap and the vector's second inverse-gap endpoint still require further information. No continuum Ward generator or non-Gaussian bulk conclusion is inferred.

## Review

The energy domination (2), its finite-strip scope, the Fisher identity, logarithmic constant, and both limit passages were independently checked; a second algebra audit reached the same conclusion. The conditional-color local bound, entropy decomposition, exact cube kernel, and exterior-boundary residual received separate independent checks. Both reviewers then approved the written formulas (1)–(21); their requested explicit finite-free scope for the exterior and trace-partition arguments was incorporated. The L-shaped physical-order obstruction has its own linked review. The short reverse comparison (4a)–(4b) additionally uses the previously reviewed positive-measure decomposition and (2). The proof imports no unproved conditional-color mixing estimate at coupling \(2\beta_c\).
