# Native decoration gluing and its critical obstruction

Date: 2026-10-06. This bounded investigation follows complete reading of the unit entry and both input documents. It examines spatial gluing after the two sourced odd graphs have been exposed, independently of the occupation-identity route. It proves an exact corridor estimate and an obstruction to a uniform conditional gluing step in full cubic boxes at the actual three-dimensional critical coupling. It gives no positive lower bound for the source-averaged critical intersection probability.

The obstruction is narrow: its parity sector has exponentially small probability. It therefore rules out a uniform statement over exposed parity sectors, not an annealed crossing argument that proves typical sectors have better geometry.

## Exact conditional bridge law

Use the original experiment from [native-pairing.md](native-pairing.md): draw independent ordered pairs with law `w_a w_b G(a,b)/V`, then independent currents with those sources. Let `eta_1,eta_2` be their odd edge sets, `C_1,C_2` their individually marked odd components, and

\[
t=\tanh\beta,\qquad q=t^2,\qquad
\delta=P(a\leftrightarrow c\text{ in }\operatorname{supp}(n_1+n_2)),
\qquad \theta=P(C_1\cap C_2\ne\varnothing).
\tag{1}
\]

For an even current edge, conditional on its parity,

\[
P(n_e=0\mid n_e\text{ even})=\frac1{\cosh\beta}.
\]

Conditional multiplicities are independent over edges and currents: the source constraint has already been imposed by their parities. An edge odd in either color is certainly occupied in the union. An edge even in both colors is occupied with probability

\[
1-\operatorname{sech}^2\beta=\tanh^2\beta=q.
\]

Consequently there is the exact joint representation

\[
\boxed{\operatorname{supp}(n_1+n_2)=\eta_1\cup\eta_2\cup\omega_q,}
\tag{2}
\]

where `omega_q` is independent Bernoulli bond percolation, independent of the entire sourced parity experiment. Its values on edges already occupied by the parities are irrelevant. This is a derivation from the current weights, not an independent-percolation approximation to the odd graphs.

Equation (2) is first a finite-volume statement. The finite-source free-current limits used in [native-pairing.md](native-pairing.md#passage-to-actual-infinite-currents) preserve this joint law on every finite edge set. Thus the same construction is valid for the actual infinite-volume critical experiment. The inherited no-escape argument and current identity identify its connection probability with the specified critical fourth defect.

After exposing the parities, choose a finite measurable family of paths `P_j` joining `C_1` to `C_2`. Write

\[
F_j=E(P_j)\setminus(\eta_1\cup\eta_2),\qquad m_j=|F_j|.
\]

Require the sets `F_j` to be pairwise disjoint; the paths may share edges already occupied by the parities. Opening every edge of any one `F_j` gives physical meeting. The corresponding events are independent conditional on the parities. Hence

\[
\delta\ge
E\left[1-\prod_j(1-q^{m_j})\right],
\qquad
\boxed{\theta\ge\frac23
E\left[1-\prod_j(1-q^{m_j})\right].}
\tag{3}
\]

The second inequality uses the proved source-averaged pairing theorem, with its original endpoint weights. A zero-length or fully parity-occupied path has `m_j=0` and contributes one. An empty path family contributes zero.

In particular, if `D=dist(C_1,C_2)` is lattice graph distance, choose a shortest path, for which `m_1<=D`. This yields

\[
\boxed{\theta\ge\frac23E[q^D]
\ge\frac23q^r P(D\le r).}
\tag{4}
\]

Equation (4) gives a useful fixed-distance gluing estimate, but its constant decays exponentially in a growing gluing radius. More generally, a sufficient native geometric estimate is that some such family satisfies

\[
P\left(\sum_jq^{m_j}\ge c_0\right)\ge p_0>0
\tag{5}
\]

uniformly in the source scale. Then `theta >= (2/3)p_0(1-exp(-c_0))`. No estimate of the form (5) is proved here. Unlike a count of coarse crossings, (5) retains the number of missing edges along each proposed connector; unmarked odd components can supply already occupied portions of those connectors.

## Decoration reach at the critical coupling

The decorations in (2) are strictly subcritical by an elementary path count; no estimate of the numerical three-dimensional critical temperature is needed. Ferromagnetic comparison with an embedded square lattice gives

\[
\beta_c(\mathbb Z^3)\le\beta_c(\mathbb Z^2)
=\tfrac12\log(1+\sqrt2).
\]

For the last equality, a primary proof is V. Beffara and H. Duminil-Copin, [Smirnov's fermionic observable away from criticality, arXiv:1010.0526v3](https://arxiv.org/abs/1010.0526v3). Thus, at the actual three-dimensional critical coupling,

\[
q\le(\sqrt2-1)^2=3-2\sqrt2,
\qquad \rho:=5q\le15-10\sqrt2<1.
\tag{6}
\]

There are at most `6*5^(ell-1)` self-avoiding lattice paths of length `ell>=1` starting at a specified vertex. For two finite vertex sets `A,B` at distance at least `r>=1`, a union bound therefore gives

\[
\boxed{
P_q(A\leftrightarrow B)
\le\frac65|A|\frac{\rho^r}{1-\rho}.}
\tag{7}
\]

The event in (7) uses Bernoulli edges alone. It is not an upper bound for connections that exploit arbitrary unmarked odd components.

For a region containing `O(N^3)` vertices, the same path count shows that the probability that any vertex there begins a Bernoulli open self-avoiding path of length at least `r` is at most `C N^3 rho^r`. Thus the independent decorations have at most logarithmic reach near a polynomial-size box with high probability. This does not restrict the diameter of an alternating chain of odd components and short decoration links.

## An exact native critical sector

Let `H_N` be the full induced cubic box

\[
H_N=[-N,2N]^3\cap\mathbb Z^3
\]

with free boundary and every nearest-neighbor coupling equal to `beta_c(Z^3)`. Put

\[
\begin{aligned}
a&=(0,0,0),& b&=(0,0,N),\\
c&=(N,0,0),& d&=(N,0,N).
\end{aligned}
\]

Let `gamma_1` and `gamma_2` be the straight vertical edge paths from `a` to `b` and from `c` to `d`. Each has `N` edges, their vertex-set distance is `N`, all four source separations are at least `N`, and the paths lie a distance at least `N` from the outer box boundary. Both cross the same central slab `0<=z<=N` from bottom to top.

Condition on the specified ordered endpoint pairs and on

\[
\eta_1=\gamma_1,\qquad\eta_2=\gamma_2
\tag{8}
\]

throughout `H_N`. This is a legitimate positive-probability parity sector of the exact sourced critical model on a full cubic box; no lattice edges have been deleted or weakened.

Since there are no other occupied odd edges, every connection in `gamma_1 union gamma_2 union omega_q` contains a Bernoulli path from one of the `N+1` vertices of `gamma_1` to `gamma_2`. To see this, follow a connection until its first visit to `gamma_2`, take its last preceding visit to `gamma_1`, and erase loops from the intervening segment. Every edge of that segment is a Bernoulli edge and its length is at least `N`. Therefore (7) proves

\[
P(a\leftrightarrow c\mid(8))
\le\frac65(N+1)\frac{\rho^N}{1-\rho}
\longrightarrow0.
\tag{9}
\]

For comparison there are `N+1` edge-disjoint straight horizontal connectors, one at every height `z=0,...,N`, each containing `N` Bernoulli edges. Hence the exact same conditional probability also obeys

\[
1-(1-q^N)^{N+1}
\le P(a\leftrightarrow c\mid(8)).
\tag{10}
\]

Equations (9)–(10) fully locate this conditional gluing mechanism at an exponentially small scale. In particular, knowing that two exposed marked odd paths cross the same macroscopic slab, have four separated sources, and stay far from the outer boundary cannot provide a uniform positive chance of connecting them by the remaining even decorations. The direct odd intersection on this particular exposed sector is of course zero.

### Original source-weight check

Choose one fixed nonnegative compact smooth `f`, positive on `[0,1]^3` and supported inside `(-1,2)^3`, and let `w_x=f(x/N)`. These are the prescribed macroscopic source weights. Define the high-temperature partition sums

\[
\mathcal Z_A(H_N)=\sum_{\partial\eta=A}t^{|\eta|},
\qquad V_{N,H}=E_{H_N}\left(\sum_xw_x\sigma_x\right)^2.
\]

Since `G(a,b)=mathcal Z_{a triangle b}/mathcal Z_empty`, the joint law of one ordered pair and its parity graph is exactly

\[
P(a,b,\eta)
=\frac{w_aw_b\,t^{|\eta|}}
{V_{N,H}\mathcal Z_\varnothing(H_N)}
1_{\{\partial\eta=a\triangle b\}}.
\]

Thus the event specifying the four labels above and (8) has probability

\[
\boxed{
\frac{w_aw_bw_cw_d\,t^{2N}}
{V_{N,H}^2\mathcal Z_\varnothing(H_N)^2}>0.}
\tag{11}
\]

The probability in (11) is not bounded below uniformly in `N`. Indeed `V_{N,H}>=sum_x w_x^2>=cN^3`, by nonnegative correlations and the positive plateau, and `mathcal Z_empty>=1`. Its mass is at most `C N^(-6)t^(2N)`. Therefore this sector cannot refute a positive annealed critical meeting probability. It only refutes a proposed uniform conditional decoration step. No infinite-volume event requiring every exterior parity edge to vanish is used.

## What remains for an annular argument

An annular proof could still resample the odd graphs, use their many unmarked components, or prove (5) on a set of original source-law probability bounded away from zero. The calculation above does not rule out any of those mechanisms. It does show why independent even decorations alone cannot fill a macroscopic gap merely because both tagged paths cross a coarse cell.

There is a separate exact bookkeeping requirement when odd edges outside a block are exposed. If the original source set is `A` and the exposed exterior subgraph is `eta_out`, the unexposed interior graph has boundary

\[
S=(A\triangle\partial\eta_{\mathrm{out}})\cap V(\text{block}),
\]

and its conditional weight is proportional to `t^{|eta_in|} 1_{partial eta_in=S}`. The set `S` can have arbitrarily many boundary terminals. Exterior connections also determine which terminal groups belong to the marked components. Consequently the conditional block law is generally a many-source parity law with marked exterior wiring. It is not automatically another two-source experiment with endpoint weights `w_u w_v G(u,v)/V`. Applying the source-averaged pairing theorem anew at each annulus requires an argument retaining this boundary information and the changed source weights.

The next substantive estimate would therefore concern the annealed geometry or these boundary-conditioned parity laws. The occupation route and the present decoration route have not supplied that estimate. No part of the original full-limit, non-Gaussianity, or conformal conclusion is established by this note.

## Provenance and review

The current parity decomposition and decoration coefficients are elementary standard current facts; they also appear in the inherited [even-bridge analysis](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/even-bridge-contact.md), which concerns a different accepted-packing adjacency law and pair-separating bridges. Here the direct corridor bound uses the new [two-thirds theorem](native-pairing.md), and the obstruction keeps the full cubic graph and the actual critical coupling. The only additional external quantitative input is the exact square-lattice critical point cited above. The [independent review](native-crossing-review.md) checks the conditional law, connector estimate, critical path count, exact sector weight, infinite-volume dependency, and changed annular source law. The coordinator also checked the displayed finite derivations. No finite scan or simulation is used.
