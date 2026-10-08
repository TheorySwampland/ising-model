# Independent review of conditional junction response

Research date: 2026-10-08. Actual source reviewed: [junction-conditional-response.md](junction-conditional-response.md), equations (1)–(24), including the midpoint statements (7a)–(7c).

**Flag: none. Verdict: PASS.** The saved identities have the stated normalization, signs, factors, and index ranges. The finite cube is an actual critically dominated Ising example in the stated parameter interval. Neither its conditional-ordering obstruction nor the finite-cylinder overlap derivative supplies the unresolved sign or decay estimate for the canonical junction's right half-diagonal. No mathematical source correction is required.

This review independently reconstructs the new deductions. The canonical [junction response theorem](../work/junction-ward-response.md), the physical junction and transfer conventions in [canonical-junction-bridge.md](canonical-junction-bridge.md), allocation association, the polynomial finite-cylinder affinity bound, and the previously proved critical-coupling bound are accepted inputs. Their old proofs, tests, and numerical scans were not rerun. A delegated independent algebra check additionally reconstructed the finite cube calculation in (21)–(24).

## Bernoulli identity and stationary bridge

For a variable \(B\in\{\pm1\}\) with mean \(b\), let \(v=1-b^2\), \(p_\pm=(1\pm b)/2\), and \(d_Y=\mathbb E(Y\mid B=1)-\mathbb E(Y\mid B=-1)\). Then

\[
\operatorname{Cov}(B,Y)=\frac v2d_Y.
\]

Conditioning the centered triple product gives a covariance contribution \(v(C_+-C_-)/2\) and a conditional-mean contribution \(-vb\,d_Yd_Z/2\). Substitution of the displayed covariance relation proves (3), including the coefficient \(-2b/v\). This calculation also applies when some of the variables coincide.

For the actual anchor \(X_1\), the accepted junction theorem gives mean \(b=\tanh\beta\), variance \(v_0\), and \(sv_0=2b\). Thus the conditional-mean term is precisely \(-sK_{n-1}K_{m-1}\), which proves (4). Multiplying (4) by \(s\) in the accepted connected finite-translation identity cancels its quadratic term and proves (5), with coefficient \(sv_0/2=b\).

The triangle inequality and the two accepted absolute summability inputs give (6). In particular, the assertion is about the difference of conditional covariances; neither conditional covariance tensor is separately claimed to have this anchored absolute double sum.

Summing (5) at \((r,r+k)\) from \(r=2\) to \(N\) leaves

\[
C_J(N,N+k)-C_J(1,1+k).
\]

The second term is \(K_k\), and the first converges to the right plateau covariance \(C_X(k)\). Equation (6) justifies the resulting series and proves (7), including its starting index and the case \(k=0\).

## Physical midpoint

The binary identity

\[
\cosh\beta\,e^{-\beta X_1}
=\frac{1+e^{-2\beta X_1}}2
\]

is pointwise. Its expectation is one by the accepted one-row relocation density. It reduces the selected row-one coupling from \(+\beta\) to zero, producing the stated physical midpoint with all other couplings unchanged. Its conditional weights are exactly

\[
\cosh\beta\,e^{\mp\beta}p_\pm=\frac12.
\]

This proves both versions of (7a): the equally weighted mixture of the two conditioned laws, and the equally weighted mixture of the original junction and its one-row translate.

The conditional laws given \(X_1\) are unchanged by this tilt, and the new anchor mean is zero. Therefore

\[
\operatorname{Cov}_{\mathrm{mid}}(X_1,X_n)
=\frac12\bigl[\mu_J^+(X_n)-\mu_J^-(X_n)\bigr]
=\frac{K_{n-1}}{v_0}.
\]

The zero-mean instance of (3) gives \(\Delta(n,m)=2\kappa_{\mathrm{mid}}(X_1,X_n,X_m)\), which proves (7b). Its absolute convergence follows directly from (6), without requiring a new midpoint summability argument.

For a binary \(X_r\), subtracting its two conditional variances gives

\[
\Delta(r,r)
=-\bigl[\mu_J^+(X_r)-\mu_J^-(X_r)\bigr]
\bigl[\mu_J^+(X_r)+\mu_J^-(X_r)\bigr]
=-\frac{4m_{\mathrm{mid}}(r)K_{r-1}}{v_0}.
\]

The midpoint mean equals \((m_r+m_{r-1})/2\), is zero at \(r=1\), and is nonnegative for \(r\ge1\) by the accepted profile monotonicity. This verifies (7c). A diagonal sign alone supplies no matrix or off-diagonal ordering, as the source states.

## Conditional reflection and finite central strip

With the composition convention in the source, \(\mathsf S=\mathsf R\circ\mathsf t_-\) sends \(X_n\) to \(-X_{2-n}\), and \(\mathsf S^2=I\). The compensated reflection preserves the junction, so

\[
\mu_J(\mathsf SF)=\mu_J(\mathsf t_-F)
=\mu_J(e^{-2\beta X_1}F).
\]

Applying this to \(F\mathbf1_{\{X_1=1\}}\) gives

\[
p_-\mu_J^-(\mathsf SF)
=e^{-2\beta}p_+\mu_J^+(F)
=p_-\mu_J^+(F).
\]

Both event probabilities are positive. Division and involution prove both identities in (8). The two sign reversals inside each covariance cancel, while the two conditional sectors exchange. This proves (9).

For completeness, the stated check from left relocation also has the correct sign. Its density is \(e^{2\beta X_0}\), its anchor has mean \(-b\), and \(\operatorname{Cov}_J(X_0,X_n)=K_n\) by compensated reflection and evenness of \(K\). Its connected second-source identity is therefore

\[
C_J(n+1,m+1)-C_J(n,m)
=s\kappa_J(X_0,X_n,X_m)-s^2K_nK_m.
\]

Comparison with right relocation and reflection gives (10). Equivalently, substitute (4) into (9); the product is unchanged because \(K_j=K_{-j}\), leaving the factor \(-2s\).

At fixed lag \(k\), covariance symmetry turns (9) into the pairing \(r\mapsto2-k-r\). This sends the tail \(r\ge2\) exactly to \(r\le-k\) and preserves \(1-k\le r\le1\). The finite central sum of \(\Delta\) is consequently zero. On this strip, the product in (4) reindexes as

\[
\sum_{r=1-k}^{1}K_{r-1}K_{r+k-1}
=\sum_{j=0}^{k}K_jK_{k-j}.
\]

This proves (11), including \(k=0\). Absolute summability permits the full diagonal cancellation and the relation between its outer tails. Neither operation assigns a sign to either tail.

## Physical transfer and cross-spectral expansion

The chosen finite transverse symmetries preserve the physical graph and provide both the transverse involution \(U\) and the identical-layer fold. The potential satisfies \(V_h\circ U=V_{-h}\). The diagonal convention in (12), \(D_h=e^{V_h/2}\), makes \(T_h=D_h\mathcal V D_h\) precisely the physical symmetric transfer matrix of the accepted junction construction.

The two eigenvalues of a one-spin vertical kernel are \(2\cosh\beta\) and \(2\sinh\beta\), both strictly positive. Tensor products and positive diagonal congruence make \(T_h\) positive definite. Strictly positive matrix entries give a simple Perron eigenvalue, so every other normalized eigenvalue lies in \((0,1)\). The positive normalized Perron vectors obey (13), with no sign ambiguity. Their overlap is the full physical slice affinity.

Since \(D_he^{-hX}=D_{-h}\), the Perron equation for \(w=\psi_{-h}\) yields

\[
A_he^{-hX}w=e^{hX}w.
\]

Expanding the two binary exponentials gives both identities in (14). Pairing with \(\psi_h\) gives \(\langle\psi_h,Xw\rangle=0\) for \(h>0\). The same orthogonality at zero follows from \(U\)-symmetry.

The physical left cavity at row one is proportional to

\[
D_h\mathcal V D_{-h}w=\Lambda_he^{hX}w.
\]

Multiplication by the right Perron factor \(\psi_h\) and normalization therefore gives exactly (15). In particular the factor is \(e^{hX}\), the normalizer is \(\cosh h\,O_W(h)\), and the row-one mean is \(b_h\).

To the right, the physical transition kernel is

\[
P_h(\sigma,\tau)=A_h(\sigma,\tau)
\frac{\psi_h(\tau)}{\psi_h(\sigma)}.
\]

Centering only the anchor is enough to calculate the covariance, since its centered mean is zero. Substitution of (15) and \((1+b_hX)(X-b_h)=v_hX\) then gives (16). At \(k=0\), its numerator is \(v_h\langle w,\psi_h\rangle\), proving the contact value. Orthogonality removes the Perron mode from the expansion, and (14) supplies the factor \(-(1-\rho_\alpha)/(b_h(1+\rho_\alpha))\) in (17).

Thus (17) is a cross-spectral identity. Positivity of the physical covariance, supplied separately by allocation association, does not impose a sign on its individual coefficients. The source correctly avoids both positive spectral-weight and complete-monotonicity claims.

## Weighted overlap derivative

The derivative \(T_h'=(XT_h+T_hX)/2\) gives \(\Lambda_h'/\Lambda_h=a_h\). Differentiating the Perron equation with \(\langle\psi_h,\psi_h'\rangle=0\) gives

\[
(I-A_h)\psi_h'
=\frac12(I+A_h)(X-a_h)\psi_h.
\]

The right side is orthogonal to \(\psi_h\); the inverse on that complement is well defined. This proves (18). Since \(U\) is a self-adjoint involution and \(w=U\psi_h\), differentiation of the overlap gives

\[
O_W'=2\langle w,\psi_h'\rangle
=\sum_\alpha c_\alpha x_\alpha
\frac{1+\rho_\alpha}{1-\rho_\alpha}.
\]

Combining this expression with (17) multiplies each coefficient by \(((1+\rho_\alpha)/(1-\rho_\alpha))^2\). Its convergent geometric expansion gives

\[
-\frac{v_h}{b_h}\partial_h\log O_W
=K_{W,h}(0)+4\sum_{k\ge1}kK_{W,h}(k).
\]

The contact term is \(v_h\), and \(4b_h/v_h=2\sinh(2h)\). This proves (19), including its factor of two. All sums here are absolutely convergent at fixed finite width, regardless of signs in (17).

At zero the finite Perron gap persists locally, so the weighted covariance sum is continuous. Integrating from \(O_W(0)=1\) gives (20). Allocation association makes the displayed integral nonnegative. At \(h=\beta\), the accepted polynomial affinity lower bound controls \(-\log O_W(\beta)\) by \(O(1+\log|W|)\), and hence controls this integral at that order.

An upper bound on that integral does not control its endpoint integrand uniformly in width. The source makes no exchange of a width limit with differentiation or the weighted sum, and assumes no positive limiting overlap. Even an additional weighted junction estimate would leave the conditional-covariance term of (7) to be controlled before concluding the desired stationary native decay.

## Finite cube obstruction

At zero rung coupling the faces are independent four-cycle Ising laws. Their even-subgraph denominator is \(D=1+t^4\). The paths joining adjacent and opposite vertices give numerators \(t+t^3\) and \(2t^2\), respectively; the two edge matchings with all four vertices odd give the four-point numerator \(2t^2\). This independently proves (21).

For concise algebra, put

\[
A=\frac{t^2(1+t^2)^2}{D^2},\qquad
B=\frac{4t^4}{D^2}.
\]

Then adjacent allocation pair moments equal \(A\), opposite pair moments equal \(B\), and \(Q_4=B\). Odd allocation moments vanish by a whole-face spin flip. Hence the fourth cumulant is

\[
B-2A^2-B^2
=\frac{2t^4(1+t^2)^2(1-6t^2+t^4)}{(1+t^4)^4},
\]

as in (22). The smaller positive root of \(1-6t^2+t^4\) is \(t=\sqrt2-1\); its sign is strictly positive for \(0<t<\sqrt2-1\).

Tilting only rung four by \(h\) has normalized density \(1+u\eta_4\), because its original mean is zero. The three means, three pair moments, and triple moment are exactly the ones stated. Substitution into the third-cumulant definition gives

\[
\kappa_h(\eta_1,\eta_2,\eta_3)
=u(B-2A^2-B^2)+2u^3A^2B.
\]

This proves (23). Its strict positivity for every finite \(h>0\) retains the preceding condition \(0<t<\sqrt2-1\); it is not a claim for unrestricted \(J\). The accepted bound \(\beta_c\le95/288<1/3<\sqrt2-1\), together with \(\tanh\beta_c\le\beta_c\), places the actual critical face coupling strictly inside this interval. Choosing \(0<h\le\beta_c\) keeps every edge coupling nonnegative and at most critical.

The anchor mean in (24) is \(m_1=uA>0\), with variance \(v_1>0\). Rearranging the already verified Bernoulli identity proves the displayed expression for \(\Delta_h\). Its first term is strictly positive by (23), and its covariance-product term is nonnegative by the accepted allocation association. Thus \(\Delta_h>0\), as claimed. This is a valid obstruction to a general allocation GHS inequality and to general covariance reduction under a plus allocation pin.

The cube is a separate finite system. It does not establish the sign of the special infinite junction's half-diagonal term, or contradict its available same-site sign. The source explicitly preserves this distinction.

## Scope

The canonical conditional-law formulas, the finite physical-cylinder formulas, and the finite cube obstruction each retain their stated model and limiting procedure. The source does not identify a junction response with the native stationary spectrum, infer a width-uniform endpoint derivative from an integrated overlap bound, or infer an off-diagonal sign from reflection or allocation association.

The native little-o inverse-square tail and second inverse-gap moment remain open. This audit changed only this separate review note; it made no source, canonical, navigation, or peer-file edit, ran no old proof or test, and made no commit.

## Canonical promotion review

Research date: 2026-10-08. **Flag: none. Canonical verdict: PASS.** The reviewer read the complete actual [canonical consolidation](../work/junction-conditional-response.md), equations (1)–(16), and compared it against the reviewed conditional source and the separately reviewed [physical-cylinder spectral obstruction](junction-kernel-spectral-obstruction.md). Every mathematical statement, parameter domain, coefficient, and scope limitation is preserved. No canonical correction is required.

This promotion audit also covers exactly two new continuation pointers: the paragraph immediately before “Scope and review” in [junction-ward-response.md](../work/junction-ward-response.md), and the paragraph immediately before “Review” in [segment-vector-bridge.md](../work/segment-vector-bridge.md). The separately owned information-theorem pointer at the end of the Ward-response file is outside this audit.

The formula correspondence is:

| Canonical formula | Reviewed source content |
| --- | --- |
| (1)–(3) | Bernoulli decomposition, exact absorption of the covariance product, absolute double summability, and the stationary-energy bridge from conditional-source (3)–(7). |
| (4)–(5) | Physical midpoint mixture, midpoint cumulant representation, and the limited same-site sign from conditional-source (7a)–(7c). |
| (6)–(7) | Conditional-law reflection, paired third response, and the finite central-strip sum from conditional-source (8)–(11). |
| (8)–(12) | Physical finite-cylinder marginal, cross-spectral identity, Perron derivative, weighted moment, and integrated overlap identity from conditional-source (12)–(20). |
| (13)–(15) | The exact finite-cube fourth and third cumulants and conditional-ordering obstruction from conditional-source (21)–(24). |
| (16) | The negative physical polynomial-square test certified by spectral-source (7), (12), and (16), with its separate complete-monotonicity consequence. |

The canonical conditional bridge retains the anchor at row one, the lower summation index \(r=2\), and the domain \(k\ge0\). The midpoint remains the bounded one-bond tilt of the actual critical junction. Its factor \(2b\), conditional covariance factor \(v_0^{-1}\), and same-site coefficient \(-4m_{\mathrm{mid}}(r)K_{r-1}/v_0\) are unchanged. Conditional reflection still exchanges the two outer tails and cancels the full diagonal and central strip; no sign is assigned to either outer tail.

The finite-width section explicitly retains \(+\beta_c\) longitudinal couplings and the original critical transverse background, with the selected seam parameter varying in \([-\beta_c,\beta_c]\). The junction covariance before (8) is defined for \(0\le h\le\beta_c\) and \(k\ge0\). The formulas involving \(b_h^{-1}\) retain \(h>0\); the derivative formula (11) has \(0<h\le\beta_c\), and the actual displayed integrated formula (12) explicitly has \(0\le h\le\beta_c\). The factor \(2\sinh(2h)\), the absence of a sign claim for individual cross-spectral coefficients, and the distinction between an integrated overlap bound and a width-uniform endpoint derivative all survive consolidation.

The two obstruction models also retain their different domains. The cube has its positivity interval \(0<\tanh J<\sqrt2-1\), explicitly inherited by (14), and permits the stated critical face coupling with only one positive rung and three zero rungs. Its conclusion is a general allocation-ordering obstruction, not a sign assertion about the critical junction's half-diagonal.

The spectral example explicitly states every physical coupling magnitude: its longitudinal and horizontal bonds equal \(+\beta_0\), and its rungs have magnitude \(\beta_0=\operatorname{artanh}(1/10)\) with the two displayed sign patterns. The strict subcritical comparison is retained. The notation \(K^{(0)}\) separates that example from the critical kernel. The compact theorem correctly reports the degree-nineteen rational polynomial, the twenty-orbit exact transfer, moment degree thirty-eight, the \(1536\)-bit interval calculation, and the certified numerator bound \(-2^{-419}\). It identifies the strictly positive physical conversion denominator and links the full proof rather than asserting a new certificate calculation.

The canonical relative links point to the intended conditional proof, spectral proof, both reviews, saved verifier, saved witness, cylinder-affinity input, and critical-coupling input. The spectral statement excludes a positive longitudinal moment measure and complete monotonicity only for the specified weakened cylinder. The absence of any all-critical-cylinder, full-critical-junction, Fourier, half-diagonal-sign, or native-tail conclusion remains explicit.

Both new pointers pass. The Ward-response pointer accurately describes the conditional absorption, finite-width overlap derivative, critical-face cube, and weakened cylinder, and states that neither obstruction determines the critical half-diagonal term. The segment-vector pointer correctly preserves the unresolved native critical endpoint while identifying the generic positive-moment shortcut that the actual weakened cylinder excludes. Neither pointer transfers a dressed endpoint estimate or junction spectral measure to the stationary native vector.

This canonical audit appended only this review section. It did not rerun the verifier, any previous proof, test, or scan; it made no source, canonical, navigation, or other peer-file edit and no commit.
