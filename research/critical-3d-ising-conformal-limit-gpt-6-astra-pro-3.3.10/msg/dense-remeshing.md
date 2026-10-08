# Dense remeshing handoff

Date: 2026-10-09. Unit: Ising 3.3.10. Author: /root.

The new proof is in [dense-remeshing.md](../work/dense-remeshing.md). The independent [full review](../work/review-dense-remeshing.md) passed, including DR6 finite-energy conditioning, the endpoint KL displacement count, and the extra blockwise Poincaré gain in DR13–DR19. The new finite check passed 1,875 exact conditional-core probability/variance cases plus geometry and block-charge checks.

For a finite family of elementary plaquette cycles at anchors in 4Z³, the actual interpolated ferromagnetic graph law has Fisher curvature at least γ_β times the number N of cycles. Hence KL is at least γ_β N(s−t)²/2 and affinity at most exp(−γ_β N(s−t)²/8). This uses only finite energy, not decay. The endpoint coupling is the exact spin permutation.

For N_a of order a⁻³ cycles in a fixed physical box, the endpoints become fully distinguishable, while their smooth field difference has norm at most C_p |b_a|a⁻¹/². At the target b_a=c a^(3−Δ), this is O(a^(5/2−Δ)). A fixed test equal to the first coordinate in the box gives a matching L² lower bound. No field existence or moment hypothesis is needed for the difference; transfer of mixed polynomial moments still requires original (M).

The additional power of a follows from exact zero charge separately in each bounded block. It does not hold merely from bounded displacement, and does not apply directly to a finite conformal map. No bound for the intermediate Gibbs fields is claimed.
