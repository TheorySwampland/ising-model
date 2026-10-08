# Coordinating review: fixed odd-degree budgets and a separate positive root

2026-10-08 UTC. Ising 3.3.3. Coordinator/root. This audit records adoption of two complete native/reflection manuscripts and their complete nonauthor reviews. It keeps the author's and reviewers' upstream contributions distinct. Root wrote the newly reconstructed finite combinatorial checker; its finite output is a calibration, not a premise of either theorem.

## FC1. Actual bytes, recovery and source boundary

FO is the recovered 26886-byte / 370-LF author object, SHA256 65dd8ec7c6eddb3aada3f592bccbe5937e5a3c7b9a717063c484e861b0aaf336, blob 62f396a75bd71a68213430a7fd9fdf187d8ea895. Its independent current/mixing review is 20878 bytes / 99 LF, SHA256 5d551daf45a181f86d597f0d339b36bd6d2dbc44de3231e63dd4fb721234cf4b, blob 5ddfb39e8ad6fe78165c2c067cb8179d350f5cb7. Root read both complete actual files, rechecked the recovered identity, and reread the complete FO author in ranges 1–200 and 201–370 before this adoption. The entire 99-line review and the recovery checkpoint were also read again. A long line in this review is not treated as a short or incomplete mathematical section.

The historical adjacent checker and source manifest were not recovered. Their absence is explicit in the adopted provenance. A new exact checker now reproduces the reported finite partition and Petersen calibrations; it is identified as a new reconstruction, with its own bytes and report. The author's restored text itself is byte-exact to the previously fully reviewed object. This is distinct from batch42's new BQR reconstruction after the historical BQ bytes were unavailable.

The scalar positive-root author has 13671 bytes / 237 LF, SHA256 ec7549d44e374272742bccef0158b6083579bd9887ffa4966590d3c3dddbf995, blob b2109a85ad0e3a79db497b4c640bbb700be96e23. Its old-unit/audit nonauthor review has 14787 bytes / 187 LF, SHA256 bee048945d7555a49b0af235cf8ccc3ebf1bc4185e28a47e4ebfef2a1f401373, blob 626f402af95f2e822b06df7b2193b304cafe3c4c. Root read all 237 author lines, all 187 review lines and the whole review source list, and independently reconstructed the half-plane, pole-cancellation and coefficient arguments, including the extra reviewer corollary RHR9.

Root directly reopened Fröhlich–Rodriguez, arXiv:1205.6643v1, Section 2 setup, Theorem 1/(2.1)–(2.4) and the adjacent Hurwitz discussion. Root also directly read Newman's CMP41 (1975) Proposition 2 and its proof, Theorem 5's coefficient proof, and the Section 3 distinction between scalar statements and polarized conjectures. This retains a precise primary scope; it does not claim a new audit of all the original Lee–Yang proofs or of a thermodynamic-limit theorem.

## FC2. FO's finite combinatorics really avoids the false shortcut

For any fixed even formal mark set, the ordinary current recursion and GKS give \(0\le S_A-G_{12}S_{A\setminus12}\le\sum_{j\ne1,2}G_{1j}S_{A\setminus1j}\). Distinct auxiliary leaves justify every physical repetition before taking their couplings to infinity. In the even-block cumulant expansion, fixing a partition of the remaining labels with r blocks gives the exact cancellation \((-1)^rr!+r(-1)^{r-1}(r-1)!=0\). After this cancellation every surviving matching avoids the selected pair. The result uses absolute high cumulants, without assuming their pointwise signs.

For arbitrary nonnegative matching weights, thresholding at \(t=\min_e\max_{M:e\notin M}\omega_M\) gives a family without a common edge. One selected matching and one avoiding matching for each of its m edges leave at most \(m+1\) members. No two-member disjointness is asserted. Their product with fractional exponent \(2/q\) has weighted vertex degree two and each edge exponent at most \(2-2/(m+1)\).

The source is integrated positively for every forbidden edge before this minimum is taken. This order keeps the absolute value inside the source sum. Removing the source vertex costs at most \(\lambda^2\), since the total source-potential exponent in the fractional product is exactly two. It leaves a graph with weighted degrees at most two and the same strict edge cap.

The new finite checker verifies the cancellation groups at 4, 6, 8 and 10 labels and yields \(4,46,1114,46246\) for the safe partition constants. In the Petersen graph all six perfect matchings intersect pairwise but have empty total intersection. Their fractional edge weights are \(2/3\); after multiplication by \(11/10\), all 1013 nontrivial vertex subsets have positive cluster margin, with minimum \(19/10\). This verifies the advertised old obstruction and its proposed replacement at that example. The general proof remains the preceding combinatorial argument.

## FC3. Rooted spatial bounds, contacts and the actual lower-degree residual

The SQ hypothesis is the original all-site \(3/2\) covariance envelope, the Gaussian-weight ball bound and the separate infrared square sum. For a fixed fractional graph, the minimum-spanning-tree exchange property places each covariance edge at the largest edge on its tree path. Leaf integration bounds a short child edge by its Gaussian-weight ball mass. Every length at least R is one unconstrained bin, so no infinite multiplicity is introduced by the long edges.

The ordered-prefix exponent equals the sum of the strict cluster margins in that forest's components. Each positive prefix margin yields a convergent geometric sum. These statements remain valid with a spatial root held fixed and with physical coincidences in the innermost lattice bin. Multiplying the graph powers by \(1+1/(2m)\) preserves all strict margins; the worst generic triple margin is still \(3/8\).

The common-source absolute cumulant mass is controlled using ordinary Wick domination, the correct scalar Gaussian-spectator Lee–Yang deficit and a finite induction over all proper even partitions. Each product with k nonpair blocks has factor \(v^{m-2k}d^k\), reduced to \(C_m v^{m-2}d\) using \(d\le2v^2\). Interpolation with the \(L^{2+1/m}\) graph bound then gives the actual exponent \(1/(m+1)\).

The repeated-source identity differentiates \(\partial_i^2\log Z=1-(\partial_i\log Z)^2\). Every odd subset and its complement occur. Squaring and summing leaves one weight \(w_i\), not \(w_i^2\), at a source already inside the feature. For \(m\ge3\), one covariance factor uses its separate \(CR\) square bound and all higher factors use \(\lambda^{2r}/W\); this gives \(CR\lambda^{2m-2}\). The \(m=2\) double-covariance case is not assigned this stronger bound and uses the existing SB base.

On each original good mask the full regression coefficient envelope is used before removing the event. The four genuine Bernoulli budgets are

\[
(\alpha^d+\alpha^{d+2})V\delta^{1/(m+1)},
\qquad \alpha^{d+1}\lambda^2,\qquad
\alpha^dR\lambda,\qquad d=2m-1.
\]

The two first powers distinguish direct response and outside mean; the outside diagonal keeps its extra inclusion probability, while an inside regression index keeps only the d feature probabilities.

The correction is \(u=(P_{d-2}-P_1)X\), containing every lower odd degree. The same-law Appell adjoint gives \(\sum_{|S|=d}|E[uA_S]|^2\le d!g_0^{-d}\|u\|^2\). DS applies to the true Schur complement after all lower raw degrees. The complete bad experiment has gain at most V and is separated before coefficient summation. Dividing by \(\alpha^3V\) costs at most \(\lambda/W=O(R^{-1})\) and \(R/W=O(R^{-2})\) in the contact terms, for all positive \(\alpha\le\alpha_0\). The finite induction therefore proves FO3 with the same SQ tail. It supplies no uniform bound as \(m\to\infty\).

The infinite-state calibration, source exhaustion, almost surely finite full mask and projection contraction are kept in the order in the manuscript. No optimizer-coefficient moment estimate, different mask experiment or intersection with another record list is needed.

## FC4. Positive-root analyticity and the stronger scalar spectator corollary

For finite nonnegative \(X,H\), set \(M(z)=Ee^{zH}\) and \(m_X(z)=E[Xe^{zH}]/M(z)\). Temporarily give H strictly positive coefficients at all sites. The extra-root-field decomposition \(A_x(z)e^u+B_x(z)e^{-u}\), multivariate Lee–Yang and Hurwitz first exclude \(A_x=0\) in the right half-plane. Zero-freeness in u then gives \(|B_x/A_x|\le1\), hence \(\operatorname{Re}m_X(z)\ge0\).

For \(F(\zeta)=i m_X(-i\zeta)\), this is the Herglotz sign in the upper half-plane. Reality and oddness make the representing measure even. Holomorphic continuation with real boundary values on every pole-free interval, followed by Stieltjes inversion, removes all continuous and singular-continuous measure from those intervals. The measure is supported on the discrete poles; zero has no atom. Boundedness on the positive real axis removes the linear drift. Thus

\[
m_X(z)=\sum_{t>0}\rho_t\frac{z}{z^2+t^2},
\quad \rho_t\ge0,\qquad
c=\sum_t\rho_t/t^2,\qquad d/6=\sum_t\rho_t/t^4,
\]

where \(c=EXH\), \(d=-\kappa_4(X,H,H,H)\). This reasoning also proves that each pole is simple, regardless of the multiplicity of the corresponding zero of M.

The bounded-source even product \(M=\prod_\ell(1+z^2/y_\ell^2)\) has nonnegative coefficients and no quadratic exponential factor. At each pole t remove exactly one factor, \(M_t=M/(1+z^2/t^2)\). Multiplication before coefficient comparison gives the normally convergent local identity

\[
czM-E[Xe^{zH}]=z^3\sum_t(\rho_t/t^4)M_t .
\]

It follows both that \(0\le[z^{2k}]M_t\le(V/2)^k/k!\), and that \(0\le[z^{2k}]M_t\le[z^{2k}]M\). The first yields the author's RH4. The second yields old-unit/audit's additional RHR9, independently recomputed here:

\[
0\le (2m-1)cEH^{2m-2}-E[XH^{2m-1}]
\le\binom{2m-1}{3}\,d\,EH^{2m-4}.
\]

All spectators in this last bound use the same nonnegative H. Applying the scalar Gaussian moment upper bound recovers RH4 exactly. For \(m=2\), both bounds are the identity \(J_2=d\). A polynomial inequality on the nonnegative orthant does not imply coefficientwise domination, so the displayed actual-spectator corollary supplies no labelled analogue of the earlier invalid mixed formula.

Vanishing source weights are restored by polynomial continuity on the finite graph. Fixed finite-support free-volume moments pass next, then positive \(\ell^1\) source tails in deterministic norm. No degree or scaling limit is interchanged with that argument.

## FC5. Adopted conclusion and what this batch leaves open

Both FO and the scalar positive-root theorem, including the separately attributed scalar RHR9 consequence, are valid in their stated domains. Their full nonauthor reviews have no remaining mandatory mathematical repairs. The adopted versions preserve the exact frozen mathematical arguments; publication only updates status, source navigation and the checker/recovery description.

FO gives every fixed odd-degree sector on the original SQ list. The positive-root theorem gives an all-order family of scalar inequalities, each along one fixed positive source direction. Neither yields a uniform labelled tensor bound or a complete raw-degree posterior tail. The separate conditional Gaussian-Hermite argument and current-deletion candidates are not premises of these two theorems.

The original positive Binder/mixed fourth amplitude, CP17, fixed-power full-field convergence F and complete SCT remain open. The literal ADC actual-spectator formula was withdrawn from this repository's adopted toolkit after finite counterexamples; this wording does not assert that its authors withdrew their paper. The precise official correction scope is being examined separately. CJN's all-order coupling theorem is also under a separate original-proof audit; no claim of a counterexample or retraction of that theorem is made here.

