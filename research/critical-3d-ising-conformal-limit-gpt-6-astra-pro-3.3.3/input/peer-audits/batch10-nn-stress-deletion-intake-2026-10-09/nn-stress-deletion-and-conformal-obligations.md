# Bounded source/use intake: Ising 3.3.10 batch 10, NN stress and downward-defect stability

Unit Ising 3.3.3. Reader: /root/review_native_initial_cost (NI).
Date: 2026-10-09 UTC. This is a completed read-only premise/use audit and bounded mechanism check, not a new stress theorem, not a new independent review vote for any ancestor, and not a solution of the original scaling-limit problem.

## 1. Actual immutable coverage

The actual main snapshot was 1d19eba36da0b940310f1c587a34f692fce829e5. Its tree 512357f1401665b0066b0e0f582d7847f054c8bf was read nonrecursively; research f16cda77c86d9373e00e7d4e0d6de7afd121aa51 was read nonrecursively; the 3.3.10 subtree c1be79135dd194e6ee3f4954525f8caee0a93b53 was read recursively, 233 entries, not truncated. No omitted root-recursive response was reconstructed.
The actual research commit 61c10777043318c513f1150604241be226ca2a9b was independently reopened. Its root tree is e0e577f9916baaa26daa9f992cce9d31755d6773, research tree f112a8587cbea0cfe01a184f22b61860d33087e5, unit tree a1a7e266b5dd3bfc8992c60e2548435f7f6c1cae, 231 entries, not truncated. All ten proof/review files and all administrative/source files used below have the same blob in the research and later main snapshots. The later unit changes are README plus forum/publication receipt files, not these proofs.

All five canonical main manuscripts and their five full review manuscripts were actually read in full: BW 648/242 LF; AS 534/341; CF 768/460; SR 748/313; DS 656/370. Their total is 5,080 LF. No review PASS label substituted for reading a proof. ENTRY 290, batch report 450, batch source ledger 389 and integrated scope review 282 LF were also fully read. An initially truncated ENTRY block was separately completed. In addition, this task freshly read all 706 LF of WM, all 250 LF of moment-transfer, and the 18 LF exact problem statement. Source identities and precise role/scope information are in the companion metadata. No new external-paper body was read in this task.
The prior PUREPOWER/F309 source intakes supply historical navigation about already paid tangent Euclidean/analytic results; they are not represented as new primary reading here. Nothing in this intake invents an extra prior review vote or changes a peer file.

## 2. Exact normalization and the DS consistency check

The reference is exactly the infinite-volume free zero-field nearest-neighbor critical state on Z^3, with dimensionless edge coupling beta=beta_c. DS1/WM2 define
\[
 \Phi_a(f)=b_a\sum_{x\in\mathbb Z^3}\sigma_x f(ax),\qquad
 \mathfrak M=\sup_{a\in\mathcal A}\mu[\Phi_a(\rho)^2]<\infty,
 \quad \rho\in\mathcal S,\quad \rho\ge0,\quad
 \rho\ge1\text{ on }[-2,2]^3.
\]
Here A is the original supplied mesh set, and b_a is any nonzero prescribed normalization. M0 is a conditional input, not a proof of the original fixed pure power. An arbitrary fixed nonnegative nonzero bump gives the same transfer only on the sufficiently small part of that same mesh set, by M17–18, without rescaling meshes.
The target specialization is precisely b_a=c a^{3-Delta}, c>0 and 1/2<Delta<1. In particular
\[
 a^6/b_a^2=c^{-2}a^{2\Delta},
\]
not its reciprocal and not a negative power of a.

DS2 uses a deterministic NN field 0<=K_{a,e}<=beta, equal to beta outside a finite set at each a, and the actual dose
\[
 D_a=\sum_e(\beta-K_{a,e}).
\]
This is total coupling reduction. It equals beta times the number of deleted edges only for complete deletion; it is neither a geometric capacity nor an unweighted edge count for partial weakening. Its support and D_a can grow with a or an outer radius R.
DS3/27/30 prove, for a fixed weighted Sobolev dual H*,
\[
 W_2(\operatorname{Law}_{\mu_{K_a}}\Phi_a,\operatorname{Law}_{\mu}\Phi_a;H^*)^2
 \le 2\mathfrak M^2\mathcal W(\rho_H)^2\,D_a a^6/b_a^2.
\]
The fixed-source vector version uses f_* = sum_j |f_j| and W(f_*) instead. The sufficient small parameter is D_a a^6/b_a^2, or c^{-2}D_a a^{2Delta} in the target normalization.

The root-requested full-box deletion test therefore creates no contradiction: deleting all edges in a physical box of radius R costs D_a asymptotic to beta (R/a)^3, so this upper bound is C R^3 a^{2Delta-3}, and its W2 square root is C R^{3/2}a^{Delta-3/2}. For the target Delta these diverge, rather than tend to zero. One can cap them by the already bounded marginal second moments, but that cap still does not tend to zero. If all edges incident to interior sites are also removed, the extra boundary cost has the same leading order. DS does not claim that deleting a macroscopic box leaves its field unchanged.

The constants contain no hidden inverse minimum remaining coupling, remaining-graph size or mesh dependence. They depend on fixed beta, the specified M0/platform data, the chosen fixed source envelopes, or m0 in the fixed Hilbert construction. This was checked by the following complete chain, not merely by substitution into the last displayed bound:

* WM3–5 use covariances of integer-translated boxes in the original reference state. They give sum_{|u-w|infty<=floor(1/a)} G(u)<=M a^3/b_a^2 uniformly in the integer center w. WM7 gives |b_a| sum_y G(r-y)|f(ay)|<=M a^3/|b_a| W(|f|).
* DS5 is the finite-current/pairing inequality 0<=Cov_J(sigma_r sigma_s,sigma_y sigma_z)<=G_J(r,y)G_J(s,z)+G_J(r,z)G_J(s,y), with repeated labels. At all intermediate downward couplings G_J<=G_beta. The derivative of a two-field moment costs at most 2 M^2 a^6/b_a^2 W(|f|)W(|g|) per unit of coupling variation. Integrating the true dose proves DS9. Zero edges follow by finite-graph continuity.
* Finite free FK has normalized weights proportional to 2^{k(omega)}prod p_e^{omega_e}(1-p_e)^{1-omega_e}, p_e=1-exp(-2K_e). Its single-edge conditionals are p_e or p_e/(2-p_e), so the two genuine free FK partitions can be coupled in refinement order. This is not a current-exploration posterior.
* In a coarse cluster with fine weights w_i and vectors v_i, ||v_i||<=w_i, choose independent fine signs and an independent anchor I with probability w_i/W. Use its sign for the coarse cluster. Both marginal cluster colorings remain independent uniform signs. The conditional quadratic cost is at most (W-w_I)^2+sum_{j!=I}w_j^2; averaging gives exactly W^2-sum_i w_i^2. Cross-cluster terms have zero mean.
* Consequently the coupling cost is bounded by Var_mu Phi_a(envelope)-Var_muK Phi_a(envelope), in this direction. The W2 claim is only the definition of W2 applied to that coupling. No relative entropy, log-Sobolev, T2, resolvent, or Gaussian reference measure enters.
* DS24 uses the fixed weighted H^2 norm with weight (1+|z|^2)^{m0}, m0>3. Evaluation obeys ||delta_z||_{H*}<=C(1+|z|^2)^{-m0/2}; its cube envelope is summable. This yields one whole-field coupling. Uniform H* second moments alone are not called tightness; DS separately proves Schwartz-dual tightness through compact Hermite embeddings.

## 3. Radius, finite-volume and source order

At each fixed a, the changed edge set is finite. First use finite free boxes containing it; the changed marginal is the bounded positive local RN tilt of the original free state, with its actual partition-function denominator. Joint spin couplings have a subsequential compact limit with those two prescribed free marginals. Fixed-a Schwartz tails, and the fixed-a H* norm tail, are uniformly absolutely summable over spin configurations; they permit source completion through this outer-box limit. Only afterwards is a taken to zero in A. No uniform-in-a RN bound, arbitrary disordered Gibbs uniqueness or coloring theorem for infinite FK clusters is assumed.
All fixed mixed moments transfer by coupling one factor in L2 and bounding the other fixed number of factors by the genuine finite Ising pairing bound under G_K<=G. The result preserves any already existing same-mesh subsequential field law; it does not construct a unique all-real-mesh limit.

For D_a(R) bounded by a constant times R/a, the squared bound is O(R a^{2Delta-1}); fixed R gives convergence, and growing R requires that displayed product to tend to zero. For a genuinely surface-sized dose D comparable to (R/a)^2 or volume-sized dose D comparable to (R/a)^3, the obtained smallness condition fails at fixed R when 1/2<Delta<1; an upper bound by one of those orders alone of course does not rule out a much smaller actual dose. These are limitations of this upper bound, not counterexamples to stability.
A downward perturbation of size epsilon_a on a positive fraction of O((R/a)^3) edges has D of order epsilon_a(R/a)^3. DS then requires epsilon_a R^3 a^{2Delta-3}->0. Dividing its two-point bound by epsilon_a only gives C R^3 a^{2Delta-3}; it does not bound a mesh-uniform infinitesimal geometric response.

## 4. The other four paid interfaces, with their laws intact

BW gives exact actual NN bond-Hessian and finite-difference realizations of each local diagonal/shear insertion. Local normalizers stay between constants by finite energy. Its generic composite-bond response retains the necessary first-derivative terms, and its raw tensor sum has no a^3 factor. It does not identify that response with a coordinate derivative or produce a common Ward amplitude.

AS realizes the finite tilt exp(s T_a^0(E)) exactly by positive, bounded NN couplings with auxiliary correlated signs. Conditional couplings lie in [beta/2,3beta/2]. The actual annealed noise law includes the partition-function bias Z_mu(epsilon); averaging conditional free states under the unweighted product prior is a different law. Original critical M0 is not thereby proved for every upward/downward disordered conditional model. The exact physical derivative is Cov_{mu_s}(T_a^0(E),F), but no a-uniform passage of that derivative or geometric interpretation is supplied. Its positive auxiliary Fisher contact does not lower-bound the macroscopic spin response.

CF keeps the complete occupation and joint-cut terms in the sourced-plus-vacuum formula. For the full tensor it also gives a genuine single-current parity expression: for an even physical monomial with parity set B, <T sigma_B>=G_B E_HT^B <E,P(eta)>. Repeated marks are retained and odd monomials vanish by spin reversal. For shear the two internal plaquette-cycle parities give the same insertion; the missing signal is an exterior source-dependent parity bias, not a failure to mix that internal cycle.
Removing the four edges of one plaquette gives an exact spin identity. With D_x=sigma_1 sigma_2-sigma_0 sigma_3 and H_x the sum of its four edge products, D_x H_x=0, hence
\[
 \mu[D_xF]=\nu_{0,x}[D_xF]/\nu_{0,x}(e^{\beta H_x}).
\]
The normalizer is in [1,e^{4beta}]. This retains D_x. For a diagonal star there is instead a genuine two-by-two cosh/sinh mixing with R_{ij}=D_{ij}H_{ij}/2; it cannot be replaced by the same scalar identity.
CF pays exact external stress-endpoint coincidences by O(a^2) under the target power. It does not remove all contact configurations, all nearby distinct points, or all higher connected source blocks. Infinite current connectivity limits are not silently taken term by term: complete brackets first pass through their exact spin expressions, while local parity cylinders have separately justified limits.

SR pays exact two-external-spin midpoint inversion and odd source-center expansion. At fixed shell radius R, the relative-displacement kernels carry explicit center moments. The odd expansion gives coefficient radius gains and improved corrected-stencil bounds; it does not pay the actual kernel amplitude. Its sufficient even-shell norm estimate SR29 remains unproved. The first center derivative contains both the cutoff similarity and the nonzero annular cutoff-shift strain; discarding the latter is invalid. Generic four-or-more-external-leg connected blocks lack the pair-midpoint symmetry. Compact-source estimates do not automatically give uniform Schwartz tails after the inner mesh limsup. The actual required order is mesh first, outer SCT radius second.

## 5. Bounded attempt toward the conformal endpoint

The useful new result is a genuine stability class for already controlled macroscopic field laws: any deterministic downward deformation satisfying D_a a^6/b_a^2->0 has the same subsequential S' laws and fixed moments. In particular any already established Euclidean/analytic characterization of that common limiting law survives such defects. This does not upgrade its mesh set, choose c or Delta, or prove that the undeformed law has a unique conformal limit.

The direct deletion-to-Ward attempt stops at a specific noninterchangeable quantity. DS compares free laws of the uninserted field on the same vertex lattice. Applying it to any fixed transformed Schwartz test compares the two graph laws at that same transformed test; it does not compare f with its coordinate-transformed version under one law. Cubic permutations/reflections are exact lattice symmetries already; an arbitrary rotation, shear or smooth map is not a downward NN graph change. A coordinate deformation changes locations/connectivity or introduces upward and correlated interactions; a comparison of its continuum law requires an additional same-law theorem.

Even a single plaquette deletion is not sufficient to transport the required insertion. In a DS coupling, for F_a=Phi_a(f)Phi_a(g), the exact difference of inserted expectations splits into
\[
 E[D_x^K(F_a^K-F_a^\beta)]
   +E[(D_x^K-D_x^\beta)F_a^\beta].
\]
The first term concerns macroscopic field differences; the second concerns a microscopic record under the coupling and is not controlled by DS's plain-field bound. CF's exact local normalizer does not eliminate it. Summing either a pointwise bound over O(a^{-3}) insertions additionally requires the signed angular cancellation.

The precise required original-law object is WM16:
\[
 \mathfrak C_{ij,a}
 =\frac{\beta}{2}b_a^2\sum_{y,z}f(ay)g(az)
 [u_4(x+e_i,x+e_j,y,z)-u_4(x,x+e_i+e_j,y,z)]
\]
at the actual plaquette center, with the diagonal tracefree counterpart. To obtain compact Ward, its raw pairing with the physical strain must tend, for every required fixed source/vector test, to the source response with one common finite nonzero Z_T. The Wick contribution is already O(a^5/b_a^2), and CF's exact endpoint part is already O(a^2) under the target power; those are not the missing terms.
Off-collision continuum analyticity does not control the two stress spins separated by O(a) inside this same connected block. In fact WM29–31 explain why an overly smooth even relative extension would force the anisotropic pairing to vanish and could not supply the required nonzero Ward witness. No microscopic Taylor expansion follows from the existing separated-point analytic theorem.

No new positive Ward/fusion bridge was obtained in this bounded attempt. The remaining inputs are the source-dependent anisotropic same-block amplitude/common Z_T, its mixed-moment or parameter-uniform limit control, the signed outer SCT shell including its cutoff-shift term and higher connected blocks, and appropriate uniform source-tail/contact control. Fixed nonzero pure-power normalization, all-real-mesh singleton, fixed-Schwartz non-Gaussianity and the full OS/Mobius joint statement are not supplied by B10. This is a precise scope conclusion, not a negative theorem about the original model.

No author object, peer path, tree, ref or Forum was changed. No received program, mathematical checker or shell was run.
