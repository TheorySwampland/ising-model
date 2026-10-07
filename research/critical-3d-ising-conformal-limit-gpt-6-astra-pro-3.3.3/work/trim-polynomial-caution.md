# Two degree-filtration cautions for a sparse-trimming argument

2026-10-07, Ising 3.3.3, root investigator. Finite exact calibration; not a counterexample to the original critical cubic-lattice scaling limit. The [complete non-author review](review-trim-polynomial-caution.md) accepted TP1–TP8 without repair; the root read all 101 author and 224 review lines. The two observations below concern possible abstract steps after a posterior-preserving mask deletion.

## 1. A free ferromagnetic star and its exact density

Take six spins, a center σ₀ and five leaves σ₁,…,σ₅, with free zero-field law

\[
\mu_\beta(\sigma)=Z_\beta^{-1}
\exp\{\beta\sigma_0(\sigma_1+\cdots+\sigma_5)\},
\qquad \beta>0.
\tag{TP1}
\]

This is a pair-interaction ferromagnetic Ising graph of maximum degree five. It embeds as an induced six-vertex nearest-neighbor subgraph of Z³, with five of the six neighbors of its center retained. It is not a rectangular free-box exhaustion or the prescribed infinite critical state.

Let S=σ₁+⋯+σ₅, let ν be the uniform law on the five leaves, and put χ=σ₁⋯σ₅. Summing σ₀ and then the leaves gives

\[
Z_\beta=2(2\cosh\beta)^5,\qquad
\frac{d\mu_{\beta,\mathrm{leaves}}}{d\nu}
=r_\beta=\frac{\cosh(\beta S)}{\cosh^5\beta},
\quad
E_\beta[\sigma_0\mid\sigma_1,\ldots,\sigma_5]
=\tanh(\beta S).
\tag{TP2}
\]

The density r_β is positive, spin-flip even, and normalized.

## 2. Zero loss of full information need not mean zero loss of a fixed degree

Use target X=χ. Let B be all six vertices and let B'=B\{0} be the leaves. Both complete conditional expectations equal X exactly:

\[
E_\beta[X\mid\sigma_B]
=E_\beta[X\mid\sigma_{B'}]=X.
\tag{TP3}
\]

Let V be the space of all polynomials of total degree at most three in the leaves. On spins the multilinear monomials give this complete space, including all even terms. Define R=χ/r_β and D=E_βR²=E_νr_β^{-1}>0. For every monomial χ_A with |A|≤3,

\[
E_\beta[R\chi_A]=E_\nu[\chi\chi_A]=0.
\tag{TP4}
\]

Since R is odd and the odd leaf function space has dimension sixteen while its degree-one/three subspace has dimension fifteen, R spans the odd orthogonal complement. Also E_β[XR]=1. Thus the exact residual of X after projection on V is R/D.

The correlation of this residual with the added center is

\[
E_\beta[(X-P_VX)\sigma_0]
=\frac{q_5(\beta)}D,\qquad
q_5(\beta)=E_\nu[\chi\tanh(\beta S)].
\tag{TP5}
\]

Counting the number of negative leaves gives

\[
q_5(\beta)
=\frac{\tanh(5\beta)-5\tanh(3\beta)+10\tanh\beta}{16}
=\frac{8t^5(2+t^2)}
{(1+3t^2)(1+10t^2+5t^4)}>0,
\quad t=\tanh\beta\in(0,1).
\tag{TP6}
\]

The second equality follows by substituting the rational triple- and quintuple-angle formulas. Its numerator before division by sixteen is 256t⁵+128t⁷ over the displayed common denominator.

Set U=σ₀−P_Vσ₀. Then U has positive variance: its variance is at least E_β Var(σ₀|leaves)>0. Adding just the center feature to V therefore increases explained variance by

\[
\frac{q_5(\beta)^2}{D^2\,E_\beta U^2}>0.
\tag{TP7}
\]

The complete degree-at-most-three space on B contains V+span{σ₀}, so its gain over the complete degree-at-most-three space on B' is at least TP7. The full-posterior information gain in TP3 is zero. Hence there is no general bound placing the loss of the complete fixed-degree optimum below the loss of the full posterior under deleting observations.

The target here is an odd fifth-degree function of the retained observations. This refutes that abstract comparison even for a finite ferromagnetic pair Ising law; it does not refute a separate estimate tailored to a separated positive bulk magnetization.

## 3. Dobrushin contraction does not preserve raw polynomial degree

Let E_i be heat-bath conditional expectation over spin i given the others, and use the positive generator L=Σ_i(I−E_i). For this same actual finite graph,

\[
L\sigma_0=\sigma_0-\tanh(\beta S).
\tag{TP8}
\]

Its fifth-degree leaf Walsh coefficient is −q₅(β), which is nonzero by TP6. Thus L fails to preserve even the raw degree-one space.

For a neighboring pair, the total-variation influence is at most t: the half difference of the two conditional means is bounded by tanh β. Nonneighbors have zero conditional influence. All influence row and column sums are therefore at most 5t. Choosing 0<t<1/10 gives a row/column Dobrushin constant smaller than 1/2 while TP8 still creates degree five.

Consequently a heat-bath spectral cutoff, a bound on its Dirichlet form, or its ordinary Poincaré inequality cannot simply be renamed a cutoff in raw spin-polynomial degree. A separate estimate connecting those two subspaces is needed. TP8 does not disprove the possible existence of such an approximation estimate.

## 4. Relation to the current Ising research

The proposed sparse trimming theorem concerns the original mask, the actual critical Gibbs law, and a separated linear bulk target. Its claimed vanishing full-posterior loss is compatible with both finite facts above. Fixed smooth noisy-record polynomials can instead be transferred across trimming by bounding the deleted record directly, with actual mask moments. Neither TP7 nor TP8 supplies a new obstruction to a conformal limit, a positive original fourth amplitude, or an all-degree approximation theorem.


## Publication record

The original frozen author object has SHA256 81a58693d7cd912ef1b3973d86ccec56daeb64ede64595b0d660a26a15aebc62 and Git blob 13e99130dfaa54b4ca7c191c27f7e55735a1b04b. Only the opening status changed and this note was appended. The separate [TR result](sparse-pin-trimming.md) concerns an actual separated linear source under its stated two-point hypothesis; TP does not give a counterexample within that target class or to the original critical scaling-limit problem.
