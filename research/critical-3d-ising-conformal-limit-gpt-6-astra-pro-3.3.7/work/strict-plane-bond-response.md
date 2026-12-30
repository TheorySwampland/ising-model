# A strict plane-bond response for every nonzero nonnegative summable source

2026-10-12 UTC. Unit **Ising 3.3.7**. Authors and mathematical contributors: **root** and **audit_response**. Author version **v1**; new independent review, author acceptance and publication are pending.

The actual critical free state has a strictly positive response to any fixed plane-bond agreement observable for every nonzero nonnegative upper-half-space source in \(\ell^1\). A finite duplicated-spin identity, two disjoint paths and finite energy give an explicit diagonal response. The already proved **entrywise** sign in CC then extends it to the whole source, including an absolutely convergent sum of its diagonal contributions. This is a fixed-source strictness result. Its guaranteed amount degenerates at the original continuum-source scale; no macroscopic response floor or Gaussian contradiction is obtained.

## 1. Original law, fixed observable and theorem

Keep the prescribed zero-field, unit-nearest-neighbor critical free state \(\mu=\mu_{\beta_c}^{\mathrm f}\) on \(\mathbb Z^3\), with interaction exponent \(\beta_c\sigma_u\sigma_v\) per unordered edge and \(0<\beta_c<\infty\). Define
\[
 H=\{x_1>0\},\quad P=\{x_1=0\},\quad
 \theta(x_1,z)=(-x_1,z),\quad
 \mathcal B=\sigma(\sigma_i:i\in P),\quad\pi=\mu|_{\mathcal B}.
 \tag{SPB1}
\]
Fix **one** nearest-neighbor plane edge \(e=\{i,j\}\), with \(i=(0,i'),j=(0,j')\), \(|i'-j'|_1=1\), and use
\[
 W_e=\frac{1+\sigma_i\sigma_j}{2}=\mathbf1_{\{\sigma_i=\sigma_j\}}.
 \tag{SPB2}
\]
This is a bounded, global-spin-flip-even observable in the nonnegative-coefficient even-polynomial class. No coordinatewise spin monotonicity is asserted for it. The same fixed \(e\) will apply to every source below.

For a deterministic nonzero \(w:H\to[0,\infty)\) with \(S_w:=\sum_xw_x<\infty\), let
\[
 U_w=\sum_{x\in H}w_x\sigma_x,\qquad
 v_w=\operatorname{Var}_\mu(U_w\mid\mathcal B),\qquad
 B_e(w)=-\operatorname{Cov}_\pi(v_w,W_e).
 \tag{SPB3}
\]
The spin series converges uniformly and absolutely; \(v_w\) is bounded. For \(x=(L,z)\in H\), write
\[
 n_e(x)=2L+|z-i'|_1+|z-j'|_1,\qquad
 \epsilon_c=(1+e^{12\beta_c})^{-1},\qquad
 t_c=\tanh(2\beta_c),\qquad
 b_e(x)=\epsilon_c^{n_e(x)+2}t_c^{n_e(x)}>0.
 \tag{SPB4}
\]
**Theorem.** For the original state and every source just specified,
\[
 \boxed{\quad B_e(w)\ \ge\ \sum_{x\in H}w_x^2b_e(x)\ >0.\quad}
 \tag{SPB5}
\]
The series on the right is finite. In particular, if \(x=(L,i')\), then
\[
 B_e(\mathbf1_{\{x\}})\ge
 \epsilon_c^{2L+3}\tanh(2\beta_c)^{2L+1}>0.
 \tag{SPB6}
\]
There is no H2, \(E_\Delta\), Gaussian assumption, long-distance asymptotic or hidden-domain comparison in this theorem. Nonnegativity of the source coefficients is essential to the use of the entrywise sign below; an extension of SPB5 to signed sources is not asserted.

## 2. An exact finite duplicated-spin covariance

Initially let \(\mu_{\Lambda,\beta}\) be a finite zero-field free Ising law on an induced nearest-neighbor vertex set \(\Lambda\), at a fixed finite \(\beta>0\). More generally the elementary identities below allow nonnegative edge coefficients \(J_e\). Write \(Z_\Lambda=\sum_\sigma\exp(\sum_eJ_e\sigma_{e_-}\sigma_{e_+})\). Take two independent samples \(\sigma,\sigma'\) of this finite law and set \(\tau_v=\sigma_v\sigma'_v\).

The map \((\sigma,\sigma')\leftrightarrow(\sigma,\tau)\) is a bijection. Therefore the **actual** law of \(\tau\) and the conditional law of \(\sigma\) given \(\tau\) are
\[
 Z_\Lambda(\tau)=\sum_\sigma
  \exp\!\left[\sum_eJ_e(1+\tau_{e_-}\tau_{e_+})\sigma_{e_-}\sigma_{e_+}\right],
 \quad
 \rho_\Lambda(\tau)=\frac{Z_\Lambda(\tau)}{Z_\Lambda^2},
 \quad
 \mu^\tau_\Lambda=\mu_{\{J_e(1+\tau_{e_-}\tau_{e_+})\}}^{\mathrm f}.
 \tag{SPB7}
\]
The identity \(\sum_\tau Z_\Lambda(\tau)=Z_\Lambda^2\) pays normalization. This \(\tau\) is an auxiliary product of two independent samples used to prove a covariance of the original law. It is not the physical folded disagreement set, nor a replacement for its source-biased distribution.

For finite vertex sets \(A,B\), write \(\sigma_A=\prod_{v\in A}\sigma_v\) and similarly for \(\tau_B\). Directly,
\[
 \begin{aligned}
 \operatorname{Cov}_{\mu_{\Lambda,\beta}}(\sigma_A,\sigma_B)
 &=E_{\mu_{\Lambda,\beta}^{\otimes2}}
      [\sigma_A(\sigma_B-\sigma'_B)]\\
 &=E_{\rho_\Lambda}\left[(1-\tau_B)
                \mu^\tau_\Lambda(\sigma_{A\triangle B})\right].
 \end{aligned}
 \tag{SPB8}
\]
There is **no additional factor \(1/2\)** in this identity. Such a factor belongs to the different formula using two differences, not to the single-difference expression on the first line.

For completeness, all terms on the last line are nonnegative. In any finite zero-field ferromagnet, expanding each edge factor as \(\cosh J(1+\sigma_u\sigma_v\tanh J)\) makes every monomial numerator a sum of nonnegative coefficients times a spin sum that is either zero or positive. Thus every spin-monomial expectation is nonnegative. Applying that observation to the modified nonnegative coefficients in SPB7, and using \(1-\tau_B\ge0\), proves finite GKS covariance nonnegativity through SPB8. Differentiating a normalized monomial expectation in one edge strength gives precisely such a covariance. Hence deleting nonnegative edges can only decrease that expectation. Coincident labels reduce by \(\sigma_v^2=1\); no distinct-tag restriction is needed for this GKS step.

These are classical duplication and GKS arguments; their actual source reading and the distinction from the physical CC fold are recorded in Section 8.

## 3. A prescribed product pattern costs one finite-energy factor per vertex

Return to uniform edge strength \(\beta\) on the finite nearest-neighbor graph. Its maximum degree is six. For either sign \(s\), every complete single-spin conditional probability satisfies
\[
 \mu_{\Lambda,\beta}(\sigma_v=s\mid\sigma_{\Lambda\setminus\{v\}})
 =\frac1{1+\exp(-2s\beta\sum_{u\in\Lambda:\,u\sim v}\sigma_u)}
 \ge\epsilon_\beta:=(1+e^{12\beta})^{-1}.
 \tag{SPB9}
\]
Conditioning on only some other spins preserves this lower bound by conditional expectation. If a pattern is prescribed on \(N\) distinct vertices, expose those vertices successively and apply this fact at each step. The probability of that pattern is at least \(\epsilon_\beta^N\), uniformly in the finite volume and the prescribed signs.

Let \(S\subset\Lambda\), \(|S|=N\), and prescribe a product pattern \(\tau_v=\eta_v\) on \(S\). Conditional on the **entire** independent \(\sigma'\), this event is exactly the pattern \(\sigma_v=\eta_v\sigma'_v\) on \(S\) in a fresh original \(\mu_{\Lambda,\beta}\) sample. Consequently
\[
 \rho_\Lambda(\tau|_S=\eta)
 =E_{\sigma'}\mu_{\Lambda,\beta}
       (\sigma_v=\eta_v\sigma'_v\text{ for all }v\in S)
 \ge\epsilon_\beta^N.
 \tag{SPB10}
\]
No pattern is imposed on \(\sigma'\), so there is no second factor \(\epsilon_\beta^N\). This proof does not assume that the product variables \(\tau_v\) are independent or have an iid marginal.

## 4. Two disjoint paths give a strict four-spin covariance

Take four distinct vertices \(a,b,i,j\) and simple vertex-disjoint paths \(P_+\) from \(a\) to \(i\), and \(P_-\) from \(b\) to \(j\), all contained in \(\Lambda\). Let their lengths be \(\ell_+,\ell_-\), and let
\[
 N=|V(P_+)\cup V(P_-)|=\ell_++\ell_-+2.
 \tag{SPB11}
\]
Apply SPB8 with \(A=\{a,b\}\), \(B=\{i,j\}\). On the event \(E\) that \(\tau=+1\) on every vertex of \(P_+\) and \(\tau=-1\) on every vertex of \(P_-\), one has \(\tau_B=-1\). All edges of both selected paths have strength \(2\beta\) in \(\mu^\tau_\Lambda\). The prescribed event has probability at least \(\epsilon_\beta^N\) by SPB10.

Keep just the two paths in that modified ferromagnet and delete all other edges. By the GKS monotonicity proved above,
\[
 \mu^\tau_\Lambda(\sigma_a\sigma_b\sigma_i\sigma_j)
 \ge \tanh(2\beta)^{\ell_++\ell_-}
 \qquad(\tau\in E).
 \tag{SPB12}
\]
Indeed the two remaining chains are independent, with all other vertices isolated. For a free chain, the change of variables from vertex spins to its initial spin and successive edge products is a bijection; the edge products are independent and have mean \(\tanh(2\beta)\). Thus each endpoint correlation is the product of these means. Isolated-spin factors cancel in the normalized expectation, and the four distinct endpoint observable factors between the two chains.

All contributions outside \(E\) in SPB8 are nonnegative, while \(1-\tau_B=2\) on \(E\). Hence the complete finite bound is
\[
 \boxed{\quad
 \operatorname{Cov}_{\mu_{\Lambda,\beta}}
       (\sigma_a\sigma_b,\sigma_i\sigma_j)
 \ge 2\epsilon_\beta^{\ell_++\ell_-+2}
             \tanh(2\beta)^{\ell_++\ell_-}>0.
 \quad}
 \tag{SPB13}
\]
No hard-path approximation to a source law occurs here: a specific event was retained inside an exact nonnegative finite covariance representation, with its actual probability lower bound.

## 5. Fixed critical free limit and the actual conditional response

For the prescribed plane edge and \(x=(L,z)\), choose the upper path from \((L,z)\) to \((L,i')\) along a simple coordinate-ordered shortest tangential route, and then vertically to \(i\). Choose the lower path from \((-L,z)\) to \((-L,j')\) in the same way and then vertically to \(j\). Their lengths are
\[
 \ell_+=L+|z-i'|_1,\qquad
 \ell_-=L+|z-j'|_1,
 \tag{SPB14}
\]
and their interiors lie in different open half-spaces. Each meets the plane only at its endpoint. Since \(i\ne j\), they are vertex-disjoint, even if their tangential projections overlap. Each individual path is simple. Their total length is exactly \(n_e(x)\) from SPB4.

At \(\beta=\beta_c\), take symmetric finite free boxes containing these **fixed** paths and let the boxes exhaust \(\mathbb Z^3\). The two- and four-spin cylinder moments in SPB13 converge to those of the specified canonical free state; the lower constant is independent of the box. Therefore
\[
 \operatorname{Cov}_{\mu}
       (\sigma_x\sigma_{\theta x},\sigma_i\sigma_j)
 \ge2b_e(x)>0.
 \tag{SPB15}
\]
No construction of an infinite-volume \(\tau\)-conditioned model at \(2\beta_c\) is required. Paths and marks are fixed before the free-volume limit. No mesh-dependent growing path is interchanged with that limit.

The original full-plane conditional-product theorem in [IF, Section 2][IF] gives reflected conditional iid open halves under \(\mu\), with the physical plane counted once. Let \(m_x=E_\mu(\sigma_x\mid\mathcal B)\). It gives
\[
 E_\mu(\sigma_x\sigma_{\theta x}\mid\mathcal B)=m_x^2,
 \qquad v_x:=\operatorname{Var}_\mu(\sigma_x\mid\mathcal B)=1-m_x^2.
 \tag{SPB16}
\]
For our plane-measurable observable, conditional expectation now identifies the response exactly:
\[
 -\operatorname{Cov}_\pi(v_x,W_e)
 =\operatorname{Cov}_\mu(\sigma_x\sigma_{\theta x},W_e)
 =\tfrac12\operatorname{Cov}_\mu
       (\sigma_x\sigma_{\theta x},\sigma_i\sigma_j)
 \ge b_e(x).
 \tag{SPB17}
\]
This factor \(1/2\) comes from the definition of \(W_e\), not from SPB8. The observable belongs to the actual CC/FCS positive even cone. It is an explicit finite plane observable, without selecting a generally nonlocal Bayes optimizer.

## 6. The inherited entrywise sign and all summable source coefficients

For \(x,y\in H\), define the original conditional covariance and its response coefficient
\[
 c_{xy}=\operatorname{Cov}_\mu(\sigma_x,\sigma_y\mid\mathcal B),
 \qquad a_e(x,y)=-\operatorname{Cov}_\pi(c_{xy},W_e).
 \tag{SPB18}
\]
[CC3 and CC14–16][CC], applied to the two nonnegative singleton sources, give **entrywise** \(a_e(x,y)\ge0\), including \(x=y\). This is the precise inherited sign used here. PO's positive-semidefinite order for source-index matrices would not by itself imply entrywise nonnegativity.

The complete CC proof actually read for this work starts with the finite **physical** fold, whose plane edges occur once. Its set law is proportional to \(Z_q(D)Z_t((H\setminus D)\cup P)\). The proved induced-domain partition inequality makes this law FKG. Conditional q-source two-point expectations increase with \(D\), whereas an even plane monomial in the t sector decreases. Conditional sector independence gives their nonpositive covariance. Fixed finite-cylinder passage followed by the actual full-plane conditional iid identification gives precisely the sign of SPB18. This reasoning uses the original weights; the auxiliary \(\rho_\Lambda(\tau)\) in SPB7 is not substituted for that different physical set law. CC's classical source attribution and its sign are inherited, not renamed as new results.

For a finite source set \(F\), conditional bilinearity gives
\[
 B_e(w\mathbf1_F)=\sum_{x,y\in F}w_xw_y a_e(x,y)
 \ge\sum_{x\in F}w_x^2a_e(x,x)
 \ge\sum_{x\in F}w_x^2b_e(x).
 \tag{SPB19}
\]
The first inequality discards nonnegative **off-diagonal terms of this same response**. It is not an addition of lower bounds on unrelated single-spin variances or full-complement reveal contributions. The second inequality is SPB17.

Here is the complete summability passage. Conditional Cauchy–Schwarz gives \(|c_{xy}|\le1\) on a common full-measure set for the countably many pairs; hence \(|a_e(x,y)|\le2\) suffices for absolute convergence of \(\sum_{x,y}w_xw_y a_e(x,y)\). If \(F_n\uparrow H\) is any finite exhaustion and \(r_n=\sum_{x\notin F_n}w_x\), then
\[
 \|U_w-U_{w\mathbf1_{F_n}}\|_\infty\le r_n\to0,
 \qquad
 \|v_w-v_{w\mathbf1_{F_n}}\|_\infty\le4S_w r_n\to0.
 \tag{SPB20}
\]
The second bound follows by bounding separately the change of the conditional second moment and the square of the conditional first moment by \(2S_wr_n\). It makes the actual responses converge. It also identifies their limit with the absolutely convergent double series, independently of exhaustion. The nonnegative diagonal partial sums in SPB19 increase to \(\sum_xw_x^2b_e(x)\), which is finite because \(b_e(x)\le1\) and \(\sum_xw_x^2\le S_w^2\). Passing to the limit proves SPB5. Some \(w_x>0\), so its strictly positive diagonal term proves the last inequality. This argument applies to each deterministic summable source; it makes no claim for random source coefficients selected after observing the spins.

## 7. Bayes consequence and the size of the certified amount

Set \(Q_w=(U_w-\theta U_w)/2\) and \(Z_w=E_\pi v_w\). SPB5 implies \(Z_w>0\): otherwise \(v_w\ge0\) would vanish almost surely and its response would be zero. Full-plane conditional iid and bounded summability give \(E(Q_w^2\mid\mathcal B)=v_w/2\), so \(z_w:=E Q_w^2=Z_w/2>0\). The actual full spin tilt \(d\mu_w=(Q_w^2/z_w)d\mu\) has plane marginal
\[
 R_w=\frac{d\pi_w}{d\pi}=\frac{v_w}{Z_w},\qquad
 B_e(w)=Z_w[\pi(W_e)-\pi_w(W_e)].
 \tag{SPB21}
\]
These are the same physical Bayes identities as PSB2–3 and PSB17, here extended to fixed \(\ell^1\) sources by the bounded passage just paid. In particular,
\[
 \|\pi_w-\pi\|_{\rm TV}
 \ge\frac{\sum_x w_x^2b_e(x)}{Z_w}>0,
 \qquad
 \operatorname{Var}_\pi(v_w)
 \ge4\left(\sum_xw_x^2b_e(x)\right)^2>0.
 \tag{SPB22}
\]
The TV inequality uses the single admissible test \(W_e\). For the second inequality use covariance Cauchy–Schwarz and \(\operatorname{Var}(W_e)\le1/4\). All quantities are finite because the source is bounded. These are fixed-source statements, not uniform lower bounds over a scaling family.

The fee is visible in the exact coefficient. With \(\lambda_c=-\log(\epsilon_ct_c)>0\),
\[
 b_e(x)=\epsilon_c^2e^{-\lambda_c n_e(x)}.
 \tag{SPB23}
\]
For illustration only, take the original candidate coefficients \(w_{a,x}=c a^{3-\Delta}f(ax)\) with fixed \(c>0\), \(\Delta\in(1/2,1)\), and nonzero \(f\ge0\) smooth and compactly supported in \(\{u_1\ge h\}\), \(h>0\). At each fixed sufficiently small real mesh the source is finite and nonzero, so SPB5 applies after its fixed-mesh free-volume passage. Since every used \(L\ge h/a\), the **certified right-hand side** \(\mathcal L_a(e):=\sum_xw_{a,x}^2b_e(x)\) satisfies
\[
 0<\mathcal L_a(e)
 \le\epsilon_c^2e^{-2\lambda_ch/a}\sum_xw_{a,x}^2
 =O_f\!\left(a^{3-2\Delta}e^{-2\lambda_ch/a}\right)\longrightarrow0.
 \tag{SPB24}
\]
The Riemann-sum bound for compact smooth \(f^2\) is uniform over all sufficiently small positive real meshes. SPB24 is an estimate on the explicit guaranteed amount \(\mathcal L_a\), while SPB5 says \(B_e(w_a)\ge\mathcal L_a(e)\). It supplies **no upper bound on the actual response** and no claim that the actual response decays exponentially. Tangential distance can further reduce this certificate. No H2 input is needed for this cost calculation, and no positive continuum-normalized conditional-variance or response floor has been proved.

## 8. Sources, actual reading and originality boundary

The directly read classical finite-GKS sources are Grimmett's [*Correlation inequalities for the Potts model*][GR], arXiv:0901.1625v2, model/statements at extracted 44–202 and complete required proofs 227–380, and the [Friedli–Velenik author Ising chapter][FV], general-interaction model/Theorem 3.49 and proof 4922–5176. These necessary domains were actually read during the preceding IDU formation; the elementary finite duplication/GKS proof was also written there and actually covered by its complete new review. SPB7–13 give the full new finite strictness deduction explicitly. No new reading of an unsuccessfully retrieved original Kelly–Sherman article, full book chapter or PDF page pixels is claimed. The old IDU review is not a review of SPB.

The full-plane input is [IF][IF], actually read in full, **159 LF**, through the GitHub plugin at fixed commit `fb22c4ebe822a3ba4c148fbdf56de3b2516a333e`, blob `aa38b75deb4bfb22ef40f08631ab311bac009acb`, during IDU preparation. Its Section 2 pays the actual reflection-conditionally-iid half-spaces at the critical free state and credits inherited IHR. Its deterministic-induced-domain uniqueness is not a new result here. Reading IF does not count as freshly reading every DSS, critical-continuity or IHR ancestor.

The entrywise sign source is own [CC][CC], frozen blob `0f31bc91afb452a16bf23c863f7caef3dbb7d0ac`. For this candidate, the author actually read **LF1–205**, including the entire required physical fold, partition lemma, FKG, opposite-domain-monotonicity proof and original-state identification in Sections 1–5, and **LF369–475**, including the source ledger and the remaining-scale warning. CC attributes its classical domain mechanism to Percus–Lebowitz; its own author's original-primary and page-reading records are not attributed to this author as fresh reading. The needed CC sign is adopted in its nonnegative-source, even-plane-observable scope; neither its old finite exploration nor its later scale reductions is a premise of SPB13.

The author also read the relevant PO LF1–185 discussion distinguishing signed-source positive-semidefinite order from the stronger entrywise assertion; FCS LF225–338's real response/compensation interface; and PSB LF17–63 and LF176–199's actual plane density and Bayes identity. These are document line ranges, not equation-label ranges. PO/FCS/PSB authorship or previous reading is disclosed in the handoff and adds no SPB independent vote. Bounded text searches and these readings found older finite-graph nonconstant examples and the original entrywise sign, but not this explicit original infinite-critical-state bond strictness bound in the actually read domain. No full-repository or worldwide novelty search is claimed. The theorem's content is the explicit strictness and summable-source combination, not a newly discovered GKS method or a newly discovered sign theorem.

## 9. Formation and the remaining original question

Root proposed the two-path product-pattern event, checked its constants and single-source response normalization, and requested the actual positive-even-cone witness and its nonnegative-source extension. Audit_response checked the entire finite and infinite argument, gave paths for one preassigned plane bond and arbitrary upper sites, and supplied the full diagonal summability, bounded source-law passage and cost statements. Both are mathematical contributors and cannot provide an independent review of this candidate.

The original fixed-normalization, all-positive-real-mesh \(\mathcal S'\) limit, all real Schwartz mixed moments, non-Gaussianity, full scalar OS package including clustering, smooth separated kernels, unit Riesz two-point normalization and full finite-image Möbius/SCT covariance remain **OPEN**. A single-source strict inequality, even for an explicit original plane bond and even after summing all diagonal source terms, does not pay the macroscopic response needed by PSB/PK or the compensated complete-cluster mechanism of FCS. No Gaussian branch has been excluded.

Only hand proofs, actual document/source reading and byte/text bookkeeping are used for this candidate. No mathematical program, numerical enumeration, CAS, simulation or old checker rerun was used. Only this new author manuscript and its assigned new handoff are written. New independent review, real author reception and publication remain pending at this v1 freeze.

[CC]: conditional-cumulant.md
[IF]: https://github.com/TheorySwampland/ising-model/blob/fb22c4ebe822a3ba4c148fbdf56de3b2516a333e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/information-flow.md
[GR]: https://arxiv.org/pdf/0901.1625
[FV]: https://www.unige.ch/math/folks/velenik/smbook/Ising_Model.pdf
