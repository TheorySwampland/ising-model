# Review of the canonical junction and relocation theorem

Research date: 2026-10-08. **Verdict: PASS.** The complete stable actual file [work/junction-relocation.md](../work/junction-relocation.md), equations (1)–(17), was independently read against both accepted source notes. No mathematical correction is required. The canonical text preserves the source hypotheses, normalization conventions, pressure signs, counting constants, and scope.

| Canonical equation | Accepted source interface |
| --- | --- |
| (1)–(4) | [Canonical junction bridge](canonical-junction-bridge.md), finite source, cavity law, and physical window (1)–(7b) |
| (5)–(9) | Same source, local canonical limit, normalization ratio, and pressure identification (8)–(19) |
| (10)–(11) | Same source, relocation density and one-bond signs (20)–(24) |
| (12)–(15) | [Kink reposition response](kink-reposition-response.md), one-kink comparison, legal joint motion, and canonical width criterion (4)–(18c) |
| (16)–(17) | Same source, compact excursion and infinite external array (19)–(28) |

## Physical normalization

The same positive vertical matrix \(B\) is retained throughout. The distinction between \(T_i=D_i^{1/2}BD_i^{1/2}\) and the sharp product convention \(S_i=B^{1/2}D_iB^{1/2}\) is correct.

The cavity vector excludes the observed slice weight: \(BD_i(D_i^{-1/2}\psi_i)=\Lambda_iD_i^{-1/2}\psi_i\). Multiplication by the midpoint weight cancels both half powers and gives the normalized original-spin product in (2). Its negative and positive exponential tilts describe respectively sharp rows zero and one. The two-row numerator in (3) has exactly one original vertical factor and normalization \(\sqrt{\Lambda_0\Lambda_1}\,a_{\chi,W}\).

The larger physical window retains the source inside its spin sum. There are \(1-\ell\) plateau-zero rows and \(r\) plateau-one rows, so the insertion-free product and the denominator in (4) have the stated order and powers. The linked full path sum specifies the omitted expanded kernel. No diagonal observable has been moved through a transfer factor, and the auxiliary square-root indices are not treated as physical spins.

The buffer in (5) retains the needed adjacent interactions. Consequently the common-mixture coupling and finite-energy Hamming comparison give the stated TV and Jeffreys bounds, with constant \(24\beta\). The local and growing-observation conclusions retain the condition \(|A_W|m_c(r_W)\to0\); they do not concern an entire free cross-section without a buffer.

## Pressure and isolated relocation

The two transfer bridges imply exactly the two identities in (7). Each exponential has expectation at least \(e^{-b/2}\) and oscillation at most \(2\sinh(b/2)\), so its log expectation changes by at most \((e^b-1)|A_V|m_c(r)\). Their difference and half-sum give the constants in (8).

The longitudinal packet kernel is at most \(2b^2K^2/n^2\), independently of the transverse diameter. The endpoint sum is

\[
2b^2K^2
\left(\sum_{n=1}^N n^{-1}
+N\sum_{n>N}n^{-2}\right)
\le2b^2K^2\left(\sum_{n=1}^N n^{-1}+1\right),
\]

which verifies (9). At fixed \(N\), the source is bounded and finite. Thus the transverse limit followed by the pressure limit identifies the same \(p\) as in (7), without assuming convergence of either unnormalized overlap.

The source removing \(h\) right-plateau rows is \(-\sum_{z=1}^hV_z\). Its expectation is \(e^{-hp}\), and the normalized density in (10) has the opposite scalar sign, \(e^{hp-\sum V_z}\). The changed coupling field is exactly the translated sharp junction. Negative shifts reverse the replacement, as stated.

For a nonzero one-bond change, solving the local binary moment ratio gives \(\nu(X)=\tanh(p/2)/\tanh(\delta/2)\). At the oriented unit shift, \(\delta=2\beta\) and \(p=0\), so the adjacent sharp-row means have the signs shown in (11): negative on row zero and positive on row one. These are junction means, not stationary plateau means.

## Interacting and growing relocation

The canonical file keeps a fixed finite palette with a common finite edge difference set and common positive vertical couplings. It also keeps the full sign-field closure condition. These are sufficient for the uniform background norm \(B_*\), and they exclude an unintended identification of a closed geometric walk with a restored gauge.

For a positive move, the isolated factor is \((\Lambda_{j-1,W}/\Lambda_{j,W})^h\), so the sign of \(\Pi_W\) in (12) is correct. The finite changed slab and the remote background differences are disjoint. Their independent interpolation remains critically dominated. The two energy-comparison propagator products produce the coefficient \(2K^2b_jB_*\).

The half-line sum in (13) uses the distances \(L+r\) and \(R-r+1\) for a positive displacement. For a negative displacement it instead gives the two logs \(\log[L/(L-|h|)]\) and \(\log[(R+|h|)/R]\), exactly the same absolute expression. The citation supplies the complete finite-volume and remote-row limiting order. Both exterior infinite-gap conventions agree with the source.

The stated legal order for joint moves retains every adjacent gap above the minimum of its initial and final values. Integrating each reciprocal gap and composing finite tilts then gives (12) with precisely the displayed count. For the \(2R\)-kink example, the final gaps are at least \(R^2-2\). With \(b_j=B_*=2\beta\), summing the two adjacent gap contributions gives the constant \(32\) in (14).

The same-width pressure \(\Pi_W\) and the full-space pressure \(\Pi_\infty\) are kept distinct. In particular, the added equation (15) is a valid consequence of (8): each palette pair has source norm at most \(B_*\), and its observed endpoints are contained in \(A_*\), giving

\[
C_*=2(e^{B_*}-1)|A_*|.
\]

Summing these pressure mismatches with coefficients \(|h_j|\) gives exactly the second term in (15). For the growing example, \(\sum_j|h_j|\le2R\), so \(R\,m_c(r_W)\to0\) is sufficient for the uncorrected cylinder ratio. The modulus-defined buffer exists because \(m_c(r)\to0\). Exact cancellation without that criterion is restricted, by its link and wording, to the established reflection-compatible straight unit-shift cylinders.

## Compact excursion and array

The external state uses the two literal palette fields \(\kappa^0,\kappa^1\). Since \(J\) is disjoint from \(I\cup I_h\), the source moving the existing excursion and the remote source act on disjoint rows. Removing \(V\) from \(I\setminus I_h\) and adding it to \(I_h\setminus I\) both remain admissible.

The isolated ratio is exactly one by longitudinal translation invariance. There are \(2\min(N,|h|)\) changed rows, so the two-product comparison gives (16), and the finite remote-interval bound has coefficient \(4K^2b^2\min(N,|h|)|J|\). The full row sum is finite for every fixed changed set \(D\), even when \(J\) is infinite. Restricting it to \(J\setminus J_0\) gives the stated tail without an additional factor.

Under \(M\ge2(N+|h|)\), interval \(I+jM\) is at distance at least \(M|j|/2\). Counting its \(N\) rows, both signs of \(j\), and the changed rows in \(D\), then using \(\sum_{j\ge1}j^{-2}<2\), gives the constant \(64\) in (17). Using \(\sum_{j>r}j^{-2}\le1/r\) gives the tail constant \(32\).

The probe definition involves only bounded finite insertions in canonical states. Local convergence identifies the infinite external-array response, and the width-uniform tail permits interchange with transverse exhaustion at fixed probe and array geometry. No absolute infinite partition product has been introduced.

The consolidation makes no additional mathematical claim. Its limitations preserve the distinction between a normalized local bridge and positive infinite-plane affinity, and between translating a compact excursion and controlling an unbounded single ribbon.
