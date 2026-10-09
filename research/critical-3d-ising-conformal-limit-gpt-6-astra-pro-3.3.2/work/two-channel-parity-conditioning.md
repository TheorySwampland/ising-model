# Conditional boundary-channel parity in fixed critical cycles

Ising 3.3.2, local batch90. Author: batch90_boundary. Research date: 2026-10-09 UTC. Source checkpoint: 3f4424e14234e47fa5fc8c49252d5959a7e515cd. This is a complete analytic manuscript frozen for independent nonauthor review. The original critical cubic non-Gaussian full conformal scaling-limit problem remains OPEN.

## 1. Result and exact limitation

The actual unequal-domain current law in ABP/BPC can give its successful parity atom arbitrarily small conditional probability even when precisely two middle channels are present. The example uses induced nearest-neighbor cubic graphs at the same fixed coupling beta_c, without weak couplings, added fields, a current cutoff or a changed current source set. Its unconditional completion probability tends to one.

This supplies a sharp obstruction to one particular proposed estimate: the factor one in the inclusion of parity failure in the two-channel event cannot be uniformly replaced by any smaller constant, and conditioning on a two-channel geometry does not give an automatic uniform-even one-half bound. It does not disprove a positive boundary-cost sector under the original growing full-box FK root-mass law. The constructive no-two-channel completion route remains unresolved after the proved event comparison described in Section 5.

The basic one-cycle partition calculation and the BPC two-channel necessity are credited to the existing sources. The addition here is the exact conditional two-channel calculation for a fixed-coupling induced family, its zero-atom limit and its sharp probability coefficient.

## 2. The induced graph and the actual current pair

Fix an integer n>=2. In Z3 define
\[
\begin{split}
H_n={}&\{(x,-1,0),(x,1,0):x=0,\ldots,n\}
       \cup\{(0,0,0),(n,0,0)\},\\
K={}&\{(0,0,0)\},\qquad D_n=\{(n,0,0)\},\\
A_n={}&H_n\setminus D_n,\qquad
S_n=A_n\setminus K .
\end{split}
\tag{TCP1}
\]
All graphs are induced nearest-neighbor graphs on their stated vertices. H_n is the boundary cycle of a width-two rectangle and has 2n+4 edges. Its two horizontal rows have n internal edges each; four more edges join their ends to K and D_n. There are no unintended nearest-neighbor edges: the rows are distance two apart, the only vertices between them are at their two ends, and K and D_n are not adjacent for n>=2. S_n is the disjoint union of two paths, each with n edges.

Every physical edge has coupling beta=beta_c>0, fixed independently of n. Use normalized vacuum-current partitions
\[
Z_B=\sum_{\partial m=\varnothing}\prod_{e\in E(B)}
                  \frac{\beta^{m_e}}{m_e!}
    =2^{-|B|}\sum_{\sigma_B}
           \exp\!\left(\beta\sum_{e\in E(B)}\sigma_{e_-}\sigma_{e_+}\right).
\tag{TCP2}
\]
An isolated vertex has partition factor one. Let
\[
n^{(1)}\sim{\bf P}_{H_n}^{\varnothing},\qquad
n^{(2)}\sim{\bf P}_{S_n}^{\varnothing}
\quad\hbox{independently},\qquad N=n^{(1)}+n^{(2)},
\tag{TCP3}
\]
extending the second current by zero outside S_n. This is precisely ABP's H-plus-S experiment. In BPC's three-block form the extra vacuum currents on K and D_n are empty, so the same effective law is obtained. The second current is not a full-H_n vacuum.

Let M_n be the number of components of the positive support of N[S_n] which have positive first-current incidence from both K and D_n. Isolated vertices of S_n are included in its component list. Let Q_n count the components whose K-incidence parity is odd, and let
\[
\mathcal E_n=\{Q_n=0\}.
\tag{TCP4}
\]
There is no direct K--D_n edge. Summing the even total degree over a middle component equates its K- and D_n-incidence parities, so TCP4 is exactly the ABP/BPC successful parity event. The variables use integer counts for parity and occupied support for connectivity.

The set K contains the physical root zero and has positive probability as the exact root cluster under the actual free FK law on A_n with q=2 and p=1-e^{-2beta}. For example, closing its two incident edges has positive probability. Thus the finite FBR completion cost is legitimately defined on K. This finite graph statement does not identify A_n with the original full cube B_T.

## 3. Complete analytic sector calculation

Put
\[
t=\tanh\beta\in(0,1),\qquad
s=\operatorname{sech}\beta\in(0,1),\qquad
\rho=1-s,\qquad
r_n=t^{\,2n+4},\qquad a_n=\rho^2t^{\,2n}.
\tag{TCP5}
\]
The parity of a sourceless current on a cycle is constant around that cycle: at every degree-two vertex its two incident counts have the same parity. Write eta in {0,1} for this common parity of n^(1). The total even-sector weight is (cosh beta)^(2n+4), the total odd-sector weight is (sinh beta)^(2n+4), and hence
\[
{\bf P}(\eta=0)=\frac1{1+r_n},\qquad
{\bf P}(\eta=1)=\frac{r_n}{1+r_n}.
\tag{TCP6}
\]
Conditional on eta, the first-current counts on distinct edges are independent, each having the corresponding parity-restricted factorial law. This follows by factoring its absolute current weight once the common parity is fixed; there is no remaining constraint.

On each of S_n's two tree components, every second-current count is even. Indeed, removing one tree edge and summing the even degrees on either side forces its count even. Conversely arbitrary nonnegative even edge counts give a vacuum current. These edge counts are consequently independent and have law
\[
{\bf P}(n_e=2j)=\frac{\beta^{2j}}{(2j)!\cosh\beta},\quad j\ge0,
\qquad
{\bf P}(n_e=0)=s,\qquad
{\bf P}(n_e>0)=\rho .
\tag{TCP7}
\]

If eta=1, every first-current edge is occupied, both entire middle rows are connected, and each row has odd incidence to both terminal sets. Therefore
\[
(M_n,Q_n)=(2,2)\quad\hbox{on }\{\eta=1\}.
\tag{TCP8}
\]
If eta=0, all four terminal cut counts are even. Every middle component then has even incidence and Q_n=0, whatever its support. A given row contributes one to M_n exactly when both of its terminal cut edges have positive count and every one of its n internal edges is occupied in the union.

In this even sector each terminal cut edge belongs only to the first current, so its positive-count probability is rho. For an internal edge, the two independent even counts are both zero with probability s^2; its union occupancy probability is
\[
1-s^2=t^2.
\tag{TCP9}
\]
All these requirements concern different physical edges or independent replicas. Thus the channel probability for one row is rho^2(t^2)^n=a_n. The two rows use disjoint edge lists and are independent conditional on eta=0. This proves the exact conditional law
\[
M_n\mid\{\eta=0\}\sim\operatorname{Binomial}(2,a_n),
\qquad Q_n=0\quad\hbox{on }\{\eta=0\}.
\tag{TCP10}
\]
This binomial statement is an analytic consequence of factorized parity-conditioned weights; no enumeration or sampling was used.

There can be no additional middle channel, since S_n has only the two disjoint rows and each row has only one K endpoint and one D_n endpoint. Combining TCP6--10 gives the complete joint information needed below:
\[
\begin{split}
{\bf P}(\mathcal E_n)&=\frac1{1+r_n},\\
{\bf P}(M_n=2)&=\frac{r_n+a_n^2}{1+r_n},\\
{\bf P}(\mathcal E_n,M_n=2)&=\frac{a_n^2}{1+r_n},\\
{\bf P}(\mathcal E_n^c)&=\frac{r_n}{1+r_n}.
\end{split}
\tag{TCP11}
\]
All conditioning events in this display have positive probability.

As a separate normalization check, H_n has partition (cosh beta)^(2n+4)(1+r_n), A_n and H_n minus K are forests with 2n+2 edges each, and S_n has 2n edges. Their hyperbolic factors cancel in the ABP ratio:
\[
p_{A_n}^{H_n}(K)=
\frac{Z_{A_n}Z_{H_n\setminus K}}{Z_{H_n}Z_{S_n}}
=\frac1{1+r_n},\qquad
L_{A_n}^{H_n}(K)=\log(1+r_n).
\tag{TCP12}
\]
The FBR direct-edge exponential is one because there is no K--D_n edge. This reuses ABP's credited one-cycle identity rather than claiming it as a new partition formula.

## 4. The vanishing successful atom and the sharp coefficient

TCP11 yields the exact conditional success probability
\[
\boxed{
{\bf P}(\mathcal E_n\mid M_n=2)
=\frac{a_n^2}{r_n+a_n^2}
=\frac{\rho^4t^{\,2n-4}}{1+\rho^4t^{\,2n-4}}
\longrightarrow0 .
}
\tag{TCP13}
\]
The limit uses only the fixed fact 0<t<1. It holds in particular at the original fixed beta_c. No value or numerical approximation of beta_c is used.

Consequently there is no constant epsilon>0, depending only on this fixed beta_c, such that
\[
{\bf P}_{H}^{\varnothing}\otimes{\bf P}_{A\setminus K}^{\varnothing}
(\mathcal E_{A,K}\mid M_K=2)\ge\epsilon
\tag{TCP14}
\]
for all finite induced cubic examples with the stated zero-direct-edge geometry and positive supported root set. These precise examples disprove TCP14. They do not disprove such an estimate restricted to a separately justified sector of the original full-box root-mass experiment.

Moreover,
\[
\frac{{\bf P}(\mathcal E_n^c)}
     {{\bf P}(M_n\ge2)}
=\frac{r_n}{r_n+a_n^2}
=\frac1{1+\rho^4t^{\,2n-4}}\longrightarrow1.
\tag{TCP15}
\]
Since M_n<=2, the existing inclusion E^c subset {M>=2} has coefficient one that is sharp uniformly over these fixed-coupling induced examples. For each c<1, its proposed replacement
P(E^c)<=c P(M>=2) fails for all sufficiently large n.

On the conditioning event M_n=2, the parity vector of the two rows is either (0,0) or (1,1), with probabilities given by TCP13 and its complement. Thus its Shannon entropy tends to zero while the mass of the designated successful atom (0,0) also tends to zero. This explicitly realizes the source-sensitive concern recorded in BPC: an entropy bound alone does not control the mass of the required parity atom.

At the same time,
\[
p_{A_n}^{H_n}(K)\longrightarrow1,\qquad
L_{A_n}^{H_n}(K)\longrightarrow0,\qquad
{\bf P}(M_n=2)\longrightarrow0 .
\tag{TCP16}
\]
Thus the dangerous conditional geometry has vanishing unconditional mass in this example. No actual cost divergence or failure of a positive unconditioned cost sector is inferred.

## 5. The two-path route and its unpaid completion step

For the zero-direct-edge BPC graph H^circ, let kappa_{K,D}(N) be the largest number of distinct occupied K--D paths whose internal vertices lie in the middle S and are pairwise disjoint. The terminal vertices in K and D may coincide between paths. Paths are stopped upon meeting a terminal set. Every distinct middle component touching both terminals supplies one such path, so
\[
Q_K\ge2\ \Longrightarrow\ M_K\ge2\
\Longrightarrow\ \kappa_{K,D}(N)\ge2 .
\tag{TCP17}
\]
This is only a deterministic consequence of the existing BPC argument. The event {kappa<=1} is decreasing under addition of occupied edges, whereas the number of touching middle components itself need not be monotone. Because kappa>=M, the no-two-path event is a subset of the already available M<=1 sufficient event in the same law; no stronger original-law success estimate has been obtained by this replacement.

In the family TCP1, a terminal path through a row is unique and complete precisely under that row's channel event, so kappa_{K,D_n}=M_n. The sharp coefficient conclusion TCP15 applies to this path-capacity event too.

The separately preserved VCB author raw, dc9eb89ceb7ef6aa2db2cb7670e6cfa1819c317d, proves an internal-endpoint-set comparison for one set-connection event. It reconstructs the relevant special case of DCLQ Lemma 3.2 by expanding the complete union of components meeting an endpoint set and applying GKS to the remaining vacuum partition ratio. It explicitly supplies no ordered-support coupling. Therefore its comparison cannot simply be applied to {kappa>=2}, despite the deterministic increasing character of that event.

A proposed upgrade of TCP17 to a bound under two full-domain vacua still requires a new multi-channel probability comparison in the actual law. Neither the present calculation nor the cited single-connection lemma proves or disproves that upgrade. The current route stops at this exact missing statement. The original full-box, fixed-outer-ratio positive probability remains unpaid.

## 6. Source and actual reading scope

All own repository paths below were fetched at the exact checkpoint in the header. Their complete main bodies were read, including definitions, proofs, source statements and limit boundaries. The old review is read as a source review, with no additional vote attached to the current manuscript.

| Source | Actual Git blob | Reading and use |
| --- | --- | --- |
| work/actual-boundary-parity-completion.md (ABP) | 7f303d950f1ecd71fd5c98deed030c4b63536941 | Complete body. ABP1--9 supplies the unequal-domain law and cost identity; ABP21 supplies the parity obstruction; ABP27--29 credits the earlier cycle/cactus calculation. No growing-window estimate is adopted. |
| work/review-actual-boundary-parity-completion.md | 1303afe15d7273e1197b728ab8da628c3087cd3c | Complete review read, including final binding. This is source intake, not a new review of ABP or a review of TCP. |
| work/boundary-cost-parity-clearance.md (BPC) | 74664fdf52d26d9f4e4049cb126aae1a5aaa6f11 | Complete body. BPC14--18 supplies the two-channel inclusion, BPC27 the one-square calibration, and Section 7 states the prior entropy/atom caveat. |
| work/fk-root-mass-boundary-remainder.md (FBR) | b2aac4ce2837e5819dd7662f3d374d09bf049031 | Complete body. FBR5 supplies the actual positive-support FK density and direct-edge factor. Its full-box mass target remains distinct. |
| work/fk-cut-edge-response-and-boundary-density.md (NBB) | a7c5b53b65038c8622b00f07b9a0700e39e3014c | Complete body. The original full-cube and full-lattice boundary definitions delimit the finite example's scope. No majorant divergence is used. |
| input/batch89-late-own88-intake.md | 5931fd0d081ba8c7a8c71ea6c8a1bd2d908e5af2 | Complete body. BPC/ABP common core is counted once, and the unadopted VCB mention prompted the separate actual-blob read. |
| output/batch89-report.md | b5e820f9d1dde359696109b52b7bdc2aa0c98fb6 | Complete body. Confirms remaining same-law and moving-window estimates; report labels are not proof authority. |
| VCB actual author raw | dc9eb89ceb7ef6aa2db2cb7670e6cfa1819c317d | Complete 378-LF raw read directly as an immutable Git blob. Its one-connection component proof was reconstructed for route diagnosis. It has no canonical path at the task checkpoint and is not adopted here as a reviewed theorem. |

Primary reading was deliberately bounded:

* Duminil-Copin--Lis--Qian, Conformal invariance of double random currents II: tightness and properties in the discrete, author PDF 23 November 2021, https://www.ihes.fr/~duminil/publi/2021XORII.pdf : full general-coupling setup, Lemma 3.2 statement and complete proof at extracted LF1090--1231. Its single-connection monotonicity is the source boundary in Section 5. No planar crossing theorem or three-dimensional annular estimate is adopted.
* Klausen, On monotonicity and couplings of random currents and the loop-O(1)-model, ALEA 19 (2022), https://alea.impa.br/articles/v19/19-07.pdf : definitions and monotonicity discussion, Section 4's Theorem 4.1 and complete proof, Corollaries 4.2--4.3, and Section 5 were read. Sampling a uniform even subgraph from a full double-current trace is a different experiment from conditioning TCP3 on M_n=2. No numerical counterexample from that paper is used.
* Hansen--Klausen, The End of the Double Random Current, arXiv:2607.07616v1, https://arxiv.org/html/2607.07616v1 : abstract/introduction, Theorem 1.1, Section 2.1 and Lemmas 2.2--2.5 were read for the stated full-double-current parity coupling and the one-endedness scope. Its percolating infinite-cluster theorem supplies no critical moving-window probability here. No full-paper review is claimed.

Root AGENTS.md was read in full at the task checkpoint: a25aef365903faa0f4faed1f8b6255385620b25d. AGENTS2 was not read. The latest ENTRY's leading original-target and continuation passages were read; no new full semantic reading of its long historical middle is claimed. All other units remained read-only.

## 7. Authorship and freeze boundary

batch90_boundary supplied the entire conditional sector derivation, the fixed-coupling induced example, the entropy and sharp-coefficient conclusions, and the two-path route diagnosis. Root requested the boundary investigation, located the historical VCB immutable identity, and requested that the completed failure calculation be preserved; no root proof step was used in TCP5--16. This is author work and awaits a complete independent nonauthor review. Prior source reviews supply no TCP review vote.

The proof is analytic: it uses parity on a cycle/tree, factorization of the actual factorial weights, elementary hyperbolic identities, and explicit limits at fixed beta_c. No simulation, finite-graph enumeration, symbolic mathematical checker, formal proof program or numerical beta_c fitting was performed. File and source hashes are identity operations only.

The manuscript establishes a finite conditional-law obstruction. It proves neither the desired original FK root-mass estimate nor its negation, and supplies no original positive Binder floor, fixed pure-power normalization, full-real-mesh limiting field, or full OS/Mobius covariance. The original task remains OPEN.

