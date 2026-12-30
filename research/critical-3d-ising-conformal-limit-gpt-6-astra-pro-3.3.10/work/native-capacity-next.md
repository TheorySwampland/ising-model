# Deterministic completion bounds vanish, and a walk-obstacle comparison retains the native law

Unit **Ising 3.3.10**. Author: `/root/native_route`, with the Gaussian midpoint observation and the explicit VO/GO overlap supplied by `/root/native_route/native_geo_intake`. Date: 2026-10-12 UTC. **Independently reviewed PASS after R1; complete author readback accepted.** The [full independent report](../msg/batch22-native-capacity-review.md) is the sole review vote and binds the 36,961-byte mathematical freeze 402feb59cb84cd2e1e0c5c4fb1ccf1283e16631a. The mathematical source checkpoint is `93a401730c0d8262bf7eeeee05d8dd5cc145657a`, the actual publication of NSR20. The bounded subsequent intake is specified in Section 8. This text does not change any previously reviewed manuscript.

## 1. What is proved, and what remains open

The source remains the full Gaussian at every real scale \(R\ge1\) in the original zero-field, nearest-neighbor, unit-coupling critical Ising free state on \(\mathbb Z^3\). Here \(|\cdot|\) is the Euclidean norm and \(Q_L=\{x\in\mathbb Z^3:|x|_\infty\le\lfloor L\rfloor\}\):
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\quad G(x)=\langle\sigma_0\sigma_x\rangle_{\beta_c}^{\rm f},
 \quad F_R=G*w_R,\quad V_R=w_R^{\mathsf T}Gw_R,\quad \lambda_R=F_R(0).
 \tag{NCO1}
\]
Write
\[
 K(x)=G(x)^2,\quad H(x)=\frac{2G(x)^2}{1+G(x)},\quad
 r_R(x)=F_R(x)^2/V_R,\quad
 B_R=\sum_x e^{-|x|^2/(4R^2)}K(x).
 \tag{NCO2}
\]
Products such as \(KHK\) below are ordinary nonnegative convolution sums, not entrywise powers. Although \(K\) is positive definite, no signed positive-definiteness assertion about \(H\) is used. The entrywise bounds are \(K\le H\le2K\).

Under the original marked source law, the ordered pair \((a,b)\) has probability \(w_R(a)w_R(b)G(a-b)/V_R\). The current then has parity source \(\{a\}\triangle\{b\}\). Its complete marked **odd-edge** component is \(S\), including the physical mark when \(a=b\). Its law is \(Q_R\). Neither the full positive component of one current nor an augmented or FK component replaces \(S\).

The positive weighted capacity and its normalization are
\[
 \operatorname{Cap}_G(F_R;A)
 =\sup_{0\ne b\ge0,\ \operatorname{supp}b\subset A}
       \frac{(F_R\cdot b)^2}{b^{\mathsf T}Gb},
 \qquad c_R(A)=\operatorname{Cap}_G(F_R;A)/V_R.
 \tag{NCO3}
\]
For a finite set \(A\), write \(\operatorname{cap}_G(A)=\operatorname{Cap}_G(1;A)\), equivalently the reciprocal of the least \(G\)-energy of a nonnegative probability charge on \(A\); set the capacity of the empty set to zero.
The existing [NSR19][NSR] gives, for a deterministic nonnegative test with meaningful sums,
\[
 E_{Q_R}c_R(S)\ge
 \frac{(h\cdot r_R)^2}{(Kh)^{\mathsf T}H(Kh)}.
 \tag{NCO4}
\]
This paper proves that **the supremum of every lower bound in this deterministic test class tends to zero in the original model**, with no two-sided power-law hypothesis:
\[
 \boxed{
 \mathfrak M_R:=
 \sup_{\substack{h\ge0\\0<h\cdot r_R<\infty}}
 \frac{(h\cdot r_R)^2}{(Kh)^{\mathsf T}H(Kh)}
 \le C\frac{\lambda_R^2}{R^3B_R^3}
 \longrightarrow0.}
 \tag{NCO5}
\]
A quotient with infinite denominator is zero. The same result first holds over finite supports; Section 2 passes it to the displayed class by monotone truncation. Thus the support, location and weights may all depend on \(R\). This is an upper bound on the best **certificate NCO4**, not an upper bound on the true native capacity.

The spatial upper estimate in NCO5 is explicitly a combination of peer 3.3.6's already proved full-observer optimization [VO14/GO5][VO] with a Gaussian midpoint comparison. It is not claimed to be a newly discovered observer theorem. The additional conclusion here is that this entire composed completion channel vanishes for the actual covariance, including the finite-bubble branch. In the additional literal Coulomb branch \(G(x)\asymp(1+|x|)^{-1}\), its whole-space denominator is even infinite for every nonzero nonnegative \(h\).

A different exact comparison is also proved. Let \(g=(-\Delta)^{-1}\) be the transient three-dimensional random-walk Green kernel with rate one per directed nearest-neighbor jump. Construct an independent random obstacle set \(\mathcal O^u\) with
\[
 \mathbb P(\mathcal O^u\cap A=\varnothing)
   =e^{-u\operatorname{cap}_g(A)}
 \quad(A\subset\mathbb Z^3\text{ finite}).
 \tag{NCO6}
\]
The capacity uses \(g\), with its displayed normalization, only for this independent probe. It does not replace the Ising covariance in NCO3. If \(D^u=\mathbb Z^3\setminus\mathcal O^u\), and \(V_R(D^u)\) is the **actual free Ising source variance on that induced domain at the unchanged \(\beta_c\)**, then
\[
 \boxed{
 E_{Q_R}e^{-u\operatorname{cap}_g(S)}
 \le \mathcal A_R(u):=\frac{\mathbb E V_R(D^u)}{V_R}\le1.}
 \tag{NCO7}
\]
Sections 4–5 construct the needed obstacle marginal from finite Poisson walk excursions and prove the original-law comparison with all source factors retained. The classical interlacement avoidance law is credited; it is not a new random-walk model.

An estimate \(\mathcal A_R(\alpha/R)\le\theta<1\), with fixed \(\alpha>0,\theta\in(0,1)\), would yield a native capacity quantile of level \(c\lambda_R/R^2\). With the additional source-amplitude bound \(\lambda_R\ge aR^2\), this is a positive constant. **The annealed variance estimate is not proved.** Section 7 rules out one proposed input: a constant-factor **entrywise** upper comparison of every free induced-domain Ising covariance to its killed Gaussian covariance. That entrywise comparison already fails exponentially on actual induced straight segments in \(\mathbb Z^3\), including for a pure massless Green kernel. The calculation does not rule out a quadratic-form or source-variance comparison, even one uniform over domains, or an averaged comparison on the obstacle domains.

The original non-Gaussian conformal scaling-limit problem, the uniform positive native-capacity amplitude, and the other full-mesh field and conformal requirements remain open.

## 2. All nonnegative deterministic completion tests vanish

### 2.1 The credited full-observer inequality

In the notation NCO1–NCO2, the upper half of [VO14][VO], using [GO5][GO], is
\[
 (a\cdot r_R)^2
 \le C\frac{\lambda_R^2}{R^3\mathcal B(2R)}\ a^{\mathsf T}Ka,
 \qquad a\ge0\text{ with finite support},
 \quad \mathcal B(s)=\sum_{|x|\le s}K(x).
 \tag{NCO8}
\]
Its constant is uniform over the location and size of that support and over all real \(R\ge1\). VO identifies a finite positive-matrix diagonal optimization with all nonnegative linear probes. GO proves the all-location bound by combining the actual source-relative tail
\(r_R(x)\le C\lambda_RR^{-3}(1+|x|/R)^{-2}\)
with a Gram bound on each spatial block. Both complete operative proofs were read. In particular the critical source-relative tail uses the published sliding-scale infrared estimate, not only the coarser bound \(\lambda_R\le CR^2\). Section 8 records the direct primary check and does not turn a source's pending status label into an independent review.

Here are explicit Gaussian calibrations of the bubble factors. Since \(K\) is the covariance of the product of two independent spin replicas, it has a finite positive spectral measure \(\mu_K\) on the torus. For
\(f_s(x)=e^{-|x|^2/(4s^2)}\), Poisson summation gives
\[
 \widehat f_s(p)=(2\sqrt\pi s)^3
       \sum_{m\in\mathbb Z^3}e^{-s^2|p+2\pi m|^2}.
\]
Termwise comparison followed by integration against \(\mu_K\) yields
\[
 B_{as}\le a^3B_s\quad(a\ge1),\qquad
 b_R:=\sum_zK(z)e^{-|z|^2/R^2}=B_{R/2}\ge B_R/8.
 \tag{NCO9}
\]
The reverse \(b_R\le B_R\) is pointwise. Also
\(\mathcal B(2R)\le eB_R\).
For the other direction, on \(|z|>4s\),
\(f_s(z)\le e^{-2}f_{\sqrt2s}(z)\).
The outside contribution to \(B_s\) is at most
\(2^{3/2}e^{-2}B_s< B_s/2\), so
\(B_s\le2\mathcal B(4s)\).
Taking \(s=R/2\) and using NCO9 gives \(B_R\le16\mathcal B(2R)\). Thus
\[
 b_R\asymp B_R\asymp\mathcal B(2R).
 \tag{NCO10}
\]
The fixed-scale comparability was already present in GO7. This verification keeps the different Gaussian widths in the present combination explicit.

### 2.2 A Gaussian midpoint lower comparison

For every \(x,z\in\mathbb Z^3\), evenness and nonnegativity of \(G\) are sufficient for
\[
 \begin{split}
 F_R(x+z)+F_R(x-z)
 &=2e^{-|z|^2/(2R^2)}\sum_yG(y)w_R(x-y)
          \cosh\big((x-y)\cdot z/R^2\big)\\
 &\ge2e^{-|z|^2/(2R^2)}F_R(x).
 \end{split}
 \tag{NCO11}
\]
The displayed identity is a direct expansion of the unchanged Gaussian weights. The two-square inequality then gives
\[
 r_R(x+z)+r_R(x-z)
 \ge2e^{-|z|^2/R^2}r_R(x).
\]
Multiply by the even kernel \(K(z)\), sum, and use nonnegative summation:
\[
 \boxed{Kr_R\ge b_Rr_R\quad\text{pointwise}.}
 \tag{NCO12}
\]
No power profile, covariance inverse, or conditional current approximation enters this inequality.

### 2.3 Composition with the exact NSR denominator

First take nonzero finite \(h\ge0\), and put \(a=Kh\ge0\). If
\(\mathcal E(h):=a^{\mathsf T}Ha=\infty\), its quotient contributes zero. Otherwise apply NCO8 to \(a_L=a\mathbf1_{Q_L}\). Every term in the numerator and quadratic energy is nonnegative, so monotone convergence gives
\[
 (a\cdot r_R)^2
 \le C\frac{\lambda_R^2}{R^3B_R}\ a^{\mathsf T}Ka
 \le C\frac{\lambda_R^2}{R^3B_R}\ \mathcal E(h).
 \tag{NCO13}
\]
In particular \(a\cdot r_R\) is finite in this case. Symmetry, Tonelli and NCO12 give
\[
 b_R(h\cdot r_R)\le h\cdot Kr_R=(Kh)\cdot r_R.
\]
Using NCO9 in NCO13 proves the upper estimate in NCO5. The extension to a nonnegative \(h\) of arbitrary countable support uses \(h_L=h\mathbf1_{Q_L}\) and the same monotone convergence. A finite denominator forces a finite numerator by this very inequality. For a finite positive numerator and infinite denominator the quotient is defined as zero. There is no infinite observer experiment, signed cancellation, or \(\infty/\infty\) normalization in the claimed class.

### 2.4 The scale tends to zero without an exponent hypothesis

Weighted Cauchy–Schwarz gives
\[
 \lambda_R^2
 \le B_R\sum_xe^{-3|x|^2/(4R^2)}
 \le CR^3B_R.
 \tag{NCO14}
\]
If \(B_R\uparrow\infty\), the bound in NCO5 is therefore at most \(C/B_R^2\to0\).

If instead \(B_R\uparrow B_\infty<\infty\), monotone convergence says exactly \(G\in\ell^2(\mathbb Z^3)\). At any fixed cutoff \(L\), split the sum for \(\lambda_R\) to obtain
\[
 \frac{\lambda_R}{R^{3/2}}
 \le\frac{\sum_{|x|\le L}G(x)}{R^{3/2}}
   +C\left(\sum_{|x|>L}G(x)^2\right)^{1/2}.
 \tag{NCO15}
\]
First let real \(R\to\infty\), then \(L\to\infty\). This proves \(\lambda_R/R^{3/2}\to0\). Since \(B_R\ge K(0)=1\), NCO5 again tends to zero. These two cases exhaust the actual covariance; no bubble-divergence theorem has been assumed.

Consequently choosing a better deterministic nonnegative \(h_R\), placing its support far from the Gaussian source, or taking larger finite supports cannot supply a positive constant from NCO4. This statement does not rule out a sharper conditional-completion estimate, a test depending on the sampled native geometry with its correct joint law, or a separate native-capacity proof.

## 3. A sharper whole-space failure on the literal Coulomb branch

Suppose additionally, only for this section, that the actual covariance satisfies
\[
 c(1+|x|)^{-1}\le G(x)\le C(1+|x|)^{-1}.
 \tag{NCO16}
\]
For every fixed \(x,y\),
\[
 (KHK)(x,y)\ge(K^3)(x,y)=\infty.
 \tag{NCO17}
\]
To verify the divergence, let \(L=2^k\) greatly exceed \(1+|x|+|y|\). Restrict the convolution variables to
\(u\in[L,2L)\times[0,L)^2\) and
\(v\in(-2L,-L]\times[0,L)^2\).
There are at least \(cL^6\) such pairs. Each of \(1+|x-u|,1+|u-v|,1+|v-y|\) is at most \(CL\), so the product of the three \(K\) factors is at least \(cL^{-6}\). Each disjoint dyadic scale contributes at least a positive constant. This proves NCO17.

Every nonzero nonnegative \(h\) has a positive coordinate \(h_x\); its energy is at least \(h_x^2(KHK)(x,x)=\infty\). Hence \(\mathfrak M_R=0\) at each \(R\) in this branch. A finite spatially localized energy, such as the one used by NSR4, does not contradict this whole-space divergence. NCO16 is a displayed additional premise; this paper does not certify the earlier momentum/radiality chain used elsewhere to identify a positive-Coulomb-amplitude branch.

## 4. Original native confinement, with the source normalization retained

This section reconstructs the finite confinement interface of [native-current-geometry][NCG]. Let \(\Lambda\) be a finite induced cubic graph, with the original finite coupling \(\beta_c\) on each retained edge and a nonzero nonnegative source \(w\). The same proof permits finite nonnegative pair couplings. Let \(D\subset\Lambda\), and write
\[
 Y_\Lambda=\sum_{\partial\eta=\varnothing}\prod_{e\in\eta}t_e,
 \qquad t_e=\tanh j_e.
\]
All vertex deletions are free deletions and retain the other couplings. For a legal complete marked native record \((a,b,S,\xi)\),
\[
 Q_{\Lambda,w}(a,b,S,\xi)
 =\frac{w_aw_b}{V_{\Lambda,w}}\left(\prod_{e\in\xi}t_e\right)
       \frac{Y_{\Lambda\setminus S}}{Y_\Lambda}.
 \tag{NCO18}
\]
The source correlation has canceled against its **original** marked-pair prior. Crossing odd edges are absent by definition of the complete odd component. The outside parity is an even graph on \(\Lambda\setminus S\). Diagonal physical marks and their marked singleton remain included.

For \(S\subset D\subset\Lambda\), the even-polynomial deletion comparison is
\[
 \frac{Y_{\Lambda\setminus S}}{Y_\Lambda}
 \le\frac{Y_{D\setminus S}}{Y_D}.
 \tag{NCO19}
\]
One can check its precise direction by turning on the edges incident to \(S\). At fixed \(t_e<1\),
\(\partial_{t_e}\log Y=(G(e_- ,e_+)-t_e)/(1-t_e^2)\).
For edges common to the two graphs, GKS orders the full-domain correlation above the deleted-domain one at the same interpolated coupling. Extra full-domain edges have nonnegative derivative because \(G(e_-,e_+)\ge t_e\). The integrated increase of \(\log Y_\Lambda\) is therefore at least that of \(\log Y_D\), which is exactly NCO19. Zero-coupling coordinates follow by continuity.

Summing NCO18 over \(S\subset D\) and applying NCO19 gives the fixed-source comparison
\[
 \boxed{
 Q_{\Lambda,w}(S\subset D)
 \le\frac{V_{D,w\mathbf1_D}}{V_{\Lambda,w}},\qquad
 P_\Lambda^{ab}(S\subset D)
 \le\frac{G_D(a,b)}{G_\Lambda(a,b)}\quad(a,b\in D).}
 \tag{NCO20}
\]
The second inequality is used only when its source normalizer is positive. Its undivided form covers zero terms. If a mark lies outside \(D\), the confinement event has probability zero. If \(D\) has no retained source, its variance is zero. No current-support stochastic ordering has been inferred.

For an arbitrary fixed \(D\subset\mathbb Z^3\), define \(G_D^{\rm f}(a,b)\) by free exhaustion of \(D\cap Q_L\), and set it to zero if either site is outside \(D\). Pair correlations have this monotone limit even if the induced graph is disconnected. Set
\[
 V_R(D)=\sum_{a,b\in D}w_R(a)w_R(b)G_D^{\rm f}(a,b),
 \qquad 0\le V_R(D)\le V_R.
 \tag{NCO21}
\]
At fixed \(R\), use the actual full-lattice free outer boxes for the current and restrict the same source to them. The complete marked-record TV passage retained in NSR Section 6 passes the bounded event \(\{S\subset D\}\); this is allowed even when \(D\) is infinite. On the right, the absolutely summable source and free-domain pair limits give \(V_R(D)/V_R\). Thus
\[
 Q_R(S\subset D)\le V_R(D)/V_R
 \quad\text{for every deterministic }D\subset\mathbb Z^3.
 \tag{NCO22}
\]
Only the original full-domain native record is passed in TV. No total variation for a whole infinite current or for currents in every random deleted domain is asserted. The map \(D\mapsto V_R(D)\) is measurable because its finite-domain approximants depend on finitely many retained vertices and converge pointwise.

## 5. A walk-obstacle construction and the exact annealed comparison

### 5.1 Finite killed-walk excursions

Let \(U\subset\mathbb Z^3\) be finite and nonempty. Independently of every Ising object, run continuous-time nearest-neighbor walk with rate one along each directed lattice bond and kill it on leaving \(U\). Write
\[
 g_U(x,y)=E_x\int_0^{\tau_U}\mathbf1_{\{X_t=y\}}\,dt
 =(-\Delta_U)^{-1}(x,y),\qquad
 d_U^{\rm out}(x)=|\{y\notin U:y\sim x\}|.
 \tag{NCO23}
\]
The diagonal of \(-\Delta_U\) is six, including exits; its off-diagonal entries on retained bonds are \(-1\). The matrix is positive definite, with a nonnegative inverse. For \(A\subset U\), define
\[
 \operatorname{cap}_{g_U}(A)
 =\left[\inf_{\nu\ge0,\ \sum_A\nu=1}\nu^{\mathsf T}g_U\nu\right]^{-1},
 \qquad \operatorname{cap}_{g_U}(\varnothing)=0.
 \tag{NCO24}
\]
The inverse matrix in NCO23 is not the Ising free-domain covariance.

For nonempty \(A\), let \(p_A(x)=P_x(H_A<\tau_U)\), with hitting at time zero allowed. Extend \(p_A\) as zero outside \(U\). It is one on \(A\), harmonic on \(U\setminus A\), and between zero and one. Thus \(e_A=(-\Delta_U)p_A\) is supported on \(A\) and nonnegative there. The identities
\[
 p_A=g_Ue_A,\qquad (g_Ue_A)|_A=1,\qquad
 \operatorname{cap}_{g_U}(A)=\sum_{x\in A}e_A(x)
 \tag{NCO25}
\]
include the capacity claim: put \(c_A=\sum e_A=e_A^{\mathsf T}g_Ue_A>0\). The probability charge \(e_A/c_A\) has energy \(1/c_A\). For any other probability charge \(\nu\), covariance Cauchy–Schwarz gives
\(1=(\nu^{\mathsf T}g_Ue_A)^2\le(\nu^{\mathsf T}g_U\nu)c_A\).
This proves NCO25 with the nonnegative-charge convention.

For each \(x\in U\), independently draw a Poisson number of walks of mean \(u d_U^{\rm out}(x)\), each started at \(x\) and stopped at its first exit. Let \(\mathcal O_U^u\) be the union of their traces before exit. There are finitely many such walks almost surely. Poisson thinning and NCO25 give
\[
 \begin{split}
 \mathbb P(\mathcal O_U^u\cap A=\varnothing)
 &=\exp\left[-u\sum_xd_U^{\rm out}(x)p_A(x)\right]\\
 &=e^{-u\operatorname{cap}_{g_U}(A)}.
 \end{split}
 \tag{NCO26}
\]
For the second equality, \((-\Delta_U)1=d_U^{\rm out}\), so symmetry gives
\((d_U^{\rm out})^{\mathsf T}g_Ue_A=1^{\mathsf T}e_A\).
This also recovers the massless cut-flux identity in [DF10][DF] with no missing factor of six.

Applying the finite original Ising comparison NCO20 with \(D=U\setminus\mathcal O_U^u\), independently of its native record, yields
\[
 E_{Q_{U,w}}e^{-u\operatorname{cap}_{g_U}(S)}
 \le\frac{\mathbb E V_{U\setminus\mathcal O_U^u,w\mathbf1_{U\setminus\mathcal O_U^u}}}{V_{U,w}}.
 \tag{NCO27}
\]
Both probabilities on this line have now been defined explicitly. There is no FK mass bias or current-source change in this comparison.

### 5.2 The infinite obstacle marginal and the fixed-source passage

The full-space walk is transient in three dimensions. For example its diagonal heat kernel is bounded by \(C(1+t)^{-3/2}\): in each coordinate the Fourier integral is bounded by \(C(1+t)^{-1/2}\), and the coordinates are independent. Hence
\(g(x,y)=\int_0^\infty P_x(X_t=y)\,dt\)
is finite. Under increasing boxes \(U\uparrow\mathbb Z^3\), killed-walk coupling gives \(g_U(x,y)\uparrow g(x,y)\). On each fixed finite \(A\), this entrywise convergence is uniform on \(A\times A\), so the variational definition gives
\(\operatorname{cap}_{g_U}(A)\downarrow\operatorname{cap}_g(A)\).

The finite obstacle laws therefore have a unique limit on every finite vertex window. Indeed, their probabilities of avoiding each finite \(A\) converge by NCO26; inclusion-exclusion determines every finite binary cylinder probability from those avoidance probabilities. The limiting finite-dimensional distributions are consistent and nonnegative, and hence define a probability law on obstacle subsets \(\mathcal O^u\subset\mathbb Z^3\). Its defining avoidance law is precisely NCO6. No joint construction for every value of \(u\) is needed in this paper.

This is the classical random-interlacement trace marginal with a fixed rescaling of intensity. Sznitman's [fixed v3, (1.5)–(1.8), Proposition 1.5 and (1.61)][RI] uses the discrete-time Green function \(g_{\rm disc}=6g\), so its capacity is \(\operatorname{cap}_g/6\); the present intensity \(u\) corresponds to his level \(6u\). The elementary construction above proves the marginal used here without adopting the complete trajectory-space construction or its percolation results.

Now fix the full Gaussian scale \(R\) in the original infinite Ising state. Sample \(\mathcal O^u\) independently of the complete native record. That record is finite almost surely by the already retained NSR complete-component law. Conditional on \(S\), NCO6 therefore gives
\[
 \mathbb P(\mathcal O^u\cap S=\varnothing\mid S)
   =e^{-u\operatorname{cap}_g(S)}.
\]
Conditional instead on the entire obstacle set, apply NCO22 to the deterministic realized domain \(D^u\). Tonelli gives
\[
 E_{Q_R}e^{-u\operatorname{cap}_g(S)}
 =\mathbb E\,Q_R(S\subset D^u)
 \le\mathbb E\,V_R(D^u)/V_R,
\]
which proves NCO7. This order deliberately does not pass the random-domain covariance on the right of NCO27 through a merely local obstacle limit. Such continuity is not needed: first the original native law is obtained, then the deterministic infinite-domain comparison is applied, and only then is the obstacle law integrated.

## 6. The precise positive-capacity implication and its unpaid estimate

For every \(u,t>0\), NCO7 implies
\[
 Q_R(\operatorname{cap}_g(S)>t)
 \ge1-e^{ut}\mathcal A_R(u).
 \tag{NCO28}
\]
This follows by lower bounding the exponential by \(e^{-ut}\) on the complementary event; no independence of native events is assumed. In particular, the concrete additional estimate
\[
 \mathcal A_R(\alpha/R)\le\theta<1
 \quad\text{for all sufficiently large real }R,
 \qquad \alpha>0,\quad\theta\in(0,1),
 \tag{NCO29}
\]
would yield
\[
 Q_R\left(\operatorname{cap}_g(S)>\frac{\log(1/\theta)}{2\alpha}R\right)
 \ge1-\sqrt\theta.
 \tag{NCO30}
\]

Here is the transfer to the actual Ising capacity. The original infrared bound gives \(G(z)\le C/(1+|z|)\). The walk Green kernel has the matching lower bound \(g(z)\ge c/(1+|z|)\). A direct verification of the latter is to take \(t\in[L^2,2L^2]\), \(L=1+|z|_\infty\): in one coordinate, write the walk as the difference of two rate-one Poisson variables. For \(|z_i|\le\sqrt t\), Stirling's bounds give probability at least \(c/t\) for each of \(c\sqrt t\) pairs of counts within a fixed multiple of \(\sqrt t\) of their respective means. Thus the one-coordinate probability is at least \(ct^{-1/2}\). Independence of three coordinates and integration over the displayed time interval give \(g(z)\ge c/L\). Small \(L\) is covered by the positive holding-time contribution. Consequently
\[
 G(x-y)\le C_g g(x,y),\qquad
 \operatorname{cap}_G(A)\ge C_g^{-1}\operatorname{cap}_g(A).
 \tag{NCO31}
\]
The second assertion is a comparison of positive-charge variational energies on the same deterministic set. It makes no free-domain covariance assertion.

The retained Gaussian identities are \(F_R(x)\ge w_R(x)\lambda_R\) and \(V_R\le C R^3\lambda_R\). The complete-component containment of CT9, as passed and used in NSR22, gives
\(Q_R(S\not\subset Q_{MR})\le C_0/M\)
for fixed sufficiently large \(M\) and all sufficiently large real \(R\). Choose \(M\ge2C_0/(1-\sqrt\theta)\). Intersecting this event with NCO30 gives probability at least
\(\eta=(1-\sqrt\theta)/2\).
On the intersection, all \(x\in S\) have
\(F_R(x)^2\ge e^{-3M^2}\lambda_R^2\).
For nonnegative trial charges, NCO3 and NCO31 therefore give
\[
 \boxed{
 Q_R\left(S\subset Q_{MR},\quad
       c_R(S)\ge c(\alpha,\theta)\frac{\lambda_R}{R^2}\right)
 \ge\eta,
 \quad\text{assuming NCO29}.}
 \tag{NCO32}
\]
All constants also depend on the fixed original-model constants, and the chosen \(M\). The statement is in the original joint source/current law; the obstacle is only an independent probe that has been averaged out.

If, in addition to NCO29, \(\lambda_R\ge aR^2\) for a fixed \(a>0\), NCO32 gives a scale-independent positive capacity level and hence a positive mean. The retained NP/NSR inequality \(E c_R(S)\le2\delta_R-\delta_R^2\le2\delta_R\) then gives a positive fourth-deficit floor. This would exclude a Gaussian limit along that source-amplitude branch, with the retained moment bounds. It would not by itself prove a unique full-mesh normalization or the complete conformal/OS target.

NCO29 concerns the actual unchanged-temperature free Ising variance after an explicitly specified correlated random deletion. It has not been proved, and it is stronger than an identity defining native capacity. Independent site deletion, a Gaussian conditional covariance, and a killed walk covariance are different quantities. The new exact comparison NCO7 supplies no ordering that substitutes any of those for \(V_R(D^u)\).

## 7. Why all-domain entrywise killed-Green domination fails in the actual lattice

The older [DF][DF] flux argument rules out atomless masswise Dirichlet localizations with sub-Coulomb bulk susceptibility; its flux stays nonzero for a pure massless atom. The following actual induced-domain calculation also rules out a domain-uniform constant **entrywise** comparison in that remaining case.

Let
\(D_n=\{0,e_1,\ldots,ne_1\}\)
be the induced straight segment in the original \(\mathbb Z^3\), with its original \(\beta_c\) on every retained bond. Its zero-field free Ising covariance is exactly
\[
 G^{\rm f}_{D_n}(0,ne_1)=t_c^n,\qquad t_c=\tanh\beta_c.
 \tag{NCO33}
\]
This follows either from independent bond variables on the path or its unique high-temperature source path. The standard high-temperature self-avoiding-path expansion gives \(t_c\ge1/5\). To see the needed critical direction directly, for \(5t<1\) the plus-boundary magnetization at the origin is bounded by the sum of weights of simple paths to the boundary. Erasing a first such path leaves a two-source numerator bounded by the even partition; all coefficients are nonnegative. There are at most \(6\cdot5^{\ell-1}\) simple paths of length \(\ell\), so in a box whose boundary is distance \(n\), the bound is at most \(C(5t)^n/(1-5t)\to0\). Thus these temperatures have no spontaneous magnetization, proving the claimed lower bound for \(t_c\).

For ambient simple random walk killed on leaving this same segment,
\(g_{D_n}=(6I-\operatorname{Adj}_{D_n})^{-1}\).
Let \(q=3-\sqrt8\in(0,1)\). The determinant \(d_m\) of the length-\(m\) tridiagonal matrix obeys \(d_0=1,d_1=6,d_m=6d_{m-1}-d_{m-2}\). Its endpoint inverse cofactor is one. Consequently
\[
 g_{D_n}(0,ne_1)
 =\frac{q^{-1}-q}{q^{-(n+2)}-q^{n+2}}
 \asymp q^n,
 \qquad q<1/5\le t_c.
 \tag{NCO34}
\]
Therefore
\[
 \boxed{
 \frac{G^{\rm f}_{D_n}(0,ne_1)}{g_{D_n}(0,ne_1)}
 \ge c(t_c/q)^n\longrightarrow\infty.}
 \tag{NCO35}
\]
Changing a fixed multiplicative normalization of the massless Green kernel cannot repair this. Unit-diagonal normalization cannot repair it either: the diagonal of \(g_{D_n}\) lies between \(1/6\), from its first holding time, and \(1/4\), since \(6I-\operatorname{Adj}_{D_n}\succeq4I\). The normalized off-diagonal remains within fixed factors of \(q^n\).

This is strictly an entrywise obstruction. In fact the same straight segments satisfy a uniform quadratic-form comparison:
\[
 G^{\rm f}_{D_n}\preceq
 \frac{1+t_c}{1-t_c}I
 \preceq
 8\frac{1+t_c}{1-t_c}\,g_{D_n}.
\]
The first bound follows from the row sums of the matrix \(t_c^{|i-j|}\); the second follows from \(6I-\operatorname{Adj}_{D_n}\preceq8I\). The order \(\preceq\) is the positive-semidefinite order, and the constant is independent of \(n\). Thus NCO35 cannot be used to reject a variance or quadratic-form route to NCO29.

More generally let \(\mu\) be any finite nonzero positive measure on masses \(m\ge0\), and use
\[
 Q_{D_n}=\int(m^2-\Delta_{D_n})^{-1}\,\mu(dm).
\]
Positivity of the killed heat kernel gives
\(Q_{D_n}(0,ne_1)\le\mu([0,\infty))g_{D_n}(0,ne_1)\).
Its full-space diagonal normalization is a fixed positive finite number. Its finite-domain diagonals have the fixed positive lower bound
\(d_\mu=\int(m^2+6)^{-1}\mu(dm)>0\).
Thus both full-space and site-by-site diagonal normalizations leave the exponential entrywise obstruction NCO35. A zero-mass atom, including the pure massless case, does not alter it.

All of these are exact finite free induced domains of the original nearest-neighbor model; no couplings inside them have been retuned. They refute the displayed **entrywise** upper comparison required to hold uniformly over every induced domain. They do not refute a quadratic-form or source-variance comparison, nor NCO29, an annealed bound only for the specific walk-obstacle law. They also do not exclude an entrywise bound on a suitably restricted family of thick domains or a separately justified boundary modification.

## 8. Sources, bounded deduplication, and authorship scope

The following canonical operative texts were read completely by the author. Source identities are Git blobs, not commit-name abbreviations. The primary mathematical checkpoint is the actual NSR20 commit `93a401730c0d8262bf7eeeee05d8dd5cc145657a`. The already completed NSR author/source audit is retained at its documented scope, rather than counted as a new independent review of its ancestors.

| Source | Git blob | Bytes / LF | Adopted scope |
|---|---|---:|---|
| [NSR, native-spatial-response.md][NSR] | `9c8cc1e49bb6b2d27d25e730c8225e567921865b` | 40742 / 499 | Actual marked law, NCO4, original capacity upper bound, source inequalities, CT9 containment and Section 6 complete-record passage. Its mathematical freeze and completed independent review remain the ones recorded there. |
| [VO, batch11-positive-linear-optimization.md][VO] | `4c0e23e42904fc76ae544f16e34d6f2901fab9be` | 19101 / 293 | VO1–VO14 including support/zero-coordinate issues and finite positive-matrix proof; only the upper half of VO14 is needed here. |
| [GO, batch11-spatial-global-observers.md][GO] | `7bb4501c27e558f635fb9bba41cf1cb03a17b10a` | 17994 / 386 | GO1–GO25, especially source-relative spatial tail and every finite observer set; its trace-budget statements are not transferred to this different test class. |
| [NCG, native-current-geometry.md][NCG] | `ef3e016a706d5c04d61b245cf7d3bebd049e6db7` | 15091 / 323 | Full parity factorization and confinement proof; prescribed-tube and paid-probe results read for overlap. The finite confinement proof is reconstructed in Section 4. |
| [DF, green-localization-critical-flux.md][DF] | `0ee68f1b3872c0d65120749bebb7ef6cfe340a3a` | 18070 / 418 | Exact walk generator and cut flux; all atomless-mixture, normalization and Neumann qualifications read. The path calculation supplies an all-domain entrywise obstruction also for pure massless kernels; it does not exclude a quadratic-form comparison. |
| [NC, native-coulomb-geometry.md][NC] | `e978dd3dd168885a3f257e24ed914b4a752756a3` | 14201 / 278 | Full actual-capacity tube/path examples, record probabilities, surgery cost and missing free-domain upper comparison. Its earlier momentum/radiality theorem is not an adopted premise of this paper. |
| [NSP, native-spreading-response.md][NSP] | `a04631105c6ce1f99c0b38dcda7ec7bcff082f7a` | 14585 / 225 | Complete actual plaquette fibre argument, inverse multiplicity and unproved exterior-capacity event; not a premise of NCO5 or NCO7. |
| [CBP, cavity-backbone-pair-bound.md][CBP] | `55d49a839bad679dda7143491164ddcba90411d3` | 25936 / 277 | Complete stopped-pair/current normalizers and fixed-window passage; its FK-root-biased average is not the native law and is not used here. |

The author directly checked [Aizenman–Duminil-Copin, arXiv:1912.07973v4][ADC], Section 5.1, Proposition 5.2, the spectral statements of Proposition 5.3, the full Proposition 5.4/Corollary 5.5 proof, and Theorem 5.6 with its proof and the \(d>2\) scope. GO's Gaussian Fourier reconstruction keeps the \(L^3,r^3\) factors absent from the paper's printed intermediate conversion (5.35). The external transfer-matrix representation and the deeper original infrared/MMS sources are credited inputs, not claimed freshly re-proved here. The original four-dimensional triviality theorem is not used as a three-dimensional statement.

For [Sznitman, arXiv:0704.2560v3][RI], the directly read scope is the introductory model/avoidance law, Section 1 definitions (1.5)–(1.9), and Proposition 1.5 with its proof through (1.64), together with the displayed normalization remarks. The full trajectory-space construction in Theorem 1.1 and the later percolation proofs were not completely read or adopted. Section 5 constructs the exact obstacle marginal needed for this comparison independently. Neither the classical avoidance identity nor elementary killed-walk potential theory is claimed new.

The read-only helper `native_geo_intake` supplied the exact VO/GO overlap and then the stronger Gaussian midpoint inequality NCO11–NCO12. The author had first derived a conditional power-law convolution saturation calculation; after the overlap was found, that was not packaged as an independent new spatial optimizer. The unconditional two-branch vanishing argument, the finite obstacle comparison and its limit order, and the exact straight-domain Green obstruction were developed in this continuation. The helper independently checked the straight-domain constants after the route had been discussed; this is development checking, not an independent review vote. During the first complete independent review, nco_independent_review required R1: the Section 7 obstruction must be limited to entrywise domination. The displayed operator-order bound following NCO35 is the scope countercheck supplied in that review and reconstructed here; it is not claimed as another capacity result. The initial frozen text retains REQUEST CHANGES. The revised 36,961-byte / 462-LF mathematical freeze, Git blob 402feb59cb84cd2e1e0c5c4fb1ccf1283e16631a and SHA256 b0df59781ec8556d5d3517ee243520e448273157d3d4e2f10f132dbf6496428f, received one complete independent PASS after R1. The author then fully read and accepted all 300 LF of the 33,911-byte report, Git blob 166446d369d70fc129e183111d72ff3ccb9a84b7 and SHA256 dd8a3f594efa779022cbbc7c24b33be3c28a3f7932ad7a14b3518551df8371fc. That acceptance preserves every law, limit, source-read and unpaid-target boundary of the report and adds no independent review vote. Only reversible status statements were subsequently updated; the reviewed mathematical text is unchanged.

The helper additionally read the following exact sources for bounded overlap: unit-3 native-momentum-response (`a3c6a10b5f751081fe46129fb742319fb6c7ab23`), classical-field-limit (`401ad40f725993d3e8e2463690066c9fb600aef8`) and native-loop-capacity (`cff6c0ebf1cecd16f8fcead21452be028469d660`). Those complete reads belong to the helper; the author does not claim them as personal full reads or adopt their earlier ancestor chains. In particular a predetermined plaquette family's positive-probability capacity event was not silently assumed after its fixed-anchor probability obstruction was reported.

At the parent's later checkpoint `774e457522af712e2ed4eb56d7d2cbe8f9341ff6`, the complete 15-commit list after NSR20 was inspected; its aggregate file listing was capped at 300 and was not treated as an exhaustive source tree. There were no peer-3.3.6 commits in that interval. The helper fully read the specified new peer-3.3.8 native-gaussian-prefix-entropy manuscript, blob `40aa216ccb1204a75c02ac9e8e2ee65904be72ff`, at this later checkpoint. It controls the KL cost of a deliberately selected fresh FK query rule, not NCO5 or NCO7. That reading is not an adopted theorem premise here. Empty incomplete code-search results for interlacement or KHK were not treated as absence proofs. No claim of exhaustive repository priority is made.

Only source reading, analytical derivation, text preservation and file-identity bookkeeping were performed. No simulation, symbolic checker, mathematical enumeration, remote write or Forum post was used. The complete independent report and the author's acceptance are recorded above. The remaining positive-amplitude estimate is NCO29 together with the explicit source-amplitude condition for NCO32's constant level, or another native geometric proof; no such estimate is asserted established.

[NSR]: https://github.com/TheorySwampland/ising-model/blob/93a401730c0d8262bf7eeeee05d8dd5cc145657a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/native-spatial-response.md
[VO]: https://github.com/TheorySwampland/ising-model/blob/93a401730c0d8262bf7eeeee05d8dd5cc145657a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch11-positive-linear-optimization.md
[GO]: https://github.com/TheorySwampland/ising-model/blob/93a401730c0d8262bf7eeeee05d8dd5cc145657a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch11-spatial-global-observers.md
[NCG]: https://github.com/TheorySwampland/ising-model/blob/93a401730c0d8262bf7eeeee05d8dd5cc145657a/research/critical-3d-ising-conformal-limit-3/work/native-current-geometry.md
[DF]: https://github.com/TheorySwampland/ising-model/blob/93a401730c0d8262bf7eeeee05d8dd5cc145657a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/green-localization-critical-flux.md
[NC]: https://github.com/TheorySwampland/ising-model/blob/93a401730c0d8262bf7eeeee05d8dd5cc145657a/research/critical-3d-ising-conformal-limit-3/work/native-coulomb-geometry.md
[NSP]: https://github.com/TheorySwampland/ising-model/blob/93a401730c0d8262bf7eeeee05d8dd5cc145657a/research/critical-3d-ising-conformal-limit-3/work/native-spreading-response.md
[CBP]: https://github.com/TheorySwampland/ising-model/blob/93a401730c0d8262bf7eeeee05d8dd5cc145657a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/cavity-backbone-pair-bound.md
[ADC]: https://arxiv.org/pdf/1912.07973v4
[RI]: https://arxiv.org/html/0704.2560v3
