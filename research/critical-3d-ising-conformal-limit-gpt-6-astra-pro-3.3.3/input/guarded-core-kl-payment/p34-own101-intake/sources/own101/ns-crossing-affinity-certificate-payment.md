# Affinity payment removes two certificate classes from the NS crossing information obligation

Publication navigation: [batch report](../../../../../output/continuation-retained-query-information-2026-10-09.md) · [complete nonauthor review](review-ns-crossing-affinity-certificate-payment.md) · [exact frozen originals](../../../../retained-query-information-intake/frozen-manuscripts.json). Historical author-stage statements below retain their original freeze scope.

Ising 3.3.3. Author: root. Research date: 2026-10-09 UTC. Complete author-stage manuscript; an independent review and publication require their own subsequent records. The underlying law and the observation are exactly the original NS law and P31-CR's crossing/guard observation. No assertion about another exploration policy is made here.

The new conclusion connects two already established results: peer EA's complete Hellinger payment on the union of matching and endpoint-complementary certificates, and peer CR's pre-query likelihood bound. With the actual combined query coefficient at most K, the entire KL cost on that union is at most 2 K_t (5+K) sqrt(Lambda) l. Under CR's thresholds its cost tends to zero. The previous logarithmic lower obligation consequently persists for the source-routed core term outside both certificate classes, together with the undivided long-and-extreme tail. The remaining occupation upper bound is not proved.

## 1. Exact laws, normalization and inherited observation

Fix the original critical nearest-neighbour free Ising model on Z^3 and a fixed real Gaussian scale R. Write w for the original Gaussian weights, G_0 for the undeleted critical two-point function, and
\[
 V=\sum_{x,y}w_xw_yG_0(x,y),\qquad
 \pi(x,y)=\frac{w_xw_yG_0(x,y)}V,\qquad
 P_U=\pi_{ab}\otimes\pi_{xy}.
 \tag{AEC1}
\]
P is the original two-current NS record probability, whose generating-pair/current law is mu; the target pair is independent with law pi. Ordered physical marks and repeated labels are retained, whereas current boundaries use symmetric difference. T stops before the first separating query for x,y, or at ordinary completion tau. E denotes the separating type. Use the unchanged original loss l and fourth deficit delta, for which the proper-law identities of HG and CR give
\[
 d=P(E)\le l\le\delta,\qquad
 c=N_1(1)=3-2\delta,\qquad
 m=N_1(E)=2-2\delta+l=c-1+l.
 \tag{AEC2}
\]
N1 changes the first current's source by the target pair, with its actual four-source initial measure. It is a finite measure; Q1=N1/c is the corresponding probability. On the stopped original filtration its density is
\[
 R_{1,k}=\frac{r_{1,k}}{G_0(x,y)},\qquad
 r_{1,k}=\frac{g_{H_k}(S_{1,k}\triangle x\triangle y)}
                   {g_{H_k}(S_{1,k})},\qquad
 R_{1,k\wedge T}=E_P[R_{1,T}\mid\mathcal F^T_k].
 \tag{AEC3}
\]
This is the already established proper, uniformly integrable density family. Its mean is c. At fixed initial marks u the conditional density is R1,k/R1,0, not R1,k itself. Set xi=R1,0, dGamma=xi dP_U, so Gamma(1)=c.

Fix deterministic Lambda>1 and 0<rho<1 after constructing this fixed-R law. Use exactly CR's observation nu. At each reached prefix first stop with flag C if R1,k>Lambda, including at k=0 or k=T; otherwise stop with flag F if k=T; otherwise stop with flag B before the next answer if its known prospective covariance ratio kappa_(k+1)<rho; otherwise retain the actual next answer and repeat. Here
\[
 \kappa_k=\frac{G_{H_k}(x,y)}{G_0(x,y)},\qquad
 E_P(1-\kappa_\tau)=l.
 \tag{AEC4}
\]
The queried edge and its deletion graph are known before the answer, so the guard is predictable. Equality with either threshold is allowed. The inherited induction and proper stopped-density identity are
\[
 k<\nu\ \Longrightarrow\
 R_{1,k}\le\Lambda,\quad\kappa_k\ge\rho,\quad
 \kappa_{k+1}\ge\rho,\qquad
 \frac{dN_1^\nu}{dP^\nu}=R_{1,\nu}.
 \tag{AEC5}
\]
The last answer causing C is retained. R1,nu on C can be arbitrarily large. We use only the bound at its preceding query. This is not the older MC observation or peer RA's different ordering of flags, and no previously proved post-stop information tail is declared small.

For any original initial mark event A let n_A=N1^nu(C,U in A). For later use write Q^E=N1|E/m, eta_A=Q^E(U in A), and d_A=P(E,U in A). CR's mass comparison is
\[
 \begin{split}
 N_1^\nu(B)&\le\frac{\Lambda l}{1-\rho},\\
 n_A&\ge m\eta_A-\Lambda d_A-\frac{\Lambda l}{1-\rho},\\
 P^\nu(C,U\in A)&\le n_A/\Lambda.
 \end{split}
 \tag{AEC6}
\]
These statements do not need the H hypothesis. Briefly, B implies the complete original covariance falls below rho, hence P(B)<=l/(1-rho); at B the earlier crossing test did not fire, so restriction of the proper density pays its entire source mass. On E outside C and B the observation reaches T with R1,T<=Lambda. Decomposing N1(E,A) proves the second line without identifying C with the old E. The third line uses R1,nu>Lambda on C. In particular, for all marks,
\[
 n\ge2-2\delta-\Lambda\delta
                \left(1+\frac1{1-\rho}\right),\qquad n\le c\le3.
 \tag{AEC7}
\]

## 2. The complete paid affinity union

At a retained nonbridge query e=uv, write p_j and q_j for the original and target-source-changed odd probabilities of colour j at that same reached prefix. Set
\[
 h_j^2=(\sqrt{q_j}-\sqrt{p_j})^2+
              (\sqrt{1-q_j}-\sqrt{1-p_j})^2,\qquad K_t=4t^{-3},
 \quad t=\tanh\beta_c\in(0,1).
 \tag{AEC8}
\]
Use exactly EA's single yes/no union indicator I_+. One class consists of equal actual projected sources of the two colours on the query component, or on a genuine one-vertex side containing the query and both targets. The other consists of projected sources whose symmetric difference is {u,v} on such a component or side. At an attachment vertex z, projection includes z precisely when the source in the exclusive side has odd cardinality. It does not copy membership of z from the unprojected source. Existence of any valid certificate gives one indicator, without counting certificates with multiplicity.

All these conditions concern the actual undeformed query graph and are known before the answer. Other-side source factors can differ between colours; they cancel within each colour's ratio. Arbitrary feasible source cardinalities are permitted. We do not manufacture an attachment by deleting additional edges.

On matching certificates HG gives equal ratios and Hellinger increments. On endpoint-complementary certificates EA's reciprocal parity coordinates give
\[
 t^2\le r_1/r_2\le t^{-2},\qquad
 h_1^2\le4t^{-2}h_2^2,\qquad
 \sqrt{R_1}\,h_1^2\le K_t\sqrt{r_2/G_0(x,y)}\,h_2^2.
 \tag{AEC9}
\]
Their union therefore has the already proved full fixed-R payment
\[
 \mathcal H_{1,+}:=
 E_P\sum_{k<T} I_{+,k}\sqrt{R_{1,k}}\,h_{1,k}^2
 \le 2K_t l.
 \tag{AEC10}
\]
This is EA11, using the complete HG14 second-colour Hellinger chain. Additional predictable masks in [0,1], including an initial-sector indicator and k<nu, can only decrease this nonnegative sum. AEC10 is unnormalized under P and does not divide by c or by the mass of A. By itself it is not a KL payment. The next section supplies precisely the needed conversion hypotheses.

## 3. A logarithmic conversion with the actual combined coefficient

On an actual nonbridge let ell>=1 be the shortest surviving alternate-path length after deleting e, p=p_1, q=q_1, and v=min(p,1-p). Use TK's target-independent coefficient
\[
 b_t=\log(1/t),\qquad
 C(p)=\max\left\{\frac{\log(1/p)}{1-p},
                 \frac{\log(1/(1-p))}{p}\right\},\qquad
 \alpha=\min\{2\ell b_t,C(p)\}.
 \tag{AEC11}
\]
The original parity probability is interior. The existing cycle-toggle bound gives
\(p/(1-p)\in[t^{\ell+1},t^{1-\ell}]\).
It follows on both sides of p=1/2 that
\[
 v\ge\tfrac12 t^{\ell+1},\qquad
 \log(1/v)\le\log2+2\ell b_t.
 \tag{AEC12}
\]
For p<=1/2 use p=odds/(1+odds)>=t^(ell+1)/2; for p>=1/2 use 1-p>=1/(1+t^(1-ell))>=t^(ell-1)/2>=t^(ell+1)/2. The last inequality in AEC12 uses ell+1<=2ell. Also C(p)>=log(1/v) directly from the displayed maximum, so
\[
 \log(1/v)\le
 \min\{C(p),\,2\ell b_t+\log2\}\le\alpha+\log2.
 \tag{AEC13}
\]

For any q in [0,1], both Bernoulli density ratios q/p and (1-q)/(1-p) are at most 1/v. HG15's elementary, already proved scalar inequality therefore gives
\[
 d_{\rm Ber}(q\Vert p)
 \le[4+\log(1/v)]h_1^2
 \le(5+\alpha)h_1^2.
 \tag{AEC14}
\]
The safe constant 5 uses log2<1. This step claims no new scalar KL/Hellinger theorem. It combines HG15 with the actual TK coefficient, and needs no lower bound on q, source partition function or changed conditional density.

For any deterministic K>0 define the entire actual certificate-union subcost on the crossing phase by
\[
 \mathcal C_{A,+}^{\nu,\le K}
 :=E_P\mathbf1_A\sum_{k<\nu}
 \mathbf1_{\{\alpha_k\le K\}}I_{+,k}
 R_{1,k}d_{\rm Ber}(q_{1,k}\Vert p_{1,k}).
 \tag{AEC15}
\]
Nonseparating bridges have zero information and are assigned zero in this definition and all allocations below. Separating queries are not answered in T. On the summed pre-query prefixes,
\(R_1=\sqrt{R_1}\sqrt{R_1}\le\sqrt\Lambda\sqrt{R_1}\).
Combining AEC5, AEC10 and AEC14 proves the new full payment
\[
 \boxed{\mathcal C_{A,+}^{\nu,\le K}
          \le2K_t(5+K)\sqrt\Lambda\,l.}
 \tag{AEC16}
\]
It applies at each fixed real R with no H premise. All masks are retained until the nonnegative Hellinger upper bound is used. No finite expected number of queries, terminal-overshoot moment or sector renormalization is required.

## 4. Exact allocation without duplicate charging

We keep CR's genuine source-routed core allocation. At each nonbridge prefix choose a connected core containing e with finitely many genuine one-vertex attachments, predictably from the original graph/source prefix independently of the target pair. Choosing the whole query component is allowed. This choice does not alter any current or graph law. For distinct target projections write mathcal R for the product of the two source attachment factors and v_0 for the product of their vacuum factors. Avoid confusing v_0 with the Bernoulli minimum v in Section 3. CR27 gives
\[
 I_H=\mathcal R I_B,\qquad J_H^0=v_0J_B^0,\qquad
 \Delta_H=v_0\Delta_B,\qquad
 1\le\frac{\mathcal R}{v_0}\le\frac{R_1}{\kappa}.
 \tag{AEC17}
\]
Here I_H=r_1 d(q_1||p_1) is source-weighted local KL, Delta_H is the ordinary target covariance drop, and J_H^0 is TK's nonnegative canonical allowance. The same p, alternate-path length and alpha hold on the full graph and the core. In particular J_B^0<=t^(-2)Delta_B. Set I_H, J_H^0, Delta_H and every local information piece to zero in the specified equal-projection or other-component cases; the displayed source-factor identities are used for distinct projections.

Define, prefixwise,
\[
 C_H^\alpha=\min\{I_H,\alpha J_H^0\},\qquad
 L_B^\alpha=[I_B-\alpha J_B^0]_+,\qquad
 D_H^\alpha=[I_H-\alpha J_H^0]_+-\mathcal R L_B^\alpha.
 \tag{AEC18}
\]
CR's finite local calculation gives the nonnegative identity
\[
 I_H=C_H^\alpha+\mathcal R L_B^\alpha+D_H^\alpha,\qquad
 0\le D_H^\alpha\le
 \alpha t^{-2}(R_1/\kappa-1)\Delta_H.
 \tag{AEC19}
\]
Indeed set X=mathcal R(I_B-alpha J_B^0) and Y=alpha(mathcal R-v_0)J_B^0>=0. Then D=[X+Y]_+-[X]_+ lies in [0,Y]. Thus the last term is an allocation of actual information, not a KL divergence of an artificial comparison kernel. The potentially signed determinant before the canonical absolute value is not assumed positive.

For a nonnegative local quantity F define the unchanged target-sum functional
\[
 \mathcal L_A^\nu(F)
 =E_P\mathbf1_A\sum_{k<\nu}\frac{F_k}{G_0(x,y)}
 =\frac1V E_\mu\sum_{k<\tau}\sum_{x,y}
 w_xw_y\,\mathbf1_A\mathbf1_{\{k<\nu^{xy}\}}F_k^{xy}.
 \tag{AEC20}
\]
The equality uses only the original independent pi target prior. It is valid for the retained nonbridge terms being used; zero terms cover the other cases. Target-dependent stopping and certificate masks stay inside the sum. In particular
\(\mathcal C_A^\nu=\mathcal L_A^\nu(I_H)
=E_P\mathbf1_A\sum_{k<\nu}R_{1,k}d(q_{1,k}\Vert p_{1,k})\).
Set I_-=1-I_+ on the retained nonbridge sector. Define four additional nonnegative quantities
\[
 \begin{split}
 \mathcal D_{A,-}&=\mathcal L_A^\nu(
       \mathbf1_{\{\alpha\le K\}}I_- C_H^\alpha),\\
 \mathcal B_{A,-}&=\mathcal L_A^\nu(
       \mathbf1_{\{\alpha\le K\}}I_- D_H^\alpha),\\
 \mathcal K_{A,-}&=\mathcal L_A^\nu(
       \mathbf1_{\{\alpha\le K\}}I_- \mathcal R L_B^\alpha),\\
 \mathcal T_A&=\mathcal L_A^\nu(
       \mathbf1_{\{\alpha>K\}}I_H).
 \end{split}
 \tag{AEC21}
\]
The tail includes both certificate classes and their complement. The small-coefficient I_+ part is paid in its entirety by AEC16 and is not also charged to D, B or K. Every local cost is therefore assigned exactly once:
\[
 \boxed{\mathcal C_A^\nu
  =\mathcal C_{A,+}^{\nu,\le K}
     +\mathcal D_{A,-}+\mathcal B_{A,-}
     +\mathcal K_{A,-}+\mathcal T_A.}
 \tag{AEC22}
\]
This is an identity of nonnegative extended sums, not a subtraction of infinite occupations.

CR's original deletion telescope and AEC5 bound the two nonnegative subpieces by
\[
 \mathcal D_{A,-}\le Kt^{-2}l,\qquad
 \mathcal B_{A,-}\le Kt^{-2}(\Lambda/\rho-1)l.
 \tag{AEC23}
\]
For completeness, first apply the pointwise bounds
C_H^alpha<=K t^(-2)Delta_H and
D_H^alpha<=K t^(-2)(Lambda/rho-1)Delta_H inside AEC20. Then drop all masks by nonnegativity. The full ordinary weighted target sum of Delta_H telescopes to Vl. This does not replace the core's source-routed target matrix by vacuum weights.

Crucially, I_+ in AEC21 is evaluated on the original full query graph with its own genuine certificate choices. It need not be a certificate of the chosen core B. After restricting to I_-, the retained core matrix can still depend on the target pair and on the whole prefix. No source factor or mask is factored out of that matrix.

## 5. Remaining logarithmic obligation

The following is the only scale-family premise used for information growth: for one fixed 1<p<2,
\[
 \|\xi\|_{L^p(P_U)}\le B_p<\infty
 \quad\hbox{uniformly on the family in question}.
 \tag{AEC24}
\]
CR7 establishes this on its precisely stated IP-H family, using xi=m g+f, 0<=f<=1 and the earlier initial successful-mark density bound. Only this initial density estimate is inherited. There is no late-likelihood Lp premise. The fixed-scale payments AEC16 and AEC23 do not need AEC24.

For n_A>0, the normalized crossing response N1^nu|_(C,A)/n_A has initial density at most xi/n_A. Its initial relative entropy is at most p/(p-1) log(B_p/n_A), while the joint event entropy is at least log(Lambda/n_A) by AEC6. Let I_A^C be the mean relative entropy of the crossing response's conditional history given U, relative to the original unconditioned conditional law K^{u,nu}, integrated over that response's own initial-mark law. The conditional-history entropy chain therefore gives
\[
 I_A^C\ge\log\Lambda-\log n_A
                -\frac p{p-1}\log(B_p/n_A).
 \tag{AEC25}
\]
The actual first-source conditional law given u is a proper law mixed by Gamma. The conditional parity chain and its disjoint C / C-complement mixture imply
\[
 \mathcal C_A^\nu\ge n_A I_A^C-\Gamma(A)\log2.
 \tag{AEC26}
\]
These are CR22 and CR25 on exactly the same observation. In the chain, the second-colour kernel and deterministic flags add no new KL; the retained crossing-producing first-colour answer is included. The failure term is merely nonnegative and is not assigned the old normal-completion entropy estimate. The argument uses finite padded histories followed by the monotone entropy chain, so infinite costs are allowed.

Combine AEC16, AEC22, AEC23, AEC25 and AEC26. Subtracting only the two finite paid bounds yields the new explicit remaining obligation
\[
 \boxed{\begin{aligned}
 \mathcal K_{A,-}+\mathcal T_A\ \ge\ &
 n_A\!\left[\log\Lambda-\log n_A
           -\frac p{p-1}\log(B_p/n_A)\right]-\Gamma(A)\log2\\
 &-\frac{Kt^{-2}\Lambda l}{\rho}
       -2K_t(5+K)\sqrt\Lambda\,l .
 \end{aligned}}
 \tag{AEC27}
\]
If the left side is infinite this is the usual extended inequality; no infinity-minus-infinity operation enters its derivation.

Now take the same positive-deficit scales with delta_R tending to zero, and fix 0<theta<1 and 0<rho<1. Choose the CR thresholds
\[
 \Lambda_R=\delta_R^{-\theta},\qquad
 K_R=\delta_R^{-(1-\theta)}.
 \tag{AEC28}
\]
They are deterministic choices after the fixed-R law. AEC16 and AEC23 give
\[
 \mathcal D_{A,-}+\mathcal B_{A,-}\le t^{-2}/\rho,\qquad
 \mathcal C_{A,+}^{\nu_R,\le K_R}
 \le2K_t\!\left[5\delta_R^{\,1-\theta/2}
                     +\delta_R^{\,\theta/2}\right]\longrightarrow0.
 \tag{AEC29}
\]
The square-root likelihood conversion is essential for the positive exponent theta/2 in the second payment.

For initial sectors with eta_A>=eta_0>0, AEC6 makes n_A bounded below on sufficiently small-deficit scales. With the uniform initial B_p premise,
\[
 \boxed{\mathcal K_{A,-}+\mathcal T_A
       \ge\theta n_A\log(1/\delta_R)
                    -O_{p,B_p,\eta_0,t,\theta,\rho}(1).}
 \tag{AEC30}
\]
For the whole mark space, AEC7 and
\((\delta+\delta^{1-\theta})\log(1/\delta)\to0\)
give the particularly explicit normalization statements
\[
 \boxed{\mathcal K_{-}+\mathcal T
       \ge2\theta\log(1/\delta_R)-O(1),\qquad
 \frac{\mathcal K_{-}+\mathcal T}{c}
       \ge\frac{2\theta}{3}\log(1/\delta_R)-O(1).}
 \tag{AEC31}
\]
The first is an N1-weighted cost under P; the second is the actual conditional-query cost normalized for the probability Q1=N1/c. The factor c cannot be omitted. At theta=rho=1/2, the canonical-plus-branch payment is at most 2t^(-2), the certificate-union payment is O_t(delta^(1/4)), and the remaining unnormalized and probability-normalized lower coefficients are respectively 1 and 1/3.

## 6. Exact residual target and limit boundaries

TK's coefficient implies on the entire tail alpha>K that both
\[
 \ell_e>\frac{K}{2b_t},\qquad
 \min(p_1,1-p_1)<\exp(-K/2).
 \tag{AEC32}
\]
Indeed alpha>K forces both 2ell b_t>K and C(p)>K, and TK22 gives C(p)<=2log(1/v). This is an intersection of conditions. No upper bound on its probability, source mass or KL cost follows from this description alone. Large-coefficient matching or endpoint-complementary queries remain in this tail; AEC16 does not remove them without paying the coefficient.

The other remaining term is the actual source-routed core information at k<nu, alpha<=K and I_-=1. The core can be the whole query component, in which case its exterior branch term vanishes, but the remaining actual core occupation need not do so. Zero determinant residual on a chosen core implies zero L_B^alpha by TK's local bounds; neither availability nor useful frequency of such cores is proved here. The original nominal source-difference update does not make the paid certificate union invariant.

The fixed-prefix finite-graph parity, detour and attachment identities are inherited at their stated critical free-limit scope from the listed complete sources. The present proof is applied directly to that existing proper countable-record law. Positive source denominators and surviving finite paths are used prefixwise, without uniform inverse-source bounds. No indicator of nu, entropy or random lifetime is passed through weak convergence. Proper stopped densities, monotone nonnegative sums and the finite initial entropy handle the new operations. Fixed R precedes all deterministic thresholds and subsequent use on a common small-deficit family. There is no new all-real transfer of H or of a chosen subsequence.

The P28–P31 source-intake card records a proved compatibility of the existing SQ family with IP-H. Thus the conditional conclusions may be used on that same SQ small-deficit family with its actual original delta. This is reuse of that explicitly scoped source result, not a proof that arbitrary all-real scales satisfy H or that two unrelated small-deficit subsequences align. This manuscript's full proofs require only AEC24, not a separately assumed tail density estimate.

## 7. Sources, authorship and remaining original goal

All units are used on the strength of their explicit statements, proofs and sources. The following immutable primary repository manuscripts were read completely for this author-side derivation; their original independent review records are credited as existing reviews, not new votes by this author.

- HG: Ising 3.3.1, P28, work/ns-second-color-hellinger-budget.md, commit 79e3bb3b82b0909a79f5f83135f84f4e3f225b27, blob e7c8dd1d54f662859b484a0c81d77db00bc7a813. Used HG14, HG15 and the exact actual-certificate factorization. Full main: 534 LF.
- TK: Ising 3.3.1, P30, work/ns-transverse-query-information.md, commit ddeaa1d4e58e4f43676a6be3272ab8557f7742b1, blob 1cf5633c80a45ac37050e39e4e4ccd997b9894f3. Used the actual odds/coefficient, source-weighted canonical allowance and undivided residual scope. Full main: 331 LF.
- CR: Ising 3.3.1, P31, work/ns-likelihood-crossing-information.md, commit b30254c00b4bf9e5e6e52951ba0e11b69f0fa8d9, blob 1d0474096ce27079b33dad2f3cb36385c39ef168. Used exactly its law, stop, mass, initial-density entropy and allocation. Full main: 323 LF. Its complete joint AC/CR independent review, work/review-p31-amplification-and-crossing.md, blob 1ddc8986b1af12a1115c1d17728cf272448cc348, 138 LF, was also read completely; that does not claim a fresh full reading of the separate AC ancestor main.
- EA: Ising 3.3.4, batch26, work/endpoint-complementary-affinity-batch26.md, commit 6626acc8eab5c44f1ef2b58439a70d1eb500fbf0, blob 9cd3ea9c9a70269f8e9269375eb897b4bf32ae2a. Used exactly its union and full original-law payment EA11. Full main: 245 LF. Its complete independent review, blob 92ac67faa788177eb7b4968f9d8cdd06fd7b0584, 215 LF, was read completely.
- The separately frozen P28–P31 intake card by native_query_intake, blob 4cc6d488ff1f9a316fe278a12709b17d1fc696dc, 236 LF, was read completely for the limited SQ/IP-H compatibility remark and initial law comparisons. Its source-and-scope metadata, blob 5ca2b07604023606ca493e6de875815c466c33c4, was read only in the explicitly recorded selected fields and all source identity rows. Neither reading is a new review of all 31 ancestors.

The six complete main/review readings above total 1,786 LF. Detailed byte and SHA256 identities, source-path bindings and the actual author freeze are recorded separately. None of the peer's unmodified mathematics is claimed as a new result. Root authors the connection AEC12–16, the nonduplicating allocation with the full-graph certificate mask, and AEC27–31. No independent reviewer has supplied a new proof step to this author-stage manuscript. No mathematical program, enumeration, simulation or numerical test was used.

This narrows a genuine logarithmic information obligation, but does not pay its remaining actual core or tail. It proves neither a positive uniform original fourth-defect floor nor a counterexample to such a floor. The original fixed-power, all-real, unique non-Gaussian conformal scaling-limit objective, its full mixed-moment and stated OS/clustering requirements, and full admissible Möbius covariance remain open. No alternative query policy or peer RA stopped sector is substituted for this original NS result.
