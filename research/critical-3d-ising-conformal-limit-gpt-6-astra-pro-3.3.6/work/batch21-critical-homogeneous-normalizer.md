# Homogeneous pressure suppression and an exact transfer obstruction

Unit **Ising 3.3.6**. Development date: 2026-10-12 UTC. Author of this draft: `/root/peer_survey_recent`. Status: complete analytic candidate for separate review. The original non-Gaussian conformal-limit problem remains **OPEN**.

The coordinator proposed retaining the actual homogeneous full-normalizer instead of clipping a Gaussian-source quartic expansion. The finite mean-difference formula is already implicit in EFNR Section 2. This manuscript records its actual pressure consequence, a local-observable passage of the exact current identity to criticality, and a quantitative obstruction to the resulting pressure-times-volume relaxation. The local cavity identity, the integrated surviving-vertex residual and the original-model singleton obstruction were supplied by `/root/peer_survey_early` and are incorporated below with that branch's credit. That branch also checked the critical passage during development. These are development contributions, not independent reviews of this manuscript.

## 1. Results and exact source boundary

For a finite deterministic deleted vertex set A, the actual full-normalizer ratio satisfies

\[
\mathcal R_{\beta,A}(h)^2
\le e^{-2|A|P_\beta(h)},\qquad 0<\beta\le\beta_c,\ h>0,
\tag{HC1}
\]

where P is the actual homogeneous pressure difference per original lattice site. The ratio is defined below by a bounded local cavity observable, never by an infinite partition quotient. The source is the homogeneous exponent field h on every original vertex.

Let \(\mathcal C_0^{12}\) be the complete positive component of the physical root 0 in the union of two independent zero-field currents with sources \(\varnothing,B_{0y}\), each divided by its own source partition. Then

\[
\Gamma_{\beta,h}(0,y)
\le G_\beta(0,y)
\mathbb E_{\beta,0}^{\varnothing,B_{0y}}
e^{-2P_\beta(h)|\mathcal C_0^{12}|}.
\tag{HC2}
\]

The exact identity preceding this inequality passes to the actual critical state without assuming critical susceptibility finiteness or prior complete-component tightness. Critical continuity then implies that this fixed-source component is finite almost surely and that its finite-free-box vertex-set laws converge in total variation. This is an application of the familiar current-percolation/magnetization principle, with the finite normalizers made explicit; no general novelty claim for that principle is intended.

For subcritical beta define the actual zero-field row

\[
\Xi_\beta(p)=\sum_yG_\beta(0,y)
\mathbb E_{\beta,0}^{\varnothing,B_{0y}}
e^{-p|\mathcal C_0^{12}|}.
\tag{HC3}
\]

The resulting integrated pressure-volume upper certificate at the original Gaussian scale is

\[
\mathfrak B_{\beta,R}(h)
=\frac1{h\lambda_R}\int_0^h
\Xi_\beta(2P_\beta(t))\,dt,
\qquad \lambda_R=C_R/W_R.
\tag{HC4}
\]

This is an upper bound on the actual normalized subcritical homogeneous response. Nevertheless its own value has the unavoidable lower bound

\[
\boxed{\quad
\mathfrak B_{\beta,R}(h)\ge\frac1{s+2a},\qquad
a=h\lambda_R=u\sqrt{q_R},\quad
s=6(\beta_c-\beta)\lambda_R,\quad
q_R=C_R/W_R^2.
\quad}
\tag{HC5}
\]

Consequently using this certificate in MUI either fails the required positive-denominator condition, or gives a critical upper value at least \(1/(2a)\). Thus this pressure-volume relaxation cannot prove a bounded critical upper amplitude whenever \(u\sqrt{q_R}\to0\). This includes the whole finite field grid of FC, and the assertion has no Gaussian quartic-loss premise. The lower bound is for the proposed upper certificate, not for the physical magnetization.

## 2. Finite full-normalizer and its local cavity form

Use EFNR's normalized finite partitions on a free graph H=(V,E), with finite nonnegative couplings and one term per unordered edge:

\[
Z_H(h)=2^{-|V|}\sum_\sigma
\exp\left(\sum_{e\in E}J_e\sigma_{e_-}\sigma_{e_+}
+h\sum_{x\in V}\sigma_x\right),\qquad
L_H(h)=Z_H(h)/Z_H(0).
\]

For deterministic A contained in V and D=V\setminus A, set

\[
\mathcal R_{H,h}(A)=L_D(h)/L_H(h),\qquad
F_{H,A}(h)=-\log\mathcal R_{H,h}(A).
\tag{HC6}
\]

Every deleted field is retained in the denominator. This is EFNR's full ratio, not its exterior-only ratio. Finite differentiation and the GKS embedding of D give

\[
\begin{aligned}
F_{H,A}'(h)
&=\sum_{x\in V}m_{H,h}(x)-\sum_{x\in D}m_{D,h}(x)\\
&=\sum_{x\in A}m_{H,h}(x)
+\sum_{x\in D}\bigl(m_{H,h}(x)-m_{D,h}(x)\bigr)\\
&\ge\sum_{x\in A}m_{H,h}(x)\ge |A|\tanh h.
\end{aligned}
\tag{HC7}
\]

The last step compares with isolated spins at the same homogeneous field. This only orders means as bonds are added; it does not assert bond monotonicity of positive-field truncated covariances. Integrating from zero yields

\[
F_{H,A}(h)\ge\sum_{x\in A}\int_0^h m_{H,t}(x)\,dt
\ge |A|\log\cosh h.
\tag{HC8}
\]

There is an exact local way to take the fixed-A limit. Put

\[
\mathcal E_A(\sigma)=\sum_{e\in E:e\cap A\ne\varnothing}
J_e\sigma_{e_-}\sigma_{e_+},\qquad
J_A=\sum_{e\in E:e\cap A\ne\varnothing}J_e.
\]

Multiplying the Gibbs weight by \(e^{-\mathcal E_A}\) severs all edges incident to A, including its internal edges. Every vertex of A becomes an isolated spin, while D keeps exactly its induced original graph. Therefore

\[
\mathcal R_{H,h}(A)
=(\cosh h)^{-|A|}
\frac{\langle e^{-\mathcal E_A}\rangle_{H,h}}
     {\langle e^{-\mathcal E_A}\rangle_{H,0}},
\]

\[
F_{H,A}(h)=|A|\log\cosh h
+\log\langle e^{-\mathcal E_A}\rangle_{H,0}
-\log\langle e^{-\mathcal E_A}\rangle_{H,h}.
\tag{HC9}
\]

The zero-field expectation in HC9 is at most one: removing nonnegative couplings decreases the zero-field partition function, by GKS or its positive high-temperature expansion. The field expectation is at least \(e^{-J_A}\), by its pointwise energy bound. Together with HC8 this gives

\[
|A|\log\cosh h\le F_{H,A}(h)
\le |A|\log\cosh h+J_A.
\tag{HC10}
\]

Neither inequality requires a susceptibility, a small-field expansion, or a change in the source law.

## 3. Actual homogeneous limit at a fixed deleted set

Now take the nearest-neighbor cubic model with \(0<\beta\le\beta_c\), and finite free cubes H exhausting the lattice. Fix A and h first. Once H contains all neighbors of A, the observable \(e^{-\mathcal E_A}\) depends on a fixed finite set of physical spins. Its zero-field expectation converges to the prescribed free state, and its positive-field expectation converges to the unique homogeneous positive-field state. They remain between \(e^{-J_A}\) and \(e^{J_A}\).

Define \(\mathcal R_{\beta,A}(h)\) by the right side of HC9 using these two limiting local expectations. This is a limit of finite ratios and a bounded local-observable formula. It is not a quotient of infinite partition functions. In this model \(J_A\le6\beta|A|\).

For each fixed x and t>0, \(m_{H,t}(x)\to M_\beta(t)\). Since the means lie in [0,1], dominated convergence passes the first term of HC8, giving

\[
F_{\beta,A}(h)\ge |A|\int_0^hM_\beta(t)\,dt
=|A|P_\beta(h).
\tag{HC11}
\]

Here \(P_\beta\) is the actual homogeneous pressure difference, as in MUI. This proves HC1. The fixed-set ratio retains the surviving-vertex mean cost in HC7; HC11 discards that nonnegative cost and replaces the removed-site means by their homogeneous limit.

For beta at or below criticality, zero-field uniqueness and continuity from positive fields imply

\[
\lim_{h\downarrow0}F_{\beta,A}(h)=0
\quad\text{for each fixed finite }A.
\tag{HC12}
\]

At beta_c these inputs are the already adopted critical-continuity theorem and its FKG consequence, not a new quantitative critical estimate. HC12 also follows directly from the two local expectations in HC9. It says nothing uniform over growing A.

The surviving-vertex term in HC7 itself has a legitimate integrated limiting value:

\[
\begin{aligned}
S_\beta(A,h)
&:=\lim_{H\uparrow\mathbb Z^3}\int_0^h
\sum_{x\in H\setminus A}
\bigl(m_{H,t}(x)-m_{H\setminus A,t}(x)\bigr)\,dt\\
&=F_{\beta,A}(h)-|A|P_\beta(h).
\end{aligned}
\tag{HC13}
\]

The limit exists because HC7 writes the finite integral as the difference of two terms whose convergence was already proved. An infinite mean sum is neither differentiated nor presumed summable. Since \(P_\beta(h)\ge\log\cosh h\), HC10–HC11 give

\[
0\le S_\beta(A,h)\le J_A,
\qquad \lim_{h\downarrow0}S_\beta(A,h)=0
\quad(A\text{ fixed finite},\ 0<\beta\le\beta_c).
\tag{HC14}
\]

These statements are the local-cost branch's LC8–LC10, now kept in the actual homogeneous normalizer. They do not provide a rate for a growing deleted set or a bound after averaging over moving source endpoints.

## 4. Exact critical current passage without a susceptibility bound

### Local source-current laws

For any fixed finite physical edge set K and even source set B equal to the empty set or \(B_{0y}=\{0\}\triangle\{y\}\), the finite current generating function is

\[
\mathbb E_H^B\prod_{e\in K}z_e^{n_e}
=\frac{
\left\langle\sigma_B
\exp\left(\sum_{e\in K}J_e(z_e-1)
\sigma_{e_-}\sigma_{e_+}\right)\right\rangle_{H,0}}
{\langle\sigma_B\rangle_{H,0}}.
\tag{HC15}
\]

The physical root is kept when y=0. For fixed y and beta>0, a fixed positive-coupling path gives a uniform positive lower bound for the denominator on sufficiently large boxes; for B empty it is one. Local spin convergence therefore passes the generating functions. On each finite K, the expected total count is uniformly bounded: each edge derivative at z=1 is bounded in absolute value by J_e divided by that same positive denominator. Fourier inversion of the generating functions gives convergence of each count-vector atom, and the count bound gives tightness. Hence finite count vectors converge in total variation, including at beta_c. This is the local construction retained in ZCC/EFNR; no component-size estimate is used here.

Take the two independent limiting source-current laws and let \(\mathcal C_0^{12}\) be the complete positive union component of 0. Its cardinality may initially be infinite. For any fixed finite connected A, the event \(\mathcal C_0^{12}=A\) is determined by finitely many edges: the union must connect A internally and every edge of its cut must have zero count in both currents. These event probabilities converge. If the component is finite, source parity implies that it contains y.

### Positive-field suppression pays the large-component passage

The exact finite HP/CL/NW identity retained as EFNR14 is

\[
\Gamma_{H,\beta,h}(0,y)
=G_{H,\beta}(0,y)
\mathbb E_{H,\beta,0}^{\varnothing,B_{0y}}
\mathcal R_{H,h}(\mathcal C_0^{12})^2.
\tag{HC16}
\]

Fix h>0. On \(|\mathcal C_0^{12}|>N\), HC8 bounds the integrand by \((\cosh h)^{-2N}\), uniformly over every containing box. On \(|\mathcal C_0^{12}|\le N\), there are only finitely many rooted nearest-neighbor connected vertex sets: each lies in the ball of graph radius N-1. For each such set, its event probability converges by HC15 and its ratio converges by HC9. Thus first truncating cardinality and then letting N increase proves the exact identity

\[
\boxed{\quad
\Gamma_{\beta,h}(0,y)
=G_\beta(0,y)
\mathbb E_{\beta,0}^{\varnothing,B_{0y}}
\left[\mathcal R_{\beta,\mathcal C_0^{12}}(h)^2
\mathbf1_{\{|\mathcal C_0^{12}|<\infty\}}\right].
\quad}
\tag{HC17}
\]

No ratio on an infinite deleted set is defined. Its displayed contribution is zero, justified by the finite cardinality cutoff. The proof is uniform on compact positive-field intervals bounded away from zero, but does not claim uniformity as h approaches zero.

### Critical finiteness and complete-component total variation

For \(0<\beta\le\beta_c\), continuity from positive fields to the unique zero-field state gives \(\Gamma_{\beta,h}(0,y)\to G_\beta(0,y)\). On every fixed finite component, HC12 gives \(\mathcal R_{\beta,A}(h)^2\to1\). The integrand in HC17 is bounded by one. Dominated convergence therefore yields

\[
G_\beta(0,y)
=G_\beta(0,y)\,
\mathbb P_{\beta,0}^{\varnothing,B_{0y}}
(|\mathcal C_0^{12}|<\infty).
\]

The fixed-root correlation is strictly positive, so

\[
\mathbb P_{\beta,0}^{\varnothing,B_{0y}}
(|\mathcal C_0^{12}|<\infty)=1,
\qquad 0<\beta\le\beta_c.
\tag{HC18}
\]

This finiteness does not imply a finite expected component size at criticality. It provides no tail rate.

Since the limiting vertex-set law has total mass one on the countable family of finite rooted sets, convergence of each finite-set atom now implies total variation convergence of the full component vertex-set laws. Explicitly, choose a finite collection carrying limiting mass at least 1-epsilon, pass all its atoms, and bound both complementary masses. Thus

\[
\mathcal L_H(\mathcal C_0^{12})
\longrightarrow\mathcal L_\beta(\mathcal C_0^{12})
\quad\text{in total variation for each fixed beta and y},
\quad 0<\beta\le\beta_c.
\tag{HC19}
\]

EFNR proved its subcritical version using finite susceptibility. Here critical continuity and positive-field suppression supply the critical passage. Neither argument is a uniform estimate in a moving y or a simultaneous small-field/scaling limit.

## 5. Critical pressure-Laplace rows

HC11 and HC17 give HC2. Define Xi by HC3 also at beta_c for p>0. A finite component containing both 0 and y has at least \(|y|_1+1\) vertices. Therefore

\[
0\le\Xi_\beta(p)
\le\sum_{y\in\mathbb Z^3}e^{-p(|y|_1+1)}
=e^{-p}\coth(p/2)^3<\infty.
\tag{HC20}
\]

The actual positive-field susceptibility consequently obeys

\[
\sum_y\Gamma_{\beta,h}(0,y)
\le\Xi_\beta(2P_\beta(h))<\infty.
\tag{HC21}
\]

This also gives \(\Gamma_{\beta,h}(0,y)\le G_\beta(0,y)e^{-2P_\beta(h)(|y|_1+1)}\). With the already available critical infrared bound, HC20 can be improved to \(\Xi_\beta(p)\le Kp^{-2}\) for 0<p<=1 in dimension three. Neither version yields a useful small-h integrated upper amplitude by itself.

The integrated actual statement is

\[
M_\beta(h)\le\int_0^h\Xi_\beta(2P_\beta(t))\,dt,
\qquad 0<\beta\le\beta_c,
\tag{HC22}
\]

with an extended nonnegative integral allowed at criticality. One can justify it without differentiating an infinite partition quotient: integrate HC16 on finite boxes over [epsilon,h], use HC8 and the distance bound to dominate the row uniformly there, pass volume, and finally let epsilon decrease to zero. Zero-field continuity removes the initial magnetization. At a fixed subcritical beta the integral is finite because Xi<=chi_beta; no such finiteness is inserted at beta_c.

The critical route HC22 is separate from the subcritical transfer obstruction proved next. Passing beta upwards to criticality inside an integral starting at zero would require an additional uniform-integrability argument and is not used.

## 6. An exact first-moment obstruction on the actual endpoint mixture

Fix 0<beta<beta_c and write \(\chi=\sum_yG_\beta(0,y)<\infty\). Define precisely the fixed-root susceptibility endpoint mixture

\[
\mathbb P_\beta^\chi(\mathcal C\in\cdot)
=\frac1\chi\sum_yG_\beta(0,y)
\mathbb P_{\beta,0}^{\varnothing,B_{0y}}
(\mathcal C_0^{12}\in\cdot).
\tag{HC23}
\]

This is neither an FK root-cluster law nor the two-Gaussian-endpoint law \(\mathcal Q_f\). Every y uses its own original normalized source-current law. The finite one-visit switching identity EFNR18, followed by the fixed-subcritical passage, is

\[
G_\beta(0,y)\,
\mathbb P_{\beta,0}^{\varnothing,B_{0y}}(z\in\mathcal C_0^{12})
=G_\beta(0,z)G_\beta(z,y).
\]

Summing y and using translation invariance gives the exact mixture identity

\[
\mathbb P_\beta^\chi(z\in\mathcal C)=G_\beta(0,z),
\qquad \mathbb E_\beta^\chi|\mathcal C|=\chi.
\tag{HC24}
\]

Tonelli is valid because all terms are nonnegative; the final expectation is finite at the stated fixed subcritical beta. This first-moment identity was independently noted by the other development branch and is an immediate consequence of the retained switching identity, not a new switching theorem.

Jensen and GHS now give

\[
\Xi_\beta(p)=\chi\mathbb E_\beta^\chi e^{-p|\mathcal C|}
\ge\chi e^{-p\chi},\qquad
P_\beta(t)\le\frac12\chi t^2.
\tag{HC25}
\]

Thus the actual value of the pressure-volume upper certificate has the lower bound

\[
\mathfrak B_{\beta,R}(h)
\ge\frac1{h\lambda_R}\int_0^{h\chi}e^{-v^2}\,dv.
\tag{HC26}
\]

For every x>=0,

\[
\int_0^x e^{-v^2}\,dv\ge\frac{x}{1+2x}.
\tag{HC27}
\]

For 0<=x<=1, use the lower bound x-x^3/3 and multiply by 1+2x; the resulting difference is \(x^2(2-x/3-2x^2/3)\ge0\). For x>=1, the integral is at least 2/3, while x/(1+2x)<=1/2. This proves HC27 without an optimization or numerical approximation.

Retain exactly the original critical full Gaussian quantities

\[
w_R(x)=e^{-|x|^2/(2R^2)},\quad
W_R=\sum_xw_R(x),\quad
C_R=\mathbb E_c\left(\sum_xw_R(x)\sigma_x\right)^2,
\quad \lambda_R=C_R/W_R,\quad q_R=C_R/W_R^2.
\]

Set h=u/sqrt(C_R), a=h lambda_R=u sqrt(q_R), D=chi/lambda_R, and s=6(beta_c-beta)lambda_R. The inherited susceptibility inequality in MUI is D>=1/s. Equations HC26–HC27 therefore yield

\[
\mathfrak B_{\beta,R}(h)
\ge\frac1a\int_0^{aD}e^{-v^2}\,dv
\ge\frac{D}{1+2aD}
=\frac1{D^{-1}+2a}
\ge\frac1{s+2a}.
\tag{HC28}
\]

This proves HC5. In particular the certificate is at least a universal positive constant times min(D,1/a); it diverges whenever both D tends to infinity and a tends to zero. No statement about the lower size of the physical magnetic response follows from that divergence.

## 7. Why the MUI composition cannot close on the original field grid

Write the actual normalized endpoint response as

\[
Q_{\beta,R}(h)=M_\beta(h)/(h\lambda_R)
\le\mathfrak B_{\beta,R}(h),\qquad
E_R(u)=M_{\beta_c}(h)/(h\lambda_R),\quad h=u/\sqrt{C_R}.
\]

MUI gives a critical upper comparison \(E_R(u)\le Q/(1-sQ)\) when sQ<1. To use only the upper certificate B in that formula, its sufficient condition is sB<1, and the resulting upper value is B/(1-sB). The map is increasing on this interval. HC28 gives exactly

\[
\boxed{\quad
s\mathfrak B<1
\quad\Longrightarrow\quad
\frac{\mathfrak B}{1-s\mathfrak B}\ge\frac1{2a}.
\quad}
\tag{HC29}
\]

If sB>=1, substituting B cannot verify the transfer condition. These two cases exhaust all choices of 0<beta<beta_c, with no assumption that s is bounded or tends to zero. Hence whenever a=u sqrt(q_R) tends to zero, this composition either is unavailable or gives an upper value diverging to infinity.

The entire FC grid satisfies

\[
u_j\le\sqrt2q_R^{-1/4},\qquad
a_j=u_j\sqrt{q_R}\le\sqrt2q_R^{1/4}\longrightarrow0.
\tag{HC30}
\]

The obstruction therefore applies uniformly to choosing any one of these fields and any subcritical endpoint for this particular pressure-volume relaxation. It does not rule out a better bound for the actual response, additional information used together with it, or the separate direct critical integral in HC22.

There is a useful quantitative requirement on a proposed improvement. Suppose some new argument justified, uniformly over the component laws and every t in [0,h], replacing the cost \(|\mathcal C|P_\beta(t)\) by \(b|\mathcal C|P_\beta(t)\), with b>0. Denote the corresponding integral upper certificate by B_b. Repeating HC25–HC28 yields

\[
\mathfrak B_b\ge\frac1{a\sqrt b}
\int_0^{aD\sqrt b}e^{-v^2}\,dv
\ge\frac1{s+2a\sqrt b},
\]

\[
s\mathfrak B_b<1
\quad\Longrightarrow\quad
\frac{\mathfrak B_b}{1-s\mathfrak B_b}
\ge\frac1{2a\sqrt b}.
\tag{HC31}
\]

Thus a bounded critical upper value M obtained solely this way requires

\[
b\ge\frac1{4M^2u^2q_R}.
\tag{HC32}
\]

A scale-independent factor multiplying the pressure-volume cost cannot remove the obstruction. HC32 identifies the necessary order of a uniform amplification within this particular family of costs. No such amplification has been proved; a genuinely different component-dependent surviving-vertex cost need not reduce to this family.

## 8. An unrestricted quadratic replacement fails in the actual critical model

The following obstruction keeps the original full Gaussian source, the physical root and the actual critical free law. It is the local-cost branch's LC11–LC13. It uses the already published nonnegative touch/deletion decomposition (EFNR3 and EFNR22, also retained in PB), rather than treating a linear-capacity upper envelope as a lower bound on the actual deletion loss.

Delete only \(A=\{0\}\) and define, at each fixed real R,

\[
\Delta_R=C_R-
\operatorname{Var}^{\rm f}_{\mathbb Z^3\setminus\{0\},\beta_c}
\left(\sum_{x\ne0}w_R(x)\sigma_x\right).
\]

The source is still the full Gaussian restricted to the genuine induced hole graph on the second side; both source variances are finite. The ordered pairs with at least one endpoint 0 contribute exactly \(2v_R(0)-1\), where \(v_R(0)=\sum_xw_R(x)G_c(0,x)\). The remaining covariance difference is nonnegative by zero-field GKS. Hence

\[
\Delta_R\ge2v_R(0)-1\longrightarrow\infty.
\tag{HC33}
\]

The divergence follows from critical susceptibility divergence and monotone convergence of the weights to one; no power law or monotonicity of Delta_R itself is required. Choose the physical homogeneous field

\[
h_R=\Delta_R^{-1/4}.
\tag{HC34}
\]

Then HC12 and HC14 give, in the actual critical model,

\[
\boxed{\quad
h_R\to0,\quad h_R^2\Delta_R=\sqrt{\Delta_R}\to\infty,
\qquad F_{c,\{0\}}(h_R)\to0,
\qquad S_c(\{0\},h_R)\to0.
\quad}
\tag{HC35}
\]

Thus neither the full cost nor its surviving-vertex residual can be bounded below by a fixed positive constant times \(h^2\Delta_R(A)\), uniformly over original Gaussian scales and arbitrary vanishing homogeneous fields. Even this one fixed root-containing hole refutes that unrestricted replacement. Its incident-edge budget is just \(J_{\{0\}}=6\beta_c\).

The same field can be written \(h_R=u_R/\sqrt{C_R}\), with \(u_R=h_R\sqrt{C_R}\); no fixed or bounded quartic window for u_R is asserted. HC35 therefore does not contradict LNR's actual quartic-error bound or IW's admissible windows. It identifies why dropping an error term in favor of an all-amplitude quadratic Gaussian-loss cost would be false.

The singleton occurs with positive support under the actual pair of critical vacuum currents in the y=0 sector: both currents may have zero count on the six incident edges, an event with a fixed positive finite-energy lower bound. This support statement gives no positive fraction of a summed susceptibility row or of its normalized endpoint mixture. At criticality the full susceptibility mixture is not even a probability normalization. No averaged tail counterexample is claimed.

## 9. What has and has not been paid

The homogeneous full-normalizer avoids the earlier Gaussian quartic clipping. Its fixed-component limit and the exact critical current identity are paid here through a local cavity observable and positive-field suppression. The critical component law remains the actual fixed-source double-current law; its newly exposed finiteness gives no tail rate or susceptibility normalization bound.

The pressure-volume relaxation discards the surviving-vertex term in HC7. HC28–HC32 show quantitatively why that discarded information matters: the original zero-field row has a field layer of width about 1/chi that this relaxation still prices too weakly. Its integrated cost cannot produce the small original-normalized endpoint needed by MUI. An input controlling the surviving-vertex mean cost, or a stronger actual row geometry, must resolve that layer.

Section 8's fixed-site cavity obstruction shows that a uniform all-amplitude replacement by a constant times h^2 times an original full-Gaussian deletion loss also cannot be presumed. That actual-model obstruction is separate from the susceptibility-mixture pressure-volume obstruction; the two laws and their normalizations have not been identified.

The direct critical pressure-Laplace row in HC22 is now a rigorously defined object. No useful critical small-field upper bound for its integral is supplied, and no subcritical lower obstruction is transferred to it by an unjustified exchange at the zero-field endpoint. The original positive Binder floor, pure-power normalization, all-real-mesh field-law uniqueness, full mixed moments and full conformal covariance remain unresolved.

## 10. Source and formation record

The read-only intake is fixed at `7ba29d5ef91d706ed84c3a845880e4b312dd9a67`.

- P332 `work/exterior-field-normalizer-loss-and-subcritical-response.md` (EFNR): actual finite partitions and both ratios, finite GKS monotonicity, the exact complete-component switching identity, local-count/current construction, the complete subcritical passage, one-visit switching, the ordered touch/deletion decomposition and source/normalization distinctions. The pressure-volume integration is a consequence of its Section 2. Its Gaussian moment-coefficient estimates are not substituted for the homogeneous pressure. The related PB decomposition remains credited prior work; no capacity inequality is added.
- P332 `work/log-normalizer-inverse-deletion-loss.md` (LNR): actual Gaussian full-loss logarithmic certificate and growing-field clipping. This manuscript uses neither its quartic loss nor its inverse-Gaussian-deletion-loss upper premise.
- P339 `work/magnetic-upper-input.md` (MUI): the finite GHS and inverse-field comparison, actual homogeneous pressure, the exact thermal denominator and `6(beta_c-beta)chi_beta>=1`. Its compact-source presentation is not used to change the full Gaussian source; only the homogeneous theorem and the explicitly recalculated lambda_R normalization are adopted.
- Own B15 MR and B20 FC: prescribed critical free state, the credited zero-field critical-continuity input, the actual full Gaussian normalization and FC's deterministic finite grid. No positive Binder floor or exponent is inferred from their relative recovery statements.

The coordinator supplied the proposed homogeneous pressure-volume direction before this derivation. `/root/peer_survey_early` supplied the local cavity identity, HC13–HC14's integrated residual and HC33–HC35's original-model singleton obstruction in `capacity-loss-investigation/homogeneous-defect-local-cost.md`; that complete development body was read before integration. The branch separately checked the critical finiteness passage after receiving its argument. `/root/own_unit_audit` independently identified the same exact first moment under the true susceptibility endpoint mixture and communicated that already inherited switching consequence; its additional joint-moment and one-dimensional work are outside the present proof. Source discussion is disclosed, and no development check is counted as a complete independent review of this new manuscript.

No repository or Forum file was changed in this branch. No numerical scaling fit, mathematical graph scan, or unproved bound on the response difference was used.
