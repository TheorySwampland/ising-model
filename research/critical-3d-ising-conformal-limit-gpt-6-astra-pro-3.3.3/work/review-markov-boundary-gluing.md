# Independent review of boundary gluing, fixed finite regression and positive truncation

Research date: 2026-10-07; unit Ising 3.3.3. Reviewer: the native-reflection and analytic-kernel investigator, independent of the current-mixing author. This review concerns [markov-boundary-gluing.md](markov-boundary-gluing.md), 26,074 bytes / 425 lines, SHA256 `7f620fdd97dcba64120c16152bdc78590a7f5b5bf7014c960efcc52e29a2a772`, Git blob `499fd5cf5f0b9a1518b6e23476145b1e9da40543`. The accepted scope is SG1–SG14, including the final additions SG4a–SG4b, and SG24 with its source boundary. Sections SG15–SG23a are assigned to the separate [marked-plane-contact review](review-markov-boundary-contacts.md) and are not independently accepted or rejected by this document. No author or peer file was edited. The initial remote-main source checkpoint is [f245ef496b4de1c8fba44871c6b1f1f2afa9163c](https://github.com/TheorySwampland/ising-model/commit/f245ef496b4de1c8fba44871c6b1f1f2afa9163c).

## 1. Verdict and precise finite setting

**Verdict: SG1–SG14, SG4a–SG4b and SG24 pass independent reconstruction within their stated scope.** No mathematical defect was found. The conclusions are an exact gluing norm for the finite conditional-mean approximation error, existence of its fixed-regression outer-volume limit, and an exponentially small relative norm for a positive surface expansion truncated at low source order. SG4b is correctly left as an unproved approximation target. These results do not prove or disprove continuous trace-Markov inheritance.

The setting is the finite homogeneous nearest-neighbor box \(\Gamma=\Lambda_N\), symmetric about the vertex plane \(B=\{x_1=0\}\cap\Gamma\), with positive half \(H\) and its reflected negative half. The coupling is fixed \(0<\beta<\infty\), \(t=\tanh\beta\). All normal bonds are retained. The random variable \(X=\sum_{x\in H}w_x\sigma_x\) has nonnegative coefficients, not all zero; this does not mean that \(X\) itself is nonnegative.

For the plaquette assertion \(R\) is an integer at least one, and the graph contains the complete two-layer patch \(\{0,1\}\times[-R,R]^2\) with its nearest-neighbor edges. In the symmetric box the reflected patch is also present. The bounds are uniform in the rest of the finite graph and in every feasible current source set, including its cardinality.

## 2. The plane marginal has the square of the half-box partition factor

Write \(\mu_H^0\) and \(\mu_B^0\) for the zero-field free Ising laws of the induced half-box and plane. Their Hamiltonians exclude the normal bonds. Expanding those bonds gives

\[
V(b)=E_H^0\prod_{z\in B}(1+t b_z\sigma_{z^\uparrow}),\qquad
U_X(b)=E_H^0\left[X\prod_{z\in B}(1+t b_z\sigma_{z^\uparrow})\right].
\tag{RG1}
\]

The first polynomial contains only even subsets of plane sites and the second only odd subsets. Their coefficients are nonnegative by the zero-field ferromagnetic correlation inequalities, with any coincident spin labels reduced by symmetric difference. For every boundary configuration, \(V(b)>0\): multiplying by \(Z_H^0(\cosh\beta)^{|B|}\) gives the strictly positive half-box partition function with its actual boundary fields.

Conditional on \(b\), the two half-boxes are independent and have equal partition factors by reflection. Hence the actual plane marginal and conditional expectation are

\[
d\mu_B=\frac{V^2}{\|V\|_0^2}\,d\mu_B^0,
\qquad m_X=\frac{U_X}{V}.
\tag{RG2}
\]

The half-box factor is squared. There is no independent boundary law that can replace the measure in RG2. Substitution then gives, for every real plane function \(P\),

\[
E_\Gamma|m_X-P|^2
=\frac{\|U_X-PV\|_0^2}{\|V\|_0^2}.
\tag{RG3}
\]

Thus the random-field denominator cancels exactly in this quadratic error, without being discarded from the probability law. SG4 follows for any specified class of finite plane polynomials by taking the infimum on both sides.

With the Walsh convention \(b_Sb_T=b_{S\triangle T}\), multiplication by \(V\) is exactly the XOR convolution in SG5. The Gram matrix is \(g_B(S\triangle T)\). It has nonnegative entries and is strictly positive definite on the full Walsh basis, because the finite plane law gives positive weight to every spin configuration. This verifies SG5–SG6; it does not make signed coefficient differences positive.

### 2.1 The new outer-volume passage SG4a and its exact quantifiers

Fix the mesh \(a\) and polynomial cutoff \(M\) before changing the symmetric outer box. The bulk sum \(X_a\), its reflection and all plane variables \(T_a(h_j)\), \(j\le M\), depend on a fixed finite spin set once the box is sufficiently large. The potentially dependent formal monomials can therefore be replaced by a basis \(Q_1,\ldots,Q_d\) that is linearly independent as functions on that fixed finite spin set. This basis is independent of the outer box.

Write
\[
(G_N)_{ij}=E_N[Q_iQ_j],\qquad
(b_N)_i=E_N[X_aQ_i].
\]
Because each \(Q_i\) is plane measurable, the mixed inner products with the conditional mean are also \((b_N)_i\). Finite reflection and conditional independence give \(E_N[m_{a,N}^2]=E_N[X_aX_a^-]\). Thus the exact finite orthogonal regression is
\[
D_{N,a,M}
=E_N[X_aX_a^-]-b_N^{\mathsf T}G_N^{-1}b_N.
\tag{RG3a}
\]

Every displayed entry is a finite collection of spin moments. Its critical free-volume limit exists. Finite energy gives positive probability to each configuration on the fixed finite spin set in the limiting state: conditional one-site probabilities are bounded away from zero at fixed finite coupling and bounded degree, and one may reveal the finitely many sites successively. Hence a nonzero spin function has strictly positive limiting squared norm. Since the \(Q_i\) are independent as functions, the limiting Gram matrix is positive definite. Matrix inversion is continuous at that matrix. Formula RG3a therefore proves SG4a, including convergence of the optimized finite regression value.

The proof does not take a limit of the random conditional mean itself, nor of conditioning on an infinite plane. It does not require a common lower eigenvalue bound as \(a\) or \(M\) varies. The positive eigenvalue is used only at the already fixed pair \((a,M)\), which is exactly the order needed for SG4a.

The original unit's complete [markov-non-gaussian-route.md](../../critical-3d-ising-conformal-limit/work/markov-non-gaussian-route.md), (3)–(7), was read to check SG4b. The finite projection formulation allows its optimizing coefficients to vary with the mesh. Under the separate hypothetical joint Gaussian bulk/trace moment limit with the target Riesz covariance, linear independence of \(h_1,\ldots,h_M\) gives a nondegenerate finite Gaussian coordinate vector. Distinct formal monomials then have a positive-definite limiting Gram matrix. Moment convergence can in that circumstance pass the fixed finite regression to a fixed Gaussian projection, as the original proof states.

Without that hypothesis or a different uniform approximation argument, SG4a does not exchange the mesh and degree limits, create a continuous trace, or turn a mesh-dependent optimizing decoder into a fixed decoder. The target
\[
\lim_{M\to\infty}\limsup_{a\downarrow0}\lim_{N\to\infty}D_{N,a,M}=0
\]
is correctly left unproved, with the same prescribed subsequence required if it is used to contradict a hypothetical Gaussian tangent. The prospective \(c,\Delta\) and the plane variables in the manuscript are definitions; the proof does not establish them as the actual fixed-power scaling normalization.

## 3. The positive gluing norm has the original single-current normalization

Let

\[
u_S=t^{|S|}\sum_xw_xg_H(\{x\}\triangle S^\uparrow),
\qquad |S|\text{ odd}.
\]

Then \(\|U_X\|_0^2=\sum_{S,T}u_Su_Tg_B(S\triangle T)\) is a sum of nonnegative terms. Its denominator is positive: equivalently,

\[
\frac{\|U_X\|_0^2}{\|V\|_0^2}
=E_\Gamma[XX^-]
=\sum_{x,y}w_xw_yG_\Gamma(x,\theta y)>0.
\tag{RG4}
\]

For completeness, consider the high-temperature parity partition of the original single current with sources \(\{x,\theta y\}\). Its upward and downward odd normal bonds give subsets \(S,T\subset B\). Source parity in the three induced subgraphs is precisely

\[
\{x\}\triangle S^\uparrow,
\qquad \{\theta y\}\triangle\theta T^\uparrow,
\qquad S\triangle T.
\tag{RG5}
\]

The cardinalities of \(S\) and \(T\) are odd. Summing internal parity configurations factors out the product of the three vacuum high-temperature partitions and leaves

\[
t^{|S|+|T|}
g_H(\{x\}\triangle S^\uparrow)
g_H(\{y\}\triangle T^\uparrow)
g_B(S\triangle T).
\tag{RG6}
\]

The factored vacuum term is independent of \(S,T,x,y\). Dividing by the full source parity partition, then summing over \(x,y\), shows that the normalized positive sum for \(\|U_X\|_0^2\) is exactly the crossing-parity marginal of

\[
\mathbb Q_X
=\sum_{x,y}\frac{w_xw_yG_\Gamma(x,\theta y)}
{E_\Gamma[XX^-]}\,
\mu_{\{x,\theta y\}}^\Gamma.
\tag{RG7}
\]

These are the correct mixture weights; replacing them by normalized \(w_xw_y\) alone would be wrong. The source-free expansion for \(\|V\|_0^2\) similarly gives the crossing-parity marginal of \(\mu_\varnothing^\Gamma\), with even \(S,T\).

The current remains a full nonnegative-integer current. Summing all counts with a prescribed parity gives \(\cosh\beta\) or \(\sinh\beta\), so its exact parity marginal has weight \(t^{|\eta|}\) in the fixed source sector. No current support approximation, count cutoff or additional vacuum is used in RG5–RG7.

## 4. The plaquette count is valid without a source-count constant

The selected squares in SG10 are vertex-disjoint: their second-coordinate pairs are \((-R+2j,-R+2j+1)\), and different third coordinates use different vertices. There are exactly \(m_R=R(2R+1)\) squares. Each has two upward normal bonds, one plane edge and one edge in the upper layer.

Toggle the parity on each whole square. These operations preserve the original current source set and form a free action of \((\mathbb Z/2\mathbb Z)^{m_R}\). Conditional on an orbit, the edge-disjoint cycle weights factor. If the reference square has \(q_i\) odd edges, its two weights are \(t^{q_i}\) and \(t^{4-q_i}\). Each toggle outcome therefore has probability at least

\[
\varepsilon_\beta=\frac{t^4}{1+t^4}.
\tag{RG8}
\]

This is independence conditional on an orbit of the exact parity measure, not independence of unconditional plaquette events and not an FKG property of currents.

Within each square, a pair of unequal upward parities always contributes an odd normal bond; a pair of equal parities is toggled between \(00\) and \(11\). Thus the indicators \(Z_i\) of at least one odd upward bond are conditionally independent, with success probabilities at least \(\varepsilon_\beta\). Their normal-bond pairs are disjoint, so \(|S|\ge\sum_iZ_i\). Exponential Markov at parameter one gives

\[
\begin{aligned}
\Pr\left(\sum_iZ_i<\varepsilon_\beta m_R/2\mid\text{orbit}\right)
&\le \exp(\varepsilon_\beta m_R/2)
       \prod_i E(e^{-Z_i}\mid\text{orbit})\\
&\le\exp[-\varepsilon_\beta m_R(1/2-e^{-1})]\\
&\le\exp[-\varepsilon_\beta m_R/8].
\end{aligned}
\tag{RG9}
\]

Averaging over orbits proves SG12. Its constant has no dependence on the source set, its cardinality, the location of its sources, or the rest of the graph. The reflected estimate controls \(T\). The two estimates may be applied separately; independence of \(S\) and \(T\), or of the upper and lower plaquette families, is not required.

The complete peer source `full-current-boundary-source.md`, blob `c409a10e3dc66e9f5a43d6a271b9a6dbdec89108` at main `f245ef496b4de1c8fba44871c6b1f1f2afa9163c`, was read. CP7–CP15 contain this exact orbit method for the interface sources created by revealing cube counts. The new application changes the parity statistic to the normal-bond subsets in the gluing formula; it does not claim a new general plaquette mechanism.

## 5. The truncation result and its limits

Let \(U_X^{\le K}\) retain only coefficients of source order at most \(K\), with \(K<\varepsilon_\beta m_R/2\). Positivity of the norm expansion and RG7 give the exact identities

\[
\frac{\|U_X^{\le K}\|_0^2}{\|U_X\|_0^2}
=\mathbb Q_X(|S|\le K,|T|\le K),
\qquad
\frac{\langle U_X,U_X^{\le K}\rangle_0}{\|U_X\|_0^2}
=\mathbb Q_X(|T|\le K).
\tag{RG10}
\]

Each ratio is at most \(e^{-\varepsilon_\beta m_R/8}\) by RG9. Expanding the squared difference then yields

\[
\frac{\|U_X-U_X^{\le K}\|_0^2}{\|U_X\|_0^2}
=1-2\frac{\langle U_X,U_X^{\le K}\rangle_0}{\|U_X\|_0^2}
  +\frac{\|U_X^{\le K}\|_0^2}{\|U_X\|_0^2}
\ge1-2e^{-\varepsilon_\beta m_R/8}.
\tag{RG11}
\]

The vacuum statement follows from the same argument with \(V\) and the original vacuum current. Thus the low-order positive truncation fails in this relative gluing norm for fixed \(K\), for \(K=o(\log R)\), and more generally below the stated positive area threshold. No source geometry smallness assumption is used.

This truncation is not the Gram-orthogonal projection onto all degree-\(K\) plane polynomials. Its small captured norm therefore does not give a lower bound on an arbitrary optimized low-degree approximation. More importantly, the Markov-route expression RG3 compares \(U_X\) with \(PV\), whose coefficients retain the whole vacuum factor even if \(P\) has low degree. The difference has signed coefficients. The nonnegative Gram entries do not license deleting the resulting signed cross terms.

SG14 is relative to \(\|U_X\|_0^2\), whereas the conditional-mean error RG3 is normalized by \(\|V\|_0^2\); the conversion factor is RG4. No uniform positive macroscopic lower bound for that factor follows from this finite truncation calculation alone. The manuscript does not make such a claim.

There are also separate continuum quantifiers. Peer 3.3.5 `boundary-markov-audit.md` Sections 1 and 4, blob `30b07e0fd667ed3e5c380d9efa891b7e60b025d0`, requires fixed probes, coefficients and degrees for each approximating cylinder, together with the correct outer-box and mesh order. A separate infimum over polynomial coefficients at every mesh does not formally provide that fixed-decoder condition. SG4 remains an exact finite identity for any given polynomial class. Peer `plane-trace.md`, blob `85c4847484ba2473271f08ded4e16c8fd7ce9fbd`, constructs an actual joint trace only under its additional all-scale two-point power upper bound; gluing has not supplied that premise.

Consequently the accepted result rules out discarding the high-order positive surface expansion before the quotient's signed cancellation is handled. It leaves open the approximation by \(PV\), continuous trace-Markov inheritance, non-Gaussianity and the original conformal scaling-limit target. All calculations above are finite analytical identities and inequalities. No numerical graph enumeration, count truncation, simulation or automated proof claim is used.


## 6. Total momentum, fixed local composites and source provenance

SG24 is a kinematic Fourier identity. Expanding the three lattice spins in a finite Fourier basis, with the shifts inside the chosen array or with the usual periodic convention, gives
\[
\sum_z h(z)\sigma_z\sigma_{z+e}\sigma_{z+f}
=\text{const.}\sum_{k_1,k_2,k_3}
\widehat h(-(k_1+k_2+k_3))
e^{i(k_2\cdot e+k_3\cdot f)}
\widehat\sigma(k_1)\widehat\sigma(k_2)\widehat\sigma(k_3).
\tag{RG12}
\]
The phase has modulus one. A filter depending only on \(k_1+k_2+k_3\) gives the same value to all triples with the same total momentum, including triples with arbitrarily large opposite relative momenta. This is sufficient for the stated limitation of a total-momentum smoothing bound. It is not a lower bound on the norm of a nonlinear composite and does not show that such a composite survives a scaling limit.

The complete original [local-odd-projection.md](../../critical-3d-ising-conformal-limit/work/local-odd-projection.md), blob 40cf3fb0a2a7ea00f7eb6ac4f6a7415c2bc98bdd, was read. Its finite parity surgery has insertion
\[
\Psi_F=\prod_{e\in F}t^{1-2\eta_e},\qquad
t^{|F|}\le\Psi_F\le t^{-|F|}.
\]
For a fixed odd Walsh sum \(O=\sum_A c_A\sigma_A\), its domination constant is
\[
K_O=\sum_A|c_A|t^{-|F_A|},\qquad
\partial F_A=A\triangle\{0\}.
\tag{RG13}
\]
The resulting direction-independent projection and normalized bulk identification are for each fixed local observable. The plane identification additionally uses its two-point power envelope. Subtracting the correctly determined spin projection removes that fixed composite at the spin normalization; an arbitrary Gaussian Wick subtraction need not do so.

The new [logarithmic-source-cardinality.md](logarithmic-source-cardinality.md) controls a finite remote source set in an original homogeneous current with explicit dependence on its cardinality. Its TV bound controls a bounded parity insertion only after its actual oscillation is included. For a Walsh combination, the coefficient-weighted insertion norm in RG13 must be retained. No uniform bound over growing support, polynomial degree, microscopic relative-frequency kernels or inverse Gram matrices follows from the cardinality theorem. This confirms the source and norm boundaries stated after SG24.

The immutable sources used in this review are listed below. Peer and older source blobs are at the initial main; the last row is the new cardinality manuscript from this continuation, pinned independently of that baseline.

| Source | Git blob | Scope read and used |
|---|---|---|
| Peer 3.3.2 [full-current-boundary-source.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/full-current-boundary-source.md) | c409a10e3dc66e9f5a43d6a271b9a6dbdec89108 | Complete source, direct reconstruction of CP7–CP15 for the different crossing-parity statistic |
| Original [markov-non-gaussian-route.md](../../critical-3d-ising-conformal-limit/work/markov-non-gaussian-route.md) | 695c16a17507d62f26aa7a051770ab11c870bdd8 | Complete source; finite regression and Gaussian fixed-Gram quantifiers used here |
| Original [local-odd-projection.md](../../critical-3d-ising-conformal-limit/work/local-odd-projection.md) | 40cf3fb0a2a7ea00f7eb6ac4f6a7415c2bc98bdd | Complete source, including parity insertion norms, unconditional bulk and conditional plane conclusions |
| Peer 3.3.5 [boundary-markov-audit.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/boundary-markov-audit.md) | 30b07e0fd667ed3e5c380d9efa891b7e60b025d0 | Sections 1–4.6 for exact finite locality, decoder and volume/mesh quantifiers; its literature theorem chain was not re-audited for this finite proof |
| Peer 3.3.5 [plane-trace.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/plane-trace.md) | 85c4847484ba2473271f08ded4e16c8fd7ce9fbd | Complete source, preserving the additional all-scale power upper-bound hypothesis |
| Own [logarithmic-source-cardinality.md](logarithmic-source-cardinality.md) | b964a223878dfb7cbfdf886f0ae898a0207956e2 | Complete author manuscript independently reviewed in the preceding batch; only its stated local-law scope is used here |

The supplied scratch copy of the CP source had one appended final LF. Removing that scratch-only byte reproduced the exact 12,272-byte remote blob in the table. Peer source files were not changed. The initial scratch derivation was reviewed before the final author file; the final file's additional SG4a–SG4b was then independently reconstructed in full. This review's acceptance is pinned to the exact final author bytes identified at the beginning.

The source-partition gluing and its application of the existing plaquette orbit mechanism are credited as in the author manuscript. The marked-total-contact result SG15–SG23a is reserved for the separate review named at the beginning. Neither review's existence substitutes for the mathematical scope checked here. No mathematical executable, finite graph enumeration, numerical current truncation, simulation or automated proof claim was used. Hashing and display inspection identify the artifacts only.
