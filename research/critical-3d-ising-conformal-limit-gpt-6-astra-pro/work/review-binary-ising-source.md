# Self-review: binary Ising source reduction

Date: 2026-10-03. This is self-review with separate exact computational formulations, not an independent-agent review or a formal proof certificate.

* The even-subset raw Gram matrix retains the empty feature. Its target covariance is zero, but its correlations with other features still affect the inverse. Alternatively all nonempty features must be centered. The checker compares both the raw matrix identity and direct complete output prediction.
* The binary parameter is q=theta^2, and the leaf coupling is q^(1/4). Using q^(1/2) as the single-replica leaf reliability would square the intended channel again.
* The pair-feature lower Gram bound conditions on the ENTIRE input before using independent channel noises. No independence of Ising spins or their overlaps is assumed. Signed coefficients are allowed; the proof is a PSD statement, not an entrywise variance comparison.
* Local likelihood-pair regression is a linear feature projection, even though each local feature is nonlinear in Gaussian output. Its equality with binary pair regression does not equate full Gaussian information with the binary lower comparator. The separate all-prior upper comparator is used for that purpose.
* The full fourth-defect inequality is applied to independent coordinate channels, which have a modular likelihood on the overlap lattice. Neither a correlated block sum nor a difference of two channel-order bounds is substituted.
* The source profiles use the actual full graph. Proper marginal tests keep source-bearing unobserved vertices and compare with original replica enumeration.
* All information norms and matrix identities are finite at reliabilities below one. Perfect-channel endpoints of the pair estimate are intentionally excluded, because its conditional-noise Gram lower bound then degenerates.
* The proposed source-sensitive full inverse estimate is explicitly unproved. The disjoint-edge example only disproves a uniform global inverse-operator bound; its actual source information stays fixed, so it is not a counterexample to the proposed source bound or the critical limit.
* The dimension-free Gaussian transfer follows from exact full-channel order before taking a scale limit. Equating limiting information curves additionally needs continuity; none is assumed. Pure-power scaling, uniqueness and conformality remain separate.

The local exact checker was run and rerun with identical reports. It checks sixteen complete binary inverse identities, 562 Gram entries, 58 source-pair identities, fourteen PSD pair-regression cases, 32 fourth-defect inequalities, sixteen odd/remainder checks, three spectator families and two complete decorated-graph probability/target identities. The script and its helper are both hashed in the report. These finite checks supplement the complete written proofs, and do not certify the unproved inverse estimate for critical boxes.
