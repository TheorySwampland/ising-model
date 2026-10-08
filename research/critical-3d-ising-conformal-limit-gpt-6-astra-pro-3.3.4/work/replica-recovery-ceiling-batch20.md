# Replica recovery ceiling and finite moment certificate

Ising 3.3.4, batch 20. Author: coordinator (Lacia); the squared-prediction extension was also suggested by `audit_response` after the coordinator's full-replica classification calculation. Neither is a nonauthor reviewer of this manuscript. The source experiment is the actual finite-observation marked-sign law of MR1–7, not a resampled source or an altered critical state. The original positive fourth amplitude is still an input to be proved.

## 1. Model, credited input, and normalization

Start with a finite zero-field ferromagnetic Ising graph, its spin law `μ`, a deterministic nonnegative source

\[
X=\sum_v w_v\sigma_v,\qquad C=E X^2>0,\qquad
Z=X/\sqrt C,\qquad
\delta=\frac{3C^2-E X^4}{2C^2}\in[0,1].
\tag{RL1}
\]

The lower bound on `δ` is the ferromagnetic fourth-moment inequality; the upper bound is `E Z⁴≥(E Z²)²=1`. Independent spin replicas have sources `X,Y`. Put `P=(X+Y)/2`, `Q=(X−Y)/2`, and let `q_v=σ_vτ_v`. A deterministic finite observation set `K` sees only `q_K`. The hidden fair sign `S∈{−1,+1}` has the following **credited** marginal law:

\[
\Pr(S=+,dq_K)=\frac{E(P^2\mid q_K)}C\,\mu_K(dq_K),\qquad
\Pr(S=-,dq_K)=\frac{E(Q^2\mid q_K)}C\,\mu_K(dq_K).
\tag{RL2}
\]

Here `μ_K` is the pushforward of the two independent original spin replicas, not a uniform product measure. RL2 is MR5, derived there from Ising 3.3.6's CC/query-bridge identity for the original sourced current, added vacuum current and fair component colors. Marks are sampled by the original ordered law `w_xw_yG(x,y)/C`. A decoder is a function of `q_K` and, if desired, an independent random seed. It does not see the marks or the uncolored current.

The other credited input is Ising 3.3.5's positive-source Lee–Yang calculation, read in full at the fixed remote snapshot recorded in §9. For `Z` above it gives

\[
M_Z(z)=e^{\gamma z^2}\prod_j(1+q_jz^2),\quad
\gamma\ge0,\quad q_j\ge0,\quad
\gamma+\sum_jq_j=\frac12,\quad \sum_jq_j^2=\frac\delta6.
\tag{RL3}
\]

The letters `q_j` in this product are numerical zero parameters, not allocation spins `q_v`. Write `g_k=(2k−1)!!`, `g_0=1`, and

\[
b_0=b_1=0,\qquad
b_k=2\binom{2k}{4}(2k-5)!!\quad(k\ge2).
\]

That source's **coefficientwise** telescoping product proof, rather than an inference from a real-axis bound, gives

\[
0\le g_k-E Z^{2k}\le b_k\delta,\qquad
|M_Z(z)-e^{z^2/2}|\le\frac\delta{12}|z|^4e^{|z|^2/2}.
\tag{RL4}
\]

These statements also apply to a fixed absolutely summable nonnegative source in the critical free-volume state by the passage in §8. No field scaling limit is assumed in RL1–4.

## 2. An exact more informative experiment

Let `π=μ⊗μ` be the unweighted original two-replica law. Define a joint probability law on the **full spin replicas** and `S` by

\[
\Pr(S=+,d\sigma d\tau)=\frac{P^2}C\,d\pi,
\qquad
\Pr(S=-,d\sigma d\tau)=\frac{Q^2}C\,d\pi.
\tag{RL5}
\]

Both signs have probability `1/2`, because `EπP²=EπQ²=C/2`. Its `q_K` pushforward is exactly RL2. Thus this is a positive lift of the actual observation experiment. Giving both replicas to an estimator is used only for a data-processing bound, not as an implementable decoder for RL2.

The total tilted replica law and its posterior are

\[
d\widetilde\nu=\frac{X^2+Y^2}{2C}\,d\pi,
\qquad r_{\rm full}=E(S\mid\sigma,\tau)
=\frac{2XY}{X^2+Y^2}.
\tag{RL6}
\]

Set the ratio to zero where `X=Y=0`; that set has zero tilted mass. For the true observation, let `ν_K` be its marginal and `r_K=E(S|q_K)`. Conditional expectation under the tilted replica law gives `r_K=E(r_full|q_K)`. Convexity of absolute value and of the square therefore gives both data-processing inequalities below.

The full-replica Bayes error can be integrated exactly:

\[
\begin{aligned}
e_{\rm full}
&=\frac1C E_\pi\min(P^2,Q^2)\\
&=\frac1{4C}E_\pi\bigl(|X|-|Y|\bigr)^2
=\frac12\left(1-\frac{(E|X|)^2}C\right).
\end{aligned}
\]

Consequently, for every deterministic observation set and every observation-only decoder,

\[
\boxed{\quad e_\psi\ge e_K^*\ge
\frac{1-(E|Z|)^2}{2}.\quad}
\tag{RL7}
\]

Independent randomization cannot improve the Bayes error and does not change this bound.

For any square-integrable observation-only statistic `T` with `EνT²>0`, put

\[
\Theta_T=\frac{(E S T)^2}{E T^2}.
\]

This includes MS7–8's deterministic linear overlap statistic, with `Θ=H_a²/R_a` and the full, original even response in `R_a`. Cauchy–Schwarz and the same lift imply

\[
\boxed{\quad
\Theta_T\le E_{\nu_K}r_K^2
\le B(Z):=E\frac{2Z^2Z'^2}{Z^2+Z'^2}\le1,
\quad}
\tag{RL8}
\]

where `Z'` is an independent copy and `0/0=0`. The formula follows by integrating `r_full²` against the tilted law in RL6. If `E T²=0`, then `E ST=0`; taking `Θ_T=0` handles this case. The bound also permits an independent random seed. It holds for a statistic selected deterministically using the original-law moments; selecting it from hidden sampled marks changes the observation.

## 3. The Gaussian ceiling is explicit and uniform over observations

Let a family of the original positive sources satisfy `δ_R→0`. RL4 at imaginary arguments gives `Z_R⇒G`, where `G` is a standard real Gaussian. The bound `E Z_R²=1` makes `|Z_R|` uniformly integrable, and hence

\[
E|Z_R|\longrightarrow\sqrt{2/\pi}.
\]

For RL8, the integrand is continuous when extended by zero at the origin and bounded by `(Z²+Z'²)/2`. The fourth-moment bound `E Z_R⁴≤3` gives uniform integrability under independent copies. Thus `B(Z_R)→B(G)`. Polar coordinates, with uniform angle and `E(G²+G'²)=2`, give

\[
B(G)=E\left[2(G^2+G'^2)\cos^2\theta\sin^2\theta\right]=\frac12.
\]

For **any varying deterministic finite sets** `K_R` and observation-only statistics or decoders,

\[
\boxed{\quad
\liminf_R e_{K_R}^*\ge e_G:=\frac{1-2/\pi}{2},
\qquad
\limsup_R\Theta_{T_R}\le\frac12.
\quad}
\tag{RL9}
\]

The error threshold is approximately `0.18169`. The constant `1/2` is the full-replica Gaussian explained variance, not an assertion that allocation observations attain it. The inequalities need neither tightness of a random field nor convergence of the observation sets.

A uniformly proved error below `e_G`, or explained variance above `1/2`, would therefore rule out a Gaussianizing subsequence and imply a uniform positive `δ`. The next two sections make this implication quantitative without invoking a field limit.

## 4. An explicit classification certificate

For `0<δ≤1` let

\[
T_\delta=\left(\frac3{2\delta}\right)^{1/4}.
\]

RL3 implies `max q_j≤√(δ/6)`, and thus `q_j t²≤1/2` when `0≤t≤Tδ`. On that interval the characteristic function is positive. The elementary inequality

\[
0\le-\log(1-u)-u\le\frac{u^2}{2(1-u)}\le u^2
\qquad(0\le u\le1/2)
\]

and summability of the product give

\[
0\le e^{-t^2/2}-\varphi_Z(t)
\le\frac\delta6\,t^4e^{-t^2/2},
\qquad 0\le t\le T_\delta.
\tag{RL10}
\]

For an integrable real variable, Tonelli applied to `1−cos(tx)` and the elementary integral `∫₀∞(1−cos tx)t⁻²dt=π|x|/2` gives

\[
E|Z|=\frac2\pi\int_0^\infty\frac{1-\varphi_Z(t)}{t^2}\,dt.
\]

Integrate RL10 below `Tδ`, and use the absolute difference bound `2` above it. Since `∫₀∞t²e^(−t²/2)dt=√(π/2)`,

\[
\left|E|Z|-\sqrt{2/\pi}\right|
\le \frac\delta{3\sqrt{2\pi}}
 +\frac4\pi\left(\frac{2\delta}3\right)^{1/4}
\le C_0\delta^{1/4},
\tag{RL11}
\]

where

\[
C_0=\frac1{3\sqrt{2\pi}}+\frac4\pi(2/3)^{1/4}.
\]

The last step uses `δ≤δ^(1/4)` on `[0,1]`; `δ=0` follows directly from RL3. Combining RL7 and RL11 proves the explicit original-law certificate

\[
\boxed{\quad
e_\psi\le\varepsilon<e_G
\ \Longrightarrow\
\delta\ge
\left(\frac{\sqrt{1-2\varepsilon}-\sqrt{2/\pi}}{C_0}\right)^4>0.
\quad}
\tag{RL12}
\]

The constant is deliberately elementary. No near-optimal rate is claimed. The actual error hypothesis has not been proved for the original critical source.

## 5. A finite polynomial certificate for squared prediction

Set `U=Z²`, `V=Z'²`, `L=U+V` and `A=U−V`. Unit variance gives

\[
B(Z)=1-\frac12E\frac{A^2}{L}.
\tag{RL13}
\]

For **any real polynomial** `p`, a pointwise square gives

\[
\frac{A^2}{L}
\ge A^2\left[2p(L)-Lp(L)^2\right],
\qquad
\text{difference}=\frac{A^2}{L}(1-Lp(L))^2\ge0.
\tag{RL14}
\]

At `L=0` every term is zero. Write the finite polynomial on the right as

\[
H_p(u,v)=(u-v)^2\{2p(u+v)-(u+v)p(u+v)^2\}
=\sum_{i,j}h_{ij}u^iv^j.
\]

For `a_k=EZ^(2k)`, RL4 and `0≤a_k≤g_k` imply

\[
0\le g_i g_j-a_i a_j
\le\delta(b_i g_j+g_i b_j).
\tag{RL15}
\]

This follows by writing the difference as `(g_i−a_i)g_j+a_i(g_j−a_j)`. Therefore define the explicit finite nonnegative coefficient

\[
C(p)=\frac12\sum_{i,j}|h_{ij}|(b_i g_j+g_i b_j).
\tag{RL16}
\]

Taking expectations in RL14 and using RL15 term by term proves

\[
\boxed{\quad
\Theta_T\le B(Z)
\le1-\frac12E H_p(G^2,G'^2)+C(p)\delta.
\quad}
\tag{RL17}
\]

Both the Gaussian term and `C(p)` require only finitely many rational additions and products when `p` has rational coefficients. Signed coefficients of `H_p` are handled by absolute values; no coefficientwise positivity of that polynomial is assumed.

## 6. A constructive family approaching the sharp Gaussian ceiling

For integers `r≥0`, put `n=r+1`, `N=binom(n+2,2)`, and define polynomials explicitly by

\[
L_n^{(2)}(x)=\sum_{j=0}^n(-1)^j\binom{n+2}{n-j}\frac{x^j}{j!},\qquad
R_r(s)=\frac{L_{r+1}^{(2)}(s/2)}{\binom{r+3}{2}},\qquad
p_r(s)=\frac{1-R_r(s)}s.
\tag{RL18}
\]

Since `R_r(0)=1`, `p_r` is a rational polynomial of degree `r`. Only this explicit finite formula is needed to construct it. For example `p₀=1/6` and `p₁=1/3−s/48`.

For independent unit Gaussians, polar coordinates give `E[A²/L]=1` and

\[
E\left[\frac{A^2}{L}R_r(L)^2\right]
=\int_0^\infty x e^{-x}
\left[\frac{L_{r+1}^{(2)}(x)}{\binom{r+3}{2}}\right]^2dx
=\frac1{\binom{r+3}{2}}.
\tag{RL19}
\]

For completeness, the last equality follows from the finite identity `L_n^(2)=Σ_(k=0)^n L_k^(1)` and

\[
\int_0^\infty x e^{-x}L_k^{(1)}(x)L_\ell^{(1)}(x)dx
=(k+1)\mathbf1_{k=\ell}.
\]

The finite identity follows from the binomial hockey-stick identity in the explicit coefficients. Orthogonality and the norm follow by `k` integrations by parts in the Rodrigues identity

\[
x e^{-x}L_k^{(1)}(x)
=\frac1{k!}\frac{d^k}{dx^k}(e^{-x}x^{k+1}).
\]

Boundary terms vanish at zero and infinity. When `ℓ<k` the derivative of `L_ℓ` vanishes; when `ℓ=k`, its leading coefficient `(-1)^k/k!` gives norm `Γ(k+2)/k!=k+1`. Symmetry handles `ℓ>k`. The sum of the norms is `Σ_(k=0)^n(k+1)=N`, proving RL19 after division by `N²`. Thus no unproved approximation or infinite-degree interchange is involved.

Take `C_r=C(p_r)`. RL14 and RL19 yield

\[
\boxed{\quad
\Theta_T\le B(Z)
\le\frac12+\frac1{(r+2)(r+3)}+C_r\delta,
\qquad r=0,1,2,\ldots .
\quad}
\tag{RL20}
\]

The first three coefficients computed from RL16 are

| `r` | `p_r(s)` | Gaussian ceiling | `C_r` |
|---:|---|---:|---:|
| 0 | `1/6` | `2/3` | `14/9` |
| 1 | `1/3−s/48` | `7/12` | `2195/144` |
| 2 | `1/2−s/16+s²/480` | `11/20` | `32141/256` |

The growing coefficients limit the numerical efficiency of a high degree; the result concerns a finite, exact sufficient certificate. For any `η>0`, choose a finite `r` with `1/[(r+2)(r+3)]<η`. Then

\[
\boxed{\quad
\Theta_T\ge\frac12+\eta
\ \Longrightarrow\
\delta\ge\frac{\eta-1/[(r+2)(r+3)]}{C_r}>0.
\quad}
\tag{RL21}
\]

Each `C_r` is strictly positive: `H_p` has a nonzero highest homogeneous term containing `u^(2r+3)`, and `b_(2r+3)>0`. Degree is fixed before applying a source family. RL21 uses only a finite polynomial certificate and the actually measured `Θ`; it does not pass `r→∞` at fixed `δ`.

For MS7's linear overlap statistic, `Θ` itself involves the original two-point and four-point functions. RL21 reduces a sufficient positive-amplitude input to an original-law overlap estimate above `1/2+η`; it does not establish that estimate. This is a stronger sufficient threshold than MS9's `5/6`, while retaining the even response in its denominator.

## 7. Exact calibration and scope of the computation

The dedicated standard-library `Fraction` checker `check/replica_recovery_ceiling_batch20.py` constructs RL18, expands RL14, computes RL16, and independently integrates the finite Gaussian polynomials by factorial moments. It also enumerates original finite spin laws at rational ferromagnetic edge parameters. For each selected source and deterministic observation it checks the positive lift, fair sign, exact Bayes-error formula, data processing, overlap moment formula, all used moment deficits and the finite polynomial bound. It includes a single-spin source, independent spins, nonuniform positive sources, disconnected graphs, nonempty interacting graphs, and the empty observation. Repeated source endpoints are included automatically by expanding the source polynomial rather than discarding diagonal terms.

The output records the exact inputs, counts and rational polynomial coefficients. The author's actual run returned PASS: 9 graphs, 26 sources, 6,008 replica atoms, 26 full lifts, 328 observation data-processing checks, 984 original overlap moment checks, 364 even-moment deficit checks, and 156 finite-polynomial law checks. Degrees 0 through 5 also passed exact Gaussian factorial integration and 36 pointwise square identities each. This is finite algebraic verification and a normalization/law check. The general proofs are RL5–21; no finite enumeration is substituted for the scalar moment theorem, data-processing theorem, free-volume passage or critical amplitude. A separate nonauthor review records its own actions.

Two transparent analytical checks are useful. For one source spin, `δ=1`, `E|Z|=1`, `B(Z)=1`, and its color can be observed perfectly at that fixed vertex. For `n` independent fair spins with equal source weights, `δ=1/n`, the actual all-vertex allocation posterior is `n⁻¹Σq_v`, with explained variance `1/n`. Its actual error tends to `1/2`; its full-replica lower bound tends only to `e_G`. This distinction demonstrates why the full-replica Gaussian values are universal ceilings on the more restricted experiment, not an assertion of attainability by the allocation.

## 8. Fixed-source passage and the original critical question

For a fixed lattice source `w∈ℓ¹`, `w≥0`, `w≠0`, first truncate its deterministic support and take finite free boxes. The finite-observation spin moments converge to the critical free state. Then remove the source truncation: `|X−X_trunc|≤Σ_tail w` deterministically. Since `C≥Σ_vw_v²>0`, normalized moments and all finite-observation probabilities in RL2 converge. RL5 is also a directly defined positive lift on two replicas of the limiting spin measure.

The functions in RL7–8 are bounded on every such fixed-source range after division by the positive variance; their possible value at `X=Y=0` is continuous where needed. Hence RL7–8 and each fixed-degree RL20 pass to this state. The credited Lee–Yang facts pass as described in the cited LY proof. This does **not** identify a coloring of every component of an arbitrary infinite-current union. Only the actual finite-observation limits justified by MR/CC are used.

After this fixed-source construction one may vary its radius `R`, and choose any deterministic finite observation `K_R`. RL12 and RL21 have constants independent of graph, source support, source radius, and observation size. Thus either actual uniform recovery hypothesis supplies a uniform positive original `δ_R`; conversely, along any actual subsequence with `δ_R→0`, RL9 applies.

No such recovery input has been proved here for the three-dimensional critical cubic lattice. An observer assembled after seeing the sampled marked cluster, a source-dependent favorable-event conditioning, or omission of the whole-union even response does not meet the hypothesis. This manuscript supplies no fixed pure-power normalization, unique full-mesh field law, separated-point regularity, clustering theorem at that normalization, or admissible special-conformal covariance. The original problem therefore remains open within this work.

## 9. Source and authorship ledger

The immutable read-only intake snapshot is remote `main` commit `af963525edfaa99e6a50b92c84ebebe627a43117`.

- Ising 3.3.6, `work/current-color-source.md`, blob `bc3c46be0a0f7b78f70dd3666a05a0bdec0edad8`, and `work/query-bridge.md`, blob `a80f73033dfcb39047a21e33364d5980e2d33ef0`: the original sourced-current coloring identity and fixed-source finite-observation construction. `audit_response` and the nonauthor reviewer read both main proofs in full. This manuscript uses their identity as credited input through MR; it does not claim to have re-proved all current-combinatorial ancestry.
- Ising 3.3.5, `work/lee-yang-certificate.md`, blob `49002fa8abde6ef58caf730b8a9673da1a57ae89`, §§2–3: normalized zero product, coefficientwise even-moment deficit and entire Gaussian approximation. The coordinator and nonauthor reviewer read the full local proof. Its use of Newman (1975), Theorem 1 and Proposition 2, is credited through that proof; the original Newman paper was not independently read in full in this batch.
- This unit's frozen `work/marked-sign-recovery-batch20.md`, SHA-256 `4e097ee5fb1ae23b2e7c8817a7fad12ce684f15b58d8eb1a6f005cc2483bd130`, MR1–7 and MR24, and `work/marked-sign-mmse-batch20.md`, SHA-256 `7616e0a3ecd7f7edf981a7f8adcfc18e623b5587968d0ac6eada533394a106ae`, MS7–8: the observation definition and original overlap moment. Both drafts were read in full by the coordinator. Those authors did not prove the additional RL5–21 results here.
- New in this manuscript: the replica lift and resulting exact classification bound; the squared-prediction ceiling with the co-development described above; the elementary characteristic-function modulus; and the finite Laguerre polynomial family converting every uniform `Θ>1/2` gap into an explicit fourth-deficit bound. The proof of the Laguerre identity is supplied here; no numerical approximation is an input.

Review status and frozen byte hashes belong in the separate nonauthor review, not in a claim of independent validation by an author. Other units have been read only and remain unchanged.
