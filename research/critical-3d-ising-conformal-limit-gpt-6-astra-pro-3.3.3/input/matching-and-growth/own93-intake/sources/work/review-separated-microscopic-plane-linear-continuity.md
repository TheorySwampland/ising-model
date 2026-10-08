# Independent review: separated microscopic-plane linear continuity

Batch 93 adoption, 2026-10-08 UTC: exact completed review raw blob 55af576ca7f663ef7044dc6f540eacc57d790967, concerning author raw 4800df82392c1fa727c9ac3a6a54a533b64beea8; this insertion adds no review vote and changes no frozen proof. See [the adoption audit](../input/total-dose-and-quotient-source-audit.md).

Unit Ising 3.3.3. Reviewer: retained_profile_continuation. **PASS; no mandatory mathematical, normalization, source-scope or limit-order correction.** This reviews all MPC1–MPC22 and every unnumbered argument in the frozen main 4800df82392c1fa727c9ac3a6a54a533b64beea8 (19,703 B /238 LF), together with the complete author metadata 0a2a6368af1a493d2dad14ec9144c2349da5b112 (13,678 B /241 LF). Both are unchanged.

The new proof author is review_native_initial_cost. Root supplied the question and source navigation, not a proof step. I received the proof only after its true freeze and supplied no prefreeze construction, repair or mathematical input. I coauthored the older UPF/FPG continuum inputs with root; that role is explicit and is not an independent review of those inputs. The present author was their completed independent reviewer; that earlier role is not a review of this new MPC proof. This is one complete independent review of the new microscopic matrix-fiber extension. No NDT, PAI or other contemporary PASS is a mathematical substitute here.

## 1. Precise theorem and admitted source inputs

The state is the actual zero-field critical free nearest-neighbor Ising state on the complete cubic lattice. The radii belong to the existing SQ list. The normalization is always \(R^3\lambda_R\), with the original full Gaussian \(\lambda_R=\sum_x e^{-|x|^2/(2R^2)}G(x)\), even for a signed fixed real Schwartz target \(\varphi\). Source sums are absolutely convergent at every fixed radius. The projection is the closed real **linear** span of all spins on the stated finite union of planes, not their complete conditional sigma-field.

The height assumptions are \(h_{j,R}\in\mathbb Z\), \(h_{j,R}/R\to s_j\), bounded limiting positions and distinct limiting heights separated by fixed \(d>0\). They imply distinct microscopic planes eventually. There is no restriction on finite-support coefficients inside the final closed span. The number of planes, orientation and target profile are fixed. For \(M=1\) the separation condition is empty; an impossible \(M,A,d\) configuration class is vacuous.

I freshly read the entire published HPC422 and complete HPCR310. Their specific inputs are the full critical torus density \(S_c\), the actual density \(F\) for each NKO kernel subsequence, independent convergence of the true transverse plane marginal, essential-uniform density convergence on compact rectangles avoiding coordinate planes, and complete original-source tails, including fixed signed Schwartz sources. These are exactly HPC7–HPC23 and HPC36–HPC40. In particular the full and plane vague limits are separate proved inputs. The primary Fourier theorem enters MPC through the explicitly identified HPC theorem/proof; I do not claim a new full reading of ADC or its other ancestors.

HPC's critical passage is also mathematically consistent with this use: finite-free correlation monotonicity and finite-volume continuity exchange two suprema as \(\beta\uparrow\beta_c\); weak spectral convergence plus the common integrable three-dimensional infrared majorant gives a density for the entire critical measure. The coordinate monotonicity passes in distributions, then by positive convolution/rectangle inequalities, to the actual critical density. Its rectangle lemma supplies essential-uniform convergence away from the coordinate planes. MPC does not assume a critical absolutely convergent Fourier series or insert an unproved spectral gap.

The Schwartz image bound uses the unchanged full source:
\[
\Phi_R(Q)=R^{-3}\sum_x\varphi(x/R)e^{-iQ\cdot x/R}
=\sum_{z\in\mathbb Z^3}\widehat\varphi(Q+2\pi Rz),\quad Q\in B_R.
\]
Local uniform convergence and the first-source/squared-source tail bounds in MPC8 are paid by HPC37–38. Its uniform spectral ball-mass bound is polynomial, so those Schwartz bounds really give arbitrarily high tail powers. The finite measures \(|\Phi_R|^2\nu_R\) converge weakly with total masses. None of this requires a positive source or division by its own variance.

## 2. All microscopic coefficients and the exact finite matrix

Under complexification, \(\sigma_x\) is mapped isometrically to \(e^{-ik\cdot x}\) in \(L^2(S_c\,d\bar k)\). Evenness of the real covariance makes this Fourier sign correct. After \(Q=Rk\), the source coefficient is \(R^3\Phi_R\), while
\[
d\nu_R=\frac{R^3}{\lambda_R}(k\mapsto Rk)_*(S_c\,d\bar k)
=\frac{S_c(Q/R)}{(2\pi)^3\lambda_R}1_{B_R}\,dQ.
\]
Consequently every original squared source norm, including its projected norm, is divided by exactly \(R^3\lambda_R\). Multiplying a spectral realization by this common scalar changes no closed prediction space.

The \(j\)-th plane becomes \(e_{j,R}(q)a_j(p)\), \(e_{j,R}=e^{-iqh_{j,R}/R}\). The integer \(h_{j,R}\) ensures this phase has the correct normal torus periodicity. Expanding the squared normal-fiber norm gives
\(A_{R,jk}=\int\overline e_{j,R}e_{k,R}f_Rdq\),
and the cross-pairing is \(a^*b_R\), with
\(b_{R,j}=\int\overline e_{j,R}\Phi_R f_Rdq\).
Thus \(A_R\) is Hermitian positive semidefinite, all its diagonal entries are \(m_R\), and its trace is \(M m_R\). No off-diagonal entry is replaced by a scalar marginal.

For any nonnegative integrable normal density with positive mass, the Gram matrix of exponentials at distinct heights is positive definite. If its quadratic form vanishes, the exponential polynomial \(\sum_j a_j e^{-iqs_j}\) vanishes on a set of positive Lebesgue measure. Such a set has an accumulation point in a bounded interval. The entire function is identically zero, and its derivatives of orders \(0,\ldots,M-1\) give a Vandermonde system with distinct frequencies. Hence all coefficients vanish. This argument applies to a full fiber and to every positive-mass normal-band restriction, at finite \(R\) and in the limit. At a zero-mass fiber the matrix and source vector vanish. No pointwise positive lower bound for \(S_c\) is needed.

Pointwise orthogonal projection therefore has coefficient \(a_R=A_R^\dagger b_R\), squared norm \(b_R^*A_R^\dagger b_R\), and bound by \(e_{R,\varphi}=\int|\Phi_R|^2f_Rdq\). The coefficient is measurable: the Moore–Penrose map is measurable on finite matrices, or use continuous inverse on positive-mass fibers and the stipulated zero elsewhere. Fiberwise orthogonal projection is a measurable contraction, so its range forms a closed subspace of the full spectral Hilbert space.

It remains essential to identify this subspace with actual plane-spin predictors. Truncate the displayed coefficient on \(\{|a_R|\le N\}\). The resulting spectral vectors converge to the projected vector by dominated convergence of their squared norms. Each truncated coefficient is in \(L^2(m_Rdp)\), since \(m_Rdp\) is finite. The characters \(e^{-ip\cdot i/R}\), \(i\in\mathbb Z^2\), span a dense subspace on this finite transverse torus for its actual finite measure. Approximating each coefficient by such polynomials approximates the whole vector because
\[
\int\left|\sum_j e_{j,R}(a_j-c_j)\right|^2 f_Rdq
\le M m_R(p)\sum_j|a_j-c_j|^2.
\]
Every approximating vector is a finite linear combination of actual spins on the listed planes. Conversely those spins belong to the fiber subspace. This proves MPC10–MPC11 for the complete closed microscopic span, rather than an enlarged artificial decoder class. The same truncation argument applies to any vector in that fiber subspace if one wants equality of the subspaces independently of the particular source.

For real targets the anti-linear involution \(\mathcal Jz(Q)=\overline{z(-Q)}\) fixes \(\Phi_R\), is isometric by covariance reflection, and preserves the plane span: it sends \(e^{-iqs_j}a_j(p)\) to \(e^{-iqs_j}\overline{a_j(-p)}\). Its orthogonal projection therefore commutes with \(\mathcal J\). This proves equality with the original real spin projection, including nonsymmetric real Schwartz sources. Restricting to pointwise real Fourier coefficients would instead be incorrect.

## 3. The continuum closed trace space

The preceding positive-mass Gram proof also establishes the assertions following MPC3: for almost every \(p\), \(m(p)<\infty\); when \(m(p)>0\), distinct limiting frequencies give \(A_{\mathbf s}(p)>0\). The vector is absolutely defined since
\(\int|\Phi|F\,dq\le\sqrt{m e_\varphi}\).
At \(m=0\) all quantities vanish. Fiber Cauchy–Schwarz gives
\(b^*A^\dagger b\le e_\varphi\), so \(J_{\mathbf s,\varphi}\) is finite.

For the continuum projection coefficient, first truncate its transverse support and its magnitude. The projected spectral vectors converge in \(L^2(F\,dQ)\). The truncated coefficients lie in \(L^2(mdp)\); local finiteness of this Radon measure permits approximation by \(C_c^\infty\), with the same matrix norm bound as MPC10. One can establish this density by support/value truncation, approximation by compact continuous functions, and uniform smoothing on a fixed larger compact set. No positive lower bound on \(m\) is required.

The inverse Fourier transforms of those smooth compact momentum coefficients are Schwartz functions. Conversely every Schwartz plane test has finite trace norm, using the true marginal's polynomial growth as recorded in FPG6–7/PFI. Thus the fiber optimum is exactly the closure of all those actual continuum plane traces. The bulk target \(\Phi\) and the phases use the minus Fourier convention consistently. FPG uses the simultaneous plus convention; reflection of the full momentum variable is an isometry, so the real Hilbert space and its Gaussian residual coincide. This is the justification for invoking FPG later; no Moore–Penrose formula was assumed as an FPG premise.

## 4. Full matrix marginals and moving heights

This is a genuine new step beyond applying HPC separately to each plane. For \(0\le\rho\in C_c^\infty(\mathbb R^2)\), the positive finite measures \(\mu_R^\rho=\rho(p)\nu_R\) converge vaguely to \(\rho(p)F\,dq\,dp\). Their total masses also converge, because the independently established plane marginal gives
\(\int\rho m_R\to\int\rho m\).
The limit is finite by local integrability of \(m\).

Vague convergence together with total-mass convergence yields tightness and weak convergence of these finite measures. Explicitly, choose a compact continuous cutoff carrying all but \(\epsilon\) of the limiting mass; its integrals and total masses converge, bounding the mass outside the cutoff for all sufficiently large \(R\). This proves MPC13's **unweighted normal-frequency tail** at any fixed compact transverse window. The source-weighted tail MPC8 alone would not prove it.

For a compact smooth transverse test, choose \(\rho=1\) on its support. The matrix phases \(e^{iq(s_{j,R}-s_{k,R})}\) have modulus one and converge uniformly on each compact full-frequency set. The just paid normal tail permits discarding the complement uniformly, while weak convergence treats the compact part. This proves every full off-diagonal marginal in MPC14, with no restriction to a normal band. Complex tests are handled by real/imaginary parts.

The same procedure for the source pairing uses local uniform convergence of \(\Phi_R\) and the moving phases on the compact part, and the *first-source* tail \(\int|\Phi_R|d\nu_R\) outside it. This proves MPC15. The quadratic decoder term converges by applying MPC14 to each compact test \(\overline a_j a_k\). Hence every fixed vector of compact smooth decoder coefficients gives the limiting variational inequality MPC16. Taking the dense continuum supremum afterwards gives
\(\liminf_R J_R\ge J_{\mathbf s,\varphi}\).
The real involution symmetrization preserves this supremum for a real source.

## 5. Upper bound: source truncation and inverse control

The finite variance measures converge weakly with total masses. Each \(\Omega_n=I_n^3\) is compact with boundary of zero limiting measure. Subtracting its convergent mass from the convergent total proves MPC17. These increasing sets omit only coordinate planes, which have zero mass for the complete density. Therefore \(d_n\downarrow0\), paying both high frequencies and possible source-weighted concentration near the axes. This is not inferred from bare vague convergence.

Truncate only the source, leaving the observation space fixed. In the exact spectral Hilbert space, the projection contraction gives
\(\sqrt{J_R}\le\|\Pi_R(\Phi_R1_{\Omega_n})\|+d_{R,n}\).
For \(p\in D_n\), the truncated source vector is \(b_{R,n}\), while the exact denominator remains the full matrix \(A_R\). Since \(A_R-A_{R,n}\) is a nonnegative Gram matrix, replacing the denominator by its band restriction supplies the larger upper bound in MPC19. On a positive-mass band, both matrices are positive definite and ordinary inverse order proves it. On a zero-mass band, \(b_{R,n}=0\); there is then no appeal to a generally false unrestricted pseudoinverse-order theorem.

On a fixed \(\Omega_n\), essential-uniform density convergence, local source convergence and uniform convergence of the moving phases give essential-uniform convergence of the band matrices and vectors on \(D_n\). Fubini removes exceptional normal sections. The same applies to \(m_{R,n}\to m_n\).

Fix \(\epsilon>0\). The set \(\{p\in D_n:m_n(p)\ge\epsilon\}\) is compact, because \(F\) is continuous on \(\Omega_n\). Its limiting band matrices are positive definite by the exponential argument. Their entries depend continuously on \(p\) and on the limiting height vector; the smallest eigenvalue thus has a strictly positive minimum on this set. The assertion also holds jointly on any fixed compact separated configuration set. These constants are allowed to depend on the fixed band, cutoff and limiting density; they are not asserted uniformly across all kernels or all bands.

On this positive-mass set, uniform matrix/vector convergence gives uniform convergence of the energy quotients. On its complement use only the fiber projection estimate
\[
b_{R,n}^*A_{R,n}^\dagger b_{R,n}
\le\int_{I_n}|\Phi_R|^2 f_Rdq\le C_{\varphi,n}^2m_{R,n},
\]
and its limit analogue. Since \(m_{R,n}\to m_n\) essentially uniformly, the integrated error on the small-mass region is at most a constant times \(|D_n|(\epsilon+o(1))\). First take \(R\to\infty\) at fixed \(n,\epsilon\), then \(\epsilon\downarrow0\). This proves MPC21. It neither assumes continuity of a pseudoinverse at arbitrary singular matrices nor a lower bound for the full microscopic spectrum.

For almost every fixed \(p\), the band masses tend to \(m(p)<\infty\), all matrix entries converge absolutely, and the vector converges absolutely by \(\int|\Phi|F\le\sqrt{m e_\varphi}\). If \(m>0\), some band has positive mass and hence a positive-definite exponential Gram matrix; ordinary inverse continuity gives convergence of the band energies to the full fiber energy. If \(m=0\), all energies are zero. The transverse indicators tend to one away from coordinate lines, and the energies are dominated by the integrable \(e_\varphi(p)\). Dominated convergence therefore proves \(J_n\to J_{\mathbf s,\varphi}\). No monotonicity of the energy quotients is claimed.

Combining the estimates first at fixed \(n\), then exhausting bands, proves MPC22 and
\(\limsup_RJ_R\le J_{\mathbf s,\varphi}\).
Together with the lower bound and the variance convergence this yields all of MPC4. Zero limiting source variance is allowed: the unnormalized projected energy also tends to zero. Division by source variance is made only when the limiting \(v_\varphi>0\).

## 6. Uniform Gaussian consequence and exclusions

For the original Gaussian, \(v>0\), and the continuum trace identification above equates the limit residual to FPG's \(v\,r_{\mathbf s}(\kappa)\). The already completed FPG result gives
\(\epsilon_{M,A}\le r_{\mathbf s}(\kappa)\le1-\epsilon_{M,A}\)
for every actual kernel and bounded finite configuration. My old authorship of that input is preserved; its NI review is not re-counted here.

For the microscopic uniform claim, suppose one side of MPC5 fails with \(c=\epsilon_{M,A}/2\). Choose failing SQ radii tending to infinity and their failing labelled configurations. Compactness gives convergent positions; separation survives at least \(d\). The unconditional NKO extraction gives a further actual kernel subsequence. MPC4 forces the corresponding normalized residual to converge to the permitted continuum interval, a contradiction. This proves an eventual common \(c,R_0\) on the prescribed SQ tail, with no \(\delta_R\to0\) assumption and no effective rate.

The separation restriction is substantive for the microscopic passage: near-colliding exponentials can introduce almost-dependent modes, and the band inverse argument would need additional analysis when limiting heights coincide. FPG's continuum collision-tolerant bound does not by itself remove this obstruction. No result for growing \(M\), growing positions, variable orientations, arbitrary off-SQ radii or moving Schwartz classes is inferred.

For a fixed finite real family of sources, polarization of the already established results for fixed sums and differences gives the corresponding real covariance/projection Gram limits. No random or unbounded class of coefficients is thereby controlled. Finally, linear prediction is a subspace of full conditional prediction; its residual floor supplies no lower bound for the nonlinear residual. MPC correctly leaves native information, defect bounds and the original non-Gaussian conformal-limit problem open.

## 7. Source depth, roles and preservation

The two MPC author objects were completely read, 238+241 LF. HPC422 and its complete canonical review310 were freshly read in full; long output truncations were repaired by separate explicit rereads before claiming full coverage. FPG166 and its complete independent review98 were also freshly read in full. I freshly reread UPF1–121 and UPFR1–20, retaining the prior full coauthor reading of UPF and the previously completed full reading of its NI review. All ten source strings in the author's metadata were independently fetched and hashed; byte acquisition is not represented as fresh full semantic reading of every metadata object.

HPC supplies the inherited actual NKO/PFI and primary Fourier inputs at their stated scopes. This task does not claim a new complete NKO/PFI/ADC/base-theorem audit. The earlier author's and HPC reviewer's primary-source checks remain attributed to them. No mathematical checker, received author helper, shell, filesystem, finite-graph scan or numerical experiment was executed.

The companion source-and-freeze records every source identity and the actual fresh/retained reading ranges, my prior UPF/FPG authorship, the MPC author's old independent-review role, and the exact review protocol. Only two new orphan blobs are created. The two MPC author objects, all old author/review freezes, all peer files, repository paths, trees, commits, refs and Forum objects remain unchanged. Final exact UTF-8/B/LF/SHA/Git readback is recorded separately from the frozen metadata's own identity.
