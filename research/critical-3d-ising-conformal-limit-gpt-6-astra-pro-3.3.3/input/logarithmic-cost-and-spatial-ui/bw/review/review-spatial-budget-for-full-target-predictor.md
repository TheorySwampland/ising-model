# Complete nonauthor review of the spatial full-target predictor budget

Ising 3.3.3. Reviewer: /root/transport_review. 2026-10-09 UTC. **Verdict: PASS, zero mandatory corrections.** This review covers all BW1–20, every paragraph of the 211-LF manuscript, its nine requested risks, and the actual original-law and limit statements. It assigns one new independent successor review vote and zero ancestor votes.

The reviewed author object is spatial-budget-for-full-target-predictor.md, 15889 B / 211 LF / 0 CR, SHA256 ea8598d3d6eec7b267ee85eaac0fc962d99cd0e2b150b1a8b0ea89be7563371f, Git blob 5bf4bd4ac531065f84bae873b93bc69bb27e77ad. The author freeze is f0bde1064562d9abb8ee83bd102771450b9596fe450d8dd1e196bfe761ea0c71, binding 27 objects plus itself. The original 28 objects remain unchanged.

## 1. Independence, evidence and exact scope

Before receiving this candidate, I independently froze bounded-window-ui-review/source-preparation/, 27 objects / 26 bound, freeze SHA256 0ca8829b2056a7166b1a7ff534f9ed26a1d1191e59adca2a76168bed83bc19f9. Only exact old-source navigation was supplied during that preparation. The new candidate, proof notices, request and contribution ledger were not read before that freeze. Foundation is BW's author; root gave direction and received progress but supplied no proof according to the frozen ledger. I supplied no BW construction, estimate, constant or repair.

I authored AH/RH, OQ/FF and KR and reviewed NC/NQ/SO. Foundation authored AE/NQ, coauthored NC and reviewed FUI. These upstream roles are disclosed; neither my NQ review nor foundation's FUI review is counted again. Acceptance below rests on the new deduction and on checking the actual adopted ancestor statements, not on transferring their PASS labels.

The independent preparation freshly read FUI186/review127, NQ241/review138 and AE273/review112 completely: 1077 LF. Its additional selected reading was 478 LF; retained disjoint coverage was 1159 LF, giving 2714 distinct old-source LF. The official DSS v3 finite setup, Corollary 1.3 and both corollary derivations were independently read at returned ranges 48–84 and 263–286, 61 parse lines, without claiming a full-paper reading.

After formal handoff I reread FUI1–186, NQ1–240, UT1–65, GW75–112, GW-review43–90 and LP145–185. I also read ancillary SM-review72–116 and SA263–332 for the author's bounded deduplication statement. These are 733 additional reading operations in LF, mostly overlapping the frozen preparation; only the latter two selections add 115 previously uncovered lines. Total distinct old-source coverage is 2829 LF, with the candidate's 211 LF, request, ledgers and identity metadata separate. Unread portions of LP/GW/SA/SM are not silently promoted to full reading. Exact ranges and identities are recorded in review-reading-and-scope.json.

All proofs below were checked analytically. No mathematical program, numerical scan, simulation or received helper was executed. The new metadata script only verifies identities, preserves exact source packets, binds the review and checks unchanged originals. Two initial read-only filename guesses did not exist; exact packet filenames were then obtained with rg. Those failed reads produced no mathematical evidence or mutations.

## 2. BW1–4: actual law, projections and zero cases

The state is the homogeneous infinite critical free nearest-neighbor Ising state. The full Gaussian source \(X\), original \(V=EX^2\), response \(\lambda\), and precision weights \(\nu=w_R/\lambda\) remain those of the original radius. \(I\) is a deterministic finite observation set; its spin marginal is not replaced by an induced-graph free model. The observation noise is original independent Gaussian noise. The old all-real WS calibration, including \(\lambda W/V\le\ell_*\), is used in that scope.

On the same output span, the difference of the projections of \(X\) and \(X_I\) is the projection of \(X_o=X-X_I\). Indeed \(\operatorname{Cov}(Z_I)=\mathrm{Id}+tK_I\) and \(\operatorname{Cov}(Z_I,X_o)=\sqrt t\,d\), with \(d=E[S_I X_o]\). Its coefficient is \(\sqrt t(\mathrm{Id}+tK_I)^{-1}d\), giving exactly BW3, including both factors \(t\) and \(\sqrt t\). Thus \(ED^2\le EX_o^2=v\) is a real Hilbert-projection contraction.

Both predictors and their difference are centered. The definitions do not replace the full target covariance vector \(\Pi_IKu\) by \(K_Iu_I\). At \(t=0\), at \(v=0\), or for empty \(I\), the difference is zero. There is no division by missing variance. For nonempty \(I\), the diagonal of \(G_I\) is one, so \(B_I\ge1\); defining \(q_I=\max(1,B_I/c_\beta)\) also covers the empty set.

## 3. BW8–10: original covariance lower bound and signed MGF

The arbitrary finite cubic support extension of LP10 is valid. Partition the finite support into the two lattice parity classes. Condition on every spin except the even class in that support. The remaining sites are an independent set in the nearest-neighbor interaction graph; their conditional law factors, and each local field has magnitude at most \(6\beta_c\). For the real sum \(Y=\sum a_i\sigma_i\), the other summands are constant after conditioning. The conditional variance is therefore at least \(\operatorname{sech}^2(6\beta_c)\sum_{\mathrm{even}}a_i^2\).

Total variance bounds the unconditional variance below by this number. Repeating for the odd class and adding the two lower inequalities gives \(2\operatorname{Var}(Y)\ge\operatorname{sech}^2(6\beta_c)\sum_i a_i^2\), precisely \(c_\beta=\frac12\operatorname{sech}^2(6\beta_c)\). Fewer neighbors at a free boundary only improve the bound. Finite-set DLR conditioning proves the infinite-state version directly. The extension uses no plane Fourier hypothesis, inverse-M assertion or positivity of regression coefficients.

This lower bound is for the original unconditioned zero-field covariance. It is not being assigned to an arbitrary Gaussian-tilted posterior, where the fields are unbounded. I checked that BW never uses it in that invalid scope.

For a finite free box let \(\phi(z)=\log E e^{z a\cdot\sigma}\). At the real field \(za\), FKG and the adopted DSS entrywise bound imply
\[
\phi''(z)=\sum_{i,j}a_i a_j\operatorname{Cov}_{za}(\sigma_i,\sigma_j)
\le\sum_{i,j}|a_i||a_j|G_{\Lambda}(i,j).
\]
The covariance entries' nonnegative sign legitimizes replacing signed products by absolute products. The matrix on the right is positive-entry and symmetric; its norm is bounded by its maximal row sum. With \(\phi(0)=\phi'(0)=0\), integration in either direction proves the two-sided real MGF bound. Passing finite supported observables through the prescribed free-state limit gives BW9 with the original \(G_I\).

Combining \(\|a\|^2\le\operatorname{Var}(Y)/c_\beta\) with BW9 proves BW10. The actual factor \(B_I/c_\beta\) is essential and retained. Neither a covariance Loewner comparison at nonzero field nor a uniform covariance-relative constant-one MGF statement was inferred.

## 4. BW11–13: the actual strength-independent fourth moment

Set \(A=t\,b\cdot S_I\), \(N=\sqrt t\,b\cdot N_I\). The coefficients \(b\) are deterministic functions of the original covariance, source, window and strength. Consequently \(A,N\) are centered and independent even though the coordinates of \(S_I\) are correlated. Their variances are \(v_s=t^2b^\top K_Ib\) and \(v_n=t\|b\|^2\), and \(v_s+v_n=ED^2\le v\).

BW10 applies to the physical spin coefficients \(t b_i\sqrt{\nu_i}\), paying the signal MGF with \((B_I/c_\beta)v_s\). The independent Gaussian factor costs exactly \(v_n\). Since \(q_I\ge B_I/c_\beta\) and \(q_I\ge1\), the product is bounded by \(\exp(z^2q_I(v_s+v_n)/2)\le\exp(z^2q_Iv/2)\). This proves BW12 for every finite \(t\); no lower bound on \(\min_I\nu_i\), trace, dimension approximation or increasing-strength cutoff is used.

I independently recomputed the credited FUI tail integral. For \(v>0\), Chebyshev and the MGF bound give \(\Pr(D^2>s)\le\min(v/s,2e^{-s/(2vq)})\). Put \(H=4vq\log(eq)\). The lower integral costs \(2vH=8v^2q\log(eq)\), and the upper one costs
\[
4\int_H^\infty s e^{-s/(2vq)}ds
=8vq(H+2vq)e^{-H/(2vq)}
=e^{-2}v^2[32\log(eq)+16].
\]
Because \(q\ge1\) and \(\log(eq)\ge1\), the sum is at most \((8+48/e^2)v^2q\log(eq)<16v^2q\log(eq)\). The zero-variance case is direct. Division by the unchanged \(V^2\) proves BW5 with the displayed constant. The bound is an actual original-law moment estimate at every real \(R\ge1\), without any collapse-branch hypothesis.

## 5. BW6–7 and BW14–15: the full-target random square

For \(I\) in BW6, the preceding bound gives \(\|D/\sqrt V\|_4\le2\eta^{1/4}\). NQ13 supplies the uniform fourth moment of the supported-source predictor \(\mathcal L^{\rm in}/\sqrt V\), under the same record and original source normalization. These two inputs legitimately pay the cross term; an \(L^2\) projection contraction alone would not.

The difference of the centered full and supported squares is exactly the centered variable \(2\mathcal L^{\rm in}D+D^2\). Centering is an \(L^2\) contraction. Hölder therefore bounds its normalized \(L^2\) norm by \(C_{\ell_*}\eta^{1/4}+4\eta^{1/2}\), whose square is bounded by \(C_{\ell_*}(\sqrt\eta+\eta)\). This remains valid for all nonnegative budgets, after increasing the constant to absorb the cross term.

NQ18 defines \(a_R(\epsilon)\) as the actual supremum of the supported-square squared error over the larger deterministic near-complete class and all finite strengths. Applying the two-term norm inequality yields BW7 with \(2a_R(\epsilon)\) and a rescaled constant on the paid square difference. No target recalibration or observer-induced prior enters the comparison.

For BW15, write \(Y=(\mathcal L^{\rm full})^2-p^{\rm full}\). BW7 makes \(\|Y-Q\|_2/V\to0\) on the specified families. The exact original Lebowitz bound gives \(\|Q\|_2/V\le\sqrt2\); hence \(\|Y\|_2/V\) is bounded, and the difference of their squared norms vanishes uniformly. NQ7/23–24 already give \(EQ^2/V^2-2(p^{\rm full}/V)^2\to0\) there. Since \(EY^2=2(p^{\rm full})^2+\kappa_4(\mathcal L^{\rm full})\), the cumulant conclusion follows with no unproved high-moment inference.

The asymptotic statements retain exactly the old prescribed SQ radii and \(\delta_R=-\kappa_4(X)/(2V^2)\to0\) branch. Existence of that branch remains open. Nothing is taken from the doubled RM convention.

## 6. BW16–19: paying the budget geometrically

The pointwise infrared input has its original actual critical-state scope in UT1. A set of Euclidean diameter at most \(L\) has every row displacement in the sup-norm ball of radius \(L\). The shell cardinality is \((2n+1)^3-(2n-1)^3=24n^2+2\). Dividing by \(1+n\) and summing through \(\lfloor L\rfloor\), with the zero shell handled separately, gives \(B_I\le C'_{\rm IR}(1+L^2)\). The same bound, multiplied by the fixed finite-energy constant, proves BW16. Sparse or disconnected sets only reduce the sum.

The missing-source comparison acts in both source slots. For \(a\in(0,1)\) and \(|x|>MR\),
\[
w_R(x)\le e^{-(1-a)M^2/2}w_{R/\sqrt a}(x).
\]
All entries of the original \(G\) are nonnegative. Thus \(EX_o^2\le e^{-(1-a)M^2}V_{R/\sqrt a}\). GW4, at dilation \(b=a^{-1/2}\), gives \(V_{R/\sqrt a}/V_R\le a^{-3}\), exactly BW17. There is no single-slot loss of a square or substitution of the enlarged-source variance for the target denominator.

I checked the constant-one GW4 mechanism itself. The homogeneous original covariance has a finite positive torus spectral measure. The Gaussian Fourier series is positive, and after dividing by the radius cubed each Poisson term decreases with radius. Hence \(\widehat w_{bR}\le b^3\widehat w_R\); squaring under the same positive measure gives \(V_{bR}\le b^6V_R\). Gaussian summability suffices, even though \(G\) need not be summable. This step does not hold by translation invariance in arbitrary finite free boxes or deleted graphs; BW explicitly invokes it only after the homogeneous infinite-state limit.

For the geometric class, fix \(A>1,C_0\ge1\) before the scale limit and set \(M_R^2=A\log(e+R)\). The chosen \(a=(A-1)/(2A)\) lies in \((0,1/2)\), with \(A(1-a)=(A+1)/2\). Therefore \(r_I\le C_A(e+R)^{-(A+1)/2}\). The squared diameter is at most \(4C_0^2AR^2\log(e+R)\); consequently \(q_I\log(eq_I)\le C( e+R)^2[\log(e+R)]^2\). Multiplication by the squared missing-variance bound gives exactly \(\eta_R\le C(e+R)^{1-A}[\log(e+R)]^2\to0\).

The strict threshold \(A>1\), its fixed status and dependence of constants on \(A\) are all preserved. This method does not pay the endpoint \(A=1\). The class is nonempty, contains the complete lattice ball as one choice, and allows arbitrary deterministic additions within the outer ball. The prose's logarithmic enlargement is read according to its explicit formula: the actual radius is \(R\sqrt{A\log(e+R)}\), and its ratio to \(R\) diverges as \(\sqrt{\log R}\). It is not a bound for one fixed multiple of \(R\).

## 7. BW20, limiting order and remaining scope

At fixed finite \(R,I,t\), the finite-field MGF calculation is in genuine finite free boxes. Finite-support observables pass to the prescribed free-state marginal. The summable full Gaussian source is then restored; its deterministic absolute tail controls all source moments needed for \(d,v,V\). The finite output covariance is coercive, so normal-equation coefficients converge without a lower bound on the weighted \(K_I\). The infinite original-state DLR argument is also available directly for BW8.

Spatial infrared and GW comparisons are used only in the homogeneous infinite state. There is no growing-window limit inside a finite-box inequality. Once the fixed-\(R\) inequalities hold for each finite deterministic \(I,t\) with the displayed uniform constants, taking their numerical suprema is legitimate. BW19 puts the entire family in BW6, and NQ's same-SQ convergence therefore yields BW20 uniformly over all finite strengths. This is a supremum of deterministic expected errors, not an expected samplewise supremum, an adaptive record choice or an experiment at \(t=\infty\).

The paid advance is the spatial, strength-independent fourth-moment cost for the true full-target predictor and its explicit geometric all-strength application. LP's checkerboard mechanism, DSS's entrywise comparison, FUI's variance-sensitive integral/composition, GW4's dilation and NQ's supported-square/scalar interfaces keep their old attribution. The selected SA/SM comparison confirms the limited scope claimed in the ledger; it does not establish whole-repository priority.

No assertion for arbitrary infinite observers, unrestricted near-complete full-predictor uniform integrability, allocation-quotient disappearance, general BSC even information, a positive critical amplitude, a new scale family or the original conformal scaling-limit problem follows. Those boundaries are correctly retained. No mathematical or scope correction is required before adopting BW-v1 at its stated finite-window and conditional same-SQ scope.

## 8. Identity and execution disposition

The new review packet preserves all 28 author objects and all 27 independent preparation objects, verifies every bound member against its freeze, and compares the 13 author sources shared with the preparation byte for byte. SA and SM-review are separately retained with only the actual selected reading described above. Old author helpers are copied as identity evidence, never executed.

One self-written uv metadata operation verifies/copies/freezes this review; source-preparation execution remains separately frozen. Two failed read-only filename guesses are disclosed, not counted as mathematical or metadata-program executions. There are zero mathematical programs, zero received-helper executions, zero repository/remote modifications and no external posts. The original objects are reread for unchanged identity before final freeze. Final conclusion: **PASS; mandatory corrections 0; new successor review votes 1; ancestor votes 0.**
