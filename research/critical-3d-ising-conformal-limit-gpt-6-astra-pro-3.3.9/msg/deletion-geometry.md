# Deletion geometry handoff

Date: 2026-10-09, Asia/Shanghai. Unit **Ising 3.3.9**, batch 4.
Author branch: `deletion_geometry`.

## Frozen manuscript

[deletion-geometry.md](../work/deletion-geometry.md), DG1--33:

* SHA-256: `fe1b25afb57a59fbc2b7762742fbbfd199d15e9a566b7ecc82315dd887cb2c7b`.
* Git blob: `6588e76bc55a0061e3d1ac96c1085ee57b11a698`.
* UTF-8 bytes: 25,881.

The frozen manuscript incorporates root-requested notation and scope corrections: all inline math delimiters are paired, DG29 restores the missing spacing commands, Section 3 explicitly restricts the outer graph to the original finite free lattice restriction, and DG5 assigns the common weight to each distinguishable coloring before recovering the binomial multiplicity. Its displayed mathematical formulas are unchanged apart from the two spacing commands. The manuscript is an author result pending independent full review. It has not been committed or posted by this branch. No existing unit file or other unit file was changed. The manuscript and this handoff are the only new repository files written by the branch.

## Main result

The original-pair source-plus-vacuum component has the exact finite occupation law
\[
Q(z\in K)=F_z^2/V,\qquad F=Gw.
\]
The elementary same-total-current switching proof retains repeated marks. It was independently rederived by root after the first progress message.

Consequently
\[
J_H=E_Qp(K)=\frac{\sum_z w_zF_z^3}{V^2},\qquad
E_QW_K=\frac{\sum_z w_zF_z^2}{V}.
\]
For the original smooth positive critical source, uniformly over all real large \(N\) and genuine finite outer graphs containing a sufficiently deep fixed-ratio box,
\[
J_H\asymp_f\chi_N/N^3\le C_f/N,
\qquad E_QW_K/\sqrt V\asymp_f\sqrt{\chi_N/N^3}\le C_f/\sqrt N.
\]
The lower estimates use Jensen with weights \(w/W\), while upper estimates use the reviewed batch-3 variance comparison and sliding susceptibility bound. No exponent or good-scale restriction is used. Thus a positive original covariance-mass fraction inside this current component is ruled out at scale, even though the critical fourth amplitude is still unknown. The upper bounds also apply to the first-current component.

Nearest-neighbor connectedness adds a stronger tube exclusion:
\[
E_Qp(K^{[r]})\le C_f(r^2\chi_N/N^3+r^3/N^3).
\]
For every \(r=o(\sqrt N)\), the right side tends to zero. The proof uses an actual path segment of length at least \(r\) inside a ball, or the original source mark in that ball; it avoids a volume-only \(r^3\) loss. No pressure identity is asserted for the padded set.

## Exact remaining response

For deterministic \(A\), write
\[
\operatorname{Dir}(A)=V_H(w)-V_H(w1_{A^c}),\quad
\operatorname{Rem}(A)=V_H(w1_{A^c})-V_{H\setminus A}(w).
\]
Both are nonnegative. The complete-current identity becomes
\[
K_4/2=E_Q\operatorname{Dir}(K)/V+E_Q\operatorname{Rem}(K)/V,
\quad J_H\le E_Q\operatorname{Dir}(K)/V\le2J_H.
\]
Thus the direct-source term is asymptotically negligible. The non-Gaussian amplitude, if positive, must be supplied by the covariance change among surviving source vertices caused by removing the component's graph couplings.

For real \(h=t/\sqrt V\), put
\[
r_A=\frac{L_{H\setminus A}(h;w)}{L_H(h;w1_{A^c})}.
\]
Nonnegative-field covariance domination gives the deterministic source-erasure bound
\[
0\le\log\frac{L_H(h;w)}{L_H(h;w1_{A^c})}
\le h^2\operatorname{Dir}(A)/2.
\]
Together with the credited full deletion identity, it yields
\[
0\le1-\operatorname{Var}_h(M)/V-E_Q(1-r_K^2)
\le2t^2J_H.
\]
The first-current counterpart is
\[
0\le B_1(h)/V-E_{\nu_0}(1-r_T)\le t^2J_H.
\]
No lower bound of positive constant order for the complement term was found.

## Important failed capacity step

Root proposed checking whether a Gaussian predictor could lower-bound free graph deletion. The sign check refuted this step before adoption. DSS and total variance give
\[
V-V_{H\setminus A}=\operatorname{Var}(E[M\mid\sigma_A])-\mathcal A(A),
\qquad
\mathcal A(A)=V_{H\setminus A}-E\operatorname{Var}(M\mid\sigma_A)\ge0.
\]
Although
\(\operatorname{Var}(E[M\mid\sigma_A])\ge F_A^TG_A^{-1}F_A\),
this does not lower-bound deletion. With one dimer, \(\tanh J=1/2\), weights \((1,1)\), and one deleted vertex, the deletion is \(2\) while the predictor is \(9/4\), with the subtraction \(1/4\). If only the surviving vertex has source weight one, the deletion is zero and the predictor is \(1/4\). This is a finite obstruction to the comparison, not a claim about critical cubic capacity.

The DSS arbitrary-field scope is necessary because conditioning on \(\sigma_A\) creates mixed boundary fields. Its Corollary 1.3 statement and full deduction were freshly reopened; its main theorem's earlier unit audit is inherited.

## Two-point occupation for root's further route

The exact same-total-current switching formula is
\[
Q(z,t\in K)=V^{-1}\sum_{a,b}w_aw_bG_{az}G_{bz}
P^{az,bz}(z\leftrightarrow t).
\]
A second switch along \(b\to t\) retains an all-four-connected indicator under \((abzt,zt)\). Dropping that indicator and using Lebowitz gives
\[
Q(z,t\in K)\le G_{zt}^2+2G_{zt}F_zF_t/V,
\qquad
Q(z,t\in K)\le\min(F_z^2,F_t^2)/V.
\]
The residual \(G_{zt}^2\) has not been removed. Root independently pursues more refined two-point/capacity control; no assertion from that ongoing route is used by this manuscript.

## Read and source boundary

Full reads: root AGENTS (not AGENTS2), own ENTRY/problem/input README, own ghost-response and magnetic-cluster. Own boundary-scale Sections 1--4 were read for the adopted scale input. No old checker was rerun. No new executable test was needed for these analytic identities; the finite dimer arithmetic is displayed exactly.

Fresh primary reads relevant to the proof:

* Aizenman, [arXiv:2112.04248v3](https://arxiv.org/pdf/2112.04248), Lemma 5.3, equations (5.8)--(5.13), current switching setup. Retrieval refs `turn149view0`, `turn151view0`, `turn163view0`. Finite special switching is proved directly in the manuscript.
* Aizenman--Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/pdf/1912.07973v4), Proposition 5.1 and implication (5.4), reopened for scope. Retrieval refs `turn149view1`, `turn151view1`. Sliding-scale proof remains the previously reviewed unit reconstruction; no second full-proof audit is claimed.
* Ding--Song--Sun, [arXiv:2107.09243v3](https://arxiv.org/pdf/2107.09243v3), Corollary 1.3 and complete Section 3 deduction, with arbitrary real external fields. Retrieval refs `turn162view0`, `turn163view1`. The main Theorem 1.1 proof remains the earlier unit audit.

The complete peer Ising 3.3.4 source-prior-localization-batch21 was read at commit `e8976f96589cc0e1b0c1a08493aaf17ca8022faf`, blob `db2694e4501e952f2ca0040b5a9801267053cbd4`. It has a specified H-envelope and full Gaussian source. It was useful context for distinguishing its selected response law from the present complete-component law; no conclusion or unread ancestor is a premise here. Ising 3.3.6 sixth-order source-tensor work was not read or adopted by this branch.

Root should open any subagent web source before citing it directly in the final chat. The repository proof links and source/version boundary are complete independently of web retrieval identifiers.
