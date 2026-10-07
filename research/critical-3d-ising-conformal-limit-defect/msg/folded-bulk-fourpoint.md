# Folded bulk four-point identity and field-comparison obstruction

Date: 2026-10-08. The unit's complete [entry](../ENTRY.md), [problem](../input/problem.md), [input description](../input/README.md), [bulk bridge](../work/bulk-bridge.md), and [spatial allocation proof](../work/replica-localization.md) were read for this investigation. The conclusion is an exact obstruction to two proposed uses of the allocation proof. No normalized nonzero critical bulk fourth cumulant is proved.

The fold preserves the normalization and permits four smooth separated legs. Its mixed-color deficit measures a **difference** between same-side and reflected bulk cumulants. In the reflected rectangle it has the wrong sign for the proposed lower bound on the negative cumulant. Moreover, replacing the positive bulk rung field by a signed planar-defect field does not order either an individual mixed deficit or the complete product-bound gap: explicit finite paths below give both directions.

## Fold and normalization

In a finite free box symmetric about a bond reflection plane, label the identical half-graphs by \(H=(W,E_H)\). The folded law is

\[
 d\mu_h(\sigma,\tau)\propto
 \exp\!\left\{\sum_{ab\in E_H}J_{ab}(\sigma_a\sigma_b+\tau_a\tau_b)
 +\sum_a h_a\sigma_a\tau_a\right\},
 \qquad J_{ab}\ge0.
 \tag{1}
\]

For the critical cubic bulk, \(J_{ab}=\beta_c\), \(h_a=\beta_c\) on the sites incident to the plane, and \(h_a=0\) elsewhere. A planar twist reverses selected nonzero \(h_a\)'s. These are spatial layers, not independent replicas of the full bulk.

Set \(s=(\sigma+\tau)/2\), \(d=(\sigma-\tau)/2\), \(A=\{a:s_a\ne0\}\). Conditional on \(A\), the nonzero colors are independent zero-field ferromagnets at couplings \(2J\). Their exact allocation probability is

\[
 \nu_h(A)=\frac{Z_{H[A],2J}Z_{H[A^c],2J}e^{2\sum_{a\in A}h_a}}
 {\sum_DZ_{H[D],2J}Z_{H[D^c],2J}e^{2\sum_{a\in D}h_a}}.
 \tag{2}
\]

The denominator is retained throughout. Allocation FKG and conditional-correlation monotonicity are the proved inputs from [replica-localization](../work/replica-localization.md).

For a nonnegative deterministic weight \(f\), put

\[
 X_f=\sum_a f_a\sigma_a,\quad X'_f=\sum_a f_a\tau_a,\quad
 S_f=(X_f+X'_f)/2,\quad D_f=(X_f-X'_f)/2.
 \tag{3}
\]

Every prescribed field normalization can be included in \(f_a\), including \(c a^{3-\Delta_\sigma}\). Sampling two nonnegative compact smooth functions in disjoint regions at positive distance from the plane gives four separated physical legs \(f,g,\vartheta f,\vartheta g\). All identities below hold at each mesh before any limit; they do not assume the unknown exponent or change the normalization to make a term survive.

Conditional color flips imply \(E(S_fD_g)=0\). Write

\[
 S_{fg}=E(S_fS_g),\quad T_{fg}=E(D_fD_g),\quad
 L_{fg}=S_{fg}+T_{fg},\quad R_{fg}=S_{fg}-T_{fg}.
 \tag{4}
\]

Here \(L_{fg}=E(X_fX_g)\), \(R_{fg}=E(X_fX'_g)\). The increasing and decreasing conditional color correlations give, for nonnegative tests,

\[
 \delta(f,g;u,v):=-\operatorname{Cov}(S_fS_g,D_uD_v)\ge0.
 \tag{5}
\]

This uses allocation FKG, conditional independence, and no sign restriction on \(h\).

## Reflected rectangle

Let \(X=X_f,Y=X_g,X'=X'_f,Y'=X'_g\), and define

\[
 \begin{aligned}
 K_s&=\kappa(S_f,S_f,S_g,S_g),&
 K_d&=\kappa(D_f,D_f,D_g,D_g),\\
 U&=\operatorname{Cov}(S_f^2,D_g^2),&
 V&=\operatorname{Cov}(D_f^2,S_g^2),\\
 W&=\operatorname{Cov}(S_fS_g,D_fD_g).
 \end{aligned}
\]

Then \(U,V,W\le0\), while exact expansion gives

\[
 \boxed{\begin{aligned}
 \kappa(X,Y,X',Y')&=K_s+K_d-U-V,\\
 \kappa(X,X,Y',Y')&=K_s+K_d+U+V-4W,\\
 \kappa(X,X,Y,Y)&=K_s+K_d+U+V+4W.
 \end{aligned}}
 \tag{6}
\]

For example, \(XYX'Y'=(S_f^2-D_f^2)(S_g^2-D_g^2)\); subtracting its three pairings proves the first identity. The mixed deficits \(-U,-V\) contribute **positively** to the target cumulant and reduce its negative deficit.

The same-color cumulants do not automatically inherit their conditional ferromagnetic signs. Put

\[
 a_f(A)=E(S_f^2\mid A),\quad b_f(A)=E(D_f^2\mid A),\quad
 p(A)=E(S_fS_g\mid A),\quad q(A)=E(D_fD_g\mid A).
\]

Let \(k_s(A),k_d(A)\) denote the corresponding conditional color cumulants. Conditioning the fourth moments and subtracting pairings yields

\[
 \boxed{\quad
 \kappa(X,Y,X',Y')
 =E[k_s+k_d]
 +\operatorname{Cov}_{\nu_h}(a_f-b_f,a_g-b_g)
 +2\operatorname{Var}_{\nu_h}(p)
 +2\operatorname{Var}_{\nu_h}(q).
 \quad}
 \tag{7}
\]

Conditional Lebowitz gives \(k_s,k_d\le0\); each \(a_f-b_f\) is increasing, so every allocation correction is nonnegative. The resulting bound is

\[
 -\kappa(X,Y,X',Y')\le E[-k_s-k_d].
 \tag{8}
\]

In the homogeneous ferromagnet, bulk Lebowitz additionally gives the lower bound zero. A positive scale-uniform lower bound requires control of the cancellation in (7).

## Product gap with four distinct tests

Define

\[
 B_{fg}=\frac{X_fX_g-X'_fX'_g}{2}=S_fD_g+D_fS_g
\]

and

\[
 \begin{aligned}
 \mathcal W_{fg;uv}
 &=S_{fu}T_{gv}+T_{fu}S_{gv}+S_{fv}T_{gu}+T_{fv}S_{gu},\\
 \Delta_{fg;uv}&=\mathcal W_{fg;uv}-E(B_{fg}B_{uv})\ge0.
 \end{aligned}
 \tag{9}
\]

The gap is the sum of four quantities of the form (5), so the inequality follows directly from cross-color FKG. Layer exchange gives

\[
 E(B_{fg}B_{uv})
 =\tfrac12\{E(X_fX_gX_uX_v)-E(X_fX_gX'_uX'_v)\}.
\]

The common \(L_{fg}L_{uv}\) pairing cancels, and
\(L_{fu}L_{gv}-R_{fu}R_{gv}=2(S_{fu}T_{gv}+T_{fu}S_{gv})\). Consequently,

\[
 \boxed{\quad
 \kappa(X_f,X_g,X'_u,X'_v)
 =\kappa(X_f,X_g,X_u,X_v)+2\Delta_{fg;uv}.
 \quad}
 \tag{10}
\]

All four tests on the right may have mutually disjoint smooth macroscopic supports in one half-space. There is no microscopic fusion in this identity. In the homogeneous ferromagnet, it gives the correctly directed inequalities

\[
 \begin{gathered}
 0\le-\kappa(X_f,X_g,X'_u,X'_v)
 \le-\kappa(X_f,X_g,X_u,X_v),\\
 -\kappa(X_f,X_g,X_u,X_v)\ge2\Delta_{fg;uv}.
 \end{gathered}
 \tag{11}
\]

The second line is a legitimate same-side bulk bridge if an independent quantitative lower bound on \(\Delta\) is obtained. None follows from the sign in (9). For the reflected rectangle,

\[
 -\kappa(X,Y,X',Y')=-\kappa(X,X,Y,Y)-2\Delta_{fg;fg},
 \qquad \Delta_{fg;fg}=-U-V-2W.
 \tag{12}
\]

For extended \(f,g\), \(B_{fg}\) is a bilinear observable of smooth bulk fields, not an elementary local line deformation. The planar normal-response theorem controls a local-bond specialization and an upper bound; it supplies no lower bound for the smooth \(\Delta\).

## Strict allocation gap and exact cancellation

Set all \(h_a=0\). The two original layers are independent identical Ising fields. For \(K=\kappa(X_f,X_f,X_g,X_g)\) in one layer, multilinearity and independence give

\[
 K_s=K_d=U=V=W=K/8,\qquad
 \kappa(X,Y,X',Y')=0,\qquad \Delta_{fg;fg}=-K/2.
 \tag{13}
\]

On a connected finite positive-coupling graph, \(K<0\) for nonzero nonnegative \(f,g\). Every expanded term is nonpositive by Lebowitz, and positive coefficients \(f_i,g_j\) give the strictly negative term
\(-2f_i^2g_j^2E(\sigma_i\sigma_j)^2\). The two supports may be disjoint smooth sampled regions. Strict allocation negativity and separated reflected legs thus coexist with exact cancellation, with arbitrary common normalization.

For a two-site half-graph with edge \(J>0\), equal positive rungs \(h>0\), \(f=\delta_1,g=\delta_2\), write \(t=\tanh J,u=\tanh h\). The four-cycle expansion gives

\[
 \kappa(\sigma_1,\sigma_2,\tau_1,\tau_2)
 =-\frac{8t^2u^2}{(1+t^2u^2)^2},\qquad
 -U=-V=\frac{t^2(1-u^2)^2}{4(1+t^2u^2)^2}.
 \tag{14}
\]

As \(h\downarrow0\), the reflected cumulant vanishes while both mixed deficits remain positive. These calibrations exclude a deduction from allocation negativity alone. They do not disprove a lower bound using the actual fixed \(\beta_c\) rungs and critical three-dimensional geometry.

## Signed field comparison

Let \(h^+\) be the positive bulk rung field and \(h^\Sigma\le h^+\) the signed field from a planar patch. The exactly normalized allocation laws satisfy \(\nu_{h^\Sigma}\preceq\nu_{h^+}\). Therefore

\[
 S_{fg}^\Sigma\le S_{fg}^+,\qquad T_{fg}^\Sigma\ge T_{fg}^+.
 \tag{15}
\]

The two factors move in opposite directions. For \(F_{fg}=E(S_fS_g\mid A)\), \(G_{uv}=E(D_uD_v\mid A)\), exact differentiation gives

\[
 \partial_{h_z}\delta(f,g;u,v)
 =-2\kappa_{\nu_h}(F_{fg},G_{uv},\mathbf1_{z\in A}).
 \tag{16}
\]

Association does not sign this third cumulant. The following exact finite examples also rule out either universal direction for the individual deficit or the total gap.

### Individual deficit

Let \(H\) be the path \(0-1-2-3\), with \(J=h=\operatorname{arctanh}(1/5)\), \(h_i=\epsilon_i h\), \(I_i=\mathbf1_{i\in A}\). Every induced subgraph is a forest, so

\[
 \nu_\epsilon(I)\propto
 c^{\#\{i:I_i=I_{i+1}\}}r^{\sum_i\epsilon_iI_i},\qquad
 c=\frac{13}{12},\quad r=\frac32,\quad p=\tanh(2J)=\frac5{13}.
 \tag{17}
\]

For four distinct half-sites,

\[
 F=E(s_0s_2\mid A)=p^2I_0I_1I_2,\quad
 G=E(d_1d_3\mid A)=p^2(1-I_1)(1-I_2)(1-I_3).
\]

Since \(FG=0\), the normalized mixed deficit is

\[
 \delta_\epsilon=-\operatorname{Cov}(s_0s_2,d_1d_3)
 =p^4\nu_\epsilon(I_0=I_1=I_2=1)
       \nu_\epsilon(I_1=I_2=I_3=0).
 \tag{18}
\]

The sixteen weights give

| Rung sign | Exact \(\delta_\epsilon\) | Direction from bulk |
| --- | --- | --- |
| \(++++\) | \(843696/2407766761\) | Bulk value |
| \(-+++\) | \(1764/7382089\) | Strictly smaller |
| \(+++-\) | \(3844/7382089\) | Strictly larger |

For reproduction, set \(w_\epsilon(I)=c^{\#\mathrm{same}}r^{\epsilon\cdot I}\) and divide each event sum by \(\sum_Iw_\epsilon(I)\). In the bulk case the partition sum is \(1226725/27648\), and the two event probabilities are \(287469/1226725\), \(83824/1226725\). Equivalently, the two conditional-moment means \(EF,EG\) are

\[
 \begin{array}{c|cc}
 \epsilon & EF & EG\\ \hline
 ++++ &1701/49069&496/49069\\
 -+++ &63/2717&28/2717\\
 +++- &93/2717&124/8151.
 \end{array}
\]

Their products give the table. This ordering is asserted only at the specified \(J=h\); it need not persist at arbitrarily low temperatures.

### Total product gap

An individual deficit need not control the direction of their sum. For the four-site example with \(B_{01}B_{23}\), the total \(\Delta\) actually increases under either endpoint flip. A separate five-site path proves failure of ordering for the full gap.

Take \(H=0-1-2-3-4\), the same \(J=h=\operatorname{arctanh}(1/5)\), and \(B_{01}B_{24}\). The four insertion sites \(0,1,2,4\) are distinct. For \(i<j\), define the explicit conditional correlations

\[
 F_{ij}(I)=p^{j-i}\prod_{\ell=i}^jI_\ell,\qquad
 G_{ij}(I)=p^{j-i}\prod_{\ell=i}^j(1-I_\ell).
\]

In this geometry every crossing \(F G\) in the following formula vanishes pointwise:

\[
 \begin{aligned}
 \Delta_{01;24}={}&
 (EF_{02})(EG_{14})+(EF_{04})(EG_{12})\\
 &+(EF_{12})(EG_{04})+(EF_{14})(EG_{02}).
 \end{aligned}
 \tag{19}
\]

Using the thirty-two normalized weights from (17), now on five sites, gives

| Rung sign | Exact \(\Delta_{01;24}\) | Direction from bulk |
| --- | --- | --- |
| \(+++++\) | \(113892480/377466470689\) | Bulk value |
| \(-++++\) | \(351520/1157292361\) | Strictly larger |
| \(++++-\) | \(324480/1157292361\) | Strictly smaller |

These fractions, and their strict ordering, involve no floating-point inference. In particular,

\[
 \Delta_{-++++}-\Delta_{+++++}
 =\frac{880116697252000}{436839063062010106729}>0,\qquad
 \Delta_{+++++}-\Delta_{++++-}
 =\frac{9326576670178560}{436839063062010106729}>0.
\]

Also \(E(B_{01}B_{24})=0\) exactly in these models, since every color source pairing requires incompatible interval occupancies; here the full gap equals its Wick product bound. The example is a nearest-neighbor ladder, equivalently a thickness-two free box. Each sign change is a single crossing-bond flip represented by a planar plaquette patch.

The temperature is an explicit auxiliary value, not the actual three-dimensional critical temperature. These examples refute a general comparison based only on identical ferromagnetic halves, modular signed rung fields, and FKG. They do not rule out a comparison that uses additional critical three-dimensional information. In particular a positive defect gap cannot be transferred into a positive homogeneous gap through either of the proposed monotonicity directions.

## Review and scope

The independent agent folded_identity_audit checked (6)–(14), including the conditional-cumulance remainder and the four-distinct-test identity (10). Its separate exact-rational calculation confirmed the individual-deficit table and its qualifications. For the five-site total-gap table it independently summed both the thirty-two allocation states and all 1,024 configurations of the original two-layer spin model, obtaining the stated fractions and exact signed differences. It also confirmed the structural zero of \(E(B_{01}B_{24})\). No previous numerical verification was rerun; only the new finite allocation comparison was computed.

The neighboring [reflection-deficit note](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/reflection-deficit.md) was consulted read-only to avoid repeating its boundary-conditioned identity and failed positive-semidefinite fourth-cumulant kernel. No result from that unit is needed here. The present obstruction concerns spatial color allocation and its modular-field comparison.
