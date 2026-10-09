# First arrival at the whole actual active pool: exact Ising response transport and its projection defect

Ising 3.3.1, 2026-10-09. One bounded author attempt by fixed_window, requested by root. Scratch only; no independent review is asserted. All P40/ST and older freezes are unchanged.

**Outcome.** A finite parity expansion gives a positive transport of the full Gaussian response to every vertex of the actual terminal active pool. Its exact continuation kernel is the covariance after the transport history's own edge deletions. Restoring the covariance of the original terminal graph introduces an explicit nonnegative defect. The transported block is proved to be a positive response majorant; it is a covariance projection precisely when that defect vanishes. Both its actual overlap and its full energy are computed below, including the defect. This attempt does not bound its original completed-measure mean cost or give a positive captured-energy floor. The new recorded content is the exact first-arrival identity, the whole-pool bounds and the explicit projection-defect formula; it is not another proposed sufficient criterion.

## 1. The original completed measure remains fixed

Keep OC's original one-pair terminal NS record beta, its unchanged independent target pair pi_R(dx dy), and the full Gaussian w=w_R with original variance V=V_R. The actual residual graph and actual pool are

\[
 H_\beta=G\setminus F_\beta,\qquad
 D_\beta=\{z:\deg_{H_\beta}(z)>0\}\cap[A_\beta\cup V(F_\beta)].
 \tag{FT1}
\]

For the same initial event A and predictable mismatch restriction E, retain the **actual answered** losses

\[
 h_\beta(x,y,k)=
 \mathbf1_{\{k<\nu\}}\mathbf1_{E_k}(L_k-L_{k+1}),\qquad
 j_\beta=\sum_{x,y}\pi_R(x,y)\sum_k h_\beta(x,y,k).
 \tag{FT2}
\]

The beta marginal of the completed measure is exactly j_beta mu(d beta), its mass is M=integral j_beta dmu<=3, and sum_k h<=1_A xi. All these are OC9–13. In particular h includes the original answer followed by its original continuation; L_k v_k is not substituted into a terminal observable.

The auxiliary histories below are an algebraic expansion of correlations on an already fixed H_beta. They are not additional observations of the original currents, changes of its NS order, a new generating pair, or a new reference experiment. The auxiliary endpoint y in the finite proof is a covariance index, not a resampled original target label. Lower-case x,y are reused there only for the finite deterministic correlation identity.

The whole actual pool has a useful deterministic property. If F_beta is nonempty on the connected cubic lattice, every nontrivial connected component C of H_beta meets D_beta. Otherwise every vertex of C has positive residual degree and lies outside V(F_beta), so all its original incident edges survive and all its original neighbors also lie in C. Connectivity of the original lattice would force C to be the whole lattice and F_beta to be empty, a contradiction. The only residual components not covered by this argument are isolated vertices, which D_beta explicitly excludes. Thus every nonisolated source vertex has an actual path to D_beta. This is accessibility, not a uniform lower bound on the weight of reaching it.

## 2. A finite first-arrival identity without a Gaussian assumption

Fix any finite free zero-field ferromagnetic graph H with finite couplings J_e>=0, and a nonempty deterministic vertex set D. Write t_e=tanh J_e and use the **high-temperature parity** partition

\[
 {\cal Z}_H(B)=
 \sum_{\substack{\eta\in\{0,1\}^{E(H)}\\\partial\eta=B}}
       \prod_{e\in E(H)}t_e^{\eta_e},
 \qquad
 G_H(x,y)=\frac{{\cal Z}_H(\{x\}\triangle\{y\})}{{\cal Z}_H(\varnothing)}.
 \tag{FT3}
\]

This Z is not the integer-current partition including cosh factors. Zero-coupling odd branches have zero weight. Every vertex is retained after edge deletion.

For x outside D fix a deterministic incident-edge order and start a head at x. At the head query its first unread incident parity. An even answer leaves the head in place; an odd answer moves it across that edge. Each queried edge is removed from the unread graph. Stop when the head first enters D. Call a stopped history gamma, its queried set F_gamma, its answers eta_gamma, and its last head z_gamma in D. Histories may revisit vertices; edges are queried at most once.

For a parity configuration with boundary {x} triangle {y}, y in D, the unqueried boundary before arrival is {head} triangle {y}. If the head is outside D it is a source, so it has an unqueried odd incident edge. The exploration cannot get stuck there. The graph is finite, so it reaches D. The rule before arrival does not inspect y and is the same for every y in D.

The revealed odd boundary of each gamma is {x} triangle {z_gamma}. Any residual parity configuration with boundary {z_gamma} triangle {y} completes that prefix to an original configuration with boundary {x} triangle {y}; conversely every such original configuration has exactly one prefix. Thus the histories are disjoint cylinders and

\[
 \boxed{\quad
 G_H(x,y)=\sum_{\gamma:x\leadsto D}
       c_H(\gamma)\,G_{H\setminus F_\gamma}(z_\gamma,y),
 \qquad y\in D,\quad x\notin D,
 \quad}                                                       \tag{FT4}
\]
\[
 c_H(\gamma)=
 \left(\prod_{e\in F_\gamma}t_e^{\eta_\gamma(e)}\right)
 \frac{{\cal Z}_{H\setminus F_\gamma}(\varnothing)}
      {{\cal Z}_H(\varnothing)}\ge0.                          \tag{FT5}
\]

There is no missing terminal source normalizer: multiplication by the last G in FT4 restores precisely the residual sourced parity partition. The sum is finite on a finite graph. When H does not connect x to y, the identity remains an identity of unnormalized zero sums.

Define a target-independent first-arrival coefficient

\[
 a_H^D(x,z)=\sum_{\gamma:z_\gamma=z}c_H(\gamma)
 \quad(x\notin D,\ z\in D),\qquad
 a_H^D(x,z)=\mathbf1_{\{x=z\}}\quad(x\in D).
 \tag{FT6}
\]

Applying FT4 with y=z and retaining its histories ending at z, for which the last covariance is exactly one, proves

\[
 \boxed{0\le a_H^D(x,z)\le G_H(x,z).}                         \tag{FT7}
\]

For x in D the same bound follows from the unit diagonal. These coefficients have not been normalized as probabilities: their immediate row bound is sum_z a_H^D(x,z)<=sum_{z in D}G_H(x,z), not one. Most importantly FT4 contains G_(H minus F_gamma), not G_H. GKS permits the replacement only in the upper-bound direction.

## 3. Full-source transport to every active vertex

For the fixed graph H and nonnegative source w define

\[
 m_z=(G_Hw)_z,\qquad
 \alpha_z=\sum_xw_xa_H^D(x,z)
          =w_z+\sum_{x\notin D}w_xa_H^D(x,z),\quad z\in D,
 \qquad \alpha=0\text{ off }D.
 \tag{FT8}
\]

All source coefficients are retained. If w is the full Gaussian and D is nonempty, every alpha_z is strictly positive. FT7 and GKS applied to FT4 give the useful, correctly directed whole-pool bounds

\[
 \boxed{0< w_z\le\alpha_z\le m_z\le(G_{H,D,D}\alpha)_z
        \qquad(z\in D).}                                    \tag{FT9}
\]

For a general nonnegative finite source the first strict inequality is omitted. The exact excess vector d=G_(H,D,D) alpha-m_D is

\[
 \boxed{\quad
 d_y=\sum_{x\notin D}w_x\sum_{\gamma:x\leadsto D}c_H(\gamma)
       [G_H(z_\gamma,y)-G_{H\setminus F_\gamma}(z_\gamma,y)]
       \ge0,\qquad y\in D.
 \quad}                                                       \tag{FT10}
\]

The terms with x in D cancel exactly. A summand ending at y has zero bracket, because both diagonal covariances equal one. All off-diagonal continuation changes remain in FT10. In particular collecting all possible arrival vertices does not cancel their deletion errors.

For the actual H_beta,D_beta apply this construction record by record, and write

\[
 s_\beta=\sum_{z\in D_\beta}\alpha_z m_z,\qquad
 r_\beta=\sum_{z\in D_\beta}\alpha_z d_z\ge0.
 \tag{FT11}
\]

Every full-Gaussian record with nonempty D_beta has finite positive s_beta. The resulting **legal nonnegative odd block** M_alpha=sum_z alpha_z sigma_z obeys

\[
 \boxed{
 C_{H_\beta}(w,\alpha)=s_\beta,\qquad
 V_{H_\beta}(\alpha)=s_\beta+r_\beta,\qquad
 \langle(M_w-M_\alpha)\sigma_y\rangle_{H_\beta}=-d_y
 \quad(y\in D_\beta).
 }                                                            \tag{FT12}
\]

The residual in FT12 is not orthogonal to the observed spins unless d vanishes. Since alpha is positive at every full-Gaussian active vertex, r=0 is equivalent to d=0. This is the precise defect in treating this first-arrival flow as a covariance projection. The usual finite covariance inverse formula for the unconstrained linear predictor does not prove inverse positivity, does not make alpha its optimizer, and does not remove d.

## 4. The defect is an actual sum of Ising edge responses

There is an explicit finite formula for every bracket in FT10. For K and a restored edge e={u,v} of tangent t_e, the identity exp(J_e sigma_u sigma_v)=cosh(J_e)[1+t_e sigma_u sigma_v] gives

\[
 G_{K+e}(z,y)-G_K(z,y)
 =\frac{t_e}{1+t_eG_K(u,v)}
 \left[\langle\sigma_z\sigma_y\sigma_u\sigma_v\rangle_K
             -G_K(z,y)G_K(u,v)\right]\ge0.                    \tag{FT13}
\]

Repeated indices mean the actual reduced spin product. The last sign is ordinary GKS. This is a four-spin covariance of two even products, not the covariance of odd spins conditioned linearly on a separator.

List F_gamma in its actual auxiliary query order as e_1,...,e_N and let H_r=H minus {e_1,...,e_r}. Telescoping the one-edge identities yields

\[
 \boxed{\quad
 G_H(z,y)-G_{H\setminus F_\gamma}(z,y)
 =\sum_{r=1}^N
 \frac{t_{e_r}}{1+t_{e_r}G_{H_r}(u_r,v_r)}
 \operatorname{Cov}_{H_r}
       (\sigma_z\sigma_y,\sigma_{u_r}\sigma_{v_r}).
 \quad}                                                       \tag{FT14}
\]

Equations FT10 and FT14 give the exact nonnegative price on actual remaining graphs. They do not borrow a Gaussian domain Markov property. Even a history that hits D in one odd step deletes that arrival edge; off-diagonal covariances from its arrival vertex must still be evaluated after that deletion in FT4.

This is not a new counterexample catalogue. The already read boundary-prediction and Schur-pinning notes separately distinguish free deletion, nonlinear conditional prediction and Gaussian Schur comparators. The present calculation addresses the specific proposed first-arrival flow: the alleged same-graph factorization is replaced by FT4 and its exact nonnegative correction FT10. No assertion is made that every possible positive representation must fail.

## 5. The trial's original completed-measure cost, without a label-law substitution

Use the normalized whole-pool trial

\[
 \widehat a_\beta(z)=\frac{\sqrt V\,\alpha_z}{s_\beta},
 \qquad
 p_\beta(z)=\frac{\alpha_zm_z}{s_\beta},\quad
 \widehat a_\beta(z)=\frac{\sqrt V\,p_\beta(z)}{m_z}.
 \tag{FT15}
\]

The p_beta is a probability on the entire actual D_beta. Conditional on beta, this trial is the same for every retained target/mismatch label. Its representation under the correct completed conditional law is, explicitly,

\[
 p_\beta(z)=\frac1{j_\beta}
    \sum_{x,y}\pi_R(x,y)\sum_k h_\beta(x,y,k)
          \frac{\alpha_zm_z}{s_\beta},\qquad j_\beta>0.
 \tag{FT16}
\]

Here cancellation of j_beta is legitimate solely because the last factor is independent of the conditional label. This does not replace its actual h-weighted conditional law by the original target law. It does not remove j_beta from the outer expectation, and does not identify mismatch mass with first-arrival mass. The construction uses all available vertices but supplies no new reason that the original mismatch labels force a large value of its score.

The overlap, normalized energy and score are exact:

\[
 C_{H_\beta}(w,\widehat a_\beta)=\sqrt V,\qquad
 C_\beta=\frac{V(s_\beta+r_\beta)}{s_\beta^2},\qquad
 Y_\beta=\frac{s_\beta^2}{V(s_\beta+r_\beta)}
          \le q_\beta\le1.                                  \tag{FT17}
\]

The first inequality follows from the actual SP positive cone; alternatively its upper bound by V_H(w)/V is direct spin Cauchy–Schwarz. In particular r_beta is part of the energy, not a term that can be dropped in a lower bound on the score.

Set the trial and score to zero when j_beta=0 or D_beta is empty. In the actual infinite lattice j_beta>0 implies a nonempty finite queried set and a nonempty D_beta: otherwise every vertex of a finite queried-edge component would have all its incident lattice edges queried, which would force that component to be infinite. The full Gaussian then makes s_beta>0. All quantities on that branch are finite recordwise.

Thus, in the actual critical law,

\[
 \boxed{\begin{split}
 b_R
 &=\int j_\beta\frac{s_\beta^2}{V(s_\beta+r_\beta)}\,d\mu
   =\int d\mu\sum_{x,y,k}\pi_R(x,y)h_\beta(x,y,k)
            \frac{s_\beta^2}{V(s_\beta+r_\beta)},\\
 \overline C_R
 &=V\int_{\{j_\beta>0\}}
        j_\beta\frac{s_\beta+r_\beta}{s_\beta^2}\,d\mu.
 \end{split}}                                                \tag{FT18}
\]

The mean cost may be infinite. On exactly OC's original IP-H family, with its fixed 1<p<2, its initial moment constant B_p and t=tanh(beta_c), the already established bound still has its original direction,

\[
 b_R\le B_p(\delta_R/t^2)^{1-1/p}.                             \tag{FT19}
\]

Trying to pay r_beta with the original loss telescope fails at a concrete identification: the edges in FT14 are the auxiliary response history's edges inside H_beta, its kernels are H_beta minus its own prefix, and its weights are c_(H_beta)(gamma). They are neither the original queried F_beta edges nor the original prefix kernels or answered losses L_k-L_(k+1). No equality of these two path measures, compensators or terminal graphs was proved. Retaining j_beta in FT18 does not create one. Conversely, replacing the continued covariance in FT4 by G_H only proves the majorant FT9; it does not prove r_beta=0 or a cost bound.

The bounded attempt therefore fails to produce the requested finite uniform upper bound on FT18 or a positive b_R. The obstruction recorded here is the explicit transport/projection error FT10/FT14, not a statement that the original model admits a Gaussianizing branch. No further sufficient-condition menu is added.

## 6. Critical passage and evidence boundary

The finite identities FT3–14 require no H envelope or scale regularity. At a fixed actual terminal beta, fixed covariance indices and fixed finite auxiliary history, its partition ratio has the local expression

\[
 \frac{{\cal Z}_{H\setminus F}(\varnothing)}
      {{\cal Z}_{H}(\varnothing)}
 =\left\langle\prod_{e=\{u,v\}\in F}
             \cosh J_e\,e^{-J_e\sigma_u\sigma_v}\right\rangle_H.
 \tag{FT20}
\]

Consequently each c_H(gamma) has a genuine fixed-history free-box limit. To pass the full first-arrival sum for x outside D and y in D with G_H(x,y)>0, use the same fixed-source finite-record localization adopted in SP: a rooted odd exploration is contained in the finite sourced-current component and its queried neighbors. For a fixed deleted F_beta, the sourced and vacuum laws on H_beta are obtained by conditioning their corresponding original currents to be zero on that finite edge set, a positive event whenever the source connection is feasible. This preserves the adopted localization and finite-record convergence. Histories then partition the whole sourced mass; no unproved escaping history mass is dropped. Zero source correlations use the unnormalized zero identity.

For each fixed z in the finite D_beta, FT7 bounds the source summands by w_xG_H(x,z)<=w_x. At fixed real R, the full Gaussian is in l1. This passes FT8–10 with every original source coefficient retained. All finite covariance matrices, response vectors and finite record trial coefficients then have their fixed-R limits; bounded scores lie in [0,1]. The mean unbounded cost in FT18 is defined directly by its nonnegative integral, with no dominated-convergence assertion. No auxiliary exploration-length moment, uniform growing-record limit or newly chosen regular scale is used.

Fresh complete proof reading in this task comprised canonical OC (245 LF), canonical SP (278 LF, in two complete complementary ranges), OT (154 LF) and the old RG residual-positive-transport note. Fresh selected boundary-prediction reading covered LF1–85; its earlier truncated combined output is not counted as a full reading. The complete Schur-pinning, native-path-capacity and boundary-normalized-capture notes were read for route/novelty screening; their separate DSS, lattice, pinning or colored-FK theorems are not premises of FT3–20. SP's source ledger was read only through LF80 for navigation. No peer proof, new primary result, numerical model or mathematical checker was adopted.

Root requested the single whole-pool first-arrival attempt. Fixed_window derived the finite cylinder identity, the whole-response transport and bounds, the exact projection defect and the completed-law cost audit. Ordinary parity expansion, GKS and spin Hilbert-space algebra retain their established source ancestry through the canonical inputs; no literature-priority claim is made for a first-arrival expansion. These are author calculations and require complete nonauthor review before adoption.

Only this new p41 scratch manuscript and its companion ledger are written. All old freezes, canonical own files, other units, review files and remote state remain unchanged. The original positive capture, non-Gaussian limit and O1–O5 obligations remain unresolved.
