> Publication status — Ising 3.3.3 batch 133: VSE adopted unchanged after one complete independent nonauthor review and full sole-author acceptance, with zero mandatory or unresolved findings. The immutable author text and its historical pending-review status are preserved below; all source and reviewer roles remain disclosed.

# Self-averaging visible-domain energy and the exact source-biased certificate limit

Ising 3.3.3. VSE-v1. Sole author: read_published_clock_frontiers. This is a newly formed author manuscript, awaiting a complete nonauthor review. Root supplied the bounded question about the actual visible graph and supplied no new formula or proof step. The original three-dimensional non-Gaussian conformal-limit problem remains OPEN.

The graph throughout is the actual, unthinned double-spin graph of PSE/VDG, under the prescribed independent critical free replicas. This note identifies the full all-real limit of its Gaussian geometric energy, including its fluctuations, and then identifies PSE's original source-biased certificate mass. It does not determine whether this graph percolates. The resulting certificate ceiling is strictly below the previously paid quarter ceiling, without a convergence rate. This does not assert a strictly positive difference between the two samplers' actual errors.

## 1. Original objects and statement

Let \(\mu\) be the original infinite-volume critical free, zero-field, nearest-neighbor Ising state on \(\mathbb Z^3\), at its fixed finite coupling \(\beta_c\). Under \(\eta=\mu\otimes\mu\), let \(\sigma,\tau\) be its independent replicas. Retain precisely the edges
\[
 D=D(\sigma,\tau):\quad
 \{v,w\}\in E(D)\ \Longleftrightarrow\
 |v-w|_1=1,\quad \sigma_v=\sigma_w,\quad \tau_v=\tau_w.
 \tag{VSE1}
\]
Thus its components have one of four pair colors. The equal-overlap graph also retains edges across which both spins change sign, and is different. The old sampled \(\Omega\) independently retains each eligible D edge with probability \(1-e^{-4\beta_c}\), and is smaller. Neither graph is substituted for D.

For every real \(R\ge1\), keep the entire original source and normalization:
\[
 \begin{split}
 G(v)&=\mathbb E_\mu[\sigma_0\sigma_v],\qquad
 w_R(x)=e^{-|x|_2^2/(2R^2)},\qquad
 V_R=\sum_{x,y}w_R(x)w_R(y)G(y-x),\\
 \nu_R(x,y)&=\frac{w_R(x)w_R(y)G(y-x)}{V_R},\\
 d_R&=\sum_{x,y}\nu_R(x,y)\mathbf1_{\{x\leftrightarrow y\ {\rm in}\ D\}},
 \qquad \kappa_R=\mathbb E_\eta d_R,\qquad
 \Theta=\eta(|D(0)|=\infty),\qquad b_D=\Theta^2/4.
 \end{split}
 \tag{VSE2}
\]
The deterministic measure \(\nu_R\) has total mass one, so \(0\le d_R\le1\). Every lattice label, including all coincidences, is retained.

**Theorem.** In this prescribed model, with all real \(R\to\infty\),
\[
 d_R\longrightarrow b_D\quad\hbox{in }L^2(\eta),\qquad
 \kappa_R\longrightarrow b_D,\qquad
 \Xi_R\longrightarrow b_D.
 \tag{VSE3}
\]
Here \(\Xi_R\) is exactly PSE's original marked, source-biased input probability of its visible parity certificate, not an untilted surrogate. PSE's existing same-input common sampler remains Q-exact and obeys
\(\limsup_R E_P^K\le b_D<(1/4)\).
The strict bound and its finite-energy constant are proved in Section 7. The theorem does not assert that \(b_D=0\).

## 2. What is adopted from the actual source interface

Write \(g(S)=\mathbb E_\mu\prod_{v\in S}\sigma_v\), with \(g(\varnothing)=1\), for every finite source set S. For an ordered physical tuple \(U=(a,b,x,y)\), write \(A=\{a\}\triangle\{b\}\), \(X=\{x\}\triangle\{y\}\), \(C=A\triangle X\), and \(s=g(A),u=g(X),z=g(C)\). Repetitions cancel only in these source sets; they do not delete tuple slots or their weights. With \(W_4(U)=w_aw_bw_xw_y\), the original input laws and mark priors are
\[
 \alpha_U=h_A\eta,\qquad \beta_U=h_C\eta,\qquad
 h_S=\frac{\mathbb B(F_S\mid\sigma,\tau)}{g(S)},\qquad
 p_R(U)=\frac{W_4(U)su}{V_R^2},\qquad
 q_R(U)=\frac{W_4(U)z}{c_RV_R^2}.
 \tag{VSE4}
\]
Here \(\mathbb B\) is NFK's actual positive physical spin/coin law; \(F_S\) is even incidence of S in every complete \(\Omega\) component; \(c_R=\mathbb E_\mu X_R^4/V_R^2\), \(X_R=\sum_xw_R(x)\sigma_x\), and \(\delta_R=(3-c_R)/2\). These are positive source-conditioned probabilities, not signed spin insertions. Independence of the two replicas is used only under \(\eta\), not under \(\alpha_U\) or \(\beta_U\).

PSE's \(H_S\) is even incidence of S in every complete D component. Its source laws satisfy \(F_S\subset H_S\), \(\beta_U(H_C)=1\), and \(\alpha_U(H_C)=\alpha_U(x\leftrightarrow y\text{ in }D)\). Its common kernel outputs a fresh original \(Q^U\) record on \(H_C\) and a fresh original \(P^U\) record off \(H_C\). These target probabilities are the existing proper-T records: physical source pairs \((\mu_A,\mu_\varnothing)\) and \((\mu_C,\mu_\varnothing)\), the same nominal initial sources \((A,\varnothing)\), and target x,y. The ordinary-completion answer is included; the next target-separating answer is excluded. No stopping rule, queried current magnitude, terminal/UI contract, or source prior is altered.

The exact paid source identity and moment estimate are
\[
 \begin{split}
 m_R&=\frac1{V_R}\sum_{a,b}w_aw_b\,
          \mathbb B(a\leftrightarrow b\text{ in }\Omega\mid\sigma,\tau),\\
 \Xi_R&=\sum_U p_R(U)\alpha_U(H_C)=\mathbb E_\eta[m_Rd_R],\\
 \mathbb E_\eta m_R&=1,\qquad
 \mathbb E_\eta m_R^2\le(c_R+1)/2=2-\delta_R\le2,\\
 e_Q^U&=0,\qquad e_P^U=\alpha_U(H_C)\operatorname{TV}(P^U,Q^U),
 \qquad E_P^K=\sum_U p_R(U)e_P^U\le\Xi_R,\qquad E_Q^K=\sum_U q_R(U)e_Q^U=0.
 \end{split}
 \tag{VSE5}
\]
These are PSE6--9 and PSE5, already proved with two separate conditional \(L^2\) contractions. Their sigma-fields are not assumed nested or commuting. The current argument adopts that exact interface and supplies a new estimate of its existing \(d_R\); it does not rederive or recertify the old source construction.

The other adopted actual-model input is VDG's at-most-one infinite D component of each fixed pair color. It follows there from the single-site DLR finite-energy bound and the classical Burton--Keane theorem, separately for each color. There may be up to four infinite components in total. We will use that precise per-color uniqueness and never assume uniqueness across different colors.

The only long-distance Ising estimates needed below are the classical infrared/MMS upper bound and critical Simon lower bound:
\[
 \frac{c}{(1+|v|_\infty)^2}\le G(v)\le
 \frac{C}{1+|v|_\infty},\qquad v\in\mathbb Z^3.
 \tag{VSE6}
\]
The value at zero is covered by \(G(0)=1\) and a change of constants. [Duminil-Copin--Panis, arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2), introduction (1.6)--(1.7), explicitly states these bounds for the original free-limit Ising correlations; it credits the older classical results. The existing GN/PSE papers already use the upper estimate. This proof only uses these coarse bounds and ordinary Gaussian sums; no critical exponent, SSW improvement, pure-power asymptotic, or unproved mixing theorem is assumed.

## 3. A finite-coordinate FKG argument supplies the needed factorization

Index all original spin coordinates by \(i=(v,r)\), where \(r=1,2\), and write \(\xi_{(v,1)}=\sigma_v,\xi_{(v,2)}=\tau_v\). The original product measure \(\eta\) is associated: each ferromagnetic Ising measure has FKG, and independent products preserve association. Its coordinate covariances equal \(G(w-v)\) within one replica and zero between replicas.

For finite coordinate sets A,B and real functions f,g supported on those sets with \(|f|,|g|\le1\), put \(L_A=\sum_{i\in A}\xi_i\), \(L_B=\sum_{j\in B}\xi_j\). A flip of one coordinate from minus to plus raises the corresponding L by 2 and changes f or g by at most 2. Thus \(L_A+f,L_A-f,L_B+g,L_B-g\) are all increasing. Applying association to the four pairs and adding the equal-sign and opposite-sign pairs yields
\[
 \begin{split}
 0&\le
 \operatorname{Cov}(L_A+f,L_B+g)+
 \operatorname{Cov}(L_A-f,L_B-g)
 =2\operatorname{Cov}(L_A,L_B)+2\operatorname{Cov}(f,g),\\
 0&\le
 \operatorname{Cov}(L_A+f,L_B-g)+
 \operatorname{Cov}(L_A-f,L_B+g)
 =2\operatorname{Cov}(L_A,L_B)-2\operatorname{Cov}(f,g).
 \end{split}
 \tag{VSE7}
\]
Consequently
\[
 |\operatorname{Cov}_\eta(f,g)|
 \le\sum_{i\in A,j\in B}\operatorname{Cov}_\eta(\xi_i,\xi_j).
 \tag{VSE8}
\]
Sets A,B may overlap; this inequality does not discard diagonal coordinates. The argument is an elementary classical association consequence, reproduced here for completeness, not a claim of a new general FKG theorem.

For \(0\le f_j\le1\) supported on finite coordinate sets \(A_j\), apply VSE8 to \(\prod_{j<k}f_j\) and \(f_k\), and telescope. The product remains bounded by one and is supported on the union. Counting each pair of coordinate sets separately only enlarges the nonnegative bound. This gives
\[
 \left|\mathbb E_\eta\prod_{j=1}^k f_j-
                  \prod_{j=1}^k\mathbb E_\eta f_j\right|
 \le\sum_{1\le i<j\le k}
       \sum_{a\in A_i,b\in A_j}\operatorname{Cov}_\eta(\xi_a,\xi_b).
 \tag{VSE9}
\]
For any fixed finite block size and fixed k, the right side tends uniformly to zero when the minimum distance between the block centers tends to infinity, because \(G(v)\to0\). This works for arbitrary bounded local events, including different color assignments. It uses FKG of the original spins; no joint association of the four color processes is claimed.

Let \(I_x^c\) indicate that x belongs to an infinite D component of color c. Let \(I_{x,L}^c\) indicate a c-colored path from x to the boundary of the radius-L maximum-norm cube, using only vertices of that cube. This is a finite-coordinate event, and local finiteness gives \(I_{x,L}^c\downarrow I_x^c\) as integer \(L\to\infty\). Translation invariance and the independent global spin flips give
\[
 \mathbb E I_x^c=\theta=\Theta/4,\qquad
 \mathbb E I_{x,L}^c=\theta_L\downarrow\theta,\qquad
 \mathbb E|I_{x,L}^c-I_x^c|=\theta_L-\theta
 \quad\hbox{for every }x,c.
 \tag{VSE10}
\]
For k equal to 2 or 4 and any fixed colors \(c_1,\ldots,c_k\), the difference between the products of the finite-arm and infinite indicators has expectation at most \(k(\theta_L-\theta)\). Their products of expectations differ by at most the same amount. At fixed L use VSE9, then let L increase. It follows that
\[
 \lim_{M\to\infty}\ \sup_{\min_{i<j}|x_i-x_j|_\infty>M}
 \left|\mathbb E_\eta\prod_{i=1}^k I_{x_i}^{c_i}-\theta^k\right|=0,
 \qquad k=2,4.
 \tag{VSE11}
\]
This explicit order of approximation is important: the infinite-cluster indicators are not local functions, and a cylinder-mixing statement alone is not substituted for their factorization. There is no claimed quantitative rate in VSE11.

## 4. The original Gaussian pair weights separate their coordinates

For clarity, the weak deterministic estimates needed for the averaging argument are proved directly from VSE6. Gaussian lattice sums give \(\sum_xw_R(x)\le CR^3\) for all real \(R\ge1\). With \(F_R(x)=\sum_yw_R(y)G(y-x)\), split the displacement at radius R. The inside sum is at most \(C R^2\) by the upper bound and the three-dimensional shell count; outside, \(G(y-x)\le C/R\), giving at most \(C R^2\) again. For the lower bound on V, restrict both x and y to the cube \(|x|_\infty,|y|_\infty\le R\). There are at least \(cR^6\) ordered pairs, both Gaussian weights are bounded below, and VSE6 gives \(G(y-x)\ge cR^{-2}\). Hence
\[
 \sum_xw_R(x)\le CR^3,\qquad
 \sup_x F_R(x)\le CR^2,\qquad V_R\ge cR^4.
 \tag{VSE12}
\]
All constants are independent of real R. The finitely many small-radius lattice effects are covered by changing constants. These estimates are weaker than some already paid GN/PSE estimates and need only the displayed classical bounds.

The two coordinate marginals of \(\nu_R\) coincide. Writing their common value as \(\rho_R\),
\[
 \rho_R(x)=\frac{w_R(x)F_R(x)}{V_R}\le CR^{-2}w_R(x)\le CR^{-2}.
 \tag{VSE13}
\]
By Cauchy--Schwarz and translation invariance of the lattice sum,
\(\sum_xw_R(x)w_R(x+v)\le\sum_xw_R(x)^2\le CR^3\).
Therefore, for integer \(L\ge1\),
\[
 \nu_R\{|x-y|_\infty\le L\}
 \le \frac{CR^3}{V_R}\sum_{|v|_\infty\le L}G(v)
 \le C\frac{(1+L)^2}{R}.
 \tag{VSE14}
\]
The same bound handles all repeated labels instead of removing them from the sum.

To compute a second moment of \(d_R\), use two independent copies of the deterministic pair index distribution \(\nu_R\), with coordinates \(Z_1,Z_2\) and \(Z_3,Z_4\). This is bookkeeping for the exact product of two Gaussian sums, not a change of either original sourced input law. Each of the four cross-pair pairs has two independent \(\rho_R\) marginals, so its probability of separation at most L is bounded by \(C(1+L)^3/R^2\), using VSE13. A union bound, also retaining the two internal pairs, gives
\[
 (\nu_R\otimes\nu_R)
 \left\{\min_{i<j}|Z_i-Z_j|_\infty\le L\right\}
 \le C\frac{(1+L)^2}{R}
       +C\frac{(1+L)^3}{R^2}.
 \tag{VSE15}
\]
In particular all four coordinates separate in probability at every fixed distance threshold.

Here is the precise averaging principle used below. If a bounded deterministic function of k positions tends uniformly to a constant as their minimum separation tends to infinity, split its average at a fixed separation threshold M. The far part differs from that constant by at most its uniform error; the near part is bounded by twice the supremum norm times the near probability in VSE14 or VSE15. First let all real R increase at fixed M, then let M increase. This proves convergence of its \(\nu_R\) or \(\nu_R\otimes\nu_R\) averages, without invoking dominated convergence for changing index measures.

## 5. Finite and infinite components in the random energy

On one event of eta-probability one, VDG's per-color uniqueness holds for every color and every lattice vertex. Thus, for all x,y on that event,
\[
 \mathbf1_{\{x\leftrightarrow y\text{ in }D\}}
 =\sum_c I_x^c I_y^c+
   \mathbf1_{\{x\leftrightarrow y\text{ in }D,\ |D(x)|<\infty\}}.
 \tag{VSE16}
\]
If both infinite indicators of one color are one, uniqueness makes the two vertices connected. Conversely an infinite connecting component has their common color. The remaining term is exactly a finite component. This includes x=y. Countability makes the common null-set choice harmless for every Gaussian sum.

Let \(t_R=\sum_{x,y}\nu_R(x,y)\sum_c I_x^c I_y^c\), and \(r_R=d_R-t_R\). Then \(0\le t_R,r_R\le1\) and \(r_R\ge0\). Write
\(a_{\mathrm{fin}}(L)=\eta(|D(0)|<\infty,\ D(0)\text{ reaches distance at least }L)\).
Each finite component has finite radius, so \(a_{\mathrm{fin}}(L)\downarrow0\). At displacements larger than L, a finite connecting component must realize that event at its first endpoint. Stationarity and the total mass of \(\nu_R\) give
\[
 0\le \mathbb E_\eta r_R
 \le C\frac{(1+L)^2}{R}+a_{\mathrm{fin}}(L).
 \tag{VSE17}
\]
At fixed L let R tend to infinity, then let L tend to infinity. Consequently \(\mathbb E r_R\to0\); since \(r_R^2\le r_R\), also \(\|r_R\|_2\to0\). This only discards the vanishing finite-component contribution after averaging. It does not assume that all components are finite.

By VSE11 with k=2 and the averaging principle after VSE15,
\[
 \mathbb E_\eta t_R
 =\sum_c\sum_{x,y}\nu_R(x,y)\mathbb E_\eta[I_x^cI_y^c]
 \longrightarrow 4\theta^2=b_D.
 \tag{VSE18}
\]
Likewise the exact square is
\[
 \mathbb E_\eta t_R^2
 =\sum_{c,d}\sum_{x_1,x_2,x_3,x_4}
      \nu_R(x_1,x_2)\nu_R(x_3,x_4)
      \mathbb E_\eta[I_{x_1}^cI_{x_2}^cI_{x_3}^dI_{x_4}^d]
 \longrightarrow 16\theta^4=b_D^2.
 \tag{VSE19}
\]
All summands are nonnegative and bounded by summable probability weights. No same-color assumption is made between c and d; VSE11 covers their joint product. The limits and \(\|r_R\|_2\to0\) imply
\[
 \|d_R-b_D\|_2
 \le\|r_R\|_2+\|t_R-b_D\|_2\longrightarrow0.
 \tag{VSE20}
\]
This proves the first two assertions of VSE3 for all real scales.

The same ingredients also identify the unsmoothed two-point limit. By VSE16, stationarity, VSE11 with k=2, and the finite-radius tail bound, as \(|v|_\infty\to\infty\),
\[
 K_D(v):=\eta(0\leftrightarrow v\text{ in }D)
 \longrightarrow 4\theta^2=\Theta^2/4.
 \tag{VSE21}
\]
For the finite-component term one may use \(a_{\mathrm{fin}}(\lfloor|v|_\infty/2\rfloor)\); for bounded v no limiting statement is used. VSE21 alone identifies the mean energy limit, but the four-position argument is what also pays its fluctuations and hence the actual varying source bias.

## 6. Restoring the source bias without an independence assumption

Using precisely VSE5, with \(\mathbb E m_R=1\),
\[
 |\Xi_R-b_D|
 =|\mathbb E_\eta[m_R(d_R-b_D)]|
 \le(\mathbb E_\eta m_R^2)^{1/2}\|d_R-b_D\|_2
 \le\sqrt2\,\|d_R-b_D\|_2\longrightarrow0.
 \tag{VSE22}
\]
The two factors are functions of the same original spin pair and need not be independent. Uniform \(L^2\) control of \(m_R\), not a replacement by its mean inside a product, justifies this step. In particular \(\Xi_R-\kappa_R\to0\), and if \(\Theta>0\) then \(\Xi_R/\kappa_R\to1\). No corresponding relative assertion is made when both limits vanish.

This upgrades PSE's square-root upper comparison to the exact original source-biased limiting certificate mass, and upgrades VDG's interval \([\Theta^2/4,\Theta]\) for the possible mean-energy limits to a single value. These two earlier results remain valid with their original scopes. There is no claim that the classical mixing or uniqueness mechanism itself is new.

## 7. A strict quarter ceiling, with its limited interpretation

Let \(\epsilon=(1+e^{12\beta_c})^{-1}\), as in VDG. The actual single-site DLR conditional probability for either requested value of one original replica is at least epsilon. Iterating by conditioning down and the tower property gives probability at least \(\epsilon^7\) for the finite pattern
\[
 \sigma_0=+1,\qquad
 \sigma_v=-1\ \hbox{at each of the six nearest neighbors of }0.
 \tag{VSE23}
\]
More explicitly, in any ordering of these seven sites, the conditional probability of the next requested value given the previously requested values is the conditional expectation of its full single-site DLR probability, hence is at least epsilon. Multiplying the seven sequential probabilities proves the bound. No independence of neighboring spins is assumed, and tau is left unrestricted.

On this pattern no D edge is incident to 0, regardless of tau. Therefore \(D(0)=\{0\}\) and
\[
 \Theta\le1-\epsilon^7,\qquad
 b_D\le\frac{(1-\epsilon^7)^2}{4}<\frac14,\qquad
 E_Q^K=0,\qquad
 \limsup_{R\to\infty}E_P^K
 \le b_D\le\frac{(1-\epsilon^7)^2}{4}.
 \tag{VSE24}
\]
This is an unconditional strict improvement on the formerly available quarter *upper ceiling* for the same full-spin statistical sampler. The constant is small, and the argument supplies no effective scale beyond which a chosen strict bound holds.

For an exact comparison of certificate masses, let \(J_R=\sum_U p_R(U)\alpha_U(J_C)\) be PSK's older spin-parity trigger mass, where \(J_C=\{\prod_{v\in C}\sigma_v=\prod_{v\in C}\tau_v=1\}\). PSK proves \(J_R\to1/4\). Since \(H_C\subset J_C\), the present result gives
\[
 J_R-\Xi_R\longrightarrow \frac14-\frac{\Theta^2}{4}
 \ge\frac{1-(1-\epsilon^7)^2}{4}>0.
 \tag{VSE25}
\]
This is a strict reduction of original input trigger mass. The actual error formula still contains \(\operatorname{TV}(P^U,Q^U)\). That factor can be small on the removed part; it cannot be deleted for a lower bound on either error or on their difference. In particular VSE25 does not prove strict separation of the actual PSK and PSE errors, and positive Theta would not prove a positive lower bound on an optimal kernel error.

## 8. Scope, limits, and bounded research outcome

Every spin quantity is defined directly under the already constructed infinite critical free state. At fixed R, the full Gaussian is summable; all sums in VSE2 are finite, \(0\le d_R\le1\), and the adopted m_R has the actual moment bound VSE5. The formulas for its sourced target laws involve finite source sets, even when D has infinite components. Countable connectivity events and finite-arm approximations suffice; no continuity of an infinite event under a changing finite-volume law is used. If finite support is used to justify the old source identities, it is restored at fixed R with the original V_R as already paid in PSE. The new limits are then all-real R limits, with the arm or separation threshold held fixed first. They do not require a dyadic family, an SQ extraction, a change of profile, or a defect assumption.

The result leaves the sign of Theta unresolved. Together with VDG it still gives vanishing visible-domain energy exactly when Theta is zero; the source-biased certificate mass now has the same zero-versus-positive limiting criterion. The actual sampler error is only upper-bounded by that certificate mass, so its vanishing is not asserted to be equivalent to nonpercolation.

The strict event-mass gain and exact limit do not pay an \(o(\delta_R)\) estimate, a selected original-spin realization, an online or finite sampler, or a current-history response. Unbounded completed weights still require their own weighted-error or uniform-integrability control, with the original future-answer conditional factor retained. There is no new positive native capture, non-Gaussian amplitude, full scaling limit, fixed pure-power normalization, OS reconstruction, or conformal covariance theorem here.

The bounded deduplication checked all thirteen current unit publication-tree inventories and selected ENTRY navigation, then read the two additional graph/percolation filename hits in full. Defect's colored-cluster nonpercolation concerns sampled colored bonds; the 3.3.1 noise-percolation note concerns independent squared-bond information comparisons. Neither supplies this actual-D energy/source-bias limit in the read texts. The directly opened numerical hard-constraint paper uses a two-dimensional square lattice. The opened three-dimensional random-bond paper distinguishes the unthinned equal-overlap graph from diluted CMRJ bonds. Their assertions were not imported as a theorem about D. This is a bounded source comparison, not a literature-wide novelty or absence certificate.

The accompanying metadata records exact main/source identities, actual read ranges and times, the fixed main checkpoints, independent formation, and the still-pending external review. The new contribution claimed here is the above application to the existing actual-D Gaussian energy and actual source-biased certificate, using classical correlation/association/uniqueness inputs with all probability laws retained.

Direct source navigation at the checked main checkpoint: [PSE](https://github.com/TheorySwampland/ising-model/blob/5caa01f7aaa15159873423d7557be3c65be16aa8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/visible-domain-energy-and-source-biased-simulation.md), [VDG](https://github.com/TheorySwampland/ising-model/blob/5caa01f7aaa15159873423d7557be3c65be16aa8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/critical-visible-domains-and-geometric-energy.md), [PSK](https://github.com/TheorySwampland/ising-model/blob/5caa01f7aaa15159873423d7557be3c65be16aa8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/physical-spin-parity-and-whole-record-approximation.md), [NFK](https://github.com/TheorySwampland/ising-model/blob/5caa01f7aaa15159873423d7557be3c65be16aa8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/natural-fk-input-and-original-prefix-kernel.md), and [GN](https://github.com/TheorySwampland/ising-model/blob/5caa01f7aaa15159873423d7557be3c65be16aa8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/general-mark-overlap-and-gaussian-record-approximation.md). Their exact blobs, complete author read scopes, relevant full reviews, and the additional primary/source boundaries are in the paired metadata.
