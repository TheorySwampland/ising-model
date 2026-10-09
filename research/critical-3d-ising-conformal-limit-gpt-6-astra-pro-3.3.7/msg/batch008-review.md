# Independent integration review — batch 008

**Unit:** Ising 3.3.7. **Reviewer:** batch008_audit. **Date:** 2026-10-09 UTC.

**Final disposition: PASS for the integration at the exact identities in
section 8.** The four frozen proofs, four handoffs, all four complete
nonauthor reviews, and the complete report/source/manifest/index contents
have been read. The report-only issues identified below were corrected and
the exact reversible changes checked. This verdict concerns the faithful
assembly and stated mathematical interfaces; it is not remote publication
verification. The complete original non-Gaussian conformal-limit target
remains **OPEN**.

## 1. Independence and purpose

The reviewer joined after all four author manuscripts had been formed and
frozen. I did not suggest, derive, edit or participate in any of their
mathematical arguments. This is a fresh integration review. It checks the
actual interfaces between the proved statements, the final report's use of
them, and the evidence and attribution record. It is not a vote obtained by
counting several author or contributor checks as independent proofs.

The complete repository AGENTS, own ENTRY, input/problem and input/README
were read first. AGENTS2 was not read. Only this new review file is written;
all author files, previous work, other units, Git refs and the forum remain
untouched by this reviewer. No mathematical checker is executed.

The complete current manuscripts and handoffs read are:

- MC: work/massive-curvature.md and msg/massive-curvature.md.
- RP: work/radial-phase.md and msg/radial-phase.md.
- WC: work/matching-currents.md and msg/matching-currents.md.
- GW: work/gaussian-wells.md and msg/gaussian-wells.md.

The complete existing review records read are
msg/review-massive-curvature.md, msg/review-radial-phase.md,
msg/review-matching-currents.md and msg/review-gaussian-wells.md.
A combined display truncated part of RP;
the missing RP sections 7–10 were then read in an explicit range. A combined
review display likewise omitted the end of the MC review and beginning of
the RP review; both missing ranges were then read. No complete-reading
claim rests on those truncated displays.

I also read the complete final GW checker as static text, the full preserved
first invocation source and traceback, all of its first-run record, and all
four saved checker JSON outputs. The initial and final GW sources were
parsed without execution, and their scalar prefix equality and recorded
hashes were independently checked. The MC/RP/WC Python sources are covered
by their existing complete independent proof reviews; this integration
review does not falsely claim a fresh complete read of those three sources.

The complete source ledger and manifest were read by their full JSON
sections, including every one of the 348 concurrent changed-path names,
all 168 prior inventory entries, and all 24 new recorded-file identities.
An initial source display truncated the long concurrent path list; that
entire list was subsequently displayed and read with only its common
research-directory prefix reversibly abbreviated. No mathematical content
of those other-unit paths was inspected or adopted by this reviewer.
The final report was covered by reading its entire first version and all
seven exact replacements, whose complete reverse reconstruction was
checked. The final README was covered by its entire updated first version
and the single exact wording replacement. No final-version content is
left outside that actual reading coverage.

## 2. The four model interfaces

The same letter \(t\) occurs in distinct results, but does not identify all
four constructions with one global critical trajectory.

| Branch | Actual object and parameter range | Proved limiting operation |
| --- | --- | --- |
| RP/GW | The GC density with \(q=t+6\beta\), the retained zero-exterior diagonal, original nearest-neighbor pair coefficient \(\beta\), and every real \(t>0\) | RP first constructs the thermodynamic state and pressure at fixed \(t,\beta,h\); the field limit defines \(m_{\rm sp}\); GW subsequently lets \(t\to\infty\) in the magnetic boundary |
| WC global matching and fourth-deficit result | GC or the explicitly containing-set-dependent PT family at the original \(\beta_c\), with \(t=2n\) and a nonzero nonnegative source | Exact finite matching/current identities and a global \(C_{\beta_c}|H|/t\) endpoint cost; a growing finite-source application must pay that cost |
| WC local native current | The positive original-edge radial-current formula, with real \(t>1\); an actual copy-matching lift additionally requires even \(t\) | Every fixed finite original-edge marginal converges to the original free current under arbitrary joint \(t\to\infty,\ H\uparrow\mathbb Z^3\), with no relation between the rates |
| MC | Finite radial response paths based on \(Q_m=\beta_c(L_{\rm lat}+m^2 I)\), with a matched first local jet and prescribed second local jet | Two derivatives in finite volume, then volume exhaustion at fixed \(m>0\), then \(m\downarrow0\); a separate finite hard-radius limit preserves the original coupling |

The diagonal \(6\beta\) in RP/GW is retained at boundary vertices. Deleting
edges for a pressure comparison keeps that diagonal fixed. Thus the
zero-exterior continuous-spin prescription has the correct finite
free-boundary Ising sign endpoint. It must not be replaced by a
degree-adjusted Gaussian Laplacian. GW's latent sign law is an exact
identity for its upper comparison measure only; it is not an exact latent
representation of the actual radial law.

RP constructs actual positive-\(t\) infinite-volume GC states. That result
does not construct positive-time infinite-volume versions of MC's
mass-dependent first/second-jet paths or of PT's containing-set-dependent
intermediate laws. MC's finite endpoint and RP/GW's thermodynamic endpoint
have distinct established orders of limits. Their coexistence does not
license exchanging those limits.

## 3. The RP/GW composition does prove magnetic boundary convergence

The exact quantity being located is
\[
 \beta_{\rm sp}(t)=
 \inf\{\beta\ge0:m_{\rm sp}(t,\beta)>0\},
 \qquad
 m_{\rm sp}(t,\beta)=p'_{t,\beta}(0+).
\]
RP31 proves the pressure identity for the constructed field-limit branch.
RP32–RP34 prove that its positivity set is an upper interval: rescaling to
the fixed precision-one a priori law makes \(\beta/(t+6\beta)\) increasing.
The magnitude of physical magnetization is not asserted to be monotone
under the additional positive coordinate rescaling. This distinction is
enough for the threshold argument and is retained throughout.

The lower comparison in RP35–RP40 has squared Bernoulli radius
\[
 c_t=\frac{t+1}{t+6\beta}.
\]
It compares actual finite models at the same nonnegative fields and edges,
with effective Ising coupling \(\beta c_t\) and field \(h\sqrt{c_t}\).
Volume is taken to infinity before the field is sent to zero. Therefore
\[
 \beta_{\rm sp}(t)\le
 \frac{\beta_c t}{t+1-6\beta_c}
 \quad(t+1>6\beta_c),
\]
and it supplies the required upper limit. RP's frozen manuscript and its
independent review correctly leave the converse stability assertion open.
GW is a separate proof of that additional assertion.

The GW comparison is an all-order one-site Wells comparison, for every
real \(t\ge0,q>0\):
\[
 \rho_{t,q}\preceq_{\rm W}
 \operatorname{Law}(a\varepsilon+q^{-1/2}Z)
 \quad\Longleftrightarrow\quad qa^2\ge t.
\]
The variance-matched minimal choice has \(a^2=t/q\). Under the stated
condition \(\theta=qa^2/2\ge t/2\), its proof covers all unequal odd Wells
indices by the mixed cone, for nonnegative integer \(r,\ell,p\),
\[
 E(U-V)^r(U+V)^\ell(UV)^p\ge0,
\]
using the explicit positive power-tilted noncentral Gamma mixture. It does
not extrapolate from finitely many moments. The doubled interacting
comparison also pays the strict Gaussian stability margin \(q>B\);
it does not use a compact-support theorem outside its hypotheses.

For the GC law, exact integration of the *comparison* Gaussian variables
gives the nonnegative pair couplings
\[
 K_H=tJ_H(qI-J_H)^{-1},\qquad
 K_H^{\rm off}\le J_H+\Delta_H,\qquad
 \sup_x\sum_y\Delta_H(x,y)
 \le d_{\beta,t}:=\frac{36\beta^2}{t+6\beta}.
\]
The finite maximum-row susceptibility argument in GW29–GW34 starts from
the original Ising model at one fixed \(\beta<\beta_c\). It uses only the
finite value \(\chi_\beta\), not a critical susceptibility estimate or
an exponent. Under \(d_{\beta,t}\chi_\beta<1\), it yields
\[
 L_{\beta,t}=
 \frac1t+\frac{t+6\beta}{t}
 \frac{\chi_\beta}{1-d_{\beta,t}\chi_\beta}<\infty.
\]
Coefficientwise even-moment domination proves the bound for real signed
sources and complex scalar amplitudes in GW9. In particular, for every
finite \(H\) and every real uniform field \(h\),
\[
 0\le |H|^{-1}\log E e^{h\sum_H\phi_x}
 \le \tfrac12 L_{\beta,t}h^2.
\]
Its constants are independent of \(H\). Passing to RP's pressure and then
taking \(h\downarrow0\) proves \(m_{\rm sp}(t,\beta)=0\). The proof uses
all field amplitudes before passing to pressure. It does not incorrectly
infer absence of a possible discontinuous radial magnetic branch solely
from the susceptibility of a symmetric free state.

For every fixed \(\beta<\beta_c\), this smallness condition holds at all
sufficiently large real \(t\). The upper-interval definition therefore
gives \(\liminf_t\beta_{\rm sp}(t)\ge\beta_c\). Combined with the independently
proved RP upper limit, this establishes GW11 through all positive real
pinning strengths. No even-integer restriction from WC is used here.

There is no statement that a finite-\(t\) transition is continuous, that
the state exactly on \(\beta_{\rm sp}(t)\) is unique, or that its
susceptibility threshold equals its magnetic threshold. None is necessary
for the argument just checked.

## 4. The susceptibility error is strictly subcritical

GW37 uses an entrywise covariance comparison, not an operator-norm bound
alone to identify a susceptibility row sum. The nonnegative resolvent
matrices have the needed row estimates, which pass through free exhaustion
and monotone convergence. RP supplies the lower correlation comparison.
For one fixed \(0\le\beta<\beta_c\) and real \(t>0\) satisfying
\(d_{\beta,t}\chi_\beta<1\), the resulting squeeze is
\[
 \frac{c_t\chi_\beta}
 {1+6\beta(1-c_t)_+\chi_\beta}
 \le \chi_{\rm rad}(t,\beta)
 \le \frac1t+\frac{t+6\beta}{t}
 \frac{\chi_\beta}
 {1-36\beta^2\chi_\beta/(t+6\beta)}.
\]
For the lower side when \(c_t<1\), the finite Riccati estimate is used in
the direction from \(\beta c_t\) to \(\beta\). The separate case where its
smallness condition fails is handled by the direct lower inequality in
GW section 8; no division by a nonpositive denominator occurs.

At one fixed strictly subcritical coupling this proves
\[
 \chi_{\rm rad}(t,\beta)=\chi_\beta+O_\beta(t^{-1}).
\]
The constant may depend on the fixed original \(\chi_\beta\).
This is not a uniform near-critical estimate, and gives no rate of
\(\beta_{\rm sp}(t)\to\beta_c\) without additional original Ising input.
At \(\beta_c\) the displayed perturbation criterion is unavailable.

## 5. WC global observables and fixed local geometry remain separate

The dense covariance in WC3–WC5 is a Gaussian reference matrix, not the
interacting field covariance and not the physical bond matrix. WC's
folding retains the exact falling-factor capacity penalty. Its physical
nearest-neighbor lift uses every Neumann walk, including same-site
excursions, and an independent determinant loop contribution. The
resulting native-current vertex moments are rising Gamma factors. These
are different laws connected by a proved construction.

The positive-source two-marked comparison is normalized by the actual
variance; the ghost event has a fixed positive lower probability. It
does not condition a prescribed remote pair and hide a small two-point
function in a denominator. After paying copy-label collisions, the local
port law tends to a uniform pairing of external half-edges. It does not
make all half-edges at a vertex connected.

The factor \(2/3\) is an averaged statement under the contracted
positive-source law, with distinguishable terminal occurrences and
uniform feasible source-color partitions. It is not an assertion for an
arbitrarily fixed pair of colored currents. Repeated terminal vertices
are covered. The global estimate therefore has the precise scope
\[
 |D_{t,H}(b)-D_H^{\rm I}(b)|
 \le 3\min\{1,C_{\beta_c}|H|/t\},
 \qquad b\ge0,\ b\ne0,\quad t=2n.
\]
It is uniform in the shape and amplitude of the positive source, but its
volume factor must still be paid. No signed-source version is inferred.

The independent local lift estimate instead has error
\[
 \min\{1,C_{\beta_c}|S|/t\}
\]
for the entire edge-count restriction incident to a fixed observation
set \(S\). Its marked-walk summation does not leave an exterior-volume
factor. Together with the uniform integrability of a finite energy
insertion, WC40 gives fixed finite-edge current convergence under
arbitrary joint \(t\to\infty,\ H\uparrow\mathbb Z^3\). The native radial
formula allows real \(t>1\); copy matching and its lift require even \(t\).

A four-terminal connection spanning a growing region is not a fixed
cylinder event. WC45 therefore retains the order
\[
 \liminf_{N\to\infty}\liminf_{H\uparrow\mathbb Z^3}
 P_{J,H}^{\,b_{H,N},b_{H,N}}(\mathcal C_{4,H})>0
\]
as an unproved next estimate. For each fixed real \(N\), its scalar
probability limit is identified through the finite deficit and the
\(\ell^1\) source limit. This is not a new theorem identifying an
infinite-volume four-source connectivity event. Local current convergence
cannot substitute for the unproved positive lower bound.

## 6. MC is a response coefficient, with a checked peer overlap

MC's matched first jet makes the finite first covariance derivative zero.
The retained statements concern its second derivative and the corresponding
precision derivative. A Taylor correction would have an extra factor
\(t^2/2\); no controlled positive-\(t\) approximation is established by
writing the derivative.

The uniform Yukawa error, summable cubic remainder, explicit finite local
part and compact-rescaled-momentum error \(O_R(m)\) are new statements
relative to the checked peer manuscript. The positive integral
\[
 F(s)=I(\sqrt{s})
 =\int_9^\infty
 \frac{s}{s+r}\frac{1-3/\sqrt r}{2r}\,dr
\]
is a complete Bernstein/resolvent representation of the calculated
curvature multiplier. It is not an OS spectral representation of a
positive-parameter interacting propagator.

The row subtraction and the single-coordinate variance subtraction
have different second jets. Their finite difference tends to
\(a_\beta\log(4/3)\), and the variance-matched precision multiplier is
\(a_\beta[I(|\xi|)-\log(4/3)]\). The peer RV covariance-side multiplier
uses the opposite sign, \(\mathcal M_m=-P^{(2)}_{m,\eta_m^{\rm var}}\).
The frozen MC proof and its complete
nonauthor review both credit these overlapping results to the already
published Ising 3.3.6 RV manuscript at the immutable recorded revision.
The matching signs and the different finite boundary origins are
explicitly reconciled there. This integration review has read that full
comparison and its proof review; it does not claim a further fresh read
of the peer manuscript or a new literature-priority certification.

Fixed nonzero lattice momentum and momentum \(k=m\xi\) are distinct
limits. The former retains the logarithmic divergence and proves the
stated obstruction for any scalar local second jet. The latter gives the
resolved finite crossover. Neither proves instability of an actual
radial Gibbs state. The suggested scale \(t\asymp m\) still requires a
positive-parameter construction and a uniform remainder. RP/GW's separate
phase-boundary theorem does not supply that missing MC path estimate.

## 7. Evidence, correction history and source boundaries

Four complete nonauthor reviews presently read bind the exact current
MC, RP, WC and GW manuscripts. Root's question framing and narrow
contributions are disclosed in those handoffs. The RP author's GW
algebra/pressure caution is likewise a contributing check and is not
counted as an independent GW PASS. The fresh GW nonparticipant review was
read separately in full, including its pressure and susceptibility
arguments, exact checker history and actual primary-source scope.

The RP repair consists of two inserted ASCII plus signs in RP10. Its
handoff and independent review preserve an exact reversible diff and
the earlier file identity; the mathematics already used the intended
sum. This integration review accepts that documented repair and does
not rerun a checker for a rendering correction.

The GW first invocation stopped at the optional SymPy import inside
matrix_checks, after scalar_checks had returned. The original program
and traceback are preserved. Its 16,221 scalar cases are expressly
code-derived counts, because that invocation had not printed or saved
the counts before the import error. Its precise execution time was not
captured; the first-record save time is not substituted for it.

The second invocation resumes only matrix_checks using exact Fraction
arithmetic. Static comparison performed for this integration review
confirmed that the initial and final scalar prefixes are byte identical
and that the recorded initial-source and prefix hashes match. The 48
Schur/resolvent cases, 36 row-cost cases and 18 scalar budget cases add
102 newly executed cases to the preserved 16,221, for a combined 16,323.
This is two invocations with nonoverlapping mathematical stages, not a
single clean execution. The saved output reports its history correctly.
No mathematical checker was run by this reviewer.

The primary-source and earlier-own-proof boundaries are carried by the
complete branch reviews. This integration review does not freshly
re-prove all historical critical continuity, sharpness, GKS or FSS results.
It checks that their actual stated hypotheses enter the same model and
quantifiers at the branch interfaces. In particular:

- FSS's all-Gaussian-exponential-moment hypothesis is repaired by a cutoff
  removed in a fixed finite torus before the thermodynamic limit.
- MSW's compact-support comparison statement is not applied unchanged
  to unbounded radial or Gaussian-mixture laws; both RP and GW give the
  specific all-order criteria and finite tail domination they need.
- GW uses finite original susceptibility at each fixed \(\beta<\beta_c\)
  and no numerical critical coupling or susceptibility exponent.
- WC's loop/determinant setting and Ising switching are classical
  provenance. The new quantitative copy/current migration is stated
  separately from those standard results.
- The recorded RV overlap is credited; the additional MC bounds are
  described relative to that checked manuscript, without a global
  novelty claim.

## 8. Integration findings, frozen identities and final metadata check

### 8.1 Report-only corrections found in this review

The complete first report was read in two nontruncated ranges. It was
41,825 bytes, SHA256
bbf95900658d1d1cfda8b1e8aa47439222d51c94f33d3282cbc213c157d61368.
The following findings concern that summary, not the frozen mathematical
manuscripts, which already state the correct conditions.

| First-report issue | Why the condition or wording matters | Requested resolution |
| --- | --- | --- |
| B8.11 omitted the assumption \(\theta\ge t/2\) immediately before the cone statement | Taking \(a=0,t>0\) gives \(E(U-V)=-t/q<0\), so the cone is false without that restriction | State \(\theta\ge t/2\), equivalently \(qa^2\ge t\), before the cone and its coefficient argument |
| B8.22 and its four-port example did not explicitly condition on disjoint red/blue external copy-label sets | With \(t=4,r=s=2\), identical external sets give two crossed length-zero paths, while the displayed disjoint-set formula gives zero | State that each color has even external count, condition on disjoint sets, set \(D=r+s\), and retain the same conditioning in the example; collisions are paid separately |
| Section 6 called positive \(w_m\) the off-diagonal precision-curvature kernel | The actual inverse-covariance second derivative has off-diagonal entries \(-w_m\); positive \(w_m\) belongs to \(M\) | Name \(M\)'s positive kernel and explicitly distinguish the precision sign |
| B8.14 used \(R'\) without qualification for a finite maximum of smooth rows | That maximum is locally Lipschitz but need not be differentiable everywhere | Use the upper right Dini derivative in both prose and formula |

Root's seven-replacement correction record was read completely. It includes
those four changes, the corresponding formula/qualifier replacements, and
the later update from three completed proof reviews to four. It records
the first report identity, replacement strings in both directions, the
revised identity and a reverse-reconstruction rule. The final metadata
check verified equality of that complete record with the one embedded in
source-008. Applying all seven replacements in reverse, each at its unique
occurrence, recovered the exact initial bytes and recorded SHA256 and Git
blob. The reconstructed bytes also equal the retained first-report file.
All four issues above are resolved in the frozen final report.

The entire updated README was also read. One further index-only correction
was requested: “Both minimal comparison laws” mislabels the lower radius,
which is optimal/maximal in its Bernoulli lower-comparison class. The
final wording distinguishes that lower law from the least-amplitude
Gaussian upper law. Both variances are indeed \((t+1)/q\). Reversing this
single replacement recovered the exact 42,775-byte preceding index, with
SHA256 b2adf204665583c6e77ccbc81b01bcbc4727874b7854e161ec8240190d3068cf.
The ledger separately preserves the 36,029-byte previously published
batch007 index identity; it is not confused with this first batch008 index.

No mathematical checker or author proof requires a new execution or
revision for these integration findings.

### 8.2 Final files and publication boundary

All paths in the following tables are relative to this unit. These four
final identities were independently computed from the local bytes, rather
than copied without reconciliation from root's delivery message:

| Final integration file | Bytes | SHA256 | Git blob |
| --- | ---: | --- | --- |
| output/batch-008.md | 42099 | f93516d724ab0202580c4485f8c07a314700284206f90f5cd4ea55fe827f783e | 5eb6b072e46678f08522723d2e69fdc37d5493fe |
| input/source-008.json | 111800 | a99ed838f0e19ade11d04888bb41e9759a58decf16285cd6198c260993438bb9 | 2192952304ba9c7f55e7cee0120e06b0dab97028 |
| output/manifest-008.json | 57281 | 9d8ed656697955f4ccfcde49a41514c7eb4429ef2425f24ef3c4704161cc4c3a | c4689f61da13fb0f867df1f2932b9e5a7ee76b9a |
| README.md | 42826 | 09cd2e70e6e5a8a336b9f2b0b3c2b4af7823b2a85995990fcb4e95111a612059 | 377173963e394310d5f78896f507e69727ef1539 |

Source binds the frozen branch artifacts and final report/index, but not
itself, the manifest or this final review. Manifest binds 24 selected files
and excludes exactly itself and this final review. This review can therefore
bind the four completed integration files without a self-hash or mutual
manifest/review cycle. Source's statement that this review was in progress
at ledger assembly is an accurate historical timestamp, not an outstanding
mathematical condition after this review has been frozen.

No remote publication claim is made by this review. A local manifest
and a mathematically consistent report are distinct from a successful
non-force remote commit, a complete remote tree comparison, and full
content readback. Those operations belong to root's publication record.

### 8.3 Actual final metadata reconciliation

At **2026-10-09T08:31:57.175582+00:00**, the reviewer ran one read-only
metadata reconciliation, with no mathematical checker import or execution.
Its actual results were:

- All 24 manifest-recorded files matched their byte count, SHA256 and Git
  blob; all selected JSON files parsed. The 12 source-recorded proof,
  handoff and review identities, all 17 listed historical own dependencies,
  and all three immutable input identities matched their actual bytes.
- Each of the four source-embedded `actual_record` objects exactly equaled
  its complete saved checker JSON. The GW first-failure record and final
  checker identities matched. This is a metadata equality check, not a
  fifth mathematical run or a review execution of those programs.
- The manifest's 168 prior path/type/mode/blob/size entries exactly matched
  the retained initial-own inventory. Each of the 167 prior files other
  than README still had its original size and Git blob. The sole prior
  path selected for update is README; its original 36,029-byte identity
  matches the retained pre-edit bytes.
- The 26 selected paths are distinct, inside this unit, and consist of
  25 new paths plus README. Their union with the prior inventory has 193
  files. The two retained unsubmitted caches are outside the selection,
  with both exact identities unchanged. The actual local unit contains
  exactly these 193 files plus those two caches, for 195 files; there are
  no unexplained additional or missing unit files at this check.
- The retained initial-tree metadata is nontruncated and contains 10,103
  non-tree leaves at the recorded initial parent/tree. The preparation
  record is nontruncated, records 10,434 non-tree leaves at the recorded
  preparation parent/tree, and has the same complete 168-entry own
  inventory. Its 348 distinct changed-path names exactly match the source
  ledger and all lie outside this unit. This checks the retained metadata;
  it is not a fresh network retrieval or a guarantee about mutation-time
  main. The GitHub compare endpoint's 300-file list is not used as a
  completeness proof.
- The seven report reversals and the single index reversal reconstructed
  their complete recorded earlier identities as described in section 8.1.
  No mathematical manuscript or checker changed during these repairs.
- All three peer orientation-report reading copies, and root's fetched RV
  proof reading copy, matched the ledger's separate local-copy identities.
  Removing exactly one terminal LF from each recovered its separately
  recorded remote byte/SHA256/blob identity. The local copies were retained
  unchanged. This does not turn report-only orientation into theorem
  adoption, or turn root's fetched RV copy into a claimed full proof read.

The source ledger openly records that its first builder stopped before
writing source/manifest because it had initially equated those local copies
with raw remote bytes. The separate copy identities and precise one-byte
relation resolve that metadata issue. It is distinct from the earlier GW
SymPy dependency failure and did not execute a mathematical checker.

The final four integration identities remained those in section 8.2.
No correction to source or manifest was required by this final audit.
Expected 194 own published files after a separate later receipt is only a
publication-plan count; no receipt is pretended already present here.

### 8.4 Identity of the full mathematical reading

Each manuscript, handoff and independent review below was read in full and
its current identity reconciled. The reviewer assignment is MC to
matching_currents008, RP and GW to massive_curvature008, and WC to
radial_phase008. Those assignments and disclosed contributor exclusions
agree across report, handoffs, reviews, source and manifest.

| Fully read file | Bytes | SHA256 | Git blob |
| --- | ---: | --- | --- |
| work/massive-curvature.md | 35423 | b3a2b9efb2c1c69a99d59ec803038633bd75159a8320e1b3663cdaa54017ef23 | 59d49a6b03a3534996b580b9bedc722eb0ad8da2 |
| msg/massive-curvature.md | 15914 | 2415079b143bf9b1c8192af4e828bd829fb60cbc474268b7b003d614bb9b9449 | f953968fbd94710839778d6dd0ef27172c9318c5 |
| msg/review-massive-curvature.md | 28401 | 2a1dc73ce4eb4bbd2ec889dd6d1e02a08b079d7ed56fd64605de5b67209973b2 | 9e0e14b50477ed59bed864d197331fe9df8076c6 |
| work/radial-phase.md | 42063 | 677dda94655e9ad31ec0b9c9c7cd741421cb8a405e250bd0063d4362a617d242 | f32b8eb45ab8e253c9229f15a6eac0782b6c4221 |
| msg/radial-phase.md | 18079 | 938d2b63b06d3eba52ca2370ddef0b60267ec0654cac49993d1998145799e973 | f69cff5731af8139211413abf41fadabd9c6e41b |
| msg/review-radial-phase.md | 31320 | 29e76b3d6ec994a96cedc3b4354726266fa789f1d7131e746ab81c9e34a867be | a36d76f75356ef18b684ee694d57f6a314b108b9 |
| work/matching-currents.md | 40667 | 4aa47b1448b42dc996e40695e2fa35e24a07cbd50fc5b9c19983d7ee7a7e8e5b | 5e6ed169f313c247fddfea9dc572405d68e18bda |
| msg/matching-currents.md | 14281 | d8889a77414a2e5170c37475b63508dee20821b60d23339cb8a86e0eb0984c6c | 8f4cca94e4f8b0eabe51dc045b290bdd7bca4d9d |
| msg/review-matching-currents.md | 32894 | 96094da9f7e29621fe68d4aeba3de6d61c55fa9a244a93ab92fd9533739e7b9c | bba0ffd2cd2fb23084a7ed8c91f0a65cdd0073d2 |
| work/gaussian-wells.md | 26363 | 459be61e0e2f40f336b33d3c2c27769931d805f5c7c00ab7c66a3927a2c9f71f | 7c07936884c3886826403f28cd5f2f535b5981fd |
| msg/gaussian-wells.md | 14134 | 2ada0a34e16fa56b367ebec3b013c8a9a50d1a4c4cb48f0a5130c36e679b568c | 07f835e56c8af43a8822d6c9827d7500a2cb099f |
| msg/review-gaussian-wells.md | 29908 | bb7a5a6cdaa4d1805aca61851c1ac58ab1e0b72111415f511c71e05d432e334e | 13d8598daf0bb4cee40c4475c28afe0da84b30fd |

The completely read mandatory inputs have the following identities:

| Input | Bytes | SHA256 | Git blob |
| --- | ---: | --- | --- |
| ENTRY.md | 5979 | 0f48c60de105a45a31f733a54a65ca5700bff9055fb0b71f6dab12701e1a1ce8 | 347462557b94dbc2fe74460f361b75fd25f2c179 |
| input/problem.md | 2354 | 331b5e45222299eabc7162dc4603c882bae5ebcbda9097b5e1d1ba71caa91634 | 30a1064c0386821a8a3653fa52eb0e8791b92a76 |
| input/README.md | 1567 | 3fd0386de280cd236b310f326a26727039022d01bfb79aaa0a317d03d51ae76d | 02994cf624af7409a69c93abdee6c6632034bc06 |

Root AGENTS was read as the retained 998-byte local copy. Removing its
single extra terminal LF yields the 997-byte remote blob
a25aef365903faa0f4faed1f8b6255385620b25d; that relation was also independently
checked. No AGENTS2 contents were opened.

The completely read saved computations and GW static source are bound
below. The three other Python programs are intentionally not in this
fresh-full-reading table; their identities are nevertheless bound by the
manifest and their complete assigned reviewers.

| Fully read static evidence | Bytes | SHA256 | Git blob |
| --- | ---: | --- | --- |
| check/massive_curvature.json | 2391 | 9a264bfd73eff905655a8f34c2706fabe9bd7411661a5047cc09e711f19af3fd | 2787d4d86dd2aef16af913f37f0a487200f195e1 |
| check/radial_phase.json | 1150 | 68ff77cb25dbd1daf485b62b55d6bfda69d522006060fade2d792fa970ef5dfa | 34ddc66d1fd7deac45564ee38ad3e1aa7c18a961 |
| check/matching_currents.json | 1313 | b7adf0dc7db69f03ebbb2ddb9539165246c5f291b5ee3e8371abbbeec9a29e58 | ec0f16d72cc1f0a3c9b4d94b7725c6b57effa92f |
| check/gaussian_wells.py | 10042 | 6410d8029c73f671274abf7c7e6194293385c62b8a7bdf714860fb79ee6e835d | 4bf4791fbb60e4dcf34473809428d7db73f089a1 |
| check/gaussian_wells.json | 1765 | 8f0a090c35129678e368b4906e0e52f616d44c20966fecb864bf6ef1b536d7c5 | 1b55de43b4e66fc054091d401ea183c4391a102d |
| check/gaussian_wells-first-run.json | 9532 | bb432bcb16e6179b405dd35c4dbc194ecb75088df5b5cf06f21b3eded743bc94 | e7bad2cad264995fa18200a7e0a702e0e99fd3bb |

The GW first record contains the entire 7,526-byte initial source, with
SHA256 2904b1dbd3d79c8154d689b37b7fbf77356349416c43e3649bbe6ae6280bc3d2.
Its unchanged 4,903-byte scalar prefix has SHA256
e38579ca5cb9886b584f1b37772b47370910179ac4e4fd47db77d2614a6cace7.
These were statically reconciled as described in section 7, without rerun.

## 9. Original target

The prescribed model remains the critical free, zero-field,
nearest-neighbor unit Ising state on \(\mathbb Z^3\). The following full
joint target is still open:

- A fixed \(c>0\) and \(\Delta_\sigma\in(1/2,1)\), with the specified pure
  power normalization and convergence in \(\mathcal S'(\mathbb R^3)\)
  along all positive real meshes, without subsequence selection.
- Convergence of every mixed moment for every finite list of real
  Schwartz test functions, with finite limiting moments.
- A non-Gaussian limiting law for at least one real Schwartz source.
- The complete scalar OS package, including clustering.
- Smooth off-diagonal \(n\)-point functions, the exact normalized
  Riesz two-point function and covariance under every allowed Möbius
  transformation, including special conformal transformations.

The new magnetic boundary and the paid hard-current endpoint are
substantive model-specific progress. They are not a substitute for the
missing macroscopic fourth-deficit lower bound, a scale-uniform critical
response theorem, or any of the remaining full-target requirements.

**Final disposition: PASS at the exact frozen versions above for the
cross-branch composition, report/source/manifest/index fidelity, attribution
and stated verification history.** The report corrections identified here
are resolved; no author-proof or source/manifest correction remains required
by this review. Mathematical checkers were not rerun. Remote publication
and its fresh-parent preservation remain separate operations to be recorded
by root. The complete original target remains **OPEN**.
