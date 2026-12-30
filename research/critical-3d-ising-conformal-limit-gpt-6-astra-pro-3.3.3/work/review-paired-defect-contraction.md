# Independent review of the paired-defect contraction

Reviewed 2026-10-06 against [paired-defect-contraction.md](paired-defect-contraction.md). The finite matrix theorem and its source projection are correct. The conditional continuum construction and its pointwise four-point equivalence are correct under the now explicit separated two-point convergence and continuity assumptions. Both hypothesis clarifications raised during review have been incorporated and reread. No blocking issue remains within the stated scope.

## 1. Inputs and provenance actually checked

I read the complete finite identity in [current-endpoint-response.md](current-endpoint-response.md), §§1,5, including its independent-current normalization and component factorization; the earlier review is [review-current-paths.md](review-current-paths.md). The current source law used in the present note is the common law with sources \((\varnothing,\{s,t\})\), not the moving \((\{u,v\},\{s,t\})\) law. This distinction is essential for making one matrix indexed by all \(u,v\).

The positive fourth-cumulant slice was already proved in the peer [field-curvature-and-pinning-budget.md, §2](https://github.com/TheorySwampland/ising-model/blob/34b8d2798df2fc0e76a1961bcbd2bb21b590bdf3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/field-curvature-and-pinning-budget.md), blob 1a6895ed4bce411138b7625a74f3c589c77fe08c. I reread that derivation and checked its primary input, [Ding–Song–Sun, arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3), Corollary 1.3, Eq. (1.4), and the proof in §3. The theorem permits every real background field on a finite ferromagnetic graph. Its proof differentiates Theorem 1.1 in a nonnegative single-site increment while retaining that arbitrary background field. I also read the induction and weighted-field lemma in §2: the nonnegative quantities there are the field increment and the FKG conditional response coefficients, not the background field. Thus taking any signed Hessian direction at the zero-field maximum is justified.

For the added algebraic-obstruction check, I read [quartic-slice-obstruction.md](https://github.com/TheorySwampland/ising-model/blob/34b8d2798df2fc0e76a1961bcbd2bb21b590bdf3/research/critical-3d-ising-conformal-limit-2/msg/quartic-slice-obstruction.md), blob 907e5bb5aebdc3bb2a66c7903a0ef76c4aa1ce0c. The formal family is not asserted to be an actual Ising fourth moment.

## 2. Exact finite identity and collisions

For distinct \(u,v,s,t\) with \(G_{uv}>0\), the component factorization gives
\[
\mathbb E^{\varnothing,st}
  \bigl[{\bf1}_{\{u,v\notin C_s\}}G_{V\setminus C_s}(u,v)\bigr]
=G_{uv}\,\mathbb P^{uv,st}(C_s\cap\{u,v\}=\varnothing).
\]
The usual four-current-source switching identity then gives
\[
K_B(u,v)=G_{uv}+\frac{U_4(u,v,s,t)}{2G_{st}}.
\]
The factor \(2G_{st}\), and the covariance normalization in the deleted graph, are both necessary. The expression is not the unnormalized outside current partition function.

The equal-label cases are material rather than removable measure-zero exceptions at the lattice level:

* For \(u=v\notin B\), the repeated-spin identity is
  \(U_4(u,u,s,t)=-2G_{us}G_{ut}\). Rooted switching turns its quotient into the probability that \(u\) belongs to \(C_s\). The complementary event supplies \(K_B(u,u)\).
* For \(u=s\) or \(u=t\), the deleted row vanishes identically. Direct cumulant algebra gives \(D_B(u,v)=G_{uv}\), including \(v=u,s,t\).
* If \(G_{uv}=0\), there is no normalized \(uv\)-source law. Positive-coupling component factorization instead gives \(U_4=0\) and \(K_B(u,v)=0\), because \(s,t\) belong to one component while \(u,v\) belong to different components. This case is now explicit in the main note.

Every zero-extended deleted covariance is PSD. Its average gives \(K_B\succeq0\), hence \(D_B\preceq G\). This does not supply \(D_B\succeq0\): that is the independent Hessian input audited above. Both ingredients are used, so the proof is not circular.

The deterministic-deletion counterexample is correct. For two spins, subtracting a one-vertex covariance from \(G\) gives a matrix of determinant \(-q^2\). There is no Loewner order for an individual deletion. The valid conclusion concerns the specified current-weighted average.

## 3. Source subspace, signed probes, and its disappearing lower bound

At finite couplings, full support of the spin law makes \(G\) strictly positive definite. With \(s\ne t\) and \(G_{st}>0\), one also has \(G_{st}<1\). The inverses in the note are therefore legitimate finite matrices.

The source-column identity \(D_Be_b=Ge_b\) implies
\[
T_B G^{1/2}e_b=G^{1/2}e_b.
\]
Self-adjointness eliminates cross blocks between the fixed source span and its orthogonal complement. Positivity on that complement gives the orthogonal-projection lower bound, whose conjugate is
\[
P_B=G_{\cdot B}G_{BB}^{-1}G_{B\cdot}\preceq D_B.
\]
Equivalently this is the Schur complement of the \(B\times B\) block of \(D_B\). It does not assume that an off-diagonal entrywise inequality implies a matrix inequality.

The diagonal remainder in Eq. (9) is correct:
\[
\frac{ab}{q}-\frac{a^2-2qab+b^2}{1-q^2}
=\frac{(a-qb)(b-qa)}{q(1-q^2)}.
\]
The GKS inequalities confirm its sign. PSD Cauchy–Schwarz justifies the subsequent bounds for arbitrary signed probes.

The stated disappearance of the forced source modes has the correct powers. On a compact support separated from both sources, each source profile is \(O(a^{2\Delta})\), while \(G_{BB}^{-1}\) is uniformly bounded because \(G_{st}\asymp a^{2\Delta}\to0\). Hence \(P_B(u,v)=O(a^{4\Delta})\). For lattice test coefficients \(ca^{3-\Delta}f(au)\), the squared \(\ell^1\) norm is \(O(a^{-2\Delta})\), giving \(P_B(f_a,f_a)=O(a^{2\Delta})\). This lower bound therefore cannot certify a nonzero continuum fourth cumulant.

## 4. Conditional limiting form and density

The continuum section needs distinct types of convergence. Smeared convergence of the two-point forms alone does not, without an additional regularity argument, identify the point values used in the denominator and cumulant subtractions. Require in addition
\[
c^2a^{-2\Delta}G(x_a,y_a)\longrightarrow
S_2(x,y)=|x-y|^{-2\Delta}
\]
for distinct continuum arguments and every admissible rounding, including the frozen source pair. Separated four-point moment convergence then identifies the rescaled cumulant. Uniform upper bounds for the two source profiles, and a positive lower bound for the rescaled source correlation, provide the domination.

Indeed, the collision identity bounds each diagonal by \(Ca^{2\Delta}\) away from the sources. PSD Cauchy–Schwarz therefore gives
\[
\bigl|c^2a^{-2\Delta}D_{B_a}(u,v)\bigr|\le C
\]
on each compact set away from \(B\), including \(u=v\). This uniform bound is stronger near the moving diagonal than an argument using only separated four-point convergence. Piecewise-constant interpolation and dominated convergence give the limiting bilinear form. The Riemann weights are exactly \(a^6\), since
\[
(ca^{3-\Delta})^2D_{B_a}(u,v)
=a^6\bigl[c^2a^{-2\Delta}D_{B_a}(u,v)\bigr].
\]
The finite matrix upper bound then passes to the Riesz quadratic form for compactly supported tests away from \(B\).

The density argument is valid. For a bounded smooth test cut off inside a ball of radius \(\varepsilon\),
\[
\|f_{\varepsilon}\|_{\mathcal H}^2
\le C\int_{|x|,|y|\le C\varepsilon}
|x-y|^{-2\Delta}\,dx\,dy
=O(\varepsilon^{6-2\Delta}).
\]
Here \(2\Delta<3\), so the local singularity is integrable. Two source neighborhoods are handled by the Hilbert triangle inequality. Compactly supported smooth tests themselves are dense in the Riesz completion of Schwartz tests; ordinary large-radius cutoffs converge, for example by a Schwartz envelope and the integrable Riesz singularity. Consequently the bounded positive form extends uniquely to the whole completion and determines a positive contraction.

All these continuum assertions remain conditional. Neither the finite inequality nor its exact checker proves the added pointwise or smeared scaling inputs.

## 5. Möbius convention and equivalence scope

The test transformation is correctly oriented:
\[
(U_Mf)(Mx)=\Omega_M(x)^{\Delta-3}f(x).
\]
After the change of variables \(z=Mx,w=My\), the two Jacobians supply \(\Omega_M(x)^3\Omega_M(y)^3\), while the Riesz kernel supplies \(\Omega_M(x)^{-\Delta}\Omega_M(y)^{-\Delta}\). They cancel the test factors exactly. Compact tests avoiding the pole map to compact tests avoiding the inverse pole. The density argument above and the inverse map yield a unitary extension.

For the defect kernel
\[
d_B(x,y)=-U_4(x,y,s,t)/(2S_2(s,t)),
\]
the source conformal factors cancel and the two remaining factors are those of fields at \(x,y\). Therefore four-point covariance implies
\[
\mathcal D_{MB}(U_Mf,U_Mg)=\mathcal D_B(f,g),
\]
which is precisely the operator identity in Eq. (15).

Conversely, the operator identity gives equality of the locally integrable kernels almost everywhere, hence distributional covariance. To recover the original problem's pointwise separated covariance, the limiting kernels must also be continuous away from coincidences; the target's smoothness requirement would suffice. Without this regularity, the operator identity alone cannot determine values on measure-zero sets. The note must either assume that continuity in this conditional formulation or retain the distributional qualification.

No unbounded infinitesimal generator, OS Hilbert space, or Ward contact is needed for this finite-map equivalence. None is constructed by it.

## 6. Survival of the existing formal obstruction

For the peer tensor, the two source rows of \(G-T_{st}/g\) vanish. The remaining block has diagonal \(1-g\), off-diagonal \(g-t/g\), and size \(n-2\). Its transverse eigenvalue is \(1-2g+t/g>0\). Its constant eigenvalue is
\[
1-g+(n-3)(g-t/g)
=\frac{(1-g)(1+(n-1)g)}{1+g}>0.
\]
The factor \(n-1\) in the numerator is correct. For repeated frozen sources the usual one-coordinate Schur complement gives the upper bound. Thus the full formal family satisfies the additional upper order, and its already proved vanishing coercivity ratio survives. This is an algebraic obstruction to deriving that lower bound from these constraints alone, not a counterexample for the critical lattice model.

## 7. Infinite volume and finite regression scope

For each finite collection of probes and fixed source pair, the entries of \(G,D_B,P_B\) are finite spin moments and ratios with a positive limiting denominator. Taking the prescribed free-box limit first therefore preserves the PSD inequalities. Strict positivity of each fixed spin covariance matrix in the infinite-volume Gibbs state follows from finite energy. There is no infinite-dimensional matrix inverse in this passage. The statement does not assert a limiting law of the deleted random domain.

I inspected the exact checker, including its parity handling for repeated labels, explicit deletion endpoint filter, normalization of the cluster law, and rational Schur-complement PSD routine. Its independent spin/current comparison is a useful finite regression. Repeated labels must be filtered for deletion before parity cancellation; the code does this. Finite examples cannot certify critical scaling or conformal covariance, and the proof does not use them for that purpose.

The remaining mechanism is the conformal source-response intertwining. Positivity, a contraction bound, and the forced finite source modes do not prove that assertion, do not make the continuum defect nonzero, and do not supply the higher-point conformal identities.

## 8. Resolution log

The disconnected-component case has been incorporated and checked. The initial review also requested explicit separated two-point convergence in §4 and a continuity assumption or distributional qualification for the converse from Eq. (15). Both amendments are now present: §4 assumes the separated two-point limit to the same Riesz kernel, assumes continuity of the separated four-point limit, and explicitly distinguishes the integrated equality from its pointwise upgrade. I reread the amended passage. These issues are resolved, and the finite theorem is unaffected.

The author reports that the exact checker passed all 15 source pairs, 360 colliding matrix entries, 180 distinct-label entries, the source/defect/complement/remainder Schur checks, and formal-family parameters \(2\le m\le50\). I inspected the checker as described above rather than rerunning the same finite regression. This does not change the critical or conformal obligations stated in §7.
