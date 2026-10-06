# Independent review: fourth moments recover relative variances

Reviewed 2026-10-06 by the source-audit research task.

Reviewed document: `work/fourth-moment-variance-reconstruction.md` in the independent unit `critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2`.

Reviewed SHA-256: `d3721dc86145d2f37a56fc6a0b539f85b6b8cee1138462a3950dd357836bc644`.

## Verdict

The complete proof passes independent review. In particular, the uniform finite-mesh reconstruction estimate
\[
\left|D_a^f(m)-\frac{V_a(f)}{V_a(h)}\right|
\le C_{f,h,b_*}(m^{-2}+a)
\]
is justified with constants and a sufficiently small mesh threshold independent of \(m\). The fixed physical translated probe is inserted into the moment inequality before the variance is compared with that of the untranslated probe. This order avoids dividing a translation-rounding error by the small mixing coefficient.

Under the explicitly stated standardized scalar convergence and non-Gaussian anchor hypotheses, the proof indeed removes the separate relative-variance convergence assumption from the earlier full-field criterion. Its consequence is a full variance-normalized non-Gaussian field limit and regular variation. It does not establish either hypothesis for critical three-dimensional Ising, and it does not establish a constant pure-power amplitude or conformal covariance.

One optional scope clarification was communicated: the abstract two-source lemma should specify finite free or infinite free zero-field Ising states, or explicitly assume the positivity, GKS2, and pairing inequalities used in its proof. Spin-flip symmetry alone for an arbitrarily chosen Gibbs mixture is not the source of those inequalities. The actual critical free-state application satisfies the required assumptions, so this wording point causes no defect in the proved result.

## 1. Source and proof dependency

The only nontrivial scale-dependent covariance input is Aizenman–Duminil-Copin, [arXiv:1912.07973v4, Theorem 5.6, equation (5.24)](https://arxiv.org/abs/1912.07973v4). Its statement is for nearest-neighbor ferromagnets in dimension \(d>2\), with \(\beta\le\beta_c\) and \(L\ge \ell\ge1\):
\[
\chi_L/L^2\le (C/\beta)\chi_\ell/\ell^2.
\]
At the fixed \(\beta_c>0\) the factor \(1/\beta_c\) is absorbed in the constant. This is a three-dimensional input, independently of the paper's principal four-dimensional theorem.

The pinned TeX source from the older unit was read at commit `f0b3f4bdf6165b10c6b543626709258e0f2dc13d`, including the proof under label `prop_mon_chi` and its preceding transfer-matrix monotonicity statements. The proof first works below criticality and then uses continuity to reach criticality. It compares Gaussian-smoothed susceptibilities in Fourier space, using the spectral \(p_1^2\widehat G\) monotonicity and diagonal comparison. Carrying the Fourier volume prefactor through the change of scale yields
\[
\widetilde\chi_L\le
C(L/\ell)^2(\widetilde\chi_\ell+C/\beta),
\]
and the constant term is absorbed using \(\widetilde\chi_\ell\ge1\). The printed final intermediate display in that proof loses its Fourier volume prefactor; the corrected scaling above gives precisely the stated theorem. The present reconstruction only uses the theorem's final susceptibility inequality.

The remaining covariance argument uses MMS in the form
\[
q(\|x\|_\infty)\ge G(x)\ge q(\|x\|_1),
\qquad q(n)=G(ne_1),
\]
and nonnegative covariance entries. The fourth-moment algebra uses GKS2 and the four-point pairing upper bound. The full field passage uses the separately checked compactness, moment-determinacy, and scalar Lee–Yang product arguments recorded in `full-sequence-review.md`. No tangent radiality, scale invariance, or continuum clustering theorem is used to derive the finite-lattice reconstruction.

## 2. Uniform translated variance bounds

Fix a nonzero compact smooth \(f\ge0\). On some fixed physical cube \(Q\), \(f\ge\delta>0\). Every translate of \(a^{-1}Q\), once \(a\) is sufficiently small, contains an integer cube of a prescribed integer sidelength comparable to \(a^{-1}\). The sidelength and threshold can be chosen independently of the translated position.

Let \(B(C)\) be the spin sum over that cube. Nonnegative covariances imply
\[
V_a(\tau f)\ge \delta^2\|B(C)\|_2^2
\]
for every translation \(\tau\). A number of integer translates of \(C\), bounded in terms of the shapes of \(f\) and \(\psi\), covers the lattice support of \(\psi\). Exact lattice stationarity and the \(L^2\) triangle inequality then imply
\[
V_a(\psi)\le C_f\|B(C)\|_2^2.
\]
The number of translates does not depend on where the first cube lies, because integer translations preserve the covariance of its spin sum. Reversing the cover comparison gives an upper bound. Therefore
\[
0<c_f\le V_a(\tau f)/V_a(\psi)\le C_f
\]
uniformly over all physical translations and all sufficiently small \(a\).

For \(\tau_R f(u)=f(u-Re_1)\), choose \(k\in\mathbb Z\) with \(|ak-R|\le a/2\), and put \(\delta=ak-R\). Exact stationarity gives
\[
S_a(\tau_Rf)\stackrel{\mathrm{law}}=
S_a(f(\cdot+\delta e_1)).
\]
The difference of the latter weight and \(f\) is bounded in absolute value by \(C_fa\,g\) for one fixed compact smooth nonnegative envelope \(g\), independently of \(R\). Positivity therefore gives
\[
\left\|X_a(f(\cdot+\delta e_1))-X_a(f)\right\|_2\le C_fa.
\]
The two \(L^2\) norms are uniformly bounded, so the difference of their squared norms is \(O(a)\). Hence
\[
\left|
\mathbb EX_a(\tau_Rf)^2-\mathbb EX_a(f)^2
\right|\le C_fa
\]
uniformly in \(R\). This proof compares the two shifted weights in one common probability space only after using equality in law; it does not pretend that an arbitrary physical translation is a lattice symmetry.

## 3. Direct \(1/R\) cross-covariance estimate

Take \(N=a^{-1}\), allowing \(N\) to be real, and \(n=\lfloor N\rfloor\). With the reference plateau equal to one on \([-2,2]^3\), choose \(x,z\in\Lambda_n\). Both \(ax\) and \(a(x+z)\) lie in the plateau. Every such pair occurs among the nonnegative terms of the reference variance, giving
\[
V_a(\psi)\ge |\Lambda_n|\chi_n\ge cN^3\chi_n.
\tag{A}
\]

For fixed compact \(h,f\ge0\), their supports contain \(O(N^3)\) lattice sites each, uniformly under translations. If \(R\ge R_0(f,h)\), every cross displacement between the supports of \(h(a\cdot)\) and \(\tau_Rf(a\cdot)\) has maximum norm at least \(RN/2\). MMS thus bounds the unnormalized covariance by
\[
CN^6q(\lfloor RN/2\rfloor).
\tag{B}
\]
For integer \(L\), each site with \(\|x\|_\infty\le L/3\) has \(G(x)\ge q(L)\). Summing these terms gives \(q(L)\le C\chi_L/L^3\).

Set \(L=\lfloor RN/2\rfloor\). By enlarging the fixed \(R_0\) and taking \(N\ge2\), one has \(L\ge n\), \(n\asymp N\), and \(L\asymp RN\), with constants independent of \(N,R\). Combining (A), (B), and the sliding susceptibility bound gives
\[
\mathbb E[X_a(h)X_a(\tau_Rf)]
\le C\frac{N^3}{\chi_n}\frac{\chi_L}{(RN)^3}
\le C\frac{N^3}{\chi_n}
       \frac{(L/n)^2\chi_n}{(RN)^3}
\le \frac CR.
\]
All thresholds are independent of \(R\). No regular variation or off-diagonal scaling asymptotic has entered this argument.

## 4. Mixed fourth moments and exact algebra

For positive-coefficient spin sums \(A,B\), write
\[
H=\mathbb EA^2,\quad F=\mathbb EB^2,\quad
c=\mathbb EAB,\quad r=F/H,\quad x=c/H.
\]
The variables \(A,B\) are not pointwise nonnegative; it is their source coefficients that are nonnegative.

The four-point pairing bound, with repeated sites allowed, gives
\[
0\le3Hc-\mathbb EA^3B\le3Hc,\qquad
0\le3Fc-\mathbb EAB^3\le3Fc.
\]
GKS2 and pairing together give
\[
0\le HF+2c^2-\mathbb EA^2B^2\le2c^2.
\]
The second upper bound is the place where GKS2 is used: the expansion of \(\mathbb EA^2B^2\) is bounded below term by term by the expansion of \(HF\).

Consequently, if \(b_A=3-\mathbb EA^4/H^2\) and \(b_B=3-\mathbb EB^4/F^2\), then
\[
\mathcal B(A+qB)=
\frac{b_A+b_Bq^4r^2+\varepsilon}{(1+2qx+q^2r)^2},
\]
where
\[
0\le\varepsilon\le12qx+12q^2x^2+12q^3rx.
\tag{C}
\]
The coefficients \(12,12,12\) follow respectively from the fourth-cumulant expansion coefficients \(4,6,4\). Overlapping supports do not affect the proof.

Let \(D=1+q^2r\), \(E=2qx\), and \(N_0=b_A+b_Bq^4r^2\). The elementary bounds \(0\le b_A,b_B\le2\) imply \(N_0\le2D^2\). The added numerator in (C) is at most \(12qxD+12q^2x^2\), and
\[
N_0\left|\frac1{(D+E)^2}-\frac1{D^2}\right|
\le\frac{8qx}{D}+\frac{8q^2x^2}{D^2}.
\]
This proves the error estimate comparing \(\mathcal B(A+qB)\) with
\[
b_0(q)=\frac{b_A+b_Bq^4r^2}{(1+q^2r)^2}.
\]

The exact reconstruction identity is
\[
\frac{b_A-b_0(q)}{2b_Aq^2}-r
=
-\frac{
\frac{3b_A+b_B}{2b_A}q^2r^2+q^4r^3
}{(1+q^2r)^2}.
\tag{D}
\]
Expanding both sides independently confirms the sign and the coefficient \(3b_A+b_B\). If \(b_A\ge b_*>0\), \(r\le M\), and \(0<q\le1\), (C)–(D) imply
\[
\left|
\frac{b_A-\mathcal B(A+qB)}{2b_Aq^2}-r
\right|
\le C_{b_*,M}(q^2+x/q+x^2).
\tag{E}
\]

## 5. The uniform \(m^{-2}+a\) estimate

Apply (E) directly to
\[
A=X_a(h),\qquad B=X_a(\tau_{m^3}f),\qquad q=m^{-1}.
\]
The translated variance bounds provide one upper bound for \(r\), uniform in \(a,m\). The cross-covariance estimate and the positive lower bound on \(\mathbb EX_a(h)^2\) give \(x\le C/m^3\). Thus the right side of (E) is at most \(C m^{-2}\), while its target ratio is
\[
r=\frac{V_a(\tau_{m^3}f)}{V_a(h)}.
\]
Only now use the variance-rounding estimate to replace \(r\) by \(V_a(f)/V_a(h)\). The resulting error is at most \(Ca\), independently of \(m\). This proves the displayed finite-lattice estimate with the claimed uniformity.

This ordering is stronger than first replacing the translated probe inside its standardized fourth moment; that alternative would introduce small-\(q\) factors when the error was later divided by \(q^2\). The written proof avoids that issue completely.

## 6. Multiple limits and full-law implication

Suppose \(\mathcal B_a(h)\to b_h>0\). For all sufficiently small \(a\), the anchor deficit is then bounded below by a fixed \(b_*\). For a fixed \(f\) and each fixed sufficiently large integer \(m\), convergence of the fourth deficit of
\[
h+m^{-1}\tau_{m^3}f
\]
makes \(D_a^f(m)\) converge as \(a\downarrow0\).

The variance ratios lie in a common positive compact interval. Taking limsup and liminf in the uniform reconstruction estimate at each fixed \(m\) bounds their difference by \(2Cm^{-2}\). Sending \(m\to\infty\) forces one positive finite limit. Passing to that limit in the same estimate proves the \(Cm^{-2}\) approximation to it.

There is no exchange of unproved limits here. Each mixed probe is fixed before the mesh tends to zero. The constants being uniform in \(m\) strengthen the finite-scale statement but do not presume convergence on growing physical windows.

The countable family in Section 5 is closed under nonnegative rational sums and integer \(e_1\)-translations, so it contains every required mixed probe. Its real span is dense in Schwartz space by the stated positive-envelope construction. Standardized scalar law convergence gives every scalar moment by the universal Lee–Yang exponential bound. If one of these limits is non-Gaussian, its fourth deficit is strictly positive by the canonical product.

The reconstruction consequently supplies every variance ratio to that anchor. Taking \(f=\psi\) and dividing supplies the ratios to the common reference normalization. All unstandardized scalar moments for the cone therefore converge. Polarization, uniform multilinear moment bounds, strong-\(\mathcal S'\) tightness, and exponential-moment determinacy give one field law, as in the independently reviewed earlier criterion. The anchor evaluation retains positive variance and its non-Gaussian standardized law, so the field limit is non-Gaussian.

## 7. Regular variation and the retained amplitude obstruction

Full normalized field convergence gives all Schwartz second moments. For \(\psi_\lambda(u)=\psi(u/\lambda)\),
\[
\frac{V_{a/\lambda}(\psi)}{V_a(\psi)}
=\mathbb EX_a(\psi_\lambda)^2
\longrightarrow R(\lambda)>0.
\]
The positive variance comparison establishes positivity for each \(\lambda\); continuity of the covariance functional and the Schwartz-continuity of \(\lambda\mapsto\psi_\lambda\) give continuity of \(R\).

Factoring the variance ratio at the intermediate mesh \(a/\lambda\) proves
\[
R(\lambda\mu)=R(\lambda)R(\mu).
\]
The positive continuous characters of the multiplicative positive reals have the form \(R(\lambda)=\lambda^{2\kappa}\). Thus \(V_{1/N}(\psi)=N^{2\kappa}L(N)\) with \(L\) slowly varying. The associated field identity is
\[
X(f(\cdot/\lambda))\stackrel{\mathrm{law}}=\lambda^\kappa X(f).
\]
This is the dilation law asserted in the note; it does not supply arbitrary rotations or special conformal transformations.

A fixed pure power still requires \(L(N)\to A\in(0,\infty)\). The signed logarithmic drift criterion is exactly the integrated derivative of \(\log L(e^t)\), so it is equivalent to that positive finite limit. None of the reconstruction estimates controls this integral. The final scope statement in the reviewed note is therefore accurate.


## Integration record

The optional scope clarification has been incorporated in Section 3: the statement explicitly concerns finite free zero-field states, their infinite free limits, or states satisfying all three displayed inequalities. The mathematical estimates and subsequent proofs are unchanged from the audited hash. The full-sequence investigator also independently checked all sections and the uniform error without requesting a correction.
