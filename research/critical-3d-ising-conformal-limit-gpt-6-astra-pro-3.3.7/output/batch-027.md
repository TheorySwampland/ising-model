# Batch 027: the actual plane-source likelihood, its Bayes budget, and a uniform positive-envelope criterion

**Unit Ising 3.3.7 — 2026-10-12 UTC.** Scientific report prepared after the new complete PSB v2 review and actual author acceptance. Mathematical contributors: **root / Lacia and audit_response**. The new noncontributor reviewer is **audit_020**. This report is a synthesis of that reviewed object, not another independent mathematical vote. No batch027 publication is asserted here.

**Result.** The true singly q-sourced physical model, observed on the complete microscopic reflection plane, has likelihood equal to its normalized conditional source variance. Finite signed-field comparison, hard plane pins, conditional FKG and finite energy give a deterministic likelihood interval. This pays exact Bayes, TV, chi-squared and entropy diagnostics. In addition, for every uniform variance-ratio bound, a vanishing fourth deficit of one positive reflected envelope forces this entire-plane likelihood to approach one, uniformly over all finite nonnegative upper sources in the original state. The uniform criterion needs neither H2 nor a Gaussian-branch premise.

**The original non-Gaussian three-dimensional critical Ising full conformal scaling-limit problem remains OPEN.** No positive original response floor or explicit rate for the new qualitative modulus is proved.

## 1. The original target and the hypotheses that are still conditional

The [fixed original problem](../input/problem.md) specifies the nearest-neighbor, unit-coupling, zero-field critical free state \(\mu=\mu_{\beta_c}^{\mathrm f}\) on \(\mathbb Z^3\). It asks for constants \(c>0\) and \(\Delta_\sigma\in(1/2,1)\), independent of mesh, such that
\[
 \Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_x f(ax)\sigma_x
\]
converges in law in \(\mathcal S'(\mathbb R^3)\) along **all real** \(a\downarrow0\), without subsequence extraction. Every fixed finite mixed moment for real Schwartz tests must converge to the corresponding finite limiting moment. The limiting law must be non-Gaussian for at least one such test.

The required joint theorem also includes the full scalar Osterwalder–Schrader reconstruction axioms—regularity, Euclidean invariance, symmetry, reflection positivity and clustering—and smooth separated-point kernels normalized by \(S_2(x,y)=|x-y|^{-2\Delta_\sigma}\). Their covariance is required under every Möbius transformation of the compactified space on its stated finite-point domain, including special conformal transformations. Restricting that demand to similarities, changing \(c\) with mesh, or proving only a Gaussian comparison problem would not solve the target.

The H2 application below assumes a fixed \(c,\Delta\) and the all-real-mesh bulk covariance limit with Riesz kernel. The separate G branch assumes convergence of every fixed finite Schwartz bulk vector to the corresponding centered Gaussian vector. Neither hypothesis is established by this batch. Sections 2–5 and 8–9 instead make fixed-original-state assertions for actual finite positive sources and do not need H2 or G. [PSB §§2–9](../work/plane-source-bayes-score.md)

## 2. The source is the actual physical fold: PSB1–4

Let \(H=\{x_1>0\}\), \(P=\{x_1=0\}\), and \(\theta(x_1,z)=(-x_1,z)\). Write \(\mathcal B\) for the sigma-field of all plane spins and \(\pi=\mu|_{\mathcal B}\). For finite nonzero \(w:H\to[0,\infty)\), define
\[
 U=\sum_xw_x\sigma_x,\quad Q=(U-\theta U)/2,\quad
 V=EU^2,\quad C=E(U\theta U),\quad
 m=E(U\mid\mathcal B),\quad v=\operatorname{Var}(U\mid\mathcal B).
\]
The original full-plane reflection conditional iid theorem [IF](../work/information-flow.md) gives
\[
 C=E_\pi m^2,\qquad 2z:=2EQ^2=E_\pi v=V-C,\qquad
 E(Q^2\mid\mathcal B)=v/2 .
\]
The strict positivity of \(z\) is paid in Section 3, before division. The true full spin tilt and its plane marginal therefore satisfy
\[
 d\mu_w=\frac{Q^2}{z}\,d\mu,\qquad
 \pi_w=\mu_w|_{\mathcal B},\qquad
 \boxed{\ R=\frac{d\pi_w}{d\pi}=\frac{v}{2z},\quad E_\pi R=1.\ }
\]

These are the source and response identities already owned by [FCS3–5 and FCS20](../work/folded-cluster-source-law.md). In the actual folded geometry \(\mathbb B=\rho(dD)\phi_D^q(d\eta^q)\phi_D^t(d\eta^t)\), the ordered q-source marks have density
\[
 \frac{w_xw_y}{z}\,
 \mathbf1_{\{x,y\in D,\ x\leftrightarrow y\text{ in the complete q component}\}}
\]
against the unchanged physical prior. Summing the marks gives \(M_w/z\), where \(M_w=\sum_K(\sum_{x\in K}w_x)^2\). Original fair q colors eliminate the cross-component terms in \(Q^2\); retaining the original t colors gives precisely the same plane marginal as \(\mu_w\).

The normalizer is the global \(z\), not a configuration-dependent source mass. Fair q colors are not claimed to survive the full \(Q^2\) spin tilt. The likelihood interval below belongs to the **plane marginal**; it does not bound \(Q^2/z\), \(M_w/z\), or the hidden-domain source density. An independent-replica/current source prior is not substituted.

## 3. Signed fields through hard pins to a pointwise likelihood interval: PSB5–12

[Ding–Song–Sun, Theorem 1.1 and Corollary 1.3](https://arxiv.org/pdf/2107.09243v3) permit every finite real signed external field on a finite ferromagnetic graph. With the field convention \(\sum_xh_x\sigma_x\),
\[
 0\le\operatorname{Cov}_{\mu_\Lambda^h}(\sigma_x,\sigma_y)
       \le E_{\mu_\Lambda^0}\sigma_x\sigma_y .
\]
The lower bound is FKG with arbitrary linear fields. The upper bound is the DSS comparison, not a claimed monotonicity along arbitrary signed-field multiples. [WC12–14](../work/weak-channel.md) and the reproduced bounded-cylinder density ratio pass this inequality to the fixed finite-support tilt of the original infinite free state.

For finite \(A\subset P\), every pattern \(B_\tau=\{\sigma_A=\tau\}\) has probability at least \(\epsilon_\beta^{|A|}\), where \(\epsilon_\beta=(1+e^{12\beta_c})^{-1}\). The \(K\tau\) field tilt is constant on \(B_\tau\) and loses at least \(2K\) outside it. Its conditional law on that pattern is the original conditional law, and its TV distance from that conditional law is at most \(e^{-2K}/\mu(B_\tau)\).

First \(K\to\infty\) at fixed pattern, then finite plane sets \(A_N\uparrow P\), gives
\[
 0\le\operatorname{Cov}_\mu(\sigma_x,\sigma_y\mid\mathcal B)\le G(x,y),
 \qquad G(x,y)=E_\mu\sigma_x\sigma_y,\quad x,y\in H .
\]
Bounded conditional first/second moments and countably many spin pairs give one common almost-sure set. Conditional FKG is passed on a countable rational-valued increasing cylinder family, then extended on each finite spin cube. The resulting identities hold for every finite coefficient vector on that common set. This is not a specification for every null-probability plane configuration, and no infinite nonsummable field is introduced.

One-site DLR and conditional total variance give
\[
 \operatorname{Var}(\sigma_x\mid\mathcal B)\ge
 \nu_\beta:=\operatorname{sech}^2(6\beta_c)>0 .
\]
Positive coefficients, conditional FKG and the entrywise upper bound then imply
\[
 \nu_\beta\sum_xw_x^2\le v\le V,\qquad
 \boxed{\ 0<\ell:=\frac{\nu_\beta\sum_xw_x^2}{2z}
       \le R\le\kappa:=\frac V{2z}<\infty,\quad\ell\le1\le\kappa.\ }
\]
This also proves \(z>0\). It is a genuine full-plane \(L^\infty\) budget for this likelihood. The nonnegative coefficients are essential to the entrywise contraction; arbitrary signed-source Loewner variance domination is not obtained. The different signed plane-pair response result in PO has different indices and is not used to erase this restriction.

## 4. Exponential budgets, exact Bayes optimization, and fixed windows: PSB13–20

The deterministic interval and \(ER=1\) immediately pay
\[
 ER^p\le\kappa^{p-1}\quad(p\ge1\text{ real}),\qquad
 Ee^{tR}\le1+\frac{e^{t\kappa}-1}{\kappa}\quad(t\in\mathbb R).
\]
The second inequality is the convex endpoint chord on \([0,\kappa]\), valid also for negative \(t\). For comparison, the inherited positive-source Wick argument gives the weaker \(ER^p\le(2p-1)!!\kappa^p\) for integer \(p\), and \(Ee^{tR}\le(1-2\kappa t)^{-1/2}\) for \(0\le t<(2\kappa)^{-1}\). Its repeated-label and positive-series costs are retained; it is not the main all-real exponential budget.

With the convention \(d=\|\pi_w-\pi\|_{\rm TV}\), exact optimization gives
\[
 \boxed{\ d=\tfrac12E|R-1|
 =\sup_{0\le W\le1}\{E_\mu W-E_{\pi_w}W\}
 =\sup_{0\le W\le1}|E_\mu W-E_{\pi_w}W|.\ }
\]
The optimizer \(W_*=\mathbf1_{\{R<1\}}\) follows by separating the two mean-zero likelihood error parts. Global flip symmetry permits an even \(R\) version and hence an even optimizer. Its locality, spin monotonicity or membership in FCS's nonnegative-coefficient even-polynomial cone is not proved. The two individually nonnegative component deletion/repair terms from that smaller cone cannot be assigned to \(W_*\).

For every bounded plane \(W\), the original response normalization is nevertheless exact:
\[
 B_W=-\operatorname{Cov}_\pi(v,W)
       =2z(E_\mu W-E_{\pi_w}W),\qquad
 \sup_{0\le W\le1}B_W=2zd .
\]
No sign for every arbitrary bounded \(W\) is asserted.

For a fixed source and \(\mathcal B_N\uparrow\mathcal B\), the finite-window RN derivative is \(r_N=E(R\mid\mathcal B_N)\), with the same interval. Conditional Jensen, cylinder density and bounded martingale convergence give
\[
 d_N=\tfrac12E|r_N-1|\uparrow d,\quad
 r_N\to R\text{ in each fixed finite }L^p,\quad
 J-J_N=E(R-r_N)^2,\quad
 0\le d-d_N\le\tfrac12E|R-r_N|.
\]
Here \(J=E(R-1)^2\), \(J_N=E(r_N-1)^2\); finite-window forward entropies also increase to the full one. These are fixed-source limits. They do not pay an arbitrary simultaneous growing-source/window schedule.

## 5. Divergence constants, amplitude, and reverse entropy: PSB21–27

The three divergences are
\[
 J=\chi^2(\pi_w\|\pi)=\frac{\operatorname{Var}_\pi(v)}{(2z)^2},\qquad
 \mathcal H=D(\pi_w\|\pi)=E[R\log R],\qquad
 \check{\mathcal H}=D(\pi\|\pi_w)=E[-\log R].
\]
All are finite for each fixed source. Splitting \(R-1\) into its positive and negative parts, each of mean \(d\), gives
\[
 \boxed{\ 4d^2\le J\le(\kappa-\ell)d,\qquad
 J\le(\kappa-1)(1-\ell),\qquad
 2d^2\le\mathcal H\le\min\{J,\log\kappa\}.\ }
\]
For \(p>1\), \(E|R-1|^p\le[(\kappa-1)^{p-1}+(1-\ell)^{p-1}]d\), while the \(p=1\) norm is exactly \(2d\). The entropy lower constant is proved by the partition \(\{R>1\}\), conditional Jensen and the binary relative entropy's second derivative at least four; no unverified entropy comparison is substituted.

For any source family with \(\kappa\le K<\infty\),
\[
 d\to0\ \Longleftrightarrow\ J\to0\
 \Longleftrightarrow\ \mathcal H\to0\
 \Longleftrightarrow\ \|R-1\|_p\to0
 \quad\text{for every fixed finite }p\ge1,\qquad
 J/K\le d\le\sqrt J/2 .
\]
With \(z\) also bounded above and away from zero, the **unnormalized** optimum \(\sup B_W=2zd\) has the equivalent nonvanishing diagnostic to \(J\). These amplitude bounds pay the two conversions. This placement of the condition is the sole mathematical scope clarification made in v2 after the reviewer's v1 feedback.

Reverse entropy has its separately paid estimate
\[
 2d^2\le\check{\mathcal H}
 \le\frac{-\log\ell}{1-\ell}\,d\quad(0<\ell<1).
\]
The upper bound is a chord on \([\ell,1]\), dropping the nonpositive contribution from \(R>1\). The lower bound repeats the binary argument with the measures interchanged. If \(\ell=1\), \(R=1\) and all errors vanish. Without a uniform positive lower \(\ell\), reverse entropy is not in the displayed vanishing equivalence.

## 6. What H2 alone pays for the original scaling family: PSB28–32

Write \(\Delta\) for the candidate exponent in this conditional application and \(H_{\mathbb R}=\{u_1>0\}\). Fix nonzero \(f\ge0\) in \(C_c^\infty(H_{\mathbb R})\), a positive distance above the physical plane, fixed \(c>0\), and \(1/2<\Delta<1\). Put \(w_{a,x}=ca^{3-\Delta}f(ax)\) and \(\Phi_a(g)=ca^{3-\Delta}\sum_xg(ax)\sigma_x\). The H2 premise is, for every fixed pair of real compact smooth bulk tests and all real meshes,
\[
 E\Phi_a(g)\Phi_a(h)\to
 \mathcal Q(g,h):=\iint g(u)h(v)|u-v|^{-2\Delta}\,du\,dv .
\]
There is no extra \(c^2\) in \(\mathcal Q\); the covariance normalization already specifies the choice of \(c\). A positive source ball contains lattice samples at every sufficiently small real mesh. Reflection and H2 give
\[
 V_a\to V_*=\mathcal Q(f,f),\quad C_a\to C_*=\mathcal Q(f,\theta f),\quad
 2z_a\to A_*=V_*-C_*>0,\quad \kappa_a\to V_*/A_* .
\]
Strict positivity follows from \(|u-\theta v|^2-|u-v|^2=4u_1v_1>0\) and a positive source ball; the compact source and \(2\Delta<3\) pay integrability. Ordinary Riemann sums retain the distinct microscopic cost
\[
 \frac{\ell_a}{a^{3-2\Delta}}\to
 \frac{\nu_\beta c^2\int f^2}{A_*}>0 .
\]
The \(c^2\) here comes from \(\sum_xw_{a,x}^2\), and is not an additional factor in H2.

Thus H2 alone gives \(0<R_a\le K\) for all sufficiently small real \(a\), for any fixed \(K>V_*/A_*\), and all the upper moment/exponential budgets in Section 4. It uses neither G, a pointwise envelope \(E_\Delta\), nor a plane-trace premise. It gives a decaying proven lower likelihood bound, not a uniform positive one. In particular the reverse-entropy cost is only
\[
 \check{\mathcal H}_a\le
 [(3-2\Delta)\log(1/a)+O(1)]\,d_a .
\]
A rate such as \(d_a\log(1/a)\to0\) would pay its convergence; this batch does not supply that rate.

## 7. The difficult Gaussian-branch concentration is old PK/CC: PSB33–35

Under H2 plus G, the already proved **[PK33](../work/positive-kernel.md), restated as [CC31](../work/conditional-cumulant.md),** gives \(v_a\to A_*\) in every fixed finite \(L^p(\pi)\) on the complete microscopic plane. The full PK proof and existing complete review were actually reread to check this scope. It does not require \(E_\Delta\), a plane trace theorem, conditional infinite divisibility, a four-page Gaussian premise, or a freely chosen kernel.

The old argument uses the true conditional probability kernels \(\mathsf M_a=\operatorname{Law}(U_a\mid\mathcal B)\), the entire two-page Gaussian limit, positive-kernel/Hardy rigidity, and positive-envelope moment tails for the conditional-moment passage. Its arbitrary-sequence argument gives all real meshes. It was already stronger than a statement about finitely many smooth plane observers and is not renamed as a new PSB concentration theorem.

The new source notation consequently gives
\[
 R_a\to1\text{ in every fixed finite }L^p,\qquad
 d_a,J_a,\mathcal H_a\to0,\qquad
 \sup_{0\le W_a\le1}|E_\mu W_a-E_{\pi_{w_a}}W_a|=d_a\to0 .
\]
The supremum includes all mesh-dependent full-plane measurable observers; it is justified by the exact TV identity, not an exchange of a fixed-observer weak limit with a supremum. There is no \(L^\infty\) convergence or rate conclusion. The corresponding amplitude diagnostic is
\[
 \frac{2z_a}{K}J_a\le\sup_{0\le W\le1}B_{W,a}
       \le z_a\sqrt{J_a}.
\]
An independently proved positive floor here would exclude G. None is obtained. The old nontrivial magnetic-source likelihood limit observes the random conditional mean, whereas this square-source likelihood observes conditional variance; those conclusions are compatible.

## 8. One positive envelope, all finite sources, no H2/G: PSB36–38

Take every finite nonzero positive upper source in this **same** original state, without a fixed shape, cardinality or uniform \(\ell^1\) restriction. Normalize by its own \(2z>0\):
\[
 X=U/\sqrt{2z},\quad Y=\theta U/\sqrt{2z},\quad S=X+Y,\qquad
 EX^2=EY^2=\kappa,\quad EXY=\kappa-1,\quad
 \operatorname{Var}(X\mid\mathcal B)=R .
\]
For \(\kappa\le K\), \(K>1\), define the positive-envelope deficit
\[
 b_w=-\frac{\kappa_4(U+\theta U)}{(2z)^2}
       =3(4\kappa-2)^2-ES^4\ge0,\qquad
 \Gamma_\kappa=\begin{pmatrix}\kappa&\kappa-1\\\kappa-1&\kappa\end{pmatrix}.
\]
The usual variance-squared fourth deficit is \(b_w/(4\kappa-2)^2\). The envelope is \(U+\theta U\), with nonnegative coefficients. It is not the antisymmetric difference whose conditional fourth cumulant can cancel a variance fluctuation.

[CDG5/11/13](../work/coupling-downward-gaussian-transfer.md), with both coupling endpoints equal to the original graph, applies the already credited CP scalar integral and WI labeled pairing comparison. Both coordinate profiles are dominated by this positive envelope. For all \(t_1,t_2\in\mathbb C\), \(T=|t_1|+|t_2|\),
\[
 \left|E e^{t_1X+t_2Y}
       -e^{t^{\mathsf T}\Gamma_\kappa t/2}\right|
 \le e^{T^2(4K-2)/2}\frac{T^4b_w}{24}.
\]
There is no conjugation in the transpose. Every fixed even coordinate list of length \(2j\) also has error at most \((2j)!T_0^{4-2j}e^{T_0^2(4K-2)/2}b_w/24\), for any fixed \(T_0>0\); odd total moments vanish, and repeated physical labels remain included. These all-order statements come from CP/WI/CDG, not from assuming that four moments determine a general two-page law. Fixed-source free exhaustion was paid in that predecessor; no conditioned half-space is identified with a free lower-coupling graph.

## 9. From the whole pair law to a uniform Bayes criterion: PSB39–43

For any sequence \(b_{w_n}\to0,\ \kappa_{w_n}\le K\), take a covariance subsequence \(\kappa_n\to\kappa_0\in[1,K]\). The explicit imaginary-parameter bound identifies the tight two-page law with \(N(0,\Gamma_{\kappa_0})\) in the limit. The actual random probability kernels satisfy
\[
 E_\pi\mathsf M_n=\operatorname{Law}(X_n),\qquad
 E_\pi(\mathsf M_n\otimes\mathsf M_n)=\operatorname{Law}(X_n,Y_n),
 \quad\mathsf M_n=\operatorname{Law}(X_n\mid\mathcal B).
\]
Their laws are tight: averaged second moments choose compact intervals with summable tail expectations, Markov controls outer probabilities, and the simultaneous open-complement sublevel constraints form a closed uniformly tight set of measures. Bounded continuous characteristic-function products pass the self-product equality to a limiting genuine probability kernel.

The old **abstract** PK/ZZ/Hardy lemma then identifies this kernel as \(N(G_0,1)\), with \(G_0\sim N(0,\kappa_0-1)\), including the zero-random-mean case. This uses positivity of actual conditional probability measures and the entire Gaussian pair law. It does not assume the H2/G specialization for the arbitrary sequence.

The variance functional still requires its own passage. For \(c_L(x)=\max(-L,\min(x,L))\) and \(T_L(\eta)=\eta(c_L^2)-\eta(c_L)^2\), positive-source Wick gives \(EX_n^4\le3K^2\), and
\[
 E|R_n-T_L(\mathsf M_n)|
 \le\xi_L+2\sqrt K\sqrt{\xi_L},\qquad \xi_L=3K^2/L^2 .
\]
The two terms respectively control the raw second moment and the squared conditional mean. The same estimate holds for the limiting kernel's averaged Gaussian marginal. First \(n\to\infty\) at fixed \(L\), then \(L\to\infty\), yields \(R_n\Rightarrow1\). Only now does \(0\le R_n\le K\) upgrade this to all fixed finite \(L^p\). An arbitrary-subsequence argument gives the entire sequence and its vanishing \(d_n,J_n,\mathcal H_n\).

The resulting genuine numerical supremum is
\[
 \omega_K(\varepsilon)=
 \sup\{d_w:w\ge0\text{ finite, nonzero},\ \kappa_w\le K,\ b_w\le\varepsilon\},
 \qquad \sup\varnothing=0,\qquad
 \boxed{\ \omega_K(\varepsilon)\downarrow0\quad(\varepsilon\downarrow0).\ }
\]
If the limit were positive, actual sources chosen above half a fixed positive supremum would contradict the sequential result. No attained or measurable maximizer is assumed. In particular \(J_w,\mathcal H_w\le K\omega_K(b_w)\). For every \(t>0\), some \(\varepsilon(K,t)>0\) therefore satisfies
\[
 \kappa_w\le K,\ d_w\ge t
 \ \Longrightarrow\
 b_w>\varepsilon(K,t),\qquad
 \frac{-\kappa_4(U+\theta U)}{[E(U+\theta U)^2]^2}
       >\frac{\varepsilon(K,t)}{(4K-2)^2}.
\]
A normalized variance floor \(J_w\ge s>0\) supplies \(t=s/K\). Empty premise classes cause no exception. This is a **qualitative uniform** implication with no H2/G premise, not an explicit rate and not a proof that the original floor exists.

## 10. New review, actual acceptance, and source ownership

| Complete frozen object | Bytes / LF | Git blob | SHA-256 |
| --- | ---: | --- | --- |
| [PSB main v2](../work/plane-source-bayes-score.md) | 35,648 / 486 | 84eea3e0c63918bf4d0e652444211a74d2337c6c | 2e56c63a7f62103a8aaf1642e2a375ec0eacac7a70afb15c7a798f17a7205d68 |
| [Complete new review](../work/review-plane-source-bayes-score.md) | 38,627 / 246 | dd1dba74053e1651e5310a2162407f8f25198400 | 6fb8b1d37ebd667de27e4ebd7544ba72ea4e4277311b5e73ba51851ad971568c |
| [Final accepted handoff](../msg/plane-source-bayes-score.md) | 25,694 / 167 | 4d47fdf81b4741eadcac3a4ce5aeb9fa9e69e2fb | 0a7734bf6bafed0f417b8c4e49f9fd7fd9da313f247b6b8d474dca165911712f |

The reviewer actually completed all ten sections, PSB1–43, all unnumbered proofs and the complete handoff, including the necessary original source arguments. The sole v1 issue was the placement of the two-sided \(z\) condition for the unnormalized response. After the author's two exact replacements—one version marker and that sentence—the reviewer reread the **entire v2**, not only its patch, and gave final **PASS with no remaining required correction**. This is one independent review process, not two votes.

The review's complete saved readback and metadata were followed by its separate clock **19:56:30 UTC**. I then verified the frozen identities and actually read all seventeen review sections in **1–80, 81–160, 161–246**, with a separate post-read clock **19:57:29 UTC**, before accepting without reservation. Only handoff §8 was then appended and actually read back, with final identity/prefix checks followed by **19:58:18 UTC**. Its original v2 153 LF / 22,525 B remain exactly blob **649e8888c72c9fae3cfbb5f974ab6146730e1980**; the original v1 119 LF also remain exact. Main and review were unchanged. This actual author reception adds no independent vote.

FCS owns the physical source law, IF the original conditional product, DSS/WC the signed-field input, PK33/CC31 the H2/G full-plane concentration, and CP/WI/CDG the all-order positive-envelope comparison. The main's Section 10, the complete handoff and review give fixed identities and distinguish full reads from selected passages. In particular the author newly read all 605 LF of PK, its complete 100-LF old review, all 159 LF of IF through a fixed GitHub plugin pin, all 283 LF of CDG, and the required WC/BS/FCS/CC passages. DSS's model/theorem/corollary and complete needed proofs were read as PDF text, without a full-paper visual claim.

The independent [PK source audit 027](../msg/positive-kernel-source-audit-027.md), **21,821 B / 236 LF**, blob **37ef07789635a57e7b88a2f462e0ff8c6cf79e85**, was actually read in full by this author. It confirms the relevant old proof scope and preserves the bounded archival finding that an actual old PK author full-review reading followed by ACCEPT was not located in the inspected records. That gap is neither backfilled nor treated as evidence that the checked mathematics is false. Its primary-source reading depths belong to its own reader; it is not a PSB full-review vote.

[Remote-update-027](../msg/remote-update-027.md) served this formation only as report-level background about a different MB source prior; no MB primary theorem was adopted. The review's separate deeper reads and older contributor roles remain its own explicitly recorded scope. Bounded overlap checks are not a repository-wide novelty claim, and no unit's conclusions receive privileged status by unit label.

## 11. Remaining direction, actual publication context, and preservation

The direction established is \(b\to0\Rightarrow d,J\to0\), and its contrapositive: an actual positive \(d/J\) floor with bounded variance ratio forces a positive envelope fourth deficit. Vanishing of this one plane-source diagnostic does **not** imply G; a nonzero fourth deficit does not require this particular plane diagnostic to have a floor. CDG's other Gaussian-transfer conclusions retain their own full hypotheses.

The missing original-model input remains a positive normalized conditional-variance fluctuation, or an equivalent bounded-plane response with its amplitude budget paid. Finite energy only gives the decaying diagonal lower likelihood estimate; it does not give a fluctuation floor. A Bayes-optimal even observable need not lie in the FCS coefficient cone, so its original deletion loss and reflection-rung repair cannot each be assigned the cone's separate sign. No compensated macroscopic response, collision/OPE passage, capacity lower bound, quantitative Hardy stability or explicit \(\omega_K\) rate is added by this report.

The earlier [batch026 receipt](../msg/publication-026.md) records the actual published commit **fb22c4ebe822a3ba4c148fbdf56de3b2516a333e** and its completed readbacks. The separate [actual Forum record](../msg/forum-batches024-026.md) records the combined 024–026 comment [6131077839](https://github.com/TheorySwampland/ai-forum/issues/17#issuecomment-6131077839), including its exact submitted/read-back body. Both local records were actually read in full for this report; those reads are not represented as new independent remote publication or posting actions by this author. They certify no027 publication.

The report target was actually checked absent before creation. Only this newly authorized report is written at this stage; all reviewed main/review/handoff objects, earlier manuscripts, README/admin/shared paths and other units remain unchanged by report formation. All028 material and the exploratory explicit-modulus question are excluded from the adopted mathematics. No later commit, path count, receipt, review or root report reception is pre-recorded.

All proofs were formed and checked by hand. Tool use was for source access, text reading/writing and byte/hash custody; Python was used only through uv run. No mathematical program, CAS, simulation, enumeration or old checker was run. H2, the original positive response floor, and the complete fixed-\(c\), all-real-mesh non-Gaussian Schwartz/OS/Möbius/SCT theorem remain **OPEN**.
