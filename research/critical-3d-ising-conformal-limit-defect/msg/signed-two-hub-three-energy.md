# Signed three-energy bound on a two-hub graph

Research date: 2026-10-08. The signed Gaussian-triangle bound for three actual edge energies holds on every graph formed by internally vertex-disjoint paths between two hubs. The couplings may be arbitrarily frustrated and inhomogeneous, and the number of independent cycles is unrestricted. This excludes the basic theta and diamond mechanism as a source of counterexamples. It does not settle a general graph with several cycles.

The proof uses conditional independence at the two hubs, positive-reference path lower bounds, and the already proved [signed unicyclic theorem](signed-cycle-three-energy.md). No numerical scan or finite enumeration is used.

## Statement

Let a finite simple graph be the union of paths \(P_1,\ldots,P_m\) joining distinct hubs \(s,t\), with disjoint interiors. Give its edges finite real couplings \(\kappa_h\) and free zero-field boundary. Let \(J_h\ge|\kappa_h|\) be a finite ferromagnetic reference.

For three actual probe edges \(e_i=(x_i,y_i)\), define the eight labeled Gaussian triangle contractions

\[
\mathcal T_J(e_1,e_2,e_3)
=
\sum_{\substack{(a_i,b_i)=(x_i,y_i)\ \mathrm{or}\ (y_i,x_i)\\i=1,2,3}}
G_J(b_1,a_2)G_J(b_2,a_3)G_J(b_3,a_1).
\tag{1}
\]

Then

\[
\boxed{
\left|\operatorname{cum}_\kappa(E_{e_1},E_{e_2},E_{e_3})\right|
\le\mathcal T_J(e_1,e_2,e_3),
\qquad E_h=\sigma_{h_-}\sigma_{h_+}.
}
\tag{2}
\]

Repeated probes are already covered on any graph by the existing repeated-probe argument. It therefore suffices to treat three distinct edges. Reference edges outside the path graph may be added afterward by ferromagnetic monotonicity of each propagator in (1).

## Hub conditioning

Orient every path from \(s\) to \(t\), and put

\[
Q=\sigma_s\sigma_t,\qquad q=\langle Q\rangle_\kappa,
\qquad z_h=\tanh\kappa_h.
\]

Conditional on the two hub spins, the paths are independent. Their energy laws depend only on \(Q\), by simultaneous spin reversal on a path. Hence their energy families remain conditionally independent given \(Q\).

If \(p_r=\prod_{h\in P_r}z_h\), integrating each path yields a factor proportional to \(1+p_rQ\). Thus

\[
q=\tanh\left(\sum_r\operatorname{atanh}p_r\right).
\tag{3}
\]

The positive comparison has \(p_r^+=\prod_{h\in P_r}\tanh J_h\ge|p_r|\), and

\[
|q|\le q_+:=G_J(s,t).
\tag{4}
\]

For a probe edge \(e\) on one path, write

\[
z=\tanh\kappa_e,\qquad
r=\prod_{h\in P\setminus\{e\}}\tanh\kappa_h.
\]

Its conditional mean is

\[
\begin{aligned}
\mathbb E_\kappa[E_e\mid Q]
&=\frac{z+rQ}{1+zrQ}
=A_e+B_eQ,\\
A_e&=\frac{z(1-r^2)}{1-z^2r^2},
\qquad
B_e=\frac{r(1-z^2)}{1-z^2r^2}.
\end{aligned}
\tag{5}
\]

All denominators are positive at finite couplings, including when any tangent vanishes. In particular,

\[
|B_e|\le|r|.
\tag{6}
\]

## Three different paths

Suppose each probe lies on a different path. Conditional independence and (5) give

\[
\operatorname{cum}_\kappa(E_{e_1},E_{e_2},E_{e_3})
=
B_1B_2B_3\operatorname{cum}(Q,Q,Q)
=
-2q(1-q^2)B_1B_2B_3.
\tag{7}
\]

For each probe, let \(a_i\) be the positive-reference tangent product along its path from \(s\) to the first probe endpoint, and \(b_i\) the corresponding product from the second endpoint to \(t\), excluding the probe edge itself. Empty products are one. Equations (4) and (6) imply

\[
|\operatorname{cum}_\kappa(E_{e_1},E_{e_2},E_{e_3})|
\le2q_+\prod_{i=1}^3a_ib_i.
\tag{8}
\]

Positive-reference GKS gives

\[
G_J(u,v)\ge G_J(u,h)G_J(h,v)
\]

for any intermediate hub \(h\). Ferromagnetic edge addition also bounds each endpoint-to-hub correlation from below by its arm product. Consequently a propagator between two first endpoints is at least the product of their \(a\)-arms, one between two second endpoints is at least the product of their \(b\)-arms, and one between opposite types is at least the two arm products times \(q_+\).

Every matching in (1) uses each of the six arm factors exactly once. Of its eight matchings, six have one opposite-hub join and two have three such joins. One way to check the count is that a matching with three opposite-type pairs is a derangement of the three first endpoints onto the three second endpoints, giving exactly two choices. Thus

\[
\mathcal T_J
\ge (6q_++2q_+^3)\prod_{i=1}^3a_ib_i.
\tag{9}
\]

Together with (8), this proves the stronger bound

\[
|\operatorname{cum}_\kappa(E_{e_1},E_{e_2},E_{e_3})|
\le\frac13\mathcal T_J
\]

in this case. If \(q_+=0\) or an arm product vanishes, the same conclusion follows directly from (8), without division.

## Two probes on one path

Suppose \(e_1,e_2\) lie on one path, in that order from \(s\) to \(t\), and \(e_3\) lies on another. Put

\[
z_1=\tanh\kappa_{e_1},\qquad
z_2=\tanh\kappa_{e_2},\qquad
u=\prod_{h\in P\setminus\{e_1,e_2\}}\tanh\kappa_h,
\qquad p=z_1z_2u.
\]

The two conditional-mean slopes are

\[
B_1=\frac{z_2u(1-z_1^2)}{1-p^2},
\qquad
B_2=\frac{z_1u(1-z_2^2)}{1-p^2}.
\tag{10}
\]

The conditional covariance on that path is

\[
\begin{aligned}
\operatorname{Cov}_\kappa(E_{e_1},E_{e_2}\mid Q)
&=\frac{Qu(1-z_1^2)(1-z_2^2)}{(1+pQ)^2}\\
&=\frac{u(1-z_1^2)(1-z_2^2)}
{(1-p^2)^2}
\bigl[(1+p^2)Q-2p\bigr].
\end{aligned}
\tag{11}
\]

This follows either by conditioning the independent path-bond variables on their product \(Q\), or by differentiating the conditional path partition factor \(1+pQ\) twice.

Let \(B_3\) be the slope in (5) for the third probe. Conditional independence of its path from the first path gives

\[
\boxed{
\begin{aligned}
&\operatorname{cum}_\kappa(E_{e_1},E_{e_2},E_{e_3})\\
&\quad=
B_3u\,
\frac{(1-z_1^2)(1-z_2^2)(1-q^2)
(1+p^2-2qp)}
{(1-p^2)^2}.
\end{aligned}
}
\tag{12}
\]

To verify the total-cumulance step, write the conditional covariance (11) as \(H_0+H_1Q\). The only surviving terms are

\[
B_3(1-q^2)\,[H_1-2qB_1B_2],
\]

and inserting (10)–(11) gives (12).

The normalized factor in (12) is at most one. Indeed, with \(a=|z_1|\), \(b=|z_2|\), one has \(|p|\le ab<1\) and

\[
(1-a^2)(1-b^2)\le(1-ab)^2,
\]

so

\[
\frac{(1-z_1^2)(1-z_2^2)}{(1-p^2)^2}
\le\frac1{(1+ab)^2}.
\]

Also \(1+p^2-2qp\ge0\) and

\[
(1-q^2)(1+p^2-2qp)
\le(1+|p|)^2\le(1+ab)^2.
\]

Using (6) for the third path, with \(r_3\) its product excluding the probe edge, yields

\[
\boxed{
|\operatorname{cum}_\kappa(E_{e_1},E_{e_2},E_{e_3})|
\le |ur_3|.
}
\tag{13}
\]

One triangle matching already dominates the right side. Write the first path in the order

\[
s\ \cdots\ x_1\,e_1\,y_1\ \cdots\
x_2\,e_2\,y_2\ \cdots\ t,
\]

and the third probe's path as \(s\cdots x_3\,e_3\,y_3\cdots t\). Choose the matching

\[
(y_1,x_2),\qquad(x_1,x_3),\qquad(y_2,y_3).
\tag{14}
\]

The first pair is joined by the middle gap of the first path. The second pair is joined through \(s\), and the third through \(t\). The product of the positive-reference tangent products on these three routes is at least \(|ur_3|\), because together they use exactly the edges of the two paths outside the three probes. Each full-reference propagator is at least its route product. Therefore the single term (14) in \(\mathcal T_J\) bounds (13), proving (2).

This argument remains valid if an arm or gap is empty, or if the third path consists only of its probe edge.

## Three probes on one path

Finally suppose all three probes lie on the same path. Integrate every other path out. They produce a single effective closing interaction between the two hubs,

\[
\kappa_{\rm close}
=
\sum_{r:\,P_r\ne P}
\operatorname{atanh}p_r,
\qquad
J_{\rm close}
=
\sum_{r:\,P_r\ne P}
\operatorname{atanh}p_r^+,
\]

with \(|\kappa_{\rm close}|\le J_{\rm close}\). The retained path, together with this closing edge, is a signed cycle, allowing a zero closing coupling. The three probes remain their original actual edges.

Apply the proved signed unicyclic triangle theorem with the positive effective comparison. Its propagators between retained vertices are exactly those of the original positive graph, because the reference path integrations were exact. Hence (2) follows in the original graph. If no other path exists, the graph is a tree and the distinct edge energies are independent.

These three allocations of the probes exhaust the possibilities, completing the proof.

## Scope

The theorem permits arbitrary cycle frustration in a parallel-path graph and treats all actual edge triples, including six distinct endpoints. It relies on the two-hub separation and does not apply to a general subdivision of \(K_4\), arbitrary hidden interactions between the path interiors, or arbitrary pair observables absent from the path graph. Those cases cannot be replaced by this conditional-independence calculation.

The general signed multicyclic Gaussian-triangle inequality remains unresolved. The contribution here is an exact exclusion of the simplest two-hub latent-parity mechanism, not a claimed counterexample or a general signed theorem.

## Review

The research lead independently read the complete saved proof and reconstructed the conditional-mean slopes, all three probe allocations, and the reference routing. In the three-path case, the six one-hub and two three-hub joins give (9). In the two-path case, the conditional covariance and total-cumulance formula give (12); its scalar factor is at most one and the single matching (14) supplies the required reference product. The one-path case is an exact two-terminal trace followed by the already reviewed unicyclic theorem. All cases, repeated probes, and vanishing path weights passed. No numerical scan or repeated prior-theorem check was used.

## Review

The covariance skeptic independently reviewed the complete actual file. The hub normalization, conditional independence given \(Q\), six-plus-two matching count, exact mixed-path cumulance formula, its factor bound, the single-matching comparison, and the effective closing-coupling reduction all passed. The review also checked vanishing tangents, empty arms, a one-edge third path, and the additional positive-reference-edge qualification. No correction or finite scan was needed.
