# Periodic magnetic pressure: complete independent proof review

**Unit Ising 3.3.9; batch 13; reviewer odd_response; 2026-10-11 UTC.** Author: root. This is the designated complete nonauthor review of [the main manuscript](periodic-magnetic-pressure.md) and [the final author handoff](../msg/periodic-magnetic-pressure.md). It is a proof review of the displayed finite and infinite lattice statements, not a review vote for the original conformal-limit problem.

## 1. Verdict and exact objects

**PASS, with one provenance clarification requested and completed before this final vote.** Every mathematical statement PM1--PM26 passes in its stated domain. In particular, the finite two-parameter estimate permits every real spatially constant background field. The actual patterned pressure is analytic for positive loading, the corresponding full-lattice Gibbs state is unique, and its first magnetic response is identified with the derivative used in the comparison. No unproved magnetic exponent or amplitude enters these conclusions.

The verdict binds these exact final bytes:

| Subject | Bytes / LF | SHA256 | Git blob |
| --- | --- | --- | --- |
| work/periodic-magnetic-pressure.md | 20,150 / 298 | f6358ebfadba96ec8df1e53f67e4fde8862dee29b391850dd4971af5f9893620 | 371292972bbb6e0d5e70617a46ffa4c788ee67b3 |
| msg/periodic-magnetic-pressure.md | 10,853 / 76 | d010ec8eb19fc526ea7db969ac6192192ea5f8dd90e8885a4c9d8eefa1c6f6ef | ac244510df9b5a835de8f55d7bdd56e07852c2bd |

Both original author objects were initially hashed and completely read in one nontruncated display: the main had the same identity above; the initial handoff was 10,153 bytes / 74 LF, SHA256 9bf37841a8b611402415bce31a039e69d2d229bc9e0b0f6ca12276f6ddfd41cc, Git blob d7582844e6fe5b0a0c4495cbfd92d10d66f1e6ee. The reviewer found that its source-audit entry incorrectly attributed unconditional fixed-source variance geometry to that old note. The actual already-read interface is real-response (17). Root corrected the attribution and recorded the original identity. The reviewer then hashed and read the complete final 76 LF handoff. The main did not change.

The reviewer supplied no formula, new mechanism, or text for the author main. The only requested author edit concerned the inherited source attribution above. This is a nonauthor audit following a routed task and disclosed author summaries; no blind-review claim is made. The reviewer's own odd-source-response branch is a different manuscript and is not used as a premise here.

## 2. Actual source reads and independence boundary

The reviewer read the current guide, ENTRY.md, input/problem.md and input/README.md completely at the beginning of this batch. The guide is root's captured batch-13-remote-AGENTS.md, 817 bytes / 30 LF, SHA256 49ff520dbef71839bf31dc590e8e94e1795d5ef27eb247341e09a6d159f16e25, Git blob 0f0b092d419aeb62b1cccce22a8c66929b38e05a. The mathematical intake is 36dd5e1c01205d9a62dc71c9704ccd316e4aabaa. Only this unit is writable; the old 234 files remain frozen.

For this review, the reviewer directly opened the [author-hosted FSS original](https://math.caltech.edu/SimonPapers/65.pdf), read the Section 2 model definition, Theorems 2.1--2.3, their connecting proofs, Lemma 2.4, the complete Theorem 2.1 proof, and Corollary 2.5 with its proof and caution. The relevant web-extracted range is 87--243. The local original PDF was independently hashed: 1,404,869 bytes, SHA256 108b70f69d707c77c46bb4d4870c9df43be635394d3013be043f8f1a566178e1. The reviewer also extracted and read PDF pages 3--6 and visually inspected their actual raster images, printed pages 81--84, to resolve the displayed operators, constants and trace proof. Theorem 2.6's statement is visible on the last page; its later proof and the rest of the paper were not newly read or adopted.

This is an additional application check of the same classical FSS theorem read by the two authors. It is not a third independent physical input. Its needed source content is precise: the common one-site measure may include a uniform field, no spin-flip hypothesis is imposed, the edge coefficient is \(J\), and the exponential flow cost is \(1/(2J)\). The rectangular periodic lengths are unrestricted by an evenness assumption. The transfer-operator argument, followed by approximation of the single-site measure, covers the Ising atomic measure.

The reviewer also read these inherited own-unit interfaces directly:

| Old file | Actual scope this review | Identity and use |
| --- | --- | --- |
| [source-audit](source-audit.md) | Complete 225 LF | 15,381 B; SHA256 97cd7f63af7d640842042426483c16de4d6cd89bc3e02a5722ee964c6ff9bdf4; blob a4e5655a4c0ba985fad8a7ea797c3e611f5e24f3. The original-state FKG/DLR pressure lower comparison and its exact limit order were checked. Its conditional amplitude remains conditional. |
| [real-response](real-response.md) | LF 85--135 and 200--260 | 18,411 B / 362 LF; SHA256 a253a6fcedd029ec83259942d397feaa53fd5584b2ce21432f3b19465586b0b8; blob 11da5317724ca6acf22f66e39651bbfabae14733. These ranges include the complete local GHS application, the actual source geometry (17), critical susceptibility divergence, and the critical-continuity application. |

No full reread of real-response, its peer ancestors, or all primary ancestors is claimed. Critical continuity, subcritical sharpness, GHS and multivariable Lee--Yang remain the established inherited inputs declared in the author main. The reviewer checks their present model and limit applications below. The author handoff's source-11 metadata excerpt and unsuccessful fresh literature routes were not separately rerun; neither supplies new mathematics to this review. No result from the trace-response companion is needed.

## 3. The original finite model and the Gaussian cell cost

Write \(\phi(x)=x_1+2x_2+3x_3\bmod7\). The six nearest-neighbor increments are \(\pm1,\pm2,\pm3\), exactly the six nonzero residues. Every phase occurs equally often on the torus of side \(7L\). For a phase function \(v\), the quotient Laplacian is
\[
 (-\Delta v)(k)=6v(k)-\sum_{\ell\ne k}v(\ell)
               =7v(k)-\sum_\ell v(\ell).
\]
Thus \(r=7\mathbf1_S-1\) has eigenvalue 7 and mean square 6. There is no multiplicity factor missing from the undirected nearest-neighbor Hamiltonian.

With \(u=r/7\) and \(A_i=\partial_i^*u\),
\[
 \sum_i\partial_iA_i=r,\qquad
 \sum_{x,i}A_i(x)^2=\langle u,r\rangle=\frac67|\Lambda_L|.
\]
Each nonzero term corresponds to one edge with one endpoint in \(S\); the two endpoints' \(u\)-values differ by 1. There are \(6|S|\) such unoriented edges and none within \(S\). If \(B\) is any other flow with the same divergence, then
\(\langle B,A\rangle=\langle\sum_i\partial_iB_i,u\rangle=\langle r,u\rangle=\|A\|_2^2\).
Hence \(B-A\) is orthogonal to \(A\), giving the exact minimum energy. This establishes precisely the stated optimization over flows, without a claim about the optimal Ising pressure constant.

For every fixed real \(H\), the finite reference model has the common single-site measure \(e^{H\sigma}(\delta_{-1}+\delta_1)\), satisfying the FSS integrability assumption. Translation invariance gives \(\mathbb E_H\sigma(r)=0\), including when its magnetization is nonzero. Applying FSS with \(a_i=sA_i\), then Jensen, proves
\[
 0\le \log\mathbb E_H e^{s\sigma(r)}
 \le \frac{s^2}{2\beta}\frac67|\Lambda_L|.
\]
The factor \(3/(7\beta)\), arbitrary real \(H,s\), mixed-sign perturbed field, and every integer \(L\ge1\) therefore all pass. The reference field alone must be uniform. This proof cannot be transplanted to arbitrary nonuniform backgrounds or arbitrary free boxes without further input.

At \(H=s=h\), the physical field is \(7h\) on \(S\) and zero elsewhere. This algebra is exact. Pressures are per original lattice site throughout.

## 4. Thermodynamic pressure, original-state identification and susceptibilities

The edge-cut argument is sufficient for existence of the fixed-periodic-field pressure: tiling by period-compatible boxes costs at most a constant times the cut surface. Taking the large-box limit and then the tile size to infinity gives identical upper and lower limits. Fixed and periodic boundary Hamiltonians differ from the free one by a surface term. Ratios normalized at zero field pay that term twice. No uniqueness assumption is needed at this stage, including at zero field below the temperature of phase coexistence.

For the prescribed infinite critical free state, the DLR conditional expectation in PM11 is a ratio of two finite partition functions with the same boundary spins. Each boundary Hamiltonian has absolute value at most \(\beta_c|\partial_eB|\); this yields the two-sided \(2\beta_c|\partial_eB|\) logarithmic error. Its per-site value vanishes on van Hove boxes. Averaging over the original exterior spins gives PM12 at each fixed \(h\). This identifies the pressure of the actual marginal on \(S\), with normalization per full-lattice volume, and does not presume an effective pair interaction on \(S\).

For PM13--PM15, the hypotheses are the unique, zero-field subcritical state and complete summability of \(G_\beta\). The resulting covariance Fourier transform is continuous, real and nonnegative. FSS's infinite-volume covariance-form estimate applies because that state is ergodic and is the unique limit of periodic volumes. Testing Fourier-localized finite sources gives \(\widehat G_\beta(k)\le1/(\beta\omega(k))\) away from zero. Only the quadratic-form inequality is used; an entrywise comparison with the lattice Green function would not follow.

The character identity is
\[
 \mathbf1_S(x)=\frac17\sum_{j=0}^6
 e^{\,2\pi i j(x_1+2x_2+3x_3)/7}.
\]
Absolute summability justifies summing it against \(G_\beta\). For the six nonzero characters the Laplacian symbol is 7, since their positive and negative frequencies exhaust the nonzero seventh roots. Therefore
\[
 7\chi_\beta^S-\chi_\beta
 =\sum_{j=1}^6\widehat G_\beta(k_j)
 \in[0,6/(7\beta)].
\]
All constants and density factors pass. The passage \(\chi_\beta\to\infty\) as \(\beta\uparrow\beta_c\) uses monotone convergence on each finite set to the unique critical state and its inherited divergent susceptibility. The error constant is uniformly bounded near \(\beta_c>0\). This is a statement about finite complete sums at subcritical parameters; it never subtracts two divergent critical sums.

## 5. Critical singularity and the actual patterned Gibbs state

The inherited FKG tiling proof in source-audit gives PM16 for the original state and every fixed finite cube. Its symmetric block magnetization has
\[
 \lim_{h\to0}\frac{1}{h^2|B|}\log\mathbb E_{\mu_c}e^{hM_B}
 =\frac{\mathbb E_{\mu_c}M_B^2}{2|B|}.
\]
For increasing cubes, the last quantity diverges: retain any fixed finite displacement set in its nonnegative overlap sum, let the cube grow, then let that displacement set exhaust the lattice. This order proves \(P(h)/h^2\to\infty\) without interchanging an infinite Taylor expansion. Convexity and \(P(0)=0\) imply \(hm(h)\ge P(h)\), hence \(m(h)/h\to\infty\). The inherited critical continuity and homogeneous GHS theorem give \(m(0+)=0\) and concavity of \(m\). These are statements for the actual nearest-neighbor model; no GHS theorem for a guessed trace Hamiltonian is invoked.

The finite Lee--Yang passage with zero source weights is sound. Positive weights \(7\mathbf1_S+\varepsilon\) give nonvanishing functions in each open half-plane. Their entire compact-uniform limit is the desired finite source transform. It is not identically zero, because its entire extension equals 1 at zero; Hurwitz therefore excludes half-plane zeros even though zero itself lies on the half-plane boundary.

For periodic volume \(n=|\Lambda_L|\), the branch of \(q_L(z)=n^{-1}\log L_{\Lambda_L}(z)\) real on \(z>0\) satisfies
\(\operatorname{Re}q_L(z)\le\operatorname{Re}z\) and \(0\le q_L(1)\le1\).
Thus \(z-q_L(z)\) is analytic with nonnegative real part and bounded real normalization at 1. The half-plane Carathéodory estimate gives compact bounds; the normal-family limit is fixed uniquely by the already-existing real pressures. This proves analyticity of the scalar patterned pressure \(Q_\beta(h)\) for \(h>0\). The reviewed claim concerns this pressure and its \(S\)-response; no unproved assertion about analyticity of every local observable is added.

The uniqueness proof also passes. In finite plus and minus boxes, convexity and convergence of the pressures imply convergence of their scalar derivatives to \(Q_\beta'(h)\). To identify those derivatives, fix a box radius \(R\). For an \(S\)-site farther than \(R\) from the finite boundary, boundary monotonicity squeezes its plus-box mean between the infinite plus mean and the corresponding radius-\(R\) plus mean; use the reversed squeeze for minus. Translation by \(S\) identifies the appropriate local environments. The boundary fraction vanishes at fixed \(R\), and then \(R\to\infty\). Since the source coefficient is 7 while \(S\) has density \(1/7\),
\[
 Q_\beta'(h)=\mu^+(\sigma_s)=\mu^-(\sigma_s),\qquad s\in S.
\]
In particular there is no additional factor 7 in the stated spin mean.

In a monotone coupling, the expectation difference at \(s\) is the expectation of the difference of its DLR functions
\(\tanh(7h+\beta\sum_{y\sim s}\sigma_y)\).
At finite \(\beta>0,h>0\), the minimum over the finitely many possible increments from flipping one neighbor from minus to plus is strictly positive. Telescoping over disagreeing neighbors proves PM20, so no neighbor of an \(S\)-site can disagree. Every nonzero phase has exactly one \(S\)-neighbor, since the six neighbor increments exhaust the nonzero residues. Equality of means already gives agreement on \(S\) itself. Countability then yields equality of the two full configurations almost surely. Thus maximal and minimal Gibbs states coincide, and all Gibbs states and periodic-volume local limits are identified. Uniqueness of a hypothetical trace specification is unnecessary.

## 6. Convex secants, response asymptotics and phase symmetry

The elementary lemma has the required convexity hypotheses on both \(F\) and \(G\). Put \(e=G-F\), \(0\le e(h)\le Ch^2\), and \(a=(1-\varepsilon)h\), \(b=(1+\varepsilon)h\). Convexity gives
\[
 \frac{F(h)-F(a)-Ca^2}{\varepsilon h}
 \le G'(h)\le
 \frac{F(b)-F(h)+Cb^2}{\varepsilon h}.
\]
For \(m=F'\) concave and \(m(0+)\ge0\), the ratio \(m(u)/u\) is nonincreasing. Integrating its linear bounds over the two secants gives respectively \(m(h)(1-\varepsilon/2)\) and \(m(h)(1+\varepsilon/2)\). The larger endpoint error is \(Ch(1+\varepsilon)^2/\varepsilon\), exactly PM21. Choosing \(\varepsilon=\sqrt{Ch/m(h)}\le1/2\) gives a coefficient at most \(1/2+9/4<3\), so PM22--PM23 pass. Concavity of \(G'\) is not assumed. The ratio follows from \(h/m(h)\to0\), and is not obtained by differentiating an error inequality.

For the independent cell parameter at fixed \(H\), \(E(s)\) is convex, minimized at zero, and lies between zero and \(C_\beta s^2\). Therefore, at \(s>0\),
\[
 0\le E'(s)\le [E(2s)-E(s)]/s\le4C_\beta s.
\]
The derivative here is taken with \(H\) held fixed, before evaluating \(H=s=h\). This distinction is respected in the main.

Translations by \(S\) act transitively within each phase. Multiplication of the phase vector \((1,2,3)\) by residues 2 and 3 yields respectively \((2,-3,-1)\) and \((3,-1,2)\) modulo seven, both signed permutations; negating them supplies residues 5 and 4, and global negation supplies residue 6. These cubic lattice automorphisms preserve the torus, interaction and patterned field and act transitively on the six nonzero phases. Their expectations therefore coincide.

Consequently \(E'(h)=\frac67(m_{S,L}-m_{Q,L})\). Passing to the unique patterned state yields
\[
 0\le m_{\beta,S}(7h)-m_{\beta,Q}(7h)
 \le\frac76\,4\,\frac3{7\beta}h=\frac{2h}{\beta}.
\]
This step needs only convergence of local means at the one actual field. It does not assume differentiability of a thermodynamic pressure at all neighboring mixed-sign fields. The critical all-phase and original-site-average ratios follow from this absolute error and \(m_{\beta_c}(h)/h\to\infty\).

## 7. Original source scale and the remaining obstruction

PM26 has a fixed nonzero nonnegative compact smooth source, all real large \(N\), the original critical-state variance, and a box of \(O_f(N^3)\) sites. Real-response (17) supplies \(V_N\asymp_fN^3\chi_{\lceil N\rceil}\), including the source plateau, displacement counting and fixed-ratio susceptibility convention already adopted by this unit. Substituting \(h_N=\|f\|_\infty t/\sqrt{V_N}\) into the proved bulk pressure comparison gives
\[
 |B_N|\,|P_{\beta_c,S}(7h_N)-P_{\beta_c}(h_N)|
 \le C_f\,t^2/\chi_{\lceil N\rceil}.
\]
The uniform window \(0\le t\le T_N\), \(T_N^2=o(\chi_{\lceil N\rceil})\), follows directly, including \(t=0\). Both quantities here are thermodynamic pressure expressions evaluated at a deterministic small field. A finite original-state moment generating function at scale \(N\) is not identified with either pressure up to this same error. The DLR surface error in PM11 has a distinct order and cannot be silently replaced by PM26.

The result supplies a vanishing independent error for interchanging these two bulk expressions in the old sufficient positive-defect certificate. It gives no upper bound on their common value. The critical singular response may exceed the quadratic cell cost by an arbitrarily large factor consistent with every proved estimate. Hence a uniform original-scale upper magnetic amplitude, a positive normalized fourth defect, and a variance-normalized zero certificate remain unproved by this branch.

The target still requires one fixed power normalization and \(\Delta\in(1/2,1)\), all-real-mesh \(S'\)-law convergence, all real Schwartz mixed moments, an actual real-Schwartz non-Gaussian witness, full OS including clustering, the prescribed two-point normalization and full finite-image Möbius covariance. This review certifies none of those existence claims. It certifies the finite comparison, its actual-state passages and its precisely delimited response consequences.

## 8. Verification record

This was a complete analytic review of the displayed author pair and the stated dependency ranges. The reviewer independently reconstructed every constant and limit argument above. No mathematical program, numerical enumeration, symbolic checker, simulation or old checker was run. Tool use consisted of source reads, PDF text extraction and image inspection, exact byte identities, and writing this new review with the prescribed tooling.

The only author correction triggered by this review was the handoff's source attribution; the main and all formulas stayed fixed. The review file was written only after the clarified handoff was frozen, hashed and fully read. All old own-unit files, all sibling units, concurrent manuscripts and uncommitted changes were preserved. No remote ref, Forum or other external mutation was made by this reviewer.
