# P23: marked extinction, cross-Wick domination, and escape from an early query horizon

2026-10-08 UTC. Ising 3.3.1. Scratch derivation by `p23_tail`, with the root contributions identified in §9. Repository files and every other unit remained read-only. This manuscript is a candidate for nonauthor review, not a claim that the original non-Gaussian conformal-limit problem has been solved. O1–O5 remain open.

The new finite statement identifies the four-mark marginal of first-colour source extinction. It is dominated coefficientwise by the two cross-Wick pairing measures, with an exact nonnegative missing mass between one and two times the fourth deficit. This is a comparison of marked **expected response**, not a pointwise comparison of bridge responses or a change of the original source law used to evaluate capture.

In the actual infinite critical lattice, extinction within the first \(n\) queries forces a cross pair of marks to lie within distance \(2n\). The marked comparison then gives an explicit upper bound for early extinction. It vanishes for each fixed query horizon as the full Gaussian scale grows; inherited susceptibility estimates extend this to \(n=o(L^{2/3})\). On a hypothetical vanishing-deficit sequence, essentially the entire normalized first-colour response therefore lies after these early horizons. This pays a precise localization statement while showing why the P22 fixed-scale killed-tail argument cannot be read as a uniform truncation over growing scales.

Adopted local input: [SE](ns-two-color-source-extinction.md), [KS](killed-source-critical-passage.md), [SP](single-stop-prediction-budget.md), [EP](retained-boundary-trial-memo.md), and the [complete-component deletion identity](two-source-deletion-stability.md). The optional actual-lattice power estimate is inherited from [cubic nonlinear excess](cubic-nonlinear-excess.md), with its [source record](../input/sources/cubic-nonlinear-excess.json); the qualitative divergence passage is in the [NS source-confinement review](review-ns-source-domain-confinement.md).

## 1. Original experiment and coefficientwise response

Start with a finite connected loopless free zero-field Ising graph \(G\), all present edges carrying the same finite coupling \(J>0\), and \(0\ne w\ge0\). Let
\[
g(S)=\langle\sigma_S\rangle_G,\qquad G_{ab}=g(a\triangle b),
\qquad V=\sum_{a,b}w_aw_bG_{ab},
\qquad \delta=\frac{-\kappa_4(M_w)}{2V^2}.
\tag{ME1}
\]
All singleton expressions are symmetric differences. Ordered repetitions are retained. Connectedness implies \(G_{ab}>0\), including \(a=b\).

Use exactly P21 SP2's source law: draw \((a,b)\) with probability \(w_aw_bG_{ab}/V\); sample independent sourced-plus-vacuum current parities; run the simultaneous two-colour NS rule driven by the original charges \((a\triangle b,\varnothing)\). The terminal actual graph is \(H_\beta=G\setminus F_\beta\). No complete current component replaces this graph. Put
\[
\ell_\beta=1-V_{H_\beta}(w)/V.
\]

At a feasible original prefix with residual graph \(H_k\) and original residual source \(S_{j,k}\), define the response for one ordered target pair by
\[
r^{xy}_{j,k}=
\frac{g_{H_k}(S_{j,k}\triangle x\triangle y)}{g_{H_k}(S_{j,k})}.
\tag{ME2}
\]
Let \(d^{xy}_{j,k}\ge0\) be its one-step extinction drift, defined by SE4 with only that target pair retained, and let
\[
T_j(a,b;x,y)=E_{G}^{ab,0}\sum_{k<\tau}d^{xy}_{j,k}.
\tag{ME3}
\]
The original \(P_G^{ab,0}\) history law in this expectation does not depend on \(x,y\). The target pair indexes a response, not a new physical source experiment. Summing \(w_xw_y d^{xy}_{j,k}\) gives the P22 loss \(\mathcal L_{j,k}\), and summing over the queries gives \(\mathcal X_j\).

The finite SE telescoping proof applies coefficientwise, because every discarded-branch numerator is nonnegative. Both colours have the same terminal response \(G_{H_\beta}(x,y)\). Consequently
\[
\begin{aligned}
T_1(a,b;x,y)&=\frac{g(a\triangle b\triangle x\triangle y)}{G_{ab}}
-E^{ab,0}G_{H_\beta}(x,y),\\
T_2(a,b;x,y)&=G_{xy}-E^{ab,0}G_{H_\beta}(x,y).
\end{aligned}
\tag{ME4}
\]
If \(a=b\), the stop is at zero and both \(T_j\)'s vanish. If \(x=y\), the response in ME2 is identically one and again both drifts vanish. No terms are removed from later sums on either account.

## 2. A coefficientwise cross-Wick sandwich

Define the nonnegative fourth-defect coefficient
\[
\mathcal D_{abxy}=G_{ab}G_{xy}+G_{ax}G_{by}+G_{ay}G_{bx}
-g(a\triangle b\triangle x\triangle y)\ge0.
\tag{ME5}
\]
This is the finite Lebowitz/switching sign, with repetitions. Also define
\[
\mathcal R_{abxy}=G_{ax}G_{by}+G_{ay}G_{bx},
\qquad B_{abxy}=G_{ab}T_2(a,b;x,y).
\]

The adopted complete marked-component identity, two-source-deletion-stability.md (7), is
\[
G_{xy}-E^{ab,0}G_{G\setminus K}(x,y)
=\frac{\mathcal D_{abxy}}{2G_{ab}}.
\tag{ME6}
\]
Here \(K\) is the complete positive component of the **same** sourced-plus-vacuum currents. Covariance at a removed coordinate is zero, including on the diagonal. Every queried edge touches the exposed core, and the core is contained in \(K\). Thus the actual remaining graph \(H_\beta\) contains the induced graph \(G\setminus K\), with all source coefficients retained. GKS and the zero extension give, record by record,
\[
G_{H_\beta}(x,y)\ge G_{G\setminus K}(x,y).
\]
It follows that
\[
\boxed{\quad 0\le B_{abxy}\le\frac12\mathcal D_{abxy}.\quad}
\tag{ME7}
\]
The factor \(1/2\) is important; merely using a scalar averaged deletion bound would lose this coefficientwise information.

Subtracting the two identities in ME4 and using ME5 yields
\[
G_{ab}T_1=\mathcal R_{abxy}-\mathcal D_{abxy}+B_{abxy}.
\tag{ME8}
\]
Hence
\[
\boxed{
\frac12\mathcal D_{abxy}
\le \mathcal R_{abxy}-G_{ab}T_1(a,b;x,y)
\le \mathcal D_{abxy}.}
\tag{ME9}
\]
In particular \(0\le G_{ab}T_1\le\mathcal R_{abxy}\). This upper comparison holds **after averaging the entire original history at fixed marks**. It does not bound an individual bridge response and does not compare a source-inserted potential to an ordinary potential on a single record.

## 3. The exact marked finite measure

On ordered quadruples put \(\theta_{abxy}=w_aw_bw_xw_y/V^2\), and define finite measures by their point masses
\[
\begin{aligned}
\nu_j(abxy)&=\theta_{abxy}G_{ab}T_j(a,b;x,y),\\
\Xi(abxy)&=\theta_{abxy}\mathcal R_{abxy},\\
\mathfrak D(abxy)&=\theta_{abxy}\mathcal D_{abxy}.
\end{aligned}
\tag{ME10}
\]
These are measures of expected extinction, not alternative laws under which the original \(q_\beta\) may be evaluated. In particular
\[
\|\nu_j\|=E_\mu\mathcal X_j/V,
\qquad \|\mathfrak D\|=2\delta,
\qquad \|\Xi\|=2.
\]
ME7–ME9 are exactly
\[
\boxed{
0\le\nu_2\le\tfrac12\mathfrak D,\qquad
\nu_1=\Xi-\mathfrak D+\nu_2,\qquad
\tfrac12\mathfrak D\le\Xi-\nu_1\le\mathfrak D.}
\tag{ME11}
\]
Thus **\(\nu_1\le\Xi\) coefficientwise as a four-mark marginal**. No measure domination on the joint mark-and-history space, or on the terminal record \(\beta\), is asserted. The total variation mass norm of their difference is known exactly, since that difference is nonnegative:
\[
\boxed{
\|\Xi-\nu_1\|_{\mathrm{var}}
=2\delta-E_\mu\ell_\beta\in[\delta,2\delta].}
\tag{ME12}
\]
Here the variation mass norm of a signed measure is the sum of absolute point masses; no probability-normalized half factor is used. On a vanishing-deficit sequence the first-extinction mark measure converges, in this explicit sense, to the mass-two cross-Wick measure. If \(m_1=2-2\delta+E\ell>0\), the corresponding probability statement is
\[
\operatorname{TV}_{\sup A}\!\left(\nu_1/m_1,\Xi/2\right)
\le(2\delta-E\ell)/2\le\delta.
\tag{ME12a}
\]
Indeed \(\Xi/2=(m_1/2)(\nu_1/m_1)+(\Xi-\nu_1)/2\), and the latter nonnegative summand has mass \((2-m_1)/2\). The law \(\Xi/2\) is the equal mixture of the two crossed arrangements of independent original pair probabilities in ME14. This normalized interpretation still concerns only the four marks and does not change the actual \(\mu\) used for capture.

For clarity, define the original ordered physical pair probability and its first marginal by
\[
\pi(a,b)=\frac{w_aw_bG_{ab}}V,
\qquad F(a)=\sum_xw_xG_{ax},
\qquad \rho(a)=\frac{w_aF(a)}V.
\tag{ME13}
\]
Then \(\Xi\) is the sum of two products of actual pair probabilities:
\[
\Xi(abxy)=\pi(a,x)\pi(b,y)+\pi(a,y)\pi(b,x).
\tag{ME14}
\]
In particular its \((a,b)\) marginal is \(2\rho(a)\rho(b)\), and its \((x,y)\) marginal is the same independent product. For every nonnegative function \(f(a,b)\),
\[
\boxed{
E_\mu\!\left[\frac{\mathcal X_1}{V}f(a,b)\right]
\le2\sum_{a,b}\rho(a)\rho(b)f(a,b).}
\tag{ME15}
\]
The nonnegative missing mass in this two-mark marginal also sums to \(2\delta-E\ell\). Equivalently, at each fixed original pair,
\[
E^{ab,0}\mathcal X_1/V
\le \frac{2F(a)F(b)}{VG_{ab}}.
\tag{ME16}
\]
The inverse correlation survives in this conditional expectation. Source averaging changes its weighted mark marginal to an independent product; it does not make it a bounded density on the original history law.

## 4. Critical passage and a first-killing representation

Now take the actual unique infinite critical free state on \(\mathbb Z^3\), at the exact positive finite critical coupling. First fix all four marks. P22 KS4–KS9 pay the unbounded response tail, so ME4 holds for the actual infinite original stop. The complete-component identity ME6 passes through connected free boxes at these fixed marks by the inherited finite complete-component localization: its covariance terms are in \([0,1]\), and the complete marked component is finite almost surely. The actual graph inequality used in ME7 is unchanged. Therefore ME7–ME16 hold at fixed marks in this infinite state.

For any fixed summable nonnegative \(w\ne0\), restore the sums by Tonelli. The right-hand side \(\Xi\) has mass two and dominates the response measure. The full Gaussian \(w_L(z)=\exp[-|z|_2^2/(2L^2)]\) is such a source for each fixed real \(L>0\). All statements below are made in this already constructed infinite law. The finite-box boundary is not silently used as an extra enclosing cut.

There is also an exact first-killing interpretation. For fixed \(a,b,x,y\), sample the changed first-colour source \(a\triangle b\triangle x\triangle y\) and an independent vacuum colour. Drive the algorithm by the original charges \(a\triangle b,\varnothing\), and kill it at the first reveal for which an original residual source becomes infeasible. This is exactly KS4's first-colour auxiliary experiment, with no changed query rule. Write \(\widehat\kappa\) for its killing query number and set \(\widehat\kappa=\infty\) if it stops normally. Prefix cancellation gives
\[
\nu_1^{\le n}(abxy)
=\theta_{abxy}g(a\triangle b\triangle x\triangle y)\,
\widehat P^{(1)}_{abxy}\{\widehat\kappa\le n\},
\tag{ME17}
\]
where the left side is obtained by retaining the drifts from at most the first \(n\) original queries. The equality follows by cancelling the original residual normalizer against the same changed-source numerator on each feasible prefix. At the killing step the forbidden original branch is retained with its changed-law probability. Summing first-killing prefixes gives ME17, with no assumption about a finite expected stopping time. The unchanged second colour cannot be the infeasible colour under this auxiliary law.

In particular \(0\le\nu_1^{\le n}\le\nu_1\le\Xi\) coefficientwise. This inequality can be used for a history event **only when that event has been shown to imply a specified four-mark constraint**. General colour-sensitive NS events are not union-measurable current events, so the ordinary switching comparison for union events would not justify substituting independent pair-current histories here.

## 5. Uniform Gaussian mark localization

For the translation-invariant covariance write
\[
F_L(z)=\sum_xG(z-x)w_L(x),\qquad
\Theta_L=F_L(0),\qquad
\chi_r=\sum_{|z|_\infty\le r}G(z).
\tag{ME18}
\]
The Gaussian potential bounds reconstructed in EP12 are
\[
w_L(z)\Theta_L\le F_L(z)\le\Theta_L,
\qquad
\Theta_L\sum_z w_L(z)^2\le V_L
\le\Theta_L\sum_z w_L(z).
\tag{ME19}
\]
For the upper potential bound, positive definiteness of \(G\) gives a positive Fourier spectral measure, and the discrete Gaussian has nonnegative Fourier transform. Evaluating their convolution at \(z\) is therefore at most its value at zero. For the lower bound, evenness gives

\(F_L(z)=w_L(z)\sum_xG(x)w_L(x)\cosh(z\cdot x/L^2)\).

Both Gaussian sums in ME19 are of order \(L^3\), uniformly for real \(L\ge1\). Consequently
\[
\rho_L(z)\le C L^{-3}w_L(z).
\tag{ME20}
\]

Every individual mark marginal of the mass-two measure \(\Xi_L\) is \(2\rho_L\). Thus, for \(R\ge1\),
\[
\nu_{1,L}\{\max(|a|_\infty,|b|_\infty,|x|_\infty,|y|_\infty)>RL\}
\le C e^{-R^2/4}.
\tag{ME21}
\]
The constants are independent of \(L\ge1\). This is a uniform tail for the **marks**; it says nothing by itself about how far their changed-source current components travel.

Let
\[
s_L(r)=\pi_L\{|a-b|_\infty\le r\},\qquad
h_L(r)=(\rho_L\otimes\rho_L)\{|a-b|_\infty\le r\}.
\]
Cauchy–Schwarz gives \(\sum_a w_L(a)w_L(a+z)\le\sum_a w_L(a)^2\). ME19 and ME20 therefore give
\[
s_L(r)\le\frac{\chi_r}{\Theta_L},
\qquad
h_L(r)\le C\frac{(r+1)^3}{L^3}.
\tag{ME22}
\]
Since the \((a,b)\) and \((x,y)\) marginals of \(\Xi_L\) are independent products, ME15 also yields
\[
\nu_{1,L}\{|a-b|_\infty\le r\},\quad
\nu_{1,L}\{|x-y|_\infty\le r\}
\le C(r+1)^3/L^3.
\tag{ME23}
\]
No critical exponent or small-deficit assumption is needed for these bounds. In particular the source pairs that carry substantial first-extinction weight are macroscopically diffuse in this precise averaged sense; they need not have the same distribution as the original physical pair.

## 6. An early killing must be near a cross pair of marks

Consider ME17's auxiliary experiment on the full \(\mathbb Z^3\). Suppose its first killing occurs at query \(m\le n\), with queried edge \(e\). The original prefix up to query \(m-1\) is feasible. The same parity argument as SE11 implies that \(e\) is a bridge of the actual remaining graph before that query. The forbidden original branch can have positive shifted weight only if \(x\) and \(y\) are in different pieces \(U,W\) of this split.

Deleting finitely many edges from \(\mathbb Z^3\) leaves at most one infinite component: a sufficiently large box contains every deleted edge, and the lattice outside that box is connected. Hence one of \(U,W\), call it \(U\), is finite and contains one of \(x,y\). Its full lattice edge boundary satisfies
\[
\partial_E U\subseteq F_m,\qquad e\in\partial_E U,
\qquad |\partial_E U|\le m.
\tag{ME24}
\]

For any finite connected nearest-neighbour set \(U\subset\mathbb Z^3\),
\[
4(\operatorname{diam}_\infty U+1)\le |\partial_E U|.
\tag{ME25}
\]
To prove this, choose a coordinate attaining the largest span. Connectivity makes every intervening integer coordinate slice nonempty. Each slice is a finite nonempty subset of \(\mathbb Z^2\) and has at least four boundary edges in the other two coordinate directions. These are distinct edges of \(\partial_EU\) in distinct slices. Summing proves ME25.

Each queried vertex lies within graph distance \(m\) of \(\{a,b\}\): initially only these original marks are charged, and every queried odd edge propagates a charge by one edge from the already rooted queried core. Querying two zero bits creates no new charged vertex. This induction still holds under the changed law because the algorithm uses the original charges until killing. In particular the endpoint of \(e\) in \(U\) is within distance \(m\) of one of \(a,b\). Combining this with ME24–ME25 shows
\[
\widehat\kappa\le n\quad\Longrightarrow\quad
\min\{|a-x|_\infty,|a-y|_\infty,|b-x|_\infty,|b-y|_\infty\}\le2n.
\tag{ME26}
\]
The harmless factor two avoids floor conventions. This is a statement about a **query count**, not a bound on the completed core's radius. The use of a finite island is justified only after the infinite critical law is constructed; a free finite-box exterior is not counted as a queried boundary.

Let \(E_r\) be the four-mark event on the right side of ME26 with \(2n\) replaced by \(r\). Under the first product measure in ME14, two of its four cross distances are actual paired distances, and the other two have independent marginal distributions. The same is true with the pairing exchanged. A union bound therefore gives
\[
\Xi_L(E_r)\le4s_L(r)+4h_L(r).
\tag{ME27}
\]
No independence of a queried island and the target marks is asserted. In particular a cardinality bound on the island cannot simply be multiplied by an unconditional one-mark density: the island may depend on the changed current and its marks.

Combining ME17, ME22, ME26 and ME27 proves the critical early-horizon bound
\[
\boxed{
\frac{E_{\mu_L}\mathcal X_1^{\le n}}{V_L}
=\|\nu_{1,L}^{\le n}\|
\le \frac{4\chi_{2n}}{\Theta_L}
+C\frac{(n+1)^3}{L^3}.}
\tag{ME28}
\]
Here \(\mathcal X_1^{\le n}=\sum_{0\le k<\min(\tau,n)}\mathcal L_{1,k}\). The estimate concerns the original \(\mu_L\) expectation, even though its proof uses the killed-source representation.

## 7. All-real-scale consequences and the failed uniform tail inference

Critical susceptibility is infinite for the prescribed nearest-neighbour three-dimensional model; the inherited Duminil-Copin–Panis Theorem 1.8 input gives the stronger bubble divergence, and \(0\le G^2\le G\) gives this consequence. Since \(w_L(z)\uparrow1\) as real \(L\uparrow\infty\), monotone convergence gives \(\Theta_L\to\infty\). Thus ME28 implies
\[
\boxed{\quad
\lim_{L\to\infty}\frac{E_{\mu_L}\mathcal X_1^{\le n}}{V_L}=0
\quad\text{for each fixed }n.\quad}
\tag{ME29}
\]
This conclusion assumes no putative critical exponent and no regular-scale subsequence. Even the elementary bound \(\chi_r\le(2\lfloor r\rfloor+1)^3\), together with \(\Theta_L\le C L^3\), shows that ME29 extends to growing horizons with \((n_L+1)^3/\Theta_L\to0\).

There is an optional stronger quantitative consequence of inherited actual-lattice estimates. The established infrared estimate gives \(\chi_r\le C(r+1)^2\), and the existing reconstruction of Duminil-Copin–Panis (1.13), MMS and the infrared bound gives \(\chi_R\ge cR^{4/3}\) at every sufficiently large scale. These are inputs, not new exponents proved here. The complete reconstruction used for the latter in cubic-nonlinear-excess.md is: with \(X=\chi_{4n}\), MMS bounds the axis correlation by \(CX/n^3\); splitting the weighted axis sum at \(\sqrt X\) and using infrared bounds makes that sum at most \(C\sqrt X\); (1.13) then gives \(n^3\le C[X^2+nX^{3/2}]\le C'nX^{3/2}\), where \(X\le Cn^2\); hence \(\chi_R\ge cR^{4/3}\). Any separate primary-source check by the root must retain its own actual reading scope; it is not credited as this contributor's reading.

For the full Gaussian \(\Theta_L\ge e^{-3/2}\chi_{\lfloor L\rfloor}\). Under these inherited bounds, ME28 becomes
\[
\frac{E_{\mu_L}\mathcal X_1^{\le n}}{V_L}
\le C\left[\frac{(n+1)^2}{L^{4/3}}+
\frac{(n+1)^3}{L^3}\right].
\tag{ME30}
\]
Thus early normalized extinction tends to zero whenever \(n_L=o(L^{2/3})\), in particular for \(n_L=\lfloor L^\alpha\rfloor\) with \(0<\alpha<2/3\). This is an upper bound for the response accumulated by that query horizon. It is not a dimension or capacity lower bound for the final active pool.

If a sequence \(L\to\infty\) had \(\delta_L\to0\), P22's exact total budget and \(0\le E\ell\le\delta_L\) would give
\[
\frac{E_{\mu_L}\mathcal X_1}{V_L}\longrightarrow2.
\]
Along that sequence ME29, or ME30 in its stated horizon range, then implies
\[
\boxed{
\frac{E_{\mu_L}(\mathcal X_1-\mathcal X_1^{\le n_L})}{V_L}
\longrightarrow2.}
\tag{ME31}
\]
Therefore the fixed-\(L\) killed-tail convergence in KS cannot be upgraded to a uniformly negligible tail over \(L\) by keeping a fixed query horizon. On the very sequence relevant to a vanishing-deficit contradiction, almost all of this response is beyond every such horizon. The fixed-\(L\) no-loss identity remains valid. What fails is the unproved exchange of its history truncation with a growing source scale.

ME31 is not a contradiction: it identifies late weighted response, and the weights may be large. A scale-uniform positive \(E q_\beta\), or a three-dimensional bound paying this late response into the actual \(E(\ell+q)\), remains unproved.

## 8. A precise non-uniform-integrability corollary of the existing path calibration

The P22 path family supplies a further failure boundary for any graph-uniform argument. Reuse that family exactly: \(G_N=\{0,\ldots,N\}\), fixed \(t\in(0,1)\), \(w_i=e^{-i^2/(2N^2)}\), and the original NS source law. No new simulation or old diagnostic is run. P22 analytically proved \(\delta_N=O_t(N^{-1})\).

For this family \(e^{-1/2}\le w_i\le1\), \(G(i,j)=t^{|i-j|}\), and \(V_N\le(N+1)\chi_t\), where \(\chi_t=(1+t)/(1-t)\). Since \(F(i)\ge w_i\),
\[
\rho_N(i)\ge \frac{e^{-1}}{(N+1)\chi_t}.
\]
Let \(E_N=\{|a-b|\ge N/2\}\). Choosing one mark in the first quarter and the other in the last quarter gives
\[
(2\rho_N\otimes\rho_N)(E_N)\ge c_t>0.
\]
ME12 and ME15's nonnegative marginal difference therefore give
\[
E_{\mu_N}[\mathcal X_1/V_N;E_N]\ge c_t-O_t(N^{-1}).
\tag{ME32}
\]
Yet geometric summation and \(V_N\ge e^{-1}(N+1)\) give
\[
\mu_N(E_N)\le C_t t^{N/2}.
\]
Put \(Z_N=\mathcal X_1/V_N\) and \(b_N=t^{-N/4}\to\infty\). Then
\[
\begin{aligned}
E[Z_N;Z_N>b_N]
&\ge E[Z_N;E_N]-b_N\mu_N(E_N)\\
&\ge c_t-O_t(N^{-1})-C_t t^{N/4}.
\end{aligned}
\tag{ME33}
\]
The normalized first-response family is therefore **not uniformly integrable**, even though its expectations stay bounded and approach two. This concerns the genuine full original pair mixture, not a selected far-pair conditioning. It sharpens the existing path obstruction specifically for a proposed uniform-integrability repair. It is not a counterexample to any three-dimensional critical statement, and ME26–ME31 were not applied to the path.

## 9. Contribution and evidence boundary

The P23 tail contributor derived ME4–ME16, the coefficientwise use of the complete-component identity, the cross-Wick marked sandwich, its exact missing mass, the independent-mark marginal and the path non-uniform-integrability corollary. The root independently proposed the early-killing localization direction while this contributor was examining marked-law localization; the root suggested the finite-island cut argument, the short paired-distance plus independent-distance estimate, and use of the inherited \(4/3\) susceptibility bound. The contributor supplied the coordinate-slice diameter proof, the detailed \(2n\) implication, the exact ME17 normalization and the assembled ME28–ME31 argument. The normalized marginal TV interpretation ME12a was supplied by the root. These are disclosed joint research contributions, not independent certification of the manuscript.

Fresh reading in this task covered the full final P22 SE and KS manuscripts, full P21 SP (a truncated aggregate display was repaired by separate full range reads), and the full P22 retained-boundary memo. The complete-component equation (7), its zero-extension convention and the finite theorem context were read in two-source-deletion-stability.md lines 1–210. The inherited critical lower-bound reconstruction was read in cubic-nonlinear-excess.md lines 130–194 and its complete source JSON; the susceptibility-divergence and full-real-Gaussian argument was read in review-ns-source-domain-confinement.md lines 245–278. AGENTS.md was read completely; AGENTS2.md was not read. A separate JSON ledger records the exact local byte identities and these actual ranges.

This contributor did not newly open a primary paper. The finite current, GKS/Lebowitz, critical localization and actual-lattice susceptibility inputs retain their stated predecessor source scopes. The root's separate primary checks are not represented as this contributor's reading. Bounded own-file searches were navigation, not a full novelty audit. No claim of literature priority, formal verification, new numerical test or original O1–O5 completion is made. Only the named scratch manuscript and its source ledger were written.
