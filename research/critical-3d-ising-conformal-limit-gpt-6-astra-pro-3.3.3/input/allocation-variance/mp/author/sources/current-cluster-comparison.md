# The common even mode is not the current augmentation correction

Unit: Ising 3.3.6. Research date: 2026-10-09.

## Result and precise boundary

The complete sourced-plus-vacuum current cluster and the original two-source fourth-deficit event admit exact comparisons with every physical partition factor retained. Their positive augmentation correction does not control the common even allocation variance.

On a free homogeneous path with \(L\ge1\) edges, put weight one on each endpoint and zero on every internal vertex. Fix any physical coupling \(J>0\), and write

\[
t=\tanh J,\qquad T=t^L,\qquad
p=\frac{1+t^2}{2},\qquad v=\frac{t^2}{p}.
\]

Let \(\delta\) be the original normalized fourth deficit, \(A\) the collision probability of two independent complete sourced-plus-vacuum marked clusters with the original same-source endpoint law, and \(\mathcal C=A-\delta\). Let \(m\) be the original common even allocation density. Then

\[
\boxed{
\begin{aligned}
\delta&=\frac{1+3T}{2(1+T)},\\
A&=\delta+\frac{L(1-t^2)T^2}{2(1+T)^2},\\
\operatorname{Var}(m)&=\frac{v^L-T^2}{(1+T)^2}.
\end{aligned}}
\tag{NC1}
\]

Consequently

\[
\boxed{
\frac{\operatorname{Var}(m)}{A-\delta}
=
\frac{2[p^{-L}-1]}{L(1-t^2)}
\longrightarrow\infty
\quad\text{at every fixed }0<t<1.
}
\tag{NC2}
\]

Thus no finite universal constant \(K\) can make

\[
\operatorname{Var}(m)\le K(A-\delta)
\]

hold for every such actual same-source Ising experiment. The failure already occurs on induced paths at any prescribed positive finite edge coupling.

For the three-vertex path, \(L=2,t=1/2\), every quantity is rational:

\[
\boxed{
\delta=\frac7{10},\quad
A=\frac{73}{100},\quad
A-\delta=\frac3{100},\quad
\operatorname{Var}(m)=\frac{39}{625},
}
\tag{NC3}
\]

and

\[
\operatorname{Var}(m)-2(A-\delta)=\frac3{1250}>0.
\]

The long-path limit has \(\delta\to1/2\), \(A\to1/2\), and \(\operatorname{Var}(m)\to0\). It does not refute either \(\operatorname{Var}(m)\le K\delta\) or \(\operatorname{Var}(m)\le KA\). No claim concerning the full critical cubic Gibbs state is made.

The general finite coloring calculation below also identifies exactly where the two current quantities separate: the opposite-color overlap of component likelihoods is the retained deletion partition ratio, while the common even variance additionally contains a same-color overlap kernel.

## 1. Original source and the two current experiments

Let \(G=(V,E)\) be a finite free zero-field ferromagnet, with the original couplings \(J_e\ge0\). For a nonzero nonnegative source \(w\), write

\[
X=\sum_xw_x\sigma_x,\qquad
C=\langle X^2\rangle_G,\qquad
\delta=\frac{3C^2-\langle X^4\rangle_G}{2C^2}.
\tag{NC4}
\]

For an independent physical replica \(Y\), put \(P=(X+Y)/2\), \(Q=(X-Y)/2\), \(q_x=\sigma_x\tau_x\), and let \(\mu_G\) be the actual law of \(q\). The source densities are

\[
f=\frac{2\mathbb E(P^2\mid q)}C,\qquad
g=\frac{2\mathbb E(Q^2\mid q)}C,\qquad
m=\frac{f+g}{2}.
\]

They satisfy the original finite identities

\[
\mathbb E_\mu f=\mathbb E_\mu g=\mathbb E_\mu m=1,\qquad
1-\mathbb E_\mu(fg)=\delta,\qquad
\operatorname{Var}_\mu(f)=\delta+2\operatorname{Var}_\mu(m).
\tag{NC5}
\]

Use factorial current weights

\[
\mathsf w_J(n)=\prod_e\frac{J_e^{n_e}}{n_e!},
\qquad
\mathcal Z_B(G)=\sum_{\partial n=B}\mathsf w_J(n).
\]

For each ordered pair of formal marks,

\[
\pi(a,b)=\frac{w_aw_bG(a,b)}C,\qquad
G(a,b)=\frac{\mathcal Z_{\{a\}\triangle\{b\}}(G)}
{\mathcal Z_\varnothing(G)}.
\tag{NC6}
\]

A repeated mark cancels from the parity boundary but remains a marked vertex. All ordered pairs in (NC6) are retained with their actual weights; terms of zero \(\pi\)-mass are omitted from conditional current sampling and sums, and the fixed-mark ratio (NC9) is used only when \(G_V(a,b)G_V(c,d)>0\). In particular, repeated marks are never omitted.

The physical native experiment draws two independent pairs \((a,b),(c,d)\) with this same prior, then two independent currents with boundaries \(a\triangle b\) and \(c\triangle d\). Its event is that the two marked roots \(a,c\) connect in the union of these two currents. Its averaged probability is precisely \(\delta\).

The complete-cluster experiment \(Q_w\) draws only the first pair, then a current with boundary \(a\triangle b\) and one independent vacuum current, and retains the entire support component \(K\) containing the marked \(a\). The mark \(b\) also belongs to \(K\), including the repeated-mark convention. Define

\[
A=\mathbb P_{Q_w\otimes Q_w}(K_1\cap K_2\ne\varnothing).
\tag{NC7}
\]

This last event uses four currents: two pair-sourced currents and two vacuum currents. It is not the native event with its current labels renamed.

The native fourth-cumulant identity and the complete-component deletion relation are established inputs. Their finite forms are in Aizenman–Duminil-Copin, [arXiv:1912.07973v4, equation (3.11), Lemma A.1 and equation (A.7)](https://arxiv.org/pdf/1912.07973v4). The same-source normalization and repeated-mark conventions were checked in the equal-standing Ising 3.3.1 [source-averaged current transfer note](https://github.com/TheorySwampland/ising-model/blob/58f69d8277dea1d611613445dac54b24bf2ee52d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/source-averaged-current-transfer.md), read at commit 58f69d8277dea1d611613445dac54b24bf2ee52d, blob edbc0fe9b40466c788cbda2c66021c358ae8aa7a. Their priority is retained.

## 2. The retained partition relation

For an induced vertex set \(S\), keep every surviving original coupling and define

\[
W(S)=\mathcal Z_\varnothing(S)^2,\qquad W(\varnothing)=1.
\]

For disjoint nonempty sets \(S,T\), let

\[
R(S,T)=
\frac{W(V)W(V\setminus(S\cup T))}
{W(V\setminus S)W(V\setminus T)}\ge1.
\tag{NC8}
\]

The inequality is the induced-partition log-supermodularity proved in the cited same-source note using GKS. It concerns free induced graphs and includes their vacuum normalizers.

For clarity, the fixed-mark deletion ratio follows from resolving the complete component of the first marked root. Let \(k_{ab,0}(S)\) be the unnormalized connected-spanning two-current weight on \(S\), with boundaries \(a\triangle b,\varnothing\). On the native nonconnection event, \(a,b\in S\) and \(c,d\notin S\), with impossible repeated-mark assignments given weight zero. The two component probabilities are

\[
\frac{k_{ab,0}(S)
\mathcal Z_\varnothing(V\setminus S)
\mathcal Z_{c\triangle d}(V\setminus S)}
{\mathcal Z_{a\triangle b}(V)\mathcal Z_{c\triangle d}(V)}
\]

for the native current pair, and

\[
\frac{k_{ab,0}(S)
\mathcal Z_\varnothing(V\setminus S)^2}
{\mathcal Z_{a\triangle b}(V)\mathcal Z_\varnothing(V)}
\]

for \(Q^{ab,0}\). Their ratio is exactly

\[
\mathbf1_{\{c,d\notin S\}}\frac{G_{V\setminus S}(c,d)}{G_V(c,d)}.
\tag{NC9}
\]

Every crossing current count is zero when the complete component is specified. The unmarked exterior in the second experiment contains the two original vacuum restrictions and has its free induced law. No third current has been introduced in (NC9).

Averaging with (NC6), then expanding the complete second component in the induced complement, gives the inherited identity

\[
\boxed{
1-\delta=
\mathbb E_{Q_w\otimes Q_w}
[\mathbf1_{\{K_1\cap K_2=\varnothing\}}R(K_1,K_2)].
}
\tag{NC10}
\]

It follows that

\[
\boxed{
\mathcal C:=A-\delta
=\mathbb E_{Q_w\otimes Q_w}
[\mathbf1_{\{K_1\cap K_2=\varnothing\}}(R(K_1,K_2)-1)]
\ge0.
}
\tag{NC11}
\]

Neither (NC10) nor (NC11) equates two independently augmented components with the native union. The displayed partition ratio is exactly the cost of that replacement.

## 3. A coloring kernel that separates the quantities

This section uses the finite current-color identity proved in [current-color-source.md](current-color-source.md), whose current-count derivation retains the original source law. Only that finite identity is needed here. It assigns fair independent signs to complete sourced-plus-vacuum components; fixing the marked component sign gives output densities \(f\) and \(g\).

Condition on the complete marked component \(K=S\) under \(Q_w\). Outside \(S\), both current restrictions are vacuum currents on the free induced graph \(G\setminus S\). Their fair component coloring has law \(\mu_{G\setminus S}\). Thus the densities for a component forced to a particular sign are

\[
F_S^+(q)=
\mathbf1_{\{q|_S=+\}}\,
\frac{\mu_{G\setminus S}(q|_{V\setminus S})}{\mu_G(q)},
\qquad
F_S^-(q)=
\mathbf1_{\{q|_S=-\}}\,
\frac{\mu_{G\setminus S}(q|_{V\setminus S})}{\mu_G(q)}.
\tag{NC12}
\]

All finite allocation assignments have positive probability. Both densities integrate to one. The physical sources decompose as

\[
f=\mathbb E_{Q_w}F_K^+,\qquad
g=\mathbb E_{Q_w}F_K^-,\qquad
m=\frac12\mathbb E_{Q_w}(F_K^++F_K^-).
\tag{NC13}
\]

Define two nonnegative likelihood overlap kernels

\[
\Gamma(S,T)=\mathbb E_{\mu_G}(F_S^+F_T^+),
\qquad
\Lambda(S,T)=\mathbb E_{\mu_G}(F_S^+F_T^-).
\tag{NC14}
\]

The opposite-color kernel has the exact finite value

\[
\boxed{
\Lambda(S,T)=
\mathbf1_{\{S\cap T=\varnothing\}}R(S,T).
}
\tag{NC15}
\]

Here is a direct normalizer check. The allocation law is

\[
\mu_G(q)=
\frac{Z^{\rm spin}_{H(q),2J}}{(Z^{\rm spin}_{G,J})^2},
\qquad H(q)=\{xy:q_x=q_y\}.
\]

If \(S,T\) have opposite fixed colors and are disjoint, the plus and minus spin partitions factor. Pointwise in the remaining allocation,

\[
\frac{
Z^{\rm spin}_{H(q)\setminus S,2J}
Z^{\rm spin}_{H(q)\setminus T,2J}}
{Z^{\rm spin}_{H(q),2J}}
=
Z^{\rm spin}_{H(q)\setminus(S\cup T),2J}.
\]

Summing the remaining allocation variables gives
\((Z^{\rm spin}_{G\setminus(S\cup T),J})^2\).
The outside denominators in (NC12) then produce the spin-partition version of (NC8). Its vertex powers of two cancel exactly for disjoint \(S,T\), so it is the same \(R\), not a redefined ratio. If \(S,T\) overlap, their opposite prescribed colors are incompatible.

For disjoint sets, the same-color kernel satisfies

\[
\boxed{0\le\Gamma(S,T)\le R(S,T).}
\tag{NC16}
\]

Indeed, fix both sets to plus and write \(P_+\) for all plus vertices in \(q\). The only new factor relative to the previous calculation is

\[
\frac{Z_{P_+\setminus S,2J}^{\rm spin}
      Z_{P_+\setminus T,2J}^{\rm spin}}
     {Z_{P_+,2J}^{\rm spin}}.
\]

Induced-partition log-supermodularity at these retained couplings bounds this by
\(Z_{P_+\setminus(S\cup T),2J}^{\rm spin}\).
Summing the exterior allocation proves (NC16). This is an inequality between explicit color likelihoods; it is not a monotonicity assertion for a single random current.

Equations (NC5), (NC13), and (NC15) recover (NC10) and additionally give

\[
\boxed{
\operatorname{Var}(m)
=\frac12\mathbb E_{Q_w\otimes Q_w}
\left[\Gamma(K_1,K_2)
+\mathbf1_{\{K_1\cap K_2=\varnothing\}}R(K_1,K_2)\right]-1.
}
\tag{NC17}
\]

To make the surviving comparison visible, put

\[
B_{\rm col}
=\mathbb E[\mathbf1_{\{K_1\cap K_2\ne\varnothing\}}
\Gamma(K_1,K_2)],
\]

\[
J_{\rm col}
=\mathbb E[\mathbf1_{\{K_1\cap K_2=\varnothing\}}
(R(K_1,K_2)-\Gamma(K_1,K_2))]\ge0.
\]

Then

\[
\boxed{2[\delta+\operatorname{Var}(m)]=B_{\rm col}-J_{\rm col}.}
\tag{NC18}
\]

The unweighted collision \(A\), the disjoint partition correction \(\mathcal C\), and the same-color collision weight \(B_{\rm col}\) are distinct quantities. Formula (NC18) retains the extra same-color likelihood information rather than assigning it to \(\mathcal C\). The following actual finite family proves that this distinction persists even under the original same-source averaging.

## 4. The path and all original mark weights

Take the induced cubic path

\[
V_L=\{(i,0,0):0\le i\le L\},
\]

with every surviving edge coupling \(J>0\). Give only \(0\) and \(L\) weight one. Thus \(X=\sigma_0+\sigma_L\), with two-point correlation \(T=t^L\). Direct spin algebra gives

\[
C=2(1+T),\qquad
\langle X^4\rangle=8(1+T),\qquad
\delta=\frac{1+3T}{2(1+T)}.
\tag{NC19}
\]

The unchanged ordered pair prior consists of exactly four entries:

\[
\pi(0,0)=\pi(L,L)=\frac1{2(1+T)},\qquad
\pi(0,L)=\pi(L,0)=\frac{T}{2(1+T)}.
\tag{NC20}
\]

Let \(d_0=1/(1+T)\) be the total probability of a repeated pair; the total distinct-pair probability is \(T/(1+T)\). These diagonal terms are part of the same nonnegative source, not a conditioned endpoint experiment.

On a tree, a source current between distinct endpoints has odd parity on their entire path and hence positive count on every path edge. A vacuum current has even counts on every edge. For two independent vacuum currents, an edge is absent with probability

\[
\frac1{\cosh^2J}=1-t^2.
\]

The positive-support indicators are therefore independent with probability

\[
q=t^2.
\tag{NC21}
\]

This identity sums all even multiplicities; present even-even edges have not been discarded.

## 5. Direct native and augmented probabilities

In the native two-current experiment, if either endpoint pair is distinct, its source current already occupies the whole path, so the marked roots meet surely.

If both pairs are repeated, they choose their endpoint marks independently and fairly. They choose the same endpoint with probability \(1/2\), giving certain meeting. With probability \(1/2\) they choose opposite endpoints, and meeting requires all \(L\) edges in the union of the two vacuum currents. This probability is \(q^L=T^2\). Therefore

\[
p_{\rm native}
=1-\frac{d_0^2}{2}(1-T^2)
=\frac{1+3T}{2(1+T)}=\delta.
\tag{NC22}
\]

This verifies the native normalization directly on the path, independently of the spin calculation (NC19).

For one \(Q_w\) component, a distinct pair again gives the full path. A repeated pair gives the marked endpoint component of independent \(q\)-percolation edges. Under two independent \(Q_w\) samples, the collision is certain if either pair is distinct or if the repeated marks choose the same endpoint.

For opposite repeated marks, the two components are independent percolation runs from opposite ends. If the left run reaches the entire path, its probability is \(q^L\). Otherwise suppose it first fails immediately after \(i\) edges, \(0\le i<L\), with probability \((1-q)q^i\). The right run reaches its final vertex with probability \(q^{L-i}\). These disjoint alternatives give

\[
p_{\rm opp}^{\rm aug}
=q^L+\sum_{i=0}^{L-1}(1-q)q^iq^{L-i}
=[1+L(1-q)]q^L.
\tag{NC23}
\]

This includes collision at a single vertex. It is the original completed-cluster event, not merely overlap of their mandatory source paths. The connector formula is consistent with the credited earlier tree calculation; the new comparison below uses its full same-source mixture.

Combining with (NC20),

\[
\boxed{
A=1-\frac{d_0^2}{2}
\left[1-[1+L(1-t^2)]T^2\right]
=\delta+\frac{L(1-t^2)T^2}{2(1+T)^2}.
}
\tag{NC24}
\]

In particular,

\[
\boxed{
\mathcal C=A-\delta
=\frac{L(1-t^2)T^2}{2(1+T)^2},\qquad
\frac A\delta
=1+\frac{L(1-t^2)T^2}{(1+T)(1+3T)}.
}
\tag{NC25}
\]

Both experiments used the same four-entry source prior. Their difference came solely from the explicitly distinct two-current and four-current joint laws.

## 6. The actual common even variance

In the original two physical replicas on this same path, the overlap edges
\(\kappa_i=q_iq_{i+1}\) are independent and have plus probability \(p=(1+t^2)/2\). Let \(I_i=\mathbf1_{\{\kappa_i=+1\}}\) and \(a=t/p=\tanh(2J)\).

Given the full allocation, the endpoint spin correlation is

\[
Z=a^L\prod_{i=0}^{L-1}I_i.
\]

If any intervening overlap edge changes color, its conditional coupling is zero and the endpoint correlation vanishes. If all are plus, exactly one of the plus and minus color variances contains the endpoint pair. The two diagonal labels always contribute two. Hence the exact physical even density is

\[
Cm=2+2Z.
\tag{NC26}
\]

Its first two path moments are

\[
\mathbb EZ=(pa)^L=T,\qquad
\mathbb EZ^2=(pa^2)^L=v^L.
\]

Therefore

\[
\boxed{
\operatorname{Var}(m)
=\frac{\operatorname{Var}(Z)}{(1+T)^2}
=\frac{v^L-T^2}{(1+T)^2}.
}
\tag{NC27}
\]

This uses the actual complete allocation and the original \(C=2(1+T)\), including both repeated endpoint labels. It is independent of any conjectured comparison between current components.

Combining (NC25) and (NC27) proves (NC2). Since \(p<1\), \(p^{-L}/L\) diverges for every fixed positive finite \(J\). At the same time \(v=2t^2/(1+t^2)<1\), so

\[
\delta\to\frac12,\qquad
A\to\frac12,\qquad
\frac A\delta\to1,\qquad
\operatorname{Var}(m)\to0.
\tag{NC28}
\]

The ratio in (NC2) diverges because \(\mathcal C\) decays more rapidly than the common even variance. The desired comparison with \(\delta\) or with \(A\) is not contradicted.

## 7. A fixed three-vertex exact certificate

Take \(L=2\) and \(t=1/2\), equivalently \(J=\tfrac12\log3\). Then

\[
T=\frac14,\quad p=\frac58,\quad a=\frac45,\quad v=\frac25,
\quad C=\frac52,\quad \langle X^4\rangle=10.
\]

Substitution in the proved formulas gives (NC3). The complete \(Q_w\) component distribution is also elementary:

| Complete marked component | Probability |
| --- | ---: |
| \(\{0\}\) | \(3/10\) |
| \(\{0,1\}\) | \(3/40\) |
| \(\{2\}\) | \(3/10\) |
| \(\{1,2\}\) | \(3/40\) |
| \(\{0,1,2\}\) | \(1/4\) |

For example, the repeated left mark has prior \(2/5\). Its first percolation edge is absent with probability \(3/4\), giving the mass \(3/10\) on \(\{0\}\); one present then one absent gives \(3/40\); both present give \(1/40\). The repeated right mark supplies the reflected values, and the two distinct pairs contribute total mass \(1/5\) to the full component, for total \(1/4\).

The disjoint ordered component pairs in the table have total probability \(27/100\), so \(A=73/100\). The native calculation uses only two currents and yields \(7/10\), as in (NC22). Thus

\[
\mathcal C=\frac3{100},\qquad
\operatorname{Var}(m)=\frac{39}{625},\qquad
\frac{\operatorname{Var}(m)}{\mathcal C}=\frac{52}{25}>2.
\]

A targeted independent development check evaluated this one fixed graph in two ways. It enumerated all \(8^2=64\) physical spin-replica states to obtain the complete allocation conditional variance. Separately, it summed every current multiplicity through the five exact edge states

\[
\begin{array}{c|c}
(\text{first parity},\text{second parity},\text{support})&
\text{unnormalized weight}\\ \hline
(0,0,0)&1\\
(0,0,1)&t^2/(1-t^2)\\
(1,1,1)&t^2/(1-t^2)\\
(1,0,1)&t/(1-t^2)\\
(0,1,1)&t/(1-t^2).
\end{array}
\]

Their \(5^2=25\) edge records, with each of the four original source pairs or sixteen pair-of-pair assignments, reproduce both the complete \(Q_w\) distribution and the native event probability. The exact output was:

\[
\begin{array}{c|c}
\text{quantity}&\text{exact value}\\ \hline
C&5/2\\
\langle X^4\rangle&10\\
\delta\text{ from spins and from native currents}&7/10\\
A&73/100\\
\mathcal C&3/100\\
\operatorname{Var}(m)&39/625\\
\operatorname{Var}(m)-2\mathcal C&3/1250.
\end{array}
\]

The check passed using rational arithmetic. No current cutoff, coupling approximation, parameter sweep, or previous development PASS was used as proof. The full formulas (NC19)–(NC27) supply the analytic proof for all \(L\), independently of this one-case verification.

## 8. Provenance, scope, and retained failure

The [current-color source manuscript](current-color-source.md), read at SHA256
24da9c6e407f2de5de428c34322a5eda527beb3ccbc50b7560e47d560530b5fa, supplies only the finite source-color identification used in Section 3. Its underlying source coupling is credited there to Hansen, Jiang and Klausen. No new coupling is claimed here. The component-exterior factorization and all likelihood ratios in (NC12)–(NC18) have their original finite normalizers explicitly shown.

The Ising 3.3.1 source-averaged note was fetched at the exact commit and blob specified above. Its general deletion identity, retained partition correction, and prescribed-path connector formula were checked. Its forest bound \(\delta\le A<(2\delta)\), and the distinction between fixed endpoints and the original same-source average, remain intact. The native-fusion and retained-cover failures of stronger termwise estimates are not relabeled as the present source-variance result.

The path \(V_L\) is a genuine finite induced cubic subgraph, with maximum degree two, at one fixed homogeneous positive coupling. The family (NC2) therefore remains valid if that fixed numerical coupling is chosen equal to \(\beta_c\); no value or estimate of \(\beta_c\) is required. The surrounding cubic edges are absent. This free-path measure is not the full critical Gibbs state, and the two endpoint weights are not a smooth three-dimensional bulk source.

The exact result rejects the proposed bridge

\[
\operatorname{Var}(m)\le K\mathcal C,\qquad \mathcal C=A-\delta,
\]

for every universal finite \(K\). It also gives an explicit failure at \(K=2\) on a three-vertex graph. It neither rejects nor proves the separate candidates involving \(\delta\) or \(A\), and supplies no original-source macroscopic response lower bound.

The same-color likelihood kernel in (NC17)–(NC18) is the part that remains to be controlled if a current-color argument is pursued. The disjoint partition correction alone does not supply that control. A new estimate would need to retain the same-color overlap weights, exploit actual lattice geometry, or use another normalized response mechanism.

## Review status

The query-bridge contributor completed a [nonparticipant mathematical review](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/current-cluster-comparison-review.md), with result PASS and no remaining required correction. The reviewer independently reconstructed the finite coloring kernels, native and augmented original-source path laws, allocation variance, divergent ratio, and exact small certificate. The sole requested clarification was the zero-mass source-pair convention following (NC6); it was added and checked before the revised mathematical freeze, SHA256 `24b53705fd90145e90491894e4b3678076de8ea9347213fd5ce489ce0962274b`.

That contributor did not develop this comparison. Its prior development of the companion tree-allocation manuscript and separate review of the current-color source input remain disclosed roles, not substitute reviews of this proof. Only this review-status section changed after the revised mathematical freeze.

