# Adoption audit and complete-Taylor consequence of the odd-source annular deficit

Research date: 2026-10-06 UTC. Author and independent reviewer: source_batch14, unit 3.3.2. Other units were read only. This is a bounded audit of the final peer checkpoint named below, together with three explicitly proved consequences. It does not alter the already frozen polynomial-density, field-removal, regular-annulus or ghost-annulus manuscripts.

## 1. Objects read, accepted scope, and new conclusions

**Verdict: the peer author proof and its complete review pass independent reconstruction.** The finite two-hit correction retains the source-bearing component weight that is absent from a pair-only proof. Its critical variance estimate with correction \(M^{5/3}D^{-\kappa}/L^2\) is valid, with the exact source-dependent positive deficit still present. It does not prove that this deficit tends to zero.

Here \(D\) denotes the peer manuscript's distant-port scale \(N\); the letter \(N\) is reserved below for the width of the complete Gaussian source. This change of notation avoids identifying two unrelated scales.

Both following files were fetched and read in full at commit [8c2ad838256aa53e6493bc50ae1f5b3cc6b1fe61](https://github.com/TheorySwampland/ising-model/commit/8c2ad838256aa53e6493bc50ae1f5b3cc6b1fe61), whose parent is ebfb540c78310f8b4ed4da2ea20fb96508fa8633:

| Object | Bytes / lines | SHA-256 | Git blob |
|---|---:|---|---|
| [odd-source-annular-deficit.md](https://github.com/TheorySwampland/ising-model/blob/8c2ad838256aa53e6493bc50ae1f5b3cc6b1fe61/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/odd-source-annular-deficit.md) | 35,165 / 738 | de51edc43e285131f0ef17a3171bae990b265d39d3459fee8855685f9b530aa1 | 562a9d97f36b97b6d8753088c266562f00927f38 |
| [review-odd-source-annular-deficit.md](https://github.com/TheorySwampland/ising-model/blob/8c2ad838256aa53e6493bc50ae1f5b3cc6b1fe61/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-odd-source-annular-deficit.md) | 27,514 / 511 | 9c8159edcb40f584c9de06d8584e4d72e617033b5d0fde1779bc835fc1a0f2eb | a338803043bd2bddaf1fb9d41607707d4394e012 |

The complete supporting source-multiplicity response, adaptive spectral regularity, growing-window pair-source IIC, susceptibility tangent budget and its review were also read, in addition to the previously fully read local odd source-channel proof. Exact fingerprints, identity checks, original proof scopes and the own native inputs appear in the accompanying ledger. The finite identities below were reconstructed from their weights; the peer's numerical checker descriptions were read but no such checker was run or adopted as a proof.

The new consequences proved here are:

1. The variance correction can retain the actual susceptibility and every source-cardinality factor:
   \[
   \limsup_{\Gamma}\operatorname{Var}U^\Gamma
   \le \mathcal D_P+\frac{Ck}{L}
   +C_\kappa k\binom{k}{2}
     \frac{M^3D^{-\kappa}}{\chi_M L^2}.
   \tag{AD1}
   \]
   The constants do not depend on \(k\). The \(O(k)\) same-annulus estimate follows by summing both symmetric main terms before estimating either of them.
2. This polynomial dependence permits an exact average over every odd Taylor order with the original full \(H_{N,u}(z)\) denominator, leaving a precisely defined averaged positive deficit. No order cutoff or division by a far-list probability is used.
3. The finite common measure yields an exact branch-covariance decomposition for a local centered test multiplied by an original-total exterior statistic. It identifies the remaining covariance explicitly; it does not treat the two factors as independent.

These consequences complement the separately proved full Taylor ghost theorem. They do not replace its successful summation-before-normalization argument or settle the remaining signed radial first moment.

## 2. Reconstruction of the finite peer proof

### 2.1 Source partitions, complete colors and the common measure

Work first on a finite connected graph with positive finite ferromagnetic couplings. Write
\[
w(n)=\prod_e\frac{J_e^{n_e}}{n_e!},\qquad
Z_B=\sum_{\partial n=B}w(n),\qquad
g_B=Z_B/Z_0,\qquad Q^{B,C}=\mu_B\otimes\mu_C.
\]
Deleted graphs may be disconnected and their impossible source partitions remain zero. No ratio of two zero record probabilities is formed.

Let \(P\) be an odd set of \(k\) distinct ports, \(u\notin P\), and
\[
A=\{u\}\cup P,\quad T_z=\{z\}\cup P,\quad
F_P(x)=g_{\{x\}\cup P},\quad Q_A=Q^{A,0}.
\]
The peer denotes \(F_P(x)\) by \(f_x\); the capital letter here distinguishes it from the Gaussian source \(f_N\). Markers lie outside \(\{u\}\cup P\). For \(I_z=\{u\leftrightarrow z\}\) in the actual integer sum, ordinary switching gives
\[
a_z=Q_A(I_z)
 =\frac{Z_{uz}Z_{T_z}}{Z_AZ_0}
 =\frac{G_{uz}F_P(z)}{F_P(u)},\qquad
Q_A(I_zH)=a_z Q^{uz,T_z}(H)
\tag{AD2}
\]
for total-current tests \(H\). All quantities in (AD2) belong to the same finite graph.

The identity
\[
S_P(x):=\sum_{p\in P}G_{xp}g_{P\setminus p}
       =F_P(x)\Omega_P(x),\qquad 1\le\Omega_P(x)\le k
\tag{AD3}
\]
has its full normalization: \(\Omega_P(x)\) is the expected number of ports in the root component under \(Q^{\{x\}\cup P,0}\). That number is odd and nonzero. After spin limits, the ratio \(S_P/F_P\) and its inherited bounds suffice; no new infinite connectivity identity is necessary.

For a window \(S\) containing \(u\), avoiding the ports and markers, let \(\mathcal E_z^S\) mean that the labelled total admits a subcurrent of boundary \(T_z\) using no edge of \(E(S)\). Choose that strand subset canonically from the total alone. Its color flip changes \((A,0)\) to \((uz,T_z)\) and is an involution. Both internal count arrays and the full total remain fixed. Each labelled coloring has weight \(\prod_eJ_e^{N_e}/N_e!\); counting its color choices restores exactly the two current factorials.

The complement of the selected subcurrent has boundary \(uz\), so \(\mathcal E_z^S\subset I_z\). On the target side, all source-bearing components of the second \(T_z\)-current provide a feasible subset if they avoid \(S\); its vacuum components need not avoid the window. This proves the raw identity and both dominations in peer (6)--(10).

For finite disjoint marker sets \(\mathcal A_j\), put
\[
A_j=\sum_{z\in\mathcal A_j}a_z,\quad
U_j=A_j^{-1}\sum_{z\in\mathcal A_j}\mathbf1_{I_z},\quad
U=L^{-1}\sum_jU_j,\quad w_z=\frac{a_z}{LA_j}.
\tag{AD4}
\]
Every \(A_j>0\), \(E_Q U=1\), and \(\sum_z w_z=1\). The probability measures \(UQ_A\) and \(\sum_z w_z\gamma_z\), where \(\gamma_z=Q^{uz,T_z}\), share the submeasure
\[
\zeta=\sum_{j,z\in\mathcal A_j}\frac{Q_A(\mathbf1_{\mathcal E_z^S}\,\cdot)}{LA_j}
     =\sum_z w_z\gamma_z(\mathbf1_{\mathcal E_z^S}\,\cdot)
\tag{AD5}
\]
on the observation consisting of both inner count arrays and the entire total. Its two missing masses are the same number \(\rho=1-\zeta(1)\). The finite local comparison is consequently
\[
\operatorname{TV}\left(\mu_A|_{E(S)},\sum_z w_z\mu_{uz}|_{E(S)}\right)
\le \tfrac12\sqrt{\operatorname{Var}_{Q_A}U}+\rho .
\tag{AD6}
\]
The factor \(1/2\) follows from the variance of a test in \([0,1]\). Independence is used only to project a first-color local test under an unconditioned product branch \(\gamma_z\). No independence is asserted after restricting that branch to feasibility.

### 2.2 All-source hits and the root-excluded correction

For even \(T\), \(y\notin T\), define
\[
\omega_{st}(T)=\frac{G_{st}g_{T\setminus\{s,t\}}}{g_T}\le1,
\qquad q_y^{st}=\frac{G_{ys}G_{yt}}{G_{st}} .
\]
The inequality for \(\omega\) is GKS. A component carrying sources carries at least two, so its hit probability is bounded by half the sum of single-source hits. Switch one such source to \(y\); in the residual single sourced current, \(y\)'s component must meet a second source. For each single-current connection separately, adding an independent vacuum supplies an upper bound and a second switch. Hence
\[
Q^{T,0}(y\leftrightarrow T)
\le\sum_{\{s,t\}\subset T}
\frac{G_{ys}G_{yt}g_{T\setminus\{s,t\}}}{g_T}.
\tag{AD7}
\]
The factor \(1/2\) converts ordered pairs into this unordered sum.

For \(T_z=\{z\}\cup P\), retain the condition that the marked component avoids \(z\) during the first switch. In the residual sourced current the component must then meet another port, not \(z\). This gives exactly the port--port correction
\[
e_z(v):=Q^{T_z,0}(v\leftrightarrow P,\ v\nleftrightarrow z)
\le\mathscr E_z(v):=
\sum_{\{s,t\}\subset P}
\frac{G_{vs}G_{vt}g_{T_z\setminus\{s,t\}}}{F_P(z)} .
\tag{AD8}
\]
The residual source set is \(z,v,P\setminus s\), and the two normalization factors cancel to the displayed \(F_P(z)\), not to an unrelated pair partition. Define \(e_z(z)=\mathscr E_z(z)=0\) separately. The original source-multiplicity response proves the same bound with this precise root exclusion; its full proof was checked.

### 2.3 Closed-component records and the corrected two-hit formula

To compare \(Q^{T_z,0}\) with \(Q^{T_z,uz}\), record the complete total component \(C_v=C\) avoiding \(z\). All crossing counts are zero. Let \(\mathcal I_{T_z\cap C}(C)\) be the internal connected two-color weight with its actual internal sources. The first record probability is
\[
\frac{\mathcal I_{T_z\cap C}(C)\,
 Z_{T_z\setminus C}(\Gamma\setminus C)Z_0(\Gamma\setminus C)}
 {Z_{T_z}(\Gamma)Z_0(\Gamma)}.
\tag{AD9}
\]
When \(u\notin C\), the second probability is this quantity multiplied by
\[
r_{uz}(C)=G_{uz}^{\Gamma\setminus C}/G_{uz}^{\Gamma}\in[0,1].
\]
When \(u\in C\), the second record is impossible because its pair current forces \(u\leftrightarrow z\); set \(r_{uz}(C)=0\). Internal source partitions in (AD9) cancel between the two laws even when \(C\cap P\ne\varnothing\). They cannot be replaced by a vacuum partition in that case.

Subtracting the no-hit probabilities gives the exact gain
\[
\Delta_z(v)=\sum_{C\ni v,\ z\notin C}
 Q^{T_z,0}(C_v=C)\,[1-r_{uz}(C)] .
\tag{AD10}
\]
On records with \(C\cap P=\varnothing\), GKS bounds the record by the two-vacuum record through \(g_{T_z}^{\Gamma\setminus C}/g_{T_z}^{\Gamma}\le1\). The remaining records have total probability exactly \(e_z(v)\). Extending only the first class to the full vacuum sum proves
\[
0\le\Delta_z(v)
\le Q^{uz,0}(z\leftrightarrow v)-Q^{0,0}(z\leftrightarrow v)+e_z(v).
\tag{AD11}
\]
Switching first at \(z\), and using the three one-hit identities, yields
\[
Q_A(I_zI_v)
\le B(z,v)-a_zG_{zv}^{\,2}+a_ze_z(v),\qquad
B(z,v)=\frac{G_{uz}G_{zv}F_P(v)+G_{uv}G_{zv}F_P(z)}{F_P(u)} .
\tag{AD12}
\]
Exchange the markers, discard each negative vacuum term, and only then take the minimum:
\[
Q_A(I_zI_v)\le B(z,v)
 +\min\{a_z\mathscr E_z(v),a_v\mathscr E_v(z)\}.
\tag{AD13}
\]
For \(z=v\), \(B(z,z)=2a_z\), and (AD12) with correction zero equals the exact \(a_z\). Thus diagonal markers are covered without an illicit use of (AD8) at its root.

The three-arm tree check is exact: for arm length \(\ell>r\) and \(t=\tanh J\),
\[
F_P(u)=t^{3\ell},\quad F_P(z)=F_P(v)=t^{3\ell-r},
\quad G_{uz}=G_{uv}=t^r,\quad G_{zv}=t^{2r},\quad a_z=a_v=1.
\]
The two-hit event is forced but \(B(z,v)=2t^{2r}<1\) for large \(r\). Under \(Q^{zabc,0}\), each edge of the even/even \(u\)-to-\(z\) segment is open in the union with probability \(t^2\), independently on this tree. Therefore \(e_z(v)=1-t^{2r}\). This proves the missing correction is a real finite-graph issue, without claiming a counterexample in the homogeneous critical lattice.

## 3. Reconstruction of the native critical budget

All correlations in this section belong to the prescribed critical free nearest-neighbor state on \(\mathbb Z^3\). Fix \(0<\kappa<1/3\), positive integer scales and an odd port set satisfying
\[
u\in\Lambda_n,\quad P\cap\Lambda_D=\varnothing,\quad
r\ge6n,\quad M\ge2r,\quad D\ge C_0M,\quad
\epsilon=C_\kappa M D^{-\kappa}\le\epsilon_0\le1.
\tag{AD14}
\]
The fixed geometry constants are sufficiently large or small as appropriate. Fix full dyadic annuli
\[
\mathcal A_j=\Lambda_{2R_j}\setminus\Lambda_{R_j},\qquad
r\le R_1<\cdots<R_L\le M/2,\qquad
R_{j+1}\ge C_{\rm sep}R_j,
\tag{AD15}
\]
each regular with the same P1--P4 constants. The budget is for any such selection; its proof does not require an abundance theorem.

The fully audited adaptive transport and bridge estimates give
\[
S_P(x)/S_P(u)=e^{O(\epsilon)},\qquad
\frac{c}{k}\le\frac{F_P(x)}{F_P(u)}\le Ck
\quad (x\in\Lambda_M),
\tag{AD16}
\]
and, by (AD8) and GKS,
\[
\mathscr E_z(v)\le
C_\kappa\binom{k}{2}D^{-\kappa}.
\tag{AD17}
\]
Indeed each summand in (AD8) is at most \(q_v^{st}\), with both port distances at least \(D-M\). The constants \(c,C\) in (AD16) are independent of \(k\), since \(\epsilon\) is uniformly bounded. Importantly, (AD16) does not say \(F_P(x)/F_P(u)=1+o(1)\).

Write \(g_j=G(0,R_je_1)\), \(V_j=\sum_{\mathcal A_j}G_{uz}\), and retain
\[
d_j=\frac{V_j}{A_j}
 =\frac{F_P(u)}
 {\sum_{z\in\mathcal A_j}(G_{uz}/V_j)F_P(z)},\qquad
\mathcal D_P=\frac2{L^2}\sum_{j=1}^{L-1}(L-j)(d_j-1)_+ .
\tag{AD18}
\]
Regularity gives \(V_j\asymp R_j^3g_j\), \(\chi_{4R_j}\le CR_j^3g_j\), and
\[
g_j\ge c\,\chi_{R_j}/R_j^3\ge cR_j^{-5/3}.
\tag{AD19}
\]
The last step is precisely the older adopted \(\chi_R\ge cR^{4/3}\), used at regular radii only. It is not an all-radius pointwise lower bound.

Divide the main term (AD12) by \(a_za_v\). For \(j<\ell\) the two expressions are
\[
\frac{G_{zv}}{G_{uv}}\frac{F_P(u)}{F_P(z)},\qquad
\frac{G_{zv}}{G_{uz}}\frac{F_P(u)}{F_P(v)} .
\tag{AD20}
\]
The first averages to \(d_j+O_k(R_j/R_\ell)\) by outer-annulus P2; the second costs \(C_kg_\ell/g_j\). Taking the correction orientation \(a_v\mathscr E_v(z)\) charges the inner annulus, at most \(C_{k,\kappa}D^{-\kappa}/g_j\). The other orientation alone would unnecessarily charge the outer radius.

P4 and fixed separation imply \(g_{\ell}/g_j\le 2^{-(\ell-j)}\), and the geometric radius ratios are summable. Moreover
\[
\sum_j[1+(L-j)]R_j^{5/3}\le C M^{5/3}.
\]
Thus the peer's signed variance and its positive-deficit variant are valid. The one-hit normalizers are those of a single finite law throughout; after summing the finite spin upper bounds they pass by their coefficient limits. No regularity assertion is made for a finite free box.

For the missing mass, first entry from an exterior source-bearing component to \(\Lambda_n\) meets its inner boundary, of size \(24n^2+2\). In (AD7), the pairs \(\{z,p\}\) have total coefficient
\(\sum_pG_{zp}g_{P\setminus p}/F_P(z)=\Omega_P(z)\le k\); their bridge is \(C/r\). Pairs contained in \(P\) each have coefficient at most one and bridge \(C_\kappa D^{-\kappa}\). Hence the exact finite rejection expression satisfies
\[
\limsup_\Gamma\rho^\Gamma
\le C_\kappa\left[k\,\frac{n^2}{r}
                  +\binom{k}{2}n^2D^{-\kappa}\right].
\tag{AD21}
\]
The fresh vacuum used for the bound is not inserted into the total defining \(U,\mathcal E_z^S\) or the port statistic.

Finally, a fixed finite set of count edges has the source-independent product kernel conditional on its parity vector,
\[
\prod_{e}\frac{J_e^{n_e}/n_e!}{s_{\eta_e}(J_e)}
\mathbf1_{\{n_e\bmod2=\eta_e\}},\qquad
s_0=\cosh,\ s_1=\sinh .
\tag{AD22}
\]
Its parity supports are disjoint. Finite parity convergence therefore gives complete-count TV convergence. The finitely many marker weights converge with their nonzero partitions. Convexity then compares every pair branch to the same root IIC, at cost
\[
\eta_1(n,\lfloor r/2\rfloor)
=\sup_{x\in\Lambda_n,\ p\notin\Lambda_{\lfloor r/2\rfloor}}
\operatorname{TV}(\mu_{xp}|_{E(\Lambda_n)},\mu_{x\infty}|_{E(\Lambda_n)}).
\tag{AD23}
\]
This verifies peer (34)--(53), with the claimed pair-local scope. It does not prove joint mixing with an exterior total statistic.

## 4. A new explicit-cardinality susceptibility refinement

**Proposition 1.** Under (AD14)--(AD15), there are constants \(C,C_\kappa\), depending only on the fixed model, regularity, separation and indicated \(\kappa\), such that (AD1) holds uniformly over every odd \(k\) and every allowed configuration of distinct ports. The same bound holds with \(\mathcal D_P\) replaced by the signed sum
\[
\frac2{L^2}\sum_{j=1}^{L-1}(L-j)(d_j-1).
\tag{AD24}
\]
In particular \(k=1\) has no port--port correction. The associated local-TV estimate is
\[
\begin{aligned}
&\operatorname{TV}(\mu_{\{u\}\cup P}|_{E(\Lambda_n)},\mu_{u\infty}|_{E(\Lambda_n)})\\
&\quad\le
\tfrac12\sqrt{\mathcal D_P}
+ C\sqrt{\frac{k}{L}}
+ C_\kappa\sqrt{k\binom{k}{2}}\,
       \frac1L\sqrt{\frac{M^3D^{-\kappa}}{\chi_M}}\\
&\qquad
+C_\kappa\left[k\frac{n^2}{r}+\binom{k}{2}n^2D^{-\kappa}\right]
+\eta_1(n,\lfloor r/2\rfloor).
\end{aligned}
\tag{AD25}
\]

**Proof.** Each source dependence is exposed separately.

First, (AD16) yields
\[
\frac{c}{k}V_j\le A_j\le CkV_j,\qquad d_j\le Ck,
\qquad \frac{|\mathcal A_j|}{A_j}\le\frac{Ck}{g_j}.
\tag{AD26}
\]
For separated annuli, the leading average of the first term in (AD20) is exactly \(d_j\); its relative P2 error is at most \(CR_j/R_\ell\). The second term uses only \(F_P(u)/F_P(v)\le Ck\). Therefore the normalized main off-diagonal sum is at most
\[
d_j+Ck\left(\frac{R_j}{R_\ell}+\frac{g_\ell}{g_j}\right).
\tag{AD27}
\]
There is no product of two source-ratio bounds.

Second, sum the same-annulus main terms symmetrically before bounding them:
\[
\begin{aligned}
\sum_{z,v\in\mathcal A_j}B(z,v)
&=2\sum_{v\in\mathcal A_j}a_v
          \sum_{z\in\mathcal A_j}\frac{G_{uz}}{G_{uv}}G_{zv}\\
&\le C A_j\chi_{4R_j}
\le C A_j R_j^3g_j .
\end{aligned}
\tag{AD28}
\]
The ratio \(G_{uz}/G_{uv}\) is bounded by a fixed P1 constant; this holds also for \(z=v\). Divide by \(A_j^2\), then use (AD26), to obtain \(Ck\). Estimating the two pointwise terms by a ratio of \(F_P\)'s before summing would hide an avoidable extra source factor.

Third, (AD17) and the favorable orientation in (AD13) give, for \(j<\ell\),
\[
\begin{aligned}
\frac{\sum_{z\in\mathcal A_j,v\in\mathcal A_\ell}
             a_v\mathscr E_v(z)}{A_jA_\ell}
&\le C_\kappa\binom{k}{2}D^{-\kappa}
                      \frac{|\mathcal A_j|}{A_j}\\
&\le C_\kappa k\binom{k}{2}\frac{D^{-\kappa}}{g_j}.
\end{aligned}
\tag{AD29}
\]
The same bound applies to \(j=\ell\); the repeated-marker correction itself is zero. This displays the entire degree-three source cost.

Fourth, retain susceptibility before applying its lower power envelope. The single native sliding estimate, with one constant for all \(R\le M\), is
\[
\frac{\chi_M}{M^2}\le C_{\rm sl}\frac{\chi_R}{R^2}.
\tag{AD30}
\]
It and (AD19) imply, in the required direction,
\[
\frac1{g_j}\le C\frac{R_j^3}{\chi_{R_j}}
\le C\frac{R_j}{M}\,\frac{M^3}{\chi_M}.
\tag{AD31}
\]
Using \(R_j\le R_L C_{\rm sep}^{-(L-j)}\), one obtains
\[
\sum_{j=1}^{L}[1+(L-j)]\,\frac1{g_j}
\le C\frac{M^3}{\chi_M}
 \sum_{h\ge0}(1+h)C_{\rm sep}^{-h}
\le C'\frac{M^3}{\chi_M}.
\tag{AD32}
\]
This includes \(L=1\); no upper-to-lower scale iteration introduces a new power or constant depending on \(L\).

Combine (AD27)--(AD29) in the finite second-moment majorant. The separated geometric errors total \(CkL\), the same-annulus main terms total \(CkL\), and (AD32) controls the source correction. The off-diagonal ones total \(L(L-1)\). Since every finite \(E U=1\), subtracting one leaves (AD24), a contribution \(-1/L\) absorbed into \(Ck/L\), and the correction in (AD1). Take spin-coefficient limits only after this finite inequality. Replacing the signed summands by positive parts proves (AD1). Equations (AD6), (AD21), (AD23) and \(\sqrt{a+b+c}\le\sqrt a+\sqrt b+\sqrt c\) give (AD25). \(\square\)

The original \(M^{5/3}\) follows immediately from \(M^3/\chi_M\le CM^{5/3}\). The separately adopted strict \(\chi_M/M^{4/3}\to\infty\) would improve that correction to \(o(M^{5/3})\) when \(M\to\infty\), but no such improvement is needed for the proposition. It does not imply smallness of \(\mathcal D_P\).

There is a useful distinction from the ghost proof. There the additive field error is \(\varrho_N=\chi_N/N^3\), so (AD30) cancels its normalized cost as \(\varrho_N M^3/\chi_M\le CM/N\). The present fixed-port correction is \(D^{-\kappa}\); it has not become \(\varrho_N\) merely by rewriting (AD31).

## 5. A complete Taylor average with its actual deficit

Fix the original critical Gaussian source and its exact variance normalization:
\[
w_N(y)=e^{-\|y\|_2^2/(2N^2)},\qquad
V_N=\left\langle(w_N\cdot\sigma)^2\right\rangle,\qquad
f_N=V_N^{-1/2}w_N,\quad Y_N=f_N\cdot\sigma,
\]
\[
H_{N,u}(z)=\langle\sigma_u\sinh(zY_N)\rangle,\qquad 0<z\le Z.
\tag{AD33}
\]
For an ordered odd occurrence list \(\mathbf p=(p_1,\ldots,p_m)\), put \(P(\mathbf p)=\triangle_i\{p_i\}\). Its complete probability is
\[
q_{N,u}^{z}(m,\mathbf p)
=\frac{z^m\prod_{i=1}^m f_N(p_i)\,
       g_{\{u\}\triangle P(\mathbf p)}}
       {m!\,H_{N,u}(z)},\qquad m\ge1\text{ odd}.
\tag{AD34}
\]
Conditional on this exact list, the first current is \(\mu_{\{u\}\triangle P(\mathbf p)}\), with an independent ordinary vacuum as second color. Repeated occurrences remain in (AD34) and in every event involving the list, even when they cancel from its parity source set.

Let \(\mathsf F_D\) be the event that **every occurrence** lies outside \(u+\Lambda_D\). Write
\[
\delta_{N,u}^{z}(D)=q_{N,u}^{z}(\mathsf F_D^c),\qquad
p_{\rm far}=1-\delta_{N,u}^{z}(D).
\]
For each list in \(\mathsf F_D\), translate by \(-u\). Then \(P(\mathbf p)-u\) is a nonempty odd set of size \(k\le m\) outside \(\Lambda_D\). Fix the same translated annular family (AD15) for all these lists, with parameters satisfying (AD14). In particular the family is not chosen as a function of \(P\).

Define its exact averaged positive deficit by the subprobability integral
\[
\overline{\mathcal D}_{N,u}^{z}
=\sum_{\substack{m\ge1\ {\rm odd}\\\mathbf p:\ \mathsf F_D}}
 q_{N,u}^{z}(m,\mathbf p)\,
 \mathcal D_{P(\mathbf p)-u}.
\tag{AD35}
\]
Every denominator \(F_P(u)\) and annular average defining \(\mathcal D_P\) is as in (AD18). The sum in (AD35) retains the original denominator \(H_{N,u}(z)\); it is not normalized by \(p_{\rm far}\).

**Proposition 2.** For \(\|u\|_\infty\le AN\), \(1\le D\le N\), \(0<z\le Z\), and the above fixed family,
\[
\begin{aligned}
&\operatorname{TV}\left(
\mathsf Q_{N,u}^{z}|_{E(u+\Lambda_n)},
\mu_{u\infty}|_{E(u+\Lambda_n)}\right)\\
&\quad\le
\delta_{N,u}^{z}(D)
+\tfrac12\sqrt{\overline{\mathcal D}_{N,u}^{z}}\\
&\qquad
+C_{Z,\kappa}\left[
 L^{-1/2}
+\frac1L\sqrt{\frac{M^3D^{-\kappa}}{\chi_M}}
+\frac{n^2}{r}+n^2D^{-\kappa}
\right]
+\eta_1(n,\lfloor r/2\rfloor).
\end{aligned}
\tag{AD36}
\]
Here \(\mathsf Q\) denotes the first-current marginal of the actual complete law (AD34). Constants retain the fixed regularity and separation dependence. The near mass has the independent native bound
\[
\delta_{N,u}^{z}(D)
\le C_{A,Z}\left[\frac{\chi_D}{\chi_N}+\frac{(1+D)^3}{N^3}\right].
\tag{AD37}
\]
Tensoring the same independent ordinary vacuum on both sides preserves the bound for both local current count arrays.

**Proof.** The complete pairing bound, with variance one and \(\ell_u=(Gf_N)(u)>0\), is
\[
\langle\sigma_uY_N^{2j+1}\rangle
\le(2j+1)!!\,\ell_u,\qquad H_{N,u}(z)\ge z\ell_u.
\]
The precise factorial ratio gives
\[
q_{N,u}^{z}(m=2j+1)
\le\frac{(z^2/2)^j}{j!},\qquad
E_q m^s\le
\sum_{j\ge0}(2j+1)^s\frac{(Z^2/2)^j}{j!}
=:C_{s,Z}<\infty .
\tag{AD38}
\]
These are the fully read own TC8--TC10 and their coefficientwise proof; coincident positions are included.

Selecting one occurrence in (AD34) leaves exactly
\[
E_q L_{u+\Lambda_D}
=\frac z{H_{N,u}(z)}
\sum_{y\in u+\Lambda_D}f_N(y)
\langle\sigma_u\sigma_y\cosh(zY_N)\rangle .
\tag{AD39}
\]
Pair the two distinguished spins either together or with two Taylor positions. Their multiplicities are \((2j-1)!!\) and \(2j(2j-1)!!\), respectively. Summation and the lower \(z\ell_u\) bound give
\[
E_q L_{u+\Lambda_D}
\le e^{z^2/2}\left[
\frac{\sum_{y\in u+\Lambda_D}f_N(y)G(u-y)}{\ell_u}
+z^2\sum_{y\in u+\Lambda_D}f_N(y)\ell_y
\right].
\]
The native profile \(\ell_u\ge c_A V_N^{-1/2}\chi_N\) and
\(\sup_y f_N(y)\ell_y\le CN^{-3}\) prove (AD37). This counts all nearby occurrences before taking parity; a canceled pair of nearby labels is still a near list.

On \(\mathsf F_D^c\), compare two probability laws at cost at most one. On \(\mathsf F_D\), apply (AD25) to the exact conditional current law and average using convexity of TV. Since \(k\le m\), (AD38) averages every coefficient \(k,\binom{k}{2},\sqrt{k}\), and \(\sqrt{k\binom{k}{2}}\), with constants depending only on \(Z\). Moreover
\[
\sum_{\mathsf F_D}q\sqrt{\mathcal D_P}
\le\sqrt{p_{\rm far}\,\overline{\mathcal D}_{N,u}^{z}}
\le\sqrt{\overline{\mathcal D}_{N,u}^{z}}.
\tag{AD40}
\]
The deficit is integrable because \(0\le\mathcal D_P\le Ck\) by (AD26). Each remaining common error is multiplied by \(p_{\rm far}\le1\). This gives (AD36) with no conditioning and no discarded source-order remainder. The vacuum was independent of the list and of the first current from the outset, so it may be tensored after this comparison. \(\square\)

All-source averaging is performed in the prescribed critical laws. To connect it to finite identities, first fix each finite list and the finite marker family and exhaust free volume. For an infinite Gaussian source, retain its original \(V_N^{-1/2}\), truncate it in \(\ell^1\), and first take the volume limit at that cutoff. The positive Taylor masses have pointwise limits and total limiting mass one when the cutoff is removed; their laws converge in TV. Equations (AD38)--(AD39) provide the uniform moment and near-occurrence estimates. Thus neither a finite-volume normalization nor a truncated-source variance is silently substituted for (AD33). Large \(N,D,r,M,n\) are varied only after these fixed-parameter constructions.

The deficit in (AD35) is an average of positive parts of reciprocals of source-specific annular means. It is not the positive part of an annular mean of the full \(H\)-profile. Positivity allows the moment average in (AD40); it supplies no upper bound of that nonlinear average by a deficit computed after summing all lists. Consequently the smooth full \(H_{N,u}\) profile does not prove \(\overline{\mathcal D}_{N,u}^{z}=o(1)\) by this argument. The separately frozen ghost proof sums the source exactly before introducing its one-law normalized annulus variable; its proof bypasses this unknown average. This distinction prevents (AD36) from being advertised as a second proof of its fixed-positive-tilt rate.

## 6. Exact remaining covariance for an original-total statistic

There is a finite consequence of (AD5) that identifies the obstruction for joint tests. Keep the original ordered colors and the original total. Let \(F\) be a first-color local test on \(E(S)\), let \(J\) be a bounded function of that original total and the fixed port labels, and suppose
\[
\pi(F)=0,\qquad |F|\le a,\qquad |J|\le b,
\]
where \(\pi\) is any fixed local reference law, in particular the critical root IIC. Set
\[
\varepsilon_\Gamma=\max_z
\operatorname{TV}(\mu_{uz}^\Gamma|_{E(S)},\pi).
\]
There exists a remainder \(R_\Gamma\), with \(|R_\Gamma|\le2ab\rho^\Gamma\), for which the exact identity is
\[
\begin{aligned}
E_{Q_A^\Gamma}(FJ)
&=\sum_z w_z^\Gamma
  \operatorname{Cov}_{\gamma_z^\Gamma}(F,J)\\
&\quad+\sum_z w_z^\Gamma\mu_{uz}^\Gamma(F)\,
                                E_{\gamma_z^\Gamma}J
-\operatorname{Cov}_{Q_A^\Gamma}(U^\Gamma,FJ)
+R_\Gamma .
\end{aligned}
\tag{AD41}
\]
Indeed the two residual measures after removing the common \(\zeta\) each have mass \(\rho^\Gamma\), so
\(E_Q(UFJ)-\sum_z w_zE_{\gamma_z}(FJ)=R_\Gamma\).
Use \(E_Q U=1\), then expand each branch expectation as covariance plus product of means. This gives (AD41) without a conditional-independence premise.

Since \(|\mu_{uz}^\Gamma(F)|\le2a\varepsilon_\Gamma\) and
\(|\operatorname{Cov}_{Q_A^\Gamma}(U^\Gamma,FJ)|
\le ab\sqrt{\operatorname{Var}_{Q_A^\Gamma}U^\Gamma}\),
\[
\left|E_{Q_A^\Gamma}(FJ)
 -\sum_z w_z^\Gamma\operatorname{Cov}_{\gamma_z^\Gamma}(F,J)\right|
\le ab\left[
\sqrt{\operatorname{Var}_{Q_A^\Gamma}U^\Gamma}
+2\rho^\Gamma+2\varepsilon_\Gamma\right].
\tag{AD42}
\]
All markers are fixed during volume exhaustion, so their local TV limits give
\(\limsup_\Gamma\varepsilon_\Gamma\le\eta_1(n,\lfloor r/2\rfloor)\).
Combining (AD1), (AD21) and (AD42) yields a quantitative limsup bound for the displayed difference. It does not require that either total-dependent expectation separately converges under local weak convergence.

For example, \(J=1/\widehat K_W\) can be read from the original total after deleting \(E(W)\) and wiring all of \(W\) to one target vertex, while retaining the partition of the ports together with that target. The target block size is an odd integer in \([1,k]\). The port partition without this target is insufficient. Because (AD5) preserves the original total, this exact statistic is preserved under its switch.

Under \(\gamma_z=\mu_{uz}\otimes\mu_{T_z}\), the two colors are independent, but \(J\) reads both of them. Thus
\(\operatorname{Cov}_{\gamma_z}(F,J)\) need not vanish. Formula (AD41) identifies the compensating branch covariance that remains after the annular reweighting. If desired, the source-multiplicity note's exact bounded parity-score/wired-exterior covariance (23W) can be substituted for its corresponding local score; its signed nonroot remainder and source ratio must remain. Neither result supplies a sign or a quantitative decay for the branch covariance in (AD41).

A fixed finite exterior approximation of \(J\) can be passed by local count convergence. A genuinely global wired port statistic requires the separately proved marked-component passage; local TV alone does not pass it. Formula (AD41) is already useful as a finite identity or a bound on finite-volume differences, without assuming such a global convergence statement.

The complete surplus record has an additional normalization and selected-occurrence structure. A use of (AD41) there must retain those weights, its original \(W_f\), and the dependence of the statistic on all occurrences before any cutoff is removed. The degree-three averaging in Proposition 2 applies to its stated odd law with denominator \(H_{N,u}\); it does not change that law into the surplus law.

The ghost theorem introduces an additional augmented vacuum. Its color switch automatically preserves the enlarged total, while the original Taylor list is read from the ghost counts of the original sourced color. Those individual ghost counts can move under the switch. Hence that proof's local comparison does not establish preservation or independence of the original selected surplus record. The separately proved logarithmically integrable bad subprobability can be removed in the radial primitive, but its surviving far signed first moment is not bounded by (AD36), (AD41), or the ghost local-TV theorem.

## 7. Adoption boundary and verification record

The audit accepts the peer's finite source-component correction, repeated-marker treatment, full source normalizers, regular-radius \(M^{5/3}\) variance estimate, complete local count passage and precise positive deficit. The review agrees on each of these points. The old source-conditioned exterior covariance has not been assumed small at any stage.

Proposition 1 is new bookkeeping and normalization content: explicit \(Ck\) main errors and \(C_\kappa k\binom{k}{2}M^3/(\chi_M L^2)\) correction, proved above term by term. Proposition 2 uses these factors to retain every Taylor order with its actual denominator. Equation (AD41) exposes the exact remaining joint term rather than treating a local marginal result as mixing.

The primary inputs remain those retained in the audited native sources: [ADC v4](https://arxiv.org/html/1912.07973v4), especially the finite current setting and the all-ratio sliding estimate with its proof, and [Panis v1](https://arxiv.org/html/2406.15243v1), the finite switching convention, P1--P4 and existing current IIC. Their actual proof scopes and earlier normalization repairs are recorded in the ledger. No whole-paper read is claimed. The pair-only two-hit precedent is not imported beyond its source assumptions; (AD9)--(AD13) give the complete multi-source repair.

No mathematical executable, numerical simulation, finite-current truncation or finite-graph enumeration was used in this audit. Source-byte and exact-delta scripts verify identities of documents only. All other unit files remained unchanged. The root requested the explicit cardinality and native susceptibility refinement; this author derived it and the complete average, and a separate amplitude-branch review is requested on the frozen bytes. Pure-power normalization, full-sequence field convergence, a surviving non-Gaussian witness and conformal covariance remain open.
