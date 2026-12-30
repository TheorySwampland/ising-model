# Infinite cut moments for the original critical complete root

Ising 3.3.1; independent author `/root/peer_audit_b`. ICQ-v1 is a new scratch candidate, not adopted or independently reviewed at formation. No peer manuscript, canonical file, prior frozen object, current law or exploration rule is modified.

**Outcome.** In the actual infinite critical free nearest-neighbour Ising model on \(\mathbb Z^3\), the full sourced-plus-vacuum root has an infinite mean volume for every fixed generating pair. Its actual free-hole cut variance consequently has an infinite \(3/2\)-moment. The positive-field cavity partition ratio has every positive moment infinite. These statements already hold at each fixed real Gaussian scale, and survive every nonzero restriction or integrable weight depending only on the initial four marks. They do not assert anything analogous for a current-dependent attachment selector. The proposed unweighted \(Q_H^{3/2}\) payment is therefore impossible in this precise original experiment; the actual detector-specific response and selected attachment costs remain unresolved.

The ingredients are existing results: GN6's exact critical one-visit identity, critical bubble divergence of Duminil-Copin–Panis, ferromagnetic correlation inequalities, and cubic isoperimetry. The new point of this application is the resulting nonintegrability of the physical full-cut moment and normalizer, including under mark-only restrictions. It is not a new switching identity or a proof of non-Gaussian scaling. All O1–O5 remain open.

## 1. Original law, complete root and hole

Write \(G(x,y)=\langle\sigma_x\sigma_y\rangle\) in the original infinite free critical law, with nearest-neighbour coupling \(\beta_c>0\). For fixed physical marks \(a,b\), sample the independent integer currents with source sets \(a\triangle b\) and \(\varnothing\), exactly as in [GN](https://github.com/TheorySwampland/ising-model/blob/777802f97a72db4797167be3f21207cf48d0ee3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-current-event-target-balls.md), GN1–7. Let \(K\) be the complete positive-union component of \(a\). It contains \(b\), is finite almost surely under this critical law, and includes the genuine marked vacuum component when \(a=b\). GN's fixed-mark critical passage and its [complete review](https://github.com/TheorySwampland/ising-model/blob/777802f97a72db4797167be3f21207cf48d0ee3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/review-p46-current-event-target-balls.md) are the operative repository source, including the distinction between this component and a queried prefix.

For a finite nonempty \(K\), use its **full lattice** edge boundary and the free exterior hole:
\[
 H=\mathbb Z^3\setminus K,\qquad N(K)=|\partial_EK|,\qquad
 n_u=|\{\{v,u\}\in\partial_EK:v\in K\}|,\quad u\in H.
 \tag{ICQ1}
\]
Thus \(n_u\in\{0,1,\ldots,6\}\), has finite support and \(\sum_un_u=N(K)\). Define, in the zero-field free spin law on this actual hole,
\[
 T_K=\sum_{u\in H}n_u\sigma_u,\qquad
 Q_K=\langle T_K^2\rangle_H,\qquad
 Z_K(t)=\langle e^{t\beta_c T_K}\rangle_H\quad(t>0).
 \tag{ICQ2}
\]
The integer currents determine \(K\); the expectation in ICQ2 is a separate spin-cavity functional of that geometry. It is not the conditional distribution of the unqueried currents or of the spins given the complete two-current integer record. The full lattice boundary includes all edges from \(K\) to its complement, with their actual endpoint multiplicities. It is not a first-query boundary, a parity support or the boundary of a spatial truncation of \(K\).

For each fixed real \(R>0\), set \(w_R(z)=e^{-|z|^2/(2R^2)}\), \(W_R=\sum_z w_R(z)\), and \(V_R=\sum_{a,b}w_R(a)w_R(b)G(a,b)\). The original two priors and marked-current measure are
\[
 \pi_R(a,b)=\frac{w_R(a)w_R(b)G(a,b)}{V_R},\qquad
 \mu_R=\sum_{a,b}\pi_R(a,b)\mathbf P^{a\triangle b,\varnothing},\qquad
 P_R=\mu_R\otimes\pi_R(x,y).
 \tag{ICQ3}
\]
The target pair is independent of the generating experiment but its two coordinates are not made independent. All repeated physical marks are retained. \(0<V_R\le W_R^2<\infty\), so these are the same normalized original priors, at every real scale.

## 2. Existing bubble input gives infinite original root volume

GN6 gives, including repeated labels,
\[
 \mathbf P^{a\triangle b,\varnothing}(z\in K)
   =\frac{G(a,z)G(b,z)}{G(a,b)}.
 \tag{ICQ4}
\]
Here \(G(a,b)>0\); for instance, a finite nearest-neighbour path and ferromagnetic comparison give a positive lower bound. GKS applied to \(\sigma_a\sigma_b\) and \(\sigma_a\sigma_z\) gives
\[
 G(b,z)\ge G(a,b)G(a,z),\qquad
 \mathbf P^{a\triangle b,\varnothing}(z\in K)\ge G(a,z)^2.
 \tag{ICQ5}
\]
No separation or diagonal restriction is involved. In particular, an argument using only the rare event \(a=b\) is unnecessary.

[Duminil-Copin–Panis, arXiv:2404.05700v2, Theorem 1.8](https://arxiv.org/html/2404.05700v2) proves critical bubble divergence in dimensions three and four. Applied here in dimension three, this says \(\sum_zG(a,z)^2=\infty\). The theorem does not assume the existence of an anomalous exponent or of a scaling limit. Tonelli and ICQ5 therefore imply the old-input consequence
\[
 \mathbf E^{a\triangle b,\varnothing}|K|=\infty
 \quad\text{for every fixed }a,b.
 \tag{ICQ6}
\]
The finiteness of \(K\) almost surely is compatible with ICQ6. No expectation of \(|K|\) is passed through a thermodynamic limit: ICQ4 is the already established infinite critical identity and the sum of its nonnegative terms is taken there.

## 3. The actual full-cut variance cannot have a finite three-halves moment

For any finite nonempty \(K\), let \(A_{12},A_{13},A_{23}\) be the sizes of its three coordinate-plane projections. Each nonempty coordinate fiber has at least two lattice boundary edges. The discrete projection inequality \(|K|^2\le A_{12}A_{13}A_{23}\) and AM–GM give
\[
 N(K)\ge2(A_{12}+A_{13}+A_{23})\ge6|K|^{2/3}.
 \tag{ICQ7}
\]
For completeness the projection inequality follows by writing the three projection indicators as \(f_{xy},g_{xz},h_{yz}\). One has \(|K|\le\sum_{xyz}f_{xy}g_{xz}h_{yz}\). First Cauchy–Schwarz in \(x\) bounds its inner sum by \(\sqrt{F_yG_z}\), where \(F_y=\sum_xf_{xy}^2\), \(G_z=\sum_xg_{xz}^2\). Cauchy–Schwarz in \((y,z)\) then bounds the total by \(\sqrt{(\sum h^2)(\sum F)(\sum G)}\). This is the same standard cubic inequality already credited in own FI16; it is not a new geometric input.

The diagonal terms of the actual free-hole variance, and nonnegativity of every other covariance, imply
\[
 Q_K=\sum_{u,v}n_un_vG_H(u,v)
       \ge\sum_un_u^2\ge\sum_un_u=N(K),
 \qquad Q_K^{3/2}\ge N(K)^{3/2}\ge6^{3/2}|K|.
 \tag{ICQ8}
\]
GKS on finite free subgraphs and its limit justify the same inequalities on \(H\), regardless of whether that hole is connected. Equations ICQ6–8 prove
\[
 \boxed{\quad
 \mathbf E^{a\triangle b,\varnothing}N(K)^{3/2}
 =\mathbf E^{a\triangle b,\varnothing}Q_K^{3/2}=\infty
 \quad\text{for every }a,b.\quad}
 \tag{ICQ9}
\]
This also holds with either exponent replaced by any \(q\ge3/2\), since \(Q_K\ge N(K)\ge6\). It gives no integrability or nonintegrability conclusion for exponents below \(3/2\). A bounded spatial version of the proof is \(\mathbf E Q_K^{3/2}\ge6^{3/2}\sum_{z\in D}G(a,z)^2\) for every finite \(D\); increasing \(D\) makes the right-hand side unbounded. No finite box is substituted for the actual complete root in ICQ9.

## 4. Every positive moment of the physical cavity partition ratio diverges

For \(v=t\beta_c>0\), expand only the finitely many nonzero boundary fields:
\[
 Z_K(t)=\prod_{u:n_u>0}\cosh(vn_u)\,
 \left\langle\prod_{u:n_u>0}(1+\tanh(vn_u)\sigma_u)\right\rangle_H
 \ge\prod_{u:n_u>0}\cosh(vn_u)
 \ge\cosh(v)^{N(K)}.
 \tag{ICQ10}
\]
The first inequality uses nonnegative zero-field spin-product expectations term by term, keeping the empty term. The second uses \(\cosh(nv)\ge\cosh(v)^n\) for integers \(n\ge1\), obtained by induction from the addition formula. For any \(p>0\), the function \(x^{3/2}e^{-p\log(\cosh v)x}\) is bounded on \([0,\infty)\). Thus finiteness of \(\mathbf E Z_K(t)^p\) would imply finiteness of \(\mathbf E N(K)^{3/2}\), contradicting ICQ9. Consequently
\[
 \boxed{\quad \mathbf E^{a\triangle b,\varnothing}Z_K(t)^p=\infty
       \quad(t>0,\ p>0,\ a,b\text{ fixed}).\quad}
 \tag{ICQ11}
\]
Every \(Z_K(t)\) is nevertheless finite almost surely: \(1\le Z_K(t)\le e^{t\beta_cN(K)}<\infty\). Equation ICQ11 concerns the outer random-root expectation of the unnormalized partition ratio, not the normalized tilted spin law. For instance any tilted mean of \(\sum_{u\in H}w_R(u)\sigma_u\) has absolute value at most \(W_R\).

## 5. Initial source windows cannot remove this particular divergence

Let \(\zeta(a,b,x,y)\ge0\) be any finite-valued initial-mark weight with \(0<E_{P_R}\zeta<\infty\). Countable conditioning on the four actual marks, followed by ICQ9 and ICQ11 for each fixed generating pair, yields
\[
 \boxed{\qquad E_{P_R}[\zeta Q_K^{3/2}]
       =E_{P_R}[\zeta N(K)^{3/2}]
       =E_{P_R}[\zeta Z_K(t)^p]=\infty,
       \quad t,p>0.\qquad}
 \tag{ICQ12}
\]
Indeed positive total mark weight on a countable space entails at least one positive-weight tuple, and its conditional expectation is already infinite. All terms are nonnegative, so there is no integrability premise hidden in this conditioning. Normalizing by the finite positive mark mass leaves the conclusion unchanged. In particular, merely imposing a nonempty initial macro window, separation, or exclusion of coincident marks cannot pay these moments. This statement holds at each fixed real \(R>0\), so it requires no choice of subsequence and no limit exchange as \(R\to\infty\).

The restriction to initial-mark weights is essential. No assertion ICQ12 is made for an actual current-dependent selector \(j\), completed attachment density \(j_F\), current-dependent stopping event, or their products with original external source/allocation factors. Such a weight can exclude large-root outcomes. Neither its positive mass nor any lower domination by an initial-mark weight is established here. The queried record, ordinary future, second current, original priors, lifetime, and actual attachment mask have not been altered; they simply do not enter this unselected geometric functional.

## 6. Exact consequence for the mixed-field route, and its remaining scope

The published external candidate [B41](https://github.com/TheorySwampland/ising-model/blob/ae0148cf26a9362701715334589999b34846cbd6/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch41-mixed-cavity-response.md), MC15 and MC18, bounds the physical-cavity nonlinear mean error by
\[
 0\le t\beta_c\langle M_HT_K\rangle_H-m_H(t)
 \le \frac{t^3\beta_c^3}{3}\delta_R^{1/4}\sqrt{V_R}\,Q_K^{3/2},
 \qquad M_H=\sum_{u\in H}w_R(u)\sigma_u.
 \tag{ICQ13}
\]
Here \(m_H(t)=\langle M_He^{t\beta_cT_K}\rangle_H/Z_K(t)\) and \(\delta_R=(3V_R^2-\langle M_{w_R}^4\rangle)/(2V_R^2)\), with \(M_{w_R}=\sum_z w_R(z)\sigma_z\) in the full original law. B41 received this author's complete independent review, but external author acceptance and unit adoption are still pending at formation of ICQ-v1. None of ICQ1–12 uses B41 as a premise. ICQ13 is only the comparison target under exploration, with exactly its physical units.

GN9 establishes \(\delta_R>0\) at every fixed real \(R>0\). Therefore ICQ9 and ICQ12 show that, for every \(t>0\), the **right-hand side of ICQ13** has infinite original unselected expectation, including under every positive integrable initial-mark restriction. This remains so for any strictly positive scale-dependent \(t_R\) at each scale separately. A small factor \(\delta_R^{1/4}\), or any finite positive normalization depending on \(R\), cannot make that expectation finite. Likewise, an unweighted positive moment budget on \(Z_K(t)\) cannot justify a change-of-measure step at physical field strength.

This says nothing about divergence of the actual error on the left, the retained detector-specific mixed cumulant, a clipped majorant, or a selected attachment quantity. It does not refute B41's pointwise inequalities or its \(t\asymp Q_K^{-1/2}\) normalized statement. It identifies why averaging the displayed coarse full-cut majorant is not a viable unweighted proof step. A valid physical-response argument must retain enough localization or actual current-dependent weighting to avoid that infinite cost and then pay the resulting joint quantity under the original experiment. This paper supplies no such payment or positive macroscopic response.

**Deduplication.** Own FP §6 already proves the deterministic \(\tanh\)-field pinning contraction; it is not reproved as a new result here. Own FI16 already contains the cubic isoperimetry used above. Peer 3.3.6 OCP (same-color boundary load) and OHT (rare high-load exclusion) keep boundary-load costs explicit and distinguish true current conditioning from a spin-cavity tilt; their complete bodies were read for comparison, without borrowing unlocated reviews or author acceptances. The present claim is the original full-root \(Q_K^{3/2}\) and partition-ratio nonintegrability, not a newly paid OCP/OHT response floor. The search and reading ledger is bounded; no exhaustive cross-unit novelty claim is made.
