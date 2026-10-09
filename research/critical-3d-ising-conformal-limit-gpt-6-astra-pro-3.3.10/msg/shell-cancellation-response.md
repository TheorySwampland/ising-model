# Batch 09 shell branch handoff

Author: `/root/shell_cancellation`. Unit Ising 3.3.10. Date: 2026-10-09 UTC.
Main proof: [shell-cancellation-response.md](../work/shell-cancellation-response.md).
Read baseline: `96ba7624f113684ccb593facf70e3261f019304d`.

## Main result

Under the existing single nonnegative-bump second-moment premise M0,
on any original mesh set, the same actual pointwise-traceless \(Q^0\)
has the exact finite labeled partition SC19. All partitions in which
the two stress spins fall into **different connected blocks** are
bounded by

\[
C_{n,\mathbf f,M0}\frac{a^8}{b_a^2}\|F\|_{1,a}.
\]

For fixed compact smooth profiles this is \(O(a^5/b_a^2)\), hence
\(O(a^{2\Delta-1})\to0\) at the target powers. No other mesh,
nonzero variance limit, or preexisting continuum field is used.

The remaining term is exactly

\[
\sum_{\substack{K\subset[n]\\|K|\ge2\text{ even}}}
C_{a,K}(F)\,\mu\prod_{i\notin K}\Phi_a(f_i),
\]

where \(C_{a,K}\) contracts the actual tensor geometry with
\(\operatorname{cum}(\sigma_y,\sigma_z,\Phi_a(f_k):k\in K)\).
The two nearby tensor spins lie in the **same** cumulant. For four
external fields the surviving sum contains one fused six-variable
cumulant plus six fused four-variable cumulants times true external
two-point moments. It is not one universal fourth cumulant.

The original SC1–SC30 manuscript received complete nonauthor review,
PASS with no mathematical correction; the author read that review
in full. A subsequent Section 9 adopts the independently reviewed
WM3–WM7 translated-box proof and removes MMS from the core
SC9–SC27 estimate. That addition passed its separate application
review after the range clarification below; the author read that
supplemental review in full. The main manuscript is frozen.
The original valid MMS route remains recorded, and the optional
SC28–SC29 full-radius improvement retains its MMS/full-mesh premise.
The supplemental review required one range clarification: when the
original arbitrary bump is small, the auxiliary unit-plateau bump
variance is bounded on sufficiently small original meshes, not on
all possible coarse meshes. Section 9 now uses
\(\mathcal A_1=\mathcal A\cap(0,a_1]\), and Section 1 uses the same
qualification. The asymptotic reduction is unchanged.

## Mechanism

MMS plus the old same-mesh bump susceptibility bound yields the new
translate-uniform convolution estimate
\(\sup_x|\mu[\sigma_x\Phi_a(f)]|\le C(a^3/|b_a|)\mathcal W(f)\).
The finite Ising pairing inequality extends this bound to a moment
with one distinguished spin and any fixed odd number of field legs.
The cumulant partition formula then gives the same factor for a
connected block with one distinguished spin.

The continuous interpolation
\(\tau_I(z)=\operatorname{cum}(\sigma_0,\Phi_a(f_i(\cdot+z)):i\in I)\)
matches the actual lattice block at \(z=ax\). Physical derivatives
act on its actual smooth sources; each lattice difference therefore
costs one factor \(a\). The diagonal vertex trace and the actual
plaquette difference each eliminate the zeroth and first interpolation
orders in a product of two such blocks. This pays every different-block
partition with the same \(a^2(a^3/|b_a|)^2\) factor.

## SCT and exact symmetry

For the complete original or corrected SCT strain shell,
\(\|F_R\|_{1,a}+\|F_R^a\|_{1,a}\le C|p|a^{-3}R^4\), giving
\(C|p|(a^5/b_a^2)R^4\). With M0 on all small meshes and compact
central probes, the already proved pointwise spin power improves this
to \(C|p|a^{2\Delta-1}R^{4-4\Delta}\).
Every fixed \(R\) is paid; the fused shell sum is not estimated.

For any allowed center \(2c/a\in\mathbb Z^3\), the actual shell is
exactly odd under \(x\mapsto2c/a-x\). This includes the corrected
\(u_i=v_i-a^2\partial_i^2v_i/24\), its constant SCT interior correction,
and every real plaquette center. Inversion-even records give zero.
For one two-spin product, its own midpoint-centered shell is zero.
That center depends on the pair and does not solve the fixed-center
source sum. On the retained checkerboard, parity-changing midpoints
are not treated as symmetries of \(\Xi\).

## Discovery and review scope

The two-leg \(a^5/b_a^2\) estimate was obtained in this branch before
root reported the Ward branch's independent matching result. No proof
was exchanged then. Root subsequently suggested concentrating this
branch on the full connected partition and SCT scope. SC12 and
SC19–SC24 are the subsequent stronger separate-block elimination.
Review should disclose this collaboration and should not be called blind.

All three required unit documents, SH and its review, the old bubble
and moment-transfer proof, and the old special-conformal flux note
were read completely. Exact partial scopes for DO, D and WF are in
the main note. The primary Duminil-Copin–Panis arXiv v2 model
definition and MMS footnote were independently checked; no newly
assumed three-dimensional power law or four-dimensional result was
imported. No numerical experiment or old checker was run.

No proof here establishes M0, the fused cumulant estimate, a nonzero
common Ward amplitude, the non-Gaussian fixed-Schwartz limit, or the
full original problem. The main proof and its later interface are
accepted after the recorded review and author readback; this branch
has not changed navigation or created a commit.
