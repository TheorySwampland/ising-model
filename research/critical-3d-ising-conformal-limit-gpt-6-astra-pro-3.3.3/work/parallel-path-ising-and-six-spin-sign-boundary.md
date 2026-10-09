# Parallel-path Ising covariance signs and the remaining six-spin interface

Ising 3.3.3, 2026-10-09 UTC. Author: foundation_audit. Candidate v1. Root supplied the question and review coordination, not a proof step. This is a restricted finite-model certificate and a recorded finite research calculation. It does not settle all six-vertex models, arbitrary marginals of a larger model, or the critical cubic inverse-M hypothesis RS3.

## 1. Exact model and bounded conclusion

Take distinct vertices \(x,y\), and a finite collection of \(m\geq1\) simple \(x\)-to-\(y\) paths whose interiors are nonempty and pairwise disjoint. There are no edges between interiors of different paths and no chords within a path. An optional direct edge \(xy\) has coupling \(J_0\geq0\). Each path edge has a finite coupling \(J_e\geq0\); zero couplings are allowed. The actual law is
\[
\mu(\sigma)=Z^{-1}\exp\left(J_0\sigma_x\sigma_y+
                 \sum_{i=1}^m\sum_{e\in P_i}J_e\sigma_{e_-}\sigma_{e_+}\right),
\qquad \sigma\in\{-1,1\}^{V}.                                    \tag{PP1}
\]
There are no fields, higher-order terms, fixed boundary spins, or hidden alterations to the observation law. Covariance coordinates are distinct physical spins. Let \(C_{uv}=\mathbb E_\mu\sigma_u\sigma_v\); global flip makes these covariances. Full support makes \(C\) positive definite.

**Finite certificate.** The matrix \(C^{-1}\) has nonpositive off-diagonals. Every marginal covariance of this same finite model has the same inverse-M property. In particular this includes the six-total-vertex graph \(K_{2,4}\), with arbitrary nonnegative finite edge couplings and an optional central edge. It also includes longer parallel paths and more than six vertices. It does not include arbitrary added edges between those paths.

The method deliberately retains the actual covariance, not a Gaussian replacement. The cycle inverse and the two-spin-separator regression mechanism are established ancestors; the calculation below gives a self-contained scalar certificate for their assembly. No priority claim over the hollow-tree or related literature is made. The sign conclusion is not presented as a newly discovered general principle independent of those ancestors.

## 2. A cycle identity, with zero-edge limits included

Consider a simple cycle of length \(n\geq3\), with \(t_e=\tanh J_e\in[0,1)\) and \(q=\prod_e t_e\). Its two-point function follows directly by expanding \(\prod_e(1+t_e\sigma_{e_-}\sigma_{e_+})\) and summing spins:
\[
C_{uv}=\frac{p_{uv}+\widetilde p_{uv}}{1+q}\quad(u\ne v),\qquad C_{uu}=1,       \tag{PP2}
\]
where the two products follow the two cycle arcs. Define a symmetric matrix \(A\) by
\[
A_{uu}=1+\sum_{e\ni u}\frac{t_e^2}{1-t_e^2},\qquad
A_{uv}=-\frac{t_{uv}}{1-t_{uv}^2}\ \text{on cycle edges},\qquad
A_{uv}=0\ \text{otherwise}.
\]
Then
\[
AC=\frac{1-q}{1+q}\,\mathrm{Id},\qquad
C^{-1}=\frac{1+q}{1-q}\,A.                                      \tag{PP3}
\]
Here is a direct multiplication check. Fix a column vertex \(v\ne u\), and let the arc products from \(u\) to \(v\) be \(p,\widetilde p\). If \(t_+\) is the first edge in the \(p\) direction and \(t_-\) the first edge in the other direction, the neighboring numerators are \(p/t_++t_+\widetilde p\) and \(t_-p+\widetilde p/t_-\). Thus the coefficient of \(p\) in the row product, before division by \(1+q\), is
\[
1+\frac{t_-^2}{1-t_-^2}+\frac{t_+^2}{1-t_+^2}
-\frac{t_-^2}{1-t_-^2}-\frac1{1-t_+^2}=0;
\]
the coefficient of \(\widetilde p\) vanishes in the same way. This also works when a neighbor is \(v\), since its two path numerators are then \(1,q\). At the diagonal, the row value is
\[
1+\sum_{e\ni u}\frac{t_e^2}{1-t_e^2}
-\frac1{1+q}\sum_{e\ni u}\frac{t_e^2+q}{1-t_e^2}
=1-\frac{2q}{1+q}=\frac{1-q}{1+q}.
\]
For this recurrence one may first take all \(t_e>0\). The finitely many entries in (PP2)–(PP3) are continuous at any \(t_e=0\), and their denominators remain positive; this proves those cases without using a singular covariance limit. Equivalently each expression \(q/t_e\) arising in multiplication means the product of the other edges. The formula supplies the actual cycle inverse signs and its zero entries.

## 3. Separate the real path interiors

Write
\[
u_i=\prod_{e\in P_i}\tanh J_e,\qquad k_i=\operatorname{atanh}u_i,\qquad
K=J_0+\sum_i k_i,\qquad r=\tanh K.                               \tag{PP4}
\]
Summing the interior spins of each path gives a constant times
\(1+u_i\sigma_x\sigma_y\), hence an effective pair coupling \(k_i\). Thus the actual covariance of the two core spins is
\[
R=\begin{pmatrix}1&r\\ r&1\end{pmatrix}.                          \tag{PP5}
\]
Let \(Z_i\) be the vector of interior spins in path \(i\). Given \((\sigma_x,\sigma_y)\), distinct path interiors are independent. Global flip symmetry implies that every coordinate of the conditional mean is an odd function of these two signs, and therefore
\[
\mathbb E[Z_i\mid\sigma_x,\sigma_y]=A_i
       \begin{pmatrix}\sigma_x\\\sigma_y\end{pmatrix}.             \tag{PP6}
\]
This exact linearity needs no assertion about general nonlinear regression. Define
\(D_i=\mathbb E\operatorname{Cov}(Z_i\mid\sigma_x,\sigma_y)\).
Each \(D_i\) is positive definite: every conditional finite spin law has full support, so each nonzero linear form has strictly positive conditional variance. The residuals of distinct interiors are orthogonal by conditional independence. Hence the full actual covariance has the block factorization
\[
C=\begin{pmatrix}R&RA^\top\\ AR&ARA^\top+D\end{pmatrix},\qquad
D=\operatorname{diag}(D_1,\ldots,D_m),
\]
and
\[
C^{-1}=
\begin{pmatrix}
R^{-1}+\sum_i A_i^\top D_i^{-1}A_i&
       -A_1^\top D_1^{-1}&\cdots&-A_m^\top D_m^{-1}\\
-D_1^{-1}A_1&D_1^{-1}&&0\\
\vdots&&\ddots&\\
-D_m^{-1}A_m&0&&D_m^{-1}
\end{pmatrix}.                                                   \tag{PP7}
\]
Empty cross-interior blocks are zero. This is an actual-law factorization, not an independence assumption for the unconditional interiors.

The marginal on \((x,y,Z_i)\) is precisely the cycle consisting of \(P_i\) and a closing edge of coupling \(K-k_i\geq0\). It is still a finite free zero-field pairwise ferromagnet. Let its precision be \(H_i\). From (PP7) applied to that marginal,
\[
(H_i)_{\{x,y\},\{x,y\}}=R^{-1}+A_i^\top D_i^{-1}A_i.              \tag{PP8}
\]
All entries of the full precision involving at least one interior vertex are consequently entries of its own cycle precision, or zero. They have the correct sign by (PP3). Only the \(xy\) entry remains.

Put \(v_i=\tanh(K-k_i)=(r-u_i)/(1-r u_i)\). Applying (PP3) to the closing edge gives
\[
\begin{aligned}
(H_i)_{xy}
&=-\frac{v_i}{1-v_i^2}\frac{1+u_i v_i}{1-u_i v_i}\\
&=-\frac{r}{1-r^2}+\frac{u_i}{1+u_i^2-2ru_i}.
\end{aligned}                                                    \tag{PP9}
\]
This identity includes \(v_i=0\) and \(u_i=0\). Its denominators are strictly positive because \(0\leq u_i,r<1\). Summing the updates in (PP8) proves the exact central formula
\[
(C^{-1})_{xy}=-\frac{r}{1-r^2}
          +\sum_i\frac{u_i}{1+u_i^2-2ru_i}.                      \tag{PP10}
\]

## 4. Pay the complete central sum

For a fixed \(K\geq0\), define on \(0\leq k\leq K\)
\[
f_K(k)=\frac{\sinh 2k}{\cosh(K-2k)}
      =\sinh K-\cosh K\,\tanh(K-2k).
\]
For \(a,b\geq0,\ a+b\leq K\), set \(c=K-a-b\geq0\). The elementary three-sign tanh identity already proved in P5.10 gives
\[
\begin{aligned}
f_K(a+b)-f_K(a)-f_K(b)
&=\cosh K\{\tanh(c-a+b)+\tanh(c+a-b)\\
&\hspace{34mm}-\tanh(c-a-b)-\tanh(c+a+b)\}\\
&=\frac{4\cosh K\,\sinh2a\,\sinh2b\,\sinh2c}
 {[\cosh2c+\cosh2(a+b)][\cosh2c+\cosh2(a-b)]}\geq0.
\end{aligned}                                                    \tag{PP11}
\]
For example the last equality follows by pairing the two tanh terms symmetric about \(c\) and using
\(\tanh(c+d)+\tanh(c-d)=2\sinh2c/[\cosh2c+\cosh2d]\).
No monotonicity assertion for a generic inverse covariance is being assumed.

Repeatedly merge the nonnegative numbers \(k_1,\ldots,k_m,J_0\); their sum is \(K\), so every application of (PP11) is within its domain. As \(f_K(J_0)\geq0\),
\[
\sum_i f_K(k_i)\leq f_K(K)=2\sinh K.                             \tag{PP12}
\]
The hyperbolic identities
\[
\frac{u_i}{1+u_i^2-2ru_i}=\frac{\cosh K}{2}f_K(k_i),\qquad
\frac{r}{1-r^2}=\sinh K\cosh K
\]
turn (PP12) into \((C^{-1})_{xy}\leq0\), completing the proof. If \(K=0\), all \(u_i=0\) and \(J_0=0\), and (PP10) is exactly zero; no division by \(K\) occurred. With two paths and \(J_0=0\), (PP11) has \(c=0\) at its final merge, and the central nonedge entry is zero, as expected for a simple cycle. With at least three \(k_i>0\) and \(J_0=0\), one merge has \(a,b,c>0\), so the central nonedge entry is strictly negative. This last observation is an exact check, not a claim that a zero coupling must imply a zero precision entry.

The marginal assertion uses the standard Schur closure of symmetric positive definite matrices with nonpositive off-diagonals. For a block \(P_{BB}\) of \(P=C^{-1}\), its inverse is entrywise nonnegative by a convergent nonnegative Neumann series. Therefore
\((C_{AA})^{-1}=P_{AA}-P_{AB}P_{BB}^{-1}P_{BA}\)
has nonpositive off-diagonals. This is the old P5.15/RS matrix implication, not an extra Ising theorem.

## 5. The precise six-spin interface not proved here

For a genuine six-spin graph, fix a nonedge \(xy\) and write its other four spins as \(z_1,\ldots,z_4\). There are vectors \(a,b\geq0\) and internal couplings \(L_{ij}\geq0\) such that
\[
\begin{aligned}
f(z)&=\mathbb E[\sigma_x\mid z]=\tanh(a\cdot z),\qquad
g(z)=\mathbb E[\sigma_y\mid z]=\tanh(b\cdot z),\\
\mu_Z(z)&\ \propto\
e^{\sum_{i<j}L_{ij}z_i z_j}\cosh(a\cdot z)\cosh(b\cdot z).
\end{aligned}                                                     \tag{PP13}
\]
The common conditional law of \(x,y\) is a product because the actual edge is absent. Let \(T_i=\prod_{j\ne i}z_j\). Every odd function on four signs has its four linear and four cubic Walsh terms; write the cubic coefficient vectors of \(f,g\) as \(c,d\). With all expectations below under the actual \(\mu_Z\), put
\[
G_{ij}=\mathbb E z_i z_j,\quad B_{ij}=\mathbb E z_iT_j,\quad
\mathcal R=G-B^\top G^{-1}B.
\]
Indeed \(\mathbb E T_iT_j=G_{ij}\); \(B_{ii}=\mathbb E z_1z_2z_3z_4\), and for \(i\ne j\), \(B_{ij}\) is the correlation of the complementary pair. Projection onto the span of the four \(z_i\) then gives the exact residual identity
\[
s_{xy}=\mathbb E[(\sigma_x-P\sigma_x)(\sigma_y-P\sigma_y)]
       =c^\top\mathcal R d,\qquad
(C^{-1})_{xy}=-s_{xy}/\det S,                                   \tag{PP14}
\]
where \(S\) is the positive definite two-by-two Schur complement. The matrix \(\mathcal R\) is positive definite by full support and independence of the eight odd characters. Its positive definiteness alone gives no sign for a bilinear form of two different coefficient vectors. No claim that an arbitrary matrix or law realizes this interface is made.

The cubic signs themselves are not all nonpositive. For example take
\(a=(1/4,1/4,1/4,2)\).
The coefficient of \(T_4=z_1z_2z_3\) in \(\tanh(a\cdot z)\) is
\[
c_4=\frac18\int_{[-1/4,1/4]^3}
 \tanh'''(2+u_1+u_2+u_3)\,du_1du_2du_3>0,                     \tag{PP15}
\]
because \(\tanh'''v=2\operatorname{sech}^2v(2-3\operatorname{sech}^2v)>0\) for \(v\geq5/4\). Averaging the fourth sign gives the same third signed sum after flipping the first three, proving the coefficient and factor. This is a conditional-mean observation for an actual pairwise model; it is not an inverse-M counterexample. Section 4 already controls it when the four internal couplings \(L_{ij}\) all vanish. For a general nonedge, proving \(c^\top\mathcal R d\geq0\) for the linked parameters in (PP13), or finding genuine nonnegative parameters that make it negative, remains the concrete unpaid step. For adjacent \(x,y\) there is also a conditional covariance term; this checkpoint does not assert an all-pairs six-spin reduction to the nonedge calculation alone.

## 6. One bounded, exact research calculation

To test a specific potential failure of the independent-interior mechanism, one self-written Python program was run once, via uv, on ten predeclared six-spin models. The two nonadjacent target rows have
\[
(e^{2J_{xz_1}},\ldots,e^{2J_{xz_4}})=(2,2,2,16),\qquad
(e^{2J_{yz_1}},\ldots,e^{2J_{yz_4}})=(16,2,2,2).                  \tag{PP16}
\]
The list is the no-internal-edge model, then one internal edge of each symmetry type \(z_1z_4,z_2z_3,z_1z_2\), each at \(e^{2J}=2,4,16\). The opposing dominant neighbors were chosen to probe differing cubic directions. No field, negative coupling, effective higher interaction or arbitrary palindromic table was introduced.

For each configuration the unnormalized integer weight was
\[
W(\sigma)=\prod_{\{i,j\}:\,\sigma_i=\sigma_j} e^{2J_{ij}}.
\]
It differs from the true Boltzmann weight by the same constant for every configuration. The program sums all 64 configurations, obtains the exact integer second-moment numerator matrix, inverts it with rational arithmetic and verifies the full inverse identity. There were ten models, 640 configurations and 150 off-diagonal precision entries inspected; none was positive. Their complete rational matrices are preserved in prescribed-six-spin-results.json. The baseline central entry is
\[
(C^{-1})_{xy}=-149920433/996962560.                              \tag{PP17}
\]
This finite evidence is not a proof for another parameter, topology or infinite-volume state. No random scan, floating-point sign threshold, truncation, repeated expansion of the sample list or received-helper execution was used. The analytic theorem in Sections 1–4 does not depend on these calculations.

## 7. Historical scope and the original interface

Sokal's 1982 primary paper, §5 item 1a, printed p.374 (PDF page index 58), explicitly asks for suitable finite-lattice classes whose inverse two-point matrices have nonpositive off-diagonals. Its discussion then lists small Ising systems and other special settings. This is historical evidence of the exact question, not evidence that no later result exists. The present search is bounded and makes no claim about the best currently known general theorem.

Wermuth–Marchetti, arXiv:1704.01649, gives the earlier small-separator, cycle and hollow-tree covariance/regression machinery, including §3.4 and Theorem 3 with Appendix C. The graph obtained here by adding a positive central edge has paths assembled along a two-spin complete separator; accordingly overlap with that machinery is substantive, and the result is framed as an explicit assembly certificate rather than a priority claim. A bare parallel-path graph with at least three branches is not itself a chordless cycle. The derivation neither assumes that conditional and partial correlations agree for an arbitrary graph nor infers their signs from a generic MTP2 table. P5.10 supplies the displayed three-sign factorization; the old IM/P5/RS scopes remain distinct.

All new statements concern finite free zero-field pairwise ferromagnets with finite couplings. There is no thermodynamic, critical, scaling, observation-cardinality or observation-strength limit in the certificate. Marginalization is only from a model satisfying (PP1), not from an arbitrary larger cubic graph. The old positive-target noisy-regression consequence applies within a model whose covariance has just been certified, through the existing RS matrix algebra; it does not turn RS3 into a theorem for the infinite critical state.

The status after this batch is
\[
\text{parallel-path finite certificate proved;\quad
general six-spin and critical-cubic inverse-M not settled.}       \tag{PP18}
\]
The original non-Gaussian conformal scaling-limit question remains OPEN. This packet changes neither the original Gaussian source nor its law and does not assert an amplitude, conformal covariance, exponent or uniqueness result.
