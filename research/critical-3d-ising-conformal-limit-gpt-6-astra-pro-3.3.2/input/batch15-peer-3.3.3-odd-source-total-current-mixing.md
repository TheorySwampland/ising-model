# Transporting an arbitrary odd remote source set through a pair-current mixture

Written 2026-10-06. The finite comparison below converts one-root, many-source **total-current** exterior mixing into two-source single-current exterior mixing and the already controlled nonroot-window error. Its application is to the specified nearest-neighbor critical free state on \(\mathbb Z^3\). It proves uniform qualitative root transport for each fixed odd number of remote ports, including the full exterior total-current law. The bound retains the actual two-source mixing modulus; no power rate for that modulus or first-order conformal cancellation is asserted.

The three-port qualitative spin-channel conclusion was already obtained in [annealed-domain-mixing.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/annealed-domain-mixing.md). The additional construction here is a positive mixture for arbitrary odd source number, its exact inverse exterior tilt, and a comparison of the complete exterior total-current measures. No claim of literature priority is made.

## 1. Finite laws and the common exterior observable

Start on a finite connected zero-field ferromagnetic graph \(G=(V,E)\) with positive finite couplings. Use the complete current sums

\[
w(n)=\prod_{e\in E}\frac{J_e^{n_e}}{n_e!},\qquad
Z_A=\sum_{\partial n=A}w(n),\qquad
g_A=\frac{Z_A}{Z_0},\qquad
\mu_A(n)=\frac{w(n)}{Z_A}\mathbf1_{\{\partial n=A\}}.
\tag{1}
\]

Let \(P\) be a set of \(k\) distinct ports, with \(k\ge1\) odd, and let \(u,v\notin P\) be distinct roots. All normalizers used below are positive. For \(x\in\{u,v\}\), put

\[
A_x=\{x\}\cup P,\qquad
f_x=g_{A_x},\qquad
\nu_x=\mathcal L(n_0+n_{A_x}),\quad
(n_0,n_{A_x})\sim\mu_0\otimes\mu_{A_x}.
\tag{2}
\]

For an actual integer total current \(N\), let \(C_x(N)\) be its positive-support component containing \(x\), and define

\[
K_x=|P\cap C_x|,\qquad \Omega_x=E_{\nu_x}K_x.
\tag{3}
\]

Each component has even total source parity. Thus \(K_x\) is odd and \(1\le K_x\le k\).

Fix a vertex set \(W\supset\{u,v\}\) disjoint from \(P\). The exterior sigma algebra \(\mathcal E_W\) keeps **every edge not wholly inside \(W\)**, including crossing edges. Write \(\nu_x^{\mathrm{ext}}\) for the restriction to this sigma algebra. Define

\[
M_W^x=\sum_{\substack{C\text{ component of }N\\C\cap W\ne\varnothing,\ x\notin C}}
|C\cap P|,
\]

\[
\widehat K_W=
\bigl|\{p\in P:p\leftrightarrow W
\text{ using only edges in }E\setminus E(W)\}\bigr|.
\tag{4}
\]

This is the common exterior observable from [source-multiplicity-response.md, §4](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/source-multiplicity-response.md). Its deterministic identity is

\[
\boxed{\widehat K_W=K_x+M_W^x.}
\tag{5}
\]

Indeed, a port component meets \(W\) exactly when its port-to-\(W\) path has a first-entry segment using no internal edge of \(W\). The root component contributes \(K_x\); every other component meeting \(W\) contributes its port count once. These port sets are disjoint. In particular \(1\le\widehat K_W\le k\) on either source law. The other contributing components have even port count.

The total-variation convention throughout is
\(\operatorname{TV}(\mu,\nu)=\sup_B|\mu(B)-\nu(B)|\).

## 2. An exact mixture biased by root multiplicity

For \(p\in P\), set

\[
B_p=P\setminus\{p\},\qquad h_p=g_{B_p},\qquad
S_x=\sum_{p\in P}G_{xp}h_p,\qquad G_{xp}=g_{\{x,p\}},
\]

\[
a_{x,p}=\frac{G_{xp}h_p}{S_x},\qquad
\gamma_{x,p}=\mathcal L(n_{xp}+n_{B_p}),
\quad(n_{xp},n_{B_p})\sim\mu_{\{x,p\}}\otimes\mu_{B_p}.
\tag{6}
\]

The coefficients \(a_{x,p}\) form a probability vector. Both summands in \(\gamma_{x,p}\) are genuine independent current laws; \(B_p\) may have any even cardinality.

### Proposition 1. Exact density

Let

\[
\lambda_x=\sum_{p\in P}a_{x,p}\gamma_{x,p}.
\]

Then, as measures on the full integer total current,

\[
\boxed{
S_x=f_x\Omega_x,\qquad
\frac{d\lambda_x}{d\nu_x}(N)=\frac{K_x(N)}{\Omega_x}.
}
\tag{7}
\]

**Proof.** The finite switching identity with all partition functions retained gives, for any bounded total-current function \(F\),

\[
G_{xp}h_p\,E_{\gamma_{x,p}}F
=f_x\,E_{\nu_x}\!\left[F\mathbf1_{\{x\leftrightarrow p\}}\right].
\tag{8}
\]

The switching compatibility condition for \(B_p\) is precisely \(x\leftrightarrow p\). To check this equivalence, a total-current component already contains an even number of \(A_x\)-sources. A component containing neither \(x\) nor \(p\), or containing both, has an even number of \(B_p\)-sources. If the two marked points belong to distinct components, each of those two components has an odd number of \(B_p\)-sources. On the other side of (8), the \(xp\)-current supplies an \(x\)-to-\(p\) path surely.

With \(F=1\), sum (8) over \(p\). The indicator sum is exactly \(K_x\), proving \(S_x=f_x\Omega_x\). Multiply (8) by \(1/S_x\), sum again, and use this normalization to obtain the density in (7). This proof sums every integer count; it contains no support-only approximation. \(\square\)

The mixture is generally different from \(\nu_x\). Treating them as equal would discard the factor \(K_x/\Omega_x\). Since \(K_x\in[1,k]\), this factor is bounded, but boundedness alone does not make it close to one.

## 3. Recovering the original exterior law by a common inverse tilt

Define on exterior configurations

\[
h_W=\frac{1}{\max(1,\widehat K_W)}.
\tag{9}
\]

It lies in \([1/k,1]\) everywhere and equals \(1/\widehat K_W\) almost surely under the laws under consideration. The use of the maximum only defines the function on null exterior records having no connected port.

Put

\[
e_x=E_{\nu_x}\frac{M_W^x}{\widehat K_W},
\qquad
\widehat\nu_x=\frac{h_W\lambda_x^{\mathrm{ext}}}
{\lambda_x^{\mathrm{ext}}(h_W)}.
\tag{10}
\]

### Proposition 2. A subprobability identity without a small denominator

For every exterior event \(F\),

\[
\Omega_x\int_F h_W\,d\lambda_x^{\mathrm{ext}}
=\nu_x^{\mathrm{ext}}(F)
-E_{\nu_x}\!\left[\frac{M_W^x}{\widehat K_W}\mathbf1_F\right].
\tag{11}
\]

Consequently

\[
\Omega_x\lambda_x^{\mathrm{ext}}(h_W)=1-e_x,
\qquad 0\le e_x\le1-\frac1k,
\]

\[
\boxed{
\operatorname{TV}(\nu_x^{\mathrm{ext}},\widehat\nu_x)
\le e_x
\le \nu_x(M_W^x>0).
}
\tag{12}
\]

**Proof.** Insert (7) into the left side of (11) and use (5):

\[
\Omega_x E_{\lambda_x}(h_W\mathbf1_F)
=E_{\nu_x}\!\left[\frac{K_x}{\widehat K_W}\mathbf1_F\right]
=E_{\nu_x}\!\left[
\left(1-\frac{M_W^x}{\widehat K_W}\right)\mathbf1_F\right].
\]

The omitted measure on the right of (11) is positive with mass \(e_x\). Also \(K_x/\widehat K_W\ge1/k\), so \(1-e_x\ge1/k\). After normalizing that positive remainder if it has nonzero mass, (11) reads

\[
\nu_x^{\mathrm{ext}}=(1-e_x)\widehat\nu_x+e_x\rho_x
\]

for some probability measure \(\rho_x\). This proves the TV bound, with no factor \(1/(1-e_x)\). The last bound in (12) follows from \(0\le M_W^x/\widehat K_W\le\mathbf1_{\{M_W^x>0\}}\). \(\square\)

We also need the following elementary normalization estimate.

### Lemma 3. A common positive tilt

If \(P,Q\) are probability measures and \(0<m\le h\le M<\infty\), then

\[
\operatorname{TV}\!\left(\frac{hP}{P(h)},\frac{hQ}{Q(h)}\right)
\le\frac{M}{m}\operatorname{TV}(P,Q).
\tag{13}
\]

**Proof.** Assume \(P(h)\ge Q(h)\); the other case follows by exchanging them. For any event \(F\),

\[
\frac{P(h\mathbf1_F)}{P(h)}
-\frac{Q(h\mathbf1_F)}{Q(h)}
\le\frac{(P-Q)(h\mathbf1_F)}{P(h)}
\le\frac{M}{m}\operatorname{TV}(P,Q).
\]

The last step uses that the positive part of the signed measure \(P-Q\) has mass \(\operatorname{TV}(P,Q)\). Taking the supremum of the positive difference suffices for two probability measures. \(\square\)

In the present application the condition number \(M/m\) is \(k\), independent of every source correlation and of the graph size.

## 4. The finite exterior comparison theorem

Define the two-source exterior discrepancies

\[
\epsilon_p(W)=
\operatorname{TV}\!\left(
\mu_{\{u,p\}}|_{\mathcal E_W},
\mu_{\{v,p\}}|_{\mathcal E_W}
\right),
\]

\[
D_W=\operatorname{TV}(a_u,a_v)
+\sum_{p\in P}a_{u,p}\epsilon_p(W).
\tag{14}
\]

Here the restrictions in \(\epsilon_p\) concern a **single** current. The final comparison concerns the **sum** of two currents.

### Theorem 4. Transport through the mixture

For all finite graphs and source sets specified above,

\[
\boxed{
\operatorname{TV}(\nu_u^{\mathrm{ext}},\nu_v^{\mathrm{ext}})
\le e_u+e_v+kD_W.
}
\tag{15}
\]

In addition,

\[
\boxed{
|\Omega_u-\Omega_v|
\le k(k-1)D_W+k(e_u+e_v).
}
\tag{16}
\]

**Proof of (15).** For each \(p\), attach the same independent current with law \(\mu_{B_p}\) to either moved pair current, and add their exterior counts. This is one common Markov kernel, so

\[
\operatorname{TV}(\gamma_{u,p}^{\mathrm{ext}},
\gamma_{v,p}^{\mathrm{ext}})\le\epsilon_p(W).
\]

Add and subtract the mixture with weights \(a_{u,p}\) and component laws \(\gamma_{v,p}^{\mathrm{ext}}\). Convexity and the TV contraction of a mixing kernel give

\[
\operatorname{TV}(\lambda_u^{\mathrm{ext}},\lambda_v^{\mathrm{ext}})
\le D_W.
\tag{17}
\]

Apply Lemma 3 to the common \(h_W\), then use (12) and the triangle inequality. This proves (15).

**Proof of (16).** Equation (11) with \(F\) the whole space gives

\[
\frac1{\Omega_x}
=\lambda_x^{\mathrm{ext}}(h_W)+\frac{e_x}{\Omega_x}.
\]

The oscillation of \(h_W\) is \(1-1/k\). Thus (17) implies

\[
\left|\frac1{\Omega_u}-\frac1{\Omega_v}\right|
\le\left(1-\frac1k\right)D_W
+\frac{e_u}{\Omega_u}+\frac{e_v}{\Omega_v}.
\]

Multiply by \(\Omega_u\Omega_v\) and use \(1\le\Omega_u,\Omega_v\le k\). \(\square\)

The auxiliary current \(\mu_{B_p}\) is never required to satisfy a one-near/one-far source hypothesis. It is simply a common independent randomization in the proof of (17). This distinction permits arbitrary even \(|B_p|\) and arbitrary mutual geometry of its sources.

### Pair-weight and spin-ratio consequences

Suppose \(0\le\eta<1\) and

\[
\max_{p\in P}\left|\frac{G_{vp}}{G_{up}}-1\right|\le\eta.
\tag{18}
\]

Writing \(r_p=G_{vp}/G_{up}\) and
\(\bar r=\sum_pa_{u,p}r_p=S_v/S_u\), one has

\[
a_{v,p}=a_{u,p}\frac{r_p}{\bar r},\qquad
|\bar r-1|\le\eta,\qquad
\operatorname{TV}(a_u,a_v)
\le\frac{\eta}{1-\eta}.
\tag{19}
\]

The displayed TV estimate follows by bounding
\(\frac1{2\bar r}\sum_pa_{u,p}|r_p-\bar r|\)
by \(\eta/(1-\eta)\). Since \(f_x=S_x/\Omega_x\),

\[
\boxed{
\left|\frac{f_v}{f_u}-1\right|
\le\eta+(1+\eta)
\bigl[k(k-1)D_W+k(e_u+e_v)\bigr].
}
\tag{20}
\]

Indeed \(f_v/f_u=\bar r\,\Omega_u/\Omega_v\), and \(\Omega_v\ge1\). For \(k=1\), \(e_u=e_v=0\) and (20) reduces to the pair-ratio bound, as it should.

## 5. Passage to the actual critical free-current laws

Now fix the nearest-neighbor, zero-field Ising model at
\(\beta_c(\mathbb Z^3)\), in its specified free infinite-volume state.
The finite-source free-current laws and the no-infinite-component passage used here are the inputs already audited in [annealed-domain-mixing.md, §3](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/annealed-domain-mixing.md) and [source-multiplicity-response.md, §§1–2](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/source-multiplicity-response.md).

The order is important. First hold \(u,v,P,W\) fixed and exhaust the lattice by free boxes. The current partition ratios become the prescribed spin correlations. To pass (8) for a cylinder function, restrict every component meeting a marked source to fixed finite candidate sets. Connectivity and their zero crossing edges are then finite-coordinate events. Their switching identities pass through exhaustion. The relevant components are almost surely finite in the limiting finite-source laws, so summing these records yields (8) for cylinder functions and then the equality of measures by the monotone-class theorem.

This proves (7) on the infinite total-current space. The deterministic first-entry proof of (5) still applies. Equations (11)–(20) are now measure identities or bounded-observable estimates on that space, and hence follow directly. There is no interchange between an unbounded root likelihood and a growing random domain. In particular, the complete exterior sigma algebra is handled after establishing equality of full probability measures, not by declaring a nonlocal connection event to be a cylinder event.

### The primary two-source input and its window convention

The only additional mixing input is [Panis, arXiv:2406.15243v1, Theorem 2.4, (2.10)](https://arxiv.org/html/2406.15243v1#S2.SS1), at \(\beta=\beta_c\), with one sourced current. Its hypotheses permit any two near roots in a fixed box, one common far endpoint, and all exterior events. Section 5 supplies the three-dimensional qualitative proof. The concentration step is from [Aizenman–Duminil-Copin, arXiv:1912.07973v4, Proposition 6.6](https://arxiv.org/html/1912.07973v4#S6.SS2); the dimension-dependent decoupling is taken from Panis, not from a four-dimensional quantitative theorem. The present derivation uses neither near-critical uniformity nor finite-volume-uniform mixing.

For a fixed integer \(n\), define directly

\[
\mathfrak m_n(R)=
\sup_{\substack{x,x'\in\Lambda_n\\p\notin\Lambda_R}}
\operatorname{TV}\!\left(
\mu_{\{x,p\}}|_{E\setminus E(\Lambda_R)},
\mu_{\{x',p\}}|_{E\setminus E(\Lambda_R)}
\right),
\qquad R>n.
\tag{21}
\]

Then

\[
\boxed{\mathfrak m_n(R)\longrightarrow0\quad(R\to\infty).}
\tag{22}
\]

To match the exterior exactly, take \(N\) supplied by Panis for a prescribed tolerance and choose \(R\ge N+1\). Every nearest-neighbor edge not wholly in \(\Lambda_R\) has both endpoints outside \(\Lambda_N\); also \(p\notin\Lambda_R\) implies \(p\notin\Lambda_N\). Thus his estimate applies to all events in the restriction in (21). The supremum only decreases when \(R\) grows. No decay rate for \(\mathfrak m_n\) is supplied by this use of the theorem.

## 6. Uniform critical estimates for any fixed odd number of ports

Fix \(n\), a fixed odd \(k\), and \(0<\kappa<1/3\). Let \(u,v\in\Lambda_n\) be distinct, choose \(n+1\le R<m\), and suppose

\[
|P|=k,\qquad P\cap\Lambda_m=\varnothing.
\tag{23}
\]

All constants below are uniform in the directions, diameter, and mutual distances of \(P\).

The existing nonroot-source estimate gives

\[
e_x\le\nu_x(M_{\Lambda_R}^x>0)
\le C_\kappa R^2\binom{k}{2}(m-R)^{-\kappa},
\quad x\in\{u,v\}.
\tag{24}
\]

It is the probability version of [source-multiplicity-response.md, (12)–(13), (17e)](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/source-multiplicity-response.md). It removes all pairs involving the near root before using the critical bridge estimate.

The independently proved [adaptive two-point regularity](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/adaptive-spectral-regularity.md), telescoped over a bounded path between the two roots, gives

\[
\eta(P):=\max_{p\in P}
\left|\frac{G_{vp}}{G_{up}}-1\right|
\le C_{\kappa,n}m^{-\kappa}
\tag{25}
\]

for sufficiently large \(m\). In (14), \(\epsilon_p(\Lambda_R)\le\mathfrak m_n(R)\). Equations (15), (16), and (19)–(25) therefore prove the following theorem.

### Theorem 5. Actual critical odd-source transport

Under (23), for sufficiently large \(m\),

\[
\boxed{
\begin{aligned}
&\operatorname{TV}\!\left(
\nu_u|_{E\setminus E(\Lambda_R)},
\nu_v|_{E\setminus E(\Lambda_R)}
\right)
+|\Omega_u-\Omega_v|
+\left|\frac{g_{\{v\}\cup P}}{g_{\{u\}\cup P}}-1\right|\\
&\qquad\le
C_{\kappa,k,n}
\left[
\mathfrak m_n(R)+m^{-\kappa}
+R^2(m-R)^{-\kappa}
\right].
\end{aligned}
}
\tag{26}
\]

In particular, with \(R=\lfloor m^{\kappa/4}\rfloor\) once this contains \(\Lambda_{n+1}\),

\[
\boxed{
\text{left side of (26)}
\le C_{\kappa,k,n}
\left[
\mathfrak m_n(\lfloor m^{\kappa/4}\rfloor)
+m^{-\kappa/2}
\right]\longrightarrow0.
}
\tag{27}
\]

This is one limit uniform over all \(k\)-port sets in (23). Choosing a window for a tolerance before sending the ports away gives the same conclusion; (27) records a concrete growing-window choice while keeping the unknown mixing rate visible.

### The complete marked port partition

Record the connectivity partition of \(P\cup\{\star\}\), where \(\star\) represents the root \(x\); denote this finite-valued record by \(\mathcal R_x\). Its block containing \(\star\) specifies exactly which ports belong to \(C_x\). After deleting the internal edges of \(W\) and wiring its vertices into \(\star\), obtain the common exterior record \(\widehat{\mathcal R}_W\).

If \(M_W^x=0\), these two records agree. A component avoiding \(W\) is unaffected. The root component supplies the only port block meeting \(W\), and each of its ports reaches the wired vertex by a first-entry exterior path. Therefore, with \(\beta_x=\nu_x(M_W^x>0)\),

\[
\begin{aligned}
&\operatorname{TV}\!\left(
\mathcal L_{\nu_u}(N|_{\mathcal E_W},\mathcal R_u),
\mathcal L_{\nu_v}(N|_{\mathcal E_W},\mathcal R_v)
\right)\\
&\qquad\le
\beta_u+\beta_v+
\operatorname{TV}(\nu_u^{\mathrm{ext}},\nu_v^{\mathrm{ext}})
\le 2(\beta_u+\beta_v)+kD_W.
\tag{27a}
\end{aligned}
\]

The first comparison replaces each record by the same measurable exterior function and then contracts TV. In particular the full law of \(K_x\), every marked connection event, and their joint law with the exterior total current are stable under the root move, with the same qualitative critical modulus as in (26). This statement concerns the specified total current; adding another independently sampled current to its connectivity graph would require a new argument.

For distant repeated insertions in a spin product, reduce multiplicities modulo two first. An odd list has an odd surviving source set of cardinality at most its original length. The spin-ratio assertion consequently extends to such lists of bounded length, with the maximum of the finitely many constants for the possible surviving cardinalities. The current measures in (26) always use the surviving set.

### The previously unresolved normalized covariance

Return to fixed distinct roots \(u,v\), set \(g=G_{uv}>0\), and let

\[
q_u=g\,\frac{f_v}{f_u},\qquad
\delta_u=\operatorname{Cov}_{\mu_0\otimes\mu_{A_u}}
\left(K_u-1,\mathbf1_{\{u\leftrightarrow v\}}\right).
\]

The exact transport identity from [deterministic-window-augmentation-modulus.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/deterministic-window-augmentation-modulus.md) is

\[
\frac{\delta_u}{q_u}=\Omega_v-\Omega_u+\alpha_u,
\qquad \alpha_u\ge0.
\]

That note gives the actual critical bound

\[
\alpha_u\le C_{\kappa,k}R^2(m-R)^{-\kappa}
+(k-1)b_R,\qquad
b_R=1-\frac{G_{uv}(\Lambda_R,\mathrm{free})}{G_{uv}},
\quad b_R\downarrow0.
\]

Together with (26), this proves, in each direction,

\[
\boxed{
\left|\frac{\delta_u}{q_u}\right|
\le C_{\kappa,k,n}
\left[
\mathfrak m_n(R)+m^{-\kappa}
+R^2(m-R)^{-\kappa}+b_R
\right]\longrightarrow0
}
\tag{28}
\]

under the window choice in (27). This controls the individual normalized covariance in the actual critical limit. It does not assign a finite-separation sign to it.

## 7. What supplies the new control, and what remains open

The graph-uniform counterexamples in [augmentation-only-modulus-obstruction.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/augmentation-only-modulus-obstruction.md) and [two-point-and-augmentation-obstruction.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/two-point-and-augmentation-obstruction.md) concern attempts to use augmentation means and root-to-port pair data alone. The finite theorem (15) additionally requires the actual exterior law discrepancy \(\epsilon_p(W)\). The critical application supplies it through the separately proved spatial mixing theorem. Pair-data equality by itself does not imply this measure comparison on arbitrary finite graphs.

### An exact diagnostic for a two-terminal window

Suppose in a finite graph that the only vertices of \(W\) having edges to its complement are \(u,v\). Let \(p\notin W\),
\(\tau=G_{uv}(G[W])\in(0,1)\), and assume \(G_{up}(G)=G_{vp}(G)\). Then the single-current exterior discrepancy is exactly

\[
\boxed{
\operatorname{TV}\!\left(
\mu_{\{u,p\}}|_{\mathcal E_W},
\mu_{\{v,p\}}|_{\mathcal E_W}
\right)=\frac{1-\tau}{1+\tau}.
}
\tag{29}
\]

To prove this, fix an admissible outside current \(m\). Its odd boundary inside \(W\) is either \(\{u\}\) or \(\{v\}\); there is one outside source \(p\) and no other boundary attachment. Call these exterior sectors \(E_u,E_v\). In the first source law, the internal sector is vacuum on \(E_u\) and \(uv\)-sourced on \(E_v\), with complete weights \(Z_0(W)\) and \(Z_{uv}(W)=\tau Z_0(W)\). The second law reverses these two weights. The full source normalizers agree because \(G_{up}=G_{vp}\). Thus the exterior density of the second law relative to the first is \(\tau\) on \(E_u\) and \(1/\tau\) on \(E_v\).

Normalization forces the first law's sector probabilities to be \(1/(1+\tau)\) and \(\tau/(1+\tau)\); the second law has them reversed. Within either sector the conditional exterior laws agree. Their total variation is therefore exactly (29).

In the exactly matched counterexample, the root window is such a two-terminal network. Its \(\tau\) is the effective root-edge parameter, which tends to the fixed full correlation \(g_*<1\) in the version with both root parameters pinned. The two-source exterior discrepancy hence tends to \((1-g_*)/(1+g_*)>0\), even though its scalar pair errors are zero and its augmentation errors vanish. This calculates the missing measure input explicitly. It does not describe a sequence of growing boxes in the full critical lattice.

The current result closes the qualitative, arbitrary-fixed-odd-source version of the root-transport gap within this unit. The quantities \(\mathfrak m_n(R)\) and \(b_R\) retain their actual law definitions and qualitative convergence; the proof does not convert them into a polynomial rate. The roots remain in a fixed lattice box. Multiplying a one-step error by a macroscopic number of steps, or dividing it by the mesh in a derivative, has not been justified.

Thus neither a special-conformal Ward cancellation nor an infinitesimal conformal generator follows from (26)–(28). Fixed pure-power normalization, a full all-mesh non-Gaussian field limit, the requested rotation/OS and separated smoothness package, and full admissible Möbius covariance remain the original joint obligations. No one of O1–O5 is marked solved here.

All finite identities and normalization estimates above have complete proofs. The independent review is recorded in [review-odd-source-total-current-mixing.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-odd-source-total-current-mixing.md). This derivation uses no graph enumeration, current-count truncation, or numerical extrapolation.
