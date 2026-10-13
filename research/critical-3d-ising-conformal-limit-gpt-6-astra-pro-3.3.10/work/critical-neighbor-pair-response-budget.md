# Post-B43 true critical-profile response: a pair-covariance equivalence and a separated remainder

Unit **Ising 3.3.10**, batch45, 2026-10-13 UTC. Formation: /root/critical_profile_quantitative, /root/critical_profile_quantitative/pair_covariance_certificate and /root. **Adopted after one complete independent scoped PASS by /root/batch45_review_recovery, with zero mathematical R1, and actual complete root/principal-author reception of the final review and handoff.** The interrupted earlier review supplied no completed vote. The writer and its child did not read B44 for formation; root worked on B44 separately, and no B44 result is a mathematical premise here. The exact initial main/source/freeze remain historical objects. Only this status paragraph changed; all CP0–47, CP26a/b/c and every unnumbered proof remain as independently reviewed. The separated positive budget and original problem remain **OPEN**; B45 publication is a subsequent action.

## 0. Result and limits

The complete retained-endpoint cut response on the original critical nearest-neighbor lattice is, up to fixed positive constants depending only on the original \(\beta_c\), equal in size to a sum of **actual neighbor-pair energy covariances on the successive true deletion graphs**. Every such covariance retains the original long-range source profile. A finite-graph random-current formula identifies it with a nonconnection-weighted product of two actual source profiles; a pure two-point determinant gives a sufficient lower certificate.

A second quantitative result removes a genuine part of that budget. Under actual ordinary random interlacements, the contribution for which either source endpoint lies within distance \(L\) of the currently deleted vertex is at most
\[
 60(1-e^{-u/\gamma})\chi_{L+1}V_w,
 \qquad \chi_L:=\sum_{|x|_1\le L}G_{\mathbb Z^3}(0,x).
 \tag{CP0}
\]
Thus at \(u=\alpha/R\), any \(L_R\) satisfying \(\chi_{L_R+1}=o(R)\) leaves an equivalent positive-response question in the block where **both** source endpoints are farther than \(L_R\) from each deletion. The elementary \(G\le1\) already permits any \(L_R\to\infty\) with \(L_R=o(R^{1/3})\). No critical exponent or summable kernel envelope is assumed.

A further entrywise kernel bound removes the source-pair diagonal band. Using only the standard critical susceptibility divergence and an all-real Gaussian Riemann-sum argument, an explicit deterministic radius \(M_R=\lfloor\min(R^{1/4},(V_R/\|w_R\|_2^2)^{1/6})\rfloor\to\infty\) leaves an equivalent budget with all three distances among the deleted vertex and the two source endpoints larger than \(M_R\).

These are exact comparisons and an exclusion of negligible local channels. They do **not** prove a positive macroscopic response. The needed far-source nonconnection budget is still open. No Ising inverse-covariance M-matrix, covariance-response monotonicity under unrelated background changes, independent-coordinate RI Jensen step, forest reduction, change of temperature, or substitute source is used.

## 1. Original model and finite-graph notation

Write \(E=\mathbb Z^3\), \(\beta=\beta_c(E)\in(0,\infty)\), \(t=\tanh\beta\in(0,1)\), and let \(G_D\) denote the zero-field free Ising two-point function on an induced retained graph \(D\), extended by zero if either endpoint is absent. Write \(G_D(p,q)=\sum_{x,y}p_xq_yG_D(x,y)\) and \(V_w(D)=G_D(w,w)\). Each physical nearest-neighbor bond retains the original coupling \(\beta\). For the final application,
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\qquad
 V_R=\sum_{x,y\in E}w_R(x)w_R(y)G_E(x,y),\qquad R\ge1.
 \tag{CP1}
\]
More generally, for any nonzero nonnegative \(w\in\ell^1(E)\), set \(V_w=\sum_{x,y}w_xw_yG_E(x,y)\), so \(0<V_w\le\|w\|_1^2\). For finite graphs, \(J_e\ge0\) denotes the dimensionless coupling in the Gibbs exponent \(\sum_eJ_e\sigma_{e^-}\sigma_{e^+}\); every original physical bond has \(J_e=\beta_c\).

All limits in \(R\) are over real numbers. Ordinary interlacements have
\[
 P(\mathcal O^u\cap A=\varnothing)=e^{-u\operatorname{cap}_g(A)},
 \quad g=(-\Delta)^{-1},\quad \gamma=g(0),\quad
 P(v\in\mathcal O^u)=:p_u=1-e^{-u/\gamma},
 \tag{CP2}
\]
where \(\Delta\) has rate one along each directed nearest-neighbor edge. Only the singleton marginal in CP2 is needed for CP0. Different real \(R\) need not share a coupling of their obstacles.

First work on an arbitrary finite zero-field ferromagnetic graph \(K\), with nonnegative source \(z\) and \(U_z=\sum_xz_x\sigma_x\). For distinct \(a,b\), define
\[
 C_K(x,y;a,b):=\operatorname{Cov}_K(\sigma_x\sigma_y,\sigma_a\sigma_b),
 \quad C_K(z;a,b):=\operatorname{Cov}_K(U_z^2,\sigma_a\sigma_b)
 =\sum_{x,y}z_xz_yC_K(x,y;a,b).
 \tag{CP3}
\]
GKS gives nonnegativity. Coincident \(x=y\) gives zero exactly. Other repeated labels are permitted throughout.

## 2. An even-product covariance is controlled by pair covariances, with coefficient one

For every even set \(A\subseteq V(K)\),
\[
 0\le\operatorname{Cov}_K(U_z^2,\sigma_A)
 \le\sum_{\{a,b\}\subseteq A}C_K(z;a,b).
 \tag{CP4}
\]
The sum is over unordered distinct pairs. This section proves the upper bound; the lower bound is the usual GKS covariance inequality, applied termwise to the expansion of \(U_z^2\).

### 2.1 A finite odd-source star bound

On any finite zero-field ferromagnet and every odd set \(B\),
\[
 0\le\langle\sigma_x\sigma_B\rangle
 \le\sum_{a\in B}G(x,a).
 \tag{CP5}
\]
If \(x\in B\), the term \(a=x\) is one and the assertion follows from \(|\langle\sigma_x\sigma_B\rangle|\le1\). If \(x\notin B\), a current with source set \(\{x\}\cup B\) must connect \(x\) to at least one \(a\in B\). Add an independent sourceless current, take the union bound over that \(a\), and apply the finite switching lemma. Before discarding a factor bounded by one this gives the stronger bound
\[
 \langle\sigma_x\sigma_B\rangle
 \le\sum_{a\in B}G(x,a)\langle\sigma_{B\setminus\{a\}}\rangle.
 \tag{CP6}
\]
No conditioning at nonzero fields and no infinite-current limit occur in this argument.

### 2.2 Two-copy proof of CP4

It suffices to prove CP4 with \(U_z^2\) replaced by \(\sigma_x\sigma_y\), and then sum with coefficients \(z_xz_y\ge0\). For \(x=y\), both sides vanish. For \(x\ne y\), take independent copies \(\sigma,\sigma'\) and set \(\tau_q=\sigma_q\sigma'_q\). Conditional on \(\tau\), the \(\sigma\) law consists of independent zero-field Ising models on \(P=\{q:\tau_q=1\}\) and \(M=\{q:\tau_q=-1\}\), with coupling \(2J\) on edges internal to either side and no cross edges. This is a finite algebraic identity:
\[
 \sum_{\{q,r\}}J_{qr}(\sigma_q\sigma_r+\sigma'_q\sigma'_r)
 =\sum_{\{q,r\}}J_{qr}(1+\tau_q\tau_r)\sigma_q\sigma_r.
 \tag{CP7}
\]
Denote the same-side two-point function in this conditional law by \(G_\tau\). The identity
\[
 \operatorname{Cov}(X,Y)=\tfrac12 E[(X-X')(Y-Y')]
 \tag{CP8}
\]
shows that a contribution requires \(\tau_x\ne\tau_y\) and odd cardinalities of \(A\) on each side. On that event, write \(A_x\) and \(A_y\) for the subsets on the sides containing \(x\) and \(y\). The conditional contribution to the covariance is
\[
 2\langle\sigma_x\sigma_{A_x}\rangle_\tau
   \langle\sigma_y\sigma_{A_y}\rangle_\tau.
 \tag{CP9}
\]
Each factor is nonnegative. Apply CP5 to each odd set, multiply, and discard the odd-side indicator. The resulting upper bound is
\[
 2E_\tau\!\left[
 \mathbf1_{\{\tau_x\ne\tau_y\}}
 \sum_{\substack{a\in A\cap\operatorname{side}(x)\\
                 b\in A\cap\operatorname{side}(y)}}
 G_\tau(x,a)G_\tau(y,b)\right].
 \tag{CP10}
\]
For each unordered \(\{a,b\}\subseteq A\), its summand is precisely the CP8 representation of \(C_K(x,y;a,b)\): it vanishes unless \(a,b\) are on opposite sides, and its orientation is then uniquely determined by the sides of \(x,y\). Thus CP10 equals the right side of CP4, with coefficient one. Repeated labels \(x=a\), etc., use \(G_\tau(x,x)=1\), exactly as in CP5.

The doubled coupling in CP7 is used only inside this finite proof. No assertion about uniqueness, criticality, or infinite-volume limits at \(2\beta_c\) is made.

## 3. Exact star elimination and uniform single-deletion comparison

Let \(H\) be a finite induced nearest-neighbor graph at the original \(\beta\), let \(v\in H\), put \(K=H-v\), and require \(z_v=0\). Write \(N=N_H(v)\), \(d=|N|\le6\), and
\[
 Q_{K,N}:=\sum_{\substack{A\subseteq N\\|A|\text{ even}}}
 t^{|A|}\langle\sigma_A\rangle_K,
 \qquad q_m(t):=\sum_{\substack{0\le k\le m\\k\text{ even}}}{m\choose k}t^k
 =\frac{(1+t)^m+(1-t)^m}{2}.
 \tag{CP11}
\]
Then \(1\le Q_{K,N}\le q_d(t)\). Summing the spin at \(v\) gives the exact identity
\[
 \begin{split}
 d_H(v;z)&:=\langle U_z^2\rangle_H-\langle U_z^2\rangle_K\\
 &=\frac{\operatorname{Cov}_K(U_z^2,\cosh(\beta\sum_{a\in N}\sigma_a))}
         {\langle\cosh(\beta\sum_{a\in N}\sigma_a)\rangle_K}\\
 &=\frac1{Q_{K,N}}
   \sum_{\substack{A\subseteq N\\|A|\ge2\text{ even}}}
     t^{|A|}\operatorname{Cov}_K(U_z^2,\sigma_A).
 \end{split}
 \tag{CP12}
\]
The last equality follows by dividing the hyperbolic cosine by \((\cosh\beta)^d\) and expanding its even part. All covariance terms in CP12 are nonnegative.

Define the true pair budget after this deletion by
\[
 B_H(v;z):=\sum_{\{a,b\}\subseteq N_H(v)}C_{H-v}(z;a,b).
 \tag{CP13}
\]
Keeping only \(|A|=2\) in CP12 gives the lower bound. For the upper bound apply CP4, and sum the remaining even subsets of \(N\setminus\{a,b\}\). If \(d\ge2\),
\[
 \frac{t^2}{Q_{K,N}}B_H(v;z)
 \le d_H(v;z)
 \le\frac{t^2q_{d-2}(t)}{Q_{K,N}}B_H(v;z).
 \tag{CP14}
\]
For \(d=0,1\), both \(d_H(v;z)\) and \(B_H(v;z)\) are zero. In particular, for every degree at most six,
\[
 \boxed{c_-B_H(v;z)\le d_H(v;z)\le c_+B_H(v;z)},
 \quad c_-:=\frac{t^2}{1+15t^2+15t^4+t^6}>0,
 \quad c_+:=t^2(1+6t^2+t^4)<\infty.
 \tag{CP15}
\]
This comparison stays entirely at the original physical \(\beta_c\). It does not compare responses on different background graphs. For a single source \(U_z=z_x\sigma_x\), every covariance in CP13 vanishes and CP12 gives zero, correctly respecting the obstruction to a universal lower bound proportional to \(F(v)^2\).

## 4. Finite-current meaning and a true two-point lower certificate

Throughout this section, \(K\) is finite; the current probabilities below are not asserted on infinite graphs. For an even source set \(A\), let
\[
 Z_K^A=\sum_{\partial n=A}\prod_{e\in E(K)}\frac{J_e^{n_e}}{n_e!}.
 \tag{CP16}
\]
Denote the current weight by \(\mathfrak w_K(n)=\prod_eJ_e^{n_e}/n_e!\). The empty source sum is denoted \(Z_K^\varnothing\), and source labels use symmetric difference: for example \(xa\), also written \([xa]\), means \(\{x\}\triangle\{a\}\), which is empty if \(x=a\). A zero normalizing source sum is handled by unnormalized sums; the corresponding weighted probability below is zero.

For an even pair of source sets define the unnormalized-source functional
\[
 W_{A,B}(F):=\frac1{(Z_K^\varnothing)^2}
 \sum_{\partial n_1=A,\,\partial n_2=B}\mathfrak w_K(n_1)\mathfrak w_K(n_2)F(n_1+n_2).
\]
Let \(\mathcal F_B(N)\) mean that every connected component of \(N\) contains an even number of vertices of \(B\). The finite switching lemma reads
\[
 W_{A,B}(F)=W_{A\triangle B,\varnothing}
                    (F\mathbf1_{\mathcal F_B}).
\]
One can see the source-counting factor directly: at a fixed total current, replace each occupied edge by labelled copies and color them red or blue. Feasible red odd-source choices have the same number of colorings, by symmetric difference with a fixed realizing subgraph; infeasible choices have zero colorings. This accounts for the absence of an extra factor two.

Finite switching gives the following exact two-channel formula for all repeated labels:
\[
 \begin{split}
 C_K(x,y;a,b)
 &=G_K(x,a)G_K(y,b)
     P_K^{xa,yb}(a\not\leftrightarrow b)\\
 &\quad+G_K(x,b)G_K(y,a)
     P_K^{xb,ya}(a\not\leftrightarrow b).
 \end{split}
 \tag{CP17}
\]
Each probability concerns two independent currents with the displayed source sets, and connectivity in their sum. In particular, if \(x=y\), the event is impossible in either nonzero source sector, as required. If \(x=a,y=b\), the first sector is two sourceless currents and the second event is impossible; CP17 gives \(1-G_K(a,b)^2\).

For clarity, set \(A_1=G_K(x,a)G_K(y,b)\), \(A_2=G_K(x,b)G_K(y,a)\). The connected mass common to both source pairings is a number \(T\) with \(0\le T\le\min(A_1,A_2)\). Switching identifies the truncated four-point function as \(-2T\), so
\[
 C_K(x,y;a,b)=A_1+A_2-2T,
 \qquad
 |A_1-A_2|\le C_K(x,y;a,b)\le A_1+A_2.
 \tag{CP18}
\]
Here is a direct proof with the repeated labels preserved. Let \(S=[xy]\triangle[ab]\). Switching the \([ab]\) pair yields
\[
 C_K(x,y;a,b)=W_{S,\varnothing}
                         (\mathbf1_{\{a\not\leftrightarrow b\}}).
\]
On this event, source parity in the components containing \(a,b\) forces exactly one of the two alternatives \(x\leftrightarrow a,\ y\leftrightarrow b\) and \(x\leftrightarrow b,\ y\leftrightarrow a\). Count the four label occurrences before cancelling equal source labels; this also proves the statement in the degenerate cases. Switching on each alternative gives CP17. In each paired source sector, \(a\leftrightarrow b\) forces all four labelled vertices to be connected. This event has the same switched mass in the two sectors, giving the common \(T\) and CP18. Vertices whose repeated source labels cancel still belong to this connectivity event. No claim that either single pairing channel alone equals the covariance is used.

After summing over **ordered** \(x,y\) with the symmetric coefficient \(z_xz_y\), the two channels in CP17 agree by exchanging \(x,y\). Only at this point one obtains
\[
 C_K(z;a,b)=2\sum_{x,y}z_xz_yG_K(x,a)G_K(y,b)
                P_K^{xa,yb}(a\not\leftrightarrow b).
 \tag{CP19}
\]
No factor two is inserted in the pointwise CP17 formula.

Let \(F_a=\sum_xz_xG_K(x,a)\), and, when \(F_a>0\), let \(\mu_a(x)=z_xG_K(x,a)/F_a\). Summing the first inequality in CP18 gives
\[
 \begin{split}
 C_K(z;a,b)&\ge
 \sum_{x,y}z_xz_y\left|G_K(x,a)G_K(y,b)-G_K(x,b)G_K(y,a)\right|\\
 &=2F_aF_b\,\operatorname{TV}(\mu_a\otimes\mu_b,\mu_b\otimes\mu_a)\\
 &\ge2F_aF_b\,\operatorname{TV}(\mu_a,\mu_b).
 \end{split}
 \tag{CP20}
\]
Here \(\operatorname{TV}(p,q)=\tfrac12\sum|p-q|\); zero profile masses give zero terms. The final inequality is marginal contraction of total variation. This retains the actual two-point functions and supplies a lower certificate without reversing a known upper bound.

## 5. Infinite original graphs, fixed final source, and an actual monotone budget

The finite spin-correlation inequalities CP4 and CP12–15 pass to the infinite free state on each fixed induced graph by finite free exhaustion and the absolute source bound \(\|z\|_1^2\). The degree of any fixed deleted vertex stabilizes after finitely many boxes. Even-product moments in these formulae have their usual finite-free limits; source tails are dominated by \(2\|z\|_1\) times the discarded source mass. Thus no infinite \(2\beta_c\) state is needed.

For a fixed deterministic \(S\subseteq E\), keep the **final** source
\[
 z=w\mathbf1_{E\setminus S}
 \tag{CP21}
\]
throughout. Enumerate \(S\) by a fixed lattice order with finitely many predecessors per vertex, for instance increasing \(\ell^\infty\) radius then lexicographic order within each finite shell. Set \(S_n=\{v_1,\ldots,v_n\}\) and \(H_n=E\setminus S_n\), with the obvious stopping convention when \(S\) is finite. Define
\[
 B_j(S;w):=\sum_{\{a,b\}\subseteq N_{H_{j-1}}(v_j)}
                 C_{H_j}(z;a,b),
 \qquad \mathcal B_n(S;w):=\sum_{j\le n}B_j(S;w).
 \tag{CP22}
\]
Every term uses the actual graph **after** its specified deletion and the same final source, including zero coefficients at every future deleted vertex. Exact telescoping plus CP15 gives
\[
 c_-\mathcal B_n(S;w)
 \le G_E(z,z)-G_{H_n}(z,z)
 \le c_+\mathcal B_n(S;w).
 \tag{CP23}
\]
The sum \(\mathcal B_n\) is nondecreasing because earlier graphs and the source do not change when \(n\) increases. Since the middle expression is at most \(V_w\), it follows that
\[
 \mathcal B(S;w):=\sum_{j\ge1}B_j(S;w)
 \quad\text{exists and satisfies}\quad
 0\le\mathcal B(S;w)\le V_w/c_-.
 \tag{CP24}
\]
This does not assert monotonicity of any covariance under changes of its background graph.

The published ORM14–15 uniform induced-domain approximation, actually read in full for this exploration, identifies the middle limit. Fix an inner box \(J_L\). For all sufficiently large \(n\), \(H_n\cap J_L=(E\setminus S)\cap J_L\). Applying ORM15 with source \(z\le w\), and its deterministic error \(E_L(z)\le E_L(w)\to0\), yields
\[
 0\le G_{H_n}(z,z)-G_{E\setminus S}(z,z)\le E_L(w)
 \quad(n\text{ sufficiently large for this }L).
 \tag{CP25}
\]
The only imported critical uniqueness input is the original \(\beta_c\) uniform-domain result in ORM. The cut response therefore obeys the exact uniform comparison
\[
 \boxed{c_-\mathcal B(S;w)\le
 d_E(S;w):=G_E(z,z)-G_{E\setminus S}(z,z)
 \le c_+\mathcal B(S;w).}
 \tag{CP26}
\]
There is no missing budget limit or exchange of liminf with expectation. Countable source sums, finite-free approximation, and the fixed measurable enumeration show measurability; CP24 gives integrable domination. The constants hold for every order, though the budget itself may depend on the chosen order.

### 5.1 Source-tail control without a factor counting deleted vertices

For a finite cut \(F\), with a prescribed order compatible with CP22, let \(\mathcal B_F(q)\) denote its budget with any nonnegative source \(q\) vanishing on \(F\). Its quadratic kernel on retained \(x,y\) is
\[
 K_F(x,y):=\sum_{j\le|F|}\sum_{\{a,b\}\subseteq N_{H_{j-1}}(v_j)}
                 C_{H_j}(x,y;a,b).
\]
It is entrywise nonnegative and has zero diagonal. Apply CP23 to \(q=\delta_x+\delta_y\), for \(x\ne y\) outside \(F\). Both diagonal terms vanish and the two ordered cross terms cancel their common factor two, giving
\[
 0\le K_F(x,y)\le c_-^{-1}
       [G_E(x,y)-G_{E\setminus F}(x,y)]\le c_-^{-1}G_E(x,y).
 \tag{CP26a}
\]
The same bound is true on the diagonal. Consequently, if \(0\le p\le q\), both vanish on \(F\), and \(\|q\|_1\le W\),
\[
 0\le\mathcal B_F(q)-\mathcal B_F(p)
 \le c_-^{-1}[G_E(q,q)-G_E(p,p)]
 \le2c_-^{-1}W\|q-p\|_1.
 \tag{CP26b}
\]
The proof expands \(q_xq_y-p_xp_y=(q_x-p_x)q_y+p_x(q_y-p_y)\), whose coefficients are nonnegative. This is an entrywise kernel argument; it uses neither signed sources nor positive-semidefinite/Loewner order for a covariance difference.

For the compatible box prefixes \(F_N=S\cap J_N\), put \(z_N=w\mathbf1_{E\setminus F_N}\) and \(z_\infty=w\mathbf1_{E\setminus S}\). Their difference is supported outside \(J_N\), and CP26b yields
\[
 0\le\mathcal B_{F_N}(z_N)-\mathcal B_{F_N}(z_\infty)
 \le2c_-^{-1}\|w\|_1\sum_{x\notin J_N}w_x\longrightarrow0.
 \tag{CP26c}
\]
Thus these usual finite-window-source budgets have the same limit as CP24, and their expectations also converge by the uniform bound \(V_w/c_-\). There is no factor \(|F_N|\) multiplying the Gaussian source tail.

### 5.2 Infinite covariances and finite-current masses

For infinite graphs CP17–19 are used only through limits of their **weighted finite-graph masses** equal to the spin covariances. No global current nonconnection event is identified from local weak convergence. If desired, for positive \(F_aF_b\) define
\[
 \vartheta_K(z;a,b):=\frac{C_K(z;a,b)}{2F_aF_b}\in[0,1].
 \tag{CP27}
\]
It is the limit of finite-volume weighted nonconnection ratios at fixed \(K,z\); it is not asserted to be a probability under an unconstructed infinite current law. CP20 and the upper bound in CP18 pass directly as spin-correlation inequalities.

## 6. The local-source part has a vanishing original RI budget

For \(L\ge0\), decompose each \(B_j\) by the source endpoints in CP3. All source sums may be taken over \(E\setminus S\), since the final source vanishes elsewhere:
\[
 \begin{split}
 B_j^{\rm near}(S;w,L)&:=
 \sum_{\{a,b\}\subseteq N_{H_{j-1}}(v_j)}
 \sum_{\substack{x,y\\ |x-v_j|_1\le L\ \text{or}\ |y-v_j|_1\le L}}
 z_xz_y C_{H_j}(x,y;a,b),\\
 B_j^{\rm far}(S;w,L)&:=
 \sum_{\{a,b\}\subseteq N_{H_{j-1}}(v_j)}
 \sum_{\substack{x,y\\ |x-v_j|_1>L,\ |y-v_j|_1>L}}
 z_xz_y C_{H_j}(x,y;a,b).
 \end{split}
 \tag{CP28}
\]
All terms are nonnegative and \(B_j=B_j^{\rm near}+B_j^{\rm far}\). Sum over \(j\) to define \(\mathcal B^{\rm near},\mathcal B^{\rm far}\). The far term is exactly the pair covariance for the further restricted source \(z\mathbf1_{\{|x-v_j|_1>L\}}\) at each stage; this is a nonnegative block inside the unchanged full-source budget, not a replacement of \(V_w\).

Write \(G(x)=G_E(0,x)\), \(F=G*w\), and let \(\mathcal N=\{\pm e_1,\pm e_2,\pm e_3\}\). CP18, source positivity, and entrywise GKS for the two-point functions imply
\[
 B_j^{\rm near}\le
 2\sum_{\{e,f\}\subseteq\mathcal N}
 \sum_{|r|_1\le L}w(v_j+r)
 \big[G(r-e)F(v_j+f)+G(r-f)F(v_j+e)\big].
 \tag{CP29}
\]
The factor two is the union bound over which of the two ordered endpoints lies near \(v_j\). Only two-point functions in an upper bound have been replaced by their original full-lattice values. No pair covariance is compared between backgrounds.

For every two shifts \(r,f\), translation invariance and covariance Cauchy–Schwarz give
\[
 0\le\sum_vw(v+r)F(v+f)\le V_w.
 \tag{CP30}
\]
Indeed this sum is the covariance of \(\sum_xw_x\sigma_x\) with one of its translates, whose variance is again \(V_w\). This uses the ordinary positive-semidefinite covariance property, not any statement about the inverse matrix or a response kernel.

For \(S=\mathcal O^u\), Tonelli, CP2, CP29, and CP30 give
\[
 \begin{split}
 \frac{E\mathcal B^{\rm near}(\mathcal O^u;w,L)}{V_w}
 &\le2p_u\sum_{\{e,f\}\subseteq\mathcal N}
           \sum_{|r|_1\le L}[G(r-e)+G(r-f)]\\
 &=10p_u\sum_{e\in\mathcal N}\sum_{|r|_1\le L}G(r-e)
 \le60p_u\chi_{L+1}.
 \end{split}
 \tag{CP31}
\]
This proves CP0 for the actual correlated obstacle. The only disorder statistic used is the singleton probability. The true deletion graphs may depend on the entire obstacle; they were bounded pathwise before expectation.

## 7. A precise far-source criterion at the original scale

For \(w=w_R\), \(u_R=\alpha/R\), and deterministic radii \(L_R\ge0\), put
\[
 \mathfrak b_R:=\frac{E\mathcal B^{\rm far}(\mathcal O^{\alpha/R};w_R,L_R)}{V_R},
 \qquad
 \mathfrak d_R:=\frac{E d_E(\mathcal O^{\alpha/R};w_R)}{V_R}.
 \tag{CP32}
\]
CP26 and CP31 prove, for every real \(R\ge1\),
\[
 \boxed{c_-\mathfrak b_R\le\mathfrak d_R
 \le c_+\mathfrak b_R+
       \frac{60c_+\alpha}{\gamma R}\chi_{L_R+1}.}
 \tag{CP33}
\]
Consequently, if \(\chi_{L_R+1}/R\to0\),
\[
 \liminf_{R\to\infty}\mathfrak d_R>0
 \quad\Longleftrightarrow\quad
 \liminf_{R\to\infty}\mathfrak b_R>0.
 \tag{CP34}
\]
One may choose \(L_R\to\infty\) with \(L_R=o(R^{1/3})\) using only
\(\chi_{L_R+1}\le(2\lfloor L_R+1\rfloor+1)^3\). A stronger accepted estimate for the actual critical \(\chi_L\) would enlarge this removable radius; no such estimate is assumed in CP33–34.

The far restriction is distance from the currently removed vertex. It does not assert macroscopic source separation \(|x-y|\ge cR\); two distinct source endpoints may still lie close to one another. This distinction is not hidden in the positive-response criterion.

The original full variance loss differs from this retained-endpoint cut response by an explicitly negligible endpoint fee:
\[
 0\le 1-\frac{E V_{w_R}(E\setminus\mathcal O^{\alpha/R})}{V_R}
             -\mathfrak d_R
 \le2p_{\alpha/R}\le\frac{2\alpha}{\gamma R}.
 \tag{CP35}
\]
The first equality underlying CP35 splits \(G_E(w_R,w_R)-G_{E\setminus S}(z,z)\) into \(G_E(w_R,w_R)-G_E(z,z)\) and \(d_E(S;w_R)\); the union bound for either endpoint being occupied gives the displayed upper bound. Therefore CP34 is also an equivalent positive-loss criterion for the original Gaussian variance. This fixed-obstacle response is not silently identified with ORM's intensity-integrated retained-response measure.

At each deletion, CP20 applied to the far source supplies the sufficient two-point certificate
\[
 \mathcal B^{\rm far}\ge
 2\sum_j\sum_{\{a,b\}\subseteq N_{H_{j-1}}(v_j)}
 F_{j,a}^{\rm far}F_{j,b}^{\rm far}
 \operatorname{TV}(\mu_{j,a}^{\rm far}\otimes\mu_{j,b}^{\rm far},
                    \mu_{j,b}^{\rm far}\otimes\mu_{j,a}^{\rm far}).
 \tag{CP36}
\]
A positive normalized expectation of the right side would suffice. This determinant/TV condition is **not necessary**; equality of the normalized profiles need not make the actual pair covariance vanish. The exact current separation mass or covariance budget in CP32 remains the equivalent target.

## 8. Removing the source-pair diagonal band on an explicit diverging scale

The entrywise kernel argument also removes a different short-distance block. For a fixed infinite cut \(S\), the kernels of compatible finite prefixes increase on the final retained endpoint set; CP26a gives a limiting kernel \(K_S\) with
\[
 0\le K_S(x,y)\le c_-^{-1}G_E(x,y),\qquad K_S(x,x)=0.
 \tag{CP37}
\]
Set it to zero if either endpoint lies in \(S\), consistently with the final source. This is still an entrywise statement, not positive semidefiniteness of the response kernel.

Let \(\mathcal B^{\rm pair}(S;w_R,M)\) denote the part of the countable budget with \(|x-y|_1\le M\), regardless of distance from the deleted vertex. Define
\(A_R(h)=\sum_xw_R(x)w_R(x+h)\), so that \(A_R(0)=\|w_R\|_2^2\). Then, for every obstacle \(S\),
\[
 \mathcal B^{\rm pair}(S;w_R,M)
 \le c_-^{-1}\sum_{|h|_1\le M}G(h)A_R(h)
 \le c_-^{-1}\chi_M\|w_R\|_2^2.
 \tag{CP38}
\]
The last inequality is ordinary \(\ell^2\) Cauchy–Schwarz for two translates of \(w_R\). Masks and any further nonnegative block restrictions only reduce the left side.

### 8.1 The actual Gaussian variance exceeds its diagonal scale without an exponent assumption

Here we retain one named standard critical-susceptibility input,
\[
 \sum_{h\in\mathbb Z^3}G(h)=+\infty.
 \tag{CP39}
\]
Its applicability to the original Ising model is explicitly stated after Proposition 5.2 in the primary Aizenman–Duminil-Copin paper listed below. That statement is adopted; the sharpness theorem behind it is not newly proved here. No four-dimensional triviality theorem is imported into dimension three.

For every fixed lattice \(h\), completing the square in the unchanged Gaussian gives
\[
 A_R(h)=e^{-|h|_2^2/(4R^2)}
          \sum_xe^{-|x+h/2|_2^2/R^2},
 \qquad
 R^{-3}\sum_xe^{-|x+h/2|_2^2/R^2}\longrightarrow\pi^{3/2}.
 \tag{CP40}
\]
This convergence holds over all real \(R\). To check the tail as well as the local Riemann sum, partition \(\mathbb R^3\) into cubes of side \(1/R\) centered at the shifted lattice points. For \(f(y)=e^{-|y|_2^2}\), the difference between its center value and its value anywhere in a cube is at most \(C/R\) times \((1+|y|_2)e^{-|y|_2^2/4}\), with a fixed \(C\) for \(R\ge1\). This follows by the mean-value theorem and a bound for \(|\nabla f|\) within fixed distance of \(y\). The envelope is integrable, so summing the integrated cube errors gives \(O(1/R)\). No integer sequence of radii or mesh sizes is selected.

It follows that \(A_R(h)/A_R(0)\to1\) for each fixed \(h\). Put
\[
 v_R:=\frac{V_R}{\|w_R\|_2^2}
       =\sum_hG(h)\frac{A_R(h)}{A_R(0)}.
 \quad\text{Then}\quad v_R\longrightarrow+\infty.
 \tag{CP41}
\]
For a precise justification, retain any fixed finite set of \(h\) in the nonnegative sum. Its limiting contribution is its \(G\)-sum. Those finite sums are unbounded by CP39, which proves CP41. There is no exchange of a divergent full sum with a limit, no monotonicity assertion for \(v_R\), and no assumption of a power law or amplitude.

### 8.2 Three pairwise separated marks carry the equivalent remaining question

Choose the deterministic integer radius
\[
 M_R:=\left\lfloor\min\{R^{1/4},v_R^{1/6}\}\right\rfloor.
 \qquad M_R\to\infty,
 \qquad
 \frac{\chi_{M_R}}{v_R}\le\frac{27}{\sqrt{v_R}},
 \quad
 \frac{\chi_{M_R+1}}R\le125R^{-1/4}.
 \tag{CP42}
\]
Here \(M_R\ge1\), since \(R\ge1\) and \(v_R\ge1\). The bounds use only \(G\le1\), the containment of an \(\ell^1\) ball in its cube, \((2M+1)^3\le27M^3\), and \((2M+3)^3\le125M^3\) for \(M\ge1\).

Define the actual successive-graph remainder
\[
 \mathcal T(S;w_R,M_R):=
 \sum_j\sum_{\{a,b\}\subseteq N_{H_{j-1}}(v_j)}
 \sum_{\substack{x,y\notin S\\
 \min\{|x-v_j|_1,|y-v_j|_1,|x-y|_1\}>M_R}}
 w_R(x)w_R(y)C_{H_j}(x,y;a,b),
 \qquad
 \mathfrak t_R:=\frac{E\mathcal T(\mathcal O^{\alpha/R};w_R,M_R)}{V_R}.
 \tag{CP43}
\]
It is a nonnegative block of the same full budget. In a finite-volume version of any summand, CP17 can still be symmetrically summed with the extra \(|x-y|_1>M_R\) mask: that mask is invariant under exchanging \(x,y\), so the result is twice the \(xa,yb\) nonconnection mass with the same mask. The mask couples the two source choices; it is not silently treated as a product of two separately restricted source profiles. In infinite graphs the mass is again defined through the corresponding spin-covariance limits, not a presumed global current law.

The deleted blocks may overlap; a union upper bound is sufficient. CP31 and CP38 give
\[
 \begin{split}
 0\le\frac{E\mathcal B(\mathcal O^{\alpha/R};w_R)}{V_R}-\mathfrak t_R
 &\le60p_{\alpha/R}\chi_{M_R+1}
       +\frac{\chi_{M_R}}{c_-v_R}\\
 &\le\varepsilon_R:=
       \frac{7500\alpha}{\gamma}R^{-1/4}
       +\frac{27}{c_-\sqrt{v_R}}\longrightarrow0,\\
 c_-\mathfrak t_R&\le\mathfrak d_R
          \le c_+\mathfrak t_R+c_+\varepsilon_R.
 \end{split}
 \tag{CP44}
\]
By CP35, a positive lower limit of the original full Gaussian variance loss is therefore equivalent to a positive lower limit of \(\mathfrak t_R\), over all real \(R\). This is a genuine reduction to three marks \(v_j,x,y\) whose pairwise distances all diverge. It does not make them separated by a fixed positive multiple of \(R\); \(M_R\le R^{1/4}\). In this remainder, the four current labels \(x,y,a,b\) are distinct, because \(a,b\) are distinct nearest neighbors of \(v_j\) and \(M_R\ge1\).

No positive lower bound for \(\mathfrak t_R\) is paid. The remaining current separation factors may be small, and the true updated graph profiles have not been bounded below by their initial full-lattice counterparts.

## 9. A physical NN example showing that the determinant certificate is not necessary

Let \(a=e_1\), \(b=e_2\), \(x=e_1+e_2\), \(p=e_1+e_3\), \(q=e_2+e_3\), \(y=e_3\). Their induced NN graph \(K\) is the six-cycle
\(a-x-b-q-y-p-a\). Adding \(v=0\) gives an induced NN graph whose neighbors of \(v\) are exactly \(a,b,y\). Take \(z\) supported on \(x,y\), with their exact original Gaussian coefficients; this is the final retained source for the deterministic cut \(S=\{v,a,b,p,q\}\) when \(v\) is deleted first.

The symmetry exchanging coordinates one and two fixes \(x,y\) and exchanges \(a,b\). Therefore \(\mu_a=\mu_b\), and the TV lower certificate for \(C_K(z;a,b)\) is zero. But take the first current to be the single edge \(x-a\), and the second the two-edge path \(y-q-b\), all other occupations zero. They have sources \(xa,yb\), their sum does not connect \(a,b\), and their unnormalized weight is \(\beta^3>0\). The reverse endpoint ordering has the corresponding disjoint paths. Thus CP19 gives
\[
 C_K(z;a,b)\ge\frac{4z_xz_y\beta^3}{(Z_K^\varnothing)^2}>0.
 \tag{CP45}
\]
This finite physical example only prevents turning CP36 into an equivalence. It makes no macroscopic claim and does not replace the actual RI law by this deterministic cut.

## 10. A separate finite-cut lower certificate

There is another exact sufficient certificate for a pair covariance, which does not require profile-TV separation. In a finite graph \(K\), fix a vertex partition \(V(K)=A\sqcup A^c\) with \(a\in A,b\in A^c\). Let \(K^{\rm cut}\) remove its crossing edges while retaining the same vertex set, and set \(J(\partial A)=\sum_{e\in\partial A}J_e\). In CP19 retain only current pairs that use none of these crossing edges. Then
\[
 C_K(z;a,b)\ge
 2\left(\frac{Z_{K^{\rm cut}}^\varnothing}{Z_K^\varnothing}\right)^2
       F_{K^{\rm cut},z}(a)F_{K^{\rm cut},z}(b)
 \ge2\operatorname{sech}^2(J(\partial A))
       F_{K^{\rm cut},z}(a)F_{K^{\rm cut},z}(b).
 \tag{CP46}
\]
To verify the normalization, the physical partition function is \(2^{|V|}Z_K^\varnothing\). Since the cut keeps all vertices, including isolates, this factor cancels in the ratio. In the cut graph, flipping all spins in \(A\) makes the crossing energy change sign. Hence
\[
 \frac{Z_K^\varnothing}{Z_{K^{\rm cut}}^\varnothing}
 =E_{K^{\rm cut}}e^{\sum_{e=rs\in\partial A}J_e\sigma_r\sigma_s}
 =E_{K^{\rm cut}}\cosh\!\left(\sum_{e=rs\in\partial A}J_e\sigma_r\sigma_s\right)
 \le\cosh J(\partial A),
 \tag{CP47}
\]
which proves CP46. The source profiles on the right are the actual cut-graph profiles. They cannot be increased to their full-graph values in a lower bound without a new comparison. A large crossing energy also makes this certificate small. No RI geometry is proved to supply the required low-cost separating cuts with two substantial retained source profiles.

## 11. Source intake, authorship, and remaining gap

All of the following local files were actually read in full during this exploration; their identities were checked before 2026-10-13 01:04:43 UTC:

| Actual full read | Bytes / LF | Git blob | SHA256 |
|---|---:|---|---|
| `ising-model/AGENTS.md` | 817 / 30 | `0f0b092d419aeb62b1cccce22a8c66929b38e05a` | `49ff520dbef71839bf31dc590e8e94e1795d5ef27eb247341e09a6d159f16e25` |
| `post43-full-cut-quantitative-exploration.md` | 12720 / 192 | `a7ba280fb7a4c912b765f61ccba5b1bb9ddfe2bd` | `fd2fe314abf468fa71ffb0ad802337adadf29f9a0a4ec8f597fff7b2cec8931a` |
| `post43-ri-conditional-jensen-obstruction.md` | 10586 / 147 | `4870e292038131b13a2e57d1eaf9c91dd23ca612` | `9109a5f71518d22bda0117c0fe5fcf33031837899ffd704a7c5924a1887b5db2` |
| own-unit `work/obstacle-response-measure.md` | 22312 / 255 | `70a39d1e8d71c65b0d6f69ce7b51ae5dd2b0264c` | `a8404386f5d1f804ff9109b7127d15e8171f5320bf6a4f4ee0e3e59228bd5137` |

Additional author-side formation checkpoints actually read in full before 2026-10-13 01:11:31 UTC:

| Checkpoint | Bytes / LF | Git blob | SHA256 |
|---|---:|---|---|
| `post43-root-countable-cut-budget-formation.md` | 10521 / 142 | `e26256ed9d51ddea13b80a9b5d9bcbeae62a90b3` | `7a1da7440455c5aadb95cfa73cdb3db3d0fe5f34fe1b1a07241f831b2efd9b7c` |
| `pair-covariance-certificate-new.md` | 22814 / 754 | `3246512389a4a9b163127b1fc93397106d58aecc` | `9c87b961f4ed884fca7eae9eb88224417447c318665de90fa4fcc5736a1119b0` |

Root's note uses \(\ell^\infty\) near-source balls; CP28–36 deliberately use \(\ell^1\) balls throughout. The factor-60 proof is valid for either convention because a nearest-neighbor shift embeds the radius-\(L\) ball in the corresponding radius-\(L+1\) ball. The two susceptibility symbols are not identified across those different definitions.

An additional root formation note, `post43-root-gaussian-diagonal-band-formation.md`, was actually read in full before 2026-10-13 01:13:48 UTC: 5596 bytes / 82 LF, Git blob `0079cfa65f9165ef029b97eaa71641e1d158d5c8`, SHA256 `cef4b8cd06e9e16de67487f70cf8d0fdde5383c1ca381cf7ddf0f01b31e5306c`. Its Gaussian shifted-grid proof and explicit radius choice were reconstructed before incorporation in Section 8.

The first two scratch results are incoming unreviewed exploration, not newly adopted published theorems. The new argument does not need the prior DSS upper bound or the forest theorem. The published ORM14–15 uniform critical induced-domain approximation is adopted only for CP25. Its whole local body was read, but its independent report, remote immutable body, and ancestors were not freshly re-audited here.

Fresh external primary intake: Aizenman–Duminil-Copin–Sidoravicius, *Random Currents and Continuity of Ising Model's Spontaneous Magnetization*, authors' PDF dated February 20, 2014, [33 pages](https://www.unige.ch/~duminil/publi/Ising3d.pdf), web extraction 2078 lines. Actual operative reading includes the complete current definitions, source representation, and Lemma 2.2 with its full proof at extraction lines 494–791, obtained across `turn243view0` and `turn242view0`; the initial open also displayed/read lines 0–151. Targeted find returned additional separated ranges, which are not counted as a full paper read. The finite switching lemma is the sole fresh external mathematical premise for Sections 2 and 4. No raw PDF identity or entire-paper proof review is claimed.

Fresh external primary intake for CP39: Aizenman–Duminil-Copin, *Marginal triviality of the scaling limits of critical 4D Ising and \(\varphi_4^4\) models*, [arXiv:1912.07973v4 HTML](https://arxiv.org/html/1912.07973v4), 1681 extracted lines. This author actually read the complete returned range 617–863 in `turn259view0`, including the scope discussion at 621–648 and Proposition 5.2 plus its following critical-nonsummability statement at 720–739, before 2026-10-13 01:13:48 UTC. Only that stated original critical-susceptibility interface is adopted. No entire-paper proof review, raw-byte identity, extra infrared estimate, or four-dimensional main theorem is claimed.

An orienting lookup also displayed Duminil-Copin's survey *Random currents expansion of the Ising model*, extraction lines 801–1001, including equation (24). It was not used as the primary proof source: the finite identities above are derived from the complete primary switching lemma. No theorem about high-dimensional triviality, infrared bounds, or exact critical powers from that displayed survey is adopted.

Formation contribution: the assigned author developed exact star elimination, the pair comparison, the whole-cut/near-source budget and CP31–36. The child collaborator separately reconstructed finite switching, the coefficient-one duplicate argument, repeated-source cases, profile-TV formula and the six-cycle check, and supplied the specified-cut certificate CP46–47; this was author-side parallel algebra, **not an independent review**. Root identified the clean fixed-final-source monotone budget and recommended using the already published ORM uniform induced-domain continuity; root also insisted on keeping doubled-coupling and infinite-current event limits outside the claims. Root also supplied the all-real Gaussian argument and explicit triple-separation radius after the assigned author proposed the kernel diagonal-band estimate. Those are author-side contributions, not votes. The complete child proof checkpoint (754 LF) and root countable-budget formation note (142 LF) were actually received and read in full before 2026-10-13 01:11:31 UTC. Their contribution is part of this author-side formation; no independent vote is added.

The unresolved estimate is now precise: at the original \(u=\alpha/R\), show a positive normalized expected sum of the true separated pair covariances in CP43, equivalently their finite-current separation masses, on the whole sequence of actual deletion graphs. Neither the actual profile factors nor the separation factors have a sufficient lower bound in this exploration. The determinant bound may vanish even when the covariance is positive, and no background-graph monotonicity is available to replace the successive factors by their initial critical values. The macroscopic positive response, native capacity payment, non-Gaussian limiting field, uniqueness of a power law, OS and SCT conclusions all remain **OPEN**. No numerical test, computer enumeration, fitted exponent or analogy served as proof.
