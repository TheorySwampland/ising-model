# Independent review: cycle-code support and Hodge transfer

Unit **Ising 3.3.7**, batch 002. Reviewer: root / Lacia. Date: 2026-10-08 UTC.

Reviewed [the complete manuscript](../work/code-structure.md), SHA256
eeb2acfe9573639d9401e200cd12d0781d46dd1796a5a30268c0ae7e7746bfbe.
The author supplied a separate exact-arithmetic checker and [its stored output](../check/code_structure.json). The arbitrary-graph conclusions below were checked by reconstructing the arguments; they are not inferred from the enumeration.

**Verdict:** the two classifications and the stated transfer obstructions are correct with their exact quantifiers. No mathematical correction was required. A failure of these polynomial classes supplies no contradiction to the original critical scaling-limit conjecture.

## 1. Source-coset support and direct stability obstruction

An admissible source set has an even number of vertices in every connected component. It has a nonempty edge coset. The difference of any two coset words is an even subgraph. On a simple graph every nonempty even subgraph contains a cycle and has at least three edges. This remains true with arbitrary strictly positive coefficients on the whole coset; the coefficients do not change its support.

On a cyclic graph, choose any coset word and any simple cycle. Toggling the cycle gives a second word. A one-step move toward the second support vector leaves the coset. Every possible correcting step changes at most two original edge coordinates, and so cannot return to it. This explicitly violates the jump-system axiom. In the homogenized support the extra coordinate records the missing edge degree. An exchange involving that coordinate changes one edge, and an exchange between edge coordinates changes two edges. Neither can give a distinct member of the coset. An exchange direction always exists between the two chosen homogeneous exponent vectors. Thus the required M-convex exchange also fails.

The separate stability proof is sound and useful: differentiate the occupied edges outside a chosen cycle and set the remaining outside variables to zero. The surviving nonzero polynomial consists of exactly two complementary cycle monomials
\[
a\,x^D+b\,x^{C\setminus D}.
\]
These are exactly the two solutions of the prescribed boundary equation on a single cycle. One of the two parts has size \(v\ge2\). Assign the other part arguments \(\varepsilon>0\), and the \(v\)-part argument \((\pi+u\varepsilon)/v\), where \(u\) is the other part's size. Choose \(\varepsilon\) small enough that both arguments lie in \((0,\pi)\), and choose the \(v\)-part modulus \((a/b)^{1/v}\). The two terms then have equal magnitude and opposite phase. This contradicts real stability, whose derivative and real-specialization closure preserve nonzero stable polynomials. The argument covers the empty-part case.

On a forest each admissible source coset has one word. Its polynomial and homogenization are positive monomials. They have the required stability and Lorentzian properties. Disconnected graphs cause no exception. The nonempty/admissible qualification and strict positivity of every coset coefficient are essential to the stated classification; arbitrary deleted support is not covered.

## 2. FK contraction, factorials and inertia

For the degree-\(m\) polynomial
\[
\mathcal Z_{q,G}(z,x)=
\sum_{F\subset E}q^{k(F)}z^{m-|F|}x^F,
\]
differentiating the variables of a forest \(S\) gives the same polynomial on \(G/S\), with degree reduced by \(|S|\). The identity follows termwise from \(k(F\cup S)=k_{G/S}(F)\); there is no missing power of \(q\).

Contracting all but two edges of a simple cycle gives two parallel nonloop edges in the contracted graph. Other edges may become loops or acquire parallel partners, which does not affect the three selected coefficients. Let that graph have \(M\ge2\) edges and \(h\) vertices. After applying \(\partial_z^{M-2}\), the Hessian principal block on \((z,x_1,x_2)\), divided by the positive factor \(q^{h-2}(M-2)!\), is
\[
\begin{pmatrix}
q^2M(M-1)&q(M-1)&q(M-1)\\
q(M-1)&0&q\\
q(M-1)&q&0
\end{pmatrix}.
\]
The first coefficient includes the factor \(M(M-1)\), and the mixed coefficients include \(M-1\); these factorials are required and were independently checked.

The antisymmetric direction has eigenvalue \(-q\). In an orthonormal basis for the other two directions the trace is positive and the determinant is
\[
q^2(M-1)\,[qM-2(M-1)].
\]
For every \(q\ge2\) this is strictly positive. Hence this block has two positive eigenvalues, incompatible with a Lorentzian quadratic derivative. The principal-block argument is enough; no claim about the remaining Hessian eigenvalues is required.

For a forest,
\[
\mathcal Z_{q,G}=q^{k(G)}\prod_{e\in E}(qz+x_e).
\]
For \(q>0\) this is a homogeneous stable polynomial with nonnegative coefficients and thus Lorentzian. Together these prove the asserted iff classification for \(q\ge2\). The proof does not establish that classification throughout \(1<q<2\); the manuscript correctly limits its additional statement there to a cycle.

## 3. Dictionary and geometry loss

The MacWilliams formula is an ordinary finite Fourier character projection onto the source coset. Reconstructing the indicator with the incidence matrix gives the stated source sign and normalization. The independent-edge parameter \(p=t/(1+t)\) is consistent with the edge-subset weight, and differs from other FK probability conventions.

The five-vertex path and star both have trivial cycle code and the same unmarked homogeneous forest FK polynomial, but the source labels retain their graph distance. Direct tree correlations reproduce the different variance and selected four-point cumulant polynomials. Thus these examples refute recovery from the unmarked enumerator without contradicting the exact marked source dictionary.

The four-body example is explicitly outside pair-interaction graph Ising. Its positive fourth cumulant is a scope warning about arbitrary binary columns, not an Ising counterexample.

## 4. Source audit

The reviewer inspected the primary statements needed for the transfer boundary:

- Brändén, [arXiv:math/0605678v4](https://arxiv.org/pdf/math/0605678v4), Proposition 3.1 (partial derivative closure) and Theorem 3.2 (jump-system support). The manuscript's explicit upper-half-plane zero independently establishes the real-stability obstruction.
- Brändén–Huh, [arXiv:1902.03719v8](https://arxiv.org/html/1902.03719v8), Definition 2.1 and the characterization surrounding Theorem 2.25 (derivative/Hessian and M-convex requirements), Theorem 2.30 (homogeneous complete/strong log-concavity), and Theorem 4.10. The latter has the explicit parameter restriction \(0<q\le1\), so it cannot be imported at the Ising value \(q=2\).
- The finite coding and Ising identities were reconstructed algebraically. Forney and Grimmett–Janson are correctly credited in the author's source list; this review does not claim an additional complete audit of those papers.
- The author's comparison with the pinned Ising 3.3.1 cycle-syndrome proof is an overlap check, not a theorem dependency or evidence of literature-wide novelty.

The stored check output has 400 spin/coset identities, 200 nonempty-coset MacWilliams identities, and 168 explicit M-convex failures on three cyclic cubic graphs. Its exact examples agree with the proof. The reviewer did not rerun a completed enumeration without a remaining arithmetic risk.

## 5. Accepted continuation boundary

This batch can stop direct stable/Lorentzian transfer for the actual source coset and for the homogeneous FK polynomial at \(q=2\), including arbitrary positive coset reweighting that retains support. It leaves open a different polynomial or an enlarged object with a proved transfer back to the original marked source ratios. No estimate controlling those ratios at growing lattice scales is supplied here. In particular this result settles none of the missing pure-power normalization, full-mesh convergence, uniform non-Gaussianity, OS, or Möbius requirements.
