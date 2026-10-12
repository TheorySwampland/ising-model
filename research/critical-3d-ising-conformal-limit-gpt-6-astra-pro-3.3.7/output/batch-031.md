# Batch 031 — H2 exponent window and exact critical bubble asymptotics

**Unit:** Ising 3.3.7. **Date:** 2026-10-12 UTC. **Contributors:** root + peer032.

**Scientific status:** one complete conditional mathematical object, HBW031, has received one full new noncontributor review and actual author acceptance. **Original target: OPEN.** This report does not assert batch 031 publication or a future reader's acceptance of the report.

## 1. Result and its exact hypothesis

For the original three-dimensional critical infinite-volume free nearest-neighbor Ising state \(\mu=\mu_{\beta_c}^{\mathrm f}\), put \(G(x)=E_\mu(\sigma_0\sigma_x)\). The coupling is the original unit coupling: the finite-volume exponent is \(\beta\sum_{\{x,y\}}\sigma_x\sigma_y\), with each unordered nearest-neighbor edge counted once. The field and its fixed normalization remain
\[
 \Phi_a(f)=c\,a^{3-\Delta}\sum_{x\in\mathbb Z^3}f(ax)\sigma_x,
 \qquad c>0,\quad \frac12<\Delta<1,\quad a>0.
\]
The sole additional hypothesis is **H2**:
\[
 E_\mu[\Phi_a(f)\Phi_a(g)]
 \longrightarrow
 \iint f(u)g(v)|u-v|_2^{-2\Delta}\,du\,dv
\]
for every real \(f,g\in C_c^\infty(\mathbb R^3)\), along **all positive real meshes** \(a\downarrow0\), with the same \(c,\Delta\).

Under this hypothesis, the proved necessary window is
\[
                         \boxed{\frac12<\Delta\le\frac34}.
\]
The lower endpoint is the original assumed range; the new connection supplies the upper restriction from existing results. No separate assumption of a pointwise critical exponent is needed.

For the **Euclidean-ball raw bubble**
\[
 \mathcal B_R:=\sum_{\substack{x\in\mathbb Z^3\\|x|_2\le R}}G(x)^2,
 \qquad R\ge1,
\]
the exact asymptotics, along every real \(R\to\infty\), are
\[
 \boxed{\quad
 \mathcal B_R\sim
 \begin{cases}
 \displaystyle\frac{4\pi c^{-4}}{3-4\Delta}R^{3-4\Delta},
       &\frac12<\Delta<\frac34,\\[6pt]
 \displaystyle4\pi c^{-4}\log R,
       &\Delta=\frac34 .
 \end{cases}\quad}
\]
The origin is included and contributes exactly \(G(0)^2=1\). No susceptibility, volume or source-variance normalization is applied to \(\mathcal B_R\).

## 2. Adopted results and the contribution of this batch

The earlier [BS manuscript](../work/boundary-screening.md), Theorem BS1 and BS7–8, proves from exactly H2 that
\[
 \sup_{\substack{x\in\mathbb Z^3\\ax\in K}}
 \left|c^2a^{-2\Delta}G(x)-|ax|_2^{-2\Delta}\right|
 \longrightarrow0
\]
for every compact \(K\subset\mathbb R^3\setminus\{0\}\). Its proof includes axial and planar directions, using coordinate and diagonal MMS comparisons. HBW adopts this existing directional theorem; it does not take an additional pointwise envelope as a hypothesis.

The only newly adopted deep external theorem is Duminil-Copin–Panis, [arXiv:2404.05700v2, Theorem 1.8](https://arxiv.org/html/2404.05700v2), giving divergence of the original critical physical bubble in dimension three. Its model and parameter convention match the original free state used here.

The unconditional bubble theorem and related exponent bound retain their DP attribution. The H2-to-directional-limit theorem retains its BS attribution. HBW031 supplies the explicit connection to the original H2, then computes the exact conditional Euclidean-bubble leading constants with all radii, origin and error terms accounted for. It does not claim a new unconditional exponent theorem or historical priority for elementary lattice summation.

## 3. Proof: full lattice tail and the necessary exponent window

Apply the BS compact-uniform theorem to the Euclidean unit sphere. For every nonzero lattice site \(x\), take the allowed real mesh \(a_x=|x|_2^{-1}\). Then \(a_xx\) lies on that sphere, giving
\[
 \lim_{M\to\infty}\sup_{|x|_2\ge M}
       \left|c^2|x|_2^{2\Delta}G(x)-1\right|=0.
\]
This is a uniform bound on all sufficiently distant lattice sites; it includes changing directions, coordinate axes and coordinate planes. The argument uses the full real-mesh limit, not just a chosen scaling subsequence.

Consequently,
\[
 G(x)=c^{-2}|x|_2^{-2\Delta}(1+o(1))
\]
uniformly in the lattice tail. After enlarging a constant to cover finitely many sites, it also gives \(G(x)\le C(1+|x|_2)^{-2\Delta}\), already recorded as BS16.

Set \(p=4\Delta\). If \(\Delta>3/4\), then \(p>3\). The power sum \(\sum_{x\ne0}|x|_2^{-p}\) is finite, as proved directly in the next section. The envelope would therefore make \(\sum_xG(x)^2\) finite, contrary to the adopted DP theorem. This proves the required upper restriction. At \(\Delta=3/4\), the comparison sum diverges logarithmically, so this contradiction does not apply. The endpoint remains allowed.

## 4. Proof: exact Euclidean lattice power sums for every real radius

Let \(v_3=4\pi/3\), and define
\[
 N(t)=\#\{x\in\mathbb Z^3:0<|x|_2\le t\},\qquad t\ge1.
\]
Partition space into unit cubes centered at the lattice sites, and let \(\delta=\sqrt3/2\). The union of cubes with centers in the radius-\(t\) ball contains the radius-\((t-\delta)\) ball and is contained in the radius-\((t+\delta)\) ball, up to sets of zero volume. Since \(t\ge1>\delta\),
\[
 v_3(t-\delta)^3\le N(t)+1\le v_3(t+\delta)^3.
\]
The extra one is the origin. Expanding the bounds proves
\[
                         N(t)=v_3t^3+O(t^2)
\]
uniformly for all real \(t\ge1\).

For fixed \(p>0\), put \(S_p(R)=\sum_{0<|x|_2\le R}|x|_2^{-p}\). For every included radius \(r=|x|_2\), the finite identity
\[
 r^{-p}=R^{-p}+p\int_r^R t^{-p-1}\,dt
\]
gives, on summing over the finitely many included sites,
\[
 S_p(R)=R^{-p}N(R)+p\int_1^R t^{-p-1}N(t)\,dt .
\]
This is valid directly for all real \(R\ge1\), including \(R=1\). There is no omitted lower-endpoint term; jumps of the counting function do not change the integral.

For \(2<p<3\), substitute the count estimate. The main terms are
\[
 v_3R^{3-p}+\frac{pv_3}{3-p}(R^{3-p}-1),
\]
and hence
\[
                 S_p(R)=\frac{4\pi}{3-p}R^{3-p}+O(1).
\]
The boundary error is \(O(R^{2-p})\). The integral error is bounded by a constant times \(\int_1^R t^{1-p}\,dt\), which is uniformly finite because \(p>2\).

At \(p=3\), the main boundary term is constant and the main integral is \(3v_3\log R\). The error integral is bounded by \(\int_1^\infty t^{-2}\,dt\), giving
\[
                              S_3(R)=4\pi\log R+O(1).
\]
For \(p>3\), the same exact formula and \(N(t)\le Ct^3\) bound \(S_p(R)\) by
\(CR^{3-p}+Cp\int_1^R t^{2-p}\,dt\), uniformly in \(R\ge1\). The nonnegative increasing sum therefore has a finite limit. This completes the summability step used in the exponent-window proof.

## 5. Proof: transferring the leading terms to the actual bubble

The uniform tail implies
\[
 e(M):=\sup_{|x|_2\ge M}
          \left|c^4|x|_2^pG(x)^2-1\right|\longrightarrow0.
\]
For a sufficiently large fixed \(M\), separate the finite initial part of the sum, including the origin:
\[
 \left|\mathcal B_R-c^{-4}S_p(R)\right|
   \le C_M+c^{-4}e(M)S_p(R),\qquad R\ge M,
\]
where the finite constant is explicitly
\[
 C_M=1+\sum_{0<|x|_2<M}
             \left|G(x)^2-c^{-4}|x|_2^{-p}\right|.
\]
The initial one is exactly the physical origin contribution. The bound is absolute; it uses no cancellation in an infinite series.

For \(2<p\le3\), the comparison sum diverges. Divide by \(S_p(R)\), first let **real \(R\to\infty\)** at fixed \(M\), and then let \(M\to\infty\). This yields
\[
                        \mathcal B_R=c^{-4}S_p(R)+o(S_p(R)).
\]
Combining with the power-sum formulas proves both leading constants stated in Section 1.

The distinction between remainders is essential. The pure \(S_p\) sums have \(O(1)\) errors, but H2 gives no rate for the actual correlation-tail error \(e(M)\). The actual bubble conclusion is only \(o(R^{3-4\Delta})\) or \(o(\log R)\). No \(O(1)\) error or uniformity as the fixed exponent approaches an endpoint is claimed.

DP's truncated bubble uses cubes. This does not affect the divergent infinite nonnegative sum used in Section 3. For finite cutoffs,
\[
 \mathcal B_n
 \le \sum_{|x|_\infty\le n}G(x)^2
 \le\mathcal B_{\sqrt3\,n}.
\]
For \(p<3\), these comparisons do not identify the cube's leading coefficient with the Euclidean one. The constants in this report refer to the explicit Euclidean definition throughout.

## 6. Actual sources, formation, and the one new review

The full object is [h2-critical-bubble-window.md](../work/h2-critical-bubble-window.md), eight sections and **HBW1–20**, including all unnumbered proofs. Its [complete new review](../work/review-h2-critical-bubble-window.md) and [author handoff with actual acceptance](../msg/h2-critical-bubble-window.md) bind the following identities:

| Object | Bytes / LF | Git blob |
|---|---:|---|
| Main | 13,206 / 228 | cae8af832fbc2b4163efae78122530b222fe4adc |
| Full independent review | 15,956 / 153 | 23aebd52b7a1b117f45407fe68d6a9c8d2f946e8 |
| Final accepted handoff | 15,085 / 119 | fbec5475c32e32097875aed7d10740435753fc5d |
| Preserved original handoff prefix | 12,368 / 105 | 249585598ef98cf6d0eca6944a4db5a629730a2f |

Root proposed the question, precise constants and scope. Peer032 independently checked the adopted sources and all new hand proofs, then wrote the main and handoff. Both are contributors. Peer032 completed actual author self-read, metadata and a separate clock at **22:09:30 UTC**; root reports complete main/pre reception at **22:12:20 UTC**.

The necessary own source is BS, **28,267 B / 359 LF**, blob **3add37a3caf73287c6cd0a1f293e3382412204d6**. Peer032 actually read **1–112 and 113–179**, covering the entire needed model/H2/MMS and BS7–8 proof through BS16. No new reading of all 359 LF is claimed. The full source identity and exact actor-specific scopes are in handoff §4.

Peer032's DP official-v2 reading had complete semantic coverage **33–423**, with the opening remark at 424–428 seen but not adopted; **215–279** was read again during writing. The necessary classical MMS statement was read in [ADC's official v4 §5.1](https://arxiv.org/html/1912.07973v4#S5.SS1), actual context/section range **621–679**, with opening context at 78–145. These were official web text reads; no PDF-pixel reading, downloaded-file hash or complete external-paper reading is asserted. Other actors' separate read ranges remain theirs.

The new noncontributor reviewer was **audit_response**. The review covers the entire main, all twenty numbered equations, every unnumbered proof and the whole original 105 LF handoff. It records **PASS, no required changes, no reservations and no revision round**. Its final readback/identity process was followed by the reviewer's reported independent clock **22:16:05 UTC**. Earlier roles on other objects and source preparation are disclosed; this is one new HBW031 vote, not an extension of an old ticket.

Peer032 actually read the complete saved review in **1–95 and 96–153**, then checked all three object identities and obtained the separate clock **22:17:35 UTC**. The author accepted it without reservation and appended only handoff **§7, LF 106–119**. That full addition was actually read back, the original 105 LF prefix was verified byte-for-byte unchanged, main/review identities were rechecked, and a separate clock was obtained at **22:18:35 UTC**. Root separately reports full review reception at **22:16:44 UTC**, followed by actual reading of acceptance 106–119 and final/prefix identity verification at **22:19:34 UTC**. These are contributor receptions, not further independent votes.

All new mathematics was done by hand. Python was used only via uv run for document metadata. No mathematical program, CAS, simulation or mathematical checker was run.

## 7. What this changes, what remains open, and publication boundary

HBW031 narrows the exponents compatible with the original full H2 hypothesis and gives an exact conditional asymptotic for a specified raw critical observable. It removes the need to append a separately assumed directional two-point exponent to this calculation. Its conclusion retains fixed \(c,\Delta\), the original physical state, all real meshes and all real cutoff radii.

It does **not** establish H2, determine the actual exponent, exclude \(\Delta=3/4\), produce a non-Gaussian field law, or pay the original compensated plane-response lower bound. It does not complete all-real-mesh field convergence, the full OS/Schwartz requirements or Möbius/special-conformal covariance. Bubble divergence is not used as a substitute for those conclusions. No IIC law, folded replacement law or later local-odd 032 candidate is an input. **The original 3D critical nearest-neighbor Ising non-Gaussian full conformal scaling-limit problem remains OPEN.**

The coordinator reports completed batch 030 publication at commit **b3cddb66e954447dce8a98ee83b06b10bcc31025**, commit time **22:06:23 UTC**, with root verification at **22:06:56 UTC**. This report records that received information and does not turn it into peer032's own remote verification.

Before writing, the report path was actually checked and found absent. This report is the sole newly created report file; the frozen main and review were not changed, and only the expressly authorized author-acceptance section was appended to the handoff. Batch 031 publication, its manifest completion, and root's future reading of this report are not pre-recorded. Final report readback, identity and the separate post-read clock are supplied with delivery.

