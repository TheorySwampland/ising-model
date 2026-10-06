# Native growth inside a separating slab

Date: 2026-10-06. Author: Lacia, native crossing route. Under the critical power assumptions below, the original native component joining two fixed source regions has superlinear occupied mass inside a prescribed separating slab with probability tending to one when \(5/4<p\le3/2\). The proof attenuates only the slab edges in a genuine finite free box, controls the resulting cross-source correlation through the weak slab, and applies the [native Laplace comparison](native-component-laplace.md). The original-law passage uses the independently audited [complete-component localization theorem](native-localized-mass.md#localization-input).

The mass scale remains below the local susceptibility scale. Neither positive native meeting probability nor Gaussian exclusion follows. The complete argument passes the fresh independent audit in [current-local-growth-review.md](current-local-growth-review.md), including the boundary response, unchanged source law, normalization, and limit order.

## Statement

Use nearest-neighbor Ising on \(\mathbb Z^3\), with coupling \(\beta\) on each unordered edge, in its infinite-volume free zero-field state. Write
\[
G_\beta(x)=\langle\sigma_0\sigma_x\rangle_\beta,
\qquad \chi_\beta=\sum_xG_\beta(x).
\]
Assume
\[
G_{\beta_c}(x)\le C(1+|x|)^{-p},
\qquad \chi_{\beta_c}=\infty,
\qquad \frac54<p\le\frac32.
\tag{1}
\]
Fix \(0<a<b\) and nonzero nonnegative smooth compactly supported functions \(f_-,f_+\). Their supports lie in a fixed box \(\Lambda_{R_*}\), with
\[
\operatorname{supp} f_-\subset\{x_1<-b\},
\qquad
\operatorname{supp} f_+\subset\{x_1>b\}.
\tag{2}
\]
Set \(w_{N,x}^{\pm}=f_\pm(x/N)\) and require the cross-source lower bound
\[
V_N^\times
:=\sum_{x,y}w_{N,x}^-w_{N,y}^+G_{\beta_c}(y-x)
\ge v_*N^{6-p}.
\tag{3}
\]
The exploration's two-sided pure power implies (1) and (3) for these sources. The assumptions on the profiles imply \(\|w_N^\pm\|_\infty\le C\), support size \(O(N^3)\), and total weight \(O(N^3)\).

Let \(Q_N^\times\) be the following original critical law. Choose ordered source marks \((x,y)\) with probability
\[
\frac{w_{N,x}^-w_{N,y}^+G_{\beta_c}(y-x)}{V_N^\times},
\]
then sample the parity graph of the critical current with sources \(\{x,y\}\). Let \(C\) retain the whole occupied component containing both marks, including its occupied edges. The disjoint source supports preclude coincident marks.

For the prescribed infinite slab, set
\[
S_N=\{z\in\mathbb Z^3:|z_1|\le a_N\},
\qquad a_N=\lfloor aN\rfloor,
\qquad M_N=|E(C)\cap E(S_N)|.
\tag{4}
\]
Here \(E(S_N)\) consists of nearest-neighbor edges with both endpoints in \(S_N\); \(M_N\) counts occupied parity edges of the native component.

There is a constant \(c_*>0\), independent of \(N\), such that
\[
\boxed{\quad
Q_N^\times(M_N\ge c_*m_N)\longrightarrow1,
\qquad
m_N=
\begin{cases}
\displaystyle\frac{N^{\alpha_p}}{(\log N)^{\alpha_p-1}},
&\frac54<p<\frac32,\quad
\alpha_p=\frac{2p}{5-2p},\\[6pt]
\displaystyle\frac{N^{3/2}}{(\log N)^{3/2}},
&p=\frac32.
\end{cases}
\quad}
\tag{5}
\]
The same statement for \(|C\cap S_N|\) holds with constant \(c_*/3\), because a cubic-lattice induced graph has at most three times as many edges as vertices. Any augmented component obtained by adding a sourceless companion contains this native component, so it inherits this particular lower bound without a transfer argument. High probability in (5) is specifically under the cross-source law. For the ordinary source \(w_N^-+w_N^+\), retaining the oriented cross-source mark event gives a fixed positive probability conclusion, as quantified in (26).

## Cross-source Laplace comparison

Let \(H\) be a finite free graph containing the two source supports. At the original critical coupling put \(t_c=\tanh\beta_c\). For a deterministic set \(F\subset E(H)\), set
\[
t_e(s)=
\begin{cases}
s t_c,&e\in F,\\
t_c,&e\notin F,
\end{cases}
\qquad
V_H^\times(s)=\sum_{x,y}w_{N,x}^-w_{N,y}^+G_{H,s}(x,y).
\tag{6}
\]
The [finite native Laplace proof](native-component-laplace.md#finite-laplace-comparison) works with these asymmetric nonnegative endpoint coefficients unchanged. In particular, under the original finite critical cross-source law,
\[
\mathbb E_{Q_{H,N}^\times}s^{M_F}
\le\frac{V_H^\times(s)}{V_H^\times(1)},
\qquad
M_F=|E(C)\cap F|,
\qquad 0\le s\le1.
\tag{7}
\]

For clarity, let \(Z_U^{\rm ev}(s)\) be the even-parity partition on the induced graph \(H[U]\), and put \(J_U(s)=Z_U^{\rm ev}(s)/Z_U^{\rm ev}(1)\). A detailed marked record \((x,y,C,\xi)\), where \(\xi\) is the connected occupied edge set, has unnormalized weight
\[
w_{N,x}^-w_{N,y}^+t_c^{|\xi|}
Z_{H\setminus C}^{\rm ev}(1).
\]
Its normalization is \(Z_H^{\rm ev}(1)V_H^\times(1)\). Summing the attenuated weights gives exactly
\[
\frac{V_H^\times(s)}{V_H^\times(1)}
=\frac{\mathbb E_{Q_{H,N}^\times}
\left[s^{M_F}J_{H\setminus C}(s)\right]}{J_H(s)}.
\tag{8}
\]
The sourceless domain comparison \(J_{H\setminus C}(s)\ge J_H(s)\), proved there by GKS and edge-occupation differentiation, gives (7). No rank-one symmetry of the endpoint weights is needed. For \(0<s<1\) and an integer \(k\ge1\), (7) yields
\[
Q_{H,N}^\times(M_F<k)
\le\frac{V_H^\times(s)}{V_H^\times(1)}s^{-(k-1)}.
\tag{9}
\]

## Sharp-length bound

Denote the homogeneous subcritical sharp length by \(\ell(\beta)\), reserving \(L\) below for the outer box multiplier. The external input is [Duminil-Copin–Panis, Theorem 1.3 and equation (1.11)](https://arxiv.org/html/2404.05700v2), also available in the [archived source](../../critical-3d-ising-conformal-limit/input/arxiv/2404.05700v2/source/mainv3.tex). Both statements used here hold in \(d=3\); their separate correlation-length theorem for \(d\ge4\) is not used.

Write \(g_\beta(k)=G_\beta(k\mathbf e_1)\). The MMS inequalities give
\[
G_\beta(x)\ge g_\beta(|x|_1),
\qquad
\sum_{k\ge0}(k+1)^2g_\beta(k)\le C\chi_\beta,
\qquad
\chi_\beta\ge c n^3g_\beta(n).
\tag{10}
\]
The middle inequality follows by counting the \(\ell^1\) spheres; the last follows by summing over the \(\ell^1\) ball of radius \(n\) and using the monotonicity of \(g_\beta\).

For \(\beta<\beta_c\), GKS and (1) imply, for every \(R\ge1\),
\[
\begin{aligned}
\sum_{k\ge0}(k+2)g_\beta(k)
&\le C\sum_{k\le R}(k+1)^{1-p}
+\frac C R\sum_{k>R}(k+1)^2g_\beta(k)\\
&\le C R^{2-p}+C\chi_\beta/R.
\end{aligned}
\tag{11}
\]
Taking \(R=\chi_\beta^{1/(3-p)}\) shows
\[
\sum_{k\ge0}(k+2)g_\beta(k)
\le C\chi_\beta^{q_p},
\qquad q_p=\frac{2-p}{3-p}.
\tag{12}
\]
The pointwise theorem, for \(N_1\le n\le\ell(\beta)\) and \(\beta\) sufficiently near \(\beta_c\), now gives
\[
g_\beta(n)
\ge\frac{c}{\chi_\beta+n\chi_\beta^{q_p}}.
\tag{13}
\]
Indeed, its denominator is \(\chi_{4n}(\beta)+n\sum_{k\le4n}(k+2)g_\beta(k)\), and both truncated sums are bounded by (12) and \(\chi_\beta\). Combining (10) and (13),
\[
\chi_\beta^2+n\chi_\beta^{1+q_p}\ge cn^3.
\tag{14}
\]
At least one term on the left is at least \(cn^3/2\). Consequently \(\chi_\beta\ge c n^{3/2}\) or \(\chi_\beta\ge c n^{2/(1+q_p)}\). Because \(2/(1+q_p)\le3/2\) for \(p\le3/2\), either alternative implies the latter lower bound. Choose an integer \(n\asymp\ell(\beta)\); bounded sharp lengths are absorbed in the constant. Therefore
\[
\ell(\beta)
\le C\chi_\beta^{(1+q_p)/2}
=C\chi_\beta^{\frac{5-2p}{2(3-p)}}.
\tag{15}
\]

Apply the independently reviewed [offcritical susceptibility theorem](native-offcritical-mass.md#assumption-and-conclusion), whose hypotheses are precisely the upper envelope and divergent critical susceptibility in (1). For small \(\delta>0\), (15) gives
\[
\boxed{
\ell(\beta_c-\delta)\le
\begin{cases}
C\delta^{-1/\alpha_p},&p<3/2,\\
C\delta^{-2/3}\bigl(\log(1/\delta)\bigr)^{2/3},&p=3/2.
\end{cases}}
\tag{16}
\]
The other external input, the sharp-length exponential bound, implies the convenient weaker estimate
\[
G_\beta(z)\le C\exp\left(-c|z|/\ell(\beta)\right)
\quad(z\ne0),
\tag{17}
\]
with constants uniform as \(\beta\uparrow\beta_c\). Dropping the prefactor \((|z|\wedge\ell(\beta))^{-1}\) from the cited three-dimensional bound is harmless.

## Transmission through the attenuated slab

Fix an integer \(L>R_*+2\), and use the genuine finite free box
\[
H=H_{L,N}=\{z:|z|_\infty<LN\}.
\]
Let \(S=S_N\cap H\) and \(F=E(S)\). Only the internal edges of this slab are attenuated as in (6). Its internal coupling is
\[
\beta_s=\operatorname{arctanh}(s\tanh\beta_c),
\qquad
\delta_s=\beta_c-\beta_s\asymp1-s
\quad(s\uparrow1).
\tag{18}
\]
Both interface couplings and both exterior regions retain \(\beta_c\).

Fix source marks \(x\) in the left support and \(y\) in the right support. Let
\[
A=H\cap\{z_1<-a_N\},\qquad D=H\setminus A,
\]
and condition on all spins \(\zeta\) of \(A\). The remaining Ising model on \(D\) has the original inhomogeneous couplings and external field
\[
h_u(\zeta)=\beta_c\zeta_{u-\mathbf e_1}
\quad\text{on }\partial_-S=H\cap\{u_1=-a_N\},
\]
and zero field elsewhere. Ferromagnetic monotonicity in external fields and global spin flip imply
\[
|\langle\sigma_y\rangle_{D,h(\zeta)}|
\le\langle\sigma_y\rangle_{D,h^+},
\qquad h_u^+=\beta_c\mathbf1_{\partial_-S}(u).
\tag{19}
\]
Since \(x\in A\), conditioning also gives
\[
0\le G_{H,s}(x,y)
\le\langle\sigma_y\rangle_{D,h^+}.
\tag{20}
\]
For nonnegative fields, GHS bounds the field response at any positive field by its zero-field value. Integrate along \(t h^+\), \(0\le t\le1\), starting from zero magnetization:
\[
\langle\sigma_y\rangle_{D,h^+}
\le\beta_c\sum_{u\in\partial_-S}G_{D,0}(u,y).
\tag{21}
\]
Here \(G_{D,0}\) is the zero-field correlation of the actual inhomogeneous model on \(D\), with its induced free boundary; it has not been replaced by the free weak-slab correlation.

Apply the Simon–Lieb cut inequality to the set \(S\subset D\), with \(u\in\partial_-S\) and \(y\notin S\). The deleted left region cannot supply an exit edge, and the outer lateral faces of \(H\) are free. Thus the only exit from \(S\) within \(D\) is its right face \(\partial_+S=H\cap\{v_1=a_N\}\). Consequently
\[
\begin{aligned}
G_{D,0}(u,y)
&\le\beta_c\sum_{v\in\partial_+S}
G_{S,\beta_s}^{\rm free}(u,v)
G_{D,0}(v+\mathbf e_1,y)\\
&\le\beta_c\sum_{v\in\partial_+S}G_{\beta_s}(v-u).
\end{aligned}
\tag{22}
\]
The second line uses \(G_{D,0}\le1\) and homogeneous free-domain monotonicity only for the internal weak-slab kernel. This is the step that allows arbitrary correlations generated by the critical right region while retaining a subcritical decay estimate across the slab.

For all large \(N\), opposite-face pairs have \(|v-u|\ge aN\), and each face has at most \(C L^2N^2\) vertices. Combining (17), (20)–(22) proves
\[
\boxed{\quad
G_{H,s}(x,y)
\le C L^4N^4
\exp\left(-c_aN/\ell(\beta_s)\right).
\quad}
\tag{23}
\]
The constants \(C,c_a>0\) do not depend on \(L,N,s\), for \(s\) sufficiently close to one. Only the displayed face-count factor depends on \(L\). Since the product of the two source total weights is \(O(N^6)\),
\[
V_H^\times(s)
\le C L^4N^{10}
\exp\left(-c_aN/\ell(\beta_s)\right).
\tag{24}
\]
Equations (19)–(22) explicitly account for the boundary response. They do not assume that the original slab boundary is free or that an arbitrary fixed boundary has a small magnetization.

## Normalization and localization

Apply the previously adopted [complete-component localization theorem](native-localized-mass.md#localization-input) to the combined source \(w_N=w_N^-+w_N^+\). Denote its infinite and finite free complete-record laws by \(Q_N^0,Q_{H,N}^0\), and their source variances by \(V_N^0,V_{H,N}^0\). After adjusting the fixed support radius, that theorem gives
\[
\|Q_N^0-Q_{H,N}^0\|_{\rm TV}\le\rho_L,
\qquad
V_{H,N}^0\ge(1-\rho_L)V_N^0,
\qquad
\rho_L\longrightarrow0\quad(L\to\infty),
\tag{25}
\]
uniformly in \(N\). For instance \(\rho_L\le C_{R_*}/(L-R_*)\) for all sufficiently large \(L\).

Let \(\mathcal E\) be the complete-record event that its ordered first mark is in the minus support and its second mark is in the plus support. Disjoint supports and the unchanged source factors imply
\[
Q_N^0(\mathcal E)=\frac{V_N^\times}{V_N^0}=:\kappa_N,
\qquad
Q_N^0(\,\cdot\mid\mathcal E)=Q_N^\times,
\qquad
Q_{H,N}^0(\,\cdot\mid\mathcal E)=Q_{H,N}^\times.
\tag{26}
\]
The upper power envelope and fixed bounded source support give \(V_N^0\le C N^{6-p}\). Together with (3), this yields \(\kappa_N\ge\kappa_0>0\). Conditioning the total-variation estimate therefore costs at most a fixed factor:
\[
\|Q_N^\times-Q_{H,N}^\times\|_{\rm TV}
\le\frac{2\rho_L}{\kappa_0}=:e_L\longrightarrow0.
\tag{27}
\]
Moreover, (25) and \(Q_{H,N}^0(\mathcal E)\ge\kappa_N-\rho_L\) imply
\[
V_{H,N}^\times
\ge(1-\rho_L)(\kappa_N-\rho_L)V_N^0
\ge\frac12V_N^\times
\ge\frac{v_*}{2}N^{6-p}
\tag{28}
\]
for every \(L\ge L_0\), where \(L_0\) is fixed independently of \(N\). This supplies the critical finite-box denominator of the attenuation ratio. Combining (24) and (28),
\[
r_{L,N}(s):=
\frac{V_H^\times(s)}{V_H^\times(1)}
\le C L^4N^{p+4}
\exp\left(-c_aN/\ell(\beta_s)\right),
\qquad L\ge L_0.
\tag{29}
\]

## Lower-tail estimate and limit order

For a constant \(A>0\) to be chosen once, put
\[
\varepsilon_N=
\begin{cases}
A(\log N/N)^{\alpha_p},&p<3/2,\\
A N^{-3/2}(\log N)^{5/2},&p=3/2,
\end{cases}
\qquad s_N=1-\varepsilon_N.
\tag{30}
\]
For fixed \(A\) and all sufficiently large \(N\), (16) and (18) show
\[
\ell(\beta_{s_N})\le
\begin{cases}
C A^{-1/\alpha_p}N/\log N,&p<3/2,\\
C A^{-2/3}N/\log N,&p=3/2.
\end{cases}
\tag{31}
\]
At the endpoint the additional factor \((\log(1/\delta_{s_N}))^{2/3}\) is at most \(C(\log N)^{2/3}\), which explains the power \(5/2\) in (30).

The exponent gain in (29) is therefore \(cA^{1/\alpha_p}\), or \(cA^{2/3}\) at the endpoint, independent of \(L\). Choose \(A\) sufficiently large that this gain exceeds \(p+8\). With this one choice, for every fixed \(L\ge L_0\),
\[
r_{L,N}(s_N)\le C L^4N^{-4}
\quad\text{for all sufficiently large }N.
\tag{32}
\]
Set
\[
k_N=\left\lfloor\frac{\log N}{\varepsilon_N}\right\rfloor.
\tag{33}
\]
For large \(N\), \(-\log s_N\le2\varepsilon_N\), so \(s_N^{-(k_N-1)}\le N^2\). The cross-source Laplace estimate (9) gives
\[
Q_{H,N}^\times(M_F<k_N)\le C L^4N^{-2}.
\tag{34}
\]
In particular \(k_N\ge c_*m_N\) for all large \(N\), with \(c_*>0\) independent of \(L\). The logarithm in (33) uses the polynomially small variance ratio; it is responsible for one logarithmic improvement over the scale \(1/\varepsilon_N\).

In the finite free law the entire component lies in \(H\). Transfer its event \(M_F\ge k_N\), together with this containment, using (27):
\[
\boxed{\quad
Q_N^\times(C\subset H_{L,N},\ M_N\ge k_N)
\ge1-e_L-C L^4N^{-2}.
\quad}
\tag{35}
\]
Thus, for every fixed \(L\ge L_0\),
\[
\liminf_{N\to\infty}Q_N^\times(M_N\ge k_N)
\ge1-e_L.
\]
Taking \(L\to\infty\) afterwards proves (5). The threshold \(k_N\) and the chosen \(A\) are the same for every \(L\). For one fixed box multiplier, (35) proves only \(1-e_L-o(1)\); it does not claim that the entire component lies in that fixed box with probability tending to one. This is the required order: choose a fixed outer multiplier, take the source-scale limit, then let the outer multiplier increase. A slab-mass threshold is generally not a cylinder event, since the component may leave a large region and return to the slab. The complete-record comparison in (27), rather than local weak convergence alone, justifies this passage.

## Consequence and remaining gap

For \(5/4<p<3/2\), \(\alpha_p>1\), so (5) forces \(m_N/N\to\infty\). At the endpoint this also holds. Source connectivity alone forces order \(N\) slab mass, whereas (5) rules out components with only that order of slab mass with probability tending to one under the original cross-source law. The derivation of (16) extends below \(p=5/4\), but the resulting scale does not improve the deterministic linear crossing bound there.

The theorem applies directly to the native occupied component. Its use of a signed conditional field, a monotone plus-field upper bound, GHS, and a free weak-slab kernel is fully quantified in (19)–(24). No visit-biased law, local marking weight, selected backbone law, or stochastic monotonicity of the sourced native component replaces \(Q_N^\times\).

The local susceptibility scale under the two-sided power is \(N^{3-p}\). Throughout the strict interval, \(\alpha_p<3-p\); at \(p=3/2\), (5) loses \((\log N)^{3/2}\). Hence
\[
\frac{m_N}{N^{3-p}}\longrightarrow0.
\]
This slab theorem controls growth in a prescribed region away from both source supports, at probability tending to one, but it does not supply a positive meeting probability for two independent components. It does not complete a physical fourth-defect lower bound, Gaussian exclusion, convergence of the critical field, or conformal invariance.
