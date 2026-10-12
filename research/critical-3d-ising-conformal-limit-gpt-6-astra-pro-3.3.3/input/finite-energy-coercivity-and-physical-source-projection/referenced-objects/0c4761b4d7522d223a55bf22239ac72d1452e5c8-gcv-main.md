# Gaussian magnetization and maximal colored-FK variance on finite Curie–Weiss graphs

Unit: Ising 3.3.3. Author: `/root/selected_spin_route`. Candidate GCV-v1, formed after EIV-v1 and the completed WPV author reception. No independent verdict is assigned here. Root received formation summaries and requested accurate scope; root supplied no new proof step in this batch. The original critical nearest-neighbor Z³ problem remains **OPEN**.

## 1. Result and exact boundary

The original three-dimensional question needs a relation involving its actual colored-FK variance, not just a scalar Gaussian limit or a smaller conditional variance. This note gives a rigorous finite-graph obstruction to obtaining that relation from general ferromagnetism and the natural CFK kernel alone. It uses actual Ising spins, actual factorial-weight currents and the existing current–q–FK–spin kernel. It does not construct an abstract latent coupling.

For the complete graph on n vertices, give every edge coupling \(J_n=b_n/n\), where \(b_n=1-\varepsilon_n\) and \(0<\varepsilon_n<1\), and initially take constant source \(w=1\). Assume
\[
 \varepsilon_n\longrightarrow0,\qquad n\varepsilon_n^2\longrightarrow\infty,
 \qquad n\varepsilon_n^3\longrightarrow0 .
 \tag{GCV1}
\]
No monotonicity of the parameter sequence is required. The explicit choice \(\varepsilon_n=n^{-2/5}\), for \(n\ge2\), is allowed. With the quantities defined below, the conclusions are
\[
 M_n/\sqrt{V_n}\Rightarrow N(0,1)\text{ with every fixed moment},\qquad
 \delta_n\to0,\qquad \operatorname{Var}_{\mu_n}m_n\to0,
 \qquad \upsilon_n:=\operatorname{Var}_{\mathcal B_n}\rho_n\to1 .
 \tag{GCV2}
\]
In fact \(\rho_n\) converges in law and fixed moments to a mean-one exponential variable, and \(E\operatorname{Var}(\rho_n\mid q)\to1\). Thus neither scalar Binder collapse nor collapse of the coloring-only even density implies collapse of the full colored-FK variance on general finite ferromagnets. Section 8 gives the same conclusion for an exact Gaussian source restricted to each finite complete graph.

These graphs have growing degree and changing couplings. They are not nearest-neighbor cubic graphs. Their sources in Section 8 are finite restrictions of a Gaussian, not the full infinite critical Gaussian experiment. There is no claim about the actual IRM selector, its fixed positive mass, its pool, a selected \(U^2\), an optimal Gaussian predictor, or the original all-real-radius limit. No completed law is changed to manufacture such a claim.

## 2. The existing joint and both original priors

On a finite connected zero-field ferromagnetic graph, fix a nonzero nonnegative weight w and let \(G_{ab}=\langle\sigma_a\sigma_b\rangle\), \(M_w=\sum_aw_a\sigma_a\), \(V=\langle M_w^2\rangle>0\), and
\[
 \delta=\frac{3V^2-\langle M_w^4\rangle}{2V^2},\qquad
 \pi(a,b)=\frac{w_aw_bG_{ab}}V .
 \tag{GCV3}
\]
The original unselected experiment draws ordered \((a,b)\) and independently ordered \((x,y)\), each with this complete prior, and draws \(n_1\sim P_G^{\{a\}\triangle\{b\}}\), \(n_2\sim P_G^\varnothing\), independently conditional on the first pair. A current has weight \(\prod_eJ_e^{n_e}/n_e!\). Every repeated physical label is retained. The independent target prior integrates to one in the unselected marginals below; it is not replaced by a proper four-source prior.

Given \(N=n_1+n_2\), the existing kernel colors every complete positive-support component fairly and independently to obtain q, adds independent coins \(1-e^{-2J_e}\) on equal-q edges, and assigns independent fair first-spin signs to the resulting complete components \(\Omega\). The second spin equals q times the first. All integer counts and original couplings remain the ones just specified.

Write \(\eta=\mu_G\otimes\mu_G\) for the unweighted physical two-replica law, \(\mu\) for its overlap \(q=\sigma^1\sigma^2\), and \(\mathcal B\) for the CFK base extension. Conditional on q, \(\Omega\) is free FK with cluster weight two and edge parameter \(1-e^{-4J_e}\) on equal-q edges. Conditional on both physical spins, its edges are independent, with
\[
 P_{\mathcal B}(e\in\Omega\mid\sigma^1,\sigma^2)
 =(1-e^{-4J_e})\,
 1_{\{\sigma^1_u=\sigma^1_v,\ \sigma^2_u=\sigma^2_v\}} .
 \tag{GCV4}
\]
This is the finite Edwards–Sokal disintegration of the existing base law. In particular \(1-e^{-4J_e}\) in GCV4 is not the current-augmentation coin \(1-e^{-2J_e}\). The independent-edge statement is under \(\mathcal B\), not an unjustified assertion under the source-biased physical law.

Put \(W_C=\sum_{z\in C}w_z\), \(\rho=V^{-1}\sum_CW_C^2\), and \(H=((M_w^1)^2+(M_w^2)^2)/(2V)\). CFK F7–11, CCS12 and SSG3–4 give the exact hidden-mark outputs
\[
 \overline P_{q,\Omega}=\rho\,\mathcal B,\qquad
 \overline P_q=m\,\mu,\quad m=E_{\mathcal B}[H\mid q]=E_{\mathcal B}[\rho\mid q],
 \qquad
 \overline P_{\sigma^1,\sigma^2}=h_w\eta,\quad
 h_w=E_{\mathcal B}[\rho\mid\sigma^1,\sigma^2].
 \tag{GCV5}
\]
Here \(\overline P\) means exactly the preceding original current experiment with its existing kernel. These are inherited identities, not a new current coupling. In general \(h_w\ne H\); their asymptotic agreement later is a conclusion for the particular calibration family.

## 3. Credited two-replica budgets

Let \(\mathscr F=\sigma(q,\Omega)\), \(T_4=V^{-2}\sum_CW_C^4\), and \(\upsilon=\operatorname{Var}_{\mathcal B}\rho\). Conditional on \(\mathscr F\), independent fair component signs give \(\rho=E[H\mid\mathscr F]\). Therefore BFV5–6 and the tower property give
\[
 E\rho=Em=EH=1,\qquad
 EH^2=2-\delta,\qquad
 0\le\operatorname{Var}m\le\upsilon\le1-\delta,
 \qquad E\rho^k\le k!,\quad Em^k\le k!\quad(k\in\mathbb N,\ k\ge1).
 \tag{GCV6}
\]
The last ceiling follows from conditional Jensen and the nonnegative-source Wick bound in each independent physical replica, as in CCS15/BFV6. All components, including singletons, enter. Expanding four independent component signs gives the already proved BFV14 identity and its projection remainder:
\[
 \frac{\langle M_w^4\rangle}{V^2}=3E\rho^2-2ET_4,\qquad
 ET_4=\frac32\upsilon+\delta\le\frac32-\frac\delta2,
 \qquad E(H-\rho)^2=1-\delta-\upsilon .
 \tag{GCV7}
\]
The first equality follows because a four-sign product survives precisely when each component occurs evenly; the all-equal component is counted three times in the pairings and requires subtracting two copies. The last equality uses \(E[H\rho]=E\rho^2\). These finite identities are recalled with their original credit; the new content is the family that asymptotically saturates them while \(\delta\) and \(\operatorname{Var}m\) vanish.

## 4. A direct Gaussian limit for the physical Curie–Weiss spins

We prove the needed scalar limit rather than importing a temperature-window theorem. For a complete graph of size n and edge coupling \(b/n\), \(0<b<1\), its magnetization \(M=\sum_i\sigma_i\) has weight proportional to \(\exp(bM^2/(2n))\) relative to independent fair spins; the omitted \(\exp(-b/2)\) is constant. The elementary Gaussian integral gives
\[
 e^{bM^2/(2n)}
 =\sqrt{\frac{n}{2\pi b}}\int_{\mathbb R}
       e^{-ny^2/(2b)+yM}\,dy .
 \tag{GCV8}
\]
Consequently one may introduce a real variable \(Y\) with density proportional to \(\exp\{n[\log\cosh y-y^2/(2b)]\}\), conditional on which the spins are independent with mean \(\tanh y\). This is a proof device for the actual physical spin law; it does not replace the current kernel.

Set \(\varepsilon=1-b\) and \(Z=\sqrt{n\varepsilon/b}\,Y\). The exponent of its unnormalized density is
\[
 -\frac{z^2}{2}
 +n\left[\log\cosh\!\left(z\sqrt{\frac b{n\varepsilon}}\right)
          -\frac{bz^2}{2n\varepsilon}\right]
 \le-\frac{z^2}{2} .
 \tag{GCV9}
\]
The bracket is nonpositive because \(\log\cosh u\le u^2/2\). At each fixed z it tends to zero after multiplication by n when \(n\varepsilon^2\to\infty\): the Taylor remainder is \(O(nu^4)=O(z^4/(n\varepsilon^2))\). Dominated convergence normalizes the density and proves convergence of Z to a standard Gaussian with every fixed absolute moment. For all sufficiently large n its density is bounded by a fixed multiple of \(e^{-z^2/2}\).

For completeness, conditional centered spins obey \(E[e^{t(\sigma_i-\tanh Y)}\mid Y]\le e^{t^2/2}\), since the second derivative of their log moment generating function is at most one. Thus their sum has conditional \(L^p\) norm at most \(C_p\sqrt n\). Also \(|\tanh y-y|\le |y|^3/3\), by integrating \(\tanh^2y\le y^2\). At every fixed \(1\le p<\infty\),
\[
 \left\|\sqrt{\frac\varepsilon n}(M-n\tanh Y)\right\|_p
       \le C_p\sqrt\varepsilon,\qquad
 \left\|\sqrt{n\varepsilon}(\tanh Y-Y)\right\|_p
       \le\frac{C_p}{n\varepsilon},\qquad
 \sqrt{n\varepsilon}\,Y=\sqrt b\,Z .
 \tag{GCV10}
\]
Here the Gaussian density domination from GCV9 controls every moment of Y. Under the first two conditions in GCV1, all errors vanish. This proves convergence of \(M/\sqrt{n/\varepsilon}\) in law and moments to a standard Gaussian, and hence
\[
 V_n\sim n/\varepsilon_n,\qquad
 \langle M_n^4\rangle\sim3(n/\varepsilon_n)^2,
 \qquad \delta_n\longrightarrow0 .
 \tag{GCV11}
\]
The same argument holds for every deterministic sequence of graph sizes and subcritical parameters satisfying these two limits. This sequential formulation will handle the conditional domain sizes below; no uniform assertion at the critical window is being used.

## 5. The coloring-only common density collapses

For the two independent original replicas, write \(M_1,M_2\) for their magnetizations and \(Q_n=\sum_iq_i=\sum_i\sigma_i^1\sigma_i^2\) for their overlap sum. By permutation symmetry the off-diagonal original correlation is \(g_n=(V_n-n)/(n(n-1))\). Independence of the two replicas gives exactly
\[
 E Q_n^2=n+n(n-1)g_n^2
         =n+\frac{(V_n-n)^2}{n(n-1)},\qquad
 \frac{Q_n}{n\varepsilon_n}\longrightarrow0\text{ in }L^2,
 \qquad \frac{Q_n}{\sqrt{n/\varepsilon_n}}\longrightarrow0\text{ in }L^2.
 \tag{GCV12}
\]
Indeed the first squared ratio is \(O((n\varepsilon_n^2)^{-1}+(n\varepsilon_n^2)^{-2})\); the second is \(O(\varepsilon_n+(n\varepsilon_n)^{-1})\). Repeated labels supply the n term and are not removed.

Given the entire q configuration, the first physical spin is an Ising model at coupling \(2b_n/n\) on each of the two complete q domains, independently across them. Their sizes and effective Curie–Weiss parameters are
\[
 n_\pm=(n\pm Q_n)/2,\qquad
 b_\pm=2b_nn_\pm/n=b_n(1\pm Q_n/n),\qquad
 \varepsilon_\pm=1-b_\pm=\varepsilon_n\mp b_nQ_n/n .
 \tag{GCV13}
\]
Let \(V(r,c)\) denote the magnetization variance on a complete graph of size r at effective parameter c, and set the empty-domain variance to zero. The conditional density is exactly
\[
 m_n(q)=\frac{V(n_+,b_+)+V(n_-,b_-)}{V_n}.
 \tag{GCV14}
\]
On a set of probability tending to one, \(n_\pm/n\to1/2\), \(\varepsilon_\pm/\varepsilon_n\to1\), the two parameters are subcritical, and \(n_\pm\varepsilon_\pm^2\to\infty\). GCV11 applied to these domains therefore gives \(m_n\to1\) in probability. To justify the random-parameter application explicitly, take \(r_n=(n\varepsilon_n^2)^{-1/4}\to0\). GCV12 and Chebyshev imply \(P(|Q_n|>r_nn\varepsilon_n)\to0\). The variance approximation is uniform over the deterministic pairs \(n_\pm,b_\pm\) in that event: otherwise a violating deterministic subsequence would satisfy all the hypotheses of the sequential GCV11 conclusion. Finally \(Em_n^3\le6\) from GCV6 makes \(m_n^2\) uniformly integrable. Hence \(\operatorname{Var}m_n\to0\). Rare empty or supercritical q domains are handled by this moment bound, not by applying the subcritical formula to them.

## 6. The same base kernel has two large colored components

The sole new external mathematical input is the first assertion of Theorem 2 in Asaf Nachmias and Yuval Peres, *Component sizes of the random graph outside the scaling window*, arXiv:math/0610466, PDF internally identified as v2. If \(r\to\infty\), \(a>0\), \(a\to0\), and \(ra^3\to\infty\), the largest component of \(G(r,(1+a)/r)\) has size \(2ra(1+o_P(1))\). The actual retrieval, version-access limitation and complete proof-reading scope are recorded in `primary-reading-and-application.md`. No random-graph statement is adopted from a search snippet.

Under the unweighted base law \(\mathcal B_n\), condition on both complete physical replicas. The four types \((s,t)\in\{\pm1\}^2\) contain
\[
 N_{st}=\frac{n+sM_1+tM_2+stQ_n}{4}
 \tag{GCV15}
\]
vertices. By GCV4 their induced open graphs are four conditionally independent Erdős–Rényi graphs, each with edge probability \(p_n=1-e^{-4b_n/n}\), and there are no open edges between types. Put \(a_n=(n\varepsilon_n)^{-1/2}\) and \(Z_{i,n}=M_i/\sqrt{n/\varepsilon_n}\). The excess mean degrees satisfy
\[
 \kappa_{st}:=N_{st}p_n-1
 =-\varepsilon_n+\frac{b_n}{n}(sM_1+tM_2+stQ_n)+O(n^{-1}),
 \qquad \frac{\kappa_{st}}{a_n}
       =sZ_{1,n}+tZ_{2,n}+o_P(1).
 \tag{GCV16}
\]
The \(O(n^{-1})\) is uniform because \(N_{st}\le n\). In the second relation, \(\varepsilon_n/a_n=\sqrt{n\varepsilon_n^3}\to0\), GCV12 removes the overlap term, and \(n^{-1}/a_n\to0\).

Fix positive \(\eta\) and finite K, and restrict temporarily to \(|Z_{1,n}|+|Z_{2,n}|\le K\) and \(|Z_{1,n}\pm Z_{2,n}|\ge\eta\), also excluding the error event in GCV16. In each pair of opposite types having a common q color, exactly one type has positive excess of order \(a_n\). Its size is asymptotic to \(n/4\), and
\[
 N_{st}\kappa_{st}^3\ \ge\ c_\eta n a_n^3
       =\frac{c_\eta}{\sqrt{n\varepsilon_n^3}}\longrightarrow\infty .
 \tag{GCV17}
\]
The primary theorem is therefore applicable to each of these two conditional graphs. Its convergence is uniform on the displayed compact restrictions: if not, one could choose deterministic sizes and excesses violating the theorem while preserving GCV17 and \(\kappa\to0\). Thus, with conditional probability tending uniformly to one, there are two distinct open components, one of each q color, of sizes at least
\[
 (1-o(1))\,\frac{|M_1+M_2|}{2},\qquad
 (1-o(1))\,\frac{|M_1-M_2|}{2},
 \tag{GCV18}
\]
where the relative error can first be fixed arbitrarily small. Only a lower estimate is needed. No theorem about the remaining components or their susceptibility is used.

Their fourth powers alone lower-bound \(V_n^2T_{4,n}\). The two normalized magnetizations converge jointly to independent standard Gaussians by GCV10–11. Integrate first with the compact restrictions and a fixed small relative-error tolerance in GCV18, then let that tolerance and \(\eta\) decrease to zero and K increase to infinity. The excluded lines have Gaussian probability zero. Bounded continuous cutoffs justify the intermediate weak-limit passages; the nonnegative truncated fourth moments increase to the full expectation. Consequently
\[
 \liminf_n ET_{4,n}
 \ge\frac1{16}E[(Z_1+Z_2)^4+(Z_1-Z_2)^4]
 =\frac{24}{16}=\frac32 .
 \tag{GCV19}
\]
Here \(V_n/(n/\varepsilon_n)\to1\). The old upper bound \(ET_{4,n}\le3/2-\delta_n/2\) in GCV7 proves \(ET_{4,n}\to3/2\), and its exact equality then gives \(\upsilon_n\to1\). This proves GCV2. We have not interchanged a random-component moment with weak convergence without a bound; the lower bound uses positive truncation, and the upper bound is the exact finite two-replica identity.

## 7. What information survives in the unchanged source experiment

GCV7 and the limits just proved give
\[
 E(H_n-\rho_n)^2\to0,\qquad
 E\operatorname{Var}(\rho_n\mid q)
       =\upsilon_n-\operatorname{Var}m_n\to1,
 \qquad E_{\eta_n}(h_n-H_n)^2\le E(H_n-\rho_n)^2\to0 .
 \tag{GCV20}
\]
The last inequality is conditional Jensen applied to the old physical density GCV5, since \(H_n\) is measurable from the two physical spins. Now \(H_n\Rightarrow (Z_1^2+Z_2^2)/2\), whose law is mean-one exponential. Thus \(\rho_n\) and \(h_n\) have that same limit in distribution. Every fixed moment also converges: GCV6 and its physical-density contraction give a uniform next-moment bound, and GCV10 controls the moments of \(H_n\).

Let \(\|\cdot\|_{\rm TV}\) mean the supremum over events. The actual hidden-source outputs in GCV5 obey
\[
 \begin{array}{c|c|c}
 \text{output and reference}&\chi^2&\text{total variation}\\ \hline
 m_n\mu_n\text{ versus }\mu_n&\operatorname{Var}m_n\to0&\to0\\
 \rho_n\mathcal B_n\text{ versus }\mathcal B_n&\upsilon_n\to1&\to e^{-1}\\
 h_n\eta_n\text{ versus }\eta_n&\operatorname{Var}h_n\to1&\to e^{-1}
 \end{array}
 \tag{GCV21}
\]
For the last column use one half of the expected absolute density difference and uniform integrability. If \(X\) is mean-one exponential, \(E|X-1|=2\int_1^\infty e^{-t}\,dt=2/e\). The physical source law therefore also has the normalized magnetization-pair limit with density \((z_1^2+z_2^2)/2\) against the independent standard Gaussian pair. This is a conclusion about the genuine unselected source-biased law, not a claim that the original unweighted spin law ceases to be Gaussian.

These distinctions identify a concrete invalid shortcut: the full colored-FK density cannot be controlled by the coloring-only common variance plus a function of \(\delta\) vanishing at zero on all ferromagnets. In particular no universal inequality \(\upsilon\le C\operatorname{Var}m+f(\delta)\), with finite C and \(f(t)\to0\), can hold in that generality. Nor can a universal implication \(\delta\to0\Rightarrow\upsilon\to0\). The same conditional law of \(\Omega\) given q is not being used under both the source and base probabilities; its dependence on the hidden source/current information is precisely retained in GCV5. There is no violation of data processing.

## 8. Exact Gaussian restrictions, without changing the kernel

The constant-weight calibration persists for uniformly flat nonnegative weights. Suppose \(1-r_n\le w_{n,z}\le1\) with \(0\le r_n<1\) and \(r_n\to0\). Denote the resulting original quantities by a superscript w; the graph, spin law and base \((q,\Omega)\) law remain the same. Nonnegative correlations give
\[
 (1-r_n)^2V_n\le V_n^w\le V_n,\qquad
 (1-r_n)^2\rho_n\le\rho_n^w\le(1-r_n)^{-2}\rho_n,
 \qquad
 \|H_n^w-H_n\|_2+\|m_n^w-m_n\|_2=O(r_n).
 \tag{GCV22}
\]
For the last assertion, the difference source \(1-w_n\) is nonnegative, with variance at most \(r_n^2V_n\). Its Wick fourth-moment bound implies \(\|(M_w-M)/\sqrt{V_n}\|_4\le3^{1/4}r_n\). Combine this with the variance comparison and the original normalized fourth-moment bound to obtain \(\|H_n^w-H_n\|_2=O(r_n)\); conditioning on q proves the second term. The same argument at higher even orders proves normalized magnetization moment convergence. The pointwise ratio for rho and GCV6 give \(\|\rho_n^w-\rho_n\|_2=O(r_n)\). Hence \(\delta_n^w\to0\), \(\operatorname{Var}m_n^w\to0\), \(\operatorname{Var}\rho_n^w\to1\), and GCV20–21 persist with their actual new source normalizers and priors.

For a concrete exact Gaussian form, take \(\Lambda_L=[-L,L]^3\cap\mathbb Z^3\), \(n=(2L+1)^3\), retain **all** complete-graph edges at \(J_n=(1-n^{-2/5})/n\), and set \(w_{n,z}=\exp(-|z|^2/(2L^4))\) on this finite graph. This is precisely \(w_{R_L}\) restricted to \(\Lambda_L\), with \(R_L=L^2\). Its minimum is at least \(e^{-3/(2L^2)}\), so GCV22 applies. Both ordered priors are always computed from this exact w and its exact \(V_n^w\); no mark is dropped and no approximate prior is substituted. The result remains a finite complete-graph sequence with a Gaussian restriction. It is not a fixed nearest-neighbor model, a full infinite Gaussian source, or an all-real-mesh statement.

## 9. Consequence for the original research route and remaining gap

The already reviewed WPV upper bound needs the original full colored-FK variance together with the original deficit and actual density/pool costs. This calibration explains why replacing that variance by the coloring-only quantity, or deleting it after invoking a scalar Gaussian criterion, needs an additional theorem specific to the intended geometry. GCV20 shows that the conditional FK fluctuation can carry essentially the entire available two-replica variance. EIV's frozen even test concerns the smaller field; this note neither repairs nor changes that candidate, whose independent report has not been opened during this formation.

Nothing here supplies a Z³ geometric comparison or a sign for the correlation of the actual IRM completed density with the actual response. The original two priors, both integer currents, both residual sources at a live prefix, the original-heavy answer and ordinary continuation, the original profile and the same terminal observer retain their contracts. The exploratory four-mark projection calculation did not permit moving a terminal score outside the original future in LH's predictable compensator. It is not used as an unproved premise of this finite result.

In particular a positive unselected density distance in GCV21 is not a positive fixed-mass IRM response. Conversely these complete graphs do not show that such a response fails in the prescribed critical model. The critical fixed-sector outer-volume construction, restoration of the full Gaussian at fixed real R, and only then the original all-real-radius limit remain obligations of that separate model. GCV's integer n limit is not inserted at any point in that chain. Original \(m_R/B_R\), fixed \(p=\tanh^2\beta_c\), and \(\alpha_R\) contracts are not altered; GCV establishes no bound involving them.

## 10. Attribution and review status

CFK/CCS/SSG own the joint, its normalizations and output densities; BFV/CCS own the conditional moment budgets used here. The Curie–Weiss Gaussian limit is reconstructed by the classical Gaussian integral method. The Erdős–Rényi component asymptotic is credited to Nachmias–Peres' read proof and its stated earlier sources. The new author analysis is the common parameter regime, the exact four-type CFK application, the positive-truncation saturation of the old moment identity, the collapse of the smaller common density, the resulting source-output separation, and the Gaussian-restriction stability argument. Bounded deduplication is recorded separately and makes no literature-wide novelty claim.

All proof steps are analytic. No mathematical program, graph enumeration, simulation, received helper, remote write or peer-unit write was used. OV, MCE, MGC and RG bodies and the newly announced EIV review remain unopened. Root's formation-stage receipt and scope questions are not proof repairs or an independent vote. This is a new author candidate with a separate complete ten-part independent-review request. All earlier frozen objects remain unchanged, and the original problem remains **OPEN**.
