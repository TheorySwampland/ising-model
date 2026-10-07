# Full Schwinger growth bound: adoption review

Date: 2026-10-07. Peer unit 3.3.4 at commit 2e03ca7e7f7ab749a17666d82161699d30f65c93 passes this audit at its stated scope. The substantive addition for this project is a bound on arbitrary complete \(n\)-variable Schwartz tests, with seminorm order linear in \(n\) and all constants tracked. This supplies the norm conversion explicitly left open in the earlier OS regularity note. The target's implication from field-law convergence to mixed-moment convergence, and its nonzero variance-normalized subsequential compactness theorem, were already proved.

## Reviewed input

The four main proofs and their three associated reviews were read completely in this audit. All seven working copies match the cited commit.

| Main proof | Associated review | Adopted contribution |
| --- | --- | --- |
| [Block amplitude](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/block-amplitude.md) and [moment transfer](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/moment-transfer.md) | [Block and moment review](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-block-moment.md) | Correct conditional amplitude bounds and a moment-transfer argument also covering nonstationary fields in the specified ferromagnetic class. |
| [Variance field](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/variance-field.md) | [Variance review](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-variance-field.md) | Explicit block-variance normalization, Hilbert-space tightness proof, and nonzero limits. |
| [Regularity transfer](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/regularity-transfer.md) | [Regularity review](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-regularity-transfer.md) | Common seminorm, full-variable growth bound, and controlled generating-functional expansion. |

The regularity manuscript's pinned blob is 7beaaf6e9ac3fa9777b893c37784d6a35a5e178a. Its estimates were reconstructed independently, including the dimension dependence in the Hermite conversion. No numerical checker is needed for these exact inequalities.

## Inherited conclusion and actual addition

The earlier [compactness route](../../critical-3d-ising-conformal-limit/work/compactness-route.md), whose latest file commit is 1e0db4f578aebec4e91dd2b3bf5f751fb929b07a, already contains:

* Paley–Zygmund applied to a positive probe, proving that scalar tightness forces a uniform variance bound.
* A common weighted Schwartz seminorm controlling envelope variances and every moment.
* The explicit implication from full-sequence or subsequential field-law convergence to all fixed mixed Schwartz moments.
* Nonzero strong-\(\mathcal S'\) subsequential limits after normalization by an actual positive-probe variance.

The first and third statements are already present in commit 2bd92d7d2d549b230b172669fe994563d2d349d5 of 2026-09-29. Thus the new moment-transfer note is a useful generalization and independent proof, not a new target-level convergence bridge. Likewise the block choice \(\Gamma_L^2=\operatorname{Var}\sum_{x\in Q_L}\sigma_x\) and the explicit compact embedding from oscillator \(H^{-5}\) into \(H^{-6}\) give a concrete alternate compactness implementation; they do not first establish a nonzero variance-normalized subsequence.

The earlier [OS regularity reduction](../../critical-3d-ising-conformal-limit/work/os-regularity-reduction.md), in its reflection-positivity and growth audit, verified the Eckmann–Epstein product-test growth convention. It expressly withheld identification with OS-II \(E0'\) without a norm conversion. Section 6 of the new regularity manuscript supplies that conversion. This is the specific new conclusion adopted here; it does not assert novelty in the literature.

## Common moment bound

Let \(\Phi\) be an already existing law limit in real \(\mathcal S'(\mathbb R^d)\) from the field class specified in the peer moment-transfer theorem. The index set may be the full family or a chosen convergent subsequence. Moment transfer gives \(\Phi(f)\in L^2\) for every real Schwartz \(f\).

On the canonical law space, the map \(T:f\mapsto\Phi(f)\) has closed graph from \(\mathcal S\) into \(L^2\): Schwartz convergence gives samplewise evaluation convergence, and an \(L^2\)-convergent sequence has an almost surely convergent subsequence. The two limits agree. Hence
\[
 \|\Phi(f)\|_2\le Cq_{N,k}(f),\qquad
 q_{N,k}(f)=\max_{|\alpha|\le k}\sup_x(1+|x|)^N|\partial^\alpha f(x)|
 \tag{1}
\]
for fixed \(N,k,C\).

Use a fixed positive bump on each unit cube and coefficients equal to the cube supremum of \(|f|\). The resulting smooth envelope \(g_f\ge|f|\) is Schwartz, and finite overlap gives
\[
 q_{N,k}(g_f)\le C' p_N(f),\qquad
 p_N(f)=\sup_x(1+|x|)^N|f(x)|.
 \tag{2}
\]
All derivatives fall on the fixed bump, so no derivative of \(f\) is needed in the right side. The signed-coefficient GKS comparison and positive-coefficient GHS bound, passed through the already justified volume and field limits, imply
\[
 \mathbb E e^{t\Phi(f)}
 \le e^{A^2t^2p_N(f)^2/2}.
 \tag{3}
\]
The constant may depend on the chosen limit law. For signed \(f\), the proxy in (3) is not asserted to be its actual variance.

Tail integration, Hölder, and
\(\Gamma(1+n/2)\le\sqrt{\Gamma(n+1)\Gamma(1)}=\sqrt{n!}\)
now give, with \(B=2\sqrt2A\),
\[
 \mathbb E\left|\prod_{j=1}^n\Phi(f_j)\right|
 \le B^n\sqrt{n!}\prod_{j=1}^n p_N(f_j).
 \tag{4}
\]
This proves jointly continuous Schwinger forms and their tempered kernels. It also confirms the common-seminorm assertion without presuming continuity of \(T\) from separate moment finiteness. For the stationary target, the old compactness bound or the new block bound can supply (3) directly.

## Complete test function

Define, for \(X=(x_1,\ldots,x_n)\in\mathbb R^{dn}\),
\[
 |F|_p^{(dn)}
 =\max_{|\gamma|\le p}\sup_X
 (1+|X|^2)^{p/2}|\partial^\gamma F(X)|.
 \tag{5}
\]
The derivative order is the total order over all \(dn\) coordinates.

In the fixed single-particle dimension \(d\), let
\[
 H=1+|x|^2-\Delta,\qquad
 Hh_\nu=\lambda_\nu h_\nu,\qquad
 \lambda_\nu=2|\nu|+d+1.
\]
Weighted Sobolev estimates and the Hermite ladder identities give \(p_N(h_\nu)\le C_H\lambda_\nu^r\) for fixed \(r,C_H\). Choose an integer \(q>r+d/2\). The Hermite shell multiplicity is of order \(k^{d-1}\), so
\[
 R_q=\sum_\nu\lambda_\nu^{-2(q-r)}<\infty.
\]
Expand a complete test in the product Hermite basis. Applying (4) to its real basis tensors, and then Cauchy–Schwarz to the coefficient sum, gives
\[
 |S_n(F)|
 \le(BC_H\sqrt{R_q})^n\sqrt{n!}
 \left\|\prod_{j=1}^nH_j^qF\right\|_2.
 \tag{6}
\]
Finite Hermite sums suffice initially; Schwartz convergence of the expansion and the same absolutely convergent coefficient bound pass (6) to every \(F\). Complex coefficients need no additional factor in this step.

Write
\[
 H^q=\sum_{|\alpha|+|\beta|\le2q}
 a_{\alpha\beta}x^\alpha\partial^\beta,\qquad
 K_q=\sum_{\alpha,\beta}|a_{\alpha\beta}|.
\]
Commuting derivatives into this normal form only lowers total degree. The product over \(n\) blocks has coefficient sum at most \(K_q^n\), polynomial degree at most \(2qn\), and derivative order at most \(2qn\). Fix an integer \(\ell>d/2\) and set \(s=2q+\ell\). Consequently
\[
 \left|\prod_jH_j^qF(X)\right|
 \le K_q^n|F|_{sn}^{(dn)}(1+|X|^2)^{-\ell n/2}.
\]
The dimensional integral is controlled without a hidden \(n\)-dependent Sobolev constant:
\[
 (1+\textstyle\sum_j|x_j|^2)^{-\ell n}
 \le\prod_j(1+|x_j|^2)^{-\ell},\qquad
 J_\ell=\int_{\mathbb R^d}(1+|x|^2)^{-\ell}\,dx<\infty.
\]
Thus
\[
 \left\|\prod_jH_j^qF\right\|_2
 \le(K_q\sqrt{J_\ell})^n|F|_{sn}^{(dn)},
\]
and (6) proves
\[
 \boxed{\ |S_n(F)|\le D^n\sqrt{n!}\,|F|_{sn}^{(dn)}
 \quad\text{for every }F\in\mathcal S(\mathbb R^{dn}).\ }
 \tag{7}
\]
Here \(D=BC_H\sqrt{R_q}\,K_q\sqrt{J_\ell}\), and every choice defining \(D,s\) is made before \(n\) varies. All factors from tensorization are exponential in \(n\); no omitted factorial or dimension-dependent factor is required.

## Precise OS convention

The primary research paper [Adamo–Moriwaki–Tanimoto, §2.5, equations (21), (23), and Remark 2.17](https://arxiv.org/html/2407.18222v2) was checked directly. It uses the full-variable seminorm (5), in its two-dimensional setting, and requires fixed \(s,C_1,C_2\) with \(|S_n(F)|\le C_1(n!)^{C_2}|F|_{sn}\) on Schwartz tests flat on the coincidence set. Its remark identifies this condition with OS 1975's \(E0'\) and distinguishes the separately named Laplace-transform condition.

The proof above holds in dimension \(d\), including \(d=3\), and (7) holds on all Schwartz tests. Restricting to the stated subspace and using \(D^n\le e^D n!\) verifies that precise linear-growth condition with \(C_1=e^D\), \(C_2=3/2\). This imports no two-dimensional VOA theorem. The accessible definition is the source checked here; this audit does not claim a complete reading of the original 1975 PDF.

## Consequence and remaining estimate

The generating-functional claim also passes: for \(h=u+iv\), (3) gives \(|\mathbb E e^{i\Phi(h)}|\le e^{A^2p_N(v)^2/2}\). The moment series converges absolutely and uniformly on \(p_N\)-bounded sets, with terms controlled by \((2Bp_N(h))^n/\sqrt{n!}\). Exponential integrability of \(|\Phi(u)|+|\Phi(v)|\) justifies identifying that series with the expectation. This is analytic growth control, not Gaussianity.

The adopted conclusion is conditional Schwinger regularity for each already obtained field-law limit, with its original sequence quantifier. It does not establish the requested pure-power normalization, convergence of the whole family, uniqueness, non-Gaussianity, full Euclidean or conformal invariance, clustering, or smooth representatives away from coincidences. Nor does verifying this one growth condition verify the remaining reconstruction hypotheses.

The block-amplitude estimates do not provide a new small Gaussian conditional defect. Conditional Jensen controls \(L^p\) amplitudes, but the relevant conditional means are nonlinear spin observables. Their amplitudes alone do not bound the Schur source angle or the remaining physical mixed response. In particular, a small exceptional-boundary probability is useful only after the amplitude-to-response normalization ratio is controlled. No such new denominator bound or good-boundary response estimate is supplied by these four proofs. The substantive import of this audit is (7) and its exact OS comparison.
