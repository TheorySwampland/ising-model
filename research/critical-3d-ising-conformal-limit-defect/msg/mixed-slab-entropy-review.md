# Independent written review of mixed-slab entropy

Research date: 2026-10-08. **Verdict: PASS.** The complete actual file [mixed-slab-entropy.md](../work/mixed-slab-entropy.md), equations (1)–(25), was read and independently checked. No mathematical correction is required. The previously established affinity, Fisher, and signed-energy estimates were used without rerunning their proofs.

## Physical boundary and order-two cancellation

The midpoint model has amplitude \(m\) on each complete central slice, including its boundary slices. The factors \(c_s=M_{m-s}a_s\), \(c_t=M_{m-t}a_t\) in (8) therefore have the correct endpoint normalization. They satisfy \(c_sc_t=a_sa_t\), including \(h=0\), where the two exterior boundary variables coincide. The finite-plane Hellinger-midpoint identity and both exact order-two equalities in (6) follow.

Squaring the mixed slab weight and dividing by the uniform-\(s\) weight gives precisely the central kernel \(T_t\), since \(2m-s=t\). The two boundary weights are

\[
\frac{c_s^2}{a_s}=M_{t-s}a_s=b,
\qquad
\frac{c_t^2}{a_s}=\frac{a_t^2}{b}.
\]

Thus (14) is exact. Self-adjointness transfers \(T_t^{2h}\) onto \(b\), and the pointwise growth estimate bounds it by \(\lambda_0^{2h}e^{4\beta(s+d)h}b\). The inverse boundary weight then cancels, leaving \(A_t^2\). This is an upper bound on the needed order-two moment; it does not reverse a Cauchy–Schwarz inequality or require an extrapolated physical amplitude.

The mixed normalizer lower bound contributes \((8\beta t+4\beta d)h\) after squaring and inversion. Together with the uniform normalizer and numerator bounds, the total exponent is \(8\beta(s+t+d)h=16\beta\max(s,t)h\). All powers of \(\lambda_0\) cancel. Reflection and exchange of the two amplitudes give the other outgoing bound with the same constant. No restriction \(h\le N/2\) enters this forward-growth proof.

## Central amplitude and canonical scope

The change from \(Q_{s,t}\) to \(Q_{s,t}^{\,r}\) uses the full slab-measurable source \((r-m)B_c\), whose variance is at most \(C_Ep\) throughout its admissible interval. Its outgoing entropy toward \(Q_{s,t}\) is at most \(C_Ep(r-m)^2/2\).

The variational inequality (18) has the correct direction and coefficient:

\[
D(R\Vert P)\le2D(R\Vert Q)+D_2(Q\Vert P).
\]

Its exponential moment is \(\int q^2/p\), exactly the order-two quantity already bounded. Consequently (5) follows with coefficient \(C_Ep\). This uses no relative-entropy triangle inequality.

The canonical passage for (4) is valid: first apply data processing to a finite observed set at finite transverse width, pass its strictly positive finite probabilities and bounded finite-source tilts, then exhaust the slab. At fixed source size the likelihood and its inverse are bounded, so the conditional likelihood martingales pass their second moments. Equation (5) can then be applied directly in the canonical state. The exact transfer identities remain finite-width statements, as explicitly specified.

## Exterior orientation entropy

For the bridge with weights \(c_s,T_m^{2h},c_t\), the endpoint density ratios relative to \(q_n=c_sc_t/C_n\) have logarithmic oscillations at most \((8\beta t+4\beta d)h\) and \((8\beta s+4\beta d)h\). This proves (20), and their sum is \(16\beta\max(s,t)h\).

The endpoint likelihood difference contains the extra term \(\delta E/2\), with \(\delta=t-s\); it cannot be omitted. The centered variable in (21) includes it correctly. Both exponential moments there reduce to the stated short-plane expectations. The central mean varies by at most \(C_Ed\), and the range \(4\beta\) gives a Hoeffding cost \(\beta^2d^2/2\) for each centered exponential. Hence (22) has exactly the coefficient \(C_E/2+\beta^2\).

Applying the entropy variational inequality at the two endpoints proves (19). Reflection gives equality of its two entropy directions, also canonically. Its upper bound passes by finite observations and exhaustion without asserting a canonical transfer identity. At \(h=0\), the two mixed laws agree, consistently with the theorem.

## Density identity and remaining comparison

At finite width the pointwise identity is

\[
\frac{q_{s,t}q_{t,s}}{p_sp_t}=e^{2\Xi(s,t)}.
\]

Averaging its logarithm under \(Q_{s,t}\) proves (23) with the stated positive sign of \(2\Xi\). Averaging under a uniform endpoint and using its reflection symmetry proves (25), again with the stated positive sign. These identities do not turn outgoing entropy into reverse entropy.

The canonical conditional-susceptibility identities in (24) have the correct Taylor weights: \(u-s\) for \(D(P_t\Vert P_s)\) and \(t-u\) for the reverse direction. They retain the unmatched observed-law expectations of \(U_u\); dropping those terms would be unjustified. The final scope statement accurately leaves the sharper endpoint-to-endpoint entropy target unresolved.

The theorem therefore establishes the claimed actual mixed-source outgoing Rényi and entropy bounds, including literal unit-strength physical sources, with all constants and limiting scopes checked. No canonical file, navigation, or commit was changed by this review.
