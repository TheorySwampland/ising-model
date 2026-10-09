# Complete nonauthor review of the bulk small-dose and fixed-profile BSC estimate

Ising 3.3.3. Reviewer: foundation_audit. Research date: 2026-10-09 UTC. Verdict: **PASS**. Mandatory mathematical corrections: **0**. Mandatory scope, normalization, limit or attribution corrections: **0**.

This is a complete review of BS1–BS20, including BS19a and every unnumbered argument in the 217-line author manuscript. It is one new independent review of BS, not a new review of its ancestors. The original non-Gaussian conformal-limit problem remains open.

## 1. Exact candidate and reviewer independence

The reviewed main is `bulk-small-dose-and-source-adapted-bsc.md`, 19906 bytes, 217 LF, 0 CR, SHA256 `46e11e401897919fad37aa85278dd2a5a3ce6534b5f1419b3f26249e8998ba3b`, Git blob `69430fbf86802b279653f7b8484d3c30771ecacf`. The author freeze has 9872 bytes and 267 LF, SHA256 `b8a0b1794956d934ee0d57ffafc583746b7ed8e3f1dffbc9e8badc715e6346e6`, blob `15a710e102462dc51595d70689b2b71e85a41083`. The package contains exactly 31 files, including that freeze; all its 30 bound objects were checked, and all 31 files are copied unchanged into this review's `author-packet/`.

The current authors are root and transport_review. Root supplied the bulk cost application and BS19a; transport supplied the fixed-profile degradation and exact-window payment. Neither is counted as an independent reviewer. I received this candidate after freezing and supplied no step of BS before or during its development. My earlier role as complete RG reviewer, and my authorship of SFN, DH, IF and other prior branches, are disclosed. Those roles neither make me a BS author nor create extra votes on the corresponding ancestors. I have not modified any author object, old freeze, repository path or remote reference.

The result being accepted is a restricted, genuine posterior theorem: on the unchanged original SQ and eventually uniformly in its radii, the fixed profile \(\nu=w_R/\lambda_R\) satisfies
\[
 E\left|E(m-1\mid\xi_I)\right|^2
 \le K\tau^2\mathcal A_{\nu,I},\qquad 0\le\tau\le1,
 \qquad \mathcal A_{\nu,I}=\sum_{x\in I}\nu_x^2F_x^4/V^2,
\]
for every deterministic finite or countable window \(I\), with the complete original Gaussian source. The fixed-radius physical bounds and the explicitly \(K_0\)-dependent copied-profile corollary are also valid. General operator-normalized WA0, a raw-output upper bound and a nonvanishing Binder deficit are not asserted or accepted.

## 2. Inputs and exact observation law

I read QAB and its complete review in full (237 and 162 LF), and WS and its complete review in full (210 and 104 LF). PAI206, WA377 and NCS185 had been completely read in my immediately preceding RG review; the three present source copies were independently matched byte for byte to that frozen review's copies. This is retained complete reading, not 768 new lines. The exact selected concurrent-context ranges and the further complete PF251 read are recorded separately in `read-scope.json`. QNB is used through the explicitly adopted and completely reviewed QAB theorem; no new complete audit of QNB or its deeper analytical ancestors is claimed here.

BS1–3 preserve the original critical free state, its full summable Gaussian source and \(V=EX^2\). For fixed \(R\), \(X\) is bounded by \(\sum w_x\), so all source targets in this review are square integrable. The allocation prior is the product of two original spin laws pushed through \(q=\sigma\widetilde\sigma\); it is not a product law on the individual overlap bits. Replica symmetry identifies \(E(X^2/V\mid q)\) with the mean of the two replica square targets. Thus \(Ed=0\), \(Em=1\), and their physical posterior projections have the stated interpretation.

At each physical label the quotient keeps both absolute values and the product sign. PAI's conditional kernel depends on the original spins only through that label's overlap, and independent coordinate noises produce the product kernel conditional on the entire physical \(q\). This remains true for copied labels; coincident labels share their hidden spin and overlap rather than becoming independent latent variables. The binary channel in BS3 is a distinct exact kernel with reliability \(\sqrt\tau\nu_x\). Its profile is fixed as \(\tau\) changes.

QAB3 at \(r_0=1/2\) permits weak precision exactly \(6^{-2}=1/36\) times the strong one. Its strong coefficient is \(e_i=b(r_i^+)^2\), an average over the actual magnitude reference at the strong precision. QAB5 gives
\[
 J_o\le A^+\frac{1+10J^++4(J^+)^2}{(1-J^+)^4},\qquad
 J_e\le (T^+)^2\frac{2+J^+}{(1-J^+)^3}.
\]
For \(J^+\le1/2\) the constants are exactly 112 and 20. QAB7–13 sum every source-coefficient degree with the subset factorial retained, and QAB6 pays the real denominator. QAB14 covers countable copied records with finite positive costs. Consequently BS5 uses a complete actual posterior bound; it does not confuse a stronger numerator, a finite polynomial projection or a pointwise magnitude ceiling with that bound. Its use of \(G^2\), rather than \(G^4\), and retention of the diagonal are essential and correct.

QAB's original manuscript says its QNB input was pending at that historical time. Its appended adoption navigation and complete review distinguish subsequent acceptance. Removing exactly the two appended navigation lines reproduces the recorded original QAB main and review identities. This historical pending sentence is not evidence that BS secretly uses an unreviewed new bridge, and it is not edited away.

## 3. BS6–12: full bulk costs with the original covariance

WS4 follows by pairing opposite displacements in the full Gaussian convolution for the lower bound and using the positive spectral measure times the nonnegative Gaussian Fourier multiplier for the upper bound. Therefore, in the actual translation-invariant state,
\[
 w_x\lambda\le F_x\le\lambda,\qquad
 \lambda W_2\le V\le\lambda W_1.
\]
The lower pairing is not an available symmetry of an arbitrary finite free box; BS correctly waits until the original infinite state. No monotone radial form of \(G\), scaling exponent or small-deficit hypothesis is inserted. These exact inequalities are WS's credited input, not BS's discovery.

Put \(C_\nu=D_{\sqrt\nu}GD_{\sqrt\nu}\). This is the **spin** covariance matrix. Its weighted row sum at the positive comparison vector \(\sqrt\nu\) is
\[
 \sum_y(C_\nu)_{xy}\sqrt{\nu_y}
 =\sqrt{\nu_x}F_x/\lambda\le\sqrt{\nu_x}.
\]
The symmetric weighted Schur bound gives \(0\preceq C_\nu\preceq I\) on every restriction and then as a bounded operator. To check BS7 without a trace substitution, let \(v_x=\sqrt{\nu_x}F_x/\sqrt V\) on a finite set. Positivity of the covariance block of \(X/\sqrt V\) and \((\sqrt{\nu_x}\sigma_x)_x\) gives \(vv^T\preceq C_\nu\preceq I\). Hence \(\sum\nu_xs_x=\|v\|^2\le1\), and increasing the finite set proves the whole sum. This bound uses the original source covariance, not a new source normalization.

For \(k=36^2=1296\), \(e_x\le kt^2\nu_x^2\) implies \(e_x/\nu_x\le kt^2/\lambda\). The diagonal congruence of \(C_\nu\) gives
\[
 \|D_{\sqrt e}GD_{\sqrt e}\|\le kt^2/\lambda,
 \qquad \operatorname{Tr}(D_{\sqrt e}GD_{\sqrt e})
 =\sum e_x\le kt^2W_2/\lambda^2.
\]
The trace equality uses \(G(0)=1\). For a positive matrix \(E\), \(\operatorname{Tr}E^2\le\|E\|\operatorname{Tr}E\), and here its left side is exactly \(\sum_{xy}e_xe_yG(x-y)^2\). This verifies BS8, including all diagonals and arbitrary windows. The displayed operations can all be done on finite restrictions; their bounds then control the nonnegative countable sums.

Also \(\nu_x^2\le\nu_x/\lambda\) gives \(T_I^+\le kt^2/\lambda\), while \(s_x\le\lambda^2/V\) gives \(A_I^+\le kt^2\lambda/V\). Thus BS9 is correct. BS10 enforces both \(36t\nu_x\le1/2\) and \(J_I^+\le1/2\), simultaneously for all \(t\in[0,L]\) and all \(I\); QAB then gives BS11 with the stated constants. At \(t=0\) both targets project to their prior means, so both centered energies vanish. No quotient by zero time is used.

On the inherited original SQ, \(\lambda\ge cR^{3/2}\) and \(W_2\le CR^3\). Therefore \(W_2/\lambda^3\le CR^{-3/2}\to0\), \(\lambda\to\infty\), and \(W_2/\lambda^2\) is bounded. BS10 holds eventually for each fixed \(L\). The source inequality \(\lambda/V\le1/W_2\le CR^{-3}\) proves BS12. These claims are eventual on that same SQ; the all-real assertions are the fixed-radius conditional estimates and WS inequalities. No unrelated sequence is intersected in the proof.

## 4. BS13–16: the exact window coefficient is paid

The normalization of the fixed BSC profile is correct. Since \(\lambda\ge1\) and \(w_x\le1\), \(\nu_x\le1\). On each finite restriction, the Schur product theorem applied to \((I-C_\nu)\circ C_\nu\) gives
\[
 D_\nu(G\circ G)D_\nu=C_\nu\circ C_\nu
 \preceq\operatorname{diag}(\nu)\preceq I.
\]
This is the WA overlap-covariance normalization, obtained from the preceding spin-matrix bound. One cannot substitute \(G\) for \(G\circ G\) in WA, or substitute the overlap matrix for the spin matrix in the trace estimate; BS makes neither substitution.

For the entire lattice, the coefficient is exactly \(\sum w_x^2F_x^4/(\lambda^2V^2)\). Applying the two opposite sides of WS separately gives
\[
 \mathcal A_{\nu,\mathbb Z^3}
 \ge\frac{\sum_xw_x^6}{W_1^2},\qquad
 \mathcal A_{\nu,\mathbb Z^3}
 \le\frac{\lambda^2 W_2}{V^2}\le\frac1{W_2}.
\]
Each fixed Gaussian sum \(W_j\) is comparable with \(R^3\) for \(R\ge1\), so BS14's two-sided \(R^{-3}\) estimate is all-real. There is deliberately no such lower bound on every individual window; it would be false for an empty or sufficiently remote window.

The decisive payment is weighted Cauchy **before** replacing the source factor by a full-volume bound:
\[
 (T_I^+)^2=(\sum_I e_xs_x)^2
 \le(\sum_I e_x)(\sum_I e_xs_x^2)
 \le k^2t^4\frac{W_2}{\lambda^2}\mathcal A_{\nu,I}.
\]
Both factors retain the same window until the first alone is enlarged to its full sum. The second factor remains bounded by \(kt^2\mathcal A_{\nu,I}\). This proves BS15–16, including windows whose coefficient is arbitrarily small. It does not merely prove an error bound involving the larger full-lattice coefficient. The uniformity relies on the bounded squared-profile cost \(\sum\nu^2=W_2/\lambda^2\); operator normalization by itself does not provide that trace cost.

## 5. BS17–19: exact fixed-profile garbling for all strengths

For a raw precision \(\rho\), the product of the two raw signs has overlap bias \(\beta(\rho)=[2\Phi(\sqrt\rho)-1]^2\). The Gaussian integral on \([0,\sqrt\rho]\) is at least its interval length times its smallest integrand. Squaring yields \(\beta(\rho)\ge(2/\pi)\rho e^{-\rho}\), hence \(\beta(\rho)\ge c_0\rho\) for \(0\le\rho\le1\), with \(c_0=2/(\pi e)\). This is a conditional channel statement, not a change in the hidden overlap prior.

Choose \(\kappa=\pi e/2\) and \(t=\kappa\sqrt\tau\). On the same tail satisfying BS10 for \(L=\kappa\), the weak precisions satisfy \(\rho_x\le1/72\), their strong counterparts \(36\rho_x\le1/2\), and
\[
 \beta(\rho_x)\ge\sqrt\tau\nu_x.
\]
For positive time, discard the two magnitudes and multiply each product sign by an independent fresh sign of mean \(\sqrt\tau\nu_x/\beta(\rho_x)\in[0,1]\). This deterministic-in-profile noise prescription is independent of the source spins. Conditional on the actual \(q\), it gives precisely the independent BSC bits in BS3. At zero time use fair bits. Conditional-expectation contraction therefore applies to \(m-1\) under the original source law and yields BS19 from BS16, with
\[
 K=20k^2\kappa^4\sup_{\mathrm{SQ\ tail}}W_2/\lambda^2<\infty.
\]
The same tail and constant work for every \(\tau\in[0,1]\) and every window. The upper bound includes the endpoint \(\tau=1\); the later WA lower witness uses a strictly smaller strength.

The comparison with the literal unflipped UC product-sign experiment is also accurately delimited. Its representation at parameter \(\tau=t^2\) has profile \(u_x(t)=\beta(t\nu_x)/t\), lying between \(c_0\nu_x\) and \((2/\pi)\nu_x\) on \([0,1]\), and converging to \((2/\pi)\nu_x\) at zero. That family changes its profile with time. The fixed-profile theorem uses the additional flips, so no derivative along a varying profile is silently used to establish WA0.

## 6. BS19a: copied profiles, bounded square sum, and zero cases

Let the finite original spin model and nonzero nonnegative source be fixed, and allow a finite or countable copied observation list with \(0\le u_i\le1\) and \(\sum_i u_i^2\le K_0\). A positive source variance is understood, as in QAB and the normalized definitions; the zero source has no such normalized target. For \(K_0>0\), the first nontrivial bound in the stated \(\tau_*\) enforces \(36\kappa\sqrt\tau u_i\le1/2\). Since \(|G|\le1\), the other bound gives
\[
 J^+\le(\sum_i e_i)^2
 \le(k\kappa^2\tau K_0)^2\le1/2.
\]
It retains copied diagonal and coincident-site terms rather than deleting them. Cauchy on each window gives
\[
 (T_I^+)^2\le(\sum_I e_i)A_I^+
 \le k^2\kappa^4\tau^2K_0\sum_{i\in I}u_i^2s_{x_i}^2.
\]
QAB and the same sign garbling prove exactly BS19a. A coordinate with \(u_i=0\) is supplied a fair independent bit, or forgotten as QAB permits; the flip ratio is used only at positive precision. Cauchy for the original source implies \(s_x=F_x^2/V\le E\sigma_x^2=1\), so \(A^+,T^+\) are finite even for countably many copied labels. The true repeated-label law is retained by QAB. For \(K_0=0\), every observation is pure noise and both sides vanish. At \(\tau=0\) this remains true for every \(K_0\).

No covariance-operator normalization is needed for this upper bound alone. Such normalization is required for the additional WA comparison, exactly as BS states. Both the constant and the permitted time depend on \(K_0\); the result is not uniform for unbounded square sum. For the actual bulk profile, uniform boundedness of \(K_0\) gives this small interval, whereas the stronger spatial estimate \(J^+\to0\) provides the whole interval claimed by BS19. These are genuinely different reasons for the two time ranges.

## 7. BS20, original-source limits and the frontier

The inherited WA inequalities use the same physical deficit and give \(\delta\ge J_o-J_e\) and \(J_o\ge\tau\mathcal A/(1+\tau)\) for the normalized BSC. Combining them with BS19 proves BS20. For \(K>0\), taking \(\tau_0=\min\{1/2,1/(4K)\}\) makes its bracket at least \(\tau_0/4\); for \(K=0\) the stated choice also works. Along the unchanged SQ this gives \(\delta_R\ge cR^{-3}\). No sign reversal or subtraction of incomparable laws occurs.

This incidental rate is not the Binder frontier. I checked the exact original-source/SQ statement ranges for SMC5 and peer334 PC1 and its floor review. The former gives \(R^{-2/5}[\log(2+R)]^{-7/5}\) on its retained SQ; the latter gives \(R^{-1/2}\) on its explicitly retained SB/SQ and integer-scale convention. Both are stronger asymptotic lower rates than the present consistency consequence. This comparison neither promotes a selected-range read to a full new proof audit nor extends their sequence statements to all real radii.

At each fixed final \(R\), source sums are summable and normalized source moments converge. QAB permits the finite-label inequalities and finite posteriors to pass from finite free boxes to the original state, then from finite sources to the prescribed full source. WS is used only after that passage. The physical precisions are the deterministic precisions selected for the final original experiment. If a finite approximation approaches an endpoint of a smallness condition, QAB's general \(J<1\) formula can be passed continuously; no uniform endpoint margin in each approximating box is an additional assumption.

Complete observations are then obtained by exhausting the window. Nonnegative costs increase to bounded limits; actual conditional projections of the fixed \(L^2\) source targets converge in \(L^2\). Thus both the upper bound with that window's own coefficient and the WA lower witness pass to the countable window. The countable extra flips are a genuine product kernel, not a formal Gaussian vector in \(\ell^2\). The final scale limit is taken only on SQ. Common constants for pointwise times do not exchange a derivative and a limit. Independent exogenous metadata can be conditioned on, but an adaptive window selected from observations is outside this argument.

The CV/PF context is correctly kept separate. The checked CV statement and discussion give the raw cubic variance comparison and a fixed-strength lower raw odd residual; PF's complete text gives a conditional upper bound through an actual posterior fourth-cumulant-square budget, with the relative PF18 budget still open and its full-record conclusion retaining a lower limit of finite-window budgets. Neither supplies the distinct raw even source-tilt Hessian bound. RQS's checked theorem/limits concern a different, shared-height random-plane experiment and a raw/quotient source-information separation. QNC's checked theorem/limits give the stronger determinant/degree-sensitive composition with source factors \(s_*a\) and \(s_*ar\), while explicitly distinguishing those from QAB's fine \(A\). BS neither claims those developments first nor substitutes them for its precise-window QAB proof.

The present family has \(\mathcal A_{\nu,\mathbb Z^3}\asymp R^{-3}\). That quantitative smallness explains why its paid positive-time budget does not supply a macroscopic witness. Larger bubble-normalized or differently adapted profiles need not have bounded squared-profile cost or small strong \(J^+\). They, the raw even posterior, full hard allocation, a constant non-Gaussian amplitude and the full conformal-limit requirements remain outside the accepted conclusion.

## 8. Evidence and decision

Fresh source-body reading in this review totals 2047 distinct LF: 713 LF for complete QAB/WS pairs, 251 LF for complete PF, and 1083 LF in explicitly listed context ranges. The 768 retained completely read PAI/WA/NCS lines are separate. The candidate's complete 217 LF and package metadata are not added to either source count. The authors' larger full-reading claim belongs to their own ledger; it is not inherited as my reading. An earlier broad text search with truncated output is not counted as a full-body read. The final concurrent path inventories are metadata and not a semantic audit of every changed path. This review made no fresh remote acquisition or repository-wide priority assertion.

All mathematical checks above are analytic. Mathematical program executions, numerical integrations, graph scans, checker replays and simulations: **0**. Exact hashes, UTF-8 decoding, metadata JSON parsing, copied-file equality and navigation-line restoration are provenance checks, not mathematical tests. The independent verification script and resulting evidence are frozen alongside this report. The entire original 31-file author packet remains byte-identical.

**Final decision: PASS, with no mandatory revision.** Accept BS1–20, including BS19a, in precisely their original-source, fixed-profile, true-posterior and SQ scope. This package contributes one complete nonauthor BS review and zero new reviews of its inputs or concurrent context. No original Ising objective is reported solved.
