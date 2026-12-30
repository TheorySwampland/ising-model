# P22: two-color source-switching extinction and the obstruction to a same-bridge comparison

2026-10-08 UTC. Ising 3.3.1. Author-stage scratch manuscript by `p22_retention`. All repository files remained read-only. The original three-dimensional non-Gaussian conformal-limit problem and its O1–O5 remain open.

This note proves an exact finite-graph response decomposition in the **original single sourced-plus-vacuum NS experiment**. The first color has mean cumulative extinction of order the original source variance when the original fourth deficit is small; the initially vacuum color pays exactly the total ordinary variance loss caused by this stop. The decomposition identifies the actual remaining-graph bridges where this loss occurs and the residual source normalizers that obstruct comparing the two colors.

A long-path calculation rules out using this large first-color response mass, or a coupling-only pointwise comparison between the two bridge responses, as a graph-uniform positive active-capture theorem. It is not a counterexample to the three-dimensional critical target. No positive mean capture in that target is proved here.

The finite theorem is self-contained once the original NS cylinder law and the adopted finite complete-component deletion bound are fixed. The separate [killed-source critical passage](../../../../../minimum-lift-source-budget/review/preparation/source-copies/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/killed-source-critical-passage.md), contributed by root and read in full for this draft, pays the unbounded response tail and extends the exact budgets to the original critical full Gaussian window at every fixed real scale. No uniform integrability assumption is inserted without that argument.

## 1. Original law, feasible sources and response ratios

Let \(G=(\mathcal V,E)\) be a finite **connected**, loopless free zero-field Ising graph. All present edges have the same finite coupling \(J>0\), and \(t=\tanh J\in(0,1)\). Let \(0\ne w\ge0\), retain all source coefficients under edge deletion, and write

\[
M_w=\sum_xw_x\sigma_x,\qquad
V=\langle M_w^2\rangle_G,\qquad
D=-\kappa_{4,G}(M_w),\qquad
\delta=\frac{D}{2V^2}.
\tag{SE1}
\]

The original ordered physical pair has probability \(w_aw_bG_G(a,b)/V\). The first current has source set \(\{a\}\triangle\{b\}\), and the second is an independent vacuum current. Run the P21 single augmented stop: at the first charged vertex, query both current parities on its first unread incident edge, and stop only when both residual boundaries are empty. Vertex and incident-edge orders are fixed before the experiment. Denote this original law by \(\mu=\mu_{G,w}\), its stopping time by \(\tau\), and its final actual edge-deleted graph by \(H_\beta\).

For a graph \(H\) retaining all vertices and an even set \(S\), let

\[
\mathcal Z_S(H)=
\sum_{\substack{\zeta\subseteq E(H)\\\partial\zeta=S}}
t^{|\zeta|}.
\]

These are parity partition sums, not integer-current partition sums. A source \(S\) is feasible precisely when each connected component of \(H\) contains an even number of its vertices. Necessity is the parity of a boundary in each component. For sufficiency, pair the vertices of \(S\) within each component, choose paths joining each pair, and take their mod-two union. Every selected edge has positive weight. Consequently feasibility is equivalent to \(\mathcal Z_S(H)>0\).

For feasible \(S\), define

\[
N_S(H;w)=
\sum_{x,y\in\mathcal V}w_xw_y
\mathcal Z_{S\triangle\{x\}\triangle\{y\}}(H),
\qquad
R_S(H;w)=\frac{N_S(H;w)}{\mathcal Z_S(H)}.
\tag{SE2}
\]

The sum includes all ordered pairs and all repetitions. In particular \(x=y\) contributes \(w_x^2\). The ratio is finite and nonnegative. When \(S=\varnothing\), it is exactly \(V_H(w)\). For general \(S\), it is a source-inserted response ratio; it is **not** asserted to be a variance under a positive spin probability measure. It can be much larger than \(V_H(w)\).

Immediately before query \(k\), let \(H_k\) be the remaining graph and \(S_{j,k}\) the residual source set of color \(j\), for \(j=1,2\). Every actually reached original record has \(\mathcal Z_{S_{j,k}}(H_k)>0\). Put

\[
R_{j,k}=R_{S_{j,k}}(H_k;w).
\]

After \(\tau\), keep all states fixed. The finite procedure has at most \(|E|\) actual queries. The complete initial physical pair is part of the filtration.

## 2. Exact one-step decomposition: the discarded branch is essential

At a live prefix, let the predictable next edge be \(e=uv\), set \(H'=H\setminus\{e\}\), and write \(\partial e=\{u\}\triangle\{v\}\). Conditional on that prefix, the queried parity bits are independent between colors and

\[
P(\eta_j=\varepsilon\mid\mathcal F_k)
=
\frac{t^\varepsilon
\mathcal Z_{S_j\triangle\varepsilon\partial e}(H')}
{\mathcal Z_{S_j}(H)},
\qquad\varepsilon\in\{0,1\}.
\tag{SE3}
\]

The shared edge choice is already measurable from the prefix. Its adaptivity does not remove this product conditional law. SE3 follows by applying the same cylinder property as NS4–NS6 to a prefix, before stopping.

For each color define its extinction mass at this queried edge by

\[
\mathcal L_j(H,S_j;e)=
\frac1{\mathcal Z_{S_j}(H)}
\sum_{\substack{\varepsilon\in\{0,1\}\\
\mathcal Z_{S_j\triangle\varepsilon\partial e}(H')=0}}
t^\varepsilon
N_{S_j\triangle\varepsilon\partial e}(H';w).
\tag{SE4}
\]

Every summand is nonnegative. An impossible original branch is not assigned a \(0/0\) response. Its shifted numerator is retained in SE4, rather than canceled against its zero original probability.

Both denominator and numerator have the exact edge recurrence

\[
\mathcal Z_S(H)=\mathcal Z_S(H')+
t\mathcal Z_{S\triangle\partial e}(H'),\qquad
N_S(H;w)=N_S(H';w)+tN_{S\triangle\partial e}(H';w).
\]

Thus

\[
E_\mu[R_{j,k+1}\mid\mathcal F_k]
=
R_{j,k}-\mathcal L_{j,k},
\qquad
\mathcal L_{j,k}
=
\mathbf1_{\{k<\tau\}}\mathcal L_j(H_k,S_{j,k};e_k).
\tag{SE5}
\]

The second color may have nonempty residual sources after earlier synchronous queries. It must use \(S_{2,k}\), not an artificially reset empty source.

The processes \(R_{j,k}\) are nonnegative supermartingales. Their compensated versions \(R_{j,k}+\sum_{i<k}\mathcal L_{j,i}\) are finite-horizon martingales. Along the original experiment no current is actually assigned an infeasible source: “extinction” denotes the positive shifted mass on a counterfactual branch with zero **original** completion weight.

## 3. The two exact original-law budgets

Set

\[
\mathcal X_j=\sum_{k<\tau}\mathcal L_{j,k},
\qquad
\ell_\beta=1-\frac{V_{H_\beta}(w)}V.
\]

At stopping both residual sources vanish, so \(R_{1,\tau}=R_{2,\tau}=V_{H_\beta}(w)\). Initially the second source is empty and \(R_{2,0}=V\). Since \(G\) is connected with positive couplings, \(G_G(a,b)>0\) for every physical pair. Hence the original endpoint weights cancel legitimately in

\[
\begin{aligned}
E_\mu R_{1,0}
&=\frac1V
\sum_{a,b,x,y}w_aw_bw_xw_y
\langle\sigma_a\sigma_b\sigma_x\sigma_y\rangle_G\\
&=\frac{\langle M_w^4\rangle_G}{V}
=(3-2\delta)V.
\end{aligned}
\tag{SE6}
\]

Finite-horizon telescoping of SE5 proves

\[
\boxed{
\frac{E_\mu\mathcal X_1}{V}
=2-2\delta+E_\mu\ell_\beta,\qquad
\frac{E_\mu\mathcal X_2}{V}
=E_\mu\ell_\beta,\qquad
E_\mu(\mathcal X_1-\mathcal X_2)=2(1-\delta)V.
}
\tag{SE7}
\]

All expectations use the original \(\mu\), and \(V\) is the original source variance. No collision conditioning or new normalizing probability appears.

The already proved finite SP9 decomposition, or its complete-component deletion argument, gives

\[
0\le E_\mu\ell_\beta\le\delta.
\tag{SE8}
\]

Indeed every queried edge touches the exposed marked core, which is contained in the complete marked sourced-plus-vacuum component \(K\). GKS gives \(V_{H_\beta}(w)\ge V_{G\setminus K}(w)\), with covariance zero at removed vertices in the right-hand graph, and the adopted exact complete-component identity gives \(E[1-V_{G\setminus K}(w)/V]=\delta\). This is the only fourth-deficit deletion input needed for SE8. No SR bound on another core's deletion is used.

If \(a=b\), both initial residual boundaries are empty and \(\tau=0\). Then \(\mathcal X_1=\mathcal X_2=0\) on that branch and \(H_\beta=G\). These records retain their original mass; SE6 is the complete mixture, not an assertion that each conditional physical pair has the same initial response.

## 4. Only actual remaining-graph bridges contribute

If \(e\) is not a bridge of the currently queried component of \(H\), deleting \(e\) does not change the connected components. Both \(S_j\) and \(S_j\triangle\partial e\) remain feasible on \(H'\). SE4 then gives \(\mathcal L_j=0\).

Now suppose \(e=uv\) is a bridge of its component in \(H\). Deleting it splits that component into connected sets \(U\ni u\) and \(W\ni v\). Other components are unchanged. Define

\[
r_j=|S_j\cap U|\pmod2
=|S_j\cap W|\pmod2,
\]

\[
B_{j,U}=(S_j\cap U)\triangle r_j\{u\},
\qquad
B_{j,W}=(S_j\cap W)\triangle r_j\{v\}.
\tag{SE9}
\]

Both \(B\)'s are even and feasible on their respective connected pieces. The only feasible original bridge bit is \(\eta_j=r_j\); the other bit is \(\varepsilon=1-r_j\). Its shifted numerator is nonzero only when one of \(x,y\) lies in \(U\) and the other in \(W\). Diagonal terms never cross the split.

For a connected graph \(B\), a feasible even source set \(A\), and \(z\in B\), write the nonnegative source-inserted potential

\[
F_{B;A}(z)=
\sum_{x\in B} w_x
\frac{\mathcal Z_{A\triangle\{z\}\triangle\{x\}}(B)}
     {\mathcal Z_A(B)}.
\tag{SE10}
\]

For \(A=\varnothing\), this is the ordinary bulk potential
\(F_B(z)=C_B(w,\sigma_z)=\sum_{x\in B}w_xG_B(x,z)\).
For \(B=\{z\}\), its only feasible even source is empty and \(F_B(z)=w_z\).

Factorizing numerator and denominator over the components of \(H'\) gives

\[
\boxed{
\mathcal L_j(H,S_j;e)
=
2t^{\,1-2r_j}
F_{U;B_{j,U}}(u)
F_{W;B_{j,W}}(v).
}
\tag{SE11}
\]

The untouched components cancel completely. The factor \(2\) accounts for the two ordered orientations of \(x,y\). The factor of \(t\) is not optional: the forbidden branch has \(t^{1-r_j}\), while the original feasible denominator has \(t^{r_j}\).

In particular:

| Original bridge parity \(r_j\) | Post-query sources on the two pieces | Extinction coefficient |
|---|---|---|
| \(0\) | \(S_j\cap U,\ S_j\cap W\) | \(2t\) times the source-inserted potential product |
| \(1\) | \((S_j\cap U)\triangle\{u\},\ (S_j\cap W)\triangle\{v\}\) | \(2/t\) times the source-inserted potential product |

Both colors are evaluated at the same pre-query \(H\), bridge \(e\), and actual prefix. They have their own \(r_j\) and even sets \(B_{j,U},B_{j,W}\). The fact that color 2 began as vacuum does not imply \(B_{2,U}=B_{2,W}=\varnothing\) later.

## 5. Ordinary query variance and the exact vacuum-color balance

Let the ordinary variance decrement at any actual query be

\[
\Delta_k=V_{H_k}(w)-V_{H_{k+1}}(w)\ge0.
\]

The nonnegative sign uses \(w\ge0\) and GKS. Pathwise,

\[
\sum_{k<\tau}\Delta_k=V-V_{H_\beta}(w).
\tag{SE12}
\]

At a bridge splitting \(U,W\), the spin correlation across the bridge is
\(G_H(x,y)=tG_U(x,u)G_W(v,y)\) for \(x\in U,y\in W\).
Correlations within each piece are unchanged by the single zero-field bridge. These identities follow either by integrating one side's spin law, whose partition function conditional on its boundary spin is independent of that sign, or by the unique bridge parity in the two-point expansion. Therefore

\[
\Delta_k=2tF_U(u)F_W(v).
\tag{SE13}
\]

The ordinary GKS product inequality yields, for every feasible even \(A\),

\[
\langle\sigma_A\sigma_z\sigma_x\rangle_B
\ge \langle\sigma_A\rangle_B\langle\sigma_z\sigma_x\rangle_B,
\qquad
F_{B;A}(z)\ge F_B(z).
\]

It follows from SE11 that

\[
\mathcal L_{j,k}\ge t^{-2r_j}\Delta_k\ge\Delta_k
\quad\text{at a bridge}.
\tag{SE14}
\]

This is a lower comparison. Reversing it would require a new upper bound on the source-inserted potentials.

Combining the second exact budget in SE7 with SE12 gives a further exact nonnegative balance:

\[
\boxed{
E_\mu\sum_{\substack{k<\tau\\ e_k\ {\rm not\ a\ bridge\ in}\ H_k}}
\Delta_k
=
E_\mu\sum_{\substack{k<\tau\\ e_k\ {\rm a\ bridge\ in}\ H_k}}
\bigl(\mathcal L_{2,k}-\Delta_k\bigr).
}
\tag{SE15}
\]

Thus ordinary variance loss at nonbridge queries is paid by the excess source response of the initially vacuum color at bridge queries. This is a statement about the genuine original filtration and its actual remaining graph, not a deterministic identity for an arbitrary deleted edge set.

The bridge \(U=\{u\}\) case is included: \(F_U(u)=w_u\), so isolated target overlap contributes to SE11 and SE13. No isolated observed source term is removed by a disjoint-port rule.

## 6. What can be compared between colors

At a bridge call the two residual source descriptions equal on the split if

\[
B_{1,U}=B_{2,U},\qquad B_{1,W}=B_{2,W}.
\tag{SE16}
\]

This is an exact source-set condition. It is not a synonym for a simple path, nonbranching exploration, a large active set, or any geometric regularity.

On SE16, the two potential products in SE11 are identical. Consequently

\[
\mathcal L_{1,k}\le t^{-2}\mathcal L_{2,k}.
\tag{SE17}
\]

The possible ratios, when the common product is nonzero, are \(t^2,1,t^{-2}\), according to \(r_1,r_2\). When that product is zero, both losses vanish and SE17 still holds.

Let \(\mathcal M_k\) mean that \(e_k\) is a bridge and SE16 fails. Since all losses are nonnegative, SE7–SE8 imply

\[
\begin{aligned}
\frac1V E_\mu\sum_{k<\tau}\mathbf1_{\mathcal M_k}\mathcal L_{1,k}
&\ge 2-2\delta+(1-t^{-2})E_\mu\ell_\beta\\
&\ge \boxed{\,2-(1+t^{-2})\delta\,}.
\end{aligned}
\tag{SE18}
\]

A negative right side is just a trivial lower bound. On a vanishing-deficit sequence, the cumulative first-color response on bridges with unequal split residual source sets has a positive variance-scale mean.

SE18 concerns **weighted extinction mass**, not its original-\(\mu\) event probability. The weights are unbounded over growing graphs. It gives no positive probability, number of bridges, spatial second-moment bound, actual active-pool energy or capture without another estimate. In particular, a tree may have unequal residual source sets on most of its relevant bridge splits.

## 7. Initial zero-normalizer correction on disconnected graphs

Connectedness in SE6 prevents an initial missing source mass. If one instead permits disconnected \(G\), the original pair law only charges \(G_G(a,b)>0\). A shifted numerator \(G_G(\{a,b\}\triangle\{x,y\})\) can be positive even when \(G_G(a,b)=0\). Those terms must not be canceled as though they had original pair mass.

Let \(V_C\) be the source variance on a connected component \(C\), so \(V=\sum_CV_C\). Define the initial omitted mass

\[
I_G=\frac1V
\sum_{\substack{a,b\\G_G(a,b)=0}}w_aw_b
\sum_{x,y}w_xw_y
\langle\sigma_a\sigma_b\sigma_x\sigma_y\rangle_G.
\]

The zero-correlation pairs lie in different components. For \(a\in C,b\in C'\), nonzero shifted terms have \(x,y\) in these same two components in either order. Independence therefore gives

\[
I_G=\frac{2}{V}\sum_{C\ne C'}V_CV_{C'}
=\frac{2}{V}\left(V^2-\sum_CV_C^2\right).
\tag{SE19}
\]

The sum \(C\ne C'\) is ordered. The first exact budget then becomes

\[
\frac{E_\mu\mathcal X_1}{V}
=2-2\delta+E_\mu\ell_\beta-\frac{I_G}{V},
\tag{SE20}
\]

while the second remains \(E_\mu\mathcal X_2/V=E_\mu\ell_\beta\). For instance, a graph consisting only of isolated vertices has \(\tau=0\); SE20 correctly includes all its initial omitted mass. The prescribed connected free boxes for the critical lattice have \(I_G=0\).

## 8. Analytic long-path calibration

This section is a family of exact finite-graph calculations, not a new oracle run and not a statement about the three-dimensional critical model.

Take the path \(G_N=\{0,1,\ldots,N\}\), \(N\ge1\), fixed \(t\in(0,1)\), and the Gaussian-shaped restriction

\[
w_i=\exp[-i^2/(2N^2)].
\]

Thus \(e^{-1/2}\le w_i\le1\). Use the same original single-pair \(\mu_{G_N,w}\) and synchronous NS stop, with any fixed query orders.

### 8.1 The actual active capture vanishes pathwise

On a tree, the vacuum parity is identically zero and the sourced parity is the unique path joining its endpoints. For distinct marks \(a,b\), the exposed core \(A_\beta\) is exactly the interval between them. Every internal interval edge is queried. A query outside this interval can only be one of its at most two outward endpoint edges, and its parity is even in both colors.

In the actual \(H_\beta\), each interior interval vertex is isolated. At each end, there is at most one possible active vertex: the core endpoint if its outward edge was not queried, or the exterior neighbor if that edge was queried and the neighbor still has positive degree. Hence

\[
|D_\beta|\le2
\quad\text{for every record}.
\tag{SE21}
\]

For repeated \(a=b\), the trace is empty and \(D_\beta\) has at most one point, so the same bound holds. This reasoning concerns the actual possible active pool before padding; no complete-current component substitutes for it.

Each component of \(H_\beta\) is an interval, with correlations \(t^{|x-y|}\) within it. Let \(\chi_t=(1+t)/(1-t)\). Because \(w\le1\),

\[
F_{H_\beta}(z)\le\chi_t,\qquad
C_{H_\beta}(w,a)\le\chi_t\|a\|_1,\qquad
V_{H_\beta}(a)\ge\|a\|_2^2
\quad(a\ge0).
\]

For every nonzero nonnegative \(a\) supported on \(D_\beta\), Cauchy–Schwarz in its at most two coordinates gives
\(C_{H_\beta}(w,a)^2/V_{H_\beta}(a)\le2\chi_t^2\).
Since \(V\ge\sum_iw_i^2\ge e^{-1}(N+1)\), the actual P21 capture obeys

\[
\boxed{
q_\beta=
\frac{\mathscr P^+_{H_\beta,w}(D_\beta)}V
\le \frac{2e\chi_t^2}{N+1}
\quad\text{for every original record}.
}
\tag{SE22}
\]

This upper bound is direct. It does not use \(\delta\ge pE q\), and does not result from changing or conditioning the source law.

### 8.2 The deficit is small while first-color extinction stays large

The zero-field Ising path can be written using a fair initial spin and independent bond signs of mean \(t\). Thus for four ordered positions \(a\le b\le c\le d\), including coincidences,

\[
-\kappa_4(\sigma_a,\sigma_b,\sigma_c,\sigma_d)
=
2t^{(b-a)+2(c-b)+(d-c)}.
\]

Sorting arbitrary ordered quadruples costs at most \(4!=24\). Since all \(w_i\le1\), geometric summation over the three gaps gives

\[
D\le
\frac{48(N+1)}{(1-t)^2(1-t^2)},
\qquad
\delta\le
\frac{24e^2}{(1-t)^2(1-t^2)(N+1)}.
\tag{SE23}
\]

These are upper bounds with unoptimized constants. SE7–SE8 now give
\(E_\mu\mathcal X_1/V\ge2-O_t(N^{-1})\) and
\(E_\mu\mathcal X_2/V=O_t(N^{-1})\),
while SE22 shows that even the **pathwise** active capture tends to zero.
Large first-color extinction mass therefore does not by itself force a positive capture mean on general graphs.

### 8.3 A same-bridge ratio can grow exponentially

Condition only for this calculation on the positive-mass original physical pair \((a,b)=(0,N)\), and choose the initial charged origin \(0\). The first edge is \(e=01\), splitting \(\{0\}\) and \(B=\{1,\ldots,N\}\).
Color 1 has \(r_1=1\), \(B_{1,B}=\{1\}\triangle\{N\}\);
color 2 has \(r_2=0\), \(B_{2,B}=\varnothing\).
Since \(G_B(1,N)=t^{N-1}\), SE11 gives

\[
\frac{\mathcal L_1}{\mathcal L_2}
=
t^{-(N+1)}\,\frac{F_B(N)}{F_B(1)}
\ge e^{-1/2}t^{-(N+1)}.
\tag{SE24}
\]

The unweighted endpoint row sums of the path \(B\) are equal; the last inequality uses the bounds on \(w\). All denominators are positive, including \(N=1\), where the even source set in \(B\) is empty.

The conditioning here merely identifies a legal prefix disproving a graph-uniform pointwise comparison. SE7, SE18 and the pathwise bound SE22 retain the complete original pair mixture. The pair \((0,N)\) has mass \(w_0w_Nt^N/V\); its small original probability is precisely why a large source-normalized extinction weight must not be read as a positive-probability geometric event.

## 9. Critical passage and the remaining original estimate

The original critical target remains the full Gaussian
\(w_L(x)=\exp[-|x|_2^2/(2L^2)]\) on \(\mathbb Z^3\), with the actual free critical covariance and original \(V_L\), not the path restriction used in Section 8.

The finite responses \(R_{j,k}\) can be unbounded over records and growing graphs. The adopted total-variation localization of the original stopped record alone does not justify passing their optional stopping identity with equality. The separately authored [killed-source critical passage](../../../../../minimum-lift-source-budget/review/preparation/source-copies/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/killed-source-critical-passage.md), KS1–KS11, supplies the missing argument. For fixed physical \(a,b,x,y\), it toggles \(\{x\}\triangle\{y\}\) in the selected color's initial source set, follows the original nominal query rule, and kills the changed experiment at its first original-infeasible branch. Its surviving prefix mass represents \(E[\mathbf1_{\{\tau>n\}}R_{j,n}]\) with the exact shifted-source normalizers.

For each fixed source tuple the killed lifetime is almost surely finite. This uses critical double-vacuum localization, a fixed finite-chain parity tilt, and the fact that all queries touch the finite shifted odd-union components rooted at the original marks. The finite-chain mechanism is credited to the earlier `critical-rooted-exhaustion.md`; the companion's new use is to pay the killed-prefix response tail. It assumes neither a finite expected query count nor a source-scale-uniform tilt constant.

After averaging the original pair, the two changed-source weights are respectively

\[
\frac{w_aw_bw_xw_y}{V}\,g_G(a\triangle b\triangle x\triangle y),
\qquad
\frac{w_aw_bw_xw_y}{V}\,g_G(a\triangle b)g_G(x\triangle y).
\tag{SE25}
\]

Here \(g_G(S)=\langle\sigma_S\rangle_G\), with each displayed singleton notation understood as symmetric difference. There is no inverse original source correlation left in SE25. The weights have total masses \(\langle M_w^4\rangle/V\) and \(V\), both finite at fixed \(w\in\ell^1\). Countable dominated summation removes the response tail. This is a proof device for the original law, not a replacement of its source experiment by the changed law when evaluating capture.

Consequently, using that companion, **SE7, SE11, SE15 and SE18 hold in the actual critical original law for every fixed real Gaussian scale \(L>0\)**. At a fixed prefix, finite edge-deleted correlations converge and bridge status stabilizes through true free boxes. The variance increments telescope over the almost surely finite original trace, and the bridge excess in SE15 is nonnegative. Monotone summation together with the exact two-color budgets therefore retains both SE15 and SE18. The critical result first fixes source positions and a finite target, passes genuine free outer boxes, restores the full \(\ell^1\) Gaussian at that fixed \(L\), and only then permits \(L\) to grow. No uniform error bound in growing \(L\), no exchange with a prescribed growing outer-box size, and no extra source reweighting is asserted.

These exact fixed-\(L\) budgets still give no positive original \(E_{\mu_L}q_\beta\). A successful next comparison must control the source-normalized potentials in SE11 by legal nonnegative probes on the **final actual** \(D_\beta\), with their actual \(H_\beta\) cross covariance and energy, or find a different positive input. The two-color ratios cannot be dropped. The other-core SR theorem does not pay this probe's own deletion, and the complete augmented component cannot replace the stopped active pool.

## 10. Actual reading and contribution boundary

The original model, single-stop law, possible active pool and first query-loss bound are the author's P21 `single-stop-prediction-budget.md`, read completely in that author task. In this P22 turn its opening through line 130 and lines 150–245 were revisited, together with the P21 frontier's original-target and next-estimate section. The original NS manuscript was read completely in P21; in this turn its opening through line 116 was reread, including NS1–NS11, the prefix cylinder ingredients, queried geometry and integer-magnitude padding. The full Gaussian convention was checked in P17 RC, lines locating \(w_L(x)=\exp[-|x|_2^2/(2L^2)]\).

The complete-component mixed deletion theorem and ordinary GKS facts retain their prior adopted finite scope. No new primary-paper theorem was imported for SE1–SE24. The completed root companion was read in full, including KS1–KS11 and all source/limit qualifications, before its Section 9 use. Its older critical-rooted and external ADS inputs retain that companion's explicitly stated reading depth; this author does not claim to have newly opened or read the ADS paper. A bounded text search of own work about martingales/extinction exposed older, different FK source-martingale and clearing supermartingales; its output was not a full semantic audit and it supports no repository-wide novelty claim.

The prefix response and bridge derivation were supplied by retention. Root separately proposed using both colors, reconstructed the bridge formula and its parity factors, and identified the killed-prefix route for the critical passage. Energy separately checked the source-potential comparison direction and its normalization obstruction. These are disclosed contributions and cross-checks, not a whole nonauthor mathematical review. The designated nonauthor reviewer has not participated in this derivation and will receive frozen candidates separately.

No numerical oracle or old regression was rerun. The long-path section is an analytic all-\(N\) calculation. No remote publication or completion of the original problem is claimed by this scratch manuscript.

