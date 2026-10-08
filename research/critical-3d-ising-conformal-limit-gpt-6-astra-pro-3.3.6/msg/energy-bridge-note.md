# Energy bridge handoff

Unit: Ising 3.3.6. Research date: 2026-10-09. Author: the energy_bridge branch. No remote commit or forum write was performed by this branch.

## Adopted question

The branch read the repository guide and this unit's ENTRY, full problem, and input README, then used the frozen Defect Ultra point 11f4cb071a9f4fc96087f31676fd34b64c152979. The physical energy record makes the original vacuum-conditional source lift reconstructible, but the source amplitude still carries a parameter-dependent scalar kernel. The investigated bridge was whether the finer energy record supplies source positivity or a usable source-amplitude continuity estimate.

## Result

The complete new derivation is [energy-bridge.md](../work/energy-bridge.md).

* A six-vertex free induced cubic tree with four distinct leaf sources and one source-excluding cooling edge has a strictly negative conditional source insertion on the zero physical-energy fiber. Complete parity is fixed to plus, and the conditional insertion divided by its positive leaf factor is \(1,-1/3,1\) on energies \(-4,0,4\). Its unnormalized source amplitude has \(\partial_u^2\log a_u=-8\operatorname{csch}^2(2(J-u))<0\), so it is not a positive energy Laplace transform. An affine energy centering does not fix the curvature.

* Extending the central edge to \(N\) edges gives an exact factorization of the original positive source lift. The central four-replica bonds are independent vacuum bonds conditioned to have parity plus. The complete source parity law is constant under central cooling. At cooling \(u\), the two complete-source KL divergences are each at most \(8Nu^2\), and total variation is at most \(2u\sqrt N\).

* The physical fourth deficit is \(D_N(u)=2At_K^{4L}t_{J-u}^{2N}\). Its standard same-side pair normalization is unchanged by cooling, so \(\delta_N(u)=D_N(u)/(2C_{12}C_{34})=t_{J-u}^{2N}\). With \(u_N=\lambda\log N/N\), both KL divergences tend to zero while both relative amplitudes equal \(N^{-4\lambda/\sinh(2J)}(1+o(1))\). Exact parity-plus-energy reconstruction still holds at every parameter.

This is a boundary for transferring normalized-law reconstruction or closeness directly to the physical relative amplitude. The scalar amplitude is fixed by the original observable; it was not adjusted to create the example.

## Scope

The model is an actual finite free induced subgraph of \(\mathbb Z^3\), with maximum degree three and positive couplings. All arms can have length \(L=N\), putting the four sources at mutual distance of order \(N\). Set \(K=J=\beta_c\) and retain \(J-u\in[\beta_c/2,\beta_c]\). The window avoids all source vertices.

The graph has missing ambient bonds, uses four point sources, and has a one-dimensional central window. Its window separates two sources from two sources, whereas the original collar separates source 1 from the other three; the doubled central character uses this distinction. Its critical source entropy is \(\Theta(N)\): in particular it is at least \(N\log[2/(1+\tanh^4J)]\). It does not satisfy the original full-lattice source ceiling \(O(\log R)\). No statement in the note disproves the prescribed homogeneous infinite critical CFT limit, or excludes a stronger bridge using that logarithmic ceiling and genuine three-dimensional geometry.

The negative physical-energy fiber does not apply to positive current-multiplicity or Gram-feature counting laws. Those measures use different observables and normalizers. Any such continuation should retain and estimate its actual vacuum compensation, rather than infer a result from the coordinate change alone.

## Proof and check

The dedicated [exact check](../check/energy_bridge_exact.py) was run successfully with

    uv run --no-project python check/energy_bridge_exact.py

It enumerated 1,048,576 original four-replica bond configurations, verified the full positive source kernel in all 32 edge-parity sectors with inhomogeneous rational tangents, checked every Laurent coefficient of the fixed-energy insertion, and independently transferred all 510 parity strings of central lengths 1 through 8. All arithmetic in those comparisons is integral or rational.

The program evaluates the two-clock insertion from the original physical spins; it does not use the derived parity-source factorization to compute the checked numerator. The root-spin fixation removes a global replica-flip redundancy. The KL and large-\(N\) estimates are analytic consequences of the exact full-law factorization, not numerical extrapolations.

These are development checks. The root assigned endpoint_bridge, which did not participate in development, to review the actual full manuscript and the normalizers. The reviewer reconstructed the source factorization, conditional sign, KL estimates, and unchanged pair denominator, and requested two clarifications: the derivative in (21) must be explicitly local to one central edge, and the two-versus-two cut must be distinguished from the original one-versus-three collar. Both were incorporated in the source and this handoff. The completed [independent reviewer record](energy-bridge-review.md) passes the revised manuscript; the reviewer checked the actual corrective text. The later status/link change is metadata only.

## Frozen source identity

The following fetched blob identities provide exact provenance; all paths are under the frozen predecessor's work directory.

| Filename | Blob SHA |
| --- | --- |
| charged-cut-parity-response.md | 461854da321b58d97acbca16f5339ae203405d81 |
| parity-source-information-transfer.md | aa3203598d1bae3999cd694da1b31505a428bde9 |
| parity-energy-record-reconstruction.md | 5f6bef3767a79d401bb44227b695e7bfc3b5787a |
| parity-local-score.md | a168708089fc4608bc7168e9cf3bc5ed582c43ca |
| retained-cost-compensation.md | 70952765d62c67876b599fbda6332fd898fb8847 |
| fourth-monotone-response.md | 1a7da91079bf437c784ca7b49bab4c0000e4d5a6 |

Only the law identification and frozen theorem scopes are imported. The tree identities, negative conditional fiber, chain factorization, probability-distance estimates, and fixed-denominator amplitude separation were derived in this branch.

## Failed implication retained

The initial possibility was:

\[
\hbox{exact parity-plus-energy recovery}
\quad\Longrightarrow\quad
\hbox{positive source energy representation or relative-amplitude stability}.
\]

Equations (12)–(15) and (18)–(20) of the main note refute the respective conclusions on the stated finite induced-cubic class. Adding another unestimated source score to that implication would merely restate the gap. The useful continuation is a quantitative estimate that invokes the original logarithmic source entropy, source distribution, and full three-dimensional model in an essential way.

