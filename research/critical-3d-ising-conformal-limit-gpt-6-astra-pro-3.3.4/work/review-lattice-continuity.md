# Independent review of the finite-grid continuity bridge

Date: 2026-10-07, seventh batch. Reviewer: packet-transfer branch, independently of the author of lattice-continuity.md. This review checks the finite-grid proof rather than deriving its continuity conclusion from the already established continuum analyticity.

**Conclusion: the proof passes.** The all-grid Hölder exponent, same-law point convergence, and uniform full-sequence rotational comparison have the stated scopes. A nonessential stronger lower bound on \(\Gamma_L\) in the small-displacement patch was identified for simplification; the author replaced it with \(\Gamma_L^2\ge L^3\), and the reviewer read back that repair. No extra high-point continuity or full-plane RP is needed in §§1–6.

## 1. Actual normalization and the covariance estimate

The definitions give \(u_{n,L}=b_L^n\langle\prod_i\sigma_{z_i}\rangle\) and \(a^{3n}u_{n,L}=\Gamma_L^{-n}\langle\prod_i\sigma_{z_i}\rangle\), so the distributional moment identification (L18) uses the exact original normalization.

For \(r=|z|_\infty\) above the fixed MMS threshold, the known point bound \(G(z)\le C\chi_r/r^3\) and \(\Gamma_L^2\asymp L^3\chi_L\) give
\[
 b_L^2G(z)\le C L^3{\chi_r\over \chi_L r^3}.
\]
For \(r\le L\), monotonicity of \(\chi\) gives \(C(L/r)^3\); for \(r\ge L\), the actual sliding-scale estimate gives \(CL/r\). For the fixed finite collection \(0<r<r_0\), the elementary \(\Gamma_L^2\ge L^3\) gives \(b_L^2\le L^3\), sufficient for \(C L^3/r^3\). Enlarging the constant covers the finite cases with \(L<r_0\) that fall in the large-physical-distance branch. Thus (L3) truly holds for all \(L\ge1\); it is not inferred only from limiting kernels.

Ordinary Wick domination then gives (L4). Neither this step nor any later step uses the withdrawn all-order actual-spectator ADC upper bound.

## 2. The full-cylinder native cut estimate

The finite RP argument is valid for arbitrary local functions, not only for one-spin plane observables. On a diagonal plane \(v\cdot z=c\) with \(v=e_i\pm e_j\), every nearest-neighbor edge changes \(v\cdot z\) by at most one. Conditioning on that plane therefore separates the two strict half-spaces. The integer reflection preserves the lattice and its edge set. GKS volume limits of the finitely many monomials in any cylinder function give the specified infinite critical free state.

Translation along \(v\) descends to the reflection quotient. The repeated Cauchy–Schwarz/log-convexity argument has a bounded tail, since every fixed local function has bounded ordinary sup norm. This bound need not be uniform in \(L\) to construct the contraction separately at each \(L\). Symmetry and null-space preservation are therefore legitimate.

For diagonal directions, with the plane levels written as \(0,1\),
\[
 \theta_1(z+v)=\theta_0z.
\]
Applying plane-1 RP to the translated function proves positivity of the one-\(v\) transfer. This uses legal diagonal site planes; no diagonal half-layer reflection is inserted. Coordinate positivity follows from coordinate middle-edge RP, whose ferromagnetic bond expansion has nonnegative coefficients.

One can place an integer plane in a strict gap and inward-shift the upper cluster by \(m\asymp\gamma/a\) lattice steps, leaving fixed fractions of the original gap as buffers. The change of diagonal plane level under one \(v\)-step is two, absorbed in these constants. If \(a\le c'\gamma\), an integer \(k=\lfloor m/4\rfloor\) satisfies \(ak\asymp\gamma\). The reflected Gram configurations for \(T^kF,T^kH\) have within-cluster separation at least \(\rho\) and cross-plane separation at least \(c\gamma\). Their Wick bounds give a norm product \(C_n\gamma^{-3n/2}\), and
\[
 \sup_{0\le\lambda\le1}\lambda^{m-2k}(1-\lambda)\le C/m
\]
supplies the remaining factor \(a/\gamma\). Hence (L5), including its physical units, is correct. A negative step uses the corresponding forward estimate based at its other endpoint. All later paths keep this endpoint in the same strict-cut region.

The higher difference statement (L6) follows from the same positive spectral calculus, though only \(m=1\) is needed for the theorem.

## 3. Strong cuts and quantitative escape from near ties

If a coordinate difference is less than \(\rho/4\), max-norm separation supplies another coordinate difference of magnitude at least \(\rho\). Their sum has magnitude at least \(3\rho/4\), irrespective of their signs. Among at most \(n-1\) consecutive projected gaps, one therefore has size at least \(3\rho/[4(n-1)]\), exceeds the strong-cut threshold, and separates the two labels. Its relative velocity in the originally small coordinate is \(\pm1\).

The coefficient construction in (L9) is a valid finite avoidance argument. Each nonzero linear form is constrained only when its last nonzero variable is assigned. At that assignment at most one candidate value per form is forbidden; \(N+1\) choices defeat at most \(N\) prohibitions. All coefficients and cut velocities are integers, so every nonzero resulting relative velocity has absolute value at least one. Full rank of the strong-cut span is unnecessary.

For \(t\in[\varepsilon,2\varepsilon]\), each nonzero-velocity bad interval has length at most \(2b_n\varepsilon=\varepsilon/[2(N+1)]\). The candidate spacing in (L10) is \(\varepsilon/(N+1)\), so one interval excludes at most one candidate. There are at most \(N\) conditions and \(N+1\) candidates. A zero-velocity pair could not have had a small initial projection difference, by the preceding coefficient construction. Thus the chosen endpoint has every coordinate projection gap bounded below by \(b_n\varepsilon\). This handles small nonzero projections and possible cancellation, not merely exact ties.

The edge case with no small projection differences, or even no chosen strong cuts, causes no problem: the path can be zero and the already large projection gaps suffice.

## 4. Rounding and all intermediate paths

The coefficients \(c_l\) are nonnegative and bounded by \(N\), and the number of cuts is bounded in terms of \(n\). Hence every partial strong-cut path moves each label by at most \(C_n\varepsilon\). Choosing \(\varepsilon\ll_n\rho\) preserves all originally selected strong gaps and all true pair separations throughout the path, including when other cut directions could decrease a selected gap.

Rounding each \(tc_l/a\) downward costs at most \(Ma\) in each label coordinate. The second path is obtained by adding the unchanged vector \(Y-X\) at each step. Thus endpoint projection gaps lose at most \(2Ma+2\delta\); hypothesis (L11) makes this a small fixed fraction of \(b_n\varepsilon\). The two endpoints are in the same coordinate chamber.

Within that chamber the suffix vectors and total translation are an integer basis. A single-label coordinate step is the difference of two adjacent suffix steps, or total translation minus one suffix step. Their intermediate configuration differs by at most one additional mesh step from the coordinate box between the two endpoints. Since that box has diameter at most \(\delta\) per coordinate and \(\delta+a\ll_n\varepsilon\), all intermediate gaps stay at least \(c_n\varepsilon\). The total number of steps is \(O_n(\delta/a)\), with no untracked additive path length. This proves (L13)–(L15).

## 5. Optimization and continuum interfaces

Writing \(p_n=1+3n/2\), \(h=(\delta+a)/\rho\), and \(\varepsilon=\kappa_n\rho h^{1/(p_n+1)}\), both non-rounding terms in (L15) are bounded by
\[
 C_n\rho^{1-p_n}h^{1/(p_n+1)}.
\]
The rounding term is smaller. For \(h\) below a fixed threshold the required geometric and spectral buffers hold; for the remaining \(h\), the endpoint Wick bound supplies (L2). Thus the exponent is
\[
 \alpha_n={1\over2+3n/2}={2\over3n+4}.
\]
All constants may depend on \(n\) and the previously established actual covariance constants, but not on the configuration or \(L\).

The multilinear interpolation argument correctly removes the additive mesh term in the modulus: neighbor differences are \(O(a^\alpha)\), so within a cell the slope is \(O(a^{\alpha-1})\); for distances below \(a\) this yields the Hölder bound. A short segment crosses only finitely many cells in the fixed dimension \(3n\). On a fixed separated compact set all cells involved lie in a slightly larger separated set for sufficiently small mesh.

Along a chosen field-law subsequence, every local uniform point-kernel limit has exactly the already determined Schwinger distribution, by the mesh identity and Riemann sums. Uniqueness of continuous representatives gives same-subsequence convergence without a further point-kernel choice. Common moment bounds and the inherited modulus likewise give continuity of \(P\mapsto s_{n,P}\) on \(\mathcal K\). The finite signed-measure interface requires the stated pairwise separation of label supports; it does not construct a sharp-plane self-interacting field.

Finally, (L21) is a compactness contradiction over the field tangent, the configuration compact set, and \(SO(3)\). The orbit of the configuration compact set remains uniformly separated; rounding preserves this for small mesh. Each selected tangent is individually rotation invariant, so no uniqueness across different tangents is used. This is a full-sequence vanishing rotational error, with no claimed rate in \(L\).

## 6. Remaining boundaries

The estimate degenerates when a pair separation is comparable to the mesh. It therefore supplies no microscopic composite-field norm, OPE coefficient, or stress response. Difference quotients can amplify convergence errors, so all-order mixed lattice derivative convergence is not asserted. The strict non-Gaussian defect, pure-power normalization, full-sequence law uniqueness, and special conformal covariance remain separate missing inputs.

No canonical file was changed by the reviewer. The sole suggested textual simplification, the stronger-than-needed small-\(z\) variance bound noted in §1, has been completed by the author and verified.
