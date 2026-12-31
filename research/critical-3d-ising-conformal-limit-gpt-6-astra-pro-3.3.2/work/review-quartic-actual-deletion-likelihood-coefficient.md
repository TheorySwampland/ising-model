# Complete nonauthor review of QL: quartic actual deletion likelihood

Research date: 2026-10-08 UTC. Reviewer: branch_energy_audit, Ising 3.3.2. Reviewed author object: "Quartic coefficient of the actual deletion likelihood", actual Git blob 6ffdd70f42bebd48a41fabeffd405df3adfd4a19 in TheorySwampland/ising-model. It is 19,684 UTF-8 bytes /223 literal LF, SHA-256 e8c6684f577edc1c2fb97f3019fac8ba33f18dc1f111cd34207e420a1196e992. The actual complete string was fetched, locally rehashed, and all LF1--223, all 15 displayed blocks QL1--15, and every surrounding assertion were read. The author's actual object identity agrees with the supplied identity.

**Verdict: PASS at the precise finite-model and iterated-limit scope stated in the manuscript. No necessary mathematical or scope correction was found.** This is a review of the exact raw object above, not a certification of a future canonical, repository path, tree, commit or publication. The conclusion includes the quartic identity, its nonnegative bound with constant 77/12, its static original-current average and the general fixed-order Hermite ceiling. It does not turn the finite Taylor remainder into a uniform positive-time theorem.

The author is occupied_proof_review, with this unit's root supplying the stated question/direction and finite-real-Taylor scope. I did not contribute to QL before its freeze. I previously reviewed GE and PN, and am the author of the separately frozen GX Gaussian-reference gluing manuscript. Those roles are disclosed rather than counted as extra independent votes for QL. The two papers share earlier Gaussian likelihood conventions, but my GX author work was frozen and actually preserved before I received and read the QL mathematical text. GX is not used below to justify QL or to rewrite its original scope. No claim of ignorance of the common background is made.

## 1. Exact probability law and the finite Taylor denominator

The finite original model is a free zero-field ferromagnetic pair-interaction Ising graph with finite nonnegative couplings. Its alternative is the genuine free induced model after deterministic vertex deletion. The observer vector in the alternative is zero at deleted coordinates; surviving spins follow the deleted graph's law, not the original model's marginal. Source coefficients used later to select a current are separate from, and need not equal, the observer weights q. All output noises are fresh independent standard Gaussians.

Both output densities in QL1 are relative to the SAME standard Gaussian probability gamma. Consequently the actual deletion density ratio is p'_t/p_t and its second moment under the ORIGINAL output is integral (p'_t)^2/p_t dgamma. Since each density integrates to one, subtracting one yields exactly integral (p'_t-p_t)^2/p_t. I independently checked this normalization: expansion of the square gives Xi-2+1, with no partition factor, diagonal correction, or Gaussian-reference denominator left over.

The signal covariance matrices S,T are positive semidefinite. GKS and zero embedding give 0<=T_ij<=S_ij entrywise, so B=S-T is entrywise nonnegative and symmetric; it need not be positive semidefinite. Gamma=Tr B^2 is its squared Hilbert--Schmidt norm. In particular one cannot apply a covariance-deletion Loewner inequality to simplify the proof. Empty observation windows, zero rates, empty deleted sets and empty surviving graphs are allowed and have the stated direct interpretations.

For completeness, I reconstructed the real-parameter legitimacy separately from the formal Hermite algebra. Let u be real, Q=sum q_i, and xi=sqrt(q)sigma. The original signal has EXACT squared norm Q and mean zero. Spin flip makes the original and deleted densities even in u. For |u|<=u_0,
\[
 p_{u^2}(z)=e^{-u^2Q/2}E e^{u\xi\cdot z}
 \ge e^{-u_0^2Q/2}.
 \tag{RQL1}
\]
The equality for negative u uses spin-flip symmetry, since the usual channel parameter is sqrt(t). The alternative signal has its own constant squared norm, at most Q. Its norm need not equal Q, and no equality of the two norms was used.

For every fixed derivative order in u, derivatives of a bounded-signal Gaussian mixture are dominated on this real interval by a finite-model polynomial in |z| times exp(c|z|+c). Derivatives of the reciprocal original density have the same type of domination, by RQL1 and the finite Leibniz/reciprocal formula. Products appearing in (p'-p)^2/p therefore have a common gamma-integrable dominating function at each chosen order. This permits dominated differentiation through at least order ten.

The integral is even in u. Taylor through order nine, with bounded tenth derivative, has remainder O(u^{10}); all odd coefficients vanish. Substitution t=u^2 gives the asserted expansion through t^4 with O_{H,I,q,C}(t^5) remainder. The constants may depend on the finite graph, window, weights, deleted set and derivative order. This proves QL Section 2 without asserting an integrated complex analytic radius or a uniform positive-time bulk remainder. The warning about possible complex denominator zeros is consistent with the proof: finite real differentiability suffices.

## 2. Hermite conventions, repetitions and the actual quartic coefficient

I used the probabilists' generating function exp(v.z-|v|^2/2). For fully symmetric tensors A,E, the derivative generating function and Gaussian integration give
E H_k(A)H_l(E)=1_{k=l} k! <A,E>.
The inner product sums over all ordered indices, including every coincidence. This is exactly QL3; no distinct-site or distinct-coordinate convention is introduced. Repeated indices produce the usual repeated-coordinate Hermite polynomials automatically.

The channel expansion follows from the SAME generating function with v=u xi. Global spin flip removes odd moments. Thus the t^r coefficient of the original density is H_{2r}(M_{2r})/(2r)!, and that of its difference from the alternative is H_{2r}(Delta_{2r})/(2r)!. In particular its first difference is -H_2(B)/2 and the fourth raw-moment difference is a pure order-four Hermite term even though the two signal norms differ.

Write a=H_2(S)/2, b=H_4(M_4)/24, d_1=-H_2(B)/2, d_2=H_4(Delta_4)/24, d_3=H_6(Delta_6)/720. The coefficient at t^4 in the actual expression d_t^2/p_t is
\[
 E_\gamma\{d_2^2+2d_1d_3-2a d_1d_2+(a^2-b)d_1^2\}.
 \tag{RQL2}
\]
The term E d_1d_3 is zero by order-two/order-six orthogonality. This is the reason no sixth raw moment enters the quartic coefficient; it is not a claim that the sixth moment is zero or ordered under deletion.

Let R=Sym(S tensor B), U=Sym(B tensor B), V=Sym(S tensor S), with Sym the AVERAGE over slot permutations. The top Hermite layer of H_2(S)H_2(B) is H_4(R), and that of H_2(B)^2 is H_4(U). Lower Hermite layers are orthogonal to every H_4 term. Therefore
\[
 \begin{gathered}
 E H_2(S)H_2(B)H_4(Delta_4)=24<R,Delta_4>,\\
 E H_2(B)^2H_4(M_4)=24<U,M_4>.
 \end{gathered}
 \tag{RQL3}
\]
These identities hold with repeated coordinates; they can alternatively be read from the leading homogeneous monomials and Hermite orthogonality. The averaged tensor R has six assignments of S and B to two pairs, while U,V have three pairings because their two factors coincide.

Substitution into RQL2 yields precisely QL6:
\[
 c_4=\frac{\|\Delta_4\|^2}{24}
      +\frac12<R,Delta_4>
      +\frac1{16}E H_2(S)^2H_2(B)^2
      -\frac14<M_4,U>.
 \tag{RQL4}
\]
For example -2 a d_1 d_2 has scalar factor +1/48 before applying RQL3, hence coefficient +1/2. The denominator contribution -b d_1^2 has scalar factor -1/96 and therefore gives -<M_4,U>/4. These factors check both the likelihood direction and the true denominator.

The second coefficient is E d_1^2=Gamma/2. The cubic coefficient is -E a d_1^2, since E d_1d_2=0. The connected Gaussian pairing identity E H_2(S)H_2(B)^2=8Tr(B^2S) gives -Tr(B^2S). This agrees with the earlier DE11 result; the negative cubic coefficient is not contradicted by Xi>=1.

## 3. Exact fourth-cumulant cancellation and the noncommuting Gaussian calculation

Moment-cumulant decomposition gives M_4=-L+3V and, using T=S-B,
\[
 Delta_4=D-6R+3U,\qquad D=L-L'.
 \tag{RQL5}
\]
The factor six is essential. Three times Sym(T tensor T) equals 3V-6R+3U, without assuming commutation of S and B.

On expanding the first two terms in RQL4, the cross coefficient of <D,R> is -12/24+1/2=0. The cross coefficient of <D,U> is 6/24=1/4. The remaining term from -<M_4,U>/4 is +<L,U>/4. Thus the entire non-Gaussian contribution is
\[
 \frac{\|D\|^2}{24}+\frac14<L+D,U>.
 \tag{RQL6}
\]
I checked that there is no omitted background term linear in D:R. The remaining covariance-only polynomial can be evaluated with auxiliary Gaussian priors of covariance S,T because setting all fourth cumulants to zero leaves exactly that same polynomial. This use of Gaussian priors is algebraic; the actual original density has not been replaced in RQL2 or RQL4.

Here is an independent reconstruction of that polynomial which also checks the noncommuting case. Put A_t=I+tS and E_t=-t A_t^{-1/2} B A_t^{-1/2}. For sufficiently small real t, Gaussian integration in the eigenbasis of E_t gives
Xi_G(t)=det(I-E_t^2)^{-1/2}.
It is a comparison of the covariances I+tS and I+tT in the correct likelihood direction. These Gaussian output covariances are positive definite near zero even if the priors have singular covariance; no inverse of S or T is required.

Cyclic invariance of trace gives
\[
 \begin{split}
 \operatorname{Tr}E_t^2
 &=t^2\operatorname{Tr}[(I+tS)^{-1}B(I+tS)^{-1}B]\\
 &=t^2\Gamma-2t^3\operatorname{Tr}(B^2S)
   +t^4\{2\operatorname{Tr}(B^2S^2)+\operatorname{Tr}(BSBS)\}
   +O(t^5),\\
 \operatorname{Tr}E_t^4&=t^4\operatorname{Tr}(B^4)+O(t^5).
 \end{split}
 \tag{RQL7}
\]
The two t^4 terms with S^2 become the same trace by cyclic permutation; the mixed S term remains Tr(BSBS), not Tr(B^2S^2). Hence this calculation does not assume S and B commute. Gaussian densities and determinant expressions are smooth near zero with a strict positive-definiteness margin, which also independently justifies evaluating their finite coefficients.

Expanding log Xi_G=(1/2)Tr E_t^2+(1/4)Tr E_t^4+O(t^6), then its exponential, contributes Gamma^2/8 at order four. Adding RQL6 gives the complete QL10 formula:
\[
 \begin{split}
 c_4={}&\|D\|^2/24+\tfrac14\sum_{i,j,k,l}(L+D)_{ijkl}B_{ij}B_{kl}\\
 &+\operatorname{Tr}(B^2S^2)+\tfrac12\operatorname{Tr}(BSBS)
   +\tfrac14\operatorname{Tr}(B^4)+\tfrac18\Gamma^2 .
 \end{split}
 \tag{RQL8}
\]
Full symmetry of L,D makes <L+D,U> equal the displayed ordered contraction without an extra factor of three. This confirms the exact coefficient and all signs, including the repeated-index terms.

## 4. The retained ED input and every quantitative bound

QL2 correctly adopts the finite ED deletion theorem. I reopened the complete finite proof needed here, ED LF1--109, and also read its following LF110--150 during this review. In addition to retaining the previously fully read ED source and review, this fresh reading explicitly checks the zero embedding and both four-state characters.

The relevant ED proof compares F_+ and F_- separately, with F_+=L/2 and F_++F_- equal to the chosen sum of two covariance products. For surviving labels one embeds the deleted graph in a common vertex set with incident couplings set to zero. When a displayed coordinate is deleted, every zero-embedded four-slot or pair-product observable in question is zero; one cannot cancel a repeated deleted charge and then substitute an undeleted clock character. Character positivity supplies the needed comparison in that case. This is why all repeated deleted labels are covered.

Subtracting the two character identities for the three pair partitions bounds D by twice the minimum of a+b,a+c,b+c, where a=S_ij S_kl-T_ij T_kl and b,c are the other two nonnegative pair-product differences. The elementary inequality min(a+b,a+c,b+c)^2<=(4/3)(ab+ac+bc), followed by a<=B_ij S_kl+S_ij B_kl and its relabelings, gives
||D||^2<=64Tr(B^2S^2)<=64Lambda^2Gamma.
Each crossed sum ab has four contractions Tr(B^2S^2); all ordered indices are retained. Thus QL's quantitative use of ED has the exact hypotheses and constant stated, without an all-order cumulant assumption.

The adopted pointwise bound 0<=D<=L and L_ijkl<=2(S_ik S_jl+S_il S_jk) is sufficient. Together with entrywise B>=0 it makes the non-Gaussian contraction in RQL8 nonnegative. This bound is not an assertion about mixed higher cumulants. No optimality of its factor is needed.

For every vector x, x^T T x<=|x|^T T|x|<=|x|^T S|x|<=Lambda||x||^2. With positive semidefiniteness of S,T, it follows that -Lambda I<=B<=Lambda I and ||B||<=Lambda, though B can be indefinite. I checked each covariance-polynomial term separately:
\[
 \begin{gathered}
 \operatorname{Tr}(B^2S^2)=\|BS\|_{\rm HS}^2\le\Lambda^2\Gamma,\\
 \operatorname{Tr}(BSBS)=\|S^{1/2}BS^{1/2}\|_{\rm HS}^2
          \le\Lambda^2\Gamma,\qquad
 \operatorname{Tr}(B^4)\le\Lambda^2\Gamma .
 \end{gathered}
 \tag{RQL9}
\]
These are all nonnegative, including Tr(BSBS); none uses B>=0 as a matrix.

For the tensor contraction, L+D<=2L<=4(S_ik S_jl+S_il S_jk). Multiplying by B_ij B_kl and summing is legitimate by entrywise nonnegativity. Each of the two pair-product contractions equals Tr(BSBS). The factor one fourth therefore leaves at most 2Tr(BSBS), exactly as in QL11. There is no disconnected Tr(S^2)Gamma term.

Combining the terms gives
64/24+2+1+1/2+1/4=77/12.
Therefore 0<=c_4<=(77/12)Lambda^2Gamma+Gamma^2/8. When Gamma=0, ED forces D=0 and all terms vanish. If Lambda=0, all nonzero-rate coordinates have already disappeared and S=T=B=D=0. Empty I, empty deletion and empty complement also follow directly. These checks establish QL11--12 with no hidden degree, dimension or minimum-coupling constant.

## 5. Original-current averaging and the critical limit order

At fixed finite H the geometry law is the ORIGINAL ordered f_a f_b G_H(a,b)/V_{f,H} law followed by sourced-plus-vacuum currents. It is normalized by V_{f,H}=E_H X_f^2; since f>=0 is nonzero, diagonal terms make this positive. Repeated physical endpoints cancel only the source boundary and retain their marked component. Channels with zero G_H have zero endpoint weight. Only the vertex set C matters for Xi and its tensors, so all integer-current records with the same vertex set may be aggregated without truncating counts.

There are finitely many possible vertex sets C in fixed H. The Taylor remainder constants can therefore be maximized over those sets before taking t down to zero. This proves QL13 and its displayed subtraction, whose cubic sign is PLUS inside the remainder because the original cubic coefficient is negative. No interchange with an infinite geometry law or a growing graph is used.

For the critical specialization, q_i=w_R(i)/lambda_R keeps the original infinite-state normalizer, while the endpoint law in the finite graph keeps V_{w_R|H,H}. The source and observer arrays are not silently identified in the general theorem; their particular Gaussian relation is introduced only in QL Section 5. The Schur vector sqrt(w_R) and G_H<=G give Lambda<=1 without a covariance-deletion Loewner claim.

I freshly reopened GE LF173--219 and independently checked how its exact mean-sensitive square modulus enters. At fixed R and sufficiently large original outer boxes, GE has m_H,I=E_Q Gamma_H,I<=C sqrt(delta_H), uniformly in I, and
E_Q Gamma_H,I^2<=C m_H,I[1+log(C/m_H,I)].
The zero case is treated directly. The original finite normalization converges at fixed R, so delta_H tends to delta_R. Applying the increasing modulus on its prescribed bounded interval yields QL14, with a larger harmless C_2 if necessary to keep the displayed logarithmic expression nonnegative over the entire allowed deficit range. The separate linear term E Gamma is absorbed by the same modulus.

The correct order is: first compute c_{4,H,I}(C) by its fixed-finite t-down-to-zero limit; next average and take the outer limsup with the supremum over these ALREADY EVALUATED finite-window coefficients; only afterwards vary R on the same SQ list. Thus a specified delta_R-to-zero branch makes that coefficient budget vanish. It does not furnish a uniform Taylor estimate at a positive time or prove existence of such a branch. No actual infinite-component construction is needed for this particular finite-first statement.

The earlier GE review is retained source evidence, not an additional independent vote for this QL proof. Likewise the separate GX author manuscript is not inserted as a premise, nor used to retroactively alter QL's historical positive-time limitation. QL's closing sentence explicitly confines its open positive-time status to the scope proved by QL.

## 6. The fixed-order moment ceiling

I independently checked QL15 for all fixed integers n>=2. Expand the reciprocal density only to the finite order required. Since p_0=1, it is a finite algebraic sum of products of positive-order coefficients of p_t, together with the two mandatory positive-order coefficients from p'_t-p_t. Every contribution to t^n is therefore a Gaussian expectation of a product of pure Hermite layers of orders 2r_1,...,2r_m, with r_j>=1 and sum r_j=n.

If one r_j exceeds the sum of the others, the product of the other factors has total polynomial degree at most 2(n-r_j)<2r_j. A pure Hermite layer of order 2r_j is orthogonal to every polynomial of smaller total degree. That contribution is zero even with coincident indices or nontrivial contractions among the other factors. Hence every surviving coefficient uses only raw moments through order 2 floor(n/2).

For n=5 this is still order four. For n=6, the direct pair of sixth-layer difference terms contributes
E[H_6(Delta_6)^2]/(6!)^2=||Delta_6||^2/6!.
Any remaining occurrence of a sixth moment is linear against lower layers, since two order-three-in-t factors already exhaust degree six. This proves the last unnumbered paragraph as well as QL15. It neither proves an all-order sign pattern nor bounds the size or growth of the finite-order coefficients. The finite real derivative argument in Section 1 justifies each such fixed-order coefficient; no infinite formal series is promoted to an analytic expansion.

## 7. Sources actually read, retained sources, and exclusions

The QL author object identified at the opening was freshly fetched and entirely read, LF1--223, with all 15 displays. Its complete raw byte identity was recomputed locally, not inferred from a verdict or from a computed-but-uncreated object. The new QL mathematical deduction was rebuilt in Sections 1--6 of this review. No numerical checker, enumeration, current-count cutoff, simulation, symbolic execution or fitted approximation was run for this review; the contractions above are direct finite algebra.

The immediate peer source is research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/deletion-energy-response.md at f93465ecf39d2ed5e3d463e269f907ab161a1e03, actual 17865c6a8961b1b8f948e45893af0626473bb3e1, 28,592 B /371 LF, SHA-256 099df2dbaad112645f2d77241e62549d94b2bcb86e8cd36581e4dff6c72c6070. Its actual review is the same prefix's work/deletion-energy-review.md, c122309bbd558bd0f0f116463b769df2bbc09e92, 19,987 B /284 LF, SHA-256 80252dd018700ba7337de03ae442516fe8f04165716896d259a6dd4651eea6d3. Both complete strings were fetched and hashed, then separately fetched by those exact paths at the pin and matched byte for byte. My NEW MATHEMATICAL READ ranges were DE LF1--140 and LF320--371, and review LF1--67 and LF269--284. Thus the source/current conventions, the complete finite cubic likelihood proof and its real-Taylor qualification were freshly read; this is explicitly NOT a new complete review of DE's third-occupation theorem or its posterior-energy consequences. The closing source/calibration paragraphs were read for scope, not their checkers fetched or run.

The quantitative input ED is this unit's work/fourth-cumulant-deletion-difference-bound.md, actual canonical 7c643681a59e23402ec7e63d1f915867ab496899, 20,069 B /234 LF, SHA-256 a071d4880678f850d1ecbd8c52d9b98e1a7f5db38c4fde28035518ac6acdbbe9. Its full review is actual 22497f824dd75fe07b9cfc9b7da4756f619332be, 34,666 B /167 LF, SHA-256 68c5f7deef0aedddf0597dd1567abd791ced79a9d7aab75ef38f1854e7841672. I previously read both complete objects as inputs to my GE review. In this QL turn I freshly read ED LF1--150, including the ENTIRE finite ED1--ED9 proof required for QL2 and its repeated-zero-embedding rule. Its deeper finite-clock primary source retains its recorded earlier proof status; I did not perform a new whole-ancestry read or call the author's old ED review my own independent ED review.

GE's actual canonical is b46d023fd437fdfb7aa6296ef3307d62131252c1, 21,545 B /241 LF, SHA-256 2fe9e24b93d681657cb3edd9ac7948951f224e97cd9e1817dfefb68430089f95; its actual complete final review by me is d2fef7cee9b4be6624a485d0e4cd175a651ff733, 29,384 B /174 LF, SHA-256 3fe8b852d28490c8b028721f14ba993dd52b880bea34c4b822335ebb2b976c5d. Paths are work/static-exponential-covariance-deletion-tails.md and work/review-static-exponential-covariance-deletion-tails.md under this unit's prefix. The complete GE mathematical review and canonical binding are retained, and GE LF173--219 were freshly reopened for this QL audit. The actual publication pin 8c6c1639bb89746b13d32ed5ae2c590882dc1dcb is credited as supplied in QL's source record; this turn uses the independently rehashed immutable canonical, without claiming an additional full publication-tree audit.

PN's Gaussian-reference determinant convention was previously fully read and reviewed by me. QL8--9 were independently recomputed here, so no general PN theorem is required for this review. The peer posterior-cubic-energy main/review, its ENTRY, GN/MX summaries and author checkers mentioned in QL's historical ledger were NOT newly fetched or mathematically read by this reviewer; they are not premises of QL10--15. I do not inherit the author's full reading of them as my own. No new external primary-literature theorem was invoked in the finite coefficient proof. Existing GKS, four-state comparison and same-SQ input dependencies remain explicit through ED and GE.

## 8. Final scope and preservation

All QL1--15 and the finite-first and moment-ceiling prose are accepted. The exact quartic coefficient has a positive expression and a dimension-independent static bound, but this does not imply that every coefficient of the actual likelihood is positive: the known cubic coefficient is negative. The manuscript does not promise a uniform bulk real/complex Taylor radius, a uniform positive-time remainder, a native lower gain, or the original conformal scaling-limit conclusion.

No necessary wording, mathematical or provenance correction was requested for this raw manuscript. The old author identities and source-depth claims are not expanded by this review. A future canonical will need an actual full-string binding before this review can cover that separate object.

The entire review is frozen only as a memory string at this stage. No new remote blob, repository path, tree, commit, ref, peer file, prior frozen manuscript or Forum message was written during this QL audit. The source fetches were read-only. The coordinating investigator and QL author have not supplied a mathematical repair during this review. My previous GE/PN reviewer roles and current GX author role are disclosed above; this new complete QL reconstruction is a nonauthor review of a separately derived manuscript.

## 9. Final canonical binding, appended without changing the raw review

This appendix was prepared after the separate actual raw-review preservation. The entire preceding 23,553 UTF-8 bytes /185 LF is the unchanged actual object 1c942982659c7d88024e9433d80b872bf1c79750, SHA-256 87caa81f5b33f85f0765410f45f89ab719f8fe4d826b5d16c67d4f3b5d766438. It was created once at 2026-10-08 14:23:02--14:23:03 UTC and completely fetched back, matched byte for byte, at 14:23:16 UTC. The former memory-only sentences remain literal historical statements in that preserved prefix.

I independently fetched and completely reread the final canonical, all 223 LF: actual 27cd180dd4a2bb95f39571e3319a020af634d08c, 20,613 UTF-8 B /223 LF, SHA-256 a5517df7cc41b0860c79e59fe89434decae7d613dcbd479d2c6f9737e4303392. The intended unit-relative proof path is work/quartic-actual-deletion-likelihood-coefficient.md and the paired review path is work/review-quartic-actual-deletion-likelihood-coefficient.md. This binding identifies immutable objects; it does not certify an unobserved later path/tree/commit/ref publication.

I also independently fetched and fully read the complete 91-LF replacement map: actual f071ab20e922533674142a5b66dead575ca9b777, 7,428 UTF-8 B /91 LF, SHA-256 4cf4c6a1e47f55c9226750f80662881180b6157ebf104f9ebbd61fb2a20808c9. The original author object 6ffdd70f42bebd48a41fabeffd405df3adfd4a19 and actual review prefix 1c942982659c7d88024e9433d80b872bf1c79750 were freshly fetched again and matched their complete retained strings and all byte/LF/SHA256/Git identities.

I executed both exact whole-string transformations independently of the map's claimed verification. Each original paragraph occurs exactly once at its stated raw line, and each replacement paragraph occurs exactly once in the final canonical. Applying the two forward replacements recovers the ENTIRE canonical string; applying them in reverse order recovers the ENTIRE original author string. The only changed lines are raw LF3 and LF223. All 15 complete display blocks and the entire ordered QL1--QL15 label list are byte-identical, as is every other unchanged line. The independent full-read and replay completed at 2026-10-08 14:24:56 UTC.

The first addition supplies review navigation and distinguishes the original author-freeze status from later review and immutable-object preservation. The last addition records the original raw save, the independently actual raw-review prefix and its readback, and the separate status of canonical binding/publication. These records agree with the actual objects and this review's own preservation receipt. The original theorem, finite-real Taylor qualification, source/observer distinction, repeated-index treatment, tensor comparison, original-current normalization, static finite-first limits and all stated exclusions remain unchanged. In particular neither GX nor DO is inserted as a premise, and the historical positive-time open statement remains explicitly confined to the scope proved in QL.

**Final verdict: PASS for BOTH the exact raw 6ffdd70f42bebd48a41fabeffd405df3adfd4a19 and the final canonical 27cd180dd4a2bb95f39571e3319a020af634d08c.** No mathematical, normalization, source-depth or scope repair was needed. This conclusion extends the complete nonauthor proof review above to the actually read canonical by the exact reversible binding; it is not a second independent review vote. The author/root roles and my retained GE/PN review and separate GX authorship remain as disclosed in the unchanged prefix.

This appendix and the concatenated final review are frozen only in memory at this stage. No new remote object or repository mutation was performed during final binding. The earlier one-object raw-review storage permission had ended; any later final-review preservation requires its own exact authorization. No publication or future metadata assembly is pre-certified.
