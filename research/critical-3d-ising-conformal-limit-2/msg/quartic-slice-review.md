# Quartic slice obstruction review

Date: 2026-10-06. This is a fresh independent review of [the quartic slice obstruction](quartic-slice-obstruction.md), equations (1)–(26), including the formal degree-two moment calculation and the separate actual Ising path example.

**Verdict: pass.** The abstract family satisfies all the stated algebraic constraints while its coercivity ratio tends to zero. The path example separately disproves a uniform whitened Hilbert–Schmidt estimate when finite positive couplings may grow with the graph size. The abstract tensor is not identified with an Ising fourth-cumulant tensor, and neither example disproves the desired inverse-bubble inequality for the critical cubic model.

## Correlation matrix and repeated label

For \(m\ge2\), \(n=m^2\) and \(g=1/m\), both eigenvalues of the equicorrelation matrix \(G\) in (5) are positive. Its realization as an actual Ising two-point matrix is valid: in the zero-field complete graph with a common coupling, permutation symmetry gives one off-diagonal value, this value varies continuously from zero at coupling zero to one in the infinite-coupling limit, and \(g\in(0,1)\). A finite coupling realizing \(g\) therefore exists. This argument realizes \(G\), not the tensor \(T\) chosen afterward.

The five multiplicity classes in (6) exhaust all ordered quadruples up to permutation. The repeated-index identity \(T_{abii}=G_{ai}G_{bi}\) holds in every case:

* If \(a=b=i\), both sides equal one.
* If exactly one of \(a,b\) equals \(i\), both sides equal \(g\).
* If \(a=b\ne i\), both sides equal \(g^2\).
* If \(a,b,i\) are all distinct, both sides equal \(g^2\).

The expressions in (7) and (8) agree algebraically. Their denominators are positive for \(m\ge2\), and \(2m^2-m-5\ge1\). Hence \(0<t<g^2\), including the endpoint \(m=2\).

## Slice positivity

When the first two indices coincide, the repeated-index identity and tensor symmetry give precisely the rank-one matrix in (9).

For \(a\ne b\), the four types of entries in the block matrix (10) follow directly from the multiplicity rule. In particular, the two-by-two block has diagonal \(g\), off-diagonal \(g^2\), and is strictly positive definite. Since its constant-vector eigenvalue is \(g+g^2\),

\[
 D^{\mathsf T}B^{-1}D
 =\frac{2g^3}{1+g}\,\mathbf1_k\mathbf1_k^{\mathsf T}.
\]

The Schur complement therefore has eigenvalue \(g^2-t>0\) on the orthogonal complement of \(\mathbf1_k\), and eigenvalue

\[
 g^2+(n-3)t-\frac{2(n-2)g^3}{1+g}=0
\]

on that vector. This proves positive semidefiniteness of every fixed-pair slice. Nonnegative source contractions are positive combinations of these matrices and preserve that order.

## Exact count and coercivity ratio

For the constant source \(w=\mathbf1_n\), \(F_i=r=1+(n-1)g\), and \(f=r^2\mathbf1_n\). The constant-vector eigenvalue of \(C=G\circ G\) is \(1+(n-1)g^2\), giving (14) exactly.

The ordered quadruple counts in (15) are as follows:

| Multiplicity | Ordered count | Tensor value |
| --- | ---: | ---: |
| \(4\) | \(n\) | \(1\) |
| \(3+1\) | \(4n(n-1)\) | \(g\) |
| \(2+2\) | \(3n(n-1)\) | \(g^2\) |
| \(2+1+1\) | \(6n(n-1)(n-2)\) | \(g^2\) |
| \(1+1+1+1\) | \(n(n-1)(n-2)(n-3)\) | \(t\) |

For the \(2+1+1\) row, choosing the repeated label and the unordered pair of other labels gives \(n\binom{n-1}{2}\) choices, each with twelve permutations. This verifies the factor six and prevents confusion with an unordered quadruple count.

Substituting \(n=m^2\), \(g=1/m\), and (7) into this sum gives

\[
 \kappa=(2m-1)(m^2+m-1)^2,
 \qquad
 \frac{\kappa}{f^{\mathsf T}C^{-1}f}
 =\frac{(2m^2-1)(2m-1)}{(m^2+m-1)^2}
 \sim\frac4m.
\]

The rational example \(m=6\) also checks: \(t=61/8316\), \(\kappa=11\cdot41^2=18491\), and the inverse-bubble form is \(41^4/71=2825761/71\). Their ratio is \(781/1681<1/2\). Thus no positive dimension-independent coercivity constant follows from the stated constraints.

## Formal degree-two moment positivity

The formal moments (18) respect every reduction by \(\sigma_i^2=1\). The all-equal, three-equal, two-pair, and one-repeated-pair patterns reduce respectively to \(1\), \(g\), \(1\), and \(g\). On four distinct indices the fourth moment is \(3g^2-2t\).

After reducing squares, a polynomial of degree at most two uses the basis \(1,\sigma_i,\sigma_i\sigma_j\) with \(i<j\). Spin-flip symmetry separates its odd block \(G\). Centering the quadratic monomials, whose means are \(g\), gives exactly the covariance entries \(a,b,c\) in (19).

The incidence calculation in the note establishes the full spectrum. If \(R\) is the vertex-by-edge incidence matrix of the complete graph, then

\[
 R^{\mathsf T}R=2I+A,
 \qquad
 RR^{\mathsf T}=(n-2)I+\mathbf1_n\mathbf1_n^{\mathsf T}.
\]

The latter matrix has rank \(n\), since \(n\ge4\). Therefore \(A\) has eigenvalue \(2(n-2)\) on constants, \(n-4\) on the remaining incidence space of dimension \(n-1\), and \(-2\) on its orthogonal complement of dimension \(n(n-3)/2\). These multiplicities sum to the number \(n(n-1)/2\) of unordered pairs.

Substituting these eigenvalues into \(P=(a-c)I+(b-c)A+cJ\) gives the three expressions on the left of (21), with the constant-subspace coefficient of \(c\) equal to \((n-2)(n-3)/2\). Their stated rational simplifications are correct. Every denominator is positive. The first numerator is positive because \(m^4-2m^2-1\ge7\) for \(m\ge2\); positivity of the other two is immediate.

Thus \(P\succ0\) and \(G\succ0\). Completing the square in the constant and centered-even blocks proves \(L(p^2)\ge0\) for every polynomial of degree at most two. This is a formal truncated moment statement. It supplies neither a probability-law extension nor a pair-ferromagnetic Ising realization of \(T\).

## Actual path example

The coupling \(K_n=\operatorname{arctanh}(2^{-1/(n-1)})\) is finite and positive for every \(n\ge2\), and diverges as \(n\to\infty\). Independent edge variables on a free zero-field path give \(G_{ij}=t_n^{|i-j|}\) and endpoint correlation \(s=1/2\).

For \(i\le j\), cancellation of the intervening edge variables proves

\[
 \langle\sigma_1\sigma_n\sigma_i\sigma_j\rangle
 =G_{1i}G_{jn},
 \qquad
 G_{1j}G_{in}=sG_{ij}.
\]

This remains valid when \(i=j\) or either query index is an endpoint. In the fourth-cumulant formula, the first product cancels the raw fourth moment, leaving \(T_{1nij}=sG_{ij}\). The repeated-source contributions are the two covariance-column outer products, establishing (24).

The finite path covariance is positive definite, so whitening is legitimate. The vectors \(v=G^{1/2}e_1\) and \(z=G^{1/2}e_n\) have unit norm and inner product \(s\). The rank-two matrix \(vv^{\mathsf T}+zz^{\mathsf T}\) has eigenvalues \(1+s\) and \(1-s\) on their span. Adding \(2sI\) yields the three eigenvalues stated after (25), including multiplicity \(n-2\).

The endpoint source has second and fourth moments \(2(1+s)\) and \(8(1+s)\), respectively. Hence

\[
 \kappa=2+8s+6s^2,
 \qquad
 \operatorname{Tr}(H^2)
 =(1+3s)^2+(1+s)^2+4(n-2)s^2
 =\kappa+4(n-1)s^2.
\]

At \(s=1/2\), these equal \(15/2\) and \(n+13/2\), proving the divergent ratio \((2n+13)/15\). This is an exact Ising counterexample to the stated uniform Hilbert–Schmidt shortcut over the class allowing growing couplings.

## Scope

Both conclusions have the scope stated in the main note. The first obstructs an implication from the retained tensor constraints, even with an Ising-realizable \(G\) and a positive formal degree-two moment matrix. It does not establish that the counterfamily is an Ising fourth tensor. The second uses actual finite path Ising models, but its couplings grow; it does not exclude a bound with a uniform coupling restriction or at the cubic critical coupling.

No inverse-bubble counterexample for actual critical Ising, positive critical fourth-defect bound, or scaling-limit conclusion follows. The review uses exact finite algebra and does not infer a theorem from numerical samples.
