# Independent review of the Boolean Ward commutator

Reviewed 2026-10-06. The complete [boolean-ward-consistency.md](boolean-ward-consistency.md) was read, together with its exact rational checker. Reviewed source SHA-256: `0d6b6f452e8a6602aea808e58621592928263739403bcab28ee1eee218c1da27`.

**Verdict:** the finite Boolean identity, exact adjoint-score consistency, and conditional smeared estimates are correct as stated. In particular, the convention \(BA-AB\), the reversed continuum bracket \([w,v]\), and the two successive signed cancellations in the leading error agree. No replacement of an exact composed insertion by an uncontrolled approximation is used. The statement remains conditional on the explicit spin moment hypothesis; it does not prove a conformal Ward identity with zero response.

## 1. Finite calculus and signs

Writing \(F=F_0+\sigma_xF_1\) and \(G=G_0+\sigma_xG_1\) gives
\[
\partial_x(FG)=F_0G_1+F_1G_0
=F\partial_xG+G\partial_xF-2\sigma_x\partial_xF\partial_xG.
\]
Thus the product rule really concerns the reduced hard-spin algebra, and its correction cannot be removed by an ordinary polynomial differentiation convention.

For every \(x,y\),
\[
\partial_x((B\sigma)_y\partial_yF)
=B_{yx}\partial_yF+(B\sigma)_y\partial_x\partial_yF
-2\sigma_xB_{yx}\partial_x\partial_yF.
\]
Multiplication by \((A\sigma)_x\) and summation gives \(L_{BA}F\) from the first term. In the commutator, the middle terms cancel by interchanging \(x,y\); all diagonal second derivatives vanish. This independently gives exactly (3)–(4), including their signs and nonzero diagonal matrix entries. Testing on a single spin also fixes the matrix order without a convention ambiguity.

For the test action \(T_v=-v\cdot\nabla+c\,\operatorname{div}v\), where \(c=\Delta/3-1\), the derivative coefficient in \([T_v,T_w]\) is \([v,w]\), while its scalar coefficient is
\[
-c\big(v\cdot\nabla\operatorname{div}w
-w\cdot\nabla\operatorname{div}v\big).
\]
The divergence identity in the note therefore yields
\[
[T_v,T_w]=-T_{[v,w]}=T_{[w,v]}.
\]
This is consistent with
\[
(BA-AB)^T=A^TB^T-B^TA^T.
\]
There is no unacknowledged change between the vector-field bracket and the operator commutator.

## 2. Exact score insertion and order of limits

The adjoint formula (5) follows by changing variables \(\sigma\mapsto\sigma^x\) in the flipped term. It is valid for the signed coefficients used here: positivity of jump rates is unnecessary. Since \(W_A=L_A^*1\),
\[
[L_A,L_B]^*1=L_B^*W_A-L_A^*W_B.
\]
Consequently (6) is a pointwise identity, and (7) follows after canceling the equal products \(W_AW_B\).

The inserted equality behind (18) is exactly
\[
\mathbb E\!\left[F(L_B^*W_A-L_A^*W_B-W_C)\right]
=\mathbb E\!\left[L_A L_BF-L_B L_AF-L_CF\right]
=\mathbb E[\mathcal E_{A,B}F].
\]
Both \(L_BF\) and \(L_AF\) remain exact throughout this step. In particular, the proof does **not** multiply a small ordinary-spin approximation error by \(W_A\), nor infer a limit for either \(\mathbb E[W_A L_BF]\) separately. This distinction is necessary in view of the actual DLR contact obstruction audited in [the fixed-source refresh](../input/concurrent-refresh-21bffd256553.md).

For fixed \(a\), compact support and finite matrix range make every displayed observable a function of finitely many spins. Choose a finite free box containing all required neighborhoods, prove the algebra there, and let that box tend to infinity. The local Gibbs flip ratio stabilizes once its star is inside the box. Local spin convergence then passes these finite expressions to the chosen critical free state. The moment estimates are applied in that state afterward. No uniform estimate for finite-box moments, simultaneous box/mesh limit, or limiting raw score is required.

## 3. Exact two-flip expansion

For \(x\ne y\), flipping \(x\) changes every smear by
\[
Y_j\mapsto Y_j-2w_a f_j(ax)\sigma_x,
\]
and flipping both \(x,y\) subtracts the two corresponding terms. Expanding the four-term mixed difference picks disjoint nonempty label sets \(I,J\). A single smear label cannot contribute to both sets. Division by \(4\sigma_x\sigma_y\) gives
\[
(-1)^{|I|+|J|}2^{|I|+|J|-2}w_a^{|I|+|J|}
\sigma_x^{|I|-1}\sigma_y^{|J|-1}.
\]
This is (13), including its size-three terms and sign. The size-two terms are precisely the ordered pairs \(j\ne k\) in (12). The lower smear products may still involve spins \(x,y\); the formula already accounts for that dependence and does not assume independence.

## 4. The two cancellations in the leading remainder

In the size-two term of \(\mathcal E\), the lower smear product is independent of the summation labels \(x,y\) as an algebraic factor and can be retained outside those sums. The exclusion \(y=x\) removes exactly the diagonal of \(B\), so
\[
\sum_{y\ne x}B_{yx}f_k(ay)=(K_a(w)^Tf_k)_x.
\]
There is no omitted diagonal contribution.

More explicitly,
\[
K_a(w)^Tf
=-\frac12\sum_\mu
\big(w_\mu D_{\mu,a}f+D_{\mu,a}(w_\mu f)\big)
\]
on sampled tests. Central differences of fixed smooth functions, and their first spatial derivatives, are uniformly bounded. Hence
\[
g_a(x)=f_j(ax)(K_a(w)^Tf_k)_x
\]
has a common compact support, a uniform bound, and nearest-neighbor variation \(O(a)\). This verifies the actual hypothesis needed for (9), rather than relying on boundedness alone.

For the antisymmetric part of \(A\), pairing both orientations yields
\[
\sum_xg_x\sigma_x(K_a(v)\sigma)_x
=\frac12\sum_{x,y}K_{a,xy}(g_x-g_y)\sigma_x\sigma_y.
\]
The \(O(a^{-1})\) entry is canceled by the \(O(a)\) coefficient difference. The diagonal part of \(A\) is \(O(1)\) directly. There are \(O(a^{-3})\) contributing pairs. These statements hold for each spin configuration and require no decay estimate or independence.

Thus the column cancellation removes one naive factor \(a^{-1}\), and antisymmetric pairing removes the other. The leading error is
\[
O(w_a^2a^{-3})=O(a^{3-2\Delta}),
\]
not merely \(O(a^{1-2\Delta})\). Uniform absolute moments of the remaining smear product then bound its expectation.

For a size-\(k\ge3\) term, the coarser bound is sufficient: \(O(a^{-3})\) neighboring pairs and an \(O(a^{-2})\) matrix coefficient give
\[
O(w_a^ka^{-5})=O(a^{k(3-\Delta)-5}).
\]
This is increasing in \(k\); its smallest exponent is \(4-3\Delta\). Therefore (11) follows in the stated interval \(1/2<\Delta<1\). Neither cancellation was inferred from finite test output.

## 5. The new matrix \(C_a\) and the product estimate

The reduction to a single \(L_{C_a}\) requires its own coefficient estimates; its entries cannot be bounded by a naive product of two \(O(a^{-1})\) stencils.

Write
\[
C_a=[K_w,K_v]+[D_w,K_v]+[K_w,D_v].
\]
The first term is antisymmetric and has range at most two. For a fixed starting vertex and endpoint displacement, freeze both smooth coefficient fields at that starting point. The resulting constant-coefficient scalar translation stencils commute. Every surviving product has at least one coefficient difference across distance at most \(2a\), giving \(O(a)\) against \(a^{-2}\). Thus its entries are \(O(a^{-1})\), uniformly on a fixed compact neighborhood.

Each mixed term is symmetric, of fixed range, and has entries of the form
\[
(d_x-d_y)K_{xy}=O(a)\,O(a^{-1})=O(1).
\]
The diagonal matrices commute. These facts verify the decomposition used below (15).

The sampled smooth remainder assertion also holds: central difference Taylor expansions can be differentiated a fixed number of times before evaluation. Applying \(A_a^T\) to an \(O(a^2)\) smooth family with \(O(a^2)\) derivatives produces \(O(a^2)\); it does not lose a factor \(a^{-1}\). This gives (15) with a uniformly smooth error. Mere pointwise control would not have sufficed, as the note explicitly says.

For clarity, the full one-flip product expansion has size-\(k\) coefficients
\[
(-1)^{k-1}2^{k-1}w_a^k
\sum_x \sigma_x^{k-1}(C_a\sigma)_x
\prod_{j\in I}f_j(ax)
\prod_{\ell\notin I}Y_\ell.
\]
If \(k\) is even, pair the antisymmetric entries of \(C_a\) against the smooth product of tests and bound its symmetric part directly. The coefficient sum is \(O(a^{-3})\). If \(k\) is odd, \(\sigma_x^{k-1}=1\), so move \(C_a\) onto that smooth test product; \(C_a^Tg=O(1)\) again gives \(O(a^{-3})\). There is no unpaired diagonal or parity term. For all \(k\ge2\), the leading bound is therefore \(w_a^2a^{-3}=a^{3-2\Delta}\).

The size-one term is \(\Phi_a(C_a^Tf_j)\). Replacing its sampled test by \(T_uf_j\) incurs a deterministic error at most
\[
w_a\,O(a^{-3})\,O(a^2)=O(a^{2-\Delta}),
\]
times a lower smear product with bounded absolute moments. This proves the stated (16). The stronger moment-based bound for the smooth error is unnecessary for the claimed estimate.

Combining these separately justified estimates gives exactly (17) and (18), with all three positive exponents in the declared interval.

## 6. Moment hypothesis, cutoffs, and scope

The hypothesis covers nonnegative smooth envelopes. For any real test dominated by such an envelope, expansion of an even moment and nonnegativity of zero-field Ising spin correlations bound that moment by the envelope moment. Hölder then bounds products of finitely many signed smears, including the uniformly bounded sampled smooth families above. No extra mixed-moment or independent-field hypothesis is hidden in the proof.

Compact cutoffs for polynomial conformal vector fields can equal the desired fields on a neighborhood of every probe support and the fixed stencil neighborhoods. Since all derivatives of a product probe vanish outside the relevant supports, cutoffs in the exterior do not affect these inserted identities. This establishes local algebraic consistency on the stated probes, not a cutoff-free global score limit.

The note correctly separates:
1. exact finite Boolean consistency;
2. conditional control of its smeared error;
3. the still unproved vanishing of a special-conformal response.

Every differentiable collection of moments can satisfy the differential commutator identity, even with nonzero symmetry-breaking derivatives. Accordingly the new estimates neither eliminate the raw local quartic obstruction nor establish a separated stress tensor, trace improvement, Gaussian exclusion, or the original conformal scaling-limit objective.

## 7. Finite checker scope

The checker was read. Its commutator test applies to every Walsh basis function and configuration on four spins, with both nonzero diagonals and antisymmetric entries. Its adjoint is computed directly from the finite weighted inner product, independently of the displayed flip-adjoint formula. A nonzero Boolean remainder supplies a useful negative control.

The companion seven-site checks concern the contact polynomial and orbit coefficients. These exact computations support the finite identities; they do not certify the moment assumption, any critical exponent, or the analytic mesh estimates. The review conclusions above come from the explicit calculations, coefficient bounds, and quantifiers, not from matching finite tests.

