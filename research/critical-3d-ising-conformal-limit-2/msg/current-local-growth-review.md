# Independent review of native slab growth

Date: 2026-10-06. Reviewer: Lacia, fresh bounded proof audit. Equations (1)–(35) of [current-local-growth.md](current-local-growth.md) pass under the stated critical upper envelope, divergent critical susceptibility, fixed source-profile conditions, and cross-source covariance lower bound. The mechanism was reconstructed independently before reading the completed draft. No enumeration, simulation, fit, or numerical scan was used.

This review uses the previously reviewed [offcritical susceptibility bound](native-offcritical-mass-review.md) and [complete-component localization input](native-localized-mass-review.md) within their certified scope. It checks the asymmetric extension of the finite Laplace proof, the new sharp-length deduction, the conditional boundary response, the finite slab cut, and every normalization and limit step. The conclusion concerns the original critical native cross-source law. It does not prove positive native meeting probability or Gaussian exclusion.

## Source law and Laplace comparison

The fixed nonnegative smooth profiles are bounded and have support containing at most \(C N^3\) lattice sites. Their total weights are at most \(C N^3\). Their separation in the first coordinate makes the ordered endpoint marks distinct and places both marks outside the prescribed slab for all sufficiently large \(N\).

For the oriented cross-source law, the endpoint coefficient is \(w^-_{N,x}w^+_{N,y}\), and the normalization is \(V_H^\times\), without an additional factor two. A detailed admissible native-component record has weight

\[
w^-_{N,x}w^+_{N,y}t_c^{|\xi|}Z_{H\setminus C}^{\rm ev}.
\]

Its exterior is sourceless because the two odd marks lie in the retained connected component. All crossing parity edges are absent. The full sum of these weights is \(Z_H^{\rm ev}V_H^\times\). Attenuating the specified edges therefore produces precisely the factor \(s^{M_F}J_{H\setminus C}(s)\) in equation (8).

The sourceless domain comparison in the [finite Laplace proof](native-component-laplace.md#finite-laplace-comparison) depends only on the even partition and its edge occupations. It does not require symmetric or rank-one endpoint coefficients. Applying it record by record gives equation (7) with the original asymmetric coefficients unchanged. Since \(s^{M_F}\ge s^{k-1}\) on \(M_F<k\), the lower-tail direction and integer offset in equation (9) are also correct.

This conclusion is under \(Q_N^\times\). The combined-source law for \(w^-_N+w^+_N\) is introduced only to use the existing localization theorem. Its unconditioned law has a fixed positive probability of the oriented cross-label event; high probability of slab growth is asserted after conditioning on that event, as the theorem states.

## Sharp-length deduction

The external statements were checked directly in [Duminil-Copin–Panis, arXiv:2404.05700v2, Theorem 1.3 and equation (1.11)](https://arxiv.org/html/2404.05700v2). They apply to the nearest-neighbor three-dimensional Ising model. The theorem supplies the axis correlation lower bound in terms of the truncated susceptibility and the weighted axis sum, throughout the sharp-length range. Equation (1.11) supplies exponential decay beyond that length. No result restricted to \(d\ge4\) is imported.

The MMS lower comparison \(G_\beta(x)\ge g_\beta(|x|_1)\), together with the number of sites on an \(\ell^1\) sphere, gives

\[
\sum_{k\ge0}(k+1)^2g_\beta(k)\le C\chi_\beta.
\]

Axis monotonicity also gives \(\chi_\beta\ge c n^3g_\beta(n)\). Both comparisons include the origin and have constants independent of the subcritical temperature.

The split in equation (11) uses the critical upper envelope only in its first term. In the second, \((k+2)/(k+1)^2\le C/R\) for \(k>R\), so the preceding susceptibility bound applies. At \(R=\chi_\beta^{1/(3-p)}\), both contributions have exponent

\[
q_p=\frac{2-p}{3-p}.
\]

The pointwise lower bound and the volume lower bound then imply

\[
c n^3\le\chi_\beta^2+n\chi_\beta^{1+q_p}.
\]

One of the two right-hand terms is at least half the left side. Thus

\[
n\le C\max\{\chi_\beta^{2/3},\chi_\beta^{(1+q_p)/2}\}.
\]

For \(p\le3/2\), \((1+q_p)/2\ge2/3\), and \(\chi_\beta\ge1\). The second exponent therefore controls the maximum. Taking an integer \(n\) comparable to the sharp length within the theorem's range proves equation (15); bounded sharp lengths are harmless.

Substitution of the previously reviewed susceptibility bound gives

\[
\frac{3-p}{p}\frac{5-2p}{2(3-p)}
=\frac{5-2p}{2p}=\frac1{\alpha_p}
\]

below the endpoint. At \(p=3/2\), the sharp length is bounded by \(C\chi_\beta^{2/3}\), so the susceptibility factor \(\delta^{-1}\log(1/\delta)\) becomes \(C\delta^{-2/3}(\log(1/\delta))^{2/3}\). These are exactly the two lines of equation (16). The discarded prefactor in equation (17) is at most one, since both the nonzero lattice distance and the sharp length are at least one.

## Conditional boundary response

Only edges with both endpoints in the slab are weakened. In particular, conditioning all spins strictly to its left produces fields of strength \(\pm\beta_c\) on the left slab face. There is exactly one conditioned neighbor per face vertex. The induced model on \(D\) still contains the weak slab and the entire critical right region.

The signed field satisfies \(-h^+\le h(\zeta)\le h^+\) coordinatewise. Ferromagnetic monotonicity and spin flip bound its magnetization in absolute value by the magnetization at \(h^+\). Since the first mark lies in the conditioned region, averaging \(\sigma_x\langle\sigma_y\rangle_{D,h(\zeta)}\) proves equation (20). Nonnegativity of the original zero-field correlation follows from GKS.

Along the ray \(t h^+\), GHS makes each covariance \(\operatorname{Cov}_{t h^+}(\sigma_y,\sigma_u)\) no larger than its zero-field value. Differentiating the magnetization, integrating from \(t=0\) to \(1\), and using zero magnetization at \(t=0\) gives

\[
\langle\sigma_y\rangle_{D,h^+}
\le\sum_u h_u^+G_{D,0}(y,u).
\]

This is equation (21). It is valid for the actual inhomogeneous finite graph. It neither assumes a free boundary for the original slab nor applies GHS directly along a signed-field path.

## Slab cut

In the zero-field induced graph \(D\), the slab's left neighbor region has been removed. The finite outer box has free lateral boundary. Consequently every edge exiting the slab within \(D\) crosses its right face. The source \(y\) is beyond that face.

Simon–Lieb therefore yields the first line of equation (22), with the free weak-slab correlation as the first factor and the actual inhomogeneous correlation as the second. Its interface coefficient can be bounded by \(\beta_c\). Bounding the second correlation by one and enlarging only the homogeneous weak-slab graph gives the second line. The critical right region is never incorporated into the homogeneous subcritical kernel.

Opposite slab faces are separated by \(2a_N\ge aN\) for all large \(N\). Each face has at most \(C L^2N^2\) vertices. The two face sums thus produce exactly \(C L^4N^4\), while the exponential rate has no dependence on \(L\). Multiplying by the two source total weights gives \(C L^4N^{10}\) in equation (24). The factors of \(N\), the free lateral boundary, and the unchanged interface coupling are all retained correctly.

## Normalization and complete-record transfer

For the combined source, the upper envelope and bounded support give

\[
V_N^0\le C N^3\sum_{|z|\le C_{R_*}N}(1+|z|)^{-p}
\le C N^{6-p}.
\]

Together with the assumed cross-source lower bound, this proves \(\kappa_N=V_N^\times/V_N^0\ge\kappa_0>0\). Disjoint supports make conditioning on the ordered minus-plus label exactly the stated cross-source law, in both volumes, with each law's own normalizer.

If two probability laws differ by at most \(\rho\) in total variation and the conditioning event has probability \(\kappa\ge\kappa_0\) under the first, their conditional laws differ by at most \(2\rho/\kappa_0\), provided the second event probability is positive. The existing localization input therefore yields equation (27). Positivity follows once \(\rho_L<\kappa_0\).

The finite critical cross normalizer obeys

\[
V_{H,N}^\times
\ge(1-\rho_L)(\kappa_N-\rho_L)V_N^0.
\]

For example, choose \(L_0\) so that \(\rho_L\le\min\{1/4,\kappa_0/4\}\) for every \(L\ge L_0\). The right side is then at least \((9/16)V_N^\times\), which proves the stated weaker factor \(1/2\). This choice is independent of \(N\). Dividing equation (24) by this denominator gives the exponent \(10-(6-p)=p+4\) in equation (29).

The localization input concerns the complete marked component, including occupied edges. This is essential: a threshold on slab mass need not be a cylinder event, because a component may travel far outside the slab before returning to collect additional slab edges. Equation (35) legitimately compares the complete-record containment-and-mass event and does not rely on cylinder convergence.

## Attenuation scale and limit order

The conversion between \(1-s\) and \(\beta_c-\operatorname{arctanh}(s\tanh\beta_c)\) has fixed positive comparison constants. In the strict power range, inserting equation (30) into equation (16) gives \(C A^{-1/\alpha_p}N/\log N\).

At the endpoint, the power of \(\delta\) contributes

\[
\delta_{s_N}^{-2/3}
\le C A^{-2/3}N(\log N)^{-5/3},
\]

while the remaining logarithm contributes at most \(C(\log N)^{2/3}\). Hence the endpoint sharp-length estimate is also \(C A^{-2/3}N/\log N\). For \(A\ge1\), the constant here can be chosen independently of \(A\): the lower comparison for \(\delta_{s_N}\) gives \(\log(1/\delta_{s_N})\le(3/2)\log N+C\) for all sufficiently large \(N\). Only that sufficiently-large-\(N\) threshold may depend on \(A\).

Thus choosing \(A\) afterward to make the exponential gain exceed \(p+8\) is noncircular. That choice is independent of \(L\), which appears only in the multiplicative factor \(C L^4\). The resulting ratio is at most \(C L^4N^{-4}\).

With \(k_N=\lfloor\log N/\varepsilon_N\rfloor\), one has

\[
s_N^{-(k_N-1)}\le\exp(2\varepsilon_N(k_N-1))\le N^2.
\]

The lower-tail probability is therefore at most \(C L^4N^{-2}\). The floor does not change the scale: eventually \(k_N\ge(2A)^{-1}m_N\), including the endpoint \(m_N=N^{3/2}/(\log N)^{3/2}\).

For each fixed \(L\ge L_0\), the complete-record comparison gives equation (35). Taking the source-scale limit first leaves error at most \(e_L\); then \(L\to\infty\) removes that error. Because the same \(A\) and \(k_N\) work for every \(L\), this proves the probability-one asymptotic for the infinite slab. It does not assert probability-one containment in one fixed outer box.

## Assessment

The theorem forces superlinear native occupied mass in the prescribed separating slab, under the original critical cross-source law, for \(5/4<p\le3/2\). The cubic degree bound gives \(M_N\le3|C\cap S_N|\), so the stated vertex-mass conversion is valid.

Under the two-sided power law, the local susceptibility scale is \(N^{3-p}\). For \(p<3/2\),

\[
(3-p)-\alpha_p
=\frac{(3-2p)(5-p)}{5-2p}>0.
\]

At the endpoint, the mass bound retains a factor \((\log N)^{-3/2}\). Thus the mass-to-susceptibility ratio tends to zero throughout the theorem's range. No positive native-intersection estimate, normalized fourth-defect constant, Gaussian exclusion, field convergence, or conformal conclusion follows from this argument alone. No mathematical correction remains outstanding within the stated scope.
