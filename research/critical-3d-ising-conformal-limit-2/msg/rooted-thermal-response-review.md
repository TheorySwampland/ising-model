# Review of rooted thermal response

Date: 2026-10-06. Reviewer: Lacia, independent native-geometry audit. Workspace baseline: b0c16379e27c23b0c4860848a411c60edbe00f27. **Verdict: pass.** Lacia read the complete [rooted thermal response proof](rooted-thermal-response.md), equations (1)–(25), and checked its finite response input against the complete [weighted response proof](native-weighted-response.md), its [independent review](native-weighted-response-review.md), and the [finite-free scope audit](native-response-scope-review.md).

The new result is the justified rooted convolution and its consequences, together with the actual thermal amplitude and variance comparison. The finite four-spin inequality and fixed-support IIC theorem remain inherited inputs. No substantive correction to the reviewed proof is required.

## Source limit and spatial tail

Setting the last two marks equal in the accepted finite inequality gives \(-U_4(0,x,z,z)=2G(z)G(x-z)\). Division by the original \(G(x)\) therefore produces exactly equation (9), including both edge endpoints and the coefficient \(\beta_c\). The factor multiplying the first two squared correlations cancels correctly. The finite free-volume limit is taken with \(x,z\) fixed; its denominator is eventually at least \(G(x)/2\), and its far-edge upper bound has order \((1+|u|)^{-4p}\). Thus this first passage is justified without a lower covariance estimate uniform over all finite-volume sources.

The subsequent source limit needs the distinct estimate
\[
q_e(x)\le C\bigl[(1+|u|)^{-p}+(1+|x-u|)^{-p}\bigr].
\]
This follows from the Lebowitz numerator and the two-sided power law by the three-point comparison; adjacent endpoints only change the constant. Multiplying by the squared Green kernel gives a stationary tail of order \(M^{3-3p}\) and a moving-source convolution. For \(1<p<3/2\),
\[
(h_{2p}*h_p)(x-z)\le C(1+|x-z|)^{3-3p}.
\]
For \(p=3/2\), its upper bound is \(C(1+|x-z|)^{-3/2}[1+\log(2+|x-z|)]\). Both bounds vanish uniformly when \(|x-z|\ge2M\) and \(M\to\infty\). This verifies the order of limits in (11)–(12), rather than merely applying pointwise convergence inside an infinite sum.

For each fixed edge, the accepted fixed local-odd theorem gives the direction-independent limit \(a_e\). The switched four-point estimate gives
\[
|G(u)-G(v)|\le a_e\le G(u)+G(v).
\]
Consequently the limiting convolution is absolutely convergent because \(3p>3\), and it satisfies
\[
\beta_c\sum_{e=\{u,v\}}
[G(z-u)^2+G(z-v)^2]a_e
\ge2G(z)-G(z)^2\ge G(z).
\]
Every edge remains in the sum. No identification of a nonlocal bridge event in an infinite IIC, growing-support source limit, or deleted-domain comparison is needed.

## Scale estimate

The gradient lower bound is valid using only the two constants in the assumed power law. For a sufficiently narrow family of \(cR^2\) parallel segments, the starting correlations exceed the ending correlations by \(cR^{-p}\). The sum of their absolute edge differences is therefore at least \(cR^{2-p}\). The segments are edge-disjoint and lie in the prescribed box.

Summing the full convolution over \(\Lambda_r\) gives the Stieltjes inequality (13), with nearby kernel \(Cr^{3-2p}\) and distant kernel \(Cr^3s^{-2p}\). The pointwise upper bound on \(a_e\), together with the number of edges in a shell, gives
\[
\int_{(T,\infty)}s^{-2p}\,dA(s)\le CT^{3-3p}.
\]
Hence the choice \(r=\lfloor\varepsilon T^{(3p-3)/p}\rfloor\) makes the remaining tail at most a fixed small fraction of \(r^p\). This proves the all-scale bound \(A(T)\ge cT^{3p-3}\). The exponent is larger than \(2-p\) exactly when \(p>5/4\); dividing by \(\chi_T=T^{3-p}\) gives precisely \(\kappa_p=\min\{1,6-4p\}\).

The limsup argument keeps the tail rather than discarding it. If \(L=\limsup A(R)/R^p<\infty\), then eventually \(A(s)\le(L+\varepsilon)s^p\). The boundary term at infinity in integration by parts vanishes, and
\[
\int_{(4r,\infty)}s^{-2p}\,dA(s)
\le2(L+\varepsilon)(4r)^{-p}.
\]
Together with the corresponding bound on \(A(4r)\), equation (13) forces \(L\ge c\). This proves the stated subsequential lower bound and does not prove an all-scale \(R^p\) lower bound.

At \(p=3/2\), the nearby squared-Green sum is logarithmic. With \(r=\lfloor\varepsilon T\rfloor\), the remote contribution \(Cr^3T^{-3/2}\) is absorbed into \(cr^{3/2}\), yielding \(A(T)\ge cT^{3/2}/(1+\log T)\). The strict-\(p\) limsup statement is appropriately not extended to this endpoint.

## Actual amplitude and variance

The analytic construction uses the already reviewed [centered count estimate and complex insertion](growing-energy-odd-projection.md), whose [independent review](growing-energy-odd-projection-review.md) covers the fixed-source denominators and uniform integrability. It is restricted to \(1<p<3/2\).

The product in (18) is the correct insertion for the additive coupling path \(J_e(z)=\beta_c+zb_e/\chi_R\). The exact finite identity is
\[
\mathbf E_c^{0x}P_R(z,n)
=M_R(z)\,\frac{G_{J(z)}(0,x)}{G_c(x)}.
\]
For real \(z\), it is the ordinary Gibbs thermal tilt. The modulus-squared estimate uses the real count profile \(2\beta_c\log|1+zb_e/(\beta_c\chi_R)|\). Its centering discrepancy is bounded by \(C\sum_e|zb_e/\chi_R|^2=O(R^{2p-3})\), so the common small complex disk supplies uniform integrability. At each fixed \(R\), local IIC convergence therefore passes the expectation, and the uniform analytic bounds give locally uniform convergence. No perturbed IIC is assumed.

Both limiting factors equal one at zero and are uniformly bounded on a common disk. Cauchy estimates give a smaller common disk on which they stay away from zero. Thus their quotient and logarithms are analytic there, with uniform derivative bounds. For real parameters in the signed interval, the actual couplings remain positive, and GKS gives \(f_R'\ge0\) and \(r_R'\ge0\).

Differentiating the product twice gives the exact correction
\[
r_R''(0)=
\operatorname{Var}_{\mathrm{IIC}}U_R
-\operatorname{Var}_c Z_R
-\sum_e\frac{b_e^2\,\mathbf E_c^{0\infty}n_e}
{\beta_c^2\chi_R^2}.
\]
In particular, the proof does not replace additive bond heating by an exponential count tilt. The last term is \(O(R^{2p-3})\), since the fixed-edge identity and the bound on \(a_e\) give a uniform bound on \(\mathbf E_c^{0\infty}n_e\).

## Positive projection and response continuation

The finite projection (20) is an exact conditional identity. Conditional on the total counts, labeling the copies turns the binomial allocation weights into a uniform law on admissible red-blue colorings. A fixed cycle flip reverses the color of any chosen nonbridge copy while preserving both color-source parities. Copies of an edge with total count at least two belong to a parallel two-edge cycle. Every bridge copy of the total multigraph separates its two sources by cut parity and must be red. Thus the conditional expectation of \(n_{1,e}-n_{2,e}\) is exactly the indicator that \(m_e=1\) and this edge separates the sources. For repeated source labels, the total multigraph has even degree at every vertex, so no bridge copy occurs. This proves the nonnegative formula for \(V_\theta\), including that case.

The derivative in (21) uses the score of the full independent pair:
\[
S_\theta=\sum_e\frac{b_em_e}{\chi_RK_e(\theta)}
-\mathbf E_\theta\sum_e\frac{b_em_e}{\chi_RK_e(\theta)}.
\]
The conditional coloring law does not depend on the couplings. Differentiating \(V_\theta\) therefore only differentiates its displayed coefficients, and gives exactly the negative correction in (21). Since each coefficient derivative in absolute value is at most \(C_B/\chi_R\) times the original coefficient, this correction is bounded by \(C_By_{H,\theta}/\chi_R\). The score must be centered under the perturbed pair law, as it is in the proof.

The exponential estimate is also correctly centered. The variables \(W_1,W_2\) use the same original finite critical bond mean, so that their difference is exactly \(D_\theta\). Their centered sum is exactly \(S_\theta\). The sourced current is not asserted to have mean zero. The accepted count proof applies with this finite critical center after the outer volume is large enough that its critical source denominator is at least half its positive infinite value; the threshold may depend on the support and the source vertices.

For each current, the perturbed law has the centered Radon–Nikodym density \(e^{L_\theta}/\mathbf E_0e^{L_\theta}\). The uniform exponential bound controls its second moment in the numerator. Jensen and the uniform first-moment bound give the necessary positive lower bound for the denominator, also for cooling. The profiles for \(W_i\) are uniformly bounded because \(K_e(\theta)\ge\beta_c/2\). Hölder then gives the claimed joint exponential bound for \(D_\theta,S_\theta\). Since \(S_\theta\) is measurable with respect to the total current, conditional Jensen gives the joint exponential bound for \(V_\theta,|S_\theta|\). No order-\(R^p\) uncentered mean is used.

Truncating the score at \(T\) yields
\[
|\mathbf E_\theta V_\theta S_\theta|
\le T\mathbf E_\theta V_\theta+C_Be^{-c_BT}.
\]
The joint exponential moment controls the discarded product. Choosing \(T\) proportional to \(\log(C_0/y)\), and including the explicit coefficient derivative, proves
\[
|y'|\le C_By\log(C_0/y).
\]
If \(y=0\), nonnegativity gives \(V_\theta=0\) almost surely, and the exact derivative is zero as well. The convention at zero is therefore consistent with the finite identity.

For positive \(y\), the substitution \(L=\log(C_0/y)\) gives \(|L'|\le C_BL\), proving the two powers in (23). The zero initial value is covered by the divergent Osgood integral for \(1/[y\log(C_0/y)]\). The proof first obtains this inequality on finite graphs, then exhausts at fixed support and sources, then takes the fixed-support far-source limit. The uniform analytic construction passes the correlation derivatives in both steps. It does not pass or identify a global bridge event in an infinite IIC.

At zero parameter, this differential estimate and the exact additive-path correction give precisely
\[
\left|\operatorname{Var}_{\mathrm{IIC}}U_R
-\operatorname{Var}_cZ_R\right|
\le C_B\lambda_R(b)\log(C_0/\lambda_R(b))+C_BR^{2p-3}.
\]
The expression is interpreted continuously at zero. It proves variance agreement when \(\lambda_R(b)\to0\), and does not prove either variance vanishes.

## Finite perturbation and scope

Writing \(L=\log(C_0/\lambda)\ge1\), equation (23) gives \(r_R'(\theta)\ge\lambda e^{-C_sL|\theta|}\) throughout the fixed small interval. Its integral in either direction is at least \(c_s\lambda/L\). The upper bound in (23) controls \(|r_R|\) by \(sC_0(\lambda/C_0)^{e^{-C_Bs}}\). Exponentiating these bounded logarithmic responses gives every assertion in (25), including cooling, the single logarithmic loss, the uniform upper bound, and the zero-amplitude convention. Substituting (4) yields the stated \(R^{-\kappa_p}/(1+\log R)\) lower bound for the unit profile.

The upper bound shows that \(\lambda_R(b)\to0\) implies uniform convergence of the amplitudes to one on smaller signed intervals. Conversely, if the amplitude tends to one at either fixed nonzero small parameter, the corresponding positive lower bound forces \(\lambda_R(b)\to0\). This equivalence is valid along arbitrary radii and uniformly bounded nonnegative profiles.

These are lower bounds for an actual far-field response to local additive coupling changes. They do not provide \(A(R)\gtrsim\chi_R\), compare a second source at fixed distance \(KR\) with the IIC limit, or exclude Gaussian spin scaling. The endpoint is used only for the convolution consequence, not for the strict-\(p\) exponential-integrability argument. This review is analytic; no numerical regression or finite-graph scan is used as evidence.
