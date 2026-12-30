# Independent review of the energy bridge

Date: 2026-10-09. Reviewer: endpoint-bridge lane. Reviewed manuscript: [energy bridge](../work/energy-bridge.md). The reviewer did not participate in developing its construction, formulas, or verification code. Two clarification requests were sent only after the complete manuscript had been independently reconstructed; the author made the corrections in the actual file.

**Verdict: the finite-tree theorem and its stated method boundary pass, with the scope below.** The reviewed main-file SHA-256 is `b05e6029eec6e0bdb81545a81f6ad197daeb77c8af5ad8acff2cb1f4512fa626`. The original infinite critical Ising bridge remains open.

## Original law identification

At frozen commit `11f4cb071a9f4fc96087f31676fd34b64c152979`, the reviewer separately fetched the [common parity construction](https://github.com/TheorySwampland/ising-model/blob/11f4cb071a9f4fc96087f31676fd34b64c152979/research/critical-3d-ising-conformal-limit-defect/work/charged-cut-parity-response.md), blob `461854da321b58d97acbca16f5339ae203405d81`, and the [energy-record theorem](https://github.com/TheorySwampland/ising-model/blob/11f4cb071a9f4fc96087f31676fd34b64c152979/research/critical-3d-ising-conformal-limit-defect/work/parity-energy-record-reconstruction.md), blob `5f6bef3767a79d401bb44227b695e7bfc3b5787a`.

Their conditional kernel is exactly the conditional expectation of the average of two independent-clock insertions, given product parity of the four physical replicas. Their positive lift weights the four-replica vacuum by that parity kernel divided by its scalar expectation. The new manuscript uses these same definitions in (6)–(7). It does not replace the lift by four replicas carrying separate spin insertions. The source mass \(A=\prod_iw_i\) is unchanged during cooling.

For the displayed clock convention, \(z_x^2=\sigma_x^{(1)}\sigma_x^{(2)}\). Expanding the four-source product gives

\[
\mathbb EF=-\tfrac12\langle\sigma_1\sigma_2\sigma_3\sigma_4\rangle+
\tfrac12\sum_{\text{three pairings}}G_{ij}G_{kl}
=-\tfrac12U_4.
\]

The second clock has the same mean. Thus the normalization \(\mathbb EX=D_N/(2A)\) is correct.

## Independent tree derivation

The vertex list defines an induced cubic tree. The left-arm and right-arm vertices have no unintended nearest-neighbor cross edge; every noncentral vertex has degree at most two and the two central endpoints have degree three. For \(L=N\), direct Euclidean distances between sources are \(2N\) within a side and \(\sqrt3N\) across sides. Every cooled edge endpoint is at least \(L\) from a source.

The root-spin plus bond-product bijection gives independent physical bond signs. Four sources put odd parity on all four arms and even parity on every central edge, so the four-spin moment is \(At_K^{4L}\). The two crossed pairings each contribute \(At_K^{4L}t_j^{2N}\), while the left/right pairing is \(At_K^{4L}\). This independently gives

\[
D_N=2At_K^{4L}t_j^{2N},\quad C_{12}C_{34}=At_K^{4L},\quad
\delta_N=\frac{D_N}{2C_{12}C_{34}}=t_j^{2N}.
\]

Both pair denominators are independent of the central cooling. The equality of the physical-deficit ratio and pair-normalized-deficit ratio in (4) is therefore exact.

On a four-replica bond, inserting \(\mathbf1_{\prod b=q}=(1+q\prod b)/2\) gives independently

\[
\pi_r(q)=\tfrac12(1+qt_r^4),\quad
\mathbb E(b^{(1)}\mid q)=\frac{t_r+qt_r^3}{1+qt_r^4},\quad
\mathbb E(b^{(1)}b^{(2)}\mid q)=\frac{(1+q)t_r^2}{1+qt_r^4}.
\]

The last mean is zero for \(q=-\). The conditional imaginary part of a one-charge clock transfer vanishes by exchange of replicas 1 and 2. Thus each arm contributes its \(g_K\) factor. Two charges remain at each end of the central path, and their transfer is the product of the displayed two-replica bond means. This proves (9), including every zero sector, without assuming FKG for the source law.

Multiplying the kernel by the independent vacuum bond law and dividing by \(c_N\) gives (10) edge by edge. On an arm, \(\sum_q\pi_K(q)g_K(q)=t_K\). On a central edge, \(\pi_j(+)f_j(+)=t_j^2\). Each factor in (10) is normalized. Root spins stay uniform, all central source parities are fixed to \(+\), and the arm laws stay fixed because their coupling is not cooled. Hence the complete source parity law really is independent of \(u\).

## Physical energy and sign

For \(N=L=1\), complete plus parity leaves the central edge with one bond four-vector at energy \(-4\), six at energy zero, and one at energy \(+4\). At zero energy, two of the six have \(b^{(1)}b^{(2)}=+1\) and four have \(-1\). The second clock pair product agrees with the first when the central parity is plus. Averaging the four arms therefore gives exactly

\[
\mathbb E(X\mid p,E)=h_K^4\{1,-1/3,1\},\qquad E\in\{-4,0,4\}.
\]

The negative conditional source insertion is not a negative probability. The actual lifted source density uses its positive coarser parity average.

With the reference conditional weights \(e^{-4J},6,e^{4J}\), the signed source Laplace expression is

\[
a_u(p)=h_K^4\frac{\cosh(4(J-u))-1}{\cosh(4J)+3}.
\]

Differentiation gives \(-\partial_u\log a_u=4\coth(2(J-u))>4\) and \(\partial_u^2\log a_u=-8\operatorname{csch}^2(2(J-u))<0\). Both signs and factors are correct. A parameter-independent positive measure having a finite Laplace transform on an open interval would have a convex log transform, so the claimed exclusion follows. It concerns the scalar source amplitude; the separate normalized full source family may still be a positive exponential family.

## Complete-law entropy and relative loss

From (10), only the \(N\) central conditional laws change. The sufficient statistic for them is the physical total energy \(E_N\). The complete spin likelihood is therefore

\[
d\nu_u/d\nu_0=e^{-uE_N}/\mathbb E_{\nu_0}e^{-uE_N}.
\]

The one-edge support lies in \([-4,4]\), so its variance is at most 16. With \(B(u)=\log\mathbb E_{\nu_0}e^{-uE_N}\), the two entropy identities are respectively \(uB'(u)-B(u)\) and \(B(u)-uB'(0)\). Their derivatives or integral remainders give precisely the two weights \(v\) and \(u-v\) in the manuscript. Thus both directed KL divergences are bounded by \(8Nu^2\), and Pinsker gives \(\operatorname{TV}\le2u\sqrt N\).

For the physical amplitude, \(\partial_j\log\tanh j=2/\sinh(2j)\). This derivative decreases in \(j\), giving the inequality in (19). At \(u_N=\lambda\log N/N\), Taylor's remainder after multiplication by \(2N\) is \(O((\log N)^2/N)=o(1)\), proving

\[
\frac{D_N(u_N)}{D_N(0)}=
\frac{\delta_N(u_N)}{\delta_N(0)}=
N^{-4\lambda/\sinh(2J)}(1+o(1)),
\]

while both complete-law KL divergences tend to zero. Exact recovery from \((p,E_N)\) follows because both the physical Gibbs tilt and the source-density factor are constant on each observed fiber. No finite-dimensional marginal approximation is being mistaken for full-law closeness.

## Correction and boundary

The initial manuscript wrote \(\partial_j\log D_N\) for a one-edge response even though \(j\) had been the common coupling of all \(N\) central edges. The author corrected (21) to a partial derivative in one \(J_e\), with the other edges held fixed. The common-parameter derivative is the sum of the \(N\) local responses. The reviewed local formula is correct.

The initial scope list did not separately state that this central window separates two sources from two sources, while the original collar separates source 1 from the other three. The author added that distinction to the actual manuscript. It is mathematically relevant: the two-versus-two split produces the doubled central clock character and its zero sector. This example does not establish a failure under the original one-versus-three collar hypothesis.

At \(L=N\), the source entropy is genuinely of order \(N\): each central source bond contributes \(\log(1/\pi_J(+))>0\) to its relative entropy against the vacuum. The arms contribute nonnegative finite one-edge terms, giving the matching \(O(N)\) upper order. This differs from the original full-lattice \(O(\log R)\) source ceiling. The finite tree also lacks full ambient couplings, the original smooth source mixtures, and the original volume-order collar. All are now explicit in the manuscript.

The auxiliary example therefore rules out the stated theorem based solely on normalized source-law distances or energy-record sufficiency across this finite class. It does not rule out a bridge using the missing geometric and critical assumptions, nor any part of the full Ising conjecture.

## Verification record

The reviewer read the dedicated verification script, including its direct physical-spin insertion and parity/energy grouping. The existing exhaustive run is an author-side check. It was not rerun because no new computational doubt remained after the independent exact derivation above, and the accepted corrections only changed derivative notation and scope. The review outcome rests on the displayed analytical reconstruction rather than on the script's claimed result.
