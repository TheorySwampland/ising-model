# Complete nonauthor review of sixth-order cubic variance cancellation

2026-10-09 UTC. Ising 3.3.5, batch 23. Reviewer: cubic_review23 (/root/cubic_review23). Principal manuscript author: source_audit22; root contributed the Section 6 scalar refinement and calibrated predictor and made the endpoint clarification requested during this review.

**Verdict: PASS for CV1–CV27, their finite and complete-observation proofs, and the identification of CV28 as an unproved further estimate. CV28 is not an accepted theorem.** One endpoint wording correction was requested and has been incorporated into the exact accepted version. No outstanding mathematical or scope correction remains.

The principal accepted result is the multiplicative comparison
\[
 V_RJ_3(R)\le E H_{R,t}^2\le
 \bigl((1+t)^3+2t^3\bigr)V_RJ_3(R)
 \qquad(R\ge1,\ t\ge0).
\]
For the actual original single-record Gaussian experiment this implies
\[
 \frac{P_G(R,t)-P_{\rm lin}(R,t)}{t^3V_R}
 \ge \frac{(1-t)^2}{(1+t)^3+2t^3}J_3(R),
 \qquad R\ge1,\quad 0<t<1.
\]
The scalar error bound and calibrated-predictor squared error have constants \(10/3\) and \(16/3\), respectively, on \(0<t\le1\). Their upper errors are absolute after cubic normalization. The review accepts no fixed-strength upper bound proportional to \(J_3\), positive lower bound on \(J_3\), or resolution of the original conformal-limit problem.

## 1. Exact version, correction, and independence

The accepted [cubic-variance-cancellation.md](cubic-variance-cancellation.md) has the following exact identity:

| Property | Value |
|---|---|
| UTF-8 bytes | 34170 |
| Literal LF | 494 |
| Git blob | 261f1dcec6eb14f25b8306609990bd82698aecc1 |
| SHA-256 | eeab68ca48dc7fc9df328d7a7fd1eeb31ff5f7384ebae96510a2219083831feb |

The first frozen author body was 34068 bytes / 494 LF, blob 89baa9146eafa0c5611a6cb73e9cb8b7fb83e019, SHA-256 57ed6983d8acf57bf7cfa56e30db2fb568163b63f4c7cd62eca82138408bac9a. I verified that identity and read its entire LF 1–494 in ranges 1–180, 181–370, and 371–494, including all proof, source, and scope prose.

The sole requested correction concerned the transition from CV24, which correctly defines the estimator on \(0\le t\le1\), to CV25, which divides by \(t^3V\). I requested an explicit \(0<t\le1\) restriction for the normalized inequality. Root inserted that restriction and the statement that the unnormalized error is zero at \(t=0\), without defining a ratio there. I examined the complete byte diff: only those two sentences changed, at LF 343 and 357. I read the corrected passage LF 320–361 and checked the complete accepted body against the frozen scratch version byte-for-byte. All unchanged lines had already been fully read. This review binds the 34170-byte body, not the preceding version.

This is a genuinely separate nonauthor, nonblind analytic review. The assignment named the intended cancellation and the sensitive proof points before I read the frozen manuscript. I did not supply its derivation, choose its proof route, write its mathematics, edit its body, or contribute the Section 6 refinements. Reconstructing the argument and requesting the explicit zero-strength scope are review work. The author's older reviews of FD and UC are historical reviews of inputs; they are not additional independent reviews of this continuation.

Only this review and scratch files with prefix batch23-cubic-review- were written by this reviewer. The manuscript, all older own-unit bodies, navigation, peer units, and remote repository were left unchanged by this reviewer. The authorized final copy of this review is the only new repository file written by this reviewer.

## 2. Direct inputs and reading limits

I completely read the following four direct own-unit bodies for this review and checked their exact local bytes again against the identities below. The earlier background receipt also binds them to root's local publication manifest and immutable-readback receipt for batch 22, commit 076dc7125d129100a4a32d8e0ea3400a5c3e0c6c. I did not independently access the remote repository.

| Direct input | Bytes / LF | Git blob | Actual reading |
|---|---:|---|---|
| [UC main](uniform-cubic-posterior.md) | 15968 / 278 | 29600010dd0c2aa71d48c72d6f1f78b8e368fbbe | Complete LF 1–278 |
| [UC review](review-uniform-cubic-posterior.md) | 24601 / 343 | 15e060d9d63247d99f5551a7b13c04ebc60fbd69 | Complete LF 1–343; the truncated composite display was repaired by reading LF 260–343 and 235–266 separately |
| [FD main](finite-strength-deletion-energy.md) | 16779 / 273 | 8f3f6ab6b46b35a64af11e5e6fbd081345caed0f | Complete LF 1–273 |
| [FD review](review-finite-strength-deletion-energy.md) | 17647 / 197 | 834f036b6f95953ffa7b67fc8861ce03a9e1498e | Complete LF 1–197 |

Their SHA-256 values, in the same order, are:

- UC main: 5c121b330f902572a18a55b5b38a7166b183d4eebe1d009aca4d9bec8da804c3.
- UC review: 246e3b39866e02eeb7443d1b5c4237d2af8e75a2ca2a9176890270880da8f56c.
- FD main: edcbd10879e669e1113897d7c43952dd7c10571640b96983a50cfb8d168b2f6a.
- FD review: e5058b11bf9957be2eb6d7e1e3c24340cd0c03069f5af27572a79083be4ea0f8.

The adopted interfaces are the finite repeated-mark fourth-cumulant switching identity; the ordinary finite even-moment pairing argument, reconstructed in UC and again in CV; FD21's finite response upper bound; the source-adapted regression calculation; and the original Gaussian maximum, Schur bound, and two-stage limit interfaces. The older reviews were read to check these inputs and their boundaries, not used in place of checking the new contraction.

I read the root AGENTS.md completely and did not read AGENTS2.md. The root guide's local identity is recorded in the background receipt. I did not newly read NW/DE's entire ancestor chain, PE or GN main/review, the peer fixed-matching-sixth-Ursell main/review, their input ledgers or checkers, or primary literature. The author's Section 9 descriptions of those separate readings remain the author's attributed source record. This review makes no independent repository-wide or literature-wide novelty claim and does not certify overlap bodies it has not read.

## 3. Finite source, rates, and repeated tensor

CV3 keeps the full finite free zero-field pair-ferromagnet as the spin law; observing a set \(I\) does not replace it by a free model on \(I\). The signal covariance \(A\) is both positive semidefinite and entrywise nonnegative, and these are correctly distinguished. Nonnegative rates, including zero rates, and the nonnegative source are preserved.

The source-adaptation inequality gives
\[
 (Af)_i=\sqrt{q_i}\sum_jG_{ij}q_jF_j
 \le \sqrt{q_i}\sum_jG_{ij}w_j=f_i.
\]
Consequently \(A^2f\le Af\le f\) entrywise. Covariance positivity of \((X,s)\) gives
\[
 (h^{\mathsf T}f)^2\le Vh^{\mathsf T}Ah,
 \qquad \|f\|^2\le V\rho\le V.
\]
The fourth-switching identity yields \(0\le a_{ijk}\le2f_iA_{jk}\), for each permutation of the distinguished leg, and the corresponding \(0\le u_{ijkl}\le2A_{ij}A_{kl}\). There is no higher-cumulant sign assumption.

Multiplying two valid placements of the bound on \(a\) gives
\[
 a_{ijk}^2\le4f_if_jA_{jk}A_{ik}.
\]
The ordered sum is \(4f^{\mathsf T}A^2f\le4V\), so the normalization \(\|a\|^2=6VJ_3\) yields \(J_3\le2/3\). The source is not changed in this argument.

The four-mark switching rule keeps physical occurrences when vertices coincide. Only source parity uses symmetric difference. A zero source partition is treated through the undivided identity. No conditional current probability at a zero channel or division by a zero rate is required.

## 4. Six-spin pairing and the exact sixth cumulant

For a distinct even physical source set \(B\), the component of a marked \(v\) in the superposed sourced and vacuum currents contains another mark \(u\). A union bound over these possible \(u\)'s, followed by the undivided switching identity displayed in the manuscript's Section 2, gives the recursive pairing inequality. The transferred two-source current connects its endpoints whenever its partition is nonzero, which is why the right side needs no additional connection probability. Iteration counts each perfect pairing once.

For repeated physical occurrences, remove an equal pair in the spin product, apply the lower-order bound, and retain the pairings that join the removed pair. Its covariance factor is \(G_{ii}=1\); omitted products are nonnegative. Restoring the six \(\sqrt q\) factors preserves the inequality, including zero rates. Thus the pointwise scalar gap \(\Delta_6=W_6-M_6\) is nonnegative. This fact does not assert that a six-index matrix or operator is positive semidefinite.

At zero field all odd cumulants vanish. The sixth cumulant has precisely the coefficients
\[
 \kappa_6=M_6-\sum_{|e|=2}A_eM_4(e^c)+2W_6.
\]
Substituting \(M_4=W_4-u_4\), each full covariance pairing appears three times in \(\sum_eA_eW_4(e^c)\), one for each distinguished pair. Therefore
\[
 \kappa_6=-\Delta_6+\sum_{|e|=2}A_eu_{e^c},
\]
which is CV9 with its exact coefficient. This is an occurrence-partition identity and remains valid with collisions. The argument needs no positivity of \(\kappa_6\), no fixed-matching sixth-Ursell constant, and no coupling-monotonicity assertion.

## 5. The nine crossing terms cancel, leaving six internal terms

I reconstructed the product of the two covariance-normal-ordered cubic polynomials in CV10. Gaussian independence gives \(\kappa_4(Y)=t^2\kappa_4(s)\) and \(\kappa_6(Y)=t^3\kappa_6(s)\), but does not make the output law Gaussian.

| Surviving occurrence structure before inserting CV9 | Multiplicity | Coefficient after the two factors \(1/6\) |
|---|---:|---:|
| Three covariance pairs crossing between the triples | 6 | \(1/6\) |
| A crossing covariance pair and one four-cumulant | 9 | \(1/4\) |
| One six-cumulant | 1 | \(1/36\) |

The covariance-only pairings with an internal pair in each triple cancel against the normal-ordering subtractions. The six \(2+4\) partitions whose covariance pair is internal to a triple cancel as well. These cancellations give CV12 exactly. Symmetry of \(d\) permits a single representative per family; the count is by occurrences and is unchanged when physical vertices repeat.

Of the fifteen \(A_eu_{e^c}\) terms in CV9, nine have \(e\) crossing between the triples. After contraction their coefficient is \(9t^3/36=t^3/4\). They cancel exactly the \(tA\) part of
\[
 -\frac{t^2}{4}\sum d_{ijk}d_{lmn}(I+tA)_{il}u_{jkmn}.
\]
The identity part of the covariance imposes \(l=i\), leaving precisely \(-t^2K_d/4\).

The remaining six \(A_eu_{e^c}\) terms have their covariance pair internal to one triple. For example, the pair \((i,j)\) produces
\[
 \sum_{k,l,m,n}\left(\sum_{i,j}d_{ijk}A_{ij}\right)d_{lmn}u_{klmn}
 =Q_d.
\]
The other two internal pairs in that triple, and the three in the other triple, give the same contraction by tensor symmetry and interchange of triples. Their coefficient is \(6t^3/36=t^3/6\). The pairing gap contributes \(-t^3D_d/36\). Thus CV13 has all four terms and coefficients correct:
\[
 EH_d(t)^2=\frac16\langle d,(I+tA)^{\otimes3}d\rangle
 -\frac{t^2}{4}K_d+\frac{t^3}{6}Q_d-\frac{t^3}{36}D_d.
\]
For nonnegative \(d\), \(K_d,D_d\ge0\) follows from entrywise signs. This is not an extension to arbitrary signed tensors. The manuscript correctly retains the negative fourth-cumulant term until after the cancellation.

## 6. The original-source cone closes the internal term

For \(0\le d\le a\),
\[
 (p_d)_k=\sum_{i,j}d_{ijk}A_{ij}
 \le2(A^2f)_k\le2f_k.
\]
The auxiliary spin source \(X_{p_d}=\sum_k(p_d)_ks_k\) therefore has coefficients bounded pointwise by
\[
 \sqrt{q_k}(p_d)_k\le2q_kF_k\le2w_k,
\]
and zero coefficient off the observed set. Fourth-cumulant linearity in this source and the nonnegative source-coordinate switching weight imply
\[
 0\le-\kappa_4(X_{p_d},s_l,s_m,s_n)\le2a_{lmn}.
\]
Contracting against \(d_{lmn}\ge0\) gives \(Q_d\le2\langle d,a\rangle\).

The passage to \(2\|d\|^2\) is valid for the stated binary masks \(d=a\mathbf1_E\), since \(\langle d,a\rangle=\|d\|^2\). Permutation invariance of \(E\) guarantees the tensor symmetry needed in the variance identity. This is not established for every fractional tensor \(0\le d\le a\), and the manuscript explicitly excludes that inference.

Discarding the nonpositive \(K_d,D_d\) terms and using \(\|I+tA\|\le1+t\) yields
\[
 EH_d(t)^2\le\frac{(1+t)^3+2t^3}{6}\|d\|^2.
\]
This holds for every finite \(t\ge0\). No small-strength, trace, observation-count, or SQ hypothesis enters this variance bound.

## 7. The noise lower bound uses the correct conditional law

I checked CV17 by substituting \(Y=\sqrt t\,s+Z\) and \(C_t=I+tA\). After contraction by symmetric \(d/6\), its four summands have conditional Gaussian-noise Hermite degrees \(3,2,1,0\). In particular the degree-one coefficient is
\[
 \frac t2\sum_{i,j,k}d_{ijk}(s_is_j-A_{ij})Z_k,
\]
and the degree-zero term contains the three \(A_{ij}s_k\) subtractions. These coefficients are essential for conditional orthogonality.

For each fixed spin configuration, distinct noise degrees are orthogonal. The degree-three term is the pure-noise cubic and has deterministic squared norm \(\|d\|^2/6\). Averaging the nonnegative remaining conditional squared norms proves the lower bound in CV18. It holds for any deterministic symmetric \(d\); only the accompanying upper estimate requires the nonnegative binary-mask family.

The same conditional orthogonality proves CV19 exactly before using the upper bound. The pure-noise cubic is not \(Y\)-measurable and is not used as an estimator. No Gaussian-chaos orthogonality is asserted for polynomials of the actual non-Gaussian output.

## 8. Regression, fixed-strength response, and scalar refinements

The covariance of the observation is \(I+tA\), and its covariance with \(X\) is \(\sqrt t\,f\), so CV20 is the exact linear projection. For \(0\le t<1\), the grouped Neumann series
\[
 b_t=\sum_{r\ge0}t^{2r}A^{2r}(f-tAf)
\]
converges in operator norm and has nonnegative terms. The resolvent equation \(f-b_t=tAb_t\) gives \(0\le b_t\le f\), with finite-dimensional continuity at \(t=1\). This source-specific property does not assert entrywise positivity of the inverse matrix.

The removed spin-source coefficient is bounded by \(tw_i\). Thus the effective source lies between \((1-t)w\) and \(w\) for \(0\le t\le1\). Its fourth-cumulant tensor satisfies the same order. The actual covariance identities with \(X\) and with \(Y_l\) give
\[
 E[R_tH_a(t)]=-\frac{t^{3/2}}6\langle a,a^{\rm eff}\rangle
 \le-(1-t)t^{3/2}VJ_3.
\]
The generally nonzero linear/cubic covariance is included; dropping it by a Gaussian-output assumption would not be valid.

Since \(H_a(t)\) is observable, its covariance with \(R_t\) equals its covariance with the posterior residual. Cauchy–Schwarz and the variance upper bound yield
\[
 \frac{N_t}{t^3V}\ge\frac{(1-t)^2}{B(t)}J_3.
\]
For \(J_3>0\), division is justified by the positive variance lower bound. For \(J_3=0\), the response lower estimate is zero and follows without division. The coefficient is positive on \(0<t<1\); at \(t=1\) the zero lower bound is trivial. The variance theorem extends to \(t>1\), whereas this effective-source proof provides no positive response coefficient there.

The FD21 upper estimate has the same \(J_3\), source, rate matrix, and variance. Combining it with the new lower estimate is legitimate. Direct subtraction gives
\[
 1-c(t)=\frac{5t+2t^2+3t^3}{B(t)}\le5t,
\]
because \(5B(t)-(5+2t+3t^2)=13t+12t^2+15t^3\ge0\). Hence the lower error is at least \(-5tJ_3\), the upper error is at most \(2t\), and \(J_3\le2/3\) proves the constant \(10/3\) in CV23. The endpoint \(t=1\) uses the trivial nonnegative response bound and has no singularity.

For the calibrated predictor, expanding the actual squared error gives exactly CV25, including the factor \(2\alpha_t E[R_tH_a]/(t^{3/2}V)\). The choice \(\alpha_t=(1-t)/B(t)\) minimizes the available scalar quadratic bound. The result is
\[
 \frac{E|M_t-\widetilde X_t|^2}{t^3V}
 \le 2t+[1-c(t)]J_3\le\frac{16}{3}t
 \qquad(0<t\le1).
\]
This is an actual posterior-estimator error, not a consequence inferred merely from energy closeness. It does not assert exact nonlinear optimality. The corrected text handles \(t=0\) only in the unnormalized expression, where \(M_0=L_0=0\) and the correction term vanishes.

## 9. Finite free boxes, every real scale, and complete observation

The original normalizer remains \(\lambda_R=(G*w_R)_0\) at every stage. The free-domain comparison and the Gaussian convolution maximum in FD give
\[
 F_{H,i}\le(G*w_R)_i\le\lambda_R,\qquad
 q_{R,i}F_{H,i}\le w_R(i).
\]
The Schur bound with \(\sqrt{w_R}\) gives \(\rho\le1\) on every finite observation restriction of every genuine finite free outer graph. The source adaptation is therefore proved for all real \(R\ge1\); no SQ restriction or replacement normalizer is introduced.

First hold \(R,t,I\) fixed. The source is bounded deterministically by \(\sum_xw_R(x)\), and its tail is summable. Finite-spin-marginal convergence therefore passes \(V,F\), and each fixed-index source cumulant without assuming cumulant monotonicity. The finite cubic uses finitely many coefficients and Gaussian moments through degree six, so its squared norm and source cross moment pass as well.

For the nonlinear projection, the finite Gaussian-mixture density and source-weighted numerator converge pointwise. Their bounded signal means admit a common integrable Gaussian times exponential-linear envelope, and the source numerator is bounded by \((\sum w_R)\) times the density. This passes the posterior energy. The linear energy passes by covariance convergence and invertibility of \(I+tA\). These are fixed-parameter passages; their convergence majorants need not be uniform in \(R\).

Next work in one infinite-spin and countable product-noise realization. Finite restrictions define the bounded operator \(A\), \(f\in\ell^2\), and \(a\in\ell^2\). For nested finite observation sets, the difference of the cubic polynomials has exactly the symmetric binary-mask tensor
\[
 d=a\mathbf1_{I_m^3\setminus I_n^3}.
\]
The same full-source covariance and cumulants are used on overlapping coordinates. Applying CV16 therefore gives
\[
 \|H_{t,I_m}-H_{t,I_n}\|_2^2
 \le B(t)V_R\{J_{3,I_m}(R)-J_{3,I_n}(R)\}.
\]
The monotone nonnegative tensor sums converge, so this proves the \(L^2\) Cauchy property and CV27. For two different exhaustions, passing through the finite union keeps both difference tensors nonnegative binary masks. This proves exhaustion independence without invoking a signed-tensor inequality.

The proof pays the internal contraction before using tensor square summability. It does not rely on square summability alone, or require the raw countable observation to take values in \(\ell^2\). The infinite cubic is the \(L^2\) limit of the combined normal-ordered polynomials; separately convergent raw cubic and subtraction sums are not required.

The upper and lower variance inequalities pass by this \(L^2\) convergence for every fixed \(t\ge0\). Pure-noise cubic convergence similarly passes the optional CV19 comparison. Conditional expectations along the increasing observation sigma-fields and linear projections along their increasing closed spans each converge in \(L^2\). Therefore the response energies, their cross moments with the cubic, and the calibrated error converge, proving CV22–25 for the full record. No monotonicity of their difference and no infinite-likelihood derivative is used.

The final constants do not depend on the finite graph or window, \(R\), or any trace. Thus fixing parameters during the limit is consistent with the resulting pointwise inequalities for every real \(R\ge1\) and every strength in its stated range.

## 10. Missing direction, attribution, and complete disposition

CV28 is correctly labeled as an additional, unproved upper estimate. The cubic covariance and Cauchy–Schwarz bound one observable direction of the posterior from below. They do not control every other posterior direction from above. Dividing FD's existing upper estimate by \(J_3>0\) leaves \(1+2t/J_3\), which is not scale-uniform if \(J_3\) can vanish.

The suggested relative estimator remainder is indeed sufficient for CV28: the triangle inequality would bound the posterior residual norm by the cubic norm plus the relative remainder norm, producing a finite coefficient bounded on \(0<t\le\tau<1\). That remainder is stated as a proposed further estimate and has not been proved. The actual calibrated error still has an additive \(2t\) after normalization.

The final discussion does not propagate zero-field cumulant signs into mixed-sign posterior fields, claim an all-odd hierarchy, or infer a positive original \(J_3\) from this variance comparison. No Binder or capacity floor, SQ intersection theorem, fixed exponent, unique full-mesh limit, or full Möbius covariance is established here. This review neither supplies nor certifies an independent novelty claim; the mathematical increment reviewed is the precise contracted cancellation and its consequences under the actual stated law.

| Portion | Review disposition |
|---|---|
| CV1 | PASS: complete-observation multiplicative variance for all real \(R\ge1\), \(t\ge0\) |
| CV2 | PASS: fixed-strength linear lower response bound, together with unchanged FD upper bound |
| CV3–CV7 | PASS: finite law, source adaptation, repeated tensor, signs, and fourth-square normalization |
| CV8–CV9 | PASS: repeated-inclusive six-spin pairing gap and exact fifteen-term cumulant identity |
| CV10–CV13 | PASS: actual covariance normal ordering, six/nine counts, nine crossing cancellations, six internal contractions |
| CV14–CV16 | PASS: dominated nonnegative source, binary-mask closure, dimension-independent upper variance |
| CV17–CV19 | PASS: conditional independent-noise decomposition, lower variance, and non-observable noise comparison |
| CV20–CV22 | PASS: exact regression, source-specific resolvent, actual posterior covariance, and strength/zero cases |
| CV23 | PASS: relative lower error and absolute \(10/3\) bound |
| CV24–CV25 | PASS after the endpoint clarification: actual calibrated predictor and \(16/3\) squared-error bound |
| CV26–CV27 and Section 7 | PASS: unchanged normalizer, finite free-box passage, binary-mask tails, and complete-record limit |
| CV28 and Section 8 | PASS as an explicitly open target and correct limitation, not as a proved inequality |
| Section 9 | Reading and attribution boundaries preserved; this reviewer does not independently certify unread overlap sources |

**Outstanding required corrections: none.** The sole requested endpoint clarification is incorporated in the accepted exact body.

**Mathematical programs executed for this review: zero. Legacy checkers replayed: zero.** There was no mathematical enumeration, simulation, quadrature, test grid, fitted exponent, or numerical Ising input. The argument was reviewed analytically. Python through uv was used only for source-byte identities, LF counts, source/receipt metadata, and exact-copy verification; textual diff and bounded reads established the revision scope. These operations are integrity checks and are not additional proof evidence.

The final review and its scratch source ledger retain the exact accepted identity, actual reading ranges, correction history, and role boundaries. No remote operation, peer modification, or person-directed external message was performed by this reviewer.
