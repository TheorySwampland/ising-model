# Original NS source genealogy: one bounded source-information payment attempt

Ising 3.3.1, author derivation by `p39_vacuum_window` at root's request, 2026-10-09 UTC. Scratch only. This is neither a nonauthor review nor an adopted payment theorem. All original O1–O5 obligations remain open. The original NS policy, nominal sources, Gaussian marks, proper first-shift measure and CR observation are unchanged.

The calculation below reaches an actual original-history upper mean, with the two source normalizers retained until their exact cancellations. Its positive auxiliary-root term is not paid. In particular, annealing against the original prefix density leaves a late inverse-source factor; under the FD common density the corresponding shifted inverse-source factor remains. The source genealogy gives an exact incidence bound and a useful parity identity, but neither estimate controls that remaining mean. This is the end of this one bounded attempt, not a claim that no further proof can exist.

The finite double-root split was motivated by peer Ising 3.3.4's batch-29 DRC manuscript, read completely at the immutable pin recorded below. Its finite identity is reconstructed here from own SD's allocation argument. No peer critical-passage, RA, BT, TC, HSA or other payment chain is imported. The critical auxiliary law is constructed separately from the stated own KS input.

## 1. The actual original prefix density and nominal-source genealogy

At fixed Gaussian width R write w=w_R, V=V_G(w), G_0(x,y)=G_G(x,y), t=tanh(beta_c), and let the two ordered mark priors be the original

\[
 \pi(a,b)=w_aw_bG_G(a,b)/V,
 \qquad \pi(x,y)=w_xw_yG_0(x,y)/V.
 \tag{SG1}
\]

The original first current has source A_0={a} triangle {b}; the second is vacuum. At a legal live k-prefix beta_k of the original ordinary NS run let F_k be the k queried edges, O_{i,k} the odd queried edges of color i, H_k=G minus F_k, and

\[
 S_{1,k}=A_0\triangle\partial O_{1,k},\qquad
 S_{2,k}=\partial O_{2,k},\qquad
 n_k=|O_{1,k}|+|O_{2,k}|.
 \tag{SG2}
\]

All boundaries use symmetric difference, including coincident physical labels. Let mu_k(beta_k) be the original one-generating-pair mass of that legal live prefix, without the independent target pair. In a finite free graph, with mathcal Z the parity partition sum,

\[
 \boxed{\mu_k(\beta_k)
 =\frac{w_aw_b}{V}\,t^{n_k}\zeta_{F_k}^{2}
       g_{H_k}(S_{1,k})g_{H_k}(S_{2,k}),\qquad
 \zeta_F=\frac{\mathcal Z_\varnothing(G\setminus F)}
                   {\mathcal Z_\varnothing(G)}.}
 \tag{SG3}
\]

Indeed each fixed exposed parity pattern has its t-weight times the corresponding remaining source partition divided by the initial source partition. The generating prior cancels exactly the initial first-source correlation G_G(a,b). The next queried edge is already a deterministic function of the observed prefix, so a legal cylinder has no additional selection likelihood. Formula SG3 holds at intermediate prefixes, where both remaining source factors are generally nontrivial. At ordinary completion it reduces to SP2.

In the critical infinite graph, zeta_F means the probability of the finite event eta_F=0 under the vacuum parity law, equivalently the fixed-F finite-volume ratio limit. It is not a ratio of two infinite partition sums. The same cylinder identity and KS's fixed finite-deletion correlations give SG3 directly in the critical law. All feasible source factors in SG3 are positive. Zero-mass illegal or infeasible prefixes are omitted.

Let C_k be the union of the components of the queried odd-union graph containing the physical roots a,b. Every queried edge has an endpoint in C_k, and every odd queried edge belongs to a component attached to an original root. To prove this, at the next charged vertex use SG2: it is either an original root or incident to an earlier odd edge. A newly positive queried edge attaches its other endpoint to such a component. The induction begins at the two physical roots. In particular S_{1,k} and S_{2,k} lie in this exposed rooted set. These genealogy edges belong to F_k and have all been deleted from H_k.

For every finite vertex set U the exact source-incidence bound and parity identity are

\[
 \begin{split}
 |S_{1,k}\cap U|&\le B_k(U):=
 |A_0\cap U|+\sum_{j<k}\eta_{1,j}|\partial e_j\cap U|,\\
 |S_{1,k}\cap U|&\equiv |A_0\cap U|
              +|O_{1,k}\cap\delta_G U|\pmod 2.
 \end{split}
 \tag{SG4}
\]

Here delta_G U is the original edge boundary; queried edges are allowed in that boundary. The first line follows vertex by vertex from symmetric difference. The second is the finite graph handshake identity. They hold without a source-size, lifetime or distance estimate.

## 2. Preserve both normalizers at an actual query

Fix an actual nonbridge query e=uv before the unchanged common observation nu<=T, orienting it so u is the selected nominally charged vertex. Put H=H_k, D=H minus e, E={u,v}, X={x} triangle {y}, S=S_{1,k}, and

\[
 \begin{gathered}
 a=g_D(S),\quad b=g_D(S\triangle E),\quad
 a'=g_D(S\triangle X),\quad b'=g_D(S\triangle E\triangle X),\\
 N=a+tb,\quad N'=a'+tb',\quad
 \gamma=g_D(E),\quad g=g_D(X),\quad h=g_D(E\triangle X),\quad
 d=1+t\gamma,\\
 s=g_H(S)=N/d,\quad s'=g_H(S\triangle X)=N'/d,
 \quad s_2=g_H(S_{2,k}).
 \end{gathered}
 \tag{SG5}
\]

Both post-answer original sources and both post-answer shifted sources are feasible, since deleting a nonbridge leaves the graph components unchanged and x,y remain in one component. The exact first-color kernels, original response density and ordinary covariance decrement are

\[
 p=tb/N,\quad q=tb'/N',\quad r=N'/N=s'/s,
 \quad R_k=r/G_0(x,y),
 \tag{SG6}
\]
\[
 v_k=|q-p|=\frac{t|ab'-ba'|}{NN'},\qquad
 \Delta_k(x,y)=G_H(x,y)-G_D(x,y)
              =\frac{t(h-\gamma g)}d.
 \tag{SG7}
\]

The whole graph H is retained in every source correlation, rather than replacing it by the queried component. Thus unrelated remaining components and their source factors have not been discarded. The unchanged second-color kernel contributes zero TV and zero KL. Answered nonseparating bridges have common forced answers and zero cost; target-separating queries are excluded by T. Diagonal targets are included and have zero cost. These cases can be assigned zero auxiliary contribution below.

## 3. Reconstruct the double-root identity and its actual auxiliary law

First work on a finite free D. Use the genuine independent factorial-current law

\[
 \mathbb A_{D,E,X}=P_D^{E\triangle X,\varnothing}.
 \tag{SG8}
\]

Its integer-current pair is an auxiliary draw at this fixed prefix, not the conditional original NS pair. In its total positive support let K_u,K_v be the complete components of the physical query endpoints, let U=K_u union K_v, and let mathcal E={u not connected to v}. Isolated marked vertices are included. If x=y, the auxiliary source is E, so mathcal E is null. Otherwise, on mathcal E every formal occurrence among u,v,x,y lies in U: each component must contain an even number of occurrences of E triangle X. If x,y are distinct from u,v they split between the two root components; each cancellation with u or v puts that target occurrence in U already. In particular all auxiliary sources lie in U. This treats repeated labels without an unstated distinctness restriction.

For completeness, SD's distinguishable-copy allocation gives, for any finite source A and B=E triangle X,

\[
 g_D(A)g_D(B\triangle A)
   =h\,\mathbb A_{D,E,X}(F_A),
 \tag{SG9}
\]

where F_A means that A has even cardinality in every component of the total support, including isolated vertices. At a fixed total current with boundary B, the number of color allocations with first boundary A equals the source-independent allocation count times 1_{F_A}; summing and dividing by the squared vacuum partition gives SG9. This proof uses no log-supermodularity assertion about currents.

On mathcal E expose the two complete root components and both integer counts on every edge incident to U. All counts crossing out of U are zero. Since all auxiliary sources lie in U, the untouched exterior is exactly two independent vacuum currents on the induced D minus U. For a fixed root datum its unnormalized exterior factor is Z_empty(D minus U)^2. Thus its conditional exterior feasibility probability for S minus U is

\[
 P_{D\setminus U}^{\varnothing,\varnothing}(F_{S\setminus U})
       =g_{D\setminus U}(S\setminus U)^2,
 \tag{SG10}
\]

again by the same allocation formula with total boundary empty. If the exterior source is odd or infeasible, both sides are zero. Write g_out=g_{D minus U}(S minus U). The feasibility difference F_S minus F_{S triangle E} cancels off mathcal E. On mathcal E it is plus the exterior indicator when both root components contain an even number of S-marks, minus that indicator when both contain an odd number, and zero for different parities. In the latter case |S minus U| is odd, so g_out=0. Consequently

\[
 \boxed{ab'-ba'=h\,E_{\mathbb A}
    [\mathbf1_{\mathcal E}(-1)^{|S\cap K_u|}g_{\rm out}^{2}],
 \qquad h\,\mathbb A(\mathcal E)=h-\gamma g.}
 \tag{SG11}
\]

This establishes the signed identity with its full auxiliary normalization. It does not identify mathbb A with an original remaining-current law.

**Critical construction at a fixed prefix.** Own KS supplies the critical double-vacuum law with all support components finite almost surely, fixed finite-source parity tilts, and fixed finite-deletion cylinder convergence. The following supplies the additional root-law detail used here. In finite volume the probability that both vacuum integer currents vanish on a fixed finite deleted set F' is the square of the factorial vacuum partition ratio; the zero-field spin representation bounds it below by exp(-2 beta_c |F'|). Thus its critical limit is positive. Conditioning the original double-vacuum law on those actual zero counts gives precisely the double-vacuum law on G minus F', by cylinder convergence. Its support is a subgraph of a sample having no infinite component, so it still has none.

For any feasible fixed finite source B on G minus F', choose a finite surviving T-join Gamma with boundary B. KS's parity toggle has density product over f in Gamma of t^{1-2 eta_f}, divided by g(B); it is bounded above and below by positive constants depending on this fixed Gamma. For two currents use the appropriate independent parity tilts. Given the two parities, each double-even edge has an independent positive-support decoration of probability t^2, and the integer magnitudes have the usual source-independent conditional factorial law. Coupling the same decorations shows that the tilted support differs on at most the finite Gamma. A finite edge modification joins only finitely many previously finite components. Hence the actual auxiliary law in SG8 on D has finite root components almost surely. No uniform size or radius bound is asserted.

The possible complete finite root data with their integer incident counts form a countable set. Each fixed datum is a cylinder because its finite edge boundary is recorded as zero. Its probabilities in free boxes converge to the just-constructed critical probabilities, whose total is one. Pointwise convergence on this countable probability space therefore gives total-variation convergence of the root datum. Conditioning on any positive-probability such datum passes the exterior vacuum cylinder factorization to the critical law. For SG10 itself, apply the same finite-root-data argument to the finitely many exterior source vertices S minus U. For each fixed finite U, its exterior correlation also converges by another fixed finite deletion. The correlations are bounded by one. Finite truncation of the countable root-data space now passes SG11, including its signed bounded integrand, to the actual critical auxiliary law at this prefix. If h-gamma g=0, SD already makes the minor zero; no conditioning on a null mathcal E is made. This construction uses KS's declared critical-current ancestry, not a fresh reproof of that ancestry or the unread peer critical chain.

## 4. What genealogy actually bounds in the amplified term

Put C=h-gamma g. For C>0 define the two nonnegative fixed-prefix quantities

\[
 \begin{split}
 \Phi_k(x,y)&=E_{\mathbb A(\cdot\mid\mathcal E)}
       [\mathbf1_{\{|S\cap U|\ge2\}}g_{\rm out}^{2}],\\
 \Psi_k(x,y)&=\tfrac12 E_{\mathbb A(\cdot\mid\mathcal E)}
       [B_k(U)g_{\rm out}^{2}].
 \end{split}
 \tag{SG12}
\]

For C=0 set both to zero. The nonzero exterior weight in SG11 requires |S intersect U| even. The no-hit part has positive sign and, by ferromagnetic monotonicity after finite vertex deletion, g_out<=g_D(S)=a. Its contribution to the absolute minor is at most a^2 C. GKS gives b>=a gamma and hence N>=a d. Thus this part of r v costs at most

\[
 \frac{t a^2 C}{N^2}\le\frac{\Delta_k}d.
 \tag{SG13}
\]

For the remaining part use the absolute value only after the signed identity. SG4 gives 1_{|S intersect U|>=2}<=B_k(U)/2. Therefore the concrete local bound is

\[
 \boxed{r_kv_k\le\frac{\Delta_k}d+\Xi_k,
 \qquad
 \Xi_k:=\frac{t h}{N^2}
 E_{\mathbb A}[\mathbf1_{\mathcal E}
        \mathbf1_{\{|S\cap U|\ge2\}}g_{\rm out}^{2}]
       =\frac{\Delta_k}{d s^2}\Phi_k
       \le\frac{\Delta_k}{d s^2}\Psi_k.}
 \tag{SG14}
\]

Both normalizers were present in SG7. The N' cancellation here is exactly multiplication by r=N'/N; it is not an assumed lower bound on either source correlation.

Genealogy provides no rarity of these hits at a first-color-charged query. Specifically, if the chosen query endpoint u belongs to S_{1,k}, then U contains u and |S intersect U|>=1. Wherever g_out is nonzero this number must be even, hence at least two. On that predictable query class, whenever C>0,

\[
 \Phi_k=E_{\mathbb A(\cdot\mid\mathcal E)}[g_{\rm out}^{2}],
 \tag{SG15}
\]

and the no-hit contribution vanishes exactly. This is a fact about the actual original nominal charges and the auxiliary roots, not a rarity estimate or a counterexample.

Nor does the boundary identity in SG4 give a count of paid root crossings. An old odd queried edge entirely inside a root component contributes two incidences to B_k but zero to the boundary parity. SG4 consequently controls parity, while the positive even root-hit term in SG12 can remain. The coarse B_k<=2+2k supplies no uniform late-index moment. Most importantly, all old genealogy edges have been removed from H_k, so this genealogy is not the surviving-edge T-join certificate required by HC27.

## 5. Integrate in the original history, with every target weight retained

Define the ordinary-loss measure on original live prefixes and ordered targets by

\[
 d\mathsf L_R(k,\beta_k,x,y)
   =\mu_k(\beta_k)\frac{w_xw_y}{V}\Delta_k(x,y).
 \tag{SG16}
\]

Here all original ordinary queries are allowed when defining the measure, with Delta always the actual covariance decrement after that deletion. Its total mass is exactly

\[
 \mathsf L_R(1)
 =E_\mu\left[1-\frac{V_{H_\tau}(w)}V\right]=l_R\le\delta_R.
 \tag{SG17}
\]

This is the pathwise covariance telescope followed by the full nonnegative Gaussian target sum. It needs no expected lifetime bound. For the cost below let z_k(beta_k,x,y) be any predictable number in [0,1], set to zero outside the original nonbridge queries k<nu. Initial restrictions and target-dependent residual tests may be included in z. Since pi(x,y) R_k=(w_xw_y/V) r_k exactly, SG14 integrates to the actual original-history upper mean

\[
 \boxed{\begin{split}
 \mathcal J_R(z)&:=E_P\sum_{k<\nu}z_kR_kv_k\\
 &\le\int \frac{z_k}d\,d\mathsf L_R
       +\mathcal X_R(z)
 \le l_R+\mathcal X_R(z),\\
 \mathcal X_R(z)&:=\int z_k\frac{\Phi_k}{d s^2}\,d\mathsf L_R
 \le\int z_k\frac{\Psi_k}{d s^2}\,d\mathsf L_R.
 \end{split}}\tag{SG18}
\]

These are nonnegative extended integrals in the actual original law. In particular the display does not assert that the unrestricted R-weighted TV sum is finite. The first term is paid by the existing ordinary-loss budget; the second has not been paid.

The remaining factor can be seen without a change of law. Put zeta_{F_k+e}=mathcal Z_empty(D)/mathcal Z_empty(G); edge restoration gives zeta_{F_k}=d zeta_{F_k+e}. Substituting SG3 into the exact, pre-bound cost gives

\[
 \begin{split}
 \mathcal J_R(z)
 &=\sum_{k,\beta_k,x,y}
   \mu_k(\beta_k)\frac{w_xw_yG_0(x,y)}V\,
   z_k\frac{N'}{G_0(x,y)N}\,
             \frac{t|ab'-ba'|}{NN'}\\
 &=\sum_{k,\beta_k,x,y}
   \frac{w_aw_bw_xw_y}{V^2}
   t^{n_k+1}\zeta_{F_k+e}^{2}\,
   z_k\frac{s_2}{s}|ab'-ba'|.
 \end{split}
 \tag{SG19}
\]

The sums contain the same legal prefixes and the same target-dependent masks as SG18. In particular no target G_0 or generating G_G(a,b) has been dropped without its displayed cancellation. The corresponding unnormalized form of the positive remainder is

\[
 \boxed{\mathcal X_R(z)=
 \sum_{k,\beta_k,x,y}\frac{w_aw_bw_xw_y}{V^2}
 t^{n_k+1}\zeta_{F_k+e}^{2}\,
 z_k\frac{s_2}{s}\,h\,
 E_{\mathbb A}[\mathbf1_{\mathcal E}
  \mathbf1_{\{|S\cap U|\ge2\}}g_{\rm out}^{2}].}
 \tag{SG20}
\]

Thus original prefix annealing removes one power from the pointwise s^{-2} amplification and leaves precisely s_2/s. It has not removed the last inverse-source factor. The genealogy bound only replaces the indicator in this same weighted integral by B_k(U)/2.

For the actual original information cost there is also a direct consequence without changing any weights. At a nonbridge GKS applied to each feasible post-answer source gives

\[
 a'/a\in[g_D(X),1/g_D(X)],\qquad
 b'/b\in[g_D(X),1/g_D(X)].
\]

The log-odds difference of q and p is log[(b'/b)/(a'/a)], of absolute value at most 2 log(1/g_D(X)). The Bernoulli Jeffreys identity therefore proves

\[
 d_{\rm Ber}(q\Vert p)\le
 2\log(1/g_D(X))v_k.
\]

The unchanged prospective CR guard gives g_D(X)>=rho G_0(x,y) on every answered query. With b_{xy}=log[1/(rho G_0(x,y))], the resulting actual upper mean is

\[
 \boxed{E_P\sum_{k<\nu}z_kR_k d_{\rm Ber}(q_k\Vert p_k)
 \le2\int z_k b_{xy}
       \left(\frac1d+\frac{\Phi_k}{d s^2}\right)d\mathsf L_R.}
 \tag{SG21}
\]

The target-dependent logarithm remains inside the integral. SG17 alone does not replace it by a scale-uniform constant, and SG21 is not claimed to be o(log(1/delta_R)). No Gaussian macro envelope or alternate source prior is inserted to conceal it.

## 6. Apply to FW v2's exact retained late mass, and stop at the unpaid mean

Let L_k be FD's actual common-alive density, with 0<=L_k<=1_A min(xi,R_k). Let E^{res}_{R,k} be exactly FW v2's residual region: G_0(x,y)<delta_R^{alpha+theta/2} and both feasible prospective original-source correlations below delta_R^sigma, where 0<theta<1, 0<=alpha<1-theta/2 and 0<sigma<1/2. Here sigma denotes FW's exponent s, to distinguish it from the correlation s in SG5. Let m_R be FW27's same-family qualitative growing horizon. Set

\[
 z_{R,k}=\frac{L_k}{R_k}
     \mathbf1_{\{k\ge m_R,\ E^{res}_{R,k}\}}
 \quad(k<\nu_R),
 \tag{SG22}
\]

with zero on the zero-cost queries. This is a predictable [0,1] mask in the original law, not a new process or stopping rule. Hence

\[
 \mathcal J_R(z_R)=
 \mathfrak D_A\{k\ge m_R,E^{res}_{R,k}\}
 \ge n_A-o(1)
 \tag{SG23}
\]

by FW27, conditional on precisely that manuscript's same H/IP-H collapse family and its author-stage theorem. Formula SG18 now gives the necessary but unpaid consequence

\[
 \boxed{\mathcal X_R(z_R)\ge n_A-o(1)-l_R
                    =n_A-o(1).}
 \tag{SG24}
\]

This is not an imported peer RA conclusion. It is a direct composition of the exact original FD common measure, the stated FW v2 retained mass and the actual original mean in SG18. It remains meaningful if the positive remainder is infinite.

There is a second exact way to see the normalizer that survives for this common measure. In SG20 the factor z_k s_2/s becomes, on its indicated region,

\[
 \frac{L_k}{R_k}\frac{s_2}{s}
       =G_0(x,y)L_k\frac{s_2}{s'}.
 \tag{SG25}
\]

Thus using L rather than R has not made the inverse-source problem disappear: it retains the actual shifted normalizer s'=g_H(S_{1,k} triangle xy), along with G_0, L_k and all four original weights. Neither replacing L by its initial domination nor reweighting as a different current law is a justified payment of this mean.

The residual post-source upper bounds imply s<=(1+t)delta_R^sigma, not a lower bound on the denominator in SG18. The queried ancestry gives no surviving H_k T-join to apply HC27. SG4 and SG15 give no bound on the loss-weighted quotient Phi_k/s^2, or on the exact annealed ratio and exterior-current factor in SG20/25. In particular no bound forcing mathcal X_R(z_R)=o(1) has been obtained.

The auxiliary law here is P_D^{partial e triangle xy,0} at a varying prefix. SP9's paid hitting form is instead under P_{H_tau}^{xy,0} in the actual terminal graph, with its own G_{H_tau}(x,y) normalization and canonical completion. SG20 does not supply an identity or domination between those weighted laws. OC's original completion result moreover keeps the retained finite disagreement mass at small terminal positive-cone capture on the assumed collapse branch. An auxiliary root-hit indicator has not become an observed odd residual spin or a positive covariance trial. No same-source positive-capture lower bound is proved by this calculation.

## 7. Scope, limit order and frozen reading record

All finite identities are proved with actual sources and surviving edges. The only infinite-volume passage is the fixed-prefix construction in section 3 and the fixed cylinder identity in section 1. Original nonnegative prefix/target sums are then defined directly in the established critical law at fixed real R, so no equality of unproved infinite-horizon finite-volume expectations, uniform inverse-source estimate or lifetime moment is used. The full Gaussian target and generating weights remain in SG19–21. FW's collapse conclusion is invoked only after these fixed-R statements, and its m_R is qualitative with no asserted rate.

The exact input identities and fresh/reused scopes are in the companion JSON. In particular: own SD was previously read in full and its allocation/normalizer proof was reopened here; FD and OC were freshly read in full; HC was read at LF1–79 and LF176–318; SP at LF1–150; IH at LF1–207; KS in full; and frozen FW v2 at LF1–61 and LF250–366. FW's middle proof and its primary mixing ancestry were not newly fully audited for this attempt. Its late-mass claim is a specifically identified author input, not a review verdict by this author. KS's original primary ancestry is used at its declared established interface and was not recursively reread.

Peer DRC full read: `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/double-root-source-hit-payment-batch29.md` at main `9d7a97e419f894315d7f5bdb63cc441cda47dfc8`, 24945 B /301 LF, SHA256 `67684253f573babb6315969ecce8a8c1e50b1d43d2a9414447c716937eb57779`, Git blob `3e6d35c08f430da7f0ed970d241b08812f3c5b3d`. Only its finite root-hit split motivated this own reconstruction. No peer theorem is adopted and no unread peer dependency is silently treated as proved. All units have equal evidentiary standing.

The outcome is the explicit original-history estimate SG18/21 and the exact remaining mean SG20/25. The attempted ordinary-loss payment stops there. No canonical file, peer file, remote ref, earlier frozen draft or review is edited. Identity computations are file bookkeeping only; no numerical mathematical checker, simulation or counterexample enumeration is used. A complete nonauthor proof review would be required for any subsequent adoption of these author derivations.
