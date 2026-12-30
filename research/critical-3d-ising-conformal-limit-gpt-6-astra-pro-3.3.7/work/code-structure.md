# Cycle-code support and the failure of Hodge transfer

Batch 002 research record, 2026-10-08. The route starts from binary coding theory and combinatorial Hodge theory, not from a continuation of the Lee–Yang heat-flow calculation. The exact target remains the full proposition in `input/problem.md`, for the fixed three-dimensional nearest-neighbor critical free state. This record establishes finite-graph obstructions to a proposed proof mechanism. It does not negate the original scaling-limit proposition.

## Result

Two complete classifications were obtained.

**Source-coset theorem.** Let \(G\) be a finite simple graph and \(A\subset V(G)\) an admissible source set, meaning that each connected component contains an even number of vertices of \(A\). Give every subgraph \(F\) with \(\partial F=A\) an arbitrary strictly positive coefficient \(a_F\). Then
\[
P_A(x)=\sum_{\partial F=A}a_F\prod_{e\in F}x_e
\tag{1}
\]
is real stable if and only if \(G\) is a forest. Its degree-\(|E(G)|\) homogenization is Lorentzian if and only if \(G\) is a forest. In fact, on a graph with a cycle the support is not a jump system, so no polynomial with exactly that support has the half-plane property. The direct real-stability proof below only uses positive coefficients.

**FK theorem at the Ising parameter.** For every finite simple graph and every \(q\ge2\), the homogeneous FK/Tutte polynomial
\[
\mathcal Z_{q,G}(z,x)=
\sum_{F\subset E}q^{k(F)}z^{m-|F|}\prod_{e\in F}x_e,
\qquad m=|E|,
\tag{2}
\]
is Lorentzian if and only if \(G\) is a forest. Here \(k(F)\) counts all connected components of \((V,F)\), including isolated vertices. The physical Ising value is \(q=2\).

Thus the proposed transfer of stable-polynomial negative dependence or Lorentzian/Hodge inequalities fails on **every cyclic finite free-boundary box of the original graph**, both for the high-temperature source polynomials and for the FK homogenization at \(q=2\). Positive coefficient reweighting cannot repair the first failure. The second failure has an explicit quadratic Hessian with two positive directions, not merely a missing hypothesis in a literature theorem.

No classification for arbitrary graphs at \(1<q<2\) is claimed. The single-cycle example below fails for every \(q>1\), but the general proof here covers \(q\ge2\).

## Target dictionary

On a finite free-boundary graph \(G=(V,E)\), write the dimensionless ferromagnetic couplings as \(K_e\ge0\), and let \(t_e=\tanh K_e\). At the target model, \(G\) is an induced cubic box and all \(K_e=\beta_c\). The elementary expansion
\[
e^{K_e\sigma_u\sigma_v}=\cosh K_e\,(1+t_e\sigma_u\sigma_v)
\]
gives, for every \(A\subset V\),
\[
W_A(t)=\sum_{F\subset E:\partial F=A}\prod_{e\in F}t_e,
\qquad
\left\langle\prod_{v\in A}\sigma_v\right\rangle_G
=\frac{W_A(t)}{W_\varnothing(t)}.
\tag{3}
\]
To verify the identity, expand the edge product and sum each spin independently. A term survives precisely when the odd-degree set of \(F\) is \(A\). The common factor is \(2^{|V|}\prod_e\cosh K_e\), which cancels in the ratio. Repeated spin labels reduce modulo two, as required by \(\sigma_v^2=1\).

Let \(B\) be the vertex-edge incidence matrix over \(\mathbb F_2\). Then
\[
C=\ker B\subset\mathbb F_2^E,
\qquad
C_A=\{f:Bf=1_A\}
\tag{4}
\]
are respectively the binary cycle code and a source coset. If \(A\) is admissible, \(C_A=\eta+C\) for any one solution \(B\eta=1_A\); every nonempty coset has \(2^{m-|V|+k(G)}\) words. Equation (3) is therefore an exact coset weight-enumerator formula for each Schwinger function.

There is also an exact noisy-syndrome interpretation. Take independent edge bits with
\[
\mathbb P(\xi_e=1)=p_e=\frac{t_e}{1+t_e}=\frac{1-e^{-2K_e}}2.
\]
Then
\[
\frac{\mathbb P(B\xi=1_A)}{\mathbb P(B\xi=0)}
=\frac{W_A(t)}{W_\varnothing(t)}.
\tag{5}
\]
This does not identify an unconstrained percolation configuration with an Ising current. It identifies a ratio of parity-event probabilities. The corresponding random even-subgraph law is the independent-bit law conditioned on \(B\xi=0\).

For example, at four distinct vertices, the exact truncated function is
\[
U_4(a,b,c,d)=
\frac{W_{abcd}W_\varnothing-W_{ab}W_{cd}-W_{ac}W_{bd}-W_{ad}W_{bc}}
{W_\varnothing^2}.
\tag{6}
\]
A code mechanism for non-Gaussianity must control this combination, at the original macroscopic source geometry and normalization. Merely identifying \(W_\varnothing\) as a familiar code enumerator does not provide that control.

The infinite-volume free-state observables in the problem are obtained by first letting the finite free boxes tend to \(\mathbb Z^3\) with fixed spin support. No new exchange between that limit and \(a\downarrow0\) is made in this note. The finite obstructions below diagnose the proposed polynomial premise; they do not assert that an asymptotic Schwinger function cannot have an additional emergent property.

## MacWilliams transform with its source character

The dual code is the cut code \(C^\perp=\operatorname{im}B^{\mathsf T}\). For \(C_A=\eta+C\), finite Fourier orthogonality gives
\[
\boxed{
W_A(t)=\frac1{|C^\perp|}
\sum_{d\in C^\perp}(-1)^{\eta\cdot d}
\prod_{e\in E}\bigl(1+(-1)^{d_e}t_e\bigr).
}
\tag{7}
\]
Indeed,
\[
1_{\eta+C}(f)=\frac1{|C^\perp|}
\sum_{d\in C^\perp}(-1)^{(f-\eta)\cdot d}.
\]
Multiply by \(\prod_e t_e^{f_e}\) and sum over all binary \(f\); the coordinate sums factor into (7). With
\(u_e=(1-t_e)/(1+t_e)=e^{-2K_e}\), the same identity is
\[
W_A(t)=\frac{\prod_e(1+t_e)}{|C^\perp|}
\sum_{d\in C^\perp}(-1)^{\eta\cdot d}\prod_{e:d_e=1}u_e.
\tag{8}
\]
For \(d=B^{\mathsf T}1_S\), the sign is \((-1)^{|A\cap S|}\), independently of the representative \(\eta\). Thus the dual transform retains the marked spin source exactly. For \(A=\varnothing\), the sign disappears and (8) is the usual code/MacWilliams partition-function identity. For nonempty \(A\), it is a character-weighted sum rather than an unmarked positive enumerator.

The Fourier identity is useful as an exact alternative representation. It supplies no estimate at \(K=\beta_c\) by itself. In particular, replacing all the source transforms by only the unsigned dual partition function discards precisely the information needed in (6).

## Why code distance obstructs exchange

If \(G\) is simple, any two distinct words \(F_1,F_2\) in the same source coset differ on a nonempty even subgraph. Such a subgraph contains a simple cycle, so
\[
|F_1\triangle F_2|\ge3.
\tag{9}
\]
On an induced cubic graph, the stronger bound is four because the graph is bipartite. This elementary code-distance property is in direct conflict with the one- and two-step exchange required by the polynomial classes under consideration.

For completeness, the jump-system obstruction can be read directly from (9). Choose distinct words and a one-coordinate step from the first toward the second. The resulting vector is not a coset word, since its Hamming distance from the first is one. A second step toward the other word changes a second coordinate and still cannot be a coset word, by (9). This violates the two-step axiom. Brändén's support theorem therefore forbids the half-plane property for any polynomial with this exact coset support.

This observation concerns the support, not numerical coefficients. Dividing coefficients by factorials or binomial factors, assigning positive edge activities, or making another strictly positive reweighting of the existing words leaves the obstruction in place. It does not rule out an auxiliary polynomial on a genuinely different support; such a replacement would need its own estimate transferring back to (6).

## Direct stability proof

A real polynomial is called real stable here if it is nonzero whenever all its variables have positive imaginary part. Real stable polynomials are closed under partial differentiation and under setting a variable to a real constant, with the zero polynomial allowed as a degenerate result. The latter closure follows by taking boundary limits and applying Hurwitz's theorem. The differentiated/specialized polynomial used below is nonzero because two of its coefficients remain strictly positive.

Suppose that \(G\) has a simple cycle \(C_0\) of length \(\ell\ge3\), and fix any \(F_0\in C_A\). In (1), differentiate every variable outside \(C_0\) that belongs to \(F_0\), and then set all remaining variables outside \(C_0\) to zero. This fixes the outside edge configuration to \(F_0\). Two surviving words can differ only by an even subgraph supported on the single cycle, hence only by \(\varnothing\) or \(C_0\). Both possibilities occur. After removing the fixed outside variables, the resulting polynomial is
\[
a\prod_{e\in D}x_e+b\prod_{e\in C_0\setminus D}x_e,
\qquad D=F_0\cap C_0,\quad a,b>0.
\tag{10}
\]

At least one of the two complementary sets has size at least two. Call it the second set, swapping the terms if necessary, and write its size as \(v\ge2\), with first-set size \(u\). Give first-set variables modulus one and argument \(\varepsilon>0\). Give every second-set variable modulus \((a/b)^{1/v}\) and argument
\[
\frac{\pi+u\varepsilon}{v}.
\]
For sufficiently small \(\varepsilon\), every variable has argument in \((0,\pi)\). The two monomials then have equal magnitude and opposite phase, so (10) vanishes. This contradicts real stability of any polynomial from which (10) was obtained by the permitted operations.

If \(G\) is a forest, the cycle code is trivial, so each admissible coset contains exactly one word. Polynomial (1) is then a positive monomial and is real stable. This proves the real-stability classification without relying on the general support theorem.

## Lorentzian support proof

Homogenize (1) to degree \(m\):
\[
\widehat P_A(z,x)=
\sum_{F\in C_A}a_F z^{m-|F|}\prod_{e\in F}x_e.
\tag{11}
\]
Its support consists of the vectors
\[
\alpha_F=(m-|F|,1_F)\in\mathbb N^{1+m}.
\]
For a nonnegative homogeneous Lorentzian polynomial, the support must be \(M\)-convex. In particular, if \(\alpha_i>\beta_i\) for two support vectors, some \(j\) with \(\alpha_j<\beta_j\) must allow the exchange \(\alpha-e_i+e_j\) to remain in the support.

No such exchange connects distinct words of a source coset on a simple graph. An exchange involving the homogenizing coordinate changes exactly one occupied edge. An exchange between edge coordinates swaps one occupied and one unoccupied edge. The corresponding word would therefore differ from the original by one or two edges, contradicting (9). If the code has a cycle, the coset has more than one word, so its support fails \(M\)-convexity.

On a forest, (11) is a monomial, which is Lorentzian. This proves the second classification in the source-coset theorem. It also excludes complete or strong log-concavity of this homogeneous polynomial, since those classes agree with the Lorentzian class for nonnegative homogeneous polynomials. No conclusion is drawn about a separately defined polynomial with additional monomials.

## FK obstruction on every cyclic graph at \(q\ge2\)

Switching from codewords to all FK edge subsets removes the preceding support gap, so it requires a separate calculation. The Ising partition function is, up to a positive edge-dependent prefactor, the FK polynomial at \(q=2\) and \(x_e=e^{2K_e}-1\). The homogeneous polynomial is exactly (2). The known Brändén–Huh theorem gives its Lorentzian property at \(0<q\le1\); its parameter hypothesis cannot simply be extended to the Ising value.

Assume \(G\) has a simple cycle of length \(\ell\). Select two edges of this cycle and call them \(1,2\). Let \(S\) consist of the other \(\ell-2\) cycle edges. It is a forest. Contracting \(S\) produces a multigraph \(H\) in which edges \(1,2\) are parallel nonloop edges. Other edges of \(H\) may be loops or parallel edges and cause no problem. Write
\[
h=|V(H)|,\qquad M=|E(H)|=m-|S|\ge2.
\]
Since the edge polynomial is multiaffine and \(k_G(S\cup F)=k_H(F)\),
\[
\partial_S\mathcal Z_{q,G}=\mathcal Z_{q,H}.
\tag{12}
\]
There is no hidden prefactor in this convention for \(q^{k(F)}\).

Now differentiate \(M-2\) times in \(z\). The result is a quadratic polynomial. In its Hessian, consider the principal submatrix on \((z,x_1,x_2)\). The empty subset of \(H\) has \(h\) components; a single one of the selected edges, and the pair of parallel edges, each have \(h-1\) components. Therefore, after dividing by the positive common factor \(q^{h-2}(M-2)!\), that submatrix is
\[
\boxed{
\mathsf H_{q,M}=
\begin{pmatrix}
q^2M(M-1)&q(M-1)&q(M-1)\\
q(M-1)&0&q\\
q(M-1)&q&0
\end{pmatrix}.
}
\tag{13}
\]
Equivalently, the terms of this quadratic involving only these three variables are the same positive factor times
\[
\frac{q^2M(M-1)}2z^2+
q(M-1)z(x_1+x_2)+qx_1x_2.
\]
All other variables can be ignored when testing this principal quadratic restriction.

The direction \((0,1,-1)\) has eigenvalue \(-q\). On its orthogonal complement, using coordinates \(z\) and \((x_1+x_2)/\sqrt2\), the two-by-two matrix has positive trace and determinant
\[
\boxed{
q^2(M-1)\bigl[qM-2(M-1)\bigr].
}
\tag{14}
\]
For \(q\ge2\), the bracket is \((q-2)M+2>0\). Thus this two-dimensional restriction is positive definite. The full quadratic Hessian consequently has at least two positive directions.

A quadratic Lorentzian polynomial has at most one positive Hessian eigenvalue, and differentiation preserves the Lorentzian class. The derivative used above has total order \(|S|+M-2=m-2\). Equations (13)–(14) therefore contradict the Lorentzian property of \(\mathcal Z_{q,G}\).

Conversely, on a forest \(k(F)=|V|-|F|\), so
\[
\mathcal Z_{q,G}(z,x)=q^{k(G)}\prod_{e\in E}(qz+x_e).
\tag{15}
\]
This is a homogeneous stable polynomial and hence Lorentzian, for every \(q>0\). The FK classification for \(q\ge2\) follows.

Positive rescaling of edge variables, corresponding to fixed positive physical activities followed by independent fugacity perturbations, conjugates each Hessian restriction by an invertible positive diagonal matrix. It cannot change the number of positive directions. Thus the obstruction is not an artifact of setting all physical edge activities to one.

### Induced plaquette

For a single cycle of length \(\ell\), direct subset enumeration gives
\[
\mathcal Z_{q,C_\ell}(z,x)=
\prod_{e=1}^{\ell}(qz+x_e)+(q-1)\prod_{e=1}^{\ell}x_e.
\tag{16}
\]
Differentiating all but two edge variables leaves
\[
q^2z^2+qz(x_1+x_2)+qx_1x_2.
\]
Its Hessian has two positive directions for every \(q>1\), since the determinant in (14) at \(M=2\) is \(2q^2(q-1)>0\). For the induced cubic square and \(q=2\), the Hessian is
\[
\begin{pmatrix}8&2&2\\2&0&2\\2&2&0\end{pmatrix},
\qquad
\operatorname{spec}=\{-2,\;5-\sqrt{17},\;5+\sqrt{17}\}.
\tag{17}
\]
This is the smallest cubic-graph witness. For larger cyclic graphs, the contraction argument above is what establishes the conclusion at \(q=2\); the square witness alone would not have proved it for each individual larger box.

## What an unmarked enumerator loses

An exact obstruction shows why the code dictionary must retain the source geometry. Consider two induced nearest-neighbor subgraphs of \(\mathbb Z^3\), each with five vertices and four edges:

- The path with vertices \((j,0,0)\), \(j=0,\ldots,4\).
- The star with center \((0,0,0)\) and leaves \((\pm1,0,0),(0,\pm1,0)\).

Both have the same trivial cycle code under any edge bijection, so \(W_\varnothing(t)=1\), including for distinct activities on each edge. Their unmarked FK homogenizations also coincide under an edge bijection by (15). At a common activity \(t\), however, the total-spin variances are
\[
V_{\mathrm{path}}=5+8t+6t^2+4t^3+2t^4,
\qquad
V_{\mathrm{star}}=5+8t+12t^2.
\tag{18}
\]
These follow by counting pairs at each graph distance and using the unique tree source path.

For the four path vertices \(0,1,3,4\), the truncated correlation is
\[
U_{4,\mathrm{path}}=-2t^6.
\]
For the four star leaves it is
\[
U_{4,\mathrm{star}}=-2t^4.
\tag{19}
\]
For example, the path four-source coset has weight \(t^2\); the nearest-pair product also equals \(t^2\), while each crossed pairing contributes \(t^6\). On the star, the four-source weight and each of the three pairings equal \(t^4\). Thus source placement changes the connected four-point function even when the complete unmarked cycle code and FK polynomial agree.

This is not an alternative critical lattice model. It rules out reconstructing the needed covariance and connected source response from the unmarked code/matroid partition function alone. In particular, finite non-Gaussianity is already present on trees; it is not synonymous with the existence of loop codewords.

There is a second scope check. A generic binary parity-check matrix can have a column \((1,1,1,1)^{\mathsf T}\). Its spin transform is the four-body ferromagnetic factor
\[
\mu(\sigma)=2^{-4}\bigl(1+t\sigma_1\sigma_2\sigma_3\sigma_4\bigr),
\qquad 0<t<1.
\]
It has zero pair correlations and fourth cumulant \(t>0\). The code/MacWilliams identities still hold, but the pair-interaction Ising fourth-cumulant sign does not. The incidence-column condition of exactly two endpoints is therefore essential to an attempted coding proof of the Ising four-point inequality. This example is explicitly outside the nearest-neighbor pair model.

## Exact finite verification

[The checker](../check/code_structure.py) uses only standard-library rational arithmetic and independently constructs the spin table, all edge-syndrome sums, and their MacWilliams transforms. It was run with

`uv run --no-project python check/code_structure.py`.

The [stored report](../check/code_structure.json) records five induced cubic graphs: the five-vertex path, five-vertex star, four-vertex square, six-vertex two-plaquette ladder, and eight-vertex cube. Their cycle-code dimensions are respectively \(0,0,1,2,5\).

All 400 spin/coset identities and 200 nonempty-coset MacWilliams identities passed with nonuniform rational activities. All 168 nonempty source cosets on the cyclic graphs have explicit failed \(M\)-convex exchanges. The exact FK quadratic-derivative witness was checked on each cyclic graph, including the full cube, not only on a plaquette. The path/star covariance and fourth-cumulant values and the four-body scope counterexample were also checked. At \(t=1/3\), the two variances are \(689/81\) and \(9\), and the selected four-point cumulants are \(-2/729\) and \(-2/81\).

These finite checks audit normalization and examples. The arbitrary-graph classifications are proved above; finite enumeration is not their proof.

## Provenance and overlap audit

The full local entry and problem files and repository rules had already been read for this unit. The independent candidate was first formed from the cycle-code/coset expansion, the plaquette support gap, and the proposed Hodge transfer. Peer comparison was then made at the pinned remote snapshot

`3af321246c5c24f3961748deda8c5d8b2675df69`.

The complete proof in [Ising 3.3.1, cycle-syndrome information comparison](https://github.com/TheorySwampland/ising-model/blob/3af321246c5c24f3961748deda8c5d8b2675df69/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/cycle-syndrome-information-comparison.md) was read. It already develops independent edge signs, fundamental-cycle conditioning, the exact probability \(2^{-r}W_\varnothing\), and a squared-noise information comparison with an explicit cycle cost. This note does not claim those structures as new. That proof does not contain the stable/Lorentzian support or FK Hessian classification proved here. A repository keyword search for `Lorentzian` and `MacWilliams` returned no matches, but that search is not treated as an exhaustive novelty certification.

Primary source used for each external theorem:

1. G. D. Forney Jr., *Codes on graphs: Duality and MacWilliams identities*, [arXiv:0911.5508v4](https://arxiv.org/pdf/0911.5508v4), IEEE Trans. Inf. Theory **57** (2011), 1382–1397. Its finite Fourier orthogonality supplies the standard coding context; (7)–(8) are independently derived here with explicit source signs.
2. G. Grimmett and S. Janson, *Random even graphs*, [arXiv:0709.3039v3](https://arxiv.org/pdf/0709.3039v3), Electron. J. Combin. **16** (2009), R46. Section 1 and Theorem 1.7 identify the even-subgraph conditioning and spin-correlation ratio. Their parameter convention agrees with \(p=t/(1+t)\) in (5).
3. P. Brändén, *Polynomials with the half-plane property and matroid theory*, [arXiv:math/0605678v4](https://arxiv.org/pdf/math/0605678v4), Adv. Math. **216** (2007), 302–320. Proposition 3.1 gives derivative closure; Theorem 3.2 gives jump-system support. The elementary circuit proof above supplies a separate direct real-stability obstruction.
4. P. Brändén and J. Huh, *Lorentzian polynomials*, [arXiv:1902.03719v8](https://arxiv.org/pdf/1902.03719v8), Ann. Math. **192** (2020), 821–891. Definition 2.1 and Theorem 2.25 provide the derivative/Hessian and \(M\)-convex conditions; Theorem 2.30 identifies homogeneous complete log-concavity; Theorem 4.10 assumes \(0<q\le1\) for the Tutte polynomial. This parameter range was checked directly before comparing with \(q=2\).

All primary sources were accessed on 2026-10-08. No source is used to assert the unresolved critical three-dimensional limit or a literature-wide novelty claim for the classifications.

## Decision

The proposed direct Hodge/stability transfer is rejected, with reusable exact counterconditions. The failure survives arbitrary positive reweighting of every actual source coset and occurs also in the alternative FK polynomial at the physical value on every cyclic finite graph. It cannot be repaired merely by choosing a different positive normalization of the same coefficients.

The coding representation itself remains exact. A useful continuation would require a new inequality comparing the **marked source cosets** in (6), or a different auxiliary polynomial whose proven estimate transfers to those cosets while retaining the lattice geometry. No such estimate was found in this batch. No conclusion about the unknown exponent, pure-power amplitude, full-mesh convergence, non-Gaussian lower bound, OS regularity, or full Möbius covariance follows from the rejected premise.
