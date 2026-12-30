# Concurrent unit audit: fixed local odd fields

Read 2026-10-06. This is a bounded, read-only addendum to the initial repository audit. The inspected concurrent unit is [3.3.2](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/ENTRY.md). Its initial emphasis is the fixed normalization and uniqueness of the full scaling law; it retains the same complete target and explicitly records that target as open.

## Snapshot and provenance

The GitHub Git-commit response was checked at commit **02205c798de8f64aed5977e230c160452046092f**, whose tree is **5c97e29ee556c7007a367c2602d909d07c6fd423**. All files below were fetched at that exact commit. Their UTF-8 contents were independently checked against the reported Git blob hashes.

| Path relative to the concurrent 3.3.2 unit | Git blob SHA |
| --- | --- |
| ENTRY.md | b84b6a5f8034785c81ecb7ef58c9bcf93d27511a |
| output/status.md | d5172f5dcfecad8992930312ca1f69cd8c0ab587 |
| work/local-odd-field-projection.md | 0e91acef50f3d9a674d963145db12340417c1adf |
| work/review-local-odd-field-projection.md | f8232acadd99049a61f2992dd63fe67509b766ba |
| work/source-audit.md | 41a3b014aa102f0420cab662cebc50135aaacfc3 |

The principal proof is pinned at [local-odd-field-projection.md](https://github.com/TheorySwampland/ising-model/blob/02205c798de8f64aed5977e230c160452046092f/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/local-odd-field-projection.md), and the companion review at [review-local-odd-field-projection.md](https://github.com/TheorySwampland/ising-model/blob/02205c798de8f64aed5977e230c160452046092f/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-local-odd-field-projection.md). The full local-odd proof and its review were read; the review label was not substituted for checking the argument. Other units and remote refs were not changed.

## What can be adopted, and why

The useful input concerns **fixed microscopic odd spin observables** in the exact critical free nearest-neighbor state. A later bounded refresh identified the older [local-odd-projection.md](https://github.com/TheorySwampland/ising-model/blob/f0b3f4bdf6165b10c6b543626709258e0f2dc13d/research/critical-3d-ising-conformal-limit/work/local-odd-projection.md), blob 40cf3fb0a2a7ea00f7eb6ac4f6a7415c2bc98bdd, as already proving the core amplitude and bulk-projection theorem. That complete proof has now been read: it uses bounded parity insertions and predates the concurrent factorial derivation. The 3.3.2 theorem is an independently checked alternative proof, not a new repository result. There is a linear functional \(L\) such that

\[
\frac{\langle F\,\tau_x H\rangle}{G(x)}
 \longrightarrow L(F)L(H)
 \qquad (|x|\longrightarrow\infty)
\]

for every pair of fixed local odd \(F,H\), along every distant endpoint sequence and direction. Moreover \(L(\sigma_v)=1\); an odd monomial has strictly positive amplitude, while a signed odd observable can have zero amplitude. These are concurrent proof Eqs. (4.1)–(4.6).

The primary dependency was checked against [Panis, arXiv:2406.15243v1](https://arxiv.org/html/2406.15243v1): the free-current definition following Eq. (2.7), Theorem 2.4 Eqs. (2.8)–(2.10), Theorem 3.1 and its Cauchy proof in §3.1, and the relevant mixing proof in §5. In dimension three the theorem fixes the inner window before choosing a sufficiently distant outer window. Equation (2.8) is uniform over events supported outside that outer window, so a fixed-size window translated to the distant source is allowed. No rate or window proportional to the source separation follows. The stronger-dimensional nonlocal claims in Proposition 3.2 are not required.

The proof's treatment of unbounded current insertions is sound. A factorial polynomial toggles the source parity by its finite edge boundary. GKS bounds the resulting correlation ratio by the reciprocal of a strictly positive, fixed even correlation. Positive connecting paths provide constants uniform in sufficiently large free boxes before the thermodynamic limit. For two disjoint fixed windows, every factorial parity boundary splits into two even sets, and GKS bounds their joint correlation below by the product of their fixed local correlations. This yields uniform joint exponential moments and justifies removing both truncations after applying the event-mixing theorem. It is stronger than separate marginal moment bounds and is the needed step in Eq. (4.6).

Section 10 then proves an unconditional full-mesh field statement. With the actual spin variance normalizer

\[
b_N=\left\langle\left(\sum_x\sigma_x\psi(x/N)\right)^2
       \right\rangle^{-1/2},
\]

the residual \(b_N\sum_x[\tau_xF-L(F)\sigma_x]f(x/N)\) tends to zero in every finite \(L^p\), with all fixed mixed residual moments, and in law in strong \(\mathcal S'\), along all positive real \(N\to\infty\). The key covariance estimate is \(C_R(z)=o(G(z))\). Near displacements are killed by \(b_N^2N^3\to0\), using critical susceptibility divergence; distant displacements use the uniform spin-variance test bound. For higher moments the proof first toggles each even local difference set by GKS and only then applies the ordinary spin pairing inequality. Thus it does not presume a Wick inequality for composite fields. The fixed-support, fixed-coefficient restriction is essential.

## A usable consequence for this unit's contact question

The amplitude functional is invariant under lattice inversion. Indeed, for \((IF)(\sigma)=F((\sigma_{-z})_z)\), inversion symmetry of the critical state gives

\[
\frac{\langle (IF)\sigma_x\rangle}{G(x)}
 =\frac{\langle F\sigma_{-x}\rangle}{G(-x)}
 \longrightarrow L(F).
\]

Therefore \(L(IF)=L(F)\). This conclusion follows from the full-direction limit in the concurrent proof and does not assume continuum rotational or conformal symmetry.

Let \(V_i\) be any **fixed local spin-even observable that is odd under inversion about the origin**. Then \(H_i=\sigma_0V_i\) is spin-odd and inversion-odd, so linearity gives

\[
L(H_i)=L(IH_i)=-L(H_i)=0.
\]

The concurrent theorem consequently implies the exact-model statement

\[
\boxed{
b_N\sum_x f(x/N)\,\sigma_x\,\tau_xV_i
 \longrightarrow0
\quad\text{in every finite }L^p
\text{ and in law in strong }\mathcal S'.
}
\]

It applies to fixed quartic and higher-degree polar-vector candidates as well as to bilinears. No anomalous exponent or pure-power covariance is needed for this conclusion. It removes a leading scalar spin amplitude from this class of co-located odd products; it does not remove their subleading derivative channels.

To transfer this assertion to \(d_a=c\,a^{3-\Delta}\), it is enough additionally to have \(d_a/b_{1/a}\) bounded. That ratio is the square root of the \(d_a\)-normalized reference-spin variance. Thus a candidate pure-power limit with bounded second moments supplies the transfer, but the concurrent theorem alone does not establish that normalization.

The derivative contact in [contact-product-check.md](../work/contact-product-check.md) remains intact. For its bilinear vector,

\[
\sigma_0 b_i(0)=\sigma_{e_i}-\sigma_{-e_i},
\qquad L(\sigma_0 b_i(0))=1-1=0,
\]

while the product smeared with an extra factor \(a^{-1}\) has the derivative limit proved there. Qualitative vanishing at spin normalization gives no \(o(a)\) rate and cannot justify discarding this enhanced contact. The even product \(E_i b_i(0)=1-\sigma_{e_i}\sigma_{-e_i}\) is outside the odd-field theorem altogether.

## Implication for route selection

This input complements, and does not duplicate, the running-bilinear theorem. That theorem bounds a mesh-dependent spin-even vector sector at dimension-two normalization under a bubble or power condition. The concurrent theorem handles every fixed spin-odd local observable at spin variance normalization, unconditionally for the exact state. Its new contact consequence above is a symmetry restriction on the leading spin projection, not a classification of renormalized virial operators.

The single source-edge Poisson limit and finite strictly positive bond-defect amplitude in concurrent §§5–6 are also correctly derived from the same uniform factorial bounds. They do not imply independent edge counts or cancellation of an occupation covariance with the four-source connection event. That event is global and involves the source neighborhood; it is not an arbitrary exterior-window event to which fixed-window mixing can simply be applied. Our macroscopic deterministic likelihood also has growing support.

Finally, the inspected mixing proof retains a backbone entrance error \(r^2/m\), explicitly extracted in concurrent Eq. (8.1). Radii proportional to one observation scale do not make it small. A susceptibility denominator would need a lower occupation estimate after explored edges are deleted, whereas GKS supplies an upper correlation comparison. The concurrent batch therefore provides a reliable microscopic matching input, but no missing first-order contact coefficient, macroscopic source-tilt cancellation, fixed-scale-ratio contraction, or conformal Ward identity.
