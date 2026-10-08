# Independent review of the odd-cut energy obstruction

Date: 2026-10-09. Reviewer: endpoint-bridge lane. Reviewed complete manuscript: [odd-cut energy](../work/odd-cut-energy.md). The reviewer did not participate in the construction. The manuscript's completed formula table and proof were independently rebuilt from the physical four-replica spins. The development program and its recorded output were read, but its enumeration was not rerun or counted as independent evidence.

**Verdict: PASS for equations (O1)–(O22) and the stated finite-model scope.** The final reviewed main-file SHA-256 is `63145b4bd6fd1c91032658d46f825aec2f5aa058b7a4a4b1058e61cd051e83d2`. The mathematical review used `8a12990b27be92cdfac799c2845be505cb2cd39c08d21a7e25864b05d05674da`; the final version changes only the review-status paragraph and its link. No mathematical correction was requested. A negative insertion on a positive-energy fiber survives the complete one-versus-three cut, including at the homogeneous coupling value \(\beta_c\). The statement concerns a finite induced graph with deleted ambient bonds, not the actual infinite critical state.

## Source normalization and odd-cut symmetry

Expanding one four-source clock product gives

\[
\mathbb E\operatorname{Re}\prod_{i=0}^3z_{x_i}
=-\frac12\operatorname{cum}(\sigma_{x_0},\sigma_{x_1},\sigma_{x_2},\sigma_{x_3}).
\]

The independent second clock copy has the same mean, so the average in (O1) has exactly the normalization in (O2). Multiplying the four distinct point spins by the fixed weights changes the cumulant by their product \(A\). Dividing by that original product leaves the unweighted insertion \(X\); no coupling-dependent source weight has been introduced. The positive lift retains the vacuum conditional law given parity, as required by the predecessor construction.

Flipping all four replica spins on \(U\) preserves every parity bit. Across its complete cut it reverses each of the four replica bond signs and hence \(E_B\). Exactly one source clock changes sign, so \(X\) also reverses. At zero cut coupling the retained physical vacuum is invariant. This proves (O4), including the zero-energy statement. Exponential tilting by the common cut coupling then gives (O5), with the zero-cut conditional vacuum normalizer retained. No source probability is normalized at zero cut coupling, where its total mean vanishes.

For the single-edge calibration, the three source clocks on one side reduce to the conjugate of its one clock phase. Taking the two real products and averaging gives the pointwise bond insertion \(E_B/4\), before any bond-energy averaging. Conditional arm integration supplies its positive factor \(H_p\). The \(q=+\) bond sector has energy multiplicities \((1,6,1)\) at \((4,0,-4)\), while the \(q=-\) sector has four states at each of \(2,-2\). The zero-cut amplitudes are consequently \(H_p\sinh(4j)/4\) and \(H_p\sinh(2j)/2\), exactly as claimed. This part is consistent with, and correctly credited to, the earlier odd-charge tree factorization.

## Induced graph, cut, and arm integration

The four arm directions in (O8) create no extra cubic bonds. An arm's distance from an unintended core vertex is at least two, and distinct arms have Manhattan distance at least three at their nearest possible points. The vertex-induced graph therefore has precisely its square core and pendant paths for every \(L\ge1\), without relying on finitely many checked lengths.

The set \(U=A_0\cup\{v_0\}\) has exactly two boundary edges, \(v_0v_1\) and \(v_0v_3\). It contains only source zero. Their endpoints are core vertices and hence are not source vertices. Each source is at graph distance at least \(L\) from the cut's endpoint set, and every source separation is of order \(L\). The source partition and exclusion condition are exact. The cut nevertheless has only two edges and cannot be identified with the original thick collar.

For all-plus site parity, each pendant bond vector has parity plus. Its conditional single-coordinate mean is

\[
g_\kappa(+)=\frac{\sinh(4\kappa)}{\cosh(4\kappa)+3}>0.
\]

The arm bond partition function is independent of the parent four-spin vector. Thus integrating pendant paths preserves the raw conditioned core law and multiplies each source clock by \(g_\kappa(+)^L\). Conditional independence of the pendant bond variables gives exactly \(H=g_\kappa(+)^{4L}\).

Individual global replica flips preserve the real four-source clock insertion: flipping one replica conjugates its clock product, with a fourth power of a unit phase equal to one. On all-plus parity, the parity-preserving global flips can therefore set the root vector to all plus, while preserving all physical weights and \(X\). The common root multiplicity cancels. There are exactly \(8^3=512\) remaining conditioned core states.

## Independent reconstruction of every energy layer

With the root fixed, the two cut endpoints are \(s_1,s_3\in\mathcal S_+\). Their coordinate sums are \(4,0,-4\), with multiplicities \(1,6,1\). Interior energy is \(\sum_\alpha s_2^{(\alpha)}(s_1^{(\alpha)}+s_3^{(\alpha)})\). This gives the following independent reconstruction of (O11).

At energy eight, both endpoints are all plus. The remaining vector has field \(2K\) on all four coordinates and parity plus. Its partition sum is \(e^{8K}+6+e^{-8K}\); its insertion is \(\sum_\alpha s_2^{(\alpha)}/4\). Thus \(D_8=2\cosh(8K)+6\) and \(N_8=2\sinh(8K)\).

At energy four, one endpoint is all plus and the other has two plus coordinates \(I\). There are twelve equally weighted endpoint choices. The two active coordinates of \(s_2\) each have mean \(T=\tanh(2K)\), and its inactive coordinate means vanish: each active assignment has two compatible inactive parity assignments. Its partition weight is \(8\cosh^2(2K)\).

The direct clock multiplication is

\[
X_{\rm core}=\frac14(s_2^{(1)}v^{(2)}+s_2^{(2)}v^{(1)}+s_2^{(3)}v^{(4)}+s_2^{(4)}v^{(3)}).
\]

The two choices of \(I\) lying within one clock pair have mean \(T/2\); the four choices crossing the two pairs have mean \(-T/2\). Their equally weighted average is \(-T/6\). Hence

\[
D_4=96\cosh^2(2K)=48(\cosh(4K)+1),\qquad
N_4=-8\sinh(4K).
\]

This sign follows directly from the original clock insertion and physical orbit multiplicities. It is not inferred from a fitted or proposed source table.

At energy zero, the all-plus/all-minus endpoint pair contributes two zero-field choices. Among the thirty-six balanced/balanced endpoint pairs, six are equal, six are opposite, and twenty-four have one common plus coordinate. Their partition sums are respectively \(2\cosh(8K)+6\), \(8\), and \(8\cosh^2(2K)\). Adding all terms gives

\[
D_0=12\cosh(8K)+96\cosh(4K)+196.
\]

Negating \(s_1,s_2,s_3\) preserves interior energy and parity, reverses cut energy, and multiplies the three unfixed clock factors by a minus sign. It proves \(N_0=0\), \(D_{-e}=D_e\), and \(N_{-e}=-N_e\). At \(K=0\), the five denominator layers sum to \(512\), consistently with the raw state count.

## Retained physical weights and positive source support

The coupling \(j\) contributes \(e^{je}\), constant on each energy fiber. Therefore its conditional distribution and insertion are exactly

\[
\frac{D_e(K)e^{je}}{\mathcal W(j,K)},\qquad
H\frac{N_e(K)}{D_e(K)}.
\]

In particular the positive-energy layer at four has mean \(-H\tanh(2K)/6\); the energy-eight layer has the positive value in (O13). Pairing the two energy-four signs with their actual baseline weights gives the extra factor \(\tanh(4j)\) in (O18), so absolute-energy folding remains negative.

Writing \(C=\cosh(4K)\), \(c_j=\cosh(4j)\), direct summation of these same layers yields

\[
\mathcal W=16[C^2c_j^2+C^2+c_j^2+6Cc_j+6C+6c_j+11],
\]

\[
\mathcal A=4\sinh(8K)\sinh(8j)-16\sinh(4K)\sinh(4j)
=16\sinh(4K)\sinh(4j)(Cc_j-1)>0.
\]

Consequently \(P_j(p=+)=H\mathcal A/\mathcal W>0\). The negative fiber has positive vacuum probability and positive probability under the unchanged positive source lift, whose density is constant once parity is fixed. It cannot be excluded by declaring it outside the source support. The relative negative-to-positive paired energy contribution is exactly \(1/(Cc_j)\). This retains the competition between actual energy layers, without promoting its finite-cycle ratio to a large-collar bound.

## Physical energy Laplace obstruction

At a fixed baseline \(J\), the cooling tilt is \(e^{-uE_B}\), so direct conditional averaging gives

\[
a_u(p=+)=H\frac{\mathcal A(J-u,K)}{\mathcal W(J,K)}.
\]

The baseline conditional denominator is independent of \(u\). The numerator is the original insertion amplitude; it is not the partition function of the normalized positive lift.

The reviewer differentiated with respect to the common cut parameter, changing both cut edges and holding \(K,\kappa\) fixed. This gives

\[
\partial_j\log\mathcal A=4\coth(4j)+\frac{4C\sinh(4j)}{Cc_j-1}.
\]

Only after that derivative is taken does setting \(j=K=J\) give \(8\coth(4J)>8=\max E_B\). There is no missing cut-edge factor or unintended derivative of the interior coupling.

The second derivative divided by sixteen is

\[
-\frac1{c_j^2-1}+\frac{C(C-c_j)}{(Cc_j-1)^2}.
\]

Its combined numerator is \(-Cc_j^3+3Cc_j-C^2-1\), which factors as

\[
-[(C-1)^2+C(c_j-1)^2(c_j+2)].
\]

This proves (O21), strictly negative for all positive \(j,K\). Cooling reverses the first derivative but preserves the second derivative's sign. A parameter-independent positive measure with a finite Laplace transform on an open interval has nonnegative logarithmic curvature there, since it equals a tilted energy variance. The claimed representation is therefore excluded on every such interval. Deterministic energy shifts add an affine log term and do not repair the curvature. Setting all three baseline couplings to \(\beta_c\) is legitimate and uses only \(\beta_c>0\).

## Credited Gram consequence and infinite structural identities

The following three dependency contents were checked through GitHub at the exact predecessor commit `11f4cb071a9f4fc96087f31676fd34b64c152979` under `research/critical-3d-ising-conformal-limit-defect/work/`:

| Source | Exact blob | Input used |
| --- | --- | --- |
| `charged-cut-parity-response.md` | `461854da321b58d97acbca16f5339ae203405d81` | Original clock normalization, parity Gram quadratic form, positive lift, bounded finite-cut construction |
| `parity-source-remainder-sign.md` | `cc53d068390aac8bd5435b6be2c2c47e86894e3c` | Odd-charge tree factor and pendant integration; the old cycle conclusion has a different observable |
| `parity-energy-record-reconstruction.md` | `5f6bef3767a79d401bb44227b695e7bfc3b5787a` | Exact reconstruction given parity and physical cooling energy, retaining the source kernel |

For (O22), expand every cut factor of the frozen Gram kernel in the ordinary physical coupling \(j\). Multiplying the outside positive semidefinite kernel by the same real monomial on its two sides is a diagonal congruence, so each coefficient of the source quadratic form is nonnegative. Summing the original independent nonnegative source mixture preserves that sign. The complete odd cut removes every even coefficient. Dividing by the positive zero-cut vacuum parity normalizer then gives precisely the displayed nonnegative odd physical moments and vanishing even moments. The manuscript correctly marks this as a direct consequence of the old Gram construction.

The explicit square amplitude agrees: its coefficient of \(j^{2m+1}\) is proportional to \(C8^{2m+1}-2\,4^{2m+1}>0\), even though its energy-four layer is negative. There is no contradiction between positive Taylor coefficients in \(j\) and negative log curvature in the physical energy tilt. A positive count expansion has a different counting variable and retains its own vacuum subtraction.

The structural infinite-state passages asserted for the odd symmetry and (O22) are valid at fixed source scale and finite cut. After the finite-volume identities are tested against nonnegative finite parity cylinders, all physical spin integrands and energy powers are bounded local functions. The prescribed bounded finite-cut tilt of the critical free vacuum passes these expectations to the limit. The monotone class theorem then gives the complete-parity conditional sign or equality almost surely. This step does not pass the finite all-plus counterexample to an infinite all-plus event and does not normalize a zero-cut source law.

## Scope and verification decision

The new obstruction retains four distinct fixed-weight sources, the complete one-versus-three source partition, source exclusion, arbitrarily large source-to-cut distance, induced cubic geometry, and a homogeneous \(\beta_c\) baseline on all present edges. It excludes a general pointwise positivity deduction after signed or absolute physical-energy observation.

It still lacks the full ambient critical lattice, the original independent smooth source sums, the volume-order collar, and a nonvanishing original-source frequency of the relevant parity fiber at growing scale. It does not prove a negative averaged source response, establish the original source entropy behavior, or resolve non-Gaussianity or conformal scaling. These limitations are explicitly stated in the reviewed manuscript.

The development check reads the physical insertion directly and its integer Laurent comparisons are consistent with the analytical table. The two displayed rational calibration values also follow from the formulas: \(\tanh(2K)=5/13\) when \(\tanh K=1/5\), giving \(-5/78\), and the energy-eight ratio gives \(6305/14593\). The completed symbolic derivation resolves the relevant sign, counting, normalization, derivative, and geometry risks. No additional enumeration is necessary.
