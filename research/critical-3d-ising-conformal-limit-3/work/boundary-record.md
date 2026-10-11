# A boundary criterion for non-Gaussian tangents without a critical exponent

Written 2026-10-12. This note combines the exact block certificate in [the current branch](current-route.md) with an inherited deterministic susceptibility record. The deduction is conditional on a bounded wired-boundary ratio. It removes a pure-power hypothesis from a non-Gaussian subsequence conclusion; it does not prove the boundary premise or the complete target.

## Actual quantity and inherited record

Use the critical free infinite-volume two-point function \(G\), spatial susceptibility \(\chi_r=\sum_{|x|_\infty\le r}G(x)\), central plus-box magnetization \(m_r=\langle\sigma_0\rangle_{\Lambda_r}^{+}\), and
\[
H_*=\limsup_{r\to\infty}\frac{r^3m_r^2}{\chi_r}.
\tag{1}
\]
For a source family supported in \(\Lambda_N\), with \(0\le w_{N,x}\le a_0\) and \(W_N=\sum_xw_{N,x}\ge\kappa N^3\), retain its actual infinite-free variance \(V_N\) and physical fourth defect
\[
\delta_N=\frac{3V_N^2-\mathbb E M_N^4}{2V_N^2},
\qquad M_N=\sum_xw_{N,x}\sigma_x.
\tag{2}
\]
No source law, coupling, or normalization is changed in this note.

The precise inherited record input is GRC3, GRC6–8 of [the susceptibility record theorem](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/susceptibility-growth-and-completed-clock-powers.md), present at the input snapshot and introduced in commit a7820ca3. Put
\[
\Xi(R)=\sum_x e^{-|x|^2/(4R^2)}G(x),\quad
s_j=\log_2\Xi(2^j),\quad h_j=s_j-\eta j,
\tag{3}
\]
\[
\mathcal H_\eta=\{j\ge1:h_j>\max_{0\le i<j}h_i\},
\qquad
E_\eta=\bigcup_{j\in\mathcal H_\eta}[2^j,2^{j+1}).
\tag{4}
\]
For every fixed \(0<\eta<3/2\), this single deterministic set has
\[
\overline d_{\log}(E_\eta)\ge\frac{3/2-\eta}{3-\eta}>0.
\tag{5}
\]
For \(0<\eta<4/3\), the inherited all-scale susceptibility lower bound also gives
\[
\underline d_{\log}(E_\eta)\ge\frac{4/3-\eta}{3-\eta}>0.
\tag{6}
\]
The density conventions are \((\log T)^{-1}\int_1^T\mathbf1_E(R)\,dR/R\), with limsup or liminf. On the *same* \(E_\eta\), comparison of \(\Xi\) and \(\chi\) gives
\[
\chi_r\le C_\eta(r/N)^\eta\chi_N
\quad(1\le r\le N,\ N\in E_\eta),\qquad
\chi_N\ge c_\eta N^\eta.
\tag{7}
\]
The source's record construction, susceptibility estimate, and density proof are inherited results. They are not new claims of this note. In particular (5) is not changed into lower density for \(\eta\ge4/3\), and neither statement asserts bounded scale gaps.

## Conditional positive defect

**Proposition.** If \(H_*<\infty\), then for each fixed \(1<\eta<3/2\),
\[
\boxed{\quad
\liminf_{\substack{N\to\infty\\N\in E_\eta}}\delta_N
\ge \frac{c_{\eta,a_0,\kappa}}{1+H_*}>0.
\quad}
\tag{8}
\]
The positive lower-density conclusion is therefore available when \(1<\eta<4/3\). No exponent for \(G\), regular variation, or constant pure-power amplitude is assumed.

**Proof.** Finiteness of (1) gives, after a fixed initial scale \(s_0\),
\[
m_s\le C\sqrt{1+H_*}\,\sqrt{\chi_s}\,s^{-3/2}.
\tag{9}
\]
At a site whose distance from the boundary of \(\Lambda_r\) is \(s\), the plus-box mean is bounded by \(m_{s-1}\), with the trivial bound one in the first layers. Each distance layer has at most \(Cr^2\) sites. Write \(q_r\) for the average plus magnetization in this box. For \(r\le N\) and \(N\in E_\eta\), (7)–(9) consequently imply
\[
\begin{aligned}
q_r
&\le \frac{C_{s_0}}r+
\frac{C_\eta\sqrt{1+H_*}\sqrt{\chi_N}}{rN^{\eta/2}}
\sum_{s=1}^r s^{(\eta-3)/2}\\
&\le \frac{C_{s_0}}r+
C_\eta\sqrt{1+H_*}\sqrt{\chi_N}\,
N^{-\eta/2}r^{(\eta-3)/2}.
\end{aligned}
\tag{10}
\]
The summation uses exactly \(\eta>1\). It includes the actual wired boundary layer; a central magnetization is not substituted for the block average.

Tile the source by disjoint cubes of radius \(r=\lfloor N/k\rfloor\), keeping their full geometry and putting zero weights outside the source. Let \(A_{N,r}\) and \(B_{N,r}\) be the normalized total plus means and the sum of free block variance fractions from the current branch. Its source variance comparison \(V_N\asymp N^3\chi_N\) and the block bounds give
\[
B_{N,r}\le C\frac{\chi_{2r}}{\chi_N}\le C_\eta k^{-\eta},
\tag{11}
\]
\[
\limsup_{\substack{N\to\infty\\N\in E_\eta}}A_{N,r}^2
\le C_\eta(1+H_*)k^{3-\eta}.
\tag{12}
\]
For (11), choose \(k\ge4\), so \(2r\le N\). In (12), the squared contribution of the first term of (10) is at most \(C_{s_0}k^2N/\chi_N\), which tends to zero by the second part of (7) and \(\eta>1\).

Choose \(k\) once so that the right side of (11) is at most \(1/2\). The exact finite block certificate
\[
\delta_N\ge \frac29\frac{(1-B_{N,r})^3}{A_{N,r}^2}
\tag{13}
\]
then proves (8). Every choice is made from deterministic scales and correlations, before any spin observation. Adjacent cubes are allowed by the iterated conditional-expectation proof of (13); no seam deletion cost has been omitted. \(\square\)

## Field consequence and unresolved input

Take a fixed nonzero nonnegative compact smooth profile supported in the unit cube. It belongs to the stated diffuse source class with the same scale \(N\). Its variance-normalized fields are tight in the inherited Schwartz-dual topology and have uniform mixed moments. Select a sequence \(N_j\in E_\eta\) tending to infinity and a field-law convergent subsequence. Equation (8) passes to its normalized source's fourth moment. That marginal has variance one and fourth moment at most \(3-2c/(1+H_*)<3\), hence is non-Gaussian.

This is an existence statement for a non-Gaussian normalized tangent **conditional on (1)**. It supplies neither a fixed pure-power normalization nor uniqueness of that tangent. It does not identify a value of \(\Delta_\sigma\), prove all-scale non-Gaussianity outside the record family, or provide conformal covariance.

The unproved boundary statement \(H_*<\infty\) has not become easier by selecting a record: it would already imply a polynomial one-arm upper bound through the infrared estimate \(\chi_r\lesssim r^2\). The current branch records the primary-source scope of that unresolved estimate. What the combination establishes is a sharper dependency: a bounded original wired response suffices for a non-Gaussian tangent even before the critical exponent is known, on one explicit positive-density family of original scales.
