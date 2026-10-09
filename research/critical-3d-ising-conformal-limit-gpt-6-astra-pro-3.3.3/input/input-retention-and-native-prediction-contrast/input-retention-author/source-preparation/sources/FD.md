# Finite common-prefix source-disagreement mass and its source-correlation moment

Ising 3.3.1, complete author candidate by root and native, 2026-10-09 UTC. Scratch only; independent review and canonical adoption are separate. Root proposed the fully common prefix construction and finite mismatch-mass lower bound. Native reconstructed its two terminal dominations, killed-record measure, critical passage and source-sector localization. This does not replace the physical original NS law, prove an active remaining-graph capture estimate, or close an original O1–O5 obligation.

The result is a positive lower bound for a **finite first-disagreement measure** between two conditional record laws, together with an O(delta) second moment of its prospective original-source correlations. It also implies a positive original-P probability of hitting the corresponding predictable query region. It is not inferred from large KL by reversing Pinsker, and it is not identified with the possibly unbounded original sum of R-weighted local TV. Each unit's conclusions continue to be judged by their actual law, assumptions and proofs.

## 1. Original observation and the two initial measures

Use the unchanged original critical cubic NS experiment P at each fixed real R, with full original nonnegative Gaussian weights and ordered physical generating/target marks U=(a,b,x,y). Its initial law is the original product pair prior P_U. Its proper first-shift finite measure N1 has initial measure Gamma, mass c=3-2delta in [1,3], and density

\[
 R_{k\wedge T}=\frac{g_{H_{k\wedge T}}(S_{1,k\wedge T}\triangle xy)}
  {G_0(x,y)g_{H_{k\wedge T}}(S_{1,k\wedge T})},\qquad
 \xi=R_0,\quad d\Gamma=\xi\,dP_U.
 \tag{FD1}
\]

IH/KS supply the proper terminal density, its uniform integrability and almost-sure finite original pre-separation/ordinary stop T under both P and N1/c. Nominal sources and queries use the original NS rule. Neither source nor target is resampled.

Let nu<=T be exactly the original CR crossing/guard observation, with Lambda>1 and fixed rho in (0,1). It stops at first R>Lambda, including time-zero and reached terminal hits; otherwise it tests ordinary/pre-separation completion, then the prospective target-covariance guard, before exposing the next answer. Let C be its observed crossing flag. Fix an initial four-mark event A and write

\[
 n_A=N1(C\cap A),\qquad
 P(C\cap A)\le n_A/\Lambda\le c/\Lambda.
 \tag{FD2}
\]

On the exact original IP-H family, for fixed 1<p<2, CR gives

\[
 \|\xi\|_{L^p(P_U)}\le B_p,
 \qquad r_p=1-1/p>0.
 \tag{FD3}
\]

This is an initial-mark estimate only. There is no late-source Lp hypothesis. The finite reference measure P^Gamma defined by dP^Gamma=xi dP has the same initial mark measure Gamma as N1 and the original conditional current/record law at fixed U. It generally differs from P because its marks are weighted differently. This distinction will be essential for the terminal domination and Hölder bound.

At a shared live prefix before nu, denote the original and first-shift two-colour answer kernels by p_k(z) and q_k(z). They have the same second-colour kernel; the first probabilities are the genuine Bernoulli kernels p and q from IH/SD. Thus

\[
 v_k:=\operatorname{TV}(p_k,q_k)=|q-p|,
 \qquad 0\le v_k\le1.
 \tag{FD4}
\]

The common support and positive denominators before T are those of the original proper construction. Answered nonseparating bridges have v_k=0; target-separating queries are not answered. Deterministic stop flags create no new kernel comparison.

## 2. Fully common alive prefixes and exact terminal mass

Start with the finite initial measure Gamma restricted to A. At **every** live query use the common substochastic answer kernel

\[
 c_k(z)=\min\{p_k(z),q_k(z)\},\qquad
 \sum_zc_k(z)=1-v_k.
 \tag{FD5}
\]

This is an auxiliary comparison, not a new physical current law. Let L_k be the alive-prefix density against P, padded constantly after nu. Its exact recursion is

\[
 L_0=\mathbf1_A\xi,\qquad
 L_{k+1}=L_k\min\{1,q_k(z)/p_k(z)\}
 \quad(k<\nu).
 \tag{FD6}
\]

Only supported answers are used; common forced answers have factor one. As a product of factors at most one, L_k<=1_A xi **pathwise**, with xi evaluated at the same retained marks. Since each factor is also at most q_k/p_k, comparison with the proper first-shift density gives simultaneously

\[
 \boxed{0\le L_k\le\mathbf1_A\min\{\xi,R_{k\wedge\nu}\}.}
 \tag{FD7}
\]

The first domination alone gives uniform integrability: xi is an integrable fixed initial random variable, with E_P xi=c. The original nu is almost surely finite under P, so L_(n wedge nu) stabilizes to L_nu almost surely and in L1. Equivalently, its alive mass on records still live after n is at most N1(A intersect {nu>n}), which tends to zero. No expected stopping time is required.

Define the terminal common finite measure K_all by density L_nu against the original terminal P. Both dominations survive at the terminal observation:

\[
 \boxed{K_{\rm all}\le N1|_A,
 \qquad K_{\rm all}\le\mathbf1_A\xi P.}
 \tag{FD8}
\]

In particular the second dominating measure is P^Gamma restricted to A, **not** P. The alive prefix measures can still lose mass later and need not be the marginals of the terminal surviving measure. The pathwise density bounds do not make that incorrect identification.

For a bounded horizon, conditional expectation in FD6 loses L_k v_k at each live step. Finite telescoping, then L1 convergence and Tonelli, proves the exact finite mass identity

\[
 \boxed{\Gamma(A)-K_{\rm all}(1)
       =E_P\sum_{k<\nu}L_kv_k\le\Gamma(A)\le3.}
 \tag{FD9}
\]

This defines a finite measure D_A on first-disagreement records (k,beta_k), where beta_k is the common observed prefix including the fixed marks, graph, nominal sources and next query edge:

\[
 \mathfrak D_A(F)
 :=E_P\sum_{k<\nu}L_kv_k\,
             \mathbf1_{\{(k,\beta_k)\in F\}}.
 \tag{FD10}
\]

There are countably many such finite lattice records. Its total mass is exactly FD9. One may realize FD5 by sequential maximal coupling of the two conditional answer laws, and send the unmatched mass to a first-disagreement flag at that query. For Bernoulli first answers, if q>p the unmatched pair is (original 0, shifted 1), and if q<p it is (original 1, shifted 0); the common second answer can be sampled by their common kernel. The prefix survives only while all earlier answers agree, so each coupled run contributes at most one first-disagreement record.

This coupling interpretation is under initial finite mark measure Gamma restricted to A, or its normalization when Gamma(A)>0. It is not a statement that FD10 is an event probability under original P. No future crossing flag enters FD5 or FD6.

## 3. Crossing forces a finite disagreement mass

Terminal domination in FD8 gives K_all(C)<=E_P[1_(C intersect A) xi]. Hölder and FD2–3 therefore imply

\[
 K_{\rm all}(C)
 \le B_pP(C\cap A)^{r_p}
 \le B_pc^{r_p}\Lambda^{-r_p}.
 \tag{FD11}
\]

The nonnegative measure N1 restricted to A minus K_all has total mass D_A(1). Its restriction to C consequently has mass at most D_A(1). Hence

\[
 \boxed{\mathfrak D_A(1)
 \ge n_A-B_pc^{r_p}\Lambda^{-r_p}.}
 \tag{FD12}
\]

No normalization by n_A, Gamma(A) or c has been silently inserted. If any of those event masses vanish the same inequality still holds without division. This is a direct common-mass argument using a rare original crossing event and the proved initial xi bound. It does not use a lower KL bound, a reversed entropy-to-TV inequality, or an assumed number of queries.

## 4. Localizing the finite disagreement measure to both weak answers

Use the arbitrary-source determinant and actual pointwise TV budget SD8. On a live query define the predictable source observable

\[
 Z_k:=\max_{\eta\ {\rm feasible}}
       g_{H_k-e_k}(S_{1,k}\triangle\eta\partial e_k),
 \qquad G_{\varepsilon,k}:=\{Z_k\ge\varepsilon\}.
 \tag{FD13}
\]

Here Z is a source correlation, not the first-source likelihood R. At a nonbridge both answers are feasible and Z=max(a,b) in SD's notation. Since g_H(S)=(a+tb)/(1+t gamma)>=tZ/(1+t), SD8 gives the pointwise inequality

\[
 R_kv_k Z_k^2\le C_t\Delta\kappa_k,
 \qquad C_t=(1+t)^2/t^2.
 \tag{FD14a}
\]

Forced answers have zero v, so they can be assigned the same feasible-source definition without adding any cost. Multiply by the actual alive bound L<=1_A R, sum, and use the original ordinary-loss telescope. This proves the genuine second-moment estimate on the finite disagreement measure:

\[
 \boxed{\quad
 \int Z^2\,d\mathfrak D_A
 =E_P\sum_{k<\nu}L_kv_kZ_k^2
 \le C_t l\le C_t\delta.\quad}
 \tag{FD14b}
\]

No time factor is missing: the same ordinary relative-covariance decrements sum to at most the original complete loss. In particular, for every deterministic epsilon in (0,1], Markov's inequality gives

\[
 \boxed{\quad
 \mathfrak D_A(G_\varepsilon)
 \le b_\varepsilon:=C_t l/\varepsilon^2
 \le C_t\delta/\varepsilon^2.\quad}
 \tag{FD15}
\]

Equivalently this follows from SD10 and L<=R. The unified statement FD14b supplies the scale of the source observable under a finite measure. It pays discrepancy mass, not its potentially large original KL. No stepwise KL-to-TV conversion is made.

For an initial-mark event B, all common-prefix records on B start with mass Gamma(A intersect B), and their total loss cannot exceed it. Applying FD9 with the initial restriction gives

\[
 \mathfrak D_A(B)\le\Gamma(A\cap B).
 \tag{FD16}
\]

This is the correct way to remove high-original-covariance marks. It requires no conversion of HC's whole-history KL bound into an unweighted time sum. For the same H family let

\[
 B_R^{\rm mark}=\{G_0(x,y)\ge\delta_R^{\alpha+\theta/2}\},
 \quad 0<\theta<1,\quad0\le\alpha<1-\theta/2,
 \quad\Lambda_R=\delta_R^{-\theta}.
 \tag{FD17}
\]

HC14–18 and the already adopted magnetic-amplitude relation give, for sufficiently small deficits,

\[
 \Gamma_R(B_R^{\rm mark})
 \le C_H\delta_R^{1-\alpha-\theta/2}.
 \tag{FD18}
\]

This is the original initial Gamma-mass estimate. It has no division by the event's small mass and no remaining-graph H hypothesis.

Define the finite residual disagreement measure by its own nonnegative restriction to initial (B_R^mark)-complement and predictable G_epsilon-complement. Subtracting the two finite discarded masses from FD12, using FD15–18, proves

\[
 \boxed{\begin{split}
 \mathfrak D_A\bigl((B_R^{\rm mark})^c\cap G_\varepsilon^c\bigr)
 &\ge n_A-b_\varepsilon
       -B_pc^{r_p}\Lambda_R^{-r_p}
       -\Gamma_R(A\cap B_R^{\rm mark}).
 \end{split}}                                                     \tag{FD19}
\]

All measures here have finite total mass, at most three. The discarded sectors may overlap; the displayed lower bound simply uses the sum of their upper bounds and requires no independence.

Now assume explicitly delta_R->0 along the same original H/IP-H family, with its CR-retained n_A, and fix 0<s<1/2. Taking epsilon_R=delta_R^s yields the quantitative statement

\[
 \boxed{\begin{split}
 \mathfrak D_A\bigl((B_R^{\rm mark})^c\cap G_{\delta_R^s}^c\bigr)
 &\ge n_A-
 C_t\delta_R^{1-2s}
 -B_pc^{r_p}\delta_R^{\theta r_p}
 -C_H\delta_R^{1-\alpha-\theta/2}\\
 &=n_A-o(1).
 \end{split}}                                                     \tag{FD20}
\]

Every exponent is positive under the stated strict parameter bounds. No new collapse sequence is asserted. If the original A retains a positive amount of crossing source mass, FD20 retains that amount, up to o(1), as finite common-prefix first-disagreement mass. The n_A is the original crossing mass; it is not renamed as a new captured probability on the restricted disagreement records.

The second-moment formulation gives a sharper threshold description for **finite mass**, without an entropy-error factor J_R. For any fixed K>0 and sufficiently small delta_R so K sqrt(delta_R)<=1, FD19 gives

\[
 \mathfrak D_A\bigl((B_R^{\rm mark})^c\cap
                       \{Z<K\sqrt{\delta_R}\}\bigr)
 \ge n_A-C_t/K^2-o(1).
 \tag{FD20a}
\]

A fixed K does not retain n_A-o(1): the explicit C_t/K² loss remains. If n_A>=n0>0, choosing fixed K sufficiently large gives a positive retained mass for all sufficiently small deficits. Alternatively, for any deterministic K_R->infinity with K_R sqrt(delta_R)<=1,

\[
 \boxed{\quad
 \mathfrak D_A\bigl((B_R^{\rm mark})^c\cap
                   \{Z<K_R\sqrt{\delta_R}\}\bigr)
 \ge n_A-C_t/K_R^2-o(1)=n_A-o(1).\quad}
 \tag{FD20b}
\]

If the threshold itself is to vanish, also choose K_R sqrt(delta_R)->0; for example K_R=J_R^(1/4) has both properties when delta_R->0. Unlike SD's o(1) entropy-error criterion, no condition delta_R epsilon_R^-2 J_R->0 is needed here. The choice epsilon_R=delta_R^s in FD20 is one permissible example, with K_R=delta_R^(s-1/2).

## 5. Actual sources on the remaining common prefixes

A record with positive disagreement density has v_k>0 and hence is a nonbridge query; both first answers are feasible. On the residual support in FD20,

\[
 G_0(x,y)<\delta_R^{\alpha+\theta/2},\qquad
 g_{H_k-e_k}(S_{1,k}\triangle\eta\partial e_k)<\delta_R^s
 \quad\hbox{for both feasible }\eta.
 \tag{FD21}
\]

All common prefixes are legal prefixes of the same original CR observation, so their actual pre-density satisfies R_k<=delta_R^(-theta). The already proved HC/SD pointwise consequences therefore apply on this finite measure as well:

\[
 \begin{gathered}
 g_{H_k}(U_k)<\delta_R^\alpha,
 \qquad g_{H_k}(S_{1,k})\le(1+t)\delta_R^s,\\
 g_{H_k}(U_k)\le(1+t)G_0(x,y)\delta_R^{s-\theta}
       \le(1+t)\delta_R^{s+\alpha-\theta/2},
 \qquad U_k=S_{1,k}\triangle xy.
 \end{gathered}                                                    \tag{FD22}
\]

The last bound improves the HC shifted-source threshold asymptotically only if s>theta/2. More generally, on the retained set Z<epsilon, the same algebra gives g_H(S1)<=(1+t)epsilon and g_H(U)<=(1+t)G0 delta_R^(-theta)epsilon. In particular these statements also apply to the K sqrt(delta_R) choices, without claiming an improved HC exponent for an arbitrary growing K_R. Pre-query shifted/original sources on H and prospective original sources on H-e are not identified. FD21 holds for either branch of a disagreement, but does not specify a subsequent current geometry, retained energy, capacity or native support allocation.

## 6. A genuine original-P predictable hitting consequence

Let E_R,k be any one of the residual query tests used above, for example initial (B_R^mark)-complement together with Z_k<epsilon_R. Define the original-record first hitting time

\[
 \sigma_R=\inf\{k\ge0:k<\nu_R,\ E_{R,k}\},
 \qquad\inf\emptyset=\infty.
 \tag{FD23}
\]

The test is known in the pre-answer sigma-field F_k: the retained marks, next edge, deleted graph and both feasible source correlations are already determined. Hence sigma_R is a stopping time, and {sigma_R<nu_R} belongs to its stopped sigma-field. A stop flag at k=nu_R is excluded by the strict k<nu_R condition. Time zero is allowed when the first query already meets the test. No actual answer at sigma_R is exposed to define this hitting event.

Every first-disagreement record in E_R must pass through an alive common prefix at its first such hit. Starting from any one of those first-hit prefixes, the conditional total future disagreement mass is at most its alive mass. One way to verify this without treating the alive law as a terminal marginal is to telescope the conditional drift after sigma_R:

\[
 E_P\left[\sum_{k=\sigma_R}^{\nu_R-1}L_kv_k
                    \middle|\mathcal F_{\sigma_R}\right]
 =L_{\sigma_R}-E_P[L_{\nu_R}\mid\mathcal F_{\sigma_R}]
 \le L_{\sigma_R}
 \quad\hbox{on }\{\sigma_R<\nu_R\}.
\]

It follows first at bounded stops and then by conditional L1 convergence/nonnegative sums, using L<=1_A xi; equivalently one can sum the countable disjoint first-hit prefixes and their substochastic continuations. Thus, writing m_R= D_A(E_R),

\[
 \boxed{\begin{split}
 m_R
 &\le E_P[\mathbf1_{\{\sigma_R<\nu_R\}}L_{\sigma_R}]\\
 &\le E_P[\xi\mathbf1_A\mathbf1_{\{\sigma_R<\nu_R\}}]\\
 &\le B_p\,P(A\cap\{\sigma_R<\nu_R\})^{r_p}.
 \end{split}}                                                     \tag{FD24}
\]

This is an actual original-P hitting probability. If the preceding finite-mass bound ensures m_R>=n0/2, then

\[
 \boxed{\quad
 P(A\cap\{\sigma_R<\nu_R\})
 \ge\left(\frac{n0}{2B_p}\right)^{p/(p-1)}>0.\quad}
 \tag{FD25}
\]

For example it applies eventually when n_A>=n0 and epsilon_R=delta_R^s, or with any K_R choice in FD20b. For a fixed K in FD20a, choose it so C_t/K²<=n0/4 and take the other errors <=n0/4. Neither FD24 nor FD25 assumes a finite mean hitting time.

The event is hitting a predictable low-target/both-weak-source query region, and may already occur at sigma_R=0 in this model. It is not a claim of a late hitting time, a positive covariance-energy capture, an active native-component event or a new non-Gaussian witness. Its content is the explicit original-P probability consequence paired with the separately retained finite first-disagreement mass.

## 7. What the finite measure does and does not prove

SD obtains a logarithmic lower bound for the actual original R-weighted KL on the both-weak-source residual, without asserting small selected KL. The present result obtains instead an order-one lower bound for a finite common-prefix **first-disagreement** measure on the same kind of residual. Its total is bounded by Gamma(A), independently of the length of a record. These statements use different functionals and neither is relabelled as the other.

The raw original quantity E_P sum R_k v_k can still be much larger, or otherwise uncontrolled, on the residual. FD9 does not bound it above because L_k can be much smaller than R_k. Conversely the positive first-disagreement mass is not an original P probability, the old successful response law Q, or an active (D,H) capture estimate. The crossing event witnesses that terminal common mass is insufficient, but FD20 does not future-condition the disagreement measure on that crossing event. No particular native component, location, covariance-energy allocation, or source-support capacity is captured by this argument.

The remaining task is to connect this genuine finite source-disagreement mass to an actually payable quantity or an appropriate original capture geometry. That connection is not supplied here. O1–O5 and the separate fixed-L plane entropy challenger remain open.

## 8. Critical construction, sources and originality scope

At finite volume, all constructions are ordinary finite-prefix kernels and exact finite measures. At the actual critical model, use the previously established common support, fixed-source finite lifetime and proper density of IH/KS. Every live original/shifted source set is finite. The query rule and CR stopping decisions are unchanged and involve only the current prefix and retained marks. The full-Gaussian construction keeps the established order: fixed source truncation, outer free volume, then cutoff removal at fixed real R. No mean lifetime is inserted.

The auxiliary kernels and their tests are defined directly using those actual critical prefix probabilities and correlations. A discontinuous threshold is not passed through weak convergence. L<=1_A xi proves its own UI and exact terminal mass, while domination by N1 proves no alive mass escapes into an infinite record. The countable first-disagreement measure is then defined by a nonnegative sum. Only the initial Hölder and high-Gamma-mass steps invoke the exact same H family; FD5–10 and FD15–16 otherwise remain valid at fixed real scale with the indicated actual inputs.

Primary own proof inputs, personally read in full in the earlier stated batches, are IH (blob `20a46f1520944cf769ff1b7f05be05c2660df841`), KS (`4a6364627a0be2342d4c55373f211c8c0470926e`), CR (`1d0474096ce27079b33dad2f3cb36385c39ef168`), and HC (`51892ecb052aeeb4425f578de005673434b52054`). The specific new source-TV interface is SD8–10 of the frozen complete P35 author manuscript `p35-source-determinant-retention.md`, 19760 B /316 LF, SHA-256 `9a73c6def4c45762af5547ca90b7f61d107bad0f8a096b8f73f509970270c6ff`, Git blob `4248598c0ce3b894f7a76a7e7ed284d4680b6de5`. Its independent review/adoption status is separate; this candidate requires its own full independent review as well. No new external theorem or primary paper was used.

A bounded own-unit filename/keyword search was made for first-disagreement, first-mismatch, common-prefix, minimum-kernel and maximal-coupling results. No identical completed claim was located in the inspected original NS information chain. This is not an exhaustive semantic rereview of every own manuscript or a literature-wide novelty assertion. Previously read IP/IH conditional information and mark-equalization statements do not themselves identify this finite common-prefix first-disagreement measure or its one-good-answer/high-G removal. TP's phrase common-answer denotes the nonrare answer of a single query, a different notion. Older complete-record maximal couplings were only search hits here and are not promoted into freshly reviewed premises. The current argument is presented as a specific consequence of the explicit common-kernel construction and the new SD source-TV budget.

Root authored the candidate mechanism, the two terminal dominations, Hölder lower bound, finite-mass high-G removal, the unified source-correlation second-moment bound and the original-P hitting consequence. Native independently reconstructed the full proof, countable terminated mismatch measure, stopping-field argument and parameter/source localization as a coauthor. No independent reviewer supplied these steps. No numerical current enumeration, simulation or mathematical checker was run. Only scratch files were written; SD, prior frozen manuscripts, canonical/peer files and the remote were unchanged.
