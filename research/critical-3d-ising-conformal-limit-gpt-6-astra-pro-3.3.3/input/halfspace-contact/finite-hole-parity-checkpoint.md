# Finite plane holes: positive port expansion and a coefficient obstruction

Scratch continuation, Ising 3.3.3, 2026-10-07. This is a completed finite calculation and a record of a failed transfer step. The deleted-domain upper bound has a positive parity expansion, but its normalization prevents coefficientwise extraction of the original component contact-count law. The obstruction already occurs with two nonadjacent holes. No new critical amplitude or entropy estimate is asserted.

The exact original law, exterior factors and infinite-volume conventions are those of the frozen companion single-contact-halfspace-bound.md, SHA-256 157957473e27ea2bec7a81a37baac6de0a06f5d9173fdd9ee817fc175ed9bd34. Only its finite formulas SH1–SH10 are needed here.

## 1. A finite-domain identity with all parity channels

Let \(H\) be a finite induced nearest-neighbor subgraph of \(\mathbb Z^3\), with constant coupling \(\beta>0\), zero field and free boundary. Let \(P=V(H)\cap\{x_1=0\}\), with strict sides \(H_+\) and \(H_-\). Fix endpoints \(a\in H_+\), \(b\in H_-\). Retain a set \(A\subset P\) and delete \(P\setminus A\), obtaining \(D_A\). Assume each retained \(z\) has both neighbors \(z^\pm=z\pm e_1\) in \(H\); a missing neighbor can instead be treated as a zero corresponding response.

Write \(t=\tanh\beta\), and define ordinary free half-graph moments
\[
 m_\pm(I)=\left\langle\prod_{z\in I}\sigma_{z^\pm}\right\rangle_{H_\pm},
 \quad
 a_+(I)=\left\langle\sigma_a\prod_{z\in I}\sigma_{z^+}\right\rangle_{H_+},
 \quad
 b_-(I)=\left\langle\sigma_b\prod_{z\in I}\sigma_{z^-}\right\rangle_{H_-}.
 \tag{FH1}
\]
Repeated labels, if an endpoint equals a boundary neighbor, are canceled modulo two. All the displayed even moments are nonnegative. Let
\[
 r_A(K)=\left\langle\prod_{z\in K}\sigma_z\right\rangle_{H[A]}
 \tag{FH2}
\]
be the moment of the induced planar graph on the retained vertices, with its original coupling. It is zero for an odd source set. The convention is \(m_\pm(\varnothing)=r_A(\varnothing)=1\).

The exact identity is
\[
 \boxed{\quad
 G_{D_A}(a,b)=
 \frac{\displaystyle
 \sum_{\substack{I,J\subset A\\ |I|,|J|\ \mathrm{odd}}}
 t^{|I|+|J|}a_+(I)b_-(J)\,r_A(I\triangle J)}
 {\displaystyle
 \sum_{\substack{I,J\subset A\\ |I|,|J|\ \mathrm{even}}}
 t^{|I|+|J|}m_+(I)m_-(J)\,r_A(I\triangle J)} .
 \quad}
 \tag{FH3}
\]
Its denominator is at least one. Each summand is nonnegative, but this does not make the quotient's finite-difference coefficients nonnegative.

For a proof split the edges of \(D_A\) into: the strict plus graph and its leaf bonds to \(A\); the strict minus graph and its leaf bonds to \(A\); and the planar edges within \(A\). In the sourced numerator the induced boundary source sets on the first two pieces are odd \(I,J\). The planar piece must have source set \(I\triangle J\). In the sourceless denominator \(I,J\) are even. The edge-current weights multiply exactly, and summing these compatible parity sets recovers each full current once. Each plus or minus leaf edge has even current sum \(\cosh\beta\) and odd sum \(\sinh\beta\). Dividing by the empty-source partition sums leaves the factors \(t^{|I|}\), \(t^{|J|}\), and the moments in (FH1). The common factor \((\cosh\beta)^{2|A|}Z_{H_+}Z_{H_-}Z_{H[A]}\) cancels. Normalized current partition sums are insensitive to the duplicated isolated boundary vertices used in this edge decomposition.

If \(A\) has no nearest-neighbor pair in the plane, then \(r_A(K)=\mathbf1_{\{K=\varnothing\}}\), so \(I=J\) and
\[
 \boxed{\quad
 G_{D_A}(a,b)=
 \frac{\displaystyle\sum_{\substack{I\subset A\\|I|\ \mathrm{odd}}}
             t^{2|I|}a_+(I)b_-(I)}
      {\displaystyle\sum_{\substack{I\subset A\\|I|\ \mathrm{even}}}
             t^{2|I|}m_+(I)m_-(I)} .
 \quad}
 \tag{FH4}
\]
There is an equivalent spin proof. Sum each retained \(\sigma_z\); its factor is
\[
 \cosh\!\bigl(\beta(\sigma_{z^+}+\sigma_{z^-})\bigr)
 =\cosh^2\beta\,[1+t^2\sigma_{z^+}\sigma_{z^-}].
 \tag{FH5}
\]
Thus \(D_A\) is exactly two free half-graphs joined by matching bonds of effective coupling \(\operatorname{arctanh}(t^2)\), up to a constant partition factor. This interpretation includes every internal cycle of the two halves.

## 2. One, two and three separated holes

Put \(f_z=G_{H_+}(a,z^+)\), \(g_z=G_{H_-}(z^-,b)\). A single hole gives
\[
 G_{D_{\{z\}}}(a,b)=t^2f_zg_z.
 \tag{FH6}
\]
For two nonadjacent holes \(z,w\), set
\(c_+=G_{H_+}(z^+,w^+)\) and \(c_-=G_{H_-}(z^-,w^-)\). Then
\[
 G_{D_{\{z,w\}}}(a,b)
 =\frac{t^2(f_zg_z+f_wg_w)}{1+t^4c_+c_-}.
 \tag{FH7}
\]
For comparison, if the two holes are adjacent, their planar bond changes this to
\[
 G_{D_{\{z,w\}}}(a,b)
 =\frac{t^2[f_zg_z+f_wg_w+t(f_zg_w+f_wg_z)]}
 {1+t^3(c_++c_-)+t^4c_+c_-}.
 \tag{FH8}
\]
These expressions use the same original \(\beta\), not an independently tunable surface interaction.

For three pairwise nonadjacent holes \(A=\{z_1,z_2,z_3\}\), (FH4) gives
\[
 G_{D_A}(a,b)
 =\frac{t^2\sum_i f_{z_i}g_{z_i}
       +t^6a_+(A)b_-(A)}
 {1+t^4\sum_{i<j}
     G_{H_+}(z_i^+,z_j^+)G_{H_-}(z_i^-,z_j^-)}.
 \tag{FH9}
\]
The new numerator term is a product of two ordinary four-point functions. Dropping it is not an upper bound. Its presence is the first odd-port channel beyond a single crossing.

## 3. Why coefficient extraction from the domain upper bound fails

Return to the original full graph \(H\), without deleting any plane vertex. Under its original source-plus-vacuum current law define
\[
 K(A)=G_H(a,b)P_H^{ab,0}(C_a\cap P\subset A).
 \tag{FH10}
\]
Since the endpoints are on opposite sides, \(K(\varnothing)=0\). Complete support factorization gives
\[
 K(A)=\sum_{B\subset A}k(B),\qquad
 k(B)=G_H(a,b)P_H^{ab,0}(C_a\cap P=B)\ge0.
 \tag{FH11}
\]
The inherited exterior partition comparison proves the pointwise set-function inequality
\[
 K(A)\le f(A):=G_{D_A}(a,b).
 \tag{FH12}
\]
For nonadjacent \(z,w\), however, (FH6)–(FH7) give
\[
 \begin{split}
 &f(\{z,w\})-f(\{z\})-f(\{w\})+f(\varnothing)\\
 &\hspace{7mm}
 =-\frac{t^6c_+c_-(f_zg_z+f_wg_w)}{1+t^4c_+c_-}<0
 \end{split}
 \tag{FH13}
\]
whenever the relevant half-graph correlations are positive. The corresponding difference of \(K\) is \(k(\{z,w\})\ge0\). Thus Möbius inversion does not preserve (FH12). In particular a claim that the contact-two mass is bounded above by the second finite difference of the deleted-domain covariance is false.

This sign obstruction is available with the actual coupling in any sufficiently large ordinary finite three-dimensional box: choose two distinct nonadjacent plane vertices whose neighbors belong to the box, and put \(a,b\) on its strict opposite sides. The two half-boxes are connected, so every factor required for strict negativity in (FH13) is positive. The original current event with exactly those two contacts also has positive probability: choose a finite connected support contained in \(D_{\{z,w\}}\), containing \(a,b,z,w\), carry odd occupations along an \(a\)-to-\(b\) path and add even occupations to cover the remaining support; give the second current zero occupation and all external incident edges zero. This supplies a positive unnormalized term with precisely that plane intersection. No asymptotic statement about its probability is needed.

The same issue survives deterministic nonnegative endpoint averaging: both the set functions and their finite differences may be averaged with the original unnormalized source coefficients. It does not contradict the singleton theorem, which uses \(f(\varnothing)=0\) and no subtraction of nonempty-set upper bounds.

## 4. A nonnegative averaging attempt and its remaining cost

Pointwise upper bounds can still be summed nonnegatively:
\[
 G_H(a,b)P_H^{ab,0}(|C_a\cap P|=k)
 \le \sum_{\substack{A\subset P\\|A|=k}}f(A).
 \tag{FH14}
\]
The sum uses disjoint **exact-contact** events on the left, bounded separately by avoidance on the right. It does not identify either side with a signed coefficient of \(f\).

For a patch of \(m\) candidate holes, even the nonadjacent two-hole case exhibits the cost. Summing the upper numerator in (FH7) counts each singleton term once per possible partner, hence at most \(m-1\) times. The denominators in (FH7) lie between one and \(1+t^4\); they cannot cancel a growing partner multiplicity. Restricting to a fixed positive-density nonadjacent sublattice preserves order \(m\) partner multiplicity.

A Bernoulli retained set gives an equivalent nonnegative inequality, not a way around this cost. If each plane vertex is retained independently with probability \(q\), then
\[
 G_H(a,b)E_H^{ab,0}q^{|C_a\cap P|}
 =E_A K(A)\le E_A f(A).
 \tag{FH15}
\]
This expectation retains the normalization inside each quotient (FH3). Replacing it by a ratio of averaged numerators and denominators is unjustified. Differentiating the upper bound at positive orders in \(q\) is also unjustified; (FH13) already shows the obstruction at order two.

For the normalized contact \(a_R|C\cap P|\), its Laplace transform corresponds to \(q=\exp(-\lambda a_R)\). At every fixed strength \(\lambda\), the actual normalization \(a_R\to0\) makes \(q\to1\). A sparse retained-port limit \(q\to0\) therefore addresses a different regime. The normalized lower-tail problem first takes the source-radius limit at fixed \(\lambda\), and only then increases \(\lambda\). Moreover (FH15) has replaced vacuum clearing, which may remove vertices beyond the marked plane set, by deterministic deletion of plane vertices alone. That further deletion loss is exactly the information omitted by this upper bound.

Consequently the finite parity expansion has no missing algebraic sign or infinite-volume difficulty at fixed \(A\), but it does not presently control the original contact-count lower tail. One must retain more of the exact exterior/vacuum averaging, or obtain a genuine half-space response estimate sufficiently strong to pay the positive subset sum. Neither is established here.

## 5. Scope and next usable distinction

The inherited finite component identity and its GKS exterior comparison are the only current ingredients in FH10–FH15; FH3–FH9 follow from finite current parity decomposition or the elementary spin sum (FH5). These formulas do not assume a Gaussian tangent, a bulk exponent, a surface exponent, or a bound on the component branching count.

The previously read fixed-count-source-comparison-audit.md at commit c3f7add0236531688e29a4e6b82e1539f11e8cf4 (blob c42ebd41a1fe0e0219a8b6a8e17d7b65f0e01020) excludes a different shortcut, a graph-uniform fixed-count product closure of original source laws. The present obstruction concerns coefficientwise transfer from the deterministic domain upper bound itself, within actual finite critical boxes. Neither obstruction gives a lower bound on the critical Binder amplitude or refutes an averaged entropy estimate.

The next estimate would have to exploit the original complete-current exterior factor before replacing it by the free deleted-domain factor. The full support branching-count information alone does not specify where those branches lie relative to the separating plane. This note therefore stops the finite-hole coefficient-extraction route at the identified sign obstruction instead of treating its positive parity numerator as a solved contact-count comparison.
