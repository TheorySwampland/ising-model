# P22: actual stopped-pool energy trial and the retained-potential obstruction

2026-10-08 UTC. Ising 3.3.1. Author: p21_energy, continuing the P22 task. Repository baseline: P21 content 8528b01dc9eab3e9e5f56adfef6a84b0090574fc and receipt c28f45f1520154b881a02c5977641a8b776c82d5. Only this scratch research record and its observed-source JSON were written.

This memo does **not** supply a scale-uniform lower bound for SP18's capture mean. Its finite lemma is an operational Cauchy–Schwarz trial with an explicitly justified denominator bound. It is not proposed as an independent new macroscopic theorem or as a replacement for the missing positive input. The source geometry and the actual self-deletion both remain visible. No claim about O1–O5 is closed.

## 1. The original law and a legal trial

First let \(G\) be a finite free, zero-field ferromagnetic graph of maximum degree \(\Delta_*\), with finite present couplings \(0<J_e<\infty\) satisfying \(\tanh J_e\ge t_*>0\). Take \(0\ne w\ge0\), and set

\[
V=w^{\mathsf T}G_Gw,\qquad F(z)=(G_Gw)(z).
\]

The law \(\mu\) is exactly SP2: choose the ordered pair with weight \(w_aw_bG_G(a,b)/V\), take that sourced current and an independent vacuum current, and run the simultaneous two-parity stopping rule. Its record is \(\beta\), actual graph is \(H_\beta=G\setminus F_\beta\), exposed core is \(A_\beta\), and active pool is

\[
D_\beta=\{z:\deg_{H_\beta}(z)>0\}
\cap[A_\beta\cup V(F_\beta)].
\]

Here \(V(F_\beta)\) denotes edge endpoints and is not the scalar source variance. Write \(F_\beta^{\rm pot}(z)=(G_{H_\beta}w)(z)\) for the actual retained potential, to avoid that notation conflict.

For an experiment-independent finite window \(U\), define the record-measurable nonnegative vector

\[
a_\beta(z)=\mathbf1_{\{z\in D_\beta\cap U\}}F_\beta^{\rm pot}(z),
\quad
S_\beta=\sum_{z\in D_\beta\cap U}F_\beta^{\rm pot}(z)^2,
\quad
T_\beta=V_{H_\beta}(a_\beta).
\tag{EP1}
\]

Every coefficient is determined by the parity record, the fixed source, and its actual covariance matrix. No sampled residual current or residual spin configuration is read to choose the vector. The coefficients need not have a scale-uniform envelope by \(w\).

Since \(C_{H_\beta}(w,a_\beta)=S_\beta\), SP14 gives the pointwise trial bound

\[
q_\beta\ge\frac{S_\beta^2}{V T_\beta}.
\]

The quotient is zero if \(T_\beta=0\). In fact \(T_\beta\ge S_\beta\) by GKS and the unit spin diagonal, so that branch also has \(S_\beta=0\). Cauchy–Schwarz on the original probability space yields

\[
\boxed{
E_\mu q_\beta\ge
\frac{(E_\mu S_\beta)^2}{V\,E_\mu T_\beta}.}
\tag{EP2}
\]

This is elementary optimization of a specific legal SP trial, not an independent geometric theorem.

## 2. What the complete-component estimate can and cannot pay

Let \(K\) be the complete marked positive component of the **same** original sourced-plus-vacuum currents. The finite one- and two-visit identities adopted in source-cluster-capacity-and-deletion.md, equation (3), are

\[
P_\mu(u\in K)=F(u)^2/V,\qquad
P_\mu(u,v\in K)\le 2G_G(u,v)F(u)F(v)/V.
\tag{EP3}
\]

They retain diagonal terms and repeated source labels. This memo inherits that note's checked finite-current input; it does not assert a new audit of its whole primary ancestry.

SP3 implies only

\[
D_\beta\subseteq\mathcal N_1(A_\beta)
\subseteq\mathcal N_1(K).
\tag{EP4}
\]

It does not imply \(D_\beta=K\), nor give a lower bound for active-pool visits. Let \(B_*=\Delta_*+1\). For each \(z,y\),

\[
\begin{aligned}
P_\mu(z,y\in D_\beta)
&\le\sum_{u\in\mathcal N_1(z),\,v\in\mathcal N_1(y)}
P_\mu(u,v\in K)\\
&\le \frac{2B_*^2t_*^{-4}}{V}
G_G(z,y)F(z)F(y).
\end{aligned}
\tag{EP5}
\]

For the last step, GKS along at most one edge at each endpoint gives
\(G_G(u,v)\le t_*^{-2}G_G(z,y)\),
\(F(u)\le t_*^{-1}F(z)\), and
\(F(v)\le t_*^{-1}F(y)\).
These inequalities include coincident vertices. Neither a lower comparison of visitation probabilities nor a covariance inverse is used.

Put

\[
\mathcal B_F(U)=
\sum_{z,y\in U}G_G(z,y)^2F(z)^2F(y)^2,
\qquad C_*=2B_*^2t_*^{-4}.
\]

The actual covariance and potential are entrywise bounded above by their original values. Consequently EP5 gives

\[
E_\mu T_\beta
\le\frac{C_*}{V}\mathcal B_F(U),\qquad
\boxed{
E_\mu q_\beta\ge
\frac{(E_\mu S_\beta)^2}{C_*\mathcal B_F(U)}.}
\tag{EP6}
\]

A zero deterministic denominator has zero numerator and is assigned the zero bound. In the critical Gaussian application it is positive for any nonempty window.

This is the only transfer from the complete component made here: an **upper bound for an unnormalized trial denominator**, proved using a neighborhood inclusion and a union bound. The mass in the numerator is still the actual \(D_\beta\) potential mass. A complete-\(K\) occupation lower bound cannot be put into that numerator. Nor does an upper bound for \(T_\beta\) make a normalized positive measure of useful mass appear on \(D_\beta\).

## 3. The exact geometry/potential split and the cost of the available budget

Define two original-law quantities

\[
\mathcal A_U=
E_\mu\sum_{z\in D_\beta\cap U}F(z)^2,
\quad
\mathcal L_U=
E_\mu\sum_{z\in D_\beta\cap U}
[F(z)^2-F_\beta^{\rm pot}(z)^2].
\]

Then

\[
E_\mu S_\beta=\mathcal A_U-\mathcal L_U.
\tag{EP7}
\]

The first term asks for weighted occupation of the actual stopped pool; the second asks whether that same record's pool retains its bulk potential. They are not supplied by the analogous complete-\(K\) first moment.

If \(b_U=\inf_{z\in U}w_z>0\) and \(M_U=\sup_{z\in U}F(z)\), the already proved SP query-loss budget does give

\[
\begin{aligned}
\mathcal L_U
&\le \frac{2M_U}{b_U}
E_\mu\sum_z w_z[F(z)-F_\beta^{\rm pot}(z)]\\
&=\frac{2M_U}{b_U}\,V E_\mu\ell_\beta
\le\frac{2M_U}{b_U}\,V\delta .
\end{aligned}
\tag{EP8}
\]

This uses nonnegative entries and a displayed coefficient envelope, not Loewner monotonicity. It is valid for the adaptive pool because the positive sum is enlarged before applying the scalar budget. Combining with EP6 gives the legitimate but potentially expensive bound

\[
E_\mu q_\beta\ge
\frac{[\mathcal A_U-(2M_U/b_U)V\delta]_+^2}
{C_*\mathcal B_F(U)}.
\tag{EP9}
\]

EP8 does not turn a vanishing \(\delta_L\) into a negligible *relative* potential loss without its scale factors.

For example, consider the Gaussian source on a scale class with the explicit premises
\(U_L\subseteq[-C_U L,C_U L]^3\) for fixed \(C_U\),
\(|U_L|\asymp L^3\), \(F\le C\chi_{8L}\) on \(U_L\), and \(V_L\asymp L^3\chi_{8L}\). The window location gives both \(\operatorname{diam}U_L=O(L)\) and \(b_{U_L}\ge e^{-3C_U^2/2}>0\). Write
\(\mathfrak b_L=\sum_{|z|\le C'L}G(z)^2\).
Then
\[
\mathcal B_F(U_L)\le C L^3\chi_{8L}^4\mathfrak b_L.
\tag{EP10}
\]
If one actually proved \(E S_\beta\ge c\chi_{8L}^3\), EP6 would give
\[
E q_\beta\ge c'\frac{\chi_{8L}^2}{L^3\mathfrak b_L}.
\tag{EP11}
\]
Both the retained-mass premise and an adequate bound on the ratio are required. A strict envelope exponent above \(3/2\) can pay the latter bubble cost under the conditional normalized-envelope premises of [source-cluster-capacity-and-deletion.md](source-cluster-capacity-and-deletion.md), §1; the endpoint \(3/2\) estimate may retain a logarithm. This memo supplies neither a new all-scale strict envelope nor the retained-mass lower bound.

If instead only \(\mathcal A_{U_L}\ge c\chi_{8L}^3\) were known, EP8 would cost order \(L^3\chi_{8L}^2\delta_L\). Its relative cost is order \(L^3\delta_L/\chi_{8L}\), not simply order \(\delta_L\). An unspecified sequence \(\delta_L\to0\) does not pay it. This is the concrete failure of contracting the bulk deletion budget against this adaptive boundary trial.

## 4. A paid microscopic contribution, with its size made explicit

Repeated physical labels produce an exactly computable contribution. If \(a=b=z\), the stopping trace is empty, \(H_\beta=G\), and \(D_\beta=\{z\}\) whenever \(z\) has positive degree. Thus

\[
E_\mu[q_\beta;\ a=b]
=\frac1{V^2}
\sum_{\deg_G(z)>0}w_z^2 F(z)^2.
\tag{EP12}
\]

If every source site has positive degree, this is \(\sum_z\rho(z)^2\), where \(\rho(z)=w_zF(z)/V\) is the first physical mark marginal. It is a genuine actual-graph lower bound, but a microscopic collision contribution, not the desired macroscopic certificate. The original two-pair collision identity already gives \(\delta\ge\sum_z\rho(z)^2\) directly by the event that their first physical marks agree; no new scalar deficit theorem is claimed.

For the original translation-invariant critical covariance and \(w_L(z)=e^{-|z|^2/(2L^2)}\), the term in EP12 is of order \(L^{-3}\), uniformly for large real \(L\). Here is a direct justification that uses no critical exponent. The even covariance is positive definite, so it has a finite positive Fourier spectral measure. The discrete Gaussian has nonnegative Fourier transform by Poisson summation. Hence their convolution satisfies \(F_L(z)\le F_L(0)\). Evenness also gives
\[
F_L(z)=w_L(z)\sum_xG(x)w_L(x)
\cosh(z\cdot x/L^2)\ge w_L(z)F_L(0).
\]
Therefore
\[
F_L(0)\sum_z w_L(z)^2
\le V_L\le F_L(0)\sum_z w_L(z).
\]
Both Gaussian sums are of order \(L^3\). It follows that
\(\rho_L(z)\le C L^{-3}w_L(z)\), so \(\sum\rho_L^2\le C L^{-3}\).
For one sufficiently large fixed \(R\), the same Gaussian tail estimate puts at least half of the marginal mass in \([-RL,RL]^3\). Cauchy–Schwarz on that box yields \(\sum\rho_L^2\ge cL^{-3}\).

This is precisely why proving a positive mean at each finite scale is insufficient. The computation concerns the repeated branch only; it does not upper-bound the full \(E_\mu q_\beta\).

## 5. Attempts that did not supply a further lower bound

The charged/odd geometry puts both marks in a connected exposed core. It does not put a low-energy mass on the surviving active pool. Boundary-neighbor observations can use queried double-even anchors, but their padding was already paid by SP16. Replacing the active pool by all of \(K\), or by all neighbors of \(K\), would create a new observation set and invalidly change the required numerator.

A deterministic exterior-boundary approach likewise did not close the estimate: an exterior neighbor of the core is either an active queried endpoint or is adjacent in the actual graph to an active core vertex, provided that exterior neighbor has a surviving edge. This is a local geometric observation, not a scale-uniform lower bound on its source potential or covariance energy. No global capacity comparison is claimed from it. Previously established radial-path and diffuse-GKS limitations remain applicable; this memo does not repackage another thin-path example.

The first source-response extinction budget supplied by the retention task is also not substituted into \(E S_\beta\). Its intermediate source-weighted potentials can exceed ordinary potentials by inverse source correlations. For example, for an even source set \(A=\{b,u\}\),
\[
\sum_xw_x\frac{G_B(A\triangle\{u,x\})}{G_B(A)}
=\frac{(G_Bw)(b)}{G_B(b,u)}.
\]
There is no uniform comparison to \((G_Bw)(u)\). The retention task handles that clock and its own obstruction independently; the present memo adopts no unproved comparison between its accumulated response and terminal capture.

Root identified a specifically three-dimensional geometric direction for a later batch: after a finite queried edge set is removed from \(\mathbb Z^3\), any bridge in the remaining graph cuts off at least one finite component \(U\), and \(\partial_EU\subseteq F\cup\{e\}\). This follows from the fact that deleting finitely many lattice edges leaves at most one infinite component. Since queried edges touch the exposed core, that finite cut has a core record. The missing estimate is still quantitative: its source-normalizer amplification has not been paid into the terminal actual-graph pool energy or the bulk deletion loss. One-endedness alone supplies no positive capture floor.

The most specific unpaid lower input for this trial is therefore a retained active-potential mass of the needed order under the true stopping law, together with an adequate deterministic bubble ratio. Obtaining only a full-component first moment, only a large total source-response clock, or only a scalar small bulk loss does not establish that input. No unconditional scale-uniform capture lower bound was found in this subtask.

## 6. Passage, reading, and contribution scope

EP1–EP9 are finite identities/inequalities. For a fixed real Gaussian scale and a fixed finite window, the inherited SP fixed-source complete-record passage applies. The set membership and degree tests stabilize for each finite record. The actual potentials converge under a fixed finite deletion; Gaussian \(\ell^1\) tails control their source cutoff uniformly by \(G\le1\). The trial numerator and denominator are bounded at that fixed scale by their full-graph deterministic finite sums, while \(q_\beta\le1\). This passes the displayed bounds without a growing-scale localization rate. The real-scale limit is taken only afterward. EP12's critical calculation is directly in the resulting translation-invariant full-source law.

Fresh P22 reading: final SP in full; AB1–AB12/first 165 LF, with the opening 27 LF reread after an aggregate output truncation; P20 residual-positive-transport.md in full; source-cluster-capacity-and-deletion.md first 128 LF including its exact two-visit equation (3); source-domain-confinement.md LF340–530 plus bounded heading/TG36 searches. Earlier P21 full readings are inherited and are not mislabeled as fresh full audits here. The SP ending was separately reread to repair the same initial aggregate truncation.

Exploratory web searches yielded no adopted new theorem. Aizenman's arXiv:2112.04248v3 was opened at the introduction and located passages on the 3D open problem, section 11(1), and the intersection discussion near (10.4)–(10.8). This was a bounded orientation read, not a full-paper audit or a new premise of EP1–EP12. No numerical fixture or prior diagnostic was rerun.

The trial, neighborhood denominator calculation, explicit scale accounting and repeated-source calibration were developed by p21_energy. Root requested this bounded research record after the lower-bound attempts did not close. Peer review should classify EP2 as a Cauchy–Schwarz operation within SP, and EP5–EP9 as justified operational estimates rather than a new positive critical theorem. All O1–O5 remain open.
