# All-real native capacity and an original NS record obstruction

Ising 3.3.1, P26 author manuscript, 2026-10-08 UTC. Authors: p26_native and root. This manuscript is scratch-only until the coordinating root adopts a reviewed version. All peer units and remote objects remained read-only in this branch.

The first theorem combines the existing SMC conditional-decoration argument with SPC's all-real Gaussian-bubble formulation. It moves a quantitative **positive-probability statement for the original odd component S** to every sufficiently large real scale. Its capacity threshold may vanish. The SQ numerical rate was already published in SMC and is not new here.

The second theorem concerns the actual original one-sourced-plus-vacuum NS experiment. A positive-probability critical cubic cylinder has an original odd component of fixed positive actual capacity, but at most six original queries, with actual terminal capture plus query loss at most C/R. The cylinder probability is exponentially small in R cubed. It excludes a pointwise complete-record bridge from native capacity to the terminal quantity; it does not exclude an averaged bridge or contradict the first theorem.

The conditional decoration, existing source/current laws, capacity principle, spatial containment, and Gaussian comparisons retain their original attribution. No fixed non-Gaussian amplitude, late response-height estimate, fixed pure-power normalization, or full conformal limit is proved.

## 1. Unchanged source, components, and established inputs

Work in the specified zero-field nearest-neighbor critical free Ising state on the full cubic lattice, with coupling \(J=\beta_c>0\). At every real \(R\ge1\) use

\[
w_R(x)=e^{-|x|_2^2/(2R^2)},\quad W_R=\sum_xw_R(x),\quad
F_R=G*w_R,\quad \lambda_R=F_R(0),\quad V_R=\sum_xw_R(x)F_R(x),
\]
\[
\mathfrak b_R=\sum_xw_R(x)G(x)^2 .
\tag{AN1}
\]

\(G\) is the original infinite-state two-point function, with \(G(0)=1\). This bubble has exactly the same Gaussian width as \(w_R\). SPC instead uses weight \(e^{-|x|^2/(4R^2)}\); their quantitative relation appears below.

Draw ordered physical marks \(a,b\) with probability \(w_R(a)w_R(b)G(a-b)/V_R\), then the original sourced current \(n_1\) of boundary \(a\triangle b\), and an independent original vacuum current \(n_2\). Let \(S,T,C\) be respectively the marked odd-edge component of \(n_1\), its marked positive-support component, and the marked positive-support component of \(n_1+n_2\). Thus \(S\subset T\subset C\) on this same original probability space \(Q_R\). Repeated \(a=b\) cancels the parity boundary and retains the physical root.

For a finite \(A\), use the existing nonnegative covariance capacity

\[
\operatorname{Cap}_R^F(A)
=\sup_{\substack{h\ge0,\ h\ne0\\ \operatorname{supp}h\subset A}}
 \frac{(F_R\cdot h)^2}{V_R\,h^{\mathsf T}Gh},
\qquad \operatorname{Cap}_R^F(\varnothing)=0 .
\tag{AN2}
\]

Its kernel form is \(K_R(i,j)=V_RG(i-j)/(F_R(i)F_R(j))\). Capacity is at most the normalized fresh-spin conditional prediction and hence at most one. Every \(F_R(i)>0\). The spin law in this deterministic functional is independent of the sampled current record.

The all-real Gaussian and infrared facts used here are already in CT, SPC, and own IM:

\[
W_R\asymp R^3,\quad
\lambda_R w_R(i)\le F_R(i)\le\lambda_R,\quad
c\lambda_RR^3\le V_R\le\lambda_RW_R,\quad
\lambda_R\le CR^2 .
\tag{AN3}
\]

The Gaussian lower row bound follows from symmetry:
\(F_R(i)=w_R(i)\sum_zG(z)w_R(z)e^{i\cdot z/R^2}\);
symmetrization replaces the exponential by a cosh at least one. The original whole-component containment is CT9,

\[
Q_R\{C\not\subset Q_{MR}\}\le C_{\rm CT}/M
\quad(R\ge R_0,\ M\ge4),\qquad
Q_r=\{x:|x|_\infty\le r\}.
\tag{AN4}
\]

The actual one/two-visit statements are \(Q_R(i\in C)=F_R(i)^2/V_R\) and
\(Q_R(i,j\in C)\le2F_R(i)F_R(j)G(i-j)/V_R\).
They include repeated test sites and repeated physical marks. Only the upper two-visit bound is inherited by \(S,T\) through inclusion.

These objects and identities have the already constructed fixed-mark, free-outer-exhaustion, then full-summable-source passage. No finite component for an arbitrary infinite union of three or four currents is postulated.

## 2. A native capacity quantile at every real scale

**Theorem AN-A.** There are fixed \(c,p>0\), a fixed finite \(M\ge4\), and \(R_0\), such that for every real \(R\ge R_0\),

\[
\boxed{
Q_R\!\left\{
T\subset Q_{MR},\
|S|\ge c\,\frac{\lambda_R}{\mathfrak b_R},\
\operatorname{Cap}_R^F(S)\ge
c\,\frac{\lambda_R^2}{R^3\mathfrak b_R^3}
\right\}\ge p .
}
\tag{AN5}
\]

The same event gives both lower bounds for \(T\) by inclusion. There is no H or SQ hypothesis and no re-extraction of a given scale sequence. In particular

\[
E_{Q_R}\operatorname{Cap}_R^F(S)
\ge c\,\frac{\lambda_R^2}{R^3\mathfrak b_R^3}.
\tag{AN6}
\]

The right side is not asserted to stay positive as \(R\) grows. The inference from native capacity to Binder is the old native/PT prediction bound, not a new switching identity.

### The full weighted observer bubble

The sequence \(H(x)=G(x)^2\) is positive definite: it is the covariance of \(\sigma_x\) times an independent replica spin at \(x\). The lattice Gaussian has nonnegative torus Fourier transform; coordinatewise Poisson summation writes it as a positive periodized Gaussian. Thus

\[
(w_R*H)(x)
=\int_{\mathbb T^3}e^{ik\cdot x}\widehat w_R(k)\,d\mu_H(k)
\]

is positive definite. Its absolute value is bounded by its value at zero, and its entries are nonnegative. Consequently

\[
\boxed{\quad
\sup_x\sum_z w_R(z)G(z-x)^2=\mathfrak b_R .
\quad}
\tag{AN7}
\]

No deleted graph is declared translation invariant. On a finite free outer graph \(U\), \(G_U\le G\) bounds the corresponding restricted observer sum by the right side. This is the positive-definite convolution mechanism already used by CT4/IM4 for \(G\), applied here to the two-replica covariance \(G^2\).

### Original conditional decoration and native mass

The finite conditional input is the old ND inequality, rederived in SMC12–14. If \(r=(a,b,S,\xi)\) is a complete first-current odd record in a finite free graph \(U\), then for each physical test vertex \(z\),

\[
P_U(z\in C\mid r)
\le P_U^{0,0}(z\leftrightarrow S)
\le \sum_{x\in S}G_U(z,x)^2 .
\tag{AN8}
\]

The middle experiment consists of two genuine full-\(U\) vacuum currents. This is a hit comparison, not a current FKG assertion. It retains the independent even first-color crossing counts left by an odd record: SMC12's exact avoidance sum includes their \(\operatorname{sech}J\) factors; even-partition insertion monotonicity gives SMC13 in the displayed direction. The cases \(z\in S\) and an isolated repeated root have the trivial bound one. This finite input is credited to ND/SMC.

Use the full weighted observer \(M_C=\sum_{z\in C}w_R(z)\), without restricting the source. Multiplying AN8 by \(w_R(z)\), summing, and using AN7 gives

\[
E[M_C\mid r]\le\mathfrak b_R|S|.
\tag{AN9}
\]

The original augmented first and second moments obey

\[
m_R:=E M_C
=\frac1{V_R}\sum_z w_R(z)F_R(z)^2
\ge \lambda_R\frac{\sum_z w_R(z)^3}{W_R}
\ge c_0\lambda_R,\qquad
E M_C^2\le2\lambda_R^2 .
\tag{AN10}
\]

The second inequality inserts the two-visit upper bound, bounds both potentials by \(\lambda_R\), and uses \(\sum_{i,j}w_R(i)w_R(j)G(i-j)=V_R\). The first uses AN3 and ordinary Gaussian sums. The source and normalizer remain unchanged.

The conditional comparison is needed only in finite \(U\). Write \(m_U=E_U M_C\), retaining the deterministic infinite-state \(\lambda_R,\mathfrak b_R\) at this fixed \(R\). Its second moment is still at most \(2\lambda_R^2\), because \(F_U\le F_R\le\lambda_R\) and the finite double source sum cancels its own \(V_U\). For \(z<m_U\), AN9 on \(\{\mathfrak b_R|S|\le z\}\) and Cauchy–Schwarz on its complement give

\[
m_U\le z+
\sqrt{2\lambda_R^2P_U(\mathfrak b_R|S|>z)} .
\]

At fixed \(R\), sufficiently large free \(U\) have \(m_U\ge c_0\lambda_R/2\). Set \(z=c_0\lambda_R/4\), and pass the bounded complete-record event using the existing fixed-\(R\) TV construction. Thus fixed \(c_1,p_1>0\) satisfy

\[
Q_R\{|S|>c_1\lambda_R/\mathfrak b_R\}\ge p_1.
\tag{AN11}
\]

The constants are independent of \(R\); the sufficient outer box may depend on \(R\). No expectation of the unweighted size of \(S\) is passed to the limit.

Choose a single \(M\ge4\) with \(C_{\rm CT}/M\le p_1/4\). Since \(T\subset C\), intersecting AN11 with \(\{T\subset Q_{MR}\}\) retains probability at least \(3p_1/4\).

### Actual covariance energy

For \(A=S\cap Q_{MR}\), put
\(\mathcal E_R(A)=\sum_{i,j\in A}V_RG(i-j)/(F_R(i)F_R(j))\).
The existing counting-measure trial gives \(\operatorname{Cap}_R^F(A)\ge|A|^2/\mathcal E_R(A)\) for nonempty \(A\); the allowed spin coefficients are \(h_i=1_A(i)/F_R(i)\). Only the larger \(C\) two-visit **upper** bound is used:

\[
\begin{aligned}
E\mathcal E_R(S\cap Q_{MR})
&\le2\sum_{i,j\in Q_{MR}}G(i-j)^2\\
&\le2|Q_{MR}|\sum_{|z|_\infty\le2MR}G(z)^2
\le C_MR^3\mathfrak b_R .
\end{aligned}
\tag{AN12}
\]

The last inequality uses \(w_R(z)\ge e^{-6M^2}\) throughout the displacement cube. \(M\) is already fixed. No power envelope is needed at any distance.

Choose a fixed \(K\) so Markov bounds the event \(\mathcal E_R(A)>KR^3\mathfrak b_R\) by \(p_1/4\). Its complement intersects the mass/containment event with probability at least \(p_1/2\). There \(A=S\) and

\[
\operatorname{Cap}_R^F(S)
\ge\frac{c_1^2\lambda_R^2/\mathfrak b_R^2}{KR^3\mathfrak b_R}
=\frac{c_1^2}{K}\frac{\lambda_R^2}{R^3\mathfrak b_R^3}.
\tag{AN13}
\]

This proves AN5 without independence between the three events.

## 3. Relation to SMC/SPC and retained quantitative loss

The increment in AN5 is an all-real quantifier for **S itself and a fixed-probability event**. SMC4 already proved the corresponding SQ event and its evaluated threshold. SPC4 already proved an all-real mean-\(T\) capacity lower bound with
\(\mathcal B_R=\sum_z e^{-|z|_2^2/(4R^2)}G(z)^2\).
AN7–11 apply the old conditional native argument to the full weighted observer without selecting scales; AN12 is the same SMC trial principle with a Gaussian bubble replacing its SQ shell sum.

The two Gaussian bubbles are comparable at all sufficiently large real scales:

\[
\mathfrak b_R\le\mathcal B_R\le C\mathfrak b_R .
\tag{AN14}
\]

Inside \(Q_R\), the larger weight is at most \(e^{3/4}\) times the smaller. Outside, CT3 bounds \(G(z)\) by \(C\lambda_R/[R^2(1+|z|_\infty)]\). Cubic shell counting with the larger Gaussian bounds the tail by \(C\lambda_R^2/R^3\). Finally Cauchy–Schwarz with the same \(w_R\) gives \(\lambda_R^2\le W_R\mathfrak b_R\le CR^3\mathfrak b_R\), proving AN14. This is not finiteness of the unweighted infinite bubble.

On the already selected SMC/RC/IB SQ list, set \(a_R=\lambda_R/R^{3/2}\) and \(D_R=1+\log_+(R/a_R^2)\). Their mixed-envelope estimate gives \(\mathfrak b_R\le Ca_R^2D_R\). AN5 reproduces the existing SMC thresholds

\[
|S|\ge c\,\frac{R^3}{\lambda_RD_R},\qquad
\operatorname{Cap}_R^F(S)\ge\frac{c}{a_R^4D_R^3}
\quad\text{with fixed positive probability}.
\tag{AN15}
\]

Combining with the old IB radial-path certificate gives the already published \(R^{-2/5}[\log(2+R)]^{-7/5}\) Binder floor. That SQ numerical consequence belongs to SMC/IB. No claim is made that a separately prescribed Gaussianizing sequence intersects their SQ. AN5 instead remains valid directly on every given real sequence, with its actual unevaluated bubble.

The triple bubble loss remains. A positive capacity floor requires a stronger actual geometry/energy estimate or an adequate bound on \(\lambda_R^2/(R^3\mathfrak b_R^3)\). Neither is proved.

## 4. Actual NS capture and a pointwise bridge that fails

Run the unit's original NS rule on these same two currents, with vertex and incident-edge orders fixed before sampling: query both parities at the first charged vertex's first unread edge, until both residual boundaries vanish. Write \(\beta\) for the stopped record, \(F_\beta\) for its queried edges, \(A_\beta\) for its exposed physical core, and \(H_\beta=\mathbb Z^3\setminus F_\beta\). The actual active pool, query loss, and positive-cone capture are SP12/SP17:

\[
D_\beta=\{x:\deg_{H_\beta}(x)>0\}\cap[A_\beta\cup V(F_\beta)],
\qquad
\ell_\beta=1-\frac{V_{H_\beta}(w_R)}{V_R},
\]
\[
q_\beta=
\sup_{\substack{h\ge0,\ h\ne0\\\operatorname{supp}h\subset D_\beta}}
\frac{C_{H_\beta}(w_R,h)^2}{V_RV_{H_\beta}(h)} .
\tag{AN16}
\]

The empty supremum is zero. The covariance is the actual edge-deleted free covariance; source coefficients and the original denominator \(V_R\) are retained. SP18 gives \(\delta_R\ge E\ell_\beta+p_JEq_\beta\), with \(p_J=\tanh(J)^2\). It does not compare these quantities from below with AN2's full-lattice capacity.

**Theorem AN-B.** For any fixed admissible NS vertex/edge order, there are a fixed \(c>0\) and, for every sufficiently large real \(R\), a positive-probability event \(E_R\) in the **original \(Q_R\) law**, such that on \(E_R\),

\[
\boxed{
\operatorname{Cap}_R^F(S)\ge c,\qquad
\tau_\beta\le6,\qquad
q_\beta+\ell_\beta\le C\frac{\lambda_R}{R^3}\le\frac{C'}R .
}
\tag{AN17}
\]

Moreover \(Q_R(E_R)\) is exponentially small in \(R^3\), up to its explicit original factor \(1/V_R\). Thus no fixed \(K\) makes
\(\operatorname{Cap}_R^F(S)\le K(q_\beta+\ell_\beta)\)
hold almost surely on complete original records at every large scale, even when \(K\) may depend on the model and the fixed query order.

The law retains the full original Gaussian source. The construction uses one positive-probability ordered-mark cylinder; it does not assert a positive-probability macroscopic separated source sector.

## 5. A macroscopic odd circuit with a short original query

Set \(a=0\), and let \(b\) be its first incident-edge neighbor in the fixed NS order. Choose signed coordinate axes so \(b=e_1\). This is a fixed relabeling of cubic axes, not a rotation of the query order or a change in the Gaussian source.

Let \(r=\lfloor R\rfloor\), \(L=2r\), and take

\[
K_R=\{-L+1,\ldots,0\}\times\{0,\ldots,L-1\}^2 .
\tag{AN18}
\]

This even-sided box contains \(a\) as a corner and does not contain \(b\); \(b\)'s only neighbor in it is \(a\). Its \(m=L^3\) vertices lie in \(Q_{2R}\), and \(m\asymp R^3\) for \(R\ge2\).

An explicit Hamiltonian cycle \(\gamma_R\) is as follows. Order the \(L\)-by-\(L\) square in coordinates 2 and 3 by the usual alternating-row nearest-neighbor snake \(u_0,\ldots,u_{L^2-1}\), with \(u_0=(0,0)\). Identify \((-i,u_j)\) with the rectangle point \((i,j)\), \(0\le i<L,\ 0\le j<L^2\). Traverse row \(j=0\) from \(i=0\) to \(L-1\). On each subsequent row traverse columns \(1,\ldots,L-1\) in alternating directions, beginning from the previously reached side. Since \(L^2\) is even, the final row ends at \(i=1\). Move to its reserved \(i=0\) vertex and travel down the reserved column to \((0,0)\). Consecutive vertices are physical cubic neighbors, every vertex is visited once, and the closing edge is physical. This is a simple cycle of \(m\) edges through \(a\), entirely avoiding \(b\).

Define \(E_R\) by the ordered marks \((a,b)\), by \(n_1(e)=1\) on every edge of \(\gamma_R\) and on \(ab\), by \(n_1(e)=0\) on every other edge touching \(K'_R=K_R\cup\{b\}\), and by \(n_2(e)=0\) on every edge touching \(K'_R\). Leave both currents unrestricted outside \(K'_R\).

The first boundary is \(\{a,b\}\): the circuit has even degree everywhere, and \(ab\) changes parity only at its endpoints. The second boundary is empty. All crossing counts are zero, so on this event

\[
S=T=C=K'_R .
\tag{AN19}
\]

These are genuine odd/positive integer-current records in the unchanged cubic graph. Interactions not used by the record remain present in \(G\).

If \(a\) is the first charged vertex, its first queried edge is \(ab\). Its bits are \((1,0)\), so the rule stops after one query. If \(b\) is first, every incident edge except \(ab\) has bits \((0,0)\). The charged set stays \(\{a,b\}\), and \(b\) remains first until \(ab\) is reached, at most six queries later. That edge cancels the first-color charges and stops the rule. Thus

\[
F_\beta\subseteq\operatorname{star}(b),\quad
A_\beta=\{a,b\},\quad |D_\beta|\le7,\quad \tau_\beta\le6 .
\tag{AN20}
\]

The stop does not discover the large unqueried odd circuit. After stopping, the circuit is consistent with the sourceless first parity law on the remaining graph.

For the original capacity, use the allowed trial \(h=w_R1_{K_R}\). The source weights on \(K_R\subset Q_{2R}\) are at least \(e^{-6}\). AN3 and nonnegative covariance give

\[
F_R\cdot h\ge\lambda_R\sum_{K_R}w_R^2,\qquad
h^{\mathsf T}Gh\le V_R,\qquad V_R\le\lambda_RW_R.
\]

Therefore

\[
\operatorname{Cap}_R^F(S)\ge
\left(\frac{\sum_{K_R}w_R^2}{W_R}\right)^2\ge c>0.
\tag{AN21}
\]

Only the finite trial support has been restricted. The source, \(G,F_R,V_R\), and the original mark law are unchanged.

## 6. Actual terminal capture and deletion loss

For \(h\ge0\) supported in \(D_\beta\), domain monotonicity gives \(F_{H_\beta}(x)\le F_R(x)\le\lambda_R\). Spin diagonals equal one, and off-diagonal covariances are nonnegative. Hence

\[
\frac{C_{H_\beta}(w_R,h)^2}{V_RV_{H_\beta}(h)}
\le\frac{\lambda_R^2(\sum h_x)^2}{V_R\sum h_x^2}
\le |D_\beta|\frac{\lambda_R^2}{V_R}.
\]

Using AN20 and AN3,

\[
q_\beta\le7\frac{\lambda_R^2}{V_R}
\le C\frac{\lambda_R}{R^3}.
\tag{AN22}
\]

For any intermediate graph \(H\) with the still-present edge \(e=uv\) of coupling \(J\), let \(H'=H\setminus e\) and \(t=\tanh J\). Exact reweighting by \(e^{-J\sigma_u\sigma_v}\) gives

\[
V_H(w_R)-V_{H'}(w_R)
=\frac{t}{1-tG_H(u,v)}
\operatorname{Cov}_H(X_{w_R}^2,\sigma_u\sigma_v).
\]

GKS and Lebowitz imply

\[
0\le\operatorname{Cov}_H(X_w^2,\sigma_u\sigma_v)
=2F_H(u)F_H(v)+\kappa_{4,H}(X_w,X_w,\sigma_u,\sigma_v)
\le2F_H(u)F_H(v).
\]

Every intermediate graph is obtained by deleting original edges, so \(F_H\le F_R\le\lambda_R\). Consequently

\[
0\le V_H(w_R)-V_{H'}(w_R)
\le\frac{2t}{1-t}\lambda_R^2.
\tag{AN23}
\]

First prove this with a finite source in a genuine finite free outer box. Fixed-edge free-state convergence and the deterministic summable source bound pass all moments and the reweighting identity. This does not differentiate the infinite susceptibility.

Summing over at most six queried edges gives

\[
0\le\ell_\beta\le
\frac{12t}{1-t}\frac{\lambda_R^2}{V_R}
\le C_J\frac{\lambda_R}{R^3}.
\tag{AN24}
\]

Equations AN21, AN22, AN24 and \(\lambda_R\le CR^2\) prove AN17.

## 7. Original cylinder probability and limiting order

Let \(U\) be a genuine finite free outer box containing \(K'_R\) and its neighbors. Use the original restricted Gaussian source and \(V_{R,U}\). Write \(Z_U\) for the **integer vacuum-current** partition function and \(p_U(K'_R)=Z_{U\setminus K'_R}/Z_U\). It must not be replaced by an even-parity partition with hyperbolic factors missing.

The original ordered-mark weight \(w_aw_bG_U(a,b)/V_{R,U}\) cancels the normalized first-current source partition. Summing the two unrestricted exterior vacua gives exactly

\[
Q_{R,U}(E_R)
=\frac{w_R(a)w_R(b)}{V_{R,U}}\,
J^{m+1}p_U(K'_R)^2.
\tag{AN25}
\]

There is one ordered pair, not a sum of its two orientations. Prescribed positive counts equal one, so their factorials equal one. The square is the product of the two exterior vacuum partitions.

If \(d_R\) counts cubic edges touching \(K'_R\), normalized spin reweighting gives \(p_U(K'_R)\ge e^{-Jd_R}>0\), uniformly in the outer box, and \(d_R\le6(m+1)\). In the other direction keep crossing counts zero and all cycle/\(ab\) counts even. Their vacuum sum yields \(Z_U\ge Z_{U\setminus K'_R}(\cosh J)^{m+1}\). With \(q_J=J/\cosh^2J<1\),

\[
\frac{w_R(a)w_R(b)}{V_{R,U}}\,
e^{-(12J-\log J)(m+1)}
\le Q_{R,U}(E_R)
\le\frac{w_R(a)w_R(b)}{V_{R,U}}q_J^{m+1}.
\tag{AN26}
\]

For every \(J>0\), \(\cosh^2J=1+\sinh^2J\ge1+J^2>J\). No numerical estimate of \(\beta_c\) or premise \(\beta_c<1\) is used. Also \(12J-\log J>0\) for all \(J>0\). Thus the event has positive probability at fixed scale and is exponentially rare in \(m\asymp R^3\).

First fix physical marks \(a,b\) and finite \(K'_R\), then take the free outer exhaustion. The adopted fixed-source current theorem passes the specified finite integer-count cylinder. The local vacuum zero-count probabilities converge to \(p(K'_R)\) and retain the positive lower bound. The complete root component is already forced to be \(K'_R\); no unverified infinite escape event enters that identification.

Next restore the full Gaussian source at this fixed \(R\). The existing summable endpoint mixture passage, or the same dominated weights with \(G\le1\), gives \(V_{R,U}\to V_R\) and AN25–26 with \(p(K'_R)\). Full-source tails are removed before \(R\) changes. This is the fixed-marks, outer-volume, then source-restoration order, not a source-uniform outer threshold.

Since \(w_R(a)w_R(b)=e^{-1/(2R^2)}\), AN26 has the form
\(cV_R^{-1}e^{-C_JR^3}\le Q_R(E_R)\le CV_R^{-1}e^{-c_JR^3}\)
for \(R\ge2\), after changing constants. Capacity is at most one, so these particular records contribute negligibly to an average.

The marks here are **nearest neighbors at every scale**. This does not explain the remaining late response on macroscopically separated initial marks. Indeed the existing SE/KS compensation already disposes of this fixed initial pair. With \(\mathcal X_1\) the first color's total extinction response,

\[
E_\mu\!\left[\frac{\mathcal X_1}{V_R}
 1_{\{\mathrm{marks}=(a,b)\}}\right]
\le \pi_R(a,b)\frac{R_{\{a,b\}}(G;w_R)}{V_R}
\le\frac{w_R(a)w_R(b)}{V_R}\le CR^{-3}.
\tag{AN27}
\]

The first inequality drops the nonnegative terminal response in the existing compensated budget, conditionally on the initial marks. The second uses
\(R_{\{a,b\}}/V_R
=E[X_{w_R}^2\sigma_a\sigma_b]/(G(a,b)V_R)\le1/G(a,b)\);
the last follows from \(V_R\ge\sum_xw_R(x)^2\asymp R^3\).
The same bound applies with \(E_R\) in place of the larger initial event. This is a direct old-budget consequence, not a new late-height or uniform-integrability theorem. P25's H/SQ initial-density bounds independently give the same qualitative exclusion. No averaged or macroscopically separated version of the missing bridge is refuted.

## 8. Precise missing bridge to the active NS target

The complete native component \(S\) and the stop-measurable active pool \(D_\beta\) are two different observations of the **same original current sample**. AN17 shows a concrete reason to retain their joint law: original native capacity can sit on an unqueried sourceless odd circuit attached to the exposed root, while the NS record stops before visiting it.

The native trial in AN5 is measured by original \(G,F_R\). The terminal trial must be supported on \(D_\beta\) and measured by the actual \(H_\beta\) covariance and its own source potential. Small ordinary mean query loss \(E\ell_\beta\) alone supplies no already proved control of the loss of an \(S\)-dependent trial or a transport of that trial's support into \(D_\beta\).

A concrete sufficient bridge for transferring the *quantitative* native theorem would be an original-law averaged estimate such as

\[
E_{Q_R}\operatorname{Cap}_R^F(S)
\le K E_{\mu_R}(q_\beta+\ell_\beta)
\tag{AN28?}
\]

with fixed \(K\), or a quantitative joint-event transport. This is an unproved target. AN17 excludes its pointwise complete-record counterpart; AN26–27 explain why that does not refute AN28?. Even AN28? combined with AN5 would give only the displayed possibly vanishing lower bound on \(E(q+\ell)\); a fixed positive capture floor needs additional input. Separating \(q\) from \(\ell\) requires another argument.

PR/PRW initial-prior reweighting does not establish AN28?: it keeps the conditional current/query kernel identical and controls only its initial density. It neither suppresses the residual circuit nor moves a full-lattice native trial into the stopped cone. A later response-selected record adds a separate history-dependent density, which those prior bounds also do not pay.

The original O1–O5 remain open.

## 9. Reading, authorship, and verification scope

These peer sources were directly read completely at main \(3a3508a4335e81173eb42b3517cce6b2e4fddad2\); exact byte identities are in the companion source ledger.

| Source | Git blob | Use |
|---|---|---|
| 3.3.3 SMC, same-sq-native-mass-and-capacity | a2945c8e5a903866bf181d972cb46f701180bded | Complete finite ND conditional proof, record passage, native capacity trial, and previously paid SQ quantile/rate. |
| 3.3.5 SPC, single-positive-component-capacity | 950e634ffc6b50741c7e857a4304aa2934ba6e39 | Existing all-real mean positive-T Gaussian-bubble formulation and its exact scope. |
| 3.3.3 CT, component-containment-and-reflected-hilbert-tails | 2b6493be12992cd915ec327625fee959b443fab1 | All-real original Gaussian comparisons, CT3/CT9, and fixed-scale actual-record interpretation. |
| 3.3.3 PT, single-current-positive-component-prediction | 5586b35a10d8bdb0cb18f779bf27400ae2d91c76 | Actual positive-T/native prediction upper bound and fixed-source/full-source law. |
| 3.3.3 PR and PRW | b3467f8c0cd1e6358ab90ff813c07cbc6deb561c; f3f5bc3e28f3a7c473ec60c8bfe568128573e666 | Exact scope of initial-prior transfer; not a premise of AN5 or AN17. |
| 3.3.3 AC, actual-cubic-allocation-capacity-obstruction | d676c94bd05af5374445d387c68aef7bf2837b46 | Related original critical cylinder/conditional-capacity obstruction and rarity limitation; different from this original NS odd-circuit construction. |

CI, TH, the source-weighted thermal diagnostic, and MP were also read completely for bounded route selection and deduplication. Their reviews were not freshly read; no existing review label is counted as a new review here. The larger primary ancestry of ND, GKS/Lebowitz, ADC, FE/ID, or HP was not reaudited wholesale in this branch.

The own SP manuscript was read completely for the exact query, active pool, covariance, denominator, and limiting order. Own SE was freshly read through raw LF 200 for notation and budgets; its later path-calibration body was not reread. The existing own P25 positive-critical-cylinder method and distinction from late selected laws are credited via the preceding turn and AC's exact attribution, without claiming a fresh whole-P25 audit. AN27 uses SE/KS's already adopted fixed-source nonnegative compensation budget; it does not add a new critical construction.

p26_native supplied the all-real native weighted-observer derivation, full draft, Hamiltonian circuit construction, and original NS obstruction. Root independently checked and contributed the macroscopic capacity trial, terminal q/ell estimates, and no-numerical-beta cylinder-probability estimate after receiving the proposal, and requested the explicit exclusion of any claimed late macroscopically separated response failure. Root is a coauthor of that part. Neither author is an independent reviewer. A separate agent must review this complete frozen manuscript.

No numerical, symbolic, finite-spin, current enumeration, simulation, or proof-assistant program was run. The only Python executed in this branch verified fetched file bytes against Git blob identities. Those checks are provenance operations, not mathematical tests. No peer file or remote ref was changed.
