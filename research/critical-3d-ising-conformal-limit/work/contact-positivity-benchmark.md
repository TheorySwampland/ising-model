# A one-dimensional benchmark for contact subtraction

Written 2026-10-02. Gaussian contact contraction does not, by itself, identify an independent Gaussian component of a random field. This note constructs a stationary, reflection-positive random distribution on the line whose contact-subtracted moment functional has a negative polynomial square. Its regular moments are nonnegative, have exponential covariance decay, and satisfy the recursive upper pairing bound. **The basic example fails the lower Griffiths inequality.**

The later [Gibbs cell theorem](gibbs-contact-splitting.md) proves ordinary positivity of the regular hierarchy for every tangent of the specified three-dimensional critical model. It uses the exact Gibbs cell structure and reflected-current screening, which these comparison fields do not supply. The counterexamples below retain their stated auxiliary scope.

A separate constant-mixture extension restores every moment Griffiths lower bound and the numerical four-point current bound. That extension still has a negative regular polynomial square, but **its covariance does not decay and it fails polynomial clustering**. Neither construction is three-dimensional, an exact critical Ising tangent, or a counterexample to the research problem. Association for arbitrary increasing observables is not established for either construction.

The distinction addressed here is the one retained in [the contact decomposition](contact-moment-decomposition.md#regular-hierarchy-and-reflection-positivity): positivity of the full field and reflection positivity of the regular hierarchy do not automatically give ordinary positivity of that hierarchy.

## Matrix construction

Let \(\mathcal H=M_2(\mathbb C)\), with Hilbert–Schmidt inner product \(\langle R,S\rangle=\operatorname{Tr}(R^*S)\), and put

\[
Z=\begin{pmatrix}1&0\\0&-1\end{pmatrix},
\qquad
J=\begin{pmatrix}0&1\\1&0\end{pmatrix},
\qquad
V=\frac{J+Z}{\sqrt2},
\qquad
\Omega=\frac I{\sqrt2}.
\tag{1}
\]

For a selfadjoint involution \(W\), define

\[
D_W(R)=WRW-R,
\qquad
\mathcal L=D_Z+D_V,
\qquad
\mathcal A(R)=\frac12(ZR+RZ).
\tag{2}
\]

These superoperators are Hilbert–Schmidt selfadjoint. Each \(D_W\le0\), and

\[
e^{uD_W}
=\frac{1+e^{-2u}}2\operatorname{Id}
+\frac{1-e^{-2u}}2(R\mapsto WRW),
\qquad u\ge0.
\tag{3}
\]

Thus \(e^{uD_W}\) is a convex combination of two conjugations: it preserves positive matrices, is completely positive, is unital, and preserves trace. Also \(\mathcal L\Omega=0\), \(\|\Omega\|=1\), and \(\|\mathcal A\|=1\).

On the ordered basis \((J,Z)\), the matrix of \(\mathcal L\) is

\[
\begin{pmatrix}-3&1\\1&-1\end{pmatrix}.
\tag{4}
\]

The remaining traceless Pauli matrix has eigenvalue \(-4\). Consequently \(0\) is a simple eigenvalue with eigenvector \(\Omega\); the other eigenvalues are \(-4\) and \(-2\pm\sqrt2\).

## Positive discrete law

For a time step \(h>0\), let \(\gamma_{h/4}\) be the centered Gaussian probability measure of variance \(h/4\). For a real increment \(x\), set

\[
M_h(x)=e^{2xZ-hI},
\qquad
K_{h,x}
=e^{hD_V/2}\circ\bigl(R\mapsto M_h(x)R M_h(x)\bigr)
\circ e^{hD_V/2}.
\tag{5}
\]

Every \(K_{h,x}\) is completely positive and Hilbert–Schmidt selfadjoint. The middle map is selfadjoint because \(M_h(x)\) is selfadjoint, and the equal outer factors preserve this property.

Gaussian integration gives the exact identity

\[
\int e^{fx}K_{h,x}\,d\gamma_{h/4}(x)
=e^{hf^2/8}
e^{hD_V/2}e^{h(D_Z+f\mathcal A)}e^{hD_V/2},
\qquad f\in\mathbb C.
\tag{6}
\]

For completeness, let \(Z_L(R)=ZR\) and \(Z_R(R)=RZ\). These commute and square to the identity. Before applying the outer factors in (5), the Gaussian integral is

\[
\exp\left[-2h\operatorname{Id}
+\frac h8\bigl(2Z_L+2Z_R+f\operatorname{Id}\bigr)^2\right]
=e^{hf^2/8}e^{h(D_Z+f\mathcal A)}.
\tag{7}
\]

At \(f=0\), the averaged map

\[
T_h:=\int K_{h,x}\,d\gamma_{h/4}(x)
=e^{hD_V/2}e^{hD_Z}e^{hD_V/2}
\tag{8}
\]

is unital and trace preserving. Hence

\[
d\mathbb P_h(x_1,\ldots,x_N)
=\operatorname{Tr}\!\left[K_{h,x_N}\cdots K_{h,x_1}(I/2)\right]
\prod_{j=1}^N d\gamma_{h/4}(x_j)
\tag{9}
\]

is a nonnegative normalized probability measure. Integrating the last increment uses trace preservation; integrating the first uses \(T_h(I/2)=I/2\). This proves consistency on finite intervals and yields a two-sided stationary increment sequence on \(h\mathbb Z\). Nonconsecutive marginals are obtained by inserting powers of \(T_h\) in the gaps.

The same construction proves reflection positivity at a reflection between two adjacent increments. Indeed, the density in (9) is \(\langle\Omega,K_{h,x_N}\cdots K_{h,x_1}\Omega\rangle\). Reflecting a half-chain reverses its product, which takes its Hilbert-space adjoint. For a complex function \(F\) of finitely many increments on one side, integration of \(\overline{F(\theta x)}F(x)\) is therefore the squared norm of the corresponding half-chain vector. Arbitrary gaps cause no difficulty because \(T_h\) is also selfadjoint.

## Continuous random distribution

Sample compact smooth tests at the increment midpoints \(t_k=(k+1/2)h\), and define

\[
X_h(f)=\sum_k f(t_k)x_k.
\tag{10}
\]

Let \([a,b]\) contain the support of \(f\), and write

\[
U_f(b,a)
=\mathcal T\exp\!\left[\int_a^b
\bigl(\mathcal L+f(t)\mathcal A\bigr)\,dt\right].
\tag{11}
\]

The exact identity (6), finite-dimensional product convergence, and Riemann-sum convergence give

\[
\mathcal M(f)
:={\lim}_{h\downarrow0}\mathbb E_h e^{X_h(f)}
=\exp\!\left(\frac18\int f(t)^2dt\right)
\langle\Omega,U_f(b,a)\Omega\rangle.
\tag{12}
\]

Padding the interval changes nothing because \(\mathcal L\Omega=0\). The convergence holds locally uniformly when \(f\) varies over the complex span of a fixed finite list of tests. For example, the matrix bound

\[
\|U_f(b,a)\|
\le \exp\!\left(\int_a^b|f(t)|dt\right)
\tag{13}
\]

and its discrete analogue give the explicit uniform bound

\[
\left|\mathbb E_h e^{X_h(f)}\right|
\le\exp\!\left[
\frac18\sum_k h|f(t_k)|^2+\sum_k h|f(t_k)|
\right].
\]

For real sources, the same bound applied with both signs gives uniform exponential integrability. Thus finite-dimensional moments also converge to derivatives of (12).

For real \(f\), the characteristic functional \(\Phi(f)=\mathcal M(if)\) is the pointwise limit of characteristic functionals. It is therefore positive definite and normalized. It is continuous in the norm \(\|f\|_1+\|f\|_2\): the generators \(\mathcal L+if(t)\mathcal A\) are dissipative, so their propagators are contractions, and Duhamel's formula bounds their difference by \(\|f-g\|_1\). The Gaussian factor is continuous in \(\|f-g\|_2\). Approximating Schwartz functions by smooth compact cutoffs therefore extends \(\Phi\), independently of the cutoff, to a continuous positive-definite functional on \(\mathcal S(\mathbb R)\). The Bochner–Minlos theorem gives a probability law on \(\mathcal S'(\mathbb R)\). The uniform exponential-moment bounds identify (12) as its moment generating functional for compact tests, not only a formal series.

Translation invariance follows directly from (11). Reflection positivity passes from (9), first for finite collections of compact tests supported strictly on one side of the reflection and then for their polynomials using moment convergence. The midpoint convention in (10) makes reflection about zero exact at every mesh. Translation invariance gives positivity for reflection about every point.

This establishes an ordinary positive stationary field law without assuming that its regular hierarchy is the law of another field.

## Gaussian contact expansion

Define the regular generating functional

\[
\mathcal R(f)=\langle\Omega,U_f(b,a)\Omega\rangle,
\qquad
c=\frac14.
\tag{14}
\]

Equation (12) reads

\[
\mathcal M(f)=e^{\frac c2\int f^2}\mathcal R(f).
\tag{15}
\]

Let \(q_n\) be the symmetric moment densities obtained by differentiating \(\mathcal R\), with \(q_0=1\). If \(\pi\) is a partial matching of the labelled indices and \(R_\pi\) is its unmatched set, define

\[
\delta_\pi q_{R_\pi}
=\left(\prod_{\{i,j\}\in\pi}
dt_i\,\delta_{t_i}(dt_j)\right)
q_{|R_\pi|}((t_k)_{k\in R_\pi})
\prod_{k\in R_\pi}dt_k.
\tag{16}
\]

Each factor has its own labelled variables, so no singular distributions are multiplied in a shared variable. Differentiating (15) gives the full moment measures

\[
S_n=\sum_{\pi\in\mathcal P_{\le2}(n)}
c^{|\pi|}\delta_\pi q_{R_\pi}.
\tag{17}
\]

Thus every contact contribution is a Gaussian pair contraction with the same coefficient \(c=1/4\). All cumulants of order at least three are ordinary continuous densities, since the Gaussian term in the logarithm of (15) contributes only at order two. This is an identity of moments and cumulants; it is not an independent-summand decomposition.

## Regular moment and covariance

For \(t_1\le\cdots\le t_n\), differentiation of (11) gives

\[
q_n(t_1,\ldots,t_n)
=\left\langle\Omega,
\mathcal A e^{(t_n-t_{n-1})\mathcal L}\mathcal A
\cdots e^{(t_2-t_1)\mathcal L}\mathcal A\Omega
\right\rangle.
\tag{18}
\]

There is no ambiguity at equal times: the finite matrices give a continuous extension. The insertion operator satisfies

\[
\mathcal A(I)=Z,
\qquad \mathcal A(Z)=I,
\qquad \mathcal A(J)=0,
\qquad \mathcal A(\sigma_y)=0.
\tag{19}
\]

Using (4), put

\[
\begin{aligned}
C(t)
&=e^{-2|t|}\left[
\cosh(\sqrt2|t|)+\frac1{\sqrt2}\sinh(\sqrt2|t|)
\right]\\
&=w e^{-\lambda_-|t|}+(1-w)e^{-\lambda_+|t|},\\
w&=\frac{1+1/\sqrt2}{2},
\qquad \lambda_\pm=2\pm\sqrt2.
\end{aligned}
\tag{20}
\]

Then

\[
q_{2m}(t_1,\ldots,t_{2m})
=\prod_{j=1}^m C(t_{2j}-t_{2j-1}),
\qquad q_{2m+1}=0.
\tag{21}
\]

Each pair of insertions in (18) returns a multiple of \(\Omega\), proving (21) by induction. In particular \(0\le q_{2m}\le1\), all regular densities are continuous everywhere and real analytic on each component of the distinct-point configuration space, and

\[
S_2(dt,ds)
=\frac14\,dt\,\delta_t(ds)+C(t-s)\,dt\,ds.
\tag{22}
\]

The covariance \(C\) decays exponentially. More generally, the simple vacuum eigenvalue and spectral gap \(\lambda_-\) in (4) give exponential polynomial clustering: in a correlation of two groups of compact smear polynomials separated by a large time interval, the intervening semigroup converges to \(|\Omega\rangle\langle\Omega|\) at rate \(e^{-\lambda_-r}\). Contact contractions between the groups vanish once their supports are disjoint. This argument applies to both the regular and full polynomial correlations.

## Regular reflection positivity

The regular hierarchy itself is reflection positive. A direct proof follows from (18): reflecting positive insertion times reverses the ordered product, and \(\mathcal L,\mathcal A\) are selfadjoint. The resulting quadratic form is a Gram form in \(\mathcal H\). Integration against positive-half-line tests preserves this identity.

Equivalently, for a polynomial in smear symbols with test functions \(f_i\), introduce the finite normal-ordering operator

\[
N_c
=\exp\!\left[-\frac c2
\sum_{i,j}\left(\int f_if_j\right)
\partial_i\partial_j\right].
\tag{23}
\]

Let \(L_S\) and \(L_q\) be the full and regular moment functionals. For polynomials \(P,Q\) with strictly positive-half-line supports, (17) and absence of cross-reflection contact contractions give

\[
L_q((\Theta P)Q)
=L_S((\Theta N_cP)(N_cQ))\ge0
\quad\text{when }P=Q.
\tag{24}
\]

The inverse triangular operator is \(N_{-c}\), so the same factorization also gives \(L_S((\Theta P)Q)=L_q((\Theta N_{-c}P)(N_{-c}Q))\). Thus the regular Gram proof independently verifies full reflection positivity without presuming ordinary positivity of \(L_q\). The negative ordinary square below coexists with both forms of reflection positivity.

## Upper pairing bound

For a labelled tuple at even order \(n\), sort its coordinates and use the adjacent pairing from (21). Let \(j\) be the partner of label \(1\) in this pairing. Removing this pair leaves exactly the adjacent pairing for the remaining coordinates, and hence

\[
q_n=C(t_1-t_j)q_{n-2}(t_{\widehat{1j}})
\le\sum_{j=2}^n C(t_1-t_j)q_{n-2}(t_{\widehat{1j}}).
\tag{25}
\]

Ties may be sorted in any fixed order; continuity also proves the statement there. In particular,

\[
0\le q_{2m}
\le\sum_{\pi\in\mathcal P_2(2m)}
\prod_{\{i,j\}\in\pi}C(t_i-t_j).
\tag{26}
\]

The full moment measures satisfy the same recursive upper inequality with their full covariance:

\[
0\le S_n
\le\sum_{j=2}^n S_2^{1j}\otimes S_{n-2}^{\widehat{1j}}.
\tag{27}
\]

To check this without discarding any collision term, expand both sides using (17). Matchings in which label \(1\) has a contact partner occur identically on both sides. For each remaining partial matching \(\pi\), label \(1\) belongs to the unmatched set \(R_\pi\). Its coefficient on the right minus its coefficient on the left is

\[
c^{|\pi|}\delta_\pi\left[
\sum_{j\in R_\pi\setminus\{1\}}
C(t_1-t_j)q_{R_\pi\setminus\{1,j\}}-q_{R_\pi}
\right]\ge0
\tag{28}
\]

by (25). Induction in (27) gives full Wick domination by \(S_2\).

## Negative ordinary square

The notation \(z_t\) in this section denotes a formal point symbol evaluated by the continuous regular densities; it does not posit a random variable with those moments. Fix \(t>0\), and set

\[
\begin{aligned}
\Delta
&=C(2t)-C(t)^2\\
&=w(1-w)\bigl(e^{-\lambda_-t}-e^{-\lambda_+t}\bigr)^2
=\frac12e^{-4t}\sinh^2(\sqrt2t)>0.
\end{aligned}
\tag{29}
\]

Put \(A_0=z_0^2-1\) and \(B_t=z_{-t}z_t\). Formula (21) gives

\[
L_q(A_0^2)=0,
\qquad
L_q(A_0B_t)=C(t)^2-C(2t)=-\Delta,
\qquad
L_q(B_t^2)=1.
\tag{30}
\]

Consequently,

\[
Q=A_0+\Delta B_t
\quad\Longrightarrow\quad
\boxed{L_q(Q^2)=-\Delta^2<0.}
\tag{31}
\]

This is also a genuine smooth-test witness. Choose a nonnegative \(\rho\in C_c^\infty((-1,1))\) with integral one, put \(\rho_{\varepsilon,u}(x)=\varepsilon^{-1}\rho((x-u)/\varepsilon)\), and replace every \(z_u\) in \(Q\) by the smear symbol \(z(\rho_{\varepsilon,u})\). Call the resulting polynomial \(Q_\varepsilon\). Continuity of the finitely many densities in (21), together with their bound by one, gives

\[
\lim_{\varepsilon\downarrow0}L_q(Q_\varepsilon^2)
=-\Delta^2.
\tag{32}
\]

Thus \(L_q(Q_\varepsilon^2)<0\) for sufficiently small positive \(\varepsilon\). The three smear supports can be disjoint. What overlaps are the repeated factors within the polynomial, precisely the situation not controlled by reflection positivity.

No random distribution can have the regular hierarchy \(q\). In particular, the full field cannot be represented as \(X=W_{1/4}+Y\) with independent white noise \(W_{1/4}\) and a random distribution \(Y\): Gaussian moment inversion would force the impossible hierarchy \(q\) for \(Y\).

## Failure of the lower Griffiths inequality

The basic example does not satisfy the lower half of the Ising sandwich. At the continuous regular level,

\[
q_4(-t,0,0,t)=C(t)^2
<C(2t)C(0)
=q_2(-t,t)q_2(0,0).
\tag{33}
\]

This is not confined to coincident points. At \((-t,-\varepsilon,\varepsilon,t)\), the same inequality compares \(C(t-\varepsilon)^2\) with \(C(2t)C(2\varepsilon)\), and remains strict for all sufficiently small \(\varepsilon>0\). On this open set the full moment measures have exactly these regular densities, so the full lower Griffiths measure inequality fails as well.

The sharp four-point current bound also fails. At the limiting tuple in (33), the three covariance pairing products are \(C(t)^2,C(t)^2,C(2t)\). Thus, writing \(u_4=q_4-\sum_{\pi}\prod_{\{i,j\}\in\pi}C(t_i-t_j)\),

\[
-u_4=C(t)^2+C(2t)>2C(t)^2
=2\min_{\pi}\prod_{\{i,j\}\in\pi}C(t_i-t_j).
\tag{34}
\]

Again continuity gives failure at distinct points. The basic benchmark therefore separates upper pairing and reflection positivity from these stronger Ising constraints.

## Extension with a constant component

There is also a non-clustering variant satisfying all moment Griffiths inequalities, upper pairing, and the numerical sharp four-point bound. It is useful only with its loss of decay kept explicit.

Let \(\epsilon\) be a symmetric sign and let \(W_{1/4}\) be independent white noise. The field \(3\epsilon+W_{1/4}\) is stationary and reflection positive. Its regular hierarchy is the ordinary constant-field hierarchy \(9^m\) at order \(2m\), with odd orders zero. Mix this field law with the basic field law: use the constant-field branch with probability \(p=3/4\), and the basic branch with probability \(r=1/4\). Convexity preserves ordinary positivity, stationarity, and reflection positivity. Both branches have the same contact coefficient, so the mixed regular hierarchy is

\[
\widetilde q_{2m}=p\,9^m+r\,q_{2m},
\qquad \widetilde q_{2m+1}=0,
\qquad \widetilde q_0=1,
\qquad
K(t)=\widetilde q_2(0,t)=\frac{27}4+\frac14 C(t).
\tag{35}
\]

### Moment Griffiths bound

Take disjoint nonempty even labelled blocks of sizes \(2k,2l\). Put \(a=9^k\), \(b=9^l\), so \(a,b\ge9\). Since every even \(q\)-density lies in \([0,1]\),

\[
\begin{aligned}
\widetilde q_{2(k+l)}
-\widetilde q_{2k}\widetilde q_{2l}
&\ge p ab-(pa+r)(pb+r)\\
&=r\bigl[p(ab-a-b)-r\bigr]
\ge\frac{47}4>0.
\end{aligned}
\tag{36}
\]

The products here use their assigned coordinates; no relation between the two underlying \(q\)-factors was assumed. For two odd blocks, the product of odd moments is zero and the joint even moment is nonnegative. For opposite parities, both sides of the corresponding difference vanish. An empty block gives equality. Hence every moment Griffiths lower inequality holds pointwise for \(\widetilde q\).

These inequalities lift to the full contact-expanded moment measures. In the difference between the joint moment and the product of two block moments, partial matchings having no pair across the blocks have nonnegative coefficient by the regular inequality. Partial matchings with a cross-block pair occur only in the joint moment and are positive measures. This proves the full Griffiths moment inequality, including its two-spin-versus-rest instance.

### Upper recursion and fourth cumulant

At order \(2\), upper recursion is equality. For \(m\ge2\), every recursive summand satisfies

\[
K(t_1-t_j)\widetilde q_{2m-2}(t_{\widehat{1j}})
\ge p^2 9^m.
\]

Therefore

\[
\sum_{j=2}^{2m}K(t_1-t_j)
\widetilde q_{2m-2}(t_{\widehat{1j}})
\ge(2m-1)p^2 9^m
>p9^m+r
\ge\widetilde q_{2m}.
\tag{37}
\]

The strict middle inequality already holds at \(m=2\) and increases thereafter. The matching argument (28) lifts this recursion to the full moments. Wick domination follows.

The numerical sharp four-point inequality also holds uniformly. From (35),

\[
\frac{27}4\le K\le7,
\qquad
\frac{243}4\le\widetilde q_4\le61.
\tag{38}
\]

If \(\widetilde u_4=\widetilde q_4-\sum_{\pi}\prod_{\{i,j\}\in\pi}K(t_i-t_j)\), these bounds give

\[
0<\frac{1211}{16}
\le-\widetilde u_4
\le\frac{345}4
<\frac{729}8
\le2\min_{\pi}\prod_{\{i,j\}\in\pi}K(t_i-t_j).
\tag{39}
\]

The contact terms cancel from the fourth cumulant by (15). Thus (39) is a bound for its whole density, and the corresponding upper inequalities also hold against each full covariance-pair measure, which only adds positive contact terms. This verifies the numerical inequality; it does not construct random currents or identify an actual current-intersection probability.

### Negative square after mixing

Use the same \(t\) and \(\Delta\) as in (29), and set

\[
R_0=(z_0^2-1)(z_0^2-9),
\qquad B_t=z_{-t}z_t.
\tag{40}
\]

At a single point the regular moments in each branch are those of a sign of magnitude \(1\) or \(3\). Thus \(\widetilde L(R_0^2)=0\). In the basic branch, (21) gives

\[
L_q(z_0^{2j}B_t)=C(t)^2\quad(j\ge1),
\qquad L_q(B_t)=C(2t),
\]

so \(L_q(R_0B_t)=9\Delta\). In the constant branch \(R_0\) vanishes. Consequently,

\[
\widetilde L(R_0B_t)=\frac94\Delta,
\qquad
\widetilde L(B_t^2)=\frac34\,81+\frac14=61.
\tag{41}
\]

It follows that

\[
\widetilde Q
=R_0-\frac{9\Delta}{244}B_t
\quad\Longrightarrow\quad
\boxed{\widetilde L(\widetilde Q^2)
=-\frac{81\Delta^2}{976}<0.}
\tag{42}
\]

The same mollifier argument as in (32) converts this into a smooth-test polynomial witness. Thus adding all the stated moment inequalities has not repaired ordinary positivity of the regular hierarchy in this non-clustering one-dimensional example.

### Failure of clustering

The mixed field has zero mean, but

\[
\lim_{|t|\to\infty}K(t)=\frac{27}4>0.
\tag{43}
\]

Even the connected covariance fails to decay, so polynomial clustering fails. This is a macroscopic constant component, not a contact contribution, and its removal is not part of Gaussian contact subtraction. The extension cannot be used as a model of a tangent whose retained assumptions require covariance decay.

## Relation to the exact Ising task

The conclusions have different scopes:

* The basic field proves that Gaussian contact contraction, ordinary positivity of the full law, reflection positivity, nonnegative regular moment densities, exponential polynomial clustering, and the upper pairing recursion do not imply ordinary positivity after contact subtraction in one dimension. Its lower Griffiths and sharp current inequalities fail.
* The constant mixture adds every moment Griffiths lower bound and the numerical sharp fourth-cumulant bound, but sacrifices covariance decay and clustering. Positive association of arbitrary increasing observables is not proved.
* Both constructions live on \(\mathbb R\). They provide no three-dimensional field with the exact tangent's full Euclidean spectral, spatial, and Ising structure, and no realization as a limit of the specified nearest-neighbor model.

In particular, these examples do not decide whether the regular hierarchy of an exact three-dimensional Ising tangent is ordinarily positive. They show why that conclusion needs additional use of the exact model's retained structure; it cannot be inferred from the contact expansion or the normal-ordering OS isometry alone.

## Provenance and verification

The construction is motivated by a diffusive quantum measurement with measured channel \(Z\), unobserved channel \(V\), and maximally mixed stationary state. [Guilmin, Rouchon, and Tilloy, *Correlation functions for realistic continuous quantum measurement*, arXiv:2212.00176v2](https://arxiv.org/pdf/2212.00176v2), equations (21), (44), (46), and (52), give the general instrument, generating-functional, and insertion formulas. Their record divided by two has the normalization used here. The Kraus calculation (5)–(12) supplies a self-contained positive-law construction for this specific example.

The matrix block, regular moment formula, and negative basic polynomial square were independently derived in two lines of investigation. A separate algebraic review checked the constant mixture's Griffiths and upper-pairing estimates, the numerical fourth-cumulant bound, and the negative square (42). An additional review checked both contact-lifting arguments. A complete independent written-note review passed the positive discrete construction, explicit complex-source bound, Schwartz-space Minlos passage, reflection-positivity identities, both smooth negative-square witnesses, contact-lifting arguments, numerical constants, primary-source equation references, and the dimensional and clustering limitations.
