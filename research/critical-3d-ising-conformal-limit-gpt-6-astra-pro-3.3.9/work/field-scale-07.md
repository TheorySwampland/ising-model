# Local magnetic spectral measures and bridge zero certificates

Ising 3.3.9, batch 07. Author: zero_pressure. Frozen read-only repository reference: c70b75741b7c07cd559acbfcfb434bf24c40c240. The [complete problem](../input/problem.md) remains open. This note proves finite ferromagnetic graph statements and their explicitly stated fixed-source free-state consequences. It does not prove an original three-dimensional positive limiting fourth amplitude.

## Result and source boundary

The nonnegative weighted magnetic response at each individual spin has a positive spectral measure on the same Lee–Yang zeros as the total source. This gives an imaginary-field lower response using only its zero-field two-point row. For two arbitrary finite ferromagnets joined by one actual bridge, it yields a first-zero bound from two endpoint responses, raw first-zero monotonicity in that bridge coupling, and a real-pressure gain formula. A star of internally arbitrary finite blocks has a related phase-sum certificate. These are restricted graph operations; no first-zero order for a bond added inside an already connected graph is claimed.

The half-plane statement is a spin-one-half instance of Newman's inequalities, with a direct proof in Barry Simon, [arXiv:2111.00650v1](https://arxiv.org/pdf/2111.00650), Lemma 2.4 and Theorem 2.5. Those statements and their proofs, together with the Herglotz formula (2.19), were read. The finite one-spin argument is reconstructed below, including a nonvanishing coefficient and zero source weights. No novelty for that half-plane inequality is claimed. The local spectral and bridge deductions below are supplied with complete proofs rather than attributed to an unread source.

The other new literature intake was the main body of Borgnia–Chung–Shapiro, [arXiv:2609.25348v1](https://arxiv.org/html/2609.25348v1), Sections 1–5. Its higher-dimensional discussion explicitly retains separately wired block mixing, a susceptibility lower amplitude, and a critical magnetization upper bound as additional inputs. No such three-dimensional estimate is imported here. Its Appendix A and the unresolved general zero-order chain were not reopened as proof premises. See [the branch record](../msg/field-scale-07.md).

## 1. Model, local response, and zeros

Let \(G\) be any finite free zero-field pair Ising graph, with finite nonnegative couplings \(J_e\), parallel edges combined if desired. It may be disconnected. Let \(w_x\ge0\). Write
\[
 M_G=\sum_xw_x\sigma_x,\qquad
 L_G(h)=E_G e^{hM_G},\qquad
 V_G=E_GM_G^2,\qquad D_G=-\kappa_4(M_G).
 \tag{FS1}
\]
The field \(h w_x\) is the dimensionless coefficient in the Gibbs exponent. For a specified vertex \(x\), define
\[
 m_{G,x}(h)=\frac{E_G[\sigma_xe^{hM_G}]}{L_G(h)},\quad
 F_{G,x}=E_G[\sigma_xM_G]=\sum_yw_yG_G(x,y),
\]
\[
 D_{G,x}=-\kappa_G(\sigma_x,M_G,M_G,M_G)
 =3V_GF_{G,x}-E_G[\sigma_xM_G^3].
 \tag{FS2}
\]
Thus \(\sum_xw_xF_{G,x}=V_G\) and \(\sum_xw_xD_{G,x}=D_G\). Source weights at the specified vertex may be zero.

For a nonzero source, \(V_G>0\). Ordinary weighted Lee–Yang and boundedness of \(M_G\) give a nonempty discrete set of positive raw zero distances \(\rho\), with multiplicities \(n_\rho\), and
\[
 L_G(h)=\prod_{\rho>0}(1+h^2/\rho^2)^{n_\rho},\qquad
 V_G=2\sum_\rho n_\rho/\rho^2,\qquad
 D_G=12\sum_\rho n_\rho/\rho^4.
 \tag{FS3}
\]
These are the already used bounded-source sum rules in [zero-boundary-transfer.md](zero-boundary-transfer.md). Denote the first positive distance by \(r_G\). Set \(r_G=\infty\), \(L_G=1\), and all other quantities in FS1–FS2 equal to zero if the entire source is zero. No division by its variance is then made.

For complex \(z\) away from the real zeros, put
\[
 {\cal A}_{G,x}(z)=-i\,m_{G,x}(iz).
 \tag{FS4}
\]
Spin flip makes this an odd meromorphic function, real on real intervals where \(L_G(iz)\ne0\).

## 2. A positive local spectral measure

**Theorem 1.** There are numbers \(c_{G,x,\rho}\ge0\), some possibly zero, such that
\[
 \boxed{\quad
 {\cal A}_{G,x}(z)
 =\sum_{\rho>0}\frac{2c_{G,x,\rho}z}{\rho^2-z^2},
 \qquad
 m_{G,x}(h)
 =\sum_{\rho>0}\frac{2c_{G,x,\rho}h}{\rho^2+h^2}.
 \quad}
 \tag{FS5}
\]
The sums converge locally uniformly away from their poles. They satisfy
\[
 2\sum_\rho\frac{c_{G,x,\rho}}{\rho^2}=F_{G,x},\qquad
 12\sum_\rho\frac{c_{G,x,\rho}}{\rho^4}=D_{G,x},\qquad
 \sum_xw_xc_{G,x,\rho}=n_\rho.
 \tag{FS6}
\]
A zero of the total partition function may be a removable singularity for an individual marked response. Its coefficient in FS5 is then zero. Every actual pole of a local response is simple, including when the partition zero is multiple.

### 2.1 Half-plane proof, including vanishing source coordinates

First suppose all weights on the finite vertex set are strictly positive. Fix \(z\) in the open upper half-plane and set \(h_y=izw_y\), so every \({\rm Re}\,h_y<0\). With all fields other than \(h_x\) fixed, write the unnormalized partition function as
\[
 Z(\mathbf h)=A e^{h_x}+B e^{-h_x}.
 \tag{FS7}
\]
The coefficient \(B\) is nonzero. Indeed, pinning \(\sigma_x=-1\) leaves the original ferromagnetic graph on the other vertices with fields \(h_y-J_{xy}\), where parallel incident couplings are summed. All their real parts remain strictly negative, so ordinary multivariate Lee–Yang gives nonvanishing. For an empty remaining graph the coefficient is a positive constant.

If \(A\ne0\), a root in the variable \(h_x\) would satisfy \(e^{2h_x}=-B/A\). Nonvanishing throughout the left half-plane therefore gives \(|B/A|\ge1\). If \(A=0\), the following conclusion is immediate as well. At the actual \(h_x\), let \(q=e^{2h_x}A/B\). Then \(|q|<1\) and
\[
 m_{G,x}(iz)=\frac{q-1}{q+1},\qquad
 {\rm Re}\,m_{G,x}(iz)
 =\frac{|q|^2-1}{|q+1|^2}<0.
 \tag{FS8}
\]
Consequently \({\rm Im}\,{\cal A}_{G,x}(z)>0\).

For general nonnegative weights, replace every weight by \(w_y+\epsilon\), with \(\epsilon>0\), before passing to the limit at this fixed finite graph. The exponential polynomials converge locally uniformly. Their limiting partition function is not identically zero, since it equals one at zero; Hurwitz gives nonvanishing in the upper and lower half-planes. The ratios therefore converge locally uniformly there, and
\[
 {\rm Im}\,{\cal A}_{G,x}(z)\ge0,\qquad {\rm Im}\,z>0.
 \tag{FS9}
\]
Thus the local response is an odd Herglotz function, including the possibility that it vanishes identically. This proof uses no coupling monotonicity of higher cumulants.

### 2.2 Representation and residues

The Herglotz representation on the half-plane, obtained from the disk formula by the Cayley map, writes such a function as a nonnegative linear term plus an integral of real simple-pole kernels. Here the function is meromorphic on the whole plane and real on every real interval outside the discrete partition zeros. The representing measure is therefore supported on those zeros. Oddness pairs the atoms at \(\rho\) and \(-\rho\), with the same nonnegative mass \(c_{G,x,\rho}\), giving
\[
 {\cal A}_{G,x}(z)=a_xz+
 \sum_{\rho>0}\frac{2c_{G,x,\rho}z}{\rho^2-z^2},
 \quad a_x\ge0,\quad
 \sum_\rho\frac{c_{G,x,\rho}}{1+\rho^2}<\infty.
 \tag{FS10}
\]
For completeness, the support assertion follows from the Poisson representation of the nonnegative harmonic function \({\rm Im}\,{\cal A}\): analytic continuation with real boundary values through an open interval forces zero representing mass there. An atom of mass \(c\) produces the term \(c/(\rho-z)\), so its residue is \(-c\). Pairing the two atoms cancels the usual real compensator. There is no atom at zero because \({\cal A}\) is analytic there, and its real constant is zero by oddness.

On the imaginary axis,
\[
 {\cal A}_{G,x}(iy)=i\,m_{G,x}(y),\qquad
 |m_{G,x}(y)|\le1\quad(y>0).
\]
Since \(a_x=\lim_{y\to\infty}{\rm Im}\,{\cal A}(iy)/y\), the linear term vanishes. This proves FS5. Local convergence near zero, or monotone convergence of the differentiated positive kernels, now gives the first two identities in FS6 from
\[
 m_{G,x}(h)=F_{G,x}h-D_{G,x}h^3/6+O(h^5).
\]
Finally
\[
 -\frac{d}{dz}\log L_G(iz)=\sum_xw_x{\cal A}_{G,x}(z).
 \tag{FS11}
\]
The residue of the left side at a zero \(\rho\) of multiplicity \(n_\rho\) is \(-n_\rho\). Equating residues proves the final identity in FS6. This also checks the multiplicity normalization. QED.

### 2.3 Consequences using only two-point data

For every \(0\le s<r_G\),
\[
 \boxed{\quad {\cal A}_{G,x}(s)\ge sF_{G,x},\qquad
 {\cal A}'_{G,x}(s)\ge F_{G,x},\qquad D_{G,x}\ge0.\quad}
 \tag{FS12}
\]
Each inequality follows term by term in FS5. If \(F_{G,x}=0\), every coefficient in that representation is zero and the response is identically zero.

For every real \(h\ge0\),
\[
 \frac{hF_{G,x}}{1+h^2/r_G^2}
 \le m_{G,x}(h)\le hF_{G,x}.
 \tag{FS13}
\]
When the source is nonzero, FS3 gives \(r_G^{-2}\le V_G/2\), so
\[
 m_{G,x}(t/\sqrt{V_G})
 \ge \frac{tF_{G,x}}{\sqrt{V_G}(1+t^2/2)},\qquad t\ge0.
 \tag{FS14}
\]
No unknown fourth amplitude occurs here. More generally, \(m_{G,x}(\sqrt u)/\sqrt u\), continuously defined at \(u=0\), is completely monotone in \(u\ge0\), with derivatives obtained by differentiating FS5.

At each fixed finite source and fixed marked vertex, FS5 and FS12–FS14 also hold in the original infinite critical free state. First exhaust by genuine outer free graphs. The numerator, denominator and all fixed-source spin moments converge locally uniformly as entire functions, since both \(M\) and \(\sigma_x\) are bounded local observables. The ratios converge away from limiting zeros, preserving the Herglotz property; the same representation proof then applies to the limiting bounded-source marginal. The outer-volume limit is taken before any change of source scale.

## 3. One bridge between arbitrary finite ferromagnets

Let \(A,B\) have disjoint vertex sets and no previous interactions between them. Their internal graphs may contain arbitrary cycles. Choose \(u\in A,v\in B\), and add exactly one edge of coupling \(J\ge0\), with \(t=\tanh J\). Keep the two sources unchanged and use their sum on the joined graph \(H_t\).

Summing the bridge factor \(e^{J\sigma_u\sigma_v}=\cosh J(1+t\sigma_u\sigma_v)\), and using zero-field symmetry on each independent component, gives the exact normalized identity
\[
 \boxed{\quad
 L_{H_t}(h)=L_A(h)L_B(h)
 \bigl[1+t\,m_{A,u}(h)m_{B,v}(h)\bigr].
 \quad}
 \tag{FS15}
\]
The formula as a product of quotients is used only away from child zeros. The corresponding identity between entire numerators is valid everywhere.

Write \(r=\min(r_A,r_B)\), and for real \(s\) put
\[
 C_G(s)=L_G(is),\qquad
 N_{G,x}(s)=-i E_G[\sigma_xe^{isM_G}].
\]
Both functions are real and continuous. On \(0<s<r\), each \(C_G>0\), and FS12 gives \(N_{G,x}=C_G{\cal A}_{G,x}\ge0\). Therefore
\[
 C_{H_t}(s)=C_A(s)C_B(s)-tN_{A,u}(s)N_{B,v}(s).
 \tag{FS16}
\]

**Theorem 2.** If the combined source is nonzero, then \(r_{H_t}\le r\), and
\[
 \boxed{\quad
 r_{H_t}\le
 \min\left\{r_A,r_B,\frac1{\sqrt{tF_{A,u}F_{B,v}}}\right\}
 \quad}
 \tag{FS17}
\]
whenever \(tF_{A,u}F_{B,v}>0\). The extra reciprocal-square-root bound is omitted when that product is zero. Moreover \(r_{H_t}\) is nonincreasing in \(t\in[0,1)\).

**Proof.** The source is bounded and nonzero, so at least one of \(r_A,r_B\) is finite. At \(s=r\), continuity in FS16 gives \(C_{H_t}(r)\le0\): the first product is zero, while both limits of \(N\) are nonnegative. Since \(C_{H_t}(0)=1\), a zero occurs in \((0,r]\). This argument covers a removable marked pole at a child zero; a divergence of either local response is not assumed.

Before \(r\), the first joined zero is exactly the first solution of
\[
 t\,{\cal A}_{A,u}(s){\cal A}_{B,v}(s)=1.
 \tag{FS18}
\]
If no such solution exists in \((0,r)\), the first zero is \(r\). When both endpoint responses are positive, their product is strictly increasing by FS12. Increasing \(t\) lowers its threshold; a first zero already at \(r\) cannot move outward because the preceding endpoint argument holds for every \(t\). If either response vanishes, FS15 is independent of \(t\).

For the additional bound, set \(s_0=(tF_{A,u}F_{B,v})^{-1/2}\). If \(r\le s_0\), the endpoint result suffices. Otherwise FS12 gives \(t{\cal A}_{A,u}(s_0){\cal A}_{B,v}(s_0)\ge1\), so FS16 is nonpositive at \(s_0\). QED.

This is a raw zero bound. With the joined graph's own variance,
\[
 V_{H_t}=V_A+V_B+2tF_{A,u}F_{B,v},\qquad
 \sqrt{V_{H_t}}\,r_{H_t}
 \le\sqrt{\frac{V_{H_t}}{tF_{A,u}F_{B,v}}}.
 \tag{FS19}
\]
The second inequality presupposes its positive denominator. It is not a theorem about variance-normalized zeros being monotone in \(t\).

### 3.1 Actual real pressure and an exact quartic gain

Let \({\cal E}_G(h)=V_Gh^2/2-\log L_G(h)\ge0\). FS13 and FS15 imply, for \(h\ge0\), with \(x=t h^2F_{A,u}F_{B,v}\),
\[
 \boxed{\quad
 {\cal E}_{H_t}(h)\ge
 {\cal E}_A(h)+{\cal E}_B(h)+x-\log(1+x).
 \quad}
 \tag{FS20}
\]
This concerns the actual thermal source tilt in each graph. It is not an expectation under frozen zero-field FK clusters.

Expanding the exact finite identity FS15 through fourth order yields the sharper equality
\[
 \boxed{\begin{aligned}
 D_{H_t}={}&D_A+D_B+
 4t\bigl(F_{A,u}D_{B,v}+F_{B,v}D_{A,u}\bigr)\\
 &+12t^2F_{A,u}^2F_{B,v}^2 .
 \end{aligned}}
 \tag{FS21}
\]
Every added term is nonnegative by FS6. If \(\Delta V=V_{H_t}-V_A-V_B\), then
\[
 D_{H_t}\ge D_A+D_B+3(\Delta V)^2,\qquad
 \frac{D_{H_t}}{V_{H_t}^2}
 \ge12\left(\frac{tF_{A,u}F_{B,v}}{V_{H_t}}\right)^2.
 \tag{FS22}
\]
For example, the quartic coefficient of \(\log[1+t m_{A,u}(h)m_{B,v}(h)]\) is
\[
 -\frac t6(F_{A,u}D_{B,v}+F_{B,v}D_{A,u})
 -\frac{t^2}2F_{A,u}^2F_{B,v}^2,
\]
which verifies all constants in FS21. The last inequality in FS22 also follows directly from FS17 and FS3.

Starting with \(m\ge2\) independent finite blocks and joining their block graph by \(m-1\) actual bridges, each insertion joins two previously disconnected unions. If \(S\) is the sum of the initial variances and \(V\) the final variance, iteration and Cauchy–Schwarz give
\[
 D_{\rm final}\ge \sum_iD_i+
 3\sum_{e=1}^{m-1}(\Delta V_e)^2
 \ge\sum_iD_i+\frac{3(V-S)^2}{m-1}.
 \tag{FS23}
\]
All variances refer to the intermediate graphs actually used. A fixed number of blocks whose bridges create a fixed fraction of the final variance therefore has a positive fourth amplitude for a reason expressed entirely by second-order responses and this graph factorization.

## 4. A one-spin center with many internally arbitrary branches

Take disjoint finite blocks \(G_1,\ldots,G_k\), a new center spin \(o\), and exactly one edge \(o v_i\) to each block, of coupling \(J_i\ge0\). There are no other interactions between blocks. Set \(t_i=\tanh J_i\), let the block sources be nonnegative, and allow a center source \(w_o\ge0\). Blocks with zero source have \(L_i=1\), \({\cal A}_i=0\), and \(r_i=\infty\).

Conditioning on the center gives
\[
 L_\star(h)=\frac12\sum_{\epsilon=\pm1}
 e^{\epsilon h w_o}\prod_i
 \left[L_i(h)+\epsilon t_iE_i(\sigma_{v_i}e^{hM_i})\right].
 \tag{FS24}
\]
For \(0\le s<r:=\min_i r_i\), this becomes
\[
 L_\star(is)=
 \prod_i\left[C_i(s)^2+t_i^2N_i(s)^2\right]^{1/2}
 \cos\Theta(s),\quad
 \Theta(s)=s w_o+\sum_i\arctan(t_i{\cal A}_{i,v_i}(s)).
 \tag{FS25}
\]
The square roots are positive before \(r\). The phase is continuous and nondecreasing, and strictly increasing if at least one of its terms is nonzero.

For a nonzero total source, the first zero is the first time \(\Theta=\pi/2\) before \(r\), or \(r\) if there is no such time. To check the endpoint, each factor under the square root in FS25 has a finite limit. If \(\Theta(r-)>\pi/2\), a previous crossing exists. If \(\Theta(r-)=\pi/2\), the bounded amplitude times the cosine tends to zero. If \(\Theta(r-)<\pi/2\), every response with \(t_i>0\) stays bounded; any vanishing child \(C_i(r)\) then makes its corresponding square-root factor zero, also when \(t_i=0\). Thus the joined characteristic function vanishes at \(r\). If \(r=\infty\), all child sources are zero and the nonzero center source gives the elementary root \(\pi/(2w_o)\).

Let
\[
 b_0=w_o,\qquad b_i=t_iF_{i,v_i}\ (1\le i\le k).
\]
Choose any partition \(I\sqcup J=\{0,\ldots,k\}\) with
\[
 B_I=\sum_{i\in I}b_i>0,\qquad B_J=\sum_{j\in J}b_j>0.
\]
Then
\[
 \boxed{\quad r_\star\le(B_IB_J)^{-1/2},\qquad
 \frac{D_\star}{V_\star^2}
 \ge12\left(\frac{B_IB_J}{V_\star}\right)^2.\quad}
 \tag{FS26}
\]
To prove the zero bound, use FS12 and \(s w_o\ge\arctan(s w_o)\) in FS25. For nonnegative \(b_i\), either their arctangent sum already reaches \(\pi/2\), or the tangent addition formula gives
\[
 \sum_{i\in I}\arctan(s b_i)\ge\arctan(sB_I).
\]
The same holds for \(J\). At \(s=(B_IB_J)^{-1/2}\), the latter two angles sum to \(\pi/2\). If a child zero occurs earlier, the endpoint argument already gives the desired result. FS3 proves the fourth bound.

The exact variance is
\[
 V_\star=\sum_iV_i+w_o^2+
 2w_o\sum_i b_i+2\sum_{i<j}b_i b_j.
 \tag{FS27}
\]
Equivalently, assign the source to the two groups \(I,J\). Their covariance is exactly \(B_IB_J\): conditionally on the center the block source variables are independent, with means \(\sigma_o b_i\). Thus FS26 is a non-Gaussian certificate based on a fraction of the two-group covariance and an actual one-spin separation. The covariance condition alone, without this separation, is not asserted sufficient.

## 5. Exact calibrations and what they exclude

**Dimer.** For two single-spin blocks of weights \(a,b>0\),
\[
 L_{H_t}(h)=\cosh(ah)\cosh(bh)+t\sinh(ah)\sinh(bh),
\]
\[
 V=a^2+b^2+2tab,\qquad
 D=2a^4+2b^4+8tab(a^2+b^2)+12t^2a^2b^2.
 \tag{FS28}
\]
This agrees with FS19 and FS21. At \(a=b=1\), the first root is
\[
 r_{H_t}=\arctan(t^{-1/2}),\qquad 0<t<1,
\]
which decreases with \(t\) and is at most \(t^{-1/2}\). Its own normalized fourth defect is \((1+3t)/(1+t)\).

**A removable marked pole.** Let block \(A\) contain two independent spins of source weights \(2,1\), and mark the latter. Let \(B\) be a single spin of weight \(1\). Then \(r_A=\pi/4\), while \({\cal A}_{A,u}(s)=\tan s\) has no pole there. After joining the marked spin to \(B\),
\[
 L_{H_t}(is)=\cos(2s)\,[\cos^2s-t\sin^2s].
 \tag{FS29}
\]
For every \(0\le t<1\), the first zero remains \(\pi/4\). Consequently, a strictly decreasing bridge zero or a necessarily divergent endpoint response at the earliest child zero would be false as stated. FS17–FS18 use the minimum cutoff and remain valid.

**Many branches can give a positive amplitude in an actual finite model.** Take \(n\) independent leaves of source weight \(1\), a source-free center, and fixed bridge parameter \(t\in(0,1)\). The exact formulas are
\[
 V_n=n+n(n-1)t^2,\qquad
 r_n=\arctan\!\left[t^{-1}\tan\frac{\pi}{2n}\right]
 \quad(n\ge2).
 \tag{FS30}
\]
Given the center, the leaves are independent with mean \(t\sigma_o\). Therefore \(M_n/\sqrt{V_n}\) converges in \(L^2\) under this coupling to \(\sigma_o\); moreover \(|M_n|/\sqrt{V_n}\le n/\sqrt{V_n}\) is uniformly bounded for fixed \(t>0\), so fourth moments converge and \(D_n/V_n^2\to2\). Also \(\sqrt{V_n}r_n\to\pi/2\). Splitting the leaves into two almost equal groups gives a bounded certificate in FS26 solely from \(B_I B_J/V_n\to1/4\). This example has growing center degree and is not the original cubic graph.

## 6. The original three-dimensional scale budget

Fix the original \(f\ge0\), \(f\not\equiv0\), in \(C_c^\infty\), and \(w_N(x)=f(x/N)\) for all sufficiently large real \(N\). Let \(V_N\) be its variance in the prescribed infinite critical free state and \(n=\lceil N\rceil\). The already established source and susceptibility comparisons give
\[
 V_N\asymp_f N^3\chi_n,\qquad \chi_n\le Cn^2.
 \tag{FS31}
\]
Consider a single bridge construction, or a one-spin-center construction, obtained only by deleting original cubic edges, with endpoints in a fixed \(O(N)\) window and each block retaining the original source restricted to its vertices. GKS and displacement summation give, uniformly at these endpoints,
\[
 F_{i,v_i}
 \le\sum_y f(y/N)G_{\beta_c}^{\rm f}(v_i,y)
 \le C_f\chi_n.
 \tag{FS32}
\]
For the last inequality, the endpoint and source support lie in fixed multiples of the same \(N\)-cube, so all displacements lie in another such cube; boundedness of \(f\) and fixed-ratio susceptibility comparison suffice. The constant may depend on the chosen fixed window. This is the same row-sum estimate used in [contact-response.md](contact-response.md), PC's source-scale comparison.

An original cubic vertex has at most six incident edges. Thus a single bridge score \(tF_AF_B\), or either-group product \(B_I B_J\) at one retained center, is at most \(C_f\chi_n^2\), including an optional bounded center source. When the resulting unnormalized certificate is divided by the original variance squared, its explicit contribution obeys
\[
 \boxed{\quad
 \frac{12(tF_AF_B)^2}{V_N^2},\
 \frac{12(B_IB_J)^2}{V_N^2}
 \le C_f\left(\frac{\chi_n}{N^3}\right)^2
 \le\frac{C_f}{N^2}.
 \quad}
 \tag{FS33}
\]
This is an upper bound on these particular certificate values. It is not an upper bound on the actual fourth defect of the retained graph or the original model, and does not exclude many-terminal mechanisms. In particular an independently strong child zero remains a separate term in the minimum in FS17.

The new [fourth-order transfer](fourth-order-transfer.md) addresses how a genuine finite unnormalized fourth certificate can be carried to the original model. Even with that improved transfer, FS33 shows that the present second-order certificate at a single fixed-degree microscopic junction does not provide the missing positive original amplitude. A useful continuation would replace the one-spin separation by a controlled many-terminal core while retaining a coherent imaginary phase, or prove a source-scale endpoint aggregate with a nonvanishing normalized covariance budget. Such an extension is not supplied by summing single-bridge expressions on an already connected graph.

## 7. Verification boundary

The derivations keep actual finite graphs, zero-field source laws, raw complex field, and each stated variance normalization separate. FS21 is a finite Taylor identity, while FS20 is valid at every real field. FS17 and FS26 require no simplicity, sign-change margin, or nonremovable marked pole. Zero weights, zero-source blocks, disconnected unused source components, repeated spin labels in the local cumulant, and zero bridge couplings have been explicitly covered.

No old mathematical checker or Lee–Yang order scan was rerun. The dimer, removable-pole, and many-leaf calibrations are exact analytic computations resolving the new formulas' normalization and endpoint risks. A designated nonauthor review should be recorded before adopting this manuscript. No claim is made of an original critical positive fourth amplitude, bounded growing-box normalized first zero, fixed pure-power normalization, full field and moment convergence, OS reconstruction, or complete Möbius covariance.

