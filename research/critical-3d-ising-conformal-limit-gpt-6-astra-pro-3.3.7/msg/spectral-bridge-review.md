# Independent review of the spectral bridge

**Unit:** Ising 3.3.7, batch 004.  
**Author:** spectral_bridge. **Reviewer:** root. **Date:** 2026-10-08 UTC.  
**Verdict:** **PASS** for SB1–SB32 in the final manuscript. This records an independent reconstruction of the mathematics and a complete reading of the exact checker and its saved result. The successful finite enumeration was not run a second time.

## Reviewed artifact

| Artifact | SHA-256 |
| --- | --- |
| [spectral-bridge.md](../work/spectral-bridge.md) | `0d51e0840a2b375721a81fcff0f59af7ea9b07c09f22fa4bd37e721f6ba02b5b` |
| [spectral_bridge.py](../check/spectral_bridge.py) | `29390c906a16be95518cb7d4d63da66a4c0d40fef48f3e13719a9110e6374de0` |
| [spectral_bridge.json](../check/spectral_bridge.json) | `1c447e55552f8681ba816a5186ada0bfc83b207c3c37fe6fec5709c42bf02089` |

The full manuscript, checker and saved output were read before this record was written. The final manuscript adds the SB30 orthogonality explanation described below; the reviewer checked that exact final change and hash. The adopted infinite critical state, closed heat-bath form and fixed-source constructions are the already reviewed own-unit inputs. No new result from another unit is adopted here.

## 1. Local force and strict bulk coefficient

Conditioning at a single site gives the identity involving `v_x delta_x G`, with the half-difference convention for `delta_x`. Applying it first to a spin and then to a local force proves the diagonal, nearest-neighbor and disjoint force-covariance formulas. For nearest neighbors, differentiating the conditional mean gives the minus sign; translation and cubic symmetry give one positive number `q`. Expanding the gradient sum counts each undirected edge once, and its two diagonal contributions reproduce `nu−6q` without an extra factor two.

The strict inequality uses the full six-neighbor cubic lattice. Conditioning on odd sites leaves even spins independent with conditional variance at least `sech²(6 beta_c)`. The conditional mean at an odd center is an odd function of its six even neighbors, so its multilinear expansion has degrees one, three and five and no degree-six term. Consequently biased centering leaves its degree-five coefficient unchanged. Directly summing the six-spin values gives the displayed expression for `c_5`; substitution of the rational formulas for `tanh(4 beta)` and `tanh(6 beta)` gives the strictly positive rational expression in `tanh(2 beta)`.

Distinct cubic centers on the same parity share at most two neighbors. A five-neighbor monomial therefore belongs to exactly one center. Under the conditional product measure these centered monomials are orthogonal, including monomials whose supports overlap. Bessel's inequality retains six terms per odd center, each with squared norm at least the fifth power of the single-site variance lower bound. Repeating for the other parity and averaging the two valid inequalities gives the factor three in `k_*`. Applying the exact force formula to large box indicators then gives `nu−6q≥k_*`, since their gradient-to-volume ratio tends to zero. This argument would not be valid on a free finite cube of degree three; the manuscript does not make that claim.

The estimate for the third spectral moment follows from the conditional Dirichlet form of the local force. Every derivative of a neighbor's conditional mean is bounded by `tanh beta_c`, and the cubic adjacency operator has norm at most six. This gives the stated constant `(1+6 tanh beta_c)²`. It is not an assertion that the full infinite-volume generator is bounded.

For a fixed real `ell¹` source, both the spin sum and the sum of local forces converge uniformly under truncation. Closedness of the generator supplies its domain, and the derivative estimate makes the forces Cauchy in the form norm. This justifies membership in `D(H^(3/2))` and the first three spectral moment identities without exchanging source scale with finite volume or applying an inverse generator.

## 2. Energy-weighted spectrum and failure of strong eigenfunction closure

For the variance-one Gaussian source, the Gaussian difference estimate gives a gradient energy of order `N^(−2)` relative to the coefficient square sum. The inherited susceptibility divergence makes that square sum tend to zero. The mean of the energy-weighted spectral measure is bounded below by `k_*/nu`, and its second moment above by `C_3/nu`. Paley–Zygmund at half the lower mean and a second-moment upper-tail bound give the stated compact interval and mass constants. The reviewer checked the constants `omega_0`, `p_0` and `R_0` and the conversions between energy-weighted mass and ordinary source spectral mass.

The interval carries ordinary source mass of order `d_N`, while its contribution to the squared norm of `H Y_N/d_N` is of order `1/d_N`. For the difference from `Y_N`, the condition `d_N≤omega_0/2` gives the additional factor one quarter used in the lower bound. These are different measures and different observables; their distinction is preserved in the manuscript.

The minimization over a deterministic scalar rate is exact: writing `m_2=||H Y_N||²`, the relative error is `m_2/lambda²−2d_N/lambda+1`, whose minimum occurs at `lambda=m_2/d_N` and equals `1−d_N²/m_2`. The lower bound on `m_2` forces that minimum to one. This rules out the specified strong relative eigenfunction approximation for the unfiltered source. It does not establish a non-Gaussian static law and does not rule out a corrected observable, a weaker process limit or a different limiting generator.

## 3. Carré du champ and the scalar projection

The actual carré du champ is the configuration function `sum a_x²(1−sigma_x m_x)`. It is not replaced by its different conditional average `sum a_x² v_x`. Its expectation equals `d_N`.

Tail triviality gives the required decay of covariances of two translates of a bounded local observable: condition one observable on the exterior of an increasing box and use reverse martingale convergence. For the Gaussian square-coefficient weights, the mass of pairs at any fixed bounded separation tends to zero. Splitting the covariance sum into bounded and large separations proves the stated `L²` self-averaging, without a rate. No quantitative mixing assumption was hidden in this step.

Conditional integration in a spin coordinate produces the uniform chord average of the derivative. The carré-du-champ expression instead produces the endpoint trapezoid average. The elementary trapezoid error is bounded by one third of the squared half-chord length times the supremum of the third derivative. This verifies the sign-independent error estimate, including its coefficient `r_N/3`. At each fixed scale the source is bounded; the fixed-source truncation therefore justifies the formula before the scale limit.

For the cubic function the jump correction is exact. The reviewer expanded both the chord integral and the endpoint derivative average, confirming the negative term `−2 nu sum a_x^4` and hence the sign of `−2r_N` in the Hermite pairing. The covariance remainder is bounded by `3 sqrt(2) gamma_N`, using the positive-source fourth-moment bound.

The original explanation of the constant `sqrt(15)` in SB30 was terse. The reviewer requested its justification. The author correctly observed that `E[(B_N−Y_N)Y_N]=0`, so the linear Hermite term drops out before Cauchy–Schwarz; the tested polynomial can be taken to be `Y_N³`, whose norm is at most `sqrt(15)`. The final manuscript now states this explicitly. This was an explanatory clarification, not a changed inequality or a mathematical error.

The conditional expectation onto the scalar source has exactly the same pairing with a function of that source. Therefore the conditional-projection bound follows. Divergence of the unprojected force norm alone gives no lower bound on that projection or on the fourth deficit. The proof and conclusion keep this limitation explicit.

## 4. Late-time interface and finite checks

The late-time identification uses the already reviewed response localization and the new exact cubic pairing; both errors tend to zero on the stated record scales. The high-rate mixed pairing is bounded using the norm of the cubic vector and the ordinary source spectral mass above a fixed rate. This proves that the microscopic band alone cannot carry a finite limiting static fourth deficit. It does not assume positivity of a mixed spectral measure or of its timewise covariance.

The exact checker was read in full. It checks three rational parameters in the local Walsh algebra, biased conditional products for two overlapping neighbor sets, finite geometric collisions, all force/spin and force/force pairs on a free cube, and two source choices including signed coefficients. The free cube checks the general local identities only. Neither a numerical value of `beta_c` nor a finite numerical enumeration is used to establish the six-neighbor infinite-lattice theorem or an asymptotic claim.

## 5. Source and scope

The author examined Azmoodeh–Campese–Poly, [Fourth Moment Theorems for Markov Diffusion Generators](https://arxiv.org/pdf/1305.5469), Definition 2.2, the diffusion hypothesis at the start of Section 3 and Theorem 3.2 with its proof. The reviewer independently opened the primary paper and checked the discrete spectral setup, the chaos eigenfunction definition and product-spectrum condition, the diffusion derivation hypothesis, and the eigenfunction and spectral assumptions in the fourth-moment statement. No theorem from that paper is applied to the critical heat-bath generator. Its role is the origin of the candidate and the identification of assumptions that cannot simply be asserted here.

The reviewed result concerns the exact original model and is valid for the stated real source scales. It proves a strict microscopic force contribution and identifies a scalar nonlinear response observable. The sign and nonvanishing amplitude of that scalar observable remain unproved. No fixed critical exponent or field normalization, full-mesh distributional convergence, non-Gaussian gap, OS axiom or conformal covariance is established by this manuscript.

## 6. Publication text repair

The publication control-character audit found one form-feed byte in SB24 where the LaTeX fraction command should begin. Replacing that byte plus the following letters `rac` by the literal LaTeX command `\frac` repairs the display of the already reviewed term `r_N/3`. The coefficient, inequality and proof are unchanged. The reviewer confirmed that this is the only byte-level edit and that reversing it recovers the preceding manuscript hash `0d51e0840a2b375721a81fcff0f59af7ea9b07c09f22fa4bd37e721f6ba02b5b`.

The publication manuscript SHA-256 is `602d327fb15b91f9238be80ff8602b14dbfc6fcce191c5f0e437d007171475d5`. PASS extends to this display repair; no mathematical review or finite enumeration was repeated. The checker and saved-output hashes remain unchanged.
