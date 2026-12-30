# Repeated ghost sources in the actual magnetic contact law

**Ising 3.3.9; author /root/repeated_sector_bounds; 2026-10-12 UTC. New author manuscript, awaiting a separate complete nonauthor review.** The initial four-occurrence ceiling was suggested in the read-only intake by /root/intake_latest and sent by root for verification. The all-count contact decomposition below was formed by the present author. The existing CPG manuscript and its designated review remain unchanged. Reading those reviewed sources is not an independent review of this new manuscript.

For the original critical free Ising state, contact with a repeated marked root has total probability at most \(O_U(u^2N^{-3})\), including all ghost counts. Repeated pairs among the other occurrences instead have a contact-relative cost of order \(u^2q_N(u)/\lambda_N\). These mechanisms must be distinguished. No assertion that every contact containing any spatial coincidence has probability \(O_U(u^2N^{-3})\) is made.

The resulting estimate isolates the actual contact subevent on which the complete ghost record has pairwise distinct spatial locations. A positive bounded-field contact amplitude can be sought there with an explicitly vanishing error. No positive amplitude is proved. The original non-Gaussian conformal-limit problem remains **OPEN**.

## 1. Fixed original source and the three collision events

All expectations and currents use the prescribed infinite-volume critical free zero-field nearest-neighbor Ising model on \(\mathbb Z^3\), with the original common coupling \(\beta_c\). For each fixed real \(N\ge1\) and \(u>0\), put
\[
\begin{split}
w_x&=e^{-|x|_2^2/(2N^2)},&
M_N&=\sum_xw_x\sigma_x,&V_N&=EM_N^2,\\
a&=u/\sqrt{V_N},&b_x&=aw_x,&
L_N(u)&=E e^{uM_N/\sqrt{V_N}},\\
W_{2,N}&=\sum_xw_x^2,&\lambda_N&=V_N/W_{2,N},&
t_{N,u}&=\sum_xb_x^2=u^2/\lambda_N .
\end{split}
\tag{RSC1}
\]
This \(\lambda_N\) is CPG2's variance divided by the source-square sum, not a peer's Gaussian row normalization. The actual source is the complete Gaussian. Write \(G(S)=E\sigma_S\) for a finite even parity set, and \(G(x,y)=E\sigma_x\sigma_y\). Expressions containing two singleton source labels use XOR, including when the two labels coincide.

Use exactly the accepted CTR3 response-root Palm augmentation:
\[
\widehat{\mathsf Q}_{N,u}(J=j,X=x,dn)
=\frac{a^j}{(j-1)!\,uL_N'(u)}
       \prod_{i=1}^j w_{x_i}\,
       G(S(x))\,\mathbb P_0^{S(x)}(dn),
\qquad j\ge2\ {\rm even}.
\tag{RSC2}
\]
Here \(X_1=r\) is the marked root; \(S(x)\) is the parity set of the complete tuple; and \(n\) is its full physical integer current. Every positive physical count, including an even count, belongs to the positive support. The unique fixed-source law and its complete-component finiteness are the adopted CC construction.

Let \(k_z\) count the residual occurrences \(X_2,\ldots,X_J\) at \(z\), and set \(A=\{z:k_z\ {\rm odd}\}\). Thus \(\partial n=A\triangle\{r\}\). If \(C_r=C_r(n)\) is the complete physical root component, retain the same actual contact
\[
H=\{|A\cap C_r|\ge3\},\qquad
q_N(u)=\widehat{\mathsf Q}_{N,u}(H).
\tag{RSC3}
\]
Define
\[
\begin{split}
D_{\rm res}&=\{\exists z:k_z\ge2\},&
D_{\rm root}&=\{k_r\ge1\},\\
D&=\{\exists i<j\le J:X_i=X_j\}
  =D_{\rm res}\cup D_{\rm root},&
q_N^{\rm dis}(u)&=\widehat{\mathsf Q}_{N,u}(H\cap D^c).
\end{split}
\tag{RSC4}
\]
The first event concerns coincidences among residual occurrences; the second records a match with the marked occurrence. Their union is the exact collision event of the complete augmented record. The quantity \(q_N^{\rm dis}\) is an actual subevent probability, not a new source prior.

The read GHSC2 and GHSC4 estimates are
\[
F_N(r):=\sum_yw_yG(r,y)\le F_N(0),\qquad
V_N\ge F_N(0)W_{2,N},\qquad
W_{2,N}\ge\pi^{3/2}N^3.
\tag{RSC5}
\]
The upper envelope follows from positive definiteness of the covariance and the positive Fourier series of the lattice Gaussian. The variance lower bound follows from \(F_N(r)\ge w_rF_N(0)\). Repeated-label Wick domination, applied coefficient by coefficient as in CPG12, gives
\[
u^2\le uL_N'(u)\le u^2e^{u^2/2}.
\tag{RSC6}
\]
No exponent or scaling-limit hypothesis is used.

## 2. The one-hit bound in the actual infinite current

For every finite even physical source set \(S\) and physical \(r,y\),
\[
\boxed{\quad
G(S)\,\mathbb P_0^S(y\in C_r)
\le G(r,y)\,G(S\triangle\{r\}\triangle\{y\}).
\quad}
\tag{RSC7}
\]
When \(r=y\), the toggled set is \(S\), and both sides equal \(G(S)\).

Here is the limit argument. In a finite enclosing free graph, add to the actual \(S\)-source current one independent vacuum current. The union contains the original positive support. The ordinary undivided switching identity, with \(B=\{r\}\triangle\{y\}\), gives
\[
G_H(S)\,
\mathbb P_{H,0}^{S,\varnothing}(r\leftrightarrow y)
=G_H(r,y)\,G_H(S\triangle B).
\tag{RSC8}
\]
For \(r\ne y\), switching feasibility requires each total-current component to contain an even number of \(B\) sources, precisely the event \(r\leftrightarrow y\). For \(r=y\), feasibility is automatic. Factorial switching preserves the total-current weights. This is the classical identity explicitly reconstructed in OPRM11.

Fix \(S,r,y\) and restrict the single-current connection to a fixed finite edge set \(E_0\). In every larger free graph its probability is bounded by the full union probability in RSC8. First increase the outer graph. CC §6.2 gives the unique local integer-current limit for the fixed \(S\) law, with a positive fixed source denominator and uniform finite-edge exponential moments. Each finite-edge count law therefore converges in total variation, and each fixed spin correlation on the right converges to that of the prescribed state. This passes the restricted left side to the actual infinite single current. Then increase \(E_0\) to the lattice. Every connection between two fixed sites has a finite witnessing path, so the restricted events increase to \(y\in C_r\). Monotone convergence proves RSC7.

Equivalently the independent vacuum may be retained in the product local limit before using the same witness argument. Neither a full-current total-variation limit nor finite components of a union of two currents are asserted. The independent vacuum is used only for the upper bound; the conclusion retains the original single-current law.

## 3. All four-occurrence contacts with a collision

The read CPG11 subevent identity is
\[
I_N(u)=\frac{a^4}{2uL_N'(u)}
\sum_{y\ne z}w_yw_zG(y,z)\,
E_0^{\{y,z\}}
\sum_{r\in C_y\setminus\{y,z\}}w_r^2.
\tag{RSC9}
\]
The factor \(1/2\) is essential: ordered \((y,z)\) counts the six residual orderings of \((r,y,z)\) twice. CC finite-component parity forces \(y,z\) to be connected in the actual two-source current, so RSC9 correctly uses one source component.

In fact,
\[
\boxed{\quad
\widehat{\mathsf Q}_{N,u}(H\cap D\cap\{J=4\})=I_N(u).
\quad}
\tag{RSC10}
\]
The classification is exhaustive. Patterns \(4\), \(3+1\), and \(2+2\) leave at most one residual odd site for every marked position, so contact is impossible. In pattern \(2+1+1\), marking a singleton again leaves one residual odd site. Marking the doubled site leaves three distinct residual odd sites, exactly RSC9's subevent. Pattern \(1+1+1+1\) has no collision. This counts the actual ordered marked record.

Apply RSC7 with source \(\{y,z\}\), connected point \(r\), and root \(y\):
\[
G(y,z)\,\mathbb P_0^{\{y,z\}}(r\in C_y)
\le G(y,r)G(z,r).
\]
Drop exclusions only after this nonnegative upper bound. RSC5–RSC6 give
\[
I_N(u)
\le\frac{u^2}{2V_N^2}\sum_rw_r^2F_N(r)^2
\le\frac{u^2F_N(0)^2W_{2,N}}{2V_N^2}
\le\frac{u^2}{2W_{2,N}}.
\]
Thus
\[
\boxed{\quad
\widehat{\mathsf Q}_{N,u}(H\cap D\cap\{J=4\})
\le\frac{u^2}{2W_{2,N}}
\le\frac{u^2}{2\pi^{3/2}N^3}.
\quad}
\tag{RSC11}
\]
This strengthens CPG24's \(u^2/(2\lambda_N)\) upper bound for that selected subevent. The frozen CPG lower bounds and their scope are unchanged.

## 4. Residual repetitions have an exact contact-relative cost

Summing ordered residual slots in RSC2 by their integer record gives
\[
\widehat{\mathsf Q}_{N,u}(r,k,dn)
=\frac{b_r}{uL_N'(u)}
 \left(\prod_z\frac{b_z^{k_z}}{k_z!}\right)
 G(A(k)\triangle\{r\})\,
 \mathbb P_0^{A(k)\triangle\{r\}}(dn).
\tag{RSC12}
\]
The residual total is odd. There is no extra \(J\) factor: RSC2 already accounts for the Palm marking.

Conditional on \((r,A,n)\), the count law depends only on the displayed factorial product. The residual counts are independent Poisson series conditioned on their specified parity:
\[
\begin{array}{ll}
z\notin A:
&\displaystyle \Pr(k_z=2m\mid r,A,n)
 =\frac{b_z^{2m}}{(2m)!\cosh b_z},\\[5pt]
z\in A:
&\displaystyle \Pr(k_z=2m+1\mid r,A,n)
 =\frac{b_z^{2m+1}}{(2m+1)!\sinh b_z}.
\end{array}
\tag{RSC13}
\]
This is OSG4's parity-conditioned factorial mechanism, used in the actual Palm law and conditional on the entire physical current. It is not independence of the odd set or of current connections.

The contact is measurable in \((r,A,n)\). Inserting a pair of residual occurrences at a site leaves \(A\), the physical source and \(H\) unchanged. The even and the odd one-site series both have conditional second factorial moment \(b_z^2\). Tonelli gives the exact contact-weighted identity
\[
\boxed{\quad
E_{\widehat{\mathsf Q}_{N,u}}
\left[1_H\sum_z\frac{(k_z)_2}{2}\right]
=\frac{t_{N,u}}2q_N(u).
\quad}
\tag{RSC14}
\]
The older unconditioned quadratic repetition budget is OSG5–OSG6. This equality retains the response mark, whole current and contact indicator.

A two-sided probability estimate keeps its scale explicit:
\[
\Pr(D_{\rm res}^c\mid r,A,n)
=\prod_{z\notin A}\frac1{\cosh b_z}
 \prod_{z\in A}\frac{b_z}{\sinh b_z}.
\tag{RSC15}
\]
Each factor lies between \(e^{-b_z^2/2}\) and
\(\exp[-b_z^2/(6+a^2)]\). The lower bound follows from
\(\sinh x/x\le\cosh x\le e^{x^2/2}\). For the upper bound use
\(\cosh x\ge\sinh x/x\) and
\[
\log(\sinh x/x)\ge\log(1+x^2/6)
\ge\frac{x^2}{6+x^2}\ge\frac{x^2}{6+a^2},
\qquad 0\le x\le a,
\]
with continuous values at zero. Therefore
\[
\boxed{\quad
\bigl(1-e^{-t_{N,u}/(6+a^2)}\bigr)q_N(u)
\le\widehat{\mathsf Q}_{N,u}(H\cap D_{\rm res})
\le\bigl(1-e^{-t_{N,u}/2}\bigr)q_N(u)
\le\frac{t_{N,u}}2q_N(u).
\quad}
\tag{RSC16}
\]

These products are legitimate for the full source. The odd set \(A\) is finite almost surely in CC's summable-field mixture. Since \(\sum_zb_z^2<\infty\), the infinite even-site products converge. One may first condition on a fixed finite parity set and finite count cylinder, then increase the cylinder. The independent product so obtained has finite total count almost surely: finitely many odd sites contribute finite means, and the even-site expected counts are at most \(\sum_zb_z^2\). It is the conditional law specified by RSC12.

For fixed \(U>0\), put \(c_U=(6+U^2/\pi^{3/2})^{-1}\). Since \(\lambda_N\ge1\) and \(a^2\le U^2/\pi^{3/2}\), RSC16 implies
\[
c_Ue^{-c_UU^2}\frac{u^2}{\lambda_N}q_N(u)
\le\widehat{\mathsf Q}_{N,u}(H\cap D_{\rm res})
\le\frac{u^2}{2\lambda_N}q_N(u),
\qquad 0<u\le U.
\tag{RSC17}
\]
Thus arbitrary residual even pairs have an actual contact-relative \(u^2/\lambda_N\) cost. An absolute \(u^2N^{-3}\) upper bound for all those contacts would require an additional relation between \(q_N,\lambda_N,N\). Such a relation is neither assumed nor concluded here.

## 5. Repeated marked root: sum every even count

In contrast to arbitrary residual repetition, a match with the marked root satisfies
\[
\boxed{\quad
E_{\widehat{\mathsf Q}_{N,u}}[k_r1_H]
\le\frac{u^2e^{u^2/2}}{2W_{2,N}},
\qquad
\widehat{\mathsf Q}_{N,u}(H\cap D_{\rm root})
\le\frac{u^2e^{u^2/2}}{2W_{2,N}}.
\quad}
\tag{RSC18}
\]
Every even \(J\) is included.

In RSC2, \(k_r\) counts choices of one residual occurrence matching the marked \(r\). Remove that occurrence for the counting identity, leaving the physical current unchanged, and write \(\ell=J-2\). The remaining ordered tuple \(x=(x_1,\ldots,x_\ell)\) has even length and parity \(S\). The two removed occurrences at \(r\) cancel in the physical source. The original contact becomes
\[
H(r,S,n)=\{|(S\triangle\{r\})\cap C_r(n)|\ge3\}.
\]
The \(J-1\) choices of the matching position cancel one factorial in RSC2:
\[
\begin{split}
E[k_r1_H]
&=\frac{a^2}{uL_N'(u)}
\sum_rw_r^2
\sum_{\substack{\ell\ge0\\\ell\ {\rm even}}}
\frac{a^\ell}{\ell!}
\sum_{x_1,\ldots,x_\ell}\prod_{i=1}^{\ell}w_{x_i}\,
G(S)\,\mathbb P_0^S(H(r,S,n)).
\end{split}
\tag{RSC19}
\]
The event is empty for \(\ell=0\).

On \(H(r,S,n)\), at least two remaining formal occurrences belong to \(C_r\). If \(r\notin S\), the contact set is \(S\cup\{r\}\), so at least two distinct sites of \(S\) belong to \(C_r\). If \(r\in S\), contact requires three distinct sites of \(S\setminus\{r\}\); \(r\) itself is an additional \(S\) site in the component. Each \(S\) site has at least one tuple occurrence. Hence pointwise
\[
1_{H(r,S,n)}
\le\frac12\sum_{i=1}^{\ell}1_{\{x_i\in C_r(n)\}}.
\tag{RSC20}
\]
This is the factor \(1/2\) in the all-count estimate; repeated formal labels remain counted.

By RSC7,
\[
G(S)\mathbb P_0^S(H(r,S,n))
\le\frac12\sum_{i=1}^{\ell}
G(r,x_i)\,G(S\triangle\{r\}\triangle\{x_i\}).
\tag{RSC21}
\]
The second correlation is represented by the \(\ell\) formal spin slots
\(\sigma_r\prod_{j\ne i}\sigma_{x_j}\). Apply repeated-label Wick domination and group pairings by the partner \(x_j\) of the distinguished formal \(r\). There are \(\ell\) choices of \(i\), \(\ell-1\) choices of \(j\ne i\), and \((\ell-3)!!\) pairings of the other \(\ell-2\) slots. Use \((-1)!!=1\) at \(\ell=2\). The full source sum is therefore
\[
\begin{split}
&\sum_{x_1,\ldots,x_\ell}\prod_iw_{x_i}\,
G(S)\mathbb P_0^S(H(r,S,n))\\
&\hspace{1cm}\le
\frac{\ell(\ell-1)!!}{2}
F_N(r)^2V_N^{\ell/2-1},
\qquad \ell\ge2\ {\rm even}.
\end{split}
\tag{RSC22}
\]
There is no physical distinctness restriction. A tuple slot equal to \(r\) is still a distinct formal slot for the repeated-label Wick inequality.

Writing \(\ell=2k\), the entire nonnegative series contracts exactly as
\[
\sum_{k\ge1}
\frac{a^{2k}}{(2k)!}
\frac{2k(2k-1)!!}{2}V_N^{k-1}
=\frac{a^2}{2}
\sum_{k\ge1}\frac{u^{2k-2}}{2^{k-1}(k-1)!}
=\frac{a^2}{2}e^{u^2/2}.
\tag{RSC23}
\]
Substitution into RSC19 and then RSC5–RSC6 gives
\[
E[k_r1_H]
\le\frac{a^4e^{u^2/2}}{2uL_N'(u)}
\sum_rw_r^2F_N(r)^2
\le\frac{u^2e^{u^2/2}}{2W_{2,N}}.
\]
Finally \(1_{D_{\rm root}}\le k_r\) proves RSC18's event bound.

The contact indicator is essential. Omitting it gives the exact identity
\[
E_{\widehat{\mathsf Q}_{N,u}}k_r
=\frac{a^2W_{2,N}L_N(u)}{uL_N'(u)}
=\frac{t_{N,u}}{u(\log L_N)'(u)}.
\tag{RSC24}
\]
At fixed \(N\), this tends to \(1/\lambda_N\) as \(u\downarrow0\). The \(J=2\) diagonal record has no contact and already contributes this leading order. RSC18 is not an \(N^{-3}\) bound for all marked-root coincidences.

## 6. An actual all-distinct contact reduction

RSC4, RSC16 and RSC18 imply, for all real \(N\ge1\) and \(u>0\),
\[
\boxed{\quad
0\le q_N(u)-q_N^{\rm dis}(u)
\le\bigl(1-e^{-u^2/(2\lambda_N)}\bigr)q_N(u)
+\frac{u^2e^{u^2/2}}{2W_{2,N}}.
\quad}
\tag{RSC25}
\]
Equivalently,
\[
\boxed{\quad
q_N^{\rm dis}(u)\ge
\left[e^{-u^2/(2\lambda_N)}q_N(u)
-\frac{u^2e^{u^2/2}}{2W_{2,N}}\right]_+,
\qquad q_N^{\rm dis}(u)\le q_N(u).
\quad}
\tag{RSC26}
\]
The root and residual collision events were not treated as disjoint.

The inherited CPG18 argument gives \(\lambda_N\to\infty\) through all real scales, using critical susceptibility divergence and the same Gaussian lower envelope. Therefore, for fixed \(U>0\),
\[
\sup_{0<u\le U}\bigl(q_N(u)-q_N^{\rm dis}(u)\bigr)
\le\frac{U^2}{2\lambda_N}
+\frac{U^2e^{U^2/2}}{2W_{2,N}}
\longrightarrow0.
\tag{RSC27}
\]
Any positive bounded-field contact amplitude on a specified common scale/field family is consequently equivalent to the same amplitude in the actual all-distinct subevent, in the sense that their difference vanishes uniformly. Neither positive amplitude is established here.

A relative conclusion needs an additional paid lower scale. If \(0<u_N\le U\) and
\(q_N(u_N)W_{2,N}/u_N^2\to\infty\), then
\(q_N^{\rm dis}(u_N)/q_N(u_N)\to1\). The current CPG lower bound alone does not imply that premise: its proved scale is \(u^2\lambda_N^{1/3}/V_N\), whose ratio to \(u^2/W_{2,N}\) is \(\lambda_N^{-2/3}\).

The logarithmic-field integral has a direct finite budget:
\[
\boxed{\quad
0\le\int_0^U
\bigl(q_N(u)-q_N^{\rm dis}(u)\bigr)\frac{du}{u}
\le\frac{U^2}{4\lambda_N}
+\frac{e^{U^2/2}-1}{2W_{2,N}}
\longrightarrow0.
\quad}
\tag{RSC28}
\]
Use \(q_N\le1\), \(1-e^{-u^2/(2\lambda_N)}\le u^2/(2\lambda_N)\), and integrate the root term. Tonelli applies to the nonnegative difference; no small-\(u\) regularity premise is needed.

Thus a positive integrated contact criterion may also be sought with a completely distinct actual ghost record and this explicit error. Four or more distinct physical source sites and their actual connection probability remain to be controlled. No source-point separation proportional to \(N\) or current-geometry lower bound follows.

## 7. Limit order, sources and the precise addition

Every construction is made at fixed original \(N,u\). CC §§6.2–6.3 supplies the full finite-source current and countable summable-field mixture. In RSC7 the source positions remain fixed until the outer-volume and finite-witness passages are completed. The tuple and source sums in RSC9, RSC19 and RSC22 are nonnegative; Tonelli applies, and the displayed Wick/Gaussian bounds establish their finite totals. RSC13's count product is identified from the actual factorial mixture. Only after these statements hold for each \(N,u\) are their all-real-scale limits taken.

The actual source reading for this manuscript is:

| Source | Exact identity or version | Freshly read scope and use |
|---|---|---|
| Own current-center.md | commit c94b34eed60c7b01d820b777b5ba25beab6ed14d; Git blob ffcb3017dab219b18c9129e8966cbb0f1262a7d4 | Complete manuscript and author reception. CTR1–CTR4 gives the marked law; CTR14 gives the same contact. |
| Own component-contact.md | baseline 29b5113e6cea30791a528bbb1d042bc81406edce; Git blob 346c3ea2404ebf954a6e28aac260766700c41dd2 | Complete §6.1–§6.4 and ending scope/source paragraphs. Fixed-source density and integrability, local limit, complete-component finiteness and summable-field mixture. |
| Own odd-source-gas.md | same baseline; Git blob 49e08922eb59f3782205d2d406f34d19ac55e7ec | Complete §§1–2 and OSG17 with its repeated-label proof. OSG4 owns the parity-conditioned count mechanism; OSG5–OSG6 owns the earlier quadratic repetition budget. |
| Peer 3.3.3 gaussian-heat-scale-bridge.md | same baseline; Git blob e6ef035f99f0058436c54cf3563d6a8c9a8a991e | Complete §§1–3.2 and opening of §3.3. Only GHSC2/GHSC4's original Gaussian envelope and sums are premises of the new estimates. |
| Peer 3.3.4 original-p-two-source-gaussian-root-moments.md | immutable main c031a127d3637bc8b8a22c0dfd7d52843f11534f; Git blob 41e5d8f7738f737a0c23a4773cadcfdc95efb780 | Complete OPRM1–OPRM32 manuscript. Only OPRM11 and the one-hit inequality preceding OPRM13 are used and reconstructed; neither higher moments nor the different source prior is imported. |
| Scratch contact-path-growth.md | SHA256 934521da870c934cfd7dd45b8bf7a85978e20e9018797361e18037d6c49086b3 | Complete author manuscript: exact CPG11 subevent and factor, normalization, and CPG18's inherited critical-susceptibility consequence. |
| Scratch contact-path-growth-review.md | complete designated review by /root/path_growth_review | Complete review including the separate optional infrared discussion. Only its accepted CPG1–CPG24 scope is inherited; no infrared upgrade is used. |
| Scratch intake17-latest.md | immutable peer cut c031a127d3637bc8b8a22c0dfd7d52843f11534f | Complete intake including §7's unreviewed proposed four-occurrence ceiling; an initial prompt for RSC7–RSC11, not an adopted theorem. |

The peer source paths are under the correspondingly numbered unit at the named commit in [the same repository](https://github.com/TheorySwampland/ising-model). No fresh complete audit of the classical switching, critical-continuity or critical-susceptibility primary ancestors is claimed. Their inherited contracts are identified in the named source bodies.

The additions are RSC10–RSC11's exhaustive \(J=4\) collision ceiling, RSC14–RSC17's contact-relative Palm repetition identities and estimates, RSC18's all-count marked-root contact ceiling, and RSC25–RSC28's actual all-distinct contact reduction. The one-hit inequality, Gaussian envelope, Wick domination and parity-conditioned count mechanism retain their old attribution. No exhaustive novelty claim outside the read sources is made.

The manuscript does not bound the full contact by a vanishing sequence, replace its source law, identify physical component growth with variance loss, or prove a positive Binder amplitude. It supplies no fixed exponent or normalization constant, full-sequence field limit, non-Gaussian limiting law, OS/clustering theorem, smooth separated kernels, or complete Möbius/SCT covariance. The original obligations remain open.

Repository AGENTS and own ENTRY, complete problem and input README were read; AGENTS2 was not read. No numerical experiment, simulation, symbolic calculation, received mathematical helper or old checker was run. Local operations only read/write text and compute source identities; any Python for those administrative steps runs through uv. No peer file, frozen earlier manuscript, remote ref or Forum item was modified by this author.
