# Independent review of Development 57: sixth frames and the mixed contraction

**Unit:** Ising 3.3.5. **Development reviewed:** 57. **Date:** 2026-10-12 UTC.
**Reviewer:** /root/fixed_time_oct12.
**Verdict:** **PASS**, within the precise hypotheses and conclusions SF-1 through SF-40 of the frozen manuscript identified below.
**Required mathematical amendments:** none found.
**Original non-Gaussian conformal full-limit problem:** **OPEN**.

This is one complete nonauthor review of the frozen Development 57 package. I am not its principal author or coauthor, did not derive its frame templates or resolvent argument, and did not contribute to its proof before the author freeze. I separately authored Development 58; Development 57 is not an input to that derivation, and Development 58 is not an input to the manuscript reviewed here. Root's author checks and this review are distinct. The author's historical zero-review count is left unchanged.

## 1. Exact reviewed objects and read scope

The reviewed directory is the existing unit's work/restart-2026-10-12-0118 directory.

| Object | Bytes | LF / CR | SHA256 | Git blob SHA |
|---|---:|---:|---|---|
| sixth-frames-and-mixed-contraction.md | 31206 | 448 / 0 | 21bc975d820eb57717717a0c2bb25476cfcdba8f3e9fdfe162744ef5c3e843f8 | f55a96ff7ff323d90ab1ebf85ed65bc23d9d83e6 |
| sixth-frames-and-mixed-contraction-source.json | 12531 | 188 / 0 | 58ce40d9c27e970e177978c737ba86a93e1dfa2e31112e773647993d915a7244 | 3290850b7031e3b3e7a703c127e286df3a6ed0a8 |

Both identities were recomputed from actual local UTF-8 bytes and match the parent-supplied freeze and the author-source manuscript binding. The source JSON was parsed and read in full. A hash is an identity check, not a mathematical check.

The entire 448-line manuscript was read. An initial combined output was truncated in a later chunk; the complete untruncated 250-448 repair, together with visible 1-160 and 161-249, covers the entire body. The author source was also read in a separate untruncated 1-188 output.

The direct prior source inspected in full is Development 56's sixth-energy-without-coupling-monotonicity.md, 422 LF, blob 208848542d834d7a97873ffe0efe968f849f4a74. The relevant older eighth-cumulant-relative-energy.md material was freshly read only through line 245 of 480, blob d0e502a747927894998b090389293c6e9e37f492. This includes the fourth-frame input, the old mixed fee and its declared monotonicity premises. It does not constitute a complete new review of Development 55. Exact identities and the bounded read roles are recorded in the companion review-source JSON.

No new full read of the external Sylvester paper, an older independent-review body, or another unit is claimed. The physical sixth-sign input is the explicit finite three-replica reconstruction in Development 56; its external attribution remains that source's attribution. No external all-order theorem is silently substituted.

## 2. The finite statement and its quantifiers

The general pure-tensor theorem concerns every finite zero-field ferromagnetic pair-Ising graph, arbitrary nonnegative observed rates, and the complete ordered tensor
\[
 A_{ij}=\operatorname{Cov}_0(s_i,s_j),\qquad
 s_i=\sqrt{q_i}\sigma_i,\qquad
 P=-\kappa_4(s^{\otimes4}),\qquad Q=\kappa_6(s^{\otimes6}).
\]
After literal removal of rate-zero tensor coordinates, \(\rho=\|A\|_{\rm op}\). The conclusion is
\[
 \|Q_{p\,|\,6-p}\|_{\rm op}\le16\rho^3,\qquad p=1,2,3,4,5.
\]
It concerns every signed input in the corresponding Hilbert tensor space. It is not confined to product inputs or distinct physical positions. All repeated occurrence labels remain in each sum.

This pure statement imposes no source adaptation. Only the later mixed-source application introduces the original \(w\), \(F_i=E_0(X_w\sigma_i)\), \(q_iF_i\le\alpha w_i\), and the source-active block. On that block \(\rho\le\alpha\). I checked that the manuscript does not apply this latter inequality to an arbitrary-rate pure block that lacks the adaptation assumption.

If the observed set is empty, the statement is empty. Otherwise \(A_{ii}=q_i>0\) at a positive-rate observation, hence \(\rho>0\). The limiting resolvent parameter is therefore used only where its stated positive denominators make sense. The conclusion itself needs no division by \(\rho\), \(T_0\), or a source mass.

## 3. The unchanged marked-root identity and SF-12

Fix a physical single source at \(x\) and a physical root at \(a\). When \(G_{xa}>0\), the probability measure is precisely the source-\(\{x\}\triangle\{a\}\) current together with a vacuum current, normalized by \(G_{xa}Z^2\). Scaling the source to \(s_x\) cancels from this normalization. The marked component is the complete component of the union and includes its root. The \(x=a\) double-vacuum case retains its marked component, including a singleton component.

For the complement covariance \(A_C\), define \(B_C=A-A_C\), with zero extension on removed vertices, and \(D_C=P-P_C\). The prior source gives
\[
 0\le B_C\le A,\qquad P_C\ge0,\qquad D_C\le P.
\]
The last inequality has only the displayed direction. No assertion \(D_C\ge0\) is needed or made.

Differentiating the exact covariance identity twice and four times gives, with every occurrence label retained,
\[
 P_{xaij}=2A_{xa}E B_{C,ij},
\]
\[
 Q_{xabcde}
 =2A_{xa}E D_{C,bcde}
 +4A_{xa}E(B_{C,bc}B_{C,de}
           +B_{C,bd}B_{C,ce}
           +B_{C,be}B_{C,cd}).
\]
The factors agree with expansion of the squared partition-ratio likelihood. For each product, bound one factor by its full covariance entry and pay the other by the exact preceding mean identity. This proves
\[
 Q_{xabcde}\le
 2A_{xa}P_{bcde}
 +2(A_{bc}P_{xade}+A_{bd}P_{xace}+A_{be}P_{xacd}).
\]
Its lower bound \(Q\ge0\) comes from the independent physical sixth-sign proof, not from an unproved sign of \(D_C\).

If \(G_{xa}=0\), \(x\) and \(a\) belong to different positive-coupling physical components. The joint cumulant containing both splits into independent families and is zero, including collision patterns among the remaining occurrences. There is no division by a zero covariance or definition of a substitute current law. The right-hand side remains nonnegative. Positive-rate scaling and rate-zero slots cause no extra exceptions.

This verifies SF-6 through SF-12 and the unrestricted choice of source, root, and singled occurrence used in the frame proofs. Applying the exact identity to a temporary physical single source does not require that single source to satisfy an adaptation inequality.

## 4. Fourth frames used in the argument

For every pairing of four labelled occurrences, the same root identity gives
\[
 0\le P_{ijkl}\le2A_{ij}A_{kl}.
\]
The two old frame estimates used in SF-13 and SF-14 follow directly. For the one-to-three cut, choose different allowed pairings in the two copies:
\[
 \sum_{b,c,d}P_{ibcd}P_{jbcd}
 \le4\sum_{b,c,d}A_{ib}A_{cd}A_{jc}A_{bd}
 =4(A^4)_{ij}.
\]
The contraction is the path \(i,b,d,c,j\). Absolute values on the external test vector and the spectral norm of \(A^4\) give \(2\rho^2\). For the two-to-two cut, the cross pairing bounds the positive kernel by \(2A\otimes A\), giving the same norm.

These are legitimate estimates for signed inputs. They assert neither entrywise \(A^k\le\rho^{k-1}A\) nor a positive-semidefinite order for the fourth tensor. Their earlier attribution in Development 55 is retained.

## 5. All sixteen products in the one-to-five Gram estimate

I checked the complete five-template table in SF-16 by hand. Expanding the two SF-12 bounds with roots \(a\) and \(b\) gives four possible fixed covariance edges in each copy:
\[
 E\in\{ia,bc,bd,be\},\qquad F\in\{jb,ac,ad,ae\}.
\]
Each remaining fourth tensor can be bounded using any matching. The following representative completions retain the required fixed edges; permutations of \(c,d,e\) give their stated multiplicities.

| Fixed edges \(E,F\) | Multiplicity | First matching | Second matching | Single alternating path |
|---|---:|---|---|---|
| \(ia,jb\) | 1 | \(ia,bc,de\) | \(jb,ad,ce\) | \(i,a,d,e,c,b,j\) |
| \(ia,ac\) | 3 | \(ia,bc,de\) | \(ac,bd,ej\) | \(i,a,c,b,d,e,j\) |
| \(bc,jb\) | 3 | \(bc,ia,de\) | \(jb,ad,ce\) | \(i,a,d,e,c,b,j\) |
| \(bc,ac\) | 3 | \(bc,id,ae\) | \(ac,bd,ej\) | \(i,d,b,c,a,e,j\) |
| \(bc,ad\) | 6 | \(bc,ia,de\) | \(ad,be,cj\) | \(i,a,d,e,b,c,j\) |

The counts are \(1+3+3+3+6=16\): one pair with both external fixed edges, three in each of the two one-external cases, three with the same interior endpoint, and six with different interior endpoints. Each first matching covers exactly the six occurrences in the first copy, and each second matching does the same for the second copy. Every representative path alternates between the two matchings and uses all five internal summation labels exactly once.

Each product has coefficient \(2^4=16\): two from each sixth root term and two from each fourth pairing bound. Summing the five ordered internal labels gives precisely \((A^6)_{ij}\) in each of the sixteen cases. Thus
\[
 \sum_{a,b,c,d,e}Q_{iabcde}Q_{jabcde}\le256(A^6)_{ij}.
\]
There is no separate closed cycle and therefore no unestimated trace. If physical positions collide, the original five sums and their occurrence multiplicities remain; this is already a matrix-power contraction with unrestricted indices. If \(i=j\), the endpoint is still a fixed external coordinate, not an additional trace sum.

For an arbitrary signed external vector \(v\), take \(|v|\) in this entrywise Gram bound and use \(\|A^6\|=\rho^6\). The resulting norm is \(16\rho^3\). This verifies SF-15 through SF-17 without a programmed enumeration.

## 6. The two-to-four cut

For the cut \((x,b)\,|\,(a,c,d,e)\), each of the four positive kernels in SF-12 is an input/output permutation of \(2A\otimes P_{1|3}\). Its norm is at most
\[
 2\rho(2\rho^2)=4\rho^3.
\]
For an arbitrary signed two-index input \(v\), positivity gives a componentwise bound on \(|Qv|\) by the sum of these four kernels acting on \(|v|\). Monotonicity of the Euclidean norm on nonnegative vectors, followed by its triangle inequality, gives \(16\rho^3\). This does not factor an arbitrary tensor into rank-one inputs. SF-18 is valid with collisions and all ordered outputs.

## 7. The balanced cut and the positive Schur weight

The balanced argument is the main additional check. For \(r>\rho\),
\[
 u=(rI-A)^{-1}{\bf1}>0,\qquad Au=ru-{\bf1}\le ru.
\]
For any symmetric entrywise nonnegative \(B\) with \(Bu\le\beta u\), let
\[
 S_B(a,b,c)=u_aB_{bc}+u_bB_{ac}+u_cB_{ab}.
\]
I verified the four contractions leading to SF-23. In SF-12 take source \(a\), root \(d\), and singled occurrence \(b\), then multiply by \(B_{de}u_f\) and sum \(d,e,f\). Choose the fourth pairings
\[
 P_{bcef}\le2A_{bc}A_{ef},\quad
 P_{adef}\le2A_{ad}A_{ef},\quad
 P_{adcf}\le2A_{ac}A_{df},\quad
 P_{adce}\le2A_{ad}A_{ce}.
\]
The first two contributions are each \(4A_{bc}(ABAu)_a\); the third is \(4A_{ac}(ABAu)_b\); the fourth is at most \(4r u_b(ABA)_{ac}\). Successive applications of \(Au\le ru\) and \(Bu\le\beta u\), using only nonnegative entries, give \(ABAu\le\beta r^2u\). Commutation of \(A\) and \(B\) is unnecessary.

Averaging over output permutations turns the first three terms into \(4\beta r^2S_A\) and the last into \((4/3)rS_{ABA}\). Symmetry in the three input positions multiplies this by three, yielding
\[
 QS_B\le12\beta r^2 S_A+4r S_{ABA}.
\]
All coefficients and occurrences are accounted for.

Set
\[
 L=A\left(I-\frac{A^2}{4r^2}\right)^{-1}
   =\sum_{n\ge0}\frac{A^{2n+1}}{(4r^2)^n}.
\]
This series converges in the finite matrix norm, has nonnegative entries, and satisfies
\[
 Lu\le\frac43r u,\qquad ALA=4r^2(L-A).
\]
Inserting \(B=L\), \(\beta=4r/3\), gives
\[
 QS_L\le16r^3S_A+4rS_{ALA}=16r^3S_L.
\]
In particular, the \(S_A\) term cancels exactly. No unsupported entrywise bound on \(A^3\) is used.

Strict positivity is checked on the appropriate blocks. Group observed vertices by their components in the full physical positive-coupling graph, including paths through unobserved vertices. Covariance entries between two positive-rate observations in the same component are positive. Hence \(L\ge A\) and \(u>0\) make \(S_L>0\) on every pure triple block from one component. A cumulant with occurrences in distinct independent components vanishes. Therefore every mixed-component triple is a zero row and column of \(Q_{3|3}\); any zero weight there can be replaced by a positive one without changing a nonzero row estimate. Rate-zero coordinates were already literal zero tensor coordinates. Positivity is not asserted where it is unnecessary.

For the real symmetric nonnegative matrix \(M=Q_{3|3}\), a positive weight \(W\) satisfying \(MW\le16r^3W\) gives
\[
 |v^\top Mv|
 \le\sum_{\xi,\eta}M_{\xi\eta}|v_\xi v_\eta|
 \le\frac12\sum_{\xi,\eta}M_{\xi\eta}
       \left(v_\xi^2\frac{W_\eta}{W_\xi}
             +v_\eta^2\frac{W_\xi}{W_\eta}\right)
 \le16r^3\|v\|^2.
\]
Symmetry gives the middle weighted-Schur simplification. Positive semidefiniteness of \(Q_{3|3}\) is not required. The real symmetric matrix has the same operator norm on its complexification. Letting \(r\downarrow\rho\) in the resulting numerical norm inequality proves \(16\rho^3\); no limiting vector \(u\) or \(L\) is required.

The auxiliary \(u,L\) are deterministic proof weights. They are not a changed source, observation rate, covariance kernel, normalization or probability law. SF-19 through SF-28 pass.

The complementary cuts follow by transpose and occurrence permutation. For one spin, \(A=q\), \(P=2q^2\), \(Q=16q^3\). Every sixth cut is a one-by-one equality. The common constant is sharp, as SF-29 states.

## 8. The original mixed fee and the entire source cube

Now restore the original nonnegative full source and adapted rates. Let
\[
 a_{abc}=-\kappa_4(X_w,s_a,s_b,s_c)\ge0,\qquad T_0=\|a\|_2^2.
\]
A positive-coupling component not meeting the support of \(w\) can have nonzero pure \(Q\); it has zero source cumulants. Cumulants whose arguments split between independent components also vanish. Thus restricting the mixed contraction to source-active coordinates loses no term. On precisely this block the original positive Schur vector \(f_i=\sqrt{q_i}F_i\) gives \(\rho\le\alpha\).

The balanced frame and nonnegative entries directly imply
\[
 0\le I_6=\langle a,Q_{3|3}a\rangle
 \le16\rho^3 T_0\le16\alpha^3T_0.
\]
For arbitrary signed three-tensors \(b,c\), the same operator estimate gives
\[
 |\langle b,Q_{3|3}c\rangle|
 \le16\rho^3\|b\|_2\|c\|_2.
\]
The latter does not assert entrywise positivity for \(b,c\).

I also checked the separate, weaker source-root derivation SF-33 through SF-34. Three terms use cross matchings and each costs \(4\rho^3T_0\). The remaining term is \(2\langle v,p\rangle\), where
\[
 v_c=\sum_{a,b}A_{ab}a_{abc}\le2(A^2f)_c\le2\alpha^2f_c,\qquad
 p_c=\sum_{d,e,f}P_{cdef}a_{def}.
\]
The full physical source expansion and \(q_iF_i\le\alpha w_i\) give
\(\langle f,p\rangle=\langle P(f),a\rangle\le\alpha T_0\).
Consequently the remaining term costs \(4\alpha^3T_0\), yielding
\((4\alpha^3+12\rho^3)T_0\). This independently verifies the old \(16\alpha^3T_0\) target but is weaker than the new balanced result when \(\rho<\alpha\).

The source estimate \(a_{abc}\le2f_aA_{bc}\) sums the fourth inequality over every physical source vertex, including unobserved vertices. It does not fabricate an observation rate at the source. For \(0\le\eta,\zeta\le w\), fourth-sign linearity gives \(0\le a^\eta,a^\zeta\le a\). Since \(Q\ge0\), their mixed fee is bounded by the original \(I_6\). This proves the entire two-source cube assertion, not merely a scalar multiple of \(w\). The \(T_0=0\) case is immediate from \(a=0\), without division.

## 9. Genuine free boxes at each fixed real scale

The fixed-scale statement retains the prescribed critical free state,
\(w_R(x)=e^{-|x|^2/(2R^2)}\), full \(X_R\), and the original
\(\lambda_R=(G*w_R)_0,\ q_{R,i}=w_R(i)/\lambda_R\).
The prior calibration supplies \(F_{R,i}\le\lambda_R\), hence the full covariance operator has \(\rho_R\le1\). There is no selected subsequence of scales or box-dependent recalibration.

For genuine finite free boxes with finite observed subsets and the original rates, ordinary domain comparison gives \(0\le A_{R,n}\le A_R\) entrywise. Absolute values in a quadratic form give
\(\|A_{R,n}\|\le\rho_R\); an unproved Loewner comparison is unnecessary. Every finite sixth cut therefore has the same bound \(16\rho_R^3\).

For each fixed six-tuple, finite free cylinder moments converge, and the finite cumulant partition formula gives convergence of the pure sixth entry, including collisions. To pass an operator norm, first fix a finitely supported input and finitely many output coordinates. Pass this finite quadratic sum to the limit. Then exhaust the output coordinates, using monotone convergence of their nonnegative squares, and finally extend by density of finitely supported inputs in the Hilbert space. This yields the full bounded operator with the actual infinite-state cumulant entries. It does not assume that the complete pure sixth tensor is Hilbert-Schmidt.

The established source tensor \(a_R\in\ell^2\), its nonnegative entries, and boundedness of \(Q_{3|3}\) identify the nonnegative complete mixed sum with the operator pairing. Equivalently truncate \(a_R\), use Tonelli for the entrywise sums and norm continuity for the pairing. Thus
\[
 0\le I_{6,R}\le16\rho_R^3T_{4,R}
      \le96V_RJ_3(R),\qquad T_{4,R}=6V_RJ_3(R).
\]
Summability of \(w_R\) allows full \(\eta,\zeta\le w_R\) by uniform source-tail bounds and one-source linearity. This uses fixed \(R\) first, and supplies neither a uniform-in-\(R\) convergence rate nor a passage of time derivatives through infinite volume. No infinite current measure is being constructed in this argument. SF-36 through SF-40 pass.

## 10. Exact dependency removal and remaining scope

The new pure frames and mixed bound use the old fourth sign, ordinary covariance domain comparison, the exact finite marked-root identity, and the independently proved physical sixth sign. They do not use H4Mon, H6Mon, or a deletion-fourth/sixth sign.

The concrete edge removed from the old eighth package is its E8-16 mixed-fee estimate. Development 57 provides it with the stronger coefficient \(16\rho^3\) and without its former H4Mon use. Reading the older declarations and E8-17 through E8-22 shows other deletion and eighth-order inputs still occur. This review does not turn the whole older conditional eighth proof into an unconditional theorem.

The manuscript correctly makes no claim about a tensor norm at mixed posterior fields, a bound for the original relative cumulative budget at one fixed positive observation strength, or all-order analyticity. It also does not prove the original conjunction of a fixed non-Gaussian amplitude, fixed pure-power normalization, all-real-mesh law uniqueness, full Osterwalder-Schrader and smooth-kernel requirements, and special conformal covariance.

**Review conclusion:** the frozen Development 57 theorem, its full signed-input scope, its complete source cube, sharp constant, and its fixed-real-\(R\) extension are justified. No amendment is required for this package. One complete nonauthor PASS may be recorded for exactly the two identities in Section 1. It is not a vote for unseen amendments or a complete new certification of all ancestors.

## 11. Review process and write boundary

All inequalities, factors, path templates, occurrence multiplicities, zero cases and limits in this review were checked by hand. Executed code was confined to text reads and writes, path existence, UTF-8/JSON, line endings, byte counts and cryptographic text identities; Python was invoked only with uv run. No mathematical enumeration, symbolic or numerical program, simulation, proof-test helper or legacy mathematical checker was run.

The author files were not modified. This review writes only its two parent-assigned paths. I did not write another unit, an older frozen manuscript, a root guide or human STATUS, read the AGENTS2 body, or perform a Git or remote mutation. The parent's separate remote safety authorization is not evidence that the old session backend stopped or that unpublished old work was fully recovered; both remain UNKNOWN here.

