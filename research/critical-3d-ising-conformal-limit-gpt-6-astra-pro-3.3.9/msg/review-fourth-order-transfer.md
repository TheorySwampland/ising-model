# Independent review: fourth-order transfer, batch 07

Reviewer: zero_pressure, not the author of the subject manuscript. Author: root. Subject: [work/fourth-order-transfer.md](../work/fourth-order-transfer.md), complete FT1–FT27, all proofs, limiting orders and scope statements.

The complete reviewed version had 20484 bytes / 338 LF, SHA-256 f5c8e58fc6a47963f5502fad665056ba43284da02d7d2476e204924efd29bb2e, Git blob 2e28778255baa9592f65588424d8b50a9c47baaa. This record is to be supplemented with the final identity after the two minor corrections below.

## Result

**PASS for the mathematical derivation FT1–FT27**, with two explicit presentation/domain corrections requested before final assembly:

1. FT24 has two occurrences of q_{f,L}^{,2}; replace each by q_{f,L}^{2}.
2. In Section 2, the source-weight extension should preserve the condition v>0 for formulas involving K_- or a normalization by v. The unnormalized FT7 remains valid when the smaller source is identically zero, with v=D_-=E_-M_-^4=0. State this separately instead of allowing the phrase “same statements” to include an undefined K_-.

Neither correction changes the nonzero-source theorem or its original compact positive-patch applications. The author was notified directly.

## 1. Finite clock input: independent reconstruction

This reviewer checked the complete finite proof reproduced in the manuscript. The Defect source and its review are credited there with immutable versions; this reviewer did not separately fetch their whole bodies or the historical Ginibre original. The review therefore certifies the self-contained finite reconstruction printed in FT1–FT5, and does not claim an extra complete source read.

For one vertex, the set of pairs a,b modulo eight of equal parity has 32 points. The map to ((a+b)/2,(a-b)/2) modulo four is onto the 16 pairs and has two preimages at every pair. Products across vertices give the independent uniform clock pair with the stated denominator.

For each sum/difference insertion, the cosine addition identities yield two equal factors depending separately on a,b, with a minus sign for every difference. Conditioning on the common parity class gives the displayed square. If the number of differences is odd, inversion a to -a preserves each parity class and reverses the inner summand's sign. Thus the inner sum vanishes. With an even number, the prefactor is positive. This verifies FT2–FT3 for arbitrary integer charges and repetitions.

The mixed clock Gibbs exponent is exactly
(J^++J^-)(f_e(theta)+f_e(phi))+(J^+-J^-)(f_e(theta)-f_e(phi)).
Both coefficients are nonnegative. Expanding the finite exponential against a target difference gives nonnegative terms by FT2, while the product normalizer is positive. This proves ordered character expectations. The same comparison with zero couplings gives their nonnegativity; a nontrivial uniform character has mean zero and a trivial one has mean one.

Under FT4, the clock interaction coefficient is exactly twice the Ising bond coefficient, with no missing factor. In the fourth character expansion, the zero- and four-replica selections each have coefficient -1/4; each of the six two-and-two selections has coefficient 1/4. Pairing complementary selections gives
-E(sigma_1 sigma_2 sigma_3 sigma_4)/2 + sum_pair G_ij G_kl/2.
This is -U4/2. Odd replica selections vanish by spin flip, also with coincident labels. Thus repeated sites require no exception. The finite proof supplies the fourth-order coupling comparison; it does not automatically supply higher cumulant order or a current-event monotonicity.

## 2. FT7–FT11: both fourth-order changes and normalization

FT1 makes the unnormalized fourth defect nondecreasing after nonnegative source contraction. GKS makes the raw fourth moment nondecreasing, including all repeated labels. Their exact sum is 3(V^2-v^2), yielding both intervals in FT7.

Dividing by the larger variance squared gives q^2 K_- in both ends of FT8. The difference from K_- then lies between -(1-q^2)K_- and (1-q^2)(3-K_-). Since both normalized defects lie in [0,2], FT9 follows with the constants printed.

Increasing a nonnegative source uses the same coefficientwise signs and hence the same unnormalized budget. The nonzero-smaller-source condition is required only for normalized expressions, as flagged above.

For nonnegative mixed probes, the covariance-pairing sum is the correct replacement of 3V^2. Taking absolute values in the coefficientwise nonnegative four-point difference tensors then proves the signed-envelope estimate FT11 with one common positive envelope and product of the four constants. No individual normalization of the signed probes was inserted.

## 3. Original state and the improved geometric error

The smaller source and its finite box are fixed before the enclosing free state is exhausted. Padding by isolated vertices makes the finite comparison legitimate. Every source moment is bounded at that fixed scale, so its infinite free-state passage needs no infinite clock/current law.

The prior BS and TS variance comparisons are explicitly retained as previously reviewed input statements. This reviewer checked their use and their quantifiers here, without rerunning or re-auditing their full proofs. Combining 1-q <= C N/R with FT9 gives the advertised O(N/R) fourth error, and the thermal formulas similarly use exactly the prior variance-loss windows.

The text correctly restricts this improvement to ordered Ising coupling/source changes. It does not replace the general martingale or chosen-FK-color modulus by the linear one.

## 4. FT18–FT24: zeros, source truncation and integer shifts

The paired product gives 12/y_1^4 <= K <= 6/y_1^2. Therefore
K_+ >= 12 q^2/T^4
and
y_{1,+} <= T^2/(sqrt(2) q).
The square-root-two factor in FT18 is correct. At R/N >= max(L_f,4 C_f), q>=3/4 is stronger than the required 1/sqrt(2), giving both FT19 bounds. No first-zero motion is used.

For the patch lemma, continuity supplies a fixed positive cube around an interior point of f's positive set. The auxiliary smooth probe g and deep-box factor A_g are fixed before choosing the fractional scale alpha. Taking s=alpha N and z_N as an integer nearest to N x_0 gives an exactly translated lattice box. Its radius, support and plateau stay inside the original patch with linear margins; rounding errors are bounded. There is no use of noninteger translation invariance.

For all large real N, ceil(s)<=ceil(N), and
ceil(s)^2/ceil(N)^2 >= alpha^2/4.
The sliding bound therefore contributes alpha^2, while the small-source volume contributes alpha^3. Their ratio to the original variance gives the strictly positive alpha^5 constant in FT21–FT23. This is independent of a first zero or fourth amplitude. Domain/source monotonicity proves the upper ratio bound.

When the patch cuts off part of f, only the auxiliary source is truncated. The target source remains the original fixed f, and coefficientwise positive-source order supplies the transfer. The two exponent-display corrections in FT24 do not alter this proof.

## 5. FT25–FT27: actual real-field response

For theta_j=y_j^-2, summing theta_j=1/2 gives the exact response-loss identity
Delta=2t^3 sum theta_j^2/(1+t^2 theta_j).
Differentiating once gives the displayed S kernel (3+u)/(1+u)^2. Its derivative is -(5+u)/(1+u)^3, so the endpoint bounds using 0<theta_j<=1/2 are correct.

Combining the lower bracket for the larger model, the multiplicative FT8 bound, and the upper bracket for the smaller model yields precisely the two factors in FT27. Both models use their own variance with the same numerical normalized field t. The examples converting a fixed response suppression to K_N have the constants 6 and 2 as stated.

These comparisons transfer a response input; they do not establish one for the growing original finite patch. The manuscript accurately retains this distinction.

## Verification boundary

This was an analytic, nonauthor proof review. No numerical checker was run, no old zero scan was repeated, and no independent critical exponent or amplitude was imported. The finite clock proof, variance budget, source/volume order, zero constants, real-scale patch geometry and genuine tilted response formulas have all been independently reconstructed.

The full original problem remains open. This review does not certify any new all-order moment theorem, pure-power normalization, full-mesh field limit, OS/Möbius conclusion, general first-zero coupling order, or positive original three-dimensional fourth amplitude.

## Final correction check and identity

The author made exactly the requested source-extinction qualification and the two FT24 exponent corrections. This reviewer reread those modified passages and checked the final identity directly:

- 20655 bytes / 338 LF;
- SHA-256 16f888d44a4ec51051a26023d718e316aa5cf314a84eb2cbf36db7db230459fe;
- Git blob 5e5d14ee6522234b961963cb57208abb2dd8a45a.

**Final disposition: PASS, FT1–FT27 at that identity.** The two requested corrections are resolved. The exact full-read and source-read boundaries above remain unchanged; no additional mathematics was introduced by the corrections.

