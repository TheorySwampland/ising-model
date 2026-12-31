# SAG: an annular gain in the original Gaussian-width magnetic threshold

Unit Ising 3.3.2. Author: /root/batch85_energy_bridge. Date: 2026-10-09 UTC. Fixed repository source checkpoint: 943d419ec70e758dc5f242df1253c98b0af39d6c. This is a separate continuation of the exact frozen GWT author body, not a revision of it. At preparation this complete author text has no independent review or immutable-object preservation. Root requested the follow-up and is an upstream GWT coauthor, but has not supplied the annular or geometric-grid constructions proved here. A later complete nonauthor review must disclose that upstream role. The original critical three-dimensional non-Gaussian full conformal scaling-limit problem remains OPEN. The canonical links the [complete nonauthor review](review-gaussian-width-annular-gain.md), which found no required mathematical, normalization, source-attribution or scope correction. Statements above about a pending review describe the author freeze; the completed review and subsequent immutable-object preservation are separate later acts.

## 1. Original quantities and the two distinct conclusions

Keep the original nearest-neighbor Ising model on \(\mathbb Z^3\) at its fixed \(\beta_c\). All zero-field correlations are those of its translation-invariant infinite-volume critical free state \(\mu_0\). The homogeneous magnetization \(m(h)\) is from the same model's plus state at dimensionless field \(h>0\), with \(h\sum_x\sigma_x\) in the exponent. For every real \(R\ge1\), retain the entire Gaussian:
\[
 \begin{aligned}
 G(z)&=E_{\mu_0}\sigma_0\sigma_z,\qquad q(n)=G(ne_1),\\
 w_R(x)&=e^{-|x|_2^2/(2R^2)},\quad
 X_R=\sum_xw_R(x)\sigma_x,\quad W_R=\sum_xw_R(x),\\
 C_R&=E_{\mu_0}X_R^2,\quad
 \delta_R=\frac{3C_R^2-E_{\mu_0}X_R^4}{2C_R^2}\in[0,1],\\
 C_{R,aR}&=E_{\mu_0}[X_RX_{aR}],\qquad
 E_R(u)=\frac{W_Rm(u/\sqrt{C_R})}{u\sqrt{C_R}},\\
 H_R&=\sum_zG(z)e^{-|z|_2^2/(4R^2)},\qquad
 \mu_R(z)=\frac{G(z)e^{-|z|_2^2/(4R^2)}}{H_R}.
 \end{aligned}
 \tag{SAG1}
\]
Here \(\mu_R\) is a deterministic probability on displacements, not a replacement spin, FK, source-mark or current law. Positivity, \(G(0)=1\) and summability of the Gaussian give \(H_R>0\) and \(C_R>0\). The half-Binder normalization agrees exactly with GWT, MR and GFR.

Let \(\mathcal S=\{R_j\}\) be the already prescribed SQ list from P333, with the same fixed quasirecord constant. Section 2 recalls its actual construction. There is a fixed \(p_0>0\), explicitly given below, such that the new threshold
\[
 T_{\mathcal S}
 =2^{3/2}\left[1+p_0(e^{1/4}-1)\right]>2^{3/2}
 \tag{SAG2}
\]
has these consequences.

**Theorem A, on the prescribed SQ list.** For every fixed \(u\ge2\), every subsequence \(R_j'\to\infty\) of this same list satisfying \(\delta_{R_j'}\to0\) obeys
\[
 \liminf_j E_{R_j'}(u)\ge T_{\mathcal S}.
 \tag{SAG3}
\]
For every fixed \(M<T_{\mathcal S}\), an eventual bound \(E_R(u)\le M\) on all remaining radii of \(\mathcal S\) therefore gives a positive eventual Binder floor on that list. Section 4 gives its finite-width quantitative value. It does not give that floor between SQ radii.

**Theorem B, a weaker consequence under an all-real response bound.** For every fixed \(u\ge2\) and finite \(M>0\), an eventual bound \(E_R(u)\le M\) for all real \(R\) forces
\[
 \limsup_{R\to\infty}\delta_R\ge D(u,M)>0.
 \tag{SAG4}
\]
One may find the witnessing radii on a deterministic geometric grid. They are not asserted to belong to \(\mathcal S\). Thus all-real \(\delta_R\to0\) would force \(\limsup_RE_R(u)=+\infty\). Theorem B neither gives \(\liminf_R\delta_R>0\) nor excludes collapse on a preassigned sparse list under an arbitrary bounded response. No bound on the actual \(E_R\) is proved by either theorem.

## 2. What the old SQ construction pays, with explicit constants

The actual SQ source uses the already proved critical logarithmic bubble bound and MMS:
\[
 \mathcal B_L:=\sum_{|z|_\infty\le L}G(z)^2
       \ge c_H\log(2+L),\qquad
 q(|z|_1)\le G(z)\le q(|z|_\infty),
 \quad q\text{ nonincreasing}.
 \tag{SAG5}
\]
H2 proves the first inequality for all real \(L\ge1\). Its proof sums the native three-dimensional Duminil-Copin--Panis inequality before Cauchy--Schwarz, using a uniformly bounded discrete Hardy operator. It is stronger than the primary paper's displayed lower bound for \(\mathcal B_L^2\), and is credited as an existing result here.

For completeness, set \(F(n)=(n+1)^{3/2}q(n)\). The exact shell count gives
\(\mathcal B_L\le26\sum_{n\le L}F(n)^2/(n+1)\).
If the finite limsup of \(F\) were smaller than \(\sqrt{c_H/26}\), division by \(\log L\) would contradict SAG5. An infinite limsup needs no such argument. Fix the same SQ \(\eta=\frac12\sqrt{c_H/26}>0\). SQ chooses once and for all integers \(n_j\to\infty\) and one finite \(A=C_{\rm rec}\ge1\) with
\[
 F(n_j)\ge\eta,\qquad
 F(r)\le A F(n_j)\quad(0\le r\le n_j),\qquad
 R_j=\lfloor n_j/16\rfloor .
 \tag{SAG6}
\]
If \(F\) is unbounded, its successive running records work with \(A=1\). If \(F\) is bounded, one uses indices with \(F(n_j)\ge\eta\) and \(A=(\sup_rF(r))/\eta\). The latter case does not require increasing records. Repeated, zero and any discarded initial radii are removed exactly as in SQ; the list remains unbounded. We keep this list rather than intersecting it with another scale selection.

For \(R=R_j\ge1\), abbreviate \(n=n_j\) and \(h=q(n)>0\). Then
\[
 \begin{aligned}
 16R&\le n<16(R+1),\qquad n+1\le16(R+1)\le32R,\\
 q(r)&\le A h\left(\frac{n+1}{r+1}\right)^{3/2}
       \quad(0\le r\le n),\\
 h&\ge\eta(n+1)^{-3/2}.
 \end{aligned}
 \tag{SAG7}
\]
The envelope includes \(r=0\) and the physical onsite spin. These are past-scale estimates based at the selected \(n_j\), not a future lower doubling assertion.

Define fixed constants
\[
 \begin{aligned}
 K_A&=A\left[26\,64^{3/2}
             +16^{3/2}(1+2\sqrt\pi)^3\right],\\
 p_0&=\frac{56e^{-3}}{K_A}\in(0,1),\qquad
 c_{\mathcal S}=\frac{8e^{-3/4}\eta}{32^{3/2}}>0 .
 \end{aligned}
 \tag{SAG8}
\]
They depend only on the original model's adopted SQ packet; no sharpness is claimed. We now prove
\[
 8e^{-3/4}hR^3\le H_R\le K_AhR^3,\qquad
 H_R\ge c_{\mathcal S}R^{3/2},\qquad R\in\mathcal S.
 \tag{SAG9}
\]

For the upper bound inside \(|z|_\infty\le R\), the shell cardinality is at most \(26(r+1)^2\), including the origin. Drop its Gaussian weight, apply SAG7 and sum:
\[
 \begin{aligned}
 \sum_{|z|_\infty\le R}G(z)e^{-|z|_2^2/(4R^2)}
 &\le26A h(32R)^{3/2}\sum_{r=0}^R(r+1)^{1/2}\\
 &\le26A\,64^{3/2}hR^3 .
 \end{aligned}
 \tag{SAG10}
\]
Indeed \(\sum_{r=0}^R(r+1)^{1/2}\le(R+1)^{3/2}\le(2R)^{3/2}\). Outside that cube, monotonicity gives
\(G(z)\le q(R)\le A16^{3/2}h\).
The one-dimensional decreasing Gaussian integral bound and tensorization give
\[
 \sum_{z\in\mathbb Z^3}e^{-|z|_2^2/(4R^2)}
 \le(1+2\sqrt\pi R)^3
 \le(1+2\sqrt\pi)^3R^3 .
 \tag{SAG11}
\]
Together these prove the upper half of SAG9. On the inner cube,
\(|z|_1\le3R\le n\), so \(G(z)\ge h\);
the Gaussian is at least \(e^{-3/4}\), and
\((2R+1)^3\ge8R^3\).
This proves the first lower bound. Inserting the last line of SAG7 and \(n+1\le32R\) proves the second. All the constants are independent of \(j\).

The fixed annulus
\(\mathscr A_R=\{z:R<|z|_\infty\le2R\}\)
contains
\((4R+1)^3-(2R+1)^3=56R^3+36R^2+6R\)
sites. For every one of them, \(|z|_1\le6R\le n\), hence \(G(z)\ge h\), and its Gaussian weight is at least \(e^{-3}\). Dividing its contribution by the just-proved upper bound for \(H_R\) gives the paid original displacement mass
\[
 \boxed{\quad \mu_R(\mathscr A_R)\ge p_0,
       \qquad R\in\mathcal S.\quad}
 \tag{SAG12}
\]
This is a deterministic covariance-mass statement. There is no current event, conditional source change or new favorable scale selection. SQ/SB already supplied the macroscopically spread covariance packet; the new use below is its magnetic threshold consequence.

## 3. The inherited all-real width bridge and the retained convolution

For every fixed real \(a>1\), set
\[
 \begin{aligned}
 \theta(a)&=\frac3{4a^2-1},&
 L_a&=(2a)^{12(1-\theta(a))},&
 B_a(u)&=\frac{u^2}{3}L_a,\\
 \kappa(a)&=\left(\frac{2a^2}{1+a^2}\right)^{3/2},&
 b(a)&=\sqrt{\frac{1+a^2}{2}},&
 c_a&=\frac{a^2-1}{4(1+a^2)},\\
 \eta_R^{\rm lat}&=\sum_{k\in\mathbb Z^3\setminus\{0\}}
                         e^{-\pi^2R^2|k|_2^2},&
 \mathfrak q_R&=\frac{[1-\eta_R^{\rm lat}]_+}{1+\eta_R^{\rm lat}}
                       \longrightarrow1 .
 \end{aligned}
 \tag{SAG13}
\]
The exact frozen GWT proof, with its original half-Binder normalization, supplies for all real \(R\ge1\)
\[
 E_R(u)\ge\frac{C_{R,aR}}{C_R}
                   -B_a(u)\delta_R^{\theta(a)} .
 \tag{SAG14}
\]
Neither \(aR\) nor \(2aR\) needs to be in SQ. This all-real scope is essential.

Here is the retained mechanism, to specify precisely which upstream theorem is used. On a finite free graph and for \(0\le f\le v\le1\), finite sitewise GHS makes
\(d_x=h\sum_yv_yG_H(x,y)-E_{H,hv}\sigma_x\)
nonnegative. Therefore
\(\sum_xf_xd_x\le\sum_xv_xd_x
=hC_v-M_v(h)\).
The uniform plus-state envelope bounds the weighted mean above by \(W_fm(h)\). The finite Lee--Yang remainder paid in MR/GWT gives
\(hC_v-M_v(h)\le h^3\delta_vC_v^2/3\).
Use \(f=w_R,v=w_{aR}\), then take the fixed-\(R,a,h\) free-box and summable-source limits before substituting \(h=u/\sqrt{C_R}\).

The remaining all-real estimate is also exactly GWT's. Zero-field \(-U_4\) is a positive measure on ordered physical four-tuples, including repeats. The Gaussian identity
\(w_{aR}=w_R^\theta w_{2aR}^{1-\theta}\)
and Hölder give
\[
 \delta_{aR}C_{aR}^2
 \le(\delta_RC_R^2)^\theta
      (\delta_{2aR}C_{2aR}^2)^{1-\theta}.
 \tag{SAG15}
\]
The two factors of 2 in the half-Binder deficits cancel exactly. Use \(\delta_{2aR}\le1\), and the all-alias positive-spectrum estimate
\(C_{sR}\le s^6C_R\) for every real \(s\ge1\), with \(s=2a\). This gives the error in SAG14. No stronger unproved normalization, power law or SQ estimate at a widened radius is inserted.

We retain more of GWT's exact displacement convolution than its final scalar lower bound. Completing the square and applying Poisson summation give
\[
 \begin{aligned}
 A_{R,aR}(z)&:=\sum_xw_R(x)w_{aR}(x+z)\\
 &=\pi^{3/2}R^3\kappa(a)
       e^{-|z|_2^2/[2(1+a^2)R^2]}
          [1+\varepsilon_{R,a}(z)],\\
 A_{R,R}(z)&=\pi^{3/2}R^3
       e^{-|z|_2^2/(4R^2)}[1+\varepsilon_{R,1}(z)],\\
 |\varepsilon_{R,a}(z)|&\le\eta_R^{\rm lat},\qquad
 |\varepsilon_{R,1}(z)|\le\eta_R^{\rm lat}
       \quad(z\in\mathbb Z^3).
 \end{aligned}
 \tag{SAG16}
\]
Indeed the completed-square variance is
\(a^2R^2/(1+a^2)\ge R^2/2\);
every nonzero reciprocal-lattice term is bounded by the one in SAG13, uniformly in the displacement phase. This is not a central-cell approximation. Nonnegative \(G\), finite Gaussian sums and SAG16 yield both exact-scope lower bounds
\[
 \boxed{\quad
 \frac{C_{R,aR}}{C_R}
 \ge\kappa(a)\mathfrak q_R
       \frac{H_{b(a)R}}{H_R}
 =\kappa(a)\mathfrak q_R
       E_{\mu_R}e^{c_a|z|_2^2/R^2}.
 \quad}
 \tag{SAG17}
\]
The equality after the lower bound is an identity of Gaussian sums. It is not an assertion that the lattice errors in SAG16 vanish at finite \(R\).

All volume passages used above fix \(R,a,h\) first. The spins are bounded and \(\sum w_s<\infty\) at each fixed width \(s\), so finite source cutoffs and free outer boxes recover the full original moments and fixed-field tilted means. The Fourier and displacement expressions belong to that restored stationary state. Their absolutely convergent Gaussian sums are taken there. Only subsequently do the real radii or the selected SQ radii tend to infinity. There is no positive-field covariance comparison under a change of spin couplings, and no derivative of an infinite homogeneous susceptibility is used.

## 4. Strict threshold on the unchanged SQ branch

For \(R\in\mathcal S\), \(c_a>0\), and \(z\in\mathscr A_R\), one has
\(|z|_2^2/R^2>1\).
On the complement the exponential in SAG17 is at least one. Thus SAG12 gives
\[
 E_{\mu_R}e^{c_a|z|_2^2/R^2}
 \ge1+p_0(e^{c_a}-1).
 \tag{SAG18}
\]
Define the fixed-width threshold
\[
 T_{\mathcal S}(a)
 =\kappa(a)[1+p_0(e^{c_a}-1)].
 \tag{SAG19}
\]
It increases with \(a>1\) and tends to the finite \(T_{\mathcal S}\) in SAG2. Combining SAG14, SAG17 and SAG18 proves the quantitative statement
\[
 \boxed{\quad
 E_R(u)\ge\mathfrak q_RT_{\mathcal S}(a)
                    -B_a(u)\delta_R^{\theta(a)},\qquad
 \delta_R\ge
 \left(
   \frac{[\mathfrak q_RT_{\mathcal S}(a)-E_R(u)]_+}
        {B_a(u)}
 \right)^{1/\theta(a)}
 \quad(R\in\mathcal S).\quad}
 \tag{SAG20}
\]

Fix \(a\) first. On a stipulated collapse subsequence of SQ,
\(\mathfrak q_R\to1\) and \(B_a(u)\delta_R^\theta\to0\).
Hence its \(\liminf E_R(u)\) is at least \(T_{\mathcal S}(a)\). Now let \(a\to\infty\) only in these already obtained numerical lower bounds. This proves SAG3. It does not choose \(a=a(R)\), interchange a limit with the error term, or claim uniform control of that term as \(a\to\infty\).

If \(E_R(u)\le M<T_{\mathcal S}\) on the SQ tail, choose one finite \(a>1\) with \(T_{\mathcal S}(a)>M\). At all sufficiently large radii of this list,
\(\mathfrak q_RT_{\mathcal S}(a)\ge[T_{\mathcal S}(a)+M]/2\).
Equation SAG20 gives the explicit positive lower bound
\[
 \delta_R\ge
 D_{\mathcal S}(u,M,a)
 :=\left(\frac{T_{\mathcal S}(a)-M}{2B_a(u)}
   \right)^{1/\theta(a)}
 \quad(R\in\mathcal S\text{ sufficiently large}).
 \tag{SAG21}
\]
As with the untruncated lower bound in SAG20, a value larger than one would say that the proposed upper-response premise is inconsistent with the original \(\delta_R\le1\). No feasibility premise is silently added. The constants can be kept smaller if a bound in \((0,1]\) is desired.

The same proof applies to a stipulated subsequence of SQ on which the response upper bound is eventual. It never promotes that subset's conclusion to the complete list or all real radii. Neither a new sequence intersecting several favorable sets nor a change of the full Gaussian normalization occurs.

## 5. Arbitrary bounded response gives only a subsequential all-real conclusion

This section uses the already paid high points in SAG9, not an unproved lower doubling estimate. The function \(R\mapsto H_R\) is nondecreasing by its defining positive Gaussian sum.

Fix any \(b>1\), any base \(R_*\ge1\), and \(0<\gamma<3/2\). There are infinitely many integers \(k\ge0\) such that, at \(r_k=R_*b^k\),
\[
 H_{br_k}\ge b^\gamma H_{r_k}.
 \tag{SAG22}
\]
Otherwise this ratio is smaller than \(b^\gamma\) for every sufficiently late grid step. Iteration gives \(H_{r_k}\le C r_k^\gamma\) on the grid. For an arbitrary large \(R\), choose its first grid point \(r_k\ge R\), so \(r_k<bR\); monotonicity gives \(H_R\le Cb^\gamma R^\gamma\). This contradicts SAG9 on the original unbounded SQ list, since \(3/2-\gamma>0\). The same contradiction would follow under an eventual nonstrict grid upper bound, so the displayed weak inequality is sufficient.

Now suppose \(E_R(u)\le M<\infty\) for all sufficiently large real \(R\). Fix \(0<\gamma<3/2\). Choose one sufficiently large finite \(b>1\), put \(a=\sqrt{2b^2-1}>1\), and arrange
\[
 K:=\kappa(a)b^\gamma>M,\qquad
 D(u,M,b,\gamma)
 =\left(\frac{K-M}{2B_a(u)}\right)^{1/\theta(a)}>0 .
 \tag{SAG23}
\]
This is possible since \(\kappa(a)\to2^{3/2}\) while \(b^\gamma\to\infty\). At infinitely many sufficiently large grid radii from SAG22, use SAG14 and SAG17, and then \(\mathfrak q_RK\ge(K+M)/2\), to get
\[
 \delta_{r_k}\ge D(u,M,b,\gamma)>0.
 \tag{SAG24}
\]
Taking any one such fixed choice proves Theorem B. All parameters are fixed before the unbounded witnessing radii are used. No program finds these radii; their infinitude is an analytic consequence of the growth contradiction. Their construction involves only the deterministic covariance and grid, not observed spins or currents.

The bound on \(E\) must cover these witnessing radii. A bound only on the prescribed SQ list does not do so. Conversely, a hypothetical collapse only along SQ can coexist with the logical conclusion SAG24 on other radii; this proof supplies no contradiction in that case. The new result is a positive limsup under an all-real bounded response, not an all-real Binder floor.

## 6. The remaining fixed-scale growth question

For any proposed collapse sequence \(R_j\to\infty\) and any fixed \(a>1\), SAG14 and SAG17 retain the actual interface
\[
 E_{R_j}(u)\ge
 \kappa(a)\mathfrak q_{R_j}\frac{H_{b(a)R_j}}{H_{R_j}}
 -B_a(u)\delta_{R_j}^{\theta(a)} .
 \tag{SAG25}
\]
An eventual response bound \(M\) on that sequence therefore implies
\(\limsup_j H_{b(a)R_j}/H_{R_j}\le M/\kappa(a)\).
To exclude every finite \(M\) on that same preassigned collapse sequence by this route, one would need stronger growth of these fixed-multiplier ratios as the multiplier is increased. SAG18 supplies a uniform, strictly positive annular increment on SQ, but its present numerical lower bound has the finite limit in SAG2. Theorem B supplies large ratios at some other radii. These are different quantifiers.

The fully read native DCP inequality underlying H2 is valid at the original critical point, with its sharp length infinite. H2's all-real logarithmic bubble bound is paid; its annular estimate retains the small-scale history and only removes it in its stated power-separated regime. Neither of those displayed conclusions is a lower susceptibility doubling theorem at every fixed ratio. The ADC regular-annulus theorem directly checked here supplies many regular dyadic scales in its stated range \(n^\alpha\le N\), \(\alpha>2\), rather than one at every fixed-ratio interval. The author's earlier complete VE intake supplies positive logarithmic-density variance recurrence, not a uniform all-tail \(C_R\gtrsim R^{9/2}\). No stronger unpublished or unread refinement is presumed absent; none is being used as a premise here.

In particular this manuscript proves no eventual two-sided covariance power, no regular variation and no uniform \(H_{bR}/H_R\) lower power on all real \(R\). It also does not manufacture a critical counterexample from these limitations. The actual homogeneous response upper bound remains an independent missing input. Even a positive Binder result would leave the original fixed pure-power normalization, full field convergence and uniqueness on all real meshes, complete Osterwalder--Schrader and clustering properties, and conformal/Mobius-special-conformal covariance to be established.

## 7. Exact sources, reading boundaries and author history

All repository objects below are in TheorySwampland/ising-model. P333 means research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/; P332 is this unit's corresponding 3.3.2 prefix. Metadata refer to whole actual UTF-8 bodies. SHA256 and Git identities were recomputed from the full fetched text; reading scopes are separately stated.

| Source | Actual Git blob; bytes / LF; SHA256 | Actual use and reading |
|---|---|---|
| GWT exact frozen raw, proposed P332/work/gaussian-width-magnetic-threshold.md | 05ffae8efc704aa7370eca342a5a1e0f73ff1a46; 24577 /346; 86879c96da36ae30757683eda0e5a6ed3cb0f42cab72db1a2fff4206628de24e | Complete author reading and actual readback retained: actual fetch 14:08:19, whole346LF read14:08:31. GWT13,18–24 are the directly used all-real bridge, positive fourth measure, width comparison and convolution. This writer and root are its authors. Its later independent review or publication is not certified here. |
| P333/work/square-root-plane-contacts.md, SQ | 77a199ed444beac95363118679e9e1748b455c94; 12087 /245; 9f6670858ea3e5181897a00895592d17d6bf17068bdbf47c244c61ecf7d1dcc5 | Fresh complete LF1–245 read. SQ5–SQ14 supply the actual old scale packet; the later current contact theorem is not a premise of this manuscript. |
| P333/work/review-square-root-plane-contacts.md | 5d845ba5555fd2cf83a6674e034d99c01c8c61fc; 17276 /274; 697f66fd08324152515a9fc8899f52ab1498518811db0b3c7193c387ddb8271f | Fresh complete LF1–274 read, including the disclosed preconstruction role of that source reviewer. Source intake only, no new vote. |
| P333/work/critical-bubble-hardy-growth.md, H2 source | fc7b6a9e885b49b49d32bb7dbfece789aa22b1da; 10546 /264; 3ee408346c6e3a7f8882b1a16e6b8a5f4cb12cc6a6f82d516772c6e71fc33669 | Fresh complete LF1–264 read. The used input is H2; its Hardy proof and the separate annular-history scope were directly reconstructed. |
| P333/work/review-critical-bubble-hardy-growth.md | 1ac8e108bdd66cf4eb26aabae48a1ec70af15276; 17201 /374; eb0e9f21c17d3082131113f2e1d7cc3785827ce571db237daff74fa3b6529b25 | Fresh complete LF1–374 read. Its disclosed earlier construction exposure and its spectral/source boundaries are preserved; no additional review vote. |

The complete SQ/H2 source reads and their reviews were completed by 2026-10-09 14:27:04 UTC; fresh full path fetches at the fixed checkpoint matched the already read SQ, H2 and H2-review bodies at14:29:12. The SQ review was itself fetched from that exact checkpoint. All source units stayed read-only.

For bounded overlap/navigation, I fetched and hashed SB, P333/work/square-root-scale-binder-cubic.md, b8d267416c47a9aa9f248b79839e96772333d1fd, 24761 B/380LF, SHA256 e23bb590476602c9f656b9aeaf8c5a309a06536a4839b2d01203e6120028b826, and read only LF1–132. I also fetched P332/work/natural-plane-continuum-operator-compactness.md, d8fa13ca3019913f8e2e4cbc9495f4cec8d6099a, 35669 B/373LF, SHA256 f695b7119384ff80a4d8c26b7c78c89049501e505727fdca5feb251adc354829, and read LF1–140 and315–373. Their earlier SQ Gaussian-envelope and continuum-source results receive their own credit. Neither whole later proof or review was newly audited here, and neither is an extra premise in SAG9–SAG24, which were derived directly from SQ and GWT.

The retained earlier complete VE source is P332/work/variance-density-envelope.md, blob e4d63ad019252def59647351b0bc8caa105bda5d, 15612 B/397LF, SHA256 88e2966606bba80dcbcc6ce57a9d3f562bc8d10ce2abacdeb2b1287d1fb09e75; its complete review is6b4be6a806115ad2a5baec4053527144ee73ea52, 16371 B/253LF, SHA256 e34422b6d49b1fb63927f22433711346ecc5d5f480f60e8412413c4507d0498b. The complete earlier intake ended13:29:32. This task reread VE LF1–170/331–397 and review LF45–130 for its all-real versus density scope; it did not rerun that complete review or adopt its theorem as a new premise here.

Primary reading was limited and explicit. I directly reopened Duminil-Copin--Panis, official https://arxiv.org/html/2404.05700v2, version10January2025: model/free-state definition, MMS, sharp length and critical endpoint, Theorem1.3 with its complete derivation, Theorem1.8/Remark1.9, and the full Ising proof of Theorem1.2. Actual PDF-renderer-independent HTML reading covers LF33–157,163–180,215–428; the substantive Ising proof ends at423. I did not read all of the later Griffiths--Simon extension. The positive measure for an isolated off-axis spectral matrix element in the primary footnote is not independently assumed: H2's adopted numerical inequality retains the existing positive-quadratic spectral repair recorded in its complete source and review.

I also directly reopened Aizenman--Duminil-Copin, official https://arxiv.org/html/1912.07973v4, actual HTML LF797–994. This includes Theorem5.6, Lemma5.7/Corollary5.8, Proposition5.9/Remark5.10, and Definition5.11/Theorem5.12 with their displayed proofs. The known prefactor/spectral cautions discussed by the actual VE and H2 sources remain explicit. No corrected statement was replaced with an unreviewed printed shortcut. This is not a full primary-paper or original-MMS audit, and no screenshot pixels are claimed.

The new proof is the original annular displacement mass inserted into the retained GWT convolution, plus the separately quantified geometric-grid consequence. SQ's construction, H2's bubble theorem, SB/NKO's existing spread-out covariance ingredients and GWT/MR's width-response bridge keep their prior provenance. Root received the new author's formula synopsis and accepted a later reviewer role without supplying these constructions or corrections; that review remains a future act. The writer's separate HRB author acceptance is unrelated and gives no vote here. No formulas were sent to GWT's independent reviewer current_core.

No mathematical program, numerical experiment, graph enumeration or theorem checker was used. Operations were source retrieval, text reading, hand derivation and textual identity/backup bookkeeping. AGENTS2 was not read. No repository object, path, tree, commit, ref or Forum was created or changed for this manuscript. The full author text, its independent complete backups, any subsequent prefreeze revisions and their exact history must be retained before preservation. Later freeze, independent review, canonical navigation and publication require their own actual receipts. This final paragraph records the original author freeze and its then-current source/execution scope. The exact raw was subsequently saved as eec50c11cd3ccd9bb5aa3b4556b342a1c6b81b85 and fully read back at 2026-10-09 14:41:23 UTC. Its separately actual complete raw-review prefix is 16d02ba2decf5f48a49696009509d937c78c674a, 23596 B /176 literal LF, SHA-256 b241774799126b1e126d3442f085c4126a2f1f1153fe886848f5f62dc28648e9, read back at 2026-10-09 14:55:48 UTC. Canonical binding and repository path/tree/commit/ref publication are distinct later operations. No later theorem is inserted as a premise of the frozen proof.
