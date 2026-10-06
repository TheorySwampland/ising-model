# Finite-deletion IIC amplitudes: a potential bound, positivity, and the history correction

Research date: 2026-10-06 UTC. Author: amplitude_batch15, unit 3.3.2. This is a separate addendum to the frozen `batch15-amplitude-first-exit-flux.md`; its bytes are unchanged. All native assertions concern the critical, zero-field, infinite-volume free nearest-neighbor Ising state on Z3. The original pure-power, all-mesh, non-Gaussian conformal-limit problem remains open.

## 1. Definitions and input boundary

Write J=beta_c, t=tanh J, and G(x-y)=<sigma_x sigma_y>. If K is a finite set of lattice edges, G^K is the free infinite-volume two-point function after setting exactly those couplings to zero. Put

\[
a_K(x)=\lim_{|z|\to\infty}\frac{G^K(x,z)}{G(x-z)}
=\frac{\mu_{x\infty}(n_e=0\ \forall e\in K)}
 {\mu_\varnothing(n_e=0\ \forall e\in K)}\in[0,1].
\tag{DP1}
\]

The denominator is positive. Its exact interpretation, the existence of this fixed-K limit, and the unchanged bulk normalization are proved in PF18--PF20 of the companion manuscript from ordinary-current local IIC convergence. No IIC for the inhomogeneous deleted graph is assumed. Limits at different fixed roots can be compared because the native fixed-shift ratio is

\[
G(z-u)/G(z-v)\longrightarrow1
\quad(|z|\to\infty)
\tag{DP2}
\]

for every fixed u,v. We use the native infrared upper bound

\[
G(y)\le \frac{C_{\rm IR}}{1+\|y\|_\infty},\qquad C_{\rm IR}\ge1.
\tag{DP3}
\]

One further finite-volume input is the zero-field fourth-point inequality

\[
\langle\sigma_x\sigma_z\sigma_u\sigma_v\rangle
-G(x,z)G(u,v)
\le G(x,u)G(z,v)+G(x,v)G(z,u).
\tag{DP4}
\]

It holds for arbitrary nonnegative couplings, including zero couplings and disconnected graphs. For four distinct sites it is exactly the nonpositivity of the fourth Ursell function, as given by the switching representation in Aizenman--Duminil-Copin, arXiv:1912.07973v4, (3.6)--(3.11). Coincident labels are also allowed: sigma_x squared equals one, and the fourth Ursell function then reduces to a nonpositive product (for example U4(x,x,u,v)=-2G(x,u)G(x,v)). The finite current switching identity underlying this statement is independent of dimension. GKS gives the nonnegative lower bound for the covariance on the left of (DP4).

## 2. Uniform finite-deletion potential bound

**Proposition.** For every pair of finite edge sets K subset L and every x,

\[
\boxed{\quad
0\le a_K(x)-a_L(x)
\le J\sum_{\{u,v\}\in L\setminus K}
  [G(x-u)+G(x-v)].
\quad}
\tag{DP5}
\]

In particular, a_emptyset(x)=1 and

\[
0\le1-a_K(x)\le
\min\!\left\{1,
J\sum_{\{u,v\}\in K}[G(x-u)+G(x-v)]\right\}.
\tag{DP6}
\]

**Proof.** First use a genuine finite free graph Gamma containing K, L, x and z. Keep the edges in K absent. Remove the edges in L minus K one at a time, interpolating the selected edge coupling s from J to zero. For e={u,v}, direct differentiation of the finite spin expectation gives

\[
\partial_s G_s(x,z)
=\langle\sigma_x\sigma_z\sigma_u\sigma_v\rangle_s
 -G_s(x,z)G_s(u,v).
\tag{DP7}
\]

This derivative is nonnegative by GKS and is at most the right side of (DP4). Every interpolated coupling is at most the original critical coupling, so GKS bounds each two-point factor above by the corresponding undeleted G_Gamma. Integrating over s and summing the removed edges proves

\[
0\le G_\Gamma^K(x,z)-G_\Gamma^L(x,z)
\le J\sum_{\{u,v\}\in L\setminus K}
[G_\Gamma(x,u)G_\Gamma(z,v)
 +G_\Gamma(x,v)G_\Gamma(z,u)].
\tag{DP8}
\]

This finite inequality requires no infinite-volume differentiation. At fixed K,L,x,z, free exhaustion gives the same inequality in the prescribed native state and its finite deletions. Divide by the positive G(x-z), and then send z to infinity with all other objects fixed. Equations (DP1)--(DP2), in a finite sum, give (DP5). Applying K=emptyset gives (DP6), including its trivial probability bound. QED.

If d(x,K) is the minimum infinity distance from x to an endpoint of an edge in K, (DP3) yields

\[
0\le1-a_K(x)\le
\min\{1,\ 2JC_{\rm IR}|K|/(1+d(x,K))\}.
\tag{DP9}
\]

Consequently a_K(x) tends to one as x goes to infinity, for every fixed finite K. More quantitatively, if all endpoints of K lie in Lambda_(n+1) and ||x||_infinity=R>n+1,

\[
1-a_K(x)\le
\frac{2JC_{\rm IR}|K|}{R-n}.
\tag{DP10}
\]

These estimates are uniform over every such finite K. They are statements about the already constructed far-endpoint amplitudes; they do not exchange a growing-K limit with the endpoint limit in (DP1).

## 3. Exact positivity criterion and native cubic branches

**Proposition.** The amplitude a_K(x) is positive if and only if x belongs to an infinite connected component of the deterministic graph Z3 minus K.

If the component is finite, then G^K(x,z)=0 for every z outside it: the independent finite component has zero magnetization by its zero-field spin-flip symmetry. Thus a_K(x)=0.

For the converse, choose y in the same infinite component with d(y,K) large enough that (DP9) gives a_K(y)>=1/2. Such a y exists because an infinite subset of the lattice is unbounded and K is finite. Choose a finite simple surviving path gamma from x to y of length ell. GKS, applied to sigma_x sigma_y and sigma_y sigma_z, gives

\[
G^K(x,z)\ge G^K(x,y)G^K(y,z).
\tag{DP11}
\]

Setting all other couplings to zero leaves the free path model, whose endpoint correlation is t^ell. Domain/coupling monotonicity therefore gives G^K(x,y)>=t^ell. Divide (DP11) by G(x-z), use (DP1)--(DP2), and obtain

\[
a_K(x)\ge t^{\ell}a_K(y)\ge\tfrac12 t^{\ell}>0.
\tag{DP12}
\]

This is a surviving-path proof, not a finite-energy claim about a conditioned current measure.

For the first-exit backbone of the companion manuscript, take S=Lambda_n. Every tested edge in K_delta lies in E(S) union partial_E S, so

\[
|K_\delta|\le M_n:=6(n+1)(2n+1)^2.
\tag{DP13}
\]

Indeed there are 6n(2n+1)^2 internal edges and 6(2n+1)^2 boundary edges. At the first outside endpoint v_delta, exactly one coordinate is plus or minus (n+1). Continue along that outward coordinate. Every edge of this ray has both endpoints outside S and is untested, hence survives every K_delta. At distance ell along the ray from v_delta, the distance to every endpoint of K_delta is at least ell. Let

\[
\ell_n=\left\lceil4JC_{\rm IR}M_n\right\rceil.
\tag{DP14}
\]

Equation (DP9) gives a_(K_delta)(y)>=1/2 there, and the surviving segment gives the uniform native lower bound

\[
\boxed{\quad a_{K_\delta}(v_\delta)
\ge\tfrac12t^{\ell_n}>0.\quad}
\tag{DP15}
\]

Thus every admissible finite first-exit prefix of a cube has strictly positive mass under the exact IIC branch law pi_S(delta)=r(delta)a_(K_delta)(v_delta). The earlier allowance for zero branch masses remains necessary for general finite sets S whose complement has bounded components. The exponential cubic cost in (DP15) is only a uniform lower bound; no useful scale contraction is inferred from it.

## 4. Single-edge deletion after an existing history

For an edge e={u,v} not in K, its coupling in the K-deleted graph is still J. Reweighting that edge to zero gives, for z distinct from u and v,

\[
G^{K\cup\{e\}}(v,z)
=\frac{G^K(v,z)-tG^K(u,z)}{1-tG^K(u,v)}.
\tag{DP16}
\]

The denominator is at least 1-t>0. This is the finite spin identity obtained by multiplying by exp(-J sigma_u sigma_v)=cosh J(1-t sigma_u sigma_v), followed by the same fixed free exhaustion. Dividing by the undeleted far covariance and using (DP1)--(DP2) proves

\[
\boxed{\quad
a_{K\cup\{e\}}(v)
=\frac{a_K(v)-t a_K(u)}{1-tG^K(u,v)}.
\quad}
\tag{DP17}
\]

When a_K(v)>0, the undeleted edge joins u and v in the same infinite component, so a_K(u)>0 by the preceding proposition. Nonnegativity of (DP17) and of its version with u,v exchanged gives

\[
t\le \frac{a_K(u)}{a_K(v)}\le t^{-1}.
\tag{DP18}
\]

If both endpoint components remain infinite after deleting e, both inequalities are strict by the positivity criterion. When K is empty, a_K(u)=a_K(v)=1 and (DP17) is the homogeneous last-edge factor (1-t)/(1-tG(e_1)) used in PF16--PF17. After a nonempty history, the factor also depends on a_K(u)/a_K(v) and G^K(u,v). Repeating the homogeneous constant is therefore not the exact recursion.

## 5. What the bound contributes to scale transfer

For an old first-exit deletion from Lambda_n, its support has at most M_n=O((n+1)^3) edges. At any later root x with R=||x||_infinity>=2(n+1), (DP10) gives

\[
\sup_{K\subset E(\Lambda_n)\cup\partial_E\Lambda_n}
 [1-a_K(x)]\le C\frac{(n+1)^3}{R}.
\tag{DP19}
\]

Thus the amplitude of an old finite deletion is close to one at roots satisfying (n+1)^3/R -> 0. In particular n<=R^delta gives a power-small bound for every delta<1/3. This is a native Ising estimate with a deterministic finite-history cost. It does not require a hypothesis on the critical exponent.

The retained-history exit kernel in PF30--PF31 contains a_(K union K_eta)(w), where K_eta includes the new path and its tested edges. Estimate (DP19) controls a_K(w), which contains only the old deletion. The monotone inequality a_(K union K_eta)(w)<=a_K(w) has the direction that leaves the new loss uncontrolled. Neither (DP19) nor (DP17) bounds the conditional distribution of the whole added history, its boundary-root response, or a comparable-scale error. A scalar quasi-multiplicativity or a summable correction for the centered amplitude primitive is therefore not established.

## 6. Read scopes, provenance, and review status

The exact prior inputs and source identities are in `batch15-amplitude-sources.json`, and the full PF manuscript is frozen at SHA256 `4190d50403616063c2a45bc2816fdaeb56f40dd59e05658a01e5a977cdb2a694` (24538 bytes, Git blob `a357ff0c805537def97466337fc055883bb03897`). Its PF18--PF20 provide (DP1), and its fully audited spectral and native covariance inputs provide (DP2)--(DP3). The new primary-source read was the finite switching formula and Ursell representation in ADC v4, (3.6)--(3.11), accessed at https://arxiv.org/html/1912.07973v4 on 2026-10-06; it repeats previously retained finite switching material. The new derivative bound is proved from that inequality here, and no four-dimensional limiting claim is used.

The author derived the potential bound after the main manuscript froze, while independently checking how a finite old deletion could disappear at a remote new root. Root had earlier suggested the IIC zero-cylinder representation underlying (DP1); the coupling-interpolation bound, positivity classification and explicit outward-ray estimate in this addendum are the author's subsequent deductions. Root and the radial reviewer have been asked to check these new bytes separately. No mathematical executable, current cutoff, numerical experiment or simulation was run. All writes remain in the assigned staging area outside the repository.
