# Native energy overlap and the negative clock response

Written 2026-10-12 from the clean batch baseline `354c8512`. The complete [entry](../ENTRY.md) was reread. This note continues the actual crossover in [crossover-energy-response.md](crossover-energy-response.md). Its new ingredients are a comparison for two arbitrary local even spin observables, a quantitative overlap of the specific insertion \(T_\theta\) with the native energy, and a finite-flow bound for the exact negative clock term. The already paid quadratic-response and posterior-length budgets are retained as inputs.

Let \(E=E_B-E_\theta E_B\) and \(T=T_\theta-E_\theta T_\theta\), under the unchanged actual cooling law \(Q_\theta\). There are positive constants, independent of \(N\) and \(0\le\theta\le\theta_N^*\), such that

\[
\boxed{
\begin{gathered}
\operatorname{Var}_\theta T_\theta
\le C[\operatorname{Var}_\theta E_B+N^3],\\
\operatorname{Cov}_\theta(T_\theta,E_B)
\ge c\operatorname{Var}_\theta E_B-CN^3,\\
\operatorname{Var}_\theta E_B
\le C[\operatorname{Var}_\theta T_\theta+N^3].
\end{gathered}}
\tag{1}
\]

Consequently, whenever the actual energy variance dominates \(N^3\), its linear projection onto this particular local insertion retains a fixed positive fraction of its variance. An explicit version below also holds for the actual heat-bath slow sector. These are full-spin overlap statements, not an inference from a Gaussian field projection.

For the negative clock contribution in the exact fourth-response decomposition, a separate estimate gives

\[
\boxed{0\le\Lambda_C\le C\Delta_\theta,
\qquad 0\le C_P\le C\Delta_\theta,}
\tag{2}
\]

where \(\Delta_\theta=-\kappa_{4,Q_\theta}(X)\), the quartet \(C\) and pair \(P\) belong to the specified local star, and the original source \(X\) is unchanged. Thus its integrated negative magnitude is at most
\(C\min\{1,N^3\int_0^{\theta_N^*}\Delta_\theta\,d\theta\}\). No proved deficit rate makes this bound vanish at the true crossover. Neither (1) nor (2) supplies a nonzero integrated negative-response floor or proves uniform integrability of the crossover-normalized energy.

## Actual path and insertion

Keep the original critical state \(\mu=\mu_{\beta_c}^{\mathrm f}\), buffered cube \(B_N\), and all native edges meeting it:

\[
F_B=\{\{u,v\}:u\sim v,\ \{u,v\}\cap B_N\ne\varnothing\},
\qquad E_B=\beta_c\sum_{e\in F_B}\sigma_e,
\qquad
\frac{dQ_\theta}{d\mu}=\frac{e^{-\theta E_B}}{\mu e^{-\theta E_B}}.
\tag{3}
\]

Fix the original \(f\ge0\), its critical variance \(V_N\), and \(X=\sum_x f(x/N)\sigma_x/\sqrt{V_N}\). The actual crossover \(\theta_N^*\) is determined by \(E_{Q_{\theta_N^*}}X^2=b_*\in(0,1)\). No source coefficient is changed under cooling.

Let \(Y_B=V(F_B)\). At each \(y\in Y_B\), write its true conditional mean as \(m_y=E_y\sigma_y\), and put

\[
M_{y,i,\theta}
=\frac{m_y(\sigma_i=+1)-m_y(\sigma_i=-1)}2,
\qquad
T_{y,\theta}=-\sum_{i\sim y}M_{y,i,\theta},
\qquad T_\theta=\sum_{y\in Y_B}T_{y,\theta}.
\tag{4}
\]

All six neighbors of every endpoint are present, including every exterior boundary star. Each \(M_{y,i,\theta}\) lies in \([0,1]\), and each \(T_{y,\theta}\) is an even polynomial of its six neighbor spins with uniformly bounded Walsh coefficients. Fix the inherited \(\theta_0<1\) small enough that the strict all-boundary coefficient bound \(r_{\alpha,P}\ge d_*/2>0\) holds. Since \(\theta_N^*\to0\), the entire crossover is eventually contained in \([0,\theta_0]\).

## Two-region local-even covariance comparison

The following lemma is the common input for (1) and for the local-even spatial consequences developed separately in this batch. It extends the earlier [remote quadratic boundary transfer](boundary-local-response.md); its source and target now both occupy finite local regions.

Work first in a finite free zero-field nearest-neighbor Ising volume, with
\(0<j_-\le J_e\le j_+<\infty\) on every native edge used below. Let \(D_1,D_2\) be disjoint fixed-size lattice boxes, with at least one layer of vertices between them and with their incident edges present in the volume. Their induced graphs are 2-vertex-connected. Let \(A\subset D_1\), \(B\subset D_2\) have even cardinality, and let \(f_1\subset D_1\), \(f_2\subset D_2\) be any prescribed native edges. Then

\[
\boxed{0\le\operatorname{Cov}_J(\sigma_A,\sigma_B)
\le C\operatorname{Cov}_J(\sigma_{f_1},\sigma_{f_2}).}
\tag{5}
\]

The constant depends only on the fixed local box sizes and the coupling interval, not on the separation, volume, exterior configuration, or choices of the even subsets. Empty subsets have zero covariance and require no separate event.

### Exact normalized replica event

Take two independent Ising replicas \(\sigma,\tau\), put \(\eta_x=\sigma_x\tau_x\), and attach the Edwards–Sokal bonds \(\omega\) of the conditional \(\sigma\) law. Only edges with equal endpoint \(\eta\)-values may be open, and their conditional Ising coupling is \(2J_e\). The exact joint law, already derived in the boundary note, is

\[
\mathbb P_J(\eta,\omega)
=\frac{2^{k(\omega)}}{Z_J^2}
\prod_{e=uv}
\left[e^{-2J_e\mathbf1\{\eta_u=\eta_v\}}
(e^{4J_e}-1)^{\omega_e}
\mathbf1\{\omega_e=0\text{ or }\eta_u=\eta_v\}\right].
\tag{6}
\]

Conditional on \((\eta,\omega)\), \(\sigma\) is an independent uniform sign on each open cluster, whose \(\eta\)-colour is constant. For \(\eta_A=\prod_{x\in A}\eta_x\), define

\[
\mathcal E_{A,B}
=\{\eta_A=\eta_B=-1;\ \text{every open cluster meets }A\cup B
\text{ in an even number of vertices}\}.
\]

The source regions are disjoint, so no symmetric-difference correction is needed. The replica difference identity gives

\[
\begin{aligned}
\operatorname{Cov}_J(\sigma_A,\sigma_B)
&=\tfrac12E[(\sigma_A-\tau_A)(\sigma_B-\tau_B)]\\
&=2E[\sigma_A\sigma_B\mathbf1\{\eta_A=\eta_B=-1\}]\\
&=2\mathbb P_J(\mathcal E_{A,B}).
\end{aligned}
\tag{7}
\]

The last equality uses the independent cluster signs. It is a positive event under one actual normalized measure; no independently resampled exterior is introduced.

On \(\mathcal E_{A,B}\), the number of vertices of \(A\) with negative \(\eta\)-colour is odd. Since \(|A|\) is even, its positive-colour count is odd as well. In each colour there is therefore an open cluster meeting \(A\) an odd number of times. The cluster parity condition in the event forces that same cluster to meet \(B\) an odd number of times. Hence there is at least one positive-colour cluster and one negative-colour cluster connecting \(D_1\) to \(D_2\). These two clusters are vertex-disjoint.

### Two-ended local completion

Condition on every \(\eta\)-value outside \(D=D_1\cup D_2\), and every \(\omega\)-value on edges not incident to \(D\). For an outside configuration admitting an \(\mathcal E_{A,B}\)-completion, choose one open path in each of the two differently coloured crossing clusters.

For each path, keep the portion after its last exit from \(D_1\) before its first entrance into \(D_2\). The middle portion lies outside both boxes. The two retained portions have different colours, so they are disjoint, and their endpoint vertices in each box are distinct. Their outside vertices and edges are part of the conditioned configuration. The outgoing and incoming edges incident to the boxes are retained in the new completion.

Inside each \(D_i\), connect its two retained boundary vertices to the unordered endpoints of \(f_i\) by vertex-disjoint paths. The vertex version of Menger's theorem applies: deletion of fewer than two vertices cannot separate two sets of size two in a 2-vertex-connected graph. If the sets overlap, paths of length zero are allowed; after removing a common endpoint, connectivity of the remaining graph supplies the other path. The matching is free, so no prescribed-order linkage theorem is needed.

Open these four local paths and the retained incoming/outgoing edges, and close every other edge incident to \(D\). Give each local path the colour of its retained exterior portion, and assign arbitrary colours to all remaining vertices of \(D\). Because the two paths within each box are disjoint, these assignments are consistent. Every newly open edge joins equal colours. The resulting completion has one positive-colour and one negative-colour connection between the endpoints of \(f_1\) and \(f_2\), with the appropriate matching. It therefore realizes the bond-pair event representing \(\operatorname{Cov}_J(\sigma_{f_1},\sigma_{f_2})\).

This construction has a uniform positive conditional probability. If \(L\) is the number of edges incident to \(D\), there are at most \(2^{|D|+L}\) completions. Between any two admissible completions, (6) bounds the weight ratio by

\[
R_D=2^L e^{2j_+L}
\max\{1,e^{4j_+}-1,(e^{4j_-}-1)^{-1}\}^{L}.
\tag{8}
\]

The factor \(2^{k(\omega)}\), including cluster connections through the fixed exterior, is retained: changing at most \(L\) bond variables changes \(k\) by at most \(L\). Thus every admissible completion has conditional probability at least
\(c_D=(2^{|D|+L}R_D)^{-1}>0\). The size of \(D\) is bounded independently of the distance between its two components.

If the initial event is possible, the target event has conditional probability at least \(c_D\); if it is impossible, its probability is zero. Therefore

\[
\mathbb P_J(\mathcal E_{A,B}\mid\mathrm{outside})
\le c_D^{-1}\mathbb P_J(\mathcal E_{f_1,f_2}\mid\mathrm{outside}).
\]

Integrating and using (7) proves (5).

### Even local polynomial

Let \(U\) and \(V\) be even spin polynomials supported in \(D_1,D_2\), with bounded sums of absolute Walsh coefficients. Expanding them and applying (5) to every nonconstant term gives

\[
\boxed{|\operatorname{Cov}_J(U,V)|
\le C_{U,V}\operatorname{Cov}_J(\sigma_{f_1},\sigma_{f_2}).}
\tag{9}
\]

The constants can be uniform over deterministic coefficient families with a common bound. This includes the parameter-dependent polynomials in (4). The comparison does not require \(U,V\) themselves to be increasing or to have nonnegative Walsh coefficients.

For the actual cooling path, take \(j_-=(1-\theta_0)\beta_c\), \(j_+=\beta_c\). First apply the finite argument in free outer boxes containing the local regions and their incident edges. At fixed \(N,\theta\), the cooled laws converge to (3), since its likelihood is a bounded positive cylinder function and its actual normalizer converges. Every covariance in (5)–(9) passes to that limit with the same constant. The scale limit is taken afterward.

## Variance comparison with the actual native energy

For each \(y\in Y_B\), choose a target edge \(f_y\in F_B\) within distance one of \(y\). If \(y\in B_N\), take \(f_y=\{y,y+e_1\}\). If \(y\notin B_N\), take its unique inward edge to the cube. Every target edge is used a bounded number of times. Both \(T_{y,\theta}\) and its target fit in \(D_y=y+\{-2,-1,0,1,2\}^3\).

For \(|y-z|_\infty\) greater than a fixed constant, (9) gives

\[
|\operatorname{Cov}_\theta(T_{y,\theta},T_{z,\theta})|
\le C\operatorname{Cov}_\theta(\sigma_{f_y},\sigma_{f_z}).
\tag{10}
\]

There are only \(O(N^3)\) remaining nearby pairs, and their covariances are bounded uniformly because \(|T_{y,\theta}|\le6\). Summing (10), using bounded target multiplicity and GKS nonnegativity of every bond covariance, proves

\[
\operatorname{Var}_\theta T_\theta
\le CN^3+C\sum_{e,f\in F_B}\operatorname{Cov}_\theta(\sigma_e,\sigma_f)
\le C[\operatorname{Var}_\theta E_B+N^3].
\tag{11}
\]

Every boundary term of (4) is included. No extra uncooled edge sum is left on the right.

## Positive full-spin overlap

Let \(K_\theta=\sum_x(I-E_x)\) be the actual positive heat-bath operator on local observables, with its closed Dirichlet form \(\mathcal D_\theta\). Define

\[
S_y^B=\sum_{z:\{y,z\}\in F_B}\sigma_z,
\qquad
\mathcal H_{B,\theta}=\frac{\beta_c}{2}\sum_{y\in Y_B}S_y^B m_y,
\qquad
J=E_B-\mathcal H_{B,\theta}=\tfrac12K_\theta E.
\tag{12}
\]

This is the inherited exact all-boundary heat-bath identity. Put \(d_E=\mathcal D_\theta(E_B)=\langle E,K_\theta E\rangle\). Only \(O(N^3)\) sites affect the energy, with uniformly bounded single-site differences, so

\[
d_E\le CN^3,
\qquad \operatorname{Cov}_\theta(J,E_B)=\tfrac12d_E.
\tag{13}
\]

The strict local coefficient argument from [collective-composite-response.md, equation (39)](collective-composite-response.md#uniform-sign-at-boundary-stars) applies to every positive pair-heating observable \(F\), including \(F=E_B\). Put

\[
\mathcal S_E=\sum_{y\in Y_B}
\sum_{\substack{P\subset\mathcal N(y)\\|P|=2}}
\operatorname{Cov}_\theta(\sigma_P,E_B).
\]

GKS and the inherited ordered raw fourth Wick increment give

\[
\operatorname{Cov}_\theta(T_\theta,E_B)\ge2d_*\mathcal S_E.
\tag{14}
\]

The other local expansion used there also retains its validity for \(F=E_B\):

\[
|\operatorname{Cov}_\theta(\mathcal H_{B,\theta},E_B)|
\le30\beta_c\mathcal S_E.
\tag{15}
\]

For completeness, \(|S_y^Bm_y|\le6\), so every even Walsh coefficient is at most six in absolute value. Differentiating the ordered raw fourth Wick remainder bounds a local quartet response by the sum of its six pair responses. Differentiating the sixth raw Wick remainder bounds its response by three times the sum of its fifteen pair responses. A fixed neighbor pair lies in six quartets and one sextet, so its total coefficient is at most \(6+6\cdot6+3\cdot6=60\), before the factor \(\beta_c/2\). This proves (15). These are normalized positive pair-coupling derivatives; no general higher-cumulant sign is invoked.

From (12)–(15),

\[
\begin{aligned}
\operatorname{Cov}_\theta(T_\theta,E_B)
&\ge\frac{d_*}{15\beta_c}
|\operatorname{Var}_\theta E_B-d_E/2|\\
&\ge c\operatorname{Var}_\theta E_B-CN^3.
\end{aligned}
\tag{16}
\]

Cauchy–Schwarz then implies the reverse variance comparison in (1): if \(v_E=\operatorname{Var}_\theta E_B\), \(v_T=\operatorname{Var}_\theta T_\theta\),
\(cv_E\le\sqrt{v_Ev_T}+CN^3\), and the elementary quadratic inequality gives \(v_E\le C(v_T+N^3)\).

In particular, for a fixed sufficiently large \(M\),

\[
v_E\ge MN^3
\quad\Longrightarrow\quad
\boxed{\frac{\operatorname{Cov}_\theta(T_\theta,E_B)^2}{v_T}
\ge c v_E.}
\tag{17}
\]

The left side is exactly the variance of the orthogonal projection of the centered energy onto the span of \(T\). Thus the observable in (4) captures a positive fraction of any energy variance above the explicit local error scale.

## Overlap in the actual slow sector

The same locality argument gives \(d_T=\mathcal D_\theta(T_\theta)\le CN^3\): a spin flip affects only a bounded number of the bounded terms in (4). No heat-bath spectral gap is assumed.

For \(s\ge0\), \(\lambda>0\), define the actual self-adjoint filter

\[
\mathsf A=P_s^\theta\mathbf1_{[0,\lambda)}(K_\theta),
\qquad P_s^\theta=e^{-sK_\theta},
\qquad h(s,\lambda)=1+s+\lambda^{-1}.
\]

The scalar spectral inequality

\[
0\le I-\mathsf A^2\le(2s+\lambda^{-1})K_\theta
\tag{18}
\]

follows below \(\lambda\) from \(1-e^{-2s x}\le2s x\), and above it from \(1\le x/\lambda\). The possible zero spectral component is retained. Consequently

\[
v_E-\|\mathsf A E\|_2^2\le CN^3(s+\lambda^{-1}),
\]

\[
|\langle T,E\rangle-\langle\mathsf A T,\mathsf A E\rangle|
\le(2s+\lambda^{-1})\sqrt{d_Td_E}
\le CN^3(s+\lambda^{-1}).
\tag{19}
\]

Equations (11), (16), and (19) prove

\[
\boxed{
\begin{aligned}
\langle\mathsf A T,\mathsf A E\rangle
&\ge c\|\mathsf A E\|_2^2-CN^3h(s,\lambda),\\
\|\mathsf A T\|_2^2
&\le C[\|\mathsf A E\|_2^2+N^3h(s,\lambda)],\\
\|\mathsf A E\|_2^2
&\le C[\|\mathsf A T\|_2^2+N^3h(s,\lambda)].
\end{aligned}}
\tag{20}
\]

The last line follows from the first by Cauchy–Schwarz and the same quadratic inequality. If the filtered energy variance exceeds a sufficiently large multiple of \(N^3h(s,\lambda)\), (20) gives a positive fraction of captured filtered variance, exactly as in (17).

At the true normalization, set \(\mathscr E=\theta_N^*\mathsf A E\), \(\mathscr T=\theta_N^*\mathsf A T\). The error in (20) becomes

\[
r_N=(\theta_N^*)^2N^3h(s,\lambda).
\tag{21}
\]

For the previously specified \(s_N=N^{1/12}\), \(\lambda_N=2(\log N)N^{-1/12}\), this is \(r_N\asymp(\theta_N^*)^2N^{37/12}\). The actual crossover estimates do not bound this quantity. The theorem therefore transfers any excess slow mass and its positive overlap, but does not claim a bounded or vanishing slow mass.

## Finite-flow control of the negative clock term

At a fixed actual \(Q_\theta\), take two independent replicas and write

\[
w_x=e^{-i\pi/4}(\sigma_x+i\tau_x)/\sqrt2=e^{i\varphi_x}\in\mathbb Z_4.
\]

Their exact clock interaction is \(2\sum_{e=uv}J_e\cos(\varphi_u-\varphi_v)\), with the same local native couplings as (3). Let \(\tau_0=\tanh((1-\theta_0)\beta_c)>0\).

For a single clock edge the discrete Fourier expansion is

\[
e^{2J\cos\phi}=\sum_{k\in\mathbb Z_4}a_k(J)e^{ik\phi},
\qquad
a_0=\cosh^2J,\quad a_1=a_3=\sinh J\cosh J,\quad a_2=\sinh^2J.
\tag{22}
\]

Every coefficient is positive, and

\[
\tau_0\le a_{k\pm1}(J)/a_k(J)\le\tau_0^{-1}
\tag{23}
\]

throughout the actual coupling range. Choose orientations of the finite native graph and let \(\mathscr Z(m)\) be its Fourier-flow partition sum with divergence \(m\in\mathbb Z_4^V\). Constants from the uniform spin sum cancel, giving the actual normalized character expectation

\[
G^{\rm clk}(m)=E^{\rm clk}e^{i\sum_xm_x\varphi_x}
=\mathscr Z(m)/\mathscr Z(0)\ge0.
\tag{24}
\]

Changing the sign of the divergence convention has no effect, since the edge weights and partition sums are invariant under simultaneous sign reversal.

Suppose a neutral local charge \(q\) is realized by a flow of \(\pm1\) on \(\ell\) distinct native edges. Adding or subtracting this fixed flow is a bijection between the configurations contributing to \(\mathscr Z(m)\) and \(\mathscr Z(m\pm q)\). Equation (23) therefore proves, for every source charge \(m\),

\[
\tau_0^\ell\mathscr Z(m)
\le\mathscr Z(m\pm q)\le\tau_0^{-\ell}\mathscr Z(m).
\tag{25}
\]

In particular \(G^{\rm clk}(q)\ge\tau_0^\ell\). This is a comparison of partition sums with their true common normalization. It permits repeated source labels and labels inside the local star.

For the original positive source define

\[
F_X=-\tfrac12\operatorname{Re}(X_\sigma+iX_\tau)^4
=2\sum_{x_1,\ldots,x_4}a_{x_1}\cdots a_{x_4}
\cos(\varphi_{x_1}+\cdots+\varphi_{x_4}).
\tag{26}
\]

Every coefficient in this character expansion is nonnegative, and its exact mean is \(E^{\rm clk}F_X=\Delta_\theta\). Multiplying a summand by \(2\cos(q\cdot\varphi)\), using the cosine product identity and (25), gives

\[
E^{\rm clk}[2\cos(q\cdot\varphi)F_X]
\le2\tau_0^{-\ell}\Delta_\theta.
\]

Subtract the product of means and use inherited finite-clock covariance positivity. The result is

\[
\boxed{0\le\operatorname{Cov}^{\rm clk}
(2\cos(q\cdot\varphi),F_X)
\le2(\tau_0^{-\ell}-\tau_0^\ell)\Delta_\theta.}
\tag{27}
\]

For a quartet \(C\) of neighbors of \(y\), route one unit from each of its four sites to \(y\). The central charge is \(-4=0\) in \(\mathbb Z_4\), so this realizes \(q_C=\sum_{x\in C}\mathbf1_x\) with \(\ell=4\). For a neighbor pair \(P=\{i,j\}\), its dipole charge is realized along \(i-y-j\), with \(\ell=2\). A native-edge dipole uses \(\ell=1\). Hence

\[
\boxed{
\begin{aligned}
\Lambda_C&=\operatorname{Cov}^{\rm clk}(2\cos(q_C\cdot\varphi),F_X)
\le2(\tau_0^{-4}-\tau_0^4)\Delta_\theta,\\
C_P&=\partial_{J_P}\Delta_\theta
=\operatorname{Cov}^{\rm clk}(2\cos(\varphi_i-\varphi_j),F_X)
\le2(\tau_0^{-2}-\tau_0^2)\Delta_\theta,\\
C_e&\le2(\tau_0^{-1}-\tau_0)\Delta_\theta
\quad(e\text{ native}).
\end{aligned}}
\tag{28}
\]

The derivative in the second line is the actual positive pair-coupling derivative, whether or not that pair was originally an edge. The clock action derivative is exactly twice its cosine. All formulas first hold in finite free volume, and then pass at fixed source and cooling parameter to the actual \(Q_\theta\).

## What the negative-term bound pays

In the unchanged exact decomposition from [crossover-energy-response.md, (T19)](crossover-energy-response.md#the-remaining-negative-clock-covariance), put

\[
\mathcal N_T(\theta)
=\sum_{\alpha,P}r_{\alpha,P}C_P
+2\sum_{\alpha,C}c_{\alpha,C}\Lambda_C\ge0.
\]

The coefficients have uniform upper bounds as well as their inherited signs: \(r_{\alpha,P}\le4\), \(0<c_{\alpha,C}\le1\), and there are \(O(N^3)\) local terms. Thus (28) proves

\[
\mathcal N_T(\theta)\le CN^3\Delta_\theta.
\tag{29}
\]

The already paid raw fourth-response bound gives the complementary estimate \(\mathcal N_T\le C C_T\). Explicitly, equation (T18) of the preceding note bounds the absolute raw response by \((204/d_*)C_T\). Also \(A_P\le2F_iF_j\le2b\le2\), so its local pair-product counting bounds the positive product term in (T19) by \((36/d_*)C_T\). The actual quadratic-response budget then proves

\[
\boxed{\int_0^{\theta_N^*}\mathcal N_T(\theta)\,d\theta
\le C\min\left\{1-b_*,\ N^3\int_0^{\theta_N^*}\Delta_\theta\,d\theta\right\}
\le C\min\{1,\ N^3\theta_N^*D_0\}.}
\tag{30}
\]

On \(A_c>0\), the other two terms in that exact decomposition have integrated absolute value \(O_\varepsilon(N^{-1}+D_0)\). Consequently the sufficient condition \(N^3\theta_N^*D_0\to0\) would make the entire integrated fourth-regression response vanish. This is a conditional consequence, not an established rate for the original model.

The native-edge case also gives a local multiplicative bound on the remaining raw defect:

\[
0\le-\Delta_\theta'
=\beta_c\sum_{e\in F_B}C_e
\le2\beta_c(\tau_0^{-1}-\tau_0)|F_B|\Delta_\theta,
\]

\[
\Delta_\theta\ge D_0
\exp\{-2\beta_c(\tau_0^{-1}-\tau_0)|F_B|\theta\}.
\tag{31}
\]

This retains the actual deficit and cooling clock. The extensive factor \(|F_B|\) prevents it from supplying a nonzero crossover-scale deficit floor.

## Scope

The new two-region comparison keeps the exact replica probability, both colour paths, both local completions, and the original exterior law. Its application to the particular \(T_\theta\) proves variance comparability and positive full-spin overlap above an explicit local error. The slow-sector comparison retains the same actual heat-bath operator and quantifies the additional filtering error. It does not identify \(T_\theta\) with \(E_B\), replace either one by a continuum Wick square, or transfer full-spin overlap automatically to a noisy posterior.

The new clock estimate uses finite \(\mathbb Z_4\) flow shifts and actual positive Fourier weights. It bounds the negative response by the raw original-source deficit but supplies no comparison from below with \(C_T\), and no domination by the much smaller integrated thermal deficit derivative. Those would require a further connected-response estimate; a bound on uncentered character partition sums does not pay the product-of-means subtraction in a lower covariance bound.

The new critical pointwise energy decay and the critical spectral clock \(\Psi\) are compatible with these results. The former transfers, through (9), to further local-even spatial statements; it does not by itself control the changing law at macroscopic separation through \(\theta_N^*\). The latter bounds the homogeneous thermal mass from above, while the missing crossover tightness estimate would need additional control of the actual energy variance or of the low heat-bath spectral mass. No such estimate is inferred here. The original full non-Gaussian conformal-limit target remains unresolved.
