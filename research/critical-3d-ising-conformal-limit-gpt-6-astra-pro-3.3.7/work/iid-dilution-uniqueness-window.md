# A quenched uniqueness window for externally iid diluted Ising graphs

2026-10-12 UTC. Unit **Ising 3.3.7**. Authors and mathematical contributors: **root** and **audit_response**. Author version **v2**, with one corrected source description; final independent review and author acceptance pending.

The same six-half-edge construction and separate bond-tangent concavity used in the published Ising 3.3.10 iid **free-variance** comparison also control the **actual plus-boundary magnetization** of an iid induced graph. The boundary factors must remain separate during Jensen. This yields an explicit almost-sure uniqueness interval strictly extending beyond the pure critical inverse temperature whenever the retention probability is fixed below one. The proof below constructs and compares the actual fixed-environment Gibbs states; it does not identify them by a homogeneous one-point criterion.

This is an external iid environment theorem. It neither supplies the distribution of an intrinsic Ising disagreement domain nor proves a positive original plane response. No scaling hypothesis, Gaussian branch, susceptibility asymptotic, non-Gaussian limit or conformal conclusion is used or obtained. The original problem remains **OPEN**.

## 1. Exact model and theorem

Every ambient edge is an **unordered nearest-neighbor edge of \(\mathbb Z^3\)**. Its interaction in the exponent is \(\beta\sigma_x\sigma_y\), with \(0\le\beta<\infty\), unit physical coupling and zero bulk field. Let \(0<\beta_c<\infty\) be the prescribed pure nearest-neighbor critical inverse temperature. We use the equivalent standard convention
\[
 m^+(\beta)=\lim_{\Lambda\uparrow\mathbb Z^3}
       \mu^+_{\Lambda,\beta}(\sigma_0),\qquad
 \beta_c=\inf\{\beta\ge0:m^+(\beta)>0\}.
 \tag{IDU1}
\]
The limit is along finite boxes; cofinal finite volumes give the same value. Translation invariance makes its infinite-volume value the same at any fixed site. In particular \(m^+(\beta)=0\) for every \(\beta<\beta_c\). Only this subcritical fact, not critical continuity or a quantitative decay rate, is used in the new theorem. The normalization and its relation to the zero-positive-field definition are documented in Section 9.

Fix a deterministic set \(D\subset\mathbb Z^3\), with \(D_x=\mathbf1_{\{x\in D\}}\). Its Ising graph has vertex set \(D\) and only ambient edges whose two endpoints belong to \(D\). In a finite ambient box \(\Lambda\), the actual plus boundary pins **retained spins in \(D\setminus\Lambda\)** to plus. For comparison purposes only, add independent fair spins at deleted sites inside \(\Lambda\). Its resulting law on \(\{-1,1\}^{\Lambda}\) is
\[
 \widehat\mu^{D,+}_{\Lambda,\beta}(\sigma)
 =\frac1{Z^{D,+}_{\Lambda,\beta}}
 \exp\!\left\{
 \beta\!\sum_{\substack{\{i,j\}\text{ NN}\ i,j\in\Lambda}}
        D_iD_j\sigma_i\sigma_j
 +\beta\!\sum_{\substack{i\in\Lambda,\ j\notin\Lambda\ i\sim j}}
        D_iD_j\sigma_i\right\}.
 \tag{IDU2}
\]
Every crossing edge is counted once, by its inside endpoint. Summing the fair deleted spins cancels their factors two between numerator and denominator and gives precisely the induced-graph law. In particular, deleted sites inside the box are **not** additional pinned-plus boundary sites. Define
\[
 M^{D,+}_{\Lambda,\beta}(x)
 :=\widehat\mu^{D,+}_{\Lambda,\beta}(\sigma_x),\qquad
 0\le M^{D,+}_{\Lambda,\beta}(x)\le D_x
 \quad(x\in\Lambda).
 \tag{IDU3}
\]
Its zero-extended infinite-volume counterpart is denoted \(M^{D,+}_{\beta}(x)\). When \(x\in D\), it equals the genuine plus-state magnetization on \(D\); when \(x\notin D\), it is zero. Construction and measurability of this limit are proved in Sections 5–6.

Let \(D=D_q\) have independent site retention with fixed \(q\in[0,1]\), sampled independently of the subsequent Ising experiment. Set
\[
 \beta_{\mathrm{eff}}(q,\beta)
 :=\operatorname{atanh}\!\big(q^{1/3}\tanh\beta\big),
 \qquad
 q_0:=(\tanh\beta_c)^3\in(0,1).
 \tag{IDU4}
\]
For every finite \(\beta\), finite box \(\Lambda\), and \(x\in\Lambda\), the first conclusion is
\[
 \boxed{\mathbb E_q M^{D,+}_{\Lambda,\beta}(x)
       \le\mu^+_{\Lambda,\beta_{\mathrm{eff}}(q,\beta)}(\sigma_x).}
 \tag{IDU5}
\]
Both sides are expectations of individually normalized finite Gibbs laws; this is not a comparison of annealed partition functions. Its infinite-volume version is
\[
 \boxed{\mathbb E_q M^{D,+}_{\beta}(x)
       \le m^+\!\big(\beta_{\mathrm{eff}}(q,\beta)\big).}
 \tag{IDU6}
\]

Define the explicit window endpoint by
\[
 \beta_*(q)=
 \begin{cases}
  +\infty,&0\le q\le q_0,\\[2mm]
  \operatorname{atanh}\!\big(q^{-1/3}\tanh\beta_c\big),
       &q_0<q\le1.
 \end{cases}
 \tag{IDU7}
\]
For each **fixed** \(q\), there is a single measurable environment event of probability one on which, **simultaneously for every real finite \(0\le\beta<\beta_*(q)\)**, the zero-field induced-graph specification on \(D_q\) has exactly one Gibbs law. Its canonical free, plus and minus states all coincide. With the convention
\[
 \beta_c(D):=\inf\{\beta\in[0,\infty):
          \mu^+_{D,\beta}\ne\mu^-_{D,\beta}\},
 \qquad\inf\varnothing:=+\infty,
 \tag{IDU8}
\]
this implies
\[
 \boxed{\beta_c(D_q)\ge\beta_*(q)>\beta_c
          \quad\mathbb P_q\text{-a.s.},\qquad 0\le q<1.}
 \tag{IDU9}
\]
Here infinity is allowed. The definition (IDU8) agrees with the onset of nonuniqueness because plus/minus equality is proved equivalent to uniqueness below. No conclusion at a finite endpoint \(\beta=\beta_*(q)\) is included in the stated window. There is no zero-temperature assertion, transition-existence claim, upper bound or claim of optimality. A common event for uncountably many different retention parameters is not asserted.

## 2. Finite correlation inequalities and the tangent variable

We record the finite GKS input with its proof, so that positive boundary fields and repeated physical labels are covered explicitly. On a finite spin set, write
\[
 \nu_K(\sigma)=Z_K^{-1}\exp\!\left(\sum_C K_C\sigma_C\right),
 \qquad K_C\ge0,\qquad \sigma_C=\prod_{i\in C}\sigma_i.
 \tag{IDU10}
\]
Only pair and singleton terms will be needed. Multiple factors with the same support may be kept distinct as parameters. Products with repeated spin labels reduce using \(\sigma_i^2=1\).

Expanding the exponential in nonnegative powers shows
\(\sum_\sigma\sigma_Ae^{\sum_CK_C\sigma_C}\ge0\): each resulting uniform spin sum is zero or positive. Hence \(\nu_K\sigma_A\ge0\). For the covariance, duplicate the spin configuration and set \(\tau_i=\sigma_i\sigma'_i\). The exact identity
\[
 \begin{split}
 Z_K^2\operatorname{Cov}_{\nu_K}(\sigma_A,\sigma_B)
 &=\sum_{\sigma,\sigma'}\sigma_A(\sigma_B-\sigma'_B)
            e^{\sum_CK_C(\sigma_C+\sigma'_C)}\\
 &=\sum_{\tau}(1-\tau_B)
       \sum_\sigma\sigma_A\sigma_B
          e^{\sum_CK_C(1+\tau_C)\sigma_C}\ \ge0
 \end{split}
 \tag{IDU11}
\]
uses the first inequality in the inner sum, since every modified coefficient \(K_C(1+\tau_C)\) is nonnegative. Thus every spin-monomial expectation is increasing in each nonnegative coefficient: its derivative is the corresponding covariance. This proof also covers a constant monomial and coincident or overlapping supports. The classical source and directly read proof are credited in Section 9.

Remove just one pair or singleton factor \(e^{J O}\), with \(O\in\{-1,1\}\), from such a finite model. For \(A=\sigma_x\), use the remaining normalized law \(\nu_0\) and put
\[
 a=\nu_0A,\quad b=\nu_0(AO),\quad r=\nu_0O\ge0,
 \quad d=b-ar\ge0,\quad t=\tanh J.
 \tag{IDU12}
\]
The GKS covariance gives \(d\ge0\), including when the observed site is an endpoint of the selected edge. The normalized expectation as a function of this one tangent is
\[
 F(t)=\frac{a+tb}{1+tr},\qquad
 F'(t)=\frac{d}{(1+tr)^2}\ge0,\qquad
 F''(t)=-\frac{2rd}{(1+tr)^3}\le0.
 \tag{IDU13}
\]
The common \(\cosh J\) cancels only within this same normalized Gibbs ratio; \(1+tr\ge1\) for \(t\ge0\). The assertion is separate concavity in \(t\), not concavity in \(J\) or joint concavity of correlated parameters. Finite \(\beta\) ensures all tangents are strictly below one whenever needed, including \(q=1\).

For finitely many independent tangent coordinates \(0\le T_e\le t_{\max}<1\), apply scalar Jensen to the first coordinate conditional on all the others. Independence makes its conditional mean equal to the deterministic \(\mathbb ET_e\). Repeat for the remaining coordinates. Every intermediate model still has nonnegative finite interactions and fields, so (IDU13) gives
\[
 \mathbb E\,\nu_{(T_e)}(\sigma_x)
       \le\nu_{(\mathbb ET_e)}(\sigma_x).
 \tag{IDU14}
\]
No averaging of unnormalized Gibbs weights or disorder-dependent normalizer has entered this argument.

## 3. The whole-lattice half-edge coupling, including the boundary

For every ordered nearest-neighbor pair \((x,y)\), take independent
\(H_{x,y}\sim\operatorname{Bernoulli}(q^{1/6})\). Define
\[
 D_x=\prod_{y\sim x}H_{x,y},\qquad
 B_{\{x,y\}}=H_{x,y}H_{y,x}.
 \tag{IDU15}
\]
The six half edges belonging to distinct first vertices are disjoint; hence the \(D_x\) are iid Bernoulli \(q\). The two half edges belonging to distinct unordered edges are disjoint; hence the \(B_e\) are iid Bernoulli \(p=q^{1/3}\). These two *fields* need not be independent of each other. Pathwise,
\[
 D_xD_y\le B_{\{x,y\}}\qquad(x\sim y).
 \tag{IDU16}
\]
This construction is performed on the whole lattice before choosing a finite box. An inside or outside boundary vertex still uses all six original slots. Replacing six by the number of neighbors inside the box would change the site law and is not permitted.

For fixed \(\Lambda\), define a bond model on every spin in \(\Lambda\), with internal interaction \(\beta B_e\) and one positive singleton factor \(e^{\beta B_e\sigma_i}\) for each crossing edge \(e=\{i,j\}\), \(i\in\Lambda,j\notin\Lambda\). The outside spins are fixed plus. By (IDU16), every interaction and field factor in (IDU2) is no larger. The finite derivative consequence of (IDU11) gives, for every joint half-edge outcome,
\[
 0\le M^{D,+}_{\Lambda,\beta}(x)
       \le M^{B,+}_{\Lambda,\beta}(x).
 \tag{IDU17}
\]
If \(D_x=0\), the left side is exactly zero because its added spin is independent and fair. Thus no extra retention factor or source renormalization is lost. Averaging this pointwise inequality uses the actual iid site marginal and then the iid bond marginal.

## 4. Separate boundary factors and the finite plus comparison

Index the bond-model parameters by the original internal and crossing edges. Their observables are
\[
 O_e=\begin{cases}
       \sigma_i\sigma_j,&i,j\in\Lambda,\\
       \sigma_i,&i\in\Lambda,\ j\notin\Lambda.
      \end{cases}
 \qquad T_e=B_e\tanh\beta.
 \tag{IDU18}
\]
Several crossing edges at the same inside site have the identical observable \(\sigma_i\), but have **different independent coordinates** \(T_e\). While averaging one coordinate, remove only that factor; every other parallel singleton factor remains part of the nonnegative-field base law \(\nu_0\). This is exactly the scope of (IDU12)–(IDU14).

For each original edge,
\[
 \mathbb ET_e=p\tanh\beta,
 \qquad\operatorname{atanh}(\mathbb ET_e)
       =\beta_{\mathrm{eff}}(q,\beta).
 \tag{IDU19}
\]
Only **after** all coordinates have been replaced by their means may the deterministic parallel boundary factors be combined. Their combined field at \(i\) is then \(\beta_{\mathrm{eff}}\) times the number of ambient crossing edges at \(i\). Together with the internal interactions, this is precisely the homogeneous plus-boundary box law at \(\beta_{\mathrm{eff}}\). Averaging (IDU17) and using (IDU14) therefore proves (IDU5).

In particular, averaging \(\tanh\) of an already combined random boundary field would be a different calculation and is not used. Nor are the outside retained sites replaced by a fresh independently sampled boundary law: their half edges are those of the same whole \(D\) used in (IDU2). Dependence between \(D\) and \(B\) causes no difficulty, since the pathwise first step precedes the independent-coordinate second step.

## 5. Fixed-environment extremal Gibbs states and local comparison

We now fix an arbitrary deterministic \(D\), not assumed connected, translation invariant or percolating. All statements in this section hold for every finite \(\beta\). On a finite retained volume, the single-site heat-bath probability is
\[
 \mathbb P(\sigma_i=+1\mid\sigma_{D\setminus\{i\}})
 =\frac{1+\tanh\!\big(\beta\sum_{j\in D:j\sim i}\sigma_j\big)}2.
 \tag{IDU20}
\]
For boundary spins the prescribed values enter the same sum. This probability is increasing in each neighboring spin. All probabilities lie strictly between zero and one at finite \(\beta\). On a nonempty finite retained volume, updating the same site with the same uniform random number therefore preserves an initial coordinatewise order and any ordered boundary conditions. A random-site heat-bath chain is irreducible, has a self-loop, and has the finite Gibbs law as its stationary law by its conditional-update definition. Its finite-state convergence produces an ordered stationary coupling. The empty retained volume is trivial.

Consequently, for every increasing local observable \(F\) in a finite volume and every actual exterior spin pattern \(\eta\) on \(D\),
\[
 \mu^{D,-}_{\Lambda,\beta}(F)
 \le\mu^{D,\eta}_{\Lambda,\beta}(F)
 \le\mu^{D,+}_{\Lambda,\beta}(F).
 \tag{IDU21}
\]
One can equivalently keep the unused fair spins in all three chains; their update probability is \(1/2\) and they cause no boundary term. Stochastic order here compares boundary spins at fixed couplings. It does not assume the stronger false assertion that arbitrary spin configurations are ordered under increasing zero-field couplings.

If \(\Lambda\subset\Lambda'\), condition the larger plus-volume law on its retained spins in \(\Lambda'\setminus\Lambda\). Its conditional law in \(D\cap\Lambda\) has boundary at most all plus. Averaging (IDU21) gives
\[
 \mu^{D,+}_{\Lambda',\beta}(F)
       \le\mu^{D,+}_{\Lambda,\beta}(F),
 \qquad
 \mu^{D,-}_{\Lambda',\beta}(F)
       \ge\mu^{D,-}_{\Lambda,\beta}(F)
 \tag{IDU22}
\]
for increasing \(F\) whose fixed support is already inside \(\Lambda\). These bounded monotone limits construct the actual extremal states. To spell out the probability-law step, the increasing occupancy monomials
\(n_A=\prod_{x\in A}(1+\sigma_x)/2\), for finite \(A\subset D\), linearly span all cylinder functions. Their limits determine consistent nonnegative finite-dimensional probabilities by taking limits of the corresponding finite probabilities. The countable product extension gives \(\mu^+_{D,\beta}\) and \(\mu^-_{D,\beta}\). Cofinality makes them independent of the chosen box exhaustion. Spin flip maps one to the other.

They satisfy the actual induced-graph DLR equations. Indeed, the finite-volume DLR identity for a fixed retained set \(K\) holds once the box contains \(K\) and its retained nearest neighbors. Its conditional kernel is a bounded function of finitely many neighboring spins. Testing the identity against any cylinder function and passing the already constructed local limits proves the infinite-volume identity; a monotone-class argument gives the full exterior sigma-field version. This uses finite range and finite \(\beta\), and includes disconnected or finite components.

In particular, for every \(x\),
\[
 M^{D,+}_{\Lambda,\beta}(x)\downarrow M^{D,+}_{\beta}(x)
 \quad\text{once }x\in\Lambda,
 \qquad0\le M^{D,+}_{\beta}(x)\le D_x.
 \tag{IDU23}
\]
Every finite quantity is a function of finitely many environment coordinates, including retained exterior neighbors. Its pointwise limit is measurable in \(D\). This pays the measurability and bounded convergence required for (IDU6).

## 6. The exact local TV bound and uniqueness criterion on an arbitrary graph

Use the finite ordered plus/minus stationary coupling just constructed. At a retained site its mismatch probability is
\[
 \mathbb P(\sigma_x^+\ne\sigma_x^-)
 =\frac{\mu^{D,+}_{\Lambda,\beta}\sigma_x
             -\mu^{D,-}_{\Lambda,\beta}\sigma_x}{2}
 =M^{D,+}_{\Lambda,\beta}(x),
 \tag{IDU24}
\]
where the final equality uses zero-field spin flip. Hence, for every finite ambient target \(A\subset\Lambda\),
\[
 \left\|\mu^{D,+}_{\Lambda,\beta}|_{A\cap D}
            -\mu^{D,-}_{\Lambda,\beta}|_{A\cap D}\right\|_{\rm TV}
 \le\sum_{x\in A}M^{D,+}_{\Lambda,\beta}(x).
 \tag{IDU25}
\]
The convention is \(\|P-Q\|_{\rm TV}=\sup_E|P(E)-Q(E)|\). The union bound in a coupling gives exactly the displayed coefficient one. For fixed \(A,D,\beta\), the two finite target laws converge in TV because their state space is finite. Letting the box grow in (IDU25) gives
\[
 \boxed{\left\|\mu^+_{D,\beta}|_{A\cap D}
            -\mu^-_{D,\beta}|_{A\cap D}\right\|_{\rm TV}
 \le\sum_{x\in A}M^{D,+}_{\beta}(x).}
 \tag{IDU26}
\]
The support of the target is fixed before this limit; no growing-target rate is obtained.

If \(M^{D,+}_{\beta}(x)=0\) at **every retained site**, (IDU26) says the two extremal laws agree on every cylinder, hence agree as measures. Conversely their equality and spin flip imply every such magnetization is zero. Finally let \(\nu\) be any Gibbs law for this same fixed-\(D\), zero-field specification. Applying its DLR equation in \(\Lambda\) and then (IDU21) yields
\[
 \mu^{D,-}_{\Lambda,\beta}(F)\le\nu(F)
                \le\mu^{D,+}_{\Lambda,\beta}(F)
 \tag{IDU27}
\]
for increasing cylinder \(F\). Taking the volume limit sandwiches \(\nu\) between the extremal expectations. If the extremal laws coincide, all occupancy-monomial expectations coincide, so \(\nu\) equals their common law. Thus zero magnetization at all retained sites is equivalent to Gibbs uniqueness. The proof uses neither translation invariance of \(D\) nor a reduction to one distinguished root.

The canonical free state exists for this fixed graph as well. Adding initially decoupled vertices and then its missing nonnegative edges increases every fixed even spin-monomial expectation by (IDU11); it is bounded. Odd moments vanish under spin flip. The resulting limits of the finite spin-monomial basis give a consistent probability law. The same finite-range DLR passage applies. Applying the just-proved uniqueness criterion to this Gibbs law gives, in the unique regime,
\[
 \mu^{\mathrm f}_{D,\beta}=\mu^+_{D,\beta}
        =\mu^-_{D,\beta}=\text{the unique Gibbs law on }D.
 \tag{IDU28}
\]
On the empty graph this means its unique probability law on the empty configuration; an added fair-spin representation is only a comparison device. At \(\beta=0\), any retained graph has its unique product of fair spins, which is also covered directly by (IDU20).

## 7. Annealed comparison and one environment for every temperature in the window

For fixed \(q,\beta,x\), pass (IDU5) to an increasing box exhaustion. The left side converges by (IDU23) and bounded convergence; the right side converges to the pure plus state. This proves (IDU6), with the volume limit preceding every subsequent use of the temperature parameter. If \(\beta_{\mathrm{eff}}(q,\beta)<\beta_c\), its right side is zero. Since its left integrand is nonnegative,
\[
 \mathbb P_q\{M^{D,+}_{\beta}(x)=0\}=1.
 \tag{IDU29}
\]
Taking the countable intersection over \(x\in\mathbb Z^3\) and using Section 6 gives uniqueness for this fixed \(\beta\). This step is not obtained by presuming a homogeneous or stationary conditional environment around a retained root.

At fixed \(D,\Lambda\), every internal pair coefficient and every positive boundary coefficient in (IDU2) is nondecreasing in \(\beta\). GKS, not a spin-order comparison of differently coupled configurations, gives monotonicity of \(M^{D,+}_{\Lambda,\beta}(x)\) in \(\beta\). Taking its fixed-environment volume limit preserves that monotonicity. Define the measurable event
\[
 \mathcal E_q=
 \bigcap_{\substack{r\in\mathbb Q\ 0<r<\beta_*(q)}}
 \ \bigcap_{x\in\mathbb Z^3}
        \{D:M^{D,+}_r(x)=0\}.
 \tag{IDU30}
\]
The algebraic equivalence in Section 8 shows that every rational in this intersection has \(\beta_{\mathrm{eff}}<\beta_c\), so \(\mathbb P_q(\mathcal E_q)=1\). On this one event, for any real finite \(0<\beta<\beta_*(q)\), choose a rational \(r\) strictly between \(\beta\) and \(\beta_*(q)\). Then at every site
\[
 0\le M^{D,+}_{\beta}(x)\le M^{D,+}_r(x)=0.
 \tag{IDU31}
\]
The \(\beta=0\) case was already handled. Section 6 now proves simultaneous uniqueness and equality with the canonical free law throughout the claimed real interval. No uncountable intersection of probability-one events was taken.

For completeness, using the fair extension on deleted target sites makes the local TV in (IDU26) a measurable function of \(D\) on a fixed finite state space without changing its value. At any finite \(\beta\), (IDU6) and (IDU26) also imply the exact useful bound
\[
 \mathbb E_q\left\|\mu^+_{D,\beta}|_{A\cap D}
                  -\mu^-_{D,\beta}|_{A\cap D}\right\|_{\rm TV}
 \le |A|\,m^+\!\big(\beta_{\mathrm{eff}}(q,\beta)\big).
 \tag{IDU32}
\]
This is a local comparison with the pure order parameter, not a numerical rate for its approach to zero at a critical endpoint.

## 8. Parameter inversion, threshold cases and the critical shift

For \(q>q_0\), the number \(q^{-1/3}\tanh\beta_c\) is strictly between zero and one. Since \(\operatorname{atanh}\) and \(\tanh\) are strictly increasing,
\[
 \beta_{\mathrm{eff}}(q,\beta)<\beta_c
 \quad\Longleftrightarrow\quad
 \tanh\beta<q^{-1/3}\tanh\beta_c
 \quad\Longleftrightarrow\quad \beta<\beta_*(q).
 \tag{IDU33}
\]
If \(0<q\le q_0\), then for every finite \(\beta\),
\(q^{1/3}\tanh\beta<q^{1/3}\le\tanh\beta_c\); the first strict inequality also applies at \(q=q_0\). For \(q=0\), \(\beta_{\mathrm{eff}}=0\) directly, with no negative power of \(q\) evaluated. Thus \(\beta_*=+\infty\) really covers every finite inverse temperature in these cases. For \(q=1\), both random marginals are the full lattice and \(\beta_*(1)=\beta_c\), so only the ordinary strict subcritical window is asserted here.

For every \(q_0<q<1\),
\[
 \beta_*(q)-\beta_c
 =\operatorname{atanh}\!\big(q^{-1/3}\tanh\beta_c\big)
        -\operatorname{atanh}(\tanh\beta_c)>0.
 \tag{IDU34}
\]
For \(q\le q_0\) the shift lower bound is infinite. Simultaneous uniqueness below \(\beta_*\) proves (IDU9) under the convention (IDU8). In particular, if the nonunique regime is empty then \(\beta_c(D)=+\infty\), not an undefined quantity. The set of parameters where some plus magnetization is positive is upward closed by the fixed-environment monotonicity already proved; combined with Section 6 this is the same transition set used in (IDU8). If desired, its infimum is measurable through countably many rational parameters and sites.

The estimate is a lower bound, not an identification of \(\beta_c(D)\). It does not prove a phase transition for \(q>q_0\), make a percolation-threshold claim, or describe the finite endpoint. For each fixed \(q\), the event \(\mathcal E_q\) applies to that iid measure. Coupling all retention levels by uniforms and proving a simultaneous statement for all \(q\) would require a separate argument; no such argument is silently supplied here.

## 9. Sources, inherited results and actual reading scope

**Published iid predecessor.** Ising 3.3.10 [IID][IID], pinned at commit `ebf4cedc367189b9a986ad778e154d7a9c007c38`, has canonical main blob `615582b90d2eca18aeb209d320f37ee351b6e65c`. For this work, audit_response actually read all **219 LF**, including the native author-acceptance paragraph, through the GitHub plugin in ranges 1–80, 81–150 and 151–219. Its complete **320-LF** [review][IIDR], blob `e85bd4d8aff1e372b6948b4fdc75642c43cfdbd8`, was then actually read in ranges 1–85, 86–165, 166–245 and 246–320. The review binds the pre-adoption mathematical freeze `4e21b937639e5907fb565b0855b86d223612b739`; the canonical main explicitly records the author's complete reading and acceptance of it. That original vote is not a vote for IDU.

IID6–12 already contain the whole six-slot coupling, the actual normalized fractional-linear tangent computation, and independent Jensen. IID2 and its infinite passage concern nonnegative summable **source variances in free states**, in the original stated \(0\le\beta\le\beta_c\) range. Their method is credited, not renamed as a new discovery. Sections 2–4 above prove the finite **magnetization / plus-boundary** extension for every finite \(\beta\), and Sections 5–8 supply the actual quenched DLR and all-real-temperature conclusions. IID's IT/NCO/cardinality/capacity parts were read as part of its whole main and review but are not premises here; their ancestors were not thereby newly read or re-audited. No entire-repository or worldwide priority search is claimed.

**Previously paid induced-domain uniqueness.** Our [IF][IF] was actually reread in full, **159 LF**, at commit `fb22c4ebe822a3ba4c148fbdf56de3b2516a333e`, blob `aa38b75deb4bfb22ef40f08631ab311bac009acb`. Its Section 2 already proves uniqueness at the original \(\beta_c\) on every deterministic induced graph with arbitrary fixed complementary spins, by the finite DSS comparison and pure critical continuity. It expressly credits the inherited IHR result. IDU does not claim that qualitative critical-point fact as new. Its different conclusion is an explicit larger, zero-field temperature window for an externally iid environment. IF/DSS/critical continuity are not needed as mathematical premises of the new strict window proof, and the original IHR/ADS ancestry was not freshly audited merely by rereading IF.

**Finite GKS, including nonnegative nonuniform fields.** Geoffrey R. Grimmett, [*Correlation inequalities for the Potts model*][GR], arXiv:0901.1625v2, was directly read in the original PDF text. The necessary domain was Section 2 (extracted lines 44–128), Section 3 including Theorems 3.5–3.6 (129–202), and their complete proofs in Sections 4–5 (227–380). With two Potts states, \(s=(-1)^\sigma\), Potts parameters \(J^{\rm P}_e=2J^{\rm I}_e\), \(h^{\rm P}_x=2h^{\rm I}_x\) give the usual Ising exponent up to constants. The signs used here thus include arbitrary nonnegative boundary fields and overlapping physical tags. The paper's Potts state count is unrelated to our retention \(q\). Its v2 footer is dated 28 March 2016; its displayed manuscript date is 2 December 2015. No pixel-level PDF inspection or whole-reference-list reading is claimed.

The elementary duplicate-spin proof reproduced in (IDU10)–(IDU11) was also directly checked in Friedli–Velenik, [*Statistical Mechanics of Lattice Systems*, Ising chapter][FV], revised 22 August 2017: general-interaction model, Theorem 3.49 and its complete displayed proof, extracted lines 4922–5176. An attempted direct retrieval of the original Kelly–Sherman article failed; no original-1968-paper reading is claimed. Grimmett is the directly read research-paper source, and FV is the directly read author-book proof source.

**Boundary order, limits and the critical convention.** The necessary FV finite heat-bath construction, stationarity and ordered coupling were directly read at 6196–6344. The finite-volume boundary-order comparison, including free boundary conditions, in Lemma 3.23 (2203–2329), plus-limit construction (2384–2533), and complete homogeneous uniqueness proof (2658–2765) were read as background. The model-specific fixed-\(D\) arguments needed here are separately given in Sections 5–6, including every retained site, finite-target TV, and arbitrary DLR measures; no homogeneous single-root equivalence is substituted for them. FV Proposition 3.29, Remark 3.30, Lemma 3.31 and Definition 3.32 were read in the relevant statement/proof ranges 2788–3059. They identify the standard \(h\downarrow0\) and plus-boundary magnetization conventions and the critical inverse temperature in (IDU1). This is a statement of those actual reading ranges, not a fresh full-chapter or every-ancestor audit.

The Duminil-Copin–Tassion sharpness paper, arXiv:1502.03050, had additionally been read in the immediately preceding source task: its Ising model / Theorem 2.1 / finite-set criterion and the required finite-susceptibility proof portions. Its subcritical susceptibility theorem is **not needed here**; (IDU1)'s zero magnetization below the critical point suffices. The arXiv and IHES author PDF versions had different visible January 2018 dates, so they are not represented as identical bytes. No local PDF byte identity is asserted in this note.

## 10. Relation to the continuing original problem

The original task concerns the undiluted critical free state, a **single fixed** \(c>0\) and \(\Delta_\sigma\in(1/2,1)\), convergence for **all positive real meshes**, a common tempered-field law and every real Schwartz mixed moment, non-Gaussianity, the full scalar OS package including clustering, smooth separated Schwinger functions, unit Riesz two-point normalization, and every finite-image Möbius transformation including SCT. IDU proves none of those missing conclusions and is not a strict refutation of their conjunction.

The theorem gives a rigorously identified window in which an externally sampled iid-deleted graph has only one actual zero-field Gibbs law. It therefore removes a boundary-prescription ambiguity for that specific probe and supplies an explicit lower bound on its possible transition point. The nearby IDF028 candidate studies annealed field collapse in the related external iid experiment; it is a separate manuscript, and no unreviewed IDF statement is used as an input here. The present proof was reconstructed completely for the new boundary and quenched scope.

Actual folded disagreement domains, complete-source-biased clusters, native current environments and correlated obstacles do not have the iid law used in (IDU15). Their doubled couplings or physical boundary modifications also cannot be inserted into the theorem without paying the stated model and distribution. No original conditional-variance fluctuation floor, lost-connection mass, source-capacity amplitude or Gaussian-branch contradiction follows from an external iid critical shift alone. These bridges remain unproved.

Only analytical proofs, original-source reading and document/identity bookkeeping were used. No mathematical program, CAS, simulation or numerical check underlies any assertion. Only the two new IDU author paths were created; previously frozen files, other units and shared files were not changed. This v2 is awaiting the same reviewer's final complete reassessment, not an adoption record.

[IID]: https://github.com/TheorySwampland/ising-model/blob/ebf4cedc367189b9a986ad778e154d7a9c007c38/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/iid-dilution-calibration.md
[IIDR]: https://github.com/TheorySwampland/ising-model/blob/ebf4cedc367189b9a986ad778e154d7a9c007c38/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/msg/batch28-iid-dilution-review.md
[IF]: https://github.com/TheorySwampland/ising-model/blob/fb22c4ebe822a3ba4c148fbdf56de3b2516a333e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/information-flow.md
[GR]: https://arxiv.org/pdf/0901.1625
[FV]: https://www.unige.ch/math/folks/velenik/smbook/Ising_Model.pdf
