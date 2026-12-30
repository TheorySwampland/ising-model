# Concurrent source checkpoint: parallel augmentation moduli

Date: 2026-10-06. Reader: the law-shape branch of Ising 3.3.2. This is a read-only mathematical checkpoint on an equal-status unit's concurrent work. It changes none of that unit's files and makes no priority comparison. The frozen batch-11 main proofs remain unchanged.

## 1. Fixed source objects and reading depth

The parent repository survey identifies remote head f698ba07ee7d7bc709bd7314096ba1ded6e4a71f. The three objects below were retrieved directly by their complete Git blob identifiers and read in full. The label “3.3.1” is the unit's role label; its actual directory has no 3.3.1 suffix.

| Document | Bytes reported by the repository survey | Git blob |
| --- | ---: | --- |
| parallel-augmentation-modulus.md | 18844 | fc0d065ef38c84e302d996a60b56d4e7bffa23d8 |
| review-parallel-augmentation-modulus.md | 6740 | cb01589b41ec92c5f5f21872c4a7173f356a88a0 |
| augmentation-relay-log-modulus.md | 16762 | 5b88ec597e766a8a577b264360c313a4e50d9f37 |

Their fixed-commit paths are:

* [Parallel proof](https://github.com/TheorySwampland/ising-model/blob/f698ba07ee7d7bc709bd7314096ba1ded6e4a71f/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/parallel-augmentation-modulus.md).
* [Parallel self-review](https://github.com/TheorySwampland/ising-model/blob/f698ba07ee7d7bc709bd7314096ba1ded6e4a71f/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/review-parallel-augmentation-modulus.md).
* [Updated forest and relay proof](https://github.com/TheorySwampland/ising-model/blob/f698ba07ee7d7bc709bd7314096ba1ded6e4a71f/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/augmentation-relay-log-modulus.md).

The finite probability spaces, sector weights, series/parallel composition, source normalization, counterexample logic, and positive modulus proof were independently checked from these texts. The displayed six-cycle rational gap was also recomputed with exact integer fractions and matched both its numerator and denominator. The peer's existing checkers and output reports were not rerun, and its self-review is correctly treated as a self-review. The parent's separate own-unit blob-inventory check is not a mathematical input here.

## 2. Conclusion for the active critical-lattice problem

The new proof gives a valid, size-independent upper modulus for a specified class of recursively constructed two-terminal series-parallel networks. It also disproves extending the forest's unit-coefficient logarithmic modulus to all finite graphs.

It does not give the missing source-preserving upper modulus in the full critical cubic-lattice state. The proof's block independence is established only under its exact one-port or two-port decompositions, and its positive theorem covers the opposite repeated-root channel and a stated pendant-source extension. Arbitrary multiport regions, arbitrary interior four-endpoint channels, and the full growing common Gaussian source are outside those quantifiers.

Thus the concurrent source adds genuine parallel-sector information beyond the earlier forest/serial stage. It does not close the native-versus-independent-augmentation transfer required by the original critical problem, and it does not change the hypotheses of any frozen batch-11 critical theorem.

## 3. Probability spaces and the source-convention factor

For a finite free zero-field ferromagnet with two distinct ports \(u,v\), the parallel proof uses

\[
t=G_B(u,v),\qquad q=t^2,
\]

and lets \(\eta\) be the probability that the \(u\)-component of \(n_1+n_2\) meets the \(v\)-component of \(n_3+n_4\), where all four currents are independent and sourceless. The physical repeated-root channel \(uu\mid vv\) uses two sourceless currents and has probability \(q\), by switching. Retaining the two root marks when their parity sources cancel is essential.

The general relay note uses original correlation-weighted ordered source pairs:

\[
\frac{w_aw_bG(a,b)}{V_w},\qquad
\frac{v_cv_dG(c,d)}{V_v}.
\]

Its averaged physical defect is

\[
\delta_{w,v}
=\frac{V_wV_v+2(\mathbb EM_wM_v)^2-\mathbb E(M_w^2M_v^2)}
{2V_wV_v}.
\]

For the same variance-normalized source, this is \(B_N/2\) in the 3.3.2 convention \(B_N=3-\mathbb EY_N^4\). This factor must be preserved in any later comparison. The independently augmented probability uses four currents; it is not the physical two-current connection probability.

## 4. Exact parallel sectors and why the hypotheses matter

The recursive network class starts from single edges with arbitrary finite nonnegative couplings. Series composition identifies only one terminal. Parallel composition identifies only the two corresponding terminals, with no other vertex or edge overlap. These are assumptions on the actual graph.

For a series articulation, each global sourceless current restricts to a sourceless current in each block: parity at the other vertices and the handshake identity force even parity at the articulation. The restrictions therefore factor. The two-block formulas are

\[
t_{\mathrm s}=t_1t_2,\qquad
\eta_{\mathrm s}=q_1\eta_2+q_2\eta_1-q_1q_2.
\]

The subtraction has the correct coefficient: the intersection of the two alternative contact events is precisely left-block crossing by the left sample and right-block crossing by the right sample.

For parallel blocks, a global sourceless current has either empty sources in both blocks or \(uv\) sources in both. Its partition is

\[
Z_{\mathrm p}(\varnothing)=Z_1(\varnothing)Z_2(\varnothing)(1+t_1t_2).
\]

Any one of the four currents in the nonempty sector connects both ports and forces augmented contact. Avoidance therefore requires all four currents to be in the empty sector. Conditional on that event, block restrictions are independent. This gives exactly

\[
t_{\mathrm p}=\frac{t_1+t_2}{1+t_1t_2},\qquad
\eta_{\mathrm p}
=1-\frac{(1-\eta_1)(1-\eta_2)}{(1+t_1t_2)^4}.
\]

The fourth power is necessary. It cannot be replaced by two, and the nonempty sectors cannot be discarded. The proof also correctly checks that blockwise avoidance implies global avoidance because the two blocks share only their ports.

This establishes independence from the exact sector disintegration. It is not an independence assumption about arbitrary regions in a critical box. More than two shared ports admits further source sectors and connectivity partitions, which the two-number state \((t,\eta)\) does not describe.

## 5. Counterexamples: what they exclude and what they preserve

The six-cycle consists of two three-edge paths in parallel, all at \(K=\log7\). Here \(\tanh K=24/25\). The derived \(q,\eta\) satisfy

\[
\eta>\left[1-\frac{(1-q)^2}{2}\right]\ge q(1-\log q).
\]

The direction of the final comparison is correct because
\(1-q(1-\log q)=\int_q^1-\log u\,du\ge(1-q)^2/2\).
Independent exact fraction arithmetic reproduced

\[
q=\frac{186624000000000000}{189436992211447201},
\]

\[
\eta-\left[1-\frac{(1-q)^2}{2}\right]
=\frac{110461888905875669460134953151}
{71772748036239814986457405621468802}>0.
\]

Series repetition gives \(Q_m=q^m\to0\) and
\(E_m=q^m[1+m(\eta/q-1)]>Q_m(1-\log Q_m)\).
Thus the failed unit coefficient is not confined to physical probabilities near one. Both probabilities still tend to zero, so this does not refute every vanishing modulus.

The pendant extension forces the two source paths at each end while leaving the core currents sourceless. Its four source labels are distinct and may be widely separated. The displayed cubic embedding has omitted ambient edges, free boundaries, and coupling \(K=\log7\). It is a finite cubic subgraph experiment, not the full critical cubic state.

The separate common-source witness uses five parallel twelve-edge paths, \(K=\log50\), and a source supported only on the two ports. Its source averaging is correct: only the two ordered channels \(uu\mid vv\) and \(vv\mid uu\) can avoid, with combined weight \(2/V^2\). The bound on the branch avoidance ratio \(h<9/16\), its fifth power under parallel composition, and the inequality \(59049/65536<1\) give the stated violation. This witness has \(\delta\) near one. It does not refute a modulus restricted to small same-source defects, or one for the prescribed diffuse critical source.

The updated relay note separately retains a fixed-coupling path counterexample to a linear fixed-channel comparison. That path coupling may equal \(\beta_c\), but the free path law still differs from the full cubic-lattice law. These parameter and graph distinctions are necessary.

## 6. The positive theorem and its verified scope

For every recursively constructed network in the stated opposite-root experiment, the parallel proof establishes

\[
q\le\eta\le
\min\left\{
1,\;
q[1+6\log(1/q)],\;
2\sqrt q-2q^{3/2}+q^2
\right\}.
\]

The constants are independent of the finite network's size, construction depth, and finite couplings. The logarithmic coefficient is six; the constant term remains one. The latter is needed for exact series composition.

The proof of the polynomial envelope is closed under both graph operations: \(1-U(t)=(1-t)^3(1+t)\) for \(U(t)=2t-2t^3+t^4\), and the series difference has the displayed nonnegative factorization. The parallel equality follows directly from the addition formula for \(t\).

For the logarithmic envelope \(f(t)=t^2(1-12\log t)\), the series identity is exact. In the nontrivial parallel case \(f(z)<1\), the proof correctly derives \(z<1/4\), \(x+y\le17/64\), and

\[
f(z)-f(x)-f(y)>4xy.
\]

The derivative bound \(\sup f'=24e^{-17/12}<9\), the positive-series certificate for \(\log(64/17)>5/4\), and the bound \(1-(1+xy)^{-4}\le4xy\) supply the required parallel estimate. The zero-input and probability-clamped branches are handled separately. This is a written structural-induction proof, not an inference from numerical nonviolations.

The theorem includes the specific pendant-source construction already proved, but not arbitrary four labels in the interior of an arbitrary series-parallel network. Consequently one cannot apply source averaging or Jensen over unproved endpoint channels to obtain the full Gaussian-source comparison.

## 7. Relation to the conditional critical obstruction

The relay note quotes its earlier augmented-collision lower bound

\[
\Theta_{\mathrm{aa}}\ge\frac{A}{4\mathcal B V^2},
\qquad
A=\sum_{x\in I}(Gw)_x^4,\quad
\mathcal B=\|(G(x,y)^2)_{x,y\in I}\|.
\]

Its positive scale-uniform consequence assumes an additional actual-lattice two-sided power comparison \(G(x)\asymp(1+|x|)^{-p}\) with \(1<p<3/2\), together with a fixed positive source plateau. This earlier collision theorem was not newly adopted through the present three-document audit; the additional hypotheses and its separate native-versus-augmentation boundary are retained.

Even under those hypotheses, the remaining useful transfer would have to preserve the original common source and prove

\[
\Theta_{\mathrm{aa},N}\le\omega(\delta_N),
\qquad \omega(r)\longrightarrow0\quad(r\downarrow0),
\]

in the full critical cubic state. The new two-terminal theorem does not establish it. Deleting cycles to obtain a forest changes the law; compressing a block to an edge while preserving only its port covariance changes its augmented contact probability, as the relay note's exact square calculation already demonstrates.

The current source therefore narrows a possible transfer mechanism: a unit-coefficient all-graph logarithmic guess is false, whereas a larger vanishing modulus survives on the proved recursive class. A general interacting-region or growing common-source modulus remains an unproved critical input. The native capacity-spread input also remains separate.

This concurrent update supplies no fixed pure-power normalization, full-sequence scalar or field limit, positive limiting fourth defect for the target model, final OS conjunction, or complete conformal covariance. The ongoing batch-11 direction and its stated open drift obligation remain consistent with the new source evidence.
