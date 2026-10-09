# Original-query occupation and polynomially discounted core information

Ising 3.3.3; OQ-v1; author /root/transport_review; 2026-10-09 UTC. New author manuscript requiring a complete separate nonauthor review. Every earlier frozen object, repository file and remote ref is unchanged.

The new bound concerns the actual proper four-source law Q, not DH's killed reference. Conditional on each initial target pair, the whole original nominal NS Gaussian-origin clock has mean at most 2 Delta lambda_R. Keeping that conditional normalizer allows a target-dependent entropy coefficient to be integrated without pretending that Q has the ordinary target prior pi. Together with FF's relative finite-fault comparison, this pays the original KL sum weighted by w_R/(1+C), with no exponential core discount, no likelihood cap and no CO certification restriction on CP's auxiliary erasures. Its coefficient has no small fourth-defect factor. The old defect-sensitive discounted bound remains separate. Unweighted information, a scale-uniform high-core tail and the non-Gaussian conformal-limit goal remain unpaid.

## 1. Original laws, normalization and stopping rule

Initially work on a finite connected loopless zero-field ferromagnetic graph G, with positive finite edge couplings and maximum incidence degree Delta. Let g(A) be its normalized spin correlation for the mod-two source A, let G_az=g(a triangle z), and use a nonzero nonnegative source w. Set
\[
 X=\sum_a w_a\sigma_a,\quad W=\sum_a w_a,\quad V=EX^2,
 \quad F_z=E(X\sigma_z),\quad F_* =\sup_z F_z,
 \quad c=EX^4/V^2=3-2\delta\in[1,3]. \tag{OQ1}
\]
All physical occurrences are ordered and retained; source sets use symmetric difference, so coincident labels cancel only in their parity charge. The factorial current law with source A is denoted P_G^A, and P_G^{A,0} denotes two independent currents n_1,n_2 with respective sources A and empty. These are genuine integer currents, including their positive even multiplicities.

The ordinary experiment mu draws (a,b) with pi_ab=w_aw_b G_ab/V and then currents with sources (a triangle b,empty). Its nominal algorithm is exactly NS4: start with these two nominal source vectors, query both parity bits of the first unqueried incident edge of the first currently active vertex, and update both residual source vectors. Vertex and edge orders are fixed beforehand. P adds an independent target pair (x,y) with law pi. The proper probability Q instead draws
\[
 Q(a,b,x,y)=\frac{w_aw_bw_xw_y\,g(a\triangle b\triangle x\triangle y)}{cV^2}
 \tag{OQ2}
\]
and uses actual current sources (a triangle b triangle x triangle y,empty), while running the unchanged nominal (a triangle b,empty) algorithm. The denominator cV^2 is EX^4, so the total mass is one. This is DH/CP's Q, not NS's differently named original pair-pair experiment, not cQ, and not a collision-conditioned law.

Let H_k be the graph after k queried edges. T is nominal completion or the prefix immediately before the next deletion would disconnect the physical targets. The target-separating answer is excluded by this definition. Before T, the nominal first source and its target-shift have the same componentwise feasibility, so the algorithm can always query the prescribed edge under either law. Residual sources can have many points. Nothing here substitutes TIP's pair-or-empty priority policy for NS4.

For each supported target pair define the true conditional normalizer
\[
 D_{xy}=E(X^2\sigma_x\sigma_y)
       =\sum_{a,b}w_aw_b g(a\triangle b\triangle x\triangle y),
 \qquad q^{\rm tar}_{xy}=\frac{w_xw_yD_{xy}}{cV^2}. \tag{OQ3}
\]
Thus Q conditioned on (x,y) draws (a,b) with mass w_aw_b g(abxy)/D_xy. D_xy is strictly positive on the connected positive-coupling graph when w is nonzero: diagonal a=b terms already give G_xy sum_a w_a^2>0. Zero target weights have zero target mass. The undivided formulas below also make sense on zero-mass targets; no conditional law is assigned there.

## 2. Original integer-current root containment

For the sampled complete currents let K_a and K_b be their positive-support union components, retaining the physical roots as singletons. They are not odd-only components, FK components, or components obtained by adding Bernoulli edges. Write z_k for the actual query origin. For every prequery k<T,
\[
 z_k\in K_a\cup K_b,\qquad
 \sum_{k<T} f(z_k)\le\Delta\left(\sum_{z\in K_a}f(z)+\sum_{z\in K_b}f(z)\right)
 \quad(f\ge0). \tag{OQ4}
\]
This is the NS7–8 rooted-origin induction applied to the nominal sources actually used here. To verify it without a pair-source shortcut, let O_k contain the previously queried edges for which at least one observed parity bit equals one. Initially its only relevant rooted components are the singletons a,b. At every prefix the nominal sources are q_1=a triangle b triangle partial eta_1 and q_2=partial eta_2. If the selected active vertex has no incident edge of O_k, its active bit must come from the initial nominal source, hence it is a or b. Otherwise it is already in a rooted O_k component by induction. A positive answer in either color attaches the new edge to that component. A double-zero answer adds no positive edge or new source endpoint. Induction therefore roots every nontrivial O_k component at a or b, even when the second color absorbs a vacuum loop or creates several active source vertices.

Changing to another first active vertex is not a restart at an arbitrary vacuum site: that active vertex obeys the same boundary identity. Allowed bridges obey the same rule. An odd observed bit forces positive original integer multiplicity; hence O_k is contained in the support of the original n_1+n_2. Each queried edge is used once, and at most Delta distinct incident edges can have the same query origin. This proves OQ4, including origins before zero answers. If a=b, both initial nominal sources vanish and there is no query, even if the shifted actual source is nonempty. Repeated or overlapping targets do not change the induction.

Any auxiliary consistent CP core erasure leaves H_k, both actual parity records, the nominal source update and the next NS edge unchanged. It therefore cannot create a new unrooted query location. OQ4 holds for all such auxiliary choices, without CO's extra certified-gate condition. A procedure that deletes an attachment from the actual current experiment, clears a residual source, restarts at an unread vertex, or resamples either color is outside this statement. Permitted answers that cause a later likelihood, retention, spatial or clock exit remain counted at their prequery origins. Only the separating answer already excluded by T is absent.

For mu the two roots lie in the same original union component, since a distinct two-point source forces a path between them. Accordingly its full nominal lifetime tau satisfies the sharper bound sum_(k<tau) f(z_k)<=Delta sum_(z in K_a)f(z); the repeated-root case has zero left side.

## 3. Switching with the actual conditional target denominator

The old one-hit switching identity, needed here with arbitrary feasible even A and an arbitrary physical root a, is
\[
 g(A)P_G^{A,0}(a\leftrightarrow z)
   =G_{az}\,g(A\triangle a\triangle z). \tag{OQ5}
\]
Here a need not belong to A. To reconstruct the normalization, fix a total integer current N of boundary A and distinguish all parallel copies of its edges. Under factorial weights, the number of two-color allocations with prescribed first boundary is the size of a parity fiber. All nonempty fibers on this fixed multigraph have equal cardinality. The fiber with boundaries (A,empty) is nonempty, and the fiber with boundaries (A triangle a triangle z,a triangle z) is nonempty precisely when a and z are connected in the total multigraph. The second color of the latter fiber already forces that connection. Summing the equal counts with their original total weights and dividing by the same squared vacuum current partition function proves OQ5. For a=z it is the identity g(A)=g(A). This is ordinary current switching, not a new switching principle or switching of an arbitrary event.

Apply OQ5 with A=a triangle b triangle x triangle y and sum the true conditional generating marks. Positivity permits every displayed rearrangement. For the a-root,
\[
\begin{aligned}
 D_{xy}\,E_Q\left[\sum_{z\in K_a}w_z\mid x,y\right]
 &=\sum_{a,b,z}w_aw_bw_zG_{az}\,g(b\triangle z\triangle x\triangle y)\\
 &=\sum_z w_zF_z\sum_b w_b g(b\triangle z\triangle x\triangle y)
 \le F_* D_{xy}.
\end{aligned}\tag{OQ6}
\]
The final equality after replacing F_z by F_* is precisely the definition of D_xy with generating labels (z,b). The same proof holds for the b-root. The actual normalizer is retained throughout, rather than replaced by V G_xy or bounded below by a source-free quantity. Together with OQ4 this proves
\[
\boxed{\quad E_Q\left[\sum_{k<T}w(z_k)\mid x,y\right]\le2\Delta F_* .\quad}\tag{OQ7}
\]
In particular, for every nonnegative function B of the initial target pair,
\[
 E_Q\sum_{k<T}w(z_k)B_{xy}\le2\Delta F_* E_{q^{\rm tar}}B. \tag{OQ8}
\]
A predictable restriction of this sum is also bounded by its full nonnegative sum. B itself must not be replaced by a future-success weight or by a conditional resampling of the targets. The assertion is conditional on targets, not on all four marks or an arbitrary reached history.

For comparison, ordinary root switching gives
\[
 E_\mu\sum_{k<\tau}f(z_k)\le\frac\Delta V\sum_z f(z)F_z^2,
 \qquad E_\mu\sum_{k<\tau}w(z_k)\le\Delta F_* . \tag{OQ9}
\]
There is also a simple unconditional Q estimate for arbitrary f. Switching and summing all four source labels gives Q(z in K_a)=F_z E(X^3 sigma_z)/(cV^2), and likewise for b. The old first-root pairing inequality, as in FRA3 at k=2, gives E(X^3 sigma_z)<=3VF_z. Hence
\[
 E_Q\sum_{k<T}f(z_k)
 \le\frac{2\Delta}{cV^2}\sum_z f(z)F_zE(X^3\sigma_z)
 \le\frac{6\Delta}{cV}\sum_z f(z)F_z^2. \tag{OQ10}
\]
For f=w this gives 6 Delta F_*/c, which is weaker than or equal to OQ7 after target averaging. It also lacks OQ8's target-dependent factor. The old ordinary sourced-plus-vacuum one-hit mechanism in OE/LCN and FRA's first-root inequality retain their attribution; the new use is the proper-Q conditional normalization in OQ6 and its original NS clock consequence.

## 4. Actual core KL without the exponential discount

Now let G be a finite rectangular free cubic box with homogeneous coupling J>0, or the full actual critical cubic graph under the passage below. Use any consistent CP target-retaining core, initially B_0=G. Let C_k=C_k^B be its compensator, accumulated only over preceding internal nonbridge queries, and let D_k be the actual conditional first-bit KL divergence D(Ber(q_k)||Ber(p_k)). The second conditional answer kernel is common. Exterior queries and allowed bridges have zero target KL. Define
\[
 t=\tanh J,\quad \kappa_*=\log\frac{1+t}{1+t\tanh(5J)},\quad
 a_t=\log\frac{1+t^{-2}}{1+t^4},\quad
 h_t=a_t\max(1,\kappa_*^{-1}),\quad
 B_{xy}=\log\frac1{G_{xy}}+h_t. \tag{OQ11}
\]
FF11–12, based on DG's restored graph and CK's actual target secant, give at every internal nonbridge
\[
 \frac{D_k}{1+C_k}\le2B_{xy}|q_k-p_k|\le2B_{xy}. \tag{OQ12}
\]
This adopted bound includes the prospective current-edge fault. Its domain is CP's consistent cores initially G; it does not require CO-certified erasures, a covariance guard, a likelihood cap or a bound on projected-source cardinality. It must not be applied on an arbitrary holed starting graph with the same cubic fault constant.

Combine OQ8 and OQ12. For any legitimate common stopping or predictable mask, the whole permitted lifetime already gives
\[
\boxed{\quad
 E_Q\sum_{k<T,\,\mathrm{internal\ nb}}w(z_k)\frac{D_k}{1+C_k}
 \le4\Delta F_*\,E_{q^{\rm tar}}B .\quad}\tag{OQ13}
\]
There is no e^(-2C/3) on the left, no killed-reference potential, and no delta on the right. This is a mean information bound in the original proper Q probability. It is not the undiscounted KL of the whole record and does not pay removal of w or 1/(1+C).

On a sector with a genuine prequery likelihood bound Z_k=dQ/dP<M one can retain the ordinary target entropy instead. Change measure on each predictable cost, drop its nonnegative restrictions, and use OQ9 under P=mu times pi. This gives
\[
\boxed{\quad
 E_Q\sum_{k<T}1_{\{Z_k<M\}}1_{\mathrm{internal\ nb}}
      w(z_k)\frac{D_k}{1+C_k}
 \le2M\Delta F_* J_\pi,\qquad
 J_\pi=E_\pi B\le h_t+\log\alpha,\quad\alpha=W^2/V .\quad}\tag{OQ14}
\]
The initial pi inverse-correlation identity and Jensen bound are FF14–15. The index-dependent sum is bounded first by the full mu clock, so any target-dependent auxiliary core or stop remains harmless. An answer taking Z out of its band is counted because Z_k is the value before that answer. No after-answer cap is inserted. When both OQ13 and OQ14 apply one may take their minimum.

## 5. The proper Q target cost for the original Gaussian

The Q target prior is not pi. Define rho_x=w_xF_x/V, which sums to one. The ordinary four-spin pairing upper bound gives D_xy<=VG_xy+2F_xF_y, including every repeated label. Therefore
\[
 q^{\rm tar}_{xy}\le\frac1c\bigl(\pi_{xy}+2\rho_x\rho_y\bigr),\qquad
 E_{q^{\rm tar}}B
 \le h_t+\frac1c\left[\log\alpha+2E_{\rho\otimes\rho}\log\frac1{G_{xy}}\right]. \tag{OQ15}
\]
The separate h_t on the right uses q^tar(1)=1, not the larger total mass 3/c of the upper measure. On the full homogeneous cubic graph a coordinate path and GKS give G_xy>=t^(|x-y|_1). With b_t=log(1/t),
\[
 E_{q^{\rm tar}}B\le h_t+\frac1c\left[\log\alpha+4b_t E_\rho|x|_1\right]. \tag{OQ16}
\]
This is an upper estimate in the actual Q target law. It does not transport FF's pi Jensen identity to that different law.

Take the unchanged full source w_R(z)=exp(-|z|_2^2/(2R^2)) for every real R>=1 in the actual free critical cubic state. WS4–5 supply F_z<=lambda_R=F_0 and V_R>=lambda_R W_{R/sqrt2}. Hence rho_z<=w_R(z)/W_{R/sqrt2}, and the elementary lattice Gaussian sums give E_rho|z|_1<=C_1 R. For example the one-dimensional sum sum_n |n|exp(-n^2/(2R^2)) is at most a numerical multiple of R^2 by integral comparison on intervals of length one; multiplying by two ordinary Gaussian sums bounds the three-dimensional first absolute moment by C R^4. The denominator is bounded below by c R^3 for R>=1. FF21 gives alpha_R<=C_0R^3. Consequently OQ7, OQ13 and OQ14 yield the all-real bounds
\[
\boxed{\begin{aligned}
 E_{Q_R}\left[\sum_{k<T}w_R(z_k)\mid x,y\right]&\le2\Delta\lambda_R,\\
 E_{Q_R}\sum_{k<T,\,\mathrm{internal\ nb}}w_R(z_k)\frac{D_k}{1+C_k}
   &\le C_J\lambda_R(1+R),\\
 E_{Q_R}\sum_{k<T}1_{\{Z_k<M\}}1_{\mathrm{internal\ nb}}
 w_R(z_k)\frac{D_k}{1+C_k}
   &\le2M\Delta\lambda_R[h_t+\log(C_0R^3)].
\end{aligned}}\tag{OQ17}
\]
Here Delta=6, constants depend only on the fixed coupling and dimension, and no H or SQ hypothesis is used. None of the three coefficients is asserted to vanish with delta_R. The deterministic bound Delta W_R for the unweighted-by-information Gaussian clock was already available; the new actual mean improves that clock scale to lambda_R, conditional on targets.

## 6. What is and is not paid at high core compensation

Let A_k^w=sum_(i<k and i<T)w_R(z_i) be the actual all-query Gaussian clock. Ordinary Markov's inequality under the probability Q, conditionally on targets, gives
\[
 Q\{\sup_{k\le T}A_k^w\ge L\mid x,y\}\le\min(1,2\Delta\lambda_R/L),\qquad L>0. \tag{OQ18}
\]
This is an original-law probability estimate, unlike a subprobability tail in the killed reference. It controls weighted spend, not the internal query count. A precise confined consequence is as follows. Put kappa_max=log(1+t). If a prefix has C_k>=A and every preceding internal nonbridge origin lies in the Euclidean ball of radius L R, then A_k^w>=exp(-L^2/2) A/kappa_max. Therefore the probability that any such prefix exists is at most
\[
 \min\{1,2\Delta\kappa_{\max}e^{L^2/2}\lambda_R/A\}\quad(A>0), \tag{OQ19}
\]
also conditionally on each initial target pair. This includes only the stated confined history event. It does not discard an exit answer or assert that the actual exploration stays in that ball. The bound needs A large compared with lambda_R to be small; it supplies no useful general estimate at A of order log(1/delta_R).

There is also a direct way to state the still missing moment. On a finite graph put U=|K_a|+|K_b| and M_w=sum_(K_a)w+sum_(K_b)w. OQ4 and C_k<=kappa_max times the number of preceding internal queries imply C_k<=kappa_max Delta U. For every 0<=gamma<=1,
\[
 E_Q\sum_{k<T,\,\mathrm{internal\ nb}}\frac{w(z_k)D_k}{(1+C_k)^\gamma}
 \le2\Delta E_Q\left[B_{xy}M_w(1+\kappa_{\max}\Delta U)^{1-\gamma}\right]. \tag{OQ20}
\]
At gamma=1 the right side means 2 Delta E_Q[B M_w] and is paid by OQ6–8, even if U is infinite. For gamma<1 it asks for a new source-weighted original-Q root-size moment; the conditional first moment does not bound that product. Likewise the portion of the left side at gamma=1 with prequery C_k>=A is at most 2 Delta E_Q[B M_w 1_{U>=A/(kappa_max Delta)}]. These remain valid extended nonnegative upper bounds on the full lattice, with infinity allowed on the right. They are sufficient-moment reductions, not necessary-and-sufficient criteria or claims that U is uniformly integrable in R.

At every fixed real R the OQ13 time-labelled cost measure has finite total mass. Each counted prefix has finite C_k. Dominated convergence on that measure therefore proves that its cost on C_k>=A tends to zero as A tends to infinity. This qualitative fixed-R fact needs neither a uniform lifetime nor a whole-component finiteness assertion, and would also follow from a weaker finite bound. It gives no rate uniform in the source scale and no licensed interchange of A with R or delta_R. The sufficient but unpaid moment in OQ20 and the spatial escape omitted from OQ19 are not eliminated by replacing the original Q with DH/CO reference mass.

The old FF19 defect-sensitive bound still applies on its own certified, prequery-capped sector with the factor e^(-2C/3). OQ13–17 trade that exponential discount for the loss of the small-defect gain. They do not imply a stronger defect-sensitive estimate by simply deleting the exponential in FF. Source-square payment and a small total defect may concentrate on a high-C or small-w sector; no lower capture statement preventing that is proved here.

## 7. Genuine limits, source scope and provenance

OQ4–10 are finite graph statements with the exact current normalization. To pass their upper bounds to the actual critical law, fix finite source support, physical marks and a bounded query horizon. Ambient-compatible NS decisions are determined by finitely many parity bits near these roots; any possible origin after n steps has a positive queried-edge certificate of length at most n. For an upper bound one may run the rooted rule until nominal completion or until a nominally active vertex has no unqueried incident edge; on the intended common prefix k<T this emergency stop never occurs by feasibility. This auxiliary truncation permits a bounded local cylinder majorant without passing a discontinuous target-separation decision through an unproved convergence. Original fixed-source integer-current local convergence passes each such bounded-prefix cost. The finite-graph switching majorant is uniform in the surrounding free box. In the Gaussian application its F_* is at most the full-lattice lambda_R by GKS and WS4. Fatou and then nonnegative horizon convergence yield the original-clock upper estimates.

For the root-mass upper bounds used in OQ20, first restrict the observer to finitely many vertices and each root-to-vertex connection to a path within a fixed ball. These are local increasing witnesses, bounded by the complete finite-box root masses in OQ6. Pass the original fixed-source local current law, then increase the path ball and observer support by nonnegative convergence. This proves the required infinite-law upper mass bound without asserting convergence of whole nonlocal connection events. Equivalently, the already adopted NS fixed-source marked-component passage can be retained; no new all-scale no-escape estimate is asserted. The finite switching equalities need not be promoted to unspecified infinite partition identities. Only the proved upper bounds are required after passage. All original infinite kernels and their feasible finite-prefix likelihoods are those of DH/CP/NS.

Next remove a finite source cutoff at each fixed real R under those same infinite kernels. Fix targets first and take the cutoff large enough to contain them. The Q target-conditioned denominator is D_xy of OQ3: its finite source sums increase to the full one, and the conditional generating mixture converges in total variation, with overlap D_xy^(cutoff)/D_xy. The full four-mark Q mixture has overlap E(X_cutoff^4)/E(X^4). Both follow from nonnegative even correlations and summability, including repeated marks. Bounded horizons pass first; nonnegative convergence gives full clocks. The conditional upper constant stays 2 Delta lambda_R. Under mu the corresponding overlap is V_cutoff/V. Source tails are not applied to a newly selected deleted-domain prior.

For KL, use OQ12 directly on each actual CP restored finite-fault prefix as established by FF/DG. It is unnecessary to pass an arbitrarily chosen random core through weak convergence. The core rule is chosen measurably on the actual prefix law, leaves the algorithm unchanged, and supplies the pointwise bound there. Nonnegative time sums and OQ8 then prove OQ13; the actual prefix density proves OQ14. Finally sum the full original Gaussian targets using OQ15–16. Only after all these fixed-R steps may one restrict R to an already specified H/SQ family. No new family, exponent, limiting field or conformal covariance is selected.

The source ledger distinguishes the freshly read NS main and complete review, CP main, WS main, FRA main, OE main, own108 main/review and late P39 main/review/report from retained complete readings and selected historical checks. NS7–8 already supply the rooted-origin mechanism. Ordinary one-hit current switching and OE's sourced-plus-vacuum occupation are prior results. FRA3 supplies the first-root pairing inequality; OQ10 is only a comparison. DH/CP supply the proper laws, common stop, feasible source projection and core compensation. FF/DG/CK supply OQ12 and FF supplies J_pi. No new vote on those ancestors is claimed.

KR and CO control a different killed-reference occupation, with their explicit K' or L' factors and reference initial mass alpha. Neither was used to identify actual Q with that reference. CO's certified-erasure restriction is needed for its own FK reference coupling; the present integer-current containment holds before any auxiliary erasure and consequently has a broader policy domain for this different, defect-insensitive bound. Own108's complete canonical DPS main and review were read at the fixed current snapshot. They establish actual TIP dual-post-source localization and lower obligations under TIP's own priority and guards, not this NS target-conditional clock; none of their pair-source invariants is imported. Peer334 batch29's root intake memo was read, but its DRC/HSA full proofs were not freshly read or adopted as premises. Their auxiliary hit-subsource law is not identified with q^tar or the ordinary loss submeasure.

After the complete OQ draft and before its freeze, root reported newly published peer331 P39. Its final FW main (366 LF), complete review (183 LF) and report (232 LF) were then freshly read at fixed head 20e432588bdfcd03337df8811f3a6988c774e23c. FW24 pays every fixed original NS query horizon for the online common-prefix first-disagreement finite measure, on the same H/IP-H deficit-collapse family. FW27 supplies a deterministic growing horizon only qualitatively, without a rate. FW22 also explicitly records the fixed-window locality of the original queries, an old algorithmic fact not claimed new here. Those results are retained as the current frontier. They neither identify that disagreement measure with Q nor bound its late tail via the weighted clock in OQ7. P39's actual review preserves the posted Panis-v2 theorem qualification and its checked finite-box constant correction; no primary re-audit or use of that mixing theorem is part of this manuscript. OQ's entire derivation preceded this notice and uses none of P39's new mixing or transport estimates.

Root assigned the research direction, supplied source navigation, received formulas and requested explicit checks of NS source geometry, core erasure and limits. Root supplied no step of OQ4–20. The derivations here are this author's work. The designated independent reviewer has earlier CP/HC authorship and KR-review experience; these upstream roles must be disclosed but are not authorship of this manuscript or new votes on those inputs. The author previously wrote KR and FF and reviewed CO; those roles provide no independent review of this new manuscript.

No mathematical program, graph enumeration, simulation, symbolic experiment or numerical replay was performed. Only separately logged immutable-source retrieval, static reading, copying and identity checks were used, with no received helper executed. This is an intermediate actual-law payment with an explicit remaining gap, not a proof of a positive critical non-Gaussian amplitude or of the original conformal scaling-limit problem.
