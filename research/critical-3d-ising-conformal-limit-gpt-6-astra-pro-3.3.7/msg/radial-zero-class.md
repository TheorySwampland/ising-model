# Handoff — radial zero class and the Hankel hierarchy, batch007

**Unit:** Ising 3.3.7. **Author:** root / Lacia.
**Proof:** [RZ1–RZ26](../work/radial-zero-class.md).
**Status:** complete author proof and one exact finite algebra check; awaiting
complete nonauthor review. The original problem remains **OPEN**.

## 1. What was attempted and obtained

The continuation question was whether the continuous radial interpolation from
the Gaussian endpoint to the same-coupling Ising endpoint could inherit Lee–Yang
positivity throughout its parameter range. The selected independent connection
was the Gamma moment law, the Kummer equation, Laguerre orthogonality, and
Hankel positivity of zero power sums.

For the scalar law

\[
 d\rho_{t,q}(x)\propto |x|^t e^{-qx^2/2}\,dx,\qquad t\ge0,\quad q>0,
\]

the complete proof shows:

1. Its MGF has only imaginary zeros **if and only if** \(t\in2\mathbb N_0\).
   At every other \(t>0\), infinitely many zeros lie off the imaginary axis.
2. This failure persists on each fixed finite graph with sufficiently small
   strictly positive ferromagnetic couplings, for a positive uniform source.
3. The off-axis zeros escape every compact set as \(t\) approaches an even
   integer, so fixed-order moments or bounded-source convergence can miss them.
4. Every excluded parameter has an exact finite cumulant certificate. If
   \(-F_t'/F_t=\sum_{k\ge1}A_k(t)w^{k-1}\), then

\[
 \det[A_{i+j+2}(t)]_{i,j=0}^{m-1}
 =C_m\prod_{n=0}^{m-1}[(t-2n)(t+2n+1)]^{m-n},\qquad C_m>0.
\]

For \(2k<t<2k+2\), the first negative determinant in this leading hierarchy
has size \(m=k+2\), using physical cumulants only through order \(4(k+2)\).
Every individual even cumulant still has the alternating sign. The finite
Hankel inequality supplies information the separate signs do not.

## 2. Complete proof map

| Tags | Content and checked normalization |
|---|---|
| RZ1–RZ3 | Gamma integral, all moments, ordinary Kummer MGF, direct ODE and transformation proof |
| RZ4–RZ6 | Exact classification; direct Rodrigues coefficients; every integration-by-parts boundary term; \(n\) simple positive polynomial roots |
| RZ7 | Derivative order \(k=\lfloor t/2\rfloor+1\); positive ordinary Kummer Beta integral; finitely many real zeros and no negative ones |
| RZ8–RZ10 | Elementary finite-zero factorization via Fourier coefficient bounds; ODE excludes both exponential-polynomial cases; infinitely many off-axis zeros |
| RZ11 | Uniform Gaussian domination on fixed graph/source compacts, positive-precision neighborhood, Rouché persistence |
| RZ12 | Joint local analyticity, continuation of simple real roots, zero counting and compact escape |
| RZ13–RZ15 | Riccati recurrence, degree and positivity, physical cumulants; exclusion of \(k=1\) because of the Gaussian variance |
| RZ16–RZ19 | Rank implies multiplicity, positive even and formal negative odd rank points, degree exhaustion, positive Vandermonde Gram value |
| RZ20–RZ22 | First negative leading determinant; physical scale factor; positive canonical product implies Hankel PSD; eighth-order identity |
| RZ23–RZ26 | Actual one-site GC/PT application; multivariate/sign/source boundaries; failures, retained direction, sources and review requirements |

The all-\(m\) determinant proof is an algebraic argument valid at arbitrary
matrix size. Its constant need not be guessed: evaluation at \(t=2m\)
determines a positive rational \(C_m\). The negative odd parameters are formal
values of polynomial identities; they do not define probability laws.

## 3. Contributor roles and independence

The agent radial_matching007 suggested the initial determinant

\[
 p_2p_4-p_3^2
 =\frac{t^2(t+1)^2(t-2)(t+3)}{18900q^6}.
\]

Root independently checked this from Gamma moments and developed the complete
all-order multiplicity/degree proof. The matching agent is therefore a
contributor; its review alone would not be a complete nonauthor review.

Root separately contributed the uniform Gaussian-variance-fraction mechanism
in RM. That branch is reviewed by radial_endpoint007, not root.
The agent radial_curvature007 has supplied no RZ derivation and is the proposed
complete nonauthor reviewer. Root has supplied no RC derivation and will review
RC. Scope suggestions and review assignments are not proof derivations.

No classical-paper novelty is claimed. Kummer transformations, Laguerre
orthogonality, and the classical zero behavior have historical sources. This
unit records complete proofs of the specialization and a concrete all-order
determinant derivation, with exact contributor roles.

## 4. Sources actually read

All three mandatory unit inputs and the root repository guide were completely
read during batch007 intake; initial remote head was
3b9e1c32f0f16780ef15d6362e03fcaba241851e.

| Input | Remote Git blob |
|---|---|
| ENTRY.md | 347462557b94dbc2fe74460f361b75fd25f2c179 |
| input/problem.md | 30a1064c0386821a8a3653fa52eb0e8791b92a76 |
| input/README.md | 02994cf624af7409a69c93abdee6c6632034bc06 |
| root AGENTS.md | a25aef365903faa0f4faed1f8b6255385620b25d |

The original fixed model, retained boundary diagonal, and GC/PT formulas were
inherited from the completed batch006 proof and review chain, already read by
root. They were not described as a fresh full reread of all those papers in
batch007. RZ23 uses only the explicit one-site reduction and derives its scalar
law anew. All special-function inputs needed for the proof are rederived.

Fresh official source reading on 2026-10-09:

- **NIST DLMF §13.2**, <https://dlmf.nist.gov/13.2>. Read the ordinary series,
  ODE, ordinary/regularized normalization, and the complete 13.2.39
  transformation with surrounding notation. Relevant retrievals:
  turn215view0 and turn217view0.
- **NIST DLMF §13.4**, <https://dlmf.nist.gov/13.4>. Read 13.4.1 with
  \(\operatorname{Re}b>\operatorname{Re}a>0\). It uses regularized
  \(\mathbf M\); ordinary \(M\) has the extra \(\Gamma(b)\).
  Exact reading: turn218view0.
- **NIST DLMF §13.9(i)**, <https://dlmf.nist.gov/13.9>. Read the opening
  infinite-complex/finitely-many-real zero statement and 13.9.1–13.9.7 for
  classical attribution and assumption matching. Retrievals:
  turn217view2 and turn218view1. The exact count and zero asymptotics are
  not imported into the proof.

Requests for the TeX endpoints 13.2.E39.tex and 13.4.E1.tex returned internal
tool errors (turn218view2, turn218view3). The needed formulas were fully
displayed in the successful HTML retrievals; no missing formula is concealed.

An initial broad search also surfaced the 2022 Kummer/Whittaker zero-location
paper and historical monomer–dimer sources. Neither paper was adopted or
claimed fully read by root. Other units' batch reports were read for awareness;
no theorem from another unit enters RZ1–RZ26.

## 5. One new exact checker

The author ran [radial_zero_class.py](../check/radial_zero_class.py) exactly once:

- UTC: 2026-10-09T04:44:37.239454+00:00.
- Exit status zero; [JSON](../check/radial_zero_class.json) status **PASS**.
- Python standard-library Fraction and polynomial arithmetic; no numerical
  zero-location search and no floating-point surrogate for a critical estimate.
- Determinants expanded independently by the permutation definition.
- Gamma moments converted to cumulants independently of the Riccati recurrence.
- Formal Kummer reflection checked by ordinary power-series multiplication.

| Recorded category | Count |
|---|---:|
| All-coefficient polynomial determinant identities | 5 |
| Rank-root evaluations, positive even and negative odd | 30 |
| Negative interval evaluations | 12 |
| Positive integer evaluations | 15 |
| Gamma-moment/cumulant coefficient comparisons | 144 |
| Kummer reflection coefficients | 78 |
| Explicit eighth-order determinant comparisons | 16 |

The largest determinant has size five and the largest cumulant order is twenty.
The first constants are

\[
 C_1=\frac23,\quad C_2=\frac{16}{4725},\quad
 C_3=\frac{512}{46414974375},\quad
 C_4=\frac{65536}{12714083695698776015625}.
\]

The fifth is retained exactly in the JSON. The finite checker does not establish
the entire-function classification, the all-order determinant theorem, weak
coupling persistence, or a critical limit. The first three have written proofs;
the last remains open. No old checker was rerun. Subsequent author work
consisted of a complete static read, link and delimiter checks, and formatting
repairs to the new proof file; it did not rerun the algebra.

## 6. Frozen artifact identities for review

| Artifact | Bytes | SHA256 | Git blob |
|---|---:|---|---|
| work/radial-zero-class.md | 24,684 | 3245c3fa29b158ccb03fc552f854d827e75024a1890719c5200348856e25521a | 3bfdd324d9c388ce6ab5cbea14c3f0cc230e78ed |
| check/radial_zero_class.py | 5,592 | 392802f24cee682c7f43640e2c7dc646e1e2ce82dbac3b27acfdc59dba5a1d25 | 5f0e52656ebff2049f3cea81abd3f5793958de85 |
| check/radial_zero_class.json | 1,152 | 822f642c3a9239fab326e3f0065a032c33b04de1f380e2d7cb1230c041e01203 | 7323212aa6ee2a72a7652ebc82e4e8d213ff7710 |

This handoff's own identity is recorded by the reviewer and batch manifest
rather than by a self-referential hash.

## 7. Failures, remaining risks, and next useful work

The whole continuous radial path cannot be assigned Lee–Yang positivity by a
general finite-volume preservation theorem: even its actual one-site GC/PT
reductions fail outside \(2\mathbb N_0\). This does **not** disprove the
property at every large original-coupling volume or establish the behavior of
an infinite-volume positive-time path. The weak-coupling corollary has
fixed-graph constants.

The scalar imaginary-axis statement differs from RM's multivariate half-plane
theorem and from the radially averaged sign law. The canonical-product-to-Hankel
implication is proved directly; no unproved converse or Hadamard factorization
is inserted. The full zero classification has its own elementary proof.

Useful next investment is the actual-coupling, positive-source spatial matching
gap at even integers, with RE's endpoint costs retained, or RC's nonlocal
curvature after diagonal subtraction. Further low-order zero searches cannot
repair the continuous-parameter obstruction and should not be repeated without
new evidence or a different question.

The original non-Gaussian amplitude, field-limit uniqueness and normalization,
all-real-mesh mixed moments, full OS axioms including clustering, and full
Möbius covariance remain unproved by this branch.
