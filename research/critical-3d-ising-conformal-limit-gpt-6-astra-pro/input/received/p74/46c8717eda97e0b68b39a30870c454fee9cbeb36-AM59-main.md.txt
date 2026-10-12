# Coupling monotonicity from a marked-block root induction

**Unit:** Ising 3.3.5. **Development:** 59. **Date:** 2026-10-12 UTC.
**Principal author:** /root. **Contributing author:** /root/higher_energy_oct12.
Root derived the marked-block recurrence, averaging and simultaneous induction, and reconstructed the underlying current identity. The contributing author's checks are author checks. At author freeze this new proof has **zero complete nonauthor review votes**.

The original three-dimensional non-Gaussian conformal full scaling-limit problem remains **OPEN**. The result below concerns all finite zero-field pair-Ising models, not a scaling-limit construction.

## 1. Result, attribution and logical boundary

Let \(\Lambda\) be a finite set. On every unordered distinct pair allow a finite coupling \(J_{xy}\ge0\), with a missing edge represented by zero. Let \(\sigma_x\in\{-1,1\}\) have the normalized zero-field Ising law. For an even nonempty list of **labelled occurrences** \(B\), set
\[
 U_J(B)=(-1)^{|B|/2+1}\,
       \kappa_J(\sigma_{b_1},\ldots,\sigma_{b_{|B|}}).
                                                               \tag{AM-1}
\]
The map from occurrences to physical sites need not be injective. All partitions and subsets below concern occurrences, not sets of distinct physical vertices.

**Theorem.** For every \(m\ge1\), every list \(A\) of \(2m\) occurrences, every \(J\ge0\) as above, and every distinct pair \(u,v\in\Lambda\),
\[
 U_J(A)\ge0,\qquad
 \partial_{J_{uv}}U_J(A)\ge0.                                  \tag{AM-2}
\]
The derivative is the finite partition-function derivative, including its value at a zero coupling. In particular, for \(0\le J\le \widetilde J\),
\(U_J(A)\le U_{\widetilde J}(A)\).

The all-order sign is the theorem credited to Shlosman. The all-order coupling monotonicity is the assertion of Camia--Jiang--Newman, Theorem 1 in arXiv:2207.12247v2. They are **not claimed as new theorem statements** here. This manuscript supplies a separate proof based on complete root components and a marked block of a labelled field-derivative partition. It uses neither the restricted edge-partition proposition nor the contraction equalities audited in Development 55, and does not declare those earlier audit findings repaired.

The initial ingredient needed for the induction is only the nonnegative current expansion of the two-point function. Sections 2--3 prove the particular switching and component identities used. In particular, neither higher Ursell signs nor any higher coupling-monotonicity theorem is an assumed input. No zero-coupling assertion that all coincident-pin cumulants vanish is used.

## 2. The finite component identity, including its normalization

For \(H\subseteq\Lambda\), use the normalized finite partition
\[
 Z_H(h)=2^{-|H|}\sum_{\sigma_H}
 \exp\left\{\sum_{\{x,y\}\subseteq H}J_{xy}\sigma_x\sigma_y
                   +\sum_{x\in H}h_x\sigma_x\right\},
 \qquad Z_\varnothing(h)=1.
                                                               \tag{AM-3}
\]
At real \(h\), this is positive. At complex \(h\), it is entire and nonzero in a neighborhood of zero. Write
\[
 \zeta_H(h)=Z_H(h)/Z_H(0),\qquad
 R_C(h)=\zeta_{\Lambda\setminus C}(h)/\zeta_\Lambda(h).
                                                               \tag{AM-4}
\]
Fields and observables on a complement are extended by zero on \(C\).

For a current \(n\) on a finite graph, let
\[
 w_J(n)=\prod_e J_e^{n_e}/n_e!,
 \qquad \partial n=\{x:\textstyle\sum_{e\ni x}n_e\text{ is odd}\}.
\]
Take \(0^0=1\). Expanding each exponential and averaging independent fair spins gives, at zero field,
\[
 Z_H(0)=\sum_{\partial n=\varnothing}w_J(n),\qquad
 Z_H(0)\,G_H(x,y)
   =\sum_{\partial n=\{x\}\triangle\{y\}}w_J(n).
                                                               \tag{AM-5}
\]
These sums converge absolutely, bounded by the corresponding product of exponential series. In particular \(G_H(x,y)\ge0\), including \(G_H(x,x)=1\). This proves the initial sign \(S_1\) without a domain or coupling comparison.

For marked physical sites \(u,r\), and \(C\subseteq\Lambda\) containing both, define \(W_{ur}(C)\) by summing the products of weights of two currents on the induced graph \(C\), whose sources are respectively
\(\{u\}\triangle\{r\}\) and \(\varnothing\), and whose union connects every vertex of \(C\) to the marked root \(r\). Set the weight to zero if a mark is missing. When \(u=r\), the source set cancels but the root remains marked; in particular
\(W_{rr}(\{r\})=1\).
These weights are finite and nonnegative. Define the **unnormalized** positive component measure
\[
 \omega_{ur}(C)=
 \frac{W_{ur}(C)Z_{\Lambda\setminus C}(0)^2}{Z_\Lambda(0)^2}.
                                                               \tag{AM-6}
\]

The exact identity used below is
\[
 \boxed{\quad
 \operatorname{Cov}_{J,h}(\sigma_u,\sigma_r)
      =\sum_{C\ni u,r}\omega_{ur}(C)R_C(h)^2,\qquad
 \sum_C\omega_{ur}(C)=G_J(u,r).
 \quad}                                                       \tag{AM-7}
\]
There is no division by \(G_J(u,r)\). All zero-correlation channels and all repeated-root channels are therefore included literally.

### 2.1. The required switching step by a labelled path

First take every physical field \(h_x\ge0\). Add one ghost vertex \(g\) and coupling \(h_x\) on the edge \(xg\). Its normalized zero-field partition equals \(Z_\Lambda(h)\): the two ghost-spin choices are interchanged by a simultaneous physical spin flip. The physical means are represented by
\(E_h\sigma_u=E_{\widehat J}(\sigma_u\sigma_g)\), and the physical two-point function by \(E_{\widehat J}(\sigma_u\sigma_r)\).

Fix the total current \(N=n^1+n^2\) on this augmented graph. Give the \(N_e\) copies of each edge distinct labels. A red-blue coloring of these copies records which current receives each copy; its common prefactor is
\(\prod_e\widehat J_e^{N_e}/N_e!\).
Summing colorings with a fixed red multiplicity gives precisely
\(w_{\widehat J}(n^1)w_{\widehat J}(n^2)\), because the number of colorings is
\(\prod_e\binom{N_e}{n^1_e}\).

Whenever \(r\) is connected to \(g\) in the support of \(N\), select one path between them by any fixed ordering of the labelled total graph, independent of the colors. Flipping the color of each edge copy on that path toggles the parity of **both** color currents at \(r,g\), preserves all other source parities and is an involution. It maps
\[
 (\partial n^1,\partial n^2)
  =(\{u\}\triangle\{r\},\varnothing)
 \quad\longleftrightarrow\quad
 (\{u\}\triangle\{g\},\{r\}\triangle\{g\}).
\]
Every coloring on the right has an \(r\)-to-\(g\) path in its second current. This proves exactly the switching identity needed for the product of the two means, after summing \(N\). It also covers \(u=r\).

Subtract that product from the two-point current sum. The remaining weight is the sum over
\[
 \partial n^1=\{u\}\triangle\{r\},\qquad
 \partial n^2=\varnothing,\qquad r\not\leftrightarrow g
\]
in their complete union, divided by \(Z_\Lambda(h)^2\). If \(u\ne r\), a current with sources \(\{u,r\}\) has its two sources in the same component, by parity in each component; hence the root component also contains \(u\). If \(u=r\), the marked component is retained by definition.

### 2.2. Factoring the complete root component

On the event just described, let \(C\) be the complete union component of \(r\). Every current edge crossing from \(C\) to its complement, including every ghost edge from \(C\), has count zero. The two currents restricted to \(C\) have exactly the weights and connectivity summed by \(W_{ur}(C)\). On the augmented complement both currents have empty source sets and are unrestricted. Their sum is exactly
\(Z_{\Lambda\setminus C}(h)^2\).
Consequently
\[
 \operatorname{Cov}_{J,h}(\sigma_u,\sigma_r)
 =\frac{\sum_{C\ni u,r}W_{ur}(C)
                     Z_{\Lambda\setminus C}(h)^2}{Z_\Lambda(h)^2}.
                                                               \tag{AM-8}
\]
The normalization in AM-3 is essential; no extra power of two occurs.

This proves AM-8 for nonnegative real fields. Multiply it by \(Z_\Lambda(h)^2\). Both sides are entire functions of the finitely many physical fields. The identity on the positive real orthant extends to the entire numerator identity, by the one-variable identity theorem in successive coordinates. Division is legitimate near zero and at every real field. Substitution of AM-4 and AM-6 proves AM-7. At zero, \(R_C(0)=1\), giving its second assertion.

Thus all field derivatives used next follow from a finite analytic identity with a finite sum over subsets \(C\). No signed current expansion or infinite-volume differentiation is required.

## 3. Exact even-partition identities with a possibly signed highest difference

For an even nonempty list \(B\), write
\[
 D_C(B)=U_\Lambda(B)-U_{\Lambda\setminus C}(B).
                                                               \tag{AM-9}
\]
If any occurrence lies in \(C\), the complement cumulant contains the zero random variable and is zero. This is zero extension, not replacing a retained isolated spin by zero.

For an even list \(L\), let
\[
 {\cal P}_C(L)=
 \sum_{\pi\in{\cal E}(L)}
        2^{|\pi|}\prod_{B\in\pi}D_C(B),\qquad
 {\cal P}_C(\varnothing)=1,                                  \tag{AM-10}
\]
where \({\cal E}(L)\) consists of partitions of the labelled list into nonempty even blocks. This is a finite polynomial identity; individual factors may at this stage have either sign.

Assign each occurrence an independent auxiliary field variable, adding its contribution to the field at its physical site. For an even block \(B\), direct logarithmic differentiation gives
\[
 \partial_B\log R_C(h)^2\big|_{h=0}
 =2\{\kappa_{\Lambda\setminus C}(B)-\kappa_\Lambda(B)\}
 =2(-1)^{|B|/2}D_C(B).
                                                               \tag{AM-11}
\]
Odd derivatives vanish by spin flip. The derivative formula for an exponential is the sum over labelled set partitions. Every surviving partition has total sign
\((-1)^{|L|/2}\), so AM-7 gives the exact identity
\[
 \boxed{\quad
 U_\Lambda(u,r,L)=\sum_C\omega_{ur}(C){\cal P}_C(L).
 \quad}                                                       \tag{AM-12}
\]
For \(L=\varnothing\), the left is \(G(u,r)\). The same formula holds when the derivative list includes either marked site again.

For orientation, on lists of sizes two, four and six the polynomials are
\[
 \begin{split}
 {\cal P}_C(L_2)&=2D_C(L_2),\\
 {\cal P}_C(L_4)&=2D_C(L_4)
       +4\sum_{\text{3 pair partitions}}D_C(B_1)D_C(B_2),\\
 {\cal P}_C(L_6)&=2D_C(L_6)
       +4\sum_{\text{15 }(2,4)\text{ partitions}}D_C(B_1)D_C(B_2)
       +8\sum_{\text{15 pair partitions}}\prod_{\ell=1}^3D_C(B_\ell).
 \end{split}                                                  \tag{AM-13}
\]
These are examples of labelled partitions; physical collisions do not remove any of the listed occurrences or multiplicities.

If one occurrence \(v\) is distinguished in \(L\), every even partition has exactly one block containing it. Hence the following recurrence is exact:
\[
 {\cal P}_C(L)=
 \sum_{\substack{B\subseteq L,\ v\in B\\ |B|\ {\rm even},\ |B|\ge2}}
       2D_C(B)\,{\cal P}_C(L\setminus B).
                                                               \tag{AM-14}
\]
It is this marked block, not a contraction of graph edges, that is used below.

## 4. What lower-order signs and monotonicity imply for deletion

Use the assertions, with their quantifiers over **all** finite nonnegative-coupling graphs:
\[
 S_j:\ U_J(B)\ge0\text{ whenever }|B|=2j,\qquad
 M_j:\ \partial_{J_{uv}}U_J(B)\ge0\text{ for those lists}.
\]

If \(S_j\) and \(M_j\) hold, then
\[
 0\le D_C(B)\le U_\Lambda(B)\qquad(|B|=2j).                    \tag{AM-15}
\]
The upper bound uses only \(S_j\) in the induced complement. For the lower bound, if a pin lies in \(C\), use \(S_j\) in the full graph. Otherwise set all couplings crossing between \(C\) and \(C^c\) to zero. The retained-pin cumulant is then exactly that in the induced complement, since the two spin systems are independent. Restore the crossing couplings along a nonnegative straight path. Its derivative is the nonnegative linear combination prescribed by \(M_j\); finite integration proves the lower bound. Internal couplings within \(C\) may remain unchanged.

If only \(S_j\) is known, the one-sided statement
\[
 D_C(B)\le U_\Lambda(B)                                     \tag{AM-16}
\]
still holds. No lower sign for this difference is implied.

At induction stage \(m\), assume \(S_j\) for \(j\le m\) and \(M_j\) for \(j<m\). Then every deletion difference of order at most \(2m-2\) is nonnegative by AM-15, and every polynomial \({\cal P}_C(L')\) with \(|L'|\le2m-2\) is nonnegative. The order-\(2m\) difference is allowed to remain signed and is used only through AM-16. This order distinction prevents a circular argument.

## 5. The marked-block upper bound and the two averages

Let \(A\) have \(2m\) labelled occurrences, and append two more occurrences \(u,v\). Pick a root occurrence \(r\in A\) and use AM-12 with marked source \(u\), marked root \(r\), and derivative list
\(L=\{v\}\sqcup(A\setminus\{r\})\).
Here \(\sqcup\) means disjoint union of labels, even if their physical sites coincide.

In AM-14 write the block containing \(v\) as
\(B=\{v\}\sqcup S\), where \(S\subseteq A\setminus\{r\}\) has odd size. Its complement has at most \(2m-2\) labels, so its polynomial is nonnegative under the stage-\(m\) hypotheses. Apply the one-sided upper bound AM-16 to the marked block. Multiply by the nonnegative measure \(\omega_{ur}\) and sum. The remaining component sum is exactly another instance of AM-12 with the **same** marked pair and fewer derivative labels. This proves
\[
 \boxed{\quad
 U_\Lambda(u,v,A)
 \le
 2\sum_{\substack{S\subseteq A\setminus\{r\}\\ |S|\ {\rm odd}}}
       U_\Lambda(v,S)\,U_\Lambda(u,A\setminus S).
 \quad}                                                       \tag{AM-17}
\]
Every factor on the right has even positive order at most \(2m\). No sign of \(U_\Lambda(u,v,A)\), and no nonnegativity of the highest difference \(D_C(L)\), was assumed.

Average AM-17 over the \(2m\) root **occurrences** \(r\). For a fixed odd \(S\subseteq A\), precisely \(2m-|S|\) of these roots are excluded from \(S\). Thus
\[
 U_\Lambda(u,v,A)\le
 \sum_{\substack{S\subseteq A\\ |S|\ {\rm odd}}}
 \frac{2m-|S|}{m}\,
       U_\Lambda(v,S)\,U_\Lambda(u,A\setminus S).
                                                               \tag{AM-18}
\]
Next interchange the two extra marked occurrences \(u,v\), apply the same bound, and relabel \(S\) by \(A\setminus S\). Its coefficient in the notation of AM-18 is \(|S|/m\). Taking the arithmetic mean of the two valid scalar upper bounds makes the coefficient exactly one:
\[
 \boxed{\quad
 U_\Lambda(u,v,A)\le {\cal C}_{uv}(A):=
 \sum_{\substack{S\subseteq A\\ |S|\ {\rm odd}}}
       U_\Lambda(v,S)\,U_\Lambda(u,A\setminus S).
 \quad}                                                       \tag{AM-19}
\]
These are finite sums over occurrence subsets. At this stage the right side is nonnegative by the lower-order signs, but only its upper-bound role is needed for coupling monotonicity.

## 6. Exact coupling differentiation and completion of the induction

At any field let \(M_x(h)=E_h\sigma_x\). For distinct \(u,v\),
\[
 \partial_{J_{uv}}\log Z_\Lambda(h)
   =E_h(\sigma_u\sigma_v)
   =\kappa_{2,h}(\sigma_u,\sigma_v)+M_u(h)M_v(h).
\]
Differentiate in the \(2m\) independent labelled field variables of \(A\), then set \(h=0\). Oddness of each \(M_x\) leaves exactly the odd subsets in the product rule. Therefore
\[
 \partial_{J_{uv}}\kappa_J(A)
   =\kappa_J(u,v,A)
    +\sum_{\substack{S\subseteq A\\ |S|\ {\rm odd}}}
           \kappa_J(v,S)\kappa_J(u,A\setminus S).
\]
The signs of the two even orders in each product have product
\((-1)^{m+3}\). Multiplying the whole identity by
\((-1)^{m+1}\) yields the exact signed formula
\[
 \boxed{\quad
 \partial_{J_{uv}}U_J(A)
      ={\cal C}_{uv}(A)-U_J(u,v,A).
 \quad}                                                       \tag{AM-20}
\]
All derivatives commute because the finite partition is analytic and nonzero near each real parameter value under consideration. A missing or zero coupling causes no difficulty.

Combining AM-19 and AM-20 proves \(M_m\). With \(S_m\) already available, Section 4 now supplies every order-\(2m\) deletion sign. Hence all factors in \({\cal P}_C(L)\) for \(|L|=2m\) are nonnegative. AM-12 immediately proves \(S_{m+1}\).

The induction begins at \(m=1\) with \(S_1\), proved by AM-5. There are no earlier monotonicity assumptions; the remaining polynomials in AM-14 are just \({\cal P}_C(\varnothing)=1\). Thus AM-17--20 first prove \(M_1\), then AM-12 proves \(S_2\). Repeating gives \(M_m,S_{m+1}\) for every finite \(m\). This proves AM-2.

This order of proof is
\[
 S_1\ \Longrightarrow\ M_1\ \Longrightarrow\ S_2
 \ \Longrightarrow\ M_2\ \Longrightarrow\ S_3
 \ \Longrightarrow\ \cdots,
\]
with the previously established smaller orders retained at each step. No all-order sign is imported, no derivative is inferred merely by differentiating a pointwise inequality, and no limiting claim about the integer \(m\) is used.

### 6.1. Coincidences, zero edges and a coincident extra pair

Repeated pins are already covered by the labelled auxiliary variables, subset counts and product rule. They need not be separated by introducing extra sites or by a coupling limit.

If the extra occurrences \(u,v\) are at the same physical site, the corresponding cut identity is an equality:
\[
 U_J(u,u,A)={\cal C}_{uu}(A).                                \tag{AM-21}
\]
Indeed a formal factor \(e^{t\sigma_u^2}=e^t\) changes only the partition normalization; all derivatives of positive order in the fields of
\(\partial_t\log Z=1\) vanish. The same product-rule computation as above gives AM-21. This is an algebraic identity, not an introduction of a physical self-interaction or a new model.

The proof never asserts that \(U_J(A)\) vanishes at \(J=0\). For example, at one site the repeated-spin cumulants are
\(\kappa_2=1,\ \kappa_4=-2,\ \kappa_6=16\).
The marked singleton component in AM-6 is indispensable for these cases.

No strict-positivity or strict-monotonicity theorem is asserted. A derivative may vanish, including all directions when the graph consists of one spin.

## 7. Relation to the current Ising 3.3.5 inputs

AM-2 establishes exactly the physical zero-field premises called H4Mon and H6Mon in Development 55, including induced models, missing-edge additions and arbitrary repeated pins. AM-15 now also establishes their deletion versions with zero extension. Higher orders are covered by the same finite argument.

Consequently the **mathematical hypotheses** of the already frozen conditional Development 55 proof are supplied by a separate argument:
\[
 \|\kappa_{8,0}(X_w,s^{\otimes7})\|_{\rm HS}^2
      \le136^2\alpha^4 T_0,\qquad
 T_0=\|\kappa_{4,0}(X_w,s^{\otimes3})\|_{\rm HS}^2,
                                                               \tag{AM-22}
\]
for the original finite full nonnegative source, fixed rates and
\(q_iF_i\le\alpha w_i\). Its original source-cube extension, single-spin sharpness, fixed-real-scale free-box passage and finite initial Gram statement can then be invoked within **that manuscript's exact scope** after this replacement proof is reviewed. They are not rederived by the induction above.

In particular, the old initial Gram conclusion uses the original shared-root measure \(\Pi_0\), original normalization \(T_0\) and the same four-current records:
\[
 E_{\Pi_0}(d_6/g)+60E_{\Pi_0}d_4+240E_{\Pi_0}g^2
       \le136^2\alpha^4.
\]
This remains an initial, finite-model statement. Its proof and all coefficients belong to the frozen Development 55 derivation; this manuscript supplies its previously explicit monotonicity inputs. No historical author draft, pending statement, review vote or source audit is overwritten.

Development 56's self-contained Sylvester sixth-sign proof and its monotonicity-free sharp sixth-energy proof remain valid independent results. Development 57's pure sixth frames are separately authored; their review is not a premise of AM-2. Neither is retroactively counted as a nonauthor review of the present argument.

## 8. What this does not settle

The current result gives no uniform positive-time bound on the complete source-cube eighth energy under the actual Gaussian observation law. In particular, it does not pay the remaining explicit positive-time fee isolated in the separate relative-flow development, nor the original fixed-positive-strength cumulative fourth budget.

All orders of finite zero-field signs and monotonicity do not by themselves sum a time Taylor expansion. The already frozen single-observation endpoint note, B32.3--5, proves that the actual single-observation fourth-budget function has every finite right derivative at zero and nevertheless has a zero Taylor convergence radius. Nothing here changes that exact example.

No original fixed \(c,\Delta_\sigma\), all-real-mesh uniqueness, non-Gaussian macroscopic lower bound, full scalar OS package, separated-point smoothness or special-conformal covariance follows from AM-2 alone. The original joint problem remains OPEN.

## 9. Sources and reconstruction

The original complete root identity is consistent with own RP1--3 and R6-15. Sections 2--3 above independently reconstruct its precise finite form from the elementary current series and a labelled-path switching involution; these identities are included to make the proof inspectable without adopting an unaudited higher-order inequality.

The theorem statements are credited to:

- S. B. Shlosman, *Signs of the Ising model Ursell functions*, Communications in Mathematical Physics 102, 679--686 (1986), DOI [10.1007/BF01221652](https://link.springer.com/article/10.1007/BF01221652).
- F. Camia, J. Jiang and C. M. Newman, *Monotonicity of Ursell functions in the Ising model*, [arXiv:2207.12247v2](https://arxiv.org/html/2207.12247v2), version 7 March 2023, Theorem 1.

This task newly read the official Shlosman abstract and publication metadata, and the CJN v2 model, cumulant definitions, Theorem 1 and introductory current definitions. It did not obtain the full Shlosman proof: the publisher page is a preview, and the attempted public archive route did not expose the paper. The all-order proof above does not rely on that inaccessible text. The full precise read scopes, unsuccessful retrievals and frozen local input identities are recorded separately.

The new argument does not use the audited CJN restricted coefficient or graph-contraction assertions. Their Development 55 examples and their conclusion that they are not counterexamples to Theorem 1 remain separate frozen results. No comprehensive literature-novelty claim or claim to repair the whole printed paper is made.

Every mathematical step, occurrence count, path-coloring argument and induction was derived and checked by hand. Code was used only for text, UTF-8, JSON, paths and cryptographic/Git integrity. No mathematical program, symbolic computation, enumeration program, simulation or numerical test was run.

