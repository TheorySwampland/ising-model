# Spatial sign entropy and ordinary FK compensation

Ising 3.3.7, batch 005. Author: cluster-compensation contributor. The complete ENTRY.md, input/problem.md and input/README.md, and the repository AGENTS.md were read before this development. Other units were not used as premises in the argument below. The original target remains open.

Status: PASS after [independent review by root](../msg/cluster-compensation-review.md). Every FK law below is the ordinary one-replica Edwards–Sokal law at the original coupling. Neither a heat-bath endpoint law nor a two-replica agreement-graph law is substituted for it.

## 1. Main statement

Let the spin law be exactly the prescribed infinite-volume critical free state of the unit-coupling, zero-field nearest-neighbor Ising model on \(\mathbb Z^3\). For every real \(N\ge1\), use the existing Gaussian source
\[
w_N(x)=e^{-|x|^2/(2N^2)},\qquad
V_N=\mathbb E\Big(\sum_xw_N(x)\sigma_x\Big)^2,\qquad
a_N(x)=w_N(x)/\sqrt{V_N},\qquad
Y_N=\sum_xa_N(x)\sigma_x.
\tag{CC1}
\]
For an ordinary FK cluster \(C\), put
\[
W_C=\sum_{x\in C}a_N(x),\quad
S_2=\sum_CW_C^2,\quad S_4=\sum_CW_C^4,\quad
D_N=3-\mathbb EY_N^4.
\tag{CC2}
\]
Thus \(\mathbb ES_2=1\), \(0\le D_N\le2\), and the retained exact identity is
\[
D_N=2\mathbb ES_4-3\operatorname{Var}S_2.
\tag{CC3}
\]

Order the cluster masses in decreasing order, using any fixed measurable tie rule. Write \(W_{(1)}\) for the largest, and
\[
R_{m,N}=S_2-\sum_{j=1}^m W_{(j)}^2,\qquad
r_{m,N}=\mathbb ER_{m,N}.
\tag{CC4}
\]
In particular \(r_{1,N}=1-\mathbb EW_{(1)}^2\).

**Theorem CC.** There are finite constants \(K,N_0\), depending only on the specified model and the fixed Gaussian shape, such that for every real \(N\ge N_0\),
\[
\boxed{\quad
6K D_N^{1/4}+2\sqrt2 K\sqrt{r_{1,N}}
\ \ge\ g_0:=\sqrt{2/\pi}\,(2-\sqrt3)>0 .
\quad}
\tag{CC5}
\]
Consequently there is a fixed \(\delta>0\) such that, at all those scales,
\[
\boxed{\qquad
\operatorname{Var}S_2\le2-\delta,\qquad
\mathbb ES_4\le3-\delta .
\qquad}
\tag{CC6}
\]
One admissible choice is \(\delta=(g_0/(12K))^4\). Constants are not optimized.

Moreover, for each fixed positive integer \(m\), there are \(N_m<\infty\) and \(c_m>0\) such that
\[
\boxed{\quad D_N+r_{m,N}\ge c_m,\qquad N\ge N_m.\quad}
\tag{CC7}
\]
Thus if \(D_N\to0\) along any sequence of actual source scales, the expected conditional variance outside any fixed number of the largest ordinary FK clusters stays bounded away from zero.

These estimates use the original spatial covariance and positivity of the original source. There is no selected regular-scale set, assumed critical exponent, field limit, or quantitative mixing rate. In particular (CC6) separates the original lattice problem from the sharp complete-graph compensation example in the earlier [cluster/Stein note](cluster-stein.md), where \(\mathbb ES_4\to3\), \(\operatorname{Var}S_2\to2\), and one cluster exhausts the source variance despite Gaussian spin convergence.

The conclusion is a restriction on compensation. It does not prove \(D_N>c>0\): cancellation involving infinitely many cluster signs remains possible. The source is still variance normalized, with no claim of the fixed pure-power normalization required by the complete problem.

## 2. Input actually used

The previous own-unit notes supply the following reviewed input.

1. The ordinary Edwards–Sokal conditional fair-coloring formula and its fixed-source passage to the exact infinite critical state: [cluster-stein.md](cluster-stein.md), especially Section 7.
2. The Lee–Yang product for a positive finite or summable source, its Gaussian closure and its moment envelope: [zero-spectrum.md](zero-spectrum.md), equations (2)–(4). A direct consequence needed here is proved in Section 4.
3. The entrywise sign \(-U_4(x_1,x_2,x_3,x_4)\ge0\), including repeated labels. It is the classical zero-field four-spin Lebowitz bound; the finite-current derivation and repeated-label check are retained in [cluster-flow.md](cluster-flow.md), Section 2.
4. The Gaussian convolution and weighted covariance estimates in [cluster-flow.md](cluster-flow.md), Section 3, and [scale-density.md](scale-density.md), Sections 2–3.

There is one spatial literature input beyond those own-unit interfaces. Aizenman–Duminil-Copin, arXiv:1912.07973v4, Proposition 5.1 and Theorem 5.6, give, for nearest-neighbor ferromagnets in dimension \(d>2\), the MMS comparison and the sliding-scale infrared bound. In the present fixed \(d=3,\beta=\beta_c\) model their needed forms are
\[
G(x)\le G(y)\quad\hbox{if }3|y|_\infty\le |x|_\infty,
\qquad
\chi_R\le C(R/r)^2\chi_r,\quad R\ge r\ge1,
\tag{CC8}
\]
where \(G(x)=\mathbb E\sigma_0\sigma_x\) and
\(\chi_r=\sum_{|x|_\infty\le r}G(x)\).
Integer rounding is absorbed in the constant for real radii.

This is an imported theorem with exactly its nearest-neighbor, reflection-positivity and critical-state hypotheses. It is not the assertion of Gaussianity in dimension four from the same paper, and it is not a claimed critical exponent. The source's Section 5.1, Proposition 5.4, Corollary 5.5, Theorem 5.6 and its displayed derivation were inspected. The critical passage is explicitly justified there by the continuity of the critical state. No theorem requiring \(d\ge4\) is used here.

## 3. Two decorrelated positive probes inside one source envelope

The point of the spatial input is to produce a fixed correlation gap while keeping all sources below one positive envelope.

### 3.1 A pointwise consequence with the source scale retained

For \(|x|_\infty\ge6n\), \(n\ge1\), the first part of (CC8), applied to the inner box of radius \(\lfloor |x|_\infty/3\rfloor\), and then its second part give
\[
G(x)\le \frac{C}{|x|_\infty^3}
 \chi_{\lfloor |x|_\infty/3\rfloor}
\le \frac{C\chi_n}{n^2|x|_\infty}.
\tag{CC9}
\]
The averaging box is inside the radius of \(x\); no reverse pointwise monotonicity is assumed. When \(n\) is not an integer, \(\lfloor n\rfloor\ge n/2\) supplies the same bound with a changed constant.

Let
\[
\Xi(n)=\sum_xG(x)e^{-|x|^2/(4n^2)}.
\]
Completing the square gives
\[
c n^3\Xi(n)\le V_n\le C n^3\Xi(n),\qquad
\chi_n\le e^{3/4}\Xi(n).
\tag{CC10}
\]
For clarity the Gaussian estimates here are uniform for real \(n\ge1\): in each coordinate the shifted sum \(\sum_j e^{-(j+b)^2/n^2}\) is between \(e^{-1}n\) and \(C n\). Those elementary estimates prove both sides of (CC10).

Positive definiteness of \(G\) and Poisson summation for the lattice Gaussian also give
\[
\Xi(2n)\le8\Xi(n),\qquad
\sum_x G(x)e^{-|x-z|^2/(8n^2)}
\le\Xi(\sqrt2 n)\le8\Xi(n).
\tag{CC11}
\]
The second inequality uses that the convolution of \(G\) with the displayed Gaussian is positive definite, hence has its maximum in absolute value at zero. These are the already proved Gaussian covariance estimates; no unweighted bounded convolution operator is presumed.

### 3.2 Correlation of translates

For an integer vector \(z\), set
\[
X_{n,0}=V_n^{-1/2}\sum_xw_n(x)\sigma_x,\qquad
X_{n,z}=V_n^{-1/2}\sum_xw_n(x-z)\sigma_x .
\]
Translation invariance gives unit variances. The square-completion formula and (CC10) yield
\[
0\le \rho_n(z):=\mathbb E X_{n,0}X_{n,z}
\le \frac C{\Xi(n)}
 \sum_hG(h)e^{-|h-z|^2/(4n^2)}.
\tag{CC12}
\]

Suppose \(|z|_\infty\ge L n\), \(L\ge12\). On \(|h-z|_\infty\le |z|_\infty/2\), (CC9) bounds \(G(h)\) by \(C\chi_n/(Ln^3)\). Summing the Gaussian there contributes at most \(C\Xi(n)/L\). On the complementary region,
\[
e^{-|h-z|^2/(4n^2)}
\le e^{-L^2/32}e^{-|h-z|^2/(8n^2)}.
\]
Use (CC11) on that sum. Therefore
\[
\boxed{\qquad
\rho_n(z)\le C\{L^{-1}+e^{-L^2/32}\},
\quad n\ge1,\quad |z|_\infty\ge L n .
\qquad}
\tag{CC13}
\]
This holds at every real source scale. Choose once and for all an integer \(L\ge12\) large enough that the right side is at most \(1/2\).

### 3.3 A fixed envelope constant

Choose a fixed dyadic integer \(M\ge2(L+1)\). For \(N\ge M\), put \(n=N/M\) and
\(z=\lceil Ln\rceil e_1\).
Use
\[
u_N(x)=w_n(x)/\sqrt{V_n},\qquad
v_N(x)=w_n(x-z)/\sqrt{V_n}.
\]
These two positive sources have unit variances and covariance at most \(1/2\).

For \(N>n\), completing the square in the ratio of the two Gaussian weights gives exactly
\[
\sup_x\frac{w_n(x-z)}{w_N(x)}
\le \exp\!\left(\frac{|z|^2}{2(N^2-n^2)}\right)
\le e^{1/6}.
\tag{CC14}
\]
The last bound follows from \(|z|\le(L+1)n\) and \(M\ge2(L+1)\). Also \(w_n\le w_N\). Equations (CC10)–(CC11), iterated over the dyadic factor \(M\), give \(V_N/V_n\le C M^6\). Hence a fixed finite \(K\) satisfies
\[
\boxed{\quad u_N+v_N\le K a_N\quad\hbox{pointwise},\qquad N\ge M.\quad}
\tag{CC15}
\]
The constant can be chosen as \(2e^{1/6}\sqrt C\,M^3\). Its size is irrelevant for the strict-gap claim, and no universal sharp value is asserted.

The same construction yields any fixed number \(p\) of positive unit-variance sources under a fixed multiple \(K_p a_N\), with every off-diagonal covariance at most any prescribed \(\varepsilon>0\). Choose \(L\) in (CC13) for \(\varepsilon\), place their centers at \(j\lceil Ln\rceil e_1\), \(0\le j<p\), and choose a dyadic \(M\ge2p(L+1)\). This enlargement remains fixed while \(N\) varies.

## 4. A quantitative absolute-moment consequence of Lee–Yang

For a positive Ising source \(X\), write
\[
v=\mathbb EX^2,\qquad F(X)=3v^2-\mathbb EX^4.
\]
Then
\[
\boxed{\quad
\left|\mathbb E|X|-\sqrt{2/\pi}\sqrt v\right|
\le2 F(X)^{1/4}.
\quad}
\tag{CC16}
\]
The normalization cancellation in this formula is useful: no lower bound on \(v\) is needed.

Here is a complete proof from the retained canonical product. If \(v=0\), the statement is immediate. Otherwise standardize \(X\), so \(v=1\), and write
\[
M(z)=e^{g z^2/2}\prod_j(1+q_jz^2/2),\quad
g+\sum_jq_j=1,\quad
\sum_jq_j^2=D/3,\quad D=F(X)\in[0,2].
\tag{CC17}
\]
For \(D=0\) this is exactly the Gaussian mgf. For \(D>0\), let \(T=(3/D)^{1/4}\). Since \(q_{\max}\le\sqrt{D/3}\), every \(q_jt^2/2\le1/2\) for \(0\le t\le T\). The characteristic function is positive there, and
\[
\log\varphi_X(t)=-t^2/2-r(t),\qquad
0\le r(t)=\sum_j[-\log(1-q_jt^2/2)-q_jt^2/2]
\le Dt^4/12 .
\]
The last inequality is \(-\log(1-s)-s\le s^2\) on \(0\le s\le1/2\).
Thus
\[
|\varphi_X(t)-e^{-t^2/2}|
\le (Dt^4/12)e^{-t^2/2},\qquad 0\le t\le T.
\tag{CC18}
\]
The elementary identity
\[
\mathbb E|X|=\frac2\pi\int_0^\infty
 \frac{1-\varphi_X(t)}{t^2}\,dt
\]
follows from the corresponding scalar integral and Tonelli, since \(1-\cos(tx)\ge0\).
Using (CC18) below \(T\), and \(|\varphi_X-e^{-t^2/2}|\le2\) above it, proves
\[
\left|\mathbb E|X|-\sqrt{2/\pi}\right|
\le \frac{D}{6\sqrt{2\pi}}+\frac4{\pi}(D/3)^{1/4}
\le2D^{1/4}.
\]
Finally \(\sqrt v\,(F(X)/v^2)^{1/4}=F(X)^{1/4}\), proving (CC16).

For a positive source vector \(b\), the raw deficit is
\[
F(b)=\sum_{x_1,\ldots,x_4}b_{x_1}\cdots b_{x_4}
 [-U_4(x_1,x_2,x_3,x_4)].
\]
The entrywise Lebowitz sign therefore implies
\[
0\le b\le K a_N\quad\Longrightarrow\quad
0\le F(b)\le K^4D_N .
\tag{CC19}
\]
Absolute summability permits fixed-source truncation of all four-spin sums; repeated physical labels are included.

## 5. A single cluster cannot pay the Gaussian triangle gap

For the two sources in Section 3 put \(X=\sum_xu_N(x)\sigma_x\) and
\(Z=\sum_xv_N(x)\sigma_x\). Define the nonnegative triangle gap
\[
\Delta(x,z)=|x|+|z|-|x+z|,\qquad
\mathcal T(X,Z)=\mathbb E\Delta(X,Z).
\]
Both have variance one, and \(\operatorname{Var}(X+Z)=2+2\rho\le3\). Equations (CC16), (CC19) and the common envelope (CC15) give
\[
\mathcal T(X,Z)
\ge\sqrt{2/\pi}\,(2-\sqrt{2+2\rho})
 -6K D_N^{1/4}
\ge g_0-6K D_N^{1/4}.
\tag{CC20}
\]
Only three scalar absolute moments appear here. No multivariate normal approximation or conditional Gaussianity is assumed.

Under ordinary FK coloring, let \(C_*\) be the cluster of largest original \(a_N\)-mass and write
\[
X=U_*\varepsilon_*+X_{\rm rest},\qquad
Z=V_*\varepsilon_*+Z_{\rm rest},\quad
U_*=\sum_{x\in C_*}u_N(x),\quad
V_*=\sum_{x\in C_*}v_N(x).
\]
Because \(U_*,V_*\ge0\), the two selected-cluster contributions always have the same sign and their triangle gap is zero. The function
\((x,z)\mapsto |x|+|z|-|x+z|\) changes by at most
\(2(|\Delta x|+|\Delta z|)\). Conditional Cauchy–Schwarz and fair independent signs therefore give
\[
\begin{aligned}
\mathbb E[\Delta(X,Z)\mid\omega]
&\le2\left[
\Big(\sum_{C\ne C_*}U_C^2\Big)^{1/2}
+\Big(\sum_{C\ne C_*}V_C^2\Big)^{1/2}
\right]\\
&\le2\sqrt2 K\,R_{1,N}^{1/2}.
\end{aligned}
\tag{CC21}
\]
The last step uses \(U_C+V_C\le K W_C\). Taking expectations and applying Jensen proves
\[
\mathcal T(X,Z)\le2\sqrt2K\sqrt{r_{1,N}}.
\tag{CC22}
\]
Combining (CC20) and (CC22) proves (CC5).

For the strict ceilings, put \(x_C=W_C^2\), \(S=\sum_Cx_C=S_2\),
\(Q=\sum_Cx_C^2=S_4\), \(x_*=\max_Cx_C\), and \(R=S-x_*\).
Pointwise,
\[
S^2-Q\ge S(S-x_*)=SR\ge R^2.
\]
Using (CC3) gives
\[
r_{1,N}^2\le\mathbb ER_{1,N}^2
\le\mathbb E(S_2^2-S_4)
=1-\frac{\mathbb ES_4+D_N}{3},
\]
and hence
\[
\mathbb ES_4\le3-D_N-3r_{1,N}^2,\qquad
\operatorname{Var}S_2\le2-D_N-2r_{1,N}^2.
\tag{CC23}
\]
If \(6K D_N^{1/4}\ge g_0/2\), then \(D_N\ge(g_0/(12K))^4\).
Otherwise (CC5) gives \(r_{1,N}\ge g_0^2/(32K^2)\), and the loss
\(2r_{1,N}^2\ge g_0^4/(512K^4)\) is larger than that same \(\delta\).
This proves (CC6).

In particular, on a Gaussian branch \(D_N\to0\),
\[
\liminf_N r_{1,N}\ge\frac{g_0^2}{8K^2}>0.
\tag{CC24}
\]
Conversely, \(r_{1,N}\to0\) forces
\(\liminf_N D_N\ge(g_0/(6K))^4>0\). This is a genuine original-model sufficient criterion for scalar non-Gaussianity, but the required cluster exhaustion is not proved and is not expected to cover every possible critical geometry.

## 6. Any fixed number of cluster signs is insufficient on a Gaussian branch

This section proves (CC7). It uses a finite-dimensional compactness argument, not a quantitative rate for a full field.

Fix \(m\ge1\) and set \(p=m+2\). For a centered Gaussian \(p\)-vector with unit diagonal covariance, the positive-orthant probability is continuous at the identity matrix, where it is \(2^{-p}=2^{-m}/4\). Choose \(\varepsilon>0\) so small that every symmetric matrix \(C\) with diagonal one and \(0\le C_{ij}\le\varepsilon\) for \(i\ne j\) is positive definite and satisfies
\[
\mathbb P\{N(0,C)_i\ge0\hbox{ for every }i\}
<2^{-m}/2 .
\tag{CC25}
\]
For completeness, choose \((p-1)\varepsilon<1/2\); Gershgorin or the direct quadratic-form estimate puts all eigenvalues in \([1/2,3/2]\). The corresponding Gaussian densities converge pointwise to the independent density as \(C\to I\), and are uniformly bounded by a constant times \(e^{-|x|^2/3}\). Dominated convergence proves the continuity just used.

Construct the \(p\) positive unit-variance probes \(X_{i,N}\) in the final paragraph of Section 3, all with a fixed envelope \(K_p a_N\) and pair covariances at most \(\varepsilon\).

Suppose, toward a contradiction, that there are scales with
\[
D_N\longrightarrow0,\qquad r_{m,N}\longrightarrow0.
\tag{CC26}
\]
The label \(N\) here denotes that sequence; no interchange of growing finite-volume and source limits is involved.

### 6.1 Positive-envelope Gaussianity determines the joint law

Unit marginal variances make the vectors tight. The Ising moment envelope gives uniformly bounded fourth moments and exponential moments for each marginal. Along a subsequence, their covariance matrices converge to a matrix \(C\) satisfying (CC25), and their joint laws have a weak limit.

For every \(t\in[0,\infty)^p\), the positive source \(\sum_i t_iX_{i,N}\) has raw fourth deficit at most a fixed multiple, depending on \(t\), of \(D_N\), by (CC19). Its variance converges to \(t^TCt\). The Lee–Yang product then gives convergence to the centered Gaussian with that variance. This one-dimensional implication follows directly from (CC18), or from the retained product criterion.

Every joint subsequential limit is therefore \(N(0,C)\). One direct justification of this last step is as follows. The marginal exponential envelopes and Hölder imply
\[
\mathbb E e^{s\sum_i|X_{i,N}|}\le 2^p e^{p^2s^2/2}
\]
for every fixed \(s\ge0\). Consequently all mixed moments pass to a joint limit and determine its law. For each moment order, equality of the moments of every positive linear combination with its Gaussian value is a polynomial identity on the open positive cone; equality of coefficients gives all mixed Gaussian moments. This determines the joint law. No scalar-marginal-only Gaussian inference is made.

The Gaussian covariance is nondegenerate, so the coordinate hyperplanes have zero mass. In particular,
\[
\mathbb P\{X_{i,N}\ge0\hbox{ for every }i\}
\longrightarrow
\mathbb P\{N(0,C)_i\ge0\hbox{ for every }i\}
<2^{-m}/2.
\tag{CC27}
\]

### 6.2 The competing sign-entropy bound

Let the first \(m\) clusters in (CC4) be selected by their uncolored geometry. Decompose
\[
X_{i,N}=Z_{i,N}+E_{i,N},\qquad
Z_{i,N}=\sum_{j=1}^m U_{i,(j)}\varepsilon_{(j)},\qquad
A_{i,N}=\sum_{j=1}^m U_{i,(j)}\ge0.
\]
Here \(U_{i,C}\) is the cluster mass of the \(i\)-th positive probe. Fair coloring and the common source envelope give
\[
\mathbb EE_{i,N}^2
=\mathbb E\sum_{C\ {\rm outside\ the\ first}\ m}U_{i,C}^2
\le K_p^2 r_{m,N}\longrightarrow0 .
\tag{CC28}
\]
For any \(t>0\), \(|Z_{i,N}|\le A_{i,N}\) implies
\[
\mathbb P(A_{i,N}\le2t)
\le \mathbb P(|X_{i,N}|\le3t)
+\mathbb P(|E_{i,N}|>t).
\tag{CC29}
\]
Conditional on the geometry, the event that all first \(m\) cluster signs are plus has probability \(2^{-m}\). If fewer than \(m\) source-carrying clusters exist, this probability is larger, which only helps. On this sign event, whenever every \(A_{i,N}>2t\) and \(|E_{i,N}|\le t\), all \(X_{i,N}>0\). The union bound and (CC29) therefore give
\[
\begin{aligned}
\mathbb P(X_{i,N}\ge0\ \forall i)
\ge 2^{-m}
-\sum_i\mathbb P(|X_{i,N}|\le3t)
-2\sum_i\mathbb P(|E_{i,N}|>t).
\end{aligned}
\tag{CC30}
\]
Take the sequence limit, using (CC28), then take \(t\downarrow0\). Each marginal is standard Gaussian, so the resulting lower bound is \(2^{-m}\), contradicting (CC27).

This contradiction proves there is a strictly positive infimum of \(D_N+r_{m,N}\) over all \(N\) above the fixed construction scale \(N_m\); otherwise a sequence satisfying (CC26) could be selected. This is (CC7). The proof gives existence of \(c_m\); no uniformity as \(m\to\infty\) is claimed.

The underlying observation is finite sign entropy: \(m\) independently colored positive cluster vectors assign at least \(2^{-m}\) mass to the positive cone unless the remaining cluster contribution carries appreciable variance. A family of many weakly correlated Gaussian spatial probes cannot have that cone mass. Random cluster shapes do not evade the bound because the all-plus sign event works for every positive cluster geometry.

## 7. A higher-moment consequence

The same single-cluster proof yields strict ceilings for every fixed conditional-variance moment. This is a consequence of Theorem CC, not a new higher-cumulant monotonicity claim.

For \(k\ge2\), let \(b_k=(2k-1)!!\). The canonical product implies
\[
\mathbb EY_N^{2k}\le b_k(1-D_N/3).
\tag{CC31}
\]
To see this without an alternating-cumulant estimate, put \(s=z^2/2\) in (CC17). The quantity
\(k![s^k]e^{gs}\prod_j(1+q_js)\) is the probability that \(k\) independent draws from atoms of weights \(q_j\) and a diffuse part of mass \(g\) never repeat an atom. It equals \(\mathbb EY_N^{2k}/b_k\). The event that the first two draws hit the same atom has probability \(\sum_jq_j^2=D_N/3\), proving (CC31). The diffuse part is only a coefficient interpretation; no random Ising cluster is identified with a Lee–Yang atom.

For a fixed FK geometry, put \(S=S_2\), \(Q=S_4\), \(A=S^2-Q\) and \(R=R_{1,N}\). Conditional fair coloring gives
\(\mathbb E(Y_N^4\mid\omega)=S^2+2A\).
Monotonicity of scalar \(L^p\) norms and \((1+x)^{k/2}\ge1+(k/2)x\) yield
\[
\mathbb E(Y_N^{2k}\mid\omega)
\ge (S^2+2A)^{k/2}
\ge S^k+kS^{k-2}A
\ge S^k+kR^k .
\]
At \(S=0\) both sides are zero. Also, with \(x_*=\max_CW_C^2\),
\(\sum_CW_C^{2k}\le x_*S^{k-1}=S^k-S^{k-1}R\le S^k-R^k\).
Thus
\[
\begin{aligned}
\mathbb ES_2^k
&\le b_k(1-D_N/3)-k r_{1,N}^k,\\
\mathbb E\sum_CW_C^{2k}
&\le b_k(1-D_N/3)-(k+1)r_{1,N}^k.
\end{aligned}
\tag{CC32}
\]
Together with (CC5), this gives a number \(\delta_k>0\) for each fixed \(k\), uniformly for every real \(N\ge N_0\), such that both quantities are at most \(b_k-\delta_k\). For example, with
\[
d_0=(g_0/(12K))^4,\qquad r_0=g_0^2/(32K^2),
\]
one may take \(\delta_k=\min\{b_kd_0/3,\ k r_0^k\}\).

## 8. Fixed-source passage and source review

Every sum in the finite coloring calculation has an exact meaning in the prescribed infinite state. At a fixed \(N\), the Gaussian source has finite \(\ell^1\) norm, and each shifted or finite sum of Gaussian sources does as well. The approved infinite Edwards–Sokal identification gives independent fair signs on the finite FK clusters meeting a fixed set of marks; critical uniqueness gives no infinite FK cluster. Source truncation then passes uniformly.

The ranked masses require no new conditional-limit assertion. If an \(\ell^1\) source \(a\) is truncated to \(a^{(B)}\), the total missing mass is deterministic and tends to zero. On every partition, all cluster masses are decreased, and
\[
0\le \sum_C W_C^2-\sum_C(W_C^{(B)})^2
\le \Big(\sum_xa_x\Big)^2-\Big(\sum_{x\in B}a_x\Big)^2 .
\]
The sum of the \(m\) largest squared masses is monotone under coordinatewise mass increase; its difference is bounded by the same total squared-mass difference. Hence \(R_{m,N}\) passes uniformly as well. Conditional-sign moment bounds give all needed integrability. Only after this fixed-source passage does \(N\) vary.

The primary spatial source is:

- M. Aizenman and H. Duminil-Copin, *Marginal triviality of the scaling limits of critical 4D Ising and \(\phi^4_4\) models*, arXiv:1912.07973v4, [primary PDF](https://arxiv.org/pdf/1912.07973), especially Proposition 5.1, Theorem 5.6 and equations (5.24)–(5.34). Those statements cover \(d>2\), and the present use fixes \(d=3,\beta=\beta_c\). The theorem, its complete displayed proof, and the Fourier monotonicity statements used in that proof were read. The deeper reflection-positivity/transfer-matrix theory is imported, not re-proved here.
- The displayed conversion in (5.34)–(5.35) needs both normalizations retained. Integrating the additive \(C/\beta\) from (5.33) against the scale-\(\ell\) Gaussian gives \(C/(\beta\ell^d)\), a sharper value than the unscaled additive constant printed in (5.34). Multiplication by the \(L^d/\ell^d\) Gaussian conversion then turns the Fourier-integral factor \((\ell/L)^{d-2}\) into \((L/\ell)^2\) for the smeared susceptibility, yielding \(C(L/\ell)^2(\widetilde\chi_\ell+C/\beta)\). The printed prefactor in (5.35) omits that conversion. Merely changing this last prefactor while retaining an unscaled additive integral would not suffice. The sharper integration is directly available from (5.33); it gives the stated theorem (5.24), which is the input in (CC8). No conclusion is drawn from a decreasing susceptibility power in that display.
- Classical Lee–Yang, Edwards–Sokal and Lebowitz provenance, and their exact source-limit hypotheses, are recorded in the three own-unit dependency notes cited in Section 2. This batch proves (CC16) directly from the already reviewed product and does not assert a new full reading of Newman's original canonical-product paper.
- The Curie–Weiss example is used only as an already proved failure benchmark from [mean-field-cancellation.md](mean-field-cancellation.md) and [cluster-stein.md](cluster-stein.md). Its graph and parameter sequence differ from the specified model; no random-graph theorem is needed for the proof here.

The [finite checker](../check/cluster_compensation.py) and its [stored result](../check/cluster_compensation.json) check the new rank-tail inequalities, conditional-color moment calculation, and deterministic same-sign triangle estimate with exact rational arithmetic on an edge, square and cube, with deterministic positive masks. The one run passed 3,888 rank checks, 1,944 conditional triangle checks and 2,916 conditional higher-moment checks over 972 FK partitions. It does not retest the previous long tree or Curie–Weiss calculations. It is a dictionary check, not a numerical proof of the spatial theorem or its unknown critical constants.

## 9. Candidate disposition and remaining mechanism

The starting candidates were an operator projection bound for \(S_2=\mathbb E(Y_N^2\mid\omega)\), a cluster merger budget, and a finite-dimensional sign-cone obstruction. A uniform Swendsen–Wang spectral gap is not available at criticality and was not assumed; the conditional-projection identity alone provides no strict deficit. A direct graph-uniform strengthening \(D\ge c\mathbb ES_4\) remains ruled out by the retained complete-graph example, and the earlier exact degree-three tree obstruction was not rerun.

The useful new input is spatial: the sliding-scale infrared comparison furnishes several weakly correlated source directions under a common positive envelope. Positive-envelope Lebowitz control transfers a small deficit to those directions, while ordinary FK coloring has a finite-sign cone constraint. This proves (CC5)–(CC7), not merely a restatement of the compensation identity.

An attempted stronger inference would assert that (CC7) forces \(\mathbb ES_4\to0\) on a Gaussian branch. That inference is unsupported. The constants \(c_m\) may tend to zero, and a random countable family can retain a positive largest-cluster fourth mass while leaving positive variance outside every fixed finite initial set. More than one, or even infinitely many, positively weighted cluster signs can still compensate the non-Gaussian conditional coloring. Neither the present ceiling nor the older short-pair concentration decides that balance.

The concrete remaining input is a bound that prevents this spatially multi-cluster compensation at the original critical coupling. One possible route would combine the all-scale concentration of short-pair variance from [cluster-flow.md](cluster-flow.md) with information about correlations between the surviving large clusters. No such input is assumed here. The complete non-Gaussian conformal scaling-limit problem, including its normalization, full-mesh and Möbius requirements, is still open.

