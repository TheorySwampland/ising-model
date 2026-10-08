# Infinite sparse shape changes observed on a physical slab

Research date: 2026-10-08. The normalized finite-source interpolation in [unit-shift-localization.md](unit-shift-localization.md) also controls infinitely many unit-strength changes at sufficiently sparse longitudinal positions. A separate Cauchy estimate proves absolute continuity on the complete physical slab. No infinite product insertion or infinite-boundary Markov identity is assumed.

The later [boundary-score theorem](slab-boundary-score-entropy.md) uses a different weighted absolute-summability condition to prove bounded mutual slab densities, both entropy directions, and uniform convergence of the observed log densities for arbitrary signed admissible backgrounds. Neither sufficient condition is asserted to imply the other.

For reflected plane profiles, the [symmetric sparse likelihood theorem](symmetric-sparse-plane-likelihood.md) proves both likelihood directions and every fixed finite Rényi order under its stronger spacing condition, including infinitely many full-strength rung changes. It also transports every fixed susceptibility moment between those fixed sparse-profile laws. The later [polynomial sparse transport theorem](polynomial-sparse-plane-transport.md) gives mutual complete-plane absolute continuity and probability transport at its stated near-linear spacing; polynomial heights \(a_j=D\lceil j^s\rceil\) give both relative entropies \(O(D^{-2})\) for \(s>3/2\) and actual susceptibility moment transport of each fixed order \(r\ge1\) for \(s>r+1\), without a likelihood power-moment bound. These weaker-spacing conclusions do not extend the earlier Rényi claim to the new profiles. The fixed-strength homogeneous row endpoint remains open.

## Statement

Use the canonical straight critical twist state \(\mu_0\), its rung energies \(\alpha_{q_j}\), and an integer slab half-width \(h\ge0\). Let

\[
\mathscr S_h=\sigma\{\omega_{x,y,z}:|z|\le h\},
\qquad P_0=\mu_0|_{\mathscr S_h}.
\]

For each side choose a sequence \(0\le w_j^\pm\le1\), \(j\ge1\). Change the rung at height \(h+j\), respectively \(-h-j\), from \(-\beta_c\) to \(-\beta_c+2\beta_c w_j^\pm\). These are deterministic couplings of magnitude at most \(\beta_c\); write \(P_{\mathbf w}\) for the complete slab marginal of their unique canonical Gibbs state. Entries equal to one are literal finite-strength rung flips.

Define the positive quadratic form

\[
\mathcal H(w,v)=\sum_{i,j\ge1}\frac{w_i v_j}{(i+j)^2},
\qquad
c_0=8\beta_c^2K_{\rm IR}^2,
\qquad A_\pm=c_0\mathcal H(w^\pm,w^\pm).
\tag{1}
\]

Assume \(A_+,A_-<\infty\). Then

\[
\boxed{\quad
P_{\mathbf w}\ll P_0,\qquad
\operatorname{TV}(P_{\mathbf w},P_0)
\le\sqrt{e^{A_+}+e^{A_-}-2},
\qquad
1-\mathcal A(P_{\mathbf w},P_0)
\le\frac{e^{A_+}+e^{A_-}-2}{2}.
\quad}
\tag{2}
\]

As usual the trivial bounds one may be imposed on the last two quantities. The absolute-continuity assertion applies even when the number of flipped rungs is infinite.

If only one side is changed, the density belongs to \(L^2(P_0)\), and

\[
\boxed{\quad
\chi^2(P_{\mathbf w}\mid P_0)\le e^{A_+}-1,
\qquad
D(P_{\mathbf w}\Vert P_0)\le A_+,
\qquad
\operatorname{TV}(P_{\mathbf w},P_0)\le\tfrac12\sqrt{e^{A_+}-1}.
\quad}
\tag{3}
\]

The analogous assertion holds for the negative side. No reverse entropy or two-sided entropy bound for an infinite profile is asserted.

## Finite reflected profile comparison

First work on a symmetric finite transverse strip, with its infinite longitudinal physical slice chain. Centering of finite source exponents is unnecessary below, because every source is normalized by its own mean. For a finite positive-side profile \(w\), put

\[
F_w=\exp\left(2\beta_c\sum_{j\ge1}w_j\alpha_{q_{h+j}}\right),
\qquad m_w=\mu_0(F_w)>0,
\]

using the strip state at this stage. Reflection \(\vartheta_h\) is through the boundary slice \(z=h\). For finite profiles \(w,v\), define

\[
\Gamma(w,v)=
\log\frac{\mu_0(F_w(F_v\circ\vartheta_h))}{m_wm_v}.
\tag{4}
\]

The mean of the reflected source is \(m_v\). Allocation association gives \(\Gamma(w,v)\ge0\). Interpolate the two sources over independent parameters in \([0,1]\). They have disjoint supports, and every intermediate coupling remains in the critical dominated range. The [general signed energy product theorem](signed-energy-product.md), with the full critical reference, bounds the covariance of two rung energies by \(2K_{\rm IR}^2/(i+j)^2\). Multiplying by the source coefficient \((2\beta_c)^2\) gives

\[
0\le\Gamma(w,v)\le c_0\mathcal H(w,v).
\tag{5}
\]

Every cross-endpoint distance between a rung at positive offset \(i\) and the reflection of one at positive offset \(j\) is at least \(i+j\). This proves the constant in (5), uniformly in the intervening signed coupling field.

The same integration with one profile varied yields, whenever \(0\le v\le v'\le1\) coordinatewise,

\[
|\Gamma(w,v')-\Gamma(w,v)|
\le c_0\mathcal H(w,v'-v).
\tag{6}
\]

Indeed the derivative in the second profile is the difference of its source expectations with and without the first profile. Integrating the first profile expresses that difference as an energy covariance. This is an identity before applying the comparison; no monotonicity of a tilted covariance is required. Reflection gives the corresponding bound in the first argument.

All these bounds are uniform in the transverse strip width. They also hold with the negative side reflected through \(z=-h\).

## Cauchy estimate for one boundary density

Let \(w^{(n)}\) increase by finite truncation to \(w\), and write \(F_n,m_n\) for its finite source and mean. On the finite strip, the normalized density of its complete slab marginal is

\[
U_n=\frac{\mu_0(F_n\mid S_h)}{m_n},
\qquad \mu_0(U_n)=1.
\tag{7}
\]

Conditional independence across a physical slice and reflection symmetry give, for any two finite truncations,

\[
\mu_0(U_nU_m)=e^{\Gamma(w^{(n)},w^{(m)})}.
\tag{8}
\]

In particular \(\|U_n\|_2\le e^{A/2}\), where \(A=c_0\mathcal H(w,w)\). Set

\[
T_m=c_0\mathcal H(w,w-w^{(m)}).
\tag{9}
\]

Absolute convergence of the positive double series implies \(T_m\to0\). For \(n\ge m\), equations (5)–(6) and the mean-value bound for the exponential give

\[
\begin{aligned}
\|U_n-U_m\|_2^2
&=e^{\Gamma(w^{(n)},w^{(n)})}
 +e^{\Gamma(w^{(m)},w^{(m)})}
 -2e^{\Gamma(w^{(n)},w^{(m)})}\\
&\le2e^A T_m.
\end{aligned}
\tag{10}
\]

Every expression in the first line concerns finite sources.

The useful inequality in (10) passes to the complete physical slab in the canonical three-dimensional state without asserting (7) or (8) there. First project the strip densities onto any fixed finite observed spin set inside the slab. Conditional expectation contracts \(L^2\), so the projected difference obeys (10). Its norm is a finite sum of ratios of local spin probabilities; these probabilities converge as the transverse strip is exhausted, and every denominator is positive by finite energy. Finally exhaust the slab by finite observed sets and apply the \(L^2\) conditional-expectation martingale theorem.

Thus, in the actual state, the finite-source slab densities

\[
R_n^+=\frac{\mu_0(F_n\mid\mathscr S_h)}{\mu_0(F_n)}
\]

are Cauchy in \(L^2(P_0)\), with the bound (10). Their nonnegative limit has mean one. Local convergence under locally stabilizing dominated couplings identifies its measure with the canonical one-sided perturbed slab law. This proves absolute continuity and the \(\chi^2\) assertion in (3). Jensen's inequality under this new law gives

\[
D(P_{\mathbf w}\Vert P_0)
\le\log\int\left(\frac{dP_{\mathbf w}}{dP_0}\right)^2dP_0
\le A_+.
\tag{11}
\]

The last bound in (3) is Cauchy–Schwarz applied to the mean-zero density difference.

## Two boundaries and the limiting density

For two finite truncations on a strip, let \(U_n,V_n\) be their respective normalized boundary densities. The Markov property gives the complete slab density

\[
R_n=\frac{U_nV_n}{Z_n},\qquad
Z_n=\mu_0(U_nV_n)\ge1.
\tag{12}
\]

The last inequality is allocation association of the original two exterior sources. It does not require association of the conditional boundary functions.

Let \(T_m^\pm\) be (9) on the respective sides. Cauchy–Schwarz and (10) imply

\[
\begin{aligned}
\|U_nV_n-U_mV_m\|_1
&\le\|U_n-U_m\|_2\|V_n\|_2
 +\|U_m\|_2\|V_n-V_m\|_2\\
&\le\sqrt2\,e^{(A_++A_-)/2}
 \left(\sqrt{T_m^+}+\sqrt{T_m^-}\right).
\end{aligned}
\tag{13}
\]

Normalization of two positive integrable functions of means at least one gives half their normalized \(L^1\) distance at most their unnormalized \(L^1\) distance. Therefore

\[
\operatorname{TV}(P_n,P_m)
\le\sqrt2\,e^{(A_++A_-)/2}
 \left(\sqrt{T_m^+}+\sqrt{T_m^-}\right).
\tag{14}
\]

Pass this bound first to each finite observed set as the strip width grows, then to the full slab. The resulting actual finite-source slab laws are Cauchy in total variation. Each has a density relative to \(P_0\), so their densities converge in \(L^1(P_0)\). The canonical local limit under the stated infinite coupling field identifies the limiting measure with \(P_{\mathbf w}\). This proves the two-sided absolute continuity in (2). Equation (12) has been used only on finite-width strips.

For completeness, the already proved two-boundary estimate gives, in each finite truncation,

\[
\operatorname{TV}(P_n,P_0)\le\sqrt{a_n+b_n},
\qquad
1-\mathcal A(P_n,P_0)\le(a_n+b_n)/2,
\]

where \(a_n=\operatorname{Var}U_n\le e^{A_+}-1\) and \(b_n=\operatorname{Var}V_n\le e^{A_-}-1\). Total variation convergence also gives affinity convergence, since the square roots of convergent likelihoods converge in \(L^2\). This proves the quantitative part of (2).

## Unit-strength example and tail

A simple sufficient condition for (1) is

\[
\sum_{j\ge1}\frac{w_j^\pm}{j}<\infty,
\qquad
\mathcal H(w,w)\le\frac14
\left(\sum_{j\ge1}\frac{w_j}{j}\right)^2.
\tag{15}
\]

It follows term by term from \((i+j)^2\ge4ij\). For disjoint blocks of lengths \(L_k\), whose nearest offsets are \(D_k\), it suffices that \(\sum_k L_k/D_k<\infty\).

For an explicit unit-strength mask take the rung offsets \(D2^k\), \(k\ge0\), with integer \(D\ge1\), on either or both sides. The diagonal and off-diagonal sums satisfy

\[
\mathcal H(w,w)
\le\frac1{D^2}\left[\frac14\sum_{k\ge0}\frac1{4^k}
 +2\sum_{k\ge1}\frac{k}{4^k}\right]
=\frac{11}{9D^2}.
\tag{16}
\]

Consequently \(A_\pm\le(88/9)\beta_c^2K_{\rm IR}^2/D^2\). There are infinitely many full rung flips. Nevertheless their complete slab law has total variation \(O(D^{-1})\) and affinity deficit \(O(D^{-2})\), uniformly in \(h\); for a one-sided mask, forward entropy is \(O(D^{-2})\). The actual infinite coupling pattern changes as \(D\) grows, and no infinite partition-function ratio is used.

More generally, for any fixed profile satisfying (1), its tails have \(\mathcal H(w^{>n},w^{>n})\to0\). Equations (2)–(3) show that moving to these remote tail deformations makes their slab laws converge back to \(P_0\) in total variation, and in forward entropy for one side.

This is a sparse deformation theorem. It does not cover a full half-line of flipped rungs, for which (1) diverges, or the entire translated straight line. It also gives no bulk conformal or non-Gaussian scaling limit.

## An exact density criterion

The quadratic form in (1) admits a sharper criterion than the sufficient weighted sum in (15). Set

\[
I_n=\{j:2^n\le j<2^{n+1}\},
\qquad d_n=2^{-n}\sum_{j\in I_n}w_j,\qquad n\ge0.
\]

For \(i\in I_n,j\in I_m\), one has
\(2^{\max(n,m)}\le i+j<2^{\max(n,m)+2}\). Keeping just diagonal shell pairs for the lower bound, and using all pairs for the upper bound, gives

\[
\boxed{\quad
\frac1{16}\sum_{n\ge0}d_n^2
\le\mathcal H(w,w)
\le\sum_{n,m\ge0}2^{-|n-m|}d_nd_m
\le3\sum_{n\ge0}d_n^2.
\quad}
\tag{17}
\]

The last step follows by \(2d_nd_m\le d_n^2+d_m^2\) and the row-sum bound \(1+2\sum_{r\ge1}2^{-r}=3\). Truncation and monotone convergence justify the infinite sums. Thus square summability of the average profile mass in dyadic shells is equivalent to the hypothesis of the theorem.

For a unit mask at increasing integer offsets \(a_1<a_2<\cdots\), a direct version is

\[
\boxed{\quad
\frac14\sum_{k\ge1}\frac{2k-1}{a_k^2}
\le\mathcal H(w,w)
\le\sum_{k\ge1}\frac{2k-1}{a_k^2}.
\quad}
\tag{18}
\]

There are \(2k-1\) ordered pairs whose larger index is \(k\); their denominator lies between \(a_k^2\) and \(4a_k^2\). This proves (18) without a spacing regularity assumption.

For example take, with fixed \(p>1/2\) and integer \(D\ge1\),

\[
a_k=D\left\lceil k(1+\log k)^p\right\rceil,\qquad k\ge1.
\tag{19}
\]

These offsets increase strictly, and (18) gives \(\mathcal H(w,w)\le C_pD^{-2}\), because \(\sum_{k\ge1}[k(1+\log k)^{2p}]^{-1}<\infty\). Consequently the same total-variation, affinity, and one-sided entropy rates as the dyadic example hold for this much denser infinite unit mask. The condition \(p>1/2\) is exactly the threshold for finiteness of (1) within this example, by the other inequality in (18). This is a threshold for the sufficient quadratic-form method; divergence of that form does not prove singularity of the actual slab law.

## Review

An independent [written review](../msg/sparse-shape-localization-review.md) passed the Cauchy estimates, finite-width order, canonical-law identification, and absolute continuity. An additional review passed the replacement by the signed energy product theorem, its inverse-square constant, and all sharper criteria and examples (15)–(19). No mathematical experiment or infinite product construction is used.
