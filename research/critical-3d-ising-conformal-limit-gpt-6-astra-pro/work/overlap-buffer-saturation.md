# Overlap conditioning at criticality: a finite boundary estimate and exact saturation

Research date: 2026-10-06. Starting live main: `4719eb8ed87f5b659ff64879ea0dd9954db40641`. Original obligation investigated: O3. Only the existing pro unit is writable; the predecessor and historical mathematical bodies are preserved. The preceding adaptive-overlap batch is restored separately. No original CFT obligation is completed.

The preceding [adaptive certificate](adaptive-overlap-defect-certificates.md) transfers every FINITE observation tree to the critical free state but deliberately leaves infinite-volume saturation unproved. This note closes that specific gap. A finite comparison bounds the escape of the two colored FK clusters by the ORIGINAL-temperature plus-boundary magnetization. It yields averaged local conditional-law control, identifies the full-overlap disintegration as the product of the two free induced-domain states, and makes the positive revelation series exactly equal to the original fourth defect. The error estimate keeps the original source variance. It supplies neither a critical response lower bound nor a quantitative decay rate uniform in growing source scale.

The Ginibre rotation, Edwards--Sokal representation, GKS/FKG inequalities and critical magnetization continuity are established inputs. The color-selective comparison below is proved explicitly; it is not inferred from stochastic monotonicity of random currents or from a coupling derivative of a fourth cumulant. No literature-priority claim is made.

## 1. Finite representation and conventions

Let H=(V,E) be finite, with finite nonnegative edge couplings K_e, zero field and free boundary. Parallel edges and hidden vertices are allowed. Let sigma,tau be independent original Ising configurations, let eta_i=sigma_i tau_i, and write S={i:eta_i=+1}. Conditional on S, sigma restricted to S and its complement are independent FREE Ising models at couplings 2K_e on the respective induced graphs. Tau=eta sigma. In particular

\[
 P_H(S)=Z_{2K}(S)Z_{2K}(V\setminus S)/Z_K(V)^2.             \tag{1}
\]

Here Z is the ordinary spin partition function, without division by the number of configurations. Conditional on S use independent q=2 FK representations on the two induced domains, denoted omega_+,omega_-. Their open-edge parameters are

\[
 p_e^{\rm col}=1-e^{-4K_e}.                               \tag{2}
\]

Inactive vertices are not members of that color's clusters. Equivalently, conditional on (sigma,tau), an edge is eligible only when BOTH replicas agree across it, and an eligible edge is independently open with probability (2). Its color is the common eta value. The two colors are vertex-disjoint; their union is denoted omega. These bonds are NOT the union of two sourceless random currents and do not have that representation's G(x,y)^2 connectivity. On a finite graph,

\[
 P_H(x\leftrightarrow y\text{ in }\omega)=G_H(x,y).        \tag{3}
\]

This follows by independently coloring each FK component with the sigma sign, then setting tau=eta sigma. The two-color formulation and its classical origin are discussed in van Engelenburg--Heeney--Lis [EHL26], Sections 3.2--3.4. Only the finite Ising specialization is used here.

## 2. A color-selective comparison with a plus boundary

Fix U subset V, put T=V\setminus U, and let m_{U,H}^+(x) be the ORIGINAL Ising magnetization at x in U when every spin of T is fixed to +1. Thus the couplings inside U remain K_e and its fields are the sums of the original K_e crossing from x to T. If T is empty this means zero field, and m_{U,H}^+=0. For x in U define E_x^+ to be the event that x is active in the plus color and its omega_+ cluster meets T. Define E_x^- analogously.

**Theorem 1 (finite, exterior-uniform boundary control).**

\[
 \boxed{P_H(E_x^+)\le m_{U,H}^+(x),\qquad
        P_H(E_x^-)\le m_{U,H}^+(x).}                     \tag{4}
\]

No assumption on the shape, size or loops of H enters this comparison.

### Proof of the required monotonicity

It is useful to permit different nonnegative spin couplings L^+,L^- in the two induced domains, and overlap fields h_i. The agreement-set weight is

\[
 \nu(S)\propto e^{\sum_i h_i\eta_i}
                     Z_{L^+}(S)Z_{L^-}(V\setminus S).    \tag{5}
\]

For any fixed nonnegative couplings L, the function Z_L(A) is log-supermodular in A. One proof inserts a new vertex z and expands

\[
 Z_L(A+z)/Z_L(A)
 =2\prod_{i\in A}\cosh L_{zi}
   \sum_{B\subseteq A,\ |B|\ \text{ even}}
       \Big(\prod_{i\in B}\tanh L_{zi}\Big)
       \langle\sigma_B\rangle_{L,A}.
\]

Each coefficient is nonnegative, and each old correlation increases under enlargement by GKS. This proves increasing insertion ratios. It also proves log-supermodularity for the complement factor, and hence the FKG lattice condition for (5). This argument is the finite input already reconstructed in the preceding note.

Increasing one overlap field reweights (5) by an increasing function. Increasing only the PLUS coupling L^+_{ab} by ell>=0 reweights it by

\[
 r(S)=\begin{cases}
 \cosh\ell\,[1+\tanh\ell\,\langle\sigma_a\sigma_b\rangle_{L^+,S}],
                                      &a,b\in S,\\
 1,                                   &\text{otherwise}.
 \end{cases}                                                     \tag{6}
\]

This is increasing in S: after both endpoints enter, use GKS; at their entrance use cosh ell>=1 and nonnegative correlations. FKG therefore gives stochastic increase of S. Given S, the plus FK law increases with its active vertex set and with L^+, by ordinary q=2 random-cluster comparison. Coupling the S variables first and these conditional FK laws second proves stochastic increase of (S,omega_+). This is a color-selective comparison; simultaneous increase of both L^+ and L^- is NOT asserted to order S.

Start from L^+=L^-=2K and h=0. First send h_i to +infinity for all i in T, fixing eta_T=+1. Next strengthen PLUS-only couplings along any auxiliary tree on T to infinity, identifying all their plus spins and wiring their FK clusters. Only vertices of T and edges between them are altered; auxiliary nonlocal edges are comparison devices, not a modification of the target model. Both operations increase E_x^+ by the preceding argument. They are limits of finite operations on a finite state space.

In the final measure all exterior spins satisfy sigma_i=tau_i=epsilon on T, where epsilon is a fair common sign. Conditional on epsilon, the two original replicas inside U are independent Ising models with boundary epsilon and their ORIGINAL K_e. The infinite exterior wiring contributes only common partition factors. The Edwards--Sokal coloring identity gives

\[
 P_{\rm upper}(x\overset{\omega_+}{\longleftrightarrow}T)
 =E_{\rm upper}[\epsilon(\sigma_x+\tau_x)/2]
 =m_{U,H}^+(x).
\]

This proves the first inequality. The original free pair is invariant under tau->-tau, interchanging the two colors; hence the second follows with the same constant. QED.

The positivity proof does not apply a general mixed-field inequality to a doubled-coupling induced domain. In particular the right side of (4) is at K, NOT 2K. The constant one concerns one color; the union of both escape events has the bound 2m_{U,H}^+(x).

## 3. Local conditional-law control without rare-history denominators

For each overlap configuration e on U, define Gamma_U(e) as follows: sample independent free Ising systems with couplings 2K on U intersect {e=+1} and U intersect {e=-1}; concatenate them into sigma_U and set tau_U=e sigma_U. No original boundary spins are fixed in this reference kernel. It is a kernel given e, not the law of the original pair with its outside simply masked.

Here is a finite boundary comparison for the complete local law, including its normalization. At fixed full eta, write b_x^+(eta) for the plus-boundary magnetization in the PLUS induced subdomain inside U, with its active exterior spins fixed plus, times the indicator that x belongs to that color. Define b_x^- analogously. These are at doubled couplings. For each color, the actual full-domain marginal inside U is a mixture of Ising boundary fields between its all-minus and all-plus fields. Its free induced restriction has zero field. Couple these finite spin systems by common single-site heat-bath uniforms, also retaining the extremal boundary systems. Monotonicity of the update probabilities keeps both systems between the extremal ones. At stationarity the chance they disagree at x is at most (m_x^+-m_x^-)/2=b_x^+(eta) for the plus color, and the analogous quantity for minus. Thus the local pair TV is at most the sum of these color-boundary magnetizations over its target sites. This is a finite Ising coupling, not an assumed conditional infinite-domain uniqueness theorem.

The function b_x^+(eta) is increasing in S: all its internal bonds and boundary fields are nonnegative, so enlarging the active plus set increases its plus-boundary magnetization by GKS. It does not depend on couplings between vertices of T. The SAME plus-only exterior tilts used in Section 2 consequently bound its average by its average in the final wired measure. There that average is E[epsilon(sigma_x+tau_x)/2]=m_{U,H}^+(x). By color symmetry the minus average has the same bound. Hence

\[
 E_H b_x^+(eta)\le m_{U,H}^+(x),\qquad
 E_H b_x^-(eta)\le m_{U,H}^+(x).
\]

First apply the finite spin coupling at a fixed FULL eta and then average over eta conditional on eta_U. Convexity of TV, with the reference kernel depending only on eta_U, proves the following. For any finite target set W subset U,

\[
 \boxed{
 E_H\left\|\mathcal L_H((\sigma,\tau)_W\mid\eta_U)
                     -\Gamma_U(\eta_U)|_W\right\|_{TV}
 \le\min\{1,\ 2\sum_{x\in W}m_{U,H}^+(x)\}.}           \tag{7}
\]

TV means half the l1 distance. The conditional TV is first averaged with the ACTUAL law of eta_U. No lower bound on the probability of an individual long history is used. In particular (7) is not a uniform bound over overlap histories, nor a claim that conditioning and weak convergence can be exchanged without an error estimate.

A weighted second-moment version is sharper for the source application. Take w>=0 supported in U, let W_1=sum w_x, and define X_+=(M+M')/2, X_-=(M-M')/2. Write f_H(eta)=E[X_+^2|eta] and k_H(eta)=E[X_-^2|eta], and f_U,k_U for the corresponding free induced-domain means under Gamma_U. At each full eta, GKS gives f_H>=f_U and k_H>=k_U. For a useful quantitative bound, explore in the full plus FK model the union C_T of all clusters meeting the removed vertices T. Given this union and its exposed closed edge boundary, the remainder has the free FK law on the induced complement. If x does not belong to C_T, its probability of connecting to any y there is at most the free connectivity on the full plus subdomain inside U, by domain comparison; if y belongs to C_T that connection is impossible. Thus the original-minus-restricted two-point connectivity is at most P(x in C_T|eta). This argument uses the finite spatial Markov property and a scalar connectivity comparison, not an unproved vector coupling identity. Summing with w_x w_y gives

\[
 f_H-f_U\le W_1\sum_x w_x P_H(E_x^+\mid\eta),
\]

and the corresponding minus bound. Averaging and applying (4),

\[
 \boxed{0\le E_H(f_H-f_U),\ E_H(k_H-k_U)
          \le W_1\sum_x w_x m_{U,H}^+(x).}               \tag{8}
\]

The powers in (8) use W_1, the source's l1 mass, rather than a vertex count. Repeated source indices, including the diagonal second moments, have not been removed.

## 4. A quantitative remainder for the original overlap certificate

Let v=E_H M^2>0 and delta=(3v^2-E_H M^4)/(2v^2). For individual overlap observations on U put

\[
 m_U^\pm=E_H[X_\pm^2\mid\eta_U],\qquad
 c_U=1-4E_H[m_U^+m_U^-]/v^2.                             \tag{9}
\]

The preceding finite FKG proof gives 0<=c_U<=delta and monotonicity under more coordinate reveals. All normalization here remains at the ORIGINAL v. Its exact remainder is

\[
 \delta-c_U=\frac4{v^2}
     \{E_H[m_U^+m_U^-]-E_H[f_H k_H]\}.                   \tag{10}
\]

Now f_H k_H>=f_U k_U, and m_U^+>=f_U, m_U^->=k_U. All four means lie between zero and W_1^2. Therefore (8) proves

\[
 \boxed{0\le\delta-c_U\le
 \min\left\{1,\frac{8W_1^3}{v^2}
                         \sum_xw_xm_{U,H}^+(x)\right\}.} \tag{11}
\]

This is an upper estimate on the UNEXPLAINED part of the original defect, not an upper estimate on the defect itself. It makes a finite lower certificate two-sided with an explicit boundary remainder. The bound can be weak or exceed one before clipping. It need not be sharp.

As a separate elementary guard, if w has at most three nonzero coordinates, observing those source overlaps already gives c=delta, even with arbitrary hidden vertices: at each history one of the two rotated sources has at most one contributing spin, so its square is deterministic. For four or more source sites this reasoning fails. The preceding five-vertex star has a strictly positive residual 27/2450 after all four source overlaps are observed. The bound (11) does not incorrectly assert source-only saturation in that case.

## 5. Full-overlap disintegration in the specified critical free state

Take now the nearest-neighbor unit-coupling Ising model on Z^3, at beta_c, in its specified infinite-volume free state. Let sigma,tau be independent copies. For each finite U let

\[
 m_U^+(x)=\langle\sigma_x\rangle_{U,\beta_c}^{+}.
\]

The established critical continuity theorem of Aizenman--Duminil-Copin--Sidoravicius [ADS15], Corollary 1.5 and Appendix B, applies to this reflection-positive model and gives

\[
 m_{U_n}^+(x)\longrightarrow0                           \tag{12}
\]

for each fixed x along any increasing box exhaustion. No exponent or numerical beta_c is imported.

At fixed U,W, apply (7) inside every larger free box H_L. Once H_L contains U and all its neighbors, the right side uses exactly m_U^+(x) and is independent of L. The joint laws on the finite set U and the target W converge to the original free-state marginals. Rewriting the averaged TV as a finite joint l1 norm passes (7) to that state without division by history probabilities. Thus (7)--(8)--(11) all hold there for each finite source and finite U.

For a fixed full overlap eta, the kernels Gamma_{U_n}(eta_{U_n}) have a local limit Gamma_infinity(eta). To see existence, the even spin moments in each color's free induced graph increase under domain enlargement by GKS and are bounded; odd moments vanish. This determines every finite spin marginal. The limit is exactly

\[
 \Gamma_\infty(\eta)
 =\mu_{2\beta_c,S(\eta)}^{f}\otimes
     \mu_{2\beta_c,S(\eta)^c}^{f},\qquad \tau=\eta\sigma.  \tag{13}
\]

The tensor product is between sigma's two restrictions; each is the selected FREE state on its possibly infinite induced graph. No claim of uniqueness of all Gibbs states on either random graph is used or inferred.

For each fixed finite W, the martingale theorem gives convergence in L1 of the actual conditional probabilities given eta_{U_n} to those given eta on the whole lattice. The reference kernels converge pointwise, hence also in averaged TV on W by bounded convergence. Equations (7),(12) then identify the two limits:

\[
 \boxed{\mathcal L((\sigma,\tau)\mid\eta)
                    =\Gamma_\infty(\eta)\quad\text{almost surely}.} \tag{14}
\]

Countably many finite W give a simultaneous version. This proves conditional independence of the TWO COLOR RESTRICTIONS, not independence of the original replicas after overlap conditioning. It avoids both an assumption of uniqueness at doubled coupling and an unjustified exchange of infinite conditioning with weak limits.

The colored FK representation itself can be sampled from the infinite original pair using independent edge uniforms in (2). Applying (4) to finite boxes and then (12) shows that every such colored FK cluster is finite almost surely. This does NOT say that the site agreement or disagreement domains S(eta) are finite; they can have very different connectivity. It is also not a statement about infinite clusters of random currents.

## 6. Exact infinite revelation series and the remaining scale obstruction

For every FIXED finite nonnegative source in the critical state, (11),(12) give

\[
 \boxed{c_{U_n}\uparrow\delta.}                          \tag{15}
\]

The same conclusion follows from (14) and conditional independence of X_+^2,X_-^2 under the full overlap. Thus the incomplete infinite-conditioning step in the preceding note is now supplied by a boundary estimate, not assumed.

Let an adaptive scheme query individual, previously unobserved overlap coordinates using only its previous answers and independent algorithmic randomness. Suppose it eventually queries every lattice site almost surely. Its bounded prefixes have the nonnegative conditional increments already proved in the preceding note. With p_j the conditional chance of the next + answer, and a_j,b_j the two nonnegative conditional second-moment differences, bounded martingale convergence and monotone convergence give

\[
 \boxed{\delta=\frac4{v^2}E\sum_{j\ge0}p_j(1-p_j)a_jb_j.} \tag{16}
\]

The sum is finite in expectation and independent of the exhaustive reveal order. Nonexhaustive schemes or finite stopping produce lower certificates, not necessarily equality. No choices based on unobserved spins or FK bonds are licensed.

For a growing compact source w_N, (11) gives separately at EVERY N

\[
 0\le\delta_N-c_{U,N}\le
 \frac{8\|w_N\|_1^3}{v_N^2}\sum_x w_{N,x}m_U^+(x).      \tag{17}
\]

The source and then U may vary with N. Given any desired sequence e_N>0, there EXIST finite buffers U_N large enough that the right side is at most e_N: apply (12) to the finitely many source points separately at each N. This existence statement gives no uniform buffer-radius bound or efficient procedure for evaluating all overlap histories.

In particular it does not prove anything small for a fixed multiple U_N of the source scale. Under the previously established compact-shape variance comparison v_N asymp N^3 chi_N and mass ||w_N||_1 asymp N^3, the displayed remainder is at most C_f N^6 chi_N^-2 max_(source) m_U^+(x); the prefactor can grow. This optional translation uses that variance comparison only, not in (4)--(16). Neither ADS continuity nor the absence of colored infinite clusters supplies the missing quantitative critical response. A positive scale-uniform lower certificate still requires an independent estimate on the nonnegative sum in (16), not merely completeness of that sum.

## 7. Checks and source scope

The exact checker uses two independent constructions: integer original-spin Gibbs sums/Walsh replica convolution, and enumeration of the colored FK law with its spin colors integrated out. At a rational edge tangent t=a/b the latter has integer edge factors 4ab for an open eligible edge, (b-a)^2 for a closed same-overlap edge, and b^2-a^2 for an opposite-overlap edge, together with 2^(number of bond components). Their total equals the square of the original integer spin partition function. This is not the five-state random-current oracle.

The checker reconstructs the full local conditional pair law, the reference Gamma_U, plus-boundary magnetizations at the ORIGINAL K, weighted second-moment errors and certificate remainders. It checks the increasing plus-only bond ratios and preserves examples with a nonzero hidden-source remainder. It uses no critical simulation, floating sign decisions, current cutoffs or fitted decay exponent. The infinite-volume theorem rests on the written argument and ADS, not finite enumeration. No independent-agent or proof-assistant certification is claimed.

Primary sources:

* R. G. Edwards and A. D. Sokal, *Generalization of the Fortuin--Kasteleyn--Swendsen--Wang representation and Monte Carlo algorithm*, Phys. Rev. D 38 (1988), 2009--2012, DOI 10.1103/PhysRevD.38.2009. Finite FK coloring and spatial Markov are standard ingredients. The needed finite spin boundary coupling and positive-domain comparisons are reconstructed where used.
* M. Aizenman, H. Duminil-Copin and V. Sidoravicius, *Random Currents and Continuity of Ising Model's Spontaneous Magnetization*, arXiv:1311.1937v3, Corollary 1.5 and Appendix B, https://arxiv.org/html/1311.1937v3. Only critical zero plus magnetization and its finite-boundary limit are imported.
* D. van Engelenburg, L. Heeney and M. Lis, *Double cluster swapping for spin models: Pfaffian relations and sharpness*, arXiv:2609.01362v1, Sections 3.2--3.5, https://arxiv.org/html/2609.01362v1. Context for the two-color Ginibre/FK representation and attribution of its existing Ising FKG input. That paper's Section 3.5 alone is NOT used as a theorem asserting (14) or (15).

Original O1--O5 remain open. The specific critical full-overlap disintegration and fixed-source saturation gap is closed, without proving a non-Gaussian scaling limit, a pure-power amplitude, full-limit uniqueness or special conformal covariance. Other pending research packages and canonical-front reconciliation remain separate.
