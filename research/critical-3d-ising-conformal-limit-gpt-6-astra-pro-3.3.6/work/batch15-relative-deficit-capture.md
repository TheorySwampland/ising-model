# B15: magnetic continuity and the cost of capturing the original deficit

Unit: Ising 3.3.6. Author: root / Lacia. Date: 2026-10-09 UTC. Status: completed author manuscript for a separate complete nonparticipant review.

For the full Gaussian source in the prescribed critical three-dimensional Ising model, define
\[
 m_R=m_c(W_R/C_R),
 \qquad W_R=\sum_x e^{-|x|^2/(2R^2)}.
 \tag{LC1}
\]
Here \(m_c(h)\) is the actual homogeneous critical plus-state magnetization in dimensionless field \(h>0\). The established critical continuity and susceptibility divergence imply \(m_R\to0\), through all real \(R\to\infty\).

This note proves that capturing a fixed positive fraction of the original Binder deficit by the complete odd posterior requires a local reliability budget of order at least \(1/m_R\). Under the separate, already proved SOA strong/weak channel hypotheses and a fixed spin-operator contraction margin, it requires a trace budget growing at least logarithmically in \(1/m_R\). These are necessary costs within the stated experiments. They are not sharp thresholds or a construction attaining those costs.

The same statements hold uniformly on every finite free domain retaining a fixed fraction of the original variance. They therefore hold with probability tending to one on the one-current reflected domain \(S_n\) whenever \(n/R\to\infty\), without requiring the current loss to be smaller than a vanishing Binder scale.

The ingredients are the frozen B15 MR finite-source Lee–Yang product and physical magnetic domination, the frozen B15 FI complete-posterior upper bound, the retained WS Gaussian source envelope, and the credited peer SOA theorem. The additional steps are an all-amplitude Jensen inequality, an explicit field choice, and their relative-deficit composition. No historical priority is claimed for Jensen's inequality or the classical Lee–Yang magnetic-response strategy.

## 1. Exact sources, deficits, and observation classes

Work in the prescribed nearest-neighbor zero-field free Ising state on \(\mathbb Z^3\) at \(\beta_c\). For each real \(R\ge1\), retain
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\quad
 X_R=\sum_xw_R(x)\sigma_x,\quad
 C_R=EX_R^2,\quad
 \delta_R=\frac{3C_R^2-EX_R^4}{2C_R^2}.
 \tag{LC2}
\]
No hard cutoff or asymptotic power normalization replaces this source.

For a nonempty finite induced set \(S\), take the ordinary zero-field free Ising law on \(S\) with its original coupling \(\beta_c\). Put
\[
 X_S=\sum_{x\in S}w_R(x)\sigma_x,\quad
 C_S=E_SX_S^2,\quad r_S=C_S/C_R,\quad
 \delta_S=\frac{3C_S^2-E_SX_S^4}{2C_S^2},
\]
\[
 F_S(x)=E_S(X_S\sigma_x),\qquad
 s_{*,S}=\sup_{x\in S}\frac{F_S(x)^2}{C_S}.
 \tag{LC3}
\]
The dependence on \(R\) is suppressed only in these finite-domain subscripts. Write \(F_R(x)=E(X_R\sigma_x)\) and \(s_{*,R}=\sup_x F_R(x)^2/C_R\) in the full state. These are different explicitly defined experiments, with their respective actual variances. The original \(C_R\) remains in every comparison through \(r_S\); the finite-domain posterior is not relabeled as a posterior in the original infinite state.

In either experiment, take two independent original replicas, the corresponding source variables \(X,X'\), and
\[
 H=XX'/C,\qquad q_x=\sigma_x\tau_x,\qquad
 {\cal J}(Y)=E\{E(H\mid Y)^2\}.
 \tag{LC4}
\]
For a q-only local record this equals the full odd energy \(E\{E[d(q)\mid Y]^2\}\). It includes every interaction between observed sites.

The first observation class is FI's class of independent symmetric binary local kernels. At a physical site \(x\), the entire local record has balanced form
\[
 K_x(dz\mid q_x)=(1+q_xT_x(z))\mu_x(dz),\qquad
 \varepsilon_x=\int T_x^2\,d\mu_x,
 \qquad B=\sum_x\varepsilon_x.
 \tag{LC5}
\]
The reference law of \(T_x\) is symmetric. Hard overlaps have \(\varepsilon_x=1\). Repeated observations are first grouped at their actual physical site, or bounded using the independent union-of-erasure reliability from FI28–FI29. Local noises are independent conditionally on the original spins; the schedule is prescribed, or is independent metadata after conditioning. A spin-adaptive schedule is not included.

The second observation class is the exact prior SOA strong/weak class, recalled in Section 6. Its norm and trace hypotheses are separate from the total reliability budget \(B\).

## 2. A finite all-amplitude response inequality

Let \(X=\sum_{x\in S}b_x\sigma_x\) on any nonempty finite zero-field ferromagnetic graph, with strictly positive real \(b_x\). Write \(C_X=EX^2\), \(\delta_X=(3C_X^2-EX^4)/(2C_X^2)\), and
\[
 M_X(h)=\frac{d}{dh}\log Ee^{hX}.
\]
MR Lemma 2.1 proves the finite Lee–Yang product for these exact real coefficients, with no Gaussian exponential factor:
\[
 Ee^{hX}=\prod_j(1+h^2a_j),\qquad
 a_j=y_j^{-2}>0,\qquad
 \sum_j a_j=C_X/2,\qquad
 \sum_j a_j^2=\delta_X C_X^2/6.
 \tag{LC6}
\]
Multiplicity and both paired imaginary zeros are accounted for by the product as written.

**Lemma 1.** For every \(h>0\),
\[
 \boxed{\quad
 M_X(h)\ge
 \frac{C_Xh}{1+\delta_X C_Xh^2/3}.
 \quad}
 \tag{LC7}
\]

**Proof.** The positive numbers \(p_j=2a_j/C_X\) sum to one. The product derivative and Jensen's inequality for the convex function \(a\mapsto(1+h^2a)^{-1}\) give
\[
 \frac{M_X(h)}{C_Xh}
 =\sum_j\frac{p_j}{1+h^2a_j}
 \ge
 \frac1{1+h^2\sum_jp_ja_j}
 =\frac1{1+\delta_X C_Xh^2/3}.
\]
The first moment of \(a\) under this probability law is finite by LC6. Countable Jensen and the locally convergent product derivative are therefore legitimate. There is no restriction on the magnitude of \(h\), and no truncated Taylor expansion is used. \(\square\)

The coefficient \(1/3\) uses the convention \(\delta_X=-\kappa_4(X)/(2C_X^2)\). LC7 is a consequence of the credited finite product, not an assumed equation of state. It is not applied to an infinite limiting Lee–Yang product, where a Gaussian factor might occur.

## 3. An explicit magnetization lower scale for the deficit

Use the same dimensionless field convention as MR:
\[
 m_c(h)=\langle\sigma_0\rangle^+_{\beta_c,h}.
\]
It is nondecreasing, belongs to \((0,1]\) for \(h>0\), and tends to zero at zero field. Strict positivity follows, for example, by comparison with independent spins in field \(h\), giving \(m_c(h)\ge\tanh h\). The continuity at criticality is the established theorem of Aizenman–Duminil-Copin–Sidoravicius; no rate is assumed.

MR5 gives \(C_R\asymp R^3\chi(R)\), \(W_R\asymp R^3\), and \(\chi(R)\to\infty\). Consequently
\[
 h_R^0:=W_R/C_R\longrightarrow0,\qquad
 m_R=m_c(h_R^0)\longrightarrow0.
 \tag{LC8}
\]
All scales are real. The function \(m_R\) is a deterministic observable of the original model, not a selected subsequence or an assumed power law.

For every finite \(S\), the physical comparison proved in MR12, in the unnormalized field coordinate \(h\), is
\[
 M_{X_S}(h)
 \le \left(\sum_{x\in S}w_R(x)\right)m_c(h)
 \le W_Rm_c(h).
 \tag{LC9}
\]
It uses \(w_R(x)\le1\), increase to a homogeneous field, increase of couplings to a larger box, and a final plus-boundary upper bound. It does not change the zero-field law selecting a random domain.

**Theorem 2.** Fix \(0<\eta<1\). At every scale satisfying \(2m_R\le\eta\), every finite \(S\) with \(r_S\ge\eta\) obeys
\[
 \boxed{\quad
 \delta_S\ge\frac{3C_S}{4m_R^2W_R^2}.
 \quad}
 \tag{LC10}
\]
The original full source satisfies, for every sufficiently large real \(R\),
\[
 \boxed{\quad
 \delta_R\ge\frac{3C_R}{4m_R^2W_R^2}.
 \quad}
 \tag{LC11}
\]

**Proof.** For the realized finite domain choose the actual scalar field
\[
 h_S=\frac{2m_RW_R}{C_S}.
\]
Since \(r_S\ge\eta\ge2m_R\), one has \(h_S\le h_R^0\). Monotonicity and LC9 give \(M_{X_S}(h_S)\le W_Rm_R\), while LC7 gives
\[
 M_{X_S}(h_S)\ge
 \frac{2m_RW_R}{1+\delta_SC_Sh_S^2/3}.
\]
The positive factor \(m_RW_R\) can be divided out. The denominator must be at least two, so
\[
 \delta_S\ge\frac3{C_Sh_S^2}
 =\frac{3C_S}{4m_R^2W_R^2}.
\]
This proves LC10.

For LC11, first fix \(R\) sufficiently large that \(2m_R<1\). Choose a fixed \(\eta\) strictly between \(2m_R\) and one, and exhaust the full free state by increasing finite free boxes. At this fixed scale, the summable source and convergence of finite spin marginals imply \(C_S\to C_R\) and \(E_SX_S^4\to EX_R^4\). For example, truncate the source to a fixed finite set, take the box limit, and then remove the truncation using the deterministic \(\ell^1\) tail bound. Eventually \(r_S\ge\eta\), so LC10 passes to LC11. Only after this fixed-scale volume passage is the limit in \(R\) taken. No positive-field thermodynamic derivative is interchanged with a zero-field source limit. \(\square\)

The factor \(3/4\) is the maximum of \(3(a-1)/a^2\) over the analogous choice \(h_S=a m_RW_R/C_S\), attained at \(a=2\). This optimizes this one Jensen-based comparison; no optimality for the physical deficit is asserted.

In particular \(\delta_R/(C_R/W_R^2)\ge3/(4m_R^2)\to\infty\). The corresponding finite-domain estimate is uniform. MR had already proved this qualitative divergence by its all-amplitude remainder; the new content here is the explicit modulus and the relative-information conclusions below. Since \(C_R/W_R^2\to0\), LC11 still gives no fixed positive Binder floor.

## 4. Comparison with the actual source envelope

Retain the original WS quantities
\[
 \lambda_R=F_R(0),\qquad
 \vartheta_R=\frac{W_{R/\sqrt2}}{W_R},\qquad
 a_R=\frac{C_R}{\lambda_RW_R}.
\]
The proved WS4–WS5 identities give
\[
 F_R(x)\le\lambda_R,\qquad
 \lambda_RW_{R/\sqrt2}\le C_R\le\lambda_RW_R,
\]
\[
 0<\vartheta_0\le\vartheta_R\le a_R\le1,\qquad
 s_{*,R}=\lambda_R^2/C_R,\qquad
 \frac{C_R}{W_R^2}=a_R^2s_{*,R}.
 \tag{LC12}
\]
The constant \(\vartheta_0\) is numerical and independent of every real \(R\ge1\). The Gaussian mass comparison proves its existence. The upper response bound uses positivity of the actual covariance spectral measure and the Gaussian Fourier multiplier; it needs no radial monotonicity or assumed two-point exponent.

For finite free \(S\), GKS comparison and nonnegative source weights give
\[
 0\le F_S(x)
 \le\sum_{y\in S}w_R(y)G(x,y)
 \le F_R(x)\le\lambda_R.
\]
Consequently
\[
 s_{*,S}\le\lambda_R^2/C_S.
\]
Combining this with LC10–LC12 yields the central relative bound
\[
 \boxed{\quad
 \frac{\delta_S}{s_{*,S}}
 \ge\frac{3r_S^2a_R^2}{4m_R^2}
 \ge\frac{3\eta^2\vartheta_0^2}{4m_R^2}
 \quad(r_S\ge\eta,\ 2m_R\le\eta),
 \quad}
\]
\[
 \boxed{\quad
 \frac{\delta_R}{s_{*,R}}
 \ge\frac{3a_R^2}{4m_R^2}\longrightarrow\infty .
 \quad}
 \tag{LC13}
\]
All quantities in a ratio refer to the same experiment. No source or variance from a comparison graph appears.

## 5. Complete odd information and the reliability cost

FI22 proves for the complete original odd posterior in the class LC5
\[
 {\cal J}(Y)\le3s_*(B^2+B).
 \tag{LC14}
\]
The proof retains the original posterior denominator: local channels are compared to independent hard erasures, the two original FK partitions are then revealed, and the enhanced source projection is exactly a squared-source-marked two-layer connection probability. The rooted FK moment bound controls that probability. Revealing the partitions is used only in this upper direction.

**Corollary 3.** Under Theorem 2's finite-domain condition,
\[
 \boxed{\quad
 \frac{{\cal J}_S(Y)}{\delta_S}
 \le \frac{4m_R^2}{r_S^2a_R^2}(B_S^2+B_S).
 \quad}
 \tag{LC15}
\]
For the original full source, the same formula holds with \(r_S=1\), \({\cal J}_S={\cal J}_R\), and \(\delta_S=\delta_R\). In particular,
\[
 B_R=o(m_R^{-1})
 \quad\Longrightarrow\quad
 {\cal J}_R(Y_R)/\delta_R\longrightarrow0.
 \tag{LC16}
\]
The same implication is uniform over \(r_S\ge\eta\) if \(B_S\le b_R=o(m_R^{-1})\).

**Proof.** Divide LC14 by the positive \(\delta\) and use LC13. For LC16, \(m_R^2B_R^2\to0\) and \(m_R^2B_R=m_R(m_RB_R)\to0\). The uniform statement uses \(r_Sa_R\ge\eta\vartheta_0\). \(\square\)

This includes fixed finite or countable total reliability, arbitrary strengths, hard observations, and allowed repeated records. For \(N\) deterministic hard sites, the diagonal Bernoulli-variance term in FI21 vanishes, so \(B^2+B\) in LC15 can be replaced by \(N^2\).

Conversely, if a record captures a fraction \(\alpha>0\) in the precise sense \({\cal J}_S(Y)\ge\alpha\delta_S\), then
\[
 \boxed{\quad
 B_S\ge
 \frac{\sqrt{\,1+\alpha r_S^2a_R^2/m_R^2\,}-1}{2}.
 \quad}
 \tag{LC17}
\]
For \(N\) hard sites the sharper necessary cost is
\[
 N\ge\frac{\sqrt\alpha\,r_Sa_R}{2m_R}.
\]
Again the original full-source version has \(r_S=1\). Thus capture of a fixed fraction needs a diverging budget at least \(c_{\alpha,\eta}/m_R\), uniformly on variance-retaining domains. Neither a matching construction nor an optimal threshold follows.

For a standard posterior certificate define
\[
 \Delta_Y={\cal J}(Y)
 -\operatorname{Var}\{E(X^2/C\mid Y)\}.
\]
The trivial but useful inequality \((\Delta_Y)_+\le{\cal J}(Y)\) shows that all the same upper bounds and necessary costs apply to positive certificate capture \(\Delta_Y\ge\alpha\delta\). No new sign theorem for an arbitrary posterior deficit is needed. Small complete odd information is a restriction on these observation experiments; it is not an upper bound on the original \(\delta_R\).

## 6. Relative capture in the credited SOA domain

The fully read peer SOA main and complete review already prove a complete actual weak-channel bound. Retain its independent copied direct-Gaussian or magnitude-retaining physical-quotient kernels, with the same channel choice at the two precision levels, and the exact rate condition
\[
 0\le r_i^+\le r_0<1,\qquad
 0\le r_i^-\le 6^{-1/(1-r_0)}r_i^+.
\]
The strong balanced reliability is \(e_i=b(r_i^+)\) for the direct channel and \(e_i=b(r_i^+)^2\) for the physical quotient. The raw ordered pair of spin observations is a different experiment. On the copy index set let
\[
 e_i=\varepsilon_i^+,\qquad
 K=D_{\sqrt e}\,G\,D_{\sqrt e},\qquad
 \kappa=\|K\|_{\rm op}<1,\qquad
 J=\operatorname{Tr}(K^2),\qquad
 A_e=\sum_i e_i s_i^2.
\]
Here \(G\) is the original spin covariance with repeated physical rows and columns as needed, not the overlap covariance \(G^2\). The variables \(s_i=F(x_i)^2/C\) use the original source. SOA6–SOA7 give, writing \(x=\kappa^2\) and \(h=1-x\),
\[
 {\cal J}(Y^-)
 \le \frac{A_e}{h}e^{J/h}P(x,J),
\]
\[
 P(x,J)=
 (1+J/h)^2+\frac{2J}{h^2}
 +\frac{4x}{h}(1+J/h)+\frac{4x(1+x)}{h^2}.
 \tag{LC18}
\]
No new proof of SOA's posterior denominator bridge is claimed here. Its complete proof and review were read before adopting this displayed statement. Its bounded-trace and stated growing-logarithmic absolute bounds retain their prior attribution.

The inherited SOC source contraction can also be checked without inverting a covariance. On the finite physical union of source and observer sites let \(G_0\) be the spin covariance, let \(P_0\) map physical coordinates to their observation copies, and let \(w\) be the original source vector, extended by zero where necessary. Put \(T=D_{\sqrt e}P_0G_0^{1/2}\). Then \(TT^{\mathsf T}=K\) and
\[
 \sum_i e_i s_i
 =\frac{\|T G_0^{1/2}w\|^2}{\|G_0^{1/2}w\|^2}
 \le\|TT^{\mathsf T}\|_{\rm op}=\kappa.
\]
This proof permits singular covariances on the copy space and repeated physical locations. Fixed-scale source and copy exhaustion give the inherited infinite version. Thus \(A_e\le\kappa s_*\).

Fix \(0<\bar\kappa<1\), put \(\bar h=1-\bar\kappa^2\), and assume \(\kappa\le\bar\kappa\). The explicit polynomial gives
\[
 {\cal J}(Y^-)\le
 C_{\bar\kappa}s_*(1+J)^2e^{J/\bar h},
 \qquad
 C_{\bar\kappa}=
 \frac{3+8\bar\kappa^2+4\bar\kappa^4}{\bar h^3}.
 \tag{LC19}
\]
Indeed each of the four nonnegative terms in \(P\) is bounded by its displayed constant times \((1+J)^2/\bar h^2\), and \(\kappa\le1\). The constant is intentionally not optimized.

On \(r_S\ge\eta\), LC13 and LC19 imply
\[
 \frac{{\cal J}_S(Y^-)}{\delta_S}
 \le \frac{4C_{\bar\kappa}}{3r_S^2a_R^2}
       m_R^2(1+J_S)^2e^{J_S/\bar h}.
 \tag{LC20}
\]
The original full-source version again has \(r_S=1\). In particular, a common finite trace bound and a common strict norm margin give
\[
 {\cal J}_R(Y_R^-)=o(\delta_R).
\]
The same holds uniformly on the variance-retaining finite domains. A statement with only \(\kappa_R<1\) at each scale, allowing \(\kappa_R\uparrow1\), does not follow.

If instead \({\cal J}_S(Y^-)\ge\alpha\delta_S\) for a fixed \(\alpha>0\), then necessarily
\[
 \frac{J_S}{\bar h}+2\log(1+J_S)
 \ge 2\log(m_R^{-1})
       +\log\!\left(\frac{3\alpha r_S^2a_R^2}
                           {4C_{\bar\kappa}}\right).
 \tag{LC21}
\]
Consequently, for any such sequence of captures with \(r_S\ge\eta\),
\[
 \boxed{\quad
 \liminf_{R\to\infty}
 \frac{J_S}{\log(m_R^{-1})}
 \ge2(1-\bar\kappa^2).
 \quad}
 \tag{LC22}
\]
To justify the last step, if a subsequence had ratio bounded strictly below the stated number, then \(J_S=O(\log(m_R^{-1}))\) on that subsequence. Its logarithmic correction would be \(o(\log(m_R^{-1}))\), contradicting LC21. The argument also covers the full source. This is a necessary trace cost in SOA's exact channel domain, not a universal information threshold. No lower bound proportional to \(\log R\) is asserted without a quantitative modulus for \(m_c\).

For completeness, B14 LR's same-site additive estimate \(J_{\rm site}\le Ls_*\), under its own stated strict strong/weak norm condition, combines with LC13 to give \(J_{\rm site}/\delta\to0\). This last statement remains about the additive subspace. The complete posterior conclusions above come from FI or SOA, with their separate hypotheses.

## 7. The exact one-current random domain

Let \(S_n\) be exactly MR2/SD's intersection of the six reflected-plane avoidance regions from one vacuum current. The planes have distance \(n\), the current law is the original \(\mathbf P^\varnothing\), and no independence between faces is introduced. The already proved variance estimate gives
\[
 \mathbf P^\varnothing(r_{S_n}<\eta)
 \le \frac{KR}{(1-\eta)n}
 \qquad(n\ge8R).
 \tag{LC23}
\]
Conditionally on a realized nonempty \(S_n=S\), consider its explicitly defined ordinary free Ising experiment LC3–LC5. Any observation schedule determined by \(S\) is prescribed for that conditional experiment. Its independent noises and the spins do not feed back into the current law.

Suppose its reliability budget is at most \(b_R\) on every domain with \(r_S\ge\eta\). For \(2m_R\le\eta\), LC15 gives the actual-current probability bound
\[
 \boxed{\quad
 \mathbf P^\varnothing\!\left(
 \frac{{\cal J}_{S_n}(Y)}{\delta_{S_n}}
 >\frac{4m_R^2}{\eta^2\vartheta_0^2}(b_R^2+b_R)
 \right)
 \le\frac{KR}{(1-\eta)n}.
 \quad}
 \tag{LC24}
\]
On an empty domain set the displayed ratio to zero, so no division by its zero variance is made. Finite nonempty sources have positive deficit by the finite product or the inherited GHS source insertion.

If \(n(R)/R\to\infty\) and \(b_R=o(m_R^{-1})\), the ratio in LC24 tends to zero in \(\mathbf P^\varnothing\)-probability through all real \(R\). The same domain-uniform reasoning applies to LC20 under common SOA constants. The cost inequalities LC17 and LC21 apply on the good event to each domain that attains the stated fractional capture.

No additive Binder transport error is divided by \(C_R/W_R^2\). Only the probability of failing the variance-retention condition is paid. This is why \(R/n\to0\) suffices. The auxiliary conditional experiment is not identified with the source law obtained by mixing over current domains, and no mixed-law Binder cumulant is used.

## 8. Passage to complete records and the research boundary

The full-source posterior bounds use FI's proved order of passages: finite free volume for a fixed finite source and observer, restore the summable source at fixed \(R\), exhaust countable independent records by the \(L^2\) martingale, and only then send real \(R\to\infty\). The SOA countable version additionally requires its common norm and trace controls on finite copy windows. The new LC7 is proved only in finite volume; LC11 passes the zero-field source moments by the separate fixed-scale exhaustion described in Theorem 2.

The new substantive combination is quantitative: actual critical continuity supplies a definite modulus separating the physical deficit from the maximum one-site source scale. Complete odd information under a small reliability budget, or under a bounded SOA norm and trace budget, then captures a vanishing fraction of that physical deficit. A protocol aimed at transferring a fixed fraction must leave those regimes with the explicit costs above.

This does not establish that such a protocol exists at the required cost, that the FI enhanced connection reconstructs the original source, or that an even-posterior estimate survives the necessary larger budget. It also does not establish a fixed positive Binder floor. The unknown magnetization modulus prevents assigning a power of \(R\) to the new cost. The original exponent, non-Gaussian continuum amplitude, every-real-mesh scaling limit, OS requirements, and full Möbius covariance remain open.

## 9. Provenance and formation

The author had completely read the frozen MR1–MR25 and FI0–FI31 manuscripts before writing this note, as well as the complete SOA main and its complete nonparticipant review from the immutable B15 peer intake. The FI manuscript subsequently received a narrow source-reference and uniform-norm scope correction in its comparison paragraph; FI21–FI24, used here, were unchanged. The current FI source identity and its preserved v1 are recorded in the source receipt. MR and FI's separate nonparticipant reviews are required before this composition is promoted to a batch premise.

The WS main and its earlier complete review were already accepted in this unit. The complete actual Gaussian source-envelope proof in its Sections 1–2 was freshly reread for LC12. Its formula is also reproduced and explained here. The rooted FK moment, local erasure comparison, and complete posterior denominator argument retain FI's actual proof and ancestry. None of the source authors is assigned authorship of LC7, the field choice in LC10, or the relative-capture composition.

The scalar Jensen step and the first modulus optimization were developed by root after MR/FI progress synopses, without sending those derivations into the unfrozen author branches. The manuscript was written after both author freezes and after reading their complete bodies. A subsequent reviewer of this complete LC draft did not participate in that formation. No checker, numerical integral, simulation, parameter scan, or old verification was executed for LC; the statements are analytic consequences with their inequalities and limit orders explicit.

Primary context was checked directly: Aizenman–Duminil-Copin–Sidoravicius's author PDF, introductory field convention and limit, Theorem 1.2 and Corollaries 1.4–1.5; and Borgnia–Chung–Shapiro's finite product and magnetic-response comparison in Sections 2–3. The latter is credited for that general strategy, with no planar exponent or gap theorem imported. Their complete paper proofs were not newly audited. The exact read ranges and web receipts, current local source hashes, and SOA canonical/original review boundaries are saved in the companion source receipt.

Relevant proofs and records:

- [MR complete finite product, field comparison, and same-domain theorem](batch15-spatial-magnetic-response.md), [MR review](../msg/batch15-spatial-magnetic-response-review.md).
- [FI full source posterior and exact enhancement gap](batch15-posterior-fk-incidence.md), [FI review](../msg/batch15-posterior-fk-incidence-review.md), [FI narrow scope amendment](../msg/batch15-posterior-scope-amendment.md).
- [WS source envelope](weak-observation-gaussian-source.md), [WS complete retained review](../msg/weak-observation-gaussian-source-review.md).
- [B14 local-record ceiling](batch14-local-record-ceiling.md), [its retained review](../msg/batch14-local-record-ceiling-review.md).
- [Exact SOA main and review in the B15 peer intake](../input/batch15-posterior-peer-intake.json).
- [Root development record](../msg/batch15-root-development.md) and [LC source receipt](../input/batch15-relative-deficit-source.json).
- M. Aizenman, H. Duminil-Copin, V. Sidoravicius, [Random Currents and Continuity of Ising Model's Spontaneous Magnetization](https://www.unige.ch/~duminil/publi/Ising3d.pdf), author PDF dated 20 February 2014.
- N. Borgnia, J.-H. Chung, J. Shapiro, [Comparing the Lee–Yang gap with the mass gap in the sub-critical planar Ising model](https://arxiv.org/html/2609.25348v1), version 1. The comparison in Section 3 is an antecedent, not an input of a critical exponent here.
