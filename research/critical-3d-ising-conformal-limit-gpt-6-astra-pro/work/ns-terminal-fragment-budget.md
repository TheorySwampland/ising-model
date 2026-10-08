# P24: a terminal fragment budget and the remaining source-response comparison

2026-10-08 UTC (2026-10-09 Asia/Shanghai). Unit: Ising 3.3.1. Contributor: `p24_cut`. Repository files were read-only; this manuscript and its source ledger are scratch artifacts. O1–O5 remain open. This is a candidate for whole-manuscript nonauthor review, not a positive non-Gaussianity theorem.

The operational extension of P23 FI is a single budget for **all final finite fragments**, including fragments created long after their first detachment from the infinite component. It combines ordinary covariance loss with a source-weighted mean of actual retained correlations, without spending the same fourth deficit twice. Root supplied this mean-accessibility refinement of the first draft's worst-depth coefficient; it also produces a legal term for the infinite residual component. A finite fragment's actual residual covariance spectral radius supplies a sharper intrinsic alternative to the former cardinality or boundary-size bound. The construction also works on any disjoint selection of finite unions of terminal components, so nested cuts can be organized by a stopping line.

The sought bound on cumulative first-colour source response is not proved. A separate exact first-separation identity explains both the absence of pairwise double counting and the residual source factor that remains at every selected cut. The new budget concerns the original fixed test marginal, and no estimate of a source-response-weighted random fragment is inferred from it.

## 1. Original law and component account

Use the original one-pair sourced-plus-vacuum NS law of [SP](single-stop-prediction-budget.md), with all physical and target repetitions retained. Initially let the finite connected free zero-field graph have no isolated vertices, common finite coupling \(J>0\), \(t=\tanh J\), \(p=t^2\), and \(0\ne w\ge0\). Denote
\[
F_G(x)=\sum_yw_yG_G(x,y),\qquad
V=\sum_xw_xF_G(x),\qquad
\rho_G(x)=\frac{w_xF_G(x)}V,
\qquad \delta=-\frac{\kappa_4(M_w)}{2V^2}.
\tag{FB1}
\]
The actual terminal graph is \(H=H_\beta=G\setminus F_\beta\), the actual active pool is \(D=D_\beta\), and \(\ell=1-V_H(w)/V\). Every edge deletion retains all vertices and source coefficients. The original physical marks and record have law \(\mu\); no shifted-source experiment is used to choose the trial vector or to evaluate capture.

For a whole connected component \(C\) of \(H\), set
\[
\nu_C=\sum_{x\in C}w_xF_G(x)=V\rho_G(C),
\qquad v_C=V_H(w\mathbf1_C),
\qquad L_C=\nu_C-v_C.
\tag{FB2}
\]
The last quantity is nonnegative, because
\[
L_C=\sum_{x\in C,y}w_xw_y\,[G_G(x,y)-G_H(x,y)]\ge0.
\tag{FB3}
\]
Here correlations between distinct free zero-field components of \(H\) vanish. GKS edge monotonicity gives the remaining entrywise sign. Summing the exact identity over all terminal components yields
\[
\sum_C\nu_C=V,
\qquad\sum_Cv_C=V_H(w),
\qquad\sum_CL_C=V\ell.
\tag{FB4}
\]
This assigns the ordinary loss locally without overlapping the accounts of nested earlier islands.

For a nonisolated component put \(D_C=D\cap C\), and write \(F_C(x)=\sum_{y\in C}w_yG_H(x,y)\). Define
\[
h_C(x)=\max_{z\in D_C}G_H(x,z),
\qquad
\eta_C=\frac{\sum_{x\in C}w_xF_C(x)h_C(x)^2}{v_C},
\qquad \alpha_C=\eta_C^2.
\tag{FB5}
\]
Set \(h_C\equiv0\) when \(D_C=\varnothing\), and set \(\eta_C=0\) if \(v_C=0\). When \(v_C>0\), the weights \(w_xF_C(x)/v_C\) form a probability distribution on \(C\); thus \(0\le\eta_C,\alpha_C\le1\). The correlation \(h_C(x)^2\) is averaged under this **residual** source distribution, not under the full original \(\rho_G\). No hitting-probability identity is asserted. Define \(\alpha_C=1\) for an isolated component. That separate convention records the direct observed-spin/padding term, not a nonempty active set at an isolated vertex.

The component additivity of FI4 and the one-sided RG transport give
\[
q_\beta\ge\frac1V\sum_{C\ \mathrm{nonisolated}}\alpha_Cv_C.
\tag{FB6}
\]
Here is the complete transport verification, including repeated anchors and the infinite-component extension used below. The actual NS pool \(D\) is finite on a finite completed record, so the maximum in FB5 is attained. Fix a deterministic tie rule and choose \(z_x\in D_C\) with \(G_H(x,z_x)=h_C(x)\). If \(D_C\ne\varnothing\), define the legal positive trial on that finite set by
\[
a_C(z)=\sum_{x:\ z_x=z}w_xh_C(x).
\tag{FB5a}
\]
When \(D_C\) is empty, take \(a_C=0\). For all \(x,y\in C\), GKS gives
\[
h_C(x)G_H(z_x,z_y)h_C(y)\le G_H(x,y),
\qquad
G_H(y,z_x)\ge G_H(y,x)h_C(x).
\tag{FB5b}
\]
The first inequality uses two successive GKS products. It remains valid when anchors coincide or coincide with one or both target vertices, because the spin labels are multiplied modulo two. Summing the first inequality against \(w_xw_y\), and the second against \(w_xw_yh_C(x)\), yields
\[
V_H(a_C)\le v_C,
\qquad
C_H(w\mathbf1_C,a_C)
\ge\sum_{x\in C}w_xF_C(x)h_C(x)^2
=v_C\eta_C.
\tag{FB5c}
\]
If \(V_H(a_C)>0\), the trial ratio is at least \(v_C\eta_C^2\). If \(a_C=0\), both the claimed covariance lower bound and \(v_C\eta_C^2\) vanish. Nonnegative coefficients and the unit covariance diagonal also give \(V_H(a_C)\ge\sum_z a_C(z)^2\), so a nonzero trial has a legitimate denominator.

For a component of infinite cardinality at a fixed summable source, \(h_C\le1\) and \(\sum_{x\in C}w_x<\infty\) imply that every coefficient in FB5a is finite. All displayed double sums are nonnegative and bounded by the relevant source \(\ell^1\) norms or by \(v_C\le\|w\mathbf1_C\|_1^2\); Tonelli therefore justifies the same inequalities. The target spin sum converges absolutely and in \(L^2\). The trial still has finite support in the actual \(D_C\), so no infinite-dimensional cone optimizer is invoked. Spin blocks in distinct components of the actual unique zero-field state are orthogonal, and only finitely many components meet \(D\). Positively rescaling these finitely many component trials makes their ratios add, proving FB6 also when one residual component is infinite.

This refines the old worst-depth factor. If \(v_C>0\) and every \(x\in C\) reaches \(D_C\) by at most \(d_C<\infty\) surviving edges, path GKS gives \(h_C(x)\ge t^{d_C}\). Hence
\[
\eta_C\ge t^{2d_C},\qquad \alpha_C\ge t^{4d_C}.
\tag{FB5d}
\]
An infinite component with finite \(D_C\) need not have finite uniform depth, whereas FB5–FB6 still apply there. The refinement was proposed by root and checked here directly against RG's termwise proof; it is not an additional positive capture input.

Every isolated terminal vertex in the stated initial graph is incident to a queried edge. If it belongs to the exposed core, it is observed surely. Otherwise a queried double-even edge joining it to the core supplies genuine union padding with probability \(p\). Consequently the original isolated term in SP18 has conditional padding expectation at least \(p\sum_{C\ \mathrm{isolated}}v_C/V\). This is exactly the FI9 argument, using only linearity of expectation. SP18, FB4, and FB6 therefore give
\[
\boxed{\quad
\delta\ge\frac1V E_\mu\sum_C\bigl[L_C+p\alpha_Cv_C\bigr].
\quad}
\tag{FB7}
\]
One may retain any chosen components and discard the other nonnegative terms. This is a refinement of the same SP budget, not an additional source of deficit.

## 2. One mixed payment instead of two separate estimates

Suppose for selected components there are record-measurable numbers \(0\le b_C\le1\) satisfying \(v_C\le b_C\nu_C\). Then
\[
L_C+p\alpha_Cv_C
=\nu_C-(1-p\alpha_C)v_C
\ge\bigl[1-(1-p\alpha_C)b_C\bigr]\nu_C.
\tag{FB8}
\]
Combining with FB7 yields the elementary but useful terminal fragment bound
\[
\boxed{
E_\mu\sum_{C\ \mathrm{selected}}
\bigl[1-(1-p\alpha_C)b_C\bigr]\rho_G(C)
\le\delta.
}
\tag{FB9}
\]
The coefficient equals \((1-b_C)+p\alpha_Cb_C\). It is at least each of \(1-b_C\) and \(p\alpha_C\). Both the ordinary internal-variance deficit and the accessible part of the retained variance have been charged in the same component account. Obtaining the maximum of two separately proved expectation bounds would not justify FB9; the exact algebra in FB7–FB8 does. The old depth coefficient may still be used as the explicit lower bound FB5d when that geometry is known.

All masses here have the fixed-marginal meaning used in FI: after the record is drawn under \(\mu\), its random component is tested against the deterministic original \(\rho_G\). The formula is not the probability that the physical mark which created the record lies in that component. It is also not the first-colour response measure \(\nu_1\) of ME.

There is a compact original-marginal consequence of the same transport, requiring no spectral estimate. Define \(\widetilde h_\beta(x)=h_C(x)\) on a nonisolated component and \(\widetilde h_\beta(x)=1\) at an isolated terminal vertex, and set
\[
\mathcal A_\beta=\sum_x\rho_G(x)\widetilde h_\beta(x)^2,
\qquad
\mathcal B_\beta=\frac1V\sum_xw_xF_H(x)\widetilde h_\beta(x)^2.
\tag{FB9a}
\]
The isolated convention again uses the already paid direct term, not the maximum over an empty active set. Entrywise deletion monotonicity and \(0\le\widetilde h_\beta\le1\) give
\(0\le\mathcal A_\beta-\mathcal B_\beta\le\ell_\beta\) and
\(0\le\mathcal B_\beta\le1-\ell_\beta\).
Assign \(\eta_C=1\) to isolated components for this calculation. Then
\(\mathcal B_\beta=\sum_C(v_C/V)\eta_C\), so weighted Cauchy–Schwarz gives
\[
\sum_C\frac{v_C}{V}\eta_C^2
\ge\frac{\mathcal B_\beta^2}{1-\ell_\beta}.
\tag{FB9b}
\]
The denominator is positive in the present retained-vertex model because \(V_H(w)\ge\|w\|_2^2>0\). Using \(p\le1\), a second two-term Cauchy–Schwarz inequality yields
\[
\ell_\beta+p\frac{\mathcal B_\beta^2}{1-\ell_\beta}
\ge p\left[\ell_\beta+\frac{\mathcal B_\beta^2}{1-\ell_\beta}\right]
\ge p(\ell_\beta+\mathcal B_\beta)^2
\ge p\mathcal A_\beta^2.
\]
In the middle step write \(\ell_\beta=\ell_\beta^2/\ell_\beta\), with its zero extension when \(\ell_\beta=0\). Applying FB7 therefore proves
\[
\boxed{\qquad
\delta\ge pE_\mu\mathcal A_\beta^2,
\qquad E_\mu\mathcal A_\beta\le\sqrt{\delta/p}.
\qquad}
\tag{FB9c}
\]
This controls an original fixed-marginal average of the strongest actual retained correlation to a legal anchor. It does not supply a positive lower bound for that average. The use of coefficients bounded by the original source is what pays its potential difference by \(\ell\); this argument does not estimate EP's different, more singular boundary-potential trial. It is an operational corollary of the same source-weighted transport, not another deficit budget to add to FB13.

## 3. Intrinsic spectral and geometric choices at criticality

Now use the already constructed actual infinite critical free law on \(\mathbb Z^3\), with \(w=w_L(x)=\exp[-|x|_2^2/(2L^2)]\) for each fixed real \(L>0\). Its NS trace is finite almost surely by SP/KS. Hence there are finitely many finite terminal components and exactly one infinite terminal component, denoted \(C_\infty\). The spectral refinement below is made only for finite components. The valid mean-accessibility contribution of \(C_\infty\) is retained with \(b_{C_\infty}=1\).

Write \(\Theta_L=F_G(0)\). EP and FI give the exact Gaussian comparison
\[
F_G(x)\ge w_L(x)\Theta_L,
\qquad \nu_C\ge\Theta_L\|w\mathbf1_C\|_2^2.
\tag{FB10}
\]
For a nonempty finite terminal component, let
\[
\lambda_C=\|G_H|_{C\times C}\|_{\ell^2(C)\to\ell^2(C)}.
\tag{FB11}
\]
This is the largest eigenvalue of its actual positive semidefinite residual spin covariance matrix. It is not the full-lattice covariance operator and does not contain an inverse or a conditional-spin approximation. The Rayleigh bound and FB10 give
\[
v_C\le\lambda_C\|w\mathbf1_C\|_2^2
\le\frac{\lambda_C}{\Theta_L}\nu_C.
\tag{FB12}
\]
Together with FB3 this permits \(b_C=\min\{1,\lambda_C/\Theta_L\}\). Thus FB9 becomes
\[
\boxed{
E_{\mu_L}\left[
\sum_{C\ \mathrm{finite}}
\left[1-(1-p\alpha_C)
\min\left\{1,\frac{\lambda_C}{\Theta_L}\right\}\right]
\rho_G(C)
+p\alpha_{C_\infty}\rho_G(C_\infty)
\right]\le\delta_L.
}
\tag{FB13}
\]
There is no uncontrolled sum over the queries, and a later fragment appears only once, in the final partition. No bounded covariance-operator norm is assumed or assigned to the infinite component. Its \(b=1\) term uses only \(v_{C_\infty}\le\nu_{C_\infty}\), the finite-anchor trial FB5a, and the original SP budget.

In particular, for every \(0<\varepsilon<1\),
\[
\boxed{
E_{\mu_L}\rho_G\!\left(
\bigcup_{C\ \mathrm{finite}:\ \lambda_C\le(1-\varepsilon)\Theta_L}C
\right)\le\frac{\delta_L}{\varepsilon}.
}
\tag{FB14}
\]
This is a necessary condition on the residual susceptibilities of finite fragments under a hypothetical small-deficit sequence. It proves no positive total mass of finite fragments. The original independent test mark may lie mostly in the infinite terminal component, and neither alternative has been excluded.

The familiar geometric choices follow from the inherited pointwise critical IR/MMS bound \(G_G(x,y)\le C/(1+|x-y|_\infty)\) and GKS deletion monotonicity. For \(m=|C|\), splitting a correlation row at radius \(m^{1/3}\) gives
\[
\lambda_C\le\sup_{x\in C}\sum_{y\in C}G_H(x,y)
\le C_0m^{2/3}.
\tag{FB15}
\]
The first inequality is the symmetric-matrix row-sum bound, not a claim about an entrywise covariance inverse. The discrete isoperimetric estimate already used in FI, \(|\partial_EC|\ge6m^{2/3}\), then yields
\[
\lambda_C\le C_\partial|\partial_EC|.
\tag{FB16}
\]
The boundary is the entire original lattice boundary of the vertex set, not just a newly queried edge. Replacing \(b_C\) in FB9 by \(\min\{1,C_\partial|\partial_EC|/\Theta_L\}\) gives a boundary/depth version of FB13. Discarding capture in that version gives
\[
E_{\mu_L}\sum_{C\ \mathrm{finite}}
\left(1-\frac{C_\partial|\partial_EC|}{\Theta_L}\right)_+
\rho_G(C)\le\delta_L,
\tag{FB17}
\]
and hence for every deterministic \(A\ge0\),
\[
E_{\mu_L}\rho_G\!\left(
\bigcup_{C\ \mathrm{finite}:\ |\partial_EC|\le A}C
\right)
\le\delta_L+\frac{C_\partial A}{\Theta_L}.
\tag{FB18}
\]
For FB18, on each selected component use \(\nu_C\le L_C+C_\partial A\|w\mathbf1_C\|_2^2\), sum disjoint components, and use \(V\ge\Theta_L\|w\|_2^2\). It does not require \(A<\Theta_L/C_\partial\).

FI17b/c treated first-detachment islands. FB17–FB18 have the same cut/spectral mechanism but cover every final finite fragment, including later descendants of a large first-detachment island. This is a scope extension with the original ancestry retained, not an independent new critical exponent or a proof of the late source-clock bound.

## 4. Disjoint intermediate selection and the separation tree

The finite selected objects in FB9 need not be single terminal components. Let \(U_i\) be any record-measurable family of pairwise disjoint finite vertex sets, each a union of whole terminal components. Define
\[
\nu_i=\sum_{x\in U_i}w_xF_G(x),\quad
v_i=V_H(w\mathbf1_{U_i})=\sum_{C\subseteq U_i}v_C,
\quad L_i=\nu_i-v_i=\sum_{C\subseteq U_i}L_C.
\tag{FB19}
\]
One may choose the weighted aggregate \(\alpha_i=\sum_{C\subseteq U_i}\alpha_Cv_C/v_i\) when \(v_i>0\), with value zero when \(v_i=0\), or any smaller nonnegative number. In particular the earlier conservative choice \(\alpha_i\le\inf_{C\subseteq U_i}\alpha_C\) remains valid. Orthogonal capture and the direct isolated account imply the same FB7 with \(L_i+p\alpha_iv_i\) in place of the component terms. One can take the actual finite matrix norm \(\lambda_i=\|G_H|_{U_i\times U_i}\|\) in FB12–FB13; since the matrix is block diagonal, this equals the largest \(\lambda_C\) among its component blocks. The cardinality and lattice-boundary row-sum estimates also hold for \(U_i\), without a connectivity assumption.

In particular an intermediate component produced by a bridge is a union of its final descendants. Components from the successive splitting tree form a laminar family. Choosing a stopping line—any pairwise disjoint collection of its finite nodes—therefore fits FB19. Summing all nested nodes would not fit FB19 and could overcount the same ordinary test mass arbitrarily many times. The disjointness requirement is substantive.

There is also an exact global ordinary cut account for all bridges, including bridges inside already finite islands. If at query \(k\) a component of the current remaining graph splits into \(U_k,W_k\), define the full original-covariance cross charge
\[
B_k^G=2\sum_{x\in U_k,y\in W_k}w_xw_yG_G(x,y).
\tag{FB20}
\]
Every distinct ordered pair separated in the final graph has exactly one first separating query. That query must be a bridge, and the pair belongs to the two children of that split. Thus
\[
\boxed{
\sum_{k:\ e_k\ \mathrm{bridge}}B_k^G
=V-\sum_{C\ \mathrm{terminal}}V_G(w\mathbf1_C)
\le V-V_H(w)=V\ell.
}
\tag{FB21}
\]
The nonbridge queries contribute no new component split. The second inequality uses \(V_G(w\mathbf1_C)\ge V_H(w\mathbf1_C)\) on every terminal component. All ordered orientations and diagonal terms are correct: the factor two in FB20 counts both orientations, and a diagonal pair is never separated. This identity is stronger bookkeeping than summing a child's cross charge against its entire original complement at every level, which would repeatedly count pairs already separated by an ancestor.

FB21 concerns \(G_G(x,y)\), not the source-inserted ratio at the bridge. It does not upgrade the original loss account to a first-colour response account.

## 5. Exact first-separation formula and the obstruction left by it

Fix original physical marks \(a,b\), one feasible original history, and a fixed ordered target pair \((x,y)\). Let
\[
r^{xy}_{j,k}=
\frac{g_{H_k}(S_{j,k}\triangle x\triangle y)}{g_{H_k}(S_{j,k})},
\tag{FB22}
\]
as in ME2. Denominators are positive on the original law. Let \(s_\beta(x,y)\) be the first query whose deletion separates \(x\) and \(y\) in the remaining graph, with value \(\infty\) if no such query occurs before the original stop. For \(x=y\), it is always infinite.

Before separation the source \(S_{j,k}\triangle x\triangle y\) is feasible, because the two extra marks are in the same connected component. If a queried edge is not their separating bridge, either both original branches remain feasible, or a forbidden original branch has two odd component parities which toggling \(x,y\) in a single piece cannot repair. Its drift coefficient is therefore zero. At the separating bridge there is exactly one feasible original bit for colour \(j\); after that bit the shifted source is infeasible. Hence the next response is zero on every feasible original branch, and the entire pre-query ratio is lost. After separation, shifted feasibility remains impossible under all later deletions. Consequently, pathwise,
\[
\boxed{
\sum_{k<\tau}d^{xy}_{j,k}
=\mathbf1_{\{s_\beta(x,y)<\infty\}}
r^{xy}_{j,s_\beta(x,y)}.
}
\tag{FB23}
\]
The index on the right denotes the state immediately before the separating query. Equivalently, for the original cumulative response,
\[
\mathcal X_j(\beta)
=\sum_{x,y}w_xw_y\,
\mathbf1_{\{s_\beta(x,y)<\infty\}}
\frac{g_{H_s}(S_{j,s}\triangle x\triangle y)}
{g_{H_s}(S_{j,s})}.
\tag{FB24}
\]
This is SE4's extinction formula specialized to a target pair and organized by first separation. It introduces no independently sampled endpoint law and no assumption about a finite expected query count.

At a bridge splitting \(U,W\), the factor in FB24 is the product of SE11's two source-inserted one-mark ratios, with the exact factor \(t^{1-2r_j}\). It need not be bounded above by the corresponding original or residual two-point function. Summing each pair only once solves a multiplicity issue; it leaves this amplification untouched.

The FI23 initial singleton calculation cancels the remaining source normalizer and obtains a factor \(w_z^2\), because the physical first mark is precisely the isolated vertex \(z\). At a later separating bridge, a small child containing the target \(x\) need not contain either original physical mark. FB23 provides no such containment, and a source charge can have propagated far from both its initial label and earlier detached vertices. Thus substituting the late island's target coordinate for the original physical coordinate in FI23 is unjustified. No all-later version of that initial-prefix sum was obtained.

The precise unpaid estimate is still an upper bound on the original mean of FB24's late source-inserted terms in units of \(E_\mu(\ell+q)\), or a separate positive lower bound for the actual capture. FB13 and FB21 do not imply it. They constrain ordinary residual mass and ordinary cut energy in the same original history; ME's four-mark domination averages out that history before comparing marks. Combining these statements on an unproved joint law would change the research problem.

## 6. Critical passage and actual reading

The component algebra and first-separation identity are first finite statements. For the actual critical law, SP/KS already give a finite completed original trace almost surely at every fixed Gaussian scale. Work directly on that record. The infinite remaining graph has one infinite component and finitely many finite components. Each selected finite component, its actual finite covariance matrix, its surviving-edge depth, and its lattice boundary are concrete finite objects. The infinite component's source sums are absolutely convergent. Its finite set of active anchors makes FB5a–FB5c valid directly as shown above; FB13 retains that nonnegative term rather than assigning an infinite-component spectral radius.

Thus FB7–FB21 can be derived directly under the infinite original SP budget, without counting a free outer-box boundary as an actual queried cut. For any finite stopping line the same reasoning applies to its finite nodes. FB23–FB24 hold on each finite trace; target sums are nonnegative and finite at fixed \(w\in\ell^1\) on each feasible prefix. The integrated total is already known finite from KS. No growing-scale truncation rate, uniform integrability assertion, or finite expected query count is added. Gaussian scale limits are taken only after these fixed-real-\(L\) identities.

Fresh complete reading for this contributor: repository `AGENTS.md`; own FI, SE, SP, ME, EP, KS, and RG manuscripts. An initial attempted shorter filename for SE did not exist; a bounded filename search then located the actual manuscript. All seven mathematical files were subsequently displayed in full without truncation. Their exact bytes, line counts, and the successful read scopes are in the companion JSON ledger. No `AGENTS2.md` was read. No primary paper was opened in this task, and the critical localization and IR/MMS inputs retain their predecessors' actual source scopes.

The contributor derived the terminal local account, the combined spectral/depth payment, the disjoint stopping-line extension, and the first-separation bookkeeping. Root then proposed replacing the worst-depth coefficient by the squared residual-source mean \(\alpha_C=\eta_C^2\), including the finite-anchor construction on the infinite component. The contributor checked repeated anchors, both GKS summations, zero denominators, absolute summability, and the resulting mixed budget; derived the original-marginal corollary FB9a–FB9c; and retained the slightly sharper weighted aggregation on a finite stopping line. These are joint contributor inputs. Their mechanisms are explicitly inherited from FI/SP/RG rather than promoted as new macroscopic theorems. Root is not an independent reviewer of this manuscript. The peer intake agent reported that another unit had already proved the same-colour cross-sector killing identity; that possible exploratory route was therefore not included as a new result here. No peer manuscript or that identity is a mathematical dependency of FB1–FB24, and a report of it is not claimed as fresh direct reading.

The first frozen draft is preserved as `p24-cut-fragment-budget-v1.md` in scratch: 18,313 bytes, 241 LF, SHA256 `9cf7f3787595dccd36324209106c542d6afca450b0050bfcadcfa157250e1596`, Git blob `eab04c29c48b11843d1cf0eb489353e1b32b9f1c`. Its original ledger is also preserved. The current ledger records the revision and new identities; the older freeze is not described as containing this mean-accessibility refinement.

No numerical diagnostic, old regression, external communication, repository mutation, or Git operation was performed by this contributor. No full literature-priority audit or formal proof-assistant verification is claimed. The all-late source-response payment and every original O1–O5 obligation remain open.
