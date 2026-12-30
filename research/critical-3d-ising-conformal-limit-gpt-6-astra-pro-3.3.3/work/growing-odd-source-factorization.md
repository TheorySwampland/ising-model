# Quantitative odd-source transport and a growing-window current IIC limit

Written 2026-10-07 by the current-mixing investigator, unit Ising 3.3.3. The starting remote main is [f245ef496b4de1c8fba44871c6b1f1f2afa9163c](https://github.com/TheorySwampland/ising-model/commit/f245ef496b4de1c8fba44871c6b1f1f2afa9163c). All cited source files were read only.

The earlier arbitrary-odd source mixture already has a finite, exactly normalized transport identity. A quantitative pair-current exterior input now makes that identity effective when the near-root window grows. This closes the previously retained odd annular source deficit. Comparing the odd and pair laws through a common annular mixture then gives a quantitative local IIC theorem for every fixed odd number of remote ports.

The conclusions concern the prescribed critical lattice currents and spin ratios. The fixed pure-power normalization, full non-Gaussian spin-field limit, scalar OS conjunction and Möbius covariance remain open.

## 1. Main statement and convention

Use the critical free nearest-neighbor zero-field Ising state on \(\mathbb Z^3\), with its fixed \(\beta_c\). Write

\[
G_{xy}=\langle\sigma_x\sigma_y\rangle,\qquad
g_A=\langle\sigma_A\rangle,\qquad
\Lambda_R=\{x:\|x\|_\infty\le R\}.
\tag{GO1}
\]

Let \(\mu_A\) be the original free-exhaustion single-current law with even source set \(A\), and let \(\mu_{x\infty}\) be the existing current IIC rooted at \(x\). A current retains every nonnegative integer edge count. The local record on a vertex set \(W\) uses \(E(W)\), all edges wholly in \(W\); its exterior uses

\[
\mathcal E_W=\mathbb E\setminus E(W),
\tag{GO2}
\]

including every boundary-crossing edge. Total variation is \(\sup_{0\le F\le1}|P(F)-Q(F)|\).

**Theorem 1.** Fix an odd positive integer \(k\) and \(0<\delta<1/108\). There are \(C_{k,\delta},N_{k,\delta}<\infty\) such that, for every \(N\ge N_{k,\delta}\), every integer \(1\le n\le\lfloor N^\delta\rfloor\), every \(u\in\Lambda_n\), and every set of \(k\) distinct ports \(P\subset\Lambda_N^c\),

\[
\boxed{
\operatorname{TV}\!\left(
\mu_{\{u\}\cup P}|_{E(\Lambda_n)},\,
\mu_{u\infty}|_{E(\Lambda_n)}
\right)
\le C_{k,\delta}(\log N)^{-1/2}.
}
\tag{GO3}
\]

There is no restriction on the diameter, directions or mutual separations of the far ports. For any chosen \(p_0\in P\), the same proof first gives

\[
\boxed{
\operatorname{TV}\!\left(
\mu_{\{u\}\cup P}|_{E(\Lambda_n)},\,
\mu_{\{u,p_0\}}|_{E(\Lambda_n)}
\right)
\le C_{k,\delta}(\log N)^{-1/2}.
}
\tag{GO4}
\]

This comparison is between single-current local laws. Tensoring both sides with the same independent vacuum gives the same bound for the ordered pair of local colored currents, and addition gives it for their local total. These operations do not assert independence from an exterior record.

**Theorem 2.** Fix \(k\) as above and \(0<a<1/36\). There is a fixed \(b>0\), depending on \(a\), such that, with \(h=\lfloor N^a\rfloor\) and \(s=\lfloor N^b\rfloor\), every \(u,v\in\Lambda_h\) and every such \(P\) satisfy

\[
\boxed{
\left|\frac{g_{\{v\}\cup P}}{g_{\{u\}\cup P}}-1\right|
+|\Omega_u-\Omega_v|
+\operatorname{TV}\!\left(
\mathcal L_{\nu_u}(N_{\rm tot}|_{\mathcal E_{\Lambda_s}},\mathcal R_u),\,
\mathcal L_{\nu_v}(N_{\rm tot}|_{\mathcal E_{\Lambda_s}},\mathcal R_v)
\right)
\le \frac{C_{k,a}}{\log N}.
}
\tag{GO5}
\]

Here \(\nu_x=\mathcal L(\mathbf n_0+\mathbf n_{\{x\}\cup P})\) for independent original vacuum and sourced currents, \(K_x\) is the number of ports in the total component of \(x\), \(\Omega_x=E_{\nu_x}K_x\), and \(\mathcal R_x\) records the full connectivity partition of \(P\cup\{\star\}\), with \(\star\) labeling the root. In particular \(1\le K_x,\Omega_x\le k\). The parameter \(N_{\rm tot}\) denotes the total current and is separate from the outer radius \(N\).

Both theorems are uniform along all sufficiently large outer radii. The cardinality \(k\) is fixed; no uniformity in a growing source count is asserted.

## 2. Input and absence of a circular dependence

The complete finite algebra used here belongs to the own-unit [odd-source-total-current-mixing.md](odd-source-total-current-mixing.md), (7), (11)–(20), and (27a). Its earlier fixed-near-window corollary is not used as a quantitative input.

The independent peer 3.3.2 proves a reflected finite-source current identity and quantitative pair exterior response. This proof uses its reflected identity together with the own-unit quadratic comparison and the newer own-unit regular-annulus theorem. Thus the dependency path is finite reflection, two-point bounds, regular annuli, quadratic pair exterior comparison, exact arbitrary-odd mixture, and local annular comparison. It never takes the desired odd-source theorem as an input to its pair estimate.

The following inputs all refer to the same critical state.

* [adaptive-spectral-regularity.md](adaptive-spectral-regularity.md), (1) and (11), gives, for every fixed \(0<\kappa<1/3\),

\[
\left|\log\frac{G_{xp}}{G_{yp}}\right|
\le C_\kappa h(N-h)^{-\kappa}
\quad(x,y\in\Lambda_h,\ p\notin\Lambda_N),
\qquad
\frac{G_{zs}G_{zt}}{G_{st}}
\le C_\kappa\min(|z-s|,|z-t|)^{-\kappa}.
\tag{GO6}
\]

The first bound is used with \(N\ge C_0h\); a coordinate path has at most \(6h\) steps.

* [source-multiplicity-response.md](source-multiplicity-response.md), (7)–(13), gives

\[
\beta_x(W):=\nu_x(M_W^{x,P}>0)
\le C_\kappa \binom{k}{2}s^2(N-s)^{-\kappa},
\qquad W=\Lambda_s,\quad x\in W,\quad P\subset\Lambda_N^c.
\tag{GO7}
\]

The source-bearing components counted by \(M_W^{x,P}\) meet \(W\) and exclude \(x\). Only port-port pairs occur in GO7. Every source coefficient \(G_{pq}g_{\{x\}\cup(P\setminus\{p,q\})}/g_{\{x\}\cup P}\) was bounded by one using GKS before GO6 was applied.

* [regular-annuli-susceptibility-upgrade.md](regular-annuli-susceptibility-upgrade.md), Theorem 1, provides \(c_\gamma\log(M/r)\) separated full P1–P4 regular annuli in \([r,M/2]\) for each fixed \(\gamma>3/2\), once \(M\ge r^\gamma\). Its Corollary 2 proves

\[
\eta_1(n,N):=
\sup_{\substack{x\in\Lambda_n\\p\notin\Lambda_N}}
\operatorname{TV}\!\left(
\mu_{xp}|_{E(\Lambda_n)},\mu_{x\infty}|_{E(\Lambda_n)}
\right)
\le C_{\delta_0}(\log N)^{-1/2}
\quad(n\le N^{\delta_0},\ \delta_0<1/9).
\tag{GO8}
\]

The regular-annulus improvement uses the original unit's previously adopted all-scale susceptibility lower bound \(\chi_R\ge cR^{4/3}\). No exponent or normalization limit is assumed.

* [odd-source-annular-deficit.md](odd-source-annular-deficit.md), (45), (48), and (50), supplies the finite-source-exact local annular comparison recalled in Section 5 below. Its retained source deficit is bounded here.

The primary finite switching and infinite fixed-source passage are [ADC, arXiv:1912.07973v4, §3.1–3.2](https://arxiv.org/html/1912.07973v4#S3), particularly footnote 3 and (3.10). The latter explicitly supplies absence of infinite positive-current paths for two currents with fixed finite source sets at \(\beta\le\beta_c\). The current IIC itself is [Panis, arXiv:2406.15243v1, Theorem 3.1](https://arxiv.org/html/2406.15243v1#S3). Its qualitative IIC construction is retained; the quantitative upgrades used here have their separate complete repository proofs.

## 3. A rooted reflected escape bound and the quantitative pair exterior input

For \(a,b\in\Lambda_H\), \(a\ne b\), let \(C_a\) be the component of the original single \(\mu_{ab}\)-current. If \(S\ge4H+4\), then

\[
\boxed{
G_{ab}\,\mu_{ab}(C_a\not\subset\Lambda_S)
\le
\sum_{i=1}^3\sum_{\varepsilon=\pm1}
G_{b,\theta_{i,\varepsilon}a}
\le \frac C{S},
}
\tag{GO9}
\]

where \(\theta_{i,\varepsilon}\) is reflection in the vertex plane \(x_i=\varepsilon S\).

Here is the finite calculation needed for GO9. Fix one of these planes and a finite free graph symmetric about it. Fold the two half-currents onto the side containing \(a,b\), keeping the counts on plane edges separate. At fixed folded counts, label every strand. A left/right allocation has the common factor \(J^{m_e}/m_e!\); the number of allocations restores \(1/(n_e!n_{\theta e}!)\). On a folded path from \(a\) to the plane, choose a deterministic labeled simple path using only the folded graph and toggle its allocations. This is a weight-preserving involution between source sectors \(\{a,b\}\) and \(\{b,\theta a\}\), preserving the folded-hit event.

On the transformed side the sources lie on opposite sides, so the source component necessarily reaches the plane. Consequently the unnormalized mass of the folded hit in the original sector is \(Z_{b,\theta a}\). An original path from \(a\) stopped at its first plane hit is a folded hit. This is exactly the specialization of peer [finite-source-reflection.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/finite-source-reflection.md), FS2–FS5; the arbitrary-source retained-event version also appears as PM7–PM8 in peer [quantitative-current-mixing.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/quantitative-current-mixing.md).

For each face separately, exhaust by symmetric finite free graphs and pass only the event of a path from \(a\) to that face before the first exit from the fixed cube. This is a finite-count cylinder. Sum the six bounds only after reaching the common prescribed infinite-volume law. If \(C_a\) exits \(\Lambda_S\), one of these first-face events occurs. The reflection distance satisfies \(|b-\theta_{i,\varepsilon}a|\ge 2S-2H\), and the native infrared upper bound gives the second inequality in GO9. The sources and all radii stay fixed during each exhaustion.

Set

\[
g_*(H)=\min_{\substack{a,b\in\Lambda_H\\a\ne b}}G_{ab},
\qquad
\rho_H(S)=\max_{\substack{a,b\in\Lambda_H\\a\ne b}}
\mu_{ab}(C_a\not\subset\Lambda_S).
\]

The critical lower bound \(G_{ab}\ge c(1+|a-b|)^{-2}\) therefore yields

\[
\boxed{\rho_H(S)\le \frac C{Sg_*(H)}\le \frac{CH^2}{S},
\qquad
\frac{\rho_H(S)}{g_*(H)}\le \frac{CH^4}{S}.}
\tag{GO10}
\]

The earlier peer quantitative substitution bounded a larger annular-crossing event and paid \(CH^5/S\). GO9 uses the rooted source-component event that the quadratic theorem actually requires. Its extra factor \(g_*^{-1}\) is retained in GO10.

Define the actual single-current exterior modulus

\[
\mathfrak m_h(S)=
\sup_{\substack{x,x'\in\Lambda_h\\p\notin\Lambda_S}}
\operatorname{TV}\!\left(
\mu_{xp}|_{\mathcal E_{\Lambda_S}},\,
\mu_{x'p}|_{\mathcal E_{\Lambda_S}}
\right).
\tag{GO11}
\]

The fully finite-normalized [quadratic-annular-source-comparison.md](quadratic-annular-source-comparison.md), (6), proves

\[
\mathfrak m_h(S)
\le C\left[\frac h m+\frac1L+
\frac{\rho_H(S)}{g_*(H)}\right],
\qquad
m\ge6h,\quad H\ge2m,\quad S\ge6H,
\tag{GO12}
\]

provided \(L\) suitably separated regular radii are selected in \([m,H/2]\). Its full record convention is already GO2. Its gain, ordered double switch and coefficient \(g_*^{-1}\) are unchanged.

By the newer regular-annulus theorem, for fixed \(\gamma>3/2\), \(H\ge m^\gamma\) supplies \(L\ge c_\gamma\log(H/m)\). Together with GO10 this gives

\[
\mathfrak m_h(S)
\le C_\gamma\left[
\frac h m+\frac1{\log(H/m)}+\frac{H^4}{S}\right].
\tag{GO13}
\]

For every \(0<\nu<1/6\), choose fixed exponents

\[
\nu<d,\qquad \gamma>\frac32,\qquad
\gamma d<e<\frac14,
\quad m=\lceil S^d\rceil,\quad H=\lfloor S^e\rfloor.
\tag{GO14}
\]

Such choices exist precisely because \((3/2)\nu<1/4\). For all sufficiently large \(S\), every \(h\le S^\nu\) satisfies the hierarchy, including rounding, and GO13 yields

\[
\boxed{
\mathfrak m_h(S)\le \frac{C_\nu}{\log S}
\quad(1\le h\le S^\nu,\quad S\ge S_\nu,\quad \nu<1/6).
}
\tag{GO15}
\]

The constants may depend on the fixed exponent gaps. This uses the existing critical abundance theorem with \(\gamma>3/2\); no endpoint is included.

## 4. The exact odd-source mixture closes the source-ratio gap

Fix \(P,u,v,W\) first, with \(k=|P|\) odd, \(u,v\in W\), \(P\cap W=\varnothing\). Use the full probability laws

\[
\nu_x=\mathcal L(\mathbf n_0+\mathbf n_{\{x\}\cup P}),\qquad
f_x=g_{\{x\}\cup P},\qquad
S_x=\sum_{p\in P}G_{xp}g_{P\setminus\{p\}},
\quad
\alpha_{x,p}=\frac{G_{xp}g_{P\setminus\{p\}}}{S_x}.
\tag{GO16}
\]

The coefficients \(\alpha_{x,p}\) sum to one. Let \(\lambda_x\) be the mixture of total-current laws \(\mathcal L(\mathbf n_{xp}+\mathbf n_{P\setminus\{p\}})\) with those weights; the two currents in each component law are independent.

Ordinary finite switching gives

\[
S_x=f_x\Omega_x,\qquad
\frac{d\lambda_x}{d\nu_x}=\frac{K_x}{\Omega_x}.
\tag{GO17}
\]

For the common exterior statistic \(\widehat K_W\), count ports that reach \(W\) by a first-entry path using only \(\mathcal E_W\). Deterministically,

\[
\widehat K_W=K_x+M_W^{x,P},\qquad
1\le\widehat K_W\le k.
\tag{GO18}
\]

Thus \(h_W=1/\max(1,\widehat K_W)\) is a common bounded exterior function, with values in \([1/k,1]\) on the relevant laws. Writing \(e_x=E_{\nu_x}(M_W^{x,P}/\widehat K_W)\), the exact positive submeasure identity is

\[
\Omega_x h_W\lambda_x^{\rm ext}
=\nu_x^{\rm ext}
-E_{\nu_x}\!\left[
\frac{M_W^{x,P}}{\widehat K_W}
\mathbf1_{\{N_{\rm tot}^{\rm ext}\in\,\cdot\,\}}\right].
\tag{GO19}
\]

The lost mass is \(e_x\le\beta_x(W)\), and normalization costs at most the fixed tilt condition number \(k\). In particular, with

\[
D_W=\operatorname{TV}(\alpha_u,\alpha_v)
+\sum_{p\in P}\alpha_{u,p}
\operatorname{TV}\!\left(
\mu_{up}|_{\mathcal E_W},\mu_{vp}|_{\mathcal E_W}\right),
\]

the finite identities give

\[
\begin{aligned}
\operatorname{TV}(\nu_u^{\rm ext},\nu_v^{\rm ext})
&\le e_u+e_v+kD_W,\\
|\Omega_u-\Omega_v|
&\le k(k-1)D_W+k(e_u+e_v).
\end{aligned}
\tag{GO20}
\]

For completeness, the mixture comparison costs \(D_W\) because the unchanged current with sources \(P\setminus\{p\}\) is a common independent Markov kernel. A common positive tilt \(h\in[m,M]\) changes TV by at most \(M/m\). Applying that fact to GO19 proves the first inequality. Also \(\Omega_x^{-1}=\lambda_x^{\rm ext}(h_W)+e_x/\Omega_x\); the oscillation of \(h_W\) is at most \(1-1/k\). Subtracting at the two roots and multiplying by \(\Omega_u\Omega_v\) proves the second inequality.

If \(\eta=\max_p|G_{vp}/G_{up}-1|<1\), then

\[
\operatorname{TV}(\alpha_u,\alpha_v)\le\frac{\eta}{1-\eta},
\qquad
\left|\frac{f_v}{f_u}-1\right|
\le \eta+(1+\eta)|\Omega_u-\Omega_v|.
\tag{GO21}
\]

The last inequality uses \(f_x=S_x/\Omega_x\), \(S_v/S_u\in[1-\eta,1+\eta]\) and \(\Omega_v\ge1\). Every full source normalizer stays in GO16–GO21.

On the event \(M_W^{x,P}=0\), the marked port partition \(\mathcal R_x\) agrees with the common partition obtained by deleting \(E(W)\) and wiring \(W\) to \(\star\). Replacing the partition by this exterior function costs at most \(\beta_x(W)\) for each law. Hence

\[
\operatorname{TV}\!\left(
\mathcal L_{\nu_u}(N_{\rm tot}^{\rm ext},\mathcal R_u),
\mathcal L_{\nu_v}(N_{\rm tot}^{\rm ext},\mathcal R_v)\right)
\le 2(\beta_u(W)+\beta_v(W))+kD_W.
\tag{GO22}
\]

These are the earlier exact mixture and inverse-tilt identities, reproduced to specify their domain and constants. The finite proof passes to the actual infinite laws by first fixing all source positions and the buffer, restricting marked components to finitely many finite records, and then summing. The fixed-source two-current components are almost surely finite. Each finite component record is a cylinder with zero crossing counts; this supplies the total-mass convergence needed for the truncation. GO19–GO22 can then be applied directly to the infinite laws. No finite-volume exterior-TV limsup is inferred from local convergence.

Take \(W=\Lambda_s\), \(u,v\in\Lambda_h\), \(P\subset\Lambda_N^c\), \(2h\le s\le N/2\). Whenever \(C_\kappa hN^{-\kappa}\) is small, GO6 implies \(\eta\le C_\kappa hN^{-\kappa}\). Equations GO7, GO11 and GO20–GO22 give the quantitative estimate

\[
\boxed{
\begin{aligned}
&\left|\frac{f_v}{f_u}-1\right|
+|\Omega_u-\Omega_v|
+\operatorname{TV}\!\left(
\mathcal L_{\nu_u}(N_{\rm tot}^{\rm ext},\mathcal R_u),
\mathcal L_{\nu_v}(N_{\rm tot}^{\rm ext},\mathcal R_v)\right)\\
&\qquad\le
C_{k,\kappa}\left[
\mathfrak m_h(s)+hN^{-\kappa}
+s^2(N-s)^{-\kappa}\right].
\end{aligned}}
\tag{GO23}
\]

The constants in this formula do not depend on \(h\). This follows from the finite algebra and the explicit path-length and boundary-area terms, without invoking the older fixed-\(h\) corollary.

Given \(a<1/36\), choose

\[
0<\kappa<1/3,\quad 0<\nu<1/6,\quad
a<\nu b,\quad b<\kappa/2.
\tag{GO24}
\]

The interval is nonempty because \(a<(1/6)(1/3)/2\). With \(h=N^a\) and \(s=N^b\), integer-rounded with a strict exponent gap, GO15 and GO23 give

\[
\frac C{\log N}+CN^{a-\kappa}+CN^{2b-\kappa}
\le\frac{C'}{\log N}.
\tag{GO25}
\]

This proves Theorem 2.

## 5. The annular source deficit now has a quantitative bound

Use the source-exact setup of [odd-source-annular-deficit.md](odd-source-annular-deficit.md). Fix \(u\in\Lambda_n\), \(P\subset\Lambda_N^c\), \(r\ge6n\), \(M\ge2r\), and separated full regular annuli

\[
\mathcal A_j=\Lambda_{2R_j}\setminus\Lambda_{R_j},
\qquad
r\le R_1<\cdots<R_L\le M/2.
\tag{GO26}
\]

Every marker lies in \(\Lambda_M\). Define

\[
a_z^P=\frac{G_{uz}f_z}{f_u},\qquad
A_j^P=\sum_{z\in\mathcal A_j}a_z^P,\qquad
V_j=\sum_{z\in\mathcal A_j}G_{uz},\qquad
d_j^P=\frac{V_j}{A_j^P},
\]

\[
\mathcal D_P=\frac2{L^2}\sum_{j<L}(L-j)(d_j^P-1)_+.
\tag{GO27}
\]

Under the assumptions of GO23 with \(h=M\), put

\[
\varepsilon_N=C_{k,\kappa}\left[
\mathfrak m_M(s)+MN^{-\kappa}
+s^2(N-s)^{-\kappa}\right].
\tag{GO28}
\]

For \(\varepsilon_N\le1/2\), GO23 gives \(|f_z/f_u-1|\le\varepsilon_N\) on all annuli. The weights \(G_{uz}/V_j\) form a probability vector, so

\[
\left|\frac{A_j^P}{V_j}-1\right|\le\varepsilon_N,\qquad
|d_j^P-1|\le\frac{\varepsilon_N}{1-\varepsilon_N}
\le2\varepsilon_N,\qquad
\boxed{\mathcal D_P\le2\varepsilon_N.}
\tag{GO29}
\]

This proves a uniform bound on the actual pure-spin source coefficients. The full-graph source moment \(f_u\) and the positive part before the annular sum are unchanged. For power scales satisfying GO24, \(\mathcal D_P\le C_k/\log N\).

In the three-port case, [three-port-annealed-annular-response.md](three-port-annealed-annular-response.md), (21), independently gives the more direct good-record estimate

\[
|\tau_j(\Lambda_s)|\le6\left[
\mathfrak m_{2R_j}(s)
+C_\kappa R_jN^{-\kappa}\right].
\tag{GO30}
\]

For the same common buffer and exponents, GO15 makes this \(O(1/\log N)\). Its separate bad-record area term is \(Cs^2(N-s)^{-\kappa}\), already present in GO28. Thus the retained three-port annealed term is also quantitatively controlled. The arbitrary-odd conclusion GO29 follows from the exact multiplicity mixture and does not require a new uniform theorem on random deleted domains.

## 6. A common annular mixture removes an unnecessary second scale passage

For each annulus let

\[
\ell_j(z)=\frac{G_{uz}}{V_j},
\qquad
w_z^P=\frac{G_{uz}f_z}{L\sum_{v\in\mathcal A_j}G_{uv}f_v},
\qquad z\in\mathcal A_j.
\tag{GO31}
\]

Both \((w_z^P)_z\) and \((\ell_j(z)/L)_{j,z}\) are probability vectors. Define local mixture laws on the same first-color record \(E(\Lambda_n)\) by

\[
\Lambda_P=\sum_z w_z^P\,\mu_{uz}|_{E(\Lambda_n)},
\qquad
\Lambda_*=\frac1L\sum_j\sum_{z\in\mathcal A_j}
\ell_j(z)\,\mu_{uz}|_{E(\Lambda_n)}.
\tag{GO32}
\]

GO23 gives \(f_z/f_u\in[1-\varepsilon_N,1+\varepsilon_N]\). For a probability vector \(\ell\) and \(r_z\in[1-\varepsilon,1+\varepsilon]\), its normalized tilt \(\ell_zr_z/\sum_v\ell_vr_v\) has TV from \(\ell\) at most \(\varepsilon/(1-\varepsilon)\). Applying this separately on each annulus and then mixing yields

\[
\operatorname{TV}(\Lambda_P,\Lambda_*)\le2\varepsilon_N.
\tag{GO33}
\]

Choose any original far port \(p_0\in P\). Define \(\Lambda_{p_0}\) with the same annuli and constituent laws as GO32, replacing \(f_z\) by \(G_{zp_0}\). By GO6,

\[
\eta_N:=\sup_{z\in\Lambda_M}
\left|\frac{G_{zp_0}}{G_{up_0}}-1\right|
\le C_\kappa MN^{-\kappa}.
\]

The same tilt argument proves

\[
\operatorname{TV}(\Lambda_{p_0},\Lambda_*)\le2\eta_N
\quad(\eta_N\le1/2).
\tag{GO34}
\]

The established finite annular calculation, after passage to the actual critical laws, states

\[
\begin{aligned}
\operatorname{TV}\!\left(
\mu_{\{u\}\cup P}|_{E(\Lambda_n)},\Lambda_P\right)
\le C_{k,\kappa}\left[
L^{-1/2}+\mathcal D_P^{1/2}
+\frac{M^{5/6}N^{-\kappa/2}}{L}
+\frac{n^2}{r}+n^2N^{-\kappa}\right].
\end{aligned}
\tag{GO35}
\]

This is exactly the predecessor's (50). Its proof uses an exterior strand switch preserving the entire first-color local record, finite spin bounds for the second moment, and the common parity-to-full-count kernel. The second color remains \(zP\) inside each switched branch until the source-hit error has been bounded. No branch law is changed here.

The same theorem at the singleton port set \(\{p_0\}\) gives an estimate of the same form for \(\mu_{up_0}\) and \(\Lambda_{p_0}\), with \(\mathcal D_{\{p_0\}}\le2\eta_N\). Adding its bound to GO33–GO35, and increasing constants, proves

\[
\boxed{
\begin{aligned}
\operatorname{TV}\!\left(
\mu_{\{u\}\cup P}|_{E(\Lambda_n)},\,
\mu_{up_0}|_{E(\Lambda_n)}\right)
\le C_{k,\kappa}\left[
L^{-1/2}+\sqrt{\varepsilon_N}+\sqrt{\eta_N}
+\frac{M^{5/6}N^{-\kappa/2}}{L}
+\frac{n^2}{r}+n^2N^{-\kappa}\right].
\end{aligned}}
\tag{GO36}
\]

Linear tilt errors are absorbed into their square roots since the errors lie in \([0,1]\) on the stated tail.

Every mixture in GO31–GO36 uses the same finite marker set. To apply the predecessor, keep \(N,n,r,M,s,P,u\) and the chosen annuli fixed during free exhaustion, and use each finite box's own correlations and normalizers. The finite spin coefficients converge. On a fixed local edge set, complete counts are obtained from the finite parity distribution using the source-independent kernel

\[
\prod_e
\frac{J_e^{n_e}/n_e!}{s_{\eta_e}(J_e)}
\mathbf1_{\{n_e\bmod2=\eta_e\}},
\qquad
s_0(J)=\cosh J,\quad s_1(J)=\sinh J.
\tag{GO37}
\]

Thus the local count probabilities converge in TV without a count cutoff, and the finite mixtures converge as well. GO33–GO34 compare their limiting normalized weights. Only after these passages do the radii vary with the outer scale. In particular, the small source-ratio bound is not inserted into a finite box in place of that box's own correlations.

## 7. The full exponent budget

Fix \(0<\delta<1/108\). Choose fixed parameters satisfying

\[
\begin{gathered}
0<\kappa<1/3,\qquad 0<\nu<1/6,\qquad
\gamma>\frac32,\\
2\delta<\alpha,\qquad
\gamma\alpha<a<\nu b,\qquad
b<\kappa/2.
\end{gathered}
\tag{GO38}
\]

These choices exist. Indeed the limiting upper capacity of \(\nu\kappa/2\) is \(1/36\), while the limiting lower requirement \(2\gamma\delta\) is \(3\delta<1/36\). Choose \(\kappa,\nu,\gamma\) sufficiently close to their strict endpoints so that \(2\gamma\delta<\nu\kappa/2\); then choose \(\alpha,a,b\) successively inside the open gaps.

For every integer \(1\le n\le N^\delta\), set

\[
r=\lceil N^\alpha\rceil,\qquad
M=\lfloor N^a\rfloor,\qquad
s=\lfloor N^b\rfloor.
\tag{GO39}
\]

For all sufficiently large \(N\), uniformly in the stated source geometry, \(r\ge6n\), \(M\ge2r\), \(N\ge C_0M\), \(2M<s\le N/2\), and \(M\le s^\nu\). The regular-annulus theorem supplies the full annuli in GO26 with

\[
L\ge c_\delta\log(M/r)\ge c_\delta'\log N.
\tag{GO40}
\]

GO15 and GO28 give

\[
\varepsilon_N
\le C_{k,\delta}\left[
\frac1{\log N}+N^{a-\kappa}+N^{2b-\kappa}\right]
\le\frac{C_{k,\delta}'}{\log N}.
\tag{GO41}
\]

The two exponent differences are strictly negative. Also

\[
\eta_N\le C N^{a-\kappa},\qquad
\frac{n^2}{r}\le N^{2\delta-\alpha},\qquad
n^2N^{-\kappa}\le N^{2\delta-\kappa}.
\tag{GO42}
\]

These powers are negative. Finally \(a<\nu b<\nu\kappa/2<\kappa/12\), so

\[
\frac56a-\frac\kappa2<-\frac{31}{72}\kappa<0.
\tag{GO43}
\]

Substitution in GO36 proves GO4 with the rate \(C_{k,\delta}(\log N)^{-1/2}\).

Apply GO8 to the one remaining pair \(\mu_{up_0}\) at the original outer radius \(N\). Choose any \(\delta_0\) with \(\delta<\delta_0<1/9\); then \(n\le N^{\delta_0}\) on the required tail. The triangle inequality proves GO3. This step uses no new estimate at the much smaller marker radius \(r\).

One explicit interior choice is

\[
\delta=\frac1{200},\quad
\kappa=\frac3{10},\quad
\nu=\frac3{20},\quad
\gamma=\frac{31}{20},\quad
\alpha=\frac1{80},\quad
a=\frac1{50},\quad b=\frac7{50}.
\tag{GO44}
\]

It satisfies \(2\delta=1/100<1/80\), \(\gamma\alpha=31/1600<1/50<21/1000=\nu b\), and \(b=7/50<3/20=\kappa/2\). The construction of GO15 uses its own fixed auxiliary exponents in GO14; they do not alter these choices.

## 8. Scope, adoption and verification record

The improvement has three concrete parts: rooted reflected source escape closes the actual quadratic exterior tail with \(H^4/S\); the existing exactly normalized multiplicity mixture then yields uniform odd-source transport and source ratios on growing root windows; and the common annular mixture yields the complete local IIC limit without a second passage at the marker radius.

The three-port deleted-domain term from the preceding batch is bounded by GO30. For general fixed odd cardinality, GO29 closes the source deficit directly in the full critical law. No uniform local theorem for arbitrary source-weighted deleted domains or arbitrary boundary parity sectors is used.

The rates in GO5 and GO3 are inverse powers of a logarithm. Neither supplies the scale-integrable signed primitive needed for a fixed amplitude, nor the mesh-divided special-conformal generator. The non-Gaussian lower-defect problem remains separate. Theorem 2 retains an exterior total record jointly with its marked port partition; Theorem 1 retains a local single-current record. No new assertion of their mutual independence is made.

Repeated entries in a bounded odd remote insertion list reduce modulo two before defining the current source set. Its surviving cardinality is positive, odd and bounded by the list length, and all surviving ports remain remote. Taking the maximum of the finitely many constants gives the corresponding version of GO3 and the spin-ratio assertion of GO5.

The following immutable blobs identify the actual source texts at the initial main snapshot.

| Source | Git blob | Reading and use |
|---|---|---|
| Own odd-source-total-current-mixing.md | d70cd8ba867c3f3d3dfe48806d13d7bb811eb8d4 | Complete finite mixture, inverse tilt, source ratio, marked exterior record and infinite passage |
| Own source-multiplicity-response.md | ed714c80d02efcaac1d3136261465a64e5869dd6 | Sections 1–4, complete root-excluding switch, first-entry boundary estimate and common exterior statistic |
| Own odd-source-annular-deficit.md | 562a9d97f36b97b6d8753088c266562f00927f38 | Sections 6–10, all critical coefficients, second moment, local mixture, full-count limit and remaining deficit; its earlier finite corrected two-hit proof is retained through the parent-reviewed source |
| Own growing-window-pair-source-iic.md | 506c1e26fec2d199b99808cc499b86ac24cca65e | Definitions and finite local strand switch; quantitative conclusion adopted through the complete regular-annulus upgrade |
| Own regular-annuli-susceptibility-upgrade.md | c952f5895a4d4627b8a140022169b56ca6ddb574 | Complete counting, P1–P4 reconstruction, source provenance and pair-window substitution |
| Own quadratic-annular-source-comparison.md | 69250e88477e475c0659aa22615b92fb5910a8e0 | Complete retained-color gain, ordered double switch, quadratic correction, normalizer and finite-to-exterior proof |
| Own adaptive-spectral-regularity.md | 7680484a096691cdb42b0691ca1bca5cd16af385 | Relative-gradient proof and path transport; bridge theorem retained with its previously checked source scope |
| Own three-port-annealed-annular-response.md | fc59796fe4e631397afe94d9ba9c8b37b8a4a2ea | Complete annealed formula, factor two, exterior measurability, ordinary fixed-source limit and generic-buffer cost |
| Peer 3.3.2 finite-source-reflection.md | 207a91319558ecd1649a76ff00b66a2aed282528 | Complete proof, specifically FS2–FS5 specialized at an actual source |
| Peer 3.3.2 quantitative-current-mixing.md | 8d0be7f535acafa29eb83295af7add58c5e5c9f1 | Complete proof; PM7–PM8 independently checks the reflected event with every source normalizer |
| Peer 3.3.2 quantitative-annular-deficit.md | 9617e59493a831b6400763a2f31d5b8df6100582 | Complete input/interface audit; its \(H^5/S\), \(\nu<1/10\) result motivated the stronger rooted substitution |

Primary reading in this continuation reopened ADC v4 §3.1–3.2, the critical lower bound and relevant spectral/regular-annulus section, and Panis v1's current definition, Theorem 2.4, Theorem 3.1 and regular-scale definition. The peer folded-current mechanism traces to [Duminil-Copin–Panis, arXiv:2404.05700v2, Lemma 2.3](https://arxiv.org/html/2404.05700v2#S2.SS1); the finite specialization actually used is reconstructed in Section 3. No claim of bibliographic priority or of rereading every historical foundational proof is made.

The root investigator suggested closing the three-port annealed input from the peer exterior estimate. This author identified the existing arbitrary-odd finite mixture as a direct route, derived the rooted-tail improvement, and then the common-mixture comparison. Root independently checked the last comparison and the general exponent budget before this manuscript was written. A separate final-file mathematical review is still required. No numerical current simulation, finite-count truncation or theorem-checking program was used; path and blob checks identify the source artifacts only.
