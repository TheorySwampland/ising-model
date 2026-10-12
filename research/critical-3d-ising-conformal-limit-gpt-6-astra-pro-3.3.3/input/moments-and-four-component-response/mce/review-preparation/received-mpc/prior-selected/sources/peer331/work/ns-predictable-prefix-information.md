# Original NS prefix information as a predictable source-ratio cost

Ising 3.3.1, P27. Author: p27_native (the continuing p26_native contributor), with root's explicitly credited research contributions below. Author-stage complete manuscript for independent review. Repository and peer files are unchanged. The original O1–O5 remain open.

The main result is an exact entropy chain for the original source-response prefix, with a **uniform additive comparison** to an unconditioned predictable local cost. The additional payment uses a special feature of this actual NS experiment: on ordinary completion without separation the first residual source is empty. Its terminal likelihood is therefore at most one, by ordinary deletion monotonicity and initial GKS. The unsuccessful histories' entropy contribution is retained and bounded; it is not discarded.

No critical upper bound for the resulting local cost is proved. Its necessary logarithmic growth is asserted only on the exact H-envelope family of IP. The all-real fixed-scale identities below do not require that envelope.

## 1. Original law, source normalization, and the early stop

Initially take a finite connected free zero-field ferromagnetic graph with common finite positive coupling J and t=tanh J. Later use the actual critical free nearest-neighbor state on Z^3 at every fixed real Gaussian scale R. In both cases retain a nonzero nonnegative summable source w, every physical label and all source coefficients after edge deletion. Write

\[
M=\sum_z w_z\sigma_z,\quad
G_{uv}=\langle\sigma_u\sigma_v\rangle,\quad
V=\langle M^2\rangle,\quad
\delta=\frac{3V^2-\langle M^4\rangle}{2V^2},\quad
c=3-2\delta.
\tag{IH1}
\]

The original generating pair (a,b) has probability
\(\pi(a,b)=w_aw_bG_{ab}/V\). Its original independent parity currents have boundaries \((a\triangle b,\varnothing)\). The fixed NS rule queries both colors on the first unread edge at its first charged vertex and stops when both nominal residual source sets vanish. This is the original rule, not a rule driven by changed-source charges.

Independently sample a target pair (x,y) from the same pi. Denote the resulting ordinary law on the four marks U=(a,b,x,y) and original record by P, with \(P_U=\pi\otimes\pi\). Given u, write K^u for the stopped-prefix law specified below. No additional current is sampled in P.

The filtration \(\mathcal F_k\) contains the four initial marks and only the answers to the first k queries, with an absorbing state after the early stop. It does **not** contain the future separation event at time zero. At a live prefix the next edge e_k, remaining graph H_k and nominal residual sources \(S_{1,k},S_{2,k}\) are determined by the prefix. Define

\[
T=\inf\{k:\text{the ordinary rule has completed at }k,\ 
 \text{or it is live and deleting }e_k\text{ separates }x,y
 \text{ in }H_k\}.
\tag{IH2}
\]

A pair is separated only when its two vertices belong to different graph components; a repeated target is never separated. Thus T is a stopping time for the revealed-prefix filtration. On success E it stops **before** the separating query's answer, after exactly T completed queries. On \(E^c\) it is ordinary completion. The terminal flag is measurable at T and is revealed there, not earlier. K^u includes that flag and this complete finite stopped prefix.

For a feasible even set A put \(g_H(A)=\langle\sigma_A\rangle_H\), with symmetric difference only in source boundaries. Before T, and also at T, the targets remain connected. Therefore the following denominators and numerators are positive:

\[
r_k=r_k^{xy}
 =\frac{g_{H_k}(S_{1,k}\triangle x\triangle y)}
        {g_{H_k}(S_{1,k})},\quad k\le T,\qquad
r_0=\frac{g_G(a\triangle b\triangle x\triangle y)}{G_{ab}}.
\tag{IH3}
\]

Connected initial graphs and positive couplings make every fixed initial even-source normalizer positive. All coincidences remain; if a=b the ordinary rule stops at zero, and if x=y there is no source change or success.

Use the exact credited IP/SE/KS/FB budget

\[
m=E_P[\mathbf1_E r_T/G_{xy}]
  =2-2\delta+l,\qquad
l=E_\mu[1-V_{H_\tau}(w)/V]\in[0,\delta].
\tag{IH4}
\]

For the response law assume m>0 and set
\[
\frac{dQ}{dP}=\frac{\mathbf1_Er_T}{mG_{xy}}.
\tag{IH5}
\]
This is IP's same first-color response law on its sufficient stopped-prefix record. Uniform small-deficit conclusions below use \(0<\delta\le1/2\), so \(1\le m\le2\) and \(2\le c<3\).

## 2. A proper changed-prefix probability and a uniformly integrable ratio

Fix u. Sample the actual independent changed-source currents with boundaries
\((a\triangle b\triangle x\triangle y,\varnothing)\), but drive queries by the **nominal original** charges initialized at \((a\triangle b,\varnothing)\). Stop by IH2 before querying the first target-separating edge. Denote the resulting prefix law by \(\widehat K^u\).

This definition requires both source feasibility and total probability one. They are proved here; a nonnegative local martingale alone would not suffice.

At a prefix with k<T, deleting the next edge does not separate x,y. In either color, an original branch is feasible exactly when every component of the post-query graph contains an even number of its updated marks. Toggling both x,y in one such component does not change these parities. Thus first-color original and changed sources have exactly the same feasible answers. The unchanged second color has the same original feasibility. No forbidden original branch can be selected before T.

The exact parity cylinder recurrence consequently gives, for every finite stopped prefix,

\[
\frac{d\widehat K^u|_{\mathcal F_n}}
     {dK^u|_{\mathcal F_n}}
 =\frac{r_{n\wedge T}}{r_0}.
\tag{IH6}
\]

In finite volume this is immediate cancellation of the two residual partition factors; the unchanged color cancels entirely. The adaptive edge choice is the same deterministic function of the same observed nominal prefix. There is no conditioning on future E in IH6.

For the infinite critical law, KS proves that two currents with each fixed finite even source have only finite rooted positive/odd-union components. Its fixed-source nominal changed experiment is killed or normally stops after finitely many queries almost surely. Before target separation, the feasibility argument just given excludes killing. At a target-separating bridge, adding x,y changes the forced parity in color 1, so its changed-source answer is precisely the original-infeasible answer. Therefore the process in IH2 is exactly that actual KS experiment stopped one query before killing, or at its ordinary completion. Its lifetime is finite almost surely. This uses KS's actual finite-lifetime assertion, not a bound on its mean.

Finite-prefix probabilities and feasibility pass through genuine free-box exhaustion by KS's fixed finite-deletion argument. At a fixed tuple both laws on terminal stopped prefixes are supported on a countable set of finite records. The cylinder cancellation is valid at each such terminal record. Summing the terminal record probabilities of the just-constructed proper \(\widehat K^u\) therefore proves

\[
L_T:=\frac{r_T}{r_0}=\frac{d\widehat K^u}{dK^u},
\qquad
E_{K^u}L_T=1.
\tag{IH7}
\]

No missing infinite-time mass remains: it would contradict the actual finite lifetime under \(\widehat K^u\). Applying the same cancellation to prefix cylinders, including their absorbed terminal records, gives

\[
L_n:=\frac{r_{n\wedge T}}{r_0}
 =E_{K^u}[L_T\mid\mathcal F_n].
\tag{IH8}
\]

Hence this stopped ratio is a positive, uniformly integrable martingale. The original unstopped SE ratio has a killing drift and is not being called a martingale here. Its first separating query would send the shifted response to zero; that query has deliberately not been answered.

The proof may use parity records only. If the canonical record also retains queried integer magnitudes, conditional on each parity their distributions are proportional to \(J^j/j!\) within that parity, independent of the residual source. The original and changed experiments have the identical conditional magnitude kernel. NS's next-edge rule and IH2 use parities and graph feasibility. Adding these actual ancillary magnitudes therefore preserves IH6–8 and adds zero local relative entropy.

## 3. The exact conditional law and the four-source measure

Put
\[
k_u=\widehat K^u(E)\in[0,1],\qquad
d\Gamma(u)=\frac{r_0}{G_{xy}}\,dP_U(u).
\tag{IH9}
\]
The measure Gamma is finite, with the exact unchanged-source expression

\[
\Gamma(u)=
\frac{w_aw_bw_xw_y}{V^2}
 g_G(a\triangle b\triangle x\triangle y),\qquad
\Gamma(\mathcal U)=\frac{\langle M^4\rangle}{V^2}=c.
\tag{IH10}
\]

Using IH7 on E and then IH4 proves
\[
m=\int k_u\,d\Gamma(u),\qquad
Q_U(du)=\frac{k_u}{m}\Gamma(du).
\tag{IH11}
\]
Thus, whenever \(Q_U(u)>0\),

\[
Q^u=\widehat K^u(\,\cdot\mid E),\qquad
\frac{dQ^u}{dK^u}
 =\frac{\mathbf1_Er_T}{r_0k_u}.
\tag{IH12}
\]

In IP's notation \(g(u)=dQ_U/dP_U\), the normalization is exactly
\(mG_{xy}g(u)=r_0k_u\). It is not \(m\), \(r_0\), or k_u alone.

The changed-source law is a proof device for the original response experiment. No capture, retained variance, or terminal active-pool observable is redefined under it. In particular the next-step kernel of Q^u generally differs from that of \(\widehat K^u\): conditioning on future success introduces the appropriate future-success harmonic factors and can destroy the original conditional two-color independence. All local independence statements below concern \(\widehat K^u\) before that conditioning.

## 4. An exact predictable local entropy chain

At k<T let H=H_k, A=S_{1,k}, e=e_k=uv and \(H'=H\setminus e\). In finite volume write Z for the positive parity partition functions. The conditional first-color odd probabilities under the ordinary and changed prefix laws are

\[
p_k=\frac{tZ_{A\triangle u\triangle v}(H')}
               {Z_A(H)},\qquad
\widehat p_k=\frac{tZ_{A\triangle u\triangle v\triangle x\triangle y}(H')}
               {Z_{A\triangle x\triangle y}(H)}.
\tag{IH13}
\]

In infinite volume these are the corresponding finite-prefix limits; the common vacuum normalizers cancel. Both colors' conditional laws are product laws at this unconditioned stage, and the second-color conditional kernel is identical. Define

\[
d_k=d_{\rm Ber}(\widehat p_k\Vert p_k),\qquad
d_{\rm Ber}(q\Vert p)=q\log(q/p)+(1-q)\log((1-q)/(1-p)).
\tag{IH14}
\]

Before T the supports agree. A nonbridge allows both first-color bits and gives \(0<p_k,\widehat p_k<1\). A bridge not separating x,y has the same forced parity under A and \(A\triangle x\triangle y\), so \(p_k=\widehat p_k\in\{0,1\}\) and \(d_k=0\). The separating bridge itself is excluded. Set d_k=0 after T.

For a finite horizon n, the ordinary chain rule on the actual adaptive history gives
\[
D(\widehat K^u|_{\mathcal F_n}\Vert K^u|_{\mathcal F_n})
 =E_{\widehat K^u}\sum_{k<T\wedge n}d_k.
\tag{IH15}
\]
One can prove this directly by factoring the conditional answer probabilities along each prefix, taking its logarithm, and conditioning successively. The next-edge and stop decisions are deterministic given the prefix; they add no conditional entropy. The unchanged second bit and any ancillary magnitude kernels add zero.

The increasing finite-prefix sigma-fields generate the countable complete finite stopped record, including the terminal flag. Relative entropy increases to full-record relative entropy. For completeness this follows from its finite-partition variational formula: each bounded finite-cylinder test is available at a finite horizon, while every finite collection of terminal records is distinguished at a sufficiently large horizon; these finite collections exhaust the countable record space. Monotone convergence on the nonnegative right side of IH15 therefore proves the extended identity

\[
D(\widehat K^u\Vert K^u)
 =E_{\widehat K^u}\sum_{k<T}d_k\in[0,\infty].
\tag{IH16}
\]

This argument does not claim entropy continuity in an outer-volume limit or require finite expected T.

Define the predictable original-law functional
\[
\mathcal C_R(B)=
E_P\!\left[\mathbf1_{\{U\in B\}}
 \sum_{k<T}\frac{r_k}{G_{xy}}d_k\right],
\qquad
\mathcal C_R=\mathcal C_R(\mathcal U),
\tag{IH17}
\]
where B is any initial four-mark event. At a fixed general source the subscript R is just omitted. Every summand is nonnegative and is measurable before the next answer. Applying IH6 to each finite-prefix score and then Tonelli gives

\[
\boxed{\quad
\mathcal C_R(B)=\int_B D(\widehat K^u\Vert K^u)\,d\Gamma(u).
\quad}
\tag{IH18}
\]

In particular the factor \(r_k/G_{xy}\) is the actual **late** source ratio under the original P law. It has not been replaced by the initial ratio, a count of ordinary queries, an independent current law, or a posterior free-state reset.

## 5. Actual ordinary completion pays the unsuccessful entropy

Here the NS stopping rule supplies an additional bound beyond a generic conditioning inequality. On \(E^c\), T is ordinary completion, so both nominal residual source sets are empty. Consequently

\[
r_T=g_{H_\tau}(x\triangle y)
 \le G_{xy}
 \le\frac{g_G(a\triangle b\triangle x\triangle y)}{G_{ab}}
 =r_0.
\tag{IH19}
\]

The first inequality is genuine edge-deletion GKS for the nonnegative two-point function, including repeated targets. The second is initial GKS applied to the two spin monomials. Both are on their actual graphs; no original lower covariance envelope is imposed on H_tau. Therefore

\[
0<L_T\le1\quad\text{on }E^c.
\tag{IH20}
\]

Fix u and abbreviate k=k_u and L=L_T. When \(0<k<1\), let
\(F^u=\widehat K^u(\,\cdot\mid E^c)\). The exact disjoint-mixture identity is

\[
D(\widehat K^u\Vert K^u)+h_2(k)
 =kD(Q^u\Vert K^u)+(1-k)D(F^u\Vert K^u),
\tag{IH21}
\]
where \(h_2(k)=-k\log k-(1-k)\log(1-k)\).

We retain the last term. In fact IH20 controls it. Since \(-L\log L\le1/e\) on \(0<L\le1\), its negative logarithm integral is finite, and convexity on E^c gives
\[
(1-k)\log(1-k)
 \le\int_{E^c}L\log L\,dK^u\le0.
\tag{IH22}
\]
For the lower inequality one may first apply Jensen under
\(K^u(\,\cdot\mid E^c)\), obtaining the stronger lower bound
\((1-k)\log[(1-k)/K^u(E^c)]\), and then use \(K^u(E^c)\le1\).
It follows that
\[
0\le(1-k)D(F^u\Vert K^u)
 \le-(1-k)\log(1-k)\le h_2(k).
\tag{IH23}
\]

Equivalently,
\[
kD(Q^u\Vert K^u)
 =D(\widehat K^u\Vert K^u)
   -\int_{E^c}L\log L\,dK^u-k\log k.
\tag{IH24}
\]
Its correction is nonnegative and at most h_2(k). Thus

\[
\boxed{\quad
D(\widehat K^u\Vert K^u)
 \le k_uD(Q^u\Vert K^u)
 \le D(\widehat K^u\Vert K^u)+h_2(k_u).
\quad}
\tag{IH25}
\]

If k=1, there is no unsuccessful mass and Q^u=\widehat K^u, so IH25 is equality. If k=0, IH20 holds almost surely and \(E_KL=1\) forces L=1 almost surely; hence \(\widehat K^u=K^u\) and its entropy is zero. Assign Q^u arbitrarily on these zero-response tuples and define its product with k to be zero. The unused F^u at k=1 is treated similarly.

All formulas use extended nonnegative entropies. The unsuccessful contribution is finite by IH23. If a successful entropy is infinite, both sides involving the main entropy are infinite and IH21/IH25 remain extended identities or inequalities; no subtraction of two infinities is performed. Whenever one main entropy is finite, all correction formulas are ordinary finite equalities.

## 6. Uniform additive equivalence, including macroscopic initial sectors

For an initial event B let
\[
\eta_B=Q_U(B),\quad c_B=\Gamma(B),\quad
\mathcal H_R(B)=\int_B h_2(k_u)\,d\Gamma(u),
\]
and, when eta_B>0, set
\[
I_R(B)=E_{Q_U(\,\cdot\mid B)}D(Q^u\Vert K^u).
\]
Define the retained unsuccessful remainder
\(\mathcal R_R(B)=\int_B(1-k_u)D(F^u\Vert K^u)\,d\Gamma(u)\).
IH11, IH18 and IH21–23 give

\[
\begin{gathered}
\mathcal C_R(B)+\mathcal H_R(B)
 =m\eta_B I_R(B)+\mathcal R_R(B),\\
0\le\mathcal R_R(B)\le\mathcal H_R(B)\le c_B\log2,\\
\boxed{\quad
\mathcal C_R(B)\le m\eta_B I_R(B)
 \le\mathcal C_R(B)+\mathcal H_R(B)
 \le\mathcal C_R(B)+c_B\log2 .
\quad}
\tag{IH26}
\end{gathered}
\]

For B equal to all marks this is
\[
\boxed{\qquad
\mathcal C_R\le m I_R
 \le\mathcal C_R+(3-2\delta)\log2.
\qquad}
\tag{IH27}
\]
It is an additive equivalence: finiteness of either main quantity is equivalent to finiteness of the other, and for finite quantities their difference lies in the displayed fixed interval. If they are infinite, no numerical difference is defined.

Concavity of binary entropy also gives the optional sharper bound
\[
\mathcal H_R(B)\le
c_B\,h_2(m\eta_B/c_B)
\quad(c_B>0).
\tag{IH28}
\]
In particular \(\mathcal H_R\le c\,h_2(m/c)\). This uses the unchanged finite measure Gamma, not a changed target source.

These statements are valid on every fixed real critical Gaussian scale. They do not invoke IP-H or discard the ordinary-completion sector. The lower comparison in IH25/IH27 is special to the actual empty-source completion and IH19; a generic success-conditioned auxiliary law would only provide the upper comparison.

There is a useful legitimate initial restriction. For \(0<\kappa<1\),
\[
Q_U\{k_u<\kappa\}
 =m^{-1}\int_{\{k_u<\kappa\}}k_u\,d\Gamma
 \le \kappa c/m\le3\kappa
 \quad(0<\delta\le1/2).
\tag{IH29}
\]
The value k_u is a deterministic function of the initial tuple and the fixed model/radius. Restricting to \(k_u\ge\kappa\) therefore does not reveal the eventual E flag. Intersecting with IP's fixed macroscopic separated sector of response mass at least \(1-\zeta\) retains response mass at least \(1-\zeta-3\kappa\). IH26 applies on that intersection, with all four original macroscopic marks and feasible evolving sources retained.

## 7. What follows on the exact IP-H branch

Now and only now impose IP's one fixed H-envelope family. For the original full Gaussian put \(F_0=\sum_z w_R(z)G(z)\). There is one constant A such that for all R in the prescribed family
\[
G(z)\le
\begin{cases}
A F_0R^{-3/2}(1+|z|_\infty)^{-3/2},&|z|_\infty\le R,\\
A F_0R^{-3},&|z|_\infty>R.
\end{cases}
\tag{IH-H}
\]
No new H list is selected, and no intersection with a hypothetical collapse sequence is asserted without this same-family hypothesis.

IP7–8 prove the bounded initial \(L^p\) densities and
\(I_R\ge\log(1/\delta_R)-C_p\), for each fixed 1<p<2. Combining this credited lower bound with IH27 yields

\[
\boxed{\quad
\mathcal C_R\ge
m_R[\log(1/\delta_R)-C_p]-(3-2\delta_R)\log2 .
\quad}
\tag{IH30}
\]
The right side may be replaced by its positive part. On any small-deficit branch within this exact H family, the actual predictable local cost must grow logarithmically.

For any initial B_R with \(\eta_{B_R}\ge\eta_0>0\), IP22 and IH26 likewise give
\[
\mathcal C_R(B_R)\ge
m_R\eta_{B_R}[\log(1/\delta_R)-C_{p,\eta_0}]
-c_{B_R}\log2 .
\tag{IH31}
\]
This covers the fixed macroscopic separated sectors of IP24, and their intersection with the event in IH29. It is not a pointwise initial-source estimate.

A uniform upper bound for \(\mathcal C_R\) on this same H family would supply IP's sufficient deficit floor, with explicit constants through IH27. More generally \(\mathcal C_R=o(\log(1/\delta_R))\) on a stipulated collapse branch would contradict IH30. The analogous restricted criterion uses a fixed lower bound for eta_B in IH31.

**Neither upper estimate is proved here.** IH30 is a necessary lower cost, not a way to upper-bound the cost by relabeling the entropy. The new content is the proper stopped likelihood, its exact original-weight local chain, and the paid additive gap supplied by the unsuccessful NS completion.

A finite-tree consistency check makes the scope distinction immediate. Before T every queried edge is a common forced bridge bit, so \(\widehat K^u=K^u\) and the local cost is zero. Any entropy appearing in a Gaussianizing finite-tree family must then be carried by initial marks; it cannot simultaneously satisfy the uniform IP initial-mark hypotheses on the relevant sequence. This is a check of the assumptions, not a new counterexample to the critical lattice or a new topology catalogue.

## 8. The exact residual source term still requiring a physical budget

For a nonbridge query write, on the actual H'=H_k minus e_k,
\[
A_0=Z_{S_{1,k}}(H'),\quad
A_1=Z_{S_{1,k}\triangle\partial e_k}(H'),\quad
B_0=Z_{S_{1,k}\triangle x\triangle y}(H'),\quad
B_1=Z_{S_{1,k}\triangle\partial e_k\triangle x\triangle y}(H').
\]
All four are positive. IH13 becomes
\[
p_k=\frac{tA_1}{A_0+tA_1},\qquad
\widehat p_k=\frac{tB_1}{B_0+tB_1},\qquad
r_k=\frac{B_0+tB_1}{A_0+tA_1}.
\tag{IH32}
\]
These are the actual evolving-source normalizers. A general feasible \(S_{1,k}\) is not empty. An ordinary vacuum two-point covariance difference or a terminal source variance cannot silently replace them.

Root's separate companion, articulation-detour-information (AD), studies precisely this same local cost: its AD4 equals IH17 with B all marks. AD17–20 give actual alternate-path comparisons and a termwise original-weight upper functional; its articulation cancellations further remove irrelevant queries. Those results have their own authorship and review. This manuscript does not rederive or coauthor them, and none is needed for IH1–31. At this author freeze the companion remains subject to its own completed review/adoption record.

The physical payment is still absent. SE's exact ordinary loss budget controls \(E_\mu\sum[V_{H_k}(w)-V_{H_{k+1}}(w)]/V\). FB controls ordinary terminal mass and actual retained correlations. Neither controls IH32's four source normalizers, their weighted Bernoulli information, or the weight \(r_k/G_{xy}\). IH18 preserves that weight under the original experiment precisely so the missing comparison cannot be hidden in a changed measure.

HR5 can transport genuine nonnegative pre-query predictable scores at the selected killing query. HR22 pays a Gaussian query clock on its stated scale and sector. It does not bound the cumulative nonbridge likelihood cost before T. A bounded count or a tight selected clock alone does not control information per query when these source ratios are unbounded. No finite mean T, uniform source-ratio moment, or positive retained-energy consequence is inferred.

The next sufficient original-model estimate is now explicit: an upper bound for IH17, or a valid termwise/averaged payment of its feasible-source Bernoulli costs by actual retained energy or ordinary deletion loss. Its restriction to a fixed positive-mass macroscopic initial sector is also sufficient under IH31. No replacement by a legal replay, a complete component, a different pairing kernel, or a generic spin observation is included.

## 9. Order of limits and source/contribution record

All own primary inputs below were fetched and read in full at the immutable P26 content commit 3af9258c2ed93a138785e390683f4e04a6a35bc3:

| Input | Exact own work path | Git blob | Use |
|---|---|---|---|
| IP | ns-conditional-prefix-information.md | 4bfd30235d994c7bf39717ea43abd9be8f0f9048 | Original P,Q, initial H-scope, conditional-history lower bound, macroscopic sectors |
| SE | ns-two-color-source-extinction.md | 856a4607086825f041d1aa055ded9d78caf8a3f5 | Feasible original parity transitions, actual source drift and response budget |
| KS | killed-source-critical-passage.md | 4a6364627a0be2342d4c55373f211c8c0470926e | Fixed-source finite lifetime, finite-deletion feasibility and critical source passage |
| FB | ns-terminal-fragment-budget.md | da92054148c9065e5cd74b0fa9d2248794f2ebdc | Exact first separation and distinction from ordinary terminal energy |
| HR | ns-extinction-component-clock.md | 5d28d74fb425c7f056fcde63767651c15899e00b | Predictable selected-query transport and exact clock boundary |

All paths in the table are under research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/. The separate older source-martingale-deletion-coupling.md was also read completely during location search; its martingale is an FK spin-source coupling and is **not** an input to the NS ratio argument. A local partial reading of ns-sequential-stopping-retention.md was navigation only. No peer proof or external primary paper was newly read or adopted in this P27 derivation; the inherited critical inputs keep KS's declared scope.

The AD scratch companion was read at raw LF 1–125 and 206–346 for notation and AD4/17–20 alignment, not as a full independent review. Its additional statements are assigned to root and remain separate from the self-contained chain proof.

The limit order is fixed physical tuple and finite queried prefix, genuine free outer-box exhaustion using KS, complete finite stopped record under the actual original and changed critical laws, then the nonnegative full Gaussian four-mark sum at that fixed real R. Summable source moments identify c and m at that radius. Only after these laws and identities exist may R vary. No prescribed growing box size is inserted. Entropy is derived directly on the resulting actual countable record laws by increasing prefix sigma-fields; it is not passed by an unsupported continuity claim from finite boxes. Extended nonnegative chain sums are allowed, and every unsuccessful correction is bounded before the scale limit.

The contributor developed the stopped pre-separation likelihood/chain reduction and the ordinary-completion bound IH19–27. Root independently checked the stopping-time mass issue, retained unsuccessful mixture term, and the new completion inequality; proposed the explicit four-source normalization, useful k-threshold restriction and concavity refinement; and supplied the separately authored AD interface. These are disclosed mathematical contributions and author-side checks. The designated reviewer supplied source-scope and proof-completeness warnings without contributing a new theorem step; its forthcoming complete review is separate.

No numerical experiment, graph enumeration or old checker was run. No repository or peer file was changed. File identity checks do not certify mathematics. The complete manuscript requires an independent nonauthor review before adoption. Its conclusion is a rigorously equivalent predictable cost, with a paid constant correction, and an exact remaining original-model upper-budget problem; it does not close O1–O5.
