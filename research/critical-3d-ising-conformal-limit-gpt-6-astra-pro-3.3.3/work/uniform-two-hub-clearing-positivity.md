# Positive clearing coefficients on uniform two-hub graphs

Adopted in Ising 3.3.3, batch 52, after the [complete independent review](review-uniform-two-hub-clearing-positivity.md). The finite uniform K2m theorem retains zero hub source/query weights and all eleven leaf-source coefficient types. The mathematical body is unchanged. [Exact programs and reproduction](../checks/two-hub-clearing/README.md), [sources and roles](../input/two-hub-clearing-source-audit.md).

Unit **Ising 3.3.3**. Author: current_six_degree_continuation. Date: 2026-10-08 UTC. Author version 1, prepared for a separate complete non-author review.

**Result and scope.** For the finite free zero-field Ising graph \(K_{2,m}\), with one common finite ferromagnetic coupling on every edge and arbitrary nonnegative source coefficients on its \(m\) leaves, the actual double-vacuum clearing functional satisfies
\[
 \boxed{\quad B_f(K_{2,m})\ge \sum_{i=1}^m f_i^6.\quad}               \tag{KH1}
\]
The two hub coefficients are zero, including their deletion-query rates. Every coefficient of the homogeneous degree-six leaf-source polynomial \(B_f\) is nonnegative. This includes the five- and six-distinct-source coefficients and all repeated physical labels. The proof below gives the complete eleven coefficient types and an exact integer certificate for their signs.

This is a finite cyclic graph-family result. It proves no sign, negative-part budget or susceptibility-scale estimate for general finite graphs or the original critical cubic lattice. It does not prove a Binder amplitude, a native first-current odd-mass lower bound or a non-Gaussian conformal limit. The uniform coupling and zero hub weights are actual assumptions, not provisional simplifications to be removed by analogy.

## 1. Credited inputs, purpose and exact law

The complete-component factorization and fresh induced-domain deletion kernel are the original finite-current objects in Ising 3.3.2's DS manuscript [S1]. Its entire canonical author text and complete review [S2] were read. The peer support-at-most-four theorem [S3], including its complete review [S4], supplies the starting research boundary: it concerns the same \(B_f\) on arbitrary finite ferromagnetic graphs, but it does not give coefficientwise positivity. Its absorbing argument cannot be extended merely by retaining four random physical marks from a larger deterministic source.

The contribution here is the explicit original-current \(K_{2,m}\) calculation, the full leaf-source coefficient reduction and the eleven positive integer certificates. Neither DS nor the peer support-four result is relabeled as a new theorem of this unit. No unpublished spectral supplement is used. The finite spin/connected-activity evaluator used for independent checks follows an earlier 3.3.3 scratch evaluator [S5]; its general recursion is reproduced in the new self-contained checker with exact arithmetic only.

Let \(H\) be a finite free zero-field graph with pair couplings \(J_e\ge0\). The two currents are independent original sourceless integer currents, with weights
\[
 w_A(n)=\prod_{e\in E(A)}\frac{J_e^{n_e}}{n_e!},
 \qquad Z_0(A)=\sum_{\partial n=\varnothing}w_A(n),
 \qquad \Xi(A)=Z_0(A)^2 .
\]
No parity-only graph or current-count cutoff is substituted for this law. If \(C_z\) is the complete component of the physical root \(z\) in their positive union, an isolated root belongs to its singleton component. Set
\[
 V_A(f)=\left\langle\left(\sum_{i\in A}f_i\sigma_i\right)^2\right\rangle_A,
 \qquad
 \Psi_A(f)=\sum_{z\in A}f_z E_A^{00}
       (V_A(f)-V_{A\setminus C_z}(f))^2 ,
\]
\[
 (L_f h)(A)=\sum_{z\in A}f_z
       \{E_A^{00}h(A\setminus C_z)-h(A)\},
 \qquad B_f(H)=-(L_f\Psi)(H).                                     \tag{KH2}
\]
Every source is restricted to the actual induced remainder. In the inner \(\Psi_{A\setminus C_z}\), a new original double-vacuum pair is sampled on that induced remainder. This is exactly the kernel convention of DS1--DS3, with complete-current conditional factorization; it is not an assumption about repeatedly using an unexplained one-time partition.

Write \(H_m=K_{2,m}\), with hubs \(u,v\) and leaves \(1,\ldots,m\). Its edges are \(ui,vi\), all with the same coupling \(J\in(0,\infty)\). Put \(f_u=f_v=0\). The case \(J=0\) follows either directly from independence or by continuity and gives equality in KH1. The cases \(m=0,1\) cause no difficulty.

## 2. Exact connected activities

An induced descendant has \(h\in\{0,1,2\}\) surviving hubs and \(n\) surviving leaves. Introduce
\[
 t=\tanh J,\qquad q=t^2,\qquad
 c=\frac{1+q}{1-q}=\cosh(2J)>1 .
\]
A direct spin sum, with the current partition normalization above, gives
\[
 \Xi_{0,n}=1,\qquad
 \Xi_{1,n}=(1-q)^{-n},\qquad
 \Xi_{2,n}=\frac{(1+c^n)^2}{4}.                                  \tag{KH3}
\]
For a prescribed connected vertex set containing \(h\) hubs and \(s\) leaves, let \(a_{h,s}\) be its complete two-current connected activity. The exact values are
\[
 a_{0,s}=\mathbf1_{\{s=1\}},\qquad
 a_{1,s}=\left(\frac{q}{1-q}\right)^s,\qquad
 a_{2,0}=0,
\]
\[
 a_{2,s}=\frac{(c^2-1)^s-2(c-1)^s}{4},\qquad s\ge1.               \tag{KH4}
\]
The convention \(a_{1,0}=1\) includes an isolated hub.

Here is a derivation that integrates every integer-current multiplicity. On a one-hub tree, a connected component uses every one of its edges; the activity on each is
\(\cosh^2J-1=q/(1-q)\). For two hubs, all partitions in which the hubs belong to different components have total weight
\[
 \left(1+2\frac{q}{1-q}\right)^n=c^n.
\]
If the two hubs belong to one component, all vertices outside that component are isolated leaves. Complete-component factorization therefore gives
\[
 \sum_{s=1}^n\binom ns a_{2,s}
   =\Xi_{2,n}-c^n=\frac{(c^n-1)^2}{4}.
\]
Binomial inversion yields KH4, including the distinct \(s=0\) convention. Thus KH4 is a weight identity for the original two currents, not a guessed bond model. For any prescribed complete component \(C\) in a current domain \(A\),
\[
 P_A^{00}(C\text{ is a component})
     =\frac{a(C)\,\Xi(A\setminus C)}{\Xi(A)} .
\]
It counts the component as a set, rather than dividing its weight by its number of possible roots.

Put \(x=c^m\), and abbreviate
\[
 r=1-c^{-2},\quad z=1-c^{-1},\quad
 p=\frac{c-1}{2c},\quad
 g=\frac{r x}{1+x},\quad g_-=\frac{r x}{c+x},
\]
\[
 p_0=\frac{(c+x)^2}{c^2(1+x)^2},\qquad
 A_0=\frac{8x}{(1+x)^2},\qquad
 w_1=\frac{x^2}{(1+x)^2},\qquad
 w_2=-\frac{2x}{(1+x)^2}.                                       \tag{KH5}
\]
The leaf-to-leaf spin correlations are \(0\), \(q\) and \(g\) when respectively zero, one and two hubs remain. Indeed, conditional on the two hub spins, a leaf has mean zero for opposite hubs and mean \(\pm\tanh(2J)\) for equal hubs; the equal-hub probability is \(x/(1+x)\). Removing one isolated leaf replaces \(x\) by \(x/c\), giving \(g_-\).

In particular, for leaf coefficients \(f_i\), with \(S_1=\sum_i f_i\) and \(S_2=\sum_i f_i^2\),
\[
 V_{H_m}(f)=(1-g)S_2+gS_1^2.                                  \tag{KH6}
\]

## 3. A polynomial formula for the actual \(\Psi\)

For a subset \(T\) of leaves, set
\[
 W_T=\sum_{i\in T}f_i,\qquad R_T=\sum_{i\in T}f_i^2,\qquad
 U=\sum_{i<j}f_if_j .
\]
Write \(E_a\) for an auxiliary sum over independent Bernoulli-\(a\) membership of the leaves in \(T\). It is only an algebraic way to sum KH4; it is not a replacement for the physical current law.

There are three possible root-component types. An isolated leaf \(i\) has probability \(p_0\) and variance loss
\[
 L_{0,i}=f_i^2+2g f_i\sum_{j\ne i}f_j
           +2(g-g_-)\sum_{\substack{j<k\\j,k\ne i}}f_jf_k .
\]
A component containing exactly one hub has leaf set \(T\) and leaves a one-hub star; its variance loss is
\[
 L_{1,T}=R_T+2gU-2q\sum_{\substack{i<j\\i,j\notin T}}f_if_j .
\]
A component containing both hubs leaves independent spins, and its variance loss is
\[
 L_{2,T}=R_T+2gU.                                                \tag{KH7}
\]
Summing the component source mass times the squared loss gives the exact polynomial
\[
 \boxed{\displaystyle
 \Psi_m(f)=
 p_0\sum_i f_iL_{0,i}^2+
 A_0E_p[W_TL_{1,T}^2]+
 w_1E_r[W_TL_{2,T}^2]+
 w_2E_z[W_TL_{2,T}^2].}                                        \tag{KH8}
\]
For the one-hub term, summing the inactive vertices in KH4 gives total coefficient
\(2c^m/\Xi_{2,m}=A_0\), with leaf-membership probability
\((c-1)/(2c)=p\). The two terms of \(a_{2,s}\) similarly give \(w_1,E_r\) and \(w_2,E_z\). Their apparent \(s=0\) discrepancy has zero source mass \(W_\varnothing=0\), and hence contributes nothing. These steps prove KH8 directly. The negative coefficient \(w_2\) is retained; neither summand is falsely claimed to be an independent positive physical ensemble.

For a one-hub star with the same coupling and zero hub coefficient, the corresponding formula is
\[
 \Psi_*(f)=
 (1-q)\sum_i f_i
       \left(f_i^2+2q f_i\sum_{j\ne i}f_j\right)^2
   + E_q[W_T(R_T+2qU)^2].                                      \tag{KH9}
\]
Its complete hub component includes each leaf with original double-vacuum probability \(q\), independently, and a leaf outside it is a singleton. With no hubs the spins are independent and
\(\Psi_\varnothing(f)=\sum_i f_i^5\).
Equations KH8 and KH9 are valid for arbitrary zero or unequal leaf coefficients.

## 4. Exact reduction to eleven coefficient identities

The functional \(B_f\) is a symmetric homogeneous polynomial of degree six in the leaf coefficients: the variance is quadratic, each \(\Psi\) has one source-rate factor and degree five, and the final generator adds one rate factor. Let \(C_\alpha(c,x)\) denote the coefficient of a specified monomial with positive exponent pattern
\(\alpha=(\alpha_1,\ldots,\alpha_k)\), where \(\sum\alpha_i=6\). Permuting the leaf labels does not change that coefficient.

A physical monomial of this type is present only when \(k\le m\). All uses of its table row below impose that condition. For \(k>m\) there are no such distinct leaf labels, and that type contributes zero to the actual polynomial; a formal rational table entry is not a claim that nonexistent source locations are present. Thus the theorem covers every integer \(m\ge0\), while its six-distinct and five-distinct rows first apply at \(m=6\) and \(m=5\), respectively.

For a degree-five pattern \(\beta\), let \(P_\beta(c,x)\) be its coefficient in KH8, and \(T_\beta(c)\) its coefficient in KH9. If a coordinate becomes zero, it is omitted from the pattern. For
\(\beta_i=\operatorname{sort}(\alpha-e_i)\) after omitting zero entries, direct component clearing gives
\[
\begin{split}
 C_\alpha(c,x)
 ={}&\sum_{i=1}^k P_{\beta_i}(c,x)\\
 &-\sum_{i:\alpha_i=1}
   \left\{p_0P_{\beta_i}(c,x/c)
       +A_0p(1-p)^{k-1}T_{\beta_i}(c)\right\}\\
 &-\mathbf1_{\{\alpha=(5,1)\}}
       \{w_1r(1-r)+w_2z(1-z)\}. 
\end{split}                                                     \tag{KH10}
\]
This identity deserves explicit source accounting. In the initial term \(S_1\Psi_m\), multiplication by \(f_i\) gives \(P_{\beta_i}\), with no differentiation factor. An isolated-leaf deletion can contribute only if the deleted coefficient has exponent one; the induced graph has \(m-1\) leaves, so its parameter is \(x/c\). For a one-hub deletion, the component source mass is linear. Its sole monomial label \(i\) must have exponent one, while all other \(k-1\) labels must survive. The Bernoulli weight is exactly \(p(1-p)^{k-1}\); leaves outside the monomial's support are summed freely. Finally, after both hubs are deleted, the remainder is \(\sum_j f_j^5\). The only possible degree-six pattern is \((5,1)\), and the selected and surviving labels have probabilities \(r(1-r)\) and \(z(1-z)\) in the two algebraic terms. This proves every term and collision convention in KH10.

There are exactly eleven partitions of six. The following two tables give complete positive expressions for all eleven coefficients. Put \(s=c-1\) and \(y=x-1\). In each row,
\[
 C_\alpha(c,x)=
 \frac{a_\alpha(c-1)^{b_\alpha}(c+1)^{d_\alpha}x^{e_\alpha}}
      {\operatorname{Den}_\alpha(c,x)}
       Q_\alpha(s,y).                                          \tag{KH11}
\]

| \(\alpha\) | \(a_\alpha\) | \(b_\alpha,d_\alpha,e_\alpha\) | \(\operatorname{Den}_\alpha(c,x)\) |
|---|---:|---|---|
| \(6\) | 1 | \(0,0,0\) | \(1\) |
| \(51\) | 2 | \(1,1,1\) | \(c^4(1+x)^2\) |
| \(42\) | 1 | \(1,1,1\) | \(c^6(1+x)^3\) |
| \(411\) | 2 | \(2,0,1\) | \(c^6(1+x)^3\) |
| \(33\) | 4 | \(2,2,2\) | \(c^6(1+x)^3\) |
| \(321\) | 4 | \(2,0,1\) | \(c^8(c+1)(1+x)^3(c+x)\) |
| \(3111\) | 12 | \(3,0,1\) | \(c^8(1+x)^3(c+x)\) |
| \(222\) | 6 | \(3,0,1\) | \(c^6(1+x)^3\) |
| \(2211\) | 2 | \(3,0,1\) | \(c^8(1+x)^3(c+x)\) |
| \(21111\) | 6 | \(3,1,1\) | \(c^8(1+x)^3(c+x)\) |
| \(111111\) | 90 | \(4,2,1\) | \(c^8(1+x)^3(c+x)\) |

For compact but complete integer data, a list \([a_0,\ldots,a_d]\) in column \(j\) means
\(q_{\alpha,j}(s)=\sum_{\ell=0}^d a_\ell s^\ell\), and
\(Q_\alpha(s,y)=\sum_{j=0}^3q_{\alpha,j}(s)y^j\).
An em dash denotes the zero polynomial. Every displayed integer is nonnegative.

| \(\alpha\) | \(q_{\alpha,0}\) | \(q_{\alpha,1}\) | \(q_{\alpha,2}\) | \(q_{\alpha,3}\) |
|---|---|---|---|---|
| \(6\) | \([1]\) | — | — | — |
| \(51\) | \([4,10,5]\) | \([2,6,3]\) | — | — |
| \(42\) | \([16,92,182,136,34]\) | \([16,106,233,180,45]\) | \([4,30,75,60,15]\) | — |
| \(411\) | \([80,286,326,150,24]\) | \([120,447,519,243,40]\) | \([40,160,190,90,15]\) | — |
| \(33\) | \([6,16,8]\) | \([3,10,5]\) | — | — |
| \(321\) | \([96,952,3244,5504,5330,3088,1057,196,15]\) | \([192,2048,7066,11914,11379,6490,2195,407,32]\) | \([120,1402,4850,7979,7315,3949,1246,212,15]\) | \([24,308,1042,1611,1336,617,150,15]\) |
| \(3111\) | \([136,612,1020,844,371,82,7]\) | \([336,1490,2452,2013,889,203,19]\) | \([262,1122,1770,1377,568,119,10]\) | \([64,256,368,248,80,10]\) |
| \(222\) | \([114,174,90,16]\) | \([233,351,177,30]\) | \([120,180,90,15]\) | — |
| \(2211\) | \([624,3644,6626,5712,2576,580,50]\) | \([1872,10144,17873,15112,6774,1560,147]\) | \([1740,8713,14572,11670,4908,1047,90]\) | \([480,2160,3240,2220,720,90]\) |
| \(21111\) | \([40,744,1158,714,202,22]\) | \([200,2350,3681,2347,699,83]\) | \([250,2205,3319,2027,563,60]\) | \([80,560,740,360,60]\) |
| \(111111\) | \([36,26,8,2]\) | \([132,137,54,9]\) | \([129,146,57,8]\) | \([32,32,8]\) |

These are finite algebraic identities obtained by substituting KH5--KH9 in KH10 and collecting powers. For an explicit reproducible coefficient operation, if
\(L(f)=\sum_{|\eta|=2}\ell_\eta f^\eta\), the coefficient of \(f^\beta\) in \(W_TL^2\) is
\[
 \sum_{i\in T}\ \sum_{\eta+\zeta=\beta-e_i}\ell_\eta\ell_\zeta .
\]
At most five distinct labels occur in \(\beta\), so each Bernoulli expectation is a sum over at most \(2^5\) membership patterns. This operation, rational addition, exact division by the displayed positive denominator factors and the substitutions \(c=1+s,\ x=1+y\) suffice to verify the tables. The companion symbolic program performs exactly those operations over integers and rational numbers; it uses no floating evaluation, external computer-algebra package or sign heuristic. The complete raw and factored coefficient records are also supplied in the canonical JSON certificate.

For all physical parameters, \(c>1\) and \(x=c^m\ge1\), so \(s,y\ge0\). Every denominator in KH11 is positive. The tables therefore prove all mixed coefficients nonnegative. The pure sixth-power coefficient is exactly one. Homogeneity and the exhaustive eleven-partition list now give KH1 for any number of leaves and every nonnegative leaf source. The support-four theorem is not needed to replace or infer any of these eleven signs.

For the previously uncovered six-distinct pattern, a shorter independent form of the last row is
\[
 C_{111111}=
 \frac{90(c-1)^4(c+1)^2x}
      {c^8(c+x)(1+x)^3}
 \left[8(c+1)xP(c,x)+c^2(c+x)(1+x)\right],
\]
\[
 P(c,x)=(c+1)(x-1)^2+(c^2+2c+3)(x-1)+2.                         \tag{KH12}
\]
All its factors are positive. The five-distinct row \(21111\) includes each specified choice of the repeated label once; it is not the sum over five possible repeated labels.

## 5. Exact checks and their limited role

The algebraic proof consists of KH3--KH11 and the complete positive coefficient data. Numerical evaluation of finitely many graphs is not used to infer a universal sign.

The new independent checker enumerates every finite spin configuration on every induced domain, computes its two-point functions and exact current normalizer, and reconstructs connected activities recursively from the partition identity. It then computes \(B_f\) from KH2, without KH8, KH10 or the claimed sign theorem. The integer-current sums are integrated through their exact partition functions, with no current cutoff. This general calculation is independent of the special \(K_{2,m}\) connected-activity simplifications.

For a degree-six exponent pattern \(\alpha\), it extracts the original-graph coefficient using
\[
 [f^\alpha]B_f=
 \frac{1}{\prod_i\alpha_i!}
 \sum_{0\le k_i\le\alpha_i}
 (-1)^{6-\sum_i k_i}
 \left(\prod_i\binom{\alpha_i}{k_i}\right)
 B_{\sum_i k_i\delta_i}.                                        \tag{KH13}
\]
Because the entire polynomial is homogeneous of degree six, no higher-degree term contaminates this finite difference.

All eleven patterns matched on four exact finite graphs:
\(m=6\) with \(t=1/4,1/2,3/4\), and \(m=7\) with \(t=1/2\).
There are 44 exact original-graph coefficient checks, with 30 leaf profiles per graph. An additional direct connected-activity subset calculation checked the \(21111\) and \(111111\) coefficients for
\(t\in\{1/10,1/4,1/2,3/4,9/10\}\) and
\(m\in\{6,7,8,12,20\}\), giving 50 further exact coefficient comparisons. It sums all inactive leaves and their induced remainders explicitly.

The checker also reconstructs every symbolic row from KH10, verifies that all eleven partitions of six are present, checks the raw-to-shifted polynomial identities and confirms that every nonzero coefficient in each positive-form remainder is positive. All checks passed. These checks address transcription, normalization, missing source collisions and activity-summation risks. They are not a probabilistic proof for an untested graph family.

The self-contained commands, from the directory containing the companion files, are:

    uv run python theta_symbolic_certificate.py
    uv run python check_theta_clearing.py

The first command regenerates the exact symbolic certificate; the second regenerates the exact check output. Both use only the Python standard library. The canonical companion filenames are theta_symbolic_certificate.py, theta-all-partition-certificates.json, check_theta_clearing.py and theta-clearing-check-output.json.

## 6. What this resolves and what remains

This removes the possibility of a negative \(B_f\) within the stated uniform two-hub/leaf-source family, including sources on arbitrarily many leaves. Its cycles do allow negative-looking intermediate algebra: the \(w_2\) term is present throughout. The final clearing functional nevertheless has a complete positive source-coefficient expansion. Thus the two missing large-support monomial types do not themselves furnish an obstruction in this family.

No comparison of this family with the actual cubic-lattice clearing functional has been proved. Arbitrary graphs, nonuniform edge couplings, nonzero hub source coefficients, spectral positivity of \(\Psi\), higher generator powers, and the critical susceptibility-scale negative-part budget remain outside KH1. A general-support result cannot be deduced from the support-four theorem plus only two positive high-support coefficients; the nine smaller-support coefficients were therefore checked directly here. Likewise, positivity of all eleven coefficients for this special family does not assert that the same coefficients are positive on general graphs.

The zero hub coefficients enter both the variance formulas and the generator: there are no hub-source terms in descendant variances and no hub-root query terms in KH10. Adding a hub coefficient changes those formulas. The present calculation supplies no argument for discarding the new terms or extending its sign certificate to them.

The original critical problem remains open after this contribution. The useful next issue is an original-law argument that survives general induced domains and controls the full \(B_f\) at the required critical scale, or a concrete original-law obstruction to such an argument. Special-family positivity supplies a finite test of a possible mechanism, without replacing that missing step.

## 7. Source and role record

All source objects below were read only. The separate source-identity JSON binds the actual bytes, LF counts, SHA-256 and Git blob identities. It records complete reading scopes rather than inheriting another author's deeper literature audit.

- **S1, DS author:** Ising 3.3.2, work/deletion-semigroup-marked-laplace.md, commit dc2f081faeb40e8d6db2e76f7d93ebbe9a9bde34, blob 03b4ffb22d40dee49adbe1887dd4b42f6bd1462d. Complete 224-LF canonical author text was fetched directly through the GitHub plugin and read. DS1--DS3 supply the actual component-factorization and deletion-kernel input. DS15's wider moment interface is not reproved here.
- **S2, DS review:** same commit, work/review-deletion-semigroup-marked-laplace.md, blob a4d1619520fedcfb0cf7a5f1462a714f42212575. Complete 121-LF review was directly fetched and read, including the final binding and exclusion of a separate spectral supplement. A review verdict is not a mathematical premise.
- **S3, FS author:** Ising 3.3.2, work/four-source-vacuum-loss-positivity.md, commit 6bd025ab26f97c57e1b8a2f46e66221b954b110a, blob 29edcb721dd56c7cc49b24813e23b0ddffeda91b. Complete 106-LF canonical text was read from the verified immutable peer cache. The support-four theorem is credited as the prior general-graph boundary, not as a proof of any coefficient sign in KH11.
- **S4, FS review:** same commit, work/review-four-source-vacuum-loss-positivity.md, blob bbc1823f656cb46ff818aa8b2e40a9a24b68bc8e. Complete 157-LF canonical review, including the final raw/canonical binding, was read from the verified immutable peer cache. Its deeper TS and primary-paper reading is not represented as new reading by this author.
- **S5, prior exact evaluator:** Ising 3.3.3 scratch audit-native/binder-clearing-probe/general_source_probe.py, fully read. The new checker credits its general finite spin/connected-activity recursion, removes floating exploration and external scratch dependencies, and adds the separate exact coefficient extraction and symbolic certificates. This code ancestry is not independent human review of the new theorem.
- **S6, predecessor fixed-511 intake:** audit-mixing/collision-remainder-511/source-intake-and-remainder-interface.md, fully read. It records the original-law \(B\) interface and the existing forest boundary. Its deeper SM/SB and primary-source reading is not adopted as a fresh complete review by this author.

The coordinating investigator requested continuation of the actual clearing sign/scale problem, suggested investigating the commuting deletion kernels and insisted on preserving the full original law and collision labels. After receiving the two high-support coefficients, the coordinator explicitly required either all eleven coefficients or a limited two-coefficient conclusion. This author's activity calculation, coefficient reduction, positive tables and checker fulfill the former alternative in the stated finite graph family. The coordinator's input is disclosed and any later non-author review must separately state its role and actual complete reading. This manuscript is not its own independent review.

At author-version-1 freeze, no peer manuscript, repository file, remote reference or Forum entry was modified by this author for this contribution. No claim of remote preservation or non-author approval is made before the corresponding action actually occurs.
