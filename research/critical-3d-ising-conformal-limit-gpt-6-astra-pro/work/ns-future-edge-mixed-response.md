# Original future-edge mixed response: integrability and paid corrections

Ising 3.3.1; P43 complete author candidate by `p42_signed_bridge`, with root's task and composition contributions credited below. Scratch only; independent nonauthor review and adoption are separate. All original O1–O5 remain open. The original P/N1 experiment, full Gaussian marks, NS queries, CR observation and retained mass n_A are unchanged.

The actual future-edge expansion in NQ22–24 has a useful extra structure: its three raw even-source correlations are all nonincreasing along the true deleted graphs. This pays the negative product correction and its combination with the ordinary target decrement by the original loss. It also proves absolute integrability of the actual target-selected, answered-loss-weighted mixed-cumulant double sum at each fixed CR cap, without an expected query count. The unweighted positive source drop and the feasible-terminal inverse-source response remain unpaid. The final equation keeps their signed combination and an explicit already controlled error; integrability is not a vanishing upper bound. This controls that NQ24 expression only; a comparison with the original TV or information costs is still missing.

## 1. Original completed measure and the frozen source at each selected prefix

Use OC's complete original record beta with one-generating-pair law mu and independent target pair pi. At fixed real Gaussian width R, with the unchanged w=w_R>=0 and V=V_G(w)>0,

\[
P(d\beta,dx\,dy)=\mu(d\beta)\pi(dx\,dy),\qquad
\pi(x,y)=\frac{w_xw_yG_0(x,y)}V,\qquad G_0(x,y)=G_G(x,y).
\tag{FE1}
\]

The generating marks a,b, their original prior w_a w_b G_G(a,b)/V, and both original current laws remain inside mu. All physical repetitions are retained. Unsupported zero-prior pairs are omitted; actual critical G_0 is positive. Write tau for the complete NS length. The actual CR observation nu<=T<=tau is unchanged, with fixed cap Lambda>1 and the original covariance guard. Its pre-query first-source density obeys R_k<=Lambda for k<nu. This bound is not imposed on the crossing answer or on any future frozen-source ratio.

Let the initial event be mathcal A, let E_k be exactly the chosen original predictable restriction, and set

\[
h_k=h_\beta(x,y,k)
 =\mathbf1_{\{k<\nu\}}\mathbf1_{E_k}(L_k-L_{k+1})\ge0,
\qquad \sum_kh_k\le\mathbf1_{\mathcal A}\xi.
\tag{FE2}
\]

These are the actual answered losses and original continuations in OC9–13 and NQ18. In particular a future-edge function of beta is evaluated with h_k, not the predictable compensator L_k v_k. The total completed mass is M=E_P sum_k h_k=mathfrak D_A(E)<=Gamma(mathcal A)<=3. It is not normalized to a probability. All scores below are defined on the original supported pre-query indices k<nu and extended by zero elsewhere, so zero h-weights do not ask for an undefined future graph or source quotient.

Fix one complete record, its targets and an index k with h_k potentially nonzero. Freeze S=S_{1,k}, X={x} triangle {y}. For every r from k through tau put

\[
s_r=g_{H_r}(S),\qquad z_r=g_{H_r}(S\triangle X),\qquad
c_r=g_{H_r}(X),\qquad \kappa_r=c_r/G_0,
\quad R_k=\frac{z_k}{G_0s_k},\quad s_k>0.
\tag{FE3}
\]

The source S is frozen at this k; s_r,z_r at another chosen k refer to different frozen sources. They are not the nominal source correlations at time r. H_r=G minus F_r is nevertheless the true original future graph. GKS gives 0<=s_(r+1)<=s_r<=s_k, 0<=z_(r+1)<=z_r<=z_k, and 0<=c_(r+1)<=c_r<=G_0. Future s_r may vanish; no division by it is made. Write Delta_r s=s_r-s_(r+1), and similarly for z,c.

## 2. Three monotone correlations resolve the mixed-cumulant signs

For the true future edge e_r let epsilon_r=sigma_(e_r), gamma_r=g_(H_(r+1))(partial e_r), and a_r=t/(1+t gamma_r). Reinsert that one edge using its exact normalized density (1+t epsilon_r)/(1+t gamma_r). For any bounded B,

E_(H_r) B-E_(H_(r+1)) B=a_r Cov_(H_(r+1))(B,epsilon_r).

Apply this to the three even monomials sigma_S, sigma_X and sigma_(S triangle X). Expanding the centered third cumulant gives the exact identity

\[
N_{r,k}:=a_r\operatorname{cum}_{H_{r+1}}
 (\sigma_X,\sigma_S,\epsilon_r)
=\Delta_r z-s_{r+1}\Delta_r c-c_{r+1}\Delta_r s.
\tag{FE4}
\]

Each of the three quantities being subtracted or added on the right is nonnegative. This does not give N_(r,k) a fixed sign. It is the per-target version of NQ22, with the original full graph and all source factors. NQ22's nonnegative product correction is exactly Delta_r c Delta_r s, since the two factors a_r Cov are respectively Delta_r c and Delta_r s.

Define the following nonnegative quantities for this same k, beta, x,y:

\[
\begin{aligned}
B_k^\times&=\frac1{G_0s_k}\sum_{r=k}^{\tau-1}
                  \Delta_r c\,\Delta_r s,&
A_k^{\rm sh}&=\frac{z_k-z_\tau}{G_0s_k},\\
B_k^{\rm src}&=\frac1{G_0s_k}\sum_{r=k}^{\tau-1}
                  c_{r+1}\Delta_r s,&
K_k&=\frac1{G_0s_k}\sum_{r=k}^{\tau-1}
                  s_r\Delta_r c.
\end{aligned}\tag{FE5}
\]

The inverse source is precisely s_k=g_(H_k)(S), not a future or final correlation. The factor G_0 is the original target normalization. Products telescope without dropping that factor:

\[
\begin{gathered}
0\le B_k^\times\le
 (\kappa_k-\kappa_\tau)(1-s_\tau/s_k)
 \le1-\kappa_\tau,\qquad
0\le K_k\le\kappa_k-\kappa_\tau\le1-\kappa_\tau,\\
K_k+B_k^{\rm src}
 =\kappa_k-(s_\tau/s_k)\kappa_\tau\le\kappa_k\le1,
\qquad 0\le A_k^{\rm sh}\le R_k\le\Lambda.
\end{gathered}\tag{FE6}
\]

For the first inequality, the sum of products of nonnegative decrements is at most the product of their sums. For K use s_r<=s_k. For the middle identity use s_r c_r-s_(r+1)c_(r+1)=s_r Delta_r c+c_(r+1)Delta_r s. All these sums are finite on this one record. In particular no inverse estimate at a future source-extinction time is needed.

Let J_k^+=sum_(r>=k)(N_(r,k))_+/(G_0s_k) and J_k^-=sum_(r>=k)(-N_(r,k))_+/(G_0s_k), with r<tau. FE4 and the same product telescope prove

\[
\boxed{
J_k^+\le A_k^{\rm sh}\le\Lambda,\qquad
J_k^-+B_k^\times\le K_k+B_k^{\rm src}\le1,\qquad
\frac1{G_0s_k}\sum_{r=k}^{\tau-1}|N_{r,k}|
 \le\Lambda+1.
}\tag{FE7}
\]

Indeed the negative part in FE4 is at most s_(r+1)Delta_r c+c_(r+1)Delta_r s. Adding the product Delta_r c Delta_r s changes the first term to s_r Delta_r c. No positivity of a general third cumulant, signed-field ray monotonicity or general H/K prediction transfer is asserted.

## 3. Absolute integrability comes before signed averaging

Define the original completed average of a nonnegative marked-prefix quantity F by mathcal H(F)=E_P sum_k h_k F_k. Its mass is mathcal H(1)=M. Using the pathwise bounds FE2 and FE7, Tonelli first gives

\[
\boxed{
\mathcal H(J^+)\le\Lambda M,\qquad
\mathcal H(J^-+B^\times)\le M,\qquad
E_P\sum_k h_k\sum_{r=k}^{\tau-1}
       \frac{|N_{r,k}|}{G_0s_k}
 \le(\Lambda+1)M<\infty.
}\tag{FE8}
\]

Only after this nonnegative absolute bound may the signed original mean be written as a difference of its two sign means, or the expectation, future-edge sum, prefix sum and target sum be interchanged. Every individual complete record is finite, and FE8 supplies the missing global integrability. The cap used in FE7 is the original pre-query R_k<=Lambda at the selected k. No cap for z_r/(G_0s_r), no expected tau, no replacement of h by L v and no conditioning on a future flag has entered. FE6 similarly proves that every other nonnegative term in FE5 has a finite original completed mean. These fixed-scale integrability statements do not need IP-H.

## 4. The product and ordinary target corrections are paid by the original loss

Put d_beta(x,y)=1-kappa_tau(x,y) in [0,1]. It is a target-dependent function of the completed original record, not a predictable current-prefix score. Restore the full unchanged target prior before taking any scale limit:

\[
\begin{aligned}
E_P d_\beta
&=E_\mu\sum_{x,y}\frac{w_xw_yG_0(x,y)}V
       \left[1-\frac{G_{H_\beta}(x,y)}{G_0(x,y)}\right]\\
&=E_\mu\left[1-\frac{V_{H_\beta}(w)}V\right]
=:\ell_R\le\delta_R.
\end{aligned}\tag{FE9}
\]

Both original Gaussian pair weights are present: the target cancellation is displayed, and the original generating prior remains in mu. The diagonal targets give zero. The nonnegative sums permit the actual full summable Gaussian source, with no truncation of the target-dependent h or its CR tests.

On precisely the original IP-H family use CR7's established initial estimate ||xi||_(L^p(P_U))<=B_p=2L_p+1, 1<p<2, and write r_p=1-1/p. Since xi depends only on initial marks, its L^p norm under the complete original P is the same. FE2, FE6 and Holder then give

\[
\boxed{
0\le\mathcal H(B^\times)\le\mathcal H(K)
 \le E_P[\mathbf1_{\mathcal A}\xi d_\beta]
 \le B_p\ell_R^{r_p}\le B_p\delta_R^{r_p}.
}\tag{FE10}
\]

Here B^times<=K follows also from Delta_r s<=s_r. Holder uses d_beta^(p/(p-1))<=d_beta and FE9, in the original P law. It is not a late-density moment or a change to N1. Thus the entire NQ22 negative product correction and its combination with the ordinary target-correlation term have a vanishing original completed mean on the same explicitly assumed collapse family, for every unchanged finite cap. The separate negative cumulant variation has the uniform order-one FE8 bound; that is not an o(1) bound or an upper bound for the original R-weighted KL.

The original bulk version of the product correction also has a direct payment. With V_r=V_(H_r)(w), GKS and the same source decrement give

\[
0\le\frac1{Vs_k}\sum_{r=k}^{\tau-1}
 (V_r-V_{r+1})\Delta_r s\le\ell_\beta,
\qquad
\mathcal H\left(\frac1{Vs_k}\sum_r
 (V_r-V_{r+1})\Delta_r s\right)\le B_p\ell_R^{r_p}.
\tag{FE11}
\]

This is a separate bound for the actual bulk product term. It does not replace the selected per-target mixed sum by the unrestricted M_w^2 contraction; the original h_k still depends on x,y. In particular the per-target cap in FE8 cannot be silently applied to an unrestricted bulk average over target pairs outside that cap.

## 5. An exact original response equation after the paid terms are identified

Use C_r=z_r-s_r c_r=Cov_(H_r)(sigma_X,sigma_S)>=0 and define

\[
Y_k=\frac{C_k}{G_0s_k}=R_k-\kappa_k\ge0,
\qquad T_k=\frac{C_\tau}{G_0s_k}\ge0.
\tag{FE12}
\]

The denominator in T_k is still the actual prefix normalizer. Integrating FE4 and subtracting its product correction, or directly expanding the product s_r c_r, gives on each original record

\[
\boxed{Y_k=T_k+A_k^{\rm sh}-B_k^{\rm src}-K_k,\qquad
T_k+A_k^{\rm sh}=R_k-(s_\tau/s_k)\kappa_\tau\le\Lambda.}
\tag{FE13}
\]

All displayed parts have finite mathcal H means by FE6–8 and FE13. Thus there is no subtraction of two infinite quantities when passing to the true answered completed measure. The full weights remain explicit: mathcal H(Y) equals E_mu sum_(k,x,y) (w_x w_y/V) h_beta(x,y,k) C_(H_k)(S_k;xy)/s_k. It is not an unselected bulk contraction.

For the terminal-response part of the one-way composition with the companion ON manuscript, split T_k=T_k^++T_k^0 according to s_tau>0 and s_tau=0. ON7–9 prove in the same original law that a nonzero terminal response with s_tau=0 forces the physical targets into different final graph components, and that

\[
0\le\mathcal H(T^0)
 \le\Lambda E_P[\mathbf1_{\mathcal A}\xi d_\beta]
 \le\Lambda B_p\ell_R^{r_p}.
\tag{FE14}
\]

This is a specifically credited input, not a second proof registration of terminal source feasibility. The complete frozen ON manuscript (307 raw LF, Git blob 5bf02bb78b2afc7f4433288d3b30045d8be4567a) and its ledger (414 raw LF, Git blob a39ff7b9b19f61b0628dd38a75877838626c12ae) were personally read in full; both identities are exactly bound in this manuscript's source ledger. No source-infeasibility condition is inserted into the original stop or completion.

Consequently, writing mathfrak J=mathcal H(Y), mathfrak T^+=mathcal H(T^+), mathfrak A=mathcal H(A^sh), and mathfrak B=mathcal H(B^src), the exact original averaged equation is

\[
\boxed{
\mathfrak J=\mathfrak T^++\mathfrak A-\mathfrak B+\varepsilon_R,
\qquad
-B_p\ell_R^{r_p}\le\varepsilon_R
 :=\mathcal H(T^0)-\mathcal H(K)
 \le\Lambda B_p\ell_R^{r_p}.
}\tag{FE15}
\]

The absolute integrand estimate for this chosen representation is mathcal H(|T^0-K|)<=(Lambda+1)B_p ell_R^(r_p). In particular |epsilon_R|<=Lambda B_p ell_R^(r_p), since Lambda>1. Neither statement says that T^+, A or their signed difference with B is small: only 0<=mathfrak B<=M and mathfrak T^++mathfrak A<=Lambda M follow from the present bounds. FE15 identifies the unpaid combination within this one NQ24 response expression, with all prefix sources and target selectors retained.

The new mathfrak J is the actual completed mean of the prefix two-point source response Y_k. It is different from SG18's J_R(z)=E sum_k z_k R_k v_k, the FD retained disagreement mass, and the original total KL or TV costs. No lower bound for mathfrak J from the old n_A, or comparison sufficient to replace those original costs by mathfrak J, is proved here. Consequently FE15 does not reduce original O3 to bounding just this displayed combination.

The terminal input FE14 pays T^0, not every future term on the entire event s_tau=0. In particular, if s_tau=0 but kappa_tau>0, ON's component feasibility criterion also forces z_tau=0. Then T_k=0, A_k^sh=R_k and B_k^src+K_k=kappa_k. Thus the whole prefix excess R_k-kappa_k can remain in the future mixed source-drop expression even when its terminal response vanishes. This is a pointwise boundary statement; no frequency or positive probability for that sector is asserted.

If the already chosen original cap is Lambda_R=delta_R^(-theta), the same estimate gives |epsilon_R|<=B_p delta_R^(r_p-theta). It vanishes only when the retained parameters satisfy theta<r_p. No change of the original theta, p, H/IP-H family, CR flags or old n_A is made. FE10 itself vanishes without this extra exponent comparison; the theta condition concerns only the separate ON terminal-source-infeasible contribution. The feasible-terminal inverse-source response and the signed source-drop combination in FE15 have no new o(1) bound here.

## 6. Additional actual means with the original prefix source square

ON12a's original-completion majorant is a second, separately credited input. For a nonnegative completed-record score F_k<=c R_k, with a fixed finite constant c>=0, it gives mathcal H(s_k^2 F)<=c B_p ell_R^(r_p). The factor s_k is exactly the original pre-query g_(H_k)(S_(1,k)). Its proof first bounds F by the predictable R_k, and only then uses the OC11 compensator on s_k^2 R_k. SD8 gives R_k v_k s_k^2<=Delta kappa_k/d_k<=Delta kappa_k, so the resulting predictable sum is paid by the same full-P initial xi and terminal target loss as FE9–10. It does not replace a nonpredictable F by its predictable compensator. SD8 is used only at the selected original k<nu, not at any later future index beyond the common pre-separation observation. This majorant and its normalization are registered in ON; here they are used only for the following direct applications of FE6–7 and FE13.

GKS gives kappa_k<=R_k. Therefore T_k+A_k^sh<=R_k, B_k^src+K_k<=kappa_k<=R_k, and J_k^++J_k^-+B_k^times<=R_k+kappa_k<=2R_k. Consequently

\[
\boxed{
\begin{aligned}
\mathcal H\bigl(s_k^2(T+A^{\rm sh})\bigr)
 &\le B_p\ell_R^{r_p},\\
\mathcal H\bigl(s_k^2(B^{\rm src}+K)\bigr)
 &\le B_p\ell_R^{r_p},\\
\mathcal H\bigl(s_k^2(J^++J^-+B^\times)\bigr)
 &\le2B_p\ell_R^{r_p}.
\end{aligned}}
\tag{FE16}
\]

Each bound concerns the true original h-weighted future expansion. The third controls its whole absolute mixed-cumulant sum and its nonnegative product correction. These estimates have no Lambda factor and no terminal or future source factor. They retain the square of the original prefix correlation, for which no uniform positive lower bound is supplied here; no cancellation of that square has been proved. Hence they do not pay the corresponding unweighted terms in FE15 or provide the missing comparison to the original information costs. No new source cutoff or change of CR parameters is made.

## 7. Critical passage, provenance and exact boundary

The direct future-edge identities FE3–13 use normalized zero-field spin laws and ordinary GKS. The imported ON7–9/12a inputs retain their stated source-feasibility and SD ancestry. At each fixed actual critical record its queried set and frozen source are finite. The existing fixed-deletion passage used in NQ, with its IH/KS ancestry, supplies the same actual g_H correlations and edge-insertion formula; GKS monotonicity passes by that finite-volume exhaustion. Apply the resulting identities directly to the countable finite original records at each fixed real R. No stopping threshold is passed through weak convergence, and no equality of unproved infinite-horizon finite-volume expectations is used. Full Gaussian restoration in FE9 is by nonnegative summation in the final critical law. FE8 supplies absolute integrability before any signed original double sum is rearranged. The bulk variant FE11 uses the same full summable source and nonnegative variance decrements.

Fresh proof reading for this author: the entire frozen NQ233, canonical OC245, frozen ON307 and ON ledger414, with precise ranges and exact identities in the source ledger. SD raw LF1–130 and CR raw LF35–58/70–145 were newly read for the exact determinant normalization, initial moment and pre-query cap. Earlier personal complete SG326, FD333 and RI246 reads, and selected IH1–170/CR1–145 reads, are reused at their unchanged identities; this is not a claim of a new full read of every ancestor. ON is a one-way frozen input to FE. Its own proof does not depend on FE, and reading its ledger does not count as personally reading all of its ancestors. A bounded own-work search for mixed cumulants, source decrements, frozen sources and future deletions was navigation only; its partly truncated output is not a full semantic audit. No peer theorem or new external primary paper is adopted. DSS is not a premise of FE3–16; its role in the separate terminal NQ theorem is not expanded.

This author proposed the three-monotone-correlation decomposition, the per-target and bulk negative-product payments, and the positive/negative variation and absolute-integrability bounds. Root requested that the actual future-edge cost, original h and all source/target factors be retained, and proposed composing with ON's separately proved terminal-source-infeasible sector. Root also proposed the stronger SD-based prefix-source-square payment. This author checked SD8 and proposed its reusable completed-score form F_k<=c_0 R_k; the ON author checked and wrote the complete majorant as ON12a. FE16 registers only its direct future-expansion applications. These are author contributions; none supplies an independent review vote. The P42 DG general-transfer counterexamples and fixed-total genealogy checkpoint are not repeated as solutions or used to claim an actual NS obstruction.

Only this new scratch manuscript and its source ledger are written. P42 frozen targets and review, canonical files, peer units and remote refs remain unchanged. No simulation, numerical enumeration or mathematical checker is used. This is a new author candidate requiring complete independent nonauthor review. It pays the stated original corrections, proves fixed-cap absolute integrability and obtains the explicitly source-square-weighted FE16 bounds; the original source-information upper mean, positive terminal capture, and all O1–O5 remain open.
