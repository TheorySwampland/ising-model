# Allocation of Gibbs contact noise between FK signs and bond information

Written 2026-10-02. The [Gibbs contact theorem](gibbs-contact-splitting.md) produces a white-noise innovation by conditioning on a fine lattice grid. In the actual Edwards–Sokal coupling, this innovation has two exact orthogonal parts: signs of FK clusters avoiding the grid, and the extra prediction supplied by FK bonds after grid spins are known. Both parts have a conditional Gaussian limit. Their limiting white-noise intensities may be random, but they add to the deterministic contact intensity.

More precisely, every joint allocation limit has a random measure \(A\) satisfying \(0\le A\le c\,dx\). Conditional on \((A,Y)\), the two parts are independent Gaussian fields with covariance measures \(A\) and \(c\,dx-A\); their sum is white noise independent of \((A,Y)\). The allocation law is stationary, so \(\mathbb EA=\alpha\,dx\) for a deterministic \(\alpha\in[0,c]\). This does not make \(A\) deterministic or prove \(\alpha>0\).

Thus failure of this grid construction to extract the full contact using whole FK clusters has a precise alternative: a surviving Gaussian contribution from the additional bond information. Neither vanishing of that contribution nor the separate [whole-cluster shape criterion](fk-gaussian-dust.md) is proved here.

## Setting and grid estimate

Use the prescribed critical free nearest-neighbor Ising state and its free Edwards–Sokal coupling \((\sigma,\omega)\). Along a field-convergent sequence, write

\[
X_j(f)=b_j\sum_{x\in\mathbb Z^3}f(x/N_j)\sigma_x
\ \Rightarrow\ X,
\qquad
\operatorname{Cov}X=c\delta_0+C_0(x)\,dx.
\tag{1}
\]

The normalization and uniform Schwartz moment assumptions are those of the Gibbs contact theorem. In particular they include susceptibility normalization and normalization by a fixed positive test. Critical uniqueness and finiteness of FK clusters are used with the conventions recorded in [FK boundary prediction](fk-boundary-prediction.md).

Choose the deterministic even grid spacings from the Gibbs proof, slowing their diagonal choice if necessary:

\[
L_j\longrightarrow\infty,
\qquad \ell_j=L_j/N_j\longrightarrow0,
\qquad
B_j=\{x:\text{some }x_i\in L_j\mathbb Z\}.
\tag{2}
\]

Let \(D_{j,k}\) be its open lattice cells and \(\mathcal G_j=\sigma(\sigma_x:x\in B_j)\). Put

\[
Y_j=\mathbb E[X_j\mid\mathcal G_j],
\qquad Z_j=X_j-Y_j,
\qquad
X_{j,k}(f)=b_j\sum_{x\in D_{j,k}}f(x/N_j)\sigma_x.
\tag{3}
\]

All field-valued conditional expectations in this note are defined coefficientwise, as in the Gibbs proof. Their lattice coefficients are bounded, so they are actual random tempered distributions.

For compact smooth probes, that proof supplies

\[
\begin{aligned}
\mathcal V_j(f)&:=\operatorname{Var}(Z_j(f)\mid\mathcal G_j),
&\mathbb E|\mathcal V_j(f)-c\|f\|_2^2|&\longrightarrow0,\\
\Gamma_j(H)&:=\sum_k\bigl(\mathbb EX_{j,k}(H)^2\bigr)^2,
&\Gamma_j(H)&\longrightarrow0\qquad(H\ge0).
\end{aligned}
\tag{4}
\]

The second assertion follows from the fixed-cell covariance limits and the maximum-cell-variance estimate in equations (16)–(17) of that proof. To include it in a single diagonal, impose it for a countable family of smooth nonnegative cutoffs majorizing one on successively larger compact cubes. Every compact probe is dominated by a constant times one of those cutoffs. The first assertion and the stable Gaussian limit extend from the countable dense probe family by the uniform Schwartz seminorm bounds. Thus no new lattice estimate is required by (4).

In particular,

\[
(Z_j,Y_j)\Rightarrow(W_c,Y),
\qquad W_c\text{ is white noise of intensity }c,
\qquad W_c\perp Y.
\tag{5}
\]

The residual law \(Y\) is the unique regular law in the Gibbs theorem.

## Exact Edwards–Sokal decomposition

For an FK cluster \(C\), let

\[
\mu_{j,C}=b_j\sum_{x\in C}\delta_{x/N_j},
\]

and let \(\varepsilon_C\) be its spin sign. Call a cluster free of the grid when \(C\cap B_j=\varnothing\). Nearest-neighbor connectivity then puts it entirely inside one cell. Define

\[
\begin{aligned}
U_j(f)&=\sum_{C:\,C\cap B_j=\varnothing}\varepsilon_C\mu_{j,C}(f),\\
\mathcal F_j&=\sigma(\omega,\sigma_x:x\in B_j),\\
T_j(f)&=\mathbb E[X_j(f)\mid\mathcal F_j]
=\sum_{C:\,C\cap B_j\ne\varnothing}\varepsilon_C\mu_{j,C}(f),\\
V_j&=T_j-Y_j.
\end{aligned}
\tag{6}
\]

The signs of all clusters meeting the grid are fixed by \(\mathcal F_j\); signs of the remaining clusters are still independent and fair. Consequently

\[
\boxed{\quad Z_j=U_j+V_j.\quad}
\tag{7}
\]

This is an exact decomposition, not a continuum identification. Also \(\mathbb E[U_j\mid\mathcal F_j]=0\), \(V_j\) is \(\mathcal F_j\)-measurable, and \(\mathbb E[V_j\mid\mathcal G_j]=0\). The two terms are orthogonal in \(L^2\), including conditionally on \(\mathcal G_j\).

The relevant bond independence is local. Given grid spins, the spins in any finite collection of cells are independent by finite-set DLR. Given the spins, Edwards–Sokal bonds are independent, with an edge open with probability \(1-e^{-2\beta_c}\) when its endpoints agree and closed otherwise. Assign every edge with an endpoint in a cell to that cell; no edge has endpoints in two different cells. The resulting decorated cells are independent conditional on \(\mathcal G_j\). Edges with both endpoints in the grid do not affect whether a cell component reaches the grid.

In particular, the local variable

\[
T_{j,k}(f)=\mathbb E[X_{j,k}(f)\mid\mathcal F_j]
\tag{8}
\]

depends only on its decorated cell and the neighboring grid spins. It is the mass of the cell components reaching the grid, with their fixed boundary signs. A global cluster may visit several cells, but determining its sign in this expression requires only the grid contact in the current cell. Thus the \(T_{j,k}\), and the local free-cluster covariance measures below, are independent across cells conditional on \(\mathcal G_j\).

## Conditional covariance of free cluster signs

Define the positive random pair measures

\[
\begin{aligned}
\mathsf Q_j^{\rm f}&=\sum_{C:\,C\cap B_j=\varnothing}\mu_{j,C}^{\otimes2}
=\sum_k\mathsf Q_{j,k}^{\rm f},\\
\mathsf A_j&=\mathbb E[\mathsf Q_j^{\rm f}\mid\mathcal G_j].
\end{aligned}
\tag{9}
\]

Both measures are supported on pairs at sup-norm distance at most \(\ell_j\). Conditional expectation in the second line is coefficientwise, so it defines a positive locally finite measure. Write \(\mathsf A_j(f,g)=\mathsf A_j(f\otimes g)\), and similarly for \(\mathsf Q_j^{\rm f}\).

For a compact nonnegative \(H\), conditional sign averaging gives

\[
\mathsf Q_{j,k}^{\rm f}(H,H)
\le\mathbb E[X_{j,k}(H)^2\mid\mathcal F_j].
\]

Indeed the latter quantity is the free-cluster variance plus \(T_{j,k}(H)^2\). Jensen and the zero-field Ising fourth-moment bound therefore give

\[
\mathbb E\bigl[\mathsf Q_{j,k}^{\rm f}(H,H)^2\bigr]
\le\mathbb EX_{j,k}(H)^4
\le3\bigl(\mathbb EX_{j,k}(H)^2\bigr)^2.
\tag{10}
\]

If \(|f|,|g|\le H\), the positive cluster measures imply
\(|\mathsf Q_{j,k}^{\rm f}(f,g)|\le\mathsf Q_{j,k}^{\rm f}(H,H)\). Conditional decorated-cell independence and (10) yield

\[
\boxed{
\mathbb E\left|\mathsf Q_j^{\rm f}(f,g)-\mathsf A_j(f,g)\right|^2
\le3\Gamma_j(H)\longrightarrow0.
}
\tag{11}
\]

The total free-cluster fourth mass also satisfies

\[
\begin{aligned}
R_j^{\rm f}(H)
&:=\sum_{C:\,C\cap B_j=\varnothing}\mu_{j,C}(H)^4
\le\sum_k\mathsf Q_{j,k}^{\rm f}(H,H)^2,\\
\mathbb ER_j^{\rm f}(H)&\le3\Gamma_j(H)\longrightarrow0.
\end{aligned}
\tag{12}
\]

No assertion that this selected spin system is itself an Ising model is used in either estimate.

The conditional law of total variance in the nested sigma-fields \(\mathcal G_j\subset\mathcal F_j\) gives, for every real compact probe,

\[
\begin{aligned}
\mathcal B_j(f)&:=\operatorname{Var}(V_j(f)\mid\mathcal G_j),\\
\mathcal V_j(f)&=\mathsf A_j(f,f)+\mathcal B_j(f),
\qquad
0\le\mathsf A_j(f,f)\le\mathcal V_j(f).
\end{aligned}
\tag{13}
\]

The inequality is one of quadratic forms. No entrywise comparison with an arbitrary-field Ising covariance is asserted.

## A bounded random contact intensity

The laws of \(\mathsf A_j\) and \(\mathsf Q_j^{\rm f}\) are tight as positive Radon measures in the vague topology, jointly with the fields considered below. For a compact spatial set \(K\), choose a compact nonnegative \(H\ge1\) on \(K\). The full FK conditional covariance \(\mathsf Q_j=\sum_C\mu_{j,C}^{\otimes2}\) satisfies \(\mathsf Q_j^{\rm f}\le\mathsf Q_j\) as positive measures. For every integer \(m\ge1\), conditional Jensen gives

\[
\begin{aligned}
\mathbb E\mathsf Q_j^{\rm f}(K\times K)^m
&\le\mathbb E\mathsf Q_j(H,H)^m
\le\mathbb E|X_j(H)|^{2m},\\
\mathbb E\mathsf A_j(K\times K)^m
&\le\mathbb E\mathsf Q_j^{\rm f}(H,H)^m.
\end{aligned}
\tag{14}
\]

The right sides are uniformly bounded. A compact exhaustion gives the asserted random-measure tightness and uniform integrability of every local mass power.

In a joint subsequential limit, (11), polarization, and a countable dense family of compact product tests identify the limits of \(\mathsf Q_j^{\rm f}\) and \(\mathsf A_j\). Product-test approximation is justified by the local mass bounds in (14). Shrinking support in (9) puts their common limit on the diagonal. Identify it with a positive spatial measure \(A\):

\[
\mathsf A(dx,dy)=A(dx)\delta_x(dy).
\tag{15}
\]

Passing (13) along a countable dense compact-test family and using (4) gives, on one event of probability one,

\[
A(f^2)\le c\int f^2
\quad\text{for every }f\in C_c^\infty.
\]

Local finiteness and approximation of square roots extend this inequality to nonnegative compact continuous tests. Therefore

\[
\boxed{\qquad 0\le A\le c\,dx\quad\text{almost surely}.\qquad}
\tag{16}
\]

Equivalently, \(A(dx)=a(x)\,dx\) for a random density with \(0\le a(x)\le c\) almost everywhere. This deduction uses the conditional variance bound, not positivity of the full FK covariance after contact subtraction.

## Joint conditional Gaussian limit

For any finite conditionally independent centered family \(\xi_i\), the elementary characteristic-function estimate from the Gibbs proof is

\[
\left|\mathbb E\left[e^{it\sum_i\xi_i}\mid\mathcal H\right]
-e^{-t^2V/2}\right|
\le\frac{|t|^3}{6}\sqrt{V\mathcal L}
+\frac{t^4}{8}\mathcal L,
\tag{17}
\]

where \(V=\sum_i\mathbb E[\xi_i^2\mid\mathcal H]\) and \(\mathcal L=\sum_i\mathbb E[\xi_i^4\mid\mathcal H]\). Taylor expansion, telescoping products with factors of modulus at most one, and Cauchy–Schwarz prove this bound.

First apply (17) to the free cluster signs, conditioning on \(\mathcal F_j\). Their variance is \(\mathsf Q_j^{\rm f}(f,f)\), and their fourth sum is bounded by (12) for an envelope \(H\). These variances have uniformly bounded expectations. Equations (11)–(12), followed by Cauchy–Schwarz, therefore prove

\[
\left\|\mathbb E[e^{itU_j(f)}\mid\mathcal F_j]
-e^{-t^2\mathsf A_j(f,f)/2}\right\|_1\longrightarrow0.
\tag{18}
\]

Next write

\[
V_j(f)=\sum_k\left(T_{j,k}(f)
-\mathbb E[X_{j,k}(f)\mid\mathcal G_j]\right).
\]

The summands are centered and independent conditional on \(\mathcal G_j\). Since both conditional expectations contract the fourth norm,

\[
\sum_k\mathbb E\left|T_{j,k}(f)
-\mathbb E[X_{j,k}(f)\mid\mathcal G_j]\right|^4
\le16\sum_k\mathbb EX_{j,k}(f)^4
\le48\Gamma_j(H)\longrightarrow0.
\tag{19}
\]

Their conditional variance is \(\mathcal B_j(f)\) from (13), whose expectation is uniformly bounded. Another application of (17) gives

\[
\left\|\mathbb E[e^{isV_j(g)}\mid\mathcal G_j]
-e^{-s^2\mathcal B_j(g)/2}\right\|_1\longrightarrow0.
\tag{20}
\]

For every \(\mathcal G_j\)-measurable \(H_j\) with \(|H_j|\le1\), the multiplier \(H_je^{isV_j(g)}\) is \(\mathcal F_j\)-measurable. Applying (18), then (20), proves the stable joint estimate

\[
\boxed{
\mathbb E\left[H_je^{itU_j(f)+isV_j(g)}\right]
-\mathbb E\left[H_j
e^{-t^2\mathsf A_j(f,f)/2-s^2\mathcal B_j(g)/2}\right]
\longrightarrow0.
}
\tag{21}
\]

The two finite-scale variances in this formula are nonnegative. In particular, no exponential of \(-[c\|g\|_2^2-\mathsf A_j(g,g)]/2\) is used before taking the limit.

All four fields are tight in the strong dual \(\mathcal S'\). For \(p\ge1\), conditional Jensen gives

\[
\mathbb E|T_j(f)|^p,\ \mathbb E|Y_j(f)|^p
\le\mathbb E|X_j(f)|^p,
\qquad
\mathbb E|V_j(f)|^p\le2^p\mathbb E|X_j(f)|^p.
\tag{22}
\]

The same bound with coefficient one holds for \(U_j\). Given FK geometry, average over the signs of the clusters meeting the grid while retaining the other signs; this conditional expectation sends \(X_j(f)\) to \(U_j(f)\). The common Schwartz seminorm bounds therefore give joint strong-dual tightness and uniform integrability of every mixed polynomial evaluation, exactly as in the Gibbs proof.

Take a joint limit \((A,U,V,Y)\), including the pair measures through (15). Choose in (21) bounded continuous functions of finitely many evaluations of \(\mathsf A_j,Y_j\). Equations (4) and (13) identify the limiting variance of \(V_j(g)\) as \(c\|g\|_2^2-A(g^2)\). The resulting conditional characteristic function is

\[
\boxed{
\mathbb E[e^{itU(f)+isV(g)}\mid A,Y]
=\exp\left[-\frac{t^2}{2}A(f^2)
-\frac{s^2}{2}\bigl(c\|g\|_2^2-A(g^2)\bigr)\right].
}
\tag{23}
\]

Finite real linear combinations of probes give the joint vector statement. Uniform seminorm bounds and \(A\le c\,dx\) extend it from compact probes to all real Schwartz probes. A monotone-class argument extends the conditioning tests to the sigma-field generated by \((A,Y)\).

Thus, conditional on \((A,Y)\), \(U\) and \(V\) are independent centered Gaussian random distributions with respective covariances

\[
\operatorname{Cov}(U(f),U(g)\mid A,Y)=A(fg),
\qquad
\operatorname{Cov}(V(f),V(g)\mid A,Y)=c\int fg-A(fg).
\tag{24}
\]

Taking the same probe in both factors of (23) shows that \(U+V\) is white noise of intensity \(c\), independent of \((A,Y)\). Its sum with \(Y\) has the original law of \(X\). The stable prelimit formula (21) also allows any additional bounded grid-measurable observable to be retained in this conclusion.

## Stationarity and the unresolved allocation

For each \(j\), the grid and the construction are invariant under lattice translations in \(L_j\mathbb Z^3\), as well as coordinate permutations and sign reversals. For any fixed continuum translation \(z\), choose such lattice translations \(z_j\) with \(z_j/N_j\to z\); this is possible because \(L_j/N_j\to0\). Translation is continuous for vague measures and for Schwartz evaluations. Joint tightness therefore passes these symmetries to every allocation limit. In particular \(A\) is stationary and

\[
\boxed{\qquad \mathbb EA=\alpha\,dx,
\qquad 0\le\alpha\le c.\qquad}
\tag{25}
\]

The coefficient \(\alpha\) is deterministic for the chosen subsequential allocation law. Neither uniqueness across allocation subsequences nor determinism of the random measure \(A\) follows. Ergodicity of the original lattice state is not being passed through a family of changing, growing observables.

For every real Schwartz \(f\), moment convergence and (24) give

\[
\mathbb EU(f)^2=\alpha\|f\|_2^2,
\qquad
\mathbb EV(f)^2=(c-\alpha)\|f\|_2^2.
\tag{26}
\]

The individual fields need not be Gaussian after averaging over \(A\). Their fourth cumulants and a mixed squared covariance make this distinction explicit:

\[
\begin{aligned}
\kappa_4(U(f))&=3\operatorname{Var}(A(f^2)),\\
\kappa_4(V(f))&=3\operatorname{Var}(A(f^2)),\\
\operatorname{Cov}(U(f)^2,V(f)^2)&=-\operatorname{Var}(A(f^2)).
\end{aligned}
\tag{27}
\]

These terms cancel in the fourth cumulant of the Gaussian sum. Whole-cluster selection does not preserve the Ising fourth-cumulant sign, so no contradiction is obtained from the nonnegative first two quantities.

The following conditions are equivalent for an allocation limit:

\[
\alpha=c
\quad\Longleftrightarrow\quad A=c\,dx\ \text{almost surely}
\quad\Longleftrightarrow\quad V=0\ \text{almost surely}.
\tag{28}
\]

The first equivalence uses the nonnegative measure \(c\,dx-A\) and its zero expectation; the second follows from (24). Under these conditions, \(U\) is deterministic-intensity white noise, and (18) gives its stable limit given the whole FK geometry and grid signs. The corresponding whole-cluster selection captures the complete contact covariance. Because every selected cluster lies in a shrinking cell, this is a particular geometric extraction, stronger than an unspecified abstract law decomposition.

Without (28), formula (26) identifies the surviving extra-information variance exactly:

\[
\lim_j\mathbb E\operatorname{Var}
\left(\mathbb E[X_j(f)\mid\mathcal F_j]\mid\mathcal G_j\right)
=(c-\alpha)\|f\|_2^2
\tag{29}
\]

along the allocation subsequence. Revealing the FK bonds after the grid spins can therefore retain contact-scale information even though the total Gibbs innovation is independent white noise in the limit. The proof describes that possibility; it does not establish that it occurs.

## A removable part of the FK conditional covariance

The random intensity has a pathwise covariance meaning. Jointly extract the full FK conditional-covariance measure \(\mathsf Q_j=\sum_C\mu_{j,C}^{\otimes2}\); its tightness and local moment bounds are given in [the FK covariance theorem](fk-contact-splitting.md#deterministic-contact-in-the-conditional-covariance). Write \(\mathsf Q\) for this additional limit. At every lattice scale,

\[
\mathsf Q_j-\mathsf Q_j^{\rm f}
=\sum_{C:\,C\cap B_j\ne\varnothing}\mu_{j,C}^{\otimes2}
\]

is both a nonnegative measure and a positive-semidefinite covariance form. These properties pass to the joint limit against a countable dense family of compact tests. Since the limit of \(\mathsf Q_j^{\rm f}\) is (15),

\[
\boxed{
\mathsf Q-A(dx)\delta_x(dy)\ \succeq\ 0
\quad\text{as a quadratic form, almost surely}.
}
\tag{30}
\]

The FK theorem gives \(\mathsf Q|_{\{x=y\}}=c\,dx\delta_x(dy)\). Restricting the already obtained difference measure to the diagonal therefore gives

\[
\left.\bigl(\mathsf Q-A(dx)\delta_x(dy)\bigr)\right|_{\{x=y\}}
=(c\,dx-A(dx))\delta_x(dy).
\tag{31}
\]

Thus the contact intensity assigned to free cluster signs can be removed pathwise from the actual FK conditional covariance. The unallocated intensity remains in the covariance of the clusters meeting the grid. Equation (30) becomes subtraction of the entire \(c\delta\) only if (28) holds; the proof does not establish that condition or rule out \(A=0\).

The Gaussian kernel for \(U\) remains valid with this extra conditioning. Equation (18) can be multiplied by any uniformly bounded \(\mathcal F_j\)-measurable observable. Since \(Y_j,V_j,\mathsf A_j,\mathsf Q_j\) are all measurable there, in the enlarged joint limit the conditional law of \(U\) given \((A,Y,V,\mathsf Q)\) is Gaussian with covariance \(A\). The same statement holds for any additional jointly retained bounded observables of the FK geometry and grid spins. This uses the finite-scale conditioning fields and does not posit a limiting sigma-field containing every geometric event.

## Scope and review

This theorem uses the actual nearest-neighbor Gibbs specification and Edwards–Sokal bond sampling. The grid-spin conditioning makes decorated cells independent, which is the additional mechanism beyond abstract signed-partition identities. It yields a bounded random allocation of the Gibbs contact factor and the exact criterion (28) for full contact capture by this selection.

It proves neither \(\alpha>0\) nor \(\alpha=c\), neither determinism of \(A\) nor uniqueness of its law, and no positive-semidefinite conclusion after subtracting the entire \(c\delta\) from the FK conditional covariance. The partial subtraction (30) is an unconditional joint-limit statement. The proof does not establish the general whole-cluster shape criterion, exclude contact or a Gaussian endpoint, or resolve the original scaling-limit problem. The remaining concrete estimate in this construction is the vanishing of (29).

Two independent readers passed the complete written proof, including decorated-cell locality despite global grid-attached clusters, conditional covariance concentration, the diagonal and quadratic-form bounds, nonnegative finite-scale variances in the stable characteristic-function argument, strong-dual tightness, stationarity without a transferred ergodicity claim, fourth-cumulant cancellation, and the equivalences in (28). A separate endpoint audit agreed. Both readers also checked the partial covariance subtraction (30)–(31), including restriction to the diagonal only after obtaining the joint measure limit. No positive lower bound on \(\alpha\), deterministic-allocation assertion, or full-contact FK extraction was inferred.
