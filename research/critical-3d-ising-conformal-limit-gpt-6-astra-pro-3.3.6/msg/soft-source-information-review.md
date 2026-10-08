# Independent review of the soft-source information boundary

Date: 2026-10-09. Reviewer: endpoint-bridge lane. Reviewed complete manuscript: [soft-source information boundary](../work/soft-source-information-boundary.md). The reviewer did not participate in its construction. No numerical experiment or new test was used.

**Verdict: PASS for the explicitly stated product-model calibration.** No mathematical correction was requested. The actual Ising source-variance comparison remains open. The reviewed main-file SHA-256 is `26e8ce0ceb208550039b09a3e186dbabe8c56f13a550c1c6ca394de5b98ede40`.

## Probability and conditioning

For one block, the all-plus and all-minus events each have probability \(p=1/n\) and are disjoint. Across distinct blocks they are independent. Hence

\[
\mathbb Ef=\mathbb Eg=np=1,\quad
\mathbb Efg=n(n-1)p^2=1-1/n,\quad
\operatorname{Var}f=np(1-p)=1-1/n.
\]

Thus \(\delta=1/n\), \(\operatorname{Cov}(f,g)=-1/n\), and \(\mathbb Ef^2=2-1/n\le3-\delta\). Global sign reversal exchanges the two functions, and their increasing/decreasing signs are correct.

A legal adaptive history, with any independent policy seed fixed as part of the initial record, specifies values of already inspected coordinates. It cannot reveal a condition on uninspected coordinates through its choice of the next query. The remaining signs therefore stay independent and fair. This supplies conditional association and nonnegative source prediction increase at every nontrivial query. It would not justify conditioning on an arbitrary event involving unqueried coordinates; the manuscript makes no such claim.

## Full moment sequence

The falling-factorial moments of \(\operatorname{Bin}(n,1/n)\) are \((n)_j/n^j\le1\). Expanding an ordinary power with Stirling numbers therefore gives \(\mathbb Ef^m\le B_m\) for every integer \(m\ge1\), including \(m>n\), when the higher factorial terms vanish.

The proposed matching construction is injective. In every partition block, the cyclic matching uses each plus copy once and each minus copy once. Overlaying it with the fixed same-label matching produces one connected component per original block; singletons cause no ambiguity. Thus every original block is recovered, proving \(B_m\le(2m-1)!!\). The all-moment claim and its uniformity in \(k\) follow.

The numerical form of these inequalities matches the stated Gaussian quadratic-source bound. Their validity does not represent the block indicator sum as an Ising conditional variance, as the manuscript explicitly records.

## Entropy and the legal-query constant

Under the normalized source \(f\mu\), the log density has mean \(\mathbb E[f\log f]\). Concavity of log under that source gives the upper bound \(\log\mathbb Ef^2\le\log2\). The baseline mass of \(f=0\) is \((1-1/n)^n\ge1/4\), whereas its source mass is zero. The displayed total-variation convention and Pinsker therefore give \(D_f\ge1/8\).

The optional Poisson limit statement is also justified: the uniform third-moment bound implies uniform integrability of \(f\log f\), and the Poisson law assigns positive mass to a value larger than one.

A complete legal coordinate reveal determines the density (f), so the entropy chain rule is exact rather than an inequality for a partial record. The baseline prediction is (1/2) at every new-coordinate query. Expanding the Bernoulli divergence gives

\[
d_{\rm Ber}(1/2+a\Vert1/2)
=\sum_{j\ge1}\frac{(2a)^{2j}}{2j(2j-1)}.
\]

The first term gives \(2a^2\). Dividing by \(a^2\) leaves a power series with nonnegative coefficients, whose endpoint value at \(a=1/2\) is \(4\log2\). The two displayed bounds therefore hold on the entire closed interval. Combining them with the entropy bounds gives exactly

\[
\frac1{32\log2}\le J_f\le\frac{\log2}{2},
\]

and the same for (g). Histories of zero source probability do not enter the corresponding source expectation. No claim is made for an algorithm that stops before the full density is observed.

The full mutual covariance budget, by the elementary coordinate martingale covariance telescope, equals \(-\operatorname{Cov}(f,g)=\delta\). Thus the distinction between nonvanishing separate self budgets and vanishing mutual response is an actual same-history statement, not a construction involving unrelated coefficient vectors.

## Even-mode calculation and scope

Spin-flip symmetry makes \((f-g)/2\) odd and \((f+g)/2-1\) even, with zero means and zero mutual inner product. Substituting \(f=1+e+o\), \(g=1+e-o\) gives

\[
\operatorname{Var}f=\mathbb Ee^2+\mathbb Eo^2,\qquad
\delta=\mathbb Eo^2-\mathbb Ee^2.
\]

The explicit variance and covariance above yield \(\mathbb Eo^2=1/2\) and \(\mathbb Ee^2=1/2-1/n\), including (n=2), where the even part vanishes. Hence \(\operatorname{Var}f/\delta=n-1\to\infty\).

The construction has a product baseline and arbitrary increasing block source. It does not impose the dependent pair-Ising allocation law, the actual quadratic-source representation, a nearest-neighbor conditional susceptibility identity, or the original critical geometry. The manuscript expressly reserves those hypotheses. Its conclusion correctly excludes only a deduction based on the displayed symmetry, conditional association, moment ceilings, and separate information budgets. It neither refutes the intended Ising variance comparison nor any part of the full scaling-limit question.
