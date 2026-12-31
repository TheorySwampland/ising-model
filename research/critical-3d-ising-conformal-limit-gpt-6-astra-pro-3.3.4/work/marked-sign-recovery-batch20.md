# Marked-sign recovery and the original fourth deficit

Ising 3.3.4, batch 20. Author: audit_response. Mathematical source checkpoint: `af963525edfaa99e6a50b92c84ebebe627a43117`. This draft has not yet had a nonauthor review. The complete fixed-model problem remains unresolved.

This note gives a quantitative sufficient certificate from accurate prediction of the hidden marked-current component sign. The prediction must use only a fixed allocation observation, with the current and its marks hidden. It pays the common even-density cost by its existing exponential-moment ceiling. In particular, a Gaussianizing source cannot admit arbitrarily accurate sign prediction in this experiment. A finite-observation Walsh formula makes the prediction error a function of ordinary original-spin correlations. A separate sufficient geometric condition uses one deterministic overlap-field decoder under the original current law; no such scale-uniform geometric condition is established here.

The allocation/current coupling, the density identities and their moment bounds are credited to Ising 3.3.6's `query-bridge.md` and `current-color-source.md`; the latter reconstructs the Hansen–Jiang–Klausen coupling. The entropy variational estimate is elementary and standard, and is proved below. The new combination here is the source-normalized recovery certificate, its finite observation form and its hidden-component decoding criterion. No new general coupling or general information inequality is claimed.

## 1. Fixed source and a finite observation

First take any finite zero-field pair-ferromagnetic Ising graph with finite couplings. Let `w≥0` be nonzero, and write

\[
X=\sum_xw_x\sigma_x,\quad C=EX^2>0,\quad
\delta=\frac{3C^2-EX^4}{2C^2}\in[0,1].
\tag{MR1}
\]

Take independent replicas `σ,τ`, set `Y=Σwτ`, `q_x=σ_xτ_x`, and `P=(X+Y)/2`, `Q=(X−Y)/2`. Fix a deterministic finite set `K` before drawing any spin, mark or current. Its allocation law is `μ_K`. Define the two mean-one nonnegative densities

\[
f_K=E\left[\frac{2P^2}{C}\,\middle|\,q_K\right],\quad
g_K=E\left[\frac{2Q^2}{C}\,\middle|\,q_K\right],\quad
m_K=\frac{f_K+g_K}{2},\quad d_K=\frac{f_K-g_K}{2}.
\tag{MR2}
\]

The physical source theorem gives

\[
0\le\delta_K:=1-E_{\mu_K}(f_Kg_K)\le\delta,
\quad E m_K=1,\quad E m_K^k\le k!\quad(k\ge1).
\tag{MR3}
\]

For clarity, the first inequality uses conditional association of the allocation law with fixed allocation pins. The full-allocation `f` is increasing and `g` decreasing. Consequently `E(fg|q_K)≤f_Kg_K`; averaging and using `1−Efg=δ` gives `δ_K≤δ`. Unconditional association also gives `δ_K≥0`. These are the original physical allocation objects, not independent copies of their source-tilted laws.

The moment bound can be checked directly. Since

\[
m_K=E\left[\frac{X^2+Y^2}{2C}\,\middle|\,q_K\right],
\]

conditional Jensen and nonnegative-source Wick domination in each independent physical replica imply

\[
E m_K^k\le 2^{-k}\sum_{j=0}^k {k\choose j}
(2j-1)!!(2k-2j-1)!!=k!.
\tag{MR4}
\]

Here `(-1)!!=1`. The last equality is the coefficient identity obtained by multiplying two copies of `(1−2t)^(−1/2)` and rescaling by two. Physical repetitions in the source moments are retained.

The joint sign experiment is defined exactly by

\[
P(S=+,dq_K)=\tfrac12f_K(q_K)\mu_K(dq_K),\quad
P(S=-,dq_K)=\tfrac12g_K(q_K)\mu_K(dq_K).
\tag{MR5}
\]

Thus `S` is fair, `ν_K:=Law(q_K)=m_K μ_K`, and

\[
r_K(q_K)=E(S\mid q_K)=d_K/m_K.
\]

Define the ratio arbitrarily on a zero-density set. The credited finite current realization is: sample ordered marks `(x,y)` with probability `w_xw_yG(x,y)/C`; sample one current with sources `{x}△{y}` and an independent vacuum current at the same physical coupling; fairly color every complete positive-support component; `S` is the color of the component containing the marks. The current/mark marginal is unchanged, and its marks are hidden from the observer. Repeated marks and isolated vertices remain in this construction.

The exact identity is

\[
\boxed{
1-\delta_K=E_{\nu_K}\bigl[m_K(1-r_K^2)\bigr].}
\tag{MR6}
\]

Indeed `m_K²−d_K²=f_Kg_K` and `dν_K=m_Kdμ_K`. MR6 retains the entire common even-density contribution; it has not assumed `Var(m_K)` small.

## 2. Exponential budget in the actual mixture law

For every `0≤λ<1`, MR4 and nonnegative summation give

\[
\boxed{
E_{\nu_K}e^{\lambda m_K}
=E_{\mu_K}[m_Ke^{\lambda m_K}]
\le\sum_{j\ge0}(j+1)\lambda^j=(1-\lambda)^{-2}.}
\tag{MR7}
\]

This is a bound under the source mixture `ν_K`, rather than under the unperturbed allocation law. The extra factor `m_K` changes the exponent from one to two. The bound is independent of the source size, observation size and physical graph.

Let a decoder `ψ(q_K,U)∈{−1,+1}` use this observation and an optional independent random seed `U`. It receives no current edges, marked locations, selected component or source sign. Write

\[
e_\psi=P\{\psi\ne S\},\qquad
a_\psi(q_K)=P\{\psi\ne S\mid q_K\}.
\]

Its conditional squared error is `4a_ψ`. Conditional expectation minimizes mean squared error, so

\[
1-r_K^2\le4a_\psi,\qquad
1-\delta_K\le4E_{\nu_K}(m_Ka_\psi).
\tag{MR8}
\]

For any measurable `0≤a≤b`, with `e=Eν_K a>0`, use the probability density `h=a/e` relative to `ν_K`. It has entropy

\[
D(h\nu_K\Vert\nu_K)=E_{h\nu_K}\log h\le\log(b/e).
\]

For completeness, Jensen applied to `e^(λm_K)/h` on `{h>0}` gives

\[
\log E_{\nu_K}e^{\lambda m_K}
\ge\lambda E_{h\nu_K}m_K-E_{h\nu_K}\log h.
\]

Combining this with MR7 proves

\[
E_{\nu_K}(m_Ka)
\le\frac e\lambda\left[\log\frac be-2\log(1-\lambda)\right],
\quad 0<\lambda<1.
\tag{MR9}
\]

All terms are finite; at fixed finite source and graph the densities are bounded. The same proof passes to the bounded fixed-source critical density below. If `e=0`, then `a=0` almost surely, and its weighted expectation is zero. Define the right-hand side at zero by continuity.

## 3. Prediction certificate and the equality boundary

An arbitrary decoder has `a_ψ≤1`. From MR3 and MR8–9,

\[
\boxed{
\delta\ge\delta_K\ge
1-\frac{4e_\psi}{\lambda}
\left[\log\frac1{e_\psi}-2\log(1-\lambda)\right],
\quad0<\lambda<1.}
\tag{MR10}
\]

The Bayes decoder is `sign(r_K)`, with a fair independent tie at zero. Its error is

\[
e_K^*=\tfrac12E_{\nu_K}(1-|r_K|)\le\tfrac12,
\]

and its pointwise error is at most `1/2`. Hence the sharper bound is

\[
\boxed{
1-\delta\le 1-\delta_K\le
F_\lambda(e_K^*),\qquad
F_\lambda(e)=\frac{4e}{\lambda}
\left[\log\frac1{2e}-2\log(1-\lambda)\right].}
\tag{MR11}
\]

For `λ≥1/2`, `F_λ` is increasing on `[0,1/2]`: its derivative is `(4/λ)[log(1/(2e))−1−2log(1−λ)]>0`. Thus any actual decoder with a certified upper error `e_ψ≤ε≤1/2` gives the fully usable bound

\[
\boxed{
\delta\ge
\left[1-\inf_{1/2\le\lambda<1}F_\lambda(\varepsilon)\right]_+.}
\tag{MR12}
\]

There is no need to compute the Bayes decoder to use MR12. Reversing a decoder with known error greater than one half is allowed; an unknown error or an error conditioned on favorable hidden geometry is not an input.

Two convenient choices are

\[
\delta\ge[1-8\varepsilon\log(2/\varepsilon)]_+,
\qquad
\delta\ge[1-6\varepsilon\log(9/(2\varepsilon))]_+.
\tag{MR13}
\]

They use `λ=1/2` and `λ=2/3`, respectively. In particular,

\[
\boxed{e_\psi\le1/32
\ \Longrightarrow\
\delta\ge1-\frac3{16}\log144>0.}
\tag{MR14}
\]

The positive part is only to retain the already known fourth-deficit sign. All inequalities concern the original denominator `C²`.

This also gives a strong equality obstruction. If a family has `δ→0`, then every finite-observation Bayes error satisfies

\[
\liminf e_K^*\ge e_0>1/32,
\tag{MR15}
\]

where the best constant furnished by MR11 is `e_0=x_0/8`, and `x_0∈(0,1/2)` is the unique solution of

\[
\log(4/x_0^3)=2/x_0-2.
\tag{MR16}
\]

To verify the optimization without a numerical claim, at an interior optimum of `F_λ(e)` one has `2λ/(1−λ)=log(1/(2e))−2log(1−λ)`. At the level `F_λ(e)=1`, these imply `e=(1−λ)/8`; set `x=1−λ`. The difference of the two sides of MR16 has derivative `(2−3x)/x²>0` on `(0,1/2)`, tends to minus infinity at zero and is positive at `1/2`. At `x=1/4` it is `log256−6<0`, proving `e_0>1/32`. The associated optimizer has `λ>1/2`, so it is admitted in MR12. Continuity and strict increase of the optimized bound below this crossing prove MR15, also when `K` and the source vary with scale.

In the opposite direction, `e_K^*→0` forces `δ→1`, by MR13. Positive sign information alone still gives no such conclusion. This result identifies how much stronger the recoverability input must be; it does not show that the actual critical source satisfies it.

## 4. A finite odd-correlation formula

MR12 can be evaluated without identifying an infinite current component. For `A⊂K`, write `σ_A=∏_(v∈A)σ_v`, `q_A=∏_(v∈A)q_v`. Replica independence gives

\[
E_{\mu_K}(d_Kq_A)
=E[XY\sigma_A\tau_A]/C
=\frac{\langle X\sigma_A\rangle^2}{C}=:s_A.
\tag{MR17}
\]

Zero-field symmetry makes `s_A=0` for even `|A|`. The signed measure `d_K μ_K` has the exact density relative to the uniform law `u_K` on `{−1,+1}^K`

\[
\mathcal P_K(q)=\sum_{A\subset K,\ |A|\ {\rm odd}}s_Aq_A.
\tag{MR18}
\]

This is finite Walsh inversion, not an approximation of the actual allocation law by independent bits. The uniform law is used only to express a signed measure's coefficients; the decoder and its error remain under the actual source mixture.

Since `Eν_K|r_K|=Eμ_K|d_K|`,

\[
\boxed{
e_K^*=\frac{1-\|\mathcal P_K\|_{L^1(u_K)}}2.}
\tag{MR19}
\]

For any deterministic decoder, similarly

\[
1-2e_\psi
=\sum_{A\subset K,\ |A|\ {\rm odd}}s_A\widehat\psi(A),
\qquad \widehat\psi(A)=E_{u_K}(\psi q_A).
\tag{MR20}
\]

Thus a rigorous lower bound `||P_K||_1≥15/16` already triggers MR14. More generally, one can certify the error of a chosen Boolean decoder by finitely many original-spin odd-source correlations. These are expectations in the prescribed original state; finite free inner graphs do not automatically bound every squared coefficient in the direction needed by the signed Fourier sum. The unknown variance `C` has not been replaced by a smaller number without a proof. No such sequence of certificates is established in this note.

The polynomial may contain high odd degrees. One-point occupancy or two-point covariance alone is not assumed to control its norm. MR19 is a full finite observation formula; a partial Walsh sum cannot be substituted without a remainder estimate or a specifically chosen decoder whose other Fourier coefficients vanish.

## 5. One fixed overlap-field decoder and hidden geometry

Return to the finite original current experiment of MR5. Choose deterministic nonnegative observer weights `a_v` with finite support `K`, before any sample. Let the complete support components be `D`, the marked one be `C_*`, and define

\[
A_D=\sum_{v\in D}a_v,\qquad
A_*=A_{C_*},\qquad B_*=\sum_{D\ne C_*}A_D^2.
\tag{MR21}
\]

The implementable decoder is the sign of the physical overlap smearing

\[
T_a(q_K)=\sum_{v\in K}a_vq_v,
\]

with a fair independent tie. It does not see `C_*`, the marks, `A_*`, `B_*` or the other component labels. Conditional on the uncolored original current sample,

\[
S T_a=A_*+\sum_{D\ne C_*}\epsilon_D A_D,
\]

where the `ε_D` are independent fair signs. This follows by multiplying every other independent component sign by the independent marked sign. For `A_*>0,B_*>0`, the elementary inequality `cosh t≤e^(t²/2)` gives the Chernoff bound

\[
P\{S T_a\le0\mid\text{uncolored sample}\}
\le\inf_{t>0}e^{-tA_*+t^2B_*/2}
=e^{-A_*^2/(2B_*)}.
\]

The actual randomized-tie error is no larger. Symmetry also makes that error at most one half whenever `A_*≥0`. Therefore

\[
\boxed{e_{T_a}\le E_{Q_w}\,b(A_*,B_*),}
\tag{MR22}
\]

where `Q_w` is the unchanged ordered sourced-plus-vacuum law and

\[
b(A,B)=
\begin{cases}
\min\{1/2,e^{-A^2/(2B)}\},&B>0,\\
0,&B=0,A>0,\\
1/2,&B=0,A=0.
\end{cases}
\]

For example, suppose under this original hidden current law

\[
Q_w\{A_*>0,\ A_*^2\ge\kappa B_*\}\ge1-\eta.
\tag{MR23}
\]

Then `e_(T_a)≤η/2+e^(−κ/2)`, whenever this upper bound is useful. Combining it with MR12 pays all unsuccessful original samples; it does not condition the source law on MR23. The particular choice `η≤1/32`, `κ≥2log64` yields `e_(T_a)≤1/32` and MR14's positive original deficit.

The restriction to deterministic `K,a` is essential. Revealing the realized marked vertex and allowing the decoder to query its color recovers `S` perfectly at every finite source, even when `δ` is arbitrarily small. Such a decoder is outside MR5/MR12 and outside the geometric certificate. Likewise a large marked component alone is insufficient: MR23 compares its weighted signal to the square-sum of every other complete component and requires high original probability. It is not a consequence of a positive-probability capacity or mass event.

For an additional entirely local comparator, let

\[
H_a=E(S T_a)=\sum_v a_v\frac{\langle X\sigma_v\rangle^2}{C},
\]

\[
R_a=E(T_a^2)
=\sum_{u,v}a_ua_v\frac{G(u,v)}{C}
\langle X^2\sigma_u\sigma_v\rangle.
\tag{MR24}
\]

The sums include diagonal terms. These are CC21–22, or direct replica expansions. If `H_a>0`, the one-sided variance bound applied to `S T_a` gives

\[
e_{T_a}\le P(S T_a\le0)\le1-H_a^2/R_a.
\tag{MR25}
\]

If its right side is at most one half it is another explicit input to MR12. The comparison retains the original whole-union two-point term in `R_a`; replacing it by two-vacuum `G(u,v)^2` would discard the even response and is invalid. No strong-correlation inequality `H_a²/R_a≈1` is proved here.

## 6. Actual critical state and limit order

Fix a finite positive physical source `w` and a deterministic finite observation `K`. MR2's conditional densities are ratios of expectations of bounded local replica observables on the finitely many allocation atoms. In genuine free outer boxes all formulas above hold. Pass to the specified infinite critical free state with `w,K` fixed. Every numerator and `C` converges; `C>0`. Finite energy gives positive probability to every finite allocation atom, so MR2, MR3, MR6–20 and MR24–25 pass directly. This argument does not require convergence of a conditional law given all infinitely many allocation coordinates.

The joint sign/output law in the critical state is the finite law MR5. CC23 identifies it with the fixed-source free-box limit of the original colored-current experiment. It is not assumed to equal independent coloring of complete components in every arbitrary infinite current realization.

Accordingly, a sufficient geometric theorem can be supplied in either of two legitimate forms: a completed original infinite-current coloring law that yields MR5 and satisfies MR23, or the finite free-box current experiments with `limsup` of the MR22 error budget bounded by `ε` at fixed `w,K`. For the second form, first pass the decoder's finite sign/output error using CC23; then apply MR12. No infinite connection event has been interchanged with weak local current convergence. A probability estimate under a distinct current law or after favorable-event conditioning is not enough.

At a fixed Gaussian source radius `R`, a nonnegative lattice-summable source can also be truncated before this construction and restored by its deterministic `ℓ¹` tail. Its variance is positive and all needed source powers converge uniformly in spin configuration. This is a fixed-R passage; no uniform outer-volume radius as a function of R is inferred.

Only after constructing each actual fixed-source experiment may the source and deterministic finite observer vary with the scale. The constant in MR12 is independent of both sizes. Thus an actual family of finite-observation errors bounded by `1/32` would give a positive Binder deficit. It would still leave fixed pure-power normalization, full-mesh law and moment convergence, and full Möbius covariance to be proved. The present note does not produce that family.

## 7. Source and verification scope

All repository references below use the common fixed commit `af963525edfaa99e6a50b92c84ebebe627a43117` in `TheorySwampland/ising-model`.

| Source path | Git blob | Direct reading and role |
| --- | --- | --- |
| `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/current-color-source.md` | `bc3c46be0a0f7b78f70dd3666a05a0bdec0edad8` | Complete CC1–23 and proof read. Original current normalization, finite fair coloring, density identification, factorial moment ceiling, whole-union connection coefficient and output-only critical limit. The cited HJK paper itself was not freshly read by this author. |
| `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/query-bridge.md` | `a80f73033dfcb39047a21e33364d5980e2d33ef0` | Complete proof read. Actual finite observation `0≤δ_K≤δ`, conditional allocation association and full-source deficit. Its stronger full infinite-allocation completion is read but not needed for this note's fixed finite observation limit. |
| `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/output/status.md` | `18ca43ce4addaaefb3e59091d3c62b3892db949c` | Complete status read, for declared scope and next question. It is not substituted for either proof above. |

The author also fully read the earlier 3.3.4 endpoint-response note and the 3.3.9 real-response/finite-response/magnetic-scale manuscripts during the batch intake. They motivated keeping a genuine original-law decoder and its scale cost, but none is a premise of MR1–25. The endpoint/Harnack combination is being developed elsewhere in this batch and is not claimed as this note's contribution.

No mathematical program, numerical sampling, old core enumeration or calibration was run for this proof. The coefficient identities, entropy bound, decoder error and optimization are analytic. No claim is made that a broad repository search excludes previous equivalent recovery criteria. A nonauthor must review this finalized note before adoption. All other unit files remain unchanged.

## 8. Remaining input

The result supplies an explicit response estimate that controls the nuisance even density without assuming it is negligible. It does not turn merely positive marked-sign information, large current mass or positive complete-component capacity into a positive scalar fourth amplitude. One must still construct a fixed observable whose original-law error is sufficiently small, or prove the stronger original-probability weighted-dominance estimate MR23. Those are concrete additional physical estimates; they have not been paid by the current-color coupling alone.
