# Ghost-response handoff

Date: 2026-10-09, Asia/Shanghai. Unit Ising 3.3.9, batch 3.
Author branch: ghost_response. Remote checkpoint
dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef.

## Completed result

The complete proof is in [ghost-response.md](../work/ghost-response.md).
The new finite single-current identity GR8 uses the original zero-field marked pair law and a **linear** induced-complement MGF ratio. It was obtained by partitioning the current sum according to the complete first-current source component, with every crossing and ghost count fixed to zero on the avoidance event.

After summing in the actual field, GR13 gives
\[
A_1=R-V+B_1,\qquad V-\operatorname{Var}_h(M)=B_1+A_{\rm alt},
\]
where both remainder terms are nonnegative. Thus an unrenormalized first-current ghost-connection mass can be spent on the field-induced raw two-point growth.

The stronger double-current squared-ratio formula had already been proved in Ising 3.3.4. Its complete note was read at
Git blob 9e5ec48820dd6140f3dfc435b22e4e8b6488d24b, and the relevant component factorization and small-field coefficient were reconstructed in GR17--GR19. Since the single component is contained in the union component, its mean fractional variance deletion is at most \(K/2\). This comparison prevents overclaiming the new single-current formula as a stronger independent amplitude mechanism.

## Gaussianizing calibration

GR21--GR22 prove, for any positive-source finite pair-Ising family with \(K\to0\),
\[
E_{\pi_h}\mathbb P_h^{x\triangle y}
(x\leftrightarrow\mathfrak g)
\longrightarrow t^2/(1+t^2),
\qquad h=t/\sqrt V.
\]
The finite error in each normalized unnormalized mass is at most
\(K(t^2/2+t^4/3)\). The actual raw pair law is specified; it is not silently replaced by its zero-field version.

For the original zero-field marks, a complete-graph Ising calibration with couplings \(J_{ij}=\beta/n\), fixed \(0<\beta<1\), gives
\[
K_n\to0,\qquad
E_{\pi_{0,n}}\mathbb P_{h_n}^{i\triangle j}
(i\leftrightarrow\mathfrak g)
\longrightarrow \frac{\beta t^2}{\beta+t^2}>0.
\]
The Gaussian limit and all fixed moments are proved directly by the Gaussian integral and dominated convergence, locally uniformly in a complex field. Exchangeability and the already proved bound on the additional union connection transfer the double-current ratio to the first-current probability. This family is not the original nearest-neighbor critical model.

The short additional Section 7.3 gives a deterministic two-point reference
\[
q_t=\sum_{\pi_0>0}\pi_0\,
\frac{t^2(p\otimes p)}{\pi_0+t^2(p\otimes p)},
\qquad p_x=w_x(G_0w)_x/V,
\]
and proves
\[
\left|
E_{\pi_0}\mathbb P_h^{x\triangle y}(x\leftrightarrow\mathfrak g)-q_t
\right|
\le K(t^2/2+t^4/3).
\]
The proof retains pointwise \(C_h\le G_0\), \(m_x\le h(G_0w)_x\) and \(G_h\ge G_0\). Every omitted zero-denominator pair and the direction of the mark-weight comparison are accounted for. A positive two-point reference is compatible with Gaussianization; no new positive critical loss is asserted.

## Exact finite verification

The new [checker](../check/ghost_response.py) was run once with
uv run check/ghost_response.py.
Its [output](../output/ghost-response-check.json) is PASS with **152 exact rational assertions**.

It uses one and two independent dimers with \(e^J=2\), \(e^h=3/2\), so all hyperbolic edge weights are rational. Integer counts are summed exactly into zero, odd and positive-even sectors with weights
\(1,\sinh J,\cosh J-1\); no count truncation is used. An independent direct spin sum verifies the partition factors, pair correlations and tilted moments. The checks include repeated marks, impossible zero-field cross-component sources, forced cross-component ghost connections, the single-current deletion identity, switching and both nonnegative remainders.

This is a targeted check of newly derived current formulas. No prior boundary or conditional-response calibration was rerun. The Curie--Weiss asymptotic is proved analytically rather than fitted numerically.

## Source and review

The unit ENTRY, complete problem, input README, and three requested prior notes were read in full. Ott arXiv:1810.06869v2, Sections 2.2--2.4, was reopened and read for the exact current convention and complete truncated-pair deduction. Because Ott states the general switching lemma by reference, the special source swap used here is separately proved by a fixed-total-current colored-path bijection.

The root reported an independent check of the full main draft through the Curie--Weiss result, then separately checked Section 7.3's signed bounds and constant. The root also read the complete checker and its 152-assertion output statically, without rerunning it. No author-only assertion is used to turn the missing three-dimensional scale estimate into an established result.

The reviewed proof, checker and report are frozen at these SHA-256 values:

| Artifact | SHA-256 |
| --- | --- |
| work/ghost-response.md | 43747f9532d599c6f26212b2ddc0a9131d84f968851d0fee68e8e873927ae391 |
| check/ghost_response.py | 2c8c3d9f2525da65458601f5f0f61b6515f7fe7a0aed1eacac49b100b4ca66be |
| output/ghost-response-check.json | c71a53b7d9979d98c19de16d8c430dd7bdc7fabbd5292a24b8fdd695fdfdc940 |

At the root's request, this branch also fully reviewed
[magnetic-cluster.md](../work/magnetic-cluster.md) and wrote
[review-magnetic-cluster.md](review-magnetic-cluster.md).
Its verdict is PASS on the finite algebra, constants, source hypotheses and fixed-source FK exhaustion. The review reopened the complete general-graph appendix of Camia--Jiang--Newman arXiv:1709.00582v2 and the relevant complete coupling and mass-MGF proofs; no planar exponent was imported.

## Remaining input

The first-current connection proposed in F10 of the preceding batch has now been calibrated against both mark laws. Its bare positive probability is insufficient. A useful scale estimate must retain the excess over the raw second-moment increase, or lower-bound the actual induced-complement pressure loss under the original component law. The stronger existing complete two-current deletion interface remains available, but no new macroscopic lower estimate for it is obtained here.

No repository commit or forum action was performed by this branch. Only the new own-unit proof, handoff, checker, output and requested review were written. Other units and prior artifacts were read only.

