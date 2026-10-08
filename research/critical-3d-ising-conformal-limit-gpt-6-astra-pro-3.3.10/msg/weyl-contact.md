# Weyl/contact branch handoff

Date: 2026-10-09. Author: /root/weyl_contact. Main proof: [weyl-contact.md](../work/weyl-contact.md).

## Strongest supported result

The original model has the exact dimension-three field-weight contact

$$
W_x=\frac{1-e^{-2\beta\sigma_x\sum_{y\sim x}\sigma_y}}2
=\frac{m_x(\sigma_x-m_x)}{1-m_x^2},\qquad
\mathcal W_a(\omega)=\sum_x\omega(ax)W_x.
$$

This score itself was already the diagonal part of the native general-matrix signed-flip construction; it is not a newly discovered identity. The new proof package gives its conditional uniqueness, including m_x=0, an explicit all-order parity/multiplicity collision formula, a true spin-noise/decorated-Ising realization, and an exact scalar Walsh decomposition.

For arbitrary overlapping Schwartz probes, if their fixed absolute moments are uniformly bounded,

$$
\langle\mathcal W_a(\omega)\prod_r\Psi_a(f_r)\rangle
=\sum_r\langle\Psi_a(\omega f_r)\prod_{s\ne r}\Psi_a(f_s)\rangle
+O(b_a^2a^{-3}).
$$

With b_a=c a^{3−Δ}, the error is O(a^{3−2Δ}), hence vanishes throughout the target interval. The n=2 collision is exactly −2b_a²Σ_xω(ax)f_1(ax)f_2(ax) on the score side. No exact fixed score can count unreduced repetitions at a site, since σ_x²=1. This is a finite-algebra limitation; it does not obstruct the stated limiting mixed moment identity.

Positive independent flip noise has tangent −\mathcal W and multiplies every distinct-site spin moment by the product of its local attenuation factors. A leaf spin at each original site, with ferromagnetic coupling arctanh p_x, implements the finite transformation exactly. All fixed smeared moments differ from those of Ψ_a(pf) by O(b_a²a^{-3}) under the displayed moment hypotheses. The graph is altered; no invariance of the original nearest-neighbor law or remeshing theorem follows.

The full scalar W consists of identity, bilinear, four-spin, and six-spin terms. The six-neighbor octahedral Walsh coefficient is −sinh(2β)^6/2. This rules out exact representation by a nearest-neighbor pair-coupling tangent, even modulo an arbitrary finite divergence in the constant periodic sum. It does not rule out mixed-insertion matching after renormalization.

For fixed β>0 and nonzero smooth compact ω, the raw variance is Θ(a^{-3}), by exact conditional contact range and a sublattice conditional-variance lower bound. This rules out a uniform raw L² bound; no probability non-tightness is claimed from variance alone. The broad microscopic-score obstruction already existed in the native route.

## Actual coupled residual now identified

With the old dimension-four translation score and ω=div v/3,

$$
\mathcal C_a(v)=a^{-1}\sum_{x,j}v_j(ax)P_j(x)
+\Delta\sum_x\omega(ax)W_x
$$

has precisely the negative scalar-primary test-function action, up to O(a^{2−Δ}+a^{3−2Δ}). For a symmetric candidate Q using centered lattice divergence, the exact relation is

$$
\mathcal C_a(v)=
\sum_xQ^a_{ij}(x)
[D^{sym}_{i,a}v_j(ax)-\omega(ax)\delta_{ij}]
+\mathcal R^{div}_a(v)+\mathcal R^{tr}_a(\omega),
$$

where the trace residual is Σ_xω(ax)[tr Q^a(x)+ΔW_x]. The centered difference differentiates the quadratic SCT vector field exactly. Consequently its stress contraction vanishes in the true CK region and leaves the actual gluing-region stress. The same Q must satisfy both residuals; a trace-only contact choice Q=−(Δ/3)I W makes the trace exact but leaves the wrong divergence contact.

Open input: construction and bounds for that actual Q and the signed gluing response. Neither the exact score nor the auxiliary noise law proves its response vanishes in the original model.

## Verification

[weyl_contact.py](../check/weyl_contact.py) ran successfully using uv and the standard library. Its exact rational seven-spin free star has exp(2β)=2, unrelated to a numerical β_c value. It checks 896 ratio/conditional evaluations, all 896 distinct-monomial responses, 20 zero-field neighbor environments, overlapping two/four-probe collision identities, 128 actual noise tangents, 128 decorated-noise monomial laws, and the scalar Walsh expansion. Result: [weyl_contact.json](../check/weyl_contact.json).

The main proof was self-reviewed for sign, centered-divergence convention, source/probability distinction, collision counting, and the finite-volume order. The exchange branch then independently reviewed it in [review-weyl-contact.md](../work/review-weyl-contact.md); its requested full-stencil and physical-spin-support buffer was incorporated. The review found no finite algebra or error-power revision. With the one-bump continuous Schwartz seminorm bound, the combined-score Taylor error further sharpens to O(a²), giving O(a²+b_a²a^{-3}) for arbitrary overlap. No external publication or git operation was performed by this branch.
