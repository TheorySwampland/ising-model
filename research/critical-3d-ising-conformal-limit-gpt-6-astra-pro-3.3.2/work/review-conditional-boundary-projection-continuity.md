# Non-author review of the conditional boundary-projection interface

2026-10-07 UTC. Unit **Ising 3.3.2**. **PASS within the stated conditional and actual-model scopes, after the explicit decoder-class repair.** Root read the complete final CP1–CP17 proof and independently reconstructed every displayed identity and limit argument. Root did not author the mathematical note. Publication makes the bounded-continuous qualification before CP7 explicit and edits its title, locating/source prose and final scope paragraph.

## 1. Exact reviewed object and source boundary

| Bound file | Bytes | SHA256 |
|---|---|---|
| work/conditional-boundary-projection-continuity.md | 17943 | 6dcc76c4f087674251768dcb9741a857ebd8a70391d3442b89b1113e4e63871b |

The complete original author object has 16,818 bytes, SHA256 881378902b18d8b03a3a766e4c6985e0bf4825909053d09fc94837dc886966b9 and Git blob 8f4cdc381bc33e02edc7446491b76f5d1beb7eb6. Its section 2–7 mathematical body is retained verbatim except for the explicit bounded-continuous decoder qualification before CP7. Both root and the author read the complete published BL1–BL16 and PS1–PS15 main sources at 047b2744f581ba861fe41424c559588792a20d72. Root filled the intervening BL pin/martingale passage directly as well as reading its compact conditional-law construction and fixed-scale limits.

This is not a fresh full audit of original DSS or every earlier SL/CR/SO dependency. Their exact earlier pins and inherited status remain in the source proofs. The current source index binds both full published files, rather than confusing them with their earlier frozen author hashes quoted in adoption paragraphs. No source repair was needed.

## 2. The variational identity is exact

Put \(m_n=E[f(A_n)\mid\mathcal F_n]\) and \(m=E[f(A)\mid Z]\), with bounded continuous real \(f\). Only \((A_n,Z_n)\Rightarrow(A,Z)\) and \(\mathcal F_n\)-measurability of \(Z_n\) are assumed. Probability spaces may vary with \(n\).

For each fixed \(h\in C_b(Z)\), the tower property gives

\[
\|m_n-h(Z_n)\|_2^2
=\|m_n\|_2^2-2E[f(A_n)h(Z_n)]+E[h(Z_n)^2].
\]

The last two expectations converge because both product tests are bounded continuous. Bounded continuous functions are dense in \(L^2(\operatorname{Law}Z)\) on a Polish space; the approximants can be clipped to the bound of \(f\). Optimizing the resulting quadratic form proves the automatic lower semicontinuity \(\liminf\|m_n\|_2^2\ge\|m\|_2^2\).

More precisely, at each fixed \(h\),

\[
\limsup_n\|m_n-h(Z_n)\|_2^2
=\bigl(\limsup_n\|m_n\|_2^2-\|m\|_2^2\bigr)+\|m-h(Z)\|_2^2.
\]

Taking the infimum over fixed continuous \(h\) gives CP5. The order is an infimum of limsups, not an interchange with an optimizing \(n\)-dependent function. The only unproved extra condition is the reverse energy inequality CP6. Together with the automatic lower bound it implies convergence of those energies and the double-limit approximation CP7. This makes CP6 necessary and sufficient for this projection-approximation property. It is not necessary for conditional independence of two particular limit variables.

A separate complete non-author peer reconstruction identified that the original phrase before CP7, allowing any \(h_j\) converging in \(L^2(\operatorname{Law}Z)\), needed its intended continuous class stated explicitly. Root checked the counterexample: \(Z_n=1/n\to Z=0\), \(f=0\), and \(h_j=\mathbf1_{\mathbb R\setminus\{0\}}\) for every \(j\). This measurable sequence is zero in the limit-law \(L^2\) space but equals one at every prelimit coordinate. The final sentence therefore requires \(h_j\in C_b\), with the preceding common clipping convention. No energy identity changes; this repair is necessary for the sentence to be correct on its literal quantifiers.

## 3. Only one conditional projection is needed to pass independence

Assume the additional finite conditional independence of \(A_n,D_n\) given \(\mathcal F_n\), with \(Z_n\) measurable there. For bounded continuous \(g(D_n)\) and \(h(Z_n)\), the finite conditional-product rule gives

\[
E[f(A_n)g(D_n)h(Z_n)]
=E[m_n g(D_n)h(Z_n)].
\]

Replace \(m_n\) by one fixed bounded continuous approximation \(h_j(Z_n)\). Cauchy–Schwarz bounds the error by the \(L^2\) approximation error times \(\|g\|_\infty\|h\|_\infty\). Weak convergence is taken at fixed \(j\), followed by the \(L^2\) approximation limit. The resulting identity extends by the bounded monotone-class argument from a bounded continuous multiplicative determining class containing constants. It characterizes \(A\perp D\mid Z\).

No conditional projection of \(D_n\) needs to converge. Conversely, the finite conditional independence must concern the actual separating sigma-field used on the left. It is not available merely because \(B_n\) is a sparse subset of a separating lattice boundary. The note keeps that distinction explicit and does not claim an unproved infinite-half-space Markov theorem.

## 4. What the pruning estimate actually controls

For the constructed inclusions \(\mathcal Z_n\subset\mathcal T_n\subset\mathcal B_n\subset\mathcal F_n\), the three projection increments in CP10 are pairwise orthogonal. Thus the squared loss is their sum with coefficient one. Centering \(U\) is unnecessary; the mean cancels from all increments.

BL supplies only the \(\mathcal B_n\)-to-\(\mathcal T_n\) term, using the same original independent mask and its deterministic pruning. Conditional on the full original mask, the spins still have their original marginal law, so the retained-record posterior is unchanged by additionally revealing the unused mask flags. No independence of retained indicators is invoked.

For nonlinear Lipschitz targets, the ordered-spin coupling first bounds the absolute source envelope; DSS then bounds every normalized pinned jump. The martingale variance budget and the genuine rank-one covariance inequality give \(C_\rho\alpha^2\varepsilon_n\operatorname{Var}(Z_{\rm env})\). Uniform envelope control is needed for this to vanish. A common \(Z_n\) used to compare the two CP6 criteria must be a function of the retained record as specified in CP9.

For the compact countable observable in BL, the fixed finite uniform net is taken before the random supremum. This proves convergence of the conditional-law discrepancy, and therefore of every bounded continuous posterior test by uniform Lipschitz approximation. The two random posterior measures consequently have the same coordinate in any joint subsequential limit. Their common limit need not be measurable with respect to the proposed limiting \(Z\). This is exactly where a preservation theorem stops short of a boundary-information identification.

The full-boundary-to-sparse-record term and the retained-record-to-declared-coordinate term in CP10 remain unproved. A finite list of continuum boundary statistics need not even be measurable in the retained record unless a corresponding construction is supplied. The note explicitly requires that construction.

## 5. Fixed Gaussian smoothing handles the density denominator

For fixed finite \(k\) and fixed \(\epsilon>0\), the joint convergence of \((A_n,Z_n^{(k)})\) gives pointwise convergence of

\[
p_n(y)=E\phi_\epsilon(y-Z_n^{(k)}),\qquad
a_n(y)=E[f(A_n)\phi_\epsilon(y-Z_n^{(k)})].
\]

The Gaussian density and its first derivatives are globally bounded at fixed \(\epsilon,k\), and \(f\) is bounded. Hence both families are uniformly Lipschitz in \(y\). Pointwise convergence plus finite compact nets makes the convergence locally uniform. The limiting \(p(y)\) is strictly positive everywhere and has a positive minimum on each compact set.

The posterior energy is \(\int a_n(y)^2/p_n(y)\,dy\). The compact part therefore converges. The inequality \(|a_n|^2/p_n\le\|f\|_\infty^2p_n\), combined with tightness of \(Z_n^{(k)}+\epsilon\eta\), controls the complement uniformly. This justifies CP12 without a false positive lower density bound on all of \(\mathbb R^k\), and without any density assumption on \(Z_n^{(k)}\).

Independent noise may be adjoined to the full sigma-field, leaving its target projection unchanged while making the noisy coarsening measurable in that enlarged field. CP13 is then an exact nonnegative projection loss.

At each fixed \(k\), the limiting noisy posterior energy approaches the noiseless finite-coordinate energy as \(\epsilon\downarrow0\). Conditional-expectation contraction through \(A\to Z^{(k)}\to Z^{(k)}+\epsilon\eta\) gives its upper bound; the already proved lower semicontinuity gives the matching lower bound. Martingale \(L^2\) convergence as \(k\) increases gives the energy conditioned on the complete declared coordinate family.

It follows that the stated order

\[
\lim_{k\to\infty}\lim_{\epsilon\downarrow0}\limsup_{n\to\infty}
R_{n,k,\epsilon}(f)=0
\]

is equivalent to CP6 under the note's measurability and joint-convergence hypotheses. No arbitrary growing \(k_n\) or vanishing \(\epsilon_n\) is authorized. In particular, choosing noise below a disappearing microscopic encoding before the scale limit can preserve precisely the hidden information excluded by this order.

## 6. The actual PS score gives a quantitative but weak approximation

PS's original deterministic-coefficient score \(T_u\) has \(E[XT_u]=ET_u^2=q\) for a positive spin-linear target. For \(Y=T_u+\epsilon\eta\), the one-dimensional linear trial has energy \(q^2/(q+\epsilon^2)\). Subtracting from the original posterior energy \(P\) and using PS's actual inequality gives

\[
\|M_B-E[X\mid T_u+\epsilon\eta]\|_2^2
\le P-q+\frac{q\epsilon^2}{q+\epsilon^2}
\le \frac{\alpha^2}{1+\alpha}\operatorname{Var}(X)+\epsilon^2.
\]

The zero-\(q\) convention is harmless. The noisy scalar is a function of the original reveal record and independent noise; no Gaussian nonlinear posterior was substituted. For signed targets PS requires its absolute coefficient envelope, so the displayed positive-target statement is not extended using only their signed variance.

At fixed \(\alpha>0\), the error term persists in the scale limit. At \(\alpha_n\to0\), PS also bounds the total posterior energy by \(\alpha_n\operatorname{Var}(X)\). For bounded Lipschitz targets BL gives the analogous variance budget around the unconditional mean. Thus this small-strength convergence cannot provide recovery of a nontrivial full boundary projection.

## 7. Bounded-test diagnostic and final judgement

For independent standard Gaussian \(X,U,V\), let \(A=X+U\), \(D=X+V\), and \(Z_n=a_nX\), \(a_n>0\to0\). With \(f=\sin\),

\[
E[f(A)\mid X]=e^{-1/2}\sin X,\qquad
\|E[f(A)\mid X]\|_2^2=\frac{e^{-1}(1-e^{-2})}{2}.
\]

Conditioning on the limit \(Z=0\) gives zero. The precise CP6 excess is the positive displayed constant. Taking the original and retained records identical makes their complete conditional-law discrepancy exactly zero but preserves this excess. This diagnoses a logical missing step; it neither falsifies BL/PS nor constructs an Ising counterexample.

All CP1–CP17 statements are therefore correct at their stated scope. The work supplies a one-sided quantitative target for a future actual boundary estimate and a rigorous finite noisy-record interface. It proves no vanishing of the complete-boundary residual, positive fourth amplitude, fixed pure-power normalization, determining full-field limit, signed GS12 condition, or conformal/OS conjunction. No mathematical executable or numerical simulation was used in this review.
