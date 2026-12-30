# Summable-rate deletion of actual critical vacuum components

Adopted in Ising 3.3.3, batch 51, after the [complete nonauthor reconstruction](../../../../../../../work/review-summable-critical-current-deletion.md). Root's earlier direction and complete-history scope request are disclosed in that review. This constructs the actual summable-rate infinite critical-current process and passes fixed-source identities; the critical negative-part bound remains open. The frozen mathematical body is unchanged. [Sources and limits](../../../../../../critical-current-deletion-source-audit.md).

Scratch contribution for Ising 3.3.3, 2026-10-08 UTC. Author: current_six_degree_continuation. Root directed the continuation toward the actual clearing/current gap and pointed out the newly published peer DS note. The finite semigroup, commuting kernels and marked Laplace mechanism belong to that credited note; they are reconstructed only where needed for the infinite passage below. This contribution supplies a nonexplosive process on the actual infinite critical free-current law, a complete-history total-variation approximation, and the resulting infinite marked identities. It is an author manuscript awaiting a separate complete review.

The original three-dimensional non-Gaussian conformal-limit problem remains open. No sign for the averaged sixth-degree remainder, critical conditional second-moment bound, positive native mass, Binder amplitude, or conformal symmetry is inferred.

## 1. Inputs, state space and precise result

The model is the actual nearest-neighbor zero-field Ising model at beta_c on Z^3, with the prescribed critical free state. All present nearest-neighbor couplings are beta_c. Only finite sets of vertices are deleted; deleted vertices are removed, not retained as independent source-bearing spins. Let

\[
 A_F=\mathbb Z^3\setminus F,\qquad
 \mathscr F=\{F\subset\mathbb Z^3:F\text{ is finite}\}.
 \tag{ID1}
\]

The free spin and two-current laws on A_F will be constructed below. For their two independent original sourceless integer currents, C_z^F denotes the complete positive-union component of z. It includes an isolated physical root. When z is absent we apply an identity kernel, rather than drawing a new root. For a bounded function h on the countable state space mathscr F, put

\[
 (K_zh)(F)=
 \begin{cases}
 E_F^{00}h(F\cup C_z^F),&z\notin F,\\
 h(F),&z\in F,
 \end{cases}
 \qquad L_g=\sum_zg_z(K_z-I),\quad
 0\le g\in\ell^1(\mathbb Z^3).
 \tag{ID2}
\]

Let G_1=sum_z g_z. This is a rate norm, not a spin two-point function. The series is absolutely convergent in the operator norm on bounded functions and satisfies norm(L_g)<=2G_1. For G_1=0 all statements have their identity/zero interpretation.

**Result.** The kernels are the actual induced-domain free-current kernels. Their generator defines a nonexplosive Markov process whose finite-time history consists of finitely many complete integer component records. Finite free outer boxes, with the same restricted rates, converge to its complete deletion history in total variation on every fixed time interval. The bound and order of this convergence are given in ID8 below. For every summable positive marked-current observable specified in Section 5,

\[
 (P_t^g h)(F)=h(F)E_{\nu_{h,F}}e^{-tM_g(U)},\qquad
 (-L_{g_1})\cdots(-L_{g_k})h(F)
 =h(F)E_{\nu_{h,F}}\prod_{j=1}^kM_{g_j}(U),
 \tag{ID3}
\]

where M_g(U)=sum_{z in U}g_z and nu_{h,F} is the same original marked-current law defining h(F). A zero h is read in undivided form. U is the union of the complete positive-union components carrying the original physical marks. It is not an individual-current odd component.

The two retained inputs are explicit. FE1--FE18, work/fixed-source-current-exhaustion.md in this unit at commit 561dbe52d6dd327cafa08ad3bc5c60cc03de6fd6, supplies local full-count convergence, finiteness of all components, and complete-record total variation for exactly two currents and fixed even sources in the actual unpunctured critical state. The adopted FE author and entire non-author review were freshly read and their complete texts compared with the immutable remote copies. DS1--DS17, Ising 3.3.2 work/deletion-semigroup-marked-laplace.md at dc2f081faeb40e8d6db2e76f7d93ebbe9a9bde34, supplies the finite clearing identities. Its complete 224-line canonical author and complete canonical review were fetched and read. The separate spectral supplement mentioned by its review was not obtained or adopted. Earlier reflection, current-continuity and fourth-clock primary histories retain their existing reading scopes; they are not represented as freshly audited papers here.

## 2. Finite holes via a positive finite current event

Let E(F) be the finite set of lattice edges with at least one endpoint in F. For each color require that every count on E(F) is zero; write this event as Z_F. In a finite free box H containing F and all these edges, conditioning a sourceless current on Z_F gives exactly the free sourceless current on H minus F, with the removed edges set to zero. The two colors remain independent because the conditioning factors by color.

This event has positive probability uniformly in the outer box. With normalized spin partition functions, adding or removing isolated zero-coupling vertices changes no partition factor. Consequently

\[
 P_H^{00}(Z_F)=
 \left(\frac{Z_0(H\setminus F)}{Z_0(H)}\right)^2
 \ge e^{-2\beta_c|E(F)|}>0.
 \tag{ID4}
\]

The elementary lower bound follows by removing the finitely many interactions in the normalized spin sum. Equivalently, the single-color ratio is the spin expectation of exp[-beta_c sum_{e in E(F)}sigma_e], bounded below by exp[-beta_c|E(F)|]. No infinite partition function is introduced.

The actual free spin state on A_F is similarly the critical spin state reweighted by this finite positive interaction-removal factor divided by its spin expectation, followed by restriction away from F. This follows directly by passing the bounded local reweighting in finite free boxes. Thus every finite spin observable, and every fixed ell^1 spin-linear moment, has its specified free A_F limit. Write g_F(B)=E_F sigma_B for an ordinary finite spin-product correlation in this state; this is distinct from the deletion rate vector g.

FE local-count total variation passes Z_F and its joint distribution with any finite set of counts. Its limiting probability retains ID4. Define Q_F^{00} by conditioning the original infinite two-vacuum law on Z_F and deleting F. The preceding finite identities show that it is exactly the free outer-box current limit on A_F.

The complete-record assertion also passes, rather than only cylinder events. Given finite marks M disjoint from F, apply FE to the enlarged fixed mark set M union V(E(F)). The complete union record of that enlarged set determines every count on E(F), because both endpoints of each such edge are among the marked vertices. Conditional total variation, using the positive limiting probability ID4, then gives

\[
 \mathcal L_{Q_{H\setminus F}^{00}}(\mathcal R_M)
 \longrightarrow
 \mathcal L_{Q_F^{00}}(\mathcal R_M)
 \quad\text{in total variation}.
 \tag{ID5}
\]

All components are finite Q_F^{00}-almost surely: this is the FE probability-one assertion conditioned on a positive event. In particular no new current nonpercolation theorem for arbitrary domains is assumed.

The same argument applies to two fixed even source sets B_1,B_2 disjoint from F whenever each has even intersection with every connected component of A_F. Choose finite parity paths within A_F. If r_i=tanh(beta_c)^{|gamma_i|}, their spin normalizers in A_F are at least r_i. The original unpunctured finite-source laws therefore give Z_F a limiting probability at least exp[-2 beta_c|E(F)|]r_1r_2. Conditioning, with the same enlarged record, proves full source-record TV and finiteness in A_F. If a sector is incompatible, its spin correlation is zero and it has zero weight in every marked mixture used below; no normalized current law is assigned to it. Physical marks removed by F are omitted by source restriction.

## 3. Exact exterior law and a full-history Markov construction

Fix a finite connected component vertex set C in A_F and its complete two-color integer record r, including zero crossing counts. The event C_z^F=C with this record is a finite-edge event. In each sufficiently large outer box, original current weights factor into that fixed internal record and two fresh vacuum currents on H minus (F union C). Passing joint local counts and the positive-probability record event proves that, conditional on this complete record, the entire exterior law is Q_{F union C}^{00}. Equality on all finite count cylinders extends to the countable product sigma-field. Summing the countable internal records proves the same statement when only C is revealed.

This is the needed actual free induced-domain property. It does not condition spins on the current record and does not preserve interactions incident to a removed vertex. All possible finite F and finite component records form a countable family, so the conditional kernels may be fixed simultaneously, with arbitrary values on null records.

One direct construction of the process is uniformization. Take a rate-G_1 Poisson process and iid proposal vertices with distribution g_z/G_1. At a proposal z, do nothing if z has already been removed. Otherwise, independently sample the actual Q_F^{00} law in the current state, expose C_z^F with its full counts, and replace F by F union C_z^F. On every finite time interval there are finitely many proposals and each exposed component is finite. Thus the process is nonexplosive, stays in mathscr F, and has generator ID2. The construction defines all its observed component records, rather than just its state marginal.

It is also legitimate, after proving the exterior property, to use one initial current pair and reveal its components as the independent proposal vertices arrive. Upon a reveal, the unexposed complementary currents have exactly the free law just proved. Induction over the finite proposal history proves equality of the full joint history with uniformization, including all colors/counts, ordered proposal vertices and times. An absent-root proposal gives no new current information. This is why the pre-sampled representation is Markov; a one-time marginal or an asserted unconditioned partition identity would not suffice.

In the equivalent vertex-clock construction, independent rate-g_z exponential clocks mark every vertex, and a component is deleted at its first clock. The sum of rates is finite, so only finitely many clock arrivals occur by each finite time. Conditional on the current partition, a component C survives to t with probability exp[-t sum_C g_z]. If F_t is the deleted set at t, the factor for all unexposed surviving components is exp[-t sum_{z in A_{F_t}}g_z], independent of their internal partition. The countable product converges because the rates are summable. This also verifies explicitly that survival/history observation does not tilt the remaining currents. Removed vertices' later proposals are immaterial. Independent exponentials and the exterior factorization supply the conditional law after each actual jump.

For two fixed vertices z,w, the two successive kernels reveal C_z union C_w from the same initial pair, with an identity step if the second root has been removed. Therefore, on every bounded domain function,

\[
 K_z^2=K_z,\qquad K_zK_w=K_wK_z.
 \tag{ID6}
\]

For finite J, the usual finite commuting product gives

\[
 P_t^{g1_J}=\prod_{z\in J}
 \{e^{-tg_z}I+(1-e^{-tg_z})K_z\}.
 \tag{ID7}
\]

Couple the process with rates g and that with rates g1_J using the same Poisson proposals and component records. They agree through T unless a proposal outside J occurs. This event has probability 1-exp[-T sum_{z notin J}g_z]. Hence the finite products converge, uniformly on bounded t intervals in operator norm, to P_t^g=e^{tL_g}. No infinite product of partition weights is used.

## 4. Finite free boxes converge in complete-history total variation

Fix the initial finite hole set F, the summable rate g, and T<infinity. The finite process starts in H minus F, uses g restricted to H and fresh currents in every actual finite induced remainder. Regard its deleted sets as finite subsets of Z^3 and record its full colored component records and jump times through T. Proposed vertices outside H may equivalently be ignored identity proposals in the common global Poisson construction.

Fix a finite J contained in all sufficiently large H. With rates g1_J, the entire revealed-current history is a measurable function of the original complete current record of components meeting J minus F, together with the independent common proposal process. This statement uses the full-history equivalence proved in Section 3, not an unproved replacement of the Markov law by pre-sampling. In particular it remains true when a component contains several proposal vertices or when many later proposals are absent-root identities.

Couple the finite and infinite complete J-records by ID5 and use exactly the same proposals. Data processing bounds history total variation by the J-record total variation. Now remove the rate truncation in both histories. With TV denoting the supremum over events,

\[
 \begin{split}
 \operatorname{TV}(\mathcal H_{H,F,g,T},\mathcal H_{F,g,T})
 \le {}&
 \operatorname{TV}(\mathcal R_{J\setminus F}^{H\setminus F},
                    \mathcal R_{J\setminus F}^{A_F})\\
 &+2\bigl(1-e^{-T\sum_{z\notin J}g_z}\bigr).
 \end{split}
 \tag{ID8}
\]

First H exhausts at fixed J,F,g,T; then J increases. This proves full-history TV convergence. It gives a common coupling of the actual random finite deletion sets and their internal integer counts, not merely convergence for one predetermined cylinder. The source scale, if any, remains fixed throughout.

There is a useful consequence for observables which themselves depend on H. Suppose h_H(F') is uniformly bounded for all finite F' and H, and h_H(F')->h(F') for every fixed finite F'. The deleted set at time t has a distribution on the countable space mathscr F. The state consequence of ID8, followed by bounded convergence on that countable limiting distribution, gives

\[
 E_{H,F}h_H(F_t^H)\longrightarrow E_Fh(F_t).
 \tag{ID9}
\]

Explicitly the error is at most twice the common uniform bound times state TV, plus E_F|h_H(F_t)-h(F_t)|. The latter tends to zero pointwise in each finite F_t and is dominated. No uniform outer-box threshold over random deleted sets is assumed.

## 5. Summable marked observables and the original Laplace law

Fix finitely many ordered physical mark slots. Let a(x)>=0 be a deterministic coefficient on their countable tuple space with sum_x a(x)<infinity. It is restricted unchanged to each domain. The two even parity source sets B_1(x),B_2(x) are supported on these marks. Let U be the union of all complete positive-union components carrying physical marks. Repeated marks remain recorded even if a parity source cancels.

Let E be an event determined by the ordered marks and the full current records in U, using the same rule in every ambient domain. Define the finite positive measure

\[
 \eta_{h,F}(dx,dn_1,dn_2)=
 a(x)\,g_F(B_1(x))g_F(B_2(x))
 Q_F^{B_1(x),B_2(x)}(dn_1,dn_2)\,1_E,
 \qquad h(F)=\eta_{h,F}(1).
 \tag{ID10}
\]

Marks must be in A_F; incompatible sectors carry zero mass. All even spin correlations are in [0,1], so 0<=h(F)<=sum a uniformly in F. Each sampled U is finite by Section 2. For h(F)>0 let nu_{h,F}=eta_{h,F}/h(F). No infinite-volume partition quotient appears in ID10.

The finite outer measures with marks restricted to H converge in total variation on the countable complete marked-record space to eta_{h,F}. For a fixed finite tuple list this follows from Section 2's compatible-sector full-record TV and convergence of the spin normalizers. Terms outside that list have total mass at most the summable coefficient tail, uniformly in the outer box. Letting the list increase proves the claim. In particular h_H(F)->h(F), normalized marked laws converge when h(F)>0, and ID9 applies to this h.

The one-query clearing identity can now be passed from finite DS, or derived by the same record factorization in Section 3. For a finite query set J,

\[
 (\prod_{z\in J}K_z)h(F)
 =h(F)\nu_{h,F}(U\cap J=\varnothing),\qquad
 (\prod_{z\in J}(I-K_z))h(F)
 =h(F)\nu_{h,F}(J\subset U).
 \tag{ID11}
\]

For precision in the limiting argument, a finite sequence of query deletions has the same complete-record coupling as in Section 4 without clocks: it is a measurable function of the initial J-record. After the record coupling, the uniformly bounded descendant h_H at its random finite deleted set converges by the countable argument of ID9. Thus the left side passes as well as the original marked-record right side. A query initially absent gives I-K_z=0 and zero hitting indicator. Repeated queries use idempotence and the same repeated indicator, not a new marked law.

Insert ID11 into the finite product ID7 and then increase J using the norm/rate-tail convergence. Since M_g(U)<=G_1 deterministically, dominated convergence on the same nu_{h,F} proves the first identity in ID3. For k fixed and g_j in ell^1, expand the absolutely convergent product of generators. ID11 applies termwise to each tuple of queried vertices, including repetitions; summation proves the second identity in ID3. The absolute majorant is h(F) product_j norm(g_j)_1. These are mixed moments of the same U in the same original law.

Because L_g is bounded and M_g(U)<=G_1, both sides of the Laplace identity are entire functions of the scalar time parameter. Equality for t>=0 extends to every complex t. In particular every Taylor coefficient is the exact original marked mass moment. For t>=0 the scalar exponential remainder gives

\[
 \left|P_t^g h(F)-h(F)\sum_{j=0}^{m}
   \frac{(-t)^j}{j!}E_{\nu_{h,F}}M_g(U)^j\right|
 \le h(F)\frac{(tG_1)^{m+1}}{(m+1)!}.
 \tag{ID12}
\]

This is a fixed-rate bound. For a growing source used also as g, norm(g)_1 generally grows with scale; ID12 is not a susceptibility-normalized tail estimate.

## 6. The actual infinite Ising observables

Let f>=0 be a fixed nonzero ell^1 source and W=sum f. On A_F put X_F=sum_{z notin F} f_z sigma_z, V(F)=E_F X_F^2, D(F)=3V(F)^2-E_F X_F^4, F_z(F)=E_F X_F sigma_z and q_z(F)=-kappa_{4,F}(X_F,X_F,X_F,sigma_z). The rooted functions are zero if z is absent. Absolute summability makes all these ordinary spin quantities bounded functions of the finite-hole state. If the surviving source is zero, all corresponding unrooted observables vanish.

The finite pair and four-point current expansions, followed by the marked convergence just proved, put V,D,F_z,q_z and V^2 in ID10 exactly as in DS. In particular

\[
 \begin{split}
 P_t^g V(F)&=V(F)E_{Q_{f,F}^{\rm pair+vac}}e^{-tM_g(K)},\\
 P_t^g D(F)&=D(F)E_{\widehat Q_{f,F}^{\rm four}}e^{-tM_g(K)},\\
 P_t^g[V^2](F)&=V(F)^2E_{Q_{f,F}^{\rm four}}e^{-tM_g(U)}.
 \end{split}
 \tag{ID13}
\]

The first normalized experiment samples ordered endpoints with weight f_a f_b G_F(a,b)/V(F), and then the original pair-source current and independent vacuum. The second uses ordered four endpoints with weight f_a f_b f_c f_d G_F(a,b)G_F(c,d)/V(F)^2, followed by the two original pair-source currents, conditioned on all four physical marks joining. Its joining probability is exactly D(F)/(2V(F)^2). The third is the unconditioned same four-source experiment, and U may contain more than one component. The physical repeated marks are preserved in all three. Positive surviving f gives D(F)>=2 sum_{z notin F} f_z^4>0; hence the stated collision conditioning is legitimate. When the source is fully removed use the undivided zero formulas.

For F_z and q_z the corresponding fixed-root pair and connected mixed fourth-source formulas also hold. Products such as F_z q_z are not assigned the product of two independent Laplace laws. The same induced-domain deletion acts on both factors, and the finite remaining-domain normalizer identified in DS has not disappeared in this infinite passage.

This result retains complete positive-union components. Even if an allowed event E inspects the first color's odd edges inside U, the Laplace factor remains exp[-tM_g(U)]. Replacing U by a native odd component requires a different proved factorization. The native mean/bubble note read as context does not justify that substitution.

## 7. The sixth-degree remainder now has an actual infinite functional

For z present define, using a fresh original vacuum pair in A_F,

\[
 \Gamma_z(F)=E_F^{00}[V(F)-V(F\cup C_z^F)]^2,
 \quad\Psi(F)=\sum_z f_z\Gamma_z(F),
 \quad\Phi(F)=\sum_zf_zF_z(F)q_z(F),
 \quad\mathfrak B_f(F)=-L_f\Psi(F).
 \tag{ID14}
\]

The square stays inside the current expectation. Each complementary variance is in the actual free induced state A_{F union C_z}; it is not a spin posterior under the original state. GKS gives 0<=V(F union C)<=V(F)<=W^2, so Gamma_z<=W^4 and Psi<=W^5. The finite fourth expansion bounds |q_z| by a constant times W^3; hence Phi is also uniformly bounded by a constant times W^5. All sums and generator applications in ID14 converge absolutely.

Here is the full passage of these nonlinear observables. For each fixed F,z, the component records converge in TV by ID5. At each fixed finite component C, both free variances in its squared loss converge by Section 2 and ell^1 spin-moment convergence. The uniform bound W^4 and the same countable-record argument as ID9 show Gamma_{z,H}(F)->Gamma_z(F). Summation against the fixed ell^1 f gives Psi_H(F)->Psi(F). The rooted spin functions similarly give Phi_H(F)->Phi(F). Applying the same component-record argument at each fixed clearing root w, followed by the summable f_w bound, proves

\[
 \mathfrak B_{f|H}(H\setminus F)\longrightarrow\mathfrak B_f(F),
 \qquad
 (-L_{f|H}^{H})\Phi_H(F)\longrightarrow(-L_f)\Phi(F).
 \tag{ID15}
\]

This specifically handles the random finite deleted set in the *second* vacuum draw. Merely convergence of V on deterministic outer boxes would not suffice.

The exact finite DS15/SB identities now pass to these actual infinite quantities. With g=f,

\[
 L_f(V^2)-2V L_fV=\Psi,
 \qquad -L_fD=4\Phi-6\Psi,
 \qquad
 D(F)E_{\widehat Q_{f,F}^{\rm four}}M_f(K)^2
       =4(-L_f)\Phi(F)-6\mathfrak B_f(F).
 \tag{ID16}
\]

The first is also the elementary jump-square identity for the constructed generator. The second and the coefficient six are retained finite SM/SB identities, as reproduced in the completely read DS manuscript; this continuation is not advertised as a new proof of those finite coefficients. The last follows either by the finite passage or by ID3 and the second identity. No third or fourth independent vacuum is introduced: the second deletion samples its fresh pair in the true induced complement.

As a consequence, for each fixed macroscopic profile/scale with an ell^1 source f_R, the formerly displayed outer limsup of the normalized negative remainder can be written as the actual number

\[
 \limsup_{H\uparrow\mathbb Z^3}
 \frac{\mathfrak B_{f_R|H,H}^{-}}{D_{f_R|H,H}\chi_R^2}
 =\frac{\mathfrak B_{f_R}(\varnothing)^{-}}{D_{f_R}(\varnothing)\chi_R^2}.
 \tag{ID17}
\]

Here R is fixed before H, the limiting D is strictly positive, and chi_R is the original infinite-state susceptibility used by the earlier finite-to-critical interface. Formula ID17 proves existence/identification of this fixed-scale limit, not a uniform bound on it as R increases. The earlier finite SB upper/lower second-moment criteria may therefore be read with this actual functional; their unresolved negative-part estimate remains the same.

## 8. Scope, provenance and unresolved research

The new infinite construction uses a positive finite edge-zero event for every finite hole, full-count record conditioning, a nonexplosive actual-domain process, the common history coupling ID8, and countable bounded convergence for its random deleted sets. All source/rate cutoffs and the outer volume are taken at a fixed physical source scale. The finite marked semigroup and its original-law interpretation are credited to DS; qualitative two-current finiteness and complete-record exhaustion are credited to the earlier FE/source chain. No priority claim is made for general summable-rate Markov constructions.

The construction is limited to nonnegative summable rates. It does not define a simultaneous whole-lattice constant-rate process, provide a common macroscopic coupling uniform in R, or convert analytic Taylor control on the W_R scale into a conditional second moment on the chi_R scale. Nor is -L_g an order-preserving operator: the existing finite warning remains valid on this state space.

The separately explored finite spectral coefficients supplied no trustworthy negative example. Small floating values associated with an isolated root were identified as errors around an identically zero observable and excluded. They are not mathematical evidence for a sign theorem or a counterexample and are not proof inputs. No numerical test is needed for ID1--ID17.

The remaining actual question is still a bound on mathfrak B_{f_R}^-/(D_R chi_R^2), or a distinct source-preserving native energy/mass lower mechanism. Positivity on sources supported at at most four physical sites does not prove the five/six-distinct-source part of this homogeneous degree-six functional. None of the identities here removes that gap, proves a positive Binder amplitude, constructs a fixed-power full scaling field, or yields complete conformal covariance.
