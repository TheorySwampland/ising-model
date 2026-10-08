# Independent review of the full-plane Hilbert endpoint interface

Research date: 2026-10-08. This is a nonparticipating post-freeze review of the complete [full-plane Hilbert endpoint interface](full-plane-hilbert-endpoint-interface.md), equations (1)–(23), its hypothesis table, all vacancy-interface displays, and its final scope conclusions. The reviewed source has SHA-256 `2682b84ae7071e68bf11ca284f63ffeade11b92c1263c24176dc3494477bc13d`. The reviewer did not participate in developing this manuscript.

**Verdict: pass.** The new envelope and normalizer calculations are correct. The deletion-density identities use the proper physical operations and reference measures. The peer theorem summaries accurately retain their model, target, observation, coupling, and limit-order hypotheses. No mathematical correction is required.

Both cited peer manuscripts were read in full, read-only, with their necessary proof interfaces inspected. The Hilbert manuscript has 650 lines and SHA-256 `ff5d1f92f64200457b0783b7a55af4c90febec2d8f80ce6265eec86fa08d6f04`; the vacancy manuscript has SHA-256 `4076ec612f786f57abfbfe4570974b95aa140e0e7d78e7a854bdc007fe9061ca`. These match the source note. The actual straight-geometry definition and the finite conditional-color/trace-partition interface were also read in the linked local canonical files. Their upstream accepted proofs, published-source audits, peer reviews, and numerical checks were not rerun.

## Hilbert theorem interface

The peer's IHR1–4 and IHR14–17 use the original homogeneous zero-field ferromagnet and a nonnegative linear spin target. The finite signed-field expansion retains nonnegative pair couplings. Its coefficients \(W_{xy}(C)\) preserve physical labels, and IHR3 expressly provides entrywise positivity without asserting a positive-semidefinite coefficient matrix. Thus the source correctly excludes an arbitrary signed or nonlinear target substitution into that expansion.

The complete microscopic plane is indeed the peer's observation. IHR22 constructs uniform half-space kernels using a monotone heat-bath coupling for ferromagnetic pair interactions, with arbitrary pin-induced signed fields handled by the stated field comparison. IHR23 then identifies the original state's conditional product on the two reflected halves. The source's coordinate permutation preserves this plane observation. It correctly separates signed external fields in this argument from signed pair couplings in the defect model.

The likelihood coordinates in IHR25a are conditional expectations of the local deletion factors IHR5. IHR31a retains their weighted variance contribution separately from the reflected target covariance. IHR27–29 use nonnegative Walsh coefficients and zero-field GKS in the reflected tail argument. IHR31–38 prove completeness and the compensator for a fixed target and fixed summable precision profile; the full-plane zero residual requires positivity at every plane site. IHR38 explicitly leaves the target and likelihood gains separate.

For real targets, IHR39 requires a positive summable linear envelope with both \(Z+F\) and \(Z-F\) increasing. IHR40 concerns the specified complete Gaussian record, with its original independent noises and calibrated precision. IHR41 verifies admissibility at each fixed scale. IHR42? explicitly leaves the scale-first recovery open and lists the source-dependent paths, component tails, half-box constants, target norm, and total precision that lack uniform control. Every row of the source's hypothesis table agrees with these actual statements and proof interfaces.

## Actual twist and finite reflected transfer

Equation (1) agrees with the linked straight-geometry definition. On the displayed plaquette, the edge at \(x=1\) crossing from \(y=0\) to \(y=1\) is negative; its parallel edge at \(x=0\) and the two remaining edges are positive. The plaquette product is therefore \(-1\) at every integer height. Under a spin gauge, each vertex factor appears twice around that plaquette, proving (2). The infinite straight-twist background cannot thereby become an all-positive pair model. A finite row change leaves infinitely many such plaquettes unchanged.

The distinction between a bounded tilt of \(\mu_0\) and a bounded tilt of \(\mu_+\) is correctly maintained. No absolute-continuity assertion between those two full infinite states is made.

For (3)–(4), condition on the complete plane under \(\mu_+\). The peer's product kernel makes the two bounded reflected half factors independent with the same conditional mean \(u\); the factor \(e^{A_0}\) is already fixed. Their conditional product is exactly \(e^{A_0}u^2\), with normalization \(P_+(e^{A_0}u^2)\). The same factorization of the tilted half kernels follows by multiplying and separately normalizing each positive factor. This is a valid finite reflected transfer at the homogeneous baseline; it does not transfer the positive-current Hilbert expansion to a signed law or identify the infinite straight-twist baseline with that perturbation class.

## Deletion density and moment order

For finite \(C\subset D\), the incident-edge sets of \(C\) and \(\theta C\) are disjoint: a common incident edge would have to join the two open halves, which nearest-neighbor geometry excludes. Each deletion factor counts an edge once. This proves the product identity (5), including edges that connect one half to the plane.

The tower property gives \(P_+u_C=a_C\). The actual conditional product and reflection, equivalently IHR25a, give \(P_+u_C^2=b_C\). The bounded local factors are strictly positive, so all normalizers in (6)–(9) are valid for the fixed set.

The one-half tilt therefore has projected density \(u_C/a_C\), whereas the paired tilt has projected density \(u_C^2/b_C\). Direct substitution yields

\[
P_+\left(\frac{u_C}{a_C}\right)^2=\frac{b_C}{a_C^2},
\qquad
\operatorname{Aff}(Q_C^{\rm pair},P_+)=\frac{a_C}{\sqrt{b_C}}.
\]

This verifies both equalities in (8), with the correct Rényi conventions. It does not identify the two changed laws. For the paired density, its second moment and entropy are exactly

\[
\frac{P_+u_C^4}{b_C^2},
\qquad
\frac{2}{b_C}P_+[u_C^2\log u_C]-\log b_C,
\]

as in (9). Fixed-set boundedness makes these finite, but the peer's second-moment coordinate identity alone gives neither of the required estimates uniformly over growing sets.

Equation (10) is an exact rewriting of the likelihood contribution in IHR31a, since \(a_C^2\chi^2(Q_C^{\rm half}\Vert P_+)=b_C-a_C^2\). The weights depend on the fixed positive linear target and may vanish when its labels are absent. The displayed weighted budget does not provide a uniform lower bound on these weights or on \(a_C^2\) that would support unweighted uniform extraction. The peer's separate likelihood gain confirms the stated limitation. Finally, deleting all incident edges of a vertex set is a different physical operation from changing only selected rung couplings; the manuscript preserves this distinction throughout.

## Exact positive-envelope minimum

For a cylinder function, coordinate monotonicity of \(Z+F\) and \(Z-F\) is equivalent to the two inequalities \(2b_v\pm\Delta_vF\ge0\) in every complementary configuration. This proves the necessary bound (11). Choosing those coordinate suprema on the finite support is also sufficient, because changes in the product order can be decomposed into coordinate changes. Hence the later finite-support envelope minima are exact.

For the actual rung score (12), the coordinate difference at either endpoint has magnitude \(4\beta\). Each of its \(2N\) coefficients must be at least \(2\beta\), giving (13), with equality for the stated choice. Division by \(\sqrt N\) gives minimum total mass \(4\beta\sqrt N\). A single envelope for every \(F_N/N\) must satisfy the rung-\(j\) constraint at \(N=j\), so each of its two coefficients is at least \(2\beta/j\). The harmonic divergence proves (14), even though each separately normalized finite target admits a finite envelope. Deterministic centering does not alter any coordinate difference.

For the exponential (15), flipping one endpoint of rung \(j\) gives the absolute difference (16). The rungs have disjoint endpoints, so all the other products can simultaneously take the sign that maximizes the remaining exponential. The exact coordinate supremum is

\[
2\sinh d\,e^{d(N-1)},\qquad d=|\delta|.
\]

Thus each endpoint coefficient must be at least \(\sinh d\,e^{d(N-1)}\); taking these coefficients proves equality in the total minimum (17). Dividing by a positive deterministic normalizer divides the minimum by the same number, proving (18). These assertions hold for either sign of \(\delta\), including \(N=1\).

## Finite-energy normalizer

The selected odd-rung endpoints in (20) form an independent vertex set for nearest-neighbor edges. The finite-set DLR kernel, conditioned on its full complement, is therefore a product distribution, regardless of signs elsewhere in the coupling field. Every unselected rung product is fixed at that conditioning, and the partner of each selected spin is fixed as well.

Degree six and \(|\kappa_e|\le\beta\) give \(|h_v|\le6\beta\). Consequently both one-spin probabilities, and both signs of each selected rung product, are at least

\[
p_*=(1+e^{12\beta})^{-1}.
\]

For \(d>0\), the product sign opposite to \(\delta\) thus has conditional probability at least \(p_*\). Its conditional exponential factor is at most \(e^d\rho_\delta\), with \(\rho_\delta=1-p_*(1-e^{-2d})\). Multiplying the \(\lceil N/2\rceil\) independent selected factors and bounding each remaining factor by \(e^d\) gives exactly (22), after taking the original expectation.

This calculation needs the baseline finite-energy DLR bound only. It requires neither ferromagnetic signs, reflection, plane-conditioned independence, nor an admissible canonical law at the tilted endpoint. For fixed \(\delta\ne0\), \(0<\rho_\delta<1\), uniformly in the stated baseline class.

Substitution of (22) into the exact normalizer-dependent minimum (18) gives

\[
\sum_vb_v\ge
2Ne^{-d}\sinh d\,\rho_\delta^{-\lceil N/2\rceil}
=N(1-e^{-2d})\rho_\delta^{-\lceil N/2\rceil},
\]

which is (23). Its exponential rate for fixed nonzero \(\delta\) can be taken as \(-\tfrac12\log\rho_\delta>0\). No uniform positive rate as \(\delta\to0\) is claimed. At \(\delta=0\), the function and its normalizer are one and the minimum envelope is zero. For a positive summable linear target, the uniform norm is its coefficient sum; finite energy also permits the same essential-supremum interpretation. Thus normalization by the actual Gibbs expectation does not remove this envelope obstruction.

## Vacancy theorem interface

The vacancy law displayed in the source matches DV2 exactly: the independent finite random mask has the rational Bernoulli activities, and the annealed mask is reweighted by the free normalized vertex-deletion partition ratio. Both retain all absence flags. This is a law on masks, not the physical spin marginal on the plane. The retained graphs and interpolation graphs have nonnegative couplings at most \(\beta_c\).

The square influence in DV7–DV8 has constant \(6\beta/\tanh\beta\) and the activity at the receiving site. The heat-bath proof uses the resulting column bound. With correlation symmetry, its contraction parameter is exactly the displayed \(\gamma=C_\beta\alpha K_q\). The source does not interchange the activity index or omit the condition \(\gamma<1\).

For absolutely summable real \(c,d\), DV12 bounds a one-hole change by \(F_{|c|}(i)F_{|d|}(i)\). DV15 therefore gives precisely the stated variance bound with numerator \(\alpha\sum_iq_iF_{|c|}(i)^2F_{|d|}(i)^2\), and denominator \(1-\gamma\) for the annealed law. The independent-mask version has the same numerator without that denominator. The random observable is a free linear-spin covariance on a deleted graph. No identity in DV identifies it with a conditional variance of the rung-energy source or a physical endpoint-plane likelihood.

The source also retains the peer's adopted scale qualification: the first shell bound in DV23 is valid for every real \(R\ge2\), while its stated decay and the rate consequences use the selected SQ list. The precise Gaussian plane normalizer in DV21 is preserved. The theorem takes bounded dose intervals before the scale limit; the source infers no arbitrary growing-dose uniformity.

The physical color comparison is accurately limited. The linked local interface constructs, on a finite folded graph and conditional on the allocation, color systems at coupling \(2\beta_c\) on induced domains. The missing quantity concerns changes in their observed trace partition under the actual joint allocation/color law. DV's retained-graph comparison uses couplings at most \(\beta_c\) and its specified vacancy law. The manuscript correctly identifies the additional comparison that would be needed to substitute one for the other, without denying the separate averaged spin-correlation bound already present in the physical interface.

Finally, DV27? explicitly leaves the residual mean screen open. The source correctly distinguishes concentration around a potentially nonzero mean from an estimate making that mean small. This limitation and the different mask law preclude the proposed direct endpoint import as stated.

## Audit scope

All equations (1)–(23), the peer hypothesis table, the deletion likelihood orders, the exact envelope minima, the signed-background normalizer estimate, and every vacancy-interface display pass. An auxiliary nonparticipating algebra audit independently read (11)–(23) and confirmed the exact minima, finite-set DLR factorization, constants, boundary cases, and uniformity. Its verdict agrees with this full-file reconstruction.

The conclusions are limitations of the stated theorem import. They are not counterexamples to the homogeneous endpoint susceptibility or entropy problem, and they do not assert singularity between the original homogeneous and twist states. The separate developing homogeneous physical-color manuscript is outside this review.

Only this new review file was written. Both peer manuscripts remain read-only. No source manuscript, canonical theorem, navigation file, old verification, numerical scan, or commit was changed.
