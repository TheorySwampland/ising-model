# Review of the two-source junction response

Research date: 2026-10-08. **PASS.** Independent actual-file review of [junction-two-source-response.md](junction-two-source-response.md), including all equations (1)–(21), the full parameter rectangle, and the quantitative \(C^2\) rate. The reviewer did not contribute to the source derivation. One notation collision was identified and corrected by the author before this verdict: the covariance-sum constant is now \(A=1+4K^2\zeta(2)\), with \(\zeta(2)\) explicitly defined, so the pressure increment \(\pi\) is not also used for the circle constant. The saved correction was read back. No mathematical correction remains.

The accepted relocation, pressure, signed energy, logarithmic third-response, and local clock-response results were read at their stated interfaces. No old proof, verifier, transfer construction, or numerical scan was rerun. The alternative finite-pinning route is not needed for the reviewed derivative proof.

## Source and boundary normalization

Both source blocks have \(N-1\) rows and exclude the anchor. The rectangle \([-2\beta,0]\times[0,2\beta]\) keeps their resulting couplings in \([-\beta,\beta]\), while row one remains at \(+\beta\). Equation (3) converts normalized pressure amplitude to raw coupling, so its first and second derivatives are the mean and unscaled row susceptibility in (4). There is no missing factor \(2\beta\).

Conditioning one endpoint spin of the anchor gives \(|\mu X_1|\le\tanh(6\beta)=\eta\) in every background used, hence variance at least \(v_*\) and both binary conditional denominators at least \(c_0\). The uniform bounds remain valid along the remote-source interpolations.

For a bounded source \(S=tR_N+uL_N\), Bayes' formula gives

\[
\frac{\nu_N(X_1=+1)}{\nu_N(X_1=-1)}
=\frac{1+b}{1-b}
\frac{\mu_J^+(e^S)}{\mu_J^-(e^S)}.
\]

Since the original log odds are \(2\beta\), this verifies (8) exactly.

For the sharp \((\ell,r)\) interface, the accepted relocation normalization is \(e^{-[P(r)-P(\ell)]}\). Its pressure sign agrees with removing the increment \(\delta X_1\) at row one. These are differences of the same raw homogeneous pressure; the finite-cylinder pressure ratios have this additive normalization, which their canonical limits retain. Solving

\[
\cosh\delta-\mu_{\ell,r}^{\rm sh}(X_1)\sinh\delta=e^{-\pi}
\]

and taking log odds gives

\[
\delta+
\log\frac{\sinh((\delta+\pi)/2)}
{\sinh((\delta-\pi)/2)}.
\]

Restoring the anchor from \(r\) to \(\beta\) adds \(2(\beta-r)\) to those log odds. Subtracting \(2\beta\) therefore leaves \(\delta-2r=-(t+u)\). This verifies the counterterm and every sign in (5).

The inequality \(|\pi|\le\eta|\delta|\) makes the hyperbolic-sine ratio positive for both signs of \(\delta\). At equal plateaus, the homogeneous anchor mean is \(P'(h)\), and the same one-bond correction gives (6). In (7), \(\bar a\) is a \(C^2\) secant average because \(P\in C^3\); \(|\bar a|\le\eta<1\) and real \(\operatorname{sinhc}\) is positive and smooth. The nonsingular formula therefore gives the claimed \(C^2\) regularity across the diagonal and admissible one-sided derivatives on the rectangle boundary.

## Finite-source error and reflection

The omitted right and left source rows have distances from the anchor at least \(N\). The two-propagator energy bound is \(2K^2/(n-1)^2\). Integrating finite exterior truncations gives the mean error in (10); local canonical stability then identifies the full exterior limit. Multiplication by the Lipschitz constant \(2/v_*\) for \(2\operatorname{artanh}\) gives precisely

\[
\frac{4K^2}{v_*}(|t|+|u|)\sum_{j\ge N}j^{-2}.
\]

The final bound by \(1/(N-1)\) is valid for \(N\ge2\). Every interpolated field remains admissible, and this argument uses no infinite exponential density.

The accepted conditional reflection maps the two finite source blocks to their negatives in the opposite order and exchanges the two bond conditions. It therefore gives (11) before any limit. The line \(u=-t\) is fixed by this parameter involution, so its response vanishes exactly. The pressure expression has the same symmetry, including where that line crosses equal plateaus.

## Conditional derivative and absolute convergence

The binary conditioning identity gives

\[
\Delta_\nu(i,j)
=\frac2v\kappa_\nu(X_1,X_i,X_j)
+\frac{4m}{v^2}C_iC_j,
\]

with the positive sign and coefficient in (12). The energy bound yields

\[
\sum_i|C_i|\le1+4K^2\zeta(2)=A,
\qquad
\sum_{|i-1|>R}|C_i|\le\frac{4K^2}{R}.
\]

The product contribution outside the row square is bounded by twice the total vector norm times its tail, namely \(8AK^2/R\). Multiplying by \(4\eta/v_*^2\) gives the displayed \(32\eta AK^2/(v_*^2R)\). The other term of \(\mathcal D(R)\) is exactly the accepted logarithmic third-response tail multiplied by \(2/v_*\). Thus both the total absolute sum and (13) have the correct constants.

Finite-source differentiation of each conditional log partition function gives its own conditional means and covariances. Subtracting the two versions gives (14) in the actual law \(\nu_N\), with no homogeneous-law replacement. The first derivative summand is \(2C_i/v\), so its half-line tails are uniform and summable.

For fixed finitely many indices, convergence of the critically dominated coupling fields, canonical local stability, and the positive conditioning probabilities give convergence of the required conditional moments. The convergence is uniform over the compact rectangle: otherwise a bad parameter sequence would have a convergent subsequence whose local fields and conditional moments converge to the same limiting source background. The uniform first-derivative tails and (13) then pass both derivative sums to their infinite quadrants. The same finite-square approximation proves continuity of the limits. Integrating the finite-source derivative identities identifies them as the derivatives of the already established boundary limit. This proves (15), including the actual absolute quadrant interpretation and boundary derivatives.

## Quantitative local response

The local clock input bounds a cumulant with two chosen probes and \(n\) extra response edges by \(2^nA_{n+1}c^n\) times the two-propagator envelope. For \(n=0,1,2\), the factors are respectively \(1,4c,24c^2\). Reference couplings of the extra edges are \(\beta>0\), even when their actual couplings vanish or are negative; repeated edges are expressly allowed by that input.

In the covariance of a product with a remote energy, distinguish the cumulant block containing that remote energy. Summing the partitions of the remaining labels gives exactly the source's moment–cumulant expansion, including repeated labels. For three local labels, there are three singleton subsets, three doubletons, and one triple. For each nonempty subset, choose one local edge as the other probe; its distance from the remote probe is at least \(d\). This proves

\[
D_*=2K^2(3+12c+24c^2)
\]

and (17), without a fourth-cumulant row sum.

For local indices within radius \(R\) of the anchor, each omitted row is at distance at least its anchor distance minus \(R\). The exterior interpolation therefore starts its inverse-square sum at \(N-R\), giving (18) and its denominator \(N-R-1\). The condition \(R\le N-2\) makes that denominator positive. The interpolation and its limiting passage are in the current admissible background throughout.

For a conditional raw moment, write \(f=(M+\epsilon M_1)/(1+\epsilon m)\). If each required raw moment changes by at most \(\varepsilon\), the numerator changes by at most \(2\varepsilon\), the denominator by at most \(\varepsilon\), and both conditional moments have absolute value at most one. Subtracting the two ratios therefore gives \(|f-f'|\le3\varepsilon/c_0\). A conditional covariance has one second moment and a product of two means, giving \(9\varepsilon/c_0\); subtracting the two conditional covariances gives \(18\varepsilon/c_0\).

Every local right or left block has at most \(R\) indices, so a local quadrant contains at most \(R^2\) pairs. Each of the two exterior errors is bounded by \(\mathcal D(R)\). These observations verify the complete Hessian error (19), including its factor two, pair count, and denominator.

Choosing \(R=\lfloor[N(1+\log N)]^{2/5}\rfloor\) is admissible for all sufficiently large \(N\). Both \(R^{-1/2}(1+\log R)\) and \(R^2/N\) are then of order \(N^{-1/5}(1+\log N)^{4/5}\), and the remaining \(R^{-1}\) term is smaller. At the origin, the finite and infinite source backgrounds coincide, so the initial gradient error is only the omitted conditional-mean tail with coefficient \(4K^2/v_0\). Integrating the uniform Hessian error along the rectangle's line segments controls the gradients everywhere. Equation (10) controls the function values. Uniform absolute derivative bounds absorb the finitely many remaining small \(N\). This proves (20) with precisely the stated exponent and logarithmic factor.

## Endpoint contraction and scope

At the original corner, \(\delta=2\beta\), \(\pi=0\), \(P'(\beta)=a\), \(P'(-\beta)=-a\), and \(P''(\pm\beta)=\chi\). For the logarithmic hyperbolic-sine ratio, its \(\pi\)-derivative there is \(\coth\beta=1/b\), its mixed \(\delta,\pi\) derivative is \(-\tfrac12\operatorname{csch}^2\beta\), and its pure \(\delta\) and pure second \(\pi\) derivatives vanish. The chain rule yields the two first derivatives, zero mixed derivative, and opposite same-side second derivatives in (21), using \(\operatorname{csch}^2\beta=v_0/b^2\).

These are whole-quadrant sums of the actual conditional covariance difference. They do not select a fixed lag or produce a longitudinal moment. The source correctly distinguishes the nonlinear boundary formula and its quantitative finite-source convergence from the still missing half-diagonal sign, axial little-o estimate, and native second inverse-gap moment.

All equations (1)–(21) pass the independent review of the corrected actual file. Only this review was written; no source, navigation file, canonical theorem, or peer proof was edited by the reviewer.

## Canonical promotion review

**PASS.** The complete saved [canonical theorem](../work/junction-two-source-response.md), equations (1)–(14), and its continuation paragraph in [junction-conditional-response.md](../work/junction-conditional-response.md#scope-and-review) were read after promotion. The canonical author confirmed that the inspected file was stable. The compact consolidation preserves every reviewed mathematical statement and its domain, without adding a claim.

The canonical text retains the integer source length, raw inward parameter rectangle, fixed row-one coupling, homogeneous pressure normalization, unequal-pressure sign, and local anchor counterterm. Its nonsingular expression still covers equal and reversed plateaus with admissible one-sided boundary derivatives. The finite-source normalization and inverse-length error retain the exact source distances and constants.

The derivative passage retains the Bernoulli covariance decomposition, corrected \(A=1+4K^2\zeta(2)\), uniform absolute tail, actual conditional quadrant sums, local canonical convergence, and integrated identification of derivatives. The quantitative argument retains the moment–cumulant expansion, repeated-label scope, clock factors \(1,4c,24c^2\), conditional-moment constants, \(R^2\) pair count, cutoff restriction, and optimization giving \(N^{-1/5}(1+\log N)^{4/5}\). The endpoint gradient and Hessian agree with the reviewed source. No proof ingredient needed for the rate was lost in compression.

The new continuation pointer states the fixed anchor, complete plateau domain, \(C^2\) approximation rate, and absolutely convergent whole-quadrant Hessian at their proved scope. Both it and the canonical theorem explicitly retain the fixed-lag and native-tail limitation. The parent's final wording clarification, that the anchor correction adds to the “log odds,” was also read in the saved canonical file; no formula changed. No correction remains. This promotion check adds no mathematics and reruns no prior proof, verifier, or numerical scan; only the present review section was appended.
