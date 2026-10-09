# Cubic finite-damage routing and all-source occupation tails

2026-10-09 UTC. Ising 3.3.4. Author: audit_native. New scratch candidate requiring a separate complete nonauthor review. Root proposed studying SC's remaining low-certificate occupation, then selected this rigorously proved finite-box version for completion; root supplied no formula, routing proof or repair. All earlier frozen objects and repository files remain unchanged.

The main addition uses the actual nearest-neighbor cubic graph and the location of every original NS deletion. A remaining first-source T-join can be routed in a finite box whose volume is controlled by the original complete roots and the original generating-mark distance. This removes the remaining-connection factor from an all-source occupation tail, at a weaker, cubic logarithmic threshold. A separate simpler observation controls SC's best vacuum-certificate low tail on the original law. Neither result pays inverse-source moments or the entire unsigned remainder.

## 1. Original law, observables and the unobserved path witness

Except for explicitly stated finite-box versions, G is the actual infinite nearest-neighbor critical free cubic Ising graph. Use RSO's original notation: \(t=\tanh\beta_c\in(0,1)\), \(V_R=E X_R^2\), \(c_R=E X_R^4/V_R^2=3-2\delta_R\in[1,3]\), and the complete Gaussian weight \(w_R\). Proper Q draws the four physical labels with probability
\[
 Q_0(a,b,x,y)=
 \frac{w_aw_bw_xw_y g_G(a\triangle b\triangle x\triangle y)}
 {cV^2}
 \tag{CDT1}
\]
and actual currents with sources \((a\triangle b\triangle x\triangle y,\varnothing)\). It runs the unchanged nominal NS rule initialized at \((a\triangle b,\varnothing)\). The two parity histories are recorded separately. Original P and \(\mu\), target prior, and the pre-separation common stop T remain exactly those of RSO/SC. No response-success conditioning or alternative query policy is introduced.

At a reached prefix let \(F_k\) be the finite set of queried edges and \(H_k=\mathbb Z^3\setminus F_k\). Select a valid CP target-retaining core \(B_k\) in the current target component, with finitely many genuine one-vertex attachments and both targets in the core. Sources \(A_{1,k},A_{2,k}\) are the exact parity projections of the two nominal sources. Put
\[
 s_k=g_{B_k}(A_{1,k}),\quad
 r_k=g_{B_k}(A_{1,k}\triangle xy)/s_k,\quad
 \zeta_k=Q(x\leftrightarrow y\text{ in the remaining core union}\mid\mathcal F_k).
 \tag{CDT2}
\]
The core and both projected sources are functions of the actual original prefix. A smaller original stop and all existing prequery good flags can be retained. This note counts internal nonbridge costs only, with the same repeated-target and zero-cost conventions as BK/RSO.

Let \(K_a,K_b\) be the complete positive-support components of the sum of the two original Q currents; retain singleton roots, and define
\[
 K=K_a\cup K_b,\qquad
 U=|K_a|+|K_b|,\qquad
 M_w=\sum_{z\in K_a}w_z+\sum_{z\in K_b}w_z,\qquad
 D=\|a-b\|_\infty .
 \tag{CDT3}
\]
The original containment and incidence clock are
\[
 S_{1,k}\cup S_{2,k}\subset K,\qquad
 z_k\in K,\qquad
 \sum_{k<T}w(z_k)\le6M_w .
 \tag{CDT4}
\]
Every nominal charge is initially at a or b or travels across an already observed odd edge from an earlier charged site. Such edges belong to the original total support. Every queried edge has its origin in K, whether or not its two answers are odd. Hence **both endpoints of every deleted edge lie in the one-neighbor enlargement of K**. The even-answer edges need not themselves belong to the current support.

At criticality U is finite almost surely under every fixed four-label Q law by the existing KS/critical-rooted fixed-source interface adopted in RSO. It remains finite in the original countable mark mixture. The full integer currents and K are used only to prove pathwise implications. They are not added to the algorithmic filtration, do not define a new observable good flag, and are never substituted for HSA/BAC's independent auxiliary roots.

For any predictable \(d_k\in[0,1]\), zero off the allowed original query/stop domain, the intended choice is \(d_k=m_k b_{F,k}\), where BK's auxiliary expectation has already been performed and \(b_{F,k}=\mathcal A_{F,k}/r_k\in[0,1]\). The CP source in this note is that of the explicitly selected core; no arbitrary auxiliary weak-source parameter is identified with it.

## 2. Both projected source sets stay in K

RSO proves \(A_1\subset K\). Its argument also proves, without any target-connection condition,
\[
 A_2\subset K .
 \tag{CDT5}
\]
A source already in B is an actual nominal source and lies in K. An added projected root z occurs only when a genuine attachment has odd second-source parity away from z. The actual second current is unshifted by the targets, so its restriction to that attachment has odd boundary at z. Its finite component at z contains another source of that restricted current. That source is a nominal second-source site in K, and the occupied connecting path is part of the original second current. Hence z belongs to K. If several pieces share a root their parities are combined first; cancellation only removes sites.

This proves containment of the projected source sites, not the whole core or every attachment. Infinite attachments cause no escape issue: their fixed finite-source components are finite by the same inherited critical input. In a finite graph the argument uses ordinary component parity directly.

## 3. A low-tail bound for the best SC vacuum certificate

Let \(\ell_{2,k}\) be the minimum number of edges of a finite T-join in B with boundary \(A_{2,k}\). Choose a fixed countable tie break. This is an observable function of B and the recorded source set. Feasibility ensures such a join exists. The current used to prove the next bound is not itself chosen as the observable certificate:
\[
 \boxed{\ell_{2,k}\le U.}
 \tag{CDT6}
\]
Indeed every component of the actual remaining second-current support in B contains an even number of \(A_2\) sites. By CDT5, each such component meeting \(A_2\) meets K; all its edges belong to the original total support, so the entire component lies in K. In each of these finite components choose a spanning tree and its mod-two \(A_2\)-boundary subgraph. Their edge-disjoint union is a T-join in B with at most \(|K\cap B|\le U\) edges. Empty \(A_2\) uses the empty join. This argument does not use \(x\leftrightarrow y\).

With SC's true normalization, the best vacuum certificate obeys
\[
 \kappa_{0,k}=\frac{t^{\ell_{2,k}}}{g_B(A_{2,k})}
 \ \ge t^U,\qquad
 0\le \log(1/\kappa_{0,k})\le U\log(1/t).
 \tag{CDT7}
\]
The coefficient is at most one by the same GKS lower bound used in SC. Fix original likelihood/covariance constants M and \(\rho\), and write \(\eta=\min(1,\rho/(cM))\). If the SC certificate \(\gamma_k\) includes this shortest-join vacuum term, with any other correctly normalized SC terms added by a maximum, then \(\gamma_k\ge\eta\kappa_{0,k}\). On the retained flags it also satisfies \(\gamma_k\le\zeta_k\). Arbitrarily selecting a much longer join would not give CDT7 for that selected certificate.

For every real \(n\ge0\), pathwise CDT4 and CDT7 yield
\[
 E_Q\sum_{k<T}w(z_k)d_k
       1_{\{\gamma_k<\eta t^n\}}
 \le6E_Q[M_w1_{\{U>n\}}].
 \tag{CDT8}
\]
All retained flags may be included in d. There is no conditional exchange of the hidden event \(U>n\) with a prequery mask: the original observable low-certificate event itself implies \(U>n\) on each full realization. Its interpretation as a connection certificate uses the stated SC flags. Thus the remaining low tail is paid at an exponentially small threshold, rather than proved rare at fixed \(\varepsilon\).

## 4. A finite-damage routing lemma specific to the cubic lattice

Here is the deterministic geometry used for the stronger all-source statement. Let \(F\) be a finite set of nearest-neighbor edges of \(\mathbb Z^3\). Let a finite set K be the union of two connected sets respectively containing a and b, with the sum of their sizes at most u. Suppose every edge of F has one endpoint in K. Set \(d=\|a-b\|_\infty\) and
\[
 q=u+d+2,\qquad
 Q_q=\{z:\|z-a\|_\infty\le q\}.
 \tag{CDT9}
\]
Here u and d are integers; all applications use \(u=U\). Every K site lies within distance \(u+d-1\) of a, and every endpoint of F within \(u+d\). Thus F has no edge on the boundary surface \(\partial Q_q\), and no edge incident to that surface. The nearest-neighbor graph on \(\partial Q_q\) is connected: keep a boundary coordinate fixed while moving another to \(q\), then use that new fixed boundary coordinate to move the remaining coordinates to the corner \((q,q,q)\) relative to a.

Consequently, for vertices v,w in K, connectivity in \(H=\mathbb Z^3\setminus F\) is preserved inside \(H\cap Q_q\). Take any finite H path from v to w. Replace every segment outside \(Q_q\), between its boundary exit and reentry vertices, by a boundary-surface path. All replacement edges are present in H. Erasing loops leaves a path within \(H\cap Q_q\). If the H component is finite, the same argument still applies; no path to infinity or occupation of any replacement edge is assumed.

Now let B be a genuine CP core in one H component. A simple H path between B vertices cannot enter a removed one-vertex attachment and then leave at a different B site. After erasing repeated-root excursions, every such path lies in B. Applying this to the paths just obtained shows that vertices of \(K\cap B\) connected in B are connected inside \(B\cap Q_q\). The box can contain targets or omit targets; only the endpoints being routed must lie in K. Infinite B is allowed.

For any even set \(A\subset K\cap B\), contained in a connected B as above, take a finite connected subgraph of \(B\cap Q_q\) containing A, a spanning tree of it, and the unique mod-two tree edge set with boundary A. Its length is at most
\[
 |Q_q|-1=(2u+2d+5)^3-1.
 \tag{CDT10}
\]
This is a geometric T-join certificate in the actual remaining graph. It neither adds a coupling nor assumes that its edges are occupied by the sampled currents. The bound pays the full box volume. No unproved linear finite-damage detour or boundary-size routing estimate is used.

For a finite free box G, the same lemma applies on realizations for which the constructed \(Q_q\) is contained in G. We make no uniform claim for arbitrary finite graphs or for boundary-truncated boxes failing that condition. The subsequent critical theorem is proved directly on the actual infinite cubic graph, not by silently imposing this finite-box event at all volumes.

## 5. Removing the connection factor at the cubic threshold

At a true critical prefix apply the deterministic lemma with the original K, \(u=U\), \(d=D\), \(F=F_k\), and \(A=A_{1,k}\). CDT4 places every deletion correctly. RSO's projected-source containment puts \(A_1\subset K\). The valid CP core is connected and the source is feasible and even. GKS on the actual B and the path certificate gives
\[
 \boxed{
 s_k\ge t^{\Phi(U,D)},\qquad
 \Phi(u,d)=(2u+2d+5)^3 .
 }
 \tag{CDT11}
\]
The one-edge correlation on each real edge is at least t. Multiplying its edge-spin products by GKS gives the T-join source correlation lower bound. Empty \(A_1\) gives \(s=1\). Taking a slightly larger exponent than CDT10 removes unnecessary integer end corrections. The assertion holds for every projected second source; it does not condition on the remaining target connection or assume that it has positive lower probability.

Therefore, for every real \(n\ge0\),
\[
 \boxed{
 E_Q\sum_{k<T}w(z_k)d_k\,
        1_{\{s_k<t^{\Phi(n,D)}\}}
 \le6E_Q[M_w1_{\{U>n\}}].
 }
 \tag{CDT12}
\]
The threshold depends only on n and the original recorded marks through D. It is thus an original predictable mask. On \(U\le n\), monotonicity of \(\Phi\) and CDT11 rule out the displayed event. Remove d and apply the pathwise clock. There is no factor \(1/\zeta\), \(1/\gamma\), \(1/\eta\) or inverse first-source correlation in this proof.

This is weaker than RSO/SC on their paid fixed-connection sectors: they use an exponent linear in n. The gain here is its all-source domain. The inequalities should be kept together rather than replacing the stronger old thresholds.

## 6. Exact mark truncations and the original \(\mu\) account

The untruncated full Gaussian statement CDT12 uses the mark-dependent D exactly. If one instead wants a deterministic threshold, fix \(A>0\), real \(R>0\), and retain the original initial mark event \(I_{A,R}=1_{\{D\le AR\}}\). For all real \(n\ge0\),
\[
 E_Q\sum w(z_k)d_k I_{A,R}
          1_{\{s_k<t^{\Phi(n,AR)}\}}
 \le6E_Q[M_w1_{\{U>n\}}].
 \tag{CDT13}
\]
No mark prior has been replaced or conditioned and renormalized. If this initial flag is removed, the additional discarded cost is bounded explicitly by
\[
 E_Q\sum w(z_k)d_k1_{\{D>AR\}}
 \le6E_Q[M_w1_{\{D>AR\}}]
 \le6\sqrt{E_QM_w^2}\sqrt{Q(D>AR)}.
 \tag{CDT14}
\]
The last Q is the actual four-mark prior CDT1. At each fixed R it tends to zero as A increases, by continuity of that probability mixture. No uniform-in-R rate follows merely from this sentence; no such rate is used below.

For \(d=m b_F\), any of the predictable masks \(\mathcal J_k\) used in CDT8, CDT12, CDT13 or below satisfies the exact original normalization
\[
 c E_Q\sum w(z_k)m_k b_{F,k}\mathcal J_k
 =\frac1V E_\mu\sum_k\sum_{x,y}w_xw_yw(z_k)
              m_k^{xy}\mathcal A_{F,k}^{xy}\mathcal J_k^{xy}.
 \tag{CDT15}
\]
Original P contributes \(w_xw_yb_0/V\), \(Q/P\) contributes \(r/(cb_0)\), and \(b_F=\mathcal A_F/r\). Each target keeps its original core, projected sources, stops and all flags inside the sum. The original generating pair a,b stays part of the record; D is not redrawn. Hidden U is used only on the right-hand upper bound and is not moved through this prefix change of measure.

## 7. Full critical Gaussian bounds, including retained separated marks

Adopt exactly the already reviewed RSO/RM-v2 inputs
\[
 E_{Q_R}M_{w_R}^2\le60\lambda_R^2/c_R,\qquad
 Q_R(U\ge L\lambda_R)\le
 p_R(L):=\min\{1,(2\delta_R+C_*L^{-1/2})/c_R\}
 \tag{CDT16}
\]
for all real \(R\ge R_0,L\ge16\), with \(\lambda_R=\max_z E(X_R\sigma_z)\). These are input theorems, not deduced from a new exponent hypothesis. The factor **2** converts RM's convention to this unit's \(\delta\). No comparison between R and \(\lambda_R\) is assumed.

Taking \(n=L\lambda_R\), CDT8 and CDT12 give respectively
\[
 \frac1{\lambda_R}E_{Q_R}\sum w_R(z_k)d_k
       1_{\{\gamma_k<\eta_R e^{-\log(1/t)L\lambda_R}\}}
 \le6\sqrt{60/c_R}\sqrt{p_R(L)}
 \tag{CDT17}
\]
and the all-source bound
\[
 \boxed{
 \frac1{\lambda_R}E_{Q_R}\sum w_R(z_k)d_k
       1_{\{s_k<e^{-\log(1/t)\Phi(L\lambda_R,D)}\}}
 \le6\sqrt{60/c_R}\sqrt{p_R(L)} .
 }
 \tag{CDT18}
\]
CDT13 gives the same right side with \(I_{A,R}\) and \(\Phi(L\lambda_R,AR)\). If that initial diameter flag is removed, CDT14 adds \(6\sqrt{60/c_R}\sqrt{Q_R(D>AR)}\). These formulas keep the R and susceptibility dependence separate.

For the actual retained macro-mark sector one can remove the extra R from the threshold without assuming a growth law for \(\lambda_R\). Fix \(A>0,\rho>0\) and retain the initial event
\[
 \mathsf I_{A,\rho,R}=
 \{\text{four labels distinct},\ D\le AR,\
       \min_{v\in\{b,x,y\}}\|a-v\|_\infty\ge\rho R\}.
 \tag{CDT19}
\]
Every existing stronger four-mark separation/window event can remain. For example, all four marks in an infinity-norm box of radius \(KR\) and all pair distances at least \(\rho R\) imply CDT19 with \(A=2K\). If the given separation is Euclidean, reduce its constant by \(\sqrt3\) for this display.

On CDT19 the actual first current has a source at a. Its finite component contains another one of b,x,y; its occupied path has at least \(\rho R\) edges. Thus the original \(K_a\) has at least \(\rho R+1\) vertices, so \(U\ge\rho R\) and \(D\le(A/\rho)U\). This uses the actual four-source current, not nominal source parity or a guess about typical root diameters. Consequently, with
\[
 \Psi_{A,\rho}(n)=\bigl[2(1+A/\rho)n+5\bigr]^3,
 \tag{CDT20}
\]
one obtains
\[
 \boxed{
 \frac1{\lambda_R}E_{Q_R}\sum w_R(z_k)d_k
       1_{\mathsf I_{A,\rho,R}}
       1_{\{s_k<e^{-\log(1/t)\Psi_{A,\rho}(L\lambda_R)}\}}
 \le6\sqrt{60/c_R}\sqrt{p_R(L)} .
 }
 \tag{CDT21}
\]
Every projected second source is allowed. The original likelihood band, covariance retention, prospective clock, target-specific stop and auxiliary-filter mask can remain in d, but are not required to manufacture a new connection lower bound. This does not prove any frequency of CDT19; it is an upper account on exactly that original retained event.

All constants A,\(\rho\), the original masks and any SC M are fixed before taking scales. Along any actual sequence \(R_j\to\infty\) with \(\delta_{R_j}\to0\), CDT17–18 and CDT21 tend to zero in the order \(\lim_{L\to\infty}\limsup_j\). For CDT21 the small-source logarithmic threshold is cubic in \(L\lambda_R\). No collapse sequence is constructed; no H-family intersection is asserted. A same-H lower obligation must still use its own already stated scale and retention hypotheses.

## 8. Critical passage and limitations

The routing lemma is deterministic on the actual infinite cubic graph after a fixed finite history. Fixed-source current finiteness supplies finite K for almost every full realization; it is not a uniform moment estimate and does not expose K to the policy. Source correlations on the valid possibly infinite B obey GKS and real-edge lower bounds by fixed finite-path free exhaustion and CP's genuine one-vertex factorization. The finite routing paths exist within the actual B before that spin inequality is applied.

Thus no discontinuous root-size event, optimized T-join or varying random box is passed through an unspecified weak limit. The finite-box version was deliberately restricted to the event that its routing box is present. In the actual infinite law the inequalities are proved pointwise, then at bounded deterministic horizons, then by nonnegative Tonelli. Restore the full Gaussian through the original fixed-R countable four-mark mixture and its original V,c; only afterward vary R using CDT16. No terminal reciprocal uniform integrability, finite mean lifetime, whole-current-law TV or simultaneous growing-source/outer-volume estimate is assumed.

The new all-source tail removes SC's small-\(\gamma\) restriction only at the explicitly weaker cubic source threshold. CDT17 controls the remaining certificate low tail only below \(\eta e^{-O(L\lambda_R)}\); it does not prove that \(\gamma<\varepsilon\) is negligible for fixed \(\varepsilon\). Substituting either bound in the layer cake for \(s^{-\alpha}\), \(\alpha>0\), still yields no finite useful bound: logarithmic or cubic-logarithmic control cannot pay the exponential inverse factor. The original fixed-R deficit remainder is also retained.

The origin weight is still the Gaussian \(w_R\), not POS's larger polynomial spatial weight; the normalized time cost is still \(\lambda_R\). Neither auxiliary roots, HSA/BAC exterior feasibility factors, nor the true terminal mask have been removed. No \(O(\delta)\) bound for the entire unsigned remainder, positive capture, Binder floor, pure-power normalization, all-scale uniqueness or full non-Gaussian conformal limit is proved.

A sharper lattice finite-damage routing estimate with cost linear in U and the mark distance would improve CDT11's exponent. Such an estimate was considered but is not proved or adopted here. It is not hidden in the finite-box proof. The present result is an actual-law intermediate theorem, not a general abstract-graph obstruction or a renamed unpaid condition.

## 9. Attribution and exact scope

RSO supplies the original proper-Q law, two-color CP projections, projected first-source containment, original clock, fixed-source critical passage and the already reviewed RM-v2 moments/tail. SC supplies the true source-change normalization and its vacuum certificate; SC's nonauthor review is an earlier completed task by this manuscript's author and is not a review of this successor. CP's main and complete review, and KS/critical-rooted, retain their actual recorded reading depths. No additional external ADS audit or fresh direct full RM-v2 review is claimed.

The deductions added here are CDT5–8 for the actual second-source certificate, the finite cubic damage-routing lemma CDT9–11, the all-source original occupation CDT12–15, and their explicit mark/scale composition CDT17–21. The moment Cauchy–Schwarz step itself is standard and credited as composition. No whole-repository novelty claim is made. The earlier broad text search was navigation only, not a new full read of every hit.

Author audit_native independently formed these deductions. Root provided the problem and selected the proved cubic-volume route for completion after receiving the author's candidate; root supplied no proof step. Scale was only asked whether an already read older source contained the same statement and supplied no deduction. Response formed SC, not this successor. A separate complete nonauthor review is required. All frozen originals, repository files and peer units remain read-only. Mathematical programs, numerical or symbolic checks, enumeration and old-checker execution: **0**. Python is metadata only through uv.
