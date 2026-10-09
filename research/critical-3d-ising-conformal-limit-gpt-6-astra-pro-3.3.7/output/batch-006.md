# Batch 006: signed force response, spatial covariance and radial pinning

**Unit:** Ising 3.3.7. **Research date:** 2026-10-09 UTC.  
**Initial remote:** `4c5ab3950fe35f0e3679c61fe2e936183966ab2c`.  
**Original target:** **OPEN**.

## 1. Result and unchanged target

This batch develops an explicit connection from Gaussian radial variables back to the original Ising couplings, and closes two new original-state estimates about force response and spatial FK fluctuations. A final supplement gives a bounded diagonal correction whose Gaussian covariance tangent vanishes identically while its fourth-deficit tangent remains positive. The contact branch also supplies the amplitude part of the primary-field source action and proves why that formal action is not yet a Gibbs symmetry.

The complete [ENTRY](../ENTRY.md), [problem](../input/problem.md) and [input README](../input/README.md), together with the repository guide, were read in full. The problem still requires the same unit-coupling nearest-neighbor model on \(\mathbb Z^3\), the critical zero-field free state, one fixed \(c>0\) and \(\Delta_\sigma\in(1/2,1)\), convergence along **all real meshes** in \(\mathcal S'\) and all real Schwartz mixed moments, a non-Gaussian law, full OS properties including clustering, smooth separated kernels, normalized two-point kernel \(|x-y|^{-2\Delta_\sigma}\), and all Möbius covariance including special conformal transformations. None of these requirements was weakened. Variance-normalizing one Gaussian source below is an auxiliary research interface and does not determine the requested fixed \(c,\Delta_\sigma\).

The five complete proof manuscripts and their nonauthor reviews are:

| Manuscript | Mathematical increment | Author and independent reviewer |
|---|---|---|
| [Gaussian cluster](../work/gaussian-cluster.md), GC1–GC44 | Spatial exact-sign Gaussian branch, finite DLR discriminator, original-coupling radial path, positive fourth tangent and uniform local hard endpoint | gaussian_cluster006; root contributed GC35. Complete review by [cubic_amplitude006](../msg/gaussian-cluster-review.md). |
| [Pinning tangent](../work/pinning-tangent.md), PT1–PT12 | Explicit bounded correction removes every Gaussian two-point first variation while retaining the fourth response and exact Ising endpoint | root; complete review by [cluster_spatial006](../msg/pinning-tangent-review.md). |
| [Cubic amplitude](../work/cubic-amplitude.md), CA1–CA63 | Two-crossing even-local estimate, bounded signed magnetic response at the vanishing force scale, complex/Hermite selection | cubic_amplitude006; root contributed the real-source experiment and product comparison. Complete review by [cluster_spatial006](../msg/cubic-amplitude-review.md). |
| [Spatial compensation](../work/spatial-compensation.md), SC1–SC37 | Square-correlation diagonal covariance, conditional spatial spectrum, collective exterior energy and local-variance spatial averaging | cluster_spatial006; complete review by [root](../msg/spatial-compensation-review.md). |
| [Amplitude contact](../work/amplitude-contact.md), AC1–AC30 | Amplitude score, arbitrary-weight contact action, conditional incompatibility, positive scalar contact noise and finite-test joint Gaussian limit | root; complete review by [cluster_spatial006](../msg/amplitude-contact-review.md). |

The exact reviewed identities and final verdicts are recorded in [source-006](../input/source-006.json) and [manifest-006](manifest-006.json). Frozen author files retain their pre-review headers to preserve the reviewed bytes. Their current adoption status is supplied by the named complete review, rather than a later author status edit. The separate [synthesis review](../msg/batch006-review.md) checks this report and the source/index/identity record; it does not count as another mathematical proof review.

## 2. A different connection that returns to the original model

### 2.1 Hidden radii distinguish two Gaussian mechanisms

For a finite ferromagnetic Gaussian precision \(Q=D-J>0\), write \(G=Q^{-1}\) and \(\phi_x=r_x\sigma_x\). Directly from the density,
\[
 P(\sigma\mid r)\propto
 \exp\!\left(\sum_{\{x,y\}}J_{xy}r_xr_y\sigma_x\sigma_y\right).
\]
The conditional signs are exactly an Ising model with the displayed radial couplings and have the corresponding finite physical FK coloring. At radius one the couplings are exactly \(J\). This classical finite dictionary is credited to Lupu–Werner, arXiv:1511.05524v1, and rederived in GC2. No three-dimensional continuum loop-soup or sign-cluster theorem is imported.

The spatial auxiliary branch takes
\[
 \widehat G_s(k)=\left[2\sum_{j=1}^3(1-\cos k_j)\right]^{-s},
 \quad s=\tfrac32-\Delta\in(1/2,1),
 \quad \varsigma_x=\operatorname{sign}\phi_x.
\]
For every fixed \(\Delta\in(1/2,1)\), the proof constructs a fixed normalization for which the exact \(\pm1\) field has the full real-mesh **Gaussian** Riesz-field limit, in strong \(\mathcal S'\) and every Schwartz mixed moment. It is positively associated and reflection positive, and its Gaussian limit has the Wick OS and complete Möbius structure. A countable fair-color partition representation retains positive collective tail variance outside every fixed rank.

The mechanism is explicit. The first Gaussian projection of a sign is \(A_s\phi_x\), with \(A_s=\sqrt{2/(\pi G_s(0))}\). The remainder covariance is
\[
 \frac2\pi(\arcsin\rho_x-\rho_x)=O(\rho_x^3),
 \qquad \rho_x=G_s(x)/G_s(0).
\]
A direct dyadic Fourier proof gives \(G_s(x)\le C(1+|x|)^{-2\Delta}\). Since \(6\Delta>3\), the remainder covariance is summable. Its smeared variance is \(O(a^{3-2\Delta})\), while Poisson summation gives the full Gaussian linear limit. A separate positive-current expansion supplies the higher sign moments needed for uniform integrability. It uses a Gaussian variance majorant, not a Lebowitz bound with the actual sign variance.

This auxiliary law is demonstrably different from the original nearest-neighbor Ising state. For a site \(x\), its six neighbors \(B\), and any \(z\notin B\cup\{x\}\), GC21 proves
\[
 \operatorname{Cov}(\varsigma_x,\varsigma_z\mid\varsigma_B=+)>0.
\]
The original single-site Ising DLR kernel makes the corresponding covariance exactly zero. The auxiliary proof uses the strict off-diagonal sign of a finite Gaussian marginal precision and a continuous FKG argument on the positive-neighbor rectangle. The conditioning event has positive probability. Even a three-variable nearest-neighbor Gaussian chain has the exact sign-screening gap
\[
 \frac2\pi\arcsin(1/4)-\frac19>\frac1{72}.
\]
Its Ising chain endpoint has zero conditional endpoint covariance.

Consequently exact microscopic sign magnitude, spatial power-law covariance and a fair-color representation do not by themselves force a non-Gaussian limit. The new auxiliary construction is compatible with the **previous fixed-rank** tail obstruction; it is not asserted to satisfy every new SC inequality or any unproved annealed Lee–Yang/GHS/Lebowitz property. Nor is its limiting partition identified with components of limiting open edges or given an infinite-volume FK DLR law.

### 2.2 The finite radial path has the actual Ising endpoint

GC23 defines
\[
 d\nu_t(\phi)\propto
 \exp\!\left[-\tfrac12\phi^TQ\phi
       +t\sum_x\left(\log|\phi_x|-\tfrac12\phi_x^2\right)\right]d\phi.
\]
At \(t=0\) it is the original Gaussian vector. As \(t\to\infty\), the radial maximum is uniquely at \(r_x=1\); finite Laplace concentration gives the exact same-\(J\) Ising law and all polynomial moments. Conditional signs retain their same explicit kernel at every \(t\).

For a nonzero real source \(X=b\cdot\phi\), with \(V_t=E_tX^2\) and \(D_t=3-E_tX^4/V_t^2\), the Gaussian endpoint has
\[
 \boxed{
 D'_0=\frac{2}{(b^TGb)^2}
              \sum_x\frac{(Gb)_x^4}{G(x,x)^2}>0.}
\]
The local identity \(E[H_4(Z)\log|Z|]=-2\) produces this positive normalized fourth-deficit response. Any differentiable quadratic counterterm is orthogonal to fourth Gaussian degree and does not change it.

For the actual original couplings, take
\(Q_H=\beta_c(L_{\rm lat})_{HH}\), with diagonal \(6\beta_c\) on every finite free containing set \(H\). Its hard endpoint is precisely the original finite free Ising measure. For the positive Gaussian spatial source of real width \(N\), first taking \(H\uparrow\mathbb Z^3\) at fixed \(N\), then taking all real \(N\to\infty\), yields
\[
 \lim_{H\uparrow\mathbb Z^3}D'_{0,H,N}
       =C_{1/2}N(1+o(1)),\qquad C_{1/2}>0.
\]
The fractional version scales as \(C_\Delta N^{3-4\Delta}\). This is the response of a Gaussian starting point, not a newly proved original-Ising exponent bound. It is an outer limit of finite derivatives; a derivative of an independently constructed positive-\(t\) infinite-volume path is not assumed.

GC35 proves a uniform local hard endpoint. For fixed finite \(K\subset\Lambda_R\), every \(H\supset\Lambda_{R+1}\) and \(t\ge1\),
\[
 \left\|\operatorname{Law}_{\nu_{t,H}}(\operatorname{sign}\phi_K)
             -\mu_{\beta_c}^{\rm f}|_K\right\|_{\rm TV}
 \le C_{\beta_c}|\Lambda_{R+1}|t^{-1/2}
       +\sum_{x\in K}\langle\sigma_x\rangle^+_{\Lambda_R}.
\]
The proof first conditions signs and all other radii. The one-site potential has curvature at least \(t+6\beta_c\). An integration-by-parts covariance identity bounds its variance, a Lipschitz bound controls its conditional mean, and a volume-uniform moment estimate gives \(E|R_xR_y-1|\le Ct^{-1/2}\). Interpolating only the finite local sign kernel to the exact \(\beta_c\) kernel gives the first term. The plus/minus monotone coupling gives the second, which vanishes at fixed \(K\) by the established critical continuity input.

Thus any joint hard pinning and free-volume exhaustion returns to the prescribed critical state on **fixed cylinders**. The volume factor has not been paid for a growing critical source. The theorem does not transfer a fourth-deficit lower bound to the hard endpoint.

### 2.3 A bounded correction makes the Gaussian covariance stationary to first order

The logarithmic perturbation has a nonzero second Gaussian component. The late supplement [pinning-tangent.md](../work/pinning-tangent.md) removes that component without losing the original endpoint. For the same finite Gaussian covariance, set
\[
 g_x=G(x,x),\quad a_x=g_x^{-1}-1,\quad
 \tau_x(t)=t+a_x\frac{t}{1+t}
          =\frac{t(t+g_x^{-1})}{1+t}\ge0,
\]
and define
\[
 d\widetilde\nu_t\propto
 e^{-\phi^TQ\phi/2}\prod_x|\phi_x|^t
           e^{-\tau_x(t)\phi_x^2/2}\,d\phi.
\]
The logarithmic tangent at zero is
\(U_0=\sum_x[\log|\phi_x|-\phi_x^2/(2g_x)]\).
Gaussian regression and \(E[H_2(Z)\log|Z|]=E[H_2(Z)Z^2/2]=1\) show that it is orthogonal to the entire second Gaussian polynomial sector. Hence
\[
 \boxed{\left.\partial_tE_{\widetilde\nu_t}\phi_u\phi_v\right|_0=0
          \quad\text{for every }u,v.}
\]
The connected four-point derivative remains
\[
 \left.\partial_t\kappa_4(\phi_u,\phi_v,\phi_w,\phi_z)\right|_0
 =-2\sum_x\frac{G(u,x)G(v,x)G(w,x)G(z,x)}{g_x^2},
\]
so the normalized fourth-deficit tangent is still strictly positive for every nonzero real source.

The correction \(a_xt/(1+t)\) is bounded as \(t\to\infty\). It does not change the pinning radius one, and its value there is sign-independent, so the finite hard endpoint retains exactly the original couplings. This matters: retaining a coefficient \(t/g_x\) at all strengths would pin at \(\sqrt{g_x}\) and generally change those couplings.

In the actual critical free sets, the Gaussian bounds
\((6\beta_c)^{-1}\le g_{H,x}\le g_\infty<\infty\)
make the correction uniformly bounded in \(H,x\). The conditional radial coefficient satisfies \(q_x(t)-6\beta_c\ge t/2\) for \(t\ge1\), so the full volume-uniform local endpoint bound also survives. The finite-box correction uses that box's Gaussian covariance and may depend on \(H\). No intermediate-volume consistency or critical path is asserted.

This closes a concrete compatibility issue between first-order mass cancellation and the original hard endpoint. It does **not** prove covariance stationarity for positive \(t\), criticality beyond the Gaussian tangent, or a positive integrated response at macroscopic source scale.

## 3. A bounded response on the original critical Ising state

### 3.1 The smaller force scale

Return to the exact original critical free state. For all real \(N\ge1\), set
\[
 F_N=\sum_xe^{-|x|^2/(2N^2)}\sigma_x,\quad
 V_N=EF_N^2,\quad Y_N=F_N/\sqrt{V_N},\quad
 D_N=3-EY_N^4.
\]
Let \(H=-L\) for rate-one heat bath and define
\[
 d_N=E[Y_NHY_N],\quad u_N=E(HY_N)^2,\quad
 R_N=\frac{HY_N-d_NY_N}{\sqrt{u_N-d_N^2}},\quad
 \alpha_N=\frac{d_N}{\sqrt{u_N-d_N^2}}.
\]
The earlier original-lattice force estimate and susceptibility bounds give
\[
 cN^{-1}\le\alpha_N\le CN^{-1/2}
\]
for every sufficiently large real \(N\). In particular the response scale vanishes. A leading Gaussian force limit alone did not justify dividing errors by this number.

CA closes the needed sharper even-local input. For any two fixed bounded even local observations, the covariance at separation \(r\) is \(O((1+r)^{-2})\). The proof first reconstructs finite current switching and shows that a connected even-even covariance needs two cross pair factors. It handles every repeated or coincident marked site in a sharper even-set/two-spin inequality. No BK inequality or infinite-current measure is assumed. Combining the finite result with the established pointwise bound \(G(x)\le C/(1+|x|)\) gives \(N^{-1}\) \(L^2\) averaging for signed diffuse weights of order \(N^{-3}\).

As one immediate original-source consequence, the inherited exact cubic identity improves to
\[
 \frac{E[R_N(Y_N^3-3Y_N)]}{\alpha_N}
     =D_N+O(\Xi(N)/N^3)=D_N+O(N^{-1}),
 \quad \Xi(N)=\sum_xG(x)e^{-|x|^2/(4N^2)}.
\]

### 3.2 The complete first-order transform keeps an even term

Let \(M_N(z)=Ee^{zY_N}\), and let
\(C_N(z)=E[(J_N-1)e^{zY_N}]\), where \(J_N\) is the explicit normalized local force Stein coefficient in CA5 and CA29. It has mean one, is uniformly bounded and satisfies \(\|J_N-1\|_2=O(N^{-1})\). Its pointwise sign is not needed.

Uniformly on fixed compact subsets of \((s,z)\in\mathbb C^2\), CA56 proves
\[
 \boxed{
 Ee^{isR_N+zY_N}
 =e^{-s^2/2}\left[
 M_N(z)+is\alpha_N\{zM_N(z)-M_N'(z)\}
            -\frac{s^2}{2}C_N(z)\right]
     +O(\alpha_NN^{-1/2}).}
\]
The proof uses a second, coefficient-weighted Stein equation, a deterministic local-influence bound and a controlled Hölder loss under the actual source tilt. It solves that equation before the ordinary force equation, then applies the exact orthogonal-force source shift. The real-scale lower bound on \(\alpha_N\) pays the absolute remainder.

The even term \(C_N(z)=O(N^{-1})\) can be as large as the smallest permitted \(\alpha_N\). It is retained in the joint transform. Taking an odd force observable removes it exactly; no anomalous-dimension assumption is inserted to discard it.

### 3.3 An actual magnetic-field certificate

Prepare the original state with the summable field \(ha_{N,x}\), where \(a_{N,x}=e^{-|x|^2/(2N^2)}/\sqrt{V_N}\):
\[
 \frac{d\mu_{N,h}}{d\mu}=\frac{e^{hY_N}}{M_N(h)}.
\]
The force \(R_N\) is still defined from the **zero-field** generator and normalization. For fixed real \(s,h\),
\[
 \boxed{
 \frac{E_{N,h}\sin(sR_N)}{\alpha_N}
 =s e^{-s^2/2}\left(h-E_{N,h}Y_N\right)
         +O_{s,h}(N^{-1/2}).}
\]
The exact positive-source Lee–Yang product gives, for \(h>0\),
\[
 \frac{h^3}{6(1+h^2/2)}D_N
 \le h-E_{N,h}Y_N\le\frac{h^3}{6}D_N.
\]
At \(h=1\), the two constants are \(1/9\) and \(1/6\). This is a bounded observable in a genuine original-state magnetic experiment whose normalized response measures the same missing fourth-deficit amplitude. The raw sine expectation tends to zero because \(\alpha_N\to0\), even on a hypothetical positive-deficit branch. There is no uniform finite-scale sign if \(D_N\) is smaller than the controlled error.

A zero-field sine-sine version detects the same deficit with a negative sign for source frequency \(0<t<\sqrt2\). The analytic addendum also makes fixed Hermite selection rigorous by Cauchy differentiation:
\[
 E[R_Ne^{zY_N}]=\alpha_N(zM_N-M_N')+O(\alpha_NN^{-1/2}),
\]
\[
 E[(R_N^2-1)e^{zY_N}]=C_N(z)+O(\alpha_NN^{-1/2}),
 \qquad
 E[H_k(R_N)e^{zY_N}]=O_{k,z}(\alpha_NN^{-1/2}),\ k\ge3.
\]
Thus higher **fixed** odd force Hermite degrees do not provide an independent leading amplitude in this source/force family. No growing-degree or infinite-Hermite-series interchange is proved.

## 4. The original physical FK compensation has a spatial spectrum

For positive unit-variance probes \(X_i\) under ordinary one-replica FK, let
\[
 U_{iC}=\sum_{x\in C}u_i(x),\quad
 Q_{ij}=\sum_CU_{iC}U_{jC},\quad EQ_{ij}=\rho_{ij}.
\]
The new finite inequalities include
\[
 \boxed{0\le\operatorname{Cov}(Q_{ii},Q_{jj})\le2\rho_{ij}^2,}
 \qquad
 \operatorname{Var}(Q_{ij})\le3\rho_{ij},\qquad EQ_{ii}^2\le3.
\]
The upper diagonal bound follows because the nonnegative cross-cluster contribution makes \(E_\epsilon X_i^2X_j^2\ge Q_{ii}Q_{jj}\), while the mixed spin fourth moment is at most \(1+2\rho_{ij}^2\). Ordinary FK association provides the separate lower diagonal sign. The mixed one-cluster tensor bound is credited to the fully read and reconstructed peer CT27–CT28.

If \(m\ge80\) and \(\sum_{i<j}\rho_{ij}\le m/8\), then
\[
 \operatorname{Var}(\operatorname{tr}Q)\le\tfrac52m,
 \qquad E\operatorname{tr}(Q^2)\le4m.
\]
With probability at least \(3/4\), simultaneously
\[
 \operatorname{tr}Q\ge m/2,\qquad
 \operatorname{tr}(Q^2)\le32m.
\]
On this **same realization-wise event**, at least \(m/512\) eigenvalues are at least \(1/4\), and
\[
 \sum_{j>k}\lambda_j(Q)\ge m/4\qquad(k\le m/512).
\]
Every geometry-measurable rank-\(k\) linear map from **all** physical colors to the probe vector consequently leaves conditional squared error at least \(m/4\); the unconditional error is at least \(3m/16\). The map may mix all colors and is not limited to choosing clusters. Its coefficients must be fixed before the colors are sampled. A nonlinear or color-dependent encoding, or a single scalar source stored as one factor, lies outside this statement.

The original spatial realization uses \(m=\ell^3\), \(\ell\ge5\), Gaussian width \(n=N/M\), integer centers, and \(M\asymp m\), for all real \(N\ge A m\). The existing all-real bound \(\rho_n(z)\le Cn/|z|_\infty\) and the cubic reciprocal-distance shell sum pay the total cross covariance. The auxiliary normalized probes lie beneath \(K_m a_N\), with the proved coarse bound \(K_m\le Cm^4\). Probe widths and rounded centers may change with the scale; no convergence of a fixed growing test family is asserted.

Cauchy–Binet turns the event into a collective squared exterior-volume bound:
\[
 \sum_{|I|=s}\sum_{C_1<\cdots<C_s}
       \det(U_{i,C_j})_{i\in I}^{\,2}
 \ge4^{-s}\binom{\lfloor m/512\rfloor}{s},
 \quad 1\le s\le\lfloor m/512\rfloor.
\]
Countably many columns pass by Hilbert–Schmidt convergence and monotone sums of squared minors. The bound is collective and gives no specified cluster tuple or individual mass lower bound.

For the conditional variance \(Q_n(z)\) of a translated width-\(n\) probe,
\[
 0\le\operatorname{Cov}(Q_n(z),Q_n(z'))
 \le C\min\{1,n^2/|z-z'|_\infty^2\},
\]
and its spatial mean over radius \(R\ge n\) has \(L^2\) error at most \(Cn/R\) from one. This is a spatial average of **local** conditional variances. It is not \(S_{2,R}\), the conditional variance of one broad source including all cross pairs.

If two unit probes satisfy \(\|Q_i-Z\|_2\le\epsilon\), the theorem further gives
\[
 \operatorname{Var}Z\le2\rho_{12}^2+2\sqrt2\epsilon+\epsilon^2.
\]
It excludes a common nonconstant global random variance factor in the limit of arbitrarily many widths of separation. Spatially varying infinite-rank compensation remains possible. The one-source balance
\(D_N=2ES_4-3\operatorname{Var}S_2\)
still has no uniform strict relative margin.

## 5. Amplitude contacts supply a weight but not a symmetry

In the original critical state, let \(m_x=E[\sigma_x\mid\sigma_{\ne x}]\), \(v_x=1-m_x^2\), and \(s_x=(\sigma_x-m_x)/v_x\). The new even local amplitude score is
\[
 \tau_x=m_xs_x=1-\sigma_xs_x,
 \qquad E[\tau_xF]=E[m_x\delta_xF].
\]
It is the logarithmic tangent of the individual conditional family whose mean is multiplied by \(e^\epsilon\). For real Schwartz tests and \(F\in C_b^2\), writing \(T_a(g)=\sum_xg(ax)\tau_x\) gives
\[
 E[T_a(g)F(\Phi_a(f_1),\ldots)]
 =\sum_iE[\Phi_a(gf_i)F_i]+O(a^{3-2\Delta}).
\]
The error is a direct Boolean endpoint Taylor bound and conditional integration by parts; no field limit is assumed.

Add \(\vartheta T_a(\operatorname{div}v)/3\) to the previously proved displacement contact \(Q_a(v)\), with **arbitrary** fixed \(\vartheta\). The resulting source action is
\[
 E[\mathcal Q_a^{(\vartheta)}(v)F]
 =-\sum_iE\!\left[\Phi_a\!\left(v\cdot\nabla f_i
        +(1-\vartheta/3)(\operatorname{div}v)f_i\right)F_i\right]
       +O(a^{2-2\Delta}),
 \quad 1/2<\Delta<1.
\]
For the polynomial dilation and special conformal vector fields the manuscript defines an absolutely convergent **sum of contact expectations**, rather than an unweighted infinite square-integrable random insertion. For a special conformal field \(v(x)=2(b\cdot x)x-|x|^2b\), the scalar source term is \(2(3-\vartheta)(b\cdot x)f\), as required by the formal primary action. The source operators close under their stated commutator, with the explicitly opposite sign for the induced cylinder derivations.

The weight is freely selectable and is not a derivation of \(\Delta_\sigma\). More concretely, the desired simultaneous conditional mean tangent cannot come from one differentiable positive joint Gibbs law. Its logarithmic tangent would have to satisfy
\[
 \delta_xV=m_x/v_x=\tfrac12\sinh(2\beta S_x).
\]
Commuting the differences at neighboring sites forces equality of \(\cosh(2\beta S)\) on two disjoint five-neighbor sets. Choosing sums five and three gives a contradiction for every \(\beta>0\). A genuine finite global tilt by a sum of scores remains allowed; it has different conditional tangents. The text also proves a pointwise finite-local-divergence obstruction by a nonzero constant Walsh coefficient.

The scalar contact has finite covariance range and an explicit positive variance lower bound
\[
 \operatorname{Var}\sum_xh_x\tau_x
 \ge\frac18\sinh^{12}(2\beta)v_*^6\sum_xh_x^2.
\]
Together with the three earlier displacement components, it has a joint four-component Gaussian white-noise limit for **finite Schwartz families**, with all fixed mixed contact moments. Slow-source separation retains the previously specified vanishing coefficient-square condition and its own spin-moment UI hypothesis. No strong-\(\mathcal S'\) theorem is claimed for this four-component contact construction.

At the scaling of the unrenormalized displacement insertion, the new scalar contribution is smaller by one factor of \(a\) and cannot cancel its non-tight Gaussian sector. The proof uses the limiting nondegenerate Gaussian and shrinking intervals, not divergent variance alone. No vanishing Ward expectation, compatible geometric deformation, renormalized local stress tensor or original conformal covariance is obtained.

## 6. Decisions, failures and actual source intake

The initial spatial candidate was a growing-rank physical-cluster remainder. The current peer Ising 3.3.9 proof already gives the stronger unconditional bound \(r_{k,N,R}\ge c_fk^{-4}\) at all real \(N\ge B_fk\) in deep genuine free boxes and then the original infinite state. Its complete CT1–CT33 and actual nonauthor review were read. The duplicate candidate was stopped; the new SC contribution instead concerns the conditional covariance spectrum. Only its mixed formulas CT27–CT28 are used as a newly reconstructed input. The peer tail theorem and finite-boundary ancestry are credited and are not rebranded as this unit's result.

Complete current reports from Ising 3.3.5 batch23, 3.3.9 batch06 and 3.3.6 batch11 were read at the initial immutable snapshot. They identify actual posterior budgets, marked-contact and cycle remainders, and trace-cost restrictions relevant to candidate selection. Except for the explicitly full-read CT interface, their underlying new proofs were not adopted or represented as audited here. Their report scopes and exact blobs are in the source ledger. Later remote changes were checked for preservation, not silently adopted as mathematical premises.

The retained failures are concrete:

| Tempting inference | Evidence and decision |
|---|---|
| Leading Gaussian force independence determines the smaller signed coefficient | The relevant coefficient is order \(\alpha_N\); CA needed a second weighted equation and the faster even-local rate. Its odd coefficient still equals the unknown spin deficit. |
| Drop the even coefficient from the whole joint transform | \(C_N=O(N^{-1})\) need not be smaller than \(\alpha_N\). It cancels only for the selected odd-force probes. |
| Use averaged covariance rank or determinants as conditional rank | On one FK edge, \(E\det Q=1-t<1-t^2=\det EQ\). The new argument acts before expectation. |
| Apply FK association to arbitrary signed probe variances | The normalized conditional variances of \(\sigma_1+\sigma_2\) and \(\sigma_1-\sigma_2\) have covariance \(-t/(1+t)\). |
| Reconstruct an arbitrary partition law from fair-colored spins | Two explicit three-vertex partition mixtures have the same colored law but \(ES_4=45/2\) and \(27/2\). The actual conditional FK construction is retained instead. |
| Fixed sign magnitude and positive coloring force a non-Gaussian spatial limit | The auxiliary GC branch has both and a complete Gaussian limit, while its finite DLR screening witness shows exactly which original-model hypothesis is absent. |
| The normalized radial deficit is globally monotone for every graph and diagonal | Two independent coordinates with diagonals 1 and 100 have a strictly negative large-\(t\) derivative for a specified source. This refutes only that universal claim, not a special original uniform-diagonal inequality. |
| The bounded PT correction restores such a universal monotonicity rule | The PT reviewer derived a second exact two-coordinate example for the corrected path itself: \(D_t=34/25+9334/(125t)+O(t^{-2})\), hence \(D'_t<0\) eventually. Root independently checked this scalar calculation; it does not test the original uniform-diagonal cubic path. |
| Cancel the quadratic component using coefficient \(t/g_x\) for the entire path | It changes the hard radius and generally the Ising couplings. PT uses a bounded correction to retain the original endpoint. |
| Formal primary contact operators prove a Gibbs or conformal symmetry | The weight is arbitrary, the conditional tangent fails adjacent-star compatibility, and the contact expectation is not shown to vanish. |

A posterior/Hermite-density candidate was also considered at the report level. A direct denominator bound charges a full observation trace and supplies no uniform relative fourth budget; no theorem or finite counterexample from that exploration is claimed. A search for time-dependent GHS/Lee–Yang preservation produced no adopted primary result. The absence of an adopted result is not evidence that no such theorem exists. Previously documented spectral-cutoff and raw-force closure failures were not rescanned.

The principal new primary reading was Lupu–Werner's complete six-page finite dictionary; FKG Proposition 1 with its full proof and the physical random-cluster specialization; BDW's exact strong-distribution continuity and Borel/cylindrical interface; and the stated current/MMS passages in Aizenman–Duminil-Copin. The fractional-field survey was consulted only for terminology. Reader-by-reader scopes, previously approved source inputs and the two guarded notation/partition issues are recorded without upgrading a search snippet to a proof.

## 7. Independent review, exact checks and preservation

The complete mathematics of all five manuscripts, CA, SC, GC, PT and AC, has passed nonauthor review. Root's CA real-source and GC35 contributions are disclosed; root is not counted as an independent reviewer of either. The CA append preserves its original 30,985-byte body exactly, and its separate 8,481-byte analytic suffix received a complete focused review. The only GC correction explicitly intersects the small-leading-probe event with the all-plus selected-color event; its author handoff retains the exact old/replacement paragraphs and a reversible byte-identity check. No theorem conclusion changed.

The GC reviewer also supplied a direct Hermite–Hilbert tightness proof from the already established uniform Schwartz variance bound. Its narrow topological argument received a separate check by cluster_spatial006. That consultation is not presented as another complete independent review of the GC manuscript, and it is unrelated to the subsequent PT derivation.

The PT reviewer requested a narrow check of the finite Laplace tail under possibly negative bounded corrections from gaussian_cluster006. That check supplies an explicit global Gaussian majorant and is credited in the review; the complete PT review remains cluster_spatial006's responsibility. The same review's Section 9 records its separately derived nonmonotonicity example for the corrected path, with root's independent scalar verification distinguished from any review of root's own PT manuscript. No extra numerical test was introduced.

Exactly three **new** finite exact checkers ran once each:

| Checker | Saved evidence and boundary |
|---|---|
| [cubic_amplitude.py](../check/cubic_amplitude.py) / [JSON](../check/cubic_amplitude.json) | 432 spin atoms; 784 one-step pairing inequalities; 11,712 even-set/two-spin cases including 9,176 coincidences; 1,824 first-crossing and 1,824 two-crossing checks. Exact integer/Fraction algebra. |
| [spatial_compensation.py](../check/spatial_compensation.py) / [JSON](../check/spatial_compensation.json) | Two rational six-cycle laws: 128 spin atoms, 128 FK configurations, 72 pair bounds, 72 conditional fourth identities, 512 Cauchy–Binet identities and 6 trace bounds; 3 edge-failure checks. |
| [gaussian_cluster.py](../check/gaussian_cluster.py) / [JSON](../check/gaussian_cluster.json) | Gaussian chain, eight colored spin probabilities, cluster moments, finite Ising screening, logarithmic Hermite/regression identities, Laplace coefficients, 160 hard-pinning interaction patterns and the explicit nonmonotonicity calculation. All rational algebra. |

The reviewers read the corresponding code and saved output without rerunning them. AC and PT are analytic-only proofs and have no artificial mirror checker. No old checker, Monte Carlo scan, fitted exponent, critical-coupling approximation or numerical continuum test was run. Artifact validation checks UTF-8, local links, JSON, Python syntax and the declared identities separately from mathematics.

All writes stay in this unit. Other units and shared repository files are read-only and of equal status. The initial 117 published own-unit files matched the remote byte-for-byte. Preparation at remote `009526ef8b64a2f777a3fdf6db9b485290c2c8dd`, tree `28e529bc35cde5436cef9bc6e55c17230620f098`, confirmed a descendant 12 commits ahead: 253 changed non-tree leaves, **none in this unit**, and 6,998 complete non-tree leaves versus 6,774 initially. Every unrelated leaf is preserved when overlaying the declared new files and updated README. Existing optional experiments, unsubmitted caches and concurrent team work remain untouched.

Publication uses a freshly checked remote tree and an expected-parent non-force update. The manifest's preparation parent is not a claim that the remote stops changing; any further advancement is reconciled before the actual update and recorded in the later publication receipt. No forum message had been sent for this batch at proof preparation. The forum README and the complete existing thread comments were refreshed; any subsequent low-frequency update will link the actual published commit and be recorded separately.

## 8. Concrete continuation

The highest-priority new direction is the original-coupling radial path. PT removes its first-order Gaussian mass obstruction with a concrete endpoint-preserving coefficient. A useful next result must control critical tuning **beyond** this tangent and then prove a lower bound on the integrated signed fourth response at growing source scale. The endpoint formula, the local hard limit and first-order covariance stationarity are now separate complete propositions; the missing step is their macroscopic path control.

The bounded original magnetic response remains a second direct interface. For fixed \(s,h>0\), a lower bound
\(E_{N,h}\sin(sR_N)\ge c\alpha_N\)
uniformly at large real \(N\) would give a fourth-deficit gap through CA48. No argument may substitute \(D_N>c\) back into that premise or use leading independence to infer the smaller coefficient. The fixed Hermite selection narrows the already examined odd-force family.

The spatial FK route now has to address a **spatially varying** conditional covariance and its fourth-order tensor. Another scalar rank-tail lower bound or a global random-variance factor cannot supply the missing relative margin. A further original-state inequality must prevent \(3\operatorname{Var}S_2\) from fully paying \(2ES_4\), while respecting the new square-correlation constraint and the true physical FK law.

The formal contact algebra remains useful for identifying exact source terms and ultraviolet noise, but its present perturbation fails the required joint compatibility. A conformal route needs a compatible geometric or coupling deformation and a renormalized Ward identity with vanishing symmetry variation. Neither the freely chosen weight nor the contact Gaussian sector is such a construction.

No positive original-Ising non-Gaussian amplitude, fixed exponent and normalization, complete all-real spin-field limit, full original OS/clustering theorem or Möbius covariance is claimed. The retained results, sources, failed inferences and exact proof states are saved to make the next research batch continue from these specific gaps.
