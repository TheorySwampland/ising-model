# Retained Ward response handoff

Date: 2026-10-09. Author /root/retained_ward. Fifth batch, Ising 3.3.10.
Status: complete proof and new exact check; RW1–RW30 independently approved by /root in [the full review](../work/review-retained-ward-response.md). RW30 vanishing remains open.
Root owns indexes, publication and forum. This branch changed only:
- work/retained-ward-response.md
- check/retained_ward_response.py
- check/retained_ward_response.json
- msg/retained-ward-response.md

## Main addition

The fourth batch warned that the accurate conditional characteristic product could not be replaced by the conditional-mean phase while carrying a raw tensor insertion. This gap is now paid, retaining its deterministic quadratic factor.

Let Ψ=ΠΦ, V_fg=b²Σ_even v_x f(ax)g(ax), \bar q_fg=μV_fg, D_fg=V_fg−\bar q_fg. Here v_x=sech²(βΣ_neighbors σ). Root independently proposed centering this variance; the branch derived the complete weighted theorem and retained Ward interface. The all-p local-even-average input is credited to unit 3.3.5, even-moment-response.md EM10–EM21, read in full at ref 6ac696c7e1ecafc6ddc04e4adf7816524c38bdde, blob 15b12eeb88d2fcd67d4b3a36eda922ee6b9a7141. No first claim of that moment estimate is made.

RW9:
||D_fg||_p ≤ C_p b² a^-2 for every fixed p≥2.
Apply the peer coefficient envelope with N=a^-1, L=b²a^-3, degree≤6 and coefficients restricted to E.

RW14, without M and for arbitrary bounded O-record H:
|exp(\bar q_ff/2) μ[XH e^{iΦ(f)}]−ν[XH e^{iΨ(f)}]|
≤ C ||X||_2 (b²a^-2+|b|³a^-3).

For the same trace-free predicted tensor X=\hat T^0(k), ||X||₂≤Ca^-3/2, hence RW15:
δ_a=b²a^-7/2+|b|³a^-9/2.
For target b=c a^(3−Δ), this is
a^(5/2−2Δ)+a^(9/2−3Δ)→0 over the full Δ∈(1/2,1).
The original T version adds the fourth-batch ε_a.

The proof uses a factorwise Bernoulli Taylor estimate; both factors have modulus≤1, so product telescoping is linear in Σ|c_x|³. No factor is divided out, no complex logarithm is needed, and no hidden exponential of a random positive variance is introduced. The exp(+\bar q/2) sign is essential.

## All fixed source degrees

RW17 defines an explicit deterministic Gaussian subtraction polynomial H_n(Φ;\bar q).
RW19 is an exact set-partition conditional identity:
- singleton block = Ψ_r;
- pair block = D_rs, centered;
- block of degree j≥3 = b^j Σ_even κ_j(m_x)Π_{r∈B}f_r(ax).

These are the true Bernoulli cumulants, including nonzero κ3 and κ4.
Under the original moment premise M, use X in L², one D in L⁴, remaining singleton-field product in L⁴, with all other nonsingleton factors bounded deterministically. A higher-only error uses its ≥3 power and M. This yields the same δ_a at every fixed n. For n=2 no M is needed because there is no spectator field.

The arbitrary record multiplier is legitimate for this tensor bridge and for the polynomial TC6 extension because even-spin flips leave it unchanged. It is deliberately absent in the actual loop-source Ward formula: an arbitrary H need not have a small loop difference.

## Actual Ward interface

RW2 writes the finite retained conditional action as the exact sum of log cosh star increments. The law remains the original ν, and Ψ is its explicit nonlinear mean field.

Use the already proved exact matrix source identity for A:
μ[A e^{iΦf}]=i μ[Φ(M_af)e^{iΦf}]+O(b²a^-3).

The single-site conditional contact RW24 is pointwise:
|Π[Φ(g)e^{iΦf}]−Ψ(g)C_a(f;O)|≤C b²a^-3.
Combining it with the centered variance bridge and the original no-M bound
||Ψ(M_af)||₂≤C|b|a^-5/2 gives RW25:
γ_a=b²a^-3+|b|³a^-9/2+b^4a^-11/2.

Then RW26:
exp(\bar q/2) μ[(A+Z\hat T(e(v)))e^{iΦf}]
=
ν[(i Ψ(v·∇f)+Z\hat T(e(v)))e^{iΨf}]
+O(|b|a^-1/2+γ_a+|Z|δ_a).

This is unconditional on M. The |b|a^-1/2 term pays the exact M_af→v·∇f replacement. Every displayed error tends to zero in the target exponent interval. The deterministic factor tends to one and stays bounded away from zero, so vanishing of these two response families is equivalent without first bounding the raw stress response.

Under M, RW27–RW29 give the all-degree counterpart using H_n:
μ[(A+Z\hat T)H_n(Φ;\bar q)]
=
Σ_r ν[Ψ(v·∇f_r)Π_{s≠r}Ψ(f_s)]
+Zν[\hat T Π_rΨ(f_r)]
+O(a²+b²a^-3+|Z|δ_a).
Ordinary original-field and subtracted-polynomial response hierarchies are equivalent by bounded finite triangular pairing transforms, including the exact-zero vacuum response.

## Check

Ran once:
uv run --no-project python research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/check/retained_ward_response.py

PASS. Genuine free 2×2×2 NN Ising cube, exp(2β)=2:
- 256 original Gibbs configurations, 12 physical NN edges;
- 16 retained action factorizations;
- 1024 conditional partition identities through six labelled legs;
- 64 identities with actual signed plaquette predictor and bounded retained-record multiplier;
- 15 exact two-leg centered-contact identities;
- 670 nonzero higher conditional blocks, 230 nonzero centered-pair blocks.

Direct original Gibbs sums and independent conditional-cumulant recurrence are distinct sides. This is finite algebra, not evidence for an unknown critical estimate or amplitude.

## Review target and remaining task

Audit RW9's precise peer scope, RW13 centering and factor sign, all partition blocks, the raw a^-3/2 weight, RW25's b^4 term, polynomial derivative RW27, and restriction of arbitrary H to the tensor bridge. Source scope and old endpoint factor conventions are explicit.

The only new macro statement is a comparison, not the vanishing of its retained right side. The next unknown is
ν[(i Ψ(v_h·∇f)+Z_T\hat T(e(v_h)))e^{iΨf}]→0
for one finite nonzero Z_T, all h and f. RW2 supplies the actual law in which to attack it. No changed retained law is treated as RP, no continuous odd-spin change of variables is asserted, and no scalar-operator uniqueness, trace/Weyl/SCT or full-field-limit condition is supplied.

