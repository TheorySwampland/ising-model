# Clock-response handoff

Research date: 2026-10-08. The new finite results are retained canonically in [clock-response-comparison.md](../work/clock-response-comparison.md). This batch uses the established normalized clock comparison as an input and does not repeat its proof or the coefficient-one energy audit. It supplies connected response bounds beyond that two-energy estimate.

## Finite result

Let \(J\ge|\kappa|\) on a finite free zero-field graph, and let \(Q=-\operatorname{cum}(M_1,M_2,M_3,M_4)\) for four fixed nonnegative finite spin smearings.

* For a response bond \(e\) with \(J_e>0\),

    \[
    |D_eQ_\kappa|
    \le D_eQ_J+4G_J(e)Q_J
    \le2(\coth J_e+G_J(e))Q_J,
    \]

    while \(0\le D_eQ_J\le2(\coth J_e-G_J(e))Q_J\). The positive logarithmic derivative and associated source-connected current mean bound
    \(\mathbb E(n_{1,e}+n_{2,e})\le2J_e\coth J_e\) are sharp on a two-hub four-leaf tree. The current statement is a local multiplicity bound.

* For any fixed list of \(n\) extra response bonds, including repetitions, with positive reference couplings,

    \[
    |D_{e_1}\cdots D_{e_n}Q_\kappa|
    \le 2^nA_{n+1}Q_J\prod_{r=1}^n\coth J_{e_r},
    \qquad
    A_m=\sum_{k=1}^m S(m,k)(k-1)!.
    \]

    A sharper distinguished-block constant is proved in canonical equations (22)–(27). The same reasoning gives the higher connected energy estimate

    \[
    \begin{aligned}
    &|\operatorname{cum}_\kappa
    (E_{xy},E_{uv},E_{e_1},\ldots,E_{e_n})|\\
    &\quad\le2^nA_{n+1}
    \left(\prod_{r=1}^n\coth J_{e_r}\right)
    [G_J(x,u)G_J(y,v)+G_J(x,v)G_J(y,u)].
    \end{aligned}
    \]

    Thus fixed higher connected energy insertions preserve the original two-propagator spatial envelope. No global partition-ratio factor appears.

* Deletion and full sign flip of one positive bond obey the exact normalized decomposition in canonical equation (15). In particular,

    \[
    Q_J-Q_{J^{e,0}}
    \ge\frac{\operatorname{sech}^2J_e}{4}
    \sum_{\{ij,kl\}}
    \Delta_e^-C_{ij}\,\Delta_e^-C_{kl},
    \]

    where \(\Delta_e^-C_{ij}\) is the normalized two-leg sign-flip response. Successive deletion of a finite edge window gives a total response budget at most \(4\cosh^2\beta_c\,Q_J\) when \(J_e\le\beta_c\). Each response is evaluated in its current depleted background.

## Proof mechanism

The first derivative retains the normalized connected subtraction in the exact clock identity. A deleted-edge cavity law has source expectation
\((a+bt+ct^2)/(1+mt)^2\), with \(a,b,c\ge0\) and \(t=\tanh J_e\). Its degree gives the sharp logarithmic derivative bound, including the vacuum-normalization correction.

For higher derivatives, an insertion of an edge cosine times its Boltzmann weight has an exact nonnegative expansion in the three characters \(1,\cos q,\cos2q\). A coefficientwise replacement bounds every raw block containing the four-leg character by its uninserted positive expectation times explicit local constants. Products of cosine characters have nonnegative Haar integrals, so this is a legitimate character calculation. The ordinary cumulant partition formula then isolates its unique source-containing block. This does not presume positivity of arbitrary replica coordinate monomials.

For deletion, binary Ising reweighting makes every raw moment affine in a normalized coordinate \(r\), and \(Q\) exactly quadratic in \(r\). The already established signed fourth-cumulant comparison at the full-flip endpoint forces the positive response bound and the deletion decomposition.

## Review and scope

The retained source derivations are [the derivative note](clock-derivative-bound.md), [the all-order response note](clock-higher-response-bound.md), and [the deletion note](four-leg-bond-response.md). The derivative and deletion actual-file reviews pass in [the derivative review](clock-derivative-bound-review.md) and [the deletion review](four-leg-bond-response-review.md). The synthesis author independently reconstructed all three derivations, including the repeated-edge coefficient bound and distinguished-block count. The final canonical actual-file audit is retained in [the synthesis review](clock-response-comparison-review.md).

Fixed finite source and response sets pass to the canonical critical signed state by local convergence and bounded local tilts. At a homogeneous critical reference, the constants depend only on the fixed order and \(\beta_c\).

The extra insertion positions have no decay factor in the higher-order estimate. Therefore it gives no summation control over a growing insertion set and establishes neither a third derivative nor analyticity of infinite line pressure. The current multiplicity bound is not a spatial occupation bound. The sequential deletion budget gives no lower control on response survival after many deletions. No continuum non-Gaussianity or conformal conclusion is asserted.

No scan, test, navigation edit, or commit was performed in this research batch.
