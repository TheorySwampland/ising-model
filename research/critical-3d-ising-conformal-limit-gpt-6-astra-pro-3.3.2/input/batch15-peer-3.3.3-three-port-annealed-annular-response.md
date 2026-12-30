# Annealing the three-port annular response before comparing sources

Written 2026-10-06 by the capacity investigator. For three remote ports, the good-record term in the deleted-domain recursion can be averaged before dividing by a deleted two-point function. The result is an exact source-weighted combination of avoidance probabilities. It gives a bound by the exterior total variation of a single pair current, with the original full-graph source weights retained.

The averaging mechanism and its exterior measurability were already proved in [annealed-domain-mixing.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/annealed-domain-mixing.md), §§1–3. The addition here is its application to the three-port annular term, including its port-count factor, ordinary fixed-source critical limit, and buffer-dependent cost in the annular deficit. The exterior comparison still contains an uncontrolled growing-source escape term. No new decay rate for the odd-source deficit or conformal response is asserted.

## 1. Read-only inputs and finite conventions

The starting snapshot is [dd9339ece1da808d4b62cc8e0d4a739f8e8a7ed3](https://github.com/TheorySwampland/ising-model/commit/dd9339ece1da808d4b62cc8e0d4a739f8e8a7ed3). The dependency fingerprints were read directly from the following frozen files.

| Input | SHA256 | Git blob | Adopted part |
|---|---|---|---|
| [annular-deficit-deleted-domain-recursion.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/annular-deficit-deleted-domain-recursion.md) | a119847567137d07ef839624e003b8b2d12a7f3416c520aceed2f8e4175fdf7e | e8350191c91225589b4b6cc5fc0ec433eafed158 | Complete records, compensation, buffers, (7)–(30) |
| [annealed-domain-mixing.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/annealed-domain-mixing.md) | 9a9a260ac7c2169e9af645adbf7c0683de1dc9c8e52e3dae04d3542bfda9222e | 4cefe26a41baa4b5a3ba434c6cd6aa2c6892b7f8 | §§1–3: common hole law, exterior avoidance event, fixed-source passage |
| [odd-source-annular-deficit.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/odd-source-annular-deficit.md) | de51edc43e285131f0ef17a3171bae990b265d39d3459fee8855685f9b530aa1 | 562a9d97f36b97b6d8753088c266562f00927f38 | Annular normalization and the deficit |
| odd-source-total-current-mixing.md | 5a104281b49128123dadf5cd230ae96f5a27a9b92dfcad7b31d4bae1fc9765b1 | d70cd8ba867c3f3d3dfe48806d13d7bb811eb8d4 | §§4–5: single-pair exterior input and its fixed-near-box scope |
| [quadratic-annular-source-comparison.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/quadratic-annular-source-comparison.md) | 1d583e82a901b530d883d7ed09029d4cf89e26f8415f766051d39569541a6f0c | 69250e88477e475c0659aa22615b92fb5910a8e0 | Exterior comparison (6), with the full source-tail coefficient |
| [critical-bubble-hardy-growth.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/critical-bubble-hardy-growth.md) | 3ee408346c6e3a7f8882b1a16e6b8a5f4cb12cc6a6f82d516772c6e71fc33669 | fc7b6a9e885b49b49d32bb7dbfece789aa22b1da | Global and annular bubble lower bounds |
| [three-dimensional-flux-input-budget.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/three-dimensional-flux-input-budget.md) | 8f00c9fefd4a12eb659f5bd42bf782ca7ea85d23b4e868913739be11daa9d651 | 08d00f899783503b3b47649dd83276124418fe71 | Squared susceptibility and bubble upper budgets for the source tail |
| source-normalized-return-flux.md | b0ee67e80a59355e88e45967faa373f678f315f2b318b93e3bfacb62227fc93c | 9b34dd1fa00137e1210e3dd0ef1dc438a76767c7 | Pair-source denominator and cylinder escape passage |

Start on a finite connected graph \(\Gamma=(\mathcal V,E)\), with positive finite ferromagnetic couplings, zero field, and complete integer-current partitions

\[
w_\Gamma(n)=\prod_{e\in E}\frac{J_e^{n_e}}{n_e!},
\qquad
Z_A^\Gamma=\sum_{\partial n=A}w_\Gamma(n),
\qquad
g_A^\Gamma=Z_A^\Gamma/Z_0^\Gamma.
\tag{1}
\]

Let \(\mu_A^\Gamma\) be the probability law with these weights and sources \(A\), and write \(Q_\Gamma^{A,C}=\mu_A^\Gamma\otimes\mu_C^\Gamma\), in the indicated color order. All full-graph even-source partitions are positive. A correlation on an induced deleted graph is extended by zero if a required endpoint has been deleted; the corresponding raw source partition is assigned zero as well. A pair correlation is also zero if its two retained endpoints lie in different positive-coupling components.

Fix three distinct ports \(P\), a root \(u\notin P\), and a finite connected buffer \(B\) containing \(u\) and a nonempty marker set \(\mathcal A\), with \(B\cap P=\varnothing\) and \(u\notin\mathcal A\). Put

\[
f_x=g_{xP}^\Gamma,\qquad
V=\sum_{z\in\mathcal A}G_{uz}^\Gamma,\qquad
\ell(z)=G_{uz}^\Gamma/V.
\tag{2}
\]

Thus \(\ell\) is a probability vector. The source record law remains \(Q_u=Q_\Gamma^{uP,0}\). Unless necessary for comparison of domains, a superscript \(\Gamma\) is suppressed.

## 2. A single opposite-pair hole law with all zero sectors retained

For each remaining port \(p\in P\), write \(\{a,b\}=P\setminus\{p\}\), and use the reference law

\[
Q_{ab}=Q_\Gamma^{0,ab}=\mu_0^\Gamma\otimes\mu_{ab}^\Gamma.
\]

Here the first color is vacuum and the second has sources \(a,b\). Its component \(D=C_a\) in the total current necessarily contains \(b\), since the second color itself connects the two sources.

For any \(D\supset\{a,b\}\), let \(O_D=\Gamma[\mathcal V\setminus D]\) and

\[
\mathcal I_{ab}(D)=
\sum_{\substack{\partial m_1=0,\ \partial m_2=ab\\
m_1+m_2\text{ connects all vertices of }D}}
w_{\Gamma[D]}(m_1)w_{\Gamma[D]}(m_2).
\tag{3}
\]

Impossible inside constraints give zero. This is the same inside weight as the \((ab,0)\) version of the previous recursion: exchanging the two inside colors preserves this total-support event and every factorial weight. It does not identify arbitrary colored observables.

Every crossing count is zero when \(C_a=D\). The full reference record mass is therefore

\[
q_{ab}(D):=Q_{ab}(C_a=D)
=\frac{\mathcal I_{ab}(D)(Z_0^{O_D})^2}
{Z_0^\Gamma Z_{ab}^\Gamma}.
\tag{4}
\]

For any \(D\) meeting \(P\) and avoiding \(u\), let \(q_u(D)=Q_u(C_q=D)\), where \(q\) is any element of \(P\cap D\). The value is independent of that choice. On a good record \(D\cap B=\varnothing\) whose two contained ports are \(a,b\), this probability is

\[
q_u(D)=
\frac{\mathcal I_{ab}(D)Z_{up}^{O_D}Z_0^{O_D}}
{Z_{uP}^\Gamma Z_0^\Gamma}
=\frac{G_{ab}^\Gamma}{f_u}\,
q_{ab}(D)G_{up}^{O_D}.
\tag{5}
\]

The right side is defined as zero if \(p\in D\). Such a set would contain all three ports and cannot be a positive nonroot component of \(Q_u\). If \(p\notin D\) but is disconnected from \(B\) in \(O_D\), its \(up\)-partition is zero. These zeros are retained, not divided out.

The connected buffer is still present in \(O_D\). Thus \(u\) and every \(z\in\mathcal A\) lie in the same component of \(O_D\). In particular, on a good record, \(G_{up}^{O_D}\) and \(G_{zp}^{O_D}\) are simultaneously positive or zero. On positive records the division-free cancellation is

\[
q_u(D)\frac{G_{zp}^{O_D}}{G_{up}^{O_D}}
=\frac{G_{ab}^\Gamma}{f_u}\,
q_{ab}(D)G_{zp}^{O_D}.
\tag{6}
\]

On zero records, the product on the left means its zero-weight contribution, and the right side is also zero. Formula (6) does not remove the full source normalizer \(f_u\).

Define, for any \(x\in B\),

\[
K_B^{ab}(x,p)
=\sum_D q_{ab}(D)\,
\mathbf1_{\{D\cap B=\varnothing\}}G_{xp}^{O_D}.
\tag{7}
\]

This finite expectation uses a probability law, while the original \(q_u\)-measure in the port-count sum need not have mass one.

There is an exact bounded-probability representation. Set

\[
\mathsf A_B(x,p;ab)
=Q_\Gamma^{xp,ab}(C_a\cap B=\varnothing).
\]

Then

\[
\boxed{K_B^{ab}(x,p)=G_{xp}^\Gamma\,\mathsf A_B(x,p;ab).}
\tag{8}
\]

To check the normalization, the record \(D\cap B=\varnothing\) under \(Q^{xp,ab}\) has inside sources \((0,ab)\) and outside sources \((xp,0)\). Its raw mass is

\[
\frac{\mathcal I_{ab}(D)Z_{xp}^{O_D}Z_0^{O_D}}
{Z_{xp}^\Gamma Z_{ab}^\Gamma}
=q_{ab}(D)\frac{G_{xp}^{O_D}}{G_{xp}^\Gamma}.
\tag{9}
\]

If \(D\) contains \(p\), the \(xp\)-current forces \(x\) into its total component, contradicting avoidance of \(B\). The event on the left is then impossible, precisely matching the zero-extended correlation on the right. If the deleted domain separates \(p\) from \(B\), the outside partition in (9) is zero. Summing (9) proves (8) in every source sector. No vacuum-hole probability is divided out.

## 3. The factor two and the exact annealed annular formula

Retain the good-record term of the previous recursion:

\[
\tau_{\mathcal A}(B)
=\sum_{q\in P}
\sum_{\substack{D\ni q\\D\cap B=\varnothing}}
q_u(D)\left[
1-\sum_{z\in\mathcal A}\ell(z)
\frac{g_{z(P\setminus D)}^{O_D}}
     {g_{u(P\setminus D)}^{O_D}}
\right].
\tag{10}
\]

Only positive records require the displayed ratio; zero records contribute zero. A positive good nonroot component contains exactly two ports. It therefore appears twice in the sum over \(q\), and has one unique remaining port \(p\). Applying (5)–(7), with that remaining port as the outer summation index, gives

\[
\boxed{
\tau_{\mathcal A}(B)
=\frac2{f_u}\sum_{p\in P}G_{ab}
\left[
K_B^{ab}(u,p)
-\sum_{z\in\mathcal A}\ell(z)K_B^{ab}(z,p)
\right],
\qquad \{a,b\}=P\setminus\{p\}.
}
\tag{11}
\]

The factor two is a port multiplicity. It is not a total-variation convention or an extra current color.

Let

\[
\omega_p=\frac{G_{up}G_{ab}}{f_u},\qquad
\zeta_p(z)=\frac{G_{zp}}{G_{up}},\qquad
\Omega_u=\sum_{p\in P}\omega_p.
\tag{12}
\]

Ordinary switching gives \(\Omega_u=E_{Q_u}|P\cap C_u|\), so \(1\le\Omega_u\le3\). Each \(\omega_p\) is positive, and these coefficients sum to \(\Omega_u\), not generally to one. Substituting (8) in (11) gives the complete source-weighted identity

\[
\boxed{
\tau_{\mathcal A}(B)
=2\sum_{p\in P}\omega_p
\left[
\mathsf A_B(u,p;ab)
-\sum_{z\in\mathcal A}\ell(z)\zeta_p(z)
\mathsf A_B(z,p;ab)
\right].
}
\tag{13}
\]

The weights \(\ell(z)\) still use the full-graph \(G_{uz}\). They have not been replaced by deleted-domain weights.

### Exterior measurability

Write \(\mathcal E_B=E(\Gamma)\setminus E(B)\), including every crossing edge. Since \(a\notin B\), a positive path from \(a\) to \(B\) can be stopped at its first vertex in \(B\). Every edge of that segment belongs to \(\mathcal E_B\). Consequently the event \(C_a\cap B=\varnothing\) in (8) depends only on the two currents on \(\mathcal E_B\).

Fix the second color with its unchanged law \(\mu_{ab}\). Averaging the avoidance indicator over that color gives a function in \([0,1]\) of the first color on \(\mathcal E_B\). The function is the same under \(\mu_{up}\) and \(\mu_{zp}\). Therefore

\[
\left|\mathsf A_B(u,p;ab)-\mathsf A_B(z,p;ab)\right|
\le
\epsilon_B^\Gamma(u,z;p),
\quad
\epsilon_B^\Gamma(u,z;p)
:=
\operatorname{TV}\!\left(
\mu_{up}^\Gamma|_{\mathcal E_B},
\mu_{zp}^\Gamma|_{\mathcal E_B}
\right).
\tag{14}
\]

This comparison uses a single pair-current exterior discrepancy. The independent \(ab\)-current is a common Markov kernel; it needs no near-source hypothesis of its own. There is no third current and no replacement of a sourced current by vacuum.

Set

\[
e_{\mathcal A}^\Gamma(B)=
\max_{\substack{p\in P\\z\in\mathcal A}}\epsilon_B^\Gamma(u,z;p),
\qquad
\eta_{\mathcal A}^\Gamma=
\max_{\substack{p\in P\\z\in\mathcal A}}
|\zeta_p(z)-1|.
\]

Splitting each summand in (13) as
\(\mathsf A_B(u,p;ab)-\mathsf A_B(z,p;ab)
+(1-\zeta_p(z))\mathsf A_B(z,p;ab)\), using \(0\le\mathsf A_B\le1\), and then averaging, proves

\[
\boxed{
|\tau_{\mathcal A}(B)|
\le2\sum_p\omega_p\sum_z\ell(z)
\left[\epsilon_B^\Gamma(u,z;p)+|\zeta_p(z)-1|\right]
\le2\Omega_u(e_{\mathcal A}^\Gamma(B)+\eta_{\mathcal A}^\Gamma)
\le6(e_{\mathcal A}^\Gamma(B)+\eta_{\mathcal A}^\Gamma).
}
\tag{15}
\]

No extra reference-cluster hit term occurs, because \(\tau_{\mathcal A}(B)\) already restricts to good records. The separate bad-record cost enters when this bound is used in the deficit recursion.

Equations (8), (9), and (14) are the older annealing and first-entry mechanism of [annealed-domain-mixing.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/annealed-domain-mixing.md), (5)–(7), with relabeled sources. Equations (11)–(15) apply that mechanism to the new port-count term.

## 4. Ordinary critical convergence at fixed sources and fixed buffers

Now take the prescribed critical, zero-field, free-exhaustion nearest-neighbor Ising state on \(\mathbb Z^3\). Fix \(P,u,\mathcal A,B\) before exhausting by finite free boxes \(\Gamma\). All their distances and cardinalities remain fixed throughout this limit.

The adopted finite-source current laws and the no-infinite-path assertion for two currents are recorded in [Aizenman–Duminil-Copin, arXiv:1912.07973v4, §3.2, footnote 3 and (3.10)–(3.11)](https://arxiv.org/html/1912.07973v4#S3.SS2). The statement applies at \(\beta\le\beta_c\) under the finite-source laws \(Q^{A,C}\); its critical use is based on continuity of the transition. Only this current-law input is used here, not a four-dimensional conclusion. The same passage was already proved in the own-unit annealed note, §3.

Here are the details needed for the present fixed-buffer restriction. Under either \(Q^{0,ab}\) or \(Q^{xp,ab}\), the limiting component \(C_a\) is almost surely finite. For each fixed finite vertex set \(D\), the event \(C_a=D\) specifies connectivity on its finite internal edge set and zero counts on its finite edge boundary. It is a cylinder event. Thus its finite-box probabilities converge.

The space of finite vertex sets \(D\ni a\) is countable. The limiting probabilities over this space sum to one. Given a tolerance, choose finitely many such records carrying all but that tolerance of the limiting mass. Convergence on this finite family bounds the finite-box mass of the complementary family as well. It follows that the component-record distributions converge in total variation on this countable space. This is a tightness argument using finite limiting components; it is not an assumption that arbitrary global connectivity events are weakly continuous.

For fixed \(D\) and retained endpoints \(x,p\), the deleted correlation also has an ordinary limit. Delete the finitely many bonds incident to \(D\) by the local spin reweighting

\[
\mathcal R_D(\sigma)=
\exp\left[-\beta_c
\sum_{\substack{e=\{v,w\}\\e\text{ incident to }D}}\sigma_v\sigma_w
\right].
\]

For sufficiently large \(\Gamma\),

\[
G_{xp}^{\Gamma\setminus D}
=\frac{\langle\sigma_x\sigma_p\mathcal R_D\rangle_\Gamma}
{\langle\mathcal R_D\rangle_\Gamma}.
\tag{16}
\]

The denominator has a strictly positive lower bound depending on this fixed \(D\). The isolated deleted spins contribute the same factor to numerator and denominator. Hence (16) converges by ordinary finite-spin convergence. Its value lies in \([0,1]\); deleted endpoints retain value zero.

Truncate the sums in (7) to a finite family of \(D\)'s. On that family both the record probabilities and (16) converge. The discarded contribution is at most its record mass, uniformly in the box. Thus \(K_B^{ab,\Gamma}(x,p)\) has an ordinary limit. The same countable-record argument under \(Q^{xp,ab}\) passes the avoidance probability in (8). The limit satisfies the same identity with the actual infinite-volume source currents.

There are only three choices of \(p\) and finitely many markers. Also \(f_u^\Gamma\to f_u>0\), since the fixed critical even-spin moment has a positive finite-path lower bound. Formula (11) therefore proves

\[
\boxed{\tau_{\mathcal A}^\Gamma(B)\longrightarrow
\tau_{\mathcal A}(B)}
\tag{17}
\]

with an ordinary limit. For finitely many fixed annuli and buffers, this also gives

\[
\lim_{\Gamma\uparrow\mathbb Z^3}
\sum_{j<L}w_j^{\rm sc}(\tau_j^\Gamma(B_j))_+
=\sum_{j<L}w_j^{\rm sc}(\tau_j(B_j))_+.
\tag{18}
\]

The earlier limsup definition can thus be evaluated by this ordinary limit in the three-port, fixed-geometry setting. No earlier frozen statement is changed, and (17) asserts no uniformity as the sources, buffers, or number of annuli grow.

Finally apply the first-entry proof of (14) directly to the actual infinite current laws. On a locally finite graph, existence of a path to the finite set \(B\) is determined by the exterior counts through the same finite first-entry witness. Integrating the independent infinite-volume \(\mu_{ab}\) gives the bounded exterior function used there. Therefore (15) holds with the actual exterior TV and the actual spin ratios.

In particular this argument never uses
\(\limsup_\Gamma\epsilon_B^\Gamma\le\epsilon_B\), an inequality not supplied by local convergence.

## 5. Generic buffers and the annular deficit

Use the actual critical geometry of the previous recursion. Let \(P\subset\Lambda_N^c\), \(|P|=3\), \(u\in\Lambda_n\), \(r\ge6n\), and let

\[
\mathcal A_j=\Lambda_{2R_j}\setminus\Lambda_{R_j},
\qquad r\le R_1<\cdots<R_L\le M/2
\]

be its separated complete regular annuli, with \(N\ge C_0M\) and \(C_\kappa MN^{-\kappa}\) small for a fixed \(0<\kappa<1/3\). Choose integer buffer radii

\[
2R_j<s_j\le N/2,\qquad B_j=\Lambda_{s_j}.
\tag{19}
\]

Both roots \(u,z\), for \(z\in\mathcal A_j\), lie in \(\Lambda_{2R_j}\). Define the already used actual single-pair exterior modulus

\[
\mathfrak m_h(s)=
\sup_{\substack{x,x'\in\Lambda_h\\p\notin\Lambda_s}}
\operatorname{TV}\!\left(
\mu_{xp}|_{\mathbb E\setminus E(\Lambda_s)},
\mu_{x'p}|_{\mathbb E\setminus E(\Lambda_s)}
\right),\qquad s>h.
\tag{20}
\]

The primary exterior result adopted in odd-source-total-current-mixing.md, §5, gives \(\mathfrak m_h(s)\to0\) for every fixed \(h\). It permits any two roots in that fixed box, not only adjacent roots. It gives no stated rate for a growing \(h\).

Put

\[
\eta_j=
\max_{\substack{p\in P\\z\in\mathcal A_j}}
\left|\frac{G_{zp}}{G_{up}}-1\right|.
\]

The pair-ratio input gives \(\eta_j\le C_\kappa MN^{-\kappa}\), uniformly over the retained annuli. Equations (15), (17), and (20) yield the actual bound

\[
\boxed{
|\tau_j(B_j)|
\le6\left[\mathfrak m_{2R_j}(s_j)+\eta_j\right].
}
\tag{21}
\]

The original annular insertion is still normalized in the full graph:
\(a_z=G_{uz}f_z/f_u\), \(A_j=\sum_{z\in\mathcal A_j}a_z\),
\(V_j=\sum_{z\in\mathcal A_j}G_{uz}\), \(d_j=V_j/A_j\), and
\(t_j=\sum_zG_{uz}S_z/(V_jS_u)\), where \(S_x=\sum_{p\in P}G_{xp}G_{ab}\).
Write

\[
w_j^{\rm sc}=\frac{2(L-j)}{L^2},\qquad
\mathcal D_P=\sum_{j<L}w_j^{\rm sc}(d_j-1)_+.
\]

For each finite box and each chosen buffer, the preceding exact recursion states

\[
(\Omega_u+\beta_j)(d_j-1)
=d_j\tau_j(B_j)+\mathcal R_j(B_j)
-\Omega_ud_j(t_j-1),
\quad
\Omega_u+\beta_j\ge\Omega_u\ge1.
\tag{22}
\]

Here \(\beta_j\) is the good nonroot port-count mass, and
\[
\mathcal R_j(B_j)
=E_{Q_u}M_{B_j}^{u,P}
-\sum_{z\in\mathcal A_j}\frac{a_z}{A_j}
E_{Q_z}M_{B_j}^{z,P}
\]
is the signed bad-record term, with the residual root-excluding counts retained.

At the critical spin limit, \(|t_j-1|\le\eta_j\). Moreover \(f_z/f_u=(S_z/S_u)(\Omega_u/\Omega_z)\) and \(\Omega_z\le3\), so \(d_j\le3/(1-\eta_j)\) when \(\eta_j<1\). Taking the positive part of the finite (22), using the ordinary limit (17), and then (15), gives, for \(\eta_j\le1/2\),

\[
(d_j-1)_+
\le12e_j(B_j)+18\eta_j+
\limsup_{\Gamma\uparrow\mathbb Z^3}|\mathcal R_j^\Gamma(B_j)|,
\tag{23}
\]

where \(e_j(B_j)\) is the maximum of the actual pair-current exterior TV over \(p,z\). This uses \((\Omega_u+\beta_j)^{-1}\le\Omega_u^{-1}\) on the \(\tau_j\)-term. The constants in (23) do not require a limit of \(\beta_j^\Gamma\).

The nonroot first-entry estimate in the preceding recursion bounds the remaining error through finite pure-spin quantities:

\[
\limsup_\Gamma|\mathcal R_j^\Gamma(B_j)|
\le C_\kappa s_j^2(N-s_j)^{-\kappa}.
\tag{24}
\]

Its boundary has order \(s_j^2\); each remote leg is at distance at least \(N-s_j\). The coefficients involving the original source moment are at most one by GKS before the critical bridge estimate is used. The \(a_z/A_j\) coefficients remain normalized, so no supremum of the annular occupation variable is paid.

Summing (23), using (20) and (24), proves

\[
\boxed{
\mathcal D_P
\le C\sum_{j<L}w_j^{\rm sc}\mathfrak m_{2R_j}(s_j)
+C\sum_{j<L}w_j^{\rm sc}\eta_j
+C_\kappa\sum_{j<L}w_j^{\rm sc}
s_j^2(N-s_j)^{-\kappa}.
}
\tag{25}
\]

In particular the second term is at most \(C_\kappa MN^{-\kappa}\). This is an unconditional bound with a retained exterior modulus, not a proof that \(\mathcal D_P\) is small on growing scales.

The weighted area term is material. If \(s_j\) is bounded above by a fixed multiple of \(R_j\), geometric separation gives \(\sum_{j<L}w_j^{\rm sc}s_j^2\le CM^2/L^2\), reproducing the earlier buffer-area budget. For a common enlarged radius \(s\), the same term is instead bounded by \(Cs^2(N-s)^{-\kappa}\); the factor \(L^{-2}\) does not survive. Enlarging the buffers to use exterior mixing must pay their actual areas.

## 6. The exact inner cut kernel and a normalization test

This section records the finite local structure of the deleted-domain ratio. It does not supply a sign or contraction for (21).

Let \(O\) be a finite nearest-neighbor subgraph containing every internal edge of the cube \(B=\Lambda_s\), with its unchanged positive coupling \(\beta_c\). Take \(u,z\in B\) and \(p\in O\setminus B\). The exterior edge set \(E(O)\setminus E(B)\) contains the crossing edges. For \(T\subset\partial_{\rm in}B\), define

\[
\mathcal W_{O,p}(T)=
\sum_{\substack{m\in\mathbb Z_{\ge0}^{E(O)\setminus E(B)}\\
\partial m=T\triangle\{p\}}}
\prod_{e\in E(O)\setminus E(B)}\frac{J_e^{m_e}}{m_e!}.
\tag{26}
\]

The boundary constraint is imposed on the full vertex set of \(O\): all exterior vertices other than \(p\) have even parity. Only odd \(T\) can contribute. Directly splitting the edge sets gives

\[
\boxed{Z_{xp}^{O}
=\sum_{\substack{T\subset\partial_{\rm in}B\\|T|\ {\rm odd}}}
\mathcal W_{O,p}(T)\,Z_{\{x\}\triangle T}^{B}
\qquad(x\in B).}
\tag{27}
\]

There is no spin-volume factor in this raw current identity. Crossing weights all belong to \(\mathcal W\).

The cube is connected with positive couplings, so every internal even-source partition in (27) is positive, including source collisions with \(x\). If \(Z_{up}^O>0\), then \(p\) lies in the component containing \(B\), and \(Z_{xp}^O>0\) for every \(x\in B\). Define only in that case

\[
\pi_B^{O,up}(T)
=\frac{\mathcal W_{O,p}(T)Z_{\{u\}\triangle T}^{B}}
{Z_{up}^{O}}.
\]

It is a probability vector, and

\[
\boxed{
\frac{G_{zp}^{O}}{G_{up}^{O}}
=\sum_T\pi_B^{O,up}(T)
\frac{Z_{\{z\}\triangle T}^{B}}
     {Z_{\{u\}\triangle T}^{B}}.
}
\tag{28}
\]

Thus the average in (10) is a convex mixture of the corresponding internally normalized odd-boundary responses, with the original full-graph \(\ell(z)\) still inside the mixture. The allowed index space is the set of all odd subsets of the cut. Some \(\mathcal W(T)\) may vanish; no full-support or arbitrary-weight realizability assertion is made for a specified \(O\). A single far endpoint does not force \(|T|=1\): vacuum loops crossing the cut can add an even set of boundary marks to the exterior restriction. The number of cut marks can grow with the surface area. The bulk theorem for a fixed odd number of remote ports cannot be applied uniformly to this entire family merely by reinterpreting \(T\) as one port.

For a concrete exact check, let \(a=(s,0,0)\), and take the induced graph consisting of the complete cube \(B\) and the straight outward corridor
\[
a+ie_1,\qquad 1\le i\le\ell,\qquad p=a+\ell e_1,
\]
with every coupling \(\beta_c\), \(s,\ell\ge1\). The corridor attaches only at \(a\). Write \(t_c=\tanh\beta_c\). Parity on this tree path gives the complete current partitions

\[
Z_0^O=(\cosh\beta_c)^\ell Z_0^B,\qquad
Z_{xp}^O=(\sinh\beta_c)^\ell Z_{\{x\}\triangle\{a\}}^B,
\qquad
G_{xp}^O=t_c^\ell G_{xa}^B.
\tag{29}
\]

Equivalently, summing its spins at fixed \(\sigma_a\) multiplies the cube spin partition by \((2\cosh\beta_c)^\ell\), independently of \(\sigma_a\). The cube marginal is exactly its free law. The cut measure in (28) is concentrated on \(T=\{a\}\), and

\[
\boxed{\frac{G_{zp}^O}{G_{up}^O}
=\frac{G_{za}^B}{G_{ua}^B}.}
\tag{30}
\]

The partner can be arbitrarily far away and \(G_{up}^O\) arbitrarily small while this normalized cube response is unchanged. An absolute influence bound lacking the same \(t_c^\ell\) factor cannot be divided by \(G_{up}^O\) to obtain a uniform relative estimate. This is a normalization test for a proposed method. It does not evaluate the annular weighted response, its sign, or its annealed source weight, and is not a counterexample to the target inequality.

## 7. The retained exterior tail and why the Hardy lower bound does not close it

The available exterior theorem is stronger than the fixed-near-box qualitative statement, but its remaining term must be kept. For the \(j\)-th marker family, choose additional radii

\[
m_j\ge12R_j,\qquad H_j\ge2m_j,\qquad s_j\ge6H_j,
\]

and \(\ell_j\ge1\) separated regular scales in \([m_j,H_j/2]\), with the common admissible marker sets required by [quadratic-annular-source-comparison.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/quadratic-annular-source-comparison.md), (1)–(4). Its proved three-dimensional theorem gives

\[
\mathfrak m_{2R_j}(s_j)
\le C\left[
\frac{R_j}{m_j}+\frac1{\ell_j}
+\frac{\rho_{H_j}(s_j)}{g_*(H_j)}
\right],
\tag{31}
\]

where

\[
g_*(H)=\min_{\substack{x,y\in\Lambda_H\\x\ne y}}G_{xy},
\qquad
\rho_H(S)=
\max_{\substack{x,y\in\Lambda_H\\x\ne y}}
\mu_{xy}(C_x\not\subset\Lambda_S).
\tag{32}
\]

The component in (32) belongs to the single sourced current. Its source normalizer is retained through \(g_*(H)\). The theorem is uniform in the common far endpoint, which lies outside \(\Lambda_{s_j}\) here. For example the old buffer \(s_j=3R_j\) does not satisfy the required hierarchy in (31).

Attaching the independent \(ab\)-current in (14) does not change (31), because it only randomizes a bounded exterior test. The improved pair-source local IIC theorem concerns counts inside a window; it cannot replace the exterior discrepancy in (31). The general odd-source exterior mixture theorem likewise retains the single-pair exterior modulus as its input.

If the FK comparison is used instead of the current tail, let \(\pi_{\rm FK}(H,S)\) denote the critical free FK probability of \(\Lambda_H\leftrightarrow\Lambda_S^c\). The already proved inequality is

\[
\rho_H(S)\le\frac{\pi_{\rm FK}(H,S)}{g_*(H)},
\qquad
\frac{\rho_H(S)}{g_*(H)}
\le\frac{\pi_{\rm FK}(H,S)}{g_*(H)^2}.
\tag{33}
\]

Thus it pays a second source denominator. No rate for the growing-window right side is supplied by that substitution.

There is also the more direct source-normalized spin budget. Write
\(\chi_S=\sum_{\Lambda_S}G(x)\) and
\(\mathcal B_S=\sum_{\Lambda_S}G(x)^2\) in the actual full-space critical state. For \(S\ge8H+16\), the already proved sphere/MMS estimate is

\[
\frac{\rho_H(S)}{g_*(H)}
\le \frac{C}{g_*(H)^2}\left(\frac{\chi_S}{S^2}\right)^2
\le C(1+H)^4\left(\frac{\chi_S}{S^2}\right)^2,
\qquad
\frac{\rho_H(S)}{g_*(H)}
\le\frac{C\mathcal B_S}{Sg_*(H)^2}.
\tag{34}
\]

Both are upper budgets. The new Hardy conclusion
\(\mathcal B_S\ge c\log(2+S)\), and its annular version for \(M\ge r^\gamma\), \(\gamma>2\), are lower bounds on full-space square-correlation mass. They cannot replace \(\mathcal B_S\) by \(C\log S\) on the right of (34), or establish the required small upper bound for \(\chi_S/S^2\). The infrared upper bounds alone give \(\mathcal B_S\le CS\) and \(\chi_S\le CS^2\), which do not close the growing-\(H\) term.

The kernel (28) also shows the missing structural requirement of a local electrical argument. It is a source-conditioned mixture over odd boundary sectors with its own normalized weights. None of the identities used here turns those weights into a source-independent conductance kernel whose Green function is \(G^2\). Through these identities, the bulk bubble lower bound does not yield a lower bound on the relevant conditional occupation after a hit or an upper bound on the source-cluster escape in (32).

After inserting (31) in (25), the explicit remaining requirements are the weighted exterior terms \(\rho_{H_j}(s_j)/g_*(H_j)\) together with the actual buffer-area sum. This identifies one concrete missing quantitative input. It neither proves a rate for that input nor rules out a more direct signed estimate on (13).

## 8. Verification, reading scope, and collaboration

The preceding deleted-domain recursion was read in full. The older annealed note was reread in §§1–3, including its zero-endpoint convention and common exterior test. The single-pair exterior theorem, its finite colored switch, normalization, and critical passage were reread in the quadratic note. The source-normalized spin-tail budget was checked at its full derivation of (6)–(8). The Hardy author and review were already completely checked in this continuation.

Primary reading for the present fixed-source passage reopened ADC v4 §3.1–3.2, including the complete switching statement and footnote 3. The two-source exterior scope remains the previously audited Panis v1 Theorem 2.4, (2.10), with the crossing-edge convention checked through the own-unit exterior note. No four-dimensional quantitative estimate or unverified surface exponent is imported.

The parent requested an interface between the new deleted-domain term and the Hardy bound. The capacity investigator derived (11)–(15). The parent and reflected investigator independently reconstructed the raw factors, the multiplicity two, the zero sectors, and exterior measurability before this manuscript was written. The reflected investigator additionally checked the ordinary fixed-source component passage and the radius hierarchy in (31). The source-multiplicity investigator supplied and checked the cut kernel and cube-corridor normalization in §6, and independently checked the generic-buffer deficit budget in §5.

These contributions are disclosed as collaboration. A separate complete manuscript review is to be made by the reflected investigator. No mathematical program, graph enumeration, current truncation, or simulation was used. Only this new file was written; the frozen authors, reviews, and indices remain unchanged.
