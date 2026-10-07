# Variance loss conditioned on a visited vertex

Date: 2026-10-07. For the actual complete sourced-plus-vacuum component, an exact exchange identity controls the mean variance loss conditioned on visiting a specified vertex. Its bounds are the native cubic endpoint defect profile and a quadratic function of that profile. A weighted visitation identity follows. In the prescribed critical state, spatial averaging bounds this profile by the original fourth defect throughout every fixed Gaussian source core, without a power-law hypothesis. These statements do not yet improve the relative-deletion horizon.

The finite exchangeability input is the accepted two-component law in [annealed deletion](annealed-defect-deletion.md#accepted-packing). The endpoint profile is the one in [the endpoint resolvent, §3](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/endpoint-resolvent-interface.md). The new deductions concern a visit-conditioned loss in the actual unweighted law, not a change to that law.

## Finite model and exchange

Let \(H\) be a finite free zero-field pair Ising ferromagnet with finite nonnegative couplings, and fix a nonzero nonnegative source \(w\). Set
\[
M=\sum_xw_x\sigma_x,\quad V=EM^2,\quad
D=-\kappa_4(M),\quad \delta=D/(2V^2),\quad
F_x=E[M\sigma_x],\quad U_x=-\kappa_4(M,M,M,\sigma_x).
\tag{1}
\]
The law \(Q\) chooses ordered marks \(a,b\) with weights \(w_aw_bG_H(a,b)/V\), draws independent currents with boundaries \(a\mathbin\triangle b\) and \(\varnothing\), and retains the complete positive-support component \(K\) of the marked \(a\). Repeated marks and every integer multiplicity are included. Put \(A=H\setminus K\), retaining the original couplings and source coefficients, and extend its covariance by zero outside \(A\). Write
\[
V_A=E_A M_{w|A}^2,\qquad
F_A(x)=\sum_yw_yG_A(x,y),\qquad
\ell=1-V_A/V.
\tag{2}
\]
At source extinction \(V_A=F_A(x)=0\). GKS gives \(0\le\ell\le1\) and \(0\le F_A(x)\le F_x\mathbf1_{\{x\notin K\}}\).

The usual one-visit and one-deletion identities are
\[
p_x:=Q(x\in K)=F_x^2/V,\qquad E_Q\ell=\delta,
\qquad E_QF_A(x)=F_x-\frac{U_x}{2V}.
\tag{3}
\]
The first is the source contraction of the singleton identity (18) in [current hit prediction](../../critical-3d-ising-conformal-limit/work/current-hit-prediction.md). The last follows by contracting
\(E_QG_A(x,y)=G_H(x,y)+\kappa_4(M,M,\sigma_x,\sigma_y)/(2V)\); equivalently it is the quadratic coefficient of the [replica field identity](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/replica-deletion-iteration.md), equation (8).

**Exchange identity.** For every vertex \(x\),
\[
\boxed{E_Q[\mathbf1_{\{x\in K\}}V_A]=E_Q[F_A(x)^2].}
\tag{4}
\]
To prove it, use the finite subprobability on two successive disjoint components
\[
\mu_2(K,L)=Q_H(K)\frac{V_A}{V}Q_A(L).
\tag{5}
\]
Its intrinsic component factorization makes \(\mu_2\) symmetric in \(K,L\), as proved in the accepted-packing input. Its mass is \(1-\delta\); it has not been conditioned on acceptance. Integrating \(\mathbf1_{\{x\in K\}}\) and exchanging the two components gives
\[
E_Q\!\left[\frac{V_A}{V}\mathbf1_{\{x\in K\}}\right]
=E_Q\!\left[\frac{V_A}{V}Q_A(x\in L)\right]
=\frac1V E_Q[F_A(x)^2].
\]
The product at \(V_A=0\) is defined as zero, and the one-visit identity on \(A\) justifies the last equality. This proves (4) without a covariance or cumulant monotonicity assertion beyond ordinary GKS.

There is an independent coefficient check. In the replica identity use the field \(tw+he_x\). The coefficient of \(t^2h^2\) in \(E_Q f_A(tw+he_x)^2\) is \(E_Q[\mathbf1_{\{x\notin K\}}V_A+F_A(x)^2]\). Write the original generating function as \(a(t)\cosh h+b(t)\sinh h\). The same coefficient in \((ff_{tt}-f_t^2)/V\) is \((EM^4-V^2)/(2V)=E_QV_A\), since the \(t^2\) coefficient of \(bb''-(b')^2\) cancels. This reproduces (4), including repeated-label terms.

## Conditional loss

For \(F_x>0\), define the original endpoint profile
\[
m_x=\frac{U_x}{2VF_x},\qquad r_x(A)=F_A(x)/F_x,
\qquad L_x=E_Q[\ell\mid x\in K].
\tag{6}
\]
Here \(p_x>0\). Equations (3)--(4) imply
\[
\boxed{E_Qr_x=1-m_x,\qquad L_x=1-E_Qr_x^2.}
\tag{7}
\]
Since \(0\le r_x\le\mathbf1_{\{x\notin K\}}\), one has \(p_x\le m_x\le1\). The inequalities \(r_x^2\le r_x\), Jensen, and Cauchy--Schwarz on \(\{x\notin K\}\) give
\[
\boxed{
p_x\le m_x\le L_x\le
\Phi(p_x,m_x)\le2m_x-m_x^2,
\qquad
\Phi(p,m)=1-\frac{(1-m)^2}{1-p}\quad(p<1).
}
\tag{8}
\]
If \(p_x=1\), then \(F_A(x)=0\) and (4) forces \(V_A=0\) almost surely; hence \(L_x=m_x=1\). Set \(\Phi(1,1)=1\). If \(F_x=0\), the visit has probability zero and only the unconditioned identity (4) is asserted. The function \(\Phi\) is continuous at \((1,1)\) on \(0\le p\le m\le1\), since \((1-m)^2/(1-p)\le1-p\).

On the positive source support, the profile in (6) agrees exactly with the native profile for \(X=M/\sqrt V\):
\[
m_x=\frac12\left[3-\frac{E[\sigma_xX^3]}{E[\sigma_xX]}\right].
\]
Thus this result conditions on an actual component visit while retaining the earlier profile and original source normalizer.

The earlier endpoint interpretation also has a deletion form. In the marked version of \(Q\), let \(a\) be the first ordered source mark. For \(w_x>0\), inherited fixed-pair switching gives
\[
\boxed{E_Q[\ell\mid a=x]=m_x.}
\tag{8a}
\]
Indeed, polarize the deletion-source slots in the annealed covariance identity, keeping the observing source \(w\) fixed, to obtain
\[
G_H(a,b)E_{Q^{ab}}[V-V_A]
=-\tfrac12\kappa_4(\sigma_a,\sigma_b,M,M).
\]
Average the partner mark with its exact conditional law \(w_bG_H(x,b)/F_x\), and divide by \(V\). This proves (8a), retaining repeated marks and omitting zero-pair-mass channels. It is an inherited switching consequence; the new comparison (8) places the mean loss conditioned on visiting \(x\) between this selected-endpoint mean and \(\Phi(p_x,m_x)\).

## Weighted visitation

On the positive source support let
\[
\nu_x=\frac{w_xF_x}{V},\qquad
Z(K)=\sum_{x\in K,\,w_x>0}\frac{w_x}{F_x}.
\tag{9}
\]
Then \(\nu\) is a probability, \(\sum_x\nu_xm_x=\delta\), and (3) gives \(E_QZ=1\). Summing (7) with the exact visitation weights proves
\[
\boxed{
E_Q[\ell Z]
=\sum_x\nu_xL_x
=2\delta-E_Q\sum_x\nu_x(1-r_x(A))^2.
}
\tag{10}
\]
Indeed \(\sum_x\nu_xr_x(A)=V_A/V=1-\ell\). In particular,
\[
\boxed{
\delta\le E_Q[\ell Z]
\le\sum_x\nu_x\Phi(p_x,m_x)
\le2\delta-\sum_x\nu_xm_x^2
\le2\delta-\delta^2.
}
\tag{11}
\]
The support gain in \(\Phi\) is retained before the last two relaxations. Equivalently, the probability measure \(Z(K)Q(dK)\) has mean variance loss between \(\delta\) and \(2\delta-\delta^2\). This is a joint loss-and-visitation statement; it does not follow from their separate means alone.

## Gaussian source core

Now work in the prescribed translation-invariant, spin-flip-symmetric critical free state on \(\mathbb Z^3\), with the actual Gaussian source
\[
w_N(x)=e^{-|x|^2/(2N^2)},\qquad N\ge1.
\]
Use \(D_N,U_N(x),V_N,F_N(x),m_N(x),\delta_N\) as above. The fourth-cumulant tensor \(\mathcal D(a,b,c,x)=-\kappa_4(\sigma_a,\sigma_b,\sigma_c,\sigma_x)\) is nonnegative and translation invariant. Translating all four labels by \(\pm z\) and adding their Gaussian weights gives
\[
w_N(x+z)U_N(x+z)+w_N(x-z)U_N(x-z)
\ge2e^{-2|z|^2/N^2}w_N(x)U_N(x).
\tag{12}
\]
For each summand the remaining factor is the hyperbolic cosine of \(z\cdot(a+b+c+x)/N^2\), which is at least one. Every sum is absolutely convergent at fixed \(N\). Summing over \(z\in\mathbb Z^3\), and using \(\sum_xw_N(x)U_N(x)=D_N\), yields the exact spatial bound
\[
\boxed{
w_N(x)U_N(x)\le\frac{D_N}{S_N},\qquad
S_N=\sum_{z\in\mathbb Z^3}e^{-2|z|^2/N^2}\asymp N^3.
}
\tag{13}
\]

Let \(\chi_N=\sum_{|z|_\infty\le N}G(z)\). For fixed \(L<\infty\), Gaussian positivity on \(x+\Lambda_N\) gives \(F_N(x)\ge c_L\chi_N\) whenever \(|x|_\infty\le LN\), and \(w_N(x)\ge c_L\) there. Also
\[
V_N\le C N^3\chi_N.
\]
One elementary proof of this last bound partitions into lattice cubes of side at most \(N\). Each unweighted cube sum has variance at most \(C N^3\chi_N\); the \(L^2\) triangle inequality sums their Gaussian coefficient suprema, whose sum is uniformly finite after rescaling. Translation invariance is used only in this infinite original state. Combining these bounds with (13) proves
\[
\boxed{\sup_{|x|_\infty\le LN}m_N(x)\le C_L\delta_N.}
\tag{14}
\]
No power law, limiting exponent, or normalization primitive is assumed.

Apply the finite theorem in genuine free outer boxes, with this fixed Gaussian source restricted to each box. Fixed-source moment convergence and deterministic Gaussian tails give convergence of \(V,D,F_x,U_x\). For each fixed \(N,L\), the observation core contains only finitely many vertices and its limiting \(F_x\) are positive. Therefore (8) and (14) give the precise critical statement
\[
\boxed{
\limsup_{H\uparrow\mathbb Z^3}
\sup_{|x|_\infty\le LN}
E_{Q_{w_N|H,H}}[\ell_H\mid x\in K]
\le C_L\delta_N.
}
\tag{15}
\]
The box contains the entire fixed core before the conditional expressions are used. Source scale may vary only after this exhaustion. No limiting complete-component law is needed for (15).

There is also a one-vertex comparison with the genuine quartic-component law \(R\): draw two independent sourced currents, each with its pair distributed as \(w_aw_bG_H(a,b)/V\), and condition all four marks to lie in one complete union component \(S\), with the normalization in [annealed deletion](annealed-defect-deletion.md#exact-annealed-exchange). The inherited [quartic visitation identity](../../critical-3d-ising-conformal-limit/work/current-visitation-identity.md), equations (3)--(5), gives
\[
\boxed{
R(x\in S)\le\frac{4F_xU_x}{D}
=\frac{4p_xm_x}{\delta},\qquad
\limsup_{H\uparrow\mathbb Z^3}\sup_{|x|_\infty\le LN}
\frac{R_H(x\in S)}{Q_H(x\in K)}\le C_L.
}
\tag{15a}
\]
The first inequality is finite and applies when \(F_x>0\); if \(F_x=0\), both visitation probabilities vanish. The second follows from (14) in the same fixed-\(N\), fixed-core order as (15), using \(\delta_N>0\) and positive limiting \(p_x\). This compares one-vertex occupations, not whole component laws or arbitrary component functionals.

## Compact source plateau

There is a related consequence for \(w_N(x)=f(x/N)\), where \(f\ge0\) is fixed, nonzero, smooth and compactly supported. In the same original infinite state, for every fixed bounded observation box \(I\),
\[
\boxed{\sup_{x\in NI\cap\mathbb Z^3}U_N(x)\le C_{f,I}D_N/N^3.}
\tag{16}
\]
To see this, take a fixed cube \(J\) and one compact nonnegative smooth envelope \(g\) which is at least one on \(J\) and dominates every translated source needed below. For every \(x\in NI\), every \(y\in NJ\), and all sufficiently large \(N\), translation invariance and fourth-tensor positivity give \(U_{w_N}(x)\le C_fU_{g_N}(y)\). The envelope can be chosen once because \(I,J\), and the source support are fixed. Sum over the \(\asymp N^3\) choices of \(y\), use \(g_N\ge1\) there, and obtain \(U_{w_N}(x)\le C_f D(g_N)/N^3\). The inherited [positive-source fourth-root norm and translation cover](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/defect-norm-spatial-converse.md), §§1--2, give \(D(g_N)\le C_{f,g}D(w_N)\). This proves (16).

On an inner cube of a positive plateau of \(f\), one has \(F_N(x)\ge c_f\chi_N\), whereas \(V_N\le C_fN^3\chi_N\). The lower bound first uses the susceptibility of a fixed smaller cube around \(x\). Fixed-factor susceptibility comparison follows directly by covering a larger cube by finitely many smaller translates and using the \(L^2\) triangle inequality for their spin sums, together with the elementary cube-overlap variance bounds. Consequently (14)--(15) hold on that inner plateau with constants depending on \(f\). This compact-source argument uses the inherited defect norm; the Gaussian proof (12)--(14) does not.

## Remaining loss moment

The new core bound controls the mean loss after conditioning on a visit to any specified core vertex. It does not supply a lower bound on the weighted source mass \(Z(K)\) in those records carrying most of \(E_Q\ell^2\). A positive-probability ordinary mass quantile cannot be substituted for that missing statement.

For clarity, (11) gives the following exact way to expose the missing tail. For every \(a>0\),
\[
\boxed{
E_Q\ell^2
\le\frac{\delta}{a}(2\delta-\delta^2)
 +E_Q[\ell^2\mathbf1_{\{\delta Z<a\ell\}}].
}
\tag{17}
\]
On the complementary event, \(\ell\le\delta Z/a\). Thus controlling the displayed loss-weighted small-mass term by \(O(\delta^2)\) would improve the squared-loss bound to \(O(\delta^2)\). Neither (14) nor an ordinary lower mass quantile proves that tail estimate.

The full sixth-to-fourth ratio also retains the separate quartic-component term:
\[
\frac{T}{DV}=\frac6\delta E_Q\ell^2+2E_R\ell,
\]
where \(R\) is the actual quartic-component law in [annealed deletion](annealed-defect-deletion.md#exact-annealed-exchange). The earlier [quartic visitation theorem](../../critical-3d-ising-conformal-limit/work/current-visitation-identity.md) gives \(E_R Z\le4\), but does not identify \(R\) with \(Q\) or control its loss-weighted exceptional records. The present theorem therefore proves no \(T/(DV)=O(\delta)\) estimate and no longer relative-deletion horizon.

The current-hit prediction theorem, its singleton identity, the complete quartic visitation proof, and the endpoint-profile derivation were read to check overlap. Their inputs are credited above. The accepted two-component symmetry is inherited; (4), its conditional and weighted consequences, and the spatial profile bound are the deductions retained here. No statement changes the complete augmented deletion to the smaller marked odd component. The [fresh independent review](visited-deletion-loss-review.md) passes the complete note, including (8a), (15a), the compact-plateau dependency, and the ordered critical passage.
