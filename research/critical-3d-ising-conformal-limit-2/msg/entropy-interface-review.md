# Review of information retained across an interface

Date: 2026-10-06. This reviews [entropy-interface-bound.md](entropy-interface-bound.md), equations (1)–(21), including the added statements (13a)–(13i). The initial complete independent review covered the mutual-information decomposition, pair constant, channel costs, local posterior bound, Bayes identity, and smooth-source Hellinger inequality. The direct-affinity refinement was proposed during that review and then checked in full by a fresh reviewer who had not participated in its derivation. The written proof and that fresh review were both read before the addendum below was accepted.

**Verdict: pass.** The main result gives an area-order lower bound on the averaged posterior mutual information of the complete microscopic left and right configurations under a subarea information budget. Its local version applies in an infinite Gibbs state and gives an area-order lower bound with probability tending to one when the observation budget at the matching endpoints is subarea. A separate direct-affinity argument also makes the distance of the posterior window law from every left/right product law tend to one in total variation, in probability over the record. The finite-box comparison with the cut Gibbs posterior holds under the same observation channel. These interface results supply no lower bound for the information of fixed smooth source observables. The separate final lemma correctly converts a positive averaged source covariance residual into positive conditional mutual information.

## Induced matching and pair law

For a flat nearest-neighbor interface, crossing bonds indexed by one tangential checkerboard class have no edge joining endpoints of different selected bonds. Thus the selected endpoints form an induced matching. There are at least \(\lfloor N^2/2\rfloor\) such bonds in an \(N\times N\) square.

Once all other spins are conditioned on, the Hamiltonian on the selected endpoints is a sum of independent two-spin Hamiltonians. Each endpoint has at most five neighbors outside its matching partner, so the conditional fields satisfy \(|h|,|k|\le5\beta\). This proves the factorization and the field bound in (5), including endpoints near the free boundary.

Write \(v_\beta=\operatorname{sech}^2(6\beta)\). The conditional regression coefficient obeys

\[
b=\frac12\int_{h-\beta}^{h+\beta}\operatorname{sech}^2 u\,du
\ge\beta v_\beta.
\]

The conditional variance of the other spin, after exposing the first, is at least \(v_\beta\). The total variance formula therefore gives \(\operatorname{Var}(t)\ge v_\beta\). Since \(\mathbb E[s\mid t]=a+bt\),

\[
\operatorname{Cov}(s,t)=b\operatorname{Var}(t)
\ge\beta v_\beta^2.
\]

For binary spins, if \(d\) is the difference between the joint and product probability of the outcome \((+,+)\), the four signed probability differences are \((d,-d,-d,d)\), and \(\operatorname{Cov}(s,t)=4d\). Hence the \(\ell^1\) distance is exactly the absolute covariance. Pinsker's inequality with natural logarithms gives

\[
I(s;t)\ge\frac12\operatorname{Cov}(s,t)^2
\ge\frac{\beta^2v_\beta^4}{2}=c_\beta.
\]

Every constant in (1) and (6)–(8) therefore has the stated normalization.

## Full mutual information

The conditional matching estimate does lower-bound the unconditioned mutual information of the complete sides. This does not rely on a general assertion that conditioning decreases mutual information.

To see the exact distinction, write the full left and right configurations as \((A,X)\) and \((B,Z)\), where \(X,Z\) are the selected endpoints and \(A,B\) are their respective complements. Then

\[
\begin{aligned}
I(A,X;B,Z)
={}&I(A;B)+I(A;Z\mid B)\\
&+I(X;B\mid A)+I(X;Z\mid A,B)\\
\ge{}&I(X;Z\mid A,B).
\end{aligned}
\]

For every fixed complement configuration, the last conditional law is a product of the matching pair laws. Its mutual information is the sum of their mutual informations. Averaging the pair bound therefore proves (9).

The fact that \(A\) and \(B\) belong to the two configurations entering the mutual information is essential to this argument. It does not justify conditioning on an unrelated exterior variable while retaining only smaller interior observables on the left and right. The first result uses the complete-box partition; the infinite-state extension below uses a complete finite window containing every neighbor of the selected endpoints.

For every record \(Y\), the chain identity

\[
I(\sigma_L;\sigma_R\mid Y)
=I(\sigma_L;\sigma_R)
+I(\sigma_L;Y\mid\sigma_R)-I(\sigma_L;Y)
\]

and data processing \(I(\sigma_L;Y)\le I(\sigma;Y)\) prove (2). Conditional mutual information here is the expectation over the true record law of the posterior mutual information. Equation (2) is an averaged assertion; the separate typical-record conclusion is checked below.

## Observation cost and scale

For the Gaussian channel and the product standard normal reference \(\gamma\), the exact information decomposition is

\[
\mathbb E_\mu D(K_\sigma\Vert\gamma)
=I(\sigma;Y)+D(P_Y\Vert\gamma).
\]

The first term on the left is \(\frac12\sum_i s_i\), since \(\sigma_i^2=1\). Nonnegativity of the output divergence proves (11), with no hypothesis on the Ising covariance or on the posterior fields.

For a spin-independent random pin set, the mask itself carries no spin information. Conditional on that mask, revealing the selected colors costs at most one binary entropy per revealed spin. Thus

\[
I(\sigma;A,\sigma_A)=H(\sigma_A\mid A)
\le(\log2)\mathbb E|A|.
\]

The pin indicators need not be mutually independent. Independence of the mask from the spins is the condition used.

A bounded physical slab contains \(O(N^3)\) sites. The displayed precision or pin probability of order \(\alpha N^{-(3-p)}\) therefore gives the budget \(O(\alpha N^p)\). For \(p<2\) and \(\alpha_N=o(N^{2-p})\), that cost is \(o(N^2)\), while the matching lower bound is a positive constant times \(N^2\). This verifies the claimed lower bound and its strength dependence. The finite information estimate itself assumes no power law; the exponent only specifies the observation budget in this application.

The expected divergence of the posterior from the product of its own side marginals is exactly this conditional mutual information. For any other product reference depending on the record, the corresponding divergence adds the two marginal divergences. Hence an expected full-state product approximation cannot have vanishing relative entropy at this budget, even with the best product reference. Data processing goes in the direction allowing coarse observables to lose this information; it yields no positive lower bound for fixed smooth sources.

## Infinite Gibbs state

Let \(S\) be the selected matching endpoints, and let the finite window \(W\) contain \(S\) and all their neighbors. By the DLR equation, the conditional law of \(\sigma_S\) given the entire complement \(S^c\) is the product of the pair kernels already used. This kernel depends only on spins in \(W\setminus S\). Taking its conditional expectation given \(\sigma_{W\setminus S}\) leaves the same kernel. Thus integrating out the exterior of \(W\) introduces no extra interaction among the selected endpoints. The same information decomposition inside the partition \(W_L\cup W_R\) proves (13a).

For records outside as well as inside \(W\), data processing bounds the window-record information by the information between the full configuration and the record. The Gaussian comparison with standard noise still costs \(\frac12\sum_i s_i\), because only the observed coordinates enter the channel; the pin cost is likewise unchanged. Neither argument requires the infinite Gibbs state to have zero magnetization. This verifies the scope of (13b) and its consequences for the actual critical state.

The stated extension to summable infinite Gaussian precision is also valid. For increasing finite subsets of the record, the conditional probabilities of each finite-window configuration form bounded martingales. Their conditional entropies converge, since the window has a finite alphabet. Expressing conditional mutual information as a combination of those conditional entropies passes the finite-record inequality to the full record, with the convergent total precision bound. This uses convergence, not an incorrect monotonicity assertion for conditional mutual information as the record grows.

## Typical observation record

For the combined experiment, the pin set is independent of both the spins and the Gaussian noises. This condition ensures that the posterior retains the asserted local Gaussian fields and exact pin constraints without an additional selection likelihood.

At an endpoint with \(s_i>1\), the probability of being bad is at most one and hence at most \(s_i\). At an endpoint with \(s_i\le1\),

\[
\mathbb P(|H_i|>1)
\le\mathbb E H_i^2=s_i+s_i^2\le2s_i.
\]

Adding the probability that the endpoint is pinned and summing proves (13c). No independence between different bad-endpoint events is required.

For each fixed record, the set of good matching pairs is deterministic. Conditioning on the other window spins leaves these unpinned pairs independent. Their original neighbor fields have absolute value at most \(5\beta\), and their own Gaussian fields have absolute value at most one. Records outside the window cannot change this conditional kernel once every neighboring spin is fixed. Thus the pair proof applies with \(\operatorname{sech}^2(6\beta+1)\) in place of \(v_\beta\), giving the constant \(c_{\beta,1}\) in (13d).

A bad endpoint spoils at most one of the original matching pairs, so at least \((m-B(Y))_+\) pairs remain. The complement chain argument is valid for this record-dependent choice after fixing the record. This proves the pointwise lower bound for \(J(Y)\). Markov's inequality for \(B(Y)\) then gives the displayed probability estimate.

There are \(O(N^2)\) selected endpoints. Under a bounded natural profile, each has precision and pin probability of order at most \(\alpha_N N^{p-3}\), so the right side of (13c) is \(O(\alpha_N N^{p-1})\). Its ratio to \(m\asymp N^2\) tends to zero when \(\alpha_N=o(N^{3-p})\). This sharper condition is correct: the direct local posterior argument pays only for records at selected endpoints, whereas the earlier entropy-subtraction bound pays for the whole observation record.

The conclusion is an extensive microscopic posterior mutual information with probability tending to one. It is not a uniform positive lower bound on every record, since sufficiently informative endpoint records can remove the corresponding pairs.

## Direct-affinity addendum

The fresh independent check of the written section (13e)–(13i) passes. This is a new proof of total-variation separation, not a deduction from the large mutual information or a reversed Pinsker inequality.

Fix a supported record, retain its \(q\) good matching pairs, and condition on all other window spins. Each retained pair has \(|h|,|k|\le H=5\beta+1\). Its square-root probability matrix \(M\) satisfies

\[
\|M\|_{\mathrm F}^2=1,
\qquad
\det M=\frac{2\sinh\beta}{Z(\beta;h,k)},
\qquad
Z(\beta;h,k)\le4e^{\beta+2H}.
\]

Thus \(\det M\ge d_\beta>0\) for precisely the constant in (13e). In particular \(0<d_\beta<1/2\). The squared singular values sum to one and have product \((\det M)^2\), so their larger value is at most \((1+\sqrt{1-4d_\beta^2})/2\). This verifies the claimed uniform bound \(\|M\|_{\mathrm{op}}\le\rho_\beta<1\).

The conditional law of the retained pairs is a product over pairs. Its square-root joint probability matrix, with all left endpoints indexing rows and all right endpoints indexing columns, is therefore \(\bigotimes_{j=1}^q M_j\). The square roots of any two endpoint-vector probability laws are unit Euclidean vectors. Their affinity with that conditional pair law is at most the operator norm of the tensor matrix, bounded by \(\rho_\beta^q\). This permits arbitrary dependence among the left endpoints and arbitrary dependence among the right endpoints in the reference law; only independence across the two sides is used.

For an arbitrary full-window product reference \(Q_L\otimes Q_R\), condition on the split complement \(O=(O_L,O_R)\). The retained endpoint law remains a product across sides, namely \(Q_L(\cdot\mid O_L)\otimes Q_R(\cdot\mid O_R)\), on every fiber with positive reference weight. The affinity disintegrates exactly as the sum of the conditional affinities weighted by \(\sqrt{\pi_Y(O=o)Q(O=o)}\). Zero-weight fibers contribute zero, and these weights sum to at most one. Consequently,

\[
\operatorname{Aff}(\pi_Y,Q_L\otimes Q_R)
\le\rho_\beta^q
\le\rho_\beta^{(m-B(Y))_+}.
\]

Since \(\min\{p,q\}\le\sqrt{pq}\), total variation normalized to \([0,1]\) is at least one minus affinity. This proves (13f) uniformly over every product reference, including references chosen after seeing the record. The assertion is proved pointwise for each fixed record and all reference laws; no exchange of an infimum and an expectation is needed.

On \(B(Y)\le\eta m\), the displayed lower bound is at least \(1-\rho_\beta^{(1-\eta)m}\). The earlier Markov estimate gives (13i), including its failure probability \(\mathbb E B(Y)/(\eta m)\). Hence the distance infimum tends to one in probability under the endpoint-budget condition, in particular for bounded natural profiles with \(\alpha_N=o(N^{3-p})\).

The same finite-window local DLR justification gives the stated infinite-Gibbs-state scope. Coarse source observables can still discard this microscopic dependence. The new proof supplies no coarse-source lower bound.

## Cut Gibbs reference

Each endpoint of a selected flat-interface bond has exactly one possible crossing neighbor, its selected partner. Deleting every crossing bond therefore changes the coupling within each selected pair and does not change its fields induced by the conditioned complement. This verifies the identical-field assertion used in (14)–(15).

For \(f(t)=\log Z(t;h,k)\), the pair divergence is

\[
D(P_\beta^{h,k}\Vert P_0^{h,k})
=\beta f'(\beta)-f(\beta)+f(0)
=\int_0^\beta t f''(t)\,dt.
\]

Here \(f''(t)=\operatorname{Var}_t(su)\). Conditional on \(u\), this is bounded from below through the variance of \(s\), whose conditional field has absolute value at most \(5\beta+t\le6\beta\). Thus \(f''(t)\ge v_\beta\). The relative-entropy chain rule first conditions on the complement and then sums the independent pair divergences, proving the constant \(m\beta^2v_\beta/2\) in (14).

For a common channel \(K\), the joint spin-record divergence equals the prior divergence:

\[
D(\mu K\Vert\nu K)=D(\mu\Vert\nu).
\]

Disintegrating the same joint laws by the record gives (16), with the posterior divergence averaged under \(P_Y=\mu K\). This is an equality for the same channel and the stated record laws; no change of averaging law or replacement by a free-boundary posterior occurs.

For the Gaussian channel, joint convexity with mixing weights \(\mu(\sigma)\nu(\tau)\) bounds the output divergence by the averaged divergence between the conditional Gaussian laws. Each such divergence is \(\frac12\sum_i s_i(\sigma_i-\tau_i)^2\). Under the independent coupling, both prior magnetizations vanish, so the mean square difference is exactly two. This proves the coefficient one in (17). Bounding the square difference by four gives the stated coefficient two without spin-flip symmetry.

For pins, every full single-spin conditional under the cut law assigns probability at least \(q_\beta=(1+e^{12\beta})^{-1}\) to either color. Conditional probabilities after only partial exposure are averages of those full conditionals, so retain the same bound. Consequently, for each fixed pin set and assignment, its probability under \(\nu\) is at least \(q_\beta^{|A|}\). The relative entropy is at most this worst negative log probability, because the entropy of the pin assignment under \(\mu\) is nonnegative. Averaging over the common independent mask gives (18).

Actual pin colors and the induced signed fields are preserved in these posterior laws. The proof does not substitute an unconditioned overlap law or erase the pin colors.

## Smooth-source information lemma

For the final lemma, take \(P=\mathcal L(U,V,Y)\) and the conditionally independent law \(Q=P_Y P_{U\mid Y}P_{V\mid Y}\). Then

\[
D(P\Vert Q)=I(U;V\mid Y),
\qquad
\mathbb E_P UV-\mathbb E_Q UV
=\mathbb E\operatorname{Cov}(U,V\mid Y)=r.
\]

If the divergence is infinite, the assertion is immediate. Otherwise, using any common dominating measure with densities \(p,q\), factor \(p-q=(\sqrt p-\sqrt q)(\sqrt p+\sqrt q)\). Cauchy–Schwarz, \((\sqrt p+\sqrt q)^2\le2(p+q)\), and the squared-Hellinger bound \(\int(\sqrt p-\sqrt q)^2\le D(P\Vert Q)\) give

\[
r^2\le2D(P\Vert Q)
\left[\mathbb E_P U^2V^2+\mathbb E_Q U^2V^2\right].
\]

The first mixed moment is at most \(\sqrt{\mathbb E U^4\mathbb E V^4}\). For the second,

\[
\begin{aligned}
\mathbb E_Q U^2V^2
&=\mathbb E\left[\mathbb E(U^2\mid Y)\mathbb E(V^2\mid Y)\right]\\
&\le\sqrt{
\mathbb E[\mathbb E(U^2\mid Y)^2]
\mathbb E[\mathbb E(V^2\mid Y)^2]}\\
&\le\sqrt{\mathbb E U^4\mathbb E V^4}.
\end{aligned}
\]

This proves (19)–(20), including the denominator factor four. The zero-denominator convention in the main note is valid. Nonnegative linear spin sources in the spin-flip symmetric zero-field law have mean zero, and the stated Lebowitz fourth-moment bound yields \(\sqrt{\mathbb E U^4\mathbb E V^4}\le3\operatorname{Var}(U)\operatorname{Var}(V)\). Thus the factor twelve in (21) also checks. This last simplification is not asserted for every zero-field-specification Gibbs state allowed in the interface theorem; such a state can have nonzero magnetization.

This lemma can transfer a separately established nonzero averaged posterior covariance into positive conditional information without assuming entropy convergence. It does not establish that covariance residual, nor does it provide the native coarse-information upper bound needed to contradict it.

## Scope

The reviewed results concern native Ising laws, their actual records, and exact information, affinity, or local DLR identities. The finite-window information and affinity theorems apply directly inside an infinite Gibbs state. The local posterior arguments give lower bounds for each record in terms of its remaining good matching pairs, and hence an area-order information bound and total-variation separation with probability tending to one under the stated endpoint budget. The cut-reference divergence calculation remains restricted to the specified finite-box priors.

The total-variation conclusion has its own direct-affinity proof; it is not inferred from large entropy. None of the interface lower bounds transfers to fixed smooth sources. The proof and this review establish neither non-Gaussianity of the critical scaling limit nor the full original research objective.
