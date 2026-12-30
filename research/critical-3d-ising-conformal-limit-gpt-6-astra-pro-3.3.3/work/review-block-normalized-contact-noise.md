# Independent review: contact noise for block-normalized spin tangents

Date: 2026-10-07. Unit: Ising 3.3.3. Reviewer: the independent old-unit/proof-audit investigator. This is a full independent review of [block-normalized-contact-noise.md](block-normalized-contact-noise.md), kept fixed throughout:

- SHA256: 914b6d2d226c0b843ec17c36e07a09c81eda86f74c2c3030b28d7ba566fb01e8.
- Git blob: b763c0fb03a74d37efa377ed6abba899c8b4c798.
- Size: 6,628 bytes / 115 lines.

**Verdict.** BN1–BN8 and the stated positive-probe coefficient adaptation are valid. The required condition is \(N^3\lambda_N^2\to0\), for arbitrary deterministic real coefficients, including changing signs. Existing spin-law convergence and the small conditional remainder suffice for tightness of the spin conditional means. The argument applies to every already fixed joint law limit, and the noninteger normalization estimate with constant 64 is correct. The Gaussian contact factor remains the peer construction. No fixed-power spin law, non-Gaussianity, nonlinear trace approximation or conformal covariance is supplied by this normalization adaptation.

## 1. Fixed sources and actual read scope

The peer files below were read from exact local copies of the fixed remote content; I recomputed their Git object hashes. The fixed peer commit is [9f0089967dab0e1733ec51a17cf1e34c670af859](https://github.com/TheorySwampland/ising-model/commit/9f0089967dab0e1733ec51a17cf1e34c670af859), except for the already pinned unit-2 variance object.

| Source | Verified object | Scope checked |
|---|---|---|
| Peer 3.3.5, work/contact-noise.md | Blob d319652762f371858d590d2e95cde9566a701be0; SHA256 d262f78e9fecfb804b9766cfe5fbb9a11029495154f599eee7cd0096776bc403; 24,498 bytes / 610 lines | Full file read. The actual variance, finite-block, tightness and probability-factor mechanism through CN46 was independently reconstructed. HQ and CN47 are not inputs to this review. |
| Peer 3.3.5, work/symmetric-contact.md | Blob a9b34f065952dd8a0e3788cee346935586a7cc1f; 28,736 bytes | §§1–2 through SC10, including the centered-bond reflection and ordinary covariance bound. The later HQ proof is outside the scope used here. |
| Unit 2, msg/anisotropic-bond-variance.md | Blob d7020bc36ae9b33cae84aad01cbba7a2eeb441eb, pinned at f245ef496b4de1c8fba44871c6b1f1f2afa9163c | The full matrix and two-slicing proof (4)–(22), including the actual line estimate, was read and reconstructed. The thermal continuation is not used. |
| Own [review-peer-contact-noise.md](review-peer-contact-noise.md) | Corrected frozen SHA256 67f593c42aec8a469d199ca0ba8c324fc3a8f5cb52b382a71b51c109506209f2; blob d98785dc96b83eb46774e4357ac19a7c66c02648; 17,489 bytes / 289 lines | I read all 289 lines of its preceding object and the complete three-part correction diff. Its verdict does not replace the direct proof checks recorded below. |
| Own [analytic-four-point-shape.md](analytic-four-point-shape.md) | Blob 07d7f877d516caddc64304a0c5ff2853f8e9c58a; SHA256 10b95972f27d16601bd30eb6979bf45e7ea31ad06c600a574643f0c0fb172d39 | AS1–AS2, the exact real-mesh normalization and the already imported actual block-law tightness. The earlier independent analytic review remains the record of its longer source chain. |
| Own [critical-bubble-hardy-growth.md](critical-bubble-hardy-growth.md) | Blob fc7b6a9e885b49b49d32bb7dbfece789aa22b1da; SHA256 3ee408346c6e3a7f8882b1a16e6b8a5f4cb12cc6a6f82d516772c6e71fc33669 | H1–H2 and the complete Hardy argument through H15 were reread and recomputed. Only susceptibility divergence is necessary here; H2 supplies the optional logarithmic rate. |

There was one correction to a source description during this review. The fixed SC1 explicitly numbers its axes \(1,2,3\), so its identity \(X_{12}=X_{13}-X_{23}\) is correct as written. In the unit-2 convention \(0,1,2\), the corresponding identity is \(X_{12}=X_{10}-X_{20}\). The previous own source audit, SHA256 a913aa36c5c58fabd37369723edd5323724f5c283b13dfb9c85d2a47e672f324, had unnecessarily described the SC identity as a typographical problem. Under root authorization its author preserved that old object and corrected only the numbering discussion. I read the complete diff and checked it against SC1. This was a correction to our source description, with no defect in the peer identity and no change in the CN or BN mathematical approval. The present review binds the corrected object above.

## 2. The ordinary contact variance and strong tightness do not need HQ

Let \(K_i(x)\) be the average of the two i-direction bonds incident to x, \(P=I-\boldsymbol1\boldsymbol1^{\mathsf T}/3\), and \(Q=PK\). Centering the directions gives \(EQ=0\). The needed ordinary bound is
\[
\operatorname{Var}Q(h)\le C_Q\|Ph\|_{\ell^2}^2
\tag{BR1}
\]
for every finite signed source. This can be checked directly by the centered version of the unit-2 slicing proof, so the stronger energy-descendant or HQ chains need not be reimported.

Indeed \(X_{ij}=K_i-K_j\) changes sign exactly under the diagonal reflection swapping i and j. Centering the bonds removes extra shifts under coordinate sign reversals. Its spin support occupies only the three layers \(q(x)-1,q(x),q(x)+1\), for \(q=x_i-x_j\). In each parity class write \(x=r+nv+z\), \(v=e_i-e_j\), \(z\in\{q=0\}\), and \(r\in\{0,e_i\}\). For an arbitrary finite tangential index set, let \(C_n\) be the matrix covariance between layers 0 and n.

Translation and reflection give \(C_n=C_{-n}=C_n^{\mathsf T}\). Ordinary covariance positivity gives \(-C_0\preceq C_1\preceq C_0\). For \(n\ge2\), the support of layer n lies strictly above its midpoint mirror, since \(q(r)+2n-1>q(r)+n\). Actual diagonal site-plane reflection positivity and the odd transformation give \(A_n=-C_n\succeq0\). Positivity of the covariance of the normalized sum over L consecutive layers implies
\[
\sum_{n\ge2}A_n\preceq\tfrac12C_0+C_1\preceq\tfrac32C_0.
\]
The finite matrix dimension ensures absolute matrix convergence. The continuous Fourier matrix is positive and at most \(6C_0\). Matrix Parseval permits different tangential coefficient vectors on every layer; it is not restricted to repeated profiles. Combining the two parity classes gives the slicing factor 12.

Apply a second slicing to each of the two differences in \(X_{12}=X_{13}-X_{23}\), using the SC numbering. The intersections are lines parallel to \((1,1,1)\). Each centered difference is a fixed finite sum of actual nearest-neighbor bonds. The actual infrared bound and the Lebowitz two-bond bound give a line covariance majorant \(C(1+|n-m|)^{-2}\). Its sum is finite, so the line Schur estimate closes the two-slicing argument for arbitrary finite signed coefficients. Two independent direction differences span \(\operatorname{Ran}P\), proving BR1.

For \(h_N(x)=N^{-3/2}h(x/N)\), BR1 gives
\[
E|\mathcal Q_N(h)|^2
\le C N^{-3}\sum_x|Ph(x/N)|^2
\le C p_4(Ph)^2,\qquad N\ge1,
\tag{BR2}
\]
by a lattice-cell comparison valid for real N. Schwartz sampling is absolutely summable at each fixed N. For the Hermite operator \(\mathsf H=-\Delta+|x|^2+1\), multiplication by a degree-four polynomial and the Sobolev \(H^2\) bound give \(p_4(\psi_\nu)\le C\lambda_\nu^3\), using creation and annihilation operators of total order at most six. Thus
\[
\sup_N E\|\mathcal Q_N\|_{\mathsf H^{-5}}^2
\le C\sum_{\nu\in\mathbb N^3}\lambda_\nu^{-4}<\infty.
\]
The number of indices with \(|\nu|=m\) is \(O(m^2)\). The negative-fifth-order balls are relatively compact in the negative-sixth-order space, which embeds continuously in strong \(\mathcal S'\). This gives actual strong contact-field tightness. No assertion of second-moment equality under weak law convergence is needed.

## 3. Finite-block mechanism and its constants

The peer selects double-spin blocks with anchors \(12z\), \(12z+4e_0\), \(12z+8e_0\), using internal edge directions 0, 1, 2 respectively. Distinct blocks have endpoint distance at least three, hence no nearest-neighbor Hamiltonian or observable edge joins two blocks. For a fixed finite compact contact-test family, only the blocks with \(|12z|_\infty\le MN\) are retained. Their number is \(O_M(N^3)\); a fixed sufficiently large M includes every nonzero internal source coefficient.

The outside sigma-field conditions on the complement of this finite union. The finite-set DLR equation then gives conditional independence of the blocks, with no claim about a conditional product over an infinite periodic subset.

For a projected contact test \(k=Ph\), the exact internal-edge coefficient is
\[
\alpha_{N,(z,i)}
=\frac{N^{-3/2}}2
\left[k_i(b_{z,i}/N)+k_i((b_{z,i}+e_i)/N)\right].
\tag{BR3}
\]
It is deterministic. The remaining block terms are linear in the two spins and depend on the outside spins; their coefficients are uniformly \(O(N^{-3/2})\). This follows by collecting the actual unoriented edges, not by exchanging the direction-dependent endpoint average with P.

There are eleven distinct Hamiltonian edges incident to the two internal sites. The source uses the safe upper bound twelve. Consequently the four-state conditional law has density at least \(\eta_\beta=e^{-24\beta_c}\) relative to uniform measure. Taking the infimum over a scalar centering constant gives
\[
\operatorname{Var}_{\pi_e}(A)\ge\eta_\beta\operatorname{Var}_{\rm unif}(A).
\]
Under uniform measure the functions \(s,t,st\) are mutually orthogonal. Thus external linear terms cannot cancel the variance contributed by \(\alpha st\).

For a finite contact-test vector, write its conditional decomposition as
\[
X_N=M_N+\sum_e\xi_{N,e},\qquad
V_N=\sum_e E[\xi_{N,e}\xi_{N,e}^{\mathsf T}\mid\mathcal F_N].
\]
The terms are conditionally independent and centered with size \(O(N^{-3/2})\); \(V_N\) is uniformly bounded. BR2 gives tightness of \(M_N\) by conditional-expectation contraction. The preceding lower bound gives
\[
V_N\succeq\eta_\beta G_N,\qquad
G_N=\sum_e\alpha_{N,e}\alpha_{N,e}^{\mathsf T}
\longrightarrow12^{-3}G,\qquad
G_{ab}=\langle Ph^a,Ph^b\rangle_{L^2}.
\tag{BR4}
\]
The anchor density is \(12^{-3}\) for each direction. The direction sum is already in the vector inner product, and the two-end average tends to the same profile, so neither an extra factor 3 nor an extra factor \(1/4\) appears. Ordinary Riemann convergence holds for real N.

A second-order Taylor expansion of each centered characteristic factor, followed by telescoping the finite product, yields the conditional error \(O(N^{-3/2})\). The summed cubic remainders are \(N^3O(N^{-9/2})\), while the summed squared-variance remainders are \(O(N^{-3})\). Every remaining factor has modulus at most one, so the bound is uniform in the outside configuration. This independently verifies the contact part of BN3.

## 4. Arbitrary signed normalization coefficients

Let \(\lambda_N\) be any deterministic real number, with no sign restriction, power representation, monotonicity or eventual nonvanishing assumed. At each fixed N,
\[
\Xi_N(f)=\lambda_N\sum_x\sigma_xf(x/N)
\]
is absolutely convergent for every Schwartz f. Its part outside the finite selected block union is \(\mathcal F_N\)-measurable. Subtracting the conditional mean leaves exactly the centered two-spin sums in those blocks.

Each centered block contribution is bounded by \(4|\lambda_N|\|f\|_\infty\). Distinct blocks are conditionally independent, so
\[
E\!\left[|\Xi_N(f)-E[\Xi_N(f)\mid\mathcal F_N]|^2
\mid\mathcal F_N\right]
\le C_M\|f\|_\infty^2N^3\lambda_N^2.
\tag{BR5}
\]
This proves BN2. The same argument applies to every fixed real linear combination of a finite spin-test list. No division by \(\lambda_N\) occurs, so sign changes and zero values cause no exception.

Under BN1, the unconditional \(L^2\) norm of this difference tends to zero at rate \(O(N^{3/2}|\lambda_N|)\). Existing spin-law convergence supplies finite-dimensional tightness of \(\Xi_N(f)\). Tightness of its conditional mean follows from
\[
P(|E[\Xi_N(f)\mid\mathcal F_N]|>R)
\le P(|\Xi_N(f)|>R/2)
 +P(|\Xi_N(f)-E[\Xi_N(f)\mid\mathcal F_N]|>R/2).
\tag{BR6}
\]
The first term is controlled by tightness, and the second by BR5. This is not an application of \(L^2\) contraction to an unproved uniform second moment of the full spin test. The same argument works for finite test vectors.

Replacing the spin vector in the joint characteristic function by this outside-measurable mean costs \(O(N^{3/2}|\lambda_N|)\), using \(|e^{iu}-e^{iv}|\le|u-v|\). Then the conditional contact expansion from §3 gives exactly
\[
O_{f,h,s,t}(N^{3/2}|\lambda_N|+N^{-3/2})=o(1).
\tag{BR7}
\]
No independence of spin and bond observables inside a block has been assumed.

## 5. Every fixed joint limit and the single full-field factor

Fix any already existing joint law limit \((\Xi,\mathcal Q)\) on the scale sequence satisfying BN1. For one finite collection of spin and compact contact tests, the spin conditional means are tight by BR6, contact conditional means by BR2, and \(V_N\) is bounded. A further extraction therefore gives a joint finite-vector limit \((S,M,V)\). This extraction preserves the already fixed law of \((\Xi,\mathcal Q)\); it is only an auxiliary way to represent its characteristic function.

Closedness of the positive matrix cone and BR4 imply \(V\succeq v_0G\), with \(v_0=e^{-24\beta_c}/12^3\). Taking the limit in BR7 gives
\[
L_{\Xi,\mathcal Q}(sf,th)
=E\exp\!\left(is^{\mathsf T}S+it^{\mathsf T}M
              -\tfrac12t^{\mathsf T}Vt\right).
\tag{BR8}
\]
Here S, M and V can be correlated, and the Gram matrix may be singular. No inverse Gram matrix or vanishing environment mean is required.

Set \(v=v_0/2\) and define on the full test space
\[
\widetilde L(f,h)
=e^{v\|Ph\|_2^2/2}L_{\Xi,\mathcal Q}(f,h).
\tag{BR9}
\]
On every finite span with compact contact tests, BR8 represents this as the true joint characteristic function obtained by first sampling \((S,M,V)\), then a Gaussian vector with mean M and covariance \(V-vG\succeq0\). Hence it is positive definite. A characteristic-function modulus bound alone would not prove this step.

Different finite spans may use different auxiliary extractions. The functional BR9 is nevertheless one fixed functional, determined by the previously fixed joint law. A common smooth cutoff on each finite collection of contact tests tends to the identity in Schwartz topology. Continuity of the existing joint characteristic functional and of the \(L^2\) norm transfers positive definiteness to all Schwartz tests. The spin tests need no cutoff and no moment assumption. BR9 is normalized and continuous at zero.

I directly checked [Biermé–Durieu–Wang, arXiv:1706.09326v1, Theorem 2.1 and §2](https://arxiv.org/html/1706.09326v1): the normalized continuous positive-definite functional yields a random tempered distribution, with the strong/weak Borel convention used here. The finite direct sum of scalar and vector Schwartz spaces has the same nuclear Hermite construction. Applying it once to BR9 constructs \((\widetilde\Xi,Y)\). An independent vector white noise W with covariance \(vP\delta\) is then placed on its product probability space. The joint characteristic functional of \((\widetilde\Xi,Y+W)\) is exactly the original one, so
\[
(\Xi,\mathcal Q)\stackrel{\rm law}=(\widetilde\Xi,Y+W),
\qquad W\perp(\widetilde\Xi,Y).
\tag{BR10}
\]
This is the peer probability-factor construction with the new coefficient criterion. It applies to every fixed joint limit, not just to one selected favorable limit. It is a law representation on a new space, not a decomposition on the original microscopic space or stable convergence.

## 6. Pair counts, noninteger N and the logarithmic rate

The definition imported from AS1–AS2 is
\[
Q_L=\{0,\ldots,L-1\}^3,\qquad
\Gamma_L^2=\sum_{x,y\in Q_L}G(x-y),\qquad
L=\lfloor N\rfloor.
\]
All correlations here belong to the same infinite-volume critical free state. For each displacement z, the number of ordered pairs with \(x-y=z\) is exactly
\(\prod_{i=0}^2(L-|z_i|)_+\). When \(|z|_\infty\le\lfloor L/2\rfloor\), each factor is at least \(L/2\). Nonnegativity of G therefore gives
\[
\Gamma_L^2\ge\frac{L^3}{8}\chi_{\lfloor L/2\rfloor}.
\tag{BR11}
\]
For every real \(N\ge2\), \(L\ge2\), \(N/L\le2\), and
\[
\left\lfloor\frac{\lfloor N\rfloor}{2}\right\rfloor
=\left\lfloor\frac N2\right\rfloor.
\]
To see the last identity, write \(L=2k\) or \(2k+1\) and use \(N\in[L,L+1)\). Thus
\[
\frac{N^3}{\Gamma_{\lfloor N\rfloor}^2}
\le\frac{8(N/L)^3}{\chi_{\lfloor L/2\rfloor}}
\le\frac{64}{\chi_{\lfloor N/2\rfloor}}.
\tag{BR12}
\]
The number 64 is a valid convenient bound. No comparison between distinct unrelated susceptibility scales is hidden here.

The actual inequalities \(0\le G\le1\) give \(\chi_R\ge\mathcal B_R\). The existing H2 lower bound is \(\mathcal B_R\ge c\log(2+R)\). Its H7–H15 proof sums the unsquared critical lower inequality using a bounded truncated Hardy operator and then uses the lower MMS comparison on \(\ell^1\) spheres; it is a bound for the same infinite-volume covariance sums, with real radii obtained by taking integer parts. In particular,
\[
N^3\Gamma_{\lfloor N\rfloor}^{-2}
\le \frac{C}{\log(2+N)}\longrightarrow0.
\tag{BR13}
\]
Taking the square root in BR5 proves BN8. Susceptibility divergence alone is sufficient for BN1; the stronger logarithmic bubble statement only supplies this displayed rate.

The actual block-normalized fields have the existing strong tightness imported in AS2. Their finite product with the strongly tight contact field has joint compact containment, so joint tangents exist along subsequences of arbitrary real scales. BR13 applies on every one of them. Any such already fixed pair limit has BR10, independently of whether its spin component is white or nonwhite. The argument does not need separated spin correlations or a nonwhite denominator.

## 7. Positive smooth normalizing probes

For a fixed nonzero nonnegative \(f_0\in C_c^\infty\), continuity supplies a physical cube on which \(f_0\ge b>0\). For all sufficiently large real N, the sampled cube contains a translated \(Q_{L_N}\) with \(L_N\ge c_{f_0}N\). Translation invariance and the nonnegativity of every term \(f_0(x/N)f_0(y/N)G(x-y)\) allow restricting the variance sum to this subcube:
\[
\lambda_N^{-2}
=\operatorname{Var}\sum_x f_0(x/N)\sigma_x
\ge b^2\Gamma_{L_N}^2
\ge \frac{b^2L_N^3}{8}\chi_{\lfloor L_N/2\rfloor}.
\tag{BR14}
\]
This proves the claimed coefficient condition, and H2 gives the same logarithmic rate. It is enough that \(L_N\) grow proportionally to N; its exact integer choice is immaterial. This variance lower bound uses the sign condition on the fixed normalizing profile. It does not assert such a lower bound for arbitrary signed profiles.

This sign restriction on the normalizing profile is separate from the complete absence of a sign restriction on deterministic \(\lambda_N\) in §§4–5. Section 3 of the author manuscript establishes the coefficient criterion for the positive-probe normalization; application to a particular joint law still has the law premise specified in the general statement. No uniform claim about an arbitrary mesh-dependent normalizing profile is made.

## 8. Mathematical and attribution boundary

The adopted contact construction supplies an independent positive white-noise factor in every joint tangent covered above. It does not identify the remaining Y law or prove that the entire contact field is Gaussian. The independent factor gives ordinary contact variance but vanishes in the covariance of tests with separated supports. Its presence is compatible with a Gaussian spin tangent and with a separate nonlinear contact remainder correlated with that spin field.

In particular, it does not decide whether microscopic plane conditional means can be approximated by macroscopic nonlinear trace observations. An independent noise component by itself does not improve prediction of the spin field. No separated stress amplitude, four-point non-Gaussian defect, fixed-power normalization or conformal Ward identity follows here.

The finite-block Gaussian extraction, deconvolution positivity and full-field construction retain their peer attribution. The new content being approved is the scalar coefficient budget, its exact block-variance and positive-probe applications, and the explicit preservation of all joint-limit quantifiers. The BN author manuscript and all peer files were left unchanged.
