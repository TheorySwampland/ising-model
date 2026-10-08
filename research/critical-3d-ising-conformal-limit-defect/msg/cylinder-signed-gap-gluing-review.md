# Review of the signed cylinder gap and kink gluing

Research date: 2026-10-08. The complete actual file [cylinder-signed-gap-gluing.md](cylinder-signed-gap-gluing.md) passes independent review. The gap, finite product, exact physical normalization, and infinite sparse-sequence remainder are valid as stated. No mathematical correction is required.

## Gap

The full signed transfer matrix is symmetric with positive entries even when some vertical couplings are negative or zero. Its non-Perron eigenvalues can consequently have either sign or be zero, which the even-separation covariance correctly handles. For a normalized eigenvector \(v\perp u\), the physical slice function \(v/u\) has zero mean and variance one. Its finite Walsh weight can be very large, but it is fixed before the longitudinal limit. Taking \(2n\)-th roots removes that prefactor and gives \(|\lambda|/\Lambda\le2^{-1/L}\). The spectral theorem then supplies the operator norm bound with coefficient one.

The positive cylinder is an admissible comparison graph for the already established Newman inequality: absolute couplings are bounded by the all-positive cylinder, and uniqueness holds. The proof never needs prescribed-boundary covariance domination. The stated gap lower bound follows from \(1-e^{-x}\ge x/2\) at \(x=(\log2)/L\).

## Noncommuting product

The recursive proof of (12) retains every residual operator. Since unit-vector overlaps satisfy \(a\le1\), the assumptions \(\|r_{i-1}\|\le a/4\) and \(\varepsilon_i\le a^2/8\) give

\[
\frac{\varepsilon_i\sqrt{1+\|r_{i-1}\|^2}}
{a-\|r_{i-1}\|}
\le\frac{\sqrt{17}}3\frac{\varepsilon_i}{a}
<\frac{2\varepsilon_i}{a}
\le\frac a4.
\]

This proves the induction. Every new scalar coefficient remains positive. The relative overlap correction contributed by residual \(r_i\) is at most \(2\varepsilon_i/a^2\le1/4\), including the final pairing. Summing \(|\log(1+t)|\le4|t|/3\) gives \(8/(3a^2)\sum_i\varepsilon_i\), safely bounded by the displayed constant three. Thus no factor has been replaced by its Perron projector without controlling its contribution to the entire product.

Both dwell conditions are sufficient. In (17), the maximum enforces the cone condition and the prescribed total error separately. With polynomial adjacent overlap, the claimed \(O(|W|\log|W|)\) dwell for a bounded error per block follows.

## Physical and sparse-sequence interface

The sharp slice-field product is correctly expressed through \(S_j=B^{1/2}D_jB^{1/2}\). Its spectrum equals that of the physical \(T_j\), so the gap transfers without a norm-changing similarity argument. The file correctly excludes a naive product of differing \(T_j\) matrices, whose joining slice weights would be softened. The pressure factors in (20) recover the actual finite insertion ratio when the exterior patterns agree; unequal exterior Perron patterns in (19) are kept as explicitly normalized finite block amplitudes.

The compatible binary shift application is already available from the earlier affinity theorem. The arbitrary neighboring-position application additionally uses the independently derived [local affinity theorem](cylinder-local-affinity.md), including its unequal-pressure normalization. The relevant lower bound is the bond-centered \(\chi\)-overlap; no physical-slice \(\operatorname{sech}\beta_c\) factor is needed for the exact sharp product.

For the sparse sequence, matching the final Perron vector gives \(Z_k=c_k\) exactly because \(\chi_{j_k}^{\mathsf T}A_k=\chi_{j_k}^{\mathsf T}\). The final block length first affects extension to index \(k+1\), so the tail starts at residual index \(k\), as in (25)–(26). The correction factors are consistent across finite prefixes, making the renormalized remainder a convergent sum when \(\sum_i\varepsilon_i<\infty\). Under (27),

\[
\sum_{i\ge k}\varepsilon_i
\le\frac{a^2}{8}\sum_{i\ge k}(i+1)^{-1-\eta}
\le\frac{a^2}{8\eta}k^{-\eta},
\]

which verifies (28), including its constant.

## Periodic pressure addition

The subsequently added actual-file section (29)–(31) also passes. With both exterior vectors equal to \(\chi_r\), each repetition contributes exactly one full cycle of adjacent overlaps, while the final matching overlap is one. The finite-product error scales by the number of repetitions. The period product has strictly positive entries, so its scalar Perron asymptotic permits division by that repetition count and proves (30). This uses only the Perron eigenvalue of the nonsymmetric product, and does not extend the self-adjoint norm-gap assertion to that product.

The unnormalized period product is precisely \(\prod_i\Lambda_i^{N_i}\) times the normalized product, so (31) is the actual pressure per repeated word. Each normalized symmetric block is a norm contraction; hence their product has spectral radius at most one and the pressure cost \(-\log r(\mathcal M)\) is nonnegative. The sign-field closing condition is correctly stronger than merely returning to the same geometric transverse position, and a retraced walk supplies it.

The fixed-width scope, retained bulk pressure, adjacent-overlap requirement, and dwell restriction are all explicit. No statement about a dense kink word, a width-uniform infinite-volume affinity, or a generic rational line tension is inferred. The infinite sparse remainder is a limit of pressure- and interface-subtracted finite amplitudes; no unnormalized infinite partition function is introduced.
