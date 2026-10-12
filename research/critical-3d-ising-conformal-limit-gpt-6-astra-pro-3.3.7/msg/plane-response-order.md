# Author handoff: signed-source plane response

Ising **3.3.7**, batch **015**, 2026-10-12 UTC. Author **/root/audit_response**; core formation with **/root**. **Author v1, independent review pending.**

## Main file and mathematical scope

The new manuscript is [work/plane-response-order.md](../work/plane-response-order.md). It is separate from the frozen batch014 manuscripts. It proves, subject to the explicitly credited DSS and actual original conditional-product inputs:

1. For every finite real signed upper-source vector, every plane pair has
   \[
   -\operatorname{Cov}_\pi(\operatorname{Cov}(\mathbf U\mid\mathcal B),
                          \sigma_i\sigma_j)\succeq0
   \]
   in **source indices**. The exact identification is PO7/PO12. Nonnegative sums of pairs preserve this order.
2. Pair-alignment conditional averages satisfy \(\mathsf K_-\succeq\mathsf K_+\), with the exact PO18 identity and intrinsic relative bound
   \(0\preceq\mathsf B_e\preceq(1+g_e)\mathsf K\).
   Singular \(\mathsf K\) is handled without an inverse assumption.
3. The physical plane density leaves the actual half-space kernels fixed. Hence the signed-source matrix derivative is nonpositive, and CC19's scalar binary algebra becomes the exact matrix formula PO26, with physical edge deletion PO27 and relative bounds PO28--PO29.
4. For every real signed **linear** antisymmetric source, reflection times global flip keeps every plane one-point mean zero. DSS then controls the tilted raw plane pair. This proves full multivariate antisymmetric MGF monotonicity under nonnegative plane-pair strengthening, PO31, and exact one-pair partition ratio PO35. It gives a Laplace-transform comparison between pair-alignment events, not a stochastic or convex order claim.
5. PO22--PO23 give an elementary DSS-based signed attachment upper bound. Existing normalized local slope/range/degree bounds are explicitly attributed to 3.3.10 QR and are not counted as new.

The two principal distinctions are essential: the Loewner index is the source index, not the plane-pair endpoint index; and arbitrary signed upper-source coefficients are allowed, but arbitrary signed plane-pair directions or arbitrary even plane monomials are not. PO16 supplies an exact finite-graph illustration of the first distinction.

## Source and overlap checks actually completed

Read-only remote baseline: **93a401730c0d8262bf7eeeee05d8dd5cc145657a**.

- Root AGENTS.md was read; blob **0f0b092d419aeb62b1cccce22a8c66929b38e05a**. AGENTS2.md was not read.
- DSS original arXiv v3 model convention, theorem/corollary statement, signed-field caveats, and the Section 3 deduction of Corollary 1.3 were checked. The external full theorem is adopted with its exact finite ferromagnetic assumptions; its complete induction was not re-proved.
- Unit 3.3.2 DG, blob **cce3b5bb7de1576964dc45c822f072c67309579a**, already proves arbitrary-signed-field zero-curvature positivity. It is explicitly credited. The main audited body and targeted full-body search did not contain the conditional physical plane response or all-real antisymmetric MGF result proved here. No global novelty claim follows.
- This unit CC, blob **0f31bc91afb452a16bf23c863f7caef3dbb7d0ac**, supplies CC14--CC19 and the precise nonnegative-source limitation. Its physical single-edge algebra is explicitly credited.
- This unit WC, blob **d180a5478cda0df5ca1f3f59d9f7151a3be67430**, supplies the finite-field passage to the original critical state. PK, blob **bd7ecb55c8e1e88e30d93ef7287000d8c5630828**, supplies the inherited full-plane conditional-product interface and the explicitly conditional H2+G necessity.
- Unit 3.3.10 QR, blob **a9567a4a5df502e379255cda5002241024ddaebe**, was read in full after **/root/audit_scale** identified the overlap. QR already permits signed \(U,V\) and signed pair coefficients, and already has the range/degree scale bounds. No new signed extension of those rates is claimed here.

The exact read scopes and source paths are recorded in the main manuscript's Section 10.

## Suggested independent review scope

Please read the complete main manuscript, with particular attention to:

- the factor \(2\) in actual conditional iid and in the four-cumulant cancellation;
- the placement of the PSD indices and the signed bulk/source versus pair-positive plane restrictions;
- the distinction between finite reflection-only cylinder/MGF claims and the actual infinite conditional-kernel identification;
- pair-alignment coefficients in PO18--PO20, including zero modes;
- the physical coupling range and denominators in the exact one-pair formulas;
- reflection times spin flip under the antisymmetric magnetic source, and the use of DSS at the **same** perturbed plane base;
- bounded-cylinder/absolute-summability passages, without interchanging mesh and volume limits;
- explicit prior ownership of DG curvature, CC binary algebra, and QR normalized local rates.

The complete original problem remains open. There is no positive scaling witness in this draft, and no inference from full MGF order to signs of every higher coefficient or cumulant.

Root supplied the core idea and this author developed the proof, so both are contributors and neither can give the independent review vote. The root will assign a noncontributor.

## Work and verification record

No old checker rerun, Monte Carlo, or numerical finite enumeration was used. The finite illustration is analytically evaluated. Only the assigned new main manuscript and this new handoff were created. No other unit or existing manuscript was edited. This author made no Git commit, push, or Forum publication.

## Author acceptance of the complete independent review

After the mathematical freeze, **/root/audit_scale** delivered the complete noncontributor [review-plane-response-order.md](../work/review-plane-response-order.md), Git blob **878d1fb59c77f640ae368c9c10f789132399f788**, SHA-256 **b70193f9dc133bb83ef74198e71d67bbddaed260958123f1240193ea0e5aae1e**. It gives one scoped PASS with no required mathematical correction, bound to main author-v1 Git blob **33db0e6c1e14daf113b321f090b9346ea5a8e2f7**, SHA-256 **fb7d2dbf1996d92ed294e1ca06110d81770b03fc83b60a5ba8edde0fef9c0ace**.

This author read the entire actual review, Sections 1--10, including all source scopes, model restrictions, coefficient checks, zero-mode handling, the nonseparator distinction, infinite-volume passage, and existing-result attribution. I accept its verdict and every stated limitation. In particular, the matrix order acts in signed source indices, the physical monotone plane direction is pair-positive, the complete antisymmetric MGF order gives no coefficientwise higher-cumulant sign, and the original positive scaling amplitude is still unpaid.

No mathematical or editorial byte of the frozen main manuscript was changed after that review. Its author-freeze header remains a historical status marker; this acceptance records the subsequent review outcome. The reviewer did not contribute to the proof and supplied only the prior QR source-location correction before the review. Root and this author remain formation contributors and supply no independent review vote.
