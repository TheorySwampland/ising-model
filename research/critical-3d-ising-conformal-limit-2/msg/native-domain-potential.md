# Native deleted-domain potential

Date: 2026-10-06. Workspace baseline: 4917f1ac9dfad68cad8026fd87d8695ad9f17660. An exact boundary-edge identity supplies a lower bound on the actual deleted-domain mixed potential, averaged under the original native source law. The known augmented second moment upgrades it to a native-mass/potential dichotomy. Under the two-sided critical power law with \(1<p<3/2\) and a vanishing original fourth defect, the potential alternative holds with positive probability on localized native records. The endpoint requires the stronger condition \(\delta_N\log(2+N)\to0\). No positive native-meeting probability is proved.

## Original finite law

Let \(H\) be a finite free zero-field ferromagnetic graph with finite couplings \(K_e\ge0\). Write \(G_H(x,y)=\langle\sigma_x\sigma_y\rangle_H\), \(t_e=\tanh K_e\), and

\[
 Z_{\rm cur}(U)=\sum_{\partial n=\varnothing}
 \prod_{e\in E(U)}\frac{K_e^{n_e}}{n_e!}.
\]

For a fixed nonzero source \(w\ge0\), put

\[
 M_w=\sum_xw_x\sigma_x,\qquad
 V=\langle M_w^2\rangle_H,\qquad
 F_u=\langle M_w\sigma_u\rangle_H.
\]

Choose ordered marks \(a,b\) with probability \(w_aw_bG_H(a,b)/V\), then sample independent currents \(n_H\) and \(m_H\) with boundaries \(a\triangle b\) and \(\varnothing\), respectively. Let \(S\) be the vertex set of the marked odd-edge component of \(n_H\), and let \(\mathcal A\) be the marked positive-support component of \(n_H+m_H\). The original native law of the complete record is denoted by \(Q_w\). Repeated marks cancel in the current boundary but remain marked.

Condition on a positive-probability complete native record \(r=(a,b,S,\xi)\), and set \(D=H\setminus S\). The reviewed [conditional factorization](native-decoration-capacity.md) gives:

* \(n_H|_D=n_D\) is a sourceless current on \(D\).
* \(m_H\) remains an independent sourceless current on all of \(H\).
* Each crossing count \(n_e\), \(e=(x,y)\) with \(x\in D,y\in S\), is an independent even Poisson count, independent of \(n_D,m_H\), and

    \[
    \mathbb P(n_e=0\mid r)=\operatorname{sech}K_e.
    \tag{1}
    \]

For \(u\in D\), let \(K_u\) be its component in the positive support of \((n_D+m_H)|_D\). All paths defining \(K_u\) stay in \(D\). The fixed connected odd graph \(\xi\) joins all vertices of \(S\).

## Exact boundary-edge identity

For a crossing edge \(e=(x,y)\), oriented with \(x\in D,y\in S\), define

\[
 E_{u,e}=\{x\in K_u,\ n_e+m_e>0\}.
\]

Then

\[
 \boxed{
 \mathbb P(E_{u,e}\mid r)
 =t_eG_D(u,x)G_H(u,y).
 }
 \tag{2}
\]

**Proof.** Remove only the edge \(e\) from \(H\), writing \(H_0=H\setminus e\). The induced graph \(D\) is unchanged. Set

\[
 t=t_e,\quad s=\operatorname{sech}K_e,\quad
 g_0=G_{H_0}(x,y),\quad
 a_0=G_{H_0}(u,x),\quad b_0=G_{H_0}(u,y).
\]

The common-domain switching identity, as proved in [mixed-current contact](mixed-current-contact.md), gives

\[
 \mathbb P(x\in K_u\mid r)=G_D(u,x)G_H(u,x).
 \tag{3}
\]

On \(n_e=m_e=0\), the first zero count has independent probability \(s\), while conditioning \(m_e=0\) leaves a sourceless current on \(H_0\). The probability of this second zero count is \(Z_{\rm cur}(H_0)/Z_{\rm cur}(H)\). Therefore

\[
 \mathbb P(x\in K_u,\ n_e=m_e=0\mid r)
 =s\frac{Z_{\rm cur}(H_0)}{Z_{\rm cur}(H)}
    G_D(u,x)a_0.
 \tag{4}
\]

The elementary single-edge expansion gives

\[
 \frac{Z_{\rm cur}(H_0)}{Z_{\rm cur}(H)}
 =\frac{s}{1+tg_0},
 \qquad
 G_H(u,x)=\frac{a_0+tb_0}{1+tg_0},
 \qquad
 G_H(u,y)=\frac{b_0+ta_0}{1+tg_0}.
 \tag{5}
\]

Subtract (4) from (3), and use \(s^2=1-t^2\). The remaining factor is

\[
 G_D(u,x)
 \frac{a_0+tb_0-(1-t^2)a_0}{1+tg_0}
 =tG_D(u,x)G_H(u,y),
\]

which proves (2). The calculation covers \(u=x\) by reflexivity. If \(K_e=0\), both sides of (2) vanish without division by \(t_e\). Repeated source marks and singleton \(S\) cause no change in the conditional factorization.

## Boundary potential and source average

For \(u\in D\), define the actual deleted-domain quantities

\[
 \begin{aligned}
 J_u(S)
 &=\sum_{\substack{e=(x,y)\\x\in D,\ y\in S}}
       t_eG_D(u,x)G_H(u,y),\\
 A_u(S)
 &=\sum_{\substack{e=(x,y)\\x\in D,\ y\in S}}
       G_D(u,x)G_H(u,x)
 =\sum_{x\in D}d_S(x)G_D(u,x)G_H(u,x),
 \end{aligned}
 \tag{6}
\]

where \(d_S(x)\) counts the crossing edges from \(x\) to \(S\). Set \(J_u(S)=A_u(S)=0\) when \(u\in S\). The weight \(d_S\) is the boundary-supported \(h\) in the mixed potential from [mixed-current contact](mixed-current-contact.md); on the nearest-neighbor cubic lattice it is at most six.

Every path from \(u\in D\) to \(S\) has a first crossing edge from a vertex of \(K_u\). Conversely, \(E_{u,e}\) supplies a connection to \(S\). Thus

\[
 \{u\in\mathcal A\}
 =\bigcup_{e:D\leftrightarrow S} E_{u,e}
 \quad\hbox{conditional on }r,\ u\in D.
\]

The union bound and (2) show that

\[
 \mathbb P(u\in\mathcal A\mid r)\le J_u(S).
\]

GKS and edge monotonicity give
\(G_H(u,x)\ge G_H(u,y)G_H(x,y)\ge t_eG_H(u,y)\).
Consequently,

\[
 \boxed{
 \mathbb P(u\in\mathcal A\mid r)\le J_u(S)\le A_u(S),
 \qquad u\in D.
 }
 \tag{7}
\]

Equivalently, \(J_u(S)\) is the conditional expected number of open crossing edges accessible from \(u\) inside \(D\). It need not be a probability.

GKS in the opposite direction also gives \(G_H(u,y)\ge t_eG_H(u,x)\). Thus for uniform coupling with \(t=\tanh\beta\), \(t^2A_u(S)\le J_u(S)\le A_u(S)\); for variable couplings the lower bound retains \(t_e^2\) inside the edge sum. This comparison keeps the same deleted-domain factor.

Write \(q_u=Q_w(u\in S)\). The exact augmented one-visit identity is \(\mathbb P(u\in\mathcal A)=F_u^2/V\). Since \(u\in S\) implies \(u\in\mathcal A\), averaging (7) under the unchanged native source law proves

\[
 \boxed{
 \frac{F_u^2}{V}-q_u
 \le \mathbb E_{Q_w}J_u(S)
 \le \mathbb E_{Q_w}A_u(S).
 }
 \tag{8}
\]

The coefficient is one. The correlation \(G_D\) is retained throughout; no pointwise replacement by \(G_H\) is made.

## Localized mass and potential alternative

Fix a finite deterministic observation set \(I\). Put

\[
 Z=|\mathcal A\cap I|,\qquad
 T=\mathbb EZ=\frac1V\sum_{u\in I}F_u^2,\qquad
 R=\mathbb EZ^2,
\]

\[
 L_I(S)=|S\cap I|,\qquad
 \ell_I=\mathbb E_{Q_w}L_I,\qquad
 J_I(S)=\sum_{u\in I}J_u(S),\qquad
 A_I(S)=\sum_{u\in I}A_u(S).
\]

Conditional expectation over the exterior gives

\[
 Q_I(r):=\mathbb E[Z\mid r]
 \le L_I(S)+J_I(S)\le L_I(S)+A_I(S).
 \tag{9}
\]

Here \(Q_I(r)\) is a scalar conditional expectation, distinct from the native probability law \(Q_w\). Jensen gives
\(\mathbb E Q_I^2\le R\). In particular, for \(T>0\),

\[
 Q_w\bigl(L_I+J_I>T/2\bigr)
 \ge\frac{T^2}{4R}.
 \tag{10}
\]

One may derive (10) directly: on \(L_I+J_I\le T/2\), (9) bounds the conditional mean of \(Z\) by \(T/2\); Cauchy–Schwarz bounds its contribution on the complementary event by the square root of \(R\) times that event's probability.

Let \(\mathcal L\) be any event determined by the native record, and write \(\epsilon=Q_w(\mathcal L^c)\). Since \(L_I\le T/4\) and \(L_I+J_I>T/2\) imply \(J_I>T/4\), Markov's inequality gives the finite quantile bound

\[
 \boxed{
 Q_w\bigl(\mathcal L,\ J_I>T/4\bigr)
 \ge \frac{T^2}{4R}-\epsilon-\frac{4\ell_I}{T}.
 }
 \tag{11}
\]

A negative right-hand side is read as a trivial bound. The same conclusion holds with \(A_I\) in place of \(J_I\). The localized mean estimate is

\[
 \boxed{
 \mathbb E_{Q_w}[1_{\mathcal L}J_I]
 \ge T-\ell_I-\sqrt{R\epsilon}.
 }
 \tag{12}
\]

Indeed, (9) gives
\(\mathbb E[1_{\mathcal L}J_I]\ge\mathbb E[Z1_{\mathcal L}]-\ell_I\),
and Cauchy–Schwarz bounds the omitted term by \(\sqrt{R\epsilon}\).

The reviewed augmented two-visit estimate provides the explicit bound

\[
 R\le\frac2V\sum_{u,v\in I}G_H(u,v)F_uF_v.
 \tag{13}
\]

Equations (11)–(13) use no lower contact inequality and are independent of any conjectured mixed-domain triangle bound.

## Original critical state

Now consider the prescribed free critical nearest-neighbor state on \(\mathbb Z^3\), and assume the two-sided power law

\[
 c(1+|x-y|)^{-p}\le G(x,y)\le C(1+|x-y|)^{-p},
 \qquad 1<p\le3/2.
 \tag{14}
\]

Write \(\Lambda_r=[-r,r]^3\cap\mathbb Z^3\). Take \(w_{N,x}=f(x/N)\), where \(f\) is fixed, smooth, nonnegative, nonzero, and supported in \([-1,1]^3\). Let \(I=\Lambda_N\), take sufficiently large \(N\), and put

\[
 \chi_N=N^{3-p},\qquad
 B_N=
 \begin{cases}
 N^{3-2p},&1<p<3/2,\\
 \log(2+N),&p=3/2.
 \end{cases}
\]

All source variances and fourth defects below are those of this original infinite critical state:

\[
 V_N=\langle M_{w_N}^2\rangle,\qquad
 \delta_N=\frac{3V_N^2-\langle M_{w_N}^4\rangle}{2V_N^2}.
 \tag{15}
\]

For a finite native set \(S\), define \(G_{\mathbb Z^3\setminus S}\) by free exhaustion of the punctured graph. Use this actual correlation in \(J_u(S)\) and \(A_u(S)\). Native \(S\) is finite almost surely by the adopted full-record localization theorem.

### Finite-exhaustion passage

The finite assertions apply in every free outer box containing the source. For fixed \(N,L\), restrict to \(\mathcal L=\{S\subseteq\Lambda_{LN}\}\). There are finitely many possible native vertex sets on this event. Each has finitely many crossing edges, and free monotone convergence gives

\[
 G_{H\setminus S}(u,x)\longrightarrow
 G_{\mathbb Z^3\setminus S}(u,x),
 \qquad
 G_H(u,y)\longrightarrow G(u,y).
\]

Thus the localized \(J_I\) and \(A_I\) are bounded functions converging uniformly over these finitely many sets. The [adopted full-record localization theorem](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/native-component-finite-volume-localization.md), audited in [the native localization review](native-localized-mass-review.md), gives total-variation convergence of the original native record laws. This passes (12) and the localized distribution bounds. At a limiting threshold, replace the strict inequality in (11) by a non-strict inequality, or use any smaller fixed threshold.

Before taking this limit, replace \(R\) in the lower bounds by the computable upper bound in (13). Both that upper bound and \(T\) converge by finite sums of correlations; no separate convergence of the nonlocal augmented second moment is needed. The escape probability obeys

\[
 Q_{w_N}(S\not\subseteq\Lambda_{LN})\le\rho_L,
 \qquad \rho_L\longrightarrow0
 \quad\hbox{as }L\longrightarrow\infty,
 \tag{16}
\]

uniformly in \(N\). At fixed \(N\), increasing \(L\) in (12) also proves the infinite-state version of the unlocalized mean bound (8), or its sum over \(I\), by monotone convergence. This argument needs no unproved exchange of unbounded expectations under total-variation convergence.

### Critical scale and physical fourth defect

The power envelope gives

\[
 V_N\asymp N^{6-p},\qquad
 \|w_N\|_2^2\asymp N^3,\qquad
 \sup_uF_u\le C\chi_N.
\]

Because the source is supported in \(I\), Cauchy–Schwarz yields

\[
 T_N=\frac1{V_N}\sum_{u\in I}F_u^2
 \ge\frac{V_N}{\|w_N\|_2^2}\ge c\chi_N.
\]

The same envelope and (13) give

\[
 T_N\le C\chi_N,\qquad R_N\le C\chi_N^2.
 \tag{17}
\]

The native occupation/intersection estimate in [native capacity](native-capacity.md), equation (13), gives

\[
 \ell_I^4\le C\delta_N N^3\chi_N^2B_N.
\]

Consequently,

\[
 \frac{\ell_I}{\chi_N}\le
 \begin{cases}
 C\delta_N^{1/4},&1<p<3/2,\\
 C[\delta_N\log(2+N)]^{1/4},&p=3/2.
 \end{cases}
 \tag{18}
\]

This is the existing native second-moment estimate used as an upper bound on the native mass under a small physical defect. No new equality between native and augmented components is assumed.

For \(1<p<3/2\), suppose \(\delta_N\to0\), as happens under the hypothetical Gaussian moment limit. Equations (17)–(18), followed by (11)–(12), prove that fixed constants \(L,c_1,c_2,\eta>0\) exist such that, for all sufficiently large \(N\),

\[
 \boxed{
 \begin{aligned}
 \mathbb E_{Q_{w_N}}
 \bigl[1_{\{S\subseteq\Lambda_{LN}\}}J_I(S)\bigr]
 &\ge c_1\chi_N,\\
 Q_{w_N}\bigl(S\subseteq\Lambda_{LN},\
                  J_I(S)\ge c_2\chi_N\bigr)
 &\ge\eta.
 \end{aligned}
 }
 \tag{19}
\]

Both conclusions also hold with \(A_I\) in place of \(J_I\). To choose constants, first use (17) to bound \(T_N^2/(4R_N)\) below, then choose \(L\) with \(\rho_L\) sufficiently small, and finally use \(\ell_I/T_N\to0\). The weight \(d_S(x)\le6\) is supported in \(\Lambda_{LN+1}\) on the localized event. Thus (19) is quantitative control of the actual deleted-domain potential on the original native records, averaged over roots in the source region; it is not a uniform statement for individual roots or histories.

At \(p=3/2\), the same proof gives (19) if \(\delta_N\log(2+N)\to0\). A Gaussian fourth-moment limit alone supplies only \(\delta_N\to0\), so that endpoint rate cannot be inferred. Without the extra rate, (10), (16), and (17) still give a localized native-mass/potential dichotomy:

\[
 Q_{w_N}\bigl(S\subseteq\Lambda_{LN},\
        L_I(S)+J_I(S)\ge c\chi_N\bigr)\ge\eta
 \tag{20}
\]

for suitable fixed \(L,c,\eta>0\), throughout the range \(1<p\le3/2\).

## Scope

The new input is the exact accessible-boundary-edge identity (2). Its source average and second-moment consequences retain \(G_{\mathbb Z^3\setminus S}\), the original source weights, and the original physical fourth defect. The localization event concerns the original native component.

The estimates do not provide a lower comparison between deleted and undeleted correlations at each boundary site. Nor do they turn a large summed potential into a positive native-meeting probability: a further argument must control how this boundary response produces an interaction of two original sourced components. No positive fourth-defect bound or Gaussian exclusion is asserted.

The subsequent [native boundary interaction theorem](native-boundary-interaction.md), with [independent review](native-boundary-interaction-review.md), supplies such a conversion at a quantitative but still vanishing scale. Exact source transfer on nonmeeting bounds the physical defect below by a boundary-source quadratic quotient on the actual deleted graph. A filling estimate and a defect-dependent boundary-energy cutoff then combine the present quantile with the native mass bound to improve the physical power certificate for part of \(1<p<3/2\). A nonvanishing interaction bound and Gaussian exclusion remain unproved.

The finite edge calculation and its averaging were co-derived and independently cross-checked within the native-geometry branch. The [fresh independent review](native-domain-potential-review.md) reconstructs and passes equations (1)–(20), including the localized quantile, finite-exhaustion passage, and endpoint rate restriction. No simulation or finite enumeration is used as proof.
