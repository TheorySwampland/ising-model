# Independent review: susceptibility record scales

Ising 3.3.7, batch 003. Reviewer: modular_geometry. The complete [response-scales manuscript](../work/response-scales.md) was read at its first freeze. Two wording changes were inspected separately, approving the earlier manuscript SHA256 685a8c99fc29f44a0e1d5a8e4612da5a489ae22c79f991d955cb274f76255c3c. The final addition of Section 5, RS14–RS18, was then independently checked as a bounded new argument; previously approved sections were not re-audited.

**Approved final manuscript SHA256:**

    30f667d266670bafc7350e785a65fd49686421c8bc5a1502dc3f0d0e2497808f

**Verdict:** RS3–RS6 and the final bridge RS14–RS18 are proved for the specified infinite critical free Ising state and the declared Gaussian positive source. The record-scale argument needs no unproved static exponent, power envelope or infrared estimate. The final bridge further gives vanishing absolute covariance integral on every subdiffusive time sequence along these scales. It localizes the unresolved fourth deficit to the remaining time tail; it supplies no lower deficit gap. The manuscript's subsequence and normalization limitations remain necessary.

## Review boundary

The adopted
[unit 2 dynamic-block-corrector](https://github.com/TheorySwampland/ising-model/blob/dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef/research/critical-3d-ising-conformal-limit-2/msg/dynamic-block-corrector.md),
blob ac8e8df0931bf1ad1326946cf841ab0552e9ba9e, was already checked in this batch from its conditional projections through equations (3)–(20). In particular, the reviewer had verified the energy-loss constant 36, the positive polynomial, coordinate support and equilibrium-pairing cancellation, the two distinct block localizations, and the susceptibility version of the stationary estimate. Those calculations were not repeated here. The independent audit below concerns the new source normalization, passage to the infinite Gaussian weight, shell estimate and scale selection.

The same rate-one heat-bath form acts in both notes. The adopted estimate is used as a bound for that closed reversible form on actual cylinder functions. It does not require importing a finite-volume gap theorem or identifying a different proposed limiting dynamics.

## 1. Source normalization and the response law

For each fixed real \(N\ge1\), the Gaussian weight \(w_N\) is summable. The positive variance \(V_N\) is finite, and its normalized coefficient sequence \(a_N\) belongs to both \(\ell^1\) and \(\ell^2\). Its source \(Y_N\) is bounded as a function of the spins and has mean zero and variance one.

The exact identity RS2 is the previously reviewed positive-source time identity. It is applied with this same variance normalization. In particular no factor of two is lost when the peer's increment estimate is converted: stationarity gives

\[
 E|Y_N(\sigma_t)-Y_N(\sigma_0)|^2
 =2\langle Y_N,(I-P_t)Y_N\rangle.
\]

An unspecified numerical constant in the peer bound absorbs this factor, while the bare bound RS9 retains its exact normalization.

For fixed \(m,t,N\), truncate the coefficients in finite boxes. Their \(\ell^1\) tails control the sup norm of the difference of observables. Thus both observables converge in \(L^2\), and contraction of \(P_t\) passes the quadratic form \(\langle F,(I-P_t)F\rangle\) to the limit. The coefficient \(\ell^2\) norms also converge. This verifies the use of RS8 for \(Y_N\). It requires neither convergence of growing-box Gibbs dynamics nor an infinite-volume Poisson inverse.

The Gaussian variance bound was checked directly. In

\[
 V_N=\sum_zG(z)\sum_xw_N(x)w_N(x+z),
\]

all summands are nonnegative. For \(|z|_\infty\le\lfloor N\rfloor\), restriction to \(|x|_\infty\le\lfloor N\rfloor\) yields at least a constant times \(N^3\) terms. The two Gaussian factors have absolute positive lower bounds there: \(|x|^2\le3N^2\) and \(|x+z|^2\le12N^2\). Therefore

\[
 V_N\ge cN^3\chi_{\lfloor N\rfloor}.
\]

The product of three elementary one-dimensional Gaussian sums gives
\(\sum_xw_N(x)^2\le CN^3\). Dividing proves the last part of RS10. These constants are independent of every real \(N\ge1\), not only integer \(N\).

Choose \(m=\lceil\sqrt{1+t}\rceil\). Then \(1+t/m^2\le2\). Combining the inherited susceptibility bound with RS10 and RS2 yields the third entry of the minimum in RS3. The bare form bound supplies its second entry, and the probability bound supplies its first. The constants are independent of \(N,t\); no susceptibility regularity has been assumed.

## 2. Critical shell counting keeps the boundary conditions correct

The critical finite-set input is exactly RS11:

\[
 \varphi_{\beta_c}(S)
 =\tanh\beta_c
   \sum_{\substack{x\in S,\ y\notin S\\x\sim y}}
      \langle\sigma_0\sigma_x\rangle^{\mathrm f}_{S,\beta_c,0}
 \ge1.
\]

The definition and threshold equality in
[Duminil-Copin–Tassion, arXiv:1502.03050v3](https://arxiv.org/pdf/1502.03050)
were already inspected during the preceding source audit; the implication at criticality is also immediate from continuity of each finite quantity. If it were strictly below one for some finite \(S\) at \(\beta_c\), continuity would preserve that strict inequality at a larger parameter, contradicting equality of the finite-set threshold and \(\beta_c\).

For \(S=[-r,r]^3\cap\mathbb Z^3\), each inside endpoint of a crossing edge is on the shell \(|x|_\infty=r\). Each appears at most six times. Ferromagnetic volume monotonicity gives

\[
 \langle\sigma_0\sigma_x\rangle^{\mathrm f}_{S,\beta_c,0}
 \le G(x)
\]

in the prescribed infinite free state. Thus RS11 gives the shell lower bound \(1/(6\tanh\beta_c)\). The shells \(r=1,\ldots,R\) are disjoint, and \(G(0)=1\), proving RS12 exactly.

This derivation does not replace the finite free correlation by a periodic one and does not presume a plus/free susceptibility identity. It works directly from the finite-set criterion and volume monotonicity. Only this linear lower bound, not an upper bound or a critical exponent, is required for the scale choice.

## 3. The record scales and all-time statement

Fix \(0<\eta<1\) and set \(b_N=\chi_N/N^\eta\) on positive integers. RS12 proves

\[
 b_N\ge cN^{1-\eta}\longrightarrow\infty.
\]

Consequently there are arbitrarily large strict records. Choosing their locations in increasing order produces an unbounded integer sequence \(N_k\). For every integer \(1\le r\le N_k\), the record definition gives

\[
 \chi_r/\chi_{N_k}\le(r/N_k)^\eta.
\]

This is not inferred from monotonicity of \(b_N\), which is not known or needed. It is the exact property of the selected locations.

For \(m=\lceil\sqrt{1+t}\rceil\le N_k\), substitution into RS3 proves the nontrivial branch of RS4. For \(m>N_k\), increasing \(C_1\) to at least one makes the second entry of the minimum exceed one, so the ordinary probability bound proves the other branch. Therefore the formula holds simultaneously for all \(t\ge0\) at each selected scale.

If \(t_k\ge0\) and \(t_k=o(N_k^2)\), then

\[
 \frac{\lceil\sqrt{1+t_k}\rceil}{N_k}
 \le\frac{\sqrt{1+t_k}+1}{N_k}\longrightarrow0,
\]

which proves RS5. For fixed \(s>0\), the same ratio with \(t=sN_k^2\) converges to \(\sqrt{s}\). Continuity of the displayed minimum yields RS6.

RS6 also implies RS5 by monotonicity of distribution functions and then letting fixed \(s\downarrow0\). Its specified power bound is quantitatively stronger than RS5 alone; the manuscript's final wording correctly calls it an additional quantitative statement rather than an equivalence. The final manuscript also explicitly restricts the time sequence to be nonnegative.

For sufficiently small fixed \(s_0>0\), \(C_1s_0^{\eta/2}<1/2\). Thus the conclusion about at least half of the response mass lying beyond \(s_0N_k^2\), asymptotically along the selected scales, follows. No upper time tightness or nontrivial dynamical limit follows from this argument.

## 4. What the result adds and what it leaves open

The previous bare estimate guaranteed vanishing when \(t_N=o(\chi_{\lfloor N\rfloor})\). The new argument supplies all nonnegative \(t_k=o(N_k^2)\) on susceptibility record scales in the actual state, without assigning an exponent to \(\chi\). The original Gaussian probe and its exact positive-source law are retained throughout. The new inference is the record-scale extraction and source-law application; the polynomial correction itself is correctly credited to the peer.

No bound on the ratio of successive record locations is proved. There is no interpolation to all real mesh sizes. The Gaussian probe is normalized by its actual variance, not the fixed pure power required by the full problem. A statement about the time marginal alone gives no sign for the configuration covariance in the fourth-deficit identity, now numbered RS17. The final Section 5 adds moment control from the chord coupling, which does give an early-time bound as reviewed below; it still supplies no negative gap for the remaining tail expectation.

No numerical test is needed for this short analytic scale-selection argument. The final manuscript has no outstanding requested mathematical repair. This review writes only its own record and does not alter the author's proof.

## 5. Addendum: the new absolute-integral bridge

This addendum reviews only the final Section 5, equations RS14–RS18, at the approved hash above. The exact positive-source joint law, its chord identity, the fourth-deficit identity and the coefficientwise Lee–Yang Gaussian moment bound were established in the preceding batch. The present check concerns their new composition, including the two probability spaces and all constants.

For fixed \(N\), write \(Y=Y_N\), \(a=a_N\), and \(R_s=R_{N,s}\). The Gaussian coefficient sequence is in \(\ell^1\), so \(Y\) is bounded for this fixed \(N\). Summing the two marks of the joint law gives
\[
 \mathbb Q_N(d\sigma,ds)=\mu(d\sigma)R_s(\sigma)\,ds,
 \qquad R_s\ge0,\qquad \int_0^\infty E_\mu R_s\,ds=1.
\]
Here \(Y\) in an expectation under \(\mathbb Q_N\) denotes the endpoint observable \(Y(\sigma)\), whose law need not equal its equilibrium law. Since \(E_\mu Y^2=1\),
\[
 C_N(s)=E_\mu[R_s(Y^2-1)].
\]
The boundedness of \(Y\) and total mass one justify Fubini for this signed integrand. They prove RS14 directly, without a pointwise sign assumption or an interchange of an infinite-volume Poisson inverse.

On the extension by the independent uniform chord variable \(U\), the previously proved zero-bias identity gives
\[
 E_{\mathbb Q_N\otimes U}(Y^\star)^4
 =\frac{E_\mu Y^6}{5}\le3.
\]
The inequality uses the actual coefficientwise Lee–Yang moment bound, not an inference from a pointwise moment-generating-function inequality. The single selected spin changes the endpoint by at most \(2\epsilon_N\), hence
\[
 \|Y\|_{L^4(\mathbb Q_N)}
 =\|Y\|_{L^4(\mathbb Q_N\otimes U)}
 \le\|Y^\star\|_{L^4(\mathbb Q_N\otimes U)}
       +2\epsilon_N
 \le3^{1/4}+2\epsilon_N.
\]
The endpoint is independent of the added interpolation variable, which explains the equality of its two norms. Taking the \(L^2\) triangle inequality for \(Y^2-1\) proves the exact displayed \(K_N\) in RS15. Also,
\[
 1=\sum_{x,y}a_xa_yG(x-y)\ge\sum_xa_x^2\ge\epsilon_N^2,
\]
by nonnegative coefficients and ferromagnetic correlations. RS10 gives \(\epsilon_N\to0\), so the constants are uniformly bounded in the same original model.

Positivity of \(R_s\), followed by Tonelli and Cauchy–Schwarz under the joint law, yields
\[
 \begin{aligned}
 \int_0^t|C_N(s)|\,ds
 &\le \int_0^t E_\mu[R_s|Y^2-1|]\,ds\\
 &=E_{\mathbb Q_N}[|Y^2-1|\mathbf1_{\{\mathcal T\le t\}}]\\
 &\le K_N\sqrt{\mathbb Q_N(\mathcal T\le t)}.
 \end{aligned}
\]
This verifies the stronger absolute-integral form of RS16. In particular the argument does not rely on cancellation between positive and negative times. Combining it with the already approved RS4 proves vanishing on every nonnegative \(t_k=o(N_k^2)\).

Finally the configuration marginal of the joint law is \(T_N\mu\), with \(E_\mu T_N=1\). Thus the earlier exact identity reads
\[
 D_N=-3E_{\mathbb Q_N}(Y_N^2-1)+2B_N.
\]
Splitting this expectation on \(\{\mathcal T\le t\}\) and its complement gives
\[
 D_N+3E_{\mathbb Q_N}[(Y_N^2-1)\mathbf1_{\{\mathcal T>t\}}]
 =2B_N-3J_N(t).
\]
This proves RS18 with exactly the coefficients \(2\) and \(3\). The bound
\(B_N\le\epsilon_N^2\le C/(N^3\chi_{\lfloor N\rfloor})\)
follows from the prior marked-source identity and RS10. Substitution of RS4 therefore gives the stated error of order
\[
 B_{N_k}+
 \left[\frac{\lceil\sqrt{1+t}\rceil}{N_k}\right]^{\eta/2},
\]
with a constant independent of \(k,t\). For \(t=t_k=o(N_k^2)\) it tends to zero.

The conclusion determines where a potential fourth-deficit contribution must survive in time. It does not determine the sign or a nonzero magnitude of the remaining expectation. No static non-Gaussianity, full-mesh convergence, pure-power normalization or conformal covariance is inferred from this addendum. No outstanding mathematical repair was found in RS14–RS18.
