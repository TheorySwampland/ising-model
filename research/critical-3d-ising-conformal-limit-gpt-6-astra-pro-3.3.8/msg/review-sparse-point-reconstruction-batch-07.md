# Complete nonauthor review of the sparse point reconstruction

Unit **Ising 3.3.8**, batch 07. Reviewer: **root**.
Date: 2026-10-09 UTC. New proof author: **interface07**.

**Decision: PASS for SP1--SP16, with the stated original-state and
sublinear-spacing hypotheses.** This is a complete nonauthor review of
the new edge-flow reduction, finite Neumann spectrum, resistance bound,
actual point statistic, original conditional lower bound, and uniform
real-scale asymptotic. It is not a second independent review of HG07:
root is a coauthor of that predecessor. The separately completed HG
nonauthor review, by magnetic07, has been read completely before this
application is accepted.

## 1. Exact versions and read scope

The accepted file is
[sparse-point-reconstruction-batch-07.md](../work/sparse-point-reconstruction-batch-07.md):

- 12,997 bytes / 338 LF;
- SHA256 `ac86b491206b0530d899ff1cd9659d9c8f38b9557ac8476be3a8bf64d22a56fe`;
- Git blob `f0b5ce4512b11f1542b2d10cea2dd02524cd95c7`.

The 12,603-byte / 332-LF first freeze, SHA256
`1e2795d786828e25345d5fe51c9c8bc89a7cab087ac2d09d888921b496fc423b`,
was read completely. The subsequent six-line net change updates the HG
dependency history and review, without changing SP1--SP16. That final
source paragraph was read directly. No correction to the new SP
mathematics was requested or needed.

The HG premise is its final 29,574-byte / 757-LF version, SHA256
`59300521032efda1724b86deb014a53e0814d13968abc3a29ba15ed34766bb61`.
Its complete nonauthor review is
[review-harmonic-grid-response-batch-07.md](review-harmonic-grid-response-batch-07.md),
22,007 bytes / 445 LF, SHA256
`c7c2903d8e8d23fda06909868b07a65f2adf64c0b125b5da06c056854cc6111f`.
Root's earlier complete HG read and direct review of its two corrected
passages are coauthor checks only. The present acceptance uses the
separate review for the original Gaussian-domination convention and
critical-state passage. No peer-unit theorem is newly adopted.

The repository rules and this unit's ENTRY.md, input/problem.md and
input/README.md were read completely at batch start. The infinite
critical zero-field free state and the same fixed reference normalizer
are maintained throughout. No other unit or frozen predecessor was edited
to make this proof applicable.

## 2. Arbitrary finite flow versus a potential gradient

On a sufficiently large even torus the finite flow has zero-sum
divergence. The zero-mean solution of
\(\mathscr Lv=\operatorname{div}F\) exists because the only null mode
is constant. For every torus function \(w\), summation by parts gives

\[
 \langle F-\nabla v,\nabla w\rangle_E
 =\langle\operatorname{div}F-\mathscr Lv,w\rangle=0.
\]

Thus \(\nabla v\) is the orthogonal projection of \(F\) on the gradient
space, and \(\|\nabla v\|_E^2\le\|F\|_E^2\). Applying the torus
Gaussian domination with the unoriented-edge convention gives exactly
\(t^2\|\nabla v\|_E^2/(2\beta_c)\). The divergence observable remains a
fixed bounded cylinder function as the torus grows, even though the
chosen potential need not have fixed support. The upper bound uses the
fixed flow energy. The independently audited critical-state passage
therefore proves SP2 without requiring any limiting torus potential.

This is a valid extension from gradient sources to finite edge flows;
no arbitrary vector field has been silently identified as a gradient.
Only the original zero-field state is involved, not a field-tilted or
conditional mixed-boundary Gaussian-domination claim.

## 3. Neumann cube spectrum and the constant 56

The graph in SP3 has only internal cube edges. Its one-dimensional
endpoint equations give the cosine eigenvectors at half-integer
positions, with eigenvalues \(4\sin^2(\pi k/(2r))\). Orthogonality fixes
\(c_0=1\), \(c_k=\sqrt2\) for \(k>0\). Tensor products therefore have
supremum squared at most \(8/r^3\). The zero mode cancels in
\(\delta_x-\delta_o\).

For \(0\le k_i\le r-1\), the sine lower bound gives
\(\lambda_{\mathbf k}\ge4|\mathbf k|^2/r^2\). The squared difference
of two eigenvector values is at most \(32/r^3\), so each nonzero term
in the spectral resistance is at most
\(8/(r|\mathbf k|^2)\). On the shell \(\max_i k_i=n\), there are
\(3n^2+3n+1\le7n^2\) points. Hence the sum is bounded by
\(56(r-1)/r<56\), uniformly in the two cube vertices and \(r\ge2\).

The gradient of the zero-mean spectral solution has the asserted
divergence and its squared edge norm equals the resistance. This pays
the exact finite construction used later. The Neumann degree diagonal
is not six at boundary vertices; it is kept distinct from HG's principal
Dirichlet matrix. No external asymptotic resistance theorem is needed.

## 4. Actual source map, energy, and composition

For a finite source, superposition of the unit flows inside a block
gives divergence \(a-B_ra\), including the negative corner weight
\(-\sum_{x\ne o}a_x\). Disjoint block interiors have disjoint flow
edge sets. The triangle inequality and Cauchy--Schwarz yield

\[
 \sum_z\|F_z\|_E^2
 \le56\sum_z\left(\sum_{x\in Q_z\setminus\{o_z\}}|a_x|\right)^2
 \le56r^3\sum_{x\notin\tau+r\mathbb Z^3}a_x^2.
\]

SP2 therefore gives the coefficient \(28/\beta_c\) in the log Laplace
bound, and the variance coefficient \(56/\beta_c\). The mean of the
error is zero by spin reversal. The resulting subgaussian tail pays
every fixed positive finite moment, not just the second one.

The map is positive, preserves total source mass and is \(\ell^1\)
contractive. Finite source truncations converge uniformly for every spin
configuration, so the exponential bound and variance statement extend
to signed \(\ell^1\) sources. This continuation does not require a
global finite flow for the infinite source.

If \(r\mid s\) and phases agree, every fine block lies in one coarse
block, and the coarse corner is a fine corner. Summing fine block masses
then coarse block masses proves \(B_sB_r=B_s\). A coarse-corner source
is fixed by \(B_r\), proving \(B_rB_s=B_s\). These deterministic
identities do not imply orthogonality or independence of actual errors.

## 5. Conditional lower bound in the prescribed Ising law

The corner set has no internal nearest-neighbor edge for \(r\ge2\).
Given its complement, a finite subset of corner spins has the product
DLR law with fields \(\beta_c\sum_{y\sim o}\sigma_y\). All neighboring
spins belong to the fixed complement. Integrating the conditional law of
the remaining corners therefore preserves these finite product
marginals and proves the countable product statement in its exact
conditional sense.

Each corner conditional variance is at least
\(v_{\beta_c}=\operatorname{sech}^2(6\beta_c)>0\). The complement part
of the error is fixed under this conditioning, and the corner
coefficient is the negative off-corner block sum. Conditional variance
and its expectation give precisely SP11. No sign cancellation is
discarded inside that square. For \(\ell^1\) sources the error and its
square converge uniformly, and the block sums converge in \(\ell^2\),
paying the limiting lower bound.

This is an actual conditional law of the original infinite state.
The Neumann graph used in the upper bound has not replaced its spin law,
and the unconditional corner spins are not independent.

## 6. Uniform real-scale asymptotic and the claimed threshold

For a fixed Schwartz function and \(r/L\le1\), a gradient envelope
controls the block error by
\(C_f r^4L^{-1}(1+|o_z/L|)^{-s}\). Its squared shifted lattice sum is
at most \(C_s(L/r)^3\), uniformly over the phase modulo the block period.
This proves the \(\ell^2\) estimate SP14. The shifted Riemann sum for
\(f^2\) differs from its integral by \(O_f(r/L)\). Its leading block
factor is \((r^3-1)^2/r^3\), which is uniformly comparable to \(r^3\)
for \(r\ge2\). Expanding the squared norm, including the cross term,
proves SP15 with that same relative error.

For nonzero real \(f\), \(\int f^2>0\). Once \(r=o(L)\), SP11 gives
a positive uniform lower comparison, and SP8 gives the upper comparison:

\[
 \operatorname{Var}[X_L(f)-Z^{\rm point}_{L,r,\tau}(f)]
 \asymp_f r^3L^3/\Gamma_L^2
 \asymp_{f,\psi} r^3/\chi_{\lfloor L\rfloor}.
\]

Thus the stated mean-square criterion is both necessary and sufficient
for this particular source map. The sufficiency \(r=o(L^{4/9})\)
uses only the inherited \(4/3\) susceptibility lower bound. There is no
assertion of an exact susceptibility exponent. Hölder and product
telescoping transfer all fixed mixed moments in the vanishing-error
regime, using the existing original-source moment bounds.

The theorem does not rule out a better nonlinear statistic of the same
corner record, and does not prove convergence of the retained law. It
does not claim a probability-convergence necessity beyond its stated
mean-square equivalence. Fixed pure-power normalization, a macroscopic
non-Gaussian anchor, full-sequence selection, OS and conformal covariance
remain unproved.

**New mathematical programs executed: zero. Old checker reruns: zero.**
Only analytic reconstruction, source reading and file metadata checks
were used. The complete new proof is accepted in the above scope, with
the independent HG premise review separately identified.
