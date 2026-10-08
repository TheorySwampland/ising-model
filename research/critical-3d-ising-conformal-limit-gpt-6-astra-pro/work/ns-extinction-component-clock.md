# P24: a coloured component transport for extinction and a Gaussian query clock

2026-10-08 UTC. Ising 3.3.1. Author-stage scratch manuscript by p24_history. All repository files and all other units remain read-only. O1–O5 remain open. This note neither proves a positive fourth deficit nor replaces the actual single-stop capture law.

The current Ising 3.3.5 source-extinction pairing-separation theorem, ES8–ES13, is adopted with credit. It already identifies the alternative-pairing sector of the same coloured changed-source experiment and its exact killed-collision mass. The accepted two-component packing and its legal NS shadows are also existing own P21 inputs. The new interface below performs an explicit whole-component colour transport **only on that disjoint sector**, reconstructs the original nominal killed history from those two decorated components, and obtains a susceptibility-sized Gaussian query-clock bound. It does not apply a union-event switching identity directly to a colour-sensitive history.

## 1. Law and inherited sector identity

First fix a finite connected loopless free zero-field Ising graph \(G\), with common finite positive coupling \(J\), maximum degree \(\Delta_*\), and \(0\ne w\ge0\). Write
\[
 G_{uv}=\langle\sigma_u\sigma_v\rangle_G,
 \quad F(u)=\sum_vw_vG_{uv},\quad
 V=\sum_uw_uF(u)>0,
 \quad \delta=-\kappa_4(M_w)/(2V^2).
 \tag{HR1}
\]
All ordered physical marks, including repetitions, are retained. Boundaries are symmetric differences. Integer currents are used for complete positive components; the original simultaneous NS rule still queries their two parities, with its original fixed vertex and incident-edge orders.

Let \(\mu\) be the original sourced-plus-vacuum law with physical pair weight \(w_aw_bG_{ab}/V\). Its completed ordinary record is \(\beta\), actual residual graph is \(H_\beta\), and
\[
 \ell_\beta=1-V_{H_\beta}(w)/V,
 \qquad l=E_\mu\ell_\beta\in[0,\delta],
 \qquad m=2-2\delta+l.
 \tag{HR2}
\]
The source extinction drift at its query \(k\) is \(\mathcal L_{1,k}\), as in SE4. Its total mean is \(E_\mu\sum_k\mathcal L_{1,k}/V=m\).

Define a finite measure on four marks and two complete integer currents by
\[
 d\mathfrak N(a,b,x,y,n_1,n_2)
 =\frac{w_aw_bw_xw_y}{V^2}
 g(a\triangle b\triangle x\triangle y)\,
 dP_G^{a\triangle b\triangle x\triangle y,0}(n_1,n_2).
 \tag{HR3}
\]
Its mass is \(c=3-2\delta\). Run the KS nominal algorithm with initial charges \((a\triangle b,0)\), killing at the first reveal that makes an original residual source infeasible. Query indices are \(k=0,1,\ldots\). Denote killing by \(\mathsf K\), the positive number of queries through killing by \(\kappa\), and the full prefix including its last query, of index \(\kappa-1\), by \(\widehat\beta\).

Let \(\mathsf A\) mean that all four physical marks lie in one complete positive-union component. Let \(B_1\) mean that \((a,x)\) and \((b,y)\) lie in two distinct positive components, and let \(B_2\) exchange \(x,y\). The two events are disjoint, also with coincident labels. Their union is \(B=E_{ab|xy}^{\,c}\). The adopted peer ES theorem states
\[
 \mathsf K=B\mathbin{\dot\cup}(\mathsf K\cap\mathsf A),
 \quad \mathfrak N(B_i)=1-\delta,
 \quad \mathfrak N(\mathsf K\cap\mathsf A)=l,
 \quad \mathfrak N(\mathsf K)=m.
 \tag{HR4}
\]
In particular, every record in \(B\) is killed. The theorem is about the same coloured \((abxy,0)\) current record; it does not switch colours in the killing event. The source reading for this adoption is stated in §8.

For any nonnegative predictable function \(\Psi_k\) of an original feasible prefix and its next query, first-killing prefix cancellation gives
\[
 \boxed{
 E_\mu\sum_{k<\tau}\frac{\mathcal L_{1,k}}V\Psi_k
 =\int_{\mathsf K}\Psi_{\kappa-1}(\widehat\beta)\,d\mathfrak N.
 }
 \tag{HR5}
\]
The prefix used on the right is feasible before the last query, whose zero-based index is \(\kappa-1\), after exactly \(\kappa-1\) completed reveals. The next edge and origin are predictable at that feasible prefix. Thus the score on the right is evaluated before the forbidden parity reveal, exactly as on the left. For a single target pair, the original prefix weight cancels its original source denominator against the forbidden shifted numerator; summing the \(w_xw_y\) targets and the physical pair law gives HR5. No post-kill extension is used. Nonnegative sums include all source repetitions. This is the functional version of KS prefix cancellation and ME17, not a new initial response identity.

## 2. Exact colour transport on the disjoint sector

A canonical decorated component record \(\eta\) consists of its connected positive vertex set \(C\), ordered physical pair \((u,v)\in C^2\), and the two internal integer currents, with the first colour sourced at \(u\triangle v\), the second vacuum, and zero current on every boundary edge of \(C\). Denote the original sourced-plus-vacuum complete-component law by \(Q^{\rm aug}_{G,w}\).

Let \(\nu_2\) be the existing accepted two-component subprobability, retaining both canonical coloured records. Its finite raw weight is
\[
 \nu_2(d\eta_1\,d\eta_2)
 =\frac{b_w(d\eta_1)b_w(d\eta_2)
 Z_0(G\setminus(C_1\cup C_2))^2}
 {V^2Z_0(G)^2},\qquad C_1\cap C_2=\varnothing.
 \tag{HR6}
\]
Here \(Z_0\) is the **integer-current** vacuum partition, and \(b_w(d\eta)\) includes the internal product of \(J^{n_e}/n_e!\) and the two physical source coefficients. It contains no ambient source normalizer. Formula HR6 is EJ3 at \(k=2\), with its full decoration; its mass is \(1-\delta\). It is not a product of independent component laws.

**Coloured transport.** On \(B_1\), the original changed first current has the two physical sources \(a,x\) inside \(C_1\), and \(b,y\) inside \(C_2\); the second current is vacuum in each. Swap the **entire two colour records inside \(C_2\)**, leaving \(C_1\) and the unmarked exterior unchanged. All boundary counts of \(C_2\) are zero. This is an involution, leaves the full positive support unchanged, and preserves the product of the two current weights edge by edge. Its new global sources are \(a\triangle x\) in colour 1 and \(b\triangle y\) in colour 2. Conversely, a two-sourced record with these distinct marked components is returned to the changed-source record by the same component swap.

This is a coloured-record bijection **on the specified disjoint sector**. It requires no conditional colour resampling and no use of a union switching formula for \(\mathsf K\). After standardizing the second component's sourced colour to first, the two resulting decorated component records have exactly the law \(\nu_2\). On \(B_2\), the same construction uses the pairs \((a,y),(b,x)\). Empty source boundaries from repeated marks are allowed: the complete marked component and its ordered labels remain present, and swapping its two vacuum colours is still weight preserving.

There is also a direct reconstruction. Given \((\eta_1,\eta_2)\) from the accepted measure \(\nu_2\), place both canonical sourced currents in global colour 1 and both canonical vacuum currents in global colour 2; all boundary edges of the two components have zero counts. Initialize the nominal charges at the **first label of each component**, \((u_1\triangle u_2,0)\). Run the original nominal algorithm in the original ambient graph \(G\). It reads no unmarked exterior current: every charged vertex stays in the odd core rooted at \(u_1,u_2\), which is contained in \(C_1\cup C_2\); a double-even boundary query creates no external charge. Its finite lifetime therefore depends only on the two decorated records and their actual zero boundary counts. Denote this deterministic killed-prefix map by \(\mathfrak k_G(\eta_1,\eta_2)\).

Since the two labelled components are distinct, this reconstructed run lies in the inherited \(B\) sector and must kill. Restoring the two alternative arrangements of the target labels gives, for every nonnegative functional \(\Phi\),
\[
\begin{aligned}
 \int_B\Phi(a,b,x,y,\widehat\beta)\,d\mathfrak N
 &=\int\nu_2(d\eta_1d\eta_2)
 \bigl[\Phi(u_1,u_2,v_1,v_2,\mathfrak k_G)\\
 &\hspace{34mm}+\Phi(u_1,u_2,v_2,v_1,\mathfrak k_G)\bigr].
\end{aligned}
 \tag{HR7}
\]
The killed history is identical in the two terms: the physical nominal roots are \(u_1,u_2\), and changing the order of the two target labels does not change the current boundary or query rule. HR7 is the promised joint-history transport. Its reference is the explicitly coalesced **accepted packing history**, not two ordinary independent NS histories.

## 3. Legal replay and the exact marginal deletion density

Separately run the existing EJ15 single-source shadow map \(\mathfrak s_G\) on each canonical decorated component \(\eta_i\), using its actual pair \((u_i,v_i)\). All exterior currents can again be discarded because the true single-source query touches only that component and its zero boundary. This gives legal replay records \(\beta_i=\mathfrak s_G(\eta_i)\), each evaluated on its own actual graph \(H_{\beta_i}=G\setminus F_{\beta_i}\), in the same original ambient \(G\).

Integrating the second raw component in HR6 gives the existing accepted-packing marginal
\[
 \nu_2^{(1)}(d\eta)
 =\frac{V_{G\setminus C}(w)}V\,Q^{\rm aug}_{G,w}(d\eta).
 \tag{HR8}
\]
For clarity, after the first component is fixed, summing the second component and its two exterior vacuum currents produces \(V_{G\setminus C}(w)Z_0(G\setminus C)^2\); the remaining factors are precisely the single augmented weight. The same identity holds for coordinate 2 by exchangeability. Thus, for every nonnegative intrinsic component score \(f\),
\[
 \boxed{
 \int_B f(C_a,\text{its canonical record})\,d\mathfrak N
 =2E_{Q^{\rm aug}}\!\left[\frac{V_{G\setminus C}}Vf(\eta)\right]
 \le2E_{Q^{\rm aug}}f(\eta).
 }
 \tag{HR9}
\]
The corresponding statement holds for the component \(C_b\). HR9 may be used for unbounded nonnegative scores by monotone summation. It does not describe the actual original physical pair \((a,b)\), which lies in two different transported components.

For a legal original single-stop record define
\[
 d_\beta
 =E\!\left[1-\frac{V_{G\setminus C}(w)}V\,\middle|\,\beta\right]
 =\ell_\beta+E_\xi\frac{\mathscr H_{H_\beta,w}(T_{\beta,\xi})}V.
 \tag{HR10}
\]
The equality uses precisely SP4–SP9's conditional complete-component clearing, with actual queried padding and actual \(H_\beta\). Hence \(0\le d_\beta\le1\) and \(E_\mu d_\beta=\delta\). If \(\delta<1\), the marginal law \(\bar\mu\) of either legal replay conditional on \(B\) obeys
\[
 \boxed{
 \frac{d\bar\mu}{d\mu}(\beta)=\frac{1-d_\beta}{1-\delta},
 \qquad
 d_{\rm TV}(\bar\mu,\mu)
 =\frac{E_\mu|d_\beta-\delta|}{2(1-\delta)}\le\delta.
 }
 \tag{HR11}
\]
The last bound follows from \(0\le d\le1\), \(Ed=\delta\): convexity gives \(E|d-\delta|\le2\delta(1-\delta)\). The accepted marginal mechanism and this elementary bounded-density estimate are credited to P21; the present use identifies exactly which legal replay arises from the extinction transport. In particular SP18 gives only
\[
 E_{\bar\mu}q_\beta\le\frac{E_\mu q_\beta}{1-\delta}
 \le\frac{\delta}{\tanh^2J\,(1-\delta)}.
 \tag{HR12}
\]
Thus a putative small-deficit branch makes the transported legal replay capture small. Its construction is not a positive capture theorem.

The nominal killed prefix and the two legal replays must not be identified. On a single-edge graph \(u\!-\!v\), take \(a=x=u,b=y=v\), and both changed currents identically zero. This is a positive-weight \(B\) record. Both legal repeated-pair replays stop at time zero. The nominal \((u\triangle v,0)\) experiment queries the edge and is killed by its double-even value. Therefore even the inclusion \(F_{\widehat\beta}\subset F_{\beta_1}\cup F_{\beta_2}\) is false in the allowed class. This finite contact example rules out that deterministic shortcut; it is not a critical asymptotic counterexample.

## 4. A nonnegative weighted query-clock estimate

Let \(h\ge0\) be a deterministic finitely supported vertex weight. In the nominal killed history put
\[
 Q_h(\widehat\beta)=\sum_{r=0}^{\kappa-1}h(z_r),
 \tag{HR13}
\]
where \(z_r\) is the charged origin of the query of index \(r\), the \((r+1)\)-st query. The final origin is predictable before the killing reveal. Every origin lies in \(C_a\cup C_b\), and every vertex can originate at most \(\Delta_*\) distinct edge queries. Therefore, on \(B\),
\[
 Q_h\le\Delta_*[N_h(C_a)+N_h(C_b)],
 \qquad N_h(C)=\sum_{z\in C}h(z).
 \tag{HR14}
\]
The inherited complete-component one- and two-visit formulas, EP3, give
\[
 E_{Q^{\rm aug}}N_h(C)=\frac1V\sum_zh(z)F(z)^2,
\]
\[
 E_{Q^{\rm aug}}N_h(C)^2
 \le\frac2V\sum_{z,y}h(z)h(y)G_{zy}F(z)F(y).
 \tag{HR15}
\]
Combining HR9 and HR14, and using \((s+t)^2\le2(s^2+t^2)\), proves
\[
 \boxed{
 \int_B Q_h\,d\mathfrak N
 \le\frac{4\Delta_*}V\sum_zh(z)F(z)^2,
 }
 \tag{HR16}
\]
\[
 \boxed{
 \int_B Q_h^2\,d\mathfrak N
 \le\frac{16\Delta_*^2}V
 \sum_{z,y}h(z)h(y)G_{zy}F(z)F(y).
 }
 \tag{HR17}
\]
These are bounds for the **unnormalized noncollision extinction submeasure**, of mass \(2(1-\delta)\). No collision term is hidden in the constant. Formula HR17 does not assert a second moment for the full extinction measure, whose all-four-connected killed part can have unbounded geometric observables despite mass \(l\).

Together with HR4, Markov's inequality gives, for \(s>0\),
\[
 \int_{\mathsf K}\mathbf1_{\{Q_h>s\}}\,d\mathfrak N
 \le l+\min\!\left\{
 \frac{4\Delta_*}{Vs}\sum hF^2,
 \frac{16\Delta_*^2}{Vs^2}\sum_{z,y}h(z)h(y)G_{zy}F(z)F(y)
 \right\}.
 \tag{HR18}
\]
This gives a finite exceptional mass plus an explicit deterministic tail. The exceptional mass may be used for bounded events; it is never multiplied by an unbounded query count.

## 5. The full critical Gaussian clock

Now take the prescribed infinite critical free \(\mathbb Z^3\) law, at its exact critical coupling, and for every fixed real \(L>0\) use
\[
 w_L(z)=e^{-|z|_2^2/(2L^2)},\qquad
 \Theta_L=F_L(0),\qquad
 \mathcal T_L=Q_{w_L}.
 \tag{HR19}
\]
The fixed-scale construction is justified in §6 before allowing \(L\) to grow. The established Gaussian potential bound is \(F_L(z)\le\Theta_L\). It gives directly
\[
 \sum_z w_L(z)F_L(z)^2\le\Theta_LV_L,
\]
\[
 \sum_{z,y}w_L(z)w_L(y)G_{zy}F_L(z)F_L(y)
 \le\Theta_L^2V_L.
 \tag{HR20}
\]
Thus the noncollision extinction measure satisfies, at every fixed real scale,
\[
 \boxed{
 \int_B\mathcal T_L\,d\mathfrak N_L\le24\Theta_L,
 \qquad
 \int_B\mathcal T_L^2\,d\mathfrak N_L\le576\Theta_L^2.
 }
 \tag{HR21}
\]
These constants use \(\Delta_*=6\) and are not optimized. No critical exponent, SQ scale selection, quantitative no-escape estimate, or finite mean total component size enters HR21.

In the original feasible history define the predictable cumulative clock
\[
 \mathcal T_{L,k+1}=\sum_{r=0}^{k}w_L(z_r),
 \qquad k<\tau.
\]
Using HR5 in HR18 yields the corresponding **original-law response tail**
\[
 \boxed{
 E_{\mu_L}\sum_{k<\tau}\frac{\mathcal L_{1,k}}{V_L}
 \mathbf1_{\{\mathcal T_{L,k+1}>s\Theta_L\}}
 \le l_L+\min\{24/s,576/s^2\}.
 }
 \tag{HR22}
\]
When \(m_L>0\), the original extinction-weighted selected-bridge probability on completed original records and a distinguished query is
\[
 \widehat\mu_{1,L}(d\beta,k)
 =\frac{\mathcal L_{1,k}(\beta)}{V_Lm_L}\,\mu_L(d\beta),
 \qquad 0\le k<\tau(\beta).
\]
Only actual remaining-graph bridges have positive drift. Divide HR22 by \(m_L\) for this probability. In particular, on any hypothetical sequence \(\delta_L\to0\), the Gaussian weighted clock \(\mathcal T_{L,k+1}/\Theta_L\) is uniformly tight in that selected-bridge law. More explicitly,
\[
 \limsup_{L\to\infty}
 \widehat\mu_{1,L}\{\mathcal T_{L,k+1}>s\Theta_L\}
 \le\tfrac12\min\{24/s,576/s^2\}.
 \tag{HR23}
\]
The same statement controls local raw queries: for \(R>0\), the count of origins in \([-RL,RL]^3\) is at most \(e^{3R^2/2}\mathcal T_L\), since \(w_L\ge e^{-3R^2/2}\) on that window.

This differs from the early raw-query horizon in ME28–ME31. HR22 controls a **Gaussian-weighted** count on the susceptibility scale \(\Theta_L\); distant queries carry their actual small Gaussian weight. It does not bound the total unweighted query count by \(O(\Theta_L)\), does not control how far a component travels, and does not supply a uniform second moment for the full selected-bridge clock. The noncollision second moment in HR21 is the proved one.

## 6. Fixed-source passage

For fixed marks, the adopted KS fixed-path tilt and critical no-infinite-component input give finite marked complete positive components for the original and changed finite-source currents. Both the colour swap and the two deterministic maps \(\mathfrak k_G,\mathfrak s_G\) read only those finite components and finitely many boundary edges. Their colour records and query decisions therefore stabilize under genuine free-box exhaustion; feasibility of every fixed finite deleted graph has the KS passage. The sector identity has the peer ES fixed-tuple passage. No artificial free-box exterior is counted as a query cut.

For a fixed finite source cutoff, the bounded-density identity HR8 and the conditional SP identity HR10 pass by complete-record localization and bounded covariance convergence. HR7 passes first for bounded record functions. For nonnegative intrinsic scores, pass bounded truncations and then increase the truncation; HR15 is an already established fixed-source one/two-visit identity. This supplies HR16–HR18 without asserting a mean radius or whole component size.

At a fixed real \(L\), restore the full Gaussian using its \(\ell^1\) source tail and the original four-mark nonnegative weights. All correlations are at most one, and the normalized original pair laws have their established total-variation cutoff passage. The accepted two-component law at criticality is the localized nonmeeting part of the genuine two-sourced current law, not a formula involving an infinite-volume partition function. The finite raw formula HR6 was used only before this passage. The positive conditional factor \(V_{G\setminus C}(w_L)/V_L\le1\) converges uniformly in \(C\) under this fixed-scale source cutoff. These observations retain HR7–HR12.

For HR16–HR17 first use finitely supported \(h\), then increase \(h\) to \(w_L\). Their deterministic right sides are finite by HR20. Monotone convergence proves HR21. HR5 at criticality is first established for a finite query horizon and fixed marks by cylinder cancellation, and then summed monotonically over horizons and target marks; KS supplies the actual finite lifetime. Applying it to the predictable clock event proves HR22. Only after all these fixed-\(L\) laws are defined is \(L\) allowed to grow in HR23.

## 7. What this pays and what remains missing

The new transport removes a particular ambiguity: the dominant alternative-pairing extinction sector has an exact representation by two **accepted decorated complete components**, with an explicit colour coalescence and the original nominal roots. Its ordinary legal single-pair replays have the old accepted-packing deletion density, while its nominal query geometry has the new HR16–HR23 envelope. Thus large response need not be left with no quantitative local history control merely because its four-mark marginal does not dominate ordinary original histories.

The central payment remains open. A large first-colour drift can have source-normalizer amplification. HR22 confines most of that weighted response to a controlled Gaussian query-volume range, but does not convert its source-inserted side potentials into retained nonnegative energy on the **original actual terminal** \(D_\beta,H_\beta\). The two legal replay captures are different functions, and the contact example shows why their query sets cannot replace the nominal killed prefix. The accepted two-component law is not independent; its complete components also cannot replace the smaller active pool. A positive original \(E_{\mu_L}q_\beta\), or a valid comparison paying the late response into \(E_{\mu_L}(\ell_\beta+q_\beta)\), still needs new three-dimensional input.

## 8. Source and contribution boundary

Fresh full reads by this contributor: root AGENTS.md; own ME, SE, KS, SP, EJ (exchangeable-source-shadow-bound.md), SR (ns-sequential-stopping-retention.md), and EP (retained-boundary-trial-memo.md); plus peer Ising 3.3.5 source-extinction-pairing-separation.md and its entire nonauthor review, fetched by the intake contributor at remote commit d6e49bf6cbf0a49368a5a4377ae7918d8b62261c. An initial aggregate display of SE/KS/SP was truncated; each of the three was subsequently read separately in full. Bounded searches of own critical-rooted-exhaustion.md and two-source-deletion-stability.md were navigation, not full proof reads. This note inherits KS's stated critical-current ancestry and EP's stated finite visitation input; it does not claim a fresh full audit of their primary sources.

The root requested investigation of a genuine history transfer, pointed out the existing P21 packing/shadow and sequential-retention manuscripts, and required preservation of original laws and source normalizers. The intake contributor identified and supplied the newly published peer ES result and its exact scope. Before that discovery, this contributor independently noticed its sector mechanism; that overlapping observation is **not** recorded as a new claim here. The explicit disjoint-component colour transport HR7, its replay identification with HR10, and the weighted query-clock deduction HR16–HR23 were developed by this contributor using the credited existing ingredients. Root and intake communications are research coordination, not independent whole-manuscript review.

No new external theorem was adopted, no diagnostic or old checker was run, and no formal verification is claimed. Only this scratch manuscript and its reading ledger were written. Mathematical adoption requires a separate complete nonauthor review of the frozen final text.
