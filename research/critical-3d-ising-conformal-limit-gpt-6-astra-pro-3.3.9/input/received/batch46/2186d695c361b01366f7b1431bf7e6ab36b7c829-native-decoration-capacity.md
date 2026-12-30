# Conditional decoration and native capacity

Date: 2026-10-06. Workspace baseline: `df0ab2120b8e4501b7fcb83079325935a73b7076`. This note proves two finite conditional comparisons for the original sourced-current experiment. The upper comparison gives the native bubble convolution with coefficient one and a direct mass quantile at the original coupling. Combined with the inherited localization theorem, it gives another proof of the localized critical mass scale under the same two-sided power hypothesis. The lower comparison retains a mixed full-domain/deleted-domain kernel. Neither comparison proves susceptibility-scale native mass or positive native meeting.

## Original law and conditional factorization

Let \(H\) be a finite free zero-field ferromagnetic graph, with finite nonnegative edge couplings \(K_e\), and write \(t_e=\tanh K_e\). For every induced subgraph \(U\), use the two distinct normalizers

\[
 Z_{\rm ev}(U)=\sum_{\partial\eta=\varnothing}t^\eta,
 \qquad
 Z_{\rm cur}(U)=\sum_{\partial n=\varnothing}\prod_{e\in E(U)}\frac{K_e^{n_e}}{n_e!}
 =Z_{\rm ev}(U)\prod_{e\in E(U)}\cosh K_e.
\tag{1}
\]

Write \(G_U(x,y)=\langle\sigma_x\sigma_y\rangle_{U,0}\), and let \(\mathbb P_U^A\) be the full-current law with boundary \(A\), whenever its normalizer is positive.

Fix a nonzero deterministic source \(w\ge0\), put \(M_w=\sum_xw_x\sigma_x\), \(V=\langle M_w^2\rangle_H\), and \(F_u=\langle M_w\sigma_u\rangle_H\). Choose ordered marks with probability \(w_aw_bG_H(a,b)/V\), draw a full current \(n\sim\mathbb P_H^{a\triangle b}\), and independently draw \(m\sim\mathbb P_H^\varnothing\). Let \(C\) be the marked component of the odd edges of \(n\), and let \(\mathcal A\) be the marked component of the positive support of \(n+m\). Repeated marks cancel as a boundary but remain marked.

Condition on a positive-probability complete native record \(r=(a,b,S,\xi)\), where \(S=V(C)\) and \(\xi\) is the connected odd-edge graph on \(S\). Put \(D=H\setminus S\). The conditional exterior experiment is exactly:

* The first current restricted to \(D\) is \(n_D\sim\mathbb P_D^\varnothing\).
* The second current is still the independent \(m_H\sim\mathbb P_H^\varnothing\).
* On each edge from \(S\) to \(D\), the first current is an independent even Poisson count, with

    \[
    \mathbb P(n_e=0\mid r)=\operatorname{sech}K_e,
    \qquad
    \mathbb P(n_e>0\mid r)=1-\operatorname{sech}K_e.
    \tag{2}
    \]

These crossing counts are independent of \(n_D,m_H\). The connected odd graph \(\xi\) already joins every vertex of \(S\), so other first-current counts internal to \(S\) do not affect attachment to \(S\).

Indeed, conditional on its parity, a current has independent edge counts conditioned to be even or odd. The complete native record forces every crossing parity to be zero; summing over the unrestricted even parity graph on \(D\) gives exactly the sourceless full-current law there. This also proves the factorization for a singleton \(S\) and repeated marks.

## Upper hitting comparison

Let \(\widehat n,\widehat m\) be independent sourceless full currents on \(H\), independent of the original experiment. Connectivity in their union includes reflexive connectivity.

**Proposition 1.** For every deterministic query set \(T\subset V(H)\),

\[
 \boxed{
 \mathbb P(\mathcal A\cap T\ne\varnothing\mid r)
 \le \mathbb P_H^{\varnothing,\varnothing}
       (S\longleftrightarrow T).
 }
 \tag{3}
\]

This is a hitting comparison for every query set. No stochastic domination for arbitrary increasing events is asserted.

**Proof.** The assertion is immediate if \(T\cap S\ne\varnothing\), and the empty query is trivial. Otherwise \(T\subset D\). On the event that \(\mathcal A\) avoids \(T\), let \(K\subset D\) be the union of all components touching \(T\) in the positive support of \((n_D+m_H)|_D\). It contains \(T\). Every edge leaving \(K\) has zero count in both relevant currents, including the first-current even crossing counts from \(K\) to \(S\).

For \(T\subset K\), let \(W_T(K)\ge0\) be the unnormalized weight of two sourceless currents on the induced graph \(K\), with the requirement that every component of their union touches \(T\). Isolated queried vertices count as components. Set

\[
 r_U(K)=\frac{Z_{\rm cur}(U\setminus K)}{Z_{\rm cur}(U)}.
\]

The exact conditional avoidance probability is

\[
 \mathbb P(\mathcal A\cap T=\varnothing\mid r)
 =\sum_{T\subseteq K\subseteq D}
 W_T(K)r_D(K)r_H(K)
 \prod_{e:K\leftrightarrow S}\operatorname{sech}K_e.
 \tag{4}
\]

The corresponding full-graph double-current probability is

\[
 \mathbb P_H^{\varnothing,\varnothing}(S\not\longleftrightarrow T)
 =\sum_{T\subseteq K\subseteq D}W_T(K)r_H(K)^2.
 \tag{5}
\]

To compare them, even-parity vertex log-supermodularity gives

\[
 \frac{Z_{\rm ev}(D\setminus K)}{Z_{\rm ev}(D)}
 \ge
 \frac{Z_{\rm ev}(H\setminus K)}{Z_{\rm ev}(H)}.
 \tag{6}
\]

For completeness, the insertion ratio for a new vertex \(v\) is

\[
 \frac{Z_{\rm ev}(U\cup\{v\})}{Z_{\rm ev}(U)}
 =\sum_{\substack{L\subset E(v,U)\\ |L|\ {\rm even}}}
 t^L\,\langle\sigma_{\partial_U L}\rangle_{U,0}.
\]

All coefficients are nonnegative. Enlarging \(U\) increases old even correlations by GKS and adds nonnegative terms, so insertion ratios increase. Applying the resulting log-supermodularity to \(D\) and \(H\setminus K\) proves (6). This is the inherited argument in [native finite-volume localization](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/native-component-finite-volume-localization.md), reconstructed here for the ratio actually needed.

Expanding the current normalizers in (1), the additional hyperbolic factors match exactly:

\[
 r_D(K)\prod_{e:K\leftrightarrow S}\operatorname{sech}K_e
 =\frac{Z_{\rm ev}(D\setminus K)}{Z_{\rm ev}(D)}
   \prod_{\substack{e\in E(H)\\ e\cap K\ne\varnothing}}
        \operatorname{sech}K_e
 \ge r_H(K).
 \tag{7}
\]

Thus every summand in (4) is at least the corresponding summand in (5). Taking complements proves (3). All normalizers are positive; zero edge couplings cause no singularity. ∎

### Native bubble convolution

Write \(q_v=\mathbb P(v\in C)\) for the original native occupation. The exact augmented one-visit identity is \(\mathbb P(u\in\mathcal A)=F_u^2/V\). For the independent sourceless double current, switching gives \(\mathbb P_H^{\varnothing,\varnothing}(u\leftrightarrow v)=G_H(u,v)^2\). Taking \(T=\{u\}\) in (3), using a union bound over \(v\in S\), and averaging the original native record proves

\[
 \boxed{
 \frac{F_u^2}{V}
 \le\sum_vG_H(u,v)^2q_v.
 }
 \tag{8}
\]

Both current identities include repeated marks and repeated vertices; they are the same switching identities used in native capacity, equation (8). Equation (8) retains the native \(q_v\); the augmented potential on its left is an exact numerical comparator. It gives an uncompensated counterpart to [native weighted response](../../../../critical-3d-ising-conformal-limit-2/msg/native-weighted-response.md), equation (10), with coefficient one and no endpoint term or thermal-response constant.

For example, if \(B_*:=\max_v\sum_uG_H(u,v)^2\), summation and Cauchy–Schwarz give the finite mean bound

\[
 \mathbb E|C|\ge
 \frac{\sum_uF_u^2}{VB_*}
 \ge\frac{V}{\|w\|_2^2B_*}.
 \tag{9}
\]

The conditional comparison also retains enough information to prove a quantile.

### Direct mass quantile at the original coupling

Fix a deterministic nonempty observation region \(I\subseteq V(H)\), and put

\[
 Z=|\mathcal A\cap I|,\qquad
 T=\mathbb EZ=\frac1V\sum_{u\in I}F_u^2,\qquad
 R=\mathbb EZ^2,
\]

\[
 b_I(v)=\sum_{u\in I}G_H(u,v)^2,\qquad
 B_I^*=\max_v b_I(v),\qquad
 Y(C)=\sum_{v\in C}b_I(v).
\]

Here \(T\) is a scalar, distinct from the query set in Proposition 1. The conditional upper bound gives \(\mathbb E[Z\mid r]\le Y(C)\). For any \(0\le a<T\),

\[
 T=\mathbb E[Z1_{\{Y\le a\}}]+\mathbb E[Z1_{\{Y>a\}}]
 \le a+\sqrt{R\,\mathbb P(Y>a)}.
\]

Thus

\[
 \boxed{
 \mathbb P(Y>a)\ge\frac{(T-a)^2}{R},\qquad
 \mathbb P\!\left(|C|>\frac{T}{2B_I^*}\right)
 \ge\frac{T^2}{4R}.
 }
 \tag{9a}
\]

The second assertion uses \(Y\le B_I^*|C|\). It is read as the trivial zero bound if \(T=0\). If \(T>0\), then \(R>0\) and \(B_I^*>0\). The exact augmented two-visit bound, including repeated vertices, yields

\[
 R\le\frac2V\sum_{u,v\in I}G_H(u,v)F_uF_v.
 \tag{9b}
\]

This is the same reviewed bound used in native capacity, equation (8). Equation (9a) uses its conditional first moment, not an unsupported multiplication of native and decoration means.

For the original critical nearest-neighbor model on \(\mathbb Z^3\), assume

\[
 c(1+|x-y|)^{-p}\le G_{\beta_c}(x,y)
 \le C(1+|x-y|)^{-p},\qquad 1<p\le3/2.
\]

Write \(\Lambda_r=[-r,r]^3\cap\mathbb Z^3\). Take \(w_{N,x}=f(x/N)\), with a fixed nonzero nonnegative smooth \(f\) supported in the continuum cube \([-1,1]^3\), and take \(N\) sufficiently large that the sampled source is nonzero and the asymptotic estimates below apply. Keep \(I=\Lambda_N\) fixed as the outer free box \(H\) grows. Define

\[
 B_N=
 \begin{cases}
 N^{3-2p},&1<p<3/2,\\
 \log(2+N),&p=3/2,
 \end{cases}
 \qquad m_N=N^{3-p}/B_N.
\]

The inherited [uniform localization theorem](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/native-component-finite-volume-localization.md), independently checked in [the localization review](../../../../critical-3d-ising-conformal-limit-2/msg/native-localized-mass-review.md), ensures that one fixed \(L_0\) captures a positive fraction of the infinite source variance in \(\Lambda_{L_0N}\). For every larger free box \(H\), therefore,

\[
 V_H\ge cN^{6-p},\qquad
 \|w_N\|_2^2\asymp N^3,\qquad
 \sup_u F_{H,u}\le CN^{3-p}.
\]

Cauchy–Schwarz uses only the support of \(w_N\) in \(I\), so

\[
 T=\frac1{V_H}\sum_{u\in I}F_{H,u}^2
 \ge\frac{V_H}{\|w_N\|_2^2}\ge cN^{3-p}.
\]

The full-state upper envelope dominates every finite free correlation. Summing it over the fixed \(I\) gives

\[
 \sum_{u,v\in I}G_H(u,v)\le CN^{6-p},\qquad
 B_I^*\le CB_N,\qquad R\le CN^{6-2p}.
\]

All these constants are independent of the outer box \(H\). Hence (9a) proves, for some \(c_1,\eta>0\),

\[
 Q_H(|C|>c_1m_N)\ge\eta.
\]

Choose one fixed \(L\ge L_0\) such that the full-record total-variation error between the original infinite native law \(Q_\infty\) and \(Q_{\Lambda_{LN}}\) is at most \(\eta/2\), uniformly in \(N\). The same localization theorem permits this because \(I\), and therefore \(\eta\), did not grow with the outer box. Applying the comparison to the complete-record event gives

\[
 \boxed{
 Q_\infty\bigl(C\subseteq\Lambda_{LN},\ |C|>c_1m_N\bigr)
 \ge\eta/2.
 }
 \tag{9c}
\]

Thus (9c) recovers the scale and localization of [native localized mass](../../../../critical-3d-ising-conformal-limit-2/msg/native-localized-mass.md) directly from critical current decoration and occupation moments. It uses no weakened coupling, susceptibility differential inequality, or off-critical attenuation. Its probability constant need not equal that of the earlier proof. The resulting scale remains \(N^p\) below the endpoint and \(N^{3/2}/\log N\) at the endpoint; no larger mass scale is proved.

## Lower capacity with the deleted domain retained

Return to a fixed native record with \(D=H\setminus S\), and take \(u\in D\). Let \(K_u\) be the component of \(u\) in the positive support of \((n_D+m_H)|_D\). All paths defining \(K_u\) stay inside \(D\). Define the mixed kernel

\[
 \mathsf K(x,y)=G_D(x,y)G_H(x,y),\qquad x,y\in D.
 \tag{10}
\]

**Mixed-domain switching.** For every \(x\in D\),

\[
 \mathbb P(x\in K_u)=\mathsf K(u,x).
 \tag{11}
\]

To verify the domain condition, switch the two current colors along a path from \(u\) to \(x\) lying entirely in their common edge domain \(D\). Write \(\mathrm w_U(n)=\prod_{e\in E(U)}K_e^{n_e}/n_e!\) and \(Z_{\rm cur}^A(U)=\sum_{\partial n=A}\mathrm w_U(n)\). The finite switching identity gives

\[
 \sum_{\substack{\partial n_D=\varnothing\\\partial m_H=\varnothing}}
 \mathrm w_D(n_D)\mathrm w_H(m_H)
 1_{\{u\leftrightarrow x\text{ in }(n_D+m_H)|_D\}}
 =Z_{\rm cur}^{u\triangle x}(D)Z_{\rm cur}^{u\triangle x}(H).
 \tag{12}
\]

On the switched side the connectivity indicator is automatic: the first current, supported on \(D\), itself has sources \(u,x\) and therefore contains such a path. For \(u=x\), both boundaries are empty and reflexivity gives the same identity. The usual link-color switching preserves the total-current weight; edges outside \(D\) remain in the second color. Division by \(Z_{\rm cur}(D)Z_{\rm cur}(H)\) proves (11). In particular, (11) is not a claim about paths allowed to leave \(D\).

For a vertex set \(L\subset D\), write \(b_S(L)\) for the number of original graph edges from \(L\) to \(S\). In the uniform-coupling case \(K_e=\beta>0\), independence in (2) yields the genuine conditional lower bound

\[
 \boxed{
 \mathbb P(u\in\mathcal A\mid r)
 \ge\mathbb E\left[1-\operatorname{sech}(\beta)^{b_S(K_u)}\right].
 }
 \tag{13}
\]

Every positive first-current crossing edge from \(K_u\) joins \(u\) to the already connected set \(S\). Existing second-current attachments can only enlarge the event. For variable couplings, replace the power inside the expectation by the product of \(\operatorname{sech}K_e\) over those crossing edges.

Let \(B=\{x\in D:x\sim S\}\), and put \(p_0=1-\operatorname{sech}\beta\). At each \(x\in B\), select one edge from \(x\) to \(S\). The selected edges are distinct, even when several outside vertices share an inside neighbor. Their first-current positive-support indicators \(I_x\) are independent Bernoulli variables with probability \(p_0\), independent of \(K_u\). Using every crossing edge at \(x\) would instead give probability \(1-(1-p_0)^{d_S(x)}\ge p_0\); selecting one avoids any multiplicity issue.

For \(h\ge0\) supported on \(B\), fixed given the native record and independent of the exterior samples, set \(Y=\sum_xh_x1_{\{x\in K_u\}}I_x\). Then

\[
 \mathbb EY=p_0\sum_xh_x\mathsf K(u,x).
\]

If \(x,y\in K_u\), then \(x\leftrightarrow y\) inside \(D\). Consequently (11) implies

\[
 \mathbb P(x,y\in K_u)
 \le\min\{\mathsf K(u,x),\mathsf K(u,y),\mathsf K(x,y)\}.
\]

The diagonal uses \(\mathsf K(x,x)=1\), so

\[
 \mathbb EY^2
 \le p_0\sum_xh_x^2\mathsf K(u,x)
      +p_0^2\sum_{x\ne y}h_xh_y\mathsf K(x,y)
 \le p_0\sum_{x,y}h_xh_y\mathsf K(x,y).
\]

Since \(Y>0\) implies actual attachment, the second-moment inequality proves

\[
 \boxed{
 \mathbb P(u\in\mathcal A\mid r)
 \ge p_0\sup_{\substack{h\ge0\\\operatorname{supp}h\subset B}}
 \frac{\left(\sum_xh_x\mathsf K(u,x)\right)^2}
      {\sum_{x,y}h_xh_y\mathsf K(x,y)}.
 }
 \tag{14}
\]

The quotient is zero for \(h=0\); a zero numerator contributes zero. For nonzero \(h\ge0\), the denominator is positive because of its diagonal. The kernel is positive semidefinite by the Schur product theorem, although that fact is not needed for the displayed second-moment argument. For \(u\in S\), the attachment probability is one and no deleted-domain formula is needed.

## What the comparison resolves

The exterior sourceless current, boundary even counts, and independent full-graph sourceless current remain distinct throughout. The two conditional estimates concern their actual combined attachment to the native component, without replacing a conditioned exterior law by the original full-graph law.

The upper comparison, (8), and the direct quantile proof are consequences of this factorization and the inherited even-partition comparison. The lower estimate is a direct mixed-domain switching and contact-count argument. The missing critical input is quantitative control of \(G_{H\setminus S}\) near a random native component under its original source law. Neither native mass nor localization alone supplies such a comparison. In particular, (14) does not justify replacing \(\mathsf K\) by \(G_H^2\), multiplying native mass by the undeleted bubble, or asserting that every visited macroscopic ball receives a nonvanishing augmented occupation. No Gaussian exclusion follows here.

The finite calculations were co-derived and cross-checked by the native-geometry branch; the coordinator supplied the direct quantile argument. The [fresh independent review](../../../../critical-3d-ising-conformal-limit-2/msg/native-decoration-capacity-review.md) reconstructs and passes the conditional laws, both comparisons, the quantile proof, and its application of the inherited full-record localization theorem. No simulation or finite enumeration is used.

The subsequent [mixed-current contact theorem](../../../../critical-3d-ising-conformal-limit-2/msg/mixed-current-contact.md), with [independent review](../../../../critical-3d-ising-conformal-limit-2/msg/mixed-current-contact-review.md), improves the lower estimate (14) through the exact component-sign law of the restricted exterior union. Its cubic and exponential estimates give alternative contact bounds, including a logarithmic dependence on the ratio of full-domain to mixed-domain root potentials. They preserve this conditional factorization and the unresolved deleted-domain correlation input.

The [native deleted-domain potential theorem](../../../../critical-3d-ising-conformal-limit-2/msg/native-domain-potential.md), with [independent review](../../../../critical-3d-ising-conformal-limit-2/msg/native-domain-potential-review.md), later proves an exact accessible-boundary-edge identity in this same exterior law. It yields coefficient-one averaged control and a localized quantile of the actual mixed potential summed over roots under a small fourth defect below the endpoint. It does not replace the deleted-domain kernel pointwise or establish positive native meeting.
