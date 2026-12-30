# Extensive sources, degree-five backgrounds, and collective edge restoration

Unit: Ising 3.3.9. Batch 11. Author: cycle_scale.

## Status and contribution

This manuscript treats a family with all physical source sites, a positive density of retained edges, and a single biconnected block with volume-order cycle rank. It therefore goes beyond the preceding bounded-port and bounded-block-rank obstructions.

The original cubic critical coupling satisfies a strict transmission bound
\(\tanh\beta_c<1/4\). Its proof below checks the normalization in the original Fröhlich--Simon--Spencer infrared theorem and pays the required Watson integral bound by one exact rational certificate, without a simulated value of \(\beta_c\).

At this coupling every finite graph of maximum degree five has a uniform susceptibility bound, even at arbitrary real fields. An exact cavity recursion proves the needed self-avoiding-path estimate. Consequently, if deleting a vertex set \(S\) leaves a degree-five graph, the actual source conditional mean on \(S\) captures the macroscopic fluctuation with a controlled conditional residual. FKG and an exponentially local source weight imply that retaining a fixed fraction of the original critical source variance requires a positive volume density of \(S\) near that source.

For a staggered perfect matching of the cubic lattice, deleting its edges retains all vertices and five sixths of the edges. The remaining finite boxes are biconnected with volume-order cycle rank, but their normalized source variance and fourth deficit vanish. Restoring \(o(N^3)\) matching edges still cannot retain a fixed original variance fraction. The weighted version excludes a spurious contribution from arbitrarily many restored edges far outside the source.

Complete restoration to an endpoint that retains variance does have an original-scale total variance and actual positive-field response. These are collective statements. The already reviewed sum of squared microscopic variance increments still vanishes and supplies no positive fourth amplitude. The non-Gaussian critical conformal-limit problem and the general even-source edge response inequality remain open.

The complete ENTRY.md, input/problem.md, input/README.md, AGENTS.md, and the preceding CR and CCR manuscripts were read before this batch. AGENTS2.md was not read. Earlier files remain unchanged. The source frontier is the read-only commit 3f4424e14234e47fa5fc8c49252d5959a7e515cd.

## 1. Actual law, source, and inherited scale interfaces

Every graph below is finite and simple unless an infinite lattice is explicitly named. Its Ising weight is
\[
\exp\left(\sum_{xy\in E(H)}J_{xy}\sigma_x\sigma_y+
                  \sum_{x\in H}h_x\sigma_x\right),
\qquad \sigma_x\in\{-1,1\}.
\]
Each unordered pair is counted once. Boundary conditions are free. Zero couplings may be removed. For the geometric conclusions, \(H\) is any finite nearest-neighbor subgraph of \(\mathbb Z^3\), with \(0\le J_e\le\beta_c\). The vertex set, missing edges, and outer depth are unrestricted.

Fix once and for all \(0\ne f\in C_c^\infty(\mathbb R^3)\), \(f\ge0\). For every sufficiently large real \(N\), put \(n=\lceil N\rceil\), \(W_N(x)=f(x/N)\), and
\[
G_c(x)=\langle\sigma_0\sigma_x\rangle_{\beta_c}^{\rm free},
\quad
\chi_n=\sum_{x\in\Lambda_n}G_c(x),
\quad
V_N=\left\langle\left(\sum_xW_N(x)\sigma_x\right)^2
                                  \right\rangle_{\beta_c}^{\rm free}.
\]
The adopted reviewed source interfaces are
\[
\begin{gathered}
V_N\asymp_f N^3\chi_n,\qquad
\chi_n\longrightarrow\infty,\qquad \chi_n\le Cn^2,\\
\sup_{s\in\mathbb Z^3}\sum_x W_N(x)G_c(s-x)\le C_f\chi_n,
\qquad
\sum_xW_N(x)^2+\sum_xW_N(x)\le C_fN^3.
\tag{MP1}
\end{gathered}
\]
The first line is the previously reviewed original-state input. The whole-space bound is MT30 of [multi-terminal](multi-terminal.md), whose convolution-square and covariance Cauchy--Schwarz proof is credited to multi_terminal. In particular its supremum includes sites arbitrarily far outside the source. The final bounds follow directly from compact support and apply to all real \(N\).

On any allowed \(H\), choose the actual source restriction \(0\le w_N(x)\le W_N(x)\), extended by zero outside \(H\). Write
\[
M_w=\sum_{x\in H}w_N(x)\sigma_x,\quad
v_H=\langle M_w^2\rangle_H,\quad
D_H=-\kappa_{4,H}(M_w),\quad r_H=v_H/V_N.
\]
GKS and fixed-source free exhaustion give \(G_H(s,t)\le G_c(s-t)\) and \(0\le r_H\le1\). For a positive source the inherited finite GHS/Lebowitz bounds give \(0\le D_H\le2v_H^2\). No power-law asymptotic for \(G_c\), no numerical critical exponent, and no limiting field law is assumed.

## 2. A strict critical transmission bound with the original normalization

### 2.1 Original infrared source

The primary source is J. Fröhlich, B. Simon, and T. Spencer, *Infrared Bounds, Phase Transitions and Continuous Symmetry Breaking*, Communications in Mathematical Physics 50 (1976), 79--95, DOI [10.1007/BF01608557](https://doi.org/10.1007/BF01608557), [original author-hosted PDF](https://math.caltech.edu/SimonPapers/65.pdf).

The model convention on printed page 81 counts each nearest-neighbor pair once and uses \(J\) as its coefficient in the Gibbs exponent. Thus its \(J\) is exactly the present \(\beta\). Section 2, including the proofs of Theorems 2.1--2.3, and Theorem 3.1 with its complete proof and the positive-field explanation on pages 85--86 were read. The lattice Laplacian multiplier is \(2\sum_i(1-\cos k_i)\). For one-component Ising spins, Theorem 3.1 and its positive-field argument imply
\[
\beta_c\le\frac{I(3)}2=\frac{\mathcal W}{6},\qquad
I(3)=(2\pi)^{-3}\int_{[-\pi,\pi]^3}
                 \frac{d\theta}{\sum_{i=1}^3(1-\cos\theta_i)},
\quad \mathcal W=3I(3).
\tag{MP2}
\]
Indeed the long-range-order lower bound is \(1-I(3)/(2\beta)\); it is positive for \(\beta>I(3)/2\), and the source's positive-field/Lee--Yang argument makes this a lower bound on the squared spontaneous magnetization. Only the strict inequality above that threshold is used before taking the infimum that defines \(\beta_c\). The decimal evaluation printed in the paper is not a premise.

This use of infrared bounds concerns the full reflection-positive cubic model only. No reflection-positivity assertion is made for any deleted or partially restored graph below.

### 2.2 A self-contained tail bound

Let \(p_{2m}\) be the return probability at time \(2m\) of simple nearest-neighbor random walk on \(\mathbb Z^3\), and set
\[
\widehat p(\theta)=\frac{\cos\theta_1+\cos\theta_2+\cos\theta_3}{3}.
\]
Fourier expansion gives
\[
p_{2m}=(2\pi)^{-3}\int\widehat p(\theta)^{2m}\,d\theta,
\qquad
\mathcal W=\sum_{m\ge0}p_{2m}.
\tag{MP3}
\]
For the second identity, the torus translation by \((\pi,\pi,\pi)\) changes \(\widehat p\) to \(-\widehat p\). Averaging the two equal integrals replaces \((1-\widehat p)^{-1}\) by \((1-\widehat p^2)^{-1}\), and monotone convergence applies to its nonnegative geometric series. The bounds next prove its finiteness without assuming a Watson evaluation.

For \(m\ge1\), symmetry reduces the first integral to twice the region \(\widehat p\ge0\). On the cube \(C=[-1,1]^3\), Taylor's bound gives
\[
1-\cos\theta_i\ge\frac{11}{24}\theta_i^2,\qquad
\widehat p^{\,2m}\le
\exp\left(-\frac{11m}{36}|\theta|^2\right)
\quad(\widehat p\ge0).
\]
Extending that Gaussian integral to \(\mathbb R^3\) contributes at most
\[
\frac{54}{(11\pi)^{3/2}}m^{-3/2}
<\frac{60}{209}m^{-3/2}.
\]
The rational comparison uses only \(\pi>3\) and \(\sqrt{33}>57/10\). Off \(C\), at least one coordinate has absolute value at least one. The monotonicity of \(1-\cos\theta\) on \([0,\pi]\) gives \(1-\widehat p\ge11/72\). The remaining normalized volume is at most one, so its contribution, including the symmetry factor, is at most \(2e^{-11m/36}<2(36/47)^m\). Hence
\[
\boxed{\quad p_{2m}<
\frac{60}{209}m^{-3/2}+2\left(\frac{36}{47}\right)^m,\qquad m\ge1.\quad}
\tag{MP4}
\]
Here \(e^{11/36}>1+11/36=47/36\). Summing the Gaussian part beyond \(m=100\) by the integral test gives
\[
\sum_{m>100}p_{2m}<
\frac{12}{209}+\frac{94}{11}\left(\frac{36}{47}\right)^{101}.
\tag{MP5}
\]

### 2.3 The single exact certificate

The exact number of closed cubic walks of length \(2m\) is
\[
c_{2m}=\binom{2m}{m}
\sum_{k=0}^m\binom{m}{k}^2\binom{2k}{k},\qquad p_{2m}=c_{2m}/6^{2m}.
\]
To check the count, allocate \(a,b,c\) positive steps and the same numbers of negative steps to the three axes, with \(a+b+c=m\). Dividing \((2m)!\) by \(a!^2b!^2c!^2\) and summing gives
\(\binom{2m}{m}\sum_{a+b+c=m}\binom{m}{a,b,c}^2\). Group \(k=b+c\) and use \(\sum_b\binom{k}{b}^2=\binom{2k}{k}\).

The once-executed integer/Fraction calculation [multi-port-watson.py](../tools/multi-port-watson.py) records all 101 exact probabilities in [multi-port-watson.json](../output/multi-port-watson.json). It verifies the strict rational inequalities
\[
\sum_{m=0}^{100}p_{2m}<\frac{147}{100},
\qquad
\frac{94}{11}\left(\frac{36}{47}\right)^{101}<10^{-9},
\qquad
\frac{147}{100}+\frac{12}{209}+10^{-9}
=\frac{319230000209}{209000000000}<\frac{153}{100}.
\tag{MP6}
\]
For an independently readable finite certificate, the exact reduced numerator and denominator of the first sum are, respectively,

    968196441554217673882979450620642830831659889553424030945193216416970470913692917814138007506476098031650998341443738964202055220790637652456814085692891
    658680900944486729624961252343786623986093742831002206011541788480112545601265029350419968118452310643229653497956990479868001914379005003679036407283712

The tool supplies their exact positive gap to \(147/100\); all sign decisions are integer comparisons. There is no quadrature, floating-point sign decision, parameter scan, or reexecution of an old checker. Combining MP2--MP6 gives
\[
\boxed{\quad
\beta_c<\beta_*:=\frac{51}{200}
<t_*+\frac{t_*^3}{3}<\operatorname{arctanh}t_*,
\qquad t_*:=\frac{2499}{10000}<\frac14.
\quad}
\tag{MP7}
\]
The middle gap is \(102085833/10^{12}>0\). We use the explicit constants
\[
\rho=4t_*=\frac{2499}{2500}<1,\qquad C_*=3125.
\]
These deliberately coarse constants pay a strict inequality. Their numerical quality is irrelevant to the scale statements.

## 3. Exact cavity recursion at arbitrary real fields

Let \(Q\) be a finite simple graph with nonnegative couplings and arbitrary finite real fields \(\mathbf h\). For \(x,y\in Q\), define the nonnegative, symmetric path kernel
\[
B_Q(x,y)=1_{\{x=y\}}+
\sum_{\substack{\gamma:x\to y\ {\rm simple}\\|\gamma|\ge1}}
\prod_{e\in\gamma}\tanh J_e.
\tag{MP8}
\]
The zero-length term is the only contribution when \(x=y\). Different components have zero off-diagonal kernel.

The familiar zero-field high-temperature argument already gives \(G_Q(x,y)\le B_Q(x,y)\). For completeness, any edge subset with odd boundary \(\{x,y\}\) contains a simple \(x\)-to-\(y\) path. Remove one such path. The remaining edge subset is even and is disjoint from that path. Summing over all possible paths only overcounts nonnegative terms, and the even partition sum on the graph with the path removed is at most the full even partition sum. Division proves the assertion, including zero couplings by continuity.

The conditional arguments require more: arbitrary mixed fields. We now prove that estimate without assuming a general comparison between a mixed-field covariance and its zero-field value.

Order the neighbors of \(x\) as \(y_1,\ldots,y_d\), and put \(t_i=\tanh J_{xy_i}\). On \(Q\setminus\{x\}\), define \(\mathbf h^{(i)}\) by adding \(+J_{xy_j}\) at \(y_j\) for \(j<i\), adding \(-J_{xy_j}\) at \(y_j\) for \(j>i\), leaving the field at \(y_i\) unchanged, and leaving all other fields unchanged. The exact partition-function ratio gives
\[
\begin{split}
\langle\sigma_x\rangle_{Q,\mathbf h}
&=\tanh A_{Q,\mathbf h}(x),\\
A_{Q,\mathbf h}(x)
&=h_x+\sum_{i=1}^d
\operatorname{arctanh}
\left(t_i\langle\sigma_{y_i}\rangle_{Q\setminus\{x\},\mathbf h^{(i)}}\right).
\tag{MP9}
\end{split}
\]
To verify the formula, condition on \(\sigma_x=\pm1\). In the ratio of the two remaining partition functions, change the neighbor fields from all minus shifts to all plus shifts in the stated order. In the \(i\)-th quotient the unshifted expectation at \(y_i\) is \(m_i\), and that quotient is \((1+t_im_i)/(1-t_im_i)\). Taking half the logarithm of the full ratio yields MP9.

Apply MP9 recursively. Each child removes its parent vertex from the graph. Along a branch, the labels therefore form a simple path; conversely each simple path from the original root occurs once in this recursion. The recursion terminates. Every effective root field at every node is the original field of its label plus constants determined by the couplings and the fixed neighbor orders. These constants do not depend on any original field.

In the log-message coordinate, the edge map is
\[
\phi_J(a)=\operatorname{arctanh}(\tanh J\,\tanh a),\qquad
0\le\phi_J'(a)=
\tanh J\,\frac{1-\tanh^2a}{1-\tanh^2J\,\tanh^2a}
\le\tanh J.
\]
Differentiate the finite recursion with respect to an original field \(h_y\). Its appearances are exactly the nodes labeled \(y\); the derivative from each such node is bounded by the product of the edge transmissions on its simple root path, since the final root \(\tanh\) derivative is at most one. All derivatives are nonnegative. At \(y=x\) only the root occurrence exists and its derivative is at most one. Thus
\[
\boxed{\quad
0\le\operatorname{Cov}_{Q,\mathbf h}(\sigma_x,\sigma_y)
=\partial_{h_y}\langle\sigma_x\rangle_{Q,\mathbf h}
\le B_Q(x,y),\qquad \mathbf h\in\mathbb R^{Q}.
\quad}
\tag{MP10}
\]
This is an exact finite graph proof. There is no infinite computation-tree measure, limiting boundary assignment, or assumption on signs of the fields.

If \(Q\) has maximum degree at most five and \(J_e\le\beta_c\), a path of length \(k\ge1\) has at most \(5\cdot4^{k-1}\) possibilities. MP7 gives
\[
\sup_x\sum_y B_Q(x,y)
\le1+\frac{5t_*}{1-4t_*}
=\frac{12499}{4}<C_*.
\tag{MP11}
\]
For a nearest-neighbor lattice subgraph, the same count restricted to lengths at least \(\|x-y\|_1\) gives
\[
B_Q(x,y)\le C_*\rho^{\|x-y\|_1}.
\tag{MP12}
\]
For \(x\ne y\), the prefactor is exactly bounded by \(5/[4(1-\rho)]=3125\); the diagonal also satisfies MP12.

For any real source \(b\) on \(Q\), symmetry and \(2|b_xb_y|\le b_x^2+b_y^2\) now imply
\[
\operatorname{Var}_{Q,\mathbf h}\left(\sum_xb_x\sigma_x\right)
\le C_*\sum_xb_x^2,\qquad
\log E_{Q,\mathbf h}e^{z(M_b-E_{Q,\mathbf h}M_b)}
\le\frac{C_*z^2}{2}\sum_xb_x^2,\quad z\in\mathbb R.
\tag{MP13}
\]
The second inequality follows by twice integrating the first along the actual source field \(\mathbf h+zb\). This route includes negative \(z\) and mixed signs of \(b\). A zero source or an empty graph gives equality.

## 4. A degree-five remainder and the actual nonlinear source on its complement

Return to an arbitrary allowed cubic \(H\) at zero field and any nonnegative source \(w\). Let \(S\subset V(H)\) be any set such that \(Q=H\setminus S\) has maximum degree at most five. No condition is imposed on cycles or interactions within \(S\), on its cardinality, or on the number of edges connecting it to \(Q\).

For a configuration \(\tau\in\{-1,1\}^S\), set
\[
g_0(\tau)=E_H(M_w\mid\sigma_S=\tau),\qquad
a_s=w_s+
\sum_{\substack{j\in Q\\sj\in E(H)}}J_{sj}
\sum_{x\in Q}w_x B_Q(x,j),\qquad
\mathcal A_{S,H}(w)=\sum_{s\in S}a_s.
\tag{MP14}
\]
Conditional on \(\tau\), the exact law on \(Q\) has fields
\(h_j(\tau)=\sum_{s\in S}J_{sj}\tau_s\). These are finite real fields, possibly of mixed signs. MP13 applies uniformly to every \(\tau\) and every further source tilt.

Flip just the spin \(\tau_s\) from minus to plus. The direct source at \(s\) increases by \(2w_s\); the field at each adjacent \(j\in Q\) increases by \(2J_{sj}\). Integrate the actual conditional covariances along these field changes and use MP10. This proves
\[
0\le g_0(\tau^{s,+})-g_0(\tau^{s,-})\le2a_s.
\tag{MP15}
\]
In particular \(a_s\le\|w\|_\infty(1+6\beta_*C_*)\). The graph on \(Q\), including all its loops, is unchanged along the field interpolation.

Let \(\ell(\tau)=\sum_{s\in S}a_s\tau_s\). Both \(\ell-g_0\) and \(\ell+g_0\) are increasing by MP15. The actual marginal law on \(S\) inherits FKG positive association from \(H\). It is not replaced by an independent or pair-interaction approximation. Consequently
\[
0\le\operatorname{Cov}_H(\ell-g_0,\ell+g_0)
=\operatorname{Var}_H\ell-\operatorname{Var}_H g_0.
\]
Conditional variance decomposition and MP13 give the finite source-square budget
\[
\boxed{\quad
v_H(w)\le C_*\sum_{x\in Q}w_x^2+
\sum_{s,t\in S}a_sa_tG_H(s,t).
\quad}
\tag{MP16}
\]
This is the same FKG compression mechanism used for a forest remainder in CS13 of [cycle-scale](cycle-scale.md); the new ingredient is the exact arbitrary-field estimate for a degree-five remainder with unrestricted cycle complexity.

The actual residual and pressure comparison are also explicit:
\[
\boxed{\quad
E_H(M_w-g_0(\sigma_S))^2\le C_*\sum_{x\in Q}w_x^2,
\qquad
0\le\log E_He^{hM_w}-\log E_He^{h g_0(\sigma_S)}
\le\frac{C_*h^2}{2}\sum_{x\in Q}w_x^2,\quad h\in\mathbb R.
\quad}
\tag{MP17}
\]
At each fixed \(\tau\), the conditional centered variable has mean zero and the uniform subGaussian bound MP13. Its conditional moment-generating function lies between one, by Jensen, and the displayed Gaussian upper bound. Multiply by \(e^{hg_0(\tau)}\), integrate under the same actual zero-field marginal of \(\sigma_S\), and take logarithms. This proves both pressure inequalities; the variance bound follows from conditional variance decomposition.

Spin flip makes \(g_0\) odd, but \(g_0\) is generally nonlinear. No Lee--Yang property is asserted for it. The frozen \(g_0\) in MP17 is not the conditional mean under the tilted law, and the pressure bracket is not differentiated to obtain a magnetic-response bracket. Cases \(S=\varnothing\) and \(S=H\) respectively recover MP13 and the identity with zero residual.

## 5. Original normalization and source-local density

Define a fixed lattice kernel
\[
C_\kappa=1+\frac{6\beta_*C_*}{\rho},\qquad
\kappa(z)=C_\kappa\rho^{\|z\|_1},\qquad
K_\kappa=\sum_z\kappa(z)
=C_\kappa\left(\frac{1+\rho}{1-\rho}\right)^3<\infty.
\tag{MP18}
\]
By MP12 and \(\|x-j\|_1\ge\|x-s\|_1-1\) for adjacent \(j,s\),
\[
a_s\le(\kappa*w)(s),\qquad
\sum_{s\in S}a_s\le\sum_{s\in S}(\kappa*w)(s).
\tag{MP19}
\]
The direct term \(w_s\) is included because \(C_\kappa\ge1\).

For \(0\le w_N\le W_N\), let \(a\) be zero off \(S\). Nonnegative convolution, MP1 and MP19 imply
\[
\sup_{s\in\mathbb Z^3}\sum_{t\in S}G_c(s-t)a_t
\le\sup_s(G_c*\kappa*w_N)(s)
\le K_\kappa C_f\chi_n.
\]
Use this as one row of the quadratic form in MP16, together with \(G_H\le G_c\). The result is uniform in the actual graph, its outer depth, the source restriction, and \(S\):
\[
\boxed{\quad
\frac{v_H(w_N)}{V_N}
\le\frac{C_f}{\chi_n}+
\frac{C_f}{N^3}\mathcal A_{S,H}(w_N)
\le\frac{C_f}{\chi_n}+
\frac{C_f}{N^3}\sum_{s\in S}(\kappa*w_N)(s).
\quad}
\tag{MP20}
\]
Constants absorb the fixed kernel, the fixed source, and the adopted constants in MP1. Since \(a_s\le C_f\), the coarser version is
\[
r_H\le C_f\left(\chi_n^{-1}+\frac{|S|}{N^3}\right),\qquad
\frac{D_H}{V_N^2}\le2r_H^2.
\tag{MP21}
\]
For \(h=z/\sqrt{V_N}\), MP17 also gives a normalized pressure error at most \(C_fz^2/\chi_n\), and a normalized mean-square residual at most \(C_f/\chi_n\).

Here is the needed finite spatial truncation, which prevents a remote set \(S\) from inflating the count. Let
\[
K_N=\{x\in\mathbb Z^3:W_N(x)>0\},\qquad
K_N^{+L}=\{s:\operatorname{dist}_1(s,K_N)\le L\},
\quad
\epsilon(L)=\sum_{\|z\|_1>L}\kappa(z),\qquad L\in\mathbb Z_{\ge0}.
\]
Nonnegative summation gives
\[
\sum_{s\in S\setminus K_N^{+L}}a_s
\le\left(\sum_xw_N(x)\right)\epsilon(L)
\le C_fN^3\epsilon(L),\qquad
\mathcal A_{S,H}(w_N)
\le C_f|S\cap K_N^{+L}|+C_fN^3\epsilon(L).
\tag{MP22}
\]
The shell count in \(\mathbb Z^3\) is \(4j^2+2\) for \(j\ge1\), so the error is completely explicit:
\[
\begin{split}
\epsilon(L)=C_\kappa\rho^{L+1}\bigg[
&4\left(\frac{(L+1)^2}{1-\rho}
+\frac{2(L+1)\rho}{(1-\rho)^2}
+\frac{\rho(1+\rho)}{(1-\rho)^3}\right)
+\frac{2}{1-\rho}\bigg]\longrightarrow0.
\tag{MP23}
\end{split}
\]
No outer-volume term is omitted.

Fix \(\eta>0\). First choose a fixed integer \(L=L(f,\eta)\) so the contribution of MP23 in MP20 is at most \(\eta/4\), then choose \(N\) so \(C_f/\chi_n\le\eta/4\). Equations MP20--MP22 imply
\[
\boxed{\quad
v_H(w_N)\ge\eta V_N
\quad\Longrightarrow\quad
|S\cap K_N^{+L}|\ge c_{f,\eta}N^3.
\quad}
\tag{MP24}
\]
This holds for every sufficiently large real \(N\) and every allowed finite free outer graph, with the same \(L,c_{f,\eta}\). A source restriction that is zero gives no retained-variance case. The constants are not intended to optimize the layer width.

One useful graph-intrinsic choice is
\[
S_6(H)=\{x\in H:\deg_H(x)=6\},
\tag{MP25}
\]
with degree computed in the positive-coupling graph. Every vertex of \(H\setminus S_6(H)\) had degree at most five even before deleting \(S_6(H)\). Thus MP20--MP24 apply: a graph retaining an original critical source variance fraction must have a positive local volume density of fully connected degree-six vertices. This is a necessary condition only, and supplies no sufficiency theorem.

## 6. A full-source matching deletion with an extensive biconnected core

Let \(e_1,e_2,e_3\) be the coordinate unit vectors. Define the staggered matching
\[
\mathcal M=
\{\{x,x+e_1\}:x_1+x_2+x_3\text{ is even}\}.
\tag{MP26}
\]
Every even-parity vertex supplies exactly its displayed edge. Every odd-parity vertex is the right endpoint of exactly the edge from \(x-e_1\), and no other such edge. Hence \(\mathcal M\) is a perfect matching.

The infinite complement \(H_0=\mathbb Z^3\setminus\mathcal M\) has degree exactly five and retains every site. It remains genuinely connected in all three directions. A removed edge from even \(x\) has the retained length-three detour
\[
x,\quad x+e_2,\quad x+e_2+e_1,\quad x+e_1.
\]
The transverse edges are never removed and the middle positive \(e_1\) edge starts at an odd vertex. Replacing each missing edge along a nearest-neighbor path gives
\(\|x-y\|_1\le d_{H_0}(x,y)\le3\|x-y\|_1\). In particular this is not a collection of disconnected planes.

For the induced cube \(\Lambda_L=[-L,L]^3\cap\mathbb Z^3\), put \(q=2L+1\ge3\), and delete the matching edges it contains. Each of the \(q^2\) coordinate-\(e_1\) lines has \(q-1\) edges and loses exactly \((q-1)/2\). The remaining graph has
\[
|V|=q^3,\qquad
|E|=\frac52q^2(q-1)=\frac56|E(\Lambda_L)|,\qquad
R=|E|-|V|+1=\frac32q^3-\frac52q^2+1.
\tag{MP27}
\]
It is biconnected. Each fixed-first-coordinate \(q\)-by-\(q\) transverse grid remains connected after deletion of any one vertex. Between each pair of adjacent transverse grids there are at least \((q^2-1)/2\ge4\) retained matching-position edges with disjoint endpoints, so deletion of one vertex cannot remove them all. The surviving transverse grids and joining edges therefore remain connected. Thus there is one biconnected block and its cycle rank \(R\) has volume order. The bounded-block-rank hypothesis in CCR13--CCR15 of [collective-clock-response](collective-clock-response.md) does not cover this family.

For all source-containing such boxes and all restrictions \(0\le w_N\le W_N\), MP13 gives
\[
\boxed{\quad
v_{H_0}(w_N)\le C_*\sum_xw_N(x)^2\le C_fN^3,\qquad
\frac{v_{H_0}(w_N)}{V_N}\le\frac{C_f}{\chi_n},\qquad
\frac{D_{H_0}(w_N)}{V_N^2}\le\frac{C_f}{\chi_n^2}\longrightarrow0.
\quad}
\tag{MP28}
\]
The same assertion holds after any further deletions and for any finite free outer shape. The full source \(w_N=W_N\) is allowed. In the singleton-block source decomposition of CR, its transmitted mass is \(\sum_xW_N(x)\asymp_f N^3\), and the number of active source ports is also of order \(N^3\). The lower counts follow because the fixed continuous nonzero \(f\ge0\) is bounded below by a positive constant on some open ball. Thus extensive ports, extensive loops, and a fixed retained edge fraction do not by themselves pay an original-scale variance fraction.

Now let \(H_+\) be any allowed finite outer graph, with any couplings in \([0,\beta_c]\), and hold its source \(w_N\) fixed. Delete every matching edge of \(H_+\) to form \(H_-\). A vertex with positive degree six in \(H_+\) had its matching edge present and loses it; a vertex with smaller degree already has degree at most five. Hence \(H_-\) has maximum degree five without any regularity assumption on the outer shape.

For a set \(E\subset\mathcal M\cap E(H_+)\), restore just the edges in \(E\), with their actual endpoint strengths, obtaining \(H_E\). Let \(S(E)\) be their endpoints. The edges of a matching have disjoint endpoints, so \(|S(E)|=2|E|\), and \(H_E\setminus S(E)\) is a subgraph of \(H_-\). Equations MP20--MP24 imply
\[
\boxed{\quad
\frac{v_{H_E}(w_N)}{V_N}
\le C_f\left(\frac1{\chi_n}+\frac{|E|}{N^3}\right),
\qquad
\frac{D_{H_E}(w_N)}{V_N^2}
\le2\left(\frac{v_{H_E}(w_N)}{V_N}\right)^2.
\quad}
\tag{MP29}
\]
In particular, restoring \(o(N^3)\) matching edges cannot retain a fixed original variance fraction.

The stronger local statement uses the actual \(a_s\) of MP14 with \(S=S(E)\) and \(Q=H_E\setminus S(E)\). If \(v_{H_E}\ge\eta V_N\), then at least \(c_{f,\eta}N^3\) endpoints lie in \(K_N^{+L}\). Since each matching edge has two endpoints, at least \((c_{f,\eta}/2)N^3\) restored edges have an endpoint in that fixed-thickness source neighborhood. The other endpoint is in \(K_N^{+(L+1)}\). Arbitrarily many restored edges outside it cannot supply this local density through an enlarged global \(|E|\).

## 7. What complete restoration does pay at the original field scale

Fix \(0<\eta<1\), and suppose an endpoint \(H_+\) from Section 6 satisfies \(v_+\ge\eta V_N\). This is a stated condition, not a claim about every finite outer graph. For the full source, such genuine finite free boxes exist at each fixed real \(N\), by the prescribed fixed-cylinder free exhaustion. No bound on the necessary outer depth is used. Let \(H_-\) again be its matching deletion and \(r_\pm=v_\pm/V_N\). Then
\[
0\le r_-\le C_f/\chi_n,\qquad
\frac{v_+-v_-}{V_N}\ge\eta-\frac{C_f}{\chi_n}.
\tag{MP30}
\]
Thus the total second-order restoration is macroscopic.

For real \(z\), define actual normalized pressures and responses
\[
p_\pm(z)=\log E_\pm\exp\left(\frac{zM_w}{\sqrt{V_N}}\right),
\qquad m_\pm(z)=p_\pm'(z).
\]
The law and its entire field-dependent denominator are the actual finite Ising ones. The already reviewed Lee--Yang/Jensen bound, equation (11) of [real-response](real-response.md) or MS10.12 of [magnetic-scale-10](magnetic-scale-10.md), states
\[
\frac{m_+(z)}z\ge
\frac{r_+}{1+r_+z^2\delta_+/3}
\ge\frac{\eta}{1+\eta z^2/3},\qquad
\delta_+=D_+/(2v_+^2)\in(0,1],\quad z>0.
\tag{MP31}
\]
The second step uses \(\delta_+\le1\) and monotonicity of \(r/(1+rz^2/3)\). This finite analytic inequality is credited as inherited, not a new theorem of the present manuscript.

GHS gives \(0\le m_-(z)\le r_-z\) for \(z\ge0\). Integrating these actual response bounds gives
\[
\boxed{\begin{split}
m_+(z)-m_-(z)
&\ge z\left(\frac{\eta}{1+\eta z^2/3}-r_-\right),\qquad z>0,\\
p_+(z)-p_-(z)
&\ge\frac32\log(1+\eta z^2/3)-\frac12r_-z^2,\qquad z\in\mathbb R.
\end{split}}
\tag{MP32}
\]
The response is odd and the pressure is even. For each fixed nonzero \(z\), the pressure lower bound is positive for all sufficiently large \(N\), and \(\operatorname{sgn}(z)[m_+(z)-m_-(z)]\) has the strictly positive lower bound obtained from the first line at \(|z|\). These conclusions do not differentiate a coupling-ordered pressure inequality.

There is also a uniform relative statement on growing windows:
\[
0\le\frac{m_-(z)}{m_+(z)}
\le\frac{r_-}{\eta}\left(1+\frac{\eta z^2}{3}\right),
\qquad
0\le\frac{p_-(z)}{p_+(z)}
\le\frac{r_-}{\eta}\left(1+\frac{\eta z^2}{3}\right),
\qquad z>0.
\tag{MP33}
\]
For the pressure bound, integrate the coarser lower response bound
\(m_+(s)\ge\eta s/(1+\eta z^2/3)\) for \(0\le s\le z\). For every \(T_N\) with \(T_N^2=o(\chi_n)\), both displayed ratios tend uniformly to zero on \(0<z\le T_N\). The complete matching restoration therefore captures asymptotically all endpoint response and pressure on those actual source-field windows.

For any ordering of the restored matching edges, let \(H_{e,s}\) be the intermediate genuine graph with the current edge at coupling \(s\in[0,J_e]\), all previously restored edges at their endpoint strength, and all later matching edges absent. Differentiating the actual partition functions at fixed source field gives the exact nonnegative pressure sum
\[
\begin{split}
p_+(z)-p_-(z)
={}&\sum_{e=uv\in\mathcal M\cap E(H_+)}
\int_0^{J_e}
\left[
\langle\sigma_u\sigma_v\rangle_{H_{e,s},\,\mathbf h=z w_N/\sqrt{V_N}}
-\langle\sigma_u\sigma_v\rangle_{H_{e,s},\,0}
\right]\,ds .
\tag{MP34}
\end{split}
\]
At \(z\ge0\), every integrand is nonnegative by GKS, by raising the site fields from zero to the stated nonnegative fields; negative \(z\) follows from spin flip. MP32 is consequently a scale lower bound on a collective actual field-energy response. No per-edge all-even-source inequality is assumed.

The known fourth certificate has a different budget. For a single physical edge addition, the reviewed MT8 inequality gives
\(\Delta D_e\ge3(\Delta v_e)^2\). Along any ordered restoration path, MT30--MT32 give
\[
0\le\frac{3\sum_e(\Delta v_e)^2}{V_N^2}
\le C_f\frac{\chi_n}{N^3}\le\frac{C_f}{N}\longrightarrow0,
\qquad
\sum_e\Delta v_e=v_+-v_-\ge(\eta-o(1))V_N.
\tag{MP35}
\]
The old microscopic checker is not rerun. The source, finite-law path, and arbitrary outer-depth hypotheses here are exactly those of that reviewed estimate. Equation MP35 bounds the explicit squared-increment contribution, not the full \(\Delta D\); the additional nonnegative higher response remainder in MT11 is not estimated here. A general lower bound \(3(\sum_e\Delta v_e)^2\) cannot be substituted for \(3\sum_e(\Delta v_e)^2\). Likewise MP32 can be paid by a change in Gaussian variance and does not establish a fourth amplitude.

## 8. Read scope, failed upgrades, and the remaining question

The new strict input in Section 2 is the original FSS bound with its normalization checked, plus the elementary Watson tail and fixed integer certificate. The acquired original PDF has 1,404,869 bytes and SHA256 108b70f69d707c77c46bb4d4870c9df43be635394d3013be043f8f1a566178e1. Its printed pages 81--86, including the full arguments specified in Section 2.1, were rendered locally and read. The downloaded source PDF and temporary page renders are acquisition material; the reproducible new certificate and all arguments are retained in this unit.

The full peer Ising 3.3.6 manuscript [batch16-cycle-retained-margin-counterexample.md](https://github.com/TheorySwampland/ising-model/blob/3f4424e14234e47fa5fc8c49252d5959a7e515cd/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch16-cycle-retained-margin-counterexample.md) was read at verified Git blob 477564ffdcf2c7bec3574ac93a51dd503ac5ac8f, 23,164 bytes, SHA256 98111d27e882778e97aaf72c5a9929b7f36f3e2c89e658ec6f803130f5efb337. Its self-contained finite-cycle calculation was reconstructed from the displayed two-point/transfer-matrix formulas and rational bounds. It proves failure of the strengthened margin \(E+D_0\le2K\) on a 256-cycle at \(\tanh J=31/32\), where \(K=-\kappa_4/2\), \(D_0=\sum_iw_iF_i^3\), and \(E\) is the stated overlap-inverse certificate. That \(J=(\log63)/2\) is outside the present original critical coupling range. Its later source-cone ancestry and gluing assertions were not imported without their preceding proofs. It does not disprove MP10 or MP28, and it is not used as a premise of any theorem here.

The suggested peer 3.3.3 random-deletion and 3.3.5 mass-truncation notes were not needed for this proof and were not adopted. Concurrent batch-11 pin-source and radial-law manuscripts are independent; no unfrozen conclusion from them is a premise.

Three tempting upgrades are deliberately left unproved. First, a large port count or volume-order cycle rank is not a variance-retention certificate, as MP28 shows. Second, a macroscopic sum of true variance increments does not turn the vanishing microscopic fourth sum in MP35 into a positive fourth amplitude. Third, the pressure control of the nonlinear conditional source in MP17 gives no Lee--Yang theorem for that source and no derivative comparison of its true tilted mean.

The next useful response object must involve a positive density of the source-carrying degree-six structure, or a collective estimate that retains its nonlinear response under a volume-order restoration. MP20, MP29 and MP34 supply precise finite interfaces for such work. They do not establish \(\Delta_\sigma\), a pure-power normalization, uniqueness of a scaling limit over all real mesh sizes, non-Gaussianity, the full Osterwalder--Schrader properties and clustering, smooth separated kernels, or Möbius covariance required by the original problem.
