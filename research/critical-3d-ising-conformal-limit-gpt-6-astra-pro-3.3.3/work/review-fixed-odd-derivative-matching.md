# Independent review of fixed odd derivative matching

Reviewed 2026-10-06. Inspected [fixed-odd-derivative-matching.md](fixed-odd-derivative-matching.md), SHA-256 `012ac8d8c4e5a8151748720a9a50dbbb67c9983da2609163dab934c925c8fb00`. Also read the full [older odd projection at the pinned commit](https://github.com/TheorySwampland/ising-model/blob/34b8d2798df2fc0e76a1961bcbd2bb21b590bdf3/research/critical-3d-ising-conformal-limit/work/local-odd-projection.md), including its bounded parity insertion, overlapping-source domination, and bulk moment passage. The primary infinite-current mixing hypothesis was independently checked in [Panis, arXiv:2406.15243v2, Theorem 2.5](https://arxiv.org/html/2406.15243v2#S2.SS1); its qualitative three-dimensional proof and one-current source geometry suffice for the fixed-local projection.

**Verdict.** The finite-energy non-tightness branch, exact divergence branch, intrinsic first-moment coefficient, and cubic reduction are correct. The matching proof does not assume a rate absent from the fixed-local projection. The stated strong-
\(\mathcal S'\) error conclusion is justified by its common covariance seminorm; a direct Hilbert-space verification is given below. No mandatory correction was identified.

## 1. Nonzero orbit sums really imply non-tightness

Equation (13) is the exact coefficient after reindexing the absolutely convergent lattice sum. Since the orbit coefficient support is fixed,

\[
\sum_zc_{\mathcal O}(z)f(a(y-z))
=d_{\mathcal O}f(ay)+O_f(a)
\]

uniformly in \(y\). For any nonzero real Schwartz test, continuity supplies an open physical cube on which its absolute value is bounded below. A fixed-spacing family of well-separated lattice blocks inside that cube has cardinality comparable to \(a^{-3}\), also for real meshes.

The maximal-degree choice in section 3 is essential and correct. Select an orbit with nonzero sum whose degree \(q\) is largest among such orbits. After fixing spins outside one block, a different monomial can contribute to the coefficient of the selected degree-\(q\) support only if it originally had strictly larger degree. Equal-degree supports could contribute only if they were the identical set, already included in its coefficient. All larger-degree orbit sums are zero, so their smeared coefficients are \(O(a\alpha_a)\); only a fixed number of their translates meet the chosen support. They therefore cannot cancel the lower bound of order \(\alpha_a\). Orbits of degree \(q\) with zero sum cause no hidden exception.

The blocks can simultaneously be separated so that no nearest-neighbor Gibbs interaction and no monomial support meets two blocks. Conditioned on the complement, their spin configurations are independent. If \(M_Q\) is the fixed number of internal and incident interaction edges, the block Gibbs density relative to uniform spins is at least \(e^{-2\beta_cM_Q}\). Hence

\[
\operatorname{Var}_\mu(P)
=\inf_b\mathbb E_\mu(P-b)^2
\ge e^{-2\beta_cM_Q}\inf_b\mathbb E_{\rm unif}(P-b)^2.
\]

Walsh orthogonality supplies the square of the protected coefficient. This proves (17) uniformly in the conditioned exterior; it does not rely on averaging a potentially canceling coefficient.

Each block polynomial has range \(O(\alpha_a)\). For fixed \(t\), the small-range cosine estimate in (18) holds eventually because \(\alpha_a=c a^{2-\Delta}\to0\). With an independent conditional copy, \(\mathbb E(P-P')^2=2\operatorname{Var}(P)\), giving the displayed factor \(\tfrac12t^2\operatorname{Var}(P)\). Multiplication of the conditional characteristic functions yields an exponent of order

\[
a^{-3}\alpha_a^2=c^2a^{1-2\Delta}\longrightarrow\infty.
\]

The variance lower bound alone would not prove non-tightness, but the resulting characteristic-function limit does: it would equal zero at every \(t\ne0\) and one at zero along any weakly convergent subsequence, contradicting continuity. Schwartz tails do not affect the argument because only finitely many monomial translates meet each block; the remaining absolutely convergent sum is constant under the conditioning.

Thus the non-tightness claim is valid without assumption (B), an exponent theorem, or a limiting covariance. It is restricted to the stated fixed raw observable and normalization.

## 2. Exact divergence removes the dangerous inverse mesh factor

Orbitwise zero coefficient sum is equivalent to a finite sum of translation differences. Nearest-neighbor telescoping gives fixed odd primitives \(F_j\), including negative translations with the correct signs. No support grows with the mesh.

For the convention \(\tau_x\sigma_A=\sigma_{x+A}\), summation by parts gives

\[
\sum_x f(ax)\tau_x(\tau_{e_j}-I)F_j
=\sum_x[f(a(x-e_j))-f(ax)]\tau_xF_j.
\]

Therefore the \(a^{-1}\) normalization is converted exactly into the test difference \(h_{a,j}\). Its limit is \(-\partial_jf\), so the sign of (10) agrees with the distributional derivative convention. Weighted Taylor expansion gives \(p_s(h_{a,j}+\partial_jf)=O_f(a)\), uniformly over small meshes.

The older projection supplies fixed-test \(L^p\) convergence and uniform moment continuity for each fixed local odd primitive. Its bounded parity-insertion proof includes overlapping supports and repeated sites through symmetric differences. Assumption (B) contributes only the bounded scalar factor \(\lambda_a=d_a/b_a\). Applying the projection at \(-\partial_j f\), and using continuity for the \(O(a)\) test remainder, proves all three terms in (23) vanish as stated.

In particular, the proof never multiplies an unquantified projection error by \(a^{-1}\). The inverse mesh has already been absorbed by exact summation by parts before the projection is used. The sole extra scaling assumption (B) is kept explicit and is not a claimed property of the actual model for a chosen target exponent.

## 3. A direct strong-distribution error check

Let \(E_a\) be the field-valued error in (10). From (5), bounded \(\lambda_a\), and the uniform test-derivative bound, there is a continuous Schwartz seminorm \(q\), independent of \(a\), such that

\[
\mathbb E|E_a(f)|^2\le Cq(f)^2,
\qquad \mathbb E|E_a(f)|^2\to0
\quad(f\in\mathcal S).
\tag{R1}
\]

For example \(q\) can be chosen as a finite sum of weighted first-derivative supremum seminorms; all primitive-dependent constants are fixed.

This also gives a constructive alternative to the cited Schwartz-space Lévy theorem. Let \(h_k\), \(k\in\mathbb N^3\), be a tensor Hermite basis. Every fixed Schwartz seminorm of \(h_k\) grows at most polynomially, so choose \(r\) large enough that

\[
\sum_{k\in\mathbb N^3}(1+|k|)^{-r}q(h_k)^2<\infty.
\]

Define the negative Hermite Hilbert norm

\[
\|T\|_{-r}^2=\sum_k(1+|k|)^{-r}|T(h_k)|^2.
\]

By (R1), Tonelli and dominated convergence,

\[
\mathbb E\|E_a\|_{-r}^2\longrightarrow0.
\tag{R2}
\]

This Hilbert space embeds continuously into the strong dual \(\mathcal S'\): a bounded subset of \(\mathcal S\) has uniformly bounded corresponding positive Hermite norm, and Cauchy–Schwarz controls the strong-dual seminorm. Thus the error even converges to zero in probability in strong \(\mathcal S'\) on the existing same-mesh probability space. The weaker law conclusion in the note is valid. This argument requires no coupling to a putative nonzero limiting spin field.

Assumption (B) and the uniform Schwartz moment bounds give a uniform second moment in a negative Hermite space; its compact inclusion into a slightly weaker Hermite space gives tightness of the spin fields in strong \(\mathcal S'\). Continuous distributional differentiation and (R2) then yield tightness and the joint limit identification in the matching branch. The higher-moment bounds ensure uniform integrability of every fixed finite product, so its mixed-moment conclusion is also justified.

## 4. Intrinsic coefficient, cubic symmetry, and examples

The finite coefficient identity

\[
c_{\mathcal O}(z)=\sum_j[q_{j,\mathcal O}(z-e_j)-q_{j,\mathcal O}(z)]
\]

gives, after multiplying by \(z_k\), exactly

\[
\sum_z z_kc_{\mathcal O}(z)=\sum_zq_{k,\mathcal O}(z).
\]

Translation invariance and linearity of \(L\) prove (11). A change of orbit representative subtracts its displacement times \(d_{\mathcal O}=0\), so both representative and primitive independence are established. Added finite curls cause no exception.

The polar convention \(T_RV_i=\sum_kR_{ki}V_k\) is consistent with \(V_i=\sigma_{e_i}-\sigma_{-e_i}\). The first-moment vector of each component transforms by \(R\), giving \(MR^{\mathsf T}=R^{\mathsf T}M\). Sign changes force off-diagonal entries to vanish; coordinate permutations force the diagonal entries to agree. Thus (26), including its factor \(1/3\), is correct without continuum rotational invariance.

For the contact example, the single-spin orbit has first moment \(2e_i\), giving \(M_{ij}=2\delta_{ij}\) and \(2\partial_i\Phi\), in agreement with the exact central-difference identity. For (27), each support has a unique right-angle vertex and a distinguished short leg. Every listed triangle has that vertex at the origin, so no nonzero translation identifies two of them; different short-leg or long-leg directions remain distinct. Its eight nonzero orbit coefficients therefore give a genuine non-tight odd polar example. Cubic inversion makes its ordinary spin amplitude zero, but that fact cannot replace orbitwise cancellation at derivative normalization.

## 5. Scope retained

The conclusion concerns fixed finite local raw spin observables. It does not give derivative matching for a mesh-dependent family, an individually divergent term isolated from an exact cancellation, a contact-subtracted product, or a nonlocal conditional field. Nor does it determine the Ward coefficient or prove its needed signed cancellation. The note expressly retains these restrictions and makes no claim to classify all Osterwalder–Schrader local operators.
