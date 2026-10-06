# Independent finite-graph amputation and degree-four review

Reviewer: source-audit agent, 6 October 2026. Both complete scratch proofs were read, their algebra independently rederived, and both embedded `Fraction` certificates run unmodified. The revised mathematical claims pass. No remote file or other research unit was edited.

## Frozen inputs and correction

| File | Final SHA-256 |
|---|---|
| batch10-normalization-local-amputation.md | 67a9922ea543596e1f768214112ced87ce3326bbc86e92c1f0cc5ef93e33774b |
| batch10-normalization-degree4-walsh-obstruction.md | fd0bac20f37a0248e5a425845f7209054d3a871419686112ebb00cb26c4e0bba |

The main proof was first reviewed at SHA `ab0dc80703b5c8ae0a0e7d9dac4da983f0a35393f4aa55136b6ccb8d03da89e4`. Its assertion that the older comparison models fail the new Binder lower bound was unsupported by a four-moment calculation. The parent independently flagged the same issue. The author removed that assertion and now states only that those models have not been verified to satisfy the prescribed nearest-neighbor Gibbs specification, with no inference about their native four-point quantities. I verified that scope correction at the final SHA; the mathematical proof is unchanged.

## 1. Degree at most two, including every repeated-label case

Full support at finite couplings makes the spin Gram matrix \(G\) strictly positive definite. The conditional residual \(\epsilon_x=\sigma_x-m_x\) obeys \(E\epsilon_x\sigma_z=\tau_x\mathbf1_{z=x}\) and \(E\epsilon_x^2=\tau_x\). Its projection onto all single spins is therefore \(\tau_x\sum_zQ_{xz}\sigma_z\), giving \(\tau_xQ_{xx}\le1\) without any inverse-matrix sign assumption.

For degree two, the conditional mean is exactly \(A\sigma_u+B\sigma_v\), with the displayed nonnegative hyperbolic coefficients. Thus \(Q\)'s row is exactly \((e_x-Ae_u-Be_v)/\tau\). Applying this row to the first cumulant leg gives the conditional-residual cumulant, with the minus sign and factor \(\tau\) stated in the proof.

If no source equals \(x\), all residual expectations vanish, even when the source labels repeat. For three distinct sources containing \(x\), conditioning gives

\[
\tau\Gamma_x^{xbc}
=-\operatorname{Cov}(1-m_x^2,\sigma_b\sigma_c)
=2AB\operatorname{Cov}(\sigma_u\sigma_v,\sigma_b\sigma_c).
\]

The coefficient and sign are correct. The formula also makes sense for \(b=c\ne x\), giving zero. All other repeated-source patterns are covered by the direct identity

\[
D_z^{aab}=2G_{ab}G_{za},\qquad
\Gamma^{aab}=2G_{ab}e_a.
\]

This includes three coinciding sources and two repetitions at \(x\). The self-contained two-replica argument proves the needed GKS monomial covariance inequality: every monomial in the reference \((t,q)\) variables has nonnegative expectation after the positive interaction expansion. Overlap can give zero monomials but cannot create a negative term. No external association-to-inverse-covariance implication is used.

## 2. Degree-three coefficient, projection and strict lower bound

The local odd Walsh expansion on three neighbors has exactly one cubic term. Writing \(h(s)=\tanh(s+\gamma)-\tanh(s-\gamma)\), direct subtraction gives

\[
d=\frac{h(\alpha+\beta)-h(\alpha-\beta)}4
=-\frac{\sinh(2\alpha)\sinh(2\beta)\sinh(2\gamma)}
{[\cosh(2(\alpha+\beta))+\cosh(2\gamma)]
 [\cosh(2(\alpha-\beta))+\cosh(2\gamma)]}<0.
\]

There is no missing factor of two. The coefficients in the equal-coupling specialization and the numerical \(t=1/2\) specialization agree.

The row identity is

\[
\tau_xQ_{xz}
=\mathbf1_{z=x}-\sum_i(A_i+dG_{jk})\mathbf1_{z=i}
+d\Gamma_z^{abc}.
\]

Its diagonal part and the orthogonal decomposition \(\epsilon_x=\tau_x(Q\sigma)_x-dR\) give

\[
\tau_x=\tau_x^2Q_{xx}+d^2\mathcal R,
\qquad
\Gamma_x^{abc}=(-d)\mathcal R/\tau_x.
\]

The regression is onto **all** single spins, including \(\sigma_x\). Full support and Walsh linear independence imply \(\mathcal R>0\); no assumption about independence of the neighbors or the exterior is present.

For the quantitative bound, conditioning on every spin outside \(A=\{a,b,c\}\) leaves each of the eight configurations with probability at least \(2^{-3}e^{-2S_A}\). The outside part of any linear predictor becomes a constant. Uniform-cube orthogonality of the cubic monomial against constants and linear monomials gives conditional squared error at least \(e^{-2S_A}\), uniformly over the predictor. Therefore the claimed \(\mathcal R\ge e^{-2S_A}\) and \(\Gamma_x^{abc}\ge(-d)e^{-2S_A}\) are valid. The second inequality uses \(\tau_x\le1\).

This is volume-uniform only when the indicated local incident-coupling sum is bounded. In maximum degree six at coupling \(J\), the estimate \(S_A\le18J\) is correct. It still requires that the amputated vertex itself has exactly three positive neighbors; it is not a bulk degree-six theorem.

## 3. Nonneighbor signs and the elimination subtraction

For \(z\notin\{x,a,b,c\}\), the exact identity reduces to \(\Gamma_z^{abc}=(\tau_x/d)Q_{xz}\). Since \(d<0\), nonnegativity of these components is equivalent to nonpositivity of the corresponding inverse-Gram entries. The diagonal projection bound does not supply those signs.

The degree-two block inverse and Schur complement are correct. In particular,

\[
\Gamma_R=H^{-1}D_R-c\Gamma_x
\]

contains a **minus** sign. When no source equals \(x\), the contact term is zero; otherwise its nonnegativity does not imply a sign for the remaining components. For sources \((x,b,c)\) with \(b,c\in R\), conditional multilinearity indeed gives \(D_R=A D_R^{ubc}+B D_R^{vbc}\). Summing out \(x\) induces the nonnegative pair coupling

\[
J_{\rm eff}=\tfrac12\log\frac{\cosh(J_{xu}+J_{xv})}{\cosh(J_{xu}-J_{xv})}\ge0,
\]

but this fact does not remove the contact subtraction. The conditional identity (4.4) for the weaker one-leg propagation candidate also has the correct signs; the stated covariance differences do not follow from individual GKS signs.

## 4. Degree-four obstruction has the claimed, limited meaning

Averaging the fourth neighbor gives \(f(z)=\sinh(2z)/[\cosh(2z)+\cosh(2H)]\). The cubic coefficient is \([f(3a)-3f(a)]/4\). Triple-angle identities give exactly

\[
d_{123}=\frac{\sinh^3(2a)[\cosh(2H)-2\cosh(2a)]}
{[\cosh(6a)+\cosh(2H)][\cosh(2a)+\cosh(2H)]}.
\]

Both denominator factors are positive. Thus the strict sign threshold in the note is correct. The embedded sixteen-configuration certificate independently gives \(107312/1885609>0\) for \(\tanh a=1/2\), \(\tanh H=9/10\).

This invalidates a same-sign extrapolation of all local cubic Walsh coefficients. It does not invalidate the four-point cone. On the five-vertex star, conditioning on the center or using the independent edge-sign representation gives \(D^{abc}=2t_at_bt_cG_{\cdot x}\) at the center and at every leaf, including the three marked leaves. Hence \(QD^{abc}=2t_at_bt_ce_x\ge0\), regardless of the fourth edge coupling. The proof correctly keeps those two claims distinct.

## 5. Exact checks and source scope

The main embedded certificate was extracted to `batch10-source-amputation-certificate.py` and run with `uv run --offline python`. All displayed fractions, the six-component degree-three row identity, the degree-two contact identity and row, and the no-contact example pass. Its SHA-256 is `419203219302b7e2392155c4fbd2b4073667c9a1542987ecd18273c46615b7aa`.

The degree-four certificate was extracted to `batch10-source-degree4-certificate.py`; SHA-256 `6d5fbf546a2226bb2c41f43f2dc10d101572ae71ece09b658ebdf0236bd8d230`. It also passes. A supplementary cached-moment check runs over all 216 ordered source triples on the displayed degree-two graph and verifies 653 nonnegativity, no-contact, contact, repeated-source and Schur assertions. Its reproducible script is `batch10-source-amputation-extra-checks.py`, SHA-256 `e4fa8e27ece31b2cc86bb2bb54cddb369e16e1f546ea550ba811dcf791faed9a`. The combined record is `batch10-source-amputation-check-report.json`, SHA-256 `ad22ccf93e554c42052496b534101b6b7451950cbbee6e2fd2afe0e57b31656b`. These are finite regression checks, not proofs for arbitrary graphs or infinite-volume scaling.

I independently reopened [Sokal's 1982 primary PDF](https://www.numdam.org/item/AIHPA_1982__37_4_317_0.pdf) and read printed p.374, §5(1a). Its inverse-propagator notation and historical conjectural scope agree with the note. It does not establish the current status of that question and is not a proof premise here. Official `arxiv.org/abs/1905.00516v1`, its HTML endpoint and its PDF endpoint were attempted but did not return accessible text in this review. The author's earlier-version historical comparison is therefore not independently promoted to an adopted theorem or a zero-field counterexample. The finite results above are self-contained without it.

The final scope-corrected main note and the separate degree-four obstruction both pass. They add exact finite local information while leaving the general three-source cone, bulk degree-six response, centered normalization drift and the original full-sequence conformal target unresolved.
