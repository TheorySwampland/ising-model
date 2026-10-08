# A joint collision-conditioned window for mass, seed means and predictable cost

Research date: 2026-10-08 UTC. Unit Ising 3.3.2. New contribution prepared by branch_energy_audit, with root's contribution to the predictable cutoff formulation, the boundary-safe fixed-scale passage and the joint-window bookkeeping. The actual lower quantile is credited to Ising 3.3.3's LQ theorem; this note transfers it to our existing seed means and sequential cost. At author freeze complete non-author review was pending. Frontier_intake subsequently froze a complete independent raw review; see the [complete non-author review and canonical binding](review-joint-collision-mass-and-cost-window.md) and [batch50 source index](../input/batch50-source-index.json). No second-moment budget, collision-amplitude lower bound or conformal-limit claim is assumed or proved.

## 1. Original law and the new conclusion

Fix a nonzero nonnegative Schwartz function f on R3 in the prescribed critical free nearest-neighbor Ising state. For sufficiently large real R, set
\[
 f_R(z)=f(z/R),\quad X_R=\sum_z f_R(z)\sigma_z,\quad
 V_R=E X_R^2,\quad D_R=3V_R^2-E X_R^4,\quad
 \chi_R=\sum_{|z|_\infty\le R}G(z).
 \tag{JW1}
\]
The original law chooses ordered physical marks (a,b,c,d) with mass
f_R(a)f_R(b)f_R(c)f_R(d)G(a,b)G(c,d)/V_R^2 and then two independent integer currents of boundaries a symmetric-difference b and c symmetric-difference d. Let E4 mean that all four PHYSICAL occurrences join in the full positive union support. Repetitions and isolated marked roots are retained. Write
\[
 \delta_R=Q_R(E4)=\frac{D_R}{2V_R^2},\qquad
 \widehat Q_R=Q_R(\,\cdot\mid E4),\qquad
 M_R=\sum_{z\in K}f_R(z),\qquad
 O_R=\sum_{z\in\mathcal B_K}f_R(z).
 \tag{JW2}
\]
Here K is that joined component, and mathcal B_K consists of vertices incident to odd TOTAL-current edges in K. Thus 0<=O_R<=M_R. It is not the native odd component of either original color.

Adopt CK's compatible residue extension of this same law and its charge-zero stopping record alpha, including all queried zero edges. Conditional on alpha, the edge-deleted residual graph H_alpha carries the proved fresh double-vacuum TOTAL-support representation, with mandatory core seeds and independently activated optional seeds. In the all-four-coincident case the mandatory physical root remains a singleton. We use T for the complete activated seed set, including the mandatory core.

Define the two actual conditional means and VC's sequential predictable cost:
\[
 \mu_R=E_{\widehat Q_R}[M_R\mid\alpha],\qquad
 \nu_R=E_{\widehat Q_R}[M_R\mid\alpha,T],\qquad
 \mathcal A_R=\sum_i m_i,\quad
 m_i=E[X_i\mid\mathcal F_{i-1}].
 \tag{JW3}
\]
In the last expression, X_i is the observer mass of the next previously unexposed complete residual component, or zero for a covered seed, in a fixed ambient seed order. The initial sigma-field contains alpha and T, not the complete unrevealed current or K. The cost and filtration are detailed below. All five quantities M_R,O_R,mathcal A_R,mu_R,nu_R live on ONE actual extension of the unchanged collision-conditioned experiment.

The new combined conclusion is that constants 0<ell_f<H_f<infinity and p_f>0 exist such that
\[
 \boxed{\quad
 \widehat Q_R\!\left(
 \ell_f\chi_R\le
 \min\{O_R,M_R,\mathcal A_R,\mu_R,\nu_R\}
 \le\max\{O_R,M_R,\mathcal A_R,\mu_R,\nu_R\}
 \le H_f\chi_R\right)\ge p_f
 \quad}
 \tag{JW4}
\]
for every sufficiently large real R. This is one common positive-probability window, not five unrelated marginal statements. It is obtained without assuming any of the still-open normalized second moments. The scale limit follows the actual free outer limit at each fixed R.

## 2. A finite predictable-budget lemma

Let (mathcal F_i)_(i=0)^n be any finite filtration and X_i>=0 integrable and mathcal F_i-measurable. Put
\[
 m_i=E[X_i\mid\mathcal F_{i-1}],\qquad
 A_i=\sum_{j=1}^i m_j,\qquad
 M=\sum_{i=1}^n X_i,\qquad A_*=A_n.
 \tag{JW5}
\]
Every A_i is mathcal F_(i-1)-measurable: the current m_i and all previous m_j are known before X_i. For deterministic y>=0 define
\[
 I_i={\bf1}_{\{A_i\le y\}},\qquad
 Y_y=\sum_i I_iX_i,\qquad Z_y=\sum_i I_im_i.
 \tag{JW6}
\]
Since A_i is nondecreasing, the retained positive increments form a prefix whose final predictable sum does not exceed y. Hence 0<=Z_y<=y. Crucially, the increment whose predicted mean would first cross the budget is EXCLUDED. Stopping after including that increment would allow an overshoot and would not prove this bound.

Predictability, the tower property and finite summation give E Y_y=E Z_y<=y. On {A_*<=y}, every I_i=1 and Y_y=M. Thus, for x>0,
\[
 \boxed{\quad
 P(M\ge x,\ A_*\le y)\le\frac{y}{x},\qquad
 P(A_*>y)\ge P(M\ge x)-\frac{y}{x}.
 \quad}
 \tag{JW7}
\]
The probability may of course be capped at one. The proof also covers y=0: any included zero-mean nonnegative increment vanishes almost surely. It uses neither a bounded-increment assumption nor a variance estimate, and does not assume independence of X_i. It works conditional on an initial sigma-field whenever the finite conditional setup holds.

For comparison, any sub-sigma-field mathcal H and mu_H=E[M|mathcal H] satisfy
\[
 P(M\ge x,\ \mu_H\le y)
 \le\frac{E[M{\bf1}_{\{\mu_H\le y\}}]}{x}
 =\frac{E[\mu_H{\bf1}_{\{\mu_H\le y\}}]}{x}
 \le\frac{y}{x}.
 \tag{JW8}
\]
This is ordinary conditional Markov. Neither JW7 nor JW8 is a universal upper moment estimate. The new use here is their joint application to the actual current cost and its two specified conditional means.

As a finite corollary, if P(M>=x)>=p>0 and mu_0,mu_1 are any two such conditional means, set y=px/6. A union bound over JW7 and the two copies of JW8 gives
\[
 P(M\ge x,\ \min\{A_*,\mu_0,\mu_1\}>px/6)\ge p/2.
 \tag{JW9}
\]
No independence between the cost, either conditional mean and M is required.

## 3. Matching the lemma to the actual current exploration

First work in a finite free graph with any nonnegative source f and observer g. On a positive-probability CK stopping cell alpha, sample its actual optional seeds independently of the fresh residual double-vacuum representation, and include their complete realization in mathcal F_0. After a complete component is revealed, its crossing currents are zero in both vacuum colors. Product current weights leave two fresh original sourceless currents in the induced vertex complement. Repeating this factorization after each disjoint reveal gives the exact finite complete-component filtration of VC.

If seed t_i was already covered, set X_i=m_i=0. Otherwise let D_i be the current induced vertex complement of the INITIAL edge-deleted H_alpha, and reveal the entire residual component C_i of t_i. Singleton switching gives
\[
 X_i=\sum_{z\in C_i}g_z,\qquad
 m_i=\sum_{z\in D_i}g_zG_{D_i}(t_i,z)^2,\qquad
 \sum_iX_i=M_g(K),\qquad
 \mathcal A_g=\sum_i m_i .
 \tag{JW10}
\]
The finite seed list can be padded with zero steps to the deterministic number of graph vertices. Thus JW5 applies on the full original conditioned law, with alpha and T included at time zero. In particular JW7 holds for (M_g,mathcal A_g). The equality E mathcal A_g=E M_g also follows immediately from this finite filtration.

The residual components in JW10 are obtained after deleting ALL queried edges, including queried zeros. They are not the one original collision component K viewed as a single block. K is their union after selecting those hit by activated seeds. Replacing the residual partition by K would change m_i and would not give the proved filtration. Likewise, fresh residual colors represent the conditional TOTAL-current/support law; they are not identified with restrictions of the two original sourced colors.

Although the complete marked category record eventually determines the seeds, revealed components and cost, that complete record is not placed in mathcal F_0 when proving the conditional expectation in JW10. Its role in recovering a limiting record function must be separated from its role in the reveal filtration.

## 4. What is adopted from the new LQ theorem

For precision, LQ's finite result uses a dominated observer 0<=g<=a_0 f and
\[
 F_z=E(X_f\sigma_z),\quad
 q_z=-\kappa_4(X_f,X_f,X_f,\sigma_z),\quad
 D=-\kappa_4(X_f),\quad
 \Phi_g=\sum_zg_zF_zq_z,\quad
 r_g=\Phi_g/D,\quad c_g=5a_0F_*,
 \quad F_*=\max_zF_z.
 \tag{JW11}
\]
These are deterministic quantities on the initial graph, with the same original f in all four source slots. Its exact marked deletion-semigroup identity and evolving-potential estimate prove
\[
 \begin{split}
 1-E_{\widehat Q_f}e^{-tM_g}
   &\ge\frac{r_g}{c_g}(1-e^{-c_gt}),\qquad t\ge0,\\
 \widehat Q_f(M_g>\eta r_g)
   &\ge\frac{r_g}{c_g}
             (1-\eta+\eta\log\eta),\qquad 0<\eta<1,\\
 r_g&\le E_{\widehat Q_f}M_g\le4r_g.
 \end{split}
 \tag{JW12}
\]
A zero observer gives zero statements without division by r_g. For nonzero f, c_g>0. The denominator of this law remains D/(2V^2), not the auxiliary joined-source normalizer. Nothing in our cost construction changes g or f in this experiment.

The substantive extra estimate in LQ is obtained on every induced descendant U: if Q_g is minus the finite vacuum-deletion generator, then Phi_g(U)<=Q_gD(U)<=4Phi_g(U) and 0<=Q_gPhi_g(U)<=c_gPhi_g(U). The latter uses the proved finite fourth-clock deletion monotonicity and the exact clearing identities, not positivity of Q_g as an operator. The positive SEMIGROUP yields its lower exponential evolution. We adopt LQ's full proof with its stated finite source hypotheses; we do not infer it from its review's verdict.

For the prescribed infinite state and fixed Schwartz f, LQ proves its fixed-R passage and the positive-core lower bound r_(f,R)>=c_f chi_R, while SX bounds F_*<=C_f chi_R. Consequently the first two lines of JW12 give constants c,p>0 with Qhat_R(M_R>=c chi_R)>=p at every sufficiently large real R. The existing SX comparison is
\[
 E_{\widehat Q_R}(M_R-121O_R)_+^2
 \le C_f\{(1+\log R)^2+\chi_R/R\}
 =o(\chi_R^2),\qquad
 E_{\widehat Q_R}M_R\le C_M\chi_R .
 \tag{JW13}
\]
On the mass event, outside an exceptional event of vanishing probability, O_R>=c chi_R/242. An upper cutoff on M_R then costs only its first-moment Markov tail. This is precisely LQ27: for fixed b,B,q>0,
\[
 \widehat Q_R(b\chi_R\le O_R\le M_R\le B\chi_R)\ge q
 \tag{JW14}
\]
at all sufficiently large real R. It is not a square-moment bound, and no SQ subsequence or hypothesized Binder collapse occurs in JW13--JW14.

## 5. Fixed-R passage of the new finite inequality

Here R is fixed FIRST. Write W_R=sum_z f_R(z)<infinity. SX and CK supply a common countable space of finite complete marked category records with compatible residue lift. The true finite-free-box conditioned laws P_n converge in total variation to the actual extended Qhat_R law. Source tuples remain a summable mixture of finite physical tuples; D_(R,n) tends to D_R>0 at this fixed R. No lower bound for delta_R uniform over R is being asserted.

On each fixed limiting record, the activated seeds and all reached residual components lie in the finite K. After deleting its recorded queried edges, their complete residual records are recovered inside K; zero original crossings prevent them leaving it. The number of seed steps on that record is finite. The drift in JW10 uses free covariances on a lattice with finitely many recorded edges and vertices deleted. Each covariance converges along the free outer boxes, and the observer tail of any bubble is bounded by sum_(z outside J) f_R(z), independently of the box or deleted graph. Therefore
\[
 (M_{R,n}(\omega),\mathcal A_{R,n}(\omega))
       \longrightarrow(M_R(\omega),\mathcal A_R(\omega))
 \quad\hbox{on every fixed admissible finite record }\omega .
 \tag{JW15}
\]
Together with record TV, finite-family truncation implies convergence in distribution of this pair. The argument uses bounded continuous test functions and requires no uniform integrability of mathcal A squared. SX separately proves the exact limiting first moment E mathcal A_R=E M_R by its fixed-R uniform bound E mathcal A_(R,n)^2<=6W_R^2; only first-power UI is used for that identity.

To pass JW7 without assuming continuity at a threshold, fix x>0,y>=0 and 0<epsilon<x. The open event {M>x-epsilon,mathcal A<y+epsilon} has limiting probability at most the liminf of its finite-box probabilities. Each is bounded by (y+epsilon)/(x-epsilon), by the finite inequality. The desired event {M>=x,mathcal A<=y} is contained in this open event. Let epsilon decrease to zero:
\[
 \boxed{\quad
 \widehat Q_R(M_R\ge x,\mathcal A_R\le y)\le y/x .
 \quad}
 \tag{JW16}
\]
Equivalently one can apply the open-set bound after finite-record truncation. This probability passage requires neither an infinite exterior vacuum sampler nor convergence of any stopped unbounded expectation.

For mu_R and nu_R, their definitions are actual bounded conditional expectations, 0<=mu_R,nu_R<=W_R, so JW8 applies directly to the limiting law. SMV constructs the same functions by positive-cell quotients at fixed R: the probabilities of alpha or (alpha,T) cells converge, and the numerators converge by M_(R,n)<=W_R and record TV. On a cell of positive limiting probability their ratios converge. Zero-probability cells require no chosen current kernel. Thus these means coincide with the intended existing SMV variables, rather than newly selected versions of a different experiment.

In particular,
\[
 E\mathcal A_R=E\mu_R=E\nu_R=E M_R\le C_M\chi_R .
 \tag{JW17}
\]
The critical construction and JW16 are established at each fixed R. Only afterward are the uniform-in-large-real-R inputs JW13--JW14 applied.

## 6. A common lower and upper window

Use the constants in JW14 and JW17, decreasing q to at most one if necessary. Define
\[
 \ell_f=\frac{bq}{12},\qquad
 H_f=\max\{B,12C_M/q\}.
 \tag{JW18}
\]
Since b<=B may be arranged, ell_f<H_f. On the base event in JW14, M_R>=b chi_R. For each of the three variables mathcal A_R,mu_R,nu_R, JW16 or JW8 bounds the probability of this base event together with that variable at most ell_f chi_R by ell_f/b=q/12. The union of all three lower failures has probability at most q/4.

Their upper failures are controlled without a square moment: by JW17, the union probability that one of these same three variables exceeds H_f chi_R is at most 3C_M/H_f<=q/4. Subtracting these two exceptional probabilities from the base event yields
\[
 \begin{split}
 \widehat Q_R\bigl(&b\chi_R\le O_R\le M_R\le B\chi_R,\\
                 &\ell_f\chi_R<\mathcal A_R,\mu_R,\nu_R
                                      \le H_f\chi_R\bigr)
 \ge q/2 .
 \end{split}
 \tag{JW19}
\]
The three-variable interval notation means that EACH of the three lies in that interval. This proves JW4 with p_f=q/2. No conditional independence between these three variables, or between any of them and O_R, was used. The simultaneous upper cutoff only uses first moments. The result also implies a susceptibility-scale positive lower quantile for each of these actual budget representatives separately.

## 7. What has changed, and what remains open

LQ has now supplied the original self-source CONDITIONAL mass and total-odd lower quantiles without assuming a second moment. JW19 adds a common positive-probability window for both existing seed means and the deduplicated predictable cost in that very same experiment. Thus our historical second-moment criteria remain valid sufficient routes to those lower quantiles, but they are no longer prerequisites for obtaining the quantiles. Frozen earlier texts need not be retrospectively rewritten as if they had used LQ.

The normalized upper square moments of M_R and mathcal A_R remain open. The SMV budgets E mu_R^2 and E_(alpha,T)(mathcal R_(alpha,R)(T))^+ remain open as well. A positive-probability window and a first-moment upper bound leave room for a rare upper tail with a large second moment. JW19 supplies no sign or bound for this residual covariance positive part, no bound for the corresponding predictable-cost variance interface, and no critical estimate for the averaged sixth-degree clearing negative part.

Nor does JW19 establish that an adaptive residual H_alpha belongs to a finite cactus or other graph class on which a clearing sign has been proved. It gives no scale-uniform positive lower bound for an original spin three-pin prediction remainder. Those geometric and prediction interfaces need their own hypotheses; a conditional mass window does not provide them.

For any event E in the compatible extended record, returning to the unchanged unconditioned experiment means
\[
 Q_R(E4\cap E)=\delta_R\,\widehat Q_R(E),
 \qquad \delta_R=D_R/(2V_R^2).
 \tag{JW20}
\]
The extension can be sampled after the original record, so this equation is simply conditioning, not a comparison of different source ensembles. JW19 therefore gives an unconditioned probability at least (q/2)delta_R, not a scale-uniform positive lower bound. The total-odd set still need not belong to one native odd component of either original color and supplies no native critical-energy estimate. The original non-Gaussian conformal field-limit target remains open.

## 8. Exact sources and reading/contribution boundary

All five texts below were fetched in full as actual immutable Git blobs, hashed from their complete UTF-8 bytes, and matched to their exact paths in the complete untruncated 3,899-entry tree c08e65dfc3668ffc057cda102b152bb272739076 at the actual public commit d186c1416c8d4e45e91b3ba1ee0595b9aba3c2bf. Prefix P333 means research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3; P332 means research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2.

| Source and exact relative path | Actual Git blob | UTF-8 bytes / literal LF | SHA-256 |
|---|---|---:|---|
| LQ, P333/work/collision-mass-laplace-quantile.md | 90b84607033aa38d92a7aed10fe3130232645c5f | 19739 / 267 | c4d0c3a670f17bfffa4f6e2510fb8722faae00c046cfd7a0300cea42836eda17 |
| LQ complete review, P333/work/review-collision-mass-laplace-quantile.md | be7baf8942a0b6113d9387d9d46cff6cb630d3c7 | 36900 / 359 | 43c2d3b22161a1675a043ecd0bab198b9192c3342672f6103ade6542a7bf1967 |
| VC, P332/work/predictable-vacuum-seed-cost.md | efe7657d54822b4c6b62abf35a541e13fc6df355 | 21238 / 240 | b25e9d59f8174442aa67a749ce837d54cc6cef7ea163aa6e17e8aea8a58e75cd |
| SX, P332/work/schwartz-self-source-mass-budget.md | 037aa29e1b389c023648ee979052c218202579df | 23559 / 295 | f6e73ec51864c476da38e4ecebfd0e9b6f6e7d1153d4b43567c47463be198cff |
| SMV, P332/work/seed-mean-variance-and-cloud-covariance.md | 9d80a942209825a94d220fdd08b539d8ab62752d | 26507 / 320 | af832b39fdc728d14af72ea154b7355084e924f6aa9278265feaf2077ccf50d3 |

Each of the five complete texts was freshly read. LQ's full finite potential/semigroup/probability proof and its fixed-scale, source-domination and total-odd scopes were checked as written; its complete review was read as a separate reconstruction and scope record, not as a substitute for the main proof. Its earlier CL/clock/SC/HP/DS/FM/SG ancestry is adopted at LQ's recorded depth. No fresh complete audit of all those upstream primary manuscripts or external papers is claimed here. In particular the already credited finite fourth-clock theorem is not promoted to a general higher-order Ursell monotonicity statement.

The fresh whole VC/SX reads establish the exact finite exploration and Schwartz record-function passage used in Sections 3 and 5. The fresh whole SMV read identifies the actual two conditional means and their fixed-R quotient construction. CK's underlying category-local kernel is retained through these proved texts and the writer's earlier complete author construction and independent review history; it was not freshly re-read in full for this note. The prior RC, cactus and three-pin manuscripts are not proof inputs, and this work does not claim a fresh full audit of their proofs or reviews.

The new current application of predictable pre-budget truncation, its transfer to all three cost/mean variables and the simultaneous window are by branch_energy_audit. Root explicitly checked and contributed the A_i-predictability/excluded-crossing formulation, the epsilon threshold passage and the common-window bookkeeping; root is a mathematical contributor, not an independent reviewer. The generic tower/Markov stopping device itself is an elementary probabilistic argument, not a claim of a new general stopping principle. The actual critical mass/total-odd lower quantile is due to the cited peer LQ authors, and the original mean, exploration and conditional-kernel inputs retain their respective authors.

branch_energy_audit previously authored or coauthored VC, CK, SMV, DS and SB, so these rereads do not constitute additional non-author reviews of those works. At this new author freeze the complete manuscript exists in memory only. No new numerical test, finite-graph search, current-count truncation, local-file modification, remote write, publication, ref change or Forum action has been performed for it. Complete non-author review and any later immutable preservation are separate actions. All older frozen manuscripts and other units remain unchanged. Subsequently the exact raw was saved as actual blob 1172d42267ff2ec18c47650af29dcaa76bb91453, 20897 UTF-8 bytes /242 LF, SHA-256 69eae802a4a764acfc2a943d44e93ae99988080ecc35d4bed1ba580b8e4cb0a8, with complete readback at 2026-10-08 07:52:07 UTC. Root then read all 242 lines as the disclosed contributor. These later preservation and reading actions do not change the original freeze history.
