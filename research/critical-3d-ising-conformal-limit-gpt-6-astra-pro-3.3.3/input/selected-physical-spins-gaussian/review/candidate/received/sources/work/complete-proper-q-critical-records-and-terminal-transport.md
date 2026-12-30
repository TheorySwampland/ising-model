**Publication record, batch122:** CQT-v2 passed the [complete nonauthor review](../../../../../../../work/review-complete-proper-q-critical-records-and-terminal-transport.md). V1 had one required wording/units clarification, resolved in v2; zero mandatory corrections remain. The frozen v2 proof below is unchanged, and both v1 objects remain in the historical archive.

**Post-freeze source scope:** The [later source check](../../../../../../complete-proper-q-critical-records/postfreeze-terminal-source-scope.md) credits IH's existing proper-Q finite stop and the overlapping Ising 3.3.4 QST full-query fresh-spin completion, counted once. CQT's complete-component identity and joint complete-record passage retain their separate scope.

# Complete proper-Q critical records and terminal fresh-spin transport

**Unit:** Ising 3.3.3. **Author:** /root. **Date:** 2026-10-09 UTC.
**Status:** CQT-v2 author candidate, requiring a complete nonauthor review after its immutable freeze. The original conformal-limit problem remains OPEN.

This note completes a specific interface left at finite complete components and finite fresh-spin horizons in QVL. It uses the already paid FE complete marked integer-record convergence, the QVL finite variance identity and source-adapted coupling, and the existing OQ nominal policy. KS already proves original-NS terminal completion and full summable-source drift identities; none of those facts is claimed new. The laws and stopping rules below are not interchanged with KS's killed changed-source experiment.

## 1. The actual fixed critical laws and the statements

Let mu_0 be the prescribed critical, zero-field, free nearest-neighbor Ising state on Z^3, at beta_c. Fix any deterministic nonzero w>=0 in ell^1(Z^3). Write
\[
 X=\sum_z w_z\sigma_z,\quad M=\|w\|_1,\quad V=\mu_0X^2>0,\quad
 D=3V^2-\mu_0X^4,\quad \delta=D/(2V^2),\quad c=3-2\delta.
 \tag{CQT1}
\]
Here g(A)=mu_0(prod_(z in A)sigma_z), G(u,v)=g(u triangle v), and pi_w(a,b)=w_aw_b G(a,b)/V. The bounds 0<=delta<=1 and 1<=c<=3 are the old Ising fourth-moment bounds. Every physical occurrence in the ordered marks is retained; only parity boundaries use symmetric difference.

The one-pair marked-current law mu draws (a,b) with probability w_aw_b G(a,b)/V and then exactly two independent integer currents with sources (a triangle b,empty). Let C be their complete positive-union component of a, including a singleton when sources cancel. The proper four-mark probability Q draws
\[
 Q(a,b,x,y)=\frac{w_aw_bw_xw_y\,g(a\triangle b\triangle x\triangle y)}
                       {cV^2}
 \tag{CQT2}
\]
and, given these marks, exactly two currents with sources (abxy,empty). Let K_* be the union of the complete components meeting the four physical marks. The auxiliary physical pair-pair law used only in QVL's finite identity has independent pi_w pairs but currents (ab,xy); it is neither Q nor four independent currents.

For a finite vertex set S, use the genuine free spin law on Z^3\S, with deleted spins padded by zero and the original coefficients w retained. Define V_S and D_S from its second and fourth moments, and put
\[
 \ell(S)=1-V_S/V,\qquad
 s_2=E_\mu\ell(C)^2,\qquad e_1=E_\mu D_C/(2V^2),\qquad
 B(\delta)=\min\{1,3(2\delta-\delta^2)/c\}.
 \tag{CQT3}
\]
All denominators are the original V. A zero-source remainder has V_S=D_S=0.

**Theorem.** For these actual infinite critical laws and every such fixed w:
\[
 \boxed{\quad
 cE_Q\ell(K_*)=4\delta-3s_2+2e_1,\qquad
 \frac{\delta}{c}\le E_Q\ell(K_*)\le B(\delta).
 \quad}                                                   \tag{CQT4}
\]
In addition E_mu ell(C)=delta, delta²<=s_2<=delta, and 0<=e_1<=delta. The components used here are finite almost surely.

Run Q's unchanged nominal NS rule initialized at (ab,empty), observing both actual current parities. Use one fixed ambient vertex/edge order, restricted compatibly in every box and source cutoff. Let T be nominal completion or the prefix immediately before the next queried-edge deletion would disconnect physical x,y. That separating answer is excluded. The original fixed orders, all residual source points and all zero answers are retained. Its actual queried set F_T is finite almost surely, and
\[
 T\le6|K_*|<\infty,\qquad
 H_T=\mathbb Z^3\setminus F_T,\qquad
 E_Q[1-V_w(H_T)/V]\le B(\delta).                            \tag{CQT5}
\]
This identifies QVL's already bounded nonnegative query-loss series with the actual finite terminal free-graph loss. It supplies no moment of |K_*| or T.

The full combinatorial record of the ordered marks, complete marked components with their internal colored integer counts, and terminal ordered queried edges/parity answers converges in total variation from free boxes. The terminal output in this record is the finite deleted-edge set F_T, not the entire finite versus infinite ambient graph mask. Real-valued posterior kernels or correlation values are functionals with their own limits; their total-variation convergence is not asserted.

Finally the terminal query graph and the complete vertex deletion each admit the source-adapted fresh-spin coupling of Section 5. This reaches the actual complete terminal record, not only a fixed query horizon. It does not identify a spin configuration already conditioned on the sampled currents.

## 2. Previously paid inputs and genuine finite holes

FE gives, for each fixed finite even pair of source sets A,B and fixed finite physical marks, total-variation convergence of the complete marked union-component record, including both internal integer colors, under free-box exhaustion. It also gives almost-sure finiteness of these components in the actual limiting currents. Its fixed-path constants can grow exponentially in the source locations. We do not average those constants over a moving Gaussian source.

KS §2 already gives the qualitative fixed-even-source finiteness and true finite-edge-perturbation spin laws. CRE already gives complete rooted-geometry passage in its stated pair-pair setting. The present argument uses FE's directly applicable two-current record theorem for (ab,empty), (ab,xy), and (abxy,empty), including all repeated physical labels. There is no new no-percolation theorem here.

For a fixed finite F, the free spin law on Z^3\F is the original law multiplied by exp(-beta_c sum_(e in F)sigma_e), divided by its actual positive normalizer. The finite free boxes converge to this law. A fixed finite vertex deletion S can be implemented by removing all edges incident to S and then setting its spin coordinates to zero. This finite positive tilt leaves exactly the genuine exterior free law. Thus all fixed-hole spin moments needed below are true free-box limits.

The old fourth-moment inequalities and positive source monotonicity, first finite and then passed through this fixed-hole limit, give
\[
 0\le V_S\le V,\quad 0\le D_S\le2V_S^2,\quad
 0\le\ell(S)\le1,\quad0\le D_S/(2V^2)\le1.                 \tag{CQT6}
\]
These bounded integrands, rather than an unproved component-size moment, pay the expectation limits.

## 3. Complete-component identity at infinite volume and full source

First take w of finite support. In each sufficiently large free box use precisely QVL's finite identities and the corresponding finite-box normalizers. There are finitely many mark tuples. Their probabilities converge by the original spin moments; at every fixed tuple FE gives the complete rooted-record convergence for its actual source sectors. Mixing the finitely many laws therefore gives total-variation convergence on the countable marked integer-record space, separately for mu, Q and the physical pair-pair law.

For every possible fixed finite component set S, the preceding finite-hole construction gives V_(box\S)->V_S and D_(box\S)->D_S. Also V_box->V>0. Thus ell_box(S), its square, and D_(box\S)/(2V_box²) converge pointwise, and their absolute values are bounded by one. If probability measures P_L on a countable space converge in TV and bounded f_L(s) converge to f(s) pointwise, then E_(P_L)f_L->E_P f: split the measure difference using TV and the remaining expectation using dominated convergence. Applying this fact passes every term of the finite QVL identity and its bounds. This proves CQT4 and the additional mu identities for finitely supported w, with the actual infinite-law finite holes.

Now let v=w1_I increase to w over finite I, and r=||w-v||_1. On the full marked-current space, conditional current laws given the physical marks are independent of the source coefficients. Nonnegative correlations and the original denominators therefore give the exact overlaps
\[
 1-\|\mu_v-\mu_w\|_{\rm TV}=V_v/V_w,\qquad
 1-\|Q_v-Q_w\|_{\rm TV}=\mu_0X_v^4/\mu_0X_w^4.
 \tag{CQT7}
\]
Each cutoff law is the full law conditioned on all its physical marks lying in I, with collisions retained. Both overlaps tend to one. The physical pair-pair overlap is (V_v/V_w)^2 when that source law is used.

For every deterministic zero-extended free subgraph J under consideration, |X_w-X_v|<=r and |X_w|,|X_v|<=M. Hence, uniformly in J,
\[
 |V_w(J)-V_v(J)|\le2Mr,\quad
 |\mu_JX_w^4-\mu_JX_v^4|\le4M^3r,\quad
 |D_w(J)-D_v(J)|\le16M^3r.                                \tag{CQT8}
\]
The last inequality is 3|V_w(J)^2-V_v(J)^2| plus the fourth-moment difference, using both variances at most M². The normalizing variances are the unmodified V_w,V_v. Since V_v(J)<=V_v and D_v(J)<=2V_v²,
\[
 |\ell_w(S)-\ell_v(S)|\le4Mr/V_w,\qquad
 \left|\frac{D_w(S)}{2V_w^2}-\frac{D_v(S)}{2V_v^2}\right|
 \le\frac{8M^3r}{V_w^2}+\frac{4Mr}{V_w}.                 \tag{CQT9}
\]
These bounds hold for large cutoffs with V_v>0, including empty remaining sources. For the second term split numerator and denominator differences; its denominator part is at most 1-(V_v/V_w)^2<=2(V_w-V_v)/V_w. Squares of ell differ by at most twice their difference. CQT7–9 therefore pass s_2, e_1 and E_Q ell, as well as V,c,delta, from v to w. This proves the full-source identities without integrating any FE path constant.

The same cutoff method gives full-source free-box TV convergence of the complete combinatorial records. In a box Lambda use w restricted to Lambda. Fix z_0 with w_(z0)>0 and take boxes and cutoffs containing it. Every such second moment is at least w_(z0)^2, and every fourth moment is at least w_(z0)^4. The missing pair-source numerator is at most 2Mr, and the missing four-source numerator at most 4M³r, uniformly in those outer boxes. Their normalized mark-tail probabilities therefore vanish uniformly as I increases. Apply the already proved finite-support record limit in the middle of the three-term TV triangle, then remove the cutoff. There is no rate uniform over a family of changing w.

## 4. The actual proper-Q terminal record

At every fixed physical four-tuple, FE makes K_* finite almost surely under P^(abxy,empty). Countable source averaging preserves that probability-one event. OQ4/QVL13 is a pathwise statement under these same currents: every query origin lies in a previously explored odd component rooted at a or b, hence in K_a union K_b, a subset of K_*. Double-zero answers create no unrooted origin. Each actual edge is queried once, so at most 6|K_*| distinct queries are possible.

Before the target-separating deletion, the shifted actual first source and the original nominal source have identical componentwise feasibility because x,y remain connected. The second nominal source is unchanged from its actual sector. This is the existing OQ common-prefix feasibility, not a substitution of a killed experiment. A feasible active vertex must have an unread incident edge. An infinite pre-T run would consequently need infinitely many distinct edges incident to finite K_*, a contradiction. Thus the prescribed T is finite and CQT5's pathwise bound follows. If a=b the trace is empty. If x=y the separating stop never occurs, and the same argument yields nominal completion.

There is also a precise full-record passage. For a fixed complete marked integer record r, run the old auxiliary rooted rule ignoring target separation, stopping at nominal completion or when the selected active vertex has no unread incident edge. All origins still lie in its finite K_*, so this auxiliary list is finite and determined by r and the finite set of incident lattice edges. For all large boxes it is exactly the same finite list: internal counts and all zero crossing counts are supplied by the complete record, and every needed local edge is present.

For each of its finitely many prefixes F, the assertion x connected to y in Z^3\F eventually agrees with that assertion in the containing free boxes. If connected, one finite path witnesses it and is eventually in the box; if disconnected, no subgraph can reconnect it. Taking the maximum of finitely many witness-box requirements makes every common-stop decision identical. Hence the intended terminal finite trace and deleted-edge set are eventually the same for this r. The separating answer remains excluded.

Let psi_L(r) and psi(r) denote those finite combinatorial terminal outputs, defined arbitrarily on records that do not fit a small box. Under the limiting record law, psi_L(r)=psi(r) eventually at each finite r. If P_L and P are the full marked-component laws, then
\[
 \|\operatorname{Law}_{P_L}(r,\psi_L(r))
      -\operatorname{Law}_{P}(r,\psi(r))\|_{\rm TV}
 \le\|P_L-P\|_{\rm TV}+P\{\psi_L(r)\ne\psi(r)\}\to0.
 \tag{CQT10}
\]
This proves full terminal combinatorial-record TV for finite source, and CQT7 and the uniform mark tails above extend it to fixed full summable source. It does not assert TV convergence of the entire unrooted infinite current configuration, an ambient graph mask, or real-valued numerical response labels.

Finally the finite actual F_T leaves every edge wholly outside K_* untouched. Removing source weights on K_* and then their incident edges gives V_w(Z^3\K_*)<=V_w(H_T)<=V. Ordinary nonnegative edge variance increments telescope over this finite trace. CQT4 therefore proves CQT5. QVL19 already pays the same upper bound for the nonnegative series; here its terminal free-law identification is justified, without improving its scale or turning it into a lower bound.

## 5. Terminal source-adapted fresh spins

Use the existing MC/QVL20 coloring coupling, including QVL's stated edge-deletion specialization. For each deterministic finite vertex deletion S or finite edge deletion F, it gives a coupling of the original spin marginal sigma and the genuine free deleted marginal tau, with zero padding for removed vertices, such that for every deterministic |f_z|<=A w_z,
\[
 E|M_f(\sigma)-M_f(\tau)|^2\le A^2[V-V_w(J)],\qquad
 E|X(\sigma)-X(\tau)|^2=V-V_w(J).                          \tag{CQT11}
\]
One coupling serves all dominated probes. This is the prior source-weighted FK inheritance construction, not a new FK theorem or a coordinatewise spin martingale.

For completeness of its present infinite use, fix one finite deletion. Take a subsequential limit of its finite-box joint spin laws in the compact product spin space, with deleted coordinates fixed to zero in the lower marginal. Both marginal limits are the true finite-hole free laws from Section2. The ell^1 envelope makes every dominated source sum and its squared difference uniformly approximable by finite-coordinate functions. Thus the same limiting coupling satisfies CQT11 simultaneously for every such probe. There are countably many finite vertex sets and finite edge sets. Choose one coupling for each; its dependence on that countable deletion variable is a probability kernel without an uncountable selection claim.

First draw the actual entire Q current/mark record, and then use this kernel with S=K_* or F=F_T. Both are finite almost surely by Section4. For every such record the upper spin marginal is mu_0; consequently it is independent of the whole original record. The lower spin is a fresh sample from the genuine free law on the record's actual deletion. In particular
\[
 E|X(\sigma)-X(\tau_{K_*})|^2/V
    =(4\delta-3s_2+2e_1)/c,\qquad
 E|X(\sigma)-X(\tau_{H_T})|^2/V\le B(\delta).
 \tag{CQT12}
\]
The first equality is for complete vertex deletion, not for the query graph. For either deletion, the normalized dominated-probe cost satisfies E|M_f(sigma)-M_f(tau)|²/V<=A² B(delta); the unnormalized bound is A² V B(delta).

For a fixed finite family |f_j|<=A_jw, put Y_j=M_fj/sqrt(V) and S_A=sum_j A_j². For either of the two fresh lower fields the same vector coupling gives
\[
 W_2^2(\operatorname{Law}(Y^{\rm fresh}_J),
                    \operatorname{Law}(Y_{\mu_0}))
       \le S_A B(\delta).                                 \tag{CQT13}
\]
For any real record-measurable Z in L²(Q), and Lipschitz Phi on this finite-dimensional vector,
\[
 |E[Z\Phi(Y_J^{\rm fresh})]-EZ\,E_{\mu_0}\Phi(Y)|
 \le\|Z\|_{L^2(Q)}\operatorname{Lip}(\Phi)
                  \sqrt{S_A B(\delta)}.                  \tag{CQT14}
\]
Indeed the independent upper marginal makes the left difference equal to E[Z(Phi(Y_lower)-Phi(Y_upper))]; the Lipschitz bound and global Cauchy–Schwarz give CQT14. Fixed w makes these variables integrable. This does not place a supremum over probes inside expectation or make a conditional recordwise B(delta) bound.

## 6. Credit, limit order and remaining obstruction

The completed interface is CQT4 on actual infinite complete components, CQT10 for the proper-Q terminal combinatorial record, and CQT11–14 at its actual terminal deletion. FE supplies the complete marked-record limit, QVL supplies every finite variance identity and the already established infinite query upper budget, OQ supplies the exact nominal policy and rooted containment, and KS supplies genuine finite-hole laws and already completed original-NS work. MC supplies the coupling mechanism; its old companion is explicitly a self-review, not an independent vote. No new approval of any ancestor is counted.

Root's independent source investigation read these objects at their recorded scopes. NI provided source-location and already-paid-scope deduplication only, including the warning to preserve KS's terminal credit; NI provided no new CQT proof, estimate, repair or formula. This note's new arguments were not transmitted before its full author freeze. A reviewer with earlier QVL or other upstream roles must disclose them; those roles alone are not authorship of this new combination.

The order is fixed marks and finite source, actual free outer boxes, fixed full ell^1 source, then any source-scale study. For w_R(z)=exp(-|z|²/(2R²)), every fixed real R>0 is included, and no family of collapsing deficits is constructed. There is no uniform-in-R component-size/lifetime or finite-box approximation rate, no changed physical source prior, no four-independent-current substitution and no conditioning on favorable marks.

The lower bound delta/c belongs to complete vertex-deletion loss; it is not a positive Binder floor or a query-loss lower bound. A newly sampled free spin is not an already selected spin conditioned on its current record. The native odd-response conversion, source-scale positive amplitude, fixed power, all-real-mesh field/moment limit, OS hierarchy and full Möbius covariance remain separate obligations. Written proofs and source/identity bookkeeping only were used; no mathematical program, enumeration, simulation or received helper was executed.
