# Physical-flow branch: derivation, source scope, and stopped continuation

Unit **Ising 3.3.8**, batch 11. Author: **flow11**.
Date: 2026-10-09 UTC. Assigned manuscript:
[physical-flow-batch-11.md](../work/physical-flow-batch-11.md).
Status: complete author proof, awaiting a complete nonauthor review.

## 1. Assignment and immutable intake

Root assigned an independent search for a physical-source or thermal
transport structure capable of constraining cross-scale drift, with
CT10/QS10/LE09 as existing interfaces. Root explicitly prohibited
turning local Ward or contact control into unproved field smoothness,
OS or SCT. The task was subsequently separated from root's scalar
dilation-score direction. The present author proposed the local
transport information question and communicated its entropy duality
and endpoint estimate before drafting; root encouraged paying its
unrestricted-rate and infinite-volume boundaries.

The repository root is
`/workspace/scratch/041f27e80169/ising-model`.
The assignment's first message contained a longer scratch-directory
typo and immediately corrected it to this actual directory. Only the
two assigned new owned files and scratch receipts were written.
There was no staging, commit, index edit, forum communication, rule
edit, or other-unit modification.

The exact remote source snapshot is
`3f4424e14234e47fa5fc8c49252d5959a7e515cd`, tree
`d2d9abf9e45bb480c41a1ca15125c3e335278dad`.
The immutable commit metadata was fetched directly. Root subsequently
reported and saved the complete intake metadata in
`peer-source/batch11-intake.json`: 12,480 entries, no own-unit/rule
change, 227 outside non-tree changes preserved. These numbers are
metadata provenance, not mathematical evidence or independent audits
performed by this branch.

AGENTS.md, ENTRY.md, input/problem.md, and input/README.md were each
read completely before research. AGENTS2.md was not read. The full
target remains the prescribed infinite critical free zero-field
nearest-neighbor model, a fixed exponent and positive constant,
all real meshes, strong S' law and every fixed finite real Schwartz
mixed moment, non-Gaussianity, full scalar OS including clustering,
smooth separated kernels with the standard two-point normalization,
and every finite-image Möbius transformation including SCT.

## 2. Candidate sequence and actual mathematical result

### A. Distinguish a local update from physical source transport

Complete CT10 and its formal review show that a fixed known-anchor
full-parity kernel changes a genuine magnetic experiment by at most
a relative square-root of the update count divided by susceptibility.
The reference is unchanged, and intermediate distributions need not
remain magnetic Gibbs tilts. This cannot be relabeled as a bound
on a process required to track every law in a changing magnetic
family. That missing marginal equation became the branch's target.

An initial possibility was to solve a Poisson equation for the
physical source score under a heat-bath generator and use an inverse
Dirichlet norm. That would require paying zero modes, possible
infinite inverse norm, and an infinite-volume transport realization.
The new argument does not assume any of these. The corresponding
Green-function or spectral-gap claim was stopped rather than supplied
by an unread uniqueness assertion.

### B. An entropy argument that does not impose controlled-rate bounds

For a source path h_s, the actual unit-attempt single-site heat bath
with flip rate (1-sigma_x m_x^h)/2 is the reference path law Q^h.
Any proposed transported law P must have marginal mu_{h_s} at every
time. A first quadratic-control calculation suggested a susceptibility
lower bound, but it would have required a bound on controlled rate
ratios. That extra premise was removed.

The completed proof uses a finite-support deterministic potential
F_s=S_{u_s}. Its exact exponential jump martingale under Q^h has
expectation one. Entropy duality and the imposed marginal derivative
then give

\[
 H(\mathbf P\mid\mathbf Q^h)
 \ge\int[\operatorname{Cov}_{h_s}(S_{\dot h_s},S_{u_s})
            -\sum_x\bar v_x(h_s)\sinh^2u_{s,x}]ds.
\]

The hyperbolic Hamiltonian is computed conditionally from the true
two-spin-value DLR probabilities, with exact coefficient one.
The author checked the factor independently from both states:
each probability times its flip rate is v_x^h/4, and the sum of
the two exponentials minus two is 4 sinh^2 u_x. This retains the
full nonlinear term. No Gaussian approximation or signed-source
matrix-order inequality is used.

The proof concerns arbitrary P on the same path space, not just
Markov controls. It obtains a lower bound on the actual entire-path
relative entropy directly. It never asserts an infinite-volume
Girsanov identity or presumes a bounded rate ratio for P. If P is
singular relative to Q^h, the entropy is infinity. The reference
process itself has bounded local rates and is constructed by its
finite backward graphical dependency set.

The pointwise optimum over deterministic linear potentials is the
explicit even convex cost

\[
 \mathfrak c_v(d)=\tfrac12[d\operatorname{arsinh}(d/v)
                               -\sqrt{v^2+d^2}+v].
\]

It bounds the path information below by the sum of these costs for
the actual magnetization velocities. This is the optimum within the
linear-potential test class, not a claim of optimality among all path
transports. The possibility of an infinite spatial cost is retained;
no unproved critical bubble divergence is adopted to assert it.

### C. Relative Gaussian tangent and unrestricted-speed endpoint cost

For h_s=theta_s g_{L_s,c}/A_c(L_s), the exact original tangent speed
is

\[
 r_s^2=\dot\theta_s^2+
           \theta_s^2\dot\ell_s^2s_c(L_s),\qquad\ell_s=\log L_s.
\]

SC09 gives its positive lower and upper comparison. The microscopic
coefficient square sum is at most C r_s^2/tau_c, while its largest
coefficient is at most C r_s/A_c. Here
tau_c=A_c^2/M_2 is comparable to chi_L and
epsilon_c=A_c/M_2 is comparable to sqrt(chi_L/L^3).
These inequalities are applied to the actual tangent itself. They
remain valid at arbitrarily small velocity, with no lattice-error
floor. At theta=0 the physical scale direction vanishes exactly.

The potential u_s=gamma_s dot h_s, with

\[
 \gamma_s=\frac{a_0\tau_c(L_s)}{1+C_0\varepsilon_c(L_s)r_s},
\]

is uniformly small at each spin even for an unrestricted speed.
The two-copy spin-flip argument gives the tilted covariance lower
bound. A sufficiently small fixed a_0 pays the exact sinh^2 term,
leaving

\[
 H(\mathbf P\mid\mathbf Q^h)
 \ge c\int\frac{\tau_c(L_s)r_s^2}
                         {1+C\varepsilon_c(L_s)r_s}ds.
\]

The map r_s is locally Lipschitz, including at zero, because it is
the Hilbert norm of a differentiable tangent. Thus the potential
is absolutely continuous without division by r_s. Its ell^1
truncations are legitimate finite-support martingale potentials.

On L_s in [R,bR], convexity of r^2/(1+C epsilon_R r) and the
actual Hilbert path-length inequality yield

\[
 H(\mathbf P\mid\mathbf Q^h)
 \ge c\frac{\chi_R Q_{\rm end}}
             {T+C\sqrt{\chi_R/R^3}\sqrt{Q_{\rm end}}}.
\]

The same estimate works if the path passes through zero amplitude.
The endpoint Q is the original covariance distance of the source
pair, not a new metric on scaling-limit laws. At fixed nonzero
magnetic scale separation and fixed positive time the information
cost diverges at least as R^{4/3}. It is a necessary condition for
this entire-marginal construction, not a proof of its existence,
its sharp optimal cost, or a critical dynamic exponent.

## 3. Failure and scope record

1. **Initial score is insufficient.** The entropy pairing uses the
   derivative of E_{mu_h_s}F_s at every time. Equal initial score or
   equal endpoint laws alone does not justify that replacement.
   The hypothesis PF5 is kept explicitly throughout.

2. **Instantaneous equilibrium is not the moving marginal.** Although
   mu_h_s annihilates the frozen generator G_h_s, the inhomogeneous
   reference process generally does not follow mu_h_s. Treating it
   as that exact transport would contradict the marginal evolution
   already at first order. The reference and target path are distinct.

3. **Finite active dynamics cannot simply generate a whole-space
   tilt.** A summable source changes the exterior marginal as well.
   An argument updating a finite set while leaving its exterior law
   fixed would fail to realize the claimed law. The proof keeps the
   infinite original reference path and truncates only its test
   potential. No exterior marginal is silently replaced.

4. **Quadratic rate cost with an unproved bounded ratio was dropped.**
   Direct exponential-martingale duality replaces it. The remaining
   small-potential bound is obtained by an explicit deterministic
   factor and does not restrict the controlled path or its rate.

5. **A pure quadratic Hamiltonian fails for arbitrary speed.** The
   exact sinh^2 term is first computed, then paid by the denominator
   1+C epsilon r. The all-speed endpoint bound is weaker than the
   sharper short-time Poisson cost might be, but it is a proved
   lower bound with no missing speed regime.

6. **No claimed divergent bubble.** The optimized spatial response
   cost could be infinite, and an ell^2 divergence would imply that.
   The present critical susceptibility lower exponent does not alone
   establish that divergence. No predicted eta or power law was used.

7. **No converse clock theorem.** A lower bound proportional to chi_R
   in bounded time does not construct a transport at time chi_R,
   prove heat-bath relaxation at that time, or identify a dynamic
   exponent. CT's full-parity step and PF's single-site rate-one
   clock are retained separately.

8. **Microscopic path information need not be field information.**
   Large relative entropy of complete spin paths does not prove that
   their macroscopic field paths differ. Nor does it oppose the
   existence of the original scaling limit. It blocks a particular
   low-information exact-Gibbs transport shortcut only.

9. **No centered scale cancellation.** The signed duality permits a
   positive tangent test, but it supplies no sign or Cauchy estimate
   for j_hist-(3-kappa_amp). QS strong score identification remains
   compatible with multiple spin tangents. No full-field, OS, kernel
   smoothness or Möbius conclusion is inferred.

Small author changes occurred before freeze: a redundant assertion
about piecewise C^2 protocols was removed so that the theorem uses its
fully paid C^2 class, and the endpoint widths in PF34 were renamed
L_in and L_out to distinguish them from the fixed lower-scale cutoff.
The opening was made explicit that the entire path stays inside the
ratio window, and that the divergent fixed-time cost uses a nonzero
endpoint amplitude. The finite-potential theorem also specifies one
common finite support. None changed the displayed entropy bound.
There was no independent review contribution before the original
derivation was frozen.

## 4. Own-source identity and actual reading

The metadata below were computed from the actual local bytes through
`uv run python`; source bytes were not rewritten. All are unchanged
objects inherited from the preceding published research/receipt.

| Source | Actual text reading | Bytes / LF | SHA256 | Git blob |
| --- | --- | --- | --- | --- |
| AGENTS.md | Complete; AGENTS2 not opened | 997 / 30 | afe333ebbc3f829b825e8687cf14fe4281a03f577c9cb0444e46990ce3ec6a92 | a25aef365903faa0f4faed1f8b6255385620b25d |
| ENTRY.md | Complete | 5,816 / 67 | 471b2d52640ec38dbb82e64e6c6eefd8a5f4031ec5de36b70b9b58c6d0868b0e | c411bc3b5a7f939a50d693eaf7897f673f6dc794 |
| input/problem.md | Complete | 2,354 / 18 | 331b5e45222299eabc7162dc4603c882bae5ebcbda9097b5e1d1ba71caa91634 | 30a1064c0386821a8a3653fa52eb0e8791b92a76 |
| input/README.md | Complete | 2,334 / 23 | 0bfd120b79892c607e5faab144f4ba86888522cf0c81abeeaf0bad13ec1c9238 | ae0f26ac702bcf51efb3c8ceb0fb68e19135efc8 |
| output/batch-10.md | Complete; current target/frontier | 23,967 / 610 | b7bd949ebe9265eb33ebd41facbf715b92ec5f6279e137dacbe53ec80b0df1f5 | defb34d4df9db1183e641788fe348e1da550bc38 |
| work/contact-response-batch-10.md | Complete; true tilt, DLR and known-anchor clock boundary | 26,267 / 677 | b010c63375c4c74828bc2606cf96789927e050fcdfbd731b7dcffe5332fb1626 | 67a352fb725d29425c2ae2b9e0b1159e35d4d373 |
| msg/review-contact-response-batch-10.md | Complete; exact microscopic norm, source and clock scope | 22,676 / 445 | a42d6601bfcc55353514513180e5b178461e6178a6e8fce3ef5a9ca216ab353d | a3aa4d952ecdc5d5d173f3d90aafae22aa4701f0 |
| work/query-score-batch-10.md | Complete; strong scalar observation score is not a physical flow | 25,648 / 776 | b0b7c50cd69d7bf980f16c97648479b83ac511d83953246e9c68311af096a0de | 7b7088289a94f80ac0bc176a9a268cc113105c0c |
| msg/review-query-score-batch-10.md | Complete | 24,140 / 525 | a427b7df26b3053dd69e798cc940e864b1ccf233bc53ffdd8e42e1ed457e13c2 | 3114bc7a41ab04d8bf9d4637905b8d3c202c42e8 |
| work/local-equation-batch-09.md | Complete; original one-site conditional identity and local-contact ancestry | 26,039 / 608 | bcf6ae7ca7dbf819e8682ddc23ccb706e3a50bb6b3e8737fdd1ba812674ae60e | 28dbdff5e5ca509883d41c27b1940f7ea1fbed7e |
| msg/review-local-equation-batch-09.md | Complete | 23,340 / 459 | e846017fb5192d767a2d098ff8404df54db2ede13a397dd562d94077bca08794 | f40b0f052945449e274ac679d38e5a6d92dfcbb5 |
| work/scale-cancellation-batch-09.md | Physical lines 1--516; complete adopted spectral small-ball, alias, derivative, positive speed, small-source metric and real-tilt proofs | 32,063 / 779, full-object identity | b9ca1e0040951c7b0dec28106e35e8202e68146aee1b44847af4b0d2ea0e9e95 | b7be6bd844a9a62c1a6cce0ce7c28924347e3f2a |
| msg/review-scale-cancellation-batch-09.md | Complete | 27,547 / 558 | 1891d42f679c15eb66cb0a646fdef5522440d3311cfacc3a15dd85a18e7f78b5 | e21e6e6ba0987865bb6853e2dc95f31100c72895 |

One early combined display of QS/LE and reviews was truncated by the
orchestration output budget. Each of the four affected files was then
read separately in a complete untruncated display. Completeness refers
to those restored reads, not the initial combined output. SC main was
read in its actual two untruncated ranges 1--260 and 261--516.

The native susceptibility comparisons and the spectral-radius proof
retain SC/CT's established source and review identities. This author
did not freshly open all older TP/PR/CR proofs or all their primary
papers, and does not call this a new full audit of that ancestry.
The exact spin-flip lower variance argument and the Gaussian microscopic
tangent calculation are reproduced in the new manuscript. PF uses
neither LE's white-noise theorem nor QS's limiting Fisher theorem as
a premise of its entropy lower bound.

## 5. Current peer-source intake and de-duplication

All following objects were fetched at the exact current intake commit
`3f4424e14234e47fa5fc8c49252d5959a7e515cd`.
Returned UTF-8 contents were saved exactly, without adding a terminal
line feed, in the scratch packet
`/workspace/scratch/041f27e80169/peer-source/flow11-peer-reading.json`.
Its own JSON wrapper has 185,766 bytes / 49 LF,
SHA256 `f66c1b6fc69a2e904dcf22972963dd295bb950adc2fc22e31aebc10d9406804c`,
Git blob `3dce7bfa7567e78a1afd0876ab32346aaaf5a02d`.
The independently computed content Git blobs agree with each advertised
remote blob. This verifies identity, not proof correctness.

| Peer object | Actual read and use | Bytes / LF | SHA256 | Git blob |
| --- | --- | --- | --- | --- |
| 3.3.9 README.md | Coherent physical lines 1--110 only, navigation; no theorem adoption | 53,051 / 649, full fetched object | f9bdc71914f705d4eb1dfd2db7982e3021662bb1f7eb2c7218ad7a9ff8137170 | 96ecfa4cf6e62794b8b28ba4d071176d4e94bdf9 |
| 3.3.10 README.md | Coherent physical lines 1--110 only, navigation; no theorem adoption | 39,235 / 415, full fetched object | 2a0a8ab61712c190fcc0f14bf1aaa1c1ee915586b020f31c08df86faed58ac5a | e019bcb0cd9a7038dee24d499c965229b09b1edf |
| 3.3.10 work/spin-drift-response.md | Complete 613-LF main, all proof and scope; overlap and boundary audit only | 23,689 / 613 | 840d933c1afdf81ef860ede01f4e806779ee7c40e62dfbd90e2ea0101108cbcd | b95c8f52a2039c529de8d6640a6a106d7685f72f |
| 3.3.10 work/review-spin-drift-response.md | Complete 217-LF review, including final corrected object acceptance | 9,471 / 217 | 33453913712f948eadafed4f8d5ea7dff19daaadc9d484e873c415ad24572490 | 350e141c303cdf997514a107790c0f69bda86c6a |
| 3.3.10 work/bond-ward-response.md | Complete response retrieved, content not read; no theorem/source/novelty input | 22,851 / 648 | 37ca246579a069358e441d6162283a75ac3f49922460a0966028e7c8fcb6a516 | cab446978ca44a1c0847ac9bed13b1a425efb013 |
| 3.3.10 work/deletion-stability-response.md | Complete response retrieved, content not read; no theorem/source/novelty input | 26,842 / 656 | 9dc5eda52bcdeb36505f6335328a1eb3de086c31b0f2f473a8d2baef268776ef | 385dd89ce08b8d9b6d0e52e757bdeb5e6dc7e353 |

The initially combined README display was truncated. Both retained
1--110 navigation ranges were subsequently displayed and read in full.
Later automatic fragments from the truncated response were not treated
as a coherent full-file read. The two retrieved but unread stress/
deletion files were not silently converted into assumptions after the
direction changed.

The relevant SD peer theorem concerns its explicitly fixed auxiliary
parameter, specified sitewise density score, and actual special positive
process versus a reversible compensation. Its arbitrary-rate statement
is a classification for a specified **sitewise** initial divergence;
its large path entropy is for that special process. Its whole-law
information criterion is not proved automatically. PF instead imposes
an entire Gaussian Gibbs marginal path, uses no auxiliary parameter,
and compares all candidate path laws with a matching unit-rate original
heat bath. Neither theorem is asserted to imply the other. SD's insight
about changed-law information and nonidentification from an initial
score is credited. Its SS source, stencil, Gaussian auxiliary chain
and old reviews were not freshly read or adopted as premises here.

No primary paper was freshly adopted in this branch. The new graphical
construction, exponential martingale, entropy inequality, local
hyperbolic generator, convex conjugate and time-length argument are
proved directly. Primary attribution behind the retained SC/CT native
inputs remains as documented in those complete formal reviews.

## 6. Verification and handoff

**New mathematical programs executed: zero. Old checker reruns: zero.**
There was no simulation, numerical root calculation, critical-exponent
fit, symbolic program or mathematical test rerun. Source SHA256 and
Git-blob calculations are metadata checks only. Exact objects and read
scope are additionally in
`peer-source/flow11-source-identity.json`.

Three log-only patch attempts failed context matching before making
their requested edit. A correctly targeted patch then recorded the
pre-freeze scope clarification. The already successful manuscript
patch remained preserved; no formula or source file was affected.

The complete original argument is frozen before cross-review. The
important audit points are the whole-time marginal premise, the
infinite reference versus finite test-potential distinction, the exact
factor in sinh^2, unrestricted speed, absolute continuity of the
chosen potential at zero tangent, and the path/field information
boundary. This author will preserve corrections and reviewer comments
as separate evidence rather than overwrite the history of a failed
claim. The manuscript is not certified by the author's metadata check.
