# Killed source change and the critical extinction limit

Research date: 2026-10-08. Unit: Ising 3.3.1. Status: written proof for P22 review. This companion proves the critical fixed-scale passage for the two-colour source-response extinction identity. It does not prove a positive mean for the single-stop boundary prediction energy, a non-Gaussian scaling limit, or any of O1–O5.

The finite identity is developed in ns-two-color-source-extinction.md. Its hypotheses and its correction for a disconnected initial graph must be retained. Here the initial graphs are connected free nearest-neighbour boxes exhausting \(\mathbb Z^3\), with the exact critical coupling \(K=\beta_c\) and \(t=\tanh K\). No numerical approximation to \(\beta_c\) enters this proof.

## 1. Definition and existing critical input

For a graph \(H\), write \(g_H(S)=\langle\prod_{x\in S}\sigma_x\rangle_H\), with repeated marks cancelled modulo two, and \(g_H(\varnothing)=1\). In a finite graph this is \(Z_S(H)/Z_0(H)\), using the high-temperature parity partition functions. For nonnegative summable \(w\), put
\[
 W=\sum_xw_x,\qquad V_H(w)=\sum_{x,y}w_xw_y g_H(x\triangle y),\quad V=V_{\mathbb Z^3}(w)>0.
 \tag{KS1}
\]
In the original experiment, draw ordered marks \((a,b)\) with probability \(w_aw_b g_G(a\triangle b)/V_G(w)\), then draw independent odd-edge parities with sources \((a\triangle b,\varnothing)\). Run the deterministic original synchronous NS rule: choose its first charged vertex and first unread incident edge, reveal both colours, and stop as soon as both original residual source sets vanish. The marks are retained when \(a=b\). Denote the stopping time by \(\tau\), the queried set by \(F_k\), the remaining graph by \(H_k=G\setminus F_k\), and the two original residual sources by \(S_{j,k}\).

On an original feasible history define
\[
 R_k^{(j)}=\sum_{x,y}w_xw_y
 \frac{g_{H_k}(S_{j,k}\triangle x\triangle y)}{g_{H_k}(S_{j,k})}.
 \tag{KS2}
\]
All summands are nonnegative. For finite targets the sum is finite; for summable targets it is bounded at each such history by \(W^2/g_{H_k}(S_{j,k})<\infty\). At the original stop both responses equal \(V_{H_\tau}(w)\). Let \(d_{j,k}=R_k^{(j)}-\mathbb E(R_{k+1}^{(j)}\mid\mathcal F_k)\ge0\) for \(k<\tau\), and let \(A_j=\sum_{k<\tau}d_{j,k}\). The finite companion proves this nonnegative extinction formula by the two-branch partition recurrence, including branches with a zero original normalizer. A change of source is not automatically a martingale.

The critical input is already proved and attributed in [critical-rooted-exhaustion.md](../../../../minimum-lift-source-budget/review/preparation/source-copies/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/critical-rooted-exhaustion.md), especially §§1, 3–4. Its external input is ADS, *Random Currents and Continuity of Ising Model's Spontaneous Magnetization*, [arXiv:1311.1937v3](https://arxiv.org/html/1311.1937v3): Corollaries 1.4–1.5 give critical continuity for the present nearest-neighbour model; Proposition B.1 and the stated long-range-order implication give uniqueness and vanishing long-range order; Theorems 2.3 and 3.1 give the local free/plus current laws and nonpercolation of their sum. The measure displayed in Theorem 3.1 is free times plus. The existing local spin-to-current argument uses equality of the critical spin states to pass to two free currents. These are established inputs, not new P22 results.

Fresh P22 source checking covered those named ADS statements and adjoining proof passages, and the entire local critical-rooted note. It did not reprove or newly review the whole ADS paper. The finite-path parity tilt below is already formula (5) of that local note; its extension from two sources to an arbitrary fixed finite even source set is spelled out only because a changed source in the first colour can contain four marks.

## 2. Fixed even sources and finite perturbations

Let \(S\) be a fixed finite even subset of the lattice. Choose a fixed finite edge set \(\Gamma\) with \(\partial\Gamma=S\), for example the symmetric difference of paths pairing the elements of \(S\). If \(\xi\) has the sourceless odd law, put
\[
 T_\Gamma(\xi)=\prod_{e\in\Gamma}t_e^{1-2\xi_e}.
\]
Parity toggling is a bijection in every free box containing \(\Gamma\), so
\[
 \mathbb E_0 T_\Gamma=g_G(S),\qquad
 \mathbb E_S f(\eta)=
 \frac{\mathbb E_0[T_\Gamma(\xi)f(\xi\triangle\Gamma)]}{g_G(S)}.
 \tag{KS3}
\]
The density is bounded above and below for this fixed \(\Gamma\). Cylinder convergence follows from the local spin/parity identity; passing first for cylinders and then by equality of probability measures proves (KS3) in infinite volume. In particular \(g_G(S)\ge\prod_{e\in\Gamma}t_e>0\). The constants can grow exponentially in \(|\Gamma|\); there is no source-scale uniformity.

For two prescribed finite even source sets, apply these bounded tilts independently to two sourceless parities and use the same independent Bernoulli \(t_e^2\) decoration on all edges. The union of the two parities and that decoration is the full two-current support. The critical sourceless union has only finite components almost surely. Tilting preserves this event, and toggling the finite set \(\Gamma_1\cup\Gamma_2\) changes only finitely many edges. In a locally finite graph this joins only finitely many formerly finite components. Consequently **all components of the two-current support, and of its odd subgraph, remain finite for every fixed finite choice of sources**. No moment of their size or radius is inferred.

There is also a harmless finite graph perturbation used below. For a fixed finite queried edge set \(F\), the critical free spin law on \(H=\mathbb Z^3\setminus F\) is the original law tilted by
\(\exp[-K\sum_{e=uv\in F}\sigma_u\sigma_v]\), with its exact finite positive normalizer. This bounded positive density gives the unique limit of the corresponding free boxes. Uniqueness follows also by applying the inverse local tilt to any Gibbs state on \(H\). Thus every \(g_H(S)\) is a well-defined free correlation and is the actual outer-box limit.

For finite \(S\), \(g_H(S)>0\) exactly when every connected component of \(H\) contains an even number of its marks. In the feasible case pair its marks inside each component and use finitely many connecting paths in (KS3). In the infeasible case independent zero-field spin-flip symmetry of that component makes the expectation zero. For a fixed \(F,S\), the same feasibility statement eventually holds in all sufficiently large free boxes: the finitely many chosen connecting paths suffice, and a disconnection present in \(H\) cannot disappear in a subgraph.

## 3. The killed changed-source experiment

Fix four marks \(a,b,x,y\). The original initial graph is connected, so \(g_G(a\triangle b)>0\), including repeated marks. For colour \(j=1\) use the actual changed-source law
\[
 \widehat P^{(1)}_{abxy}=P^{a\triangle b\triangle x\triangle y,\varnothing};
 \qquad
 \widehat P^{(2)}_{abxy}=P^{a\triangle b,x\triangle y}.
 \tag{KS4}
\]
The two parities are still independent with the indicated sources. The deterministic algorithm is still driven by the **original** charges initialized at \((a\triangle b,\varnothing)\), not by the changed-source charges. On a reveal that would give a zero original residual normalizer in either colour, kill the experiment immediately. On a feasible reveal update the original charges, continue by the same query rule, and stop normally if both original charges vanish. Only one colour has changed law; the other cannot select an infeasible original branch with positive probability. Call the lifetime, ending either by killing or by the original stop, \(\widehat\tau\).

**Lemma KS-A.** For the infinite critical changed-source laws in (KS4), \(\widehat\tau<\infty\) almost surely.

**Proof.** Let \(C\) be the union of the complete odd-union components touching the original marks \(a,b\), retaining singleton seeds. This is a finite set almost surely by §2. Inductively, every vertex carrying an original residual charge belongs to the explored odd core rooted at these original marks. Revealing an odd edge of either colour attaches its other endpoint to that same core; revealing two zero parities creates no new charge. Therefore every queried edge is incident to \(C\), even under the changed-source law. There are only finitely many such edges. At a feasible history a charged vertex must have an unread incident edge, since an isolated odd source would make its residual normalizer zero. Thus an infinite feasible run without an original stop would require infinitely many distinct edges incident to \(C\), a contradiction. The run must stop or be killed. This argument supplies no bound on \(\mathbb E\widehat\tau\). QED.

For fixed \(a,b\) and a fixed number \(n\) of queries there are only finitely many possible histories: all queried vertices lie within a bounded graph-distance neighbourhood of those marks. The graph feasibility of every such fixed prefix eventually stabilizes under outer exhaustion by §2. Its revealed-parity probabilities are cylinder probabilities. Hence its original and killed changed-source probabilities have their exact infinite-volume limits. This justifies using the same finite-prefix cancellation below in infinite volume; no convergence of a global conditional law is assumed.

## 4. Cancellation of the response tail

Let \(E_n\) in the changed-source experiment mean that the original rule is alive and has not normally stopped after the first \(n\) queries. On a fixed feasible nonterminal original prefix, cancel its two residual partition factors against the denominator and numerator in (KS2). The unchanged colour cancels entirely. The result, first in a finite box, is
\[
 \mathbb E_{P^{ab,0}}[\mathbf1_{\{\tau>n\}}R_n^{(j)}]
 =\sum_{x,y}w_xw_y c_j(a,b;x,y)\,
       \widehat P^{(j)}_{abxy}(E_n),
 \tag{KS5}
\]
where
\[
 c_1=\frac{g_G(a\triangle b\triangle x\triangle y)}{g_G(a\triangle b)},
 \qquad c_2=g_G(x\triangle y).
 \tag{KS6}
\]
Summing over the finitely many allowed prefixes proves (KS5); histories that would have zero original probability are precisely removed by the killing rule. Normalizing the changed law without this removal would give a wrong identity. The repeated case \(x=y\) simply has no source change, and \(a=b\) normally stops at time zero. By the finite-prefix convergence just proved, (KS5) also holds at criticality for finite target support.

For fixed marks, Lemma KS-A gives \(\widehat P(E_n)\downarrow0\). For a fixed finite target support, (KS5) therefore tends to zero. For summable target weights the same conclusion follows by dominated summation, since \(0\le c_1\le1/g_G(a\triangle b)\), \(0\le c_2\le1\), and \(W<\infty\). Thus
\[
 \lim_{n\to\infty}
 \mathbb E_{P^{ab,0}}[\mathbf1_{\{\tau>n\}}R_n^{(j)}]=0.
 \tag{KS7}
\]
This is a tail estimate proved from a killed source change. It does not assume uniform integrability of an unbounded stopped response, and it does not assume a finite expected number of queries.

For \(\tau\wedge n\), the finite-prefix drift decomposition is
\[
 \mathbb E R_0^{(j)}=
 \mathbb E[\mathbf1_{\{\tau\le n\}}V_{H_\tau}(w)]
 +\mathbb E[\mathbf1_{\{\tau>n\}}R_n^{(j)}]
 +\mathbb E\sum_{k<\tau\wedge n}d_{j,k}.
 \tag{KS8}
\]
The first term is bounded by \(W^2\) and converges to \(\mathbb E V_{H_\tau}(w)\). The second tends to zero by (KS7). The third increases to \(\mathbb E A_j\). Consequently
\[
 \boxed{\mathbb E A_j=\mathbb E R_0^{(j)}-\mathbb E V_{H_\tau}(w).}
 \tag{KS9}
\]
In particular \(A_j\) is integrable. The conclusion rules out loss of expected response to arbitrarily late queries for these fixed-scale critical laws.

## 5. Source averaging and the full fixed Gaussian window

Source-average (KS5) by multiplying by \(w_aw_b g_G(a\triangle b)/V\). The resulting weights for the two changed-source laws are respectively
\[
 \frac{w_aw_bw_xw_y}{V}\,g_G(a\triangle b\triangle x\triangle y),\qquad
 \frac{w_aw_bw_xw_y}{V}\,g_G(a\triangle b)g_G(x\triangle y).
 \tag{KS10}
\]
Their total masses are \(\langle M_w^4\rangle/V\) and \(V\), where \(M_w=\sum_xw_x\sigma_x\). Both are finite at every fixed summable \(w\), bounded by \(W^4/V\). Countable dominated summation and Lemma KS-A prove the averaged version of (KS7), including arbitrary positions and repeated marks. No source-dependent inverse \(g_G(a,b)\) remains in (KS10).

The connected initial graph is essential to this cancellation over all original pairs. If the initial graph is disconnected, pairs with \(g_G(a,b)=0\) carry zero original mass even though the first changed-source normalizer may be positive. The finite companion's initial missing-mass correction must then be included. Every initial critical free box and \(\mathbb Z^3\) here is connected, so that correction is zero. The terminal residual graph may be disconnected; feasibility and the bridge formulas retain all its components.

Define the actual fourth defect and the query-deletion fraction by
\[
 \delta=\frac{3V^2-\langle M_w^4\rangle}{2V^2},\qquad
 \ell=1-\frac{V_{H_\tau}(w)}V.
\]
Combining (KS9)–(KS10) yields the exact critical identities
\[
 \boxed{\frac{\mathbb E_\mu A_1}{V}=2-2\delta+\mathbb E_\mu\ell,
 \qquad \frac{\mathbb E_\mu A_2}{V}=\mathbb E_\mu\ell.}
 \tag{KS11}
\]
In particular \(\mathbb E(A_1-A_2)/V=2(1-\delta)\). The previously established single-stop budget gives \(0\le\mathbb E\ell\le\delta\). These statements use the original single NS law, not a new independent pairing, a law biased by a large response, or a conditioned favourable event.

The thermodynamic limit of these expectations is also genuine. For fixed finite source support, the original completed records have total-variation convergence by the complete finite rooted-component argument of the existing critical-rooted note. For each fixed completed record, its finitely deleted graph correlations converge by the local tilt in §2; \(0\le V_{H_\tau}(w)\le W^2\). Thus \(\mathbb E V_{H_\tau}(w)\) converges. The initial second and fourth moments converge directly, and (KS9) identifies the resulting limits of \(\mathbb E A_j\) with the actual infinite-volume cumulative drifts. Bounded cylinder convergence alone would not establish this last identification; the killed-tail argument supplies it.

For the intended window \(w_L(x)=\exp[-|x|^2/(2L^2)]\), each fixed real \(L>0\) gives \(w_L\in\ell^1\). First use finitely supported truncations. Their mark tails are uniformly controlled by \(w_aw_b/V\), their spin moments by \(W^4\), and the weights in (KS10) by the summable fourfold product. This removes the truncation at fixed \(L\) without a subsequence. The proper order is fixed marks and targets, free outer-box limit, full \(\ell^1\) window at fixed \(L\), and only then a possible growing \(L\) study. No error estimate uniform in growing \(L\), growing mark separation, or a prescribed ratio of outer-box size to \(L\) has been proved.

## 6. Bridge comparison and the remaining boundary

The finite bridge source-response formula is local in the queried history and uses feasible residual correlations on the two components left by that remaining-graph bridge. All those correlations have the fixed-record limits from §2. For a fixed prefix, bridge/nonbridge status also stabilizes in large free boxes: a nonbridge has a finite alternate path, whereas a bridge remains disconnected in every subgraph. Thus the same two-colour formula and its nonnegative comparisons hold at the actual infinite critical histories. Nonnegative summation, followed by (KS11), extends the companion's weighted unmatched-bridge bound and its ordinary deletion-response decomposition to every fixed summable window.

The bridge is an edge of the **remaining deterministic graph**, not a bridge of the sampled full two-current support or a pivotal Bernoulli padding edge. Equality of the two residual source sets after anchoring on the two sides is a concrete condition for comparison. It is not automatic on a tree, and failure of that equality does not by itself mean a geometrically branching or macroscopically complex core.

These identities still do not give a scale-uniform positive \(\mathbb E_\mu q_\beta\) for the active-boundary prediction energy of single-stop-prediction-budget.md. In particular a large normalized expected first-colour budget is compatible with exponential source-normalizer amplification and a small boundary energy; the finite companion supplies an all-size long-path calibration. An additional three-dimensional estimate must control that amplification in a way that pays for the actual boundary prediction or for the actual query variance loss. The finite-source tilt, killed lifetime, and no-loss identity provide no such uniform comparison. Pure-power normalization, full scaling convergence, non-Gaussianity, scalar OS reconstruction, and Möbius covariance remain open.

## 7. Attribution and review scope

P22 root derived this critical killed-prefix passage and the source-averaged tail argument. The retention contributor independently identified a related killed-source interpretation while deriving the finite extinction identity, its bridge factorization, its second-colour deletion balance, and its long-path calibration. The fixed-path tilt, double-even support representation, and complete fixed-root total-variation argument are credited to the existing critical-rooted note and its stated external ADS input. No novelty claim is made for those inherited mechanisms. A separate nonauthor review must bind the finalized finite note and this companion; formal verification or a whole-literature novelty review is not claimed.
