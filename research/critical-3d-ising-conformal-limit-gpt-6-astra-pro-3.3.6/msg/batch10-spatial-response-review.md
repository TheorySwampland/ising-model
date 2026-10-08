# Independent review of the B10 spatial-response bridge

Unit: Ising 3.3.6. Reviewer: query contributor. Verdict: **PASS**, for the complete manuscript (SP1)–(SP16), including (SP9a), under the stated hypotheses and the expressly credited external inputs. No mathematical revision was requested.

## Object, roles and frozen history

Reviewed manuscript: [batch10-spatial-response-bridge.md](../work/batch10-spatial-response-bridge.md).

- Initial mathematical freeze supplied by the author: SHA256 7dc941967e0078c8df1d5dd4ea29fc7f5270df44b7ca26745296a863cb2b32fb.
- Reviewed source/scope-clarified mathematical freeze: SHA256 0641de02966e56c4564150dd681b2bc580c459b22399727fdb7cf0dc1f738403.
- Corresponding handoff at review: [batch10-spatial-source-note.md](batch10-spatial-source-note.md), SHA256 83929eef0cab90de39b80c1bcba7ef5ba03591c345a79e936fb76a806069fd60.
- Final canonical manuscript after review-only header and closing metadata: SHA256 2248a84855dd6701be418bc702c27ccd382d76c7f1eec271f9d3fb4cc6df2ad3.
- Final handoff after the corresponding review metadata update: SHA256 c8c63c1c477d3e0f4a30430740b6da7415c35e92b280cbc5161e9776676b1f08.

The two clarifications locate the current estimate in Appendix A.2, Proposition A.3, and make explicit that (SP15) is used in finite volume before the critical passage. No displayed formula changed. The reviewer checked the clarified file and its hash. After PASS, the author changed only review metadata; the reviewer checked the canonical header, closing record and final hashes without repeating the completed mathematical audit.

The endpoint contributor and coordinator are developers of this manuscript. The coordinator supplied (SP9a). This reviewer received the complete frozen manuscript after its development and had not supplied its mass, cone, or all-diagonal arguments. The review independently reconstructs the new claims rather than counting the coordinator's reading as another independent review. Previous participation in this unit's source and observation work is disclosed: the already reviewed source normalization and current completion are inherited inputs, and their earlier reviews are not counted again.

## 1. Positive-definite mass comparison

The finite tent kernel in (SP4)–(SP5) is valid for arbitrary nonnegative positive-definite lattice \(f\). With \(Q=[-L,L]^d\), its autocorrelation has a nonnegative Fourier polynomial. Multiplication of the positive spectral measure of \(f\) by that polynomial makes
\[
T(a)=\sum_z f(z)\,|Q\cap(Q+z-a)|
\]
positive definite. The sum is finite for each \(a\); no summability of \(f\) is needed. Thus \(|T(a)|\le T(0)\), and nonnegativity permits comparison with the mass on \(a+Q\).

The geometric constants were checked directly. For \(r\ge4\sqrt d\),
\[
L=\lfloor r/(4\sqrt d)\rfloor\ge r/(8\sqrt d);
\]
the tent support is inside the ball of radius \(r\), its maximum is \((2L+1)^d\), and it is at least \((L+1)^d\) on \(Q\). Consequently every translated cube has mass at most \(2^dS_f(r)\). A cube tiling uses \(O_d((1+a)^d)\) cubes to cover the ball of radius \(ar\). For bounded \(r\), \(0\le f\le f(0)=1\) and \(S_f(r)\ge1\) complete the argument. Floors and noninteger radii introduce no exceptional range.

Applying this result to \(G\) and \(G^2\) is legitimate: the former is the actual covariance and the latter is the covariance of the actual product of two independent spin replicas. Shell decomposition of the full Gaussian sum has a summable factor \(e^{-n^2/2}(n+2)^d\). This verifies (SP6) for the full physical source, not only for a compact truncation. The result is an upper mass-doubling statement, not a lower growth estimate.

## 2. The cubic boundary rows and every diagonal choice

For a boundary point \(|i|>R/2\), choose a maximal coordinate \(k\). In the selected inward closed orthant and maximal-\(k\) sector,
\[
|i_k|\ge R/(2\sqrt3),\qquad |z_k|\ge |z|/\sqrt3,
\]
so \(i\cdot z\le-R|z|/6\). If \(|z|\le R/3\), the squared-distance estimate places \(i+z\) in the original observation ball. Coordinate permutations and reflections assign at least \(1/3\) and \(1/8\) of the relevant mass to these closed sectors. Ties create overlap, which is harmless for lower bounds. The inner-ball case and the diagonal term for bounded \(R\) give exactly the uniform row comparison (SP8).

The Gaussian-source input gives \(s_-\asymp s_+\asymp\lambda_R/R^3\). Combining this with the row comparison verifies (SP9), including the direction of its ratio factors. The Perron-adapted coefficient is at least the uniform coefficient by the previously proved Cauchy estimate.

For (SP9a), let \(T=c^{1/2}D_u\). The implication
\[
T^*T\preceq I\ \Longrightarrow\ TT^*\preceq I
\ \Longrightarrow\ cD_{u^2}c\preceq c
\]
requires neither invertibility nor positive weights. Evaluating its quadratic forms on the all-ones vector gives
\[
\sum_i u_i^2 b_i^2\le\sum_i b_i.
\]
The already established uniform row bounds then give the claimed upper estimate for \(\sum_i u_i^2\), and multiplication by \(s_+^2\) yields the upper estimate for \(A(u)\). The feasible uniform choice gives the matching lower bound for the supremum. Negative signs, if allowed, only conjugate the normalized covariance by a diagonal orthogonal matrix.

This proves the entire main comparison (SP1). In particular it controls all admissible diagonal choices on the specified ball, including singular covariance matrices and zero observation weights; it makes no claim about other observation sets or general channels.

The probability \(\nu_R\) in (SP10) is normalized. Its displayed reciprocal effective-volume expression follows from (SP6) and \(N_R\asymp R^3\). The ordinary Cauchy inequality points in the reverse direction from the missing anti-concentration estimate, as stated.

## 3. Primary intake and the published lower-bound application

The reviewer directly opened [Duminil-Copin–Panis, fixed v2](https://arxiv.org/html/2404.05700v2), read the complete proof of Theorem 1.3 and the proof of Theorem 1.8, and checked the introduction's MMS inequalities and sharp-length definition. The lower bound used in (SP11) is HTML (1.41), with its \(d=3\) factor \(n^{-3/2}B_{4n}^{-1/2}\). The target is the critical free nearest-neighbour model, where the sharp length is infinite. This is a check of the stated published input and its application, not a new full audit of Theorem 1.2's reflected-current proof or every ingredient of that primary paper.

The conversion in (SP12) was independently reconstructed. For \(|x|\le R\), \(|x|_1\le\sqrt3R\le n=\lceil3R\rceil\), so MMS has the required lower direction. Since \(n\le4R\), the cube of radius \(4n\) is contained in the Euclidean ball of radius \(16\sqrt3R<28R\). Positive-definite mass doubling controls this bubble by a fixed multiple of \(\mathcal B(2R)\). These facts give exactly the two powers of the bubble in the final ratio lower bound. The infrared corollary is only of order \(R^{-2}\). Neither the application nor the marginal-profile diagnostic supplies a scale-independent positive ratio.

The source distinction is accurately maintained: the main comparison (SP1) is independent of this published lower-bound application. Exponent existence is not inserted as an assumption into that main result.

## 4. Original current marks, two visits and the inequality direction

The reviewer directly opened the [dated Aizenman–Duminil-Copin author PDF](https://www.unige.ch/~duminil/publi/20194dising.pdf), checking Lemma A.1 and its proof, Corollary A.2 and its proof, Proposition A.3 with its proof, and (2.11)–(2.14). The appendix location is A.2, Proposition A.3; the later subsection A.3 concerns spectral representation. The two-visit reconstruction and the disentangling direction agree with that primary. No byte identity with a separately fetched arXiv PDF is claimed.

Independently of that bibliographical check, the manuscript's normalization can be verified directly. For fixed marks, switching changes the event of visiting both observers to the event that the second observer connects to the common source of two currents, with factor \(G_{xi}G_{iy}/G_{xy}\). Conditional on a complete vacuum component excluding that common source, the exterior source ratios lie in \([0,1]\). The elementary product inequality used in the manuscript therefore has the required avoidance direction. Removing the nonnegative vacuum connection term and then mixing with \(w_xw_yG_{xy}/C\) cancels the source-pair correlation. This gives (SP13).

Coincident source labels are kept as empty parity, not discarded. Coincident observer labels satisfy the bound directly. Terms with a zero correlation have zero relevant mass and are omitted before forming a conditional ratio; no division by a zero-probability sector is needed.

For two independent copies of the complete sourced-plus-vacuum component, the second-moment computation uses squared visit probabilities. Its normalization is
\[
EZ=A,\qquad EZ^2\le4(us)^TM(us)\le4A.
\]
For \(A>0\), the second-moment inequality gives \(P(Z>0)\ge A/4\); for \(A=0\) the assertion is immediate. If some \(u_i=0\), \(\{Z>0\}\) is only a subset of the whole observed collision event, which suffices for (SP14).

In the fourth-cumulant identity, summing the fixed-pair switching formula with four nonnegative source weights gives (SP15) with factor \(1/(2C^2)\). The true deficit is the two-sourced-current connection probability averaged under the same ordered mark prior. The independent components in (SP14) instead contain two extra vacuum currents. The classical comparison increases the event probability in passing to those components:
\[
\delta\le P(K\cap K'\ne\varnothing).
\]
A lower bound for the latter cannot be substituted for a lower bound for the former. No reverse inequality is proved or tacitly used.

## 5. Critical limits and final scope

The reviewer read the relevant fixed-source and summable-source passages of [current-fk-completion.md](../work/current-fk-completion.md), canonical SHA256 7e80d21e1cb076158774b3f9e53ec958c41a4996ec57fb82668508a5b0c8eec5. Its total-variation result concerns complete finite rooted records. That is sufficient for the entire collision event of two independent marked components: product total variation also tends to zero.

The order in the clarified manuscript is correct. Prove (SP13)–(SP16) in finite volume at a fixed finite source; pass to the actual critical source-plus-vacuum records; then use the uniform mark-tail truncation estimate for the chosen fixed nonnegative summable source. The left-hand deficit passes by bounded spin moments. The two-sourced-current identity (SP15) is used before this passage, so no extra completion theorem for a different two-sourced-current record is needed. Only afterwards is \(R\) varied. No scale-uniform component-tail rate or interchange with an \(R\to\infty\) limit is claimed.

The earlier Gaussian-source normalization manuscript, canonical SHA256 0fbd8b4b89148c296f70a4780185a1bfe14edff27be1926a6e76e501030b7939, was consulted as the reviewed input. Its old review is not recounted as a new contribution here.

**Final verdict:** all new claims (SP1)–(SP16), including (SP9a), pass this complete nonparticipant review. The actual missing fourth-deficit bridge and spatial anti-concentration estimate remain missing. No exponent, non-Gaussian critical scaling limit, full-mesh convergence or conformal covariance follows. No numerical experiment or additional model scan was needed.

