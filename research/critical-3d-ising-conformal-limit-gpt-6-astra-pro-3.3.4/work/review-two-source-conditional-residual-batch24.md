# Independent review: two-source conditional transverse residuals

Ising 3.3.4; audit_response; 2026-10-08 UTC. Scratch-only complete nonauthor review. The reviewer did not contribute the conditional-regression, monotone-coupling, DSS, current-decomposition or spatial-bound arguments. Root's contribution to C3–4 and the proposed coupling/DSS route is an author contribution, not an independent review. No author manuscript or repository file was edited.

**Verdict: PASS, C1–C19 and their stated scope. No mathematical revision requested.** The paper proves actual local bounds on the two-source incident-edge sector, preserves the original NS law on that sector, and retains the unpaid time occupation. It does not prove that the original algorithm always remains two-source, that a separator sector captures macroscopic response, or that its inverse-source-weighted time sum is paid.

## 1. Frozen manuscript, adopted files and actual reading

The complete reviewed manuscript is /workspace/scratch/8e5a123ef71e/next-batch-two-source-conditional-residual.md:

- 18,760 bytes, 253 LF, no CR.
- Git blob 596220c7b7f9cabc6f5112bc63f3229833c217b6.
- SHA256 727a28b12ce35c98443efb7d5516b6b9fba8d3c0564eb10c6742bf94dc8d25d6.
- Actual reading: all eight sections, every C1–C19, the primary-source adoption paragraph, contributions, limits and execution record.

The local exact-law input T-v2 was fully independently reviewed in the preceding task. Its identity is blob de29179386c3c5e8e4a95217817c60acc0351d65, SHA256 febeabbadc229f49b2eaab2187938aa5cda7a05b83803d131682bc9bb87010e9. The corresponding complete review is /workspace/scratch/8e5a123ef71e/review-next-batch-transverse-nonbridge-payment-v2.md, blob c584bafb1c54fc4efee194efa9241aaada8e89fa, SHA256 da28302933f7e2c1108fe255cb65c824eec723adb104f48c8b836d13ea74b52e. This is reused input, not a second T review vote.

The exact adopted N-v2 and P identities/read scopes are already recorded there and in the complete P review. Their original law, pre-separation RN density and fixed-source passage are reused. No new charge-priority policy, unfinished history-TV theorem or altered initial prior is an input.

The following two ordinary-model files are under the own unit path /workspace/scratch/8e5a123ef71e/ising-model/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/:

| File | Exact identity | Fresh reading for this review |
| --- | --- | --- |
| contact-normalization.md | 12,991 bytes; blob 26af07e16b2f3962ddb0e06376690096958e6fb7; SHA256 e607ff7267c6f6225932e752ed74b8a1ec72780668c3ab28262d0eaa64294c91 | Lines 1–130. This includes complete §1 with the sign, repeated-label and current conventions, complete §§2–3, and the opening of §4. The later full manuscript and complete ancestry were not freshly reviewed. Only §1 is needed as input here. |
| linear-overlap-scale-completion-batch21.md | 20,610 bytes; blob 38bd2833d7c73464b29fa5d781a334158da68918; SHA256 db06502f10ede22bdc02f384cabb9129e4dd9356d28236c7498ca85955d5aed4 | Lines 35–97 reopened, including the actual ambient sup-norm infrared estimate LL2 and the source-potential discussion through LL5. Earlier in the tree exploration this manuscript was also read from the beginning through LL16. No fresh full audit of its primary susceptibility/infrared proofs is claimed. Only the recorded ordinary critical infrared bound is needed for C19. |

The four-point current identity is adopted through the expressly identified current normalization. Aizenman–Duminil-Copin arXiv:1912.07973v4 was not newly opened for this task, and no new full proof of the switching lemma is claimed. The C12–15 application, its sign conversion and pairing cancellation were independently reconstructed below.

No mathematical program, symbolic-algebra script, model scan, old checker or simulation was run. File identity checks are not mathematical tests.

## 2. DSS primary verification and its precise use

The reviewer personally opened the primary [arXiv:2107.09243v3 HTML](https://arxiv.org/html/2107.09243v3) and [PDF](https://arxiv.org/pdf/2107.09243v3), read the model definitions, Theorem 1.1, Corollary 1.3/(1.4), the adjacent pinned-boundary interpretation and both corollary proofs in §3. The finite graph has nonnegative couplings; the external fields can have arbitrary signs. The corollary bounds a field covariance by the same graph's zero-field two-point function. Differentiating the theorem in a single nonnegative field direction verifies the first corollary proof; the alternative proof uses the binary conditional-mean difference and the bounded Bernoulli variance factor.

The complete proof of Theorem 1.1, all other corollaries and the whole paper were not audited. In particular no monotonicity as mixed-sign field magnitudes are scaled is adopted; the paper explicitly distinguishes that false stronger assertion. The manuscript's C10 application uses precisely the valid finite-field corollary after deleting pinned vertices.

For stable reading locations: PDF printed page 2 contains Theorem 1.1 and Corollary 1.3; printed page 10 contains the corollary proof. HTML model/statement/pin passages are lines 47–81 and its corollary proof is lines 263–286. These are primary-text reads, not reliance on a search snippet or a peer's summary.

## 3. Setup, feasibility, regression and K

At an actual nonbridge prefix with first source S={u,z}, source feasibility means u,z belong to the same query component, unless they coincide and cancel. Deleting a nonbridge preserves that component. Thus a=G_D(u,z)>0 and b=G_D(v,z)>0, and N=a+tb>0. This actual feasibility condition is important on a disconnected remaining graph; the formulas do not assert positive denominators for an arbitrary infeasible pair.

Global spin flip makes \(E(\sigma_z\mid\sigma_u,\sigma_v)\) an odd function on two binary variables. Every such function is Aσ_u+Bσ_v. Taking its u and v moments gives the linear system a=A+Bγ and b=Aγ+B, whose unique solution is C1 because 0<γ<1. GKS gives both a≥γb and b≥γa, hence A,B≥0.

The bound A+B≤1 is also correct. Full support permits the ++ endpoint pin, whose conditional mean for σ_z is at most one. Alternatively the displayed pointwise spin inequality yields a+b≤1+γ and hence (a+b)/(1+γ)≤1. If z=u or z=v, the coefficients become respectively (1,0) or (0,1), so the regression is deterministic and all residuals vanish. No division by a vanishing A or B is used.

The averaged conditional covariance identity is exact:
\[
 \begin{aligned}
 K_{zx}
 &=E(\sigma_z\sigma_x)
   -E[E(\sigma_z\mid uv)E(\sigma_x\mid uv)]\\
 &=G_D(z,x)-A G_D(u,x)-B G_D(v,x).
 \end{aligned}
\]
The second equality uses the tower property with the endpoint-measurable linear regression, not conditional independence. Ferromagnetic FKG survives arbitrary fixed spin pins and arbitrary real fields. It therefore gives conditional covariance nonnegativity and K≥0. A pinned endpoint has no conditional variance, so K_zu=K_zv=0. K is an average of actual conditional covariances; it is not presumed equal to a deleted-graph zero-field covariance.

The E and F identities in C6 follow by multiplying the regression residual σ_z−Aσ_u−Bσ_v by respectively σ_u or σ_v and the target product. Conditional centering converts the remaining target product into a conditional covariance. Taking aF−bE gives the displayed W identity with coefficient aσ_v−bσ_u. This verifies C6 with every sign and normalization.

## 4. Product-observable control under mixed pins

Fix an endpoint pin of positive probability and let ν be the conditional remaining-spin law. If z is not pinned, its two values have probabilities p,1−p strictly between zero and one. On a finite ferromagnet, shared heat-bath updates couple the two laws with z pinned to + and − in coordinatewise order. Arbitrary common external fields or mixed endpoint pins do not defeat monotonicity of each update in neighboring spins. Ordered starts, irreducibility/full support and passage to a stationary coupling justify the argument given.

For ordered configurations,
\[
 |\xi_x^+\xi_y^+-\xi_x^-\xi_y^-|
 \le(\xi_x^+-\xi_x^-)+(\xi_y^+-\xi_y^-).
\]
For any observable F the exact binary identity is
\[
 \operatorname{Cov}_\nu(\sigma_z,F)
 =2p(1-p)[E(F\mid z+)-E(F\mid z-)].
\]
Combining these formulas proves C7 with coefficient one on each covariance. No GHS inequality for mixed fields is needed.

If x or y is an already pinned endpoint, its coupled difference is zero; if x=y the product is constant; if a target equals z, its coupled values can be appended as ±1 and the same product inequality still holds. If z itself is pinned, every displayed conditional covariance is zero. Thus the repeated-label and pinned-coordinate boundaries are covered.

Averaging the nonnegative right side and using |σ_u|=|σ_v|=1 proves |E|,|F|≤K_zx+K_zy. The bound |aσ_v−bσ_u|≤a+b gives the coarser W bound, while retaining this factor inside the expectation gives C9. The step can lose cancellations. In the previous leaf example W=0 despite a positive K_zz; the manuscript explicitly preserves that limitation.

## 5. Deleted-vertex domination and the separator certificate

After pinning u,v, remove them and all incident edges. The remaining finite graph is D^- with fields \(J_{iu}\sigma_u+J_{iv}\sigma_v\). They are finite and may have opposite signs. Applying the verified DSS corollary on this graph gives the upper covariance comparison in C10. FKG gives the lower zero bound, and zero-field domain monotonicity gives G_(D^-)≤G_D. A removed target endpoint is assigned correlation zero, consistently with its actual zero conditional covariance.

This is the correct graph for the primary theorem: zero field on D^- after boundary deletion. Using zero field on the original graph while pretending pinned fields are nonnegative would be a different and insufficient argument; the manuscript does not do that.

If both target coordinates lie outside z's component in D^-, their two deleted-graph correlations with z vanish. C8–10 then force E=F=0. The same conclusion follows directly from conditional Markov independence after the endpoint pins. Thus this is a genuine graph-measurable sufficient sector for P's exact mixed-moment factorization. It has no anchor requirement for its algebra, although a uniform entropy coefficient still uses the separate source-odds condition.

Targets inside z's deleted-graph component are not automatically paid, and the converse is not asserted. A W=0 target can have nonzero K or nonzero E,F. The separator theorem gives no frequency statement along an actual critical history.

## 6. Four-point signs, exact determinant expansion and current pairings

Use positive \(U_D=-U_4\), consistently with the input contact-normalization file. GKS gives
\(\mathcal C_{ij;xy}=g_D(ij\triangle xy)-G_D(i,j)G_D(x,y)\ge0\).
Lebowitz gives U_D≥0 and therefore
\[
 0\le\mathcal C_{ij;xy}
 \le G_D(i,x)G_D(j,y)+G_D(i,y)G_D(j,x).
\]
The spin-product identities hold with repeated labels.

Substitution of a=A+Bγ and b=Aγ+B yields
\[
 E=\mathcal C_{uz;xy}-B\mathcal C_{uv;xy},\qquad
 F=\mathcal C_{vz;xy}-A\mathcal C_{uv;xy}.
\]
Consequently
\[
 W=a\mathcal C_{vz;xy}-b\mathcal C_{uz;xy}
          -(A^2-B^2)\mathcal C_{uv;xy},
\]
because aA−bB=A²−B². This independently confirms C12.

For the full determinant, expand a g_D(vzxy)−b g_D(uzxy) into its three Wick pairings minus U. The disconnected term a b G_xy−b a G_xy cancels, leaving
\[
 D_{xy}=G_D(z,x)[aG_D(v,y)-bG_D(u,y)]
       +G_D(z,y)[aG_D(v,x)-bG_D(u,x)]
       +bU_D(u,z,x,y)-aU_D(v,z,x,y).
\]
This is exactly C13. The L terms are products of ordinary correlations and are not positive connected-four-point deficits.

For four distinct labels in the connected query component, the adopted switching identity has factor 2 and denominator \(G_D(i,j)G_D(k,l)\). Under each genuine pair-source current law, a source current connects its own two endpoints. Thus the event joining the two pairs joins all four labels. By symmetry of U_D its weighted connected mass is U_D/2 for both pairings (uz,vx) and (vz,ux). Subtracting those equal masses from \(aG_D(v,x)\) and \(bG_D(u,x)\) proves C15's difference of disconnected-pair masses, with its stated signs.

These auxiliary current laws are tools to express the spin functions. They are not the actual NS residual-current law, a fresh physical pair prior, or a changed record law. Coincident labels are handled directly in C13 rather than assigned a false four-distinct-label connectivity interpretation.

The warning about paying by the original δ is substantive: prefix U_D terms and random prefix source endpoints are not the original deterministic weighted sum of U_G. Moreover D contains the additional L terms. No monotonicity of all connected four-point deficits under deletion, nor a resampling step, has been proved or assumed.

## 7. Spatial sums, constants and the ambient-distance tail

All target weights are the original nonnegative w, restricted only as expressly stated. The query component contains u,v,z when the source is a feasible distinct pair. From C8,
\[
 \sum_{x,y\in C_e}w_xw_y|W_{xy}|
 \le2(a+b)\Big(\sum_{x\in C_e}w_x\Big)
              \Big(\sum_{x\in C_e}w_xK_{zx}\Big).
\]
Multiplying by t/N² gives the first inequality in C17 with the correct factor 2; C10 gives its second inequality. Source-free components elsewhere have not changed these target weights.

Separately, C12, nonnegative \(\mathcal C\) and its two-Wick-product upper bound yield
\[
 \sum_{x,y}w_xw_y|W_{xy}|
 \le2[(a h_v+b h_u)h_z+|A^2-B^2|h_u h_v].
\]
Multiplication by t/N² proves C18. The absolute value on A²−B² is necessary because either canonical branch can occur. The bound retains disconnected correlation products rather than mislabelling the whole expression as a positive four-point mass. Both C17 and C18 are nonnegative upper bounds, so their minimum is valid.

The same algebra for a common restricted target set F replaces every target sum by its sum over F. In an actual critical cubic subgraph, with inherited critical couplings, domain monotonicity gives G_D≤G_G. If each target point has ambient sup-norm distance at least r≥0 from all of u,v,z, the adopted infrared estimate gives
\[
 h_u(F),h_v(F),h_z(F)
 \le\frac{C_{\rm IR}}{1+r}\sum_{x\in F}w_x.
\]
Substitution into C18 proves precisely C19, including its \(2tC_{\rm IR}^2\), \((1+r)^{-2}\), \(a+b+|A^2-B^2|\), and \(N^{-2}\).

The ordinary infrared constant is uniform over these deletions because comparison is to the same undeleted critical state. This is not a bound for arbitrary larger couplings on a merely embedded cubic graph. Distance is the ambient lattice distance; a long intrinsic detour with short ambient distance does not justify replacing it. The retained denominator N² and random source/query positions mean that C19 is not a uniform estimate over the original history or an already paid annealed tail.

## 8. Original-law sector, fixed-source passage and verdict limits

The old NS policy need not preserve a two-point residual first source or choose an edge incident to it. The manuscript applies C1–19 only on the predictable sector where those facts hold in the actual old-law prefix. On that sector the already proved T21 RN cancellation is unchanged. T24 and T25 permit the selected transverse occupation term to be upper-bounded by the mean sum of the minimum of C17 and C18, with the same original target weights and, for the entropy portion, the same C_eta.

This does not establish an O(δ) bound on that mean. A finite spatial sum at each prefix cannot pay the number of queries or inverse source correlations accumulated over time. No positive fraction of response is proved to enter the separator sector. A possible future charge-priority policy would require its own complete current, cylinder, loss and stopping theorems; none is imported because the local spin algebra resembles the old one.

At a fixed finite revealed prefix and a fixed summable source, correlation ratios defining the two-spin pins have positive finite denominators. The C1–13 finite identities and inequalities pass through genuine free-box limits. The conditional covariance can be expressed through these finite pin probabilities and local correlations, so a new infinite conditional Gibbs disintegration is unnecessary. The deleted-vertex comparison passes through the corresponding free graph limits. Nonnegative target sums or summable bounds pass at that fixed prefix; no uniform source-width or mean-lifetime conclusion follows.

The finite current illustrations C14–15 are not used to assert a new infinite auxiliary-current construction in this passage. The local covariance identities, spatial bounds and the inherited actual stopped-law interface suffice for the stated fixed-source application.

All requested mathematical checks pass. The complete adopted theorem is a local two-source conditional-covariance/transverse interface with a precise original-law sector and a still-unpaid time average. It proves neither a critical positive fourth-deficit floor nor the original non-Gaussian conformal scaling-limit theorem. This review makes no new statement about the unfinished native policy/history project and leaves all frozen author bytes unchanged.

