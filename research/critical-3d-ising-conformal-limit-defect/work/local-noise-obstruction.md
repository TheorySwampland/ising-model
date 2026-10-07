# Finite local noise obstructs a displacement random field

Research date: 2026-10-08. The native vector's [Gaussian contact limit](line-average-limit.md) already obstructs its elementary displacement normalization. This note proves a stronger obstruction directly from the lattice Gibbs specification. It covers every nonconstant fixed observable depending on finitely many transverse spins in a single longitudinal slice, including nonlinear functions and transverse operator mixing. No susceptibility, Gaussian limit, positive association, or infinite-slice Markov property is assumed.

The result concerns convergence as an ordinary random distribution. It does not exclude a contact-renormalized Schwinger functional, operators depending on several longitudinal slices whose weighted sum can telescope, mesh-dependent coefficients or support, or the original three-dimensional bulk spin field.

## Concentration theorem

Let \(\mu\) be any nearest-neighbor zero-field Ising Gibbs state on \(\mathbb Z^3\) with deterministic couplings satisfying \(|\kappa_e|\le K<\infty\). In particular, \(\mu\) may be the actual critical straight-twist state, with \(K=\beta_c\).

Fix a nonempty finite transverse set \(A\subset\mathbb Z^2\) and a nonconstant real function

\[
F:\{-1,1\}^{A}\longrightarrow\mathbb R.
\]

Use the same function and support at every longitudinal location,

\[
F_k(\sigma)=F\bigl((\sigma_{(x,y,k)})_{(x,y)\in A}\bigr).
\]

The state need not be translation invariant. Since \(F\) has finite domain, it is bounded. For a nonzero real Schwartz function \(h\), a real exponent \(\Delta\), and \(a>0\), define

\[
T_a(h)=a^{1-\Delta}\sum_{k\in\mathbb Z}h(ak)F_k.
\tag{1}
\]

The sum is absolutely convergent at each fixed \(a\). There are constants \(C<\infty\) and \(a_0>0\), depending on \(K,A,F,h\) but not on the Gibbs state, the centering, or \(M\), such that for every \(M\ge0\),

\[
\boxed{
\sup_{c\in\mathbb R}\mu\bigl(|T_a(h)-c|\le M\bigr)
\le C\bigl(\sqrt a+M a^{\Delta-1/2}\bigr),
\qquad 0<a<a_0.
}
\tag{2}
\]

The bound is allowed to exceed one; it is useful when its right side is small. In particular, if \(\Delta>1/2\), then for every deterministic sequence \(c_a\) and every fixed finite \(M\),

\[
\mu\bigl(|T_a(h)-c_a|\le M\bigr)\longrightarrow0.
\tag{3}
\]

Thus no deterministic additive centering makes these smears tight. At displacement dimension \(\Delta=2\), (2) becomes \(C(\sqrt a+Ma^{3/2})\).

## Independent local variables after conditioning

Choose two configurations \(\xi^0,\xi^1\in\{-1,1\}^A\) such that

\[
F(\xi^1)-F(\xi^0)=d_F>0.
\tag{4}
\]

Let \(b_A\) be the number of nearest-neighbor edges with at least one endpoint in \(A\times\{0\}\). The Gibbs conditional probability of any one spin assignment in a translate of this region, given its exterior, is bounded below by

\[
\varepsilon=2^{-|A|}e^{-2Kb_A}>0.
\tag{5}
\]

Indeed the local exponent contains at most \(b_A\) terms of absolute value at most \(K\); its value for any assignment lies between \(-Kb_A\) and \(Kb_A\). Comparing one numerator with the sum of \(2^{|A|}\) possible numerators proves (5). In particular \(\varepsilon\le1/2\), and both values in (4) have conditional probability at least \(\varepsilon\).

Since \(h\ne0\), choose a bounded interval \(I\) of positive length on which \(h\) has one sign and \(|h|\ge h_0>0\). Let

\[
J_a=\{k\in2\mathbb Z:ak\in I\},
\qquad N_a=|J_a|.
\]

For all sufficiently small \(a\), constants \(c_I,C_I>0\) give

\[
c_Ia^{-1}\le N_a\le C_Ia^{-1}.
\tag{6}
\]

Condition on every spin outside the finite union

\[
U_a=\bigcup_{k\in J_a}(A\times\{k\}).
\]

The regions in this union have longitudinal separation at least two, so no interaction edge connects two different regions. The finite-volume Gibbs specification consequently factorizes exactly over them. Conditional on \(\sigma_{U_a^c}\), the variables \((F_k)_{k\in J_a}\) are independent, and each has the two conditional masses guaranteed by (5). Every term of (1) with \(k\notin J_a\) is fixed by that same conditioning, because it uses a different slice. This last fact is why the single-slice hypothesis matters.

No conditional independence between infinite half-spaces is asserted. Only the DLR law of the finite set \(U_a\) is used.

## Fair-coin extraction

Any probability law \(\nu_k\) with masses at least \(\varepsilon\) at the two values in (4) admits the decomposition

\[
\nu_k=2\varepsilon\frac{\delta_{F(\xi^0)}+\delta_{F(\xi^1)}}2
+(1-2\varepsilon)\widetilde\nu_k.
\tag{7}
\]

If \(2\varepsilon=1\), the second term is absent. Conditional on the exterior, realize (7) independently at each selected slice, using a selector of probability \(2\varepsilon\), then a fair coin in the selected component, and an independent draw from \(\widetilde\nu_k\) otherwise. Condition further on the selectors and all remainder draws. The only remaining randomness in (1) consists of \(n\) independent fair coins, with

\[
n\sim\operatorname{Binomial}(N_a,2\varepsilon)
\tag{8}
\]

before this further conditioning. Since \(h\) has one sign on \(I\), exchanging the labels of all these fair coins if needed makes their increments positive. Each increment is at least

\[
d_a=d_Fh_0a^{1-\Delta}>0.
\tag{9}
\]

The non-coin part of the sum is an arbitrary conditional shift. Every concentration estimate below is uniform in that shift and in the values of the increments above their lower bound.

## Elementary concentration estimate

For \(n\) fair coins with positive increments at least \(d_a\), the sets of selected coin indices whose sums lie in an interval of length less than \(d_a\) form an antichain: adding even one index increases the sum by at least \(d_a\).

The antichain bound needed here has a direct counting proof. If \(\mathcal C\) is an antichain of subsets of \(\{1,\ldots,n\}\), a uniformly random permutation has at most one of its initial segments in \(\mathcal C\). A fixed subset of size \(r\) is an initial segment with probability \(\binom nr^{-1}\). Hence

\[
\sum_{B\in\mathcal C}\binom n{|B|}^{-1}\le1,
\qquad
|\mathcal C|\le\binom n{\lfloor n/2\rfloor}.
\]

Dividing by \(2^n\) gives an interval probability at most \(C_0/\sqrt{n+1}\), using the elementary central-binomial bound; it also covers \(n=0\) after enlarging \(C_0\). Covering an interval of length \(2M\) by at most \(2+4M/d_a\) intervals of length at most \(d_a/2\) yields

\[
\sup_c\mathbb P\bigl(|\text{coin sum}-c|\le M\mid n\bigr)
\le\frac{C_1(1+M/d_a)}{\sqrt{n+1}}.
\tag{10}
\]

This is the only small-ball estimate required, and the antichain proof allows arbitrary unequal positive weights.

The binomial variable in (8) satisfies

\[
\mathbb E\frac1{\sqrt{n+1}}
\le\frac{C_\varepsilon}{\sqrt{N_a+1}}.
\tag{11}
\]

For example, on \(n\ge\varepsilon N_a\) the desired bound is immediate. On the complement, Chebyshev's inequality and \(\operatorname{Var}n\le2\varepsilon N_a\) give probability at most \(2/(\varepsilon N_a)\); absorb this into the same bound, also covering bounded \(N_a\). For \(2\varepsilon=1\), \(n=N_a\) deterministically.

Average (10) over the selectors, the remainder variables, and finally the original exterior spins. Its uniformity in the conditional shift gives

\[
\sup_c\mu(|T_a(h)-c|\le M)
\le\frac{C_2(1+M/d_a)}{\sqrt{N_a+1}}.
\tag{12}
\]

Equations (6) and (9) prove (2), and \(\Delta>1/2\) proves (3). \(\square\)

## Consequence for operator matching

Take a nonzero compactly supported smooth test \(h\). Evaluation against \(h\) is continuous on both \(\mathcal D'\) and \(\mathcal S'\), so (3) rules out tightness of the corresponding random distributions under every deterministic distribution-valued centering. A fixed vector-valued observable is covered by choosing any nonconstant scalar projection of it. If every scalar projection is constant, the observable has no random part to normalize.

In particular, no nonconstant fixed function of finitely many plaquette or nearby transverse spins in one slice can have an ordinary displacement random-field limit under multiplication by \(a^{-2}\) and line integration. Replacing the native vector by another fixed single-slice vector, taking nonlinear combinations, or widening its transverse support to another fixed finite set leaves this obstruction intact. Global spin parity and the transverse symmetry representation do not affect the proof.

The [longitudinal-filter theorem](longitudinal-filter-obstruction.md) treats a different possibility, in which several slices enter and telescoping can cancel the local noise. For fixed finite linear filters of the native vector it proves that such cancellation either leaves a non-tight field or makes the displacement-normalized field vanish. The subsequent [finite-word classification](local-coboundary-obstruction.md) supplies the additional argument for arbitrary fixed multiple-slice observables: word replacements give noise unless an exact difference cancels it, and two differences have vanishing smears at displacement normalization. The single-slice conditional-factorization proof above does not by itself include that extension.

The original bulk field is smeared over three dimensions rather than one. The independent local-noise scale there is \(\Delta=3/2\), whereas the target has \(\Delta_\sigma\in(1/2,1)\). This theorem therefore supplies no negation of the stated bulk problem. Its role is to constrain how a defect displacement object could be extracted from lattice observables: a possible construction must specify what replaces an ordinary fixed local random-field limit.

## Review

The proof is self-contained apart from the finite Gibbs specification. Independent [proof review](../msg/local-noise-review.md) and [adversarial review](../msg/local-noise-skeptic.md) passed the finite conditioning, fair-coin extraction, unequal-weight antichain bound, normalization, and scope. The latter also records a multiple-slice telescoping example demonstrating why that exclusion is essential. No numerical verification or unproved scaling input was used.
