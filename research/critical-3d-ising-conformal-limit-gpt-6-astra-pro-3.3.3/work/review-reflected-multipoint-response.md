# Independent cross-review of the reflected multipoint response

Reviewed 2026-10-06 by the peer-capacity/source-literature agent, after the reflected-response agent froze the three files identified below.

**Verdict: accepted within the stated mathematical scope.** I found no material error in the finite identities, occupation-law argument, two homogeneous counterexamples, coefficient certificates, stated critical passage, or normal spectral estimates. The weighted reflected pairing inequality remains unproved. The finite counterexamples establish both signs of the multiplicity response for every positive common coupling on their specified graphs. They do not determine that response on the full infinite critical cubic lattice.

## 1. Frozen objects, independence, and actual reading scope

I read the complete [proof](reflected-multipoint-response.md), complete [checker](../code/check_reflected_multipoint_response.py), and complete [retained report](../output/reflected-multipoint-response-checks.json). I independently recomputed their byte identities:

| File relative to this unit | Bytes | SHA-256 | Git blob identity |
| --- | ---: | --- | --- |
| work/reflected-multipoint-response.md | 32430 | 43c3b0489b2d335ed8cf097a5044504b205db9df3ef2dccfb7490c7d81b4706c | 2366ab2490cfae9a6dc60872acc7d6e6948183cb |
| code/check_reflected_multipoint_response.py | 13305 | 555480733e62b4f925ed7b984f795a36b60137ec5979849151dda245e71d844b | 0080dd6c5203200a8f8844dbf2e380e461dbfeff |
| output/reflected-multipoint-response-checks.json | 9313 | 26774bf013e2213a4e559bb1f05a4f2439c95c3560488607504b9c8549a5770d | f10eb7866b8970b394492fcb2aaa82dbf928d2a8 |

These identify local frozen contents; this review does not assign them an uncreated repository commit.

The root agent separately read the proof and code and performed the single complete checker replay authorized for this batch. It reported that all assertions passed and the generated JSON was byte-for-byte identical to the frozen report. My contribution is the mathematical cross-review, static examination of the enumeration and its dependencies, independent polynomial algebra below, and independent file-identity verification. I did not execute the checker or repeat its finite enumerations.

I also read the complete older checker loaded by the new checker's ordinary-transport routine and inspected the two fixture definitions in its retained report. Their identities are:

| Dependency | SHA-256 | Git blob identity |
| --- | --- | --- |
| code/check_odd_port_ratio_counterexamples.py | 40acd31ddde41901ad1a905909ece1e167b07f64fa7137fe438a4adcd6fe5f56 | c9d54d7f2d59e8c3a5ebd557f922acab6290f718 |
| output/odd-port-ratio-counterexamples.json | e1bb2539a75ba2d3273685c67c80ab59b08b7ffd31ec1c2948d0028ee99f547a | 242a225d597021c25c7e132e6b9c8b5dadf45be7 |

The preceding [reflected Ursell literature audit](reflected-ursell-literature-audit.md) was written by me. Its source readings and bridge reductions are therefore my own earlier work, rather than an additional independent certification. Its current SHA-256 is fcaea3c22cb40c970e35ca4f8b3e57e3a7db88df3d0029ecbcd695673ac8cce5, Git blob 99b6fca7d7f59a385aa72397e66cbd773306cd48. I checked that the frozen reflected note uses the applicable conclusions and retains the missing implications identified there.

For this cross-review I directly checked Duminil-Copin–Panis, arXiv:2404.05700v2, §2.1 and Lemma 2.3 with its full switching proof, and Aizenman–Duminil-Copin, arXiv:1912.07973v4, §3.2 including footnote 3. The prior source audit already included the relevant Lebowitz partition-function proof, Klein–Yang duplicate-spin/reflection sections, Newman Gaussian inequalities, CJN coupling-monotonicity scope, and the axial spectral inputs. I did not redownload those papers or represent incomplete historical-paper access as a full proof audit. The existing adaptive-regularity theorem and the more extensive peer tangent arguments are retained with the precise reading scopes described below.

## 2. The exact enumeration represents the stated mathematical models

At \(e^J=2\), a spin configuration with \(a\) aligned edges has physical weight \(2^{2a-|E|}\). The checker uses \(4^a\), which differs by the single configuration-independent factor \(2^{|E|}\). Bit parity gives each spin monomial's sign correctly, and every correlation is an exact rational number. The source masks in the counterexample routine represent distinct marked vertices, so its use of set masks agrees with the Ising observables.

For the site-current fixture, the three edge states mean count zero, strictly positive even count, and odd count. Their exact summed weights are

\[
1,\qquad \cosh J-1=\frac14,\qquad \sinh J=\frac34.
\]

Multiplying each edge's weights by four gives the integer weights \(4,1,3\) used in the code. Source parity and positive support are both preserved by this grouping. Thus the \(3^{10}=59049\) configurations analytically sum every nonnegative current count; there is no current-count truncation. The folded component-size multiplier depends only on this support, so it is also represented exactly.

The site fixture checks all \(512\) current/spin source correlations, including the zero odd-source sectors. For each of the eight even source subsets of its left half and each of four roots, the moved source mask has exactly one right-hand source. Hence its folded hit event is certain. This explains why the 32 code assertions compare the original hit mass to the moved sector's total mass, and why the same comparison is valid with the invariant folded component size. The code's 32 weighted assertions have the intended meaning.

For each eight-vertex fixture the checker uses all \(256\) spin configurations. Its eight odd half-monomials produce the correct reflected Gram matrix, and exact LDL reconstruction together with positive pivots checks that matrix. The proof's full polynomial reflection positivity follows separately from the matching-edge sum-of-squares expansion. It does not depend on treating an eight-dimensional numerical check as a proof for all polynomials.

The folded-spin checks cover every root and every odd subset of the other three half-vertices, giving 16 checks per graph. They verify the exact spin transformation and the unweighted inequality (11). They are not a separate exhaustive test of the occupation-law FKG theorem or of the unproved weighted inequality.

The high-temperature routine constructs the coefficient of each source polynomial by iterating over every binary edge subset and applying the boundary map by XOR. Its source masks 15 and 30 are respectively \(uP\) and \(vP\), and its two pair masks are correct. Polynomial multiplication, subtraction, powers, coefficient comparison, and the rational spin checks use exact arithmetic. The retained all-\(J\) conclusions therefore follow from polynomial identities rather than from a grid of coupling values.

The ordinary-transport routine reads the older fixture parameters as exact fractions and calls only its correlation function through the guarded module. It does not invoke the older checker's main routine. The four reported comparisons are the two directions on each of two fixed ordinary graphs. Their positive slacks show that these particular earlier counterexamples do not refute the bridge criterion; they provide no universal transport theorem.

## 3. Independent algebra for both all-coupling counterexamples

I independently recovered the high-temperature identities by graph decomposition, without replaying the enumeration. Write \(t=\tanh J\), \(x=t^2\), and let \(\mathcal Z_A\) denote the binary high-temperature source polynomial.

### Double star

The graph consists of the root matching edge and three length-three paths from \(u\) to \(v\). On a path through \(p_i,\theta p_i\), let the two edges adjacent to the right half have common bit \(b_i\). If the left port's source parity is \(s_i\), the remaining edge has bit \(b_i\mathbin{\mathrm{xor}}s_i\). The two branch weights are \(t^{s_i}\) and \(t^{3-s_i}\); the root edge is fixed by the parity of the \(b_i\)'s and the source status of \(v\). Summing the even and odd branch parities gives

\[
\begin{aligned}
\mathcal Z_{uP}&=t^3(1+6x+x^2),&
\mathcal Z_{vP}&=4t^4(1+x),\\
\mathcal Z_{up}&=t(1+x+4x^2+x^3+x^4),&
\mathcal Z_{vp}&=2t^2(1+x)(1+x^2).
\end{aligned}
\]

All three ports have these same pair polynomials. Consequently,

\[
\begin{aligned}
\mathcal Z_{uP}\mathcal Z_{vp}-\mathcal Z_{vP}\mathcal Z_{up}
&=2t^5(1+x)\big[(1+6x+x^2)(1+x^2)-2(1+x+4x^2+x^3+x^4)\big]\\
&=-2t^5(1+x)(1-x)^4.
\end{aligned}
\]

This verifies the coefficient, sign, and every factor in (19).

### Unit cube

The cube's cycle space has dimension five. Its 32 even subgraphs consist of the empty graph, six square faces, sixteen six-cycles, and nine spanning two-regular subgraphs. The six-cycles can be indexed by the omitted pair of opposite bipartite colors; the nine spanning subgraphs are complements of the cube's nine perfect matchings. For a fixed edge set \(F\) with boundary \(A\), its source coset is \(F\mathbin{\triangle}C\), where \(C\) runs through these 32 even subgraphs.

Counting the overlap with \(F\) gives the following source polynomials. Here “distance” is cube graph distance.

| Source set | Source polynomial |
| --- | --- |
| \(uP=\{0,1,2,3\}\), one face | \(2t^2(1+2x+10x^2+2x^3+x^4)\) |
| \(vP=\{4,1,2,3\}\) | \(4t^3(1+x)^3\) |
| A pair at distance one | \(t(1+2x+12x^2+14x^3+3x^4)\) |
| A pair at distance two | \(2t^2(1+3x+7x^2+5x^3)\) |
| A pair at distance three | \(2t^3(3+3x+9x^2+x^3)\) |

For example, a reference set for \(uP\) is two opposite edges of the left face; adjoining the root matching edge gives a reference set for \(vP\). For the former, the numbers of six-cycles having overlap \(0,1,2\) are \(2,12,2\), and the corresponding eight-edge counts are \(2,2,5\). For the latter, the six-cycle overlap counts \(0,1,2,3\) are \(1,7,7,1\), and the eight-edge counts are \(0,3,3,3\). These counts recover the first two rows independently of the checker's binary-subset implementation.

For \(p=1,3\), the pair \(up\) is at distance one and \(vp\) at distance two. Substitution yields

\[
\mathcal Z_{uP}\mathcal Z_{vp}-\mathcal Z_{vP}\mathcal Z_{up}
=8t^8(1-x)^4(1+x).
\]

For \(p=2\), the distances are two and three, and substitution gives

\[
\mathcal Z_{uP}\mathcal Z_{v2}-\mathcal Z_{vP}\mathcal Z_{u2}
=4t^5(1-x)^4(1+x+5x^2+x^3).
\]

Thus both lines of (20) are independently verified. All source denominators are positive on these connected graphs when \(0<t<1\), and every residual factor above is strictly positive there. The envelope failures and opposite multiplicity signs hold for every finite \(J>0\). The rational witnesses at \(e^J=2\) and the signs of their recorded \(\Omega_u-\Omega_v\) agree with this calculation.

Both graph descriptions are valid induced nearest-neighbor subgraphs of the cubic lattice, and their reflections use a coordinate bond mirror. Evaluating their coupling at the infinite lattice's \(\beta_c\) changes no part of these polynomial arguments. Restoring the infinitely many missing edges changes the model, so it does not produce an infinite-volume counterexample.

## 4. Reflected current switching and the critical passage

The finite identity (3) matches [Duminil-Copin–Panis, arXiv:2404.05700v2, Lemma 2.3, Eq. (2.6)](https://arxiv.org/html/2404.05700v2#S2.SS2), whose proof conditions on the folded total and switches a deterministic folded path. The note's labeled-unit explanation and its count-level detailed-balance identity are consistent. Reflection-invariant couplings give equal weights on paired edges; the mirror endpoint is a shared vertex, so its two parity changes cancel. Internal mirror edges and the folded total remain unchanged.

The extension to a bounded function of the folded total and internal mirror current is valid. The selected path and the multiplier are both invariant under the color switch. In the moved source sector there is one source on the strict opposite side and all other sources on the original side. The finite original current component must contain another source, which forces the required folded hit.

For the infinite critical interpretation, the source set stays fixed while symmetric free boxes exhaust the lattice. The native current input used here is explicitly available in [Aizenman–Duminil-Copin, arXiv:1912.07973v4, §3.2, footnote 3](https://arxiv.org/html/1912.07973v4#S3.SS2): at and below criticality the indicated finite-source two-current unions have no infinite positive path. A single current's components are subcomponents of such a union. Local finiteness of the nearest-neighbor graph then makes every ordinary current component finite. The finite-source weak-limit input is also stated in Duminil-Copin–Panis, §2.1.

The note correctly applies the switch first to the local event that a folded hit occurs along a path of length at most \(R\). Local convergence passes that restricted identity to the infinite laws, and monotone convergence in \(R\) gives the full hit identity. In the moved sector, finiteness of the ordinary component gives the necessary second source and finite crossing path. This establishes the native-event interpretation without assuming finiteness of folded components or inferring a global event limit from local convergence alone.

The separation of site and bond mirror constructions is necessary and is respected. The native folded-current formula uses shared fixed vertices. The subsequent spin argument supplies the bond-mirror sign; a subdivision representation would concern different current variables.

## 5. Occupation law, FKG, and the unresolved compensation

The change of variables \(\tau=(\sigma+\theta\sigma)/2\), \(\eta=(\sigma-\theta\sigma)/2\) gives (8) directly. Conditional on \(T=\{\eta\ne0\}\), the two nonzero spin sectors are independent induced Ising systems with couplings \(2J\). Integrating them gives the exact law

\[
\nu(T)\ \propto\ e^{-2K(T)}Z_T(2J)Z_{T^c}(2J).
\]

All factors in the sign argument (10) are therefore nonnegative, and the conditional ordinary pairing recursion gives (11) after bounding spectator correlations by one. For a site mirror the fixed spins remain in the \(\tau\) sector; their interactions are still ferromagnetic, and the \(\eta\) sector has no fixed-site boundary spins. This preserves the proof. Combining (11) with the existing adaptive two-point estimate gives the stated absolute critical estimate (12); no weighted or relative multipoint estimate is obtained from this step.

The log-supermodularity proof is valid with the partition-function normalization written in the note. GKS II makes mixed edge-coupling derivatives of the logarithm nonnegative. Passing from edge sets to induced vertex sets uses both the intersection identity and monotonicity for the extra union edges. The isolated-spin factor \(2^{|T|}\) is modular, as is \(e^{-2K(T)}\). The complement partition function preserves the same lattice inequality. Thus the matching couplings do not invalidate the occupation-law FKG argument.

The supplied Boolean induction is complete: association for one conditional law makes its likelihood-ratio tilt increase increasing expectations; the conditional means then increase in the split occupation variable, and the total-covariance formula closes the induction. Finite couplings give strictly positive weights. The functions representing even \(\eta_A\) and \(\tau_B\) moments are respectively increasing and decreasing, yielding (13). This is the applicable mechanism from [Lebowitz, “GHS and other Inequalities,” pp. 90–91](https://cmsr.rutgers.edu/images/people/lebowitz_joel/publications-archived/jll.pub_101.pdf). The reflection-specific variable decomposition is also consistent with [Klein–Yang, §3](https://www.csun.edu/~vcmth00m/correl.pdf); its independent-replica theorem is not substituted for the coupled law.

The fourth-order expansion has the correct coefficients and signs. Reflection symmetry makes mixed two-point moments \(\langle\eta_x\tau_y\rangle\) vanish. Consequently the mixed fourth cumulants are exactly the displayed covariances, and the weighted three-port slack is

\[
-2\left[\kappa_4(\eta_u,\eta_a,\eta_b,\eta_c)
+\sum_{p\in P}\operatorname{Cov}(\eta_u\eta_p,\tau_q\tau_r)\right].
\]

The cross-sector signs alone do not bound the potentially positive first term by the magnitude of the other three. The isolated-pair example \(p-3p^2>0\) and its strong-lock extension to four distinct vertices are valid counterexamples to a general marginal Lebowitz assertion. The note correctly retains the full mixed compensation and leaves (15?), (16?), (25?), and (26?) unresolved.

The two bridge reductions also check algebraically. Adding the root matching edge multiplies every signed root response by the same positive factor \((1-t)/(1+tG^0_{u,\theta u})\), while GKS increases the spectator moments. For a single bridge at an unmarked \(w\), the exact slack is \(D_L(u;P)-tG^L_{uw}D_L(w;P)\). Ordinary pairing gives \(D_L(w;P)\ge0\), so the limiting transport inequality at \(t=1\) is both necessary for all finite bridge couplings and sufficient in this restricted geometry. Conditioning on \(\sigma_w=+1\) leaves even moments unchanged and converts odd moments by multiplication with \(\sigma_w\), which gives (29) exactly. These reductions agree with my earlier source audit; they do not establish the transport sign.

## 6. Reflection-positive derivatives and the normalization budget

The two reflection geometries in §1 must remain distinct. For the derivative argument, the moving root polynomial and the reflected port polynomial belong to the same positive half-space. Reflection-positive Cauchy–Schwarz then gives (21) with the symmetric difference in the port norm. In the strictly separated geometry that set is \(P\cup\theta P\).

For a forward normal difference of order \(r\), the binomial convolution in \(\langle B_r\theta B_r\rangle\) is exactly \(\Delta^{2r}a(2t)\). The nonnegative axial measure and the positive one-step transfer operator are the inputs checked in [Aizenman–Duminil-Copin, Proposition 5.3 and Appendix A.3](https://arxiv.org/html/1912.07973v4#S5.SS3). In particular, positive integer-step spectral support uses the mid-edge reflection input, rather than only a site-mirror Gram form. The disputed general mass assertion in (A.21) is not needed.

For \(0\le h<2t\),

\[
(1-e^{-s})^{2r}e^{-(2t-h)s}
\le s^{2r}e^{-(2t-h)s}
\le\left(\frac{2r}{e(2t-h)}\right)^{2r}.
\]

This recovers the constant and power in (23), after Cauchy–Schwarz and a square root. Passing these fixed spin-correlation inequalities from subcriticality to the critical free state is legitimate. The estimate is normal to the selected coordinate mirror. A tangential energy involves a different two-point difference; its square root cannot be promoted to the same normal derivative order by the first-gradient estimate alone.

The normalization in (24) is correct. The reflected port norm has \(2k\) distinct separated marks and hence a pairing upper bound with \(k\) pair factors. The additional axial factor produces \((k+1)/2\) factors after the square root. GKS gives a denominator lower bound from any fixed pairing of the original \(k+1\) marks. MMS supplies the numerator and denominator axial scales, with the stated enlargement of \(C_0\) covering the \(\ell^1\) comparison and rounding.

Thus an additional bounded fixed-scale axial ratio, or a common two-sided power estimate, gives the stated relative \(O(m^{-r})\) estimate. The coarse actual bounds \(cm^{-2}\le a(m)\le Cm^{-1}\) do not supply that additional input. The reflected note does not insert it into the actual model.

## 7. Peer provenance and stronger existing regularity

All three peer references were independently fetched at exact repository commit 12782123354e8b789268e26249238e23b39b44c0. Their returned blob identities agree with the frozen note:

| Read-only peer file | Remote Git blob | Reading scope in this review |
| --- | --- | --- |
| [Plain unit: lattice-higher-point-convergence.md](https://github.com/TheorySwampland/ising-model/blob/12782123354e8b789268e26249238e23b39b44c0/research/critical-3d-ising-conformal-limit/work/lattice-higher-point-convergence.md) | e4d011734ab10e336b78ab81ae69bbfccb0aa9dd | Full file, including matrix Hausdorff construction, stable-cut argument, and treatment of projection ties |
| [Plain unit: current-source-transport.md](https://github.com/TheorySwampland/ising-model/blob/12782123354e8b789268e26249238e23b39b44c0/research/critical-3d-ising-conformal-limit/work/current-source-transport.md) | 2beace67bf155cf0aff62f71cf0e680e7b92a04c | Critical-state passage, complete “Generic first derivative” proof, and the hypotheses introducing the subsequent weak conformal section |
| [Astra unit: axial-cone-tangent-rotation.md](https://github.com/TheorySwampland/ising-model/blob/12782123354e8b789268e26249238e23b39b44c0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/axial-cone-tangent-rotation.md) | b370be55b0198bf6c3e97caa23de5a71c0ee1732 | Introduction, dependency map, opening coordinate-cone construction, and final scope/consequence sections |

I also independently verified the local-copy qualification: in each case the last byte is LF, and removing exactly that one byte reproduces the corresponding remote Git blob identity. No peer file was changed.

The frozen note attributes the existing one-cut matrix representation, normalized \(O(a)\) cluster response, all separated point-value convergence, and coordinate-generic first derivative convergence to the plain unit. Its description retains the signed off-diagonal measure and the total-variation argument. The one-variable analytic interpolation does immediately control every fixed higher difference along that same stable cut; no new all-mixed derivative theorem through projection ties follows merely by stating this observation.

The abstract positive matrix-measure example is correct: its off-diagonal sequence has values \(1,3/4,7/16\) at \(n=0,1,2\), giving second difference \(-1/16\). It is a valid demonstration of the limitation of mixed spectral positivity and is explicitly not offered as an Ising example.

This review does not certify the entire peer Euclidean-symmetry bootstrap or later Ward analysis. Their broader conclusions are not dependencies of the frozen finite identities, site-current passage, or axial normal bound. The claim-specific pinning and attribution in the reflected note are accurate.

## 8. Final scope of acceptance

The batch has rigorous finite reflected identities, a valid unweighted signed multipoint comparison, a valid coupled occupation-law covariance sign, two all-positive-coupling finite counterexamples to multiplicity monotonicity/convex-envelope shortcuts, and the explicitly conditioned normal spectral estimates. Root's single exact replay agrees with the frozen evidence, and the independent algebra above confirms both all-coupling factorizations.

The universal weighted reflected pairing statement and the single-bridge Ursell transport criterion remain open within this work. The separately proposed source-order comparison \(Q^{up,B}(u\leftrightarrow w)\ge Q^{up,\varnothing}(u\leftrightarrow w)\), and ongoing degree-six/four-replica research, have not been assumed or included among the established results. The reviewed batch supplies no new proof of a positive macroscopic fourth defect, non-Gaussianity, pure-power full-family convergence, or special conformal covariance.
