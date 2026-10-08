# Independent review of the classical sixth-Ursell sign intake

Unit: Ising 3.3.6. Reviewer: query contributor. **PASS** for the complete adopted sixth-order primary proof, SI1–13, and the intake's expressly limited dependency statement in SI14.

Reviewed manuscript: [shlosman-ursell-sign-intake.md](shlosman-ursell-sign-intake.md).

- Initial complete mathematical freeze: 6810afe2ad6e1f1ac986c524386c76f5afe0b48f543eab8d44fbaaeb5207e1fc.
- Terminology-clarified mathematical freeze: 6b9fd40748bf6daca74c27bc4c87758bcbd0563ee3e7a5fa579c3d0efc203ef7.
- The only change between them replaces a reference to “unnormalized” fourth-cumulant monotonicity by the intended “normalized cumulant” terminology. All equations SI1–14 and their arguments are unchanged.
- Final canonical intake, after header and final-paragraph review metadata only: cc513f95c1aa277bbff661b18afa5faf133e95337eb120a6fe42234b33cd861f. The final hash and review paragraph were read and checked; the mathematical freeze above remains the full proof-review object.

## Review role, source, and scope

The reviewer read Sylvester's primary model, definitions, and complete relevant Sections 2–3 before reading the intake reconstruction. The reviewer did not participate in that reconstruction or send proof suggestions before its freeze. The source was opened directly at the [author's public upload](https://www.researchgate.net/publication/38328356_Representations_and_inequalities_for_Ising_model_Ursell_functions), and the local PDF was read and visually inspected on printed pp. 212–214. Its verified SHA256 is 3cc877d1aa35c785d55b68d43bc078dc4be9acc95f16e80ab80389c624fac1a8. The bibliographic item is Garrett S. Sylvester, *Representations and inequalities for Ising model Ursell functions*, CMP 42 (1975), 209–220, DOI [10.1007/BF01608973](https://doi.org/10.1007/BF01608973).

The adopted assertion is the non-strict sixth-order part of Theorem 3.1, derived through the replica identity and nonnegative coefficients of \(Z^3U_6\). The strictness paragraph and subsequent general-order reduction are not inputs. Neither Shlosman's inaccessible proof nor the CJN monotonicity proof is used. The intake's historical access attempts are author-reported acquisition history; this reviewer independently verified the Sylvester proof actually adopted.

The reviewer is a codeveloper of the separate thermal decomposition. Accordingly this record is **not** another independent review of that manuscript. SI14 is checked as a correctly delimited interface: the newly verified S6 premise may be supplied to the thermal manuscript's own reviewed algebra. No new certification of that algebra is counted here.

## Replica identity and normalization: independently checked

For three independent zero-field copies, the signed cyclic permutation
\[
(\sigma^{(0)},\sigma^{(1)},\sigma^{(2)})
\mapsto(-\sigma^{(2)},\sigma^{(0)},\sigma^{(1)})
\]
preserves the complete configuration law. With \(\omega=e^{i\pi/3}\), it multiplies the odd mode \(t^\alpha\) by \(\omega^\alpha\). Therefore every proper nonempty subproduct of the six charge-1 observation factors has zero expectation. This statement is about formal positions and continues to hold when physical sites coincide.

Multilinearity and replica independence retain only terms whose six factors belong to one copy. Their coefficient is
\(\sum_{r=0}^2\omega^{6r}=3\).
Thus
\[
U_6=\frac13E\prod_{a=1}^6t_{x_a}^1
\]
has exactly the normalization stated in SI4. There is no missing replica factor or division by a source-dependent partition function.

Independently summing the odd Fourier modes gives
\[
\sum_{\alpha\in\{1,3,5\}}
\omega^{\alpha(r-s)}=3\mathbf1_{\{r=s\}},
\qquad 0\le r,s\le2.
\]
Hence SI5 has coefficient \(1/3\); multiplication by the three-copy partition function gives SI6 with \(Z^3\). Passing from the paper's ordered-pair notation to the intake's unordered edges changes only the coupling convention. It does not change either factor \(1/3\).

## All eight local states and the charge argument: independently checked

The four rows in SI7's table were recomputed algebraically from
\[
t^1=a+\omega b+\omega^2c,\quad
t^3=a-b+c,\quad t^5=\overline{t^1}.
\]
The other four states are their simultaneous negatives. In the six nonzero-mode states,
\[
(t^1)^6=64,\qquad (t^1)^3t^3=-8;
\]
in the remaining two states \(t^1=0\), so both expressions vanish. This verifies the nonpositive sign of the second quantity in SI8, including the sign obscured by OCR. The original page was inspected rather than interpreting the damaged extracted formula.

The local signed cycle permutes the eight uniform states. A local trace with counts \(p,q,r\) of charges 1,3,5 vanishes unless
\(p+3q+5r\equiv0\pmod6\).
When this congruence holds, cancel factors \(t^1t^5\) and \((t^3)^2\), which are nonnegative. If the remaining charge-3 count is zero, the remaining power of \(t^1\) or \(t^5\) is a multiple of six. If it is one, that power is three modulo six. The eight-state calculation consequently proves the real pointwise sign \((-1)^q\), exactly as needed in SI10. There is no comparison of unordered complex numbers without first establishing reality.

For an arbitrary repeated list of differentiated edges, each Fourier term contributes a factor \(3^{-m-1}\). At zero coupling its trace factors over sites. Each edge contributes either two charge-3 factors or none; the six observation factors have charge 1. Therefore the sum of all local charge-3 counts is even. After discarding zero local traces, their signs multiply to \(+1\). Every summand in SI11 is nonnegative.

This argument is exact for every differentiation order \(m\). The finite trace is a finite sum of entire exponentials, so its Taylor expansion converges absolutely at every finite coupling vector. Nonnegative coefficients therefore give \(Z^3U_6\ge0\) throughout the nonnegative coupling region; division by the positive \(Z^3\) proves SI12. Arbitrary inverse temperature is absorbed into the nonnegative couplings. Strictly positive couplings, connectedness, or a high-temperature restriction are not required.

As a normalization cross-check derived directly from the same eight states, for one physical spin repeated six times the local expectation of \((t^1)^6\) is \(6\cdot64/8=48\); division by three gives the Rademacher sixth cumulant \(16\). No model simulation or numerical scan was used.

## Repeated sites, smearing, and critical passage: independently checked

Coincident observation sites merely accumulate more charge-1 factors in one local trace. They do not alter replica independence, the signed-cycle argument, or the global parity count. The proof therefore covers all formal repeated-site patterns directly; it does not silently reduce the cumulant order when \(\sigma_x^2=1\).

Nonnegative finite weights permit termwise multilinear expansion in SI13. This is precisely why the intake assumes nonnegative smearing. The assertion is not extended to signed source weights.

For six fixed sites, cumulants are finite polynomials in bounded local moments. They pass through the actual critical free-box local weak limit. Finite smearing follows by a finite sum. For fixed nonnegative summable weights, the spin source and every truncation differ by at most the deterministic \(\ell^1\) tail. The relevant moments and cumulants therefore converge uniformly in the spin configuration; SI13 follows after truncation. The same argument applies to six separate fixed summable sources.

These passages require no infinite-volume differentiation and no conditional Gibbs specification. They do not prove a remainder uniform in an expanding observation window or extend the sign to nonzero-field posteriors.

## What this review restores, and what it leaves open

The original sixth-order sign S6 is now backed by an independently read, reconstructed, and checked primary proof. The intake identifies its consequence for the previously reviewed thermal negative-part estimate without altering the actual two-replica source law or its normalization.

The positivity of the coefficients of \(Z^3U_6\) does **not** establish monotonicity of a normalized fourth cumulant. The M4 assertion, full initial tensor norm bound, and uniform positive-time even-source estimate remain outside this review's proved scope. The general Shlosman theorem also remains outside the adopted proof scope; only the sufficient sixth-order theorem is certified here.

No mathematical revision was requested. The single terminology clarification is documented above. The final review-status metadata update has been bound to the canonical hash above without reopening this completed proof audit. This review is frozen with no unresolved mathematical item in the adopted S6 input.
