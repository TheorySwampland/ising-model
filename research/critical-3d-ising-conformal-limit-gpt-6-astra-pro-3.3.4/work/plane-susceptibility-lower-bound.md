# An all-scale square-root lower bound for the plane susceptibility norm

2026-10-07 UTC, batch 11. Author: observation11. **Status: candidate for non-author review.** This is a direct consequence of the established critical Duminil-Copin–Panis inequality, with a plane rather than bulk balance. It improves explicit rates in the already reviewed observation statements. It does not prove a fixed critical exponent or a positive four-point amplitude.

For the original infinite critical free state and every fixed nonzero nonnegative smooth plane window \(\rho\), the actual spectral normalization satisfies
\[
\boxed{\qquad c_\rho\sqrt N\le\lambda_N\le C_\rho N
\quad\hbox{for every sufficiently large real }N.\qquad}
\tag{PL1}
\]
No selected radius, pure power law or field limit is assumed. The lower bound follows without the separate strict susceptibility refinement \(\chi_N/N^{4/3}\to\infty\). That refinement remains valid and separately credited.

## 1. Exact critical input and integer scales

Let
\[
G(x)=E_{\mu_{\beta_c}^{\rm f}}\sigma_0\sigma_x,\qquad
q(k)=G(ke_1),\qquad
\chi_n=\sum_{|x|_\infty\le n}G(x),\qquad
H_n=\sum_{k=0}^n(k+2)q(k)
\tag{PL2}
\]
for integers \(k,n\ge0\). All quantities are evaluated in the one original infinite-volume state. They are not susceptibilities of finite free boxes.

The MMS input is
\[
q(k+1)\le q(k),\qquad
q(|x|_1)\le G(x)\le q(|x|_\infty),\qquad q(0)=1.
\tag{PL3}
\]
The critical specialization of [Duminil-Copin–Panis, Theorem 1.3/(1.13)](https://arxiv.org/html/2404.05700v2) gives constants \(c_0>0,n_0<\infty\), depending only on the fixed model, such that
\[
q(n)\ge\frac{c_0}{\chi_{4n}+nH_{4n}}
\quad\hbox{for every integer }n\ge n_0.
\tag{PL4}
\]
Its hypotheses are \(d\ge3\), \(\beta\le\beta_c\), and \(N_1\le n\le L(\beta)\). Here \(d=3\), \(\beta=\beta_c\), \(L(\beta_c)=\infty\), and the fixed factor \(\beta_c^{-1}\) has been absorbed into \(c_0\). The source has been reopened directly at the model definition, MMS footnote, Theorem 1.3, its proof and the critical sharp-length statement. The archived original-unit susceptibility note records exactly PL4. No \(d=4\) scaling theorem is involved.

## 2. Direct plane balance

The three-dimensional \(\ell^\infty\) shell count and the upper MMS inequality give, for \(n\ge1\),
\[
\chi_{4n}
\le C\sum_{k=0}^{4n}(k+1)^2q(k)
\le C'n\,H_{4n}.
\tag{PL5}
\]
The second inequality uses \(k\le4n\), including the bounded \(k=0\) term.

Monotonicity gives
\[
H_n\ge q(n)\sum_{k=0}^n(k+2)\ge c n^2q(n).
\]
It also gives a fixed-factor comparison in the direction required here:
\[
\begin{split}
H_{4n}
&=H_n+\sum_{k=n+1}^{4n}(k+2)q(k)\\
&\le H_n+C n^2q(n)\le C'H_n.
\end{split}
\tag{PL6}
\]
The constants are independent of \(n\). This step does not assert regular variation of \(q\), nor a lower doubling ratio.

Substituting PL5–PL6 into PL4, and then using the first inequality in PL6, yields
\[
\frac{C H_n}{n^2}\ \ge\ q(n)\
\ge\frac{c}{nH_n}\qquad(n\ge n_0).
\]
Consequently
\[
\boxed{\qquad H_n\ge c\sqrt n
\quad(n\ge n_0).\qquad}
\tag{PL7}
\]
The comparison is between the same integer \(n\) throughout; the sole \(4n\) has already been absorbed by PL6. A smaller positive constant covers the remaining positive integer scales if desired.

For the unweighted plane susceptibility
\[
\chi_n^{\rm pl}=\sum_{\substack{x_1=0\\|x|_\infty\le n}}G(x),
\]
the plane \(\ell^1\) ball is contained in this square. Its shell of radius \(k\ge1\) contains \(4k\) sites. Thus
\[
\chi_n^{\rm pl}\ge 1+4\sum_{k=1}^n kq(k)
\ge c H_n\ge c'\sqrt n.
\tag{PL8}
\]
The last comparison includes \(H_n\)'s \(k=0\) term. Conversely a plane \(\ell^\infty\) shell has \(8k\) sites, so the same MMS bounds show \(\chi_n^{\rm pl}\asymp H_n\), with uniform constants. Only the lower direction is needed below.

PL7–PL8 are integrated two-point estimates. They do not imply \(q(n)\ge cn^{-3/2}\) pointwise, nor \(\chi_n\ge cn^{3/2}\) at every scale. In PL4 a large \(H_n\) weakens the pointwise lower bound; the inequality direction cannot be reversed.

## 3. A fixed positive patch gives the actual spectral norm

Fix \(0\not\equiv\rho\ge0\) in \(C_c^\infty(\mathbb R^2)\). For real \(N\) sufficiently large, define
\[
\rho_i=\rho(i/N),\quad I_N=\{i\in\mathbb Z^2:\rho_i>0\},
\quad
\lambda_N=\left\|
 \big(\sqrt{\rho_i}G((0,i-j))\sqrt{\rho_j}\big)_{i,j\in I_N}
\right\|.
\tag{PL9}
\]
The matrix is the original infinite-state covariance with deterministic positive weights, hence positive semidefinite.

Choose a fixed square inside a positive patch of \(\rho\), with \(\rho\ge\rho_0>0\) there. For all sufficiently large real \(N\), it contains a translated lattice square
\[
B_N=i_N+\{-L_N,\ldots,L_N\}^2,\qquad
c_\rho N\le L_N\le C_\rho N,
\]
with \(L_N\) integer. For example, take \(i_N\) to be a nearest lattice point to the rescaled patch center and \(L_N=\lfloor aN/2\rfloor\) for a fixed small patch half-width \(a>0\). Rounding affects only the initial threshold and constants.

Put \(Y_N=\sum_{i\in B_N}\sigma_{(0,i)}\). The Rayleigh vector \(u_i=\mathbf1_{B_N}(i)/\sqrt{\rho_i}\) gives
\[
\lambda_N
\ge\frac{\operatorname{Var}_\infty Y_N}
         {\sum_{i\in B_N}1/\rho_i}
\ge\rho_0\frac{\operatorname{Var}_\infty Y_N}{|B_N|}.
\tag{PL10}
\]
For \(|r|_\infty\le L_N\), the overlap count of the square and its translate is
\[
|B_N\cap(B_N-r)|
=(2L_N+1-|r_1|)(2L_N+1-|r_2|)
\ge |B_N|/4.
\]
Translation invariance and \(G\ge0\) therefore give
\[
\frac{\operatorname{Var}_\infty Y_N}{|B_N|}
=\sum_r\frac{|B_N\cap(B_N-r)|}{|B_N|}G((0,r))
\ge\frac14\chi_{L_N}^{\rm pl}
\ge c\sqrt{L_N}\ge c_\rho\sqrt N.
\tag{PL11}
\]
This proves the lower half of PL1 for every sufficiently large real \(N\), with the same fixed patch and one constant.

For the upper half, the actual infrared bound \(G(x)\le C/(1+|x|)\), the boundedness of \(\rho\), and the bounded rescaled diameter of its support give every matrix row a sum at most \(C_\rho N\). Symmetric Schur proves \(\lambda_N\le C_\rho N\), as already in SO11.

Only the infinite-state matrix in PL9 is lower bounded. No translation invariance or susceptibility lower bound is imposed on a punctured graph or arbitrary finite free box. In the finite observation results below, the normalization is this deterministic infinite-state \(\lambda_N\), exactly as before.

## 4. Consequences for the existing actual observation estimates

Write
\[
\varepsilon_N=\frac{\log(2+N)}{\lambda_N},
\qquad d_N^{\rm mesh}=\lambda_N/N^2.
\]
PL1 gives the all-real bounds
\[
\varepsilon_N\le C_\rho N^{-1/2}\log(2+N),
\qquad d_N^{\rm mesh}\le C_\rho N^{-1}.
\tag{PL12}
\]
They improve the quantitative use of the earlier \(\lambda_N\ge c_\rho\chi_{\lfloor N\rfloor}/N\), without invalidating that comparison.

The credited AL full linear comparison, restated as OC5, therefore has
\[
0\le Q^B_{N,H}-q^G_{N,H}
\le C_\rho\alpha^2N^{-1/2}\log(2+N),
\qquad0<\alpha\le1,
\tag{PL13}
\]
uniformly over every containing free outer box. The fact that this comparison holds through the full real tail was already proved in AL; the new content here is the sharper explicit plane lower bound and rate.

For AL's particular covariance-generated three-test cubic trial, preserve the original positive full-Gaussian magnetic target and the fixed nonnegative smooth profile \(h\). Its known error OC6 is
\[
\left|\alpha^{-3}\mathfrak G^B_{N,H}
-\frac{[-\kappa_4(X_{N,H},T(h),T(h),T(h))]^2}{6\|h\|_N^6}\right|
\le C_{\rho,h}\left(\alpha+\frac{\varepsilon_N}{\alpha}
+\frac{d_N^{\rm mesh}}{\alpha^2}\right).
\]
Choose, for all sufficiently large real \(N\),
\[
\alpha_N=N^{-1/4}\sqrt{\log(2+N)}.
\]
Then \(\alpha_N\downarrow0\) on a tail, and substitution gives
\[
\boxed{\quad
\left|\alpha_N^{-3}\mathfrak G^B_{N,H}
-\frac{[-\kappa_4(X_{N,H},T(h),T(h),T(h))]^2}{6\|h\|_N^6}\right|
\le C_{\rho,h}N^{-1/4}\sqrt{\log(2+N)}.
\quad}
\tag{PL14}
\]
The mesh term is at most \(C N^{-1/2}/\log(2+N)\), which is smaller than the displayed error. The error is integrable against \(dN/N\) on a tail. This does not compare arbitrary growing polynomial classes or complete Bernoulli cubic optima.

There is also a direct geometric improvement to the new [MC source bound](mesoscopic-cubic-source.md). In MC's exact weighted symmetric tensor norm and original positive source,
\[
\|d_{N,H}\mathbf1_{D_{N,L}}\|^2
\le C_\rho\frac{(L+1)^2\log(2+N)}{\lambda_N^2}
\le C_\rho\frac{(L+1)^2\log(2+N)}N.
\tag{PL15}
\]
Thus every polynomial lattice cutoff \(L_N=N^\gamma\), \(0<\gamma<1/2\), is admissible through all real scales, with squared source error
\(O_\rho(N^{2\gamma-1}\log(2+N))\).
The complete Gaussian far-cubic optimum satisfies
\[
0\le\alpha^{-3}(Q^G_3-Q^G_{3,\rm far})
\le C_\rho\{\alpha+N^{2\gamma-1}\log(2+N)\}.
\tag{PL16}
\]
In particular the common \(\alpha_N\) of PL14 makes both errors vanish and gives an integrable bound on logarithmic scale. The independent Gaussian noise and the orthogonal-compression proof remain exactly those of OC/MC.

For all these statements, first exhaust the free outer box at each fixed real \(N\), retaining \(w_N(x)=e^{-|x|^2/(2N^2)}\) and its original \(\Gamma_{\lfloor N\rfloor}\) target normalization. Only then let \(N\to\infty\) and use the stated deterministic strength or distance cutoff. The comparison constants are uniform in the finite outer box, but no joint field-law convergence or fixed outer-box ratio is claimed.

## 5. Why the same inputs do not give a strict square-root improvement

It would be incorrect to infer \(H_N/\sqrt N\to\infty\), or \(\lambda_N/\sqrt N\to\infty\), merely by adding the already known sliding infrared inequality and strict bulk susceptibility refinement to this proof.

An explicit comparison kernel on \(\mathbb Z^3\) is
\[
G_*(x)=(1+|x|_1)^{-3/2},\qquad q_*(k)=(1+k)^{-3/2}.
\tag{PL17}
\]
This is not asserted to be the Ising critical two-point function. It is a single fixed kernel testing the information contained in the listed two-point inputs.

Its MMS inequalities hold directly, \(q_*\) is nonincreasing, and it satisfies the three-dimensional infrared upper bound. Shell summation gives
\[
H_{*,N}\asymp\sqrt N,\qquad
\chi_{*,N}\asymp N^{3/2},\qquad
\sum_{|x|_\infty\le N}G_*(x)^2\asymp\log(2+N).
\tag{PL18}
\]
Consequently PL4's form holds with a positive constant:
both \(\chi_{*,4n}\) and \(nH_{*,4n}\) have order \(n^{3/2}\), as does \(q_*(n)^{-1}\). Moreover
\[
\chi_{*,L}/L^2\le C\chi_{*,K}/K^2\quad(L\ge K\ge1),
\qquad
\chi_{*,N}/N^{4/3}\asymp N^{1/6}\to\infty.
\tag{PL19}
\]
Thus even the full strict bulk refinement and logarithmic bubble divergence coexist with a bounded \(H_{*,N}/\sqrt N\).

The example can be taken positive semidefinite, so lack of covariance positivity is not the reason. Indeed
\[
G_*(x)=\frac1{\Gamma(3/2)}
\int_0^\infty t^{1/2}e^{-t}\prod_{\ell=1}^3e^{-t|x_\ell|}\,dt.
\]
For \(r=e^{-t}\in(0,1)\), the one-dimensional kernel \(r^{|m|}\) has nonnegative Fourier density
\((1-r^2)/(1-2r\cos\theta+r^2)\).
Products and positive mixtures preserve positive semidefiniteness. The same plane shell bounds and patch test show that every fixed positive-window norm for \(G_*\) is of order \(\sqrt N\). Hence PL1 is optimal in order for this collection of two-point premises.

This is a failure record for a stronger inference, not an actual Ising counterexample, and supplies no higher Ising correlation functions. Additional information about the actual critical model might strengthen PL1. The present proof has none that establishes a strict square-root ratio. It also does not prove MC's row-value-tail condition or a nonvanishing complete cubic source norm.

## 6. Exact evidence and bounded comparison with peer work

All pre-batch repository sources below are fixed at commit 047b2744f581ba861fe41424c559588792a20d72, tree bc88bef97e666436be5d298f290f406115721d8a. Original source files and peer files are read-only.

| Source | Bytes | SHA256 | Git blob / use |
| --- | ---: | --- | --- |
| Original unit susceptibility-bound.md | 9,815 | 8d2b8321f90f1905d38bf985f73ece95c7eceff0cd23596d1ff2683139648ecf | 4e52753101323f8d104c95965d2e9829aebdff97; full prior read and direct reread of PL3–PL4 input and shell estimates |
| Original unit susceptibility-growth-refinement.md | 6,506 | 2067e547a26e054abc41b6d012f55eefd3288b7fd3d45e988b224ecb6e41181b | 291f4e8547cb2201c2b0be9a8de993ea032d4d8b; full prior read, only the strict bulk result and sliding-input boundary in §5 |
| Own sparse-observation-equivalence.md | 21,394 | 90b602c79259ad5b985f33e1be90400c46b7d74a91bd696524541df6eb8654e9 | ce911f807040958e116d17113ce1d529c4325006; full prior read, actual spectral source/normalization |
| Peer 3.3.2 all-scale-linear-observation.md | 23,495 | c96716a225b432a6bc9f723eda5935b8eb155468a57f88dbfbe34fc53c170817 | 102fe470303792220415117903743aed5a73e852; full main and review previously read, existing error formulas |
| Peer 3.3.3 square-root-plane-contacts.md | 12,087 | 9f6670858ea3e5181897a00895592d17d6bf17068bdbf47c244c61ecf7d1dcc5 | 77a199ed444beac95363118679e9e1748b455c94; full direct read, used only to delimit its different selected-scale component-contact conclusion |

The current OC used in §4 has 34,718 bytes, SHA256 d741f5c62b88db8ea26808c3307829f89f7e99184b901fa018196c7f675d6067, Git blob 6279eff8d6cbe2a07497fbffde17270511c9b711. The current MC has 16,324 bytes, SHA256 6e25d89f8baf19463ee78ea96cee84472848fee115e86a92630c46d8034f14ce, Git blob 9b5413d2908c8b08403910723066d1afa942fe0a. Both have separate complete non-author reviews; this note leaves their frozen text unchanged.

The square-root contact manuscript proves a positive probability of at least \(c\sqrt R\) plane contacts for a sourced-plus-vacuum component on a deterministic unbounded radius sequence. Its proof uses a selected axial upper envelope and a two-hit estimate. PL1 instead concerns the deterministic integrated covariance norm at every sufficiently large real radius; it does not upgrade that geometric contact theorem to all scales.

A bounded further intake fetched and verified peer critical-plane-raw-gram.md (blob 1650a57f5fc151eba98f1466c211def9af28d7a8) and regular-annuli-susceptibility-upgrade.md (blob c952f5895a4d4627b8a140022169b56ca6ddb574). Only their opening definitions/results and targeted occurrences of the susceptibility and plane quantities were read for scope; neither theorem is imported here. This is not an exhaustive repository or literature priority claim.

The proof is analytic; no additional finite checker is needed. The successful additions are PL7–PL11 and the resulting explicit schedules. No fixed physical-separation tensor bound through every real scale is proved here; the separate RC continuation obtains one on selected scales. No positive mixed amplitude, pure-power normalization, unique all-real-mesh field limit or full conformal transformation law follows.

