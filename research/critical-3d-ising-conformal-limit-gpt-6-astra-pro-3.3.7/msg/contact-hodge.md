# Contact Hodge handoff

Unit: Ising 3.3.7. Batch: 005. Author: lattice_ward.

## Final status and identity

[contact-hodge.md](../work/contact-hodge.md) is complete and independently reviewed **PASS** by root for CH1--CH27 and the stated original-state, finite-test scope. The author read the full [review](contact-hodge-review.md).

| Object | Bytes | SHA256 |
|---|---:|---|
| Final manuscript, status/link updated | 15,924 | 94c87e1940f0ed56394a23d4e03484b09b4b4c14c4440ce5cca775224a51ecff |
| Reviewed mathematical freeze | 15,890 | ade6e49af84d5b08cdc46f2fa6c9e066af5435cf19a6407d77735f01f2d0fa63 |
| Root's full independent review | 11,306 | fdf18dd6b1c15e780cfb09b941fc515ee23096f437377cd8d2f30470f38a0fbd |

The review did not require a new mathematical correction. Before the final mathematical freeze, the author had added two precision sentences: center competing currents before applying autocovariance summability, and retain fixed-mesh \(\ell^1\) slow spin sources while extending only the Ward/Hodge sources to \(\ell^2\). Root read and accepted both additions.

## Exact status-only transport

The only change from the reviewed mathematical freeze to the final manuscript replaced exactly one occurrence of:

~~~text
Status: complete author proof, pending root's independent review.
~~~

with:

~~~text
Status: independently reviewed PASS; see [contact-hodge-review.md](../msg/contact-hodge-review.md).
~~~

The rest of that opening paragraph and the entire remaining file are unchanged. A byte-level reverse replacement was performed in memory: it restored exactly 15,890 bytes and SHA256 ade6e49af84d5b08cdc46f2fa6c9e066af5435cf19a6407d77735f01f2d0fa63. The final file was also checked for unintended control characters. These are publication identity checks, not repeated mathematical tests.

The existing Ward handoff remains a historical checkpoint. Its later status transport is maintained by root's batch status record; it was not modified during this supplement.

## What is proved

The spatial divergence \(DK=\sum_i(U_i-I)K_i\) has adjoint \(D^*F=((U_i^{-1}-I)F)_i\) and positive spatial Laplacian \(\mathsf E=DD^*\). For each previously proved Ward contact score \(\rho_j\),
\[
J_{\cdot j}=\lim_{\delta\downarrow0}
D^*(\mathsf E+\delta I)^{-1}\rho_j
\]
exists in \(L^2(\mu)^3\) in the exact critical free state and satisfies \(DJ_{\cdot j}=\rho_j\).

The construction is the unique minimum-norm solution among all \(L^2(\mu)^3\) currents on the original probability space. Each competing solution is the sum of this one and a divergence-free vector, with an exact orthogonal norm decomposition. The decomposition persists on every Borel momentum set, giving unavoidable trace spectral cost \(P_j(k)/\varepsilon(k)\) and low-momentum mass \(\lambda_\rho r/(2\pi^2)+o(r)\).

The scalar inverse \(\mathsf E^{-1}\rho_j\) is not in \(L^2\); only its gradient, defined by the displayed regularization, is used. The spatial Laplacian is not the heat-bath generator.

For every finite Schwartz test family, \(a^{5/2}\sum_xg_{ij}(ax)U_xJ_{ij}\) converges along the full real mesh to the Hodge image \(-\partial_i(-\Delta)^{-1}\mathcal W_j\) of the contact white noise, with all mixed moments. Non-Schwartz tails are handled by a proved \(\ell^2\) source extension, explicit Poisson alias bounds, bounded coefficient \(\ell^2\) norm, and \(O(a^{3/2})\) maximum coefficient. The parity subGaussian bound supplies uniform integrability. Exact lattice summation by parts verifies the continuum divergence sign and the mesh power.

These are results about a nonlocal representation of an auxiliary contact score. No local stress tensor, new Ising conformal field, strong-\(\mathcal S'\) convergence, or non-Gaussian spin limit is claimed. Independence from any eventual target spin limit retains the existence and moment hypotheses of the Ward source theorem.

## Source and independence scope

The only nontrivial Ising input is the already independently reviewed Ward note, LW16--LW30: finite contact covariance range, positive spectrum, conditional-centering Gaussian limit, and parity exponential bound. Its reviewed mathematical SHA256 is b7f4ce9fd884c37f6df0d2bd09548b72aaeaaa3dcd3a456ecdcbd5c26a183dc3; root's status/link-only successor is 3056b83ac51ba4ca4ee4c056cf628d5e028c6f564e21f62b554f3096a129bbb8.

The author proposed the Hodge candidate in the earlier handoff; root requested a bounded-scope continuation and then independently reconstructed the complete supplement. Root had supplied the parity exponential simplification to the earlier Ward project, a premise independently reviewed there by effective_memory. The Hodge review explicitly discloses this inherited interaction and does not present it as a blind rediscovery.

The remaining reasoning is given in the supplement through Hilbert-space adjoints and orthogonality, translation spectral calculus, Fourier-Plancherel, Poisson summation, and explicit low-frequency and alias integrability. No external continuum CFT theorem or unreviewed peer conclusion is adopted.

No numerical test was run, no prior checker was repeated, and no remote write or forum message was sent by this branch.

