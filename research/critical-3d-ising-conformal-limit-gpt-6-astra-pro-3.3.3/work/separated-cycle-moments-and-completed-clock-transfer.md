> Publication status — Ising 3.3.3 batch 132: CET adopted unchanged after one complete independent nonauthor review, zero mandatory or unresolved findings, and the sole author's full review acceptance. The immutable author's pending-review text below is preserved verbatim; source and reviewer roles remain disclosed.

# Separated-cycle moments and completed-clock transfer on the original density scales

Ising 3.3.3. Sole new-proof author: /root. CET-v1 is a new candidate, pending its own complete independent nonauthor review after immutable author-pair freeze. The original non-Gaussian conformal-limit problem remains OPEN.

CMT already pays every fixed proper-Q root moment on its fixed exponent-3/2 envelope family. SUI independently supplies the original positive-density families E_eta, their weaker exponent-(3-eta) envelopes, and initial likelihood moments. NWA pays the explicit natural-input sampler's original completed-loss error, with clock powers below two on those E_eta. This note repeats CMT's separated-cycle argument at the weaker envelope, then uses LC's actual first-hit density and NWA's exact two error measures. The new compatibility is on the very same E_eta; no intersection of independently selected scale sets is used.

## 1. Original law, general envelope and statement

The underlying spin state is the prescribed homogeneous critical free zero-field nearest-neighbor Ising state on Z^3. At each fixed real R>=1 retain the full Gaussian source
\[
 w_z=e^{-|z|_2^2/(2R^2)},\quad X=\sum_z w_z\sigma_z,\quad
 G_{uv}=E\sigma_u\sigma_v,\quad F_u=\sum_vw_vG_{uv},\quad
 \lambda=F_0,\quad V=EX^2,\quad c=EX^4/V^2\in[1,3].
 \tag{CET1}
\]
The inherited row and source comparisons are F_u<=lambda, lambda>=1, W=sum w_z comparable to R^3, and V comparable to R^3 lambda. All constants below may depend on the fixed model and specified fixed parameters.

The probability is exactly the original ordered four-mark law and its two integer currents:
\[
 Q_R(a,b,x,y)=\frac{w_aw_bw_xw_y\,g(a\triangle b\triangle x\triangle y)}
                    {cV^2},\qquad
 (n_1,n_2)\mid(a,b,x,y)\sim P^{abxy,\varnothing}.
 \tag{CET2}
\]
For a finite parity set B, g(B)=E product_(z in B) sigma_z. Physical marks remain ordered and may coincide; XOR only specifies current boundaries. Let K_z be the complete union component containing physical root z, using all positive integer counts, including positive even counts and singleton components. Set M_z=sum_(u in K_z)w_u, M_w=M_a+M_b, Z_a=M_a/lambda and Z_w=M_w/lambda. A shared component is counted twice in M_w.

Fix 3/2<gamma<3 and a finite A_0>0. Consider exactly the family
\[
 \mathcal H_{A_0,\gamma}=
 \left\{R\ge1:\ G(d)\le
 \begin{cases}
 A_0\lambda_R R^{-3}\bigl(R/(1+|d|_\infty)\bigr)^\gamma,
                       & |d|_\infty\le R,\\
 A_0\lambda_R R^{-3},& |d|_\infty>R
 \end{cases}
 \text{ for every }d\in\mathbb Z^3\right\}.
 \tag{CET3}
\]
The constant is fixed before R varies. The family may be empty; the general statement does not assert that all real scales satisfy this envelope. Define
\[
 h=3-\gamma>0,\quad b=2\gamma-3>0,\quad
 m_n=(n-1)/2,\quad
 \alpha_n=\frac{(n-2)h}{b(n-1)/2+h},\quad
 p_*(\gamma)=2+\frac{2h}{b}=\frac{2\gamma}{2\gamma-3}.
 \tag{CET4}
\]
Here n>=3 is an odd integer. The letter b in this display is an exponent, distinct from the second physical generating mark when used as a subscript.

**Root-moment theorem.** For each fixed odd n>=3 and all R in H_(A_0,gamma), L>=1,
\[
 E_Q[Z_a^2\mathbf1_{\{Z_a>L\}}]
 +E_Q[Z_w^2\mathbf1_{\{Z_w>L\}}]
 \le C_{A_0,\gamma,n} L^{-\alpha_n}.
 \tag{CET5}
\]
Consequently, on this same family, every one fixed real 1<=p<p_*(gamma) satisfies
\[
 \sup_{R\in\mathcal H_{A_0,\gamma}}E_Q Z_w^p
 \le K_{A_0,\gamma,p}<\infty .
 \tag{CET6}
\]
There is no assertion at p=p_*(gamma), no lower divergence claim, and no uniform constant over moment orders. The logarithmic gamma=3/2 case and its all-fixed-order conclusion remain the previously proved CMT result; they are not obtained by taking a limit of the constants here.

## 2. Close pairs and the truncated bubble at this envelope

Use the already proved true-Q two-visit estimate RM10:
\[
 Q_R\{u,v\in K_a\}
 \le \frac{9F_uF_vG_{uv}}{cV}
      +\frac{6F_u^2F_v^2}{cV^2},\qquad
 E_Q Z_a^2\le15/c,\quad E_Q Z_w^2\le60/c .
 \tag{CET7}
\]
These all-real conclusions include observer/source coincidences. They are not inferred from a different source mixture.

For 0<epsilon<=1 put r_epsilon=epsilon R and separate exact repetitions:
\[
 D_a=\sum_{u\in K_a}w_u^2\le M_a,\qquad
 P_\epsilon^\circ=\sum_{u,v}w_uw_v
 \mathbf1_{\{u,v\in K_a\}}
 \mathbf1_{\{0<|u-v|_\infty\le\epsilon R\}} .
 \tag{CET8}
\]
The inequality D_a<=M_a uses w<=1 on the actual lattice. It will be absorbed pathwise. For the full Gaussian convolution the exact square completion and elementary shifted Gaussian sum bounds give
\[
 S_R(d):=\sum_u w_uw_{u-d}
 \le C R^3e^{-|d|_2^2/(4R^2)},\qquad
 S_R(d)\ge c_0R^3e^{-|d|_2^2/(4R^2)} .
 \tag{CET9}
\]
The constants are uniform in the real Gaussian center and real R>=1; these are the same convolution estimates used in CMT.

If epsilon R>=1, lattice shells and CET3 give
sum_(0<|d|_infinity<=epsilon R)G(d)
<=C_(A_0,gamma)lambda R^(gamma-3)(epsilon R)^(3-gamma).
The number of these offsets is at most C(epsilon R)^3. Sum CET7 using F<=lambda, CET9 and V>=c_0R^3lambda. The first RM term is at most C lambda^2 epsilon^(3-gamma), and the second at most C lambda^2 epsilon^3. If epsilon R<1, there are no distinct near lattice points and P_epsilon^circ=0 exactly. Thus uniformly in all epsilon and R under discussion,
\[
 E_QP_\epsilon^\circ
 \le C_{A_0,\gamma}\lambda^2\epsilon^h .
 \tag{CET10}
\]
No averaged diagonal residue has been introduced.

The separation-truncated bubble has a polynomial cutoff cost:
\[
 B_R^{>\epsilon R}:=
 \sum_{u,v:\ |u-v|_\infty>\epsilon R}w_uw_vG_{uv}^2
 \le C_{A_0,\gamma}\lambda^2\epsilon^{-b}.
 \tag{CET11}
\]
Indeed, for epsilon R>=1, the inside-R contribution after CET9 and the squared envelope is bounded by
C lambda^2 R^(2gamma-3)
sum_(rho>epsilon R,\ rho<=R) rho^(2-2gamma)
<=C lambda^2 epsilon^(3-2gamma).
The exponent 2gamma>3 is used here. If epsilon R<1, the diagonal is still excluded; the sum starts at rho=1 and is bounded uniformly because 2-2gamma<-1. The contribution is then at most C lambda^2 R^b<=C lambda^2 epsilon^(-b). Outside R, CET3 and the complete Gaussian tail pay C lambda^2, also at most the stated right side. These bounds do not give a uniform full untruncated bubble.

## 3. Odd separated observers and even cycles

For fixed odd n>=3 define the actual same-root occupation polynomial
\[
 S_\epsilon^{(n)}
 =\sum_{u_1,\ldots,u_n}\prod_{j=1}^nw_{u_j}\,
 \mathbf1_{\{u_1,\ldots,u_n\in K_a\}}
 \mathbf1_{\{|u_i-u_j|_\infty>\epsilon R\ \forall i<j\}} .
 \tag{CET12}
\]
The four original marks are unrestricted. Observer positions can coincide with source positions. This is the same construction as CMT11 before its exponent-3/2 specialization.

Give the complete total-current components independent fair colors eta. The conditional expectation of eta_a product_j eta_(u_j) is the componentwise even-parity indicator, taking values zero or one. Since n+1 is even it dominates the event that all n observers are in K_a. The original undivided switching identity, with A=(a,b,x,y) and B=(a,u_1,...,u_n), therefore gives
\[
 cV^2E_Q S_\epsilon^{(n)}
 \le\sum_{a,b,x,y,u_1,\ldots,u_n}
 w_aw_bw_xw_y\prod_jw_{u_j}\,\mathbf1_{\rm sep}\,
 g(b\triangle x\triangle y\triangle u_1\triangle\cdots\triangle u_n)
 g(a\triangle u_1\triangle\cdots\triangle u_n).
 \tag{CET13}
\]
The first factor's cancellation of a does not remove its Gaussian weight. The true normalizer is still cV^2. The finite-graph undivided identity also covers infeasible sectors before taking the prescribed critical limit.

Apply ordinary repeated-label Wick domination, as reconstructed in QOM, to the two even spin factors of orders n+3 and n+1. There are (n+2)!! n!! formal products of pairings. Each of the four formal source positions has degree one, and each formal observer position has degree two, one edge from each pairing. The union of formal edges consists of two open paths and alternating even cycles made of observers. Parallel matching edges give a cycle of length two. Since n is odd, at least one observer is in an open path, and the number j of cycles is at most m_n. This is a classification of formal positions; repeated physical values are not merged.

For a finite observer set I use the real symmetric, entrywise nonnegative matrix
\[
 (T_{\epsilon,I})_{uv}
  =\sqrt{w_u}\,G_{uv}\sqrt{w_v}\,
          \mathbf1_{\{|u-v|_\infty>\epsilon R\}},\qquad u,v\in I .
 \tag{CET14}
\]
It need not be positive semidefinite. Put v_u=sqrt(w_u)>0. Its weighted rows satisfy (Tv)_u<=lambda v_u. Summing
2|z_uz_v|<=(v_v/v_u)z_u^2+(v_u/v_v)z_v^2
against the nonnegative matrix entries gives |z^TTz|<=lambda sum z_u^2. Thus the real spectral theorem and even powers yield
\[
 \|T_{\epsilon,I}\|_{\rm op}\le\lambda,\qquad
 \operatorname{Tr}T_{\epsilon,I}^{\,2k}
 \le\lambda^{2k-2}\operatorname{Tr}T_{\epsilon,I}^2
 \le\lambda^{2k-2}B_R^{>\epsilon R}\quad(k\ge1).
 \tag{CET15}
\]
No claim of positivity as a quadratic form is made.

Relax the full observer separation to keep only adjacent separation around each cycle, and remove it entirely on the two open paths and between components. All summands are nonnegative. A length-2k cycle is the trace in CET15; increasing finite I to the lattice preserves that bound by nonnegative summation. A path with k internal observers has full sum at most lambda^k V, by successive endpoint summation using F<=lambda. The empty path's sum is V. Every formal position retains one Gaussian factor, including when physical values coincide.

For a product with j cycles, these contractions give
V^2 lambda^n (B_R^(>epsilon R)/lambda^2)^j.
Use j<=m_n, CET11, epsilon<=1, the finite number of formal pairings and c>=1. This proves
\[
 E_Q S_\epsilon^{(n)}
 \le C_{A_0,\gamma,n}\lambda^n\epsilon^{-b m_n}.
 \tag{CET16}
\]
This repeats CMT's proved algebra with the newly stated cutoff cost. It does not apply CMT's H_(A_0,3/2) conclusion to a different family.

## 4. Absorb the diagonal and optimize the deterministic cutoff

Let N_n=binom(n,2). Every ordered n-tuple in a fixed component is either separated or has a pair that is equal or distinct-near. Summing the other n-2 positions gives, on each actual current configuration,
\[
 M_a^n
 \le S_\epsilon^{(n)}+N_nM_a^{n-2}(P_\epsilon^\circ+D_a)
 \le S_\epsilon^{(n)}+N_nM_a^{n-2}P_\epsilon^\circ+N_nM_a^{n-1}.
 \tag{CET17}
\]
This is not an independence assertion for the random component. On M_a>Llambda with L>=2N_n and lambda>=1, the last term is at most M_a^n/2. Absorb it before taking expectations and divide by M_a^(n-2). CET10 and CET16 then give
\[
 E_Q[Z_a^2\mathbf1_{\{Z_a>L\}}]
 \le C_{A_0,\gamma,n}
       \left[L^{-(n-2)}\epsilon^{-b m_n}+\epsilon^h\right].
 \tag{CET18}
\]
At all 1<=L<2N_n the old second moment covers the bounded interval after enlarging the constant.

Choose the deterministic cutoff
\[
 \epsilon=L^{-(n-2)/(b m_n+h)}\in(0,1].
 \quad\text{Then}\quad
 L^{-(n-2)}\epsilon^{-b m_n}
     =\epsilon^h=L^{-\alpha_n}.
 \tag{CET19}
\]
This choice needs no relation between L and R. In particular the exact-empty case epsilon R<1 was already included. The single-root part of CET5 follows. For nonnegative s,t the deterministic inequality
(s+t)^2 1_(s+t>L)<=4s^2 1_(s>L/2)+4t^2 1_(t>L/2),
ordered-root symmetry and CET7 give the double-root part, including shared components and 1<=L<2.

As n increases through odd integers, alpha_n increases to 2h/b. For example writing n-2=t makes its denominator bt/2+(b/2+h), with b/2+h=3/2>0, which proves monotonicity directly. For any fixed p>2 with p<p_*(gamma), choose one odd n so that alpha_n>p-2. Tonelli yields
\[
 E_Q Z_w^p
 =(p-2)\int_0^\infty t^{p-3}
                  E_Q[Z_w^2\mathbf1_{\{Z_w>t\}}]\,dt .
 \tag{CET20}
\]
CET7 bounds the part below one and CET5 bounds the integrable part above one. This does not assume the moment in advance. Orders 1<=p<=2 follow from CET7. Thus CET6 holds with all parameters fixed before R varies.

## 5. The same original SUI scale set carries both moment inputs

Fix 0<eta<1. Retain exactly SUI's original SD set E_eta: the union of [2^k,2^(k+1)) over strict records of log_2 Xi(2^k)-eta k, k>=0, with Xi(R)=sum_z exp(-|z|_2^2/(4R^2))G(z). Its proved lower logarithmic density is at least (1-eta)/(3-eta). SUI8, including zero displacement and real-radius floors, is
\[
 G(d)\le C_\eta\lambda_R R^{-3}
 \left[1+\bigl(R/(1+|d|_\infty)\bigr)^{3-\eta}\right],
                  \qquad R\in E_\eta .
 \tag{CET21}
\]
Take gamma=3-eta. Inside R, t=R/(1+|d|_infinity)>=1/2, so
1+t^gamma<=(1+2^gamma)t^gamma.
Outside R, t<1 and 1+t^gamma<=2. Hence a single finite A_eta gives
E_eta subset H_(A_eta,3-eta). This is a pointwise implication on every scale in the existing set, not a selector intersection.

Consequently CET6 supplies on that very same E_eta
\[
 \sup_{R\in E_\eta}E_Q Z_w^q<\infty
 \quad\text{for every fixed }1\le q<p_*(\eta),
 \qquad p_*(\eta)=2+\frac{2\eta}{3-2\eta}>2 .
 \tag{CET22}
\]
The upper endpoint is below four for eta<1. The original initial-mark law p_R and likelihood xi_R defined next simultaneously obey SUI5 for each fixed 1<p_0<3/(3-eta). The two statements use different measures, with their exact respective roles maintained.

## 6. Preserve NWA's actual sampler and full-current error measures

Write U=(a,b,x,y), s=G_ab, u=G_xy, z=g(a triangle b triangle x triangle y), and W_4=w_aw_bw_xw_y. The two initial priors are
\[
 p_R(U)=W_4su/V^2,\quad q_R(U)=W_4z/(cV^2),\quad
 \xi_R=z/(su),\quad E_{p_R}\xi_R=c .
 \tag{CET23}
\]
Here s,u>0 and z>=su. Conditional on U, the original complete currents have sources (ab,empty) under P^U and (abxy,empty) under Q^U. Both run the unchanged nominal initial rule ab, proper stop T excluding the separating answer, and the same permitted observation nu<=T.

GN/NWA's natural input law B uses its two original spin replicas and eligible conditional edge coins. Its source-even events E=F_ab and F=F_abxy have intersection mass h_U=B(E intersection F). The paid bounds are h_U<=min(s,z,u). The explicit unrestricted statistical kernel samples Q^U on F, P^U on E outside F, and an arbitrary probability off their union. Its Q-input output is exact. Its P-input output is (1-h_U/s)P^U+(h_U/s)Q^U. At x=y the two current laws coincide. At x!=y they have disjoint first-current local source parities at the physical vertex x, including all other mark collisions.

Retain NWA's definitions
\[
 f_R(U)=\mathbf1_{\{x\ne y\}}h_U/s,\quad
 \nu_P=p_R f_R P^U,\quad \nu_Q=p_R f_R Q^U,\quad
 \epsilon_R=E_{p_R}f_R,\quad
 \epsilon_{\xi,R}=E_{p_R}(f_R\xi_R).
 \tag{CET24}
\]
All probability and current factors in this display are the original full mixtures. NWA's exact identities and GN's all-real estimate give
\[
 \widehat P_R-P_R=\nu_Q-\nu_P,\quad
 |\widehat P_R-P_R|=\nu_Q+\nu_P,\quad \nu_P\le P_R,\quad
 \xi_R\nu_Q=c f_R Q_R\le cQ_R,\quad
 \epsilon_R\le C R^{-2/3}.
 \tag{CET25}
\]
The two unweighted error parts have equal mass epsilon_R; both xi-weighted masses are epsilon_(xi,R). No full-current density Q_R<<P_R is asserted. The full-current singular supports are why the full variation in CET25 has no cancellation.

For an initial sector A, the actual FD alive density starts at L_0=1_Axi_R, is nonincreasing along the unchanged supported joint answers, and is padded constantly after nu. Use precisely the stopped likelihood bound L_k<=1_A min(xi_R,mathcal R_(k wedge nu)). Put
\[
 d_j=\mathbf1_{\{j<\nu\}}(L_j-L_{j+1})\ge0,\quad
 \sum_jd_j\le\mathbf1_A\xi_R,\quad
 a_j=\lambda_R^{-1}\sum_{i<j,\ i<T}w_R(z_i).
 \tag{CET26}
\]
These are actual answered decreases and the pre-answer Gaussian clock. They are not a predictable compensator under a future multiplier. On count configurations outside the supported common record, use NWA's fixed zero extension of the loss functional.

On marked complete currents together with query index j use the same finite kernel d_j:
\[
 \mathfrak L_R=P_R d_j,\quad \widehat{\mathfrak L}_R=\widehat P_Rd_j,
 \quad e_P=\nu_Pd_j,\quad e_Q=\nu_Qd_j,\quad
 |\widehat{\mathfrak L}_R-\mathfrak L_R|=e_P+e_Q,\quad e_P\le\mathfrak L_R .
 \tag{CET27}
\]
Each error mass is at most epsilon_(xi,R), but their completed masses need not agree. Let m_R=epsilon_(xi,R) in general; if the already chosen CD cap supplies sum d_j<=Lambda_R, one may instead take m_R=min(epsilon_(xi,R),Lambda_Repsilon_R). No stop, policy or numerical cap is changed. All these are precisely NWA's paid contracts. At the time of this author freeze its complete immutable main and source ledger and root's complete independent PASS have been frozen and fully read; its sole author has accepted the entire review without objections. No unobserved publication is assumed.

## 7. A higher original completed-loss clock tail

Fix 2<q<p_*(gamma) on H_(A_0,gamma), or 2<q<p_*(eta) on the same E_eta. Choose K>=1 so that E_QZ_w^q<=K uniformly on the indicated family, and put D=3*6^q*K. The constants below do not depend on the numerical cap, initial sector or permitted common stop.

The original LC first-hit argument must precede the moment estimate. For L>0 define
sigma_L=inf{k<nu:a_k>L}, with inf empty=infinity. Each event {sigma_L=k<nu} is an observed pre-answer cylinder. On each original record, monotonicity of the clock and alive density gives
sum_j d_j 1_(a_j>L)<=1_(sigma_L<nu)L_(sigma_L).
Use L_k<=1_A mathcal R_k only on the live cylinder k<nu, then the already established integrable proper stopped density cQ_R. Summing the disjoint cylinders by Tonelli gives
\[
 \mathfrak L_R\{a_j>L\}
 \le cQ_R(A\cap\{\sigma_L<\nu\})
 \le cQ_R(6Z_w>L)
 \le\min\{c,D L^{-q}\}.
 \tag{CET28}
\]
The middle containment is OQ's original pathwise origin/incidence bound: under this same Q_R, the weighted clock to T is at most 6(M_a+M_b). Only the first observed hit was transferred. No P continuation after that hit was changed to a Q continuation, no future current-event score was included in the density change, and the threshold remains strict. A permitted answer that crosses a later threshold retains its actual pre-answer clock.

Since e_P<=mathfrak L_R and its mass is at most m_R, its tail is bounded by min(m_R,DL^(-q)). For 0<r<q, split its layer integral at (D/m_R)^(1/q) to obtain
\[
 \int a_j^r\,de_P
 \le\frac{q}{q-r}D^{r/q}m_R^{1-r/q}.
 \tag{CET29}
\]
If m_R=0 both error measures are zero and no division is used. At r=0 take a_j^0=1 also at zero, and use their mass bounds.

For the other error part use sum d_j<=xi_R, the same proper-Q pathwise clock, and the exact identity xi_Rnu_Q=cf_RQ_R from CET25:
\[
 \int a_j^q\,de_Q
 \le6^q\int Z_w^q\xi_R\,d\nu_Q
 \le c6^qE_Q Z_w^q\le D .
 \tag{CET30}
\]
Holder under the finite measure e_Q gives integral a_j^r de_Q<=D^(r/q)m_R^(1-r/q). Combine this with CET27 and CET29:
\[
 \boxed{\quad
 \int a_j^r\,d|\widehat{\mathfrak L}_R-\mathfrak L_R|
 \le\left(1+\frac{q}{q-r}\right)
           D^{r/q}m_R^{1-r/q},\qquad 0\le r<q .
 \quad}\tag{CET31}
\]
At r=0 the displayed constant is exactly two. A measurable score F_R(omega,j) with |F_R|<=1+a_j^r has expectation difference at most 2m_R plus the right side. An original future functional specified only on P-supported counts requires a fixed measurable extension obeying that same bound on the Q-supported counts when defining its simulated expectation. There is no assertion that the two future laws agree. A q-tail alone is not called a finite q moment of the original completed measure; each asserted weighted order uses a strictly higher q.

## 8. Rates on one unchanged E_eta, including the square clock

SUI's original initial-likelihood moment, NWA's error identity and 0<=f_R<=1 imply for every fixed 1<p_0<3/(3-eta)
\[
 \epsilon_{\xi,R}
 \le (E_{p_R}\xi_R^{p_0})^{1/p_0}
       \epsilon_R^{\,1-1/p_0}
 \le C_{\eta,p_0}R^{-\beta_0},
 \qquad \beta_0=\frac23(1-1/p_0),\quad R\in E_\eta .
 \tag{CET32}
\]
This bound is under p_R, not q_R. It is inherited NWA19, credited to SUI's moment input; the new root bound applies under q_R and its genuine conditional currents, which is exactly where CET28 and CET30 require it.

Fix any 0<=r<p_*(eta), and then one q with max(2,r)<q<p_*(eta). Use m_R<=epsilon_(xi,R) in CET31. On that very same E_eta, with no additional scale selection,
\[
 \boxed{\quad
 \int a_j^r\,d|\widehat{\mathfrak L}_R-\mathfrak L_R|
 \le C_{\eta,p_0,q,r}
       R^{-\beta_0(1-r/q)}
 \longrightarrow0 .
 \quad}\tag{CET33}
\]
The constants are independent of the existing numerical cap. In particular r=2 is now permitted for every fixed eta in (0,1). This square-clock conclusion was absent from NWA's use of the all-real second moment alone; it does not claim that an absent endpoint there diverged.

For a concrete instance, take eta=1/2, p_0=7/6, q=12/5. Here h=1/2, b=2, p_*=5/2 and odd n=9 has alpha_9=7/17>q-2=2/5. Thus CET22 applies at this q. Also beta_0=2/21 and 1-2/q=1/6. On the original E_(1/2), of lower logarithmic density at least 1/5, CET33 yields
\[
 \int a_j^2\,d|\widehat{\mathfrak L}_R-\mathfrak L_R|
 \le C R^{-1/63}.
 \tag{CET34}
\]
Every inequality is strict where required, and n is fixed rather than increasing with R.

A second allowed choice is eta=7/8, p_0=4/3, q=3. Now gamma=17/8, h=7/8, b=5/4, p_*=17/5, p_0<24/17, and n=9 gives alpha_9=49/47>1. With beta_0=1/6, the square-clock rate is O(R^(-1/18)) on E_(7/8), whose lower logarithmic density is at least 1/17. This is a different fixed permitted family; no common-family assertion between these examples is intended.

More generally, for each fixed 0<=r<4 and each fixed 0<kappa<(4-r)/18, one can choose eta<1, p_0<3/(3-eta) and q<p_*(eta), with q>max(2,r), once so that beta_0(1-r/q)>kappa. Indeed as eta increases to one these permitted upper endpoints approach 3/2 and four, and the supremum of the product approaches (2/9)(1-r/4)=(4-r)/18. CET33 then gives O(R^(-kappa)) on that one chosen E_eta of positive lower logarithmic density. The family may depend on r and kappa. Neither r=4 nor the limiting rate exponent is included, and no single positive-density set carrying all these limiting choices is claimed.

## 9. Critical construction, credits and the remaining problem

The root part starts from finite free-graph switching with factorial integer weights and ordinary Wick domination. Fix all finitely many physical source and observer positions first. The adopted FE/CQT complete marked integer-record construction transfers their component partition and the fair component-color kernel to the critical free limit, including physical collisions and positive even edges. Infeasible finite sectors use the undivided identity. At each fixed R subsequently restore the full Gaussian source and observers; the summable majorant in CET13 is W_R^(n+4), and each M is at most W_R. This is the same fixed-source-then-full-source passage already justified in QOM/CMT, with the original cV^2 normalizer. It is not total variation convergence of all unrooted current arrays.

The finite matrices in CET14 are cutoffs of the constructed homogeneous critical covariance. Their full lambda and bubble bounds are applied after that construction; no H envelope is imposed on an adaptive hole. No R-uniform outer-box dominated-convergence claim or averaged moving-source path constant is used.

The completed part is defined directly on the actual critical full count laws of NWA and the established proper common prefix. Its new step is the countable disjoint first-hit-cylinder argument followed by deterministic tail integration. Actual losses are dominated by the integrable initial xi; their finite measures, padding after nu, off-support extension and all allowed last answers retain NWA/LC's conventions. No strict stopping decision is passed through a weak finite-box limit.

RM owns the true-Q two-visit estimate and all-real second moment. CRB and QOM own the colored-root/ordinary-pairing inputs; RUI owns the earlier fixed-H square uniform integrability and subcubic moments. CMT owns the arbitrary-odd-observer masked even-cycle contraction and pathwise diagonal absorption. SUI owns E_eta, its full-source envelope and original initial moments. LC owns the observed first-clock-hit transfer, OQ its proper rooted-origin incidence, and NWA owns the explicit natural-input full-count error decomposition and the original below-two comparison. CD's optional cap and FE/CQT's genuine critical records are unchanged. Their old authorships and reviews are not additional reviews of this note.

Root is the author of CMT, SUI and CQT, and the complete nonauthor reviewer of the frozen NWA candidate; NWA's sole author is /root/tgt_independent_review. Root formed the present general-envelope tail and its completed-clock application after fully reading those actual inputs. The prospective reviewer was sent only already frozen/published source pairs for preparation, not any new CET formula or proof step. No peer supplied the new CET derivation. The metadata records the actual formation, source bindings, complete reading and pair-freeze chronology.

The new contribution is CET10–22's weaker-envelope moment range and CET28–34's same-E_eta completed-clock transfer, including order two. It does not make the explicit natural-input sampler's physical score small: its output still contains NWA21's original P-completed term. Target-current sampling in that unrestricted statistical kernel is not a selected-spin construction. No positive native odd capture, residual source/exterior denominator bound, lambda_R-sized early-window mixing, deficit-collapse existence or intersection with an independently prescribed collapse family is proved. The original Binder floor, fixed-power all-real-mesh field, uniqueness, non-Gaussian hierarchy and full conformal/OS obligations remain OPEN.

All reasoning and the displayed arithmetic are written analysis. No mathematical program, enumeration, simulation, symbolic tool, received helper, shell or filesystem command was executed. Root uses only its own text/hash/tree administration and GitHub plugin calls for immutable own-unit blobs. The author-pair freeze changes no repository path or branch ref, no old object and no other unit.
