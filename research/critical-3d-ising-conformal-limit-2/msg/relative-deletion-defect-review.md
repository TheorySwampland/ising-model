# Review of relative deletion defect

Date: 2026-10-07. Reviewer: Lacia. **Verdict: pass.** Lacia read the complete [main proof](relative-deletion-defect.md), equations (1)–(20), after independently reconstructing its magnetic comparison, stopped-supermartingale argument, variance normalization, and actual-history sharpness example. The peer [magnetic resolvent proof](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/magnetic-resolvent-defect-persistence.md), its complete self-review, and its source record were read at commit a610a3868632cfbd954ce8c7e64773efa5ed2dc7. The main and review blobs agree with the provenance recorded in the main note. The inherited [annealed theorem](annealed-defect-deletion.md) and [normalized theorem](normalized-deletion-defect.md) had already received full independent reviews. One additional agent independently checked the relative normalization, horizon constants, extinction convention, and free-volume passage. No substantive correction is needed.

## Magnetic comparison

The weighted Ising Lee--Yang input was checked against [Newman--Wu, Section 1 and Proposition 13](https://link.springer.com/article/10.1007/s00220-019-03453-0). It applies to nonnegative source coefficients and gives the paired product with a nonnegative Gaussian factor. Direct logarithmic expansion gives
\[
V=2(B+S_1),\qquad D=12S_2,\qquad T=240S_3,
\qquad S_k=\sum_i r_i^k.
\]
Cauchy--Schwarz gives \(S_2^2\le S_1S_3\), while \(S_1\le V/2\). The power-sum comparison gives \(S_3\le S_2^{3/2}\). These prove both constants in (6), including strict positivity of \(T\) when the source is nonzero. The repeated-label fourth-cumulant contribution ensures \(D\ge2\sum_xw_x^4>0\), so the divisions in the theorem are legitimate.

Differentiating the product gives the exact response in the main note. Jensen uses the probability weights \(r_i^2/S_2\), whose mean of \(r_i\) is exactly \(T/(20D)\); convexity of \(r\mapsto(1+rt^2)^{-1}\) gives the upper response bound. Bounding each denominator below by one gives the lower bound. Positive-field GKS compares the magnetizations after lowering both couplings and fields, and nonnegative spin means permit the simultaneous decrease in the source coefficients appearing outside the spin means. Thus the stated weakening satisfies \(\widetilde m(t)\le m(t)\).

Combining the two response bounds and setting \(x=Tt^2/(20D)\) gives exactly
\[
\widetilde D\ge D\left[\frac1{1+x}-\frac zx\right],
\qquad z=\frac{3T(V-\widetilde V)}{10D^2}.
\]
For \(0<z<1\), the optimizer is \(x=\sqrt z/(1-\sqrt z)\). The endpoint suprema give one at \(z=0\) and zero for \(z\ge1\). This proves (5) with the stated function \(g\), which is decreasing and convex on the entire nonnegative axis. The proof requires neither ordering of complex zeros nor monotonicity of the fourth cumulant under weakening.

An induced remainder is an allowed weakening after embedding it in the original graph and setting the deleted source coefficients and incident couplings to zero. The lower bound therefore applies separately to every realized history member. Since the variance loss increases with the deletion index, it gives the common floor (8). The lower inequality in (6) implies \(a_*\ge1\), so the floor remains valid at extinction.

## Stopped history

The history in the main note is the same actual unweighted process as in the annealed input: all current multiplicities, repeated marks, and the full positive-support component are retained. Hence \(R_j\) is a nonnegative supermartingale and the variance budget (4) applies. The elementary bound \(D_j\le2V_j^2\le2V^2\) gives \(R_j\le1/\delta\), so all finite-horizon optional-stopping expectations are integrable.

The identity
\[
a_*(2m\delta)=\frac{3mT}{10DV}=b_m
\]
checks the crucial normalization. Jensen and the variance budget give \(E(1-L_m)\le\varepsilon_m\). For any bounded stopping time, the common floor bounds its negative deviation, while optional stopping gives \(ER_\tau\le1\). The identity
\[
E|R_\tau-1|=ER_\tau-1+2E(1-R_\tau)_+
\]
therefore proves (11).

At the first upper hit, capped at \(m\), one has \(R_\tau\ge L_m+\eta\mathbf1_B\). Optional stopping bounds \(P(B)\) by \(\varepsilon_m/\eta\). The common floor also bounds the maximum negative deviation by \(1-L_m\); Markov and the union bound prove (12), including its weak threshold. This argument correctly avoids treating the maximizing index as a stopping time. It establishes the claimed uniform bound over bounded stopping rules, without asserting an \(L^1\) bound for the history maximum.

For (13), a downward hit of \(q^2D\) forces \(g(a_*\ell_m)\le q^2\), equivalently \(a_*\ell_m\ge(1-q)^2\). Markov gives the displayed constant, including \(q=0\). No pathwise monotonicity of the defect is used.

The shape bounds give exactly \(2m\delta\le b_m\le m\sqrt{6\delta}\). Thus the sixth-cumulant horizon implies the required variance horizon, and \(m\sqrt\delta\to0\) is a valid sufficient condition.

## Actual history sharpness

For independent spins, distinct marks have zero pair weight and repeated marks have weight \(w_x^2/V\). Both currents are empty, so the actual component is precisely the selected singleton. The proposed heavy-source example therefore follows the same deletion law, with unchanged surviving coefficients.

Before the heavy site is hit, the exact moments at history index \(j\) are \(V_j=k^2+k^3-j\) and \(D_j=2(k^4+k^3-j)\). After it is hit, they are \(V_j=k^3-j+1\) and \(D_j=2(k^3-j+1)\). The first formulas imply that both relative ratios tend uniformly to one when the heavy site survives through \(m=\lfloor ck\rfloor\). The second give
\[
R_j\le\frac1{k+1},\qquad
\frac{q_j}{\delta}=\frac{k(k+1)}{k^3-j+1}\longrightarrow0,
\]
uniformly over \(j\le m\) after a hit. The product (19) is the exact survival probability; its logarithm is \(-c+o(1)\). Thus every fixed relative-error threshold in \((0,1)\) has limiting excursion probability \(1-e^{-c}\), for both histories. The example calibrates the square-root horizon over the unrestricted finite-ferromagnet source class while \(m\delta\to0\). It makes no claim about the prescribed smooth critical source.

## Relative denominator and critical passage

On the stated good event, \(v_j^2\ge v_m^2\ge1-\eta>0\). Therefore (16) gives
\[
1-\eta\le q_j/\delta\le(1+\eta)/(1-\eta),
\]
uniformly over the history. Combining (12) with Markov applied to \(1-v_m^2\) gives (17), with precisely \((2\varepsilon_m+2m\delta)/\eta\). The zero convention at extinction is used only outside this good event; no zero variance is divided by. Extinction itself has probability at most \(2m\delta\). These estimates prove relative convergence in probability of the full normalized history under (15).

For each fixed source scale and finite horizon, free exhaustion gives convergence of the original moments through degree six. Their limits satisfy \(V,D,T>0\), and the right sides of the finite-box inequalities converge continuously. Taking the indicated finite-box limsup proves exactly the formulation in the main note, uniformly over bounded stopping rules where applicable. It does not require convergence of random domains or an infinite deletion-history law. A fixed absolutely summable source is handled by deterministic coefficient-tail bounds for each moment; its fourth-defect lower bound remains positive. Varying the source scale and horizon is permitted only after this fixed-source exhaustion.

The microscopic-hole consequence (20) was also checked from the peer proof: its screening budget and source-star lower bound give the two terms \((r+1)^3/(N^{3/2}\sqrt{\chi_N})\) and \((r+1)^2\sqrt{\chi_N}/N^{3/2}\). Applying \(1\le\chi_N\le CN^2\) yields (20), and \(r_N=o(N^{1/4})\) makes both vanish. Its attribution and one-sided deterministic scope are correct. It gives no localization of a whole current component.

The adopted result is relative persistence of an already existing fourth defect along actual deletion. It remains compatible with a vanishing normalized defect and supplies no positive limiting defect, fixed normalization primitive, or conformal covariance. The audit uses analytic identities and inequalities, not numerical extrapolation.

## Supplement review: flat source and zero endpoint forcing

Date: 2026-10-07. Reviewer: Lacia. **Verdict: pass.** Lacia read the complete dated supplement in the [main proof](relative-deletion-defect.md), equations (21)–(28), after independently deriving the exact star cumulants, endpoint profile, genuine current transition, and both history limits. The native operator definitions in [the Schur note](endpoint-schur-corrector.md), equations (1)–(5) and (9), were also checked. No correction is required, and the preceding review is unchanged.

Conditioning on the center gives the two products in (21) directly. Near zero, write \(a=\cosh z\) and \(b=t\sinh z\); then \(a\pm b=\sqrt{a^2-b^2}\exp[\pm\operatorname{arctanh}(b/a)]\), with the indicated analytic branches. This proves the factorization without asserting that its individual factors have global analytic branches. An independent logarithmic expansion uses
\[
\operatorname{arctanh}(t\tanh z)
=tz+\frac{t^3-t}{3}z^3
+\frac{2t-5t^3+3t^5}{15}z^5+O(z^7)
\]
and \(\log\cosh z=z^2/2-z^4/12+z^6/45+O(z^8)\). Substituting these into \(n\log\cosh z+(n/2)\log(1-t^2\tanh^2z)+\log\cosh(n\operatorname{arctanh}(t\tanh z))\) gives every coefficient in (22), with \(D=-\kappa_4\) and \(T=\kappa_6\). At \(t_n=n^{-5/8}\), the dominant terms are respectively \(n\), \(2n^4t_n^4=2n^{3/2}\), and \(16n^6t_n^6=16n^{9/4}\). Thus all constants in (23), including \(T_n/(D_nV_n)\sim8\sqrt{\delta_n}\), are correct.

On the leaf support, \(E[\sigma_iM]=1+(n-1)t_n^2=V_n/n\). Hence the normalized covariance is \(\ell_i=\sqrt{V_n}/n\), and \(\nu_i=1/n\) exactly. The definition of \(W\) gives \((W1)(i)=E[\sigma_iX^3]/\ell_i\). Its value is constant by leaf symmetry, and its \(\nu\)-average is \(EX^4\), proving (24). The center has zero source coefficient and contributes no endpoint coordinate. Therefore \(h=0\); the defined corrector \((I+W_0)^{-1}h\) and its energy vanish as well. This is an exact original-model statement, not an approximation based on small individual coefficients.

The same argument applies at every nonextinct history time: before the center hit the remainder is an equal-coupling star with constant leaf source, and afterward its surviving unit-source isolated vertices are permutation-transitive. With each remainder's own variance normalization, \(h_j\), its corrector, and its corrector energy therefore all vanish exactly. At extinction there is no endpoint probability space to normalize.

For the current transition, parity on a tree is fixed edge by edge once the source pair is fixed. Distinct leaf marks force their two edges to be odd in the sourced current; the companion current is even on every edge. On every unforced edge both counts are even and independent, with total partition \(\cosh^2\beta_n\). Their probability of both being zero is \(\operatorname{sech}^2\beta_n\), so the total edge is positive with probability \(t_n^2\). This calculation sums every integer multiplicity and also proves independence across unforced edges.

At \(s\) leaves, the distinct-mark probability is \((s-1)t_n^2/[1+(s-1)t_n^2]\); the repeated-mark probability is its complement. A repeated mark hits the center with probability \(t_n^2\). Their sum gives exactly (25). When the center is avoided, the marked edge is absent and its leaf is an isolated component, even if other current edges are positive elsewhere. The remaining graph is therefore the original-coupling star with one fewer leaf, establishing the exact survival product in (26).

Uniformly for \(j<m_n\), the center-hit hazard is \(n^{-1/4}(1+o(1))\). Its sum tends to \(c\), and the sum of its squares is \(O(n^{-1/4})\). Taking logarithms proves the limit \(e^{-c}\). Before a hit, \(s/n\to1\) uniformly, while \(t_n\) remains fixed at its original value. The polynomials (22) then give both pre-hit relative ratios tending uniformly to one. After the hit every surviving source spin is isolated, so \(D_j=2r_j\le2n=o(D_n)\) for all later times. This already proves the unnormalized excursion limit.

For the normalized limit, conditioning on a hit gives distinct marks with probability \((s-1)/s\) and repeated marks with probability \(1/s\). In the latter case conditioning fixes only the marked edge to be positive; all other even-edge laws retain their independence. This proves both branches of (27), including their binomial parameters. The restriction \(s\ge2\) covers every possible pre-hit state in the stated horizon for sufficiently large \(n\). Uniformly over that hit time, the probability of deleting more than two leaves is at most \(nt_n^2=n^{-1/4}\). There is only one center hit, so no factor of \(m_n\) is needed in this bound. Each later independent-spin deletion removes one leaf. Consequently \(r_j/n\to1\) uniformly after the hit, in probability, and \(q_j/\delta_n=1/(r_j\delta_n)\to0\). Extinction has vanishing probability on this horizon and is already covered by the zero convention.

The no-hit and hit cases therefore prove both excursion limits in (28) for every fixed threshold \(0<\eta<1\). They also prove \(v_j\to1\) uniformly in probability, so the example does not conflict with the absolute variance-loss theorem. This is genuine sharpness of the relative-history order for flat bounded source coefficients and zero original Schur forcing, not merely a comparison of cumulants. Its center degree grows with \(n\), its coupling tends to zero, and its unsourced center has no analogue asserted for the prescribed source geometry. It supplies no counterexample under a bounded-degree restriction, a fixed-coupling restriction, or the actual critical cubic smooth-source assumptions. No diagnostic program or numerical extrapolation was used in this supplement audit.
