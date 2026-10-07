# Two-hub cancellation review

Date: 2026-10-08. Two independent agents reviewed the symbolic calculation in [the obstruction note](two-hub-cancellation-obstruction.md); a replica reviewer separately audited its exact allocation representation. The review passes. This record consolidates their written audits; it does not rely on a new numerical run.

## Tree audit

The reviewers independently checked the forced source-current parity, \(T=Luv\), and \(H=D=0\); every entry in the covariance table; the three-pairing sum \(\sum FF=2Luv(1-u^2)(1-v^2)\); and the added-bond response \(\partial_{J_{zw}}Q_C=2L(u^2+v^2-2u^2v^2)\).

Independent evaluation of the eight shifted-deficit products gives

\[
S_{zw}=2L(u^2+v^2+6u^2v^2),\qquad U_6=16Lu^2v^2.
\]

The resulting ratios exclude the stated universal cancellation estimates, including any positive-power \(g^\theta S\) correction. The covariance expansion has the correct factor \(2\), and its two channels in the tree require incompatible colors at the central vertex. Allocation FKG does not give the missing positive covariance.

The extension with four source leaves also passes: its aggregate formulas acquire the factor \(\rho\), and all edges remain forced odd. Two presentation corrections were incorporated: restricting \(L\mapsto\rho L\) to aggregate formulas, and naming the new central vertex \(o\) to avoid collision with the tangent \(v\).

## Allocation audit

For the unnormalized measure \(\mu_C=G_C\mathbb P^{C,\varnothing}\), a total current \(m\) with \(\partial m=C\) has weight

\[
\mu_C(m)=\frac{2^{k(m)-|V|}w_{2J}(m)}{Z_\varnothing(J)^2}.
\]

The count includes isolated components. Coloring its components independently multiplies each compatible coloring by \(2^{-k(m)}\). Consequently, conditional on the allocation, the color restrictions are independent **single currents at coupling \(2J\)**. The allocation density relative to the ordinary replica law is

\[
G^{A,2J}_{C\cap A}G^{A^c,2J}_{C\cap A^c}.
\]

This is the density for \(\mu_C\); the normalized current law requires division by \(G_C\). The obstruction note uses the correct unnormalized convention.

For the exact terminal partition, its two distinct marked components receive the prescribed opposite colors with probability \(1/4\). Equivalently, there are \(2^{k(m)-2}\) compatible prescribed colorings. Both counts verify

\[
\mu_C(ijz\mid k\ell w)
=4\mathbb E_\nu[h_{ij}^z(A)h_{k\ell}^w(A^c)].
\]

Define a connector with vanishing source partition function through its unnormalized current sum, so no undefined conditional probability is used. Adding an independent sourceless current proves \(h_{ij}^z(A)\le p_{iz}(A)p_{jz}(A)\), with the upper-bound direction stated in the note. There is no universal positive reverse constant: along a pendant hub arm of length \(r\) and fixed coupling \(K\), the ratio is \([\cosh K/(\cosh K+1)]^r\).

## Scope

These are finite ferromagnetic identities and a counterexample to universal estimates. They do not refute a theorem using homogeneous critical cubic geometry, establish a lower bound on the required critical partition mass, or improve the conditional-occupation estimate. The [retained exact checker](../work/two-hub-cancellation-check.py) and [result](../work/two-hub-cancellation-check.json) are supplemental checks of the finite obstruction.
