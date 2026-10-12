# Complete independent review of the four-site native-covariance compensation theorem

**Unit:** Ising 3.3.6. **Reviewer:** /root/native_covariance_development. **Candidate developer:** /root/noncollision_response_review, with research direction and author-side checks by /root. **Date:** 2026-10-12 UTC.

**Verdict: PASS for the entire stated finite scope of NG1–24, both theorems, Proposition 3, every unnumbered proof, example, endpoint and limitation. Required corrections: 0. Optional corrections: 0. Blocking defects: 0. Unresolved claims inside the asserted proved scope: 0. Candidate proof repairs: 0. Complete new independent NG reviews supplied here: 1. Supplemental helpers: 0.**

The exact reviewed [main](inputs/native-four-site-global-compensation.md) has **348 LF / 21751 bytes / CR0**, SHA256 **b4d8dd29c325733e883580f21d7c711f214450c540a871a329d0de45a63ebbf5**, Git blob **e2b025ff8b9db18cd6494517c18b124d9182947c**. Its [author freeze](inputs/author-freeze.json) has **464 LF / 14889 bytes / CR0**, SHA256 **05a6f6daa365071d5771552f44980b8b1c9a9a67946eb8d346e7aca45a02a590**, blob **6147e2b11c410d463d3226306d39d8b4c9d192e3**, and records **18:48:07.283797 UTC**. All eighteen author objects remain unchanged.

The finite result is substantive. The universal identity separates the covariance of the actual parity-conditioned means from one remaining actual conditional covariance. On at most four vertices, the needed conditional covariance has a complete two-value description and a proved nonnegative sign. The resulting bound and its strictness criterion survive the stated at-most-three-terminal eliminations under the exact original marginal. The specified ten-edge cube subgraph is a strict nonseparating example. None of these conclusions resolves unrestricted disjoint-pair sign, arbitrary four-terminal refinement, full-vector association, a scale-uniform floor or the original critical conformal-limit objective, which remains **OPEN**.

## 1. Independence, exact reading and source custody

I did not develop NG, receive its live derivation, or supply a missing hypothesis or replacement proof before this assignment. I first read the NG candidate and formation records as frozen review inputs. I did develop earlier NQ, HC, TG and NV work in the roles disclosed in those packets. In particular, my NQ/HC authorship is material to two current sources, and my NV authorship is material to the preceding research line. Those are source and historical developer roles, not independent votes on those works or NG author roles.

Root and the NG developer supply zero independent NG votes. The NG developer's earlier independent TI review is the paired source report TIR; it is not a second NG review. Earlier NQR/HCR reviewers, BGR, source helpers and author receptions likewise supply no current vote. I used no helper for this review.

I personally read the entire main first as LF1–130, 131–260 and 261–348, then again as one complete numbered LF1–348 display. I read the complete request, source-reading ledger, two checkpoints, author manifest, custody audit and freeze. The two stored canonical-return containers were read through all their metadata/status fields and their full decoded bodies, checked against the separately read sources. An early clipped author-ledger display was replaced by a complete LF1–121 read.

All eight unique retained proof/report sources received **fresh complete personal semantic readings during this review**: NQ 1–205/206–407; NQR 1–145/146–279; BG 1–190/191–365; BGR 1–202; HC 1–200/201–391; HCR 1–145/146–285; TI 1–165/166–302; TIR 1–150/151–289. Their aggregate is **2520 LF / 235281 bytes / CR0**. These are new complete readings of the exact local retained bodies. I do not substitute my earlier exact-byte readings for them, and I do not claim that a local rereading is a fresh remote retrieval.

The canonical pins recorded in the author packet are B31 **6e8d611d948f763d39df4cc336813ea020f6e668** for BG/BGR, B32 **4286cb6dc07f85934a8f1e381a9a30d622f36933** for NQ/NQR and HC/HCR, and B33 **e1b8039a7b5697e417034656ee580833b81ded1d** for TI/TIR. The [reading ledger](source-reading-ledger.md) and structured source manifest give all exact paths, hashes, roles and reading scopes. I made no new GitHub request in this review. The four complete preserved HC/HCR/TI/TIR returns match the saved bodies and their separately recorded blobs. NQ/NQR and BG/BGR match their declared earlier canonical origins.

At **19:00:23.278594 UTC**, the [initial binding audit](initial-binding-audit.json) checked **86 identity declarations across 41 distinct current paths**, all eight source-copy/origin equalities, all four decoded payload/blob relations, the eighteen-file author inventory and eighteen exact reviewer input copies. Every comparison agreed. The audit also reconstructed the former main by restoring only its declared old LF344 source-status sentence; its former hash agrees. This was an in-memory historical identity check, with no author-file edit.

The twelve older guard declarations and four external provenance ledgers in the author manifest were checked as byte metadata. They are not additional newly read recursive proof packets. The large review audit itself was read in complete untruncated ranges, with a clipped combined final range recovered by smaller separate displays. Identity and reading evidence determine which text was examined; the mathematical verdict rests on the hand checks below.

## 2. NG1–3: the original law, both native sectors and all support claims

For a fixed allocation \(\eta\), the map
\[
(\sigma,\sigma')\longleftrightarrow(\sigma,\eta),
\qquad \sigma'=\eta\sigma,
\]
is a bijection. Its exponent is
\[
\sum_{ij}J_{ij}(1+\eta_i\eta_j)\sigma_i\sigma_j.
\]
Every same-color original edge remains at strength \(2J_{ij}\), while every cross-color strength is zero. Thus the conditional spin law is exactly the product of two free zero-field induced-sector laws. It is not a law on a current support, and no conditional boundary field has appeared.

Under normalized counting, one original pair has factor \(2^{-2|V|}/Z_G(J)^2\). Summing the compatible \(\sigma\)'s contributes \(2^{|V|}Z_{G[A_\eta]}(2J)Z_{G[A_\eta^c]}(2J)\). This gives precisely NG2, including \(2^{-|V|}\). Empty normalized partitions equal one.

For an even marked set, the two sector moments multiply. An odd number of marks in either free sector, or in one of its positive-strength connected components, makes the corresponding factor zero by spin flip. Every even moment is nonnegative by finite GKS; every spin product is bounded by one. Hence \(0\le K_A\le1\). The tower gives \(E_\rho K_A=g_A\), and reversal of all overlap signs exchanges the two sector factors, proving \(K_A(-\eta)=K_A(\eta)\).

If \(\eta_A=-1\), the minus sector has odd marked parity and \(K_A=0\), so \(\eta_AK_A=K_A\). Repeated labels cancel by symmetric difference; an empty source gives the constant one. Every finite Boltzmann weight is positive, so every original pattern, compatible replica pair and overlap allocation has positive mass, including zero-strength and disconnected graphs.

These steps independently check the operative NQ1–5 definitions and NG1–3. Finite GKS for nonnegative pair interactions is a named classical input. Neither my own earlier authorship nor NQR's historical verdict replaces the calculation.

## 3. NG4–9: simultaneous parity, exact compensation and repeated constraints

Write \(m=g_A\), \(n=g_B\), \(k=g_{A\triangle B}\), \(D=k-mn\) and \(d=1+m^2+n^2+k^2\). The original GKS inequality gives \(D\ge0\). For every vertex set \(R\), including odd or empty ones, conditional expectation followed by independence gives
\[
E_\rho(K_A\eta_R)
=E(\sigma_A\sigma_R\sigma'_R)
=g_{A\triangle R}g_R.
\]
This is the elementary credited identity NG7. It is already in the BG/NQ character calculation; it does not introduce a new source law. Odd \(R\) is allowed: the corresponding odd original moments vanish.

The indicator
\[
1_E=\frac{(1+\eta_A)(1+\eta_B)}4
\]
is a pointwise identity even when a constraint is automatic or the two constraints coincide. Independence gives \(E\eta_A=m^2\), \(E\eta_B=n^2\) and \(E\eta_{A\triangle B}=k^2\), so
\[
\rho(E)=d/4\ge1/4.
\]
In particular the only conditional covariance used in NG6 is always defined.

The four terms in \(4E(K_A1_E)\) are \(m,m,nk,nk\); the last term uses
\(A\triangle(A\triangle B)=B\). Thus
\[
E(K_A1_E)=(m+nk)/2,\qquad
E(K_B1_E)=(n+mk)/2.
\]
Parity zeros imply \(K_AK_B=0\) off \(E\). With \(c^{++}=\operatorname{Cov}(K_A,K_B\mid E)\), it follows that
\[
E(K_AK_B)=\frac d4c^{++}
 +\frac{(m+nk)(n+mk)}d.
\]
The numerator after subtracting \(mn\) is
\[
(m+nk)(n+mk)-mn(1+m^2+n^2+k^2)
=(m^2+n^2)(k-mn).
\]
This proves NG6 and every term of NG9 without dividing by any moment or covariance.

Let \(\mathcal H=\sigma(\eta_A,\eta_B)\). On any positive-mass stratum other than \(++\), at least one kernel is identically zero. Both its conditional mean and every conditional covariance with it vanish. Therefore the product of the two \(\mathcal H\)-conditional means is supported on \(E\), and the same calculation gives
\[
\operatorname{Cov}(E[K_A\mid\mathcal H],E[K_B\mid\mathcal H])
=\lambda D,\qquad
E\operatorname{Cov}(K_A,K_B\mid\mathcal H)=\frac d4c^{++}.
\]
No conditional mean on an impossible stratum is needed. These are coarse observations of the same original replica space.

| Endpoint | Actual reduction |
|---|---|
| \(A=B\) | \(k=1\), \(n=m\), \(d=2(1+m^2)\), \(E=\{\eta_A=+\}\), \(\lambda=m^2/(1+m^2)\); the remaining conditional covariance is a variance. |
| \(A=\varnothing\) | \(m=1,k=n\), \(d=2(1+n^2)\), \(E=\{\eta_B=+\}\), \(\lambda=1/2\), \(D=c^{++}=0\). |
| \(B=\varnothing\) | The symmetric reduction applies. |
| Both empty | \(d=4\), \(\rho(E)=1\), both kernels are one, and both covariance terms vanish. |
| Overlapping sources | Symmetric difference gives every product and shifted moment; no disjointness was used. |
| A zero source mean | Its nonnegative kernel vanishes everywhere under full support. The displayed formulas remain defined even if a different original covariance is positive. |

**Disposition:** Theorem 1 and NG4–9, including the unnumbered conditional-means statement, pass on the complete finite class.

## 4. NG10–11: both coefficient bounds and the unpaid general term

Direct subtraction gives
\[
\lambda-\frac{m^2}{1+m^2}
=\frac{n^2-m^2k^2}{d(1+m^2)}.
\]
Original GKS applied to \(\sigma_A,\sigma_{A\triangle B}\) gives \(n\ge mk\). All three moments are nonnegative, so the numerator is nonnegative. Exchanging \(A,B\) gives the second lower bound, using \(m\ge nk\). The denominators are strictly positive in every endpoint case.

The ceiling is equivalent to \(1+k^2-m^2-n^2\ge0\). Since \(k\ge mn\ge0\),
\[
1+k^2-m^2-n^2\ge(1-m^2)(1-n^2)\ge0.
\]
The last sign uses \(m,n\in[0,1]\). Thus NG10 is valid even with empty sets or zero correlations. It compares numerical compensation coefficients; it does not supply a sign for the remaining conditional covariance.

Because \(d>0\), NG6 makes nonnegativity of the full covariance equivalent to
\[
c^{++}\ge-\frac{4(m^2+n^2)}{d^2}D.
\]
This is exactly NG11. There is no change of direction and no loss of a factor of four. General parity constraints need not give the membership-pinned lattice used by NQ, and general even kernels need not increase in one allocation orientation. PSD alone does not control a specific off-diagonal entry. The manuscript correctly leaves this general remainder unpaid.

**Disposition:** NG10–11 and their zero-case and scope statements pass.

## 5. NG12–16: the entire four-site posterior and its Gram formula

For \(V=\{1,2,3,4\}\), the constraints \(\eta_{12}=\eta_{34}=+\) force equality within each pair. There are exactly four allocations, grouped by global reversal into the following two orbits:

| Orbit | Native law and vector \((K_{12},K_{34},K_{1234})\) | Unconditional orbit mass |
|---|---|---|
| All four signs equal | Full graph at \(2J\), vector \(\mathbf v_1\) | \(Z_G(2J)/(8Z_G(J)^2)\) |
| The two pair colors opposite | Independent native dimers, vector \(\mathbf v_0=(a,b,ab)\) | \(Z_{12}(2J)Z_{34}(2J)/(8Z_G(J)^2)\) |

For one fixed allocation NG2 contributes \(1/16\) times its native partition product divided by the original squared partition. Each orbit has two allocations; hence the displayed \(1/8\). These masses \(w_1,w_0\) are masses within the event, not probabilities normalized to sum to one. Their sum is \(d_0/4\). Dividing \(w_1\) by that sum gives exactly NG14. Both native partitions are finite and strictly positive, so \(0<q<1\), including zero-strength edges. No fair-color posterior is assumed.

On the opposed-color orbit, each normalized dimer partition is \(\cosh(2J_{ij})\), its pair moment is \(\tanh(2J_{ij})\), and independence gives its four-spin moment \(ab\). On the all-equal orbit the graph includes all six original possible interactions at their doubled strengths. This verifies NG12–14.

Start from the two-dimer graph on the same four vertices and turn on the four cross strengths \(2J_{13},2J_{14},2J_{23},2J_{24}\). Finite GKS applies separately to each of the even monomials \(\sigma_{12},\sigma_{34},\sigma_{1234}\); all three moments can only increase. Therefore \(\boldsymbol\Delta=\mathbf v_1-\mathbf v_0\) is componentwise nonnegative. Writing the conditional vector as \(\mathbf v_0+H\boldsymbol\Delta\), with \(H\) Bernoulli of parameter \(q\), gives
\[
\operatorname{Cov}(\mathbf K\mid E_0)
=q(1-q)\boldsymbol\Delta\boldsymbol\Delta^{\mathsf T}.
\]
This is a finite nonnegative Gram representation itself, proving complete positivity and rank at most one. The entry signs come from \(\boldsymbol\Delta\ge0\), not from PSD alone.

For the disjoint pair choice, \(A\triangle B=1234\). For the pair/four-source choice \(A=12,B=1234\), symmetric difference gives \(34\), and the simultaneous parity event is again \(E_0\). In both cases \(d=d_0\). Substituting the appropriate two coordinates of this conditional Gram matrix into NG6 yields both NG16 lines with exactly their displayed coefficients, \(d_0/4\), and original covariances. Each term is nonnegative by the original and native GKS statements already checked. Relabeling covers every orientation.

**Disposition:** NG12–16, all four allocations, both actual weights, all six arbitrary finite nonnegative strengths and the conditional CP statement pass.

## 6. NG17–18: the complete classification and strict iff

The even subsets of a set of size at most four are empty, pairs, and possibly the whole four-set. Fix a distinct pair \(T\). The manuscript's five cases are exhaustive:

1. For empty \(S\), the kernel is one and both \(D\) and \(c^{++}\) vanish.
2. For \(S=T\), \(c^{++}\) is a conditional variance, and NG6 has \(\lambda=m^2/(1+m^2)\).
3. For another pair sharing one endpoint, \(E\) forces all three marked overlap signs equal. Global reversal preserves the two-kernel vector and identifies its conditional law with the law with these three signs plus. If there is a fourth vertex, its absence or presence in that sector gives exactly two native graphs ordered by adding an unmarked vertex and its nonnegative interactions. GKS raises both pair moments. Their two-value covariance is nonnegative under the actual, possibly unequal weights. With no fourth vertex both values are constant. No monotonicity of an unpinned mixed-color test is assumed.
4. For a disjoint pair, Section 5 gives the required conditional sign.
5. For the whole four-set, Section 5 gives the required conditional sign.

Thus NG6 proves the lower bound \(\lambda D\) in every case. An unused isolated fourth vertex changes neither the original retained law nor the relevant native moments; its normalized partition factor is one. This justifies the auxiliary four-site representation when used.

The upper bound needs NQ's **entrywise** ceiling. I rechecked it from the replica averages \(Y_A=(\sigma_A+\sigma'_A)/2\). Independence gives
\(\operatorname{Cov}(Y_A,Y_B)=D/2\). Given \(\eta\),
\[
Y_A=1_{\{\eta_A=+\}}\sigma_A,\qquad E(Y_A\mid\eta)=K_A.
\]
Total covariance gives
\[
\frac D2-\operatorname{Cov}_\rho(K_A,K_B)
=E_\rho\!\left[
1_{\{\eta_A=\eta_B=+\}}
\operatorname{Cov}_{\nu_\eta}(\sigma_A,\sigma_B)
\right]\ge0.
\]
The last sign is native GKS on the actual free ferromagnet with zero cross-sector couplings. Its PSD interpretation is a separate statement; the displayed GKS sign supplies the needed entrywise bound. This verifies exactly the use of NQ12 in NG17.

For strictness, if \(m,n,D>0\), then \(\lambda>0\) and the lower bound is strictly positive. Conversely, if either mean is zero, full support and the nonnegative native kernel force that kernel to vanish pointwise, so its covariance is zero. If \(D=0\), NG17 squeezes the covariance between zero and zero. Since all three factors are nonnegative, these alternatives exhaust failure of \(mnD>0\). This proves both directions of NG18, without division by a possibly zero mean or covariance.

The argument includes a repeated pair, an empty source, disconnected graphs, missing edges and arbitrary finite zero strengths. Infinite strengths are excluded by the hypotheses. Nonempty original monomials need not have positive means, and no such assumption is hidden in the classification.

For the unnumbered even-vector consequence on four vertices, every distinct nonconstant coordinate pair is either pair/pair or pair/four-source and has just been covered. The only remaining nonconstant case is the variance of \(K_{1234}\), which is nonnegative. Constant coordinates have zero covariance. This proves the asserted entrywise statement and does not prove association of arbitrary increasing functions.

**Disposition:** Theorem 2, NG17–18, the complete five-way table, all equality cases and the stated finite even-vector consequence pass.

## 7. NG19–22: the exact whole covariance at the HC point

HC's parameters are native hyperbolic tangents. Write the original strengths \(J_{12}=J_{34}=A\) and the four cross strengths \(C\). From \(\tanh(2A)=1/2\),
\[
e^{4A}=3,\qquad e^{2A}=\sqrt3.
\]
From \(\tanh(2C)=1/\sqrt2\),
\[
\cosh(4C)=\frac{1+\tanh^2(2C)}{1-\tanh^2(2C)}=3.
\]
These are finite positive original strengths, not original strengths whose own tangents equal the displayed parameters.

The change of coordinates from four spins to \((\sigma_1,r,s,t)\), with \(r=\sigma_1\sigma_2\), \(s=\sigma_3\sigma_4\), \(t=\sigma_1\sigma_3\), is bijective. The root sign drops out, and the energy becomes
\[
Ar+As+Ct(1+r)(1+s).
\]
Uniform averaging of \(t\) gives the following four original weights for \(r,s\), before their common factor \(1/4\):
\[
\begin{array}{c|cccc}
(r,s)&(+,+)&(+,-)&(-,+)&(-,-)\\ \hline
\text{weight}&e^{2A}\cosh4C&1&1&e^{-2A}.
\end{array}
\]
Thus, with \(L=5+\sqrt3\),
\[
Z_G(J)=\frac{3\sqrt3+2+1/\sqrt3}{4}
=\frac{L}{2\sqrt3}.
\]
The numerator for either pair mean is
\((3\sqrt3-1/\sqrt3)/4=2/\sqrt3\). The numerator for the four-spin mean is
\((3\sqrt3-2+1/\sqrt3)/4=(5-\sqrt3)/(2\sqrt3)\). Division gives exactly NG20. In particular,
\[
D_{12,34}
=\frac{(5-\sqrt3)(5+\sqrt3)-16}{L^2}
=\frac6{L^2}.
\]

At the native strengths, replace \(A,C\) by \(2A,2C\). Then \(e^{4A}=3\), \(e^{-4A}=1/3\), and \(\cosh8C=2\cosh^2(4C)-1=17\). Therefore
\[
Z_G(2J)=\frac{51+2+1/3}{4}=\frac{40}{3}.
\]
The native pair numerator is \((51-1/3)/4=38/3\), yielding \(19/20\). Also
\[
Z_{12}(2J)Z_{34}(2J)=\cosh^2(2A)
=\frac1{1-(1/2)^2}=\frac43.
\]
Using \(Z_G(J)^2=L^2/12\) in the original orbit weights gives \(w_1=20/L^2\), \(w_0=2/L^2\) and \(q=10/11\), as in NG21.

Only these two orbits contribute to \(K_{12}K_{34}\). Subtracting the original mean product gives
\[
\begin{aligned}
\operatorname{Cov}_\rho(K_{12},K_{34})
&=\frac1{L^2}\left[
20\frac{361}{400}+2\frac14-16\right]\\
&=\frac{361+10-320}{20L^2}
=\frac{51}{20L^2}
=\frac{17}{40}D_{12,34}>0.
\end{aligned}
\]
This checks the complete NG22 fraction by hand. As a further consistency check, \(d=4(w_1+w_0)=88/L^2\), \(\lambda=4/11\), and \(\Delta_{12}=\Delta_{34}=9/20\). NG16's two summands are \(24/(11L^2)\) and \(81/(220L^2)\), which add to the same value. This is a review check of the existing formula, not a repair or new hypothesis.

I also checked the precise HC comparison being contrasted with this result. Under the current support \(\{12\}\), the invariant pair-kernel average is \((f_0+2f_1+f_2)/4\); under \(\{12,34\}\), it is \((f_0+f_2)/2\). HC's native integrations at the same point give \(f_0=1/2,f_1=4/5,f_2=19/20\), so the values are \(61/80\) and \(58/80\). Both supports have positive original sourceless double-current probability, witnessed by even multiplicity two on the displayed support edges in one current and zero in the other. Their probabilities are bounded below by the positive finite quantities in HC17.

The whole HC coupling proof was read, including its labeled-copy count and normalized current convolution
\[
\sum_{\substack{n_1+n_2=n\\ \partial n_1=\varnothing,\ \partial n_2=T}}
w_J(n_1)w_J(n_2)
=2^{\kappa(n)-|V|}w_{2J}(n)
\quad(\partial n=T).
\]
The spanning-forest parity count fixes each forest edge after the other labeled copies are chosen, including isolated vertices; this gives the displayed power of two. Summing compatible component colors then produces the exact original overlap marginal, or its \(K_T/g_T\) tilt when \(g_T>0\). This keeps the common coloring function tied to the full native agreement graph, not merely to the sparse current support. HC's remainder and parameter-family calculations do not claim a full covariance sign.

No new primary HJK reading or whole-current-law domination is inferred here. NG22 is a direct original-spin evaluation independent of such domination. The valid negative conditional-support increment and the strictly positive full native covariance coexist without contradiction.

**Disposition:** NG19–22, all half-strength conversions, original and native normalizations, support positivity and the exact whole-law/support distinction pass.

## 8. NG23: checking the complete TI proof before transferring a bound

The retained set \(W\) has at most four vertices, and each interior \(I_\alpha\) meets it through at most three distinct attachment vertices. No positive edge joins different interiors. All marked sets remain in \(W\). The application needs the actual original marginal and an entrywise nonnegative native covariance increment, not merely a formal effective coupling or a PSD difference. I checked the complete TI and TIR bodies for those requirements.

### 8.1 Exact original pair law after elimination

Assign every original retained-retained edge to the retained graph before forming the decoration. This is a reassignment of the same Hamiltonian. For one decoration, summing its interior gives the positive finite boundary weight
\[
F(s)=2^{-|I|}\sum_\tau e^{H_{\rm dec}(s,\tau)}.
\]
Zero field gives \(F(-s)=F(s)\). With zero or one terminal it is constant. With two terminals it has form \(Ce^{L_{12}s_1s_2}\), with
\(L_{12}=\tfrac12\log[F(+,+)/F(+,-)]\ge0\) by original GKS on the isolated decoration.

For three terminals, let \(w_0=F(+,+,+)\), \(w_1=F(-,+,+)\), \(w_2=F(+,-,+)\), \(w_3=F(+,+,-)\). Every even function of three signs is a linear combination of \(1,s_1s_2,s_1s_3,s_2s_3\). Applying this to \(\log F\) gives TI7–8, in particular
\[
4L_{12}=\log\frac{w_0w_3}{w_1w_2},
\quad
4L_{13}=\log\frac{w_0w_2}{w_1w_3},
\quad
4L_{23}=\log\frac{w_0w_1}{w_2w_3}.
\]
Pinning the remaining terminal in the original decoration leaves a finite spin FKG measure. For example, pinning terminal 3 plus gives two-spin covariance
\[
\frac{4(w_0w_3-w_1w_2)}{(w_0+w_1+w_2+w_3)^2}\ge0.
\]
The other pins give the other signs. Every \(L_{ij}\) is therefore finite and nonnegative. This is a proof of the effective signs under the actual original law, not an assumption of them.

Multiplying the retained density by these factors adds their pair strengths to the original retained strengths. Finite sums over disjoint interiors commute. The final law \(\bar\mu\) is exactly the original spin marginal on \(W\) and is a finite free zero-field pair ferromagnet. Restricting two independent replicas gives \(\bar\mu\otimes\bar\mu\). Its native model doubles the resulting original strengths once. Eliminating a decoration already at \(2J\) would give a different operation and is not used.

### 8.2 The actual membership-pinned order and complete covariance increment

The operative NQ partition argument is fully present in the source, and I checked it again. Split two induced sets into their common part \(M\) and exclusive parts \(X,Y\). Scale \(M\!-\!Y\) interactions in both the large graph and the \(M\cup Y\) graph, and scale \(X\!-\!Y\) only in the former. At scale zero the \(Y\) partition factors cancel. The derivative of the logarithmic partition difference is the sum of larger-minus-smaller edge correlations and nonnegative cross-edge correlations. Adding \(X\) as isolated vertices and then turning on its nonnegative edges makes each difference nonnegative by GKS. Integrating proves \(Z_BZ_C\le Z_{B\cup C}Z_{B\cap C}\); normalized powers of two cancel.

Multiplying this inequality by its complement version makes the exact allocation weight \(Z_A(2J)Z_{A^c}(2J)\) log-supermodular. Fixing any individual memberships, in either color, restricts it to a positive Boolean lattice. The finite FKG theorem therefore applies to that actual posterior. Complementing all remaining coordinates preserves its lattice inequality. This proves the precise pinned law required by TI; it gives no arbitrary parity-pinning theorem.

Fix the complete retained overlap \(\xi=\eta|_W\). Among at most three boundary vertices, choose a color \(\varepsilon\) that contains the unique majority if there is one; if both color counts are at most one, either orientation works. The opposite color meets the decoration through at most one terminal.

An arbitrary free zero-field attachment through at most one vertex has an interior partition independent of that vertex's spin sign, by flipping all attached spins. Its factor cancels from the **entire** retained marginal. Hence the opposite-color contribution to every retained even kernel is constant on the interior allocation fiber. An odd marked sector gives the identically zero kernel. Otherwise this constant is nonnegative, and growing the \(\varepsilon\)-sector raises its fixed even moment by native domain GKS. Thus all retained even kernels are simultaneously nonnegative and increasing in \(z_x=1_{\{\eta_x=\varepsilon\}}\) on the same actual positive FKG fiber.

TI's completely positive conclusion is justified by its conditional martingale argument. Reveal interior coordinates in order. At a prefix \(a\), let \(p=q_\xi(z_j=1\mid a)\), and let \(d_j(a)\) be the vector of differences of conditional kernel means between \(z_j=1\) and \(z_j=0\). Prefix pinning preserves FKG, so
\[
p(1-p)d_{i,j}(a)=\operatorname{Cov}(K_{S_i},z_j\mid a)\ge0.
\]
Strict positivity gives \(0<p<1\), hence \(d_j(a)\ge0\) entrywise. The Doob increment is \((z_j-p)d_j(a)\); distinct increments are orthogonal. Consequently
\[
\operatorname{Cov}(K\mid\xi)
=\sum_{j,a}q_\xi(a)p_j(a)(1-p_j(a))
d_j(a)d_j(a)^{\mathsf T}.
\]
This is a finite sum of nonnegative Gram vectors, including the empty sum when there is no interior. It proves CP itself, not only PSD plus entrywise nonnegativity.

The conditional expectation tower gives
\[
E(K_S\mid\xi)=E_{\bar\mu\otimes\bar\mu}(\sigma_S\mid\xi)=\bar K_S.
\]
Averaging the displayed Gram matrices and applying total covariance gives exactly NG23. At successive eliminations the added edges lie only in the permanently retained set \(W\), so they do not enter another interior or enlarge its boundary. Every intermediate law is the true original marginal on the remaining vertices, and the overlap sigma-algebras are genuinely nested. The finite sum of stepwise CP increments is CP.

The full TI product statement was also read and checked: on each fiber a product of preceding nonnegative increasing kernels remains increasing, so FKG induction gives the product comparison, including repetitions and empty lists. NG does not use this to claim arbitrary signed-polynomial order or unconditional association.

### 8.3 Transfer, strictness and the four-terminal boundary

All original retained moments \(m,n,k\), hence \(D\) and \(\lambda\), are identical under the full law and its actual retained marginal. Applying the four-site theorem to \(\bar G\) and adding the nonnegative entry \(R_{T,S}\) gives the same lower bound for the full native covariance. NQ's entrywise half ceiling is applied anew to the full graph for the upper bound. The zero-mean and zero-\(D\) arguments then give the full strictness equivalence exactly as in Section 6.

This does not identify the full kernels with the reduced native kernels pointwise; the tower identifies the latter with conditional means of the former. It also does not assume that different decoration overlap laws are independent.

The four-terminal exclusion is real. In TI's free four-leaf star, independent original tree bonds give independent overlap-edge variables with plus probability \(p=(1+\tanh^2J)/2\). For disjoint leaf pairs the full native kernels depend on disjoint such variables, so their full covariance is zero. On the retained pattern \(++--\), the two center colors give \((u^2,0)\) or \((0,u^2)\) equally, where \(u=\tanh2J\), giving conditional covariance \(-u^4/4\). The complete average is
\[
-\frac{u^4p^2(1-p)^2(2p-1)^2}
 {2[p^4+(1-p)^4]}<0\qquad(J>0).
\]
The all-equal retained patterns give the positive term \(u^4p^4(1-p)^4/[p^4+(1-p)^4]\), and the two opposed-pair patterns give \(-u^4p^2(1-p)^2/2\); every other pattern has zero contribution. This checks the whole averaged sign and preserves the distinction between full covariance and covariance increment. A general four-terminal marginal can have a four-spin term and is not silently put in the pair class.

**Disposition:** Proposition 3 and NG23 pass with the actual original marginal, all marks retained, the stated attachment restriction, the full finite TI proof and the entrywise direction intact.

## 9. The K4 subdivisions and NG24's strict nearest-neighbor example

For a finite free path with original strengths \(J_e\), choose its first spin and its successive bond variables. The root is fair and the bonds are independent with means \(\tanh J_e\). The endpoint spin product has mean \(\prod_e\tanh J_e\). Its two-terminal original marginal is therefore the zero-field pair law with effective strength
\[
\operatorname{arctanh}\!\left(\prod_e\tanh J_e\right).
\]
Every strength is finite, so the product is strictly below one; zero edges give effective strength zero. This derives the path formula used after NG23 without a native-strength substitution. A direct path has no interior and its original edge remains in the retained graph.

In a K4 subdivision with the stated internally disjoint paths and no extra edges between different interiors, each nontrivial path interior has two retained terminals. The TI hypotheses hold even for arbitrarily long finite paths and arbitrary finite inhomogeneous strengths. The conclusion concerns the four original branch vertices as retained marks.

For the specified cube example, the full paths are:

| Pair | Complete nearest-neighbor path | Effective original strength |
|---|---|---|
| \(ab\) | \(110,111\) | \(J\) |
| \(bc\) | \(111,101\) | \(J\) |
| \(cd\) | \(101,001\) | \(J\) |
| \(ac\) | \(110,100,101\) | \(\operatorname{arctanh}(\tanh^2J)\) |
| \(bd\) | \(111,011,001\) | \(\operatorname{arctanh}(\tanh^2J)\) |
| \(ad\) | \(110,010,000,001\) | \(\operatorname{arctanh}(\tanh^3J)\) |

Each consecutive pair differs in exactly one coordinate. The paths have disjoint edge sets, with interiors \(\{100\}\), \(\{011\}\) and \(\{010,000\}\). They account for the ten present edges. The only other cube edges are \(000\!-\!100\) and \(010\!-\!011\), each joining different interiors; both are explicitly absent. This verifies the decomposition against the full cube adjacency, not a presumed embedding of a complete graph.

When \(J>0\) is finite, all six effective original strengths are positive. Removing \(a,b\) leaves the present edge \(cd\), and removing \(c,d\) leaves the present edge \(ab\). Thus neither marked pair separates the other. The comparison is a finite nonseparating example under Proposition 3.

For the strict original covariance, take labels \(1=a,2=b,3=c,4=d\), with cross strengths \(x_{13},x_{14},x_{23},x_{24}>0\). The original \(r=\sigma_1\sigma_2,s=\sigma_3\sigma_4\) table has weights
\[
\begin{array}{c|cccc}
(r,s)&(+,+)&(+,-)&(-,+)&(-,-)\\ \hline
w_{rs}&e^{J_{12}+J_{34}}\cosh U&
e^{J_{12}-J_{34}}\cosh V&
e^{-J_{12}+J_{34}}\cosh W&
e^{-J_{12}-J_{34}}\cosh X ,
\end{array}
\]
where \(U,V,W,X\) have exactly the signs in NG24. This follows by averaging the remaining sign \(t=\sigma_1\sigma_3\) in
\[
J_{12}r+J_{34}s+
t(x_{13}+s x_{14}+r x_{23}+rs x_{24}).
\]
For two binary signs,
\[
\operatorname{Cov}(r,s)
=\frac{4(w_{++}w_{--}-w_{+-}w_{-+})}
       {(\sum_{r,s}w_{rs})^2}.
\]
Both direct-strength exponential factors cancel in the determinant numerator.

Put \(a_0=x_{13}\), \(b_0=x_{14}\), \(c_0=x_{23}\), \(d_0=x_{24}\) just for the following identity. Product-to-sum gives
\[
\begin{aligned}
\cosh U\cosh X-\cosh V\cosh W
={}&\frac12[\cosh2(a_0+d_0)-\cosh2(a_0-d_0)]\\
&+\frac12[\cosh2(b_0+c_0)-\cosh2(b_0-c_0)]\\
={}&\sinh(2a_0)\sinh(2d_0)
   +\sinh(2b_0)\sinh(2c_0)>0.
\end{aligned}
\]
This proves NG24 and the strict original \(D\), with a positive finite denominator. The direct retained strengths \(J_{12}=J_{34}=J>0\) give \(g_{12}\ge\tanh J>0\), \(g_{34}\ge\tanh J>0\) by original GKS after adding the other interactions. Proposition 3's strictness criterion therefore yields the stated strictly positive full native covariance for every finite common \(J>0\).

This does not add either omitted cube edge, an arbitrary exterior, or any infinite lattice. No weak added-edge estimate or numerical calculation enters the example.

**Disposition:** The subdivision consequence, all ten edges, both omissions, all six original effective strengths, separator failure, NG24 and the asserted strict finite covariance pass.

## 10. Formation, deduplication and the exact source boundary

Both historical checkpoints were read completely and remain unchanged. Checkpoint 01 reconstructs the forest baseline from independent original bond variables. For sources even in every tree component, its support \(F_S\) gives
\[
K_S=u_{F_S}\prod_{e\in F_S}1_{\{z_e=+\}},
\qquad
\operatorname{Cov}(K_A,K_B)
=u_{F_A}u_{F_B}p_{F_A\cup F_B}
 (1-p_{F_A\cap F_B}).
\]
The original root/bond change of variables gives the independent \(z_e\) with \(p_e=(1+\tanh^2J_e)/2\). If a component has odd marked parity, its kernel vanishes. On the positive-strength forest, nonzero factors have \(u_e>0\) and \(p_e<1\); the stated strict iff is therefore correct. A whole finite list consists of nonnegative increasing functions of independent edge-overlap indicators, proving its association in that order. This is not association in the original site-allocation order. The disjoint leaf pairs in the four-star have disjoint edge supports and zero full covariance.

The final ledger correctly credits this forest/Walsh reconstruction to the existing BG/AD ingredients and credits NG7 to the elementary BG/NQ character calculation. BG's full property P is stronger than the present pair-even covariance statement. Its articulation proof factors the actual original block coordinates and multiplies inequalities of nonnegative numerical expectations; it is not invoked with only NG17 as a block hypothesis. BG's GS-dependent infinite native-loss interpretation is not an NG premise.

Checkpoint 02's secondary weak-addition estimate is also consistent as a finite benchmark. For a forest baseline, the product of two fixed native kernels has a nonnegative expansion in even overlap characters. Native GKS raises the full kernels pointwise when original nonnegative edges are added. Original GKS raises the squared even moments that are the expectations of these overlap characters. Thus the new product expectation is at least the old one. Each original mean increases by at most the total added strength \(a\), since its edge derivative is a spin-monomial covariance bounded by one. Subtracting the product of the two resulting mean bounds gives
\[
\operatorname{Cov}_{\rm new}\ge
c_F-a(g_A^F+g_B^F)-a^2.
\]
This establishes the historical benchmark at its stated scope; it is not needed by NG17, NG23 or the ten-edge example and is not a critical-uniform conclusion.

The author ledger separates six reused personal whole-source readings from two new HC/HCR readings, and separates those semantic claims from the later four canonical fetch verifications. The historical custody audit's phrase that HC reading was being completed is a progress state; the later ledger records its completion. The final LF344 sentence adds the actual B33 TI/TIR fresh-return identity status and changes no mathematical text. The previous-main identity reconstructed from that sole line agrees with the author's record. These histories are preserved, not rewritten as a new source review.

For this review, all eight proof/report bodies were instead newly read in full. Their previous verdicts do not replace those readings or the analytic checks in this report. The source chain roles are:

| Actor or prior work | Role retained here | Independent NG votes |
|---|---|---:|
| NG developer and root | Current author/development activities | 0 |
| This reviewer in NQ, HC, TG and NV | Earlier developer/source roles, explicitly disclosed | 0 |
| NQ's preceding NK and multiplier contributors | Credited earlier source development | 0 |
| NQR and HCR lead reviewer, /root/two_terminal_review | Earlier complete source reviews | 0 |
| Their earlier scoped helpers | Only the scopes stated in the full paired reports; no current helper adoption | 0 |
| BG author /root/peer_survey_early and root | Earlier source development | 0 |
| BGR reviewer /root/peer_survey_recent | Earlier independent BG review with its own disclosed GS/AD/cycle roles | 0 |
| TI author root and TIR reviewer /root/noncollision_response_review | Earlier source author and complete review, respectively; TIR's reviewer is the present NG developer | 0 |
| Current review | One whole nonauthor NG assessment by /root/native_covariance_development | 1 total |

Finite original/native GKS and, inside TI's explicitly proved pinning argument, the finite positive FKG lattice theorem remain named classical inputs. No new reading of their original primary papers is claimed. I did not newly retrieve HJK for NG; its coupling is contextual to HC and is not a premise of NG's direct compensation and four-site proofs. The full HCR report describes its reviewer's actual operative HJK renderer ranges, not a full-paper reading inherited by me.

AD/ADR, SQ/SQR, WB/WBR, GS/GSR, CM/CMR, TT/TTR, CN and deeper recursive source receipts or primary texts are not freshly adopted as NG proof premises. My prior readings of some of them remain historical. The finite NQ partition/domain argument and the full TI elimination/refinement proof needed here are present in the sources that were fully read and checked.

## 11. Complete endpoint and limitation audit

| Case or proposed extension | Disposition |
|---|---|
| Zero strengths and missing edges | All original/native weights remain finite positive; zero-strength connectivity is not mistaken for a positive path. |
| Disconnected graph or native component | Odd marked component parity makes its free moment zero; all covariance identities retain these zeros. |
| Empty or repeated sources and repeated parity constraints | Exact indicator algebra and conditional variances remain valid; impossible strata are not conditioned upon. |
| A zero original source mean | Its native kernel vanishes pointwise by nonnegativity and full support. |
| Zero original covariance in the proved graph class | The lower bound and half ceiling force zero native covariance. |
| Fewer than four vertices | The classification is exhaustive; an unmarked isolated vertex may be added without changing the law on existing vertices. |
| All six four-site strengths arbitrary | Native GKS requires only finite nonnegativity; no symmetry or weak-coupling condition is imposed. |
| Several decorations sharing retained terminals | Original boundary factors multiply and their pair strengths add; the overlap laws need not be independent. |
| A zero effective coupling or detached interior | Its factor is finite; constant attachments and the empty martingale sum cause no singularity. |
| Marks in an eliminated interior | Excluded. The proof preserves retained monomials and does not replace removed marks by retained ones. |
| Four-terminal decoration | The boundary-size-only CP extension fails on the exact TI star; no unrestricted pair-law closure is assumed. |
| Full even-vector entrywise sign on four sites | Correct from the complete pair-even cases and the remaining variance; no association conclusion follows. |
| General larger graph | NG6 and NG10 remain exact, while the signed conditional requirement NG11 is still unpaid. |
| K4 subdivision | Valid only with the stated separated interiors and fixed four retained branch vertices. |
| Ten-edge cube subgraph | Strict full native covariance holds for the specified pair and each finite common \(J>0\); the graph has two absent cube edges. |
| Full cube, full box or arbitrary exterior | Not proved by the finite example or by its TI decomposition. |
| Infinite volume or scale-dependent sources | No conditional-state passage, rate or uniform retained amount is supplied here. |

The coefficient \(\lambda\) and the strict covariances may shrink in graph families. Finite positivity supplies no positive macroscopic response or Gaussian retention fraction by itself. PSD does not replace entrywise sign; a nonnegative conditional Gram formula does not imply unconditional association; native pair-even covariance does not supply BG's complete two-replica coefficient property. The manuscript keeps all these distinctions.

No exponent, pure-power normalization, all-real-mesh uniqueness, full OS/SCT/Möbius conclusion, non-Gaussian floor or resolution of the prescribed three-dimensional conformal-limit target follows. These are accurately stated boundaries, not unresolved steps within the finite theorems.

## 12. Claim coverage, corrections and final preservation

| Requested item / manuscript range | Verdict and substantive location |
|---|---|
| Request 1; NG1–3 | PASS; original normalization, both free native sectors and all support claims in Section 2 |
| Request 2; NG4–9 and conditional-means interpretation | PASS; exact indicator algebra and every repeated/empty case in Section 3 |
| Request 3; NG10–11 | PASS; both GKS comparisons, ceiling and exact unpaid term in Section 4 |
| Request 4; NG12–14 | PASS; complete allocation orbits, actual weights and original/native distinction in Section 5 |
| Request 5; NG15–16 | PASS; all three native GKS increments, CP formula and both covariance identities in Section 5 |
| Request 6; NG17–18 and all five source cases | PASS; exhaustive classification, entrywise half ceiling and both strictness directions in Section 6 |
| Request 7; NG19–22 | PASS; direct original/native partitions, exact moments, support comparison and full covariance in Section 7 |
| Request 8; NG23 / Proposition 3 | PASS; complete TI proof interface, original marginal, common order, CP and nesting in Section 8 |
| Request 9; subdivision, cube and NG24 | PASS; every edge, path, effective strength and determinant in Section 9 |
| Request 10; formation, credit and all open boundaries | PASS; Sections 1, 10 and 11 and the complete accompanying records |
| Both historical checkpoints and their unnumbered benchmarks | Correct within their stated finite scopes, with baseline credit and pending-history distinctions retained; Section 10 |

**Required corrections 0; optional corrections 0; blocking defects 0; unresolved asserted-scope claims 0; reviewer-supplied proof repairs 0. One complete new nonauthor NG review, zero supplemental reviewers and zero additional source/author votes.** No candidate amendment, hidden repair or replacement version is required.

The [reading ledger](source-reading-ledger.md), structured source manifest, initial audit, saved checkpoint, final receipt and external receipt identity accompany this report. The complete saved report and every newly formed review record receive actual readback before the final receipt is formed. The saved receipt is then read completely and the final identities, copied-body equalities and unchanged-input checks are performed. Its own identity is reported outside itself.

Only **native-four-site-compensation-review/** is written in this task. All eighteen frozen candidate objects, source origins, older author and review packets, repository, other units and Forum remain read-only. No AGENTS2 contents were read and no received helper was executed. No mathematical, numerical, symbolic, enumeration, parameter-scan, simulation, CAS, old checker or Actions program was run. All mathematics and exact fractions above were checked by hand. Python was used only through **uv run --no-project** for text/file/JSON/byte/LF/CR/hash operations.

The complete frozen finite NG manuscript passes this independent review. Actual author reception is a separate subsequent act. The original full non-Gaussian three-dimensional Ising conformal-limit objective remains **OPEN**.
