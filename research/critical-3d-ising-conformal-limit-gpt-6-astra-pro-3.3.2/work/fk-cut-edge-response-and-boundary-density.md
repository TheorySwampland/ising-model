# Cut-edge cancellation and boundary density of the actual FK root cluster

Ising 3.3.2, proposed batch86 candidate. Author: boundary_frontier. Research date: 2026-10-09 UTC. This is a new scratch manuscript after the separately frozen batch85 BMQ v3; no BMQ body, revision ledger, intake, repository object or remote reference is changed. The original non-Gaussian conformal scaling-limit problem remains open.

## 1. Result and original-law input

There is a genuine cancellation in the actual FBR boundary-completion cost: one can keep every coupling internal to the root vertex set K and interpolate only its cut edges. This replaces the incident-edge list E_K of FBR16/BMQ9 by the smaller full-lattice edge boundary of K. The exact mixed-covariance identity, including common edges with coupling ut beta_c, is proved below for every positive-probability root set, including sets touching the outer boundary.

This cancellation does not pay the moving-scale positive quantile. A separate finite-energy and block-animal argument in the actual finite-free FK law proves that low-boundary root clusters have uniformly bounded unnormalized mass. Consequently the cut-edge version of the original-G Lebowitz sum still tends to infinity in probability under the unchanged root-mass law. This remains true after restriction to any event of probability bounded below. The remaining missing estimate concerns the actual mixed covariance, before its truncated four-point cancellation is discarded.

Use precisely the prescribed critical zero-field nearest-neighbor Ising free state on the cubic lattice, with beta=beta_c and physical FK parameter

\[
p=1-e^{-2\beta_c}\in(0,1),\qquad q=2.
\tag{NBB1}
\]

For a real s>=0, B_s={x:|x|_infinity<=floor(s)}. Let phi_T^f be the physical free FK law on the complete induced cube B_T, let K_T=K_T(0), and set

\[
W_R(K)=|K\cap B_R|,\quad
\chi_{R,T}^{\rm f}=E_{\phi_T^{\rm f}}W_R(K_T),\quad
d\nu_{R,T}^{\rm f}=\frac{W_R(K_T)}{\chi_{R,T}^{\rm f}}\,d\phi_T^{\rm f}.
\tag{NBB2}
\]

The root belongs to B_R and the denominator is positive. There is no endpoint-current reweighting, FK conditioning, magnetic tilt or Gaussian replacement in this definition.

Retain the existing SQ list and full Gaussian response

\[
\lambda_R=\sum_{x\in\mathbb Z^3}e^{-|x|_2^2/(2R^2)}G(x),
\qquad R\ge1.
\tag{NBB3}
\]

The exact inherited inputs, recorded in BMQ2–6 and their pinned sources, are

\[
\lambda_R\ge a_0R^{3/2},\qquad
G(z)\ge a_1\lambda_RR^{-3}e^{-a_2|z|_1/R},
\qquad
\chi_{R,cR}^{\rm f}\ge b_1\lambda_R.
\tag{NBB4}
\]

Here c is any one fixed constant at least max(16,2C_B), where the actual all-radius FBR24 estimate is delta_{R,T}<=C_B R/T. The SQ statement uses the existing list after its fixed initial segment, without a new deficit-collapse assumption. Constants in the conclusions below may depend on this fixed c and are not uniform as c grows. The middle inequality in NBB4 is an original full-lattice inequality, never an assumption in a deleted or weakened graph.

Let

\[
\mathscr K_T=\{K\subset B_T:0\in K,\ \phi_T^{\rm f}(K_T=K)>0\}.
\tag{NBB5}
\]

These are precisely the connected vertex sets containing 0. The actual FBR21 cost L_T(K) is used only on this positive support. Every random K_T in NBB2 lies there almost surely. Deterministic edge sums below are also defined for other nonempty finite sets containing 0, but no probability-ratio cost is assigned to their zero-mass disconnected configurations.

## 2. The exact cut-edge interpolation

For every finite K subset B_T define

\[
\partial_EK=\{\{u,v\}:u\sim v,\ u\in K,\ v\notin K\},\qquad
b(K)=|\partial_EK|,
\tag{NBB6}
\]

where the edges are those of the full cubic lattice. In particular, an edge from K to a vertex outside the free box B_T is included. There is no orientation multiplicity. Put N_T(K)=|partial_EK intersect partial_EB_T|. This is exactly the number of outer crossing edges incident to K.

First fix \(K\in\mathscr K_T\) and work in a genuine finite outer free box H containing B_T and all its nearest neighbors. Give each edge crossing B_T coupling t beta_c. In a second parameter u, multiply only the current couplings of edges in partial_EK by u. All edges internal to K keep their coupling beta_c. Edges in both cut sets have coupling ut beta_c. Denote this actual finite zero-field free Ising law by angle brackets with subscript H,t,u;K. Thus

\[
J_f(t)=\begin{cases}
t\beta_c,&f\in\partial_EK\cap\partial_EB_T,\\
\beta_c,&f\in\partial_EK\setminus\partial_EB_T.
\end{cases}
\tag{NBB7}
\]

At u=1 the law is the original t-interpolated law used by FBR14. At u=0, K remains an interacting zero-field block but is completely disconnected from H minus K. If an outer edge e has no endpoint in K, its correlation is exactly the genuine induced-complement correlation. If e has an endpoint in K, it has exactly one there; its correlation is zero because the two blocks are independent and the finite zero-field mean of the K spin is zero. An outer edge cannot have both endpoints in K subset B_T. Hence in either case the u=0 expectation is precisely the deleted-graph convention in FBR14. It was unnecessary to isolate all spins of K individually.

Differentiating the finite correlation with respect to u gives

\[
G_{H,t}(e)-G_{H\setminus K,t}(e)
=\int_0^1\sum_{f\in\partial_EK}J_f(t)
\operatorname{Cov}_{H,t,u;K}(\sigma_{e_-}\sigma_{e_+},
                              \sigma_{f_-}\sigma_{f_+})\,du.
\tag{NBB8}
\]

In particular the derivative on a common edge is t beta_c, not beta_c. Substituting this identity into FBR14 retains the direct crossing term and gives

\[
\boxed{\quad
L_{B_T}^H(K)=\beta_c N_T(K)+
\int_0^1\!\int_0^1
\sum_{e\in\partial_EB_T}\sum_{f\in\partial_EK}
\beta_c J_f(t)
\operatorname{Cov}_{H,t,u;K}(\sigma_{e_-}\sigma_{e_+},
                              \sigma_{f_-}\sigma_{f_+})\,du\,dt.
\quad}
\tag{NBB9}
\]

All terms in the covariance sum are nonnegative by GKS. Keeping internal K couplings changes the intermediate law from BMQ9; NBB9 does not silently reuse the old all-incident-edge interpolation.

For fixed T,K, the edge lists are finite. Increasing H gives the actual free limits of every weakened-coupling spin moment, with the same fixed t,u and the same fixed cut sets. Every covariance is bounded in absolute value by a fixed constant. Dominated convergence on [0,1]^2 passes NBB9 to the FBR21 infinite-exterior cost L_T(K). The probability-ratio limit itself is already FBR19–21; no infinite partition function and no simultaneous R/outer-volume passage is introduced. Write the resulting mixed-response integral as C_T(K). The exact original-law identity is

\[
L_T(K)=\beta_cN_T(K)+\mathcal C_T(K),\qquad
\mathcal C_T(K)\ge0,\qquad K\in\mathscr K_T.
\tag{NBB10}
\]

Define the cut-edge deterministic sum by

\[
\begin{split}
\mathcal J_T^{\rm cut}(K)=\beta_c^2
\sum_{e\in\partial_EB_T}\sum_{f\in\partial_EK}
\{G(e_--f_-)G(e_+-f_+)+G(e_--f_+)G(e_+-f_-)\},\\
\mathcal B_T^{\rm cut}(K)=\beta_cN_T(K)+\mathcal J_T^{\rm cut}(K).
\end{split}
\tag{NBB11}
\]

The ordinary all-label Lebowitz edge-covariance bound, then GKS domination by the original full critical G and 0<=J_f(t)<=beta_c, give

\[
0\le L_T(K)\le\mathcal B_T^{\rm cut}(K)
\qquad(K\in\mathscr K_T).
\tag{NBB12}
\]

This is a genuine improvement of the edge list: partial_EK is a subset of E_K, so J_T^cut<=J_T from BMQ. Unlike |E_K|>=3|K|, there is no deterministic linear lower bound for b(K) over all finite K; filled cubes already show that distinction. The next section pays the necessary probability statement directly in the actual law.

## 3. Uniform low-boundary mass estimate in the finite-free FK law

This section is valid for every finite free cube B_T at the prescribed p of NBB1. It uses no critical exponent, SQ, mass bias, current representation, or infinite-volume assumption. Full-lattice b(K) from NBB6 is essential, including edges to neighbors outside B_T.

### 3.1. The finite-energy constant

For an actual finite-box edge e, its FK conditional opening probability given every other edge is either p or p/[p+2(1-p)], according to whether its endpoints are already connected. In both cases it is at most p. If a lattice vertex z belongs to B_T, let S_z be its set of incident edges that actually lie in B_T. It has d_z<=6 edges. Sequentially closing those edges, conditional on every edge outside S_z, gives

\[
\phi_T^{\rm f}(S_z\text{ entirely closed}\mid\omega_{E(B_T)\setminus S_z})
\ge(1-p)^{d_z}\ge(1-p)^6.
\tag{NBB13}
\]

A missing edge to a vertex outside B_T is deterministically closed, so proximity to the free boundary improves this estimate. Put

\[
\rho=1-(1-p)^6\in(0,1).
\tag{NBB14}
\]

If z_1,...,z_m are fixed deterministic vertices whose incident-edge sets are disjoint, condition successively on the preceding star events. Those events are measurable outside the next star. NBB13 and the tower property then give

\[
\phi_T^{\rm f}(S_{z_i}\text{ contains an open edge for every }i)
\le\rho^m.
\tag{NBB15}
\]

This does not assume independence. It is an unconditional bound for any specified deterministic family of stars. In its use below, it is never applied after conditioning on K_T, on a cluster shape, or on a block being full.

### 3.2. Blocks and the entropy bound

Choose an integer ell>=1, set L=3ell and m=ell^3, and partition the whole lattice into disjoint cubes

\[
Q_z=Lz+\{0,1,\ldots,L-1\}^3,\qquad z\in\mathbb Z^3.
\tag{NBB16}
\]

The root block is Q_0. For a finite connected K containing 0, the visited block set A(K)={z:Q_z intersects K} is a connected nearest-neighbor block animal containing 0. Write N=|A(K)|, F for the number of full blocks Q_z subset K, and P=N-F for the number of partial visited blocks.

A partial block contains a vertex of K and a vertex outside K. Because that complete lattice block is connected, a nearest-neighbor path inside it contains an edge of partial_EK. Different partial blocks supply different edges because the blocks are disjoint and the selected edges stay inside their blocks. This remains valid for a block straddling the boundary of B_T: the selected edge can lead to a vertex outside B_T and is counted by the full-lattice definition NBB6. Therefore

\[
P\le b(K),\qquad |K|\le NL^3.
\tag{NBB17}
\]

Set epsilon=1/(2L^3). On b(K)<=epsilon|K|, NBB17 gives P<=N/2 and hence F>=N/2. Each full block contains exactly m=ell^3 vertices in 3Z^3. The incident-edge sets of all these centers are pairwise disjoint: distinct centers have lattice distance at least three. If |K|>=2 and K is an FK cluster, every vertex in K has an open incident edge. Thus the centers in every full block must all have nonempty stars.

We now count before taking probabilities. The number of nearest-neighbor block animals with N vertices containing 0 is at most 6^{2(N-1)}<=36^N. To verify this bound, choose a deterministic spanning tree and fixed-order depth-first traversal of each animal. Its walk has length 2(N-1), with at most six choices at each step; the set of visited vertices recovers the animal, so this deterministic encoding is injective. For any one animal there are at most 2^N choices for a specified full-block subset of cardinality at least ceiling(N/2).

For each deterministic animal and each such deterministic subset, retaining only its nonempty-star requirements gives probability at most rho^{mN/2} by NBB15. If a listed full block is not contained in B_T, the actual fullness event has probability zero and can simply be omitted. There is no conditional finite-energy argument here: the nonempty-star event is an unconditional superset of the event that this particular shape and subset are realized.

Consequently, putting

\[
Q=72\rho^{m/2},
\tag{NBB18}
\]

the probability contribution for N visited blocks is at most Q^N. Fix ell sufficiently large that Q<=1/2. This choice is possible since rho<1, and all constants now depend only on the fixed physical p. The factor 72^N explicitly pays both the block-animal entropy and the choice of full blocks.

### 3.3. Tail and mass estimates

Let D_T={b(K_T)<=epsilon|K_T|}. A singleton root cluster has b=6 and cannot belong to D_T. For every integer n>=1, NBB17 and the preceding union bound therefore give

\[
\boxed{\quad
\phi_T^{\rm f}(|K_T|\ge n,D_T)
\le\sum_{N\ge\lceil n/L^3\rceil}Q^N
\le\frac{e^{-\gamma n}}{1-Q},
\qquad \gamma=\frac{\log(1/Q)}{L^3}>0.
\quad}
\tag{NBB19}
\]

The n=1 statement uses that D_T excludes the singleton; all realized clusters in this event have the nonempty stars required above. Summing the integer tail proves, uniformly over finite free cubes,

\[
\boxed{\quad
E_{\phi_T^{\rm f}}[|K_T|;D_T]\le C_0,
\qquad C_0=\frac{1}{(1-Q)(1-e^{-\gamma})}<\infty.
\quad}
\tag{NBB20}
\]

The chosen C_0 is a convenient upper bound for the geometric sum, not a sharp constant. Since W_R<=|K_T|, the exact root-mass law immediately yields

\[
\boxed{\quad
\nu_{R,T}^{\rm f}(D_T)\le\frac{C_0}{\chi_{R,T}^{\rm f}},
\qquad
E_{\phi_T^{\rm f}}[W_R;D_T]\le C_0.
\quad}
\tag{NBB21}
\]

The factor 1/chi is paid after the unnormalized mass estimate, not by a putative uniform comparison of biased and unbiased probabilities. NBB19–21 remain true when K_T touches the free boundary because the edge count in D_T uses its full cubic exterior neighbors, while the star argument uses the genuine finite-box edge variables only.

## 4. The cut-edge majorant still has no bounded positive quantile

Return to T=cR on the original SQ list. Every endpoint of an edge in partial_EB_T or partial_EK belongs to B_{T+1}; each paired endpoint displacement in NBB11 has one-norm at most 6(T+1)<=6(c+1)R. The original-G lower bound in NBB4 gives

\[
G(e_\pm-f_\pm),\ G(e_\pm-f_\mp)
\ge g_c\lambda_RR^{-3},\qquad
g_c=a_1e^{-6a_2(c+1)}>0.
\tag{NBB22}
\]

The outer cube has 6(2 floor(T)+1)^2>=6c^2R^2 crossing edges. Retaining both nonnegative pairings, with each cut edge counted once, proves for every nonempty finite K subset B_T

\[
\boxed{\quad
\mathcal J_T^{\rm cut}(K)\ge q_Rb(K),\qquad
q_R=d_c^{\rm cut}\lambda_R^2/R^4,\qquad
d_c^{\rm cut}=12\beta_c^2c^2g_c^2>0.
\quad}
\tag{NBB23}
\]

The coefficient is 12 rather than BMQ11's 36 because NBB23 counts b(K) itself and does not use an incident-edge lower bound. On D_T^c it yields J_T^cut>epsilon q_R|K_T|>=epsilon q_RW_R.

Splitting only at D_T, and retaining NBB2's exact normalization, gives for every real M>=0

\[
\begin{split}
\nu_{R,cR}^{\rm f}(\mathcal J_T^{\rm cut}\le M)
&\le\min\left(1,\frac{C_0}{\chi_{R,cR}^{\rm f}}+
                      \frac{M}{\epsilon q_R\chi_{R,cR}^{\rm f}}\right)\\
&\le\min\left(1,\frac{C}{\lambda_R}+
                         C_cM\frac{R^4}{\lambda_R^3}\right).
\end{split}
\tag{NBB24}
\]

Indeed on D_T^c intersect {J_T^cut<=M}, W_R<=M/(epsilon q_R), so the unnormalized biased numerator on that event is at most M/(epsilon q_R); NBB21 pays the other part. For fixed M the right side tends to zero, with the SQ rate O_c(R^(-3/2)+M R^(-1/2)). More generally M_R=o(lambda_R^3/R^4) is allowed. If S_R is any event with nu_free(S_R)>=p_0>0, then the conditional probability is bounded by NBB24's uncapped right side divided by p_0, and still tends to zero. No separated-sector probability is assumed to be already proved.

For every alpha>0, the same split and the scalar maximum x exp(-alpha epsilon q_R x)<=1/(e alpha epsilon q_R) give

\[
\begin{split}
E_{\nu_{R,cR}^{\rm f}}e^{-\alpha\mathcal J_T^{\rm cut}}
&\le\min\left(1,\frac{C_0}{\chi_{R,cR}^{\rm f}}+
                  \frac{1}{e\alpha\epsilon q_R\chi_{R,cR}^{\rm f}}\right)\\
&\le\min\left(1,\frac{C}{\lambda_R}+
                         C_c\alpha^{-1}\frac{R^4}{\lambda_R^3}\right).
\end{split}
\tag{NBB25}
\]

The scalar maximizing step is credited to BMQ16, where root supplied the no-logarithm version; it is reused here after the new geometric split. For each fixed alpha>0 the bound tends to zero; at alpha=1 it is O_c(R^(-1/2)). NBB24–25 also hold for B_T^cut because B_T^cut>=J_T^cut. As L_T<=B_T^cut, this is decay of a lower certificate for E exp(-L_T), not an upper bound on the actual Laplace factor.

For completeness, the positive-moment obstruction also survives. For theta>0 and chi=chi_{R,cR}^f, Hölder's inequality or Jensen restricted to D_T^c gives

\[
\begin{split}
E_\nu(\mathcal J_T^{\rm cut})^\theta
&\ge(\epsilon q_R)^\theta\,
       \frac{E_\phi[W_R^{1+\theta};D_T^c]}{\chi}\\
&\ge(\epsilon q_R)^\theta
       \frac{(\chi-C_0)_+^{1+\theta}}{\chi}.
\end{split}
\tag{NBB26}
\]

The intermediate inequality uses E_phi[W_R;D_T^c]>=chi-C_0 and phi(D_T^c)<=1; if that probability is zero, the displayed positive part is zero as well. For chi>=2C_0, NBB4 then gives E_nu(J_T^cut)^theta>=c_{c,theta}R^(theta/2). This statement concerns the deterministic majorant only.

## 5. The actual cancellation still missing

The exact cost is NBB10, with the actual cut-interpolated covariance retained. For e={a,b}, f={c,d}, define the ordinary fourth cumulant in that very same t,u,K law by subtracting all three pairings. Algebraically, with coincident labels retained,

\[
\operatorname{Cov}_{t,u;K}(\sigma_a\sigma_b,\sigma_c\sigma_d)
=G_{t,u;K}(a,c)G_{t,u;K}(b,d)
 +G_{t,u;K}(a,d)G_{t,u;K}(b,c)
 +\kappa_{4;t,u;K}(a,b,c,d).
\tag{NBB27}
\]

The ordinary Lebowitz inequality makes the last term nonpositive, while GKS makes the complete left side nonnegative. NBB11 loses both this within-covariance subtraction and the dependence of the weakened two-point functions on K,t,u when it replaces them by the original G. NBB24 does not lower-bound the actual left side of NBB27 and does not prove that L_T diverges.

The narrow unpaid estimate can therefore be stated in the original finite-free root-mass law without another change of measure: for one fixed admissible c, prove the existence of constants ell_*<infinity and p_*>0 such that along the original SQ list

\[
\nu_{R,cR}^{\rm f}
\left(\beta_cN_{cR}(K_{cR})+\mathcal C_{cR}(K_{cR})\le\ell_*\right)
\ge p_*.
\tag{NBB28}
\]

Here C is the exact mixed-covariance integral of NBB9–10, not either deterministic Lebowitz sum. This is the existing FBR positive-quantile target now expressed after the genuine internal-edge cancellation; NBB28 is not proved in this manuscript. A bounded mean would be stronger than needed. The covariance prefactor in FBR26 is already bounded below by FBR24, so paying NBB28 would give the original same-scale FK confinement and the stated CM grid consequence. Neither is claimed here.

## 6. Why the two-scale and shell reorganizations remain unpaid

Suppose one first retained K subset B_S with T>=S+2. The direct term N_T(K) is then zero. Repeating the geometric estimate of FBR18 on the smaller cut list gives only

\[
\mathcal J_T^{\rm cut}(K)
\le C b(K)\frac{(1+T)^2}{(T-S-1)^2}.
\tag{NBB29}
\]

This uses the actual full-space upper bound G(z)<=C/(1+|z|_infinity) already retained in FBR18, not a bound in the deleted law. The outer boundary contributes order T^2 edges and the product of two distant correlations contributes order (T-S-1)^(-2). For T>=2S+4 the ratio is O(1), rather than a small inverse power of T. Removing the internal edges of K is an exact algebraic gain, but NBB21 shows that b(K) is still at least a fixed multiple of |K| with nu_free-probability tending to one on the SQ scales. If the separated sector has probability bounded below, NBB24 already applies conditionally to it. Its existence itself remains another unpaid moving-cluster event; a small deterministic free-box susceptibility loss is not its probability.

Shelling the cut edges or outer boundary edges merely partitions NBB9 into sums of nonnegative covariances, or NBB11 into sums of nonnegative pairing products. There is no sign cancellation between those shells. The full aggregate deterministic sum remains subject to NBB24, even on any positive-probability retained sector. A useful shell proof would thus need a new estimate on the actual covariance in NBB27, before the negative fourth-cumulant term and the K-dependent two-point response are removed; the bookkeeping operation itself provides no such estimate.

Likewise exact probability-ratio telescoping across nested free boxes only partitions a positive cost. For fixed supported K subset B_S and S<T,

\[
L_S(K)=-\log\frac{\mu_{B_T}(K)}{\mu_{B_S}(K)}+L_T(K),
\qquad
-\log\frac{\mu_{B_T}(K)}{\mu_{B_S}(K)}\ge0.
\tag{NBB30}
\]

The sign is the exact root-set domination FBR7. Iteration produces nonnegative annular costs, not a bound on their biased quantiles. FBR24 estimates deterministic-box pair covariance loss and does not estimate these ratios or the random-domain susceptibility loss of FBR12. This manuscript makes no conclusion uniform for an outer ratio c=c_R growing with R; NBB22's constant explicitly depends on fixed c. The failure proved above concerns each fixed-ratio deterministic-majorant route.

## 7. Sources, roles, and actual reading depth

All remote source reads used TheorySwampland/ising-model at fixed commit 2b63a3ed6ada2947a7ee7d42574695effad34a52. The new finite-energy/block-animal proof is written in full above and does not rely on a quoted low-boundary cluster theorem. The current boundary-response cost, root-set support, outer limits and original normalization remain those of FBR.

| Source | Exact identity | Reading and adopted scope |
| --- | --- | --- |
| research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fk-root-mass-boundary-remainder.md | Git blob b2aac4ce2837e5819dd7662f3d374d09bf049031 | Full manuscript previously read and fully reread for this continuation. FBR5–7,14–24,25–29 supply the exact ratio, finite couplings, critical passage, original mass bias and remaining target. FBR18 and FBR12 delimit the existing two-scale and random-domain estimates. No fresh full BS/CM ancestor review is claimed. |
| Frozen scratch batch85 fk-boundary-majorant-candidate.md, identical fk-boundary-majorant-v3.md | Git blob 05cdc4bbe256de6bb279d48c01e6a02644386ab2; SHA256 8227a9ca18e5d1133ffa1361028e9cfa1a1e95d290cc013a3fc27142654e3f22; 16308 B /230 LF | Complete author-side reading. BMQ2–6 supply the exact retained SQ inputs, and BMQ10's endpoint geometry is reused explicitly. BMQ16's scalar Laplace step is credited to root. The present manuscript does not modify that frozen body or its one-correction history. |
| research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/natural-plane-continuum-operator-compactness.md | Git blob d8fa13ca3019913f8e2e4cbc9495f4cec8d6099a | Retained reading: first 11000 characters, covering Sections 1–3 and the start of 4. NKO1–2 identify the existing SQ list, lower lambda bound and the precise IM-H envelope used in BMQ. No whole operator proof review is claimed. |
| research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/initial-gaussian-source-response.md | Git blob dcce50b03e3d44554820b73cd6cbe53f2b8e82dd | Retained reading: first 15500 characters, including complete IM13–18 in Section 4. This is the original-G exponential lower-envelope proof used by BMQ and NBB4, not a finite-box estimate. |
| research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/root-mass-fk-moments-and-current-attachment.md | Git blob 9a21a9b4703d41a7cdc7432317b9fa58ca84cf5c | Complete proof previously read and fully reread for scope. Its actual root-mass law and current/complement distinction were checked. Neither an arm bound nor its current-attachment quantile is treated as proved or as a new premise of NBB. |

Boundary_frontier supplied the cut-only interpolation, finite-energy/block-animal estimate, and transfer to the SQ cut-majorant obstruction. Root selected the bounded next-bridge task, then requested this separate batch86 candidate and explicit entropy/boundary accounting. Current_frontier made a bounded analytic check of the coarse-block argument, confirming the unconditional deterministic-star use, finite-box boundary treatment and tail summation; that check supplied no new proof step and is not a complete independent review or an adoption vote. Global_frontier is to receive the frozen complete body for a distinct full review.

No numerical model, finite-graph search, simulation, beta_c fitting or mathematical program was run. No statement about a new critical exponent, a true L_T lower bound, a positive confinement probability, Binder floor, pure-power normalization, or the full non-Gaussian conformal limit is proved. This candidate remains scratch and needs complete independent review before any adoption. Its exact freeze identity and any later corrections are to be recorded separately, leaving batch85 unchanged.
