# Independent review of the monotone variance envelope

Date: 2026-10-06. Reviewer: radial branch of Ising 3.3.2 batch 13. Reviewed author manuscript: `/workspace/scratch/721cd34a7607/batch13-amplitude-variance-density-envelope.md`, complete Sections 1–7 and VE1–VE34. Reviewed SHA256: `88e2966606bba80dcbcc6ce57a9d3f562bc8d10ce2abacdeb2b1287d1fb09e75`. The author file, repository guide, and every existing unit file remained read-only.

## 1. Verdict

**Pass.** The proof establishes, in the prescribed critical free nearest-neighbor Ising state on \(\mathbb Z^3\), that for every fixed \(0<\rho<2/3\) there is \(a_\rho>0\) such that

\[
\liminf_{T\to\infty}\frac1T\int_1^{e^T}
\mathbf1_{\{V_N\ge a_\rho N^{9/2}\}}\frac{dN}{N}\ge\rho.
\]

The future envelope is finite, comparable to the actual Gaussian susceptibility, and locally Lipschitz without requiring an attained supremum. The upgraded memory barrier is valid. The complete-excursion gain is at most one quarter of the excursion duration, with no additive loss per excursion. Countably many excursions can therefore be summed, and the final extension covers every terminal time. No mathematical correction to the manuscript is requested.

The result is unconditional variance recurrence. It does not prove an all-tail positive amplitude, regular variation, convergence of the effective exponent, a fixed pure-power amplitude, scalar or field-law uniqueness, or a persistent non-Gaussian anchor. In particular the threshold may depend on \(\rho\); the proof does not assert one positive threshold with density at least \(2/3\).

## 2. Actual input and its precise memory normalization

The complete prior manuscript `work/gaussian-radius-memory.md` and its complete independent `work/review-gaussian-radius-memory.md` were freshly read for this audit. The Gaussian radius \(\mathcal H_N\) in that manuscript is the present \(H_N\), with width \(2N\) in the denominator of its squared radius. Its relation to the actual Gaussian source variance is exactly

\[
V_N=\pi^{3/2}N^3H_N(1+e_N),\qquad
|e_N|+|\dot e_N|\le Ce^{-cN^2}.
\]

The prefactor follows by completing the square in both source weights; the translated lattice Gaussian has phase \((-1)^{m\cdot z}\). The full positive covariance Fourier measure gives \(0\le\dot{\log H_N}\le3\), with no omitted Poisson index or spectral-density hypothesis. Thus the derivative of \(a(t)=e^{-2t}H_{e^t}\) is between \(-2a\) and \(a\), exactly as needed by VE16.

The primary Duminil-Copin–Panis critical inequality enters only through the retained full GM proof. Its shell comparison gives

\[
H_N^2(1+I_N)\ge cN^3,\qquad I_N=NK_N/H_N,
\]

where \(K_N\) retains the factor \((1+|x|^2)^{-1/2}\). The exact gamma integral is

\[
I_N=\frac1{\sqrt\pi}\int_0^1\frac{H_{uN}}{H_N}
\frac{e^{-(u^{-2}-1)/(4N^2)}}{u^2\sqrt{1-u^2}}\,du.
\]

The reviewer independently checked its Jacobian and the change \(R=e^{t-s}\). Dividing the corresponding \(K_N\) integral by \(N^{1/2}\) produces the kernel \(e^{-s/2}\), with a fixed bounded contribution from \(R<1\). The singularity at \(s=0\) is integrable after using \((\log y)'\ge-3/2\). Consequently the actual quantities obey

\[
\frac{K_{e^t}}{e^{t/2}}\le C[y(t)+Z(t)],\qquad
y(t)^2+y(t)\frac{K_{e^t}}{e^{t/2}}\ge c,
\]

and hence \(y(y+Z)\ge c_0\). The inequality direction in this insertion is correct. The fixed ultraviolet head in \(Z\) is retained and does not vary with the final scale.

The full prior independent GM review includes the legitimate quadratic transverse transfer-matrix proof of the off-axis gradient estimate. This audit inspected that proof in full: the positive observable is \(\sigma_0+\sigma_a\), the transfer matrix is \(DBD\), and its one-site factors have eigenvalues \(2\cosh\beta\) and \(2\sinh\beta\). It uses the actual mass \(1+G((0,a))\), rather than an incorrect unit mass for an off-axis entry. No new positivity claim about a single off-axis spectral entry is used in the envelope proof.

The primary Duminil-Copin–Panis article itself was not freshly reopened in this review. Its full Ising proof remains an already audited input, and the manuscript's author separately reports fresh primary reading. The present reading depth is kept distinct from that report.

## 3. The all-ratio infrared input and a fixed-domain proof clarification

The full retained `work/review-fourth-moment-variance.md` was read, followed by a fresh reading of the cached primary Aizenman–Duminil-Copin TeX source from its spectral representation through the complete proof of Theorem 5.6. The primary statement is for nearest-neighbor ferromagnets in \(d>2\), at \(\beta\le\beta_c\), with one constant for all \(L\ge\ell\ge1\):

\[
\chi_L/L^2\le(C/\beta)\chi_\ell/\ell^2.
\]

At the fixed positive \(\beta_c\), the factor \(1/\beta_c\) is a constant. There is no iteration of fixed-ratio inequalities in VE7 or VE13.

The printed proof's final Fourier conversion loses the volume prefactor, as already recorded in the retained review. The following detailed version also keeps every comparison in its small Fourier domain. It is a verification of the adopted all-ratio input in the present Ising case, not a new infrared theorem.

Work first at \(\beta<\beta_c\), where the Fourier density \(F_\beta(p)\) is nonnegative and continuous. The freshly read primary Proposition 5.4 gives coordinatewise decrease in \(|p_i|\) and increase of \(p_1^2F_\beta(p_1,0_\perp)\) on \([0,\pi]\). Corollary 5.5 supplies

\[
F_\beta(\|p\|_\infty e_1)\ge F_\beta(p)
\ge F_\beta(\|p\|_1e_1)-C/\beta
\]

on the stated small domain. Fix \(r=\pi/(4d)\), and in the large-width Fourier integral restrict to the cube

\[
Q_{L,\ell}=[-r\ell/L,r\ell/L]^d.
\]

This costs only a fixed factor. In each coordinate, the integral outside its small interval is at most its boundary value times the Gaussian tail; the integral inside is at least the same boundary value times the inner Gaussian mass. After setting \(u=Lp_i\), the ratio is bounded uniformly because the cutoff is \(r\ell\ge r\). Apply this argument successively in the coordinates, keeping the other coordinates fixed. It uses coordinatewise Fourier monotonicity and positivity, and is valid whether the boundary value vanishes or is positive.

For \(p\in Q_{L,\ell}\), put \(q=(L/\ell)p\). Then \(\|q\|_1\le dr=\pi/4\), so the entire axial comparison lies in \([0,\pi]\), and the vector comparison lies in Corollary 5.5's fundamental domain. Apart from the irrelevant point \(p=0\),

\[
F_\beta(p)
\le F_\beta(\|p\|_\infty e_1)
\le (dL/\ell)^2F_\beta(\|q\|_1e_1)
\le (dL/\ell)^2[F_\beta(q)+C/\beta].
\]

For the Gaussian source with weight \(e^{-|x|^2/L^2}\), the exact theta formula gives, up to dimension-dependent constants,

\[
\widetilde\chi_L\asymp L^d I_L,\qquad
I_L=\int_{[-\pi,\pi]^d}e^{-L^2|p|^2/4}F_\beta(p)\,dp.
\]

All nonzero theta terms are retained in the comparison. The constant \(1/4\) may be changed by a fixed width rescaling; it must be kept consistently on both sides of the following calculation. Changing variables on the small cube gives

\[
I_L\le C(L/\ell)^{2-d}
\left[I_\ell+\beta^{-1}\ell^{-d}\right].
\]

The \(\ell^{-d}\) in the additive term is the integral of the Gaussian, rather than the volume of the whole torus. Multiplying by \(L^d\) gives exactly

\[
\widetilde\chi_L\le C(L/\ell)^2
[\widetilde\chi_\ell+C/\beta].
\]

For the fixed Ising interaction, work with \(\beta\) in a fixed interval immediately below \(\beta_c>0\); the onsite term \(\widetilde\chi_\ell\ge1\) absorbs the additive constant. MMS compares the smoothed and box susceptibilities with fixed constants. The already retained critical continuity passes each finite box susceptibility as \(\beta\uparrow\beta_c\), giving VE7 in exactly the actual state used by the envelope proof. This audit has not reconstructed the primary critical-continuity theorem itself.

This fixed-small-cube implementation avoids both an out-of-domain axial Fourier argument and the missing Fourier-volume factor. Neither changes the stated all-ratio conclusion adopted by the author.

## 4. Gaussian comparison and the future supremum

VE12 is valid for every real \(N\ge1\). The inner cube \(\|x\|_\infty\le\lfloor N\rfloor\) has Gaussian weight at least \(e^{-3/4}\). On each successive dyadic shell, the Gaussian factor decreases at least as \(e^{-c4^j}\), while the all-ratio inequality bounds the enlarged susceptibility by \(C4^j\chi_{\lfloor N\rfloor}\). One convergent positive series proves the upper comparison; floor ratios cost at most a fixed factor. Thus

\[
H_M/M^2\le C_AH_N/N^2\qquad(M\ge N\ge1)
\]

with one \(C_A\), exactly as VE13 requires.

Set \(a(t)=e^{-2t}H_{e^t}\) and \(A(t)=\sup_{u\ge t}a(u)\). For every fixed \(t\), VE13 bounds the entire supremum by \(C_Aa(t)<\infty\). Taking \(u=t\) gives its positive lower bound. Monotonicity of \(A\) is immediate from its defining family of sets.

The lower time comparison does not presume that the supremum is attained. Fix \(s\ge0\). For every \(u\ge t+s\), \(A(t+s)\ge a(u)\). For every \(u\in[t,t+s)\), the lower logarithmic derivative of \(a\) gives

\[
A(t+s)\ge a(t+s)\ge e^{-2(t+s-u)}a(u)\ge e^{-2s}a(u).
\]

Taking the supremum proves \(e^{-2s}A(t)\le A(t+s)\le A(t)\). Thus \(\log A\) is genuinely 2-Lipschitz, even when the supremum is approached only at arbitrarily distant widths. For \(Y=e^{t/2}A\), the derivative bounds are therefore \(-3/2\le(\log Y)'\le1/2\) almost everywhere, and \(y\le Y\le C_Ay\). The future envelope stays comparable to the same actual covariance; no future limiting exponent is assumed.

## 5. Memory comparison and the product barrier

The memory \(W\) is continuously differentiable because \(Y\) is continuous. Its defining initial head gives \(W\ge Z\). Since \(Y\) is locally absolutely continuous, so is \(Q=W-Y\), and

\[
Q'=Y-W/2-Y'\ge Y/2-W/2=-Q/2
\]

almost everywhere. The initial value is nonnegative. Integrating the derivative of \(e^{t/2}Q\) gives \(W\ge Y\) at every nonnegative time. In particular \((\log W)'=Y/W-1/2\) lies in \((-1/2,1/2]\).

The native input and positive comparisons imply \(Y(Y+W)\ge c_0\) on the prescribed tail. Because \(Y\le W\), one has \(Y(Y+W)\le2YW\), so

\[
YW\ge c_0/2=:c_*,\qquad W^2\ge YW\ge c_*.
\]

Both directions in this inference are correct. The barrier is immediate on the tail; there is no hidden eventual crossing argument or assumption that \(Y\) has a positive limit. On \(Y\le\eta\), it gives

\[
Y/W=Y^2/(YW)\le\eta^2/c_*,\qquad
(\log W)'\le-(1/2-\eta^2/c_*)=-b_\eta.
\]

The condition \(\eta^2/c_*<1/2\) is exactly what is needed for a positive low-time loss and for the convex-combination step below.

## 6. The complete-excursion gain

For a bounded high component \((a,b)\) with \(Y(a)=Y(b)=\eta\), let \(D=b-a\). Integrating the two slope bounds separately from the left and right endpoints gives

\[
Y(a+r)\le\eta\min\{e^{r/2},e^{3(D-r)/2}\},\quad0\le r\le D.
\]

The exponents meet at \(r=3D/4\). Solving the exact memory ODE and integrating the envelope gives

\[
W(b)\le e^{-D/2}W(a)+\eta I(D),\qquad
I(D)=2e^{D/4}-1-e^{-D/2}.
\]

The integral was independently recalculated: on the first part the integrand is \(e^{r-D/2}\); on the second part it is \(e^{D-r}\). Their contributions are \(e^{D/4}-e^{-D/2}\) and \(e^{D/4}-1\), respectively.

At the left endpoint, \(\eta W(a)\ge c_*\). Since \(I(D)\ge0\),

\[
W(b)/W(a)\le e^{-D/2}+\epsilon_\eta I(D)
\le(1-2\epsilon_\eta)e^{-D/2}+2\epsilon_\eta e^{D/4}
\le e^{D/4}.
\]

The middle inequality uses \(e^{-D/2}\le1\). Its coefficients are nonnegative and sum to one. Hence the gain of \(\log W\) over every complete high interval is at most \(D/4\). This argument is valid also as \(D\downarrow0\): there is **no fixed additive gain per excursion**, which is essential when there are infinitely many small components. The proof does not claim a pointwise \(1/4\) derivative upper bound inside a high excursion.

## 7. Countable components and every terminal time

Choose \(S\) on the low set after the product barrier begins. If no such low times exist eventually, the desired high density is one. For a later low endpoint \(T\), the high set in \((S,T)\) is a countable union of disjoint bounded open intervals. By continuity, each finite endpoint has \(Y=\eta\), including an endpoint at \(S\) or \(T\) when its value equals \(\eta\).

On \([S,T]\), \(\log W\) is absolutely continuous and its derivative has absolute value at most \(1/2\). Its integral over the high set is therefore the countably additive sum of its integrals over the open components. Each integral is bounded by one quarter of its component length, as just proved. The derivative bound \(-b_\eta\) applies on the low set, including any positive-measure portion of the level set \(Y=\eta\). There is no omitted singular contribution at accumulating endpoints, because the function is absolutely continuous.

Thus, writing \(m=|E_\eta\cap[S,T]|\),

\[
\log W(T)-\log W(S)\le m/4-b_\eta(T-S-m).
\]

The lower barrier bounds its left side below by \(\tfrac12\log c_* -\log W(S)\), uniformly in \(T\). This gives VE31 with

\[
r_\eta=\frac{b_\eta}{1/4+b_\eta},\qquad
C_S=\frac{\max\{0,\log W(S)-\tfrac12\log c_*\}}{1/4+b_\eta}.
\]

If \(T\) lies inside a high component, its left endpoint \(a\ge S\) is a low endpoint. The entire interval from \(a\) to \(T\) is high, so

\[
m_\eta(S,T)=m_\eta(S,a)+(T-a)
\ge r_\eta(a-S)-C_S+(T-a)
\ge r_\eta(T-S)-C_S.
\]

This works for an unbounded final high component as well. The value \(r_\eta\le1\) is the only inequality needed in the last step. Consequently the density lower bound holds along all terminal times, not just a subsequence of low endpoints.

With \(\epsilon_\eta=\eta^2/c_*\),

\[
r_\eta=\frac{1/2-\epsilon_\eta}{3/4-\epsilon_\eta}\longrightarrow\frac23
\quad(\eta\downarrow0).
\]

At \(\epsilon_\eta=1/8\), the value is \(3/5\), as stated. For each \(\rho<2/3\), choose one fixed small \(\eta\) before taking any density limit.

## 8. Return to the physical variance and remaining scope

The same high set satisfies \(y>\eta/C_A\) by the actual comparison \(Y\le C_Ay\). For all sufficiently large widths the exact pair factor has \(1+e_N\ge1/2\). Hence

\[
V_N\ge\frac{\pi^{3/2}\eta}{2C_A}N^{9/2}
\]

on that set, up to one fixed initial interval. The change of variable \(N=e^t\) is exact, and that initial interval has zero logarithmic density. This completes the claimed recurrence with the correct threshold and exponent.

The proof does not make the threshold independent of \(\rho\), or show that the low set eventually disappears. No convergence of \(A\), \(Y\), \(W\), \(H_N/N^{3/2}\), or \(k_N\) is assumed. In particular the future supremum being monotone does not mean the actual normalized amplitude is monotone. The original centered amplitude primitive and the separate signed surplus-radius primitive remain unproved.

No checker or simulation was used in this review. Exact hashing records the inspected files and the precise primary TeX slice; it is not being used as a mathematical certificate.

## 9. Reading record

Fresh complete reading for this review:

* the author manuscript, VE1–VE34 and all source/scope text;
* `work/gaussian-radius-memory.md`, GM1–GM46 and its final source and limitation sections;
* `work/review-gaussian-radius-memory.md`, including the whole quadratic transverse spectral repair;
* `work/review-fourth-moment-variance.md`.

Fresh primary reading from the retained source copy:

* `source-audit-input/research/critical-3d-ising-conformal-limit/input/arxiv/1912.07973v4/source/4D_triviality_June_2021_final.tex`, subsection `sec:3.2`, from its spectral representation through the complete proof of `prop_mon_chi` and the immediate infrared corollary. This includes the transfer-monotonicity statement and proof, the diagonal Fourier comparison, Theorem 5.6, its critical-passage statement, and all Fourier scale factors. The primary Appendix A.3 and the primary critical-continuity theorem were not freshly reread.

The earlier current-surplus research in this same turn read other Gaussian and current proofs. Those readings are not needed to certify the new excursion argument and are not silently promoted to fresh complete readings of the primary Duminil-Copin–Panis article. The companion metadata gives byte counts, SHA256 values, and exact local read scopes.
