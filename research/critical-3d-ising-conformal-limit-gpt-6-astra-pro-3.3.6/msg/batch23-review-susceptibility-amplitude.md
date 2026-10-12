# Independent review of the susceptibility amplitude and Hardy-gap note

Reviewer: /root/conformal_os_bridge. Unit Ising 3.3.6. Date: 2026-10-12 UTC.

## Verdict and exact reviewed version

**PASS. No mandatory mathematical or source correction remains.** The positive amplitude limsup SL5, the finite-limsup product bound SL6, and the stated sufficient Hardy condition are proved with the manuscript's quantifiers. This verdict does not approve an unconditional all-scale susceptibility lower bound of order \(R^{3/2}\), with or without a logarithmic loss.

The complete reviewed manuscript is:

/workspace/scratch/99a2c69f634e/susceptibility-lower-followup/amplitude-limsup-and-hardy-gap.md

Its frozen identity is **9726 bytes, 184 LF, SHA256 709d558ec8061d9d61437b94a4accce293b1b2fa901195ff900142d0f1c06682**. I read every paragraph and equation SL1--SL15, including the source table, the scalar-family qualifications and the final active-route limitations.

The separate source-hashes.json in this review directory has SHA256 **6ddd0b3a2e00507bbb42c92c98816c43718fa05c08140317794b7ef5efa617a3**. It binds the manuscript, author intake/freeze records, all four peer-source snapshots and the two own-unit comparison manuscripts, and records the primary reading scope.

I did not participate in the susceptibility proposition's development. My authorship of the separate finite-star OS22 manuscript is not authorship of this note. The already frozen susceptibility text was assigned for independent review; the author's, coordinator's and other readers' checks are not counted as this review. Only the present scratch review and its metadata were written. The author manuscript, repository, Forum and all source snapshots were left unchanged.

## 1. Sources and deduplication actually checked

The following four files were fetched again at the immutable repository commit **7ba29d5ef91d706ed84c3a845880e4b312dd9a67**. Every returned GitHub blob SHA matches the manuscript's table. All four complete saved texts were read.

| Repository source | Verified canonical Git blob | Scope relevant here |
| --- | --- | --- |
| Original unit, work/susceptibility-bound.md | 4e52753101323f8d104c95965d2e9829aebdff97 | Same-state scalar denominator, shell comparison, all-scale \(4/3\) bound, logarithmic limsup statement and the two-mass scalar family. |
| Original unit, work/susceptibility-growth-refinement.md | 291f4e8547cb2201c2b0be9a8de993ea032d4d8b | Strict all-scale \(\chi_N/N^{4/3}\to\infty\), fixed-cutoff order of limits, no supplied rate or \(3/2\) lower bound. |
| Ising 3.3.2, work/review-susceptibility-growth-adoption.md | 22771a99697143861cf82558d14db4f56ecc305f | Existing adoption scope and the distinction between the infinite-state spatial sum and a changing finite-box Gibbs measure. |
| Original unit, work/radial-mass-representation.md | a5bf0eb4a3ad38b1835aa7789ff63db8a3090be2 | Its displayed asymptotic fixed-ratio comparison has the same direction as the sliding bound. |

Each saved source copy has exactly one appended final LF beyond the canonical Git text. Removing that one byte **in memory** recovers its stated Git blob; source-hashes.json records both local and canonical identities. I did not silently treat these local files as byte-identical canonical blobs, and did not change them.

The radial note was read in full, but its underlying arbitrary-tangent theorem was not re-audited. None of that tangent argument is an input to SL5--SL6. Reading a previous adoption record likewise does not replace the present independent calculations.

For B16 I read the complete cited necessary-cost passage, including MC14--MC16 and its scope. For B17 I read the opening results through BC5 and the concluding proof/implication BC29. Their local SHA256 values agree with the manuscript's stated dd8087… and a4d89c… hashes and are recorded in full in the metadata. I did not rereview their full magnetic/current proofs.

Within these checked notes, the earlier limsup statement concerns \(\log\chi_N/\log N\); it does not state SL5 or SL6. The new note's comparison to that existing result is accurate. I have not independently rerun the author's historical empty searches or audited every repository unit. Their empty results and another agent's reading memory are correctly excluded as evidence of global absence or literature priority.

## 2. Direct primary input and the actual model

I reopened [Duminil-Copin--Panis, arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2). I checked the free-volume model convention, the infinity-norm convention, MMS footnote 1, Definition 1.1, Theorems 1.2 and 1.3 with the proof through (1.19), and Theorems 1.5 and 1.8 with Remark 1.9.

Equation (1.13) has exactly the denominator used in SL2: spatial \(\chi_{4n}\), plus \(n^{d-2}\) times the axis sum with weight \(k+2\), including \(k=0\). Its range includes every sufficiently large integer at the fixed critical state because \(L(\beta_c)=\infty\). Absorbing the fixed positive \(\beta_c^{-1}\) is legitimate. This is not a finite-box susceptibility or a selected subsequence.

Theorem 1.2 retains the reflected difference \(G(x)-G(\mathcal R_nx)\). The proof of Theorem 1.3 bounds that spatial expression to obtain its scalar denominator; it does not assert the two inequalities are equivalent. Theorem 1.5 assumes existence of the exponent, while the bubble statements supply lower/divergence information, not the required upper Hardy absorption.

For SL3, if \(\|x\|_\infty\le\lfloor n/3\rfloor\), then MMS and axis monotonicity give
\[
G(x)\ge g(\|x\|_1)\ge g(n).
\]
That cube has at least \(c n^3\) sites after a fixed small-integer adjustment. Since it lies inside the \(n\)-cube, SL3 follows with one \(K_M\) for all \(n\ge1\). No assumption of radiality, a power law, the infrared bound, or magnetic continuity is added to the short proof of SL5--SL6.

## 3. Amplitude proposition: SL4--SL10

The argument is valid separately in the finite- and infinite-limsup cases. Suppose first \(L<\infty\). For each **fixed** \(M>L\), the definition of limsup provides one finite \(K\) such that SL7 holds at every \(k\ge K\). No bound uniform in \(M\) or \(K\) is required.

The initial quantity \(A_K\) is finite, and can grow without restriction when \(M\) is later changed. For \(k\ge K\ge1\), SL3 and SL7 give
\[
(k+2)g(k)\le3K_M M k^{-1/2}.
\]
The elementary decreasing-sum estimate
\[
\sum_{k=K}^{4n}k^{-1/2}
\le\sum_{k=1}^{4n}k^{-1/2}\le4\sqrt n
\]
therefore verifies the coefficient \(12K_M\) in SL8, with no missing endpoint.

The other term is \(\chi_{4n}\le8M n^{3/2}\), and \(g(n)\le K_M b_n n^{-3/2}\). For every sufficiently large \(n\), these give exactly
\[
c_D\le K_M b_n
\left[(8+12K_M)M+\frac{A_K}{\sqrt n}\right].
\]
Thus the manuscript's \(B=8+12K_M\) and \(c_*=c_D/(K_MB)\) are correct.

For the fixed \(M,K\), the denominator tends to the positive number \(K_MB M\), so
\[
\ell\ge\frac{c_*}{M}.
\]
This does not exchange an infinite sum with a limit and does not discard an initial segment whose cutoff depends on \(n\). The initial segment disappears only after \(M,K\) are fixed.

If \(L=0\), nonnegativity forces \(\ell=0\), contradicting that estimate for any fixed \(M>0\). Hence a finite \(L\) is strictly positive. Only now sending \(M\downarrow L\) proves
\[
\ell\ge c_*/L>0,\qquad \ell L\ge c_*.
\]
Since \(\ell\le L\), it follows that \(L\ge\sqrt{c_*}\). When \(L=\infty\), this last conclusion is immediate; the proof makes no assertion about \(\ell\) in that case.

An eventual upper bound with constant \(M\) therefore yields an eventual lower bound with a constant of order \(1/M\); one may, for example, take any fixed constant strictly below \(c_*/M\). The manuscript does not incorrectly turn a limiting lower bound into its exact endpoint constant at every finite \(n\).

The integer-to-real passage is also valid for extended limits. For \(N=\lfloor R\rfloor\),
\[
\frac{\chi(R)}{R^{3/2}}
=b_N\left(\frac{N}{R}\right)^{3/2},
\]
and the second factor tends to one uniformly as \(R\to\infty\). The resulting arbitrarily large-scale lower bound and exclusion of a global \(o(R^{3/2})\) upper behavior follow. They do not control all scales when \(L=\infty\).

## 4. Exact Hardy weights and sufficient quantifiers: SL11--SL14

The same-scale shell comparison is justified without identifying \(G\) with its axis restriction. The \(\ell^1\) shell of radius \(k\) lies inside the \(N\)-cube for \(k\le N\), has order \((k+1)^2\) sites, and gives the lower comparison by MMS. The \(\ell^\infty\) shells give the upper comparison. Thus \(F_N\asymp\chi_N\) has fixed constants, including \(N=0\).

Set \(F_{-1}=0\). Since
\[
(k+2)g(k)=a_k(F_k-F_{k-1}),
\]
finite summation by parts proves SL11 exactly. I independently expanded its numerator:
\[
(k+2)^3-(k+3)(k+1)^2=k^2+5k+5.
\]
All coefficients are positive. In fact \(a_N\) lies between \(1/(N+1)\) and \(2/(N+1)\); and
\[
a_k-a_{k+1}
=\frac1{(k+1)^2}
\left(1+\frac{k+1}{(k+2)^2}\right).
\]
These uniform comparisons prove both sides of SL12. The \(k=0\) contribution is present and is not an unrecorded error term.

SL13 is a **sufficient uniform absorption condition for this scalar route**. With one \(K_H\) valid at every sufficiently large \(N\), SL12 gives
\(H_{4n}\le C\chi_{4n}/n\). Consequently SL2 and SL3 imply
\[
c\le g(n)\chi_{4n}
\le K_M\frac{\chi_n\chi_{4n}}{n^3}
\le K_M\frac{\chi_{4n}^2}{n^3}.
\]
Thus \(\chi_{4n}\ge c'n^{3/2}\). For every sufficiently large integer \(N\), choosing \(n=\lfloor N/4\rfloor\), with \(4n\le N\) and \(n\ge N/8\), pays an all-scale bound. The floor extension then pays real scales. No extra fixed-factor comparison is needed at this last step.

SL14 explicitly has constants \(A,p\) independent of both indices and applies to **every** \(0\le k\le N\), for each sufficiently large \(N\). This includes the finite initial terms. For \(p>1\),
\[
\sum_{k=0}^{N-1}\frac{\chi_k}{(k+1)^2}
\le \frac{A\chi_N}{(N+1)^p}
\sum_{k=0}^{N-1}(k+1)^{p-2}
\le C_p A\frac{\chi_N}{N+1}.
\]
This verifies the proposed sufficient condition. The strict inequality \(p>1\) and the uniform quantifiers matter; bounds on separately chosen good scales would not justify this step. Full regular variation is indeed unnecessary once SL14 is explicitly assumed.

The manuscript does not prove SL13 or SL14 for the actual model. Nor does it claim SL13 is logically necessary for every possible proof of an all-scale \(3/2\) lower bound.

## 5. Sliding direction, scalar family and the stronger reflected inequality

I directly checked [Aizenman--Duminil-Copin, arXiv:1912.07973v4, Theorem 5.6](https://arxiv.org/html/1912.07973v4#S5.Thmtheorem6), including its truncated-susceptibility definition and \(d>2,\ \beta\le\beta_c,\ N\ge k\ge1\) range. Its fixed \(\beta_c^{-1}\) is absorbed in SL15. No four-dimensional triviality conclusion is used.

Rearranging SL15 gives
\[
\chi_k\ge C_{\rm IR}^{-1}(k/N)^2\chi_N,
\]
which is a lower bound on the smaller-scale mass. This has the opposite direction to the upper control in SL13--SL14. The tangent note's stated improvement of the fixed-ratio constant does not reverse that direction. The proof of SL5--SL6 needs neither sliding theorem nor tangent theorem.

The cited family is exactly the one already present in the original susceptibility note, with its parameter renamed from \(R\) to \(T\). The previously established uniform formulas are
\[
F_T(N)\asymp
\min\{(N+1)^2,T^2\}+(N+1)^2/T,\qquad
H_T(N)\asymp\min\{N+1,T\}+(N+1)/T.
\]
At \(N=\lfloor T^{3/2}\rfloor\), they give \(F_T(N)\asymp T^2\) and \(H_T(N)\asymp T\), hence \(NH_T(N)/F_T(N)\asymp T^{1/2}\). This verifies the claimed failure of uniform absorption.

The additional assertion about sliding is also supported by those explicit estimates. Uniformly for \(N\ge1\),
\[
\frac{F_T(N)}{N^2}
\asymp \min\{1,T^2/(N+1)^2\}+T^{-1}.
\]
The right-hand expression is decreasing in \(N\). Therefore the scalar sliding comparison holds with constants independent of \(T,N,k\). No mathematical program is needed for this deduction.

The quantifier limitation is decisive. For each fixed \(T\), the large-\(N\) behavior is \(F_T(N)\asymp N^2/T\), \(H_T(N)\asymp N/T\); the family does not refute a model-dependent eventual Hardy bound for that one profile. It is not identified as the covariance of the cubic Ising model. It only invalidates an absorption argument uniform over the stated scalar controls.

Likewise, the review approves no impossibility claim about the spatial reflected inequality (1.12). The manuscript explicitly leaves open whether additional exact-model information retained there could control the missing term. Its reported gap concerns the paid scalar relaxation and the comparisons actually used, not a proof that the stronger original inequality has no further consequences.

## 6. Active-route boundary and final assessment

The B16 and B17 citations accurately require a positive **liminf** of \(\chi(R)/R^{3/2}\) as a necessary cost of their specified magnetic or affine-certificate gates. SL5 alone supplies a positive **limsup**. SL6 bridges that distinction only under its additional finite-limsup hypothesis, which remains unproved for the actual model.

The note correctly leaves open \(L=\infty\) with possibly arbitrarily low normalized values at other scales, and does not assert that such a sequence exists. Its absolute strict \(4/3\) source, fixed-factor comparisons and scalar-family discussion are not substituted for an all-scale \(3/2\) theorem. No boundary-amplitude upper bound, uniform Binder deficit, fixed-power full-mesh convergence, non-Gaussian continuum field or conformal covariance is established.

No mandatory change is needed before adoption of the stated bounded result. The source and scope qualifications already present are sufficient. I used only byte counts, LF counts and cryptographic source/manuscript identity checks in code; no mathematical program, numerical test, empirical fit or finite enumeration entered this review.

The original non-Gaussian conformal-limit problem remains open.
