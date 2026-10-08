# Four-charge flow: current identity and quantitative consequence

Research date: 2026-10-08. This note gives the complete finite coupling behind [four-charge-flow.md](../work/four-charge-flow.md), its critical internal-record passage, and the specific geometric limitation of a proposed skeleton reflection estimate. All four nonnegative source weights have pairwise disjoint supports and remain fixed and independently summed. Thus every positively weighted marked tuple in the flow/current coupling has four distinct vertices; general repeated-charge statements belong to the separate screening note. The response screen is coordinated reuse of [clock-flow-screening.md](clock-flow-screening.md), not a new signed higher-energy theorem.

## Exact positive expansion

Let \(G=(V,E)\) be a finite free zero-field graph with \(J_e\ge0\). Use the normalized Ising partition function \(Z_G=2^{-|V|}\sum_\sigma e^{\sum_eJ_e\sigma_e}\), equal to the sourceless current sum. The exact two-replica clock law has angles in \(\{0,\pi/2,\pi,3\pi/2\}\), partition function \(Z_G^2\), and exponent \(2\sum_eJ_e\cos(\theta_u-\theta_v)\).

Orient the edges and take four distinct marked vertices, with \(p=\sum_{i=1}^4\mathbf1_{x_i}\). Expanding
\[
e^{2J_e\cos(\theta_u-\theta_v)}
=\sum_{n_e^+,n_e^-\ge0}
\frac{J_e^{n_e^++n_e^-}}{n_e^+!n_e^-!}
e^{i(n_e^+-n_e^-)(\theta_u-\theta_v)}
\tag{1}
\]
and using character orthogonality gives the positive charged sum
\[
\mathcal W_p(G)=
\sum_{\operatorname{div}(n^+-n^-)=-p\ (4)}
\prod_e\frac{J_e^{n_e^++n_e^-}}{n_e^+!n_e^-!}.
\tag{2}
\]
Flow reversal makes the sums for \(p\) and \(-p\) equal. The established clock identity therefore says
\[
\frac{\mathcal W_p(G)}{\mathcal W_0(G)}
=\left\langle\cos\Bigl(\sum_i\theta_{x_i}\Bigr)\right\rangle^{\rm clk}
=\frac{Q_G(x_1,x_2,x_3,x_4)}2,
\qquad \mathcal W_0(G)=Z_G^2.
\tag{3}
\]
Charge conservation on a support component forces it to contain zero or four of the four marks. Whenever the charged normalizer is positive, the resulting flow law thus has one component containing all sources. The unnormalized identities remain valid when that normalizer vanishes.

## Coefficientwise current coupling

Fix an undirected total multiplicity \(k=(k_e)\), replace each edge by \(k_e\) labeled copies, and put \(M=\sum_ek_e\). Let \(c(k)\) be the number of components of this multigraph, with all isolated vertices included. Choose a reference orientation for every copy, and let \(d^0\) be its integer divergence.

Reversing copies indicated by \(b\in\mathbb F_2^M\) changes divergence by twice the oriented incidence of those copies. Reduction modulo four gives a binary incidence equation
\[
Ab=(d^0+p)/2\pmod2.
\tag{4}
\]
Its right side is integral precisely when \(\deg_k(v)\equiv p(v)\pmod2\), or \(\partial k=\{x_1,x_2,x_3,x_4\}\). On each multigraph component \(C\), the binary incidence image consists of vectors of even coordinate sum. Since the reference divergence sums to zero on \(C\), compatibility of (4) is exactly
\[
\sum_{v\in C}(d_v^0+p_v)/2
=|C\cap\{x_1,x_2,x_3,x_4\}|/2
\equiv0\pmod2.
\tag{5}
\]
Thus it holds precisely when all four marks lie in one support component. In that case \(A\) has rank \(|V|-c(k)\), and there are
\[
2^{M-|V|+c(k)}
\tag{6}
\]
admissible labeled orientations.

The same incidence matrix counts two current colors. For sources \((S,\varnothing)\), \(S=\{x_1,x_2,x_3,x_4\}\), the red-copy indicators satisfy \(Ac=\mathbf1_S\). For pair sources \((\{x_1,x_2\},\{x_3,x_4\})\), they satisfy \(Ac=\mathbf1_{\{x_1,x_2\}}\). On the all-four-connected event, both equations are compatible and have the same number (6) of solutions. The total multiplicity parity already ensures the required blue sources.

Every labeled orientation or coloring contributes \(\prod_eJ_e^{k_e}/k_e!\). Grouping identical edge counts therefore proves the exact coefficient identity
\[
\boxed{
\begin{aligned}
&\sum_{\substack{n^++n^-=k\\\operatorname{div}(n^+-n^-)=-p\ (4)}}
\prod_e\frac{J_e^{k_e}}{n_e^+!n_e^-!}\\
&\quad=\mathbf1_{\{S\text{ joined in }\operatorname{supp}k\}}
\sum_{\substack{n_1+n_2=k\\\partial n_1=S,\ \partial n_2=\varnothing}}
w(n_1)w(n_2),
\end{aligned}
}
\tag{7}
\]
and the same identity with the two original pair-source sets. An explicit coupling is obtained by translating the affine solution space of (4) to either coloring solution space; it preserves every \(k_e\), not just the component partition.

For \(p=0\), compatibility simply says \(\partial k=\varnothing\); the same count reproduces the sum of two vacuum currents. This also verifies the vacuum normalization in (3) directly. Summing (7) against the original \(\prod_iw_i(x_i)\) proves joint equality of endpoints and the whole total-multiplicity array with the original current mixture conditioned on joining. No source-pair covariance or rare-event normalizer has been dropped; both unnormalized sums equal \(D_GZ_G^2/2\).

## Residue skeleton and independent decoration

Put \(r_e=n_e^+-n_e^-\pmod4\). The exact edge sums at fixed residue are
\[
\begin{aligned}
c_0(J)&=\cosh^2J,&
c_1(J)=c_3(J)&=\sinh J\cosh J,&
c_2(J)&=\sinh^2J.
\end{aligned}
\tag{8}
\]
These follow either from (1) and the four-point Fourier transform, or directly from \(e^{2J\cos\delta}=\cosh^2J[1+t(e^{i\delta}+e^{-i\delta})+t^2e^{2i\delta}]\), with \(t=\tanh J\). After the common edge factors are removed, the residue-flow law has weight \(\prod_et_e^{h(r_e)}\), with \(h=(0,1,2,1)\), and divergence \(-p\).

Conditional on all residues, the magnitude sums factor independently over edges. Nonzero residues force a nonempty edge. For residue zero, the empty edge has weight one and the total edge partition sum is \(c_0(J_e)\). Hence
\[
\mathbb P(k_e>0\mid r_e=0)
=1-\cosh(J_e)^{-2}=t_e^2.
\tag{9}
\]
Equivalently, take an independent Bernoulli field with probabilities \(t_e^2\) on every edge and add it to the nonzero-residue graph. Edges already present ignore their Bernoulli value. The resulting graph is exactly the full total-current support under (7).

All four marks lie in one nonzero-residue component \(K_{\rm sk}\), and \(K_{\rm sk}\subseteq K\), the full source component. This inclusion can be strict: a source-free bridge can have \(n^+=n^-=1\), so it belongs to the full support but has residue zero. More generally, a support bridge splitting off \(m\) marks has residue \(\pm m\pmod4\). Thus every bridge in \(K_{\rm sk}\) separates the sources nontrivially; a bridge separating two marks from two has residue \(2\). This does not forbid source-free cycles attached to the skeleton.

The independent decoration in (9) is conditional on the entire residue field in the finite graph. Conditioning instead on the final filled component changes that law. In particular, one cannot fill only \(K_{\rm sk}\) and discard the exterior vacuum residue components: independent edges can attach those components as well.

## Actual critical internal-flow law

Let \(a_{\mathbf w}(K)\) be the intrinsic connected two-current activity, including its factor two, in [current-separator-clearing.md](../work/current-separator-clearing.md#collision-component-measure). Let \(\Phi_{\mathbf w}(K)\) be the corresponding intrinsic charged-flow sum, requiring its full total-count support to be connected on all of \(K\). The coefficient identity gives
\[
\Phi_{\mathbf w}(K)=a_{\mathbf w}(K)/2.
\tag{10}
\]
Whenever \(D_G>0\), factoring the vacuum flow in the complement yields exactly
\[
\mathbb P(K)
=\frac{a_{\mathbf w}(K)Z_{G\setminus K}^2}{D_GZ_G^2}
=\nu_{\mathbf w,G}(K).
\tag{11}
\]

Given a finite \(K\) with positive activity, normalize the intrinsic endpoint-and-directed-flow weights by \(\Phi_{\mathbf w}(K)\). This defines a probability kernel depending only on \(K\), the original weights, and the couplings internal to \(K\). It does not depend on the outer free box. The [proved total-variation convergence of component sets](../work/collision-component-escape.md#a-critical-component-set-law) therefore lifts through this fixed kernel. It gives an actual critical probability law for the joint record
\[
(K,x_1,x_2,x_3,x_4,(n^+,n^-)_{E(K)},K_{\rm sk}).
\tag{12}
\]
The probabilities of bounded events of this record converge in total variation at each fixed source scale. The construction neither needs nor asserts convergence of a global infinite exterior flow. It does not assert Bernoulli independence after conditioning on \(K\).

## Positive spatial response

The finite [clock-flow screening theorem](clock-flow-screening.md) and its [written review](clock-flow-screening-review.md) supply
\[
0\le\partial_e\log D_J
\le2(\coth J_e-G_J(e))\pi_e^{\rm sk},
\quad
\pi_e^{\rm sk}=\mathbb P(e\text{ carries nonzero residue in }K_{\rm sk}),
\tag{13}
\]
for \(D_J>0\), \(J_e>0\). This probability uses the exact four-source mixture of (7).

The cancellation can be checked directly. Let \(a_e=\mathbb E_0h(r_e)=2t_e(G_J(e)-t_e)/(1-t_e^2)\). Conditional on \(K_{\rm sk}\), the exterior residue flow is a vacuum flow in the induced complement. For an exterior edge, its mean degree is at most \(a_e\), by GKS in this formula. Crossing edges have degree zero; an internal active edge has degree at most two. Thus
\[
\mathbb E_ph(r_e)-a_e\le(2-a_e)\pi_e^{\rm sk}.
\]
The exact logarithmic derivative is \((1-t_e^2)[\mathbb E_ph(r_e)-a_e]/t_e\), and its coefficient becomes \(2(\coth J_e-G_J(e))\). Positive clock covariance supplies the lower bound. The source mixture averages these statements without an additional source-count factor.

The lift (12) passes the right side of (13) to the critical state; local spin-moment convergence passes its derivative and coefficient. Combining it with the factor-four occupation upper bound proves the canonical inverse-square response estimate. Enlarge the fixed infrared constant once so that \(G(x,y)\le K_{\rm IR}/(1+|x-y|_\infty)\) at all distances. For a point \(z\) at distance \(d\) from every positive source weight,
\[
\begin{aligned}
D_R\nu_R(z\in K)
\le\sum_iF_i(z)q_i(z)
\le4[F_1(z)F_2(z)C_{34}+F_3(z)F_4(z)C_{12}]\\
\le\frac{4K_{\rm IR}^2}{(1+d)^2}
[W_1W_2C_{34}+W_3W_4C_{12}].
\end{aligned}
\tag{14}
\]
Each bracketed term is at most \(D_R/(2m_R^2)\), by the retained-pair source-star bounds. Hence
\[
\nu_R(z\in K)\le
\min\{1,4K_{\rm IR}^2/[m_R^2(1+d)^2]\}.
\tag{15}
\]
No amplitude of \(D_R\) is assumed. Since an active skeleton edge has both endpoints in \(K\), (13) and (15) give the canonical response bound and its uniform vanishing at distances at least \(R^2/\log R\).

There is an independent algebraic check of the distance power. In a positive background,
\[
\partial_eD_R
=-\operatorname{Cov}(M_1M_2M_3M_4,E_e)
+\sum_{ij\mid k\ell}
[C_{ij}\operatorname{Cov}(M_kM_\ell,E_e)
+C_{k\ell}\operatorname{Cov}(M_iM_j,E_e)].
\tag{16}
\]
The first covariance is nonnegative by GKS. The coefficient-one energy product bound controls each remaining covariance by \(F_i(u)F_j(v)+F_i(v)F_j(u)\). Infrared decay and the same six retained-pair source-star bounds give \(0\le\partial_e\log D_R\le6K_{\rm IR}^2/[m_R^2(1+d_R(e))^2]\). This confirms the inverse-square decay directly. The separate information in (13) is its sharp coefficient and the actual active-skeleton probability.

## Cycles carrying residue two

Fix a simple cycle \(\gamma\). On the event \(r_e=2\) for every \(e\in\gamma\), replace those residues by zero. Each cycle vertex has two incident erased values; because \(-2\equiv2\pmod4\), their divergence contribution sums to zero regardless of the chosen edge orientations. The map preserves the charge vector, leaves all other residues and source positions unchanged, and is injective for this fixed cycle. Its weight ratio is \(\prod_{e\in\gamma}t_e^2\). Therefore
\[
\mathbb P_p(r_e=2\ \forall e\in\gamma)
\le\prod_{e\in\gamma}t_e^2.
\tag{17}
\]
This argument is unaffected by a small charged partition function: the transformed weights are summed in that same partition function. It is also uniform under the original endpoint mixture.

For cubic critical couplings, GKS comparison with a square-lattice plane gives \(\beta_c(\mathbb Z^3)\le\beta_c(\mathbb Z^2)\). The exact square-lattice value \(\beta_c(\mathbb Z^2)=\tfrac12\log(1+\sqrt2)\) is recorded in [Duminil-Copin–Lis–Qian, Section 1.2, printed page 3](https://www.ihes.fr/~duminil/publi/2021XORII.pdf#page=3). Thus \(\rho=5\tanh^2\beta_c\le15-10\sqrt2<1\). Counting cycles through a fixed vertex by nonbacktracking paths gives
\[
\sum_{m\ge\ell}6\cdot5^{m-1}\tanh^{2m}\beta_c
\le\frac{6}{5(1-\rho)}\rho^\ell.
\tag{18}
\]
The same bound applies when the cycle must belong to \(K_{\rm sk}\). The critical internal-record limit first passes a finite union of prescribed-cycle events, and monotone convergence then permits all cycles.

For the global statement, on \(K\subseteq\Lambda_{R^5}\) every skeleton cycle has a vertex in that cube, which has at most \(CR^{15}\) vertices. Use (18) with \(\ell=\lceil A\log R\rceil\), where \(A>16/|\log\rho|\), and add the known escape probability \(CR^4/R^5\). This proves
\[
\mathbb P_R(\text{some all-}2\text{ cycle in }K_{\rm sk}
\text{ has length at least }A\log R)\le C/R.
\tag{19}
\]
Only the indicated residue type is controlled. Long cycles with odd residues are not bounded by this erasure argument.

## Two-arm reflection limitation

The absence of source-free skeleton bridges prompted a new test of the square-root screen \(H_{4,\rm sk}^2\le C Q_{\rm left}Q_{\rm split}\). The previous dangling-stem example does not address this skeleton: that stem has zero residue. A genuine cycle example does refute the proposed general reflected-graph estimate.

Take four source arms of length \(r\) from a hub \(h\), ending at \(a,b,c,d\), with all couplings equal to fixed \(K>0\). Connect \(a\) to a reflection-fixed vertex \(v\) by two internally disjoint paths of length \(L\), and reflect the complete construction across \(v\). Put \(s=\tanh K\), \(t=s^r\), and \(x=s^L\). The left and right two-path blocks are cycles. For the original four left charges, each cycle is a vacuum block attached at one vertex; its circulation weights are \((1,x^2,x^4,x^2)\). Thus
\[
h_*:=\mathbb P_p(v\in K_{\rm sk})
=\frac{2x^2+x^4}{(1+x^2)^2},
\qquad Q_{\rm left}=2t^4.
\tag{20}
\]
The ordinary Ising endpoint correlation across one two-path block is \(g=2x/(1+x^2)\). Integrating each block produces that effective two-terminal correlation. The split marks \(a,b,\theta c,\theta d\) therefore have
\[
Q_{\rm split}=2t^6g^4,
\qquad H_{4,\rm sk}=Q_{\rm left}h_*.
\]
Consequently
\[
\frac{H_{4,\rm sk}^2}{Q_{\rm left}Q_{\rm split}}
=\left(\frac{h_*}{tg^2}\right)^2
=\left(\frac{2+x^2}{4t}\right)^2
\longrightarrow\infty\quad(r\to\infty).
\tag{21}
\]
The excursion uses two edge-disjoint nonzero-residue arms. Thus this topological fact alone supplies no universal constant in the proposed square-root inequality. It is a finite reflected-graph limitation, not an example in the full homogeneous critical cubic lattice. The cycle's couplings have zero derivative of the original left deficit, illustrating that skeleton contact and actual response need not be comparable from below.

## Verification

The labeled-count coupling and residue decoration were independently reconstructed by the source-geometry and finite-clock branches. The active-edge response lemma has the separate written audit linked above. The research lead independently read both complete manuscripts, reconstructed every new step, and passed the coupling, critical lift, inverse-square response, cycle estimates, and two-arm reflection calibration. The [research-lead audit](four-charge-flow-review.md) records that completed review and its attribution. No numerical experiment, new source choice, global infinite-flow premise, navigation edit, or commit is used.
