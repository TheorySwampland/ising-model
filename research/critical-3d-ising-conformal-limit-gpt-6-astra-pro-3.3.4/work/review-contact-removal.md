# Independent review of pair contacts and regular covariance positivity

Date: 2026-10-07. Reviewed manuscript: [contact-removal.md](contact-removal.md), read in full after its sixth-batch draft was written. The reviewer reconstructed the source-event identity, the measure restriction and exact-stratum argument, the connected-function cancellation, the reflection semigroup, the gap-removal limit, and the polynomial isometry.

**Verdict.** The manuscript passes at its stated scope. Every singular contribution to an even Schwinger measure is a Gaussian pair contact. All connected distributions of order at least three are globally absolutely continuous and locally bounded on separated configurations. The regular two-point distribution \(k_P(z)\,dz\) is positive definite. Algebraic contact removal gives an isometric equivalence of the polynomial reflection spaces. None of these statements proves an ordinary law for the full regular hierarchy, an independent white-noise decomposition, strict critical non-Gaussianity, a critical exponent, or a full conformal limit.

No mathematical correction to the main manuscript was required. The detailed justifications below also make explicit two points that are compressed there: the entire-series bound uses one common positive Schwartz envelope, and the same translation-semigroup construction applies to the polynomial reflection space because its ordinary second moments are finite.

## 1. The finite current identity has the correct sources and event

The primary switching statement was opened directly in Aizenman–Duminil-Copin, [arXiv:1912.07973v4, §3.1–3.2, equations (3.6)–(3.7)](https://arxiv.org/html/1912.07973v4#S3), on the review date.

Write \(A=\{x_1,\ldots,x_n\}\) for distinct marks and
\(B=\{x_1,x_j\}\). Substituting the source sets \(A\setminus B\) and \(B\) in the finite switching formula gives
\[
 Z_{A\setminus B}Z_B
 =Z_AZ_\varnothing\,
     \mathbb P^{A,\varnothing}
       \{\mathbf n_1+\mathbf n_2\in\mathscr F_B\}.
 \tag{1.1}
\]
For the two-point set \(B\), the event \(\mathscr F_B\) is exactly connectivity between \(x_1\) and \(x_j\) in the union current. Division by \(Z_\varnothing^2\) gives the main manuscript's identity
\[
 G(x_1,x_j)S_{n-2}(\mathbf x_{\widehat{1j}})
 =S_n(\mathbf x)\,
       \mathbb P^{A,\varnothing}(x_1\leftrightarrow x_j).
 \tag{1.2}
\]
The probability belongs to the source allocation \(A,\varnothing\), not to a pair of independently chosen two-source currents.

Every connected component of the first current contains an even number of its sources. In particular the component of \(x_1\) contains another source; adding the sourceless current cannot destroy that connectivity. Thus the sum of the indicators in (1.2), over \(j=2,\ldots,n\), is at least one. Individual indicators are at most one. These two facts give, respectively, the upper and lower sides of
\[
 0\le S_n-G_{12}S_{n-2}^{\widehat{12}}
       \le\sum_{j=3}^nG_{1j}S_{n-2}^{\widehat{1j}}.
 \tag{1.3}
\]
For \(n=2\), the empty right sum and \(S_0=1\) give the correct equality.

The distinct-leaf construction legitimately extends (1.3) to repeated labels. The enlarged graph's original-spin marginal is unchanged after summing each leaf, and conditional on the parents each marked leaf has mean \(\tanh K\) times its parent. In fact every term of the labelled identity carries the common factor \((\tanh K)^n\), so one could divide it out at finite \(K>0\); the manuscript's \(K\to\infty\) passage is also valid. This retains labels and correctly handles repeated parents. The positive-coupling connected approximation resolves any zero denominator in the probabilistic notation. Fixed-spin correlation convergence passes the finite inequality to the chosen infinite critical free state before forming the field-scale measures.

No dimension-four estimate or infinite-volume current convergence is needed for this passage.

## 2. Restriction to a collision diagonal is made at the measure level

All products in (1.3) use disjoint sets of labelled coordinates. Their continuum versions are tensor products of positive Radon measures, so the previously established moment-measure convergence passes the inequality without an undefined multiplication of distributions.

For a term on the right of the limiting inequality, label 1 is paired with some \(j\ne2\). Expand the remaining moment measure using its Wick upper bound. Label 2 then belongs to a different covariance factor. Orient each such factor with its distinguished label as anchor:
\[
 dx_i\,[c\,\delta_0(dz_i)+k(z_i)\,dz_i],
 \qquad x_{\text{partner}}=x_i+z_i.
 \tag{2.1}
\]
The anchors for labels 1 and 2 have a product Lebesgue measure, independent of the displacement measures. Their equality therefore has zero measure, including when one or both displacement measures use their contact atom. This proves that the entire right side has zero mass on \(D_{12}=\{x_1=x_2\}\).

The positive difference on the left consequently has zero mass there, giving
\[
 \mathsf S_n|_{D_{12}}
       =c\,\delta_{12}\otimes
              \mathsf S_{n-2}^{\widehat{12}}.
 \tag{2.2}
\]
Here \(\delta_{12}\) includes the free three-dimensional diagonal anchor \(dx_1\). This is a restriction of already existing continuum measures. No claim about continuity of the lattice-diagonal indicator under weak convergence enters the proof.

The same anchor argument removes a triple collision: in every Wick pairing at least two of the three labels belong to distinct covariance factors, and their equality forces two diffuse anchors to coincide. Hence equality classes of size three or greater have zero mass. Disjoint pair collisions remain possible, and the manuscript correctly retains them.

## 3. Exact equality strata prevent double counting

Fix a partial pairing \(\pi\). Apply (2.2) successively to its disjoint pairs, always using the remaining labels for the residual measure. On the exact stratum where these are all the nontrivial equality classes, the residual measure is restricted to separated remaining coordinates, so it has density \(s_{|R_\pi|}\).

The product term
\[
 c^{|\pi|}\delta_\pi\otimes s_{|R_\pi|}
\]
charges no further equality, except on a null set. The diagonal anchors are mutually diffuse; they also cannot coincide with a coordinate of the residual Lebesgue density. A term indexed by a proper subpairing has a Lebesgue density in the variables of every omitted pair, and assigns zero mass to that additional pair equality. Terms indexed by a larger pairing are supported on strictly more singular exact strata. Thus the stated partial-pairing sum counts each admissible stratum exactly once.

As a finite-order algebraic check, order six contains:

- one completely regular term \(s_6\);
- 15 one-pair terms \(c\,\delta_{ij}s_4\);
- 45 two-pair terms \(c^2\,\delta_{ij}\delta_{kl}s_2\);
- 15 three-pair terms \(c^3\,\delta_{ij}\delta_{kl}\delta_{pq}\).

The coefficients follow by choosing disjoint labelled pairs and dividing by their ordering. They agree with the sixth-order coefficient of a Gaussian quadratic exponential times a regular generating series. In particular a point lying on two disjoint pair diagonals is not counted twice by the one-pair terms: those terms have regular residual densities, which give that second diagonal zero measure.

Every regular density is locally integrable because its Wick upper bound factors over disjoint covariance pairs. The covariance polynomial-mass bound gives a polynomial-mass bound for each finite product, hence for \(s_n\). This also verifies the tempered-distribution claim.

## 4. The cumulant calculation removes all contacts beyond order two

For any finite real Schwartz family, choose a nonnegative Schwartz envelope \(h\) dominating the absolute value of every test, up to one fixed constant if necessary. A compact complex coefficient set then has a common multiple of \(h\) as its envelope.

The regular covariance integral
\[
 V_k(h)=\iint h(x)k(y-x)h(y)\,dx\,dy
\]
is finite and nonnegative at this stage solely because \(h,k\ge0\) and the covariance is tempered with the established growth bound. Positive definiteness of \(k\), which is proved later, is unnecessary here. Wick domination gives
\[
 \left|\int s_{2m}\,f^{\otimes2m}\right|
       \le(2m-1)!!\,V_k(h)^m
\]
after absorbing the common coefficient bound into \(h\). Division by \((2m)!\) sums to an exponential in \(V_k(h)/2\). Thus the regular multivariate generating series is entire, with absolute convergence uniform on finite-dimensional complex compact sets. The full field generating series has the corresponding common moment bound.

The partial-pairing identity is exactly
\[
 Z_P(z)=
   \exp\!\left[\frac c2\sum_{i,j}
       z_i z_j\langle f_i,f_j\rangle_{L^2}\right]Z_0(z).
 \tag{4.1}
\]
Both functions equal one at the origin, so a logarithm exists in a neighborhood of zero. Subtracting the logarithms changes only the degree-two coefficients. The connected coefficients of every higher order are precisely the partition polynomial in the regular moment densities.

Each product in that polynomial uses disjoint label sets, so local integrability is preserved. On a compact separated configuration set, every within-block pair separation stays bounded away from zero and the regular Wick bounds are uniformly bounded. This proves local boundedness of the higher connected density there.

For one test, writing \(v=\|f\|_2^2\), the order-six coefficients read
\[
 m_2=r_2+cv,\quad
 m_4=r_4+6cv\,r_2+3c^2v^2,
\]
\[
 m_6=r_6+15cv\,r_4+45c^2v^2r_2+15c^3v^3.
\]
Substitution into \(m_6-15m_4m_2+30m_2^3\) gives
\(r_6-15r_4r_2+30r_2^3\), with every contact contribution canceled. This is consistent with the all-order logarithmic proof. It does not imply an alternating sign or any quadratic Gram positivity at higher order.

## 5. The linear reflection semigroup is valid on its quotient

The reviewer checked the semigroup construction without assuming either radial covariance or positive definiteness of the contact-subtracted kernel.

Let \(F\) be a finite linear combination of field smears in the strict positive half. Reflection positivity makes the form positive semidefinite; the ordinary field covariance makes \(\mathbb E|F|^2\) finite. For
\(a(t)=\|\tau_tF\|_\theta^2\), translation and reflection identities give
\[
 a(t)=(F,\tau_{2t}F)_\theta.
\]
Reflection Cauchy–Schwarz therefore yields
\(a(t)^2\le a(0)a(2t)\). Ordinary Cauchy–Schwarz and stationarity give
\(a(t)\le\mathbb E|F|^2\). Iterating proves contraction when \(a(0)>0\). If \(a(0)=0\), the first inequality gives \(a(t)=0\) directly. Thus forward translations descend to the null quotient, rather than merely acting on a chosen set of representatives.

They are symmetric and bounded; \(T_t=T_{t/2}^2\) makes them positive. Translation of a compact smooth test is continuous in Schwartz topology, and the covariance distribution makes this continuity hold in the ordinary \(L^2\) norm and hence in the smaller reflection norm. This proves strong continuity on the dense span and then on its completion. The resulting strongly continuous self-adjoint contraction semigroup has a nonnegative generator \(H\).

Transverse translations preserve the reflection form and admit inverses, hence are strongly continuous unitaries. Their commutation with the time semigroup and with each other follows first on the common dense smeared span and then by bounded extension. It supplies the joint spectral calculus for \(H,P_1,P_2\). This is a linear reflection-space construction; it makes no unsupported assertion about point-field multiplication.

## 6. Positive-gap point vectors and ordinary positive-definite kernels

For fixed \(\epsilon>0\), two mollifier vectors centered at \((\epsilon/2,0)\) have mutual reflection inner product tending to the same value \(k(\epsilon,0)\) as both mollifier radii shrink. Their squared difference is the sum of two diagonal terms minus the two mixed terms, so it tends to zero. All these cross configurations are separated; continuity of \(k\) there is sufficient.

The resulting vector \(v_\epsilon\) has finite squared norm \(k(\epsilon,0)\). Its ordinary field variance was never required to stay bounded as the mollifier shrinks. Boundedness of \(T_tU_y\) and the same covariance limit give
\[
 (v_\epsilon,T_tU_yv_\epsilon)=k(\epsilon+t,y).
 \tag{6.1}
\]
If this norm vanishes, the vector and every such coefficient vanish. Thus no hidden division by \(k(\epsilon,0)\) or exclusion of a white-noise tangent occurs.

The finite positive joint spectral measure of \(v_\epsilon\) yields
\[
 k(\epsilon+t,y)=\int e^{-tE+ip\cdot y}\,d\nu_\epsilon(E,p),
 \qquad t\ge0.
 \tag{6.2}
\]
For each \(E\ge0\), \(e^{-E|t|}\) is a positive-definite time kernel: it is the Fourier transform of the Cauchy probability density when \(E>0\), and of the point mass at zero when \(E=0\). Multiplication by the transverse character \(e^{ip\cdot y}\) preserves positive definiteness in the joint variables. A finite positive mixture therefore proves that
\[
 k_\epsilon(t,y)=k(\epsilon+|t|,y)
\]
is an ordinary positive-definite function on all of \(\mathbb R^3\).

This step uses the reflection-gap vector to construct its positive measure. It does not assume that the regular covariance already has a Fourier-positive measure.

## 7. Gap removal does not manufacture a plane contact

For \(0<\epsilon<\eta\), positivity gives
\[
 \int_{|t|<\eta,\ y\in B_R}k_\epsilon(t,y)\,dt\,dy
 =2\int_{\epsilon<u<\epsilon+\eta,\ y\in B_R}k(u,y)\,du\,dy
 \le2\int_{0<u<2\eta,\ y\in B_R}k(u,y)\,du\,dy.
 \tag{7.1}
\]
The final integral tends to zero by the actual \(L^1_{\mathrm{loc}}\) property of \(k\). This property is stronger than the rough near-origin pointwise estimate and cannot be replaced by integrating an \(r^{-3}\) bound. The manuscript uses the correct input.

Away from the plane, one-sided time shifts converge locally in \(L^1\). Near the plane, the triangle inequality and (7.1), together with the analogous bound for \(k\), make the \(L^1\) difference arbitrarily small. Consequently \(k_\epsilon\to k\) in \(L^1_{\mathrm{loc}}(\mathbb R^3)\), including the origin. A weak limit supported on \(t=0\) cannot remain.

For large \(|z|\), the established envelope is \(C/|z|\). Since
\[
 |(\epsilon+|t|,y)|\ge|(t,y)|,
\]
the same envelope controls \(k_\epsilon\) outside the unit ball, uniformly in \(\epsilon\). Schwartz tail integration and local \(L^1\) convergence prove convergence in \(\mathcal S'\).

Apply this convergence to the Schwartz autocorrelation of any complex test \(f\). The covariance quadratic form of \(k_\epsilon\) is nonnegative, so its limit is nonnegative. This proves positive definiteness of \(k(z)\,dz\) and hence the quadratic-form inequality
\[
 0\le c\|f\|_2^2\le\mathsf S_2(\overline f,f).
\]
The gap-removal proof is valid for every one of the actual tangent laws, independently of uniqueness, an exponent, or complete rotation invariance.

## 8. The polynomial isometry has exactly the claimed scope

The finite differential operator
\[
 \mathcal W_c=\exp[-(c/2)C_{ij}\partial_i\partial_j],
 \qquad C_{ij}=\langle f_i,f_j\rangle_{L^2},
\]
has the correct sign. Acting on a formal exponential multiplies it by the inverse Gaussian quadratic factor in (4.1), so coefficient extraction gives \(L_0(P)=L(\mathcal W_cP)\).

Strict positive-half tests and their reflected tests have zero cross \(L^2\) inner product. Thus the contact-contraction differential operator splits into the two separate halves:
\[
 \mathcal W_c((\Theta P)Q)
      =(\Theta\mathcal W_cP)(\mathcal W_cQ).
 \tag{8.1}
\]
The induced regular reflection form is therefore the pullback of a positive full reflection form. The operator is triangular with identity diagonal and has inverse obtained by changing its sign, so it maps polynomial spaces bijectively. Its isometric map descends through the null spaces and has dense surjective image after completion, yielding the asserted unitary equivalence.

For completeness, forward translations and transverse translations are also well defined on the full polynomial reflection space. A finite polynomial \(F\) has finite ordinary \(\mathbb E|F|^2\) by the previously proved moment bounds; the same iteration used in §5 gives contraction and null descent. Polynomial moment continuity under test translations gives strong continuity. Since \(\mathcal W_c\) commutes with the common translations, their representations are intertwined by the unitary.

The absence of cross contacts is specific to the reflected product. An ordinary product \(\overline P P\) with overlapping supports has such cross contractions, so (8.1) does not apply. The review therefore approves polynomial reflection positivity of \(L_0\), but does not infer ordinary positivity of \(L_0\) in all degrees or a probability-law deconvolution.

## 9. Provenance and accepted conclusion

The peer contact-reduction and polynomial-isometry argument in [axial-cone-tangent-rotation.md](https://github.com/TheorySwampland/ising-model/blob/3697dfc93bba9aa679522cf7c0ab0f71cb6f657c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/axial-cone-tangent-rotation.md), §4, was read at the pinned commit. The review uses only its stated provenance; it does not adopt its separate analytic-continuation or rotation claims as premises. The finite switching formula was checked against the primary source above, and the remaining arguments were reconstructed from the actual local inputs.

The approved increment is:

1. the full labelled Gaussian pair-contact formula for all even Schwinger measures;
2. global absolute continuity of every connected distribution of order at least three;
3. positive definiteness of the contact-subtracted two-point distribution;
4. the polynomial reflection-space isometry after finite algebraic normal ordering.

No finite-model numerical experiment or extra testing was needed for this proof review. A strict actual critical four-point amplitude and the original full fixed-power conformal limit remain unresolved.
