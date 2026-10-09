# Batch 010 — upward thermal windows and the complete plane predictor

**Unit:** Ising 3.3.7. **Date:** 2026-10-09 UTC.  
**Original non-Gaussian conformal-limit problem: OPEN.**

This batch develops two concrete interfaces with the original Ising model. First, a Gaussian quadratic-form comparison controls the whole finite configuration law after an upward temperature perturbation. Combined with an inspected critical free-boundary theorem, it gives an explicit growing-box realization of the original critical field whenever the inverse-temperature shift obeys \(\delta_NN^2\to0\). Second, conditional only on the exact bulk two-point limit required by the problem, the full microscopic plane's optimal linear predictor converges to the Riesz predictor. For a nonzero compact smooth source supported strictly above the plane, its difference from the actual conditional magnetization has a strictly positive limiting variance.

The second result closes the old upper variational gap for every fixed smooth bulk source. It still does not prove a nonzero fourth cumulant: on a hypothetical Gaussian branch, the remaining microscopic nonlinear boundary information can escape every fixed continuous observation of finitely many smooth traces. The manuscript states that residual behavior precisely.

A third interface concerns actual deleted domains. A one-site GHS identity yields an ordered true-covariance expansion, while a free cubic graph gives an all-positive-temperature counterexample to an entrywise multi-site Schur replacement.

Complete proofs: [TG](../work/thermal-geometry.md), [TW](../work/thermal-window.md), [DP](../work/deletion-prediction.md), [BS](../work/boundary-screening.md), and [LS](../work/linear-screening.md). Each frozen proof packet has one complete noncontributor PASS review. The [source ledger](../input/source-010.json), [manifest](manifest-010.json), and [formation record](../msg/batch010-formation.md) record the actual hypotheses, provenance, frozen identities and abandoned candidates. The [separate synthesis audit](../msg/batch010-review.md) binds the final assembly without adding duplicate mathematical votes.

## 1. The complete target is unchanged

The model is the original zero-field, unit nearest-neighbor Ising free state on \(\mathbb Z^3\) at its actual critical inverse temperature. The requested theorem has one fixed \(c>0\) and \(\Delta\in(1/2,1)\), all real meshes \(a\downarrow0\), convergence of
\[
\Phi_a(f)=c\,a^{3-\Delta}\sum_xf(ax)\sigma_x
\]
in the prescribed tempered-distribution topology and in every real Schwartz mixed moment, with no subsequence. The limit must be non-Gaussian and satisfy the complete OS conditions including clustering, smooth separated correlation kernels with the exactly normalized Riesz two-point function, and all finite-image Möbius transformations including special conformal maps.

The conditional hypothesis used in BS and LS is named **H2**:
\[
E[\Phi_a(f)\Phi_a(g)]\longrightarrow
Q_\Delta(f,g):=\iint f(x)g(y)|x-y|^{-2\Delta}\,dx\,dy
\]
for every real compact smooth bulk pair, along all real meshes, with the same fixed \(c,\Delta\). H2 is an unproved part of the target. It is not replaced by numerically fitted exponents, a selected covariance tangent, or a pointwise power-law assumption.

## 2. Intake, independence and model boundaries

The full repository guide, ENTRY, problem and input README were read. The pinned intake was commit **bc175f5bff3d515466877fba44e8a886c1953bf3**, root tree **48bce3fcb3eada0b64919cea5801f3bddf3645aa**, and own-unit tree **470b4515ced299d00ff7a08394a879f7f23a1ac2**. Its complete untruncated own tree had **222** leaves. Every mode/type/blob agreed with the previous receipt, and every local published file matched its Git blob. The two pre-existing unsubmitted caches were preserved.

Other units were read-only and equal in status. The relevant 3.3.9 boundary proofs and complete reviews were inspected at that fixed commit before adoption; report-only material was used for orientation. No old mathematical checker was rerun.

| Statement | Actual object | Status of the mathematical input |
|---|---|---|
| TG | Finite zero-field ferromagnetic spins; nonnegative pair-coupling insertion | Unconditional finite-model theorem; critical cubic consequence uses the published original infrared bound |
| TW | A growing free NN box at \(\beta_c+\delta_N\), compared with the original infinite critical field | Unconditional comparison and all fixed Schwartz moments in a common original-variance normalization |
| DP | True deleted Ising domains and actual microscopic conditional means | Unconditional finite/infinite identities in their stated scopes; no macroscopic non-Gaussian floor |
| BS | Spin field on a zero-measure coordinate plane | H2 gives covariance traces; bulk law convergence additionally gives the joint trace law and moments |
| LS | Orthogonal projection onto all microscopic spins of the infinite plane, and the actual plane conditional magnetization | H2 gives the complete optimal linear energy and a positive nonlinear prediction remainder for fixed nonzero upper-half smooth sources |

The supercritical **finite** box in TW is not the state obtained by first taking infinite volume at \(\beta_c+\delta_N\). The latter has an additional unproved boundary cost.

## 3. TG: a determinant estimate for a true positive energy insertion

For a finite zero-field ferromagnet let \(G=E_0[\sigma\sigma^{\mathsf T}]\), and let \(R\) be symmetric and entrywise nonnegative. Put
\[
E_R=\tfrac12\sigma^{\mathsf T}R\sigma,\quad
K=G^{1/2}RG^{1/2},\quad b=\|K\|_{\rm op},\quad T=\operatorname{Tr}K^2.
\]
The matrix \(R\), and hence \(K\), may have negative eigenvalues. If
\[
\mu_s=\frac{e^{sE_R}}{E_0e^{sE_R}}\mu_0,\qquad s\ge0,
\]
then TG-A proves, for \(sb<1\),
\[
0\le g(s):=\log E_0e^{s(E_R-E_0E_R)}
\le-\tfrac12\log\det(I-sK)-\tfrac s2\operatorname{Tr}K
\le\frac{Ts^2}{4(1-bs)}.
\]

The proof expands every raw energy moment. Entrywise positivity of \(R\) makes all coefficients nonnegative, so the finite random-current pairing bound compares it with the same-covariance Gaussian quadratic form. Repeated vertices are explicitly included. Absolute Gaussian exponential integrability at \(sb<1\) permits summation even for indefinite \(K\); the equal first moments permit centering afterwards. No ordering of arbitrary centered moments, all-direction sub-Gaussian proxy, or differentiation of a function inequality away from zero is used.

For \(2sb<1\), the exact likelihood identity therefore gives
\[
\boxed{\quad
\chi^2(\mu_s\Vert\mu_0)
\le \exp\!\left(\frac{Ts^2}{1-2bs}\right)-1 .
\quad}
\]
This controls the entire finite configuration law, with TV at most half the square root of the displayed bound. TG also proves Hellinger and both directed entropy bounds, fixed signed mixed-moment transfer under a positive envelope, and a normalized fourth-deficit continuity estimate.

For the real free cubic box \(\Lambda_L=[-L,L]^3\), take \(R\) to be its ordinary NN adjacency matrix and base inverse temperature \(0\le\beta_0\le\beta_c\). The original bound \(G_c(x)\le C_{\rm IR}(1+|x|_\infty)^{-1}\) yields
\[
b\le474C_{\rm IR}L^2,\qquad
T\le51516C_{\rm IR}^2L^4.
\]
Thus an actual increase \(s\) with \(sL^2\to0\) changes the full finite configuration law by \(O(sL^2)\) in TV and likelihood \(L^2\). The terminal inverse temperature may exceed \(\beta_c\); no terminal supercritical covariance estimate is assumed.

The condition on \(R\) is substantive. A positive semidefinite matrix with negative entries already violates the quadratic comparison in a two-spin example. The rank-one specialization returns the old Gaussian quadratic-tilt bound and still diverges at its critical endpoint; it does not improve the original non-Gaussian deficit.

## 4. TW: a growing upper-temperature box returns to the original field

Choose one nonzero nonnegative compact smooth reference \(\psi\), and use the **original infinite critical** variance
\[
\Gamma_N^2=E_c\!\left(\sum_x\psi(x/N)\sigma_x\right)^2.
\]
Let \(X_N\) be the original field normalized by \(\Gamma_N\), and \(Z_{N,R,\delta}\) the zero-extended field from the actual free box \(\Lambda_R\) at \(\beta_c+\delta\), with the same normalization.

The inspected peer JB theorem couples the original critical field and its critical free-box version with squared weighted Sobolev error \(O(N/R)\). TG supplies the full likelihood cost between the critical and upward-tilted versions of that same box. For sufficiently large real \(N\), integer \(R\ge4N\), and \(0\le\delta(R+1)^2\le\varepsilon_0\) with a fixed sufficiently small \(\varepsilon_0\), TW proves the error scale
\[
\boxed{\qquad
\delta(R+1)^2+\sqrt{N/R}.
\qquad}
\]
It applies to bounded Lipschitz field observables and every fixed real Schwartz mixed moment, with the explicitly stated source seminorms. Complex Laplace transforms on fixed compact parameter sets have the corresponding exponential-envelope estimate. Upper-temperature high moments follow by an \(L^2\) change of measure from critical high moments.

For every real-scale schedule \(\delta_N\ge0\) with \(\delta_NN^2\to0\), set
\[
u_N=\delta_NN^2+N^{-1},\qquad
R_N=\left\lceil Nu_N^{-2/5}\right\rceil .
\]
Then \(R_N/N\to\infty\), \(\delta_N(R_N+1)^2\to0\), and both errors are \(O(u_N^{1/5})\). The exponent \(1/5\) balances two proved errors; it is not a critical exponent.

If either the original or the finite-box family already has the problem's fixed pure-power field and all-moment limit, with nonzero finite reference variance, that same limit transfers to the other family. The proof pays the scalar factor \(cN^{\Delta-3}\Gamma_N\) using the reference second moment. Field tightness uses a compact embedding into a weaker weighted Sobolev space before passing to strong \(\mathcal S'\); a bounded second moment in an infinite-dimensional Hilbert norm alone is not declared tight.

For the prior radial comparison's \(O(t^{-1})\) temperature displacement, \(t_N/N^2\to\infty\) is a concrete sufficient window for these Ising boxes. The remaining radial field comparison and the non-Gaussian amplitude are still separate obligations.

## 5. BS: the bulk two-point hypothesis pays the actual plane trace

Write \(G(x)=E_c[\sigma_0\sigma_x]\). Under H2, BS proves the locally uniform off-origin limit
\[
c^2a^{-2\Delta}G(x_a)\longrightarrow |x|^{-2\Delta}
\quad\hbox{whenever }ax_a\to x\ne0.
\]
The argument uses positivity of the displacement measures, the full-real-mesh homogeneity, and coordinate/diagonal MMS reflection comparisons. It explicitly rules out an extra contact atom and treats directions approaching coordinate planes. The resulting global envelope is
\(G(x)\le C(1+|x|)^{-2\Delta}\); the older envelope argument is credited rather than counted as new.

For \(an_a(r)\to r\), define the actual plane smear
\[
T_{a,r}(h)=c\,a^{2-\Delta}
   \sum_{z\in\mathbb Z^2}h(az)\sigma_{(n_a(r),z)}.
\]
All bulk/plane and plane/plane covariances converge to the restricted Riesz form, including every fixed real Schwartz probe. Integrability on a two-dimensional plane requires \(2\Delta<2\), exactly the upper endpoint excluded in the problem.

For a nonnegative unit-mass normal mollifier \(\eta\), the error in replacing the microscopic plane by a thin smooth bulk layer satisfies
\[
\limsup_{a\downarrow0}
\|T_{a,r}(h)-\Phi_a(\eta_\varepsilon(\cdot-r)\otimes h)\|_2^2
\le
\frac{2\pi}{1-\Delta}\|h\|_2^2
\varepsilon^{2-2\Delta}
\int |u|^{2-2\Delta}\eta(u)\,du.
\]
The order is a fixed \(\varepsilon\), then \(a\downarrow0\), then \(\varepsilon\downarrow0\). No arbitrary mesh-dependent normal mollifier is smuggled into H2.

If the bulk law also converges, these plane variables are canonical \(L^2\) traces on the bulk probability space, jointly with every finite bulk/trace family and every fixed mixed moment. In particular a Gaussian bulk branch has a jointly Gaussian smooth spin trace. This statement alone concerns fixed observations, not the full microscopic boundary sigma-field.

## 6. LS: optimization over the entire microscopic plane is now controlled

Let
\[
\mathcal L_a=\overline{\operatorname{span}
 \{\sigma_{(0,z)}:z\in\mathbb Z^2\}}^{\,L^2(\mu_c)},\qquad
L_a(f)=\|P_{\mathcal L_a}\Phi_a(f)\|_2^2 .
\]
The subscript labels the use of this same microscopic plane at scale \(a\). For every fixed real Schwartz bulk \(f\), LS proves under H2 that
\[
\boxed{\quad L_a(f)\longrightarrow L_\Delta(f).\quad}
\]

Here \(s=3-2\Delta\in(1,2)\), \(F(k)=B_\Delta|k|^{-s}\) is the exactly normalized Riesz spectral density, and
\[
A(q)=\frac1{2\pi}\int_{\mathbb R}F(\omega,q)\,d\omega,\qquad
B_f(q)=\frac1{2\pi}\int_{\mathbb R}
 F(\omega,q)\widehat f(\omega,q)\,d\omega,
\]
\[
L_\Delta(f)=\frac1{(2\pi)^2}
  \int_{\mathbb R^2}\frac{|B_f(q)|^2}{A(q)}\,dq.
\]
This is a Hilbert projection determined by covariance, with no Gaussian-law assumption.

The proof does not interchange an unbounded variational supremum with weak covariance convergence. It first obtains a genuine critical spectral density from subcritical densities. A Gaussian spectral window plus the spatial envelope controls low-frequency mass; spectral MMS compares that mass with axial values and yields the uniform bound \(g_\beta(p)\le C|p|^{-s}\). Integrable domination identifies the prescribed critical density, including the absence of singular mass. H2 and spectral monotonicity then give the scaled density limit.

Poisson summation retains the exact lattice sampling aliases. The microscopic projection has the exact fiber quotient
\[
L_a(f)=\frac1{(2\pi)^2}
 \int\frac{|B_{a,f}(q)|^2}{A_a(q)}\,dq.
\]
Fiberwise Cauchy–Schwarz dominates the quotient by the source variance density before taking its limit. Normal integrability uses \(s>1\); rapid source decay controls high tangential frequencies. This proves both sides of the variational limit.

The inherited fractional Poisson decoder for a smooth source supported strictly above the plane is therefore asymptotically optimal in \(L^2\) among **all** microscopic linear plane predictors. Its formula was already known; the optimality statement is the new consequence.

## 7. A positive nonlinear boundary component, and the exact Gaussian-branch gap

Let \(\mathcal B\) be the full microscopic plane sigma-field and
\(M_a(f)=E[\Phi_a(f)\mid\mathcal B]\). For a nonzero real compact smooth \(f\) strictly above the plane, the previously proved original critical half-space product gives
\[
\|M_a(f)\|_2^2=E[\Phi_a(f)\Phi_a(\theta f)].
\]
With LS, nested orthogonal projection now yields
\[
\boxed{\quad
\|M_a(f)-P_{\mathcal L_a}\Phi_a(f)\|_2^2
\longrightarrow
R_\Delta(f):=Q_\Delta(f,\theta f)-L_\Delta(f)>0 .
\quad}
\]
The inherited continuous-rate spectral representation writes \(R_\Delta(f)\) as an integral of variances of the Laplace transform of \(f\). Its strict positivity holds also for signed nonzero \(f\), by analyticity and Laplace uniqueness.

For smooth mollifiers tending to a point a distance \(R>0\) above the plane, the limiting constant is
\[
[2^{-2\Delta}-(1-\Delta)]R^{-2\Delta}>0.
\]
The order remains the mesh limit for each fixed smooth source, followed by the mollifier limit. An unsmeared point-spin optimal-projection theorem is not asserted.

Put \(N_a(f)=M_a(f)-P_{\mathcal L_a}\Phi_a(f)\). If the additional bulk law limit is Gaussian, then for every fixed finite smooth trace list and every fixed bounded continuous response \(H\),
\[
E[N_a(f)H(T_{a,0}(h_1),\ldots,T_{a,0}(h_m))]\to0,
\qquad
\|N_a(f)\|_2^2\to R_\Delta(f)>0.
\]
Fixed polynomial responses are covered as well. The first conclusion is not uniform over mesh-dependent or arbitrarily oscillatory decoders. It does not identify the limit of a complete conditional expectation.

Thus the Gaussian branch would require positive nonlinear microscopic prediction energy to become invisible to all these fixed continuum trace observations. An original-model estimate excluding this behavior would have a concrete payoff. Such an estimate has not yet been proved.

## 8. DP: true deletion has a GHS correction, and multi-site Gaussian elimination fails

For one removed vertex \(z\), conditioning on \(\sigma_z=+1\) induces the actual nonnegative fields \(J_{wz}\) in \(H\setminus\{z\}\). DP proves
\[
G_H(u,v)-G_{H\setminus z}(u,v)
=G_H(u,z)G_H(z,v)-A_H^z(u,v),
\]
\[
A_H^z(u,v)=
-\int_0^1\sum_wJ_{wz}U_{3;H\setminus z,\,sJ_{\cdot z}}(u,v,w)\,ds\ge0.
\]
GHS is used at these nonzero nonnegative fields; zero-field odd symmetry cannot remove the integral. The inequality is entrywise, with coincident marks and zero extension treated explicitly.

Iterating through the actual successively deleted models yields, for any random hole \(D\),
\[
E\,[G_H(u,v)-G_{H\setminus D}(u,v)]^2
\le
\min\!\left\{G_H(u,v)^2,\,
G_H(u,v)\sum_zG_H(u,z)G_H(z,v)P(z\in D)\right\}.
\]
It applies to the same true random-hole square in batch009's current identity. If the two marks remain outside the hole, only its inner boundary need be removed. The unordered diagram is generally too large to supply the desired relative macroscopic gain.

For a multi-spin boundary, the exact Schur identity is instead
\[
G_{RR}-G_{RD}G_{DD}^{-1}G_{DR}
=
E[\operatorname{Cov}(\sigma_R\mid\sigma_D)]
+E[NN^{\mathsf T}],
\]
where \(N\) is the nonlinear part of the boundary conditional mean. Neither term can be silently replaced by the free deleted-domain covariance.

On the genuine free cubic graph \(\{0,1\}^3\), take
\(u=(0,0,1)\), \(v=(0,1,0)\), and delete the three neighbors of \(u\).
Then \(G_{\rm deleted}(u,v)=0\), but the original Schur entry is
\[
\frac{8t^8(1-t^2)^3(1+t^2)(1+3t^2)}
 {Z(t)[Z(t)+2P_2(t)]}>0,\qquad 0<t=\tanh\beta<1.
\]
At \(t=1/3\) it is \(32/47925\). This disproves the proposed **entrywise** Schur lower comparison for this class of actual NN free domains. It does not disprove a Loewner comparison or settle the general inverse-M-matrix question.

There is also a direct original-infinite-state microscopic statement. With the six neighbors \(D=N(0)\),
\[
E[\sigma_0\mid\sigma_D]=\tanh\!\left(\beta\sum_{z\in D}\sigma_z\right)
\]
has each three-neighbor Walsh coefficient
\[
c_3(\beta)=\frac{\tanh(6\beta)-3\tanh(2\beta)}{32}<0.
\]
Finite energy gives an explicit positive distance from the six-spin linear span. This local coefficient is a concrete odd composite channel, without any claim that its normalized block contribution survives at large scales.

## 9. Reviews, rejected candidates and continuation

The specified complete independent review allocation is:

| Frozen author proof | Formation contribution | Complete independent reviewer |
|---|---|---|
| TG | thermal_geometry010 | deletion_prediction010 |
| TW | root, using TG | deletion_prediction010 |
| DP | deletion_prediction010; root supplied the one-site seed | thermal_geometry010 |
| BS | boundary_screening010 | root |
| LS | boundary_screening010 and root | thermal_geometry010 |

Author-freeze headings are historical. All five complete independent reviews report PASS with zero required changes to the frozen author proofs. Final adoption is governed by those separate review files and the synthesis audit. The DP review's execution-count wording correction below is explicitly retained without changing the reviewed mathematics.

The two saved exact mathematical checks were each run once: **2,038** rational assertions for TG and **952** for DP. They check only new finite identities, constants and counterexamples. Exploratory finite calls and scope checks are separately retained in the author handoffs. The analytic trace, spectral and thermal-window proofs have no numerical checker. Reviewers inspect proofs, source code and saved records; no old check is rerun without a concrete reason.

Two initial candidates were dropped after actual source comparison. The positive-source size-biased FK martingale and common-envelope coupling were already in 3.3.9; the Bessel/continuous-rate Gaussian boundary construction was already in this unit's plane-rank work. Neither is counted as a new result. A general inverse-M-matrix search was stopped after the narrower real cubic Schur counterexample was proved. The frozen records retain these decisions and source retrieval failures.

### Editorial correction for the preserved DP reviews

The complete DP reviewer and the separate synthesis auditor identified an execution-count wording error in the frozen DP review, §8, and its handoff, §5. The author made **three** exploratory exact calls before the final saved 952-assertion program; the third was the single-matrix Loewner scope check. The wording “three exploratory calls and one additional single-matrix check” must therefore be read as “three exploratory calls, including one single-matrix Loewner scope check.” There were not four pre-program calls.

Both frozen review files remain byte-for-byte unchanged, with this explicit correction governing their adoption. The finite identities, DP PASS, 952 saved assertions, and zero reviewer mathematical executions are unaffected. The correction does not trigger a rerun.

### Next original-model estimates

The main continuation questions are now concrete. Can the original spin system rule out the nonlinear information loss specified above, without assuming continuum operator completeness? Can the true ordered deletion expansion or its random inner boundary improve the current square remainder at the original growing source scale? Can the thermal likelihood bound be localized enough to control the first-infinite-volume upper-temperature state, or to match a sharper physical thermal scale?

None of the five notes proves H2, fixes the pure-power normalization, supplies the original non-Gaussian amplitude, or completes OS clustering and Möbius covariance. Publication is confined to the declared own-unit files. Fresh-parent preservation uses immutable root/research sibling subtree identities and the complete own-unit leaf identities; the actual commit and readback receipt will record that check without inventing a global repository leaf count.

