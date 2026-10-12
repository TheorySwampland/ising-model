# Bounded-cycle original current exponential — forming checkpoint

2026-10-12 UTC. Sole current author: /root/source_split_review. UNFROZEN and UNREVIEWED. Formed after the FLE-author-v1 final handoff. The parent is independently reviewing the frozen FLE; it has not received the formulas below or supplied this proof. This checkpoint is separate from FLE, whose exact main and freeze remain unchanged. No mathematical program, simulation, CAS or enumeration is used.

## 1. A concrete new positive direction

The arbitrary finite-graph original-Q linear exponential remains OPEN. The following argument appears to extend the root upper theorem to every class with a fixed bound on the cycle rank of the root's positive-coupling component, with constants independent of its number of vertices. It does not use a forest replacement law, change rates or source endpoints, or claim GL domination on graphs with cycles.

Let the root component be a finite connected loopless graph with positive finite couplings, cycle rank \(r=|E|-|V|+1\), and \(\theta_e=\tanh J_e\in(0,1)\). The complete source and original \(F=Gw,\ qF\le w\) are retained. A physical root has \(F_k>0\), possibly \(q_k=0\). Unrelated source-free components and their original rates/observations remain unchanged.

Put \(M_C=\sum_{i\in C}q_i\), with C under the original sourced-plus-vacuum law. A prospective bound for every integer \(n\ge1\) is
\[
 E_{Q_k}M_C^n\le
 4^r\binom{2n+3r+2}{r}\,n!
 \le K_r\,n!\binom{n+r}{r},
 \qquad K_r=[4(3r+2)]^r,\quad K_0=1.
 \tag{BCX-C1}
\]
It would give the actual positive linear exponential
\[
 E_{Q_k}e^{\lambda M_C}
 \le1+K_r\big[(1-\lambda)^{-r-1}-1\big],
 \qquad0\le\lambda<1.
 \tag{BCX-C2}
\]
For fixed r this is graph-size independent. Growth of this sufficient constant with r is not a counterexample to a uniform bound over all r. The proof below, including the witness-count lemma, is the material requiring a complete new candidate and later independent review.

## 2. Exact parity sectors and the original source denominator

For \(A\subset V\), let \(\Omega_A\) be the \(\{0,1\}\)-edge subgraphs with odd-vertex set A, and put
\[
 z_A=\sum_{\eta\in\Omega_A}\prod_e\theta_e^{\eta_e}.
\]
The current partition sum with sources A is \((\prod_e\cosh J_e)z_A\). The usual finite spin expansion therefore gives
\[
 G_{kx}=z_{\{k\}\triangle\{x\}}/z_\varnothing.
\]
For any simple k-to-x path \(\gamma\), the bijection
\(\eta\mapsto\eta\triangle\gamma\)
from \(\Omega_\varnothing\) to \(\Omega_{\{k\}\triangle\{x\}}\) has
\[
 \theta^{\eta\triangle\gamma}
 =\theta^\eta\theta^\gamma
       \prod_{e\in\eta\cap\gamma}\theta_e^{-2}
 \ge\theta^\eta\theta^\gamma.
\]
Hence \(G_{kx}\ge\theta^\gamma\). This elementary comparison supplies every simple-path correlation bound used below; it does not need a new GKS or higher cumulant premise.

Fix the original endpoint x. Conditional on the two parity configurations
\(\eta_1\in\Omega_{\{k\}\triangle\{x\}},\eta_2\in\Omega_\varnothing\),
all edge counts are independent. Let \(j_e=(\eta_1)_e+(\eta_2)_e\in\{0,1,2\}\). Edges with \(j_e>0\) are forced present; each remaining edge is independently present with probability \(\theta_e^2\). With \(Q_{xk}\) the fixed-endpoint component law, multiplying its visit probability by the original \(G_{kx}\) gives exactly
\[
 G_{kx}Q_{xk}\{i_1,\ldots,i_n\in C\}
 =\frac1{z_\varnothing^2}
 \sum_{\eta_1,\eta_2}\theta^{\eta_1+\eta_2}
     \Pr_{\eta_1,\eta_2}\{i_1,\ldots,i_n\in C\}.
 \tag{BCX-C3}
\]
This exact cancellation is what keeps the original source denominator. Both source and vacuum parity sectors, including their nonzero cycle windings, are present. Since the empty even subgraph contributes one, \(z_\varnothing\ge1\). The two affine parity spaces each have \(2^r\) elements, so there are \(4^r\) sector pairs.

The two source vertices lie in one connected component of \(\eta_1\), because each connected component has an even number of odd vertices and there are exactly two in total. For x=k, the marked root is retained even when it is an isolated forced component.

## 3. A graph-size independent count of minimal connecting witnesses

Contract every connected component of the forced-edge union \(\{j_e>0\}\), including isolated vertices as singleton components. Discard random self-loops, which do not affect connectivity. The remaining independent random-edge multigraph H has cycle rank at most r; contraction and loop deletion cannot increase it. Its root vertex contains k and x. Mark the root and the images of the n labelled pins. There are at most \(s=n+1\) distinct terminal vertices, but the original labelled pin multiplicities will still be kept in the eventual correlation chains.

The event of connecting all terminals is the union over minimal edge sets connecting them. Every such set is a tree with no nonterminal leaf. The following elementary count is sufficient:
\[
 \#\{\text{minimal terminal-connecting trees of }H\}
 \le\binom{2s+3r}{r}
 \le\binom{2n+3r+2}{r}.
 \tag{BCX-C4}
\]

Proof to audit. Prune nonterminal leaves repeatedly, then suppress every degree-two nonterminal vertex into an edge; multiple edges and loops are allowed. If only one isolated terminal survives, the unique minimal witness is empty and the bound is trivial. Otherwise the surviving multigraph is connected. Write its cycle rank as \(r'\le r\), and b for the number of nonterminal vertices, which all have degree at least three. Each terminal has degree at least one. The degree identity
\(\sum_v(\deg v-2)=2r'-2\)
gives \(b\le s+2r'-2\). Hence its edge count is
\[
 m'=s+b-1+r'\le2s+3r'-3\le2s+3r.
\]
If the surviving graph has one vertex with loops, the same final edge bound holds directly.

A minimal terminal tree in the original graph uses either a whole suppressed degree-two chain or none: a proper part would leave a nonterminal leaf. It never uses a pruned nonterminal leaf or a loop. Thus suppression gives an injection into minimal terminal trees of the reduced multigraph. Every such tree extends to a spanning tree of the reduced connected graph. Pruning that spanning tree back to the terminal subtree recovers the same minimal witness, so the number of minimal witnesses is at most the number of spanning trees.

Each spanning tree is determined by its complement of \(r'\) edges. Therefore its number is at most \(\binom{m'}{r'}\). Taking \(M=2s+3r\), use \(m'\le M\), \(r'\le r\le M/2\), and monotonicity of \(\binom Mj\) for \(0\le j\le r\), to obtain \(\binom{m'}{r'}\le\binom Mr\). This proves BCX-C4. Single-terminal or empty-connection cases are also covered by the trivial one-witness bound.

## 4. Lift each witness to the exact parity multigraph

For each fixed parity pair and minimal random-edge witness, include every whole forced component touched by that witness and give its original forced edge e the multiplicity \(j_e\). Give each required random edge multiplicity two. The lifted graph is connected and contains the physical k, x and every labelled pin. Its odd vertices are exactly k and x, or none when x=k: every omitted forced component has even parity, while added random edges have even multiplicity.

Thus there is an Euler trail from k to x, or a rooted circuit. Its weight is
\[
 W_{\rm lift}
 =\prod_{e\ {\rm in\ selected\ forced\ components}}\theta_e^{j_e}
   \prod_{e\ {\rm in\ witness}}\theta_e^2.
\]
The sector's full prefactor times the probability that every witness edge is open is at most \(W_{\rm lift}\), since omitted forced-component factors are at most one. All unused random edges, including self-loops, are summed out exactly.

List the labelled pins at their first visits on the trail, keeping repeated labels as consecutive occurrences. Each segment can be loop-erased into a simple path. The correlation between its endpoints is at least that path's theta product, which is at least the original segment's product because all theta lie in (0,1). Hence, for at least one permutation pi,
\[
 W_{\rm lift}
 \le G_{k i_{\pi(1)}}G_{i_{\pi(1)}i_{\pi(2)}}\cdots
       G_{i_{\pi(n)}x}.
\]
The existence of such a permutation bounds each witness by the sum of all n! labelled correlation-chain terms. Different witnesses may select the same permutation; BCX-C4 pays their number explicitly rather than claiming them disjoint.

Combine the union bound over witnesses, the \(4^r\) parity pairs, \(z_\varnothing^{-2}\le1\), and BCX-C3. This gives
\[
 G_{kx}Q_{xk}\{i_1,\ldots,i_n\in C\}
 \le4^r\binom{2n+3r+2}{r}
       \sum_{\pi\in S_n}
       G_{k i_{\pi(1)}}\cdots G_{i_{\pi(n)}x}.
 \tag{BCX-C5}
\]
No percolation model replaces Q: independent random edges appear only inside the exact conditional parity disintegration. The cycle-rank fee records the cost of summing those sectors and witnesses.

## 5. Original rates, nonnegative series, and useful finite scope

Multiply BCX-C5 by the original \(w_x/F_k\) and by all ordered q-pin factors and sum every endpoint and repeated physical pin. The same original vector chain results:
\[
 E_{Q_k}M_C^n
 \le4^r\binom{2n+3r+2}{r}
       n!\,[(G\mathsf Q)^nF]_k/F_k.
\]
Adaptation gives \(G\mathsf QF\le F\), so this proves the first inequality in BCX-C1. The spectral cap is not needed for this rooted step; retaining the full original rho<=1 contract is harmless.

For r>=1,
\[
 \binom{2n+3r+2}{r}
 \le \frac{(3r+2)^r(n+1)^r}{r!}
 \le(3r+2)^r\binom{n+r}{r}.
\]
The r=0 case is immediate. Actual nonnegative exponential partial sums, the exact zero-th moment one, and
\(\sum_{n\ge0}\binom{n+r}{r}\lambda^n=(1-\lambda)^{-r-1}\)
then give BCX-C2. Every fixed positive real power is uniformly integrable over a fixed-r class by this exponential bound. For a common upper rank r0 one can use the same coarse constants with r0 throughout.

The FLE root case corresponds to r=0; that frozen result is currently under its separately designated full review. This checkpoint includes the full parity/witness argument rather than assuming any outcome of that review. Old WPT's closed forest family is contained in every class r<=r0, so it will still exclude a uniform bare-root parameter lambda>=1 if this new upper theorem is completed. No new path construction or new WPT vote is contemplated.

This argument presently says nothing new about the original once-Gram Pi0: the forest median source comparison is not available for these cyclic deletion matrices. It also supplies no extension of GL18/20 to cyclic graphs and no counterexample to actual L. The uniform all-r constant, original cubic lattice, actual positive-time moving-Hessian budget and original critical scaling-limit conjunction remain OPEN.

## 6. Prior minimal-cycle exploration and role boundary

Before the general sector count, the author analytically inspected the uniform triangle's two-vacuum component law. With theta=tanh J, \(p=\theta^2\), and \(a=(1-p)^2/(1+\theta^3)^2\), at a repeated root 0 the proper masses are Q({0})=a and Q({0,1})=Q({0,2})=pa; the full mass is \(1-(1+2p)a\). This correctly retains winding sectors and all even-current enlargements. Selected opposing-field tests did not provide a strict GL increasing-mark counterexample. No global sign theorem was inferred from those selected tests, and the triangle calculation is not a premise of BCX-C1--C5.

Only this new scratch checkpoint has been written. All FLE and earlier frozen files remain unchanged. No other author's forming candidate was opened and no new formula was sent to a prospective reviewer. A formal candidate must still receive whole author reading, exact freeze and a later designated full nonauthor review; this forming record is not such a ticket.
