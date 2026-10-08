# No unrestricted finite-ferromagnet constant for the common allocation variance

Ising 3.3.3, author-stage continuation, 2026-10-08. Authors: foundation_audit and root. The subdivision-to-FK route and the Curie--Weiss/FK comparison were developed by foundation_audit; root independently checked and supplied the exact subdivision probability and the explicit Hubbard-variable expansion used below. These are author-side contributions, not independent review.

This note concerns genuine finite zero-field pair-interaction ferromagnets and two independent original spin replicas. It does not replace the physical allocation by an abstract probability law. It proves that no finite constant independent of the graph, couplings, and nonnegative source can satisfy
\[
 \operatorname{Var}(m)\le K\delta,
 \qquad
 m=E[(X^2+Y^2)/(2V)\mid q],\quad q=\sigma\tau,
 \quad \delta=-\kappa_4(X)/(2V^2).
 \tag{SF1}
\]
Counterexamples can have arbitrarily small positive \(\delta\). The graphs below have growing core degree, and the subdivision couplings may grow without bound. The source is supported on the core. Consequently the result does **not** disprove a constant restricted to the actual critical nearest-neighbor state on \(\mathbb Z^3\), its bounded degree and fixed coupling, or its full Gaussian source. No NS channel conclusion is drawn.

The proof first realizes the finer unforced FK density of peer 3.3.6 as a limit of common allocation densities of different, explicitly specified physical Ising models with the same original core-spin marginal. It then shows that the finer density has no universal \(O(\delta)\) bound on a family of Curie--Weiss cores. This is not a reverse data-processing inequality on a fixed model.

## 1. A fixed finite core and the actual FK density

Let \(H=(V_H,E_H)\) be a finite simple graph, with strictly positive finite couplings \(K_e\). Fix a nonzero nonnegative source \(w\) on its vertices. Zero edges can instead be deleted. Draw independent original spins \(\sigma,\tau\), and write
\[
 X=\sum_iw_i\sigma_i,\quad Y=\sum_iw_i\tau_i,
 \quad V=EX^2,\quad D_4=3V^2-EX^4,
 \quad\delta=D_4/(2V^2).
 \tag{SF2}
\]
All diagonal and repeated physical labels remain in these moments.

Use exactly the finite FI base FK record: conditionally on the two spins, an edge is open with probability
\[
 p_e=1-e^{-4K_e}
\]
if both replicas agree across it, and is closed otherwise; the coins are independent. Denote this graph by \(\Omega\). Conditional on \(q=\sigma\tau\), it is the free cluster-weight-two FK model at coupling \(2K\) on the agreement graph. For its components \(B\), set
\[
 W_B=\sum_{i\in B}w_i,
 \qquad S_2=\sum_BW_B^2,
 \qquad S_4=\sum_BW_B^4,
 \qquad\rho=S_2/V.
 \tag{SF3}
\]
FI's conditional component-sign computation gives
\[
 E S_2=V,\qquad
 EX^4=3E S_2^2-2E S_4.
\]
Thus the following exact identity retains the original fourth deficit:
\[
 \boxed{\qquad
 D_4=2E S_4-3\operatorname{Var}(S_2),\qquad
 \frac{\operatorname{Var}(\rho)}{\delta}
 =\frac{4E S_4}{3D_4}-\frac23
 \quad(D_4>0).
 \qquad}
 \tag{SF4}
\]
To verify the fourth moment directly, condition on \((q,\Omega)\). The first spin is a fair independent sign on each FK component. Expanding \((\sum_BW_B\varepsilon_B)^4\) gives \(3S_2^2-2S_4\). This proof uses the actual original spin marginal of the FK coupling. It does not infer anything backwards from a finer information bound.

## 2. Subdivision preserves the original source-spin law exactly

Replace every core edge \(e\) by its own path of \(L\) edges, with distinct internal vertices. Write
\[
 u_e=\tanh K_e\in(0,1),\qquad
 t_{e,L}=u_e^{1/L},\qquad
 J_{e,L}=\operatorname{atanh}t_{e,L}.
 \tag{SF5}
\]
Give each path edge coupling \(J_{e,L}\), retain \(w\) on the core, and give the new internal vertices weight zero. All these couplings are finite for each finite \(L\).

Summing internal spins in a zero-field chain multiplies its endpoint correlation parameter along the path. The effective core interaction is therefore exactly \(\operatorname{atanh}(t_{e,L}^L)=K_e\). The factors independent of the core spins cancel from its probability law. Consequently the original core-spin marginal, \(V\), \(D_4\), and \(\delta\) are unchanged for every \(L\). The same holds jointly for two independent replicas.

Let \(q^{(L)}\) be the allocation on **all** subdivided vertices. Define \(\Omega_L\subseteq E_H\) by declaring a core edge open precisely when its whole subdivided path has constant allocation. Put
\[
 a_{e,L}=\left(\frac{1+t_{e,L}^2}{2}\right)^L,
 \qquad
 v_{e,L}=\left(\frac{2t_{e,L}}{1+t_{e,L}^2}\right)^L.
 \tag{SF6}
\]
These quantities satisfy \(a_{e,L}v_{e,L}=u_e\), and
\[
 a_{e,L}\longrightarrow u_e,
 \qquad v_{e,L}\longrightarrow1.
 \tag{SF7}
\]
For example, writing \(t_{e,L}=e^{-c_e/L}\), \(c_e=-\log u_e>0\), gives \((1+t_{e,L}^2)/2=e^{-c_e/L}\cosh(c_e/L)\); hence \(a_{e,L}=u_e\cosh(c_e/L)^L\to u_e\).

Given the two original core-spin configurations, the different internal paths are independent. If their endpoint spin products on edge \(e\) differ between the replicas, \(e\notin\Omega_L\). If both products equal \(r\in\{-1,+1\}\), then
\[
 \boxed{\qquad
 P(e\in\Omega_L\mid\sigma_{V_H},\tau_{V_H})
 =\frac{2(a_{e,L}+r u_e)}{(1+r u_e)^2}.
 \qquad}
 \tag{SF8}
\]
Indeed, before its endpoint parity is imposed, one path has independent edge spin products \(\theta_j\) with mean \(t_{e,L}\). Constancy of its allocation means \(\theta_j=\theta'_j\) at every edge. The total one-edge weight of this equality is \((1+t_{e,L}^2)/2\), and its signed weight is \(t_{e,L}\). The weight with common product \(r\) is therefore \((a_{e,L}+r u_e)/2\). The two endpoint parity conditions have probability \([(1+r u_e)/2]^2\), proving (SF8).

At \(r=+1\), its limit is \(4u_e/(1+u_e)^2=1-e^{-4K_e}\). At \(r=-1\), its limit is zero. Thus, conditionally on the unchanged two core spins, the independent edge laws converge exactly to the finite FI coin construction in Section 1. In particular,
\[
 (\sigma_{V_H},\tau_{V_H},q_{V_H},\Omega_L)
 \ \Longrightarrow\
 (\sigma_{V_H},\tau_{V_H},q_{V_H},\Omega).
 \tag{SF9}
\]
Everything here has a fixed finite state space at the core.

Given the entire fine allocation, the first replica is the zero-field Ising model with coupling \(2J_{e,L}\) on equal-allocation path edges and zero on the other path edges. An open core path has effective coupling \(\operatorname{atanh}v_{e,L}\). A broken path contributes only spin-independent factors from internal pieces with at most one core endpoint. Therefore the conditional core law is precisely the zero-field Ising model on \(\Omega_L\) with these effective couplings. It depends on the fine allocation only through \(\Omega_L\); open edges already have equal core allocation.

The two replica conditional square expectations coincide. Hence its physical common mode is
\[
 m_L(q^{(L)})
 =\frac1V E_{\Omega_L,\operatorname{atanh}v_L}(X^2).
 \tag{SF10}
\]
For each fixed edge subset, as \(L\to\infty\) the surviving couplings tend to infinity, and the spins become independent fair signs on its components. Thus the right side converges to \(S_2(\Omega_L)/V\), uniformly over the finitely many edge subsets. It is always between zero and \((\sum_iw_i)^2/V\). Combining with (SF9) proves the fixed-core limit
\[
 \boxed{\qquad
 \operatorname{Var}_{\text{actual subdivided spins}}(m_L)
 \longrightarrow\operatorname{Var}_{\text{FI base core law}}(\rho),
 \qquad \delta_L=\delta\text{ for every }L.
 \qquad}
 \tag{SF11}
\]
The change of graph is essential. On one fixed core model, the valid relation is merely \(m=E(\rho\mid q)\), which supplies no reverse variance inequality. Equation (SF11) does not assert one.

## 3. Original Curie--Weiss cumulants, at fixed subcritical parameter

Now let the core be the complete graph on \(N\) vertices, with coupling \(K_{ij}=\beta/N\), where \(0<\beta<1\) is fixed while \(N\to\infty\). Put \(w_i=1\) and \(M=\sum_i\sigma_i\). The probability is proportional to
\(\exp(\beta M^2/(2N))\); the omitted diagonal constant does not affect the law.

Here is a direct calculation of the needed two cumulants. Append a real Gaussian variable \(x\) with conditional law
\[
 x\mid M\sim N(\beta M/N,\beta/N).
\]
Completing the square shows that its marginal density is proportional to
\(\exp[-Nx^2/(2\beta)]\cosh(x)^N\). Consequently, for \(z=\sqrt N x\),
\[
 z=\beta M/\sqrt N+\sqrt\beta Z,
 \qquad Z\sim N(0,1)\text{ independent of }M,
 \tag{SF12}
\]
and its density is proportional to
\[
 e^{-z^2/(2\beta)}\cosh(z/\sqrt N)^N
 =e^{-z^2/(2v)}
 \left[1-\frac{z^4}{12N}+O_\beta(N^{-2}\text{ polynomial in }|z|)\right],
 \quad v=\frac{\beta}{1-\beta}.
 \tag{SF13}
\]
The expansion here is asserted after integration against each of the finitely many polynomial moments needed below. To justify it, split at \(|z|=N^{1/12}\). On that interval the Taylor remainder of \(N\log\cosh(z/\sqrt N)\) after the quartic term is bounded by \(Cz^6/N^2\), and the exponential remainder is bounded by an integrable polynomial times \(N^{-2}\). On its complement, \(\log\cosh y\le y^2/2\) gives the fixed Gaussian bound \(e^{-z^2/(2v)}\); its polynomial tails are smaller than any power of \(N^{-1}\). The same tail bound treats the displayed approximant. This proves the normalized moment expansion with an \(O_\beta(N^{-2})\) error. Its constants are not claimed uniform as \(\beta\uparrow1\).

The Gaussian moments are \(E_0z^2=v\), \(E_0z^4=3v^2\), \(E_0z^6=15v^3\), and \(E_0z^8=105v^4\). Dividing by the perturbed normalizer gives
\[
 E z^2=v-v^3/N+O_\beta(N^{-2}),\qquad
 E z^4=3v^2-8v^4/N+O_\beta(N^{-2}),
\]
so \(\kappa_4(z)=-2v^4/N+O_\beta(N^{-2})\). Using the exact independent-Gaussian decomposition (SF12),
\[
 \boxed{\qquad
 V_N=EM^2=\frac{N}{1-\beta}+O_\beta(1),
 \qquad
 D_{4,N}=-\kappa_4(M)
 =\frac{2N}{(1-\beta)^4}+O_\beta(1).
 \qquad}
 \tag{SF14}
\]
In particular, for each fixed \(\beta<1\), \(D_{4,N}>0\) for large \(N\) and \(\delta_N\sim[N(1-\beta)^2]^{-1}\to0\).

## 4. A lower bound on the fourth FK component mass

Let \(q_i=\sigma_i\tau_i\) be the original two-replica allocation on this core. Exchangeability gives, for \(i\ne j\),
\[
 G_{ij}=\frac{V_N-N}{N(N-1)}=O_\beta(N^{-1}).
\]
Replica independence therefore yields
\[
 E\left(\sum_iq_i\right)^2
 =N+N(N-1)G_{12}^2=N+O_\beta(1).
 \tag{SF15}
\]
If \(n_+,n_-\) are the two allocation class sizes, then \(n_+/N,n_-/N\to1/2\) in probability. This is an assertion about the actual allocation marginal; no independent allocation has been substituted.

Given this allocation, its FI graph consists of independent FK models with cluster weight two on the two complete color graphs, at edge probability \(p_N=1-e^{-4\beta/N}\). In any finite FK model with cluster weight two, conditioning on all other edges gives open probability either \(p_N\) or
\[
 r_N=\frac{p_N}{p_N+2(1-p_N)}=\tanh(2\beta/N).
 \tag{SF16}
\]
Conditioning on fewer edges averages these probabilities and retains their lower bound. Revealing edges with independent uniform variables thus couples this FK graph above an independent-edge graph with edge probability \(r_N\). In particular the third moment of the size of the component of a fixed color vertex is at least the corresponding independent-edge moment.

For clarity, the elementary random-graph input needed here is only a lower limit. In an independent-edge complete graph with \(n\to\infty\) and \(nr_n\to b<1\), exploring the component of a fixed vertex through any fixed finite number of discovered vertices converges to exploration of a Poisson-\(b\) Galton--Watson tree. At each such step, the fresh-neighbor count is binomial with \(n-O(1)\) remaining vertices and parameter \(r_n\), hence tends to Poisson \(b\); the probability of an extra edge among the fixed explored vertices tends to zero. This proves convergence of the total component size on each fixed finite size and of its truncations. Fatou, or first truncating the size at a fixed bound, implies
\[
 \liminf E|\mathcal C_o|^3\ge E\mathcal T_b^3.
 \tag{SF17}
\]
There is no uniform-integrability assertion for a diverging graph parameter.

The total progeny \(\mathcal T_b\) of a Poisson-\(b\) Galton--Watson tree satisfies \(\mathcal T_b=1+\sum_{j=1}^K\mathcal T_b^{(j)}\), \(K\sim\mathrm{Poisson}(b)\). This recursion, first for truncated generations and then monotonically, gives
\[
 E\mathcal T_b=\frac1{1-b},\qquad
 E\mathcal T_b^2=\frac1{(1-b)^3},\qquad
 E\mathcal T_b^3=\frac{1+2b}{(1-b)^5}.
 \tag{SF18}
\]
For the third identity, the compound-Poisson moment formula yields
\((1-b)E\mathcal T_b^3=(E\mathcal T_b)^3+3b(E\mathcal T_b)(E\mathcal T_b^2)\). Finiteness and these formulas also follow by differentiating the progeny generating-function recursion inside its neighborhood of one for \(b<1\). Only fixed subcritical parameters are used.

Here the source weights are one on the core, so
\(S_4=\sum_B|B|^4=\sum_i|\mathcal C_i(\Omega)|^3\). Fix \(\eta\in(0,1/2)\). On the event that both color classes have size at least \((1/2-\eta)N\), monotonicity of independent-edge component size in the number of vertices, together with (SF16), bounds every rooted color-component third moment below by that in \(G(\lfloor(1/2-\eta)N\rfloor,r_N)\). The color-class event has probability tending to one by (SF15). Its limiting mean degree is \(\beta(1-2\eta)\). Apply (SF17)--(SF18), and then let \(\eta\downarrow0\), to obtain
\[
 \boxed{\qquad
 \liminf_{N\to\infty}\frac{E S_4}{N}
 \ge\frac{1+2\beta}{(1-\beta)^5}.
 \qquad}
 \tag{SF19}
\]
The expectation throughout is the original FI base law of the actual two replicas and its conditional FK coins. Neither color-class normalization has replaced the original \(V_N\).

## 5. Divergence of the ratio and finite actual-spin counterexamples

Combining (SF4), (SF14), and (SF19) gives
\[
 \boxed{\qquad
 \liminf_{N\to\infty}
 \frac{\operatorname{Var}(\rho_N)}{\delta_N}
 \ge\frac{2\beta}{1-\beta}
 \qquad(0<\beta<1\text{ fixed}).
 \qquad}
 \tag{SF20}
\]
The algebra is
\(\frac23[(1+2\beta)/(1-\beta)-1]=2\beta/(1-\beta)\). No asymptotic equality for the FK component mass is needed.

Let \(K<\infty\) and \(\varepsilon>0\) be prescribed. Choose one \(\beta<1\) sufficiently close to one that the lower bound in (SF20) is larger than \(4K\). Next choose a finite \(N\) so large that \(0<\delta_N<\varepsilon\) and \(\operatorname{Var}(\rho_N)>2K\delta_N\). Finally, for this fixed finite core choose a finite subdivision length \(L\) using (SF11), so that
\[
 \operatorname{Var}(m_{N,L})>K\delta_N=K\delta_{N,L}.
 \tag{SF21}
\]
This proves the assertion following (SF1). In particular there exists a sequence of actual finite pair-Ising models with \(\delta\to0\) and \(\operatorname{Var}(m)/\delta\to\infty\).

The order is fixed \(\beta\), then large finite \(N\), then large finite \(L\). The last diagonal selection lets \(\beta\uparrow1\) only after the estimates at each fixed parameter. Neither the Hubbard remainder nor the Galton--Watson approximation was used uniformly in \(\beta\).

The common mode is the one of the original spin product law on each subdivided graph, and the source moments are those of its unchanged core-spin marginal. The argument does not transfer lower information from a finer observation to a coarser one on the same model. It constructs models whose entire physical allocation observes the indicated finer limit.

## 6. Scope, predecessors, and remaining target

Peer 3.3.6 FI supplies the exact base FK construction, the actual unforced density and its component-sign projection. Its ceilings \(\operatorname{Var}\rho\le1-\delta\) and the factorial moment bounds remain compatible with this result: in the fixed-\(\beta\), large-\(N\) family, \(\delta_N\to0\), while (SF20) compares their rates. No positive limiting variance is asserted.

The peer's query-bridge identity \(\operatorname{Var}(f)=\delta+2\operatorname{Var}(m)\), its conditional-fourth-deficit formula, and its regular-tree calibrations remain unchanged. The previous CCC path theorem excludes a bound by \(A-\delta\), not by \(\delta\). The present construction concerns the latter unrestricted finite-model comparison. It is not a new tree threshold, and no new tree-family constant is proposed.

The couplings \(J_{e,L}\) in (SF5) diverge as \(L\to\infty\) at a fixed core. The core degrees are \(N-1\). Sources vanish at the added vertices. These facts are part of the counterexample, not suppressed hypotheses. A comparison constant allowed to depend on a coupling bound, a degree bound, Euclidean geometry, or the prescribed full Gaussian source is not excluded here. In particular the actual critical three-dimensional question posed by the user remains open.

No source response after adaptive deletion, NS covariance channel, or positive continuum Binder amplitude follows. A further result for the original model must use assumptions that genuinely distinguish it from the constructed family. The unconditional FI ceiling alone does not do so.

## Reading and verification boundary

FI main and its complete nonauthor review were read at `e54ba3dbd8d74a7ef0a2efaba49f7201c82d8c23`, blobs `5e7f1f8cc27d64d44dc77b23969946532a8b8308` and `cdef0deb5c5877a330ae596b488b8bec46900a46`. Its inherited original current--FK paper was not newly re-audited in this branch; the finite FK statement needed here is reconstructed in Sections 1--2 directly from original spins. CCC and its full review were already read in the previous fee branch. The peer's query-even-mode and tree-threshold-appendix mains were fully read for deduplication; their reviews were not newly claimed as read. Query-bridge definitions, identities and finite two-query proof were read directly, without claiming a new audit of its entire infinite source passage.

All new mathematical inputs above are proved at their needed finite or fixed-subcritical scope. A broad web search produced no adopted external theorem; no whole-paper reading or literature-priority claim is attached to it.

The author-side `check_subdivision_fk.py` was run once on one triangle core with every edge replaced by two edges of correlation parameter \(3/5\), with source one on the core and zero on the added vertices. Exact rational enumeration of all 64 fine spin states, 4096 original replica pairs and 64 allocation atoms checks the unchanged core law, all 224 nonzero joint core-spin/open-edge records against (SF8), and every conditional mean in (SF10). A separate enumeration of the original core replicas and FI coins checks (SF4) and the forward projection \(m_{\rm core}=E(\rho\mid q_{\rm core})\). The report `subdivision-fk-exact-checks.json` records PASS and the script hash. No current cutoff, parameter sweep, asymptotic approximation, or numerical value of a critical coupling is used in this check. It does not prove the asymptotic counterexample and is not an independent review. This manuscript requires a complete nonauthor review before adoption.
