# P29: censoring the first high matched-source likelihood in the original NS experiment

Unit: Ising 3.3.1. Research date: 2026-10-09 UTC. Main continuation and first-high-matched-likelihood construction: p26_native; root's stopped-measure reconstruction, entropy composition and cutoff contributions are credited in Section 9. Complete author-stage scratch manuscript. P28 freezes, canonical files and all peer files remain unchanged.

The P28 HG input below is the exact 534-LF author freeze. Its independent review and publication were still being completed when this derivation began; the independent reviewer has since reported PASS for that full HG freeze and for the full VQ freeze. This author-stage derivation does not assert a P28 publication receipt; formal adoption of this manuscript must follow adoption of those exact inputs or verified replacements. Their reviews do not cover the new MC proof.

The new result changes only how much of the **same original NS record is observed**. It stops before the first matched-source query whose second-colour likelihood exceeds a fixed number M>1. The first-colour source measure of this stopping event is O(delta), by a proper stopped-likelihood identity and the already proved second-colour total-variation payment. Almost all of the original successful response therefore survives this observation stop. Its initial four-mark density keeps the original IP-H Lp estimate, and its newly proved conditional-history entropy lower bound still has the necessary logarithmic size. Every retained matched query now has bounded likelihood. Together with HG and VQ this pays a larger union of actual short-detour sectors by O(1), while leaving a specified nonnegative remainder. It does not discard the KL of a rare event or upper-bound the full remaining information.

## 1. The unchanged four-mark experiment and its two source measures

At each fixed real Gaussian radius R use the original critical free nearest-neighbour state on the cubic lattice, with
\[
 w_R(z)=e^{-|z|^2/(2R^2)},\qquad
 V=\sum_{x,y}w_xw_yG_{xy},\qquad
 \pi(x,y)=w_xw_yG_{xy}/V.
 \tag{MC1}
\]
All ordered labels, including repeated ones, are retained. Only source boundaries use symmetric differences. The original law P first samples U=(a,b,x,y) with law P_U=pi tensor pi. Given U it samples the original independent sourced-plus-vacuum currents with boundaries (a triangle b, empty), and follows the ordinary simultaneous NS query rule. Equivalently P is the original generating-pair law mu together with its independent target pair pi. No generating marks, target prior, coupling, source coefficient or current law is changed by the construction below.

Write H_k for the actual graph remaining after k ordinary queries, S_{j,k} for its two feasible nominal residual boundaries, e_k for the next predictable query edge and tau for ordinary completion. Let T be the existing IH stop immediately before the first query whose deletion would separate x from y, or at ordinary completion. E denotes the first alternative. The separating answer is not observed. The terminal type is known at T from the graph and the already determined next query; E is not revealed initially. Let F_k include U and the absorbed prefix up to k wedge T. Denote the conditional terminal-prefix law by K^u.

For j=1,2 put
\[
 r_{j,k}=\frac{g_{H_k}(S_{j,k}\triangle x\triangle y)}
                   {g_{H_k}(S_{j,k})},\qquad
 R_{1,k}=r_{1,k}/G_{xy},\qquad L_{2,k}=r_{2,k}/G_{xy}.
 \tag{MC2}
\]
These ratios are evaluated only on retained feasible prefixes, with absorption at T. Their source normalizers are positive. Initially r_{2,0}=G_{xy}, while
\[
 r_{1,0}=G_{a\triangle b\triangle x\triangle y}/G_{ab}.
\]

IH and HG provide proper fixed-tuple changed-source terminal laws, respectively from the actual source pairs (ab triangle xy, empty) and (ab,xy), driven by the same nominal original query rule and stopped at T. Their terminal densities relative to K^u are r_{1,T}/r_{1,0} and L_{2,T}. KS pays total mass and almost sure finite lifetime for both laws. In particular these are uniformly integrable stopped likelihoods, not merely nonnegative local martingales.

Define the initial finite measure and its mass by
\[
 \Gamma(du)=\frac{r_{1,0}}{G_{xy}}P_U(du),\qquad
 c=\Gamma(1)=3-2\delta,
 \qquad
 \delta=\frac{3V^2-\langle M_w^4\rangle}{2V^2}.
 \tag{MC3}
\]
Let N_1 be the corresponding first-colour finite marked-prefix measure and let P_2 be the second-colour probability. Their densities on the full T-observation are
\[
 \frac{dN_1}{dP}=R_{1,T},\qquad
 \frac{dP_2}{dP}=L_{2,T},\qquad N_1(1)=c,\quad P_2(1)=1.
 \tag{MC4}
\]
N_1 has mark marginal Gamma; P_2 has the unchanged P_U. They are not assigned the same normalization.

The original NS loss and response identities are
\[
 l=E_\mu[1-V_{H_\tau}(w)/V]\le\delta,\qquad
 P(E)\le l,\qquad
 m=N_1(E)=2-2\delta+l.
 \tag{MC5}
\]
For m>0 the original first-colour response is Q=N_1 restricted to E, divided by m. HG proves, in the sup-event convention,
\[
 d_{\rm TV}(P_2,P)\le l,
 \qquad
 E_P\sum_{k<T}\sqrt{L_{2,k}}\,h_{2,k}^2\le2l,
 \tag{MC6}
\]
where h_{2,k}^2 is the local Bernoulli squared Hellinger distance between the original and the unconditioned second-colour changed kernels. These estimates hold before imposing the IP-H envelope.

## 2. A predictable matched-source condition and the new observation stop

Only nonbridge queries have positive local first-colour KL. On such a prefix let C_k be the component containing e_k. Define the predictable indicator M_k(x,y) to be one when either of these actual certificates holds:

- Both targets lie in C_k and S_{1,k} cap C_k = S_{2,k} cap C_k.
- There is a genuine one-vertex factorization C_k=H_0 union H_1, with connected sides intersecting only at z and no other cross-side edge, with e_k and both targets in H_0, and with the two projected residual boundaries on H_0 equal.

Set M_k=0 on bridge queries, at completion and after absorption. The projected boundary in the second condition is
\[
 S_j^0=(S_{j,k}\cap(V(H_0)\setminus\{z\}))
       \mathbin{\triangle}
       \bigl(\{z\}\text{ if }|S_{j,k}\cap(V(H_0)\setminus\{z\})|
                         \text{ is odd, else }\varnothing\bigr).
 \tag{MC7}
\]
It may be nonempty. Original source membership at z is not copied to both sides. The first condition is included by taking H_0=C_k and H_1={z}. The indicator counts a qualifying query/target pair once, irrespective of the number of certificates. All quantities are functions of the actual current prefix. For a fixed z the locally finite graph has only finitely many components after its removal within C_k; a fixed enumeration of z and their partitions suffices to specify certificates measurably. No future event or artificial extra deletion is used.

By HG20–20a, these conditions imply the exact equalities
\[
 r_{1,k}=r_{2,k},\qquad p_{1,k}=p_{2,k},\qquad
 \widehat p_{1,k}=\widehat p_{2,k}.
 \tag{MC8}
\]
For completeness, component factorization cancels every unaffected source normalizer in the first case. In the second, articulation factorization allocates boundary by MC7 separately in the two colours. Toggling x,y changes only the H_0 projected source by x triangle y; the H_1 factor cancels from each ratio. Equality of the H_0 projected boundaries then makes both original and changed query laws equal. A target equal to z is covered by symmetric difference. No equality of the other-side sources is required.

Fix a deterministic M>1. With inf empty = infinity set
\[
 \sigma=\inf\{k<T:M_k(x,y)=1,\ L_{2,k}>M\},\qquad
 S=T\wedge\sigma,\qquad B=\{\sigma<T\}.
 \tag{MC9}
\]
The original T stopping test is performed before the new test: on a prefix already terminating at T no query is censored. If the new test succeeds, the observation stops before answering e_sigma. S is a stopping time for the observed original prefix; on B its terminal type is censoring, and otherwise it has the original T terminal type. The censored success event
\[
                         E'=E\cap B^c
 \tag{MC10}
\]
is measurable on the S-observation. On a censored record it is declared false without revealing whether the unobserved original continuation would eventually belong to E. On a noncensored record it is the ordinary terminal success flag. Thus no final E flag has been inserted into the initial or intermediate filtration.

This stops an observation of the same currents and same mu record. It neither restarts the sources nor samples currents conditional on avoiding B. Denote its original law by P^S, its fixed-tuple law by K^{u,S}, and the pushforwards of N_1 and P_2 by N_1^S and P_2^S. Since S<=T, all are finite-terminal observations under their respective laws.

## 3. A true source-mass bound for the first high matched likelihood

The proper likelihood identities in MC4 imply, by restriction to the stopped sigma-field,
\[
 \frac{dN_1^S}{dP^S}=R_{1,S},\qquad
 \frac{dP_2^S}{dP^S}=L_{2,S}.
 \tag{MC11}
\]
Indeed for each tuple the terminal densities are integrable and the densities at S are their conditional expectations. Equivalently sum the already valid finite-prefix identities over the countable terminal atoms of S. Under the first law the conditional density is r_{1,S}/r_{1,0}, which is multiplied by dGamma/dP_U=r_{1,0}/G_xy; this is why its joint density is exactly R_{1,S}. No optional-stopping conclusion based only on a local martingale is used.

On B one has S=sigma, L_{2,S}>M and R_{1,S}=L_{2,S} by MC8. Therefore
\[
 P_2^S(B)=E_P[L_{2,S};B]\ge M P^S(B),
 \qquad
 N_1^S(B)=P_2^S(B).
 \tag{MC12}
\]
Total variation decreases under the observation map, so MC6 also gives
\(P_2^S(B)-P^S(B)\le l\). If q=P_2^S(B), MC12 gives P^S(B)<=q/M. Thus
\[
 \boxed{\quad
 N_1^S(B)=P_2^S(B)\le a_M l,\qquad
 P^S(B)\le\frac{l}{M-1},\qquad
 a_M=\frac{M}{M-1}.
 \quad}
 \tag{MC13}
\]
The important estimate is for the entire first-colour finite measure of the censoring event, not just its original probability or its eventual successful part. It uses equality of the two source densities at this predictable stop; generic small P-probability would not give it.

Let
\[
 m'=N_1^S(E')=N_1(E\cap B^c).
\]
Since N_1(E cap B)<=N_1^S(B),
\[
 m-a_Ml\le m'\le m,
 \qquad
 Q(B)\le\frac{a_Ml}{m}\quad(m>0).
 \tag{MC14}
\]
In particular
\[
 m'\ge2-2\delta-\frac{l}{M-1}
       \ge2-\left(2+\frac1{M-1}\right)\delta.
 \tag{MC15}
\]
For M=2, m'>=2-3delta, so delta<2/3 ensures positive retained response. Along a branch with delta tending to zero, m' tends to two. If m'=0, all preceding finite-measure statements still hold, but no normalized retained response is defined.

For an arbitrary initial four-mark event A define
\[
 m'_A=N_1^S(E'\cap\{U\in A\}),\qquad
 \eta_A=Q_U(A).
\]
Whenever Q is defined,
\[
                   m'_A\ge m\eta_A-a_Ml.
 \tag{MC16}
\]
Thus every original fixed macroscopic initial sector of response mass at least eta_0>0 retains positive, uniformly nonvanishing response mass for sufficiently small delta. This is a statement about initial physical marks in the same original experiment.

## 4. Initial-mark control survives; conditional-history entropy is reproved

For m'_A>0 let Q'_A be the probability N_1^S restricted to E' and U in A, normalized by m'_A. Let g=dQ_U/dP_U be the original IP response mark density and let g'_A=d(Q'_A)_U/dP_U. Discarding a positive submeasure before normalization proves
\[
                         0\le g'_A\le\frac{m}{m'_A}\,g.
 \tag{MC17}
\]
This inequality is valid without H. Now, and only now, impose exactly the existing IP-H small-deficit family. On that family IP supplies, for each fixed 1<p<2,
\(\|g\|_{L^p(P_U)}\le A_p\), with a uniform finite A_p. No new H list or all-real substitute is selected. Consequently
\[
 \begin{split}
 D((Q'_A)_U\Vert P_U)
 &\le \frac1{p-1}\log\int(g'_A)^p\,dP_U\\
 &\le C_p+\frac{p}{p-1}\log\frac{m}{m'_A},
 \qquad C_p=\frac{p}{p-1}\log A_p.
 \end{split}
 \tag{MC18}
\]
The first inequality is Jensen under the probability with density g'_A. Negative parts are integrable because s log s is bounded below; the Lp bound pays the positive part. For A the full mark space and fixed M, m/m'=1+O_M(delta) on a collapse branch. For any original eta_A>=eta_0, MC16 gives m/m'_A<=2/eta_0 for sufficiently small delta. These are uniform initial-mark entropy bounds on the same H family.

The retained response Q'_A is supported on the observable event E' cap {U in A}, whose probability under P^S is at most P(E)<=delta. For 0<delta<1 the elementary support bound and the relative-entropy chain rule give
\[
 \begin{split}
 D(Q'_A\Vert P^S)&\ge\log(1/\delta),\\
 I'_A:=\int D((Q'_A)^u\Vert K^{u,S})\,(Q'_A)_U(du)
 &\ge J-C_p-\frac{p}{p-1}\log\frac{m}{m'_A},
 \qquad J=\log(1/\delta).
 \end{split}
 \tag{MC19}
\]
Here the conditional law is the actual retained-success history given u. It is not the unconditioned changed-source transition kernel. The initial entropy in MC18 is finite, so the subtraction in MC19 is meaningful even when the joint or conditional history entropy is infinite. This rederives the information obligation on the censored observation; it does not transfer it by assuming the KL on B was small.

If P^S(E' cap {U in A}) were zero, absolute continuity of N_1^S would force m'_A=0. Thus the normalized response never puts mass on a P-null event. All logarithmic claims are made for positive delta and positive retained mass. In the actual experiment delta=0 would imply l=0 and P(E)=0 while MC5 would give N_1(E)=2, contradicting the already proper absolute continuity MC4. Its exclusion is only fixed-scale strict positivity, not a uniform positive fourth-defect amplitude.

## 5. The new censored entropy chain and its failure term

At a retained query let
\[
 d_{1,k}=d_{\rm Ber}(\widehat p_{1,k}\Vert p_{1,k}).
\]
Define directly the nonnegative cost
\[
 \mathcal C'_A
 =E_P\mathbf1_{\{U\in A\}}
       \sum_{k<S}R_{1,k}d_{1,k}.
 \tag{MC20}
\]
Before S the query kernels are the original and unconditioned first-colour changed kernels already used in IH. Absorption adds a deterministic common symbol and no local entropy. The proper fixed-tuple stopped density is r_{1,S}/r_{1,0}; the original second-colour transition is unchanged in that likelihood comparison. The entropy chain therefore proves
\[
 \mathcal C'_A
 =\int_A\Gamma(du)\,
       D(\widehat K_1^{u,S}\Vert K^{u,S}).
 \tag{MC21}
\]
One may first prove the finite-prefix chain and then increase the observed sigma-fields. Relative entropy increases to that of the full countable terminal observation; the nonnegative predictable sums increase as well. Its original-law source coefficient is r_{1,k}/G_xy, because multiplying the fixed-tuple density by dGamma/dP_U cancels r_{1,0}. No finite mean lifetime or upper moment of this coefficient is required. In particular C'_A is a subcost of the original IH C_R(A), but their values need not be close.

For a fixed tuple set k'_u=widehat K_1^{u,S}(E'). On a mark with k'_u>0 the conditional law on E' equals (Q'_A)^u when u in A. On marks with k'_u<1 denote the conditional failure law by F'^u. The disjoint binary mixture gives the extended nonnegative identity
\[
 \begin{split}
 D(\widehat K_1^{u,S}\Vert K^{u,S})+h_2(k'_u)
 ={}&k'_uD((Q'_A)^u\Vert K^{u,S})\\
   &+(1-k'_u)D(F'^u\Vert K^{u,S}),
 \end{split}
 \tag{MC22}
\]
with a zero-weight term omitted when its conditional law is undefined. This follows either by the disjoint densities on E' and its complement or by adjoining the observed binary flag. It remains valid for infinite entropy without subtracting two infinities.

Let c_A=Gamma(A) and H'_A=integral_A h_2(k'_u) dGamma. Integrating MC22 and retaining the nonnegative failure term yields
\[
 \boxed{\quad
 \mathcal C'_A+H'_A\ge m'_A I'_A,
 \qquad 0\le H'_A\le c_A\log2\le c\log2.
 \quad}
 \tag{MC23}
\]
Combined with MC19 this is
\[
 \mathcal C'_A\ge
 m'_A\left[J-C_p-\frac p{p-1}\log\frac m{m'_A}\right]
          -c_A\log2.
 \tag{MC24}
\]
The enlarged failure set includes censoring at an active feasible prefix. Such a failure is not UF's ordinary normal completion: r_{1,S} need not equal G_{H_tau}(x,y), and its density need not be at most one. No UF delta upper bound for this new conditional failure KL is asserted or needed. Only its nonnegativity is used. At k'_u=0 the success term is zero; at k'_u=1 the failure term is zero. The mixture and integrated inequality retain both endpoints.

## 6. Paying retained matched and vacuum-side queries

By the first-hit definition, every k<S with M_k=1 satisfies L_{2,k}<=M. Let ell_e be the shortest actual alternate-path length for a nonbridge e_k in H_k minus e_k, and set
\[
 K_D=\log(1+t^{-(D+1)}),\qquad t=\tanh\beta_c.
\]
The local equality MC8, HG's Bernoulli KL/Hellinger comparison and its actual-detour odds bound give, on a retained matched query with ell_e<=D,
\[
 R_{1,k}d_{1,k}
 \le(4+K_D)L_{2,k}h_{2,k}^2
 \le\sqrt M(4+K_D)\sqrt{L_{2,k}}h_{2,k}^2.
 \tag{MC25}
\]
Using the full original HG budget MC6, with the predictable mask k<S and an optional initial A indicator, proves
\[
 \mathcal C'_{A,\mathrm{match}}(D)
 \le2\sqrt M(4+K_D)l.
 \tag{MC26}
\]
The censoring test itself has no detour cutoff. It detects the first high-likelihood matched prefix regardless of the value of ell_e. Thus every matched query still present in MC20 is covered by the likelihood cutoff, rather than only those belonging to a previously selected short-detour class.

Let V_k(x,y) be VQ's actual first-colour vacuum-side certificate: the query and both targets lie in a one-vertex-separated side with empty projected first-colour source. This includes a whole queried component with empty first source. VQ18 proves, under the unchanged original record and target weights,
\[
 \mathcal C'_{A,\mathrm{vac}}(D)\le K_Dl.
 \tag{MC27}
\]
Indeed the cost here is a nonnegative subset of the complete VQ cost with the same initial A and detour cutoff. Dropping the extra censoring mask only enlarges it. This argument does not treat the target-dependent stop S as an independent graph cutoff in a full-target equality.

Count the union of the two certificates only once. Its paid contribution satisfies
\[
 \boxed{\quad
 \mathcal C'_{A,\mathrm{paid}}(D)
 \le[2\sqrt M(4+K_D)+K_D]l
 \le[8\sqrt M+(2\sqrt M+1)K_D]\delta.
 \quad}
 \tag{MC28}
\]
No disjointness is assumed in this upper bound. Overlap merely makes the sum of the two separate upper bounds larger. Both estimates use the same actual loss l and cannot be counted as independent lower amplitudes.

Choose the fixed value M=2. After constructing the fixed-R critical experiment choose the deterministic actual-detour cutoff
\[
                         D_R=\lceil1/\delta_R\rceil.
 \tag{MC29}
\]
Since K_D<=log2+(D+1)log(1/t), MC28 gives the explicit uniform payment
\[
 \begin{split}
 \mathcal C'_{A,\mathrm{paid}}(D_R)
 \le{}&(2\sqrt2+1)\log(1/t)\\
 &+\delta_R\left[8\sqrt2+
       (2\sqrt2+1)(\log2+2\log(1/t))\right].
 \end{split}
 \tag{MC30}
\]
This is O_t(1), hence o(J_R) on a small-deficit branch. More generally the same fixed M=2 permits D_R=ceil(J_R^alpha/delta_R), for every fixed 0<=alpha<1, with O_t(J_R^alpha)=o(J_R) paid cost. These are NS detour lengths chosen after the fixed-R law exists, not the challenger plane's fixed L. No H hypothesis was used in MC25–30.

## 7. The remaining original-law cost after censoring

Define the remainder as a nonnegative query sum, not as subtraction of infinite quantities:
\[
 \mathcal C'_{A,\mathrm{rem}}(D)
 =E_P\mathbf1_{\{U\in A\}}
   \sum_{k<S}R_{1,k}d_{1,k}\,
    \mathbf1_{\{e_k\text{ nonbridge}\}}
    \mathbf1_{\{\text{not }[\ell_e\le D
                  \text{ and }(M_k=1\text{ or }V_k=1)]\}}.
 \tag{MC31}
\]
Nonseparating bridges contribute zero by IH/AD. Therefore C'_A equals its paid and remaining parts as an extended nonnegative sum. MC24 and the finite upper bound MC28 imply
\[
 \begin{split}
 \mathcal C'_{A,\mathrm{rem}}(D)\ge{}&
 m'_A\left[J-C_p-\frac p{p-1}\log\frac m{m'_A}\right]
       -c_A\log2\\
 &-[8\sqrt M+(2\sqrt M+1)K_D]\delta.
 \end{split}
 \tag{MC32}
\]
This is an H-family lower obligation for a precisely defined cost in the original mu experiment, observed only until S. For M=2, D as in MC29 and an original initial sector with eta_A>=eta_0>0, it reads
\[
              \mathcal C'_{A,\mathrm{rem}}(D_R)
                 \ge m'_A J_R-O_{p,\eta_0,t}(1).
 \tag{MC33}
\]
Moreover m'_A>=m eta_A-2l, so replacing the leading coefficient by m eta_A loses at most 2delta_R J_R=o(1) along the branch. The original macroscopic separated four-mark sector can consequently be retained with its original leading response mass, up to an explicitly vanishing correction.

The remainder consists of query/target pairs before S that have neither the matched nor vacuum-side certificate, or have actual detour longer than D_R. A high matched likelihood is no longer a separate query class within this retained experiment: observation stops before its first such answer and the entire first-source mass lost there was paid by MC13. This statement does not estimate the uncensored C_R contribution on B. That contribution may carry a large or infinite KL. Instead MC19–24 independently prove that the almost-full response retained by the new observation still demands logarithmic information. No total upper estimate for MC31, positive fourth-defect amplitude or original O1–O5 closure follows.

## 8. Critical construction, limits and degeneracies

All fixed-tuple proper-likelihood and finite-lifetime inputs are the already stated KS/IH/HG critical results. They are obtained by first taking the genuine free outer-volume limits for each fixed finite source set and prefix; feasibility yields positive normalizers. The current graph is the actual lattice after finitely many queried deletions. Component and specified one-vertex parity factorizations are established on finite graphs and pass using the fixed source-connecting paths. An actual alternate path is finite and is eventually contained in a free outer box.

The new stop sigma is then defined **directly on those actual critical prefix probabilities and correlations**. We do not assert convergence of finite-box sigma tests. In particular a limiting likelihood may equal M, and no threshold-stabilization claim is needed: the actual strict test in MC9 determines the stop. Likewise no convergence of an existential certificate or a KL expectation across outer boxes is assumed. S<=T is almost surely finite under P and both proper changed-source laws. Its terminal densities are restrictions of their actual integrable terminal densities, so all mass statements and optional sigma-field restrictions occur within one law.

Only after those fixed-tuple constructions is the complete original Gaussian four-mark mixture formed at each fixed real R. Its P mass is one and its first-source mass is c=3-2delta<infinity. Conditional expectation or nonnegative summation justifies the likelihood restrictions and all predictable cost mixtures. Infinite history entropies are handled by the nonnegative chain/mixture identities. No finite mean tau, source-uniform fixed-path tilt constant, uniform entropy convergence or initial finite-box mark cutoff is inserted.

M is any deterministic number greater than one; the eventual choice M=2 is independent of R. D_R and any comparison with J_R are chosen only after the fixed-R actual deficit and the fixed-scale inequalities exist. A common original IP-H family is imposed only in MC18–24 and MC32–33. All-real mass payments MC13–17 and local-cost payments MC25–30 do not assert an all-real logarithmic lower bound.

If a=b, the nominal NS experiment completes immediately as in IH/HG, so no new censoring query occurs. If x=y, both target source changes are trivial, L_2=1, M>1 prevents censoring, and every local information term is zero. More general repeated labels are covered by symmetric difference and positive feasible-source normalizers. If l=0 then MC13 makes B null under both source measures; no division by l is used. Values k'_u=0 or 1 are covered by the zero-weight conventions in MC22, and m'_A=0 is kept outside the normalized-response statements. None of these cases is used to infer a uniform deficit floor.

## 9. Exact inputs, reading scope and contributions

This manuscript reuses the following complete own-unit author freezes; their identities specify the mathematical input, not a publication event:

| Input | Exact SHA256 | Exact Git blob |
|---|---|---|
| IH, p27-native-prefix-chain.md | dfc1b428c981d08ccbaad729e89b4584d65df1e51383f74f860dca982fe11a19 | 20a46f1520944cf769ff1b7f05be05c2660df841 |
| UF, p27-native-failure-budget.md | 131f3332e704805d75756d68506d65b93d680df3a1a62e47d3fb6db22ec82ce5 | f55dd2cb2b9f5d8e692660f39f8c609b99ac1bce |
| HG, p28-second-color-hellinger-budget.md, 22,287 bytes / 534 LF | 244287ab76a3dd4840fbd7e79225af827cfe029bb85e046d41090518cd7c8f1f | e7c8dd1d54f662859b484a0c81d77db00bc7a813 |
| VQ, p28-native-vacuum-query-payment.md, 22,372 bytes / 338 LF | aa1ff99c1cd7165d55c3e7ddfb49d67cd740549d4f89aa9f91536bc40a7c8236 | 52a56d0823897c3df3f94172f816ff9debbd158a |
| AD, p27-articulation-detour-information.md | 86f4fcf82818415fdbcf842ad71787f71c46bda064ddfcdfbf995f82caeed454 | fa12bff38d243fd0cfede5c07e791f51caeae0c7 |

IH, UF and VQ are this contributor's prior complete manuscripts; their independent reviews do not review the new MC argument. AD was previously read cumulatively in full. For this derivation the complete final HG freeze was freshly read in one 534-LF output with its identity, after the earlier full 489-LF author-side check and this contributor's projected-source extension. Its frozen text, not a chat outline, is the source of MC6 and MC25–26. Its independent adoption status must be recorded separately as stated at the opening.

The original IP, SE, KS, FB and HR texts were fully read for P27 at commit 3af9258c2ed93a138785e390683f4e04a6a35bc3; those complete readings and their declared inherited critical premises are reused. Their Git blobs are respectively 4bfd30235d994c7bf39717ea43abd9be8f0f9048, 856a4607086825f041d1aa055ded9d78caf8a3f5, 4a6364627a0be2342d4c55373f211c8c0470926e, da92054148c9065e5cd74b0fa9d2248794f2ebdc and 5d28d74fb425c7f056fcde63767651c15899e00b. This continuation claims neither fresh rereading of every old file nor a new review of their external primary ancestors. No peer proof, peer status claim or new external theorem is adopted here. SP's original loss is used through the exact IH/HG/VQ formulations, not through a claimed new SP reading.

The contributor found the first-high-matched-likelihood censoring argument, including the source-mass transfer at the hitting prefix, preservation of the successful response and initial-mark bound, and the consequent possibility of removing that tail from a retained information obligation. Root independently reconstructed the argument and specified the direct proper stopped-density proof, the equality for the entire first-colour censoring submeasure, the censored binary-mixture lower bound, the warning that its failure measure is not UF's normal completion, and the fixed M=2 / D=ceil(1/delta) composition. The contributor developed the complete observable stopping construction, optional initial-sector version, explicit constants, nonnegative remainder, endpoint cases and direct critical-law threshold treatment. These are mathematical author contributions, not independent review.

No canonical, peer or remote file was changed. No numerical experiment, symbolic checker, graph enumeration or old checker was used as proof. File hashes are provenance checks only. The whole MC manuscript requires independent nonauthor review before adoption. The uncensored KL tail and the censored unmatched/long-detour upper estimate remain open, as do the original non-Gaussian conformal-limit obligations O1–O5.
