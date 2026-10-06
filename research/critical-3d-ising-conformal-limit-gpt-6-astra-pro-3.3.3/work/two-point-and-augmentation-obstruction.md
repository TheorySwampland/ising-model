# Exact two-point matching and small augmentation gains do not control the root response

Written 2026-10-06. This note answers the narrower question left by [the augmentation-only obstruction](augmentation-only-modulus-obstruction.md): does adding the relative two-point information for every port force the root multiplicities to agree? On general finite ferromagnetic graphs, the answer is negative even when all three two-point ratios are exactly one, both pair-augmentation gains tend to zero, the full root correlation is fixed, and the coupling of the actual root edge is fixed.

The construction is explicit and uses positive finite couplings at every positive parameter. A three-leaf star has a spin combination orthogonal to every individual port spin but with a nonzero response to the three-port product. Attaching the two roots to those different channels preserves the distinction after source normalization. The proof below includes exact finite spin formulas, two independent bounds on the augmentation error, and a replacement that fixes both root parameters. The conclusion concerns a proposed universal modulus from those scalar inputs; it makes no assertion against the actual critical full-lattice model with its additional spatial mixing information.

## 1. Objects and the statement to be disproved

On a finite connected zero-field ferromagnetic graph \(G\), absorb inverse temperature into the dimensionless edge couplings \(J_e>0\). Use the complete integer-current weights and source normalizers

\[
w(n)=\prod_e\frac{J_e^{n_e}}{n_e!},\qquad
Z_A=\sum_{\partial n=A}w(n),\qquad
g_A=\frac{Z_A}{Z_0},\qquad
\mu_A(n)=\frac{w(n)\mathbf1_{\{\partial n=A\}}}{Z_A}.
\tag{1}
\]

Let \(u,w\) be distinct roots, let \(P=\{a,b,c\}\) be disjoint from them, and put

\[
\begin{aligned}
A_x&=\{x\}\cup P,&
f_x&=g_{A_x},&
Q_x&=\mu_0\otimes\mu_{A_x},\\
K_x&=|P\cap C_x|,&
\Omega_x&=E_{Q_x}K_x,&
S_x&=\sum_{p\in P}G_{xp}h_p,\qquad h_p=g_{P\setminus\{p\}}.
\end{aligned}
\tag{2}
\]

Every component is a component of the positive support of the actual total current. Switching gives \(Q_x(x\leftrightarrow p)=G_{xp}h_p/f_x\), so

\[
S_x=f_x\Omega_x.
\tag{3}
\]

The augmented experiments and their gains are

\[
\begin{aligned}
\widetilde Q_w&=\mu_{A_w}\otimes\mu_{\{u,w\}},&
\alpha_u&=E_{\widetilde Q_w}K_w-\Omega_w,\\
\widetilde Q_u&=\mu_{A_u}\otimes\mu_{\{u,w\}},&
\alpha_w&=E_{\widetilde Q_u}K_u-\Omega_u.
\end{aligned}
\tag{4}
\]

The subscripts on \(\alpha\) follow the existing transport notes: \(\alpha_u\) is the gain in the experiment rooted at \(w\). The [exact singleton-product theorem](exact-singleton-product-transport.md), Sections 3–4, proves that both gains are nonnegative. With

\[
g=G_{uw},\qquad
q_u=g\frac{f_w}{f_u},\qquad
q_w=g\frac{f_u}{f_w},\qquad
\delta_x=\operatorname{Cov}_{Q_x}
\bigl(K_x-1,\mathbf1_{\{u\leftrightarrow w\}}\bigr),
\]

the same finite switching identity gives

\[
\frac{\delta_u}{q_u}=\Omega_w-\Omega_u+\alpha_u,\qquad
\frac{\delta_w}{q_w}=\Omega_u-\Omega_w+\alpha_w.
\tag{5}
\]

Thus small gains control the sum of these two normalized covariances but do not directly control either sign.

For a prospective modulus, define

\[
e_{\mathrm{pair}}=\max_{p\in P}
\left|\frac{G_{wp}}{G_{up}}-1\right|.
\tag{6}
\]

The construction will have \(e_{\mathrm{pair}}=0\) for every parameter, hence also \(S_w/S_u=1\) exactly, while

\[
\alpha_u+\alpha_w\longrightarrow0,\qquad
\Omega_u-\Omega_w\longrightarrow c>0,\qquad
\left(-\frac{\delta_u}{q_u}\right)_+\longrightarrow c.
\tag{7}
\]

Section 6 fixes \(g\), the actual root-edge parameter \(t_0=\tanh J_{uw}\), and \(k=3\). Consequently no function of \(\alpha_u,\alpha_w,e_{\mathrm{pair}}\) that tends to zero as its arguments approach the origin, with constants depending only on those fixed root parameters and \(k\), can bound either quantity in (7) uniformly over these finite graphs.

The standard finite representation and switching convention in (1) are those of [Aizenman–Duminil-Copin, arXiv:1912.07973v4, Section 3.1, equations (3.2)–(3.6)](https://arxiv.org/html/1912.07973v4#S3.SS1). Only the finite statements are used.

## 2. An exactly matched six-vertex family

Fix \(r,t\in(0,1)\), and write

\[
\mathfrak a=1+2r^2,\qquad
d(y)=1+3r^2y^2,\qquad
\ell(y)=1+(2+r^2)y^2.
\]

For sufficiently small \(y>0\), set

\[
x(y)=\frac{y(\mathfrak a+r^2y^2)}{r\,\ell(y)}.
\tag{8}
\]

For example, \(0<y<r/(2\mathfrak a)\) ensures \(0<x(y)<1\). The graph has vertices \(u,w,v,a,b,c\) and precisely the following edges:

| Edge class | Number of edges | Parameter \(\tanh J_e\) |
| --- | ---: | --- |
| \(uw\) | 1 | \(t\) |
| \(uv\) | 1 | \(x(y)\) |
| \(vp,\ p\in P\) | 3 | \(r\) |
| \(wp,\ p\in P\) | 3 | \(y\) |

This is \(K_{2,4}\), with hubs \(w,v\) and intermediate vertices \(u,a,b,c\). In this orientation, \(u\) enters the star through its center and \(w\) through its leaves. All edge couplings are positive and finite. The four weak edges are \(uv,wa,wb,wc\), since \(x(y)=(\mathfrak a/r)y+O(y^3)\).

First delete \(uw\). The remaining graph \(G^0_y\) consists of the pendant vertex \(u\), attached to \(v\) with parameter \(x\), and the five-vertex graph \(H_y\) on \(w,v,P\). To compute \(H_y\), trace each port spin in

\[
\prod_{p\in P}(1+r\sigma_v\sigma_p)(1+y\sigma_w\sigma_p).
\]

An unmarked port contributes \(1+ry\,\sigma_v\sigma_w\), while a marked port contributes \(r\sigma_v+y\sigma_w\). Averaging the remaining two hub spins gives the following exact normalized moments:

\[
\begin{aligned}
m&:=G_{wv}(H_y)=\frac{3ry+r^3y^3}{d},\\
c_v&:=G_{vp}(H_y)=\frac{r\,\ell}{d},&
c_w&:=G_{wp}(H_y)=\frac{y(\mathfrak a+r^2y^2)}{d},\\
F_v&:=g_{vabc}(H_y)=\frac{r(r^2+3y^2)}{d},&
F_w&:=g_{wabc}(H_y)=\frac{y(3r^2+y^2)}{d},\\
h_0&:=G_{ss'}(H_y)=\frac{r^2+y^2+2r^2y^2}{d},&
j_0&:=g_{vwss'}(H_y)=\frac{ry(2+r^2+y^2)}{d}.
\end{aligned}
\tag{9}
\]

Here \(p,s,s'\) denote distinct members of \(P\). Formula (9) is invariant under permutations of the ports. The common denominator \(d\) is the hub-spin average of \((1+ry\,\sigma_v\sigma_w)^3\). The current vacuum partition is \(\prod_{e\in E(H_y)}\cosh J_e\) times \(d\).

Integrating out the pendant spin \(u\) leaves the law on \(H_y\) unchanged and gives

\[
G_{up}(G^0_y)=x c_v,\qquad
G_{wp}(G^0_y)=c_w,\qquad
R(y):=G_{uw}(G^0_y)=x m.
\tag{10}
\]

By (8), \(x c_v=c_w\) exactly. Now restore the edge \(uw\). Its normalized spin insertion is \(1+t\sigma_u\sigma_w\), with denominator \(1+tR\). Thus

\[
\boxed{
G_{up}(G_y)=G_{wp}(G_y)
=\frac{(1+t)c_w}{1+tR}
}
\qquad(p\in P).
\tag{11}
\]

The equality holds for every permitted \(y\) and every \(t\in(0,1)\); it is not a first-order cancellation. The full root correlation, the two source moments, and the common spectator moment are

\[
\begin{aligned}
g&=\frac{t+R}{1+tR},\\
f_u&=\frac{xF_v+tF_w}{1+tR},&
f_w&=\frac{F_w+txF_v}{1+tR},\\
h_p=h&=\frac{h_0+txj_0}{1+tR}.
\end{aligned}
\tag{12}
\]

These are complete normalized spin formulas. In the current convention (1), their full source normalizers are explicitly

\[
Z_0(G_y)=
\left(\prod_{e\in E(G_y)}\cosh J_e\right)d(y)(1+tR(y)),
\qquad
Z_{A_u}=Z_0f_u,\quad
Z_{A_w}=Z_0f_w,\quad
Z_{\{u,w\}}=Z_0g.
\tag{13}
\]

Every displayed denominator is strictly positive. No law is assigned to a source partition at the limiting disconnected graph \(y=0\).

## 3. Exact source discrepancy and its nonzero limit

The matching of the individual port responses in (11) does not match the three-port response. Direct substitution of (8)–(9) gives

\[
\begin{aligned}
xF_v-F_w
&=\frac{y}{d\ell}
\left[(\mathfrak a+r^2y^2)(r^2+3y^2)
-(3r^2+y^2)\bigl(1+(2+r^2)y^2\bigr)\right]\\
&=-\frac{2y(1-r^2)(r^2-y^2)(1-y^2)}{d\ell}.
\end{aligned}
\tag{14}
\]

For \(0<y<r/(2\mathfrak a)\), this is strictly negative. Equation (12) consequently yields

\[
f_u-f_w
=-\frac{2(1-t)y(1-r^2)(r^2-y^2)(1-y^2)}
{d\ell(1+tR)}
<0.
\tag{15}
\]

All three terms in \(S_u\) and \(S_w\) agree by (11), so \(S_u=S_w=:S>0\). Therefore

\[
\Omega_u-\Omega_w
=S\,\frac{f_w-f_u}{f_uf_w}>0
\tag{16}
\]

at every permitted positive \(y\), with both source normalizers retained.

The exact formulas also give

\[
\begin{aligned}
x(y)&=\frac{\mathfrak a}{r}y+O(y^3),&
R(y)&=3\mathfrak a y^2+O(y^4),\\
G_{up}=G_{wp}&=\mathfrak a(1+t)y+O(y^3),&
h&=r^2+O(y^2),\\
f_u&=r^2(\mathfrak a+3t)y+O(y^3),&
f_w&=r^2(3+t\mathfrak a)y+O(y^3).
\end{aligned}
\tag{17}
\]

In particular, both source partitions vanish to exactly first order and their ratio has a positive nonunit limit. Dividing (17) only after retaining these leading coefficients gives

\[
\begin{aligned}
\Omega_u&\longrightarrow
\frac{3\mathfrak a(1+t)}{\mathfrak a+3t},&
\Omega_w&\longrightarrow
\frac{3\mathfrak a(1+t)}{3+t\mathfrak a},\\
\frac{f_w}{f_u}&\longrightarrow
\frac{3+t\mathfrak a}{\mathfrak a+3t},&
g&\longrightarrow t.
\end{aligned}
\tag{18}
\]

The limiting difference is

\[
\boxed{
c(t,r):=
\lim_{y\downarrow0}(\Omega_u-\Omega_w)
=\frac{6\mathfrak a(1-r^2)(1-t^2)}
{(\mathfrak a+3t)(3+t\mathfrak a)}>0.
}
\tag{19}
\]

The normalized spin expressions in (9)–(12) are rational in \(x,y,r,t\), and (8) is rational in \(y\). The vacuum prefactor in (13) is positive and analytic near \(y=0\). The expansions and their orders in (17) therefore follow from ordinary algebra at denominators bounded away from zero, rather than a formal expansion of a source probability at zero.

## 4. Why both augmentation gains vanish

### 4.1 The finite window estimate has no remote-port hypothesis

For a finite induced window \(W\supset\{u,w\}\) disjoint from \(P\), define

\[
b_W=1-\frac{G_{uw}(G[W])}{G_{uw}(G)},\qquad
M_W^{x,P}=
\sum_{p\in P}
\mathbf1_{\{x\notin C_p,\ C_p\cap W\ne\varnothing\}}.
\tag{20}
\]

The already proved [deterministic window estimate](deterministic-window-augmentation-modulus.md), Section 2, equations (9)–(11), is

\[
0\le\alpha_u\le E_{Q_w}M_W^{w,P}+2b_W,\qquad
0\le\alpha_w\le E_{Q_u}M_W^{u,P}+2b_W.
\tag{21}
\]

It holds on every finite ferromagnet under the stated window conditions. The remote-port geometry appears only in the later critical estimate of its terms, not in (21).

For clarity, its input is the exact component-deletion decomposition

\[
\alpha_u=E_{Q_w}M_u^{w,P}
+\sum_{p\in P}
\sum_{\substack{S\ni p\\S\cap\{u,w\}=\varnothing}}
Q_w(C_p=S)
\left[1-\frac{G_{uw}(G\setminus S)}{g}\right].
\tag{22}
\]

The bracket for a component avoiding \(W\) is at most \(b_W\), since the surviving graph contains \(G[W]\). Set \(\widehat K_W=\sum_{p\in P}\mathbf1_{\{C_p\cap W\ne\varnothing\}}=K_w+M_W^{w,P}\). The sum of the avoiding port probabilities is \(3-E_{Q_w}\widehat K_W\le2\), since \(K_w\ge1\). Components meeting \(W\) but avoiding both roots contribute at most \(E(M_W^{w,P}-M_u^{w,P})\), which absorbs the first term in (22). This proves (21) with its factor two. No current is restricted to the window or removed from an arbitrary connection event. The domain comparison follows from finite GKS; in the present convention the correlation-product inequality itself is an immediate consequence of dropping the nonnegative switching indicator in (3.6) of the cited primary source.

For the six-vertex graph take \(W=\{u,w\}\). Then \(G_{uw}(G[W])=t\), and (12) gives the exact truncation difference

\[
b_W
=1-\frac{t(1+tR)}{t+R}
=\frac{(1-t^2)R}{t+R}
=O(y^2).
\tag{23}
\]

### 4.2 Full integer-current count across the weak cut

Let \(\mathcal E_{\mathrm{cut}}=\{uv,wa,wb,wc\}\), the edges joining \(W\) to its complement \(\{v,a,b,c\}\), and write

\[
L_{\mathrm{cut}}(n_0,n_{A_x})
=\sum_{e\in\mathcal E_{\mathrm{cut}}}
\bigl(n_0(e)+n_{A_x}(e)\bigr).
\]

Under \(Q_x\), the total source set is \(A_x=\{x,a,b,c\}\), and exactly one source lies in \(W\). Summing the degree parities over \(W\) therefore shows that \(L_{\mathrm{cut}}\) is odd.

The root component contains another source, hence at least one port, so it uses a positive cut edge. If \(M_W^{x,P}>0\), a different component contains a port and meets \(W\), and it uses a different positive cut edge. Thus

\[
M_W^{x,P}>0
\quad\Longrightarrow\quad
L_{\mathrm{cut}}\ge3.
\tag{24}
\]

This is a statement about the full integer counts in both currents, including their even positive counts.

Let \(J_{\mathrm{cut}}(y)=\sum_{e\in\mathcal E_{\mathrm{cut}}}J_e(y)=O(y)\). All remaining couplings stay bounded as \(y\downarrow0\). Ignoring source restrictions only increases the unnormalized weight of the event in (24), so

\[
\begin{aligned}
&\sum_{\substack{\partial n_0=0,\ \partial n_{A_x}=A_x\\
L_{\mathrm{cut}}\ge3}}
w(n_0)w(n_{A_x})\\
&\hspace{1cm}\le
\exp\!\left(2\sum_{e\notin\mathcal E_{\mathrm{cut}}}J_e\right)
\sum_{\ell\ge3}\frac{(2J_{\mathrm{cut}}(y))^\ell}{\ell!}
=O(y^3).
\end{aligned}
\tag{25}
\]

The factor two inside the exponential series sums both colors. On the other hand, (13) and (17) give

\[
Z_0(G_y)Z_{A_x}(G_y)
=Z_0(G_y)^2f_x(G_y)
=c_xy+O(y^3),\qquad c_x>0.
\tag{26}
\]

The current vacuum normalizer has a positive finite limit. Dividing (25) by the actual denominator (26), rather than by an order-one quantity, proves

\[
Q_x(L_{\mathrm{cut}}\ge3)=O(y^2),\qquad
E_{Q_x}M_W^{x,P}\le3Q_x(L_{\mathrm{cut}}\ge3)=O(y^2).
\tag{27}
\]

Combining (21), (23), and (27) yields

\[
\boxed{0\le\alpha_u,\alpha_w\le C_{t,r}y^2.}
\tag{28}
\]

No sign of a Taylor coefficient of \(x(y)\) is needed in (25); only positivity of the actual couplings and \(J_{\mathrm{cut}}(y)=O(y)\) enter.

### 4.3 A separate check using the root-excluding pair bound

For \(W=\{u,w\}\), \(M_W^{w,P}=M_u^{w,P}\). The [root-excluding switching theorem](source-multiplicity-response.md), Section 2, equation (7), gives directly

\[
E_{Q_w}M_u^{w,P}
\le
2\sum_{\{s,s'\}\subset P}
\frac{G_{us}G_{us'}\,g_{A_w\setminus\{s,s'\}}}{f_w}
=
2\sum_{\{s,s'\}\subset P}
\frac{G_{us}G_{us'}G_{wp}}{f_w},
\tag{29}
\]

where \(p\) is the remaining port. The hypothesis is \(u\notin A_w\), which holds. The three root-to-port factors are each \(O(y)\), while \(f_w\) is positive of order \(y\), so the right side is \(O(y^2)\). Reversing the roots proves the other bound. This confirms (27) through a different already established switching estimate, without a remote-distance hypothesis. It retains the factor two from the unordered port-pair sum and the source denominator \(f_w\).

## 5. The normalized covariance remains nonzero

Equations (5), (19), and (28) now imply

\[
\begin{aligned}
e_{\mathrm{pair}}&=0,& S_u&=S_w,\\
\alpha_u+\alpha_w&=O(y^2),&
\frac{\delta_u}{q_u}&\longrightarrow-c(t,r),&
\frac{\delta_w}{q_w}&\longrightarrow c(t,r).
\end{aligned}
\tag{30}
\]

Neither conditioning probability vanishes:

\[
q_u\longrightarrow
t\frac{3+t\mathfrak a}{\mathfrak a+3t}>0,\qquad
q_w\longrightarrow
t\frac{\mathfrak a+3t}{3+t\mathfrak a}>0.
\tag{31}
\]

They are genuine probabilities from the source switch, with product \(g^2\). The first limit is below one because \(\mathfrak a(1-t^2)>0\); the second is below one as well. The raw negative covariance also has a nonzero limit.

For example, \(t=r=1/2\) gives

\[
\Omega_u\to\frac94,\qquad
\Omega_w\to\frac95,\qquad
\frac{f_w}{f_u}\to\frac54,\qquad
q_u\to\frac58,\qquad
q_w\to\frac25,
\]

\[
\boxed{
\frac{\delta_u}{q_u}\to-\frac9{20},\qquad
\delta_u\to-\frac9{32},\qquad
\alpha_u+\alpha_w=O(y^2),\qquad
G_{up}=G_{wp}\quad\text{for every }p.
}
\tag{32}
\]

In particular, knowing only that \(S_w/S_u\to1\) would also fail: this family has equality of the two sums at every parameter. The identity \(S_x=f_x\Omega_x\) retains a varying source normalizer, despite all of the individual two-point equalities.

## 6. Fixing both the full root correlation and the actual root edge

Fix \(0<t_0<g_*<1\), and retain the same \(r\), \(y\), and matching function \(x(y)\). The correlation \(R(y)=xm\) in the graph with \(uw\) deleted does not depend on the root-edge coupling. Replace the effective root-edge parameter \(t\) by

\[
t_{\mathrm{eff}}(y)=
\frac{g_*-R(y)}{1-g_*R(y)}.
\tag{33}
\]

For all sufficiently small positive \(y\), \(t_0<t_{\mathrm{eff}}(y)<1\), and \(t_{\mathrm{eff}}(y)=g_*+O(y^2)\). Equation (12) gives exactly

\[
\frac{t_{\mathrm{eff}}(y)+R(y)}
{1+t_{\mathrm{eff}}(y)R(y)}=g_*.
\tag{34}
\]

To retain an actual edge \(uw\) with parameter \(t_0\), replace the effective edge by that fixed edge together with an internally disjoint three-edge path \(u-z_1-z_2-w\). Give each path edge parameter \(\tau(y)^{1/3}\), where

\[
\tau(y)=
\frac{t_{\mathrm{eff}}(y)-t_0}
{1-t_0t_{\mathrm{eff}}(y)}
\in(0,1).
\tag{35}
\]

The path has effective parameter \(\tau\), and its parallel combination with the actual edge has parameter \((t_0+\tau)/(1+t_0\tau)=t_{\mathrm{eff}}\). This is a simple eight-vertex graph, and its auxiliary couplings approach finite positive limits.

The [two-terminal replacement lemma](augmentation-only-modulus-obstruction.md), Section 4, preserves all retained spin moments and all retained-mark two-current connectivity in (2)–(5). Its normalization can also be checked directly here. For one current, a two-terminal network \(B\) whose interior has no sources has terminal sectors of weights \(Z_0(B)\) and \(Z_{uw}(B)=t_BZ_0(B)\), where \(t_B=G_B(u,w)\). The effective edge has the same sector ratio, with a common factor \(Z_0(B)/\cosh J_{\mathrm{eff}}\) that cancels in every normalized retained source law. In two colors a sourced terminal sector forces connection; when both sectors are vacuum, switching gives

\[
Q_B^{0,0}(u\leftrightarrow w)
=\frac{Z_{uw}(B)^2}{Z_0(B)^2}=t_B^2.
\tag{36}
\]

This is exactly the connection probability of the effective edge conditioned on both colors being even. Since the network has only the two terminal attachments and has no other retained marks or sources, these facts preserve the entire connectivity partition of retained vertices, not merely spin correlations. They apply to all four source experiments in (2) and (4).

In the expanded graph choose \(W=\{u,w,z_1,z_2\}\). Its free correlation is \(G_{uw}(G[W])=t_{\mathrm{eff}}(y)\), hence

\[
b_W=1-\frac{t_{\mathrm{eff}}(y)}{g_*}=O(y^2).
\tag{37}
\]

The weak cut remains precisely \(\{uv,wa,wb,wc\}\). The parity argument (24) is unchanged: there is one root source inside the larger window, and two different source components touching the cut require at least three total strands. All strong couplings in (25) remain bounded, and (26) retains a positive linear coefficient. Therefore (28) also holds directly in this expanded graph.

All equalities in (11) remain exact for the varying parameter \(t_{\mathrm{eff}}(y)\), and the normalized limits in (18)–(19) are unchanged with \(t\) replaced by \(g_*\). We have proved:

**Theorem.** For every \(r\in(0,1)\) and every \(0<t_0<g_*<1\), there is a one-parameter family of finite connected zero-field ferromagnetic simple graphs with fixed roots \(u,w\) and three distinct ports such that

\[
\boxed{
\begin{gathered}
\tanh J_{uw}\equiv t_0,\qquad G_{uw}\equiv g_*,
\qquad G_{up}=G_{wp}>0\quad(p\in P),\\
S_u=S_w,\qquad
0\le\alpha_u,\alpha_w\le C_{r,g_*,t_0}y^2,\\
\Omega_u-\Omega_w\longrightarrow c(g_*,r)>0,\qquad
\frac{\delta_u}{q_u}\longrightarrow-c(g_*,r).
\end{gathered}
}
\tag{38}
\]

In particular, a bound

\[
\left(-\frac{\delta_u}{q_u}\right)_+
\le F_{g_*,t_0,3}
\bigl(\alpha_u,\alpha_w,e_{\mathrm{pair}}\bigr)
\]

cannot hold uniformly over finite graphs if \(F_{g_*,t_0,3}\) tends to zero at \((0,0,0)\). The same obstruction applies to a modulus for \(|\Omega_u-\Omega_w|\), to a modulus using \(S_w/S_u-1\), and to a modulus whose arguments include all three port ratios separately. The stronger exact two-point matching makes any rate assigned to their error irrelevant to this universal claim.

## 7. Moving the ports to arbitrary graph distance

The obstruction can have mutually distant ports without changing any of the normalized quantities in (38). Attach a disjoint pendant path at each of \(a,b,c\), use its endpoint as the new port, and give its edges any positive finite couplings. Let \(\rho_p\) be the product of their \(\tanh J_e\) parameters.

Tracing each path multiplies a spin moment containing its endpoint by \(\rho_p\). Thus

\[
G'_{xp}=\rho_pG_{xp},\qquad
f'_x=\rho_a\rho_b\rho_cf_x,\qquad
h'_p=\prod_{q\ne p}\rho_q\,h_p,
\qquad
S'_x=\rho_a\rho_b\rho_cS_x.
\tag{39}
\]

The two-point matching, both \(\Omega\)'s, and their difference are unchanged. The full root correlation also stays unchanged.

For the current quantities, every edge of a pendant path is odd in the color containing that endpoint source and even in the other color. The path is therefore surely present in their union. Its complete weights factor from the normalized core laws, leaving precisely the source experiments in (2) and (4). After cancellation of those path partition factors, all four experiments have the same normalized core laws and retained connectivity as before. Consequently their augmentation means, \(\alpha\)'s, \(q\)'s, and \(\delta\)'s are unchanged as well.

The three path lengths may tend to infinity with \(y\downarrow0\). Distances from the endpoints to both roots and between distinct endpoints then tend to infinity. This uses exact factorization, so the constant in (28) is the core constant and does not grow with those path lengths. This is a graph-distance construction with nonuniform couplings; no induced cubic or homogeneous realization of the exactly matched family is asserted.

## 8. The odd response invisible to all three port spins

The source discrepancy has a simple finite spin-space explanation. At \(y=0\), the exterior graph on \(v,P\) is the three-leaf star with edge parameter \(r\). Write its law as \(\langle\cdot\rangle_{\mathrm{star}}\) and set

\[
b=\frac{r}{\mathfrak a},\qquad
\phi=\sigma_v-b(\sigma_a+\sigma_b+\sigma_c).
\tag{40}
\]

Conditioning on the center makes the three leaves independent. It gives

\[
\begin{aligned}
\langle\phi\,\sigma_p\rangle_{\mathrm{star}}
&=r-b(1+2r^2)=0\qquad(p\in P),\\
\langle\phi\,\sigma_a\sigma_b\sigma_c\rangle_{\mathrm{star}}
&=r^3-3br^2
=-\frac{2r^3(1-r^2)}{\mathfrak a}\ne0,\\
\langle\phi^2\rangle_{\mathrm{star}}
&=\frac{1-r^2}{\mathfrak a}>0.
\end{aligned}
\tag{41}
\]

Thus orthogonality to all individual port spins does not remove the three-spin response.

To relate this directly to the graph, put \(\varepsilon=\mathfrak a y/r\). The weak couplings in the exact family satisfy

\[
J_{uv}=\varepsilon+O(\varepsilon^3),\qquad
J_{wp}=b\varepsilon+O(\varepsilon^3).
\tag{42}
\]

For any odd spin observable \(O\) on the exterior star, differentiation at the decoupled graph gives

\[
\left.\frac{d}{d\varepsilon}
\bigl(\langle\sigma_uO\rangle-\langle\sigma_wO\rangle\bigr)
\right|_{\varepsilon=0}
=(1-t)\langle\phi O\rangle_{\mathrm{star}}.
\tag{43}
\]

Indeed, the first-order interaction is \(\varepsilon[\sigma_u\sigma_v+b\sigma_w(\sigma_a+\sigma_b+\sigma_c)]\); the isolated root pair has correlation \(t\), and the two blocks are independent at zero. For \(O=\sigma_p\), (43) vanishes. For \(O=\sigma_a\sigma_b\sigma_c\), it does not. The explicit choice (8) cancels the higher-order individual-port discrepancy as well, leaving the exact equalities (11).

This identifies the information missing from an argument that uses only \(\alpha\) and the port two-point ratios. The weak attachment pattern has a nonzero odd component beyond those three linear probes. The three-source conditioning changes the mixture of its two attachment channels by a fixed amount even though all two-point probes match. Controlling that component in the actual bulk would require further spatial information about the source-conditioned law or about these higher odd responses.

## 9. Scope, sources, and verification boundary

The graph formulas and the exact matching in Sections 2–3 are derived by finite spin tracing. The augmentation estimate uses complete integer-current tails and the already proved finite window inequality; Section 4.3 checks its order through the independently established root-excluding switching estimate. The fixed-root-parameter extension retains every normalization through the two-terminal sector argument. No computational graph search, current-count cutoff, numerical extrapolation, or infinite-volume passage is part of this proof.

The exact identities from [exact-singleton-product-transport.md](exact-singleton-product-transport.md) were reused from this branch's earlier complete review. The targeted reads for this continuation covered the finite statement and proof in Sections 1–2 of [deterministic-window-augmentation-modulus.md](deterministic-window-augmentation-modulus.md), the complete root-excluding proof in Section 2 of [source-multiplicity-response.md](source-multiplicity-response.md), and the full [augmentation-only-modulus-obstruction.md](augmentation-only-modulus-obstruction.md), including its two-terminal lemma. The primary finite current convention and switching statement were reopened in Aizenman–Duminil-Copin, arXiv:1912.07973v4, Section 3.1; no claim here relies on that paper's infinite-volume footnote.

The three-leaf-star mechanism was found independently in this branch and the source-multiplicity branch, with the roots initially reversed and the small parameter rescaled. The source-multiplicity branch independently checked the exact two-hub formulas and the matching function (8); the root checked the leading source normalizers and suggested fixing both root parameters. Those exchanges are disclosed as collaboration, not counted as a separate completed full-file review. A separate full review is to be frozen against this final author file.

The earlier cycle obstruction fails the actual per-port ratio input by a fixed amount. The present construction removes that specific defect and proves that the scalar ratio input, even in its exact form, cannot by itself repair an augmentation-only modulus uniformly over finite ferromagnets. It does not model the full critical lattice: its weak couplings and adjustable source channels retain information that a genuine bulk mixing theorem may suppress. The actual critical question therefore continues to depend on that additional spatial structure.
