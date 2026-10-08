# A logarithmic strength window for complete posterior control

2026-10-08 UTC, Ising 3.3.4 batch 13. Parameter optimization proposed by posterior13 and independently recomputed and written by root. **Candidate pending nonauthor review.** This note is a new parameter consequence of [PT22](gaussian-complete-posterior-tail.md) and the exact cubic/linear algebra [PC14–PC21 and PC27–PC29](full-posterior-cubic-reduction.md). Those frozen manuscripts are not rewritten.

## 1. Same model, same source and same SQ sequence

Use all definitions PC1–PC3. In particular \(L=1+\log R\), the Gaussian bulk source \(w_x=e^{-|x|^2/(2R^2)}\), \(s_x=\alpha w_x/\lambda_R\), and \(\pi_x=s_x/(1+s_x)\) are unchanged. Write
\[
\mathcal A_G=P_G-q_G,\qquad
\mathcal A_E=P_E-Q_{1,E}.
\tag{SW1}
\]
Both are nonnegative complete quadratic prediction advantages, with the appropriate full linear benchmark in each experiment.

**Theorem.** There are constants \(a,C,R_0>0\), depending only on the fixed model and the retained SQ constant, such that at every retained SQ radius \(R\ge R_0\) and every
\[
0<\alpha\le \frac{a}{3\sqrt{1+\log R}},
\tag{SW2}
\]
one has
\[
\boxed{\quad
0\le\frac{\mathcal A_G}{\alpha^3V}
\le C\{\delta_R^{2/3}+\alpha^2(1+\log R)^2\},
\quad}
\tag{SW3}
\]
\[
\boxed{\quad
0\le\frac{\mathcal A_E}{\alpha^3V}
\le C\left\{\delta_R^{2/3}
+\alpha^2(1+\log R)^2
+\frac{\sqrt{1+\log R}}{\alpha R}\right\}.
\quad}
\tag{SW4}
\]
The constant and scale threshold are uniform over the displayed strength window. They do not depend on \(\delta_R\). The estimate remains valid when its last error is large; it is not asserted to vanish for every admissible strength.

## 2. Proof by an auxiliary strength depending on the width

Let \(C_0\) be the fixed constant in the SQ square budget \(T\le C_0\alpha^2L\). Choose once \(0<a<1/8\), and use
\[
\eta=\eta_R=\frac{a}{\sqrt L}.
\tag{SW5}
\]
Thus \(\eta<1/4\). For \(\alpha<\eta/3\), PT22 gives the full Hermite tail
\[
\int \frac{|h-\mathcal H_3h|^2}{\ell}\,d\gamma
\le
\frac{3^6(2+\eta^2)}{(1-2\eta)\eta^4}\,
\alpha^5V
\exp\left\{
\frac{\eta^2C_0L}{(1-2\eta)^2}
+\alpha^2C_0L[J(\alpha)+1]\right\}.
\tag{SW6}
\]
The first exponent is at most \(C_0a^2/(1-2a)^2\). The second is bounded by a constant depending only on \(a,C_0\), because \(\alpha^2L\le a^2/9\) and \(J(\alpha)\le J(a)\). Moreover
\[
\frac{3^6(2+\eta^2)}{(1-2\eta)\eta^4}
\le C_a L^2.
\]
Hence the full inverse-likelihood weighted tail, divided by \(\alpha^3V\), is at most \(C\alpha^2L^2\). At the endpoint \(\alpha=\eta/3\), the OU factor \(\sqrt{3/c}\) equals one; its L² contraction bound is still valid, so the same non-strict window holds directly. No limiting regularity in the strength is needed.

For the cubic part, the exact source and Hermite calculation PC17–PC19 gives
\(\|\mathcal H_3h\|_2^2\le C\alpha^3V\delta^{2/3}\).
The weak-precision inverse moment satisfies
\[
(E\ell^{-2})^{1/2}
\le\exp\{C_0\alpha^2L[J(\alpha)+1]\}\le C.
\]
Hölder and Gaussian hypercontractivity therefore bound its full likelihood-weighted energy by \(C\alpha^3V\delta^{2/3}\). The two-term square inequality and the exact identity PC15 prove SW3.

Finally, use the already audited complete channel bound
\(|P_E-P_G|\le C\alpha^2V\sqrt L/R\)
and the exact shared-benchmark inequality
\[
0\le P_E-Q_{1,E}\le |P_E-P_G|+(P_G-q_G).
\]
This gives SW4. The finite-box, summable-source and complete-window passages are those of PT §7 and PC §8: all are taken at fixed R and fixed strength before the SQ scale varies. Allowing \(\eta_R\) to depend on R does not change that order. Every constant above is uniform in the finite observation dimension.

## 3. Explicit schedules and what is now controlled

One useful choice balances the two erasure errors:
\[
\alpha_R=R^{-1/3}(1+\log R)^{-1/2}.
\tag{SW7}
\]
It lies in SW2 once \(R^{-1/3}\le a/3\), and
\[
\alpha_R^2L^2=L R^{-2/3},
\qquad
\frac{\sqrt L}{\alpha_RR}=L R^{-2/3}.
\]
Consequently
\[
\boxed{\quad
0\le\frac{P_E-Q_{1,E}}{\alpha_R^3V}
\le C\{\delta_R^{2/3}+(1+\log R)R^{-2/3}\}.
\quad}
\tag{SW8}
\]
The Gaussian advantage has the same upper bound. This is a convenient explicit schedule, not a uniqueness or optimality claim about actual prediction errors.

More generally, any schedule on the same SQ sequence satisfying
\[
\alpha_R(1+\log R)\longrightarrow0,
\qquad
\frac{\alpha_RR}{\sqrt{1+\log R}}\longrightarrow\infty
\tag{SW9}
\]
eventually lies in SW2 and makes both geometric errors tend to zero. For example, \(\alpha_R=(1+\log R)^{-1-\theta}\) works for each fixed \(\theta>0\). Thus if \(\delta_R\to0\) on those same radii, the complete erasure and Gaussian advantages vanish after their stated cubic normalization.

Conversely, a positive limsup of either normalized complete advantage along such a schedule forces a positive Binder limsup. A uniform positive advantage on a common scale tail forces a uniform positive Binder lower bound there. Neither positive-advantage premise is established here.

The proof controls the complete density numerator with a fixed third-chaos term and a uniformly estimated entire higher tail. It is therefore stronger than merely controlling every fixed raw-spin degree on this strength window. It does not assert a vanishing normalized tail at fixed positive strength or at the larger \(\alpha\asymp(1+\log R)^{-1/2}\) schedule. The latter may lie in SW2, but SW3's error then need not vanish. No all-real-scale theorem or complete posterior-law comparison follows. The original non-Gaussian conformal-limit problem remains open.
