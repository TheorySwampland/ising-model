# Critical Gaussian obstruction to the exact-component fractional probability fee

Ising 3.3.9; 2026-10-13 UTC. Sole mathematical author: **/root/source_split_review**. Candidate **CFO-author-v1**. This is a new, independently formed successor to the frozen CPE manuscript. At formation no reviewer is designated, no complete CFO review exists, and no root adoption is claimed.

The particular sufficient fee proposed in CPE cannot be bounded uniformly on the original critical three-dimensional Gaussian finite-box approximants, for any fixed positive fractional exponent. The proof uses the actual complete sourced-plus-vacuum component probabilities, the original observation rates and infinite-volume Gaussian normalization, one initial Gram inner product and its entire original normalizer. It does not bound the actual positive-time quantity from below and does not disprove the original actual first-mass or signed estimate.

The new mechanism concerns individual component atoms. A uniform conditional probability of making a non-source vertex a hole gives exponential decay of each sufficiently large exact component probability. A classical critical finite-size criterion supplies a definite source weight reaching every spatial scale. Its use is credited explicitly; no critical exponent, positive amplitude or continuum hypothesis is assumed.

## 1. Original finite critical Gaussian experiment

Let \(V_L=[-L,L]^3\cap\mathbb Z^3\), with integer \(L\ge1\), free boundary, zero field, and the original nearest-neighbor critical coupling \(J=\beta_c\in(0,\infty)\). An undirected edge has interaction \(J\sigma_i\sigma_j\). Write \(G^L_{ij}\) for its covariance, and \(G_\infty(i,j)\) for the translation-invariant infinite free critical covariance.

For every real \(R>0\), retain exactly
\[
 w_R(x)=e^{-|x|_2^2/(2R^2)},\qquad
 \lambda_R=\sum_{x\in\mathbb Z^3}w_R(x)G_\infty(0,x),\qquad
 q_x=w_R(x)/\lambda_R\quad(x\in V_L),\qquad
 F_k=\sum_{x\in V_L}G^L_{kx}w_R(x).
 \tag{CFO1}
\]
There is no finite-box replacement of \(\lambda_R\). All sources and all observation rates in this finite experiment are strictly positive.

Use integer currents on all edges of \(V_L\), with weight \(\prod_eJ^{n_e}/n_e!\). Let \(P_L^{xk,\varnothing}\) be the product of one current with parity sources \(\{x\}\triangle\{k\}\) and an independent vacuum current. The full positive-support union component at the physical root \(k\) is denoted \(C_k\), even when \(x=k\). The exact original root law is
\[
 Q_k(C)=\sum_{x\in V_L}\frac{w_R(x)G^L_{xk}}{F_k}
            P_L^{xk,\varnothing}(C_k=C).
 \tag{CFO2}
\]
The weights sum to one. If \(x\ne k\), every admissible sourced current connects \(x\) to \(k\): every support component has an even number of odd-degree vertices. When \(x=k\), only parity cancels; the physical root and the double-vacuum singleton event remain.

Formula CFO2 is the old RP component law. Indeed splitting both currents at a complete component \(C\) gives the unnormalized factor \(W_{xk}(C)[Z_{V_L\setminus C}(0)/Z_{V_L}(0)]^2\), of total mass \(G^L_{xk}\). Mixing cancels precisely this \(G^L_{xk}\) and recovers CPE2. This is not an FK law or a parity-only surrogate.

Let \(D_q=\operatorname{diag}(q)\), \(s_i=\sqrt{q_i}\sigma_i\), and extend deleted-domain covariances by zero on deleted coordinates. Define
\[
 A=\sqrt{D_q}\,G^L\sqrt{D_q},\quad
 B_C=A-\widetilde{\operatorname{Cov}}_{V_L\setminus C,0}(s),\quad
 f_k=\sqrt{q_k}F_k,\quad
 g_k(C,D)=\langle B_C,B_D\rangle_{\rm HS}.
 \tag{CFO3}
\]
By zero-field domain comparison, \(0\le B_C\le A\) entrywise. No positive-semidefinite claim for \(B_C\) is needed. Every supported component contains \(k\); hence \(B_C(k,k)=q_k\) and \(g_k(C,D)\ge q_k^2>0\). Keep the full ordered, repeated-label normalizer and law
\[
 T_0=4\sum_{k\in V_L}f_k^2\|E_{Q_k}B_C\|_{\rm HS}^2>0,\qquad
 \Pi_0(k,C,D)=\frac{4f_k^2}{T_0}Q_k(C)Q_k(D)g_k(C,D).
 \tag{CFO4}
\]
There is one \(g\), no \(g^2\); expectations stay inside the square in \(T_0\).

For supported records set
\[
 M_C=\sum_{i\in C}q_i,\quad W=M_C+M_D,\quad
 H=-\log[Q_k(C)Q_k(D)],\qquad
 \mathfrak R_\delta(W)=E_{\Pi_0}[W e^{\delta H}].
 \tag{CFO5}
\]
This is exactly CPE20 with \(\Phi=W\). For every fixed finite box it is finite, since there are finitely many supported component sets and each supported probability is positive.

## 2. Claim with constants and all-real scales

Put
\[
 \epsilon_J=e^{-54J}\min\{1,J\}^{25},\qquad
 a_J=\epsilon_J^2/27,\qquad
 b=e^{-3/2}/6,\qquad C_G=(1+\sqrt{2\pi})^3.
 \tag{CFO6}
\]
Each of these is a fixed positive constant except that \(C_G>0\) is universal. No numerical value of \(\beta_c\) is needed.

**Theorem.** For every fixed \(\delta>0\), every real \(R\ge2\), and every integer \(L\ge\lceil R^2\rceil\), the original experiment CFO1–5 satisfies
\[
 \boxed{\displaystyle
 \mathfrak R_\delta(W)\ \ge\
 \frac{2b^2}{C_G^6R^{18}}\,
     \exp\{2a_J\delta(\lfloor R\rfloor-1)\}.}
 \tag{CFO7}
\]
The same inequality holds already when \(L\ge\lfloor R\rfloor\). In particular the infimum over all \(L\ge\lceil R^2\rceil\) tends to infinity as real \(R\to\infty\). This covers every CPE exponent \(0<\delta\le1/4\).

The following sections prove every finite claim used here. The only critical lower input is the explicitly identified classical finite-size theorem in §4.

## 3. A conditional-hole estimate for the two original integer currents

This section works at any fixed \(J>0\) in the same cubic free box. It does not require criticality.

For \(v\in V_L\), let \(N_v=V_L\cap(v+[-1,1]^3)\), and let \(E_v\) be all edges with both endpoints in \(N_v\). Each side of this rectangular grid has either two or three vertices. Thus
\[
 |N_v|\le27,\qquad |E_v|\le54,\qquad
 N_v\setminus\{v\}\text{ is connected}.
 \tag{CFO8}
\]
For the last assertion, take a simple path between two vertices other than \(v\) in the rectangular grid. If it visits \(v\), let its two adjacent vertices be \(v+s e_i\) and \(v+t e_j\). If \(i\ne j\), replace this passage by the two edges through \(v+s e_i+t e_j\). If \(i=j\), simplicity gives \(s=-t\); choose another coordinate with one available step \(u\), and replace the passage by
\[
 v+s e_i,\ v+s e_i+u,\ v+u,\ v+t e_i+u,\ v+t e_i.
\]
All these vertices lie in the rectangular grid and avoid \(v\). Deleting loops gives a path without \(v\). This includes centers at a face, an edge or a corner of the full box. The edge maximum in CFO8 is \(3\cdot2\cdot3\cdot3=54\).

Consider one current with fixed sources and a center \(v\) which is not one of its physical endpoint marks. Condition on every count on \(E(V_L)\setminus E_v\), at an outside configuration of positive probability. The remaining internal demand \(A_v\) is the symmetric difference of the original source set with the parity supplied by those outside counts, restricted to \(N_v\). Feasibility implies that \(A_v\) has even cardinality. Every edge incident to \(v\) is in \(E_v\), so \(v\notin A_v\).

Choose a spanning tree of \(N_v\setminus\{v\}\). Every even demand on this tree is realized by a 0/1 current: after rooting the tree, select the edge above a subtree precisely when that subtree contains an odd number of demanded vertices. The parity at each non-root vertex then agrees with its demand, and the root parity follows from even total demand. There are at most \(26-1=25\) tree edges. Set all other internal counts, including every count incident to \(v\), to zero. This is an admissible internal realization of weight at least \(\min\{1,J\}^{25}\).

The full conditional internal partition sum is at most the unconstrained factorial-current sum
\[
 \sum_{n:E_v\to\mathbb N}\prod_{e\in E_v}\frac{J^{n_e}}{n_e!}
 =e^{J|E_v|}\le e^{54J}.
\]
Consequently, uniformly over every feasible exterior,
\[
 P\big(n_e=0\text{ for all }e\ni v\mid n|_{E(V_L)\setminus E_v}\big)
 \ge \epsilon_J.
 \tag{CFO9}
\]
This is a conditional estimate for actual unbounded integer counts, not a claim of independent support edges.

Now fix the physical pair \(x,k\) and use \(P_L^{xk,\varnothing}\). If \(v\notin\{x,k\}\), conditioning on the two respective exterior currents preserves their conditional independence. Applying CFO9 to each gives
\[
 P_L^{xk,\varnothing}
   (v\text{ is isolated in the union}\mid\text{both exterior currents})
 \ge\epsilon_J^2.
 \tag{CFO10}
\]
The endpoint exclusion remains even if the parity pair is empty.

Fix a proposed vertex set \(C\) of size at least two. Partition \(C\setminus\{x,k\}\) into the 27 coordinate residue classes modulo 3 and select a largest class \(I\). Then
\[
 |I|\ge(|C|-2)/27,\qquad
 N_v\cap N_{v'}=\varnothing\quad(v\ne v'\text{ in }I).
 \tag{CFO11}
\]
Let \(A_v^\star\) be the event that the union has at least one positive incident edge at \(v\). This event depends only on the two currents on \(E_v\). For distinct selected centers all other such events are measurable outside \(E_v\). Integrating CFO10 against their joint indicator and iterating gives
\[
 P_L^{xk,\varnothing}\Big(\bigcap_{v\in I}A_v^\star\Big)
 \le (1-\epsilon_J^2)^{|I|}.
\]
No unconditional independence between blocks and no current-support FKG is being asserted.

The event \(C_k=C\), when \(|C|\ge2\), forces every vertex in \(C\), and in particular every selected center, to be non-isolated. Thus
\[
 P_L^{xk,\varnothing}(C_k=C)
 \le(1-\epsilon_J^2)^{(|C|-2)/27}
 \le e^{-a_J(|C|-2)}.
 \tag{CFO12}
\]
If the root or another physical source is missing from \(C\), its probability is zero. If \(|C|=1\), the last upper bound exceeds one and remains valid; this deals with the physical repeated-source singleton without deleting it.

The estimate is uniform in \(x,k\). Averaging it with exactly the weights in CFO2 yields
\[
 \boxed{Q_k(C)\le e^{-a_J(|C|-2)}.}
 \tag{CFO13}
\]
The mixing centers were allowed to depend on the fixed endpoint during the conditional proof. Only the resulting uniform scalar bound is averaged. CFO13 concerns each atom \(C\); it gives no bound on the probability that the root component has size \(n\), which sums many different atoms.

## 4. Critical shell source mass: the classical lower input

We use Duminil-Copin and Tassion, *A new proof of the sharpness of the phase transition for Bernoulli percolation and the Ising model*, arXiv:1502.03050v3 (21 January 2018), §2.1, (2.1), and §2.2 item 4 immediately before Proposition 2.2. Their finite-size criterion at criticality states
\[
 \varphi_{\beta_c}(S)
 :=\sum_{x\in S,y\notin S}\tanh(\beta_c J_{xy})
       \langle\sigma_0\sigma_x\rangle_{S,\beta_c,0}\ge1
 \quad(0\in S,\ S\text{ finite}).
 \tag{CFO14}
\]
The covariance inside the criterion is the finite free one. This established input, and its authorship, are retained; no new proof of sharpness is claimed. For our nearest-neighbor convention the edge interaction is \(J\); the subsequent estimate only uses that each hyperbolic tangent is at most one.

Set \(S=V_r\), with integer \(r\ge1\), and let \(\partial V_r=\{x:|x|_\infty=r\}\). An edge leaving \(V_r\) must start there, and each vertex has at most six neighbors. CFO14 therefore implies
\[
 \sum_{x\in\partial V_r}G^{r}_{0x}\ge1/6.
 \tag{CFO15}
\]
For \(L\ge r\), finite-domain monotonicity gives \(G^L_{0x}\ge G^r_{0x}\). For real \(R\ge2\) set \(r=\lfloor R\rfloor\). On this shell \(|x|_2^2\le3R^2\), so
\[
 A_{R,L}:=\sum_{x\in\partial V_r}w_R(x)G^L_{0x}
 \ge e^{-3/2}/6=b.
 \tag{CFO16}
\]
This is valid for every such \(R,L\); there is no subsequence or exchange between a spatial limit and a critical-temperature limit. Susceptibility divergence alone would be a weaker input and is not substituted for CFO14.

## 5. Adaptation, full cap and the unchanged denominator

The old GM1/GM5 Gaussian convolution maximum gives
\[
 F_k\le (G_\infty*w_R)(k)\le\lambda_R,\qquad q_kF_k\le w_R(k).
 \tag{CFO17}
\]
To recall the exact reason, \(G_\infty\) is positive definite and has a finite positive spectral measure; the summable lattice Gaussian has nonnegative Fourier transform. The convolution is therefore positive definite, so its absolute value at any site is at most its value at zero. Nonnegative summands supply its sign. This is the already credited Fourier argument and holds for every real positive width.

The full observation cap follows without deleting any coordinates. With \(u_k=\sqrt{w_R(k)}>0\),
\[
 (Au)_k=\sqrt{w_R(k)}F_k/\lambda_R\le u_k.
 \tag{CFO18}
\]
For a real vector \(z\), nonnegativity and symmetry of \(A\), followed by \(2|z_i||z_j|\le z_i^2u_j/u_i+z_j^2u_i/u_j\), give
\[
 |z^{\mathsf T}Az|\le\sum_i z_i^2(Au)_i/u_i\le|z|^2.
\]
Thus the original full matrix satisfies \(0<\rho=\|A\|_{\rm op}\le1\). Positive definiteness of a covariance supplies \(A\succeq0\); no such order was used for \(B_C\).

Write \(S_{R,L}=\sum_{x\in V_L}w_R(x)\), \(S_R=\sum_{x\in\mathbb Z^3}w_R(x)\). The diagonal at zero and \(G_\infty\le1\) give \(1\le\lambda_R\le S_R\). For \(R\ge1\), monotonicity of the one-dimensional Gaussian and comparison with its integral give
\[
 S_{R,L}\le S_R
 =\left(\sum_{n\in\mathbb Z}e^{-n^2/(2R^2)}\right)^3
 \le(1+\sqrt{2\pi}R)^3\le C_G R^3.
 \tag{CFO19}
\]
These estimates do not assert a critical susceptibility exponent.

Entrywise \(0\le E_{Q_k}B_C\le A\), hence
\[
 \|E_{Q_k}B_C\|_{\rm HS}^2\le\|A\|_{\rm HS}^2
 =\operatorname{tr}(A^2)\le\operatorname{tr}A=\sum_iq_i.
\]
Also \(\sum_k f_k^2=\sum_kq_kF_k^2\le\lambda_R^2\sum_kq_k\). Applying these bounds to the entire original sum CFO4 yields
\[
 0<T_0\le4\lambda_R^2\Big(\sum_iq_i\Big)^2
       =4S_{R,L}^2\le4S_R^2.
 \tag{CFO20}
\]
This pays a polynomial upper bound for the actual complete denominator. It uses neither a polarized higher-moment premise nor any assumption that \(\sum q_i\le1\).

## 6. A lower bound under the actual original root-pair law

At root zero, let \(\mathcal E_r\) be the event that the complete component contains a vertex with \(\ell^\infty\) distance at least \(r\). Selecting any endpoint on \(\partial V_r\) under CFO2 forces this event. Consequently
\[
 Q_0(\mathcal E_r)\ge A_{R,L}/F_0.
 \tag{CFO21}
\]
Every connected component in \(\mathcal E_r\) has at least \(r+1\) vertices, since a nearest-neighbor path from zero to that distance has at least \(r\) edges. By CFO13, for every supported \(C,D\in\mathcal E_r\),
\[
 H\ge2a_J(r-1),\qquad
 W\ge2q_0=2/\lambda_R,\qquad
 g_0(C,D)\ge q_0^2=\lambda_R^{-2}.
 \tag{CFO22}
\]
These statements include coincident components and repeated internal matrix labels; the last bound deliberately keeps the physical diagonal.

All summands in CFO5 are nonnegative. Keep the root-zero summand and the pair event \(\mathcal E_r\times\mathcal E_r\), before its Gram weighting. Since \(f_0^2=F_0^2/\lambda_R\), CFO21–22 give
\[
 \begin{split}
 \mathfrak R_\delta(W)
 &\ge \frac{8F_0^2}{T_0\lambda_R^4}
       e^{2a_J\delta(r-1)}Q_0(\mathcal E_r)^2\\
 &\ge \frac{8A_{R,L}^2}{T_0\lambda_R^4}
       e^{2a_J\delta(r-1)}
 \ge \frac{2b^2}{S_R^6}e^{2a_J\delta(r-1)}.
 \end{split}
 \tag{CFO23}
\]
The two powers of \(F_0\) cancel the two precise endpoint-mixture denominators. The full \(T_0\) was only upper bounded, never replaced by a chosen-root normalizer. CFO19 proves CFO7. Since \(\lfloor R\rfloor-1\ge R-2\), its exponential dominates \(R^{18}\) at every fixed \(\delta>0\), proving the asserted all-real uniform-in-box divergence.

## 7. What is obstructed, and what is not

The finite original CPE energy and high-score bounds use the sufficient cost \(\mathfrak R_\delta(W)\). CFO7 rules out a single fixed positive \(\delta\) making that cost uniformly finite on these original critical approximants. It does not contradict CPE's finite inequalities. In particular it does not reverse those inequalities into a lower bound for \(M_1(t)\), the deletion energy or the high-score tail.

The actual likelihood identity still has the same common output denominator
\[
 p_t R_C^2R_D^2
   =e^{-tW}(p^0_{C,t})^2(p^0_{D,t})^2p_t^{-3}.
 \tag{CFO24}
\]
We have neither factored this expression nor changed its original observation channel. The divergence here is entirely of the explicitly stated initial-record fee. It says nothing by itself about the cancellation or damping available after actual-output integration.

The proof also does not show an exponential tail failure for \(M_C\), a failure of any fixed original occupation moment, a probability estimate on a random infinite component atom, or a nontrivial scaling limit. It concerns exact component-event resolution: summing many exponentially small atoms can leave positive total probability. The old Q/Gram mass and trace estimates are compatible with it.

No infinite-volume \(\Pi_0\) law is constructed and no limit interchange for a nonlocal component is used. At each \(R,L\) every law is finite and exact, with the same already-defined infinite \(\lambda_R\). The original general actual \(M_1\), unlocalized signed/moving budget, positive normalized fourth amplitude and non-Gaussian conformal-limit problem remain **OPEN**.

## 8. Sources, bounded reading and formation identity

The companion freeze gives exact identities of every local mathematical source and the preservation-only baseline. Source authorship is retained:

| Input | Actual reading used in this successor | Role |
|---|---|---|
| RP, root-pair-posterior-budget.md | Direct reread 1–90, untruncated chunk 9c6c59; earlier full reads are separately recorded | Original sourced-plus-vacuum mixture, complete component law, one Gram inner product and full normalizer; authors root and complex_strip_author of 3.3.5 |
| CPE, original-component-probability-score-energy.md | This agent's earlier complete author reading and freeze; direct successor reread of 218–247, chunk b4b5cc | Identifies the exact sufficient fee and its then-unpaid status; no CPE review input entered this new mathematical derivation |
| GM, gaussian-root-mass-in-the-original-current-iic.md | Direct 1–105 before context recovery, then 1–67 in untruncated chunk 2fab72 | Only GM1 and GM5 are used; author transport_review of 3.3.3 retains credit |
| GM final complete review | Direct entire 114 LF, untruncated chunk b4b5cc | Its §2 explicitly checks all-real GM5 Fourier scope; reviewer new_unit_intake's existing one review is not ours |
| Duminil-Copin–Tassion, arXiv:1502.03050v3 | Direct HTML §2.1 setup, theorem, (2.1), threshold equality and §2.2 item 4/Proposition 2.2; current-definition excerpt also read; official author PDF extracted lines 564–779 directly checked | Only the classical finite free critical criterion CFO14 is adopted; no complete sharpness-proof audit is claimed |

Primary URLs are https://arxiv.org/html/1502.03050v3 and https://www.ihes.fr/~duminil/publi/sharpness%20perco%20Ising.pdf. The arXiv identifier fixes v3, 21 January 2018; the author PDF front matter says 20 January 2018. The unrelated dynamic HTML header date is not a publication-date claim. Screenshot calls returned textual image markers without a displayed image in this environment, so they are not counted as visual reading. The extracted setup has apparent typographical conventions; the directly checked finite criterion and integer-current weight are the needed statements, and no extra inverse-temperature factor is introduced.

A combined early tool response was truncated, so it is not counted as a complete read. Dedicated source rereads above supply the actually used domains. A bounded keyword query of six already known local manuscripts returned only old RP/CCS/CPE atom/fee wording; it was navigation, not an exhaustive novelty search. No worldwide first-result claim is made.

Root supplied only the target direction after CPE's final freeze. No other agent received or supplied the new hole, shell, denominator or fee derivation before this manuscript's freeze. This agent has old QTM/QFM/GMR/CGE/DHT/FLE/BCX/WDM/CGMI/RDE/TSD/CPE authorships and many disclosed source-review roles; those do not create a new review of this candidate. The short forming checkpoint records the independent route and stays separate.

After this entire mathematical draft had been written, CPE's final review and delivery were formally handed over. This agent paused CFO finalization, personally read that review151/delivery232 and guard49, wrote and self-read the separate CPE author reception66, and froze it at 03:53:08.829092 UTC after the final guard. The CPE review contributes no new step to CFO8–23 and does not review this successor. That required actual reception is recorded honestly rather than claiming that CPE's final review remained unread at CFO freeze.

Only manual mathematics and text/identity administration were used: no numerical, symbolic, simulation, enumeration, received checker or mathematical program was run. The CPE forming review was not opened. No old frozen object, other unit, canonical tree, staging area or remote was modified. At this author freeze there are **zero CFO reviews and zero CFO adoptions**; a future reviewer must read and independently check the entire candidate.
