# Mass-weighted natural-plane covariance deletion

Research date: 2026-10-08 UTC. Unit Ising 3.3.2. Authors: branch_energy_audit and this unit's coordinating investigator root. Root proposed using the full three-visit current identity to control the mass-weighted spatial cutoff, identified the three Gaussian chain terms and their plane convolution, and then observed that the fourth-square term can be absorbed directly by the existing minimum bound. branch_energy_audit independently reconstructed the repeated-label coefficients, all original-law and plane normalizations, the discrete convolution and tail estimates, the finite-to-actual passage, and the weighted-tail corollary. This is new author work, not an independent review of TQ, DE or NP. A complete nonauthor review is required. The canonical links the [complete nonauthor review](review-mass-weighted-natural-plane-covariance-deletion.md), which found no required mathematical, normalization or scope correction. Author-freeze statements in this paragraph are historical; the review and subsequent immutable-object preservation are separate later acts.

The original bulk source and original source-pair-plus-vacuum law stay fixed. The new estimate is
\[
 E_{\mathcal Q_R}[M_R\Gamma_R^{\rm pl}]
 \le C_\zeta\delta_R^{1/72}.
 \tag{MP1}
\]
It uses the already proved three-visit identity DE17, its minimum bound DE18, and the actual natural-plane inputs of QT/NP. It does not require an occupation moment above three or TQ's small three-query square. With the separate, explicitly credited TQ estimate, it also pays the mixed term in the exact third occupation identity. No positive original defect, native information floor, complete plane-output approximation or original conformal-limit conclusion follows.

## 1. One original law and two different weights

Work in the prescribed critical zero-field nearest-neighbor free Ising state on Z^3 and on exactly its existing SQ list. Write
\[
 \begin{gathered}
 w_R(x)=e^{-|x|_2^2/(2R^2)},\quad
 X_R=\sum_xw_R(x)\sigma_x,\quad
 F_R(i)=E(X_R\sigma_i),\\
 V_R=EX_R^2,\quad \lambda_R=F_R(0),\quad
 \delta_R=-\kappa_4(X_R)/(2V_R^2)\in[0,1].
 \end{gathered}
 \tag{MP2}
\]
The retained inputs are V_R comparable to R^3 lambda_R, 0<=F_R(i)<=lambda_R, and the same-SQ pointwise bound
\[
 G(i,j)\le C\frac{\lambda_R}{R^3}K_R(i,j),\qquad
 K_R(i,j)=\max\left\{1,\left(\frac R{1+|i-j|_\infty}\right)^{3/2}\right\}.
 \tag{MP3}
\]
Constants may depend on the fixed model and fixed profile, but not on R in that SQ tail. No new SQ selector or assumed collapse rate is introduced.

The actual law Q_R chooses ordered physical endpoints a,b with weight w_R(a)w_R(b)G(a,b)/V_R, then samples one original integer current of sources a triangle b and one independent original vacuum current. C is their complete marked positive-union component. Repeated endpoints cancel the parity source but keep the physical root, including a singleton. Zero-correlation sectors carry zero mixture weight. The adopted full-record construction supplies this actual infinite law and a finite C almost surely. This is not a collision-conditioned law or an individual-color native odd component.

Let P={0} times Z^2. Admit either a fixed nonzero nonnegative compact smooth profile zeta on R^2 or zeta(z)=exp(-|z|_2^2/2). NP's two stated profile classes and their actual calibration are retained:
\[
 \begin{gathered}
 W_R^\zeta=\sum_{i\in P}\zeta(i_\parallel/R)\asymp R^2,\qquad
 \lambda_R^{\rm pl}
 =\|\sqrt{\zeta_R}\,G|_{P\times P}\sqrt{\zeta_R}\|
 \asymp_\zeta\lambda_R/R,\\
 q_i=\zeta_R(i)/\lambda_R^{\rm pl},\quad
 \mu_i=\zeta_R(i)/W_R^\zeta,\quad
 a=\lambda_R^{\rm pl}/W_R^\zeta,\qquad q_i=\mu_i/a,\\
 a\asymp_\zeta\lambda_R/R^3,\quad
 \sum_{i\in P}\mu_i=1,\quad
 \sup_i\mu_i\le C_\zeta R^{-2}.
 \end{gathered}
 \tag{MP4}
\]
Here zeta_R is zero off P. These are observer weights only; neither the source nor V_R changes. On a scale tail the nonzero profile has positive W_R^zeta and lambda_R^pl. Every fixed-R q is summable. The compact and Gaussian cases use the full admitted profile without renormalizing a finite observer.

For a fixed complete C let G^C be the genuine free-complement covariance, extended by zero on C. Set
\[
 \begin{gathered}
 \Delta_C(i,j)=G(i,j)-G^C(i,j),\quad
 0\le\Delta_C(i,j)\le G(i,j),\quad
 \Delta_C(i,i)=1_{\{i\in C\}},\\
 M_C=\sum_{i\in C}q_i,\quad
 b_C(i,j)=\Delta_C(i,j)/a,\quad
 \Gamma_C=\sum_{i,j}q_iq_j\Delta_C(i,j)^2
          =\int b_C^2\,d\mu^{\otimes2},\\
 A_C=\int b_C\,d\mu^{\otimes2},\qquad u_R=E_Q A_C .
 \end{gathered}
 \tag{MP5}
\]
All sums are ordered and retain diagonals and every physical coincidence. The matrix Delta_C need not be positive semidefinite. The letter A_C in this note is a scalar integrated loss, not TQ's observation operator.

The specific old NP input needed for the small factor is
\[
 0\le b_C\le C_\zeta K_R,\qquad
 0\le u_R\le C_\zeta\delta_R^{1/9}.
 \tag{MP6}
\]
The second assertion is NP23--NP24, obtained from the exact original-current response and the genuine discrete-layer comparison. Its zero-defect branch is included. NP also proves E_Q Gamma_C<=C_zeta delta_R^(1/36). The new argument will use current structure in addition to these mean/envelope facts.

## 2. The credited finite three-visit identity, with repetitions

In a finite free ferromagnetic graph H take a nonnegative source f, X=sum f_x sigma_x, V=EX^2>0 and F_i=E(X sigma_i). Keep precisely the ordered f_a f_b G_ab/V source-plus-vacuum law above. Denote I_i=1_{i in C}, Delta=G-G^(H minus C), and U(i,j,k)=-kappa_4(X,sigma_i,sigma_j,sigma_k).

The following is the already published DE17, not a new identity:
\[
 \begin{split}
 &E_Q[I_iI_jI_k]
 +E_Q[I_i\Delta_{jk}^2+I_j\Delta_{ik}^2+I_k\Delta_{ij}^2]\\
 &\quad+2E_Q[G_{ij}\Delta_{ik}\Delta_{jk}
             +G_{ik}\Delta_{ij}\Delta_{jk}
             +G_{jk}\Delta_{ij}\Delta_{ik}]\\
 &=\frac2V\{F_iF_jG_{ik}G_{jk}
            +F_iF_kG_{ij}G_{jk}
            +F_jF_kG_{ij}G_{ik}\}
   +\frac{U(i,j,k)^2}{V}.
 \end{split}
 \tag{MP7}
\]
Its source law is independent of the observer rates used to extract this coefficient. To check the multiplicities explicitly, introduce three formal nonnegative variables s_1,s_2,s_3, even if their physical sites i,j,k coincide, and put q_x=sum_{l:i_l=x}s_l in DE5. The coefficient of s_1 s_2 s_3 in M^3 is 6I_iI_jI_k; in 3M Gamma it is six times the three indicated I Delta^2 terms; in 6Tr(B_q^2 K_q) it is twelve times the three indicated G Delta Delta terms. The two right coefficients are twelve times the three F G G F chains and six U(i,j,k)^2. Dividing by six gives MP7 for every physical multiplicity. At i=j=k both sides equal 10F_i^2/V, using U(i,i,i)=2F_i and E I_i=F_i^2/V.

DE18 supplies the other credited finite input:
\[
 0\le U(i,j,k)
 \le2\min\{F_iG_{jk},F_jG_{ik},F_kG_{ij}\}.
 \tag{MP8}
\]
No random-support Ising model, additional vacuum current or arbitrary-event switching is introduced. Every discarded left term of MP7 is nonnegative by the entrywise deletion comparison. If F_i<=lambda for every relevant site, the two first entries of the minimum give U^2<=4lambda^2 G_ik G_jk. Therefore
\[
 E_Q[I_k\Delta_{ij}^2]
 \le\frac{2\lambda^2}{V}
       \{G_{ij}G_{ik}+G_{ij}G_{jk}+3G_{ik}G_{jk}\}.
 \tag{MP9}
\]
This coefficient-adjusted chain bound absorbs the fourth-square term at a controlled constant. It does not omit that term from DE17 or assert the sharper pure six-chain statement left open in DE.

We will also use the old second identity E_Q(M^2+Gamma)=2Phi_2/V, Phi_2=h^T K_q h, h=sqrt(q)F and K_q=sqrt(q)Gsqrt(q). If 0<=K_q<=I, spin Cauchy--Schwarz gives (v^T h)^2<=V v^T K_q v for every finite vector v, hence ||h||^2<=V and Phi_2<=V. The first identity similarly gives E_QM=||h||^2/V. Thus
\[
 E_QM\le1,\qquad E_QM^2\le2.
 \tag{MP10}
\]
These statements are valid for arbitrary nonnegative rates having the indicated operator bound. In the actual plane experiment ||K_q||=1 by definition. Finite observers are restrictions. In finite outer boxes G_H<=G entrywise and the absolute-value quadratic-form comparison implies ||sqrt(q)G_H sqrt(q)||<=1; no Loewner monotonicity in the domain is assumed.

## 3. The discrete plane convolution, including the microscopic diagonal

Here mu may be any subprobability on Z^2 satisfying sup mu_i<=c_0 R^(-2), with R>=1. The same proof therefore applies before restoring a full observer. Write d_ij=|i-j|_infinity and K_ij=max(1,[R/(1+d_ij)]^(3/2)). Uniformly in i,j,
\[
 \int K_{ik}\,d\mu_k\le C,\qquad
 \int K_{ik}K_{jk}\,d\mu_k
       \le C\max\{1,R/(1+d_{ij})\}
       =C K_{ij}^{2/3}.
 \tag{MP11}
\]
For completeness let h(z)=(1+|z|_infinity)^(-3/2). Shell counting gives sum_{|z|<=D}h(z)<=C(1+D)^(1/2), and sum h(z)^2<infinity. It also gives the exact discrete convolution estimate
sum_k h(i-k)h(j-k)<=C/(1+d_ij), as follows. For d_ij<=2 use Cauchy--Schwarz and the finite sum of h^2. For d=d_ij>2, the ball |i-k|<=d/2 contributes at most C d^(-3/2)d^(1/2)=C/d; the corresponding j ball has the same bound. In the remaining region both distances exceed d/2. Its portion |i-k|<=2d has at most Cd^2 sites, each product at most Cd^(-3). On |i-k|>2d the other distance is at least |i-k|/2, and the shell tail of |i-k|^(-3) in two dimensions is at most C/d. The four regions cover all sites.

Use K<=1+R^(3/2)h. For a row, on |i-k|<=R the maximal atom and the preceding shell sum bound R^(3/2) integral h by a constant; outside that ball the integrand R^(3/2)h is at most one and the total mu mass is at most one. For the product of two rows the constant and two linear terms are bounded by this row estimate. The remaining product term is at most R^3 times c_0 R^(-2) times the discrete convolution bound, namely CR/(1+d_ij). This proves MP11 without a compact-support assumption or any continuum replacement at d_ij=0.

For L>=1, the strict event K_ij>L requires 1+d_ij<R L^(-2/3). If the latter right side is at most one the event is empty. Otherwise there are at most CR^2 L^(-4/3) eligible j for each i. Consequently
\[
 \begin{split}
 \mu^{\otimes2}(K>L)&\le C L^{-4/3},\\
 \int K1_{\{K>L\}}d\mu^{\otimes2}&\le C L^{-1/3},\\
 \int K^{2/3}1_{\{K>L\}}d\mu^{\otimes2}&\le C L^{-2/3}.
 \end{split}
 \tag{MP12}
\]
The two integrals follow from L^s mu(K>L)+int_L^infinity s y^(s-1)mu(K>y)dy, with s=1 and s=2/3. The boundary term is retained. In particular the diagonal at K_ii=R^(3/2) is counted, and the entire strict high part is empty when L>=R^(3/2).

## 4. The mass-weighted spatial cutoff

Split Gamma=Gamma_{<=L}+Gamma_{>L} using the deterministic pair cutoff K_ij<=L. MP6 and MP11 give 0<=A_C<=C and
\[
 E_Q[M\Gamma_{\le L}]
 \le C L E_Q[M A_C]
 \le C L\sqrt{E_QM^2\,E_QA_C^2}
 \le C L\sqrt{u_R}.
 \tag{MP13}
\]
The final inequality uses A_C^2<=C A_C and MP10. It does not use a moment of M above two.

The high part uses the actual three-visit inequality MP9:
\[
 \begin{split}
 E_Q[M\Gamma_{>L}]
 &=\sum_{i,j,k}q_iq_jq_k1_{\{K_{ij}>L\}}
                         E_Q[I_k\Delta_{ij}^2]\\
 &\le C\frac{\lambda_R^2}{V_R a}
   \int1_{\{K_{ij}>L\}}
       (K_{ij}K_{ik}+K_{ij}K_{jk}+K_{ik}K_{jk})
                                      \,d\mu_i\,d\mu_j\,d\mu_k\\
 &\le C_\zeta L^{-1/3}.
 \end{split}
 \tag{MP14}
\]
The normalization in the middle line is essential: q_iq_jq_k contributes a^(-3), and the two G bounds contribute a^2. Thus the remaining factor is lambda_R^2/(V_R a), which is bounded because V_R asymp R^3 lambda_R and a asymp lambda_R/R^3. There is no new endpoint source normalizer and no missing factor W_R^zeta.

For each term containing K_ij, integrate the other row in k by MP11 and then use the second MP12 bound. For K_ik K_jk first use the convolution in MP11, and then the last MP12 bound. Its contribution is actually O(L^(-2/3)). Both are at most C L^(-1/3) for L>=1. All sums are nonnegative; Tonelli applies, and the argument retains every repeated observer site.

The core conclusion of MP13--MP14 is
\[
 \boxed{\quad
 E_Q[M\Gamma]\le C_\zeta u_R^{1/8}
                  \le C_\zeta\delta_R^{1/72}.
 \quad}
 \tag{MP15}
\]
For 0<u_R<=1 choose L=u_R^(-3/8). If u_R>1, its uniform upper bound from A_C<=C and the estimate at L=1 give the first inequality after enlarging C. If u_R=0, nonnegativity gives b_C=0 for Q times mu^2 almost every point, so Gamma=0 almost surely and the conclusion is direct. Equivalently, for 0<delta_R<=1 choose L=delta_R^(-1/24) in the bounds using u_R<=C delta_R^(1/9); both contributions are at most C delta_R^(1/72). At delta_R=0 use the same zero-u argument. No collapse speed relative to R is needed, including when the high region is strictly empty.

## 5. A weighted tail and all sub-endpoint weighted powers

The same proof also yields a uniform first-moment tail under the finite measure M dQ. This is a consequence of MP14, not an assumption of independence. The deterministic NP cutoff estimate b<=CK and the tail in MP12 imply Gamma_{<=L}<=C_0 L^(2/3): explicitly, integral K^2 1_{K<=L} is at most 1+2 integral_1^L y mu^2(K>y)dy<=C L^(2/3). For x>=2C_0 choose L=(x/(2C_0))^(3/2). On {Gamma>x} the deterministic low part is at most x/2<Gamma/2, so Gamma<=2Gamma_{>L} on that event. Therefore
\[
 E_Q[M\Gamma1_{\{\Gamma>x\}}]
 \le2E_Q[M\Gamma_{>L}1_{\{\Gamma>x\}}]
 \le2E_Q[M\Gamma_{>L}]
 \le C x^{-1/2}.
 \tag{MP16}
\]
The bounded interval of x is paid by MP15 and the uniform bound u_R<=C. Hence the left side is at most C(1+x)^(-1/2) for all x>=0.

Put e_R=E_Q[M Gamma]. For 1<p<3/2, Tonelli against M dQ gives E[M Gamma^p]=(p-1)int_0^infinity x^(p-2)E[M Gamma;Gamma>x]dx. Use min(e_R,Cx^(-1/2)) and split at (C/e_R)^2; the resulting bound is C^(2p-2) e_R^(3-2p)/(3-2p). If e_R=0 the conclusion is immediate. For 0<p<=1 use Holder against the same finite measure and E M<=1. Thus
\[
 E_Q[M\Gamma^p]\le
 \begin{cases}
 C_{\zeta,p}\delta_R^{p/72},&0<p\le1,\\
 C_{\zeta,p}\delta_R^{(3-2p)/72},&1<p<3/2 .
 \end{cases}
 \tag{MP17}
\]
There is no claim at p=3/2, no estimate for E M^(3+epsilon), and no normalization by a possibly small mean E M. The result concerns a weighted loss under the original Q, not a new source law.

## 6. The third occupation correction, with a separate TQ input

This section restricts to the nonzero nonnegative compact smooth profile in the complete TQ author manuscript. It adopts that manuscript's separately derived J_3^pl<=C_zeta delta_R^(2/65). TQ is not needed for MP15--MP17. Its complete actual raw nonauthor review was separately read during this derivation; canonical binding or path publication is not inferred from that review.

Let K_pl=sqrt(q)Gsqrt(q), B_C=sqrt(q)Delta_Csqrt(q), L_C=Tr(B_C^2 K_pl), and Phi_3=F^T D_q G D_q G D_q F. Then 0<=L_C<=Gamma_C since 0<=K_pl<=I, even though B_C need not be positive. With
J_3^pl=(6V_R)^(-1)sum_{i,j,k}q_iq_jq_k U_R(i,j,k)^2,
the already published DE5 is exactly
\[
 E_QM^3+3E_Q(M\Gamma)+6E_QL_C
        =6\Phi_3/V_R+6J_3^{\rm pl}.
 \tag{MP18}
\]
Use MP15, NP's E Gamma<=C delta^(1/36), and the separate TQ bound. On that same SQ tail,
\[
 \boxed{\quad
 \left|E_QM^3-6\Phi_3/V_R\right|
 \le6J_3^{\rm pl}+3E_Q(M\Gamma)+6E_Q\Gamma
 \le C_\zeta\delta_R^{1/72}.
 \quad}
 \tag{MP19}
\]
Precisely, 0<=Phi_3/V_R<=1 from the same covariance/operator argument as MP10, since Phi_3=h^T K_pl^2 h<=||h||^2<=V_R. This proves a third-moment matching statement to a moving two-point chain. It does not identify a whole occupation law, prove uniform integrability of cubes from their boundedness, or establish W3 convergence without the separate distributional premises. No finite positive-strength actual likelihood or nonlinear prediction budget has been silently closed.

## 7. Fixed-R actual records and the unchanged scope

The finite input MP7 is first used on a genuine finite free graph with source w_R restricted to that graph and its actual V_H. Every repeated endpoint and all observer repetitions are present there. For an increasing outer exhaustion at fixed R, V_H tends to V_R>0, F_H<=lambda_R, and G_H<=G. The fixed plane rates are never recomputed in H or in a random deletion. In every sufficiently large H, lambda_R^2/(V_H a) is uniformly bounded; the needed outer threshold may depend on R.

One can first restrict the plane observer to a finite deterministic set I. The measure mu restricted to I is a subprobability, so the entire kernel proof and constants remain valid without renormalizing I. For fixed finite C, the genuine G_H and G_(H minus C) converge entrywise on every finite coordinate list. The adopted complete marked-current record convergence is in total variation, first for fixed source cutoffs and then for the summable original endpoint mixture. Each limiting C is finite. This passes MP7--MP9 for fixed queries, with genuine covariance limits; it is not a consequence of scalar spin convergence alone.

At fixed R set Q_pl=sum_i q_i<infinity. The bounds M<=Q_pl, Gamma<=Q_pl^2, M Gamma<=Q_pl^3 and M Gamma^p<=Q_pl^(1+2p) pass full-observer products and moments. For a fixed C, finite coordinate convergence followed by deterministic summable q tails gives convergence of every such observable. TV plus bounded convergence on the countable complete-record space therefore passes the averages. For compact zeta the observer is already finite. For Gaussian zeta this procedure restores the whole plane before R changes. Source tails are controlled separately by the original summable w_R; no uniform-in-R current coupling or infinite exterior conditioning is required.

The integrated mean u_H similarly converges to u_R, and NP supplies the latter's delta_R bound in the prescribed infinite spin state. A finite-box translation-invariant plane theorem is not being asserted. Every finite observer has M_I Gamma_I<=M_full Gamma_full and analogous monotonicity for positive weighted powers. Thus the same actual bounds hold for the outer-first limsup of the finite-observer supremum, after taking the whole eligible plane in each box. Tail indicators at atoms can be handled by lowering the threshold and then taking its limit, or by the uniform finite cutoff proof; moment convergence alone is not used at a discontinuous threshold.

Only after these fixed-R passages is the existing SQ scale varied. On a hypothetical original branch delta_R->0 the mass-weighted losses vanish. Neither this manuscript nor NP or TQ establishes that such a branch exists.

The new input beyond the separate statements EM^3<=10 and E Gamma^p->0 for p<3/2 is the actual pointwise three-visit identity. Those two moment statements alone still do not imply E M Gamma->0; TQ's abstract illustration of that logical issue remains correct. The present proof supplies the additional current structure. It neither alters the frozen TQ text nor converts its abstract illustration into an Ising counterexample.

The whole geometry remains the original full positive-union component. No resulting estimate is a lower bound on the first-color native odd component. A positive original Binder amplitude, the natural-plane mean screen, a complete plane-output likelihood comparison, hard-to-trace recovery, and the fixed-lattice non-Gaussian conformal scaling limit remain open.

## 8. Exact source, reading and contribution ledger

The mathematical inputs of MP15--MP17 are DE17/18/6 and NP's actual plane normalization, kernel envelope and integrated mean. QT is their explicitly credited plane ancestor. MP19 additionally adopts the complete frozen TQ author result; it is not used circularly to prove the mixed estimate.

The six published DE/NP/QT source objects below were matched by exact paths to the nontruncated 4,837-entry tree at commit 3e1b7d7171ec1a0bc6fc0ce1dcc506c7ab73aad0. The two later TQ objects are separately identified actual loose blobs; no repository path or published commit is claimed for them. Unit names and review dispositions confer no mathematical priority. Each stated result is used with its own original source law and assumptions.

| Source and exact path | Actual Git blob | UTF-8 B / LF | SHA-256 | This author's actual scope |
| --- | --- | --- | --- | --- |
| DE; research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/deletion-energy-response.md | 17865c6a8961b1b8f948e45893af0626473bb3e1 | 28592 / 371 | 099df2dbaad112645f2d77241e62549d94b2bcb86e8cd36581e4dff6c72c6070 | Complete fresh main, including all-rate identities, repeats, minimum, actual full-source passage; no checker replay |
| DE review; same unit work/deletion-energy-review.md | c122309bbd558bd0f0f116463b769df2bbc09e92 | 19987 / 284 | 80252dd018700ba7337de03ae442516fe8f04165716896d259a6dd4651eea6d3 | Complete fresh review; its independent program and ancestor-reading history are not this author's work |
| NP; research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/natural-plane-deletion-moments-batch17.md | 6707a5c144a9bd738648740b2611dfca0ed74434 | 26485 / 366 | b1adab352d2548ce36e33ebed3997693419681b924a4b262ebcf8f2c7c5d2127 | Complete fresh reread after the earlier PH full read; both admitted profiles, mean normalization, limits and limitations |
| NP review; same unit work/review-natural-plane-deletion-moments-batch17.md | 8dfeb76ef7912948312ce62a9652d991c105d5e6 | 30035 / 396 | ea0711c975bf4dc3fd639ead5cf709e8890e23f457ca175a3670f32a58af6c91 | Complete fresh reread, not a fresh audit of its PC/MD/DO ancestors |
| QT; same unit work/sq-plane-trace-and-profile-height.md | edeec517af62002f83b4e71ca8fd41cb6abe7e49 | 24214 / 374 | 79a987113f69385d415e1429f2cf3e8f1be4fb0be5badd9f907be342e1a8e088 | Retained complete PH-task read, exact body rehashed here; not claimed newly reread in full in this derivation |
| QT review; same unit work/review-sq-plane-trace-and-profile-height.md | 32c17b3fdb83243626c72199f1e124f67a4e4678 | 17048 / 300 | 72b78ff807691d09dc9bc13ca5411107a6935e164021d05543e5e0475b837170 | Retained complete PH-task read and fresh exact rehash; adopted through NP as above |
| TQ; this unit's frozen author manuscript Three-query response at the natural plane precision; immutable object, not a claimed published path | 2ebae28b125d0f6702d8fbca113b077d707ce7f7 | 24222 / 317 | b8ad3391365c163aefd6f6fc575efe71cbafb9b1031c84d9c27f916cb760d927 | Complete fresh actual 317-LF read; branch_energy_audit neither authored nor independently reviewed TQ before this later author-side use |
| TQ complete raw nonauthor review by frontier_intake; actual immutable object, not a claimed canonical review path | 8732dc1e32e5bfd16fa45b5faf74f37f9aa45279 | 31693 / 161 | ba110606d5ffc0d36f73458a7317a7a8261eddb8244a2820d745584002082adb | Complete fresh actual 161-LF read; source/role and original raw-scope boundary retained, no second independent review by this author |

The direct current law, coefficient and limit uses of these sources were reconstructed above. This author is an earlier contributor to OP and other unit3.3.2 sources and an earlier reviewer of GE and related likelihood work. Those retained roles are not additional independent votes on this manuscript or a fresh full audit of every ancestral current-existence or critical spectral paper. Root is a substantive coauthor of this new weighted-cutoff proof and the separate TQ author, not its independent reviewer.

Before root proposed the spatial use of DE17, branch_energy_audit completed a bounded search of shared-root and higher-moment routes. The SR main 4ea05ef25c6de8851f465e191bbe4da0d314fa91 (420 LF) and complete review 110e760180c68a8ea3babbb2f7f0b031873f6563 (197 LF) were read in full at the same source snapshot. SR's exact size-bias identity and avoidance comparisons were not upgraded into arbitrary increasing-functional domination. An explicit positive finite path record showed that the two individual rooted positive components need not cover their combined rooted component. Neither observation is a premise of the new bound.

The older plain-unit work/current-source-occupation.md, blob 8b2684cbfdbdb0ff39f8383c12323c8a3bd05a83, was read only at lines 1--280 and 421--511; it already has all odd occupation moments controlled by the deterministic trace Tr(K_q^2). Its work/current-occupation-restart.md, blob 33a9eea76729e0260d23679ac5459092931f4f28, was read in full, 218 LF. Those trace-dependent or hypothetical higher-visit routes were not used to infer a trace-uniform natural-plane moment above three. Other title candidates and a bounded external primary-source search supplied no newly adopted theorem; abstracts, review labels and search results are not absence or priority proofs.

The new work consists of the mass-weighted cutoff using the existing current identity, its discrete convolution control, the weighted-tail consequences, and the explicit third-moment combination. No finite-current numerical enumeration, scale simulation or new primary-paper theorem was used. All previous frozen manuscripts and other units remain unchanged. At this author freeze the new text is an in-memory candidate only, with no claimed immutable save, independent review, canonical path publication or Forum post. Later preservation and review must be recorded as later acts rather than inserted into this frozen history. This final paragraph records the original author freeze and its proof-specific source scope. The exact raw was subsequently saved as 4c487f8e37d23d6212034cd16141ad869dc664d5 and fully read back at 2026-10-08 17:18:05 UTC. Its separately actual complete raw-review prefix is c9218a7be0bfb0be423a1f2bb323b42bc396124b, 29734 B /175 LF, SHA-256 e61a638538840d24354420355e72f15dd1fcf96d61f9a62b1ea48fe733ce550e, read back at 2026-10-08 17:28:36 UTC. Canonical binding and repository path/tree/commit/ref publication are distinct later operations. No later theorem is inserted as a premise of the frozen proof.
