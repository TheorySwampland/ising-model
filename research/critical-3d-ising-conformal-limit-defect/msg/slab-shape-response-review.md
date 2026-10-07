# Written slab theorem review

Research date: 2026-10-08. The canonical [weak slab shape-response theorem](../work/slab-shape-response.md), equations (1)–(51), passes the written mathematical audit. No substantive correction is required. The audit checked the complete physical slab scope, independent signs in the exterior-profile theorem, finite-width limit passage, determinant normalization, all displayed constants, the stated rates, and the distant unit-strength corollary. No numerical or earlier mathematical script was rerun, and this audit did not edit the canonical theorem.

## Boundary and determinant

Equations (11)–(16) correctly permit independently signed exterior amplitudes. Each source is paired with its own reflection and consequently uses the same sign within its reflected covariance. The product-density inequality does not require positive covariance between the two physical boundary functions, or between the two exterior sources. The improved factor \(1/2\) in the affinity deficit is used only when the amplitudes share a sign and source association supplies the required normalization lower bound.

The strip identity is used before the transverse-width limit. Passing first to each finite observed physical set and then exhausting the entire slab transfers total variation and affinity without asserting conditional independence at infinite width. Both physical spin orientations remain observed.

The matrix in (17) has the spectrum of the normalized Gaussian bilinear comparator. In particular, \(b_E=4\sqrt{\mathcal B}\), so the factor \(1/(\sqrt{\mathcal B}\sqrt m)\) is correct. The squared-kernel sum is exactly

\[
\sum_{j\in\mathbb Z}
\left(\frac{2K_{\rm IR}}{1+|j|}\right)^2
=4K_{\rm IR}^2\left(\frac{\pi^2}{3}-1\right)
=\mathcal B.
\]

This proves the Hilbert–Schmidt constant in (19). Ordering the distinct support sites gives \(|j_i-j_k|\ge|i-k|\), so the stated row-sum bound also holds for nonconsecutive support. Both signs of the Laplace parameter in (18)–(20) are covered by the symmetric vector comparator; no symmetry of the energy sum is assumed.

The Hoeffding interpolation (21)–(23) correctly applies the determinant to the combined nonnegative profile. The combined supports in (27)–(29) have at most \(m\) sites. Their squared weight sums and largest weights are, respectively, at most \(m-p,1\); \(m,1\); and \(m+3p,2\). Thus the common bound (29), including its denominator \(1-4s^2\Delta_N^2\), is valid for all required covariance terms.

The subsequently added weighted reflection bound after (23) also passes: normalization gives \(4K_{\rm IR}^2/(b_E^2m)=1/(16\kappa m)\), and offsets at least \(d\) give \((j+k)^{-2}\le(2d)^{-2}\). Thus its final coefficient \(1/(64\kappa m d^2)\) is correct.

## Central correction

The constants in (27)–(30) agree with the endpoint covariance bound. In particular, the central/exterior source has two interfaces, and the factor two is retained in (28). Applying the covariance interpolation to \((X,2Y)\) uses twice its score covariance, as allowed by \(\overline r_N\).

Equations (32)–(35) hold for both signs of \(t\). At negative amplitude, the two exponentials used in each association argument are both decreasing allocation functions. The central normalizer is at least one, and \(Q(e^{tY/2})\ge1\) is justified in the same way. The combined affinity estimate in (36) follows from

\[
\sqrt{1-\mathcal A(P,P_{0,h})}
\le\sqrt E+\sqrt{(v_1+E)/2}
\]

and \((a+b)^2\le2a^2+2b^2\), giving exactly \(v_1+3E\).

## Entropy constant

The constant-one scalar remainder used between (38) and (39) is valid. Put \(q=1+\lambda\in(1,2)\). For \(y\ge0\),

\[
\frac d{dy}\big[(1+y)^q-1-qy-y^q\big]
=q\big[(1+y)^{q-1}-1-y^{q-1}\big]\le0.
\]

For \(0\le y\le1\),

\[
\frac d{dy}\big[(1-y)^q-1+qy-y^q\big]
=q\big[1-(1-y)^{q-1}-y^{q-1}\big]\le0.
\]

Both functions vanish at \(y=0\). Applying these two cases to \(x\ge1\) and \(0\le x\le1\) proves

\[
x^{1+\lambda}-1-(1+\lambda)(x-1)
\le|x-1|^{1+\lambda}.
\]

Equation (38) is Hölder interpolation with \(\mathbb E|R-1|=2d_Q\) and \(\mathbb E(R-1)^2\le C_2-1\). Thus the factors \(2d_Q\), \(C_2-1\), and the powers in \(D_\lambda\) are correct. Centering \(R\) at mean one eliminates the scalar linear term, proving (39) with no missing multiplicative constant.

The order-two density-moment inequality proves (40), including subtraction of twice the central log normalizer before using its nonnegativity. In (41), the variational argument is taken under \(Q\), and

\[
\mathbb E_QR^\lambda=\mathbb E_{P_{0,h}}R^{1+\lambda}.
\]

Therefore both occurrences of \(\lambda^{-1}\) and the coefficient \(1+\lambda^{-1}\) are correct. Equation (42) is exact because \(\mathbb E_{P_{0,h}}Y=0\), regardless of its mean under \(Q\).

## Score normalization

The quantity used in (43)–(44) is

\[
u_Q=|t|\left\|\mathbb E[X\mid\mathscr S_h]\right\|_2
=\frac{|t|}{L_N}\sqrt{I_{\rm out}},
\]

where \(I_{\rm out}\) is the slab Fisher information of the unnormalized outside geometric score. The proof after (44) correctly bounds each projected boundary variance by \(16\beta^2K_{\rm IR}^2\log(2n)\), hence their sum by \(64\beta^2K_{\rm IR}^2\log(2n)\). Since

\[
L_N^2=256\beta^2K_{\rm IR}^2\kappa m,
\]

it follows that

\[
u_Q^2\le\frac{t^2\log(2n)}{4\kappa m}
\le t^2\overline r_N.
\]

This checks (44) without a missing factor of \(2\beta\), \(b_E\), or \(m\). The same projected exterior variance, twice the central variance bound \(4\beta^2p\chi_A\), and \(\operatorname{Var}(U+V)\le2\operatorname{Var}U+2\operatorname{Var}V\) give exactly

\[
I_{N,h}\le8\beta^2p\chi_A
+128\beta^2K_{\rm IR}^2\log(2n),
\]

as stated in (49). The central variance can be evaluated directly in the canonical state after passing the exterior projection bound to the slab, so this use of the canonical susceptibility \(\chi_A\) does not require convergence of strip susceptibilities.

## Rate

Substituting \(s=\sqrt{2R_N}\) into (29), using \(s^{-2|t|/s}\le1\), and maximizing the remaining positive terms over \(|t|\le c\sqrt{R_N}\) gives precisely

\[
\eta_N(c)=1-\frac c{\sqrt2}
\left[1+\frac{1+3\rho_N}{1-8R_N\Delta_N^2}\right]
\]

in (46). Its limiting value is \(\eta=1-\sqrt2c\). The condition \(c<1/\sqrt2\) is therefore correct for the direct joint-profile determinant anchor.

The interpolation exponent is

\[
e_\lambda=\frac\eta2-\lambda\left(\frac\eta2+2c^2\right).
\]

It is positive under (47). For the claimed rate with any \(0<\gamma<\eta/2\), one may choose explicitly

\[
0<\lambda<\frac{\eta-2\gamma}{\eta+4c^2}.
\]

Then \(e_\lambda>\gamma\), so (38)–(41) give the forward rate in (10). In (45), the polynomial factors multiplying \(d_Q\) are absorbed by the strict exponent margin. The final term has limiting decay exponent \(1/2+\eta/4>\gamma\). Thus the reverse rate also holds. The costs \(v_1,v_2\) are \(O_c(\rho_NR_N)\), preserving the slab condition \(\rho_NR_N\to0\).

At compact normalized amplitude, the determinant moment bound is uniform, the covariance is \(\exp[-R_N+O_T(\sqrt{R_N})]\), and \(\lambda<1-2\gamma\) suffices. This verifies the claimed replacement of \(\rho_NR_N\) by \(\rho_N\) and the condition \(h_N=o(N)\).

## Distant unit-strength corollary

The final written additions (50)–(51) pass. Reflected blocks have separation at least \(2D\), so the score covariance is at most \(K_{\rm IR}^2L^2/D^2\). For \(F=e^{2\beta S}\), the range \(|S|\le2L\) gives \(\sup|F'|\le2\beta e^{4\beta L}\). The positive Hoeffding kernel therefore gives exactly the exponential covariance bound

\[
\varepsilon\le\frac{4\beta^2K_{\rm IR}^2L^2e^{8\beta L}}{D^2}.
\]

The two-boundary theorem yields \(\operatorname{TV}\le\sqrt{2\varepsilon}\) and affinity deficit at most \(\varepsilon\), matching (50).

For the entropy constant, each allocation variable has range length two. The \(2L\)-rung exponent therefore has oscillation at most \(8\beta L\). This uses the range length, which is sharper than merely applying the symmetric absolute bound \(|S|\le2L\) twice. Conditional expectation of the exponential, followed by normalization, cannot increase its log oscillation. A signed measure of total mass zero has positive and negative masses equal to the total variation convention used here. Consequently,

\[
\int\log R\,(dQ-dP_0)
\le\operatorname{osc}(\log R)\operatorname{TV}(Q,P_0)
\le8\beta L\operatorname{TV}(Q,P_0).
\]

There is no extra factor two. Under (51), the symmetric entropy is at most \(16\sqrt2\beta^2K_{\rm IR}L^2e^{-\epsilon L}\); the other two rates in the canonical corollary follow from the same substitution. All bounds are independent of slab half-width \(h\). The stated restriction to remote finite unit-strength blocks, without a conclusion for a deformation touching the slab or an entire translated straight line, is accurate. An independent reviewer separately confirmed these constants and the oscillation argument.

## Review status

All substantive mathematical checks passed. A dedicated independent reviewer separately checked (38)–(41), (46)–(48), the scalar constant, and both entropy rates. A further independent compact audit checked (37)–(49), including the score normalization and Fisher constants. Both reported no correction.

The author added the two suggested notation clarifications: the explicit definition of \(u_Q\) before (43), and integer \(N\ge1\), \(0\le h<N\) in the statement. Both additions were read and verified, together with the final weighted reflection estimate and equations (50)–(51). The completed review covers the final mathematical content through equation (51).
