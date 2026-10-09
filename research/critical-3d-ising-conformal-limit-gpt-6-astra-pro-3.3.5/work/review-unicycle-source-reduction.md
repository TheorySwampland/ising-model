# Independent review: unicycle source reduction and actual posterior budgets

Ising 3.3.5. Reviewer: /root/unicycle_review29. Date: 2026-10-09 UTC. Independent nonauthor, nonblind mathematical review of the frozen development-cache-30 manuscript; the cache number does not create a new research unit.

## 1. Exact object and verdict

**PASS for UR1–UR47 and every intervening and unnumbered mathematical argument in the exact frozen author body. No mandatory amendment was found.** The positive-time theorem has the observation restriction stated by the author, the initial deletion theorem is zero-field and unnormalized, and the four-root obstruction concerns an exact binary-tree representation only. The original three-dimensional non-Gaussian conformal full scaling-limit problem remains OPEN.

Reviewed manuscript: [unicycle-source-reduction.md](unicycle-source-reduction.md).

| Frozen object | UTF-8 bytes / literal LF | SHA256 | Git blob |
|---|---:|---|---|
| Author main | 33153 / 539 | 35ac48ddedff2823f9ac56579ea2d7c6efe814e50c12ac4f713d5336872ebdd8 | ec9163cb2a2863d9f61f79bc034c14acaa52fc2a |
| Author source ledger | 14715 / 314 | 59baa2e1edd280125fcdd57ea4e74ab7f7283c17d16ff5d119cf46df35a3ea50 | 11a69152ae3ec0918d0b07c8289055f6912ca52f |
| Author freeze | 6051 / 153 | b32d6ec5700dee3703a3db1104bedb80e63bb149a553034167a60311a9f5dcc1 | 650c44677c866e71ea9bbbc4805f51354076d1b0 |

The scratch names are batch30-unicycle-source-reduction.md, batch30-unicycle-source-reduction-source.json, and batch30-unicycle-source-reduction-freeze.json. I freshly read the main completely in LF 1–180, 181–360, and 361–539, and both metadata records completely. Every returned chunk was untruncated. Exact bytes, LF counts, hashes, and the absence of CR or other non-LF ASCII controls were checked separately from the mathematical reasoning.

The authors are /root/scale_review24 and the author-side contributor /root/scale_review24/tree28_median_audit. Root directed the task and authored the directly adopted TP theorem. I am distinct from all three, supplied no construction or amendment before the author freeze, and changed no author file. The assignment and inherited context described the candidate, so this review is not blind. Historical TP/TM/PM reviews are reviews of those earlier bodies; none is counted as an independent review of UR.

## 2. Hypotheses and the precise accepted conclusion: UR1–UR8

The graph is finite, connected, and simple, with exactly one cycle of length at least three. Every physical pair coupling is finite and nonnegative, and the prior has zero external fields. Thus each transmission lies in \([0,1)\), including zero, and the cycle product \(\lambda\) is strictly below one. No lower positive bound on a transmission is imposed.

The deterministic source and rate vectors are finite and nonnegative. With the original prior,
\[
 X_w=\sum_xw_x\sigma_x,\qquad
 F_x=E_0[X_w\sigma_x],\qquad V_w=E_0X_w^2,
 \qquad q_xF_x\le w_x.
\]
The estimated source is any deterministic \(0\le a\le w\). It changes only the observable \(X_a\), not the physical prior, the rate vector, or the output law. All tensor sums contain every ordered triple, including repeated labels. Positive rates use one independent Gaussian coordinate per original physical spin.

The positive-time conclusion is
\[
 E\mathcal T_{\mathsf H,q}(h(Y(u));a)
 \le (1+6\sqrt u)^2\mathcal T_{\mathsf H,q}(0;w)
 \quad(0\le u<\infty).
\]
It requires at most three cycle-root components containing observations, except that an exactly zero cycle edge gives an identical tree law and removes this restriction. The theorem requires no spectral bound and no upper bound on finite strength. Its normalized form uses the original positive \(6V_w\). If that variance is zero, only the unnormalized statement is used.

I read the complete frozen TP main, LF 1–205 and 206–398, and its complete independent review, LF 1–220 and 221–421. TP5 is exactly the unnormalized tree statement needed here: it permits a zero majorizing source, zero source/rate coordinates, unequal rates, repeated physical labels, and every deterministic subordinate source. It does not require adaptation of the subordinate source. The tree covariance and median interfaces were checked against freshly read TM LF 1–157; the finite experiment and conversions were checked against PM LF 1–328 and 661–807. These reads verify the interfaces actually used by UR, without claiming a new complete review of all TM or PM assertions or of external ancestors.

## 3. Eliminating unobserved sources and arcs: UR9–UR17

Retaining the complete hanging trees at active cycle roots keeps every observed physical vertex. Any removed vertex has rate zero. Keeping the whole active hanging tree, rather than only its observed part, is permissible and ensures that its original conditional tree law remains directly available.

Across a zero-field tree edge with transmission \(r\), the conditional kernel is
\((1+r\sigma_{\rm parent}\sigma_{\rm child})/2\). Multiplication of these binary kernels along a hanging path gives
\[
 E[\sigma_y\mid\sigma_x]=d_{yx}\sigma_x,
 \qquad d_{yx}=\prod_{e\in[y,x]}r_e.
\]
An unobserved hanging tree has a root-independent partition sum by spin-flip symmetry. Its linear source therefore contributes precisely \(b_x(a)\sigma_x\), with \(b_x(a)=\sum_{y\in T_x}a_yd_{yx}\). This reasoning permits zero transmissions and signed source coefficients; positivity is needed later only for the source order.

For an arc between distinct retained endpoint roots, multiplying the edge kernels and summing its internal spins leaves a factor \(1+R\sigma_u\sigma_v\). The arc has at least one edge, so \(0\le R<1\) and \(\operatorname{arctanh}R\) is finite. If an internal root has subpath products \(L,R'\), its conditional mean given endpoint values \(\varepsilon,\eta\) is
\[
 \frac{L\varepsilon+R'\eta}{1+LR'\varepsilon\eta}
 =\alpha\varepsilon+\beta\eta,
\]
where
\[
 \alpha=\frac{L(1-(R')^2)}{1-L^2(R')^2},\qquad
 \beta=\frac{R'(1-L^2)}{1-L^2(R')^2}.
\]
I checked both endpoint-sign cases. The denominator is strictly positive, both coefficients are nonnegative, and
\[
 \alpha+\beta=\frac{L+R'}{1+LR'}\le1,
\]
since \((1-L)(1-R')\ge0\). This does not divide by a correlation. Conditional on its endpoints, an arc's internal law is unaffected by other retained spins; all attached eliminated trees have already supplied root-independent factors.

Thus an eliminated vertex in the hanging tree of an internal root contributes exactly its original coefficient times \(d_{yx}(\alpha e_u+\beta e_v)\). Retained source coefficients contribute the identity columns. The resulting map \(P\) is deterministic and linear, depends only on the physical model and the retained set, is nonnegative, and is the identity on retained-coordinate sources. Its independence of both observation strength and realized output is essential and is established by this zero-field conditional calculation.

For one active root, the whole removed part attaches at that one root and has root-independent partition sum. The retained law is exactly the original zero-field hanging-tree law. The two-path expansion gives
\[
 G(x,u)=\frac{L_x+R_x}{1+L_xR_x}\in[0,1],
\]
and spin-flip symmetry gives the binary regression \(E[\sigma_x\mid\sigma_u]=G(x,u)\sigma_u\). Further conditioning on the rest of the retained hanging tree does not alter this identity because that tree and the removed component are conditionally independent given the root. This verifies the one-root version of \(P\) without introducing a self-edge.

For two active roots, the two arc factors multiply to
\[
 (1+R_1\varepsilon\eta)(1+R_2\varepsilon\eta)
 =(1+R_1R_2)\left(1+\frac{R_1+R_2}{1+R_1R_2}\varepsilon\eta\right).
\]
The new transmission is strictly below one because
\(1+R_1R_2-R_1-R_2=(1-R_1)(1-R_2)>0\). The resulting finite ferromagnetic edge together with the retained hanging trees is a tree. The source map is the same conditional-source map already proved, including sources in both eliminated arcs.

## 4. Three active roots and finite star couplings: UR18–UR22

After arc elimination the three roots have a finite ferromagnetic triangle law with transmissions \(p,s,t\in[0,1)\). If any one is zero, deleting its zero edge leaves the identical path law, even if a second edge is also zero. Hence the square-root construction is used only when all three are positive.

The cycle expansion gives the three correlations in UR18. Recomputing the numerator in the first required strict inequality gives
\[
 (s+pt)(1+pst)-(p+st)(t+ps)
 =s(1-p^2)(1-t^2)>0.
\]
The cyclic versions are also strict. Consequently
\[
 0<\eta_1^2=\frac{g_{12}g_{31}}{g_{23}}<1
\]
and likewise for \(\eta_2,\eta_3\). All three latent-star transmissions are strictly between zero and one, so their couplings are finite. No limiting perfect-coupling step occurs in this representation.

Summing a fair binary center gives
\[
 \frac1{16}\sum_{\zeta=\pm1}
 \prod_{i=1}^3(1+\eta_i\zeta\sigma_i)
 =\frac18\left(1+g_{12}\sigma_1\sigma_2
                 +g_{23}\sigma_2\sigma_3
                 +g_{31}\sigma_3\sigma_1\right).
\]
The products \(\eta_i\eta_j=g_{ij}\) hold by construction. On three binary variables global spin-flip symmetry removes exactly all odd Fourier coefficients, so the constant and the three pair coefficients specify the entire law. Equality is therefore equality of distributions, not merely equality of covariance matrices. Reattaching the same conditional hanging-tree laws gives equality of the full retained physical law.

The added center has source coefficient and rate exactly zero. TP permits both. No claim that its posterior mean is zero is used; observations of its descendants can produce a nonzero posterior mean. The center receives a zero row in \(P\), so it introduces neither an observed coordinate nor an extra source contribution.

## 5. Exact law, one-source cumulants, adaptation, and variance: UR23–UR28

The constructed tree has the same law on every retained physical spin, and
\[
 E_{\mathsf H,0}[X_a\mid\sigma_R]=X_{Pa}.
\]
This conditional expectation follows from the preceding arc and hanging-tree calculations. A tilt supported on retained coordinates changes only their marginal likelihood. The conditional law of eliminated spins given retained spins therefore stays unchanged under every finite real field supported there.

For any product \(B\) of retained spins, including repetitions, the tilted moments satisfy
\[
 E_{\mathsf H,h}[X_aB]
 =E_{\widehat{\mathsf T},h}[X_{Pa}B].
\]
All moments without the source also agree. Every term in the fourth-cumulant partition formula contains at most one occurrence of the source slot, so this proves UR24. It remains true when a physical spin in the source also occurs among the observed indices. No equality of moments containing two separate source slots is needed or asserted.

Coupling identical retained physical spins with identical independent Gaussian noises gives the same actual output law. Hence the field in the cumulant identity is sampled with precisely that common output law. This is the necessary step from fixed retained-field equality to the expectation of the complete posterior tensor.

For each retained physical \(i\), the same one-source identity at zero field gives
\(\widehat F_i(Pw)=F_i(w)\). Positivity and the identity columns of \(P\) give
\[
 0\le Pa\le Pw=:W,\qquad W_i\ge w_i\quad(i\in R).
\]
The original adaptation therefore implies
\[
 q_i\widehat F_i(W)=q_iF_i\le w_i\le W_i.
\]
At the auxiliary center, the adaptation inequality is \(0\le0\), even when its covariance with the source is positive. At all other zero-rate vertices it is automatic. Thus the exact transformed source and rates satisfy TP2; adaptation of \(Pa\) is unnecessary.

Only positive-rate retained indices contribute to either tensor. Every ordered triple, repeated or distinct, therefore gives the two exact identities in UR27. Applying TP5 with \(W\) and \(Pa\) proves UR6 before any division by a variance.

The transformed source need not retain the original variance. The correct identity is
\[
 \widehat V_W=E\bigl(E[X_w\mid\sigma_R]\bigr)^2\le V_w.
\]
The proof does not replace the denominator by this smaller number. It divides the already proved unnormalized inequality by the original \(6V_w\). If \(W=0\), the transformed and original actual tensors are zero directly. If \(\widehat V_W=0\), nonnegative tree correlations and the diagonal terms imply \(W=0\). Similarly \(V_w\ge\sum_xw_x^2\), so \(V_w=0\) forces \(w=0\) and leaves only the unnormalized zero statement. These arguments cover a positive original variance whose entire conditional source vanishes after elimination.

An empty observation set gives zero weighted tensors. An exactly zero cycle edge can be deleted without changing any spin law or experiment; the full original tree then satisfies the unchanged adaptation condition for every observation set. Zero bridge transmissions and zero source coefficients were already included without division throughout the reduction.

## 6. Original PM experiment and both response bounds: UR29–UR35

The observed covariance matrix \(A\) uses only retained physical pairs, and the cross covariance \(f\) contains one source occurrence. They are therefore identical before and after reduction. The same is true of \(\rho=\|A\|\) and the original resolvent coefficient \(b_T=(I+TA)^{-1}f\). Adding zero-rate coordinates contributes only zero rows and columns.

On either model, nonnegative zero-field correlations and adaptation give explicitly
\[
 (Af)_i=\sqrt{q_i}\sum_{j\in O}G(i,j)q_jF_j
 \le\sqrt{q_i}\sum_{j\in O}G(i,j)w_j
 \le\sqrt{q_i}F_i=f_i.
\]
With the additional response assumptions \(\rho\le1\) and \(0<T<1\), the grouped Neumann series converges and is nonnegative. The resolvent equation then yields \(0\le b_T\le f\). Hence the deterministic original effective coefficients satisfy
\[
 (1-T+u)w_i\le w_i-(T-u)\sqrt{q_i}(b_T)_i\le w_i,
 \qquad0\le u\le T,
\]
at observed sites, with the original coefficients elsewhere. In particular these sources meet the subordinate-source hypothesis of UR6 under the same original rates.

Since the correction is supported in \(O\subset R\), and \(P\) is the identity on such source vectors,
\[
 Pa(T,u)=W-(T-u)\sum_{i\in O}(b_T)_i\sqrt{q_i}e_i.
\]
This is the actual reduced tree's PM source with the original coefficient \(b_T\), not a new optimization or a changed rate prescription.

Using the common observed spins and Brownian motion gives identical complete paths \(H_u=us+B_u\). At a fixed terminal time, the Brownian bridge after subtracting \((v/T)H_T\) is independent of the spin and endpoint, so the endpoint is sufficient. Conditional source projection and equality of retained law give the same posterior-mean process and the same linear projection. Thus
\[
 N_{\mathsf H}(T)
 =E|E[X_w\mid\mathcal F_T]-b_T\cdot H_T|^2
 =N_{\widehat{\mathsf T},W}(T).
\]
The same argument applies to each deterministic effective source at its time. The martingale \(R_{T,u}\), its covariance error, and their PM7–PM9 meaning consequently refer to the same experiment. No variance identity for the unconditioned original and folded source is used here.

UR33 follows from UR6. Integrating \(1+12\sqrt u+36u\) against \(3u^2/T^3\) gives exactly
\[
 1+\frac{72}{7}\sqrt T+27T.
\]
This verifies UR34 including the coefficient \(72/7\). The finite sources and finite-spin conditional moments are bounded on each finite interval, so the deterministic time dependence creates no measurability or integration issue.

TP29 and TP30 apply on the reduced tree with its unchanged \(A,f,\rho\). If \(\widehat V_W>0\), multiply their normalized bounds by \(t^3\widehat V_W\) before transferring. Their factor \(\widehat V_WJ_{3,\widehat{\mathsf T}}\) is exactly \(\mathcal T_{\mathsf H,q}(0;w)/6\). Dividing only after this step by \(t^3V_w\) gives both constants in UR35. If \(\widehat V_W=0\), then \(W=0\), \(f=b_T=0\), and the original posterior mean is zero; both responses are zero directly.

No general mixed-field covariance comparison on the unicycle is needed for this transfer. The required actual-output curvature and parity conversion are applied only on the exactly reduced tree, where TP supplies their valid hypotheses. The response conclusions retain \(V_w>0\), \(\rho\le1\), and strength strictly below one. Reducing observation rates to zero preserves adaptation and cannot increase the active-root count.

## 7. Every hanging-tree occurrence pattern: UR36–UR38

I independently checked the bridge argument for each possible allocation of the four occurrences, with multiplicity retained. If a bridge with transmission \(r\) joins components \(A,B\), their zero-field marginals each have zero endpoint mean. Reconnecting gives the normalized density
\[
 d\mu_r=d\mu_A\,d\mu_B(1+r\sigma_a\sigma_b).
\]
For a moment with even counts in each component the extra term vanishes by spin-flip parity; for odd counts in each component the uncoupled term vanishes and the remaining term is exactly linear in \(r\).

For a 0/4 allocation, the fourth moment and all paired moments have no dependence on this bridge. A 1/3 allocation gives one factor \(r\) in the fourth moment and one in each paired product, since each pairing has exactly one cross-component pair. The 4/0 and 3/1 cases are the same with the components interchanged.

For a 2/2 allocation, write the labels as \(x_1,x_2\in A\) and \(y_1,y_2\in B\). The fourth moment is exactly
\(E_A[\sigma_{x_1}\sigma_{x_2}]E_B[\sigma_{y_1}\sigma_{y_2}]\), which cancels the within-component pairing. Each of the other pairings is a product of two cross-component correlations and therefore carries \(r^2\). These cancellations still hold when the two occurrences in a component coincide. Thus the factor is precisely \(r^{\min(n,4-n)}\) for every allocation.

The remaining coefficient is correctly identified by setting the algebraic parameter \(r\) equal to one. The factor \(1+\sigma_a\sigma_b\) is twice the indicator of equality, and the equality event has probability one half under the two independent zero-field marginals. Identifying the endpoints therefore gives exactly the contracted graph's zero-field law. This is evaluation of a finite algebraic coefficient; it does not introduce an infinite physical coupling into the theorem.

Successive bridge contractions do not alter the multiset of original occurrences on either side of any other uncontracted bridge. The product of all bridge factors is consequently the stated \(H(\mathbf v)\), with no dependence on contraction order. Exponent-zero factors are omitted, so zero transmissions present no \(0^0\) or division issue. After contraction all occurrences are at their cycle roots. This proves UR37, including quartets wholly inside one hanging branch and all repeated physical vertices. The same bridge argument works on the cut graph before its remaining cycle path is treated.

## 8. Cycle parity formulas and all repeated roots: UR39–UR40

For a cycle, an edge subset with a prescribed even spin boundary has exactly two possibilities, differing by the complete cycle. The partition denominator is \(1+\lambda\). Ordering the projected occurrences cyclically and using arc products \(A,B,C,D\) gives the six two-point formulas and the fourth moment in UR39. Empty arcs encode repeated labels because occurrences are reduced modulo two in the boundary condition.

The two fourth-moment edge products are \(AC\) and \(BD\). In the sum of paired numerators, the first and third pairings each contribute a term \(AC\) or \(BD\), together with their cycle-product multiples; the second pairing contributes
\(ACB^2+A^2BD+BC^2D+ACD^2\). Subtracting \((AC+BD)(1+ABCD)\) and collecting leaves exactly
\[
 2\{BD(A^2+C^2)+AC(B^2+D^2)\}.
\]
This checks both the sign and the factor two in UR40. The numerator is nonnegative for all permitted arc products.

The stated specializations also follow directly from the zero-field cumulant formula, independently of the arc notation:
\[
 \begin{aligned}
 -\kappa_4(a,a,a,a)&=2,\\
 -\kappa_4(a,a,a,b)&=2G_{ab},\\
 -\kappa_4(a,a,b,b)&=2G_{ab}^2,\\
 -\kappa_4(a,a,b,c)&=2G_{ab}G_{ac}.
 \end{aligned}
\]
For example the last equality cancels the fourth moment \(G_{bc}\) against the pairing containing \(G_{aa}=1\). These cover every root multiplicity partition together with the distinct-root formula. When all projected positions coincide, \(A=B=C=1,D=\lambda\) gives the required value two. Combining with the bridge factor does not assume disjoint hanging legs.

## 9. Deleting any cycle edge: UR7 and UR41–UR43

Fix the deleted edge first and order projected occurrences along the resulting cycle path. The closing arc \(D\) contains that edge; all other arcs are subpaths of the retained path. The path fourth moment and the \(12|34\) paired product both equal \(AC\), while the remaining two paired products are \(ACB^2\). Repeated endpoints and empty subpaths have the same identities. Therefore the cut graph has
\[
 K_{\mathsf T}(\mathbf v)=2H(\mathbf v)ACB^2.
\]
The original graph has the value in UR41. For the numerator \(\mathcal N\), rewrite
\[
 \mathcal N=BD(A-C)^2+AC(B+D)^2.
\]
Subtracting the cut value with the common denominator then gives
\[
 \begin{aligned}
 \mathcal N-ACB^2(1+ABCD)^2
 &=BD(A-C)^2\\
 &\quad+ACD(1-ACB^2)\{2B+D(1+ACB^2)\}.
 \end{aligned}
\]
I re-expanded the second line: its terms are
\(2ACBD-2A^2B^3C^2D+ACD^2-A^3B^4C^3D^2\), exactly the remaining difference. Every displayed factor in the factored form is nonnegative because all arc products lie in \([0,1]\). Multiplication by \(2H/(1+\lambda)^2\) proves the stated comparison, including every zero factor and repeated-label case.

If the deleted edge has zero transmission, \(D=0\), so equality holds. If the quartet has all occurrences at one projected root, the convention for the full closing arc is still compatible with the cut path. Thus the proof covers every deletion edge rather than selecting an edge convenient for a distinct quartet.

Summing the nonnegative quartet comparison against \(w_x\ge0\) proves the ordered source-entry comparison. Squaring preserves it, and summing with \(q_iq_jq_k\ge0\) proves the complete unnormalized initial-tensor inequality. This needs neither source adaptation nor any restriction on active roots. Dividing by the two generally different source variances would not be justified by this argument, and no such division is made.

The use of zero field is essential in both bridge parity cancellation and cycle expansion. Deleting a nonzero edge changes the spin prior and the actual Gaussian output law. Therefore this comparison is not a mixed-field entrywise ordering or a positive-time posterior-budget comparison and does not prove the unrestricted four-root case.

## 10. The four-root representation obstruction: UR44–UR47

For the equal-transmission four-cycle, the two-path formulas give
\[
 g_{\rm adj}=\frac{r+r^3}{1+r^4},\qquad
 g_{\rm opp}=\frac{2r^2}{1+r^4},\qquad
 g_{\rm adj}-g_{\rm opp}=\frac{r(1-r)^2}{1+r^4}>0
\]
for \(0<r<1\). Hence the observed four-tuple has two equal larger pair products and a unique smaller one, as in UR45.

The necessary condition for a binary Markov tree remains valid for biased hidden binary variables. If a nondegenerate binary variable \(V\) separates \(U,W\), both conditional means given \(V\) are affine. Conditional independence then gives
\[
 \operatorname{Cov}(U,W)
 =\frac{\operatorname{Cov}(U,V)\operatorname{Cov}(V,W)}
        {\operatorname{Var}(V)}.
\]
After normalizing variances, edge correlations multiply along the path. Absolute values remove any possible sign of a hidden edge correlation. The retained four-cycle means are zero, so its pair covariances are already its correlations.

Pruning to the four observed terminals gives either two branch vertices joined by a central path, or its degenerate star/internal-terminal version. The corresponding absolute pair products are one common arm product and two copies of that product times \(c^2\), with \(0\le c\le1\). Empty paths have product one and include an observed vertex internal to the connecting tree. Hence the two smallest pair products must coincide.

A zero-variance hidden vertex on this connecting subtree would separate two nonempty observed groups. Conditional independence given its constant value would make those groups independent, contradicting strictly positive pair correlations. A zero edge correlation on a connecting path would likewise force a zero observed correlation. Perfectly correlated hidden edges simply have absolute correlation one and do not invalidate the necessary condition. Hidden degeneracies off the connecting subtree can be pruned. Thus biased or degenerate hidden variables do not evade UR46 for the example.

The four-cycle violates the necessary condition, so its observed spin law admits no binary Markov-tree representation of the stated type. The source-adapted example is also valid: with \(w_i=1\), every \(F_i\) is the same positive row sum \(F\), and \(q_i=1/(4F)>0\) gives \(q_iF_i=1/4\). Nonnegative entries and symmetry bound the covariance quadratic form by \(F|z|^2\); the constant vector attains eigenvalue \(F\), and the covariance matrix is positive semidefinite. Thus \(\|qG\|=1/4\), exactly as claimed.

At any positive strength, equality of output laws with the same positive physical rates forces zero spin means through the first moments and the same off-diagonal spin correlations through the output covariance. It would therefore violate the same necessary tree condition. This is only an obstruction to exact representation or observation-law substitution. It is not a counterexample to a cyclic posterior bound, does not evaluate a positive-time tensor, and leaves other methods available.

## 11. Reading, source attribution, and publication boundaries

The exact fresh reads in this review are as follows. Ranges are literal LF and are not inferred from metadata or previous reviews.

| Source | Fresh complete returned ranges | Role in this review |
|---|---|---|
| UR author main | 1–180; 181–360; 361–539 | Entire new proof and scope. |
| UR source ledger | 1–314 | Complete author source/role/version record. |
| UR freeze | 1–153 | Complete frozen identities and claim boundary. |
| TP main | 1–205; 206–398 | Full direct tree theorem and response interfaces. |
| TP independent review | 1–220; 221–421 | Exact prior complete TP review and its limits. |
| TP author freeze | 1–64 | Identity and package mapping only; its historical pre-review wording is not current UR review evidence. |
| TM main | 1–157 | Tree regression, median, and source-leg interfaces. No fresh complete TM read claimed. |
| PM/PP main | 1–164; 165–328; 661–807 | Finite actual experiment, PM calibration and conversion, finite parity interface. No fresh complete PM read claimed. |
| Root AGENTS.md | 1–31 | Execution instructions only; AGENTS2.md was not read. |

The exact TP main is 19896 bytes / 398 LF, SHA256 571617eafbd08c80750dae1428377a02019879ca523df2a1b1682f8cea313d8e, Git blob d57c59a75bd25a7cafaad877de2eec5f21ea85ad. Its independent review is 26779 bytes / 421 LF, SHA256 120c4ce98e05faf8ee4efbb93a60a9d70111c45b986b2f55b634bf3bc2b1c840, Git blob df578d40080ddc9495092ff856dd7ce1b53bf8fc. The TP freeze is 2879 bytes / 64 LF, SHA256 e59a75a0562b8470fb6c3d23616688df686f9e3db83381de1164dc9fab27f48d, Git blob 3997bda4de5c101a757acbc23766fac1817ce678.

The exact TM main is 22854 bytes / 428 LF, SHA256 143c988286a642c8d454f24c75d673be57c6402640a6401040b3e29487aa7ef1, Git blob 292dd4012954e84d5bb04785d2f54eb96654ec62. The exact PM/PP main is 44596 bytes / 857 LF, SHA256 bd585083bc056f8cf1f26aab30feb04fe9c83711c05c093bf406fe323693e84e, Git blob ac18ce1658750fbb4e1071f61c1de743b9381451. The detailed ledger accompanying this review binds all read objects and the review without a self-hash cycle.

I did not freshly read a primary paper, a peer-unit body, the original-problem body, the complete TM/PM bodies, their separate old reviews, or the TP review's companion source JSON. No such fresh reading or new certification is implied. The source claims about authors' and prior reviewers' historical reads remain attributed records; they are not promoted to this review's own fresh reads. External results named inside PM remain its stated ancestry. For the present UR theorem, the needed response result is the fixed tree theorem and the experiment is transferred exactly; no new arbitrary-field cycle covariance theorem is adopted.

The separate root report's developing CV/TP small-strength corollaries are not a premise. The four-cycle discussion proves no new negative statement about actual tensor budgets. This review authenticates the named local frozen bytes and mathematical interfaces, not a fresh GitHub main or remote commit/tree state. Natural publication numbering and remote concurrency are the parent task's responsibility.

## 12. Disposition and execution record

The accepted positive-time scope includes every triangle with arbitrary hanging trees and every observation set, and an arbitrary-length unicycle when at most three hanging-root components contain observations. All original source coefficients are allowed, including coefficients on removed unobserved vertices. Constants have no dependence on the cycle length or closing transmission. The initial deletion comparison is valid on every finite unicycle in the stated zero-field class, regardless of observation pattern.

The complete positive-time budget for a nonzero unicycle with at least four active roots remains unsettled. Multiple cycles, the original cubic-lattice rate/source prescription with complete observation, infinite-volume or observation-exhaustion passages, a fixed positive non-Gaussian amplitude, and the unique full-real-mesh conformal scaling limit are outside the proved conclusion.

Mathematical amendments required: none. Mathematical failure or counterexample found against the stated claims: none. Author files changed by this reviewer: none. No unreviewed strengthened theorem is being supplied as an amendment.

All mathematics in this review was checked analytically. Mathematical programs, enumeration, simulation, numerical experiments, symbolic proof checkers, and legacy-checker replays: zero. Python was invoked only through uv run for exact bytes, LF/control checks, hashes, JSON records, and source-binding metadata. Only the authorized scratch review and its source ledger are written; all repository files, remote state, other units, author manuscripts, and previous reviews remain untouched by this review task.

The final delivery records a complete readback of this review and its source ledger and reports their exact byte identities. It does not identify a source audit or an author readback as an extra mathematical vote.

**Final verdict: PASS at the frozen identity in Section 1, for UR1–UR47 and all accompanying arguments with their stated assumptions and scope. The original three-dimensional scaling-limit target remains OPEN.**
