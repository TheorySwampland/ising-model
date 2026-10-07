# Occupied branches under the actual self-source collision Palm law

Batch 29 research contribution, **Ising 3.3.2**, 2026-10-07 UTC. The coordinating investigator proposed the conditional-exponential route combining WB with the new OC occupation theorem; occupied_proof_review reconstructed the chain and supplied the complete statement, finite bounds and fixed-source limiting formulation. These are author contributions. The separate [complete non-author review](review-collision-conditioned-branch-mass.md) is by frontier_intake. The frozen author manuscript and the editorial canonicalization are bound in the [batch source index](../input/batch29-source-index.json); no human-authored mathematical contribution is implied by the scratch manuscript's word “owner”.

## 1. Result and the observation it controls

Work in the prescribed critical free, zero-field, nearest-neighbor Ising state on \(\mathbb Z^3\). Write \(G(x)=\langle\sigma_0\sigma_x\rangle_{\beta_c}^{\mathrm f}\) and \(\chi_s=\sum_{\|x\|_\infty\le s}G(x)\), so real radii use their integer part. Fix a nonzero nonnegative \(f\in C_c^\infty(\mathbb R^3)\) and retain its self-source \(f_R(x)=f(x/R)\), with real \(R\to\infty\). Choose \(z_0\) and \(r>0\) in a positive core as in OC8. Use the deterministic, everywhere positive observer

\[
h_R(z)=\exp\!\left(-\frac{\|z-Rz_0\|_1}{R}\right).
\tag{CPB1}
\]

This is a full-lattice exponential observer. It is not a hard indicator of the positive-core window, and it never replaces the endpoint source \(f_R\).

In the original experiment with two sourced currents and four ordered self-source marks, condition on the actual event \(E_4\) that all marked physical locations are in one union component. Let \(K\) be that complete component rooted at the first mark, and let

\[
L_{h_R}(K)=\sum_{z\in K}h_R(z)
  \mathbf1_{\{\deg_{\operatorname{supp}(n_1+n_2)}(z)\ge3\}}.
\]

The degree counts distinct occupied edges. All attached union support and every repeated mark are retained. The claimed new conclusion is

\[
\boxed{\liminf_{n\to\infty}
E_{Q_{n,R}}[L_{h_R}\mid E_4]\ge c_f\chi_R}
\quad\text{for every sufficiently large real }R,
\tag{CPB2}
\]

where the genuine symmetric free outer box tends to infinity first, at fixed \(R\). Section 7 identifies the corresponding actual infinite-current Palm law using the already available NP/SV fixed-finite-source argument and complete occupied support records. Thus the outer limit in CPB2 exists at each fixed \(R\), and its value equals \(E_{\widehat Q_R}L_{h_R}\).

For any fixed \(A>0\), the ordinary two-point bubble
\(\mathcal B_{AR}=\sum_{\|x\|_\infty\le AR}G(x)^2\) then satisfies

\[
\boxed{\frac{E_{\widehat Q_R}L_{h_R}}{\mathcal B_{AR}}
\ge c_{f,A}\sqrt{\chi_R}\longrightarrow\infty.}
\tag{CPB3}
\]

The same statement holds with the outer conditional-mean liminf in the numerator if one only uses the finite formulation. This rules out a uniform ordinary-bubble upper bound for this specified conditional weighted occupied-branch count in the actual critical self-source experiment.

The result is about a conditional mean. It does not give a susceptibility-scale mass with high Palm probability, a lower bound for branches in a fixed hard macroscopic window, a native odd-current or pivotal count, or a positive Binder amplitude. The original non-Gaussian conformal-limit problem remains open.

## 2. Exact finite source law and two probability normalizations

Let \(H=\Lambda_n=\{-n,\ldots,n+1\}^3\) be an induced free box containing the full compact source support and the finite positive-core window. Define the original spin quantities

\[
V_{n,R}=E_n\left(\sum_xf_R(x)\sigma_x\right)^2,\qquad
D_{n,R}=-\kappa_{4,n}\left(\sum_xf_R(x)\sigma_x\right).
\tag{CPB4}
\]

The spin sum in CPB4 is distinct from any component mass. The actual probability \(Q_{n,R}\) first chooses ordered marks \(a,b,c,d\) with mass

\[
\frac{f_R(a)f_R(b)f_R(c)f_R(d)\,G_n(a,b)G_n(c,d)}
     {V_{n,R}^2},
\tag{CPB5}
\]

then chooses two independent integer currents with source sets
\(a\mathbin\triangle b\) and \(c\mathbin\triangle d\). There is no added vacuum current in this probability experiment. A pair of repeated labels gives the empty source set but keeps both physical marks.

Let \(\omega=\operatorname{supp}(n_1+n_2)\), let \(K=C_\omega(a)\), and let \(E_4\) mean \(\{a,b,c,d\}\subseteq K\). The four-point switching identity with physical marks gives

\[
\delta_{n,R}:=Q_{n,R}(E_4)
=\frac{D_{n,R}}{2V_{n,R}^2}.
\tag{CPB6}
\]

Thus delta here is the actual collision probability, half the Binder deficit in the own-unit convention \(D/V^2\). It is not a separately normalized site measure. In particular, all four source sums in CPB5 remain independent sums, with their two-pair correlation density.

For all sufficiently large \(R\), the positive core makes the source nonzero in every such box. The all-equal tuples \(a=b=c=d=x\) alone give

\[
\delta_{n,R}\ge
\frac{\sum_x f_R(x)^4}{V_{n,R}^2}>0.
\tag{CPB7}
\]

Indeed \(G_n(x,x)=1\), both current sources cancel, and the event that the single physical location is connected to itself is certain. Equivalently, CPB7 follows from the nonnegative fourth kernel and its diagonal value two. This elementary diagonal lower bound is used only to control a logarithm. It is not a positive scale-independent fourth-deficit bound.

## 3. Conditioning the finite WB inequality costs a logarithm

Fix any finite induced cubic graph with common coupling \(\beta>0\), the above form of two-source experiment, and a deterministic observer \(v:H\to[0,m]\), \(m>0\). In this paragraph call its law Q, with the source-pair correlation weights and currents computed in that same graph and at that same beta; Q specializes to Q_{n,R} in the critical boxes. Put

\[
M_v=\sum_{z\in K}v_z,\quad
L_v=\sum_{z\in K}v_z\mathbf1_{\{\deg_\omega(z)\ge3\}},
\]

\[
\mathsf D_{H,v}=\sum_{z\in K}(6-\deg_Hz)v_z,\qquad
\mathsf G_{H,v}=\sum_{z\in K}\sum_{\substack{u\in H\\u\sim z}}
|v_z-v_u|.
\]

These are the WB component mass, occupied branch mass, missing-degree error and gradient error. Set

\[
p=\tanh^2\beta,\qquad q=p^2,\qquad
\kappa=q(1-e^{-1}),\qquad \alpha=\kappa/2.
\tag{CPB8}
\]

Conditional on all four ordered marks and both complete parity graphs, a parity-odd union edge is forced open; every remaining edge is an independent Bernoulli(p) edge. Both source sets may be nonempty. The finite proof WB7–WB18 uses only this support law, the marked root, the deterministic observer and the ambient graph. Its generic scope is made explicit in WB §10.1. Thus its unchanged conclusion is

\[
E_Qe^{X_v/m}\le1,\qquad
X_v=\alpha M_v-L_v
-\frac{\kappa}{8}(\mathsf D_{H,v}+\mathsf G_{H,v})
-\frac{5\kappa}{4}v_a.
\tag{CPB9}
\]

This use credits the existing parity representation and WB exploration; it does not transplant the augmented WC mass theorem into a two-source law. The coupling in CPB8 is arbitrary for this finite assertion, and will be fixed to \(\beta_c\) in the critical application.

For any event \(E\) of probability \(\delta>0\) under this original probability, positivity gives

\[
E[e^{X_v/m}\mid E]
=\frac{E[\mathbf1_Ee^{X_v/m}]}{\delta}
\le\frac1\delta.
\tag{CPB10}
\]

Jensen therefore yields the exact conditional mean budget

\[
\boxed{
E[L_v\mid E]\ge
\alpha E[M_v\mid E]
-\frac{\kappa}{8}E[\mathsf D_{H,v}+\mathsf G_{H,v}\mid E]
-\frac{5\kappa}{4}E[v_a\mid E]
-m\log(1/\delta).}
\tag{CPB11}
\]

All variables in X_v are bounded on this finite graph, so Jensen needs no integrability extension. The logarithm is natural. This conditioning step does not assert conditional independence of edges given E, nor FKG or a product law under E. The parity exploration was already averaged before E was imposed. There is no average of \(\log(1/P(E\mid\text{parities,marks}))\) and no hidden requirement that every conditional fiber have a positive event probability.

The same exponential inequality also implies

\[
Q\{X_v>m[\log(1/\delta)+u]\mid E\}\le e^{-u}
\quad(u\ge0).
\tag{CPB12}
\]

This is an additive deficit bound in terms of the still-random component mass. It is not a lower-tail theorem for that component mass under E.

## 4. An everywhere positive observer absorbs its own gradient

Return to \(\beta=\beta_c\), use CPB1, and choose \(m=1\). For nearest neighbors,

\[
e^{-1/R}\le\frac{h_R(u)}{h_R(z)}\le e^{1/R},
\qquad
|h_R(u)-h_R(z)|\le(e^{1/R}-1)h_R(z).
\]

Consequently, on every configuration in every containing finite box,

\[
\mathsf G_{H,h_R}
\le a_R M_{h_R},\qquad
a_R=6(e^{1/R}-1).
\tag{CPB13}
\]

No conditional occupation upper bound is needed for this estimate. The same slowly varying weight controls the gradient error throughout the complete component, including outside the positive core.

Let

\[
\alpha_R=\alpha-\frac{\kappa a_R}{8}
=\frac\kappa2-\frac{3\kappa}{4}(e^{1/R}-1).
\tag{CPB14}
\]

For \(R\ge4\), \(a_R\le2\), so \(\alpha_R\ge\alpha/2>0\). If desired one may simply enlarge the final profile-dependent scale threshold. The root term is at most \(5\kappa/4\).

The finite boundary contribution is bounded deterministically by

\[
d_{n,R}:=
\sum_{z\in H}(6-\deg_Hz)h_R(z),\qquad
\mathsf D_{H,h_R}\le d_{n,R},
\qquad d_{n,R}\longrightarrow0
\quad(n\to\infty,\ R\text{ fixed}).
\tag{CPB15}
\]

The last assertion follows from summability of \(h_R\) and the fact that the free boundary leaves each fixed finite set. More explicitly,
\(\sum_zh_R(z)\le C(1+R)^3\), uniformly in the fractional location of \(Rz_0\), by the product of three one-dimensional geometric sums. The boundary weight is at most six times its summable tail.

Apply CPB11 to \(E=E_4\). It gives the finite quantitative bound

\[
\boxed{
E_{Q_{n,R}}[L_{h_R}\mid E_4]
\ge \alpha_R E_{Q_{n,R}}[M_{h_R}\mid E_4]
-\frac{\kappa}{8}d_{n,R}
-\frac{5\kappa}{4}
-\log(1/\delta_{n,R}).}
\tag{CPB16}
\]

There is no factor \(1/\delta_{n,R}\) multiplying the deterministic boundary tail: CPB15 holds on every configuration, including after conditioning. Boundary errors have not been discarded before the fixed-R outer limit.

For completeness, CPB13 and CPB15 also allow CPB12 to be written with
\(\alpha_RM_{h_R}-L_{h_R}-\kappa d_{n,R}/8-5\kappa/4\)
in place of X. This follows because that expression is bounded above by the original X in CPB9.

## 5. The original diagonal probability controls the conditioning cost

Fix the source profile. Its positive cube contains at least \(c_fR^3\) lattice points on a sufficiently large real-scale tail, and hence
\(\sum_xf_R(x)^4\ge c_fR^3\). Finite free-volume monotonicity and the retained infinite-state covariance estimates give

\[
V_{n,R}\le V_R\le C_fR^3\chi_R\le C_fR^5.
\]

The middle comparison is the ordinary fixed compact-source estimate MS8/OC9. The last inequality is the actual critical infrared bound. Neither is a finite-box lower susceptibility estimate near the boundary.

Combining with CPB7 proves, uniformly in every outer box containing the full source,

\[
\delta_{n,R}\ge c_fR^{-7},\qquad
0\le\log(1/\delta_{n,R})\le C_f+7\log R.
\tag{CPB17}
\]

At fixed R, spin moment convergence also gives
\(V_{n,R}\to V_R>0\), \(D_{n,R}\to D_R>0\), and
\(\delta_{n,R}\to\delta_R=D_R/(2V_R^2)>0\).
Thus the same logarithmic bound holds for delta_R before any current-event identification is needed.

Critical susceptibility divergence alone would not imply
\(\log R=o(\chi_R)\). Here the already adopted actual all-scale estimate

\[
\chi_R\ge cR^{4/3}
\tag{CPB18}
\]

does imply it. Only this non-strict lower estimate is needed. The retained stronger conclusion \(\chi_R/R^{4/3}\to\infty\) is not necessary for the present proof, and no pure-power law or limiting amplitude is assumed.

## 6. OC supplies the correct conditional component mass

Choose the positive core precisely as in OC8:
\(f\ge m_f>0\) on \(z_0+[-4r,4r]^3\), and

\[
\Omega_R=(Rz_0+[-rR,rR]^3)\cap\mathbb Z^3,\qquad
C_{n,R}=E_{Q_{n,R}}[|K\cap\Omega_R|\mid E_4].
\]

The OC experiment is exactly CPB5–CPB6. Its OC12 states
\[
\liminf_{n\to\infty}C_{n,R}\ge c_f\chi_R
\]
for each sufficiently large real R. It is useful to retain the source of this lower bound, because the cruder product seed does not prove it.

With \(F_{n,R}(z)=E_n[(\sum_xf_R(x)\sigma_x)\sigma_z]\) and
\(J_{n,R}(z)=-\kappa_{4,n}(f_R\cdot\sigma,f_R\cdot\sigma,
f_R\cdot\sigma,\sigma_z)\), the arbitrary-label localization theorem gives
\(\mathcal T_{n,R,z}\ge F_{n,R}(z)J_{n,R}(z)/2\).
The exact probability normalizers give

\[
D_{n,R}C_{n,R}
=2\sum_{z\in\Omega_R}\mathcal T_{n,R,z}
\ge\sum_{z\in\Omega_R}F_{n,R}(z)J_{n,R}(z).
\tag{CPB19}
\]

For fixed R all source and hub sums here are finite, so their spin expressions pass to the prescribed state. In that state \(F_R(z)\ge c_f\chi_R\) on the core. Choose a fixed nonzero compact smooth \(\varphi\), supported strictly in \(z_0+(-r,r)^3\), with \(0\le\varphi\le\min(f,1)\). This \(\varphi\) is the auxiliary compact bump called h in OC; it is distinct from the full exponential observer h_R in CPB1.

The positive-cone scalar fourth-root comparison PC2 and pointwise nonnegative fourth kernel give
\[
D(\varphi_R)\ge c_{f,\varphi}D(f_R).
\]
It follows that
\[
\sum_{z\in\Omega_R}F_R(z)J_R(z)
\ge c_f\chi_R\,K_4(f_R,f_R,f_R,\varphi_R)
\ge c_f\chi_R\,D(\varphi_R)
\ge c'_f\chi_RD_R.
\]

This reconstructs the OC12 input from its sharper shifted-fourth-deficit localization. The comparison of scalar fourth cumulants never changes the current source law to a Gaussian or a \(\varphi\)-source experiment. Repeated source coordinates remain included in the localization theorem and in CPB19.

On the original positive-core window, CPB1 satisfies \(h_R\ge e^{-3r}\). Therefore

\[
E_{Q_{n,R}}[M_{h_R}\mid E_4]\ge e^{-3r}C_{n,R}.
\tag{CPB20}
\]

At fixed R, use CPB15–CPB17 and then OC12 in CPB16. For all sufficiently large real R,

\[
\begin{aligned}
\liminf_{n\to\infty}E_{Q_{n,R}}[L_{h_R}\mid E_4]
&\ge\alpha_Re^{-3r}c_f\chi_R
-\frac{5\kappa}{4}-\log(1/\delta_R)\\
&\ge \frac{\alpha}{2}e^{-3r}c_f\chi_R-C_f-7\log R.
\end{aligned}
\tag{CPB21}
\]

By CPB18, the last two terms are negligible compared with chi_R. Increasing the scale threshold proves CPB2 with a positive constant depending only on the fixed profile and the critical coupling. This proof of the outer-liminf theorem used only finite original current experiments and finite-spin outer limits.

## 7. Identifying the actual fixed-source collision Palm law

This section records the additional passage required to interpret the outer expectation as an expectation under an actual infinite-current event. It uses the old SV34 finite-local source transformation and its already explicit two-current consequence in NP §7.2. The twofold transformation and component finiteness are credited retained inputs, not a new finiteness theorem of this manuscript.

### 7.1 Reconstructing the retained fixed-source localization

Let A and B be fixed finite even source sets. At \(t=\tanh\beta_c\), choose finite edge sets F_A,F_B with those boundaries. For a vacuum current with parity eta, SV34 uses the density

\[
\mathcal R_{A,F_A}(\eta)
=\frac{t^{|F_A|-2|\eta\cap F_A|}}{g_A},
\qquad
E_{\mu_0}\mathcal R_{A,F_A}=1,\qquad
\mathcal R_{A,F_A}\le t^{-|F_A|}/g_A.
\tag{CPB22}
\]

Here \(g_A=\langle\sigma_A\rangle>0\) at this fixed source; the finite identity gives \(g_A\ge t^{|F_A|}\). Tilt by this bounded local function, toggle parity on F_A and resample counts only there from the prescribed parity-truncated kernels. The outside counts remain unchanged. This gives the original sourced current \(\mu_A\), as seen first from the exact finite expansion and then from bounded local cylinder convergence. Empty source sets use the empty edge set and require no transformation.

Perform these transformations separately in an independent pair of original vacuum currents, using the product of the two bounded local densities and independent finite resampling. The resulting currents are independent with laws \(\mu_A,\mu_B\). The original double-vacuum support has only finite components almost surely, by the retained reflected screen/SV11 and a countable union over vertices. Bounded absolute continuity preserves that event, and finite edge modifications can only join finitely many of those finite components at a time. Thus the union of the two fixed-source currents also has only finite components almost surely. This is exactly the direct twofold SV consequence already stated in NP §7.2.

The constants may depend badly on A,B and their chosen connecting edge sets. They are used only at fixed marks to prove qualitative localization. They never enter CPB17, CPB21 or a uniform estimate as R grows.

### 7.2 Complete occupied records pass the collision event

Fix one ordered tuple a,b,c,d and use A=a triangle b, B=c triangle d. Let the record consist of its complete finite root-component vertex set K, its entire binary internal union support, and all four physical marks. A specified finite record is a cylinder event in finitely many integer-current counts: internal union edges are prescribed open or closed, and every edge crossing from K is zero in both currents. For large outer boxes these finitely many edges are present.

The retained local integer-current convergence passes each such cylinder. There are countably many finite records. Their probabilities in the limiting pair law sum to one by §7.1. Equivalently, choose a finite collection of records covering arbitrarily high limiting probability, pass that finite collection, then bound its complement. This proves total-variation convergence of the complete binary root-component record at fixed marks. The binary support, rather than only the vertex set, is required because L_h depends on occupied degree.

At fixed R the source support is finite, so there are only finitely many marked tuples. Their probabilities in CPB5 converge with \(G_n\) and \(V_{n,R}\). The same record convergence therefore holds for the full original mixture Q_{n,R}. Its limiting current law is explicitly

\[
Q_R=\sum_{a,b,c,d}
\frac{f_R(a)f_R(b)f_R(c)f_R(d)G(a-b)G(c-d)}{V_R^2}
\,\mu_{a\triangle b}\otimes\mu_{c\triangle d},
\tag{CPB23}
\]

with the ordered physical marks retained in the record. This is a finite endpoint mixture at this fixed real R, not an unproved infinite-source limit.

E_4 is a measurable function of the complete record: all four marked locations must belong to K. Thus the just-proved record convergence identifies
\[
Q_R(E_4)=\lim_nQ_{n,R}(E_4)=\delta_R>0.
\]
Define the actual Palm probability
\(\widehat Q_R=Q_R(\,\cdot\mid E_4)\).
Conditioning the converging record laws at this fixed positive delta_R preserves total-variation convergence. The constants in this conditional convergence need not be uniform in R; the outer limit precedes the scale limit.

The three observer functions \(|K\cap\Omega_R|\), \(M_{h_R}\) and \(L_{h_R}\) are bounded at fixed R by \(|\Omega_R|\) or \(\sum_zh_R(z)\). Hence their conditional expectations converge:

\[
\lim_{n\to\infty}E_{Q_{n,R}}[L_{h_R}\mid E_4]
=E_{\widehat Q_R}L_{h_R},
\qquad
\lim_n C_{n,R}=E_{\widehat Q_R}|K\cap\Omega_R|.
\tag{CPB24}
\]

No uniform integrability in R or continuity of a nonlocal event under bare local weak convergence is asserted. It is the preceding full-record total-variation argument that passes these observables.

One may also pass CPB16 directly using CPB24, the vanishing deterministic boundary term and \(\delta_{n,R}\to\delta_R\). For the infinite analogue of CPB9–CPB12, use the full gradient density. It is summable, and for each fixed observer cutoff its finite-H coefficient agrees with the full coefficient once the collar is inside H. Its remaining contribution is bounded by the deterministic summable gradient tail. All exponentials are bounded above at this fixed R by \(\exp(\alpha\sum h_R)\). Thus the unconditioned exponential inequality, and then its E_4-conditioned version, pass as well. No infinite parity-conditioned product assertion is introduced.

## 8. Comparison with the ordinary bubble

The actual critical infrared bound gives \(G(x)\le C/(1+\|x\|_\infty)\). For any M>=1, split the bubble into the M-ball and its complement. The first part is at most C(1+M). In the second part \(G(x)^2\le(C/M)G(x)\). MS7's fixed-dilation comparison therefore yields, for fixed A>0,

\[
\mathcal B_{AR}\le C_A\left(M+\frac{\chi_R}{M}\right).
\tag{CPB25}
\]

No restriction \(M\le AR\) is needed: if the inner ball covers the entire bubble, the exterior term is simply absent. Taking M of order \(\sqrt{\chi_R}\) gives
\(\mathcal B_{AR}\le C_A\sqrt{\chi_R}\), the same OC14 estimate.

Combining with CPB2 and CPB24 proves CPB3. The comparison keeps an actual conditional occupied-degree statistic. It does not identify that statistic with the number of current intersections, pivotal vertices, native odd-current branches, base-layer branches or short reserved bridges.

The corresponding unconditioned collision mass still retains its original amplitude:

\[
E_{Q_R}[\mathbf1_{E_4}L_{h_R}]
=\delta_R E_{\widehat Q_R}L_{h_R}
\ge c_f\delta_R\chi_R.
\tag{CPB26}
\]

In unnormalized fourth-response notation the same bound is
\(2V_R^2E_{Q_R}[\mathbf1_{E_4}L_{h_R}]
\ge c_fD_R\chi_R\).
Neither form removes delta_R or D_R. A conditional occupation or branch-budget divergence is compatible with a fourth deficit tending to zero.

## 9. Exact scope and limitations

The finite entropy budget CPB11 works for every event of positive probability in the stated original two-source finite experiment. The actual critical conclusion combines it with the identical-source OC12 theorem and CPB17. Four distinct or scale-dependent source profiles are not covered by that OC input. The fixed nonzero compact profile and its fixed positive core are essential to the present statement.

The observer is the full positive exponential h_R. The proof lower-bounds total h_R-weighted occupied branch mass, not branch mass restricted to Omega_R or to any other fixed hard macroscopic window. Core occupation enters only on the component-mass side of CPB20. A direct hard cutoff has boundary gradients that this absorption argument does not control.

CPB12 is a high-probability additive comparison against random component mass, with the logarithmic conditioning cost retained. OC12 supplies a conditional mean of that mass, not its conditional lower tail. The combination therefore gives CPB2, not a high Palm probability of susceptibility-scale branch mass. It supplies no Palm measure tightness or a.s. nonzero Palm scaling-limit measure. Fixed-R zero-branch configurations are not excluded, and no fractional negative-moment theorem is claimed.

The component is the complete support of the two original integer currents. Its branches may be carried by positive even edges. No native odd-current capacity, intersection or pivotal estimate follows. The budget is also not a statement about the partially exposed base of GG/WB37.

All critical conclusions take free outer exhaustion at fixed real R first. The fixed-source transformations and their convergence constants are not uniform in source diameter. No rate permitting a prescribed joint outer-box/scale limit is proved.

Finally, the ordinary-bubble obstruction is restricted to the specified conditional weighted occupied-branch statistic. It does not upper-bound the true deficit, invalidate a different occupation definition or a negative-partition cancellation, or settle the ordinary-fold connector amplitude. A positive Binder amplitude, uniqueness of a critical field limit and the full non-Gaussian conformal-limit obligations remain open.

## 10. Sources, exact versions and proof boundary

All units are treated as equal-status sources. The proof uses their stated hypotheses and equations, not unit labels or review labels as mathematical premises.

| Source | Complete content identity |
| --- | --- |
| OC: unit 3.3.1 critical-collision-occupation-budget.md | 12855 bytes; Git blob c63824888ac55f4063728e43da1e10a592d3295f; SHA-256 7c41d07541d86e864e59c92872ba75f2538e3f90132b910a8f10ebecf20f87d9 |
| PC: unit 3.3.1 positive-source-clock-and-defect-adoption.md | 12381 bytes; Git blob 3571a9631fc76917a80bf74ad92fb48e89237c91; SHA-256 f7c44e4cdaa8b8fe6e3a6ad11da616aa42fbce76fe639607e67eda2a3e3dc0aa |
| MS: unit 3.3.1 ordinary-fold-mesoscopic-source-separation.md | 13754 bytes; Git blob 7561d5417e1bf8fe1140139ada40ab6290694c3d; SHA-256 8dfb8091e30cbc05bdde1a392386517c14d1dee7418305b2feeb40c2d5ba1414 |
| CL: defect current-localization.md | 12496 bytes; Git blob 6474e76899df1989d1ba200a30d3453a69f452e6; SHA-256 1be17bb95e4c65308afcbf2a59c63c1dbc598c7de6693fc2405253719c7bb243 |
| WB: own weighted-occupied-branch-domination.md | 28495 bytes; Git blob eceef2ccac6342183095c8312586b92c7fc0f007; SHA-256 3a4e2fd22d41f6480f75c1de4f8a6fb31b9d67b296f2cb888ec1a3cbf63af455 |
| NP: own native-prediction-hit-kernel.md | 33729 bytes; Git blob fe778f350455c9d04d3357d7e81571d00ab7e121; SHA-256 3992a70e7c5bd9f0bd165ef1d6d81c19a0b47c735bf3fab46c5000f36b77ca70 |
| SV: own selected-vacuum-swap.md | 32563 bytes; Git blob a7b873611d51d627c1dc21c48bd053c1ac6be80e; SHA-256 32b88d1278491b3bca71e5caa3dabf37a60319b0994402c2217bad69cafda83f |
| SG: own review-susceptibility-growth-adoption.md | 8468 bytes; Git blob 22771a99697143861cf82558d14db4f56ecc305f; SHA-256 1bbadb9814e272441096295fc158815b0e71328d513f84c28a67d9243356c67a |

OC was read completely from the exact GitHub source response at **995e3259167d8cbda3e8b6b28ae0d73178d0737a**, path research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/critical-collision-occupation-budget.md, saved in batch28-critical-collision-source.json. Its OC1–OC15, original law, sharper seed, fixed-R passage and limitations were included.

PC and MS were fetched through the GitHub connector at their cited publication **2031bf161d8620f4025ae10eba535b5b85d5a195** and read completely. Their reproduced Git blobs match the response identities. The new use is limited to PC1–PC2 and the scalar source comparison, MS6–MS8 and the retained infrared/susceptibility statements. Their ordinary-fold and selected-scale theorems are not new premises here. The positive-cone fourth-root property retains its stated DSS-based matrix proof; this contribution does not claim a fresh primary audit of DSS.

The complete CL manuscript was read again, including arbitrary repeated labels, source monotonicity, its sharper middle bound, the GHS cases and all normalizers. The saved exact copy is tree-bound at **124453281b0ab0f722675717893e5a2ae3d5ed6f** and has the same blob that OC cites at **1739c5b956c9a7c87cc5c6dfc84eecf7c0145c9a**. The same-graph source-monotonicity proof reproduced there was reconstructed with its required first-source inclusion in the target set. This investigator did not reopen the primary DLQ/GHS papers in this task; OC's reported fresh primary reading is credited as its author's reading.

WB and NP are the actual published canonical files at **7a89aed09edef496e26dbd331c6c40e4c0036704**, with complete changed-content readback recorded in the [batch-28 publication receipt](../output/batch28-publication.json). WB was previously read completely and independently reconstructed by this investigator in the separate batch-28 non-author review. That role does not make the present new CPB contribution independently reviewed. The reused finite theorem and generic product-law application are WB7–WB18 and §10.1/WB37. No WC mass lower bound is adopted for the present two-source conditional law.

NP §1 and complete §7 were read, with the needed twofold SV argument in §7.2 directly reconstructed. No fresh complete reading or certification of NP's prediction-energy and two-hub theorems is claimed here. SV34 and complete SV §9 were read, together with the finite current definitions and SV11. The double-vacuum screen and original local integer-current convergence keep their earlier own-unit audits, including the prior complete support-record reading in OA/OL. The fixed-finite-source two-current finiteness statement is already explicit in NP §7.2; its specialization to the present actual E_4 conditional record is written out in §7 above.

SG was read completely. It adopts the original unit's susceptibility notes at **21bffd256553e5c1d07b0ba5a71c80418b238a84**, with Git blobs 4e52753101323f8d104c95965d2e9829aebdff97 and 291f4e8547cb2201c2b0be9a8de993ea032d4d8b. The critical non-strict lower bound used in CPB18 and its all-real-scale convention were checked through the complete retained derivation. Its primary Duminil-Copin–Panis, MMS and infrared inputs were not newly reopened here. The stronger strict-growth refinement is not a premise of this manuscript.

The [batch source index](../input/batch29-source-index.json) records the exact source pins, full-byte bindings, original scratch ledger and actual reading scopes. The new contribution is the conditional exponential budget, its self-absorbing positive observer and its combination with the actual OC occupation theorem; the fixed-source record identification supplies the explicit law needed for the Palm wording. No code experiment or numerical test is used as proof. The separate [non-author assessment](review-collision-conditioned-branch-mass.md) states its decision and exact final manuscript binding; author reconstruction is not counted as that review.
