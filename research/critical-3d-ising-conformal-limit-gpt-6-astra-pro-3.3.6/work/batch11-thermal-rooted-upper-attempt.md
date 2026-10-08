# Taking all six roots before source summation: exact bound and a connected obstruction

Unit: Ising 3.3.6. Batch 11. Developer: thermal contributor. Status: complete development; independent review pending. This records a newly attempted repair of the batch 10 upper tensor, with its exact remaining failure.

The six-point first-root inequality can be applied at every formal position before summing the two source labels. Taking the smallest of these upper bounds respects independent physical components, unlike the previously used source-first upper. Nevertheless, even after the constant diagonal terms of X squared are removed, this stronger upper has no dimension-independent squared Hilbert–Schmidt budget proportional to A. A connected finite tree example proves the failure. A comb construction places the same obstruction on finite induced nearest-neighbor subgraphs of the cubic lattice with positive nonuniform couplings. In every example the actual positive thermal response is identically zero.

## 1. A pointwise all-root upper before source summation

Work with the original finite zero-field ferromagnetic Ising law. For four formal spin positions write \(V_4=-U_4\ge0\). For a formal six-position list \(\zeta=(z_1,\ldots,z_6)\), define

\[
B_r(\zeta)=
\sum_{\substack{a<b\\a,b\ne r}}
G_{z_a z_b}
V_4(\zeta\setminus\{a,b\}),
\qquad
B_*(\zeta)=\min_{1\le r\le6}B_r(\zeta).
\tag{RU1}
\]

All positions remain formal even when some physical labels coincide. The frozen [single-root proof](allocation-directional-laplace.md), DL7, applied with root r and expanded into cumulants as in PT8, gives

\[
U_6(\zeta)\le B_r(\zeta),
\qquad
\boxed{U_6(\zeta)\le B_*(\zeta).}
\tag{RU2}
\]

Each B is nonnegative by the ordinary fourth-cumulant sign. This operation is performed separately for every actual source pair x,y; no minimum is interchanged with a source sum.

For a distinct source pair x,y and a four-position observation J, define

\[
H_{xy,J}=
\sum_{a\in J}
\left[
G_{xa}V_4(y,J\setminus a)
+G_{ya}V_4(x,J\setminus a)
\right]\ge0.
\tag{RU3}
\]

The exact product-cumulant differentiation formula gives

\[
\partial_{xy}U_4(J)=U_6(x,y,J)-H_{xy,J}
\le B_*(x,y,J)-H_{xy,J}.
\tag{RU4}
\]

For clarity, the factor in (RU3) is one for each of its two source orientations. Setting both source variables equal to a linear source gives the coefficient two in the frozen TD14 formula. Equation (RU4) also follows directly by differentiating the four-spin moment and all three pair products under the normalized tilt by \(e^{\lambda\sigma_x\sigma_y}\).

Retain the original \(X=\sum_xw_x\sigma_x\), \(C=EX^2\), allocation covariance \(M_{ij}=u_i u_jG_{ij}^2\preceq I\), response \(s_i=(EX\sigma_i)^2/C\), and \(A=\sum_i u_i^2s_i^2\). Define

\[
\widehat D_J=
\frac1C\sum_{x<y}2w_xw_y
\left[B_*(x,y,J)-H_{xy,J}\right],
\qquad
\mathcal R_J=u_JG_J(\widehat D_J)_+.
\tag{RU5}
\]

The diagonal terms \(w_x^2\sigma_x^2\) have been removed before bounding. The positive part is taken only after the signed source sum. Since all other prefactors are nonnegative,

\[
\boxed{0\le (R_J)_+\le\mathcal R_J.}
\tag{RU6}
\]

Thus (RU5) includes three potentially useful repairs simultaneously: every root, minimization before source smearing, and exact deletion of the constant source diagonal. The example below applies to this precise stronger candidate.

## 2. Independent components are now respected

For a physical component \(V_b\), set \(X_b=\sum_{x\in V_b}w_x\sigma_x\), \(C_b=EX_b^2\), and \(p_b=C_b/C\). When \(C_b>0\), \(\mathcal R^{(b)}\) denotes (RU5) evaluated with the component source and its own normalization \(C_b\); when \(C_b=0\), define \(\mathcal R^{(b)}=0\) without dividing by \(C_b\). Equivalently, the sum in (RU8) may be restricted to components with \(C_b>0\).

Suppose the six physical positions are not all in one independent component of the positive-coupling graph. A nonzero summand in (RU1) requires its four V arguments to lie in one component and its two G arguments in one component. If those components are different, the six formal positions have a 4+2 split. Choosing r from the two-position component excludes its unique possible nonzero G pair, so \(B_r=0\). For any other split every summand vanishes. Consequently

\[
B_*(z_1,\ldots,z_6)=0
\quad\text{unless all six positions lie in one physical component}.
\tag{RU7}
\]

In particular, if the four observations are spread over more than one component, the first term of every summand in (RU5) is zero and the second is nonnegative, so \(\mathcal R_J=0\). If all four observations lie in a component b, source pairs in b give exactly that component's expression, scaled by \(p_b=C_b/C\). A pair with one source position outside b has zero H as well, because the isolated outside source position has zero correlations with b. A pair with both positions outside b also has zero H. Therefore

\[
\|\mathcal R\|_{\rm HS}^2
=\sum_b p_b^2\|\mathcal R^{(b)}\|_{\rm HS}^2.
\tag{RU8}
\]

All claims here follow from ordinary independence of physical components. No sourced-current component decomposition or posterior factorization is substituted. Thus the exact component reduction does not itself refute (RU5); the remaining example is connected.

## 3. A connected source edge and many observed dimers

Let the vertex set contain o,p and \((a_r,b_r)\) for \(1\le r\le N\), with N at least two. There is an edge op with correlation parameter \(\rho\in(0,1)\), an edge \(oa_r\) with parameter \(\epsilon\in(0,1)\) for each r, and an edge \(a_rb_r\) with parameter \(t\in(0,1)\). A parameter means the hyperbolic tangent of that edge's positive finite coupling. This is one connected tree. Take

\[
X=\sigma_o+\sigma_p,\qquad I=\{a_r,b_r:1\le r\le N\}.
\tag{RU9}
\]

The source has a genuinely nonconstant square, \(X^2=2+2\sigma_o\sigma_p\). Its off-diagonal tilt changes only the edge op. Since p is an unobserved leaf, summing its spin contributes the constant \(2\cosh J_{op}\), independently of every other spin. The entire marginal law on I is therefore unchanged by the source tilt. In particular,

\[
\boxed{R_J=0\text{ for every observation tuple J}.}
\tag{RU10}
\]

This is an exact normalized-law statement, valid for all finite changes of this source-edge coupling. It also follows from the 4+0 bridge case of the [forest and bridge proof](batch11-thermal-forest-monotonicity.md), FM12. It is not inferred from the vanishing of an unnormalized current derivative.

By independent edge spins,

\[
\begin{aligned}
C&=2(1+\rho),\\
F_{a_r}&=(1+\rho)\epsilon,
&F_{b_r}&=(1+\rho)\epsilon t,\\
s_{a_r}&=k\epsilon^2,
&s_{b_r}&=k\epsilon^2t^2,
&k&=(1+\rho)/2.
\end{aligned}
\tag{RU11}
\]

The observer two-point matrix has within-dimer entries \(G_{a_rb_r}=t\), and for r different from s,

\[
G_{a_ra_s}=\epsilon^2,
\qquad G_{a_rb_s}=\epsilon^2t,
\qquad G_{b_rb_s}=\epsilon^2t^2.
\tag{RU12}
\]

All uniform weights

\[
u_i=u,
\qquad
u^2=
\frac1{(1+t^2)[1+(N-1)\epsilon^4]}
\tag{RU13}
\]

are admissible. Indeed the maximum row sum of \(G_I\circ G_I\) is its a-row sum, exactly the denominator in (RU13); its b-row sum is no larger. This covariance is positive semidefinite, and its nonnegative row-sum bound gives \(0\preceq M\preceq I\). The exact source budget is

\[
A=N u^2 k^2\epsilon^4(1+t^4).
\tag{RU14}
\]

## 4. Computing all six roots, including the exact source subtraction

Fix r different from s, and write \(J=(a_r,b_r,a_s,b_s)\). Its four positions are distinct from both source positions. Independent edge spins give

\[
G_J=t^2,
\qquad V_4(J)=2\epsilon^4t^2,
\qquad V_4(o,o,i,j)=2G_{oi}G_{oj}.
\tag{RU15}
\]

The other required four-cumulants are

\[
V_4(o,J\setminus a_r)=V_4(o,J\setminus a_s)=2\epsilon^3t^2,
\qquad
V_4(o,J\setminus b_r)=V_4(o,J\setminus b_s)=2\epsilon^3t.
\tag{RU16}
\]

These follow either by subtracting the three explicit pair products or by FM6. Thus, for each formal position j of J,

\[
G_{oj}V_4(o,J\setminus j)=2\epsilon^4t^2.
\tag{RU17}
\]

Because p is a leaf, a moment containing p once and otherwise depending on spins outside p equals rho times the moment with p replaced by o. In every term of a cumulant's partition expansion, p belongs to exactly one block. Hence the same factor rho holds for cumulants, including the case where replacing p creates a repeated o. Every product in (RU1) likewise contains p in exactly one factor. Therefore every root value on \((o,p,J)\) equals rho times the corresponding value on \((o,o,J)\).

For a source-position root of \((o,o,J)\), the six observer-pair contributions in (RU1) sum to

\[
4\epsilon^2t^2+8\epsilon^4t^2:
\]

the two within-dimer pairs each contribute \(2\epsilon^2t^2\), and the four cross-dimer pairs each contribute \(2\epsilon^4t^2\). The four remaining pairs each contribute the quantity in (RU17). Thus

\[
B_{\rm source}(o,o,J)=4\epsilon^2t^2+16\epsilon^4t^2.
\tag{RU18}
\]

For any observer-position root j, the source-source pair contributes \(V_4(J)=2\epsilon^4t^2\). Its six source-observer pairs contribute \(12\epsilon^4t^2\). Among the remaining three observer pairs, one within-dimer pair contributes \(2\epsilon^2t^2\) and the two cross-dimer pairs contribute \(4\epsilon^4t^2\) together. Therefore

\[
B_j(o,o,J)=2\epsilon^2t^2+18\epsilon^4t^2.
\tag{RU19}
\]

This is smaller than (RU18), since their difference is \(2\epsilon^2t^2(1-\epsilon^2)>0\). Equations (RU17) and (RU3) give the exact subtraction

\[
H_{op,J}=16\rho\epsilon^4t^2.
\]

Consequently the all-root bound after subtracting every source term is still

\[
\boxed{
B_*(o,p,J)-H_{op,J}
=2\rho\epsilon^2t^2(1+\epsilon^2)>0.
}
\tag{RU20}
\]

Only the off-diagonal source pair op is present in (RU5), with coefficient 2. Inserting C and the observation moment gives

\[
\boxed{
\mathcal R_J
=\frac{2\rho}{1+\rho}
u^4\epsilon^2t^4(1+\epsilon^2)>0,
\qquad R_J=0.
}
\tag{RU21}
\]

This failure involves six distinct physical sites and a nonconstant source square. It survives taking the minimum before source smearing, so it is not an artefact of that order or of omitted diagonal cancellation.

## 5. Exact divergence under admissible covariance normalization

There are \(\binom N2\) unordered pairs of observed dimers, with 24 ordered four-position permutations for each. Summing only these entries in the squared norm, and dividing by (RU14), gives

\[
\frac{\|\mathcal R\|_{\rm HS}^2}{A}
\ge
\frac{192\rho^2}{(1+\rho)^4}
\frac{u^6t^8}{1+t^4}
(N-1)(1+\epsilon^2)^2.
\tag{RU22}
\]

Choose the explicit family

\[
\rho=t=\frac12,
\qquad \epsilon=N^{-1/4},
\qquad N\ge2.
\]

All couplings are finite and positive. Then

\[
u^2=\frac1{(5/4)(2-1/N)}\ge\frac25,
\qquad
A=u^2\frac{153}{256}.
\]

The source budget stays bounded above and below by positive constants. Formula (RU22) supplies the explicit lower bound

\[
\boxed{
\frac{\|\mathcal R\|_{\rm HS}^2}{A}
\ge\frac{128}{57375}(N-1)\longrightarrow\infty,
\qquad \|R_+\|_{\rm HS}=0.
}
\tag{RU23}
\]

The coefficient follows also directly from (RU21): at these rho,t, each selected entry is \(u^4\epsilon^2(1+\epsilon^2)/24\). Its 24-permutation square sum gives \((16/459)u^6(N-1)(1+\epsilon^2)^2\) after division by A, and \(u^6\ge8/125\). No finite-model sweep or numerical eigenvalue is needed.

## 6. A nearest-neighbor cubic comb with the same failure

The high-degree vertex in the preceding explicit tree is not necessary. For each N, take the following induced subgraph of the cubic lattice, all in its z=0 plane:

\[
p=(-1,0,0),\qquad
h_j=(j,0,0)\ (0\le j\le2N),\qquad
a_r=(2r,1,0),\quad b_r=(2r,2,0)\ (1\le r\le N).
\tag{RU24}
\]

Write \(o=h_0\). Its edges are exactly the chain from p through the h vertices and the two-edge arms \(h_{2r}a_rb_r\). Give op parameter rho, each arm parameters epsilon and t, and every edge \(h_{j-1}h_j\) a common coupling K. The degree is at most three, and there are no additional nearest-neighbor adjacencies in this vertex set.

Keep \(X=\sigma_o+\sigma_p\), the same observer set I and the fixed uniform u in (RU13). At every finite K, two-point correlations among observers are no larger than the star limits (RU12), as is immediate from their tree path products. Thus the same u remains admissible. For each fixed N, as K tends to infinity all h spins identify and the finite-spin moments converge to those of the star model. Every B value, its finite minimum, H, \(\mathcal R\), and the positive source budget A consequently converge to the already computed values.

It follows that a finite \(K_N>0\) can be chosen for each N so that

\[
\frac{\|\mathcal R(K_N)\|_{\rm HS}^2}{A(K_N)}
\ge\frac{64}{57375}(N-1).
\tag{RU25}
\]

Throughout this family p remains a leaf attached only to o. The true observer law stays independent of its coupling, so \(R_+(K_N)=0\) exactly for every finite \(K_N\), not merely in the strong-coupling limit. This proves the upper-bound obstruction on connected finite induced cubic subgraphs with positive nonuniform couplings. It makes no assertion about the prescribed unit-coupling full critical lattice.

## 7. What is retained and what is ruled out

The positive conclusion is the exact all-root bound (RU6) and its physical component tensorization (RU8). These are stronger structural properties than the batch 10 source-first upper possesses. The negative conclusion (RU23), strengthened to (RU25), rules out a uniform A budget for this particular repaired upper. The actual positive response remains zero in all examples.

The failure has a precise mechanism: an even source perturbation in a one-vertex attachment can change only a conditional partition factor, while the separate six-point root bounds retain source-to-pair correlations without enforcing that normalization cancellation. Independent component cancellation alone therefore does not remove this issue. Taking more roots, moving the minimum before the source sum, retaining the displayed fourth-cumulant subtraction and deleting the source diagonal do not repair it.

For the full critical model, the unresolved estimate is still a uniform bound on the actual \(\|R_+\|_{\rm HS}^2/A\), or a direct positive-time normalized source-response bound. Any future use of (RU1) needs additional structure beyond the listed root choices, or must first exploit the conditional normalization cancellation. No pointwise counterexample to fourth-Ursell monotonicity, no actual positive-response lower bound, and no conclusion about the original scaling-limit problem has been produced.

The developer read the frozen DL7 proof, the complete PT1–PT26 manuscript, the exact thermal decomposition and the direct normalized-current derivative record. The inherited first-root inequality is used only through its proved finite zero-field scope. All new root values, row sums and constants above are explicit analytic calculations. The complete manuscript is awaiting a nonparticipant review; no external main monotonicity theorem or unknown current association statement is an input.
