# Original-current IIC mass and avoidance

For the exact critical nearest-neighbor free Ising model on \(\mathbb Z^3\), a two-sided two-point power law gives a lower bound on the expected mass of the **original** current IIC at arbitrarily large scales. The bound is \(cR^p\) for \(1<p<3/2\), and \(cR^{3/2}/\log R\) at \(p=3/2\). The proof uses a finite-graph comparison with sourceless augmentation, followed by a separate localization argument for original-current connectivity. It does not determine the sign of the two-IIC avoidance probability.

The subsequent [end dichotomy](iic-end-dichotomy.md) makes adjacent-root positive avoidance equivalent to the two-end alternative for a common-root union, under the same hypothesis, but does not select the alternative. The [joint occupation countermodel](joint-occupation-countermodel.md) tests the full retained comparison below with an actual connected one-ended random set, showing that its joint correction alone still permits square-summable occupation. That comparison model lacks the current Palm and mixing structure.

Throughout, let \(G(z)=\langle\sigma_0\sigma_z\rangle_{\beta_c}\), let \(\Lambda_R\) be the lattice box of radius \(R\), and assume

\[
c_0(1+|z|)^{-p}\le G(z)\le C_0(1+|z|)^{-p},
\qquad 1<p\le\frac32.
\tag{H}
\]

Write \(q=p-1\) and \(K=\beta_c\). Constants may depend on (H) and \(K\). All source-current measures are free measures, with finite-volume limits taken before sending source partners to infinity. The IIC construction and fixed-shift ratio \(G(x-b)/G(x)\to1\) are those used in [Panis, arXiv:2406.15243v2](https://arxiv.org/abs/2406.15243v2). No cumulant-monotonicity theorem is used. Original currents are never identified with their union with an additional sourceless current.

## Original-current localization

Let

\[
\alpha_x(z)=P^{0x}(0\leftrightarrow z),\qquad
\alpha(z)=P^{0\infty}(0\leftrightarrow z).
\]

The event is global, so local convergence alone does not prove \(\alpha_x(z)\to\alpha(z)\). A direct single-current localization does prove it under \(p>1\).

Fix \(z\) and choose \(2|z|\ll m\ll M\). Explore the backbone \(\Gamma\) of the original current with sources \(\{0,x\}\). If \(0\) is connected to \(z\) globally but not using edges inside \(\Lambda_M\), then either:

* \(\Gamma\) exits \(\Lambda_M\) and subsequently returns to \(\Lambda_m\); or
* the unexplored sourceless remainder connects \(z\) to \(\partial\Lambda_m\), with fixed unit changes in the radii allowed for explored edges incident to \(\Gamma\).

To check this deterministic statement, take a path from \(z\) to its first backbone vertex. Before that first hit it uses only unexplored edges, except possibly the final edge. If this path stays in \(\Lambda_m\), the first hit lies in \(\Lambda_m\). In the absence of a backbone excursion out of \(\Lambda_M\) and back, the backbone prefix from \(0\) to that hit lies in \(\Lambda_M\); concatenation would give the excluded local connection. Thus the residual part must reach the inner boundary.

The backbone chain rule and the squared-correlation bound for a sourceless remainder yield

\[
\limsup_{|x|\to\infty}
P^{0x}(0\leftrightarrow z,\ 0\not\leftrightarrow z\text{ inside }\Lambda_M)
\le C_z[m^2M^{-2q}+m^{-2q}].
\tag{1}
\]

For the first term, the source ratio \(G(b-x)/G(x)\) tends uniformly to one for the finitely many \(b\in\Lambda_m\). For the second, after conditioning on \(\Gamma\), add an independent sourceless current only to obtain an upper bound; switching and GKS give \(\sum_{w\in\partial\Lambda_m}G(z-w)^2\le Cm^{-2q}\). This is a direct proof for the original current; it does not compare its missing-local-connection event to the corresponding augmented event.

Taking \(m\asymp M^{q/2}\) makes (1) \(O_z(M^{-q^2})\). Local IIC convergence, followed by \(M\to\infty\), now proves

\[
\boxed{\alpha_x(z)\longrightarrow\alpha(z).}
\tag{2}
\]

The same argument and a union bound handle any finite list of original membership indicators. Since \(\alpha_x(z)\le P^{0x,\emptyset}(0\leftrightarrow z)=G(z)G(z-x)/G(x)\), one also gets

\[
0\le\alpha(z)\le G(z).
\tag{3}
\]

The primary source is the [archived Panis source](../input/arxiv/2406.15243v2/source/SusceptibilityV1.tex): the backbone definition and chain rule occur in Section 4.2, and the localization argument in the proof of Proposition 3.2. Immediately after that proposition, Panis states that its augmented-current conclusions also hold in dimension three when \(|z|G(z)\to0\), as under (H). The argument above supplies the separate original-current localization needed here; it does not infer it from the augmented statement.

## Exact finite-graph augmentation comparison

Work first in a finite free box \(V\), with subscripts \(V\) understood on every current law and two-point function in this subsection. Let \(n\) have sources \(\{0,x\}\); write \(C\) for its original root component and \(D=V\setminus C\). Conditional on \(C\) and the current inside \(C\), the current outside \(C\) is a sourceless current on \(D\), and crossing edges are zero. Let \(m\) be an independent sourceless current on \(V\).

For \(z\notin C\), any connection from \(z\) to \(C\) in \(n+m\) must first cross some edge \(e=\{w,u\}\), with \(w\in D,u\in C\). Up to that crossing, it gives \(z\leftrightarrow w\) using edges entirely in \(D\), and \(m_e>0\). Hence

\[
P^{\emptyset_D,\emptyset_V}(z\leftrightarrow C)
\le\sum_{u\in C,w\in D:w\sim u}
E[m_{wu}\,1_{\{z\leftrightarrow w\text{ inside }D\}}].
\]

Poisson shifting the crossing count and then switching sources along a path in the common domain D gives exactly

\[
E^{\emptyset_D,\emptyset_V}
[m_{wu}\,1_{\{z\leftrightarrow w\text{ inside }D\}}]
=K G_D(z,w)G_V(z,u).
\tag{4}
\]

Indeed, shifting \(m_e\) creates sources \(\{w,u\}\) in the \(V\)-current. Switching \(\{z,w\}\) inside \(D\) produces a \(D\)-current with sources \(\{z,w\}\) and a \(V\)-current with sources \(\{z,u\}\). The \(D\)-current now forces the switching connection event, so its indicator disappears. This uses switching with two different domains; no current stochastic-monotonicity assertion is made.

Define the finite-box quantities

\[
\alpha_{x,V}(z)=P_V^{0x}(0\leftrightarrow z),\qquad
a_{x,V}(z)=P_V^{0x,\emptyset}(0\leftrightarrow z),
\]

and

\[
H_V(z,u)=K G_V(z,u)\sum_{\substack{w\in V\\w\sim u}}G_V(z,w).
\]

After averaging over \(C\) and using GKS for \(G_D\), (4) gives

\[
\boxed{a_{x,V}(z)\le\alpha_{x,V}(z)
 +\sum_{u\in V}\alpha_{x,V}(u)H_V(z,u).}
\tag{5}
\]

There is a sharper intermediate bound retaining \(P_V^{0x}(u\in C,w\notin C,z\notin C)\) in each oriented-edge summand. Dropping only the condition on \(w\) replaces \(\alpha_{x,V}(u)\) in (5) by \(P_V^{0x}(u\in C,z\notin C)\). No translation invariance or uniform two-sided power bound is asserted for the finite-box kernel.

## Passage to the IIC in the convolution

Global fixed-source quantities first pass to the infinite free state. The finite-path parity coupling in the [IIC thermal-response note](iic-thermal-response.md) reduces the missing-local-connection tails to nonpercolation of the critical double-sourceless current. Under (H), the latter follows directly from the surface bound \(\sum_{w\in\partial\Lambda_R}G(v-w)^2=O(R^{-2q})\) for each fixed \(v\). The finite-source path constants may depend on the fixed partner \(x\).

For the convolution at this first limit, \(G_V(u,v)\le G(u-v)\) and \(G_V(0,x)\to G(x)>0\). The finite-source switching identity bounds its summand by

\[
C_xG(u)G(u-x)H(z-u)=O_{x,z}(|u|^{-4p}),
\qquad
H(r)=K G(r)\sum_{\delta\sim0}G(r-\delta).
\]

This is summable since \(4p>3\). It justifies passage under the sum in (5), giving \(a_x\le\alpha_x+\alpha_x*H\) in infinite volume. Under (H), \(H(r)\asymp(1+|r|)^{-2p}\). To pass \(x\to\infty\), pointwise convergence (2) is not enough: the sum requires uniform tail control.

For fixed \(z\) and \(R\gg|z|\), use \(\alpha_x(u)\le a_x(u)=G(u)G(u-x)/G(x)\). For \(|x|\ge2R\),

\[
\sum_{|u|>R}\alpha_x(u)H(z-u)
\le C|x|^p\sum_{|u|>R}
(1+|u|)^{-3p}(1+|u-x|)^{-p}
\le C_zR^{3-3p}.
\tag{6}
\]

The last inequality follows by partitioning into \(|u|\le|x|/2\), \(|u-x|\le|x|/2\), the remaining region \(|u|=O(|x|)\), and \(|u|>2|x|\). The first gives the tail \(\sum_{|u|>R}|u|^{-3p}\); each remaining region is \(O(|x|^{3-3p})\le O(R^{3-3p})\). Here \(p<3\) handles the neighborhood of \(x\), \(4p>3\) handles infinity, and \(p>1\) makes the resulting tail vanish.

At each fixed \(z\), \(a_x(z)\to G(z)\). Equations (2), (5), and (6) therefore prove

\[
\boxed{G(z)\le\alpha(z)+(\alpha*H)(z),\qquad0\le\alpha(z)\le G(z).}
\tag{7}
\]

The convolution is finite: its tail is bounded by a constant times \(\sum_uG(u)^3\). This comparison needs \(p>1\); the volume majorant in two-IIC avoidance localization would need \(p>3/2\).

For completeness, the retained joint version also passes to the IIC. With \(C\) now the original IIC root component and \(\alpha_2(u,z)=P^{0\infty}(u,z\in C)\), it reads

\[
G(z)-\alpha(z)
\le\sum_u H(z-u)\bigl[\alpha(u)-\alpha_2(u,z)\bigr].
\tag{7a}
\]

The finite-list localization following (2) handles \(\alpha_2\), and (6) controls the sum. The mass bound below uses only the one-point consequence (7).

## Positive mass consequence

Put \(M(R)=\sum_{|u|\le R}\alpha(u)\) and \(B(R)=\sum_{|v|\le3R}G(v)^2\). Summing (7) over \(|z|\le R\) and splitting the convolution into \(|u|\le2R\) and dyadic outer shells gives

\[
cR^{3-p}\le C\left[
M(2R)B(R)+R^3\sum_{j\ge1}(2^jR)^{-2p}M(2^{j+1}R)
\right].
\tag{8}
\]

The \(\alpha\) term is absorbed because \(B(R)\ge1\). When \(1<p<3/2\), \(B(R)\asymp R^{3-2p}\). If \(M(S)\le\varepsilon S^p\) for every sufficiently large \(S\), the right side is at most \(C\varepsilon R^{3-p}\), since \(\sum_j2^{-jp}<\infty\). Taking \(\varepsilon\) small contradicts (8). Thus

\[
\boxed{\limsup_{R\to\infty}\frac{M(R)}{R^p}\ge c>0,
\qquad1<p<3/2.}
\tag{9}
\]

At \(p=3/2\), \(B(R)\asymp\log R\). Apply the same argument to the hypothetical bound \(M(S)\le\varepsilon S^{3/2}/\log S\) to obtain

\[
\boxed{\limsup_{R\to\infty}
\frac{M(R)\log R}{R^{3/2}}\ge c>0.}
\tag{10}
\]

These are actual-model lower bounds at arbitrarily large scales, conditional on the two-point hypothesis. They are not pointwise occupation lower bounds and do not by themselves give positive intersection probability on every annulus.

## Sharp limitation of this comparison

The bounds (3) and (7) are compatible with a square-summable original occupation profile. For \(1<p<3/2\), the test profile

\[
\widetilde\alpha(z)\asymp(1+|z|)^{-(3-p)}
\]

has mass \(M(R)\asymp R^p\) and satisfies

\[
\sum_z\widetilde\alpha(z)^2<\infty,\qquad
(\widetilde\alpha*G^2)(z)\asymp(1+|z|)^{-p}.
\tag{11}
\]

The convolution follows by splitting into a neighborhood of each endpoint and the remaining region: exponents \(3-p\) and \(2p\) are both below \(3\), and their sum is \(3+p>3\). At \(p=3/2\), use instead

\[
\widetilde\alpha(z)\asymp
\frac{(1+|z|)^{-3/2}}{\log(e+|z|)}.
\]

Then

\[
M(R)\asymp\frac{R^{3/2}}{\log R},\qquad
\sum_z\widetilde\alpha(z)^2<\infty,\qquad
(\widetilde\alpha*G^2)(z)\asymp(1+|z|)^{-3/2}.
\tag{12}
\]

For the endpoint convolution, write \(w=z-u\). In \(1\ll|w|\le|z|/2\), the first factor is comparable to \(|z|^{-3/2}/\log|z|\), while \(\sum_{|w|\le|z|/2}G(w)^2\asymp\log|z|\). This supplies the leading term. The root neighborhood and far tail give smaller or comparable contributions. Finite-radius values and constants may be adjusted without changing these conclusions.

These profiles are not asserted to arise from Ising IICs. They test only the one-point bounds (3) and (7), and do not prescribe a joint law satisfying (7a). Multiplying their tails by a sufficiently large fixed constant and choosing \(\widetilde\alpha=G\) in a sufficiently large finite box makes them compatible with the one-point inequalities with fixed positive comparison constants; their tails remain below \(G\). Thus the one-point comparison and its mass consequence cannot alone force \(\sum_z\alpha(z)^2=\infty\). A lower bound \(\alpha\ge cG\) would be substantially stronger.

## Direct augmentation countercheck

There is no graph-uniform positive constant comparing original and augmented root occupation. On a tree, choose a source path and attach a dangling spur of length \(\ell\) at the root. Every spur edge has forced even parity in the source current and in the independent sourceless current. At coupling \(K\), its original support probability is \(1-\operatorname{sech}K\); its support probability in the union is \(1-\operatorname{sech}^2K=\tanh^2K\). Independence across tree edges gives

\[
\frac{P^{0x}(\text{spur tip belongs to root component})}
{P^{0x,\emptyset}(\text{spur tip belongs to root component})}
=\left[\frac{\cosh K}{\cosh K+1}\right]^\ell\longrightarrow0.
\tag{13}
\]

This can be realized by finite induced nearest-neighbor trees in \(\mathbb Z^3\). It concerns the current augmentation itself, not FK sprinkling. Its scope is finite graphs/subgraphs; it does not disprove a full-critical-lattice IIC comparison using additional structure.

## Root shift and original intersection

The Poisson weight gives a useful identity directly on the IIC law. Let \(e=\{u,w\}\) be an edge, and let \(F\) be bounded and measurable. Then

\[
\mathbb E^{u\infty}
 \left[n_eF(n-\mathbf1_e)\right]
 =K\mathbb E^{w\infty}[F(n)].
\tag{14}
\]

The integrand on the left is defined to be zero when \(n_e=0\). For a cylinder function this follows by removing one current unit before taking the IIC limit: the finite-source prefactor is \(K G(w-x)/G(u-x)\to K\). Uniform integrability follows from

\[
\mathbb E^{ux}[n_e^2]
 =K^2+K\frac{G(w-x)}{G(u-x)}.
\]

The resulting equality of finite Palm measures extends (14) from cylinders to all bounded measurable functions. In particular, (14) is valid for global connectivity indicators without interchanging their probabilities with a local weak limit.

Write \(\alpha_u(z)=P^{u\infty}(u\leftrightarrow z)\) and \(\rho=\tanh(K/2)\). Then

\[
\rho\,\alpha_u(z)\le\alpha_w(z)
\le\rho^{-1}\alpha_u(z).
\tag{15}
\]

Here is a direct count argument. In (14), use the indicator that \(w\) connects to \(z\) after the removal, and keep only configurations with \(n_e\ge2\). On those configurations the support of \(e\) survives, so this indicator equals \(1_{\{u\leftrightarrow z\}}\). Conditional on the other edge counts, \(n_e\) has the Poisson weight conditioned to its prescribed parity. In the odd case,

\[
\mathbb E[n_e1_{\{n_e\ge2\}}\mid n_e\text{ odd}]
 =K\frac{\cosh K-1}{\sinh K}=K\rho.
\]

In the even case, its mean is \(K\tanh K\ge K\rho\), while connectivity is increasing in whether this edge is present. More explicitly, the indicator is constant for all positive even counts and can only decrease at count zero. Hence in either parity

\[
\mathbb E[n_e1_{\{n_e\ge2\}}1_{\{u\leftrightarrow z\}}]
\ge K\rho\,P(u\leftrightarrow z).
\]

The one-edge conditional count law passes from finite volume to the IIC by its local resampling identity and a monotone-class argument. This proves the first inequality in (15); exchange \(u,w\) for the second.

For two independent original IIC root components \(C_u,C_w\), Tonelli and (15) give

\[
\rho\sum_z\alpha(z)^2
\le\mathbb E|C_u\cap C_w|
\le\rho^{-1}\sum_z\alpha(z)^2.
\tag{16}
\]

Thus original intersection mass at neighboring roots is finite or infinite together with the original-occupation bubble. Equations (11)–(12) explain why the new mass lower bound does not decide this alternative. Even an intersection-mass estimate would still need a probability argument; no equivalence between expected intersection mass and almost-sure connection is asserted.

## Avoidance as an infinite pivotal edge

Let \(\mu_{u,v}=P^{u\infty}\otimes P^{v\infty}\), let \(N=n+m\), and define

\[
A_{u,v}=\{u\not\leftrightarrow v\text{ in }N\},
\qquad \theta(u,v)=\mu_{u,v}(A_{u,v}).
\]

These are two original currents. The connectivity is in their entire union; restricting to the intersection of their individual root components would give a different event.

For \(e=\{u,w\}\), let \(B_{u\to w;v}\) be the event

\[
 n_e=1,\quad m_e=0,\quad
 u\leftrightarrow v\text{ in }N-\mathbf1_e,\quad
 w\not\leftrightarrow v\text{ in }N-\mathbf1_e.
\]

Applying (14) to the first current yields the exact balance

\[
\boxed{
K\theta(w,v)
 =\mathbb E_{\mu_{u,v}}[n_e1_{A_{u,v}}]
  +\mu_{u,v}(B_{u\to w;v}).}
\tag{17}
\]

If \(n_e\ge2\), or if \(m_e>0\), the edge remains present after the removal and the avoidance indicators agree. When \(n_e=1,m_e=0\), the only extra contribution is the bridge event displayed above. Summing (17) over neighbors and using the odd, hence positive, total count at root \(u\) gives

\[
\theta(u,v)\le K\sum_{w\sim u}\theta(w,v).
\tag{18}
\]

This is not a harmonicity statement. For example, the algebraic profile \(h(u,v)=c1_{\{u\ne v\}}\) satisfies (18) when \(5K\ge1\). The latter condition follows without a numerical value of \(\beta_c\): each incident edge under the IIC has Poisson\((K)\) marginal by the exact edge calculation in the [IIC thermal-response note](iic-thermal-response.md), while root parity requires at least one incident odd edge. Thus

\[
6\frac{1-e^{-2K}}2\ge1,
\qquad K\ge\operatorname{arctanh}(1/5)>1/5.
\]

The test profile only demonstrates insufficiency of (18); it is not an Ising countermodel for the full identity (17).

Setting \(v=u\) in (17) gives a sharper interpretation:

\[
\boxed{
K\theta(w,u)
=P^{u\infty,u\infty}
 \left(n_e=1,m_e=0,\quad
 w\not\leftrightarrow u\text{ in }N-\mathbf1_e\right).}
\tag{19}
\]

Both components separated by this edge are infinite. The second current keeps \(u\) connected to infinity. Under the Palm deletion measure, the first current has law \(P^{w\infty}\), so \(w\) is also connected to infinity almost surely. Consequently, adjacent-root avoidance has positive probability exactly when this specified root-incident infinite pivotal-edge event has positive probability in the common-root union. Panis's one-endedness statement concerns one sourced IIC with sourceless augmentation; it does not rule out this event for two sourced IICs.

The sign of (19) remains open in this derivation. The estimate (7), the mass bounds (9)–(10), the neighboring-root comparison (15), and quantitative local current mixing do not supply the missing original-current intersection or escaping-reconnection bound.

The later [support mass-transport theorem](iic-mass-transport.md) combines two Palm moves with an exact conditional count calculation. Under the stated power hypothesis it yields a finite-block decomposition in the two-end case and a finite intersection moment after division by the root block volume. Its near-critical marked-current version identifies the susceptibility derivative as a bridge density and the spin bubble as a separate diagonal-partner sector. These identities do not determine the sign of (19).

## Verification

The finite mixed-domain switching identity, separate localization of original connectivity, uniform convolution tail, mass lower bound, and square-summable comparison profiles were derived by the current-mixing helper and checked independently in full by the local-projection helper and Lacia. The latter helper derived the Palm balance; the current-mixing helper, Lacia, and the research lead independently checked it. Both active helpers also checked the neighboring-root count argument. The local-projection helper and the research lead then completed independent full written reviews of equations (1)–(19), including the final finite-box notation and the separate limits, and passed the proof without mathematical corrections. The proof above records every use of a sourceless current and does not reverse stochastic inclusion under augmentation.
