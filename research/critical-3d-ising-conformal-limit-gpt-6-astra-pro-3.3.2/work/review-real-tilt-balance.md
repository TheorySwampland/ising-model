# Independent review of the real-tilt balance and reciprocal obstruction

Date: 2026-10-06. Reviewer: amplitude-flow branch. This review checks complete mathematical derivations in the two frozen law-shape drafts. It is not a second claim to have read every primary article mentioned in their source checkpoints.

## 1. Reviewed artifact

* batch11-law-real-tilt-balance.md, SHA256 49cfe8cd6462fef0b23c0cbc584c2ed14de6375df663a3cceb4194a150cd0797.
* batch11-law-reciprocal-transform-obstruction.md, SHA256 14b2ff8293543d817c27308cc68108723ff4fff22bac6ac2ea4419d031d0cdf7.

Both complete texts were read. The reviewer also read completely the own-unit Lee--Yang coordinate, Gaussian spectral, Gaussian heat-flow, signed-energy, and fourth-cumulant matrix proofs that provide the adopted mathematical input.

**Verdict:** all newly asserted mathematical statements in the two drafts pass this independent review. No proof correction is requested. Their original-target limitation is accurate: neither proves a fixed pure power, a positive Binder limit, nor full law convergence.

## 2. Scalar defect comparison and logarithmic slope

With \(h(u)=u-\log(1+u)\), direct integration gives

\[
\frac{u^2}{2(1+u)}\le h(u)\le\frac{u^2}{2}.
\]

In the scalar canonical representation, \(u_j=p_jz^2/2\) and \(B=3\sum_jp_j^2\). Thus

\[
\frac{z^4B}{24(1+z^2/2)}
\le H(z)\le\frac{z^4B}{24}.
\]

The factor \(24\), the denominator \(1+z^2/2\), and the direction of both inequalities are correct. The allowed canonical Gaussian part cancels from \(H=z^2/2-\log M\). Positivity of \(B\) makes \(H(z)>0\) for every real \(z\ne0\).

For

\[
a(u)=\frac{(1+u)(u-\log(1+u))}{u^2},
\]

independent differentiation gives

\[
a'(u)=\frac{(u+2)\log(1+u)-2u}{u^3}.
\]

The numerator has derivative \(\log(1+u)-u/(1+u)>0\), starts at zero, and is strictly positive for \(u>0\). Therefore \(\varphi(u)=2/a(u)\) decreases from \(4\) to \(2\), with values strictly between those endpoints on the positive axis.

The identity \(zu_j'(z)=2u_j\) then makes \(zH'/H\) the \(h(u_j)\)-weighted mean of \(\varphi(u_j)\). Since \(u_j\le z^2/2\), the bound

\[
\varphi(z^2/2)\le zH'(z)/H(z)\le4
\]

is correct. This is a scalar positive-source calculation and does not assume higher signed matrix cumulant positivity.

## 3. Exact flow and cumulative constant

The sign in the actual MGF flow is

\[
\dot M=c(zM'-z^2M)+z^2M\delta+\widetilde R,
\qquad
\delta=Q(0)-Q(z)>0.
\]

Substitution into \(H=z^2/2-\log M\) gives

\[
\dot H=czH'-z^2\delta-\widetilde R/M.
\]

Hence the displayed logarithmic balance with

\[
\Theta=z^2\delta/H,\qquad
\epsilon=-\widetilde R/(MH)
\]

has the correct two signs. On the real axis \(M\ge1\); the exact \(z^4\) in the error cancels against the \(z^4B\) lower bound for \(H\). The resulting error \(Ce^{-cN}/B_N\) is integrable in \(d\log N\) by the native Binder lower bound. The lower endpoint of the chosen real-amplitude annulus is positive, so the initial value of \(\log H\) is uniformly finite there.

The identity

\[
\int c\,dt=3(T-t_0)-\frac12\log(V_T/V_{t_0})
\]

gives the mean interval \([1/2,5/6]\), using the retained variance growth exponents \(5\) and \(13/3\). Because \(c_N>0\) on the large-scale tail, it is legitimate to multiply the scalar slope bounds by \(c_N\).

The endpoint contribution \(-\log H_T\), divided by \(T-t_0\), lies in \([0,3/4]\) in the stated liminf/limsup sense, uniformly over a fixed compact real-amplitude annulus. It follows that

\[
\frac{\varphi(R^2/2)}2
\le\liminf\inf_{r\le|z|\le R}
\frac1{T-t_0}\int\Theta_{e^t}(z)\,dt,
\]

\[
\limsup\sup_{r\le|z|\le R}
\frac1{T-t_0}\int\Theta_{e^t}(z)\,dt
\le4\cdot\frac56+\frac34=\frac{49}{12}.
\]

The order of infimum, supremum, and scale limit in these conclusions is justified by the uniform error and endpoint estimates. No existence of a time average is being asserted.

Since \(\delta/B=\Theta H/(z^2B)\), the conversion to the bounds with \(B\) as denominator gives precisely

\[
\frac{z^2\varphi(z^2/2)}{48(1+z^2/2)}
\quad\text{and}\quad
\frac{49z^2}{288}.
\]

Their small-\(z\) limits agree with the previously known mean bounds for the fourth curvature, but the new proof correctly does not interchange the \(z\to0\) limit with the infinite scale average.

## 4. Common sequence and scope

The positive lower time average at the smallest amplitude \(r\) gives arbitrarily large scales satisfying \(\delta_N(r)\ge\eta B_N\) for every \(\eta\) strictly below that lower average. The previously proved real-tilt monotonicity then gives the same inequality for all \(r\le|z|\le R\) on those same scales. Multiplication by \(M_N(z)\ge1\) yields the stated covariance form.

This is a common unbounded sequence for a compact amplitude interval. It is not a pointwise lower bound at every large scale, and \(B_N\) itself may tend to zero. The remaining signed integral \(c_N\zeta_N(z)-\Theta_N(z)\) is preserved explicitly.

The last section's proposed finite signed integral is a sufficient convergence condition for \(\log H\), not a necessary condition for a Gaussian limiting law. This is consistent with the text's statement that Gaussian limits remain possible. No entropy covariance is removed.

## 5. Exact reciprocal obstruction

For \(J=\tfrac12\log7\), the two-spin correlation is

\[
\tanh J=(7-1)/(7+1)=3/4.
\]

For \(X=\sigma_1-\sigma_2\), the probabilities are \(7/8\) at zero and \(1/16\) at each of \(\pm2\). Thus

\[
F(s,-s)=\frac78+\frac18\cos(2s)
=1-\frac{s^2}{4}+\frac{s^4}{12}+O(s^6).
\]

The inverse expansion is

\[
\frac1{F(s,-s)}
=1+\frac{s^2}{4}
\left(\frac1{16}-\frac1{12}\right)s^4+O(s^6)
=1+\frac{s^2}{4}-\frac{s^4}{48}+O(s^6).
\]

A real vector MGF on a neighborhood of the origin restricts on \((s,-s)\) to the MGF of a real scalar \(W_1-W_2\). Its fourth derivative at zero is a nonnegative fourth moment, but this expansion gives \(-24/48=-1/2\). The contradiction is exact and needs no numerical search.

It disproves the proposed multivariate reciprocal MGF representation and therefore its stronger infinitely divisible version. The signed direction is essential. It supplies no counterexample to the positive-source higher quadratic-form conjecture or to matrix complete monotonicity of \(C_{\sqrt u f}\).

The Taylor coefficient relation

\[
\left.\frac{d^m}{du^m}C_{\sqrt u f,ij}\right|_{u=0}
=\frac{m!}{(2m)!}
\kappa_{2m+2}(\sigma_i,\sigma_j,f\cdot\sigma,\ldots,f\cdot\sigma)
\]

has the correct factorial. Complete monotonicity on \(u>0\), with the asserted analytic continuation at zero, would imply the stated alternating Taylor signs. The draft correctly does not assert the converse.

## 6. Source scope

The mathematical proof above uses the retained positive-source scalar canonical product and the actual Gaussian flow already fully read in this unit. The new primary checkpoints on Newman, Shlosman, Camia--Jiang--Newman, and the Blume--Capel note remain attributed to the law-shape source audit at its declared reading depth. This reviewer did not relabel those external proofs as independently reread.

The two-spin obstruction is proved directly from its finite Gibbs measure. No external higher-Ursell sign theorem is needed to establish it. The draft correctly distinguishes a pointwise spin-mark or coupling-derivative theorem from a signed quadratic-form theorem.

The two frozen texts are ready for integration with these declared scopes and hashes.
