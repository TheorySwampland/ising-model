# Independent Gaussian contact from Gibbs cell fluctuation

The [source-response extension](gibbs-residual-response.md) proves conditional prediction and entropy formulas, tilted residual association, and uniform local continuum response. The [FK allocation theorem](gibbs-fk-allocation.md) further separates the innovation into free-cluster signs and additional bond information; it does not prove full FK contact capture.

Written 2026-10-02. Every field tangent of the prescribed critical nearest-neighbor Ising state with covariance \(c\delta_0+C_0(x)\,dx\) admits an independent white-noise summand of strength \(c\). The residual is a genuine random tempered distribution, and its moments are exactly the regular densities in the [contact decomposition](contact-moment-decomposition.md). In particular, the contact-removed moment hierarchy is ordinarily stochastically positive.

The construction conditions on a fine lattice grid and sums the independent centered fluctuations inside its cells. The [reflected current screen](reflected-current-screen.md) makes the sum of the squared cell predictions negligible. The Ising four-point inequality makes their conditional quadratic variation deterministic. These are properties of the actual critical Gibbs state. No FK whole-cluster selection criterion, covariance positivity after subtraction, or positivity of a formal deconvolution is assumed.

The theorem splits a possible contact term; it does not rule that term out, prove non-Gaussianity of the residual, or establish the unique conformal limit in [the complete problem](../input/problem.md).

## Statement and input

Let \(\mu=\mu_{\beta_c}^{\mathrm f}\) be the state in the problem. Along a sequence \(N_j\to\infty\), write

\[
X_j(f)=b_j\sum_{x\in\mathbb Z^3}f(x/N_j)\sigma_x,
\qquad b_j>0,
\tag{1}
\]

and suppose \(X_j\Rightarrow X\) in the strong dual \(\mathcal S'(\mathbb R^3)\). The scale \(N_j\) need not be an integer. For the susceptibility-normalized or fixed-positive-test-normalized tangents of this unit, the [compactness theorem](compactness-route.md) and [arbitrary covariance theorem](arbitrary-tangent-covariance.md) supply convergence of every mixed Schwartz moment and the full covariance measure

\[
C(f,g)=c\int f(x)g(x)\,dx
+\iint f(x)C_0(x-y)g(y)\,dx\,dy,
\qquad c\ge0,\quad C_0\ge0,\quad C_0\in L^1_{\rm loc}.
\tag{2}
\]

The same proof applies to any convergent normalization for which (2) holds and the uniform Schwartz moment bounds below are available. The argument does not use radiality of \(C_0\).

There exist real random tempered distributions \(W_c,Y\), independent of one another, such that

\[
\boxed{
X\ \stackrel{\rm law}=\ W_c+Y,
\qquad
\mathbb E[W_c(f)W_c(g)]=c\int fg,
\qquad W_c\text{ is centered Gaussian}.
}
\tag{3}
\]

The law of \(Y\) is unique. If \(s_n\) denotes the regular moment density from the contact decomposition, with \(s_0=1\) and odd orders zero, then

\[
\boxed{
\mathbb E\prod_{i=1}^nY(f_i)
=\int s_n(x_1,\ldots,x_n)\prod_{i=1}^nf_i(x_i)\,dx_1\cdots dx_n
}
\tag{4}
\]

for every real Schwartz tuple. Thus the covariance kernel \(C_0\) is positive semidefinite as a consequence of the construction.

We use three previously established inputs, with their required strength stated explicitly.

* The [uniform moment and compactness estimate](compactness-route.md#one-test-compactness-criterion) gives a continuous Schwartz seminorm \(p\) and finite constants \(A_m\) such that

    \[
    \sup_j\mathbb E|X_j(f)|^{2m}\le A_m p(f)^{2m}.
    \tag{5}
    \]

    Along a convergent field sequence this estimate follows from tightness of one nonnegative smear, the Ising fourth-moment bound, and lattice stationarity. Finite initial terms can be absorbed into the constants.

* GKS and the four-point pairing inequality give, for all labelled lattice sites, including repetitions,

    \[
    0\le\operatorname{Cov}_\mu(\sigma_x\sigma_y,\sigma_u\sigma_v)
    \le G(x-u)G(y-v)+G(x-v)G(y-u).
    \tag{6}
    \]

    Here \(G(x-y)=\mathbb E_\mu\sigma_x\sigma_y\ge0\). Both inequalities hold first on finite free graphs and pass to the prescribed state. Repeated labels are covered by the lattice pairing bound proved in the compactness note.

* If \(D\) is a finite open lattice cube with its six faces in coordinate vertex planes, \(M=b\sum_{x\in D}h_x\sigma_x\), \(h_x\ge0\), and \(\theta_F\) is reflection through face \(F\), the [reflected screen and critical-state passage](reflected-current-screen.md#critical-state-passage) give

    \[
    \mathbb E_\mu\bigl[\mathbb E_\mu(M\mid\sigma_{D^c})^2\bigr]
    \le2\sum_{F\text{ face of }D}\mathbb E_\mu[M\,\theta_FM].
    \tag{7}
    \]

    The mean of \(M\) is zero. The screen is an averaged estimate under the actual boundary law. It follows from the finite current prediction inequality and a common even-torus exhaustion, using critical uniqueness only in the finite-spin passage. It applies at every fixed lattice scale before any continuum limit.

## Grid and conditional field

Fix \(\varepsilon>0\). For all sufficiently large \(j\), take the even integer

\[
L_{j,\varepsilon}=2\left\lfloor\frac{\varepsilon N_j}{2}\right\rfloor\ge2.
\tag{8}
\]

Evenness makes every cell below an exact translate of the integer-centered cube used in (7); the rounding has no continuum effect. Let

\[
\begin{aligned}
B_{j,\varepsilon}
&=\{x\in\mathbb Z^3:\text{some }x_i\in L_{j,\varepsilon}\mathbb Z\},\\
D_{j,k}
&=\prod_{i=1}^3\{L_{j,\varepsilon}k_i+1,\ldots,L_{j,\varepsilon}(k_i+1)-1\},
\qquad k\in\mathbb Z^3,\\
\mathcal G_{j,\varepsilon}
&=\sigma(\sigma_x:x\in B_{j,\varepsilon}).
\end{aligned}
\tag{9}
\]

Define coefficientwise

\[
\begin{aligned}
Y_{j,\varepsilon}(f)
&=b_j\sum_x f(x/N_j)\mathbb E_\mu[\sigma_x\mid\mathcal G_{j,\varepsilon}],\\
Z_{j,\varepsilon}&=X_j-Y_{j,\varepsilon}.
\end{aligned}
\tag{10}
\]

The coefficients of \(Y_{j,\varepsilon}\) have absolute value at most one. These absolutely convergent lattice sums therefore define actual random tempered distributions for every \(j,\varepsilon\). The same domination allows conditional expectation through the sum, so

\[
Y_{j,\varepsilon}(f)
=\mathbb E_\mu[X_j(f)\mid\mathcal G_{j,\varepsilon}]
\tag{11}
\]

for every Schwartz test. One may choose the coefficient versions simultaneously: on the grid the coefficient is \(\sigma_x\), and within a cell it is the finite-volume Gibbs magnetization with the prescribed neighboring grid spins.

Conditional on \(\mathcal G_{j,\varepsilon}\), the spins in distinct cells are independent. To check this without an assertion about infinite half-spaces, take any finite collection of cells and let \(U\) be their union. Its external vertex boundary lies in the grid. The finite-set DLR conditional law given all spins outside \(U\) is a product of the cell specifications, and those specifications depend only on their grid boundaries. Conditioning once more on \(\mathcal G_{j,\varepsilon}\) proves the product law.

For a real \(f\in C_c^\infty\), set

\[
X_{j,k}(f)=b_j\sum_{x\in D_{j,k}}f(x/N_j)\sigma_x,
\qquad
m_{j,k}(f)=\mathbb E_\mu[X_{j,k}(f)\mid\mathcal G_{j,\varepsilon}].
\tag{12}
\]

Only finitely many terms are nonzero. Grid spins are already measurable, so the exact identity is

\[
Z_{j,\varepsilon}(f)
=\sum_k\bigl(X_{j,k}(f)-m_{j,k}(f)\bigr).
\tag{13}
\]

Each summand is centered, and the summands are conditionally independent. Moreover, finite-cell DLR identifies \(m_{j,k}(f)\) with the predictor from the full exterior of that cell, so (7) applies.

## Cell probe limit

For fixed \(\varepsilon\), the physical cells converge to

\[
Q_k=\varepsilon\bigl(k+(0,1)^3\bigr).
\tag{14}
\]

Choose \(H\in C_c^\infty\), \(H\ge|f|\), and a fixed compact cube \(K\) containing its support in its interior. Put \(h_k=H\mathbf1_{Q_k}\), \(f_k=f\mathbf1_{Q_k}\). The finitely many lattice cells that can meet \(\operatorname{supp}H\) for all large \(j\) lie in a fixed finite index set depending on \(\varepsilon,K\).

Although these probes have cell boundaries, their covariance and fourth-moment limits follow from the established positive moment-measure convergence. The two-point measure in (2) assigns zero mass whenever either coordinate belongs to a coordinate plane: its contact part has a Lebesgue anchor, and its other part has an ordinary locally integrable density. Every Wick product has the same property in each coordinate. The limiting four-point measure is dominated by the sum of these Wick products, and therefore also gives every such boundary zero mass. The same argument works at all orders.

Approximate each indicator by upper and lower continuous cutoffs in shrinking boundary layers. Their limiting moment-measure masses tend to zero. Vague convergence on a fixed compact set then proves convergence for the cell probes, including their moving lattice boundaries. Reflected cell probes are covered as well, since the lattice reflection planes converge to the corresponding continuum faces and the smooth reflected weights converge uniformly away from those boundaries. In particular, touching a reflected cell only along a face creates no contact contribution.

Write

\[
C_j(a,b)=\mathbb E[X_j(a)X_j(b)]
\]

for bounded compact lattice probes as needed, and let \(C\) also denote the bilinear form (2) on bounded compact measurable probes. All fixed-cell covariance sums used below converge to their \(C\) counterparts.

Define

\[
I(r)=\int_{|z|_\infty\le r}C_0(z)\,dz,
\qquad I(r)\longrightarrow0\quad(r\downarrow0).
\tag{15}
\]

For the nonnegative continuum cell probes,

\[
v_\varepsilon:=\max_k C(h_k,h_k)
\le\|H\|_\infty^2\varepsilon^3[c+I(\varepsilon)]
\longrightarrow0.
\tag{16}
\]

The form \(C\) is the covariance of the already existing field, and is positive semidefinite. Thus Cauchy–Schwarz and nonnegativity of the kernel give

\[
\begin{aligned}
\sum_{k,\ell}C(h_k,h_\ell)^2
&\le v_\varepsilon\sum_{k,\ell}C(h_k,h_\ell)
=v_\varepsilon C(H,H),\\
\sum_k C(h_k,h_k)^2
&\le v_\varepsilon C(H,H).
\end{aligned}
\tag{17}
\]

The partition identity \(\sum_kh_k=H\) holds outside the grid planes, which are null for the covariance measure. No positive-semidefinite property of \(C_0\) alone is used here.

## Quadratic variation

Let

\[
T_{j,\varepsilon}(f)=\sum_kX_{j,k}(f)^2,
\qquad q_f=c\int f^2.
\tag{18}
\]

Expanding the covariance of two squared cell sums, taking absolute values of the signed coefficients, and using (6) gives

\[
\left|\operatorname{Cov}(X_{j,k}(f)^2,X_{j,\ell}(f)^2)\right|
\le2C_j(H\mathbf1_{D_{j,k}/N_j},H\mathbf1_{D_{j,\ell}/N_j})^2.
\tag{19}
\]

The notation on the right means evaluation on the indicated lattice cells. Summing, taking \(j\to\infty\) at fixed \(\varepsilon\), and applying (17),

\[
\limsup_j\operatorname{Var}T_{j,\varepsilon}(f)
\le2v_\varepsilon C(H,H)\longrightarrow0.
\tag{20}
\]

Its mean satisfies

\[
\lim_j\mathbb ET_{j,\varepsilon}(f)
=\sum_kC(f_k,f_k).
\tag{21}
\]

The contact terms in (21) sum to \(q_f\). Both points of its regular terms lie in one cell, so their separation is at most \(\varepsilon\) in the sup norm. Hence

\[
\left|\sum_kC(f_k,f_k)-q_f\right|
\le\|f\|_\infty^2|K|I(\varepsilon)\longrightarrow0.
\tag{22}
\]

Together,

\[
\boxed{
\lim_{\varepsilon\downarrow0}\limsup_j
\mathbb E|T_{j,\varepsilon}(f)-q_f|^2=0.
}
\tag{23}
\]

The cell predictions require a separate estimate. For a signed \(f\), let \(m^H_{j,k}\) be the corresponding predictor with envelope \(H\). Monotone coupling of the finite-cell Gibbs laws shows that both \(m^H_{j,k}+m_{j,k}(f)\) and \(m^H_{j,k}-m_{j,k}(f)\) are increasing functions of the boundary spins. Their actual boundary marginal is associated. Both predictors have zero mean by spin-flip symmetry, and therefore

\[
\mathbb E m_{j,k}(f)^2\le\mathbb E(m^H_{j,k})^2.
\tag{24}
\]

This is the signed-envelope argument in the [screen note](reflected-current-screen.md#nonlinear-envelope). Applying (7), and then the fixed-cell probe limit, gives

\[
\limsup_j\sum_k\mathbb E m_{j,k}(f)^2
\le2\sum_k\sum_{F\text{ face of }Q_k}C(h_k,\theta_Fh_k).
\tag{25}
\]

The interiors of \(Q_k\) and its face reflection are disjoint, so every contact term on the right vanishes. For \(x,y\in Q_k\), the reflected separation \(x-\theta_Fy\) has sup norm at most \(2\varepsilon\). Changing the reflected variable has Jacobian one. Bounding the weights by \(\|H\|_\infty\), integrating first over that displacement, and then summing the original \(x\) integrations over the disjoint portions \(Q_k\cap K\), proves

\[
\boxed{
\limsup_j\sum_k\mathbb E m_{j,k}(f)^2
\le12\|H\|_\infty^2|K|I(2\varepsilon)
\longrightarrow0.
}
\tag{26}
\]

Only the sum of the individual squared predictions is small. The variance of their sum need not be small; its limit will carry the regular field.

The conditional variance of (13) is

\[
V_{j,\varepsilon}(f)
=\sum_k\operatorname{Var}(X_{j,k}(f)\mid\mathcal G_{j,\varepsilon})
=\mathbb E[T_{j,\varepsilon}(f)\mid\mathcal G_{j,\varepsilon}]
-\sum_km_{j,k}(f)^2.
\tag{27}
\]

Conditional expectation contracts \(L^1\), and (23) also implies \(L^1\) convergence. Equations (26)–(27) therefore give

\[
\boxed{
\lim_{\varepsilon\downarrow0}\limsup_j
\mathbb E|V_{j,\varepsilon}(f)-q_f|=0.
}
\tag{28}
\]

## Conditional Gaussian limit

Put

\[
\mathcal L_{j,\varepsilon}(f)
=\sum_k\mathbb E\left[
|X_{j,k}(f)-m_{j,k}(f)|^4
\mid\mathcal G_{j,\varepsilon}\right].
\tag{29}
\]

The elementary fourth-power inequality and conditional Jensen give

\[
\mathbb E\mathcal L_{j,\varepsilon}(f)
\le16\sum_k\mathbb EX_{j,k}(f)^4
\le48\sum_kC_j(H\mathbf1_{D_{j,k}/N_j},H\mathbf1_{D_{j,k}/N_j})^2.
\tag{30}
\]

The last step uses the Ising fourth-moment pairing bound and the nonnegative envelope. By (17),

\[
\boxed{
\lim_{\varepsilon\downarrow0}\limsup_j
\mathbb E\mathcal L_{j,\varepsilon}(f)=0.
}
\tag{31}
\]

Here is a quantitative conditional characteristic-function argument. For any finite conditionally independent centered family \(\xi_k\), let

\[
V=\sum_k\mathbb E[\xi_k^2\mid\mathcal G],
\qquad \mathcal L=\sum_k\mathbb E[\xi_k^4\mid\mathcal G].
\]

Taylor expansion to order two and \(|e^{-u}-1+u|\le u^2/2\) for \(u\ge0\) give

\[
\left|
\mathbb E\left[e^{it\sum_k\xi_k}\mid\mathcal G\right]
-e^{-t^2V/2}
\right|
\le\frac{|t|^3}{6}\sqrt{V\mathcal L}
+\frac{t^4}{8}\mathcal L.
\tag{32}
\]

Indeed, telescope the products of the conditional characteristic functions and the individual Gaussian factors; all factors have modulus at most one. The sum of the third absolute moments is at most \(\sqrt{V\mathcal L}\) by Cauchy–Schwarz, and the sum of the squared conditional variances is at most \(\mathcal L\).

For the family in (13), \(\mathbb EV_{j,\varepsilon}(f)\le\mathbb EX_j(f)^2\) by (11) and total variance, so these expectations are uniformly bounded by (5). Apply Cauchy–Schwarz once more to the expectation of \(\sqrt{V\mathcal L}\). Equations (28), (31), and the Lipschitz dependence of \(e^{-t^2v/2}\) on \(v\ge0\) imply

\[
\boxed{
\lim_{\varepsilon\downarrow0}\limsup_j
\left\|
\mathbb E[e^{itZ_{j,\varepsilon}(f)}\mid\mathcal G_{j,\varepsilon}]
-e^{-t^2q_f/2}
\right\|_{L^1(\mu)}=0.
}
\tag{33}
\]

The assertion holds for every real compact smooth \(f\), including every real linear combination of a fixed finite family. It is stable against any uniformly bounded \(\mathcal G_{j,\varepsilon}\)-measurable observable. In particular, that observable may be a characteristic function of any collection of the predicted fields \(Y_{j,\varepsilon}\).

## One sequence of random distributions

The preceding estimates use the order \(j\to\infty\) first, followed by \(\varepsilon\downarrow0\). To obtain a single pair of random distributions, choose a countable rational linear subspace \(\mathscr D\subset C_c^\infty\) dense in the Schwartz topology and enumerate it. Select \(\varepsilon_m\downarrow0\) so that the limiting bounds in (23), (26), and (31) for the first \(m\) probes are at most \(1/m\). Choose increasing thresholds \(J_m\) so that the corresponding finite-\(j\) bounds hold with error at most \(1/m\) for every \(j\ge J_m\), and also

\[
L_{j,\varepsilon_m}\ge m\qquad(j\ge J_m).
\tag{34}
\]

On \(J_m\le j<J_{m+1}\), use the grid with parameter \(\varepsilon_m\), and abbreviate its fields and sigma-field by \(Y_j,Z_j,\mathcal G_j\). The initial finitely many indices are immaterial. Then the lattice cell size tends to infinity, while its physical size tends to zero. Equations (28), (31), and (33) hold as ordinary \(j\to\infty\) limits for each \(f\in\mathscr D\) and each real \(t\).

These fields are jointly tight in \((\mathcal S')^2\). In fact (11), conditional Jensen, and \(Z_j=X_j-Y_j\) give for every \(p\ge1\),

\[
\mathbb E|Y_j(f)|^p\le\mathbb E|X_j(f)|^p,
\qquad
\mathbb E|Z_j(f)|^p\le2^p\mathbb E|X_j(f)|^p.
\tag{35}
\]

Thus both families inherit the uniform continuous Schwartz seminorm estimate (5). The same equicontinuity criterion for characteristic functionals used in the [strong-dual compactness proof](compactness-route.md#one-test-compactness-criterion) gives tightness of each family; product tightness follows. The higher estimates in (35) give uniform integrability for every mixed product of finitely many evaluations of both fields.

Take any joint subsequential limit \((W,Y)\). For \(f,g\in\mathscr D\) and real \(t,s\), the factor \(e^{isY_j(g)}\) is \(\mathcal G_j\)-measurable and has modulus one. Hence (33) implies

\[
\mathbb E e^{itW(f)+isY(g)}
=e^{-t^2c\|f\|_2^2/2}\,\mathbb E e^{isY(g)}.
\tag{36}
\]

The inherited seminorm bounds and density extend this identity to all real Schwartz \(f,g\). A single \(f\) or \(g\) may contain any finite real linear combination of probes. Thus (36) identifies the complete finite-dimensional joint law: \(W\) is white noise of strength \(c\), independent of \(Y\). The pathwise identity \(X_j=Z_j+Y_j\) and continuity of addition show that \(W+Y\) has the original limiting law of \(X\), proving (3).

For uniqueness, the characteristic functional of the residual must be

\[
\boxed{
\chi_Y(f)=\chi_X(f)\exp\left(\frac c2\|f\|_2^2\right).
}
\tag{37}
\]

The Gaussian characteristic functional never vanishes, so every joint limit has this same residual law and the same independent product law. Joint tightness consequently gives convergence of the full constructed sequence \((Z_j,Y_j)\Rightarrow(W_c,Y)\), without another extraction. Positivity of (37) has been proved by the Gibbs construction; it was not inferred by formal division.

## Regular moment and inherited property

The uniform integrability in (35) passes every mixed Schwartz moment of \((Z_j,Y_j)\) to the joint limit. Independence and the Gaussian moment formula expand the moments of \(X=W_c+Y\) as partial Gaussian pair contractions of the moments of \(Y\). Compare this expansion with the exact [contact-moment identity](contact-moment-decomposition.md#setting-and-statement). At degree \(n\), the term containing the unknown \(n\)-th moment of \(Y\) has coefficient one, and every other term uses a lower residual moment. Induction identifies the residual moments with \(s_n\,dx_1\cdots dx_n\), proving (4), first for compact tests and then for Schwartz tests by the uniform multilinear bounds. In particular, for every polynomial \(P\) in real Schwartz evaluations,

\[
L_0(P^*P)=\mathbb E|P(Y)|^2\ge0.
\tag{38}
\]

This supplies the ordinary stochastic positivity left open by contact normal ordering alone. Reflection positivity of the regular hierarchy and its polynomial OS-space isometry to the full hierarchy were already proved in the [normal-order argument](contact-moment-decomposition.md#regular-hierarchy-and-reflection-positivity); (4) now realizes that hierarchy by an actual field law. Translation and every orthogonal symmetry inherited by \(X\) also pass to \(Y\) through (37), since the white covariance is invariant under those transformations.

The residual additionally retains positive association. For any nonnegative compact smooth probe \(f\), the field \(Y_j(f)\) is an increasing function of the grid spins: grid terms are increasing directly, and each finite-cell magnetization is increasing in its boundary condition. The grid marginal is associated. Thus finite vectors of such \(Y_j(f)\) are associated, and weak convergence passes the inequality for bounded increasing continuous functions to \(Y\). The usual clipping and higher-moment approximation give the corresponding polynomial consequences when integrable. This property is not needed to prove (3).

If \(c=0\), (3) reduces to \(Y=X\) in law and the constructed innovation tends to zero. If \(C_0=0\), (4) makes the residual identically zero and the limit is pure white noise, consistently with the existing white-tangent criterion. The mixed case requires no separate hypothesis.

## Scope and review

This theorem concerns already existing field tangents of the exact critical state. It provides a Gaussian contact factor and a positive residual law with the regular hierarchy. The microscopic construction uses conditional Gibbs fluctuations; it neither selects whole FK clusters nor proves the diameter or shape condition in the [FK extraction theorem](fk-gaussian-dust.md). Those geometric conditions remain separate statements, even though they would give another route to the same law decomposition.

The proof does not eliminate a contact coefficient, force a nonzero regular covariance or a negative fourth cumulant, establish a full scaling limit, or identify a pure-power normalization or Möbius covariance. Those remain parts of the original research task.

Four independent readers passed the complete written proof, including the exact even-grid DLR construction, moving cell and reflected-cell probe limits, signed-envelope screen estimate, covariance-of-squares concentration, constants in the conditional Lyapunov and characteristic-function bounds, strong-dual tightness, slow diagonalization, residual-law uniqueness, all Schwartz moments, and inherited association. The covariance used in the concentration bound is the full covariance \(C\); positivity of the residual is a conclusion, and no FK extraction condition is used.
