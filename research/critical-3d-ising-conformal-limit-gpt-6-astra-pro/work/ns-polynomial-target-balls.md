# Polynomial target balls in the original completed current-event mean

Ising 3.3.1; P48 author candidate, 2026-10-09 UTC. Mathematical authors: root and p42_active_response. Scratch only, pending a new complete nonauthor review. The frozen P47 CGN and QP inputs were submitted for their own independent review; this manuscript does not prefill their acceptance or publication. Adoption of the corresponding inherited interfaces must follow their actual review status.

**Result.** The original retained target marks are far enough apart to use two intact target balls with radius a fixed positive power of \(1/\delta_R\). Their neighbourhood error in the actual completed mean tends to zero with a positive power of \(\delta_R\), using the capped completion and no initial \(L^p\) moment. The exact four-factor current kernel, its true exterior mixture, the original \(s_2/s'\) coefficient and the previous conditional positive-response lower comparison remain. QP's exact query-root resummation extends to this radius with both ordered coefficients retained.

This upgrades the logarithmic radius in GN's current-event application. The target-neighbourhood mechanism itself belongs to TH/GN, and the cap-to-neighbourhood application is the frozen CGN interface. The two-point lower bound used for separation is the classical Simon–Lieb consequence, not a new estimate or a proved critical power-law asymptotic. A vanishing upper bound for the remaining source-normalized long-arm mean is still missing. All O1–O5 remain open.

## 1. Keep the original law and all previous parameters

Use GN's actual infinite-volume free, zero-field, nearest-neighbour critical model on \(\mathbb Z^3\). Write \(g_J(B)=\langle\sigma_B\rangle_J\), \(G_J(u,v)=g_J(u\triangle v)\), \(t=\tanh\beta_c\in(0,1)\), and for each fixed real \(R>0\),

\[
w_R(z)=e^{-|z|_2^2/(2R^2)},\quad
M_w=\sum_z w_R(z)\sigma_z,\quad
V_R=E_GM_w^2,\quad
\delta_R=\frac{3V_R^2-E_GM_w^4}{2V_R^2}.
\tag{PGN1}
\]

The generating law \(\mu^{\rm full}\) samples ordered physical \(a,b\) with probability \(w_aw_bG_G(a,b)/V_R\) and two complete integer currents with sources \((a\triangle b,\varnothing)\). The independently drawn ordered target pair has the original joint prior
\[
\pi(x,y)=\frac{w_xw_yG_0(x,y)}{V_R},\qquad G_0=G_G,\qquad
P^{\rm full}=\mu^{\rm full}\otimes\pi .
\tag{PGN2}
\]
Its pushforward to the original NS parity record and marks is OC's \(P\). No target-coordinate independence is imposed.

Run the unchanged nominal NS rule through ordinary completion \(\tau\). Keep the original proper N1 observation \(\nu\le T\), with its actual CR priority, initial event \(A\), density \(\xi=R_0\), and common \(L\). For the same retained test let
\[
\bar h_k=\mathbf1_{\{k<\nu\}}(L_k-L_{k+1}),\qquad
h_k=\mathbf1_{\mathcal E_{R,k}}\bar h_k,\qquad
\mathcal I_R=E_P\sum_k h_k\chi_k .
\tag{PGN3}
\]
The original-heavy answered decrease and original continuation stay in \(h_k\). At a supported prefix, \(H_k=G\setminus F_k\), \(S=S_{1,k}\), \(S_2=S_{2,k}\), \(X=x\triangle y\), and
\[
s=g_{H_k}(S)>0,\quad s'=g_{H_k}(S\triangle X)>0,\quad
s_2=g_{H_k}(S_2)>0,\qquad
\chi_k=P_{H_k}^{S\triangle X,\varnothing}(x\not\leftrightarrow y)\in[0,1].
\tag{PGN4}
\]
This test second current is vacuum. The actual N1 remaining pair has sources \((S\triangle X,S_2)\); it is not replaced by the test law.

Retain exactly the previously fixed parameters
\[
0<\theta<1,\quad 0\le\alpha<1-\theta/2,\quad 0<\sigma<1/2,\quad
\gamma=\alpha+\theta/2>0,\quad \Lambda_R=\delta_R^{-\theta},
\tag{PGN5}
\]
and the same \(\rho,p,A,n_A,\nu,T\). Here \(\sigma\) names FD's old weak-source exponent, not a spin variable. The test remains
\[
\mathcal E_{R,k}
=\{G_0(x,y)<\delta_R^\gamma\}\cap\{Z_k<\delta_R^\sigma\},
\tag{PGN6}
\]
where \(Z_k\) is the original maximum over feasible post-answer first-source correlations; both answers are feasible at a nonbridge. This paper neither reselects these parameters nor adds a source threshold.

Let \(K\) be the complete positive-union component of the physical generating root \(a\), retaining that root when \(a=b\). Let \(\mathcal C_k\) be GN's queried-odd genealogy. SG/GN prove
\[
S_{1,k}\cup S_{2,k}\subset\mathcal C_k\subset K,
\quad
e\in F_k\Longrightarrow e\cap\mathcal C_k\ne\varnothing ,
\quad e_k\cap\mathcal C_k\ne\varnothing .
\tag{PGN7}
\]
The last assertion concerns the prospective actual query. The queried genealogy edges have been deleted from \(H_k\); they are not surviving connecting paths.

## 2. The classical input is used only for the undeleted target correlation

For this full-space critical Ising state, there is a fixed \(c_0\in(0,1]\) such that
\[
G_0(x,y)\ge\frac{c_0}{(1+\|x-y\|_\infty)^2}
\qquad(x,y\in\mathbb Z^3).
\tag{PGN8}
\]
This is the classical Simon–Lieb lower bound, as explicitly recorded and credited to Simon in Duminil-Copin–Panis, *New lower bounds for the (near) critical Ising and \(\varphi^4\) models' two-point functions*, [arXiv:2404.05700v2, (1.7)](https://arxiv.org/html/2404.05700v2). Their norm convention is the infinity norm. Specialize \(d-1=2\), decrease the constant to at most one, and include the diagonal \(G_0(x,x)=1\). The paper's stronger new results are not needed here.

PGN8 is applied to \(G_0\) on the original undeleted lattice. No such uniform lower bound is asserted on \(H_k\), \(H_k\setminus e_k\), a finite target ball, or a finite outer box near its boundary. It is a one-sided inequality; no exponent \(\eta\), asymptotic amplitude, or pure-power scaling limit is assumed.

Define the single fixed analytic exponent and radius
\[
\eta_*=\min\{\gamma/4,(1-\theta)/6\}>0,\qquad
L_{\rm poly}(R)=\lfloor\delta_R^{-\eta_*}\rfloor .
\tag{PGN9}
\]
This radius is a power of \(1/\delta_R\). No prescribed relation between \(\delta_R\) and \(R\) is used. The radius changes only the analytic decomposition of \(\mathcal I_R\), not the experiment or any stop.

Here is an explicit eventual separation threshold. Put
\[
a_*=\gamma/2-\eta_*>0,\qquad
\delta_0=\min\{1/2,(\sqrt{c_0}/6)^{1/a_*}\}>0.
\]
For \(0<\delta_R\le\delta_0\), \(L=L_{\rm poly}(R)\ge1\). If the original mark condition in PGN6 holds, PGN8 gives
\[
\begin{aligned}
1+\|x-y\|_\infty&>\sqrt{c_0}\,\delta_R^{-\gamma/2},\\
\|x-y\|_\infty&>6\delta_R^{-\eta_*}-1
                 \ge5\delta_R^{-\eta_*}>4L .
\end{aligned}
\tag{PGN10}
\]
The constant threshold \(\delta_0\) expresses where this theorem applies along the same positive-deficit collapse family. It is not a test on a sampled prefix. The strict original mark inequality is preserved.

## 3. Pay the larger neighbourhood in the actual completed measure

For any deterministic integer \(L\ge0\), define exactly the previous neighbourhood events
\[
\mathsf{Bad}_L=\{\operatorname{dist}_\infty(\{x,y\},K)\le L+1\},
\qquad
\mathsf{Far}_{k,L}
=\{\operatorname{dist}_\infty(\{x,y\},\mathcal C_k)>L+1\}.
\]
The latter is predictable; the former is a full-current event and need not be determined by the terminal parity record. Put
\[
\mathcal I_R^{\rm far}(L)
=E_P\sum_kh_k\mathbf1_{\mathsf{Far}_{k,L}}\chi_k,\qquad
M_R=E_P\sum_kh_k\le3.
\]

The frozen CGN4–8 interface, based on the credited peer333 CD cap and TH/GN's neighbourhood mechanism, is
\[
\begin{gathered}
\sum_k h_k\le\mathbf1_A\min\{\xi,\Lambda_R\}\le\Lambda_R
\quad\text{on the original full-current space},\\
P^{\rm full}(\mathsf{Bad}_L)\le b_R(L),\qquad
b_R(L)=\min\{1,2(2L+3)^3q_*\}
\le\min\{1,16(2L+3)^3\delta_R\}.
\end{gathered}
\tag{PGN11}
\]
Here \(q_*=\sup_z(\sum_u w_uG_G(z,u))^2/V_R\), with the complete Gaussian retained. To recall the cap's exact scope: every selected answered loss occurs at \(k<\nu\), where \(L_k\le R_k\le\Lambda_R\), and subsequent decreases telescope; a likelihood overshoot cannot increase \(L\). This pathwise record inequality is pulled back to the full-current space before it is multiplied by \(\mathsf{Bad}_L\).

By PGN7, failure of \(\mathsf{Far}_{k,L}\) implies the same-sample \(\mathsf{Bad}_L\). Thus
\[
\sum_k h_k\mathbf1_{\mathsf{Far}_{k,L}^c}\chi_k
\le\Big(\sum_k h_k\Big)\mathbf1_{\mathsf{Bad}_L}
\le\Lambda_R\mathbf1_{\mathsf{Bad}_L}.
\]
Taking expectations, with no \(Lv\) substitution inside that future event, gives the exact CGN8 consequence
\[
0\le\mathcal I_R-\mathcal I_R^{\rm far}(L)
\le\min\{M_R,\Lambda_R b_R(L)\}.
\tag{PGN12}
\]

Set \(\mathcal I_R^{\rm poly}=\mathcal I_R^{\rm far}(L_{\rm poly}(R))\). For \(0<\delta_R\le\delta_0\), \(2L_{\rm poly}+3\le5\delta_R^{-\eta_*}\). Therefore
\[
\boxed{
0\le\mathcal I_R-\mathcal I_R^{\rm poly}
\le\varepsilon_R^{\rm poly}
:=\min\{M_R,\Lambda_R b_R(L_{\rm poly})\}
\le2000\,\delta_R^{\,1-\theta-3\eta_*}
\le2000\,\delta_R^{(1-\theta)/2}.}
\tag{PGN13}
\]
The exponent is positive because the old \(\theta<1\) is fixed. This upper estimate uses no H or IP-H hypothesis. It holds at every stated fixed real scale and tends to zero along any specified positive-deficit family with \(\delta_R\to0\); it does not construct such a family.

The radius now grows faster than \(\log(1/\delta_R)\). The claim is that this larger neighbourhood can still be removed with vanishing cost, not that its error is smaller than the old logarithmic-radius error. No improvement over TH's general neighbourhood mechanism or a new Gaussian calibration is claimed.

## 4. Two separated balls with every incident edge still unqueried

For a selected prefix satisfying \(\mathsf{Far}_{k,L_{\rm poly}}\), put
\[
Q_x=x+[-L_{\rm poly},L_{\rm poly}]^3\cap\mathbb Z^3,\qquad
Q_y=y+[-L_{\rm poly},L_{\rm poly}]^3\cap\mathbb Z^3.
\]
PGN10 makes these balls disjoint and leaves no nearest-neighbour edge between them. If a queried edge had an endpoint in one ball, its endpoint in \(\mathcal C_k\), supplied by PGN7, would be at distance at most \(L_{\rm poly}+1\) from that target. This contradicts Far. The same proof applies to the prospective query \(e_k\).

Consequently the whole incident edge layer of each ball is present in both \(H_k\) and \(D_k=H_k\setminus e_k\). Both original sources \(S,S_2\) lie outside the balls. In the auxiliary law with sources \((S\triangle X,\varnothing)\), the first source restricted to each ball is precisely its one physical target; the second source restricted there is empty. Coincident targets fail the original strict mark condition, and a target on the genealogy fails Far. Such occurrences were not discarded from the original probability law.

On \(\chi_k\)'s test disconnection event, let \(K_x,K_y\) be the complete two-current union components of the physical targets. They are disjoint and each has even total \(S\triangle X\)-parity. Hence
\[
|S\cap K_x|\equiv|S\cap K_y|\equiv1\pmod2 .
\tag{PGN14}
\]
Both complete components therefore contain paths from their targets out of the respective radius-\(L_{\rm poly}\) balls to the external source \(S\subset\mathcal C_k\). The two paths belong to different support components and do not meet. This neither supplies surviving genealogy edges nor identifies the two arms with independent IICs.

## 5. Preserve the full exterior mixture and original source coefficient

The GN19–23 conditional-current proof needs only the geometry just verified at a fixed prefix and fixed finite radius. Its construction at the new radius is explicit. Put
\[
E_{\rm in}=E(Q_x)\mathbin{\dot\cup}E(Q_y),\qquad
E_{\rm out}=E(H_k)\setminus E_{\rm in},\qquad
B_1=S\triangle X,\quad B_2=\varnothing .
\]
All crossing edges belong to \(E_{\rm out}\). Given the two entire exterior integer currents \(\omega_i\), set, for \(j=x,y\),
\[
T_{i,j}=\{v\in Q_j:\ \sum_{e\ni v,\ e\in E_{\rm out}}\omega_i(e)
                         \text{ is odd}\},\qquad
A_{i,j}=(B_i\cap Q_j)\triangle T_{i,j}.
\tag{PGN15}
\]
On the actual supported exterior, \(T_{1,j}\) is odd and \(T_{2,j}\) is even. Thus \(A_{1,j}=\{j\}\triangle T_{1,j}\) and \(A_{2,j}=T_{2,j}\) are feasible even sources in the complete connected ball. The exact conditional interior law is
\[
\mathcal K_{k,\omega}^{\rm poly}
=\bigotimes_{j=x,y}\bigotimes_{i=1,2}P_{Q_j}^{A_{i,j}(\omega)} .
\tag{PGN16}
\]
Each of its four factorial-current factors has its own finite normalizer \(Z_{Q_j}^{A_{i,j}}\). These factors belong to the genuine exterior marginal \(\Pi_{k,{\rm poly}}^{\rm out}\); they are not removed by conditioning.

In a finite outer graph that marginal has the same exterior source constraint as GN21, its four interior partition factors, and global normalizer
\[
Z_{H_k}^{S\triangle X}Z_{H_k}^{\varnothing}
=(Z_{H_k}^{\varnothing})^2s' .
\tag{PGN17}
\]
At criticality it means the actual pushforward exterior law, not a ratio of infinite partition sums. Define
\[
\Theta_{k}^{\rm poly}(\omega)
=\int\mathbf1_{\{x\not\leftrightarrow y\}}
          (\omega\oplus m_{\rm in})\,\mathcal K_{k,\omega}^{\rm poly}(dm_{\rm in}).
\]
The test includes the entire union support. Then
\[
\chi_k=\int\Theta_k^{\rm poly}(\omega)\,
                     \Pi_{k,{\rm poly}}^{\rm out}(d\omega).
\tag{PGN18}
\]

For completeness, finite factorial weights give PGN16 directly. At a fixed critical prefix and finite \(L_{\rm poly}\), this kernel depends on the exterior only through the finitely many crossing parities in PGN15. The KS/GN local current limits, with the source-independent conditional integer decorations, pass bounded interior/exterior cylinder expectations. A monotone-class argument gives the full exterior conditional kernel. Disintegration then allows the global indicator in PGN18. No global connectivity event is passed through cylinder convergence, and no limit uniform in the growing radius is assumed. Conditioning further on disconnection can couple the four interior factors.

Let \(n_k=|O_{1,k}|+|O_{2,k}|\), \(W_4=w_aw_bw_xw_y/V_R^2\), and, at a nonbridge query \(e_k\), retain the original determinant
\[
\mathfrak d_k=
g_{D_k}(S)\,g_{D_k}(S\triangle\partial e_k\triangle X)
-g_{D_k}(S\triangle\partial e_k)\,g_{D_k}(S\triangle X).
\]
Only the predictable new Far mask is inserted into CE17/GN18. Therefore
\[
\boxed{
\mathcal I_R^{\rm poly}
=\sum_{k,\beta_k,x,y}
W_4G_0\,t^{n_k+1}\zeta_{F_k+e_k}^{\,2}
\mathbf1_{\{k<\nu,\mathcal E_{R,k},\mathsf{Far}_{k,L_{\rm poly}}\}}
L_k\frac{s_2}{s'}|\mathfrak d_k|
\int\Theta_k^{\rm poly}\,d\Pi_{k,{\rm poly}}^{\rm out}.}
\tag{PGN19}
\]
The \(\zeta\) is the critical finite vacuum parity-cylinder probability. The generating and target sums use all four original Gaussian coefficients and the same legal prefixes. Zero-disagreement bridges have zero contribution; an unanswered separating query is excluded, without evaluating a fictitious nonbridge determinant. The new radius has not canceled \(s_2/s'\), changed the actual second source, or supplied an upper bound for this long-arm mean.

## 6. The original conditional positive lower comparison survives

Retain precisely the original PQ/GN16 hypotheses and notation:
\[
n_A=N_1^\nu(C\cap A),\qquad
\ell_R=E_P(1-\kappa_\tau)\le\delta_R,\qquad
d_A=P(A\cap E_{\rm sep})\le\ell_R,\qquad
\psi(u)=u-\log(1+u).
\]
Here \(C\) is the original CR crossing event; it is not the queried genealogy \(\mathcal C_k\). With the same \(1<p<2\), \(r=1-1/p\) and original \(B_p\), the existing unlocalized bounded-response comparison and PGN13 give
\[
\begin{aligned}
\mathcal I_R^{\rm poly}\ge{}&
\psi\!\left([(1-\Lambda_R^{-1})n_A-\ell_R]_+\right)
-\mathfrak D_A(\mathcal E_R^c)\\
&-B_p\left[n_A/\Lambda_R+\ell_R/(1-\rho)+d_A\right]^r
-\varepsilon_R^{\rm poly}.
\end{aligned}
\tag{PGN20}
\]
This replaces only the neighbourhood error. The earlier initial-moment, discard and common-survival inputs retain their actual assumptions. In particular, under the old PQ23 family and eventual \(n_A\ge n_0>0\),
\[
\liminf_{\delta_R\to0}\mathcal I_R^{\rm poly}
\ge n_0-\log(1+n_0)>0.
\tag{PGN21}
\]
No lower bound for every \(n_A\) or every scale is asserted. The new no-IP-H neighbourhood upper estimate does not make the whole lower theorem unconditional.

## 7. Extend QP's exact resummation without changing its frozen wording

This is a new-radius application of the frozen QP proof; the P47 manuscript remains byte-identical. In \(\Pi_{k,{\rm poly}}^{\rm out}\) let \(\mathfrak B_{\rm poly}\) be the event that an exterior positive-union component touches both balls. Set
\[
r_{0,k}^{\rm poly}
=\Pi_{k,{\rm poly}}^{\rm out}(\mathfrak B_{\rm poly}^c),\qquad
J_{0,R}^{\rm poly}
=E_P\sum_kh_k\mathbf1_{\mathsf{Far}_{k,L_{\rm poly}}}r_{0,k}^{\rm poly},
\tag{PGN22}
\]
and set the score to zero off its supported selected region before any division. Absence of an exterior component touching both balls precludes every internal connection, so
\[
0\le r_{0,k}^{\rm poly}\le\chi_k,\qquad
0\le J_{0,R}^{\rm poly}\le\mathcal I_R^{\rm poly}.
\tag{PGN23}
\]
This gives no positive lower bound for \(J_{0,R}^{\rm poly}\), and no comparison to its old-radius value is assumed.

Here are all radius-dependent points in QP's proof.

| Frozen QP step | What it requires | Verification at \(L_{\rm poly}\) |
|---|---|---|
| QP5–10 | Two separated intact balls; a supported predictable test probability \(r_0\) | PGN10 and PGN15–18 define that same normalized test with its new exterior partition; \(r_0^{\rm poly}\) depends only on the actual prefix and marks. |
| QP11–13 | \(0\le\mathbf1_{\rm Far}r_0\le1\), retaining \(L/R\) and the original mean | PGN23 gives the bound; OC11 applies only to this whole predictable score. SG's no-hit ordinary-loss payment is unchanged. |
| QP14 | Distinct counted \(u,v,x,y\), actual source feasibility, and a total-current integrand | The query endpoint \(u\) is in \(\mathcal C_k\), \(v\) is adjacent to it, and Far excludes both target coincidences. Source feasibility and allocation do not otherwise involve the radius. |
| QP15–16 | Full Gaussian summability and \(0\le c_k\le1/s\) at each fixed prefix | Replace only Far and \(r_0\) in \(c_k\); \(L\le R_k=s'/(G_0s)\) gives the identical bound. Both ordered coefficients remain. |
| QP critical passage | Fixed finite deleted prefix and finite balls before the full mark sum | For each fixed real \(R\), \(L_{\rm poly}(R)\) is finite. The same fixed-source complete-root TV proof applies; no uniform radius passage is used. |

For an explicit statement put \(D=H_k\setminus e_k\), \(e_k=\{u,v\}\), and
\[
c_k^{\rm poly}(x,y)
=\mathbf1_{\{k<\nu,\mathcal E_{R,k},\mathsf{Far}_{k,L_{\rm poly}}\}}
\frac{G_0(x,y)L_k(x,y)r_{0,k}^{\rm poly}(x,y)}{s'(x,y)}.
\tag{PGN24}
\]
As in QP, let
\[
F_{D,w}(q)=\sum_z w_zG_D(q,z),\qquad
\mathbb Q^w_{D,q}(dz,dn)
=\frac{w_zG_D(q,z)}{F_{D,w}(q)}P_D^{q\triangle z}(dn).
\]
This is one single sourced current per rooted mixture. Zero pair correlations have zero weight. Draw the two mixtures independently at \(u,v\), let \(U=K_u\cup K_v\) be their complete total-support root components, and write
\[
\mathcal H_{D,S}
=\mathbf1_{\{u\not\leftrightarrow v\}}
\mathbf1_{\{|S\cap U|\ge2\}}
g_{D\setminus U}(S\setminus U)^2,
\]
with zero exterior correlation for an odd or infeasible source. The exact new-radius counterpart of QP12/16 is
\[
\boxed{\begin{aligned}
J_{0,R}^{\rm poly}&\le\ell_R+\mathcal X_R^{\rm poly},\\
\mathcal X_R^{\rm poly}
={1\over V_R^2}\sum_{k,\beta_k}
&w_aw_b\,t^{n_k+1}\zeta_{F_k+e_k}^{\,2}s_2
F_{D,w}(u)F_{D,w}(v)\\
&\times E_{\mathbb Q^w_{D,u}\otimes\mathbb Q^w_{D,v}}
\!\left[\mathcal H_{D,S}
\{c_k^{\rm poly}(X_1,X_2)+c_k^{\rm poly}(X_2,X_1)\}\right].
\end{aligned}}
\tag{PGN25}
\]
The prefix sum is the original nonbridge sum and is nonnegative, possibly infinite. At each fixed prefix its complete target sum is finite by \(c_k^{\rm poly}\le1/s\); Tonelli gives the full positive sum. The auxiliary four-source normalizer cancels exactly as in QP14, while the original shifted-source factor, actual \(s_2\), \(G_0Lr_0^{\rm poly}\) and \(g_{\rm out}^2\) remain. This identity does not pay \(\mathcal X_R^{\rm poly}\) or identify its two-current mixture with independent pair-plus-vacuum IICs.

## 8. Limits, attribution and the remaining problem

All new estimates are evaluated in the already constructed original critical law with the entire Gaussian at each fixed real \(R\). PGN8 is a full-space critical spin input. The auxiliary conditional-current statements use fixed sources and fixed finite geometry before outer exhaustion; then the full summable mark law is restored with the same kernels. Only afterwards is \(\delta_R\to0\) considered. Original strict CR/FD thresholds are never passed through a new weak-limit argument or recomputed from truncated weights.

Physical repetitions remain in the original law. If \(a=b\), the original nominal trace is empty, although \(K\) remains its genuine marked current component. The original low-\(G_0\) test excludes \(x=y\) from the selected part, and Far accounts for target/genealogy coincidences. Empty first residual source gives \(\chi=0\) without making a second-colour-driven query automatically costless.

Root supplied the polynomial-radius choice, the exponent calculation and the application of the classical full-space lower bound. This author checked the constants and strict separation, reconstructed the actual-h bound and intact incident layers, retained the full exterior/current-source coefficient, and verified each new-radius QP step. CGN's first author p42_signed_bridge owns its fresh CD audit and cap-to-full-current application. These are author contributions, not independent review votes.

Bounded read-only navigation retrieved every peer entry for the declared keyword check and every available small work tree at the exact remote pin in the ledger; one peer has no work directory. This was not a complete semantic read of all entries. The nearest filename matches were read in declared selected ranges and concern other source laws or other uses of polynomial weights. TH/GN and PI remain credited for their existing mechanisms; no whole-literature priority claim is made. The classical lower-bound input was personally checked in the specified Duminil-Copin–Panis version; the original Simon/Lieb papers and that article's complete proof chain were not newly read.

The remaining original mean is PGN19, now supported on polynomially large intact target balls. Its true exterior distribution and \(s_2/s'\) weight have not been controlled by a vanishing upper bound. PGN25 preserves the same source-sensitive obstruction after the exact query-root resummation. This batch does not establish original TV/KL payment, positive odd terminal capture, a fixed-power field, all mixed moments, OS reconstruction or conformal covariance.

Only this new scratch proof and ledger are written. Frozen CGN, QP, GN and peer objects are unchanged. No numerical Ising experiment, fitting, symbolic test or formal proof assistant is used. This is a complete author candidate requiring a new whole-target nonauthor review, separate from the P47 reviews and any inherited source reviews.
