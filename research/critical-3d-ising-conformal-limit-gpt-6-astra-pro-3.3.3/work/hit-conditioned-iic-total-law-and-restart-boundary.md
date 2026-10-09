# Hit-conditioned IIC totals and the missing vacuum in a restart

Ising 3.3.3; HR-v1; transport_review; 2026-10-09 UTC. Author candidate for complete nonauthor review. Root posed the scale-meeting question and requested that these proof claims receive a full review; root supplied no switching, limiting, or square-graph calculation. The author also wrote AR, GM, BI, MI and LM. Their frozen proofs and independent reviews remain unchanged.

The investigation sought an improvement of LM's internal IIC meeting lower bound under the original Gaussian pair prior. It has not obtained such an improvement. It instead identifies the complete total-current law after a deterministic hit: the vacuum is replaced by a short sourced current, while the infinite sourced current moves to the hit vertex. An exact four-edge calculation shows that a general support-domination rule cannot replace that short current by a vacuum. This is a finite-current obstruction to one proposed proof step, not a counterexample to meeting of the actual full-lattice IICs, not a counterexample to a full-lattice domination assertion, and not a payment of MI's remaining costs.

## 1. Laws and the conditional-total statement

Throughout the infinite model is the original zero-field nearest-neighbor critical free Ising model on \(\mathbb Z^3\), with covariance \(G(x)=\langle\sigma_0\sigma_x\rangle\). Every present edge has coupling \(\beta_c>0\), and \(G(0)=1\). For a finite even source set \(A\), \(Q^A\) denotes its infinite free current law. Physical repeated marks cancel only in \(A\); in particular \(Q^{aa}=Q^\varnothing\). Let \(\mathsf J^a\) be the **single-color** current IIC with one retained source at \(a\), defined by Panis's original far-endpoint local limit. Define
\[
 \mathsf I^a=\mathsf J^a\otimes Q^\varnothing,
 \qquad N=n_1+n_2,
 \qquad C_a=C_a(N),
 \tag{HR1}
\]
where \(C_a\) is the complete positive-union component of the physical root. Positive even counts remain positive edges. The tensor product in HR1 means an independent vacuum; a singleton source is not a normalized finite free current source.

For any fixed \(a,y\in\mathbb Z^3\), independently sample
\[
 k\sim Q^{ay},\qquad \ell\sim\mathsf J^y.
 \tag{HR2}
\]
The statement is equality of laws on the full countable product of **total integer counts**:
\[
 \boxed{\quad
 \mathcal L_{\mathsf I^a}(N\mid y\in C_a)
   =\mathcal L_{Q^{ay}\otimes\mathsf J^y}(k+\ell).
 \quad} \tag{HR3}
\]
The conditioning has positive probability \(G(y-a)\), by AR17 and a finite-path lower bound. Equivalently, for every bounded measurable function \(F\) of the complete total array,
\[
 E_{\mathsf I^a}[1_{\{y\in C_a\}}F(N)]
 =G(y-a)E_{Q^{ay}\otimes\mathsf J^y}F(k+\ell).
 \tag{HR4}
\]
No equality of the original ordered color arrays is asserted. The original second color is vacuum; the second color in HR2 is sourced at infinity. Conditional recoloring is exactly why one must distinguish the total law from the original color record. At \(y=a\), HR3 reduces to commutativity of the sum of an independent vacuum and the original single-color IIC, and the conditioning event is certain.

## 2. The old finite switching identity, with a general total test

On a finite connected free graph \(H\), write \(Z_H^A\) for the unnormalized current sum and \(G_H(u,v)=Z_H^{uv}/Z_H^\varnothing\). Ordinary switching, in exactly AR3's physical-mark convention, gives
\[
 G_H(a,b)E_H^{ab,\varnothing}
       [1_{\{a\leftrightarrow y\}}F(n_1+n_2)]
 =G_H(a,y)G_H(b,y)E_H^{ay,by}F(n_1+n_2).
 \tag{HR5}
\]
Initially take any bounded total-cylinder test. The finite identity itself allows every bounded total test. A decomposition into sources \(ay,by\) is feasible precisely when the total with source \(ab\) connects \(a\) to \(y\); the total already connects \(a\) and \(b\) when they are distinct. This is the old switching mechanism, not a new coefficient inequality.

All three physical marks may collide. At \(a=b\), the right law is \(Q_H^{ay}\otimes Q_H^{ay}\); at \(a=y\) or \(b=y\), one switched current is vacuum and the left event is certain. At three equal marks both products are vacuum products. The length-zero path convention retains the root.

Keep \(a,b,y\) and the cylinder fixed while taking free outer boxes to \(\mathbb Z^3\). AR's inherited FE complete-record TV passes the connection event jointly with local counts: include all cylinder endpoints as additional fixed marks in the finite list of recorded components, so every cylinder edge count is recorded whether or not it lies in the source component. The same FE statement applies to the switched fixed sources \((ay,by)\). Spin normalizers converge to their strictly positive values. Thus HR5 holds under the original infinite finite-source laws, with no endpoint-uniform exhaustion claim. This is the fixed-source passage already used in AR, with its general bounded-cylinder test retained.

## 3. The original Gaussian mixture and the tilted far-source weights

It suffices to prove HR4 at \(a=0\); translation will give every other fixed root. Introduce an auxiliary width \(s\to\infty\), distinct from the original meeting scale \(R\). Use precisely AR's original physical marked experiment, and translate its first mark to zero:
\[
 w_s(x)=e^{-|x|_2^2/(2s^2)},\quad
 V_s=\sum_{a,b}w_s(a)w_s(b)G(b-a),\quad
 L_s(d)=\sum_a w_s(a)w_s(a+d),
\]
\[
 q_s(d)=\frac{L_s(d)G(d)}{V_s},\qquad
 \mathcal Q_s=\sum_dq_s(d)(Q^{0d}\otimes Q^\varnothing).
 \tag{HR6}
\]
The physical prior is still \(w_s(a)w_s(b)G(b-a)/V_s\). All its repeated-source sectors are included. This auxiliary family constructs the already specified IIC; it does not replace the \(\pi_R^{\otimes2}\) in the later meeting problem or choose a new SQ subsequence.

Put, for the fixed observer \(y\),
\[
 K_s(y)=\sum_d L_s(d)G(d-y),\qquad
 \widetilde q_{s,y}(d)=\frac{L_s(d)G(d-y)}{K_s(y)}.
 \tag{HR7}
\]
All terms are nonnegative and the denominator is positive. The tilted weights in HR7 are a probability law, not the original endpoint law. They occur only on the switched side of an exact identity. Multiplying the infinite HR5 by \(L_s(d)/V_s\), then summing absolutely, yields
\[
 E_{\mathcal Q_s}[1_{\{y\in C_0\}}F(N)]
 =G(y)\frac{K_s(y)}{V_s}
   \sum_d\widetilde q_{s,y}(d)
        E_{Q^{0y}\otimes Q^{dy}}F(k+\ell).
 \tag{HR8}
\]
For signed bounded \(F\), absolute convergence follows from its supremum norm and the finite positive total masses. No factor \(G(d)\) is discarded: it cancels against exactly the one in HR6. The short-current factor is the same \(Q^{0y}\) for every \(d\), so its independence is preserved in this mixture.

AR10 and AR16 give the exact normalizer control
\[
 0<K_s(y)\le V_s,\qquad K_s(y)/V_s\longrightarrow1
 \quad(s\to\infty,\ y\text{ fixed}).
 \tag{HR9}
\]
The input is covariance Cauchy--Schwarz and the Gaussian translation bound; no pointwise far-endpoint ratio \(G(d-y)/G(d)\to1\) is assumed. Here \(K_s(0)=V_s\). For every fixed finite set \(D\), Gaussian Cauchy--Schwarz gives \(L_s(d)\le\sum_aw_s(a)^2\le Cs^3\) for \(s\ge1\), whereas the old Gaussian comparison gives \(V_s\ge c s^3\lambda_s\), with \(\lambda_s=\sum_xw_s(x)G(x)\to\infty\). Therefore
\[
 \sum_{d\in D}\widetilde q_{s,y}(d)
 \le\frac{C|D|s^3}{K_s(y)}\longrightarrow0.
 \tag{HR10}
\]
This is escape of the actual tilted **far-source** weights. It is not an escape claim for the current component or its observation window. HR9 supplies the normalization required in HR10; the argument does not normalize by an unproved source ratio.

## 4. Passing both sides, including the complete conditioning event

Fix a finite total-count cylinder \(F\). Panis Theorem 3.1's direction-independent local limit, in its one-color case, says \(Q^{dy}\to\mathsf J^y\) on every fixed finite edge set as \(|d-y|\to\infty\). This is the same primary local-limit contract used in AR and recorded for finite products in IT §3. The current state space on a finite edge set is countable discrete; convergence on its events, or pointwise atom convergence to a probability law, gives local TV. Tensoring with the fixed independent \(Q^{0y}\) and applying the local addition map retains TV convergence. For any tolerance choose a fixed displacement threshold first. HR10 makes the tilted mass inside it vanish; outside it the local error is uniformly below that tolerance. Consequently
\[
 \sum_d\widetilde q_{s,y}(d)E_{Q^{0y}\otimes Q^{dy}}F(k+\ell)
 \longrightarrow E_{Q^{0y}\otimes\mathsf J^y}F(k+\ell).
 \tag{HR11}
\]
This step uses no window growing with \(s\). The exceptional term \(d=y\), where the second switched source cancels, is retained before the limit and is included in HR10.

The left side of HR8 contains a nonlocal event and needs its own passage. For a fixed sufficiently large \(L\), let \(H_L=\{0\leftrightarrow_{\Lambda_L}y\}\). Choose \(L\) also large enough to contain every edge of the cylinder. AR11 and the supremum norm of \(F\) give
\[
 \left|E_{\mathcal Q_s}[1_{\{y\in C_0\}}F(N)]
       -E_{\mathcal Q_s}[1_{H_L}F(N)]\right|
 \le 2\|F\|_\infty S_L(y),
 \tag{HR12}
\]
uniformly in \(s\), for \(L\ge2|y|_\infty+2\). Here \(S_L(y)\) is AR's six-reflection sum, tending to zero for this fixed \(y\). The joint test \(1_{H_L}F(N)\) is local. AR's original local mixture passage therefore sends it to its expectation under \(\mathsf I^0\) as \(s\to\infty\). Under that already constructed law \(H_L\uparrow\{y\in C_0\}\); bounded convergence removes \(L\) afterwards. Thus the left side of HR8 tends to the left side of HR4. This is joint convergence with the conditioning event, not inference from convergence of its one-point probability alone.

Combining HR9, HR11 and HR12 proves HR4 for every bounded total cylinder. Cylinder indicators form a generating pi-system of the countable total-current product. Equality of the two finite measures on this system extends to its full sigma-field. Both measures have mass \(G(y)\); this follows either by setting \(F=1\) in the same proof or by AR17. Dividing by this positive mass proves HR3 for every bounded measurable total test. Translation gives every fixed \(a\). No random observer is substituted in this proof.

The right side has a useful consistency check. A free current with finite source \(ay\), \(a\ne y\), connects its two sources almost surely by the inherited FE finite-component passage. The sourced IIC at \(y\) has an infinite component there. Their sum therefore places \(a,y\) in the same infinite component. The statement also handles \(a=y\), using its length-zero path. This checks the support of the conditioning; it does not identify the two ordered colors on its left.

## 5. A fixed-coupling square forbids a general support replacement

Let \(H\) be the four-vertex square induced by the vertices \(0,e_1,e_1+e_2,e_2\) of the cubic lattice. Retain only that finite graph, with free boundary and uniform coupling \(J>0\). In particular \(J=\beta_c\) is allowed; there is no small-\(J\) limit in the conclusion. Let \(a,b\) be adjacent vertices. The two measures compared here are the **single-color** finite current laws \(Q_H^{ab}\) and \(Q_H^\varnothing\). Consider their common increasing support event
\[
 A_H=\{n_e>0\text{ for each of the four edges }e\}.
 \tag{HR13}
\]
Set \(C=\cosh J\), \(S=\sinh J\), \(E=C-1\). The even-count sum on an edge is \(C\), its positive-even sum is \(E\), and its odd-count sum is \(S\). There are two vacuum parity configurations on the square: no odd edges or all four odd edges. For adjacent sources the odd edges are either the direct edge or the other three-edge path. The exact partition sums and restricted sums are therefore
\[
 Z_H^\varnothing=C^4+S^4,\quad Z_H^\varnothing(A_H)=E^4+S^4,
 \qquad
 Z_H^{ab}=SC^3+S^3C,\quad Z_H^{ab}(A_H)=SE^3+S^3E.
 \tag{HR14}
\]
These are the full integer-current sums, not odd-support probabilities or bounded count truncations. Write \(u=1-\operatorname{sech}J=E/C\in(0,1)\); then \((S/C)^2=2u-u^2\). Division in HR14 gives
\[
 p_{ab}:=Q_H^{ab}(A_H)=\frac{2u^2}{1+2u-u^2},\qquad
 p_0:=Q_H^\varnothing(A_H)
 =\frac{u^2(2u^2-4u+4)}{1+4u^2-4u^3+u^4},
\]
\[
 \boxed{\quad
 p_0-p_{ab}
 =\frac{2u^2(1-u)^2(1+4u-2u^2)}
 {(1+2u-u^2)(1+4u^2-4u^3+u^4)}>0.
 \quad} \tag{HR15}
\]
The denominators are respectively \(1+(S/C)^2\) and \(1+(S/C)^4\); positivity is explicit. The numerator is positive for every \(0<u<1\), since \(1+4u-2u^2=3-2(1-u)^2>0\). Expanding the difference after removing its common factor \(u^2\) gives \(-4u^4+16u^3-18u^2+4u+2=2(1-u)^2(1+4u-2u^2)\), an independent algebraic sign check.

Consequently the positive support under \(Q_H^{ab}\) does not stochastically dominate that under \(Q_H^\varnothing\). The witness is increasing even for the full integer coordinate order. Thus no rule valid on every critical cubic retained graph can simply replace a short sourced current by a smaller vacuum support. HR15 says nothing by itself about stochastic order of the two corresponding laws on the **undeleted infinite** cubic lattice, about their sums with a particular infinite current, or about the specific event that two root components meet. Those are different assertions. It also leaves open more specialized conditional couplings or event-specific comparisons.

## 6. What this resolves in the scale-meeting investigation

Keep exactly MI's reference: draw \((a,b),(c,d)\sim\pi_R^{\otimes2}\), where \(\pi_R(a,b)=w_R(a)w_R(b)G(b-a)/V_R\) with the same complete Gaussian and original variance as HR6 at \(s=R\), then sample independent \(\mathsf I^a,\mathsf I^c\), retaining \(b,d\) as physical marks but not IIC sources. IT gives an almost-sure infinite intersection for each fixed root pair and hence for this countable mixture. LM gives an internal meeting lower bound \(c\vartheta_R\), where \(\lambda_R=\sum_xw_R(x)G(x)\), \(b_R=\sum_xw_R(x)G(x)^2\), and \(\vartheta_R=\lambda_R^2/(R^3b_R)\). Neither statement is changed here.

HR3 describes conditioning on a **fixed** hit. It is not a restart theorem after a predictable first hit chosen from the current, an arbitrary finite history, or a selected common vertex. Such a selection introduces additional information or weights. Even at a fixed hit the independent factor in HR3 is \(Q^{ay}\), not \(Q^\varnothing\). Adjoining an additional independent vacuum would make \(\mathsf J^y+Q^\varnothing\) available as a subconfiguration, but that changes the experiment. Doing so for each of two hit-conditioned IIC totals would use six colors instead of their four; no fee for this change has been paid. HR15 specifically rules out the proposed universal support shortcut for avoiding the extra colors.

EH's exact exterior disintegration has a different conditioning field: it first reveals the whole original infinite component, after which the unexposed currents are two vacua on its deleted complement. Revealing finite exterior components under that kernel does not generate fresh independent IIC continuation trials through expanding annuli. IT's conditional probability-one statement likewise concerns the global event. Its primary mixing input chooses an outer radius after each fixed inner radius and error, without a bound on their ratio. These old conclusions therefore do not supply a uniform finite-radius success hazard under the original failed-meeting histories.

In particular the research has not proved
\[
 \lim_{M\to\infty}\limsup_{R\to\infty,\ R\in\mathcal S}
       \Omega_R(M)=0,
 \qquad\text{or a stronger same-scale lower bound than }c\vartheta_R.
 \tag{HR16}
\]
Here \(\mathcal S\) is the already prescribed SQ family, and \(\Omega_R(M)\) retains MI's original definition and colors. Fixed-\(R\) convergence as \(M\to\infty\) remains valid but has not been commuted with that limsup. No new source law, regular-scale subfamily, or assumed lower bound for \(\vartheta_R\) is inserted. MI's one-sided finite-source discrepancy and its distinct augmentation gap also remain unpaid. The original non-Gaussian conformal-limit problem remains OPEN.

## 7. Sources, actual work and limit order

HR5 is AR3, and HR6–12 use AR9–17's normalizer, source escape, local mixture and reflected return contracts. The complete conditional-total identification retains those antecedents' credit. The single-color local IIC limit is Panis Theorem 3.1, used through the exact old AR/IT contract; there was no new primary lookup in this continuation and no claim that the present identity is a literature-first switching result. The square calculation is a direct four-edge parity sum. Its two expressions and sign were checked analytically; no numerical or symbolic mathematical program was used.

The order is fixed finite sources and cylinder, free-volume passage, the unchanged complete Gaussian source mixture at fixed \(s\), then \(s\to\infty\) at a fixed return box, then the return-box limit, then equality of full total-array measures. The meeting width \(R\) does not enter that construction. Equality on all total events after the construction does not supply a rate for events whose root, path window, or conditioning history grow with \(R\).

The source preparation was frozen before this manuscript. Its exact old texts and independent reviews are preserved; supplementary exploratory reads of GM and CK are listed separately and are not extra proof premises. The author gave root the conditional-law and square formulas before root requested a full candidate and review. Root's instructions and risk checks supplied no new proof step. NI's independent old-source preparation was separately frozen before receiving this candidate. No self-review, ancestor review vote, remote operation, received helper, or mathematical computation program is counted. The execution ledger records only the self-written metadata operations and actual reads. A full nonauthor review is required before adoption.
