# TSB: terminal seed blocks in the actual ordered-current bound

**Unit:** Ising 3.3.2. **Authors:** /root and /root/batch85_energy_bridge. **Date:** 2026-10-09 UTC. **Fixed adopted publication checkpoint:** 7cd7f66e7a1cc5074b938568f4352ab5e22bbb49. This is a separate author candidate for complete nonauthor review. The checkpoint is the verified publication92 handoff, not a claim about the latest remote main. The original critical three-dimensional Ising non-Gaussian conformal-limit problem remains **OPEN**. The canonical links the [complete nonauthor review](review-terminal-seed-block-reduction.md), which found no required mathematical, normalization, source-attribution or scope correction. Statements above about a pending review describe the author freeze; the completed review and subsequent immutable-object preservation are separate later acts.

## 1. Result and precise scope

[OCB](ordered-seed-vacuum-cavity-bound.md) retains a squared partition ratio in every ordered row. The sum over a terminal block is exactly the expected number of full crossing components touching that block. Rooted tree pruning places the last \(\min(k,|U|)\) seeds within distance \(k-1\) of the root. Qualitative original double-current nonpercolation then makes a slowly growing block negligible, uniformly over connected seed sets in the target window.

The weighted proof needs no inverse partition bound or general current-law comparison. It combines OCB's finite head estimate, with all original later-seed deletions, and the terminal error. Averaging keeps the original free FK root-mass law and charges the near-boundary sector fully. Their required combined upper bound below one remains unproved.

At a fixed seed set and target window, only cylinder connection events and finite spin sums pass through outer-box exhaustion. No infinite partition function or limit of a nonlocal component-count identity is used.

## 2. Exact finite terminal-block identity

Let \(H\) be a finite induced subgraph of the cubic lattice, with the original coupling \(\beta_c>0\) on every retained nearest-neighbor edge and zero external field. All vertex deletions are induced and keep these couplings. For an even current \(n\), use
\[
 w_H(n)=\prod_{e\in E(H)}\frac{\beta_c^{n_e}}{n_e!},
 \qquad Z_H=\sum_{\partial n=\varnothing}w_H(n),
 \qquad P_H^{\mathrm{vac}^2}
       =P_H^\varnothing\otimes P_H^\varnothing .
 \tag{TSB1}
\]
Here \(P_H^\varnothing(n)=w_H(n)/Z_H\) on \(\partial n=\varnothing\). Each pair consists of two independent actual vacuum currents. The normalized Ising partition is \(Z_H=2^{-|H|}\sum_\sigma \exp(\beta_c\sum_e\sigma_{e_-}\sigma_{e_+})\); empty and isolated-vertex factors are one. A full support component includes its isolated vertex when appropriate. Connections permit a path of length zero.

For a nonempty vertex set \(C\) containing \(a\), let \(A_C\) be the total weight of two vacuum currents on \(H[C]\) whose union is connected on the full vertex set \(C\). Thus \(A_{\{a\}}=1\). If \(C_H(a)=C\), both currents have zero counts across its entire cut, and both exteriors are vacuum. For disjoint \(C,W\),
\[
 P_H^{\mathrm{vac}^2}(C_H(a)=C)
   =A_C\frac{Z_{H\setminus C}^2}{Z_H^2},
 \qquad
 r_H(C,W)=
 \frac{Z_{H\setminus C}Z_{H\setminus W}}
      {Z_H Z_{H\setminus(C\cup W)}}\in(0,1].
 \tag{TSB2}
\]
These are OCB11 and OCB3. All partitions are positive. Zero connected weights contribute zero without dividing by \(A_C\). The ratio upper bound is the standard finite GKS partition inequality already proved in OCB.

Let \(U=\{a_1,\ldots,a_N\}\subset H\) be ordered distinct vertices disjoint from a target \(B\subset H\). Put \(W_i=\{a_{i+1},\ldots,a_N\}\) and \(D_i=H\setminus W_i\). Let \(N_{V,B}\) count full components of the total current that meet both \(V\) and \(B\). For \(1\le\ell\le N\), set \(V=\{a_{N-\ell+1},\ldots,a_N\}\). Then
\[
 \begin{aligned}
 &\sum_{i=N-\ell+1}^{N}
 E_{D_i}^{\mathrm{vac}^2}
 \left[
  \mathbf1_{\{C_{D_i}(a_i)\cap B\ne\varnothing\}}\,
  r_H(C_{D_i}(a_i),W_i)^2
 \right]\\
 &\hspace{12mm}
 =E_H^{\mathrm{vac}^2}N_{V,B}
 \le\sum_{a\in V}P_H^{\mathrm{vac}^2}(a\leftrightarrow B).
 \end{aligned}
 \tag{TSB3}
\]

To verify the equality directly, every full component meeting \(V\) has a unique greatest \(U\)-index, and that index lies in \(V\). The event assigned to its representative \(a_i\) says that its component meets \(B\) and misses \(W_i\). For any such component \(C\), its internal factor \(A_C\) is unchanged in \(D_i\). The quotient of its two masses in TSB2 is exactly \(r_H(C,W_i)^2\). Summing over \(C\) and over representatives proves the equality. This is also OCB12 applied to \(V\) alone: all its later-seed sets are identical to those in the original ordering. The last inequality assigns each counted component at least one of its vertices in \(V\).

Each component is sampled under its displayed \(D_i\) law. Full components may merge outside a smaller observation window. TSB3 regroups OCB's existing identity; its component factorization is credited prior work.

## 3. A rooted ordering and the original arm function

For real \(r\ge0\), write \(B_r=\{x\in\mathbb Z^3:|x|_\infty\le\lfloor r\rfloor\}\). Fix an integer \(t\ge4\). Suppose \(U\subset B_{t-1}\) is a nonempty finite nearest-neighbor connected set containing \(0\).

Choose a spanning tree of \(U\), root it at \(0\), and repeatedly remove a nonroot leaf until only the root remains. Break all choices deterministically, for example by a fixed vertex order. Use the removal order \(a_1,\ldots,a_N\), with \(a_N=0\). Every surviving suffix is connected and contains the root. A path to the root in a suffix of \(j+1\) vertices has at most \(j\) nearest-neighbor steps. Therefore
\[
 |W_i|=j\quad\Longrightarrow\quad a_i\in B_j,
 \qquad
 V=\{a_{N-\ell+1},\ldots,a_N\}\subset B_{\ell-1}.
 \tag{TSB4}
\]
This includes \(N=1\). The tree is only an ordering device; none of the Ising or current graphs is replaced by that tree.

Let \(P_\infty^{\mathrm{vac}^2}\) be two independent original critical free infinite-volume vacuum currents. Define, for integers \(s\ge1\),
\[
 O_s=\mathbb Z^3\setminus B_{s-1},
 \qquad
 \theta(s)=P_\infty^{\mathrm{vac}^2}(0\leftrightarrow O_s),
 \qquad
 0\le\theta(s)\downarrow0 .
 \tag{TSB5}
\]
This is the qualitative ADS input in OCB Section 6. ADS starts with free-times-plus currents; critical spin uniqueness and the fixed-edge generating-function identity identify both limits with the original free current. Local finiteness identifies decreasing arm events with an infinite component. Translation invariance is original, and no arm rate is assumed.

## 4. Fixed-window passage and the weighted tail bound

Fix \(t,U\), the ordering, and \(1\le k\le\lfloor t/4\rfloor\). Put \(\ell=\min(k,N)\). For integer \(L\ge t\), take \(H_L=B_L\), target \(B_L\setminus B_{t-1}\), and denote the finite left side of TSB3 by \(\mathcal T_{L,k}(U,t)\).

For any retained \(a\in B_{t-1}\), the event of reaching that target is exactly the event of reaching \(\partial B_t=B_t\setminus B_{t-1}\) using edges in \(B_t\), by first exit from \(B_{t-1}\). This is a cylinder event even though a full component may later merge with another outside \(B_t\).

For completeness, the local-current passage used here is the one in OCB16. On every fixed finite edge list \(F\), for \(0\le z_e\le1\),
\[
 \begin{aligned}
 E_{B_L}^{\varnothing}\prod_{e\in F}z_e^{n_e}
 &=
 \left\langle
 \exp\!\left(\sum_{e\in F}\beta_c(z_e-1)
                   \sigma_{e_-}\sigma_{e_+}\right)
 \right\rangle_{B_L}^{f},\\
 E_{B_L}^{\varnothing}\sum_{e\in F}n_e
 &=\sum_{e\in F}\beta_cG^f_{B_L}(e_-,e_+)
 \le\beta_c|F|.
 \end{aligned}
 \tag{TSB6}
\]
Free-spin convergence gives the first limit; the mean bound gives tightness. The limiting generating function uniquely determines the finite integer-coordinate law. Point probabilities and tightness give total variation, also for the independent pair. The edge list \(F\) is fixed during exhaustion.

If \(a\in B_{\ell-1}\), a connection from \(a\) to \(O_t\) reaches displacement at least \(t-|a|_\infty\) from \(a\). Translation invariance, another first exit, and monotonicity of \(\theta\) give
\(P_\infty(a\leftrightarrow O_t)\le\theta(t-|a|_\infty)\le\theta(t-\ell+1)\).
Using only the finite inequality TSB3 and the cylinder limits on its right yields
\[
 \begin{aligned}
 \limsup_{L\to\infty}\mathcal T_{L,k}(U,t)
 &\le\sum_{a\in V}P_\infty^{\mathrm{vac}^2}(a\leftrightarrow O_t)\\
 &\le\ell\,\theta(t-\ell+1)
 \le k\,\theta(\lfloor t/2\rfloor).
 \end{aligned}
 \tag{TSB7}
\]
Indeed \(\ell\le k\le t/4\) implies \(t-\ell+1\ge\lfloor t/2\rfloor\). All radii in this argument are integers.

Only the limsup of the finite weighted tail is asserted. Neither infinite partition ratios nor convergence of the nonlocal count is required. The limiting marginal is not the free vacuum law sampled in \(B_t\).

## 5. One growing block, uniformly over all connected seeds

For integers \(t\ge4\), set
\[
 \begin{aligned}
 s(t)&=\lfloor t/2\rfloor,\\
 k_*(t)&=
 \left\lfloor\min\{t/4,\theta(s(t))^{-1/2}\}\right\rfloor,\\
 \varepsilon_t&=k_*(t)\theta(s(t)).
 \end{aligned}
 \tag{TSB8}
\]
When \(\theta(s(t))=0\), its inverse square root means \(+\infty\), so \(k_*=\lfloor t/4\rfloor\) and \(\varepsilon_t=0\). Otherwise \(\theta\in(0,1]\) gives \(k_*\ge1\). Both arguments of the minimum tend to infinity, hence
\[
 k_*(t)\longrightarrow\infty,\qquad
 1\le k_*(t)\le\lfloor t/4\rfloor,\qquad
 0\le\varepsilon_t\le\sqrt{\theta(s(t))}\longrightarrow0.
 \tag{TSB9}
\]
Taking \(k=k_*(t)\) in TSB7 gives the same \(\varepsilon_t\) for every connected \(U\ni0\) in \(B_{t-1}\), independently of its size or shape. If \(N<k_*\), the block has size \(\ell=N\) and the head is empty. The permitted size \(k_*(t)\) diverges, while the actual size is \(\min(k_*(t),|U|)\); no growth of a bounded seed set is asserted.

The same union bound gives an error at most \(\varepsilon_t\) when removing the terminal block from the original connection event. The weighted-count formulation also permits different valid finite head estimates. It does not control the remaining starting set.

## 6. The OCB head keeps every original deletion

Retain the entire pruning order and all \(W_i\). For each head index \(i\le N-\ell\), choose
\(a_i\in S_i\subset B_{t-1}\setminus W_i\), with the induced graph on \(S_i\). Write \(\pi\) for the pruning order and \(\mathcal S\) for these head sets. No connectivity of \(S_i\) is required. Define
\[
 \begin{aligned}
 \mathscr H_{\pi,\mathcal S,k}(U,t)
 :=\tanh(\beta_c)
 \sum_{i=1}^{N-\ell}
 \sum_{\substack{u\in S_i,\ v\notin S_i\cup W_i\\u\sim v}}
 G_{S_i}^{f}(a_i,u)\,
 G_{\mathbb Z^3\setminus W_i}^{f}(a_i,v).
 \end{aligned}
 \tag{TSB10}
\]
The second factor is the cofinal free spin correlation in the displayed induced complement, with original coupling on every surviving edge. Equal retained endpoints have correlation one, and disconnected endpoints have correlation zero. If the head is empty, the sum is zero and its empty family of sets is admissible.

To prove the hybrid bound, first use OCB12 in \(H_L\). Its crossing indicator is at most the complete crossing-component count. Split that exact count into head and tail. For a head row, OCB3 gives \(r^2\le1\), and the finite OCB4 first-exit bound in its actual graph \(B_L\setminus W_i\) gives the corresponding term of TSB10 with second factor \(G^f_{B_L\setminus W_i}\). All removed vertices are excluded from the cut. Keep the tail as \(\mathcal T_{L,k}\).

At fixed \(U,t,\pi,\mathcal S\), every head boundary list is finite and lies in \(B_t\), so it is unchanged for \(L\ge t\). Finite spin GKS gives the cofinal free limit of each second factor in its fixed finite-hole complement. The crossing indicator converges by TSB6 and its first-exit characterization. Applying TSB7 to the remaining finite tail gives, with \(k=k_*(t)\),
\[
 P_\infty^{\mathrm{vac}^2}(U\leftrightarrow O_t)
 \le
 \mathscr H_{\pi,\mathcal S,k_*(t)}(U,t)+\varepsilon_t .
 \tag{TSB11}
\]
There is no exchange of a nonlocal count with an infinite-volume expectation. No current-domain stochastic monotonicity is used.

All head \(W_i\) still contain the terminal block. Omitting rows does not permit changing their graphs. Nor does TSB7 bound the omitted two-point flux terms: the inequality from cavity probability to flux cannot be reversed. TSB11 is a hybrid bound, not a termwise flux reduction.

For fixed \(U,t\), all choices are finite, and singleton \(S_i\) give an admissible family. Taking the finite infimum of TSB10 after proving every instance of TSB11 requires no random-domain Markov property.

## 7. The original FK root-mass average

Let \(R\ge1\) and \(T\ge R\) be real, with \(t=\lfloor T\rfloor\ge4\). In the original free FK-Ising law on \(B_T=B_t\), with \(q=2\) and edge parameter \(1-e^{-2\beta_c}\), let \(K=K_{B_T}(0)\). Keep exactly the OCB20/FBR/VCB law
\[
 \chi^f_{R,T}=\sum_{x\in B_R}G^f_{B_T}(0,x),
 \qquad
 d\nu^f_{R,T}
 =\frac{|K\cap B_R|}{\chi^f_{R,T}}\,d\phi^f_{B_T}.
 \tag{TSB12}
\]
Edwards--Sokal gives this denominator as the expected numerator, and the physical root makes both positive. These are the existing hard-box root weights; they are not replaced by squared masses or a conditional law on favorable clusters.

Put \(K^+=K\cup\{y:y\sim x\text{ for some }x\in K\}\), including neighbors in the whole lattice. It is connected and contains \(0\). Independently of \(K\), use the original infinite double-vacuum pair and set
\[
 q_T(K)=P_\infty^{\mathrm{vac}^2}(K^+\not\leftrightarrow O_t),
 \qquad
 Q_{R,T}=E_{\nu^f_{R,T}}q_T(K).
 \tag{TSB13}
\]
This is the same quantity as OCB21. Define
\(\mathrm{GOOD}=\{K^+\subset B_{t-1}\}\) and \(\mathrm{BAD}=\mathrm{GOOD}^c\).
On BAD, a length-zero connection forces \(q_T(K)=0\).

On GOOD, let \(h_T(K)\) be the finite infimum of TSB10 over the pruning orders and head sets allowed above, with \(U=K^+\) and \(k=k_*(t)\). For an empty head, \(h_T(K)=0\). Also set \(h_T(K)=0\) on BAD for notation; its actual cost remains one. Define the cost
\[
 b_T^{\mathrm{head}}(K)=
 \begin{cases}
  1,&K\in\mathrm{BAD},\\
  \min\{1,h_T(K)+\varepsilon_t\},&K\in\mathrm{GOOD}.
 \end{cases}
 \qquad
 q_T(K)\ge1-b_T^{\mathrm{head}}(K).
 \tag{TSB14}
\]
The finite infimum is attained and measurable at fixed \(t\). Choices depend on \(K\) before observing the independent currents; the error is uniform in \(K\).

Averaging in the unchanged probability law and using the one-Lipschitz cap gives
\[
 \begin{aligned}
 Q_{R,T}
 &\ge 1-E_{\nu^f_{R,T}}b_T^{\mathrm{head}}(K)\\
 &\ge 1-\nu^f_{R,T}(\mathrm{BAD})
   -E_{\nu^f_{R,T}}\!
       \left[\mathbf1_{\mathrm{GOOD}}\min\{1,h_T(K)\}\right]
   -\varepsilon_t .
 \end{aligned}
 \tag{TSB15}
\]
The BAD sector remains at cost one and GOOD is not renormalized. The uniform deterministic error is at most \(\varepsilon_t\) after this actual source bias as well.

For each fixed \(c\ge1\), \(T=cR\) gives \(\varepsilon_{\lfloor cR\rfloor}\to0\) through all real \(R\to\infty\). To obtain a uniform positive lower bound from TSB15, an upper bound by one fixed constant below one on the BAD probability plus capped head average remains to be proved. This sufficient budget is unpaid; it is not asserted to be necessary for positivity of the actual \(Q_{R,cR}\).

Nor does the sector with no head automatically carry useful source mass. For every \(k\ge0\), directly from TSB12,
\[
 \nu^f_{R,T}(|K^+|\le k)
 \le \frac{k}{\chi^f_{R,T}} .
 \tag{TSB16}
\]
If a chosen \(k=o(\chi^f_{R,T})\), that sector has at most vanishing biased mass. This conditional observation does not assume or prove a comparison between the actual \(k_*(\lfloor cR\rfloor)\) and \(\chi^f_{R,cR}\).

Fix \(R,T,K,\pi,\mathcal S\), exhaust outer current boxes, take the finite \(K\)-average, and only then send real \(R\to\infty\) at one fixed \(c\). No uniform exhaustion rate is asserted.

## 8. Sources, roles and remaining work

All repository sources are in TheorySwampland/ising-model. Own paths below lie under research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/. The direct OCB main and complete review were fetched by their exact paths at the fixed adopted checkpoint on 2026-10-09 11:53:55 UTC; both whole bodies matched the retained actual objects already read completely. The listed reading scopes are energy_bridge's; historical source reads are not relabeled as new reads at that checkpoint.

| Source | Exact identity | Actual scope and use |
|---|---|---|
| [OCB main](ordered-seed-vacuum-cavity-bound.md) | 22d9c2ca86489a9ea126eb287dfcda978c2ecca3; 36435 B /321 LF; SHA256 85947cc56ac4e8e125f7338e28aefb16acd9ce9686c739a9d9adc13599a6ee77 | Entire actual canonical previously read, including OCB1–24. TSB uses its normalized component identity, finite first-exit bound, fixed-window proof, original laws and explicit qualitative ADS boundary. |
| [Complete OCB review](review-ordered-seed-vacuum-cavity-bound.md) | 407bf5f04c561630c8d18dd6d6e8e53cc3da007b; 37093 B /183 LF; SHA256 486f43c04da710f51b1226877cb7e66e51b830fc3b5cf8aeea46d930ad049760 | Entire actual review and binding read. The energy_bridge author was OCB's complete nonauthor reviewer; that historical role is source exposure, not a TSB review vote. The earlier radius-scope repair and its separate history remain as recorded there. |
| [FBR](fk-root-mass-boundary-remainder.md) | b2aac4ce2837e5819dd7662f3d374d09bf049031; 28997 B /312 LF; SHA256 d08944e048a64f07944d00151f54e509876eb9f8b26e609b2a7a0ede1bbfef73 | Retained complete source read and complete reread during OCB review. Original root-mass ancestry; no FBR confinement estimate is newly proved here. |
| [VCB](vacuum-set-connection-completion-bound.md) | 765ed186afbae5e615000e8762f5c478e34c4028; 33651 B /378 LF; SHA256 e5d65cfb4c5c999c7fc8a3303737abd97aa60ebc468da462491f723001b625d3 | Retained complete canonical read and complete prior review/binding. Original \(q_T,Q\) ancestry through OCB; no additional VCB comparison is needed in TSB15. |

For the qualitative input, the retained actual primary reading is Aizenman--Duminil-Copin--Sidoravicius, [Random Currents and Continuity of Ising Model's Spontaneous Magnetization](https://www.unige.ch/~duminil/publi/Ising3d.pdf), author version 20 February 2014: PDF-text LF817–850 and 1039–1349 cover the current-convergence statement and the complete infinite-cluster uniqueness and nonpercolation argument used in OCB's review. The earlier critical-uniqueness selected reads are retained as recorded there. No new primary-paper read, full 33-page audit or quantitative arm rate is claimed for TSB.

OCB's component factorization and first-exit mechanism retain their source credit and dimensional limits. No unread high-dimensional estimate or new recursive ancestor audit is claimed. Root AGENTS.md had been read in full; AGENTS2 was not read.

Root constructed the weighted terminal-block reduction and slow choice; energy_bridge independently obtained the same identity and developed the finite-window, head and original-bias formulation. Both are authors, without an independent review vote. This separate manuscript uses the stated published OCB inputs; adoption requires a complete nonauthor review.

The head and near-boundary budgets, fixed-ratio root-mass and Binder floors, non-Gaussian amplitude, fixed pure power, full-real-mesh field law and uniqueness, and full OS/clustering and Möbius/SCT remain open. The existing mixed-moment implication after the required law limit is retained.

All reasoning is analytic; no mathematical program or checker was run. Only text retrieval, preservation and cryptographic identity operations were used. Complete text and independent backups remain in memory, with no TSB object, path, tree, commit, ref or Forum write attempted. This paragraph preserves the complete author-freeze source, role and execution boundary. The exact raw was subsequently saved as 0273f4f7317f34227eb362b402cdef089fa73604 and fully read back at 2026-10-09 12:11:08 UTC. Its separately actual complete raw-review prefix is 173a49eb88d3dccaf7bfd5e77ca71a3ebbab7926, 29474 B /200 literal LF, SHA-256 59cb9072d5bc2224942595ea8017c8567240093c44ed359a9c8a2b0edbc0157b, read back at 2026-10-09 12:30:22 UTC. Canonical binding and repository path/tree/commit/ref publication are distinct later operations. No later theorem is inserted as a premise of the frozen proof.
