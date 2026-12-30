# Two further deductions from the actual monotone magnetic row

Unit Ising 3.3.2. Formation author: /root/magnetic_envelope_review. Date: 2026-10-12 UTC. These are separate author-side deductions after the independent review of
M1--M21. They have their own [complete independent review](review-magnetic-small-loss-and-vertex-envelope.md)
by `even_source_review`, and do not change the original M authorship or review.
Root read the complete proof. The original conformal-limit problem remains open.

Use exactly [M1's](monotone-magnetic-loss-envelope.md) finite measure \(\nu\), its mass \(D\), original full loss \(r\), actual \(\epsilon\le\delta\), and inverse-loss row \(\mathcal J\). Hold the actual admissible \(R,s\) fixed unless a scale limit is written.

## 1. A concrete small-loss alternative

Let \(0<\delta\le1/4\), and put

\[
 a_s=\frac1{s+4/3},\qquad c_{\rm G}=\sqrt{\pi/2},\qquad
 \eta=\left[\frac{2\epsilon}{3}
                  \log\left(\frac{4D}{a_s}\right)\right]^{1/2}.
 \tag{D1}
\]

For the actual model \(\epsilon>0\) at each fixed \(R,\beta_R\). This follows already by comparing the raw fourth deficit with the independent-spin model: \(K_{\beta_R,R}\ge2\sum_xw_R(x)^4>0\). The formula also has a harmless limiting interpretation if an abstract zero-error kernel is considered. The logarithm is positive: M8 and the lower response at \(u=\delta^{-1/2}\) give \(D\ge a_s\).

The following disjunction is forced in the original row:

\[
 \boxed{\quad
 \mathcal J\ge\frac{a_s}{4c_{\rm G}\sqrt\delta}
 \quad\text{or}\quad
 \nu(r<\eta)>\frac{a_s}{2}.
 \quad}
 \tag{D2}
\]

Indeed, if the first inequality fails, M16 implies
\(\mathcal T>3a_s/4\). For every \(\eta>0\), splitting the actual measure at \(r<\eta\) gives
\(\mathcal T\le\nu(r<\eta)+D e^{-3\eta^2/(2\epsilon)}\).
With D1 the second term is \(a_s/4\), proving D2. If \(\eta>1\), the second assertion is a weak whole-row assertion; no small-loss information is claimed in that regime.

Along any fixed-\(s\) family with \(\delta\to0\) and
\(\sqrt\delta\,\mathcal J\to0\), one has \(D\le\mathcal J=o(\delta^{-1/2})\), hence

\[
 \eta=O_s\!\left(\sqrt{\delta\log(1/\delta)}\right)\longrightarrow0.
 \tag{D3}
\]

Thus at least \(a_s/2\) units of the actual unnormalized row must lie at vanishing full deletion loss on that family. In the probability row \(\nu/D\), the corresponding lower bound is \(a_s/(2D)\), which need not stay positive. The normalizer must not be dropped.

This sharpens the description of the unpaid part: if \(\mathcal J\) grows more slowly than \(\delta^{-1/2}\), the original small-loss sector cannot disappear merely because the critical raw fourth error tends to zero. It does not provide a lower-tail upper bound or unconditional information on the actual critical deficit.

## 2. A finite all-amplitude certificate retaining the old vertex factor

There is an available way to remove the artificial infinite-amplitude plateau if an additional observable is kept. This uses the old independent-vertex cosh factor already present in ZCC3 and ZCC7, not a new current domination theorem.

For a finite graph \(H\), deterministic component vertex set \(C\), and \(D_H=H\setminus C\), nonnegative-field GKS gives

\[
 L_H(b)\ge L_{D_H}(b_{D_H})\prod_{x\in C}\cosh b_x .
 \tag{D4}
\]

To verify the normalization, first keep the induced couplings on \(D_H\) and isolate the \(C\) spins. Compare magnetizations along the field path \(t b\), \(0\le t\le1\), as all missing nonnegative couplings are restored. Integrating the coordinatewise nonnegative magnetization difference proves D4 for the zero-field-normalized Laplace transforms. Equivalently, the old positive activity expansion has \(\Xi_H\ge\Xi_{D_H}\), while its cosh factors separate exactly.

At homogeneous field \(b=(v/\sqrt{C_R})\mathbf1\), D4 implies

\[
 {\cal R}_{H,b}(C)^2
 \le \operatorname{sech}(v/\sqrt{C_R})^{2N},
 \qquad N=|C|\ge1 .
 \tag{D5}
\]

Combine D5 with M3 at each deterministic component. The common true ratio is bounded by the minimum of the two upper bounds; the two different ratios need not be compared to one another. At fixed \(\beta_R,R,u\), EFNR20's complete-component passage treats \(N\) exactly and every kernel is bounded by one, so the following actual infinite-volume row bound follows:

\[
 q_R(s,u)\le
 \frac1u\,\nu\!\left(
   \int_0^u\min\{H_\epsilon(v,r),
     \operatorname{sech}(v/\sqrt{C_R})^{2N}\}\,dv\right).
 \tag{D6}
\]

For \(\epsilon>0\), split the integral at \(b_\epsilon(r)=\sqrt{3r/\epsilon}\). On the first part use the Gaussian bound from M5. On the second part set \(A=3r^2/(2\epsilon)\) and use

\[
 \min\{e^{-A},\operatorname{sech}(v/\sqrt{C_R})^{2N}\}
 \le e^{-A/2}\operatorname{sech}(v/\sqrt{C_R})^{N}.
\]

Since

\[
 c_N:=\int_0^\infty\operatorname{sech}(t)^N\,dt
 =\frac{\sqrt\pi\,\Gamma(N/2)}{2\Gamma((N+1)/2)}
 \le\frac\pi2 \qquad(N\ge1),
 \tag{D7}
\]

one obtains the finite original inverse-field certificate

\[
 \boxed{\quad
 q_R(s,u)\le
 \frac1u\left[
   \sqrt{\pi/2}\,\mathcal J_R(s)
   +\sqrt{C_R}\,
       \nu\!\left(c_N e^{-3r^2/(4\epsilon)}\right)\right].
 \quad}
 \tag{D8}
\]

The beta-integral evaluation in D7 follows by \(y=\tanh t\); its bound follows from \(\operatorname{sech}^N t\le\operatorname{sech}t\). The new row is finite because \(\nu(1)=D<\infty\). For \(\epsilon=0\), take the second term to be zero and use M's pure Gaussian bound, which is sharper than the displayed first coefficient.

Unlike the saturated M11 expression, D8 decays as \(u^{-1}\) for every fixed \(R,s\), with no unremoved plateau. The price is the exact positive row
\(\sqrt{C_R}\nu(c_Ne^{-3r^2/(4\epsilon)})\). Its smallness in a growing-\(R\) family is unproved. Replacing it by zero would be invalid; replacing \(N\) by an FK cluster mass would change the object. The stronger old ZCC regional-odd factor is also available, but is not needed to prove D8 and is not claimed newly estimated here.

At \(u=\delta_R^{-1/2}\), the lower response and D8 force the whole bracket to be at least \(a_s\delta_R^{-1/2}\). This is a further exact compatibility requirement on the original current geometry, not a paid upper estimate. It offers a concrete quantity for subsequent comparison if an actual joint control of \(r\) and the same component's cardinality becomes available.

## 3. Sources and useful limits

D1--D3 use the reviewed M11--M16 and their original LNR/EFNR conventions. D4 is the elementary cosh part of the own ZCC positive activity representation, [zero-field complete-component response](https://github.com/TheorySwampland/ising-model/blob/34a52b18a51842d9b1ecde276df4c6f42626d4ab/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/zero-field-complete-component-response.md), Git blob 8eb785064936b2f29383ca6025a00cf3a0e805c0. Its definitions and ZCC3--7 were directly read, and the later headings and vertex-cost formulas were checked for bounded deduplication. No whole ZCC re-review or new priority for that factor is claimed.

The initial thought that this cosh factor might itself be new was discarded immediately after the source check found it explicitly in ZCC. The new content recorded here is only its literal minimum with the frozen full-loss kernel and the resulting finite integral D8. This note performs no numerical search, invokes no derivative of an infinite partition quotient, and supplies no uniform-\(\mathcal J\), susceptibility-amplitude, non-Gaussianity or conformal-limit theorem.
