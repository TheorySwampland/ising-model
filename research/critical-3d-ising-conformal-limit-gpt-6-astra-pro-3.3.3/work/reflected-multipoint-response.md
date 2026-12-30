# Reflected multipoint response: exact signs, spectral bounds, and a remaining weighted inequality

Written 2026-10-06. This note examines reflection as a way to control the odd-port multiplicity in [the ratio obstruction](odd-port-ratio-obstruction.md). It records an exact reflected single-current identity, a signed multipoint bound, a useful finite folded-sector inequality, and two counterexamples that remain valid with uniform nearest-neighbor couplings at every positive inverse temperature. It also audits the spectral route against the already stronger pointwise hierarchy results in the read-only plain unit.

The strongest new scope clarification is that reflection positivity, uniform couplings, and nearest-neighbor geometry do not impose either sign on the change of the odd-port multiplicity. Even a free unit cube violates the proposed convex-envelope comparison. These are finite-graph counterexamples, including at the actual coupling \(J=\beta_c\) of the infinite lattice's critical point; no numerical value of \(\beta_c\) is inserted, and they do not disprove an estimate specific to the infinite critical cubic lattice.

A stronger reflected pairing inequality survives the retained checks but is **not proved here**. Its exact missing content is identified in both current and folded-spin language. The standard reflection-positive Cauchy–Schwarz mechanism does not resolve it and supplies no special-conformal cancellation.

## 1. Notation and the two reflection geometries

Write \(g_A=\langle\sigma_A\rangle\), \(G_{xy}=g_{\{x,y\}}\), and let \(P\) be a finite odd set of \(k\) ports. For \(x\notin P\), put

\[
f_x=g_{\{x\}\cup P},\qquad h_p=g_{P\setminus\{p\}},\qquad
\omega_p(x)=\frac{G_{xp}h_p}{f_x},\qquad
\Omega_x=\sum_{p\in P}\omega_p(x).
\tag{1}
\]

As proved by ordinary switching in the preceding note, \(1\le\Omega_x\le k\), and \(\Omega_x\) is the expected number of ports in the component of \(x\) in an independent vacuum current plus a current with sources \(\{x\}\cup P\). This double-current multiplicity is different from the folded single-current cluster used below.

Ratios and normalized source laws are used only when their source partition functions are positive. This holds on the connected positive-coupling fixtures and for the prescribed infinite critical lattice. Unnormalized switching identities and polynomial inequalities also apply to disconnected graphs without this convention.

Let \(\theta\) be a graph reflection. The following uses have different geometric hypotheses.

* For the signed comparison, \(u\) and all of \(P\) lie strictly in one half, and \(v=\theta u\) lies in the other half.
* For the reflection-positive derivative bound, \(u\) and its shifted positions lie in one half, while all of \(P\) lie in the other half. A positive margin between the two clusters is needed for a small spectral norm.

No argument silently interchanges these two arrangements or asserts that an arbitrary configuration of remote ports can be separated from its distinguished source by an allowed lattice mirror.

## 2. Exact folded-current identity for a site mirror

First take a finite reflection-invariant nearest-neighbor graph with a fixed mirror vertex set \(H\) separating the two strict halves \(L,\theta L\). Coordinate and diagonal site mirrors of the cubic lattice have this property. Couplings are positive and reflection invariant. Split a current into its restrictions \(n_-,n_+,n_0\), where \(n_-\) uses edges incident to \(L\), \(n_+\) uses their reflections, and \(n_0\) uses edges within \(H\). On the folded graph \(L\cup H\), set

\[
M(n)=n_-+\theta n_+,
\qquad E_u=\{u\leftrightarrow H\text{ in the positive support of }M(n)\}.
\tag{2}
\]

The source partition function is \(Z_A=\sum_{\partial n=A}w(n)\), with \(w(n)=\prod_e J_e^{n_e}/n_e!\). For \(A\subset L\) and \(u\in L\), reflected switching gives

\[
Z_A[E_u]=Z_{A\triangle\{u,\theta u\}}[E_u].
\tag{3}
\]

This is the reflected-current switching principle of Duminil-Copin–Panis, [arXiv:2404.05700v2, Lemma 2.3, Eq. (2.6)](https://arxiv.org/html/2404.05700v2#S2.SS2). Its proof, Eqs. (2.7) through the display immediately before Eq. (2.8), was checked directly. It is not a new switching lemma.

For completeness, choose the shortest folded \(u\)-to-\(H\) path with a fixed tie-breaking rule depending only on \(M\). Give the units on each folded edge distinct labels. Flip one fixed unit's left/right color on each path edge. Interior path vertices have their two color parities toggled twice. At \(u\), the two original source parities are toggled at \(u,\theta u\). At the endpoint in \(H\), the two toggles cancel because the vertex is shared. The current \(n_0\) and total \(M\) are unchanged. The color switch is a bijection of the source fibers. Equivalently, at the count level transfer one unit between the paired edge counts \((a,b)\), choosing its donor with probabilities \(a/(a+b)\) and \(b/(a+b)\). The identity

\[
\frac{J^{a+b}}{a!b!}\frac a{a+b}
=\frac{J^{a+b}}{(a-1)!(b+1)!}\frac{b+1}{a+b}
\]

proves detailed balance on every path edge. This proves (3), also with any bounded function of \(M,n_0\) multiplying both sides.

Now assume \(A=\{u\}\cup P\subset L\). In the source sector \(A'=\{\theta u\}\cup P\), the component of \(\theta u\) in the original current must contain another source. All such sources are in \(L\), so a path from \(\theta u\) to one of them crosses \(H\). Its right-hand portion folds to a \(u\)-to-\(H\) path. Thus \(E_u\) is certain under \(\mu_{A'}\), and (3) gives

\[
\boxed{
\frac{f_{\theta u}}{f_u}=\mu_{\{u\}\cup P}(E_u),
\qquad
f_u-f_{\theta u}=f_u\,\mu_{\{u\}\cup P}(E_u^c)\ge0.
}
\tag{4}
\]

The same proof for one port gives

\[
\frac{G_{\theta u,p}}{G_{up}}=\mu_{\{u,p\}}(E_u).
\tag{5}
\]

The no-hit event is a genuinely signed-response representation: its sign is fixed by the geometry, and its probability is multiplied by the original multipoint correlation. It does not compare the different source-conditioned probabilities in (4) and (5).

### Critical infinite-volume meaning

For each finite source set, (4) first passes through a reflection-symmetric free-box exhaustion as an identity of spin correlations and finite-box probabilities. This already supplies an unambiguous limit of the probability in (4).

One can also identify that limit with the native infinite current probability using the current inputs already audited in [the annealed note](annealed-domain-mixing.md): local convergence of the finite-source laws and almost sure finiteness of the native current components. Let \(E_u^{(R)}\) be the existence of a folded \(u\)-to-\(H\) path of length at most \(R\). This event is local and invariant under the above switch, since the folded total is unchanged. The restricted finite identity passes to the infinite current laws. Letting \(R\to\infty\) gives

\[
g_A\mu_A(E_u)=g_{A'}\mu_{A'}(E_u).
\]

Under \(\mu_{A'}\), the finite component of \(\theta u\) has even source parity and therefore contains a port in \(L\). The earlier finite-path argument proves \(\mu_{A'}(E_u)=1\). This proves (4) with the native infinite event. Finiteness of a component of the *folded* current is not assumed or inferred from finiteness of ordinary current components.

A bond mirror has no shared fixed vertices, so the particular native-current construction (2) cannot simply be reused by declaring crossing bonds to be boundary vertices. The signed spin inequality for a bond mirror is proved separately below. Subdividing crossing bonds can create a fixed-vertex representation preserving spin marginals, but its current law is a law on the subdivided graph, not the original native current law.

## 3. The exact residual response of \(\Omega\)

For the site-mirror geometry of (4), define

\[
H_A=\mu_{\{u\}\cup P}(E_u),\quad
H_p=\mu_{\{u,p\}}(E_u),\quad
\lambda_p(u)=\frac{G_{up}h_p}{f_u\Omega_u}.
\]

Then \(\lambda_p(u)>0\), \(\sum_p\lambda_p(u)=1\), and direct substitution in (1) gives

\[
\boxed{
\frac{\Omega_{\theta u}}{\Omega_u}
=\frac{\sum_p\lambda_p(u)H_p}{H_A}.
}
\tag{6}
\]

Equivalently, with \(\delta_A=1-H_A\) and \(\bar\delta=\sum_p\lambda_p(u)(1-H_p)\),

\[
\frac{\Omega_{\theta u}}{\Omega_u}
=\frac{1-\bar\delta}{1-\delta_A}.
\tag{7}
\]

Thus the sign of the multiplicity response is the sign of \(\delta_A-\bar\delta\). Reflection has replaced the missing factor by a difference between multipoint and pair-source mirror-avoidance probabilities; it has not removed the factor. The two-point relative gradient bounds control the pair probabilities when the reflected displacement is fixed and the ports are far. They do not, by themselves, control \(\delta_A\).

## 4. A signed folded-spin bound, including bond mirrors

Consider two identical finite ferromagnetic halves with internal couplings \(J_{xy}\ge0\) and nonnegative matching couplings \(K_x\) between \(x\) and \(\theta x\). This includes the nearest-neighbor cubic bond mirrors. Define

\[
\tau_x=\frac{\sigma_x+\sigma_{\theta x}}2,
\qquad
\eta_x=\frac{\sigma_x-\sigma_{\theta x}}2.
\]

At every vertex, exactly one of \(\tau_x,\eta_x\) is \(\pm1\) and the other is zero. Up to the usual sign convention for the Hamiltonian, the Boltzmann exponent is

\[
2\sum_{\{x,y\}\subset L}J_{xy}(\tau_x\tau_y+\eta_x\eta_y)
+\sum_{x\in L}K_x(\tau_x^2-\eta_x^2).
\tag{8}
\]

Let \(T=\{x:\eta_x\ne0\}\). Conditional on \(T\), the nonzero \(\eta\)'s and \(\tau\)'s are independent zero-field Ising models on \(T\) and \(T^c\), each with the induced couplings \(2J\). The probability of \(T\) is proportional to

\[
e^{-2\sum_{x\in T}K_x}\,Z_T(2J)Z_{T^c}(2J).
\tag{9}
\]

This conditional-mixture method is standard duplicate-spin technology. A primary reflection-specific derivation is Klein–Yang, [*Some Correlation Inequalities for Ising Antiferromagnets*, §3, Eqs. (3.11)–(3.15)](https://www.csun.edu/~vcmth00m/correl.pdf). Their Theorem 2.1 concerns independent replicas; it must not be substituted without proof for a statement about the coupled mirror pairs here. Formula (9) and every inequality used below are derived for the actual coupled halves.

For \(u,P\subset L\), \(u\notin P\), put \(P_T=P\cap T\). Conditional factorization gives

\[
f_u-f_{\theta u}
=2\mathbb E_T\!\left[
\mathbf1_{\{u\in T\}}
g_T(\{u\}\cup P_T)\,g_{T^c}(P\setminus T)
\right].
\tag{10}
\]

Every nonzero term is nonnegative. Apply the ordinary pairing recursion inside the conditional Ising model on \(T\):

\[
g_T(\{u\}\cup P_T)
\le\sum_{p\in P_T}G^T_{up}\,g_T(P_T\setminus\{p\}).
\]

All the remaining conditional spin correlations lie in \([0,1]\). On the other hand,

\[
G_{up}-G_{\theta u,p}
=2\mathbb E_T[\mathbf1_{\{u,p\in T\}}G^T_{up}].
\]

Consequently,

\[
\boxed{
0\le f_u-f_{\theta u}
\le\sum_{p\in P}(G_{up}-G_{\theta u,p}).
}
\tag{11}
\]

The argument also works for a site mirror: all fixed mirror spins belong to the \(\tau\) system, couplings from the strict half to that fixed set become nonnegative \(\tau\)-couplings, and the \(\eta\) system has no boundary spins. Conditional positivity and the pairing bound used in (10) are unchanged. Symmetric free-box exhaustion passes (11) to the prescribed infinite critical free spin state.

For adjacent \(u,\theta u\) and ports at distance at least \(m\), [adaptive spectral regularity](adaptive-spectral-regularity.md) makes each summand in (11) at most \(C_\kappa m^{-\kappa}G_{\theta u,p}\), for every fixed \(\kappa<1/3\). In particular the infrared upper bound yields the absolute estimate

\[
0\le f_u-f_{\theta u}\le C_\kappa k\,m^{-1-\kappa}.
\tag{12}
\]

This is an actual critical-lattice estimate in the stated one-sided geometry. It lacks the spectator factors \(h_p\), so division by a genuinely separated multipoint correlation need not give a useful relative estimate.

### A valid cross-sector inequality and the four-point compensation problem

The occupation-mixture/FKG mechanism is already in Lebowitz, [*GHS and other Inequalities*, Commun. Math. Phys. **35** (1974), 87–92, Eqs. (2.7)–(2.15)](https://cmsr.rutgers.edu/images/people/lebowitz_joel/publications-archived/jll.pub_101.pdf). The partition-function lattice inequality and its GKS proof on printed pp. 90–91 were checked directly. The following is a complete applicability check for the coupled mirror measure (9), whose additional matching factor is modular; the FKG structure is not a new discovery here.

For the matching geometry, the law (9) is log supermodular. To see this, use partition functions with normalized independent spin reference measure. GKS II implies that \(\log Z\), viewed as a function of nonnegative edge couplings, has nonnegative mixed derivatives. Thus, for two edge sets \(E_1,E_2\),

\[
Z_{E_1}Z_{E_2}\le Z_{E_1\cap E_2}Z_{E_1\cup E_2}.
\]

For induced vertex sets \(S,T\), their induced edge sets satisfy \(E_S\cap E_T=E_{S\cap T}\) and \(E_S\cup E_T\subset E_{S\cup T}\). Monotonicity in ferromagnetic couplings therefore gives \(Z_SZ_T\le Z_{S\cap T}Z_{S\cup T}\). Ordinary unnormalized spin partition functions have the same property because the extra factor \(2^{|S|}\) is modular. The complement factor in (9) has the same property, and its exponential factor is modular. This proves the claimed lattice condition.

For completeness, the required finite Boolean FKG statement follows by induction on the number of vertices. For a positive log-supermodular weight \(w(x,i)\), with one occupation coordinate \(i\in\{0,1\}\) split off, both conditional weights inherit log supermodularity. Moreover \(r(x)=w(x,1)/w(x,0)\) is increasing: apply the lattice condition to \((x,1)\) and \((y,0)\) for \(x\le y\). By the induction hypothesis under the \(i=0\) conditional law, \(\mathbb E_0[fr]\ge\mathbb E_0f\,\mathbb E_0r\) for increasing \(f\), so \(\mathbb E_1f\ge\mathbb E_0f\). For a function increasing in both \(x\) and \(i\), first using this comparison with its \(i=0\) restriction and then its pointwise increase in \(i\) shows that its conditional expectation increases with \(i\). The total-covariance decomposition of two increasing functions now has a nonnegative conditional-covariance term by induction and a nonnegative covariance of their two conditional means. This proves association, starting from the immediate one-coordinate case. Finite couplings make the weight (9) strictly positive, so no zero-weight qualification is needed here.

For any even sets \(A,B\subset L\), the functions

\[
\varphi_A(T)=\mathbf1_{\{A\subset T\}}g_T(A),\qquad
\psi_B(T)=\mathbf1_{\{B\subset T^c\}}g_{T^c}(B)
\]

are respectively increasing and decreasing under inclusion, by GKS monotonicity in the domain. FKG for (9) and conditional factorization imply

\[
\boxed{
\operatorname{Cov}(\eta_A,\tau_B)\le0.
}
\tag{13}
\]

This does not give a Gaussian upper bound for the \(\eta\) marginal. For an isolated coupled mirror pair, \(p=\mathbb P(\eta\ne0)=(1-\tanh K)/2\), and \(\mathbb E\eta^4-3(\mathbb E\eta^2)^2=p(1-3p)>0\) when \(p<1/3\). The failure also occurs at four distinct vertices: take connected four-vertex halves, fix matching couplings with sum \(K\), and send all internal couplings to infinity. Each half becomes one common spin, all four \(\eta\)'s become the same variable, and their joint fourth cumulant tends to that strictly positive number. Continuity makes it positive already at sufficiently large finite internal couplings. Thus no general marginal Lebowitz assertion follows from (9), even with distinct marks.

For three distinct ports \(a,b,c\), expansion of (10) gives

\[
\frac{f_u-f_{\theta u}}2
=\sum_{p\in P}\mathbb E[\eta_u\eta_p\tau_q\tau_r]
+\mathbb E[\eta_u\eta_a\eta_b\eta_c],
\tag{14}
\]

where \(\{q,r\}=P\setminus\{p\}\). Therefore the stronger weighted inequality

\[
f_u-f_{\theta u}
\le\sum_p(G_{up}-G_{\theta u,p})G_{qr}
\tag{15?}
\]

is exactly equivalent to

\[
\kappa_4(\eta_u,\eta_a,\eta_b,\eta_c)
\le-\sum_p\operatorname{Cov}(\eta_u\eta_p,\tau_q\tau_r).
\tag{16?}
\]

The right side is nonnegative by (13). The required *quantitative compensation* of the possibly positive \(\eta\) cumulant is not established by (13). This is the remaining step in this folded-sector attempt, rather than permission to use the false marginal Gaussian bound.

## 5. Two homogeneous nearest-neighbor counterexamples to multiplicity monotonicity

Both graphs have a left half with vertices \(0,1,2,3\), a reflected right half \(4,5,6,7\), and matching edges \(i\leftrightarrow i+4\). Set \(u=0\), \(v=4\), \(P=\{1,2,3\}\), and use one common positive coupling \(J\) on every edge.

These measures are reflection positive. Indeed, each matching-edge factor is \(\cosh J(1+\tanh J\,\sigma_i\sigma_{\theta i})\). Expanding their product expresses \(\langle F\theta F\rangle\), after combining the identical internal weights, as a positive sum of squares. This is ordinary polynomial reflection positivity, not just a two-point positivity check.

### Double star: the multiplicity decreases when the source is reflected

Take internal left edges \(01,02,03\) and their right reflections. This is the induced nearest-neighbor subgraph with left coordinates

\[
u=(0,0,0),\quad p_1=(0,1,0),\quad p_2=(0,-1,0),\quad p_3=(0,0,1),
\]

and their reflections across \(x_1=1/2\). At \(e^J=2\), exact spin enumeration gives

\[
\frac{f_u}{f_v}=\frac{257}{255},\qquad
\frac{G_{up}}{G_{vp}}=\frac{94817}{90015}\quad(p\in P).
\tag{17}
\]

The first ratio is strictly smaller than every pair ratio, so (1) implies \(\Omega_u>\Omega_v\).

### Unit cube: the multiplicity increases when the source is reflected

Take the left four-cycle \(01,12,23,30\) and its reflection. These are the eight vertices and twelve edges of an ordinary unit cube, with the left face labeled cyclically. At \(e^J=2\),

\[
\frac{f_u}{f_v}=\frac{76321}{73695},\qquad
\left(\frac{G_{u1}}{G_{v1}},\frac{G_{u2}}{G_{v2}},\frac{G_{u3}}{G_{v3}}\right)
=\left(\frac{2857}{2775},\frac{15725}{15507},\frac{2857}{2775}\right).
\tag{18}
\]

Now the first ratio is strictly larger than every pair ratio, so \(\Omega_u<\Omega_v\). The source and every port are on the same side of the mirror in both examples.

### The failures persist at every positive common coupling

Put \(t=\tanh J\in(0,1)\), and use the binary high-temperature polynomials

\[
\mathcal Z_A(t)=\sum_{\partial\xi=A}t^{|\xi|},\qquad
g_A=\mathcal Z_A/\mathcal Z_\varnothing.
\]

For the double star, coefficient enumeration gives, for every \(p\in P\),

\[
\mathcal Z_{uP}\mathcal Z_{vp}-\mathcal Z_{vP}\mathcal Z_{up}
=-2t^5(1-t^2)^4(1+t^2)<0.
\tag{19}
\]

For the cube, the same polynomial equals

\[
\begin{cases}
8t^8(1-t^2)^4(1+t^2)>0,&p=1,3,\\
4t^5(1-t^2)^4(1+t^2+5t^4+t^6)>0,&p=2.
\end{cases}
\tag{20}
\]

All denominators of the corresponding correlation ratios are positive. Equations (19)–(20) prove the strict envelope failures and the two opposite multiplicity signs for every \(J>0\), including \(J=\beta_c\) as a dimensionless coupling. The geometry is still finite; no claim is made that these signs persist after embedding the graphs in the full infinite critical lattice with all missing edges restored.

The weighted candidate (15?) holds at the retained rational fixtures. Their role is to refute multiplicity monotonicity and convex-envelope arguments, not to refute that stronger candidate.

## 6. What the reflection-positive spectral bound actually gives

For any reflection-positive measure, let \(u,v\) lie in one half and let \(P\) lie in the other. Reflection-positive Cauchy–Schwarz gives the finite identity and bound

\[
\begin{aligned}
|f_u-f_v|^2
&\le \mathcal E_\theta(u,v)\,g_{P\triangle\theta P},\\
\mathcal E_\theta(u,v)
&=G_{u,\theta u}+G_{v,\theta v}-G_{u,\theta v}-G_{v,\theta u}\ge0.
\end{aligned}
\tag{21}
\]

For strict opposite half-spaces, \(P\triangle\theta P=P\cup\theta P\). The symmetric-difference notation prevents an accidental source multiplicity if a more general boundary-supported polynomial is considered.

In the translation-invariant cubic model, take a coordinate site mirror at zero and \(u=(t,z_\perp)\), \(t\ge1\). Write \(a(n)=G(ne_1)\). For a fixed integer \(r\ge1\), the polynomial

\[
B_r=\sum_{j=0}^r(-1)^{r-j}\binom rj\sigma_{u+je_1}
\]

has squared reflection norm

\[
\langle B_r\theta B_r\rangle
=\Delta^{2r}a(2t)
=\int_0^\infty e^{-2ts}(1-e^{-s})^{2r}\,d\mu(s).
\tag{22}
\]

The positive axial spectral measure is the one-site case of Aizenman–Duminil-Copin, [arXiv:1912.07973v4, Proposition 5.3, Eqs. (5.16)–(5.17), and Appendix A.3](https://arxiv.org/html/1912.07973v4#S5.SS3). Its positivity at every integer separation uses the positive one-step transfer operator, explicitly obtained from mid-edge reflection positivity in the proof of Proposition A.6. The unneeded general mass bound printed in Eq. (A.21) is not used. One may prove each finite spectral inequality below criticality and then pass to the critical free correlations.

For any integer \(0\le h<2t\), \(1-e^{-s}\le s\) and maximizing \(s^{2r}e^{-(2t-h)s}\) give

\[
\Delta^{2r}a(2t)
\le\left(\frac{2r}{e(2t-h)}\right)^{2r}a(h).
\]

Hence

\[
\boxed{
|\Delta_{e_1}^r f_u|
\le\left(\frac{2r}{e(2t-h)}\right)^r
\sqrt{a(h)\,g_{P\cup\theta P}}.
}
\tag{23}
\]

This is a normal-direction estimate. A tangential step gives a different reflection energy, such as \(2[a(2t)-G(2te_1+e_i)]\); a first-gradient MMS estimate only controls that energy by an order \(t^{-1}\) bound. Its square root must not be silently promoted to an order \(t^{-1}\) derivative estimate. More general cut translations can be controlled by their own matrix spectral representation, as already done in the peer work below.

### The explicit normalization budget

Suppose \(t\asymp m\), all distinct points in \(P\cup\theta P\) have mutual \(\ell^\infty\) distance at least \(cm\), and \(\{u\}\cup P\) has diameter at most \(Cm\). Fix \(r\), take \(h=t\), so both \(h\) and \(2t-h\) are comparable to \(m\), and reduce a positive constant \(c_0\) so that \(h\ge c_0m\) and every pairing distance used in the numerator is at least \(c_0m\). The pairing upper bound and GKS lower bound for any fixed pairing of \(\{u\}\cup P\) then give

\[
\boxed{
\frac{|\Delta_{e_1}^r f_u|}{f_u}
\le C_{r,k,c,C}\,m^{-r}
\left[\frac{a(\lfloor c_0m\rfloor)}{a(\lceil C_0m\rceil)}\right]^{(k+1)/2}.
}
\tag{24}
\]

One may take \(C_0\) larger than \(3C\) to cover the MMS \(\ell^1\) comparison and rounding. The powers are fixed: \(g_{P\cup\theta P}\) has \(2k\) insertions, its pairing bound contains \(k\) two-point factors, and the extra axial factor in (23) yields \((k+1)/2\) factors after taking the square root. The denominator has \((k+1)/2\) factors as well.

Under an additional common two-sided power bound \(c|x|^{-p}\le G(x)\le C|x|^{-p}\), or a bounded axial ratio at those fixed scale fractions, the bracket in (24) is bounded and the conclusion is \(O(m^{-r})\). This confirms the conditional scale cancellation without inserting a pure power into the actual model. With only the currently used \(cm^{-2}\le a(m)\le Cm^{-1}\), the bracket is not known to be bounded. The log-convex interpolation from [adaptive spectral regularity](adaptive-spectral-regularity.md) can be retained inside (24), but does not uniformly remove the increasing multipoint power of that budget.

### Prior work already supplies the more general tangent regularity

The following read-only results were inspected; their mechanism is not new work of this note. Each is pinned to repository commit `12782123354e8b789268e26249238e23b39b44c0`. Authenticated file reads at that exact ref verified the remote blobs below. The local inspection copies contain one additional final LF; removing that sole added byte reproduces the corresponding remote Git blob. No peer file was changed.

* [Plain unit, `lattice-higher-point-convergence.md`](https://github.com/TheorySwampland/ising-model/blob/12782123354e8b789268e26249238e23b39b44c0/research/critical-3d-ising-conformal-limit/work/lattice-higher-point-convergence.md), Git blob `e4d011734ab10e336b78ab81ae69bbfccb0aa9dd`, proves the positive matrix Hausdorff representation from both shifted and unshifted Hankel forms. Its one-cut construction bounds normalized cluster translations by \(O(a)\) using susceptibility normalization, without a power law. Stable coordinate and diagonal cuts identify all separated point values along the same moment-convergent subsequence. The full note and its cut proof were read.
* [Plain unit, `current-source-transport.md`, “Generic first derivative”](https://github.com/TheorySwampland/ising-model/blob/12782123354e8b789268e26249238e23b39b44c0/research/critical-3d-ising-conformal-limit/work/current-source-transport.md), Git blob `2beace67bf155cf0aff62f71cf0e680e7b92a04c`, retains the possibly signed off-diagonal matrix measure, bounds its total variation, and uses bounded analytic interpolation to prove first lattice-difference convergence on coordinate-generic compact sets. It already translates this convergence into limits of combined current response observables under its explicitly retained covariance/limit assumptions. The generic derivative proof and its direct one-cut dependency were checked; the later Ward conclusions are retained only with their stated hypotheses.
* The independent Astra unit's [coordinate-cone tangent theorem](https://github.com/TheorySwampland/ising-model/blob/12782123354e8b789268e26249238e23b39b44c0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/axial-cone-tangent-rotation.md), read-only blob `b370be55b0198bf6c3e97caa23de5a71c0ee1732`, provides a broader proposed Euclidean-symmetry argument. Its coordinate-cone route was inspected as background. None of the finite identities, critical passage, spectral estimates, or counterexamples in this note depends on adopting that full Euclidean bootstrap.

The one-variable analytic interpolation in the plain unit also directly controls every fixed higher difference along a single stable cut. This observation is an immediate consequence of that existing representation, not a new construction of the hierarchy or a claim here about all mixed lattice derivatives through projection ties.

The diagonal spectral measures are positive; the off-diagonal measure of a mixed spin/odd-polynomial correlation need not be. For example, the positive matrix measure with masses \(2\left(\begin{smallmatrix}1&1\\1&1\end{smallmatrix}\right)\) at \(1/2\) and \(\left(\begin{smallmatrix}1&-1\\-1&1\end{smallmatrix}\right)\) at \(1/4\) has off-diagonal sequence \(2(1/2)^n-(1/4)^n\). It is positive and decreasing for \(n\ge0\), but its second difference at zero is \(-1/16\). This is an abstract matrix-measure check, not an Ising counterexample. It shows why a positive Gram form alone cannot impose a sign on each mixed spectral response.

## 7. The unresolved reflected pairing criterion and exact checks

For arbitrary odd \(P\) in the same half as \(u\), the potentially useful stronger inequality is

\[
0\le f_u-f_{\theta u}
\stackrel{?}{\le}
\sum_{p\in P}(G_{up}-G_{\theta u,p})h_p.
\tag{25?}
\]

In the site-mirror current representation, this is exactly

\[
\mu_{\{u\}\cup P}(E_u^c)
\stackrel{?}{\le}
\sum_{p\in P}\omega_p(u)\mu_{\{u,p\}}(E_u^c).
\tag{26?}
\]

If proved, (25?) would transfer the two-point relative response to a relative multipoint response with a factor at most \(k\) in that geometry. At three ports it is the monotonicity of the negative fourth cumulant under this particular reflection, equivalently (16?). It would supply more information than Cauchy–Schwarz or the elementary signed bound (11). Neither (19) nor (20) disproves it.

Two incomplete arguments must be avoided. Applying ordinary source switching after adding an independent vacuum current changes \(E_u^c\): adding current can destroy mirror avoidance, so the needed event comparison has the wrong direction. Applying the conditional pairing inequality in \(T\) and then replacing an average of products by a product of averages requires a correlation inequality that (13) alone does not provide. These are concrete remaining proof obligations.

### Two exact bridge reductions

The parallel source audit found the following useful reductions, which are independently derived here. First fix all couplings except the matching edge \(u\theta u\), and let \(\langle\cdot\rangle_0\) omit this edge. Add it with coupling \(K\ge0\), put \(t=\tanh K\), and write \(\Delta_P(K)=\langle(\sigma_u-\sigma_{\theta u})\sigma_P\rangle_K\). Since

\[
(\sigma_u-\sigma_{\theta u})\sigma_u\sigma_{\theta u}
=-(\sigma_u-\sigma_{\theta u}),
\]

the one-edge expansion gives

\[
\Delta_P(K)
=\frac{1-t}{1+tG^0_{u,\theta u}}\,\Delta_P(0).
\tag{27}
\]

Every pair difference \(\Delta_{\{p\}}\) has exactly the same multiplier. Meanwhile \(h_p(K)\ge h_p(0)\) by GKS II, and the pair differences are nonnegative by (11). Consequently, (25?) at zero root-bridge coupling implies (25?) after adding any nonnegative root bridge. This reduction does not remove the other matching couplings, which influence the source mixture.

Second, take two independent identical halves with spin correlations \(g^L\), and connect them by only one matching edge \(w\theta w\), with \(w\notin\{u\}\cup P\) and \(t=\tanh K\). Zero-field symmetry makes the one-edge denominator equal to one. Even correlations within a half stay unchanged, while

\[
f_{\theta u}=tG^L_{uw}g^L_{\{w\}\cup P},
\qquad
G_{\theta u,p}=tG^L_{uw}G^L_{wp}.
\]

Define the ordinary pairing defect

\[
D_L(x;P)=\sum_{p\in P}G^L_{xp}g^L_{P\setminus\{p\}}
-g^L_{\{x\}\cup P}.
\]

The exact slack of (25?) is then

\[
\boxed{
\sum_p(G_{up}-G_{\theta u,p})h_p-(f_u-f_{\theta u})
=D_L(u;P)-tG^L_{uw}D_L(w;P).
}
\tag{28}
\]

At three ports, \(D_L=-U_4^L\). Thus the weighted reflected candidate, if valid for all such one-bridge graphs and all finite \(K\), would require the ordinary Ursell transport inequality \(D_L(u;P)\ge G^L_{uw}D_L(w;P)\) by letting \(t\uparrow1\). Conversely that transport inequality suffices in this restricted bridge geometry. A strict failure on a finite half would immediately produce a reflected counterexample by choosing \(t<1\) sufficiently close to one.

For three ports \(P=\{a,b,c\}\), let \(\langle\cdot\rangle_+\) be the ordinary half measure conditioned on \(\sigma_w=+1\). It is an Ising measure with nonnegative external fields. Even moments are unchanged by the conditioning; odd moments equal their zero-field moments after multiplying by \(\sigma_w\). Substitution in (28) at \(t=1\) yields

\[
D_L(u;P)-G^L_{uw}D_L(w;P)
=\sum_{p\in P}\operatorname{Cov}_+(\sigma_u,\sigma_p)
\langle\sigma_q\sigma_r\rangle_+
-\operatorname{Cov}_+(\sigma_u,\sigma_a\sigma_b\sigma_c).
\tag{29}
\]

Therefore the same missing statement is a particular covariance-versus-odd-product bound in a pinned ferromagnet. Neither ordinary zero-field Lebowitz nor the mixed-sector covariance sign (13) proves it. Both previously retained finite odd-port counterexamples satisfy this ordinary transport comparison in both moved-source directions under exact rational enumeration; they cannot be reused as counterexamples to (25?). This note leaves (28)–(29) as a precise reduced criterion rather than asserting its sign.

### Scope of the retained exact checks

[The checker](../code/check_reflected_multipoint_response.py) and [its exact report](../output/reflected-multipoint-response-checks.json) retain the finite evidence. The checks include all \(256\) spin configurations of each counterexample, exact positivity of the reflection Gram form on the eight odd half-monomials, the signed folded-spin formula for every root and odd port subset of a half, and coefficient-by-coefficient verification of (19)–(20). A separate nine-vertex site-mirror fixture sums all \(3^{10}=59049\) support/parity configurations with integer weights \(4,1,3\), analytically integrating all current counts. It verifies every current/spin source correlation, 32 reflected-source identities, and 32 identities with the folded component size as an invariant multiplier. There is no occupation cutoff.

The current identity and the inequalities proved above are justified by their finite arguments and stated critical passage. The exact checks verify the algebra and refute the proposed shortcuts; they do not establish (25?), a quantitative odd-source exterior mixing rate, non-Gaussianity, a pure-power full limit, or the special-conformal Ward balance.
