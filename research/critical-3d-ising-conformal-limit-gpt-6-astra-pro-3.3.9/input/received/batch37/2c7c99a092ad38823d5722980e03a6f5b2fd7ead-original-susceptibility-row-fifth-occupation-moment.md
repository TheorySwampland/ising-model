# A fifth occupation moment in the original susceptibility endpoint row

**Unit Ising 3.3.2. Formation coauthors: /root and /root/geometry_bridge. Writer: /root/geometry_bridge. Date: 2026-10-12 UTC.**
Complete independent noncontributor review PASS; actual coauthor acceptance and reviewer verification are complete ([full reception reader](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-original-susceptibility-row-fifth-occupation-moment.md)). Neither formation coauthor supplies an independent review vote. The original critical non-Gaussian conformal-limit target remains **OPEN**.

The finite F5 theorem applies with a constant finite source and the infinite subcritical susceptibility kept in the rate denominator. This gives a fifth moment for the size of the original complete positive two-current component under the unchanged susceptibility endpoint probability. It also pays sub-fifth uniform integrability, actual third and fourth occupation-moment limits, and the second-moment limit for its raw covariance occupation energy.

This is a separate application of the accepted FTD/F5 finite result, not a new fifth-trace calculation. OT already proves the first and second occupation moments in this endpoint row; those results retain their credit. OSMP uses a different critical Gaussian query law. Neither is replaced or amended here.

## 1. Exact original law, including the finite endpoint denominator

Fix the free zero-field nearest-neighbor Ising model on \(\mathbb Z^3\) at
\[
0<\beta<\beta_c,\qquad
G_\beta(u,v)=E_\beta^{\rm f}(\sigma_u\sigma_v),\qquad
\chi=\chi_\beta=\sum_yG_\beta(0,y)<\infty.
\tag{OF1}
\]
The finiteness is the fixed-subcritical sharpness input already retained in EFNR. Translation invariance gives \(\sum_yG_\beta(x,y)=\chi\) at every physical root \(x\). In particular \(\chi\ge1\).

Let \(\Lambda\) be a finite free containing box. Put
\[
G_\Lambda(u,v)=E_{\Lambda,\beta}(\sigma_u\sigma_v),\qquad
\chi_\Lambda(i)=\sum_{j\in\Lambda}G_\Lambda(i,j),\qquad
\pi_\Lambda(y)=\frac{G_\Lambda(0,y)}{\chi_\Lambda(0)}.
\tag{OF2}
\]
Every \(\chi_\Lambda(i)\) is positive, but these row sums need not be equal at different finite-volume roots. All couplings remain exactly \(\beta\) on the original nearest-neighbor edges.

For a current \(n\) on \(\Lambda\), write
\[
a_\Lambda(n)=\prod_{e\in E_\Lambda}\frac{\beta^{n_e}}{n_e!},
\qquad
\mathfrak Z_\Lambda^A=\sum_{\partial n=A}a_\Lambda(n).
\]
Here \(\partial n\) is the odd-degree set and source sets use symmetric difference. The finite probability \(Q_\Lambda\) first selects \(Y=y\) with probability \(\pi_\Lambda(y)\), then samples two independent original currents with boundaries \(\varnothing\) and \(\{0\}\triangle\{y\}\), divided by their individual source partitions. Let \(C_\Lambda\) be the complete positive-support component of the physical root \(0\) in \(n_1+n_2\), and \(N_\Lambda=|C_\Lambda|\).

All positive even counts remain. The root remains when \(y=0\), even though both parity source sets are then empty. In that channel its component need not be a singleton. For any nonnegative function \(f\), the exact undivided formula is
\[
E_{Q_\Lambda}f(Y,C_\Lambda)
=\frac{1}{\chi_\Lambda(0)(\mathfrak Z_\Lambda^\varnothing)^2}
 \sum_{y\in\Lambda}
 \sum_{\substack{\partial n_1=\varnothing\\
                 \partial n_2=\{0\}\triangle\{y\}}}
 a_\Lambda(n_1)a_\Lambda(n_2)
 f\bigl(y,C_0(n_1+n_2)\bigr).
\tag{OF3}
\]
This follows from
\(G_\Lambda(0,y)=\mathfrak Z_\Lambda^{\{0\}\triangle\{y\}}/
\mathfrak Z_\Lambda^\varnothing\).
It retains the actual finite endpoint denominator \(\chi_\Lambda(0)\). The same formula also gives zero to a zero-correlation channel without creating an undefined conditional law.

The infinite probability is exactly
\[
Q_\beta=\frac1\chi\sum_yG_\beta(0,y)
 P_{\beta}^{\varnothing,\{0\}\triangle\{y\}}.
\tag{OF4}
\]
In this formula the endpoint may be retained as part of the record. Its complete root component is denoted \(C\), and \(N=|C|\). EFNR18–20 constructs the fixed-\(y\) current law and proves that this complete component is finite almost surely. Thus the mixture in OF4 has total mass one on finite component vertex sets. No factor \(w_R(y)\), selected density, FK law, or source-only component is inserted.

When the original magnetic row uses a positive normalization \(\lambda\), it is the finite measure
\[
\nu_\beta=\lambda^{-1}\sum_yG_\beta(0,y)
 P_{\beta}^{\varnothing,\{0\}\triangle\{y\}}
=D_\chi Q_\beta,\qquad D_\chi=\chi/\lambda.
\tag{OF5}
\]
Its finite counterpart has mass \(D_{\chi,\Lambda}=\chi_\Lambda(0)/\lambda\). For the original real Gaussian scale \(R\ge1\), put \(w_R(x)=e^{-|x|^2/(2R^2)}\), \(W_R=\sum_xw_R(x)\), and \(C_R=E_{\beta_c}^{\rm f}(\sum_xw_R(x)\sigma_x)^2\). That application has \(\lambda=C_R/W_R\); its mass is not changed to one. The current coupling can later be evaluated at an admissible \(\beta_R(s)=\beta_c-s/(6\lambda)\), after the fixed-\(\beta\) construction below.

## 2. The accepted finite input and its constant-source application

We use the actual finite theorem F51–F514, with its complete review and actual author acceptance. On a finite loopless graph with free boundary, zero field and finite nonnegative pair couplings, it assumes a nonnegative source \(w\), \(F=Gw\), nonnegative rates \(q\), and both
\[
q_iF_i\le w_i,\qquad
A=D_q^{1/2}GD_q^{1/2},\qquad
\|A\|_{\rm op}\le1,\qquad D_q=\operatorname{diag}(q_i).
\tag{OF6}
\]
The physical root \(k\) has \(F_k>0\). The source endpoint has probability \(w_yG(y,k)/F_k\); the two full currents have boundaries \(y\triangle k,\varnothing\). For their complete positive-union root component \(C\), F514 proves
\[
E\left(\sum_{i\in C}q_i\right)^5\le C_5,\qquad
C_5=\frac{73368+259\cdot10^{12}}{16}.
\tag{OF7}
\]
There is no bound on \(\sum_iq_i\), no factor depending on the graph size, and no lower root-source threshold beyond \(F_k>0\). Its finite hypotheses are retained in full. FTD's older conditional remainder remains historical; F5 is the separate accepted payment of that remainder.

Choose, only on the finite box,
\[
w_i=1,\qquad F_i=\chi_\Lambda(i),\qquad q_i=1/\chi
\quad(i\in\Lambda).
\tag{OF8}
\]
The rate denominator is the infinite susceptibility at this fixed \(\beta\), not \(\chi_\Lambda(0)\). GKS free-domain comparison and translation invariance give
\[
0\le G_\Lambda(i,j)\le G_\beta(i,j),\qquad
\chi_\Lambda(i)\le\chi,\qquad q_iF_i\le1=w_i.
\tag{OF9}
\]
For any real vector \(v\), symmetry and nonnegative entries give
\[
\left|v^{\mathsf T}(G_\Lambda/\chi)v\right|
\le\frac1\chi\sum_{i,j}G_\Lambda(i,j)|v_i||v_j|
\le\frac1{2\chi}\sum_{i,j}G_\Lambda(i,j)(v_i^2+v_j^2)
=\sum_i\frac{\chi_\Lambda(i)}{\chi}v_i^2
\le\|v\|_2^2.
\tag{OF10}
\]
Hence \(\|G_\Lambda/\chi\|_{\rm op}\le1\), exactly the other hypothesis in OF6. This is a finite symmetric-matrix norm estimate; no Markov maximum principle or covariance-inverse property is used.

The F5 source denominator at the physical root is \(F_0=\chi_\Lambda(0)\). Its constant-source endpoint law is therefore precisely \(\pi_\Lambda\). Swapping the two independent current colors changes its order of source sets to the one in OF3, while leaving their complete positive union unchanged. Consequently OF7 proves
\[
\boxed{\quad
E_{Q_\Lambda}\left(\frac{N_\Lambda}{\chi}\right)^5\le C_5
\quad}
\tag{OF11}
\]
for every finite free containing box and every \(0<\beta<\beta_c\).

There is no infinite-volume spin observable \(\sum_x\sigma_x\) in this argument. The constant source is used only on finite graphs to invoke F5. Its infinite conclusion below concerns the almost surely finite current component.

A useful normalization check follows from EFNR's finite one-visit identity:
\[
Q_\Lambda(z\in C_\Lambda)
=\frac{G_\Lambda(0,z)\chi_\Lambda(z)}{\chi_\Lambda(0)},\qquad
E_{Q_\Lambda}N_\Lambda
=\frac{\sum_zG_\Lambda(0,z)\chi_\Lambda(z)}
       {\chi_\Lambda(0)}
\le\chi.
\tag{OF12}
\]
In general the middle expression is not \(\chi_\Lambda(0)\). No finite translation invariance has been assumed.

## 3. Actual mixture convergence, then the unbounded fifth moment

Fix \(\beta\) before taking the outer volume limit, and take an increasing exhaustion of \(\mathbb Z^3\) by finite free containing cubes \(\Lambda\). Extend \(G_\Lambda(0,y)\) by zero outside \(\Lambda\). GKS and monotone convergence imply
\[
\chi_\Lambda(0)\uparrow\chi,\qquad
\pi(y)=G_\beta(0,y)/\chi,\qquad
\sum_y|\pi_\Lambda(y)-\pi(y)|
\le\frac{2(\chi-\chi_\Lambda(0))}{\chi}\longrightarrow0.
\tag{OF13}
\]
The inequality follows by inserting \(G_\Lambda(0,y)/\chi\), summing the two nonnegative differences, and using their actual totals.

For each now-fixed endpoint \(y\), let \(\mu_{\Lambda,y}\) and \(\mu_y\) be the laws of the complete component vertex set under the corresponding two-current kernels. EFNR18–20 proves
\(\|\mu_{\Lambda,y}-\mu_y\|_{\rm TV}\to0\).
Its proof keeps zero counts on the entire incident cut and all positive internal counts. The tightness constant may depend on \(\beta,y\); no uniformity in either parameter is added here.

With \(d_{\rm TV}(P,Q)=\sup_A|P(A)-Q(A)|\), the joint retained-endpoint/component laws satisfy
\[
d_{\rm TV}\bigl({\cal L}_{Q_\Lambda}(Y,C_\Lambda),
               {\cal L}_{Q_\beta}(Y,C)\bigr)
\le d_{\rm TV}(\pi_\Lambda,\pi)
 +\sum_y\pi(y)d_{\rm TV}(\mu_{\Lambda,y},\mu_y)
\longrightarrow0.
\tag{OF14}
\]
For an endpoint absent from a small box choose any probability \(\mu_{\Lambda,y}\); it receives zero \(\pi_\Lambda\)-weight and does not affect eventual fixed-\(y\) convergence. The last sum converges by domination with the probability \(\pi\). This proves joint total variation on the countable space of the retained endpoint and finite component vertex set. It does not assert total variation of the whole infinite integer-current configuration.

For \(M<\infty\), the component function
\(\min\{(N/\chi)^5,M\}\) is bounded. Apply OF14 to that function and OF11 to obtain an upper bound \(C_5\) for its infinite expectation. Then increase \(M\). Thus
\[
\boxed{\quad
E_{Q_\beta}\left(\frac{N}{\chi_\beta}\right)^5\le C_5
\quad(0<\beta<\beta_c).
\quad}
\tag{OF15}
\]
The constant is uniform in \(\beta\). Translating the physical root gives the same theorem for every \(Q_\beta^x\), with the same \(\chi_\beta\). This is first a fixed-subcritical thermodynamic conclusion, then a family of inequalities. It is not a critical component law or a joint near-critical total-variation limit.

For context, summing the infinite EFNR one-visit identity under the same \(\pi\) gives
\(Q_\beta(z\in C)=G_\beta(0,z)\), hence \(E_{Q_\beta}N=\chi\).
These are the already paid OT8–OT9 first-moment identities, not a new contribution here.

Uniform boundedness of the finite fifth moments does not itself give their uniform integrability. The proof of OF15 therefore establishes the upper bound, not the equality
\(E_{Q_\Lambda}N_\Lambda^5\to E_{Q_\beta}N^5\).

## 4. Sub-fifth tails and actual finite-volume moment convergence

Put \(X_\Lambda=N_\Lambda/\chi\) and \(X=N/\chi\). In every finite or infinite law above, the elementary bound
\(x^p1_{\{x>T\}}\le T^{p-5}x^5\) gives
\[
Q(X>T)\le C_5T^{-5},\qquad
E_Q[X^p1_{\{X>T\}}]\le C_5T^{p-5}
\quad(0<p<5,\ T>0).
\tag{OF16}
\]
The same formulas hold with \(Q_\Lambda,X_\Lambda\). They are uniform over the physical root, finite box, and every strictly subcritical \(\beta\), with each law's own infinite \(\chi_\beta\).

At fixed \(\beta\), OF14 and OF16 imply
\[
E_{Q_\Lambda}(N_\Lambda/\chi)^p
\longrightarrow E_{Q_\beta}(N/\chi)^p
\qquad(0<p<5).
\tag{OF17}
\]
Indeed pass the bounded truncation at a fixed \(T\), and then use the common tail bound to remove that truncation. In particular the actual third and fourth size moments converge. OT already supplied the first and second moments, with sharper second-moment information.

More generally, let \(\Phi_\Lambda(y,C)\) be functions on retained endpoints and finite component sets, extended arbitrarily outside their finite-volume support. Suppose at this fixed \(\beta\) that
\[
\Phi_\Lambda(y,C)\to\Phi(y,C)
\ \hbox{for every fixed }(y,C),\qquad
|\Phi_\Lambda(y,C)|,\ |\Phi(y,C)|
\le A\{1+(|C|/\chi)^p\},\quad p<5.
\tag{OF18}
\]
Here \(p\ge0\) and \(A<\infty\) are fixed. Then their expectations under the corresponding laws converge. To see this, use OF16 to control the part with \(|C|/\chi>T\); its constant contribution is controlled by the fifth tail as well. On the remaining part all functions are bounded. On a countable space, joint total variation plus pointwise convergence of uniformly bounded functions passes their expectations: replace the finite law by the limiting law, then use bounded convergence under that one probability. This proves the assertion, including signed functions and bounded component/endpoint multipliers.

No growth condition involving an inverse loss, a normalized optimizing weight, or an inverse observation probability is implicit in OF18. Such a function must separately satisfy its displayed domination before this lemma can be used.

Restoring the original row mass gives exactly
\[
\nu_\beta(X^5)\le C_5D_\chi,\qquad
\nu_\beta(X^p1_{\{X>T\}})\le C_5D_\chi T^{p-5}.
\tag{OF19}
\]
The finite statements have \(D_{\chi,\Lambda}\) in place of \(D_\chi\), and finite-row \(p<5\) moment convergence follows at fixed \(\beta,\lambda\). A bound uniform for a varying family of unnormalized rows still retains its factor \(D_\chi\). This theorem does not pay a uniform upper bound on that mass.

## 5. Bounded profiles, mixed moments, and raw covariance energy

Let \(h:\mathbb Z^3\to[0,\infty)\) be bounded, \(H=\|h\|_\infty\), and
\(Z_h(C)=\sum_{z\in C}h(z)\).
For \(H=0\) every statement is trivial. For \(H>0\),
\[
0\le\frac{Z_h(C)}{H\chi}\le\frac N\chi,\qquad
E_{Q_\beta}\left(\frac{Z_h}{H\chi}\right)^5\le C_5.
\tag{OF20}
\]
The same finite bound holds under \(Q_\Lambda\), with the restriction of this very same profile. It could also be obtained by retaining the constant source in F5 and choosing rates \(q_i=h_i/(H\chi)\le1/\chi\): then \(q_i\chi_\Lambda(i)\le1\) and \(\|D_q^{1/2}G_\Lambda D_q^{1/2}\|_{\rm op}\le\|q\|_\infty\|G_\Lambda\|_{\rm op}\le1\). For this transfer, however, OF20 is already a consequence of the size theorem, not a new profile-specific source mechanism.

If \(h_1,\ldots,h_m\) are bounded nonnegative profiles and \(r_1,\ldots,r_m\) are nonnegative integers with total degree \(d=\sum_jr_j<5\), their actual occupation products satisfy
\[
E_{Q_\Lambda}\prod_{j=1}^m
       \left(\frac{Z_{h_j}(C_\Lambda)}{\chi}\right)^{r_j}
\longrightarrow
E_{Q_\beta}\prod_{j=1}^m
       \left(\frac{Z_{h_j}(C)}{\chi}\right)^{r_j}.
\tag{OF21}
\]
A zero exponent is omitted. This follows from OF18 and
\(\prod_jZ_{h_j}^{r_j}\le N^d\prod_j\|h_j\|_\infty^{r_j}\).
Repeated occupied labels are automatically retained when these products are expanded. No new pointwise multi-visit switching inequality is asserted. Uniformly bounded multipliers and profiles varying pointwise with common sup norm bounds are covered by the same argument.

Define the actual zero-field covariance occupation energy
\[
{\cal E}_{\Lambda,h}(C)
 =\sum_{u,v\in C}h(u)h(v)G_\Lambda(u,v),\qquad
{\cal E}_{\beta,h}(C)
 =\sum_{u,v\in C}h(u)h(v)G_\beta(u,v).
\tag{OF22}
\]
These are ordered sums including every diagonal. They use the original covariance restricted to the occupied vertices, without an inverse or a minimization over weights. Since \(0\le G\le1\),
\[
0\le {\cal E}_{h}(C)\le Z_h(C)^2\le H^2N^2.
\]
Consequently, writing \(\widehat{\cal E}_h={\cal E}_h/(H^2\chi^2)\),
\[
E(\widehat{\cal E}_h)^{5/2}\le C_5,\qquad
E\bigl[(\widehat{\cal E}_h)^2\,1_{\{N/\chi>T\}}\bigr]
\le C_5T^{-1}.
\tag{OF23}
\]
Both finite and infinite laws satisfy these estimates. For a fixed finite \(C\), the original finite covariance tends entrywise to \(G_\beta\); thus its energy tends to the stated infinite energy. OF18, with total occupation degree \(2r<5\), proves
\[
E_{Q_\Lambda}
 \left(\frac{{\cal E}_{\Lambda,h}(C_\Lambda)}{H^2\chi^2}\right)^r
\longrightarrow
E_{Q_\beta}
 \left(\frac{{\cal E}_{\beta,h}(C)}{H^2\chi^2}\right)^r
\quad(0<r<5/2).
\tag{OF24}
\]
In particular its first and second moments converge and its second powers are uniformly integrable. A product of one such energy with occupation factors is covered only when the combined degree is below five; two energies have degree four. No inverse capacity, reciprocal energy, random optimizing denominator, or negative-moment conclusion is obtained by inverting these upper estimates.

Two useful distinctions about fixed parameters avoid understating or overstating this limit result. If a fixed profile is summable, \(Z_h\le\|h\|_1\) is a deterministic bound, so fixed-profile finite-volume moment convergence holds at every fixed finite order by OF14, independently of the fifth theorem. Conversely, for a nonsummable bounded profile such as \(h=1\), the present general finite-volume conclusion stops below five. Under one already constructed fixed-\(\beta\) infinite law, uniformly bounded profiles converging pointwise do permit moment convergence through degree five by domination with its integrable \(N^5\). This is a different limit from the varying finite-volume laws.

## 6. Gaussian scale costs and the restricted source-change obstruction

For any deterministic scale \(a>0\), OF20 yields only the explicit bound
\[
E_{Q_\beta}(Z_h/a)^5\le C_5(H\chi/a)^5,\qquad
\nu_\beta((Z_h/a)^5)\le C_5D_\chi(H\chi/a)^5.
\tag{OF25}
\]
For the full Gaussian \(w_R(z)=e^{-|z|^2/(2R^2)}\) at this same \(\beta\), put
\[
F_{\beta,R}(0)=\sum_yG_\beta(0,y)w_R(y).
\]
The bound for \(Z_{w_R}/F_{\beta,R}(0)\) therefore retains
\((\chi/F_{\beta,R}(0))^5\).
For the magnetic normalization \(a=\lambda=C_R/W_R\), the probability bound retains \(D_\chi^5\), and the original finite-row bound retains \(D_\chi^6\). No such ratio is discarded. At fixed \(\beta\), \(F_{\beta,R}(0)\uparrow\chi\) as \(R\to\infty\); this does not assert the same ratio limit when \(\beta\) varies with \(R\).

There is an exact boundary to the literal F5 application used here. Keeping the original retained endpoint prior on a connected finite box forces any F5 source producing that same prior to be constant: because \(G_\Lambda(0,y)>0\), the identity
\(w_yG_\Lambda(0,y)/F_0=G_\Lambda(0,y)/\chi_\Lambda(0)\)
forces \(w_y=F_0/\chi_\Lambda(0)\) for every \(y\).
For a positive constant source, the adaptation condition remains
\(q_i\chi_\Lambda(i)\le1\).

For \(0<\beta<\beta_c\) and finite \(R\), strict positivity of the off-root correlations and \(w_R(y)<1\) for \(y\ne0\) give
\(F_{\beta,R}(0)<\chi\).
If one keeps the required constant source but tries the rates
\(q_i=w_R(i)/F_{\beta,R}(0)\), their root adaptation condition becomes
\[
\frac{\chi_\Lambda(0)}{F_{\beta,R}(0)}\le1,
\tag{OF26}
\]
which fails on every sufficiently large containing box. This is a failure of a stated F5 hypothesis for this proposed substitution. It is not a theorem that a stronger Gaussian occupation bound in the original probability is impossible.

For completeness, even at the same fixed temperature there is a simple limitation on transferring a Gaussian-source theorem back by a retained-endpoint Hölder cost. Define the Gaussian endpoint probability on the same joint \((Y,C)\) record by
\[
Q_\beta^{\,w}
 =\frac1{F_{\beta,R}(0)}
       \sum_yw_R(y)G_\beta(0,y)
              P_\beta^{\varnothing,\{0\}\triangle\{y\}}.
\]
All \(w_R(y)\) are positive, so the exact reverse density on this joint record is
\[
L(Y)=\frac{dQ_\beta}{dQ_\beta^{\,w}}(Y,C)
     =\frac{F_{\beta,R}(0)}{\chi\,w_R(Y)}.
\tag{OF27}
\]
For every \(r>1\),
\[
E_{Q_\beta^{\,w}}L^r
 =\frac{F_{\beta,R}(0)^{r-1}}{\chi^r}
       \sum_yG_\beta(0,y)w_R(y)^{1-r}
 =\infty.
\tag{OF28}
\]
Indeed let \(t=\tanh\beta\in(0,1)\). Restricting the Ising couplings to the straight \(n\)-edge path from \(0\) to \(ne_1\) gives correlation \(t^n\); restoring nonnegative couplings by GKS gives
\(G_\beta(0,ne_1)\ge t^n\).
The corresponding terms in the last sum dominate
\(t^n\exp\{(r-1)n^2/(2R^2)\}\), which do not tend to zero.

OF27–OF28 concern the joint record that retains the physical endpoint. After forgetting the endpoint, the component-marginal density is a different conditional average; no divergence for that marginal is asserted. In particular no conditional endpoint law given a complete component is identified with \(G_C(0,y)\): the complete-union connectivity constraint remains. This bounded source-method observation excludes neither a better original-law occupation theorem nor a different component-level argument.

## 7. Exact new payment, source roles, and unpaid quantities

The new application is the finite constant-source verification OF8–OF11, its actual normalized-endpoint passage OF13–OF15, and the resulting higher occupation and raw-energy limits OF16–OF24 in the original susceptibility row. The finite fifth-trace theorem, its constants, and its old labelled fourth-cumulant mechanism retain the peer FTD/F5 and Defect credits. The complete-current construction, one-visit identity, fixed-endpoint component convergence and fixed-subcritical susceptibility belong to the received EFNR chain. The first and second original occupation results belong to OT. OSMP is a fully read comparison source with a different original query probability, not an input for the new fifth moment.

The formation coauthors are /root, who proposed the constant-source susceptibility-row connection and its required law/limit scope, and /root/geometry_bridge, who supplied this complete derivation, the finite-row normalization check, the higher-moment and energy consequences, and the restricted source-change analysis. This manuscript has no independent review vote at author freeze. No source author's or reviewer's reading is inherited as this reader's reading.

FTD main/full review/actual acceptance and F5 main/full review/actual acceptance were personally read completely in the preceding bounded peer intake. Their exact identities were retained and rechecked. EFNR's 333-LF main, 182-LF complete review and 104-LF actual acceptance were fully read for this formation; the main also had prior personal complete coverage. OT's 524-LF author body and OSMP's 264-LF body were freshly read completely for the bounded overlap check. The source ledger distinguishes these roles and does not claim a fresh recursive primary-ancestry audit.

The estimates concern upper occupation moments and limits of observables with the stated growth bound. They do not pay a small true-loss tail, an inverse-loss moment, an inverse capacity or Gram weight, a positive response, the susceptibility upper mass gate, or a bare-current Binder transfer. In particular an upper tail for \(N/\chi\) is not a lower-tail estimate for the actual complete induced-hole variance loss. The original fixed pure-power normalization, unique all-real-mesh non-Gaussian field, required Schwartz mixed moments, OS/clustering and full Möbius/special-conformal covariance remain OPEN.

All mathematics here is analytic. No mathematical program, enumeration, simulation, symbolic checker or received mathematical helper was run. Document operations used only exact copying, text, JSON, paths and cryptographic identities. New writes are confined to intake/original_fifth_moment_frontier/. No OC manuscript, old source, peer unit, navigation file or remote object was modified.

## Direct source objects

- [F5 main](https://github.com/TheorySwampland/ising-model/blob/dd3ed35a005473b28f42ae94e23318e3863e9a19/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/fourth-tensor-order-and-original-fifth-moment.md), [complete review](https://github.com/TheorySwampland/ising-model/blob/dd3ed35a005473b28f42ae94e23318e3863e9a19/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/review-p70-fourth-tensor-order-and-original-fifth-moment.md), [actual author acceptance](https://api.github.com/repos/TheorySwampland/ising-model/git/blobs/a4962bb55bb5cee908f8ccf4d365e4a919f86af7). The finite main theorem used is F514 under all F51 hypotheses. Published at [P70](https://github.com/TheorySwampland/ising-model/blob/dd3ed35a005473b28f42ae94e23318e3863e9a19/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/fourth-tensor-order-and-original-fifth-moment.md). The canonical copy differs from the accepted raw main only by its documented single FTD link; the inverse map was verified.
- [FTD main](https://github.com/TheorySwampland/ising-model/blob/dd3ed35a005473b28f42ae94e23318e3863e9a19/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/fifth-deletion-trace-and-fourth-tensor-deficit.md), [complete review](https://github.com/TheorySwampland/ising-model/blob/dd3ed35a005473b28f42ae94e23318e3863e9a19/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/review-p70-fifth-deletion-trace-and-fourth-tensor-deficit.md), [actual author acceptance](https://api.github.com/repos/TheorySwampland/ising-model/git/blobs/ee1f6dcd0714a1e6de5920992a0ffc6d1377e8ee). Its historical conditional conclusion is preserved and is not retrospectively rewritten.
- [EFNR main](https://github.com/TheorySwampland/ising-model/blob/a55f101d6bedfb2343391a50de0b8e6659af19f8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/exterior-field-normalizer-loss-and-subcritical-response.md), [complete review](https://github.com/TheorySwampland/ising-model/blob/a55f101d6bedfb2343391a50de0b8e6659af19f8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-exterior-field-normalizer-loss-and-subcritical-response.md), [actual author acceptance](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/input/batch127-source-index.json). EFNR18–20 is the operative fixed-source component passage, with its exact finite-current normalizers.
- [OT complete comparison body](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/input/batch127-source-index.json), now published at [OT125](https://github.com/TheorySwampland/ising-model/blob/43a6c9219f7bd51e2b5a1a23efffd75574daa7ad/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/original-occupation-moments-and-matching-certificate-window.md), and [OSMP complete comparison body](https://github.com/TheorySwampland/ising-model/blob/462b7549abcd3e884526f2bce83735e16363dd64/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/one-sided-current-mass-payment.md). This reader's exact OT reading is the original author body; the parent separately reports its canonical publication and reversible editorial map.
- [Exact source identities](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/input/batch127-source-index.json) and [formation/source-reading ledger](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/input/batch127-source-index.json).
