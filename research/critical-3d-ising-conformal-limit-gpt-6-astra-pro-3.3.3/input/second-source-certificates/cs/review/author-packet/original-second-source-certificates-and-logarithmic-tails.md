# Original second-source certificates and logarithmic occupation tails

Ising 3.3.3; 2026-10-09 UTC. Author: transport_review. Root assigned the question and received provisional results but supplied no proof step. This new manuscript requires a separate complete nonauthor review. Old sources and freezes are unchanged.

Peer 3.3.4 SC6 supplies an increasing-union source-change coefficient, and SC18 pays fixed-coefficient sectors of actual unsigned occupation. This note gives a complementary bound for a **canonically chosen vacuum certificate**: its logarithmic loss is bounded by the size of the original proper-Q roots. The statement pays coefficients exponentially small in the original λ_R scale. It does not pay a fixed-ε bad-certificate sector, a positive inverse-source moment, or MI's four-independent-current augmentation correction.

## 1. The original experiment and inherited inputs

First let G be a finite connected loopless graph with one finite positive coupling J on each edge, t=tanh J∈(0,1), and maximum incidence degree Δ_deg. Let w≥0 be nonzero, X=Σ_z w_zσ_z, V=EX², F_z=E(Xσ_z), F_*=max_z F_z, and
\[
 \delta=(3V^2-EX^4)/(2V^2),\qquad c=EX^4/V^2=3-2\delta .
 \tag{CS1}
\]
Use precisely RSO's proper Q: the four ordered physical marks have probability
\[
 Q_0(a,b,x,y)=
 \frac{w_aw_bw_xw_y\,g_G(a\triangle b\triangle x\triangle y)}{cV^2},
 \qquad
 (n_1,n_2)\sim P_G^{a\triangle b\triangle x\triangle y,\varnothing}.
 \tag{CS2}
\]
Here g_H(A)=E_H σ_A in the zero-field free Ising law, and the two current laws in CS2 are conditional on the displayed four marks. The nominal NS rule still starts from (a△b,empty), chooses the first unread incidence at its first charged vertex, and records both parity bits separately. Repeated physical marks remain, although boundaries are reduced modulo two. The filtration includes the four marks and the entire finite two-color query prefix.

Retain the original common stop T: nominal extinction or the prefix before a target-separating deletion. That separating answer is excluded. Other permitted last exit answers are included at their prequery node. A smaller original stop may be enforced by a predictable mask. No future successful outcome is conditioned upon, no current is reset, and no new target prior is sampled.

At each reached prefix use the same valid CP target-retaining core B as in RSO/SC: both targets remain in B; the complement inside their current graph component consists of the allowed finitely many genuine one-vertex attachments; other components are exterior. Its choice is a function of the original prefix. Project the nominal sources to A₁,A₂ using the actual attachment parities. The actual unread restrictions have independent sources (A₁△xy,A₂).

Let K_a,K_b be the complete positive-support components of the two original Q currents at the physical a,b. Set
\[
 K=K_a\cup K_b,\qquad U=|K_a|+|K_b|,\qquad
 M_w=\sum_{z\in K_a}w_z+\sum_{z\in K_b}w_z.
 \tag{CS3}
\]
Coincident components are deliberately double counted in U and M_w. RSO5/OQ's inherited original-query containment and clock are
\[
 S_{1,k}\cup S_{2,k}\subset K,\qquad
 \sum_{k<T}w(z_k)\le\Delta_{\rm deg}M_w .
 \tag{CS4}
\]
Every new charge is reached along an actual odd edge from an earlier charged vertex. This is containment in the original integer-current union, not a new FK, auxiliary or killed-reference measure.

We use RM12 and its convention-correct RSO16/18 consequences:
\[
 E_QM_w^2\le60F_*^2/c,
\quad
 Q_R(U\ge L\lambda_R)\le
 \min\{1,(2\delta_R+C_*L^{-1/2})/c_R\},\quad L\ge16 .
 \tag{CS5}
\]
The second assertion is for the actual infinite critical cubic model, its complete Gaussian w_R(z)=exp(−|z|₂²/(2R²)), all sufficiently large real R, and λ_R=Σ_z w_R(z)G(0,z). In that law F_*=λ_R. It is not asserted with a translation-invariant covariance in a finite free box. RM's symbol 3−c is twice the δ in CS1. These root moments and tails are old inputs, not new proofs in this note.

## 2. A second-current witness without target connection

Let d₂(B,A₂) be the minimum number of edges of a finite T-join in B with boundary A₂. Choose Γ₀* attaining it using a fixed enumeration to resolve ties. On the finite graph such a join exists by feasibility. On the critical countable law it will follow from the finite-root argument below. The choice depends only on B,A₂ and hence on the actual prefix; it never uses a future current realization as an observed certificate.

The new pathwise assertion is
\[
 \boxed{\quad d_{2,k}\le |K\cap B_k|\le U.\quad}
 \tag{CS6}
\]
The proof has two steps. First, every site of the projected second source A₂ belongs to K. A source already in B is a nominal S₂ site, so CS4 applies. If a surviving projected charge at an attachment root z comes from an attached piece, at least one such piece has odd second-source parity away from z. The actual second source equals the nominal second source: there is no target shift in this color. Its restriction to that piece therefore has odd boundary at z. The component of its positive support at z meets at least one away-from-z second source. That source is in S₂⊂K, and the path to it is contained in the original second current. Hence z∈K. Multiple pieces at a root and parity cancellations can remove projected sites but cannot violate this inclusion.

Second, consider the actual unread **second current alone** restricted to B. Every one of its support components contains an even number of A₂ sites. Each component meeting A₂ is contained in K, since it contains an A₂ site in K and all its edges lie in the original positive support. In each such finite component take a spanning tree. The unique tree edge subset with the prescribed even A₂ boundary is a T-join. Their union lies in B and has at most the number of vertices of these components, hence at most |K∩B| edges. The deterministic minimum d₂ is no larger. This proves CS6.

Unlike RSO11's witness for A₁, this argument needs **no event that the targets connect** in the unread core. It uses the exact unshifted second color. It does not claim that all core vertices lie in K or that the physical targets belong to K.

Define g₂=g_B(A₂) and the SC vacuum-anchor coefficient for this minimum-length certificate:
\[
 \kappa_0^*=\frac{t^{d_2}}{g_2},\qquad
 h_0=\log(1/\kappa_0^*),\qquad v_2=\log(1/g_2),\qquad a_t=\log(1/t)>0 .
 \tag{CS7}
\]
GKS applied to the edge-spin product of Γ₀* gives g₂≥t^{d₂}; also g₂≤1. Thus both losses are nonnegative and, by CS6,
\[
 \boxed{\quad
 0\le h_0,\ v_2,\qquad h_0+v_2=a_td_2\le a_tU,
 \qquad \kappa_0^*g_2=t^{d_2}\ge t^U.
 \quad}
 \tag{CS8}
\]
In particular κ₀*≥t^U and g₂≥t^U. The star is essential: one can worsen a nonminimal certificate by gratuitous cycles. No distributional claim is made for all arbitrary choices Γ in SC6. Selecting an optimal observable certificate for an analysis inequality changes neither the NS policy nor its actual law.

## 3. Actual low-coefficient occupation

Let 0≤d_k≤1 be an original prequery function, zero except at counted internal nonbridge queries before a stop no later than T. In particular d_k=m_kb_F,k with the original predictable mask m and the already integrated unsigned b_F=𝒜_F/r is allowed. Keep all original auxiliary-filter definitions; this proof uses only their resulting predictable bound.

For every real n≥0, CS8 and the original clock give
\[
 \boxed{\quad
 E_Q\sum_{k<T}w(z_k)d_k
 1_{\{h_{0,k}+v_{2,k}>a_tn\}}
 \le\Delta_{\rm deg}E_Q[M_w1_{\{U>n\}}].
 \quad}
 \tag{CS9}
\]
Indeed each indicated node on an actual realization implies U>n. The same complete U works for all its queries. Bound the masked sum by the original whole clock on that event. No conditional-expectation substitution of a future indicator is needed. The statement first holds for bounded horizons and then for the full nonnegative sum.

Each of {κ₀*<t^n}, {g₂<t^n}, and their union is contained in the CS9 event. Consequently each has the same bound, and the union costs no additional factor two. Cauchy–Schwarz and CS5 also give the finite-source bound
\[
 \Delta_{\rm deg}E_Q[M_w1_{\{U>n\}}]
 \le\Delta_{\rm deg}\sqrt{60/c}\,F_*\sqrt{Q(U>n)}.
 \tag{CS10}
\]
For the actual full critical Gaussian, n=Lλ_R and CS5 yield
\[
 \frac1{\lambda_R}E_{Q_R}\sum_{k<T}w_R(z_k)d_k
 1_{\{h_{0,k}+v_{2,k}>a_tL\lambda_R\}}
 \le
 \Delta_{\rm deg}\sqrt{60/c_R}
 \sqrt{\min\{1,(2\delta_R+C_*L^{-1/2})/c_R\}},
 \qquad L\ge16 .
 \tag{CS11}
\]
This is an all-real upper bound, with exactly the old source and root normalization. On any actually available δ-collapse family R_j→∞, it pays the displayed logarithmic-loss tail in the order lim L→∞ after limsup j→∞. It neither creates that family nor changes its relation to any H-family.

To compare with SC's retained connection certificate, put s=g_B(A₁), r=g_B(A₁△xy)/s and Z=r/(cG_G(x,y)). Impose its same original flags Z≤M and G_H(x,y)≥ρG_G(x,y), and put η=min{1,ρ/(cM)}, with M>0 and 0<ρ≤1. Use the minimum-length vacuum certificate in SC14, while leaving the two optional nonvacuum certificates as defined there. Then γ≥ηκ₀*. Therefore
\[
 \{\gamma<\eta e^{-a_tL\lambda_R}\}
 \subset\{\kappa_0^*<e^{-a_tL\lambda_R}\},
 \tag{CS12}
\]
and its original masked occupation obeys CS11. This uses fixed M,ρ and the actual c_R; η_R is bounded away from zero when those flags are fixed. Without those flags, CS9–11 still control κ₀* and g₂, but no lower bound for G_B/r is supplied. The two nonvacuum coefficients are not individually bounded by CS8.

## 4. What is not paid by this logarithmic tail

When a fixed ε satisfies 0<ε<η, the inclusion for {γ<ε} uses n=log(η/ε)/a_t of order one, not order Lλ_R. For ε≥η it supplies no positive cutoff. In either case CS11 gives no vanishing normalized bound for a fixed-ε bad sector. It does not prove tightness of h₀ at an unscaled order-one level or even an ordinary moment bound for U. The cost still uses w_R(z_k); an unweighted or larger polynomial origin cost cannot be substituted.

The limitation can be made explicit without an artificial probabilistic counterexample. Define the already finite weighted root tail
\[
 \mathcal R(n)=\Delta_{\rm deg}E_Q[M_w1_{\{U>n\}}].
\]
On the original flags, let O(m)=E_QΣ_{k<T}w(z_k)d_k1_{s_k<t^m}, where s_k=g_{B_k}(A₁,k). Split by κ₀*≥t^n. On this sector the old RSO13/SC comparison gives ζ≥ηt^n and hence a bound η^-1t^-n𝓡(m); on its complement CS9 gives 𝓡(n). Thus
\[
 O(m)\le\eta^{-1}t^{-n}\mathcal R(m)+\mathcal R(n).
 \tag{CS13}
\]
This is recorded as a direct combination of the old connection-weighted estimate and CS9, not as a second new payment theorem. To use the collapse-conditioned vanishing tail for 𝓡(n)/λ, its available range has n/λ large; the first coefficient then grows exponentially in n. The existing power tail in m/λ and fixed-scale δ term give no uniform cancellation of this factor. No rate relating δ, λ and certificate loss is proved here. Failure of this majorant to close the bound is not a proof that the actual unweighted or inverse-source cost diverges.

In particular, neither integrating a positive inverse power of κ₀* or g₂ nor the original positive inverse power of s is justified by CS11. The first projected source still has its old target-connection obstruction. No lower frequency of a fixed-coefficient good sector, physical odd-spin positive capture, Binder floor, or comparison between proper Q and MI's four independent currents follows.

## 5. Critical passage, collisions and formation record

First fix the physical marks, a positive-mass finite original prefix and its actual permitted CP core. The critical rooted-current contract used and reviewed in RSO §6 supplies almost-sure finite components for the two fixed-finite-source currents after the finitely many queried deletions. Its construction uses fixed finite parity tilts, finite edge changes and the critical double-vacuum finite-component input, with no uniform source-scale rate. Restricting the actual second current to a piece or to B preserves this finiteness. Hence both component-parity steps in the proof of CS6 remain valid on the actual infinite law, even if a selected piece or B is infinite.

Only existence of a finite join is inferred from these currents. Select the minimum length and tie-breaking enumeration directly on the countable original prefix space. No discontinuous minimizer is passed through an unspecified finite-box limit, and no certificate depends on an unobserved future answer. The second-current source is exactly the projected nominal A₂ because only the first color carries the target shift.

For an empty A₂, the empty join has d₂=h₀=v₂=0, g₂=κ₀*=1. If a=b the nominal experiment has no queries; if x=y the original response cost is zero. Zero-weight atoms are absent, physical collisions remain ordered, and parity cancellation only removes source sites. Every counted overshoot and excluded target-separation answer keeps the convention of Section 1. Genuine CP attachments, not arbitrary optional erasure or a changed core policy, are essential to the stated source law.

Prove CS9 on bounded original horizons, then use nonnegative convergence. At each fixed real Gaussian width R, restore the entire summable four-mark Q mixture with its unchanged V_R,c_R; source cutoffs and their fourth-moment normalizers are those of RSO/RM. The root moment gives the required finite weighted bounds. Only afterward vary R or take the displayed same-family limits. No absolute infinite partition quotient, terminal reciprocal UI, finite unweighted lifetime, new covariance exponent or uniform volume rate is inserted.

SC's exact union-support comparison and RSO's original roots, projected-source mechanism and clock remain credited inputs. The new step is applying the unshifted second-current component parity to a prequery minimum join without the target connection event, and paying its joint logarithmic certificate/source loss through that same root clock. RM provides every moment and scale-tail constant used here. This is a scoped successor, not an exhaustive priority claim.

The author wrote OQ and has the recorded prior source-read/review roles, but is not RM's nonauthor reviewer; the separate role clarification accompanying the frozen preparation corrects the imprecise earlier wording. Root supplied the research question and received progress notices, without a proof step. No external source, mathematical program, numerical/symbolic experiment, enumeration or received helper was used. Old freezes and repository/remote objects remain unchanged. A complete independent review is still required. The original three-dimensional non-Gaussian conformal scaling-limit goal remains OPEN.
