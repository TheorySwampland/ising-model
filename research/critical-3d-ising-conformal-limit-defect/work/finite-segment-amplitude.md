# Finite amplitude on a growing segment

Research date: 2026-10-08. This note upgrades the logarithmic Fisher estimate of [physical-slice-response.md](physical-slice-response.md) to a controlled finite-amplitude bound on the **complete physical spin slice**. The allowed coupling change is of order \(N^{-1/2}\) on a segment of length \(2N+1\). The estimate retains the spin orientations and bounds both directions of relative entropy, as well as affinity; it does not use an allocation affinity as a lower bound for a physical affinity.

The proof has two steps. Allocation association places a centered energy sum below a vector sum in convex order, transferring the existing all-order moments. An explicit conditional exponential-tilt estimate then controls the remainder beyond the slice's linear score. No Taylor remainder with an unspecified dependence on \(N\) is used in the final bound.

The later [physical-slice decoupling theorem](segment-slice-decoupling.md) improves the nonzero limiting remainder here to convergence in total variation and both entropies. Its [determinant extension](segment-moderate-amplitude.md) reaches a specified amplitude interval of order \(\sqrt{\log N/N}\). The convex-order bounds below remain inputs to those proofs.

## Convex order for the energy source

Use the allocation variables \(\alpha=2I-1\), the adjacent rows \(p_k,q_k\), and

\[
V_y(k)=\frac v2(\alpha_{p_k}+\alpha_{q_k}),
\qquad v=\frac{\sinh(2\beta_c)}q,
\]

in the canonical straight state. For a finite nonnegative sequence \(w\), set

\[
X_q(w)=\sum_kw_k[\alpha_{q_k}-\mathbb E\alpha_{q_k}],
\qquad
X_p(w)=\sum_kw_k[\alpha_{p_k}-\mathbb E\alpha_{p_k}].
\]

Both are increasing functions of the allocation and have mean zero. The exact vector symmetry gives

\[
X_q(w)+X_p(w)=\frac2v\sum_kw_kV_y(k).
\tag{1}
\]

For every convex function \(\varphi\) for which the expectations are finite,

\[
\boxed{\quad
\mathbb E\varphi(X_q(w))
\le\mathbb E\varphi\!\left(\frac2v\sum_kw_kV_y(k)\right).
\quad}
\tag{2}
\]

For differentiable \(\varphi\), differentiate
\(F(s)=\mathbb E\varphi(X_q+sX_p)\), \(s\in[0,1]\). Since \(\mathbb E X_p=0\),

\[
F'(s)=\operatorname{Cov}\big(X_p,\varphi'(X_q+sX_p)\big)\ge0.
\]

The two functions are increasing: \(w\ge0\), \(s\ge0\), and \(\varphi'\) is increasing. Allocation association proves the inequality. Approximation on the bounded range of the finite sums gives the general convex case. In particular \(\varphi(x)=e^{tx}\) works for either sign of \(t\); its derivative is increasing even when \(t<0\).

Write

\[
b_E=8K_{\rm IR}\sqrt{\pi^2/3-1}.
\tag{3}
\]

The vector moment theorem in [line-moment-bound.md](line-moment-bound.md), with scale \(B_*=4vK_{\rm IR}\sqrt{\pi^2/3-1}\), and (2) imply

\[
\mathbb E X_q(w)^{2k}
\le[(2k-1)!!]^2b_E^{2k}\|w\|_2^{2k},
\tag{4}
\]

\[
\mathbb E e^{tX_q(w)}
\le(1-t^2b_E^2\|w\|_2^2)^{-1/2},
\qquad |t|b_E\|w\|_2<1.
\tag{5}
\]

The comparison vector is symmetric, which identifies its Laplace transform with its \(\cosh\) transform. The energy sum itself need not be symmetric; no vanishing odd energy moment is asserted. Nonnegative \(\ell^2\) weights can be treated by nested finite truncations: their differences still have nonnegative weights, so (4) gives convergence in every finite \(L^p\), and Fatou passes the Laplace estimate.

## Physical segment and scale

Put \(\beta=\beta_c\), \(m_N=2N+1\), and center the geometric segment score:

\[
B_N=2\beta\sum_{k=-N}^N
[\alpha_{q_k}-\mathbb E\alpha_{q_k}],
\qquad
L_N=2\beta b_E\sqrt{m_N}.
\tag{6}
\]

Thus

\[
L_N=16\beta K_{\rm IR}\sqrt{\pi^2/3-1}\sqrt{2N+1},
\qquad
\mathbb E B_N^{2k}\le[(2k-1)!!]^2L_N^{2k}.
\tag{7}
\]

Centering does not change the normalized tilted law

\[
d\mu_{\theta,N}
=\frac{e^{\theta B_N}}{M_N(\theta)}\,d\mu_0,
\qquad M_N(\theta)=\mathbb E e^{\theta B_N}.
\tag{8}
\]

For \(0\le\theta\le1\), this changes the relevant segment rungs from \(-\beta\) to \(-\beta+2\beta\theta\). Let \(P_{\theta,N}\) be its marginal on the entire physical plane \(z=0\), and write \(P_0\) for the original plane law, which is independent of \(N\). With \(\mathscr P\) the complete physical plane sigma-algebra, define

\[
\ell_N=\mathbb E[B_N\mid\mathscr P],\qquad
I_N=\mathbb E\ell_N^2.
\]

The already proved actual-plane bound is

\[
I_N\le\overline I_N
=4\beta^2\left[
1+\frac{8\pi^2}{3}K_{\rm IR}^2
+16K_{\rm IR}^2\log(2N)\right],\qquad N\ge1.
\tag{9}
\]

Its proof first fixes \(N\) and a finite observed set, passes from finite square strips, then exhausts the observed plane by an \(L^2\) martingale. This note uses the bound (9), not an unproved infinite-plane Markov identity.

## Finite-amplitude theorem

For \(a=|\theta|L_N\le1/4\), put \(u=|\theta|\sqrt{I_N}\). Then

\[
\boxed{\quad
\sqrt{\chi^2(P_{\theta,N}\mid P_0)}\le u+2a^2,
\qquad
\chi^2(P_{\theta,N}\mid P_0)\le2\theta^2I_N+8\theta^4L_N^4.
\quad}
\tag{10}
\]

Here \(\chi^2(P\mid Q)=\int(dP/dQ-1)^2dQ\). In particular,

\[
\boxed{\quad
\operatorname{Ent}(P_{\theta,N}\mid P_0)
\le\log\!\left[1+(u+2a^2)^2\right],
\quad}
\tag{11}
\]

\[
\boxed{\quad
\operatorname{Ent}(P_0\mid P_{\theta,N})
\le4\theta^2I_N+7\theta^4L_N^4,
\quad}
\tag{12}
\]

\[
\boxed{\quad
\mathcal A(P_{\theta,N},P_0)
\ge[1+(u+2a^2)^2]^{-1/2},
\qquad
\|P_{\theta,N}-P_0\|_{\rm TV}\le\tfrac12(u+2a^2).
\quad}
\tag{13}
\]

Thus the symmetric relative entropy is at most

\[
J(P_{\theta,N},P_0)
\le6\theta^2I_N+15\theta^4L_N^4.
\tag{14}
\]

Every measure in (10)–(14) is a full physical-spin slice law. These are finite-amplitude inequalities with explicit dependence on segment length.

## Remainder estimate

Let \(B=B_N\), \(L=L_N\), and

\[
T_\theta=e^{\theta B}-1-\theta B.
\]

The elementary moment bound alone already gives, for \(a=|\theta|L<1/2\),

\[
\|T_\theta\|_2
\le\sum_{k\ge2}\frac{(2k-1)!!}{k!}a^k
=(1-2a)^{-1/2}-1-a.
\tag{15}
\]

This is a convergent \(L^2\) exponential series. For the simpler constant in (10), use the full convex-order statement (2). The function
\(x\mapsto(e^{\theta x}-1-\theta x)^2\) is convex: its inner remainder is nonnegative and convex, and the square is increasing and convex on nonnegative numbers. Hence its expectation for \(B\) is bounded by that for the corresponding symmetric vector sum with the same moment scale \(L\).

The even coefficient of degree \(2k\), \(k\ge2\), of that squared remainder is

\[
\frac{4^k-2-4k}{(2k)!}>0.
\]

Using the vector moment bound gives a leading term \((9/4)a^4\). For \(k\ge3\), its coefficient after applying the moment bound is at most \(\binom{2k}{k}\le20\,4^{k-3}\). Therefore, when \(a\le1/4\),

\[
\mathbb E T_\theta^2
\le\frac94a^4+\frac{20a^6}{1-4a^2}
\le\frac{47}{12}a^4\le4a^4,
\qquad
\|T_\theta\|_2\le2a^2.
\tag{16}
\]

The estimate includes the nonsymmetric energy law, because convex order is applied before using the symmetric vector expansion.

The physical plane density is exactly

\[
R_\theta=\frac{dP_{\theta,N}}{dP_0}
=\frac{\mathbb E[e^{\theta B}\mid\mathscr P]}{M_N(\theta)}.
\]

Since \(\mathbb E B=0\), Jensen gives \(M_N(\theta)\ge1\), and

\[
R_\theta-1
=\frac{\theta\ell_N+
\mathbb E[T_\theta\mid\mathscr P]-\mathbb E T_\theta}
{M_N(\theta)}.
\tag{17}
\]

Conditional expectation and centering contract the relevant \(L^2\) norm, so (16) proves the first inequality of (10). The second follows from \((u+2a^2)^2\le2u^2+8a^4\).

## Entropy in both directions

The forward bound follows from Jensen under \(P_{\theta,N}\):

\[
\operatorname{Ent}(P_{\theta,N}\mid P_0)
\le\log\mathbb E_{P_0}R_\theta^2
=\log(1+\chi^2).
\]

The reverse direction requires more than the \(\chi^2\) bound. Conditional Jensen in (17)'s exact density gives

\[
R_\theta\ge\frac{e^{\theta\ell_N}}{M_N(\theta)},
\qquad
(-\log R_\theta)_+\le|\theta\ell_N|+\log M_N(\theta).
\tag{18}
\]

From (5),

\[
0\le\log M_N(\theta)
\le-\tfrac12\log(1-a^2)\le a^2,
\qquad a\le1/4.
\]

For \(r>0\), put \(F(r)=-\log r+r-1\). If \(r\ge1\), then \(F(r)\le(r-1)^2/2\). If \(r<1\), then \(F(r)\le(1-r)(-\log r)\). Since \(\mathbb E R_\theta=1\), Cauchy–Schwarz and (18) imply

\[
\operatorname{Ent}(P_0\mid P_{\theta,N})
\le\tfrac12\chi^2+\sqrt{\chi^2}\,(u+a^2).
\]

Using \(\sqrt{\chi^2}\le u+2a^2\), this is at most
\(\tfrac32u^2+5ua^2+4a^4\le4u^2+7a^4\), proving (12). Combining with (10) gives (14).

Finally, the entropy-affinity Jensen inequality gives
\(\mathcal A\ge\exp[-\operatorname{Ent}(P_{\theta,N}\mid P_0)/2]\); (11) proves the affinity bound. The total variation estimate follows from \(\mathbb E|R_\theta-1|\le\sqrt{\chi^2}\). No inverse inequality under allocation coarse graining is used.

## Growing-segment regime

Choose

\[
\theta_N=t/L_N,\qquad |t|\le1/4,
\qquad
\varepsilon_N=\overline I_N/L_N^2
=O(\log N/N).
\tag{19}
\]

The estimates hold with

\[
\sqrt{\chi^2(P_{\theta_N,N}\mid P_0)}
\le |t|\sqrt{\varepsilon_N}+2t^2.
\tag{20}
\]

Consequently,

\[
\limsup_{N\to\infty}J(P_{\theta_N,N},P_0)\le15t^4,
\qquad
\liminf_{N\to\infty}\mathcal A(P_{\theta_N,N},P_0)
\ge(1+4t^4)^{-1/2}>0.
\tag{21}
\]

The scale is a coupling change of order \(N^{-1/2}\) on a growing segment. For literal softened couplings take \(0\le t\le1/4\); the probability estimates also apply to the opposite finite-tilt sign. The total source is not uniformly small pointwise, yet its effect on the complete observed spin plane has a controlled finite-amplitude bound. An intermediate coupling is not being identified with a fractional geometric translation of the lattice line. For fixed nonzero \(t\), the estimate does not prove convergence of the slice law back to \(P_0\).

For a smaller explicit regime, \(\theta_N=N^{-3/4}\) eventually satisfies the amplitude restriction, and

\[
J(P_{\theta_N,N},P_0)=O(N^{-1}),
\qquad
\|P_{\theta_N,N}-P_0\|_{\rm TV}=O(N^{-1/2}),
\qquad
1-\mathcal A(P_{\theta_N,N},P_0)=O(N^{-1}).
\tag{22}
\]

These bounds use \(I_N=O(\log N)\) and \(L_N^2=O(N)\). They are uniform in the size of the observed transverse plane, not merely for a fixed finite local observable.

The amplitude window in (19) shrinks with \(N\). It does not cover \(\theta=1\) for an arbitrarily long fully shifted segment, and it does not control the overlap of entire translated straight-line Perron states. The later [tilted-plane theorem](tilted-plane-response.md) and [tilted-slab theorem](tilted-slab-response.md) control Fisher information throughout the admissible path and provide finite-amplitude distance bounds; a positive long-segment overlap still does not follow. Likewise, the proved bounds do not settle the second inverse-gap endpoint: the logarithmic Fisher upper bound can still grow without bound.

## Review

An independent reviewer checked the convex-order argument for both signs of the Laplace parameter, the moment scale \(L_N\), the \(L^2\) remainder series, the sharpened convex-remainder estimate, and the conditional-Jensen reverse entropy bound. Its final full reading approved the written constants, both entropy directions, the growing-segment rates, and the complete physical-plane scope; a strict inequality at zero amplitude was changed to a non-strict one. The physical-plane Fisher estimate is the separately reviewed result in [physical-slice-response.md](physical-slice-response.md). No numerical calibration or new continuum assumption is used.
