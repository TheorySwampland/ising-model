# Independent reconstruction: explicit source cardinality, complete Taylor average and the remaining joint term

Research date: 2026-10-06 UTC. Reviewer: amplitude_batch14, independent unit 3.3.2. This is the final bounded mathematical cross-check requested for batch fourteen.

## 1. Exact object, read scope and verdict

The entire manuscript batch14-source-audit-odd-source-annular-deficit.md was read, all 526 lines and AD1--AD42. Its frozen identity is 32,787 bytes, SHA-256 2cd100981709e5d18e94a398191aa8134466ab4ce4268ca78e39bbae592dd16e, Git blob 20260d5334b83c438235f3477fc87ceefb206cfc.

The underlying peer author manuscript was also read completely at checkpoint 8c2ad838256aa53e6493bc50ae1f5b3cc6b1fe61: odd-source-annular-deficit.md, 35,165 bytes, SHA-256 de51edc43e285131f0ef17a3171bae990b265d39d3459fee8855685f9b530aa1, Git blob 562a9d97f36b97b6d8753088c266562f00927f38. Only the opening verdict and conventions of that peer's separate review were read in this branch; its entire review was read by the source auditor, not newly by this reviewer.

**Verdict: the new susceptibility/cardinality estimate, complete odd-Taylor average and exact branch-covariance identity pass independent reconstruction.** The averaged positive deficit and the branch covariance are correctly left unresolved. The fixed-positive-tilt ghost theorem is not replaced by this deficit budget, and no selected-surplus mixing theorem is inferred.

## 2. Explicit cardinality and the susceptibility factor

Let \(P\) be an odd set of \(k\) distinct ports, separated from the root/window by the distance scale \(D\), and write
\[
F_P(x)=g_{\{x\}\cup P},\qquad
a_z=G_{uz}F_P(z)/F_P(u),\qquad
A_j=\sum_{z\in\mathcal A_j}a_z,\qquad
V_j=\sum_{z\in\mathcal A_j}G_{uz}.
\]
The actual source-multiplicity identity is \(S_P(x)=F_P(x)\Omega_P(x)\), with \(1\le\Omega_P(x)\le k\). The ordinary two-point transport bounds \(S_P(x)/S_P(u)\) by constants independent of \(k\). Therefore
\[
c/k\le F_P(x)/F_P(u)\le Ck,\quad
A_j\ge(c/k)V_j,\quad d_j:=V_j/A_j\le Ck.
\]
The small transport parameter is \(C_\kappa MD^{-\kappa}\), with \(0<\kappa<1/3\). Its constants are independent of \(k\); it is not silently made small by a source-cardinality assumption.

For separated annuli \(j<\ell\), the first normalized main two-hit term averages exactly to \(d_j\), with error \(CkR_j/R_\ell\). The second costs \(Ck\,g_\ell/g_j\). There is only one source-ratio cost in each term.

The same-annulus estimate is the consequential point. Symmetry gives
\[
\sum_{z,v\in\mathcal A_j}B(z,v)
=2\sum_{v\in\mathcal A_j}a_v
  \sum_{z\in\mathcal A_j}\frac{G_{uz}}{G_{uv}}G_{zv}
\le C A_jR_j^3g_j.
\]
After division by \(A_j^2\), this is \(Ck\), including repeated markers. A pointwise estimate of both \(F_P\) ratios would introduce an unnecessary additional \(k\).

The root-excluded source-bearing correction is bounded by
\[
\mathscr E_v(z)\le C_\kappa\binom{k}{2}D^{-\kappa}.
\]
Using the orientation \(a_v\mathscr E_v(z)\) for \(z\) in the inner annulus makes its normalized sum at most
\[
C_\kappa k\binom{k}{2}D^{-\kappa}/g_j.
\]
This is the entire cubic source factor. At \(k=1\) this correction vanishes; at \(z=v\) the correction is defined to be zero and the main term already bounds the exact one-hit quantity.

Regularity supplies \(g_j\ge c\chi_{R_j}/R_j^3\). The native all-ratio sliding estimate, used once for each radius with the same constant, gives
\[
\frac1{g_j}
\le C\frac{R_j^3}{\chi_{R_j}}
\le C R_j\frac{M^2}{\chi_M}.
\]
Consequently
\[
\sum_j[1+(L-j)]\,\frac1{g_j}
\le C\frac{M^2}{\chi_M}
       \sum_j[1+(L-j)]R_j
\le C'\frac{M^3}{\chi_M}.
\]
The geometric sum is finite independently of \(L\), including \(L=1\). No repeated sliding constant generates an extra radius power.

The separated geometric errors and the same-annulus terms together cost \(Ck/L\). Subtracting the squared mean uses the exact finite-law identity \(EU^\Gamma=1\). The off-diagonal constant terms leave the signed weighted sum of \(d_j-1\); retaining positive parts gives
\[
\limsup_\Gamma\operatorname{Var}U^\Gamma
\le\mathcal D_P+\frac{Ck}{L}
+C_\kappa k\binom{k}{2}
     \frac{M^3D^{-\kappa}}{\chi_ML^2}.
\]
The source manuscript's AD1 and signed AD24 have the same meaning and correct sign. The stated TV bound AD25 follows from its finite common measure, the explicit \(k\,n^2/r+\binom{k}{2}n^2D^{-\kappa}\) rejection term and the pair-IIC marginal bound.

The retained \(\chi_M\) gives a stronger estimate than replacing it immediately by \(cM^{4/3}\). It does not turn the fixed-port correction \(D^{-\kappa}\) into the ghost proof's different field error \(\chi_N/N^3\).

## 3. Why the complete Taylor sum is valid

The Gaussian width is \(N\), and the distant-port scale is \(D\). They are distinct. For the original variance-normalized source \(f_N\), the exact ordered-list weights are
\[
q(m,\mathbf p)=
\frac{z^m\prod_i f_N(p_i)\,
 g_{\{u\}\triangle P(\mathbf p)}}
 {m!\,H_{N,u}(z)},\qquad
P(\mathbf p)=\triangle_i\{p_i\}.
\]
They form the complete odd probability law. No far-list normalizer replaces \(H_{N,u}(z)\).

The good event requires every occurrence to lie outside \(u+\Lambda_D\). On this event only, translation by \(-u\) leaves a nonempty odd parity set of size \(k\le m\), disjoint from the translated root and window. The same annular family is fixed for all such lists. Thus the separated distinct-port theorem applies to the conditional current law for every good list.

A nearby pair of labels that cancels from parity is still a bad list. All bad lists, including the singular one-occurrence list at the root, are charged to the original subprobability \(\delta=q(\mathsf F_D^c)\). The fixed-port theorem is not applied to them.

The exact factorial estimate is
\[
q(m=2j+1)\le\frac{(z^2/2)^j}{j!}.
\]
The right side has total mass \(e^{z^2/2}\); it is an upper summation bound, not a normalized Poisson probability. For bounded \(0<z\le Z\), it supplies every needed polynomial moment uniformly. Since \(k\le m\), it controls \(k,\binom{k}{2},\sqrt{k}\) and \(\sqrt{k\binom{k}{2}}\).

The average deficit is exactly
\[
\overline{\mathcal D}
=\sum_{\mathsf F_D}q(m,\mathbf p)\mathcal D_{P(\mathbf p)-u}.
\]
Its integrability follows from \(\mathcal D_P\le Ck\). Cauchy--Schwarz on this subprobability gives
\[
\sum_{\mathsf F_D}q\sqrt{\mathcal D_P}
\le\sqrt{p_{\rm far}\,\overline{\mathcal D}}
\le\sqrt{\overline{\mathcal D}}.
\]
Convexity of TV then proves AD36, including its \(\delta+\tfrac12\sqrt{\overline{\mathcal D}}\) terms and its unchanged pair-IIC cost. There is no division by \(p_{\rm far}\), order cutoff or source-order remainder.

The exact occurrence-selection identity AD39 uses the same \(H\) denominator and \(C_{uy}=\langle\sigma_u\sigma_y\cosh(zY_N)\rangle\). The complete two-mark pairing bound gives
\[
E_q L_{u+\Lambda_D}
\le e^{z^2/2}
\left[
\frac{\sum_{y\in u+\Lambda_D}f_N(y)G(u-y)}{\ell_u}
+z^2\sum_{y\in u+\Lambda_D}f_N(y)\ell_y
\right].
\]
The lower macroscopic-root profile for \(\ell_u\), and the global bound \(f_N(y)\ell_y\le CN^{-3}\), yield AD37. Repeated positions are included in its occurrence count.

Each finite list and finite annular family is first passed through ordinary free-volume exhaustion. The full Gaussian source is obtained with its original normalization, by a finite source cutoff followed by the source-support limit. Positive Taylor masses and the moment bound supply the needed countable sum. This is a local-law argument; it does not average a putative infinite global annular connection variable.

The first moment of \(F_P(z)/F_P(u)\) under source-list weights cannot upper-bound the positive part of its inverse annular mean. The audit expressly retains this nonlinear deficit. The smooth full \(H\) profile therefore does not close AD35 by Jensen's inequality or by positivity.

## 4. The exact joint-test remainder and surplus boundary

For a bounded centered first-color local test \(F\) and a bounded original-total statistic \(J\), write \(|F|\le a\), \(|J|\le b\), \(\pi(F)=0\). The common submeasure has missing mass \(\rho\) on each side. Thus, with a remainder \(R\) satisfying \(|R|\le2ab\rho\),
\[
E_Q(UFJ)-\sum_z w_zE_{\gamma_z}(FJ)=R.
\]
Since \(EU=1\), rearrangement and branch covariance expansion give
\[
\begin{aligned}
E_Q(FJ)
&=\sum_z w_z\operatorname{Cov}_{\gamma_z}(F,J)
 +\sum_z w_z\mu_{uz}(F)E_{\gamma_z}J\\
&\quad-\operatorname{Cov}_Q(U,FJ)+R .
\end{aligned}
\]
Both the negative sign on the annular covariance and the positive sign on \(R\) in AD41 are correct.

The bounds
\[
|\mu_{uz}(F)|\le2a\varepsilon_\Gamma,\qquad
|\operatorname{Cov}_Q(U,FJ)|\le ab\sqrt{\operatorname{Var}U}
\]
then prove AD42 with constants \(2\rho+2\varepsilon_\Gamma\). Fixing all markers permits the local \(\varepsilon_\Gamma\) limit. The displayed difference has a quantitative limsup without assuming that either global-\(J\) expectation converges separately.

The original total, and hence a wired target/port statistic read from it, is invariant under the finite restricted switch. Within \(\gamma_z=\mu_{uz}\otimes\mu_{zP}\), the colors are independent, but \(J\) reads both colors. Its branch covariance with \(F\) need not vanish. A global wired statistic also needs its own limiting construction; complete local count TV alone does not pass it.

The selected-surplus law contains the original \(W_f\), a selected occurrence and the nonlocal \(c_I-2\) weight. AD36 averages an ordinary odd law with denominator \(H_{N,u}\); it does not replace those surplus weights. The ghost proof preserves an enlarged total, and may move individual ghost counts of the original source color. It does not establish invariance of the original source list or independence of the selected-surplus record.

The audit's interface therefore identifies an actual remaining covariance. It does not supply its sign, its decay or the centered far term required for the radial primitive.

## 5. Provenance and acceptance boundary

The previously completed native checks of all-ratio sliding, Gaussian Taylor pairing, relative spectral transport and fixed-family pair-IIC comparison are recorded in batch14-amplitude-ghost-review-sources.json and the earlier full-density review. They are used here within those recorded scopes; no new whole-paper read is claimed.

The exact target and relevant source identities appear in batch14-amplitude-odd-deficit-review-sources.json. Byte checks do not constitute a mathematical verifier. No current truncation, numerical experiment or simulation was used. Other research units remained read only.

These accepted consequences leave the positive deficit and branch covariance explicit. They neither alter the frozen successful local ghost theorem nor settle fixed pure-power normalization, full-sequence field uniqueness, a persistent non-Gaussian witness or conformal covariance.
