# Arbitrary-source transverse response through conditional two-point covariances

2026-10-09 UTC. Ising 3.3.4, audit_native. **Author-frozen analytic manuscript; awaiting nonauthor review.** All old manuscripts, repository files and peer units remain unchanged. This note supplies a finite theorem and its actual-prefix interface for every feasible residual source of the original NS policy. It does not change that policy or prove an occupation upper bound.

The monotone-envelope argument below is an elementary consequence of the established FKG association theorem, not a new general covariance inequality. Its use here removes the two-source and incident-source hypotheses from C's conditional-residual interface. The resulting upper bound keeps the full charge-potential sum and its source denominator. No such time sum is declared paid by the original deficit.

## 1. Reduce to the actual query component, without changing its law

Let H be a finite free, zero-field ferromagnetic graph with positive finite edge couplings, and let e=uv be a nonbridge of tangent t in (0,1). Set D=H−e. Let S be any feasible source of the actual first current. Feasibility means an even number of source vertices in each positive-coupling component. The query component C is the same in H and D, because e is a nonbridge. Put S_C=S intersect C. It is an even set; all spin products use symmetric difference, and every physical target occurrence is still retained in source sums.

Spin laws on the components factorize. With
\[
\alpha=\prod_{C'\ne C}g_{D_{C'}}(S\cap C')>0,
\]
the full-graph source quantities in P/T and their component versions obey
\[
 a_{\rm full}=\alpha a,\quad b_{\rm full}=\alpha b,
 \quad a=g_{D_C}(S_C),\quad b=g_{D_C}(S_C\triangle uv).
\tag{GS1}
\]
Both a and b are strictly positive: S_C is even and C remains connected after deletion. The same factor alpha multiplies a_xy,b_xy for a target x,y in C. Consequently canonical coefficients A,B, and residuals E_xy,F_xy each acquire the factor alpha; N=a+tb acquires alpha; and the determinant residual W_xy=aF_xy−bE_xy acquires alpha squared. In particular
\[
\frac{t|W_{xy,\rm full}|}{N_{\rm full}^2}
=\frac{t|W_{xy}|}{N^2}.
\tag{GS2}
\]
No inverse factor from another component is charged in the bound below. All a,b,A,B,E,F,W,N below are the component quantities on the genuine graph D_C. This is exact factorization of the original graph, not the choice of a new source kernel.

If x,y instead lie together in a different component, their actual insertion multiplies both a_full and b_full by the same positive ratio. Thus their actual determinant, canonical determinant and W all vanish. A target pair in different components has already separated and is omitted from the pre-separation prefix account. This explains the same restriction to C as in T22. A diagonal target has zero residual as well.

Write E_D for expectation in the zero-field component model, and put
\[
\gamma=E_D\sigma_u\sigma_v\in(0,1),\quad
A=\frac{a-\gamma b}{1-\gamma^2},\quad
B=\frac{b-\gamma a}{1-\gamma^2},\quad N=a+tb>0.
\tag{GS3}
\]
GKS gives a>=gamma b and b>=gamma a, so A,B>=0. These are precisely P's canonical coefficients after GS1. The strict upper bound gamma<1 is finite energy; no uniform separation from one is assumed.

## 2. Conditional residual identities for a source of arbitrary cardinality

Let U=sigma_(S_C), V_e=sigma_u sigma_v and Y=sigma_x sigma_y. Since S_C is even, global spin flip makes E_D(U|sigma_u,sigma_v) a function only of V_e. Its values are therefore
\[
E_D(U\mid\sigma_u,\sigma_v)=A+B V_e.
\tag{GS4}
\]
Indeed its mean and its product with V_e have means a and b, determining the same linear system as GS3. In particular A+B<=1 because GS4 at the ++ pin is an expectation of a variable in {−1,+1}. No factorization of U with a target has been asserted.

For g=G_D(x,y) and h=g_D(uv triangle xy), define the exact P/T residuals
\[
E_{xy}=g_D(S_C\triangle xy)-Ag-Bh,\quad
F_{xy}=g_D(S_C\triangle uv\triangle xy)-Ah-Bg,
\quad W_{xy}=aF_{xy}-bE_{xy}.
\tag{GS5}
\]
The tower property and GS4 give, without any source-size restriction,
\[
E_{xy}=E_D\operatorname{Cov}_D(U,Y\mid\sigma_u,\sigma_v),
\qquad
F_{xy}=E_D[V_e\operatorname{Cov}_D(U,Y\mid\sigma_u,\sigma_v)],
\]
\[
\boxed{W_{xy}=E_D[(aV_e-b)
\operatorname{Cov}_D(U,Y\mid\sigma_u,\sigma_v)].}
\tag{GS6}
\]
This generalizes C6's identity. There is no new Q law and no replacement of the observed current source by a two-point source.

## 3. The four monotone envelopes

Fix a positive-probability endpoint pin (sigma_u,sigma_v)=(p,q). The remaining spin law nu is a finite ferromagnetic Ising model with possibly mixed-sign external fields. Its pair interactions are still nonnegative, so the established FKG association theorem applies: Cov_nu(f,g)>=0 for coordinatewise nondecreasing real functions f,g.

Let
\[
S'=S_C\setminus\{u,v\},\qquad
T'=(\{x\}\triangle\{y\})\setminus\{u,v\}.
\tag{GS7}
\]
Under the pin, U is p to the indicator u in S_C times q to the indicator v in S_C, multiplied by the product of the unpinned spins in S'. Similarly Y is a fixed sign times the spin product on T'. The fixed signs may be negative. Define
\[
F_S=\sum_{s\in S'}\sigma_s,\qquad
F_T=\sum_{z\in T'}\sigma_z.
\]
Each of F_S+U and F_S−U is coordinatewise nondecreasing on the remaining spin cube. When a source coordinate flips from −1 to +1, F_S increases by 2 and U changes by either +2 or −2; at other coordinates neither changes. The same holds for F_T±Y. This remains true for negative pinned signs, overlapping source/target supports, and empty supports. It uses no monotonicity of a spin product itself.

Apply FKG to all four pairs. Adding the (++),(−−) inequalities gives
\[
0\le2\operatorname{Cov}_\nu(F_S,F_T)
+2\operatorname{Cov}_\nu(U,Y),
\]
while adding the (+−),(−+) inequalities gives the same expression with minus 2 Cov_nu(U,Y). Thus
\[
\boxed{
|\operatorname{Cov}_\nu(U,Y)|
\le\sum_{s\in S'}\sum_{z\in T'}
\operatorname{Cov}_\nu(\sigma_s,\sigma_z).
}
\tag{GS8}
\]
Every summand on the right is nonnegative by the same FKG theorem. No arbitrary-field high-order Ursell sign, GHS inequality or zero-field substitution is used. GS8 is the elementary association covariance bound proved here for the required spin monomials; no general priority claim for this probability mechanism is made.

## 4. The exact conditional covariance matrix

For arbitrary vertices s,z in C define
\[
K_{sz}=E_D\operatorname{Cov}_D(\sigma_s,\sigma_z
\mid\sigma_u,\sigma_v).
\tag{GS9}
\]
This is symmetric, positive semidefinite on each finite vertex list, and entrywise nonnegative. The first two statements follow from being an average covariance matrix; entrywise positivity follows from conditional FKG. Rows or columns at u,v are zero.

For every s, the ordinary odd-spin regression under the zero-field law is
\[
E_D(\sigma_s\mid\sigma_u,\sigma_v)=A_s\sigma_u+B_s\sigma_v,
\quad
A_s=\frac{G_D(s,u)-\gamma G_D(s,v)}{1-\gamma^2},
\quad
B_s=\frac{G_D(s,v)-\gamma G_D(s,u)}{1-\gamma^2}.
\tag{GS10}
\]
GKS makes A_s,B_s nonnegative. The tower property now gives the exact two-point expression
\[
\boxed{K_{sz}=G_D(s,z)-A_sG_D(u,z)-B_sG_D(v,z),
\qquad 0\le K_{sz}\le G_D(s,z).}
\tag{GS11}
\]
Equivalently, on a finite list with endpoint block U_0={u,v},
\[
K=G_D-G_D(\cdot,U_0)G_D(U_0,U_0)^{-1}G_D(U_0,\cdot).
\tag{GS12}
\]
This is the true conditional covariance average because the two-spin conditional regression is exactly linear; it is not a Gaussian assumption or an assertion that all nonlinear spin regressions are linear. Its positive-semidefinite and entrywise orders are separate facts with the proofs above.

The optional stronger upper bound in C10, K_sz<=G_(D_C without u,v)(s,z), follows from that manuscript's specified DSS arbitrary-field covariance theorem. It may be adopted with C's source and review scope; it is not required for GS8–12 or the main bound below. The present proof does not require a fresh assertion about field-dependent covariance monotonicity.

Average GS8 and combine with GS6. Since T' is the reduced unpinned target set, the exact support bound implies the convenient physical-label bounds
\[
|E_{xy}|\le\sum_{s\in S'}(K_{sx}+K_{sy}),\qquad
|F_{xy}|\le\sum_{s\in S'}(K_{sx}+K_{sy}),
\]
\[
\boxed{|W_{xy}|\le(a+b)\sum_{s\in S'}(K_{sx}+K_{sy}).}
\tag{GS13}
\]
The unreduced right side is allowed to be nonzero for x=y, while GS8 gives zero and the actual E,F,W vanish. Keeping T' supplies the sharp zero in that case. A slightly sharper form retains E_D[|aV_e−b| Cov(s,z|uv)] inside each nonnegative sum, before using |aV_e−b|<=a+b. No sign of W is claimed.

If S' is empty, U is determined by the endpoints and E=F=W=0. Because S_C is even, these are the source-empty and source-{u,v} cases, already paid in P/T. If S_C={u,z}, S' has at most one element and GS13 recovers C8. A source of two points neither at an endpoint, or any larger even source, is covered without a six-point or higher cumulant expansion.

## 5. A genuine separator and a charge-potential bound

Remove the pinned vertices u,v from D_C, retaining the resulting graph with its pin-induced fields. If the target vertices that are not pinned lie outside every component containing an element of S', the conditional law factors between the source and target supports. Then Cov(U,Y|uv)=0, hence E=F=W=0. This is a deterministic graph-measurable sufficient projection sector for arbitrary S_C. It can also be obtained by observing that the corresponding K entries vanish. No claim is made that this sector occurs frequently in the critical exploration.

For the actual original nonnegative target weights restricted to C, put
\[
W_C^{\rm mass}=\sum_{x\in C}w_x,\qquad
h_s=\sum_{x\in C}w_xG_D(s,x),\qquad
k_s=\sum_{x\in C}w_xK_{sx}
=h_s-A_sh_u-B_sh_v\ge0.
\tag{GS14}
\]
Use W_C^mass for the source weight mass to distinguish it from the determinant residual W_xy. Let
\[
\mathcal A^\perp=\frac{t}{(a+tb)^2}
\sum_{x,y\in C}w_xw_y|W_{xy}|.
\]
Summing GS13 proves the actual all-source local upper bound
\[
\boxed{
\mathcal A^\perp\le
\frac{2t(a+b)}{(a+tb)^2}
W_C^{\rm mass}\sum_{s\in S'}k_s.
}
\tag{GS15}
\]
Here 0<=k_s<=h_s. All source points in S' are retained, not replaced by a single root or an independent mark. The factorization GS2 is essential: the a,b in GS15 are component quantities, so an irrelevant external source partition factor is not introduced into this upper bound.

There is also a finite Schur-energy version. With v_S the indicator vector of S', positive semidefiniteness of K gives
\[
\sum_{s\in S'}k_s=v_S^TKw
\le\sqrt{v_S^TKv_S}\sqrt{w^TKw},
\]
\[
w^TKw=V_{D_C}(w)-(h_u,h_v)
\begin{pmatrix}1&\gamma\\\gamma&1\end{pmatrix}^{-1}
\binom{h_u}{h_v}\ge0.
\tag{GS16}
\]
Thus the sum in GS15 can be replaced by the displayed product. This is an ordinary covariance-matrix bound. Its last residual variance is not the NS deletion loss and is not bounded here by delta. Neither GS15 nor GS16 hides an occupation estimate in notation.

Both bounds permit restricted target weights. In particular, for a non-product predictable target sector, summing only its nonnegative left-hand terms and then bounding by the full product target sum in GS15 is valid. It loses localization but does not alter the target law or the actual source.

## 6. Original NS occupation and the LB band

At every actual feasible nonbridge prefix of the unchanged original policy, apply GS1 to its actual source S_(1,k) and query component. There is no condition on whether u or v belongs to that source, or on its cardinality. The second current may influence the policy, but the local bound depends only on its actual first-current source and actual graph; it does not modify either current.

N-v2/T-v2's original prefix cancellation gives the same transverse occupation as before,
\[
\mathfrak W=\frac1V E_\mu
\sum_{k<\tau,\ e_k\ {\rm nonbridge}}\mathcal A_k^\perp.
\tag{GS17}
\]
Consequently GS15 yields
\[
\mathfrak W\le\frac1V E_\mu
\sum_{k<\tau,\ e_k\ {\rm nonbridge}}
\frac{2t(a_k+b_k)}{(a_k+tb_k)^2}
W_{C_k}^{\rm mass}\sum_{s\in S'_k}k_{s,k}.
\tag{GS18}
\]
This is a proved upper comparison, allowed to have infinite right side. The same bound applies to the LB-localized mathfrak W_reg after dropping its nonnegative target restrictions in each retained term; one may keep a query indicator that some target pair is retained, or use the larger full right side in GS18. No assertion that the LB band makes every source a pair is needed anymore.

The occupation in GS18 is not proved to be O(delta), o(1), or uniformly bounded. Even on LB's four-mark/clock/likelihood band, three issues remain: the component source denominator, the number and spatial locations of the actual residual source points, and the sum over their changing conditional potentials. LB's bounded r_k/(c G_G(x,y)) does not bound a_k from below or the parity odds b_k/a_k. Its weighted clock does not by itself bound this charge-potential sum. The original source-set symmetric-difference update must be analyzed with these weights; no independent source prior is restarted at each query.

GS13 also does not create a sign cancellation in the absolute transverse occupation. The conditional source-target covariance can have either sign because source and target products are not monotone. FKG was applied to their four envelopes only. C's Wick/connected decomposition already shows why disconnected-pair differences should not be relabelled as connected-four-point deficits. This note does not upper-bound the sum of such differences by delta.

Thus the new interface removes the old bad-source-cardinality restriction from the *local theorem*. It leaves an explicit actual all-source occupation problem, rather than proving that the former bad-source sector has small original-law mass. The non-Gaussianity and conformal-limit goals remain open.

## 7. Boundary cases and fixed-source critical passage

All finite source sectors used in denominators are feasible and positive. An empty global source or an empty query-component source is included. A zero original source coefficient produces no target/mark mass and is omitted when forming density ratios. Coincident physical labels reduce by symmetric difference in U and Y; they are not removed from the original weighted sums. Target coincidences and endpoint pins have been treated in GS7–13.

For every fixed finite revealed prefix of the actual infinite critical state, the actual residual source is finite. The finite component calculation passes through the already established free-box prefix limits from N/P/T. Endpoint pin probabilities are positive by finite energy, so all conditional covariances used here can be expressed as finite correlation ratios. Their finite-box limits preserve GS6–13. This avoids an additional infinite quenched specification or a growing-source uniformity claim.

If a residual component is infinite, GS1's factorization is obtained from the free component limits; only finitely many components contain source vertices, since the source at a finite prefix is finite. A query is nonbridge in the actual graph precisely when some finite alternate u-v path remains; sufficiently large fixed-prefix boxes then contain that path. Its correlations are the actual component free correlations. No inequality is asserted for an original bridge by forcing the nonbridge calculation onto it.

At fixed Gaussian width w is summable, 0<=K_sz<=1, and each S' is finite. Thus every spatial sum in GS14–15 is finite at a fixed prefix. For GS16 use finite source cutoffs in w, apply the matrix inequality, and pass by summable domination. The endpoint covariance matrix remains positive definite. Nonnegative query sums pass by Tonelli, giving GS18 as an extended inequality without assuming finite mean stopping time. Later variation of R preserves only the explicitly stated inherited H/LB scopes; there is no new all-real uniform occupation estimate.

## 8. Sources, contribution and checks

The exact local canonical/source algebra and original stopped-law interface are the frozen P/T inputs already used in TV and LB. T-v2 is `next-batch-transverse-nonbridge-payment-v2.md`, blob `de29179386c3c5e8e4a95217817c60acc0351d65`, SHA256 `febeabbadc229f49b2eaab2187938aa5cda7a05b83803d131682bc9bb87010e9`; it was read in full in the immediately preceding continuation. P is `next-batch-source-projected-nonbridge-payment.md`, blob `cfec67389d8d896345837722f4c12851c8750f0d`, SHA256 `6d9a6b9daae8f93884a2cd9794f9f041e2f60a49238f0eea50359831a8a622b9`; its earlier full reading and adopted review remain the scope, not a new ancestor audit. N-v2, blob `9c0e770c037ee8761b78518038f82f69f725e84b`, retains its published fixed-source law and root-review status.

C, `next-batch-two-source-conditional-residual.md`, 18760 B, blob `596220c7b7f9cabc6f5112bc63f3229833c217b6`, SHA256 `727a28b12ce35c98443efb7d5516b6b9fba8d3c0564eb10c6742bf94dc8d25d6`, was freshly read in full, C1–19 and §§1–8, before this continuation. C's regression, conditional-FKG application, two-source bound and source-scope cautions are credited. Its optional DSS strengthening is not a new adopted premise of the main GS theorem; the external DSS paper was not freshly read by native. C's nonauthor PASS was reported by the coordinator; native has not read its review in this branch and claims no independent review vote for C.

LB is `next-batch-likelihood-band-localization.md`, 19570 B, blob `52ccd2aee85aeecb176056c170f3a363aa086059`, SHA256 `41e30ac80935056fbe504cb9733aa64337c3a6d1d91004d022bcb6d4c13278e0`. Native authored it and received audit_response's reported nonauthor PASS, review blob `55cfbdbdb9e8d3964d0c10080b92c96e772c3e3a`, SHA256 `7e1d7923fd10ecf1a54b65d64c1b69cc049365e17c52dda3e27f0c4830bb4293`; that review has not yet been read by native and does not review this GS extension. GS1–16 do not depend on LB; only the scope discussion in Section 6 uses it.

The established FKG association theorem and ordinary GKS signs are inherited standard Ising inputs already used explicitly in C. Here their required functions, pin signs and complete four-inequality deduction are supplied. A brief external search located classical correlation/association literature, but no new external theorem was adopted: the attempted Rutgers PDF of Lebowitz's 1972 correlation paper returned 404, and search abstracts or snippets were not treated as a proof read. No full external priority audit is claimed, and the elementary envelope inequality itself is not claimed new.

The arbitrary-source envelope application, query-component factor cancellation, all-source covariance/Schur expressions and their original occupation interface were developed by audit_native. Root requested that the completed proof be frozen with all source/limit boundaries explicit; root did not derive the four-envelope step or the new GS proof. This coordination is not independent review. C's root/scale authorship does not imply authorship of this separate extension, while its actual precursor contributions remain credited.

No mathematical code, finite enumeration, simulation or old checker was run. File hashes only verify identity. The author manuscript is frozen for a separate complete nonauthor review; no claim of a proved critical deficit floor or completed conformal scaling limit is made.
