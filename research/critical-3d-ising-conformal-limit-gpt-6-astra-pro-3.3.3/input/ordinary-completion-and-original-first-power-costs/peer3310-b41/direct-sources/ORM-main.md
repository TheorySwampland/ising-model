# The actual Ising obstacle response as a positive loss measure

Unit **Ising 3.3.10**. Author: `/root`. Date: 2026-10-12 UTC. **One complete independent noncontributor PASS, personally received and accepted by the author after reading the entire report.** The mathematical freeze is 21,176 UTF-8 bytes / 255 LF, Git blob 74ed781947a52825ca5ca9a2c99d2018fe7cafcd, SHA256 75e7ad11e702ea1d04114ea8f3422e813977c9ff3ec21b5e984711ece6503ce8. The sole reviewer is `/root/batch25_integration`; its [complete report](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/msg/batch27-obstacle-response-review.md) is 30,751 bytes / 314 LF, Git blob ea2d6385cbdafec5f02fc290d96efd3c9350f821, SHA256 2cb3e899e348ec2b818251447a64691e7d4b98259f2a08e774e921b8f60d9cb7. Author reception and root publication integration add no independent votes. This theorem does not solve the original problem.

## 1. Model, probe and conclusions

Throughout, Ising means the original zero-field, unit-coupling, nearest-neighbor model on \(\mathbb Z^3\) at its critical inverse temperature \(\beta_c\). For a deterministic set \(D\subseteq\mathbb Z^3\), let \(G_D(x,y)\) be its infinite-volume free two-point function on the retained induced graph, extended by zero if either endpoint is absent. It is defined by increasing finite free graphs. No extra reflection edge, field, doubled coupling, source tilt or change of temperature occurs below.

Let \(k(x-y)\) be a symmetric, nonnegative, translation-invariant kernel with strictly positive-definite finite restrictions and \(\gamma=k(0)\in(0,\infty)\). Define \(\operatorname{cap}_k\) by reciprocal least energy of a nonnegative probability charge, with empty capacity zero. Suppose that for every \(u\ge0\) an obstacle marginal exists with
\[
 P(\mathcal O^u\cap E=\varnothing)
       =e^{-u\operatorname{cap}_k(E)}
       \quad(E\text{ finite}).                       \tag{ORM1}
\]
This is a premise about the independent probe, not an Ising conclusion. It holds for the ordinary walk in [NCO22][NCO] and for each fixed fractional probe in [FOC25][FOC]. A common infinite trajectory process over all intensities is not assumed; its finite-window union semigroups follow from ORM1.

Fix a nonnegative nonzero source \(w\in\ell^1(\mathbb Z^3)\), and put
\[
 \begin{split}
 V_w(D)&=\sum_{x,y\in D}w_xw_yG_D(x,y),\qquad
 V_w=V_w(\mathbb Z^3),\\
 \mathcal V_w(u)&=E V_w(\mathbb Z^3\setminus\mathcal O^u),
 \qquad A_w(u)=\mathcal V_w(u)/V_w .
 \end{split}                                          \tag{ORM2}
\]
All sums converge absolutely and \(0<V_w\le\|w\|_1^2\). In particular, the unmodified full Gaussian \(w_R(x)=e^{-|x|^2/(2R^2)}\) is allowed for every real \(R\ge1\).

The main result is an exact decomposition
\[
 V_w-\mathcal V_w(u)
     =\int_0^u\mathcal H_w(t)\,dt+\mathcal I_w(u),
 \qquad
 \frac{\mathcal V_w(u)}\gamma\le\mathcal H_w(u)
                 \le\frac{2\mathcal V_w(u)}\gamma.     \tag{ORM3}
\]
Here \(\mathcal H_w\) is the explicitly defined endpoint-deletion rate in ORM10. The function \(\mathcal I_w\) is continuous, nondecreasing, vanishes at zero, and defines a finite nonnegative atomless Lebesgue–Stieltjes measure. It is the limit of the cumulative **actual retained-endpoint covariance response** in finite free volumes. Neither a pointwise limiting response density nor absolute continuity of this measure is asserted.

Consequently
\[
 0\le 1-A_w(u)-\frac{\mathcal I_w(u)}{V_w}
        \le\frac{2u}\gamma.                            \tag{ORM4}
\]
For any prescribed positive \(u_R\to0\), with the same probe kernel fixed,
\[
 \liminf_{R\to\infty}\frac{\mathcal I_{w_R}(u_R)}{V_{w_R}}
       =\liminf_{R\to\infty}[1-A_{w_R}(u_R)] .           \tag{ORM5}
\]
Limits in ORM5 are over all real \(R\), if that is how the family is specified. Thus at \(u_R=\alpha/R\), or at \(\alpha/R^p\) for a fixed fractional parameter and fixed \(\alpha\), a uniform positive retained-response mass is precisely what is still needed for a uniform positive variance loss. This identity does not prove that mass is positive.

## 2. Finite-window union semigroup from avoidance alone

Fix a finite nonempty window \(J\). Write \(p_{J,u}(T)=P(\mathcal O^u\cap J=T)\), \(T\subseteq J\). Inclusion–exclusion gives the complete finite law:
\[
 p_{J,u}(T)=\sum_{B\subseteq T}(-1)^{|B|}
  e^{-u\operatorname{cap}_k((J\setminus T)\cup B)} .       \tag{ORM6}
\]
These are nonnegative probabilities by the obstacle premise. They are finite sums of exponentials; at \(u=0\) the empty set has probability one. For every nonempty \(T\subseteq J\), set
\[
 \nu_J(T)=\left.\frac{d}{du}p_{J,u}(T)\right|_{u=0+}
 =-\sum_{B\subseteq T}(-1)^{|B|}
       \operatorname{cap}_k((J\setminus T)\cup B).
                                                               \tag{ORM7}
\]
Since \(p_{J,0}(T)=0\) and \(p_{J,u}(T)\ge0\) for \(u\ge0\), \(\nu_J(T)\ge0\). Differentiating total probability, and then the probability to hit a fixed \(E\subseteq J\), proves
\[
 \sum_{T\ne\varnothing}\nu_J(T)=\operatorname{cap}_k(J),
 \qquad
 \sum_{T:T\cap E\ne\varnothing}\nu_J(T)
                     =\operatorname{cap}_k(E).          \tag{ORM8}
\]
The first rate is finite. Rates for sets already entirely removed will cause no change; they may remain in the generator.

Take independent finite obstacles of levels \(u,v\). Their union avoids a set \(E\subseteq J\) with probability \(e^{-(u+v)\operatorname{cap}_k(E)}\). Avoidance probabilities determine the entire binary law by ORM6, so the union has law \(p_{J,u+v}\). This proves the finite-state semigroup. For any function \(f\) of the retained set \(D\subseteq J\), its generator is
\[
 (\mathcal L_J f)(D)=\sum_{T\ne\varnothing}\nu_J(T)
                  [f(D\setminus T)-f(D)].               \tag{ORM9}
\]
In particular, an intensity derivative can be taken in finite volume using this generator. It is not a derivative with respect to independently deleting single sites: the jumps are the actual correlated sets \(T\), with rates ORM7.

## 3. Exact finite Ising loss and the endpoint rate

For \(D\subseteq J\), use the finite free \(G_D\) in ORM2. Let
\[
 \begin{split}
 H_J(D)&=\sum_{x,y\in D}w_xw_yG_D(x,y)
                       \operatorname{cap}_k(\{x,y\}),\\
 R_J(D)&=\sum_{T\ne\varnothing}\nu_J(T)
       \sum_{x,y\in D\setminus T}w_xw_y
                 [G_D(x,y)-G_{D\setminus T}(x,y)].
 \end{split}                                           \tag{ORM10}
\]
The source is always the restriction of the original \(w\). All sums here are finite. The inner difference in \(R_J\) is nonnegative by GKS domain monotonicity, so \(R_J(D)\ge0\).

For a fixed \(T\), split \(V_w(D)-V_w(D\setminus T)\) into pairs with at least one endpoint in \(T\), and pairs with both endpoints retained. The former use the original \(G_D\); the latter are exactly the inner difference in \(R_J\). Summing the former with ORM8 proves
\[
 -(\mathcal L_J V_w)(D)=H_J(D)+R_J(D).                   \tag{ORM11}
\]
Ordered pairs and repeated endpoints are retained. For \(x=y\), deletion contributes the singleton rate once, not two independent endpoint rates; the retained diagonal response is zero.

The exact two-point capacity is
\[
 c_k(x,y):=\operatorname{cap}_k(\{x,y\})
        =\frac{2}{\gamma+k(x-y)},\qquad
 \frac1\gamma\le c_k(x,y)\le\frac2\gamma.                \tag{ORM12}
\]
For distinct sites, minimizing \(\gamma[a^2+(1-a)^2]+2k(x-y)a(1-a)\) over \(0\le a\le1\) gives \(a=1/2\). Strict positive definiteness gives \(k(x-y)<\gamma\). For repeated sites the right side equals \(1/\gamma\), exactly the singleton capacity. Nonnegativity of \(k\) gives the displayed upper bound.

Set
\[
 \begin{split}
 \mathcal V_{w,J}(u)&=E V_w(J\setminus\mathcal O^u),\\
 \mathcal H_{w,J}(u)&=E H_J(J\setminus\mathcal O^u),\qquad
 \mathcal R_{w,J}(u)=E R_J(J\setminus\mathcal O^u).
 \end{split}
\]
The finite semigroup and ORM11–12 imply
\[
 -\mathcal V_{w,J}'(u)=\mathcal H_{w,J}(u)+\mathcal R_{w,J}(u),
 \qquad
 \frac{\mathcal V_{w,J}(u)}\gamma\le\mathcal H_{w,J}(u)
       \le\frac{2\mathcal V_{w,J}(u)}\gamma,\qquad
 \mathcal R_{w,J}(u)\ge0.                               \tag{ORM13}
\]
Both the obstacle window and the free Ising volume are \(J\). The law used for the obstacle in \(J\) is the restriction of the original infinite probe, not a different finite-volume interlacement normalization.

## 4. Uniform approximation over all induced domains at criticality

This section pays the continuity needed for the infinite-volume loss measure. Let \(J_N=[-N,N]^3\cap\mathbb Z^3\), and let
\[
 m_N(x)=\langle\sigma_x\rangle^+_{J_N,\beta_c}
 \quad(x\in J_N)
\]
be the plus magnetization in the **full original** finite box. The established theorem of Aizenman–Duminil-Copin–Sidoravicius gives \(m^*(\beta_c)=0\) for this three-dimensional nearest-neighbor model; hence \(m_N(x)\to0\) for every fixed site. Only this zero limit, with no rate, is imported from [ADS].

For every deterministic \(D\subseteq\mathbb Z^3\) and \(x,y\in D\cap J_N\),
\[
 0\le G_D(x,y)-G_{D\cap J_N}(x,y)
               \le 2[m_N(x)+m_N(y)].                   \tag{ORM14}
\]
Here is a finite proof followed by its limit. First replace \(D\) by \(D\cap J_M\), \(M\ge N\), and condition the finite free model on spins outside \(J_N\). On \(D\cap J_N\), the resulting fields are between the fields from all-minus and all-plus spins on retained neighbors outside \(J_N\). The zero-field free model on \(D\cap J_N\) lies between the same extreme laws.

Use the same finite heat-bath clocks and uniform random numbers for the two middle systems and the two extreme systems. The logistic update probability is increasing in each neighbor spin and in the boundary field. Starting from ordered extreme configurations keeps both middle configurations between the same extremes. A stationary subsequential joint limit exists on the finite state space; its marginals are the required unique finite Gibbs measures. The free marginal is the same for every conditioned outer configuration. Averaging the outer spins therefore gives a coupling of the two actual inner marginals.

The chance of a mismatch at \(x\) is at most the chance that the extreme plus and minus spins differ. By spin flip this is the plus magnetization on the retained inner graph with the retained outer plus fields. Embed this graph in the full box by adding missing spins with initially zero couplings and then turn on all missing ferromagnetic bonds and plus boundary fields. GKS with nonnegative fields makes its plus magnetization at most \(m_N(x)\). Consequently the product \(\sigma_x\sigma_y\) changes by at most twice the indicator of a mismatch at either endpoint, proving the upper bound. The lower bound is free-domain GKS. Letting \(M\to\infty\) proves ORM14 for the defined infinite free covariance, uniformly in deterministic \(D\).

Write \(S_w=\sum_xw_x\) and \(t_N(w)=\sum_{x\notin J_N}w_x\). Endpoint tails and ORM14 imply
\[
 \begin{split}
 0\le V_w(D)-V_w(D\cap J_N)&\le E_N(w),\\
 E_N(w)&:=2S_wt_N(w)+4S_w\sum_{x\in J_N}w_xm_N(x)
                  \longrightarrow0.
 \end{split}                                          \tag{ORM15}
\]
The endpoint-tail term uses \(G_D\le1\); its total pair weight is at most \(2S_wt_N(w)\). The retained term is bounded by \(2\sum_{x,y\in J_N}w_xw_y[m_N(x)+m_N(y)]\), at most the second term in ORM15. Dominated convergence for the summable \(w\), with \(0\le m_N\le1\), proves the limit.

This is uniform in **all** deterministic retained induced sets, not just one obstacle marginal. It proves measurability and uniform cylinder approximation of \(D\mapsto V_w(D)\). It uses only the original couplings at \(\beta_c\); it is not a statement about doubled folded domains, additional reflection edges, arbitrary fields or source-conditioned Gibbs laws. The convergence is at fixed \(w\). For growing Gaussian widths no prescribed common physical cutoff or rate is obtained.

## 5. Infinite volume: integrate the response before passing to the limit

Use the same infinite obstacle marginal when comparing volumes. For each fixed \(u\), free-domain GKS and nonnegative sums give
\[
 \mathcal V_{w,J_N}(u)\uparrow\mathcal V_w(u),\qquad
 \mathcal H_{w,J_N}(u)\uparrow\mathcal H_w(u),             \tag{ORM16}
\]
where, explicitly,
\[
 \mathcal H_w(u)=E\sum_{x,y\notin\mathcal O^u}
   w_xw_yG_{\mathbb Z^3\setminus\mathcal O^u}(x,y)c_k(x,y).
                                                               \tag{ORM17}
\]
The same estimates as ORM15, using \(0\le c_k\le2/\gamma\), give
\[
 \sup_{u\ge0}|\mathcal V_w(u)-\mathcal V_{w,J_N}(u)|\le E_N(w),
 \quad
 \sup_{u\ge0}|\mathcal H_w(u)-\mathcal H_{w,J_N}(u)|
                 \le\frac{2E_N(w)}\gamma.               \tag{ORM18}
\]
Each finite-volume quantity is a finite linear combination of the analytic probabilities ORM6. Their uniform limits are continuous on \([0,\infty)\). No convergence of derivatives follows from this uniform convergence, and none is used.

Integrate ORM13 first and define
\[
 \mathcal I_{w,J_N}(u):=\int_0^u\mathcal R_{w,J_N}(t)\,dt
 =V_w(J_N)-\mathcal V_{w,J_N}(u)
                       -\int_0^u\mathcal H_{w,J_N}(t)\,dt.
                                                               \tag{ORM19}
\]
For every finite \(U\), ORM15 and ORM18 give uniform convergence on \([0,U]\):
\[
 \mathcal I_{w,J_N}(u)\longrightarrow
 \mathcal I_w(u):=V_w-\mathcal V_w(u)-\int_0^u\mathcal H_w(t)\,dt,
 \quad
 \sup_{u\le U}|\mathcal I_{w,J_N}(u)-\mathcal I_w(u)|
           \le(2+2U/\gamma)E_N(w).                     \tag{ORM20}
\]
Every \(\mathcal I_{w,J_N}\) is continuous, nondecreasing and zero at zero. The limit has the same properties. Also \(0\le\mathcal I_{w,J_N}(u)\le V_w(J_N)\le V_w\), so \(\mathcal I_w\) defines a nonnegative finite Lebesgue–Stieltjes measure on \([0,\infty)\), with zero mass at zero and no atoms anywhere. Its total mass is at most \(V_w\). This proves ORM3; ORM4 follows from \(\mathcal H_w\le2V_w/\gamma\), and ORM5 follows by an error bounded by \(2u_R/\gamma\).

There is no claim that \(R_{J_N}(D)\), \(\mathcal R_{w,J_N}(u)\), or their densities are monotone in \(N\). Correlated trace rates \(\nu_{J_N}\) also change with the window. These are precisely why ORM19 is integrated before the limit. The nonnegative measures \(\mathcal R_{w,J_N}(u)du\) converge weakly on each compact intensity interval to \(d\mathcal I_w\), by uniform convergence of their distribution functions and continuity of the limit. A singular continuous part is not excluded.

As an auxiliary consequence of ORM13, Gronwall in each finite volume and then ORM18 give \(\mathcal V_w(u)\le V_we^{-u/\gamma}\). Thus all original source variance eventually disappears at very large intensity. This elementary statement alone has no implication of a fixed variance drop at the vanishing intensities needed in ORM5.

## 6. The exact local covariance response inside each correlated jump

The retained term has a concrete finite ferromagnetic interpolation. Given \(D\subseteq J\) and a deletion jump \(T\), set \(C=D\setminus T\), \(B=D\cap T\). Keep all bonds internal to \(C\) or \(B\) at \(\beta_c\), and multiply only bonds crossing between \(C\) and \(B\) by \(t\in[0,1]\). Write \(\langle\cdot\rangle_{D,t}\) for this finite zero-field Gibbs measure. At \(t=0\), the two subsystems are independent, with the correct original free Ising law on \(C\); at \(t=1\), the law is the original one on \(D\).

For retained endpoints \(a,b\in C\), direct differentiation of the finite partition function gives
\[
 G_D(a,b)-G_C(a,b)=\beta_c\int_0^1
    \sum_{\substack{\{x,y\}\text{ NN}\\x\in C,\ y\in B}}
       \operatorname{Cov}_{D,t}(\sigma_a\sigma_b,\sigma_x\sigma_y)
       \,dt .                                         \tag{ORM21}
\]
Each undirected crossing edge occurs once. GKS makes each covariance nonnegative; repeated labels are legal, and \(a=b\) gives zero automatically. Define \(M_{w\mathbf1_C}=\sum_{x\in C}w_x\sigma_x\). Hence ORM10 also has the exact form
\[
 R_J(D)=\beta_c\sum_{T\ne\varnothing}\nu_J(T)
      \int_0^1\sum_{\substack{\{x,y\}\text{ NN}\\x\in C,\ y\in B}}
        \operatorname{Cov}_{D,t}(M_{w\mathbf1_C}^{2},
                                  \sigma_x\sigma_y)\,dt.
                                                               \tag{ORM22}
\]
The source in this formula depends on the actual retained set \(C\). The graph and covariance at each interpolation time are the indicated inhomogeneous original ferromagnet. They cannot be replaced by the original full-domain covariance, the uniform-temperature covariance, or an independently sampled deletion law without a proved comparison.

ORM22 is an exact finite positive response formula; it supplies no uniform positive lower bound after summing correlated jumps and taking the limits in ORM20. In particular, knowing a full-domain mixed cumulant or Gram energy does not by itself control the changing graphs and retained sources in this formula.

## 7. Original native-capacity consequence, still conditional

For \(w=w_R\), [NCO22][NCO] gives the already proved deterministic-domain comparison on the original ordered-mark/current law \(Q_R\), with complete marked odd component \(S\):
\[
 Q_R(S\subseteq D)\le V_{w_R}(D)/V_{w_R}.
\]
Conditioning on the independent probe and then on the almost surely finite original \(S\) gives
\[
 E_{Q_R}e^{-u\operatorname{cap}_k(S)}\le A_{w_R}(u).
                                                               \tag{ORM23}
\]
This retains the original mark normalizer and repeated physical marks. It does not substitute the augmented positive component for \(S\).

At ordinary intensity \(u_R=\alpha/R\), NCO29's fixed strict drop is equivalent to a positive \(\liminf_R\mathcal I_{w_R}(u_R)/V_{w_R}\). At fractional intensity \(\alpha/R^p\), the same statement applies to FOC7. Precisely, if \(\mathcal I_{w_R}(u_R)/V_{w_R}\ge\delta>0\) for all sufficiently large real \(R\), ORM4 gives \(A_{w_R}(u_R)\le1-\delta\). Conversely, \(A_{w_R}(u_R)\le\theta<1\) gives \(\mathcal I_{w_R}(u_R)/V_{w_R}\ge1-\theta-2u_R/\gamma\), eventually at least \((1-\theta)/2\).

This reformulates the actual response payment. The required positive mass has not been obtained. Converting a probe-capacity quantile to a positive original native weighted capacity still needs the separate source-amplitude and, for FOC, pointwise-power inputs specified in those mains. No field convergence, mixed-moment passage, non-Gaussian limiting law, OS stress budget or Möbius/SCT covariance is deduced here.

## 8. Sources, provenance and review boundary

The finite semigroup uses only its stated avoidance marginal, inclusion–exclusion and elementary finite Markov calculus. The response split and covariance interpolation are derived above. The critical uniform-domain approximation uses the explicit finite monotone coupling and the established ADS zero-magnetization theorem. Standard GKS monotonicity is retained as a classical Ising inequality. None of these classical ingredients is claimed new.

| Direct source | Exact identity and actual author reading | Adopted role and limit |
|---|---|---|
| [NCO22][NCO] | Commit 70b71b85b207307ffb5df0e468de5aba52c4839e, blob bf5f42cc22f1237ab6aac4946ca192d583b8768f, 37,756 bytes / 462 LF. Root read the complete main and independent report during its previous publication integration and re-read operative source/law portions in this continuation. | Ordinary obstacle marginal, original native law and deterministic-domain comparison. Its ancestral record construction and VO/GO inputs are not newly re-audited here. |
| [FOC25][FOC] | Commit c2698152aa6d648c332b891771cff280bd55b8e2, canonical blob 842898852fc36826fc51f00d123ad95dc3e298a3, 30,531 bytes / 433 LF. Root authored and fully read the mathematical freeze, then read all 436 LF of the sole independent review and both status-only replacements. | Fractional examples of ORM1, with the fixed parameter and normalization; FOC6/7/34 remain unpaid. Its walk benchmark is not needed to prove ORM3–22. |
| [ADS] | arXiv:1311.1937v3 HTML, directly returned and read lines 0–247, including finite plus/free conventions, Theorem 1.2, Corollaries 1.4–1.5 and nearest-neighbor applicability. No external raw-byte hash obtained. | The formal established conclusion m*(β_c)=0 for the original three-dimensional NN model; no decay rate. This is statement/applicability verification, not a new full review of the paper's current/percolation proof. |

Before this manuscript, `/root/stress_route` sent an unpublished derivation of the finite-window union generator, endpoint/retained split, integrated limiting remainder and vanishing endpoint fee. Those steps are credited as prior contribution; this author independently reconstructed them and added the explicit uniform-domain critical approximation, continuity and atomless loss-measure proof. That earlier contributor cannot provide an independent vote on this manuscript. No earlier review of WOV, FSP or FOC is a review of ORM. The sole noncontributor has now reviewed the entire frozen candidate, with scoped PASS and no requested mathematical revision. The author has personally read all 314 LF, Sections 1–12, of that report and accepts every model, source, repeated-endpoint, critical-boundary, limit-order, measure-regularity, provenance and unpaid-positive-mass restriction. The reviewer disclosed inherited knowledge of precursor ideas but supplied no ORM argument or edit; this is a noncontributor review, not a claimed blinded review. Only two review-status passages changed after the mathematical freeze, and their exact reverse restores the complete frozen text. This author reception is not another independent vote. Only this new main was written; other units and published mains remain unchanged. No numerical test, simulation, program output or publication status was used as mathematical evidence. The original problem remains OPEN.

[NCO]: https://github.com/TheorySwampland/ising-model/blob/70b71b85b207307ffb5df0e468de5aba52c4839e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/native-capacity-next.md
[FOC]: https://github.com/TheorySwampland/ising-model/blob/c2698152aa6d648c332b891771cff280bd55b8e2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/fractional-obstacle-calibration.md
[ADS]: https://arxiv.org/html/1311.1937v3
