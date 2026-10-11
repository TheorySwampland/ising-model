# Read-only audit of native pole weight and thermal mass scaling

Date: 2026-10-11 UTC. Actor: /root/oct11_efn_recovery, Ising 3.3.2. This is a new, scoped source and applicability audit requested by /root; it is not a retrospective review ticket for the whole unit-3 ancestry. The original critical non-Gaussian conformal-limit problem remains **OPEN**.

## Finding and exact scope

The fixed-subcritical Ising pole input used by native-spectral-scaling.md is supported by the cited primary source and its Ising Ruelle-operator derivation. I reconstructed the new finite-temperature comparison, the Lipschitz argument, the almost-everywhere mass derivative bound, and the passage from moving pole weights to the critical residue. I found no mandatory repair in that scoped chain. The claimed strict mass-amplitude conclusion follows from this chain together with the explicitly inherited momentum and homogeneous-window interfaces described below. It does **not** determine the sign of \(A_c\), prove an anomalous exponent, or complete the original problem.

The immutable repository source is commit 36dd5e1c01205d9a62dc71c9704ccd316e4aabaa, root tree 58ef0481e30f608a949236158d19cb06fa719d63, unit-3 tree cea34f8913e5b5f71d29fea7d9382a6bd8bcf6e7. Its commit message is “Ising 3: derive strict thermal mass amplitude and native responses”. The spectral manuscript itself is dated 2026-10-12 and names baseline 10ca00b7; those source labels are retained, not substituted for this audit's actual date. No remote write was made.

I freshly fetched and fully read the 817-byte root AGENTS.md, the unit-3 ENTRY.md, its exact input/problem.md, and the following three complete mathematical manuscripts at that commit. All saved repository bodies match the Git blob identities returned by GitHub. Source identities, retrieval records, primary-file identities, and exact reading ranges are separately frozen in the accompanying ledger.

| Source | Complete body read | Git blob |
|---|---:|---|
| work/native-spectral-scaling.md | 10,549 B / 267 LF | 35f0b8e64bf3575afb8dd8b7d97153cbc7001fa9 |
| work/native-momentum-response.md | 22,427 B / 481 LF | a3c6a10b5f751081fe46129fb742319fb6c7ab23 |
| work/homogeneous-thermal-window.md | 12,431 B / 214 LF | cc442e3ceae0cc216ccecf69fcbf31055afdbd11 |

Primary reading was from the official author PDFs: [CIV04](https://www.unige.ch/math/folks/velenik/papers/CIV04.pdf), *Random path representation and sharp correlations asymptotics at high-temperatures*, and [CIV03a](https://www.unige.ch/math/folks/velenik/papers/CIV03a.pdf), *Ornstein-Zernike Theory for Finite Range Ising Models Above Tc*. For CIV04 I read the model and relevant theorem statements, all of §§3 and 5, and visually checked printed pages 20–22, including the complete Ising paragraph. For CIV03a I read the continuous text from §1.1 through §5.5 and the references. This includes the path representation, mass-gap proof, decoupling, reduction to Ruelle operators, Theorem 4.1 and its proof, and analytic perturbation. Reading that larger text does not certify every theorem in it or its entire external bibliography; the imported statement here is the fixed-temperature pole theorem.

I was not a spectral-manuscript author. Before completing this audit I had a scope report from the thermal agent, including its assertion that it had not followed the spectral primary sources. That message is provenance information, not an inherited review vote. I did not modify the unit-3 files or the previously frozen EFNR/CEV materials. All mathematical work below is analytic; only document retrieval, PDF extraction/rendering, text/JSON creation, copying, and file-identity operations were executed.

## What the primary pole theorem supplies

CIV04 Theorem 5.1 and its final Ising paragraph concern each fixed subcritical finite-range ferromagnetic Ising model. The original positive, nearest-neighbor cubic model is included. Near transverse momentum zero, the mixed Fourier–Laplace transform has a simple pole at the axis mass. The Ising argument uses the isolated, simple leading Ruelle eigenvalue; CIV03a Theorem 4.1 and §§3.2–3.3, 5.4 provide the necessary operator setting. The relevant exponential tail, spectral gap, and analytic neighborhood are fixed-\(\beta\) quantities. No critical-uniform positive pole weight is stated or obtained from them.

For the particular zero-transverse-momentum use here, this yields the needed nonzero singularity at \(s=m_\beta>0\). Positive transfer spectral measure then fixes its sign. The conversion to the Stieltjes variable is locally nonsingular at every fixed \(0<\beta<\beta_c\):

\[
\lambda=-2(\cosh s-1),\qquad
\lambda+\tau_\beta=2\sinh(m_\beta)(m_\beta-s)+o(m_\beta-s).
\]

Thus a simple pole in the physical transform gives the strictly positive atom \(Z_\beta=\nu_\beta\{\tau_\beta\}\). The factor \(2\sinh m_\beta\) itself tends to zero at criticality. A statement about a fixed-\(\beta\) pole cannot silently be converted into a lower bound on \(Z_\beta\) as \(\beta\) approaches criticality. Neither a whole moderate-deviation local limit theorem nor uniformity in \(\beta\) is needed for this application.

## Reconstruction of the spectral manuscript

Throughout this section \(\tau\) means the manuscript's squared lattice mass \(2(\cosh m-1)\), not the reference-weighted measure denoted by \(\tau\) elsewhere in the momentum source. Its natural temperature domain is \(0<\beta<\beta_c\); the decoupled endpoint \(\beta=0\), where this finite mass parametrization degenerates, is unnecessary.

**Equations (1), (2), (7), (8): actual measure and endpoint.** The positive transfer measure represents \(c_{\beta,n}=\sum_zG_\beta(n,z)\) as moments of \(r\in[0,1]\). The fixed-temperature pole/OZ identification makes its exponential rate the axis mass. Therefore its upper support point is \(e^{-m_\beta}\), and \(t=(1-r)^2/r\) places the Stieltjes support in \([\tau_\beta,\infty)\). The transform at \(0\le s<m_\beta\) is the same positive sum as \(S_\beta(-2(\cosh s-1))\). With \(d\widehat\nu_\beta=(1+t)^{-1}d\nu_\beta\), the kernel \(h(1+t)/(t-\tau_\beta+h)\) is bounded for \(0<h\le1\), on this fixed support, by a constant depending on \(\tau\). Dominated convergence gives \(hS_\beta(-\tau_\beta+h)\to Z_\beta\), including the harmless constant term. Inversion gives the second limit in (8). The simple pole makes \(Z_\beta>0\); total unweighted mass need not be finite.

**Equation (9): critical endpoint.** GKS gives the displayed supermultiplicativity of the positive axis two-point function, so its negative logarithm has the stated infimum formula. At each fixed lattice separation the increasing-temperature limit is the prescribed free critical correlation. The inherited bound \(G_c(ne_1)\ge c(1+n)^{-2}\) forces the limiting infimum to zero. Hence \(m_\beta\downarrow0\) and \(\tau_\beta\to0\). This uses the actual critical correlations, not a choice of covariance subsequence.

**Equations (10)–(13): positive imaginary momentum.** Differentiating with respect to the common original bond coupling produces one covariance per unordered edge. GKS gives the lower sign; the two Lebowitz pairings sum exactly to \(G_\beta*A*G_\beta\), with \(A\) the degree-six nearest-neighbor adjacency kernel. For a fixed compact subcritical interval and \(s<m_{\beta_2}\), weighting by \(e^{sx_1}\) is positive, so Tonelli gives the convolution multiplier \(4+2\cosh s=6+u\). The corresponding weighted convolution at \(\beta_2\) is a common finite majorant. Integrating finite-free-volume derivatives before passage to infinite volume pays absolute continuity and the almost-everywhere derivative assertion in (11). Taking the reciprocal is legitimate since \(H>0\), and yields exactly

\[
0\le F_{\beta_1}(-u)-F_{\beta_2}(-u)
\le(6+u)(\beta_2-\beta_1),\qquad 0\le u<\tau_{\beta_2}.
\]

As \(u\uparrow\tau_{\beta_2}\), the second reciprocal vanishes by (8). When the two thresholds agree, both endpoint reciprocals mean their zero right-hand limits. Otherwise the first argument remains strictly inside its own domain. This verifies (13) without differentiating a pole location or residue.

**Equations (14)–(17), hence (3): Lipschitz before differentiation.** For \(\beta\ge\beta_0>0\), the physical infrared bound at \(\lambda=1\) gives finite \(M=\sup S_\beta(1)\). Write \(h=\tau_{\beta_1}-\tau_{\beta_2}>0\). On \(t\ge\tau_{\beta_1}\), \((1+t)/(t-\tau_{\beta_2})\) is decreasing and at most \((1+\tau_{\beta_1})/h\ge1\). This last inequality also covers the Stieltjes constant term. Consequently \(F_{\beta_1}(-\tau_{\beta_2})\ge h/[M(1+\tau_{\beta_1})]\). Combining with (13), and using monotonicity, proves (16) with the displayed interval constant. The case \(h=0\) is immediate; continuity extends the estimate to \(\beta_c\). At an ordinary differentiability point of this now Lipschitz function, use its forward difference and the fixed-\(\beta\) endpoint slope (8). If the derivative is zero there is nothing to divide; otherwise \(h_\delta/\delta\to-\tau'_\beta>0\). This gives the asserted

\[
0\le-\tau_\beta'\le(6+\tau_\beta)Z_\beta
\quad\text{for almost every }\beta\in(0,\beta_c).
\]

**Equation (18): integrated response.** The endpoint-limit representation makes \(Z_\beta\) measurable; joint measurability follows from the actual positive correlation sums and the continuous \(\tau\). Its atom satisfies \(Z_\beta\le(1+\tau_\beta)S_\beta(1)\le M(1+\tau_{\beta_0})\). Therefore the right side of (18) is integrable. Absolute continuity of \(\tau\), already paid by (16), permits integration of the almost-everywhere inequality. Passage to the critical endpoint uses \(\tau_{\beta_c}=0\). No smoothness or a positive lower bound on the residue in temperature has been inserted.

**Equations (19)–(21), hence (4), (5): full critical upper limit.** The momentum source supplies full weak convergence of the finite reference-weighted measures on the one-point compactification. For fixed \(\varepsilon>0\), the bounded upper-semicontinuous function \((1+t)\mathbf1_{[0,\varepsilon]}(t)\), with value zero at infinity, gives (19), including possible mass at the right endpoint. Since \(\tau\) tends to zero, the moving atom is eventually in that fixed interval, so

\[
\limsup_{\beta\uparrow\beta_c} Z_\beta
\le\nu_c\{0\}=L_c.
\]

This is a one-sided upper estimate. Using it in the interval integral (18) gives \(\limsup \tau_\beta/(\beta_c-\beta)\le6L_c\). The elementary ratio \(\tau_\beta/m_\beta^2\) tends to one. Thus (4) follows after the inherited identification \(L_c=4\pi A_c\); \(A_c=0\) gives (5). The weak convergence and asymptotic bound are full as \(\beta\) increases to \(\beta_c\), not statements along a specially selected subsequence.

**Equations (22)–(24), hence (6): positive-amplitude branch.** The homogeneous-window source supplies \((\beta_c-\beta)\chi_\beta\to\infty\) when \(A_c>0\). On the spectral support \(t\ge\tau_\beta\), \(1/t\le2/(t+\tau_\beta)\); the constant term is also bounded after multiplication by two. Hence \(\chi_\beta\le2S_\beta(\tau_\beta)\). For \(\tau_\beta\) sufficiently small this is a physical axis momentum, and the infrared bound gives \(\tau_\beta\chi_\beta\le2C\). Dividing by \((\beta_c-\beta)\chi_\beta\) proves \(\tau_\beta/(\beta_c-\beta)\to0\) in the positive branch. Together with the zero branch, this proves the manuscript's mass-amplitude conclusion without selecting either sign. The logic is an exhaustive split using \(A_c\ge0\), not a converse implication from a small mass to a vanishing critical residue.

## Inherited interfaces and quantifiers

The momentum manuscript was fully read in this audit. Its construction of an actual pointwise critical Fourier representative and the full weak limit of the axis measure depends on the corrected native inverse-flow interface from native-scale-comparison.md. Its identification \(L_c=4\pi A_c\), and the full classical covariance asymptotic, explicitly use an adopted Euclidean-radiality interface for covariance tangents. They are not consequences of cubic symmetry alone. I did not newly read or independently verify the deep DSS fourth-matrix source, the whole native-scale-comparison proof, the radiality ancestry, or the complete classical-field ancestry in this task. The spectral audit cannot replace those checks if they are required for an end-to-end certification.

The homogeneous manuscript was also fully read here, including its free-box-to-infinite-volume argument. At fixed macroscopic box size it uses raw fourth-moment monotonicity, not monotonicity of a normalized deficit, to make the box deficit vanish. Its finite capacity fourth-root inequality is used directly at the stated endpoint; changed normalizers remain in the cooling comparison. The order is fixed box, then lattice scale to infinity, then box size to infinity. GKS supplies the actual homogeneous infinite-volume variance squeeze. Thus its final input is not merely a theorem for compactly supported cooling. I did not newly audit its localization, capacity, signed-energy, or FK-envelope ancestry; the thermal agent's separate source work is not silently merged into my reading scope.

| Conclusion or input | Exact logical domain |
|---|---|
| Ising simple pole; \(Z_\beta>0\) | Every fixed \(0<\beta<\beta_c\); source constants may depend on \(\beta\) |
| Lipschitz \(\tau\) and (18) | Every fixed interval \([\beta_0,\beta_c]\), \(\beta_0>0\); the derivative bound itself is a.e. |
| \(\limsup Z_\beta\le L_c\) | Full \(\beta\uparrow\beta_c\) limit; assumes the inherited canonical axis-measure convergence |
| \(\limsup m_\beta^2/(\beta_c-\beta)\le24\pi A_c\) | Both amplitude branches; also uses inherited \(L_c=4\pi A_c\) |
| Homogeneous variance and field window | \(A_c>0\); every fixed finite \(\Lambda\) and every real scale sequence with \(N^2(\beta_c-\beta_N)\le\Lambda\) |
| \((\beta_c-\beta)\chi_\beta\to\infty\) | \(A_c>0\); a full temperature limit obtained by choosing arbitrary fixed window width after the limiting lower bound |
| \(m_\beta^2=o(\beta_c-\beta)\) | No choice of amplitude sign, once the preceding inherited interfaces hold for this model |

The last row is the manuscript's meaning of “unconditional”. It is unconditional with respect to the \(A_c=0\)/\(A_c>0\) split. My review coverage remains scoped to the newly audited source and proof chain; it does not turn previously adopted upstream statements into newly proved facts.

## Consequence for the original question and remaining bridges

The spectral conclusion does not choose the amplitude branch. A positive atom at every fixed subcritical temperature can have vanishing mass at the critical limit; (20) goes in the direction that allows this. Nor does \(m_\beta^2=o(\beta_c-\beta)\) force a correlation-length exponent larger than one half when that exponent is defined only by a logarithmic limit. For example, a slowly varying factor in \(m^2=(\beta_c-\beta)/\log(1/(\beta_c-\beta))\) has the same logarithmic exponent. This is an illustration of the inference limit, not a proposed Ising model.

The inherited full classical covariance statement already explains the relation of the positive branch to the original target. For a fixed nonzero nonnegative smooth compactly supported \(f\), it gives

\[
\operatorname{Var}\!\left(\sum_x f(x/N)\sigma_x\right)
\sim A_c I_f N^5,\qquad I_f>0.
\]

If \(A_c>0\), the original target's normalization \(cN^{\Delta_\sigma-3}\), with \(\Delta_\sigma>1/2\), therefore has variance asymptotic to \(c^2A_cI_fN^{2\Delta_\sigma-1}\to\infty\). This contradicts the required convergence to a finite second moment. Thus, under that inherited covariance theorem, the original target requires the zero-amplitude branch. This exclusion of the positive branch as a possible target normalization comes from the classical covariance input, not from the new mass theorem; the actual sign remains undecided.

A quantitative estimate forcing a bounded subsequence of \((\beta_c-\beta)\chi_\beta\) would contradict the homogeneous source's positive branch and would therefore force \(A_c=0\). Neither the spectral support bound \(\tau_\beta\chi_\beta\le2C\) nor the residue upper bound provides such an estimate: the mass can be much smaller than \(\beta_c-\beta\). A critical-uniform lower bound on \(Z_\beta\) would instead force \(L_c>0\); no such lower bound is paid by CIV04/OZ. These are concrete unfilled bridges, not conclusions of this audit.

Even after deciding \(A_c=0\), one still needs regular variation with the exact constant-power normalization in the question, full critical covariance-ratio and field-law uniqueness, a non-Gaussian witness, all required moment limits, the Osterwalder–Schrader properties, and finite-domain Möbius covariance including special conformal transformations. A constraint on the subcritical exponential mass supplies none of those steps by itself. This audit supplies a usable fixed-temperature primary interface and an explicit account of the mass theorem's domain; no new successor theorem is claimed here.
