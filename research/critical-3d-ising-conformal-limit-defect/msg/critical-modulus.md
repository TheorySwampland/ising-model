# Quantitative critical-modulus result

The completed derivation and primary-literature audit are in [critical-modulus.md](../work/critical-modulus.md). The auxiliary independent derivation and review are in [spectral-rate-check.md](spectral-rate-check.md). No commits were made.

## Main conclusion

A polynomial upper bound for the three-dimensional critical plus-boundary magnetization remains listed as open in van Engelenburg–Garban–Panis–Severo, arXiv:2510.23423v2, p. 8. The audit verified no applicable explicit logarithmic upper bound. The \(c/n\) theorem valid in dimension three is a lower bound, and the power/logarithmic upper theorems in that paper require \(d\ge4\). Hutchcroft's quantitative continuity theorem requires nonamenability and does not cover \(\mathbb Z^3\).

There is nevertheless a genuine improvement for fixed local defect probes. Newman's equation (3.6), p. 255, bounds signed monomial covariances by a sum of spin two-point functions of the absolute-coupling ferromagnet. Combining its verified hypotheses with ferromagnetic coupling monotonicity and the spatial infrared/MMS estimate gives

\[
|\operatorname{Cov}_{\mu_\kappa}(\sigma_A,\sigma_B)|
\le K_{\rm IR}\sum_{x\in A,y\in B}
\frac1{1\vee\|x-y\|_\infty},
\qquad |\kappa_e|\le\beta_c.
\]

This is a known-comparison corollary, with complete transferred algebra in the working note. It applies uniformly to every deterministic signed/weakening background, its unique infinite-volume state, and finite free subgraphs by extending couplings outside the graph by zero. It is not directly asserted for arbitrary finite prescribed-boundary data, which induce fields.

## Actual response and spectrum

For separated finite flip sets \(D_1,D_2\), with coupling masses \(\mathcal K_i=\sum_{e\in D_i}K_e\), and endpoint-set sup-norm separation \(R\ge1\),

\[
|\mathcal M_\eta(D_1,D_2)|
\le16K_{\rm IR}\mathcal K_1\mathcal K_2/R.
\]

For the exact vector of the straight twist,

\[
0\le C(n)\le K_V/n,
\qquad K_V=4K_{\rm IR}(\sinh(2\beta_c)/q)^2,
\]

\[
\rho([1-\varepsilon,1])\le8K_V\varepsilon
\quad(0<\varepsilon\le1/2),
\qquad
\nu([0,\varepsilon])\le2eK_V\varepsilon
\quad(0<\varepsilon\le1).
\]

The corresponding fractional inverse-energy control, requested after the initial derivation, is

\[
\int(1-\lambda)^{-\alpha}\,d\rho
\le2^\alpha C(0)+
\frac{8\alpha K_V2^{\alpha-1}}{1-\alpha}<\infty,
\qquad 0<\alpha<1.
\]

It follows by layer cake, using the linear tail below \(1/2\) and total spectral mass above it. In particular \(\int E^{-\alpha}d\nu<\infty\) for the same range. There is no \(\alpha=1\) endpoint claim. Longitudinal finite-difference estimates \(|\Delta^kC(n)|\lesssim_k n^{-k-1}\) and variance \(O(\log N/N)\) for centered length-\(N\) averages are also recorded.

## Scope

The original qualitative boundary modulus remains useful because it has no support-size cost for the distant bounded probe. The new polynomial estimate has a finite Walsh-expansion cost for both supports, so it does not solve the boundary magnetization problem. Positive spectral moments plus qualitative clustering alone allow logarithmically slow decay; the extra signed comparison and homogeneous spatial infrared bound are essential for the actual rate proved here.

The result still does not establish \(C(n)=O(n^{-4})\), a lower spectral weight near energy zero, summability of the full line susceptibility, or continuum operator matching. At displacement normalization \(a^{-4}\), the new upper bound remains of order \(a^{-3}\), too weak for the desired continuum limit. The main vector and lattice-response files can now cite equations (8)–(11b) of the working note in place of a blanket claim that no quantitative rate is available.
