# Independent analytic row-derivative check

Research date: 2026-10-08. The new analytic interpolation proposed by the lattice-response branch passes an independent derivation. This note checks only the refinement and its consequences; the established outward comparison and zero-free disk are adopted inputs. No endpoint relative-entropy conclusion is inferred.

The completed source and canonical files have now passed the [final written-file audit](#final-written-file-audit) below.

## Center derivative estimate

Suppose \(f\) is analytic on the disk of radius \(\rho\), with \(|f|\le6\) there and \(|f(x)|\le a\le1\) on its real diameter. Set

\[
M=\left\lceil\log_2\frac6a\right\rceil.
\]

Its degree-\(M\) Taylor polynomial \(P\) has the same derivative at zero. Cauchy's coefficient bound gives, for \(|x|\le\rho/2\),

\[
|f(x)-P(x)|
\le6\sum_{k=M+1}^{\infty}2^{-k}
=6\,2^{-M}\le a.
\]

Thus \(\|P\|_{[-\rho/2,\rho/2]}\le2a\).

The center polynomial derivative bound is \(|P'(0)|\le M\|P\|/R\) on \([-R,R]\). A self-contained check is as follows. Rotate a complex polynomial so its derivative has positive real part equal to its magnitude, take that real polynomial, and then take its odd part. If the resulting odd degree is \(q\le M\), subtract the multiple of the odd Chebyshev polynomial \(T_q\) that matches its derivative at zero. Were the derivative larger than \(q\) times the uniform norm on \([-1,1]\), the difference would have alternating strict signs at all \(q+1\) Chebyshev extrema. It would therefore have a root in each of the \(q\) intervening intervals. Its central root is additionally of multiplicity at least three, since the polynomial is odd and its derivative vanishes at zero. This forces at least \(q+2\) roots counted with multiplicity, contradicting degree at most \(q\). The case of zero derivative is immediate.

Applying this with \(R=\rho/2\) proves

\[
\boxed{
|f'(0)|\le\frac{4a}{\rho}
\left\lceil\log_2\frac6a\right\rceil.
}
\tag{1}
\]

This improves the previous power interpolation without changing its analytic disk or real-axis covariance input.

## Explicit row and tail constants

In the signed-row application, \(a=\min\{1,8B^2/(1+r)^2\}\). One conservative uniform constant is

\[
C_3=\frac{32B^2\log_2(12)}{\rho}.
\]

Indeed, (1) and \(\lceil\log_2(6/a)\rceil\le\log_2(12/a)\) give

\[
\left(\sum_k|T_\kappa(i,j,k)|^2\right)^{1/2}
\le C_3\frac{1+\log(1+|i-j|)}{(1+|i-j|)^2}.
\tag{2}
\]

The duality step is the established identity \(f'_{ij,v}(0)=\sum_kv_kT_\kappa(i,j,k)\), with a supremum over real unit row directions. Repeated indices and finite supports cause no change.

Let \(q_0=2^{-1/2}\), and put

\[
C_{\rm tail}^{\rm new}
=4\sqrt5\,C_3\left[
\frac{1+\log2}{1-q_0}
+\frac{(\log2)q_0}{(1-q_0)^2}
\right],
\qquad
C_{\rm sum}^{\rm new}=9C_3+C_{\rm tail}^{\rm new}.
\]

On the annulus \(R<\max(|j-i|,|k-i|)\le2R\), the same symmetry and Cauchy–Schwarz count as in the established argument gives an upper bound
\(4\sqrt5 C_3R^{-1/2}[1+\log(1+R)]\).
Summing annuli of radii \(2^mR\), and using
\(\log(1+2^mR)\le\log R+(m+1)\log2\), proves

\[
\sum_{\max(|j-i|,|k-i|)>R}|T_\kappa(i,j,k)|
\le C_{\rm tail}^{\rm new}R^{-1/2}(1+\log R),
\qquad R\ge1.
\tag{3}
\]

The nine central terms give the displayed \(C_{\rm sum}^{\rm new}\). Constants are uniform in critically dominated profiles, volume, and transverse width; the existing fixed-index passage then applies unchanged.

## Pressure modulus

The established fourth-cumulant diameter estimate gives local variation at most \(3K_4\delta(8R+1)\) for an anchored third-response sum under a row sup-norm change \(\delta\). Combining it with the two tails in (3) gives

\[
3K_4\delta(8R+1)
+2C_{\rm tail}^{\rm new}R^{-1/2}(1+\log R).
\]

For \(0<\delta\le1\), put \(\ell_\delta=3+\log(1/\delta)\) and choose
\(R=\lceil\delta^{-2/3}\ell_\delta^{2/3}\rceil\). Then

\[
\delta(8R+1)\le17\delta^{1/3}\ell_\delta^{2/3},
\qquad
R^{-1/2}(1+\log R)
\le\delta^{1/3}\ell_\delta^{2/3}.
\]

For the second inequality, use \(R\le2\delta^{-2/3}\ell_\delta^{2/3}\) and
\(1+\log2+\frac23\log(1/\delta)+\frac23\log\ell_\delta\le\ell_\delta\).
This proves a modulus of order

\[
\delta^{1/3}\bigl[3+\log_+(1/\delta)\bigr]^{2/3}.
\tag{4}
\]

The choice of three makes this expression monotone in \(\delta\). For \(\delta>1\), the direct bound \(2C_{\rm sum}^{\rm new}\) suffices. The clipped and homogeneous pressure interfaces therefore improve to \(C^{3,\gamma}\) for every \(\gamma<1/3\), with the logarithmic modulus (4) at the limiting exponent. This does not prove \(C^{3,1/3}\) or \(C^4\).

## Plane response scope

For the finite tilted segment, define the physical reflected covariance expression

\[
J_N(\theta)=\operatorname{Var}_\theta E_0
+4\operatorname{Cov}_\theta(E_0,H_+)
+4\operatorname{Cov}_\theta(H_+,H_-),
\qquad E_k=2\beta X_k.
\]

At finite transverse width this is exactly the complete-plane Fisher information. For the canonical plane the established statement is the inequality \(I_N(\theta)\le J_N(\theta)\); equality is not supplied by local convergence alone.

Differentiating the finite-source physical covariances and using (3) gives a slightly sharper rate than a direct fiber count. For each \(i>0\), every \(j<0\) has \(|j-i|>i\), so its entire third-response sum lies in the tail anchored at \(i\). Hence

\[
\boxed{
|J_N'(\theta)|
\le (2\beta)^3\left[
5C_{\rm sum}^{\rm new}
+8C_{\rm tail}^{\rm new}\sqrt N(1+\log N)
\right].
}
\tag{5}
\]

Here \(\sum_{i=1}^N i^{-1/2}(1+\log i)\le2\sqrt N(1+\log N)\). The derivative of each bounded local covariance passes canonically, so (5) controls the actual canonical physical envelope as well. It controls the finite-strip Fisher derivative uniformly in width. A derivative bound for the canonical projected Fisher information itself must not be inferred without the missing conditional-projection identification.

This note records an independent analytic check, not a resolution of the reverse mixed-state or endpoint entropy problem. No canonical file, navigation, or commit was changed.

## Final written-file audit

**Verdict: PASS.** The complete actual [source file](reverse-slab-score.md), equations (1)–(16), and [canonical theorem](../work/logarithmic-third-response.md), equations (1)–(24), were read after completion. Both agree with the independent derivation above. No mathematical correction is required.

The center-Bernstein proof handles complex coefficients by phase rotation and real part, then an odd polynomial. Its strict Chebyshev-extremum signs and triple central zero give the claimed contradiction, including even original degree bounds. The Taylor truncation keeps the linear coefficient exactly, has tail \(6\,2^{-M}\le a\), and has real-interval norm at most \(2a\). Thus the factor \(4aM/\rho\) is correct, including \(a=1\). The subsequent conversion to the displayed \(C_3\) uses valid inequalities for both branches of \(a_{ij}\).

The annulus count, dyadic logarithmic sum, and nine central terms give exactly the stated \(C_{\rm tail}^{\sharp}\) and \(C_{\rm sum}^{\sharp}\). Their finite-index passage preserves the canonical absolute tail without extending any outward auxiliary state to infinite volume. In the Fisher calculation, anchoring at the positive index places every negative index beyond the radius used in the tail. This gives the factor \(8C_{\rm tail}^{\sharp}\sqrt N(1+\log N)\), while the two terms anchored at zero have combined coefficient five. The physical energy normalization contributes precisely \((2\beta)^3\).

The source and canonical files both preserve the key scope distinction: equality with Fisher information holds at finite transverse width; the canonical derivative bound is for the finite-covariance quantity \(J_N\). Neither file differentiates the inequality \(I_N\le J_N\) or asserts equality of those canonical functions.

For canonical (17)–(21), the imported local fourth-response variation is used only for fixed triples and admissible profile interpolation. Clipping the two summed indices can only reduce the absolute estimates. The cutoff \(R=\lceil\delta^{-2/3}\ell_\delta^{2/3}\rceil\), \(\ell_\delta=3+\log(1/\delta)\), gives the stated coefficients \(51K_4\) and \(2C_{\rm tail}^{\sharp}\). The logarithmic inequality used for the tail is positive at \(\delta=1\) and increases with \(\log(1/\delta)\). The chosen \(\omega\) is continuous at one, increasing on both sides, and tends to zero at the origin. The direct absolute-sum bound covers \(\delta>1\).

The amplitude-to-coupling conversion in (22) is \(2\beta|t-s|\), and each pressure third derivative carries \(8\beta^3\). The existing clipped finite-segment identity is used before averaging, so no homogeneous approximation near its endpoints is inserted. The convergence assertion (23) correctly chooses an intermediate exponent \(\gamma<\gamma'<1/3\) and combines its common Hölder bound with the already proved uniform \(C^3\) convergence. It does not claim endpoint \(C^{3,1/3}\) convergence.

Finally, integrating the third-derivative difference against \((|u|-v)^2/2\) gives exactly the coefficient \(8\beta^3H_\sharp/6\) in (24). This is valid for either admissible sign of \(u\), including one-sided endpoints. Its stated \(|u|^{10/3}\log(e/|u|)^{2/3}\) order is correct. No fourth derivative or enlarged projected-entropy window is asserted.

This final audit read the completed proofs and their new interfaces; it did not rerun the imported outward-reference, clock, pressure-limit, or plane-Fisher proofs. No canonical file, navigation, or commit was changed.
