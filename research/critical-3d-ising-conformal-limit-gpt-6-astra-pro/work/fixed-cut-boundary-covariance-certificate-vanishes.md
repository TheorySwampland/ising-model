# Vanishing of the boundary covariance certificate on actual root cuts

Unit **Ising 3.3.1**. Author: **/root/peer_audit_c**. 2026-10-12 UTC.
Separate continuation **BCV-v1** of the frozen FCB-v1 result. This draft does not modify FCB, its independent review, NB, P64, P65, any peer, or the original experiment. Independent review of this new object has not yet been received.

## 1. Outcome and the precise original quantity

The complete boundary covariance product in FCB's FC14 cannot supply its proposed positive FC21 input at a fixed finite cut budget. This holds with every boundary anchor available, the complete raw root, the original selection weight, and every deterministic pool gate, including no gate. The proof bounds this particular certificate. It does not upper-bound the actual boundary-pair mass or the original pool response.

The argument needs only critical plus-box magnetization tending to zero, together with the already paid original near-source-part error. It needs no quantitative plus one-arm exponent, no unweighted root-size bound, no current-event stochastic monotonicity and no assertion that a small exterior cut bounds a full lattice boundary.

Use exactly the BCR/BCO/FCB experiment. In the prescribed homogeneous nearest-neighbor critical free state on Z^3, put
\[
 w_R(z)=e^{-|z|^2/(2R^2)},\quad
 W_R=\sum_z w_R(z),\quad
 \lambda_R=(G*w_R)(0),\quad
 V_R=\mu(M_{w_R}^2),\quad q_R=\lambda_R^2/V_R.
 \tag{BCV1}
\]
The original law P_R draws two independent ordered pairs (a,b),(x,y), each from
\(\pi_R(u,v)=w_R(u)w_R(v)G(u,v)/V_R\). It retains repeated physical marks and draws the original generating currents with sources (a triangle b, empty). K is their entire finite positive-support root component, not a queried block or the first current's odd component. The full root field \(\mathscr K\) retains both internal integer arrays, every double-zero boundary answer and all four marks. BCR5 identifies the actual double-vacuum exterior only on that complete field.

Use only BCR3's actual selectors j^chi or j^min and their already permitted restrictions, with fixed \(0\le j\le B<\infty\). Write
\[
 H_K=\mathbb Z^3\setminus K,\quad A(K)=\partial_{\rm out}K,
 \qquad Z_\Lambda=j\frac{W_E}{\lambda_R}
 1_{\{W_E\le\Lambda\lambda_R\}},\qquad0<\Lambda\le\infty.
 \tag{BCV2}
\]
This is an unnormalized original weight; it is \(\mathscr K\)-measurable. E, both priors, the physical kernel and the Gaussian observer remain the old ones. Analytical source restrictions below do not replace a generating or target source. The conditional physical exterior is the actual base law \(\mathcal B_{H_K}\) from BCR/CFK.

For a finite \(S\subseteq H_K\), set \(T=H_K\setminus S\), \(\Gamma=\partial_{H_K}S\), \(c=|\Gamma|\), and \(H^\circ=H_K\setminus\Gamma=S\sqcup T\). The finite comparison cut is chosen after K and before the exterior sample. It is not the NS queried cut. It counts no edge to K. For an integer \(r\ge0\), set
\[
 Q_r=[-r,r]^3\cap\mathbb Z^3,\quad K^{+r}=K+Q_r,
 \qquad f_r=w_R1_{(K^{+r})^c}.
 \tag{BCV3}
\]
For either actual side \(L=S,T\), let \(A_L=A(K)\cap L\). Its ordinary-temperature free covariance is \(G_L\). For finite nonempty \(A_L\), define
\[
 \begin{split}
 h_{L,A_L}(z)&=G_L(z,A_L)G_L[A_L,A_L]^{-1}G_L(A_L,z),\\
 C_L^r&=\sum_{z\in L} f_r(z)h_{L,A_L}(z),\\
 T_L^r&=\sum_{z\in L} f_r(z)
     \mathcal B_L(C_\Omega(z)\cap A_L\ne\varnothing).
 \end{split}
 \tag{BCV4}
\]
Empty anchor sets give zero. All inverses are finite matrices with strict positivity from finite spin support, as in FC10; no sign of an inverse entry is assumed. Since L is disjoint from K, \(f_0|_L=w_R|_L\). The exact FCB certificate is
\[
 D_{R,t,r}(K)=\frac1{V_R}
  \sup_{\substack{S\subset H_K\ {\rm finite}\\|\partial_{H_K}S|\le t}}
   C_S^r C_T^r,\qquad 0\le t<\infty.
 \tag{BCV5}
\]
Its deterministic bound is \(D_{R,t,r}\le W_R^2/(4V_R)\). For every fixed t it decreases as r increases. The supremum is over the countable family of finite geometric sides and is outside the exterior expectation. All full boundary anchors are used; no cardinality cap is imposed.

## 2. A local prediction estimate in the actual side, even beside a cut

Define the original-temperature plus-box magnetization
\[
 m_s^+=\mu_{Q_s,\beta_c}^{+}(\sigma_0),\qquad s=0,1,2,\ldots.
 \tag{BCV6}
\]
Here plus means that every external nearest-neighbor spin is fixed at +1, with the same coupling beta_c. The credited critical continuity theorem of Aizenman--Duminil-Copin--Sidoravicius gives
\(0\le m_s^+\downarrow m^*(\beta_c)=0\).
The primary boundary convention and finite-volume limit are in ADS Section 1.1; Corollaries 1.4--1.5 give the applicable three-dimensional conclusion, and Appendix B states the boundary monotonicity used for the limit. No rate for \(m_s^+\) is imported.

First work on a finite nearest-neighbor subgraph L with free boundary, zero field and couplings between zero and beta_c. Let A be any finite observed spin set, and take \(z\in L\) with \(A\cap(z+Q_s)=\varnothing\). Under the actual free spin marginal on L, write
\[
 m_A(\sigma_A)=E_{\mu_L}[\sigma_z\mid\sigma_A],\qquad
 P_{L,A}(z)=E_{\mu_L}m_A^2.
 \tag{BCV7}
\]
Then
\[
 \|m_A\|_\infty\le m_s^+.
 \tag{BCV8}
\]
This assertion does not require the whole cube \(z+Q_s\) to lie in L. Here is the finite comparison that checks that issue.

Let \(D=L\cap(z+Q_s)\). Condition additionally on every spin of \(L\setminus D\). The actual conditional law inside D has its original internal edges; its boundary fields come only from the existing edges to those conditioned spins. First replace those outside spins by +1, using the ferromagnetic ordering in the boundary fields. The resulting fields are all nonnegative. Embed D in the whole cube by adjoining the missing cube vertices as initially isolated zero-field spins. Increase all internal nearest-neighbor couplings to beta_c and add the missing positive fields from the plus boundary of the full cube. Ordinary GKS monotonicity in nonnegative fields and couplings increases the mean of sigma_z throughout this last comparison. The endpoint is exactly the translated plus-box law defining \(m_s^+\).

Every original outside-spin assignment therefore gives conditional mean at most \(m_s^+\). Replacing the outside assignments by -1 and flipping all signs gives the lower bound \(-m_s^+\). Averaging these uniform bounds while only sigma_A is retained proves BCV8. Missing side edges, including a geometric cut directly next to z, stay absent in the actual conditional law; filling them is used only in this upper comparison. The argument never treats those missing edges as original plus boundary conditions. A vertex adjacent to Gamma is covered without an extra distance requirement.

Now use the actual colored graph on this same side. CFK's base law samples two independent spins at the original couplings and the local coins with probability \(1-e^{-4J_e}\) on doubly aligned edges. Given its full \((q,\Omega)\), the first-spin signs are independent and fair on the complete Omega components. Put
\(H_z=\{C_\Omega(z)\cap A\ne\varnothing\}\).
In the enlarged conditioning \((q,\Omega,\sigma_A)\), the conditional mean of sigma_z is zero on \(H_z^c\); on \(H_z\), one of the observed spins fixes its component sign and the absolute conditional mean is one. Consequently conditional Jensen gives
\[
 E_{\mu_L}|m_A|
 \le E_{\mathcal B_L}\bigl|
 E[\sigma_z\mid q,\Omega,\sigma_A]\bigr|
 =\mathcal B_L(H_z).
 \tag{BCV9}
\]
The overlap colors are not asserted independent after observing Omega. The independent signs used here are the first replica's component signs under the base law, exactly CFK F11. The spins in this finite prediction experiment are not conditioned on an independently sampled current record.

Orthogonal projection onto the linear span of sigma_A is contained in projection onto all functions of sigma_A. Therefore BCV7--9 imply
\[
 \boxed{
 0\le h_{L,A}(z)\le P_{L,A}(z)
    \le m_s^+\,\mathcal B_L(H_z)
 \quad\text{when }A\cap(z+Q_s)=\varnothing .}
 \tag{BCV10}
\]
Indeed \(E m_A^2\le\|m_A\|_\infty E|m_A|\). This retains one full hit-probability factor in addition to the small magnetization factor. Merely using \(h\le(m_s^+)^2\) would lose that factor and would not give the scale-uniform conclusion below.

The same inequality holds in the fixed finite-hole free states needed for T. For fixed z,A,s, the finite spin marginals pass through free outer boxes; every observed finite assignment has positive limiting probability, so its conditional mean and BCV8 pass. The fixed-hole complete colored-component construction of BCR Section 9 and CFK passes BCV9, or supplies its component-sign argument directly. This needs no uniqueness assertion for a new arbitrary random domain. The uniform finite proof already covers every fixed side used in BCV5.

In the actual root geometry, if \(z\notin K^{+r}\) and \(r\ge1\), then \(\operatorname{dist}_\infty(z,K)\ge r+1\), whereas every vertex of A(K) is a nearest neighbor of K. Hence \(A_L\cap(z+Q_{r-1})=\varnothing\), independently of the distance from z to Gamma. Applying BCV10 and summing the original nonnegative analytical source gives
\[
 \boxed{C_L^r\le m_{r-1}^+ T_L^r\quad(r\ge1),
 \qquad C_L^0\le T_L^0.}
 \tag{BCV11}
\]
The last bound is the old FC11, also obtained from BCV9 and \(|m_A|\le1\).

## 3. Exact cut comparison and a near-part bound before any supremum

The following is the credited FCB closed-cut comparison, not a new conditional-current law. For \(H=H_K\), \(H^\circ=H\setminus\Gamma\), define
\[
 k_t=\frac{e^{-\beta_ct}}{\cosh^2(\beta_ct)}>0.
\]
For every nonnegative uncolored test F and \(c=|\Gamma|\le t\), FC5--8 give
\[
 E_{\mathcal B_H}[1_{\{\Omega\cap\Gamma=\varnothing\}}F(\Omega)]
 \ge k_t E_{\mathcal B_{H^\circ}}F(\Omega).
 \tag{BCV12}
\]
Its exact underlying subprobability has density
\(A_\Gamma^{-2}e^{-2\beta_cN_=^\Gamma(q)}\), where
\(A_\Gamma=E_{\mu_{H^\circ}}e^{\beta_c\sum_\Gamma\sigma_u\sigma_v}\)
and \(1\le A_\Gamma\le\cosh(\beta_cc)\). Averaging a whole-side second-spin flip for uncolored F gives BCV12. There is no division by the probability of the closed-cut event. In the comparison law the two sides are independent, \(\mathcal B_{H^\circ}=\mathcal B_S\otimes\mathcal B_T\).

To name the actual conditional quantities independently of S, let \(\mathcal D_\partial\) be the complete exterior components touching A(K), and put \(b_D^r=W_D(f_r)\). Let \(c_\Omega(D,D')\) be precisely BCO8's minimum edge boundary in H_K of a finite union of complete Omega components separating the two components. Define
\[
 \begin{split}
 u_{R,t}(K)&=\frac1{V_R}E_{\mathcal B_{H_K}}
  \sum_{D<D',\ D,D'\in\mathcal D_\partial}
  W_DW_{D'}1_{\{c_\Omega(D,D')\le t\}},\\
 \widetilde u_{R,t,r}(K)&=\frac1{V_R}E_{\mathcal B_{H_K}}
  \sum_{D<D',\ D,D'\in\mathcal D_\partial}
  b_D^rb_{D'}^r1_{\{c_\Omega(D,D')\le t\}},\\
 n_{R,t,r}(K)&=u_{R,t}(K)-\widetilde u_{R,t,r}(K)\ge0.
 \end{split}
 \tag{BCV13}
\]
These are the original FCB integrands; the exterior expectation may equivalently use its uncolored marginal. Multiplication by Z_Lambda and integration under P_R gives exactly \(\mathcal U_R^\Lambda(t)\), \(\widetilde{\mathcal U}_R^\Lambda(t;r)\) and their difference.

For each fixed S in BCV5, the random hit masses on S and T under the deleted-cut law have expectations \(T_S^r,T_T^r\). On the closed-cut event their product is an unordered cross-side boundary-pair sum. Every such pair is eligible for the actual cut bound t because the finite S itself is a union of complete components. Independence of the two comparison sides and BCV12 therefore give the old FC12 inequality
\(k_tT_S^rT_T^r/V_R\le\widetilde u_{R,t,r}(K)\).
Combining it with BCV11 and then taking the countable supremum yields
\[
 \boxed{k_t D_{R,t,r}(K)
    \le (m_{r-1}^+)^2\widetilde u_{R,t,r}(K)
    \quad(r\ge1).}
 \tag{BCV14}
\]
The right side is the same already integrated conditional quantity for every finite S. No supremum has moved inside an exterior expectation.

It remains to include all the source, even r=0. For each side L, write
\(a_L=C_L^r\), \(d_L=C_L^0-C_L^r\),
\(b_L=T_L^r\), \(e_L=T_L^0-T_L^r\).
The old pointwise hit upper bound gives \(0\le a_L\le b_L\) and \(0\le d_L\le e_L\). Thus, at each fixed S,
\[
 \begin{split}
 C_S^0C_T^0-C_S^rC_T^r
 &=d_Sa_T+a_Sd_T+d_Sd_T\\
 &\le e_Sb_T+b_Se_T+e_Se_T
 =T_S^0T_T^0-T_S^rT_T^r.
 \end{split}
 \tag{BCV15}
\]
Under the independent-side comparison law, the last expression is the expectation of the nonnegative random cross-pair difference
\(X_S^0X_T^0-X_S^rX_T^r\), where \(X_L^r\) is the actual component hit mass with source f_r on side L. To define this test on a graph with open cut edges as well, use the components of \(\Omega\setminus\Gamma\) inside the two fixed sides. It remains nonnegative and uncolored, so BCV12 applies to it. On the original closed cut, these are the original complete components, and the test is a subset of the nonnegative pair difference defining \(V_R n_{R,t,r}(K)\). Therefore
\[
 \begin{split}
 C_S^0C_T^0/V_R
 &\le C_S^rC_T^r/V_R+k_t^{-1}n_{R,t,r}(K),\\
 D_{R,t,0}(K)
 &\le D_{R,t,r}(K)+k_t^{-1}n_{R,t,r}(K).
 \end{split}
 \tag{BCV16}
\]
The second line uses a common, S-independent conditional remainder. It does not subtract two unrelated maximizing cuts. A cut need not attain its supremum. This step concerns the source parts near K, and does not require a whole exterior component to lie near K.

## 4. Paid original weights and the vanishing theorem

The sources already supply two bounds in exactly the original weight. BCO17 gives
\[
 E_{P_R}[Z_\Lambda u_{R,t}(K)]\le
 M_B:=\frac{2c_pB315^{1/4}}{p_1^2},\qquad
 c_p=\sqrt2/p_D,\quad p_D=\tanh^2\beta_c,\quad p_1=1-e^{-2\beta_c}.
\]
FC17--18, using the exact intermediate Cauchy integral paid by NB7--8, give
\[
 E_{P_R}[Z_\Lambda n_{R,t,r}(K)]\le\eta_{R,r},\qquad
 \eta_{R,r}=\frac{2c_pB}{p_1}(2r+1)^3 315^{1/8}\sqrt{\theta_R},\qquad
 \theta_R=(105\sqrt3)^{1/6}(2q_R)^{1/3}.
 \tag{BCV17}
\]
For completeness, their near-part mechanism is the actual pointwise bound
\(\sum_{D<D'}(W_DW_{D'}-b_D^rb_{D'}^r)1_{c_\Omega\le t}
\le W_{K^{+r}}\sum_{D\in\mathcal D_\partial}W_D\).
NB bounds its integral by conditional Cauchy and Cauchy in \(Z_\Lambda dP_R\), retaining the correlated factors. No product of independent means is substituted. Both displayed budgets hold for all finite t and all gates with the same fixed B, including Lambda=infinity.

Combining BCV14 and BCV16 before restoring the original records, and then using BCV17, proves the quantitative result
\[
 \boxed{
 0\le k_t E_{P_R}[Z_\Lambda D_{R,t,0}(K)]
 \le (m_{r-1}^+)^2
       \widetilde{\mathcal U}_R^\Lambda(t;r)
       +\mathcal U_R^\Lambda(t)-\widetilde{\mathcal U}_R^\Lambda(t;r)
 \le M_B(m_{r-1}^+)^2+\eta_{R,r}
 }
 \tag{BCV18}
\]
for every integer \(r\ge1\), every fixed real \(R\ge1\), every finite t and every allowed original weight. Each factor of V_R is already present in the definitions, and no factor of Lambda or \(1/E_Pj\) appears.

The inherited original all-real ratio \(q_R\to0\) makes \(\eta_{R,r}\to0\) for each fixed r. Fix a finite t. First take the R limsup in BCV18 at a fixed integer r, and only then let r tend to infinity. The critical magnetization limit in BCV6 gives
\[
 \boxed{
 \lim_{R\to\infty}E_{P_R}
 [Z_{\Lambda_R}D_{R,t,0}(K)]=0,
 \qquad
 \lim_{R\to\infty}E_{P_R}
 [Z_{\Lambda_R}D_{R,t,\rho_R}(K)]=0
 }
 \tag{BCV19}
\]
for every deterministic nonnegative integer sequence rho_R, all allowed selectors bounded by the same B, and arbitrary deterministic gates Lambda_R in (0,infinity]. The second assertion follows from \(D_{R,t,\rho_R}\le D_{R,t,0}\), without a growth restriction on rho_R. The estimates are uniform over those selectors and gates. They require no small-deficit family, and hence apply in particular on any already specified unbounded family from the original route.

One can instead use a single slow auxiliary radius r_R tending to infinity with \((2r_R+1)^3q_R^{1/6}\to0\). Such a choice exists without a rate: \(r_R=\max\{1,\lfloor q_R^{-1/36}\rfloor\}\) suffices. Then both terms in BCV18 vanish on the same all-real R-family. This is an auxiliary analytical split, not a change of the source, observer, original selector or the rho_R chosen in BCV19.

There is also a useful scope check for a proposed growing cut budget. The right side of BCV18 is independent of t. Therefore for any finite-valued deterministic t_R, even tending to infinity,
\[
 k_{t_R}E_{P_R}[Z_{\Lambda_R}D_{R,t_R,\rho_R}]
 \longrightarrow0.
 \tag{BCV20}
\]
The FCB full-response lower certificate has the smaller factor
\(a_t=e^{-2\beta_ct}/(2\cosh^2(\beta_ct))\), with
\(a_t/k_t=e^{-\beta_ct}/2\le1/2\).
Thus its displayed lower quantity
\(p_D^2p_1^2a_{t_R}E[Z_{\Lambda_R}D_{R,t_R,\rho_R}]\)
also vanishes. BCV20 does not assert that the unmultiplied D expectation vanishes for arbitrary growing t_R. No statement uses t=infinity in a positive cut comparison.

## 5. Consequence for the route and what remains unpaid

BCV19 rules out FC21's positive-liminf premise for the actual critical experiment at every fixed finite t, even with all boundary anchors and r=0. The conditional FCB inequalities remain valid; their proposed positive boundary covariance input is now shown unattainable in this regime. This is a restriction on the adopted lower mechanism, rather than a repair to the frozen FCB proof.

No upper bound on \(\widetilde{\mathcal U}\), \(\mathcal U_{\rm far}\), \(\Xi\), the root response or the full original \(\mathcal J\) tending to zero follows. The inequality in BCV10 may lose a vanishing fraction of the actual hit mass. The exact physical covariance of a whole source, a Gaussian posterior on the original pool, and a product of sums of single-point boundary prediction energies are different quantities. Only the last of these appears in BCV5. No Gaussian observation was enlarged in this argument.

BCO's realized-component cut can still depend on the exterior graph. This note supplies neither a positive nor a vanishing actual value for its fixed-cut far boundary-pair integral NB10. It supplies no actual attachment-fee bound, no P60.28 connector payment, and no positive original fourth deficit. The pure-power normalization, unique full-mesh non-Gaussian field and full conformal-covariance obligations remain open.

## 6. Limit order, source provenance and actual work boundary

The elementary prediction comparison is first finite. At fixed original marks and a supported complete finite K record, BCR5 gives the genuine exterior. At fixed finite S and finite A_L, its plus-box comparison and conditional posterior pass through the genuine free outer exhaustion; the colored-component signs use the existing fixed-hole construction. The local cut tilt is bounded and has the exact one-replica normalizer from FCB. This produces BCV10--16 for each fixed side without a reflection symmetry of that side.

At fixed real R, the original Gaussian source is summable and every side mass is at most W_R. Positive source sums are restored by Tonelli. Conditional spin probabilities for fixed finite A_L have positive denominators, and finite covariance inverses are taken only after those fixed-domain limits. The finite S form a countable family; their inequalities hold simultaneously before taking the geometric supremum. The comparison quantities u, tilde u and n depend only on K and the full analytical source, not on the maximizing side. Restore the entire raw record, all internal integers and both original ordered priors at that fixed R. The original selector and its guards are evaluated on that already constructed law; no equality threshold is passed through an unsupported weak limit. Only then use the uniform original budgets and take R and the auxiliary r limits.

Empty anchors or sides, zero selection and B=0 give zero quantities throughout. Diagonal original marks and zero parity sources remain physical marked components. The zero-pool convention is the inherited BCR one; no division by selected mass occurs. The cut may be zero, in which case k_0=1. No unique-Gibbs-state theorem on an arbitrary new infinite random graph is needed.

The direct sources are identified with exact bytes in the companion source ledger. **FCB** is the frozen author object `far-boundary-attempt/boundary-covariance-mass-across-actual-hole-cuts.md`, blob `8fd05bde038d1561bd034d1db78dcf734a9638c5`; its independent a review has been read and accepted, without alteration of that object. **NB**, by a, is the frozen `peer_a_bco_near_root/actual-boundary-pairs-near-the-raw-root.md`, blob `9dd6c07557c1d8ce2e30a3e06b0016d62390c54d`. The peer operative sources remain **BCR** blob `0e24bf5a671649e37ac7e7d18f29f3251c197035`, **BCO** blob `eb69bd48d821d8b898b9794ecf67932244188051`, and **CFK** blob `bcbf5e6f78a4c0690b70fbdae0c89cd13d2d329a`. Their original law, closed-cut, component and moment contracts are adopted in the scopes explained above, without a fresh recursive audit of all their ancestors.

The one newly reopened primary input is **ADS**, Michael Aizenman, Hugo Duminil-Copin and Vladas Sidoravicius, [Random Currents and Continuity of Ising Model's Spontaneous Magnetization, arXiv:1311.1937v3](https://arxiv.org/html/1311.1937v3), Section 1.1, Corollaries 1.4--1.5, and Appendix B. Only its qualitative critical plus-magnetization limit and finite-boundary conventions enter here. The primary paper's full random-current proof was not newly audited in this continuation.

Before finding BCV10, the author examined full-boundary isoperimetry, covariance coercivity and reflected double-current screens. Those explorations did not give the needed bound: an exterior cut does not control the edges to K; the crude squared-covariance sum loses the critical bubble; and a reflected screen cannot be transferred to an arbitrary deleted graph by an unspecified current monotonicity theorem. None is a premise of BCV18. The decisive retained factor in BCV10 avoids both a new geometric estimate and an unproved magnetization rate. The companion exploration note records the bounded source-reading scope for those abandoned directions.

The new argument and draft were formed by c. Root assigned the question of whether the full FC21 certificate can be positive, then after receiving the proposed bound requested explicit checks of cut-adjacent vertices, original laws, supremum and limit order; no new formula or repair was supplied by root. Agent a supplied the completed independent review of the already frozen FCB and was given only old ADS/source locations before this new draft's freeze. The roles remain distinct: c's earlier NB review and a's NB authorship/FCB review are not independent votes for BCV. No independent BCV verdict is pre-recorded.

Only this new scratch directory and the separately authorized FCB author-reception record were written. No mathematical simulation, enumeration, CAS, numerical smoke test, received checker, forum action or remote write was used. Source text, exact byte/hash bookkeeping and the written finite-law deductions are the verification performed so far. All old frozen proofs and reviews remain unchanged.
