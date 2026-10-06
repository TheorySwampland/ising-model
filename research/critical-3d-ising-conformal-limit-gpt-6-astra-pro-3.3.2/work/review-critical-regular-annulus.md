# Independent review of critical regular annuli from the native susceptibility gain

Research date: 2026-10-06 UTC. Reviewer: source_batch14, independent unit 3.3.2. The complete author manuscript `batch14-root-critical-regular-annulus.md`, all 259 lines and RA1--RA16, was read and independently reconstructed. The author file was not modified.

The reviewed frozen file has 15,002 bytes, SHA-256 `cfc149dbf679fddb4beddd288ccff9b5037184247a516ae1b5d0abaf12aa2fcd`, and Git blob `7ee6c186ec468ffb1c251e761e7fa7c2b0374eba`. Its provenance and the exact reading scopes of every dependency used here are recorded separately in `batch14-source-critical-annulus-input.json`.

## 1. Verdict and scope

**Pass.** For the actual critical, zero-field, free nearest-neighbor Ising state on the three-dimensional lattice, the author proves a uniform logarithmic number of regular dyadic annuli between a moving lower radius \(r\) and \(Q/2\), provided \(r^\gamma\le Q\), \(\gamma>3/2\), and \(Q\) exceeds a constant depending on \(\gamma\). All four regularity properties hold with common constants. A further fixed separation factor costs only a fixed fraction of this count.

The starting-scale quantifier, the additive loss in the logarithmic count, the enlarged annulus in the gradient argument, the integer cutoffs, the unbounded exterior in the last regularity property, and the direction of the susceptibility cancellation have all been checked. No correction to the frozen author file is required.

This result is a new critical specialization of the existing regular-scale mechanism. It uses the already adopted critical bound \(\chi_R\ge cR^{4/3}\). It does not invoke the primary theorem at a parameter outside its stated range: the primary general-temperature theorem has a separation exponent greater than two. The endpoint \(\gamma=3/2\), near-critical uniformity, and any pure-power asymptotic remain outside the conclusion.

## 2. Prescribed covariance and the exact scalar input

The covariance throughout is
\[
G(x)=\langle\sigma_0\sigma_x\rangle_{\beta_c}^{\rm f},\qquad
q(j)=G(je_1),\qquad
\chi_R=\sum_{\|x\|_\infty\le\lfloor R\rfloor}G(x).
\tag{RR1}
\]
Thus \(\chi_R\) sums one fixed infinite-volume covariance. It is not the susceptibility of a different finite Gibbs measure at each \(R\).

The needed native inequalities are
\[
cR^{4/3}\le\chi_R\le CR^2,\qquad
\chi_T/T^2\le C_{\rm sl}\chi_R/R^2\quad(T\ge R\ge1),
\tag{RR2}
\]
and
\[
q(\|x\|_1)\le G(x)\le q(\|x\|_\infty),\qquad q(j+1)\le q(j).
\tag{RR3}
\]

The complete own-unit susceptibility adoption review was reread, including the proof of \(\chi_R/R^{4/3}\to\infty\). Only the weaker lower bound in (RR2) is needed here. Positivity on the bounded initial interval gives one positive constant valid for every \(R\ge1\). The strict little-o refinement supplies no additional quantitative rate in this proof.

The all-ratio form of the second inequality in (RR2) is essential. Its primary normalization is \(C/\beta\); at the prescribed positive \(\beta_c\), this is a fixed model constant. The proof below never substitutes a repeatedly iterated fixed-factor comparison whose constant grows with the number of scales.

## 3. Direct reconstruction of the logarithmic count

Fix \(\gamma>3/2\) and define
\[
a=\frac{4\gamma/3-2}{\gamma-1},\qquad 0<a<4/3.
\]
The exponent identity
\[
\gamma(4/3-a)+(a-2)=0,
\qquad 4/3-a=\frac{2}{3(\gamma-1)}>0
\]
implies, whenever \(Q\ge r^\gamma\),
\[
Q^{4/3}/r^2\ge(Q/r)^a.
\]
Combining the lower bound at \(Q\) and the upper bound at \(r\) gives
\[
\chi_Q/\chi_r\ge c(Q/r)^a.
\tag{RR4}
\]
This is uniform in a moving \(r\); no assumption that \(r\) remains bounded is present.

Take the author's fixed \(B=96\). Choose a dyadic integer \(L\ge2\), depending only on \(\gamma\), so that \(\log 2/\log L<a/2\), and put \(K=C_{\rm sl}L^2>1\). Let \(m_0\) be the first dyadic integer at least \(\max(r,128)\), and let \(m_j=L^jm_0\). Thus \(m_0/r\) is bounded independently of \(r\ge1\). If \(J\) is the largest integer with \(Bm_J\le Q\), then
\[
Bm_J\le Q<BLm_J.
\]
For large enough \(Q\), uniformly over \(r^\gamma\le Q\), there is at least one block. Indeed \(Q/r\ge Q^{1-1/\gamma}\to\infty\), while \(BLm_0/r\) stays bounded.

A block \(j<J\) is good when
\[
\chi_{BLm_j}\ge\chi_{Bm_j}+\chi_{m_j}.
\tag{RR5}
\]
On a bad block, monotonicity \(\chi_{m_j}\le\chi_{Bm_j}\) gives the ratio strictly below two. On every block, (RR2) gives the ratio at most \(K\). These two estimates control the actual telescoping product \(\chi_{Bm_J}/\chi_{Bm_0}\).

Both endpoint adjustments lose only constants. At the lower endpoint,
\[
\chi_{Bm_0}\le C_{\rm sl}(Bm_0/r)^2\chi_r\le C_\gamma\chi_r.
\]
At the upper endpoint,
\[
\chi_Q\le C_{\rm sl}(Q/(Bm_J))^2\chi_{Bm_J}
\le K\chi_{Bm_J}.
\]
Hence (RR4) gives
\[
\log\frac{\chi_{Bm_J}}{\chi_{Bm_0}}
\ge a\log(Q/r)-C_\gamma.
\tag{RR6}
\]
If \(g\) is the number of good blocks, then the convenient slightly enlarged upper bound is
\[
\log\frac{\chi_{Bm_J}}{\chi_{Bm_0}}
\le J\log2+g\log K.
\]
Since \(J\log L\le\log(Q/r)\), it follows that
\[
g\ge\frac{a\log(Q/r)/2-C_\gamma}{\log K}.
\tag{RR7}
\]
The author explicitly assumes \(Q\ge N_\gamma\). Because
\[
\log(Q/r)\ge(1-1/\gamma)\log Q,
\]
one choice of \(N_\gamma\) absorbs the fixed loss in (RR7) for every permitted lower radius. This resolves the small-interval issue that would remain in a statement without a size threshold. It proves \(g\ge c_\gamma\log(Q/r)\).

The radii attached to these blocks satisfy
\[
r\le m_j\le m_{J-1}=m_J/L\le Q/(BL)<Q/2.
\]
No final incomplete block is counted, and no tail-dependent constant is hidden in the argument.

## 4. Independent check of the additive gradient

The author needs the absolute, rather than a globally scale-invariant relative, estimate
\[
|G(x\pm e_i)-G(x)|
\le \frac{C}{n}q(\lfloor n/4\rfloor),
\qquad n=\|x\|_\infty\text{ sufficiently large}.
\tag{RR8}
\]
The complete quadratic-transverse derivation in the retained radius-memory review was reread. Here is the part used in this application.

After symmetry, write \(x=(n,b)\) with a maximal first coordinate. For fixed transverse \(b\), put \(u_k=q(k)\), \(v_k=G((k,b))\), and \(w_k=u_k+v_k\). The positive transfer representation applies to the quadratic test \(\sigma_0+\sigma_b\), and gives
\[
w_k=\int_{[0,1]}\lambda^k\,\mu_b(d\lambda),\qquad \mu_b\ge0.
\]
It does not assert positivity of a spectral measure for \(v_k\) alone. The retained finite free transfer proof constructs this measure with bounded mass and passes it to the same free infinite state.

For \(k\ge2\), the elementary maximum of \(\lambda^{k-\lfloor k/2\rfloor}(1-\lambda)\) gives
\[
\lambda^k(1-\lambda)\le\frac{C}{k}\lambda^{\lfloor k/2\rfloor}.
\]
Coordinate MMS gives \(v_j\le u_j\), and both sequences decrease in the first coordinate. Therefore
\[
0\le v_k-v_{k+1}
\le w_k-w_{k+1}
\le\frac{C}{k}q(\lfloor k/2\rfloor).
\tag{RR9}
\]

The two diagonal/site-plane comparisons bound a transverse increment at \(x\) by the difference of axial values between \(x-de_1\) and \(x+de_1\). Summing (RR9) over these finitely many increments uses \(k\ge n-d\ge n/2\). In particular
\[
\lfloor k/2\rfloor\ge\lfloor n/4\rfloor,
\]
so monotonicity of \(q\) gives (RR8) with its inequality in the right direction. An increment in the maximal coordinate uses the same argument directly. The bounded shift costs no scale-dependent factor.

The primary displayed relative-gradient factor contains a known ratio-direction issue; no use of that display is needed. The proof here instead uses the positive quadratic representation and the actual finite-difference argument. The author's lower cutoff \(m_0\ge128\) is more than sufficient for every bounded-shift condition later used in this three-dimensional application.

## 5. A good block gives all four regularity properties

Let \(m\) be good. MMS and the outer shell in (RR5) imply
\[
\chi_m\le\chi_{BLm}-\chi_{Bm}
\le C_{B,L}m^3q(Bm).
\tag{RR10}
\]
For the complementary lower estimate, use only the cube of radius \(\lfloor m/(16d)\rfloor\), not the entire \(m\)-cube. Every point there has \(\ell^1\) norm at most \(m/16\). Since \(m\) is dyadic and at least 128, \(m/16\) is integral and this smaller cube still contains at least \(c_dm^3\) sites. Thus
\[
\chi_m\ge c_dm^3q(m/16).
\]
It follows that
\[
q(Bm)\ge c_\gamma q(m/16),\qquad
q(Bm)\ge c_\gamma\chi_m/m^3.
\tag{RR11}
\]

For every \(x\) in the deliberately enlarged annulus \(\operatorname{Ann}(m/4,16m)\), one has \(\|x\|_1\le16dm\le Bm\). Consequently
\[
q(Bm)\le G(x)\le q(m/16).
\tag{RR12}
\]
The slack between \(m/4\) and \(m/16\), and between \(16d\) and \(B=32d\), is harmless and useful.

**P1.** Equations (RR11)--(RR12) give a common comparison constant on the enlarged annulus, hence on \(\operatorname{Ann}(m/2,8m)\).

**P2.** Let \(x,y\) be in the latter annulus. If \(\|x-y\|_1<m/8\), a shortest coordinate path has exactly that many edges, and each vertex stays within \(m/8\) of \(x\). In particular its infinity norm is greater than \(3m/8\) and less than \(9m\); the path is contained in the enlarged annulus. The weaker bound \(n\ge m/4\) is sufficient in (RR8), because dyadic integrality ensures
\[
\lfloor n/4\rfloor\ge m/16.
\]
Each increment is at most \(C_\gamma m^{-1}q(m/16)\le C_\gamma m^{-1}G(x)\). Summing gives the desired difference estimate.

If instead \(\|x-y\|_1\ge m/8\), P1 bounds the difference by a fixed multiple of \(G(x)\), which is at most \(8C_\gamma\|x-y\|_1G(x)/m\). Finally \(\|x\|_\infty\le8m\) changes \(m^{-1}\) to at most \(8\|x\|_\infty^{-1}\). This proves P2 for every pair of annular points. There is no assumption that a long coordinate path avoids the inner hole.

**P3.** The annulus between \(m\) and \(2m\) has at least \(cm^3\) sites. Each has covariance at least \(q(Bm)\). Therefore (RR11) gives
\[
\chi_{2m}-\chi_m\ge c_\gamma\chi_m.
\]

**P4.** First \(G(x)\ge q(dm)\ge q(Bm)\ge c_\gamma\chi_m/m^3\) for \(x\in\Lambda_m\). Let \(s\) be a fixed positive integer. If \(y\notin\Lambda_{dsm}\), then for every \(z\in\Lambda_{sm}\),
\[
G(z)\ge q(\|z\|_1)\ge q(dsm)
\ge q(\|y\|_\infty)\ge G(y).
\]
Summing over \(z\) and applying the single sliding bound yields
\[
G(y)\le\frac{\chi_{sm}}{|\Lambda_{sm}|}
\le\frac{C}{s}\frac{\chi_m}{m^3}
\le\frac{C_\gamma}{s}G(x).
\]
Choose \(s\) once so that the last coefficient is at most \(1/2\). This controls every farther exterior point; the argument has no upper cutoff tied to \(Q\). Increasing the common regularity constant accommodates \(ds\).

The optional fixed-ratio extraction is also correct. Since the selected radii are dyadic, after keeping one radius a greedy procedure discards only a bounded number, depending on \(F\), before the next radius at factor at least \(F\). A fixed fraction of the logarithmic count survives.

## 6. Exact annular denominator cancellation

At a selected regular radius \(R\), set \(g_R=G(Re_1)\). P3 and P1 give
\[
\chi_R\le C_\gamma(\chi_{2R}-\chi_R)
\le C_\gamma R^3g_R.
\tag{RR13}
\]
The same comparison controls \(\chi_{4R}\): its interior \(R\)-cube is handled by (RR13), and the remaining shell by P1. If \(N\ge R\), then
\[
\frac{\chi_N/N^3}{g_R}
\le C_\gamma\frac{\chi_N}{N^3}\frac{R^3}{\chi_R}
\le C_\gamma\frac{R}{N}.
\tag{RR14}
\]
The last step is exactly \(\chi_N/N^2\le C_{\rm sl}\chi_R/R^2\). It is not the reverse sliding inequality. This is the normalizer cancellation needed when an additive positive-field error of size \(C\chi_N/N^3\) is divided by an ordinary annular leg comparable to \(g_R\).

There is no assumption that all radii have comparable covariance, that \(G(Re_1)\) has an exact power, or that a ghost graph enjoys reflection symmetry. The regularity belongs to the unchanged ordinary critical covariance and is used before the perturbative comparison.

## 7. Consequence for the proposed hierarchy, and its precise status

The source and radial branches independently checked the author's proposed annular cancellation during development. The probabilistic companion needs a hierarchy
\[
n\le N^\delta,\qquad r=N^\alpha,\qquad M=N^\beta,
\qquad 2\delta<\alpha,\quad \gamma\alpha<\beta<1.
\]
For every fixed \(\delta<1/3\), choose \(\gamma>3/2\) sufficiently close to \(3/2\) that \(2\gamma\delta<1\), then choose \(\alpha\) and \(\beta\) strictly between the indicated endpoints. Thus the scale hierarchy is feasible. Applying the present theorem with an upper cutoff that is a fixed multiple of \(M\) is permitted, because the strict exponent inequality absorbs that fixed factor for large \(N\).

This checks the scale availability and the algebra of the prospective exponent range. It is not a substitute for the complete ghost-current switching, second-moment, field-removal, and local-law comparison proof. Those probabilistic obligations are recorded and reviewed separately. In particular, regular-scale abundance alone is not a local current convergence theorem and gives no signed first-moment cancellation in the centered scale response.

## 8. Source audit, collaboration and remaining obligations

The author file and the own susceptibility-growth adoption review were read completely. The own radius-memory review was also read completely, including its finite transfer reconstruction; only its quadratic-transverse input is used here. The read-only peer adaptive-spectral note was read through lines 1--205 to recheck its additive gradient and floor buffer; this is a section-level read, not a claim of complete peer-note adoption. The exact byte fingerprints and scopes are in the companion JSON.

The primary pages were reopened at their explicit versions. For [Aizenman--Duminil-Copin, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), the freshly inspected scopes include Proposition 5.3, equations (5.16)--(5.17), Theorem 5.6 with (5.24), and the complete displayed gradient and regular-scale arguments (5.47)--(5.55). For [Panis, arXiv:2406.15243v1](https://arxiv.org/html/2406.15243v1), Definition 5.2 and Theorem 5.3 were checked directly. The latter uses the outer annular factor eight and lists the shell-growth property before the exterior-drop property; the author consistently uses that order.

The earlier primary sliding-proof normalization issue is already repaired in the retained native audit; this review uses the correct theorem and one all-ratio application at a time. The primary general theorem's exponent greater than two is not changed by attribution. The new exponent greater than \(3/2\) follows from the author's explicit critical counting proof with the stronger native susceptibility input.

The reviewer first sent a developmental audit of the moving-start count, a two-case P2 construction, and the exterior P4 estimate. The final author manuscript independently incorporates sufficient slack and was then read in full; this final verdict concerns its frozen bytes. No part of another research unit was edited. No executable mathematical test, current truncation, simulation, or numerical estimate was used; byte checks establish source identity only.

The result supplies a rigorously quantified regular-annulus input. A fixed pure-power variance amplitude, persistent non-Gaussian witness at the target normalization, a unique full field law, the final Osterwalder--Schrader conjunction and Möbius covariance remain unproved by this manuscript.

Formatting revision after independent amplitude read: restored the missing backslash before `qquad` in (RR2). The mathematical statement and the reviewed author bytes are unchanged.
