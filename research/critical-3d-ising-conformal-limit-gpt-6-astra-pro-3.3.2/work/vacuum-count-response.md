# Vacuum count response and its exact nonroot remainder

Research date: 2026-10-06. This is a short supplement to `batch12-source-full-taylor-vacuum-response.md`, reviewed at SHA256 `b7441204678109c89e16fb3fc1eefd6718aa21417e8e435c4597ecddc318102c`. It does not change that draft or the frozen Gaussian radius-memory proof. All notation and the fixed critical free-state convention agree with the TA proof. The finite proof is elementary; its critical passage uses exactly the retained fixed-finite-source input audited in `batch12-amplitude-review-vacuum-response.md`.

## Finite identity

On a finite connected graph with positive finite couplings, fix e={u,v}, J=J_e, t=tanh J, B={u,v}, g=Z_B/Z_0, and an even source set T. Let Q=μ₀⊗μ_T and Q⁺=μ_B⊗μ_T. For an ordered marked list, including repeated labels, define L_v^a, M_u^a and α^a=E_{Q⁺}L_v^a−E_Q L_v^a as in TA2. Let n₀ denote the first, vacuum current and Ψ=t^{1−2(n₀(e) mod 2)}.

For every nonnegative function F of the total-current connectivity partition and the fixed marked list, the following identity holds in the extended nonnegative reals. For a signed F, its precise integrability hypothesis is E_Q[n₀(e)|F|]<∞, equivalently E_{Q⁺}|F|<∞:

\[
E_Q[n_0(e)F]=Jg\,E_{Q^+}F.
\tag{VC1}
\]

First take F≥0 and substitute n₀=m+1_e in the weighted sum, using Tonelli. Indeed,

\[
n_0(e)w(n_0)=Jw(n_0-1_e),
\qquad \partial(n_0-1_e)=B.
\]

The resulting m has sources B, so its positive support already connects u to v. Adding one unit on e therefore leaves its total connectivity partition, including the other current, unchanged. The normalized partition ratio is Z_B/Z₀=g. Applying this nonnegative identity to |F| proves the equivalence of the two stated integrability conditions. Truncating the positive and negative parts separately then proves the signed identity under that condition. The sole condition E_Q|F|<∞ is not being used as a substitute for the count-weighted condition. Equivalently, bias Q by n₀(e)/(Jg) and delete one unit on e. The resulting currents have law Q⁺ and the same total partition. When the old vacuum count was one, the odd vacuum subgraph supplies an alternative path; for a count at least two the edge remains positive.

Taking F=1 gives E_Q n₀(e)=Jg. Taking F=L_v^a gives the exact covariance formula

\[
\boxed{
\operatorname{Cov}_Q(n_0(e),L_v^a)=Jg\,\alpha^a.
}
\tag{VC2}
\]

For nonnegative marks, TA5 gives α^a≥0, hence the count covariance is nonnegative. For signed marks, the same identity holds without asserting its sign.

Combining VC2 with TA9 gives

\[
\boxed{
\operatorname{Cov}_Q(n_0(e)-J\Psi,L_v^a)
=Jt\,E_QM_u^a.
}
\tag{VC3}
\]

The factor is Jt, and M_u is the label count in the u-component when that component misses v. It is not the entire non-v label count and not a compensated exterior count. The residual n₀(e)−JΨ has mean zero. In fact, conditional on all vacuum counts away from e, the parity on e is fixed and its conditional count mean is Jt or J/t, namely JΨ. Thus this residual is the centered one-edge conditional count fluctuation. Its covariance with the endpoint-rooted count is exactly the displayed nonroot contribution.

## Odd ensemble

Use the complete root-v odd ensemble \(\mathcal Q_v^z\) of TA14, and retain its source-list weights when augmenting only the vacuum color. The vacuum current is independent of the entire list/sourced-current pair. Both E[n₀(e)∣list]=Jg and E[Ψ∣list]=g are constant. Averaging VC2–VC3 consequently gives covariances of the full joint law:

\[
\boxed{
\operatorname{Cov}_{\mathcal Q_v^z}(n_0(e),L_v^a)
=Jg\,\bar\alpha_{u\leftarrow v}^{a},
\qquad
\operatorname{Cov}_{\mathcal Q_v^z}(n_0(e)-J\Psi,L_v^a)
=Jt\,E_{\mathcal Q_v^z}M_u^a.
}
\tag{VC4}
\]

For nonnegative marks, both right sides are nonnegative. This averaging is valid because the first conditional means are constant. No analogous averaging rule is asserted for the rooted total-connection covariance.

The retained two-selected-label proof, `work/positive-tilt-source-multiplicity.md`, PT13–PT15, permits a mark on the first selected index. With ℓ=Gf and variance-normalized nonnegative f, it gives

\[
E_{\mathcal Q_v^z}M_u^{|a|}
\le z^2 (G(|a|f))_u\ell_u.
\tag{VC5}
\]

The two selected indices remain distinct even when their sites coincide. Removing both leaves the exact odd H_v series, so its cancellation precedes any estimate. In particular E M_u≤z²ℓ_u². This supplies a direct local bound for the remainder in VC4 without a growing window or a b_R term.

## Even Palm identity

Let \(\mathcal E_N^z\), \(\mathscr S_x\), \(\pi_x=zf_N(x)m_x\), and \(\zeta^i(x)\) be the even ensemble, surplus, Palm mass and vacuum parity response of TA37–TA41. For e_x={x,x+e_i}, define

\[
\mathfrak c^i(x)
=\operatorname{Cov}_{\mathcal E_N^z}(n_0(e_x),\mathscr S_x),
\qquad
\mathfrak r^i(x)
=\operatorname{Cov}_{\mathcal E_N^z}
\bigl(n_0(e_x)-J\Psi_{e_x},\mathscr S_x\bigr).
\]

Here J is the common nearest-neighbor coupling β_c. Removing a chosen occurrence at x leaves the same current boundary and the root-x odd count K_x=c_C−1. The vacuum count observable is unchanged, and its mean is Jg in both ensembles. Subtracting these means in the same Palm calculation as TA41 proves

\[
\boxed{
\begin{aligned}
\mathfrak c^i(x)
&=\pi_x\operatorname{Cov}_{\mathcal Q_x^z}(n_0(e_x),K_x)
=Jg\,\pi_x\bar\alpha_{x+e_i\leftarrow x}\ge0,\\
\mathfrak r^i(x)
&=Jt\,\pi_x E_{\mathcal Q_x^z}M_{x+e_i}
=\mathfrak c^i(x)-J\zeta^i(x)\ge0.
\end{aligned}
}
\tag{VC6}
\]

The selected edge varies with x. Neither expression is identified with the response of the total surplus to one fixed edge.

Using the TA notation \(A_N(R,z)=C\mathfrak e_N(R)+e^{z^2/2}b_R\), the root-uniform augmentation bound and π_x≤z²μ_N(x) give

\[
0\le\mathfrak c^i(x)\le Jg z^4\mu_N(x)A_N(R,z),
\qquad
\|\mathfrak c^i\|_{1+q_N}\le4Jg z^4A_N(R,z).
\tag{VC7}
\]

The exact remainder has a stronger bound already available from VC5. The native Gaussian convolution estimate gives ℓ_{x+e_i}²≤Cχ_N/N³ uniformly in x. Therefore

\[
0\le\mathfrak r^i(x)
\le C Jt z^4\mu_N(x)\frac{\chi_N}{N^3},
\qquad
\boxed{
\|\mathfrak c^i-J\zeta^i\|_{1+q_N}
\le C Jt z^4\frac{\chi_N}{N^3}
\le C z^4N^{-1}.
}
\tag{VC8}
\]

The last inequality uses only the actual critical infrared bound χ_N≤CN². Thus the difference of the count and J times the parity response is unconditionally integrable in logarithmic N after division by z⁴, uniformly on bounded positive z intervals. VC8 is an absolute estimate; the relative remainder corollary below additionally uses the retained Binder lower bound.

## Limit and derivative scope

The new observable n₀(e) is unbounded, so its passage requires more than the bounded-score argument in TA. Its needed tail control is elementary and uniform in finite free volumes. For s≥0,

\[
E_{\mu_0}e^{s n_0(e)}
=\frac{Z_0(J_e e^s)}{Z_0(J_e)}
=\left\langle e^{J_e(e^s-1)\sigma_u\sigma_v}\right\rangle
\le e^{J_e(e^s-1)}.
\tag{VC9}
\]

Only the indicated vacuum edge coupling is changed in the numerator. Uniform exponential count moments and the retained finite-component localization pass VC1–VC3 for each fixed finite list. The augmented law can equivalently be handled by the finite-source conditional switching representation already used in TA.

For the odd full ensemble, |L_v^a| is bounded by a constant times m when the spatial support of the mark is finite. The vacuum count is independent of m, and the uniform count moments from the odd factorial budget give bounded second moments of n₀(e)m. This yields uniform integrability when the Taylor cutoff is removed. For the even surplus, |\(\mathscr S\)|≤m²; a fourth list-count moment combined with the vacuum second moment gives the required uniform integrability of n₀(e)m². Bounded Ψ adds no difficulty.

At fixed real N, source and polynomial mark cutoffs can then be removed using their ℓ¹ tails. For spatial tails, dominate a weighted label observable by the corresponding marked list count, or by m times that count for the surplus. These dominating variables depend only on the list and are independent of n₀(e), so the weighted pairing budgets in the TA review multiply by the uniformly bounded vacuum count mean. Inside a finite spatial cutoff, the preceding count-moment argument handles the remaining Taylor tail. The fixed-list current limit is taken first; no theorem for a growing number of current sources is used. VC4–VC8 consequently hold for the complete critical Gaussian source at every fixed real width and then on the stated all-real-width scale bounds.

There is a precise local derivative interpretation of VC2. Hold the marked list, the second-color current law, and any list-mixture weights fixed, and vary only the vacuum coupling on e. Differentiation of its current weights gives

\[
\frac{\partial}{\partial\log J_e^{(0)}}E_Q L_v^a
=\operatorname{Cov}_Q(n_0(e),L_v^a)
=J_e g\,\alpha^a.
\tag{VC10}
\]

This is a vacuum-color derivative. A common physical temperature change also changes the second color, the spin correlations, and the Taylor list law. Those extra derivatives are not represented by VC10.

## Relative remainder

The retained theorem `work/weighted-radial-moment-growth.md`, equation (18), states for every fixed nonzero nonnegative Schwartz probe, through all sufficiently large real N,

\[
L_B(N):=N^{3/4}\log(2+N)B_N\longrightarrow\infty,
\qquad B_N=3-EY_N^4.
\tag{VC11}
\]

The probe here is exactly f(x)=e^{-|x|²/2}, with Y_N normalized by its actual variance; it meets those hypotheses. The complete weighted-radial proof was reread, together with `work/native-path-capacity-anchor.md`. The former derives strict growth A₃(N)/N^{9/4}→∞ from the critical reflected inequality and the all-ratio infrared comparison. The latter proves B_N≥c A₃(ρN)/(N³ log(2+N)) for the actual native component and an independent augmented component. Their fixed real scale, state, and variance normalization coincide with VC8. No power envelope, regular variation, or positive limiting Binder value is assumed.

The weighted-radial input has SHA256 `ef2528c6064d131c5ff2ad042df9f87672e953335beac4748f9433f908a20636`, and the native-path capacity input has SHA256 `98bc30e068c2dd2ea0a84f1e748df07b7adebf1a7d8360ee392cdc0278b9a6a3`. The scalar surplus comparison used below is `work/even-taylor-surplus-radial-flow.md`, ES24, SHA256 `cefcb17213ebd8083e97e9e5b95faa2f900c25fbb083cbbd4021d4314481c1b9`.

Divide VC8 by z⁴B_N and use VC11. Uniformly for 0<z≤Z and all sufficiently large real N,

\[
\boxed{
\frac{\|\mathfrak c^i-J\zeta^i\|_{1+q_N}}{z^4B_N}
\le\frac{C}{NB_N}
=\frac{C N^{-1/4}\log(2+N)}{L_B(N)}
\le C N^{-1/4}\log(2+N).
}
\tag{VC12}
\]

The onset is independent of z because B_N depends only on the normalized zero-field Gaussian smear. In fact the bound is little-o of N^{-1/4}log(2+N), since L_B(N)→∞. The last displayed majorant is integrable against dN/N: after t=log N it is bounded by C(1+t)e^{-t/4}. Thus the normalized remainder has an unconditional finite logarithmic-scale integral, uniformly for 0<z≤Z.

For the actual even surplus mass, ES24 gives the uniform same-scale bound

\[
\frac{z^4B_N}{6(1+z^2/2)}
\le\mathscr D_N(z)\le\frac{z^4B_N}{6}.
\]

To check its coefficient and applicability, the retained scalar product has nonnegative masses p_j with \(\sum_jp_j\le1\), so \(B_N=3\sum_jp_j^2\) and \(\mathscr D_N(z)=(z^4/2)\sum_jp_j^2/(1+p_jz^2/2)\). Each p_j≤1, which proves both inequalities. This representation already applies to the fixed complete Gaussian source by its retained ℓ¹ passage; it is not an asymptotic small-z comparison. Consequently, uniformly on the same positive z interval,

\[
\boxed{
\frac{\|\mathfrak c^i-J\zeta^i\|_{1+q_N}}{\mathscr D_N(z)}
\le\frac{C_Z}{NB_N}
\le C_Z N^{-1/4}\log(2+N),
\qquad
\int_{N_0}^{\infty}
\sup_{0<z\le Z}
\frac{\|\mathfrak c^i-J\zeta^i\|_{1+q_N}}{\mathscr D_N(z)}\frac{dN}{N}<\infty.
}
\tag{VC13}
\]

VC12–VC13 concern only the difference of the two responses. They give no relative decay or integrability for \(\mathfrak c^i\) or \(J\zeta^i\) individually. None of VC1–VC13 identifies either local response with \(\nu_{N,z}(q_N-k_N)\), establishes that signed scale primitive, or settles the independent fixed pure-power variance primitive.
