# Independent tilted-slab variance and entropy review

Research date: 2026-10-08. **Verdict: PASS.** The actual written proof in [tilted-slab-gluing.md](tilted-slab-gluing.md), equations (1)–(34), was checked independently, together with the homogeneous fluctuation interface in [softened-energy-fluctuation.md](softened-energy-fluctuation.md). The latter's previously reviewed fluctuation proof was not rerun. The proposed two-amplitude entropy consequence is also valid with the stated constants and orientation condition.

The final canonical statement and entropy section subsequently passed the [written-file review](tilted-slab-entropy-review.md).

## Shared boundary score

For the positive slab boundary, the short reference source occupies \([2h-N,N]=[h-n,h+n]\). The missing source \([-N,2h-N-1]\) has exactly \(2h\) sites and lies strictly to the left of the boundary plane. On a finite transverse strip, conditioning on the entire slice at \(h\) separates the two open half-lines. Consequently the conditional law of the right half, and hence \(g=\mathbb E[H_+\mid X_h]\), is identical under the short reference and the actual longer source.

The reflected missing source starts at \(N+1\). Its sites and those of the original missing source are initially unsoftened in the short reference, so both independent amplitude interpolations remain admissible. Their minimum source separation is \(2(n+1)\), while there are \((2h)^2\) source pairs. Thus the chi-square exponent is exactly bounded by \(D\theta^2h^2/(n+1)^2\), with \(D=8\beta_c^2K_{\rm IR}^2\). This comparison concerns the entire physical boundary spin marginal; it does not replace that marginal by allocation data.

## Variance transfer

For \(a=\nu(H_+)\), the variance infimum, change of measure, and Cauchy–Schwarz give

\[
\begin{aligned}
\operatorname{Var}_\mu g
&\le\mathbb E_\nu[R(g-a)^2]\\
&\le\operatorname{Var}_\nu g
+\sqrt{\mathbb E_\nu(R-1)^2}\,
\sqrt{\mathbb E_\nu(g-a)^4}\\
&\le\operatorname{Var}_\nu g
+\sqrt{\chi^2(\mu|_{X_h}\Vert\nu|_{X_h})}\,
\sqrt{\nu[(H_+-a)^4]}.
\end{aligned}
\]

The final inequality is conditional Jensen with the reference mean \(a\). No actual-state centering is inserted into the fourth moment. For \(h\le N/2\), the chi-square square root is at most \(\sqrt{De^D}\,\theta h/(n+1)\); multiplying a canonical fourth-moment square root of order \(n\) therefore gives the required \(O(\theta h)\) correction.

## Fourth moment and limit

The uniform homogeneous fourth moment follows from the reviewed uniform fourth-moment convergence, with finitely many small source lengths handled by boundedness. The endpoint normalized negative exponential moment follows similarly from the determinant envelope at fixed parameter and a finite initial set of lengths.

For the short segment, allocation stochastic order bounds the positive fourth tail by the homogeneous law. The mean deficit is at most \(D\theta(\mathfrak h_n+2)\); the right and left exterior sums stated in the proof have the correct endpoints and coefficients. The resulting \(648D^4n^2\) contribution follows from \((3+\log n)^4\le81n^2\).

For the negative tail, \(H\) already contains the factor \(2\beta_c\). Hence the inward amplitude shift needed for \(e^{-(H-a)/\sqrt n}\) is exactly \(n^{-1/2}\). When this shift is unavailable, stochastic order toward the original endpoint and the mean increment bound \(C_E\theta n\le C_E\sqrt n\) give the stated endpoint patch. The combined constant \(M\) in (16) is finite and uniform in \(n,\theta\).

The width passage is valid in its stated order. Hold \(N,h,\theta\) and a finite observed spin set fixed. Its Fisher information converges by local convergence of the finite source and observed probabilities. The unprojected finite-source fourth moment, with its own strip mean, also converges to the canonical fourth moment. Passing the upper bound therefore requires no fourth-moment estimate uniform in width and no convergence of the complete-slice conditional function \(g\). Only afterward is the observed set increased to the full slab using \(L^2\) conditional-expectation convergence.

The variance expansion (28), the two physical cross-covariance sums, and the thick-slab fallback (32) then prove the claimed uniform \(C[h+\log(2N)]\) Fisher bound. The constants in the distance consequence (34) follow from \(\|\partial_\theta\sqrt{P_\theta}\|_2=\sqrt{I(\theta)}/2\).

## Entropy between arbitrary nearby amplitudes

Write \(W=C[h+\log(2N)]\), \(m=2N+1\), and let \(d=|t-s|\le1/3\). One can orient the pair as \((a,b)\) so that \(2b-a\in[0,1]\). Indeed, with \(x=\min(s,t)\), \(y=\max(s,t)\), either \(y+d\le1\), or \(y>1-d\) implies \(x-d=y-2d>1-3d\ge0\). The orientation may have \(\delta=b-a<0\); all subsequent centered tilt inequalities are valid for this sign because the full interval to \(2\delta\) is admissible.

Let \(R=dP_b/dP_a\), let \(\ell_a\) be the projected centered full segment score under amplitude \(a\), and set

\[
A=2C_E m\delta^2,\qquad \varepsilon=W\delta^2.
\]

The full-source variance bound along the admissible interval, together with conditional Jensen, gives

\[
\mathbb E_aR^2\le e^A,
\qquad
-\log R\le A/4-\delta\ell_a.
\]

The uniform Fisher bound gives

\[
\mathbb E_a(\sqrt R-1)^2\le\frac14W\delta^2\le\varepsilon,
\qquad
\delta^2\mathbb E_a\ell_a^2\le\varepsilon.
\]

These are exactly the inputs of the reviewed likelihood-tail lemma in [finite-amplitude-slab-response.md](../work/finite-amplitude-slab-response.md). For \(0<\varepsilon\le1/(4e)\), it proves

\[
\begin{aligned}
D(P_b\Vert P_a)
&\le\varepsilon\left[3+4A+4\log\frac1{4\varepsilon}\right],\\
D(P_a\Vert P_b)&\le\varepsilon(5+A),\\
D(P_b\Vert P_a)+D(P_a\Vert P_b)
&\le\varepsilon\left[8+5A+4\log\frac1{4\varepsilon}\right].
\end{aligned}
\]

At \(\delta=0\), all divergences vanish. Since \(h+\log(2N)=O(m)\), the condition \(m d^4[h+\log(2N)]\to0\) implies both \(\varepsilon\to0\) and \(\varepsilon A\to0\). It also eventually guarantees \(d\le1/3\). The remaining \(\varepsilon\log(1/\varepsilon)\) term vanishes. Every constant is uniform over the initial admissible amplitude, so the conclusion is uniform over arbitrary baseline sequences.

The entropy proof uses the likelihood moment and conditional logarithmic bound in addition to Fisher information. It does not infer entropy control from Fisher or affinity alone. No unrestricted exponential-affinity conclusion follows from this audit.
