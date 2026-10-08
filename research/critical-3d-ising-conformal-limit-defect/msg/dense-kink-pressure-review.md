# Dense kink pressure review

Research date: 2026-10-08. **Verdict: PASS.** The complete actual file [dense-kink-pressure.md](dense-kink-pressure.md), equations (1)–(19), was read and checked. No mathematical correction is required. The separate plateau eigenvalues, the canonical pressure subtraction, and the limitations of the raw geometric example are all retained correctly.

## Noncommuting operator product

The input mean bound applies to \(A=S_-/\Lambda_-\) and \(B=S_+/\Lambda_+\), with each matrix normalized by its own eigenvalue. Both are positive self-adjoint contractions. Thus \(B^2\le B\), congruence by \(A\) preserves the order, and \(A+B\le2qI\) gives

\[
AB^2A\le ABA\le2qA^2-A^3
=q^2A-A(A-qI)^2\le q^2I.
\]

The last square is a polynomial in \(A\), hence commutes with its nonnegative factor \(A\). This proves \(\|BA\|\le q\). The outer powers in \(B^mA^n=B^{m-1}(BA)A^{n-1}\) are contractions, so (7) is valid for every \(m,n\ge1\), with no commutation or projector assumption.

The displayed constant is precisely the general unequal-pressure constant \(q_*\) from [strict-junction-contraction.md](strict-junction-contraction.md). Its definition retains the vertical coupling \(\beta\), the one-step covariance constant, and the admissible interpolation bound \(\kappa_*<\beta\). The sharper symmetric constant is used only in compatible strips where the two endpoint eigenvalues agree.

## Finite physical insertion

Every row in \(I\) contributes a shifted factor \(S_+\), while every intervening unchanged row contributes \(S_-\). Dividing by the baseline eigenvalue at every physical row leaves an additional scalar factor
\((\Lambda_+/\Lambda_-)^{|I|}=e^{p_W|I|}\).
Thus the normalized transfer scalar in (8) is exactly
\(e^{-p_W|I|}H_{I,W}\), not the uncorrected insertion when the plateau pressures differ.

There are \(r-1\) actual unchanged gaps between the \(r\) maximal shifted runs. The Perron identity \(Au=u\) permits one additional \(A\) at the right exterior without changing the scalar. The resulting product contains exactly \(r\) blocks of the form \(B^mA^n\), all with positive integer exponents. Applying (7) to these blocks gives \(q^r\). This also works for a single run, where the inserted exterior factor supplies the sole pair. No added physical kink is being counted.

Taking the canonical limit at fixed finite \(I\) is legitimate: the insertion is bounded and supported on finitely many edges, and the pressure difference \(p_W\) has its already established canonical limit \(p\). The estimate therefore holds for every finite \(I\) in full space. The pointwise lower bound \(H_I\ge e^{-2\beta|I|}\) gives the upper free-energy bound
\[
-\log H_I+p|I|\le(2\beta+p)|I|.
\]
This checks both signs in (11). The straight-line specialization uses the canonical identity \(p=0\); the source does not assume that identity in arbitrary finite free cross-sections.

The maximal-run convention is necessary and correctly stated. Adjacent shifted rows belong to the same excursion, so splitting an interval artificially cannot increase the number \(r\) in the bound.

## Periodic canonical pressure

A nonconstant cyclic binary word has \(r\) shifted runs and \(r\) unchanged runs, all nonempty. Cutting at an unchanged part of the word ensures that \(N\) repeated finite periods have exactly \(Nr\) shifted runs, with no merging across the period boundary. Their number of shifted rows is \(NM\).

In finite width, extracting the individual factors \(\Lambda_-^{T-M}\Lambda_+^M\) from the physical period product and then comparing with the straight reference \(\Lambda_-^T\) gives
\[
p_{T,W}=M p_W+\log\rho(\mathcal P_W).
\]
The normalized product is generally nonsymmetric, but it has positive entries. Its Perron eigenvalue is positive and bounded by its operator norm; the \(r\)-factor contraction therefore gives \(\rho(\mathcal P_W)\le q^r\). No spectral-gap claim for that product is used.

For the full-space statement, the proof first applies the finite-insertion theorem to \(I_N\) after transverse exhaustion. The periodic packet theorem then gives the limit \(N^{-1}\log H_{I_N}\). This order proves (15) without an unjustified exchange of a growing observation and width limit. The excess cost is exactly \(M p-p_T\), and division by \(T\) gives the stated lower bound \(c/2\) times the kink density. At fixed period, the uniform packet endpoint error also justifies the separate identity \(p_T=\lim_Wp_{T,W}\).

The two constant words correctly lie outside the nonconstant-word argument. They have no interfaces: their relative pressures are \(0\) and \(Tp\), respectively. Both vanish only in the canonical translated-line case.

## Raw geometric limit

For \(I_N=\{1,3,\ldots,2N-1\}\), there are exactly \(N\) shifted rows and \(N\) maximal runs, separated by one unchanged row. The complete sign field returns to the original one after every excursion, including at the exterior ends. Thus (17) follows directly from the canonical \(p=0\) case.

At lattice spacing \(a\), every shifted longitudinal piece and every transverse connector stays within distance \(a\) of the corresponding straight line. Choosing \(2Na\to L\) gives the exponent in (18). Multiplying the logarithmic bounds in (17) by \(a\) gives the lower coefficient \(cL/2\) and upper coefficient \(\beta L\) in (19); no existence of the intermediate scaled limit is asserted.

The source explicitly records that the \(2N\) added transverse connectors have total physical length tending to \(L\). Thus this example establishes bare discontinuity under Hausdorff closeness, not a smooth tangent approximation or convergence of the modified length to the straight length. Its divergent kink count and connector length leave room for perimeter or corner counterterms. The result neither excludes a renormalized continuum defect nor selects a counterterm.

## Scope

The theorem gives a uniform positive cost per actual closed binary excursion after the correct plateau pressure is removed, including one-row gaps. Its canonical straight-line specialization has no plateau term. It is independent of the earlier long-dwell projector approximation and does not infer a positive infinite-width overlap, a generic ribbon upper bound, or a conformal limit.
