# Real-response branch handoff

Date: 2026-10-09, Asia/Shanghai. Agent: `real_response`. Read-only remote baseline: `27f594bc58edea146ca5e5fe31786d3809807ef5`. Owned file: [real-response.md](../work/real-response.md). No shared file, other unit, remote ref, or published object was modified by this branch.

## Completed read

Read in full the unit's `ENTRY.md`, `input/problem.md`, and `input/README.md` through the GitHub connector at the pinned baseline. Read and checked the pertinent full proofs in the older Lee–Yang certificate/local response and the unit 3.3.1 magnetic saturation/resolvent notes. The microscopic saturation bound and all-zero lower response are imported and rederived, not presented as new discoveries.

## Main derivation

For a positive finite source in the actual free state, define the exact finite free-cube local slope

\[
B_R(w)=\sum_{x,y}w_xw_y
\mathbf1_{\{y-x\in\Lambda_R\}}
\langle\sigma_0\sigma_{y-x}\rangle_{\Lambda_R}^{\mathrm f}.
\]

Condition each translated R-cube in an outer free box, dominate its boundary by plus, then use GHS to lower all source and boundary fields to zero in its covariance derivative. This gives \(m_w(h)\le Wb_R+hB_R(w)\). No target boundary condition is changed.

Combine with \(m_w(h)\ge Vh/(1+Dh^2/(6V))\). Writing \(r=B_R/V<1\) and \(H(r)=\sup_{s\ge0}\{s/(1+s^2)-rs\}\), the result is

\[
D/V^2\ge6H(r)^2V/(W^2b_R^2).
\]

The general coarse coefficient is \((8/9)(1-r)^3\). For \(r\le1/2\), evaluation at \(s=1/\sqrt3\) gives the cleaner coefficient \(1/8\). The latter strengthening and all-real-N formulation were adopted after the root's review message.

For \(w_{N,x}=f(x/N)\), all real \(N\to\infty\), choose \(R_N=\lfloor\alpha_f\sqrt{\chi_N}\rfloor\). The actual critical covariance bounds imply \(B_{R_N}/V_N\le1/2\) for small fixed \(\alpha_f\). Hence

\[
D_N/V_N^2\ge c_f\chi_N/(N^3b_{R_N}^2).
\]

Qualitative critical continuity makes \(b_{R_N}\to0\). The new feature is the explicit boundary amplitude; the ratio-divergence consequence itself may already follow from native-capacity work. No dominance over that other mechanism is claimed.

The same exact six-pair separation budget as in unit 3.3.1 yields

\[
\delta_N^{\rm sep}(s)\ge
N^{-3}[c_f\chi_N/b_{R_N}^2-C_f(2s+1)^3]_+.
\]

## Primary source receipt

Opened and read Aizenman–Duminil-Copin–Sidoravicius, *Random Currents and Continuity of Ising Model's Spontaneous Magnetization*, author PDF

https://www.unige.ch/~duminil/publi/Ising3d.pdf

The relevant source is Section 1.4, especially Corollary 1.4 and the nearest-neighbor application; Section 1.1 defines plus-boundary infinite-volume magnetization. Only \(b_R\downarrow0\) at the specified critical point is adopted. The paper does not provide a decay rate used here. The browsing source reference returned to this branch was `turn24view0`; the root should reopen the URL before using a rendered chat citation.

The GHS statement in Lebowitz 1974, (1.8), was directly retrieved from the indexed text of the author-hosted original

https://cmsr.rutgers.edu/images/people/lebowitz_joel/publications/jll.pub_101.pdf

Its explicit PDF-open attempt timed out, but the primary indexed text states the needed nonpositive third Ursell function for ferromagnetic pair interactions and nonnegative fields. No uninspected higher-order theorem was adopted.

Inspected Aizenman–Fernández 1986's author PDF, Section 1.1:

https://webspace.science.uu.nl/~ferna107/papers/_86_Aiz_Fern_highd.pdf

The magnetic upper bounds there require bubble control not supplied for the nearest-neighbor 3D model; the source explicitly records this limitation. This is a rejected direct application, not a conclusion that no later literature contains useful field estimates.

## Remaining input

A radius sequence with local susceptibility fraction at most \(\theta<1\) and bounded normalized plus-boundary response \(W_Nb_R/\sqrt{V_N}\) would give an independent positive amplitude. For the proved radius, the missing estimate is \(b_{R_N}^2\lesssim\chi_N/N^3\). Qualitative continuity is insufficient. Gaussianization would force the normalized boundary response to diverge at every radius sequence retaining \(r_R\le\theta\), quantitatively as the reciprocal square root of the fourth defect.

The parent develops a complementary fully finite certificate and organizes independent review and exact checking. This branch has not independently certified those later additions.
