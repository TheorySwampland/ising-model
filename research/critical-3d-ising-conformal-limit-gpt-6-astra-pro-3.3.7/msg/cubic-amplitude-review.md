# Independent review of cubic amplitude and bounded magnetic response

**Unit:** Ising 3.3.7.  
**Batch:** 006.  
**Reviewer:** cluster_spatial006.  
**Author reviewed:** cubic_amplitude006.  
**Date:** 2026-10-09 UTC.  
**Verdict:** PASS for the complete initial body CA1–CA50 and for the separately appended analytic addendum CA51–CA63, with the qualifications recorded below. No mathematical correction or author-file edit was needed.

The reviewer did not develop this argument. Root proposed the actual real-source experiment and therefore delegated its independent mathematical review. The review independently reconstructed the finite-current inequalities, the local averaging rates, the weighted complex differential equations, the residual source shift, the Lee–Yang comparisons, and the fixed-degree Hermite conclusion. The original three-dimensional non-Gaussian conformal-limit problem remains open.

## 1. Exact reviewed identities and append preservation

The original complete body was first read and reviewed at:

- [work/cubic-amplitude.md](../work/cubic-amplitude.md), first 30,985 bytes, SHA256 2e2ff8e1d4856ccbc7c17c4a5b7469b51bf8ace472509b826b25f0ad51180aa8.

After the author appended Section 10, the complete new section was read separately. A fresh read-only byte check established:

- Whole manuscript: 39,466 bytes, SHA256 c2b08bc3a6402a479e365d01e4d43530f5824cae44b7fac9728fa8642f33a4cc.
- Original prefix, bytes 0 through 30,984: 30,985 bytes and exactly the original SHA256 above.
- Appended suffix: 8,481 bytes, SHA256 5af0d36b6a6a073351394efe7f88511759f5c5b4e0cb59763a6fb723b53322c6.

Thus removing the suffix restores the exact earlier reviewed body. This review covers every numbered statement CA1–CA63, not only the abstract or the author's proof map.

The following two finite-check artifacts were fully read, and their final identities independently checked:

- [check/cubic_amplitude.py](../check/cubic_amplitude.py): 6,269 bytes, SHA256 b1b1281d682643d4b7ca44122858de25a9f78143bac19f01f69cfa6a79e890a8.
- [check/cubic_amplitude.json](../check/cubic_amplitude.json): 4,514 bytes, SHA256 0f85af551f5800c17b7a4ebdaf33782ed8b28753c781e33c9a44170abe1f3ae0.

The checker was statically reviewed; its saved result was inspected. No test was rerun. No concrete numerical ambiguity remained that would justify repeating the author's exact calculation.

## 2. Actual old dependencies read

The six following manuscripts were read completely, including their proofs and source/limitation sections. Their bytes were then hashed directly:

| Dependency | Bytes | SHA256 |
|---|---:|---|
| [spectral-bridge.md](../work/spectral-bridge.md) | 21,954 | 602d327fb15b91f9238be80ff8602b14dbfc6fcce191c5f0e437d007171475d5 |
| [effective-memory.md](../work/effective-memory.md) | 35,167 | ff162246cbed3e164e41a106a0eaf13b94664396880a12bafe35d068f3ba8251 |
| [local-noise.md](../work/local-noise.md) | 17,233 | 00d62851967d95bb0c8d76447d19542969b59cb3b05c966734cf42ec82832ebd |
| [zero-spectrum.md](../work/zero-spectrum.md) | 21,399 | 03d4642c4527d4425f7043c8b98b28e26f67868a94b210ef2ae743a656cb6c8f |
| [scale-density.md](../work/scale-density.md) | 15,092 | 09edb7eedf675c58345d5af7d7517c31c1c6c40858647bfaafeb15703f4b40d1 |
| [cluster-compensation.md](../work/cluster-compensation.md) | 26,330 | ae434efedafe993276b999b7036d929210940663720b432ec1571e7441e806c3 |

For the lower critical susceptibility estimate inherited by SD12, the complete actual RS10–RS12 argument, its model definitions, and its stated finite-set source were also read in [response-scales.md](../work/response-scales.md), 14,087 bytes, SHA256 30f667d266670bafc7350e785a65fd49686421c8bc5a1502dc3f0d0e2497808f.

In particular, the finite-set criterion is used with the finite free correlation before volume monotonicity. Applied to a cubic box, every crossing edge has its inside endpoint on the boundary shell and each endpoint is counted at most six times. This yields the stated uniform lower shell mass and then \(\chi_R\ge cR\). No critical exponent or periodic-volume susceptibility is inserted.

The specific imported interfaces were checked in their actual proofs: strict positivity of the six-neighbor force covariance multiplier and the closed-generator domain passage in SB; the pointwise conditional carré, score identity, parity force exponential bound, and coefficient sums in EM; signed-source infrared passage and lattice convolution in LN; the positive-source Lee–Yang product including a possible Gaussian part in ZS; real-scale Gaussian variance estimates in SD; and the spatial correlation/Gaussian convolution estimates in CC. Their previously stated established primary inputs remain the same. The present review does not claim a new proof of those external theorems or adopt unrelated continuum assertions from those manuscripts.

## 3. Original-model normalization and critical scales

All variables refer to the prescribed zero-field infinite critical free state on the actual nearest-neighbor \(\mathbb Z^3\) model, with rate-one heat bath. For the common Gaussian spatial profile, the force covariance proof gives
\[
 W_N=E(HF_N)^2\asymp N^3,\qquad
 V_N\asymp N^3\Xi(N),\qquad cN\le\Xi(N)\le CN^2.
\]
The exact identities \(d_N=\nu\sum w_N^2/V_N\), \(u_N=W_N/V_N\) consequently give
\[
 \lambda_N=\frac{\nu\sum w_N^2}{\sqrt{V_NW_N}},
 \qquad cN^{-1}\le\lambda_N\le CN^{-1/2}.
\]
Both sides are essential. The lower bound is not replaced by an unproved exponent when the final absolute error is divided by \(\alpha_N\). For large real \(N\), the normalization of \(R_N\), its variance one, its orthogonality to \(Y_N\), and \(\alpha_N\asymp\lambda_N\) follow exactly.

At each fixed real scale all coefficient sequences involved are in \(\ell^1\). Fixed-scale conditional identities therefore pass from finite sums by uniform convergence; the force's closed-generator identities have the domain justification supplied in SB. This does not require an infinite-volume current measure or a continuum limit.

## 4. Finite currents, two crossings, and coincidences

The same-graph switching identity CA11 is valid on every finite zero-field graph with nonnegative couplings. Its source-feasibility event says that each total-current component has even intersection with the switched source set. At fixed total current the labeled-edge color-switching map preserves the weights; this also covers vanishing individual couplings without dividing by a two-point function.

The one-step Gaussian estimate CA12 follows by choosing another marked vertex in the component of the selected source and then taking a union bound before switching. Repeated application gives the usual pairing majorant.

For disjoint nonempty even sets \(A,B\), the covariance is represented by the complement of the \(B\)-feasibility event. On that complement a total-current component has an odd number of \(B\) marks. Since its total number of marks is even, it also has an odd number of \(A\) marks. Choosing one crossing pair and switching gives the first-crossing sum. After removing that pair, the remaining marks in each group are odd. Every Gaussian pairing of the remaining marks must therefore contain another cross pair. Bounding these two factors by the largest cross correlation proves CA14, with the stated double-factorial constant. The proof uses parity and switching; it assumes neither two independent crossings nor a BK inequality.

The sharper even-set/two-spin inequality CA17 was separately checked in every label case:

- When \(y,z\) are distinct and outside \(A\), failure of their connection forces the \(y\)-component to contain an \(A\) mark. One switch followed by the one-step Gaussian estimate from \(z\) gives the ordered sum over distinct \(i,j\in A\).
- When \(y=z\), the covariance vanishes.
- When precisely one of \(y,z\) belongs to \(A\), dropping the nonnegative product term and applying the one-step estimate to the other mark gives a sub-sum on the stated right side, with the coincident correlation equal to one.
- When both are distinct elements of \(A\), the term \(i=y,j=z\) alone bounds the remaining correlation after dropping that product.

Nonnegativity is GKS and survives these coincidences. Fixed marked sets then pass through increasing finite free boxes. The proof never requires a switching theorem formulated directly in the infinite state.

## 5. Even-local rate and the cubic projection

For two distant bounded even local functions, their Walsh expansions contain only even monomials apart from constants. CA14 applies to every nonconstant pair of monomials once the supports are disjoint. Taking absolute values of their finitely many coefficients is legitimate; neither local function needs to be nonnegative. The pointwise bound \(G(x)\le C(1+|x|)^{-1}\), inherited through the checked infrared/MMS estimate, yields the covariance decay \(C(1+\mathrm{distance})^{-2}\).

The diffuse lattice-weight convolution then yields variance \(O(N^{-2})\), hence an \(L^2\) averaging error \(O(N^{-1})\), for all real scales. The shell powers are correct: the region up to distance \(N\) contributes \(N^{-3}N=N^{-2}\); the outer dyadic sums converge. This supplies the previously missing even-local two-crossing rate identified in LN Section 8.

The separate CA17 estimate with a positive spin source bounds
\[
 |\operatorname{Cov}(B_x,Y_N^2)|
 \le C_B\max_{i\in K}\left(\sum_y a_{N,y}G(x+i-y)\right)^2
 \le C_B\Xi(N)/N^3.
\]
The positive-definite Gaussian convolution maximum and the real-scale comparison used here are present in the checked dependencies. Averaging the bound against the normalized nonnegative weights defining \(K_N\), and controlling the fourth coefficient remainder, gives the sharper error in CA10 through the exact inherited cubic identity SB28. The result is \(D_N+O(\Xi(N)/N^3)\); it supplies no positive lower bound on \(D_N\).

## 6. Local coefficient calculus and the weighted ODE

The definitions \(b_x=w_x/\sqrt{W_N}\), \(X_N=\sum b_xf_x\) give \(\sum b_x^2\le1/\kappa\) and \(\delta_N=\max|b_x|=O(N^{-3/2})\). The derivative \(g_x=\delta_xX_N\) is independent of the value of \(\sigma_x\), as required for the conditional derivative. Its local bound \(u_x\), the sums \(\sum|b_x|u_x^2\), and the analogous mixed source sums give the claimed \(O(\delta_N)\) endpoint remainder.

Every factor in the seven local terms of \(J_N\) is even: in particular a single-spin derivative of the odd conditional mean is even under the global spin flip. Thus the new even-local averaging estimate applies to \(J_N-1\), as well as to \(K_N-1\). Their means, bounded sup norms, and \(O(N^{-1})\) \(L^2\) errors all follow with the written normalizations. \(J_N\) need not be pointwise nonnegative. The total influence bound for \(J_N\) follows from finite range and the summable coefficient products.

The exact common-profile identity
\[
 \Gamma(A_b,Y_N)=\lambda_NK_N
\]
has the correct factor: \(b_xa_x=w_x^2/(\sqrt{W_N}\sqrt{V_N})\). No assertion for arbitrary unrelated profiles is needed.

For the weighted second deviation, Hölder with exponents \(4/3\) and \(4\) gives
\[
 E[(J_N-1)^2e^{hY_N}]
 \le (E|J_N-1|^{8/3})^{3/4}
      (Ee^{4hY_N})^{1/4}
 \le C_hN^{-3/2}.
\]
The last power follows from the bounded sup norm and the \(O(N^{-2})\) unweighted second moment. This step does not silently assume a tilted fourth-moment estimate.

The discrete product rule at the actual endpoint contains
\(-2\sigma_x(\delta_xV)(\delta_xW)\). Retaining it with \(V=J_N-1\) gives the CA39 derivative term and a remainder bounded by the stated influence and endpoint sums. The reviewer checked the factors of \(i\) and the signs in both equations:
\[
 F'+(s-iz\lambda_N)F=-sA+O(\lambda_N/N+\delta_N),
\]
\[
 A'+sA=-sE[(J_N-1)^2e^U]
       +iz\lambda_NE[(J_N-1)K_Ne^U]
       +iE[\Gamma(A_b,J_N)e^U]+O(\delta_N).
\]
The source-free part \(A'+sA\) is therefore \(O(N^{-3/2}+\lambda_N/N)\) on fixed compact parameter sets. All uses of exponential moments here are justified by Lee–Yang and, for complex force parameters, by EM7 as checked below.

## 7. Solving, orthogonalizing, and keeping the even term

Solving the \(A\) equation and then the \(F\) equation gives the deterministic integral \(\int_0^s u e^{iz\lambda_N(s-u)}\,du\). Its leading term is \(s^2/2\), including for negative real \(s\). The integrating factors have the stated signs. The absolute remainder before residual normalization is
\[
 O(\lambda_N^2+\lambda_N/N+N^{-3/2}).
\]

The exact residual substitution is
\[
 E e^{isR_N+zY_N}
 =F_N(s/\mu_N,z-is\lambda_N/\mu_N),
 \qquad \mu_N=\sqrt{1-\lambda_N^2}.
\]
Taylor expansion in the source supplies \(-is\lambda_NM_N'(z)\); the force coupling supplies \(+is\lambda_N zM_N(z)\). The shift of \(C_N\) costs \(O(\lambda_N/N)\) because its derivative has the same \(N^{-1}\) bound. Replacing \(\lambda_N\) by \(\alpha_N\) costs \(O(\lambda_N^3)\). Finally,
\[
 \lambda_N^2/\alpha_N=O(N^{-1/2}),\quad
 (\lambda_N/N)/\alpha_N=O(N^{-1}),\quad
 N^{-3/2}/\alpha_N=O(N^{-1/2}).
\]
This proves the absolute \(O(\alpha_NN^{-1/2})\) remainder at all sufficiently large real scales.

The even modulation \(-s^2C_N(z)/2\) must remain in the full joint transform: \(C_N=O(N^{-1})\) need not be \(o(\alpha_N)\) under the available lower bound \(\alpha_N\ge c/N\). The manuscript retains it and removes it only when taking the relevant odd-force part. That distinction is mathematically necessary and correctly implemented.

## 8. Actual magnetic tilt and characteristic comparisons

The measure with density \(e^{hY_N}/M_N(h)\) is exactly the original Ising Gibbs measure tilted by the summable field \(ha_{N,x}\). The observable \(R_N\) continues to use the original zero-field force and normalization. No claim that it is the centered tilted force enters the proof.

For real \(h\), \(M_N,C_N,M_N'\) are real and \(M_N(h)\ge1\). Taking the imaginary part therefore eliminates the even term exactly and proves CA7.

The checked Lee–Yang parametrization
\[
 M_N(z)=e^{gz^2/2}\prod_j(1+\theta_jz^2),\quad
 g+2\sum_j\theta_j=1,\quad
 D_N=12\sum_j\theta_j^2
\]
gives
\[
 h-\frac{M_N'(h)}{M_N(h)}
 =2h^3\sum_j\frac{\theta_j^2}{1+\theta_jh^2}.
\]
Since \(0\le\theta_j\le1/2\), both CA9 constants follow. CA48 keeps the vanishing error when comparing the actual sine expectation; it does not assert positive finite-scale response when its proposed main term is smaller than that error.

For the imaginary source, \(M_N(it)=\phi_N(t)\) and \(M_N'(it)=-i\phi_N'(t)\). Checking both sine differences gives the sign in CA49. On \(0<t<\sqrt2\),
\[
 -(t\phi_N(t)+\phi_N'(t))
 =2t^3\phi_N(t)\sum_j\frac{\theta_j^2}{1-\theta_jt^2},
\]
with \(1-t^2/2\le\phi_N(t)\le1\). This yields the two written comparison constants in CA50. The positive Gaussian component causes no extra term because the variance normalization already cancels it in the logarithmic derivative.

## 9. Independent review of the appended complex/Hermite argument

The force exponential estimate and Lee–Yang imply, without independence,
\[
 Ee^{uX_N+vY_N}
 \le (Ee^{2uX_N})^{1/2}(Ee^{2vY_N})^{1/2}
 \le e^{2u^2/\kappa+v^2}.
\]
Summing the four signs bounds absolute exponential moments. The coefficients in the linear passage from \((X_N,Y_N)\) to \((R_N,Y_N)\) remain uniformly bounded for large \(N\). This verifies CA51–CA52 and every polynomially weighted exponential moment needed for differentiation.

For complex \(s,z\), the modulus on a spin chord is bounded by
\[
 e^{\operatorname{Re}(isX_N+zY_N)}e^{2|\delta_x(isX_N+zY_N)|}.
\]
The second factor is uniformly bounded on each fixed parameter compact by the local coefficient maxima. Combining the first factor with the joint exponential bound proves CA53–CA54, including the weighted \(N^{-3/2}\) second deviation. The possible factor involving \(\operatorname{Im}s\) is controlled, not dropped.

At fixed \(N\), the variables are bounded and the transforms and error functions are entire. The same differential identities hold with the holomorphic derivative in \(s\). Integrating along the straight segment from zero to complex \(s\) gives uniformly bounded propagators on fixed disks; the stated estimates on their moduli and segment lengths are valid. The enlarged compact used after the residual source shift contains the full shifted segment. Consequently CA56 has the claimed uniform holomorphic error, independent of real \(N\).

Substituting \(s=-i\zeta\) changes the sign of the quadratic term to \(+\zeta^2C_N/2\). Multiplying by the Hermite generating factor cancels the force Gaussian prefactor. Cauchy's estimates on fixed positive radii then give exactly the \(k!\rho^{-k}\) and \(k!\ell!\rho^{-k}r^{-\ell}\) constants in CA59. In particular:

- Degree one is \(\alpha_N(zM_N-M_N')\) to the stated smaller error.
- Degree two is \(C_N(z)\), with its written coefficient and the same error.
- Every fixed degree at least three is \(O(\alpha_NN^{-1/2})\).

The source derivatives give CA61–CA62. The first identity of CA63 legitimately uses the sharper earlier cubic estimate, whereas its second identity uses the fixed-degree Cauchy bound. No claim uniform in growing Hermite degree or in an infinite series is made. This appended selection result passes independently of the finite checker.

## 10. Static checker scope and final limits

The checker uses integer spin weights for rational hyperbolic tangents, with common denominators canceled exactly, then a Walsh transform of the complete spin enumeration. Its covariance comparisons clear the correct powers of the partition sum. XOR source handling includes repeated and coincident labels; the even-mask precedence and ordered distinct-pair loops are correct.

The saved graph list includes a disconnected graph and graphs through eight vertices. The saved totals agree with the program's loops: 432 spin atoms, 784 one-step Gaussian inequalities, 11,712 even-set/two-spin inequalities including 9,176 coincidence/overlap cases, and 1,824 checks each of the first-crossing and two-crossing estimates. All are saved as PASS. This is exact finite-algebra evidence for CA12, CA14, CA16, and CA17; it is not a test of the critical state, the infinite-volume passage, or the analytic asymptotics.

The approved theorem concerns the particular original force and common Gaussian profile at all sufficiently large real scales, with fixed compact source parameters and fixed Hermite orders. It proves a bounded observable of the original magnetically tilted Ising model whose response measures the same unknown deficit \(D_N\), and it gives the stated even-local rate and Hermite selection. It proves no positive deficit lower bound, no static field limit, no conformal covariance, no spectral or generator limit, and no uniform infinite-Hermite interchange. The retained even degree-two modulation remains available at the coupling scale. No mathematical issue was found within those stated quantifiers.
