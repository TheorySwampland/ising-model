# First-hit prediction costs in the original two-parity kernel

2026-10-08 UTC. Ising 3.3.4, batch 15. Author: native15. **New finite combination and original-law limiting construction; non-author review pending.** Source checkpoint: 46affa8c776e616f28826c13a76d91343ebafb77. The full prescribed non-Gaussian conformal-limit problem remains open.

The previous NS construction leaves two genuine vacuum currents on a common edge-deleted graph under the original pair-pair source law. The present result explores its minus ports only until the first component reaches the plus ports. A covariance prediction energy is charged before each component is read. Its sum has an automatic factorial moment bound, with the original bridge probability on the right. No second-moment hypothesis for the union of all seeded components is required for this new, stopped cost.

This is a change of the quantity being estimated, with an exact original-law interface. It does not establish a positive mean for that quantity. The peer SMV theorem genuinely improves the old same-component bound; its optional-seed and full-cloud conclusions retain their own collision conditioning. We use its finite improvement separately and do not transport its conditioned critical mean to NS.

## 1. Laws and the finite first-hit exploration

Let \(H\) be a finite free zero-field ferromagnetic graph with finite couplings. Its covariance is \(G_H\), and \(P_H^{00}\) denotes two independent original sourceless integer currents. Components always mean the complete positive union support and include singletons. Fix disjoint, nonempty vertex sets \(A,B\), and put
\[
 h_H(A,B)=P_H^{00}\{\text{one component meets both }A\text{ and }B\}.
 \tag{FH1}
\]
No source conditioning occurs in this finite experiment.

Fix a deterministic order on \(A\). Begin with \(D_1=H\). At an active step take the first remaining seed \(t_i\in A\cap V(D_i)\), compute quantities from this graph and the past, and then reveal its complete current component \(C_i\), including both zero crossing counts. If \(C_i\cap B\ne\varnothing\), declare success and stop. Otherwise replace \(D_i\) by the induced vertex complement \(D_i\setminus C_i\) and continue. Covered seeds are skipped. If no seed remains, stop without success.

Every deleted component on a continuing history avoids \(B\); hence the whole target set \(B\) remains in every graph where a further charge is evaluated. Exact complete-current factorization leaves fresh independent vacuum currents on the current \(D_i\). There are at most \(|A|\) active steps. The success event is exactly FH1, not an event about a separately resampled family of components.

Immediately before an active revelation define
\[
 \begin{split}
 p_i&=P_{D_i}^{00}(t_i\leftrightarrow B),\\
 q_i&=G_{D_i}(t_i,B)\,
           G_{D_i}(B,B)^{-1}\,G_{D_i}(B,t_i).
 \end{split}
 \tag{FH2}
\]
Finite energy makes the finite spin Gram matrix strictly positive definite. The second expression is the squared norm of the optimal linear prediction of \(\sigma_{t_i}\) from the spins in \(B\). The credited finite HP identity, including its nonnegative partition-ratio variance remainder, gives
\[
 0\le q_i
 \le E_{D_i}\!\left|E_{D_i}(\sigma_{t_i}\mid\sigma_B)\right|^2
 \le p_i\le1.
 \tag{FH3}
\]
All three probabilities or expectations in FH3 concern the same actual remaining graph. No full-graph covariance is substituted for a deleted-domain one.

Let the sums below run over active steps actually reached before termination, including the successful step if there is one:
\[
 C_H(A,B)=\sum_i q_i,\qquad
 A_H(A,B)=\sum_i p_i,\qquad
 L_H(A,B)=E_H^{00}C_H(A,B).
 \tag{FH4}
\]
The letter \(A_H\) in FH4 denotes a scalar hazard compensator, not the seed set \(A\). It is introduced for the proof only; the new covariance cost \(C_H\) uses \(q_i\), which is computable from finite residual spin covariances before reading that step.

The initial conditional mean \(L_H\) is a deterministic function of \(H,A,B\). The realized cost \(C_H\) is generally not bounded by one and is not a function of the initial NS stopping record alone. In particular it must not be inserted as a recordwise NS20 certificate. Its expectation and moments are the valid statements below.

## 2. A one-success factorial moment lemma

Consider any finite sequential experiment stopped at its first success, with conditional success probability \(p_i\) at each reached trial. The future may depend on the entire observed failure record. Write \(h\) for the eventual success probability and \(A_*=\sum_i p_i\) for its stopped compensator. Then
\[
 E A_*=h,\qquad
 E A_*^k\le k!\,h\quad(k=1,2,\ldots).
 \tag{FH5}
\]
The first identity is the compensator identity for the sum of disjoint first-success indicators. Here is a proof of every higher moment which retains arbitrary failure histories.

Induct on the maximum number of remaining trials, simultaneously for all positive integers \(k\). At a present trial put \(p=p_1\). Conditional on its failure, let \(z\in[0,1]\) be the mean of the future eventual-success probabilities. The induction hypothesis on each complete failure record gives
\[
 \frac{E A_*^k}{k!}
 \le \frac{p^k}{k!}
       +(1-p)z\sum_{\ell=0}^{k-1}\frac{p^\ell}{\ell!}.
 \tag{FH6}
\]
The desired upper bound is \(p+(1-p)z=h\). Both sides in this comparison are affine in \(z\). At \(z=0\), use \(p^k/k!\le p\). At \(z=1\), the left side equals
\[
 1-\sum_{\ell=2}^{k}\frac{\ell-1}{\ell!}p^\ell\le1.
 \tag{FH7}
\]
The sum is empty when \(k=1\). These two endpoint comparisons prove FH6 is at most \(h\). Zero or unit probabilities and deterministic failures need no separate division.

If \(0\le c_i\le p_i\) is any predictable charge, then \(\sum_i c_i\le A_*\) on each realized history. Consequently the entire factorial bound also holds for that charge. Applying this fact to FH3 proves
\[
 \boxed{\quad
 0\le L_H(A,B)\le h_H(A,B),\qquad
 E_H^{00}C_H(A,B)^k\le k!\,h_H(A,B)
 \quad(k\ge1).
 \quad}
 \tag{FH8}
\]
For \(0\le s<1\), monotone summation of the nonnegative power series gives the stronger probability-scaled exponential statement
\[
 E_H^{00}(e^{sC_H}-1)
       \le h_H(A,B)\frac{s}{1-s}.
 \tag{FH9}
\]
This is an upper-tail and uniform-integrability theorem for this first-hit cost. It is not a proof of a positive first moment.

For a singleton target \(B=\{b\}\), ordinary singleton switching gives \(p_i=G_{D_i}(t_i,b)^2=q_i\). Thus
\[
 \boxed{\quad L_H(A,\{b\})=P_H^{00}(A\leftrightarrow b).\quad}
 \tag{FH10}
\]
In this case the covariance cost is an exact, non-overcounting compensator of the multiseed hit. This is also a particular stopping of the credited complete-component compensator mechanism in VC; no priority claim is made for elementary compensation.

For general \(B\), the exact missing term is
\[
 h_H(A,B)-L_H(A,B)
   =E_H^{00}\sum_i(p_i-q_i)\ge0.
 \tag{FH11}
\]
Each summand splits into the nonlinear-versus-linear spin prediction gap and HP's nonnegative current-versus-prediction remainder. The sum is only over reached trials. FH11 does not discard either gap.

## 3. A coefficient-one bubble budget and captured mass

Let \(g\ge0\) be supported on \(B\). At an active step define
\[
 \begin{split}
 m_i&=\sum_{z\in B}g_zG_{D_i}(t_i,z)^2,\\
 \Lambda_i&=\|\operatorname{diag}(\sqrt g)\,
                  G_{D_i}(B,B)\operatorname{diag}(\sqrt g)\|_{\rm op}.
 \end{split}
 \tag{FH12}
\]
The following finite Gram refinement improves the use of the bare bound \(m_i\le\Lambda_i\):
\[
 \boxed{\quad m_i\le\Lambda_i q_i\le\Lambda_i p_i.\quad}
 \tag{FH13}
\]
To verify it, place the spins in their real \(L^2\) space and let \(v\) be the orthogonal projection of \(\sigma_{t_i}\) on their span over \(B\). For \(z\in B\), \(\langle v,\sigma_z\rangle=G_{D_i}(t_i,z)\). The positive operator \(\sum_zg_z\,\sigma_z\otimes\sigma_z\) has norm \(\Lambda_i\), so its quadratic form at \(v\) is at most \(\Lambda_i\|v\|^2=\Lambda_iq_i\). This also covers zero observer coefficients; if \(\Lambda_i=0\), then \(g=0\) and \(m_i=0\).

Suppose a deterministic \(\Lambda_*\) bounds all the reached norms. Put
\[
 B_*=\sum_i m_i,\qquad
 Y_*=\begin{cases}
       \sum_{z\in C_{\rm first}\cap B}g_z,&\text{on success},\\
       0,&\text{otherwise}.
      \end{cases}
 \tag{FH14}
\]
Every failed component has zero \(g\)-mass. Singleton switching and the exact remaining vacuum law therefore give \(E Y_*=E B_*\). Moreover FH13 gives the pointwise bound \(B_*\le\Lambda_* C_H\), and hence
\[
 E B_*=E Y_*\le\Lambda_*h_H(A,B),\qquad
 E B_*^k\le k!\Lambda_*^k h_H(A,B).
 \tag{FH15}
\]
This charges the first bridging component's mass on the opposite port set. It is not the mass of the entire original sourced component.

The credited HP/CK three-vertex bound on each \(D_i\) gives
\[
 E[g(C_i)^2\mid\hbox{past}]\le2\Lambda_i m_i.
\]
At most one reached component has nonzero \(g\)-mass. Summing this conditional estimate and then using FH15 proves
\[
 E Y_*^2\le2\Lambda_* E B_*
                  \le2\Lambda_*^2h_H(A,B).
 \tag{FH16}
\]
Thus the first bridging component's captured mass has a genuine second-moment upper budget with the hit probability factored out. There is still no matching lower mean or positive captured fraction of \(B\).

## 4. The original NS law and the full Gaussian source

The adopted [NS1--NS23](native-two-parity-stopping-batch14.md) samples two original ordered source pairs with denominator \(V_w^2\), synchronously reads both parities, and then samples independent queried double-even padding. Write its complete first record as \((\alpha,\xi)\). Conditional on that record the remaining graph is \(H=\mathcal G\setminus F\), with ALL queried edges deleted, and the two remaining colored currents are genuine independent vacuums.

If the queried support already connects the physical marks, set \(\mathcal C=1\). Otherwise take the two finite marked port sets \(T_-,T_+\), in their physical pair order, and use
\[
 \mathcal C=C_H(T_-,T_+)
 \tag{FH17}
\]
from Sections 1--2 under that same remaining kernel. The order on \(T_-\) is fixed by the ambient vertex order. Neither the port choice nor the order uses future vacuum edges. The first-hit continuation does read complete components, but only after the exact NS remainder has been obtained.

Let \(E_4\) be the original event that the four physical occurrences are joined. Its conditional probability is NS's \(h(\alpha,\xi)\), including the already-joined branch, and its original probability is \(\delta_w\). Conditioning FH8 on the first record and averaging proves
\[
 \boxed{\qquad
 E_{Q_w}\mathcal C^k\le k!\,\delta_w
       \quad(k=1,2,\ldots),\qquad
 E_{Q_w}(e^{s\mathcal C}-1)
       \le\delta_w\frac{s}{1-s},\quad0\le s<1.
 \qquad}
 \tag{FH18}
\]
The notation \(Q_w\) includes the queried padding and remaining current sampling, which reconstruct the original law. There is no division by \(\delta_w\) in its definition. In particular, for \(u>0\),
\[
 Q_w(\mathcal C\ge u)
       \le\min\!\left(1,\frac{\delta_w}{e^{u/2}-1}\right).
 \tag{FH19}
\]
The variable \(\mathcal C\) can exceed one on a failed history. What is bounded by the conditional hit probability is its conditional MEAN. Maximizing two realized continuation costs after inspecting the remainder would not preserve FH18 with its stated constant. A maximum of their separately computed conditional means, or a choice between orientations made from the initial record, is legitimate.

### Fixed-source and fixed-\(R\) passage

First fix a finite physical tuple and a finite source support. Use the already adopted NS/NP fixed-source localization: the complete marked positive-current components, together with the individual parity categories required by NS, are finite almost surely and converge in total variation along true free outer boxes. Every component reached by this continuation contains a minus port and is contained in the original marked support component after the queried edges are restored. The complete original marked records consequently determine the entire finite continuation, its first-hit decision, and every induced deletion made before it.

On a fixed such record, the initial edge deletion and all subsequent vertex deletions are fixed finite sets. The actual residual spin covariances converge along outer boxes. The target \(T_+\) remains fixed and finite; finite energy makes its limiting Gram matrix positive definite. Thus every \(q_i\), and their finite sum, converges on this record. No covariance bound uniform in the diameter or size of a random core is needed for this pointwise assertion.

The new cost is unbounded over the countable record space, so total variation alone would not pass its moments. FH18 supplies the missing uniform integrability: to pass the \(k\)-th moment use the uniform \(2k\)-th bound \((2k)!\). Finite-record truncation, Cauchy--Schwarz on the complement, and total variation then pass each moment. The original \(\delta_w\) converges through ordinary local spin moments. Alternatively the nonnegative exponential bound passes by countable-atom Fatou after pointwise convergence; no exponential UI is assumed.

Now fix one real \(R\ge1\) and keep exactly
\[
 w_R(x)=e^{-|x|_2^2/(2R^2)},\quad
 V_R=E X_{w_R}^2,\quad
 \delta_R=-\kappa_4(X_{w_R})/(2V_R^2).
 \tag{FH20}
\]
Remove a finite source cutoff only after the outer passage. NS22 gives total-variation distance \(1-(V_{w_R^{(L)}}/V_R)^2\) for the original endpoint-and-current experiments. The continuation and its residual covariances do not depend on the source coefficients once the marked tuple and current records are fixed. The same moment bounds therefore pass the full Gaussian mixture. Repeated labels, empty initial queries and the four-coincident singleton branch retain their original mass. Only after these fixed-\(R\) limits may \(R\) vary or be restricted to the already selected SQ list.

Consequently FH18--FH19 hold for the actual complete Gaussian source at each fixed real \(R\). In particular, along any such sequence with \(\delta_R\to0\),
\[
 \|\mathcal C_R\|_k\le(k!\delta_R)^{1/k}\longrightarrow0
       \quad\hbox{for every fixed integer }k\ge1.
 \tag{FH21}
\]
This is a new original-current necessary degeneration under a vanishing Binder amplitude, not a converse or a proof that the degeneration is impossible.

### Gaussian weighted capture on the unjoined branch

In FH12--FH16 take \(g_z=w_R(z){\bf1}_{T_+}(z)\). Set the weighted cost and captured mass to zero on the already-joined branch, since no vacuum bridge is requested there. A deterministic spectral bound is
\[
 \Lambda_i\le L_R:=
      \sup_x\sum_z w_R(z)G(x-z)<\infty.
 \tag{FH22}
\]
Weighted Schur and entrywise GKS prove this on each actual residual graph. The fully read peer SX13 supplies \(L_R\le C\chi_R\) for the full Gaussian profile; together with the retained Gaussian normalization \(\lambda_R\asymp\chi_R\), it is \(O(\lambda_R)\). For completeness, the comparison with \(\lambda_R=F_{w_R}(0)\) needs no scale exponent: the Gaussian is bounded below on the radius-\(R\) box, while its dyadic annular decay beats the iterated factor-512 susceptibility doubling used in SX10. Thus \(c\chi_R\le\lambda_R\le C\chi_R\). Only this global original-state potential is imported from SX, not its collision-conditioned mass mean.

Let \(\mathcal B_R,\mathcal Y_R\) denote the resulting original-law versions of \(B_*,Y_*\), with the stated zero convention. Averaging FH15--FH16 gives
\[
 \begin{split}
 E\mathcal B_R=E\mathcal Y_R&\le L_R\delta_R,\\
 E\mathcal B_R^k&\le k!L_R^k\delta_R,\\
 E\mathcal Y_R^2&\le2L_R^2\delta_R.
 \end{split}
 \tag{FH23}
\]
At fixed \(R\), \(\mathcal Y_R\le W_R=\sum_xw_R(x)\). Its moments and the conditional second-moment proof pass by bounded complete-record convergence. The unbounded cost \(\mathcal B_R\le L_R\mathcal C_R\) passes by the preceding factorial bounds. Dividing the nonnegative moment bounds by the original positive \(\delta_R\) AFTER their proof gives
\[
 E[\mathcal B_R^k\mid E_4]\le k!L_R^k,\qquad
 E[\mathcal Y_R^2\mid E_4]\le2L_R^2.
 \tag{FH24}
\]
The conditional \(\mathcal B_R\) mean is not asserted equal to that of \(\mathcal Y_R\): compensation is used under the unconditioned experiment, and \(\mathcal B_R\) can be positive on failure. These upper budgets concern only the stopped cross-core cost and opposite-core capture, not the full collision component, total-odd cloud, or one native individual-current component.

## 5. A separate static improvement credited to SMV

The peer [SMV7](https://github.com/TheorySwampland/ising-model/blob/46affa8c776e616f28826c13a76d91343ebafb77/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/seed-mean-variance-and-cloud-covariance.md) uses first discovery to replace the old same-component union sum by the actual mean. It applies to any fixed \(H,A,B,g\), independently of the original source law. Keep \(g\ge0\) supported on \(B\), and set
\[
 \begin{split}
 M&=\sum_{z\in B}g_z{\bf1}_{\{z\leftrightarrow A\}},\quad \mu=EM,\\
 Q&=\sum_{z\in B}g_zG_H(z,A)G_H(A,A)^{-1}G_H(A,z),\\
 S&=\sum_{a\in A,z\in B}g_zG_H(a,z)^2,\quad
 W_B=\sum_{z\in B}g_z,\quad
 \Lambda=\|\sqrt g\,G_H(B,B)\sqrt g\|.
 \end{split}
 \tag{FH25}
\]
HP gives \(Q\le\mu\le\min(S,W_B)\). SMV's complete-component exploration, credited rather than claimed as new, proves that the same-component part of \(EM^2\) is at most \(2\Lambda\mu\). The old correct different-component argument remains: after revealing a complete observer-root component, the mean residual seeded mass is at most \(S\) by singleton GKS, and also at most \(W_B\) deterministically. Thus
\[
 EM^2\le\mu\{\min(S,W_B)+2\Lambda\},\qquad
 \boxed{\quad h_H(A,B)\ge
       \frac{Q}{\min(S,W_B)+2\Lambda}.\quad}
 \tag{FH26}
\]
The right side is zero for a zero observer. It is a genuine improvement of NS15. In particular, with \(S>0\),
\[
 \frac{Q}{S+2\Lambda}
 -\frac{Q^2}{S(Q+2\Lambda)}
 =\frac{2\Lambda Q(S-Q)}
         {S(S+2\Lambda)(Q+2\Lambda)}\ge0.
 \tag{FH27}
\]
The new denominator can be smaller still because of \(W_B\). Neither the unknown multihit deletion theorem nor the unproved sign of SMV's different-component covariance is used.

Also directly from HP, without any observer sum,
\[
 h_H(A,B)\ge
 \max\!\left\{
 \max_{z\in B}G_H(z,A)G_H(A,A)^{-1}G_H(A,z),
 \max_{a\in A}G_H(a,B)G_H(B,B)^{-1}G_H(B,a)
 \right\}.
 \tag{FH28}
\]
These reverse-orientation projection bounds and FH26 can be combined with \(L_H(A,B)\), \(L_H(B,A)\), and NS13 by taking their deterministic maximum. Each is at most the same \(h_H(A,B)\). No general ordering between this finite collection is claimed.

## 6. Exact finite examples and failure boundaries

For a star with hub \(b\), \(n\) leaves \(A\), and uniform \(t=\tanh J\in(0,1)\), the double-vacuum occupied edges are independent with probability \(p=t^2\), because every sourceless parity on a tree is empty. Therefore
\[
 h_H(A,\{b\})=1-(1-p)^n,\qquad
 C_H=p\,\min(T,n),
 \tag{FH29}
\]
where \(T\) is the first open edge's geometric index; on no open edge use \(n\). Exact compensation gives \(EC_H=h_H\). For large \(n\), a no-hit cost \(np\) may exceed one even though the hit event did not occur.

The reverse static projection and old NS15 expression on the same graph are
\[
 q_b(A)=\frac{np}{1+(n-1)p},\qquad
 S=np,\quad\Lambda=1,\qquad
 \mathrm{NS15}=\frac{q_b(A)^2}{np(q_b(A)+2)}.
 \tag{FH30}
\]
At fixed \(p\), the old expression tends to zero like \(1/n\), whereas the actual hit, the reverse projection, and the first-hit mean tend to one. This is a strict finite illustration of avoidable seed overcount. The example has a growing hub degree and gives no counterexample or positive-average estimate for the critical cubic graph.

It is an actual possible NS residual record, not a freely assigned covariance matrix: add a path through the \(n\) leaves to the original star, choose physical tuple \((a_1,a_n,b,b)\), and order its path-edge queries before the unused spokes. The positive-probability queried record with color 1 odd on the entire path and color 2 zero there balances both boundaries and stops. Its residual graph is exactly the star; the two cores are the path's leaves and the retained repeated hub. This is a finite original pair-pair record without collision conditioning. Its probability is not claimed bounded below uniformly in \(n\).

Deletion remains a real obstacle to obtaining a lower average. For example, take the finite three-edge star with center 1, leaves 0,2,3, physical tuple \((0,3,2,2)\), and edge query order \(01,12,13\). A color-1 odd record on \(01,13\), color 2 zero on all queried edges, and queried double-zero padding closed on \(12\) has positive probability at every fixed finite positive coupling. Both original source boundaries balance; NS has queried all edges. Its cores are \(\{0,1,3\}\) and \(\{2\}\), while the residual graph has no edges. Its bridge probability and every first-hit charge are zero although the original full-graph \(G(1,2)\) is positive. This star embeds as a finite nearest-neighbor subgraph of the cubic lattice. It does not assert the same event disconnects the full infinite critical lattice, nor contradict a possible positive original average.

The proof gives no implication from a geometric separation of the physical endpoint pairs to a positive residual projection. It also gives no lower bound for the first-hit captured opposite-core mass in FH23. Those are concrete remaining original-law inputs.

## 7. Scope, sources and continuation

The new results here are the use of a first-hit prediction charge inside NS's original kernel, its all-order probability-scaled bounds, the coefficient-one spectral control of the stopped bubble cost and its captured-mass second moment, and their complete-Gaussian passage. The elementary general hazard lemma, current component factorization and Hilbert-space projection are explicitly reconstructed; no claim of historical priority is made for those mechanisms. FH26--FH27 are a new NS combination of peer SMV's finite same-component improvement with the previously retained different-component argument.

Fresh actual reading at the fixed source checkpoint covered the complete canonical HM vacuum-multihit-deletion manuscript (159 LF) and complete review (186 LF), the complete SMV manuscript (320 LF) and complete review (148 LF), and the complete SX manuscript (295 LF) and complete review (250 LF). Their exact immutable identities and local canonical bytes are in the native15 source ledger. HM's general deletion question, its weighted covariance criterion and SMV's two full-cloud budgets remain open. No new primary-paper-level reproof of their entire historical chains or repetition of HM's finite calibration is claimed.

Own NS (266 LF), the batch-14 CO/VC intake (176 LF), the full problem and repository rules were read completely. HP's exact cached canonical was freshly rehashed against the fixed tree and read through line 245, including its finite signed-field argument, complete HP12 remainder and stated nonnegative linear-target consequences. The relevant original-source and infinite-record inputs are inherited through the separately reviewed NS proof at the exact frozen version. The source ledger separates these bounded ancestor reads from full newly read manuscripts. Other units and all prior frozen files remain unchanged.

This does settle an upper-moment issue for the NEW stopped cost. It does not settle the older full-cloud second-moment problem by a change of notation. A lower bound \(E_{Q_{w_R}}\mathcal C_R\ge c>0\), or a suitable positive lower mean for its first-hit weighted capture with the required original-law normalization, would give a nonvanishing Binder amplitude through FH18 or FH23. No such lower input is proved here. Fixed pure-power normalization, a unique full scaling limit and full Möbius covariance remain beyond these results.
