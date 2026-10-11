# Critical magnetic deformation and its change-of-law cost

Written 2026-10-12. This note studies the exact zero-field ferromagnetic Ising class, including the specified infinite-volume critical free state after fixed-source approximation. The original three-dimensional scaling-limit problem remains open. A critical separable interaction creates a fourth-deficit floor in a changed Hamiltonian, as already proved in the earlier [Lee–Yang tilt note](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/lee-yang-spectrum.md). The result here quantifies the loss when trying to remove that interaction.

For an original variance-one Lee–Yang source law \(P\), let \(D=3-E_PX^4\), \(H=E_Pe^{X^2/2}\), and \(dQ=H^{-1}e^{X^2/2}dP\). The new estimate is

\[
\boxed{
1-\|P-Q\|_{\rm TV}
=\frac{2}{\sqrt\pi}\frac{\sqrt{\log H}}{H}
+O(H^{-1})\qquad(D\downarrow0).
}
\tag{1}
\]

The error constant is universal. In particular, the overlap is of order \(D^{1/4}\sqrt{\log(1/D)}\), and the original and critically tilted laws become asymptotically singular. This holds for the full spin laws as well as their scalar source marginals, since the likelihood ratio depends only on \(X\).

There is also a finite-rank threshold statement. Conditional on an original Gaussian source-vector limit, a strictly subcritical positive finite-rank ferromagnetic quadratic tilt has a Gaussian limit and is mutually contiguous with the original law. At or above its covariance-defined critical threshold, its normalizer diverges and the two laws become asymptotically singular. The native Ising Wick inequality supplies the needed subcritical uniform integrability; a covariance bound for arbitrary signed magnetic fields is not assumed.

## Exact scalar law and inherited input

Let \(S=\sum_xw_x\sigma_x\), where \(w_x\ge0\), \(0<\sum_xw_x<\infty\), in a finite ferromagnetic zero-field Ising law or in the specified infinite-volume free state. Put \(X=S/\sqrt{E S^2}\), and denote the original law by \(P\). The scalar \(X\) is bounded at every fixed source, even when its bound grows with the source scale. Weighted Lee–Yang and the paired canonical product give

\[
M(z):=E_Pe^{zX}
=e^{gz^2/2}\prod_j(1+p_jz^2/2),
\qquad g\ge0,\quad p_j>0,\quad g+\sum_jp_j=1.
\tag{2}
\]

The same proof below applies to any actual symmetric probability law with this product and \(D>0\). It does not treat arbitrary formal zero lists as probability laws. Expanding at zero,

\[
D=3\sum_jp_j^2,\qquad 0<D\le2.
\tag{3}
\]

At a bounded nonconstant source \(D=0\) would force a standard Gaussian law and is impossible. The source approximation is fixed before taking any scale limit: first take free boxes to infinity for a finite source, then truncate an absolutely summable source. Uniform convergence of the corresponding random variables and locally uniform convergence of their moment generating functions preserve (2). This is the same fixed-source passage as in the earlier note.

The earlier [zero-spectrum theorem](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/zero-spectrum.md) proves, with sharp constants in its stated actual Lee–Yang class,

\[
c_-D^{-1/4}\le H\le c_+D^{-1/4},
\qquad
c_-=\frac{\Gamma(1/4)24^{1/4}}{2\sqrt{2\pi}},
\quad c_+=\frac32\,3^{1/4}.
\tag{4}
\]

That result, its product envelope, and the old endpoint fourth-deficit floor are inherited input rather than claims of this note. The canonical product and Curie–Weiss deformation are classical; [Camia–Jiang–Newman, equations (6)–(7), Theorem 2, and Lemma 3](https://arxiv.org/html/2111.05146v2) give the relevant framework. Their Theorem 1 concerns the perturbed law in specified original Gaussian regimes and does not prove the original critical three-dimensional limit.

For reference, write \(H_s=E_Pe^{sX^2/2}\). The elementary consequence \(M(t)\le e^{t^2/2}\), followed by a Gaussian integral, gives

\[
H_s\le(1-s)^{-1/2}\quad(0\le s<1),
\qquad H\ge e^{1/2}.
\tag{5}
\]

The second inequality is Jensen's inequality and will ensure that the threshold below is at least one.

## Quantitative original Gaussian approximation

Put \(q=\sum_jp_j^2=D/3\), \(r=\sqrt q\), and \(T=r^{-1/2}\). For \(|t|\le T\), each \(u_j=p_jt^2/2\le1/2\). The real logarithm of the positive product in (2) at \(z=it\) gives

\[
M(it)=e^{-t^2/2}e^{-R(t)},
\qquad
R(t)=\sum_j[-\log(1-u_j)-u_j].
\tag{6}
\]

Since \(0\le-\log(1-u)-u\le u^2\) for \(0\le u\le1/2\),

\[
0\le R(t)\le Dt^4/12,
\qquad
|M(it)-e^{-t^2/2}|
\le\frac{D t^4}{12}e^{-t^2/2}
\quad(|t|\le T).
\tag{7}
\]

Apply Esseen's smoothing inequality to the standard Gaussian comparison law \(G\): the Kolmogorov distance is bounded by an absolute constant times

\[
\int_{-T}^T\frac{|M(it)-e^{-t^2/2}|}{|t|}\,dt+T^{-1}.
\tag{8}
\]

The integral in (8) is at most \(D/3\), while \(T^{-1}=(D/3)^{1/4}\). Therefore

\[
\boxed{\quad d_{\rm K}(P,G)\le C D^{1/4}.\quad}
\tag{9}
\]

The analytic smoothing statement is classical; [Vershynin's proof, Section 3 and Theorem 3.3](https://arxiv.org/html/2602.06234v1), supplies precisely (8), including an absolute remainder constant. The rate in (9) is used only as a tool and is not claimed to improve quantitative Lee–Yang central-limit theory. It permits atomic Ising laws and does not assert total-variation convergence to a continuous Gaussian.

## Sharp leading overlap at the critical tilt

Use the convention \(\|P-Q\|_{\rm TV}=\sup_A|P(A)-Q(A)|\). The exact overlap identity is

\[
\mathcal O(P,Q):=1-\|P-Q\|_{\rm TV}
=E_P h_H(X),
\qquad h_H(x)=\min\{1,H^{-1}e^{x^2/2}\}.
\tag{10}
\]

The continuous function \(h_H\) decreases from one to \(H^{-1}\), then increases to one. Its total variation is \(2(1-H^{-1})\le2\). Integration by parts against distribution functions, or bounded-variation approximation followed by the same identity, gives

\[
|E_Ph_H-E_Gh_H|\le2d_{\rm K}(P,G)
\le C D^{1/4}\le Cc_+/H,
\tag{11}
\]

where the last direction uses the upper bound on \(H\) in (4).

Set \(R_H=\sqrt{2\log H}\ge1\), and let \(\overline\Phi\) be the standard Gaussian upper tail. Direct integration gives

\[
E_Gh_H(G)
=\frac{\sqrt{2/\pi}\,R_H}{H}+2\overline\Phi(R_H).
\tag{12}
\]

The Gaussian tail bound yields \(2\overline\Phi(R_H)\le\sqrt{2/\pi}/(H R_H)\le C/H\). Equations (11) and (12) prove (1). In particular,

\[
\mathcal O(P,Q)
\sim\frac{2}{\sqrt\pi}\frac{\sqrt{\log H}}{H},
\qquad
\mathcal O(P,Q)=\Theta\!\left(D^{1/4}\sqrt{\log(1/D)}\right)
\quad(D\downarrow0).
\tag{13}
\]

The leading coefficient is universal when expressed in the exact normalizer \(H\); replacing \(H\) by a multiple of \(D^{-1/4}\) need not have a universal coefficient because the inherited bounds allow different zero-spectrum shapes.

The likelihood ratio crosses one at \(|X|=R_H\). Thus \(A_H=\{|X|\le R_H\}\) is an optimal distinguishing event, up to choosing which law is subtracted from the other. Equations (9) and (4) show \(P(A_H^c)=O(H^{-1})\), while (10)–(13) give

\[
Q(A_H)
=\frac{2}{\sqrt\pi}\frac{\sqrt{\log H}}{H}+O(H^{-1}).
\tag{14}
\]

Hence \(P(A_H)\to1\) and \(Q(A_H)\to0\) whenever \(D\to0\). This is a concrete failure of contiguity in both directions, not just a failure of a proposed moment argument. At the full configuration level the same event is a source-magnetization event, and (10) remains exact because \(dQ/dP=h(X)\) before taking the source marginal.

## Entropy, affinity, and an honest transfer criterion

All information quantities in this section are exact for the full spin laws or for the source marginal. Let

\[
K=D_{\rm KL}(P\Vert Q),
\qquad
\mathcal A(P,Q)=\int\sqrt{dP\,dQ}.
\]

The likelihood ratio gives

\[
K=\log H-\frac12,
\qquad
\mathcal A(P,Q)=\frac{H_{1/2}}{\sqrt H},
\qquad
\chi^2(P\Vert Q)+1=H H_{-1}.
\tag{15}
\]

In the last formula \(H_{-1}=E_Pe^{-X^2/2}\). Jensen and (5) imply

\[
e^{1/4}\le H_{1/2}\le\sqrt2,
\qquad e^{-1/2}\le H_{-1}\le1.
\tag{16}
\]

Consequently, as \(D\downarrow0\),

\[
K=\frac14\log(1/D)+O(1),
\qquad \mathcal A(P,Q)=\Theta(D^{1/8}),
\qquad \chi^2(P\Vert Q)+1=\Theta(D^{-1/4}).
\tag{17}
\]

For any family of these actual laws the following statements are equivalent:

* The original fourth deficit has a uniform positive lower bound.
* The critical-tilt reverse entropy \(D_{\rm KL}(P\Vert Q)\) has a uniform finite upper bound.
* The Hellinger affinity has a uniform positive lower bound.
* The total-variation overlap has a uniform positive lower bound.

The first three equivalences follow from (4), (15), and (16). For the fourth, bounded \(H\) gives the pointwise lower bound \(h_H\ge H^{-1}\). Conversely, if the deficits have infimum zero, choose a sequence with \(D\to0\) and use (13).

The entropy version has explicit constants:

\[
c_-^4e^{-4K-2}\le D\le c_+^4e^{-4K-2}.
\tag{18}
\]

For the exact cubic model, one legitimate sufficient estimate is therefore a scale-uniform bound on \(D_{\rm KL}(\mu_{\beta_c}^{\rm f}\Vert\mu_{a,1})\), where

\[
X_a=\frac{\sum_xf(ax)\sigma_x}
{\sqrt{E_{\mu_{\beta_c}^{\rm f}}(\sum_xf(ax)\sigma_x)^2}},
\qquad
\frac{d\mu_{a,1}}{d\mu_{\beta_c}^{\rm f}}
=\frac{e^{X_a^2/2}}{E_{\mu_{\beta_c}^{\rm f}}e^{X_a^2/2}},
\tag{19}
\]

and \(f\ge0\) is one fixed nonzero Schwartz probe. Every sufficiently small real \(a>0\) is included. If the original field limit and its nonzero probe variance and moments were separately constructed, such an entropy bound would witness its non-Gaussianity. Equation (18) also proves that this bound is quantitatively another form of the missing original fourth-deficit estimate; it is not supplied by the automatic fourth-deficit floor under \(\mu_{a,1}\).

## Finite-rank Gaussian threshold in the actual Ising class

Let \(P_n\) be a sequence of finite zero-field ferromagnetic Ising laws, or fixed-source infinite-volume limits thereof. Let \(X_n\in\mathbb R^r\) consist of \(r\) absolutely summable spin sources and suppose

\[
X_n\Longrightarrow G\sim N(0,C),
\qquad C_n:=E_{P_n}X_nX_n^{\mathsf T}\longrightarrow C.
\tag{20}
\]

The premise is a hypothetical original Gaussian candidate; it is not established or excluded for the target cubic model. Fix a symmetric positive semidefinite matrix \(A\), and put

\[
q_n=X_n^{\mathsf T}AX_n,
\qquad Z_n=E_{P_n}e^{q_n/2},
\qquad dQ_n=Z_n^{-1}e^{q_n/2}dP_n,
\qquad B=C^{1/2}AC^{1/2}.
\tag{21}
\]

For the subcritical assertion assume that \(q_n=\sum_{x,y}J_n(x,y)\sigma_x\sigma_y\) has \(J_n(x,y)\ge0\). A sufficient common case is that all component source weights are nonnegative and \(A\) is entrywise nonnegative as well as positive semidefinite. The diagonal is retained in \(q_n\); its contribution to the Hamiltonian is a constant. These hypotheses identify an actual finite-rank ferromagnetic perturbation and ensure \(q_n\ge0\).

### Subcritical threshold

Suppose \(\lambda_{\max}(B)<1\). The exact all-even-spin Wick upper inequality, including repeated sites, gives for each integer \(k\ge0\)

\[
E_{P_n}q_n^k\le E\bigl(G_n^{\mathsf T}AG_n\bigr)^k,
\qquad G_n\sim N(0,C_n).
\tag{22}
\]

To see why the sign assumption suffices, expand \(q_n^k\) in spin coordinates. Every coefficient is a product of nonnegative \(J_n(x,y)\). Bound the corresponding \(2k\)-spin moment by its Gaussian Wick pairing sum, and sum the nonnegative coefficients. The resulting sum is exactly the Gaussian quadratic moment on the right. The pairing inequality is proved from switching in this unit's [conformal-route note, finite graph derivation and repeated-label passage](conformal-route.md#current-derivation); its use here needs no other claim from that note.

Choose \(p>1\) such that \(p\lambda_{\max}(B)<1\). For all sufficiently large \(n\), the same strict inequality holds with \(B_n=C_n^{1/2}AC_n^{1/2}\). Since both quadratic forms are nonnegative, summing (22) termwise gives

\[
\boxed{
E_{P_n}e^{p q_n/2}
\le\det(I-pB_n)^{-1/2}\le C_p<\infty.
}
\tag{23}
\]

This proves uniform integrability rather than assuming it. Finite-support approximation gives the same result for absolutely summable sources. Convergence in (20) and (23) then imply

\[
Z_n\longrightarrow Z_G=\det(I-B)^{-1/2},
\qquad
\mathcal L_{Q_n}(X_n)\Longrightarrow N(0,C_A),
\tag{24}
\]

where, allowing singular \(C\),

\[
C_A=C^{1/2}(I-B)^{-1}C^{1/2}.
\tag{25}
\]

This follows directly by completing the Gaussian quadratic form on the support of \(C\). The full laws \(P_n,Q_n\) are mutually contiguous: Hölder and (23) give

\[
Q_n(E)\le C P_n(E)^{1-1/p},
\qquad P_n(E)\le Z_n Q_n(E),
\tag{26}
\]

where \(Z_n\ge1\) and stays bounded. No common limiting spin-configuration space is required for this statement about events on the \(n\)-th space. The reverse entropy converges to the finite value

\[
D_{\rm KL}(P_n\Vert Q_n)
=\log Z_n-\tfrac12\operatorname{tr}(AC_n)
\longrightarrow
-\tfrac12\log\det(I-B)-\tfrac12\operatorname{tr}B.
\tag{27}
\]

Thus a fixed strictly subcritical perturbation cannot turn a Gaussian original source-vector limit into a non-Gaussian one in this exact Ising class.

### Critical and supercritical threshold

Suppose \(\lambda_{\max}(B)\ge1\). This part does not need Wick domination or the coefficient sign assumption; it needs \(A\ge0\), (20), and finiteness of each \(Z_n\), which bounded sources provide. The Gaussian quadratic integral diverges:

\[
E\exp(G^{\mathsf T}AG/2)=\infty.
\tag{28}
\]

Apply weak convergence to \(\min\{K,\exp(x^{\mathsf T}Ax/2)\}\), which is bounded and continuous, and then let \(K\to\infty\). It follows that \(Z_n\to\infty\). For every fixed \(R<\infty\),

\[
Q_n(|X_n|\le R)
\le\frac{\exp(\|A\|R^2/2)}{Z_n}\longrightarrow0.
\tag{29}
\]

The original source-vector laws are tight by (20). Given \(\varepsilon>0\), choose a large fixed \(R\) for which \(\liminf P_n(|X_n|\le R)\ge1-\varepsilon\). Equation (29) yields \(\liminf\|P_n-Q_n\|_{\rm TV}\ge1-\varepsilon\), hence

\[
\boxed{\quad\|P_n-Q_n\|_{\rm TV}\longrightarrow1.\quad}
\tag{30}
\]

Critical or stronger finite-rank tilting therefore loses precisely the contiguity property that would make an ordinary bounded-observable transfer legitimate. A variance renormalization under \(Q_n\) can produce a new non-Gaussian source law, as the earlier scalar theorem does, while (29) shows why that law need not describe the original normalization.

### Overlap and the number of critical modes

There is a finite-rank estimate that does not require the scalar Lee–Yang product. For \(0<s<1\), the elementary inequality \(\min\{1,u\}\le u^s\), followed by the exponential-series argument of (23) with \(p=s\), gives

\[
1-\|P_n-Q_n\|_{\rm TV}
\le Z_n^{-s}\det(I-sB_n)^{-1/2}
\quad\text{if }s\lambda_{\max}(B_n)<1.
\tag{31}
\]

Suppose additionally that \(B_n\preceq I\), at most \(k\) of its eigenvalues exceed \(1-\delta\) for some fixed \(0<\delta\le1\), and \(Z_n\ge e\). Choose \(s=1-1/\log Z_n\). For each of the at most \(k\) exceptional eigenvalues, \(1-s\lambda\ge1-s\); all other factors obey \(1-s\lambda\ge\delta\). At \(Z_n=e\) the same statement follows by the limiting choice \(s=0\). Thus

\[
\boxed{
1-\|P_n-Q_n\|_{\rm TV}
\le e\,\delta^{-(r-k)/2}
\frac{(\log Z_n)^{k/2}}{Z_n}.
}
\tag{32}
\]

At a rank-one variance-normalized critical tilt, \(B_n=1\), this gives the correct overlap order \(\sqrt{\log H}/H\) as an upper bound directly from Wick domination. Equation (1) supplies the matching asymptotic and its exact leading coefficient. For several modes, (32) records the logarithmic cost of the number of modes close to the critical surface. The prelimit assumption \(B_n\preceq I\) is substantive; convergence to a critical \(B\) alone permits small supercritical overshoots, for which only the general bound (31) is asserted.

## Research consequence and source boundary

The positive finite-rank route has a rigorous dichotomy around any original Gaussian candidate: below threshold it stays Gaussian, while at threshold it changes the typical source scale and becomes singular. In rank one, (1) gives the precise leading overlap in terms of the partition ratio, and (18) makes the cost of a proposed reverse-entropy transfer explicit.

This is an obstruction and a conditional criterion, not a negative answer to the fixed problem. No uniform bound on the original cubic-model entropy, no original fourth-deficit floor, no pure-power exponent, and no full-mesh field or Möbius covariance statement is established here. A useful next magnetic step would need spatial information that bounds the exact original-law partition ratio in (19), or another original-law witness. The automatic critical-tilt fourth-deficit floor contains neither estimate.

The full unit entry and fixed problem were read. The earlier zero-spectrum and Lee–Yang tilt proofs were read for their stated scalar input, and the current unit's Wick derivation was read for (22). The external primary texts actually inspected in this batch were Camia–Jiang–Newman's definition, Theorem 1, and associated discussion, and the complete smoothing proof in Section 3 of Vershynin's note. The author's PDF endpoint for the latter returned an HTTP fetch failure; its arXiv HTML proof was then read. No literature-wide novelty claim is made for information-distance formulas or the finite-rank threshold. Equations (1), (9)–(18), and (22)–(32) have the derivations recorded above; no numerical experiment is used to infer an infinite-family claim.
