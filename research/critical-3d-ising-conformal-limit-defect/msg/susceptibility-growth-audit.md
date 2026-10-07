# Audit of the all-scale susceptibility bound

Date: 2026-10-08. The requested all-scale input is valid for the prescribed critical three-dimensional nearest-neighbor Ising free state. In fact the original peer unit proves the stronger statement

\[
\boxed{
cR^{4/3}\le\chi_R\le CR^2,
\qquad
\frac{\chi_R}{R^{4/3}}\longrightarrow\infty.
}
\tag{SG1}
\]

The first pair of inequalities holds for every integer \(R\ge1\), with positive constants depending on the fixed model and its coupling convention. The limit holds through every integer scale. Defining \(\chi_R=\chi_{\lfloor R\rfloor}\) extends both statements, after a constant adjustment, to all real \(R\ge1\).

This audit read the relevant peer notes and independently reconstructed their scalar arguments. It reopened the exact primary theorem statements and state definitions in their archived TeX and arXiv HTML. No peer file was changed, no numerical checker was rerun, and no commit was made.

## Definition and source

Throughout,

\[
G(x)=\langle\sigma_0\sigma_x\rangle_{\beta_c}^{\mathrm f},
\quad q(k)=G(ke_1),
\quad
\chi_R=\sum_{\|x\|_\infty\le R}G(x),
\quad H_R=\sum_{k=0}^R(k+2)q(k).
\tag{SG2}
\]

The covariance is that of the fixed infinite-volume critical free state. The radius truncates the sum; it does not replace that state with a finite-box Gibbs measure. There is no selected regular-scale sequence in (SG1).

The current local source identities are:

| Source | Git blob |
| --- | --- |
| [Original susceptibility proof](../../critical-3d-ising-conformal-limit/work/susceptibility-bound.md) | `4e52753101323f8d104c95965d2e9829aebdff97` |
| [Strict growth proof](../../critical-3d-ising-conformal-limit/work/susceptibility-growth-refinement.md) | `291f4e8547cb2201c2b0be9a8de993ea032d4d8b` |
| [Related annular refinement](../../critical-3d-ising-conformal-limit/work/annular-growth-refinement.md) | `5f4127727b6803b9380ab2b87d1ea5cd6a348c8a` |
| [Independent adoption review in unit 3.3.2](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-susceptibility-growth-adoption.md) | `22771a99697143861cf82558d14db4f56ecc305f` |
| [Archived Duminil-Copin–Panis TeX](../../critical-3d-ising-conformal-limit/input/arxiv/2404.05700v2/source/mainv3.tex) | `7e18b97eb4538fc1d83ae9ba254943aa3584d56c` |
| [Archived Aizenman–Duminil-Copin TeX](../../critical-3d-ising-conformal-limit/input/arxiv/1912.07973v4/source/4D_triviality_June_2021_final.tex) | `4a7775548d758d56ab0d6e93a64aa1cf1ab923bf` |

The original proofs, rather than the later even-port citation, are the adoption source. Their current blobs agree with the earlier independent adoption review's pinned versions. No novelty claim is made.

## Primary input

The first three inputs are the MMS comparisons and ordinary infrared bound:

\[
q(\|x\|_1)\le G(x)\le q(\|x\|_\infty),
\qquad q(k+1)\le q(k),
\qquad q(k)\le\frac{C}{k+1}.
\tag{SG3}
\]

These are recorded in the footnote accompanying (1.6) of [Duminil-Copin–Panis, arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2). Their model definition uses only interactions internal to the finite domain, then takes its infinite-volume weak limit, matching the required free state.

The same paper's Theorem 1.3, equation (1.13), gives in dimension three

\[
q(n)\ge\frac{c}{\chi_{4n}+nH_{4n}}
\quad\text{for every sufficiently large integer }n.
\tag{SG4}
\]

The published quantifier is \(N_1\le n\le L(\beta)\). Definition 1.1 explicitly gives \(L(\beta_c)=\infty\), so it covers every sufficiently large scale at criticality. The factor \(\beta_c^{-1}\) is absorbed into the fixed positive constant. The source's proof through (1.19) was checked for the denominator and axial reindexing. A fixed alternative convention that counts each nearest-neighbor edge twice changes the critical parameter and constants, not this conclusion.

The constant \(R^{4/3}\) lower bound needs no additional infrared theorem. The strict divergence uses [Aizenman–Duminil-Copin, arXiv:1912.07973v4, Theorem 5.6, equation (5.24)](https://arxiv.org/html/1912.07973v4#S5.Thmtheorem6):

\[
\frac{\chi_L}{L^2}
\le C_{\rm sl}\frac{\chi_K}{K^2}
\quad(L\ge K\ge1).
\tag{SG5}
\]

Its stated scope is every nearest-neighbor ferromagnet in dimension \(d>2\), for \(\beta\le\beta_c\), so the title's four-dimensional triviality theorem does not restrict this auxiliary result to \(d=4\). Its susceptibility is the same infinite-state box sum. At the fixed critical Ising parameter its factor \(C(d)/\beta_c\) is a scale-independent constant. The archived labels are `prop_mon_chi` and `eq:multi chi`. The theorem statement is the imported input; this audit does not reprove its spectral/Fourier argument.

## All-scale proof

Put \(F_N=\sum_{k=0}^N(k+1)^2q(k)\). The \(\ell^1\) shell of radius \(k\le N\) lies in the \(\ell^\infty\) box of radius \(N\), and has order \((k+1)^2\) sites. Applying the lower MMS comparison there, and the upper MMS comparison on \(\ell^\infty\) shells, gives

\[
cF_N\le\chi_N\le CF_N,
\qquad N^3q(N)\le C\chi_N,
\qquad \chi_N\le CN^2.
\tag{SG6}
\]

For \(1\le r\le N\), the initial segment of \(H_N\) is at most \(Cr\) by (SG3). On its remaining segment, \((k+2)\le C(k+1)^2/r\), so (SG6) gives

\[
H_N\le C\left(r+\frac{\chi_N}{r}\right)
\le C'\sqrt{\chi_N}
\tag{SG7}
\]

after choosing \(r\) comparable to \(\sqrt{\chi_N}\). If that cutoff exceeds \(N\), the direct bound \(H_N\le C(N+1)\) gives the same result. The fact \(\chi_N\ge G(0)=1\) handles rounding and the finite small-scale adjustment.

For \(X=\chi_{4n}\), equations (SG4), (SG6), and (SG7) imply

\[
\frac{c}{X+n\sqrt X}\le q(n)\le\frac{CX}{n^3},
\qquad
cn^3\le X^2+nX^{3/2}.
\tag{SG8}
\]

Since \(X\le Cn^2\), the first term in the last expression is at most a constant times the second. Thus \(X^{3/2}\ge cn^2\), or \(\chi_{4n}\ge cn^{4/3}\). Given any sufficiently large \(N\), take \(n=\lfloor N/4\rfloor\). Then \(4n\le N\) and \(n\asymp N\), so monotonicity gives \(\chi_N\ge c'N^{4/3}\). Reduce the constant once to include the finitely many remaining \(N\ge1\). This proves the all-scale lower bound without a regular-scale argument, a scaling limit, or any hub estimate.

## Strict refinement

Write \(a_K=\chi_K/K^2\). Combining (SG5) with (SG6) gives

\[
q(k)\le C\frac{a_K}{k+1}\quad(k\ge K).
\]

Split \(H_N\) at \(K\) and at a second cutoff \(r\). The same estimate as before gives

\[
H_N\le H_K+Ca_Kr+C\chi_N/r.
\]

The optimum \(r_*=(\chi_N/a_K)^{1/2}\) is at least \(K\), because \(\chi_N\ge\chi_K=a_KK^2\). If \(r_*\le N\), round it to an integer. If \(r_*>N\), use the direct estimate \(H_N-H_K\le Ca_KN\le C\sqrt{a_K\chi_N}\). Consequently, uniformly for \(1\le K\le N\),

\[
H_N\le H_K+C\sqrt{a_K\chi_N}.
\tag{SG9}
\]

Suppose \(\chi_N/N^{4/3}\) did not tend to infinity. Then there would be a finite \(M\) and \(N_j\to\infty\) with \(\chi_{N_j}\le MN_j^{4/3}\). In particular \(a_{N_j}\to0\). Equation (SG5) implies \(a_N\to0\) through every scale: choose one sufficiently small subsequential value and apply its upper comparison to every later \(N\).

For fixed \(K\), divide (SG9) by \(\sqrt{\chi_N}\) and take \(N\to\infty\). The fixed term vanishes by the already proved growth of \(\chi_N\), leaving an upper limit at most \(C\sqrt{a_K}\). Then let \(K\to\infty\). This proves

\[
H_N=o(\sqrt{\chi_N}).
\tag{SG10}
\]

Put \(n_j=\lfloor N_j/4\rfloor\) and \(X_j=\chi_{4n_j}\le CMn_j^{4/3}\). Before using (SG7), the same calculation as (SG8) gives

\[
c\le\frac{X_j^2}{n_j^3}
 +\frac{X_jH_{4n_j}}{n_j^2}.
\]

The first term is \(O(M^2n_j^{-1/3})\). The second equals

\[
\left(\frac{X_j}{n_j^{4/3}}\right)^{3/2}
\frac{H_{4n_j}}{\sqrt{X_j}},
\]

which tends to zero by (SG10). This contradiction proves the strict limit in (SG1). It gives no explicit rate for the divergent factor and no larger fixed polynomial exponent.

## Hub-envelope consequence

This audit does not certify the parent's separate geometric/GKS hub estimate. It establishes the susceptibility substitution available once that estimate has been proved with a constant uniform over its stated hubs and source family. If

\[
0\le\mathcal E_R(h)\le C\frac{R}{\chi_R}
\quad\text{uniformly in the allowed hub }h,
\tag{SG11}
\]

then (SG1) proves

\[
\boxed{
\sup_h\mathcal E_R(h)=o(R^{-1/3}).
}
\tag{SG12}
\]

The constant lower bound alone would already give \(O(R^{-1/3})\). More explicitly, define \(\ell(R)=\chi_R/R^{4/3}\to\infty\). For any finite nonnegative packet weights \(\alpha_{R,j}\),

\[
\sum_j\alpha_{R,j}\mathcal E_R(h_{R,j})
\le\frac{CR^{-1/3}}{\ell(R)}\sum_j\alpha_{R,j}.
\tag{SG13}
\]

Therefore a total packet coefficient mass \(O(R^{1/3})\) still gives a vanishing aggregate, without an independence assumption. A larger explicit packet budget cannot be deduced from an unquantified divergence of \(\ell(R)\). This statement concerns whichever nonnegative envelope satisfies (SG11), not the actual fourth cumulant unless that comparison is separately proved.

## Audit scope

The lower bound is an unconditional consequence for the original state, not an assumption of a pure power and not the selected-scale \(R^{3/2}\) contact estimate. Nothing here gives \(\chi_R\asymp R^{4/3}\), an all-scale \(R^{3/2}\) lower bound, or a pointwise covariance power stronger than the cited inputs. A critical exponent, non-Gaussian limit, and conformal covariance remain separate questions. The strict little-o statement is used only at the fixed critical parameter; it is not imported uniformly over a near-critical temperature window.

The constant-power proof and strict refinement both passed a separate independent review. That review reopened the primary theorems online and in the archived TeX, checked the state definition and denominator, verified the dimension-three and critical scope of (SG5), and independently followed the cutoff optimization, floor handling, and order of limits. No correction was required. The primary spectral/Fourier theorem remains an attributed published input; no additional hypothesis was found in its use here.
