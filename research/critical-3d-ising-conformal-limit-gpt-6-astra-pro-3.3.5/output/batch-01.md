# Batch 01: exact response and auxiliary Ward structure

Date: 2026-10-07. Original goal: [the complete fixed-model proposition](../input/problem.md). Status: rigorous preparatory progress and explicit obstructions; the non-Gaussian conformal full scaling limit remains unproved.

## Main advance

The metric-response route can now be investigated inside an exact continuous-variable representation of the original Ising model, with all first and second physical coupling derivatives checked. It does not require replacing the model by another member of a conjectured universality class. The same batch proves that raw local bond stress smears cannot supply the desired random-field construction: their characteristic functions force non-tightness. The appropriate unresolved task is therefore a renormalized insertion construction with explicit contact terms and Ward estimates.

## Established result

### Finite response and thermal contact

For a finite Ising graph and a fixed observable \(F\),

\[
D_hD_k\langle F\rangle
=\kappa(F,S_h,S_k)+\operatorname{Cov}(F,S_{hk}).
\]

Two coupling paths with identical tangents can have different second derivatives. The difference is an observable-dependent energy covariance and cannot be removed by an identity-operator subtraction. On the exactly enumerated free \(2^3\) cube at \(\beta=\log2/2\), two such paths give energy second derivatives \(-16384/1125\) and \(1792/375\), whose difference is \(4352/225=\operatorname{Var}(\mathcal E)\).

If, as an explicit unproved hypothesis, the true three-coupling critical set is a regular permutation-invariant \(C^2\) surface at the isotropic point, its graph is

\[
K=\beta_c\mathbf1+h+r(h)\mathbf1,
\quad\sum_i h_i=0,\quad
r(h)=\tfrac12c_{\rm crit}\|h\|^2+o(\|h\|^2).
\]

This identifies the form of the second-order thermal leakage, not its coefficient or the existence of the derivatives. Different finite-volume scalar level-set calibrations give different curvatures; neither is automatically the critical surface. Full proof and exact counterexample: [anisotropic-response.md](../work/anisotropic-response.md).

### Tensor access and local ambiguity

A cubic-equivariant first derivative from a uniform metric to three nearest-neighbor axis couplings accesses \(A_{1g}\oplus E_g\) and annihilates all \(T_{2g}\) shear directions. Explicit finite-range shear probes preserve the zero-source nearest-neighbor model, but their identification and normalization as stress remain unproved. Scalar descendants and higher-spin cubic components can mix with the same representation. The lattice improvement

\[
I_{ij}[L]=D_iD_jL-\delta_{ij}\sum_kD_k^2L
\]

has zero divergence and zero constant-source response but generally changes the trace. Uniform anisotropy and conservation cannot fix this ambiguity.

### Raw bond non-tightness

At any finite homogeneous \(\beta\), for an arbitrary signed finite bond sum \(S=\sum_e c_e\sigma_x\sigma_y\),

\[
\operatorname{Var}(S)\ge\operatorname{sech}^4(6\beta)\sum_e c_e^2.
\]

If the coefficients are uniformly bounded and \(\sum_e c_e^2\to\infty\), a separate conditional characteristic-function estimate proves that no deterministic centering produces a tight family. At stress normalization and a nonzero smooth source, this squared mass is of order \(a^{-3}\). The estimate works with positive and negative coefficients and therefore includes diagonal traceless stress candidates. The local DLR score has exact translation contacts, but an explicit four-spin coefficient proves it is not an exact finite-range stress divergence. Full proof: [ward-bridge.md](../work/ward-bridge.md).

### Exact auxiliary field and full distribution transfer

Let \(A\) be the nearest-neighbor adjacency operator, \(b>6\beta_c\), \(B=bI+\beta_c A\), \(m=b+6\beta_c\), and independently sample \(\zeta\sim N(0,B)\). Then

\[
\phi=B\sigma+\zeta
\]

has a smooth finite-volume density proportional to
\(\exp[-\frac12\phi^TB^{-1}\phi]\prod_x2\cosh\phi_x\). Its spin marginal is exactly the original Ising law. The inverse kernel has a uniform exponential tail. For

\[
Y_a(f)=\frac c m a^{3-\Delta}\sum_x\phi_x f(ax),
\]

the proof gives, for every fixed Schwartz \(f\) and finite \(p\),

\[
\|Y_a(f)-\Phi_a(f)\|_{L^p}
\le C_fa^{2-\Delta}+C_{p,f}a^{3/2-\Delta},
\]

and, in a fixed negative Hermite space,

\[
\mathbb E\|Y_a-\Phi_a\|_{-6}^2
\le C(a^{4-2\Delta}+a^{3-2\Delta}).
\]

Thus for \(\Delta<3/2\), including the entire target interval, either field family has a full law limit in \(\mathcal S'\) if and only if the other does, and their limiting laws agree. The all-moment transfer requires the corresponding uniform moment bounds, which the original full-moment claim would provide. Neither limit has been constructed by this equivalence. Full proof: [auxiliary-field.md](../work/auxiliary-field.md).

### Coupling derivatives survive the auxiliary representation

Write \(C=B^{-1}\), \(\psi=C\phi=\sigma+\eta\), \(\eta\sim N(0,C)\), and

\[
Q_h=\tfrac12(\psi^TB_h\psi-\operatorname{tr}(CB_h)).
\]

Then the exact conditional identities are

\[
\mathbb E[Q_h\mid\sigma]=S_h,
\qquad
\mathbb E[Q_hQ_k+Q_{hk}\mid\sigma]=S_hS_k+S_{hk},
\]

where \(Q_{hk}\) is the derivative at fixed \(\phi\), including the inverse-kernel and determinant terms. The conditional Gaussian covariance cancels exactly against this second derivative. Omitting it gives a strictly nonzero physical mixed-response error on a three-point chain. The arbitrary auxiliary parameter \(b\) also has a null first physical response but nonzero bare higher products; those cancel only with their contact terms. A Gaussian quadratic-form determinant bound proves non-tightness for these particular raw auxiliary scores as well. Full proof and independent countercheck: [auxiliary-response.md](../work/auxiliary-response.md), [review-auxiliary-response.md](../work/review-auxiliary-response.md).

### A legal continuous Ward identity with a visible residual

For every finite real matrix \(M\),

\[
W_M=(M\phi)\cdot(C\phi-\tanh\phi)-\operatorname{tr}M,
\qquad
\langle W_MF\rangle=\langle(M\phi)\cdot\nabla F\rangle.
\]

Products of linear auxiliary smears obey an exact derivation rule. A smooth geometric generator has only the test-discretization error \(O(a^{2-\Delta})\), conditional on the indicated moment bounds. The quadratic kernel commutes exactly with the uncut central-difference rotation generator, but the nonlinear potential need not do so. A four-site configuration gives a nonzero translation residual, and nearest-neighbor auxiliary increments have variance at least \(2(b-\beta_c)\). No microscopic smooth-field chain rule is available. Full proof: [auxiliary-ward.md](../work/auxiliary-ward.md).

## Verification

The finite response and bond manuscripts were reviewed independently by the research lead; the auxiliary representation and response were independently reviewed by another branch. The auxiliary Ward note received an independent review that clarified the \(\Delta<2\) generator-error range, explicit moment requirements, and the skew cutoff convention. The first correction about \(b\) distinguishes intermediate renormalization coefficients from final physical responses; the second replaces an unspecified distribution-space Slutsky invocation by a characteristic-functional proof with an explicit theorem. All corrections are in the main manuscripts.

Four standard-library Python checks use exact rational arithmetic or exact finite-stencil identities. They establish algebraic consistency and explicit counterexamples, not a critical extrapolation. Commands and the scope of each report are in [check/README.md](../check/README.md). Original source versions and their applicability are recorded in [input/literature.md](../input/literature.md); neighboring-unit comparisons are pinned in [input/neighbor-review.json](../input/neighbor-review.json).

## Open estimate

The next substantive step is to construct a source-calibrated, complete tensor insertion and control its Ward residual against macroscopic probes, including neighborhoods of collisions. The local trace/improvement estimate and the special-conformal large-distance cutoff estimate are separate requirements. The exact auxiliary representation makes these tests legitimate for the fixed model; it does not make their residuals small. Fixed exponent normalization, full-sequence limit and all moments, OS reconstruction, non-Gaussianity, and full Möbius covariance remain obligations of the original problem.
