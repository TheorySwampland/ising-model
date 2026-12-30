# Zero-field finite-domain capture of the fourth deficit

Unit **Ising 3.3.6**. Author: `/root`. The original non-Gaussian conformal scaling-limit problem remains **OPEN**.

The new estimate in this manuscript controls the amount of the original fourth deficit missed by a finite observation of the actual disagreement set. Its error is at most a constant times the native conditional-variance loss times its logarithm. Combining this estimate with the already proved ordinary-blue bound gives a specified finite observation recovering the entire deficit relatively, on every real source scale. The covariance identity and its positive reveal are existing results of QB and GS. No positive lower bound on the deficit is obtained here.

## 1. Original law and the two conditional variances

Let `mu_0` be the prescribed infinite-volume free state of the nearest-neighbor Ising model on `Z^3` at the original coupling `beta_c` and zero field. For every fixed real `R >= 1`, retain the complete source

\[
w_R(x)=e^{-|x|_2^2/(2R^2)},\quad W_R=\sum_xw_R(x),\quad
X_R=\sum_xw_R(x)\sigma_x,\quad C_R=E_0X_R^2,
\]
\[
q_R=C_R/W_R^2,\qquad
\delta_R=\frac{3C_R^2-E_0X_R^4}{2C_R^2}.
\tag{ZR1}
\]

At a fixed scale abbreviate `w,W,X,C,q,delta`. The source is summable, `C>0`, `0<q<=1`, and the usual zero-field Wick bound and Jensen give `0<=delta<=1`. This `delta` is half of the convention `3-E X^4/C^2`.

Take two independent **ordinary** replicas of `mu_0`, with their actual product probability `P_0`. Set

\[
q_x=\frac{\sigma_x-\sigma'_x}{2},\quad
t_x=\frac{\sigma_x+\sigma'_x}{2},\quad
D=\{x:q_x\ne0\},\quad
Q=\sum_xw(x)q_x,\quad T=\sum_xw(x)t_x.
\tag{ZR2}
\]

The symbol `q_x` is a rotated spin, distinct from the deterministic scalar `q_R`. Write `rho_0` for the image of this ordinary product law under `D`. There is no root conditioning, source-success bias, current endpoint weighting or magnetic tilt in `rho_0`.

The full conditional-law theorem in GS Section 2 identifies, given `D`, independent free zero-field Ising sectors at **`2 beta_c`** on `D` and `D^c`. This is the specified free-exhaustion state on each induced domain. Define

\[
F(D)=E(Q^2\mid D)
=\left\langle\left(\sum_{x\in D}w(x)s_x\right)^2
\right\rangle^{\mathrm f}_{D,2\beta_c,0},
\]
\[
V(D)=E(T^2\mid D)
=\left\langle\left(\sum_{x\in D^c}w(x)s_x\right)^2
\right\rangle^{\mathrm f}_{D^c,2\beta_c,0}.
\tag{ZR3}
\]

Empty sectors have variance zero. The complete conditional passage is credited to GS, including its arbitrary monomial, repeated-label and summable-source arguments. It uses the actual ordinary-blue nonpercolation and a finite FK boundary coupling; it does not presume uniqueness of an arbitrary domain at doubled coupling.

For orientation, on a finite original graph `H`, with normalized spin partition functions, the exact domain probability is

\[
\rho_{H,0}(D)=
\frac{2^{-|H|}Z_D(2J,0)Z_{H\setminus D}(2J,0)}{Z_H(J,0)^2}.
\tag{ZR4}
\]

An infinite partition-function quotient is not being defined by ZR4. The actual infinite law in ZR2 is used throughout. The inherited set-partition inequality makes this law and every finite-membership-pinned law FKG. By free-domain GKS and the nonnegative source, `F` is increasing and `V` decreasing in `D`. Both are bounded by `W^2`. Replica symmetry gives

\[
E_{\rho_0}F=E_{\rho_0}V=C/2.
\tag{ZR5}
\]

In particular `V` is a **variance**, and is not GS's source-field mean `T_h(D)`. The latter is zero at `h=0`.

## 2. The credited fourth-deficit identity and finite observation

Conditional independence in ZR3 gives `E FV=E Q^2T^2`. Direct expansion of the two independent centered replicas yields

\[
E Q^2T^2
=\frac{E X^4-C^2}{8}
=\frac{(1-\delta)C^2}{4}.
\]

Consequently the existing QB identity, also retained as GS31, is

\[
\delta=-\frac4{C^2}\operatorname{Cov}_{\rho_0}(F,V).
\tag{ZR6}
\]

For the integer closed cube `B_L=[-L,L]^3 cap Z^3`, let

\[
\mathcal G_L=\sigma(D\cap B_L),\quad
F_L=E(F\mid\mathcal G_L),\quad V_L=E(V\mid\mathcal G_L),
\]
\[
\delta_L=-\frac4{C^2}\operatorname{Cov}(F_L,V_L)
=1-\frac4{C^2}E(F_LV_L).
\tag{ZR7}
\]

These conditional means integrate the exterior under the actual infinite-state domain law. They are not the variances of isolated free cubes.

Here is the existing positive reveal in this notation. Reveal any enumeration of the sites, with `B_L` an initial finite set when examining `delta_L`. Given the preceding bits, let `p_i` be the conditional probability of membership at the next site. Let `Delta f_i` be the child-1 minus child-0 jump for the conditional mean of `F`, and `Delta v_i` the child-0 minus child-1 jump for that of `V`. Pinned FKG gives both jumps nonnegative. Finite patterns have positive probability by physical finite energy. Martingale orthogonality and bounded convergence at fixed `R` give

\[
\delta=\frac4{C^2}\sum_{i\ge1}
E[p_i(1-p_i)\Delta f_i\Delta v_i].
\tag{ZR8}
\]

The partial sum on `B_L` is exactly `delta_L`, independent of the order within that set. Equivalently, total covariance and pinned FKG give

\[
0\le\delta-\delta_L
=-\frac4{C^2}E\operatorname{Cov}(F,V\mid\mathcal G_L).
\tag{ZR9}
\]

The conditional signs for the bounded full-domain functions follow by finite-source/domain approximation of their increasing or decreasing versions. Thus for nested cubes

\[
0\le\delta_L\le\delta_{L'}\le\delta\le1\quad(L\le L'),
\qquad \delta_L\uparrow\delta\quad(L\to\infty).
\tag{ZR10}
\]

ZR6–10 are credited identities and qualitative convergence, not the new quantitative assertion. They also follow from QB's finite-observation formula (29), after interchanging agreement and disagreement and rescaling its two conditional means by `C/2`.

## 3. A zero-field entropy estimate for the unseen covariance

For every integer `j>=1`, the existing all-moment comparison gives

\[
E F^j\le(2j-1)!!(C/2)^j,\qquad
E V^j\le(2j-1)!!(C/2)^j.
\tag{ZR11}
\]

For `F`, this is GS11 at zero field followed by conditional Jensen. For `V`, use symmetry of the second replica, or apply the same Wick comparison to `T=(X+X')/2`, a nonnegative smearing on two disjoint original graphs. Both use the deterministic original `C`. Nonnegative moment series and conditional Jensen imply, for `0<=s<1`,

\[
E e^{sF/C},\ E e^{sV/C},\ E e^{sV_L/C}
\ \le\ (1-s)^{-1/2}.
\tag{ZR12}
\]

Let `Fhat` be any `G_L`-measurable random variable satisfying `0<=Fhat<=F`, and put

\[
H=F-\widehat F\ge0,\quad
\eta=EH/C\in[0,1/2],\quad Y=V-V_L.
\]

Since `E(Y|G_L)=0`, total covariance gives the exact residual identity

\[
\delta-\delta_L=-\frac4{C^2}E(HY).
\tag{ZR13}
\]

If `eta=0`, then `H=0` almost surely, so the residual is zero. For `eta>0`, introduce only as an inequality device the probability

\[
\frac{d\nu}{d\rho_0}=\frac{H}{C\eta}.
\]

This is not a replacement physical law. Since `H<=F`, ZR11 at `j=2` and Jensen under `nu` give

\[
D(\nu\Vert\rho_0)
\le\log E_{\rho_0}\left(\frac{H}{C\eta}\right)^2
\le\log\frac{3}{4\eta^2}.
\tag{ZR14}
\]

Zeros of `H` cause no difficulty with the convention `0 log 0=0`. All quantities are finite at a fixed source. Since `V>=0`, one has `-Y=V_L-V<=V_L`; therefore ZR12 gives

\[
E_{\rho_0}e^{-sY/C}\le(1-s)^{-1/2},\qquad0<s<1.
\tag{ZR15}
\]

This one-sided exponential estimate is sufficient. No sub-Gaussian estimate, conditional or unconditional, for the variance variable `Y` is being assumed.

For completeness, entropy Jensen states

\[
-\frac{s}{C}E_\nu Y
\le D(\nu\Vert\rho_0)+\log E_{\rho_0}e^{-sY/C}.
\]

It follows by applying concavity of the logarithm under `nu` to `e^{-sY/C}/(dnu/drho_0)` on its positive-density support; the omitted complement only increases the upper integral. Use `s=1/2`, ZR14 and ZR15 in ZR13. This proves

\[
0\le\delta-\delta_L
\le 8\eta\log\frac{3}{4\eta^2}+4\eta\log2
\le16\eta[1+\log(1/\eta)].
\tag{ZR16}
\]

The last constant is deliberately simple: the preceding expression equals `16 eta log(1/eta)+4 eta log(9/8)`. The function `z[1+log(1/z)]`, continuously zero at `z=0`, is increasing on `[0,1/2]`. Hence any upper bound `eta<=b<=1/2` gives

\[
\boxed{\quad
0\le\delta-\delta_L
\le\min\{1,\ 16b[1+\log(1/b)]\}.
\quad}
\tag{ZR17}
\]

The displayed expression at `b=0` is interpreted as zero. This is the new observation-error estimate. It was derived directly at zero field; no field-dependent error bound was differentiated or divided by a vanishing field.

## 4. The actual native-domain and source losses

Fix integers `1<=m<L`. Let `C_m=E_0(sum_{B_m}w sigma)^2` under the **full original spin state**, and define

\[
F_m(D)=\left\langle
\left(\sum_{x\in D\cap B_m}w(x)s_x\right)^2
\right\rangle^{\mathrm f}_{D,2\beta_c,0},
\]
\[
F_{m,L}(D)=\left\langle
\left(\sum_{x\in D\cap B_m}w(x)s_x\right)^2
\right\rangle^{\mathrm f}_{D\cap B_L,2\beta_c,0}.
\tag{ZR18}
\]

Free-domain GKS gives `0<=F_{m,L}<=F_m<=F`; `F_{m,L}` is `G_L`-measurable. Thus it is a valid `Fhat` for Section 3. Its coupling remains `2 beta_c`.

Append the actual ordinary q-blue coins: an edge with equal nonzero `q` signs is open with probability `1-e^{-4 beta_c}`, independently given the replicas, and every other edge is closed. Let `E_{m,L}` be the event that a q-blue cluster meeting `B_m` reaches the inner vertex boundary of `B_L`, and set

\[
a_{m,L}=P_0(E_{m,L}),\qquad
\gamma_m=\frac{C-C_m}{2C},
\]
\[
\omega(a)=\min\{\tfrac12,\tfrac{\sqrt3}{2}\sqrt a,
                  2a[1+\log(1/a)]\},\quad \omega(0)=0,
\qquad b_{m,L}=\min\{\tfrac12,\gamma_m+\omega(a_{m,L})\}.
\tag{ZR19}
\]

All three terms defining `omega` are nondecreasing on `[0,1]`. The original law in this probability is not standard one-replica FK, a sourced current, or a root-biased law.

The first-moment input of EG11 at zero field is

\[
\frac1C E_{\rho_0}(F-F_{m,L})
\le\gamma_m+\omega(a_{m,L}).
\tag{ZR20}
\]

Here is its content, to specify exactly what is paid. The omitted source pairs have mean `(C-C_m)/2` by the complete conditional law. In the same actual free-FK boundary coupling used in GS, the remaining weighted connection difference is bounded by `S_{2,m} 1_{E_{m,L}}`, where `S_{2,m}<=S_2` and `S_2` is the sum of squared full Gaussian masses of actual q-blue clusters. The established conditional sign law gives `S_2=E(Q^2|D,Omega)`. Thus

\[
E e^{sS_2/C}\le(1-s)^{-1/2},\quad
ES_2\le C/2,\quad ES_2^2\le3C^2/4.
\]

For an event of probability `a>0`, Jensen at `s=1/2` gives `E[S_2 1_E]/C<=2a log(sqrt(2)/a)`. The mean and Cauchy–Schwarz bounds give the other two terms in `omega`. These prove ZR20 without assuming independence of the event and its cluster masses. This is exactly the credited EG improvement to the GS mean-loss estimate.

Combining ZR17 and ZR20 proves the fixed-scale theorem

\[
\boxed{\quad
0\le\delta_R-\delta_{R,L}
\le\min\{1,16b_{m,L}[1+\log(1/b_{m,L})]\}.
\quad}
\tag{ZR21}
\]

The notation `delta_{R,L}` restores the scale suppressed in Section 2. The Gaussian cutoff is already paid by GS6:

\[
\gamma_m\le2\sqrt2\,e^{-m^2/(4R^2)}.
\tag{ZR22}
\]

Its proof uses the all-frequency Gaussian convolution comparison and the original positive covariance spectral measure. Thus `C_m` in ZR19 has not been replaced by a finite free-box variance. An upper bound on the actual `a_{m,L}` may be substituted monotonically in ZR19–21.

## 5. Specified all-real-scale observation radii

Retain the fixed constants from the already proved ordinary-blue theorem BT. Normalize `C_IR` so that `G_c(x)<=C_IR/(1+||x||_infty)` for all `x`. Put

\[
A_*=(1+38C_{\rm IR})^{1/2},\quad K_*=98\cdot54^3,\quad
b_m^{\rm arm}=24m^2+2.
\]

Here `b_m^{arm}` is a boundary-site count, not the capped error `b_{m,L}`. One allowed fixed finite-energy constant is

\[
v_*=e^{4\beta_c}-1,\quad
c_*^{\rm FE}=\tfrac12 e^{-22\beta_c}\min\{v_*,v_*^{-10}\},\quad
\epsilon=\min\left\{\frac{c_*^{\rm FE}}{2^{13}+c_*^{\rm FE}},e^{-4\beta_c}\right\}>0.
\tag{ZR23}
\]

For an integer `m>=1` and `0<eta<1`, define exactly as in BT13

\[
s_{m,\eta}=\max\left\{1,\left\lceil
\frac{4A_*^2(b_m^{\rm arm})^2}{\eta^2}\right\rceil\right\},
\]
\[
\mathfrak R(m,\eta)=\left\lceil\max\left\{
4s_{m,\eta},\quad
2s_{m,\eta}+\frac{2K_*b_m^{\rm arm}}{\eta}
s_{m,\eta}^6\epsilon^{-60s_{m,\eta}}
\right\}\right\rceil.
\tag{ZR24}
\]

BT proves `a_{m,L}<=eta` whenever `L>=m+mathfrak R(m,eta)`. This theorem uses finite energy and the original two-point upper bound, without a strong-FKG assumption for blue edges. It is applied here only to its actual zero-field law.

For `0<q_R<=1/2`, let `ell_R=1+log(1/q_R)`. For either **`k=2` or `k=3`**, choose

\[
\eta_{R,k}=\frac{q_R}{32\ell_R^k},\qquad
m_{R,k}=\max\left\{1,\left\lceil
2R\sqrt{\log\frac{4\sqrt2\,\ell_R^{k-1}}{q_R}}
\right\rceil\right\},
\]
\[
L_{R,k}=m_{R,k}+\mathfrak R(m_{R,k},\eta_{R,k}).
\tag{ZR25}
\]

These definitions use every real `R`, with integer spatial cutoffs. ZR22 gives `gamma_m<=q_R/(2 ell_R^{k-1})`. Since `ell_R>=1` and `k<=3`,

\[
1+\log(1/\eta_{R,k})
=\ell_R+\log32+k\log\ell_R\le8\ell_R.
\]

Therefore `omega(a_{m,L})<=2 eta_{R,k}[1+log(1/eta_{R,k})]<=q_R/(2 ell_R^{k-1})`. In particular

\[
b_{m_{R,k},L_{R,k}}\le \frac{q_R}{\ell_R^{k-1}}\le\frac12.
\]

Apply monotonicity in ZR21 once more:

\[
\boxed{\quad
0\le\delta_R-\delta_{R,L_{R,k}}
\le\frac{16q_R}{\ell_R^{k-1}}
       [\ell_R+(k-1)\log\ell_R]
\le\frac{16kq_R}{\ell_R^{k-2}}.
\quad}
\tag{ZR26}
\]

The previously proved MR18–20 gives `q_R->0` and `delta_R/q_R->infinity` as **all real** `R->infinity`. Thus either choice satisfies

\[
\frac{\delta_{R,L_{R,k}}}{\delta_R}\longrightarrow1.
\tag{ZR27}
\]

The denominator is positive for all sufficiently large `R` by that same MR statement. With `k=2`, the absolute error is at most `32q_R`; with `k=3`, it is at most `48q_R/ell_R=o(q_R)`. Neither is a positive lower bound on the limiting deficit.

The radius has a single-exponential upper cost. All constants in the remainder of this section depend only on the fixed original model. From ZR24, for `m>=1` and `0<eta<1`,

\[
s_{m,\eta}\le K m^4\eta^{-2},\qquad
\log[2+m+\mathfrak R(m,\eta)]\le K m^4\eta^{-2}.
\tag{ZR28}
\]

To verify the second estimate, take logarithms of the explicit sum in ZR24. The finite-energy term costs `60s log(1/epsilon)`. The remaining terms cost a constant plus `log m`, `log(1/eta)` and `6 log s`, all bounded by a constant times `s`; the definition gives `m<=K s` and `eta^{-2}<=K s`. The integer ceilings change constants only. No unquantified arm modulus is substituted here.

The source cutoff in ZR25 satisfies `m_{R,k}^2<=K R^2 ell_R`, since `k<=3` and `log ell_R<=ell_R`. Hence

\[
\log(2+L_{R,k})
\le K R^4 q_R^{-2}\ell_R^{2k+2}.
\tag{ZR29}
\]

There is also a bound expressed only in the real source scale. The primary all-scale critical estimate recalled in Duminil-Copin–Panis (1.7), credited there to Simon, is `G_c(z)>=c_0/(1+||z||_infty)^2`, after decreasing `c_0` to include zero. In `B_floor(R)`, each Gaussian weight is at least `e^{-3/2}`, there are at least `R^3` vertices, and separations have norm at most `2R`. Also the one-dimensional Gaussian sum is at most `1+sqrt(2 pi)R`. Thus

\[
C_R\ge\frac{c_0e^{-3}}9 R^4,\quad
W_R\le(1+\sqrt{2\pi})^3R^3,\quad q_R\ge c_qR^{-2}.
\tag{ZR30}
\]

This uses the inequality, not existence of a critical exponent. Together with ZR29 it proves, for all sufficiently large real `R`,

\[
\boxed{\quad
\log(2+L_{R,k})
\le K R^8[\log(2+R)]^{2k+2}.
\quad}
\tag{ZR31}
\]

| Choice | Paid missed deficit | Paid logarithm of observation radius | Relative conclusion |
|---|---|---|---|
| `k=2` | At most `32q_R` | `O(R^8 log^6(2+R))` | `delta_{R,L}/delta_R -> 1` by MR |
| `k=3` | At most `48q_R/ell_R=o(q_R)` | `O(R^8 log^8(2+R))` | The same relative recovery, with smaller absolute error |

These are conservative mathematical constants and very large radii. No numerical value for `beta_c`, practical enumeration or efficient computation is supplied.

## 6. What the improvement does and does not identify

The observation in ZR7 stays inside the original ordinary two-replica domain law. The new ZR17 and its explicit consequences quantify how much of its existing positive fourth-deficit reveal is captured by finitely many membership bits. They remove the growing normalized magnetic field from this particular recovery question. The existing GS/EG field-response bounds concern a different response observable and remain unchanged; a zero-field derivative of their error was not assumed.

This is not a faster approximation of ordinary original-spin free-box moments. B14 SF and B17 BC already give polynomial-box approximation for those moments, and B15 MR supplies their deficit comparison. They concern free Ising at the original coupling. The auxiliary variance in ZR18 concerns free `2 beta_c` spins on the actual random disagreement domain. No identity or annealed comparison replacing that native loss by the old original-spin box loss is used. In particular a separate investigation of such a comparison on special graphs is not a premise of this manuscript.

Although `G_L` has finitely many atoms, `F_L,V_L` retain the actual exterior conditional law. ZR27 is finite **observation** and relative recovery, not an exact finite partition-function algorithm or a new positive Binder floor. The deficit itself may still tend to zero under the proved statements. A positive amount in these observed increments, a full pure-power field limit, its uniqueness, and the required non-Gaussian OS and conformal properties remain unpaid parts of the original goal.

## 7. Sources and author-side validation

- **QB:** [original query bridge](https://github.com/TheorySwampland/ising-model/blob/43c18c3e168d3ccb5f65cf6a1e1b3ed02f383a70/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/query-bridge.md), especially (5)–(15), (29), and its complete critical-state passage. Its original success probability is `C/(2W^2)`; the scalar in ZR1 is `q_R=C/W^2`.
- **GS/GSR:** [B25 complete manuscript](https://github.com/TheorySwampland/ising-model/blob/caa91ce1cf9ef2bfb3d282befe9c7894eb095a3c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch25-gaussian-domain-reveal.md) and [complete paired review](https://github.com/TheorySwampland/ising-model/blob/caa91ce1cf9ef2bfb3d282befe9c7894eb095a3c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/batch25-review-gaussian-domain-reveal.md): actual conditional sectors and pins, all moments, original Gaussian tail, native boundary coupling and GS31.
- **EG/EGR:** [B26 complete manuscript](https://github.com/TheorySwampland/ising-model/blob/43c18c3e168d3ccb5f65cf6a1e1b3ed02f383a70/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch26-entropy-spatial-reveal.md) and [complete paired review](https://github.com/TheorySwampland/ising-model/blob/43c18c3e168d3ccb5f65cf6a1e1b3ed02f383a70/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/batch26-review-entropy-reveal.md): the cluster exponential moment and weighted mean-loss estimate EG7–11. The new entropy argument treats a variance residual, separately from EG's mean response.
- **BT/BTR:** [B26 complete manuscript](https://github.com/TheorySwampland/ising-model/blob/43c18c3e168d3ccb5f65cf6a1e1b3ed02f383a70/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch26-ordinary-blue-logarithmic-tail.md) and [complete paired review](https://github.com/TheorySwampland/ising-model/blob/43c18c3e168d3ccb5f65cf6a1e1b3ed02f383a70/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/batch26-review-blue-tail.md): the actual ordinary-blue law and BT13's specified inverse radius.
- **MR:** [B15 complete manuscript](https://github.com/TheorySwampland/ising-model/blob/43c18c3e168d3ccb5f65cf6a1e1b3ed02f383a70/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch15-spatial-magnetic-response.md), MR18–20, for the already proved all-real-scale `delta_R/q_R` divergence. No new review of every MR ancestor is claimed.
- **Primary all-scale bounds:** H. Duminil-Copin and R. Panis, [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2), the free-state convention and displayed (1.6)–(1.7). The root freshly read those exact statements in the primary renderer. ZR30 is the elementary contraction written here; the full primary paper or historical Simon proof is not claimed re-audited.

The accompanying source ledger and manifest bind all adopted repository texts by immutable commit, Git blob, SHA256, bytes and LF, distinguishing complete prior reading from targeted rereading. The root is the author of this new proof and of EG, and directed parts of GS/BT; these are development/adoption roles, not independent votes. A separately assigned nonauthor must read the complete frozen manuscript before publication.

No mathematical program, graph enumeration, simulation, fit or old checker was used. Tools performed read-only source retrieval, complete or explicitly scoped source reads, manuscript writing and byte/hash bookkeeping. Other units, earlier frozen proofs/reviews and the repository remain unchanged during this scratch investigation.
