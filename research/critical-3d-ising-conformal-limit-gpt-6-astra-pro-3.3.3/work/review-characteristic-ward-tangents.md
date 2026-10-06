# Independent review of bounded characteristic Ward traces

Reviewed 2026-10-06. Read the complete [characteristic-ward-tangents.md](characteristic-ward-tangents.md), and reread the final clarification restricting the moment order to \(0<p<\infty\). Reviewed SHA-256: `2fdfe4d8c7ef055cd6604bf7117be379b99d55dc3e69f9200ef612c865fa7027`.

**Verdict:** the exact exponential identities, deterministic estimates, normalizer substitution, and tangent-limit passages are correct. The bounded-insertion commutator retains the exact inner generators and the reversed bracket sign. There is no remaining mandatory correction. The results identify and constrain Ward responses along an existing tangent; they do not assert that any such response vanishes.

## 1. Automatic bounds and the nonzero-tangent proviso

The moment and normalizer consequences used here are proved in [automatic-spin-tangent-moments.md](automatic-spin-tangent-moments.md), independently reviewed by root. The present note uses them only on the assumed law-convergent sequence. No family-wide estimate outside that sequence is inferred.

The positive-probe fourth-moment bound and Paley–Zygmund imply bounded second moments. The scalar comparison is for expanded even moments, not a pointwise domination of signed smears. A fixed nonnegative Schwartz majorant exists for every finite list of tests. Uniform higher moments then supply all finite joint moment convergence. The critical lower kernel gives \(d_a=O(a^2)\), which entails both \(d_a\le1\) eventually and \(\epsilon_a=d_aa^{-3/2}\to0\).

The extra observation for nonzero tangents is also correct. For a fixed Schwartz test,
\[
\sum_{x,y}|g(ax)g(ay)|(1+|x-y|)^{-1}=O_g(a^{-5}).
\]
For \(|x-y|\le a^{-1}\), the inner convolution is \(O(a^{-3})\) by discrete Cauchy–Schwarz and the kernel sum is \(O(a^{-2})\). Outside this region, the kernel is \(O(a)\) and the two lattice \(\ell^1\) norms contribute \(O(a^{-6})\). This proves the variance upper bound stated after (7), including its tail.

A nonzero random tempered distribution has a nonzero evaluation on at least one fixed test: countably many Hermite coordinates already separate distributions. The limiting mean is zero, and moment convergence then gives positive limiting variance for that test. The variance upper bound consequently forces \(d_a\ge c_ga^{5/2}\) on the sequence. Neither this lower bound nor \(d_a\le Ca^2\) fixes a power law.

## 2. Exact two-value exponential derivative

Write \(X_a(g)=X_{\ne x}+t_x\sigma_x\), with \(t_x=d_ag(ax)\). Then
\[
\partial_x e^{iX_a(g)}
=i\sin(t_x)e^{iX_{\ne x}}.
\]
Using \(e^{-it_x\sigma_x}=\cos t_x-i\sigma_x\sin t_x\) gives exactly
\[
e^{iX_a(g)}
\left(i\sin t_x\cos t_x+\sigma_x\sin^2t_x\right).
\]
This verifies (8) with both the real quadratic term's sign and its coefficient. No boundedness or smallness of the full smear \(X_a(g)\) has been assumed.

With \(p(u)=\sin(d_ag(u))\cos(d_ag(u))\) and \(r(u)=\sin^2(d_ag(u))\), for \(d_a\le1\),
\[
p-d_ag=O(d_a^3),\qquad r=O(d_a^2),
\]
uniformly together with each fixed finite number of derivatives. All these sampled smooth families have a common compact support. In particular their finite differences have the extra factor \(a\) required below.

## 3. Deterministic first-generator bound

For the antisymmetric central-difference matrix \(K\), the transpose applied to any sampled smooth family is a uniformly bounded first-order operator. Thus
\[
\sum_x(A\sigma)_x[p_x-d_ag(ax)]
=\sum_x\sigma_x(A^T(p-d_ag))_x
=O(d_a^3a^{-3}).
\]
The same statement is valid for a family depending on \(d_a\), because its derivative bounds are uniform. It would not follow from a bare pointwise \(O(d_a^3)\) estimate.

The transpose of the chosen generator is
\[
A_a(v)^Tg
=-v\cdot\nabla g+(\Delta/3-1)(\operatorname{div}v)g+O(a^2).
\]
Multiplying this remainder by \(d_a\) and summing \(O(a^{-3})\) sites gives \(O(d_a/a)\). This confirms the representation coefficient and sign in (9)–(10).

For the quadratic contribution, antisymmetry gives the exact orientation pairing
\[
\sum_xr_x\sigma_x(K\sigma)_x
=\tfrac12\sum_{x,y}K_{xy}(r_x-r_y)\sigma_x\sigma_y.
\]
There are \(O(a^{-3})\) active bonds, \(K_{xy}=O(a^{-1})\), and \(r_x-r_y=O(ad_a^2)\). Its size is therefore \(O(d_a^2a^{-3})\). The diagonal part has that same bound directly.

Since the common exponential has modulus one, all three errors are configurationwise bounds. They prove (10) without a moment hypothesis:
\[
O(d_a/a+d_a^2a^{-3}+d_a^3a^{-3}).
\]
Under \(d_a=O(a^2)\), the terms are respectively \(O(a)\), \(O(a)\), and \(O(a^3)\). This is the claimed \(O(a)\) budget.

At fixed \(a\), the compact supports and finite stencil range make the relevant generator and score insertions local, finite functions. Passing the finite-free-box identities to the actual infinite free state first is legitimate and requires no uniform joint box/mesh limit.

## 4. Limiting trace and contact normalization

The exact adjoint identity pairs the raw score with the bounded exponential before taking any approximation. The remaining term
\[
X_a(T_vg)e^{iX_a(g)}
\]
converges in expectation by finite-evaluation law convergence and its uniform higher moment bound. Hence (12) is precisely the directional derivative of the limiting characteristic functional. Its existence is not a zero Ward identity.

The contact calculation has an independent direct check. Put \(F_x=f(ax)r_x\). Reindexing the backward nearest-neighbor term yields
\[
\sum_xF_x\sigma_x(\sigma_{x+e_i}-\sigma_{x-e_i})
=\sum_x(F_x-F_{x+e_i})\sigma_x\sigma_{x+e_i}.
\]
The summand difference is \(O(ad_a^2)\), so this expression is \(O(d_a^2a^{-2})\). The contact prefactor \(1/(2a)\) then gives \(O(d_a^2a^{-3})\).

For the linear part,
\[
\frac{i}{2a}\sum_x f_xp_x(\sigma_{x+e_i}-\sigma_{x-e_i})
=-i\sum_x\sigma_xD_{i,a}(fp)_x.
\]
Replacing \(p\) by \(d_ag\), and then \(D_{i,a}(fg)\) by \(\partial_i(fg)\), gives exactly the negative sign and the two other errors in (14). The left prefactor is correct because
\[
Z_{a,i}(f)/(2a^{5/2})=(2a)^{-1}\sum_xf(ax)J_i(x).
\]

The white-noise independence theorem now applies with its normalization premise automatically satisfied. Mixed moments of the joint limit pass by Hölder and the higher moments of both fields. The leading independent limit still omits the order \(a^{5/2}\) response recovered by the contact prefactor. The supplement does not discard that response.

## 5. Exact exponential commutator and its arbitrary-normalizer estimate

For \(x\ne y\), the factor \(ip_x+\sigma_xr_x\) is independent of \(\sigma_y\). Applying the two-value identity twice therefore gives the exact product in (16), with no extra Boolean product-rule correction at this step. Its expansion is
\[
-d_a^2g(ax)g(ay)e^{iX_a(g)}+O(d_a^3),
\]
uniformly on the relevant sites and configurations.

In the leading error term, the common exponential can be pulled outside both sums. Excluding \(y=x\) removes exactly the diagonal of \(B\), leaving
\[
\sum_{y\ne x}B_{yx}g(ay)=(K_a(w)^Tg)_x.
\]
The remaining coefficient \(g(ax)(K_a(w)^Tg)_x\) is a uniformly smooth compact family. Antisymmetric pairing with \(A\), plus its bounded diagonal, gives the first term \(Cd_a^2a^{-3}\).

For the uniform \(O(d_a^3)\) remainder, there are \(O(a^{-3})\) contributing neighboring pairs and the matrix coefficient is \(O(a^{-2})\). Thus
\[
|\mathcal E_{A,B}e^{iX_a(g)}|
\le C(d_a^2a^{-3}+d_a^3a^{-5}),
\]
as asserted. Both terms are \(O(a)\) at \(d_a=O(a^2)\). The second estimate uses no higher moment of the spin field.

The replacement of \(A\) by \(C=BA-AB\) in the first-generator estimate also checks out. The previously reviewed decomposition has an antisymmetric range-two part with entries \(O(a^{-1})\), and a symmetric fixed-range part with entries \(O(1)\). The symmetric quadratic term is bounded directly; skew pairing works over distance at most \(2a\). Its transpose and the required derivative-controlled Taylor expansion act uniformly on the family \((p-d_ag)/d_a^3\). Thus there is no hidden \(a^{-1}\) loss in the cubic sine remainder.

Finally,
\[
C^T=A^TB^T-B^TA^T,\qquad
[T_v,T_w]=T_{[w,v]}
\]
fix the bracket sign in (18)–(19). The adjoint insertion in (20) is exactly
\[
\mathbb E\!\left[
W_A L_BF-W_B L_AF-W_CF\right]
=\mathbb E\!\left[[L_A,L_B]F-L_CF\right]
=\mathbb E[\mathcal E_{A,B}F].
\]
The inner \(L_AF,L_BF\) stay exact. The argument never multiplies the ordinary generator error in (10) by a raw score, which could invalidate the error estimate.

## 6. Representation parameter and cutoff scope

All constants may depend on the fixed real parameter \(\Delta\). That parameter labels the chosen first-order test representation; no dilation law or critical scaling dimension is derived from it. The identities hold for any fixed choice, as the source states.

For a true conformal vector field, choose its compact cutoff equal to it on an open neighborhood of the compact probe supports. For sufficiently small \(a\), this also covers the one- and two-step stencil neighborhoods required by the inserted generator and commutator. Alterations farther away do not affect these insertions. This does not assert zero Ward response for every compactly supported vector field or for probes in a cutoff transition region.

Continuum translations of the spin tangent are compatible with the arbitrary normalizer: round each fixed shift to a lattice shift and dominate the sampled test difference by \(CaH\) for a fixed positive Schwartz envelope. Moment positivity and its bounded variance give an \(L^2\) error \(O(a)\). Cubic symmetries pass exactly. These inherited symmetries do not force dilation or special-conformal trace cancellation.

The final \(0<p<\infty\) clarification was reread. No test or source normalizer change is needed. The result is a rigorous conditional identification of characteristic Ward traces and their commutator, with the missing cancellation left explicit.

