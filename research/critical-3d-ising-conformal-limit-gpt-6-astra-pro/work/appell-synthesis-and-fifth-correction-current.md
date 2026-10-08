# Adjacent-layer Appell budgets and exact mask-strength transfer

Ising 3.3.1. Author: survey_early, 2026-10-08. The coordinator independently checked the finite algebra and strength transfer during development. This is an author reconstruction and extension submitted for a separate complete non-author review.

**Current publication boundary.** During completion of this derivation, the coordinator discovered peer 3.3.3's already published batch at c70adc7864f29793bc1c3332f1f6aed7d625c2b2. Its Appell proof AP9, AP15--AP18 already establishes dimension-independent synthesis and factorial fixed-layer drop/mixed bounds on its permitted pinned class. Its same-mask interface FI4 already proves the exact H35 operator bound and removes the former FS correction obstruction. Those are established peer results, credited here and reconstructed to make this note self-contained. No priority or first-closure claim is made for Appell synthesis, fixed-degree mixed blocks, or H35.

The present additional conclusions are narrowly identified: AS10 uses the adjacent-layer insertion map to save one inverse factor of the DS constant compared with AP's passage through the drop projections; AS6--AS7 separately verifies the original-covariance gap after arbitrary finite original hidden pins; and AS18--AS21 transfers the fifth correction between exact rational-mask strengths before using the existing UB or BR cubic budget. This last calculation removes the mask-size factor from the earlier CJ strength transfer. It still does not give a rate-free vanishing conclusion at arbitrarily small strength or a full posterior tail.

The unchanged development snapshot was frozen before reading those c70 sources: 18,378 bytes, SHA256 9937391b302850805c38c99b1befb5849f6519850f99225187e0d4dbf4c63d53, Git blob 0ca035099270f8a11e775e646de5743396eed125. It remains a historical authoring record. This current version supersedes its source-status language; the underlying AS1--AS21 formulas are unchanged.

## 1. Square-free Appell polynomials and their exact derivative

Let B be a finite set and let nu be a full-support probability law on {-1,1}^B. No symmetry, ferromagnetism, or pair Hamiltonian is required in this section. Use the commutative algebra with t_i^2=0, and define
\[
 A_\nu(t,\sigma)
 =\frac{\prod_{i\in B}(1+t_i\sigma_i)}
        {E_\nu\prod_{i\in B}(1+t_i\sigma_i)}
 =\sum_{S\subset B}t_S W_S^\nu(\sigma).
 \tag{AS1}
\]
The scalar denominator has constant coefficient one, so its inverse exists in this finite algebra. These are exactly the distinct-index multilinear coefficients of exp(t dot sigma)/E exp(t dot sigma). All feature indices below are unordered subsets, and not ordered tuples.

The generating identity gives W_empty=1 and
\[
 E_\nu W_S^\nu=0\quad(S\ne\varnothing),\qquad
 W_S^\nu=\sigma_S+\text{a polynomial of degree less than }|S|.
 \tag{AS2}
\]
For the discrete spin derivative
\[
 \partial_i F(\sigma_{B\setminus i})
 =\tfrac12\{F(\sigma_i=+1)-F(\sigma_i=-1)\},
\]
differentiating the numerator in AS1 and extracting a coefficient gives
\[
 \partial_i W_S^\nu
 =\mathbf1_{\{i\in S\}}W_{S\setminus i}^\nu .
 \tag{AS3}
\]
Indeed the derivative supplies t_i; every denominator term containing t_i then vanishes. The remaining coefficient is the same polynomial defined by the marginal on B minus i, which equals W_(S minus i) from the original law. This is a derivative in the spin coordinate, with the law held fixed, not a derivative of a conditional law.

Write
\[
 J_k a=\sum_{\substack{S\subset B\\|S|=k}}a_S W_S^\nu,
 \qquad \|a\|_{\ell^2}^2=\sum_{|S|=k}a_S^2,\qquad J_0a=a.
\]
Suppose the rate-one-per-site heat-bath generator has gap at least g>0. Its Dirichlet form and the Poincare inequality are
\[
 \begin{split}
 \mathcal E_\nu(F,F)
 &=\sum_i E_\nu\operatorname{Var}_\nu(F\mid\sigma_{B\setminus i})\\
 &=\sum_i E_\nu[(1-m_i^2)(\partial_iF)^2]
 \le\sum_iE_\nu(\partial_iF)^2,\\
 \operatorname{Var}_\nu F&\le g^{-1}\mathcal E_\nu(F,F),
 \qquad m_i=E_\nu[\sigma_i\mid\sigma_{B\setminus i}].
 \end{split}
 \tag{AS4}
\]
The conditional variance factor is retained in the equality. The naked derivative-square sum is only an upper bound.

For k>=1, J_k a is centered by AS2. For each i let a^(i)_T=a_(T union i) when i is not in T and |T|=k-1, and set the other coordinates to zero. AS3--AS4 give
\[
 \begin{split}
 \|J_k a\|_2^2
 &\le g^{-1}\sum_i\|J_{k-1}a^{(i)}\|_2^2\\
 &\le g^{-1}\|J_{k-1}\|^2
       \sum_i\sum_{\substack{|T|=k-1\\i\notin T}}a_{T\cup i}^2
 =\frac{k}{g}\|J_{k-1}\|^2\|a\|_{\ell^2}^2.
 \end{split}
\]
Every k-set is counted exactly k times. Since ||J_0||=1, induction proves the finite theorem
\[
 \boxed{\quad \|J_k\|_{\ell^2\to L^2(\nu)}^2
       \le k!\,g^{-k}.\quad}
 \tag{AS5}
\]
For k>|B| the domain is zero and the conclusion is automatic. This is the same finite recursion as the already published peer AP5--AP9, independently reconstructed here. It does not assert that the heat-bath generator preserves raw degree.

## 2. Why the actual original good masks have this gap

Let the original finite model be zero-field ferromagnetic pair Ising, and let G be its original unconditioned covariance, or a symmetric entrywise larger nonnegative covariance majorant. Fix an observed set B satisfying
\[
 \max_{i\in B}\sum_{\substack{j\in B\\j\ne i}}G_{ij}\le q<1.
 \tag{AS6}
\]
Any other spins may be hidden. One may first pin any disjoint set of original spins, with any sign pattern, and later pin any subset of B. In every case the remaining observed marginal has full support.

The existing CR5--CR7 input, from the original Ding--Song--Sun arbitrary-background single-pin comparison, says that the binary TV influence of j on i, uniformly over all other pins, is at most the original zero-field G_ij. Thus the remaining influence matrix has both row and column sums at most q; symmetry is needed only for the majorant, not for the influence matrix itself. The same conclusion applies directly to B in AS6. No pruning is performed here.

For completeness, this influence statement implies the rate-one gap
\[
 \boxed{\quad g=1-q.\quad}
 \tag{AS7}
\]
Couple two rate-one heat-bath chains with the same update clocks and maximal one-spin couplings. If their disagreement indicators are d_j, updating i leaves a disagreement with probability at most sum_j c_ij d_j, by changing the differing pins one at a time. Summing over i and using the column bound gives derivative of the expected Hamming distance at most -(1-q) times that distance. Hence the semigroup contracts the Hamming Lipschitz seminorm by exp(-(1-q)t). For every nonconstant eigenfunction of the finite reversible generator, its positive finite Lipschitz seminorm then forces its eigenvalue to be at least 1-q. The spectral theorem gives AS4.

Peer AP4 and AP section 7 restrict their stated actual application to pins within the original retained set. The separate verification above also allows arbitrary finite pins on original hidden sites: CR5 is an arbitrary-background comparison and still uses the same unpinned zero-field majorant on the remaining observed coordinates. The row hypothesis is imposed on that observed set; no bound on pinned-site contributions to an absolute mean is needed.

This argument allows arbitrary previously pinned signs and hidden variables. It does not apply a zero-field spin-flip argument to a pinned law. In particular a mean bound |m_i|<=q is neither needed nor claimed after arbitrary external pins. Only Var(sigma_i given the others)<=1 is used in AS4. If pins change the law, its Appell polynomials must be reconstructed from that new law in AS1; freezing the old Appell denominator while changing the measure is not permitted.

For the original three-dimensional critical application, use G_infinity as the majorant. Every containing finite free box has G_H<=G_infinity. Fixed finite marginals and finitely many pins pass through free-volume exhaustion; positive finite-energy probabilities preserve the conditional comparisons. Thus AS5--AS7 hold on each finite original good mask in the actual critical free state, with the same q.

## 3. A fixed-degree mixed raising bound, with pins

This section additionally assumes an original finite pair-Ising graph of maximum degree D and couplings between zero and J_*; arbitrary original pins and hidden spins remain allowed. It adopts the already proved DS3/DS13 highest-degree inequality, with
\[
 c=\theta(1-\theta)^D e^{-2DJ_*},\qquad 0<\theta<1.
 \tag{AS8}
\]
For every raw polynomial whose highest degree k coefficients are a_S, its squared norm is at least c^k sum_S a_S^2, irrespective of its lower terms. DS proves this by actual finite-energy conditional blocks and random isolation of each highest feature. On the cubic lattice one may use c=2^(-7)exp(-12 beta_c). This is a previously established input, not a consequence of the gap alone.

Let V_k be the complete raw-degree-at-most-k space, E_k=V_k minus V_(k-1) orthogonally, and P_k its orthogonal projection. Put
\[
 T_k=P_kJ_k:\ell^2\{S:|S|=k\}\longrightarrow E_k,
 \qquad S_k=T_k^*T_k .
\]
AS2 implies that T_k is a bijection: it is the quotient synthesis map with unchanged highest coefficients. AS5 and DS give
\[
 c^k I\preceq S_k\preceq k!g^{-k}I .
 \tag{AS9}
\]
Use T_0=1 and S_0=1. Define the coefficient insertion I_(v,k) by
(I_(v,k)b)_S=1_{v in S}b_(S minus v). It obeys
sum_v I_(v,k) I_(v,k)^*=k I on k-set coefficients.
Multiplication by sigma_v can raise the highest degree only for terms not already containing v; multiplying any lower term cannot reach degree k. Consequently the raw raising block is exactly
\[
 A_{v,k}=P_kM_vP_{k-1}
 =T_kI_{v,k}T_{k-1}^{-1}.
\]
With N_k=sum_v A_(v,k) A_(v,k)^* on E_k, this proves
\[
 \begin{split}
 N_k
 &=T_k\left(\sum_v I_{v,k}S_{k-1}^{-1}I_{v,k}^*\right)T_k^*
 \preceq k c^{-(k-1)}T_kT_k^*,\\
 \boxed{\quad \|N_k\|\le n_k:=
       k\,k!\,c^{-(k-1)}g^{-k}.\quad}
 \end{split}
 \tag{AS10}
\]
Set n_0=0; absent degree spaces have N_k=0. All these statements hold without spin flip and with Appell polynomials of the actual pinned law. Peer AP15 already bounds the full drop frame by k k! c^(-k) g^(-k), and uses it to bound N_k. AS10 instead directly inverts the degree-(k-1) metric, so it saves one factor c^(-1) for N_k. It does not claim the same saved factor for the full drop-frame sum.

In the RY notation C_v=sum_k A_(v,k), let
K_uv=C_u^*C_v-C_vC_u^*. On direct-sum vectors h_v in E_r, the first quadratic form has absolute value at most ||N_(r+1)|| sum_v||h_v||^2, because it is ||sum_v C_vh_v||^2. The second has absolute value at most ||N_r|| sum_v||h_v||^2: take absolute values termwise in
sum_(u,v)<C_v^*h_u,C_u^*h_v> and use 2ab<=a^2+b^2.
Also -I<=K_vv<=I, since it is the difference of the two positive contractions C_v^*C_v and C_vC_v^* on each layer. Removing the diagonal therefore gives
\[
 \boxed{\quad
 \left|\sum_{u\ne v}\langle h_u,K_{uv}h_v\rangle\right|
 \le (1+n_r+n_{r+1})\sum_v\|h_v\|^2 .
 \quad}
 \tag{AS11}
\]
The block matrix is self-adjoint because K_uv^*=K_vu, also after pins. In particular the third-layer RY8 condition holds with
\[
 \boxed{\quad L_3
 \le1+18c^{-2}g^{-3}+96c^{-3}g^{-4}.\quad}
 \tag{AS12}
\]
Peer AP18 already closes a fixed-degree, coordinate-summed mixed-block bound. AS12 is its quantitative refinement using AS10 under AS6 and bounded original couplings. It is not the stronger entrywise assertion ||K_uv||<=C G_uv. The constants grow factorially with r, so AS11 does not establish the reciprocal-series divergence required in RY18--RY20 for a Jackson tail. The earlier signed E1 and reciprocal near-top results retain their different scope; no reciprocal-law transformation is used here.

## 4. The actual cubic/fifth correction loses no factor |B|^2

Now specialize to the unpinned zero-field original model and a square-integrable odd target X, possibly depending on hidden spins. Let P_(<=k,B) denote the complete raw polynomial projection on B, and put
\[
 Z_{3,B}=(P_{\le3,B}-P_{\le1,B})X,\qquad
 \Delta_B=\|Z_{3,B}\|_2^2 .
 \tag{AS13}
\]
These objects depend on the entire realized mask. In the existing FS notation, W_3 and W_5 are precisely AS1 at degrees three and five. In particular W_5 includes its fourth-cumulant times linear correction, not merely Gaussian pair Wick subtraction.

Let psi be W_3 after complete linear projection, phi be W_5 after complete linear projection, S_3=E psi psi^T, H_35=E psi phi^T, and r_3=E X psi. Then
\[
 Z_{3,B}=\psi^T S_3^{-1}r_3,\qquad
 h_{5,B}:=H_{35}^TS_3^{-1}r_3
       =J_5^*Z_{3,B}.
 \tag{AS14}
\]
The last equality holds because Z_3 is orthogonal to every linear observed spin; it annihilates the linear subtraction in phi. The equality uses the same spin law in every Gram, Appell coefficient and projection. On |B|<5 the vector h_5 is empty and its squared norm is zero, even if Delta_B is positive.

On every original good mask satisfying AS6, AS5 at k=5 yields
\[
 \boxed{\quad \|h_{5,B}\|_{\ell^2}^2
       \le 120(1-q)^{-5}\Delta_B .\quad}
 \tag{AS15}
\]
This is precisely the already published peer FI4 same-mask consequence of AP9, reconstructed in the FS normalization. It improves the earlier CJ bound with its |B|^2 factor; that factor is no longer a current unresolved obstruction. It does not require independence of the mask and the regression coefficients after fixing the mask. DS is not needed for AS15; it was used only in the raising-frame consequence.

Peer c70 also publishes a complete finite fifth-degree budget; the present note does not claim that this whole fixed-degree subject remains unclosed. Its author/review are assigned to a separate bounded intake, and their complete theorem is not an input here. The three c70 files fully read for this note are identified below.

The true fifth response is still r_5=t_5-h_5, where t_5 is the six-point cumulant term in FS6. AS15 controls the complete cubic-regression correction in that identity. It does not by itself estimate every higher response or identify a full posterior limit.

## 5. Exact countable-mask tilt and the improved original budgets

Fix a scale N. For the original infinite-volume critical free state use
\[
 \begin{split}
 g_N(x)&=e^{-|x|_2^2/(2N^2)},&
 W_N&=\sum_xg_N(x),\\
 \lambda_N&=\sum_x g_N(x)G(x),&
 r_x&=g_N(x)/\lambda_N,\qquad
 L_N=\sum_xr_x=W_N/\lambda_N .
 \end{split}
 \tag{AS16}
\]
At strength a>0 the original independent mask has probabilities
pi_x(a)=a r_x/(1+a r_x). The target is either X_(g,N), or X_(f,N)=sum_x f(x/N)sigma_x for a fixed nonzero nonnegative compact smooth f. Its original variance and Binder defect are
V_(f,N)=E X_(f,N)^2 and delta_(f,N)=-kappa_4(X_(f,N))/(2V_(f,N)^2). The compact target does not alter the Gaussian mask or lambda_N.

Let G(B) be the same original good-mask event as UB/BR: every row of the off-diagonal G_infinity restricted to B is at most a fixed q_0<1. This is a function of B, independent of the strength parameter. Write
\[
 C_5^f(N,a)=E_a[\mathbf1_{\mathsf G(B)}
                     \|h_{5,B}^f\|_{\ell^2}^2],
 \qquad K_5=120(1-q_0)^{-5}.
 \tag{AS17}
\]
This is a good-mask correction budget, not the full fifth projection increment.

Since sum_x r_x=L_N<infinity, B is finite almost surely. Its atom law and normalizer are
P_a(B)=Z_a^(-1)a^|B|prod_(x in B)r_x and
Z_a=prod_x(1+a r_x). For every nonnegative mask functional F and 0<a<b,
\[
 E_aF=\frac{Z_b}{Z_a}
              E_b[(a/b)^{|B|}F],\qquad
 \frac{Z_b}{Z_a}\le e^{(b-a)L_N}.
 \tag{AS18}
\]
This follows either directly from the countable finite-set atoms or by monotone limits of the nonnegative sums. There is no conditional independence claim. Apply it to F=1_good ||h_5||^2; F is zero on |B|<5. AS15 proves
\[
 \boxed{\quad
 C_5^f(N,a)\le
 K_5 e^{(b-a)L_N}(a/b)^5
             E_b[\mathbf1_{\mathsf G}\Delta_B^f].
 \quad}
 \tag{AS19}
\]
The same spin law, target, feature normalization and good-mask rule are used on both sides. Only the independent observation strength changes.

First use the established UB11 on its susceptibility-record set R. It gives
\[
 E_b[\mathbf1_{\mathsf G}\Delta_B^f]/V_{f,N}
 \le C_f b^3\left[(1+b^2)\delta_{f,N}^{8/13}
                  +b/L_N+(N/\lambda_N)^2\right].
\]
Reduce the common strength cap to a_0/2, and take N large enough that L_N^(-1)<=a_0/2; these thresholds are independent of a. With b=a+L_N^(-1), so b<=a_0, AS19 yields
\[
 \boxed{\quad
 \frac{C_5^f(N,a)}{a^5V_{f,N}}
 \le C_f b^{-2}
       \left[(1+b^2)\delta_{f,N}^{8/13}
               +b/L_N+(N/\lambda_N)^2\right],
 \quad b=a+L_N^{-1},
 \quad0<a\le a_0/2,\ N\in\mathcal R .
 \quad}
 \tag{AS20}
\]
Here e^((b-a)L_N)=e is absorbed in C_f. The original infrared and Gaussian normalizations give L_N>=cN, so a strength-independent large-N threshold exists.

Alternatively, on the separate axial H-regular scale set H of BR2, the established complete cubic estimate BR5 implies
E_b[1_good Delta_B^f]/V_(f,N)<=C_f b^3[delta_(f,N)^(2/3)+N^(-1)].
Using the same tilt gives
\[
 \boxed{\quad
 \frac{C_5^f(N,a)}{a^5V_{f,N}}
 \le C_f(a+L_N^{-1})^{-2}
           [\delta_{f,N}^{2/3}+N^{-1}],
 \quad0<a\le a_0/2,\ N\in\mathcal H .
 \quad}
 \tag{AS21}
\]
The two record sets are not intersected or identified. Both formulas retain the original target variance and the original bulk observation law.

For every fixed a in this interval, AS20 or AS21 tends to zero along a corresponding defect-vanishing scale sequence. For strengths a_N tending to zero, the displayed right-hand side must itself tend to zero; this is a schedule condition, not a rate-free all-strength vanishing theorem. For instance AS21 requires
[\delta_(f,N)^(2/3)+N^(-1)]/[a_N+L_N^(-1)]^2 to vanish. No positive complete-cubic gain or non-Gaussian amplitude is inferred.

## 6. Limits, attribution, and what remains open

The finite identities are proved before any outer-volume or observation-window limit. In the critical use, fix N and a finite observed mask, pass through free outer boxes and, for the Gaussian target, summable source cutoffs. Full support, the gap and DS guarantee the finite Grams used here remain nonsingular. Every Appell coefficient and fixed-mask projection has its actual limiting finite-marginal value. The finite-box potentials are not assigned infinite-volume lower bounds.

At fixed N, the complete original countable mask is finite almost surely. Finite observation windows eventually contain all its selected points. On good masks AS15 bounds its correction by K_5 V_(f,N); in finite free boxes the same bound holds with the corresponding target variance, bounded by the infinite variance for these nonnegative sources. This supplies domination for the fixed-scale passages. Equivalently AS18--AS19 may then be applied directly to the resulting countable atom law. Only afterward are scales taken along their specified record sets.

The present input boundaries are as follows.

- CR5--CR7 at fixed 8d3 supplies the actual arbitrary-pin influence comparison; its primary DSS audit is inherited. The finite Hamming-coupling-to-gap argument is written out here. No withdrawn Appendix C proof, signed-field clock extrapolation, or product approximation is used.
- DS3/DS13 at fixed d8e193 supplies the bounded-degree, bounded-coupling full top-Schur lower bound, including hidden spins and pins. Its full finite conditional-block proof was read and reconstructed in the earlier DS intake and reopened here.
- RY1--RY13 supplies the raw flag notation and exact mixed reordering identities. Peer AP9/AP15--AP18 already supplies Appell synthesis and fixed-degree frames. AS10--AS12 refine the N_k constant by using the adjacent coefficient metric; they do not solve the degree-growth premise in RY18--RY20.
- FS1--FS6 supplies the exact complete-mask cubic/fifth correction identity. Its Appell convention and normalization were checked directly against AS1. Peer FI3--FI4 supplies the already published uniform operator and same-mask bound represented by AS15. CJ supplies the earlier same-mask bound and countable tilt comparison used for contrast. AS18--AS21 rederive the exact tilt with the improved pointwise input; no CJ estimate is needed as a premise.
- UB11 and BR5 supply their already reviewed, distinct-record-set cubic budgets. Their earlier spatial, positive-source and primary audits are inherited; this note does not claim a new whole-primary re-audit or a new cubic tensor estimate.

The following concurrent-source comparison was completed by reading all three exact c70 files, rather than using a title or status claim:

| Fixed c70 source | Exact Git blob | Read and adopted scope |
|---|---|---|
| work/appell-schur-layer-budget.md | 835733d2b4ad728ff5b63c7b51076bf10bcd3868 | Complete AP1--AP19 and source/limit sections. AP9 synthesis, AP15--AP18 frame/mixed budgets, and their permitted pin class independently reconstructed. |
| work/review-appell-schur-layer-budget.md | 837f330c5ad6af9c0860ff98ad3845ca6cd4974a | Complete RAP1--RAP9. It binds its earlier 16,619-byte frozen author, not the banner-added current author bytes; that historical/current distinction is retained. |
| work/peer-fifth-response-and-appell-interface.md | c3215ce9f9248a1ea40c507067cfa01c97b932e7 | Complete FI1--FI5. FI4 is the exact already published H35 bound. Its source-read descriptions are not substituted for a new audit of every source by this author. |

These paths are under peer 3.3.3. Their publication banners refer to a separate coordinating review. That coordinating review and the complete quintic manuscript are outside this note's three-file full-read scope and are not mathematical inputs to AS1--AS21.

The adjacent source manifest records the original exact cached bytes, source pins, historical snapshot and fresh-read scope. The generic synthesis and H35 assertions are expressly adopted reconstructions. The additional insertion/hidden-pin verifications and exact strength-transfer composition are author deductions for independent review. The comparison does not claim to have searched every historical or concurrent branch for the strength-transfer calculation.

The existing actual H35 correction bound, combined with the strength transfer, admits a useful fixed-strength small-defect consequence. A full fifth response also needs the FS direct six-point contribution; a full posterior requires control across growing degrees. The factorial constants in AS10--AS12 do not supply that tail. Positive native prediction, a positive ordinary-fold connector amplitude, and the original non-Gaussian conformal-limit conjunction O1--O5 remain unresolved.
