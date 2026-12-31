# Read-only survey: Ising 3.3.6–3.3.9

Snapshot: TheorySwampland/ising-model main 66db65ab170ca7b90a0975f4200100c215edb10d.
Task: root is continuing Ising 3.3.5. This survey changes no repository file.
All URL below have base https://github.com/TheorySwampland/ising-model/blob/66db65ab170ca7b90a0975f4200100c215edb10d/.

## Original target

All four input/problem.md files have the same Git blob 30a1064c0386821a8a3653fa52eb0e8791b92a76. They require the prescribed critical nearest-neighbor zero-field free state on Z^3; fixed c>0 and Delta in (1/2,1); c a^(3-Delta) sum sigma_x f(ax); a limit on every positive real mesh with no extraction in S'; every real Schwartz mixed moment; a non-Gaussian probe; scalar OS including clustering; smooth separated kernels, exactly normalized Riesz two-point function, and full finite-image Mobius covariance including SCT.

None of the four units claims the complete joint proposition proved or disproved. The adaptive variance coordinates used by most results do not provide the fixed c and Delta.

## Reading depth

- Root AGENTS.md: complete, from parent local snapshot. AGENTS2 not opened.
- Each unit ENTRY.md, input/problem.md, input/README.md: complete pinned read.
- Each README: complete current-batch section read; historical tail only as returned/currently relevant.
- 3.3.6 output/batch-19.md: complete, blob 3794b2bda23f821c8d71d8e6cfb60199f3f6bda0.
- 3.3.7 output/batch-013.md: complete, blob 1cdd4297bc7f0642ae9df49cc1592b663570b097.
- 3.3.8 output/batch-14.md: complete after recovering display truncation, blob 761ec27527ad3d4f6e48ac6a5dfe29519c0ac43a.
- 3.3.9 output/batch-14.md: complete after recovering display truncation, blob 9b2b8c6ad78d2a88d75fda73aeb6878e5366fede.
- 3.3.7 work/aperture-four-source.md: complete AF1–AF40, Git blob 68b3d2b25ca79d05ca621799108ea1ebcde2562a. All elementary projection, cumulant, power-counting, Gaussian-score, Hermite, and Itô steps independently reconstructed here. H2/AP/BS ancestors were not newly independently audited.
- 3.3.7 work/review-aperture-four-source.md: complete final v2 review, Git blob 686cda4f3811d3c9ab79c10855bbc93c0e49050a. One prior v1 repair was nonzero vectors before division in AF34.
- 3.3.9 work/component-contact.md: complete CC1–CC39, Git blob 346c3ea2404ebf954a6e28aac260766700c41dd2. Factorial weights, conditional half-coupling identification, path count, parity transport, and finite-source absolute-continuity argument independently reconstructed. beta_c<51/200, ADCS m^+_c=0, and prior scale/limit contracts remain inherited; their primary proof chains not newly audited.
- 3.3.9 work/component-contact-review.md: complete, Git blob 8843993e5d0e4a5e4305b1d14b3bc86c030a7cff.
- No new mathematical program, simulation, or theorem certificate run. No original external paper was independently opened in this survey. Repository summaries of such papers are not promoted to fresh primary reads.

## Ising 3.3.6: strongest current result and gap

Latest batch 19: original Gaussian source w_R=e^{-|x|^2/(2R^2)}, C_R=E X_R^2, W_R=sum w_R, delta_R=(3C_R^2-E X_R^4)/(2 C_R^2).

Native nonlinear response NB compresses all exterior source mass into a free-sign exterior spin and preserves native missing edges. It has the exact difference
Delta C=(A_D+T_D)^2-(C_R-C_D^f)-(C_D^f-V_D^+),
with both subtractions nonnegative, and 0<=Delta C<=(A_D+T_D)^2. The actual nonlinear response satisfies
0<=Mhat(h)-M(h)<=h Delta C exp(Chat h^2/2).
At h=u/sqrt(C_R), the finite reciprocal-response certificate recovers
[delta_R/(1+u^2/2)-3epsilon exp((1+epsilon)u^2/2)/u^2]_+
where epsilon=Delta C/C_R. Choosing a finite radius using qualitative boundary magnetization decay recovers every fixed proportion below 1/(1+u^2/2) of the actual deficit, uniformly over ordinary domains retaining a fixed C_R fraction.

This is quantitative error control relative to an unknown deficit, not a positive limiting deficit. No effective growth rate for the chosen boundary radius and no fixed-ratio scale payment is available. Preserve the two nonnegative subtractions if using NB; the coarse plus-boundary bound can discard native geometry.

SEA identifies the original source-escape/attachment average with its susceptibility ratio. An actual degree-six fixed-coupling free-tree family preserves even the complete growing-source spin vector in TV while the FK attachment tends to zero. This disproves retention-only shortcuts but is not a critical cubic counterexample.

EA proves coefficient-two precision/fourth-deficit compensation for three sources at equal arc products on a cycle, with arbitrary nonnegative weights and observers, and a compatible cactus assembly. Unequal arc placement, a cubic precision hypothesis, and general source-count-independent coefficient two remain open (a previous physical many-source cycle counterexample survives).

Exact source:
research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/output/batch-19.md.
Proof navigation:
work/batch19-native-nonlinear-response.md;
work/batch19-source-escape-attachment.md;
work/batch19-three-source-sharpness.md.
Only report-level adoption in this survey.

## Ising 3.3.7: strongest current result and gap

Latest batch 013 has three distinct mechanisms.

1. Without H2, actual conditional two-hole influence is dominated by
Xi(r)=tanh(beta_c 1_{|r|_1=1}+2 arctanh(tanh^2(beta_c) S_H(r))).
If rho(A)=sup_i sum_{j!=i}Xi(j-i)<1, the original prediction capacity obeys
e_A(Y)<=(1-rho(A))^{-1} sum_i e_{ {i} }(Y).
The finite spectral gap and infinite conditional-tail passage are part of the manuscript. Sparse-hole scale consequences require unproved H2; no contiguous macroscopic-hole theorem.

2. Exact retained-three-pin formula (fully checked):
X=(sigma_z1,sigma_z2,sigma_z3), C=E XX^T, g=E XU,
R=U-(C^-1 g)^T X, q=(rho23,rho13,rho12).
The nonlinear prediction energy is
||E(R|X)||_2^2=kappa(R,X1,X2,X3)^2/(1-q^T C^-1 q).
Finite energy makes the denominator strictly positive. Linear screening kills repeated-label cumulants exactly. Under the explicit H2 two-point upper envelope and macroscopic pin separation, the screening error is O(a^(5Delta)), and normalized energy differs from original U4-density squared by O(a^(2Delta)). With three positive separated plane probes, sign and uniform pointwise bounds imply positive liminf of the normalized three-pin average iff positive liminf of the original signed mixed four-point amplitude. The actual positive lower bound is unpaid.

3. H2 plus a Gaussian bulk branch forces the actual finite-source full-plane conditional kernel to converge in law to N(G,V-C), G~N(0,C). The general rigidity mechanism is credited to Zheng–Zhou/Hardy; the unit supplies the actual Ising random-kernel compactness and likelihood transfer. Conditional covariance fluctuations must vanish and fixed conditional cumulants >=3 must vanish. A previously positive microscopic nonlinear predictor can be an extra Gaussian component hidden from every fixed smooth trace, so that positive energy alone does not exclude a Gaussian bulk.

Useful fully checked no-H2 interface AF32:
For finite original spins X, odd bounded U, g=E[XU], Y_t=sqrt(t)X+Z,
S_t(U)=E[U|Y_t]+t g^T E[X|Y_t]-sqrt(t)g^T Y_t.
Then for every t>0 and every deterministic d1,d2,d3,
E[S_t(U) product_r(d_r^T Y_t)]
=t^(3/2) kappa(U,d1^T X,d2^T X,d3^T X).
Proof: actual Gaussian-mixture density rho has score -y+sqrt(t)m_X; integrate by parts against the cubic polynomial; all noise pairings cancel. The real posterior denominator remains. This avoids a weak-strength Taylor passage entirely and retains the original local magnetic posterior. The hard-pin residual has the positive integral
||E[R|X]||^2=int_0^infinity E|Cov(R,X|F_s)|^2 ds.
Neither identity gives a lower bound by itself.

Potential new root direction: combine AF32 with the own3.3.5 true posterior Hessian/fourth-defect estimates at a physically good observation strength, using a cubic projection with separated physical supports. This would test the actual response rather than extrapolating a fixed-dimensional weak expansion. The missing step remains a lower bound or source-sensitive coercivity at that same good scale; no claimed completion.

Exact source:
research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/aperture-four-source.md (AF7, AF9, AF14–19, AF32–40);
work/review-aperture-four-source.md.
Conditional-rigidity and sparse-hole results are report-level in this survey:
work/positive-kernel.md and work/hole-geometry.md.

## Ising 3.3.8: strongest current result and gap

Latest batch 14 treats real finite noisy source vectors, actual history loss, thermal energy and ordered-temperature coupling.

For a fixed finite signed source vector dominated by one positive source of bounded variance, with absolute fourth deficit Delta_h, every fixed positive Gaussian noise produces matched-Gaussian forward and reverse KL at most K min(1,Delta_h)^2. Both have the same fourth-Hermite leading term
(1/48)||Sigma^{-1/2 tensor 4} K^(4)||_F^2+O(Delta_h^(5/2)).
When the positive envelope itself is observed, a matching quadratic lower bound is proved. Actual nonlinear posterior residual and relative Fisher energy satisfy the same quadratic upper scale. The signed dilation derivative retains the complete covariance drift; scalar entropy or finite Fisher energy does not select a joint limit.

Using own3.3.10's complete actual two-source query history K_h, including zero queries, the normalized positive-source fourth deficit is
Delta_N=3 L_N+epsilon_N,
L_N=E_nu[1-C_{N,K_h}], 0<=epsilon_N<=C(q_a^2+a^3), q_a=A_N/N^3.
Consequently fixed-noise KL in both directions is comparable to L_N^2 up to O(N^-2). A persistent history variance loss is now an exact nonGaussian-information target, but remains unproved. Deleted free Ising laws are not actual spin posteriors.

Original subcritical energy response obeys
[p''(beta)]^2<=C(1+partial_beta log chi_beta),
with an ell2 signed energy-source/Fourier matrix extension. Temperature integration is bounded by a logarithm of the susceptibility ratio; a critical truncated square integral has at most logarithmic growth. This does not give an unweighted finite endpoint square integral or a critical exponent.

For one fixed positive source, a compatible FK color coupling across any preset countable ordered temperature chain gives maximal constants 4 and 9 times endpoint variance difference. General signed sources need not be martingales; simultaneous martingales for all sites would freeze the law.

The HC window h C_N->0 preserves original cutoff-scale variance yet forces complete-susceptibility endpoints outside every fixed multiple of N:
P_beta(||X||_infty<=RN)<=6K R^2 h C_N.
At the usual full-susceptibility-volume normalization the entire field tends to zero in strong S', with every fixed Schwartz mixed moment. Fixed-beta volume CLT cannot be transported through this triangle without new uniform scale control.

All latest mathematical assertions here are report-level; primary proof and old source chains not independently rechecked in this survey.
Exact source:
research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/output/batch-14.md
(B14.2–14.20).
Proof navigation:
work/information-response-batch-14.md;
work/spectral-response-batch-14.md;
work/geometry-response-batch-14.md;
work/thermal-observation-escape-batch-14.md.

## Ising 3.3.9: strongest current result and gap

Latest batch 14. CC1–CC39 were fully checked.

For actual physical current n at summable nonnegative field b and finite physical source B:
R_b^B(n) proportional to w_J(n) (tanh b)^(partial n symmetric-difference B).
Given odd physical edges O, positive even support E_ev=xi\O with xi independent Bernoulli(1-sech J). At J<=beta_c<51/200 this probability is <1/30. Thus each even component has mean size <=31/25, and a length-r path probability <=(6/5)6^-r. All even components seeded in an O(N) window have radius O(log N) except O(N^-2), uniformly in the original source/response-root laws.

Given instead the complete positive support F, the actual conditional even set delta has weight
product_{e in delta} tanh(J_e/2) (tanh b)^(Theta symmetric-difference partial delta)
with Theta=partial F symmetric-difference B.
This is the half-coupling high-temperature source law, with the generally nonempty source denominator retained. A single-edge calibration proves source-free conditional domination false.

Finite even components only transport parity locally. Three odd-cardinality subsets of Theta in the same actual root component, pairwise separated from all remaining Theta by >2r, force three actual ghost-odd sites, up to the logarithmic bad-event error. The support-event probability under the true response-root law remains unknown. Conditional probability bounds pay explicit magnetic endpoint factors.

If the root-adjusted support source is a singleton, the half-coupling covariance row sum is <4. GHS and the exactly-one-ghost-occurrence denominator give
P(#ghost-odd in C_x>=3 | F)<=2 sum_{z in C_x}b_z^2.
Its normalized original contribution tends to zero whenever T_N^2=o(chi_N). Long paths or arbitrary Eulerian loop decorations therefore do not alone pay the desired amplitude.

At each fixed summable b and finite source, every complete single-current component is finite almost surely. Proof:
- vacuum current + independent Bernoulli(1-e^-J) equals critical free FK;
- inherited m_c^+=0 excludes infinite FK clusters;
- finite source currents are a finite-coordinate polynomially integrable reweighting and finite parity modification of vacuum;
- a summable field is a countable absolutely convergent mixture over all finite ghost records.
This does not extend to a union of two currents or nonzero infinite constant field. In a one-source root component, ghost-odd cardinality is positive odd, hence contact thresholds >=2 and >=3 are identical.

The newly adopted OIA certificate is only for the complete positive Gaussian source. For D_N=3-EY_N^4 and the actual response-root contact q_N(u),
q_N(u)<=(D_N u^2/3)(1+D_N u^2/6).
Hence a future fixed-u0 positive frequency q0 of the separated-support event gives
liminf D_N >= (3/u0^2)(sqrt(1+2q0)-1)>0.
OIA adoption and that conversion are report/review-level here, not full fresh OIA-source audit.

Other latest report-level results:
- true density-1/7 linear trace preserves the original candidate field; conditional noise contributes only O(chi_N^-1), leaving a collective magnetization response K_N(t) as the possible positive amplitude. Nonlinear conditional mean is not assigned Lee–Yang.
- actual magnetization/pressure ratio transfers across beta_c-beta<=K h at h->0, but the common amplitude is unknown. Linear M<=h chi substitution cannot validate its strict threshold because 6(beta_c-beta)chi_beta>=1.
- full susceptibility endpoints escape to at least N^(5/4) with probability >=5/8 in that common original-field window. This is a real endpoint probability, not a vanishing spectral atom; it gives no positive-field upper amplitude.

Exact source:
research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/component-contact.md;
work/component-contact-review.md;
output/batch-14.md.
Report-level remaining branches: work/trace-amplitude.md, work/magnetic-upper-input.md, work/thermal-endpoint.md.

## Useful failure boundary for the next batch

Do not treat any of the following as an unpaid promising lower bound after this snapshot:
- raw-current squared-mass certificate positivity: current 3.3.8 intake reports peer 3.3.3 MPC has proved this certificate decays (those peer primary proofs not read here);
- full-plane nonlinear predictor variance alone excluding Gaussian: current 3.3.7 PK explicitly accommodates it in a hidden Gaussian response;
- growing single-current diameter implying extra odd-source contact: CC32–33 block this on broad actual support classes;
- retained source spin law forcing FK attachment: 3.3.6 SEA gives an actual bounded-degree fixed-coupling tree obstruction;
- fixed-positive-noise information or finite Fisher energy alone implying joint law convergence: 3.3.8 has a fixed independent-Ising calibration with persistent rotating higher moments.

None of these is a counterexample to the original critical cubic joint proposition. They locate missing mechanisms rather than replace the original target.

