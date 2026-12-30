# Gaussian contacts for the actual loop stress

Date: 2026-10-09 (Asia/Shanghai). Author: root / Lacia. Fourth batch; complete G1–G30 passed [independent review](review-gaussian-loop-bridge.md) by /root/reflection_stress. The author read the review in full; no mathematical revision was required.

## 0. Increment and scope

This note connects the **particular** real-loop tensor of [loop-action-response.md](loop-action-response.md) to the exact continuous auxiliary representation of the original Ising model. The representation, its infinite free-state construction, and the general auxiliary metric and Ward identities are prior results of unit 3.3.5, fully read at the pinned sources in §8. They are not new results of this note.

The increment is a quantitative source conversion at the raw stress normalization. The actual loop commutator kills a slowly varying source to order two. Its auxiliary Gaussian contacts therefore have an unconditional vanishing bound for characteristic probes after an explicit Gaussian deconvolution, and for connected insertions with two or four spin probes. All fixed connected orders are controlled under the original moment hypothesis (M). An exact conversion also identifies the full auxiliary potential response with the explicit nonlinear loop remainder, up to a quantified finite-cycle source collision. No smallness of that potential response, nonzero stress normalization, or conformal invariance is asserted.

Throughout, the spin marginal is precisely the prescribed zero-field critical free NN state on Z³. Put β=βc and write the spin-field normalization as b_a; its target value is c a^(3−Δ), 1/2<Δ<1. The auxiliary diagonal parameter is λ, distinct from b_a.

## 1. Exact lift and physical loop direction

Let N be the NN adjacency matrix and fix λ>6β. Set

$$
B=\lambda I+\beta N,\qquad C=B^{-1},\qquad \alpha=\lambda+6\beta.
\tag{G1}
$$

The exact joint construction is

$$
\phi=B\sigma+\zeta,\quad \zeta\sim N(0,B)\text{ independent of }\sigma,
\qquad
\psi=C\phi=\sigma+\eta,\quad \eta\sim N(0,C).
\tag{G2}
$$

Its finite free-box auxiliary density is proportional to exp(−φᵀCφ/2) times the product of 2 cosh φx. In the specified infinite joint law, for each finite set of distinct sites,

$$
E\left[\prod_{x\in A}\sigma_x\mid\phi\right]
=\prod_{x\in A}\tanh\phi_x.
\tag{G3}
$$

Complete the square in each finite free box and then take the prescribed limit to obtain these statements. The inverse kernel has the absolutely convergent expansion

$$
C=\lambda^{-1}\sum_{n\ge0}(-\beta N/\lambda)^n,\qquad
\sup_x\sum_y(1+|x-y|)^m|C_{xy}|<\infty\quad(m<\infty).
\tag{G4}
$$

Thus G2 is an actual infinite-volume construction, without choosing a state for a formal infinite auxiliary action. Conditional Gaussian sums and fixed-mesh Schwartz sums below converge in every finite Lp. In particular, with f_a(x)=f(ax),

$$
Y_a(f):=b_a\sum_x\psi_x f(ax)=\Phi_a(f)+b_a\eta(f_a),\qquad
q_a(f,g):=b_a^2 f_a^{\mathsf T}C g_a.
\tag{G5}
$$

The independent Gaussian difference has norm at most C_p |b_a| a^(−3/2) times a fixed Schwartz seminorm. Field comparison alone does not justify multiplication by a raw stress insertion.

Fix i<j and real h in Cc∞. Use the actual centered plaquette edge matrix A_h from (L18)–(L19), and put

$$
M_a=\frac{A_h}{2a^2},\qquad H_a=[M_a,B]=M_aB-BM_a.
\tag{G6}
$$

M_a is skew, finite rank at each fixed mesh, and has exact row sum zero. Its entries are the deterministic oriented edge flow acting on one spin source; its support lies in a fixed physical collar of supp h. H_a is symmetric, finite rank and of range at most two lattice steps. Its diagonal is zero: the equal NN coefficients of B pair with the exact row sum of M_a. The shift λ cancels from H_a.

The previously proved configuration identity gives

$$
S_a(h):=\tfrac12\sigma^{\mathsf T}H_a\sigma
=T_a^0(e^a[h])=-\frac1{2a^2}\sum_p h_pD_p.
\tag{G7}
$$

The sign follows from H_a=−β[N,A_h]/(2a²). All staggered component positions and off-diagonal double counting remain those of the loop manuscript. In particular ES_a=0 in the cubic free state. H_a is an algebraic signed tangent, not a claim of an allowed two-sided positive-coupling perturbation on all absent range-two edges.

Define the auxiliary quadratic observable

$$
\mathcal Q_a(h)=\tfrac12\{\psi^{\mathsf T}H_a\psi-\operatorname{tr}(C H_a)\}.
\tag{G8}
$$

The trace is zero for this commutator; retaining it makes Gaussian contractions transparent. Conditional expectation gives E[Q_a|σ]=S_a exactly. This specializes the prior general auxiliary response identity to the real loop direction.

## 2. New estimate: a slowly varying leg costs a²

For every Schwartz f there is a real Schwartz family g_a, uniformly bounded in every fixed Schwartz seminorm for 0<a≤1, with

$$
H_a C f_a=a^2(g_a)_a.
\tag{G9}
$$

Also C H_a C f_a is a² times a uniformly Schwartz family. Constants are uniform on compact λ-intervals inside (6β,∞).

To prove this without an unknown stress limit, extend the lattice operators to smooth functions by the same physical shifts:

$$
(B_a f)(z)=\lambda f(z)+\beta\sum_{\ell=1}^3[f(z+ae_\ell)+f(z-ae_\ell)],
\qquad
B_a=\alpha I+\beta a^2\Delta_a,
\tag{G10}
$$

where Δ_a is the usual centered second difference divided by a². The Neumann inverse C_a is uniformly continuous on Schwartz space: weighted translation bounds grow only polynomially in n, while (6β/λ)^n is summable. The operator Δ_a is uniformly bounded from each required higher Schwartz seminorm to a given lower one.

The exact row sum of M_a writes its action as sums of an O(a) smooth edge coefficient times [f(z±ae)−f(z)], divided by 2a². Thus M_a is uniformly continuous from a seminorm with one additional derivative to the chosen seminorm. Derivatives of its coefficients satisfy the same estimates. It is the exact source operator with

$$
M_a f=(\partial_jh)\partial_i f-(\partial_ih)\partial_j f
+O_{\mathcal S}(a^2).
\tag{G11}
$$

Now the exact identity

$$
H_a C_a f=\beta a^2(M_a\Delta_a-\Delta_aM_a)C_a f
\tag{G12}
$$

and these uniform seminorm bounds prove G9 after sampling, including tails. H_aC_af has support in a fixed collar of supp h even though C_af need not be compactly supported. Applying C_a again proves the second assertion. The factor a² concerns smooth **sources**, not microscopic spins or auxiliary fields.

Write

$$
X_{a,r}=b_a\sigma^{\mathsf T}H_aC(f_r)_a.
\tag{G13}
$$

The original-state full signed-source Gaussian domination, with L=∇*∇ as fixed in [series-decoration.md](series-decoration.md), gives for every finite p

$$
\|X_{a,r}\|_p\le C_{p,h,f_r}|b_a|a^{-1/2},\qquad
|b_a^2(f_r)_a^{\mathsf T}CH_aC(f_s)_a|
\le C_{h,f_r,f_s}b_a^2a^{-1}.
\tag{G14}
$$

Indeed the lattice L-inverse energy of a uniformly Schwartz sampled source is at most C a^(−5). A direct verification uses Poisson summation: the discrete Fourier transform is a^(−3) times the sum of the continuum transforms at (k+2πn)/a. On the Brillouin cube, the n=0 term in the energy integral with multiplier 1/L̂(k) is at most C a^(−5), since L̂(k)≥c|k|². Uniform Schwartz decay makes the sum of n≠0 terms smaller than any fixed power of a after the common a^(−3) factor; |k|^(−2) is integrable in dimension three. Cauchy–Schwarz with summable n-weights controls the squared alias sum. This concerns the lattice Laplacian energy, not an unproved anomalous bound for spin correlations. Multiplying the source by a² gives energy O(a^(−1)). The second bound follows from G9 and sampled ℓ² bounds.

Under the original hypothesis (M), G9 instead gives ||X_a,r||p≤C a². No auxiliary moment premise is added: the independent noise in G5 transfers M to Y_a whenever |b_a|a^(−3/2) is bounded.

## 3. Exact Gaussian deconvolution at raw stress scale

For any sufficiently decaying real source t, Gaussian integration conditional on σ gives

$$
E_\eta[\mathcal Q_a e^{t^{\mathsf T}\psi}\mid\sigma]
=e^{t^{\mathsf T}\sigma+t^{\mathsf T}Ct/2}
\left[S_a+\sigma^{\mathsf T}H_aCt+
\tfrac12t^{\mathsf T}CH_aCt\right].
\tag{G15}
$$

Expand Q_a as S_a+σᵀH_aη+(ηᵀH_aη−tr CH_a)/2 and contract the linear and centered quadratic terms. The formula holds also for imaginary t. Taking t=i b_a f_a,

$$
\begin{aligned}
&e^{q_a(f,f)/2}E[\mathcal Q_a e^{iY_a(f)}]
-E[S_a e^{i\Phi_a(f)}]\\
&\quad=E\left[\left(iX_a(f)
-\tfrac12b_a^2 f_a^{\mathsf T}CH_aCf_a\right)e^{i\Phi_a(f)}\right].
\end{aligned}
\tag{G16}
$$

Consequently, **without (M)**,

$$
\left|e^{q_a(f,f)/2}E[\mathcal Q_a e^{iY_a(f)}]
-E[S_a e^{i\Phi_a(f)}]\right|
\le C(|b_a|a^{-1/2}+b_a^2a^{-1}).
\tag{G17}
$$

Both terms vanish at target rates a^(5/2−Δ) and a^(5−2Δ). A fixed list of characteristic probes is included by taking a fixed real linear combination f. No denominator involving an unknown characteristic function occurs.

The factor exp(q_a/2) is explicit and deterministic. Although q_a=O(b_a²a^(−3))→0, it cannot simply be removed after multiplication by a raw stress expectation of unknown size. The theorem keeps it. For polynomial probes the same operation is the finite Gaussian normal product

$$
\mathscr H_a(f_1,\ldots,f_n)=
\left.\partial_{t_1}\cdots\partial_{t_n}
\exp\left\{\sum_rt_rY_a(f_r)
-\tfrac12\sum_{r,s}t_rt_s q_a(f_r,f_s)\right\}\right|_{t=0}.
\tag{G18}
$$

It satisfies E_η[H_a(f_1,…,f_n)|σ]=∏Φ_a(f_r) exactly. Differentiating G15 yields

$$
\begin{aligned}
E[\mathcal Q_a\mathscr H_a(f_1,\ldots,f_n)]
={}&E[S_a\prod_r\Phi_a(f_r)]\\
&+\sum_rE[X_{a,r}\prod_{s\ne r}\Phi_a(f_s)]\\
&+\sum_{r<s}b_a^2(f_r)_a^{\mathsf T}CH_aC(f_s)_a
E\prod_{u\notin\{r,s\}}\Phi_a(f_u).
\end{aligned}
\tag{G19}
$$

Under (M), the difference between the left side and the first line on the right is O(a²+b_a²a^(−1)) at every fixed order. Overlapping Schwartz probes are allowed. This does not assert that the raw stress moments have limits.

## 4. Connected insertions retain only contacts attached to the stress

Let κ denote a joint cumulant at fixed mesh. The independent quadratic source factor cancels in the logarithmic generating function. Thus

$$
\begin{aligned}
&\kappa(\mathcal Q_a,Y_a(f_1),\ldots,Y_a(f_n))
-\kappa(S_a,\Phi_a(f_1),\ldots,\Phi_a(f_n))\\
&\quad=\sum_r\kappa(X_{a,r},(\Phi_a(f_s))_{s\ne r})
+\mathbf1_{\{n=2\}}b_a^2(f_1)_a^{\mathsf T}CH_aC(f_2)_a.
\end{aligned}
\tag{G20}
$$

One proof differentiates in u at zero the logarithm of E exp(u Q_a+Σt_rY_r). G15 expresses that derivative as its spin tilted expectation. The finite moment–cumulant formula then proves G20. At each fixed mesh the finite-rank quadratic Gaussian has an open exponential-moment neighborhood of u=0; no uniform analyticity or limit interchange is assumed. Odd n vanish by spin-flip symmetry.

Under (M), every fixed n has difference O(a²+b_a²a^(−1)). There is also an unconditional conclusion. The signed-source estimate gives ||Φ_a(f)||p≤C_p |b_a|a^(−5/2). Apply Hölder to the finite cumulant partition formula and G14:

$$
|\text{difference in G20}|
\le C_n |b_a|^n a^{2-5n/2}
+\mathbf1_{\{n=2\}}C b_a^2 a^{-1}.
\tag{G21}
$$

For the target normalization, this closes, without (M),

$$
n=2:\ O(a^{3-2\Delta}),\qquad
n=4:\ O(a^{4-4\Delta}).
\tag{G22}
$$

The three-point mixed moment also agrees with its connected version because S_a is centered and the spin means vanish. With four external spins, connectedness matters: ordinary products retain contractions q_a(f_r,f_s) multiplying unknown lower raw stress responses. G20 does not drop those terms.

Neither response is shown to be nonzero or bounded. These results show that this change of auxiliary representative creates no additional obstruction for the indicated connected responses.

## 5. The complete auxiliary potential represents the actual RN remainder

Define the untruncated potential response

$$
\mathscr V_a(h)=\sum_x(M_a\phi)_x\tanh\phi_x.
\tag{G23}
$$

The sum is finite at fixed mesh. G3 permits replacing tanh φx by σx **inside an expectation of a φ-observable**. It does not give random-variable equality or equality conditional on σ. Thus

$$
E[\mathscr V_a(h)e^{t^{\mathsf T}\psi}]
=E[\sigma^{\mathsf T}M_aB\psi\,e^{t^{\mathsf T}\psi}].
\tag{G24}
$$

Condition now on σ. Since M_a is skew, σᵀM_aBσ=S_a, while M_aBC=M_a. Gaussian integration gives exactly

$$
e^{q_a(f,f)/2}E[\mathscr V_a(h)e^{iY_a(f)}]
=E[(S_a(h)+i\Phi_a(M_af))e^{i\Phi_a(f)}].
\tag{G25}
$$

For G18 the corresponding identity is

$$
E[\mathscr V_a(h)\mathscr H_a(f_1,\ldots,f_n)]
=E[S_a\prod_r\Phi_a(f_r)]
+\sum_rE[\Phi_a(M_af_r)\prod_{s\ne r}\Phi_a(f_s)].
\tag{G26}
$$

There are no omitted Gaussian Hessians. As a sign check, the exact auxiliary Ward score for δφ=M_aφ is Q_a−V_a. Its ψ-source action is (C M_a B)ᵀ=−M_a+H_aC. Substitution of G15 cancels the Gaussian contacts using CH_aC=CM_a−M_aC and recovers G25.

Recall the original explicit remainder

$$
\mathcal N_a(h)=\frac1{2a^2}\sum_p h_p
\{e^{\Delta_p^+}-e^{\Delta_p^-}-D_p\}
=\mathcal A_a(h)+S_a(h).
\tag{G27}
$$

The actual finite permutation identity for a characteristic probe gives

$$
E[\mathcal A_a(h)e^{i\Phi_a(f)}]
=iE[\Phi_a(M_af)e^{i\Phi_a(f)}]+O(b_a^2a^{-3}).
\tag{G28}
$$

This needs no (M): the source changes δ_p^± under one cycle have |δ_p^±|≤C|b_a|a. Apply |e^(iu)−1−iu|≤u²/2 to both orientations, sum O(a^(−3)) active plaquettes with the a^(−2) normalization, and use the **exact** matrix M_a on the linear term.

Combining G25–G28 gives

$$
\boxed{\left|
e^{q_a(f,f)/2}E[\mathscr V_a(h)e^{iY_a(f)}]
-E[\mathcal N_a(h)e^{i\Phi_a(f)}]
\right|\le C b_a^2a^{-3}.}
\tag{G29}
$$

Under (M), normal-product polynomial probes have the same O(b_a²a^(−3)) collision budget by the finite-cycle product expansion. G29 needs no continuum-stencil substitution. Replacing M_a by v_h·∇ separately uses G11 and the appropriate source bound.

The nonlinear RN function therefore has a second exact-model realization as the **complete** log cosh potential response, with explicit contacts and a vanishing conversion error. This supplies a new interface for estimating the same unknown, not a proof that it is negligible. Truncating log cosh or applying an ordinary chain rule to neighboring random fields remains unjustified.

## 6. Ward amplitude and remaining obligations

For an attempted common finite coefficient Z_T, G17/G19 or G20 and G29 represent N_a−(1−Z_T)T_a^0(e^a[h]), with the specified probe conventions and explicit errors, by

$$
\mathscr V_a(h)-(1-Z_T)\mathcal Q_a(h).
\tag{G30}
$$

This neither constructs Z_T nor proves its independence of h and the probe list. Conversion to the continuous strain still uses the previously proved O(√a) ordinary tensor bound, with the actual exterior moment cost.

For λ in a compact subset of (6β,∞), constants are uniform and the physical S_a is independent of λ. No uniform claim is made when λ approaches 6β or grows with the mesh.

A rejected shortcut was to use the small Gaussian difference in G5 to delete it in every raw stress product. G15 exposes the problem: an internal Gaussian contraction can multiply an unknown raw stress moment. Deterministic deconvolution or connected insertions give the precise repair. This is a failure record about the method, not an Ising counterexample.

No trace/Weyl identity, longitudinal Ward matching, SCT connecting-shell estimate, pure-power moment premise, non-Gaussianity or full real-mesh uniqueness has been proved here. The next useful auxiliary estimate concerns G30 for all fixed physical probes, rather than another derivation of its Ward identity.

## 7. Verification

The [exact finite Gaussian polynomial check](../check/gaussian_loop_bridge.py) and [its output](../check/gaussian_loop_bridge.json) passed: 256 spin configurations, 4096 normal-product quadratic identities, 4096 potential identities after the legitimate G3 replacement, 15 connected cumulant identities through four external sources, and 64 commutator matrix entries. The matrix geometry is a free 2×2×2 NN cube with one oriented face. Fractions and direct Gaussian moment recursion independently evaluate the coefficients.

For the finite cumulant algebra the check uses an explicitly rational correlated spin mixture and a rational covariance; it does not assert that this calibration is the HS joint Gibbs law for that covariance. The conditional contractions hold for every spin law. The actual Ising identity G3 and its use before conditioning on σ are established analytically above and in the pinned proof. The check supplies no evidence about an unknown critical exponent or Ward amplitude. The complete [independent review](review-gaussian-loop-bridge.md) rebuilt the source factor, contractions, conditionings, normalization and scope without repeating the finite enumeration.

## 8. Pinned sources and read scope

The three unit 3.3.5 manuscripts below were read **in full** at commit 3a3508a4335e81173eb42b3517cce6b2e4fddad2. Their representation and general finite identities retain their attribution; G6–G30 are the present real-loop specialization and quantitative source conversion.

- [auxiliary-field.md](https://github.com/TheorySwampland/ising-model/blob/3a3508a4335e81173eb42b3517cce6b2e4fddad2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/auxiliary-field.md), blob e6262a97d57b0160c67e64d2c2db599939728941. Square completion, specified infinite free-state construction, conditional spin law, locality and field transfer; full proof read.
- [auxiliary-response.md](https://github.com/TheorySwampland/ising-model/blob/3a3508a4335e81173eb42b3517cce6b2e4fddad2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/auxiliary-response.md), blob 89f12c38bd58745a15acf5c9fa99c966620d86cc. General quadratic score, first and second physical responses with Hessian, variance and auxiliary-parameter convention; full proof read. Its non-tightness theorem is not a premise here.
- [auxiliary-ward.md](https://github.com/TheorySwampland/ising-model/blob/3a3508a4335e81173eb42b3517cce6b2e4fddad2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/auxiliary-ward.md), blob 5c8a4255d7e5fb152973034cb8aaacf39489742a. Continuous auxiliary Ward identity, coupling/potential split and discrete chain-rule obstruction; full proof read. Its conditional continuum conclusion is not adopted as established symmetry.

The standard representation was also checked in the primary paper Ostmeyer, Berkowitz, Luu, Petschlies and Pittler, [The Ising Model with Hybrid Monte Carlo](https://juser.fz-juelich.de/record/902160/files/postprint.pdf?version=1), §2, equations (5)–(15). Only the exact transformation and positivity shift supply provenance; simulations provide no critical bound. The needed Gaussian and matrix identities are derived above.

The critical analytic input is the original-state signed-source bound already proved and source-audited in [series-decoration.md](series-decoration.md). The real-loop tensor, trace-free ordinary estimate and finite-cycle collisions retain their batch-02/03 proofs and reviews. No theorem for a different scalar universality class is used.

