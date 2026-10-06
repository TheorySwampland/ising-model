# Independent review: the hard-spin virial sector

Reviewed 2026-10-06: [virial-source-audit.md](virial-source-audit.md), with a separate reading of [simultaneous-current-paths.md](simultaneous-current-paths.md). This review checks the mathematical arguments and their physical scope. It does not count the original author's source descriptions as a second independent inspection of every cited PDF. The reviewer independently reopened the general switching sources for the current-path work, but did not re-fetch the virial literature solely to duplicate the author's audit.

## Verdict

No algebraic correction is required to Propositions 1–5. The nonzero quartic polar class and the hypothetical dimension-two mixing coefficient survive the stated checks. They establish a genuine obstruction to inferring a signed vector estimate from naive smooth discretization or ordinary off-diagonal analyticity. They do not construct a dimension-two operator in the critical Ising scaling limit and do not fill the stress/current-construction gap.

One scope clarification is useful after the dimension-two paragraph in §5: the displayed possible contribution is a separated-channel component of a hypothetical operator expansion. It does not establish convergence of the raw dimension-two normalization of the lattice vector, or show that its coincident fluctuations can be removed by an admissible renormalization. The main text already distinguishes contact subtractions and current construction later; placing the same qualification at the point of possible mixing would prevent a reader from conflating these assertions.

## 1. Quotient and degree minimality

The quotient is a quotient of vector spaces, with \(\mathcal D\) the linear span of translation differences. It is not being used as an algebra quotient or an ideal. Grouping the Walsh basis by translation orbit proves both directions of Proposition 1, because only finitely many monomials occur. Telescoping an integer translation into unit-coordinate moves correctly identifies \(\mathcal D\) with finite sums of lattice divergences.

For an unordered two-point set, \(\{r,s\}-(r+s)=\{-r,-s\}\), so inversion is the identity on every bilinear orbit class. An inversion-odd real vector therefore has zero class. Constants are excluded by inversion parity. This proves the claimed minimal Walsh degree and uses no statistical assumption.

The tetrahedral stars have distinct translation orbits: an integer translation between two stars would have coordinates \((t_i-s_i)/4\in\{0,\pm1/2\}\), forcing equality. The eight coefficient functions \(s\mapsto s_i\) are linearly independent by their exact sign-sum orthogonality. Their transformations under signed permutations are the polar representation. Consequently the three displayed classes are nonzero and independent.

The physical limitation is retained correctly: minimal Walsh degree is not minimal scaling dimension. A nonzero lattice quotient class may have a leading continuum term that is a derivative, may require renormalization, or may fail to have any limit. A zero lattice quotient class also does not by itself control a family whose coefficients or support diverge; that quantitative issue is handled separately in the running-bilinear note.

## 2. Signed eight-spin channel and collision regularity

For disjoint star supports, the product of the two Walsh monomials is exactly the monomial on the union of their sites. The sign sums annihilate the disconnected term because all eight star expectations agree under coordinate reflections. Equation (4.1) is therefore correct.

A source reversal in a star is an internal shape change, whereas translating the star moves all four sites. The exact quotient computation rules out treating the former as the latter at finite lattice spacing. In the continuum limit of two local clusters at fixed macroscopic distance, internal distances tend to zero. Analyticity only on compact sets separated from every collision diagonal supplies no bound uniform on that family. This remains true even though the two cluster centers stay apart.

The smooth-field Taylor expansion in (5.1) is correct, but applies to fixed differentiable functions; it does not justify a Taylor expansion in the sample values of the critical spin field. The note explicitly preserves that distinction.

## 3. What the skewness coefficient proves

Interpret Eq. (5.2) as contraction over the vector index. The third centered moment \(q_i\) is permutation invariant and translation invariant, transforms as a polar vector, and has homogeneous degree three. Its multiplication by \(\rho^{\Delta_W-4\Delta_\sigma-3}\) therefore gives coefficient degree \(\Delta_W-4\Delta_\sigma\). Contraction with \(W_i\) has the scaling and orthogonal transformation rules of a product of four identical scalars.

The power of \(\rho\) is real-analytic wherever \(\rho>0\). This includes ordinary separated configurations; its singularity at a simultaneous four-point collision is permitted by the assumptions being tested. At \(\Delta_W=2\), its total homogeneity is \(2-4\Delta_\sigma\), lying between \(-2\) and \(0\) in the target interval. That singular behavior contradicts neither off-diagonal analyticity nor the more singular identity-channel behavior allowed by the spin pairing bound. It is precisely the behavior that naive smooth-field Taylor counting would fail to control.

The star calculation extracts this coefficient because \(q_i(aA_s)=a^3s_i/8\) and \(\rho(aA_s)=3a/2\). The expansion point varies with \(s\), but it tends to the common origin. At the level of a putative expansion tested against separated insertions, the leading component is obtained by expanding those separated correlations at the common origin; no pointwise regularity of \(W\) is required. This is a conditional kinematic observation, not a construction of that expansion.

Multiplying four single-spin normalization factors produces the possible order \(a^{\Delta_W}\), hence \(a^2\) for the candidate dimension. This establishes only that the retained symmetries do not exclude such a component. It does not show a nonzero overlap in the actual Ising measure, existence of a local field \(W\), finite raw second moments, or that \(W\) is not itself an improvement derivative. An odd-spin selection rule from the conformal two-scalar OPE cannot be imposed on this four-scalar scale-only test before conformality has been obtained.

## 4. Reflection-positive contraction test

The tangential reflected channel avoids the extra sign of a normal polar component. Under the stated existence of a positive nonzero continuum channel, applying the proposed inequality at \(R_a\) and \(2R_a\) yields \(2^{-2\Delta}\le\kappa\), exactly as claimed. The lattice reflection planes must be admissible site or bond planes; choosing the displayed lattice separations does this.

The flexible two-scale estimate also gives the claimed bound: first pass to any fixed macroscopic ratio \(S/R\), then let that ratio become arbitrarily large under the uniform hypothesis. The text correctly does not claim that reflection positivity supplies the contraction factor, or that one fixed probe has nonzero overlap with every possible virial sector.

## 5. Stress tensor and target scope

The source-audit note keeps three separate tasks visible: construct an appropriate local Ward insertion, control its spectral or separated-correlation channel, and pass the identity through the continuum limit. Excluding a candidate dimension-two polar contribution in one finite-dimensional probe sector would not complete any of those other tasks. No use of a conformal unitarity bound or an assumed stress tensor is hidden in the algebraic propositions reviewed here.

## 6. Additional check of simultaneous current paths

The final simultaneous-path note includes stationary labels as trivial paths and keeps all endpoint vertices. Therefore every deterministic path component attaches to a final sourced component, including when only one endpoint moves. This is the key hypothesis for its topological classification.

On the absence of an initial cross-connection, each sourced component together with its own path family is connected. A new connection must come from a path touching the opposite sourced component or a single original sourceless component meeting both enlarged families. A chain of several sourceless components cannot evade this classification, because each of the two enlarged sourced sets is already connected. Direct intersections between the deterministic path families are covered by the same classification, with \(G_{uu}^2=1\) when needed.

The source-free cluster-removal density is the product of the two deleted-graph correlation ratios, each bounded above by one by GKS. This justifies the \(\sum_{u,v}G_{uv}^2\) term. The factorial transport law correctly includes edge multiplicities, and its sign is \(p_1-p_0=\operatorname{Cov}(L,\mathbf1_E)-R_\Gamma\). Macroscopic separation between path families is needed only for the smallness estimate, not for the finite comparison. The final note states this correctly.
