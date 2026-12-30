# A quantitative mixed DLR identity for Gaussian dilation

Ising **3.3.7**, batch **042**, 2026-10-13 UTC.
Mathematical contributors: **root + audit033**. Author candidate **v1**; complete independent noncontributor review **pending**.
The original non-Gaussian conformal-limit problem remains **OPEN**.

## 1. The original law and the narrow new statement

All expectations are in the prescribed zero-field, critical, nearest-neighbor free Ising state on the full cubic lattice. Every unordered physical edge has exponent coefficient \(\beta_c\). Put
\[
 G(x)=\mathbb E[\sigma_0\sigma_x],\qquad
 m_x=\tanh\!\left(\beta_c\sum_{z\sim x}\sigma_z\right),\qquad
 D_x=\sigma_x-m_x,\qquad v_x=1-m_x^2,
 \qquad \nu=\mathbb Ev_0.
 \tag{QMS1}
\]
The finite coupling and six-neighbor geometry give
\(\operatorname{sech}^2(6\beta_c)\le\nu\le1\).
Define the fixed local even observable
\[
 b_x=1-\sigma_xm_x,\qquad \mathbb Eb_x=\nu,\qquad |b_x|\le2.
 \tag{QMS2}
\]
Here \(b_x\) is an observable, not a field or a normalization constant. It is the instantaneous heat-bath carré-du-champ density used in the existing own SB proof.

For every real \(N\ge1\), set
\[
 w_N(x)=e^{-|x|^2/(2N^2)},\quad
 V_N=\mathbb E\left(\sum_xw_N(x)\sigma_x\right)^2,\quad
 a_x=\frac{w_N(x)}{\sqrt{V_N}},\quad
 Y_N=\sum_xa_x\sigma_x,\quad t=\log N.
 \tag{QMS3}
\]
Write a dot for \(\partial_t\), and introduce
\[
 k_N=\tfrac12\dot{\log V_N},\qquad
 q_x=\frac{|x|^2}{N^2},\qquad
 r_x=\dot a_x=(q_x-k_N)a_x,\qquad
 R_N=\dot Y_N=\sum_xr_x\sigma_x.
 \tag{QMS4}
\]
These are the same Gaussian normalization and actual dilation variable used in the earlier .3.2 Gaussian law-flow notes. No auxiliary spectral-energy random variable replaces \(R_N\).

The coefficient and force normalizations are
\[
 A_N=\sum_xw_N(x)^2,\qquad S_N=\sum_xa_x^2=A_N/V_N,
 \qquad d_N=\nu S_N,\qquad
 T_N=\frac{\sum_xa_xD_x}{d_N}.
 \tag{QMS5}
\]
For a fixed \(N\), all coefficient families are in \(\ell^1\), and all displayed spin sums are bounded random variables. In the already constructed rate-one heat-bath notation, \(T_N=HY_N/d_N\); the proof below needs only the local conditional identity, not a new construction or limit of that generator.

**Theorem QMS.** There is a finite constant \(C\), depending only on the fixed original model and Gaussian profile, such that, for every real \(N\ge1\),
\[
 \left|\kappa_4(T_N,R_N,Y_N,Y_N)\right|\le \frac C N.
 \tag{QMS6}
\]
Consequently, if \(B_N=3-\mathbb EY_N^4\), then
\[
 \boxed{\quad
 \left|\dot B_N-
 4\,\mathbb E[(T_N-Y_N)R_N(Y_N^2-1)]\right|
 \le \frac C N.
 \quad}
 \tag{QMS7}
\]
The force in QMS7 can equivalently be replaced by
\[
 P_N=\mathbb E[T_N-Y_N\mid Y_N,R_N].
 \tag{QMS8}
\]
This is an unsmoothed **joint** conditional projection. It is not the scalar projection conditioned only on \(Y_N\).

For all real \(M\ge N\ge1\), the same constant, enlarged if needed, gives the integrated interface
\[
 \boxed{\quad
 \left|B_M-B_N-
 4\int_N^M
  \mathbb E[P_sR_s(Y_s^2-1)]\,\frac{ds}{s}\right|
 \le C\left(\frac1N-\frac1M\right).
 \quad}
 \tag{QMS9}
\]
The integral may use \(T_s-Y_s\) instead of \(P_s\), so no jointly chosen version of conditional expectations in \(s\) is required.

There is no H2, fixed scaling exponent, Gaussian tangent or limiting density premise. The new statement is the explicit mixed cubic/contact identity and its quantitative unsmoothed joint-force consequence. The underlying \(N^{-1}\) even-local averaging, scalar DLR score estimates, exact Gaussian spectral method, and integrable error in the earlier smoothed entropy identity are prior results, credited in §8. QMS7–9 do not supply a sign or absolute-integrability bound for the force term.

## 2. Uniform variance and fourth-moment bounds at every real scale

The relative variance bound needed below does not follow from a pointwise infrared upper bound alone. We give the exact spectral proof, retaining every Poisson term.

Positive definiteness and \(G(0)=1\) give a probability spectral measure \(\rho\) on \([-\pi,\pi)^3\) with
\[
 G(z)=\int e^{ip\cdot z}\rho(dp),\qquad
 V_N=\int |\widehat w_N(p)|^2\rho(dp).
 \tag{QMS10}
\]
The real lattice Gaussian has the exact Poisson expansion
\[
 \widehat w_N(p)
 =(2\pi)^{3/2}N^3
 \sum_{\ell\in\mathbb Z^3}
   e^{-N^2|p+2\pi\ell|^2/2}>0.
 \tag{QMS11}
\]
For any \(c\ge1\), each nonnegative summand decreases when \(N\) is replaced by \(cN\), apart from the common \(c^3\) factor. Thus
\[
 V_{cN}\le c^6V_N.
 \tag{QMS12}
\]
The differentiated series also gives \(\dot{\widehat w}_N\le3\widehat w_N\), so \(\dot V_N\le6V_N\). Conversely, \(G\ge0\), \(w_N\ge0\), and \(\dot w_N=q_xw_N\ge0\) in real space give \(\dot V_N\ge0\). Hence
\[
 0\le k_N\le3,\qquad V_{\sqrt2N}/V_N\le8
 \quad\text{for every }N>0.
 \tag{QMS13}
\]
All series and their differentiated series converge uniformly in \(p\) on compact positive \(N\)-intervals, by Gaussian summation. The finite measure \(\rho\) then justifies the derivatives under the integral. No spectral density or asymptotic radiality is assumed. This is the exact Gaussian spectral mechanism already present in the .3.2 variance proof, applied in its elementary monotonic form.

There is a numerical finite \(C_0\) such that
\[
 |r_x|\le\frac{(q_x+3)e^{-q_x/2}}{\sqrt{V_N}}
 \le C_0\frac{w_{\sqrt2N}(x)}{\sqrt{V_N}}.
 \tag{QMS14}
\]
Let \(Z_N=\sum_x|r_x|\sigma_x\), which is a positive-coefficient spin source. Positivity of \(G\) and QMS12–14 give
\[
 \operatorname{Var}R_N\le\operatorname{Var}Z_N
 \le C_0^2\,V_{\sqrt2N}/V_N\le8C_0^2.
 \tag{QMS15}
\]
Spin flip gives \(\mathbb EY_N=\mathbb ER_N=0\), and differentiating the exact identity \(\mathbb EY_N^2=1\) gives
\[
 \mathbb E[Y_NR_N]=0.
 \tag{QMS16}
\]

Passing the finite zero-field GKS and Lebowitz inequalities through free-box exhaustion gives, in the original state,
\[
 0\le\mathbb E[\sigma_a\sigma_b\sigma_c\sigma_d]
 \le G(a-b)G(c-d)+G(a-c)G(b-d)+G(a-d)G(b-c),
 \tag{QMS17}
\]
including coincident labels reduced by \(\sigma_x^2=1\). One direct justification of the upper bound is the finite-current identity
\(-U_{4,\Lambda}(a,b,c,d)=2G_\Lambda(a,b)G_\Lambda(c,d)\mathbf P_\Lambda^{ab,cd}(a\leftrightarrow c)\ge0\).
It uses the physical free vacuum denominator and parity-reduced pair sources. Its finite switching proof, with all repeated-label cases, is given in the already read .3.2 signed-current response note; only the finite spin inequality is passed to the original free state.

Apply QMS17 first to finite source truncations, and then use their deterministic \(\ell^1\) tails. Taking absolute values of the two \(r\)-coefficients is legitimate because the four-spin moments are nonnegative. Therefore
\[
 \mathbb EY_N^4\le3,\qquad
 \mathbb E[R_N^2Y_N^2]\le\mathbb E[Z_N^2Y_N^2]
 \le\operatorname{Var}Z_N+2\mathbb E[Z_NY_N]^2
 \le3\operatorname{Var}Z_N\le C.
 \tag{QMS18}
\]
This conservative argument suffices and does not import a signed-source Lee–Yang moment assertion or a new matrix strengthening.

In particular, \(0\le B_N\le2\), and
\(\|Y_N^2-1\|_2\le\sqrt2\). All estimates in this section are uniform for every real \(N\ge1\); no separate unproved small-scale base or asymptotic alias approximation is used.

## 3. The original even-local covariance bound

The only infrared input for the new estimate is the original-model pointwise bound
\[
 0\le G(z)\le C_{\mathrm{IR}}(1+|z|)^{-1}.
 \tag{QMS19}
\]
For the critical nearest-neighbor Ising state in dimension three this is the \(x\)-space infrared bound, ADC v4 (5.36)–(5.37). Its fixed positive factors \(\beta_c\) and nearest-neighbor interaction strength are absorbed in \(C_{\mathrm{IR}}\). No H2 envelope or anomalous exponent is substituted for QMS19.

For clarity, we spell out exactly the part of own LES033 used here. If \(A,B\) are disjoint nonempty even spin sets in a finite free box, the two-switching argument gives
\[
 0\le\operatorname{Cov}(\sigma_A,\sigma_B)
 \le
 \sum_{\substack{i\in A,\ j\in B\\
                 k\in A\setminus\{i\},\ \ell\in B\setminus\{j\}}}
 G_\Lambda(i,j)G_\Lambda(k,\ell).
 \tag{QMS20}
\]
Here \(G_\Lambda(i,j)\) is the finite free-box two-point function, without a translation-invariance assumption. Its proof is independent of H2: write the covariance as
\(G_{A\cup B}\mathbf P^{A\cup B,\varnothing}(\mathcal F_A^c)\).
Failure of \(\mathcal F_A\) gives a component with odd \(A\)-parity and hence odd \(B\)-parity; union bound and switching extract a first cross pair \(i,j\). The remaining \(A\setminus\{i\}\) and \(B\setminus\{j\}\) are both odd and nonempty, so a second union bound and switching extract \(k,\ell\). The remaining physical spin moment is at most one. This is LES13–16 with its original \(Z_A/Z_\varnothing\) normalization, not an additional current theorem.

Every fixed local even function has a finite Walsh expansion using only even spin subsets. Apply QMS20 to the nonempty subsets in two far-separated windows, take absolute values of the finitely many Walsh coefficients, and use QMS19 for both cross correlations. Enlarge the constant at the finitely many overlapping displacements. Fixed spin moments pass through free-box exhaustion, so for \(b_x\) in QMS2,
\[
 |\operatorname{Cov}(b_x,b_y)|
 \le C_b(1+|x-y|)^{-2}.
 \tag{QMS21}
\]
This does not assert a sign for the covariance of \(b\). It uses only the finite-current/Walsh part of LES033, not that note's H2-dependent field-normalization theorem and not plane summability at the endpoint \(\Delta=1/2\).

The same \(N^{-1}\) weighted self-averaging mechanism was already proved in the .3.2 even-local and DLR notes. It is retained here to fix the signed dilation weights and the denominator exactly, rather than credited as a new rate.

## 4. Signed weights and the cancellation of the small energy denominator

For real sequences \(p\in\ell^1\cap\ell^2(\mathbb Z^3)\), QMS21 implies
\[
 \operatorname{Var}\!\left(\sum_xp_xb_x\right)
 \le C_b\sum_{x,y}|p_xp_y|(1+|x-y|)^{-2}.
 \tag{QMS22}
\]
For any real \(N\ge1\), split displacements at distance \(N\). The sum of \((1+|z|)^{-2}\) in the three-dimensional ball is at most \(CN\). For each near displacement, Cauchy–Schwarz bounds \(\sum_x|p_xp_{x+z}|\) by \(\|p\|_2^2\); for the far part, use \((1+|z|)^{-2}\le N^{-2}\). Thus
\[
 \operatorname{Var}\!\left(\sum_xp_xb_x\right)
 \le C\left(N\|p\|_2^2+N^{-2}\|p\|_1^2\right).
 \tag{QMS23}
\]
Contacts are included in the near sum. The argument does not assume absolute summability of the three-dimensional covariance.

Define the actual bilinear heat-bath densities
\[
 \Gamma(a,c)=\sum_xa_xc_x b_x,\qquad
 \Gamma_{1,N}=\frac{\Gamma(a,a)}{d_N},\qquad
 \Gamma_{r,N}=\frac{\Gamma(a,r)}{d_N}.
 \tag{QMS24}
\]
The exact coefficient identities are
\[
 \alpha_x=\frac{a_x^2}{S_N}=\frac{e^{-q_x}}{A_N},\qquad
 \eta_x=\frac{a_xr_x}{S_N}
       =\frac{(q_x-k_N)e^{-q_x}}{A_N},
 \qquad
 \Gamma_{1,N}=\nu^{-1}\sum_x\alpha_xb_x,\quad
 \Gamma_{r,N}=\nu^{-1}\sum_x\eta_xb_x.
 \tag{QMS25}
\]
In particular, the possibly very small \(d_N=\nu A_N/V_N\) has not been bounded below by a constant: the factor \(V_N\) cancels exactly in QMS25.

Elementary Gaussian lattice sums, uniformly for all real \(N\ge1\), give
\[
 cN^3\le A_N\le CN^3,\quad
 \|\alpha\|_1=1,\quad \|\eta\|_1\le C,\quad
 \|\alpha\|_2^2+\|\eta\|_2^2\le CN^{-3}.
 \tag{QMS26}
\]
For example, bound a polynomial in \(|x|/N\) times its Gaussian by a slightly wider Gaussian and compare the latter sum with unit cubes after rescaling. A centered cube of side proportional to \(N\) gives the lower bound. The coefficient \(k_N\) stays in \([0,3]\) by QMS13. This proves the signed \(\ell^1\) bound in QMS26; it is not inferred from cancellation in \(\sum_x\eta_x\).

Set
\[
 h_N=\frac{\sum_xa_xr_x}{S_N}
 =\tfrac12\dot{\log A_N}-k_N.
 \tag{QMS27}
\]
Since \(\mathbb Eb_x=\nu\), one has \(\mathbb E\Gamma_{1,N}=1\) and \(\mathbb E\Gamma_{r,N}=h_N\). Applying QMS23 to both coefficient families in QMS25 proves
\[
 \boxed{\quad
 \|\Gamma_{1,N}-1\|_2+
 \|\Gamma_{r,N}-h_N\|_2\le C N^{-1}.
 \quad}
 \tag{QMS28}
\]
This is the required all-real-scale estimate for the mixed signed weights.

## 5. Exact mixed cubic identity and its fourth cumulant

The single-site DLR identity is
\[
 \mathbb E[D_xF]=\mathbb E[v_x\delta_xF],
 \qquad
 \delta_xF=\tfrac12(F(\sigma_x=1)-F(\sigma_x=-1)).
 \tag{QMS29}
\]
For finite local \(F\), it follows by conditioning on all spins except \(x\). Equivalently, prove it in finite free boxes containing the complete star at \(x\) and pass bounded local moments to the original free state. For every fixed \(N\), Gaussian \(\ell^1\) tails extend it to the source polynomials below. The infinite-state \(\nu\), \(V_N\), and \(d_N\) remain fixed deterministic numbers during these truncations.

Suppress \(N\), and write
\[
 Y=U_x+a_x\sigma_x,\qquad
 R=W_x+r_x\sigma_x.
\]
Both \(U_x,W_x\) omit \(\sigma_x\). Direct two-point evaluation gives
\[
 \delta_x(RY^2)=
 2a_xU_xW_x+r_x(U_x^2+a_x^2).
 \tag{QMS30}
\]
Also, for any such source polynomial \(F\),
\[
 \mathbb E[b_xF]
 =\mathbb E\left[v_x\frac{F(\sigma_x=1)+F(\sigma_x=-1)}2\right].
 \tag{QMS31}
\]
Indeed the two conditional spin probabilities are \((1\pm m_x)/2\), and multiplication by \(1\mp m_x\) leaves \(v_x/2\) at either endpoint.

Apply QMS31 to \(Y^2\) and \(RY\), respectively. It yields
\[
 \begin{split}
 \mathbb E[\Gamma(a,r)Y^2]
 &=\sum_xa_xr_x\,\mathbb E[v_x(U_x^2+a_x^2)],\\
 \mathbb E[\Gamma(a,a)RY]
 &=\sum_xa_x^2\,\mathbb E[v_x(U_xW_x+a_xr_x)].
 \end{split}
 \tag{QMS32}
\]
On the other hand, multiplying QMS30 by \(a_x\), using QMS29 and summing shows that the sum of the right sides in QMS32, with coefficient two on the second, exceeds \(\mathbb E[(\sum_xa_xD_x)RY^2]\) by exactly \(2\nu\sum_xa_x^3r_x\). Division by the original \(d=\nu S\) therefore proves
\[
 \boxed{\quad
 \mathbb E[TRY^2]
 =\mathbb E[\Gamma_{r,N}Y^2]
  +2\mathbb E[\Gamma_{1,N}RY]
  -2\,\frac{\sum_xa_x^3r_x}{S_N}.
 \quad}
 \tag{QMS33}
\]
The coefficient two is an exact jump correction; it is not an unspecified continuous-chain-rule error.

The linear contact identities from QMS29 are
\[
 \mathbb E[D_x\sigma_y]=\nu\mathbf1_{\{x=y\}},
 \qquad
 \mathbb E[TY]=1,\qquad \mathbb E[TR]=h_N.
 \tag{QMS34}
\]
All three source variables are centered by spin flip. In view of \(\mathbb EY^2=1\) and \(\mathbb E[RY]=0\), their fourth cumulant is
\[
 \begin{split}
 \kappa_4(T,R,Y,Y)
 &=\mathbb E[TRY^2]-h_N\\
 &=\operatorname{Cov}(\Gamma_{r,N},Y^2)
   +2\mathbb E[(\Gamma_{1,N}-1)RY]
   -2\,\frac{\sum_xa_x^3r_x}{S_N}.
 \end{split}
 \tag{QMS35}
\]
In particular, the contact \(h_N\) must be subtracted. It need not vanish.

The two fluctuation terms in QMS35 are bounded, respectively, by
\(\sqrt2\,\|\Gamma_{r,N}-h_N\|_2\) and
\(2\|\Gamma_{1,N}-1\|_2(\mathbb E[R^2Y^2])^{1/2}\).
QMS18 and QMS28 make their sum at most \(C/N\).
For the last term,
\[
 \left|\frac{\sum_xa_x^3r_x}{S_N}\right|
 =\frac1{V_N}
   \frac{\left|\sum_x(q_x-k_N)e^{-2q_x}\right|}{A_N}
 \le \frac C{V_N}\le C N^{-3}.
 \tag{QMS36}
\]
Here a polynomial times \(e^{-q_x}\) is bounded, and \(V_N\ge A_N\ge cN^3\), because the diagonal spin variance is one and every off-diagonal correlation is nonnegative. This proves QMS6.

Every rearranged sum above is absolutely convergent at fixed \(N\), by Gaussian summability and bounded spins/local observables. For the limiting argument, first truncate the coefficient families; all polynomial observables then converge uniformly, as do the density sums. Division is only by the fixed positive \(d_N\). Thus no growing-volume current event, uniform-in-\(N\) truncation claim or finite-box substitution for the original state is hidden in QMS33–36.

## 6. The unsmoothed joint-force and integrated interfaces

Differentiate the exact fourth moment at fixed original law:
\[
 \dot B_N=-4\mathbb E[R_NY_N^3].
 \tag{QMS37}
\]
The coefficient derivatives are absolutely summable uniformly on compact positive \(N\)-intervals, which justifies this differentiation. Equations QMS16 and QMS34 imply
\[
 \begin{split}
 \mathbb E[(T_N-Y_N)R_N(Y_N^2-1)]
 &=\mathbb E[T_NR_NY_N^2]-h_N-\mathbb E[R_NY_N^3]\\
 &=\kappa_4(T_N,R_N,Y_N,Y_N)+\tfrac14\dot B_N.
 \end{split}
 \tag{QMS38}
\]
Combining QMS6 and QMS38 gives QMS7. The subtraction of \(1\) in \(Y_N^2-1\) removes exactly the nonzero contact \(h_N=\mathbb E[(T_N-Y_N)R_N]\). Replacing \(Y_N^2-1\) by \(Y_N^2\) would leave an order-one term.

At each \(N\), the force and the source polynomials are bounded, hence in \(L^2\). Conditional expectation onto \(\sigma(Y_N,R_N)\) proves QMS8 without any density assumption. The integrand with \(T_N-Y_N\) is continuous in \(N\) on compact intervals, by the same deterministic summability bounds. Integrating \(C/s\) with respect to \(ds/s\) proves QMS9, with its precise \(C(1/N-1/M)\) error.

For fixed \(N_0\ge1\), let \(F_N=\mathbb E[(T_N-Y_N)R_N(Y_N^2-1)]\). The exact remainder \(\epsilon_N=\dot B_N-4F_N\) is absolutely integrable against \(dN/N\), since \(|\epsilon_N|\le C/N\). Consequently \(B_N\) has a limit as real \(N\to\infty\) if and only if the signed primitive \(\int_{N_0}^N F_s\,ds/s\) has a limit. The primitive is bounded because \(0\le B_N\le2\). Neither boundedness nor this equivalence proves that either limit exists, or that \(F_N\) is absolutely integrable.

The proof has retained the exact lattice Gaussian throughout. There is **no Poisson-alias remainder in QMS33, QMS35, QMS37 or QMS38**. The \(O(N^{-1})\) error comes from the even-local covariance bound; the exact jump term is separately \(O(V_N^{-1})\). The older heat-flow Binder identity has an exponentially small center-alias correction, but that identity and its correction are not premises of QMS7.

## 7. What is still missing

The force \(T_N\) is normalized to retain \(\mathbb E[T_NY_N]=1\). It is not asserted to have a uniform \(L^2\) bound or to approach \(Y_N\). The prior microscopic-score and own SB results explicitly distinguish its diverging microscopic component from its conditional projections.

The identity requires the joint conditional projection in QMS8. The scalar projection \(\mathbb E[T_N-Y_N\mid Y_N]\) cannot replace it merely because \(R_N\) is a dilation derivative; the test \(R_N(Y_N^2-1)\) depends on both variables. No conditional independence or deterministic relation between them has been proved.

No sign, vanishing bound, or absolute-integrability bound is established for
\[
 \mathbb E[P_NR_N(Y_N^2-1)].
 \tag{QMS39}
\]
Thus QMS9 is a quantitative representation of the actual normalized Binder increment, not a monotonicity or convergence theorem. Boundedness of \(B_N\) only bounds the signed accumulated quantity up to the displayed error; it does not bound its total variation. Likewise, the known Gaussian spectral identities still leave the centered variance drift \(v_N-u_N\) without a sign or logarithmic-scale integrability estimate.

The independent source-current formula already represents \(\dot B_N\) as a centered endpoint/connection covariance, and the earlier heat formula already isolates the signed-gradient energy divided by \(B_N\). This note neither supersedes those formulas nor solves their missing macroscopic comparison.

The result does not prove a positive non-Gaussian defect, all-mesh covariance or law uniqueness, pure-power amplitude stabilization, full OS reconstruction or full Möbius covariance. It does not prove H2. Its useful addition is a fully normalized, unsmoothed mixed DLR interface with an explicitly summable local error.

## 8. Prior results, precise differences and actual source scope

The old .3.2 results below are fixed at public commit
[7ae1b559dda523210d29d6ce7c0ca5764bd082ad](https://github.com/TheorySwampland/ising-model/tree/7ae1b559dda523210d29d6ce7c0ca5764bd082ad/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work).
All units have equal standing; the comparison concerns hypotheses and proofs, not their names or sequence numbers.

- [gaussian-law-flow-entropy-and-score.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/gaussian-law-flow-entropy-and-score.md), blob **543f20d59f014c964fbc96ef9c2c4fbc8fdf90af**, already proves Gaussian-probe \(N^{-1}\) even-local self-averaging (1.7), \(\mathbb E[TY^3]-3=O(N^{-1})\) (4.3), scalar projected-score bounds, and an integrable fixed-noise entropy error (7.1)–(7.8). Its (7.5) is
  \[
  \partial_t h_\varepsilon
   =j-k-\mathbb E\operatorname{Cov}(T,R\mid Y+\varepsilon G_0)
     +\rho_\varepsilon(t),
  \qquad \rho_\varepsilon\in L^1(dt).
  \]
  QMS7 instead concerns the unsmoothed Binder derivative and the joint \((Y,R)\) force against \(R(Y^2-1)\). The old entropy formula, scalar cubic estimate, integral-error principle and conditional-covariance warning are prior achievements, not new claims of this batch.
- [gaussian-variance-spectral-coercivity.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/gaussian-variance-spectral-coercivity.md), blob **ce6428a42e71719f82be04bd3fba0740b01685df**, already retains every Poisson term in an exact positive spectral/Laplace representation, supplies uniform actual dilation variance and identifies the contact \(j-k\). Section 2 above gives the short self-contained relative-variance bound needed here, with this methodological priority.
- [signed-cumulant-current-response.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/signed-cumulant-current-response.md), blob **fafd932a14bc0fdf3802e24edbad2d1cff3b8357**, proves the finite switching formula with coincident labels, the exact normalized connection response, and its Gaussian relative-endpoint-spread reduction. QMS is a different DLR representation, not the first native Binder-derivative identity.
- [gaussian-law-flow-signed-energy.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/gaussian-law-flow-signed-energy.md), blob **166a24202325d6580486eb31d829461282b40e5d**, proves the DSS signed-gradient signs, quantitative lower response and raw fourth-defect contraction, while leaving normalized Binder drift open. None of these signs is newly claimed here.
- [dlr-score-white-noise.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/dlr-score-white-noise.md), blob **3e7e16f890a3baf396425cba0a9539c63efc4f1d**, already states and proves the \(N^{-1}\) fixed-even-window averaging mechanism in §3. [dlr-score-smoothed-projection.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/dlr-score-smoothed-projection.md), blob **6b1f10341aab768dc1a23f2adf4c945b11691f6e**, contains earlier quantitative scalar contact and smoothing estimates. Their broader white-noise/smoothing theorems are not imported as QMS premises.
- Own [spectral-bridge.md](spectral-bridge.md), blob **ffd6daaa22b018719a9f019021d060aeddb9902b**, gives the exact instantaneous density \(\sum a_x^2b_x\), scalar weak Stein identity with the cubic jump correction, and the distinction between microscopic and projected forces. Its qualitative averaging is quantitatively specialized here using the already known even-local method.
- Own [local-even-spin-scale.md](local-even-spin-scale.md), blob **eec59c26803bfac753bd80a2234a8b045ae8d83c**, LES13–18, supplies the finite two-cross-current and signed Walsh argument. Only that assumption-free finite/infinite local-moment part is used; its H2 field theorems are not premises.

The external infrared source is [Aizenman–Duminil-Copin, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), especially §5.3, (5.36)–(5.37), in its dimension-\(d>2\), \(\beta\le\beta_c\), nearest-neighbor scope. Its four-dimensional triviality theorem is not used. The physical finite-current normalization in its §§3.1–3.2 is the one used in the cited complete current proof.

Audit033 actually read the complete fixed .3.2 entropy/score manuscript in ranges1–220/221–420, the complete signed-current manuscript in ranges1–220/221–500/501–EOF, and the complete signed-energy manuscript in ranges1–190/191–EOF. It had already actually read the full fixed Gaussian variance/coercivity and own spectral-bridge notes during the preceding bounded screen; fresh QMS reads were variance1–190 and280–EOF, SB1–200 and240–EOF. It freshly read own LES1–221, containing every adopted finite-current/Walsh step. Its priority checks on white-noise and smoothed-projection were **only1–180 of each**, and score-structure only1–220; those partial reads are not represented as full audits. QMS18 uses only the displayed finite Lebowitz estimate; the stronger DSS matrix theorem is not a premise.

Root separately reported a complete actual reading of the fixed entropy/score manuscript1–200/201–420, followed by canonical byte/hash verification and independent clock **2026-10-13 02:34:53 UTC**. This does not imply that root read all sources listed in that old manuscript's §9, its historical reviews, or its original author-acceptance sessions. Audit033's source readings are not inherited as root's.

No fresh PDF-pixel inspection is claimed. All mathematics here is hand-derived. No mathematical program, enumeration, simulation, CAS, numerical test or formal-proof checker was used. Text/byte metadata checks do not replace the pending complete independent review of this candidate.
