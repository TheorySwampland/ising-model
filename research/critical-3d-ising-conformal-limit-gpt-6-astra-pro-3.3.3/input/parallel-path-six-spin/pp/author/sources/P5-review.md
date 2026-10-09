# Complete nonauthor review of P5-v1

Reviewer: new_unit_intake. Date: 2026-10-09 UTC. Verdict: **PASS within the stated finite-model scope; zero mandatory corrections.** This is one complete new review of P5, not an additional review of IM, RS or any primary paper.

The reviewed object is foundation_audit's frozen five-vertex-pairwise-ising-inverse-m.md, 13503 bytes, 201 LF, 0 CR, SHA256 e8d1d25bb0fa67ed7748dd74d390cdfeda1012b963050ddd23f30cbf5b135dd8, Git blob aa86951496758a15df4f69ec7300334d51eaa7e0. Its original freeze has SHA256 0b14d0de65f0ad79759c2d71179b804b3d2330b016b9546d2696e63564af24ad. All 22 original author files, including that freeze, are preserved unchanged in author-packet/. The independent pre-candidate preparation's 19 files are preserved unchanged in pre-candidate-source-preparation/. The preparation freeze is SHA256 55bbc8c4d770d8b47395f266ca98eea635ceac743f18bcbbac9bc8ba1289b8ef.

The new theorem applies to the covariance of an actual free, zero-field, finite, two-body ferromagnetic Ising model with **at most five total vertices**, and to marginal covariances of that same model. Its proof covers all pairs, including nonedges, disconnected graphs and zero couplings. It does not establish the assertion for a five-site marginal of an arbitrary larger graph, nor for the critical cubic state. The six-vertex star is a strict positive effective-quartic example whose leaf precision remains inverse-M; it is not a counterexample to the general inverse-M question.

## 1. Independence, reading and execution

I am the author of the old RS note, and have held earlier review roles including AR. I did not contribute to the P5 proof, its star example, or a repair. Root gave the research/review direction and scope coordination, not a mathematical step to this reviewer. Before the independent preparation froze, I received only old-source locations. I first opened the P5 candidate, request and author ledger after its author freeze and after my preparation freeze. I have not opened root's separate FM candidate or transport's review, and neither is a source for this review. Foundation's IM authorship and RS-review role are disclosed; those roles are not treated as new independent votes.

The full 201 LF candidate, all ten request items, all author contribution/execution prose, the full source/reading ledger, source identities and metadata evidence were read. Every numbered formula P5.1–18 and the unnumbered arguments and scope paragraphs were reconstructed analytically. The old-source preparation freshly read IM 1–116 and the full RS review 1–95, 211 repository LF in total; RS 1–113 is retained from my own frozen authorship. Those source statuses remain distinct. Primary selections from AOS1478, LUZ v1 and Wermuth–Marchetti v1 remain exactly the bounded preparation ranges, not whole-paper readings.

After handoff I independently opened Strečka arXiv:1007.1870v1 and read renderer lines 108–134, the complete displayed §2.3 mechanism through equations (11)–(15) and its immediate explanation. The source uses spins ±1/2. It supports the attribution of tracing a decorating spin and discrete-Fourier expansion of the resulting log weight, not the P5 inverse-M theorem. The exact parsed response is archived in primary/strecka-v1-open.json; it is not a raw HTML/PDF archive. Additional renderer context 135–138 appeared but is not adopted as a premise. No new complete primary-paper audit, Lebowitz-paper read, literature nonexistence claim or priority claim is made.

There were **zero mathematical programs, enumerations, symbolic-computation tests, parameter scans and received-helper executions**. Two reviewer-written Python invocations via uv perform copying/identity/freeze bookkeeping only, not Ising calculations. Two initial guessed local filenames were absent; the actual request/ledger/source files were subsequently located and fully read. Those navigation failures are neither mathematical tests nor unresolved source gaps. The copied author freeze_metadata.py was never executed. This packet does not modify any original packet, repository, remote or other unit.

## 2. Exact finite model and positive definiteness: P5.1–2

P5.1 has finite nonnegative pair couplings and no fields or multispin terms. Its finite support is all sign configurations and is invariant under global spin flip, so the uncentered two-point matrix is the covariance. If a nonzero linear form had zero second moment, it would vanish on every sign vector; flipping a coordinate with nonzero coefficient disproves this. Thus the covariance and its nonempty principal blocks are strictly positive definite. This avoids any unproved inverse or singular-coupling limit.

Adding independent unbiased spins to a smaller graph yields a block-diagonal covariance, so proving the five-total-vertex statement proves every smaller case. The argument does not require a connected graph or a positive edge between the chosen pair. Empty or one-point off-diagonal statements are vacuous; zero couplings are legitimate finite parameters throughout.

## 3. One-spin trace and Walsh signs: P5.3–6

The trace over one spin gives exactly log[2 cosh(a s1+b s2+c s3+d s4)]. It is globally even on four signs. Its uniform Walsh expansion therefore contains only constant, pairs and the quartic product. This is a function identity with coefficient 1/16, not an expansion relative to the actual marginal measure.

For a selected pair, fixing the other signs gives the four-term cross difference. Applying cosh(u+v)cosh(u−v)=[cosh(2u)+cosh(2v)]/2 cancels the factors 2 and yields the displayed ratio in P5.4. Because cosh(2(a+b))−cosh(2(a−b))=2sinh(2a)sinh(2b)≥0, the cross difference is nonnegative at every residual field, even a negative field. Its average over the other four sign choices, divided by four, is exactly the pair Walsh coefficient: 1/4 times 1/4 is the full 1/16 normalization.

For P5.5 fix p=s1s2 and q=s3s4. There are four configurations for each (p,q). Their summed log weights equal 2log 2 plus 2log(A_p+B_q), where A_+=A, A_−=C, B_+=B, B_−=D. Taking the pq-signed sum cancels the constants and gives
\[
16Q=2\log\frac{(A+B)(C+D)}{(A+D)(C+B)}.
\]
Thus the factor **8** in the exponential is correct. Direct multiplication gives numerator minus denominator = −(A−C)(B−D). Each difference is the stated product of two nonnegative sinh factors. All sums of cosh terms are strictly positive. If any coupling vanishes, one difference vanishes and Q=0, with no discontinuous division argument.

After eliminating Y, all original pair terms not incident to Y must remain. P5.6 retains them: effective pair coefficients are those original nonnegative coefficients plus the nonnegative Walsh pairs just proved. Original pair terms contribute no quartic. The unique quartic is nonpositive. This is an exact marginal log density that includes its quartic, not a replacement by a pairwise ferromagnet. The proof uses the actual four-neighbor trace and cannot be applied to arbitrary previously marginalized interactions.

## 4. Both conditional cubic coefficients: P5.7–11

In the exact (X,Z) marginal, terms involving only Z cancel in the conditional ratio for X. The remaining odd-in-X term is a·Z+Q_X Z1Z2Z3. This proves P5.7 with a_i≥0 and Q_X≤0. An odd function of three signs has exactly the three linear Walsh characters and the cubic character, giving P5.8 without a distributional assumption on Z.

Differentiating the finite uniform sum defining c(q) multiplies the external cubic sign by the derivative's cubic sign, leaving its square 1. Therefore P5.9 is precisely the average of strictly positive sech² terms at finite arguments. It follows that c(Q_X)≤c(0).

I independently recomputed the factorization in P5.10. Pairing z with −z gives four times c(0) as the stated four tanh terms. The first pair equals 2sinh(2a1)/[cosh(2a1)+cosh(2(a2+a3))], and the second pair equals 2sinh(2a1)/[cosh(2a1)+cosh(2(a2−a3))]. Their difference is minus four times the product sinh(2a1)sinh(2a2)sinh(2a3) divided by the product of those denominators. Dividing by four gives exactly P5.10. Denominators are positive, including zero a_i; the coefficient is nonpositive and vanishes at the indicated degeneracies.

Eliminating X instead repeats the same valid argument for g=E[Y|Z]. The two calculations concern the same actual Z marginal, even though their Walsh linear coefficients differ. Thus c_f≤0 and c_g≤0 for an arbitrary chosen pair. No step assumes J_XY=0, a tree graph, independent conditioning spins, or positivity of the actual regression coefficients.

## 5. Actual-law residual, two-spin covariance and precision: P5.12–14

The projection P is the actual-law L² orthogonal projection onto span(Z1,Z2,Z3). Global flip gives mean zero for every spin and for the odd functions concerned, so an additional intercept is immaterial. Full support makes the Gram matrix invertible. Conditional noise X−f(Z) is orthogonal to all functions of Z; consequently PX=Pf, and likewise PY=Pg. With τ=T−PT, the exact Walsh expansion gives f−Pf=c_f τ and g−Pg=c_g τ. Walsh coefficients and actual-law projection coefficients are not identified.

Expanding the product of the two residuals eliminates its mixed terms by conditional expectation. The first remaining term is E Cov(X,Y|Z); the second is c_f c_g Eτ². This proves P5.12. Its second term is nonnegative by the two cubic signs, whatever the coefficients of PT.

For the first term, conditioning on all remaining three spins leaves the original two-spin pair coupling J_XY and arbitrary fields h,k. The weight products on the equal-sign diagonal and opposite-sign diagonal are e^{2J} and e^{−2J}; the fields cancel. Since the covariance of ±1 variables equals four times the two-by-two probability determinant, it is
\[
4(e^{2J}-e^{-2J})/Z_2^2=8\sinh(2J)/Z_2^2.
\]
This confirms P5.13, including its factor **8**, and proves nonnegativity without a field-sign restriction. It is zero at J=0.

The two-by-two Schur complement S is strictly positive definite, and s_XY is precisely its off-diagonal entry. Block inversion identifies the corresponding block of C^{-1} with S^{-1}. The off-diagonal inverse entry is −s_XY/det S, proving P5.14 and all pair signs.

## 6. Marginal closure and regression consequence: P5.15 and §6

For P0=C^{-1}, any principal block P0,BB is a positive definite Z-matrix. Choose s strictly above its largest eigenvalue. N=sI−P0,BB is entrywise nonnegative, including its diagonal, and its spectral radius is below s. The Neumann series shows P0,BB^{-1}≥0 entrywise. Cross blocks P0,AB and P0,BA are entrywise nonpositive, so P0,AB P0,BB^{-1} P0,BA is entrywise nonnegative. The Schur identity P5.15 consequently preserves nonpositive off-diagonals for the marginal precision. Positive definiteness follows from the actual covariance. There is no claim about an arbitrary new five-variable marginal unrelated to this total-size-restricted model.

The noisily observed positive-target application is the existing RS4 covariance implication. It uses an auxiliary Gaussian with the same covariance solely to prove a matrix sign statement for the actual best linear prediction coefficients. It does not Gaussianize the Ising law or establish a posterior identity. Within the P5 model and the RS observation hypotheses, this consequence is valid. The general RS3 condition for finite marginals of the infinite cubic state remains unpaid. This review gives no additional vote to my own RS proof or its existing independent review.

## 7. Six-vertex star: P5.16–18

The example is a genuine free zero-field two-body Ising tree with one center and five leaves, ε=1/4 for the four weak edges and B=2 for the fifth. Tracing the center gives the stated log cosh function. To extract the first-four-leaf quartic, average the fifth sign. The B→−B contribution can be changed to B→+B by flipping all four weak signs; their product is unchanged and log cosh is even. The overall normalization is therefore 1/16 on four weak signs, as displayed in P5.17; the constant log 2 cancels.

Applying the fundamental theorem of calculus once for each centered difference gives the fourfold integral over [−ε,ε]^4, again with prefactor 1/16 and no missing factorial. Its argument ranges from B−4ε=1 to B+4ε=3. Differentiation gives F0''''=2sech² x(2−3sech² x). Since cosh x≥cosh 1≥3/2 there, sech² x≤4/9<2/3. The integrand and the coefficient are strictly positive.

Independently, the center is unbiased and the leaves are conditionally independent given it, with conditional mean t_i H. Thus each diagonal leaf covariance is 1 and each off-diagonal is t_i t_j, giving C=D+ttᵀ with positive D_ii=1−t_i². Sherman–Morrison gives exactly P5.18, strictly negative for distinct leaves because every edge has finite positive coupling. The example therefore obstructs the automatic extension of the nonpositive-quartic decimation step; it does **not** disprove inverse-M. No inference from effective-quartic sign to precision sign is made.

## 8. Limits, attribution and conclusion

Every coupling is finite. Zero couplings, all pairs and disconnected models have been checked; infinite couplings or a singular covariance are not included. Covariance coordinates are distinct physical vertices. Repeated occurrences of a spin in a linear target can be combined, whereas repeating a covariance coordinate would create a singular matrix and is outside the inverse notation. There is no thermodynamic, critical-scale, observation-cardinality or observation-strength passage in the new theorem.

The needed old IM Schur mechanism and RS marginal/noisy-regression algebra are attributed as inherited inputs. The newly written elementary trace and cubic sign calculations are explicit, independently checked finite algebra. Strečka §2.3 supplies the established trace/Fourier mechanism under a different spin convention. The manuscript does not claim that the cited primary literature proves P5, that uninspected literature lacks a stronger theorem, or that five total vertices is an optimal theorem boundary.

All ten requested risks and all P5.1–18 formulas are covered by this review. **Mandatory mathematical, scope, attribution and transcription changes: 0.** The exact finite theorem and its deliberately limited star illustration may be adopted with this review. The arbitrary-size finite Ising inverse-M question, the actual infinite-cubic RS3 interface, and the original non-Gaussian conformal scaling-limit problem remain open in this packet.

