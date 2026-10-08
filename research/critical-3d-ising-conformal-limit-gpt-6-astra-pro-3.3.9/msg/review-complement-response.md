# Independent review: two-point occupation and complement response

Unit Ising 3.3.9, batch 05. Reviewer: root, not the author of the reviewed derivation. Object: complete `work/complement-response.md`, final mathematical/source freeze SHA-256 `6dbc7c9566b781ab212a49726c0a44774075c33ec5a6392989eac793523f32f0`. **PASS for CR1--CR28 with their stated limits.** The initial full read was at `eae1d95f529de71a19ff4b379f0ea54897ba52d3d41b2d5132c553b9f6cbdd5f`. The final changes fix two malformed exponent-spacing escapes and make the already checked source-scope and modulus qualifications explicit.

## Primary source and actual finite scope

The reviewer opened the [Aizenman--Fernández author-hosted PDF](https://webspace.science.uu.nl/~ferna107/papers/_86_Aiz_Fern_highd.pdf), *On the Critical Behavior of the Magnetization in High-Dimensional Ising Models*, JSP 44 (1986), 393--454, and read Lemma 5.4, equation (5.13), with its complete proof on printed pages 428--429. The reviewer then inspected the actual rendered pages 425, 428 and 429 using the local images from the downloaded PDF. This verified the damaged OCR formulas, the two asymmetric terms in (5.13), the vacuum-pair component measure in Lemma 5.1, and the decomposition (5.14). The web screenshot tool had returned text placeholders, which are not counted as visual reading.

The source's Section 5 has a standing translation-invariance assumption, seen in its section introduction. The manuscript does not claim that the title or that section directly supplies an arbitrary-graph theorem. Its complete finite reconstruction proves the precise version needed here using only current weight factorization, a path switch and ordinary free-domain GKS. Those steps require neither translation invariance nor periodicity nor a dimension restriction. The broader magnetization/dilution theorem from the source is not an adopted positive-amplitude input.

## Shared-source bridge and repeated physical marks

The old DG30 allocation has sources `a triangle z` and `z triangle b`. It preserves the total current and its retained physical component, so its additional event is exactly `z connected to t`. It does not change the original `w_a w_b G_ab / V` sampling law.

The independent vacuum-pair component of `t` has internal weight `c_t(C)` and exterior factor `Z_(H\C)(empty)^2`; boundary current counts vanish. Replacing one or both exterior partitions with the required sourced partitions proves both identities CR5. Retained marks are explicitly excluded from the removed component even if their parity labels cancel. In particular, the correct repeated-site convention is `g_C(x,x)=1_(x outside C)`, not a constant one. This preserves CR5 and CR6 when `a=z`, `a=b`, `z=t`, or all vertices coincide. Disconnected source partitions are treated before division, so no zero-denominator law is used.

Writing `A=G_az`, `B=G_zb`, the identity

\[
AB-E(a_Cb_C)=B E(A-a_C)+E[a_C(B-b_C)]
\]

has a second summand between zero and `A E(B-b_C)`. The path switch yields `A-Ea_C=G_at G_zt` and the analogous expression for `B`. This gives precisely the source's lower term and the sum of its two upper terms. Under the original positive mark sum, both upper contributions are equal. Hence CR1 has constants one and two, with no residual `G_zt^2` term. The manuscript correctly describes this as a strengthening by a new adopted proof; the old weaker calculation did not prove that the residual was indispensable.

## Genuine original-current mass and overlap bounds

Summing the occupation bounds against any `q_z q_t>=0` proves CR7 including all diagonal terms. With `q=w`, Jensen under `w/W` gives `E W_K>=V/W`; the upper bound is `E W_K^2<=2 F_*^2`. Paley--Zygmund at half the mean gives CR9 with factor `1/8`. The inherited estimates `V asy N^3 chi_n`, `W asy N^3`, `F_*<=C chi_n` therefore give a uniform positive probability of mass at least a constant times `chi_n`. They also show that the magnetization-normalized squared mass is of order `chi_n/N^3`, which tends to zero. No field-amplitude conclusion is hidden in the positive probability.

For two independent original components, the one-point formula is squared for the first moment of weighted overlap, and the upper two-point bound is squared for its second moment. The powers of `V` in CR11--CR12 are correct. Summing the row of `G^2` over the fixed source support gives CR13 with the original critical bubble and the same finite free graph. The overlap lower bound refers to source-bearing intersection; it implies a lower bound for unrestricted component intersection, but neither is converted to a fourth-deficit lower bound here. The later `current-overlap.md` manuscript studies the missing comparison separately.

## Source localization and finite feedback

For deterministic `A` and `P superset A`, the extended matrix `G_H-G_(H\A)` is entrywise between zero and `G_H`. Erasing terms with either endpoint in `P` therefore costs at most the source-erasure variance `2 V p(P)`. The lower direct-source term for `A=K` remains at least `V p(K)`. These observations, combined with the complete-component deletion identity, verify both sides of CR15.

For the real field, the derivative of the log-MGF difference along the source-erasure interpolation is nonnegative by GKS on surviving sites; removed sites contribute only their nonnegative full-graph magnetization. Dropping the smaller graph's derivative gives the displayed `h^2 V p(P)` upper bound. The derivative of `1-exp(-2 eta)` is at most two for `eta>=0`. This yields CR16 with the stated normalization. The graph removed is always `K`, not its tube. The manuscript uses the previous fixed-source outer liminf/limsup argument and does not claim convergence of a random deleted domain.

At zero crossing coupling, flipping all spins in `A` makes every surviving-spin expectation even in the crossing interpolation. Expanding the second derivative gives CR18 with the ordered pair of crossing edges and no omitted factor. Terms with the same surviving endpoint vanish because `sigma_b^2=1`; different components of `A` have zero two-point function. Integrating out a singly attached zero-field component gives a spin-independent factor, so its complete lack of feedback is exact.

With just two retained crossing edges, the partial trace is `cosh(J_e) cosh(J_e') [1+q sigma_b sigma_b']`. The effective coupling is `atanh(q)`, and the normalized zero-field expectation difference has denominator `1+q G_B(b,b')`, as in CR19. Positive-source pressure is also nondecreasing in the retained couplings, giving CR20 with the actual tilted correlation in its numerator. The claimed upper size of an individual channel follows from the ordinary four-spin bound, not from an additive comparison of multiple channels.

The path identity `2 tanh(sJ)^2` and its fourth-order correction verify the failure of the proposed quadratic extrapolation. On the surviving sites the covariance difference has zero diagonal; any positive off-diagonal entry makes a two-by-two principal submatrix indefinite. Thus the non-PSD conclusion is exact and distinct from the prior predictor-subtraction obstruction.

## Entire-function modulus

The source-biased FK coloring preserves both finite Ising marginals and gives `E[U|Z]=Z` at the common denominator. Hence the call-function difference is nonnegative and even, has integral `d/2`, and has the stronger variable's Gaussian tail. The distributional second derivative proves the exact entire identity CR25 with no finite-stage boundary term.

For `s=|Re z|`, `R=sqrt(2 log(2/d))`, `A=s+R`, the central integral costs at most `(d/2) exp(s^2+sR)`. The two Gaussian tails cost at most `d exp(s^2/2)/[R(s+R)]`, below `d exp(s^2+sR)` because `R^2>1`. The looser constant two in CR26 is valid. At `d=0`, the martingale has zero squared difference; on the imaginary axis the integral gives the sharper `t^2 d/2` bound.

The own-variance correction follows coefficientwise from the actual positive-source even-moment bound and `1-q^k<=k d`; its constant is `1/2`, yielding disk constant `5/2`. The manuscript correctly notes that the modulus is not globally monotone in `d` at arbitrary fixed fields. Its valid small-loss envelope is `O_(T,epsilon)(d^(1-epsilon))`. The complement application uses the *same restricted source* and common original variance, so the variance difference is precisely `Rem(A)/V`, not total deletion loss.

The thermal branch's separate reconstruction is recorded as collaborative verification because it had already developed and shared the same call-function route. The present root review independently checks the complete adopted proof and constants; no extra uninvolved review vote is claimed for the thermal collaborator.

## Verification boundary

The whole manuscript was reviewed analytically, including the finite counterexamples and the source-law mappings. No old finite checker, numerical scan or fitted critical estimate was rerun. The important adopted external input is AF's shared-source component argument, attributed at its actual lemma and reconstructed to the needed finite scope. Positive critical fourth amplitude, the fixed-power full field limit, all required OS properties and full conformal covariance remain unproved.
