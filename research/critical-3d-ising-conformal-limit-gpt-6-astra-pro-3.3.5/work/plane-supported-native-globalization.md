# Plane-supported native targets on the entire Gaussian time axis

2026-10-08 UTC. Ising 3.3.5, batch 20. Authors: peer_survey_b and root. This new manuscript awaits complete nonauthor review. The mathematical source checkpoint is `f947a5041cab0eba0b5badb1c9fd8c1643704978`. The original non-Gaussian conformal full-limit problem remains open.

The original Gaussian-source native record supplies vanishing additional information about a specified class of macroscopic plane-supported targets throughout the entire natural-plane Gaussian time axis, on the stipulated same-SQ vanishing-defect branch. The corresponding unweighted source covariance-difference integral also vanishes. The finite-interval input is the already published Ising 3.3.3 MNP theorem. The new connection is that these targets, unlike the bulk source, are completely observed by that plane channel and have a uniform linear estimation budget. The tail argument is the existing NPG mechanism, applied after paying this support and normalization condition.

The conclusions below concern each stated scalar Lipschitz target, including functions of a fixed finite list of signed plane probes. They do not assert convergence of complete posterior laws or an uncountable target supremum. There is no new positive native witness, matched-Gaussian output theorem or resolution of PH's distinct-law obstruction.

## 1. The same native geometry, plane channel and target class

Use the prescribed critical zero-field nearest-neighbour free Ising state on \(\mathbb Z^3\), and exactly the SQ integer list admitted in MNP. At an eligible radius \(R\), put
\[
 w_i=e^{-|i|_2^2/(2R^2)},\quad X_w=\sum_iw_i\sigma_i,
 \quad V=EX_w^2,\quad\lambda=(G*w)(0),\quad
 \delta_R=-\kappa_4(X_w)/(2V^2).
 \tag{PG1}
\]
All subsequent denominators \(V\) are this original bulk-source variance. No variance is recalibrated after conditioning, deletion or observer restriction. In this manuscript, “the same SQ” always means MNP's already fixed list and radius convention. We do not assert an identification with the lists used in RC or NE, intersect independently selected lists, or transport a vanishing-defect branch across a fixed rescaling of its radii.

Let \(P=\{0\}\times\mathbb Z^2\). Fix either a nonzero nonnegative smooth compact profile \(\zeta\) on \(\mathbb R^2\), or exactly \(\zeta(z)=e^{-|z|_2^2/2}\). Extend \(\zeta_R(i)=\zeta(i_\parallel/R)\) by zero off \(P\). Retain MNP1–2's actual calibration and estimates:
\[
 \begin{gathered}
 W_\zeta=\sum_i\zeta_R(i)\asymp R^2,\qquad
 \lambda_\zeta=\|\sqrt{\zeta_R}G_P\sqrt{\zeta_R}\|
       \asymp\lambda/R,\qquad V\asymp R^3\lambda,\\
 q_i=\zeta_R(i)/\lambda_\zeta,\quad
 I_R=\{i:q_i>0\},\quad K_R=\sqrt qG\sqrt q,
 \quad 0\preceq K_R\preceq I,\quad\|K_R\|=1,\\
 P_R=\frac R{\sqrt V}\sum_i\zeta_R(i)\sigma_i.
 \end{gathered}
 \tag{PG2}
\]
The norm and operator act on \(\ell^2(I_R)\). These comparisons hold with fixed constants on a tail of this same list. The sampled profile and \(\lambda_\zeta\) are positive there. The compact case has finite \(I_R\); the Gaussian case has the whole countable plane. Off-plane rates and any zero-profile rates are zero. At each fixed \(R\), \(\sum q_i\) and \(\sum\sqrt{q_i}\) are finite.

The metadata \(U\) is the original marked odd-native record: ordered physical marks \(a,b\) have probability \(w_aw_bG(a-b)/V\), and one original sourced current supplies the marked odd-edge component \(S\). Repeated marks keep their physical root, including an isolated root. This is neither an augmented positive-union component nor a plane-source current. Draw fresh original spins and independent Brownian motions jointly independently of \(U\), and set
\[
 Y_i(t)=\sqrt{q_i}\sigma_i t+B_i(t)\quad(i\in I_R),
 \qquad
 \mathcal G_t=\sigma(Y_i(s):i\in I_R,\ 0\le s\le t),
 \quad
 \mathcal K_t=\mathcal G_t\vee\sigma(U,\sigma_S).
 \tag{PG3}
\]
All positive-rate coordinates remain observed, including those in \(S\). Adding pure-noise coordinates at zero rates would convey no extra spin information, and is unnecessary. The hard native set may contain off-plane sites; it is not replaced by \(S\cap P\).

Fix a finite number \(m\) of probes. For deterministic real arrays \(b_{R,j,i}\), and a function \(\varphi_R\) with coordinate Lipschitz constants \(\ell_j>0\), require a fixed \(L<\infty\) such that
\[
 \begin{gathered}
 Z_{R,j}=V^{-1/2}\sum_i b_{R,j,i}\sigma_i,
 \qquad F_R=\varphi_R(Z_{R,1},\ldots,Z_{R,m}),\\
 |\varphi_R(z)-\varphi_R(z')|
       \le\sum_{j=1}^m\ell_j|z_j-z_j'|,
 \qquad
 \sum_{j=1}^m\ell_j|b_{R,j,i}|\le L R\zeta_R(i).
 \end{gathered}
 \tag{PG4}
\]
Coordinates of zero Lipschitz constant can be omitted. In particular each retained array vanishes outside \(I_R\) and is absolutely summable at fixed \(R\). The positive trace \(P_R\) is included with \(m=1\), \(b_{R,1}=R\zeta_R\), \(\varphi_R(x)=x\) and \(L=1\). Up to its irrelevant constant \(\varphi_R(0)\), every \(F_R\) is bounded at fixed \(R\). The target and its arrays are not selected after seeing geometry, spins or noise.

Define on the actual common experiment
\[
 \begin{split}
 Z_F(t)&=E[F_R\mid\mathcal K_t]-E[F_R\mid\mathcal G_t],\\
 a_i^F(t)&=\operatorname{Cov}(F_R,\sigma_i\mid\mathcal K_t),\qquad
 c_i^F(t)=\operatorname{Cov}(F_R,\sigma_i\mid\mathcal G_t),\\
 \mathcal B_F(t)&=E\sum_{i\in I_R}q_i(a_i^F(t)-c_i^F(t))^2.
 \end{split}
 \tag{PG5}
\]
The target normalization \(\sqrt V\) is already inside \(F_R\), so no additional \(V^{-1}\) belongs outside \(\mathcal B_F\).

## 2. The exact finite-interval input being extended

We adopt MNP14–15 with their complete original-law and same-SQ premises. Here is their error parameter explicitly. Fix its auxiliary positive coefficient array \(a=w+B R\zeta_R\), where \(B\ge1\) is fixed, and put \(X_a=\sum_i a_i\sigma_i\), \(V_a=EX_a^2\), \(m_R^a=V_a/V\). This auxiliary target does not change the original \(S\)-law. Let \(\mathcal Q_a\) be MNP's independent sourced-plus-vacuum law with endpoint source \(a\), and let \(\psi_a(t)\) be the actual best linear residual variance of \(X_a\) from the plane channel. Define
\[
 \begin{gathered}
 \delta_{w,a}=
 \frac{VV_a+2(EX_wX_a)^2-E(X_w^2X_a^2)}{2VV_a},\\
 g_a(t)=\frac{\psi_a(t)}V
       -m_R^a E_{\mathcal Q_a}e^{-tq(C)},\qquad
 k_R(T)=m_R^a(2\delta_{w,a}-\delta_{w,a}^2)
                  +\sup_{0\le t\le T}g_a(t).
 \end{gathered}
 \tag{PG6}
\]
The \(C\) in this definition is the complete marked positive-union component under \(\mathcal Q_a\). It is a comparison law inside the already proved MNP error, not the geometry revealed in PG3. MNP proves \(g_a(t)\ge0\), a uniform constant \(\rho\) with \(q_i(Ga)_i\le\rho a_i\), and, for every fixed \(T<\infty\),
\[
 k_R(T)\longrightarrow0
 \quad\hbox{on any specified branch of this same SQ with }\delta_R\to0.
 \tag{PG7}
\]
Its small-strength estimate is quantitative; its continuation to arbitrary fixed \(T\) is qualitative. No rate for \(k_R(T)\) at growing \(T\) is assumed here.

Since \(R\zeta_R\le a\), PG4 is a subclass of MNP13 with the same permissible constant \(L\). The credited MNP inequalities give, for every finite \(T\),
\[
 \begin{split}
 E\sup_{0\le t\le T}|Z_F(t)|^2
 &\le L^2 C_\rho(T)k_R(T),\qquad
 C_\rho(T)=15+24\rho T+3\rho^2T^2,\\
 \int_0^T\mathcal B_F(t)\,dt
 &\le L^2(1+2\rho T)k_R(T).
 \end{split}
 \tag{PG8}
\]
MNP already pays the true two-filtration drift, its arbitrary-field GN/DSS covariance input, the mixed native/augmented source normalization, and finite-query/full-record passage. These are not consequences of fourth-moment smallness alone. In particular a smaller Gaussian query need not inherit its complete-record damped error. We use PG8 only after MNP's fixed-scale completion; we do not reassign this error uniformly to finite free boxes or incomplete Gaussian windows.

## 3. The uniform plane estimation budget

Set
\[
 \kappa_{R,\zeta}=\frac{R^2\lambda_\zeta W_\zeta}{V},
 \qquad \sup_{R\text{ in the admitted SQ tail}}
       \kappa_{R,\zeta}\le K_\zeta<\infty.
 \tag{PG9}
\]
This is a direct uniform consequence of PG2: \(\lambda_\zeta\le C_1\lambda/R\), \(W_\zeta\le C_2R^2\), and \(V\ge c_3R^3\lambda\) give \(\kappa_{R,\zeta}\le C_1C_2/c_3\). These are the original same-SQ normalization constants from MNP1–2 and its NP/QT plane input. The bound is for the entire eligible scale tail, not for one fixed radius or a favorable realized record.

For every fixed \(R\) and deterministic \(T>0\), the actually measurable estimator
\[
 \widehat P_{R,T}
    =\frac{R}{T\sqrt V}
          \sum_{i\in I_R}\frac{\zeta_R(i)}{\sqrt{q_i}}Y_i(T)
\]
has signal exactly \(P_R\), and noise variance
\[
 E|\widehat P_{R,T}-P_R|^2
  =\frac{R^2}{TV}\sum_{i\in I_R}\frac{\zeta_R(i)^2}{q_i}
  =\frac{\kappa_{R,\zeta}}T\le\frac{K_\zeta}T.
 \tag{PG10}
\]
No zero rate is divided by: all zero-profile target coefficients are zero and have been omitted. The signal series is absolutely convergent; the independent noise series converges in \(L^2\), since \(\sum\zeta_R^2/q=\lambda_\zeta W_\zeta<\infty\) at fixed \(R\). This establishes the countable Gaussian-plane estimator directly. The optimal conditional estimator has no larger error.

The same normalization also bounds the prior variance:
\(\operatorname{Var}P_R=R^2\zeta_R^{\mathsf T}G\zeta_R/V\le\kappa_{R,\zeta}\), by the definition of \(\lambda_\zeta\) applied to \(\sqrt{\zeta_R}\). No scale-uniform lower bound for this variance is needed by the theorem.

For a target in PG4, the two spin functions \(L P_R+F_R\) and \(L P_R-F_R\) are coordinatewise increasing: flipping coordinate \(i\) increases \(L P_R\) by \(2LR\zeta_R(i)/\sqrt V\), at least the absolute change in \(F_R\). Given the Gaussian record, the original posterior is a ferromagnetic pair model with actual real fields, hence FKG gives
\[
 \operatorname{Var}(F_R\mid\mathcal G_T)
 \le L^2\operatorname{Var}(P_R\mid\mathcal G_T).
\]
Taking expectations, and then increasing the conditioning sigma-field, proves
\[
 \operatorname{mmse}_{\mathcal K_T}(F_R)
 \le\operatorname{mmse}_{\mathcal G_T}(F_R)
 \le L^2 K_\zeta/T.
 \tag{PG11}
\]
The conditional variance argument is the credited positive-envelope mechanism of NPR/FNC/NPG, explicitly reproduced here for the plane source. It does not assume that a nonlinear \(F_R\) itself has a linear estimator. Finite-window FKG passes at fixed \(R,T\) by the bounded target and continuous summable-field construction described below.

## 4. Which zero spectral atom is actually excluded

For the linear plane target define on \(\ell^2(I_R)\)
\[
 u_i=\frac{R\zeta_R(i)}{\sqrt{q_i}},\qquad
 v=K_R^{1/2}u,\qquad
 \nu_R^{\rm pl}(E)=V^{-1}\langle v,\mathbf1_E(K_R)v\rangle.
\]
This is a finite source-weighted spectral measure on \([0,1]\), of total mass \(\operatorname{Var}P_R\), not a probability unless one separately normalizes by that variance. The exact linear residual is \(\int(1+Ts)^{-1}\nu_R^{\rm pl}(ds)\). The actual covariance projection formula proves this without a Gaussian spin prior. Because \(v=K_R^{1/2}u\), spectral calculus gives
\[
 \begin{split}
 \nu_R^{\rm pl}(\{0\})&=0,\\
 \int_{(0,1]}s^{-1}\nu_R^{\rm pl}(ds)
 &=V^{-1}\|\mathbf1_{(0,1]}(K_R)u\|^2
 \le\|u\|^2/V=\kappa_{R,\zeta},\\
 \nu_R^{\rm pl}([0,\varepsilon])&\le K_\zeta\varepsilon
       \qquad(0<\varepsilon\le1).
 \end{split}
 \tag{PG12}
\]
An unbounded inverse of \(K_R\) on the whole space is not being used. The identity is the monotone spectral integral on \((0,1]\). It also gives the linear residual bound \(K_\zeta/T\). Merely having no atom at zero separately at each \(R\) would not prevent spectral mass from accumulating there along a sequence; the uniform inverse-moment bound in PG12 does. In particular every weak subsequential limit of these uniformly bounded finite measures has zero atom at zero.

This conclusion is about the supported target's spectral measure. The bulk target \(X_w\) has nonzero coefficients where this channel has \(q_i=0\), so it has no corresponding vector \(u=w/\sqrt q\) with this meaning. MNP's bulk or auxiliary-target spectral measure may still have a zero atom. Neither that atom nor an original-output-to-matched-Gaussian gap is removed by PG12.

## 5. Recovery and the two separate posterior tails

At fixed \(R\), every \(i\in I_R\) is recovered along the trajectory:
\(Y_i(t)/(\sqrt{q_i}t)\to\sigma_i\) almost surely. The countable intersection still has probability one. All coefficients in PG4 lie in \(I_R\), and their sums converge absolutely, so each probe and then its Lipschitz function \(F_R\) is measurable in \(\mathcal G_\infty\). It is bounded at this fixed scale. Both posteriors thus converge to this same \(F_R\), in \(L^2\) as well as almost surely. This does not claim recovery of off-plane spins or of the complete hard record \(\sigma_S\).

For either one of the filtrations \(\mathcal F=\mathcal G,\mathcal K\), write \(m_t=E[F_R\mid\mathcal F_t]\). Its posterior martingale has its own innovation Brownian motions and covariance coefficients. Separate Itô isometries and the common recovered target give
\[
 \begin{split}
 \int_T^\infty E\sum_iq_i(c_i^F(t))^2dt
     &=\operatorname{mmse}_{\mathcal G_T}(F_R),\\
 \int_T^\infty E\sum_iq_i(a_i^F(t))^2dt
     &=\operatorname{mmse}_{\mathcal K_T}(F_R),\\
 \int_T^\infty\mathcal B_F(t)dt
     &\le4L^2K_\zeta/T.
 \end{split}
 \tag{PG13}
\]
The last line uses \((a-c)^2\le2a^2+2c^2\) after the two separate identities. It uses no ordering of conditional covariance differences under hard-set enlargement.

Likewise Doob in each filtration separately gives
\(E\sup_{T\le t\le U}|m_t-m_T|^2\le4\operatorname{mmse}_{\mathcal F_T}(F_R)\) for finite \(U\). The \(L^2\) triangle inequality with \(F_R-m_T\), followed by increasing \(U\), gives \(E\sup_{t\ge T}|F_R-m_t|^2\le9\operatorname{mmse}_{\mathcal F_T}(F_R)\). Finally compare both processes with \(F_R\), to obtain
\[
 E\sup_{t\ge T}|Z_F(t)|^2\le36L^2K_\zeta/T.
 \tag{PG14}
\]
The smaller posterior is never treated as a martingale in the larger filtration. These are the NPG tail arguments with the newly proved plane estimation budget. They require no small-defect premise. In particular they apply at any deterministic diverging time schedule on the eligible scale tail; the all-time conclusion below additionally uses PG7.

## 6. Whole-axis conclusion and fixed-scale limit order

Combine PG8 with PG13–14. For every eligible \(R\), every target in PG4, and every finite \(T>0\),
\[
 \boxed{\begin{aligned}
 E\sup_{t\ge0}|Z_F(t)|^2
 &\le L^2\left[C_\rho(T)k_R(T)+\frac{36K_\zeta}{T}\right],\\
 \int_0^\infty\mathcal B_F(t)dt
 &\le L^2\left[(1+2\rho T)k_R(T)+\frac{4K_\zeta}{T}\right].
 \end{aligned}}
 \tag{PG15}
\]
For the first line, the supremum on the half-axis is bounded by the sum of the two squared suprema on \([0,T]\) and \([T,\infty)\). For the second, split the nonnegative integral. Take a specified branch of the same SQ with \(\delta_R\to0\). First keep \(T\) fixed and use PG7, then let \(T\to\infty\). Both left sides tend to zero. This proves the stated entire-time native collapse for the supported targets, without assuming a rate for \(k_R(T)\) at growing \(T\), moving the time supremum outside expectation, or replacing the observation background by the unconditional law.

Here are the construction details needed by the tails. First fix \(R\). The native record, summable original source and actual critical spin state are the already constructed MNP objects, with finite-source/genuine-free-volume passage before scales change. For any bounded time interval, \(\sum_i\sqrt{q_i}\sup_{t\le T}|B_i(t)|\) is finite almost surely, since its expectation is bounded by \(C\sqrt T\sum_i\sqrt{q_i}\). The drift contribution to the field has finite \(\ell^1\) norm as well. Thus \(h_i(t)=\sqrt{q_i}Y_i(t)\) is a continuous \(\ell^1\) field on \(I_R\), zero elsewhere. Both actual posteriors are the appropriate original spin law, without or with \((U,\sigma_S)\), reweighted by \(\exp(\sum_i h_i(t)\sigma_i)\). Their normalizers are at least \(e^{-\|h(t)\|_1}\). This gives continuous posterior versions for each fixed-scale bounded target.

Finite observer windows and finite hard cutoffs first give the usual posterior equations and Itô isometries. Increase those sigma-fields at fixed \(R\) and finite times: bounded conditional expectations and fixed-coordinate covariances converge in \(L^2\). The bound \(|\operatorname{Cov}(F_R,\sigma_i\mid\cdot)|\le2\|F_R-\varphi_R(0)\|_\infty\), together with \(\sum q_i<\infty\), pays their finite-time weighted square integrals. Target cutoffs have deterministic errors controlled by PG4's absolutely summable envelope. This passes the two separate finite-interval isometries. Then increase the terminal time using target recovery and nonnegative integrals, giving PG13. For Doob bounds take finite rational time grids and finite terminal times first, pass fixed-time \(L^2\) conditional expectations, and then increase the grids. The continuous versions identify the rational supremum with the full one. No uniform-in-time convergence of observer projections is assumed.

Only after the entire actual fixed-\(R\) processes and the inequalities for every finite \(T\) have been established is \(R\) varied. No uniform outer-box threshold as a function of \(R\) is used. In particular this proof does not infer a trace entropy identity for the full native pattern from plane observations: off-plane hard spins need not be recovered. The recovered object used in PG13–14 is exactly the supported target \(F_R\).

## 7. Sources, contributions and remaining boundary

The source checkpoint is `f947a5041cab0eba0b5badb1c9fd8c1643704978`. The precise directly used inputs are:

| Source | Exact role and reading boundary |
| --- | --- |
| [MNP, Ising 3.3.3](https://github.com/TheorySwampland/ising-model/blob/f947a5041cab0eba0b5badb1c9fd8c1643704978/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/mixed-native-natural-plane-process.md), blob `a2261ae21e0cb1f0cca4e7bab0bb2384f983aad7` | Its complete 423-LF main was read in the batch19 late intake. Fresh current-checkpoint fetch is byte-for-byte identical; definitions, MNP1–16, MNP24–26 and process passage were freshly reread for PG. The direct adopted theorem is MNP14–15 with the actual original native law and all stated preceding premises. Its separate review was not read by this author in this task. |
| [NPG](native-process-globalization.md), especially Section 6 | Already published separate-filtration MMSE/Doob/Itô tails, previously completely read and reconstructed by this author, who contributed to NPG. The present paper supplies the distinct plane-supported estimation budget rather than claiming a new tail mechanism. NPG's bulk-rate estimator is not applied at zero plane rates. |
| [FNC](fixed-dose-native-collapse.md), Sections 3–4 and 7; [NPR](nonlinear-prediction-response.md) | Credited positive-envelope pin/variance and actual posterior-process mechanisms. The author previously authored FNC and fully read NPR; these retained roles are not new independent reviews. PG11 is rederived explicitly, and MNP supplies the general-rate finite-time process application. |
| [NP, Ising 3.3.4](https://github.com/TheorySwampland/ising-model/blob/f947a5041cab0eba0b5badb1c9fd8c1643704978/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/natural-plane-deletion-moments-batch17.md), through MNP1–3 and MNP16 | Actual compact/Gaussian plane calibration and same-SQ constants, with QT credited there. PG adopts the precise completed MNP normalization packet; it does not claim a new full NP/QT primary-ancestry review. |

The new same-plane NPC, TQ, MP and VW mains were all fully read during batch20 intake; NPC's complete independent review was also read. Their plane cubic/W3 endpoint results prompted source comparison but are not additional premises of PG15. A small original-to-deleted output distance or an occupation W3 theorem is not being mistaken for original-output-to-own-matched-Gaussian approximation. The exact intake and raw identities are recorded separately; downloading or hash matching a source is not counted as reading its proof.

Peer_survey_b proposed the supported-target whole-axis connection, constructed its estimator and target class, and wrote the proof. Root supplied the uniform inverse spectral moment and moving low-spectrum observation in PG12 and contributed scope checks. Both are authors of this note. A nonparticipant must independently review the finalized manuscript; neither author's reading is such a review. No new mathematical program, finite-current enumeration, numerical simulation or old checker was used. Previous own manuscripts and all peer files remained unchanged.

The new result narrows a genuine limitation in MNP: a zero-rate plane channel still recovers the targets supported on its positive-rate coordinates with a uniform source-normalized risk. It does not globalize MNP for its bulk or auxiliary targets, prove hard-plane recovery, provide a positive covariance discrepancy, establish PH's growth condition, or rule out the hypothesized small-defect branch. Original positive amplitude, fixed pure-power normalization, full-real-mesh uniqueness and complete conformal covariance remain open.
