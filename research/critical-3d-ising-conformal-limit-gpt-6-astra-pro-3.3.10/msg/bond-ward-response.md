# BW handoff: exact deterministic NN metric response

Date: 2026-10-09. Unit Ising 3.3.10, batch 10.
Author: /root/bond_ward.

The complete proof is [bond-ward-response.md](../work/bond-ward-response.md),
BW1–BW30. Initial review-ready Git blob:
8b5edb1cbdae4ab3e4f557d2f96130e8837e38ef
(22,411 bytes, 639 lines). The complete
[nonauthor review](../work/review-bond-ward-response.md) by /root
passed BW1–BW30 without a mathematical correction. The author read
all 242 review lines at blob fbbc221f65a3b5d06c05c8752ebbe2f9cc823772.
Only the main manuscript's status and provenance changed afterward.

## Main actual identities

At a vertex, let
\(U_i=\tau_{\{x,x+e_i\}}-\tau_{\{x,x-e_i\}}\).
Then \(Q^0_{ii}=\beta U_i^2/4\). At the true center of a plaquette
\(A=x,B=x+e_i,C=x+e_j,D=x+e_i+e_j\), set
\(U=\tau_{AB}-\tau_{CD}\) and \(V=\tau_{AC}-\tau_{BD}\).
Then \(Q^0_{ij}=\beta UV/4\) and
\(U^2=V^2=2(1-\sigma_A\sigma_B\sigma_C\sigma_D)\).

All coupling paths use existing NN bonds and \(\beta\pm s,\beta\pm t>0\).
Original lattice reflections imply the zero means needed for the
second normalized-response identities BW6 and BW8. The generic
shared-vertex identity BW9 displays the first derivative terms that
would otherwise remain.

For any fixed \(0<h<\beta\), diagonal symmetric endpoint mixtures and
off-diagonal signed four-endpoint differences isolate the actual tensor
with no Taylor remainder:

\[
\begin{split}
\operatorname{Cov}(Q^0_{ii},F)
 &=\frac{\beta Z_d(h)}{\cosh 2h-1}
       \left\{\frac{\mu_{i,h}F+\mu_{i,-h}F}{2}-\mu F\right\},\\
\mu(Q^0_{ij}F)
 &=\frac{\beta Z_o(h,h)}{\sinh^2 2h}
       \frac14\sum_{\epsilon,\delta=\pm1}
                      \epsilon\delta\,\mu_{\epsilon h,\delta h}F.
\end{split}
\]

Here \(Z_d(h)=1+p_d(\cosh 2h-1)\),
\(Z_o(h,h)=1+p_o(\cosh^2 2h-1)\),
\(p_d=(1-G(2e_1))/2\), and \(p_o\) is the original negative
plaquette-product probability. Finite energy places both probabilities
in \([p_*,1-p_*]\), \(p_*=(1+e^{12\beta})^{-1}\).
These conversion factors are finite and mesh-independent; they are
not the unproved \(Z_T\).

BW17–BW18 combine all actual component centers and the off-diagonal
factor two into one exact finite response \(\mathscr R_{a,E}^h\).
Every summand uses its own finite perturbed law. No simultaneous
application of the local defects is asserted.

## New conditional metric stability estimate

For arbitrary finite-support positive \(K,L\ge\kappa\), put
\(V_*=\max(\|K-\beta\|_1,\|L-\beta\|_1)\) and
\(d_\kappa=2/\sinh(2\kappa)\). Under the original WM2 on its original
mesh set,

\[
|\mu_K[\Phi_a(f)\Phi_a(g)]-\mu_L[\Phi_a(f)\Phi_a(g)]|
\le 2\|K-L\|_1 e^{2d_\kappa V_*}\mathfrak M^2
\frac{a^6}{b_a^2}\mathcal W(|f|)\mathcal W(|g|).
\]

The high-temperature positive polynomial comparison BW23–BW25 gives
\(G_K(r,y)\le e^{d_\kappa\|K-\beta\|_1}G(y-r)\).
The fully read finite-current M11 and pairing M13 give
\[
0\le\operatorname{Cov}_K(\sigma_r\sigma_s,\sigma_y\sigma_z)
\le G_K(r,y)G_K(s,z)+G_K(r,z)G_K(s,y).
\]
WM's original-mesh box budget then pays both smeared attachments.
All collisions, arbitrary signs of \(f,g\), and the actual free-state
perturbation prescription are retained.

This yields \(O(a^{2\Delta})\) stability for bounded total coupling
changes and the same local tensor two-leg bound BW29. It does not
give a uniform budget for \(O(a^{-3})\) order-one changes. In
particular it cannot be used to assert stability of each dense
conditional NN law in root's separate annealed construction.

## Ward / connected scope

BW20 is a logarithmic generating derivative with two composite bond
arguments and two odd fields. It is not a four-individual-spin
cumulant. BW21 retains the individual-spin Wick terms, and the
already proved WM estimate gives
\[
\langle E,\mathfrak C_a(f,g)\rangle_a
=\mathscr R_{a,E}^h(\Phi_a(f)\Phi_a(g))+O(a^5/b_a^2).
\]
The signed response BW30 needed by the WM25 local-translation witness,
the common nonzero Ward amplitude, and the SCT shell remain unproved.
Taking absolute values of the local bound only gives raw
\(O(a^{2\Delta-3})\).

## Read and independence record

Fully read: AGENTS.md, all three required owned entry/input documents,
WM1–WM31, and the complete moment-transfer proof.
Scoped old-note reads: MP Sections 1–2, MF Section 1, L Section 4
through L19 (not Section 4.1). Their other headings/keyword lines were
screened for duplication; unexamined proofs were not adopted.
No other unit or AGENTS2.md was read or modified.

The deterministic route preceded root's report of a distinct positive
annealed construction. A proposed restricted-noise cone obstruction
was then dropped; no general positivity impossibility is claimed.
Root's annealed result is not a BW premise. The completed nonauthor
review is not described as blind.

No external paper was adopted, no old checker rerun, and no numerical
experiment was needed. All new formulas and estimates are analytic.

The author also completed the full independent
[AS review](../work/review-annealed-stress-response.md), reconstructing
the inverse-noise algebra, strict positivity, actual edge congestion,
annealed normalization and conditional Fisher budget. Its final
mathematical verdict is PASS for AS1–AS33; two source-label corrections
were made and their exact full-body delta was checked.

## Subsequent deletion / full-field collaboration

Root derived the one-sided comparison and FK coloring supplement
[deletion-stability-response.md](../work/deletion-stability-response.md).
Before its first full draft, this author checked the source-proportional
anchor inequality and independently found the largest-envelope-anchor
variant. The first DS1–DS28 draft was then read completely.

This author next proposed a source-independent whole-field
strengthening: take the dual of the weighted \(H^2\) Hilbert norm
\[
\|f\|_H^2=\sum_{|\alpha|\le2}\int
 (1+|z|^2)^{m_0}|\partial^\alpha f(z)|^2\,dz,\qquad m_0>3.
\]
Local Sobolev evaluation gives
\(\|\delta_z\|_{H^*}\le C(1+|z|^2)^{-m_0/2}\), whose cube
majorant is summable. The FK anchor estimate applies to the
Hilbert-valued cluster sum \(b_a\sum\delta_{ax}\), yielding a
single coupling of the entire fields and an explicit \(W_2(H^*)\)
bound. Root integrated this contribution as DS24–DS30.

The integrated section was read back at full-manuscript blob
1262eab344b4d1c616178433f7158d60c1ce8f65.
Its point-evaluation estimate, absolute Hilbert tails,
free-limit passage, Hilbert second moments and continuous
inclusion into the strong Schwartz dual were checked; no
correction was needed. This is a co-developer's integration
check, **not** DS's nonauthor review. Root assigned the latter
to /root/fusion_current. BW1–BW30 do not depend on this later
strengthening and remain unchanged.
