# Core source factors and bounded-clock comparisons on actual NS histories

Ising 3.3.3; author /root/new_unit_intake; 2026-10-09 UTC. Author candidate, requiring a separate complete nonauthor review. No repository, remote object or earlier freeze has been changed.

This note combines DH's compensated reciprocal-source process with a bounded predictable spending clock. It proves a complete original-law discounted TV bound, including an improved local weight after actual articulation erasure, and identifies an explicit sufficient geometric condition for removing that discount. That condition is not paid for the actual critical histories. P31's already proved relative-covariance clock and proper-source transfer, and RB's already paid attachment mismatch, keep their original attribution.

## 1. The actual laws and the retained core

Use DH's original four-mark P/Q experiment at fixed nonzero nonnegative source w, with
\[
V=E_GX_w^2,\qquad W_0=\sum_xw_x,\qquad
\alpha_w=W_0^2/V,\qquad c=3-2\delta,\qquad l\le\delta .
\tag{HC1}
\]
The ordered generating pair and indexing pair have their original π laws under P. Q is the proper changed-first-current four-source probability, with its different original four-source prior, unchanged second-color kernel and unchanged nominal NS policy. T is ordinary nominal completion or the prefix before target separation. Q is neither the terminal success-conditioned law nor P31's normalized crossing response. P31's proper finite measure N1 is cQ.

Let σ be the actual LB/RB retained stop with pre-query likelihood Z_k<M and target covariance ratio κ_k≥ρ, where M>1 and 0<ρ<1. The original good-mark and Gaussian-clock flags, when used, stay inside σ. All costs retain k<σ, including the last answer which causes any exit. No after-answer likelihood or source-correlation bound is presumed.

At a retained nonbridge query choose exactly an allowed RB decomposition of its actual query component: a connected core B_k containing the query, and finitely many actual one-vertex attachments, before the answer and independently of the indexing targets. The trivial core is allowed. Write
\[
s_{B,k}=g_{B_k}(S_{B,k})\in(0,1],\quad
v_k=g_{H_k}(S_{1,k}),\quad
\chi_k=v_k/s_{B,k}\in(0,1].
\tag{HC2}
\]
Here v is the full global nominal-source correlation from DH, not SFN's component correlation. Other source components factor, and RB's actual attachment source factors multiply the core source correlation. This proves HC2: χ is precisely the product of those positive factors, each at most one. In particular s_B is at least the original query-component source correlation. No attachment factor is discarded from the definition of v.

The chosen core may change at every query. No martingale property of s_B, χ or a recomputed core potential is assumed. This avoids the comparison-frame reset issue identified in THP.

Write d_k=|q_k-p_k| for the genuine conditional first-color parity discrepancy. It is predictable. Allowed bridges have d_k=0. When targets project to the same attachment vertex, or lie in another connected component, the query discrepancy is zero as in RB. Repeated target labels are included and give zero cost.

## 2. SFN's paid source weight after actual core erasure

This section is a direct application of the already proved SFN local minor bound to RB's actual core; the switching theorem and source/vacuum factorization are not claimed anew.

For distinct target projections z,z', denote the actual source routing factor by R_xy and the vacuum routing factor by v_xy, as in RB. Their exact identities give
\[
r_H^{xy}=R_{xy}r_B^{zz'},\quad
\Delta_H(x,y)=v_{xy}\Delta_B(z,z'),\quad
d_H=d_B .
\]
On the retained sector RB proves
\[
1\le R_{xy}/v_{xy}\le L_*:=3M/\rho.
\]
Apply SFN8 to the core, whose query edge is still a nonbridge and whose actual projected source is feasible:
\[
s_B^2r_Bd_B\le \Delta_B/(1+t\gamma).
\]
Multiplying by R_xy therefore proves
\[
s_B^2r_Hd_H\le
\frac{R_{xy}}{v_{xy}}\frac{\Delta_H}{1+t\gamma}
\le L_*\Delta_H .
\]
The original P-to-Q prefix cancellation, with all actual target masks retained until this nonnegative inequality, and the ordinary variance-loss telescope now give
\[
\boxed{\quad
B_{\rm core}:=E_Q\sum_{\substack{k<\sigma\\ e_k\ {\rm nonbridge}}}
s_{B,k}^2d_k\le L_*l/c\le L_*\delta/c .
\quad}
\tag{HC3}
\]
This is stronger in its retained source weight than merely using s_H²: all erased source factors have been removed from s_B, while their different target routing was paid by RB's actual bound L_*. It is a composition of credited finite inputs, not a new core occupation upper bound without that weight.

A useful local support check follows without the retained likelihood bound. GKS gives r_B≥G_B, and the vacuum attachment factors cancel in the relative drop. Thus
\[
s_B^2d_k\le
\frac{\Delta_B}{G_B(1+t\gamma)}
=\frac{\Delta\kappa_k}{\kappa_k(1+t\gamma)} .
\tag{HC4}
\]
Before T the denominator κ is positive. In particular Δκ_k=0 forces d_k=0. The pathwise clock obtained by summing relative covariance drops is already P31 AC4–6; HC4 does not reassign its authorship or imply an unweighted TV telescope.

## 3. The bounded-spending supermartingale lemma

Let K_k be any nonnegative supermartingale with E K_0≤α. Let a_k≥0 be predictable and suppose, on the complete underlying probability space,
\[
\sum_{k\ge0}a_k\le L
\]
almost surely for a deterministic finite L. Spend is set to zero after any chosen stopping time. Then
\[
\boxed{\quad E\sum_{k\ge0}a_kK_k\le \alpha L.\quad}
\tag{HC5}
\]
This standard optional-budget mechanism is proved explicitly for the needed application. Set U_k=L−Σ_{j<k}a_j≥0. Since a_k and U_{k+1} are known before the next answer,
\[
E(U_{k+1}K_{k+1}\mid\mathcal F_k)
\le U_{k+1}K_k=U_kK_k-a_kK_k.
\]
Summing through a deterministic n, dropping the nonnegative final product and then using monotone convergence proves HC5. L=0 is immediate. Random marks and both answer histories are in the filtration. There is no restart of an initial law at a selected query, no finite expected lifetime assumption, and no uniform integrability assumption on K at an unbounded stop.

DH supplies the actual Q-supermartingale
\[
K'_k=cb_0e^{-C_k}/v'_k,\qquad E_QK'_0=\alpha_w,\qquad
Z_k=\frac{v'_k}{cb_0v_k},
\tag{HC6}
\]
where C is the nonbridge compensator and b0=G_G(x,y). At an allowed odd bridge K' loses the factor t; it is not made a martingale by forgetting that killing. HC5 applies across all those bridge transitions as well. No special transition law is assigned to a_k.

## 4. Exact effective factor and a paid discounted TV occupation

At a retained query define
\[
\Xi_k=e^{C_k}\chi_k .
\]
Combining HC2 and DH's exact likelihood gives the pointwise identities
\[
\boxed{\quad
\Xi_kK'_k=\frac1{Z_ks_{B,k}},\qquad
\frac{a_k}{\Xi_ks_{B,k}}=a_kZ_kK'_k.
\quad}
\tag{HC7}
\]
All factors are positive on the common prefix support. This uses the global v; replacing v by a local source correlation in DH6 would lose χ and invalidate the equality.

Take any predictable a_k supported on retained nonbridge queries, with pathwise total at most L. Since Z_k<M, d_k≤1 and HC5 applies to K',
\[
E_Q\sum_k\frac{a_k}{\Xi_ks_{B,k}}d_k
=E_Q\sum_k a_kZ_kK'_kd_k
\le M\alpha_wL .
\tag{HC8}
\]
Use Hölder on the genuine marked-prefix cost measure E_QΣd_k, first through finite history truncations:
\[
(s_{B,k}^2)^{1/3}
\left(\frac{a_k}{\Xi_ks_{B,k}}\right)^{2/3}
=\left(\frac{a_k}{\Xi_k}\right)^{2/3}.
\]
Equations HC3 and HC8 yield the finite actual-law theorem
\[
\boxed{\quad
E_Q\sum_{\substack{k<\sigma\\e_k\ {\rm nonbridge}}}
\left(\frac{a_k}{\Xi_k}\right)^{2/3}d_k
\le
\left(\frac{L_*l}{c}\right)^{1/3}
(M\alpha_wL)^{2/3}.
\quad}
\tag{HC9}
\]
Zero spend means zero contribution. The conclusion follows by monotone convergence without first asserting finiteness of the unweighted cost measure. Every mask remains predictable. The actual last overshoot is included, and the bound uses its pre-query Z only.

Unlike DH13, HC9 has no fixed query-count parameter or explicit (1+t)^N. It is a discounted, clock-weighted theorem. It is not a removal of DH's exponential cost: its exact remaining factor is Ξ=e^Cχ, and small clock weights also remain visible.

## 5. Two existing physical clocks and an unweighted sufficient sector

For the actual full Gaussian w_R, LB's prospective origin clock implies, along every history before its σ,
\[
a_k=w_R(z_k)\mathbf1_{\{k<\sigma,\ e_k\ {\rm nonbridge}\}},
\qquad \sum_k a_k\le L_{\rm G}:=s_{\rm clk}\lambda_R .
\tag{HC10}
\]
Every such weight is positive at a counted query. The final retained answer is counted, because its prospective origin was already allowed before it. This uses the pathwise clock flag, not HR's terminal-response-only tail as a bound on all of Q.

Alternatively take
\[
a_k=\mathbf1_{\{k<\sigma,\ e_k\ {\rm nonbridge}\}}
\frac{\Delta\kappa_k}{\kappa_k},\qquad
\sum_k a_k\le L_{\rm cov}:=1+\log(1/\rho).
\tag{HC11}
\]
This is exactly the P31 AC pathwise clock, restricted further if necessary. The +1 retains the possible last step crossing below ρ in RB's current-prefix retention rule. CR's different prospective guard need not be imposed. HC4 ensures that this clock has no zero-spend positive-discrepancy query. Applying HC9 to it is a new use of DH's reciprocal process, not a new proof of the AC clock or of AC's proper-N1 transfer.

For either clock and any deterministic A>0, define the original predictable sector
\[
\mathcal G_A=\{k<\sigma,\ e_k\ {\rm nonbridge},\ \Xi_k\le A a_k\}.
\]
Use a new spend \(\widetilde a_k=\Xi_k\mathbf1_{\mathcal G_A}\), whose pathwise sum is at most AL, in HC9. Its left side is the undiscounted cost on that sector. Therefore
\[
\boxed{\quad
J_{\mathcal G_A}:=E_Q\sum_{\mathcal G_A}d_k
\le\left(\frac{L_*l}{c}\right)^{1/3}
(M\alpha_wAL)^{2/3}.
\quad}
\tag{HC12}
\]
This is a genuine unweighted original-Q upper bound on a precisely specified geometric/source sector. It leaves all complementary costs intact; it does not change the record, the successful event or the kernel. No claim that \(\mathcal G_A\) is typical is made.

If a separate actual-model theorem established Ξ≤A_R a on all retained positive-cost queries, then HC12 would apply to the full retained cost. More generally a separately paid complementary cost would suffice. For fixed M,ρ it would tend to zero under
\[
\delta_R\alpha_R^2 A_R^2L_R^2\longrightarrow0 .
\tag{HC13}
\]
Here L_R denotes the chosen clock total in this section, not PB's different susceptibility parameter. HC13 is a sufficient conditional theorem, not an established geometric estimate.

On the accepted scale family with V_R≈R³λ_R and W0≈R³, \(\alpha_R≈R^3/\lambda_R\). Consequently the Gaussian choice requires, up to fixed constants,
\[
\delta_R R^6 A_R^2\to0;
\]
the relative-covariance choice instead requires
\[
\delta_R(R^3/\lambda_R)^2 A_R^2\to0.
\tag{HC14}
\]
These explicit factors cannot be dropped. In particular a bounded A_R on the Gaussian clock would not alone exclude an arbitrary unspecified δ_R→0. No same-SQ or H estimate is enlarged to all real scales by this calculation.

## 6. What the compulsory retained core must still carry

Keep RB's exact original core excess, with its actual routed, generally non-product target matrix. Its credited same-H lower bound is
\[
\mathfrak U_{\rm core}\ge\beta_H/2-C_{\rm RB}\delta,\qquad
C_{\rm RB}=L_*t^{-2}+3(M-1)+3(M-1)/(1-\rho).
\]
For each target pair the routed core excess is at most the actual weighted variation \(r_Hd\). Hence, with every target-dependent clock/sector mask retained,
\[
\mathfrak U_{\rm core}(\mathcal G_A)\le cJ_{\mathcal G_A}.
\]
The core sum consists of nonnegative terms, so its complementary sum has the rigorous necessary lower bound
\[
\boxed{\quad
\mathfrak U_{\rm core}(\mathcal G_A^c)
\ge \frac{\beta_H}{2}-C_{\rm RB}\delta
-c\left(\frac{L_*l}{c}\right)^{1/3}
 (M\alpha_wAL)^{2/3}.
\quad}
\tag{HC15}
\]
This is a localization of actual cost, not a probability estimate for the complement. In particular it does not assert positive original probability of any fixed rare cylinder. If the last crossing answer lies in that complement, its full preceding local cost remains there.

RB has already paid the exterior source/vacuum routing mismatch. HC15 does not revive it as a missing term. GS's conditional-covariance/Schur bound remains a valid local upper comparison for the core, with its actual changing source potential and time sum unpaid. THP's fixed-coupling cycle rules out a graph-uniform pointwise transverse-to-deletion comparison; it is not a critical cubic averaged counterexample. No such example is added here.

P31 CR now supplies a distinct growing-likelihood crossing phase and a necessary logarithmic KL core-plus-tail obligation. Its proper guard and entropy reconstruction are not replaced by RB's fixed-band TV lower bound. HC9 is a TV statement; neither the entropy-secant factor nor CR's long-and-extreme tail is controlled by setting d≤1.

## 7. The killed-clock measure exposes the exact remaining tilt

For a clock a with total at most L>0 define the finite measure on time-labelled prefixes
\[
d\Omega_a(k,\omega)
=\frac{a_kK'_k}{\alpha_wL}\,dQ(\omega).
\tag{HC16}
\]
HC5 gives Ω_a(total)≤1. It is a clock occupation of DH's killed reference, not Q and not P31's proper N1/c. Even when the underlying Q path law is a probability, this new measure is only a subprobability.

On positive-spend queries there is an exact identity
\[
E_Q\sum_{a_k>0}\frac{d_k}{s_{B,k}}
=\alpha_wL\int
 Z_k\frac{\Xi_kd_k}{a_k}\,d\Omega_a .
\tag{HC17}
\]
For either physical clock HC10–11 no positive-discrepancy term is omitted. For a general clock a possible zero-spend discrepancy must be added on the left and is not represented by this measure.

This identifies a concrete remaining average; it does not pay it. Indeed back-substitution gives
\[
\boxed{\quad
\int\frac{\Xi_kd_k}{a_k}\,d\Omega_a
=\frac1{\alpha_wL}
 E_Q\sum_{a_k>0}\frac{d_k}{Z_ks_{B,k}}.
\quad}
\tag{HC18}
\]
On the original two-sided LB band this is precisely comparable to the original inverse-core-source cost, with the actual pre-query factor Z retained. Assuming it bounded merely because Ω_a has total mass at most one would be circular. Likewise, bounding a Gaussian or relative-covariance clock under proper Q or N1 does not bound this different cost-weighted killed-reference integral.

DH already proves κ_* n_nb≤C≤log(1+t)n_nb in the actual cubic model. If the chosen core is the entire sole source-bearing component, χ=1 and Ξ=e^C, so the old exponential obstruction remains explicitly. A useful actual attachment projection may make χ small, but RB does not prove that its source factors offset C at the required rate, or that useful erasure is frequent. No independent-source draw, current-law reset or Gaussianized allocation is introduced to assert that cancellation.

## 8. Critical passage, roles and exact limits of the result

The finite local proofs use SFN's complete-current minor inequality and RB's actual spin factorization. For the actual critical free cubic law, fix physical marks and a finite revealed prefix first. The finite actual source set and finitely chosen attachment factors have positive correlation limits through free boxes; a nonbridge has a finite alternate-path witness. Other source components factor as in DH/GS. No infinite block-tree structure or uniform lower source denominator is required.

The supermartingale K' and exact initial mean α are the already reviewed DH fixed-source construction. HC5–9 are proved first at bounded query horizons on that actual law; nonnegative convergence supplies the full occupation. No mass-preservation claim for K' at an unbounded terminal time is needed. Thresholds and clocks are evaluated directly on the limiting prefix law rather than passed as discontinuous indicators through a weak limit.

At each fixed real R, the original complete Gaussian remains summable and the original π,Q,V are unchanged. DH's initial source sum is exactly W0²/V, so the marked-mixture supermartingale and clock estimates have that finite mass. The source and target sums in HC3 and HC15 are the original nonnegative sums. Only after those fixed-R statements are established are R-dependent parameters chosen; the RB lower bound and susceptibility comparisons retain their original H/SQ scopes.

The task and prior sources were supplied by root; root did not supply the bounded-spending proof, effective-factor calculation or new inequalities HC3–18. I previously wrote the complete nonauthor DH review, and authored PB/PTA/GP/MQ/BQ in separate tasks; those roles are not independent votes for this new author manuscript. DH remains foundation_audit's work; SFN is likewise theirs. THP is transport_review's work. P31 AC, CR and their review retain their actual peer authors and reviewer, as does peer334 GS/RB. The four P31 objects were fully read before this manuscript was written, at fixed b30254c00b4bf9e5e6e52951ba0e11b69f0fa8d9; no broader ancestor audit is inferred.

Fresh full source reading totals 2,400 LF, with 316 LF of exact previously complete review reading retained; the ledger distinguishes them. No mathematical program, finite enumeration, numerical scan, symbolic checker or simulation was written or run. Metadata operations only copied exact sources and checked identities. There is no actual-cubic mean counterexample, no new full-history upper payment, no positive non-Gaussian amplitude and no conformal-limit solution. The new verified-by-author output is the bounded-clock discounted theorem, the precise original-Q sufficient sector, and its remaining source/clock ratio account. Independent review is still required.
