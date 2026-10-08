# Clock response comparison review

Research date: 2026-10-08. Independent actual-file audit of [the canonical response note](../work/clock-response-comparison.md), equations (1)–(27), and [the higher-response source note](clock-higher-response-bound.md), equations (1)–(17). The established normalized character comparison is an input. This review does not reopen its coefficient-one proof or use a numerical scan.

## Verdict

Pass. The derivative, weakening, deletion, and higher connected-response statements follow with the displayed normalizations and constants. The extra repeated-edge and local Taylor statements in the source note also pass. Four nested inline TeX delimiter typos identified during the audit were corrected in the canonical file and the corrected strings were checked. No unresolved mathematical correction remains.

The conclusions concern fixed finite source weights, response lists, and deletion windows. The notes correctly distinguish these conclusions from summation over insertion positions, response survival during a growing deletion sequence, and an infinite line-pressure analyticity assertion.

## Derivative and weakening check

The canonical derivative section retains the inputs and boundary cases checked in [the earlier derivative audit](clock-derivative-bound-review.md). In particular:

* The factor \(4G_eQ_J\) in (3) comes from comparing the three clock derivative terms and then restoring the positive derivative. It includes the normalization derivative.
* The cavity denominator \((1+mt)^2\) is common to all four source tuples. Consequently finite nonnegative smearings preserve the positive quadratic numerator without an extra source-mass factor.
* For \(J_e>0\), \(Q_J=0\) forces all three cavity numerator coefficients to vanish. The undivided upper estimates therefore cover this case. At \(J_e=0\), the separate estimate (3) is retained; no singular logarithmic estimate is invoked.

For the new successive weakening statement (10), enumerate the weakened edges and replace them one at a time. Each intermediate background is nonnegative. At its next edge the one-edge lower factor from (9) is at least

\[
\left(\frac{\tanh K_e}{\tanh J_e}\right)^2,
\]

because its deleted-edge correlation is nonnegative. The unmodified value of that edge is still \(J_e\), and the four weights are unchanged. Multiplication gives exactly (10). No division by \(Q_J\), disjointness of source supports, or lower bound on an intermediate deficit is needed.

The current-intensity relation keeps the denominator derivative \(2G_e\). Hence (11) is a finite-volume statement about multiplicity under the normalized connected-current law, not about the component's diameter or occupation geometry. The canonical limit section does not assert existence or identification of an infinite-volume all-connected-conditioned current law.

## Deletion synthesis check

For any raw moment \(A\), the normalized binary tilt is

\[
\langle A\rangle_{J+\lambda e}
=\langle A\rangle_J+r\operatorname{Cov}_J(A,E_e),
\qquad
r=\frac{\tanh\lambda}{1+G_e\tanh\lambda}.
\]

Its derivative at zero is one. Substitution into the fourth cumulant gives (12), with quadratic coefficient \(B_e=\sum c_{ij}c_{kl}\) and the complete linear subtraction displayed in the note. The sign-flip substitution \(r=-R_e\), together with \(Q_{J^{e,-}}\le Q_J\), gives

\[
R_eB_e\le D_eQ_J.
\]

Combining this inequality with the already proved positive derivative upper bound yields (17) directly. Both estimates have the same background \(J\), the same weights, and the same derivative; there is no comparison between derivatives in different measures.

Eliminating that derivative at the deletion coordinate \(r=-p_e=-\gamma_eR_e\) gives (15). For \(t=\tanh J_e\) and \(t\le G_e<1\),

\[
\frac{1-t}{2}\le\gamma_e\le\frac12,
\qquad
\gamma_e(1-\gamma_e)\ge\frac{1-t^2}{4}.
\]

Thus (16) has the stated factor \(\operatorname{sech}^2J_e/4\). At \(J_e=0\), deletion and sign flip do nothing, so the undivided conclusion still holds. Summing the deletion drops in their successive positive backgrounds telescopes and proves (18). Keeping the superscript \((k-1)\) on every flip response is essential; the proof offers no bound with those responses moved to the original background.

## Higher insertion check

Write \(t_e=\tanh J_e>0\). The three coefficient rows in canonical (21) follow exactly from \(g_e^3=g_e\), \(g_e^2=(1+h_e)/2\), and the four-state edge expansion. Relative to the uninserted row \((1,2t_e,t_e^2)\), their largest coefficient ratios are

\[
t_e^{-1}\quad\text{for an odd insertion power},
\qquad
\frac{1+t_e^2}{2t_e^2}\quad\text{for a positive even power}.
\]

These are precisely \(L_e(m)\). The coefficient comparison does not require \(g_e\), \(h_e\), or \(f_p\) to be pointwise nonnegative. Products of cosine characters have nonnegative uniform clock integrals, and every other positive edge weight has nonnegative coefficients in its character expansion. This validates the integrated replacement, one edge at a time, including arbitrary overlapping and repeated insertions. It proves (23).

For the signed measure, product-to-sum has nonnegative coefficients. Applying the normalized character theorem to each term proves (24), with no partition ratio. Thus the block containing \(f_p\) can be bounded relative to \(c_p(J)\) even when that expectation vanishes.

In a cumulant partition, fix the unique block containing \(f_p\), and let \(I\) contain the response indices in that block. If the remaining \(n-|I|\) indices form \(k\) blocks, the absolute cumulant coefficient is \(k!\). Their partition count is \(S(n-|I|,k)\), so summing gives exactly \(F_{n-|I|}\), including \(F_0=1\). Every remaining block moment has absolute value at most one. Therefore canonical (25)–(26) have the correct coefficient and the correct factor \(2^n\) from the clock exponent.

The elementary bounds

\[
L_e(m)\le\coth^mJ_e,
\qquad
\sum_{I\subseteq[n]}F_{n-|I|}
=\sum_{k=1}^{n+1}S(n+1,k)(k-1)!
=A_{n+1}
\]

prove (27). For \(n=0\), the formula reduces to the original character comparison. The first constants \(A_1=1,A_2=2,A_3=6,A_4=26,A_5=150\) are consistent.

The identity \(Q=2c_p\) cancels its factor two on both sides and yields (19). Multilinearity and nonnegative source weights justify the smeared version. For the energy statement, differentiating the exact difference \(c_{p_-}-c_{p_+}\) gives the Ising cumulant with the two probe energies and all differentiated energies. Applying (26) separately and using the exact positive sum \(c_{p_-}(J)+c_{p_+}(J)\) yields (20). This step preserves the two displayed propagator products, including when probes or response edges overlap or repeat.

## Additional source-note check

The source note's repeated-edge improvement (11) uses the maximum of \(L_e(j)\) over sublist multiplicities \(0\le j\le m_e\). If \(m_e=1\), that maximum is \(a_e=\coth J_e\). If \(m_e\ge2\), it is \((1+a_e^2)/2\), since this is at least both \(1\) and \(a_e\). The stated \(\Gamma_e(m_e)\) therefore gives a valid uniform factor for each distinct inserted edge.

The exponential generating function in source (16) is also correct:

\[
\sum_{n\ge0}A_{n+1}\frac{z^n}{n!}
=\frac{e^z}{2-e^z},
\qquad |z|<\log2.
\]

Expanding a finitely supported directional derivative into ordered edge lists gives source (17), with the exact factor \(s_J(\delta)^n\). The resulting Taylor series converges whenever \(2|\lambda|s_J(\delta)<\log2\). This is a bound on the Taylor series at the admissible center \(\kappa\); it does not require a nonzero interval around that center to remain in the comparison box. The finite local-tilt formula supplies the analytic germ, so this use of the derivative majorant is valid. It does not provide a fixed radius for perturbations with diverging weighted support size.

## Limit check

For a fixed response list and finite source support, every derivative used here is a finite polynomial in spin moments, obtained either from the cumulant formula or from the normalized local tilt. Local convergence therefore passes it to the canonical infinite state without interchanging an infinite-volume partition derivative and a limit. Positive reference couplings on all inserted edges remain necessary for the relative higher-order constants. The canonical text states the corresponding limitations correctly.
