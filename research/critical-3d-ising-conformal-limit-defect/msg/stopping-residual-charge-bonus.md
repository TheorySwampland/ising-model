# A residual-charge bonus for the fixed-window prefix certificate

Research date: 2026-10-08. Baseline: `7e253eb9d06bd4c9c876d5819160a825a2a1e285`. This note quantitatively retains part of the charged remainder in [stopping-query-response.md](../work/stopping-query-response.md). Every nonzero residual charge whose full remaining star lies in the original window gives a uniform positive local response, at every remaining degree. An edge packing converts these responses into an explicit bonus at any adapted prefix. Charge conservation and a sharper vacuum bound improve the constant for some charge and degree classes. The original four nonnegative disjoint smooth profiles, endpoint weights, thermal window, and charged remainder are unchanged.

The same argument applies to complete cuts carrying nonzero net charge. Packing such cuts inside the already fixed thermal collar gives an unconditional critical-endpoint logarithmic response at least \(cR\exp(-CR^2)\), for the original four profiles and unchanged window. This is a positive but very small endpoint bound, not a surviving continuum amplitude. In the existing two-port calibration, the raw prefix certificate has negative expectation, while the same prefix plus its exact star bonus has expectation greater than three.

## Fixed residual state

Use the notation and actual charged record law of the [query-response theorem](../work/stopping-query-response.md). At a prefix, the unqueried graph is \(H\), its feasible residual charge is \(q:V(H)\to\mathbb Z/4\mathbb Z\), and the original finite response window is \(W\). All remaining couplings obey \(0\le J_e\le\beta_c\). Write

\[
a_e(H)=\mathbb E_{\nu_H^0}h(r_e),\qquad
\delta_q(e;H)=\mathbb E_{\nu_H^q}h(r_e)-a_e(H)\ge0,
\qquad h(0)=0,\ h(1)=h(3)=1,\ h(2)=2.
\tag{1}
\]

The nonnegative sign in (1) is the proved clock-character covariance inequality, including arbitrary feasible residual charges. No positive association of current events is assumed. Absent edges have degree zero, and
\(\delta_q(H;W)=\sum_{e\in W\cap E(H)}\delta_q(e;H)\).

For a vertex \(v\), let \(K_v\) be its full remaining incident star, \(d_v=|K_v|\), and
\(A_v(H)=\sum_{e\in K_v}a_e(H)\).
Call \(v\) eligible when \(q(v)\ne0\) and \(K_v\subseteq W\). Feasibility implies \(d_v\ge1\) at such a vertex. In particular, there are only finitely many eligible vertices, all in \(V(W)\).

The function \(h\) is the word distance on \(\mathbb Z/4\mathbb Z\), so it obeys the triangle inequality and \(h(-k)=h(k)\). The residual divergence constraint gives, pathwise,

\[
\sum_{e\in K_v}h(r_e)\ge h(q(v)).
\]

Consequently the entire-star response satisfies

\[
\boxed{\quad
\delta_q(H;K_v)\ge L_v(H,q)
:=[h(q(v))-A_v(H)]_+.
\quad}
\tag{2}
\]

The positive part uses both charge conservation and the separate nonnegativity of every edge response. A star is used only when all its remaining edges belong to the fixed original \(W\); no response window is enlarged or replaced.

## Uniform response of a charged star

There is a strictly positive floor even when the charge-conservation bound in (2) is zero. Put \(S_v=\sum_{e\in K_v}J_e\). For every feasible \(q\) with \(q(v)\ne0\),

\[
\boxed{\delta_q(H;K_v)\ge h(q(v))\operatorname{sech}^4 S_v>0.}
\tag{2a}
\]

Here is a finite proof of the additional positivity needed for (2a). Use the ordinary positive-reference clock normalizer
\(Z(J)=\mathbb E_{\rm unif}\exp(2\sum_eJ_eg_e)\),
where \(g_e(\theta)=\cos(\theta_a-\theta_b)\), and put \(f_q(\theta)=\cos(q\cdot\theta)\). For each edge,

\[
Z(J)^2\operatorname{Cov}_J(f_q,g_e)
=\frac12\mathbb E_{\theta,\phi\ \mathrm{unif}}
\left[(f_q(\theta)-f_q(\phi))(g_e(\theta)-g_e(\phi))
e^{2\sum_fJ_f[g_f(\theta)+g_f(\phi)]}\right].
\tag{2b}
\]

Every multivariate Taylor coefficient in the nonnegative couplings is nonnegative: after expanding the exponential, the [proved four-state Ginibre lemma](../work/signed-energy-product.md#positivity-on-the-four-state-group) applies with exactly two minus factors and all remaining factors plus. Repeated factors are allowed. This is coefficientwise positivity of the unnormalized covariance, not an unproved monotonicity of normalized current events.

As an auxiliary interpolation in this proof only, scale all remaining incident couplings to \(\lambda J_e\), \(0\le\lambda\le1\), keeping the other couplings fixed. Write \(c(\lambda)=\langle f_q\rangle_{J(\lambda)}\) and \(N_e(\lambda)=Z(J(\lambda))^2\operatorname{Cov}_{J(\lambda)}(f_q,g_e)\). At \(\lambda=0\), vertex \(v\) is isolated, so averaging its four-state angle gives \(c(0)=0\). If \(q(v)=2\), the same averaging gives \(N_e(0)=0\): the product \(f_qg_e\) has charges \(2\pm1\) at \(v\), whose averages vanish. The nonnegative series from (2b) consequently gives

\[
N_e(\lambda)\le\lambda^{h(q(v))-1}N_e(1).
\]

The clock partition function is the square of the ordinary Ising partition function, with both normalized by their uniform reference measures. Conditional on the Ising spins off \(v\), the local field \(B=\sum_{e=vu}J_e\sigma_u\) satisfies \(|B|\le S_v\). The ratio \(\cosh B/\cosh(\lambda B)\) increases with \(|B|\), so integrating the center spin gives

\[
\frac{Z(J(1))}{Z(J(\lambda))}
\le\left(\frac{\cosh S_v}{\cosh(\lambda S_v)}\right)^2
\le\cosh^2 S_v.
\]

It follows that

\[
0\le c'(\lambda)
=2\sum_{e\in K_v}J_e\operatorname{Cov}_{J(\lambda)}(f_q,g_e)
\le\lambda^{h(q(v))-1}\cosh^4 S_v\,c'(1).
\]

Integrating the character itself, before taking any logarithm, yields

\[
c(1)\le\frac{\cosh^4 S_v}{h(q(v))}\,c'(1),
\qquad
\sum_{e\in K_v}J_e\partial_{J_e}\log c_q(H)
\ge h(q(v))\operatorname{sech}^4 S_v.
\tag{2c}
\]

Feasibility gives \(c(1)>0\), so the division in (2c) is legitimate. Finally, \(t_e\partial_{t_e}=[t_e/(1-t_e^2)]\partial_{J_e}\),
\(t_e/(1-t_e^2)=\tfrac12\sinh(2J_e)\ge J_e\), and every derivative of the character is nonnegative. These facts prove (2a). The zero character at the isolated endpoint causes no singular logarithmic step. The auxiliary interpolation does not change the response path, source law, or fixed window in the claimed estimate.

Since \(d_v\le6\) and the proved coupling bound is \(\beta_c\le95/288\), every eligible vertex satisfies

\[
\boxed{\operatorname{sech}^4 S_v\ge\varepsilon_0:=
\operatorname{sech}^4(95/48)>0.}
\tag{2d}
\]

In the packing below retain both available local estimates through

\[
b_v(H,q)=\max\{h(q(v))\operatorname{sech}^4S_v,\ h(q(v))-A_v(H)\}
\quad\text{on eligible vertices},
\qquad b_v=0\text{ otherwise}.
\tag{2e}
\]

Thus \(\delta_q(H;K_v)\ge b_v\) for every eligible vertex, with no sparse-degree hypothesis.

## A sharper local vacuum cap

The following cap was independently derived by the quartic-response lane. Set \(t_c=\tanh\beta_c\), and, for integers \(d\ge1\), define

\[
\mathfrak a_d(t)
=\frac{2dt}{1-t^2}\,[\tanh(d\operatorname{arctanh}t)-t]
=\frac{2dt\tanh((d-1)\operatorname{arctanh}t)}
{1+t\tanh((d-1)\operatorname{arctanh}t)}.
\tag{3}
\]

Then

\[
\boxed{A_v(H)\le\mathfrak a_{d_v}(t_c).}
\tag{4}
\]

To prove this for nonuniform couplings, put \(J_v=\sum_{e\ni v}J_e\). Conditioning the ordinary vacuum Ising spin at \(v\) gives, for every remaining neighbor \(u\),
\(G_H(v,u)\le\tanh J_v\).
The exact vacuum residue formula therefore yields, with \(t_e=\tanh J_e\),

\[
a_e(H)=\frac{2t_e}{1-t_e^2}[G_H(v,u)-t_e]
\le\frac{2t_e\tanh(J_v-J_e)}{1+t_e\tanh(J_v-J_e)}.
\tag{5}
\]

Each right-hand term increases in every incident coupling. Replacing all \(d_v\) of them by \(\beta_c\) and summing proves (4). The same argument applies after any finite tangent cooling in \(W\). The cap increases with \(d\) and \(t\), and \(\mathfrak a_1=0\).

Use the previously proved [critical coupling bound](../work/even-current-component.md#critical-coupling-bound), \(\beta_c\le95/288\), hence \(t_c\le95/288<1/3\). The explicit identities

\[
\mathfrak a_2(t)=\frac{4t^2}{1+t^2},\quad
\mathfrak a_3(t)=\frac{12t^2}{1+3t^2},\quad
\mathfrak a_4(t)=\frac{8t^2(3+t^2)}{1+6t^2+t^4}
\]

give the strictly positive gaps

\[
\begin{aligned}
1-\mathfrak a_2(t_c)&\ge\frac35,\\
1-\mathfrak a_3(t_c)&\ge\frac{573}{36673}>\frac1{65},\\
2-\mathfrak a_4(t_c)&\ge\frac6{17}.
\end{aligned}
\tag{6}
\]

Thus an eligible odd charge of remaining degree at most three, or an eligible charge two of remaining degree at most four, has a uniform positive star response. The statement concerns the residual degree, after the actual prefix deletions.

## Packing the remaining star

For a simple useful version, take any eligible vertex set \(I\) with no remaining edge joining two of its vertices. Its stars are edge-disjoint, so

\[
\boxed{\delta_q(H;W)\ge\sum_{v\in I}b_v
\ge\sum_{v\in I}h(q(v))\operatorname{sech}^4S_v.}
\tag{6a}
\]

Define the finite packing value

\[
\mathcal B_W(H,q)=
\max\left\{\sum_v\lambda_vb_v:
0\le\lambda_v\le1,\quad
\lambda_v=0\text{ off the eligible set},\quad
\lambda_u+\lambda_v\le1\text{ for every }uv\in E(H)
\right\}.
\tag{7}
\]

This allows stars sharing a vertex, provided they do not overcount an edge. By (1)–(2e), every feasible packing obeys

\[
\sum_v\lambda_vb_v
\le\sum_v\lambda_v\sum_{e\ni v}\delta_q(e;H)
\le\sum_{e\in W\cap E(H)}\delta_q(e;H).
\]

Therefore

\[
\boxed{0\le\mathcal B_W(H,q)\le\delta_q(H;W)\le2|W|.}
\tag{8}
\]

Replacing \(b_v\) in (7) by
\(\max\{\varepsilon_0h(q(v)),h(q(v))-\mathfrak a_{d_v}(t_c)\}\)
on eligible vertices gives a no-larger packing determined just by the residual charges and degrees. The actual star couplings and cavity means in (7) can be kept when available.

Because the residual cubic graph is bipartite, setting \(\lambda=1\) on either parity class of eligible vertices and zero elsewhere is feasible. Put \(\mathcal Q_W(H,q)=\sum_{v\ {\rm eligible}}h(q(v))\). This gives the all-degree bound

\[
\boxed{\delta_q(H;W)\ge\mathcal B_W(H,q)
\ge\frac12\sum_vb_v
\ge\frac{\varepsilon_0}{2}\mathcal Q_W(H,q).}
\tag{9}
\]

Let \(N_{\rm odd}(H,q;W)\) count eligible vertices of odd charge and degree at most three, and let \(N_2(H,q;W)\) count eligible vertices of charge two and degree at most four. Equations (6)–(8) also give the larger constants for these classes:

\[
\boxed{\quad
\delta_q(H;W)\ge\mathcal B_W(H,q)
\ge\frac1{130}N_{\rm odd}(H,q;W)
+\frac3{17}N_2(H,q;W).
\quad}
\tag{9a}
\]

This estimate does not require independent branches. It adds local response only through an explicit edge-packing constraint.

## Complete cut with nonzero net charge

Let \(U\) be a finite vertex set and let \(\mathcal C_U=\partial_H U\subseteq W\) be its complete remaining edge boundary. Put

\[
Q_U=\sum_{v\in U}q(v)\pmod4,\qquad
S_U=\sum_{e\in\mathcal C_U}J_e.
\]

If \(Q_U\ne0\), then

\[
\boxed{\delta_q(H;\mathcal C_U)
\ge h(Q_U)\operatorname{sech}^4 S_U.}
\tag{9b}
\]

The proof retains every edge of the cut. Scale its physical couplings by \(\lambda\) as in (2b), keeping all other couplings fixed. At zero, an independent global four-state rotation of the spins in \(U\) gives \(c(0)=0\). If \(Q_U=2\), each cut character \(g_e\) shifts that total charge by \(\pm1\), so \(\langle f_qg_e\rangle_0=0\), and the constant coefficient of \(N_e(\lambda)\) is again zero. Thus the covariance numerator is bounded by \(\lambda^{h(Q_U)-1}N_e(1)\).

For the normalizer, the zero-field Ising measure with the complete cut removed is invariant under flipping every spin in \(U\). Its interface energy \(B=\sum_{e=xy\in\mathcal C_U}J_e\sigma_x\sigma_y\) changes sign under that flip and obeys \(|B|\le S_U\). Averaging the two configurations replaces the cut weight by \(\cosh(\lambda B)\); hence the same partition-ratio bound by \([\cosh S_U/\cosh(\lambda S_U)]^2\) holds for the clock model. Integrating the character and then converting physical-coupling derivatives to tangent derivatives proves (9b). Neither independence of branches nor a neutral residual state is assumed.

For any finite collection of these cuts and nonnegative weights \(\lambda_\alpha\) with
\(\sum_{\alpha:e\in\mathcal C_{U_\alpha}}\lambda_\alpha\le1\) on each edge, edgewise response positivity gives

\[
\delta_q(H;W)\ge
\sum_{\alpha:Q_{U_\alpha}\ne0}
\lambda_\alpha h(Q_{U_\alpha})\operatorname{sech}^4S_{U_\alpha}.
\tag{9c}
\]

Charge conservation also supplies the alternative cut floor
\([h(Q_U)-\sum_{e\in\mathcal C_U}a_e(H)]_+\); the larger of the two can be packed. Every cut remains a subset of the original \(W\).

## The prefix certificate

For an almost surely finite adapted prefix \(\sigma\le N\), retain the signed quantity from the bounded martingale,

\[
S_\sigma(u)=T_{\sigma,W}-[M(G,u)-M(H_\sigma,u)].
\]

The theorem in the canonical query-response note gives the exact identity
\(\delta(u)=\mathbb E[S_\sigma(u)+\delta_{q_\sigma}(H_\sigma,u;W)]\).
Combining it with (8)–(9a) proves

\[
\boxed{
\begin{aligned}
\delta(u)
&\ge\left[\mathbb E S_\sigma(u)
+\mathbb E\mathcal B_W(H_\sigma,q_\sigma;u)\right]_+\\
&\ge\left[\mathbb E S_\sigma(u)
+\frac{\varepsilon_0}{2}\mathbb E\mathcal Q_W(H_\sigma,q_\sigma)\right]_+.
\end{aligned}}
\tag{10}
\]

The degree-specific refinement remains available:

\[
\delta(u)\ge\left[\mathbb E S_\sigma(u)
+\frac1{130}\mathbb E N_{{\rm odd},\sigma}
+\frac3{17}\mathbb E N_{2,\sigma}\right]_+.
\tag{10a}
\]

All expectations are under the same original four-profile record law at the displayed parameter. The first source-joining prefix is allowed. Complete charge stopping has \(q_N=0\), so its bonus is zero. The new term strengthens the expression before taking the positive part; a negative \(\mathbb E S_\sigma\) can still outweigh it.

At fixed source scale \(R\), finite \(W\), and finite cooling, (10) passes to the actual critical record law. For a fixed positive prefix, \(H\) has only its recorded finite edge deletions, and the character, its edge covariances, and each retained vacuum edge mean are local spin expectations under bounded positive tilts. Their finite-volume limits first pass the undivided version of (2c). The positive limiting residual character follows, as in the query-response theorem, from a finite admissible completion and clock monotonicity; only then divide to obtain (2a). Eligibility and the finite packing constraints stabilize once the outer box contains the relevant neighborhoods, and the maximum in (7) converges with its finite list of weights. The record convergence from the query-response theorem, together with \(|S_\sigma|\le2|W|\) and (8), passes expectations. No moment of the query count and no global infinite residual-flow law is needed.

## Endpoint response in the original thermal collar

Retain exactly \(P,\eta,\Omega\) chosen in [fourth-monotone-response.md, (10)](../work/fourth-monotone-response.md#fixed-source-excluding-geometry). Thus \(P\) is a bounded finite union of closed physical cubes, \(K_1\subset\operatorname{int}P\), the other three source supports are outside \(P\), every support has sup-norm distance at least \(10\eta\) from \(\partial P\), and
\(\Omega=\{x:\operatorname{dist}_\infty(x,\partial P)<3\eta\}\).
The response window is the same
\(W_R=\{e:\operatorname{mid}(e)/R\in\Omega\}\).

For large \(R\), put

\[
A_0=RP\cap\mathbb Z^3,\qquad
g(x)=\operatorname{dist}_1(x,A_0),\qquad
A_k=\{x:g(x)\le k\},\qquad
K=\lfloor\eta R\rfloor.
\]

Every source-1 site lies in \(A_0\). Every site in the other three source supports has distance at least \(10\eta R\) from \(RP\), so lies outside \(A_K\). Therefore every original endpoint tuple has total charge exactly one in each \(A_k\), \(0\le k\le K\).

Let \(B_k=\partial_{\mathbb Z^3}A_k\). The distance \(g\) is integer-valued and changes by at most one on an edge. Hence an edge of \(B_k\) joins levels \(k\) and \(k+1\), and the \(K+1\) cuts are pairwise edge-disjoint. They all lie in the unchanged window \(W_R\). Indeed, at \(k=0\) the edge crosses \(\partial(RP)\), so its midpoint is within sup-norm distance \(1/2\) of that boundary. At \(k\ge1\), its level-\(k\) endpoint is outside \(RP\) and within \(\ell^1\) distance \(k\) of \(A_0\); its distance to \(\partial(RP)\) is therefore at most \(k\). The midpoint has distance at most \(k+1/2\le\eta R+1/2<3\eta R\) for large \(R\).

All cut endpoints lie in \(A_{K+1}\), whose size is at most \(C_0R^3\) for a constant fixed by \(P,\eta\). Consequently

\[
\sum_{k=0}^K|B_k|\le3|A_{K+1}|\le3C_0R^3.
\]

There are \(K+1\ge\eta R\) cuts. At least half therefore have size at most \(C_1R^2\), with \(C_1=6C_0/\eta\). Apply (9b) to those complete cuts before averaging the source tuple. Their net charge is one, and their total coupling is at most \(\beta_cC_1R^2\). Edge-disjointness and (9c) give the same lower bound for every tuple, hence for the unchanged endpoint mixture:

\[
\boxed{\delta_R(0)\ge
\frac{\eta R}{2}\operatorname{sech}^4(\beta_cC_1R^2)
\ge cR e^{-CR^2}.}
\tag{10b}
\]

First prove the undivided inequality in a finite outer free box containing all source sites and \(A_{K+1}\); all the specified cuts are then complete boundaries in that box. At fixed \(R\), multiply each charged-character inequality by its original nonnegative four-source weight and sum. Free exhaustion passes these finite local spin expectations and their window derivatives. The limiting original deficit is strictly positive by the already established source-star lower bound, so division is legitimate only after that passage. This proves (10b) in the prescribed critical state, without a source/volume interchange or a changed source normalization.

For the physical-coupling response \(\mathcal R_R\) and fourth deficit \(Q_R\) of the thermal-collar note, set \(a_c=t_c/(1-t_c^2)\). Tangent cooling has physical derivative \(-a_c\) at the critical endpoint, so

\[
\frac{\mathcal R_R(0)}{Q_R(0)}
=\frac{\delta_R(0)}{a_c}
\ge cR e^{-CR^2}.
\tag{10c}
\]

This gives a quantitative endpoint floor for the original four profiles in their original source-excluding thermal window. It is extremely small. It neither places the previously proved large mean-value response at the endpoint nor establishes a nonzero limiting fourth amplitude.

## Strict gain in the existing two-port calibration

Keep exactly the induced cubic graph, four fixed source sites and smooth point-weight profiles of [stopping-two-port-calibration.md](stopping-two-port-calibration.md). The hubs are \(u=(0,0,0)\), \(v=(2,0,0)\); a two-edge short arc and an \((n-2)\)-edge long arc form a cycle, with \(n=2L+4\), \(L\ge2\). All present edges have tangent \(t=t_c\). The fixed response window \(W\) is that cycle and excludes the four source spokes.

Use the existing long-first order, and let \(\sigma\) be the prefix consisting of the four forced source spokes and the first long-arc edge \(e=ua\), where \(a=(0,1,0)\). Put

\[
p=\frac{t^{n-4}}{1+t^{n-4}},\qquad
C_n=\frac{2nt^n}{1+t^n}.
\tag{11}
\]

The original exact table gives long-edge degree mean \(2p\). Deleting \(e\) breaks the only vacuum cycle, so the full-window deletion cost is \(C_n\) and

\[
\mathbb E S_\sigma=2p-C_n<0
\quad\text{whenever }nt^4>1.
\tag{12}
\]

The residual graph is a path and isolated source leaves. All its vacuum residues vanish. If the queried long residue is \(k\), the only possibly nonzero residual charges are
\(q(u)=2+k\), \(q(a)=-k\), \(q(v)=2\), modulo four:

| \(k\) | \((q(u),q(a),q(v))\) | \((h(q(u)),h(q(a)),h(q(v)))\) | Sum |
| --- | --- | --- | --- |
| \(0\) | \((2,0,2)\) | \((2,0,2)\) | \(4\) |
| \(1\) | \((3,3,2)\) | \((1,1,2)\) | \(4\) |
| \(2\) | \((0,2,2)\) | \((0,2,2)\) | \(4\) |
| \(3\) | \((1,1,2)\) | \((1,1,2)\) | \(4\) |

The remaining stars of \(u,a,v\) lie entirely in \(W\) and are pairwise edge-disjoint. The edge \(ua\) has been deleted, \(u\) and \(v\) have distance two along the short arc, and \(a\) is not adjacent to \(v\). Thus putting \(\lambda=1\) on all nonzero residual charges is feasible in (7). Since all vacuum means vanish, \(h(q)\operatorname{sech}^4S\le h(q)\), and there are no other residual charges,

\[
\boxed{\mathcal B_W(H_\sigma,q_\sigma)=4\quad\text{on every residue outcome}.}
\tag{13}
\]

Consequently the exact packing certificate is

\[
\boxed{\mathbb E[S_\sigma+\mathcal B_W]
=4+2p-C_n>3\quad\text{if }C_n<1.}
\tag{14}
\]

The original full response is \(4+2(n-4)p-C_n\); subtracting (14) leaves the nonnegative quantity \(2(n-5)p\). The retained bonus is therefore a genuine lower bound, not an implicit identification with the complete charged response. At fixed \(t_c\) as \(n\to\infty\), this gap tends to zero and the certificate divided by the full response tends to one, while the raw prefix expectation remains negative and tends to zero.

Even the coarse degree-count bound in (10a) changes the sign for sufficiently large \(n\). The far hub \(v\) always has charge two, degree two and its full remaining star in \(W\), so \(N_{2,\sigma}\ge1\). If also \(C_n<3/17\), then

\[
\mathbb E S_\sigma+\frac1{130}\mathbb E N_{{\rm odd},\sigma}
+\frac3{17}\mathbb E N_{2,\sigma}
\ge2p-C_n+\frac3{17}>0.
\tag{15}
\]

Both \(nt^4>1\) and the required smallness of \(C_n\) hold for sufficiently large even \(n\), at the fixed \(t_c\). The same four source sites and profiles are kept throughout this existing graph family. This finite calibration is separate from the theorem with the original arbitrary smooth profiles on the full critical lattice.

## Scope and review

A residual charge can be generated by exploration of an entirely neutral excursion. Its positive bonus in (10) is therefore added to the signed \(S_\sigma\), never counted alone as original source transport. The established neutral-articulation cancellation remains intact. Positive-probability small residual stars, without control of the same-law average of \(S_\sigma\) and their frequency, do not establish a new macroscopic lower bound.

The quantitative results are the all-degree prefix estimate (10), the original-collar endpoint floor (10b)–(10c), and the strict same-window improvement (12)–(15). They use coefficientwise unnormalized clock covariance positivity, charge conservation, ordinary vacuum estimates, and explicit packing. The uniform interpolation and collar construction were supplied by the parent and independently reconstructed here; the quartic-response lane and its independent checker also verified the star and complete-cut proofs, and that lane supplied the sharper vacuum cap. The earlier written packing and all four calibration rows passed the compact-contact lane's actual-file audit. The parent and research lead independently read the complete updated manuscript and passed it without correction; separate audits passed the complete-cut coefficient argument, collar geometry, and critical normalization. No script, scan, source retuning, navigation edit, or commit was used.
