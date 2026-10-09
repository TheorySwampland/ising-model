# Independent review of magnetic-window: PASS

Unit: Ising 3.3.9. Batch 11. Reviewer: cycle_scale. The author is patch_response. This is the designated nonauthor mathematical review requested by root.

## 1. Frozen objects and decision

The complete main manuscript and complete handoff were read. Their local UTF-8 identities were independently checked before the review:

| Object | Size | SHA256 | Git blob |
| --- | --- | --- | --- |
| [work/magnetic-window.md](../work/magnetic-window.md) | 21,184 B; 404 LF | d12469fbcacb2ee06791d25ab853e24eee982b415fa15d949b07e6a2ff45d9f2 | e5f3a966d5af1991c197106e07fd68a62fdf6951 |
| [msg/magnetic-window.md](magnetic-window.md) | 11,762 B; 86 LF | 7462ccd17f37eff1d3b90a2f12354f7158e51b748a7436ac1b14e845490fba5c | 5cb73881b95eadce29e4e6638b790b2ffab41866 |

**Decision: PASS, with no revision request.** Equations MW1--MW36 and the relevant limiting and source-normalization steps were independently reconstructed. The decision covers the explicitly defined clipping comparison class and its claimed original-source consequences. It does not certify an original non-Gaussian amplitude or an unproved positive-field coupling order.

No author file was changed. No new Ising enumeration, floating experiment, old checker execution, or enlarged numerical search was needed. The review does not depend on this reviewer's concurrent multi-port-budget manuscript.

## 2. Actual fields and covariance order: MW1--MW8

The three fields in the finite argument remain distinct:

- The response \(M_F(h)\) uses the actual inhomogeneous field \(h w_y\).
- For an observation point \(x\), the starting comparison field is the constant \(q_x=h s_x\) on every vertex of the same finite graph \(F\).
- The field reached from that constant background is \(q_x+h(w_y-s_x)_+=h\max(w_y,s_x)\), which is coordinatewise at least \(hw_y\).

Fix \(x\). FKG first raises the source field to this last vector. Parametrize the subsequent comparison from its uniform starting field by
\[
\mathbf b_\lambda=q_x\mathbf1+\lambda h(w-s_x)_+,\qquad 0\le\lambda\le1.
\]
Its exact derivative at \(x\) is
\[
\frac{d}{d\lambda}E_{F,\mathbf b_\lambda}\sigma_x
=h\sum_y(w_y-s_x)_+
\operatorname{Cov}_{F,\mathbf b_\lambda}(\sigma_x,\sigma_y).
\]
All fields on this path are nonnegative. The finite GHS inequality decreases each covariance when any coordinate field is increased, so the integral is bounded by the row at the same graph's uniform field \(q_x\). The starting mean is at most the assumed envelope \(m(q_x)\). Multiplication by \(w_x\ge0\) and summation gives the actual upper bound \(M_F(h)\le U_F^+(h;s)\) for every threshold vector.

This argument uses the finite connected covariance. It uses field order on one graph; it does not infer any order of connected covariances by adding vertices or strengthening couplings at positive field. Uniform positive-field means, rather than connected covariances, are the observables for which the actual-lattice homogeneous envelope is supplied by GKS.

At nonnegative uniform fields, \(0\le\Gamma_{q_2}^F\le\Gamma_{q_1}^F\le G^F\) for \(q_2\ge q_1\). Therefore \(U_F^+\le U_F^0\). The thresholds \(s_x=0\) and \(s_x=A\) give \(hv\) and \(Wm(Ah)\), respectively. At zero threshold the intercept vanishes because \(m(0)=0\), and the residual is precisely the full zero-field source variance.

For the cost of the positive-field improvement, the exact difference at a fixed threshold is
\[
\Delta(s)=h\sum_{x,y}w_x(w_y-s_x)_+
\left[G^F_{xy}-\Gamma^F_{hs_x}(x,y)\right].
\]
Both factors in brackets and in the excess weight have the required sign. Since \(s_x\le A\),
\[
0\le\Delta(s)\le
h\sum_{x,y}w_xw_y
\left[G^F_{xy}-\Gamma^F_{Ah}(x,y)\right]
=h\{v-v_F(Ah)\}.
\]
If two functions differ everywhere by a number in \([0,D]\), their infima do also. This proves MW7 without assuming that the two optimizing thresholds agree or that either infimum is attained. The finite positive-field loss is thus paid before any limiting passage.

The paragraph enlarging the zero-field clipping class is also correctly delimited. At fixed \(s_x\), a nonnegative background bounded above by \(hs_x\) cannot have a smaller positive excess than the constant background \(hs_x\). The intercept has already been replaced by the same \(m(hs_x)\), and the covariance by \(G^F\), so raising the background reduces the residual within exactly that class. Convex averages of its upper estimates cannot beat the separate sitewise infimum. This says nothing about a different nonlinear response estimate, mixed-sign background, boundary-condition method, or random threshold.

## 3. The finite optimization and its lower budget: MW9--MW15

At a fixed observation point, the excess-source contribution is affine in \(s\) between consecutive values of the positive source weights. The intercept \(m(hs)\) is concave on every such interval. Its sum therefore takes a minimum at an endpoint. Separate choices at distinct observation sites prove the finite-level formula MW9, including a cap \(A\) larger than the maximal source weight. The zero-weight observation sites contribute nothing.

The argument does not apply to \(U_F^+\): its covariance also changes with \(s\). The author keeps that restriction explicit. For a constant positive source weight \(A\), the only relevant endpoints are \(0,A\), which gives exactly MW10 with the outer factor \(A\).

For the lower budget, write
\[
Q=\sum_xw_xs_x,\qquad
R=\sum_{x,y}w_xG^F_{xy}\min(w_y,s_x),\qquad
b=\frac{m(Ah)}A.
\]
Then
\[
U_F^0(h;s)=hv+I-hR,\qquad
I=\sum_xw_xm(hs_x)\ge bQ,
\quad 0\le R\le v,\quad R\le T_FQ.
\]
The intercept inequality is concavity at the endpoints \(0,Ah\), not an assertion about an unknown joint field concavity. The row bound only sums over the positive source support, since zero source weights give zero inside the minimum.

For \(Q\le v/T_F\), these inequalities give
\[
U_F^0(h;s)\ge hv+(b-hT_F)Q
\ge\min\{hv,bv/T_F\}.
\]
For \(Q\ge v/T_F\), use \(v-R\ge0\) instead, to obtain
\(U_F^0(h;s)\ge I\ge bv/T_F\). The two regions exhaust every threshold vector and prove MW13. Since
\(v\le AWT_F\), the stated \(\kappa_F\) belongs to \((0,1]\). If \(m(Ah)/(Ah)\ge T_F\), the lower budget and the available zero-threshold upper value force \(\mathcal U_F^0(h)=hv\), proving MW14.

This exact equality belongs to the optimized upper estimate. It is not an equality for the actual magnetization \(M_F(h)\).

## 4. Own-variance zero normalization: MW11

The conversion to the old Lee--Yang implications was checked independently. Let \(u=h\sqrt v\), let \(Y=X/\sqrt v\), and set
\[
\widetilde m(u)=E_uY=M_F(h)/\sqrt v,\qquad E=U/(hv)\in(0,1).
\]
The inherited Jensen inequality for the own-variance law is
\(\widetilde m(u)/u\ge(1+\delta_Fu^2/3)^{-1}\). If \(M_F(h)\le U\), solving gives
\[
\delta_F\ge\frac{3(1-E)}{u^2E}
=\frac{3(vh-U)}{v h^2U}.
\]
The inherited first-zero comparison gives
\[
\rho_{1,F}^2\le\frac{u^2E}{1-E}
=\frac{v h^2U}{vh-U}.
\]
Thus the factors of \(v\), the raw field \(h\), and the own-variance first zero in MW11 agree. No unweighted zero count or Gaussian-factor assumption is inserted into this conversion.

## 5. Compact source, true patches, and the field window: MW16--MW23

The normalization is the full original infinite critical source variance \(V_N\). A patch uses its restricted source and its own \(v_{S,N}\); the field cap \(A_N\) and the unweighted support row \(T_N\) remain common original-source bounds.

At zero field \(G^S\le G\), hence the preceding finite proof has
\(R^S\le T_NQ\) uniformly in every actual finite free patch, regardless of whether it retains variance. Replacing \(T_F\) by this larger common row proves MW19. The retention hypothesis \(v_{S,N}\ge\eta V_N\) then multiplies the nonnegative minimum in MW19 in the correct direction and gives MW20.

The whole-source law with compact support can be obtained by first holding \(N\) and the finite source support fixed in increasing finite free graphs. Its tilted expectations are bounded cylinder tilts of the prescribed zero-field state. At a fixed nonnegative uniform field, the needed finite covariance entries likewise have the corresponding infinite-volume limit. The proof constructs a valid upper inequality for each fixed threshold vector and then takes its infimum, so it does not need to exchange an infimum with an outer-volume limit.

The small-positive-field lower input \(m(q)\ge c_0q^{1/3}\), together with \(A_N\le C_f\), gives
\[
\frac{m(A_Nh)}{A_Nh}
\ge c_fh^{-2/3}
\ge c_f a_f^{-2/3}\chi_N
\quad\text{when }0<h\le a_f\chi_N^{-3/2}.
\]
Choosing \(a_f\) small makes this at least \(T_N\le C_f\chi_N\). The requirement \(A_Nh\le q_0\) holds for all sufficiently large real \(N\), since \(\chi_N\to\infty\). At \(h=0\) all estimates vanish. This proves the equality window MW22 simultaneously for all the named patches.

The conversion to variance-normalized \(t=h\sqrt{V_N}\) gives width
\(\sqrt{V_N}\chi_N^{-3/2}\asymp_f N^{3/2}/\chi_N\). The author correctly allows this width to shrink. It is not claimed to be a fixed macroscopic interval or a magnetization upper modulus.

## 6. Whole-space row control and genuine Schwartz tails: MW24--MW27

I reconstructed the elementary covariance argument, which removes the need for an additional rearrangement or current-domain hypothesis. For \(Q=\Lambda_r\),
\[
a_r(z)=|Q\cap(Q+z)|/|Q|
\]
satisfies \(a_r\ge1/8\) on \(\Lambda_r\), \(a_r\le1\), and support in \(\Lambda_{2r}\). Translation invariance and covariance Cauchy--Schwarz give
\[
\sum_z a_r(z)G(x-z)
=|Q|^{-1}E(M_QM_{x+Q})
\le |Q|^{-1}E M_Q^2
\le\chi_{2r}.
\]
All kernel terms are nonnegative, so replacing \(a_r\) below by \(1_{\Lambda_r}/8\) proves the uniform-in-\(x\) row bound. Covering a larger cube by \(O((1+R/r)^3)\) translates of cubes of radius \(\lfloor r/2\rfloor\) then gives MW25, using \(2\lfloor r/2\rfloor\le r\). The cases \(r=1\) and rounding to integer radii are absorbed by a fixed constant.

For \(n=\lfloor N\rfloor\), \(N\ge2\), the dyadic annulus outside \(Kn\) has source weight at most
\(C_{f,p}(2^jK)^{-p}\), because \(N/n\le2\). Its unweighted covariance row is at most \(C(2^jK)^3\chi_N\), uniformly in the observation point, even if that point lies far outside the source core. Summing \((2^jK)^{3-p}\) for \(p>3\) proves both claims in MW26. The outside-observation rows are essential to the later unrestricted patch argument and are actually paid here.

The upper variance estimate in MW27 follows from this row bound times \(W_N\lesssim_f N^3\). For the lower estimate, a fixed nonzero nonnegative continuous \(f\) has a positive plateau on a cube, possibly away from the origin. For every displacement in a sufficiently smaller cube of radius \(c_fN\), that plateau supplies at least \(c'_fN^3\) ordered lattice pairs at all sufficiently large real \(N\). Therefore \(V_N\gtrsim_f N^3\chi_{c_fN}\), and MW25 compares the latter susceptibility to \(\chi_N\). The source location and noninteger \(N\) cause only fixed rounding constants.

## 7. Tail allocation and retained variance: MW28--MW31

The tail estimate has the form
\[
W_N\tau_K(N)\le C_fK^{3-p}N^3\chi_N.
\]
Using the lower variance bound, a single fixed \(K=K(f,\eta,\epsilon)\) makes it at most \(\epsilon\eta V_N\) for every sufficiently large real \(N\). There is no patch-dependent or scale-dependent source truncation in this choice.

For an actual finite patch, split the inner \(y\) sum in \(R_s^S\) at this core. In the core, \(\min(w_y,s_x)\le s_x\) gives at most \(T_{K,N}Q\). Outside, \(\min(w_y,s_x)\le w_y\), the full-space row-tail bound, and \(\sum_{x\in S}w_x\le W_N\) give at most \(\epsilon\eta V_N\). Thus MW29 holds uniformly over all observation sites, thresholds and patches.

For clarity, the perturbed two-case argument can be written with
\[
b=m(A_Nh)/A_N,\qquad T=T_{K,N},\qquad
c=v_{S,N}-\epsilon\eta V_N.
\]
The retention hypothesis implies \(c\ge(1-\epsilon)v_{S,N}>0\). For \(Q\le c/T\),
\[
U^0\ge hc+(b-hT)Q\ge c\min\{h,b/T\};
\]
for \(Q\ge c/T\), the unchanged \(R_s^S\le v_{S,N}\) gives
\(U^0\ge I\ge bc/T\). This proves MW30. In particular the error conversion uses \(\epsilon\eta V_N\le\epsilon v_{S,N}\), not the reverse inequality.

At a fixed real \(N\), a Schwartz source is absolutely summable. Its deterministic omitted spin-source norm tends to zero under spatial truncation. Consequently its finite-field tilted expectations and response converge under this source truncation, before any \(N\)-limit. At each fixed field \(hs_x\), the comparison covariance entries have the corresponding fixed-graph exhaustion limit. The summands of the upper bound are dominated by
\[
w_N(x)\,[1+hW_N],
\]
and their sum is finite. This pays the countable threshold formulation and the required source sums. It avoids any uniform-in-small-field convergence assertion for positive-field covariances, as well as any change-of-coupling covariance order.

Finally \(T_{K,N}\le C_K\chi_N\) and the same small-field lower input force the \(h\) branch of MW30 throughout the stated window. The lower value is \((1-\epsilon)hv_{S,N}\), while zero thresholds still give \(hv_{S,N}\). The full Gaussian profile remains the actual source throughout; only its contribution to one bound was split into a fixed core and a paid tail.

## 8. Necessary susceptibility and the cost of a true covariance gain: MW32--MW36

Suppose the upper class succeeds with a fixed fraction \(\gamma<1\) at \(h_N=t_0/\sqrt{V_N}\) on a retained patch. For the Schwartz case choose \(\epsilon=(1-\gamma)/2\), so \(1-\epsilon>\gamma\). In the minimum in MW30 the \(h_N\) branch is then impossible. The other branch gives
\[
m(A_Nh_N)\le C_{f,\eta,\gamma}h_N\chi_N.
\]
The compact case follows from MW19 without a tail error. Since \(A_N\asymp_f1\) and \(h_N\to0\), the original small-field lower bound implies
\[
\chi_N\gtrsim h_N^{-2/3}
=t_0^{-2/3}V_N^{1/3}.
\]
Cubing and using \(V_N\gtrsim_fN^3\chi_N\), then dividing by \(\chi_N>0\), gives \(\chi_N\gtrsim N^{3/2}\). This is a necessary condition at every successful scale, not an existence claim for successful or unsuccessful scales, nor a sufficient amplitude condition. The target \(\mathcal U^0\le(\eta/2)h_NV_N\) indeed implies a \(\gamma=1/2\) success because \(v_{S,N}\ge\eta V_N\).

Inside the compact window, combine \(\mathcal U^0=hv\) with MW7 to get
\(\mathcal U^+\ge h v_F(Ah)\). Inside the Schwartz window, the same calculation gives
\(\mathcal U^+\ge h[v_F(Ah)-\epsilon v]\). Therefore a fixed proportional improvement in the positive-field class requires the stated actual uniform-field source variance loss. This variance is on the named patch and at the uniform field \(Ah\); it is not the variance under the finite-source tilt \(hw\). The manuscript explicitly keeps that distinction.

## 9. Primary-source check and limits of this review's source ticket

For the only new external small-field input, I made a targeted independent read of the [same-version Duminil-Copin--Tassion HTML](https://arxiv.org/html/1502.03050v3): Section 2.1's field convention, the ghost-field definition in Section 2.3, Proposition 2.3, the displayed Lemma 2.6 and its positive-field limiting Remarks 2.2--2.3, and all of Section 2.6 including the complete Lemma 2.8 proof. I did not reread the current proof of Lemma 2.6 or the ABF/backbone ancestors, and did not obtain a new PDF visual-read ticket for this review.

The source writes an overstrong all-\(h\) conclusion and an unnecessary factor two in the passage from a squared derivative. The handoff correctly avoids both. The displayed squared-derivative statement only needs to give
\(M M_\beta\ge(1-M^2)/\beta\), while Lemma 2.8 gives
\(M_\beta\le J_*M M_h\). At \(\beta_c\), critical continuity permits \(M\le1/2\) on a small interval; integrating \((M^3)'=3M^2M_h\) there proves the claimed local \(h^{1/3}\) lower bound. The ghost convention \(\beta J_{x,g}=h\) fixes the field coefficient. None of this produces a magnetic upper bound.

The author and root's broader original-source read domains are reported in the frozen handoff; my narrower targeted check is not substituted for them. The peer 336 and 332 papers and the paired 332 review are not mathematical premises of MW1--MW36. I read their claimed roles and exact provenance boundaries in the author handoff, but did not acquire an additional full-peer-paper review ticket. Their finite-graph calibration is not used as an original-lattice counterexample in the main proof.

## 10. Adoption boundary

The admissible result is a lower budget for a specified family of actual response upper estimates, its exact compact-source equality window, its full-Schwartz approximation window on genuine retained patches, and a controlled same-graph positive-field covariance improvement. The original scalar \(N^{3/2}\) necessary exponent is credited to earlier 336 work; the spatial optimization and full-source stability are the present additions.

The manuscript does not claim actual linear magnetization, a bounded normalized first zero, a nonzero fourth amplitude, an eventual susceptibility lower bound, or a complete scaling field. Its stated limits match the proof. The full Ising 3.3.9 task still requires pure-power normalization, all-real-mesh convergence of the field and all Schwartz mixed moments, non-Gaussianity, the complete OS and clustering properties, separated smooth kernels and full Möbius covariance.

The reviewed author files remain at the frozen identities in Section 1. There are no requested mathematical or editorial revisions.
