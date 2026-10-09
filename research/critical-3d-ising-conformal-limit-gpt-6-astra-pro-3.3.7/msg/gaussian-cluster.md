# Gaussian cluster handoff

Date: 2026-10-09 Asia/Shanghai. Unit Ising 3.3.7, batch006. Author: gaussian_cluster006. Status: complete mathematics draft and exact checker, **pending independent mathematical review by cubic_amplitude006**. Root proposed the volume-uniform original-model hard-pinning theorem GC35; the author checked it before integration. Root is therefore not counted as its independent reviewer.

The assigned writable scope was this unit only. ENTRY.md, input/problem.md and input/README.md were read completely. No AGENTS2 was read. No other unit or published artifact was modified; no publishing or forum action was taken by this subagent.

## Frozen artifact

| Artifact | Bytes | SHA256 |
|---|---:|---|
| [Proof](../work/gaussian-cluster.md) | 47,436 | 43dc04db079e75efec5b650263ba970f3f70178b025bfbf1ab06766f58e8e846 |
| [Checker](../check/gaussian_cluster.py) | 11,896 | 2239f3e22d058bf8529d134fb82c98c9ab5b6251257fb7773fe87ad63e6c4252 |
| [Stored output](../check/gaussian_cluster.json) | 1,301 | c3d949303c69273ca4b2a70ba1ab05d35ec309d71f169fe3de4ed8d6ae041716 |

Git blob identities, respectively: 9756028b25144353a5d0fc1c2e0da6c6c36039cc; f8a2fb1bdb8377ccc384bbdedb0a65847d1be354; b477bcc3c93e4ae4cf1836e6fd2650a6fd840cab.

All three files passed UTF-8/control-character validation. JSON parsing and Python AST parsing passed. Every local link in the proof exists. The checker ran exactly once and passed; no scaling simulation, critical-coupling approximation, or old checker was rerun.

## Retained result

### GC-A: a spatial unit-magnitude Gaussian branch

Take a stationary lattice Gaussian field with covariance Fourier multiplier \(q(k)^{-s}\), where \(q(k)=2\sum_j(1-\cos k_j)\), \(s=3/2-\Delta\), and any fixed \(\Delta\in(1/2,1)\). Let \(\varsigma_x=\operatorname{sign}\phi_x\).

- Its precision has strictly positive ferromagnetic couplings \(J_s(x-y)\) at every nonzero separation. The model is on the actual spatial lattice \(\mathbb Z^3\), but these couplings are long range.
- Finite positive-definite Gaussian precision \(D-J\) gives exactly Ising conditional signs at \(J_{xy}r_xr_y\). All radii equal to one give the Ising kernel at \(J\).
- A positive current expansion proves all even sign moments are bounded by Gaussian moments times bare diagonal powers. For a signed source, the variance majorant uses absolute coefficient values. This does not assert Lee–Yang or a variance-normalized Lebowitz inequality.
- The rank-one Gaussian projection is \(A_s\phi_x\), where \(A_s=\sqrt{2/(\pi G_s(0))}\). The remainder covariance is \(2(\arcsin\rho-\rho)/\pi=O(\rho^3)\), summable because \(6\Delta>3\).
- Poisson summation, a direct dyadic Fourier kernel bound and this remainder estimate give a fixed normalization \(c_\Delta\), full real-mesh strong-\(\mathcal S'\) law convergence, and all Schwartz mixed moments to the Gaussian Riesz field with two-point kernel \(|x-y|^{-2\Delta}\).
- The limiting field has the Wick OS and complete Möbius covariance structure. Reflection positivity at the lattice and continuum levels follows from a positive resolvent mixture; sign-taking preserves the lattice inequality. Positive association is separately proved via a finite-grid FKG passage.
- A limit of actual finite conditional-FK partitions produces a countable fair-color partition representation. It is not identified with the connected components of limiting open edges; no infinite-volume random-coupling FK DLR or continuum loop-soup claim is made.
- For every fixed rank \(m\), any such representation leaves positive collective expected tail variance along the Gaussian scaling branch. Thus it is compatible with the spatial fixed-rank constraint in batch005. No positive limiting \(ES_4\), individual macroscopic weight, or uniformity in \(m\) is proved.

The exact microscopic discriminator is GC21. Fix a vertex \(x\), condition its six nearest-neighbor signs to plus, and choose any more distant \(z\). In this auxiliary sign model,
\[
 \operatorname{Cov}(\varsigma_x,\varsigma_z\mid\varsigma_{\mathcal N(x)}=+)>0.
\]
The proof uses the strictly negative \(xz\) entry in the finite Gaussian marginal precision, conditional two-variable Gaussian strict positivity, and association of the remaining conditioned coordinates. In every nearest-neighbor Ising Gibbs state the same covariance is exactly zero by the one-site DLR kernel. This is a finite positive-probability conditioning witness, not an assertion about conditioning on an all-plus infinite configuration.

A three-variable nearest-neighbor Gaussian chain separately gives the explicit hidden-radius gap
\[
 \frac2\pi\arcsin(1/4)-\frac19>\frac1{72},
\]
where an actual Ising chain has zero conditional endpoint covariance.

### GC-B: a pinning path at the original couplings

On a finite graph with Gaussian precision \(D-J>0\), use
\[
 d\nu_t(\phi)\propto
 \exp\left(\sum J_{xy}\phi_x\phi_y-\frac12\sum d_x\phi_x^2
             +t\sum_x[\log|\phi_x|-\phi_x^2/2]\right)d\phi.
\]
The conditional sign kernel remains \(J_{xy}r_xr_y\) for every \(t\), and \(t\to\infty\) pins the radii to one, giving exactly the finite Ising measure at \(J\), with polynomial-moment convergence.

For \(X=b\cdot\phi\), \(b\ne0\), the normalized fourth-deficit response at the Gaussian endpoint is
\[
 D'_0=
 2\sum_x\frac{(Gb)_x^4}{G(x,x)^2(b^TGb)^2}>0.
\]
The coefficient follows from the exact Hermite identity \(E[H_4(Z)\log|Z|]=-2\). Any differentiable quadratic counterterm gives zero fourth-chaos contribution at this endpoint, so the coefficient is unchanged.

For the actual nearest-neighbor coupling \(J_{xy}=\beta_c\) and Gaussian Dirichlet diagonal \(6\beta_c\), the hard endpoint is precisely the original finite free Ising model. First taking the containing Gaussian box to infinity at a fixed real source scale \(N\), the derivative exists. Then the Gaussian probe calculation gives
\[
 D'_0=C_{1/2}N(1+o(1)),\qquad C_{1/2}>0,
\]
at every real \(N\to\infty\). The more general fractional response scales as \(C_\Delta N^{3-4\Delta}\); that is a perturbation-response statement about a Gaussian field, not an original-Ising exponent restriction.

Root's additional GC35 strengthens the hard endpoint to a uniform local statement:
\[
 \|\operatorname{Law}_{\nu_{t,H}}(\operatorname{sign}\phi_K)
      -\mu_{\beta_c}^{\mathrm f}|_K\|_{\mathrm{TV}}
 \le C_{\beta_c}|\Lambda_{R+1}|t^{-1/2}
      +\sum_{x\in K}\langle\sigma_x\rangle_{\Lambda_R}^{+}.
\]
It holds for \(K\subset\Lambda_R\), \(H\supset\Lambda_{R+1}\), \(t\ge1\). The conditional one-site radial potential has curvature at least \(t+6\beta_c\); elementary covariance integration by parts gives a variance bound, then a uniform radial \(L^2\) estimate and an averaged edge-coupling error. Finite-kernel interpolation and critical plus-magnetization continuity finish the proof. Thus arbitrary joint \(H\uparrow\mathbb Z^3,\ t\to\infty\) converge on fixed cylinders to the exact critical free state. This supplies no growing-source or critical-mesh limit interchange.

At the hard endpoint, the first finite-graph correction after integrating radii generates positive interactions
\[
 \frac{J_{xy}J_{xz}}{2t}\sigma_y\sigma_z
\]
between two distinct neighbors \(y,z\) of \(x\). For cubic nearest-neighbor input these are genuinely distance-two interactions. This verifies that annealed amplitude fluctuations cannot be represented by a single temperature change, even close to hard pinning. The expansion error is only for a fixed graph.

## Failure and limitation

1. **Fixed magnitude and fair coloring are insufficient.** GC-A has both, spatial power-law covariance and full Gaussian scaling. The actual deterministic nearest-neighbor DLR law is explicitly absent.
2. **No Lee–Yang transfer.** Ferromagnetic signs conditional on radii do not establish the Lee–Yang/GHS/Lebowitz hypotheses for the annealed sign law or for arbitrary real pinning strength. No such property was used.
3. **No partition identification from a colored law.** The two exact three-vertex partition mixtures in Section 10 have identical colored spin law but distinct \(ES_4\), \(45/2\) versus \(27/2\). The pre-freeze draft's second number was manually corrected before the checker run; the exact enumeration confirms \(27/2\).
4. **No global monotone pinning deficit.** Even independent coordinates with \(d_1=1,d_2=100\), source \(2\phi_1+\phi_2\), have normalized deficit decreasing for large pinning. The exact derivative at \(t=100\) is negative, and the large-\(t\) correction is \(4582/(125t)>0\). This rejects a universal rule over all diagonals; the original uniform-diagonal path remains a separate question.
5. **The positive Gaussian insertion is an endpoint derivative.** It does not control the signed response integral GC44. A nonzero quadratic Gaussian component of \(\log|\phi|\) makes critical mass tuning a genuine additional issue; canceling that first component leaves higher-order tuning and path control unresolved.
6. **The local hard endpoint is not a macroscopic endpoint.** In GC35, fix \(K,R\), let the joint containing volume and pinning strength tend, then \(R\to\infty\). Applying the bound directly to the growing critical probe would require new estimates.
7. **The older boundary route was not recycled.** Targeted reads of information-flow.md and plane-projection-review.md identified its already recorded Gaussian boundary-sufficiency obstruction. No new claim is made there.

The next useful lemma would control the original uniform-coupling pinning response at the growing-source scale, with explicit critical tuning and an integrated signed lower bound, or would exploit the generated distance-two term in an original-Ising comparison. The present draft supplies exact formulas and scope, not that missing estimate.

## Source record

| Source | Precisely read/adopted scope | Retrieval reference available to root |
|---|---|---|
| Lupu–Werner, arXiv:1511.05524v1 | Complete six-page text. Finite conditional radius/sign/FK dictionary only; rederived from density. No loop-soup, VRJP, continuum cluster or partition-uniqueness theorem adopted. | turn179view0 |
| Biermé–Durieu–Wang, arXiv:1706.09326v1 | Strong/weak topology and generalized-field definitions; Theorem 2.3; Proposition 3.8 with proof; complete Section 5 through Lemma 5.3. | turn183view0; turn185view1; turn186view0; turn186view1 |
| Fortuin–Kasteleyn–Ginibre, CMP 22 (1971) | Proposition 1, its finite distributive-lattice lemma and full proof, pp. 91–93. Continuous rectangular Gaussian use is proved by a new explicit grid passage. | turn194view0 |
| Lodhia–Sheffield–Sun–Watson, arXiv:1407.5598v2 | Abstract and opening definition for terminology only. No theorem adopted; the discrete fractional model and all scaling calculations are derived in the draft. | turn188view0 |
| Own approved information-flow.md | Complete opening through IF3/its proof was read to match the fixed-cylinder critical-continuity input in GC35. No quantitative decay assumed. | Local source; inherited primary arXiv:1311.1937 |
| Own cluster-compensation.md | Relevant complete finite-sign cone proof and source-envelope argument inspected; the auxiliary proof uses its already proved Gaussian joint limit directly and does not import Lee–Yang. | Local source, batch005 |

Direct primary links:

- https://arxiv.org/pdf/1511.05524
- https://arxiv.org/pdf/1706.09326
- https://math.bme.hu/~balint/oktatas/perkolacio/percolation_papers/fortuin_kasteleyn_ginibre.pdf
- https://arxiv.org/pdf/1407.5598

Root should independently open any subagent retrieval intended for a final web citation. Repository proof links can instead cite the eventually published research artifact. Parent messages about peer fixed-rank tails and an exponent restriction were used only to adjust scope; their underlying peer proofs were not adopted in this work.

## Exact check

The stored output lists: 4 Gaussian chain matrix/conditional identities; equality of all 8 colored spin patterns; 6 cluster moment identities; 6 original finite-Ising path screening cases; 4 logarithmic Hermite identities; 12 Gaussian regression/quadratic-counterterm cases; 3 first Laplace coefficients; 160 hard-pinning interaction patterns on a path, triangle, square and six-leaf star; and 7 independent-site pinning formula checks.

The finite graph checks use arbitrary rational algebraic couplings or rational \(\tanh J\) as explicitly declared in the script. They are not calculations at a numerical approximation to the original \(\beta_c\).

## Review request

The independent reviewer is asked to check the complete proofs, especially:

- the current moment comparison with repeated physical labels and signed sources;
- the continuum normalization, Poisson alias bound, full real-mesh quantifier and all-moment/strong-\(\mathcal S'\) passage;
- lattice and continuum reflection positivity and the exact Möbius domain;
- the finite conditioning witness GC21, including continuous FKG and Schur complement signs;
- the precise countable-partition limit scope, with no limiting-edge identification;
- the Gaussian fourth-insertion coefficient and \(N^{3-4\Delta}\) response;
- root's volume-uniform fixed-cylinder hard endpoint and every order of limits;
- the hard-pinning generated pair coefficient and the limitations of the counterexample to monotonicity.

No optional checker rerun is requested. A concrete discrepancy should be repaired in the proof, with its previous value and effect preserved in the review/handoff, before any status upgrade.

## Review revision: the GC20 all-plus event

Independent reviewer cubic_amplitude006 identified one event-scope error in the GC20 proof, and root independently agreed on the same correction. A small-ball upper bound for a leading cluster contribution cannot be stated without intersecting the all-plus color event: negative leading values would otherwise be included. The proof now defines that event explicitly and states the two required probability inequalities. The rank-tail theorem, its constants and its scope are unchanged.

This revision changed exactly one paragraph of the mathematics draft. Its original identity is retained here: **47,358 bytes; SHA256 381f0240630682501f17e042ea15873a19ec743f90c39c084c8e3d7e4ccbb30a; Git blob 9a54ac87ec91c4e7dee91004b9eb87d4607a5f64.** The corrected identity is the table above. The handoff before this revision was 13,574 bytes, SHA256 543bc40568f028f9e33255784200756b373648e624737b85b1356a3b455a7fea, Git blob 9e037e4019e955d3e607b0682d4e60f0d7686f24.

The following two passages preserve the exact original and replacement text. Replacing the corrected passage by the original passage in memory restores the original mathematics-draft bytes and SHA256. Both checker files remain byte-identical; no checker was rerun. Status remains pending independent review, without an author-issued PASS.

### Exact original passage

Suppose the displayed tail tends to zero along a sequence. Decompose each of these \(p\) probe sums into its contribution from the selected first \(m\) clusters and a remainder. The common positive envelope and independent coloring bound each remainder variance by a fixed multiple of that tail. On the event that all selected cluster signs are plus, of conditional probability at least \(2^{-m}\), all their probe contributions are nonnegative. For \(t>0\), the probability that one leading contribution is at most \(2t\) is bounded by the probability its full probe has absolute value at most \(3t\), plus the probability its remainder exceeds \(t\). A union bound therefore gives a limiting joint positive-orthant probability at least \(2^{-m}\), after the sequence limit and then \(t\downarrow0\).

### Exact replacement passage

Suppose the displayed tail tends to zero along a sequence. At each scale write the \(i\)-th full probe as \(Y_i=L_i+T_i\), where \(L_i\) is its contribution from the selected first \(m\) clusters and \(T_i\) is the remainder. The common positive envelope and independent coloring bound each \(ET_i^2\) by a fixed multiple of that tail. Let \(A\) be the event that all selected cluster signs are plus. Its conditional probability is at least \(2^{-m}\), and \(L_i\ge0\) on \(A\). Consequently, for \(t>0\),
\[
 P(A\cap\{L_i\le2t\})
 \le P(|Y_i|\le3t)+P(|T_i|>t).
\]
Indeed, on \(A\cap\{L_i\le2t\}\cap\{|T_i|\le t\}\), one has \(|Y_i|\le3t\). The union bound therefore gives
\[
 P(Y_i>0\ \forall i)
 \ge2^{-m}-\sum_iP(|Y_i|\le3t)-2\sum_iP(|T_i|>t).
\]
After the sequence limit and then \(t\downarrow0\), this gives a limiting joint positive-orthant probability at least \(2^{-m}\).
