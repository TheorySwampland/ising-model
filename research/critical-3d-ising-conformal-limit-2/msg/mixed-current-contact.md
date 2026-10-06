# Mixed-current contact

Date: 2026-10-06. Workspace baseline: 2adfbb9e3cd896cfa0c790180171e471ab2e9813. This note identifies the exact spin law obtained by signing components of a mixed-domain sourceless double current. It gives a cubic contact estimate, an exponential tail bound, and a logarithmic lower bound for contact with a prescribed set. Applied to the actual conditional exterior experiment in [native decoration and capacity](native-decoration-capacity.md), these estimates supplement its equation (14). The deleted-domain two-point function remains essential. The mixed-domain triangle inequality and a positive critical native-meeting estimate are not proved.

## Finite experiment

Let \(H\) be a finite free zero-field ferromagnetic graph with finite nonnegative edge couplings, and let \(D\subseteq H\) be an induced subgraph with inherited couplings. Write

\[
 G_U(A)=\left\langle\prod_{x\in A}\sigma_x\right\rangle_{U,0},
 \qquad G_U(x,y)=G_U(x\triangle y).
\]

Source labels are reduced by symmetric difference, so repeated labels cancel; \(G_U(x,x)=1\). Let

\[
 n_D\sim\mathbb P_D^\varnothing,\qquad
 m_H\sim\mathbb P_H^\varnothing
\]

be independent full currents. All components below are components of the positive support of

\[
 (n_D+m_H)|_D.
 \tag{1}
\]

Thus every defining path stays inside \(D\), even though \(m_H\) also has edges outside \(D\). Isolated vertices of \(D\) are components. Fix \(u\in D\), let \(K_u\) be its component, and take deterministic \(h_x\ge0\), \(x\in D\). Define

\[
 Z=\sum_{x\in D}h_x1_{\{x\in K_u\}},
 \qquad d_x=G_D(u,x),\qquad b_x=G_H(u,x),
\]

\[
 \begin{aligned}
 A&=\sum_xh_xd_xb_x,&
 B&=\sum_{x,y}h_xh_yG_D(x,y)G_H(x,y),\\
 A_H&=\sum_xh_xb_x^2,&
 B_H&=\sum_{x,y}h_xh_yG_H(x,y)^2.
 \end{aligned}
 \tag{2}
\]

GKS gives \(0\le A\le A_H\) and \(0\le B\le B_H\). For \(h\ne0\), both \(B\) and \(B_H\) are positive because their diagonals are \(\sum_xh_x^2\).

## Exact component-sign law

Assign independent fair signs to all components in (1), and let \(q_x\) be the sign of the component containing \(x\). For every \(L\subseteq D\),

\[
 \boxed{
 \mathbb E\prod_{x\in L}q_x
 =G_D(L)G_H(L).
 }
 \tag{3}
\]

Consequently the entire sign field has the law

\[
 (q_x)_{x\in D}\ \overset{\rm law}=
 (\sigma_x\tau_x)_{x\in D},
 \tag{4}
\]

where \(\sigma\) is a zero-field Ising spin field on \(D\), \(\tau\) is an independent zero-field Ising spin field on \(H\), and only the restriction of \(\tau\) to \(D\) is used.

**Proof.** Conditional on the currents, the sign moment in (3) is the indicator \(\mathcal F_L\) that every component in (1) contains an even number of vertices of \(L\). Common-domain switching gives the unnormalized identity

\[
 \sum_{\substack{\partial n_D=\varnothing\\
                  \partial m_H=\varnothing}}
 w_D(n_D)w_H(m_H)1_{\mathcal F_L}
 =
 Z_{\rm cur}^{L}(D)Z_{\rm cur}^{L}(H).
 \tag{5}
\]

In a fixed total-current link configuration, changing both color boundaries by \(L\) is feasible precisely on \(\mathcal F_L\). The source transfer uses only links in \(D\); all links outside \(D\) remain in the \(H\)-current color. Conversely, a \(D\)-current with boundary \(L\) makes \(\mathcal F_L\) automatic, since each of its connected components has an even number of sources. This proves (5), including odd \(L\), where both sides vanish. Dividing by the two sourceless partition functions proves (3). These are all Fourier moments of a finite sign field, so they identify its law as (4).

The argument makes no claim that a component in (1) is a component of the full union on \(H\). Connections of \(m_H\) through \(H\setminus D\) are permitted and are kept in the switching count. Repeated labels reduce by symmetric difference, and isolated vertices or zero couplings cause no exception. Taking \(L=\{u,x\}\), with this repetition convention, recovers

\[
 \mathbb P(x\in K_u)=G_D(u,x)G_H(u,x),
 \qquad \mathbb EZ=A.
 \tag{6}
\]

## Mixed cubic estimate

Put \(X=\sum_xh_xq_x\), and define

\[
 C=
 \sum_{x,y,z}h_xh_yh_z\,
 G_D(u,x)G_D(y,z)
 G_H(u,y)G_H(x,z).
 \tag{7}
\]

Then

\[
 \boxed{
 \mathbb EZ^3\le3AB+6C\le9A_HB_H,
 \qquad
 \mathbb EZ^2\le
 \sqrt{A(3AB+6C)}
 \le3\sqrt{AA_HB_H}.
 }
 \tag{8}
\]

**Proof.** For each component \(K\), set \(z_K=\sum_{x\in K}h_x\). Conditional expectation over its independent signs gives

\[
 \mathbb E_{\rm sign}[q_uX^3]
 =Z^3+3Z\sum_{K\ne K_u}z_K^2
 \ge Z^3.
 \tag{9}
\]

By (3),

\[
 \mathbb E[q_uX^3]
 =\sum_{x,y,z}h_xh_yh_z
   G_D(u\triangle x\triangle y\triangle z)
   G_H(u\triangle x\triangle y\triangle z).
 \tag{10}
\]

Apply the ferromagnetic Wick upper bound separately to the four-spin moment in each domain. Among the resulting nine products, the three products with the same pairing in both domains sum to \(3AB\). The six products with different pairings sum to \(6C\), by relabeling \(x,y,z\). This proves the first inequality in (8). The Wick bound is valid with repeated labels; it follows from the same pairing recursion used for the unmarked moment bound in [Wick Hessian control](wick-hessian-control.md).

To obtain the simpler full-domain bound, replace each \(G_D\) factor in the nine terms by its \(G_H\) upper bound. Every diagonal pairing term sums to \(A_HB_H\). Every off-diagonal pairing term has the form

\[
 \sum_z h_z
 \left(\sum_xh_xG_H(u,x)G_H(x,z)\right)^2
 \le
 A_H\sum_{x,z}h_xh_zG_H(x,z)^2
 =A_HB_H,
 \tag{11}
\]

by weighted Cauchy–Schwarz. Finally,
\(\mathbb EZ^2\le(\mathbb EZ\,\mathbb EZ^3)^{1/2}\).

For comparison, the original pair-connectivity estimate gives

\[
 \mathbb EZ^2\le B,
 \tag{12}
\]

because \(x,y\in K_u\) implies \(x\leftrightarrow y\) inside \(D\), whose probability is \(G_D(x,y)G_H(x,y)\). Equations (8) and (12) are alternative upper bounds; neither is asserted to dominate the other for every \(h\).

## Exponential estimate

Let \(D_h\) be the diagonal matrix with entries \(h_x\), and define positive semidefinite matrices

\[
 M_D=D_h^{1/2}G_DD_h^{1/2},
 \qquad
 M_H=D_h^{1/2}(G_H|_{D\times D})D_h^{1/2}.
\]

Their product need not be symmetric, but its nonzero eigenvalues are those of the positive semidefinite matrix \(M_D^{1/2}M_HM_D^{1/2}\), and
\(\operatorname{Tr}(M_DM_H)=B\). For \(t\ge0\) with \(t^2B<1\),

\[
 \boxed{
 \mathbb E e^{tX}
 \le \det(I-t^2M_DM_H)^{-1/2}
 \le(1-t^2B)^{-1/2},
 \qquad
 \mathbb E e^{tZ}\le\frac{2}{\sqrt{1-t^2B}}.
 }
 \tag{13}
\]

To prove the first bound, take independent centered Gaussian vectors \(g_D,g_H\) with covariances \(G_D\) and \(G_H|_{D\times D}\). The even moments of \(X\), using (4), are bounded coefficientwise by those of the bilinear Gaussian variable

\[
 \sum_xh_xg_{D,x}g_{H,x}.
\]

Indeed, each replica spin moment is bounded by its Gaussian Wick moment, and every coefficient is nonnegative. Odd moments of both variables vanish by spin-flip or Gaussian symmetry. The Gaussian bilinear moment-generating function is the determinant in (13). If its eigenvalues are \(\lambda_i\ge0\), then
\(\prod_i(1-t^2\lambda_i)\ge1-t^2\sum_i\lambda_i=1-t^2B\).

For the rooted component mass, conditioning on all components gives

\[
 \mathbb E_{\rm sign}e^{tX}
 =\prod_K\cosh(tz_K)\ge\cosh(tZ)\ge\tfrac12e^{tZ},
\]

which proves the remaining assertion. No assertion about an Ising law in an external field is used.

### Rooted moment and contact bound

For every integer \(m\ge0\),

\[
 \mathbb EZ^{2m+1}
 \le ((2m+1)!!)^2 A_HB_H^m.
 \tag{14}
\]

The conditional expansion of \(q_uX^{2m+1}\) has nonnegative terms and contains \(Z^{2m+1}\). Apply the Wick upper bound to its \(2m+2\) spin labels in each replica, and replace the \(D\)-correlations by \(H\)-correlations. There are \(((2m+1)!!)^2\) pairs of pairings. For each pair, weighted Cauchy–Schwarz bounds its contracted product by \(A_HB_H^m\): the squared contribution of either single pairing factors into one root pair, contributing \(A_H\), and \(m\) query pairs, each contributing \(B_H\). This proof also includes repeated physical vertices.

Summing the nonnegative coefficient bounds gives, for \(t^2B_H<1\),

\[
 \mathbb E\sinh(tZ)
 \le\frac{tA_H}{(1-t^2B_H)^{3/2}},
 \qquad
 \mathbb E[Z\cosh(tZ)]
 \le
 \frac{A_H(1+2t^2B_H)}{(1-t^2B_H)^{5/2}}.
 \tag{15}
\]

The second bound follows by differentiating the coefficientwise moment majorant, not by differentiating an arbitrary pointwise inequality.

If \(A>0\), write \(b=\sqrt{B_H}>0\) and \(k=A_H/A\ge1\). At \(t=1/(2b)\), the second bound in (15) is less than \(4A_H\). For

\[
 R=2b\log(16k),
\]

it follows that

\[
 \begin{aligned}
 \mathbb E[Z1_{\{Z>R\}}]
 &\le \frac{\mathbb E[Z\cosh(Z/(2b))]}{\cosh(R/(2b))}\\
 &\le8A_He^{-R/(2b)}
 =A/2.
 \end{aligned}
\]

Since \(A=\mathbb EZ\le R\,\mathbb P(Z>0)+\mathbb E[Z1_{\{Z>R\}}]\), this proves

\[
 \boxed{
 \mathbb P(K_u\cap\{h>0\}\ne\varnothing)
 =\mathbb P(Z>0)
 \ge
 \frac{A}
 {4\sqrt{B_H}\log(16A_H/A)}.
 }
 \tag{16}
\]

If \(A=0\), the asserted lower bound is defined to be zero. In particular, the logarithm is never evaluated at \(0/0\). If \(h=0\), then \(X=Z=A=B=A_H=B_H=0\); (13) is read directly and the contact bound is trivial.

## Actual native attachment

Use the original sourced-current experiment and its complete native record \(r=(a,b,S,\xi)\) from [native decoration and capacity](native-decoration-capacity.md), equations (1)–(2). Here \(S\) is the vertex set of the native odd-edge component, \(D=H\setminus S\), and \(\mathcal A\) is the marked positive-support component after adding the independent full-graph sourceless current.

Conditional on this record, the exterior is exactly the pair \(n_D,m_H\) used above. Each first-current crossing edge from \(D\) to \(S\) has an independent even Poisson count. For uniform coupling \(\beta>0\), its positive-support probability is

\[
 p_0=1-\operatorname{sech}\beta.
\]

These crossing counts are independent of the restricted exterior components. The already fixed connected odd graph \(\xi\) joins every vertex of \(S\). This factorization remains valid for repeated source marks and singleton native components.

Let \(\Gamma=\{x\in D:x\sim S\}\). Choose one crossing edge at each \(x\in\Gamma\); these edges are distinct even if two outside vertices share an inside neighbor. Take \(h\ge0\) supported on \(\Gamma\), fixed given \(r\) and independent of the exterior samples. Let \(I_x\) be the independent Bernoulli-\(p_0\) indicators of the chosen crossing edges, and put

\[
 Y=\sum_xh_x1_{\{x\in K_u\}}I_x,
 \qquad
 d=\sum_xh_x^2G_D(u,x)G_H(u,x).
\]

For \(u\in D\), \(Y>0\) implies \(u\in\mathcal A\). Moreover,

\[
 \mathbb EY=p_0A,\qquad
 \mathbb EY^2=p_0(1-p_0)d+p_0^2\mathbb EZ^2.
 \tag{17}
\]

The original off-diagonal connectivity bound and the new cubic bound give, respectively,

\[
 \begin{aligned}
 R_0&=p_0d+p_0^2\left(B-\sum_xh_x^2\right),\\
 R_3&=p_0(1-p_0)d+p_0^2\sqrt{A(3AB+6C)},\\
 \mathbb EY^2&\le\min\{R_0,R_3\}.
 \end{aligned}
 \tag{18}
\]

The expression for \(R_0\) uses the exact diagonal probability \(G_D(u,x)G_H(u,x)\), and bounds each off-diagonal joint visit by \(G_D(x,y)G_H(x,y)\). In particular, \(R_0\le p_0B\), so this retains the earlier capacity estimate. The second-moment inequality proves the improved family of valid contact bounds

\[
 \boxed{
 \mathbb P(u\in\mathcal A\mid r)
 \ge
 \sup_{\substack{h\ge0\\\operatorname{supp}h\subseteq\Gamma}}
 \frac{p_0^2A^2}{\min\{R_0,R_3\}}.
 }
 \tag{19}
\]

For \(A>0\), both denominators in (18) are positive, because they bound a positive second moment. A zero numerator contributes zero, including the case \(h=0\).

There is also the distinct logarithmic bound

\[
 \boxed{
 \mathbb P(u\in\mathcal A\mid r)
 \ge
 p_0
 \sup_{\substack{h\ge0\\\operatorname{supp}h\subseteq\Gamma}}
 \frac{A}
 {4\sqrt{B_H}\log(16A_H/A)}.
 }
 \tag{20}
\]

Indeed, conditional on \(K_u\cap\{h>0\}\ne\varnothing\), a selected crossing edge at one deterministically chosen visited vertex is positive with probability \(p_0\). Equation (16) then applies. Use the same zero-numerator convention as before. For \(u\in S\), the attachment probability is one and no exterior formula is needed. With unequal crossing couplings, (17) can instead retain their individual Bernoulli probabilities; a common positive lower bound also yields the version of (20) with that lower bound in place of \(p_0\).

## Scope

Equations (19) and (20) are estimates for the actual conditional current law, with all paths defining \(K_u\) constrained to \(D\). They improve the available control of contact fluctuations. They do not compare \(G_D(u,x)\) from below with \(G_H(u,x)\), and they do not remove the loss \(A/A_H\) caused by deletion.

The desired pointwise mixed-domain triangle bound

\[
 \mathbb P(x,y\in K_u)
 \le2G_H(u,x)G_H(u,y)G_H(x,y)
\]

remains unproved. The common-domain switch alone does not justify applying same-domain source-subadditivity to a component restricted to \(D\): the \(H\)-current can connect through \(H\setminus D\). No such step is used here. The contact estimates also give no new positive critical native-meeting probability or Gaussian exclusion without a further estimate on the random deleted domain.

The finite sign identity, cubic estimate, and exponential estimates were co-derived and cross-checked by the native-geometry, quartic-transfer, and coordinator branches. The [fresh independent review](mixed-current-contact-review.md) reconstructs and passes equations (1)–(20), including the final logarithmic bound and exact Bernoulli diagonal. No simulation or finite enumeration is used as proof.

The later [native deleted-domain potential theorem](native-domain-potential.md), with [independent review](native-domain-potential-review.md), supplies a complementary lower estimate for the original-law boundary potential summed over roots. Under two-sided powers with \(1<p<3/2\) and a vanishing physical fourth defect, that sum has a localized quantile of order \(N^{3-p}\). It retains the actual deleted-domain kernel; it does not give the per-root or spatial control needed to turn this note's contact bounds into positive native meeting. Its endpoint conclusion has an additional rate condition.
