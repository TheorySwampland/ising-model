> Publication status — Ising 3.3.3 batch 135: VSR adopted unchanged after one complete nonauthor review and full sole-author acceptance. Mathematical corrections: zero. Metadata findings M1/M2 are resolved in complete v3 with v1/v2 preserved. The original author's historical pending-review text remains verbatim below.

# Original-spin response on the exact visible-domain arm mask

Ising 3.3.3. VSR-v1. Sole author: /root/read_published_clock_frontiers. Date: 2026-10-09 UTC. This bounded research note is an author candidate, with no independent review yet. The original non-Gaussian conformal-limit problem remains OPEN.

The paid statement is a quantitative comparison for the original first-replica spin restricted by an actual two-replica D-arm event. It is valid at every lattice separation, every finite arm radius and the infinite-arm limit, with the original unweighted product spin law. Its weighted consequence retains a fraction of the original spin variance determined by the actual arm probability. The coefficient is the actual arm probability; its infinite-radius value remains the undetermined probability Theta. This does not prove either sign of critical visible percolation.

## 1. Exact model, graph and observables

Let mu be the fixed infinite-volume critical free zero-field nearest-neighbor Ising state on Z cubed, and let eta=mu tensor mu be its two independent original replicas sigma,tau. Retained-edge coupling is the original finite beta_c. Write
\[
 G(u-v)=E_\mu[\sigma_u\sigma_v],\qquad
 D=D(\sigma,\tau),\qquad
 uv\in D\ \Longleftrightarrow\
 |u-v|_1=1,\ \sigma_u=\sigma_v,\ \tau_u=\tau_v .
 \tag{VSR1}
\]
This is exactly VDG's four-pair-color graph. Equal overlap sigma_u tau_u=sigma_v tau_v alone permits extra edges and is not used. The coin-thinned graph Omega is not substituted for D either.

For an integer L>=1, put B_L(v)={z:|z-v|_infinity<=L}. Let A_{v,L} be the event that v is connected in D, by a path contained in B_L(v), to its boundary {z:|z-v|_infinity=L}. Define
\[
 I_{v,L}=\mathbf1_{A_{v,L}},\qquad
 a_L=E_\eta I_{v,L},\qquad
 Y_{v,L}=\sigma_v I_{v,L}.
 \tag{VSR2}
\]
Stationarity makes a_L independent of v. Each finite-radius indicator is a finite-cylinder function of both original replicas. Set A_{v,infinity}={|D(v)|=infinity} and
\[
 I_{v,\infty}=\mathbf1_{\{|D(v)|=\infty\}},\qquad
 a_\infty=\Theta=E_\eta I_{v,\infty},\qquad
 Y_{v,\infty}=\sigma_v I_{v,\infty}.
 \tag{VSR3}
\]
Local finiteness gives I_{v,L} decreasing to I_{v,infinity}: paths to all distances yield an infinite component, and a finite component has bounded radius. In particular a_L decreases to Theta. This uses no existence or uniqueness theorem for infinite clusters.

The spin factor in VSR2 is the original sigma_v, multiplied by its actual geometric indicator. It is not an independently sampled spin on a deleted graph, a fair sign attached to an unconditioned D component, or a spin under a source-current conditional law. Every expectation below is explicitly under mu or eta. No physical marked P or proper-Q input is silently replaced by eta.

## 2. The exact response comparison

For every u,v in Z cubed and L in the positive integers or {infinity},
\[
 \boxed{\quad
 E_\eta[\sigma_u\sigma_v I_{v,L}]
 \ \ge\ a_L\,G(u-v).
 \quad}
 \tag{VSR4}
\]
Equivalently,
\[
 \operatorname{Cov}_\eta(I_{v,L},\sigma_u\sigma_v)\ge0.
 \tag{VSR5}
\]
The indicator I_{v,L} need not be increasing in sigma, and sigma_u sigma_v is not generally an increasing observable. Thus VSR5 is not obtained by applying the ordinary FKG inequality directly to its two displayed arguments.

A useful event form, which does not divide by a possibly null event, is
\[
 \begin{aligned}
 \eta(A_{v,L}\cap\{\sigma_u=\sigma_v\})
   &\ge \tfrac12 a_L(1+G(u-v)),\\
 \eta(A_{v,L}\cap\{\sigma_u\ne\sigma_v\})
   &\le \tfrac12 a_L(1-G(u-v)).
 \end{aligned}
 \tag{VSR6}
\]
These follow from writing the two indicators of spin equality and inequality as (1 plus or minus sigma_u sigma_v)/2. They include u=v: VSR4 and the first line of VSR6 are then equalities and the second line is zero. No distinct-label assumption is hidden.

## 3. A classical conditional-FKG ingredient

For every bounded local function F of sigma that is increasing in the coordinate order -1<+1, and every u,v,
\[
 \operatorname{Cov}_\mu(F,\sigma_u)
 \ \ge\
 G(u-v)\operatorname{Cov}_\mu(F,\sigma_v).
 \tag{VSR7}
\]
Here is the elementary proof, including the infinite-volume conditional step. On a finite free ferromagnetic graph containing the relevant coordinates, conditioning sigma_v to either sign leaves a ferromagnetic Ising measure on the other vertices. It only adds one-body fields of the corresponding signs at neighbors of v. FKG applies with arbitrary one-body fields [FKG]. Hence each conditional covariance of the two increasing functions F and sigma_u is nonnegative. If u=v that covariance is zero.

Pass first along the original free finite-volume exhaustion for a fixed bounded local F and fixed u,v. Every finite conditional expectation involved is a ratio of cylinder expectations with denominator mu_n(sigma_v=+1)=mu_n(sigma_v=-1)=1/2. Cylinder convergence therefore preserves the two conditional covariance inequalities in the actual mu. There is no conditioning on an infinite cluster in this passage.

Global spin-flip symmetry gives the exact one-coordinate regression
\[
 E_\mu[\sigma_u\mid\sigma_v]=G(u-v)\sigma_v,\qquad
 E_\mu[\sigma_v]=0,\qquad E_\mu[\sigma_v^2]=1.
 \tag{VSR8}
\]
The law of total covariance now yields
\[
 \begin{aligned}
 \operatorname{Cov}_\mu(F,\sigma_u)
 &=E_\mu[\operatorname{Cov}_\mu(F,\sigma_u\mid\sigma_v)]
   +\operatorname{Cov}_\mu(E_\mu[F\mid\sigma_v],
                         G(u-v)\sigma_v)\\
 &\ge G(u-v)\operatorname{Cov}_\mu(F,\sigma_v),
 \end{aligned}
 \tag{VSR9}
\]
as claimed. No inverse-covariance sign property or general covariance-matrix order is assumed. VSR7 is recorded as a direct classical conditional-FKG consequence, not a new general correlation inequality.

## 4. Why the signed arm mask is monotone

Fix tau and a finite L. Consider sigma mapped to Y_{v,L}(sigma,tau). If sigma_v=+1, its nonzero value is +1 precisely when a plus-sigma path from v to the boundary remains in the fixed tau-color class of v. Increasing sigma away from v cannot destroy that event. If sigma_v=-1, its nonzero value is -1 precisely when the corresponding minus-sigma path exists. Increasing sigma away from v can destroy such paths but cannot create them, so the value -I_{v,L} can only increase. Finally increasing sigma_v itself changes a value in {-1,0} to one in {0,+1}. These cases prove coordinatewise monotonicity.

The argument includes changing many coordinates: the observable depends on a finite set, so one may change its differing coordinates one at a time. No monotonicity of tau as a second argument is asserted. Define the averaged original-spin function
\[
 F_{v,L}(\sigma)=E_{\tau\sim\mu}
        [\,\sigma_v I_{v,L}(\sigma,\tau)\,].
 \tag{VSR10}
\]
Independence of the two replicas makes this averaging measure fixed in sigma. Consequently F_{v,L} is a bounded local increasing function. A global flip of sigma leaves D unchanged and reverses the prefactor sigma_v. Thus F_{v,L} is odd and
\[
 E_\mu F_{v,L}=0,\qquad
 E_\mu[\sigma_vF_{v,L}]=E_\eta I_{v,L}=a_L.
 \tag{VSR11}
\]
Using F=F_{v,L} in VSR7 and averaging the left-hand side back over tau gives
\[
 E_\eta[\sigma_uY_{v,L}]
 =E_\mu[\sigma_uF_{v,L}]
 \ge G(u-v)a_L .
 \tag{VSR12}
\]
This proves VSR4 at finite L. For fixed u,v, bounded convergence as L tends to infinity gives its infinite-radius version, since both I_{v,L} and a_L have the limits in VSR3. This proves all of VSR4–6. The infinite event has never been treated as a cylinder under a varying spin measure.

In particular the proof needs neither per-color uniqueness nor mixing of infinite-cluster events. It does not use VSE's two- or four-point self-averaging argument, PSE's density m_R, or FVP's decision procedure.

## 5. Original weighted spin variance retained by the mask

Let w be any nonzero nonnegative summable deterministic source on Z cubed. Use the same source for
\[
 X_w=\sum_u w_u\sigma_u,\qquad
 Y_{w,L}=\sum_v w_vY_{v,L},\qquad
 V_w=E_\mu X_w^2=\sum_{u,v}w_uw_vG(u-v)>0 .
 \tag{VSR13}
\]
All sums converge absolutely pointwise, with absolute value bounded by W=sum w_v. Positivity of V_w follows, for instance, from ferromagnetic nonnegative correlations and the positive diagonal sum sum w_v^2. Global first-replica flip gives E_eta Y_{w,L}=0, also for L=infinity.

Multiply VSR4 by w_u w_v and sum. Absolute summability justifies exchanging sums and expectations. Cauchy--Schwarz then gives
\[
 \boxed{\quad
 E_\eta[X_wY_{w,L}]\ge a_L V_w,\qquad
 E_\eta[Y_{w,L}^2]\ge a_L^2 V_w .
 \quad}
 \tag{VSR14}
\]
These are statements for the actual signed original-spin observable; no conditional independent-sign formula for D was used. More specifically its orthogonal projection onto the one-dimensional span of X_w has squared norm
\[
 \big\|\operatorname{Proj}_{\mathrm{span}\{X_w\}}Y_{w,L}\big\|_2^2
 =\frac{(E_\eta[X_wY_{w,L}])^2}{V_w}
 \ge a_L^2 V_w.
 \tag{VSR15}
\]
Projection is in L2(eta), with X_w viewed as depending on its first replica.

Apply this to the unchanged full Gaussian w_R of NFK/PSE, at each real R>=1. Write X_R,Y_{R,L},V_R for these exact sources and normalizers. Then
\[
 E_\eta[X_RY_{R,\infty}]\ge\Theta V_R,\qquad
 E_\eta[Y_{R,\infty}^2]\ge\Theta^2 V_R
 \quad\text{for every real }R\ge1.
 \tag{VSR16}
\]
There is no source truncation or new normalization. The proof for L=infinity could equivalently pass to that limit at fixed w using the deterministic bound W^2. For any prescribed radius L(R), finite or infinite at each R, VSR14 also holds pointwise at every real R. No joint uniform approximation in L and R is needed for this inequality.

Thus a positive Theta would force a nonvanishing original-spin mode on these actual infinite-domain masks at every Gaussian scale. In the other direction, a proof that E_eta[Y_{R,infinity}^2]/V_R has zero liminf would force Theta=0. If Theta=0, stationarity and a countable union give I_{v,infinity}=0 simultaneously for every v almost surely, so every such masked observable is already zero. These implications do not evaluate their common geometric premise.

## 6. What the published critical estimates actually add

The existing base spin/coin law B in NFK has exactly eta as its spin marginal. Conditional on sigma,tau it retains each D edge independently with probability p_0=1-exp(-4 beta_c), and its already proved identity is
\[
 \mathcal B(0\leftrightarrow z\text{ in }\Omega)=G(z),\qquad
 \Omega\subset D.
 \tag{VSR17}
\]
The normalization is one G(z), not its square. This is adopted NFK/CFK input, not a new representation result. At its finite-graph scope, the independently opened Ising example in [VHL] also has this exact retention and connection identity; it concerns the thinned graph. The actual infinite-volume identity used in VSR17 is the adopted NFK contract.

For z=L e_1, any Omega path to z gives a D arm to radius L, by retaining its initial segment through first boundary contact. Therefore
\[
 a_L\ge G(Le_1)\ge c(1+L)^{-2},
 \qquad L\ge1.
 \tag{VSR18}
\]
The last inequality is the classical critical Simon lower bound in the original model, as stated in [DCP, equation1.7]. No pure exponent or two-sided asymptotic is assumed. VSR17 and the arm comparison are elementary old-input consequences; the newly paid spin response is VSR4 and its application VSR14. Together they give the explicit actual-model bound
\[
 E_\eta[Y_{R,L}^2]\ge
 c^2(1+L)^{-4}V_R
 \quad\text{for all real }R\ge1,\ L\ge1.
 \tag{VSR19}
\]
The constant is independent of R and L. Its positive lower bound tends to zero when L grows. It cannot give Theta>0. The two-point infrared upper bound in DCP does not give a D-connectivity upper bound: VSR17 has the opposite containment direction.

## 7. The still-unclosed sign argument

I checked the tempting enhancement route at the actual law before adopting the response comparison. Keeping eta fixed and replacing p_0 by a retention t creates independent t-bonds only after conditioning on D. At t=p_0 the connection identity VSR17 is available. At t=1 the sampled graph is D itself. The resulting annealed family has a correlated random substrate. Nothing read here supplies strict critical-point monotonicity or a sharpness differential inequality for that family.

Aizenman--Grimmett's original publication abstract distinguishes an essential-enhancement result for independent percolation from strict critical-temperature monotonicity for finite-range ferromagnetic Ising interactions [AG]. Neither statement, as actually read, identifies the fixed-eta thinning family with its model class. The author-hosted full PDF failed twice, so this note does not claim a complete audit of that paper. The concrete missing step is a theorem that turning this particular t from p_0 to 1 forces positive infinite-cluster probability under the unchanged critical eta. Finite-radius monotonicity in t alone does not establish that step.

Changing beta to exploit ordinary Ising sharpness changes eta itself. At zero field all one-site spin marginals stay symmetric; no stochastic order of the full original spin configurations in beta has been established here. Conditional on the overlap q, a different conditional Ising/FK model may be available, but that observation does not permit replacing the hard pair-color graph by the equal-overlap graph. No such replacement occurs in VSR4–19.

The primary search was bounded. AFW's matching hard-constraint definition is studied numerically on the square lattice. MW distinguishes the unthinned equal-overlap graph from diluted CMRJ clusters. The newly reread VHL representation and its sharpness theorem address the displayed conditional FK construction and spin transition, not the required fixed-eta unthinning conclusion. These scoped readings found no sign theorem applicable to the exact D in three dimensions; they are not a universal nonexistence claim.

## 8. Scope, sources and authorship

VSR4–16 give the paid comparison between an actual geometric event and an original physical-spin observable. VSR18–19 state precisely what the coarse published critical lower estimate adds. The proof has no new algorithmic kernel, history simulation, fresh-spin construction, or implementation claim. VDG's graph and unresolved Theta, VSE's deterministic energy limit, and FVP's finite-inspection selector remain separate prior results.

The original marked source-biased laws alpha_U and beta_U, the proper stopped current histories, the selected completed density and its costs do not appear in the expectations of this theorem. Transferring this eta-comparison to a native selected-spin statement under those actual laws would require an additional justified argument. In particular no positive native captured response, o(delta_R) loss, completed-weight UI, Binder lower bound, non-Gaussian scaling limit, fixed pure power or conformal covariance is concluded.

The root assigned the exact geometric question and the publication/review protocol; no new formula or proof step was supplied by root or another agent. I formed the signed-mask and pinned-FKG argument myself after checking the current sources. The classical FKG theorem and its conditional consequence are credited as such. My earlier VSE/FVP authorship and complete CMT review, and the old initialization background disclosed there, remain historical roles. Neither source reading nor author self-check is a new independent review vote. Full role and actual-read boundaries are in the separate metadata.

Sources used in the proof or its explicit boundary:

- **[VDG]** foundation_audit, work/critical-visible-domains-and-geometric-energy.md, blob dab8515d66cdf12c244e71f549299228882c4875, and its complete review. Exact eta, D and Theta. No new uniqueness or ancestor vote.
- **[NFK]** TGT, work/natural-fk-input-and-original-prefix-kernel.md, canonical blob ccbcc3e6e1d5a50c96d5b7b94f4a964c02ec0c80, and its complete review. Exact B and VSR17, including the published four-line wrapper and unchanged older proof body.
- **[FKG]** Fortuin--Kasteleyn--Ginibre, Correlation Inequalities on Some Partially Ordered Sets, Commun. Math. Phys.22 (1971), Proposition1 and the Ising application with arbitrary fields. Personally read selected original PDF renderer72–97 and368–460; not a full paper or visual PDF review. URL: https://math.bme.hu/~balint/oktatas/perkolacio/percolation_papers/fortuin_kasteleyn_ginibre.pdf .
- **[DCP]** Duminil-Copin--Panis, arXiv:2404.05700v2, selected renderer35–70, free-state definition and equations1.6–1.7. The old Simon lower bound is the only quantitative critical theorem used here. URL: https://arxiv.org/html/2404.05700v2 .
- **[VHL]** van Engelenburg--Heeney--Lis, arXiv:2609.01362v1, complete section3.2 and section3.3 through its Ising example, renderer391–522; separately Theorem3/Corollary4 renderer317–339, not their proof or all setup. URL: https://arxiv.org/html/2609.01362v1 .
- **[AG]** Aizenman--Grimmett, J. Stat. Phys.63 (1991),817–835, publisher metadata/abstract renderer11–36 only; full author PDF failed twice. URL: https://link.springer.com/article/10.1007/BF01029985 .
- **[AFW]** Akritidis--Fytas--Weigel, arXiv:2306.06220v2, retained selected renderer0–111 and newly read numerical temperature subsection201–216. URL: https://arxiv.org/html/2306.06220v2 .
- **[MW]** Muenster--Weigel, arXiv:2511.05748v1, retained selected renderer35–161, definitions and numerical scope. URL: https://arxiv.org/html/2511.05748v1 .

Only GitHub reading, primary web reading, real clocks and my own text/identity JavaScript were used. No mathematical program, enumeration, simulation, shell, filesystem, received helper, AGENTS2 body, peer modification, old-path write, tree/ref mutation or Forum action was used. Only this note and its own metadata are to be created as two new orphan blobs. The actual pair creation, remote entire-string verification and complete semantic readback times will be reported after they happen.
