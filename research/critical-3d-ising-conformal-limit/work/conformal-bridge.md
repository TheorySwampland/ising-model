# Conformal bridge audit

Status: conditional reduction, not a proof or disproof of the [full problem](../input/problem.md). Source audit and independent derivation: 2026-09-29.

## Finding

The Delamotte–Tissier–Wschebor argument does not, with the hypotheses currently established in this unit, prove conformal covariance of the specified nearest-neighbor Ising magnetization limit. Its composite-operator input is stronger than convergence in law and in all fixed-test-function moments of the magnetization field. A separate positive result below closes the finite-transformation issue: smooth separated-point functions satisfying the scalar special-conformal Ward identity and similarity covariance satisfy exactly the problem's finite Möbius-domain condition.

## Source audit

[Delamotte–Tissier–Wschebor, 1501.01776v4](https://arxiv.org/html/1501.01776v4), §III–VI, use a regularized effective action and a fixed-point eigenoperator description. Their sufficient condition excludes a nonzero integrated, symmetry-invariant vector eigenperturbation of dimension \(-1\); its local density has dimension \(d-1\), with total derivatives excluded from this obstruction. Section VI treats a lattice scalar Ginzburg–Landau model. Equation (24) assumes that lattice composite operators with the same smooth interpolated continuum expression have asymptotically proportional mixed correlations, with a multiplicative factor depending on lattice spacing. The other insertions may be arbitrary local operators. This is explicitly a nonperturbative assumption. Equations (40)–(44) use it to transfer derivative-field bounds to general vector operators and obtain \(D_{\mathcal V}\ge d-1+\eta\), hence \(D_V\ge-1+\eta\). The discussion in §III expressly leaves construction of the continuum limit outside the paper's task.

[Their reply, 1802.07157v1](https://arxiv.org/html/1802.07157v1), §1, retains this assumption as equation (3), discusses operator mixing, and explicitly states that it has not been proved nonperturbatively. The reply also distinguishes an internal-symmetry singlet from an \(O(2)\) current odd under complex conjugation; thus that current alone does not refute the Ising singlet claim.

[Meneses–Rychkov–Viana Parente Lopes–Yvernay, 1802.02319v1](https://arxiv.org/html/1802.02319v1), Appendix B, disputes the composite matching step. [The revised paper, 1802.02319v3](https://arxiv.org/html/1802.02319v3), now also with Penedones, removes that appendix while its concluding note maintains the objection. Its vector-dimension result is based on Monte Carlo data, and §4 states that no correction-to-scaling analysis was performed. The dispute should neither be omitted nor treated as a rigorous counterexample to the precise model in this unit.

## Required input

The following is this audit's proof-obligation analysis, not an assertion that these statements hold for the specified lattice model.

* **Construct the limit first.** A formal infrared fixed point is not evidence for the full \(a\downarrow0\) convergence, fixed pure-power normalization, all moments, clustering, or non-Gaussianity required here.
* **Control local composite fields.** One needs renormalized insertions obtained when several lattice spins approach one physical point, with estimates uniform in the required limits. The stated convergence tests fixed Schwartz functions; it gives no direct control of coalescing insertions or test functions depending singularly on \(a\).
* **Justify the operator framework.** To use the fixed-point argument, construct its regularized functional, relevant derivatives and limiting Ward identities, and an operator space in which the conformal defect is a local integrated vector eigenperturbation. Establish that the lattice estimates reach every candidate defect, including operator mixing and any completion of the space of finite local polynomials. The scalar OS axioms alone do not supply these constructions.
* **Prove the matching estimate actually needed.** It would suffice to establish a decay bound for every symmetry-allowed local vector representative that could couple to the defect, with enough uniformity to pass to its scaling limit. A general equivalence of all naive discretizations is stronger than necessary. A proof must account for total derivatives, null or redundant operators, accidental zero overlap, and symmetry sectors.
* **Prove the scalar Ward identity.** A stress-tensor route would instead require a local stress tensor, a controlled virial-current/improvement argument, and the primary transformation law for the limiting magnetization field. These are extra constructions; invoking OS reconstruction does not exhibit them.

There is a simple reason the composite step cannot be replaced by continuity of multiplication on \(\mathcal S'\). The deterministic functions \(u_a(x)=\cos(x_1/a)\) converge to zero as tempered distributions, and all products of finitely many fixed smeared evaluations converge to zero. But \(u_a^2\to1/2\) in \(\mathcal S'\). This is an elementary obstruction to that proposed inference, not an Ising counterexample.

The strict exponent needed by this particular conditional route would already follow from the problem's requested range: in dimension three,

\[
\eta=2\Delta_\sigma-1>0,
\qquad
D_{\mathcal V}\ge 2+\eta=1+2\Delta_\sigma>2,
\qquad
D_V\ge2\Delta_\sigma-2>-1.
\]

Thus, conditional on proving the composite bound and the operator framework, no separate numerical estimate of \(\eta\) would be needed. These additional premises remain unproved here.

## Finite Möbius lemma

**Statement.** Fix \(n\ge1\) and real \(\Delta\). Suppose \(S_n\) is smooth on the space of ordered distinct points of \(\mathbb R^3\), is invariant under translations and orthogonal transformations including reflections, and satisfies dilation covariance with weight \(\Delta\) at each insertion. Suppose also that, for every \(b\in\mathbb R^3\),

\[
\sum_{i=1}^n
\left[
\bigl(2(b\cdot x_i)x_i-|x_i|^2b\bigr)\cdot\nabla_i
+2\Delta(b\cdot x_i)
\right]S_n(x_1,\ldots,x_n)=0.
\tag{W}
\]

Then the exact Möbius covariance and finite-domain quantifier in the problem hold for \(S_n\).

**Proof.** Define

\[
K_b(x)=\frac{x-b|x|^2}{D_b(x)},
\qquad
D_b(x)=1-2b\cdot x+|b|^2|x|^2,
\qquad
\Omega_{K_b}(x)=D_b(x)^{-1}.
\]

For \(x\ne0\),

\[
D_b(x)=|x|^2\left|b-\frac{x}{|x|^2}\right|^2;
\]

for \(x=0\), it is one. Hence a fixed tuple has finite images precisely when \(b\) avoids the finite set

\[
F=\left\{\frac{x_i}{|x_i|^2}:x_i\ne0\right\}.
\]

Since \(0\notin F\) and \(\mathbb R^3\setminus F\) is path connected, choose a piecewise smooth path \(b(t)\) from zero to any admissible \(b\), entirely avoiding \(F\). Put \(y_i(t)=K_{b(t)}(x_i)\). Each intermediate tuple is finite and remains distinct, since a Möbius map is injective on the sphere. The composition identity \(K_{b+c}=K_c\circ K_b\) and direct differentiation give

\[
\dot y_i=2(\dot b\cdot y_i)y_i-|y_i|^2\dot b,
\qquad
\frac{d}{dt}\log\Omega_{K_{b(t)}}(x_i)=2\dot b\cdot y_i.
\]

Therefore (W) implies

\[
\frac{d}{dt}\left[
\prod_i\Omega_{K_{b(t)}}(x_i)^\Delta
\,S_n(y_1(t),\ldots,y_n(t))
\right]=0.
\]

Evaluation at both endpoints proves the required covariance for \(K_b\). Using a curved parameter path is essential to this argument: the straight path can encounter a pole even when the final tuple is admissible.

For a unit vector \(e\), set \(T_e(x)=x+e\), \(R_e x=x-2e(e\cdot x)\), and \(I(x)=x/|x|^2\). Direct algebra gives

\[
T_eK_eT_e(x)=\frac{R_e x}{|x|^2},
\qquad
I=R_e\circ T_e\circ K_e\circ T_e.
\]

If \(x\ne0\), every intermediate point in this factorization is finite. Thus covariance for translations, reflections and \(K_e\) proves inversion covariance, with \(\Omega_I(x)=|x|^{-2}\).

Finally, a Möbius map fixing infinity is a similarity. If \(g\) has finite pole \(p=g^{-1}(\infty)\), then

\[
g=h\circ I\circ T_{-p},
\qquad
h=g\circ T_p\circ I,
\]

where \(h\) fixes infinity and is therefore a similarity. For every admissible input \(x\ne p\), the intermediate points \(x-p\) and \(I(x-p)\) are finite. Consequently the normal form covers exactly every tuple in the question; there is no unexamined intermediate-pole restriction. Applying the conformal-factor composition rule proves the result. \(\square\)

This proof is independent of the physics papers above. It establishes no Ward identity for the lattice limit. It identifies the remaining conformal task as proving (W), after the smoothness and similarity requirements have been established, rather than controlling a separate extension across infinity or defining inversion on every Schwartz test function.

## Review

An independent subagent checked the sign of (W), the positive conformal factor, the path construction, and the inversion factorization. The review specifically required the final normal form to avoid assuming that an arbitrary generator decomposition keeps all intermediate insertions finite. No numerical calculation is used in the lemma.
