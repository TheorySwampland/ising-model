# Review of the covariance-Wick Hessian argument

Date: 2026-10-06. Independent mathematical audit of [wick-hessian-control.md](wick-hessian-control.md), with emphasis on the new pair-diagonal theorem (P1)–(P23) and Gaussian moment consequence (G1)–(G5). The matched likelihood, output log-Sobolev, and backward-OU results in [matched-sobolev-audit.md](matched-sobolev-audit.md) and [matched-reference.md](matched-reference.md) are inherited inputs; this review does not re-prove those entire dependencies. No numerical enumeration or commit was made.

**Verdict: pass.** The native likelihood-Hessian argument proves uniform pair-diagonal integrability at every fixed unmarked covariance-Wick degree for \(1<p<4/3\). The stated Gaussian positive-envelope moment hypothesis then gives strong spatial \(L^2\) convergence to zero of every fixed nonconstant unmarked coefficient. The finite-cell normalization, derivative transforms, score entropy estimate, coefficient extraction, and recovery of the physical pair indices are consistent. The note correctly keeps the full marked-source conclusion separate.

## Physical normalization

Each full cell has measure \(a^2\), and \(e_i=a^{-1}\mathbf1_{Q_{a,i}}\) is an orthonormal coordinate vector in \(L^2(D)\). Consequently:

* A matrix \(A\) has step-kernel value \(a^{-2}A_{ij}\).
* A coordinate vector \(v\) has step-function value \(a^{-1}v_i\).
* An \(N\)-tensor has step-kernel value \(a^{-N}T_{i_1\ldots i_N}\).
* Matrix products become integral kernel compositions, and all the corresponding Euclidean and spatial Hilbert norms agree.

Zero extension outside the observed union preserves these statements. In particular, the bounded diagonal of the cubic composition means

\[
(K^3)_{ii}=a^2 k^{(3)}(z,z)\le Ca^2
\quad(z\in Q_{a,i}),
\]

rather than a bound of order one on each coordinate. This factor is essential to the score entropy step. The proof retains full diagonal cells and does not discard repeated lattice labels.

For the natural readout, \(X_i/a=\sqrt\alpha\,c\,a^{-\Delta}\sigma_i\), so the tensor step kernel has exactly the factor \(\alpha^{N/2}\) asserted before (G1). No extra plane-cell factor remains.

## Native score cancellation

For \(R=I+K\), write \(B=KR^{-1}\), \(H=K^2R^{-1}\), and \(s=m-BY\). Direct differentiation of the physical-coordinate likelihood gives

\[
\nabla_y s=D-B=H-F,\qquad F=K-D,
\]

while projection on the full record versus its linear span gives

\[
\mathbb E ss^{\mathsf T}=M-H\succeq0.
\]

The native entrywise estimate \(M\le K^2\) therefore yields

\[
\mathbb E s_i^2
\le(K^2-H)_{ii}
=(K^3R^{-1})_{ii}
\le(K^3)_{ii}.
\]

This local cancellation is stronger than bounding \(m_i\) and the linear predictor separately. The row derivative estimate also checks:

\[
\sum_j\mathbb E F_{ij}^2
\le\sum_jK_{ij}(K^2)_{ij}=(K^3)_{ii},
\]
\[
\mathbb E\|\nabla_y s_i\|^2
\le2(K^3)_{ii}+2(H^2)_{ii}
\le2(1+\kappa)(K^3)_{ii}.
\]

Here \(H^2=K^4R^{-2}\preceq\kappa K^3\) follows from scalar functional calculus. No entrywise posterior bound is promoted to a Loewner comparison with \(K\). The separate bound \(\|D\|\le\kappa\) follows legitimately from \(D\succeq0\), entrywise nonnegativity, and testing against coordinatewise absolute values.

## Pair control of the covariance and score terms

The two-dimensional convolution estimate gives \(k^{(2)}(z,w)\le C(|z-w|+a)^{2-2p}\). The cubic diagonal is bounded by the triangle integral, which is finite because \(p<4/3\). After the exact kernel normalization, (P3) consequently gives

\[
\mathbb E\int_{|z-w|\le\varepsilon}|F^{\rm ker}(z,w)|^2\,dz\,dw
\le C\varepsilon^{4-3p}.
\]

For \(H\), the decomposition \(H=K^2-L\), \(0\preceq L=K^3R^{-1}\preceq K^3\), is important. Positive-matrix Cauchy–Schwarz bounds \(|L_{ij}|\le Ca^2\), so \(L^{\rm ker}\) is uniformly bounded. This proves the stated pair integrability of \(H^{\rm ker}\) without asserting the generally unjustified entrywise inequality \(H\le K^2\).

The score term requires more than its second-moment intensity. With \(\mathsf s=s_i/a\) on each cell, the preceding row estimates give uniformly bounded \(\mathbb E|\mathsf s|^2\) and \(\mathbb E|\nabla_y\mathsf s|^2\). The true-output log-Sobolev inequality thus bounds \(\operatorname{Ent}_P(\mathsf s^2)\). Since \(x\log x\ge-e^{-1}\), this proves

\[
\mathbb E\int_D|\mathsf s|^2\log^+|\mathsf s|^2\le C,
\]

and hence uniform smallness of its spatial amplitude tail. The norm estimate in (P14) is correct: after truncation at amplitude \(A\), the low part contributes at most \(CA^2\varepsilon\) to the pair Hilbert norm, and the rest is bounded by \(\sqrt2\|\mathsf s\|_2\|\mathsf s\mathbf1_{|\mathsf s|>A}\|_2\).

Finally \(s\) is \(2\kappa\)-Lipschitz as a map of the physical output, and \(\mathbb E|s|^2\le\operatorname{tr}K^3\). Output concentration supplies every fixed norm moment uniformly in the mesh. Interpolation therefore upgrades the pair norm's \(L^1(P)\) smallness to \(L^2(P)\). This verifies the substantive score-outer-product step (P11)–(P16); it does not rely on second moments alone.

## Hessian and Hermite coefficient

The physical Hessian is exactly

\[
\nabla_y^2h=h[H-F+s\otimes s].
\]

The bracket's pair-localized Hilbert norm tends uniformly to zero in \(L^2(P)\). For \(1<r<2q/(q+1)\), the change of measure and Hölder exponents in (P19) are correct:

\[
\mathbb E_Q\|h\mathcal A\|^r
\le(\mathbb E_P\|\mathcal A\|^2)^{r/2}
(\mathbb E_Q h^{r/(2-r)})^{(2-r)/2}.
\]

Thus the physical Hessian has the required localized \(L^r\) smallness under the matched Gaussian reference.

Let \(\widehat h(z)=h(R^{1/2}z)\). Its degree-\(N\) coefficient is \((R^{-1/2})^{\otimes N}\mathcal T_N\). Each physical \(y\)-derivative contributes another \(R^{-1/2}\) on its derivative index. The degree-\(N-2\) coefficient of the physical Hessian is therefore precisely

\[
B_N=(R^{-1})^{\otimes2}\otimes
(R^{-1/2})^{\otimes(N-2)}\mathcal T_N.
\]

The two derivative legs are \(R^{-1}\), not \(R^{-1/2}\). The expansion uses denominator \((N-2)!\), giving the factor \(1/(N-2)!\) in the squared Hermite norm in (P21).

The vector-valued fixed-chaos argument is dimension independent. For any spatial Hilbert-valued function \(\Psi\), Jensen gives \(\|P_\rho\Psi\|\le P_\rho\|\Psi\|\); scalar Gaussian hypercontractivity then maps \(L^r\) to \(L^2\) for \(\rho\le\sqrt{r-1}\). Orthogonality isolates the chosen degree. The first-pair cutoff is a deterministic contraction on the spatial Hilbert space, so it commutes with both Gaussian smoothing and coefficient extraction. Its possible variation within cell pairs creates no normalization problem.

## Recovery of the physical pair

Undoing the last \(N-2\) whitening factors costs only their bounded operator norms and commutes with the first-pair cutoff. This produces the tensor \(C_N\) in the note. Its global norm is uniformly bounded by the already established fixed-degree coefficient bound.

Recovering the first two indices requires the actual expansion

\[
\mathcal T_N=(I+K)_1(I+K)_2C_N.
\]

Every correction has \(K\) in at least one of these slots. The envelope belongs locally to \(L^{4/3}(\mathbb R^2)\) for \(p<3/2\), so Young's inequality gives \(K:L^2\to L^4\) uniformly. The estimate also holds for Hilbert-valued functions, by the nonnegative kernel and the norm triangle inequality.

For fixed \(z_2\), regard all remaining tensor coordinates as one Hilbert space. Hölder on the ball of area \(O(\varepsilon^2)\) gives

\[
\int_{|z_1-z_2|\le\varepsilon}
\|K_1A(z_1,z_2,\cdot)\|^2\,dz_1
\le C\varepsilon\|A(\cdot,z_2,\cdot)\|_2^2.
\]

Integration over \(z_2\) proves (P23). A second \(K\) costs at most \(\kappa\). Thus the correction norms are \(O(\varepsilon^{1/2})\), while the uncorrected \(C_N\) term is already small. This closes the physical pair theorem without assuming a spatial modulus for the posterior itself.

## Gaussian moment consequence

The raw Gaussian moment bound (G1) is valid with repeated labels. For distinct labels, switching gives the recursive upper bound

\[
\left\langle\prod_{\ell\in A}\sigma_\ell\right\rangle
\le\sum_{j\in A\setminus\{i\}}G(i,j)
\left\langle\prod_{\ell\in A\setminus\{i,j\}}\sigma_\ell\right\rangle:
\]

the component of the chosen source in a sourced-plus-sourceless current pair contains another source, so the sum of the corresponding connection indicators is at least one. Iteration gives the Wick pairing sum. A repeated physical label can instead be paired with its identical occurrence, using \(\sigma_i^2=G(i,i)=1\); induction again gives the bound. Nonnegative readout amplitudes preserve it.

The positive-envelope Gaussian moment hypothesis makes the weighted integral of \(W_{a,2m}-S_{a,2m}\) tend to zero. Since this difference is pointwise nonnegative and the envelope is at least one on the observed patch, it dominates the desired \(L^1\) norm there. This includes every repeated-site cell.

The partial-matching expansion (G3) has the correct signs and multiplicities. Replacing all moments by Gaussian Wick sums makes it vanish for every positive degree. Each matching covariance factor depends on variables disjoint from its remaining moment defect. Fubini and the bounded \(L^1\) covariance envelope therefore prove (G4) globally; no alternating sign theorem for all higher Ursell functions is needed.

On the complement of all pair neighborhoods, the raw Wick bound makes the tensor uniformly bounded. Its \(L^1\) convergence then gives \(L^2\) convergence there. On the pair neighborhoods, the finite union of (P1) controls the remaining mass. This verifies (G5) for every fixed degree. Constants may depend on that degree; no bound uniform over degrees is used before invoking the inherited OU bridge.

## Scope

The unmarked pair theorem itself needs the actual diagonal Ising channel, covariance envelope, matched likelihood bound, and output log-Sobolev inequality. Strong tensor convergence additionally needs the stated Gaussian positive-envelope moment hypothesis. The theorem does not derive that Gaussian hypothesis from the envelope.

The earlier [kernel obstruction](posterior-kernel-compactness.md) does not contradict this argument: it omits the Gaussian-channel score and Hessian identities that are used here, and its final snapshots are incompatible with that channel. Its bounded covariance moments alone would not justify the entropy step above.

The marked statement inherited from the local amplitude argument remains a triple-collision estimate. A marked Hessian contains additional posterior source cumulants, so full marked control or a source posterior conclusion is not automatic. The final note explicitly preserves that limitation. No substantive correction to the reviewed unmarked proof is required.
