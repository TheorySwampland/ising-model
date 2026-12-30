# Nonparticipant review: sharper information bounds for the unforced FK source

Unit: Ising 3.3.6. Review date: 2026-10-09.

## Decision and mathematical freeze

**PASS.** The complete argument (FI1)–(FI12) in [fk-source-information-sharpening.md](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/fk-source-information-sharpening.md) was independently checked. No mathematical correction is required.

The reviewed mathematical text has SHA256

\[
\texttt{0d82912887206fc7b6258fba467083435080816de63cfe718135a7deb2d83cbc}.
\]

The reviewer is the query-bridge contributor. The endpoint-bridge contributor developed the new strengthening, and the root contributor jointly developed its Section 7. The reviewer did not participate in either development. Earlier work by this reviewer on the allocation-source theorem and the current-color interface is an inherited dependency, not a substitute for the present review.

The original current–FK manuscript was read in full at its canonical SHA256

\[
\texttt{7e80d21e1cb076158774b3f9e53ec958c41a4996ec57fb82668508a5b0c8eec5}.
\]

Its separate review has SHA256
`8db585f5980d558452b09cb87a3e4a6ac4044bb3dcd4ee67d4eae4a963b87f64`.
The exact source-output identity, the finite augmentation, the actual critical completion and the fixed summable-source passage are inputs at that scope. Their original proof is not being counted as newly reviewed or newly developed here. The present audit concerns the additional conditional projection, its sharper constants, its passage to the complete critical observation, and the conditional edge-information formula. No numerical test or repeated enumeration was used.

## 1. Probability laws and the observed sigma-algebra

The extended base law retains two original spin replicas and the auxiliary FK coins, and its spin marginal is the original product law. The observation in the new argument is precisely

\[
\mathscr O=\sigma(q,\Omega),\qquad q=\sigma\tau.
\]

It includes the entire resulting allocation/FK graph. It does not include the latent spin signs, the unused coin values, the original ordered source marks, or the integer currents. Conditioning on a larger latent record would be a different claim.

The source measure is the original ordered-pair mixture with weights
\(w_xw_yG_J(x,y)/C\), as in the frozen input. It retains all positive-weight repeated labels. The density

\[
\rho=\frac1C\sum_DW_D^2
\]

is the input's unforced output density against the base law of \((q,\Omega)\). Its numerator includes every diagonal source label and every complete FK component, including isolated vertices. No change to the pair prior, no extra integer vacuum current, and no fixed-sign conditioning is introduced by (FI2).

These observations establish the exact setting in which the new projection must hold. In particular, a bound for the allocation marginal alone would not by itself imply the asserted bound for this finer observation.

## 2. Independent proof of the two-replica projection

In finite volume, conditional on \(q\), the original first replica has the Ising law with coupling \(2J\) on agreement edges. The specified FK construction is its free Edwards–Sokal coupling. Conditional on \((q,\Omega)\), its spin signs are therefore independent fair signs \(\varepsilon_D\) on the complete FK components. The overlap has constant value \(q_D\) on each such component, so the second replica's sign is \(q_D\varepsilon_D\).

With the same source weights in both replicas,

\[
X=\sum_DW_D\varepsilon_D,
\qquad
Y=\sum_Dq_DW_D\varepsilon_D.
\]

The cross-component sign expectations vanish, while \(q_D^2=1\). Thus each of the two conditional square moments is exactly \(\sum_DW_D^2\). Taking their average gives (FI3), with the factor \(1/(2C)\) exactly as stated.

This calculation does not assert that \(X\) and \(Y\) are conditionally independent. Their unconditional independence follows from the original spin marginal of the extended base law, since appending the normalized FK coin kernel leaves that marginal unchanged. The conditional and unconditional uses of independence have been kept separate.

The result is a second conditional-expectation representation of the same full-record density. It supplies the argument needed to improve the earlier valid single-square estimate.

## 3. The refined second moment, entropy, and all moments

Let \(Z=(X^2+Y^2)/(2C)\). The original replicas are identically distributed and independent, so

\[
\mathbb EZ=1,
\qquad
\mathbb EZ^2
=\frac{\mathbb EX^4+C^2}{2C^2}
=2-\delta.
\]

Conditional Jensen then gives \(\mathbb E\rho^2\le2-\delta\). Since \(\mathbb E\rho=1\), the chi-square divergence is \(\mathbb E\rho^2-1\), which verifies both statements in (FI4).

Jensen under the probability measure \(\rho\mathcal B\) gives

\[
\mathbb E_{\rho\mathcal B}\log\rho
\le \log\mathbb E_{\rho\mathcal B}\rho
=\log\mathbb E_{\mathcal B}\rho^2.
\]

This proves (FI5). The fourth-moment bounds \(C^2\le\mathbb EX^4\le3C^2\), at the stated nonnegative-source ferromagnetic scope, give \(0\le\delta\le1\). Hence the logarithm is defined, is nonnegative, and is at most \(\log2\). For a source supported at one vertex, \(\delta=1\) and \(\rho=1\), providing a direct diagonal normalization check.

For all higher moments, the conditional Jensen step and the independent-replica binomial expansion in (FI6) have the correct power \(2^{-k}C^{-k}\). To check the last convolution, use

\[
\sum_{j\ge0}\frac{(2j-1)!!}{2^j j!}z^j=(1-z)^{-1/2}.
\]

Squaring gives \((1-z)^{-1}\). Its coefficient at degree \(k\), multiplied by \(k!\), is exactly

\[
2^{-k}\sum_{j=0}^k
{k\choose j}(2j-1)!!(2k-2j-1)!!=k!.
\]

Only numerical Wick upper bounds are convolved here. The calculation does not replace either original physical field by a Gaussian random variable. It proves (FI6) for every integer \(k\ge1\), with the zeroth moment equal to one. Monotone convergence of the nonnegative exponential series then proves (FI7) for \(0\le\lambda<1\).

The improved constants are asserted only for the unforced density \(\rho\). The source conditioned on its marked component's sign has a different density and is not assigned these constants by this argument.

## 4. Original-current tail transfer

The frozen augmentation contains the support of the original total current \(N\) in \(\Omega\). This is simultaneous containment for all components, so it applies to every fixed finite root collection \(T\), without conditioning on a particular source pair.

The probability of the corresponding FK first-exit event under the augmented source output is

\[
\mathbb E_{\mathcal B_\Lambda}
[\rho_\Lambda\mathbf1_{E_{T,L}}].
\]

Cauchy–Schwarz and the newly proved second-moment bound give exactly the coefficient \(\sqrt{2-\delta_\Lambda}\) in (FI8). There is no additional normalization or inverse-correlation factor.

For a fixed finite-support source and fixed \(L\), both first-exit events are determined by finitely many edges: a path up to its first exit and its one boundary edge suffice. The input's original-current and base spin/coin local convergence therefore pass their probabilities. The fixed-source spin moments pass as well, so \(\delta_\Lambda\to\delta_c\). This proves (FI9) from (FI8).

The alternative use of the input's actual infinite augmentation is also valid. Its completion theorem was proved with the earlier sufficient moment bound; the new coefficient is not used circularly to establish that input. The base FK tail function remains unchanged. The coefficient bound \(\sqrt2\) does not provide a scale-uniform rate of tail decay.

## 5. Complete critical observation and fixed summable sources

The infinite-volume proof of the projection is appropriately separate from the finite component-sign calculation. At a fixed finite-support source, \(Z_\Lambda\) is a bounded local function of the original replicas with a convergent positive normalizer. For a bounded allocation/FK cylinder \(\Phi\), its product with \(Z_\Lambda\) therefore passes through the local spin/coin convergence.

On the other side, the input's complete base FK root-component convergence and fixed-source boundedness justify convergence of \(\mathbb E\rho_\Lambda\Phi\). This is stronger than merely taking a weak limit of an unrestricted connection indicator. The three equalities in (FI10) follow. Bounded cylinder functions generate the full observed sigma-algebra on the countable lattice, so the monotone-class argument identifies

\[
\rho_c=\mathbb E_{\widehat{\mathcal B}_c}(Z_c\mid\mathscr O).
\]

There is no assertion that conditioning on the full random agreement graph automatically produces a specified infinite free FK state. The proof uses conditional-expectation testing under the actual joint law. Its latent spin marginal remains the product of the original critical free states, which is enough for the direct moment and entropy calculations.

For a fixed nonnegative summable source, all truncations are taken in this same critical background and with the same observation \(\mathscr O\). If \(W=\sum_xw_x\) and \(w^A=w\mathbf1_A\), the uniform spin-tail bound and the lower bound \(C_A\ge c_0>0\) imply \(Z_{w^A}\to Z_w\) uniformly. The inherited cluster-numerator estimate and the converging denominators similarly give \(\rho_{w^A}\to\rho_w\) uniformly. The contraction of conditional expectation in \(L^\infty\) consequently passes the projection itself.

At this fixed source, all densities lie in a common bounded interval. Each fixed moment and the relative entropy therefore pass; continuity of \(u\log u\) at zero is sufficient for the latter. Uniform convergence of the physical spin sums passes the fourth moments and the original \(\delta\). The exponential bound follows again by the nonnegative moment series, without assuming convergence of an unbounded exponential in an uncontrolled limit.

The identification with the original current mixture is supplied by the input's exact source truncation: retaining both original marks in \(A\) has probability \(C_A/C\), and the conditional current laws at those marks are unchanged. Its uniform outer-box error is the appropriate justification for restoring a fixed summable source after the finite-source outer-volume limit. The new manuscript does not exchange this with a growing-scale limit.

In (FI9), the root set remains finite. An infinitely supported random mark is handled by truncating its original source distribution and then restoring the controlled mark tail. The manuscript correctly avoids replacing that step by an exit event from an infinite deterministic root set.

## 6. Conditional edge-information budget

For the unforced output, the allocation marginal is \(m\mu\), with \(m=\mathbb E_{\mathcal B}(\rho\mid q)\). The spaces of complete countable-lattice allocations and edges are standard Borel spaces. Disintegrating the actual joint laws gives the conditional density

\[
\frac{d\mathcal B^\rho(\cdot\mid q)}
     {d\mathcal B(\cdot\mid q)}
=\frac{\rho}{m}
\]

for \(m\mu\)-almost every allocation. This is a change-of-measure identity for the actual edge kernels; it requires no separate infinite agreement-domain FK identification.

The logarithmic integrability argument in the manuscript is sufficient. Nonnegative weights imply, for every cluster partition,

\[
a:=\frac{\sum_xw_x^2}{C}
\le\rho\le\frac{W^2}{C}=:b.
\]

At a fixed nonzero summable source, \(a>0\) and \(b<\infty\). The same bounds hold for \(m\) by conditional expectation, so \(a/b\le\rho/m\le b/a\). All logarithms in the chain calculation are consequently integrable, both in finite volume and for the actual critical laws.

Splitting the logarithm and conditioning the first term on the allocation gives

\[
\begin{aligned}
\mathbb E_\mathcal B[\rho\log\rho]
&=\mathbb E_\mu[m\log m]
  +\mathbb E_\mathcal B[\rho\log(\rho/m)]\\
&=D(m\mu\Vert\mu)
  +\mathbb E_{m\mu}
    D\bigl(\mathcal B^\rho(\cdot\mid q)
      \Vert\mathcal B(\cdot\mid q)\bigr).
\end{aligned}
\]

This verifies (FI11), including the averaging measure \(m\mu\). Conditional relative entropy is nonnegative. Subtracting the first term from (FI5) yields exactly (FI12). In particular, its upper bound is nonnegative by the chain rule itself.

The information statement concerns the extra observed FK edges after allocation is given. It is not an assertion that an FK-edge query has a particular covariance sign or contributes to the physical fourth-deficit telescope. No such geometric or dynamical implication is used.

## 7. Scope of this PASS

The new result supplies the full-record two-square projection, the ceilings \(2-\delta\), \(\log(2-\delta)\), and \(k!\), the corresponding exponential estimate, the improved original-source tail coefficient, and the conditional edge relative-entropy budget. Every one of these concerns the unchanged source-current experiment after the prescribed hidden-record projection.

The bound \(\operatorname{Var}\rho\le1-\delta\) is an absolute ceiling. It is not a bound proportional to \(\delta\) for the allocation even mode. The proof also does not reverse the current-to-FK containment, produce a positive macroscopic deficit, or change the status of the non-Gaussian conformal-limit problem. These boundaries are stated correctly.

There are no mathematical corrections or required numerical checks. The final author review-status update and its canonical hash are recorded below.

## Final metadata

After the mathematical freeze, the author changed only the final review-status paragraph. The reviewer read that metadata and verified the final canonical SHA256 of [fk-source-information-sharpening.md](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/fk-source-information-sharpening.md):

\[
\texttt{1f4d525ac80ac392a80e4d21e242d5db32076ad2cb3620afc8353f355166453f}.
\]

The independently audited mathematical freeze remains
\(\texttt{0d82912887206fc7b6258fba467083435080816de63cfe718135a7deb2d83cbc}\).
The (FI1)–(FI12) proof, observed-record conventions, and critical/summable scope are unchanged. This review is complete and frozen.
