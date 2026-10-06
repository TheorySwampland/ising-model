# The two-pin covariance residual in the actual Gaussian scale flow

Date: 2026-10-06. Model: the prescribed infinite-volume free, zero-field, nearest-neighbor Ising state on \(\mathbb Z^3\) at \(\beta_c\). This note isolates a positive conditional-Gibbs response which carries the nonintegrable part of the normalized Gaussian fourth-defect flow. It does not identify the scaling exponent or prove a fixed pure-power amplitude.

The finite algebra uses the proved fourth-cumulant matrix theorem and its absolute-field covariance comparison. The scale estimates use only the already established native Gaussian variance comparison, gradient coercivity, Binder lower bound, and susceptibility growth refinement. Other units remain read-only.

## 1. Statement and notation

Write

\[
w_N(x)=e^{-|x|^2/(2N^2)},\qquad
V_N=\mathbb E\left(\sum_xw_N(x)\sigma_x\right)^2,\qquad
b_N=V_N^{-1/2},\qquad f_N=b_Nw_N,
\tag{AP1}
\]

\[
Y_N=\sum_xf_N(x)\sigma_x,\qquad
Z_{i,N}=\sum_xr_{i,N}(x)\sigma_x,\qquad
r_{i,N}(x)=b_N\frac{x_i}{N}w_N(x),\qquad
K_N=\sum_{i=1}^3Z_{i,N}^2.
\tag{AP2}
\]

All scales \(N>0\) are real. Put

\[
B_N=3-\mathbb EY_N^4,\qquad
d_N=-\operatorname{Cov}(K_N,Y_N^2),\qquad
c_N=3-\frac12\partial_{\log N}\log V_N.
\tag{AP3}
\]

The earlier signed-energy theorem proves \(d_N>0\) for every \(N>0\). This note constructs an exact decomposition

\[
\boxed{d_N=P_N+R_N,\qquad P_N\ge0,\quad R_N\ge0.}
\tag{AP4}
\]

The term \(P_N\) is the complete Gram projection onto each pair of marked spins, summed with the actual positive source weights. It has the native scale

\[
\boxed{P_N\asymp\frac{\chi_{\lfloor N\rfloor}}{N^3}}
\qquad(N\text{ sufficiently large}).
\tag{AP5}
\]

The term \(R_N\) is an explicit positive average of the difference between opposite-pin and aligned-pin conditional gradient variances. Moreover,

\[
\boxed{
\int_{N_0}^{\infty}\frac{P_N}{B_N}\,\frac{dN}{N}<\infty.
}
\tag{AP6}
\]

Consequently the complete normalized fourth-defect flow has the sharper form

\[
\boxed{
\partial_{\log N}\log B_N
=4c_N-12\frac{R_N}{B_N}+\epsilon_N,
\qquad
\int_{N_0}^{\infty}|\epsilon_N|\,\frac{dN}{N}<\infty.
}
\tag{AP7}
\]

The long-time mean bounds previously proved for \(d_N/B_N\) hold unchanged for \(R_N/B_N\):

\[
\boxed{
\frac16\le
\liminf_{T\to\infty}\frac1{T-t_0}\int_{t_0}^{T}\frac{R_{e^t}}{B_{e^t}}\,dt
\le
\limsup_{T\to\infty}\frac1{T-t_0}\int_{t_0}^{T}\frac{R_{e^t}}{B_{e^t}}\,dt
\le\frac{49}{144}.
}
\tag{AP8}
\]

Thus the elementary endpoint projection has a summable normalized contribution, whereas the conditional two-pin residual does not. The distinction is an assertion about the specified critical lattice measure.

The positive-source Hölder and exact discrete convolution argument in Section 7 also gives the pointwise bound \(d_N\le C B_N\) for \(N\ge1\), and a Gaussian relative tail for pin locations. It permits localization of a positive normalized budget in a fixed macroscopic ball. Retaining the entire budget modulo an integrable error requires the explicitly stated slowly growing container.

## 2. Exact finite two-pin decomposition

Start with a finite zero-field ferromagnet. Write \(G_{xy}=\mathbb E\sigma_x\sigma_y\), let \(Z=\sum_xr_x\sigma_x\) have arbitrary signed coefficients, and set

\[
s_a=\operatorname{Cov}(Z,\sigma_a),\qquad
T^{ab}(r)=-\kappa_4(Z,Z,\sigma_a,\sigma_b).
\tag{AP9}
\]

For distinct connected marked sites \(a,b\), put \(g=G_{ab}\in(0,1)\). Define

\[
P^{ab}(r)=\frac{2g}{1-g^2}
\left(s_a^2+s_b^2-2g s_as_b\right),
\tag{AP10}
\]

\[
R^{ab}(r)=\frac{1-g^2}{2}
\left[
\operatorname{Var}\!\left(Z\mid\sigma_a=+1,\sigma_b=-1\right)
-
\operatorname{Var}\!\left(Z\mid\sigma_a=+1,\sigma_b=+1\right)
\right].
\tag{AP11}
\]

Then

\[
\boxed{T^{ab}(r)=P^{ab}(r)+R^{ab}(r).}
\tag{AP12}
\]

Here is a direct derivation that retains the conditional means. Let \(A=\mathbb EZ^2\) and \(H=\mathbb E[Z^2\sigma_a\sigma_b]\). Spin-flip symmetry gives

\[
\mathbb E[Z\mid ++]=\frac{s_a+s_b}{1+g},\qquad
\mathbb E[Z\mid +-]=\frac{s_a-s_b}{1-g},
\tag{AP13}
\]

\[
\mathbb E[Z^2\mid ++]=\frac{A+H}{1+g},\qquad
\mathbb E[Z^2\mid +-]=\frac{A-H}{1-g}.
\tag{AP14}
\]

The probabilities of the pinning events are \((1+g)/4\) and \((1-g)/4\). Subtract the squares of (AP13) from (AP14), multiply the difference by \((1-g^2)/2\), and simplify. The result is

\[
R^{ab}(r)=gA+2s_as_b-H-
\frac{2g}{1-g^2}(s_a^2+s_b^2-2g s_as_b),
\]

which proves (AP12), since \(T^{ab}(r)=gA+2s_as_b-H\). The argument also applies when \(Z\) itself contains either marked spin.

Both terms are nonnegative. The first is a positive quadratic form. For the second, delete the pinned vertices. The induced fields on the remaining graph are

\[
h_x^-=J_{xa}-J_{xb},\qquad h_x^+=J_{xa}+J_{xb}\ge|h_x^-|.
\tag{AP15}
\]

The established absolute-field theorem gives \(C^-\succeq C^+\) for the conditional covariance matrices on the remaining spins. Their contraction with the remaining coefficients of \(r\) proves \(R^{ab}(r)\ge0\). The pinned terms of \(Z\) are constants under each conditioning and do not contribute to either variance.

For a repeated mark, spin algebra gives

\[
T^{aa}(r)=2s_a^2,\qquad P^{aa}(r)=2s_a^2,\qquad R^{aa}(r)=0.
\tag{AP16}
\]

If \(a,b\) belong to different positive-coupling components, all three terms vanish by factorization; these cases require no division by \(g\). The given critical nearest-neighbor lattice has \(G_{ab}>0\) for every pair, so the connected case is the one used below.

The expression (AP10) is the full two-mark Gram projection, not only a lower diagonal approximation. Indeed the marked block of \(D^{ab}=-\kappa_4(\sigma,\sigma,\sigma_a,\sigma_b)\) is

\[
2g\begin{pmatrix}1&g\\g&1\end{pmatrix},
\]

and its multiplication against \(r\) gives \(2g(s_a,s_b)^{\mathsf T}\). Its Schur-complement remainder is exactly (AP11).

## 3. The infinite critical state and the actual weighted response

In the fixed nearest-neighbor state, set

\[
g_*=\tanh(6\beta_c)<1.
\tag{AP17}
\]

For distinct \(a,b\), the single-site DLR equation implies

\[
0\le G_{ab}
=\mathbb E\!\left[
\sigma_b\tanh\left(\beta_c\sum_{x\sim a}\sigma_x\right)
\right]\le g_*.
\tag{AP18}
\]

The same bound holds in every finite free box, whose maximum degree is at most six. In particular both pinning probabilities in (AP13)--(AP14) are at least

\[
p_*=(1-g_*)/4>0.
\tag{AP19}
\]

At any fixed \(N\), the vectors \(f_N,r_{i,N}\) belong to \(\ell^1\). Their spin sums are therefore bounded. Free-box local convergence and deterministic \(\ell^1\) source truncation pass their moments, their moments multiplied by either pinning indicator, and the conditional means and variances in (AP11) to the prescribed free state. The denominators have the uniform lower bound (AP19).

The Loewner comparison also passes for each pair of fixed pins and each finitely supported signed source; \(\ell^1\) truncation extends it to the Gaussian gradients. Thus (AP12) and the two nonnegative signs remain valid in the infinite state.

Define \(s_{i,N}(a)=\operatorname{Cov}(Z_{i,N},\sigma_a)\) and

\[
P_N=\sum_{i=1}^3\sum_{a,b}f_N(a)f_N(b)P^{ab}(r_{i,N}),
\qquad
R_N=\sum_{i=1}^3\sum_{a,b}f_N(a)f_N(b)R^{ab}(r_{i,N}).
\tag{AP20}
\]

These sums are finite at each fixed \(N\). For example \(|s_{i,N}(a)|\le\|r_{i,N}\|_1\), the denominator \(1-G_{ab}^2\) is uniformly bounded away from zero for distinct marks by (AP18), and the conditional variances are bounded by \(\|r_{i,N}\|_1^2\). The factors \(f_N(a)f_N(b)\) are summable. Tonelli also applies to each nonnegative series.

Reflection makes \(\operatorname{Cov}(Z_{i,N},Y_N)=0\). Multilinearity of the fourth cumulant therefore gives

\[
d_N
=-\sum_i\kappa_4(Z_{i,N},Z_{i,N},Y_N,Y_N)
=P_N+R_N.
\tag{AP21}
\]

In particular the residual in (AP20) is explicitly

\[
R_N=\frac12\sum_{a\ne b}f_N(a)f_N(b)(1-G_{ab}^2)
\sum_{i=1}^3
\left[
\operatorname{Var}(Z_{i,N}\mid\sigma_a=+1,\sigma_b=-1)
-
\operatorname{Var}(Z_{i,N}\mid\sigma_a=+1,\sigma_b=+1)
\right].
\tag{AP22}
\]

Every term inside the outer weighted sum is nonnegative. Conditional means have been subtracted throughout. No assumption about a continuum field or a current-event limit is used.

## 4. The complete projection has an exact scale order

Introduce the previously appearing diagonal quantity

\[
S_N=\sum_{i=1}^3\sum_a
f_N(a)(Gf_N)_a\,s_{i,N}(a)^2.
\tag{AP23}
\]

For real \(u,v\) and \(0\le g<1\),

\[
\frac{2g}{1-g^2}(u^2+v^2-2guv)
\ge g(u^2+v^2),
\]

\[
\frac{2g}{1-g^2}(u^2+v^2-2guv)
\le\frac{2g}{1-g}(u^2+v^2).
\tag{AP24}
\]

The lower inequality uses \(u^2+v^2-2guv\ge(1-g)(u^2+v^2)\); the upper uses the corresponding bound with \(1+g\). Summing (AP24), including the exact repeated-mark expression, proves

\[
\boxed{
2S_N\le P_N\le\frac{4}{1-g_*}S_N.
}
\tag{AP25}
\]

It remains to show \(S_N\asymp\chi_{\lfloor N\rfloor}/N^3\).

### Upper bound

The elementary Gaussian estimate gives

\[
|r_{i,N}(x)|\le Cb_Nw_{\sqrt2N}(x).
\tag{AP26}
\]

The covariance \(G\) has a positive spectral measure \(\rho\) on the lattice torus. The Fourier transform of \(w_L\) is positive for every \(L>0\), as is explicit in the all-index Poisson formula

\[
\widehat w_L(p)=(2\pi)^{3/2}L^3
\sum_{m\in\mathbb Z^3}e^{-L^2|p+2\pi m|^2/2}>0.
\tag{AP27}
\]

Consequently

\[
0\le (G*w_L)(a)
=\int e^{ip\cdot a}\widehat w_L(p)\rho(dp)
\le\int\widehat w_L(p)\rho(dp)
=(G*w_L)(0).
\tag{AP28}
\]

The integral is real, and the upper bound follows from its absolute value. This is a native lattice statement, with every Poisson index retained.

At \(L=\sqrt2N\), the final sum is precisely the Gaussian susceptibility quantity already compared with \(\chi_{\lfloor N\rfloor}\). Equations (AP26)--(AP28) imply

\[
\sup_a|s_{i,N}(a)|\le Cb_N\chi_{\lfloor N\rfloor}.
\tag{AP29}
\]

Since \(\sum_a f_N(a)(Gf_N)_a=\mathbb EY_N^2=1\),

\[
S_N\le Cb_N^2\chi_{\lfloor N\rfloor}^2
\le C\frac{\chi_{\lfloor N\rfloor}}{N^3}.
\tag{AP30}
\]

The last step uses the established \(V_N\asymp N^3\chi_{\lfloor N\rfloor}\).

### Lower bound

The existing spectral Gaussian theorem gives

\[
\operatorname{Var}Z_{i,N}\ge v_0>0,\qquad
V_{\sqrt2N}/V_N\le C
\tag{AP31}
\]

for every sufficiently large real \(N\). Truncate \(r_{i,N}\) to \(|a|\le RN\). The Gaussian tail estimate and the variance ratio show that the omitted spin sum has \(L^2\) norm at most \(Ce^{-R^2/8}\). Choose one fixed \(R\) so that this norm is at most \(\sqrt{v_0}/2\). Then

\[
\sum_{|a|\le RN}r_{i,N}(a)s_{i,N}(a)
\ge\frac12\operatorname{Var}Z_{i,N}\ge v_0/2.
\tag{AP32}
\]

For these sites,

\[
f_N(a)\ge b_Ne^{-R^2/2},\qquad
(Gf_N)_a\ge
b_Ne^{-(R+\sqrt3)^2/2}\chi_{\lfloor N\rfloor}.
\tag{AP33}
\]

The latter lower bound keeps only displacements in the cube of radius \(\lfloor N\rfloor\). The elementary squared-gradient Gaussian sum therefore gives

\[
\sum_{|a|\le RN}
\frac{r_{i,N}(a)^2}{f_N(a)(Gf_N)_a}
\le C_R\frac{N^3}{\chi_{\lfloor N\rfloor}}.
\tag{AP34}
\]

Weighted Cauchy--Schwarz in (AP32) yields

\[
\sum_a f_N(a)(Gf_N)_a s_{i,N}(a)^2
\ge c\frac{\chi_{\lfloor N\rfloor}}{N^3}.
\tag{AP35}
\]

This is the same lower calculation previously used to bound the full energy response; its object here is explicitly the projection term. Together with (AP30) and (AP25), it proves (AP5).

## 5. Summable projection and the remaining critical budget

The already established native bounds are

\[
\chi_{\lfloor N\rfloor}\le CN^2,\qquad
N^{3/4}\log(2+N)B_N\longrightarrow\infty.
\tag{AP36}
\]

Hence

\[
0\le\frac{P_N}{B_N}
\le\frac{C}{NB_N}
=o\!\left(N^{-1/4}\log(2+N)\right).
\tag{AP37}
\]

In particular this quotient is eventually bounded by a fixed multiple of \(N^{-1/4}\log(2+N)\), which is integrable against \(dN/N\). This proves (AP6).

The frozen Gaussian heat-flow identity is

\[
\partial_{\log N}B_N=4c_NB_N-12d_N+e_N,
\qquad |e_N|\le Ce^{-cN}.
\tag{AP38}
\]

Use (AP21), divide by \(B_N>0\), and define

\[
\epsilon_N=-12P_N/B_N+e_N/B_N.
\tag{AP39}
\]

Equations (AP36)--(AP37) make both terms absolutely integrable over logarithmic scale. This proves (AP7).

The earlier law-flow proof established the bounds \([1/6,49/144]\) for the long-time averages of \(d_N/B_N\), using \(V_N\le CN^5\), the independently adopted original-unit result \(\chi_N/N^{4/3}\to\infty\), and the Binder bound in (AP36). Subtracting the finite integral in (AP6) changes such an average by \(O((T-t_0)^{-1})\), which proves (AP8).

For every \(0<\eta<1/6\), there are therefore arbitrarily large real scales with

\[
R_N\ge\eta B_N.
\tag{AP40}
\]

For otherwise \(R_N/B_N<\eta\) on a tail and its mean could not have the lower endpoint in (AP8). There is no assertion that (AP40) holds at every sufficiently large scale.

## 6. Fixed and moderately growing pin separations are also summable

The representation (AP22) permits one further actual-model localization. Let \(R_N^{\le L}\) be its sub-sum over \(0<|a-b|_\infty\le L\), and let \(R_N^{>L}=R_N-R_N^{\le L}\). Both are nonnegative.

The fourth-cumulant matrix itself gives a stronger bound than a uniform estimate on conditional variances. Its diagonal is

\[
D^{ab}_{xx}=2G_{xa}G_{xb}.
\tag{AP41a}
\]

Positive semidefiniteness and matrix Cauchy--Schwarz therefore imply

\[
|D^{ab}_{xy}|
\le2\sqrt{G_{xa}G_{xb}G_{ya}G_{yb}}.
\]

For an arbitrary signed summable source \(r\), another Cauchy--Schwarz inequality, now with weights \(|r_x|\), gives

\[
\begin{aligned}
0\le T^{ab}(r)
&\le2\left(\sum_x|r_x|\sqrt{G_{xa}G_{xb}}\right)^2\\
&\le2(G|r|)_a(G|r|)_b.
\end{aligned}
\tag{AP41b}
\]

This bound also includes repeated marks, although only distinct pins enter the residual. For the actual Gaussian gradients, (AP26)--(AP29), applied to the nonnegative source \(|r_{i,N}|\), show uniformly in both pins that

\[
0\le R^{ab}(r_{i,N})
\le T^{ab}(r_{i,N})
\le Cb_N^2\chi_{\lfloor N\rfloor}^2
\le C\frac{\chi_{\lfloor N\rfloor}}{N^3}.
\tag{AP41c}
\]

No entrywise ordering of covariance matrices is used: the first inequality is the proved positive Schur residual, and the middle bound is a consequence of the PSD diagonal.

For each integer displacement \(z\), ordinary Cauchy--Schwarz gives

\[
\sum_a f_N(a)f_N(a+z)
\le\sum_a f_N(a)^2
\asymp b_N^2N^3
\asymp \chi_{\lfloor N\rfloor}^{-1}.
\tag{AP42}
\]

Multiply (AP42) by the uniform bound (AP41c), then count the \(O((1+L)^3)\) possible displacements. This proves

\[
\boxed{
R_N^{\le L}\le C\left(\frac{1+L}{N}\right)^3.
}
\tag{AP43}
\]

For every fixed \(0\le\alpha<3/4\), take \(L=N^\alpha\). The native Binder lower bound yields, eventually,

\[
\frac{R_N^{\le N^\alpha}}{B_N}
\le C N^{\,3\alpha-9/4}\log(2+N).
\tag{AP44}
\]

This is integrable against \(dN/N\), since \(3\alpha-9/4<0\). It follows that

\[
\boxed{
\int_{N_0}^{\infty}\frac{R_N^{\le N^\alpha}}{B_N}\,\frac{dN}{N}<\infty
\qquad(0\le\alpha<3/4).
}
\tag{AP45}
\]

The averages in (AP8) are therefore unchanged if \(R_N\) is replaced by \(R_N^{>N^\alpha}\). This proves that the surviving normalized response cannot be carried by bounded pin separations or by these slowly growing separation windows.

There is a useful adaptive version. For any fixed \(\delta>0\), put

\[
L_N=N\left(\frac{B_N}{[\log(2+N)]^{1+\delta}}\right)^{1/3}.
\tag{AP45a}
\]

The native Binder lower bound makes \(L_N\to\infty\). Equation (AP43) then yields, for all sufficiently large \(N\),

\[
\frac{R_N^{\le L_N}}{B_N}
\le\frac{C}{[\log(2+N)]^{1+\delta}},
\qquad
\int^\infty\frac{R_N^{\le L_N}}{B_N}\,\frac{dN}{N}<\infty.
\tag{AP45b}
\]

Thus the averages in (AP8) are also unchanged when only pin separations larger than this native radius are kept.

The threshold \(3/4\) here comes from the displayed Binder bound and a three-dimensional displacement count. It is not a new critical exponent. The argument does not force separation comparable to \(N\), and does not claim a growing-window conditional-law limit.

## 7. A uniform relative Gaussian tail for the pin container

The near-separation estimate can be combined with a relative bound on distant pin locations. There are fixed constants \(C,c>0\) such that, for \(R\ge1\) and \(N\ge1\),

\[
\boxed{
R_N^{\mathrm{out}(R)}
\le Ce^{-cR^2}B_N,
}
\tag{AT1}
\]

where \(R_N^{\mathrm{out}(R)}\) denotes the part of (AP22) with \(|a|>RN\) or \(|b|>RN\). The constants are independent of \(N\) and \(R\). The proof below gives \(c=1/4\), after changing the fixed multiplicative constant.

### Positive-source Hölder inequality

For summable source vectors let

\[
\mathcal T(u,v,w,z)
=-\kappa_4(u\cdot\sigma,v\cdot\sigma,w\cdot\sigma,z\cdot\sigma),
\qquad
Q(f)=\mathcal T(f,f,f,f)^{1/4}\quad(f\ge0).
\tag{AT2}
\]

For any two nonnegative marked sources \(w,z\), the bilinear form \((u,v)\mapsto\mathcal T(u,v,w,z)\) is positive semidefinite on signed summable sources. This follows by contracting the proved matrices \(D^{ab}\) with \(w_az_b\ge0\).

For positive \(f,g\), write

\[
A=\mathcal T(f,f,g,g),\quad
B=\mathcal T(f,f,f,g),\quad
C=\mathcal T(f,g,g,g),\quad
F=Q(f)^4,\quad H=Q(g)^4.
\]

Each of \(A,B,C\) is nonnegative. Cauchy--Schwarz for the three PSD bilinear forms with marked pairs \((f,g)\), \((f,f)\), and \((g,g)\) gives respectively

\[
A^2\le BC,\qquad B^2\le FA,\qquad C^2\le AH.
\tag{AT3}
\]

If \(A=0\) there is nothing to prove; otherwise multiplication and cancellation give \(A^2\le FH\). For four arbitrary nonnegative sources, two further Cauchy--Schwarz inequalities then yield

\[
\begin{aligned}
|\mathcal T(f,g,h,k)|^2
&\le\mathcal T(f,f,h,k)\mathcal T(g,g,h,k),\\
\mathcal T(f,f,h,k)^2
&\le\mathcal T(f,f,h,h)\mathcal T(f,f,k,k)
\le Q(f)^4Q(h)^2Q(k)^2.
\end{aligned}
\]

Consequently

\[
\boxed{
|\mathcal T(f,g,h,k)|\le Q(f)Q(g)Q(h)Q(k)
\qquad(f,g,h,k\ge0).
}
\tag{AT4}
\]

No entrywise sign of the four-linear tensor is needed for this argument.

The function \(Q\) is monotone on the positive cone. Indeed, for \(f,g\ge0\),

\[
\frac{d}{dt}\mathcal T((f+tg)^4)
=4\mathcal T(f+tg,f+tg,f+tg,g)\ge0
\qquad(t\ge0),
\tag{AT5}
\]

where the last sign uses the PSD bilinear form whose marked pair is \((f+tg,g)\). The already established fourth-root Minkowski inequality also gives \(Q(p*f)\le Q(f)\) for every probability measure \(p\) on integer translations.

All statements here extend from finite sources and finite mixtures to summable sources and countable probability mixtures in \(\ell^1\). Indeed \(|f\cdot\sigma|\le\|f\|_1\), so the fourth cumulant is continuous in each source for this norm, and so is its nonnegative fourth root. Normalized finite truncations of \(p\) converge to \(p\) in \(\ell^1\); convolution against a fixed summable source is continuous in that norm. This supplies the infinite-mixture passage used below.

For a signed \(r\) and positive \(g,h\), the PSD seminorm triangle inequality, followed by (AT4), gives

\[
\begin{aligned}
\mathcal T(r,r,g,h)^{1/2}
&\le\mathcal T(r_+,r_+,g,h)^{1/2}
+\mathcal T(r_-,r_-,g,h)^{1/2}\\
&\le[Q(r_+)+Q(r_-)]\,[Q(g)Q(h)]^{1/2}\\
&\le2Q(|r|)\,[Q(g)Q(h)]^{1/2}.
\end{aligned}
\]

Thus

\[
\boxed{
0\le\mathcal T(r,r,g,h)\le4Q(|r|)^2Q(g)Q(h).
}
\tag{AT6}
\]

The positive-cone monotonicity, rather than a tensor entrywise comparison for signed sources, justifies the final step.

### Exact discrete Gaussian convolution

Let \(p_N(y)=w_N(y)/\sum_zw_N(z)\), a probability measure on lattice translations. Complete the square:

\[
(p_N*w_N)(x)
=w_{\sqrt2N}(x)
\frac{\sum_y e^{-|y-x/2|^2/N^2}}{\sum_y e^{-|y|^2/(2N^2)}}.
\tag{AT7}
\]

For \(N\ge1\), the numerator lies between \(cN^3\) and \(CN^3\), uniformly in its real center; the denominator has the same bounds. The uniform lower bound follows, for example, by counting lattice points in a cube of side proportional to \(N\) around the center and bounding their Gaussian weights below; the upper bound follows by shell summation. Hence \(w_{\sqrt2N}\le C(p_N*w_N)\) pointwise. Monotonicity, homogeneity, and lattice convolution contraction give

\[
\boxed{Q(w_{\sqrt2N})\le C Q(w_N)\qquad(N\ge1).}
\tag{AT8}
\]

This exact comparison uses no continuous-phase approximation.

Let \(f_N^{\mathrm{out}(R)}(a)=f_N(a)\mathbf1_{\{|a|>RN\}}\). Since \(Q(f_N)=B_N^{1/4}\), the Gaussian pointwise bounds and (AT8) imply

\[
Q(|r_{i,N}|)\le C B_N^{1/4},\qquad
Q(f_N^{\mathrm{out}(R)})
\le Ce^{-R^2/4}B_N^{1/4}.
\tag{AT9}
\]

The second bound uses \(f_N^{\mathrm{out}(R)}\le e^{-R^2/4}b_Nw_{\sqrt2N}\).

There is also a useful pointwise consequence for the full curvature. Equations (AT6) and (AT9) give

\[
\boxed{
0<d_N
=\sum_i\mathcal T(r_{i,N},r_{i,N},f_N,f_N)
\le4\sum_i Q(|r_{i,N}|)^2Q(f_N)^2
\le C B_N
\qquad(N\ge1).
}
\tag{AT9a}
\]

Thus both \(d_N/B_N\) and \(R_N/B_N\) are uniformly bounded above. This estimate does not compare either quotient with \(c_N/3\), and supplies no positive pointwise lower bound for the residual quotient.

### Pin-tail consequence and its precise budget

Every residual \(R^{ab}(r)\) lies between zero and \(T^{ab}(r)\). A union bound for the two marked locations, followed by (AT6) and (AT9), gives

\[
\begin{aligned}
R_N^{\mathrm{out}(R)}
&\le2\sum_i\mathcal T(r_{i,N},r_{i,N},f_N^{\mathrm{out}(R)},f_N)\\
&\le Ce^{-R^2/4} B_N,
\end{aligned}
\tag{AT10}
\]

which proves (AT1).

For fixed \(R\), the bound on \(R_N^{\mathrm{out}(R)}/B_N\) makes its long-time average arbitrarily small as \(R\to\infty\). It does not make its logarithmic-scale integral finite. More precisely, for every \(\eta<1/6\) and every fixed \(\alpha<3/4\), one can choose a fixed sufficiently large \(R\) such that the residual with both pins in \(\{|x|\le RN\}\) and with \(|a-b|_\infty>N^\alpha\) has long-time normalized lower average larger than \(\eta\), and is at least \(\eta B_N\) on arbitrarily large real scales. This follows by subtracting the summable near-pin part in (AP45) and then subtracting the uniform tail bound in (AT10) from the lower endpoint in (AP8).

To retain the entire budget modulo an integrable error, choose instead

\[
R_N^{\mathrm{cut}}
=\sqrt{4(1+\delta)\log\log(3+N)}
\qquad(\delta>0).
\tag{AT11}
\]

For all sufficiently large \(N\), (AT10) gives

\[
\frac{R_N^{\mathrm{out}(R_N^{\mathrm{cut}})}}{B_N}
\le\frac{C}{[\log(3+N)]^{1+\delta}},
\]

which is integrable against \(dN/N\). Together with (AP45), or its adaptive version (AP45b), this preserves (AP7)--(AP8) with the residual restricted to pins inside a ball of radius \(N R_N^{\mathrm{cut}}\) and with the respective near-separation window removed.

These are finite-scale restrictions on the actual conditional variance sum. No limiting two-pin law or macroscopic conditional-covariance convergence is presumed.

## 8. The fixed-power obligation after this decomposition

The original constant-amplitude requirement remains

\[
\int^\infty(k_N-\kappa)\,\frac{dN}{N}
\quad\text{converges to a finite real number},
\qquad
k_N=3-c_N,
\tag{AP46}
\]

for some appropriate fixed \(\kappa=3-\Delta_\sigma\). Equation (AP7) equivalently gives

\[
k_N-\kappa
=(3-\kappa)-3R_N/B_N
-\frac14\partial_{\log N}\log B_N
+\frac14\epsilon_N.
\tag{AP47}
\]

Thus the full two-mark projection contributes only a convergent correction to this identity. The remaining information is the centered logarithmic-scale integral of the conditional two-pin residual, together with the endpoint behavior of \(B_N\). Neither is supplied by positivity of that residual or by the average interval (AP8).

In particular a proof that \(B_N\) converges to a positive constant would still need the finite signed integral of \(R_N/B_N-(3-\kappa)/3\) to give a fixed pure-power amplitude through (AP47). Conversely, the bounds here do not prove a positive Binder limit or convergence of all source shapes. They isolate the precise surviving term in the actual Gibbs model rather than replace that term by the small endpoint projection.

## 9. Source record and scope

* The complete own-unit proof of the fourth-cumulant matrix and absolute-field comparison was read: work/fourth-cumulant-matrix-and-field-comparison.md. Its finite input is Jian Ding, Jian Song, and Rongfeng Sun, A New Correlation Inequality for Ising Models with External Fields, arXiv:2107.09243v3, Corollary 1.3; https://arxiv.org/pdf/2107.09243v3 . The present note uses the already audited deduction through the arbitrary-field Hessian and two-spin Schur complement. It does not claim a new proof of the original correlation inequality or a literature priority for its consequences.
* The complete own-unit Gaussian proofs were read: work/gaussian-variance-spectral-coercivity.md, work/gaussian-law-flow-gradient-energy.md, and work/gaussian-law-flow-signed-energy.md. The variance comparison, all-index positive spectral representation, lower gradient variance, exact heat identity, and error bounds retain their proved all-real-scale quantifiers.
* The lower estimate (AP35) is explicitly the weighted Cauchy--Schwarz calculation in the signed-energy proof, Section 4, equations (4.1)--(4.6). The matching upper estimate (AP30), the complete two-mark projection comparison (AP25), and the integrable residual separation are derived above.
* Section 7 derives the positive-source Hölder inequality and monotonicity directly from the PSD tensor, then uses the positive-source Minkowski and integer-convolution contraction already proved in the same matrix note. The lattice Gaussian comparison is given by the exact square-completion formula (AT7). In particular no new spectral positivity for the fourth-cumulant tensor is assumed.
* The Binder lower bound is the retained own-unit conclusion of work/native-path-capacity-anchor.md and work/weighted-radial-moment-growth.md. The susceptibility refinement is credited to the original equal-status unit's work/susceptibility-growth-refinement.md and its accompanying work/susceptibility-bound.md, already adopted after complete proof review at commit 21bffd256553e5c1d07b0ba5a71c80418b238a84. Their primary input is Duminil-Copin--Panis, arXiv:2404.05700v2, together with Aizenman--Duminil-Copin, arXiv:1912.07973v4. This note uses the retained native conclusions, without asserting a fresh independent audit of those primary articles.
* No simulation, abstract covariance comparison model, missing conditional covariance, or unproved field limit enters this derivation. The two-pin variances are native conditional expectations of bounded, absolutely summable spin sources. Infinite volume is taken at each fixed real observation scale.

Fixed pure-power normalization, a full non-Gaussian critical field limit, and the required Möbius covariance remain open.
