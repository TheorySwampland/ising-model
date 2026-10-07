# Independent review of the two trimming degree cautions

2026-10-07. Reviewer: audit-current-mixing, Ising 3.3.3.

**Verdict: TP1–TP8 accepted as stated.** The complete 101-line author
note was read and every finite identity was independently calculated.
No repair is required. No numerical checker is needed or used. The
author file and all unit files remain unchanged.

The acceptance target is `trim-polynomial-caution.md`, 5,223 bytes,
SHA-256 `81a58693d7cd912ef1b3973d86ccec56daeb64ede64595b0d660a26a15aebc62`,
Git blob `13e99130dfaa54b4ca7c191c27f7e55735a1b04b`.

The proof is a self-contained finite spin calculation. The contextual
sparse pin-trimming note has separately passed my complete review at
its frozen SHA-256
`17bcb925de009fdec8d42203f2e5a1196990dc201784110a198efd6dc82cbe5b`.
That result is not an input needed to verify this counterexample.

## 1. The exact star law

Five distinct nearest neighbors of a vertex of Z3 are pairwise at L1
distance two. Hence the center and these five leaves induce exactly
the displayed star, without additional leaf edges. Its degree is five.
The model is a finite pair ferromagnet for every beta>0, with positive
mass at every configuration. It is not the infinite critical free law
or a rectangular free-box exhaustion.

Summing the leaves at either fixed value of the center gives
(2 cosh beta)^5. Summing the two center values therefore yields

\[
Z_\beta=2(2\cosh\beta)^5.
\tag{RC1}
\]

For a fixed leaf configuration of sum S, the unnormalized marginal
weight is 2 cosh(beta S). Dividing by RC1 and then by the uniform leaf
mass 2^-5 gives the exact density

\[
r_\beta=\frac{\cosh(\beta S)}{\cosh^5\beta}>0.
\tag{RC2}
\]

It is normalized because it was obtained by summing the original
probability law. It is even under simultaneous spin flip. Direct
normalization of the two center values gives the conditional mean
m_0=tanh(beta S). This verifies all of TP1–TP2.

## 2. The complete degree-three projection on the retained leaves

The target chi is the product of all five leaves, so it is already
measurable from the retained set. Both complete posterior means in TP3
are chi and their squared difference is exactly zero.

Let V consist of all leaf polynomials of degree at most three. Reduction
using sigma_i^2=1 gives the distinct multilinear monomial basis, so V is
the full intended polynomial space. The even density makes its even
and odd subspaces orthogonal. The odd leaf function space has dimension
16. The odd part of V has dimension C(5,1)+C(5,3)=5+10=15. Linear
independence is unaffected by changing from uniform measure to the
strictly positive density r_beta.

Put R=chi/r_beta. It is odd. For any monomial chi_A of degree at most
three,

\[
E_\beta[R\chi_A]=E_\nu[\chi\chi_A]=0,
\tag{RC3}
\]

because the symmetric difference of A and the five-element set is
nonempty. Therefore R is a nonzero member of the one-dimensional odd
orthogonal complement. There are also even directions in the full
complement of V, but the odd target has zero component in them; the
author's argument does not assert otherwise.

Furthermore

\[
D=E_\beta R^2=E_\nu[r_\beta^{-1}]>0,
\qquad E_\beta[\chi R]=1.
\tag{RC4}
\]

It follows that the exact projection residual is chi-P_V chi=R/D.
There are no hidden asymptotic or singular-density assumptions in this
finite-dimensional identity.

Conditioning the center on the leaves and canceling the density in
E_beta[R sigma_0] gives

\[
E_\beta[(\chi-P_V\chi)\sigma_0]
=\frac1D E_\nu[\chi\tanh(\beta S)]
=\frac{q_5(\beta)}D.
\tag{RC5}
\]

This verifies TP4–TP5, including their probability measures and factors.

## 3. The fifth Walsh coefficient and its sign

If k leaves are negative, then chi=(-1)^k, S=5-2k, and that event has
uniform multiplicity C(5,k). Pairing k with 5-k gives

\[
q_5=\frac{\tanh(5\beta)-5\tanh(3\beta)+10\tanh\beta}{16}.
\tag{RC6}
\]

Let t=tanh beta. The triple and quintuple formulas have numerators
3t+t^3 and 5t+10t^3+t^5 and denominators 1+3t^2 and
1+10t^2+5t^4. Multiplying the bracket in RC6 by the product of these
denominators gives the following three polynomial contributions:

\[
\begin{aligned}
 &(5t+10t^3+t^5)(1+3t^2)
       =5t+25t^3+31t^5+3t^7,\\
 &-5(3t+t^3)(1+10t^2+5t^4)
       =-15t-155t^3-125t^5-25t^7,\\
 &10t(1+3t^2)(1+10t^2+5t^4)
       =10t+130t^3+350t^5+150t^7.
\end{aligned}
\tag{RC7}
\]

Their sum is 256t^5+128t^7. After division by 16 this gives exactly

\[
q_5=\frac{8t^5(2+t^2)}{(1+3t^2)(1+10t^2+5t^4)}>0
\quad(0<t<1).
\tag{RC8}
\]

The rational expression and strict sign in TP6 are therefore correct
for every finite positive coupling, not only perturbatively near zero.

## 4. A strict polynomial gain despite zero complete information gain

Let U=sigma_0-P_V sigma_0. Since the projected function is leaf measurable,

\[
E_\beta U^2\ge
E_\beta\operatorname{Var}(U\mid\text{leaves})
=E_\beta\operatorname{Var}(\sigma_0\mid\text{leaves})>0.
\tag{RC9}
\]

The final inequality follows from finite beta and full support. U is
orthogonal to V. The span obtained by adding the center equals the
orthogonal sum V plus span{U}. By RC5 its exact additional explained
variance for chi is

\[
\frac{|\langle\chi-P_V\chi,U\rangle|^2}{\|U\|_2^2}
=\frac{q_5^2}{D^2 E_\beta U^2}>0.
\tag{RC10}
\]

The complete degree-at-most-three space on all six spins contains this
span. Its optimum therefore improves by at least RC10 over the retained
leaf optimum, even though the full posterior loss is zero. This proves
TP7 and rules out the proposed general domination by posterior loss.

The target is explicitly fifth degree and is fully retained. Thus this
example concerns an abstract comparison between nested information and
nested polynomial classes. It does not refute a separate target-specific
inequality for a separated positive linear bulk magnetization in the
actual critical model. The author correctly keeps this restriction.

## 5. The heat-bath degree calculation at small Dobrushin constant

For the author's positive generator L=sum_i(I-E_i), updating a leaf does
not change sigma_0 as a function of the other spins. Only the center
update contributes. Hence

\[
L\sigma_0=\sigma_0-\tanh(\beta S).
\tag{RC11}
\]

The raw fifth-degree leaf Walsh coefficient is -q_5, which is nonzero.
Full support implies that raw multilinear polynomial identity and
almost-sure identity coincide. Therefore the output cannot equal a
raw degree-one polynomial in all six spins. This establishes TP8 with
the stated generator sign.

For an adjacent pair the half jump is bounded by tanh beta. Indeed,
for any remaining field A,

\[
\frac{\tanh(A+\beta)-\tanh(A-\beta)}2
\le\tanh\beta.
\tag{RC12}
\]

The denominator representation using cosh(2A)+cosh(2beta) proves its
maximum occurs at A=0. Here the center-to-leaf coefficient attains that
maximum when the other four leaves sum to zero; a leaf's coefficient
relative to the center is exactly t. Nonneighbors have zero influence
under conditioning on all other spins. The influence matrix is thus t
times the star adjacency matrix. Every row and column sum is at most
5t. With 0<t<1/10 the bound is strictly below one-half, while RC11 still
has its nonzero degree-five term.

This establishes non-invariance at arbitrarily small conditional
influence. It does not show that no quantitative polynomial-approximation
estimate can exist. A spectral cutoff, Dirichlet bound or Poincare
inequality needs an additional argument to imply such a degree cutoff;
one cannot identify the subspaces directly. This is exactly the scope
asserted in the author note.

## 6. Completion and remaining original-model scope

Both finite facts are accepted. They are consistent with the separate
trimming theorem's positive linear target, mask-only deletion and
vanishing full posterior error. They neither obstruct a conformal
scaling limit nor supply a positive original fourth amplitude, actual
critical non-Gaussianity or a complete polynomial approximation theorem.
All calculations above are exact at finite beta>0. The reviewer read
back this complete record and retained the frozen author identity.


## Publication adoption record

The root read the complete 101-line author note and all 224 lines of this independent review. All preceding review bytes are preserved. The [published note](trim-polynomial-caution.md) changes only the opening review status and appends its publication record. No numerical computation was substituted for the exact finite proof.
