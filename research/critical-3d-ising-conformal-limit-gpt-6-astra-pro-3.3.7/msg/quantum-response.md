# Quantum response route: handoff

Ising 3.3.7, batch 003. Pinned snapshot dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef. Full proofs and source scope are in [work/quantum-response.md](../work/quantum-response.md).

## Established

1. On every finite zero-field ferromagnetic graph whose positive-coupling support is connected, the heat-bath gap is simple and has a strictly increasing, odd eigenfunction \(\psi\), invariant under coupling-preserving graph automorphisms. The marked operator of batch 002 supplies a direct Perron–Frobenius proof. Each coefficient
   \[
   b_i=E[\sigma_i\psi]=\lambda_1^{-1}E[v_i\delta_i\psi]>0.
   \]
   Therefore every nonzero nonnegative variance-one linear source \(Y\) has a strictly positive gap atom \(\alpha_Y^2\), and
   \[
   e^{\lambda_1t}\mathbb Q_Y(\mathcal T>t)\longrightarrow\alpha_Y^2.
   \]
   No lower bound on \(\alpha_Y\) uniform in the graph size is proved.

2. For a homogeneous Ising path of length \(n\) attached at one endpoint to any finite graph, put \(u=\tanh\beta\), \(\gamma=\tanh2\beta\), and \(0<\omega<1-\gamma\). Then the actual tip-spin spectral law satisfies
   \[
   \nu_{\rm tip}((0,\omega])\le q(\omega)^{2n},\qquad
   \mathbb Q_{\rm tip}(\mathcal T>t)\le q(\omega)^{2n}+e^{-\omega t},
   \]
   where
   \[
   q(\omega)=\frac{1-\omega-\sqrt{(1-\omega)^2-\gamma^2}}{\gamma}<1.
   \]
   The proof solves the degree-one endpoint condition exactly:
   \[
   r_n(\lambda)=q^n\frac{1-\kappa}{1-\kappa q^{2n}}\le q^n,
   \quad
   \kappa=\frac{1-\lambda-u/q}{1-\lambda-uq}\in[0,1).
   \]
   This factor cannot be replaced by a guessed interior recurrence solution.

3. At \(\beta=\beta_c\), attach that straight path to an actual free induced cubic box. Tracing out the path leaves exactly the free-box marginal. The critical finite-set shell criterion, followed by finite-volume Griffiths monotonicity and a magnetization Rayleigh quotient, gives the explicit bound \(\lambda_1\le144\tanh(\beta_c)/R\), uniformly over the pendant length. Choosing that length to be \(R\) makes the tip response mass at time \(1/\lambda_1\) exponentially small in \(R\). Every finite tip source still has strictly positive gap overlap by item 1. This finite-box strengthening uses the coordinator's shell argument in response-scales.md. The witness remains valid with a sufficiently small positive coefficient at every other vertex. It is a boundary-geometry obstruction, not a counterexample for the prescribed full-lattice Gaussian bulk probe.

## Inherited results and provenance

The 2025 Masaoka–Soejima–Watanabe theorem was read at the main proof and Appendices B/E/F. It gives a unit-clock periodic finite-volume gap upper bound \(C_d(\log L/L)^2\) for \(d\ge2\), finite \(\beta\ge\beta_c\); an exponent interpretation assumes that exponent exists. Its odd-torus use of two colors needs a harmless dimension-dependent constant repair. No printed explicit constant is imported.

The independent polynomial-filter idea overlaps the already proved
[unit 2 dynamic-block-corrector](https://github.com/TheorySwampland/ising-model/blob/dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef/research/critical-3d-ising-conformal-limit-2/msg/dynamic-block-corrector.md),
blob ac8e8df0931bf1ad1326946cf841ab0552e9ba9e. Its complete argument through equations (3)–(20), including the infinite Gibbs-space construction, was checked. It supplies
\[
 \mathbb Q_{f_N}(\mathcal T\le t)
 \le C\frac{\chi_{\lceil\sqrt{1+t}\rceil}}{\chi_{\lfloor N\rfloor}}
\]
for this unit's Gaussian positive source, using its existing variance bound and a fixed-source \(\ell^1\) truncation. No power envelope is needed for this susceptibility-ratio statement. This is explicitly inherited, not claimed as a new filtering theorem. Root is pursuing the separate good-scale consequence.

Qualitative monotone-gap eigenfunction principles are also inherited: Nacu, arXiv:math/0305056, Lemmas 3–4, and Salez, arXiv:2305.04688, Corollaries 1–2 were checked after the independent marked-space derivation. No literature-wide priority claim is made.

## Verification and limit

[check/quantum_response.py](../check/quantum_response.py) and
[check/quantum_response.json](../check/quantum_response.json) pass 144 exact rational recurrence cases, two actual finite principal-mode checks, and three cube-plus-pendant spectral checks. The latter are numerical corroboration with explicit residuals, not critical-coupling estimates or analytic proofs.

The remaining original-model task is quantitative source mass or configuration-dependent gradient control for the actual growing bulk probe, especially its covariance with \(Y_N^2\). Positive overlap at each finite volume and a small global gap do not supply that estimate. No non-Gaussianity, full field limit or Möbius covariance is claimed. No remote mutation or commit was performed.
