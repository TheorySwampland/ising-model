# Every fixed number of original NS queries has vanishing first-disagreement mass

Ising 3.3.2, 2026-10-09 UTC. Complete author candidate by /root/batch84_peer_audit and /root. The former proposed the finite original-current observation route, local signed parity comparison and the fixed-query extension; root contributed the normalized finite-edge tilt calculation, the defect payment, the finite-prefix common-mass inequality and the signed-ratio guards. Both reconstructed the proof below. An independent nonauthor review is still required. The canonical links the [complete nonauthor review](review-fixed-query-source-disagreement-delay.md), which found no required mathematical, normalization, source-attribution or scope correction. Statements above about a pending review describe the author freeze; the completed review and subsequent immutable-object preservation are separate later acts.

Under exactly the H/IP-H small-deficit assumptions already used by P331's FD and ID, the actual FD first-disagreement mass in the first m original queries tends to zero for every fixed integer m. This extends ID's single-query conclusion. The proof works on a fixed finite set of edges in the original lattice, before the adaptive record is taken. It therefore does not need a mixing theorem for an arbitrary four-source current or a regularity bound on a later deleted graph.

The original non-Gaussian conformal scaling-limit problem remains open. This result gives no quantitative growing query horizon, macroscopic displacement, remaining-graph covariance-energy capture, or Binder-deficit floor.

## 1. The unchanged experiment and the statement

Write beta=beta_c, t=tanh(beta)>0, and let G(u,v) and g(S) be the original infinite-volume critical free Ising correlations on the nearest-neighbor cubic lattice. Repeated spin labels cancel modulo two. At every fixed real R>=1 use the full original weights and normalizers

\[
 w_R(z)=\exp(-|z|_2^2/(2R^2)),\qquad
 \Theta_R=\sum_z w_R(z)G(0,z),\qquad
 a_R=\Theta_R/R^3,
\]
\[
 V_R=\sum_{a,b}w_R(a)w_R(b)G(a,b),\qquad
 \pi_R(a,b)=w_R(a)w_R(b)G(a,b)/V_R .
 \tag{FQD1}
\]

The original physical generating/target marks are U=(a,b,x,y), with original initial probability P_U=pi_R(ab)pi_R(xy). The proper first-shift finite measure has initial measure

\[
 \Gamma_R(U)=\frac{w_aw_bw_xw_y}{V_R^2}\,g(a,b,x,y),
 \qquad
 \Gamma_R(1)=c_R=3-2\delta_R\in[1,3],
 \qquad d\Gamma_R=\xi\,dP_U .
 \tag{FQD2}
\]

At fixed U the two raw physical current laws being compared are

\[
 P^U=\mathbf P^{ab}\otimes\mathbf P^\varnothing,\qquad
 Q^U=\mathbf P^{ab\triangle xy}\otimes\mathbf P^\varnothing .
 \tag{FQD3}
\]

They are both observed by the same original nominal NS policy: initial nominal source sets ab and empty, original target xy, original deterministic orders, and the original CR crossing/guard stop nu. The actual shifted current in FQD3 does not change those nominal rules. In particular Q^U is the conditional law of FD's proper first shift, not a newly chosen response law.

At each common live prefix k<nu, let p_k and q_k be the original two-color answer kernels and v_k=TV(p_k,q_k). FD defines the finite first-disagreement measure by

\[
 L_0=\mathbf1_A\xi,\qquad
 L_{k+1}=L_k\min(1,q_k(z)/p_k(z)),
\]
\[
 \mathfrak D_A(F)
 =E_P\sum_{k<\nu}L_kv_k\,\mathbf1_F(k,\text{prefix}),
 \qquad
 0\le L_k\le\mathbf1_A\min(\xi,R_{k\wedge\nu}),
 \qquad
 \mathfrak D_A(1)\le\Gamma_R(A)\le3.
 \tag{FQD4}
\]

Here A is any initial four-mark event, possibly depending on R. The supported-kernel and deterministic-stop conventions are exactly FD5--10. The raw source laws, original P, mark measure Gamma, and finite comparison measure D_A remain distinct.

**Theorem FQD.** On any sequence with delta_R->0 satisfying exactly the original H/IP-H assumptions of FD and ID,

\[
 \boxed{\quad
 \mathfrak D_A\{0\le k<m\}=o(1)
 \quad\text{for every fixed integer }m\ge1.
 \quad}
 \tag{FQD5}
\]

The upper bound is uniform over initial A. A collapse sequence is an assumption of this implication; none is asserted to exist. We prove an explicit bound at fixed m and fixed macroscopic sector parameters in Section 7.

## 2. Original-lattice inputs and a finite observation window

We use the following already proved consequences on that same H family:

\[
 a_R\le C_H\delta_R,\qquad
 \Theta_R\ge1,\qquad R\longrightarrow\infty
 \quad\text{if }\delta_R\longrightarrow0.
 \tag{FQD6}
\]

For fixed M>=1 and 0<r<1/4, let E=E_{M,r,R} require all four marks to lie in Lambda_{MR} and all six distances between distinct label indices to be at least rR in sup norm. ID7 and ID10 give

\[
 \Gamma_R(E^c)\le
 C_H\left[e^{-cM^2}+(r+R^{-1})^{3/2}\right].
 \tag{FQD7}
\]

For every fixed integer h and sufficiently large R, all pairs obtained from distinct marks by shifts of sup norm at most h satisfy, on E,

\[
 c_-a_R\le G(u,v)\le C_+a_R .
 \tag{FQD8}
\]

One can take the constants from ID7 on the enlarged distance range
(r/2)R<=|u-v|_infinity<=2(M+1)R. Thus c_-,C_+ depend only on the fixed H,M,r,h. These are full original-lattice correlations. No corresponding bound on a deleted graph is used.

The original nonnegative fourth defect is

\[
 D_\beta(a,b,x,y)
 =G_{ab}G_{xy}+G_{ax}G_{by}+G_{ay}G_{bx}-g(a,b,x,y)\ge0,
\]
\[
 \sum_{a,b,x,y}\frac{w_aw_bw_xw_y}{V_R^2}
 D_\beta(a,b,x,y)=2\delta_R .
 \tag{FQD9}
\]

Each of the three Wick products in FQD9 has full weighted contraction one. These are the original ID4 identities, with all marks retained.

Fix m and put h=m+1. Let F_0 be all undirected nearest-neighbor edges with both endpoints in Lambda_h. Set

\[
 d_0=|F_0|=3(2h)(2h+1)^2,\qquad
 F_a=a+F_0,\quad F_b=b+F_0,\qquad d=2d_0 .
 \tag{FQD10}
\]

On E and for R large, the two blocks are disjoint and F=F_a union F_b has d edges. Every one of the first m original NS queries lies in F. Indeed a queried edge is incident to a current nominal charge; every odd answer changes charges only at its two endpoints. Initially all nominal charges are at a or b. Induction places every charge after k queries within graph distance k of one of those marks and the next edge's endpoints within distance k+1. The argument applies to both colors. Ordinary completion simply stops further queries.

At fixed U the original stopped record through m queries, padded by a fixed absorbing symbol after nu, is therefore a deterministic function of the two original current parity vectors on F. Its edge choices, nominal sources, deleted graph, source ratios and CR guards are determined by the retained marks and the observed prefix. The next prospective edge needed for a guard is also covered by h=m+1. No future crossing flag is added.

The second color in FQD3 is independent and identical under both laws. If mu_U and nu_U denote the first-color parity laws on F under source ab and source ab triangle xy, respectively, data processing gives

\[
 \operatorname{TV}(P_m^U,Q_m^U)
 \le \operatorname{TV}(\mu_U,\nu_U).
 \tag{FQD11}
\]

This observation is why later nominal multi-source boundaries do not need a new mixing theorem.

## 3. Exact signed-parity identities with positive normalization

For any subset J of F, write J=J_a union J_b according to the disjoint blocks and

\[
 \chi_J(\mathbf n)=(-1)^{\sum_{e\in J}n_e}
 =\chi_a(\mathbf n)\chi_b(\mathbf n).
 \tag{FQD12}
\]

Only these bounded local observables of the original positive current are used. To evaluate them, define real couplings kappa_e=-beta on J and beta elsewhere. More generally permit the finitely many couplings in F to lie anywhere in [-beta,beta].

The corresponding infinite-volume spin expectations are unambiguously defined by the bounded positive finite-edge reweighting

\[
 f_\kappa(\sigma)=
 \exp\!\left(\sum_{e=uv\in F}(\kappa_e-\beta)\sigma_u\sigma_v\right),
 \qquad
 \langle H\rangle_\kappa
 =\frac{\langle Hf_\kappa\rangle_\beta}
        {\langle f_\kappa\rangle_\beta}.
 \tag{FQD13}
\]

This is a finite modification of the actual critical free state. It requires no general signed-state uniqueness theorem.

For the sign-flipped endpoint kappa, let z=E^\varnothing chi_J. Finite-graph current expansion, followed by the fixed-source free-volume limit, gives

\[
 z=\frac{Z_\kappa^0}{Z_\beta^0}
   =\langle f_\kappa\rangle_\beta,\qquad
 E^S\chi_J=z\,\frac{g_\kappa(S)}{g_\beta(S)} .
 \tag{FQD14}
\]

The notation Z^0_kappa/Z^0_beta denotes the limit of the finite sourceless partition ratios, equivalently the displayed finite spin expectation; no infinite partition function is being divided. The finite spin partition function is 2^{|V|}Z^0. The equality in FQD14 is a signed sum identity, not a probability measure on currents with negative couplings.

Because chi_J is bounded by one and f_kappa is positive,

\[
 e^{-2\beta d}\le z\le1,\qquad
 \left|z\,\frac{g_\kappa(S)}{g_\beta(S)}\right|\le1.
 \tag{FQD15}
\]

For a single block put v_a=E^empty chi_a and v_b=E^empty chi_b. Then

\[
 e^{-2\beta d_0}\le v_a,v_b\le1.
 \tag{FQD16}
\]

For fixed sources, all denominators in these identities are positive by the original finite-path/GKS bound. The identities first hold in a finite free graph and pass because the spin reweighting and parity observables depend on finitely many edges. Original current local limits and original spin limits are the already established critical ones.

We use precisely the finite-graph M4 comparisons from the defect unit:

\[
 \left|\operatorname{Cov}_\kappa
  (\sigma_u\sigma_v,\sigma_i\sigma_j)\right|
 \le G_\beta(u,i)G_\beta(v,j)+G_\beta(u,j)G_\beta(v,i),
\]
\[
 |D_\kappa(a,b,x,y)|\le D_\beta(a,b,x,y),
 \tag{FQD17}
\]

where D_kappa is the signed model's Wick sum minus its four-point function. These are M4(1) and M4(16) with the positive comparison couplings equal to beta and |kappa_e|<=beta. Apply them in finite free boxes; positive domain monotonicity bounds the reference factors by the full original G. FQD13 then passes the signed side to the actual finite-edge modified state.

In particular, throughout a finite signed coupling path,

\[
 \left|\partial_{\kappa_e}G_\kappa(u,v)\right|
 \le G(u,e_-)G(v,e_+)+G(u,e_+)G(v,e_-).
 \tag{FQD18}
\]

The derivative identity is ordinary differentiation of FQD13. No monotonicity of a signed correlation is invoked. Ratios of signed to positive correlations can have either sign and need not be at most one.

## 4. What pair-source mixing actually supplies

The primary input is Panis, arXiv:2406.15243v2, Theorem 2.5 at beta_c in dimension three. At fixed inner radius and epsilon>0 it gives an outer radius N for independent pair-source currents with one endpoint inside and the other outside, plus independent vacuum currents. Formula (2.8) controls inside/outside event covariance and (2.9) controls replacement of the remote endpoint. There is no quantitative N<=Cn conclusion and no four-source single-current premise.

For +/-1 local observables, these event bounds give covariance error at most 4epsilon and endpoint-replacement error at most 2epsilon. Translation puts either generating endpoint at the origin. Endpoint replacement makes the scalar limits

\[
 j_a=\lim_{|y-a|\to\infty}E^{ay}\chi_a,\qquad
 j_b=\lim_{|y-b|\to\infty}E^{by}\chi_b
 \tag{FQD19}
\]

well defined, with |j_a|,|j_b|<=1. No other IIC property is needed.

For fixed m,M,r,epsilon and sufficiently large R, uniformly over U in E and J subset F,

\[
 \left|E^{ab}(\chi_a\chi_b)
       -E^{ab}\chi_a\,E^{ab}\chi_b\right|\le4\epsilon,
\]
\[
 |E^{ab}\chi_a-j_a|\le2\epsilon,\qquad
 |E^{ab}\chi_b-j_b|\le2\epsilon,
\]
\[
 |E^{ax}\chi_a-j_a|,\ |E^{ay}\chi_a-j_a|,\
 |E^{bx}\chi_b-j_b|,\ |E^{by}\chi_b-j_b|
 \le2\epsilon.
 \tag{FQD20}
\]

The same theorem yields the vacuum relation

\[
 |z-v_av_b|\le4\epsilon .
 \tag{FQD21}
\]

For FQD21 take s=2,t=1, add an independent unused pair-source current with a near and a far endpoint, and make both tested events depend only on the second, vacuum current. The dummy current cancels from every probability. Thus no unsupported t=0 case is used.

For completeness, a +/-1 observable X=2 1_E-1 gives a factor two in endpoint replacement. If Y=2 1_F-1, its covariance with X is four times the covariance of the two indicators. The marginal limits in FQD19 follow directly by the Cauchy condition (2.9). The theorem's outer radius is independent of the events. Taking the maximum radius needed for s=1 and s=2, and requiring rR>N+h, proves all bounds uniformly over the moving macropositions and all finite parity subsets. Only genuine pair or vacuum current laws appear in this step.

## 5. Uniform signed pair-ratio estimates

Put

\[
 B=e^{2\beta d},\qquad
 r_a=j_a/v_a,\quad r_b=j_b/v_b,\qquad
 h_{uv}=G_\kappa(u,v)/G(u,v).
 \tag{FQD22}
\]

The exact current identity gives

\[
 |h_{uv}|\le B,\qquad
 |r_a|,|r_b|\le e^{2\beta d_0}\le B,\qquad
 |r_ar_b|\le B,\qquad |z h_{uv}|\le1 .
 \tag{FQD23}
\]

These inequalities follow from normalization and bounded parity, including when kappa has negative edges.

By FQD20,

\[
 |E^{ab}(\chi_a\chi_b)-j_aj_b|\le8\epsilon.
\]

Using FQD21 and v_av_b,z>=B^{-1} therefore gives

\[
 |h_{ab}-r_ar_b|
 \le 8B\epsilon+4B^2\epsilon .
 \tag{FQD24}
\]

For a cross pair ax, first change only J_a. Its vacuum factor is v_a, so

\[
 \left|\frac{G_{\kappa^{(a)}}(a,x)}{G(a,x)}-r_a\right|
 \le 2e^{2\beta d_0}\epsilon.
 \tag{FQD25}
\]

Now change the couplings in J_b from beta to -beta, one at a time. Both a and x are macroscopically separated from every endpoint of those edges. FQD8 and FQD18 give an absolute change at most

\[
 2\beta |J_b|\,(2C_+^2a_R^2)
 \le4\beta d_0C_+^2a_R^2 .
\]

Dividing only by the original positive G(a,x)>=c_-a_R bounds the additional ratio error by 4 beta d_0 C_+^2 a_R/c_-. The same argument applies to ay,bx,by, with the appropriate initially changed block. For xy both endpoints are far from both blocks, so changing all edges gives

\[
 |h_{xy}-1|\le Ka_R,\qquad
 K=4\beta d\,C_+^2/c_- .
 \tag{FQD26}
\]

Set

\[
 \eta=(8B+4B^2)\epsilon+Ka_R .
 \tag{FQD27}
\]

Then, uniformly for the stated fixed parameters and sufficiently large R,

\[
 \begin{gathered}
 |h_{ab}-r_ar_b|\le\eta,\qquad |h_{xy}-1|\le\eta,\\
 |h_{ax}-r_a|,\ |h_{ay}-r_a|,\
 |h_{bx}-r_b|,\ |h_{by}-r_b|\le\eta .
 \end{gathered}
 \tag{FQD28}
\]

The path in FQD25--26 may be signed from its first step. Every derivative is controlled by M4 against the same full original G. All constants are independent of U and J at fixed m,M,r,epsilon. Nothing divides by a signed or a modified correlation.

## 6. Four-source parity comparison paid by the original defect

For each parity subset J, the exact normalizer FQD14 gives the pointwise identity on E

\[
 \begin{split}
 &\Gamma_R(U)
 \left|E^{ab\triangle xy}\chi_J-E^{ab}\chi_J\right|\\
 &\qquad=
 \frac{w_aw_bw_xw_y}{V_R^2}\,
 z\,\left|g_\kappa(a,b,x,y)-h_{ab}g_\beta(a,b,x,y)\right|.
 \end{split}
 \tag{FQD29}
\]

Here the two current laws have different source partition functions. FQD29 retains both through the common vacuum factor z and the original mark factor g_beta(a,b,x,y); no source normalizer is omitted.

Expand each four-point function as its Wick sum minus D. The expression inside the absolute value in FQD29 is

\[
 \begin{split}
 &G_{ab}G_{xy}\,h_{ab}(h_{xy}-1)\\
 &+G_{ax}G_{by}(h_{ax}h_{by}-h_{ab})\\
 &+G_{ay}G_{bx}(h_{ay}h_{bx}-h_{ab})\\
 &+h_{ab}D_\beta-D_\kappa .
 \end{split}
 \tag{FQD30}
\]

After multiplication by z, FQD23 and FQD28 bound the direct coefficient by eta. For a cross coefficient,

\[
 \begin{split}
 |h_{ax}h_{by}-h_{ab}|
 &\le |h_{ax}-r_a|\,|h_{by}|
       +|r_a|\,|h_{by}-r_b|
       +|r_ar_b-h_{ab}|\\
 &\le(2B+1)\eta .
 \end{split}
 \tag{FQD31}
\]

Multiplication by z<=1 preserves this bound. Most importantly, the defect term satisfies

\[
 z|h_{ab}D_\beta-D_\kappa|
 \le |z h_{ab}|D_\beta+z|D_\kappa|
 \le2D_\beta .
 \tag{FQD32}
\]

This last step uses both M4 and the bounded original parity observable. It does not bound |h_ab| by one.

Contract the nonnegative upper bounds over E with the original full Gaussian weights. Each Wick product contributes at most one and the defect contributes exactly at most 2delta_R before its coefficient two. Consequently every J subset F satisfies

\[
 \boxed{\quad
 \sum_{U\in E}\Gamma_R(U)
 \left|E^{ab\triangle xy}\chi_J-E^{ab}\chi_J\right|
 \le (4B+3)\eta+4\delta_R .
 \quad}
 \tag{FQD33}
\]

The shifted four-source current has only entered through the exact signed parity identity and M4's finite four-point comparison. No mixing assertion has been applied to that current.

## 7. Parity inversion and the actual sequential mismatch

Identify F_a and F_b with two fixed copies of F_0 on E. For laws mu,nu on {0,1}^d, Walsh inversion gives

\[
 \operatorname{TV}(\mu,\nu)
 \le\frac12\sum_{\varnothing\ne J\subseteq F}
       |\widehat\mu(J)-\widehat\nu(J)| .
 \tag{FQD34}
\]

Indeed each atom is 2^{-d} times the sum of its Walsh characters; summing the atomwise triangle inequality cancels the factor 2^{-d}. The empty character has zero difference. FQD33 therefore implies

\[
 \sum_{U\in E}\Gamma_R(U)\operatorname{TV}(\mu_U,\nu_U)
 \le \frac{2^d-1}{2}\left[(4B+3)\eta+4\delta_R\right].
 \tag{FQD35}
\]

It remains to relate a terminal finite-prefix TV to FD's particular sequential common kernels. This cannot be done by simply declaring their coupling to be an optimal whole-record coupling.

Fix U. At a length-k padded prefix h, let p_h,q_h be the two prefix probabilities and c_h the common alive mass starting from unit mass. The product of the minimum transition probabilities obeys c_h<=min(p_h,q_h). Write p(z|h),q(z|h) for the next-answer kernels. Directly from the triangle inequality,

\[
 \begin{split}
 &\min(p_h,q_h)\operatorname{TV}(p(\cdot|h),q(\cdot|h))\\
 &\qquad\le
 \frac12\sum_z|p_h p(z|h)-q_hq(z|h)|
 +\frac12|p_h-q_h|.
 \end{split}
 \tag{FQD36}
\]

For example when q_h<=p_h, insert and subtract p_h p(z|h) in q_h[p(z|h)-q(z|h)] and sum. Zero-mass prefixes contribute zero. After a deterministic stop both chains use the common absorbing transition and contribute no mismatch.

Summing FQD36 over length-k prefixes bounds the common mass lost at query k by
TV(P_{k+1}^U,Q_{k+1}^U)+TV(P_k^U,Q_k^U). Marginalization to a shorter prefix cannot increase TV. Thus

\[
 \sum_{k=0}^{m-1}\sum_{|h|=k}c_h v_h
 \le2m\,\operatorname{TV}(P_m^U,Q_m^U).
 \tag{FQD37}
\]

This is an upper bound for the actual sequential first-disagreement mass. It requires neither reverse Pinsker nor an expected lifetime.

Integrate under Gamma_R 1_A, use FQD11 and FQD35 on E, and use TV<=1 on its complement. The explicit promised bound is

\[
 \boxed{\quad
 \mathfrak D_A\{k<m\}
 \le
 2m\,\Gamma_R(E^c)
 +m(2^d-1)\left[(4B+3)
       \bigl((8B+4B^2)\epsilon+Ka_R\bigr)
       +4\delta_R\right].
 \quad}
 \tag{FQD38}
\]

All m,M,r,epsilon are fixed before taking R large enough for Panis's qualitative separation and FQD8. First let delta_R->0 on the assumed H family. Then R->infinity and a_R->0. At those fixed parameters the limsup in FQD38 is bounded by

\[
 2mC_H[e^{-cM^2}+r^{3/2}]
 +m(2^d-1)(4B+3)(8B+4B^2)\epsilon .
 \tag{FQD39}
\]

Let epsilon decrease to zero, M increase to infinity and r decrease to zero, still with m fixed. This proves FQD5 uniformly over A. The large constants and the unquantified Panis outer radius are not interpreted as a growing-horizon estimate.

## 8. Consequences for FD's retained region

Keep the exact FD parameters, with Lambda=delta_R^{-theta},
0<s<1/2 and q=alpha+theta/2<1. Write

\[
 \mathcal E_{R,k}
 =\{G_0(x,y)<\delta_R^q,\quad Z_k<\delta_R^s\},
 \qquad
 Z_k=\max_{\eta\ {\rm feasible}}
 g_{H_k-e_k}(S_{1,k}\triangle\eta\partial e_k).
 \tag{FQD40}
\]

These are FD's original predictable low-target/both-weak-source query tests. FD20 gives D_A(E_R)>=n_A-o(1), where n_A is the original retained crossing mass. Subtracting FQD5 yields, for every fixed m,

\[
 \boxed{\quad
 \mathfrak D_A\{k\ge m,\ \mathcal E_{R,k}\}
 \ge n_A-o(1).
 \quad}
 \tag{FQD41}
\]

For any fixed zeta>0, FQD7 and FD's initial-mass domination allow a fixed M,r with the additional initial sector restriction U in E and loss at most zeta+o(1). This localizes the initial marks, not the later query edge.

There is also a legal observable of the original record:

\[
 \sigma_m=\inf\{k\ge m:k<\nu,\ \mathcal E_{R,k}\},
 \qquad\inf\varnothing=\infty .
 \tag{FQD42}
\]

It is a predictable pre-answer hit in the unchanged CR record. FD24 applies to the test additionally masked by k>=m. If n_A>=n_0>0 and the same original initial moment bound
||xi||_{L^p(P_U)}<=B_p holds for a fixed 1<p<2, FQD41 gives eventually

\[
 \boxed{\quad
 P\{U\in A,\ m\le\sigma_m<\nu\}
 \ge\left(\frac{n_0}{2B_p}\right)^{p/(p-1)}>0 .
 \quad}
 \tag{FQD43}
\]

The event requires at least m+1 answered queries because k is the zero-based pre-answer index. It is measurable from the legitimate terminal record. No future crossing event is exposed to define sigma_m.

ID proved that the first hit of the weak-source region is usually already at index zero. FQD41 is compatible with that fact: the finite first-disagreement mass itself escapes every fixed number of initial queries. The original P hitting event in FQD43, the auxiliary finite mismatch measure, and any prospective covariance-energy capture remain different objects.

### 8.1. A deterministic diagonal delay without a rate

There is a sequence-specific strengthening with no quantitative mixing claim. Fix one of the same collapse sequences R_n, and keep its original observation stops nu_n and all original laws. Define
f_n(j)=D_{all,n}{k<j}. FQD5 gives f_n(j)->0 for every fixed positive integer j. Choose strictly increasing deterministic integers N_j>=j such that n>=N_j implies f_n(j)<=1/j, and put

\[
 m_n=\max\{j\le n:N_j\le n\},
 \qquad
 m_n=1\ \text{if this set is empty}.
\]
\[
 m_n\longrightarrow\infty,\qquad
 \mathfrak D_{{\rm all},n}\{k<m_n\}
 =f_n(m_n)\le1/m_n\longrightarrow0
 \quad(n\ge N_1).
 \tag{FQD44}
\]

Indeed for every fixed j, n>=N_j eventually makes j eligible, so m_n->infinity. For n>=N_1, the chosen m_n has N_{m_n}<=n, which gives the displayed bound. The values N_j depend only on the given sequence of original laws. Thus m_n is deterministic and independent of A or any subsequently selected predictable query class. Since D_A<=D_all, its initial-mass bound holds for every initial A as well.

More generally, let J_n be any predictable class of the same pre-answer records for which a separate proved estimate gives D_{A,n}(J_n)>=n_{A,n}-o(1), with the original retained crossing mass n_{A,n}. Subtracting FQD44 proves

\[
 \mathfrak D_{A,n}
   \bigl(\mathcal J_n\cap\{k\ge m_n\}\bigr)
 \ge n_{A,n}-o(1).
 \tag{FQD45}
\]

The deterministic extra mask k>=m_n preserves predictability. Define its first hit sigma_{J,m,n}=inf{k>=m_n:k<nu_n, (k,prefix) in J_n}, with infinity for the empty set. FD24 applies separately at each n, using the same original L<=1_A xi and the same initial moment bound B_p. If n_{A,n}>=n_0>0, then eventually

\[
 \boxed{\quad
 P_n\{U\in A,\ m_n\le\sigma_{\mathcal J,m,n}<\nu_n\}
 \ge \left(\frac{n_0}{2B_p}\right)^{p/(p-1)}>0 .
 \quad}
 \tag{FQD46}
\]

Taking J_n to be FQD40 gives the growing-index version of FQD43. This is a deterministic diagonal consequence on the chosen sequence; no rate, uniform formula in R, or macroscopic space or time scale is supplied. The physical stop nu_n and the observed current law are unchanged. The general implication FQD45--46 uses no unproved retained class: another class is admissible only once its own finite-mass lower bound has been established.

## 9. Limit order, sources and remaining scope

All parity and signed-spin identities are established first on finite graphs. For each fixed finite source tuple and finite set of flipped edges, take the existing original critical current limit and the finite-edge spin reweighting FQD13. The positive lower bound for the reweighting normalizer makes this passage immediate for each bounded cylinder observable. M4 is used only through its finite theorem and that passage.

The full Gaussian mark contractions are then performed at fixed real R; their nonnegative majorants have finite total mass by FQD2 and FQD9. Initial macrosector exclusions are controlled in the actual infinite-lattice measure. The NS policy and discontinuous CR thresholds are defined directly on that actual record; no threshold event is passed through an unspecified weak limit. Only then is the stated H/deficit-collapse sequence used, followed by the fixed-sector limits in FQD39.

The adopted proof sources and exact read scopes are:

- **P331 FD**, [ns-common-prefix-source-disagreement.md](https://github.com/TheorySwampland/ising-model/blob/6f6cab3242b246bdbd5736f7a11e0d06b87800ae/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-common-prefix-source-disagreement.md): Git blob 67162bafa166810951aa1843934fef8871031039; 21911 UTF-8 bytes, 333 LF; SHA-256 13ded3d6fbaca035766c2a851257122d5b02a95e42c60407fe79a427639ed28a. Personally read in full. Adopted FD1--10, FD16, FD20 and FD24--25, including the exact original law and finite-measure construction.
- **P331 ID**, [ns-initial-source-disagreement.md](https://github.com/TheorySwampland/ising-model/blob/6f6cab3242b246bdbd5736f7a11e0d06b87800ae/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-initial-source-disagreement.md): Git blob 83f7f9ec5c4d028ee06396e45ce5e07b7f630f88; 18033 UTF-8 bytes, 302 LF; SHA-256 0da6c83861c89458c8f50dc79cb8db7f0f578eb612495b5d2da06a6158cd92e1. Personally read in full. Adopted its explicitly stated H scope, ID3--4, ID7 and ID10. ID21 and its discussion explicitly leave the every-fixed-m extension open; the present proof addresses that stated gap by a different finite original-current route.
- **Defect M4**, [signed-energy-product.md](https://github.com/TheorySwampland/ising-model/blob/6f6cab3242b246bdbd5736f7a11e0d06b87800ae/research/critical-3d-ising-conformal-limit-defect/work/signed-energy-product.md): Git blob 4b31d0e121b4678328a042b8ca4518afc62bb4b0; 11241 UTF-8 bytes, 303 LF; SHA-256 2a3c6eef0db2f492692cfa6b7361482433ebbaad7b013b422488c223f8add4f5. Personally read in full, including its complete finite four-state proof. Only finite statements (1) and (16) are adopted; the finite-edge infinite-volume passage is proved here. The source has one historical CR at LF110, retained in these byte/hash counts, and was not modified.
- **M4 review**, [signed-energy-product-review.md](https://github.com/TheorySwampland/ising-model/blob/6f6cab3242b246bdbd5736f7a11e0d06b87800ae/research/critical-3d-ising-conformal-limit-defect/msg/signed-energy-product-review.md): Git blob ea7d2b39e8d9b95ac7eef359b0dc595babf773ef; 9803 UTF-8 bytes, 163 LF; SHA-256 05986342cb7a4136782fc46922cd8bb50e5c240f15c409275679bab60f04f6b6. Read in full as the source's own review record; it is not a review of FQD.
- **Panis**, [arXiv:2406.15243v2](https://arxiv.org/html/2406.15243v2), Theorem 2.5, formulas (2.8)--(2.9), and the local-limit construction in Theorem 3.1. Fresh primary text read covered HTML lines 252--315 and 335--369, with surrounding returned text; Theorem 2.5's statement was rechecked directly. This was not a complete Section 5 proof audit. Neither the d>=4 IIC properties nor a quantitative three-dimensional mixing radius is adopted.

The root coauthor also independently read the complete original M4 proof and checked the normalized signed-ratio and common-prefix arguments. The two authors' work is authorship, not independent review. No source unit, earlier frozen manuscript or review was changed. No simulation, numerical current enumeration or mathematical checker is needed or claimed.

FQD closes the finite-query remainder left by ID on its exact stated H/deficit-collapse scope. It does not control arbitrary late source-conditioned local laws, prove a rate for m=m(R), or identify a macroscopic active component. The original pure-power normalization, unique full-mesh non-Gaussian limit, complete OS structure and full conformal covariance remain at their previously stated unresolved frontiers. This paragraph preserves the final author freeze. Before that freeze, v1 was revised by one reviewer-required endpoint-scope clarification at LF165 and a separately authored 41-LF diagonal enhancement (FQD44–46); all 51 old display blocks were unchanged. The complete review accepts the resulting v3 with its stated hypotheses. After that freeze, a late source check found P331 P39 already proving the same fixed-horizon and nonquantitative diagonal conclusions by a different main local comparison. The [late peer and primary-source audit](../input/batch84-late-peer-primary-audit.md) records the exact P39 commit, the overlap, and the independently rechecked P38 finite-Lambda_M correction to Panis's printed (5.23). That correction preserves the fixed-local qualitative theorem used here but supplies no uniform-window estimate or rate. This canonical is an independently reconstructed M4/Walsh proof of those conclusions, with no repository-priority claim. P39 is late comparison context, not a retroactively inserted construction premise. The primary statement read and the later selected proof-step check remain distinct reading scopes. The exact raw was subsequently saved as cea1c4ae24c8aad222ea57a062780bafbf0a87cb and fully read back at 2026-10-09 05:09:15 UTC. Its separately actual complete raw-review prefix is 6bec99e60386a8207379d8df9df38315fad63c47, 36328 B /282 literal LF, SHA-256 450c5bdbe1deb74163c4a049cb1157d1e76a088f11acc5eda6ebd4450fdb17e6, read back at 2026-10-09 05:18:39 UTC. Canonical binding and repository path/tree/commit/ref publication are distinct later operations. No later theorem is inserted as a premise of the frozen proof.
