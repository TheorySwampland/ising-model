# Complete nonauthor review of the uniform cubic posterior theorem

2026-10-08 UTC. Ising 3.3.5, batch 22. Reviewer: source_audit22 (/root/source_audit22). Author of the reviewed manuscript: root.

**Verdict: PASS for UC1–UC24 and all accompanying proof and scope paragraphs. No substantive mathematical, normalization, infinite-passage, or strength-schedule correction is required.**

The accepted conclusions concern the actual complete Ising-plus-Gaussian observation, the original full Gaussian source, every real \(R\ge1\), and \(0<t\le1\):
\[
\left|\frac{P_G(R,t)-P_{\rm lin}(R,t)}{t^3V_R}-J_3(R)\right|\le11t,
\qquad
\frac{E|E[X_R\mid Y(R,t)]-\widehat X_{R,t}|^2}{t^3V_R}\le13t.
\]
The estimator is the exact linear projection minus the displayed original-source cubic normal-ordered with the actual covariance \(I+tA\). These are absolute errors after cubic normalization. They are not errors divided by \(J_3\), and no positive limiting amplitude follows.

## 1. Exact accepted body and reviewer independence

The complete reviewed [uniform-cubic-posterior.md](uniform-cubic-posterior.md) has:

| Identity | Value |
|---|---|
| UTF-8 bytes | 15968 |
| Literal LF | 278 |
| Git blob | 29600010dd0c2aa71d48c72d6f1f78b8e368fbbe |
| SHA-256 | 5c121b330f902572a18a55b5b38a7166b183d4eebe1d009aca4d9bec8da804c3 |

All 278 LF, UC1–UC24, the unnumbered finite-current pairing proof, all repeated-label conventions, the full-observation contraction argument, and every final scope paragraph were read. The author's reported control-character repair preceded the supplied freeze; this review binds the resulting exact body above, not an earlier outline or draft.

This is an independent nonauthor, nonblind analytic review. The author sent an outline while the separate capacity review was finishing and then assigned the completed UC manuscript. I did not supply the finite cubic route, derive its contraction estimate for the author, select or write this manuscript, revise it, or run its checks. Reconstructing its proof for this review is review work. My prior review of the separate FD premise is not a second independent UC review, and the author's calculations are not counted as independent review votes.

## 2. Actual inputs, complete readings, and source boundaries

The direct finite upper premise is the exact frozen FD theorem. Its main was completely reread for UC. Its review was fully read back when I froze it earlier in this same batch; both identities were checked again and remain unchanged.

The complete DE main and review, and the complete PE main, were freshly read earlier in this same batch during the FD review. Their identities were checked unchanged for UC. PE LF1–115 was additionally reread for the estimator and schedule comparison. The following table distinguishes these actual readings from a claim to replay every ancestor.

| Input | Bytes / LF | Git blob | Actual reading in this batch |
|---|---:|---|---|
| [FD main](finite-strength-deletion-energy.md) | 16779 /273 | 8f3f6ab6b46b35a64af11e5e6fbd081345caed0f | Complete for its earlier review and again for UC |
| [FD review](review-finite-strength-deletion-energy.md) | 17647 /197 | 834f036b6f95953ffa7b67fc8861ce03a9e1498e | Complete readback at my earlier freeze; identity rechecked |
| [DE main](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/deletion-energy-response.md) | 28592 /371 | 17865c6a8961b1b8f948e45893af0626473bb3e1 | Complete during the FD review; unchanged identity rechecked |
| [DE review](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/deletion-energy-review.md) | 19987 /284 | c122309bbd558bd0f0f116463b769df2bbc09e92 | Complete during the FD review; unchanged identity rechecked |
| [PE main](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/posterior-cubic-energy.md) | 18837 /283 | 1839577089baefe3086f2005038ed7e530201b0d | Complete during the FD review; LF1–115 additionally reread for UC |

Their SHA-256 values in the same order are:

- FD main: edcbd10879e669e1113897d7c43952dd7c10571640b96983a50cfb8d168b2f6a.
- FD review: e5058b11bf9957be2eb6d7e1e3c24340cd0c03069f5af27572a79083be4ea0f8.
- DE main: 099df2dbaad112645f2d77241e62549d94b2bcb86e8cd36581e4dff6c72c6070.
- DE review: 80252dd018700ba7337de03ae442516fe8f04165716896d259a6dd4651eea6d3.
- PE main: 327ba2be1cfd1c3f543f8d360ac82964cd24a9373e518a310b428f5df8c2bd55.

DE and PE match the complete own-unit tree 7a6898ed5d1f33028991edd728a75d9de154ebdc at pinned commit a6b635ee3226ae73f2ccac7c27933a2dcabcc96a. FD and its review are new frozen batch-22 artifacts, not bodies already present at that initial pin.

The adopted interfaces are FD21's finite upper estimate, FD15/DE's finite fourth-square bound, FD's explicit repeated-label four-cumulant switching identity, and FD23's all-real Gaussian normalization and finite-observation spin passage. UC reconstructs its own even-moment pairing inequality from ordinary switching; it does not rely on a new sixth-cumulant sign or a legacy high-Hermite checker.

For the incidental growing-window sentence I separately read the complete GW §6, LF470–703, in [growing-scale-defect-propagation.md](growing-scale-defect-propagation.md), author version 2: 40715 B /1018 LF, blob 4e50b2a2418e11e5469f9fcc0b0396da0227aafa, SHA-256 45f1206c384a526d29ca36b25b23be9799b6f3da8bc97fb89f28d0ce3fdb8814. An earlier composite display of that large manuscript was truncated; I do not claim a complete GW reading or independent review. GW is not a premise of UC1–UC2. Its own theorem and review retain their separate status.

I did not freshly replay all NW/DE/TE primary or current-construction ancestors, PE's separate review, GW's complete proof/review, or the other batch's finite-capacity programs. Exact source paths, identities, and these reading boundaries are retained in scratch batch22-audit-uc-review-inputs.json.

## 3. Finite normalization and the tensor contraction

UC3–UC5 keep the original full-graph marginal on the observed sites. The target is \(X=\sum_xw_x\sigma_x\), \(V>0\), with nonnegative source and observation rates. The covariance of \(Y\) is exactly \(C_t=I+tA\) and its covariance with \(X\) is \(\sqrt t f\), so
\[
L_t=\sqrt t\,f^{\mathsf T}(I+tA)^{-1}Y
\]
is the exact linear projection. The residual posterior \(E[R_t\mid Y]=E[X\mid Y]-L_t\) has squared norm \(N_t=P_G-P_{\rm lin}\). No reference Gaussian output replaces the actual output law.

The four-mark switching identity gives, with every physical coincidence retained,
\[
0\le-\kappa_4(\sigma_x,\sigma_i,\sigma_j,\sigma_k)
\le2G_{xi}G_{jk}.
\]
Smearing the original nonnegative \(w_x\) and multiplying the three observation factors yields \(0\le a_{ijk}\le2f_iA_{jk}\). Symmetry permits each placement of the distinguished feature leg. Thus
\[
p_k=\sum_{i,j}a_{ijk}A_{ij}
\le2\sum_{i,j}f_iA_{jk}A_{ij}
=2(A^2f)_k.
\]
There is no lost multiplicity or changed source in UC7.

The covariance block of \((X,s)\) is positive semidefinite. For a unit vector \(u\), Cauchy–Schwarz gives
\((u^{\mathsf T}f)^2\le V\,u^{\mathsf T}Au\le V\rho\), hence
\(\|f\|^2\le V\rho\le V\).
FD15 gives \(J_3\le(2/3)f^{\mathsf T}A^2f/V\le2/3\), with exactly the same ordered tensor and normalization \(\|a\|_2^2=6VJ_3\).

Entrywise \(A\ge0\), \(f\ge0\), and \(p\le2A^2f\) justify
\[
p^{\mathsf T}Ap\le4f^{\mathsf T}A^5f\le4\|f\|^2\le4V.
\]
The first step uses entrywise positivity; the second uses the positive-semidefinite covariance and \(\rho\le1\). These two uses of positivity are distinct and both are available. No trace bound is substituted for this contraction.

## 4. Source-adapted regression has the required sign

Because rates outside the observation set are zero, UC4 gives
\[
(Af)_i
=\sqrt{q_i}\sum_jG_{ij}q_jF_j
\le\sqrt{q_i}\sum_jG_{ij}w_j=f_i.
\]
All weights and correlation entries are nonnegative. For \(0\le t<1\), the operator-norm Neumann series converges and can be grouped into
\[
(I+tA)^{-1}f
=\sum_{k\ge0}t^{2k}A^{2k}(f-tAf).
\]
The vector \(f-tAf\) is nonnegative, so each summand is nonnegative. The equation \(f-b_t=tAb_t\) then gives \(b_t\le f\). At \(t=1\), finite-dimensional continuity of the resolvent gives the same inequalities. This does not require, and does not assert, entrywise nonnegativity of the inverse matrix on arbitrary vectors.

At observed site \(i\),
\[
0\le t\sqrt{q_i}b_{t,i}\le t q_iF_i\le t w_i.
\]
At unobserved sites the removed coefficient is zero. Therefore
\((1-t)w\le w_t^{\rm eff}\le w\) for the whole target source. Since the negative fourth cumulant is a nonnegative linear functional of this source, UC11 follows with its stated direction:
\[
(1-t)a_{ijk}\le a^{\rm eff}_{ijk}\le a_{ijk}.
\]
The argument is specific to the source-adapted vector and the interval \(0\le t\le1\). The manuscript does not extend it to arbitrary sources, inverse-matrix entries, or larger strengths.

## 5. Actual covariance normal ordering and the regression correction

Joint sign symmetry makes all odd moments of the output vanish. The polynomial \(H^{C_t}_{ijk}\) is centered. Its normal ordering uses the actual second moments, so
\[
E[XH^{C_t}_{ijk}(Y)]
=\kappa_4(X,Y_i,Y_j,Y_k)
=-t^{3/2}a_{ijk}.
\]
For a linear output coordinate, the corresponding identity is
\[
E[Y_lH^{C_t}_{ijk}(Y)]
=\kappa_4(Y_l,Y_i,Y_j,Y_k)
=t^2\kappa_4(s_l,s_i,s_j,s_k).
\]
The second expression generally does not vanish. Gaussian independence removes mixed spin/noise cumulants and the Gaussian fourth cumulant, but it does not make the actual output Gaussian.

Subtracting \(L_t\) supplies precisely the effective source \(X-t\sum_lb_{t,l}s_l\):
\[
E[R_tH_t]
=-\frac{t^{3/2}}6\sum_{i,j,k}a_{ijk}a^{\rm eff}_{ijk}.
\]
The factor \(t\) in the effective source comes from
\(\sqrt t\,t^2/t^{3/2}=t\). UC11 then gives UC13. This checks both the sign of the cubic correction in the estimator and the non-Gaussian linear/cubic covariance that a noise-chaos orthogonality shortcut would miss.

## 6. Finite even-moment pairing, zero sectors, and repeated occurrences

For a distinct even source set \(B\) with positive current partition, the \(B\)-sourced current plus a vacuum has an even number of \(B\)-sources in every positive-support component. The component of a selected \(v\in B\) contains at least one other source. Thus
\[
1\le\sum_{u\in B\setminus\{v\}}
\mathbf1_{\{v\leftrightarrow u\}}
\]
configuration by configuration.

Switching \(v,u\) sends source sectors \((B,\varnothing)\) to
\((B\setminus\{v,u\},\{v,u\})\). The latter pair current connects its two physical endpoints, so the event is certain on that side. The precise undivided identity is the one displayed in UC §4:
\[
Z(B)Z(\varnothing)P^{B,\varnothing}(v\leftrightarrow u)
=Z(\{v,u\})Z(B\setminus\{v,u\}).
\]
Both products have the same total source parity. Division by the positive vacuum-squared normalization and the preceding union bound give the recursive pairing inequality. Iterating by the chosen root counts each perfect pairing once. If \(Z(B)=0\), the left spin moment is zero and the inequality is immediate from nonnegative even moments; an undefined normalized source law is not needed.

For repeated physical labels, first remove two equal occurrences using \(\sigma_i^2=1\). Apply the lower-order pairing bound to the remaining occurrences, and select the subset of full pairings which pair those two removed occurrences with one another. Their extra covariance factor is \(G_{ii}=1\); all omitted pairings are nonnegative. Repeating this reduction handles every coincidence. Multiplication by all \(\sqrt q\) factors then gives UC14 for the \(s\)'s, including zero rates. This is an occurrence calculation, not deletion of multiplicities from the Wick sum.

In the zero-field sixth-cumulant formula, all partitions with an odd block vanish. The remaining partitions are one block of six, fifteen \(2+4\) partitions, and fifteen \(2+2+2\) pairings, with coefficients \(1,-1,+2\). Each subtracted \(2+4\) product is nonnegative by finite GKS. UC14 bounds the sixth moment by the pairing sum, so
\[
\kappa_6\le \text{pairing sum}+2\,\text{pairing sum}
=3\,\text{pairing sum}.
\]
This proves UC15 without assigning a sign to the sixth cumulant. All counts continue to refer to labelled occurrences when physical vertices repeat.

## 7. The cubic variance has exactly six and nine surviving terms

I reconstructed UC16 by expanding both covariance-normal-ordered cubic polynomials.

| Surviving structure | Number before contraction | Coefficient after the two factors \(1/6\) |
|---|---:|---:|
| Three crossing covariance pairs | 6 | \(1/6\) |
| One crossing covariance and one four-cumulant | 9 | \(1/4\) |
| One six-cumulant | 1 | \(1/36\) |

The raw \(2+4\) terms whose covariance pair is internal to one cubic cancel against that cubic's normal-ordering subtraction. The internal covariance-only pairings also cancel. A \(3+3\) term is absent because all odd output cumulants vanish. Symmetry of \(a\) makes each of the six crossing terms identical after contraction, and likewise for the nine crossing-covariance/four-cumulant terms.

These counts give exactly
\[
\begin{aligned}
EH_t^2={}&\tfrac16\langle a,C_t^{\otimes3}a\rangle\\
&+\tfrac14t^2\sum a_{ijk}a_{lmn}(C_t)_{il}
             \kappa_4(s_j,s_k,s_m,s_n)\\
&+\tfrac1{36}t^3\sum a_{ijk}a_{lmn}
             \kappa_6(s_i,s_j,s_k,s_l,s_m,s_n).
\end{aligned}
\]
The powers of \(t\) are the fourth and sixth cumulant powers of
\(\sqrt t\,s+Z\). Repeated coordinates do not change the occurrence counts. As an algebraic diagonal check, the product of two one-coordinate cubics has the familiar decomposition \(6C^3+9C\kappa_4+\kappa_6\), consistent with these coefficients.

All coefficients in the second line are nonnegative: this uses \(a\ge0\) and entrywise \(C_t=I+tA\ge0\). Since the fourth cumulant is nonpositive, the whole line can be discarded for an upper bound.

For the sixth-cumulant upper bound, its fifteen pairings divide into six which cross three times and nine which pair internally once in each triple and cross once. The respective contractions are
\(\langle a,A^{\otimes3}a\rangle\) and \(p^{\mathsf T}Ap\). Consequently that line is at most
\[
t^3\left\{\tfrac12\|a\|_2^2+\tfrac34p^{\mathsf T}Ap\right\}
\le 3t^3V(J_3+1).
\]
The first line is at most \((1+t)^3\|a\|_2^2/6\). This proves UC17 with
\[
D(t)=(1+t)^3+3t^3.
\]
The bound has no dimension or trace factor. It uses the source contraction \(p\), not a purported general sign of a six-point cumulant.

## 8. The reverse bound and constants eleven and thirteen

The statistic \(H_t\) is measurable in \(Y\), so
\(E[E[R_t\mid Y]H_t]=E[R_tH_t]\).
Cauchy–Schwarz, UC13, and UC17 give
\[
\frac{N_t}{t^3V}\ge
B(t,J_3):=\frac{(1-t)^2J_3^2}{D(t)J_3+3t^3}.
\]
For \(0<t<1\) and \(J_3>0\), UC13 makes the correlation strictly negative, so no zero-variance division occurs. At \(J_3=0\) or \(t=1\), the asserted lower bound is zero and follows directly. The displayed denominator is positive for every \(t>0\).

The separately reviewed FD21 supplies
\(N_t/(t^3V)\le J_3+2t\).
For \(J=J_3>0\),
\[
J-B(t,J)
=\frac{[D(t)-(1-t)^2]J^2+3t^3J}{D(t)J+3t^3}
\le [D(t)-(1-t)^2]J+3t^3,
\]
because \(D(t)\ge1\). The same conclusion is immediate at \(J=0\).
Now
\[
D(t)-(1-t)^2=5t+2t^2+4t^3\le11t,
\]
and \(J\le2/3\), \(t^3\le t\) give a deficit at most
\((31/3)t\le11t\). The upper excess is at most \(2t\). Thus UC1's two-sided absolute error constant is valid.

For the estimator, the exact actual-law square is
\[
E|E[X\mid Y]-\widehat X_t|^2
=N_t+t^3EH_t^2+2t^{3/2}E[R_tH_t].
\]
Substituting the upper, variance, and negative-correlation bounds yields
\[
t^3V\{[D(t)-1+2t]J_3+2t+3t^3\}.
\]
Since
\(D(t)-1+2t=5t+3t^2+4t^3\le12t\), this is at most
\(t^3V(8t+2t+3t)=13t^4V\).
The estimator conclusion is therefore a genuine posterior approximation in the actual output-law norm, not an inference from closeness of two energies alone.

## 9. The two infinite passages and the internal-contraction tail

### 9.1 Fixed observation set, actual spin limit

For the original Gaussian source, every finite free outer graph satisfies
\(F_{H,i}\le F_i\le\lambda_R\). The first inequality is entrywise free-domain comparison with the restored source; the second is the all-real Gaussian convolution maximum from FD/DE. Thus
\[
q_{R,i}F_{H,i}\le (w_R(i)/\lambda_R)\lambda_R=w_R(i).
\]
FD23 gives \(\rho\le1\) with that same infinite-state \(\lambda_R\). The finite source-adapted hypotheses therefore hold for every outer graph and every finite observation restriction. No finite-box or hole-dependent normalizer is substituted.

At fixed \(R,t,I\), the source is uniformly bounded by
\(W_R=\sum_xw_R(x)\). Its deterministic summable tail and fixed-spin-marginal convergence pass the relevant target moments, \(f,A,V\), and finite-index cumulants. FD's finite-dimensional positive Gaussian-mixture argument passes the nonlinear predictor energy, while invertibility of \(I+tA\) passes the linear projection. The cubic polynomial has finitely many coefficients and its moments involve bounded signals and finite Gaussian moments through degree six; these pass as well. Cross terms with \(X\) are covered by the same bounded-source argument. Hence the estimator-error identity and UC18–UC20 pass to the infinite spin state with a fixed finite observation window.

The constants in these convergence majorants may depend on fixed \(R,t,I\). The final inequalities remain uniform because their finite constants are already eleven and thirteen.

### 9.2 Increasing observation spaces

The uniform finite forms define a bounded positive covariance operator
\(A\) on \(\ell^2\), with norm at most one. The increasing finite bounds give
\(f\in\ell^2\) and \(a\in\ell^2\), with \(\|a\|_2^2=6V_RJ_3(R)\).
Nonnegative coordinate sums and UC7 give the well-defined contraction
\[
0\le p_k=\sum_{i,j}a_{ijk}A_{ij}\le2(A^2f)_k.
\]
The right side belongs to \(\ell^2\). Matrix-coordinate sums agree with the bounded operator products; their convergence also follows from Cauchy–Schwarz for the corresponding \(\ell^2\) rows and vectors.

Use one countable product-noise realization. The normal-ordering covariance on every finite window is a restriction of the same \(I+tA\), so overlapping polynomial summands agree exactly. For nested windows \(I_n\subset I_m\), the difference coefficient tensor
\[
d=a\,\mathbf1_{I_m^3\setminus I_n^3}
\]
is symmetric and nonnegative. UC16's moment calculation applies to any such finite tensor. The fourth-cumulant line is again nonpositive, and the sixth pairing estimate gives exactly UC22:
\[
\|H_{t,I_m}-H_{t,I_n}\|_2^2
\le\left\{\frac{(1+t)^3}{6}+\frac{t^3}{2}\right\}\|d\|_2^2
+\frac{3t^3}{4}p_d^{\mathsf T}Ap_d.
\]
No assumption that \(d\) itself comes from a new spin source is needed.

For clarity, the full tail contraction in the manuscript can be written
\[
r_{n,k}=
\sum_{i,j}a_{ijk}A_{ij}\,
\mathbf1_{\{(i,j,k)\notin I_n^3\}}.
\]
For each fixed \(k\), this decreases to zero: eventually \(k\in I_n\), and the remaining tails of the convergent nonnegative double sum tend to zero. Also
\[
0\le (p_d)_k\le r_{n,k}\le p_k\le2(A^2f)_k.
\]
Dominated convergence in the counting measure gives
\(\|r_n\|_2\to0\). Therefore, uniformly over \(m>n\),
\[
0\le p_d^{\mathsf T}Ap_d\le\|p_d\|_2^2\le\|r_n\|_2^2\longrightarrow0.
\]
The tensor norm term tends to zero uniformly as well. This is the missing control that coefficient \(\ell^2\) summability alone would not provide; it is explicitly present in UC.

These estimates establish a Cauchy limit in the actual output \(L^2\). They also make it independent of the exhaustion. For two exhaustions, compare each with their finite union: the two resulting difference tensors are nonnegative tails, so the same bound applies. This avoids attempting to discard the fourth-cumulant term for an arbitrary signed difference tensor.

The countable raw observation vector need not be an \(\ell^2\)-valued random vector. Only its finite polynomials and closed linear span are used. Likewise the proof defines the combined normal-ordered infinite sum in \(L^2\), without requiring its raw cubic and each subtraction series to converge separately.

The finite-window conditional expectations converge in \(L^2\) through increasing sigma-fields. The exact linear projections converge through increasing closed linear spans. Together with the new cubic convergence, this gives \(L_{R,t}\), \(H_{R,t}\), the estimator in UC23, and convergence of its error norm. The nonnegative \(J_{3,I_n}\) sums increase to \(J_3(R)\); the fixed-\(t>0\) rational lower bound is continuous even at \(J_3=0\). Passing the finite-window inequalities gives UC1–UC2 and UC18 for the complete actual record. No monotonicity of the nonlinear advantage, new infinite-dimensional likelihood, or exchange of a strength derivative with these limits is required.

## 10. Consequences, comparison with PE and GW, and the remaining target

UC24 follows by applying the same constants at every chosen real scale and every prescribed positive schedule \(t_R\downarrow0\); eventually \(t_R\le1\). No relationship with \(\log R\), no SQ selection, and no deficit-collapse hypothesis are needed for the two absolute errors.

PE's actual cubic polynomial uses the noise covariance \(I\) in its Wick subtraction, whereas UC uses \(I+tA\). PE's previously stated SQ window and vanishing-error schedule therefore are not silently relabeled as this new theorem or this estimator. Its earlier proof remains valid. UC's improvement is proved by the finite source-adapted regression, actual cubic variance, and FD upper bound, rather than by claiming new uniform control of PE's old high-Hermite remainder.

On a previously paid same-SQ branch with \(\delta_R\to0\), the retained
\(J_3\le C\delta_R^{2/3}\) combines with UC19 to give the stated vanishing cubic-normalized advantage for every vanishing strength schedule. Existence of such a branch is not asserted.

The incidental GW sentence invokes that separate manuscript only within its specified physical-window hypotheses. The §6 text actually read compares the same \(J_3\), with backward power eight and its stated forward window, and explicitly retains the SQ-gap requirements. UC does not use those window claims to establish its own all-real bound or assert that the windows cover an arbitrary mesh. This review certifies no additional GW theorem.

At fixed positive \(t\), the errors in UC1–UC2 are fixed, so the estimates alone do not yield vanishing fixed-strength residuals from \(\delta_R\to0\). No positive \(J_3\), Binder, native-capacity, or conformal amplitude; no full-mesh normalization; and no completion of the original non-Gaussian conformal-limit conjunction are claimed.

## 11. Complete disposition and execution

| UC portion | Essential check | Verdict |
|---|---|---|
| UC1–UC2 | Correct full-record conclusions and absolute-error normalization | PASS |
| UC3–UC8 | Actual marginal, linear projection, repeated tensor, source contraction, finite fourth-square bound | PASS |
| UC9–UC11 | Adapted-vector Neumann grouping, endpoint continuity, effective source signs | PASS |
| UC12–UC13 | Actual covariance normal ordering and nonzero linear/cubic covariance | PASS |
| UC14–UC15 and unnumbered proof | Exact source-switching recursion, zero sectors, repeated-pair reduction, sixth-cumulant upper bound | PASS |
| UC16–UC17 | Six/nine multiplicities, nonpositive fourth line, internal contraction without trace loss | PASS |
| UC18–UC20 | Reverse Cauchy bound, zero cases, constants eleven and thirteen | PASS |
| UC21 | Same infinite Gaussian normalizer and all-real finite hypotheses | PASS |
| UC22–UC23 | Fixed-window spin passage, nonnegative tail contraction, exhaustion-independent actual \(L^2\) estimator | PASS |
| UC24 and all scope prose | Arbitrary vanishing schedules; PE/GW boundaries; original target remains open | PASS |

**Required corrections: none.** The analytic findings were reported to the author before this review was frozen. No manuscript amendment was requested.

**Mathematical programs executed for this review: zero. Old checkers replayed: zero.** No enumeration, simulation, numerical Ising parameter, Gaussian density quadrature, or fitted exponent was used. The review independently reconstructs the written argument. Python through uv was used only for exact-byte snapshots, SHA-256/Git-blob identities, LF counts, and membership checks against the already fetched complete source tree.

Only this new review and scratch files named batch22-audit-* were written. UC, FD, the frozen FD review, DE, PE, GW, the capacity artifacts, navigation, root guides, and all other manuscript bodies were left unchanged. No remote mutation or external message was performed.

