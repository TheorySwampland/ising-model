# Independent review of the covariance-stationary pinning tangent

**Unit:** Ising 3.3.7.  
**Batch:** 006.  
**Reviewer:** cluster_spatial006.  
**Author reviewed:** root.  
**Date:** 2026-10-09 UTC.  
**Verdict:** PASS for the complete frozen manuscript PT1–PT12 and its explicitly stated derivative and endpoint consequences. No author-file edit or mathematical correction was needed. The original non-Gaussian conformal-limit target remains open.

## 1. Frozen identity, independence, and actual reading

The complete reviewed [work/pinning-tangent.md](../work/pinning-tangent.md) has 14,055 bytes, SHA256 dae4248120f2ef5bbc0553c2fb57427dcc4308c39c03e2d694222116e617ce0d, Git blob 0aebed24f4781c728dfd04c6624f2f73cac81c59. Its complete [handoff](pinning-tangent.md) was also read: 6,564 bytes, SHA256 4693c2c29dbb5ce9c0600bf7dadd31f7fc4e48f57df9d936d4f39eb3aafabb12. These identities were independently computed from the files.

The reviewer did not develop this path, its covariance cancellation, or its endpoint proof. The earlier narrow consultation on a Hermite-Hilbert tightness argument for GC is unrelated to the present radial calculation.

The actual [gaussian-cluster.md](../work/gaussian-cluster.md) dependency was read through the full portions used here:

- Section 2: the finite matrix and conditional sign kernel GC1–GC2, with the neighboring moment proof read for context.
- Section 3: the original spectral definition GC6, the finite principal precision/killed-walk construction, and the complete GC9 kernel bound.
- Section 4.1: the Fourier convention, Riesz normalization, real-mesh Poisson estimate, and Gaussian covariance limit.
- Sections 7–8 in full: GC23–GC40, including finite differentiation, finite Laplace concentration, regression, radial compensation, the ordered outer-volume derivative limit, its all-real source asymptotic, one-dimensional conditioning, and the local sign-kernel comparison.
- Sections 10.2–10.3 in full: the unmodified-path nonmonotonicity example and the precise mass/response-integral obstruction.

The GC identity actually read is 47,436 bytes, SHA256 43dc04db079e75efec5b650263ba970f3f70178b025bfbf1ab06766f58e8e846. Its unrelated auxiliary-field theorem is not re-reviewed here; the separate full GC review belongs to cubic_amplitude006.

The actual local argument surrounding IF1–IF3 in [information-flow.md](../work/information-flow.md) was read for the fixed-target plus-boundary limit. That file has 12,473 bytes and SHA256 6297624f8f8a45a6cef0ebcf642ee2eb132f8da2e3ed48fae54f75de584361ae. Only its previously approved critical plus-magnetization continuity consequence is used in PT. No new quantitative mixing input or half-space theorem is needed.

A narrow parallel consultation asked gaussian_cluster006 to check only the bounded-correction extension of the finite Laplace endpoint. That agent supplied the global majorant in Section 5 below; it was independently recomputed before inclusion. This consultation is disclosed and is not represented as a second full PT review. The reviewer independently checked every PT claim, including the finite endpoint. No checker or numerical scan was run.

## 2. Definition, normalizability, and local differentiability

For every \(g_x>0\),
\[
 \tau_x(t)=t+\big(g_x^{-1}-1\big)\frac{t}{1+t}
          =\frac{t(t+g_x^{-1})}{1+t}\ge0
 \quad(t\ge0).
\]
The extra total quadratic form is therefore nonnegative. The original \(Q>0\) controls tails, while \(\prod_x|\phi_x|^t\) is locally integrable. Thus PT3 is a finite probability measure for every nonnegative \(t\), with exactly the Gaussian \(N(0,G)\) at zero.

There is a fixed finite-graph two-sided neighborhood of zero on which \(Q+\operatorname{diag}\tau(t)\) stays positive definite and \(t>-1\). Powers with these exponents, multiplied by the logarithms arising on differentiation and any fixed polynomial observable, are integrable near every coordinate hyperplane. A common positive Gaussian quadratic lower bound handles infinity. This justifies the normalized expectation derivative at zero, including a two-sided derivative.

The density is invariant under global sign reversal at every parameter, so all coordinate means vanish. Its radial correction has no sign dependence; the orthant decomposition has the exact edge energy \(\sum_{\{x,y\}}J_{xy}r_xr_y\sigma_x\sigma_y\), with no missing factor of two.

## 3. Cancellation of the entire quadratic sector

Differentiating the coefficient gives \(\tau'_x(0)=g_x^{-1}\). The unnormalized logarithmic tangent is therefore PT6:
\[
 U_0=\sum_x\left(\log|\phi_x|-\frac{\phi_x^2}{2g_x}\right).
\]
For \(Z_x=\phi_x/\sqrt{g_x}\), Gaussian regression gives
\[
 E_0[\phi_u\phi_v-G(u,v)\mid Z_x]
 =\frac{G(u,x)G(v,x)}{g_x}(Z_x^2-1),
\]
also when \(u=v\) or one of these vertices is \(x\). The conditional covariance residual supplies exactly the subtracted constant.

Writing \(m=E\log|Z|\), integration by parts on the positive half-line yields
\(E[Z^2\log|Z|]=m+1\). Its zero-end boundary term is \(z\log z\) times a bounded density and vanishes. Consequently
\[
 E[(Z^2-1)\log|Z|]=1
 =E[(Z^2-1)Z^2/2].
\]
The constant \(\tfrac12\log g_x\) has zero inner product with \(Z_x^2-1\). Every summand of the covariance derivative therefore vanishes separately, proving all entries of PT5 simultaneously.

The precise polynomial interpretation is as follows. The uncentered \(U_0\) is orthogonal to the second Gaussian chaos. The normalized density score \(U_0-EU_0\) is orthogonal to all polynomials of degree at most two: constants by centering, linear polynomials by parity, and centered quadratics by the preceding regression. No orthogonality of the uncentered \(U_0\) to a nonzero constant is needed or asserted by the second-sector calculation.

## 4. Four-point Wick projection and normalization

At a centered Gaussian reference law, differentiating a four-point cumulant gives the expectation of its fourth Wick polynomial against \(U_0\). The six single-pair subtractions and three double-pair constants in that Wick polynomial are exactly the derivatives of the three covariance products. This formula keeps their multiplicities when labels coincide.

For a completely explicit check, write each of the four marked coordinates as
\[
 \phi_i=\frac{G(i,x)}{\sqrt{g_x}}Z_x+\xi_i,
\]
where the Gaussian residual vector is independent of \(Z_x\). Conditional expectation of the Wick generating exponential cancels the residual covariance contribution. Its coefficient of the four formal source labels is the product of the regression coefficients times \(H_4(Z_x)\), irrespective of coincidences among their underlying vertices. This is precisely the coefficient
\(\prod_iG(i,x)/g_x^2\) in PT7.

The second half-line integration by parts gives
\(E[Z^4\log|Z|]=3m+4\), so
\[
 E[H_4(Z)\log|Z|]=-2,\qquad
 E[H_4(Z)Z^2]=EH_4(Z)=0.
\]
The new quadratic correction thus removes none of the fourth tangent. PT7 has the correct negative sign and denominator.

For a nonzero real source \(b\), \(V_0=b^TGb>0\). Since the Gaussian fourth cumulant is zero, differentiating its variance-normalized negative gives
\[
 D'_0=-\kappa'_4(X)/V_0^2
 =\frac{2}{(b^TGb)^2}\sum_x\frac{(Gb)_x^4}{g_x^2}.
\]
PT5 additionally gives \(V'_0=0\). Invertibility of \(G\) ensures a nonzero component of \(Gb\), proving strict positivity. Signed sources are valid. Strict positivity is not asserted for every four-vertex tuple in a disconnected graph.

## 5. Finite Laplace endpoint with negative bounded corrections

The finite endpoint proof is valid even when some \(a_x=g_x^{-1}-1\) are negative. The following global bound was supplied by gaussian_cluster006 in the disclosed narrow consultation and independently checked by this reviewer. It makes the zero-radius and large-radius control explicit.

Let \(n=|V|\), \(A=\max_x(-a_x)_+<1\), and \(\theta_t=t/(1+t)\). For
\(\psi(r)=\log r-r^2/2\), one has \(\psi''(r)\le-1\), \(\psi'(1)=0\), and therefore
\[
 \psi(r)\le-\tfrac12-\tfrac12(r-1)^2
 \quad(r>0).
\]
The remaining orthant exponent satisfies
\[
 -\tfrac12(\sigma r)^TQ(\sigma r)
 -\tfrac12\theta_t\sum_xa_xr_x^2
 \le \tfrac A2|r|^2
 \le A|r-\mathbf1|^2+An.
\]
Thus, for \(t\ge4\), the complete integrand in every orthant is at most
\[
 e^{-nt/2+An}\exp[-t|r-\mathbf1|^2/4].
\]
This bound uses \(Q>0\) and \(a_x>-1\), not \(a_x\ge0\).

After \(r=\mathbf1+t^{-1/2}u\), any fixed polynomial insertion is dominated by a fixed polynomial in \(|u|\) times \(e^{-|u|^2/4}\). The domain is \(u_x>-\sqrt t\), whose indicator tends to one pointwise. This single integrable majorant covers the near-zero boundary as well as infinity.

The exponent converges pointwise to
\[
 -|u|^2-\tfrac12\sum_xd_x-\tfrac12\sum_xa_x
          +\sum_{\{x,y\}}J_{xy}\sigma_x\sigma_y.
\]
Dominated convergence gives the orthant leading factor
\(e^{-nt/2}t^{-n/2}\pi^{n/2}\) times that sign weight at radius one. The diagonal factors are sign independent and cancel in the normalization. The endpoint is exactly the same-\(J\) Ising law, and the identical argument with any fixed polynomial proves all polynomial moments. This verifies PT9 in its finite-graph scope.

## 6. Actual Gaussian boxes and volume-uniform radial estimates

The Gaussian precision is the principal matrix
\(\beta_c(L_{\rm lat})_{HH}\), with retained diagonal \(d=6\beta_c\). It is a killed Gaussian covariance, not the singular graph Laplacian with its boundary degree changed. At hard radius one its retained diagonal is a sign-independent constant, so the sign law is nevertheless exactly the free-boundary Ising model on \(H\).

The killed-walk zero-step term gives \(g_{H,x}\ge d^{-1}\). Monotone inclusion into the transient unrestricted three-dimensional Gaussian Green function gives \(g_{H,x}\le g_\infty<\infty\). The actual Fourier integrability at zero is \(q(k)^{-1}\asymp|k|^{-2}\) in three dimensions. Thus
\[
 a_{H,x}\in[g_\infty^{-1}-1,d-1]
\]
uniformly, as written.

The conditional radial coefficient obeys
\[
 q_x-d=\frac{t(t+g_{H,x}^{-1})}{1+t}\ge t/2,
 \qquad |q_x-t|\le d+A_{\beta_c}
 \quad(t\ge1).
\]
These estimates have no hidden dependence on the containing set.

For the one-dimensional conditional law, set
\(V'(r)=q_xr-h_x-t/r\). Boundary terms give \(EV'=0\) and
\(\operatorname{Cov}(R,V'(R))=1\). Since \(V''\ge q_x\), the two-copy covariance formula yields
\(\operatorname{Var}R\le q_x^{-1}\); differentiation in \(h_x\) gives the same Lipschitz constant for the mean. At \(h_x=0\), \(ER^2=(t+1)/q_x\), and subtracting the variance bound gives the lower bound \(m_x(0)^2\ge t/q_x\).

Only \(V'\) and \(RV'\) must be integrable. Their zero-end behavior is integrable for \(t\ge1\), including \(t=1\); no square-integrability of \(V'\) is invoked. From the displayed bounds on \(q_x\), the zero-field mean is uniformly bounded and differs from one by \(O_{\beta_c}(t^{-1})\).

Under a fixed full sign pattern, the finite-graph moment
\(M=\max_x\|R_x\|_2\) is finite before any uniform estimate. Conditional centering and the six-neighbor bound give
\[
 M\le q_{\min}^{-1/2}+\max_xm_x(0)+(d/q_{\min})M.
\]
The inversion is harmless:
\[
 (1-d/q_{\min})^{-1}
 =q_{\min}/(q_{\min}-d)
 \le 2(t+d+A_{\beta_c})/t.
\]
It is uniformly bounded for \(t\ge1\). This proves the claimed volume- and sign-uniform \(M\) bound. Repeating the conditional estimate around one gives
\[
 \|R_x-1\|_2
 \le q_{\min}^{-1/2}+C_{\beta_c}/t+(d/q_{\min})M
 \le C_{\beta_c}t^{-1/2}.
\]
Cauchy–Schwarz on
\(R_xR_y-1=(R_x-1)R_y+(R_y-1)\) gives the edge estimate PT12.

## 7. Local sign comparison and its order of limits

Conditioning all radii and the signs outside \(\Lambda_R\) leaves exactly the sign kernel PT4. Interpolating its edge strengths to \(\beta_c\) bounds the derivative of any event probability by the sum of the absolute edge perturbations. The condition \(H\supset\Lambda_{R+1}\) ensures that all edges touching \(\Lambda_R\), including its boundary edges, are present. Averaging the PT12 bound gives the first term in PT10.

The exact-\(\beta_c\) kernels with all deterministic boundary signs admit a common monotone finite-volume coupling, for example the monotone heat-bath construction with common update randomness. It brackets each such kernel by the all-plus and all-minus kernels. The infinite free restriction is a mixture of these kernels by DLR, so the same bracketing applies. A disagreement in \(K\) is bounded by a plus/minus disagreement there. Its union bound is
\[
 \sum_{x\in K}\tfrac12
  \big(\langle\sigma_x\rangle^+_{\Lambda_R}
       -\langle\sigma_x\rangle^-_{\Lambda_R}\big)
 =\sum_{x\in K}\langle\sigma_x\rangle^+_{\Lambda_R}.
\]
This checks the stated TV convention and constant.

Fixing \(K,R\) first makes the radius error tend to zero uniformly in every containing \(H\). The already approved critical continuity input then removes the boundary term as \(R\to\infty\). Hence any exhausting \(H\) and diverging \(t\) have the stated fixed-cylinder limit, without a relation between their rates. The argument is not uniform for a growing observation set or source.

## 8. Outer limit of finite derivatives and the real source scale

The finite derivative formula is unchanged from GC25 for each fixed \(H,N\), despite the \(H\)-dependence of its counterterm. At fixed real \(N\), killed Green monotonicity and \(g_{H,x}^{-1}\le d\) dominate the numerator by
\[
 d^2\sum_x(Gw_N)_x^4<\infty.
\]
The kernel decay is \(O(|x|^{-1})\) for the nearest-neighbor Gaussian endpoint; its fourth convolution power is summable in three dimensions. The variance denominators converge to a finite positive value. Dominated convergence therefore proves the ordered outer-volume limit stated in Section 6.

The full real-\(N\) Fourier/Riemann-sum calculation was checked in the actual GC proof. It scales \(G_sb_N\) as \(N^{-\Delta}h_s(x/N)\), with a uniform \(C(1+|x|/N)^{-2\Delta}\) bound. Its fourth power is summable because \(8\Delta>3\), including \(\Delta=1/2\). Thus the response at the nearest-neighbor Gaussian endpoint is \(C_{1/2}N(1+o(1))\), with a positive finite constant. Uniform multiplication of the Gaussian precision cancels from that normalized formula.

These are first derivatives in finite boxes, followed by their outer limit at fixed source width and then the real large-width limit. They are not proved derivatives of an infinite-volume positive-\(t\) path. The vanishing finite-box covariance derivatives neither construct such a path nor establish covariance matching beyond first order.

## 9. Additional exact failure check for the corrected path

The following extra observation was derived by the reviewer during this audit and communicated to root. Root then independently recomputed its exact variance, scalar rational expansion, and negative derivative as a narrowly scoped review of this reviewer-authored counterexample. That check is not an independent vote by root for root's own PT manuscript; PT1–PT12 remain fully reviewed by cluster_spatial006. The extra observation is not needed for PASS. It strengthens the retained failure record: unrestricted graph/diagonal monotonicity fails even for the new corrected path itself.

Take two independent coordinates with \(Q=\operatorname{diag}(1,100)\) and source \(X=2\phi_1+\phi_2\). Then \(g=(1,1/100)\) and \(a=(0,99)\). The one-coordinate density is proportional to
\(|\phi_i|^t e^{-q_i(t)\phi_i^2/2}\), so direct half-normal moment recurrence gives
\[
 v_1(t)=E_t\phi_1^2=1,\qquad
 v_2(t)=E_t\phi_2^2
       =\frac{(t+1)^2}{t^2+200t+100}.
\]
Each coordinate's normalized deficit is \(2t/(t+1)\). Independence therefore gives the exact rational identity
\[
 D_t=\frac{2t}{t+1}\,
          \frac{16+v_2(t)^2}{(4+v_2(t))^2}.
\]
Since \(v_2(t)=1-198/t+O(t^{-2})\), direct expansion yields
\[
 D_t=\frac{34}{25}+\frac{9334}{125t}+O(t^{-2}).
\]
The expression is rational and analytic in \(1/t\) near zero, so
\[
 D'_t=-\frac{9334}{125t^2}+O(t^{-3})<0
\]
for all sufficiently large \(t\). Root's independent scalar check used \(F(v)=2(16+v^2)/(4+v)^2\), \(F(1)=34/25\), and \(F'(1)=-48/125\), giving the same first-order coefficient \((9504-170)/125=9334/125\). Both covariance derivatives at \(t=0\) still vanish, as PT5 requires. This disproves a graph- and diagonal-uniform monotonicity shortcut for the corrected family. It makes no claim about the actual homogeneous nearest-neighbor diagonal and its growing spatial source. No numerical test is involved.

## 10. Final disposition and limits

The complete frozen PT manuscript passes. It gives an explicit positive pinning path at every finite graph; a normalized score with its entire quadratic Gaussian sector removed; the same strictly positive contracted fourth-deficit tangent; the exact original-coupling finite Ising endpoint with all polynomial moments; and a volume-uniform return to the critical Ising state on each fixed cylinder.

The coefficient uses the same finite Gaussian box and may depend on that box. No consistency of intermediate finite-volume measures, positive-time criticality, fixed covariance along the path, scale-uniform response integral, or original-Ising deficit gap is claimed. The growing-source endpoint cost and higher-order tuning remain open. The original fixed normalization, all-mesh spin-field limit, moments, non-Gaussianity, OS/clustering, separated regularity, and Möbius covariance remain unproved by this supplement.

No mathematical correction, author-file mutation, checker execution, or remote operation was needed for this review.

