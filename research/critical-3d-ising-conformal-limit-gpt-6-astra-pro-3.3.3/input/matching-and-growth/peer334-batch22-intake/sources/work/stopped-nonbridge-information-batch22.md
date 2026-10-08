# A stopped likelihood and nonbridge entropy account — version 2

2026-10-08 UTC. Contributor audit_native, Ising 3.3.4. **Author-frozen version 2, prepared for independent review; not yet independently passed and not a repository manuscript.** Version 1 is preserved byte for byte in `next-batch-native-nonbridge-likelihood-v1.md`; the original scratch path is also unchanged. All batch21 artifacts remain frozen. No other unit is modified. This note does not prove a positive fourth-deficit floor.

The question is whether the actual first-separation cut measure can pay \(a=r_s/b\) on the retained batch21 region: the same H scales, four physical marks macroscopically separated in a fixed source-sized window, bounded initial prior factors, and predictable Gaussian query clock at most \(s\lambda_R\).

## 1. Two complete probability laws on a common stopped-prefix space

For the finite algebra, the initial graph \(G\) is a **connected free box of the nearest-neighbor cubic lattice**, with finite positive coupling \(J\); the critical passage uses the original infinite cubic lattice at \(J=\beta_c\). All source weights are retained after deletions. Connectedness of the initial graph is substantive: every initial two-point correlation is strictly positive. The two-pair prior used below need not dominate the four-source prior on an arbitrary initially disconnected graph, so that broader assertion is not made. The actual residual graphs \(H_k\) may be disconnected.

Write \(g_H(S)=\langle\prod_{z\in S}\sigma_z\rangle_H\), \(G_H(x,y)=g_H(x\triangle y)\), and use symmetric difference for repeated source labels while retaining all four physical marks. For a nonnegative nonzero source \(w\), set
\[
 X_w=\sum_xw_x\sigma_x,\qquad
 V=\langle X_w^2\rangle_G,\qquad
 \delta=\frac{-\kappa_{4,G}(X_w)}{2V^2},\qquad
 \pi_{xy}=\frac{w_xw_yG_G(x,y)}{V}.
\]
The zero-field ferromagnetic Lebowitz bound and \(\langle X_w^4\rangle\ge V^2\) give \(0\le\delta\le1\), hence \(1\le3-2\delta\le3\). Finite sources are used in finite boxes. At each fixed real Gaussian width on the original infinite lattice, \(w\in\ell^1\), so all displayed source sums converge absolutely. Zero source coefficients have zero prior mass and are omitted when taking density ratios; no strict positivity of every coefficient is required for the finite identities.

Use the existing original NS law \(\mu\) with physical pair \((a,b)\sim\pi\), currents with boundaries \((a\triangle b,0)\), and full Gaussian source. Independently sample an ordered target pair \((x,y)\sim\pi\). This forms a probability law \(P\). The target pair is used only as an independent indexing device to express the original cut measure; it does not replace the generating physical pair.

Initially the four marks have probability \(P_0=\pi_{ab}\otimes\pi_{xy}\). Let
\[
 c=3-2\delta,\qquad
 \chi_4(a,b,x,y)=w_aw_bw_xw_y\,g(abxy)/V^2.
\]
For comparison only, \(Q\) samples marks from \(\chi_4/c\) and takes the genuine changed-current kernel with boundaries \((a\triangle b\triangle x\triangle y,0)\). It runs the same nominal \((a\triangle b,0)\) query policy.

Both experiments use the following common stopping rule on observed prefixes. At a prefix:

1. If both nominal sources are empty, stop normally.
2. Otherwise determine the next edge from the original fixed policy. If deleting it would separate \(x,y\) in the actual remaining graph, stop **before revealing that edge**.
3. Otherwise reveal its two parities and continue.

Call the stopping time \(T\), and call case 2 the event \(E_{\rm sep}\). The next edge and its separation property are predictable from the feasible prefix and four retained marks. This does not observe the originally forbidden answer.

Before \(T\), original and shifted source feasibility agree: \(x,y\) lie in the same component before and after the next deletion. Consequently toggling \(x\triangle y\) does not alter componentwise source parity on any possible branch. Both laws use the same feasible branch support up to this stopping rule. Under \(P\), \(T\le\tau\). Under \(Q\), the rule stops no later than the existing KS killed/normal lifetime. Thus \(T<\infty\) almost surely at each fixed Gaussian width by the inherited fixed-source theorem.

For the original residual source \(S_{1,k}\) and graph \(H_k\), put
\[
 r_k^{xy}=\frac{g_{H_k}(S_{1,k}\triangle x\triangle y)}
                  {g_{H_k}(S_{1,k})},\qquad
 b=G_G(x,y).
\]
Before and at this stopped prefix, both source sectors are feasible, so \(0<r_k^{xy}<\infty\). Direct prefix partition cancellation gives
\[
 Z_{k\wedge T}:=\frac{dQ|_{\mathcal F_{k\wedge T}}}
                     {dP|_{\mathcal F_{k\wedge T}}}
  =\frac{r_{k\wedge T}^{xy}}{c\,b},\qquad
 Z_0=\frac{g(abxy)}{cG_{ab}G_{xy}}.
 \tag{N1}
\]
The filtration retains the four marks, the actually observed parity prefix, and whether the common stopping rule has fired. The constant \(c\) is the normalization of \(\chi_4\); \(b\) arises from the independently sampled target prior in \(P\).

For the terminal stopped-prefix space the same identity holds:
\[
 dQ_T=Z_T\,dP_T.
 \tag{N2}
\]
This can be established directly by summing the countably many finite terminal cylinders, since both stopping times are almost surely finite. It is a genuine probability likelihood, not the killed supermartingale that drops the forbidden mass after revealing the final edge. In particular \(Z_{k\wedge T}=E_P[Z_T\mid\mathcal F_{k\wedge T}]\), and the likelihood martingale is uniformly integrable at every fixed source width. No scale-uniform terminal moment is implied.

On normal stopping, \(r_T^{xy}=G_{H_\tau}(x,y)\). On first separation, \(r_T^{xy}=r_s^{xy}\) is exactly the original SRB response ratio before the queried bridge.

## 2. Exact cut and response restrictions

Define the cut measure on the original records with distinguished first-separated target pairs:
\[
 L(f)=\frac1V E_\mu\sum_{x,y:s<\infty}w_xw_y b^{xy} f.
\]
Its total mass is
\[
 d_{\rm cut}:=L(1)=P_T(E_{\rm sep})\le l\le\delta.
 \tag{N3}
\]
The inequality is the original full-G cut account; \(d_{\rm cut}\) need not equal \(l=E_\mu(1-V_{H_\tau}/V)\).

The original response measure is
\[
 K(f)=\frac1V E_\mu\sum_{x,y:s<\infty}w_xw_y r_s^{xy} f,
 \qquad K(1)=m=2-2\delta+l.
\]
For any predictable stopped-prefix function, N2 gives
\[
 K(f)=c\,E_{Q_T}[1_{E_{\rm sep}}f],
 \qquad
 dK=a\,dL,\quad a=\frac{r_s^{xy}}{b^{xy}},
 \quad Q_T(E_{\rm sep})=\frac mc.
 \tag{N4}
\]
These are identities on the stopped prefixes. They do not identify changed-source completions with the original completed NS record.

As a normalization check, the \(P\)-weighted normal terminal part of \(a_T=r_T/b\) is
\[
 E_P[a_T;E_{\rm sep}^c]
 =E_\mu V_{H_\tau}(w)/V=1-l.
\]
Separated targets have zero terminal covariance, so including them in the covariance sum does not change it. Hence
\[
 E_P a_T=m+1-l=c,
\]
as N1--N2 require.

If \(m>0\), then \(d_{\rm cut}>0\), because \(Q_T\ll P_T\) and N4. The case \(m=0\) has no positive response target here. For \(\delta\le1/2\), \(m\ge1\).

## 3. Initial likelihood moments are paid

On the same H family as frozen SL/PR, the four-source density relative to \(\nu_4=\rho^{\otimes4}\) is
\[
 D_4=\frac{d\chi_4}{d\nu_4}.
\]
SL proves \(E_{\nu_4}D_4^q\le C_q\) for every \(1<q<2\). The reciprocal product
\[
 U=t_{ab}t_{xy}=\frac{d\nu_4}{dP_0}
\]
has every fixed positive moment under \(\nu_4\), since
\(E_{\nu_2}t^s=E_\pi t^{s+1}\).

For \(1<p<2\), choose \(\alpha>1\) with \(p\alpha<2\), and let \(\alpha'\) be conjugate. Then
\[
 E_{P_0}Z_0^p
 =c^{-p}E_{\nu_4}(D_4^pU^{p-1})
 \le c^{-p}
 (E_{\nu_4}D_4^{p\alpha})^{1/\alpha}
 (E_{\nu_4}U^{(p-1)\alpha'})^{1/\alpha'}
 \le C_p.
 \tag{N5}
\]
Thus \(D(Q_0\Vert P_0)\le(p-1)^{-1}\log C_p\) uniformly on these H scales. This is not a terminal Doob \(L^p\) estimate: Jensen goes in the opposite direction for a martingale known only at its initial time.

The newer PRW result mentioned by the coordinator has not been read here and is not an input. The older frozen PR/SL estimates already suffice for N5.

## 4. All new likelihood growth occurs at nonbridge queries

Consider a query at \(k<T\). Its color-2 parity kernel is the same under \(P\) and \(Q\). If the queried edge is a bridge of the current remaining graph, it does not separate \(x,y\), by the definition of \(T\). Both target labels are on one side. Toggling them leaves the source parity on each bridge side unchanged. The color-1 parity is therefore forced to the same value under the two laws. Thus the entire two-color one-step kernels coincide and
\[
 Z_{k+1}=Z_k,\qquad
 D(Q(\text{answer}\mid\mathcal F_k)
     \Vert P(\text{answer}\mid\mathcal F_k))=0.
 \tag{N6}
\]
This includes arbitrary residual sources, not only the initially two-point one.

If the edge is not a bridge, both color-1 parities are feasible and have positive probability. In a finite graph let \(H'=H_k-e\), let \(\mathcal Z\) be the parity-current partition with edge weight \(t=\tanh\beta_c\), and abbreviate
\[
 A=\mathcal Z_S(H'),\quad B=\mathcal Z_{S\triangle\partial e}(H'),
 \quad A'=\mathcal Z_{S\triangle x\triangle y}(H'),\quad
 B'=\mathcal Z_{S\triangle\partial e\triangle x\triangle y}(H').
\]
All four numbers are positive. The two Bernoulli odd probabilities are
\[
 p_k=\frac{tB}{A+tB},\qquad q_k=\frac{tB'}{A'+tB'}.
\]
The residual source ratios satisfy
\[
 r_{\rm even}=A'/A,\quad r_{\rm odd}=B'/B,\quad
 r_{\rm now}=(A'+tB')/(A+tB),
\]
and exactly
\[
 \frac{q_k}{p_k}=\frac{r_{\rm odd}}{r_{\rm now}},
 \qquad
 \frac{1-q_k}{1-p_k}=\frac{r_{\rm even}}{r_{\rm now}}.
 \tag{N7}
\]
These are likelihood identities for the real query answers, not spin-source tilts treated as probabilities. The conditional KL cost is
\[
 \mathfrak d_k
 =q_k\log(q_k/p_k)+(1-q_k)\log((1-q_k)/(1-p_k))
 \ge0.
 \tag{N8}
\]
At fixed critical source, the same statement is defined by the actual conditional parity probabilities and the already established local-density passage. One need not write an infinite partition function.

Hence the large ratio present immediately before the first-separation bridge was built entirely by earlier **nonbridge** queries. The separating bridge itself has not been revealed in N1--N8. Its forbidden answer cannot be inserted as a common-support likelihood increment.

## 5. An exact entropy production and a forced lower bound

The standard chain rule for relative entropy, applied to these two stopped probability laws, gives the extended nonnegative identity below. The chain rule and its increasing-sigma-field passage are standard mechanisms, not a novelty claim; the peer stopping-query work identified in §9 also uses a stopped query entropy decomposition for a different perturbation and law.
\[
 D(Q_T\Vert P_T)
 =D(Q_0\Vert P_0)
  +E_Q\sum_{k<T,\ e_k\text{ nonbridge}}\mathfrak d_k.
 \tag{N9}
\]
For a finite horizon this is the ordinary chain rule. Stop flags are deterministic functions of the common observed prefix, so they carry no extra conditional cost. Increasing the horizon generates the full stopped record. Monotone convergence of the nonnegative conditional costs and relative entropy along increasing sigma fields proves N9, without assuming \(E_QT<\infty\) or finite terminal entropy.

Binary data processing using N3--N4 gives
\[
 D(Q_T\Vert P_T)
 \ge \frac mc\log(1/d_{\rm cut})-\log2.
\]
Together with N5,
\[
 \boxed{
 E_Q\sum_{k<T,\ e_k\text{ nonbridge}}\mathfrak d_k
 \ge \frac mc\log(1/\delta)-C
 }
 \tag{N10}
\]
when \(0<\delta<1\) on the same H family. A negative lower bound is harmless. On a hypothetical \(\delta\to0\) branch, \(m/c\to2/3\), so the required nonbridge information production diverges at least logarithmically.

This is an actual annealed law calculation, not a rare conditional-record example. It is a lower requirement, not a paid upper bound. A uniform upper bound on N9's nonbridge production on this same H family would imply a positive deficit floor **on that H family**, and is exactly a missing type of input. Extending such a conclusion to all real Gaussian scales still requires an already proved scale-selection or transfer interface with its actual hypotheses. No assertion that H must intersect an arbitrary Gaussianizing sequence is made here, and no such intersection is added as an assumption.

## 6. The retained macro/clock region

Let \(E\subset E_{\rm sep}\) be the batch21 retained predictable region: four labels in \(Q_{MR}\), all mutual distances at least \(\epsilon R\), the next-origin-inclusive Gaussian clock at most \(s\lambda_R\), and optionally the SL18 high-amplification/small-\(gb\) restrictions. Let \(k_E=K(E)\), \(l_E=L(E)\). The batch21 result and HR22 allow fixed \(M,\epsilon,s\) so that \(k_E\) stays bounded below along a putative small-deficit H sequence; they can retain arbitrarily much of the total response.

The ratio bounds N11--N12 are asserted on **positive response events**, \(k_E>0\). Terminal absolute continuity N2--N4 then forces \(l_E>0\), because \(L(E)=0\) implies \(P_T(E)=0\), hence \(Q_T(E)=0\) and \(K(E)=0\). Since \(l_E\le\delta\), it also forces \(\delta>0\). For \(k_E=0\), these ratio formulas are not used: their left sides are zero as integrals against the zero restriction of \(K\), or, for N11, because \(a\ge0\) and \(\int_Ea\,dL=0\). This convention never evaluates \(0/0\).

In the actual fixed-source setting there is also a direct strict-positivity check. Lebowitz gives nonnegative summands in \(-\kappa_4(X_w)\), and each diagonal quadruple contributes \(2w_x^4\). Thus
\[
 \delta\ge\frac{\sum_xw_x^4}{V^2}>0
\]
for every fixed nonzero nonnegative source, including the full Gaussian at every fixed real width by absolute convergence. This has no scale-uniform positive lower bound. In an abstract \(\delta=0\) limiting law with the measure identities retained, N3--N4 would give \(L=0\) and \(K=0\); no positive \(E\) would exist. N11--N12 make no assertion involving division by \(\delta\) in that zero case.

Hölder on this **same original cut measure**, with \(k_E>0\), \(l_E>0\), and \(\delta>0\) as just established, gives, for every \(p>1\),
\[
 \boxed{
 \int_E a^p\,dL\ge
 \frac{k_E^p}{l_E^{p-1}}
 \ge k_E^p\,\delta^{1-p}.
 }
 \tag{N11}
\]
Extended moments are permitted. Thus a proposed uniform \(L^p(L)\) upper bound on this retained region is already a sufficient positive-deficit theorem; it cannot be inferred from the bounded initial moments alone.

There is a sharper attribution of the log growth. Let
\[
 a_0=\frac{g(abxy)}{G_{ab}G_{xy}}.
\]
On the retained macro sector SL16 makes \(a_0\) bounded above by a fixed constant \(C_{M,\epsilon}\) (and below by a positive constant). For the same positive-event conditions \(k_E>0\), \(l_E>0\), \(\delta>0\), since \(dK=a\,dL\), convexity on \(E\) yields
\[
 \boxed{
 \int_E\log(a/a_0)\,dK
 \ge k_E\log\frac{k_E}{C_{M,\epsilon}l_E}
 \ge k_E\log\frac{k_E}{C_{M,\epsilon}\delta}.
 }
 \tag{N12}
\]
If the positive part is infinite the assertion is extended-valued; the negative part on this finite measure is controlled by the elementary lower bound for \(u\log u\) and the bounded initial factor. The ratio \(a/a_0=Z_T/Z_0\) is the accumulated actual-history likelihood factor, which by N6--N7 changes only at nonbridge queries.

The event \(E\) is terminal-prefix measurable, not generally measurable at earlier queries. Therefore N12 is **not** identified with \(E_Q[1_E\sum\mathfrak d_k]\): conditioning on \(E\) changes earlier one-step kernels. N9 is the global entropy-production identity; N12 is the separate restricted signed-log-likelihood identity. This distinction prevents a false localized chain-rule payment.

The clock bound controls Gaussian-weighted query origins, not an unweighted number of all distant queries. Even on this clock-restricted event, N11--N12 force a large late likelihood cost if \(\delta\) is small.

## 7. Attempted payment and the precise failure

A nearest-neighbor finite-energy bound on **spins** does not bound the conditional parity probabilities \(p_k,q_k\) away from zero and one in a graph conditioned on current sources. In N7 the relevant ratio is \(B/A\) on \(H_k-e\), and arbitrary residual sources are retained. After many deletions, an alternative connection can be weak even though the queried physical coupling remains \(\beta_c\). Using an undeleted original covariance in that ratio would change the model.

The ordinary nonbridge variance losses have a paid budget, at most \(V\delta\) after averaging over the original \(\mu\) law. N9 instead averages nonlinear Bernoulli KL under the four-source stopped law \(Q\), and its local weights are residual source ratios. No comparison paying the complete quantity was obtained; section 8 below does pay a specified source-free residual sector. In particular:

- Replacing the local \(r_k\) by its initial \(a_0\) removes the martingale increments one is trying to pay.
- Applying an initial \(L^p\) bound as a terminal Doob bound reverses the direction of the martingale estimate.
- The bounded initial prior factors on the macro sector cannot absorb N12's diverging history contribution.
- A bound on query volume alone does not bound each \(\mathfrak d_k\), and its scale \(O(\lambda_R)\) is not a uniform constant even if per-query costs were bounded.
- Changed-source completion after the forbidden answer has no common original support; N1 deliberately stops before that answer.

No counterexample to an actual critical annealed upper estimate is asserted. This note does obtain an exact same-record stopped likelihood and a precise nonbridge information quantity that such an estimate would have to pay. It does not yet supply the required upper bound.

## 8. A paid source-free residual sector in the actual law

There is a concrete partial comparison with the ordinary cut budget. Fix one nonbridge query edge \(e=uv\) at an actual remaining graph \(H\), and put \(H'=H-e\), \(\gamma=G_{H'}(u,v)\in(0,1)\). In this section \(p_0\) denotes the odd parity probability for a residual vacuum current, while \(q_{xy}\) denotes the odd probability for a residual current sourced at \(x\triangle y\). For a feasible pair \(G_H(x,y)>0\), the pair is also feasible in \(H'\), since the edge is not a bridge. Let \(g=G_{H'}(x,y)\) and \(h=g_{H'}(x\triangle y\triangle u\triangle v)\). Then
\[
 p_0=\frac{t\gamma}{1+t\gamma},\qquad
 q_{xy}=\frac{th}{g+th},\qquad
 G_H(x,y)=\frac{g+th}{1+t\gamma}.
\]
GKS gives \(\gamma\le h/g\le\gamma^{-1}\), including every repeated label. Hence
\[
 q_{xy}\ge p_0,\qquad
 0\le\operatorname{logit}q_{xy}
       -\operatorname{logit}p_0
 \le2\log(1/\gamma).
 \tag{N13}
\]
The same one-bond identity gives the exact relation
\[
 \boxed{
 G_H(x,y)(q_{xy}-p_0)
 =(1-p_0)[G_H(x,y)-G_{H'}(x,y)].
 }
 \tag{N14}
\]
The ordering is important: no absolute value or response source denominator has appeared in N14.

The Bernoulli symmetrized divergence is
\[
 D(q\Vert p)+D(p\Vert q)
 =(q-p)(\operatorname{logit}q-\operatorname{logit}p).
\]
Discarding its nonnegative second term and using N13--N14 yields
\[
 G_H(x,y)D(\operatorname{Ber}q_{xy}\Vert\operatorname{Ber}p_0)
 \le 2(1-p_0)\log(1/\gamma)
       [G_H(x,y)-G_{H'}(x,y)].
 \tag{N15}
\]
Targets in different components have zero \(G_H\) and zero covariance drop and are omitted rather than assigned an undefined sourced kernel. Summing all feasible ordered pairs against \(w_xw_y\) therefore proves
\[
 \boxed{
 \sum_{x,y}w_xw_yG_H(x,y)
 D(\operatorname{Ber}q_{xy}\Vert\operatorname{Ber}p_0)
 \le2(1-p_0)\log(1/\gamma)\,\Delta_k,
 \quad \Delta_k=V_H(w)-V_{H'}(w).
 }
 \tag{N16}
\]
This is a genuine response-weighted one-step bound by the ordinary variance drop.

It applies inside the actual stopped likelihood experiment whenever the **original current's present residual source is empty**, \(S_{1,k}=\varnothing\). At such a prefix \(r_k^{xy}=G_H(x,y)\). Multiplying by the exact \(Q/P\) density in N1 cancels the original target-prior factor \(b\). For a nonbridge query, \(G_H(x,y)>0\) is exactly the surviving target-feasibility requirement; a pair now connected cannot have separated earlier because edges are only deleted. Tonelli gives the following exact expectation before applying N16:
\[
 \begin{aligned}
 &E_Q\sum_{\substack{k<T:\ S_{1,k}=\varnothing,\\
                         e_k\text{ nonbridge},\ \gamma_k\ge\eta}}
          \mathfrak d_k\\
 &\quad=\frac1{cV}E_\mu
   \sum_{\substack{k<\tau:\ S_{1,k}=\varnothing,\\
                         e_k\text{ nonbridge},\ \gamma_k\ge\eta}}
   \sum_{x,y}w_xw_yG_{H_k}(x,y)
    D(\operatorname{Ber}q_{xy,k}\Vert\operatorname{Ber}p_{0,k}).
 \end{aligned}
 \tag{N17}
\]
Here the geometry and sources on the right are from the unchanged original complete record. There is no resampling of a residual source from a new prior. The target sum arose by exact cancellation of the originally independent indexing prior. The second-color parity kernel cancels from the one-step divergence.

Consequently, for every fixed \(0<\eta<1\),
\[
 \boxed{
 E_Q\sum_{\substack{k<T:\ S_{1,k}=\varnothing,\\
                        e_k\text{ nonbridge},\ \gamma_k\ge\eta}}
         \mathfrak d_k
 \le\frac2c\log(1/\eta)\,
      E_\mu\sum_{k<\tau}\frac{\Delta_k}{V}
 =\frac2c\log(1/\eta)\,l
 \le\frac2c\log(1/\eta)\,\delta.
 }
 \tag{N18}
\]
This bound is valid at each fixed full Gaussian real width, and does not require H regularity. It is uniform in the width for a fixed anchor threshold \(\eta\). On the nearest-neighbor cubic graph, one surviving three-edge plaquette detour from \(u\) to \(v\) gives \(\gamma_k\ge t^3\) by path GKS. Thus all these source-free residual queries having such an intact detour have an \(O(\delta)\) total information budget. This is a sufficient geometric subclass, not an assertion that every query has one.

The remaining nonbridge entropy in N10 is therefore confined, up to this paid amount, to **charged original residual sources** \(S_{1,k}\ne\varnothing\), or to weak source-free anchors \(\gamma_k<\eta\). These are a decomposition of nonnegative contributions in the actual \(Q\)-average. Restricting the left side of N18 further by any event only decreases it; one must not reinterpret that restriction as a new local conditional KL.

Why the same argument does not cover a charged source is visible even in the algebraic state \(S=x\triangle y\). Its source ratio is now \(r_H^{xy}=G_H(x,y)^{-1}\); the original parity probability is \(q_{xy}\), and the shifted one is \(p_0\). The corresponding symmetrized-divergence bound has
\[
 \frac1{G_H(x,y)}
 D(\operatorname{Ber}p_0\Vert\operatorname{Ber}q_{xy})
 \le 2(1-p_0)\log(1/\gamma)
       \frac{G_H(x,y)-G_{H'}(x,y)}{G_H(x,y)^2}.
 \tag{N19}
\]
Thus the ordinary covariance drop acquires the squared inverse correlation rather than cancelling it. This is an exact permitted residual-source calculation, not an assertion about how often this state occurs in the critical annealed law. It does not refute an averaged improvement.

More generally, GKS only bounds the parity odds for every feasible residual source between \(t\gamma\) and \(t/\gamma\). It gives the crude local bound \(\mathfrak d_k\le2\log(1/\gamma_k)\), but no source-response analogue of N14 with a sign and no inverse denominator. Summing that crude bound under \(Q\) is not paid by the ordinary \(P\)-budget or by a clock of order \(\lambda_R\). The charged part and weak-anchor part remain genuine open costs.

The critical passage for N13--N18 is fixed source first. One-bond identities and GKS pass on each actually finitely deleted graph; the Gaussian target sums are absolutely convergent, and all KL-weighted sums are nonnegative. On the regular-anchor region N16 supplies the bounded total-drop majorant, so Tonelli and the inherited original single-stop budget suffice. No finite mean lifetime is required.

## 9. Provenance for this exploratory note

The mathematical sources were fully read in this session before this note: 3.3.1 HR (blob 5d28d74fb425c7f056fcde63767651c15899e00b), P25 IM (dcce50b03e3d44554820b73cd6cbe53f2b8e82dd), BI (de338be1aa1d19192a825378e0b218f2b631e655); 3.3.3 PR (b3467f8c0cd1e6358ab90ff813c07cbc6deb561c) and its full review; 3.3.5 ES (4a1be4ba84f75a622f75e97221bc2bc19768674a); own frozen SRB (be0db6d13c9b29e838c6ff83a3b2705187bcb5b6) and batch21 SL (db2694e4501e952f2ca0040b5a9801267053cbd4). Peer source pins are from dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef. SL was separately passed by root before this continuation.

Additional complete source reads, at the same fixed commit `dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef`, were:

- `research/critical-3d-ising-conformal-limit-defect/msg/stopping-query-entropy.md`, git blob `64c565ba9e538d9cc579c3ec8f3a7f9f0dd02ed4`. The whole manuscript was read. Its query experiment uses a \(\mathbb Z_4\) residue charge and a finite-window cooling perturbation; it has an exact conditional query kernel, a score martingale, and a stopped entropy chain rule with its own \(2m\tau\) budget. This is an existing stopped-query information mechanism. Its perturbation, conditional kernels and budget are different from the two-parity source-shift experiment here, so its numerical budget is not imported.
- `research/critical-3d-ising-conformal-limit-defect/msg/local-vacuum-entropy.md`, git blob `4b942ea9704db6319cfc3268d758ce9a3c2c3b76`. The whole manuscript was read. It proves a finite-support cooling vacuum entropy bound via spatial infrared estimates. It does not bound the random-history source-shift entropy in N9. No such transfer is claimed.

These were manuscript reads only: no fresh full reading of their cited primary-source ancestry, associated reviews, code or numerical output, and no rerun of their checks, is claimed. The standard relative-entropy chain rule and Bernoulli divergence identity are not presented as new results. The new contribution claimed here is limited to the original NS pre-separation probability likelihood N1--N4, its nonbridge-only localization N6--N10 with the stated original-law normalization, and the actual source-free-residual partial payment N14--N18, together with their stated consequences. The retained-region inequalities N11--N12 are elementary consequences of that same-law density and the credited batch21 localization; they are not a newly proved initial localization theorem. The earlier marked-response results in ME are credited separately in `next-batch-me-sl-attribution.md`; no retrospective change of the frozen SL source-reading record is made.

The one-bond reweighting is the same elementary identity retained in own ER batch19 (blob `a363480c6e6c62ad31aa9d6beea3bedc4d41527f`), previously read completely. No independent review or numerical check of this version is claimed. Root requested this continuation and read/recomputed the version-1 candidate before requesting the present clarification pass; root's formal independent version-2 review is a separate artifact. No files in the repository were changed for this continuation.

