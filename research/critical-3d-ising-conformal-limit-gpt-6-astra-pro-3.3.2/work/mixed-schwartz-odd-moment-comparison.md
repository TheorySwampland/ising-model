# Mixed Schwartz sources: a direct joining floor and total-odd moment comparison

Research date: 2026-10-08 UTC. Unit Ising 3.3.2. New mathematical contribution by root. This manuscript extends the current-mass comparison to four arbitrary fixed nonzero nonnegative Schwartz source profiles and a separate nonnegative Schwartz observer. It proves no convergence of the spin field's Schwartz mixed moments. The [complete non-author review](review-mixed-schwartz-odd-moment-comparison.md), [source index](../input/batch41-source-index.json) and [checks guide](../checks/README.md) record the proof reconstruction, exact source scope and publication checks. The original fixed critical Ising scaling-limit problem remains open.

The two new ingredients are an elementary original-current joining floor of order exp(-C R), valid even for disjoint profiles, and an l1 central-difference estimate for the full nonbacktracking kernel. Together with the retained weighted exploration mechanism they give, on the unchanged mixed-source collision-conditioned law, for every fixed finite p>=1,
\[
 \|O_{g,R}\|_p\le \|M_{g,R}\|_p
 \le121\|O_{g,R}\|_p+C_{\boldsymbol f,g,p}R
 =121\|O_{g,R}\|_p+o(\chi_R).
 \tag{MQ1}
\]
Only the last equality uses the retained non-strict susceptibility growth. No susceptibility-scale upper bound on either moment, positive lower quantile, positive unconditioned joining probability, native odd-component capacity or conformal statement is asserted.

## 1. Exact mixed-source law, with all physical repetitions

Fix f_1,f_2,f_3,f_4 in the real Schwartz class on R^3, all nonnegative and nonzero. They may be different, overlap, coincide, or have disjoint supports. Put f_{i,R}(x)=f_i(x/R), for real R>=1, and fix a separate g>=0 in the Schwartz class, with g_R(x)=g(x/R). If g=0 all observer conclusions are trivial; below assume A_g=||g||_infinity>0. In the prescribed infinite critical free nearest-neighbor state on Z^3 set
\[
 \begin{gathered}
 X_{i,R}=\sum_x f_{i,R}(x)\sigma_x,\quad
 W_{i,R}=\sum_x f_{i,R}(x),\quad W_{g,R}=\sum_x g_R(x),\\
 V_{ij,R}=\langle X_{i,R}X_{j,R}\rangle,\quad
 M_{4,R}=\langle X_{1,R}X_{2,R}X_{3,R}X_{4,R}\rangle,\\
 D_R=V_{12,R}V_{34,R}+V_{13,R}V_{24,R}
           +V_{14,R}V_{23,R}-M_{4,R}.
 \end{gathered}
 \tag{MQ2}
\]
All sums converge absolutely; |X_i,R|<=W_i,R. Standard lattice sampling of Schwartz decay, also proved below in the slightly stronger translated form, gives W_i,R<=C_i R^3 and W_g,R<=C_g R^3.

Write G(a,b)=<sigma_a sigma_b>. Q_R first samples the ordered four physical occurrences with weight
\[
 \frac{\prod_{i=1}^4 f_{i,R}(x_i)\,G(x_1,x_2)G(x_3,x_4)}
      {V_{12,R}V_{34,R}},
 \tag{MQ3}
\]
then samples the two independent original currents with respective parity sources {x_1} triangle {x_2} and {x_3} triangle {x_4}. All repeated and cancelled occurrences remain physical roots. Let E_4 be the event that all four occurrences are in one positive-support component of k=n_1+n_2, K=C_{x_1}(k), and let B_K be its vertices incident to a total-odd edge of k inside K. Switching with arbitrary physical labels gives
\[
 \delta_R=Q_R(E_4)=\frac{D_R}{2V_{12,R}V_{34,R}},\quad
 \widehat Q_R=Q_R(\,\cdot\,|E_4),\quad
 M_{g,R}=\sum_{z\in K}g_R(z),\quad
 O_{g,R}=\sum_{z\in B_K}g_R(z).
 \tag{MQ4}
\]
The denominators are positive for sufficiently large R; the strict positive lower bound for D_R will be proved directly in Section 2. The source profiles and their pairing in (MQ3) are fixed throughout.

For the finite-volume proof use a free lattice box H, its couplings beta_c, and the source restrictions f_i,R|_H. No finite box is claimed to contain the full support of a noncompact profile. Every moment in (MQ2) is then defined with the finite sums over H, giving V_ij,H, M_4,H and D_H. The same finite identities (MQ3)--(MQ4) apply whenever the normalizers are positive.

An auxiliary law assigns the tuple weight product_i f_i,R(x_i) <sigma_S>_H /M_4,H, where S is the XOR of all four physical marks, then samples original independent currents with sources (S,empty). Its total-current/mark law on E_4, after conditioning, equals the original conditional law in (MQ4). Indeed, for a fixed total multiplicity k, replace each edge by k_e labelled copies. A feasible coloring with either source allocation has 2^{sum_e k_e-|V(H)|+c(k)} solutions on E_4. The tuple correlation factors cancel the sourced-current partition functions. This count includes repetitions and isolated all-coincident roots. Thus
\[
 q_{\mathrm{aux},H}=\frac{D_H}{2M_{4,H}},\qquad
 \mathcal L_{\mathrm{aux}}(x,k\mid E_4)
       =\mathcal L_{Q_H}(x,k\mid E_4).
 \tag{MQ5}
\]
This changes only a proof representation on E_4; it does not replace the original delta_H by q_aux,H, and it says nothing about equality of the two individual color splits.

## 2. A direct exponential joining floor in the original two currents

Choose fixed z_i in R^3 with f_i(z_i)>0. For every sufficiently large real R choose x_i,R in Z^3 within l-infinity distance 1 of R z_i. By continuity, f_i,R(x_i,R)>=m_i>0 uniformly in those R. Join the four geometric vertices by a nearest-neighbor tree T_R with vertex set A_R, obtained by taking three coordinate paths from x_1,R to the other marks and deleting cycles. Then
\[
 |E(T_R)|\le C_{\boldsymbol f}R,\quad
 |A_R|=|E(T_R)|+1\le C_{\boldsymbol f}R+1.
 \tag{MQ6}
\]
Coincidences require no extra vertices. When all four marks coincide the tree is the singleton root with no edge. Let F_R be all edges of H incident to A_R. In Z^3, |F_R|<=6|A_R|. Take H large enough to contain the tree.

Let P_12 and P_34 be the unique tree paths between the corresponding physical marks, empty for an equal pair. On every tree edge prescribe
\[
 n_{1,e}=2+{\bf1}_{\{e\in P_{12}\}},\qquad
 n_{2,e}={\bf1}_{\{e\in P_{34}\}},
 \tag{MQ7}
\]
and set both currents to zero on F_R minus E(T_R). On the vertex complement H\A_R sum two unrestricted vacuum currents. The first prescribed boundary is {x_1,R} triangle {x_2,R}; the second is {x_3,R} triangle {x_4,R}. Their union contains the whole tree and therefore E_4. These are positive contributions under the ORIGINAL sourced-current weights, not a spin approximation or a different measure chosen for convenience.

For beta=beta_c>0 define
\[
 c_\beta=\min\{1,\beta^2/2,\beta^3/6,\beta^3/2,\beta^4/6\}>0.
 \tag{MQ8}
\]
Every tree edge's product weight w(n_1)w(n_2) is at least c_beta, since the two prescribed counts are one of (2,0),(3,0),(2,1),(3,1). Let Z_0(L)=sum_{partial n=empty} w_L(n) be the normalized zero-field partition function, equivalently 2^{-|V(L)|} times the spin partition function. If d_H(x_1,x_2,x_3,x_4) denotes the pointwise four-point deficit, the arbitrary-label switching identity and this positive subfamily give
\[
 \frac{d_H(x_{1,R},x_{2,R},x_{3,R},x_{4,R})}{2}
 \ge c_\beta^{|E(T_R)|}
       \left[\frac{Z_0(H\setminus A_R)}{Z_0(H)}\right]^2.
 \tag{MQ9}
\]
The common raw normalization is Z_0(H)^2: the joined raw current mass for this fixed tuple is d_H Z_0(H)^2/2. This explicitly retains that factor.

Averaging uniformly over the removed spins, each removed interaction has exponential at most e^beta, so
\[
 Z_0(H)\le e^{\beta|F_R|}Z_0(H\setminus A_R).
 \tag{MQ10}
\]
No factor 2^{|A_R|} remains because these are normalized spin partitions. This elementary bound holds uniformly over all surrounding boxes. Equations (MQ6)--(MQ10) imply d_H/2>=c exp(-C R). The pointwise four-point deficit is nonnegative for EVERY tuple by switching, so retain just this chosen tuple in its nonnegative source sum. Multiplying by product_i m_i proves
\[
 D_H\ge c_{\boldsymbol f}e^{-C_{\boldsymbol f}R}>0,\qquad
 0<M_{4,H}\le\prod_i W_{i,R}\le C_{\boldsymbol f}R^{12}.
 \tag{MQ11}
\]
The strict positivity of M_4,H also follows from (MQ5): the joined raw mass is contained in its auxiliary total raw mass. The same source path argument gives positive V_12,H,V_34,H; alternatively positivity follows directly from positive spin correlations along the finite tree. Constants do not depend on H once it contains the chosen tree, and all statements concern sufficiently large R.

Using (MQ5), in particular q_aux,H<=1, gives the useful normalized conclusion
\[
 1\le\frac{2M_{4,H}}{D_H}
     \le C_{\boldsymbol f}R^{12}e^{C_{\boldsymbol f}R},\qquad
 \log\frac{2M_{4,H}}{D_H}\le C'_{\boldsymbol f}R.
 \tag{MQ12}
\]
The fixed-R limit preserves these inequalities. This floor can be exponentially small: it is not a positive scale-uniform Binder or joining amplitude. It is weaker than the diagonal polynomial floor available when all four sources coincide, but it works with arbitrary disjoint profiles. No monotonicity theorem for a restricted current coefficient, no orientation law and no infinite clock construction is a premise of this argument.

## 3. The full nonbacktracking observer kernel

Use p'=19/100, rho=5p'=19/20, theta=1/4000 as in WX. Let w_R=g_R/A_g, so 0<=w_R<=1, and let phi_R(v,a) be the WX full-lattice nonbacktracking resolvent with first step forbidden towards the adjacent parent a:
\[
 \begin{gathered}
 \phi_R(v,a)=\sum_{n\ge0}(p')^n
   \sum_{\substack{v_0=v,\ v_1,\ldots,v_n\\
          v_1\ne a,\ v_{j+1}\ne v_{j-1}}}w_R(v_n),\\
 \phi_{0,R}(v)=w_R(v)+p'\sum_{u\sim v}\phi_R(u,v),\\
 b_{g,R}(v)=g_R(v)+A_g\sum_{u\sim v}\phi_R(u,v).
 \end{gathered}
 \tag{MQ13}
\]
Paths always run on the full Z^3 lattice even when the current lies in a finite box. They may revisit earlier vertices but never immediately reverse an edge. Absolute convergence, nonnegativity and the first-step recurrence give 0<=phi<=20, 0<=phi_0<24. By Tonelli and translation of path endpoints,
\[
 \sum_v b_{g,R}(v)=121W_{g,R}.
 \tag{MQ14}
\]
Equivalently, writing P for a nonbacktracking path of length ell from v, and u(P) for its displacement,
\[
 b_{g,R}(v)=g_R(v)+
   \sum_{\ell\ge1}(p')^{\ell-1}\sum_{P:\,|P|=\ell}g_R(v+u(P)).
 \tag{MQ15}
\]
There are 6 times 5^{ell-1} such paths for ell>=1. Their total coefficient is 120, independently of v. The six-direction sum is essential to the cancellation below; no cancellation is asserted for an individual incoming-parent resolvent.

Here is a uniform translated-sampling lemma. If h is a Schwartz function, then for every R>=1
\[
 \sup_{s\in\mathbb R^3}\sum_{v\in\mathbb Z^3}|h(v/R+s)|
       \le C_hR^3.
 \tag{MQ16}
\]
To prove it, by translating the lattice index reduce s to a cell with each coordinate in [0,1/R). A Schwartz bound |h(y)|<=C_N(1+|y|)^{-N}, N>3, and the bounded cell shift reduce the sum to sum_v(1+|v|/R)^{-N}. Partition by lattice shells jR<=|v|_infinity<(j+1)R; the shell count is at most C R^3(j+1)^2 after enlarging the first shell constant, and the series sum_j(j+1)^{2-N} converges. Choosing N>3 proves the statement. It applies to g and to each second derivative of g, with a maximum over the nine derivatives absorbed into the constant.

For any integer displacement u, the exact one-dimensional central-difference formula along that vector gives
\[
 \begin{split}
 &\sum_v|g_R(v+u)+g_R(v-u)-2g_R(v)|\\
 &\quad\le R^{-2}|u|_1^2
     \int_{-1}^{1}(1-|t|)
       \sum_v\max_{i,j}|\partial_{ij}g(v/R+t u/R)|\,dt
 \le C_g R|u|_1^2 .
 \end{split}
 \tag{MQ17}
\]
Pair each full path with its reflection u to -u. Subtract 121g_R in (MQ15), insert one half of the central difference, use |u(P)|_1<=ell, and sum the convergent geometric second moment. This proves the deterministic global estimate
\[
 \sum_v|b_{g,R}(v)-121g_R(v)|
 \le 3C_g R\sum_{\ell\ge1}\ell^2\rho^{\ell-1}
 \le C'_g R.
 \tag{MQ18}
\]
This bound needs no compact support, exponential tail envelope, moving truncation or pointwise lower bound for g. Smoothness and Schwartz summability of its Hessian suffice.

## 4. Weighted exploration before joining, and its exact cost

The retained finite WX source allocation and parity calculation works for every ordered tuple of physical marks. Conditional under the auxiliary (S,empty) law on the tuple and the entire total parity, each unforced even edge has conditional occupied probability at most 3/16, including after any previously queried edge history. The source boundary is already compatible with each total-parity component. This is exactly the before-E_4 conditional bound of WX and SO, using their retained critical-temperature estimate. It is not a bound under the collision-conditioned law.

For completeness the weighted supermartingale uses only 0<=w_R<=1 and thus does not need a compact indicator observer. Explore C_{x_1} using one initial root with queue weight phi_0,R(x_1). Every later discovered vertex has its incoming-parent weight phi_R(v,a). When processing a vertex not incident to total parity, there are at most five unqueried children (six at the root). Their nonnegative queue weights h_i are at most 20. Since p=3/16 and theta=1/4000,
\[
 p(e^{\theta h}-1)\le
       \frac{p\theta h}{1-20\theta}
       \le p'\theta h,\qquad 0\le h\le20.
 \tag{MQ19}
\]
Sequential edge conditioning and the resolvent recurrence show that the exponential of theta times [processed w-mass + remaining queue mass - accumulated odd-vertex charges] is a nonnegative supermartingale. At each processed total-odd incident vertex charge the deterministic value b_g,R(v)/A_g. Even if all its children are occupied, this charge dominates their six possible queue weights plus its own w_R(v), so the step's exponent cannot increase after subtracting the removed queue value. At a non-odd vertex the recurrence and (MQ19) give the conditional supermartingale step. Already discovered neighbors and neighbors outside H only remove nonnegative children.

The finite exploration terminates with empty queue. With lambda_g=theta/A_g it gives, under the auxiliary law conditional on any tuple and total parity,
E exp{lambda_g[M_g(C_{x_1})-sum_{v in B_{C_{x_1}}}b_g,R(v)]}<=exp(24theta).
There is one root, not four separately restarted explorations. Averaging and restricting this nonnegative exponential to E_4, then dividing by (MQ5), gives on the ORIGINAL conditioned law
\[
 \begin{gathered}
 Z_{g,H}=M_g(K)-\sum_{v\in B_K}b_{g,R}(v),\qquad
 -121W_{g,R}\le Z_{g,H}\le W_{g,R},\\
 {\mathbb E}_{\widehat Q_H}e^{\lambda_g Z_{g,H}}
     \le e^{24\theta}\frac{2M_{4,H}}{D_H}.
 \end{gathered}
 \tag{MQ20}
\]
The deterministic fixed-R bounds are uniform in H. They will justify the critical passage. The original unconditioned normalization remains D_H/(2V_12,H V_34,H).

## 5. Fixed-R passage with noncompact source profiles

First hold R fixed. Each f_i,R and g_R is in lattice l1. The finite source moments converge to those in (MQ2): truncate the source sums to a fixed finite set, pass local spin moments there, then bound each discarded term by the corresponding l1 tail and the other W_j,R. This gives V_ij,H to V_ij,R, M_4,H to M_4,R and D_H to D_R. The uniform positive lower bound (MQ11) implies D_R>0.

For a fixed ordered tuple, retain the SO/WX local integer-current convergence and finite-component screen in the prescribed critical state. The original sourced currents are finite-local tilts/modifications of vacuums, so their relevant total-support components are almost surely finite. The complete marked-category record probabilities converge on each atom; their limiting countable masses sum to one, giving total variation. These are retained fixed-source results, not a newly asserted estimate uniform over all marks or R.

It remains to justify the now countably infinite endpoint mixture. Its Q_H tuple weights converge pointwise to (MQ3), and are dominated by a fixed multiple of product_i f_i,R(x_i), after taking H large enough that V_12,H V_34,H is bounded below. The dominating tuple series is summable. Therefore the tuple probabilities converge in l1 and their tails outside a sufficiently large finite set of tuples are uniformly small. On that finite set the fixed-tuple complete-record TV results apply. Combining these two truncations proves TV for the whole original mixture. All relevant components remain finite almost surely by this countable mixture. The physical event E_4 is record measurable, and its positive probabilities converge to delta_R; conditioning therefore preserves TV.

No distribution for an infinite exterior parity field is assumed in this argument. A complete finite K-category record determines M_g(K), B_K and the sum of the deterministic b_g,R weights, even with noncompact observer g. Their absolute bounds are W_g,R, W_g,R and 121W_g,R, respectively. Thus at this fixed R the exponential in (MQ20) is uniformly bounded by a deterministic finite constant. Its expectation passes by record TV; the spin normalizers pass by the preceding l1 argument. This proves (MQ20) in the actual infinite critical law, with M_4,R,D_R. Only after completing this passage will R grow.

## 6. Moment criteria and the remaining open question

Set
\[
 a_R=24A_g+\lambda_g^{-1}
               \log\frac{2M_{4,R}}{D_R}.
 \tag{MQ21}
\]
It is nonnegative and at most C_f,g R for sufficiently large R by (MQ12). Exponential Markov in the actual infinite-law (MQ20) gives
P(Z_g,R>a_R+t)<=exp(-lambda_g t), t>=0.
In particular for every fixed finite p>=1,
\[
 \|(Z_{g,R})_+\|_p
 \le a_R+\lambda_g^{-1}\Gamma(p+1)^{1/p}.
 \tag{MQ22}
\]
Indeed apply Minkowski to Z_+<=a_R+(Z_+-a_R)_+ and integrate the exponential tail of the latter. This formula is valid for real p>=1, not just integer p.

Pointwise (MQ18) yields
\[
 (M_{g,R}-121O_{g,R})_+
 \le (Z_{g,R})_++C_gR.
 \tag{MQ23}
\]
Combining (MQ21)--(MQ23) proves its Lp norm is at most C_f,g,p R. Since 0<=O_g,R<=M_g,R and M_g,R<=121O_g,R+(M_g,R-121O_g,R)_+, Minkowski proves (MQ1). The retained SG estimate for the original ordinary susceptibility
\[
 \chi_R=\sum_{\|x\|_\infty\le R}G_c(0,x)
         \ge cR^{4/3}
 \tag{MQ24}
\]
implies R/chi_R to zero along all sufficiently large real R. This is the only large-scale susceptibility input here.

For each fixed p, finiteness of the limsup of E_hat(M_g,R/chi_R)^p is therefore equivalent to finiteness of the corresponding total-odd observer moment. The profile constants and the fixed p may affect the bound. This is an equivalence of two moment budgets not established here in general under the SAME source/current law. It is not a proof that either is bounded, and it does not claim uniformity in p or an L-infinity comparison.

There is also a direct structural tail bound: for a fixed finite constant C_f,g sufficiently large and every t>=0,
\[
 \widehat Q_R(M_{g,R}>121O_{g,R}+C_{\boldsymbol f,g}R+t)
             \le e^{-\lambda_g t}
 \quad\text{for sufficiently large real }R.
 \tag{MQ25}
\]
For each fixed epsilon>0, eventually C_f,g R<=epsilon chi_R/2, so the probability that M_g,R-121O_g,R exceeds epsilon chi_R is at most exp(-lambda_g epsilon chi_R/2). This is a tail for the additive discrepancy between two random quantities; it supplies no lower tail for M_g,R itself.

The known self-source compact-profile first-moment theorem is a separate input and does not automatically give a first-moment bound for arbitrary mixed Schwartz sources. No such mixed-source first-moment bound is claimed. No positive quantile follows without a mean lower bound and suitable higher control. Returning to Q_R retains the exact delta_R in (MQ4), which the exp(-C R) floor does not bound away from zero. Total-odd vertices refer to the XOR parity of the sum of the two currents; they are not the union of the two individual odd fields and not a native first-current component.

## 7. Source scope and authorship

This manuscript is a root mathematical contribution, including the forced original-current tree floor, noncompact-source fixed-R extension and global translated-Hessian comparison. At its original author freeze independent review was pending. Frontier_intake subsequently supplies the complete non-author reconstruction and suggested the scope wording that the general moment budgets are not established here, preserving the known compact self-source first-moment subcase. Its earlier WX/WQ authorship and retained-input roles are disclosed separately; that history is not an independent review of its own older work. No external historical novelty claim is made.

The retained weighted exploration input WX is own work/self-source-weighted-odd-exploration.md, actual canonical blob b3b0120663fcc0d70052790356d7f9bb1b4e3ac7, 27,236 bytes /323 LF, SHA-256 cbf77fe9b5b1392e13342a50b785a726e5b3918e23a41dbe5aa2d7d2982f46b2, published in research commit 994eb50d57209c2b8093683e36805397c82ae1a6. Its actual complete string was fetched again during this work; kernel definitions and exact numerical constants in lines 90--117 were freshly read. Its previously reconstructed finite conditional edge bound, coefficient allocation and supermartingale mechanism are retained inputs, and the weight-dependent steps are rederived above. Root contributed to WX, so this reuse is not an additional non-author review.

The prior compact self-source WQ result is own work/self-source-odd-moment-reduction.md, actual canonical blob 2627fdfbd0e6edea63db53fb38fc0cea8c16f0f6, 26,905 bytes /317 LF, SHA-256 52f61f5e6c52dbd43a25693444506047093d14161919320aa314bf9078c62a56, research commit 3065564e6385d14ac8d2e7a7eef2978d80ae2c74. Root contributed its full-path symmetry sharpening and completely read the final mathematical version and review during batch 39. The present global l1 central-difference proof generalizes that symmetry argument. WQ's positive-cone fourth-deficit observer comparison and sharper compact self-source L2 error are NOT premises here.

The category-record passage is the retained SO, own work/self-source-total-odd-occupation.md, actual canonical blob fe5f9d83bfc8a0b9c00ec1a26f246e1ae544a701, 24,186 bytes /294 LF, SHA-256 34c099a14521cb9250e3de4ddf7e611354c96a01b5b11b690a316c31a300ed3a. Its screen/local-current inputs and the critical-temperature bound retain their previously documented source scope; no fresh full primary proof audit is claimed in this draft. The non-strict susceptibility consequence is credited to own review-susceptibility-growth-adoption.md, blob 22771a99697143861cf82558d14db4f56ecc305f, 8,468 bytes /164 LF, SHA-256 1bbadb9814e272441096295fc158815b0e71328d513f84c28a67d9243356c67a. No stronger susceptibility exponent, spin anomalous dimension or regularly varying asymptotic is assumed.

The new CK stopping-core result and the peer query/entropy results are not mathematical premises of MQ. Their remaining average-cost budgets are not silently closed by this moment comparison. The original target still requires a fixed pure-power field normalization, full all-real-mesh limit, all Schwartz mixed moments of that field, non-Gaussianity, OS/clustering, separated smooth correlators and full conformal covariance. This draft addresses a specific auxiliary current-mass criterion only.

At the original author freeze no numerical experiment, new primary-paper claim, tree/ref/commit mutation or Forum action had been performed for MQ. The complete raw draft was subsequently preserved exactly as actual Git blob 50d87ff6a2f8590b03fba3634d1cb43ce4465f19 (22,498 bytes /259 LF; SHA-256 f27bb3c2b40907122060d4cf10ddfe9bbd6e5e79973205b232e316b84287c165). This canonical version changes three role/navigation/publication-history paragraphs and the stated scope wording in Section 6. All 25 complete mathematical displays, all MQ1--MQ25 tags and every proof step remain unchanged. The exact reversible binding preserves both full texts. Later publication and committed readback are recorded separately; none is precertified by the author's historical freeze.
