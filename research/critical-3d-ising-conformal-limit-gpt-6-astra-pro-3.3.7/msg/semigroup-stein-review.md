# Independent review of the positive semigroup source law

Reviewer: `information_flow`. Date: 2026-10-08 UTC. Unit: Ising 3.3.7, batch 002. Initial repository snapshot: `3af321246c5c24f3961748deda8c5d8b2675df69`.

## Decision and exact scope

**Approved as an exact finite-system and specified infinite-critical-state construction.** The complete [manuscript](../work/semigroup-stein.md), including Sections 5 and 7, was independently read and checked. No mathematical correction was required. This is an approval of the positive source law, chord zero-bias identity, fourth-deficit formula, time-truncation obstruction and stated transport equivalence. It is not an approval of an unproved critical non-Gaussian estimate or any continuum/conformal conclusion.

Reviewed manuscript SHA256:

`ae100f70e133d9716f984307814af35b4d681bc24aade83461141074d4cf9c22`

The complete initial mathematical review concerned SHA256 `aab0617d4ae07091f19fe4b2ee630f9949e8db232e38772f8726baa79f4bf544`, already including the precise Duminil-Copin–Tassion citation to Section 2.2, item 4, and Proposition 2.2. The author then made three requested proof clarifications: the generator-domain argument for coordinate spins and positive \(\ell^1\) sources, the displayed absolute-integrability sum in Section 5, and the coefficientwise Gaussian moment bound in Section 7. These three local additions were read and independently checked against the proofs below. They change no conclusion or constant. The approval and final hash above cover the clarified version; the finite checks were not rerun.

This reviewer independently reconstructed the Poisson/chord fourth-moment identity before receiving the complete draft. The full review below checks the additional infinite-state construction and transport argument against their actual hypotheses. The response is positive because the original source coefficients are nonnegative; no signed-source extension is claimed.

## 1. Finite heat-bath identities and normalization

With the manuscript's half-difference convention,

\[
\Delta_iF=-2\sigma_i\delta_iF,\qquad
q_i=(1-\sigma_i m_i)/2.
\]

Thus the Dirichlet form has exactly the coefficient in (S6):

\[
\frac12\mathbb E\sum_iq_i\Delta_iF\Delta_iH
=\sum_i\mathbb E[(1-\sigma_i m_i)\delta_iF\delta_iH]
=\sum_i\mathbb E[v_i\delta_iF\delta_iH].
\]

The last equality uses the fact that both half-differences are independent of \(\sigma_i\). This distinction is essential. The configuration density of the response measure is the full-spin expression \(T_i=a_i(1-\sigma_i m_i)\delta_iF_Y\), not its conditional mean \(a_iv_i\delta_iF_Y\).

Attractiveness proves \(\delta_iP_t\sigma_j\ge0\). Reversibility and the scalar spin's generator equation give

\[
-\frac d{dt}\langle\sigma_i,P_t\sigma_j\rangle
=\mathbb E[v_i\delta_iP_t\sigma_j].
\]

The finite chain's limit is zero at zero field. Integrating therefore yields \(G(i,j)\), with no extra factor of two or source normalization. The source-mark marginal of (S12) is exactly \(a_i a_jG(i,j)\); its total mass is \(a^TGa=1\). Equality of this marginal with a current source-pair marginal does not identify either hidden record or auxiliary time. The manuscript correctly makes only the endpoint statement.

Detailed balance also gives the exact measure-preserving flip \(\sigma\mapsto\sigma^i\) with \(i,j,t\) fixed. This uses the full-spin factor above and proves the symmetry needed by the interpolation calculation.

## 2. Chord calculation and the explicit constants

Set \(A=Y(\widehat\sigma)\), \(B=Y(\widehat\sigma^I)\). The selected chord has \(B-A=-2a_I\widehat\sigma_I\), hence

\[
\mathbb E_{\mathbb Q}(B-A)^2=4B_f,
\qquad B_f=\mathbb E_{\mathbb Q}a_I^2
=\sum_i a_i^3(Ga)_i.
\]

For a differentiable test function, the segment fundamental theorem of calculus turns \(\mathbb E_{\mathbb Q,U}g'((1-U)A+UB)\) into the Dirichlet form \(\mathcal E(F_Y,g(Y))\). It equals \(\mathbb E[Yg(Y)]\). This directly proves (S18), including the case of zero coefficients since such marks have zero mass.

Flip symmetry gives \(\mathbb EA^2=\mathbb EB^2=\mathbb E[T_fY^2]\). Since

\[
\int_0^1((1-u)A+uB)^2\,du=(A^2+AB+B^2)/3,
\]

the chord second moment is \(\mathbb E[T_fY^2]-2B_f/3\). Applying the zero-bias identity with \(g(y)=y^3/3\) proves

\[
3-\mathbb EY^4=-3\operatorname{Cov}(T_f,Y^2)+2B_f.
\]

The following constants and inequalities were independently checked:

- \(0\le B_f\le\|a\|_\infty^2\), since the first-mark marginal is a probability law.
- The exhibited chord coupling has squared displacement \(4B_f/3\), which proves (S23).
- The expected absolute displacement from the first endpoint is \(\mathbb E_{\mathbb Q}a_I\); this gives the coefficient one in (S24).
- If \(D_f>2B_f\), the weighted source has second moment \(1-(D_f-2B_f)/3\). The general inequality between the difference of second-moment square roots and \(W_2\), followed by \(1-\sqrt{1-x}\ge x/2\), gives the coefficient \(1/6\) in (S26). When \(D_f\le2B_f\), the displayed lower bound is zero and remains valid.

These calculations do not assume \(T_f\) is close to one, that \(T_f\in L^2\), or that its covariance with \(Y^2\) has a strict macroscopic sign.

## 3. Infinite critical state: why no Poisson inverse is being smuggled in

The construction in Section 5 is valid on the specified nearest-neighbor critical free Gibbs state. Its inputs are critical uniqueness, finite energy, the local heat-bath projections, and the usual representation and monotone-convergence theorems for nonnegative closed forms. A spectral gap is not one of the inputs.

For clarity, the functional-analytic steps can be checked explicitly as follows.

First, the form is the countable sum of the bounded projection forms \(\|(I-E_i)F\|_2^2\). Its domain with the form norm is complete, by the componentwise limit and Fatou argument given in the manuscript. Local functions are dense and have finite energy. Conditional two-copy differences prove the normal-contraction property. The constant function is in the form domain with energy zero, so the associated Markov semigroup is conservative. Increasing finite sets of update sites give increasing forms and therefore strongly convergent semigroups.

Second, finite energy gives the useful explicit operator bound

\[
\|\delta_iF\|_2^2
\le v_*^{-1}\mathbb E[v_i(\delta_iF)^2]
=v_*^{-1}\|(I-E_i)F\|_2^2
\le v_*^{-1}\|F\|_2^2.
\]

It makes the half-difference well-defined on \(L^2\) equivalence classes and passes nonnegative gradients from the finite-update semigroups to their strong limit. No pointwise convergence of the semigroups is necessary.

Third, zero form energy means invariance under every single-site update. Finite-energy equivalence under a spin flip passes this to finite modifications. Equivalently, the function is measurable outside every finite set. Tail triviality therefore makes it constant. The spectral theorem gives \(P_tF\to\mathbb EF\) in \(L^2\), without a rate. The tail-triviality input follows here from the unique Gibbs state; it is not presumed for a general mixture of Gibbs states.

The generator-domain claims are also justified. For each spin \(\sigma_i\), the form pairing equals \(\langle\sigma_i-m_i,H\rangle\), so \(-L\sigma_i=\sigma_i-m_i\). Finite partial sums of an \(\ell^1\) source and of their displayed generators converge uniformly. Closedness of \(L\) then puts \(Y\) in its domain and proves the absolutely convergent generator formula used in Section 5.

Finally define only the nonnegative gradients

\[
u_i^{(a)}=\int_0^\infty\delta_iP_tY\,dt.
\]

Uniform convergence of the \(\ell^1\) spin sum at fixed time and Tonelli give

\[
\mathbb E[v_i u_i^{(a)}]=(Ga)_i<\infty.
\]

Since \(v_i\ge v_*>0\), each integral is finite almost surely. Summing with the coefficients gives \(\mathbb ET_f=1\). This proves the probability law and eliminates any mass at infinite selected time. It does not assert that \(\int_0^\infty P_tY\,dt\) exists in \(L^2\).

The signed chord identity in this state is justified by a separate absolute bound. For Lipschitz \(g\),

\[
\begin{aligned}
\int_0^\infty\sum_i
\mathbb E[v_i|\delta_iP_tY\,\delta_i g(Y)|]dt
&\le \operatorname{Lip}(g)\sum_i a_i
       \int_0^\infty\mathbb E[v_i\delta_iP_tY]dt\\
&=\operatorname{Lip}(g)\sum_i a_i(Ga)_i
=\operatorname{Lip}(g).
\end{aligned}
\]

This proves all exchanges used in integrating the semigroup pairing. The long-time terminal term vanishes by the preceding \(L^2\) limit. At each fixed \(\ell^1\) source, \(Y\) and its chords are bounded, so polynomial tests can be extended to globally Lipschitz tests on their deterministic range. It follows that (S1)–(S26) genuinely hold in the specified infinite state.

## 4. Time distribution and all-real-scale critical source

The variance spectral measure has mass one and no atom at zero, because \(Y\) is centered and the generator kernel consists of constants. Therefore

\[
\mathbb Q(\mathcal T>t)=\langle Y,P_tY\rangle
=\int e^{-\lambda t}\,d\zeta_Y(\lambda).
\]

Its first spectral moment is \(\mathcal E(Y,Y)=\sum_i a_i^2\mathbb Ev_i\). Jensen gives the exponential survival lower bound and the stated probability upper bound; convexity of \(1/\lambda\) gives the mean-time bound with infinity allowed. None of these requires a positive lower spectral gap.

For the Gaussian source in (S35), keeping \(x,z\in[-R,R]^3\), \(y=x+z\), gives \(w_N(x)w_N(y)\ge e^{-15/2}\) whenever \(R=\lfloor N\rfloor\). Positivity of \(G\) therefore gives the variance lower bound \(cR^3\chi_R\); the independent Gaussian lattice sum gives \(\sum_xw_N(x)^2\le CN^3\). Because \(N/R\le2\), the resulting estimates hold for every real \(N\ge1\), not only a preferred integer sequence.

The independently inspected Duminil-Copin–Tassion Proposition 2.2 states critical **plus-state** susceptibility divergence. The manuscript's use of ADS critical uniqueness to identify this state with the required free state is necessary and correct. It follows that a cutoff \(t_N=o(\chi_R)\) has vanishing response mass. This is a consequence of a precise spectral/time normalization, not a new dynamic critical exponent or a fourth-moment lower bound.

## 5. Transport equivalence and its assumptions

The reverse implication in (S42) is immediate from the already-checked quantitative inequality

\[
D_f\le6W_2(\mathcal L(Y),\nu_f)+2\|a\|_\infty^2.
\]

For the forward implication, the actual symmetric Lee–Yang product is essential. For each fixed complex disk, \(\max_jp_j\le\sqrt{D_f/3}\) eventually puts every logarithmic factor in its zero-free expansion disk. The error after cancellation of its quadratic term is bounded by a constant times \(D_f|z|^4\). Thus \(D_f\to0\) gives locally uniform convergence of the mgf to \(e^{z^2/2}\), hence convergence of all moments as well as weak Gaussian convergence.

The required uniform moment control can be seen without a new probabilistic theorem: the power series of every factor \(1+p_jz^2/2\) has nonnegative coefficients and is coefficientwise bounded by \(e^{p_jz^2/2}\). Multiplying, including the Gaussian factor, gives

\[
\mathbb EY^{2k}\le(2k-1)!!.
\]

The zero-bias moment identity then gives

\[
\mathbb E(Y^\star)^{2k}
=\frac{\mathbb EY^{2k+2}}{2k+1}
\le(2k-1)!!.
\]

These bounds supply tightness and uniform integrability of the necessary moments; Gaussian moment determinacy identifies every subsequential limit of \(Y^\star\). Its second moment tends to one, so its convergence is in \(W_2\). The same holds for \(Y\). The explicit coupling error \(W_2(\nu_f,\mathcal L(Y^\star))^2\le4\|a\|_\infty^2/3\) and the triangle inequality complete (S42).

The statement is understood in the manuscript's zero-field ferromagnetic finite-source / specified infinite-state \(\ell^1\)-source scope. It is not a theorem for arbitrary random variables, signed sources, or an unspecified nonzero-field state.

## 6. Sources, checks and remaining research obligation

Primary source checks performed during this review:

- Goldstein–Reinert, [author PDF](https://dornsife.usc.edu/larry-goldstein/wp-content/uploads/sites/221/2023/06/zertr.pdf), Definition 1.1 and Lemma 2.1, including its symmetry, moment, fixed-point and interpolation proofs. These are correctly credited as inherited zero-bias structure. The present Ising chord was also proved directly above.
- Duminil-Copin–Tassion, [arXiv:1502.03050v3](https://arxiv.org/pdf/1502.03050), Section 2.2 item 4 and Proposition 2.2 with its complete short proof. No rate of susceptibility divergence is imported.
- The actual Lee–Yang product and original-state source approximation were checked against the retained own-unit [zero-spectrum manuscript](../work/zero-spectrum.md), whose full inequality proof had already received this reviewer's separate batch-001 audit. That old audit was not gratuitously repeated. The ADS critical-uniqueness input is the same previously checked primary result.

The existing [finite check script](../check/semigroup_stein.py) and [saved result](../check/semigroup_stein.json) were read. The four rational examples verify 42 source-pair entries and 20 chord moments. The separate induced-cube computation records the stated fourth-identity residual \(2.7755575615628914\times10^{-16}\). The code fixes the scalar Poisson solution up to a constant, which is harmless for every gradient and for the centered mean-time pairing. The review did not rerun already-successful tests: the infinite-state and transport proofs, which finite numerical checks cannot establish, were the independent verification priority.

Checked script SHA256: `ad53bda4f7ef591c2405716e9a3620eeed9f2bfe8021346dd722ac9a0f16b97b`.

Checked saved-result SHA256: `821bf1df6f06325e8bb6bee19f7e4f44d0b10b241c1bdd9846c98466d99dec35`.

The unresolved estimate is exactly the persistent negative covariance in (S41), or an equivalent obstruction to transport closeness in (S42). Neither positivity of the response nor escape of its selected time supplies it. Pure-power normalization, the full-mesh field limit, moment convergence, OS reconstruction and special conformal covariance remain unproved. This limitation is explicit in the approved manuscript.
