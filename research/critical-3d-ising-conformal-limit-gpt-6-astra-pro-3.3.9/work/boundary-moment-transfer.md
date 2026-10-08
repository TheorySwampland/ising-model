# A finite fourth-deficit transfer with a boundary error

Ising 3.3.9, batch 2. Date: 2026-10-09, Asia/Shanghai. This note continues the source-enclosing comparison proved in [wired-response.md](wired-response.md). It supplies an error estimate from a finite free model to the actual critical free state. It does not establish a positive fourth-deficit amplitude along growing critical source scales.

## 1. Setting and statement

Work in the original nearest-neighbor model, with its unchanged dimensionless coupling \(\beta_c\) and zero-field infinite free state \(\mu_c\). Let \(w\ge0\) be nonzero and finitely supported, let \(A\) be a finite set containing the entire support, and put
\[
M=\sum_xw_x\sigma_x,\qquad
v=E_A^{\mathrm f}M^2>0,\qquad B=E_A^+M,\qquad
V=E_{\mu_c}M^2.
\tag{MT1}
\]
The plus boundary is the ordinary all-positive exterior-neighbor boundary, with every crossing edge at its original coupling. Write
\[
\mu_{2k}^{\mathrm f}=E_A^{\mathrm f}M^{2k},\quad
\mu_{2k}=E_{\mu_c}M^{2k},\quad
K_{\mathrm f}=3-\frac{\mu_4^{\mathrm f}}{v^2},\quad
K=3-\frac{\mu_4}{V^2},\quad
\varepsilon=\frac{B^2}{v}.
\tag{MT2}
\]
For every integer \(k\ge2\),
\[
\boxed{
0\le \mu_{2k}-\mu_{2k}^{\mathrm f}
\le \frac{(2k)!}{2}B^2
\left[\frac{e(v+B^2)}{2(k-1)}\right]^{k-1}.
}
\tag{MT3}
\]
In particular,
\[
0\le \mu_4-\mu_4^{\mathrm f}\le 6eB^2(v+B^2).
\tag{MT4}
\]
The normalized fourth deficits satisfy the signed comparison
\[
\boxed{
-6e\varepsilon(1+\varepsilon)
\le K-K_{\mathrm f}
\le 3\{1-(1+\varepsilon)^{-2}\}.
}
\tag{MT5}
\]
Consequently,
\[
|K-K_{\mathrm f}|
\le \min\{2,\,6e\varepsilon(1+\varepsilon)\},
\qquad
\boxed{K\ge[K_{\mathrm f}-18\varepsilon(1+\varepsilon)]_+.}
\tag{MT6}
\]
Here \([s]_+=\max\{s,0\}\). The last version replaces \(6e\) by the rational constant \(18\), so the displayed sufficient certificate uses only zero-field finite moments and a finite plus-boundary mean. Nothing in these statements asserts monotonicity of a fourth cumulant under adding ferromagnetic bonds.

## 2. The input and the coefficient argument

The fully proved source-enclosing comparison [WR3–WR5](wired-response.md) gives, with \(L(h)=E_{\mu_c}e^{hM}\) and \(L_{\mathrm f}(h)=E_A^{\mathrm f}e^{hM}\),
\[
0\le m(h)-m_{\mathrm f}(h)\le B\tanh(hB),\qquad h\ge0,
\tag{MT7}
\]
\[
1\le \frac{L(h)}{L_{\mathrm f}(h)}\le\cosh(hB),
\qquad v\le V\le v+B^2.
\tag{MT8}
\]
The response comparison uses a symmetric wired exterior and two applications of Ding–Song–Sun, Theorem 1.1, [arXiv:2107.09243v3](https://arxiv.org/pdf/2107.09243v3). In particular, it retains the change in the boundary-sign law under the source tilt.

An inequality between analytic functions on the real axis alone would not justify coefficient comparison. The additional property needed here is separate and elementary: every raw even moment is nondecreasing when the exterior couplings are added. Indeed, expand \(M^{2k}\) into spin monomials. Every coefficient is a product of nonnegative source weights; repeated sites cancel in pairs because \(\sigma_x^2=1\). Each surviving monomial has an even number of distinct sites, and its expectation is nondecreasing in every ferromagnetic pair coupling by zero-field GKS. Start from the free model on \(A\), with the remaining finite outer vertices isolated, and add the actual outer couplings. Then take the prescribed free-volume limit, keeping \(A,w,k\) fixed. Boundedness of \(M\) passes the moments to the limit. Thus
\[
\Delta\mu_{2k}:=\mu_{2k}-\mu_{2k}^{\mathrm f}\ge0
\quad\text{for every }k\ge1.
\tag{MT9}
\]
Both source laws are symmetric and bounded, so their moment generating functions are entire and
\[
L(h)-L_{\mathrm f}(h)
=\sum_{j\ge1}\frac{\Delta\mu_{2j}}{(2j)!}h^{2j}.
\tag{MT10}
\]
Every term on the right is nonnegative at real \(h\). For \(h>0\), the \(k\)-th term is therefore at most the full difference.

The positive-source free ferromagnet has
\[
\log L_{\mathrm f}(h)\le \frac12vh^2.
\tag{MT11}
\]
For completeness, GHS at nonnegative field says \(m_{\mathrm f}'(s)\le m_{\mathrm f}'(0)=v\) for \(s\ge0\). Since \(m_{\mathrm f}(0)=0\), two integrations give MT11 for \(h\ge0\); symmetry gives it for negative \(h\). Equivalently, the positive-source Lee–Yang product recorded in [real-response.md](real-response.md) gives MT11.

Combining MT8–MT11, for any \(h>0\),
\[
\begin{aligned}
\frac{\Delta\mu_{2k}}{(2k)!}h^{2k}
&\le L(h)-L_{\mathrm f}(h)\\
&\le e^{vh^2/2}\{\cosh(hB)-1\}\\
&\le \frac{B^2h^2}{2}
       \exp\!\left(\frac{v+B^2}{2}h^2\right).
\end{aligned}
\tag{MT12}
\]
The last elementary bound follows from
\(\cosh x\le e^{x^2/2}\) and \(e^u-1\le ue^u\) for \(u\ge0\).

For \(k\ge2\), minimize the right side after dividing by \(h^{2k}\), by choosing
\[
h^2=\frac{2(k-1)}{v+B^2}.
\tag{MT13}
\]
This proves MT3 and MT4. If \(B=0\), MT8 already forces \(L=L_{\mathrm f}\), and the same formulas hold with zero right side.

## 3. Normalization matters

Let
\[
r=\frac Vv\in[1,1+\varepsilon],\qquad
a=\frac{\mu_4^{\mathrm f}}{v^2}\in[1,3],\qquad
X=\frac{\Delta\mu_4}{v^2}\in[0,6e\varepsilon(1+\varepsilon)].
\tag{MT14}
\]
The lower bound on \(a\) is Cauchy–Schwarz. Its upper bound is the fourth Lebowitz inequality, or the zero-field fourth consequence of positive-source GHS/Lee–Yang; it also passes to the prescribed bounded-source infinite-volume law. Hence \(K,K_{\mathrm f}\in[0,2]\).

Direct subtraction, with no cumulant monotonicity assumption, gives
\[
K-K_{\mathrm f}=a(1-r^{-2})-\frac{X}{r^2}.
\tag{MT15}
\]
Dropping the nonnegative first term gives the lower bound in MT5. Dropping the last term and using \(a\le3\), \(r\le1+\varepsilon\), gives its upper bound. Finally,
\[
3\{1-(1+\varepsilon)^{-2}\}\le6\varepsilon
\le6e\varepsilon(1+\varepsilon).
\]
This proves MT6, including the cap \(2\) and the rational relaxation.

There is a useful normalized exponential-moment comparison as well. Put
\[
\widehat F(t)=\log L(t/\sqrt V),\qquad
\widehat F_{\mathrm f}(t)=\log L_{\mathrm f}(t/\sqrt v),\qquad
\delta=V/v-1\in[0,\varepsilon].
\]
For every real \(t\),
\[
-\frac{\delta\,t^2}{2(1+\delta)}
\le \widehat F(t)-\widehat F_{\mathrm f}(t)
\le\frac{\varepsilon\,t^2}{2(1+\delta)}.
\tag{MT16}
\]
Indeed, split the difference by inserting \(\log L_{\mathrm f}(t/\sqrt V)\). MT8 bounds the first difference between zero and \(B^2t^2/(2V)\). The second is nonpositive and is bounded below by integrating \(m_{\mathrm f}(s)\le vs\) between \(|t|/\sqrt V\) and \(|t|/\sqrt v\). In particular, the absolute difference is at most \(\varepsilon t^2/2\). MT16 concerns real fields; it makes no zero-free claim for complex fields.

## 4. Fully finite use with a rigorous coupling enclosure

At a rigorously specified coupling, \(v,\mu_4^{\mathrm f},B\) are finite partition-function quantities. The critical value need not be replaced by an unproved decimal. If a rigorous interval
\[
0\le\beta_-\le\beta_c\le\beta_+
\]
is supplied, define on the same source-enclosing finite graph
\[
v_-=E_{A,\beta_-}^{\mathrm f}M^2,\qquad
u_+=E_{A,\beta_+}^{\mathrm f}M^4,\qquad
B_+=E_{A,\beta_+}^+M.
\tag{MT17}
\]
Zero-field GKS and plus-boundary GKS give
\[
v_-\le v,\qquad \mu_4^{\mathrm f}\le u_+,\qquad B\le B_+.
\]
All these comparisons are of raw moments or positive means. Set
\[
k_-=\left[3-\frac{u_+}{v_-^2}\right]_+,\qquad
\varepsilon_+=\frac{B_+^2}{v_-}.
\]
Then the genuinely finite sufficient inequality is
\[
\boxed{
K_{\mu_c}\ge
[k_- -18\varepsilon_+(1+\varepsilon_+)]_+.
}
\tag{MT18}
\]
Rigorous lower and upper numerical enclosures of the finite quantities may be substituted in the same directions. No monotonicity of \(K_{\mathrm f}(\beta)\) is used. The interval and the finite calculations are inputs to this recipe; no critical-scale positive instance of MT18 is claimed in this batch.

The exact nonlinear response certificate [WR19–WR22](wired-response.md) is an alternative finite route. It can be stronger when a useful nonlinearity is seen at a finite \(h\), while MT18 uses only zero-field data. Neither certificate alone produces scale control.

## 5. What this transfers along source scales

For the original positive smooth probe \(w_N(x)=f(x/N)\), take a finite \(A_N\) containing the complete support. Suppose that \(x+\Lambda_{R_N}\subset A_N\) for every source site \(x\), where \(\Lambda_R=\{z:\|z\|_\infty\le R\}\) and \(R_N\) is an integer. Ordinary plus-boundary domain comparison yields
\[
B_{A_N}\le W_N b_{R_N},\qquad W_N=\sum_xw_N(x).
\tag{MT19}
\]
Here \(b_R=E_{\Lambda_R}^+\sigma_0\). The established critical-continuity input gives \(b_R\downarrow0\). For each fixed finite source, one may therefore enlarge \(A\) until \(B_A^2/v_A\) is arbitrarily small: \(v_A\ge\sum_xw_x^2>0\). MT3–MT6 then give a finite-domain approximation with an explicit, measurable boundary error.

This fixed-source fact permits a diagonal choice of very large \(A_N\) with \(\varepsilon_N\to0\), even uniformly over real \(N\) after using the elementary compact-probe estimates \(W_N=O_f(N^3)\) and \(\sum_xw_N(x)^2\ge c_fN^3\) for all sufficiently large real \(N\). For example, choose a depth separately on each interval \(N\in[j,j+1]\) so that \(b_{\mathrm{depth}}^2\) is smaller than a prescribed error times \(c_fj^3/[C_f^2(j+1)^6]\). There is **no proved upper bound on the resulting depth divided by \(N\)**. This diagonal choice by itself does not reveal the finite fourth deficit.

If some family of such finite free systems satisfies
\[
\liminf_{N\to\infty}K_{\mathrm f,N}>0,\qquad
\varepsilon_N\longrightarrow0,
\tag{MT20}
\]
then MT5 transfers the positive lower amplitude to the actual original-state probes. More quantitatively, a lower bound \(K_{\mathrm f,N}\ge k_*>0\) and an upper bound \(18\varepsilon_N(1+\varepsilon_N)<k_*\) with a fixed margin suffice. Both hypotheses must be proved for the same source-enclosing domains and the required mesh quantifiers.

Neither MT20 nor its quantitative finite-scale substitute is established here. In particular, conditioning to typical boundaries supplies a different quantity and cannot replace \(B_A^2\) in MT5 without another theorem. See [conditional-response.md](conditional-response.md) for the tilt correction and a finite ferromagnetic obstruction.

The result preserves the full original objective: a variance-normalized one-probe fourth deficit would settle only its non-Gaussian component once the required convergence and moment passage were separately established. Full real-mesh convergence, a single pure-power normalization, all real-Schwartz mixed moments, OS/clustering, separated kernels, and special conformal covariance remain separate unproved obligations.

## 6. Provenance and review

The symmetric wired comparison is proved within this unit from the primary Ding–Song–Sun finite theorem and ordinary GKS. The root independently read its statement, complete induction including Lemma 2.1, and Corollary 1.3 proof, and checked the two substitutions used in WR14–WR15. The moment-transfer argument MT9–MT15 is written here in full, with its extra coefficient-positivity input explicit.

Independent review is recorded in [review-boundary-moment-transfer.md](../msg/review-boundary-moment-transfer.md). The finite graph calibration for the preceding comparator is [wired-response-check.json](../output/wired-response-check.json); its exact coverage is specified in the checker and review. Such calibration is not a proof of a critical lattice amplitude.
