# Four-smooth-leg response result

The canonical note is [smooth-bulk-response.md](../work/smooth-bulk-response.md). The independent source and one-bond audit is [bulk-nongaussian-literature.md](bulk-nongaussian-literature.md); the window/error proof passed [a separate written review](smooth-bulk-response-review.md). No commits were made.

## Actual lower comparison

In the homogeneous ferromagnetic critical state, take four nonnegative compact smooth test functions with separated supports and their fixed reference-normalized fields \(M_i\). For a nearest-neighbor bond \(e=uv\), set \(F_i(z)=\langle M_i\sigma_z\rangle\), and let \(\Delta_e^-C_{34}\) mean the original \(\langle M_3M_4\rangle\) minus its expectation after that bond is literally flipped. Then

\[
\boxed{
-\kappa(M_1,M_2,M_3,M_4)
\ge\gamma_e[F_1(u)F_2(u)+F_1(v)F_2(v)]\Delta_e^-C_{34},
}
\]

\[
\gamma_e=\frac{1+t^2-2tG(u,v)}{2(1-tG(u,v))},
\qquad t=\tanh\beta_c,
\qquad (1-t)/2\le\gamma_e\le1/2.
\]

This follows from the normalized source-current deletion inequality in Liu–Panis–Slade, arXiv:2405.17353v2, Appendix B. The four smooth legs remain on the left throughout; the current source factor reconnects the first two legs through the bond endpoints. The auxiliary defect law is normalized exactly, and no macroscopic partition-ratio loss appears. A bond deletion gives the same formula with coefficient one and the deletion response in place of \(\gamma_e\Delta_e^-\).

## Collective extension and limitation

For a finite bond window, the note proves

\[
\mathfrak D\ge2pA_{\mathcal E}-2p^2B_{\mathcal E},\qquad0\le p\le1,
\]

where \(A\) is a weighted sum of normalized energy/flip responses and \(B\) is an explicit sum of products of normalized propagators, given in equations (10)–(11). The nonpositive repeated-edge third cumulant removes the diagonal error; distinct edges contribute the factor \(p^2\). Optimization gives \(\mathfrak D\ge\min\{A,A^2/(2B)\}\) when \(B>0\). All terms retain degree four in the prescribed source normalization.

The final written review made two scope points explicit in the canonical note. The deletion and dilution theorems require pairwise disjoint finite source supports, exactly as in the four separated smooth-leg application; no repeated-source extension is claimed. The displayed minimum is a coarser lower bound: the exact optimized value is \(2A-2B\) for \(B\le A/2\), and \(A^2/(2B)\) for \(B>A/2\).

For the requested \(b_a=c_0a^{3-\Delta}\), infrared plus Lebowitz proves that the entire one-bond lower witness is \(O(a^{4-4\Delta})\), uniformly in its position. It vanishes for every \(\Delta<1\). This does not upper-bound the actual fourth cumulant. A planar macroscopic window has the unconditional estimates

\[
A_{\mathcal E_a}\le C a^{2-4\Delta},\qquad
B_{\mathcal E_a}\le C a^{2-4\Delta}\log(2/a).
\]

No lower bound on \(A\) at the required scale has been proved, so the optimized comparison is not yet a non-Gaussian continuum theorem. The missing input is now a specific collective response relative to its visible error, rather than an unspecified fused-leg conversion.

## Fold and literature scope

The independent [folded four-point note](folded-bulk-fourpoint.md) proves the normalized identity

\[
\kappa_{\rm reflected}=\kappa_{\rm same\ side}+2\Delta_{\rm product},
\qquad\Delta_{\rm product}\ge0.
\]

It yields a same-side lower comparison but subtracts the gap from the reflected negative cumulant. Exact finite nearest-neighbor folded examples show that changing positive rung fields to signed ones can either increase or decrease the full product gap, so modular-field FKG does not by itself transfer a defect gap to the homogeneous bulk. These finite examples do not rule out additional critical-model-specific information. The lead's complementary all-six allocation-deficit route is a separate construction and does not duplicate the deletion bound here.

The source audit found no rigorous new theorem supplying the desired normalized three-dimensional infinite-volume smooth-leg lower bound. It did verify a recent all-dimensional **torus** cumulant/thermal-response inequality, but its nonzero normalized conclusion requires high dimension, periodic volume, and a specified near-critical parameter. The main note imports its pointwise finite-graph ingredients instead, with the correct source and volume normalization. Bootstrap/non-Gaussian numerical claims were not adopted as lattice theorems.
