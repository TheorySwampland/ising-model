# Native component mass under edge attenuation

Date: 2026-10-06. Author: Lacia, native-geometry route, with an independent derivation from the pairing route. This note proves a finite Laplace-transform bound for the original single sourced parity component. A deterministic source-variance drop under a specified edge attenuation then gives a lower quantile of that component's mass. The result strengthens the mean response calculation in native-capacity.md, but no critical variance drop at the required growing scale is established here.

## Original law and perturbation

Let \(H=(\mathcal V,E)\) be a finite free zero-field pair ferromagnet with finite couplings \(K_e\ge0\), and set \(t_e=\tanh K_e\). Fix the same nonzero nonnegative source \(w\) throughout:

\[
M_w=\sum_xw_x\sigma_x,\qquad V_H(1)=\mathbb E_H M_w^2>0.
\]

For a vertex set \(S\), write

\[
Z_S^{\mathrm{ev}}(s)
=\sum_{\substack{\eta\subset E(H[S])\\\partial\eta=\varnothing}}
\prod_{e\in\eta}t_e(s),
\qquad Z_\varnothing^{\mathrm{ev}}(s)=1.
\]

Choose a deterministic edge set \(F\subset E\), and define

\[
t_e(s)=
\begin{cases}
s\,t_e,&e\in F,\\
t_e,&e\notin F,
\end{cases}
\qquad
K_e(s)=\operatorname{arctanh}t_e(s),
\qquad 0\le s\le1.
\tag{1}
\]

Thus the attenuation multiplies the high-temperature edge parameter \(t_e\), not the coupling \(K_e\). Let \(V_H(s)\) be the variance of the unchanged source in this deterministic perturbed Ising model. No source weights or endpoints are removed in (1).

Under the original law at \(s=1\), choose ordered endpoints \(a,b\) with probability

\[
\frac{w_aw_bG_H(a,b)}{V_H(1)},
\]

and then draw a parity graph \(\eta\) with boundary \(a\triangle b\) and weight \(\prod_{e\in\eta}t_e\). Let \(C\) be its occupied component containing the marked \(a\), and write \(Q_w^{\mathrm{odd}}\) for this law, as in the native parity definition. If \(a=b\), its marked component is retained even though the parity boundary is empty.

Keep both the vertex set and the occupied edges of \(C\), and define

\[
M_F(C)=|E(C)\cap F|.
\tag{2}
\]

Every expectation of \(M_F\) below uses this original single sourced parity law. No sourceless current is added to its component.

## Finite Laplace comparison

The claimed distributional inequality is

\[
\boxed{\qquad
\mathbb E_{Q_w^{\mathrm{odd}}}s^{M_F}
\le \frac{V_H(s)}{V_H(1)},
\qquad 0\le s\le1.
\qquad}
\tag{3}
\]

At \(s=0\), use \(0^0=1\), so the left side is the probability that the native component uses no edge of \(F\). At \(s=1\), equality holds.

For the proof, put

\[
J_S(s)=\frac{Z_S^{\mathrm{ev}}(s)}{Z_S^{\mathrm{ev}}(1)},
\qquad
J_H(s)=J_{\mathcal V}(s).
\tag{4}
\]

The key domain comparison is

\[
J_S(s)\ge J_H(s)
\qquad(S\subseteq\mathcal V,\ 0\le s\le1).
\tag{5}
\]

Here \(F\) is always restricted to the edges surviving in the indicated induced graph.

### Sourceless edge occupation

For an edge \(e=uv\) with current high-temperature parameter \(t\in(0,1)\), let \(g_0\) be the spin correlation between \(u,v\) after deleting that edge. Splitting its even-parity partition according to whether \(e\) is occupied gives

\[
\mathbb P^{\mathrm{ev}}(e\in\eta)
=\frac{t g_0}{1+t g_0}.
\]

The elementary one-edge Ising identity is \(G(u,v)=(t+g_0)/(1+t g_0)\). Consequently

\[
\mathbb P^{\mathrm{ev}}(e\in\eta)
=\frac{t\,[G(u,v)-t]}{1-t^2}.
\tag{6}
\]

At the same value of \(t\), this expression increases with \(G(u,v)\). GKS therefore shows that an edge's sourceless parity occupation cannot decrease when the induced graph containing it is enlarged, with the same surviving couplings. Edges removed from the smaller graph contribute zero there and a nonnegative occupation in the larger graph.

For \(0<s\le1\), differentiating the finite parity partition gives

\[
\frac{d}{ds}\log Z_S^{\mathrm{ev}}(s)
=\frac1s\sum_{e\in F\cap E(H[S])}
\mathbb P_{S,s}^{\mathrm{ev}}(e\in\eta).
\tag{7}
\]

Apply the preceding domain comparison at each \(s>0\). The derivative of \(\log J_S-\log J_H\) is nonpositive. Its value at \(s=1\) is zero, so integration from \(s\) to \(1\) gives (5). Zero original edge parameters cause no difficulty, since those occupations vanish. Continuity gives the statement at \(s=0\).

### Marked-component factorization

Condition on the detailed original marked component \(C\), and let \(S(C)\) be its vertex set. Every crossing edge is absent. Both source marks lie in \(S(C)\), including the coincident-mark case, and the exterior parity graph is an unrestricted sourceless graph on \(H\setminus S(C)\).

Attenuating (1) therefore multiplies the internal weight of this detailed component by exactly \(s^{M_F(C)}\), and its summed exterior weight by \(J_{\mathcal V\setminus S(C)}(s)\). Summing over the original marked-component law gives the exact reweighting identity

\[
\boxed{\qquad
\frac{V_H(s)}{V_H(1)}
=
\frac{
\mathbb E_{Q_w^{\mathrm{odd}}}
\left[s^{M_F(C)}
J_{\mathcal V\setminus S(C)}(s)\right]}
{J_H(s)}.
\qquad}
\tag{8}
\]

Equivalently, before dividing by \(J_H(s)\), both sides count the ratio
\(Z_H^{\mathrm{ev}}(s)V_H(s)/
[Z_H^{\mathrm{ev}}(1)V_H(1)]\).
There is no extra endpoint normalization: the source factors \(w_aw_b\) are the original ones in both sums.

Substitute (5) into (8) to obtain (3). The empty exterior, isolated marked vertices, repeated endpoints, disconnected graphs, and zero coupling values are all included. The proof uses domain monotonicity only for the sourceless parity partition; it does not assert stochastic monotonicity of the sourced marked component under coupling changes.

## Quantile certificate

Write \(r(s)=V_H(s)/V_H(1)\). For \(0<s<1\) and any integer \(m\ge1\),

\[
\mathbb E s^{M_F}
\ge s^{m-1}\mathbb P(M_F<m).
\]

Thus (3) gives a directly evaluable lower-tail certificate:

\[
\boxed{\qquad
\mathbb P_{Q_w^{\mathrm{odd}}}(M_F\ge m)
\ge \left[1-r(s)s^{-(m-1)}\right]_+.
\qquad}
\tag{9}
\]

At \(s=0\), the corresponding statement is

\[
\mathbb P(M_F\ge1)\ge1-r(0).
\tag{10}
\]

A useful scale form avoids choosing an integer threshold. Suppose

\[
\frac{V_H(1-\epsilon)}{V_H(1)}\le1-c,
\qquad 0<\epsilon\le1,\quad 0<c<1.
\tag{11}
\]

Then (3) implies
\(\mathbb E[1-(1-\epsilon)^{M_F}]\ge c\).
Since \(1-(1-\epsilon)^k\le\min(\epsilon k,1)\) for every nonnegative integer \(k\), writing \(q=\mathbb P(M_F\ge c/(2\epsilon))\) gives

\[
c\le\frac c2(1-q)+q.
\]

Therefore

\[
\boxed{\qquad
\mathbb P_{Q_w^{\mathrm{odd}}}
\left(M_F\ge\frac{c}{2\epsilon}\right)
\ge\frac{c}{2-c}.
\qquad}
\tag{12}
\]

The event with a noninteger threshold has its ordinary integer-valued interpretation. This is a probability bound for the original native component. A mean lower bound alone would allow all the mass to lie in rarer and rarer large components; (12) excludes that possibility whenever the explicit variance-drop hypothesis holds.

If \(F\) consists of the internal nearest-neighbor edges of a cubic-lattice vertex region \(D\), then \(M_F\le3|C\cap D|\). In that case (12) also gives

\[
\mathbb P_{Q_w^{\mathrm{odd}}}
\left(|C\cap D|\ge\frac{c}{6\epsilon}\right)
\ge\frac{c}{2-c}.
\tag{13}
\]

## Infinitesimal response

Both sides of (3) equal one at \(s=1\). Taking their left derivatives there yields

\[
\mathbb E_{Q_w^{\mathrm{odd}}}M_F
\ge \frac{V_H'(1)}{V_H(1)}
=
\frac1{V_H(1)}
\sum_{e=uv\in F}
\frac{t_e}{1-t_e^2}
\operatorname{Cov}_H(M_w^2,\sigma_u\sigma_v).
\tag{14}
\]

The derivative sign follows directly by subtracting each side of (3) from one and dividing by \(1-s\). The coupling derivative in (14) uses
\(K_e'(1)=t_e/(1-t_e^2)\), in accordance with the \(t\)-attenuation in (1).

For the internal edges of \(D\) with uniform coupling \(\beta\), divide (14) by three and use \(M_F\le3|C\cap D|\). This reproduces the existing bound

\[
\mathbb E|C\cap D|
\ge
\frac{\tanh\beta}{3(1-\tanh^2\beta)}
\frac1{V_H(1)}
\sum_{\substack{e=\{u,v\}\in E\\u,v\in D}}
\operatorname{Cov}_H(M_w^2,\sigma_u\sigma_v)
\]

from the native mean response calculation. Equations (9) and (12) are its additional distributional content: they retain a finite deterministic variance ratio and force a nonvanishing occupation quantile.

## Critical limitation and review

Apply the finite result in genuine outer free boxes at the original critical coupling, with the prescribed source \(w_{N,x}=f(x/N)\). The attenuated model occurs only in the computable comparison \(V_H(s)\); the sampled component and its endpoint law stay at the original coupling. Any proposed critical use must bound that variance ratio in the original outer-box regime, uniformly enough to preserve the specified infinite-volume free state.

If the endpoint law has a fixed positive probability of separation of order \(N\), source connectivity alone already forces order-\(N\) native mass on that event. Thus a new superlinear consequence of (12) requires a fixed fractional variance drop at an attenuation \(\epsilon_N=o(N^{-1})\). The finite Laplace argument alone does not prove that drop. Applying critical two-point scaling directly to the weakened model would be unjustified; a separate response estimate is needed.

To feed the coarse native second-moment criterion in native-capacity.md, a much stronger drop near inverse susceptibility would suffice in its strict power range. It is neither asserted nor expected from the Laplace identity alone. At the power endpoint, that second-moment criterion also retains its stated bubble logarithm. No translation-invariant susceptibility differential inequality has been localized to this finite-source problem in this note.

The subsequent [offcritical susceptibility theorem](../../../critical-3d-ising-conformal-limit-2/msg/native-offcritical-mass.md), with [independent review](../../../critical-3d-ising-conformal-limit-2/msg/native-offcritical-mass-review.md), now supplies such a response estimate for global attenuation. Under the stated critical power envelope and unchanged-source variance lower bound, it proves a fixed fractional variance drop at \(\epsilon_N=A N^{-p}\) for \(1<p<3/2\), or \(A N^{-3/2}\log N\) at the endpoint. Applying this note gives a probability at least one-half of total native edge mass of order \(N^p\), or \(N^{3/2}/\log N\), respectively. This is a conditional global quantile; the mass is not localized, and it does not meet the stronger local susceptibility-scale requirement above.

The [complete independent audit](../../../critical-3d-ising-conformal-limit-2/msg/native-component-laplace-review.md) passed the finite identity, sourceless domain comparison, repeated-mark and zero-strength conventions, derivative sign, both quantile formulas, cubic vertex conversion, and the original critical-scope discussion. The follow-up has its separate review. No positive physical fourth-defect constant, augmentation transfer modulus, or Gaussian exclusion is established.

The later [localized mass corollary](../../../critical-3d-ising-conformal-limit-2/msg/native-localized-mass.md) now combines the global quantile with uniform critical free-box localization. It also proves the corresponding variance drop when every edge of that finite free box is attenuated. This does not supply a drop at the inverse-susceptibility scale, nor a comparison with only the box attenuated inside the infinite critical system. Those stronger local-response questions remain distinct.

The later [local thermal stability theorem](native-thermal-stability.md), with [independent review](../../../critical-3d-ising-conformal-limit-2/msg/native-thermal-stability-review.md), supplies a nonuniform complete-record density and a quantitative continuity statement for compact attenuation in the actual infinite free state. Its defect-dependent window controls both variance and native-record total variation, then transfers full spin-field laws through the inherited FK coupling. It does not supply the stronger local variance drop discussed above.
