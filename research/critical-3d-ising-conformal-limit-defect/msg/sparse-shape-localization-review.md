# Independent review of sparse shape localization

Research date: 2026-10-08. **Verdict: PASS.** The initial review checked the inverse-distance version of [sparse-shape-localization.md](../work/sparse-shape-localization.md). This updated review additionally checks the final inverse-square kernel, \(c_0=8\beta_c^2K_{\rm IR}^2\), and the sharper density criteria in (15)–(19), using the fully reviewed [signed energy product theorem](../work/signed-energy-product.md). The unchanged Cauchy and limit arguments retain their original approval. Every current displayed bound, the infinite-profile law identification, and the complete physical-slab observation are supported by the written argument. No mathematical correction is required.

## Finite-source increment

The two reflected source supports are disjoint because their offsets are positive. Each derivative of a source parameter has coefficient \(2\beta_c w_i\). The signed energy product theorem bounds each rung-energy covariance by two crossing propagator products. Every factor has endpoint separation at least \(i+j\), so the mixed derivative is bounded by

\[
(2\beta_c)^2\frac{2K_{\rm IR}^2w_i v_j}{(i+j)^2}
=\frac{c_0w_i v_j}{(i+j)^2}.
\]

The interpolated rung couplings remain in \([-\beta_c,\beta_c]\). Reflection preserves the original stationary strip and its source means, while allocation association makes the connected ratio nonnegative. These facts verify (4)–(5).

For (6), fix \(v(r)=v+r(v'-v)\). Differentiating \(\Gamma(w,v(r))\) produces the difference of the increment-source expectation with and without the first profile \(w\). Interpolate that first profile separately. The resulting mixed derivative is an actual energy covariance in a dominated coupling field, so integrating the absolute comparison gives exactly \(c_0\mathcal H(w,v'-v)\). The statement does not assume that the covariance, or \(\Gamma\) itself, is monotone along this variation. Reflection interchanges the two arguments.

The reference is the full positive critical graph. Finite reference propagators are bounded by \(G_c\), so the product estimate is uniform throughout the signed, softened coupling interpolation. The finite-width bounds follow by removing free longitudinal ends. They do not compare to signed-model propagators or a decoupled halfgraph, and they do not require a comparison with prescribed physical spin boundary values.

## One-boundary Cauchy argument

The finite-strip identity

\[
\mathbb E(U_nU_m)=e^{\Gamma(w^{(n)},w^{(m)})}
\]

is correct: conditional independence of the two half-lines given their shared physical slice identifies the cross expectation, and reflection identifies the second conditional factor. It applies to two different truncations.

For \(n\ge m\), both differences

\[
\left|\Gamma(w^{(n)},w^{(n)})
-\Gamma(w^{(n)},w^{(m)})\right|,
\qquad
\left|\Gamma(w^{(m)},w^{(m)})
-\Gamma(w^{(n)},w^{(m)})\right|
\]

are at most \(T_m\). The second uses the first-argument version of (6) and symmetry of \(\mathcal H\). Every \(\Gamma\) lies in \([0,A]\); hence each corresponding exponential difference has absolute value at most \(e^A T_m\). Their sum gives the stated constant \(2e^A T_m\) in (10), even without a sign for either difference.

The tail \(T_m\) tends to zero by convergence of the positive double series defining \(\mathcal H(w,w)\). The argument evaluates only finite-source expectations; the infinite profile appears in a deterministic bound.

The limit order is valid. At fixed truncations and finite observed spin set, the projected densities have \(L^2\) norms expressed by finitely many local probabilities and finite positive normalizers. Local convergence passes these expressions through the width limit; finite energy makes the observed-configuration denominators positive. Exhausting the slab then uses conditional-expectation convergence for the bounded finite-source density differences. This proves the actual full-slab \(L^2\) Cauchy estimate without an infinite-boundary Markov identity.

The limiting density is nonnegative, has mean one, and has squared norm at most \(e^A\). Thus its chi-squared divergence is at most \(e^A-1\). Jensen under the new law proves the forward entropy bound \(A\); Cauchy–Schwarz proves the total variation factor \(1/2\) in (3).

## Two-boundary Cauchy argument

On each finite strip the complete slab density is \(U_nV_n/Z_n\). Association is invoked for the original exterior source weights to obtain \(Z_n\ge1\); no monotonicity of the physical boundary functions \(U_n,V_n\) is needed.

The two terms in the product difference have the bounds

\[
\|U_n-U_m\|_2\|V_n\|_2
\le\sqrt2\,e^{(A_++A_-)/2}\sqrt{T_m^+},
\]

and the corresponding expression with the signs exchanged. This checks (13).

For nonnegative \(f,g\) with means \(a,b\ge1\),

\[
\frac12\left\|\frac fa-\frac gb\right\|_1
\le\frac{\|f-g\|_1}{a}\le\|f-g\|_1,
\]

because \(|a-b|\le\|f-g\|_1\). This verifies the normalization factor in (14). Its right side tends to zero uniformly in strip width.

Passing first to each finite observed set and then to the complete slab is legitimate for total variation. The resulting actual finite-source densities are Cauchy in \(L^1(P_0)\), so their limiting law is absolutely continuous with respect to \(P_0\). This proves more than weak convergence of the perturbed slab laws.

The finite-truncation total variation and affinity bounds pass to this limit. Specifically, \(L^1\) convergence of densities implies \(L^2\) convergence of their square roots, which gives affinity convergence. The constants in (2) therefore remain valid.

## Identification and example

Truncating the given coupling field changes only finitely many rungs at each stage, and the couplings stabilize on every fixed finite region. Any subsequential local limit satisfies the limiting finite-range Gibbs specification. The established uniqueness theorem for all deterministic zero-field fields with \(|\kappa_e|\le\beta_c\) identifies that limit with the stated canonical infinite-profile Gibbs state. The total variation slab limit consequently has the required physical interpretation. No infinite partition ratio or infinite exponential insertion is defined.

The sufficient condition (15) has the correct factor \(1/4\), from \((i+j)^2\ge4ij\). The block condition follows by bounding \(1/j\) by the inverse of that block's nearest offset.

For the mask at \(D2^k\), the diagonal contribution is
\(D^{-2}\sum_{k\ge0}4^{-k}/4=1/(3D^2)\).
For the off-diagonal sum, each larger index \(k\) has \(k\) smaller partners; the ordered-pair contribution is at most

\[
\frac2{D^2}\sum_{k\ge1}\frac{k}{4^k}
=\frac8{9D^2}.
\]

Thus \(\mathcal H(w,w)\le11/(9D^2)\), and \(A_\pm\le(88/9)\beta_c^2K_{\rm IR}^2/D^2\), as stated. The complete-slab total variation is \(O(D^{-1})\), affinity deficit is \(O(D^{-2})\), and one-sided forward entropy is \(O(D^{-2})\), uniformly in the slab width. The tail-profile assertion uses only that the positive quadratic-form tail tends to zero.

## Density criterion

Equation (17) has the stated constants. Write \(W_n=\sum_{j\in I_n}w_j=2^nd_n\). On \(I_n\times I_m\), the upper kernel bound is \(2^{-2\max(n,m)}\), so the shell contribution is at most \(2^{-|n-m|}d_nd_m\). On \(I_n\times I_n\), one has \(i+j<2^{n+2}\), giving a contribution at least \(d_n^2/16\). Finally,
\(\sum_{m\ge0}2^{-|n-m|}\le3\);
the inequality \(2d_nd_m\le d_n^2+d_m^2\) proves the upper bound \(3\sum_nd_n^2\). Positive truncation and monotone convergence justify all infinite sums. This establishes an equivalence, not just a sufficient estimate.

For (18), exactly \(2k-1\) ordered pairs of occupied offsets have larger index \(k\). Their sums lie between \(a_k\) and \(2a_k\), so their squared denominators lie between \(a_k^2\) and \(4a_k^2\). The factors \(1/4\) and one are therefore correct without any regularity of the spacing.

For (19), \(x(1+\log x)^p\) has derivative greater than one for \(x\ge1\), \(p>1/2\), so its ceilings at successive integers increase strictly. Since
\[
k(1+\log k)^p
\le\left\lceil k(1+\log k)^p\right\rceil
\le2k(1+\log k)^p,
\]
equation (18) compares the quadratic form, up to fixed constants, with
\[
D^{-2}\sum_{k\ge1}\frac1{k(1+\log k)^{2p}}.
\]
This sum is finite exactly when \(p>1/2\). The lower comparison also establishes divergence at and below this threshold within the nonnegative-\(p\) family. The \(D^{-2}\) bound and all claimed mask rates follow. The note correctly treats this as a threshold for its quadratic-form method, without inferring singularity when the form diverges.

The note correctly asserts one-way absolute continuity. It does not infer mutual absolute continuity, reverse entropy, or two-sided entropy for an infinite source, and it excludes a full half-line or the entire translated straight defect.

This review was written and then updated for the new comparison and examples. No additional agent, mathematical experiment, navigation change, or commit was used.
