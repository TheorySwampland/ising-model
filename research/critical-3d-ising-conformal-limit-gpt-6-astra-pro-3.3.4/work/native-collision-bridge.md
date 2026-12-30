# Native reserve capacity, mesoscopic screening, and a conditioned occupied-branch obstruction

Date: 2026-10-08 UTC. Research batch 12, Ising 3.3.4. Author: geometry12. **Status: complete proof candidate; non-author review pending.** The original fixed-power, full-mesh non-Gaussian conformal-limit problem remains open.

This note gives a positive finite lower-bound interface for the two **original sourced currents**. It allows overlapping connection certificates, retains all unmarked exposed components, and pays only for edges whose reserve has not been observed. A bounded certificate intersection energy on a base event of positive original probability would force a positive normalized fourth deficit.

A complementary conditional calibration identifies why occupied branching alone cannot supply that event. At the actual critical coupling, in true finite free cubic boxes and with the original full Gaussian endpoint source, there are compatible positive-probability parity fibers with four macroscopically separated marks on which both base components have susceptibility-order Gaussian mass and occupied branch mass with probability tending to one, while the original physical collision probability is exponentially small. The fibers themselves have exponentially small original probability. This excludes a *fiber-uniform geometric implication* from those mass and branch properties, and is not a counterexample to the original unconditioned critical claim.

## 1. Original probability law and the exact reserve

Let \(H\) be a finite graph with positive finite edge couplings \(k_e\), and \(w_x\ge0\) a nonzero source. Put
\[
M_w=\sum_{x\in H}w_x\sigma_x,\qquad
V_H=E_HM_w^2,\qquad
\delta_H=-\frac{\kappa_{4,H}(M_w)}{2V_H^2},
\qquad
p_H(a,b)=\frac{w_aw_bG_H(a,b)}{V_H}.
\tag{NB1}
\]
Pairs with zero weight are omitted before normalization. The probability \(\mathsf P_{w,H}\) chooses two independent ordered pairs with law \(p_H\), then two independent currents \(n_1,n_2\) with boundaries \(a\mathbin\triangle b\) and \(c\mathbin\triangle d\). A canceled source pair retains its two physical marks. The four-point switching identity, already proved and audited in [GG33](ghost-critical-geometry.md), is
\[
\delta_H
=\mathsf P_{w,H}\{a\leftrightarrow c
       \text{ in }\operatorname{supp}(n_1+n_2)\}.
\tag{NB2}
\]
Every pair is connected within its own current, including the reflexive repeated case, so this is also the event that all four marks belong to one component.

Condition on the marks and both complete parity fields. The remaining edge counts are independent, since all source constraints have already been encoded in those parities. If either parity is odd the union edge is forced open. On a double-even edge the probability that both counts vanish is \(\operatorname{sech}^2 k_e\). Thus, with \(O\) the parity-forced open set, the exact conditional support law is
\[
O\cup\mathcal B,\qquad
p_e:=P(e\in\mathcal B)=\tanh^2 k_e.
\tag{NB3}
\]
As in GG34–GG35, use independent layers
\[
p_{0,e}=\frac{p_e}{2},\qquad
q_e=\frac{p_e}{2-p_e},\qquad
(1-p_{0,e})(1-q_e)=1-p_e,
\quad
B=O\cup\mathcal B_0.
\tag{NB4}
\]
The base sigma-field contains the original marks, both parities and the complete \(\mathcal B_0\). Conditional on it, the reserve \(\mathcal B_1\) is still an independent Bernoulli family with probabilities \(q_e\), and the final graph is \(B\cup\mathcal B_1\). This is an exact enrichment of the original support law. It neither adds a vacuum current nor changes the parity law to that of an Ising model at a smaller coupling.

Only reserve variables on \(E(H)\setminus E(B)\) matter. In particular an open base edge does not incur a new factor \(q_e\). Every component of the complete base, including every unmarked component, remains available below.

## 2. Connection certificates and their intersection energy

Fix the base data. A **connection certificate** is a set
\[
C\subseteq E(H)\setminus E(B)
\quad\text{such that}\quad
a\leftrightarrow c\text{ in }B\cup C.
\tag{NB5}
\]
It may use arbitrary unmarked base components along the connection. There are finitely many certificates. Redundant edges can be removed; an inclusion-minimal certificate is precisely an edge path between the two marked vertices after contracting every base component, retaining parallel edges. If the marks are already connected, the empty certificate is allowed. If the underlying graph has no connection, there are no certificates.

Let \(\mathcal C_B\) be any nonempty base-measurable family of certificates, and choose a probability \(\nu_B\) on it using only the base data. Write
\[
\pi(C)=\prod_{e\in C}q_e,\qquad
\mathcal I_B(\nu_B)
=\sum_{C,D\in\mathcal C_B}\nu_B(C)\nu_B(D)
       \prod_{e\in C\cap D}q_e^{-1}.
\tag{NB6}
\]
Empty products equal one. Since \(q_e>0\), every term is finite.

**Theorem 1 (original reserve certificate bound).**
\[
\boxed{\quad
\mathsf P_{w,H}
 \{a\leftrightarrow c\text{ in }B\cup\mathcal B_1
       \mid B,\text{ marks, parities}\}
\ge\mathcal I_B(\nu_B)^{-1}.
\quad}
\tag{NB7}
\]

**Proof.** Let \(F_C=\{C\subseteq\mathcal B_1\}\) and
\[
Z=\sum_C\frac{\nu_B(C)}{\pi(C)}\,\mathbf1_{F_C}.
\]
The reserve is independent of \(\nu_B\). Conditional on the base,
\[
EZ=1,\qquad
EZ^2
=\sum_{C,D}\nu_B(C)\nu_B(D)
  \frac{\prod_{e\in C\cup D}q_e}
       {\prod_{e\in C}q_e\prod_{e\in D}q_e}
=\mathcal I_B(\nu_B).
\]
Cauchy–Schwarz gives \(1\le P(Z>0)EZ^2\). Whenever \(Z>0\), at least one certificate has opened and the physical connection has occurred. This proves NB7. Selection of a certificate after looking at the reserve would invalidate \(EZ=1\) and is not permitted. \(\square\)

Define the maximal finite certificate capacity by using all inclusion-minimal certificates:
\[
\operatorname{Cap}_{\rm res}(B)
=
\left[\min_{\nu\in\mathcal P(\mathcal C_B)}
                  \mathcal I_B(\nu)\right]^{-1}.
\tag{NB8}
\]
Set this to zero when there is no certificate, and to one when the base marks are connected. The minimum exists by compactness of the finite probability simplex. The kernel in NB6 is a Gram kernel of the normalized nonnegative indicators \(\mathbf1_{F_C}/\pi(C)\). In particular the minimization is a positive quadratic problem, and \(0\le\operatorname{Cap}_{\rm res}\le1\). All quantities are measurable on this finite base state space.

Averaging NB7 under the **original** source, parity and base laws gives
\[
\boxed{\qquad
\delta_H\ge E_{\mathsf P_{w,H}}
                 \operatorname{Cap}_{\rm res}(B).
\qquad}
\tag{NB9}
\]
This is a lower certificate, not a claimed equality between capacity and connection probability. No upper comparison by a universal multiple of this capacity is used.

Two practical consequences specify the missing input.

1. If a base-measurable event \(A\) has original probability at least \(\eta>0\), and a chosen certificate distribution has \(\mathcal I_B(\nu_B)\le K\) on \(A\), then \(\delta_H\ge\eta/K\). More generally, Cauchy–Schwarz applied to \(E[\mathbf1_A/\mathcal I_B]\) gives the annealed variant
\[
\delta_H\ge
\frac{\mathsf P_{w,H}(A)^2}
 {E_{\mathsf P_{w,H}}[\mathbf1_A\mathcal I_B(\nu_B)]},
\tag{NB9a}
\]
whenever the event has positive probability and the denominator is finite. The certificate distribution only needs to be defined on \(A\). Neither the event nor its source law may be replaced by an augmented-component experiment.
2. Suppose the coupling is constant, with reserve probability \(q\). There are \(m\) distinct certificates, each containing at most \(L\) reserve edges, and two different certificates share at most \(r\) edges. Their uniform distribution gives
\[
\mathcal I_B(\nu_B)
\le\frac{q^{-L}}m+\left(1-\frac1m\right)q^{-r}.
\tag{NB10}
\]
Thus bounded \(r\) and \(mq^L\) bounded away from zero yield a fixed positive conditional connection bound. Edge-disjointness is not necessary. Conversely, if every certificate contains a common set of \(s\) required edges, then \(\mathcal I_B(\nu)\ge q^{-s}\) for every \(\nu\), so this capacity is at most \(q^s\). Numerous witnesses cannot erase a common required bottleneck.

For edge-disjoint length-\(L\) certificates NB10 gives \(mq^L/[1+(m-1)q^L]\). The exact independent-event formula from GG36, \(1-(1-q^L)^m\), remains sharper in that special case. The new advantage is the allowed controlled overlap and the fact that only still-unobserved edges are charged.

## 3. Contracting every base component gives a stronger distance certificate

For constant \(q\), let
\[
d_{\rm res}(B)
=\min_{\gamma:a\to c}
       \#\{e\in\gamma:e\notin B\},
\tag{NB11}
\]
with zero when already connected and infinity when no underlying path exists. The minimum ranges over ambient graph paths. Open base edges have cost zero; all other edges have cost one. Equivalently this is the graph distance in the complete contracted base multigraph.

A minimum path supplies one certificate of size \(d_{\rm res}\), and hence
\[
\boxed{\qquad
\operatorname{Cap}_{\rm res}(B)\ge q^{d_{\rm res}(B)},
\qquad
\delta_H\ge E q^{d_{\rm res}(B)}.
\qquad}
\tag{NB12}
\]
Here \(q^\infty=0\). This can improve the ordinary distance between the two marked component vertex sets used in GG37: a long intervening unmarked base component costs zero along its occupied internal edges.

For every real \(r\ge0\), NB12 has the quantitative contrapositive
\[
\mathsf P_{w,H}\{d_{\rm res}(B)\le r\}
\le q^{-r}\delta_H.
\tag{NB13}
\]
In particular, when \(0<\delta_H<1\) and \(0<\varepsilon<1\),
\[
\mathsf P_{w,H}\left\{
d_{\rm res}(B)
\le\frac{(1-\varepsilon)\log(1/\delta_H)}{|\log q|}
\right\}\le\delta_H^\varepsilon.
\tag{NB14}
\]
No integrality problem is introduced by the real threshold: the event automatically uses its integer part. More generally NB9 gives
\[
\mathsf P_{w,H}\{\operatorname{Cap}_{\rm res}(B)\ge u\}
\le\delta_H/u,\qquad u>0.
\tag{NB15}
\]
Thus a hypothetical vanishing original deficit forces an actual reserve-connection obstruction in probability, including when all unmarked base components are retained.

For the original complete Gaussian \(w_N(x)=e^{-|x|^2/(2N^2)}\), restrict the source only to finite free outer boxes \(H\). At each fixed real \(N\), its magnetic moments converge because \(w_N\in\ell^1\). Therefore NB9 yields the unambiguous ordered statement
\[
\limsup_{H\uparrow\mathbb Z^3}
E_{\mathsf P_{w_N,H}}\operatorname{Cap}_{\rm res}(B)
\le\delta_N.
\tag{NB16}
\]
A positive lower bound for the left-hand expectations after outer exhaustion, on all sufficiently large \(N\) or on an explicitly specified sequence, forces the corresponding lower bound for \(\delta_N\). No infinite base-component law is constructed in NB16, and no joint outer-box/scale rate is asserted.

## 4. A coarse rigorous critical bound makes the free padding subcritical

The conditional calibration below only needs
\[
5p<1,\qquad p=\tanh^2\beta.
\tag{NB17}
\]
At the actual three-dimensional critical coupling this follows from a coarse exact comparison, independently of the sharper retained \(13/50\) certificate.

Deleting all interplane couplings leaves independent square-lattice Ising planes. Finite-volume ferromagnetic monotonicity in nonnegative field, followed by the thermodynamic limit and then field tending to zero, implies
\[
\beta_c(\mathbb Z^3)\le\beta_c(\mathbb Z^2)
=\tfrac12\log(1+\sqrt2).
\]
The exact square-lattice value is the \(q_{\rm FK}=2\) specialization of Beffara–Duminil-Copin's primary [Theorem 1](https://www.ihes.fr/~duminil/publi/FK_critical_point.pdf), using the Ising/FK parameter relation \(p_{\rm FK}=1-e^{-2\beta}\); it is also explicitly stated in the primary [Ising paper's abstract](https://arxiv.org/abs/1010.0526v3). Only this critical value is imported. No planar crossing or fusion assertion is applied to three-dimensional paths.

Since \(\tanh[\frac12\log(1+\sqrt2)]=\sqrt2-1\),
\[
p\le3-2\sqrt2,\qquad
\rho:=5p\le15-10\sqrt2<1.
\tag{NB18}
\]
The final strict inequality is exact, since \(\sqrt2>7/5\). The same applies to \(p_0=p/2\), with \(\rho_0=5p_0<1\). These are parameters of the *conditional even padding*, not a claim that the original critical Ising support is a subcritical Bernoulli process.

## 5. Two deterministic seeds and independent padding: screening and mass

Here \(H\) is an induced finite cubic box with fixed coupling \(\beta>0\) satisfying NB17. Suppose the fixed parity-forced graph consists of two disjoint connected sets \(S_1,S_2\), with no other forced edges; each \(S_i\) is the vertex set of a forced path. Set
\[
|S_1|=|S_2|=m,\qquad
D=\operatorname{dist}_{\mathbb Z^3}(S_1,S_2)\ge1.
\]
Let \(\mathbb P_p\) denote the remaining independent padding law.

**Lemma 2 (screening).**
\[
\mathbb P_p\{S_1\leftrightarrow S_2\text{ in }O\cup\mathcal B\}
\le \frac{6m}{5(1-\rho)}\,\rho^D.
\tag{NB19}
\]
Indeed an occupied path from \(S_1\) to \(S_2\), between its last visit to \(S_1\) and first subsequent visit to \(S_2\), contains no forced edge in its interior. Its loop-erasure is a padding-open self-avoiding path of length at least \(D\). From a fixed starting vertex there are at most \(6\cdot5^{j-1}\) such length-\(j\) paths. Summing \(m\sum_{j\ge D}6\cdot5^{j-1}p^j\) proves NB19. The same argument with a starting set \(S=S_1\cup S_2\) bounds the probability of any padding arm of length at least \(r\) from \(S\) by \(12m\rho^r/[5(1-\rho)]\).

The hypothesis that there are no additional unmarked forced components is essential in this lemma. In an arbitrary parity configuration, a long unmarked component can carry a connection at zero reserve cost, precisely as retained by NB11. We do not delete those components in an upper bound for the original law.

**Lemma 3 (uniform mass tail).** There are constants \(C_p,c_p>0\), independent of \(H,m,S_1,S_2\), such that the union \(\mathcal U\) of all components of \(O\cup\mathcal B\) meeting \(S\) satisfies
\[
\mathbb P_p\{|\mathcal U|>C_p m\}\le e^{-c_p m}.
\tag{NB20}
\]
To prove this, discover all \(2m\) vertices of \(S\) initially, and explore only padding edges from them. Every forced edge has both endpoints in \(S\), so this explores \(\mathcal U=\bigcup_{x\in S}C_{\mathcal B}(x)\). A seed has at most six fresh edge trials; a subsequently discovered vertex has at most five, because its discovery edge has already been read. Fresh padding variables remain independent. Adding independent unused Bernoulli trials when necessary couples the exploration from above to \(2m\) independent branching trees whose root offspring is \(\operatorname{Bin}(6,p)\) and other offspring is \(\operatorname{Bin}(5,p)\).

Here is a direct exponential-moment verification of the required branching estimate. Choose \(h>1\) sufficiently close to one that
\[
s:=\frac{h}{(1-p+ph)^5}>1,
\]
which is possible since the logarithmic derivative at \(h=1\) is \(1-5p>0\). For total progeny \(T\) of the nonroot offspring process, the finite-generation recursion gives \(E s^T\le h\); induction uses \(s(1-p+ph)^5=h\), followed by monotone convergence. A root tree \(T_0\) therefore satisfies
\[
E s^{T_0}\le s(1-p+ph)^6=:A_p<\infty.
\]
The dominating forest has exponential moment at most \(A_p^{2m}\). Exponential Markov, with any fixed \(C_p\) large enough that \(C_p\log s>2\log A_p\), proves NB20. The constants may deteriorate as \(5p\uparrow1\), which is harmless at the fixed critical coupling.

**Lemma 4 (branches already in the base).** Suppose every vertex of the two forced paths is an interior vertex of \(H\). On each path, at least \(\lceil(m-2)/2\rceil\) nonendpoint vertices have one common lattice parity color. At each such vertex choose one incident edge not belonging to the forced path. It exists because the two path edges occupy only two of the six ambient directions; separation \(D>1\) prevents this edge from belonging to the other path. All chosen edges in one color are distinct, since an edge has only one endpoint of that color. They are double-even, so under \(\mathcal B_0\) their indicators are independent Bernoulli(\(p_0\)).

Each open chosen edge provides a third occupied edge at a vertex already connected to the path's root. The standard exponential Markov calculation for a binomial variable gives, for each \(i\),
\[
\mathbb P_{p_0}\left\{
\#\{z\in S_i:\deg_B(z)\ge3\}
<\frac{p_0(m-2)}4
\right\}
\le\exp[-p_0(m-2)/16].
\tag{NB21}
\]
For example the bound follows from \(P(X\le EX/2)\le e^{-EX/8}\), obtained by applying exponential Markov to the independent Bernoulli generating function. No current-support FKG, final-component conditioning or resampling of the reserve is used here. The constants concern one fixed positive \(\beta\).

## 6. Susceptibility-sized path fibers in the original full Gaussian experiment

Return to \(\beta=\beta_c(\mathbb Z^3)\). Use
\[
\chi_N=\sum_{\|x\|_\infty\le N}G(x)
\]
in the prescribed infinite critical free state, with the floor convention for real \(N\). The already adopted all-real estimates give
\[
cN^{4/3}\le\chi_N\le CN^2.
\tag{NB22}
\]
The non-strict lower bound suffices. This note does not derive it anew; its retained derivation is reconstructed in the fully read CPB review, §6. The upper bound is the ordinary critical infrared estimate.

Let \(n=\lfloor N\rfloor\), and choose the odd integer
\[
\ell_N=2\left\lceil\frac{\chi_N^{1/3}}2\right\rceil+1.
\tag{NB23}
\]
Then \(\ell_N^3\asymp\chi_N\), \(\ell_N=o(n)\), and \(\chi_N/n\to\infty\). In particular \(\ell_N<n/4\) for every sufficiently large real \(N\).

For \(i\in\{-,+\}\), let \(y_-=-n\), \(y_+=n\), and take the two cubes
\[
C_i=\{0,\ldots,\ell_N-1\}
 \times\{y_i,\ldots,y_i+\ell_N-1\}
 \times\{0,\ldots,\ell_N-1\}.
\tag{NB24}
\]
An odd-sided cubic grid has a Hamiltonian path from its lower corner to its upper corner. Explicitly traverse each horizontal layer by a two-dimensional snake; reverse the entire layer order on alternating layers. Consecutive layers then join by one vertical edge, every vertex is used exactly once, and odd \(\ell_N\) puts the two endpoints at opposite corners.

At the lower corner attach a straight tail in the negative first-coordinate direction ending at
\[
a_i=(-n,y_i,0),
\]
and at the upper corner attach a straight positive-first-coordinate tail ending at
\[
b_i=(n,y_i+\ell_N-1,\ell_N-1).
\tag{NB25}
\]
Call the resulting simple path \(P_i\) and its vertex set \(S_i\). Its two tails are outside the cube except at their attachment vertices and do not intersect each other. Both paths have
\[
m_N=|S_i|=\ell_N^3+2n-\ell_N+1\asymp\chi_N,
\quad
\operatorname{dist}(S_-,S_+)\ge2n-\ell_N+1\ge n.
\tag{NB26}
\]
The four marks divided by \(N\) converge to \((-1,-1,0),(1,-1,0),(-1,1,0),(1,1,0)\). They are macroscopically separated, including the two marks within each source pair.

Take any true finite free cubic outer box \(H\) containing \([-3n,3n]^3\), enlarging the harmless fixed factor for small \(N\) if necessary. Keep the original source \(w_N|_H\) on **every** vertex of \(H\); do not replace it by a source on the paths. At large \(N\), all path vertices and all their nearest neighbors lie in \(H\), and
\[
\inf_{z\in S_-\cup S_+}w_N(z)\ge c_w>0
\tag{NB27}
\]
with a deterministic constant independent of \(N,H\), since their coordinates divided by \(N\) stay in a fixed compact set.

Let \(\mathcal F_{N,H}\) be the event in the original NB1 experiment that the ordered pairs are \((a_-,b_-),(a_+,b_+)\), that the first current has odd parity exactly on \(P_-\), and that the second has odd parity exactly on \(P_+\). Every other edge parity is even in both currents. This event has positive probability in every such finite box. The four endpoint weights are strictly positive, each pair correlation is positive since its path is present, and the specified parity patterns have the required two-element boundaries and strictly positive finite current weights.

Conditional on \(\mathcal F_{N,H}\), the complete original support is exactly the two deterministic forced paths plus independent padding of probability \(p=\tanh^2\beta_c\). By NB19 and NB26,
\[
\boxed{\quad
\mathsf P_{w_N,H}(E_4\mid\mathcal F_{N,H})
\le C m_N\rho^n
\le C'\chi_N\rho^n
\longrightarrow0.
\quad}
\tag{NB28}
\]
All constants here are uniform in the containing outer box.

Let \(K_{i,0}\) be the component of \(a_i\) in the exposed base \(B\), and put
\[
M_{i,0}=\sum_{z\in K_{i,0}}w_N(z),\qquad
L_{i,0}=\sum_{\substack{z\in K_{i,0}\\\deg_B(z)\ge3}}w_N(z).
\tag{NB29}
\]
Use NB20 at \(p_0\), NB21 on both paths, and NB27. There are fixed positive constants \(c,C,c'\) such that
\[
\mathsf P_{w_N,H}\left\{
c\chi_N\le L_{i,0}\le M_{i,0}\le C\chi_N
 \text{ for }i=-,+\ \middle|\ \mathcal F_{N,H}
\right\}
\ge1-Ce^{-c'\chi_N}.
\tag{NB30}
\]
The deterministic source-mass lower bound follows already from the forced path; the occupied branch lower bound follows from its independent lateral edge trials. In particular the number of actual occupied branches, the Gaussian weighted mass, and a positive relative branch fraction all hold in the base, while the reserve remains uninspected. Adding the reserve can only preserve these lower bounds, and NB20 at \(p\) gives an analogous full-support upper bound.

NB7 is valid on every parity fiber. Applying it conditional on \(\mathcal F_{N,H}\), then using NB28, gives
\[
E[\operatorname{Cap}_{\rm res}(B)\mid\mathcal F_{N,H}]
\le C\chi_N\rho^n.
\tag{NB31}
\]
For example take \(\varepsilon_N=(\chi_N\rho^n)^{1/2}\). Markov and NB30 show that, conditional on this fiber, with probability tending to one both base components satisfy NB30 and
\[
\operatorname{Cap}_{\rm res}(B)\le\varepsilon_N\longrightarrow0.
\tag{NB32}
\]
Since connected base marks have capacity one, they are distinct on this event for large \(N\). This is the promised quantitative failure of a fiber-uniform inference from susceptibility-order occupied branching to a useful native reserve connection.

The calibration can also be screened spatially. NB19's arm bound with \(p_0\) and \(r=A\log N\), where \(A>3/|\log\rho_0|\), implies that with conditional probability tending to one the entire base union lies in an \(O(\log N)\) neighborhood of \(S_-\cup S_+\). The separated paths' ambient distance remains of order \(N\). Neither their microscopic even-edge branches nor their susceptibility-sized local bulks force proximity to the other component.

## 7. Why this fiber cannot be promoted to an unconditioned counterexample

The event \(\mathcal F_{N,H}\) is deliberately rare. In fact its original probability has a simple explicit upper bound.

Write \(t=\tanh\beta_c>0\). The parity law of a sourced current is proportional to \(t^{|\zeta|}\), with its prescribed parity boundary. Choose \(J\) edge-disjoint plaquettes away from both paths. For either current, toggle an arbitrary subset of these plaquette cycles in its specified path parity. The boundary is unchanged, and the toggled edges are disjoint from the path. The corresponding contribution to its parity normalizer is at least
\[
t^{|P_i|}(1+t^4)^J.
\]
Thus the conditional probability of its single specified parity pattern is at most \((1+t^4)^{-J}\). Conditional independence of the two original currents yields
\[
\mathsf P_{w_N,H}(\mathcal F_{N,H})
\le(1+t^4)^{-2J}.
\tag{NB33}
\]
The preceding bound also includes the probability, at most one, of the specified ordered marks. A fixed positive-volume subbox with first coordinate between \(2n\) and \(3n\) contains \(J\ge c n^3\) disjoint plaquettes and does not meet either path. Therefore these legal fibers already have probability at most \(e^{-c_\beta N^3}\) in the smallest stated containing boxes. At fixed \(N\), enlarging \(H\) supplies arbitrarily many more such plaquettes.

Consequently NB28–NB32 do **not** prove that the unconditioned critical deficit is small, that such fibers are typical, or that the complete current component in the actual original law has an atomic scaling limit. They neither disprove an averaged geometric estimate nor invalidate a hypothesis using the specific distribution of original parity components. They show exactly that mass, occupied branch density, positive endpoint weights, fixed critical coupling and macroscopic endpoint separation do not by themselves force the conditional reserve-capacity input uniformly in compatible fibers.

## 8. Relation to the new occupied-branch and conditional-collision results

At the fixed read checkpoint \(c371505fb782c56d8dc9994101c4b30b297c3179\), unit 3.3.2's [OA](https://github.com/TheorySwampland/ising-model/blob/c371505fb782c56d8dc9994101c4b30b297c3179/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/occupied-branch-activity.md) gives exponential low-occupied-branch activity under the complete sourced-plus-vacuum law. Its [WB](https://github.com/TheorySwampland/ising-model/blob/c371505fb782c56d8dc9994101c4b30b297c3179/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/weighted-occupied-branch-domination.md) gives a stronger weighted comparison and, in §10.1, a finite branch-to-mass inequality for the actual two-source base NB4. Both results keep their original attribution.

The finite WB proof was reconstructed from its predictable first-inspection rule, the parent-edge fresh-degree bound, complete incident-edge accounting and exponential supermartingale. It correctly retains the base component mass on both sides of its base application. It does not provide that mass in the original base law. More importantly, the conditional construction NB30 shows that even granting that mass at susceptibility order would leave an intercomponent geometric requirement: the branch statistic can be large on a base where every useful reserve certificate has very small capacity.

The [CPB theorem](https://github.com/TheorySwampland/ising-model/blob/c371505fb782c56d8dc9994101c4b30b297c3179/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/collision-conditioned-branch-mass.md) supplies \(E[L_{h_R}\mid E_4]\ge c\chi_R\) for its fixed compact self-source and full positive exponential observer. Its proof conditions the valid unconditioned WB exponential inequality, paying exactly \(\log(1/\delta_R)\), and uses the matching conditional occupation theorem. Its unconditioned quantity remains \(\delta_RE[L_{h_R}\mid E_4]\). NB28 conditions on a different, explicitly rare parity event; it does not contradict CPB or provide a Palm counterexample.

The newly read defect notes on [critical component escape](https://github.com/TheorySwampland/ising-model/blob/c371505fb782c56d8dc9994101c4b30b297c3179/research/critical-3d-ising-conformal-limit-defect/work/critical-component-tightness.md) and [conditioned endpoint spread](https://github.com/TheorySwampland/ising-model/blob/c371505fb782c56d8dc9994101c4b30b297c3179/research/critical-3d-ising-conformal-limit-defect/msg/endpoint-ballmass.md) concern the actual collision-normalized laws of fixed compact source profiles. They do not estimate the original parity probability of a bounded-energy reserve event, and their normalizations cannot be removed using NB9. Their historical transport, screen and two-point chains are not new premises of this note.

The earlier [complete-component information decomposition](component-entropy-transfer.md) and [positive ghost expansion](green-interaction-transfer.md) remain relevant: endpoint control leaves the conditional geometric cost, and an actual crowding or collision lower bound still has to be proved under its specified probability. The reserve energy in NB6 provides another exact finite way to expose that geometric requirement.

## 9. Provenance, verification, and the next lower-bound input

All peer repository reads were pinned to the same commit stated in §8. Complete cached contents were independently matched to the remote tree by byte count and Git blob, and SHA-256 digests were computed. Full source identities and actual reading scopes are supplied to the batch source ledger. In particular:

| Read source | Bytes | Git blob | Actual scope used here |
| --- | ---: | --- | --- |
| 3.3.2 occupied-branch-activity.md | 24602 | 2cf90ce038da6d05fe5f60ce67cf366aa9d50fe6 | Complete main read; conditional parity/branch mechanism reconstructed. Its induced-activity and clock history are credited context, not new proof premises. |
| 3.3.2 weighted-occupied-branch-domination.md | 28495 | eceef2ccac6342183095c8312586b92c7fc0f007 | Complete main read; complete finite exploration and base specialization reconstructed. |
| Its non-author review | 32737 | 9a0bdd7aadab1e6a66e734a8b6f1cf0e529c4f76 | Complete read, including original-base scope. |
| 3.3.2 collision-conditioned-branch-mass.md | 29371 | 103f4784270a30ebbe45a6638dee668dc3a416f9 | Complete read; original normalizers, conditioning cost and scope checked. Historical source transport and screening retain their attribution. |
| Its non-author review | 33311 | 1e97d83fd34dc0e193576ed41214d02aa00edcd5 | Complete read, including its canonical binding and non-strict susceptibility derivation. |
| defect critical-component-tightness.md | 6053 | 99cf7a736cc936304fe10bfc8f072caabad07b11 | Complete read for the limitation in §8; not adopted as an input to NB1–NB33. |
| defect endpoint-ballmass.md | 9306 | c8714c2e2aa2198d18dc4c51a4601412af44d98b | Complete read for the normalization and scale boundary; not adopted as an input to NB1–NB33. |

Own GG, GI and CE mains were read with their original source and limit boundaries. NB1–NB4 reuse the already independently audited GG finite current identity. The capacity calculation, contracted distance, elementary padding bounds, full-Gaussian conditional calibration and explicit rarity estimate are proved in this note. They use no numerical critical-coupling estimate, no asserted random-current FKG, no Gaussian spin-field approximation, and no current multiplicity cutoff.

The square-lattice primary input was checked in the author-hosted Beffara–Duminil-Copin PDF, Theorem 1 and its \(q=2\) discussion on the opening two pages, and in the abstract of arXiv:1010.0526v3. This is a theorem-statement check, not a fresh audit of the entire planar proof. An attempted arXiv HTML/PDF retrieval was unavailable; the accessible author PDF supplied the theorem. The simple Ising/FK parameter conversion and interplane coupling comparison were recomputed here.

No finite numerical enumeration is needed to prove these elementary inequalities. A separate non-author mathematical review must check the exact proof and the scope of the conditional calibration before adoption. The original main problem is not resolved by a conditional criterion.

The next usable target is specific: find base events with positive probability under the **original** full Gaussian source and original parity distribution, together with reserve-certificate distributions whose intersection energies in NB6 stay bounded. An averaged proof can use typical parity geometry unavailable on the rare fibers above. A susceptibility-scale base mass theorem, a conditional collision mean, or occupied branching alone does not yet give that target. Fixed-power normalization, full-mesh uniqueness, the non-Gaussian amplitude and complete conformal covariance remain separate obligations.
