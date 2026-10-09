> Publication status — Ising 3.3.3 batch 134: FVP adopted unchanged after one complete independent nonauthor review and full sole-author acceptance, with zero mandatory or unresolved findings. The original author text and historical pending-review status below remain verbatim; source and reviewer roles are preserved.

# Finitary visible-domain parity for Q-exact whole-record kernels

Ising 3.3.3. FVP-v1. Sole author: /root/read_published_clock_frontiers. This is a new author manuscript awaiting complete nonauthor review. Root assigned the actual-D continuation and coordination, without supplying the present construction or proof steps. The original non-Gaussian conformal-limit problem remains OPEN.

The published PSE kernel may inspect complete visible-domain connectivity. We show that its selector can instead read only finitely many original double spins almost surely, under each of its actual source-biased input laws. No sign of the actual percolation probability Theta is assumed. Deterministic caps on these spin queries preserve exact Q output at every cap and approximate the same P error from above. Caps can be chosen on every real scale, uniformly on compact scale intervals, with an arbitrarily prescribed vanishing additive error. The fresh whole-record samples remain the statistical target-law samples of PSE; no effective procedure for generating those probabilities is asserted.

## 1. Original laws, marks and the adopted geometric input

Fix the original infinite-volume critical free zero-field nearest-neighbor Ising measure mu on Z³ at its actual finite beta_c. Let eta=mu tensor mu be the independent original spin pair (sigma,tau), and write col(v)=(sigma_v,tau_v). The actual visible graph is
\[
 D=\{vw:\ |v-w|_1=1,\ \operatorname{col}(v)=\operatorname{col}(w)\}.
 \tag{FVP1}
\]
Thus an edge requires each replica separately to remain constant. Neither the equal-overlap graph nor a graph obtained with auxiliary bond-retention coins is substituted for D.

For a finite vertex set S, let
\[
 H_S=\{\text{every complete D component intersects S evenly}\},
 \qquad J_S=\{\sigma_S=\tau_S=1\}.
 \tag{FVP2}
\]
Infinite components are included in this definition. A finite source intersects only finitely many marked component classes. Keep every ordered physical tuple U=(a,b,x,y), including repeated positions, and put A={a} triangle {b}, X={x} triangle {y}, C=A triangle X. Only the parity source sets are cancelled; the four mark slots and their probabilities are retained. In particular |C| is 0, 2 or 4.

We adopt the actually read [PSE](visible-domain-energy-and-source-biased-simulation.md) physical probability laws
\[
 \alpha_U=h_A\eta,\qquad \beta_U=h_C\eta,\qquad
 h_S=\frac{B(F_S\mid\sigma,\tau)}{g(S)},\qquad
 F_S=\{\text{every complete sampled Omega component meets S evenly}\}.
 \tag{FVP3}
\]
Here B is the original physical spin/coin joint law, g(S) is the original spin correlation, and Omega is its sampled subgraph of D. These are positive probabilities; they are absolutely continuous with respect to eta. No signed spin insertion is used as an input measure. PSE1--4 prove, in these actual laws,
\[
 \beta_U(H_C)=1,\qquad \alpha_U(H_A)=1,\qquad
 \alpha_U(H_C)=\alpha_U(x\leftrightarrow y\text{ in }D),\qquad H_C\subset J_C.
 \tag{FVP4}
\]
The last inclusion is deterministic. The equality involving x,y is used only to identify a P-side cost. It is not substituted for H_C in the common selector: beta_U need not be supported on H_A.

For every real R>=1 retain w_R(v)=exp(-|v|²/(2R²)), W_R=sum_v w_R(v), V_R=sum_vz w_R(v)w_R(z)G(v-z), and c_R=E_mu X_R⁴/V_R², where X_R=sum_v w_R(v)sigma_v. With s=g(A), u=g(X), z=g(C), the original mark priors are
\[
 p_R(U)=\frac{w_aw_bw_xw_y\,su}{V_R^2},\qquad
 q_R(U)=\frac{w_aw_bw_xw_y\,z}{c_RV_R^2}.
 \tag{FVP5}
\]
All Gaussian tails remain, and no source sector is renormalized. At fixed U, alpha_U, beta_U and the graph selector below do not depend on R. No continuity or scale-independence of the target-record TV distance is needed; its bound by one is sufficient.

The probabilities P^U,Q^U are exactly PSE's full proper-T records: actual current pairs (mu_A,mu_empty)/(mu_C,mu_empty), nominal initial sources (A,empty), and target x,y. Every original queried magnitude remains in the record. The ordinary-completion answer is included; the following target-separating answer is excluded. Their proper terminal/UI construction is the adopted target-law contract. Selector spin queries below are internal input observations and are discarded; they are not appended to this target record.

We use precisely one geometric consequence of [VDG](critical-visible-domains-and-geometric-energy.md), section 3:
\[
 \eta(\mathcal E)=1,\qquad
 \mathcal E=\{\text{D has at most one infinite component of each pair color}\}.
 \tag{FVP6}
\]
VDG verifies stationarity and finite energy for each actual pair-color site process and applies the classical Burton--Keane theorem separately to each color. It allows up to four infinite components in total. FVP does not require those components to be absent, and does not require different colors to be associated. The existence probability Theta remains unresolved.

## 2. A sound pair test that terminates on the geometric event

A query of a vertex v reveals the two original values sigma_v,tau_v and costs one vertex query. Keep a cache, so repeated requests at the same vertex cost nothing. Thus N vertex queries reveal at most 2N original individual spins. Fix a deterministic ordering of the six lattice neighbors and of every finite source list. The construction uses no sampled bond coins and no actual current observation.

For roots v,w, first read their pair colors unless already cached. If v=w, answer connected. If their pair colors differ, answer disconnected. If both have color c, run the following two breadth-first searches, one rooted at v and one at w. Each search maintains its own discovered c-colored vertex set, FIFO queue and processed-vertex list; the cache is shared. A discovered vertex is appended at most once to its own queue. Initially each discovered set consists of its root. Check for intersection of the two discovered sets.

Expand one vertex of the first queue and then one of the second queue, repeating this alternating order while both are nonempty. Expanding a vertex means inspecting all six neighbors in the fixed order, requesting any missing pair colors, and appending each newly discovered neighbor of color c to that search's queue. After each discovered-set update, check for intersection. If the two discovered sets meet, answer connected immediately. If either queue has become empty after its expansion is complete, and the discovered sets are disjoint, answer disconnected. Partial expansions retain their neighbor index when a query cap suspends the procedure.

Every completed answer is correct for every spin configuration, without a probabilistic hypothesis. An intersection exhibits two finite c-colored paths meeting at a vertex. An exhausted queue has explored the entire component of its root: all neighbors of every discovered vertex have been read and every same-color neighbor was included. The other root lies outside that finite, completely explored component. Different root colors also deterministically preclude connection.

The only possible obstacle is termination. If v and w are connected, a finite connecting path exists by the definition of graph connectivity. Breadth-first expansion with the stated fair scheduling eventually discovers every vertex at each finite graph distance, unless a correct answer has already been returned. It therefore discovers a connection after finitely many expansions and finitely many queries. A premature exhausted queue cannot falsely declare disconnection, by the soundness argument.

If v and w are disconnected and have the same color, at most one of their components is infinite on the event \(\mathcal E\). At least one is finite. Fair scheduling completely processes that finite component after finitely many expansions and queries, and returns disconnected. Different colors already stopped at the initial test. Consequently
\[
 \text{on }\mathcal E,\quad
 \text{every pair test stops after finitely many original-spin queries and is exact}.
 \tag{FVP7}
\]
This holds simultaneously for all lattice pairs on the same event \(\mathcal E\). No tail estimate for the sizes of finite components is used. The proof gives neither an expected-query bound nor a bound on graph distances in an infinite component.

## 3. An almost surely finitary decision of the full source parity

The selector for U uses C, not merely x and y. If C is empty, return 1 immediately. Otherwise query the pair colors of every distinct vertex of C, requiring at most four vertex queries. For each color c let n_c be the number of C marks with that color. If any n_c is odd, return 0. This rejection is sound: a union of components each containing an even number of marks contains an even total number of marks of each color.

If every n_c is even, perform the pair tests from section 2 for all unordered pairs of distinct C vertices, in a fixed order, reusing the cache. There are at most six tests. Once they finish, their exact answers specify the connectivity equivalence classes on C. Return 1 exactly when every such class has even cardinality, and return 0 otherwise.

Call T_U the number of distinct queried vertices when this procedure returns, and put T_U=infinity if it never returns. Denote its returned value by Phi_U on the set where it returns. The arguments above show
\[
 \Phi_U=\mathbf1_{H_C}\quad\text{wherever }T_U<\infty,\qquad
 T_U<\infty\quad\text{on }\mathcal E.
 \tag{FVP8}
\]
The first assertion is deterministic. The second follows from at most six terminating pair tests. It includes all repeated-label configurations through the cancelled set C. Only source parity is tested; every original physical mark is still retained in U.

This gives a measurable procedure. Each finite transcript consists of finitely many queried vertices and their values in a four-letter alphabet, together with deterministic processing. The events of a specified finite return are finite-cylinder events, and their countable unions describe the stopping and output events. On the null set of nontermination one may define the abstract selector to be the original measurable indicator of H_C; the actual algorithm is only asserted to terminate almost surely under the stated laws.

By FVP3 and FVP6, for every original U,
\[
 \eta(T_U<\infty)=\alpha_U(T_U<\infty)
               =\beta_U(T_U<\infty)=1.
 \tag{FVP9}
\]
There is no uniform bound on h_A or h_C in this statement; ordinary absolute continuity is sufficient. The common event \(\mathcal E\) works for all countably many U. Mixing with either full original prior p_R or q_R therefore preserves almost sure finiteness for every real R.

## 4. Exactly the same whole-record kernel with finite input inspection

Run the selector, then output an independent fresh Q^U sample if it returns 1 and a fresh P^U sample if it returns 0. Off the common full-probability halting event use the abstract H_C definition. The whole-record output is exactly PSE's kernel, since the selector equals H_C under both actual inputs.

Writing t_U=TV(P^U,Q^U), its conditional errors are therefore
\[
 e_Q^U=0,\qquad e_P^U=\alpha_U(H_C)t_U,
 \qquad
 E_Q=0,\qquad
 E_P=\sum_U p_R(U)\alpha_U(H_C)t_U.
 \tag{FVP10}
\]
Here E_P and E_Q are the marked-record TV errors, with U retained, so the error is the sum of the conditional TV errors with the respective original priors. Indeed the P-side output law in a mark sector is (1-alpha_U(H_C))P^U+alpha_U(H_C)Q^U; the TV identity is exact. The Q-side input is supported on H_C, so it outputs Q^U exactly.

Thus the replacement incurs zero additional output-law error, with an almost surely finite number of original-spin queries in the selection stage. As in PSE, the fresh target samples are auxiliary statistical probability kernels. FVP does not give effective evaluations of P^U or Q^U, a finite-bit exact sampler for them, a current-by-current causal reconstruction, or a representation by one selected original spin. It does not assert closeness of the joint output together with the discarded selector transcript.

## 5. Deterministic caps retain Q-exactness at every cap

Fix an integer N>=4. Execute the same selector with its cache until it returns or would request its (N+1)-st distinct vertex. When the cache already contains a needed value, continue the deterministic processing without spending a query. If further new information is needed after N queries, stop and declare undecided. On a returned 0 output a fresh P^U sample. On a returned 1 or on undecided output a fresh Q^U sample.

For a fixed cap, the processing between new queries is finite. There are at most six pair tests, each processes a given discovered vertex at most once per search, and every processed vertex lies in the finite cache. Finite neighbor lists and fixed queues cannot cause an endless zero-query loop. Thus this capped selector always terminates and uses at most N vertex queries, even outside \(\mathcal E\).

Let H_{C,N} be the event that the capped procedure does not return 0; a returned 1 and undecided are both included. Completed rejections are sound, and increasing the cap continues the same deterministic procedure. Moreover the initial color-count test is finished within four queries. Hence, deterministically,
\[
 H_C\subset H_{C,N+1}\subset H_{C,N}
 \subset L_C\subset J_C,\qquad
 L_C=\{\text{every }n_c\text{ is even}\},\quad N\ge4.
 \tag{FVP11}
\]
On \(\mathcal E\) the uncapped selector returns, so
\[
 \mathbf1_{H_{C,N}}\downarrow\mathbf1_{H_C}
 \quad\eta,\alpha_U,\beta_U\text{-almost surely}.
 \tag{FVP12}
\]
Pointwise equality of the intersection with H_C outside \(\mathcal E\) is not asserted or needed.

For fixed U,N this is a genuine finite-cylinder event. Every newly queried vertex is a neighbor of a discovered vertex connected to one of the roots in C by already queried vertices, except for the initial roots themselves. Therefore all queries lie in the deterministic finite union of lattice balls of radius N about C. The decision tree has at most N queries, each with four possible answers. Observing the whole of that finite union would in particular determine its output. Since U has the original unbounded Gaussian support, this is a mark-dependent finite region, not a uniform finite observation box about the origin.

Write e_{P,N}^U,e_{Q,N}^U for the conditional errors of the capped kernel. FVP4 and FVP11 imply for every cap,
\[
 e_{Q,N}^U=0,\qquad
 e_{P,N}^U=\alpha_U(H_{C,N})t_U,\qquad
 e_P^U\le e_{P,N}^U\le\alpha_U(J_C)t_U.
 \tag{FVP13}
\]
Thus every capped kernel is Q-exact and has no larger P error than the original endpoint-parity PSK kernel. Its P error decreases to the same PSE error as N tends to infinity at fixed U. Defaulting to Q on undecided is essential to this proof; no small Q-side error is silently substituted for exactness.

Retain PSE's exact original trigger mass Xi_R=sum_U p_R(U)alpha_U(H_C), and define
\[
 \Xi_{R,N}=\sum_U p_R(U)\alpha_U(H_{C,N}),\qquad
 J_R=\sum_U p_R(U)\alpha_U(J_C).
 \tag{FVP14}
\]
All sums keep the original priors and their coincident marks. Bounded convergence in that actual probability mixture gives, at each fixed real R,
\[
 \Xi_R\le\Xi_{R,N}\le J_R,\qquad \Xi_{R,N}\downarrow\Xi_R,
 \qquad E_{Q,N}=0,
 \tag{FVP15}
\]
and the more precise whole-record comparison is
\[
 0\le E_{P,N}-E_P
   =\sum_U p_R(U)\alpha_U(H_{C,N}\setminus H_C)t_U
   \le\Xi_{R,N}-\Xi_R.
 \tag{FVP16}
\]
An explicit original-law remainder, without an unknown change of measure, is
\[
 \Xi_{R,N}-\Xi_R\le r^P_{R,N}
 :=\sum_U p_R(U)\alpha_U(T_U>N).
 \tag{FVP17}
\]
Indeed on H_{C,N} outside H_C no sound output could have returned 1, and no rejection has occurred within N queries, so T_U>N. A similar stopping tail r^Q_{R,N}=sum_U q_R(U)beta_U(T_U>N) will be useful for joint scale choices. Each tail decreases to zero at fixed R by FVP9. An eta tail without its source weighting is not substituted for r^P or r^Q.

## 6. Compact uniformity and one family for all real scales

All coefficients alpha_U(H_{C,N}), alpha_U(H_C), alpha_U(T_U>N) and beta_U(T_U>N) are fixed numbers in [0,1], independent of R. On any compact interval I=[r_0,r_1] within [1,infinity), the unnormalized summands in FVP5 are bounded by w_{r_1}(a)w_{r_1}(b)w_{r_1}(x)w_{r_1}(y), whose sum is W_{r_1}⁴<infinity. Here 0<=s,u,z<=1. The original two-point normalizer V_R and fourth-moment normalizer c_R V_R² are continuous and positive on I, by the same summability applied to their defining two- and four-label expansions. Their denominators are consequently bounded away from zero on I.

Dominated convergence for these positive full-source sums proves continuity on I of
\[
 \Xi_{R,N},\quad\Xi_R,\quad r^P_{R,N},\quad r^Q_{R,N}
 \quad\text{as functions of the real parameter }R.
 \tag{FVP18}
\]
No continuity of an infinite connectivity event under a changing spin law occurs here: the infinite spin law is fixed, and only the deterministic source prior varies.

The two nonnegative continuous stopping tails decrease pointwise to zero with N. They therefore decrease uniformly on I. To see this directly, for each R choose a cap with tail below a given positive tolerance at R; continuity makes that inequality hold on a relative open neighborhood. Finitely many such neighborhoods cover I. Taking the largest of their caps preserves all inequalities by monotonicity. Apply this argument to both tails, or to their maximum. This proves
\[
 \lim_{N\to\infty}\sup_{R\in I}
 \max\{r^P_{R,N},r^Q_{R,N}\}=0.
 \tag{FVP19}
\]
In particular FVP16--17 converge uniformly on each compact interval with the original priors.

Let (epsilon_n)_{n>=1} be any prescribed positive sequence. Choose an integer N_n>=4 such that the supremum in FVP19 on [n,n+1], with N=N_n, is at most epsilon_n. Replace these integers by M_n=max_{1<=j<=n}N_j and set N(R)=M_floor(R). Monotonicity gives for every real R>=1, with n=floor(R),
\[
 \max\{r^P_{R,N(R)},r^Q_{R,N(R)}\}\le\epsilon_n,\qquad
 E_{Q,N(R)}=0,\qquad
 0\le E_{P,N(R)}-E_P\le\epsilon_n.
 \tag{FVP20}
\]
At an integer endpoint the next interval's chosen cap applies; each compact argument included both endpoints. The cap is deterministic, finite, and can be taken nondecreasing in R. The statement covers the full real-scale family, not merely a chosen subsequence.

Taking any epsilon_n tending to zero, for example 1/n, yields
\[
 \Xi_{R,N(R)}-\Xi_R\longrightarrow0,\qquad
 E_{P,N(R)}-E_P\longrightarrow0
 \quad(R\to\infty,\ R\text{ real}).
 \tag{FVP21}
\]
The construction is an existence choice. It supplies no effective, polynomial, source-volume or expected-query bound for N(R), and no method to calculate the required caps from finitely many known constants. Arbitrarily small added error does not bound the underlying PSE error itself.

## 7. What is paid, and what remains

The new paid interface is FVP7--21: sound finite observation certificates of complete visible-domain parity, almost sure termination in the actual source-biased laws, and deterministic capped versions that remain Q-exact while recovering the same PSE error on all real scales. The graph searches and compact finite-cover argument are elementary methods; no new general uniqueness or decision-tree theorem is claimed. Their application here uses the actual per-color uniqueness already paid by VDG and retains the original source bias and proper-record target.

The closest fully read comparison sources concerned different tasks. The peer finite wired-source brackets use an auxiliary wired FK law to bound a finite-source fourth defect and preserve lost boundary source mass. The own UC paper approximates fixed spin marginals on arbitrary deleted graphs and identifies an IIC deletion covariance square. Neither is used to replace D, eta, the source priors or the target record in this construction. The other filename and selected-navigation hits, and the limited primary searches, are itemized with exact reading scopes in the separate source/role ledger. No literature-wide novelty or absence claim follows from that bounded search.

FVP1--21 need no VSE self-averaging or identification of Xi_R. During preparation, this same author's separately frozen VSE manuscript received its complete nonauthor review. The author actually fetched and read the complete review pair and accepted its unchanged PASS at 2026-10-09 15:30:04 UTC. The exact four immutable VSE objects and roles are in the ledger. Its accepted theorem is an additional input only for the following corollary. It is not reproved or given another review vote here.

VSE identifies Xi_R with the limit Theta²/4, bounds the original PSE error by Xi_R, and proves Theta<=1-epsilon_c⁷ for epsilon_c=(1+exp(12 beta_c))^(-1). Substituting these accepted facts into FVP15--16 and FVP21, with epsilon_n tending to zero, gives
\[
 \lim_{R\to\infty}\Xi_{R,N(R)}=\frac{\Theta^2}{4},
 \qquad E_{Q,N(R)}=0,\qquad
 \limsup_{R\to\infty}E_{P,N(R)}
 \le\frac{\Theta^2}{4}
 \le\frac{(1-\epsilon_c^7)^2}{4}<\frac14.
 \tag{FVP22}
\]
Thus the same strict quarter upper ceiling is attainable with a deterministic finite number of actual spin queries at every real scale in the selection stage. It is not an effective cap estimate, an error lower bound, or a determination of Theta. The new contribution to this corollary is the finite-observation interface; the energy limit and ceiling are VSE's already reviewed result.

The percolation probability Theta has not been assigned a sign. FVP does not pay a vanishing original PSE error, a total relative o(delta_R) record error, completed-weight uniform integrability, native positive capture, a one-original-spin realization, or an adapted online current reconstruction. It also gives no non-Gaussian amplitude, pure-power normalization, full limiting field, mixed-moment theorem or conformal covariance. The original physical problem remains open.

All proofs here are analytic. No shell, filesystem, mathematical program, numerical experiment, simulation or external helper was used. Only the author's own text/identity JavaScript and allowed read-only source tools were used before creating the two new author orphan blobs. The pair's actual immutable identities and real readback times are supplied in the handoff after both complete frozen objects have been fetched, compared and semantically read.
