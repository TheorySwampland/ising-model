# Gaussian scalar limits with nonvanishing complete-allocation recovery

Scratch research candidate, audit_scale, 2026-10-08 UTC. This is a new analytic development outside the repository, after the frozen finite-replication note. It is not independently reviewed. No batch21 or peer file is changed. Peer 3.3.3 supplies the exact physical subdivision-to-FK mechanism; the near-critical Gaussian core regime and the largest-component recovery argument below are new developments in this branch.

## Claim and limitation

There exists a sequence of genuine finite, connected, zero-field pair-Ising ferromagnets with finite positive edge couplings and nonnegative sources for which the normalized scalar source tends to a standard Gaussian in every fixed moment, the original fourth deficit tends to zero, and the complete physical allocation recovery satisfies
\[
 0<\delta_N\longrightarrow0,\qquad \Theta_N\longrightarrow\frac12.
 \tag{G1}
\]
The sources may additionally be made strictly positive at every vertex by finite perturbation. This refutes an unrestricted finite-model implication \(\delta\to0\Rightarrow\Theta\to0\), and in particular any unrestricted vanishing modulus for complete q-only recovery.

The recovered quantity is the complete nonlinear posterior hidden-sign overlap, not deterministic linear overlap. The models have growing complete-core degrees and growing subdivision couplings, and their source profile is not the prescribed Gaussian source on the fixed critical cubic model. This construction gives no counterexample to a recovery theorem restricted to that actual critical three-dimensional source class. It also does not refute a sufficiently weak, operator-normalized observation theorem.

## 1. Actual source recovery and a variational payoff

For two independent original replicas on any finite graph let
\[
 X=\sum_xw_x\sigma_x,\quad Y=\sum_xw_x\tau_x,\quad C=E X^2,
 \quad q=\sigma\tau.
\]
On the actual allocation law \(\mu\), define
\[
 m=E[(X^2+Y^2)/(2C)\mid q],\quad
 d=E[XY/C\mid q],\quad
 \Theta=E_\mu(d^2/m).
 \tag{G2}
\]
The mixture law on the full two-replica space has density
\[
 W=\frac{X^2+Y^2}{2C},\qquad E W=1,
\]
and its hidden-sign regression given the two replicas is
\[
 r_{\rm full}=\frac{2XY}{X^2+Y^2},
 \tag{G3}
\]
with value zero when both source variables vanish. Conditional projection onto q gives the recovery in (G2). For any bounded q-measurable real observer O,
\[
 \Theta\ge J(O):=
 E\left[\frac{2XY}{C}O-\frac{X^2+Y^2}{2C}O^2\right].
 \tag{G4}
\]
Indeed the right side is \(2E(dO)-E(mO^2)\), whose maximum over O is \(E(d^2/m)\). There is also the full-replica upper bound
\[
 \Theta\le B:=
 E\frac{2X^2Y^2}{C(X^2+Y^2)}.
 \tag{G5}
\]
Completing the square gives the exact equality
\[
 J(O)=B-E[W(O-r_{\rm full})^2].
 \tag{G6}
\]
These formulas remain true for a finer observation made of q and auxiliary coins that are conditionally independent of the hidden sign given the two original spins. The lower payoff will first be constructed with such a finite FK record, then realized by q alone on a different actual finite Ising graph. No reverse data-processing inequality on a fixed model will be used.

## 2. A triangular Curie--Weiss core with Gaussian source moments

Fix one exponent
\[
 \frac13<\alpha<\frac12,\qquad
 \epsilon_N=N^{-\alpha},\qquad
 \beta_N=1-\epsilon_N.
 \tag{G7}
\]
Use the complete graph on N core vertices, pair coupling \(K_{ij}=\beta_N/N\), and source \(w_i=1\). Write \(X=\sum_i\sigma_i\), \(Y=\sum_i\tau_i\). The one-replica law is proportional to \(\exp(\beta_N X^2/(2N))\).

The needed triangular Gaussian limit is proved here, not inferred from SF's fixed-\(\beta\) expansion. Append a variable
\[
 x\mid X\sim N(\beta_N X/N,\beta_N/N).
\]
Completing the square and summing the spins gives its marginal density proportional to
\[
 \exp[-Nx^2/(2\beta_N)]\cosh(x)^N.
\]
Set \(z=\sqrt{N\epsilon_N/\beta_N}\,x\). Its density is proportional to
\[
 e^{-z^2/2}e^{R_N(z)},\qquad
 R_N(z)=N\left[
 \log\cosh\!\left(\sqrt{\frac{\beta_N}{N\epsilon_N}}z\right)
 -\frac{\beta_N z^2}{2N\epsilon_N}\right].
 \tag{G8}
\]
The inequality \(\log\cosh u\le u^2/2\) gives \(R_N\le0\). Taylor expansion at each fixed z and \(N\epsilon_N^2\to\infty\) give \(R_N(z)\to0\). Thus dominated convergence, also after multiplication by any fixed polynomial in z, proves convergence of every fixed moment to its standard Gaussian value and convergence in law.

By the defining conditional Gaussian, there is an independent standard Gaussian Z with
\[
 z=\sqrt{\beta_N}\,\sqrt{\epsilon_N/N}\,X+\sqrt{\epsilon_N}\,Z.
 \tag{G9}
\]
The characteristic function identity proves convergence in law of \(\sqrt{\epsilon_N/N}X\) to a standard Gaussian. The moment identity in (G9), inductively in the degree, proves the same convergence of every fixed moment: the leading coefficient tends to one and all lower terms containing a positive power of \(\epsilon_N\) vanish. Odd moments are zero by symmetry. Consequently, for \(C_N=EX^2\),
\[
 C_N\sim\frac{N}{\epsilon_N},\qquad
 (X/\sqrt{C_N},Y/\sqrt{C_N})\ \Longrightarrow\ (Z_1,Z_2),
 \quad \delta_N=\frac{3C_N^2-EX^4}{2C_N^2}\to0,
 \tag{G10}
\]
with independent standard Gaussian \(Z_1,Z_2\), and with convergence of all fixed joint moments.

The deficit is strictly positive at each finite N. The repeated-label Lebowitz inequality makes each original fourth connected spin moment nonpositive; the all-equal contribution is \(\kappa_4(\sigma_i)=-2\). Summing the positive unit source weights therefore gives \(3C_N^2-EX^4\ge2N>0\). No sign is deduced merely from the Gaussian limit.

## 3. Actual overlap fluctuations are smaller than the scalar source

Write \(Q=\sum_i q_i=\sum_i\sigma_i\tau_i\). Exchangeability gives, for \(i\ne j\),
\[
 G_{ij}=\frac{C_N-N}{N(N-1)}.
\]
Independence of the two original replicas then yields exactly
\[
 E Q^2=N+\frac{(C_N-N)^2}{N(N-1)}
      =N+O(\epsilon_N^{-2})=O(N).
 \tag{G11}
\]
Let \(s_N=\sqrt{N/\epsilon_N}\). Since \(\alpha<1/2\),
\[
 Q/s_N\longrightarrow0 \quad\hbox{in }L^2,\qquad
 \epsilon_N N/s_N=\sqrt{N\epsilon_N^3}\longrightarrow0.
 \tag{G12}
\]
The second limit uses \(\alpha>1/3\). These two different exponent restrictions are both needed. Neither Q nor its color classes have been replaced by independent coin flips.

## 4. The actual FK coin record is four independent random graphs conditional on spins

Use precisely the finite original-spin FK record from SF: conditionally on \(\sigma,\tau\), an edge is independently open with probability
\[
 p_N=1-e^{-4\beta_N/N}
 \tag{G13}
\]
when both replicas agree across that edge; it is closed otherwise. Its graph is \(\Omega\). This is a normalized coin kernel appended to the original spin-product law, not a change of its marginal.

The four spin-pair cells have exact cardinalities
\[
 n_{ab}=\#\{i:\sigma_i=a,\tau_i=b\}
       =\frac{N+aX+bY+abQ}{4},\qquad a,b\in\{-1,1\}.
 \tag{G14}
\]
Conditioned on the two replicas, \(\Omega\) is the disjoint union of four independent \(G(n_{ab},p_N)\) graphs. Every component carries a constant allocation sign \(ab\). The q=+ color contains the two cells with a=b; the q=- color contains the other two.

Put \(U=X+Y\) and \(V=X-Y\), without the factor 1/2 in this section. Uniformly when \(|X|+|Y|+|Q|=o(N)\), expansion of (G13) gives
\[
 n_{ab}p_N-1
 =-\epsilon_N+\frac{\beta_N(aX+bY+abQ)}{N}+O(N^{-1}).
 \tag{G15}
\]
For each color, away from \(U=0\) or \(V=0\) at their natural scale, one cell is slightly supercritical and the other slightly subcritical. The offset \(-\epsilon_N\) is negligible on that scale by (G12).

## 5. Precisely the random-graph input that is used

The sole external random-graph input is the largest-component assertion of Nachmias--Peres, *Component sizes of the random graph outside the scaling window*, fixed arXiv:math/0610466v2, Theorem 2. For \(G(n,p)\), if \(\gamma=np-1>0\), \(\gamma\to0\), and \(n\gamma^3\to\infty\), its largest component divided by \(2n\gamma\) tends to one in probability. This is used for arbitrary deterministic sequences of the displayed parameters.

Primary text checked: the setup and Theorem 2 in the arXiv HTML introduction and the corresponding PDF first page. The paper's proof and its second-largest-component conclusion are not adopted or newly audited here. URLs:

* https://arxiv.org/html/math/0610466v2
* https://arxiv.org/pdf/math/0610466v2

The subcritical estimate needed below is elementary and is proved directly. If \(np=1-\gamma<1\), exploration from one vertex is dominated by a branching process with offspring \(\operatorname{Bin}(n,p)\), whose expected total progeny is \(1/\gamma\). Therefore
\[
 E\sum_C|C|^2=\sum_v E|C(v)|\le n/\gamma.
 \tag{G16}
\]
In particular the square of the largest component has this same expectation upper bound.

## 6. Largest components estimate the two squared color-source amplitudes

Let \(L_+\) and \(L_-\) be the largest component sizes of \(\Omega\) inside the q=+ and q=- colors, respectively, taking zero for an empty color. We claim
\[
 \frac{L_+-|X+Y|/2}{s_N}\longrightarrow0,\qquad
 \frac{L_--|X-Y|/2}{s_N}\longrightarrow0
 \quad\hbox{in probability}.
 \tag{G17}
\]

Here are the details, including the random-parameter scope. Fix \(\eta>0\) and \(K<\infty\), and first restrict to
\[
 \eta\le |U|/s_N\le K,\qquad
 \eta\le |V|/s_N\le K.
 \tag{G18}
\]
Choose a deterministic \(\zeta_N\downarrow0\) such that
\[
 P(|Q|>\zeta_Ns_N)\to0,\qquad
 \epsilon_NN/s_N+1/s_N\le\zeta_N
\]
eventually. The last small \(1/s_N\) term simply absorbs the \(O(N^{-1})\) error in (G15) after division by \(s_N/N\); such a choice exists by (G12). On (G18) and \(|Q|\le\zeta_Ns_N\), each color's majority cell has \(n\sim N/4\) and
\[
 \gamma=np_N-1=\frac{|U|}{N}(1+o(1))
 \quad\hbox{or}\quad
 \frac{|V|}{N}(1+o(1)),
 \tag{G19}
\]
with the error uniform at fixed \(\eta,K\). Its minority cell has negative excess of the same magnitude. In particular \(\gamma\asymp_{\eta,K}s_N/N\), and
\[
 \gamma\to0,\qquad n\gamma^3\asymp_{\eta,K}
 \frac1{\sqrt{N\epsilon_N^3}}\longrightarrow\infty.
 \tag{G20}
\]
The external theorem implies uniformly over these allowable majority-cell sizes that the largest component equals \(2n\gamma(1+o_P(1))\). To justify this uniform use, if the supremum of a fixed error probability did not tend to zero, choose a deterministic violating parameter sequence. Its sizes and excesses obey (G20), contradicting that theorem. This is a sequential compactness argument, not an unproved quantitative rate or uniform extension into the critical window. As \(n\sim N/4\), (G19) gives \(2n\gamma=|U|/2+o(s_N)\), or its V counterpart.

For the minority cell (G16) and Markov give, uniformly on the same event,
\[
 P(L_{\rm minority}>a s_N\mid\sigma,\tau)
 \le \frac{n}{a^2\gamma s_N^2}
 \le C_{\eta,K,a}\sqrt{N\epsilon_N^3}\longrightarrow0.
 \tag{G21}
\]
Thus taking the larger of the two cell components gives (G17) on (G18).

Finally (G10) implies \((U/s_N,V/s_N)\) converges to \((Z_1+Z_2,Z_1-Z_2)\). These have continuous laws and are finite almost surely. First let N grow, then let \(\eta\downarrow0\) and \(K\uparrow\infty\). The discarded probability goes to zero, proving (G17) without imposing a conditioning on a probability-one limiting event.

No susceptibility sum, fourth component-mass asymptotic, joint distribution of all components, or uniform Curie--Weiss FK theorem is needed.

## 7. A bounded FK-record observer approaches full-replica recovery

Define the bounded \((q,\Omega)\)-measurable function
\[
 O_N=\frac{L_+^2-L_-^2}{L_+^2+L_-^2},
 \tag{G22}
\]
with value zero if the denominator vanishes. The function is allocation-odd: global allocation flip interchanges its two color component sizes. Equation (G17), the continuous mapping theorem away from the origin, and (G10) imply
\[
 O_N-\frac{2XY}{X^2+Y^2}\longrightarrow0
 \quad\hbox{in probability under the actual spin/coin law}.
 \tag{G23}
\]
Both terms lie in [-1,1]. The weights \(W_N=(X^2+Y^2)/(2C_N)\) are uniformly integrable, indeed uniformly bounded in \(L^2\) by (G10). Hence
\[
 E[W_N(O_N-r_{\rm full})^2]\longrightarrow0.
 \tag{G24}
\]
For example split according to whether the squared difference exceeds a fixed threshold; its boundedness and Cauchy--Schwarz control the exceptional event, then let the threshold tend to zero.

The full-replica ceiling satisfies
\[
 B_N=E\frac{2Z_N^2(Z_N')^2}{Z_N^2+(Z_N')^2}
 \longrightarrow\frac12,\qquad
 Z_N=X/\sqrt{C_N},\quad Z_N'=Y/\sqrt{C_N}.
 \tag{G25}
\]
The integrand is continuous with value zero at the origin and bounded by \((Z_N^2+(Z_N')^2)/2\), a uniformly integrable family. To compute its Gaussian mean use polar coordinates: for independent standard Gaussians the squared radius has mean 2 and the independent uniform angle has \(E(\cos^2\theta\sin^2\theta)=1/8\); the expectation of twice their product is 1/2.

By (G6), (G24) and (G25), the actual finite FK-record payoff satisfies
\[
 J_N(O_N)\longrightarrow\frac12.
 \tag{G26}
\]
This is still a statement on a finer record of the core model. The next step is essential to turn it into a physical q-only conclusion.

## 8. Exact edge subdivision turns the record into physical allocation data

For each fixed finite N, apply peer SF's edge subdivision to every core edge. Put \(u_N=\tanh(\beta_N/N)\) and replace each core edge with its private path of L edges of coupling
\[
 J_{N,L}=\operatorname{atanh}(u_N^{1/L}).
 \tag{G27}
\]
Keep source one on the core and zero on all added vertices. Integrating the path interiors preserves the entire original core-spin marginal, separately in both independent replicas. Consequently \(C_N,\delta_N\) and every scalar source moment are unchanged for every finite L.

Given the physical allocation \(q^{(L)}\) on the whole subdivided graph, define the core edge record \(\Omega_L\) by opening an edge exactly when its entire path has constant allocation. Peer SF's finite conditional formula states that, if both endpoint spin products on that edge equal \(r\in\{-1,1\}\),
\[
 P(e\in\Omega_L\mid\sigma_{\rm core},\tau_{\rm core})
 =\frac{2(a_L+r u_N)}{(1+r u_N)^2},\qquad
 a_L=\left(\frac{1+u_N^{2/L}}2\right)^L\longrightarrow u_N.
 \tag{G28}
\]
If the two endpoint products differ, this probability is zero. Distinct path interiors are conditionally independent. The r=+ limit is \(1-e^{-4\beta_N/N}=p_N\), and the r=- limit is zero. Thus for this fixed finite core
\[
 (\sigma_{\rm core},\tau_{\rm core},q_{\rm core},\Omega_L)
 \ \Longrightarrow\
 (\sigma_{\rm core},\tau_{\rm core},q_{\rm core},\Omega)
 \quad(L\to\infty).
 \tag{G29}
\]
This is convergence of measures on a fixed finite state space. All needed finite formulas and path independence were fully read in SF; no convergence uniform in N is presumed.

Compute the two largest color component sizes of \(\Omega_L\) and substitute them into (G22). The resulting \(O_{N,L}\) is a bounded deterministic function of the genuine full allocation \(q^{(L)}\). For fixed N the payoff integrand in (G4) is a bounded function on the finite state space of (G29), so
\[
 J_{N,L}(O_{N,L})\longrightarrow J_N(O_N)
 \quad(L\to\infty).
 \tag{G30}
\]
Choose a finite \(L_N\) so that the absolute difference in (G30) is at most \(1/N\). The actual q-only recovery on that finite subdivided graph then obeys
\[
 B_N\ge\Theta_{N,L_N}
 \ge J_{N,L_N}(O_{N,L_N})
 \ge J_N(O_N)-1/N\longrightarrow\frac12.
 \tag{G31}
\]
The left endpoint also tends to 1/2 by (G25), proving (G1). The order is the explicitly chosen triangular core sequence, followed, at each finite N, by a separate sufficiently large finite subdivision. It is not the fixed-\(\beta\) order used by SF to prove its weaker variance-ratio theorem; the new triangular source control was proved separately in Section 2.

## 9. Positive-source perturbation and exact limitations

Each subdivided complete core is connected. If strictly positive weights at every vertex are required, perturb its zero weights to sufficiently small positive numbers. At a fixed finite graph all original moments, the positive variance normalization, every positive-probability allocation conditional density and the finite recovery sum vary continuously with those weights. One may choose the perturbation so that
\[
 |\Theta_N^{\rm pert}-\Theta_{N,L_N}|<1/N,\qquad
 |\delta_N^{\rm pert}-\delta_N|<\min(\delta_N/2,1/N).
 \tag{G32}
\]
To retain the stated Gaussian moment limit as well, require in addition an error below \(1/N\) in every normalized source moment of degree at most N. This is a finite list of continuous functions for each N. The perturbation may therefore meet all conditions simultaneously. All weights then are strictly positive, and the conclusions of (G1) and the fixed-moment Gaussian limit remain unchanged.

No uniform lower bound for those added weights, no uniform upper coupling bound, no uniform degree bound and no fixed spatial source profile result from this perturbation. The large complete-core degrees and the chosen large path couplings distinguish the examples from the original critical nearest-neighbor cubic model. The proof concerns complete nonlinear recovery. It does not show a deterministic linear observer above 1/3 and must not be quoted as doing so.

The actual original scalar law becomes Gaussian while a changing physical allocation observation retains asymptotically one half of the hidden-sign squared regression norm. This demonstrates precisely why scalar Gaussian approximation alone cannot yield a general complete-allocation vanishing theorem. It does not replace a field limit, establish conformal invariance, or decide any critical cubic non-Gaussian amplitude.

## 10. Provenance and present review boundary

The pinned peer snapshot is 08c9a2bfb9d68af4985323a87780c2e4225a1098. The following were freshly read in full before this construction:

* Peer 3.3.3 work/subdivision-fk-even-mode-counterexample.md, blob 1dd4bd7c9ec30095da6f857bcedc54064ed7a26a, SHA256 eed077f3b57f5179ca4168fd83c587ed360db366698df9d4e64e1ee205f43f6b.
* Its complete nonauthor review work/review-subdivision-fk-even-mode-counterexample.md, blob 06d7e062cfb6d544105f38871b00838f8bbbc47c, SHA256 0778940132f234e43e1d573d5c443d8867df78afb24c3e893f482ad51617014e.

The repository prefix for both is research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/. Exact scratch copies are next21-source-0.md and next21-source-1.md. The inherited finite FK coin construction, path preservation and finite-state convergence are SF's results. Its authors are foundation_audit and that unit's root; transport_review supplied its independent review. Their full proof was read directly, and the exact path probability and limiting coin kernel needed here were reconstructed. The old SF checker was not rerun.

The source-recovery payoff is the own-unit MR/RL/AR hidden-sign law, with its elementary conditional-expectation proof repeated in Section 1. Its upstream infinite-volume completion is not used. The external ER largest-component theorem is sourced at its exact statement in Section 5, not attributed to peer SF or to a new proof by this branch.

The new ingredients developed here are the specific exponent window, its uniform Hubbard dominated-convergence argument, the exact four-cell reduction and scale comparison, the largest-component bounded observer, its weighted recovery convergence, and the subsequent diagonal finite subdivision. These have not yet received nonauthor mathematical review. No new or old program was executed to support the claim. The proof is analytic; a finite numeric fixture would not establish its growing-model limits.

Peer 3.3.6 Gaussian weak-observation main and review were also freshly read in full as recorded in the separate replication note. Their missing averaged posterior-kernel bound is not assumed here, and the present full-observation construction does not answer their properly normalized weak-channel question.
