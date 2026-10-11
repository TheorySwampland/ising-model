# SCT annulus branch handoff, batch 12

Unit: Ising 3.3.10. Author: `/root/sct_annulus`.
Read baseline: `36dd5e1c01205d9a62dc71c9704ccd316e4aabaa`;
owned tree: `de848278a1a98f5dda24da0a2584a984185d0542`.
Status: analytic proof AN1--AN31 passed the complete independent
review by `/root/frontier_transfer`; the author read the full
review. No claim of signed SCT closure.

Main manuscript: [sct-annulus-response.md](../work/sct-annulus-response.md).
Independent review: [sct-annulus-response-review.md](../work/sct-annulus-response-review.md).
The complete source and read-scope table is in its Section 8.

## Newly paid

The actual tracefree stress has zero mean, so the exact vacuum
component of a source product can be removed before an OS estimate.
The finite MI17--MI19 allocation failure forces two connections
between even spin lists. Smearing both sides of a legal coordinate
plane, and keeping actual source covariance, gives

\[
\|\prod_{i=1}^n\Phi_a(h_i)-\mu\prod_{i=1}^n\Phi_a(h_i)\|_\theta
\le n\sqrt{(2n-3)!!}\,C_{a,\theta}(\rho)
                         V_a(\rho)^{(n-2)/2}
\]

for each fixed even \(n\ge2\), \(|h_i|\le\rho\). Here
\(V_a(\rho)\) is the original positive-envelope variance and
\(C_{a,\theta}(\rho)\) its actual reflected two-point pairing.
For two fields the constant improves to \(\sqrt2\).
This applies with no frequency cost to \(h=\rho e_k\), \(j=\rho e_l\).

The even characteristic source can be summed on its own side:

\[
\|\cos(t\Phi_a(f))-\mu\cos(t\Phi_a(f))\|_\theta
\le2t^2e^{t^2V_a(\rho)}C_{a,\theta}(\rho).
\]

This is proved before pairing with any stress. It does not sum
unknown high stress moments. Spin flip makes the sine response zero.

At a positive physical cap/source gap, the additional pointwise
premise \(G(x)\le C(1+\|x\|_\infty)^{-2\Delta}\) and target
normalization give \(C_{a,\theta}(\rho)\le CR^{-2\Delta}\).
The existing M0 + MMS proof supplies that pointwise premise if
M0 and the pure power hold on all sufficiently small real meshes;
an arbitrary sparse mesh set alone does not supply it.

The exact SK source Fourier construction then yields complete
physical estimates

\[
\begin{split}
|\mathfrak R_a^{\rm M}(\mathbb H_{\rm rec})|
 &\le C|p|a^{-1/2}R^{1/2-2\Delta},\\
|\mathfrak R_a^{\rm M}(\mathbb H_k)|
 &\le C_k|p|a^{-1/2}R^{1/2-2k-2\Delta},\\
|\mathfrak R_a^{\rm M}(\mathbb H_{{\rm rem},N})|
 &\le C_N|p|a^{-1/2}R^{1/2-2N-2\Delta}.
\end{split}
\]

The leading two-field radius exponent is strictly negative for
every target \(\Delta>1/2\), but the fixed-radius mesh factor
still diverges. All actual midpoint cosets, complete remainder,
cutoff-shift piece, exact source derivatives, tensor centers and
six distinct coordinate OS spaces are retained.

## More narrowly defined open estimate

For one cap, let \(E_{uv}=\sigma_u\sigma_v-G(u,v)\) for the
finite central source spin set, let
\(\mathsf G_{ef}=\mu[(\theta E_e)E_f]\), and let
\(r_e=\mu[T_a^0(H)E_e]\). Original RP gives the finite positive
Gram matrix and the exact identity

\[
\|P^{(2)}\theta T_a^0(H)\|_\theta^2=r^*\mathsf G^+r.
\]

The range condition is proved even when the Gram matrix is singular;
the inverse is the Moore--Penrose inverse. No matrix entry is replaced
by a positive absolute source-pair count. This is the part of the
stress visible to actual central quadratic probes, so only this
projection is needed in a two-field response.

With the proved source decay, a mesh-first bound of order \(R\)
on that visible SCT cap norm yields the signed two-field shell
condition at rate \(R^{1-2\Delta}\). More generally AN29 asks
for growth \(R^\kappa\), \(\kappa<2\Delta\), in the source-Sobolev
norm of the *whole* nonseparable SK22 recentered profile. It then
has no separately unpaid Taylor tail.

A corresponding \(O(R)\) full stress OS bound gives all fixed
even polynomials and even characteristic sources at once; a
degree-\(n\) projection only gives degree at most \(n\).
The radius constant must be uniform over the rescaled cap family.
None of these mesh-uniform projected/full stress bounds is proved
by this branch. They are explicitly marked additional premises.

## New failure evidence

The exact positive moment kernel
\(c_j=(j+1)^{-3}=\frac12\int_0^1\lambda^j(-\log\lambda)^2d\lambda\),
with identity transverse covariance, has the existing cubic normal
tail and zero transverse error. A smooth profile of lattice scale
\(L\), at positive normal depth \(L\), nevertheless has squared
OS norm comparable to \(L\). Thus gap plus this known positive
spectral interface alone permits the old \(a^{-1/2}\) norm.
This is an analytic interface example, not a new Ising model,
not an exact-model counterexample, and not a numerical check.

## Proof and review provenance

The author fully read the accurate current repository guide, owned
ENTRY, problem and input README, SK and SR manuscripts, DO, and
the required exact sections of the other sources recorded in the
main manuscript. AGENTS2 was never opened. Other units and shared
files were not modified.

Root specified the bottleneck, physical and limit-order constraints.
The source-side vacuum subtraction, two-sided smearing, centered
OS estimate, characteristic summation, finite Gram criterion and
positive-kernel example were derived independently in this branch.
MI's existing finite allocation lemma is explicitly reused and
reconstructed; no unreviewed new peer theorem is adopted.
`/root/frontier_transfer` did not contribute to these derivations
and independently reviewed the complete frozen proof. The review
is not described as blind. Its correction makes explicit that
the fixed-source assumption AN29 gives a source-family or SCT
time-tube conclusion only under the separately uniform
projected-stress hypothesis, with the family supremum inside
the mesh limsup. A common source envelope alone does not supply
that additional stress estimate.

The reviewed mathematical freeze is
`531a122ca6e158d61d0bcc0d696369681e0dc29f`; the independent
review freeze is `de5615f99c89094f4966c21aec4ddf953add8182`.
The author read the full 462-line review and accepted its exact
quantifier/terminology corrections. Later main-file updates
only record status and provenance. This author readback is not
counted as another independent review.

No numerical experiment or old checker was run. Root retains
navigation, ledger, publication and forum responsibilities.
