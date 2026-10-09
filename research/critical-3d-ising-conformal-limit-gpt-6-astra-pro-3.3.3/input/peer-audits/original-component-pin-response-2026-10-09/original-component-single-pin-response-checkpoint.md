# Original-component representation of the single-positive-pin response

Ising 3.3.3. Author: native_query_intake. Prepared 2026-10-09 UTC after complete P41 and peer334 B32 intake. This is a bounded author checkpoint, not an independent review, not a paid positive-amplitude theorem, and not a proposal to create a new publication batch merely for an equivalent criterion. Root supplied task and source navigation but no equation or proof step in this checkpoint. All earlier frozen objects remain unchanged.

The useful interface is a nonnegative bounded estimator of a genuine positive-pin third response using the original pair-plus-vacuum current law. It requires the complete marked component. The existing source-cluster deletion and single-visit identities are credited inputs; their contraction, the comparison with original NS completion, and the explicit unpaid event condition are written out here. No claim of historical novelty is made for the cluster-deletion identity, GHS, or source-star bound.

## 1. Fixed graph, genuine pin, and unchanged original currents

Let G be a finite free zero-field pair-ferromagnet with finite nonnegative couplings and nonzero deterministic w>=0. Put
\[
 M=\sum_z w_z\sigma_z,\quad W=\sum_z w_z,\quad
 V=\langle M^2\rangle>0,\quad F_z=\langle\sigma_zM\rangle,\quad
 \delta=\frac{3V^2-\langle M^4\rangle}{2V^2}.
 \tag{PC1}
\]
The root prior is \(\pi_z=w_zF_z/V\); only w_z>0 is used, hence F_z>=w_z>0. Sources and observable labels have different conventions: sources cancel by symmetric difference, while all repeated marked labels remain in sums and component events. Disconnected graphs and zero-correlation pair terms are allowed; a zero-mass pair is not conditioned upon.

The actual original law \(\mu_w\) samples ordered generating marks (c,d) with probability \(w_cw_dG(c,d)/V\), then independent full integer currents with sources \(c\triangle d,\varnothing\), with factorial weights at the original couplings. Let C be the entire positive-union component of the marked c. It contains d, also when c=d. In the diagonal case it is the marked vacuum-plus-vacuum component and need not be a singleton. No FK coins, changed-source normalization, or conditioned rare-history law is added.

For z outside C, define
\[
 F_z^{\setminus C}=\sum_{u\notin C}w_uG_{G\setminus C}(z,u),\qquad
 \mathcal R_z(C)=\mathbf1_{\{z\notin C\}}
       \left(1-\frac{F_z^{\setminus C}}{F_z}\right).
 \tag{PC2}
\]
Set the product to zero when z is in C without evaluating a deleted-site correlation. G\C is the free induced spin graph; it is not the original spin law conditioned on C. GKS and nonnegative source weights give \(0\le\mathcal R_z(C)\le1\).

The genuine pin is the original spin law conditioned on \(\sigma_z=+1\). Spin flip gives probability 1/2 and density \(1+\sigma_z\). Define \(D_z=3VF_z-\langle\sigma_zM^3\rangle\). Its actual centered third cumulant satisfies the old PI identity
\[
 -\kappa_{3,z}^{+}(M)=D_z-2F_z^3.
 \tag{PC3}
\]
Thus this is an odd physical-spin response, not an even source quotient interpreted as a measurement.

## 2. Exact nonnegative contraction of cluster deletion

The interface is
\[
 \boxed{\quad
 \frac{-\kappa_{3,z}^{+}(M)}{VF_z}
       =2E_{\mu_w}\mathcal R_z(C).\quad}
 \tag{PC4}
\]
It in particular gives a bounded nonnegative quantity in [0,2], agreeing with the old PI/PN observable Y_z after their optional positive part is removed. Its right side uses the same original generating law for every fixed z.

Here is the derivation, including its inherited ingredients. Write \(Q(z,u,c,d)=-\kappa_4(\sigma_z,\sigma_u,\sigma_c,\sigma_d)\). At positive pair normalizers, switching and complete-cluster factorization give
\[
 \frac{Q(z,u,c,d)}{2G(z,u)G(c,d)}
 =1-E^{cd,\varnothing}\left[
       \mathbf1_{\{z,u\notin C\}}
       \frac{G_{G\setminus C}(z,u)}{G(z,u)}\right],
 \quad
 P^{cd,\varnothing}(z\in C)=\frac{G(c,z)G(z,d)}{G(c,d)}.
 \tag{PC5}
\]
These are the existing Aizenman--Duminil-Copin finite switching/deletion identities used in old peer331 collision and peer334 scale-transfer. The first equality can be checked on each fixed complete cluster record: both currents vanish across its boundary, the exterior first source is empty, and replacing the exterior second vacuum partition by its zu partition multiplies the mass by the displayed deleted-graph correlation. The original source normalizers remain in the denominator. The second equality is allocation switching between sources cz and zd at a fixed total integer current. Neither argument replaces a full integer-current law by an unnormalized parity count.

Multiplying before subtraction, PC5 yields
\[
 Q(z,u,c,d)-2G(z,u)G(c,z)G(z,d)
 =2G(c,d)E^{cd,\varnothing}
 \left[\mathbf1_{\{z\notin C\}}
  \{G(z,u)-\mathbf1_{\{u\notin C\}}G_{G\setminus C}(z,u)\}\right].
 \tag{PC6}
\]
Every term on the right is nonnegative. The statement extends to zero normalizers in unnormalized form, or by finite-coupling continuity. It keeps repetitions: if z=u, both sides vanish; if z=c or z=d, both sides vanish; canceled cd sources still retain their marked cluster. Other repetitions obey the same fixed-cluster factorization, with deleted endpoint terms defined as zero.

Contract PC6 in (u,c,d) against \(w_uw_cw_d\). The first left term becomes D_z; the second is 2F_z^3. The c,d sum on the right is precisely V times the original probability \(\mu_w\), and the u sum is \(F_z-F_z^{\setminus C}\) on z outside C. Dividing by VF_z proves PC4. This cancellation introduces no factor 1/c, no product-pair target density, and no inverse source normalizer beyond the deterministic F_z already present in the pin response.

## 3. Root average, existing deletion budget, and interpretation

Take z independently of \(\mu_w\) with its original deterministic prior \(\pi\), and put
\[
 S_w=\frac{\sum_z w_zF_z^3}{V^2}.
\]
The original single-visit formula in PC5 gives
\[
 E_{\mu_w\otimes\pi}\mathbf1_{\{z\in C\}}=S_w,\qquad
 E_{\mu_w}\left(1-\frac{V_{G\setminus C}(w1_{C^c})}{V}\right)=\delta.
 \tag{PC7}
\]
The second formula is the already published whole-component deletion identity, not a new theorem of this checkpoint. It follows by summing the first equality in PC5 in both source pairs; the target pair correlation cancels before the sum. Consequently
\[
 E_{\mu_w\otimes\pi}\mathcal R_z(C)=\delta-S_w,\qquad
 E_\pi Y_z=2(\delta-S_w),\qquad Y_z=2E_{\mu_w}\mathcal R_z(C).
 \tag{PC8}
\]
In particular \(2\mathcal R_z(C)\) is a bounded nonnegative estimator of the true pin response when the whole original current component is retained. This identifies a usable original-law quantity, but the mean is the existing fourth deficit minus its source-star contribution. It does not supply a positive mean.

This also matches the original four-mark probability P: if the original target pair (x,y) is sampled independently with \(w_xw_yG(x,y)/V\), the x marginal is exactly \(\pi\). Taking z=x in PC2 therefore changes no four-mark prior; y can simply be retained unused. This says nothing about a posterior density after further conditioning on a query history or on a mismatch.

PN instead appends a first-current FK coin kernel and obtains \(dQ_z/d\phi=T_z/F_z\), with actual plus-pin reverse weight \(F_z/T_z\). Its signed FK estimator has an adverse susceptibility term. PC4 is a different estimator on the existing two-current complete component. It does not cancel PN's inverse weight on its retained root/FK record or equate the two conditional kernels. In particular the original integer component C is not PN's augmented first-current component.

## 4. Exact comparison with original NS completion

Run the unchanged original synchronous nominal NS exploration on the same sampled currents. Let \(\tau\) be its normal completion time, \(F_\tau\) its queried edge set, and \(H_\tau=G\setminus F_\tau\). There is no target-based censoring in this definition. Every query origin belongs to the original complete C: initially both generating marks are in C, and any newly created charge is reached through an actually odd current edge from an earlier charged vertex. A zero parity creates no charge. Induction proves
\[
 F_\tau\subset\{e:e\cap C\ne\varnothing\},\qquad
 H_\tau[C^c]=G\setminus C.
 \tag{PC9}
\]
This includes c=d, when NS stops at time zero although C may be nontrivial. Even positive queried counts are not discarded; they cause no difficulty because the origin is in C.

Write \(F_z^\tau=\sum_u w_uG_{H_\tau}(z,u)\), retaining all original source weights. For z outside C, domain monotonicity gives
\[
 0\le F_z^{\setminus C}\le F_z^\tau\le F_z,\qquad
 \mathcal R_z(C)
 =\mathbf1_{\{z\notin C\}}\frac{F_z-F_z^\tau}{F_z}
 +\mathbf1_{\{z\notin C\}}\frac{F_z^\tau-F_z^{\setminus C}}{F_z}.
 \tag{PC10}
\]
The second term is the response still lost if the entire original root component is deleted after the NS edge deletion. It is not a response evaluated after continuing a changed-source or auxiliary query law.

Let A_w and B_w be the respective expectations of these two nonnegative terms under \(\mu_w\otimes\pi\), let \(l=E_{\mu_w}(1-V_{H_\tau}(w)/V)\), and put
\[
 C_w=E_{\mu_w}\frac{\sum_{z\in C}w_z(F_z-F_z^\tau)}{V}.
\]
Then direct source summation gives
\[
 0\le C_w\le S_w,\qquad l=A_w+C_w,\qquad
 B_w=\delta-l-S_w+C_w.
 \tag{PC11}
\]
In particular
\[
 \max(0,\delta-l-S_w)\le B_w\le\delta-l,\qquad
 E_{\mu_w}\frac{V_{H_\tau}(w)-V_{G\setminus C}(w1_{C^c})}{V}=\delta-l.
 \tag{PC12}
\]
All subtractions here are finite bounded expectations. They do not use or subtract two extended entropies. The rightmost quantity is nonnegative samplewise before averaging, by PC9 and GKS. Its difference from B_w is
\(E_\mu\sum_{z\in C}w_zF_z^\tau/V=S_w-C_w\), at most S_w.

No ordinary query-loss budget bounds B_w below. The known \(l\le\delta\) is consistent with every formula above and cannot be reversed. Nor can PC10 be used to replace complete C by the already stopped NS revealed set. C requires further information from the same originally sampled currents.

## 5. Fixed critical laws, full Gaussian profiles, and all-real error size

For the prescribed critical cubic free state, use the existing complete marked pair-plus-vacuum component construction recalled in CT, including finite-component almost sure finiteness and total variation on complete finite component records. This is not total variation of the two entire infinite currents. KS supplies the original NS finite lifetime and finite-prefix/completed-record interpretation. These are inherited reviewed law constructions; this checkpoint does not add an independent review of them or of their ADS ancestry.

First fix a finite source support and a fixed root z of positive source weight. Complete component records converge in TV under free-box exhaustion. For each fixed finite C, the induced-domain spin correlations converge by the bounded finite-hole spin tilt; z inside C has zero PC2 score. With a finite source, PC2 lies in [0,1], so its expectation passes by the component-record TV and pointwise finite-hole convergence. Its left side passes through bounded local spin moments. This establishes PC4 in the actual critical law, with all repetitions intact.

Next fix an arbitrary nonzero \(w\in\ell^1_+\), in particular the entire Gaussian at one real R, and increase finite truncations. The actual marked-current law at \(w1_A\) is the original law conditioned on both generating marks lying in A; its TV distance is \(1-V_A/V\to0\). The same is true when C is appended and the original ordered marks remain retained; projection to C alone guarantees only TV contraction. Source potentials differ by at most \(W-W_A\) on every deleted graph. For a fixed root included in A, the denominator tends to F_z>=w_z; for root averages, the root priors converge in TV and the PC2 scores remain bounded by one. This passes PC4, PC7, and PC8 with no inverse root moment.

PC9 is a deterministic statement on the actual original sample and PC10 is actual finite-hole GKS at its a.s. finite \(\tau,C\). Thus PC11--12 follow directly by nonnegative source summation; no unbounded-time finite-volume compensation is inserted. Limits are fixed source and root, outer free boxes, restoration of the fixed summable source, and only then possible changes in R.

The existing all-real Gaussian bounds in CT give
\[
 F_*=\sup_zF_z\le\lambda_R,\quad
 V_R\ge cR^3\lambda_R,\quad \lambda_R\le CR^2.
\]
The last follows from the sliding infrared susceptibility bound and Gaussian annular summation. Therefore
\[
 0\le S_{w_R}\le\frac{F_*^2}{V_R}\le\frac{C}{R},\qquad
 2\delta_R-\frac{C}{R}\le E_{\pi_R}Y_{R,z}\le2\delta_R.
 \tag{PC13}
\]
This is the full-Gaussian counterpart of the old finite-patch pin error. Its ingredients and its vanishing error are already available; it does not produce a nonzero deficit on any scale.

## 6. The exact remaining original-law condition

For any event E on the unchanged original four-mark experiment, with complete original currents retained when needed, PC8 implies
\[
 E_P[\mathbf1_E\mathcal R_x(C)]\le\delta-S_w\le\delta.
 \tag{PC14}
\]
If one could prove on specified scales that \(P(E)\ge p>0\) and
\(E_P[\mathcal R_x(C)\mid E]\ge a>0\), then PC14 would give \(\delta\ge pa\). This is a conditional criterion, not a proved lower estimate. In particular PCC's controlled strong-kernel-response hit supplies neither the second condition nor a pointwise comparison with PC2. A parity-kernel mismatch, an even-source likelihood, a large original component, or positive Newtonian capacity is not identified with the genuine pin response.

The old capacity note already explains why occupation energy and covariance-operator stability do not establish an absorbing/Dirichlet deletion effect. P41 FT's auxiliary first-arrival restoration error and RI's upward matching variation are also different unpaid quantities. B32 RM pays specific routed first-colour affinity classes, while B32 PN supplies its precise root/FK law; neither is silently promoted to PC14's positive conditional lower bound.

This checkpoint records the successful law identification and the remaining response condition. It contains no proof of a positive original odd/bulk mean, no new uniform query occupation bound, no same-H to arbitrary-scale transfer, and no counterexample to the full critical cubic model. It is an author derivation that would require a separate complete nonauthor audit before being used as a new adopted proof. No new batch is recommended solely for the algebraic equivalence PC8.

## 7. Source and execution boundary

Exact fixed-commit paths, blob identities, complete/selected/reused reading ranges, and roles are in the companion source-and-scope object. P41 FT/RI, their complete review and report were newly read in full; B32 RM/PN, both complete reviews, its PG scope record and report were newly read in full. The old collision and capacity papers, scale-transfer main/review, and two pin cards were also newly read in full. Defect's colored source-cluster drift was read only at LF1--160 and is not used as a premise. The primary ADC reading was restricted to the displayed finite switching, Appendix A.1 proof, and A.10 passages; no four-dimensional theorem is used.

CT and its full review were personally read earlier for PCC; CT LF1--100 and all KS146 LF were reread here, not relabeled as new full ancestor audits. The exploratory inverse-covariance search furnished no usable arbitrary-graph sign theorem and supplies no premise.

No mathematical program, symbolic calculation, simulation, enumeration, received helper, shell, or filesystem operation was run. The only executable helper was the author's previously self-written and calibrated UTF-8/LF/hash identity function. No repository path, tree, branch/ref, Forum, other unit, or earlier frozen object is changed. Only new orphan checkpoint objects are authorized.
