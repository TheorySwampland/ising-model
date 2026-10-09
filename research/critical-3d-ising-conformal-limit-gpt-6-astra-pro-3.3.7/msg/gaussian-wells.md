# Gaussian–Wells branch handoff — batch 008

Unit **Ising 3.3.7**. Author **root / Lacia**. Date **2026-10-09 UTC**.
Author freeze **08:02:55 UTC**. This is a complete proof handoff, awaiting a
nonparticipant review; author calibration is not an independent PASS.

## 1. The concrete outcome

The proof is [work/gaussian-wells.md](../work/gaussian-wells.md), GW1–GW38.
It establishes the exact all-real-parameter one-site comparison
\[
 |x|^t e^{-qx^2/2}\,dx/Z
 \preceq_{\rm W}\operatorname{Law}
 \left(\sqrt{t/q}\,\varepsilon+q^{-1/2}Z\right).
\]
The Gaussian and sign are independent at the a priori level.
The comparison is at equal one-site variance \((t+1)/q\);
its amplitude threshold is exact.

The proof controls every mixed Wells moment, including unequal odd
indices, through the noncentral Gamma cone
\[
 E(U-V)^r(U+V)^\ell(UV)^p\ge0.
\]
The positive finite mixture after multiplication by \((UV)^p\) is the
essential step. Positivity of odd moments of \(U-V\) alone is not used
as a substitute.

At \(q=t+6\beta\), integrating the comparison Gaussian field gives
the exact ordinary finite pair Ising couplings
\[
 K_H=tJ_H(qI-J_H)^{-1},
 \qquad J_H=\beta A_H,
\]
with the diagonal ignored. They obey
\[
 K_H^{\rm off}\le J_H+\Delta_H,\qquad
 \sup_x\sum_y(\Delta_H)_{xy}\le36\beta^2/(t+6\beta).
\]
A finite maximum-row susceptibility Riccati estimate, proved with the
standard four-point current inequality, pays the perturbation against
the actual original subcritical susceptibility \(\chi_\beta\).

For each fixed \(\beta<\beta_c\), every sufficiently large real \(t\)
therefore obeys a uniform finite-volume all-source Gaussian MGF bound
and, in particular, an all-field pressure bound
\[
 |H|^{-1}\log E e^{h\sum_H\phi_x}
 \le \frac{h^2}{2}\left[
 \frac1t+\frac{t+6\beta}{t}
 \frac{\chi_\beta}{1-36\beta^2\chi_\beta/(t+6\beta)}\right].
\]
This pressure bound and the actual RP31 pressure/magnetic identity
give \(m_{\rm sp}(t,\beta)=0\). Together with the RP lower comparison,
\[
 \beta_{\rm sp}(t)\longrightarrow\beta_c .
\]
A two-sided squeeze additionally gives
\(\chi_{\rm rad}(t,\beta)=\chi_\beta+O_\beta(t^{-1})\) at every fixed
strictly subcritical coupling. It is not uniform near \(\beta_c\).

## 2. Frozen identities

| Artifact | Bytes | SHA256 | Git blob |
|---|---:|---|---|
| work/gaussian-wells.md | 26363 | 459be61e0e2f40f336b33d3c2c27769931d805f5c7c00ab7c66a3927a2c9f71f | 7c07936884c3886826403f28cd5f2f535b5981fd |
| check/gaussian_wells.py | 10042 | 6410d8029c73f671274abf7c7e6194293385c62b8a7bdf714860fb79ee6e835d | 4bf4791fbb60e4dcf34473809428d7db73f089a1 |
| check/gaussian_wells.json | 1765 | 8f0a090c35129678e368b4906e0e52f616d44c20966fecb864bf6ef1b536d7c5 | 1b55de43b4e66fc054091d401ea183c4391a102d |
| check/gaussian_wells-first-run.json | 9532 | bb432bcb16e6179b405dd35c4dbc194ecb75088df5b5cf06f21b3eded743bc94 | e7bad2cad264995fa18200a7e0a702e0e99fd3bb |

This handoff does not assert its own self-hash. The batch manifest binds
its final bytes. No old unit file or other unit was changed while
developing this branch.

## 3. Same-batch proof dependency and contribution boundary

The exact RP text used by this author is:

- work/radial-phase.md, **42063 bytes**,
  SHA256 **677dda94655e9ad31ec0b9c9c7cd741421cb8a405e250bd0063d4362a617d242**,
  blob **f32b8eb45ab8e253c9229f15a6eac0782b6c4221**.
- msg/radial-phase.md, **18079 bytes**,
  SHA256 **938d2b63b06d3eba52ca2370ddef0b60267ec0654cac49993d1998145799e973**,
  blob **f69cff5731af8139211413abf41fadabd9c6e41b**.

Root read the complete current RP proof, in two nontruncated sections,
after its two-character RP10 typography repair. Root specifically checked
the local moment/GKS exhaustion, the pressure proof and RP31, the fixed
reference field rescaling RP32–RP34, the full lower comparison and
integrability proof RP35–RP40, and the stated phase boundary limitations.
These supply GW36, the threshold convention, GW13, and the lower
susceptibility comparison in GW37. RP's FSS result is not a premise of
the new upper-envelope algebra; it supplies, within RP, the useful
uniform nonempty phase-boundary interval.

The root and RP author had shared some earlier one-site/Ward ideas.
Thus this root read is not a nonparticipant review of RP. Its independent
review is assigned to massive_curvature008 and remains separately
identified. That reviewer reported the two-character repair and no
mathematical defect before completing its written record.

The history of GW is:

1. RP independently obtained the canonical Gamma-square Bernoulli
   lower comparison and the magnetic upper threshold limit.
2. Root explored an upper comparison retaining a Gaussian noise
   component, derived the noncentral/central Gamma joint cumulants,
   the power-tilt mixture, and the all-index Wells implication.
3. The RP author received that candidate and independently checked
   the displayed mixed coefficients and mixture algebra. The author
   warned that free zero-field susceptibility alone would not
   automatically exclude a first-order magnetic branch in this
   non-Lee–Yang family.
4. Root completed the exact latent Gaussian integration and the
   finite Ising perturbation argument, then used the all-field
   pressure estimate to resolve that concern. Root added the
   explicit susceptibility squeeze.
5. This contribution and cross-check are disclosed. Neither root
   nor radial_phase008 can count as an independent nonparticipant
   reviewer of GW.

The assigned independent reviewer should verify the complete GW text
and its actual dependencies. Reviewing RP does not by itself certify
the new GW upper comparison.

## 4. Primary sources and actual reading

### Madrid–Simon–Wells

J. Madrid, B. Simon and D. R. Wells, *Comparison of Ising Models Under
Change of Apriori Measure*, arXiv:2201.10128v1, submitted 25 January
2022; manuscript date 26 January 2022.

Primary PDF: <https://arxiv.org/pdf/2201.10128>.
Primary HTML: <https://arxiv.org/html/2201.10128v1>.

The explicit v1 PDF URL initially returned a retrieval error. Opening
the PDF linked by the official abstract succeeded and its header
identified v1. Root read the complete Ginibre/Wells algebra of Section 2,
the entire comparison-criterion proof in Section 3, and Section 4
through Proposition 4.1. Root does not claim a complete read of the
later spin/sphere examples or majorization appendix.

The classical doubled-variable comparison is credited. The paper's
compact-support statement is not applied unchanged to the current
unbounded law. GW22–GW24 give the exact Gaussian-tail domination needed
for the positive coefficient expansion. The noncentral upper-envelope
criterion and its application are proved in the new manuscript;
no theorem concerning that specific pair of laws is attributed to MSW.

### Duminil-Copin–Tassion

H. Duminil-Copin and V. Tassion, *A new proof of the sharpness of the
phase transition for Bernoulli percolation and the Ising model*.

Primary PDF: <https://arxiv.org/pdf/1502.03050>.
Returned header: **arXiv:1502.03050v3, 21 January 2018**;
manuscript date **23 January 2018**.

New actual scope: Ising model and field-limit conventions, Theorem
2.1(2), Section 2.3 current/backbone setup, and Section 2.5 through
the complete modified-Simon proof and the finite-susceptibility
conclusion. The formerly adopted threshold equality and critical
finite-set criterion remain attached to source-002/source-003.
This is not a new full reading of Section 2.4, ABF87, AF86, or the
entire historical sharpness proof chain.

Only qualitative finiteness of the original plus susceptibility at
each fixed subcritical coupling is adopted. Couplings are matched to
the unordered-edge convention of GW6/RP2; no normalization-sensitive
numerical threshold from a differently printed Hamiltonian is imported.
There is no susceptibility exponent or near-critical rate input.

### Finite currents and unused source retrieval

GW29–GW33 supply a self-contained finite edge-copy proof of the
specific switching/pairing inequality and perturbation bound. The
switching mechanism and Gaussian pairing majorant are classical;
the new statement is their use after the Gaussian–Bernoulli
comparison produces GW27.

A source lookup also recovered Lebowitz's six-page 1974
*GHS and other inequalities* from the author's archived Rutgers URL:
<https://cmsr.rutgers.edu/images/people/lebowitz_joel/publications-archived/jll.pub_101.pdf>.
The currently unarchived URL returned 404. The available extracted
formulas were incomplete, so no new GHS premise is adopted from
that retrieval. The proof uses zero-field finite currents and an
all-field MGF bound instead.

## 5. Checker history, with the dependency failure retained

The new checker contains exact rational comparisons of Gaussian-square
moments against noncentral Gamma cumulants, direct Wells mixed moments,
the unequal-index cone identity, the positive derivative-mixture
formula, power-tilted mixed moments, matched variance/fourth cumulants,
and threshold-violation witnesses. It also checks rational finite
resolvent/Schur identities and the exact perturbation row budget.

There were **two program invocations with nonoverlapping mathematical
stages**:

- The first invocation completed scalar_checks and then stopped at
  the matrix stage's optional SymPy import. The observed error was
  ModuleNotFoundError: No module named 'sympy'. No mathematical
  assertion failed. The full original source and traceback are
  preserved in check/gaussian_wells-first-run.json.
- The matrix code was replaced with standard-library Fraction
  arithmetic. The second invocation used
  --resume-matrix-from check/gaussian_wells-first-run.json.
  It verified that the exact scalar source prefix and initial
  source hash match the preserved first invocation, restored the
  statically counted completed scalar cases, and executed only
  the remaining matrix stage. It did not rerun the scalar checks.

The first program had not written a counts file before the missing
import. Its **16221 completed scalar cases** are therefore explicitly
code-derived counts from the fixed loops, with completion evidenced
by the traceback after scalar_checks returned. They are not claimed
to have been printed by that first program. The exact first execution
timestamp was not captured and is not invented; the first-run record
was saved at **08:01:09.613843 UTC**.

The resumed final record was written at
**2026-10-09T08:02:11.056611+00:00**, Python **3.12.14**, PASS.
It contains the following combined coverage:

| Exact check group | Cases |
|---|---:|
| Gaussian squares versus noncentral cumulants | 1368 |
| Direct Wells coefficients | 7200 |
| Unequal odd-index cone identities | 1800 |
| Positive derivative-mixture identities | 2520 |
| Power-tilted mixed-moment identities | 3240 |
| Matched second/fourth moments | 72 |
| Necessary threshold violation witnesses | 21 |
| Finite Schur/resolvent identities | 48 |
| Finite row-cost checks | 36 |
| Exact budget scalar identities | 18 |
| Total | 16323 |

The proof applies to arbitrary real parameters and all orders.
None of the finite checks proves that scope, an infinite-volume
passage, a rate of \(\chi_\beta\), or a conformal limit.
No old checker was run. Review should read the static final source,
the preserved first source, the verified prefix comparison, and both
records without repeating successful stages.

## 6. Candidate selection and failed shortcuts

A direct monotone-likelihood-ratio argument against the Gaussian
mixture was considered and rejected. For \(t>0\), the radial density
vanishes at zero whereas the Gaussian-mixture density is positive.
On the positive half-line the derivative of their log density ratio is
\[
 qa\tanh(qax)-t/x,
\]
which is negative near zero. It cannot be the increasing likelihood
ratio sufficient for the desired ordinary radial ordering. The
Wells mixed-moment cone succeeds through a different criterion.

A shifted half-normal radius would avoid mass near zero and can make
a simple radial ordering plausible. Its Gaussian integration remains
restricted to an orthant, however, so it did not give the ordinary
Ising pair model with a tractable perturbation budget. This candidate
was not adopted or presented as disproved.

The same-variance central Gamma ordering between different shape
parameters was also considered. Nonnegative odd difference moments
do not themselves cover unequal Wells indices; no unproved shape
ordering is used. GW18–GW20 close that missing part for the specific
noncentral Gaussian-mixture envelope.

The new phase result does not resolve the original critical problem:
the perturbation smallness criterion contains the original finite
subcritical \(\chi_\beta\). At \(\beta_c\), the susceptibility diverges.
Thus there is no unsupported claim that the new Gaussian bound holds
at the prescribed critical state.

## 7. Limits, source conditions, and next actionable work

- GW4 is a one-site all-order comparison, for \(t\ge0,q>0\).
- GW23 is a finite interacting comparison, requiring nonnegative
  pair couplings and fields and the strict stability margin \(q>B\).
- GW26 describes the comparison field only.
- GW9 is an actual radial zero-field bound, for all finite domains,
  real signed sources and complex scalar amplitudes, under the
  original subcritical susceptibility condition.
- GW11 concerns the magnetic threshold of the actual RP family.
  It is a limit through all positive real pinning strengths.
- GW38 keeps \(\beta<\beta_c\) fixed before \(t\to\infty\);
  it does not control the near-critical approach.
- No finite \(t\) is asserted to have a continuous or unique critical
  state at its magnetic boundary.

The next field-theoretic task is to exploit the located phase boundary
with a uniform response or remainder estimate on growing physical
sources. The independently investigated matching-current transfer
and massive second-response analysis remain complementary inputs,
not substitutions for such an estimate. All parts of the original
full critical conformal-limit target retain their explicit proof
obligations.

