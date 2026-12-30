# Ghost attachment, raw-pair growth, and the remaining response loss

Date: 2026-10-09, Asia/Shanghai. Unit **Ising 3.3.9**, batch 3.
Author branch: ghost_response. Read-only repository checkpoint:
dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef.

## Result and scope

A positive probability that the first sourced current reaches the ghost is not, by itself, a non-Gaussian mechanism. Its weight includes the increase of the **untruncated** two-point function in the same field. The exact finite decomposition below subtracts that increase before identifying a response loss.

For a finite zero-field ferromagnetic pair-Ising graph and a nonnegative source, put \(V=EM^2\), \(m(h)=E_hM\), \(R(h)=E_hM^2\). Let \(A_1(h)\) be the source-weighted first-current ghost-connection mass, with the actual positive-field untruncated pair weight. Then
\[
\boxed{
R(h)-V\le A_1(h)\le m(h)^2,\qquad
V-\operatorname{Var}_h(M)=B_1(h)+A_{\rm alt}(h),
}
\tag{GR1}
\]
where both terms on the right are nonnegative. The first is an explicit expectation of a deleted-domain pressure ratio under the **zero-field single sourced-current** law:
\[
\boxed{
B_1(h)=V E_{\nu_0}
\left[1-\frac{L_{H\setminus T}(h)}{L_H(h)}\right].
}
\tag{GR2}
\]
Here \(T\) is the complete first-current component of its marked source vertex; the source is restricted, with all its original weights, to the induced complement.

This is a one-current refinement of the continuation question in
[field-screening.md](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/field-screening.md). The stronger full two-current deletion identity already appears as GG8 in the fully read
[Ising 3.3.4 note](https://github.com/TheorySwampland/ising-model/blob/dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/ghost-critical-geometry.md),
Git blob 9e5ec48820dd6140f3dfc435b22e4e8b6488d24b. That identity and its finite proof are reconstructed in Section 4 below; they are attributed input, not a new non-Gaussian criterion.

Two exact consequences explain the importance of retaining the raw-pair growth:

* In **every** Gaussianizing positive-source finite Ising family, \(K=-\kappa_4(M)/V^2\to0\), the first-current ghost-connection probability under the actual raw pair law at \(h=t/\sqrt V\) converges to \(t^2/(1+t^2)>0\).
* Keeping the **original zero-field pair law** does not rescue a bare connection criterion. A fully derived high-temperature Curie--Weiss family has \(K\to0\), while that probability converges to \(\beta t^2/(\beta+t^2)>0\), for every fixed \(0<\beta<1\) and \(t>0\).

The Curie--Weiss and dimer graphs below are finite pair-Ising calibrations. They are not the prescribed three-dimensional nearest-neighbor critical graph and do not refute any statement with an additional proved geometric hypothesis for that graph. No new positive critical amplitude is obtained here.

## 1. Finite graph and both pair laws

Let \(H=(\mathcal V,\mathcal E)\) be a finite graph with finite \(J_e\ge0\).
The zero-field free measure is proportional to
\(\exp(\sum_eJ_e\sigma_{e_-}\sigma_{e_+})\).
Fix \(w_x\ge0\), not all zero, and write
\[
M_A=\sum_{x\in A}w_x\sigma_x,\qquad
L_A(h)=E_Ae^{hM_A},\qquad
V_A=E_AM_A^2.
\tag{GR3}
\]
Every \(A\subseteq\mathcal V\) is induced, has free boundary, keeps the original internal couplings, and uses the original restricted weights. Set \(L_\varnothing=1\), \(V_\varnothing=0\). Unsubscripted \(M,V,L\) refer to \(H\). The actual local field is \(g_x=hw_x\); no inverse-temperature factor is absorbed into \(h\). All real-field current statements use \(h\ge0\).

For an integer current \(n\), its weight is
\[
\mathsf w_J(n)=\prod_e\frac{J_e^{n_e}}{n_e!},\qquad
\partial n=\{x:\text{the incident total is odd}\}.
\]
Write \(Z_H(A)=\sum_{\partial n=A}\mathsf w_J(n)\).
The normalized current law is \(\mathbb P_H^A\), when \(Z_H(A)>0\).
Adding a ghost \(\mathfrak g\) with coupling \(hw_x\) gives \(H_h\).
For a repeated ordered mark \(x=y\), \(x\triangle y=\varnothing\), but its marked vertex is retained when taking a component.

Taylor expansion of every edge exponential and summation over spins give
\[
Z_{H_h}(\varnothing)=Z_H(\varnothing)L_H(h),\qquad
G_h(x,y):=E_h\sigma_x\sigma_y
=\frac{Z_{H_h}(x\triangle y)}{Z_{H_h}(\varnothing)},
\tag{GR4}
\]
and
\[
E_h\sigma_x=
\frac{Z_{H_h}(\{x,\mathfrak g\})}{Z_{H_h}(\varnothing)}.
\]
These identities also fix all spin factors in the subsequent component calculation.

The two ordered-mark distributions are
\[
\pi_0(x,y)=\frac{w_xw_yG_0(x,y)}V,\qquad
\pi_h(x,y)=\frac{w_xw_yG_h(x,y)}{R(h)},
\quad R(h)=E_hM^2.
\tag{GR5}
\]
Terms with a zero numerator are omitted. In a disconnected physical graph, \(G_0(x,y)\) can vanish while \(G_h(x,y)>0\); this distinction matters in the dimer example. Under \(\nu_0\), draw the marks from \(\pi_0\), then one zero-field current with sources \(x\triangle y\), and set \(T=T_x(n)\). Thus \(\nu_0\) is not the sourced-plus-vacuum law \(Q\) in Section 4.

The external current convention is Ott,
[arXiv:1810.06869v2](https://arxiv.org/pdf/1810.06869),
version dated 26 June 2019, Sections 2.2--2.4, printed pages 5--7.
The current definition, expansion, switching statement and complete displayed deduction of the truncated two-point identity were read. Ott states the general switching lemma with a reference rather than giving its combinatorial proof there. The special switching needed here is proved next, so no unread general proof is used as an additional input.

## 2. Switching and the single-current deletion identity

### 2.1. The exact ghost weight

For fixed marks with \(G_h(x,y)>0\), draw independent
\[
n\sim\mathbb P_{H_h}^{x\triangle y},
\qquad q\sim\mathbb P_{H_h}^{\varnothing}.
\]
The relevant switching identity, including repeated marks, is
\[
G_h(x,y)\,
\mathbb P_{H_h}^{x\triangle y,\varnothing}
(x\leftrightarrow\mathfrak g\text{ in }n+q)
=E_h\sigma_x\,E_h\sigma_y.
\tag{GR6}
\]

Here is a finite proof. Fix a total current \(N=n+q\) and replace each count \(N_e\) by \(N_e\) distinct copies of its edge. Color the copies according to their first- or second-current allocation. The factor counting these colorings is
\(\prod_e\binom{N_e}{n_e}\), so their common uncolored weight is
\(\prod_eJ_e^{N_e}/N_e!\).
If \(x\leftrightarrow\mathfrak g\) in the fixed multigraph \(N\), select one path by a deterministic rule depending only on \(N\) and switch the colors along it. This is an involution between the source allocations
\[
(x\triangle y,\varnothing)
\quad\text{and}\quad
(y\triangle\mathfrak g,x\triangle\mathfrak g).
\]
In the second allocation, the second current itself has an \(x\)-to-ghost path, so the connection event is automatic. Summing the fiber bijection, then dividing by \(Z_{H_h}(\varnothing)^2\), proves GR6. If \(x=y\), the first allocation is vacuum plus vacuum, and both currents in the second allocation have sources \(\{x,\mathfrak g\}\); the same involution applies. Vanishing source partitions can be handled in the unnormalized identity before division.

Consequently
\[
\operatorname{Cov}_h(\sigma_x,\sigma_y)
=G_h(x,y)\,
\mathbb P_{H_h}^{x\triangle y,\varnothing}
(x\not\leftrightarrow\mathfrak g\text{ in }n+q).
\tag{GR7}
\]

### 2.2. Complete first-current component

For the **first current alone**, the exact deletion formula is
\[
\boxed{
G_h(x,y)\,
\mathbb P_{H_h}^{x\triangle y}
(x\not\leftrightarrow\mathfrak g)
=
G_0(x,y)\,
E_{\mathbb P_H^{x\triangle y}}
\frac{L_{H\setminus T_x(n)}(h)}{L_H(h)}.
}
\tag{GR8}
\]
The right side is declared zero when \(G_0(x,y)=0\). In that case a positive-field source current must reach the ghost: otherwise its physical source component would connect \(x\) to \(y\), contrary to the vanishing zero-field pair partition.

To prove GR8 when \(G_0(x,y)>0\), let \(c_{x,y}(T)\) be the sum of weights of currents on \(H[T]\) with sources \(x\triangle y\), for which the marked component is all of \(T\). The set \(T\) contains \(x,y\) when they are distinct; for repeated marks it contains the retained marked vertex and its internal current is sourceless.

On \(x\not\leftrightarrow\mathfrak g\), every first-current edge crossing from \(T\) to its physical complement is zero, as is every ghost edge incident to \(T\). The current inside \(T\) contributes \(c_{x,y}(T)\). The entire remaining current is sourceless on the augmented induced complement, giving
\[
\sum_{\partial n=x\triangle y}
\mathsf w(n)\mathbf1_{\{x\not\leftrightarrow\mathfrak g\}}
=\sum_Tc_{x,y}(T)Z_{H\setminus T}(\varnothing)
L_{H\setminus T}(h).
\tag{GR9}
\]
At zero field the corresponding component mass is
\[
\mathbb P_H^{x\triangle y}(T_x=T)
=\frac{c_{x,y}(T)Z_{H\setminus T}(\varnothing)}
{Z_H(x\triangle y)}.
\]
Substitution of GR4 gives GR8. No independent current has been inserted into this argument.

For each deterministic \(T\), nonnegative source coefficients and zero-field GKS imply
\[
1\le L_{H\setminus T}(h)\le L_H(h),\qquad h\in\mathbb R.
\tag{GR10}
\]
For clarity, expand the even moments of the restricted source into spin monomials. Adding the removed edges increases those even spin moments by GKS; adding the omitted nonnegative weights also increases the moment polynomial, since every zero-field even correlation is nonnegative. This proves the coefficientwise inequality. The same argument gives \(0\le V_{H\setminus T}\le V\).

## 3. The positive remainder after raw-pair growth

Define the finite, unnormalized masses
\[
\begin{aligned}
A_1(h)&=\sum_{x,y}w_xw_yG_h(x,y)
\mathbb P_{H_h}^{x\triangle y}(x\leftrightarrow\mathfrak g),\\
A_{\rm all}(h)&=\sum_{x,y}w_xw_yG_h(x,y)
\mathbb P_{H_h}^{x\triangle y,\varnothing}
(x\leftrightarrow\mathfrak g\text{ in }n+q),\\
A_{\rm alt}(h)&=\sum_{x,y}w_xw_yG_h(x,y)
\mathbb P_{H_h}^{x\triangle y,\varnothing}
(x\not\leftrightarrow\mathfrak g\text{ in }n,\
 x\leftrightarrow\mathfrak g\text{ in }n+q).
\end{aligned}
\tag{GR11}
\]
All are nonnegative and \(A_{\rm all}=A_1+A_{\rm alt}\).
GR6 gives \(A_{\rm all}=m(h)^2\). Summing GR8 gives
\[
R(h)-A_1(h)
=V E_{\nu_0}\frac{L_{H\setminus T}(h)}{L_H(h)}
=V-B_1(h).
\tag{GR12}
\]
Since \(R=\operatorname{Var}_h(M)+m^2\), these are the exact identities
\[
\boxed{
A_1(h)=R(h)-V+B_1(h),\qquad
V-\operatorname{Var}_h(M)=B_1(h)+A_{\rm alt}(h).
}
\tag{GR13}
\]
In particular \(A_1\ge R-V\), and \(A_1\le m^2\).
Also \(R\ge V\): adding the nonnegative ghost couplings increases each even spin correlation by zero-field GKS on the augmented graph. Thus \(0\le R-V\le A_1\le m^2\).

This identifies what the first-current probability in F10 of the previous batch still has to do: its **excess over \(R-V\)** supplies a response loss. A lower bound on \(A_1\) alone can be wholly spent on \(R-V\). Dropping the distinction between \(G_h\) and \(G_0\) would erase this budget.

A zero-field lower bound for the first positive remainder is available. Put
\[
a_1=\frac1V E_{\nu_0}(V-V_{H\setminus T}).
\tag{GR14}
\]
The coefficientwise moment comparison in GR10 gives
\[
L_H(h)-L_{H\setminus T}(h)
\ge\frac{h^2}{2}(V-V_{H\setminus T}).
\]
The usual positive-source Gaussian domination \(L_H(h)\le e^{Vh^2/2}\)
therefore yields
\[
\boxed{
\frac{B_1(t/\sqrt V)}V
\ge \frac{t^2}{2}e^{-t^2/2}a_1.
}
\tag{GR15}
\]
This is a finite variance-deletion input expressed in two-point data and the single-current law. It is not an independently proved positive scale bound. Section 4 explains its precise relation to the already known complete two-current loss.

For a geometric lower comparator, put
\[
F_x=(G_0w)_x,\qquad p_x=w_xF_x/V.
\]
Nonnegativity and free-domain monotonicity give
\[
V-V_{H\setminus T}\ge\sum_{x\in T}w_xF_x,\qquad
a_1\ge E_{\nu_0}\sum_{x\in T}p_x.
\tag{GR16}
\]
Indeed, the part of \(V\) with at least one endpoint in \(T\) is
\(2\sum_{x\in T}w_xF_x-\sum_{x,y\in T}w_xw_yG_0(x,y)\),
which is at least the displayed sum; the remaining covariance difference is nonnegative. No lower probability that a single sourced-current component captures a fixed fraction of this original covariance-weighted source mass has been proved here.

## 4. Comparison with the existing full two-current formula

Couple \(\nu_0\) to an independent zero-field vacuum current \(q\) and let
\(K_x\) be the full component of \(x\) in \(n+q\). Thus \(T_x\subseteq K_x\).
This is exactly the law \(Q\) of the cited Ising 3.3.4 GG8, including the original pair weighting and repeated marks.

The proof of GR9 can be repeated with the two colors retained. On
\(x\not\leftrightarrow\mathfrak g\) in their union, both colors have zero crossing counts and zero ghost counts incident to \(K_x\). Each exterior current contributes its own complement partition, so GR7 gives the exact identity
\[
\boxed{
\frac{\operatorname{Var}_h(M)}V
=E_Q\left(\left[\frac{L_{H\setminus K_x}(h)}{L_H(h)}\right]^2\right).
}
\tag{GR17}
\]
The square is inside the expectation. All source weights remain the original \(w\); finite-field endpoint means have not been substituted.

Expanding GR17 at \(h=0\), with
\(D=3V^2-EM^4=-\kappa_4(M)\), gives
\[
\boxed{
E_Q\frac{V-V_{H\setminus K_x}}V=\frac{D}{2V^2}.
}
\tag{GR18}
\]
Indeed, the left side of GR17 is
\(1-Dh^2/(2V)+O(h^4)\), and its integrand is
\(1-(V-V_{H\setminus K_x})h^2+O(h^4)\).

Since \(T_x\subseteq K_x\), GKS gives
\[
0\le a_1\le\frac{D}{2V^2},\qquad
\frac{L_{H\setminus K_x}(h)}{L_H(h)}
\le\frac{L_{H\setminus T_x}(h)}{L_H(h)}\le1.
\tag{GR19}
\]
Thus the existing double-current formula is stronger than the single-current lower bound as a response certificate. In particular, the condition \(a_1\ge c>0\) would itself imply a positive fourth amplitude, but no such condition is supplied by this note. The useful additional conclusion here is the exact identification of raw growth and the finite counterexamples to treating F10's unsubtracted connection probability as sufficient.

## 5. Every Gaussianizing family retains raw-weighted attachment

Write \(K=D/V^2\) and
\[
\mathfrak m(t)=m(t/\sqrt V)/\sqrt V,\qquad
\mathfrak c(t)=\operatorname{Var}_{t/\sqrt V}(M)/V.
\]
The positive-source Lee--Yang product, with the bounded-source proof and field convention retained in real-response.md, gives
\[
0\le t-\mathfrak m(t)\le Kt^3/6,\qquad
0\le1-\mathfrak c(t)\le Kt^2/2,\qquad t\ge0.
\tag{GR20}
\]
The first bound was already derived in that note. For the second, write
\(L(h)=\prod_j(1+b_jh^2)\), \(V=2\sum_jb_j\), \(D=12\sum_jb_j^2\).
Then
\[
V-\partial_h^2\log L(h)
=2\sum_j b_j\frac{3b_jh^2+b_j^2h^4}{(1+b_jh^2)^2}
\le6h^2\sum_jb_j^2=Dh^2/2.
\]
Termwise differentiation is justified locally by \(\sum b_j<\infty\);
the bound \((3s+s^2)/(1+s)^2\le3s\) holds for \(s\ge0\).
Nonnegativity also follows from this same sum.

Combining GR13 and GR20 yields the explicit finite estimates
\[
\boxed{
\begin{aligned}
0&\le t^2-A_1(t/\sqrt V)/V
\le K(t^2/2+t^4/3),\\
0&\le 1+t^2-R(t/\sqrt V)/V
\le K(t^2/2+t^4/3).
\end{aligned}
}
\tag{GR21}
\]
To check the first line, use
\(\mathfrak m^2-(1-\mathfrak c)\le A_1/V\le\mathfrak m^2\)
and \(t^2-\mathfrak m^2\le2t(t-\mathfrak m)\). The second follows from
\(R/V=\mathfrak c+\mathfrak m^2\).

It follows for **any** sequence of finite ferromagnetic pair-Ising graphs and positive sources with \(K\to0\), for each fixed \(t>0\), that
\[
\boxed{
\mathbb E_{\pi_{t/\sqrt V}}
\mathbb P_{H_{t/\sqrt V}}^{x\triangle y}
(x\leftrightarrow\mathfrak g)
=\frac{A_1(t/\sqrt V)}{R(t/\sqrt V)}
\longrightarrow\frac{t^2}{1+t^2}.
}
\tag{GR22}
\]
The same limit holds for the full two-current connection, since its mass is \(m^2\) and \(0\le m^2-A_1\le V-\operatorname{Var}_h(M)\).
Hence a positive raw-weighted connection probability is forced even by a hypothetical Gaussianizing sequence. It cannot contradict that sequence.

GR22 alone is not a statement about the original zero-field mark law \(\pi_0\). Section 7 addresses that separate weighting explicitly.

## 6. Exact dimer current calibration

Take \(n\) independent dimers, source one on every spin, with
\[
r=\tanh J,\qquad c=\operatorname{sech}J,\qquad
v=2(1+r).
\]
For one dimer,
\[
\ell(h)=L_1(h)=\cosh^2h+r\sinh^2h,\qquad
\mu(h)=\ell'(h)/\ell(h).
\tag{GR23}
\]
Thus
\[
V_n=nv,\quad R_n(h)=n\mu'(h)+n^2\mu(h)^2,\quad
K_n=\frac{1+3r}{(1+r)n}.
\tag{GR24}
\]
The fourth-deficit formula follows from \(EM_1^2=v\), \(EM_1^4=4v\) and additivity of fourth cumulants.

The zero-field current on a dimer is especially explicit. For distinct marks its edge count is odd, so its source component is both spins. For a repeated mark it is even; the probability that the count is zero is \(c=1/\cosh J\). The marked component is then a single spin; otherwise it is the entire dimer. Deleting a single spin leaves an independent source spin with MGF \(\cosh h\), whereas deleting both leaves MGF one.

Summing GR8 over the four ordered within-dimer marks gives the exact no-ghost weight
\[
S_1(h)=\frac{v+2c(\cosh h-1)}{\ell(h)}.
\]
Marks in different dimers have zero physical pair partition and force a first-current ghost connection. Consequently
\[
\boxed{
A_{1,n}(h)=R_n(h)-nS_1(h),\qquad
B_{1,n}(h)=n(v-S_1(h)),\qquad
a_{1,n}=\frac{1-2c/v^2}{n}.
}
\tag{GR25}
\]
For the last formula, the weighted sum of deleted variances over the four one-dimer marks is \(v^2-2c\): each diagonal contributes \(c(v-1)+(1-c)v=v-c\), and the two off-diagonals together contribute \(2rv\). This gives the complete cancellation, including the first-current rather than only the double-current connection. At \(h=t/\sqrt{nv}\),
\[
\frac{R_n(h)}{nv}\to1+t^2,\qquad
\frac{A_{1,n}(h)}{nv}\to t^2,\qquad
\frac{B_{1,n}(h)}{nv}
=\frac{t^2}{n}\left(\frac12-\frac c{v^2}\right)+O_t(n^{-2}).
\tag{GR26}
\]
The expansion follows from
\(S_1(h)=v+(c-v^2/2)h^2+O(h^4)\).
Here the original \(\pi_0\) sees only within-dimer marks, so its first-current connection probability tends to zero. The next section supplies a different family for that weighting.

For a new, fully rational finite check take \(e^J=2\), \(e^h=3/2\), so
\(r=3/5\), \(c=4/5\), \(v=16/5\).

| One-dimer quantity | Exact value |
| --- | --- |
| \(\ell(h)\) | \(23/18\) |
| \(\mu(h)\) | \(26/23\) |
| \(R_1(h)\) | \(388/115\) |
| \(\operatorname{Var}_h(M_1)\) | \(5544/2645\) |
| \(S_1(h)\) | \(60/23\) |
| \(A_{1,1}(h)\) | \(88/115\) |
| \(B_{1,1}(h)\) | \(68/115\) |
| \(A_{{\rm alt},1}(h)\) | \(1356/2645\) |

The sum of the last two response-loss terms is
\(584/529=v-\operatorname{Var}_h(M_1)\).
The independent [finite check](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/check/ghost_response.py) sums actual integer-current counts into zero, positive-even and odd edge states, with respective weights
\(1,\cosh J-1,\sinh J\), and compares one- and two-dimer current sums with direct spin enumeration. Its purpose is to check the new component and switching identities, especially repeated marks and different physical components. It does not rerun the previous boundary-tilt calibration.

## 7. Positive attachment under the original zero-field marks

Consider the finite complete-graph Ising family on \(n\) vertices with
\[
J_{ij}=\frac{\beta}{n},\qquad 0<\beta<1\text{ fixed},\qquad
M_n=\sum_{i=1}^n\sigma_i .
\tag{GR27}
\]
Its density with respect to independent symmetric spins is proportional to
\(\exp(\beta M_n^2/(2n))\); the omitted factor \(\exp(-\beta/2)\) is constant. This is a genuine zero-field ferromagnetic pair-Ising family with a declared dimensionless coupling, not a claim about critical lattice temperature.

### 7.1. Complete Gaussian limit proof

Let \(X_n=M_n/\sqrt n\) under the independent-spin reference law.
The elementary Gaussian integral gives, for complex \(s\),
\[
E_{\rm iid}e^{\beta X_n^2/2+sX_n}
=\frac1{\sqrt{2\pi}}\int_{\mathbb R}
e^{-u^2/2}
\cosh\!\left(\frac{\sqrt\beta\,u+s}{\sqrt n}\right)^n\,du.
\tag{GR28}
\]
For real \(u\), the absolute integrand is bounded by
\[
e^{-u^2/2}
\exp\!\left(\frac{(\sqrt\beta\,u+\operatorname{Re}s)^2}{2}\right).
\]
This follows from \(|\cosh(a+ib)|\le\cosh a\) and
\(\log\cosh a\le a^2/2\). For \(s\) in a fixed compact set, the bound has an integrable Gaussian majorant because \(\beta<1\).
The integrand converges locally uniformly in \(s\) to
\(\exp(-u^2/2+(\sqrt\beta\,u+s)^2/2)\).
Dominated convergence, uniformly on compact sets, therefore gives
\[
E_{\rm iid}e^{\beta X_n^2/2+sX_n}
\longrightarrow
(1-\beta)^{-1/2}
\exp\!\left(\frac{s^2}{2(1-\beta)}\right).
\tag{GR29}
\]
The Gaussian integral on the right can first be evaluated for real \(s\) and then continued as an entire identity. Division by the value at \(s=0\), and Cauchy's integral formula for derivatives on a compact complex neighborhood, prove convergence of the tilted MGF and every fixed moment:
\[
\frac{V_n}{n}\longrightarrow\frac1{1-\beta},\qquad
\frac{EM_n^4}{V_n^2}\longrightarrow3,\qquad K_n\longrightarrow0.
\tag{GR30}
\]
This proof is supplied in full; no asymptotic Curie--Weiss theorem is imported.

### 7.2. The actual first-current event

Let \(h_n=t/\sqrt{V_n}\), \(t>0\). Exchangeability and GR20 imply
\[
\begin{aligned}
m_n(h_n)/\sqrt{V_n}&\to t,\\
\operatorname{Var}_{h_n}(M_n)/V_n&\to1,\\
nG_0(i,j)&\to\frac{\beta}{1-\beta}\quad(i\ne j),\\
nG_{h_n}(i,j)&\to\frac{\beta+t^2}{1-\beta}\quad(i\ne j),\\
n(E_{h_n}\sigma_i)^2&\to\frac{t^2}{1-\beta}.
\end{aligned}
\tag{GR31}
\]
For the third line use
\(V_n=n+n(n-1)G_0(i,j)\); for the fourth use the corresponding identity with \(R_n(h_n)\). These formulas include the diagonal contribution and do not approximate it by zero.

Let \(p_{n,\rm off}^{(1)}\) and \(p_{n,\rm diag}^{(1)}\) be the first-current attachment probabilities for distinct and repeated marks, respectively; let \(p^{(\rm all)}\) denote their double-current versions. GR6 gives
\[
p_{n,\rm off}^{(\rm all)}
=\frac{(E_{h_n}\sigma_i)^2}{G_{h_n}(i,j)}
\longrightarrow\frac{t^2}{\beta+t^2},
\qquad
p_{n,\rm diag}^{(1)}
\le p_{n,\rm diag}^{(\rm all)}
=(E_{h_n}\sigma_i)^2\longrightarrow0.
\tag{GR32}
\]
The first-current probability has the same off-diagonal limit. Indeed,
\[
\frac{n(n-1)G_{h_n}(i,j)}{V_n}
\bigl(p_{n,\rm off}^{(\rm all)}
-p_{n,\rm off}^{(1)}\bigr)
\le \frac{A_{\rm alt}(h_n)}{V_n}
\le1-\mathfrak c_n(t)\longrightarrow0,
\]
where the prefactor tends to \(\beta+t^2>0\). Hence
\(p_{n,\rm off}^{(1)}\to t^2/(\beta+t^2)\).

Finally, the original zero-field pair law assigns diagonal mass
\(n/V_n\to1-\beta\) and off-diagonal mass \(1-n/V_n\to\beta\). Thus
\[
\boxed{
E_{\pi_{0,n}}\,
\mathbb P_{H_{h_n}}^{i\triangle j}
(i\leftrightarrow\mathfrak g)
\longrightarrow
\frac{\beta t^2}{\beta+t^2}>0,
\qquad K_n\longrightarrow0.
}
\tag{GR33}
\]
At \(\beta=1/2,t=1\), the limiting first-current connection probability under the original zero-field marks is \(1/3\), despite Gaussianization.
This removes a possible ambiguity in the obstruction: neither changing to raw positive-field marks nor retaining the old marks makes bare attachment a sufficient dimension-independent criterion.

### 7.3. A two-point reference for the original mark law

The original-mark counterexample has a quantitative finite extension.
Keep \(F_x=(G_0w)_x\), \(p_x=w_xF_x/V\), and define the deterministic quantity
\[
q_t=\sum_{\pi_0(x,y)>0}
\pi_0(x,y)\,
\frac{t^2p_xp_y}{\pi_0(x,y)+t^2p_xp_y}.
\tag{GR33a}
\]
It uses only the original covariance and source. It is a weighted overlap of the original correlated pair law \(\pi_0\) with two independent draws from its endpoint marginal \(p\).

Let
\[
p_1^0(t)=E_{\pi_0}
\mathbb P_{H_{t/\sqrt V}}^{x\triangle y}
(x\leftrightarrow\mathfrak g).
\]
Then, for every finite graph and every \(t\ge0\),
\[
\boxed{
-\bigl[t^2-\mathfrak m(t)^2\bigr]
-\bigl[1-\mathfrak c(t)\bigr]
\le p_1^0(t)-q_t
\le1-\mathfrak c(t).
}
\tag{GR33b}
\]
In particular,
\[
\boxed{
|p_1^0(t)-q_t|
\le K(t^2/2+t^4/3).
}
\tag{GR33c}
\]

Here is the complete pointwise comparison. Set \(h=t/\sqrt V\) and
\(m_x=E_h\sigma_x\). The nonnegative-field covariance comparison and its integrated response bound give
\[
0\le C_h(x,y)\le G_0(x,y),\qquad
0\le m_x\le hF_x.
\]
These follow from GHS on the original nonnegative field ray; the already audited DSS covariance maximum gives the same comparison. For a pair with \(g=G_0(x,y)>0\), set
\[
C=C_h(x,y),\qquad a=m_xm_y,\qquad b=h^2F_xF_y.
\]
Thus \(0\le a\le b\), \(0\le C\le g\), and \(C+a=G_h(x,y)\ge g\), the last inequality being raw-correlation GKS. The full double-current attachment probability is \(a/(C+a)\), while its reference is \(b/(g+b)\). Inserting \(a/(g+a)\) between them gives
\[
-\frac{b-a}{g}
\le
\frac{a}{C+a}-\frac{b}{g+b}
\le
\frac{g-C}{g}.
\tag{GR33d}
\]
For the lower bound, the negative difference
\(a/(g+a)-b/(g+b)\) is
\(-g(b-a)/[(g+a)(g+b)]\).
For the upper bound, the positive difference
\(a/(C+a)-a/(g+a)\) is
\(a(g-C)/[(C+a)(g+a)]\).
The stated comparisons follow from \(g+a,g+b\ge g\) and \(C+a\ge g\). They also hold when \(a=0\).

Multiply GR33d by \(\pi_0(x,y)=w_xw_yg/V\) and sum. Since all omitted-pair errors are nonnegative and
\(\sum_xw_xF_x=V\), the full attachment expectation differs from \(q_t\) by a number in
\[
[-(t^2-\mathfrak m(t)^2),\,1-\mathfrak c(t)].
\]
The difference between the full and first-current attachment averages under \(\pi_0\) is nonnegative and bounded above by
\[
\frac1V\sum_{x,y}w_xw_yG_h(x,y)
\,\mathbb P(x\not\leftrightarrow\mathfrak g\text{ in }n,\
x\leftrightarrow\mathfrak g\text{ in }n+q)
=\frac{A_{\rm alt}(h)}V
\le1-\mathfrak c(t),
\]
where \(G_0\le G_h\) justifies changing the weights in this upper bound. This proves GR33b; GR20 and
\(t^2-\mathfrak m^2\le2t(t-\mathfrak m)\) prove GR33c.

For completeness, \(0\le q_t\le t^2/(1+t^2)\). Under \(\pi_0\), the ratio
\(p_xp_y/\pi_0(x,y)\) has mean
\(\sum_{\pi_0>0}p_xp_y\le1\), and \(u\mapsto t^2u/(1+t^2u)\) is increasing and concave. Jensen gives the bound, including disconnected graphs.
In the Curie--Weiss family, the diagonal contribution to \(q_t\) vanishes and its off-diagonal contribution tends to
\(\beta t^2/(\beta+t^2)\), in agreement with GR33.

Thus a Gaussianizing sequence retains the original-mark attachment prescribed by this two-point reference, up to a vanishing error. A positive reference value is compatible with Gaussian response. The comparison supplies a calibration for interpreting a current observation; it does not provide an independent lower bound for the response excess.


## 8. Original critical source and next input

Return to the exact free infinite critical nearest-neighbor state on \(\mathbb Z^3\), with a fixed nonzero \(f\ge0\) in \(C_c^\infty\), \(w_{N,x}=f(x/N)\), and the original \(V_N=EM_N^2\).
For fixed real \(N\) and \(t\), first work in genuine finite outer free boxes \(H\), using the actual field \(h_N=t/\sqrt{V_N}\). The finite source is bounded, so its moments and its tilted expectations converge under the prescribed exhaustion. In particular \(V_{N,H}\to V_N\) and
\(\operatorname{Var}_{H,h_N}(M_N)\to\operatorname{Var}_{h_N}(M_N)\).
The identities above therefore imply, for example,
\[
1-\frac{\operatorname{Var}_{h_N}(M_N)}{V_N}
\ge
\limsup_{H\uparrow\mathbb Z^3}
\frac{B_{1,N,H}(h_N)}{V_{N,H}}.
\tag{GR34}
\]
No infinite ghost partition, unidentified infinite marked-component law, or interchange of source scale with outer exhaustion is needed. The same ordered use is valid for the finite variance-deletion inequalities. A hypothetical \(K_N\to0\) forces both nonnegative terms in GR13, divided by \(V_N\), to vanish after exhaustion, while GR22 still leaves a positive raw-weighted first-current attachment.

The second-batch even-insertion action is \(o(1)\) at this field. The present result explains why replacing that insufficient action by an unrenormalized positive probability of F10 is also insufficient. A useful original-model estimate must control one of the actual excesses in GR13, or a genuinely geometric lower bound for the retained deletion pressure. The existing double-current formula GR17 already supplies the stronger exact response interface; no independent three-dimensional estimate for its macroscopic deletion loss is obtained here.

Neither the dimer nor the complete-graph calibration excludes a geometric mechanism special to \(\mathbb Z^3\). Such a mechanism must account for the original field, source normalization, induced-complement correlations, and the raw two-point growth simultaneously. The full pure-power normalization, all-real-mesh limit, mixed-moment hierarchy, positive non-Gaussian amplitude and complete Möbius covariance remain open.

## 9. Provenance and review boundary

The unit's ENTRY, complete problem, input README, field-screening,
conditional-response and real-response notes were read in full before deriving this note.
The Ising 3.3.4 ghost-critical-geometry note was read in full at the pinned blob above. Only its Section 2 complete-component identity and the elementary \(h^2\) consequence of Section 3 are adopted here, with their finite proof reconstructed in Section 4. Its separate six-leg activity, weighted-clock and reserved-padding claims are not additional premises of this note.

Ott's current expansion and special switching deduction were read at the exact version specified in Section 1. GR6 has a self-contained colored-fiber proof. The single-current deletion formula, its raw-growth split, the universal Gaussianizing limit and the two calibration calculations are proved in this note. Lee--Yang and GKS are used with the same nonnegative-source and finite pair-Ising hypotheses already audited in this unit.

The finite checker is a calibration of the new one-current formula, not a source of the analytic proof or an estimate of critical behavior. An independent root review should be recorded before these conclusions are presented as adopted batch results.


