# Covariance product check

Date: 2026-10-08. This is a new targeted test of the unresolved connected-response estimate, not a rerun of the earlier FK or raw-moment certification. The executable is [covariance_product_check.py](../script/covariance_product_check.py), and the exact result is [covariance-product-check.json](../work/covariance-product-check.json).

## Question and outcome

For a finite free zero-field graph and disjoint edges \(e=\{x,y\}\), \(f=\{u,v\}\), define

\[
\mathcal Q_\eta(e,f)=
\frac{|\operatorname{Cov}_\eta(\sigma_x\sigma_y,\sigma_u\sigma_v)|}
{G_+(x,u)G_+(y,v)+G_+(x,v)G_+(y,u)}.
\]

Here \(G_+\) is the ferromagnetic two-point function on the same finite graph, with the same coupling magnitudes. The proposed coefficient-one bound is \(\mathcal Q_\eta\le1\).

No violation occurred in 234,504 exact exhaustive comparisons or 45 exact long-ladder cases. This is evidence at the tested sizes and temperatures, not a theorem for graphs with overlapping cycles. A separate elementary argument below proves coefficient one for every finite cactus graph with arbitrary finite magnitudes and signs.

All arithmetic deciding inequalities was integer or rational. Decimal approximations are display only. The spin sums reused the read-only Walsh-transform function from the earlier script; that script's entry point was not executed. The new four-state transfer calculation was independently calibrated against nine complete spin sums on one ladder; all nine integer identities passed.

The executed main command was:

    uv run research/critical-3d-ising-conformal-limit-defect/script/covariance_product_check.py

The independent transfer calibration was added and executed after the main scan; its result was appended to the same report without repeating the unchanged scan.

## Exhaustive scope

The sign enumeration fixes a positive spanning tree and varies every remaining chord sign, giving all \(2^{|E|-|V|+1}\) gauge classes. The absolute covariance and the reference denominator are gauge invariant. Every pair of vertex-disjoint edges was tested in each class.

The sampled values were \(t=\tanh K\in\{1/5,1/2,4/5\}\). The value \(K=\operatorname{arctanh}(1/5)\) is rigorously at most the three-dimensional critical inverse temperature: the degree-six path count bounds the susceptibility for \(5\tanh K<1\), giving \(\beta_c(\mathbb Z^3)\ge\operatorname{arctanh}(1/5)\). This uses the usual high-temperature path bound and \(6\cdot5^{n-1}\) as an upper bound on length-\(n\) self-avoiding paths from a vertex. Equality with \(\beta_c\) is not asserted. The other two samples test the finite-graph algebra at stronger couplings; they are not claimed to lie below \(\beta_c\).

| Graph | Gauge class count | Disjoint edge pair count | Maximum ratio at \(t=1/5\) | At \(t=1/2\) | At \(t=4/5\) |
| --- | ---: | ---: | ---: | ---: | ---: |
| \(2\times2\) ladder | 2 | 2 | 0.747034 | 0.281951 | 0.140727 |
| \(3\times2\) ladder | 4 | 11 | 0.747149 | 0.293215 | 0.195343 |
| \(4\times2\) ladder | 8 | 29 | 0.747408 | 0.310535 | 0.300482 |
| \(5\times2\) ladder | 16 | 56 | 0.747415 | 0.313180 | 0.315916 |
| \(6\times2\) ladder | 32 | 92 | 0.747422 | 0.315989 | 0.332685 |
| \(2\times2\times2\) cube | 32 | 42 | 0.721801 | 0.244212 | 0.325073 |
| \(3\times2\times2\) box | 512 | 142 | 0.720429 | 0.281990 | 0.439799 |

The report records an exact maximizing witness, covariance, denominator, gauge representative, and partition ratio for each row and temperature, as well as the largest ratio restricted to frustrated classes.

Pairs with a shared endpoint need no additional scan. For \(e=\{x,y\}\), \(f=\{x,v\}\), the established raw-moment comparison gives

\[
|\operatorname{Cov}_\eta(\sigma_x\sigma_y,\sigma_x\sigma_v)|
\le G_+(y,v)+G_+(x,y)G_+(x,v),
\]

which is precisely the proposed product sum because \(G_+(x,x)=1\). For \(e=f\), the variance is at most one and the proposed sum is at least one. Thus disjoint edges are the substantive case.

## Length probe

The exact transfer calculation uses four column-spin states on a \(2\times L\) ladder. All rungs and top-row horizontal bonds are positive. Bottom-row negative bonds select three patterns: every plaquette frustrated, alternating plaquettes frustrated, or one central plaquette frustrated. The observables are the first and last rung energies.

Each pattern was tested at \(L=4,8,16,32,64\) and all three temperatures. All 45 ratios were below one and decreased across the sampled lengths. This does not exhaust all gauge patterns at large \(L\).

For the completely frustrated pattern:

| \(t\) | Ratio at \(L=4\) | Ratio at \(L=64\) | \(Z_\eta/Z_+\) at \(L=64\) |
| --- | ---: | ---: | ---: |
| \(1/5\) | 0.387600 | \(1.60889\times10^{-11}\) | 0.817206 |
| \(1/2\) | 0.0521712 | \(4.84761\times10^{-24}\) | \(3.46634\times10^{-4}\) |
| \(4/5\) | 0.0333052 | \(9.94240\times10^{-20}\) | \(1.30620\times10^{-21}\) |

The last line shows that an extremely small bare partition ratio need not cause growth of this connected-to-product ratio. It does not prove that the inverse-partition-ratio loss can always be removed.

## Subtraction pattern

The connected subtraction is not always a cancellation of two terms with the same sign. On the \(3\times2\) ladder at \(t=1/5\), make only the rightmost rung negative and use the two positive horizontal edges between the last two columns. Exact enumeration gives

\[
\langle\sigma_e\sigma_f\rangle_\eta=-\frac1{651},
\qquad
\langle\sigma_e\rangle_\eta\langle\sigma_f\rangle_\eta
=\frac{15625}{423801},
\]

so

\[
\operatorname{Cov}_\eta(\sigma_e,\sigma_f)
=-\frac{16276}{423801}.
\]

The unsigned product denominator is \(789458/15358561\), giving

\[
\mathcal Q_\eta=\frac{124987969418}{167286544929}
\approx0.747149.
\]

Thus a proof cannot assume that the truncated subtraction reduces the absolute raw four-point term. The report records such reinforcing-subtraction cases separately.

## Cactus theorem

The coefficient-one comparison holds on every finite cactus graph, at zero field and free boundary, with arbitrary signs and finite nonnegative coupling magnitudes. Here a cactus means that no edge belongs to more than one simple cycle. The following argument was independently checked by a read-only skeptic subtask.

Write \(X_e=\eta_e\sigma_x\sigma_y\). The map from spins to these bond variables has constant multiplicity on every connected component. Their weight is proportional to \(\prod_e e^{K_eX_e}\), subject to the cycle constraints

\[
\prod_{e\in C}X_e=\prod_{e\in C}\eta_e.
\]

On a cactus these constraints involve disjoint edge sets. The bond-variable law therefore factors over individual cycles and bridge edges. Covariances between different factors vanish. Multiplication by fixed \(\eta_e\eta_f\) does not change the absolute covariance of the original bond products.

It remains to consider two disjoint edges on one cycle, in cyclic order \(x,e,y,\text{arc }A,u,f,v,\text{arc }B,x\). Put \(a=\tanh K_e\), \(b=\tanh K_f\), and let \(A,B\) also denote the products of the absolute hyperbolic tangents along the corresponding arcs. Let \(\epsilon\) be the cycle holonomy. The single-cycle partition polynomial is \(1+\epsilon abAB\); taking two coupling derivatives gives

\[
|\operatorname{Cov}_\eta(\sigma_e,\sigma_f)|
=\frac{AB(1-a^2)(1-b^2)}{(1+\epsilon abAB)^2}.
\]

For \(\epsilon=+1\) this is at most \(AB\) immediately. For \(\epsilon=-1\),

\[
(1-a^2)(1-b^2)\le(1-ab)^2\le(1-abAB)^2,
\]

so the same bound holds. The first inequality is equivalent to \((a-b)^2\ge0\).

In the reference ferromagnet, the two-point functions along the two complementary arcs are

\[
G_+(y,u)=\frac{A+abB}{1+abAB}\ge A,
\qquad
G_+(x,v)=\frac{B+abA}{1+abAB}\ge B.
\]

Other cactus blocks attached at cycle vertices do not alter these cycle marginals at free boundary and zero field. Hence even this one pairing dominates \(AB\), and adding the other nonnegative pairing proves the claim. Zero magnitudes follow by continuity. Shared-endpoint pairs were already handled above.

This theorem rules out all single-cycle, tree, and cactus constructions as coefficient-one counterexamples. The remaining finite-graph question concerns blocks containing overlapping cycles, including the tested ladders and boxes.

## Constant and limit

If a universal same-graph comparison over all coupling magnitudes holds, coefficient one is sharp. For a homogeneous frustrated square and its opposite positive edges,

\[
\mathcal Q_\eta(t)=
\frac{(1+t^4)^2}
{(1+t^2)^2(1+6t^2+t^4)}
<1,
\qquad
\lim_{t\downarrow0}\mathcal Q_\eta(t)=1.
\]

Consequently no coefficient smaller than one works uniformly even for arbitrarily weak couplings on that square.

This sharpness statement and all numerical comparisons use the same finite reference graph. Failure of that bound, if found later, would not itself disprove a bound using the larger infinite-volume critical two-point function \(G_c\): ferromagnetic volume and coupling monotonicity can make the latter denominator larger. Conversely, the present passing samples and the cactus theorem do not prove the desired critical infinite-lattice comparison, a uniform bound on arbitrary signed graphs, or a continuum Ward estimate.
