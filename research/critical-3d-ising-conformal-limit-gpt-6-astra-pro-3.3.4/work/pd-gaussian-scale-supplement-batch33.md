# Gaussian-scale completion of the reviewed deletion-loss interface

Ising 3.3.4; 2026-10-09 UTC. Prepared by audit_response with the contributions in section 6. This is an explicit combination of the already reviewed PD and LL results, not a new major theorem or an additional independent review vote. All PD/POS originals and B33 source-preparation v1/v2 objects remain unchanged.

For the unchanged complete Gaussian source, the seed in PD is comparable to \(\lambda_R/R^3\), hence tends to zero on every real sequence \(R\to\infty\), without H/SQ. Consequently PD's surviving-target loss differs additively from the fourth defect by this vanishing seed scale. The alternative actual-vacuum implementation has a vanishing normalization factor of the same order. None of these comparisons supplies a positive lower bound for the surviving-target loss.

## 1. Actual state, source and laws

Use the prescribed infinite-volume free nearest-neighbor critical Ising state on \(\mathbb Z^3\), with its fixed homogeneous coupling. At each real \(R\ge2\), set
\[
w_R(x)=e^{-|x|_2^2/(2R^2)},\quad W_R=\sum_xw_R(x),\quad
M_R=\sum_xw_R(x)\sigma_x,\quad
F_{R,x}=E(M_R\sigma_x),\quad
\lambda_R=F_{R,0},\quad v_R=EM_R^2.
\]
These are LL's \(h_x,\lambda,V\) and PD's \(F_x,v,W\) in the same original state and source. No field or source is rescaled while making the identification. Define PD's seed and defect
\[
s_R=\frac{\sum_xw_R(x)F_{R,x}^3}{v_R^2},\qquad
\delta_R=-\frac{\kappa_4(M_R)}{2v_R^2},\qquad
q_R=\frac{v_R}{W_R^2}>0 .
\tag{PDS1}
\]
The symbol \(q_R\) here denotes only this scalar normalization, not an allocation observable or a parity-query probability.

Under PD's original \(\mu_{{\rm sv},R}\), the pair \((j,k)\) has probability \(w_R(j)w_R(k)G_{jk}/v_R\), the first current has source \(j\triangle k\), and the second is vacuum. **\(C\) is the single marked \(j\)-component in the support union of these two currents.** Under PD8's normalized augmentation \(\widetilde\mu_R\), the additional ordered pair \((x,i)\) is independent of that entire original record, with the genuine pair law \(\nu_R(x,i)=w_R(x)w_R(i)G_{xi}/v_R\). This law is not POS's shifted-source proper Q or its target marginal.

Write \(L_R(C)\), \(h_R(C)\), \(\mathcal E_{\rm out}\), \(\mathcal E_{\rm hit}\) and \(\mathcal E\) exactly as in PD11–15. The adopted exact identities are
\[
\delta_R=s_R+E_{\mu_{{\rm sv},R}}h_R(C)+E_{\mu_{{\rm sv},R}}L_R(C),
\quad 0\le E h_R(C)\le s_R,
\quad
P_{\widetilde\mu_R}(\mathcal E_{\rm out})=E_{\mu_{{\rm sv},R}}L_R(C).
\tag{PDS2}
\]
PD already proves these at every fixed complete summable source. The present addition supplies the particular Gaussian scale estimate left separate in PD16.

## 2. Uniform Gaussian contract and the two-sided seed scale

LL2–4 and its existing full review give constants depending only on the fixed model such that, simultaneously for all real \(R\ge2\) and all \(x\),
\[
\lambda_R\asymp\chi_R,\qquad \lambda_R\le A_\lambda R^2,\qquad
w_R(x)\lambda_R\le F_{R,x}\le\lambda_R.
\tag{PDS3}
\]
Choose fixed positive constants \(a_v,b_v,a_W,b_W,a_4\) with
\[
a_vR^3\lambda_R\le v_R\le b_vR^3\lambda_R,\qquad
a_WR^3\le W_R\le b_WR^3,\qquad
\sum_xw_R(x)^4\ge a_4R^3.
\tag{PDS4}
\]
The first two are precisely LL's variance and elementary Gaussian mass comparisons. The last follows directly by retaining \(\|x\|_\infty\le R\): there \(w_R(x)^4=e^{-2|x|_2^2/R^2}\ge e^{-6}\), and the number of sites is at least a fixed positive multiple of \(R^3\). The upper comparison \(\sum w_R^4\le W_R\le b_WR^3\) is immediate. Thus the fourth-power sum is comparable to \(R^3\) for all these real radii, without applying an estimate outside its stated small-radius domain.

The already noted PD upper bound is
\[
\sum_xw_R(x)F_{R,x}^3
\le\lambda_R^2\sum_xw_R(x)F_{R,x}
=\lambda_R^2v_R.
\]
For the lower bound use the lower potential in PDS3:
\[
\sum_xw_R(x)F_{R,x}^3
\ge\lambda_R^3\sum_xw_R(x)^4
\ge a_4R^3\lambda_R^3.
\]
Dividing by \(v_R^2\), and using PDS4 separately in the correct directions, gives the explicit contract
\[
\boxed{\quad
\frac{a_4}{b_v^2}\frac{\lambda_R}{R^3}
\le s_R\le
\frac{1}{a_v}\frac{\lambda_R}{R^3}
\le\frac{A_\lambda}{a_vR}.
\quad}
\tag{PDS5}
\]
Likewise
\[
\frac{a_v}{b_W^2}\frac{\lambda_R}{R^3}
\le q_R=\frac{v_R}{W_R^2}
\le\frac{b_v}{a_W^2}\frac{\lambda_R}{R^3}.
\tag{PDS6}
\]
In particular \(s_R\asymp\lambda_R/R^3\asymp q_R\), with fixed model constants. Here \(\asymp\) means two-sided comparison, not convergence of a quotient to one. This uses no susceptibility lower exponent, regular variation, pure-power amplitude, H family or SQ subsequence. LL's stronger susceptibility divergence is not a premise.

## 3. Surviving-target loss and exact collapse equivalence

Set \(p_{{\rm out},R}=P_{\widetilde\mu_R}(\mathcal E_{\rm out})=E_{\mu_{{\rm sv},R}}L_R(C)\). The exact PDS2 identity gives
\[
s_R\le \delta_R-p_{{\rm out},R}
=s_R+E_{\mu_{{\rm sv},R}}h_R(C)\le2s_R.
\]
Together with PDS5–6 this proves
\[
\boxed{\quad
\delta_R-p_{{\rm out},R}
\asymp\frac{\lambda_R}{R^3}\asymp\frac{v_R}{W_R^2},
\qquad
0\le\delta_R-p_{{\rm out},R}\le \frac{2A_\lambda}{a_vR}.
\quad}
\tag{PDS7}
\]
No hypothesis \(\delta_R\to0\) is used in this estimate. On every real sequence \(R_n\to\infty\), its additive error tends to zero, so
\[
\delta_{R_n}\to0
\quad\Longleftrightarrow\quad
P_{\widetilde\mu_{R_n}}(\mathcal E_{\rm out})\to0.
\tag{PDS8}
\]
The condition \(R_n\to\infty\) is explicit; no conclusion is asserted for arbitrary bounded lists of radii merely satisfying \(R_n\ge2\). This is additive equivalence of collapse, not a claim that \(p_{{\rm out},R}/\delta_R\to1\). Such a relative claim would need, for example, \(s_R=o(\delta_R)\), which is not supplied here.

The already available events involving a removed target have total seed-scale mass: \(P_{\widetilde\mu_R}(x\in C)=s_R\) and \(P_{\widetilde\mu_R}(\mathcal E_{\rm hit})=E h_R(C)\le s_R\). Hence they cannot provide a fixed positive probability along \(R\to\infty\). A positive lower bound for the surviving-target event or a sufficient separator remains to be proved.

## 4. The distinct actual-vacuum implementation loses a vanishing factor

PD20's experiment \(P_R^{\rm vac}\) uses the actual exterior of the original second vacuum current, with independent product target weights \(\rho_R(x)=w_R(x)/W_R\). It is distinct from the normalized true-pair augmentation above. Its exact formulas remain
\[
P_R^{\rm vac}(\mathcal E^{\rm vac})
=q_R(\delta_R-s_R),\qquad
P_R^{\rm vac}(\mathcal E^{\rm vac}_{\rm out})
=q_Rp_{{\rm out},R}.
\]
Since PD gives \(0\le\delta_R\le1\) and \(0\le p_{{\rm out},R}\le1\), PDS6 implies
\[
\boxed{\quad
0\le P_R^{\rm vac}(\mathcal E^{\rm vac}),\
P_R^{\rm vac}(\mathcal E^{\rm vac}_{\rm out})
\le q_R
\le \frac{b_vA_\lambda}{a_W^2R}.
\quad}
\tag{PDS9}
\]
Both probabilities therefore vanish on every real sequence \(R_n\to\infty\), even without defect collapse. This particular unrenormalized implementation cannot be a constant-probability certificate. It remains exact after retaining its normalization: \(q_R^{-1}P_R^{\rm vac}(\mathcal E^{\rm vac}_{\rm out})=p_{{\rm out},R}\). The inverse factor \(q_R^{-1}=W_R^2/v_R\) cannot be discarded or replaced by a scale-uniform constant.

Conditioning on full connection generally changes the required original exterior-current marginal, as explained in PD20. This supplement supplies no alternative constant-cost preservation construction beyond the already reviewed PD8 kernel.

## 5. The rootwise subtraction is uniformly small

For every root \(x\), the complete Gaussian has \(w_R(x)>0\) and \(F_{R,x}>0\). The source-star subtraction between PD's two normalized root quantities is
\[
\frac{D_{R,x}}{v_RF_{R,x}}-Y_{R,x}
=\frac{2F_{R,x}^2}{v_R}.
\]
By PDS3–4,
\[
0\le\sup_x\frac{2F_{R,x}^2}{v_R}
\le\frac{2\lambda_R^2}{v_R}
\le\frac{2}{a_v}\frac{\lambda_R}{R^3}
\le\frac{2A_\lambda}{a_vR}.
\tag{PDS10}
\]
Its average under the actual \(\pi_{R,x}=w_R(x)F_{R,x}/v_R\) is exactly \(2s_R\), of the order in PDS5. There is no uniform pointwise lower bound asserted for all remote roots. Smallness of this subtraction does not supply a positive average of \(Y\) or of either original response.

## 6. Limit order, source reading and contribution record

All comparisons are made in the actual infinite free state after the fixed-source construction. PD supplies its identities and both augmentations first at finite support through the genuine outer free limit, then for each fixed summable source. Each complete Gaussian at a fixed real R is such a source. LL supplies the uniform actual-state estimates afterward. Therefore varying R in PDS5–10 requires no simultaneous outer-volume limit, source cutoff depending on a future event, or uniform finite-component radius estimate.

The newly completed source reading for this supplement is: PD main, all 285 LF; PD's existing scale review, all 266 LF; LL main, selected LF1–120 of 363 LF; and LL's existing native review, all 185 LF. These are 856 distinct source LF in this task. PD main is my own already frozen author work; reading its full review does not turn this supplement into an independent PD vote. LL's later operator-completion main is not freshly read or adopted. No new ancestor or external-primary audit is claimed.

Root and audit_scale independently proposed, after PD's complete review froze, the first upper-bound combination \(s_R\le\lambda_R^2/v_R\le C/R\). Root then suggested the two-sided seed/\(v_R/W_R^2\) comparison, the resulting additive deficit contract, the actual-vacuum normalization bound and the all-root subtraction check. Audit_response checked the exact sources and reconstructed the displayed inequalities and limit domains. This is a disclosed collaboration and a scale completion of existing results, not a claim of sole response authorship or a new complete independent review.

The direct mathematical source set has four distinct objects: LL main/review are two of B33's original 20 ancestor-source blobs; PD main/review are two of its 12 frozen packet objects. They are not all counted as members of the 20-source list. The new ledger records the later adoption and each exact role/read range separately; no earlier author/reviewer ledger is amended.

While freshly reading PD for this task, response found an erroneous phrase in the frozen B33 source-preparation summary: it called C a single first-current component. The PD main and complete independent review were always correct. A separately preserved v2 preparation and two-string reversible record correct the derived JSON/memo to the marked component of the sourced-plus-vacuum support union. This supplement uses that correct definition; it does not conceal the correction in a later argument. All v1/v2 originals remain preserved.

No mathematical program, symbolic calculation, enumeration, simulation or old checker was run. Metadata work alone checks original bytes, saved-tree bindings and new-file identities using uv. The existing source-preparation packet still has its original 12 mathematical/review objects; this memo and its ledger/freeze are separate later material. No original repository or frozen file is changed.

These estimates remove the separate unknown \(s_R\to0\) premise for the specified complete Gaussian at all real scales. They leave the required positive surviving-target mean, original NS capture/payment and the original non-Gaussian conformal scaling-limit obligations unresolved.
