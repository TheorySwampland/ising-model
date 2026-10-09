# Complete physical-quotient posterior control and source-law indistinguishability

Unit Ising 3.3.3. Author: root. Date: 2026-10-09 UTC. Status: author candidate requiring complete nonauthor review. This joins the separately reviewed PTA denominator reduction and NCS all-degree numerator theorem, and improves the denominator step using the full source moment hierarchy. No ancestor is edited. A review of this composition is not an additional review of its reviewer's own ancestor.

## 1. Exact experiment and result

Use the original zero-field free critical nearest-neighbor cubic Ising state and its independent replica. At each radius retain the complete original Gaussian source \(w_R(x)=\exp(-|x|^2/(2R^2))\), its spin sum \(X\), replica \(X'\), and original variance \(V=EX^2>0\). Under the original allocation law \(\mu\), set
\[
q=\sigma\tau,\qquad d=E(XX'/V\mid q),\qquad m=E(X^2/V\mid q),\qquad h_o=d,\quad h_e=m-1.
\tag{FQP1}
\]
The observation is exactly PAI's physical quotient. For each copied coordinate \(i=(j,u)\), at site \(x_i=(s_j,u)\), observe
\[
Y_i=\sqrt{\rho_i}\sigma_{x_i}+N_i,\quad Y'_i=\sqrt{\rho_i}\tau_{x_i}+N'_i,\quad
Z_i=(|Y_i|,|Y'_i|,\operatorname{sgn}(Y_i)\operatorname{sgn}(Y'_i)),
\]
\[
\rho_{j,u}=\alpha_j\zeta_R(u)/\Lambda_R,\qquad \zeta_R(u)=e^{-|u|^2/(2R^2)},\qquad S_2=\sum_j\alpha_j^2.
\tag{FQP2}
\]
All Gaussian noises are independent. There are finitely many ordered planes at each R, each with all countably many sites; heights and physical sites may repeat. \(\Lambda_R\) is the complete-Gaussian plane norm calibrated by PC. All magnitudes, signs and any original independent height metadata belong to the complete output sigma field \(\mathcal Z\). Define
\[
d_Z=E(d\mid\mathcal Z),\quad m_Z=E(m\mid\mathcal Z),\qquad J_o=Ed_Z^2,\quad J_e=E(m_Z-1)^2.
\tag{FQP3}
\]
All expectations use the actual spin/noise law and original normalization. On the same SQ used by QT/PC, for \(S_{2,R}^2=o(\log R)\),
\[
\boxed{\quad J_o\le R^{-1/4+o(1)},\qquad J_e\le R^{-1/2+o(1)}.\quad}
\tag{FQP4}
\]
The bounds are uniform in ordered heights, with no degree restriction. In particular the original fixed-strength NDT schedule, \(S_2^2=O_\alpha(\log\log R)\), satisfies the condition. This upper theorem itself does not assume a vanishing deficit. Any conditional reconstruction use retains its additional hypotheses. FQP4 concerns the quotient, not the raw ordered pair of physical records.

## 2. Source moments strengthen PTA's denominator estimate

DL's repeated-label Wick inequality gives \(EX^{2k}\le(2k-1)!!V^k\) for every integer \(k\ge1\). For every even integer \(p\ge4\), replica independence and conditional Jensen imply
\[
\|d\|_p\le\|X\|_p^2/V\le p,\qquad
\|m-1\|_p\le\|X\|_{2p}^2/V+1\le2p+1\le3p.
\tag{FQP5}
\]
Indeed \((p-1)!!\le p^{p/2}\) and \((2p-1)!!\le(2p)^p\). Nonnegative source weights permit the moment sums; formal repetitions are retained. The inequalities pass from finite free graphs to each fixed summable source in the original free state. Also \(Ed^2\le1\) and \(E(m-1)^2\le2\), as in PTA5. No pointwise scale-uniform source bound is used.

At fixed R keep the complete magnitude record \(\mathcal M\), but initially only a finite set I of quotient signs \(\xi_i\). PAI/MQ show that \(\mathcal M\) is independent of the entire latent fields; conditionally on it the copied channel is a product BSC of biases \(\theta_i=\tanh(\sqrt{\rho_i}|Y_i|)\tanh(\sqrt{\rho_i}|Y'_i|)\). Let \(\nu_I\) consist of the actual full magnitude law and independent uniform reference signs on I. Put
\[
L_I=\prod_{i\in I}(1+\theta_i\xi_iq_{x_i}),\quad f_I=E_\mu L_I,\quad n_{h,I}=E_\mu(hL_I),\quad N_{h,I}=E_{\nu_I}n_{h,I}^2.
\tag{FQP6}
\]
Here \(f_I\nu_I\) is the actual finite-sign output probability, \(f_I>0\) almost surely, and \(n_{h,I}/f_I=E(h\mid\mathcal M,\xi_I)\). Repeated physical sites cause no exception. The additional magnitudes do not tilt the prior. On the actual output event \(B_a=\{f_I<a\}\), \(P(B_a)\le a\). As in PTA6, conditional Jensen gives for \(0<a\le1\)
\[
J_{h,I}\le N_{h,I}/a+E[h^2 1_{B_a}]
\le N_{h,I}/a+9p^2a^{1-2/p}.
\tag{FQP7}
\]
The last expectation is under the original joint experiment, not the reference-sign measure. Hölder and FQP5 justify the second inequality even though \(B_a\) depends on the observations.

Put \(L=\log(1/a)\) and choose the even integer \(p=2\lceil\max(2,L)\rceil\). Then \(a^{-2/p}\le e\) and \(p\le2(L+2)\), so \(9p^2e\le144e(1+L)^2<400(1+L)^2\). Consequently
\[
J_{h,I}\le N_{h,I}/a+400a(1+\log(1/a))^2.
\tag{FQP8}
\]
For \(0<N\le1\), choose \(a=\sqrt N/(1+\log(1/N))\). The inequality \(1+\log(1/a)\le\frac32(1+\log(1/N))\) then yields
\[
\boxed{\quad J_{h,I}\le1000\sqrt{N_{h,I}}\bigl(1+\log_+(1/N_{h,I})\bigr).\quad}
\tag{FQP9}
\]
The right side is defined to be zero at N=0; the finite posterior then vanishes. For N>1, \(J_{h,I}\le2\) proves the same inequality. Thus no smallness premise on N is needed to state the bound. The useful improvement is its square-root power with one logarithm. PTA's separately proved cubic-root bound remains valid.

## 3. Exact numerator matching and complete observers

PTA8 identifies, by conditional Parseval followed by independent actual magnitude averaging,
\[
N_{h,I}=\sum_{S\subset I}\bar e_S[E_\mu(hq_{x_S})]^2,\qquad
\bar e_i=E\theta_i^2=b(\rho_i)^2\le\rho_i^2.
\tag{FQP10}
\]
NCS2 is this same quantity, original source, copied index set and variance V. No conditional channel is replaced pointwise by its average. At fixed R, \(\sum_i\bar e_i<\infty\) and the full nonnegative sum \(N_h\) is finite by PTA's elementary product bound. Increasing finite sign sets while retaining all magnitudes gives \(J_{h,I}\to J_h\) by the physical \(L^2\) conditional-expectation martingale theorem, and \(N_{h,I}\uparrow N_h\). Continuity of the right side of FQP9, including at zero and one, proves
\[
J_h\le1000\sqrt{N_h}\bigl(1+\log_+(1/N_h)\bigr).
\tag{FQP11}
\]
No infinite reference density or infinite Gram inverse is assumed. First pass finite spin-moment inequalities through free outer boxes, restore the fixed summable Gaussian source with its observation normalization already fixed, then exhaust the observer. The moments in FQP5 pass in the same order; no convergence of allocation conditional disintegrations is presumed.

NCS6 and NCS14–16 apply to FQP10 and give \(N_o\le R^{-1/2+o(1)}\), \(N_e\le R^{-1+o(1)}\) under the stated \(S_2\) condition. FQP11 proves FQP4. To interpret these rates when the actual numerator is much smaller than its envelope, \(\sqrt x(1+\log(1/x))\) is increasing on \((0,e^{-1})\); evaluate it on an eventual small upper envelope. No lower bound on \(N_h\) is needed.

For random original height metadata, first condition on the ordered list. Every estimate is uniform in that deterministic list with its fixed strength budget, so average afterward. Source-law normalization remains one for each list. Coincident sites retain separate noises and formal labels. Heights are independent of the fields and noises, and are not selected by observed values or reweighted by source endpoints.

## 4. Original source-biased output laws and a binary label

Replica exchange symmetry and \(|XX'|\le(X^2+X'^2)/2\) give \(|d|\le m\), \(m\ge0\), \(Em=1\), \(Ed=0\). Therefore \(m\pm d=E[(X\pm X')^2/(2V)\mid q]\) are probability densities relative to \(\mu\). Apply the same physical quotient kernel to them and denote the outputs by \(P_Z^\pm\). Let \(P_Z\) be the original output law and \(\overline P_Z=(P_Z^++P_Z^-)/2\). Conditional expectation gives
\[
\frac{dP_Z^\pm}{dP_Z}=m_Z\pm d_Z,\qquad \frac{d\overline P_Z}{dP_Z}=m_Z.
\tag{FQP12}
\]
These identities remain valid on the infinite output sigma field without an independent-sign reference density there. They are the pushforwards of the original source densities through the original channel. They are not the raw output of a changed Ising domain or a replacement allocation law with newly defined source insertions.

With TV defined as half the integral absolute density difference, Cauchy–Schwarz yields
\[
\|\overline P_Z-P_Z\|_{\rm TV}\le\tfrac12\sqrt{J_e},\qquad
\|P_Z^\pm-P_Z\|_{\rm TV}\le\tfrac12(\sqrt{J_e}+\sqrt{J_o}),\qquad
\|P_Z^+-P_Z^-\|_{\rm TV}\le\sqrt{J_o}.
\tag{FQP13}
\]
Under FQP4 these rates are respectively \(R^{-1/4+o(1)}\), \(R^{-1/8+o(1)}\), and \(R^{-1/8+o(1)}\). Arbitrary subsequent measurable processing of the complete quotient preserves the bounds.

Equivalently, define an equiprobable source label \(B\in\{-1,1\}\) whose conditional allocation law is \((m+Bd)\mu\), followed by the same quotient channel. This specifies a two-source experiment; B is not asserted to be the sign of the physical spin sum. Its output law is \(\overline P_Z\), and its posterior mean is \(d_Z/m_Z\), defined to be zero where \(m_Z=0\). Then
\[
\Theta_Z:=E_{\overline P_Z}(E[B\mid\mathcal Z])^2
=E_{P_Z}\frac{d_Z^2}{m_Z}\le2(J_o+J_e).
\tag{FQP14}
\]
On \(m_Z\ge1/2\), the integrand is at most \(2d_Z^2\). On the complement it is at most \(m_Z\le1/2\), because \(|d_Z|\le m_Z\); and \(P_Z(m_Z<1/2)\le4J_e\). At \(m_Z=0\) both numerator and density vanish. This proves the inequality, including the zero-density case. Consequently \(\Theta_Z\le R^{-1/4+o(1)}\). Mutual information in natural logarithms also satisfies \(I(B;\mathcal Z)\le\Theta_Z\): \(\log x\le x-1\) bounds each binary posterior KL from the uniform prior by its chi-square divergence, \((d_Z/m_Z)^2\). These claims concern only this specified source label.

## 5. Closed interface and remaining obligations

PTA's historical all-degree numerator-tail frontier is paid at these physical plane budgets by the separately reviewed NCS theorem. FQP closes its passage to the complete posterior and strengthens the denominator rate by the full source moment hierarchy. No magnitude cutoff or degree ceiling is needed. The coefficient-cap summation mechanism belongs to NCS, its connected Gaussian comparison and determinant formulas to DL, the physical kernel to PAI, and the same-SQ source/plane estimates to QT/PC. FQP8–11 and the explicit source-law consequences are the additions here.

For clarity, conditional on magnitudes, the actual BSC retains the allocation FKG interface of WA6, including distinct coordinate strengths. Thus finite observers satisfy \(0\le J_o-J_e\le\delta\) conditional on magnitudes. Averaging magnitudes and taking the same \(L^2\) observer limit preserves this inequality. The retained deficit in this complete quotient is consequently at most \(J_o\to0\). This supplies no positive lower bound on the original \(\delta\), since that comparison points in the other direction.

This result does not reconstruct the raw paired physical output from its quotient or show that raw reconstruction survives discarded coordinatewise orientations. It does not prove WA0's uniform \(Kt^2A\) bound for every normalized BSC, remove SFN's small-source-correlation or extreme-odds remainders, or establish a native positive information floor in this quotient. No all-real-mesh pure-power unique non-Gaussian field, OS conjunction, separated smooth kernels or full Möbius covariance follows from these upper bounds. The original problem remains open.

## 6. Roles, reading and execution

Root fully read PTA228 and authored its separate complete nonauthor review; root fully read NCS185 and its complete nonauthor review143 before this composition. Root had supplied research questions/navigation, but no PTA or NCS proof steps. DL260 and PAI206 complete reads are retained from the just-completed PTA review; QT1–107 and PC1–135 retain their selected scope, and MQ224 with its review135 retain full scope. WA377 was previously fully read, and the FQP-relevant WA1–8 interface was read again. No new complete audit of every primary ancestor is claimed. Exact sources, review statuses and roles are bound in the companion ledger.

The prospective reviewer transport_review authored NCS and independently prepared by reading PTA/NCS/PAI. Before this draft, the reviewer flagged only interface boundaries: actual/reference laws, infinite observers, metadata, raw-output scope and normalization. No moment refinement, binary-label bound or composition proof was supplied. That contact is disclosed rather than described as blind. NCS's own nonauthor reviewer remains new_unit_intake; this new review cannot add a self-review vote.

There were zero mathematical programs, scans, symbolic checkers or test replays. A first file-writing tool invocation failed JavaScript string parsing before creating any file; no mathematical code ran. Only copying, hashing and freeze metadata use Python, through uv. Finite numerical success is not evidence for the complete-observer theorem.
