# Independent review of the actual contact innovation

Date: 2026-10-07, batch 9. Reviewer: augmentation_bridge, not the author of [contact-law-control.md](contact-law-control.md).

**Verdict: passed within the stated original-state, finite-projection and separated-response scope.** The reviewer read the complete manuscript, Sections 1–10 and CL1–CL41, then read the complete final text again after two minor clarifications. The subsequently displayed direct consequence CL38a and the CL16 typesetting repair were additionally read back at the final hash below. The covariance self-averaging, common Schwartz field construction, full real-scale innovation law and moments, moving-conditioning-field characteristic estimate, actual OS-null property, second block family and residual uniform-integrability boundary were independently reconstructed.

| Reviewed main-file identity | Value |
| --- | --- |
| SHA256 | b4c73dae2733f57b167e37142aa78cb0a5700bbf18b0c6986bf4229d5621410f |
| Git blob | d149f9b711a2ce3b621fafdb4edd893afe5d1eb6 |
| Bytes / lines at review | 32,852 / 517 |
| Header at the reviewed snapshot | Complete draft; independent non-author review pending |

The two clarifications were to choose \(0<a\le1\) in the abstract rare-tail example CL41, and to describe the residual as a weighted sum of bounded local spin functions. Both are present in the final full read, whose earlier hash was 35f02e041bae1b774cdd639ed0dc4cfc4d39084c1adb6c43cd3f356c27e8062d. The added CL38a states the same direct law consequence independently derived in review Section 8 below; its displayed proof passes. The CL16 change supplies a missing LaTeX line separator and changes no formula. No mathematical correction remains outstanding. Author–reviewer messages exchanged these clarifications; this is separate analytical review, not blind external refereeing.

Final administrative readback: the header now links this passed review, and Section 10 also calls the residual a weighted sum of bounded local functions. These two locations were read back in the 32,912-byte, 517-line file with SHA256 091179e862748e08f901ba44cdd29649f6be82ba8b863106d17cf652f1304e7c and Git blob ec5d3a76d16888a135f585f53540df350906e17b. The frozen proof identity above is retained; this readback changes no mathematical finding.

## 1. Imported input and what was independently checked

The actual model is the critical zero-field infinite free nearest-neighbor state. The review accepts its finite-set DLR property, cubic symmetry, native reflection positivity, and the already audited bounds
\[
 G(x)\le C(1+|x|)^{-1},\qquad
 \operatorname{Var}Q(a)\le C\|Pa\|_2^2,
\]
\[
 |\operatorname{Cov}(Q(a),Q(b))-\kappa\langle Pa,Pb\rangle|
 \le C D(Pa)^{1/2}D(Pb)^{1/2}.
\]
The statements H1–H4 in [hq-audit.md](hq-audit.md) and the ordinary/OS source normalization in [bond-source-limit.md](bond-source-limit.md) were checked directly. This review does not claim a second full reconstruction of the entire historical HQ spectral proof.

The stronger peer energy spectrum is not needed once these own-unit inputs are supplied. The periodic block geometry and all coefficient calculations needed from the peer construction were independently reconstructed from CL1 and CL9–CL16. The review does not describe the author's full reading of all four old peer files as a new full reading by this reviewer.

The following primary sources were directly reopened:

- [Fortuin–Kasteleyn–Ginibre, Commun. Math. Phys. 22 (1971), 89–103](https://math.bme.hu/~balint/oktatas/perkolacio/percolation_papers/fortuin_kasteleyn_ginibre.pdf), Proposition 1 and its association scope. Finite ferromagnetic Ising weights obey the lattice condition; the free cylinder limit preserves association.
- [Adamczak–Kotowski–Polaczyk–Strzelecki, arXiv:1809.03187v1](https://arxiv.org/html/1809.03187v1), the coupling convention (2.1), row-sum condition (2.3), and Theorem 2.2. This checks the stated reason that its concentration theorem cannot be imported at the actual critical coupling.

All subsequent arguments of the new manuscript are checked below. No new simulation, finite fit or numerical approximation is used as proof.

## 2. CL5–CL8: covariance of arbitrary local cylinders

The factor \(1/2\) in \(c_x(f)=\operatorname{osc}_x(f)/2\) is correct. Changing a spin from \(-1\) to \(+1\) changes \(L_f\) by \(2c_x(f)\), which dominates the absolute change of \(f\). Thus both \(L_f+f\) and \(L_f-f\) are increasing.

Apply FKG to
\[
 (L_f+f,L_g-g),\qquad (L_f-f,L_g+g).
\]
Adding their two nonnegative covariances gives
\(2\operatorname{Cov}(L_f,L_g)-2\operatorname{Cov}(f,g)\ge0\).
The two same-sign choices give
\(2\operatorname{Cov}(L_f,L_g)+2\operatorname{Cov}(f,g)\ge0\).
The stated bound CL5 follows, using the actual zero spin means. It works for arbitrary real cylinder functions, not only increasing ones. It assigns no positive-association property to bonds.

If the two functions have fixed finite supports, their translates have covariance bounded by \(C(1+|x-y|)^{-1}\). Large separations use the spatial \(G\) bound; finitely many near displacements are absorbed into the constant. Consequently every fixed finite list of local matrix entries has this mixing bound on every periodic sublattice. No implication from full translation ergodicity to sublattice ergodicity is needed.

For the weighted covariance sum, take absolute values only after expanding the variance and use
\[
 |a_xa_y|\le C N^{-6}
 (1+|x|/N)^{-8}(1+|y|/N)^{-8}.
\]
The first weighted lattice sum is \(O(N^3)\). Uniformly in \(x\), the convolution with \((1+|x-y|)^{-1}\) is \(O(N^2)\): the region \(|x-y|\le N\) has that kernel mass, and outside it the kernel is at most \(N^{-1}\). The resulting order is \(N^{-6}N^3N^2=N^{-1}\), including arbitrary finite subsets of the sublattice. This verifies CL8 and its use with signed covariance-entry coefficients.

## 3. CL9–CL15: one actual field and finite conditional independence

The three unshifted blocks have anchors \(0,4e_0,8e_0\) modulo \(12\mathbb Z^3\). Their nearest distinct endpoints are separated by three lattice units. No nearest-neighbor Hamiltonian edge or observable edge can touch two block interiors.

The finite union at \(|12z|_\infty\le N^2\) is chosen once at each real \(N\), independently of the test. Conditional expectation of each bounded lattice \(Q(x)\) with respect to that same outside sigma-field defines common coefficient versions. The sampled Schwartz sum is absolutely convergent for every configuration, so coefficientwise conditioning commutes with it. This constructs genuine random linear tempered distributions \(\mathcal M_N,\mathcal E_N\); it does not define unrelated finite-dimensional conditional means.

The coefficient of \(B_j(x)\) in \(N^{-3/2}\sum h(x/N)^{\mathsf T}Q(x)\) is exactly
\[
 \tfrac12N^{-3/2}
 \bigl[(Ph)_j(x/N)+(Ph)_j((x+e_j)/N)\bigr].
\]
Both the factor \(1/2\) and the forward shifted test are required. Partitioning edges into those touching each selected block and those wholly outside therefore gives CL13 without double counting.

Finite-set DLR on the finite union factors over its blocks. Every block conditional law depends only on its own ten nearest outside neighbors. Those neighbors lie outside every selected block. The conditional mean of its touching-edge polynomial is consequently the same function when conditioning outside the whole union or outside that one block. This proves CL14 as an equality of actual local conditional versions, including the information needed later for ordinary and OS orthogonality.

The enlargement to \(O(N^6)\) selected sites does not change the weighted power count. The uniform bounds
\[
 d_{N,e}\le C N^{-3/2}(1+|b_e|/N)^{-4}
\]
give sums of squares, cubes and fourth powers of orders \(1,N^{-3/2},N^{-3}\), respectively. Full lattice summation dominates the finite selected subset. These bounds hold uniformly for all real \(N\ge1\), and all finite sums in the conditional product calculation remain finite.

## 4. CL16–CL23: the coefficient is deterministic and scalar

A two-site nearest-neighbor block has eleven distinct touching edges, consisting of three in its own direction and four in each other direction. It has ten distinct outside neighbors. Thus every entry of its conditional covariance matrix \(T_i\) is a bounded function of a fixed finite list of spins.

Cubic permutations send \(T_i\) to the correspondingly permuted \(T_{\pi i}\). After expectation and summing over the three equally dense periodic families, the matrix
\[
 \mathsf C=12^{-3}\sum_i ET_i
\]
commutes with all coordinate permutations. Its real symmetric form is \(aI+b\mathbf1\mathbf1^{\mathsf T}\). Restriction by \(P\) therefore yields one deterministic coefficient \(\tau\), with exactly the normalization CL19. The physical anchor offsets do not change this conclusion: translation invariance fixes the local means, and their Riemann sums all have density \(12^{-3}\).

The conservative density bound \(e^{-24\beta_c}\) relative to the four-state uniform law is valid. There are only eleven touching Hamiltonian edges, so twelve is a permissible upper count. For a trace-free vector \(u\), the local polynomial has the exact form
\[
 u_i st+a s+b t.
\]
Minimizing the square over the centering constant, then comparing the conditional law to the uniform law, gives variance at least \(e^{-24\beta_c}u_i^2\). Summing over \(i\) proves
\[
 \tau\ge12^{-3}e^{-24\beta_c}.
\]
This is an actual finite-cylinder coefficient lower bound, not a coefficient selected after passing to a field subsequence.

For the conditional covariance expansion, each physical edge coefficient differs from its block-center approximation by
\[
 O\bigl(N^{-5/2}(1+|b|/N)^{-4}\bigr).
\]
Multiplying with the leading \(N^{-3/2}\) coefficient and summing all finitely many local covariance entries gives a per-block error
\(O(N^{-4}(1+|b|/N)^{-8})\). Its total is \(O(N^{-1})\), uniformly in the outside spin configuration. This verifies the deterministic remainder in CL22.

The expected principal sum is a translated sublattice Riemann sum with an \(O(N^{-1})\) error. The omitted physical tail starts at radius comparable to \(N\); its \((1+|u|)^{-8}\) integral is \(O(N^{-5})\), already smaller than that error. The centered principal sum has variance \(O(N^{-1})\) by CL8. Hence
\[
 \|V_N(h,g)-\tau\langle Ph,Pg\rangle\|_2
 =O_{h,g}(N^{-1/2}),
 \qquad
 EV_N(h,g)=\tau\langle Ph,Pg\rangle+O_{h,g}(N^{-1}).
\]
These are the two distinct rates asserted in CL23. The proof neither assumes an even-cylinder \(r^{-2}\) theorem nor uses an unproved periodic ergodic assertion.

## 5. CL24–CL29: conditional approximation, strong topology and moments

For a conditionally centered \(\xi\in[-d,d]\), convexity yields the conditional bound \(Ee^{t\xi}\le\cosh(td)\le e^{t^2d^2/2}\). The finite conditional independence and square sum from CL15 prove CL24 uniformly in the outside configuration.

For a fixed real linear combination of tests, each conditional characteristic factor differs from \(e^{-\operatorname{Var}(\xi\mid\mathcal F_N)/2}\) by at most a constant times \(E(|\xi|^3\mid\mathcal F_N)+d^4\). Telescoping the finite products uses only that both sets of factors have modulus at most one. Thus the total error is \(O(N^{-3/2})\), exactly CL25.

The conditional covariance for a real linear combination is nonnegative. The exponential is Lipschitz on this half-line, so the \(L^2\) estimate in CL23 gives the stated \(L^1\) error \(O(N^{-1/2})\) in CL26. In particular it is uniform after multiplication by any outside-measurable \(Z_N\) of modulus at most one. This is the needed factorization statement; a bound on the modulus of an unconditional characteristic function would not suffice.

The claimed strong-topology tightness can be justified explicitly. Let \(\psi_\nu\) be a three-dimensional Hermite basis, with \(\lambda_\nu=2|\nu|+4\), and let \(A=-\Delta+|x|^2+1\). Weighted \(H^2\) Sobolev embedding bounds
\[
 \sup_x(1+|x|)^4|\psi_\nu(x)|
 \le C\sum_{\substack{|\alpha|\le4\\|\beta|\le2}}
         \|\partial^\beta(x^\alpha\psi_\nu)\|_2
 \le C\lambda_\nu^3.
\]
The last step follows from the Hermite creation/annihilation identities for words of at most six multiplications or derivatives. There are \(O(\ell^2)\) indices with \(|\nu|=\ell\).

With the convention
\[
 \|T\|_{-r}^2=\sum_\nu\lambda_\nu^{-2r}|T(\psi_\nu)|^2,
\]
CL27 gives \(E\|T_N\|_{-5}^2\le C\sum_\nu\lambda_\nu^{-4}<\infty\), for each of the three vector fields. Balls in this space have compact closure in the \(-6\) Hermite space. Its injection into strong \(\mathcal S'\) is continuous: a bounded Schwartz set has uniformly bounded \(+6\) norm. One can apply the usual Hilbert-space tightness argument there before taking this continuous injection. Thus no weak-topology replacement for the requested strong distribution topology occurs.

CL26 identifies the innovation characteristic functional uniquely. Tightness then proves the full real-scale field-law limit CL28. Conditional sub-Gaussian bounds give uniform moments of any order for every real Schwartz test. Hölder controls a finite product by a moment of order larger than its degree, so the finite mixed moments also converge.

The residual is measurable with respect to the same \(\mathcal F_N\). On any residual law subsequence, inserting its characteristic function as \(Z_N\) in CL26 proves joint independence in CL29. Each contact-field law limit therefore has the stated deterministic-\(\tau\) factorization after a further residual extraction. Neither this argument nor the covariance limit identifies the residual law.

## 6. CL30–CL32: what is required for magnetic independence

The microscopic condition is exactly \(N^3\lambda_N^2\to0\). Given the outside sigma-field, the residual randomness of a magnetic test is a sum of conditionally independent two-spin terms. Their variances are bounded by a constant times the sum of their squared deterministic coefficients. The full Schwartz lattice-square sum is \(O(N^3)\), although the conditioning set contains \(O(N^6)\) spins.

Consequently CL31 follows without a fixed power assumption. Replacing each magnetic test by its conditional mean in a characteristic function costs
\(O((N^3\lambda_N^2)^{1/2})\). After that replacement, the whole factor involving the magnetic tests and residual tests is outside-measurable and CL26 applies.

An existing magnetic field-law subsequence remains an explicit premise. Joint tightness of the fields and the finite joint characteristic identity prove independence of \(W_\tau\) from the **whole pair** \((\Phi,Y)\), not merely vanishing odd-even covariance. Nothing here provides mixed-moment convergence involving \(Y\) or the full contact field.

## 7. CL33–CL35: exact support and actual OS nullity

The local conditional equality CL14 implies
\[
 E[\xi_{N,e}(h)H]=0
\]
for every integrable observable measurable outside that individual block. It holds before a scale limit. The displayed dependence on outside neighbors is crucial: conditioning on a much larger set of blocks has not made the local mean nonlocal.

For a compact test with fixed positive physical gap from a native reflection plane, all active blocks, their touching edges and all neighbors entering their conditional means lie strictly in the positive half-space for large \(N\). Inactive blocks far away do not affect these observables. Thus all three smeared functions are finite positive-half cylinders in the actual reflection-positive algebra.

For any positive-half cylinder \(F\), \(\theta F\) lies outside every active positive block. Summing local orthogonality proves CL34. Taking \(F=\mathcal E_N(h)\) gives squared OS norm exactly zero, and taking the other permitted \(F\)'s proves equality of OS classes, squared norms and pairings in CL35. The argument does not require the periodic block family to be reflection invariant.

This removes a quantified ordinary contact noise while preserving the same separated **linear** response. It leaves the raw \(O(N)\) OS squared-norm bound unchanged. The residual generally contains local spin functions beyond a linear nearest-neighbor bond source; equality of source exponentials or higher responses is not asserted. A zero response is not made nonzero by subtracting an OS-null vector.

## 8. CL36–CL38: residual variance and the second family

Ordinary conditional centering gives exact cross orthogonality between the residual and every innovation test. Combining the actual prelimit covariance limit with the innovation covariance estimate proves CL37 with error \(O(N^{-1})\). No law-limit moment passage is being used for this calculation.

Translate the periodic family by \(4e_1\). The second-coordinate residues of unshifted endpoints are \(0,1\), and those of shifted endpoints are \(4,5\), modulo twelve. Their minimum cyclic separation is three. Hence the two families have no connecting Hamiltonian or observable edge, even across different periodic cells.

Conditional on the outside of their finite union, all blocks are independent and each touching-edge conditional mean is the same local function as before. The union innovation is therefore exactly
\(\mathcal E_N+\mathcal E'_N\). These two terms are orthogonal; the union residual is orthogonal to both. Translation invariance gives the same covariance limit \(\tau\) for the second family. Passing the **prelimit** variance inequality to its already proved limit gives
\[
 \kappa\ge2\tau,\qquad \kappa-\tau\ge\tau>0.
\]
The joint conditional characteristic calculation gives two independent white-noise limits, independent of the union residual.

One direct consequence already contained in this joint statement is useful for interpreting its scope. For any law limit \(Y\) of the first residual, take a further subsequence on which the union residual converges to \(Z\). Then
\[
 Y\ \stackrel{\rm law}{=}\ Z+W'_\tau,\qquad Z\ \text{independent of }W'_\tau.
\]
The uniform second-moment bound supplies uniform integrability of first moments, so \(Z\) and \(Y\) are centered; Fatou gives finite second moments. Therefore, for each real test,
\[
 \tau\|Ph\|_2^2
 \le \operatorname{Var}Y(h)
 \le(\kappa-\tau)\|Ph\|_2^2.
\]
The upper bound is Portmanteau, not covariance equality. This consequence does not require square uniform integrability and does not identify \(Z\). The manuscript's cautious statement that a further contact component remains is correct.

Only a finite second family has been constructed. Its existence does not provide arbitrarily many disjoint families or an admissible infinite conditional-projection iteration.

## 9. CL39–CL41: the exact uniform-integrability boundary

The scalar truncation inequality used in the manuscript is valid. If \(|x+y|>R\), at least one summand exceeds \(R/2\). If only one exceeds the threshold, it dominates the absolute value of the other and its squared value times four controls the sum; if both exceed it, the squared triangle bound suffices.

Applying this inequality to \(\mathcal Q_N=\mathcal M_N+\mathcal E_N\) and in the reverse direction proves the equivalence CL39, since the innovation has uniformly bounded moments beyond order two. The \(L^p\) equivalence CL40 follows from the ordinary triangle inequality. Uniform bounds on compact real-scale intervals follow from bounded lattice variables and absolute Schwartz summability.

For finitely many tests, uniform integrability of their individual squares controls cross products by uniform absolute continuity and Cauchy–Schwarz. It would justify passage of the covariance equality to their joint law limits. The manuscript does not assert that premise.

The final calibration has \(0<a\le1\), so its probabilities are valid for every integer \(n\ge1\). The rare symmetric values \(\pm n\) have fixed second moment \(a\), while their probability tends to zero. Addition of an independent Gaussian therefore preserves a deterministic Gaussian factor but loses \(a\) from the limiting second moment. The example is correctly confined to the logical implication; it is not an Ising counterexample or a replacement for the actual DLR construction.

## 10. Screened concentration theorem and final scope

The primary concentration paper has density
\(\exp(\frac12\sum_{i,j}J_{ij}\sigma_i\sigma_j-\sum_i h_i\sigma_i)\)
and requires \(\max_i\sum_j|J_{ij}|\le1-\rho\) for some \(\rho>0\). With the present unit-coupling nearest-neighbor convention \(J_{ij}=\beta_c\), its interior row sum is \(6\beta_c\).

The self-avoiding high-temperature path count \(6\cdot5^{n-1}\) makes correlations to a distant boundary vanish when \(5\tanh\beta<1\). Thus \(\beta_c\ge\operatorname{arctanh}(1/5)>1/6\), excluding that stated row-sum assumption. This is a valid scope screen of the cited theorem, not a disproof of any possible critical anisotropic concentration estimate.

The accepted new conclusions are the actual common projection, deterministic innovation covariance, full real-scale Gaussian innovation law with all finite mixed moments, joint independence under the explicit magnetic normalization condition, exact separated-response and OS-class preservation, and the residual contact/UI interface. The full contact field is not identified as Gaussian; its square uniform integrability is not proved. The magnetic non-Gaussian amplitude, finite stress norm, Ward identity, fixed pure-power limit and special conformal covariance remain unresolved.
