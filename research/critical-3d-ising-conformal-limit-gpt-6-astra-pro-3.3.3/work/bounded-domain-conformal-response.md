# A bounded domain response for the four-point conformal problem

Written 2026-10-06. Deterministic-path and even path-averaged current likelihoods are globally singular in the macroscopic regime, as proved in [the source-path note](current-endpoint-response.md), §§5–5b. This note develops the bounded alternative obtained there. It proves a finite deleted-domain identity, a conditional reduction to conformal maps fixing one source pair, and a precise reason that avoidance of a deterministic curve cannot control the remaining domain response. It does not prove that this response vanishes.

**Continuation, 2026-10-06.** The later [annealed domain proof](annealed-domain-mixing.md) now averages the deleted-domain expression before invoking source mixing. This proves fixed-window source continuity and the corresponding zeroth-order occupation covariance limit in the actual critical three-dimensional model. It also proves uniform source-cluster escape and a local coupling of the complete remote-pair current to the vacuum current. The direct fixed-hole denominator obstruction below remains valid for that direct division argument; it is no longer a reason to leave the averaged local comparison unproved. The finite macroscopic conformal condition in §3 remains open. The [weak Ward audit](first-order-conformal-gap.md) explains why its missing signed cancellation need not be approached through pointwise derivative rates.

## 1. The same reference measure for both source positions

Let \(G\) be a finite connected zero-field ferromagnetic graph with positive edge couplings. Use the current partition functions and spin correlations from the source-path note. Fix a pair \(B=\{s,t\}\); under the reference law \(\mathbb P_G^{\varnothing,B}\), let \(C=C_s\) be the union-current cluster containing both sources. For another pair \(A\) disjoint from \(B\), set

\[
h_A(C)=\mathbf1_{\{C\cap A=\varnothing\}}\frac{g_A(G\setminus C)}{g_A(G)},\qquad 0\le h_A(C)\le1.
\tag{1}
\]

The ratio is defined only on the event in its indicator; otherwise the whole expression is zero. The denominator is strictly positive. The upper bound is GKS applied to deletion of bonds and vertices. If deletion disconnects the two \(A\)-sources, the numerator is zero.

Write \(p_A=\mathbb P_G^{A,B}(A\leftrightarrow B)\). Summing the exact cluster-removal formula over clusters avoiding \(A\) gives

\[
\boxed{
1-p_A=\mathbb E_G^{\varnothing,B}h_A(C),\qquad
p_{A'}-p_A=\mathbb E_G^{\varnothing,B}[h_A(C)-h_{A'}(C)].
}
\tag{2}
\]

For completeness, the factorization behind (2) is

\[
\mathbb P_G^{A,B}(C_s=S)
=\mathbb P_G^{\varnothing,B}(C_s=S)\frac{g_A(G\setminus S)}{g_A(G)}
\quad(S\cap A=\varnothing).
\]

All edges crossing \(S\) have zero counts; the two inside sums agree; outside sums differ by \(Z_A/Z_\varnothing\). This proves the equality without any source-conditioned stochastic comparison. Under \((A,B)\), lack of a cross-connection is exactly \(C_s\cap A=\varnothing\), because each source pair is internally connected.

Thus an unbounded path likelihood can be replaced, for this one observable, by the difference of two bounded normalized two-point functions on the same random deleted domain. Equation (2) is exact in every dimension and at every positive coupling. Its right side can have either sign. Boundedness alone supplies only an absolute bound of one, not the required cancellation.

## 2. The critical limit does not require a limiting random domain

For fixed lattice source sites at fixed mesh \(a\), take the prescribed free-box exhaustion. By the four-point switching identity,

\[
p_{\Lambda,A}=-\frac{U_{4,\Lambda}(A,B)}{2g_A(\Lambda)g_B(\Lambda)}.
\tag{3}
\]

Every spin correlation in (3) has the specified infinite-free-state limit, with positive pair denominators. Consequently the expectation in (2) has a limit even without a constructed infinite-volume law for the entire random cluster \(C_s\), the deleted domain, or its separate partition functions. Define

\[
H_a(A;B):=\lim_{\Lambda\uparrow\mathbb Z^3}
\mathbb E_{\Lambda}^{\varnothing,B}h_{\Lambda,A}(C_s)
=1-p_a^{\mathrm{crit}}(A;B).
\tag{4}
\]

The order is box exhaustion first, then mesh limit. This differs from replacing the finite random hole by an assumed infinite hole and invoking continuity of its Ising correlation. No such continuity is used or claimed.

## 3. Why it is enough to fix the opposite pair

This section concerns the separated four-point function and is conditional on separated limits, not merely weak convergence in \(\mathcal S'\). Assume that normalized lattice two- and four-point functions converge for separated tuples, independently of microscopic rounding, with positive limiting pair factors. Assume the limiting covariance is

\[
S_2(x,y)=|x-y|^{-2\Delta},
\]

and the limiting four-point function is similarity covariant, including the needed orthogonal symmetries. Locally uniform convergence on compact sets avoiding collisions is sufficient for the rounding hypothesis. Existence of these separated limits is not proved in this note.

Define

\[
p(x_1,x_2;s,t)
=-\frac{U_4(x_1,x_2,s,t)}{2S_2(x_1,x_2)S_2(s,t)}.
\tag{5}
\]

The common scalar factors cancel, so \(p\) is similarity invariant. Since every Wick pairing has the same four scalar conformal weights, four-point conformal covariance is equivalent to scalar Möbius invariance of (5). This statement uses the conformally covariant Riesz two-point function; it would not follow from an unspecified nonconformal two-point limit.

**Proposition.** Under these hypotheses, it suffices to prove

\[
p(Mx_1,Mx_2;s,t)=p(x_1,x_2;s,t)
\tag{6}
\]

for every admissible Möbius map \(M\) fixing the two distinct finite points \(s,t\) individually. Equivalently, it suffices to prove the bounded lattice-response condition

\[
\boxed{
\lim_{a\downarrow0}\lim_{\Lambda\uparrow\mathbb Z^3}
\mathbb E_{\Lambda}^{\varnothing,B_a}
\left[h_{\Lambda,A_a}(C_s)-h_{\Lambda,(MA)_a}(C_s)\right]=0
}
\tag{7}
\]

for every such separated source family. The pair \(B_a\) is identical on the two sides; \((MA)_a\) approximates the moved first pair. The inner limit in (7) exists by (2)–(4).

**Proof.** Let \(T\) be any permitted Möbius map on the original four-point tuple. Both \(Ts,Tt\) are distinct and finite. Put

\[
\lambda=\frac{|t-s|}{|Tt-Ts|},\qquad
S(z)=s+\lambda R(z-Ts),
\]

where a proper orthogonal matrix \(R\) sends \((Tt-Ts)/|Tt-Ts|\) to \((t-s)/|t-s|\). Then \(M=S\circ T\) fixes \(s,t\). The similarity \(S\) has no finite pole, so all four images remain finite. Similarity invariance and (6) give \(p(Tx_1,Tx_2;Ts,Tt)=p(Mx_1,Mx_2;s,t)=p(x_1,x_2;s,t)\). Conversely, full Möbius invariance includes (6). Finally (2) and the separated convergence hypotheses identify (7) exactly with (6). \(\square\)

The choice of \(R\) is not unique. Two choices differ by a rotation fixing the ordered pair \(s,t\), which is already covered by similarity invariance. No integration of an infinitesimal identity through a pole is needed for this finite argument.

### The three remaining infinitesimal directions

After a similarity take \(s=0,t=e_1\). For \(c\in\mathbb R^3\), write \(c_\perp=c-c_1e_1\) and

\[
X_c(x)=2(c\cdot x)x-|x|^2c-c_1x
+(c_\perp e_1^{\mathsf T}-e_1c_\perp^{\mathsf T})x.
\tag{8}
\]

This is a conformal Killing field, being a special-conformal field plus a dilation and a rotation, and direct substitution gives \(X_c(0)=X_c(e_1)=0\). Its three parameters describe the special-conformal directions after subtracting the already controlled similarity motion of \(B\). If the separated limit is smooth, a necessary local version of (7) is

\[
\sum_{j=1}^2X_c(x_j)\cdot\nabla_{x_j}p(x_1,x_2;0,e_1)=0.
\tag{9}
\]

Neither (8) nor boundedness of \(h_A\) justifies differentiating the random deleted-domain ratio, exchanging that derivative with expectation, or controlling a lattice difference divided by \(a\). Condition (7) avoids those extra operations but still needs a new estimate.

## 4. A curve can be avoided while the domain response remains macroscopic

Let \(\Gamma\) be any finite deterministic vertex set containing the first source pair \(A\). The rooted switching identity under the reference law gives

\[
\mathbb P_G^{\varnothing,B}(C_s\cap\Gamma\ne\varnothing)
\le\epsilon_\Gamma,
\qquad
\epsilon_\Gamma:=\sum_{z\in\Gamma}\frac{G_{zs}G_{zt}}{G_{st}}.
\tag{10}
\]

Since \(0\le1-h_A\le1\) and its mean is \(p_A\), subtracting the contribution from the event in (10) proves

\[
\boxed{
p_A-\epsilon_\Gamma
\le
\mathbb E_G^{\varnothing,B}
\left[\left(1-\frac{g_A(G\setminus C_s)}{g_A(G)}\right)
\mathbf1_{\{C_s\cap\Gamma=\varnothing\}}\right]
\le p_A.
}
\tag{11}
\]

The ratio in (11) is used only on the event avoiding \(\Gamma\), which also avoids \(A\). No ratio with a deleted endpoint occurs.

If \(\Gamma_a\) is a bounded-length macroscopic lattice curve separated from \(s_a,t_a\), the two-point assumptions of the source-path note give \(\epsilon_{\Gamma_a}^{\mathrm{crit}}=O(a^{2\Delta-1})\). Denote the truncated expectation in (11) by \(D_{a,\Lambda}\). For fixed \(a\), the two bounding spin-correlation quantities converge under free-box exhaustion; no separate limit of \(D_{a,\Lambda}\) has been proved. If also \(p_a^{\mathrm{crit}}\to p_*>0\), the rigorous ordered conclusion is

\[
\lim_{a\downarrow0}\limsup_{\Lambda\uparrow\mathbb Z^3}|D_{a,\Lambda}-p_*|=0.
\tag{12}
\]

This is a conditional implication; positivity of \(p_*\) is not established here. The limsup formulation avoids presupposing an infinite-volume deleted-domain expectation for the additional avoidance restriction.

Therefore, even when the reference cluster asymptotically misses an entire deterministic route between the first two sources, its deletion can retain an order-one normalized two-point deficit. A proposed bound reducing that deficit to the probability of hitting the route would force the fourth connected channel to vanish. The remaining mechanism must control the signed difference between two such deficits under the specified conformal motion; it cannot set each deficit to zero without losing the intended nonzero four-point sector.

## 5. Revised core target and limits of this reduction

Equation (7) is the next concrete target: a signed average of two bounded Ising correlations in the same random punctured graph. It removes the demonstrably impossible demand that a source-transport likelihood approach one in total variation, entropy, or \(L^2\). It also localizes the missing physical information: how a critical two-point function responds to a random, macroscopically distributed deleted cluster while its endpoints follow a conformal map fixing the opposite pair.

The deleted graph need not be translation invariant, reflection symmetric, or regular. Its two-point function is not known here to solve a linear harmonic equation. Homogeneous-space MMS or infrared bounds cannot simply be imposed on that graph, and a conformal transformation of the reference cluster law is not available without proof. These are real missing inputs, not consequences of the bounded representation.

### Why absolute mixing does not directly control this ratio

For a deterministic finite set \(C\) avoiding both \(A,A'\), let \(E_C\) be all graph edges incident to \(C\), and let \(F_C\) be the event that every current count on \(E_C\) is zero. Directly summing these constrained currents gives

\[
\delta_C:=\mathbb P_G^{\varnothing}(F_C)=\frac{Z_\varnothing(G\setminus C)}{Z_\varnothing(G)},\qquad
h_A(C)=\frac{\mathbb P_G^A(F_C)}{\delta_C}.
\tag{13}
\]

Thus an absolute source-change estimate \(|\mathbb P_G^A(F_C)-\mathbb P_G^{A'}(F_C)|\le\varepsilon\), if available in the setting under consideration, would give only \(|h_A(C)-h_{A'}(C)|\le\varepsilon/\delta_C\).

The denominator has the finite-graph upper bound

\[
\boxed{\delta_C\le\prod_{e\in E_C}\operatorname{sech}J_e.}
\tag{14}
\]

To prove it, begin with the induced graph \(G\setminus C\), add the missing vertices as isolated spins, then restore the edges of \(E_C\) one at a time. Isolated vertices do not change the current partition function. Restoring an edge \(e=\{v,w\}\) multiplies that partition function by

\[
\cosh J_e+\sinh J_e\,\langle\sigma_v\sigma_w\rangle_{\mathrm{previous\ graph}}
\ge\cosh J_e,
\]

because the previous zero-field ferromagnetic correlation is nonnegative. Multiplication over all restored edges proves (14).

In a nearest-neighbor box with uniform coupling \(\beta_c>0\), every possible reference cluster \(C_s\) contains a lattice path between \(s,t\). Therefore

\[
\delta_{C_s}\le(\operatorname{sech}\beta_c)^{|s-t|_1}.
\tag{15}
\]

For macroscopically separated \(s_a,t_a\), this is at most \(\exp(-c/a)\). The bounded observable \(h_A\) compares two small probabilities; boundedness is supplied by GKS, not by either probability being large.

[Panis, arXiv:2406.15243v1](https://arxiv.org/html/2406.15243v1), Theorem 2.4, Eqs. (2.8)–(2.10), proves an absolute \(\varepsilon\) mixing/source-change bound in the infinite homogeneous critical current law. Its inner window is fixed before the sufficiently distant outer window is chosen. The primary statement and the role of its qualitative three-dimensional proof were checked directly. It is not a relative bound divided by \(\mathbb P^{\varnothing}(F_C)\), nor a stated theorem uniform over the finite punctured graphs above.

Even when a deterministic hole and its incident edges lie outside an admissible outer window so that the corresponding infinite-law exterior event is covered, dividing an absolute error by its small vacuum probability does not produce the required relative error. At fixed finite holes, the analogous partition identities pass through exhaustion; uniformity over growing random holes is a separate question. Equations (13)–(15) expose this lost denominator already in finite volume. They do not prove the actual source response is large or that a stronger mixing estimate is impossible. A useful next estimate must either control the source difference relative to \(\delta_C\), or exploit a signed average over the reference cluster without paying this reciprocal probability. Applying the existing absolute theorem alone supplies neither conclusion.

Independent check of this denominator calculation: [review-bounded-domain-mixing.md](review-bounded-domain-mixing.md).

This is an equivalent criterion for separated four-point covariance under explicit separated-limit hypotheses. Identification of every diagonal/contact contribution to the full four-point distribution would additionally require a proved near-collision integrability bound or an appropriate extension theorem. Neither is supplied by separated pointwise convergence alone. The criterion is not an independently established vanishing estimate, a proof of higher-point covariance, a construction of the pure-power full limit, or a proof of non-Gaussianity. The signed domain-response condition, and the larger original joint problem, remain unresolved.

Independent review: [review-bounded-domain-response.md](review-bounded-domain-response.md). The finite ratio identity was also checked by exact current enumeration and independent spin enumeration on every relevant deleted graph; see [current-path-checks.json](../output/current-path-checks.json).
