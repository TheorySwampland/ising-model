# A paired direct-insertion obstruction in an ordinary Ising fold

Scratch theorem, Ising 3.3.1. Research date: 2026-10-08. No repository or peer file is changed.

**Result.** In a genuine finite uniform free-boundary nearest-neighbor Ising model embedded as an induced line in the cubic lattice, the full ordinary-fold allocation covariance for four distinct, arbitrarily separated sources can be strictly positive while its complete direct single-site insertion energy is zero for every deterministic reveal order. The smaller retained two-neighbor FK connector energy is consequently zero as well. The phenomenon is an allocation-dependence obstruction, not a source-collision or omitted-star-term artifact.

This is a counterexample to a graph-uniform **paired** reverse comparison. It is not a counterexample for the full three-dimensional critical free state, fixed smooth bulk profiles, or the same-source sum over all four source labels and pairings.

## 1. Exact ordinary model and allocation law

Fix beta>0 and an integer L. Take the finite induced cubic subgraph

\[
\{-L,-L+1,\ldots,L+1\}\times\{0\}\times\{0\},
\]

with every nearest-neighbor edge having coupling beta, zero field and free boundary. Reflect about x_1=1/2. Index the left half by j=0,...,L, with physical vertices -j and reflected vertices 1+j. Let sigma_j and tau_j be their respective spins. The folded Gibbs exponent is

\[
\beta\sum_{j=1}^L
(\sigma_{j-1}\sigma_j+\tau_{j-1}\tau_j)
+\beta\sigma_0\tau_0.
\tag{DI1}
\]

Thus the only nonzero rung is h_0=beta>0. All other rungs vanish. This is the ordinary spatial fold of one ferromagnet, not an independently chosen FKG measure or a signed twist.

Put alpha_j=sigma_j tau_j, t=tanh beta, rho=t^2, and m_j=t rho^j. The original physical bond products on a zero-field free Ising tree are independent, each with mean t. Hence alpha_0 is the central bond product with mean t, and alpha_j/alpha_{j-1} is the product of the two independent reflected side-bond products at level j, with mean rho. These variables are mutually independent. Equivalently the allocation chain has

\[
\mathbb P(\alpha_0=\varepsilon)=\frac{1+t\varepsilon}{2},
\quad
\mathbb P(\alpha_j=\varepsilon'\mid\alpha_{j-1}=\varepsilon)
=\frac{1+\rho\varepsilon\varepsilon'}2,
\quad
\mathbb E\alpha_j=m_j.
\tag{DI2}
\]

This also follows directly from the ordinary allocation weight
Z_{H[A],2 beta} Z_{H[A^c],2 beta} exp(2 beta 1_{0 in A}):
on a path it is proportional to
exp(K sum alpha_{j-1}alpha_j+beta alpha_0),
where K=(1/2)log cosh(2 beta) and tanh K=rho.

Set

\[
p=\frac{1+\rho}{2},\qquad c_\beta=\tanh(2\beta)=\frac{t}{p}.
\tag{DI3}
\]

Given the allocation, a color correlation between path vertices is c_beta to their distance if the entire intervening interval has that color, and zero otherwise. No exterior part of the color graph changes this tree correlation.

## 2. Four distinct sources and their exact covariance

Choose 0<=a<b<c<d<=L. Take delta source profiles at these four original left-half sites. Their two conditional color second moments are

\[
F_{ab}(\alpha)=c_\beta^{\,b-a}
 \mathbf1_{\{\alpha_j=+1\ \text{for every }j\in[a,b]\}},
\]

\[
G_{cd}(\alpha)=c_\beta^{\,d-c}
 \mathbf1_{\{\alpha_j=-1\ \text{for every }j\in[c,d]\}}.
\tag{DI4}
\]

F is increasing and G decreasing. Write ell_1=b-a, ell_2=d-c and g=c-b. From DI2,

\[
\begin{aligned}
\mathbb E F_{ab}
 &=t^{\ell_1}(1+m_a)/2,\\
\mathbb E G_{cd}
 &=t^{\ell_2}(1-m_c)/2,\\
\mathbb E(F_{ab}G_{cd})
 &=t^{\ell_1+\ell_2}
   (1+m_a)(1-\rho^g)/4.
\end{aligned}
\tag{DI5}
\]

For the joint event, first retain a plus run of ell_1 edges, then use the g-step transition from alpha_b=+1 to alpha_c=-1, and finally retain a minus run of ell_2 edges. Multiplication by c_beta^(ell_1+ell_2) changes the two run factors p^(ell_1+ell_2) to t^(ell_1+ell_2). This proves all factors in DI5.

Since m_c=m_b rho^g, subtraction gives

\[
\boxed{
-\operatorname{Cov}(F_{ab},G_{cd})
=\frac14\,t^{\ell_1+\ell_2+2g}
       (1+m_a)(1-m_b)>0.
}
\tag{DI6}
\]

The result is a full allocation covariance in the actual ordinary model. Conditional color independence also identifies it with the connected quantity
-kappa(s_a,s_b,d_c,d_d) in the folded notation. It is not a product of unnormalized partition sums.

The four marks can all be far apart: for a=r,b=2r,c=3r,d=4r and L>=4r,

\[
-\operatorname{Cov}(F_{r,2r},G_{3r,4r})
=\frac14 t^{4r}(1+t^{2r+1})(1-t^{4r+1})>0.
\tag{DI7}
\]

Thus the obstruction survives removal of every fixed microscopic source-separation cutoff. It asserts strict positivity, not a nonvanishing amplitude as r grows.

## 3. Every deterministic direct-insertion energy vanishes

For an allocation function H define its complete pointwise single-site addition derivative by

\[
\partial_iH(A)=H(A\cup\{i\})-H(A\setminus\{i\}).
\]

These are full induced-color function increments, before discarding source contacts, higher star terms, or FK covariance terms. By DI4,

\[
\partial_iF_{ab}\equiv0\quad\text{if }i\notin[a,b],
\qquad
\partial_i(-G_{cd})\equiv0\quad\text{if }i\notin[c,d].
\tag{DI8}
\]

The two intervals are disjoint. Thus at every pivot at least one complete derivative is identically zero.

For any deterministic permutation eta of the half-graph vertices, let F^-_{i,eta} be its reveal past and p_{i,eta}=P(i in A | F^-_{i,eta}). Define either the unweighted or the Doob-weighted direct-insertion energy:

\[
\begin{aligned}
J_\eta&=\sum_i\mathbb E\left[
 \mathbb E(\partial_iF_{ab}\mid\mathcal F^-_{i,\eta})
 \mathbb E(\partial_i(-G_{cd})\mid\mathcal F^-_{i,\eta})\right],\\
\widetilde J_\eta&=\sum_i\mathbb E\left[p_{i,\eta}(1-p_{i,\eta})
 \mathbb E(\partial_iF_{ab}\mid\mathcal F^-_{i,\eta})
 \mathbb E(\partial_i(-G_{cd})\mid\mathcal F^-_{i,\eta})\right].
\end{aligned}
\tag{DI9}
\]

DI8 yields

\[
J_\eta=\widetilde J_\eta=0
\quad\text{for every deterministic eta}.
\tag{DI10}
\]

The same applies to the retained connector energy I_{ab|cd,eta} from the ordinary-fold theorem. Directly, on a path a nonzero connector C_i(B;x,y) requires the pivot to lie strictly between the two sources; otherwise the two neighbor connectors cannot both connect to those sources in H minus i. For source pairs ab and cd, the allowed pivot intervals are disjoint. The source/neighbor distinctness restrictions can only reduce them. Consequently

\[
I_{ab|cd,\eta}=0
\quad\text{for every deterministic eta},
\qquad
\max_\eta I_{ab|cd,\eta}=0.
\tag{DI11}
\]

The conclusion preserves the common reveal past. It is not obtained by replacing conditional expectations with unconditional means.

## 4. Where the missing covariance resides

For a conditional reveal probability p, let E_1 and E_0 denote expectations of the remaining bits after fixing the current bit. If H_1,H_0 are the corresponding fixed-bit functions, the exact identity is

\[
\delta_iH
=\mathbb E(\partial_iH\mid\text{past})
+p(E_1H_0-E_0H_0)+(1-p)(E_1H_1-E_0H_1).
\tag{DI12}
\]

For increasing H, the last two terms are nonnegative by conditional allocation FKG. They record the change in the distribution of the remaining bits after revealing the pivot. Doob covariance uses the products of these full reveal increments, not just the first terms in DI12.

In this example the product of the first terms vanishes at every pivot, yet the full covariance is DI6. Thus the indirect distributional contribution cannot be removed or bounded by a constant times the direct-insertion energy in a graph-uniform paired theorem. Maximizing deterministic reveal orders does not alter this conclusion.

## Scope

All identities hold for every beta>0, so beta may in particular equal the critical coupling of the full cubic model. The graph is nonetheless a finite induced line, not a three-dimensional box or the infinite critical lattice. The sources here are distinct point sources, not the prescribed fixed smooth three-dimensional profiles.

This disproves a paired graph-class reverse comparison even with arbitrarily separated source marks and even when the full direct insertion is retained. It does not disprove a reverse comparison after summing the same positive profile over all four source coordinates. Other pairings, such as ac|bd, have overlapping path intervals and may supply a compensating direct energy. No failure of that all-pair sum is asserted.

The independent-copy growing-block theorem in the defect unit controls a different, full conditional-covariance certificate. It neither contradicts DI6–DI11 nor provides the absent comparison to the retained I. Any proposed recovery of the same-source ordinary-fold covariance still needs a model-specific estimate controlling the discarded conditional transport and insertion terms, or a proved compensation across source pairings.

No numerical tests were used. The calculation is exact finite tree algebra.
