# Classical susceptibility control and an explicit logarithmic window

**Unit: Ising 3.3.2. Batch138, independently reviewed and author-accepted deterministic susceptibility/window result, 2026-10-13 UTC. The original problem remains OPEN.**

This note isolates a classical susceptibility estimate and its exact use in a numerical window condition. The susceptibility bound is already present in Aizenman--Fernandez (1986), Appendix A, Lemma A.1. It is not a new critical exponent theorem. The contribution sought here is to remove an unnecessary unpaid susceptibility-growth premise from this unit's window analysis, while keeping the probability theorem and the final field normalization separate.

Root formed the argument below. Version 1 remains preserved at commit 75a1bdbcc6ca5aacf349498f0a077bbee636da05; version 2 adds Section 4a and its actual GT source reception, with the corresponding one-sentence cross-reference in Section 3. No mathematical correction of SLW1--14 is made. The writer /root/original_numerator_lower_tail_frontier was sent the proposed route for possible coforming scrutiny and has no independent vote on this candidate. The independent review and actual author reception are retained in the [complete reception record](review-susceptibility-controlled-logarithmic-window.md). Formation roles are unchanged. The local execution environment is offline; this complete draft is written through GitHub. No mathematical program, numerical probe, simulation, graph/current enumeration, CAS or formal checker is used.

## 1. Precisely stated imported input

Consider the homogeneous nearest-neighbour ferromagnetic Ising model on Z^3, at zero field, in its subcritical infinite-volume state. Couplings in the exponential are beta per unoriented nearest-neighbour edge. Fix 0<beta_0<beta_c, and write
\[
g_\beta(x)=\langle\sigma_0\sigma_x\rangle_\beta,\qquad
\chi(\beta)=\sum_x g_\beta(x),\qquad
B(\beta)=\sum_x g_\beta(x)^2.                         \tag{SLW1}
\]
We use the standard subcritical finiteness, monotonicity and local differentiability of chi, and a uniform pointwise bound
\[
0\le g_\beta(x)\le \frac{A}{1+\|x\|_\infty},
\quad \beta_0\le\beta<\beta_c,\quad A\ge1.              \tag{SLW2}
\]
The classical same-temperature differential inequality is
\[
\chi'(\beta)\ge
 \left(1-\frac{B(\beta)}{\chi(\beta)}\right)
 \frac{6\chi(\beta)^2}{1+B(\beta)}.                   \tag{SLW3}
\]

The direct printed source for SLW3 and the definition of its B(beta) is H. Duminil-Copin, [arXiv:2208.00864v1](https://arxiv.org/abs/2208.00864), Section 7.1, equations (7.3)--(7.4), printed page 31. The same article states subcritical exponential decay in (7.1), the pointwise infrared estimate in (6.9), and GKS monotonicity in Section 7.2. Restricting beta to beta>=beta_0 makes the infrared constant uniform; changing between Euclidean and supremum norms and including x=0 only enlarges A. This is an import of these stated results, not a claim to have reproved their random-current or reflection-positivity foundations.

For attribution and a second explicit location of the classical conclusion, see M. Aizenman and R. Fernandez, [On the critical behavior of the magnetization in high-dimensional Ising models](https://doi.org/10.1007/BF01011304), J. Stat. Phys. 44 (1986), 393--454, Appendix A, Lemma A.1, (A.7)--(A.9), with its density exponent d/2=3/2. The [author-hosted PDF](https://webspace.science.uu.nl/~ferna107/papers/_86_Aiz_Fern_highd.pdf) supplies the statement, hypotheses and proof. The high-dimensional title does not restrict the Appendix A criterion to d>4.

Every bubble below is B(beta), at the same beta as chi. No finite critical bubble is assumed. A formula whose B is defined only as a critical limsup is not substituted into SLW3.

## 2. A complete elementary derivation at the imported scope

For an integer n>=1, split the bubble into supremum-norm shells up to n and the remaining tail. There are 24r^2+2<=26r^2 vertices with norm r>=1. Thus
\[
B(\beta)\le
1+26A^2n+\frac{A\chi(\beta)}{n+1}.                    \tag{SLW4}
\]
Indeed, the inner contribution on each positive shell is at most 26A^2. On the tail use one factor g<=A/(n+1) and sum the other factor as part of chi. The origin contributes one.

Take n=ceil(sqrt(chi)). Since chi>=g(0)=1, n<=2sqrt(chi). With the temperature-independent constant
\[
K=1+52A^2+A
\]
we get
\[
B(\beta)\le K\sqrt{\chi(\beta)}.                      \tag{SLW5}
\]
In particular B/chi<=K/sqrt(chi). For chi>=4K^2, the right-hand factor in parentheses in SLW3 is at least one half, and 1+B<=(1+K)sqrt(chi). Hence
\[
\chi'(\beta)\ge c_*\chi(\beta)^{3/2},
\qquad c_*=\frac{3}{1+K}.                            \tag{SLW6}
\]

Fix a beta with chi(beta)>=4K^2. Monotonicity keeps this threshold valid throughout [beta,beta') for every beta'<beta_c. Let y=chi^{-1/2}. The differential inequality gives y'<=-c_*/2 and consequently
\[
y(\beta)\ge y(\beta')+\frac{c_*}{2}(\beta'-\beta)
           \ge\frac{c_*}{2}(\beta'-\beta).
\]
Let beta' increase to beta_c. Only y(beta')>=0 was used; no assumption about the value or divergence rate of chi at criticality is needed. This proves
\[
\chi(\beta)\le\frac{4}{c_*^2(\beta_c-\beta)^2}
\quad\hbox{whenever }\chi(\beta)\ge4K^2.              \tag{SLW7}
\]
For the other beta, use chi<4K^2 and beta_c-beta<=beta_c-beta_0. Combining the two cases, define
\[
C_\chi=\max\!\left\{\frac4{c_*^2},
                   4K^2(\beta_c-\beta_0)^2\right\}.
\]
Then on the entire indicated interval,
\[
\boxed{\chi(\beta)\le
       C_\chi(\beta_c-\beta)^{-2},
       \qquad \beta_0\le\beta<\beta_c.}               \tag{SLW8}
\]
This is an upper bound, not an asserted pure power asymptotic. The proof uses the lower differential bound and integrates towards the critical endpoint; reversing that integration would give the wrong conclusion. It yields no value of the susceptibility critical exponent.

## 3. Exact normalizer at the parameterized subcritical temperature

Let lambda>=1 and s>0 satisfy
\[
\beta=\beta_c-\frac{s}{6\lambda}\in[\beta_0,\beta_c),
\qquad D_\chi=\frac{\chi(\beta)}{\lambda}.
\]
SLW8 gives, without changing temperature,
\[
D_\chi\le 36C_\chi\,\frac{\lambda}{s^2}.              \tag{SLW9}
\]
Define
\[
H(\lambda,s)=1+\log\lambda+2\log^+(1/s),
\qquad \log^+t=\max\{0,\log t\}.
\]
For a constant C_0 depending only on C_chi,
\[
1+\log(1+D_\chi)\le C_0+H(\lambda,s).                \tag{SLW10}
\]
For example take C_0=log(1+36C_chi): the product bound
1+36C_chi lambda/s^2 <= (1+36C_chi)lambda max(1,s^{-2})
holds for lambda>=1.

Therefore lambda->infinity together with
\[
\log^+(1/s)=o(\sqrt\lambda)                          \tag{SLW11}
\]
implies 1+log(1+D_chi)=o(sqrt(lambda)). Fixed s>0 is included. Values of s increasing with lambda are also included if the displayed subcritical-temperature condition holds. Arbitrarily fast vanishing s is not automatically included. This abstract implication does not itself prove lambda->infinity; Section 4a applies the already paid original-Gaussian source contract.

## 4. One explicit window and a quantitative error estimate

Fix a>0, independently of lambda,s. Define the integer
\[
\ell=1+\left\lceil\frac{2H(\lambda,s)}a\right\rceil
\quad(\ell\ge2).
                                                               \tag{SLW12}
\]
For the exact same-temperature D_chi of Section 3,
\[
D_\chi e^{-a(\ell-1)}
 \le36C_\chi\frac{\lambda}{s^2}e^{-2H(\lambda,s)}
 \le \frac{36C_\chi e^{-2}}{\lambda}.                \tag{SLW13}
\]
To check the last step: if s<=1 the remaining s factor is s^2<=1; if s>=1 it is s^{-2}<=1. Thus this bound is uniform over both cases, subject to the temperature range.

Also ell+1<=3+2H/a<=(3+2/a)H, since H>=1. For any fixed A_0>=0 the numerical expression
\[
\mathcal E(\lambda,s,\ell)=
 \frac{A_0(\ell+1)^2}{\lambda}
 +D_\chi e^{-a(\ell-1)}
\]
therefore satisfies
\[
\boxed{\mathcal E(\lambda,s,\ell)
 \le A_0(3+2/a)^2\frac{H(\lambda,s)^2}{\lambda}
       +\frac{36C_\chi e^{-2}}{\lambda}.}             \tag{SLW14}
\]
In particular, SLW11 and lambda->infinity give ell->infinity, ell^2/lambda->0 and E->0. For fixed s this is the explicit bound O((log(lambda))^2/lambda), with constants allowed to depend on the fixed model, beta_0, a, A_0 and s.

If a separate estimate also requires ell/R->0, that holds under the additional condition H(lambda,s)=o(R), directly from SLW12. It is not supplied by SLW11 alone. A factor exp(-c ell^2/R^2) may be replaced asymptotically by one only after that additional condition is established.

## 4a. Application to the original all-real Gaussian schedule

The accepted GT5 source contract, at the unchanged definitions
\[
w_R(x)=e^{-|x|_2^2/(2R^2)},\quad W_R=\sum_xw_R(x),\quad
C_R=E_{\beta_c}^{\rm f}X_{w_R}^2,\quad\lambda_R=C_R/W_R,
\]
states
\[
\lambda_R\longrightarrow\infty,\qquad
\lambda_R\le L R^2\quad(R\ge1),                       \tag{SLW15}
\]
for one fixed L<infinity and all real R. Its exact source is [GT at its adopted batch121 commit](https://github.com/TheorySwampland/ising-model/blob/4c14d330620cd5d8a42b44c25f04377767e7d44c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/growing-component-small-loss-and-finite-amplitude-hybrid.md), Section 1, especially GT1 and GT5. These are two separate paid conclusions: divergence is not inferred from the upper bound. We import only this source contract here, not GT's later magnetic estimates or their optimization obstruction.

For every fixed s>0, beta_R(s) is eventually in [beta_0,beta_c) and lambda_R>=1. Use SLW12 with lambda=lambda_R. Then
\[
\ell_R\to\infty,\quad
\frac{\ell_R^2}{\lambda_R}\to0,\quad
D_{\chi,R}e^{-a(\ell_R-1)}\to0,\quad
\frac{\ell_R}{R}\to0,                               \tag{SLW16}
\]
and SLW14 applies with error O((log(lambda_R))^2/lambda_R). The first three limits follow from Sections 3--4. For the last, either log(lambda_R)=O(log R) follows from SLW15, or use ell_R/sqrt(lambda_R)->0 and sqrt(lambda_R)/R<=sqrt L.

More generally, every s_R>0 with the explicit beta_R(s_R) range and log^+(1/s_R)=o(sqrt(lambda_R)) has all four limits in SLW16. The same last inequality supplies ell_R/R->0. Thus the extra spatial-window condition of the abstract discussion is paid on this stated original schedule. No power-law growth rate for lambda_R, convergence rate of a fourth defect, or uniform positive variance ratio is asserted.

This corollary is a deterministic use of the accepted original critical normalizer and the same-temperature susceptibility estimate. It does not attach an event to E unless that event's exact probability theorem has independently been received.

## 5. What this pays and what it leaves unpaid

The form of E in SLW14 was motivated by the unpublished BPL136 window calculation, whose recorded numerical expression has A_0=325A and a fixed positive block constant a. The current note proves SLW14 as a deterministic numerical consequence of the explicitly sourced susceptibility bound. It does not import BPL136's probability theorem, reconstruct its missing local files, or mark its final posterior source reception complete. Applying SLW14 to that event requires the actual BPL136 theorem and its exact original-current normalization to be received and published at their own scope.

In particular, a bound on a bad event under an unnormalized measure nu=D_chi Q must retain D_chi exactly as in SLW13. Nothing here replaces nu by Q, beta by beta_c, or the critical field variance by chi. Nothing proves that a microscopic isolated-hole response is comparable to a full ambient potential. The direct path touch lower bound and a forest exterior gain remain different objects with their own amplitude costs.

This note resolves only the indicated susceptibility-growth and integer-window calculation, under SLW2--3 and the explicit parameter conditions. It does not yield a positive Binder lower bound, the needed response lower tail with sufficient amplitude, a prescribed delta rate, the fixed pure-power normalization, uniqueness along all real lattice spacings, or the requested conformal/OS hierarchy. The full original problem remains OPEN.

## 6. Actual source reception and formation boundary

Root read the complete directly displayed portions of Duminil-Copin (2022) containing (6.9), (7.1), (7.3)--(7.4), and the model convention; these are scoped primary-source readings, not a full-paper review. Root also read the complete parsed Appendix A of Aizenman--Fernandez (1986), printed pages 441--445, including its hypotheses, Lemma A.1 and proof. The older scanned formulas have imperfect OCR; the literal same-beta differential input used in this note is the clean equation (7.3) of the 2022 source. No visual PDF screenshot or complete 1986 random-current proof is claimed.

For Section 4a, root freshly read GT lines 1--118 and 541--614 at blob 265ace9dfa1c28dd54d889b71c3f3019e238007a, fixed commit 4c14d330620cd5d8a42b44c25f04377767e7d44c, and the entire batch121 report at blob fdde51a8cad584455d28d6f87d473f42efa4e0a0. The report records root's earlier complete GT main/review/acceptance/verification reception; that historical reception is retained, not invented anew or extended to all ancestors. No fresh complete GT main reading is claimed by the present selected-section read.

The separate quantum-model paper arXiv:2501.06592 was explored earlier, but its displayed bubble definition was a critical limsup. It is not a source for SLW3 and is not needed here. At the time of formation there was no independent review or author acceptance. The exact v2 body subsequently received the complete nonforming review by /root/remote_after133_delta and root's actual author acceptance; the linked reception record preserves the chronology and source limits. Other units are read-only and retain equal evidential standing.
