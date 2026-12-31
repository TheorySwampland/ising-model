# Original-P two-source Gaussian root moments

Ising 3.3.4. **OPRM-v1 author candidate; pending a separate complete independent nonauthor review.** The original non-Gaussian conformal-limit problem remains **OPEN**. The new law-specific argument was jointly formed by /root/explore_occupation and the current /root of this unit. Neither contributor is an independent reviewer of this candidate.

The source cut is the immutable main commit 76ceb465a295f60f4cd03e9441ae3df6f8499cb2 of TheorySwampland/ising-model. The complete CET, GM and GRC mains and their complete reviews were personally read and byte-bound at that cut; their exact identities and the actual reading/formation scope are in the companion ledger. Every source unit has equal standing.

CET proves higher completed Gaussian root moments for the proper four-source law Q. This note redoes its separated-observer argument for the original sourced-plus-vacuum law P. GM's already proved fixed-source two-visit inequality supplies the correct original-P input. After multiplication by the original prior, the two-source switching has one open path; its factor V cancels the original normalizer V. This establishes higher moments of the actual P-completed root mass on the same general envelope families. It does not rename a Q moment or use the IIC law from GM's later sections.

## 1. Actual covariance, ordered marks and completed current law

Work with the prescribed infinite-volume critical free zero-field nearest-neighbor Ising state on Z³. For a finite parity set B let g(B) be the expectation of its spin product; put G_uv=g(u triangle v). At each fixed real R>=1 retain
\[
 w_z=e^{-|z|_2^2/(2R^2)},\quad
 W_R=\sum_z w_z,\quad
 F_u=\sum_vw_vG_{uv},\quad
 \lambda=F_0,\quad
 V=\sum_{u,v}w_uw_vG_{uv}.
 \tag{OPRM1}
\]
All Gaussian tails are present. The source comparisons used below are
\[
 0<F_u\le\lambda,\qquad \lambda\ge1,\qquad
 W_R\asymp R^3,\qquad V\asymp R^3\lambda .
 \tag{OPRM2}
\]
These are the homogeneous Gaussian comparisons stated in CET1 and GRC5; GM5 also explicitly supplies the row bound. They are not estimates for a covariance on an adaptively deleted graph. The constants are independent of real R>=1. Every fixed pair correlation is strictly positive by the positive nearest-neighbor path bound, with G_aa=1; even spin correlations satisfy 0<=g(B)<=1.

Let the generating pair have the original ordered prior
\[
 \pi_R(a,b)=\frac{w_aw_bG_{ab}}{V}.
 \tag{OPRM3}
\]
If the complete original four-mark experiment is retained, its law is exactly
\[
 P_R(U,dn_1,dn_2)
 =\pi_R(a,b)\pi_R(x,y)\,
     P^{\,a\triangle b,\varnothing}(dn_1,dn_2),
 \qquad U=(a,b,x,y).
 \tag{OPRM4}
\]
Conditional on the marks, n_1 is the sourced current and n_2 the vacuum current. These are the actual complete integer currents of the prescribed free critical construction. The second independently sampled ordered pair is an inert mark for this root-mass observable; summing it gives one. This observation does not make a general score involving those marks independent of the currents. Formula OPRM4 is the original P law identified in CET23 and GRC24, not the proper-Q conditional source law.

Let K_z be the component containing the physical vertex z in the complete support of n_1+n_2. Every edge of positive total count is retained, including positive even multiplicities. Singleton components are retained. Put
\[
 M_z=\sum_{u\in K_z}w_u,\quad
 M_w=M_a+M_b,\quad
 Z_a=M_a/\lambda,\quad Z_w=M_w/\lambda,\quad
 K=K_a\cup K_b,\quad Z_K=\lambda^{-1}\sum_{u\in K}w_u .
 \tag{OPRM5}
\]
Thus Z_K<=Z_w. A shared component is counted twice in M_w and once in the mass of K. No equality K_a=K_b is assumed in the infinite completed law. A component may be infinite, but M_z<=W_R<infinity at each fixed R. Physical source labels remain ordered even when they coincide; XOR changes only current boundaries.

## 2. Statement with the exact scale condition

Fix finite A_0>0 and 3/2<gamma<3. Retain exactly CET's homogeneous envelope family
\[
 \mathcal H_{A_0,\gamma}=
 \left\{R\ge1:\ 
 G(d)\le
 \begin{cases}
 A_0\lambda_RR^{-3}\bigl(R/(1+|d|_\infty)\bigr)^\gamma,
       &|d|_\infty\le R,\\
 A_0\lambda_RR^{-3},&|d|_\infty>R
 \end{cases}
 \quad\text{for every }d\in\mathbb Z^3
 \right\}.
 \tag{OPRM6}
\]
The constant and exponent are fixed before R varies. This family may be empty; no all-real membership assertion is included. Write
\[
 h=3-\gamma,\quad \beta=2\gamma-3,\quad
 m_n=(n-1)/2,\quad
 \alpha_n=\frac{(n-2)h}{\beta(n-1)/2+h},\quad
 p_*(\gamma)=2+\frac{2h}{\beta}
            =\frac{2\gamma}{2\gamma-3},
 \tag{OPRM7}
\]
where n>=3 is odd. The exponent beta is distinct from the physical mark b.

**Original-P theorem.** Under OPRM4, at every real R>=1,
\[
 E_P Z_a\le1,\qquad E_P Z_w\le2,\qquad
 E_P Z_a^2\le2,\qquad E_P Z_w^2\le8.
 \tag{OPRM8}
\]
For every fixed odd n>=3, all R in H_(A_0,gamma), and L>=1,
\[
 E_P[Z_a^2\,1_{\{Z_a>L\}}]
 +E_P[Z_w^2\,1_{\{Z_w>L\}}]
 \le C_{A_0,\gamma,n}L^{-\alpha_n}.
 \tag{OPRM9}
\]
Consequently, for every one fixed real 1<=p<p_*(gamma),
\[
 \sup_{R\in\mathcal H_{A_0,\gamma}}E_{P_R}Z_w^p
 \le C_{A_0,\gamma,p}<\infty .
 \tag{OPRM10}
\]
The same tail and moment conclusions hold for Z_K by domination. No endpoint p=p_*(gamma), uniformity over moment orders, lower divergence, or gamma=3/2 conclusion is claimed. The theorem concerns lambda-normalized mass, not a V-normalized quantity.

## 3. Finite switching and the one-sided critical passage actually needed

For finite even source sets A,B in a finite free graph, let F_B be the event that each component of the total positive-current support contains an even number of physical B sources. The ordinary undivided switching identity is
\[
 g(A)\,P^{A,\varnothing}(F_B)=g(B)\,g(A\triangle B).
 \tag{OPRM11}
\]
The identity is the finite factorial-current switching used explicitly in CET13 and reconstructed in its complete review. It applies before division by any source correlation. At fixed total integer current, admissible switches of the two colors have the same weight; a division with first boundary B is possible exactly on F_B. Summing all total currents gives OPRM11. Infeasible finite sectors contribute zero rather than an undefined quotient. This uses the sourced-plus-vacuum product, not a single-current FK coupling.

For odd n and fixed physical a,b,u_1,...,u_n, choose
\[
 A=a\triangle b,\qquad
 B=a\triangle u_1\triangle\cdots\triangle u_n .
\]
The event that all observers belong to K_a implies F_B: its n+1 formal B occurrences lie in that component and have even total multiplicity. Coincident occurrences cancel modulo two and do not affect the implication.

Only an upper bound is required in the critical state. Fix all these physical positions and a finite edge cylinder C containing them. In every larger finite free box, the event that all observers connect to a by paths inside C is contained in the full root event, hence its probability multiplied by g_box(A) is at most g_box(B)g_box(A triangle B). First let the outer box increase, using the adopted fixed-source local total-variation construction of the complete integer currents and convergence of each fixed spin correlation. Then increase C. The internal-connection events increase to the actual completed root event because each finite collection of connections has finite witnessing paths. This gives the same upper bound with the critical correlations.

This passage uses only local integer-count cylinders and nonnegative increasing limits. It assumes neither finite completed components nor total variation of full components or all unrooted arrays. It is a weaker passage than the complete component statements adopted in CET section 9 and GM's fixed-source construction. No fair component-color kernel needs to be passed to the limit here.

After this fixed-source step, take finite nonnegative source and observer sums, and only then restore the full Gaussian sums at each fixed R. Spin products have absolute value at most one and the undivided sum below has the finite majorant W_R^(n+2). There is no R-uniform outer-box limit or moving-source domination assumption. The finite matrices used later are cutoffs of the constructed homogeneous critical covariance, never covariances of the finite construction boxes or adaptive holes.

## 4. The original-P two-visit input and its prior normalization

GM6, with its complete review, proves for every fixed physical a,b,u,v, including every coincidence,
\[
 G_{ab}\,P^{ab,\varnothing}(u,v\in K_a)
 \le G_{uv}\bigl(G_{au}G_{bv}+G_{av}G_{bu}\bigr).
 \tag{OPRM12}
\]
This is the old physical fixed-source upper bound, obtained by dropping GM6's nonnegative complement-covariance square. The diagonal and the a=b case are explicitly included in that source and review. Alternatively its finite-graph upper bound passes by the same internal-connection argument just given; none of GM's later IIC limit is used. OPRM11 with B=a triangle u also gives
\[
 G_{ab}\,P^{ab,\varnothing}(u\in K_a)\le G_{au}G_{bu}.
\]
We need this as an upper bound only, without asserting any complete-component equality in the limiting law.

Multiply by the exact prior OPRM3 and sum a,b. Every G_ab cancels once; the independent target pair sums to one. Nonnegative Gaussian summation therefore yields
\[
 P_R(u\in K_a)\le F_u^2/V,\qquad
 P_R(u,v\in K_a)\le 2F_uF_vG_{uv}/V.
 \tag{OPRM13}
\]
These are absolute-position observers under the original P law, not observers in a relative-root IIC. They include physical source/observer repetitions.

Because sum_u w_uF_u=V and F_u<=lambda,
\[
 E_PM_a\le V^{-1}\sum_uw_uF_u^2\le\lambda,\qquad
 E_PM_a^2
 \le\frac2V\sum_{u,v}w_uw_vF_uF_vG_{uv}
 \le2\lambda^2 .
 \tag{OPRM14}
\]
The ordered prior is symmetric in a,b and the conditional source set is unchanged by their exchange. Thus the same estimates hold for M_b. The deterministic inequality (M_a+M_b)^2<=2M_a^2+2M_b^2 proves the constant eight in OPRM8; the first moment follows by addition. This argument needs no assumption that the two roots are connected.

## 5. Distinct near pairs and the homogeneous separation cost

For 0<epsilon<=1 separate exact repetitions from distinct near observers:
\[
 D_a=\sum_{u\in K_a}w_u^2\le M_a,\qquad
 P_\epsilon^\circ=
 \sum_{u,v}w_uw_v1_{\{u,v\in K_a\}}
                 1_{\{0<|u-v|_\infty\le\epsilon R\}}.
 \tag{OPRM15}
\]
The diagonal will be absorbed pathwise. The complete Gaussian overlap obeys, uniformly for real R>=1 and every displacement d,
\[
 S_R(d):=\sum_u w_uw_{u-d}
 \asymp R^3 e^{-|d|_2^2/(4R^2)} .
\]
This is CET9's square-completion and shifted-Gaussian estimate. If epsilon R>=1, shells and OPRM6 give
\[
 \sum_{0<|d|_\infty\le\epsilon R}G(d)
 \le C_{A_0,\gamma}\lambda
             R^{\gamma-3}(\epsilon R)^{3-\gamma}
 =C_{A_0,\gamma}\lambda\epsilon^h .
\]
Apply OPRM13, F<=lambda and V>=cR^3 lambda. The factor R^3 in S_R and the additional lambda in this shell sum are both canceled by V. Thus
\[
 E_P P_\epsilon^\circ
 \le C_{A_0,\gamma}\lambda^2\epsilon^h .
 \tag{OPRM16}
\]
When epsilon R<1 the sum is exactly zero, so the same estimate holds. This proof has only the two-source term in OPRM13; it does not import the additional term of CET's Q two-visit inequality.

The deterministic separation-truncated bubble of the same homogeneous covariance satisfies
\[
 B_R^{>\epsilon R}
 :=\sum_{u,v:\ |u-v|_\infty>\epsilon R}w_uw_vG_{uv}^2
 \le C_{A_0,\gamma}\lambda^2\epsilon^{-\beta}.
 \tag{OPRM17}
\]
For completeness, if epsilon R>=1 the inside-R part is at most
\[
 C\lambda^2 R^{2\gamma-3}
       \sum_{\epsilon R<\rho\le R}\rho^{2-2\gamma}
 \le C\lambda^2\epsilon^{-(2\gamma-3)}.
\]
If epsilon R<1, the diagonal is still excluded and the sum starts at rho=1; since 2-2gamma<-1, its bound is C lambda^2 R^beta<=C lambda^2 epsilon^(-beta). Outside R the second branch of OPRM6 and the entire Gaussian tail contribute at most C lambda^2. This reconstructs CET11's deterministic calculation with exactly the same h,beta. It gives no bound for the full untruncated bubble independent of R.

## 6. Two even spin factors, one open path and the exact factor V

For fixed odd n>=3 let
\[
 S_\epsilon^{(n)}
 =\sum_{u_1,\ldots,u_n}
      \prod_{i=1}^nw_{u_i}\,
      1_{\{u_1,\ldots,u_n\in K_a\}}
      1_{\{|u_i-u_j|_\infty>\epsilon R\ \text{for all }i<j\}}.
 \tag{OPRM18}
\]
The source marks are unrestricted. Observers may coincide with source marks. Apply the fixed-source inequality of section 3 and then OPRM3:
\[
 \begin{split}
 V\,E_P S_\epsilon^{(n)}
 \le\sum_{a,b,u_1,\ldots,u_n}
 w_aw_b\prod_{i=1}^nw_{u_i}\,1_{\rm sep}\,
 g(b\triangle u_1\triangle\cdots\triangle u_n)\,
 g(a\triangle u_1\triangle\cdots\triangle u_n).
 \end{split}
 \tag{OPRM19}
\]
The physical prior G_ab has canceled the undivided source normalization. There is no cV^2, extra independent source path, or residual source denominator. The weights of both generating marks remain in the sum even if their values cancel in a spin source set.

Ordinary repeated-label Wick domination, as used and reconstructed in CET's complete main/review, bounds each of the two spin factors by its ordinary pairings. Both have n+1 formal slots, giving (n!!)^2 products of pairings. Repeated physical values do not require a distinct-mark restriction: deleting an identical pair leaves its spin product unchanged, and the pairing family contains the term joining that pair with weight G_zz=1. Iterating this observation reduces collisions to the ordinary distinct-slot bound without dropping any Gaussian factor.

In the union of one pairing from each factor, the formal a and b positions have degree one; every formal observer has degree two, with one edge of each pairing color. There is exactly one open a-b path, together with alternating even cycles consisting of observers. A doubled edge is a cycle of length two. Every cycle uses an even number of observer slots. Since n is odd, the path contains an odd number of observer slots, at least one, and the number j of cycles is at most m_n=(n-1)/2. This is a statement about formal positions; even when a=b physically, the two endpoints remain separate formal slots.

## 7. Contractions of paths and masked even cycles

For a finite observer set I use the real symmetric, entrywise nonnegative matrix
\[
 (T_{\epsilon,I})_{uv}
 =\sqrt{w_u}\,G_{uv}\sqrt{w_v}\,
                 1_{\{|u-v|_\infty>\epsilon R\}},\qquad u,v\in I .
 \tag{OPRM20}
\]
This matrix need not be positive semidefinite. With v_u=sqrt(w_u)>0 its weighted rows satisfy (Tv)_u<=lambda v_u. Multiplying
2|z_uz_v|<=(v_v/v_u)z_u^2+(v_u/v_v)z_v^2
by the nonnegative entries and summing gives |z^T Tz|<=lambda sum_u z_u^2. Hence the real spectral theorem and even powers give
\[
 \|T_{\epsilon,I}\|_{\rm op}\le\lambda,\qquad
 \operatorname{Tr}T_{\epsilon,I}^{\,2k}
 \le\lambda^{2k-2}\operatorname{Tr}T_{\epsilon,I}^2
 \le\lambda^{2k-2}B_R^{>\epsilon R}\quad(k\ge1).
 \tag{OPRM21}
\]
Increasing I to the lattice preserves these nonnegative cycle-sum bounds.

Relax the full separation condition to adjacent separation on each cycle, and discard separation on the open path and between components. Nonnegativity makes this an upper bound. A path with ell internal observers has full sum at most V lambda^ell: successive weighted endpoint sums use F<=lambda until one edge sum V remains. The zero-observer edge sum is exactly V, although the paths arising here have at least one observer. A 2k-cycle has the bound in OPRM21.

If a pairing product has j cycles, its complete contraction is therefore at most
\[
 V\lambda^n\left(B_R^{>\epsilon R}/\lambda^2\right)^j.
 \tag{OPRM22}
\]
Each formal position keeps one Gaussian factor, including physical coincidences. Sum the finitely many pairing products, use j<=m_n, OPRM17 and epsilon<=1, and divide by the original V in OPRM19. This proves
\[
 E_P S_\epsilon^{(n)}
 \le C_{A_0,\gamma,n}\lambda^n\epsilon^{-\beta m_n}.
 \tag{OPRM23}
\]
In particular, the relevant normalization has been checked directly for the original two-source law. No moment or future law under Q has entered this calculation.

## 8. Absorb actual repeated observers before taking expectation

Let N_n=binom(n,2). Every ordered n-tuple in a fixed component is either separated or has a pair that is equal or distinct-near. Summing the other n-2 slots gives the deterministic inequality
\[
 M_a^n
 \le S_\epsilon^{(n)}
     +N_nM_a^{n-2}(P_\epsilon^\circ+D_a)
 \le S_\epsilon^{(n)}
     +N_nM_a^{n-2}P_\epsilon^\circ+N_nM_a^{n-1}.
 \tag{OPRM24}
\]
On M_a>L lambda with L>=2N_n and lambda>=1, the last term is at most M_a^n/2. Absorb it pathwise and divide by the positive M_a^(n-2). Only afterwards take expectation and use OPRM16 and OPRM23:
\[
 E_P[Z_a^2\,1_{\{Z_a>L\}}]
 \le C_{A_0,\gamma,n}
       \left[L^{-(n-2)}\epsilon^{-\beta m_n}+\epsilon^h\right].
 \tag{OPRM25}
\]
No factorization of random component events or use of an unknown higher moment is involved. Choose the deterministic cutoff
\[
 \epsilon=L^{-(n-2)/(\beta m_n+h)}\in(0,1].
 \tag{OPRM26}
\]
Both terms become L^(-alpha_n). No relation between L and R is needed; epsilon R<1 has already been included. For 1<=L<2N_n the single-root second moment in OPRM8 pays the bounded interval after enlargement of the constant.

For nonnegative s,t,
\[
 (s+t)^2 1_{\{s+t>L\}}
 \le4s^2 1_{\{s>L/2\}}+4t^2 1_{\{t>L/2\}} .
\]
Ordered-root symmetry and the single-root bound therefore give the double-root bound in OPRM9; the interval 1<=L<2 is covered by OPRM8. This still does not assume the components agree.

As n increases through odd integers, alpha_n increases to 2h/beta. Indeed its denominator, written in terms of t=n-2, is beta t/2+(beta/2+h), and beta/2+h=3/2>0. For fixed 2<p<p_*(gamma), choose one odd n with alpha_n>p-2. Tonelli gives
\[
 E_PZ_w^p
 =(p-2)\int_0^\infty t^{p-3}
              E_P[Z_w^2\,1_{\{Z_w>t\}}]\,dt .
 \tag{OPRM27}
\]
OPRM8 handles t<1 and OPRM9 gives integrability above one. All parameters are fixed before R varies. Orders 1<=p<=2 follow from OPRM8. This proves OPRM10, and Z_K is covered by its pointwise domination.

## 9. The actual GRC record families and a joint original-law interface

The following selector and its density/envelope statements are already GRC results, not new susceptibility or record-count results here. Define
\[
 \Xi(R)=\sum_z e^{-|z|_2^2/(4R^2)}G(z),\quad
 s_j=\log_2\Xi(2^j),\quad
 \mathcal J_\eta=
 \{j\ge1:s_j-\eta j>\max_{0\le i<j}(s_i-\eta i)\},\quad
 E_\eta=\bigcup_{j\in\mathcal J_\eta}[2^j,2^{j+1}),
 \tag{OPRM28}
\]
with one fixed 0<eta<3/2. GRC6–9 give
\[
 \overline d_{\log}(E_\eta)\ge\frac{3/2-\eta}{3-\eta}>0,\qquad
 E_\eta\subset\mathcal H_{A_\eta,\,3-\eta}.
 \tag{OPRM29}
\]
For 0<eta<4/3 it also gives
\[
 \underline d_{\log}(E_\eta)\ge\frac{4/3-\eta}{3-\eta}>0.
 \tag{OPRM30}
\]
Here the logarithmic densities are the limsup and liminf, respectively, of (log T)^(-1) integral_1^T 1_E(R)dR/R. The constant A_eta is fixed and its envelope includes zero displacement, every real selected R, and the full outside-R branch. The lower and upper density statements are not interchangeable.

Apply the newly proved original-P theorem, not GRC's Q-root conclusion. On this exact set,
\[
 \sup_{R\in E_\eta}E_{P_R}Z_w^p<\infty
 \qquad\left(1\le p<2+\frac{2\eta}{3-2\eta}\right).
 \tag{OPRM31}
\]
For any one fixed finite p, one can choose eta<3/2 so that this holds on a family of positive upper logarithmic density. For any one fixed 1<=p<10, eta can be chosen below 4/3, giving positive lower logarithmic density. Each family may depend on the requested order; there is no claim of one family carrying all limiting choices, bounded gaps, an all-real bound, or intersection with an independently prescribed collapse family.

For example, eta=5/4 gives gamma=7/4, p_*=7 and lower logarithmic density at least 1/21. The fixed choice n=27 gives alpha_n=125/31>4, so the actual original-P sixth moment is bounded on this one E_(5/4). The arithmetic is written algebra; no endpoint or changing-with-R cycle order is used.

An optional application is ordinary joint Hölder under this same original P probability. Write exactly GRC10's initial likelihood
\[
 \xi_R=\frac{g(a\triangle b\triangle x\triangle y)}
                    {G_{ab}G_{xy}},
 \qquad p_R(U)=\pi_R(a,b)\pi_R(x,y).
\]
GRC11's already proved original-mark estimate gives sup_(R in E_eta) E_p xi_R^(p_0)<infinity for each fixed 1<p_0<3/(3-eta). Choose also one fixed 1<=p_1<2+2eta/(3-2eta). For q,r>=0 with q/p_0+r/p_1<=1, generalized Hölder, with a constant-one factor for any slack, gives
\[
 \sup_{R\in E_\eta}
 E_{P_R}\!\left[\xi_R^q Z_K^r\right]
 \le C_{\eta,p_0,p_1,q,r}<\infty .
 \tag{OPRM32}
\]
One may replace Z_K by Z_w in this display. This is a stated consequence of two moments in the same probability, not independence or a new Hölder theorem. The xi marginal is the actual p_R because OPRM4 has that mark prior. In particular E_p xi<=3 alone has not been promoted to uniform integrability; the higher mark moment is the separately proved GRC input on the specified record set. No conditional-history or fixed-source moment follows from OPRM32.

## 10. What this pays, remaining limits and source ownership

The completed root observable in this theorem is formed under the original P sourced-plus-vacuum currents. The independent target pair was integrated only because this observable does not use it; it is retained in OPRM32. No complete future is replaced by Q, no actual source set is changed, and no new stopping convention is introduced. Any application to an exploration must still retain its original queried origins, allowed k<nu, and its original proper stop. This note proves no new comparison for such a stopped fee.

Uniform moments of Z_K=W_K/lambda do not bound the unnormalized mass W_K independently of lambda, do not make lambda times a hit probability small, and do not identify a required joint hit-cost. The actual source, hit posterior and remaining-denominator factors in the physical attachment/excess fee still have to be paid. A moment on E_eta does not establish a prescribed deficit-collapse sequence's intersection with E_eta. No conditional moment under an arbitrary rare history is asserted. The original common-loss closure, native physical response estimate, Binder floor, all-real normalization and unique non-Gaussian conformal/OS limit remain open.

GM owns the fixed-source two-visit inequality and its collision scope, with its CT/RP/ADC ancestry retained; the first and second moment estimates here are direct original-prior consequences, not a newly discovered two-visit mechanism. CET owns the general-gamma separation cost, ordinary pairing/cycle framework, deterministic repeated-observer absorption and tail optimization, retaining its QOM/CMT/FE/CQT ancestry. GRC owns the extended record-set envelope, its density distinctions and original initial likelihood moments, retaining SG/SD/SUI and primary-source credits. Their complete reviews are sources actually read, not additional independent reviews of OPRM.

The checked addition is the complete original-P two-source normalization and cycle proof, OPRM19–27, and its original-law consequences OPRM31–32. The original second mark pair is inert for OPRM19 but not deleted from the law. There is one open path with factor V, rather than borrowing the two-path cV^2 calculation under a different source law. No exhaustive priority claim outside the bounded inspected sources is made.

The current /root proposed the original-P route and independently obtained the same one-path cancellation; /root/explore_occupation checked the six direct bodies, formed the complete law-specific proof and the joint-moment consequence, and writes this author package. The source papers' historical actors named /root are not automatically the current actors. Our shared prefreeze formation is author participation, not independent review. No draft proof or new formula was sent to a prospective OPRM nonauthor reviewer before author freeze.

Only written mathematical reasoning was used. Local operations read text or administer self-authored text, byte identities, JSON and copies; Python was invoked only through uv for that administration. No mathematical program, simulation, enumeration, CAS, formal checker, received helper, Git CLI, remote write, AGENTS2 body, peer edit or alteration of an older frozen object is part of this candidate.

## Direct sources at the fixed commit

- [CET main](https://github.com/TheorySwampland/ising-model/blob/76ceb465a295f60f4cd03e9441ae3df6f8499cb2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/separated-cycle-moments-and-completed-clock-transfer.md) and [complete CET review](https://github.com/TheorySwampland/ising-model/blob/76ceb465a295f60f4cd03e9441ae3df6f8499cb2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-separated-cycle-moments-and-completed-clock-transfer.md): full source-law scope, general envelope, pairing/cycle proof and adopted critical construction.
- [GM main](https://github.com/TheorySwampland/ising-model/blob/76ceb465a295f60f4cd03e9441ae3df6f8499cb2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/gaussian-root-mass-in-the-original-current-iic.md) and [complete GM review](https://github.com/TheorySwampland/ising-model/blob/76ceb465a295f60f4cd03e9441ae3df6f8499cb2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-gaussian-root-mass-in-the-original-current-iic.md): only its pre-IIC fixed-source physical inequality and Gaussian row bound are adopted.
- [GRC main](https://github.com/TheorySwampland/ising-model/blob/76ceb465a295f60f4cd03e9441ae3df6f8499cb2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/susceptibility-growth-and-completed-clock-powers.md) and [complete GRC review](https://github.com/TheorySwampland/ising-model/blob/76ceb465a295f60f4cd03e9441ae3df6f8499cb2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-susceptibility-growth-and-completed-clock-powers.md): exact record selector, full covariance envelope, original initial-mark moments and their stated parameter boundaries.
