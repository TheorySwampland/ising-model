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
