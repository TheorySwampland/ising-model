# Thermal and deleted-domain source audit, 2026-10-06

This is an independent read-only audit of selected overlapping inputs at repository commit [`b0c16379e27c23b0c4860848a411c60edbe00f27`](https://github.com/TheorySwampland/ising-model/tree/b0c16379e27c23b0c4860848a411c60edbe00f27). It does not adopt another unit's summary as a proved theorem. The exact finite arguments below were read; the additional imported current localization/capacity proofs were not newly re-audited in this continuation. No original normalization, full-sequence, or conformal obligation is declared closed.

## 1. The quadratic energy comparison already exists

The parent proposed comparing positive-coefficient bond energy to a Gaussian quadratic form, then obtaining a complete cooling estimate by integrating its variance. Both arguments already occur in [the other unit's `weak-thermal-tilt-independence.md`, §3, Lemma 2](https://github.com/TheorySwampland/ising-model/blob/b0c16379e27c23b0c4860848a411c60edbe00f27/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/weak-thermal-tilt-independence.md). Their proof is valid independently of that file's expressly qualified CJN inputs.

Let a finite zero-field free ferromagnetic Ising law have covariance matrix \(\Gamma\), and let \(J\) be symmetric, zero diagonal, and entrywise nonnegative. Put
\[
Q=\sigma^{\mathsf T}J\sigma,\quad E=Q-\operatorname{tr}(\Gamma J),
\quad T=\Gamma^{1/2}J\Gamma^{1/2},
\quad H_2=\operatorname{tr}T^2,\quad \Lambda=\|T\|_{op}.
\]
An edge coefficient \(u_{ij}\) means \(J_{ij}=u_{ij}/2\). Neither \(J\) nor \(T\) is asserted positive semidefinite.

Every coefficient of the spin-product expansion of \(Q^n\) is nonnegative. The ordinary labeled Ising pairing inequality, including repeated labels, gives
\(\mathbb E Q^n\le\mathbb E(Z^{\mathsf T}JZ)^n\), where \(Z\) is Gaussian of covariance \(\Gamma\). One must apply this to the *raw* energy before centering. For \(s\ge0\) and \(2s\Lambda<1\), absolute Gaussian exponential integrability justifies summing the series. The first moments agree exactly, so
\[
\mathbb E e^{sE}
\le e^{-s\operatorname{tr}T}\det(I-2sT)^{-1/2}
\le \exp\!\left(\frac{s^2H_2}{1-2s\Lambda}\right).
\]
The final estimate follows by expanding the finite determinant logarithm and using
\( |\operatorname{tr}T^k|\le \Lambda^{k-2}H_2\) for \(k\ge2\). This is a finite-matrix statement, with no continuum determinant or critical exponent assumption.

For cooling, retain the original centering and decrease the selected physical couplings by \(t u_e\), while they remain nonnegative. With \(\ell(t)=\log\mathbb E e^{-tE}\), one has \(\ell(0)=\ell'(0)=0\). The four-point Lebowitz bound and GKS give
\[
\ell''(t)=\operatorname{Var}_t Q
\le 2\operatorname{tr}(\Gamma_tJ\Gamma_tJ)
\le 2H_2,
\qquad
1\le\mathbb E e^{-tE}\le e^{t^2H_2}.
\]
The last comparison is entrywise, using \(J\ge0\) and \(0\le\Gamma_t\le\Gamma\), not a Loewner comparison. It covers the complete ferromagnetic cooling interval. A signed profile can be split into two nonnegative profiles and treated with Hölder on a sufficiently small common two-sided interval; the raw coefficient comparison cannot simply be asserted for signed \(J\).

**Conclusion:** redeveloping this determinant or cooling argument is not a new contribution of unit 3.3.2. Its native exponent-free application with the infrared estimate gives a useful but auxiliary small-perturbation estimate; it does not supply an independently nonzero thermal response.

## 2. The CJN boundary is material and explicitly recorded

Read at the same commit:

- [`signed-thermal-neighbourhood.md`](https://github.com/TheorySwampland/ising-model/blob/b0c16379e27c23b0c4860848a411c60edbe00f27/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/signed-thermal-neighbourhood.md).
- [`free-state-local-thermal-window.md`](https://github.com/TheorySwampland/ising-model/blob/b0c16379e27c23b0c4860848a411c60edbe00f27/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/free-state-local-thermal-window.md).
- [`thermal-response-metric.md`](https://github.com/TheorySwampland/ising-model/blob/b0c16379e27c23b0c4860848a411c60edbe00f27/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/thermal-response-metric.md).
- [`reassessment-2026-10-04.md`](https://github.com/TheorySwampland/ising-model/blob/b0c16379e27c23b0c4860848a411c60edbe00f27/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/reassessment-2026-10-04.md).

Those files now expressly distinguish the independent finite energy and FK arguments from integration steps that import CJN's raw fourth-defect coupling monotonicity. The cited source's subsidiary inequality (43) has a finite counterexample; the displayed raw monotonicity theorem (7) is recorded as having an unresolved proof input, **not** as disproved. Accordingly the qualified signed or growing thermal windows cannot be used here as unconditional theorems. No such window is imported into the new DLR argument.

The finite FK construction in [`thermal-curvature-kernel.md`](https://github.com/TheorySwampland/ising-model/blob/b0c16379e27c23b0c4860848a411c60edbe00f27/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/thermal-curvature-kernel.md) is separate and checks out: for one positive source, inclusion-coupled FK bonds and source-mass-weighted inheritance of lower cluster colors give a scalar martingale with squared cost exactly the source variance loss. The resulting nonnegative hinge-response kernel has mass one half of the bond derivative of the source variance. This controls any bounded-second-derivative scalar statistic once the *raw variance response* is small. It is not a vector convex-order statement or a monotonicity result for variance-normalized shape statistics.

## 3. The newer native route has different, explicit premises

Read [`native-thermal-stability.md`](https://github.com/TheorySwampland/ising-model/blob/b0c16379e27c23b0c4860848a411c60edbe00f27/research/critical-3d-ising-conformal-limit-2/msg/native-thermal-stability.md) completely. Its finite continuity step is an exact parity-component likelihood identity, not CJN monotonicity. For attenuation \(t'_e=s_et_e\) of high-temperature parameters, the marked component record has density
\[
\frac{W(r)J_{H\setminus S}}{J_H R},\qquad
W=\prod_{e\in\xi}s_e,\quad R=V'/V.
\]
Sourceless domain comparison gives \(J_{H\setminus S}\ge J_H\), and GKS gives \(R\le1\). Consequently both the variance loss fraction and the total variation of the complete **native parity record** are bounded by \(\mathbb E(1-W)\). The perturbed source normalizer is correctly retained. It is not a theorem about all even current counts or an independent background current.

The subsequent defect gain uses an imported native-capacity estimate and explicit critical power/source lower bounds. For \(G(x)\lesssim(1+|x|)^{-p}\), \(V_N(f)\gtrsim N^{6-p}\), and \(1<p<3/2\), it obtains the window \(\varepsilon_NN^{3-p}\delta_N(f)^{1/4}\to0\). At \(p=3/2\), an additional \(\log N\) occurs. This does not establish those powers for the actual model or an actual thermal crossover at the same scale. The imported capacity/localization proofs were not audited afresh here, so this continuation does not silently promote their standing.

The energy matrix argument in [`native-energy-independence.md`](https://github.com/TheorySwampland/ising-model/blob/b0c16379e27c23b0c4860848a411c60edbe00f27/research/critical-3d-ising-conformal-limit-2/msg/native-energy-independence.md) is consistent with §1. Its independent exponentials use \(C'\le CAC\) entrywise, a short heating Riccati bound and complete cooling domination. Its field independence and signed-tilt conclusions additionally assume the stated power regime and a Gaussian spin subsequence.

Read the finite source-response and insertion arguments in [`growing-energy-odd-projection.md`](https://github.com/TheorySwampland/ising-model/blob/b0c16379e27c23b0c4860848a411c60edbe00f27/research/critical-3d-ising-conformal-limit-2/msg/growing-energy-odd-projection.md). The source-correlated energy exponential uses the exact multiplicative change \(J_e=\beta_c e^{h_e/\beta_c}\), including the indispensable centering correction \(\sum_e(J_e-\beta_c-h_e)G_c(e)\). For overlapping spin energy insertions, the complex additive-coupling identity correctly generates falling-factorial rather than ordinary count products. Its uniform constants and positive-power growing blocks still require the explicit two-sided power and quantitative mixing inputs. It neither proves \(\lambda_R\) converges nor supplies a response lower bound. Our fixed-local convex-order theorem is not a substitute for these sourced-count estimates.

The grid/noisy-record notes were read to the extent needed for this route comparison. Their conditional independence or reconstruction conclusions do not identify a nonzero energy field. Weak record strength on a fixed Gaussian branch cannot be interchanged with diverging record strength. No gap between those regimes is closed here.

## 4. Bounded deleted-domain response is exact but not controlled

Read [`bounded-domain-conformal-response.md`](https://github.com/TheorySwampland/ising-model/blob/b0c16379e27c23b0c4860848a411c60edbe00f27/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/bounded-domain-conformal-response.md) completely. Its finite cluster factorization gives, under the same reference two-current law for a fixed opposite pair,
\[
1-p_A=\mathbb E h_A(C),\qquad
h_A(C)=\mathbf1_{C\cap A=\varnothing}\frac{g_A(G\setminus C)}{g_A(G)}\in[0,1].
\]
Thus source motion is the signed difference of two bounded deleted-domain ratios. Finite factorization and GKS justify this without any source-conditioned stochastic domination. Passing the expectation through outer exhaustion via its four-spin identity is also legitimate and does not construct an infinite random deleted domain.

The elementary denominator obstruction is genuine: the vacuum probability of zero counts on every edge incident to a deleted set \(C\) satisfies
\(\delta_C\le\prod_{e\in E_C}\operatorname{sech}J_e\). A reference source cluster contains a path between the opposite sources, so for macroscopically separated sources this can be \(e^{-c/a}\). An absolute mixing error cannot be divided by this quantity at no cost. The note does not claim that the signed response is large, only that the cited absolute homogeneous-current mixing theorem is insufficient to make it small.

Its conformal equivalence additionally assumes separated pointwise limits, a Riesz two-point function and similarity covariance. None of these hypotheses, nor the missing signed random-domain response estimate, follows from the fixed-local even-field theorem or from the quadratic thermal bound in §1. Near-collision distributions remain a separate issue.

## 5. Research decision

These exact sources explain why another bare-energy thermal-window enlargement is not the next independent advance toward pure-power normalization or full-sequence spin shape. Existing estimates control upper responses and conditional continuity; they lack an actual scale-matched positive response or centered source-shape estimate. The continuation therefore tests the discrete DLR score directly. That route uses neither a Gaussian spin premise nor an imported disputed fourth-cumulant monotonicity. Its separate supplement proves a full white-noise score limit while retaining the unresolved spin normalization and uniqueness obligations.
