# Range-tracked plane projections and the unfilled OS40 interface

Author/route analyst: `/root/conformal_os_bridge`, 2026-10-12 UTC. Root supplied the routing question; this agent derived the supplement below. This agent authored B22, so this is not an independent re-review of that bridge. The new supplement is an explicit corollary and Hilbert-space interpretation of P3310 PL; no independent-review PASS or general novelty claim is asserted.

**Outcome.** The complete mixed-degree plane estimate extends to slowly growing microscopic diameter with an explicit budget. It also bounds an actual ordinary-L2 orthogonal projection of the literal two-source response. Both statements hold in the original critical spin law under the same sampled one-bump premise as PL. They do not construct or approximate an actual virial in the B22 reflected norm. The exact missing approximation remains visible in the projection identity below.

The source adoption and comparison were frozen first in [the source ledger](../input/batch28-plane-source-ledger.md), [the source comparison](../input/batch28-plane-source-comparison.md), `source-manifest.json` and `source-freeze.json`. All source files are fixed at `TheorySwampland/ising-model` commit `a1652b10811853f33f8edecee321b1136deec823`. The phase-one objects remain unchanged. In particular, the complete final [PL body](https://github.com/TheorySwampland/ising-model/blob/a1652b10811853f33f8edecee321b1136deec823/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/plane-local-polynomial-response.md) is blob `4cb8d1d89e65e82b48406d5a9f982c8592dd6166`; its complete accepted paired review and formation are in that ledger. The [M12 proof](https://github.com/TheorySwampland/ising-model/blob/a1652b10811853f33f8edecee321b1136deec823/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/moment-transfer.md) was read completely. The [B22 body](https://github.com/TheorySwampland/ising-model/blob/a1652b10811853f33f8edecee321b1136deec823/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch22-finite-star-os-bridge.md) remains SHA256 `2055cfabafb780d9764bae8eaf0335f7c82ca77cf30b9ea5354db00f49b32be7`.

## 1. Exact law, mesh set and plane class

Let `mu` be the original zero-field critical free nearest-neighbor Ising state on `Z^3`, with its fixed finite inverse temperature `beta_c`. Set

\[
 P=\{0\}\times\mathbb Z^2,\qquad
 \theta(x_1,x_2,x_3)=(-x_1,x_2,x_3).
 \tag{PV1}
\]

Use the same sampled mesh set `A subset (0,1]` as PL, with zero an accumulation point, and the same nonzero real normalizers `b_a`. The only normalization premise is PL21: for a fixed nonnegative Schwartz function `rho_0>=1` on `[-2,2]^3`,

\[
 \sup_{a\in\mathcal A}
 \mu\left(b_a\sum_x\rho_0(ax)\sigma_x\right)^2
 \le\mathfrak M<\infty,
 \qquad q_a=\frac{a^3}{|b_a|}.
 \tag{PV2}
\]

Every limit below is along this same mesh set. This premise and any specified power law for `b_a` are not proved here. The symbol `q_a` is unrelated to the Gaussian-source line's `q_R=C_R/W_R^2`.

Fix compactly supported real smooth functions `f,g` strictly on the positive physical side, with normal distance at least `eta>0` from the plane. Let

\[
 U_a=b_a\sum_x f(ax)\sigma_x,\qquad
 V_a=b_a\sum_y g(ay)\sigma_y,\qquad
 B_a=\tfrac12(U_a-\theta U_a)(V_a-\theta V_a).
 \tag{PV3}
\]

These are literal finite spin cylinders at each fixed mesh. Let `Q` be a fixed bounded subset of the physical plane. Choose `D>=1` so that its two tangential coordinates lie in `[-D,D]^2`, and put `C_Q=(2D+1)^2`. Then the set `S_a={i in P: ai in Q}` has cardinality at most `C_Q a^(-2)` for `a<=1`.

For each integer `r>=1`, allow every nonempty actual spin set

\[
 \mathcal S_{a,r,Q}=
 \{A:\ \varnothing\ne A\subset S_a,
                    \ \operatorname{diam}_\infty A\le r\}.
 \tag{PV4}
\]

All monomials are squarefree and coefficients of identical sets are aggregated. A permitted real polynomial is any constant plus a deterministic real linear combination of these monomials. Its coefficients, degrees, number of terms and choice of `r` may all depend on `a`. No coefficient bound or homogeneity assumption is imposed. The diameter condition belongs to the actual sets after aggregation. A local function of a neighborhood of radius `R` is therefore covered with diameter bound `r=2R`, not automatically with `r=R`.

## 2. A range-explicit normalized response bound

Define the following dimensionless range cost for `beta>=0` and `r>=1`:

\[
 \begin{split}
 n_r&=(2r+1)^2,\\
 \Gamma_\beta(r)
   &=(3r+2)n_r(n_r-1)
          e^{6\beta n_r}2^{(n_r-1)/2}.
 \end{split}
 \tag{PV5}
\]

There are constants `C<infinity` and `a_0>0`, depending on the fixed source compacts, source sup norms, `eta` and `Q`, and on the already fixed model and bump input, but **not on `r` or the polynomial coefficients**, such that for every `a in A` with `a<a_0`, every integer `r>=1` and every nonconstant permitted polynomial `W`,

\[
 \frac{|\operatorname{Cov}_\mu(B_a,W)|}
      {\sqrt{\operatorname{Var}_\mu W}}
 \le \varepsilon_{a,r},
 \qquad
 \varepsilon_{a,r}
   :=C\mathfrak M^2\frac{q_a^2}{a}\Gamma_{\beta_c}(r).
 \tag{PV6}
\]

The numerator is zero for constant `W`. Nonzero nonconstant coefficient vectors have positive variance by PL5, so no zero denominator is used.

**Proof, including the uniformity needed to vary `r`.** PL5 gives, for every finite integer range at the same fixed temperature,

\[
 \operatorname{Var}_\mu W
 \ge (3r+2)^{-2}e^{-12\beta_c n_r}
                         \sum_A\alpha_A^2.
 \tag{PV7}
\]

Its finite-block DLR proof has no mesh threshold and no hidden range constant: blocks have exactly `n_r` sites, at most `6n_r` touched NN edges, and `(3r+2)^2` anchor colors. It conditions on the full three-dimensional exterior. The proof keeps the entire mixed polynomial, so PV7 also applies to arbitrary mixtures of even and odd degrees and to local counterterms. This is the actual ordinary variance, not a sum of variances assigned separately to its degrees.

PL19, based on the two exact M12 recursions, supplies for each even nonconstant set the bound

\[
 |\operatorname{Cov}_\mu(B_a,\sigma_A)|
 \le |A|(|A|-1)\sup_{i\in P}F_{U_a}(i)
                         \sup_{j\in P}F_{V_a}(j),
 \tag{PV8}
\]

where `F_U(i)=sum_x |u_x|G(x,i)`. Odd monomials have zero response. PL22 gives each attachment factor at most `C_{f,eta} M q_a` or `C_{g,eta} M q_a`. That estimate is uniform over the **entire plane**. Its sufficiently-small-mesh threshold comes from fixed source separation and the sampled one-bump/MMS argument, not from `r`, the patch, or the monomial. Also `|A|<=n_r` for every permitted set.

For completeness, use the same anchor as PL: the lexicographically first vertex of `A`. There are at most `C_Q a^(-2)` anchors. For a fixed anchor, every permitted set lies in its tangential radius-`r` block and contains that anchor. There are at most `2^(n_r-1)` such subsets. Overcounting subsets whose diameter exceeds `r` only makes this upper bound larger. Thus Cauchy--Schwarz gives

\[
 \frac{\sum_A|\alpha_A|}
      {(\sum_A\alpha_A^2)^{1/2}}
 \le \bigl(2^{n_r-1}C_Qa^{-2}\bigr)^{1/2}.
 \tag{PV9}
\]

Sum PV8 with absolute coefficient weights, use both attachment bounds and PV9, and divide by the square root of PV7. The result is exactly PV6, with `sqrt(C_Q)` absorbed into `C`. Every range-dependent factor is displayed in PV5. Consequently this derivation, unlike a substitution into an unspecified fixed-`r` constant, proves the common quantifiers in PV6. There is no exchange of two limits. All sets and polynomials are finite at each mesh, however large the chosen finite integer `r` is.

The argument is also uniform over `f,g` drawn from families with fixed compact supports, a common positive separation `eta`, and uniformly bounded sup norms. Indeed the elementary bound on each sampled absolute source sum and the common PL22 distance estimate use only those data. No additional derivative bound is required for this uniformity.

## 3. A concrete growing-range budget

Write

\[
 A_\beta=24\beta+2\log2>0.
\]

Expanding `n_r` in PV5 gives the exact identity

\[
 \Gamma_\beta(r)
  =(3r+2)n_r(n_r-1)
                  \exp\{A_\beta(r^2+r)+6\beta\}.
 \tag{PV10}
\]

In particular, since `(3r+2)n_r(n_r-1)<=360r^5` for `r>=1`,

\[
 \log\Gamma_\beta(r)
  =A_\beta r^2+O_\beta(r+\log(r+1)).
 \tag{PV11}
\]

The most general paid conclusion is the exact budget

\[
 \Gamma_{\beta_c}(r_a)\frac{q_a^2}{a}\longrightarrow0
 \quad\Longrightarrow\quad
 \sup_{\substack{W\text{ permitted at }(a,r_a,Q)\\
                  \operatorname{Var}_\mu W\le1}}
       |\operatorname{Cov}_\mu(B_a,W)|\longrightarrow0.
 \tag{PV12}
\]

Here `r_a>=1` can be any deterministic integer sequence along the sampled mesh set. With the additional original target choice

\[
 b_a=c_\Phi a^{3-\Delta},\qquad c_\Phi>0,\qquad
 \tfrac12<\Delta<1,
 \qquad \kappa=2\Delta-1>0,
\]

PV6 reads `epsilon_(a,r)=C M^2 c_Phi^(-2) a^kappa Gamma_(beta_c)(r)`. A sufficient strict threshold is

\[
 \limsup_{a\downarrow0,\ a\in\mathcal A}
       \frac{r_a^2}{\log(1/a)}
       <\frac{\kappa}{A_{\beta_c}}.
 \tag{PV13}
\]

To check this directly, choose a constant `s` strictly between the limsup on the left and `kappa/A_(beta_c)`. Then eventually `r_a^2<=s log(1/a)`. By PV10 the remaining linear and logarithmic range costs are `o(log(1/a))`, so
`log epsilon_(a,r_a) <= -(kappa-A_(beta_c)s) log(1/a)+o(log(1/a))`, which tends to minus infinity. This also covers bounded ranges. No conclusion is made at the equality threshold.

In particular, every `r_a=o(sqrt(log(1/a)))` is permitted, with
`epsilon_(a,r_a)<=C M^2 c_Phi^(-2) a^(kappa-o(1))`.
This allows degrees and local functions to grow with the mesh while retaining the entire aggregated mixed-degree coefficient vector. Their maximum degree is at most `n_(r_a)`, and their physical diameter `a r_a` tends to zero. The cost is coarse, and these are sufficient conditions on this estimate, not necessary conditions on the underlying model.

This is a modest range corollary of PL's displayed constants. PL itself deliberately states its final local-polynomial theorem for fixed range; its Section 6 credits a stronger range result in the pure-quadratic QR sector. That QR body and its complete review were not newly audited here, and no global novelty or improvement over that sector is claimed.

## 4. The exact ordinary-Hilbert projection paid by the response

Work in the actual real Hilbert space `L^2_0(mu)` of centered square-integrable spin functions. At a fixed mesh and finite range let

\[
 \mathcal L_{a,r,Q}
   =\operatorname{span}_{\mathbb R}
       \{\sigma_A-\mu\sigma_A:\ A\in\mathcal S_{a,r,Q}\},
 \qquad \Pi_{a,r,Q}\text{ its orthogonal projection}.
 \tag{PV14}
\]

This is a finite-dimensional closed subspace. PV7 also makes its actual covariance Gram matrix positive definite whenever the indexing family is nonempty. No inverse is computed or assumed uniformly bounded. If the indexing family is empty, use the zero subspace and zero projection.

Let `Z_a=B_a-mu B_a`. Because every linear combination in PV14 is one of the permitted centered polynomials, the elementary projection variational identity and PV6 give

\[
 \begin{split}
 \|\Pi_{a,r,Q}Z_a\|_2
 &=\sup_{\substack{W\in\mathcal L_{a,r,Q}\\\|W\|_2\le1}}
                |\mu(Z_aW)|\\
 &\le\varepsilon_{a,r}.
 \end{split}
 \tag{PV15}
\]

For a nonzero projected vector, equality in the first line is obtained by normalizing that projected vector; the zero case is immediate. Its coefficients depend deterministically on the law and sources, so they lie within the coefficient quantifiers of PV6. This is an ordinary Hilbert-space fact following from the full coefficient-uniform response estimate, not a separate constructive inverse-Gram theorem.

Let `B_P=sigma(sigma_i:i in P)` be the full plane sigma-field and define only the literal conditional predictor

\[
 v_a=E_\mu[Z_a\mid\mathcal B_P].
 \tag{PV16}
\]

This conditional expectation always exists in `L^2_0(mu)` because `Z_a` is a finite cylinder. Every element of PV14 is plane measurable, so
`Pi_(a,r,Q) v_a=Pi_(a,r,Q) Z_a`. No half-space conditional independence is needed for this equality, and `v_a` is **not** identified here with a conditional covariance by silently adopting PL25.

Pythagoras now gives the exact error identity

\[
 \begin{split}
 d_{a,r,Q}^2
 &:=\inf_{W\in\mathcal L_{a,r,Q}}\|v_a-W\|_2^2\\
 &=\|v_a\|_2^2-\|\Pi_{a,r,Q}v_a\|_2^2,\\
 0&\le\|v_a\|_2^2-d_{a,r,Q}^2
                         \le\varepsilon_{a,r}^2.
 \end{split}
 \tag{PV17}
\]

Thus, along any range budget in PV12, approximation of this full conditional predictor with `d_(a,r_a,Q)->0` is equivalent to its ordinary-L2 norm tending to zero. The same equivalence is uniform over the bounded source families described after PV9 when both errors are taken uniformly over those families. For example, if its norm had a strictly positive liminf, its best local approximation error would have a strictly positive liminf as well. No positive lower bound on `||v_a||_2` is proved here. Equally, PV15 gives no upper bound on that full norm: it controls just the orthogonal projection.

The identity records precisely what an added local-approximation theorem would have to pay; it does not use such an approximation as an unstated premise. At a fixed mesh, increasing `r` enough can include all monomials on the finite patch, but this is not a uniform approximation theorem in the growing-mesh regime, nor does it include the entire infinite plane at a fixed patch.

## 5. What this changes, and what OS40 still requires

The paid extension concerns all variance-one mixed-degree plane witnesses whose diameters satisfy the displayed range budget. It also applies to any linear symmetry sector contained in that space. The estimate does not require the witness to be bilinear, homogeneous in spin degree, or to have a preassigned counterterm basis. It rules out an order-one response to the fixed separated two-source cylinder inside that exact normalized class, under the stated M0 and target scaling premises.

The comparison with B22 remains the following.

| Required object or estimate | Status supplied here |
|---|---|
| Explicit range dependence for the complete mixed-degree plane coefficient vector | Paid by PV5–13, uniformly in coefficients and in bounded separated source families. |
| Ordinary plane projection of the literal two-source response | Paid by PV14–17 in the actual spin law. |
| Full-plane conditional covariance interpretation | Not imported; PL25 explicitly needs an additional full-plane product input. |
| Full conditional-predictor variance or approximation error tending to zero | Not paid; PV17 leaves the exact error visible. |
| An actual lattice candidate with the required virial Ward role and normalization | Not constructed. |
| Approximation of that candidate by B22 positive-side star vectors in the same OS norm | Not paid; this is OS40. |
| All OS-unit pairings or an operator identity | Not supplied by the special two-source response or the ordinary projection. |

For reference, OS40 requires a justified actual candidate `W_a(h)` and positive-side star approximants `S_(a,n)(h)` such that

\[
 \lim_{n\to\infty}\limsup_{a\downarrow0}
  \sup_{h\in\mathcal T_{K,m}}
       \|W_a(h)-S_{a,n}(h)\|_{\theta_a}=0.
 \tag{PV18}
\]

The vanishing of the star approximants for each fixed `n` is a separate paid input in OS39. Neither PV12 nor PV15 furnishes the map from `W_a(h)` to those approximants, the reflected-norm error in PV18, or its order of limits. A growing local range is useful only if a separate actual-model construction supplies the corresponding approximation with the required norm and quantifiers.

Even though a site reflection fixes every plane function, so that its reflected quadratic form equals its ordinary square, B22's strict-positive algebra excludes that boundary plane. An isometry relating an arbitrary bulk OS vector to a plane conditional prediction would need its own valid conditional-product and domain statement. It does not follow from PL's finite anchor blocks. In addition, PV15 concerns only the Riesz vector for one two-source response. It does not replace the supremum over all OS-unit states used by B22 OS27.

The basic inequality `||F||_OS<=||F||_2` goes in the wrong direction to turn an ordinary-variance-normalized response into an all-OS-unit bound. B22's exact interior DLR residual already exhibits positive ordinary variance with zero OS norm. A finite-block DLR projection can also leave functions of the full block boundary, including long monomials and several faces; it is not automatically in PV4. These are concrete domain and norm gaps, not missing coefficient bookkeeping.

Consequently the source intake narrows which local plane witnesses can carry the tested response, and PV12 modestly enlarges that witness class beyond fixed microscopic diameter. No new actual-model bound on the OS40 approximation error has been obtained. The original non-Gaussian field construction and conformal scaling-limit goal remain open.

## 6. Verification and formation limits

All displayed calculations were performed analytically. Python was used only through `uv run --no-project` for source copying and exact identity records, with no mathematical program, scan, simulation or enumeration. The phase-one complete readings and their historical-versus-final identity distinction are preserved in the source ledger. This supplement adopts PL's self-contained displayed estimates and the completely read M12 proof; it does not claim a new complete audit of GG, LP, QR, CC, or the papers in their ancestry.

No repository, other unit, Forum, old frozen manuscript or review was edited. `AGENTS2.md`, Actions and root's blue-association candidate were not opened. The preliminary `bridge-checkpoint-01.md` is retained as formation history; this complete derivation supersedes its tentative wording. This is author analysis awaiting any separately assigned nonauthor review.
