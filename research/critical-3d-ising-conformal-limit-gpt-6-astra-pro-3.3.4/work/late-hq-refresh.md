# Late HQ refresh: unchanged proof and midpoint-equivalence supplement

Date: 2026-10-07, batch 8. Reader: reflection_gap, acting independently of the peer authors. This is a bounded pre-submission refresh, not a new audit of the whole repository.

**Result.** The newly pinned HQ source does not correct or replace any step of the proof already reconstructed in [hq-audit.md](hq-audit.md). Its main body through equation (60) is unchanged. The new equations (61)–(73) are an independently verified supplement: under an explicit susceptibility condition, the original centered midpoint and symmetric sources become equal in ordinary and reflected norm. This does not alter any claim or hypothesis used in [bond-source-limit.md](bond-source-limit.md) or its [independent review](review-bond-source-limit.md).

## 1. Fixed versions, retrieval, and read depth

The old fixed head is

    ebb004c0d9f62e2e27cd89c79249941493201241

and the refreshed head is

    db4d44703309c9d88a38273b44e4dd55c9b21060

All peer files are under the read-only directory research/critical-3d-ising-conformal-limit-2/msg/. Each new file was fetched twice through the GitHub plugin: once by the indicated blob and once by its full path at the refreshed commit. The returned content strings agreed exactly in all three cases.

| Source | Old blob | Refreshed blob |
| --- | --- | --- |
| [HQ main, old](https://github.com/TheorySwampland/ising-model/blob/ebb004c0d9f62e2e27cd89c79249941493201241/research/critical-3d-ising-conformal-limit-2/msg/anisotropic-contact-covariance.md) / [refreshed](https://github.com/TheorySwampland/ising-model/blob/db4d44703309c9d88a38273b44e4dd55c9b21060/research/critical-3d-ising-conformal-limit-2/msg/anisotropic-contact-covariance.md) | b40f98171767a6d13992d307873b901de4184b8b | 577686c156996263c9573fa4ab720585d3c9f46c |
| [HQ review, old](https://github.com/TheorySwampland/ising-model/blob/ebb004c0d9f62e2e27cd89c79249941493201241/research/critical-3d-ising-conformal-limit-2/msg/anisotropic-contact-covariance-review.md) / [refreshed](https://github.com/TheorySwampland/ising-model/blob/db4d44703309c9d88a38273b44e4dd55c9b21060/research/critical-3d-ising-conformal-limit-2/msg/anisotropic-contact-covariance-review.md) | 25723314cc9e57e100a8c8f8433086dcbe091f7b | 379ab0945dab2f38e9a8f795620f53ca79b0a582 |
| [Fusion adoption review](https://github.com/TheorySwampland/ising-model/blob/db4d44703309c9d88a38273b44e4dd55c9b21060/research/critical-3d-ising-conformal-limit-2/msg/anisotropic-fusion-adoption-review.md) | Not used for the old HQ audit | a0bc42f1bbc8a8862aa6892c0e8a21fd1af27506 |

The exact comparisons were as follows.

1. Let the old and new main-body strings start at the heading “Statement”. The new string up to the new heading “Midpoint source equivalence” is exactly the old body plus one newline. Thus every formula and proof sentence in (1)–(60), including HQ, alias removal, the third-coordinate matrix argument, and the axial supplement, is unchanged.
2. Before “Statement”, the only change is the sentence recording completed review: its scope changes from the axial supplement and (1)–(60) to both supplements and (1)–(73).
3. The entire old review is an exact prefix of the refreshed review. The added text is its dated midpoint-equivalence review.

The old main and review had already been read completely and independently reconstructed in this batch; that audit remains pinned to its old versions. In this refresh, the full added main supplement was read and reconstructed, not merely its stated theorem: new main lines 630–776, equations (61)–(73). The full appended review, lines 230–281, was read and compared with that reconstruction. The entire 113-line fusion adoption review was read. Its six underlying source files were not all reread for this refresh; the previously audited Dirichlet source and review are identified separately below. No claim of a fresh full audit of the thermal-tilt manuscript is made here.

The primary MMS input was also reopened directly: [Aizenman–Duminil-Copin, Proposition 5.1 and equation (5.4), arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4#S5.SS1). The proposition concerns the nearest-neighbor ferromagnetic model in general dimension. Its distance factor is \(d\), so it is \(3\) in the present application.

## 2. New statement with the actual sources and quantifiers

Every expectation is still in the fixed infinite-volume free critical nearest-neighbor Ising state on \(\mathbb Z^3\). Put

\[
G(z)=E[\sigma_0\sigma_z],\qquad
\chi_N=\sum_{|z|_\infty\le N}G(z),\qquad
r_N=\chi_N/N^2 .
\tag{L1}
\]

Fix \(f\in C_c^2(\{y_0>0\})\), with its fixed positive distance from the reflection plane \(y_0=0\). It need not be nonnegative. The actual sources are exactly

\[
\begin{aligned}
D_N^{\rm sym}
 &=\sum_x f(x/N)\,[K_1(x)-K_2(x)],\\
D_N^{\rm mid}
 &=\sum_x\left[
 f((x+e_1/2)/N)(B_1(x)-EB_1)
 -f((x+e_2/2)/N)(B_2(x)-EB_2)\right],\\
R_N&=D_N^{\rm mid}-D_N^{\rm sym}.
\end{aligned}
\tag{L2}
\]

Here \(B_i(x)=\sigma_x\sigma_{x+e_i}\) and \(K_i(x)=[B_i(x)+B_i(x-e_i)]/2\). The symmetric source is centered by cubic symmetry; the explicit midpoint centering is retained. For all sufficiently large real \(N\),

\[
ER_N^2=\operatorname{Var}R_N\le C_f r_N^{1/2},
\qquad
0\le \|R_N\|_\theta^2\le C_f r_N^2.
\tag{L3}
\]

These two inequalities are unconditional. Their vanishing conclusion requires \(r_N\to0\) along the scales in question. It is not a theorem here that \(\chi_N=o(N^2)\) on all scales.

## 3. Independent reconstruction of (61)–(69)

First, fixed-factor susceptibility enlargement costs only a constant:

\[
\chi_{AN}\le C_A\chi_N,\qquad A\ge1\ \text{fixed}.
\tag{L4}
\]

For \(M=\lceil AN\rceil\), each displacement in \(\Lambda_M\) occurs at least \((M+1)^3\) times among ordered pairs in \(\Lambda_M^2\). Positivity of \(G\) therefore bounds the variance of the block spin sum below by \((M+1)^3\chi_M\). Partition the block into \(J\le C_A\) boxes of diameter at most \(N\). Each box sum has variance at most its number of sites times \(\chi_N\). The ordinary covariance norm triangle inequality and finite-dimensional Cauchy–Schwarz bound the total variance above by \(J|\Lambda_M|\chi_N\). Since \(|\Lambda_M|/(M+1)^3\le8\), (L4) follows, including real \(N\) and rounding.

The already available actual infrared bound \(G(z)\le C(1+|z|_\infty)^{-1}\) gives a sharper bubble estimate than the uniform \(O(N)\) one. Set \(L=\sqrt{\chi_M}\ge1\). Cubic shell counting bounds the sum of \(G^2\) inside radius \(L\) by \(CL\). Outside it, one factor of \(G\) is at most \(C/L\), so the remaining sum inside \(\Lambda_M\) is at most \(C\chi_M/L\). The same bound holds if \(L>M\). Combining with (L4),

\[
\sum_{z\in\Lambda_{AN}}G(z)^2\le C_A\sqrt{\chi_N}.
\tag{L5}
\]

For distant pairs, the primary MMS comparison says \(G(u)\ge G(z)\) whenever \(|z|_\infty\ge3|u|_\infty\). Average over \(|u|_\infty\le\lfloor bN\rfloor\), where \(b=\min(\delta/4,1/2)\). This box is inside \(\Lambda_N\), has at least \(c_\delta N^3\) sites for large \(N\), and satisfies the comparison for every \(|z|_\infty\ge\delta N\). Hence

\[
\sup_{|z|_\infty\ge\delta N}G(z)
\le C_\delta\chi_N/N^3.
\tag{L6}
\]

This step neither assumes rotational invariance nor uses a pointwise continuum limit.

Reindexing the symmetric source gives the exact centered edge remainder

\[
R_N=\sum_x\left[a_{N,1}(x)(B_1(x)-EB_1)
-a_{N,2}(x)(B_2(x)-EB_2)\right],
\quad
a_{N,i}(x)=f((x+e_i/2)/N)
-\frac{f(x/N)+f((x+e_i)/N)}2 .
\tag{L7}
\]

The replacement of symmetric bonds by centered bonds is exact: each directional coefficient sum is \(\sum_x f(x/N)\), so their signed difference is zero. Taylor's theorem gives \(\|a_N\|_\infty\le C_fN^{-2}\), at most \(C_fN^3\) nonzero coefficients, and \(\|a_N\|_1\le C_fN\). All relevant spin endpoints remain in the positive half-space for sufficiently large \(N\).

For the ordinary variance, the Griffiths and Lebowitz bounds permit absolute values on the coefficients and bound the centered bond covariance by the two cross-pairing products. The inequality \(2ab\le a^2+b^2\), summation over displacement, and a fixed enlargement absorbing endpoint shifts then give

\[
\operatorname{Var}R_N
\le C_fN^{-4}N^3
\sum_{z\in\Lambda_{AN}}G(z)^2
\le C_fN^{-1}\sqrt{\chi_N}
=C_fr_N^{1/2}.
\tag{L8}
\]

For the reflected form, each endpoint in a bond and each endpoint in a reflected bond are separated by at least \(\delta_fN\). Apply (L6) to both factors in each Lebowitz product, and sum the absolute coefficient masses:

\[
|\langle\Theta R_N,R_N\rangle|
\le C_f\|a_N\|_1^2(\chi_N/N^3)^2
\le C_fr_N^2.
\tag{L9}
\]

Actual site reflection positivity supplies the nonnegative lower bound. This is a direct reflected-pair estimate, not an insertion of an extra reflection into an ordinary covariance slicing argument. Ordinary and OS estimates use different summations. Equations (L8)–(L9) prove (L3).

## 4. Independent reconstruction of the subsequence and response clauses

Suppose that on an already specified subsequence \(N_k\to\infty\), the variables

\[
X_N=cN^{\Delta-3}\sum_x\sigma_x\varphi(x/N),
\qquad c>0,\quad \Delta>1/2,
\tag{L10}
\]

are tight for one fixed nonnegative smooth compact test \(\varphi\ge1\) on \([-1,1]^3\). Such tightness follows from the field-law subsequence stated by the peer, but no existence of that subsequence is proved here.

Nonnegativity of \(\varphi\) matters at this step. The Ising fourth-moment bound gives \(EX_N^4\le3(EX_N^2)^2\). Paley–Zygmund applied to \(X_N^2\) implies

\[
\mathbb P(X_N^2\ge\tfrac12EX_N^2)\ge1/12.
\tag{L11}
\]

If second moments were unbounded on that subsequence, this lower bound would contradict tightness. They are therefore uniformly bounded. Positivity of \(G\), the plateau, and the block pair count imply

\[
EX_N^2
\ge c^2N^{2\Delta-6}(\lfloor N\rfloor+1)^3\chi_N,
\qquad
\chi_N\le C N^{3-2\Delta}
\tag{L12}
\]

on precisely the given subsequence. No identification with moments of a limiting law is involved. Substituting (L12) in (L3) yields

\[
\operatorname{Var}R_N\le C_fN^{(1-2\Delta)/2}\to0,
\qquad
\|R_N\|_\theta^2\le C_fN^{2-4\Delta}\to0 .
\tag{L13}
\]

For an actual positive-half observable \(F_N\), reflection Cauchy–Schwarz gives

\[
|(D_N^{\rm mid},F_N)_\theta
-(D_N^{\rm sym},F_N)_\theta|
\le C_fr_N\|F_N\|_\theta.
\tag{L14}
\]

Thus response convergence requires uniformly bounded comparison OS norms, or the corresponding explicit product tending to zero. The reverse triangle inequality controls the difference of the two source norms by \(C_fr_N\). It does not control the difference of their squared norms without another factor. Ordinary response convergence against uniformly \(L^2\)-bounded observables follows separately from (L8).

These statements hold at the original unnormalized insertion strength. They do not apply to the outgoing convention, whose coefficient discrepancy is first order rather than the second-order midpoint discrepancy in (L7).

## 5. Fusion adoption review and impact on this batch

The fully read fusion adoption review explicitly uses the old HQ equation (42); it says the new midpoint supplement is not an input to Dirichlet transfer. Its Dirichlet main and review blobs are respectively

    a51e8ffcc5823000693a74635c7f653fd8845463
    89abf0b5ea446ff8dcb36b5e8928b0ae91bcb4d6

These are the same complete texts already reconstructed for this unit's bond-source-limit review. The adoption review retains the field convention \(Q=PK\), actual-state RP, finite cutoff sources for the nonlocal ordinary filter, the point-test threshold \(2s>2m+5\), and the common-cut geometry for an arbitrary external spin pair. Its unrestricted single-nearest-neighbor-bond case gives the same \(Q\)-bond \(r^{-7/2}\) estimate used here. It does not replace that estimate by an outgoing-outgoing \(r^{-5}\) statement.

Its integrated ordinary response identity is also consistent with our inputs:

\[
\sum_x\operatorname{Cov}(Q_i(x),B_j(0))=\kappa P_{ij}.
\tag{L15}
\]

Indeed, the \(r^{-7/2}\) bound makes the sum absolutely convergent. Symmetrizing the second bond preserves it by translation invariance. The resulting matrix commutes with component permutations and has zero first component sum, hence is a scalar multiple of \(P\). Projecting the second component identifies that multiple with the absolutely summed \(Q\)-\(Q\) covariance, which is \(\kappa P\). The \(r^{-7/2}\) bound also gives an \(O(R^{-1/2})\) tail. This is an ordinary response sum including microscopic separations, not a lower bound at a fixed positive macroscopic gap.

The adoption review additionally discusses thermal-tilt results and their original \(N^{-2}\) coupling window. Those paragraphs were read for scope, but their underlying thermal proof was not newly reconstructed in this bounded refresh and is not an additional premise for any conclusion recorded here.

The impact is therefore limited and positive:

* The previously reviewed actual HQ theorem, its unique positive \(\kappa\), and the source-convention upper bounds are unchanged.
* The new independent supplement improves our previous unconditional \(O(1)\) ordinary variance estimate for mid minus sym to the explicit susceptibility bound (L3), and yields actual vanishing under the stated condition. Its fixed-power consequence is conditional on the already given tight subsequence with \(\Delta>1/2\).
* The ordinary covariance rates, compensated outgoing-source construction, actual fixed-seed low-frequency estimates, and derivative bounds proved in bond-source-limit remain valid with exactly their previously reviewed premises. No repair or repinning of those proofs is necessary.
* Equivalence of two insertions does not establish boundedness of either insertion's OS norm, does not create a nonzero separated mixed response, and does not supply a nonvanishing connected four-point amplitude. The original full-scale non-Gaussian conformal-limit problem remains open at those inputs.

No main research manuscript, navigation file, peer file, commit, or forum item was changed by this refresh. The bounded comparison and supplement review are complete; no broader repository screen is claimed.
