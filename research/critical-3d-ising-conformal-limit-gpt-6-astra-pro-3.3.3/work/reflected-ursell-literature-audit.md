# Reflected Ursell candidate: primary-source audit and exact reductions

Date: 2026-10-06. Status: the general reflected upper bound below remains unproved in this audit. The reflected lower bound, a reduction eliminating the root matching edge, a single-bridge reduction, and two single-bridge four-point cases are proved here. These are finite-graph statements and do not establish non-Gaussianity or a conformal scaling limit.

This note continues the authorized independent work in this research unit. AGENTS.md was read; AGENTS2.md was not read. No peer file was modified, no finite-sample search was rerun, and no Git operation was performed. The statements proved below are independent deductions; no claim of historical novelty is intended.

## 1. Exact setting and target

Let \(L\) be a finite graph. Write its mirrored copy as \(L'=\theta L\), with no fixed vertices of \(\theta\). The graph \(H\) has identical nonnegative pair couplings \(J_{ij}\) within \(L\) and \(L'\), and only matching cross couplings \(K_i\geq0\) between \(i\) and \(i'=\theta i\). The measure has zero external field:

\[
\mu_H(\sigma)\propto\exp\left\{\sum_{ij\in E(L)}J_{ij}(\sigma_i\sigma_j+\sigma_{i'}\sigma_{j'})+\sum_{i\in L}K_i\sigma_i\sigma_{i'}\right\}.
\tag{1.1}
\]

All marked vertices \(u,P\) lie strictly in \(L\), and \(|P|\) is odd. For clarity, \(P\) is a set; the displayed spin identities also handle repeated factors when they are interpreted as a list. Let \(g(A)=\langle\sigma_A\rangle_H\), \(G(x,y)=g(xy)\), and

\[
\Delta_H(u,P)=g(uP)-g(u'P),\qquad
\delta_H(u,p)=G(u,p)-G(u',p).
\]

The candidate is

\[
0\leq\Delta_H(u,P)\leq\sum_{p\in P}\delta_H(u,p)g(P\setminus\{p\}).
\tag{1.2}
\]

Define its upper residual

\[
\mathcal R_H(u;P)=\sum_{p\in P}\delta_H(u,p)g(P\setminus\{p\})-\Delta_H(u,P).
\tag{1.3}
\]

For \(P=\{a,b,c\}\), let \(D_4(u,a,b,c)=-U_4(u,a,b,c)=G(u,a)G(b,c)+G(u,b)G(a,c)+G(u,c)G(a,b)-g(uabc)\). Then, exactly,

\[
\mathcal R_H(u;P)=D_4(u,a,b,c)-D_4(u',a,b,c).
\tag{1.4}
\]

The issue is a comparison with one marked argument moved. Positivity of either individual \(D_4\), or monotonicity of either one under increasing couplings, does not compare their difference.

## 2. What the primary sources actually supply

The reading ranges below distinguish a theorem's verified statement from a complete rederivation of its proof. An inaccessible paper is not being used to assert either the presence or the absence of a stronger theorem.

| Primary source | Actual reading | Relevant content and limit |
|---|---|---|
| [Camia–Jiang–Newman, arXiv:2207.12247v2](https://arxiv.org/html/2207.12247v2), 7 March 2023 | Section 1; Section 2 including Lemma 2 and the signed current-coefficient reduction; Section 4 including Lemmas 8–9 and the repeated-mark argument. The complete special-graph combinatorics in Section 3 was not independently rechecked. | Theorem 1 gives \((-1)^{k-1}\partial_{J_e}U_{2k}\geq0\) for zero-field finite ferromagnetic pair models, with fixed marks and with repetitions allowed. It supplies no source-reflection map. |
| [Lebowitz, *GHS and other inequalities*, CMP 35 (1974), 87–92](https://cmsr.rutgers.edu/images/people/lebowitz_joel/publications-archived/jll.pub_101.pdf) | The full six-page primary text, especially (2.3), (2.7)–(2.15), and their proofs. | Independent replicas give mixed \(q/t\) covariance inequalities by a support-set FKG argument. The partition-function lemma extends to the occupation tilt in (3.2) below. The four-cumulant identity at nonzero field does not by itself give the required coefficient in Section 5. |
| [Klein–Yang, *Some correlation inequalities for Ising antiferromagnets*, author manuscript](https://www.csun.edu/~vcmth00m/correl.pdf), J. Stat. Phys. 57 (1989), 1049–1058 | Sections 2–3, including Theorem 2.1, the product-measure definition (2.7), and the actual-reflection support decomposition (3.11)–(3.14). Page references here use the manuscript's PDF pages. | Theorem 2.1(d) concerns independent replicas with the specified ordered fields. Section 3 separately folds a correlated reflected system and uses conditional Ising positivity to prove two-point reflection inequalities and Corollary 3.1. This is not a license to treat the folded marginal as an ordinary Ising model. |
| [Newman, *Inequalities for Ising models and field theories which obey the Lee–Yang theorem*, CMP 41 (1975), 1–9](https://fig.if.usp.br/~marchett/rg/inequalities-ising-models-field-theories-which-obey-lee-yang-theorem_newman.pdf) | Sections 1–3, including Theorems 1, 3, 8, and 9. The field-limit construction in Section 4 was not revalidated for this task. | The Lee–Yang argument applies to sums with nonnegative coefficients, or all nonpositive coefficients by symmetry. The reflected difference has a signed coefficient vector. Its cumulant sign is not supplied by that theorem. |
| [Newman, *Gaussian correlation inequalities for ferromagnets*, Z. Wahrscheinlichkeitstheorie 33 (1975), 75–93](https://link.springer.com/content/pdf/10.1007/BF00538350.pdf) | Sections 1–3, including all five main finite-Ising theorems and the graph-coefficient proof, plus the statement and proof of Theorem 11 in Section 5. The general-spin extension in Section 4 was read only selectively. | Theorem 2(3.4) proves the ordinary star bound. Theorem 4(3.8) bounds a product covariance using uncentered pair moments. The ghost-spin identity (3.12) confirms the full nonnegative-field scope of the reduction in Section 5 below. |
| [Brydges–Fröhlich–Spencer, *The random walk representation of classical spin systems and correlation inequalities*, IHES/P/81/44](https://repo-archives.ihes.fr/FONDS_IHES/I_Prepublications/FROHLICH/1981-2002/P_81_44/P_81_44_web.pdf) | Section 5, its Gaussian-domination discussion and proof outline. Some displayed formulas in this scan have incomplete text extraction. | This is a primary proof of ordinary Gaussian domination for its specified spin class. No reflected signed insertion inequality was extracted from it. The precise finite-Ising Gaussian inequalities are instead checked in Newman's original paper above. |
| [Schrader, *New correlation inequalities for the Ising model and \(P(\phi)\) theories*, Phys. Rev. B 15 (1977), 2798–2803](https://journals.aps.org/prb/abstract/10.1103/PhysRevB.15.2798) | Publisher abstract, bibliographic data, and the author's publication list. The publisher PDF returned an access error. | The abstract identifies reflection combined with an extension of Ginibre's method and a two-point coordinate monotonicity application. The complete theorem/proof was not obtained; it cannot certify (1.2). |
| [Hegerfeldt, *Correlation inequalities for Ising ferromagnets with symmetries*, CMP 57 (1977), 259–266](https://link.springer.com/article/10.1007/BF01614166) | Publisher abstract and author's publication list; not the full paper. | The available description concerns symmetry inequalities and two-point applications. No assertion about a reflected four-point theorem is made here. |
| [Szász, *Correlation inequalities for non-purely-ferromagnetic systems*, J. Stat. Phys. 19 (1978), 453–459](https://link.springer.com/article/10.1007/BF01011692) | Publisher abstract; not the full proof. | The abstract mentions extensions of several correlation inequalities under symmetry assumptions. Its exact hypotheses and conclusions were not recovered and are not used. |

The publisher webpage for Newman's Gaussian-inequalities paper presents a subscription preview, but its direct primary PDF was readable and was checked as specified above. Schrader, Hegerfeldt, and Szász remain abstract-only readings. This audit does not claim to have exhausted every historical symmetry inequality. The available primary proofs establish the particular inputs used below, not the missing reflected conclusion.

## 3. Folding gives the lower bound and cross-sector negativity

Put

\[
\tau_i=\frac{\sigma_i+\sigma_{i'}}2,\qquad
\eta_i=\frac{\sigma_i-\sigma_{i'}}2.
\]

At each site, \((\tau_i,\eta_i)\) is one of \((1,0),(-1,0),(0,1),(0,-1)\). The exponent in (1.1) becomes

\[
2\sum_{ij\in E(L)}J_{ij}(\tau_i\tau_j+\eta_i\eta_j)+\sum_iK_i(\tau_i^2-\eta_i^2).
\tag{3.1}
\]

Let \(A=\{i:\eta_i\ne0\}\). Conditional on \(A\), the nonzero \(\eta\) spins on \(A\) and the nonzero \(\tau\) spins on \(L\setminus A\) are independent zero-field Ising systems with couplings \(2J\). With the ordinary, unnormalized spin partition functions \(Z_B(2J)\), the support law is exactly

\[
\nu_K(A)=\frac{e^{-2\sum_{i\in A}K_i}Z_A(2J)Z_{L\setminus A}(2J)}{\sum_{B\subset L}e^{-2\sum_{i\in B}K_i}Z_B(2J)Z_{L\setminus B}(2J)}.
\tag{3.2}
\]

No ordinary-Ising assertion is made about the unconditioned \(\eta\) marginal. Conditional independence and marginal independence are different statements here.

Each conditional even-spin product is nonnegative by GKS, and products with an odd number of \(\eta\) spins or an odd number of \(\tau\) spins have zero expectation. Expanding the original insertion therefore proves

\[
\Delta_H(u,P)=2\sum_{\substack{B\subset P\\|B|\ \mathrm{odd}}}\left\langle\eta_u\eta_B\tau_{P\setminus B}\right\rangle_H\geq0.
\tag{3.3}
\]

In particular, \(\delta_H(u,p)=2\langle\eta_u\eta_p\rangle_H\geq0\). This proves the lower half of (1.2) for the entire graph class under consideration.

Lebowitz's partition-function lemma, (2.15) of the primary paper, states the vertex-set log-supermodularity of a ferromagnetic partition function. Applied once to \(A\) and once to its complement, it gives log-supermodularity of \(Z_AZ_{L\setminus A}\). The factor \(e^{-2K(A)}\) is modular, so it preserves that property. Thus \(\nu_K\) is an FKG measure.

For even marked sets \(B,C\), the conditional functions

\[
f_B(A)=\mathbf1_{\{B\subset A\}}\langle\sigma_B\rangle_{A,2J},\qquad
h_C(A)=\mathbf1_{\{C\subset L\setminus A\}}\langle\sigma_C\rangle_{L\setminus A,2J}
\]

are respectively increasing and decreasing under inclusion, by GKS domain monotonicity. Conditional independence followed by FKG proves the valid extension

\[
\operatorname{Cov}_H(\eta_B,\tau_C)=\operatorname{Cov}_{\nu_K}(f_B,h_C)\leq0.
\tag{3.4}
\]

This argument explicitly retains the support distribution and the matching-coupling tilt. It is not an application of independent-replica inequalities to a correlated pair without checking the measure.

For \(P=\{a,b,c\}\), joint-cumulant multilinearity and the two independent sector-flip symmetries give the exact identity

\[
\mathcal R_H(u;P)=-2\left[U_4(\eta_u,\eta_a,\eta_b,\eta_c)+\sum_{p\in P}\operatorname{Cov}_H(\eta_u\eta_p,\tau_q\tau_r)\right],
\qquad\{q,r\}=P\setminus\{p\}.
\tag{3.5}
\]

The covariances in this display are nonpositive by (3.4), but the pure \(\eta\) cumulant need not be nonpositive. The still-needed quantitative statement is

\[
U_4(\eta_u,\eta_a,\eta_b,\eta_c)\leq-\sum_{p\in P}\operatorname{Cov}_H(\eta_u\eta_p,\tau_q\tau_r).
\tag{3.6}
\]

An analytic limiting check shows why neither sector should be discarded. Lock each half into one spin and write \(p=\mathbb P(\sigma_L\ne\sigma_R)\leq1/2\). Then the pure \(\eta\) cumulant is \(p-3p^2\), each of the three mixed covariances is \(-p(1-p)\), and their total inside (3.5) is \(-2p\). Thus the full residual is \(4p\geq0\), even though the pure \(\eta\) cumulant is positive for \(0<p<1/3\). This is a closed-form limiting calculation, not a new finite-sample experiment.

## 4. A rigorous reduction: delete the root matching edge

Fix all couplings except the edge \(uu'\), and let the subscript \(0\) denote its deletion. Write

\[
t=\tanh K_u,\qquad q=G_0(u,u'),\qquad
\alpha=\frac{1-t}{1+tq}.
\]

For any observable \(F\), the elementary one-edge tilt is

\[
\langle F\rangle_{K_u}=\frac{\langle F\rangle_0+t\langle F\sigma_u\sigma_{u'}\rangle_0}{1+tq}.
\tag{4.1}
\]

Multiplying either \(\sigma_u\sigma_P\) or \(\sigma_{u'}\sigma_P\) by \(\sigma_u\sigma_{u'}\) exchanges them. Hence, without an approximation,

\[
\Delta_{K_u}(u,P)=\alpha\Delta_0(u,P),\qquad
\delta_{K_u}(u,p)=\alpha\delta_0(u,p).
\tag{4.2}
\]

Substitution in the residual gives

\[
\mathcal R_{K_u}(u;P)=\alpha\left[\mathcal R_0(u;P)+\sum_{p\in P}\delta_0(u,p)\big(g_{K_u}(P\setminus\{p\})-g_0(P\setminus\{p\})\big)\right].
\tag{4.3}
\]

The pair differences are nonnegative by (3.3), and the even moments in parentheses increase with the ferromagnetic edge coupling by GKS. Therefore

\[
\boxed{\mathcal R_{K_u}(u;P)\geq\alpha\mathcal R_0(u;P).}
\tag{4.4}
\]

In particular, a proof of the candidate for \(K_u=0\), with every other matching coupling arbitrary, proves it for every finite \(K_u\geq0\). The limiting \(K_u=\infty\) has all the reflected differences equal to zero. This is a reduction of the general proof problem, not a claim that the sign for one positive value of \(K_u\) determines the sign at zero.

The cancellation in (4.2) uses the edge at the distinguished root. Adding a nonroot matching edge inserts a pair of extra, differently placed marks, so the same one-line induction over every cross edge is unavailable.

## 5. A single bridge exposes a precise ordinary-Ising subproblem

Suppose only one cross edge \(vv'\) has positive coupling, and write \(t=\tanh K_v\). Let \(g_L,G_L\) denote the ordinary zero-field model on \(L\) with couplings \(J\), without doubling. Summing over the right half shows that the entire left marginal is exactly the original model on \(L\). For odd \(P\subset L\), the same one-edge expansion gives

\[
g_H(u'P)=tG_L(u,v)g_L(vP),\qquad
G_H(u',p)=tG_L(u,v)G_L(v,p).
\tag{5.1}
\]

Define the ordinary generalized Lebowitz residual

\[
R_L(x;P)=\sum_{p\in P}G_L(x,p)g_L(P\setminus\{p\})-g_L(xP).
\]

The ordinary bound \(R_L(x;P)\geq0\) is Theorem 2(3.4) in Newman's Gaussian-inequalities paper. Its proof counts source-compatible subgraphs and uses the fact that the family of pairings containing a pair from the distinguished root covers every pairing.

Then

\[
\boxed{\mathcal R_H(u;P)=R_L(u;P)-tG_L(u,v)R_L(v;P).}
\tag{5.2}
\]

For three remaining marks, \(R_L(x;P)=D_4^L(x,P)\). Thus even this restricted reflected candidate requires the same-model transport inequality

\[
D_4^L(u,a,b,c)\geq tG_L(u,v)D_4^L(v,a,b,c).
\tag{5.3}
\]

Since the candidate allows every finite \(K_v\), continuity as \(t\uparrow1\) would give (5.3) with \(t=1\). Increasing an Ising coupling at fixed marks is not the same operation as (5.3).

### 5.1. Exact conditional-covariance formulation

Condition the ordinary model on \(\sigma_v=+1\), and denote its expectation by \(\langle\cdot\rangle_+\). On the remaining sites this is an ordinary ferromagnet with nonnegative fields \(J_{iv}\). Even moments are unchanged, while an odd moment gains one insertion of \(v\). In particular,

\[
\operatorname{Cov}_+(\sigma_u,\sigma_p)=G_L(u,p)-G_L(u,v)G_L(v,p),
\]

\[
\operatorname{Cov}_+(\sigma_u,\sigma_P)=g_L(uP)-G_L(u,v)g_L(vP).
\]

Consequently, the \(t=1\) residual in (5.2) is exactly

\[
\sum_{p\in P}\operatorname{Cov}_+(\sigma_u,\sigma_p)\langle\sigma_{P\setminus\{p\}}\rangle_+-\operatorname{Cov}_+(\sigma_u,\sigma_P).
\tag{5.4}
\]

Conversely, every finite Ising ferromagnet with prescribed nonnegative fields \(h_i\) is obtained this way by adding a zero-field ghost \(v\) with couplings \(J_{iv}=h_i\) and then conditioning \(\sigma_v=+1\). This is the elementary ghost-spin identity (3.12) in Newman's paper. Thus the uniform single-bridge limit asks for (5.4) to be nonnegative for all finite nonnegative-field Ising systems, not merely a smaller family of conditional examples.

Newman's Theorem 4(3.8), with one group consisting of the root, does establish a related positive-field bound, but it has \(G_+(u,p)=\langle\sigma_u\sigma_p\rangle_+\) in place of \(\operatorname{Cov}_+(\sigma_u,\sigma_p)\) on the right. Its two-copy graph-coefficient proof does not justify that centering. This distinction is visible in the statement of the original theorem.

For \(P=\{a,b,c\}\), put \(m_p=\langle\sigma_p\rangle_+\). Expanding the fourth cumulant gives

\[
(5.4)=-U_{4,+}(u,a,b,c)-\sum_{p\in P}m_pU_{3,+}(u,q,r).
\tag{5.5}
\]

The proposed upper bound is therefore a particular connected singleton-versus-odd-product inequality. It is not the false general assertion \(U_{4,+}\leq0\) at positive field. Its desired compensation is

\[
U_{4,+}(u,a,b,c)\leq-\sum_{p\in P}m_pU_{3,+}(u,q,r).
\tag{5.6}
\]

Here is an exact limit of the audited Lebowitz argument. In two independent replicas of this positive-field measure, write \(Q=(\sigma-\widetilde\sigma)/2\), \(T=(\sigma+\widetilde\sigma)/2\). Equation (2.3) of Lebowitz, or direct expansion, yields

\[
U_{4,+}(u,a,b,c)=8\operatorname{Cov}(Q_uQ_a,T_bT_c)-2\big[m_cU_{3,+}(u,a,b)+m_bU_{3,+}(u,a,c)\big].
\tag{5.7}
\]

Its mixed covariance is nonpositive. Averaging the three choices of \(a\in P\) consequently gives only

\[
U_{4,+}(u,a,b,c)\leq-\frac43\sum_{p\in P}m_pU_{3,+}(u,q,r).
\tag{5.8}
\]

GHS makes each \(U_{3,+}\leq0\), so the right-hand side in (5.8) is \(4/3\) times a nonnegative quantity. The desired coefficient in (5.6) is \(1\). Thus these signs and this averaging do not close the argument. This identifies a definite missing estimate rather than treating an ordinary correlation inequality as a reflected one by name.

### 5.2. Two rigorous single-bridge four-point cases

If the only bridge is at \(v=u\), (5.2) is \((1-t)D_4^L(u,P)\geq0\), by the ordinary zero-field Lebowitz inequality.

If the only bridge vertex is one of the three remaining marks, write \(P=\{v,b,c\}\). Add a field \(h\geq0\) only at \(v\) in the ordinary model on \(L\), and put \(s=\tanh h\). The one-spin tilt gives the exact third-cumulant formula

\[
U_{3,h}(u,b,c)=-sD_4^L(v,u,b,c)+2s^3G_L(v,u)G_L(v,b)G_L(v,c).
\tag{5.9}
\]

GHS gives \(U_{3,h}\leq0\). Divide by \(s>0\) and let \(s\uparrow1\), obtaining

\[
D_4^L(u,v,b,c)\geq2G_L(u,v)G_L(v,b)G_L(v,c).
\tag{5.10}
\]

Repeated-spin algebra gives \(D_4^L(v,v,b,c)=2G_L(v,b)G_L(v,c)\). Combining this with (5.2) proves

\[
\mathcal R_H(u;\{v,b,c\})\geq2(1-t)G_L(u,v)G_L(v,b)G_L(v,c)\geq0.
\tag{5.11}
\]

These cases verify the reflected four-point upper bound when the sole bridge lies at any marked vertex. They do not cover a sole bridge at an unmarked vertex, or an arbitrary collection of nonroot bridges.

## 6. Why the audited coupling-monotonicity theorem has not supplied the missing map

Camia–Jiang–Newman applies to a fixed mark list on a fixed enlarged graph while all changed coupling coordinates increase. A natural auxiliary-root attempt illustrates the problem concretely. Attach a new marked vertex \(x\) only to \(u\), or only to \(u'\), with the same positive coupling \(\kappa\). The corresponding four-cumulants are proportional to \(D_4(u,P)\) and \(D_4(u',P)\). But the two coupling vectors on \(xu,xu'\) are \((\kappa,0)\) and \((0,\kappa)\); neither dominates the other coordinatewise. Reflecting the whole graph also reflects \(P\), so it does not repair that comparison with \(P\) fixed.

Likewise, differentiating \(D_4(u,P)-D_4(u',P)\) in a matching coupling subtracts two nonnegative quantities whose relative size is unknown. A theorem that makes each summand increase is insufficient. The root-edge calculation in Section 4 succeeds because of an additional exact spin identity, not because a difference of monotone Ursell functions is automatically monotone.

Newman's Lee–Yang sign argument has a separate missing hypothesis. The coefficient vector of \(\eta_u=(\sigma_u-\sigma_{u'})/2\) has both signs. The folded support law can give a positive pure fourth cumulant, as Section 3 explicitly demonstrates. Neither the nonnegative-coefficient Lee–Yang theorem nor the Griffiths–Simon extension mentioned by Camia–Jiang–Newman identifies this marginal with its admissible single-spin class.

## 7. Most informative next proof target and present boundary

The cleanest narrowly specified next target is (5.6), equivalently the connected covariance inequality (5.4), for finite nonnegative-field Ising systems. The ghost construction makes this equivalent to the uniform single-bridge limit of the reflected problem. A primary theorem with exactly that centered two-point kernel would settle the single-bridge obstruction; Newman's audited covariance theorem with uncentered two-point functions does not. The factor \(4/3\) calculation identifies what extra quantitative content is needed beyond the audited mixed-covariance signs.

For the full matching-bridge problem, (3.6) is the remaining direct folded formulation after using the root-edge reduction. Proving it would require controlling the positive pure-sector cumulant by the sum of the three negative mixed-sector cumulants under the exact law (3.2). Establishing only their individual signs, support-set FKG, or ordinary coupling monotonicity leaves that comparison open.

The present audit proves useful finite-graph reductions and special cases. It neither proves nor refutes (1.2) in its general stated class, and it gives no new macroscopic lower bound on the normalized critical three-dimensional four-point defect. The independently established capacity lower bounds and their possible decay therefore retain their previous status.
