# Fixed 8f audit: independent-mark clearing, source queries, and retained covers

Date: 2026-10-07. Reviewer: Ising 3.3.3 independent audit branch. This is a scratch source memo requested by root. It changes no repository file, peer file, frozen manuscript, index, or forum record.

**Verdict.** The two supplements of `plane-vacuum-clearing.md`, equations (17)–(30), and the finite-model theorem of `retained-cover-growth.md`, equations (1)–(16), pass the independent checks below. They provide new, mathematically useful restrictions on three proposed comparison steps. They do **not** provide a positive macroscopic loss lower bound for the original \(Q_w\) deletion chain, a bound closing the spin-posterior correction, or SG4b/macroscopic nonlinear boundary recovery.

The original marked double-vacuum clearing contraction remains a different positive statement. The new source-query estimates explain why two particularly direct ways of transporting it to the original source fail on a hypothetical vanishing-defect branch. The retained-cover construction refutes every finite universal **termwise** fusion coefficient; its own models still satisfy a compensated global comparison.

## 1. Fixed source manifest and reading boundary

All paths in the first table are under
`research/critical-3d-ising-conformal-limit-2/msg/` in
[TheorySwampland/ising-model at 8f1c8991fef2bbb57c8de0a54c35ba5771723568](https://github.com/TheorySwampland/ising-model/tree/8f1c8991fef2bbb57c8de0a54c35ba5771723568).
Every listed file was fetched through the GitHub plugin at that exact commit, saved in this directory, and its Git object hash recomputed from its complete bytes.

| File | Git blob | SHA-256 | Read/adopted scope |
|---|---|---|---|
| `plane-vacuum-clearing.md` | `73624e6caee7c389581f01465b7cc80b629e201b` | `3fef4c8df4a4a680ad813e8a185cd0cbdddd0a743483ff7a945da24f10835d39` | All 419 lines read; fresh detailed audit of (17)–(30), retained old (1)–(16) and exhaustion checked for the new uses. |
| `plane-vacuum-clearing-review.md` | `56e5e34399cb158aac17b43237bc89509439ade6` | `af3c83026fe382ce476ffdb49b6176d5d402a801165b773f6f9450514096aaa0` | Complete review and both supplements read; its PASS labels are not proof inputs. Its final author hash agrees with the main text. |
| `retained-cover-growth.md` | `cd477d2c2d086f8e88d25ea2d458739b6aa86c3b` | `784e1b3322d654e112156e293dce1f0fbd15d0ca877e1c08ab170aaa6f46bce7` | All 218 lines read and all displayed mathematics reconstructed. |
| `retained-cover-growth-review.md` | `bfbd2014a8d364e39b844c184dc79df475cd284d` | `ff42ca5ba0ffd315069604a37f7d538df762451e643f745fe70b68c63bf65d95` | Complete review read; correct reviewed-author hash. |
| `visited-deletion-loss.md` | `5643076271f091a8193151ca2ae1a05f827703af` | `257de83762a64312c2cebb7039feb2bb349c99a03c3dcec8641c2ef65a3a4deb` | All 214 lines read; independently reconstructed (3)–(10), and compact-source proof (16). Later loss-tail and quartic-law claims are not new dependencies of this memo. |
| `annealed-defect-deletion.md` | `be85bd3cfddb178eba4159f32a548f4b1445fdb7` | `85e89a5dd0e2ba1a6b163f0a4a5e0f0a780ec9db9c72f173619466ff7b9d220b` | All 286 lines read; activities, quartic decomposition, annealed exchange, variance-loss budget through (16), and the explicit accepted two-component symmetry checked directly. No fresh certification of the sixth-cumulant or field-coupling histories. |
| `anisotropic-contact-covariance.md` | `577686c156996263c9573fa4ab720585d3c9f46c` | `c0cccf5825cbadf2d35e4aec576e2db401a769a6afb985088cfffd48d9d6c2b1` | The susceptibility subsection containing (64) reread; only its elementary fixed-factor susceptibility comparison is needed. The tensor theorem is not imported into this audit. |

Additional necessary sources:

* At the same `8f1c8991...` pin, `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/defect-norm-spatial-converse.md`, blob `89bc6c8a1a0dd6f2861d02f077dff9ab9f1bd7bf`, SHA-256 `9e0c373071368794f6da617d8d249bea65e142fe7f5423c85d1e072eb2a027d1`: all 215 lines read; only §§1–2's finite fourth-root norm and translation-cover comparison adopted and reconstructed. Later posterior, higher-Wick, and spatial-class conclusions are not re-certified here.
* At the explicitly cited older pin `ba9afde9f5d20f2fc6641e636dccfa7d51f17833`, `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/source-averaged-current-transfer.md`, blob `edbc0fe9b40466c788cbda2c66021c358ae8aa7a`, SHA-256 `8eb5d5cb1df4ed449dda2c0c931a46aa248c3caed370317ec5019669bf97ed01`: all 217 lines read. The exact forest connector formula, cavity third-order expansion, and same-source bound (15)–(18) were reconstructed below. No loop extension is adopted.
* The retained-cover predecessor and its review are attributed by the new paper at that older pin with blobs `8d7c0c6b41ec8d0a08c1d3b97da634e4a5380f78` and `f7d4c485896d07baca0f765ebca48355004e25b8`. Those two predecessor files were **not freshly fetched or read in this task**. Their retained-cover definition and height-one numerical value are rederived directly from the complete new paper, so this limitation leaves no algebraic dependency unfilled.
* The contact input is this unit's previously independently reviewed `work/square-root-plane-contacts.md`, blob `77a199ed444beac95363118679e9e1748b455c94`. Its selected radii, complete sourced-plus-vacuum component, contact first/second moments, and fixed-radius ordered exhaustion remain the retained input. The critical component-finiteness chain is not reopened by this refresh.
* The finite DSS all-real-field covariance bound underlying the fourth-root norm is the same retained primary input already checked for this unit's GF/PO work. This task checks its precise Hessian consequence and the complete norm proof, not an additional primary-paper audit.

The local old clearing snapshot `audit-native/latest272/plane-vacuum-clearing.md` has 15,168 bytes / 225 lines, SHA-256 `4a92466a26b8de3463f98ff60cd2bfde7e993960633e9bc8ca11f730f1254f41`, blob `95701e60d411ed64ac482d9213d94ff70e9ca154`. The exact diff to the new 29,528-byte text changes the opening status line and inserts new lines 207–400; the old mathematical body otherwise remains identical. The diff is saved as `clearing-272-to-8f.diff`. Thus this audit does not mislabel the new contact-selection supplement (25)–(30) as part of the previously reviewed sixteen-display proof.

## 2. The exact source law and the finite identities used

For the original nonnegative source \(w\) in a finite free zero-field ferromagnet, write
\[
V=\sum_{a,b}w_aw_bG(a,b),\quad
D=-\kappa_4(M_w),\quad \delta=\frac{D}{2V^2},\quad
F(x)=\sum_aw_aG(a,x),\quad
U(x)=-\kappa_4(M_w,M_w,M_w,\sigma_x).
\]
Every source coefficient and the original \(V\) remain fixed in the loss
\(\ell(K)=1-V_w(H\setminus K)/V\). The law \(Q_w\) chooses the ordered pair with mass \(w_aw_bG(a,b)/V\), samples a sourced current and an independent vacuum current, and deletes the complete positive-support component of its first labelled source. Repeated marks remain labelled even when their parity boundary cancels.

The four-point switched connectivity identity includes those repeated labels. Reassigning the source pair through \(x\) gives the exact one-visit formula
\[
Q_w(x\in K)=\frac{F(x)^2}{V}.
\]
Complete-component factorization of the exterior, followed by the same four-point identity, gives
\[
E_QG_{H\setminus K}(x,y)
=G_H(x,y)+\frac{\kappa_4(M_w,M_w,\sigma_x,\sigma_y)}{2V}.
\]
It follows upon contraction that
\[
E_Q\ell=\delta,\qquad E_QF_{H\setminus K}(x)=F(x)-\frac{U(x)}{2V}.
\]
This covariance is zero-extended if an observing vertex was removed; it is a free induced-graph covariance, not the conditional spin covariance given a boundary record.

For completeness, the two-current activities \(B_2,B_4\) satisfy
\[
Q_w(K)=\frac{B_2(K)W(H\setminus K)}{VW(H)},\qquad
D_h(H)=\frac{2}{W(H)}\sum_S B_{4,h}(S)W(H\setminus S).
\]
Here \(W=Z_0^2\), all ambient factors are retained, and the quartic activity uses **two**, not four, currents. On the connection event all four formal marks lie in a single total-support component; the complement has two unrestricted sourceless currents. This proves the positive quartic factorization rather than assuming deterministic fourth-defect monotonicity.

Multiplying the first identity by the second on the genuine complement and summing disjoint \(K,S\) gives
\[
E_{Q_{w,A}}D_h(A\setminus K)
=\frac{2}{V_w(A)W(A)}
 \sum_S B_{4,h}(S)V_w(A\setminus S)W(A\setminus S)
\le D_h(A),
\]
using only ordinary \(V_w(A\setminus S)\le V_w(A)\). Therefore along actual fresh-domain queries \(E D_j\le D\). If \(\Delta_j=V_j-V_{j+1}\), then
\[
E[\Delta_j\mid\mathcal F_j]=\frac{D_j}{2V_j},\qquad
E[V_j^2-V_{j+1}^2\mid\mathcal F_j]
=D_j-E[\Delta_j^2\mid\mathcal F_j]\le D_j.
\]
At zero source the cemetery term is zero. Summing gives
\[
E(1-V_m/V)\le E[1-(V_m/V)^2]\le \min(1,2m\delta).
\]
This is exactly the cumulative input needed by clearing (18), with its original normalization.

The accepted two-component subprobability has weight
\[
\mu_2(K,L)=\frac{B_2(K)B_2(L)W(H\setminus(K\cup L))}
{V^2W(H)}
\quad(K\cap L=\varnothing),
\]
hence is symmetric. Exchanging the two components while marking \(x\) gives
\[
E_Q[1_{\{x\in K\}}V_{H\setminus K}]
=E_Q[F_{H\setminus K}(x)^2].
\]
For \(F(x)>0\), set \(r=F_{H\setminus K}(x)/F(x)\),
\(m_x=U(x)/(2VF(x))\), and \(L_x=E[\ell\mid x\in K]\).
Then
\[
0\le r\le1_{\{x\notin K\}},\quad
Er=1-m_x,\quad L_x=1-Er^2,\quad
p_x:=F(x)^2/V\le m_x\le L_x\le 2m_x.
\]
The stronger Jensen bound in the source is also valid but not needed here. Thus
\[
E_Q[\ell\,1_{\{x\in K\}}]\le
p_x\,2m_x=\frac{F(x)U(x)}{V^2}.
\]
When \(F(x)=0\) the unconditioned term is zero and no conditioning on a null event occurs.

## 3. Clearing (17)–(24): a retained-seed coverage obstruction

The requirement on the query kernel is substantive: **conditional on the entire previous record and the actual independent mark seed \(B\)**, each new complete component must have law \(Q_{w,A_j}\). Padding a mark-dependent stopping rule to a deterministic cap \(m\) by genuine queries then gives a domain/component sequence whose transition kernels do not depend on \(B\). By induction that padded sequence is independent of \(B\); its stopping flags need not be independent.

Let \(M=p|\Pi|\), let \(\tau=\inf\{j:V_j<V/2\}\), and stop the deleted union also at \(\tau\). For every query before that stopping threshold,
\[
Q_{w,A_j}(z\in K_{j+1})
=\frac{F_{A_j}(z)^2}{V_j}
\le\frac{2F_H(z)^2}{V}.
\]
This includes the query that first crosses the threshold because its input state still satisfies \(V_j\ge V/2\). The complete deleted components are disjoint, and the stopped domain sequence is independent of \(B\). Therefore
\[
E|B\cap(H\setminus A_{m\wedge\tau})|
\le 2mp\sum_{z\in\Pi}\frac{F_H(z)^2}{V}.
\]
The cumulative loss bound gives \(P(\tau\le m)\le4m\delta\). Bernoulli Chernoff gives \(P(|B|<M/2)\le e^{-M/8}\); on its complement a covered fraction \(\varepsilon\) costs at least \(\varepsilon M/2\) visited marks. Markov's inequality proves precisely
\[
P(B\ne\varnothing,\ |B\cap(H\setminus A_m)|\ge\varepsilon|B|)
\le e^{-M/8}
+\frac{4m}{\varepsilon|\Pi|}\sum_{z\in\Pi}\frac{F_H(z)^2}{V}
+4m\delta.
\]
The common \(p\) cancels; the formula is valid even if its right side exceeds one. Earlier stopped procedures are bounded by the same padded union.

The finite lower bound on the defect is also exact. On the source support,
\(\sum_x w_xF(x)m_x/V=\delta\), so \(m_x\ge F(x)^2/V\) and weighted Jensen give
\[
\delta\ge \frac{\sum_xw_xF(x)^3}{V^2}
\ge\frac{(\sum_xw_xF(x))^3}{(\sum_xw_x)^2 V^2}
=\frac{V}{(\sum_xw_x)^2}.
\]
It is a lower bound that may vanish with scale, not a positive critical amplitude.

For the fixed indicator or fixed smooth two-block sources,
\[
\sum_xw_R(x)\asymp R^3,\quad
V_R\asymp R^3\chi_R,\quad
\sup_{\Pi_R}F_R\le C\chi_R.
\]
The lower bound uses one positive plateau and cube pair overlap. The fixed-factor comparison \(\chi_{AR}\le C_A\chi_R\) follows by partitioning the spin sum over a larger cube into a bounded number of smaller cubes and using covariance Cauchy–Schwarz. In detail the larger-cube variance is at least \((M+1)^3\chi_M\), while the partition upper bound is \(J|\Lambda_M|\chi_R\); the ratio of these two volume factors is at most \(8J\). No power law is required.

Consequently
\[
\frac1{|\Pi_R|}\sum_{\Pi_R}\frac{F_R(z)^2}{V_R}
\le C\frac{\chi_R}{R^3}\le C'\delta_R.
\]
At each fixed \(R\), finite-box covariance domination gives the same potential bound, and original second/fourth moment convergence gives \(V_{R,H}\to V_R>0\), \(\delta_{R,H}\to\delta_R\). Apply the finite estimate and exhaust **before** varying \(R\) or \(m_R\):
\[
\limsup_H P_H(\text{covered fraction}\ge\varepsilon,\ B\ne\varnothing)
\le e^{-M/8}+\frac{C}{\varepsilon}m\delta_R.
\]

For the retained selected-scale marks \(p_R=1-e^{-\lambda a_R}\),
\(a_R=(R+1)/\chi_R\to0\). For fixed \(\lambda>0\),
\(M_R\asymp \lambda R^3/\chi_R\to\infty\) by \(\chi_R\le CR^2\).
Thus the displayed probability tends to zero if \(m_R\delta_R\to0\).

**What is excluded.** The double-vacuum clearing union contains every retained mark, including isolated ones. A joint construction satisfying the exact conditional \(Q_w\) kernels cannot reproduce or contain that whole union at a deterministic vanishing-loss horizon. Grouping multiple marks into one query does not evade the inequality.

**What is not excluded.** Arbitrary recouplings, hidden/resampled marks, retuned sources, random horizons without a suitable deterministic cap, a selected smaller subset carrying the covariance loss, or arbitrary loss-dependent tilts. The asymptotic coverage conclusion for the prescribed marks uses fixed \(\lambda>0\); the finite estimate itself allows varying \(p\), but one must separately retain \(p|\Pi_R|\to\infty\).

## 4. Clearing (25)–(30): contact selection still has small original loss

For disjoint nonnegative sources \(w^\pm\) and \(w=w^++w^-\), the ordered cross-pair mass in the original \(Q_w\) is exactly
\[
\alpha=\frac{2\operatorname{Cov}(M_{w^+},M_{w^-})}{V}.
\]
Pair reversal leaves the current boundary and marked component unchanged, since the two source marks lie in the same component. Hence
\(Q_w=\alpha Q_\times+(1-\alpha)Q_{\rm same}\), without a factor-of-two ambiguity. The original-source loss \(\ell\) is unchanged under either part of this mixture. Positivity and §2 give
\[
E_{Q_\times}\ell\le\delta/\alpha,\qquad
E_{Q_\times}[\ell M_R]
\le \frac1{\alpha V^2}\sum_{z\in\Pi_R}F(z)U(z).
\]

### 4.1 The spatial fourth-response bound really covers the plane

The source's compact estimate \(U_R(z)\le CD_R/R^3\) applies throughout a fixed macroscopic observation box; its positive source plateau need not meet that box.

Here is the needed full argument. By translation invariance, translate the three source weights in \(U_w(x)\) so that its fourth marked vertex moves from \(x\) to any \(y\) in a fixed macroscopic cube \(RJ\). A single fixed smooth envelope \(g\), bounded below by one on \(J\), dominates all those translated source profiles. Fourth-tensor positivity gives \(U_w(x)\le C U_g(y)\). Sum over the \(\asymp R^3\) choices of \(y\), and use
\(\sum_y g_R(y)U_g(y)=D(g_R)\). It remains to compare \(D(g_R)\) to \(D(w_R)\).

For fixed nonnegative last arguments, the bilinear form
\(-\kappa_4(M_u,M_v,M_s,M_t)\) is PSD in its first two arguments: the covariance of a fixed spin pair has a maximum at zero over every real field direction by the retained DSS bound, so its negative Hessian at zero is PSD, and positive combinations preserve that property. Bilinear Cauchy–Schwarz and permutation symmetry imply the four-source Hölder bound
\[
0\le\mathcal D(u_1,u_2,u_3,u_4)
\le\prod_i D(u_i)^{1/4}\qquad(u_i\ge0).
\]
For example, the mixed quantities \(t_k=\mathcal D(u^{4-k},v^k)\) satisfy
\(t_k^2\le t_{k-1}t_{k+1}\), yielding the mixed diagonal bounds even if an endpoint defect vanishes. Expanding \(D(u+v)\) then gives
\(D(u+v)^{1/4}\le D(u)^{1/4}+D(v)^{1/4}\).
A finite cover by translates of an inner positive plateau of \(w\), with a fixed overlap margin before rounding, therefore gives
\(D(g_R)\le C D(w_R)\) uniformly in large \(R\).

This is a positive-source norm argument inside the single original translation-invariant state. It does not assume deterministic-domain fourth-cumulant monotonicity. For indicators, take a smooth positive bump \(h_R\le w_R\) in one block and a smooth envelope \(g_R\ge w_R\) over both blocks; tensor positivity and the same cover give
\(U_{w_R}\le U_{g_R}\le CD(g_R)/R^3\le CD(h_R)/R^3\le CD(w_R)/R^3\).
Thus the extension to the nonsmooth indicator source is valid.

Combining this with \(F_R\le C\chi_R\), \(|\Pi_R|\asymp R^2\), and \(D_R=2\delta_RV_R^2\) yields
\[
\frac1{V_R^2}\sum_{\Pi_R}F_R(z)U_R(z)
\le C\delta_R\frac{\chi_R}{R}
\asymp C\delta_R t_R,\qquad t_R=\frac{\chi_R}{R+1}.
\]
The selected contact theorem gives \(\alpha_R\ge c\),
\(E_{Q_\times}M_R\asymp t_R\), and
\(P(a_RM_R\ge b)\ge c_*\), with \(a_Rt_R=1\).

### 4.2 The two tilted laws and the uniform-strength bound

The contact-size-biased density is \(M_R/E M_R\), so
\[
E_{Q_\times^*}\ell
=\frac{E_{Q_\times}[\ell M_R]}{E_{Q_\times}M_R}
\le C\delta.
\]
For the independent-mark hit law, the averaged conditional density is exactly
\(q_\lambda/Eq_\lambda\), \(q_\lambda=1-e^{-\lambda a_RM_R}\). Its numerator satisfies both
\(E\ell q_\lambda\le E\ell\le C\delta\) and
\(E\ell q_\lambda\le\lambda a_R E\ell M_R\le C\lambda\delta\).
Its denominator satisfies
\[
Eq_\lambda\ge c_*(1-e^{-b\lambda})
\ge c\min(1,\lambda)\quad(\lambda>0).
\]
Hence \(\sup_{\lambda>0}E_{Q_\times^{\rm hit,\lambda}}\ell\le C\delta\).

The finite-box qualifier is correct. At a fixed selected \(R\), the source support and observation plane are finite; all original moments converge. Also \(D_R\ge2\sum_xw_R(x)^4>0\), so the limiting spatial estimate transfers to a bound \(C\delta_{R,H}t_R\) on one sufficiently large tail of boxes, without quartic monotonicity. The integer-valued bounded contact count converges in law through the retained closed-component exhaustion, so its mean and a weakened fixed quantile hold on one tail as well. That quantile event is independent of \(\lambda\). Therefore this same tail works simultaneously for every positive strength, and
\[
\limsup_H\sup_{\lambda>0}E_{Q_\times^{\rm hit,\lambda}}\ell_H
\le C\delta_R
\]
is valid in the printed order. It is not obtained by exchanging a pointwise strength limit with a supremum. Strength may depend on the radius or outer box in this inequality. The value zero is correctly excluded from the conditioned law.

Thus neither contact-size bias nor independent-mark-hit conditioning creates a constant original-source loss on a branch \(\delta_R\to0\). The proof gives a joint loss/contact estimate, stronger than merely separate first moments. It does not cover every event tilt, arbitrary component recoupling, or a selection explicitly adapted to \(\ell\).

## 5. Retained-cover growth: complete finite reconstruction

For induced \(A\), take full current weights and \(W(A)=Z_0(A)^2\). The retained union coefficient is
\[
\Lambda_U(H)=
\sum_{\substack{S\cup T=U\\S\cap T\ne\varnothing}}
B_2(S)B_2(T)
\frac{W(H\setminus S)W(H\setminus T)}
{W(H)W(H\setminus U)}.
\]
The cover is ordered. Multiplying two complete-component probabilities gives precisely this expression after grouping by the union; no ambient ratio has been omitted.

Set every edge of a rooted complete binary tree \(T_h\) to
\(K=\operatorname{atanh}(1/2)\), and initially put source weight one only at its root. On a tree every sourceless current count is even on every edge. Summing **all** pairs of even counts gives \(\cosh^2K=c=4/3\); the strictly positive union-support weight is \(\alpha=c-1=1/3\). Thus
\(W(A)=c^{|E(A)|}\), while each connected rooted activity is
\(B_2(S)=B_4(S)=\alpha^{|E(S)|}\).
Both activities use two sourceless currents in this repeated-mark case. The isolated root has activity one.

The complete root component is exactly bond-percolation at \(q=\alpha/c=1/4\):
\[
Q(C=S)=q^{|E(S)|}(1-q)^{|\partial_E S|}.
\]
The boundary factor comes from the retained exterior partitions and is essential.

Let \(b_h=P(C=T_h)\) and \(a_h=P(C_1\cup C_2=T_h)\). Both root components contain the same root, so every cover counted here intersects. On each child branch, successful covering occurs either when both initial edges are open and two child clusters cover the subtree, or when exactly one initial edge is open and its one child cluster covers it. Independence across branches yields
\[
a_h=[q^2a_{h-1}+2q(1-q)b_{h-1}]^2,\qquad
b_h=(qb_{h-1})^2,\qquad a_0=b_0=1.
\]
All \(b_h>0\), and the exact retained ratio is
\[
\frac{\Lambda_{T_h}(T_h)}{B_4(T_h)}
=\frac{a_h}{b_h}=r_h,\qquad
r_h=(r_{h-1}/4+3/2)^2.
\]
Subtracting the previous value gives
\[
r_h-r_{h-1}
=\frac{(r_{h-1}-2)^2+32}{16}\ge2.
\]
Thus \(r_h\ge1+2h\to\infty\), and \(r_1=49/16\) is recovered without adopting the unread predecessor's calculation.

To keep the whole graph connected and the original defect small, attach \(m\) copies to distinct vertices of a backbone path, each through a stem of \(L\) edges, all with the same \(K\). The graph has maximum degree three. Initially only the \(m\) copy roots have unit source. Fix one complete copy \(U\). Every nonzero internal cover contains its root in both \(S,T\); hence removing either component deletes the unique attachment edge. With \(X=H\setminus U\),
\[
W(H\setminus S)=W(U\setminus S)W(X),\quad
W(H)=cW(U)W(X),
\]
and likewise for \(T\). Consequently
\[
\frac{\Lambda_U(H)}{B_{4,w}(U)}=c^{-1}r_h=\frac34r_h.
\]
The external source is not retuned; the calculation uses its restriction in internal activities and exactly retains all original ambient factors.

The zero-field tree spin law has one fair spin and independent bond signs of mean \(t=1/2\). If \(\xi_i\) is the product down stem \(i\), then
\(\sigma_{o_i}=\sigma_{b_i}\xi_i\), the \(\xi_i\)'s are independent of one another and the backbone, and \(E\xi_i=t^L\). Every nonconstant product moment of the \(m\) root spins tends to zero as \(L\to\infty\), at fixed \(m,h\). Their joint law therefore tends to \(m\) independent fair signs, giving
\[
V\to m,\quad EM_w^4\to3m^2-2m,\quad D\to2m,\quad\delta_w\to1/m.
\]
For prescribed \(C,\eta>0\), choose \(h\) so that \(3r_h/4>C\), then an integer \(m>1/\eta\), then a sufficiently large finite \(L\). Both desired inequalities are now strict on one finite graph. Finally assign every other vertex a sufficiently small \(\varepsilon>0\). At fixed graph, activities and moments are polynomial in the weights, partitions are fixed positive constants, and \(V>0\); therefore both strict inequalities persist. No exact root-only identity is claimed after perturbation, only continuity of the strict inequalities.

This proves the full quantifiers: every finite \(C\) fails even with connectedness, degree at most three, one fixed positive coupling, strictly positive weights everywhere, and arbitrarily small original normalized fourth defect. The \(\varepsilon\) may depend on the entire constructed graph. The theorem has no uniform positive coefficient floor or fixed macroscopic source profile.

## 6. Why the same example does not refute a global comparison

Direct grouping gives
\[
\sum_U W(H\setminus U)\Lambda_U(H)
=W(H)V^2 A_w,\qquad
\sum_U 2B_4(U)W(H\setminus U)=W(H)D.
\]
Since \(D=2V^2\delta_w\), their difference is exactly
\(W(H)V^2(A_w-2\delta_w)\), with the factor two as printed.

The forest upper bound used for scope can also be checked explicitly. On a tree two disjoint source paths have a unique connector. Two even currents retain each connector edge with \(q_e=t_e^2\). For independently augmented root clusters, partition by the first connector edge failed by the first run, or by its complete crossing, obtaining
\[
p_{\rm aug}
=p_{\rm native}\left[1+\sum_{e\ {\rm in\ connector}}(1-t_e^2)\right].
\]
Average both endpoint pairs with the **same** nonnegative source. If \(a_e,b_e\) are the two nonnegative cavity source potentials at edge \(e\), this gives
\[
A_w-\delta_w
=\frac2{V^2}\sum_e t_e^2(1-t_e^2)a_e^2b_e^2.
\]

For the physical defect, expand the exact cavity recursion
\(\operatorname{atanh}(t\tanh z)=tz-t(1-t^2)z^3/3+O(z^5)\).
Its first coefficients are the cavity source potentials. Summing the cubic coefficient of the root magnetization, with both edge orientations counted once, gives
\[
D=2\sum_i w_iF_i^3
 +2\sum_e t_e(1-t_e^2)(a_e^3b_e+a_eb_e^3).
\]
All terms are nonnegative; \(a^3b+ab^3\ge2a^2b^2\) implies
\[
D\ge4\sum_e t_e(1-t_e^2)a_e^2b_e^2.
\]
Therefore \(A_w-\delta_w\le t_{\max}\delta_w\) and
\(\delta_w\le A_w\le(1+t_{\max})\delta_w\).
On the constructed homogeneous trees \(t_{\max}=1/2\), including after positive-source perturbation:
\[
A_w\le \tfrac32\delta_w<2\delta_w.
\]
The large positive retained-cover terms are compensated by other unions. The new example therefore decisively rules out the termwise proof mechanism while respecting the proposed factor-two global bound on its own graph class.

The prescribed-endpoint connector obstruction and its tree comparison are also different quantifiers: the same-positive-source averaging, including repeated source labels, is essential for the positive cubic cavity terms. No conclusion for general graphs with cycles follows from that recursion.

## 7. Consequences for current research

The appropriate adoption is the following:

1. Keep the original double-vacuum marked-plane contraction as a genuine selected-scale positive loss in that particular experiment.
2. Do not represent its full clearing union by a retained-mark-seed, exact-\(Q_w\) query process with \(m_R\delta_R\to0\). Equations (18)–(24) directly exclude that comparison.
3. Do not expect either contact-size bias or conditioning a cross-source component to hit independent sparse marks to create macroscopic original bulk loss on a vanishing-defect branch. Equations (25)–(30) control the necessary joint loss/contact quantity and are uniform in the mark strength.
4. Do not attempt a universal termwise bound \(\Lambda_U(H)\le C B_{4,w}(U)\), even after imposing positive weights, homogeneous couplings, bounded degree, connectedness, or small defect. The binary-tree construction excludes every fixed \(C\).
5. A compensated global source-averaged fusion estimate, a genuinely loop-sensitive critical-lattice mechanism, or a selection/coupling controlled directly by covariance loss remains logically possible. None is supplied by these notes.

The spin predictor decomposition still contains its correction \(P=H-S\). A positive lower bound on the clearing term \(H\), even for a fixed normalized bulk source, does not give the needed lower bound on \(P\) without controlling \(S\). These sources provide no such control and no proof that complete microscopic boundary conditioning is approximated by fixed macroscopic nonlinear trace functionals. They do not close SG4b, do not establish a non-Gaussian actual tangent, and do not alter the remaining fixed-power, uniqueness, or special-conformal obligations.

No finite-current cutoff, simulation, numerical extrapolation, or claim of a new critical-model counterexample was used in this audit. All new mathematical conclusions were reconstructed from the complete pinned text with the explicit retained inputs above.

