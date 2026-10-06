# Independent audit of the massive Green comparison

Date: 2026-10-06. Reviewer: radial branch, Ising 3.3.2, batch 13.

**Pass.** Target: batch13-massive-green-covariance-boundary.md, 19,624 bytes, SHA256 610d31682e90e3309ef717f495fc889c75312b1bec1380cd5dae5dabd96739e6. The complete MG1–MG34 text was read at the preceding 19,611-byte version, SHA256 39774b01e64b06a1a21c135460774b8bf918ba77b7dd2b82e55993ba821a5b25. The final change only states \(t>0\) in the positivity assertion for \(b_t\); that corrected paragraph and its surrounding argument were reread. No mathematical claim otherwise changed.

## 1. Independent checks

The log-concavity argument is valid including the zero part of the one-sided Poisson sequence. For a Toeplitz minor with ordered rows and columns, the two crossed indices are the extremes and have the same total as the other two indices. If the crossed product is nonzero, all four indices lie in the interval support, and decreasing successive ratios give the required minor sign. If it is zero, the minor is already nonnegative. Reflection transposes the Toeplitz matrix. The two-row Cauchy–Binet identity, with finite intermediate cutoffs followed by entrywise convergence, therefore gives log-concavity of the convolution. Evenness supplies monotonicity from zero; multiplying successive ratios proves MG15 and hence both MMS comparisons in MG16.

The reflection geometry covers the stated affine coordinate and diagonal site planes. Their integer defining coordinate changes by at most one along an edge, so the two strict sides communicate only through the fixed plane. Conditional independence in finite reflection-symmetric Dirichlet boxes gives the square of the same conditional mean. For coordinate bond planes, the absolute cross-term expansion is integrable: the estimate \(|ab|\le(a^2+b^2)/2\) cancels precisely the crossing-edge diagonal terms, leaving the strictly positive mass and the other nonnegative quadratic energies. The killed-walk kernels then pass to the infinite lattice entry by entry. Mixture positivity requires no uniform conditional-law limit in the mass.

The Gaussian and box bounds hold uniformly for every real \(R,N\ge1\). The walk has coordinate variance \(2t\), so \(E|X_t|^2=6t\), the unsaturated Gaussian constant in MG20 is \(2\), and the saturated mass in MG22 is exactly \(R^2\). The Fourier prefactor \(\pi^{-3/2}\) in MG28 is correct. The scalar maximum and sum retain one fixed coefficient sequence; no scale-dependent covariance is chosen. The earlier contribution in MG31 equals \(e^{2j-6s_{j-1}-4}\), agreeing with the independent maximum calculation. All estimates at \(\lambda N\) use one fixed \(\lambda>1\), and both sequence limits concern the same mixture.

The DCP-type inequality is proved directly from positive terms, with \(R_j\le n<R_{j+1}\) and \(a_ja_{j+1}R_j\ge1/3\). The proof does not apply a theorem about Ising measures to this Gaussian comparison. The threshold distinction between \(>\eta\) in EB and \(\ge\eta\) in MG4 is harmless: one may squeeze with slightly smaller and larger fixed positive thresholds. The concluding scope is accurate, including the absence of any assertion about a non-Gaussian realization.

## 2. Two further consequences requiring no new estimate

The same fixed covariance also has the axial logarithmic exponent and strict axial growth

\[
\frac{\log q_*(n)}{\log n}\longrightarrow-\frac32,
\qquad
\frac{n^2q_*(n)}{\log n}\longrightarrow\infty.
\tag{MR1}
\]

Indeed, for \(R_j\le n<R_{j+1}\), the proof of MG29 already gives \(q_*(n)\ge c a_{j+1}/n\). As \(\log n-t_{j+1}=O(j)\) and \(\log n\asymp j^2\),
\[
\log q_*(n)\ge-\tfrac32\log n-C\sqrt{\log n}.
\]
For the upper bound, the cube of radius \(\lfloor n/3\rfloor\) contains at least \(cn^3\) sites with covariance at least \(q_*(n)\), by MG1. Thus
\(q_*(n)\le C\chi_*(n)/n^3\). Equation MG27 and the explicit EB cycle give
\(\log\chi_*(n)=\frac32\log n+O(\sqrt{\log n})\). This proves (MR1); its second assertion follows because \(\frac12\log n-C\sqrt{\log n}-\log\log n\to\infty\).

The bubble diverges as well:

\[
\sum_xG_*(x)^2=\infty.
\tag{MR2}
\]

Retain only the \(j\)-th mass and points in a cube of radius \(\lfloor R_j/6\rfloor\). Its nonzero points have \(\ell^1\) norm at most \(R_j/2\). Equations MG16–MG17 therefore give \(G_*(x)\ge c a_j/R_j\) throughout this cube, with the onsite bound covering zero. There are at least \(cR_j^3\) such points. Consequently its contribution to the bubble is at least
\[
c a_j^2R_j=c e^{2j}\longrightarrow\infty.
\]
Neither deduction introduces a fourth-point law or a Binder lower bound.

## 3. Reading and validation boundary

This is an independent complete audit of the MG manuscript, using the completely read and previously audited EB cycle as its retained scalar input. The elementary Green, heat-kernel, Toeplitz and reflection arguments were checked directly from the displayed proofs; no new external theorem or primary-paper claim is needed for these checks. The companion input record distinguishes the complete first reading from the localized final text correction and records both fingerprints.

Only this short scratch review and its source record were written. MG, LK, EB, SW, ST, canonical files and other units were not edited. No numerical experiment or mathematical checker was used. The new text was checked for stray ASCII control bytes; executable use was limited to source inspection and fingerprinting.
