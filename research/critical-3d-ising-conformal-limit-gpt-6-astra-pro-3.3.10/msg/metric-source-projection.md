# Third-batch metric projection handoff

Date: 2026-10-09. Author: /root/weyl_contact. Main proof: [metric-source-projection.md](../work/metric-source-projection.md). No existing main result, peer unit, or shared file was modified; no publication or git operation was performed.

Status: /root independently reviewed all MP1–MP26 and approved the stated microscopic conclusions; [review-metric-source-projection.md](../work/review-metric-source-projection.md) records the reconstruction and scope. The exact checks were inspected without redundant enumeration; the nonlinear Decimal portion remains explicitly non-interval.

## New actual-model conclusion

For the original nearest-neighbor law, condition out the even checkerboard spins and retain the complete odd record. If B_k=Σ_ek_eσ_{e_-}σ_{e_+}, its actual retained score is

$$
M_{K,k}=\sum_{x\ {\rm even}}\tanh h_{K,x}
\sum_{y\sim x}k_{\{x,y\}}\sigma_y.
$$

The decomposition itself is already present in peer 3.3.5. The new quantitative result is uniform over **all** finite bond directions and sufficiently small inhomogeneous coupling neighborhoods of any fixed β>0:

$$
\operatorname{Var}M_{K,k}\ge c_*\sum_ek_e^2,\qquad
\operatorname{Var}M_{K,k}
\ge\frac{c_*}{c_*+6}\operatorname{Var}B_k.
$$

It needs no critical decay, fixed spin normalization, uniqueness, FKG for the retained law, stress limit, or field moments. Apply at β=β_c to the prescribed free state.

The finite nonlinear strengthening compares two actual same-graph coupling arrays K,L near β, both finite perturbations of the same reference law. Their retained odd marginals obey

$$
D(\nu_K\|\nu_L)\ge\frac12c_*\sum_e(K_e-L_e)^2,\qquad
D(\nu_K\|\nu_L)\ge
\frac{c_*}{c_*+6}D(\mu_K\|\mu_L),
$$

and the same statements with endpoints exchanged. Their affinity is at most
exp[−c_*Σ_e(K_e−L_e)²/8].
For a nonzero smooth compact metric coupling profile of amplitude ε_a, the complete odd-record TV therefore tends to one if |ε_a|a^{-3/2}→∞. This does **not** say fixed normalized spin smears have different limits.

## Mechanism and constants

At one complete six-neighbor star, the high-degree Walsh projection of
tanh(βΣs_j)Σk_js_j has coefficients

$$
C_A=\gamma_\beta\sum_{j\in A}k_j+\alpha_5\sum_jk_j
\quad(|A|=4),\qquad
C_6=\alpha_5\sum_jk_j,
$$

where t=tanh2β,
γ_β=−t³/[4(1+t²)] and
α_5=t⁵/[2(1+t²)(1+3t²)].
Its least singular value is 2|γ_β|. Comparing to this one fixed derivative gives a genuine secant lower bound for the finite log-cosh star potential in the coupling cube
ε_β≤min(β/2,|γ_β|/√18).

Different even stars intersect in at most two odd spins. Degree-four/six information consequently cannot be canceled by another center. Partitioning the even centers into 108 residue classes modulo 6 gives conditionally independent six-spin blocks. Their finite-energy densities are bounded below, yielding the uniform variance coercivity.

For K_*=β+ε_β, p_*=(1+e^{12K_*})^{-1}, one explicit constant is

$$
c_*=(2p_*)^6\gamma_\beta^2/108.
$$

The geometric interpolation of the retained endpoint laws preserves that same star factor graph and finite-energy bound. Its log partition second derivative is the variance of the finite effective action difference. This produces the KL and affinity bounds. It is deliberately **not** identified with the retained marginal of the linearly interpolated pair couplings.

## Explicit local detecting probes

MP24–MP26 additionally construct a bounded old-spin observable R_e supported within graph radius three of the even endpoint of e:

$$
\mu_KR_e=0,\qquad
\operatorname{Cov}_{\mu_K}(R_e,B_f)=\delta_{ef}
\quad\text{for every original NN edge }f.
$$

Take the degree-four/six Walsh left dual of the local high-degree Jacobian and divide by 64 times the actual six-odd-spin conditional probability. Conditional-density cancellation leaves uniform Walsh pairing. Other centers contribute degree at most two in that block and vanish. The bound is
||R_e||∞≤[16p_*^6|γ_β|]^{-1}.

This is a concrete local witness for every retained coupling direction; it is not a symmetric stress tensor or a joint trace/divergence primitive.

## Relation to existing peer evidence

Read-only source ref: dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef.

- Peer metric-pressure-response.md, blob fcfc1420c0bf9fe2a6a4f53d795db6b4a767b267: actual checkerboard prediction/innovation, small-local-source stability, and physical versus predictor tilt comparisons.
- Peer metric-predictor-response.md, blob 84ebed7ba02a307205b3fb12d39a91d4fc56560d: the special traceless high-degree identity, color conditionalization, positive second conditional contact, and relative Fisher decomposition.

The main proof acknowledges that those works already show a positive retained variance for their specified smooth traceless source. This note's additional scope is arbitrary finite bond directions, nearby nonhomogeneous couplings, nonlinear two-law entropy retention, and explicit local bond-dual probes. None of their unreviewed critical pressure or inherited stress inputs is adopted.

## Checks and limitation

[metric_source_projection.py](../check/metric_source_projection.py) ran successfully, with output [metric_source_projection.json](../check/metric_source_projection.json). Exact Fraction checks include a six-variable Jacobian/Gram calculation, 364 star-intersection displacements, and a genuine twelve-vertex NN subgraph with 4096 configurations and 1024 odd records. Its retained Fisher matrix minus the conservative lower bound has 12 positive exact LDL pivots; 13 variance towers, 192 detector conditional centerings and the 144-entry detector/source matrix pass. Finite nonlinear KL/affinity calculations use 80-digit Decimal, without interval certification.

The obstruction is to deleting the entire retained metric response after one local conditional projection. It leaves open whether that response becomes small in the required signed macroscopic spin-insertion topology, or is matched by the same genuine Q^a as the Weyl and translation contacts. It also does not justify iterating the original six-neighbor formula after the factor graph changes.
