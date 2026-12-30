# Range-independent variance control for quadratic plane probes

**Unit:** Ising 3.3.10. **Batch:** 17, 2026-10-12 UTC.  
**Author:** Lacia / `/root/survey_recent`.  
**Status:** accepted [independent noncontributor review](../msg/batch17-plane-pair-review.md), with author readback. Only this status sentence changed after the reviewed mathematical freeze; exact identities are in the [batch scope](../msg/review-batch17-scope.md). The complete original problem remains open.
**Existing-source baseline:** `caa91ce1cf9ef2bfb3d282befe9c7894eb095a3c`,
with the separately reviewed batch-16 LP theorem identified below.

## 0. Result and contribution

The range-dependent coloring loss in LP is unnecessary. In the actual
critical nearest-neighbor Ising state, the ordinary variance of an arbitrary
finite quadratic plane observable controls the sum of its squared distinct
pair coefficients with a constant depending only on the physical coupling.
The constant is independent of the pair range, support size, and number of
partners appearing in the observable.

The new step uses a randomly chosen independent set of plane sites. After
conditioning on all other three-dimensional spins, the selected spins are
independent. All their centered pair products are orthogonal, including
pairs sharing one endpoint. Thus every non-nearest-neighbor coefficient can
be captured with a uniformly positive selection probability, without an
induced-matching loss involving the observable's degree. Actual NN pairs
are handled separately by twelve fixed induced-matching classes and the
already established two-spin residual argument.

Combined with the unchanged LP attachment estimate, the normalized response
on a fixed physical plane patch is at most
`C M^2 r_a q_a^2/a`, rather than the bound with `r_a^2` obtained by expanding
LP's old coloring constant. Hence microscopic ranges
`r_a=o(a^{-(2 Delta-1)})` are invisible at the target exponent. More generally,
the same conclusion applies to arbitrary-range sparse pair graphs: bounded
observable degree is insufficient even if individual pairs span the whole
physical patch.

This is a new quantitative obstruction for a specified witness class. It
does not prove a positive conditional-covariance witness, a Gaussian field,
an OS Gram gap, or the full original conformal-limit target. No classical
literature priority is asserted for polynomial variance inequalities.
The complete elementary argument needed here is given below.

## 1. Actual model and precise uniform coercivity theorem

Let `mu` be the prescribed infinite zero-field unit-NN Ising state on
`Z^3`, with coupling `beta=beta_c`. The variance theorem below actually
holds in any Gibbs state of this same finite-coupling NN interaction; the
reflection and zero-field correlation inputs are needed only in Section 4.
Use the plane

\[
P=\{x\in\mathbb Z^3:x_1=0\}.
\]

Let E be any finite collection of distinct unordered pairs `{i,j}` of
different plane vertices. There is no range constraint. Define

\[
W_\alpha=\sum_{e=\{i,j\}\in E}\alpha_e\sigma_i\sigma_j,
\qquad \alpha_e\in\mathbb R.
\tag{QR1}
\]

The coefficients are deterministic, though they may vary with the mesh.
Duplicate pairs must first be aggregated and diagonal products removed as
constants. Zero aggregate coefficients may be omitted before the later
cardinality and degree comparisons. Write E_1 for the actual plane nearest-neighbor pairs in E,
and E_0 for the remaining pairs. Put

\[
v_\beta=\operatorname{sech}^2(6\beta),\qquad
c_0=\frac{4^8}{5^{10}}v_\beta^2,
\qquad c_1=\frac{e^{-22\beta}}{12},\qquad
c_*=\left(c_0^{-1}+c_1^{-1}\right)^{-1}>0.
\tag{QR2}
\]

Then

\[
\boxed{
\operatorname{Var}_\mu(W_\alpha)
\ge c_0\sum_{e\in E_0}\alpha_e^2,
\qquad
\operatorname{Var}_\mu(W_\alpha)
\ge c_1\sum_{e\in E_1}\alpha_e^2,
\qquad
\operatorname{Var}_\mu(W_\alpha)
\ge c_*\sum_{e\in E}\alpha_e^2.}
\tag{QR3}
\]

The plane marginal is not assumed to be a nearest-neighbor Gibbs law.
Every conditioning in the proof conditions on **all three-dimensional
spins outside the selected finite set**. Only the original NN DLR law is
used. No boundary uniqueness assertion for infinite half-spaces is needed.

## 2. All non-NN pairs from independent selected sites

First fix any finite independent set I of vertices in the physical plane
NN graph. Condition on `sigma_(Z^3 \ I)`. Because there is no original
interaction edge between selected vertices, their conditional law is

\[
\prod_{i\in I}\frac{e^{h_i\sigma_i}}{2\cosh h_i},
\qquad |h_i|\le6\beta.
\tag{QR4}
\]

The two normal-direction neighbors are included in this bound. Let
`m_i=tanh h_i`, `xi_i=sigma_i-m_i`, and
`v_i=E(xi_i^2|outside)=sech^2 h_i >= v_beta`.
For distinct unordered pairs inside I, the variables `xi_i xi_j` are
centered and pairwise orthogonal. Indeed, for two different pairs there
is a vertex appearing exactly once in their product, even when the pairs
share one endpoint. Its independent centered factor has mean zero.
They are also orthogonal to constants and all single-site linear terms.

Expressing each selected spin as `m_i+xi_i` in the original W shows that
the coefficient of `xi_i xi_j` is exactly the already aggregated
`alpha_{ij}`. Pair terms meeting the selected set in one vertex produce
only linear terms. Pair terms outside I are constant under this
conditioning. Bessel's inequality therefore gives

\[
\operatorname{Var}(W_\alpha\mid\sigma_{I^c})
\ge\sum_{\substack{e=\{i,j\}\in E\\i,j\in I}}
\alpha_e^2v_iv_j
\ge v_\beta^2
\sum_{\substack{e\in E\\e\subset I}}\alpha_e^2.
\tag{QR5}
\]

Total variance gives the same lower bound for the unconditional variance.
The ability to retain all pair products within I, with no exclusion of
shared endpoints, is what improves the earlier pair-block coloring bound.

Now let S be the finite set of all endpoints of E. Independently of the
spins, mark each vertex of S with probability `p=1/5`, independently.
Select a marked vertex if none of its plane NN neighbors in S is marked.
The resulting I is an independent set. For any nonadjacent pair `{i,j}`,
the selection event for both endpoints requires their two marks and zeros
on the union of their neighbor sets. This union contains neither endpoint
and has at most eight vertices. Hence

\[
\mathbb P(i,j\in I)
=p^2(1-p)^{|N_S(i)\cup N_S(j)|}
\ge p^2(1-p)^8=\frac{4^8}{5^{10}}.
\tag{QR6}
\]

QR5 is true for every deterministic I. Average its unconditional variance
bound over this independent auxiliary choice of I. All nonadjacent pair
coefficients obtain the same lower constant, proving the first inequality
in QR3. The auxiliary marks change no Ising law or observable; averaging
valid deterministic lower bounds is the whole use of this device.

## 3. Actual NN pairs and twelve fixed block colors

For an edge in direction e_2, choose its anchor z so that the edge is
`{z,z+e_2}` and give it the color

\[
(2,\ z_2\bmod3,\ z_3\bmod2).
\]

For an edge in direction e_3 use

\[
(3,\ z_3\bmod3,\ z_2\bmod2).
\tag{QR7}
\]

There are twelve colors in total. Two same-color edges in one row have
anchor displacement at least three along the edge direction, so their
nearest endpoints are at least two NN steps apart. Different rows of that
color are separated by at least two transverse steps. Thus every color
class consists of disjoint two-site blocks, with no original NN edge
joining different blocks.

Fix one color and condition on all spins outside its selected endpoints.
The block laws are independent. A selected block e={u,v} has law

\[
\nu_e^\xi(s,t)\ \propto\ e^{\beta st+h_us+h_vt},
\qquad |h_u|,|h_v|\le5\beta.
\]

Its exponent lies in `[-11 beta,11 beta]`; every one of the four states
has probability at least `e^{-22 beta}/4`. In this actual conditional
inner product set

\[
R_e=st-\operatorname{Proj}_{\operatorname{span}\{1,s,t\}}(st).
\]

Counting-measure Walsh orthogonality gives

\[
\begin{split}
\|R_e\|_{2,\xi}^2
&=\inf_{a,b,c}E_{\nu_e^\xi}(st-a-bs-ct)^2\\
&\ge\frac{e^{-22\beta}}4
\inf_{a,b,c}\sum_{s,t=\pm1}(st-a-bs-ct)^2
\ge e^{-22\beta}.
\end{split}
\tag{QR8}
\]

Residuals on different blocks are centered and orthogonal by block
independence. Any pair term of W meeting a given block in only one endpoint
is linear in that block and orthogonal to its R_e. This remains true when
the other endpoint belongs to another selected block: independence first
factors out that other block's expectation. A pair with neither endpoint
in the block factors against the mean-zero residual. The unique pair term
containing both endpoints is its own aggregated `alpha_e st`. Consequently

\[
E(W_\alpha R_e\mid\xi)=\alpha_e\|R_e\|_{2,\xi}^2.
\]

Bessel and total variance now give
`Var W >= e^{-22 beta} sum_(e in chosen color) alpha_e^2`.
Average this inequality over the twelve colors to prove the second QR3
bound. This argument works in the presence of all the non-NN terms of W;
they have not been deleted from the variance being estimated.

Finally the two separate bounds imply

\[
\sum_{e\in E}\alpha_e^2
\le(c_0^{-1}+c_1^{-1})\operatorname{Var}(W_\alpha),
\]

which proves the last QR3 bound. This completes the arbitrary-range
coercivity proof.

## 4. Exact cylinder response and the unchanged attachment inequality

Return to the original critical free state and its plane reflection theta.
Let U and V be finite real signed spin sources strictly above P. Keep
the cylinder and attachment notation of LP:

\[
A_{UV}=\frac12(U-\theta U)(V-\theta V),\qquad
F_U(i)=\sum_x|u_x|G(x,i),\quad F_V(i)=\sum_y|v_y|G(y,i),
\]
\[
T_{\{i,j\}}=2[F_U(i)F_V(j)+F_U(j)F_V(i)].
\tag{QR9}
\]

Reflection fixes every plane spin. For any plane W,
`Cov(A_UV,W)=Cov(UV,W)-Cov(U theta(V),W)`.
For a plane pair the two disconnected cross-products cancel, so this
difference is the difference of the corresponding two fourth cumulants.
The all-label Ising inequality

\[
0\le D_4(x,y,i,j)
\le G(x,i)G(y,j)+G(x,j)G(y,i)
\]

therefore gives
`|Cov(A_UV,sigma_i sigma_j)| <= T_{ij}` for arbitrary signed source
coefficients, exactly as proved in LP8--LP11. Its proof imposes no range
restriction on `{i,j}`. Combining this bound with QR3 gives

\[
\boxed{
\frac{|\operatorname{Cov}(A_{UV},W_\alpha)|}
{\sqrt{\operatorname{Var}(W_\alpha)}}
\le\frac1{\sqrt{c_*}}\,
\frac{\sum_{e\in E}|\alpha_e|T_e}{\|\alpha\|_2}
\le\frac1{\sqrt{c_*}}
\left(\sum_{e\in E}T_e^2\right)^{1/2}.}
\tag{QR10}
\]

This is stated for nonzero aggregated alpha. QR3 makes its denominator
positive; the all-zero observable has response zero and needs no quotient.
The estimate is for ordinary Ising variance. It is not an estimate in the
reflected OS pair norm of GG or CS.

## 5. Original M0, variable range, and a necessary effective pair count

Use the original mesh set A and normalization b_a, with `b_a != 0`.
Assume precisely the sampled M0 premise for one fixed nonnegative Schwartz
platform rho>=1 on `[-2,2]^3`:

\[
\sup_{a\in\mathcal A}\mu\left[
\left(b_a\sum_x\rho(ax)\sigma_x\right)^2\right]\le M<\infty,
\qquad q_a=\frac{a^3}{|b_a|}.
\tag{QR11}
\]

Let `U_a=b_a sum f(ax) sigma_x` and `V_a=b_a sum g(ax) sigma_x`, with
fixed real compactly supported smooth f,g in the upper half-space at a
positive physical distance eta from P. The sampled-platform count and
actual MMS inequality in GG10, used in LP6, give at the same original mesh

\[
\sup_{i\in P}F_{U_a}(i)\le C_{f,\eta}M q_a,
\qquad
\sup_{i\in P}F_{V_a}(i)\le C_{g,\eta}M q_a.
\tag{QR12}
\]

The fixed normal gap makes these estimates uniform in the plane endpoint.
No pointwise power law, exponent, Gaussian premise, or rescaled mesh is
inserted in QR12. In particular its constants do not depend on the range
of the pairs subsequently used in W.

For finite nonzero alpha define its scale-invariant effective pair count

\[
N_{\rm eff}(\alpha)
=\frac{\|\alpha\|_1^2}{\|\alpha\|_2^2}\le|E|.
\]

QR10--QR12 imply the stronger coefficient-sensitive form

\[
\boxed{
\frac{|\operatorname{Cov}(A_{U_aV_a},W_\alpha)|}
{\sqrt{\operatorname{Var}(W_\alpha)}}
\le C_{f,g,\eta,\beta}M^2q_a^2\sqrt{N_{\rm eff}(\alpha)}
\le C_{f,g,\eta,\beta}M^2q_a^2\sqrt{|E|}.}
\tag{QR13}
\]

Now require both endpoints to lie in a fixed bounded physical patch Q in
the plane. Its lattice vertex count N_a is at most `C_Q a^{-2}` on
sufficiently small original meshes. If all pair ranges satisfy
`0<||i-j||_infinity <= r_a`, for an integer `r_a>=1`, then

\[
|E_a|\le\min\left\{4N_a r_a^2,\frac{N_a(N_a-1)}2\right\}.
\]

The first bound follows from
`((2r_a+1)^2-1)/2 <= 4r_a^2` possible partners per half-counted vertex.
Thus

\[
\boxed{
\frac{|\operatorname{Cov}(A_{U_aV_a},W_{\alpha_a})|}
{\sqrt{\operatorname{Var}(W_{\alpha_a})}}
\le C_{f,g,Q,\eta,\beta}M^2
\frac{q_a^2}{a}\min\{r_a,a^{-1}\}.}
\tag{QR14}
\]

Under the displayed target normalization
`b_a=c_Phi a^{3-Delta}`, with `c_Phi != 0` and `1/2<Delta<1`, this
proves vanishing whenever

\[
r_a=o(a^{-(2\Delta-1)}).
\tag{QR15}
\]

For example `r_a <= C a^{-gamma}` gives the explicit bound
`O(a^{2 Delta-1-gamma})` for every `0<=gamma<2 Delta-1`.
The previous LP coloring estimate would only have permitted
`gamma<Delta-1/2`. At the equality exponent the new estimate only gives
boundedness, and for larger ranges it does not decide the response.

There is also a range-free sparsity statement. If the pair graph on the
same patch has maximum observable degree D_a, then
`|E_a| <= N_a D_a/2`, so

\[
\frac{|\operatorname{Cov}(A_{U_aV_a},W_{\alpha_a})|}
{\sqrt{\operatorname{Var}(W_{\alpha_a})}}
\le C M^2\frac{q_a^2}{a}\sqrt{D_a}.
\tag{QR16}
\]

This vanishes if `D_a=o(a^{-(4 Delta-2)})` at the target power, even when
some pairs have microscopic length of order `a^{-1}`. In particular a
uniformly bounded-degree collection of macroscopically long pairs is still
invisible to this normalized response.

Conversely, a response at least a fixed epsilon>0 along a mesh subsequence
requires, by QR13,

\[
N_{\rm eff}(\alpha_a)
\ge c\,\epsilon^2 M^{-4}q_a^{-4}.
\tag{QR17}
\]

On a fixed patch this also forces average observable degree at least
`c epsilon^2 M^{-4} a^2 q_a^{-4}`. If a range constraint holds, QR14 forces
`r_a >= c epsilon M^{-2} a q_a^{-2}` along that subsequence. These are
necessary complexity bounds; none is a sufficient positive certificate.

## 6. Interpretation, remaining limits, and source record

For the optional conditional-covariance interpretation, adopt exactly LP's
separately stated actual reflection-conditional-product input. Then
`E[A_UV|full plane]=Cov(U,V|full plane)`. QR13--QR17 consequently obstruct
the corresponding normalized CC26 witness for every quadratic plane
observable in the indicated coefficient, range, or sparsity class. For
the nonnegative source/probe case, the positive finite-reveal sum from
CC24 is bounded by its full response and obeys the same obstruction.
The cylinder estimates QR3 and QR10--QR17 do not need that interpretation
or its infinite-half-space ancestry.

The estimate at macroscopic range `r_a` of order `a^{-1}` is not a
vanishing bound for `Delta<1`. It makes no claim that the actual response
then diverges, is positive, or is bounded away from zero. A dense
quadratic plane observable, a higher-degree or nonlinear observable, a
growing physical patch, and the total conditional-covariance variance are
not ruled out. No positive OS Gram gap or signed three-dimensional shell
response is constructed. The full field, unique power normalization and
non-Gaussian conformal covariance remain open.

The input [LP](https://github.com/TheorySwampland/ising-model/blob/59193a54b7b9fb042aa778fd6536368c4e1a6759/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/plane-bond-response-bound.md) was authored/read in
full and independently reviewed by `/root/survey_early`. Its accepted
status-only final identity is Git blob
`a0f2e7c08cca11b35589b43b4904a01f833418d0`, SHA-256
`cfdf0f75ab685d43d146ba6bde695239bbee6c2bef9b20c0f343a550ba81dd6e`.
The exact prior mathematical freeze and that independent review are in
[batch16-plane-bond-review.md](../msg/batch16-plane-bond-review.md), which the
author read in full. LP8--LP11 supply the unchanged all-label signed
attachment calculation; its coefficient inequality never imposed a range
restriction. The range restriction affected only its old variance proof.

[GG](gaussian-gram-response.md), Git blob
`c76f36b4690670c1ac5b336ea7e867b38ff65cb5`, was read through its full body
earlier in this same continuation; GG7 and the complete same-mesh GG10
platform/MMS argument are the operative inputs. The exact classical MMS
inequality is retained at that documented scope, without a new claim to
reprove it. [M](moment-transfer.md), Git blob
`7bb8d3ce97680dc8e090ef863e077c9bf85d811e`, was read in full, including
the finite-current all-label pairing proof. No new external theorem,
simulation or finite search is a premise of the new variance argument.

`/root` posed the variable-range question and supplied the initial
`r_a^2 q_a^2/a` consequence of the existing LP constants. The random
independent-site selection, range-independent coercivity, twelve-color
refinement, and QR13--QR17 consequences above were derived by this author.
The previous two-site residual mechanism itself was a collaborative LP
input with `/root`, as recorded in that manuscript. No contributor to the
new proof is being counted as its independent reviewer. Batch-16 proof
files were not modified to incorporate these new conclusions.
