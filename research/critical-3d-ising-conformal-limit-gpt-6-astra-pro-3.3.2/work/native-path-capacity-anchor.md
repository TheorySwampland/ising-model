# Native path capacity and quantitative fourth-defect lower bounds

Written 2026-10-06, from the published research baseline `21bffd256553e5c1d07b0ba5a71c80418b238a84`.

**Status.** The main theorem is the source-distance lower bound (4.7), proved through a finite-current capacity inequality for the actual critical free nearest-neighbor Ising state on \(\mathbb Z^3\). It applies to every fixed nonzero nonnegative Schwartz source \(f\). Combined with the separate strict weighted radial-moment theorem, it gives \(N^{3/4}\log N\,\delta_{f,N}\to\infty\). Under a two-sided power envelope with \(1<p\le3/2\), it also gives \(\delta_{f,N}\ge c_fN^{1-p}\). Neither bound supplies the positive limiting defect required for a non-Gaussian anchor. No fixed amplitude, full-sequence field law, or conformal invariance is proved here.

The argument uses the marked **odd-edge component of one sourced current**, and independently a **full-domain sourced-plus-sourceless positive-support component**. Only the second component receives the augmented one- and two-visit formulas. The two component laws are never interchanged.

## 1. Finite source experiment and the adopted comparison

Let \(H\) be a finite connected free zero-field ferromagnetic Ising graph, with finite positive couplings. Write

\[
G_H(x,y)=\langle\sigma_x\sigma_y\rangle_H,
\qquad M_w=\sum_xw_x\sigma_x,\qquad
V=\langle M_w^2\rangle_H>0,
\qquad F_x=\langle M_w\sigma_x\rangle_H,
\tag{1.1}
\]

where \(w\ge0\) is nonzero. Sample ordered marks \((a,b)\) with probability \(w_aw_bG_H(a,b)/V\), then a current of boundary \(a\triangle b\). Let \(S\) be the vertex set of its odd-edge component containing the marked vertex \(a\). If \(a\ne b\), parity forces \(b\in S\). If \(a=b\), the canceled boundary still retains the marked component, including its marked vertex. Denote this native record law by \(Q_w\).

Independently, repeat the source-pair sampling and add an independent sourceless current on **all of \(H\)**. Let \(K\) be the marked component of the union's positive support. Define

\[
\theta=\mathbb P(S\cap K\ne\varnothing),\qquad
\delta=\frac{3V^2-\langle M_w^4\rangle_H}{2V^2}.
\tag{1.2}
\]

The reviewed finite theorem [native-augmented collision](https://github.com/TheorySwampland/ising-model/blob/21bffd256553e5c1d07b0ba5a71c80418b238a84/research/critical-3d-ising-conformal-limit-2/msg/native-augmented-collision.md) gives

\[
0\le\delta\le\theta\le2\delta-\delta^2\le2\delta.
\tag{1.3}
\]

This is the only nontrivial comparison of the two component laws used below. Its finite-graph proof was adopted in this unit's `review-native-collision-and-occupation.md`. In particular, a lower bound for \(\theta\) gives a lower bound for the physical fourth defect. An intersection of two independently augmented components is not substituted into (1.3).

## 2. A finite capacity inequality

The same-domain augmented one- and two-visit estimates are

\[
\mathbb P(x\in K)=\frac{F_x^2}{V},\qquad
\mathbb P(x,y\in K)\le\frac{2G_H(x,y)F_xF_y}{V}.
\tag{2.1}
\]

They include repeated marks and repeated query vertices. Their primary source is Aizenman--Duminil-Copin, [arXiv:1912.07973v4, Proposition A.3, (A.10)--(A.13)](https://arxiv.org/html/1912.07973v4#A2). Here they concern finite free graphs; the primary proof itself first works in such graphs. The short argument below also records the normalization and a useful retained correction.

### 2.1 Source switching and the two-visit correction

For fixed marks \(a,b\), switching gives

\[
\begin{aligned}
G_H(a,b)\,
 \mathbb P^{ab,\varnothing}(x\in K_a)
 &=G_H(a,x)G_H(x,b),\\
G_H(a,b)\,
 \mathbb P^{ab,\varnothing}(x,y\in K_a)
 &=G_H(a,x)G_H(x,b)
   \mathbb P^{ax,xb}(x\leftrightarrow y).
\end{aligned}
\tag{2.2}
\]

Connection on the right uses the sum of its two indicated currents. For the second line, the switched source pairs share \(x\), so their union connects both original marks to \(x\) automatically.

For completeness, the same-domain comparison needed at this step can be proved by exploring the full union component \(C_y\) of \(y\) under two sourceless currents. On \(x\notin C_y\), set

\[
\alpha=\frac{G_{H\setminus C_y}(a,x)}{G_H(a,x)},\qquad
\gamma=\frac{G_{H\setminus C_y}(x,b)}{G_H(x,b)},
\tag{2.3}
\]

where a ratio is zero when its other endpoint belongs to \(C_y\). GKS monotonicity gives \(0\le\alpha,\gamma\le1\). Conditional on each complete internal component record, the exterior-current sums show that the densities for source pairs \((ax,xb)\), \((ax,\varnothing)\), \((\varnothing,xb)\), relative to the double-sourceless record law, are respectively \(\alpha\gamma,\alpha,\gamma\). The ratios include the exterior partition functions, which cancel against the reference record weight. Since \(\alpha\gamma\ge\alpha+\gamma-1\), integration gives

\[
\mathbb P^{ax,xb}(x\leftrightarrow y)
\le
\mathbb P^{ax,\varnothing}(x\leftrightarrow y)
+\mathbb P^{\varnothing,xb}(x\leftrightarrow y)
-\mathbb P^{\varnothing,\varnothing}(x\leftrightarrow y).
\tag{2.4}
\]

If \(x=y\), the nonconnection event used in this proof is empty and (2.4) holds with equality. If \(a=x\) or \(b=x\), the corresponding canceled switched source pair makes its ratio in (2.3) equal to one on that event. If instead the original marks coincide at \(a=b\ne x\), then \(\alpha=\gamma\), with both still in \([0,1]\); they need not equal one. The same product inequality applies in every case, so no distinctness assumption is needed. The first line of (2.2), including the double-sourceless case, then bounds its second line. Smearing with the original weights \(w_aw_b/V\) proves (2.1), and in fact gives

\[
\mathbb P(x,y\in K)
\le
\frac{2G_H(x,y)F_xF_y-G_H(x,y)^2F_x^2}{V}.
\tag{2.5}
\]

Switching the roles of \(x,y\) permits \(F_x^2\) in the subtraction to be replaced by \(\max\{F_x^2,F_y^2\}\). No three-visit or higher random-walk-type bound is inferred from this calculation.

### 2.2 Capacity conditional on the native record

For a vertex set \(T\), define the nonnegative weighted capacity

\[
\operatorname{Cap}_{G_H}(F;T)
=\sup_{\substack{v\ge0,\ v\ne0\\\operatorname{supp}v\subseteq T}}
 \frac{(\sum_xF_xv_x)^2}
      {\sum_{x,y}v_xG_H(x,y)v_y},
\qquad \operatorname{Cap}_{G_H}(F;\varnothing)=0.
\tag{2.6}
\]

The denominator is positive for nonzero nonnegative \(v\), since \(G_H(x,x)=1\) and all entries are nonnegative. The usual covariance Cauchy--Schwarz inequality also gives \(\operatorname{Cap}_{G_H}(F;T)\le V\).

Condition on a complete native record with vertex set \(S\). For any admissible \(v\), let

\[
Z=\sum_{x\in S}\frac{v_x}{F_x}\mathbf1_{\{x\in K\}}.
\]

All \(F_x\) are positive in the finite connected graph considered here. Equation (2.1) gives

\[
\mathbb E Z=\frac{F\cdot v}{V},\qquad
\mathbb E Z^2\le\frac{2}{V}v^{\mathsf T}G_Hv.
\]

The second-moment inequality \(\mathbb P(Z>0)\ge(\mathbb EZ)^2/ \mathbb EZ^2\), followed by the supremum over \(v\), proves

\[
\boxed{
\mathbb P(K\cap S\ne\varnothing\mid S)
\ge\frac{\operatorname{Cap}_{G_H}(F;S)}{2V},\qquad
\delta\ge\frac{1}{4V}
 \mathbb E_{Q_w}\operatorname{Cap}_{G_H}(F;S).
}
\tag{2.7}
\]

The choice of \(v\) can depend on the native record because \(K\) is independent of it. There is no change to the native sampling law. The supremum is measurable: on a finite graph it is the maximum over the compact simplex \(\sum_xv_x=1\) within each possible \(S\).

One may retain (2.5). Define the entrywise kernel \(L_H(x,y)=2G_H(x,y)-G_H(x,y)^2\). Symmetrizing its subtracted term and using \((F_x/F_y+F_y/F_x)/2\ge1\) gives \(\mathbb EZ^2\le V^{-1}v^{\mathsf T}L_Hv\). Consequently

\[
\mathbb P(K\cap S\ne\varnothing\mid S)
\ge\frac{\operatorname{Cap}_{L_H}(F;S)}{V},\qquad
\delta\ge\frac{1}{2V}\mathbb E\operatorname{Cap}_{L_H}(F;S).
\tag{2.8}
\]

Capacity with \(L_H\) has the definition (2.6) with its denominator replaced. Its entries satisfy \(G_H\le L_H\le2G_H\), so its nonnegative quadratic denominator is positive; no positive semidefiniteness of \(L_H\) is asserted or needed. Formula (2.8) improves (2.7), but the simpler (2.7) suffices for every spatial bound below.

## 3. A connected path supplies capacity

Now let \(H\) be a finite free subgraph of the nearest-neighbor cubic lattice, with its critical coupling, and let \(G(z)\) denote the prescribed infinite critical free-state two-point function. Define

\[
\Gamma(j)=\sup_{|z|_\infty\ge j}G(z),\qquad
\mathscr R(d)=1+2\sum_{j=1}^{d}\Gamma(j),\qquad
\lambda(d)=\frac{d+1}{\mathscr R(d)}
\quad(d\in\mathbb Z_{\ge0}).
\tag{3.1}
\]

In particular, \(\mathscr R(0)=\lambda(0)=1\). Finite free correlations satisfy \(G_H(x,y)\le G(y-x)\).

Suppose a nearest-neighbor connected set \(S\) contains \(a,b\), and put \(d=|a-b|_\infty\). Select any path in \(S\) from \(a\) to \(b\), and let \(x_j\) be its first vertex on the shell \(|x-a|_\infty=j\), for \(j=0,\ldots,d\). These vertices exist because one lattice edge changes that radius by at most one. Their radial labels imply

\[
|x_i-x_j|_\infty\ge|i-j|.
\tag{3.2}
\]

If \(F_x\ge F_*\) throughout \(a+\Lambda_d\), the test \(v=\mathbf1_{\{x_0,\ldots,x_d\}}\) gives

\[
\begin{aligned}
\sum_{i,j=0}^dG_H(x_i,x_j)
&\le(d+1)+2\sum_{j=1}^d(d+1-j)\Gamma(j)\\
&\le(d+1)\mathscr R(d),\\
\operatorname{Cap}_{G_H}(F;S)
&\ge F_*^2\lambda(d).
\end{aligned}
\tag{3.3}
\]

No assertion that the whole native component stays in this ball is required. Only the selected initial shell vertices do. For repeated marks \(a=b\), select the single marked vertex and (3.3) remains valid with \(d=0\).

The native component in §1 satisfies precisely this connectivity hypothesis. This observation uses its unaltered odd graph and requires neither an added sourceless current nor a growing-window IIC estimate.

## 4. An actual all-scale source-distance lower bound

Let \(f\in\mathcal S(\mathbb R^3)\) be fixed, nonnegative and nonzero. For real \(N>0\), set

\[
w_{N,x}=f(x/N),\quad
V_{f,N}=\Big\langle\Big(\sum_xw_{N,x}\sigma_x\Big)^2\Big\rangle,
\quad
\delta_{f,N}
=\frac{3V_{f,N}^2-
\langle(\sum_xw_{N,x}\sigma_x)^4\rangle}{2V_{f,N}^2},
\quad \chi_R=\sum_{|z|_\infty\le R}G(z).
\tag{4.1}
\]

Each lattice source is absolutely summable. It is nonzero for all sufficiently large \(N\), as follows from the positive cube used below. The normalized Binder defect is \(B_{f,N}=2\delta_{f,N}\).

The already audited native MMS and infrared inputs give

\[
G(z)\le\frac{C}{1+|z|_\infty},\qquad
\chi_L\le C(L/K)^2\chi_K\quad(L\ge K\ge1),\qquad
V_{f,N}\le C_fN^3\chi_{\lfloor N\rfloor}.
\tag{4.2}
\]

The sliding comparison is from Aizenman--Duminil-Copin, [Theorem 5.6](https://arxiv.org/html/1912.07973v4#S5.Thmtheorem6). The last bound follows by summing the Schwartz autocorrelation envelope \(\sum_x|f(x/N)f((x+z)/N)|\le C_{f,s}N^3(1+|z|/N)^{-s}\) in displacement shells and using the middle bound, with \(s>2\). These facts were proved and audited for this state in `gaussian-dilation-sign-diagnostics.md`, §2. Only their displayed direction is used: a fixed smaller radius retains a fixed fraction of \(\chi_N\). No small-radius upper fraction is inferred.

Choose \(u\in\mathbb R^3\), \(0<\rho<1\), and \(m>0\) so that

\[
f\ge m\quad\hbox{on }u+[-8\rho,8\rho]^3.
\tag{4.3}
\]

Put \(R=\lfloor\rho N\rfloor\), and let \(I_N=\{a\in\mathbb Z^3:|a-Nu|_\infty\le\rho N\}\). For large real \(N\), \(|I_N|\ge c_fN^3\) and \(\chi_R\ge c_f\chi_{\lfloor N\rfloor}\), by (4.2), including integer rounding. If \(a\in I_N\) and \(z\in\Lambda_R\), both source sites \(a,b=a+z\) lie in the positive cube. Every selected path vertex in \(a+\Lambda_{|z|_\infty}\) and its translate by any element of \(\Lambda_R\) also lies in that cube. Therefore the infinite source field has the deterministic lower bound

\[
F_x=\sum_yw_{N,y}G(y-x)\ge m\chi_R
\tag{4.4}
\]

at all these possible path vertices.

### 4.1 Finite outer boxes first

Fix \(N\). In a finite outer free box \(H_L\), use the original source restricted to \(H_L\). Denote its moments and source field by \(V_L,F_{L,x}\). For every fixed site, \(F_{L,x}\uparrow F_x\); finite two-point functions increase to \(G\), and absolute summability of the source gives convergence of its moments through degree four. There are only finitely many possible path vertices used in (4.4), regardless of the sampled native record. Hence for all sufficiently large \(L\), with this threshold allowed to depend on \(N\),

\[
F_{L,x}\ge\tfrac12m\chi_R
\tag{4.5}
\]

on that deterministic finite set. Also \(V_L\le V_{f,N}\).

Conditioning on the ordered marks, (3.3) holds for every native record. Average over just the pairs \(a\in I_N\), \(b=a+z\), \(z\in\Lambda_R\), which have \(w_aw_b\ge m^2\). Equations (2.7) and (4.5) give in the genuine finite experiment

\[
\delta_L\ge
\frac{m^4\chi_R^2}{16V_L^2}
\sum_{a\in I_N}\sum_{z\in\Lambda_R}
 G_{H_L}(a,a+z)\lambda(|z|_\infty).
\tag{4.6}
\]

The right side is a deterministic finite sum. Let \(L\to\infty\) at this fixed \(N\). Moment convergence gives \(\delta_L\to\delta_{f,N}\), and every summand converges to \(G(z)\). Thus (4.6), \(|I_N|\ge c_fN^3\), the variance upper bound and the fixed-radius susceptibility comparison prove

\[
\boxed{
\delta_{f,N}\ge
\frac{c_f}{N^3}
\sum_{|z|_\infty\le\lfloor\rho N\rfloor}
G(z)\,
\frac{1+|z|_\infty}
 {1+2\sum_{j=1}^{|z|_\infty}\Gamma(j)}
}
\tag{4.7}
\]

for all sufficiently large real \(N\). The constants depend on \(f\) and on the critical model, but not on \(N\).

The proof takes no limit of a nonlocal current event. It needs no native-component localization theorem, no source-scale/outer-volume interchange, and no finite-box lower correlation bound uniform as \(N\to\infty\). The finite comparison is applied before passing to the original infinite-state moments.

## 5. Unconditional quantitative consequences

### 5.1 Susceptibility and an intrinsic separation scale

The infrared bound gives

\[
\mathscr R(d)\le C\log(2+d),\qquad
\chi_r\le C_0(1+r)^2.
\tag{5.1}
\]

At \(R=\lfloor\rho N\rfloor\), choose \(r=\lfloor\varepsilon\sqrt{\chi_R}\rfloor\), with fixed \(\varepsilon>0\) sufficiently small. Since \(\chi_R\to\infty\), for large \(N\) this choice satisfies \(1\le r\le R\) and \(\chi_r\le\chi_R/2\). Indeed, both assertions follow from the second inequality in (5.1) after reducing \(\varepsilon\). The function \((d+1)/\log(2+d)\) is increasing for \(d\ge0\). Applying (4.7) just to the displacements \(r<|z|_\infty\le R\) therefore gives

\[
\boxed{
\delta_{f,N}\ge
c_f\frac{\chi_{\lfloor N\rfloor}^{3/2}}
 {N^3\log(2+\chi_{\lfloor N\rfloor})}.
}
\tag{5.2}
\]

Equivalently, in the actual source-pair law, a fixed positive fraction of the pairs with their first endpoint in the positive plateau have separation at least \(c_f\sqrt{\chi_N}\) while staying within a fixed source-scale radius. This is a derived intrinsic distance, not an assumed positive fraction at distance proportional to \(N\).

### 5.2 The strict axial input gives \(N\delta_{f,N}\to\infty\)

Write \(q(n)=G(ne_1)\). MMS gives \(q(|z|_1)\le G(z)\le q(|z|_\infty)\). On the outer half of \(\Lambda_R\), therefore, \(G(z)\ge q(3R)\). There are at least \(cR^3\) such displacements, and their path weight in (4.7) is at least \(cR/\log(2+R)\). It follows that

\[
\boxed{
\delta_{f,N}\ge c_f\frac{Nq(3\lfloor\rho N\rfloor)}{\log(2+N)}.
}
\tag{5.3}
\]

The already audited theorem [strict axial logarithmic growth](https://github.com/TheorySwampland/ising-model/blob/f0b3f4bdf6165b10c6b543626709258e0f2dc13d/research/critical-3d-ising-conformal-limit-2/msg/axial-logarithmic-growth.md) proves, in this exact critical free state,

\[
\frac{n^2q(n)}{\log n}\longrightarrow\infty
\quad\hbox{along all integers }n\to\infty.
\tag{5.4}
\]

Its proof uses the native axial positive transfer measure, the critical Duminil-Copin--Panis reflected inequality, and the sliding infrared bound. This unit independently reviewed that proof in its source and even-local-field audits. Applying it at \(n=3\lfloor\rho N\rfloor\) in (5.3) proves

\[
\boxed{N\delta_{f,N}\longrightarrow\infty
\quad(N\to\infty\hbox{ through all positive real values}).}
\tag{5.5}
\]

This consequence uses (5.3) directly. The lower bound \(\chi_N/(N\log N)\to\infty\), inserted into (5.2) alone, would not suffice to prove (5.5).

### 5.3 A quantitative low-zero consequence

For the variance-one scalar source \(Y_{f,N}=M_{w_N}/\sqrt{V_{f,N}}\), use the reviewed Lee--Yang coordinates

\[
\mathbb Ee^{zY_{f,N}}
=e^{g_Nz^2/2}\prod_{j\ge1}(1+p_{j,N}z^2/2),\qquad
p_{1,N}\ge p_{2,N}\ge\cdots\ge0,\qquad
g_N+\sum_jp_{j,N}=1.
\tag{5.6}
\]

The fourth-cumulant identity gives \(B_{f,N}=3\sum_jp_{j,N}^2=2\delta_{f,N}\). Since \(\sum_jp_{j,N}^2\le p_{1,N}\sum_jp_{j,N}\le p_{1,N}\),

\[
p_{1,N}\ge\frac23\delta_{f,N},\qquad
Np_{1,N}\longrightarrow\infty.
\tag{5.7}
\]

In particular the smallest positive imaginary zero has finite distance \(r_{1,N}=\sqrt{2/p_{1,N}}\) for all large \(N\), and

\[
\boxed{r_{1,N}=o(\sqrt N).}
\tag{5.8}
\]

More explicitly, (5.2) implies \(r_{1,N}\le C_fN^{3/2}\sqrt{\log(2+\chi_N)}/\chi_N^{3/4}\). The canonical representation and moment passage for actual positive Schwartz probes are established in this unit's `lee-yang-coordinates.md`; no factor of the canonical product is individually called a moment generating function here.

The rate (5.8) still allows \(r_{1,N}\to\infty\). Thus it is not a non-Gaussian anchor and gives no low-zero convergence or velocity control.

### 5.4 Stronger growth from the third radial moment

The companion proof [strict growth of weighted radial moments](weighted-radial-moment-growth.md) extends the first unit's earlier susceptibility-growth mechanism and proves, in the actual model,

\[
A_3(L):=\sum_{k=0}^{\lfloor L\rfloor}(k+1)^3q(k),\qquad
\frac{A_3(L)}{L^{9/4}}\longrightarrow\infty.
\tag{5.9}
\]

The source-distance sum in (4.7) controls this moment. On the shell \(|z|_\infty=j\), MMS gives \(G(z)\ge q(3j)\), the number of vertices is at least \(c(j+1)^2\), and the path numerator is \(j+1\). To compare to \(A_3\), group its index into blocks \(3j\le k\le3j+2\). Within each block, \(q(k)\le q(3j)\) and \((k+1)^3\le C(j+1)^3\). The first three terms can be absorbed by the \(z=0\) contribution. With a smaller fixed \(\rho'>0\), every remaining block is covered by a shell in (4.7). Thus (5.1) gives

\[
\delta_{f,N}\ge
\frac{c_fA_3(\rho'N)}{N^3\log(2+N)}.
\tag{5.10}
\]

Consequently the stronger unconditional conclusions are

\[
\boxed{
N^{3/4}\log(2+N)\,\delta_{f,N}\longrightarrow\infty,
\qquad
r_{1,N}=o\!\left(N^{3/8}\sqrt{\log(2+N)}\right).
}
\tag{5.11}
\]

The second assertion uses (5.7). The proofs of (5.2) and (5.3) remain useful separate bounds expressed in the actual susceptibility and axial correlation. Equations (5.9)--(5.11) do not convert either integrated radial growth or a zero-escape rate into a positive limiting Binder defect.

## 6. Conditional power-envelope improvement

Assume additionally, and only in this section, that for fixed \(1<p\le3/2\)

\[
c(1+|z|_\infty)^{-p}\le G(z)
\le C(1+|z|_\infty)^{-p}\quad(z\in\mathbb Z^3).
\tag{6.1}
\]

Because \(p>1\), the upper bound makes \(\mathscr R(d)\) uniformly bounded. The outer half-shell in (4.7) contributes at least \(cN^3N^{-p}N\). Consequently

\[
\boxed{
\delta_{f,N}\ge c_fN^{1-p},\qquad
B_{f,N}\ge2c_fN^{1-p},\qquad
p_{1,N}\ge c_f' N^{1-p},\qquad
r_{1,N}\le C_fN^{(p-1)/2}.
}
\tag{6.2}
\]

This proof uses neither a bubble estimate nor a native mass lower bound. It is therefore a different certificate from the existing native mass/response/boundary-energy bounds. Those certificates can be retained simultaneously; (6.2) does not claim to dominate every previous bound for every \(p\), notably near \(p=3/2\), where logarithmic bounds may be stronger.

If a uniform two-sided envelope with \(p=1\) is supplied instead, the harmonic path energy gives only \(\delta_{f,N}\ge c_f/\log N\) by this method. Summability of the axial majorant at \(p>1\) is the precise reason for the different denominator in (6.2).

## 7. The remaining capacity threshold and its geometric obstruction

Define the unweighted nonnegative capacity

\[
\operatorname{Cap}_{G}(T)
=\sup_{\substack{v\ge0,\ v\ne0\\\operatorname{supp}v\subseteq T}}
\frac{(\sum_xv_x)^2}{v^{\mathsf T}Gv}.
\tag{7.1}
\]

Under (6.1), in a fixed source-scale region where \(F_x\asymp N^{3-p}\) and \(V\asymp N^{6-p}\), (2.7) shows that a positive-probability native capacity of order \(N^p\) would give a positive fourth defect. The crossing path supplies only order \(N\). Thus the missing estimate concerns how the actual native component spreads beyond one crossing path. It is not a missing identification of its law with the augmented component law.

Even if a native component has order \(N^p\) vertices, that mass together with connected macroscopic diameter does not by itself guarantee the required capacity. This statement needs no native mass theorem. Here is an explicit admissible geometry. Let \(r\asymp N^{p/3}\), taking an even integer side length. The nearest-neighbor grid cube of that side has a Hamiltonian cycle: make a serpentine cycle in each even-sided two-dimensional layer, reserving the first column for its return, and splice the layer cycles successively by removing matching horizontal edges and adding the two vertical edges at their endpoints. Two disjoint choices of matching edges alternate between successive layers, so previously used splice edges are not reused. Attach a straight path of length comparable to \(N\) at one cycle vertex \(a\), directed out of the cube and ending at \(b\). The resulting occupied edge set has odd degree exactly at \(a,b\), is connected, and is therefore a permissible native parity component. Its vertex set \(T_N\) satisfies

\[
|T_N|\asymp N^p,\qquad |a-b|_\infty\asymp N.
\tag{7.2}
\]

Nonnegative-kernel capacity is subadditive over unions. Indeed, partition a nonnegative test between disjoint pieces of a cover; discarding nonnegative cross terms and applying Cauchy--Schwarz to their masses bounds the resulting quotient by the sum of the two capacities. The diagonal gives \(\operatorname{Cap}_{G}(P)\le|P|\) for a path \(P\). The lower half of (6.1), applied to any two cube vertices, gives \(\operatorname{Cap}_{G}(\Lambda_r)\le Cr^p\). Hence

\[
\operatorname{Cap}_{G}(T_N)
\le CN+Cr^p
\le C\bigl(N+N^{p^2/3}\bigr)
\le C'N\qquad(1<p\le3/2).
\tag{7.3}
\]

Conversely the straight path itself has capacity at least \(cN\) under the summable upper envelope, by (3.3) with constant potential. Thus this example has capacity of order \(N\), despite (7.2). Its edge configuration has positive weight in each containing finite graph. No lower bound on the probability of these configurations under the critical native source law is claimed. The example disproves only a deterministic capacity inference from native admissibility, mass and diameter; it does not rule out a probabilistic capacity theorem for the actual model.

Fixed-window IIC convergence can describe the native component near a fixed source. It supplies no growing-window capacity quantile or rate in (7.1) on its own. Similarly, the existing survival-weighted occupation theorem concerns specified augmented or mixed components under their retained survival weights. The capacity argument above does not remove those weights or promote those occupation estimates to native mass or native capacity. Establishing the additional macroscopic spreading, or a different positive-contact estimate, is the remaining non-Gaussian-anchor problem.

## 8. Provenance and scope ledger

* The component-law comparison (1.3) is the already adopted finite peer theorem at the pinned research head. Its hypotheses and its native/augmented distinction are retained exactly.

* The primary augmented visit theorem is finite, same-domain Aizenman--Duminil-Copin Proposition A.3. Equations (2.2)--(2.5) rederive the two-visit step and preserve its subtraction term.

* The spatial infrared, sliding, and MMS statements concern the original infinite critical free state. They upper-bound the finite path energy; finite lower source estimates are obtained only after fixing \(N\) and increasing the outer box.

* Strict axial growth (5.4) is the independently reviewed deduction retained in the equal-standing second unit, with its original primary inputs and full proof. It is not quoted as a theorem stated verbatim in the external infrared paper.

* The stronger third-radial-moment input (5.9) has its complete companion proof and the first unit's susceptibility argument explicitly credited. Equations (5.10)--(5.11) retain that dependency separately from the native-current capacity theorem.

* The capacity lower bound, source-distance sum, intrinsic-separation estimate, fourth-defect rate, and low-zero rate are deductions proved in this note. They impose quantitative restrictions on Gaussian convergence but do not exclude it.

### Source table

| Input | Exact source or retained proof | Scope used here |
| --- | --- | --- |
| Augmented one- and two-visit statements | [Aizenman--Duminil-Copin, arXiv:1912.07973v4, Proposition A.3, (A.10)--(A.13)](https://arxiv.org/html/1912.07973v4#A2) | Finite free same-domain currents; the complete two-visit step, marks, and smearing are rederived in §2.1. No higher-visit extension is assumed. |
| MMS axis/direction comparison | [The same primary paper, Proposition 5.1, (5.3)](https://arxiv.org/html/1912.07973v4#S5.SS1) | The original translation-invariant nearest-neighbor infinite state; it gives \(q(|z|_1)\le G(z)\le q(|z|_\infty)\), hence \(\Gamma(j)=q(j)\). |
| Sliding infrared comparison | [The same primary paper, Theorem 5.6, (5.24)](https://arxiv.org/html/1912.07973v4#S5.Thmtheorem6) | All radius ratios in dimension three at the fixed critical coupling. The constant \(\beta_c^{-1}\) is absorbed. MMS and the radius-one case give the spatial upper bound. The paper's main four-dimensional Gaussian theorem is not used. |
| Critical reflected lower inequality | [Duminil-Copin--Panis, arXiv:2404.05700v2, Theorem 1.3, (1.13)](https://arxiv.org/html/2404.05700v2#S1.Thmtheorem3) | Used in the separate radial-growth and strict axial proofs. At criticality its sharp length is infinite; no exponent is assumed. |
| Native/independently augmented comparison | [Second unit, native-augmented collision, pinned published head](https://github.com/TheorySwampland/ising-model/blob/21bffd256553e5c1d07b0ba5a71c80418b238a84/research/critical-3d-ising-conformal-limit-2/msg/native-augmented-collision.md) and this unit's `review-native-collision-and-occupation.md` | Only its genuine finite-graph inequality \(\delta\le\theta\le2\delta-\delta^2\). No limiting nonlocal current event is needed for (4.7). |
| Strict axial logarithmic growth | [Second unit, complete proof at the originally audited source commit](https://github.com/TheorySwampland/ising-model/blob/f0b3f4bdf6165b10c6b543626709258e0f2dc13d/research/critical-3d-ising-conformal-limit-2/msg/axial-logarithmic-growth.md) | All integer scales in the exact critical free state, including the spectral cutoff and source assumptions; used only for (5.5). |
| Schwartz variance envelope | `gaussian-dilation-sign-diagnostics.md`, §2, and `source-audit.md` in this unit | Derived from the native sliding estimate, covariance positivity and a Schwartz convolution bound, for all sufficiently large real meshes. |
| Strict third radial moment | [Companion complete proof](weighted-radial-moment-growth.md) and `review-weighted-radial-moment-full-sequence.md` | The \(r=3\) case of a new extension explicitly crediting the first unit's earlier \(r=2\) susceptibility-growth argument; used in (5.9)--(5.11). |
| Actual positive-source canonical zeros | `lee-yang-coordinates.md` in this unit and its retained Newman primary source | The actual MGF and its fourth cumulant; \(g+\sum p=1\) and nonnegative ordered masses. It supplies no uniform first-zero bound or source-response rate. |
