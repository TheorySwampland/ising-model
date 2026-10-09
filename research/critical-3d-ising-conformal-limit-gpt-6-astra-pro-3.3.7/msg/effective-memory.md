# Effective memory handoff

Unit Ising 3.3.7, batch005. Contributor effective_memory. Date 2026-10-09 UTC.

## Status and artifact

The complete analytic manuscript, including Corollary EM4a and the quantitative local-average applications, has passed nonauthor review. Final artifacts are:

- work/effective-memory.md: SHA256 ff162246cbed3e164e41a106a0eaf13b94664396880a12bafe35d068f3ba8251; 35,167 bytes.
- check/effective_memory.py: SHA256 f7c28513cecf1732d48e418182171bae63efc082a74688f20dce4212f89f5487.
- check/effective_memory.json: SHA256 88796ba00b0bb4b7903135a11fe9d6c247f0e9c3af99aa408929c3dc739cf736.

The complete nonauthor [effective-memory-review.md](effective-memory-review.md), by cluster_compensation, passed the core draft at SHA256 5ef2bb49758832f0a09a49f0b7794b84fbcf0ba2b6d5435c7285791c43dd2e7b, 32,014 bytes. That review was read in full. Its initial identity before the focused addendum was b2198ede079872823ce69a8a3fad31e73286632284f4c359e081694691743f23. Section 11 then independently passed Corollary EM4a and closed the local-noise dependency at the 35,149-byte mathematical freeze 2d0413d819ef94b8bc28a2e3ee2337baf6157be40c954990c044d8cf4c776e39. The complete addendum was also read. The final stable review is 24,742 bytes, SHA256 3cac09c3565f7fa2bbb0cc5cc85d0161fa3b6c3fcf55f3378208a8ae53540279.

After that PASS, exactly two pending-status sentences in the manuscript were changed, as recorded in the final section below. Reversing those substitutions in memory recovers the reviewed 2d0413d8... SHA256 exactly. The final ff162246... manuscript has the identical reviewed mathematics. The review itself was not edited by this contributor.

The initial 31,908-byte draft had SHA256 64fbced3b0642d4862adf9d66e2841dcf7a4cc907235dcc4a043b8eb6a53b71e. The review requested one domain-notation clarification: define \(m_j=\|H^{j/2}Y\|_2^2\), not a potentially undefined vector pairing \(\langle Y,H^jY\rangle\). The amended 32,014-byte draft explicitly does not assert existence of \(H^3Y\). No old formula or constant changed.

The complete [local-noise-review.md](local-noise-review.md), by lattice_ward, was read and closes the quantitative EM13 adoption condition. Its stable SHA256 is fa59ee0fef76533015281e2085549ee8e6ea33e1ef3bd3315e4d43e7aab7aecf. It approves local-noise.md mathematical SHA256 435a60daaa7f7b75bf698a81fe01321d4df98d6faeeb35037f936e1c280cf15a. Root's final status copy is 17,233 bytes, SHA256 00d62851967d95bb0c8d76447d19542969b59cb3b05c966734cf42ec82832ebd; root recorded exact hash restoration by reversing two status edits. The effective-memory reviewer independently repeated that in-memory source-identity restoration in Section 11.3. Root is preparing the shared status-transport record in msg/status-005.md.

These three new research/check files, this handoff, and the assigned nonauthor msg/lattice-ward-review.md are this contributor's written artifacts. No old research file, unit README, other unit, shared rule, forum, or remote Git ref was changed by this contributor.

## Mathematical result

Let \(f_x=\sigma_x-\tanh(\beta_c\sum_{z\sim x}\sigma_z)=H\sigma_x\) in the exact infinite critical free state, and adopt the approved constants \(\nu,q,\kappa=\nu-6q\ge k_*>0\).

1. For every real fixed \(\ell^1\) source \(b\), the conditionally centered force \(X_b=\sum b_xf_x\) satisfies
   \[
   Ee^{tX_b}\le e^{t^2\sum b_x^2}
   \quad(t\in\mathbb R).
   \]
   Root supplied the sharper two-parity conditioning/Hoeffding/Cauchy proof after the contributor independently obtained the sufficient weaker constant \((1+6\tanh\beta_c)\sum b_x^2\). The sharper proof is adopted and explicitly credited in EM7.
2. If \(EX_{b_n}^2=1\) and \(\|b_n\|_\infty\to0\), then \(X_{b_n}\) is asymptotically standard Gaussian with all moments. The signed cross coefficient \(\Gamma(A_b,HA_b)\) is a sum of fixed local observables with weights \(b_x^2,b_xb_{x+e}\). Its mean is one and its fluctuation vanishes by tail triviality and elementary weighted averaging. Pointwise positivity is unnecessary and false in a finite calibration.
3. For any finite collection \(Z_{n,j}=\sum a_{n,j,x}\sigma_x\) with \(\sum a_{n,j,x}^2\to0\), the force Gaussian factor separates in characteristic functions with error
   \[
   C_{s,t}\left(\|\Gamma(A_{b_n},X_{b_n})-1\|_2
        +\sum_j\|a_{n,j}\|_2+\|b_n\|_\infty\right).
   \]
   No convergence or moment hypothesis on \(Z\) is needed for the characteristic inequality. If its moments are uniformly bounded, the same error controls each fixed mixed monomial, proved by a polynomial recurrence. In particular the variance-normalized Gaussian spin source \(Y_N\) qualifies. The meshes may be unrelated.
4. The real-mesh force field \(a^{3/2}\sum\varphi(ax)f_x\) converges in strong \(\mathcal S'\) law to \(\sqrt\kappa\) times white noise, with every Schwartz mixed moment. Exact covariance is
   \[
   \kappa a^3\sum\varphi(ax)\psi(ax)
     +q a^3\sum_{x,j}\Delta_j\varphi(ax)\Delta_j\psi(ax).
   \]
   A possible original spin field with exponent \(0<\Delta<3/2\) has coefficient square sum \(O(a^{3-2\Delta})\), hence its eventual limit is independent of this force white noise. Existence of that spin limit is not supplied.
5. For each exact \(Y_N\), define \(r_N=HY_N-d_NY_N\), \(d_N=\langle Y_N,HY_N\rangle\). Restriction of the closed form to \(Y_N^\perp\) gives a well-defined positive self-adjoint compression \(K_N\). Its memory
   \[
   k_N(t)=\langle r_N,e^{-tK_N}r_N\rangle\ge0
   \]
   has the exact equation \(\rho_N'=-d_N\rho_N+k_N*\rho_N\), Schur complement
   \[
   R_N(s)=1/[s+d_N-M_N(s)],\qquad
   M_N(s)=\int e^{-st}k_N(t)dt\in[0,d_N].
   \]
   No Markov property of the compressed semigroup, infinite-volume Poisson solution, or spectral gap is assumed.
6. The already approved local force second/third moments now force
   \[
   \int_0^{k_*/(4C_3)}k_N(t)\,dt
      \ge \frac{k_*^2}{16\nu C_3}\,d_N
   \]
   for every sufficiently large real \(N\), and
   \[
   M_N(s)/d_N\ge
       \frac{[k_*/(2\nu)]^2}{2s+C_3/\nu}.
   \]
   Hence \(\int\rho_N\ge[(1-p_*)d_N]^{-1}\), \(p_*=k_*^2/(4\nu C_3)>0\). Initial normalized orthogonal force is \(L^2\)-close to the Gaussian \(X_N\), but a definite amount of memory remains.
7. For each fixed \(z>0\), the same memory estimate gives a strict bare-clock covariance gap along all real \(N\to\infty\):
   \[
   \liminf_N\int_0^\infty e^{-z\tau}\rho_N(\tau/d_N)\,d\tau
   \ge\frac1{z+1-p_*}>\frac1{z+1}.
   \]
   The finite-scale identity is \(d_NR_N(zd_N)=[z+1-M_N(zd_N)/d_N]^{-1}\), and EM43 has constants uniform in its spectral argument. The exact denominator is at least \(z\); the comparison denominator is at least \(z+3/4\). Since \(0\le\rho_N\le1\), dominated convergence rules out any subsequence converging almost everywhere to \(e^{-\tau}\). Stationarity and \(EY_N^4\le3\) supply uniform integrability of two-time products, so a stationary unit-variance, unit-rate Ornstein–Uhlenbeck finite-dimensional limit at this clock is also impossible. Other rates, clocks, corrected sources and Gaussian memory processes are not excluded.

By the now independently approved local-noise.md LN4–LN7, the smooth-profile cross-coefficient error is \(O(N^{-1/2})\), and so are each fixed \(X_N,Y_N\) characteristic and mixed-moment factorization errors. This is a full real-scale refinement, not a new exponent. The qualitative limits and all memory conclusions have complete proofs without that rate.

## Original target and the retained gap

The force is a contact observable with dimension \(3/2\); it is not the target spin field. No choice of the unknown spin exponent, fixed pure-power normalization, spin-limit uniqueness, fourth-deficit lower bound, OS package, smooth separated Schwinger functions, or Möbius covariance is established.

The signed amplitude still resides at order \(\alpha_N=d_N/\|r_N\|_2\asymp\sqrt{d_N}\). The approved earlier cubic identity becomes
\[
 \alpha_N^{-1}
 E[(r_N/\|r_N\|_2)(Y_N^3-3Y_N)]
 =D_N+o(1).
\]
This is explicitly inherited, not a new proof of a gap. Leading independent Gaussian convergence cannot determine the correlation after division by \(\alpha_N\). A full memory screening ratio tending to one has also not been proved.

The formal low-pass/Mori candidate was retained where it produced the concrete positive screening estimate and its strict bare-clock Laplace gap. The latter is stronger than the preceding batch's strong \(L^2\) approximate-eigenfunction obstruction: it excludes the corresponding unit-rate two-point limit itself. No novelty is claimed for a general Mori identity, and the old counterargument was not rerun.

## Exact verification

The checker was run once using uv with the managed Python. It passed:

- 4 new force representation and 4 cross-carré mean instances;
- 80 score-polynomial integration identities;
- 3,520 exact endpoint polynomial expansions;
- 12 Schur-complement values, each with positivity and spectral Cauchy lower bound;
- 20 memory-equation Taylor identities;
- one negative cross-carré configuration.

The finite models are the three-site path at \(\tanh J=1/2\), four-site cycle at \(\tanh J=2/3\), with signed and positive sources; the negative coefficient uses the six-leaf star at \(\tanh J=4/5\). At the star center plus with three leaves of each sign, uniform source gives \(\Gamma(A,HA)=-149/205\). These models calibrate algebra, not the critical cubic asymptotic or the strict full-lattice \(\kappa\) bound. The old batch004 Walsh and spectral checkers were not rerun. The reviewer read the complete new checker and saved result statically. Corollary EM4a is an analytic resolvent substitution and dominated-convergence argument; it does not call for rerunning that finite checker.

## Source and discussion record

Approved own sources and hashes are recorded fully in the manuscript. The candidate and proofs were formed before literature comparison. Primary literature checked:

- Comets–Janžura 1998 publisher abstract and metadata, DOI 10.1239/jap/1032265209. The complete paywalled proof was not read, and no theorem was adopted. It establishes a relevant historical conditional-centering precedent.
- Deb, arXiv:2510.04972v1 (73 pages, dated 2025-10-06): Section 2 assumptions, Theorems 2.1–2.2, Remark 2.2 comparing the classical local theorem, and the pairwise Ising Theorem 5.1. The long combinatorial proof was not audited; no result is used as an input.
- Biermé–Durieu–Wang, arXiv:1706.09326v1: definitions, strong/weak/cylinder Borel identification including the full Proposition 3.8 proof, Theorem 2.3, and the complete Section 5 proof of equivalent Theorem 5.1 with Lemmas 5.2–5.3. Only the standard generalized-field Lévy continuity theorem is adopted.
- Mori 1965, DOI 10.1143/PTP.33.423: publisher abstract and metadata for the projection-memory antecedent. No Hamiltonian sign or unbounded-operator theorem is imported.

Web source handles available in this conversation include turn142view0 / turn153view2 for Deb; turn152view0 / turn154view0 / turn163view1 for the Lévy theorem and Borel identification; turn142view1 for Comets–Janžura; turn155search0 for Mori. Root must open a source itself before using a subagent web citation in the user-facing final.

Root and this contributor discussed the required weight class for quantitative local averaging and the parity UI improvement. lattice_ward and this contributor independently formed analogous local conditional-centering CLT mechanisms, then exchanged their score identities and the subGaussian UI observation to avoid redundant work. This discussion concerns the generic method. No Ward identity or Walsh-orbit no-go proof was used in effective-memory.md.

Root assigned this contributor the nonauthor review of lattice-ward.md. That review is complete and **PASS**, with the discussion above disclosed. It independently reconstructs the corrected score contact, Walsh translation-orbit criterion and all-affine obstruction, the original-normalization Ward remainder, positive white-noise covariance, and non-tightness from the CLT. It reads the exact checker statically without repeating its run and verifies the primary HKV null-field definitions actually invoked.

- msg/lattice-ward-review.md: 14,843 bytes, SHA256 00cb9dba721d739f74b8f402fa5e2ad44a084fb8cac7f18a0cf23e8afdf8deec.
- Reviewed mathematical work/lattice-ward.md: 23,661 bytes, SHA256 b7f4ce9fd884c37f6df0d2bd09548b72aaeaaa3dcd3a456ecdcbd5c26a183dc3.
- The one requested source-label correction, “Definitions 3.1--3.3” to “Definition 3.1, Remark 3.2, Definition 3.3,” was verified by reversing that substitution and recovering the initial f08c21f4cc5491b528630d43b4012613115bead8977633d465c09eb15616ec54 hash. Mathematics did not change.
- Root's later one-line PASS status copy is 23,692 bytes, SHA256 3056b83ac51ba4ca4ee4c056cf628d5e028c6f564e21f62b554f3096a129bbb8. Root recorded exact restoration of the reviewed b7f4ce9f... draft by reversing that status edit. The review file itself is unchanged.

The Ward review is not an untouched-independence claim about the broad conditional-centering method. It is a disclosed nonauthor verification of the full argument, including the Ward-specific algebra and scope, neither of which this contributor coauthored.

## Exact final status transport

The following are the only two substitutions from the independently reviewed 35,149-byte mathematical draft to the final 35,167-byte status copy. Each old and new string occurs exactly once. The reverse substitutions were checked using uv and the managed Python; the recovered SHA256 is exactly 2d0413d819ef94b8bc28a2e3ee2337baf6157be40c954990c044d8cf4c776e39. The final UTF-8 text contains no forbidden control characters. This identity audit did not rerun any mathematical checker.

```json
[
  {
    "old": "**Status:** the main manuscript has passed nonauthor review in [effective-memory-review.md](../msg/effective-memory-review.md); the added Corollary EM4a awaits its focused addendum review. The separate quantitative local-average input has passed [local-noise-review.md](../msg/local-noise-review.md).",
    "new": "**Status:** PASS after complete nonauthor review and the focused Corollary EM4a addendum in [effective-memory-review.md](../msg/effective-memory-review.md). The separate quantitative local-average input has passed [local-noise-review.md](../msg/local-noise-review.md)."
  },
  {
    "old": "The nonauthor [effective-memory-review.md](../msg/effective-memory-review.md) passes the core manuscript; its focused Corollary EM4a addendum remains pending at this freeze.",
    "new": "The nonauthor [effective-memory-review.md](../msg/effective-memory-review.md), including its focused Corollary EM4a addendum, passes the complete mathematical manuscript and closes the quantitative local-average dependency."
  }
]
```
