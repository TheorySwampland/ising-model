# An exact spectral formula for the actual single-observation fourth budget

2026-10-09 UTC. Unit Ising 3.3.5. Development cache 37; author manuscript, not adopted. Authors: root and complex_strip_author (/root/complex_strip_author). Root proposed the actual-generator investigation, required comparison with the old initial dissipation, and supplied the independent-spin extension. Complex_strip_author derived and wrote the single-observation spectral formula and pointwise generator obstruction. Single_site_spectral_check37 supplied an author-side partial handcheck, including the direct second-moment calculation below. None of these contributors supplies an independent review vote.

The original three-dimensional non-Gaussian conformal full scaling-limit problem remains OPEN. The new finite identity here describes the actual fourth-square budget when the observation set itself is a singleton. It also gives a directly solvable independent-spin benchmark. It does not pay the interacting multi-observation budget.

## 1. What is already proved in the own sources

[PM25–30](posterior-martingale-budget.md) already contain the full innovations cumulant generator, the exact fourth-energy balance, and the nonpositive relative initial slope. In particular, the proposed zero-field repeated-sixth identity and its initial dissipation are not new results of this manuscript.

The one-binary-variable conditional-source argument is already present in [ST15](posterior-star-budget.md), [SW14](posterior-weighted-star-budget.md), and the source-preserving reductions [UR16, UR23–28](unicycle-source-reduction.md) and [CA7, CA12, CA22–26](cactus-source-reduction.md). ST12 and SW11 give
\(k_4(h)=-2(1-\tanh^2h)(1-3\tanh^2h)\) and \(|k_4(h)|\le2\).
Thus the singleton inequality \(\mathcal Q_4(t;\{i\})\le J_{3,\{i\}}\) is already a direct consequence of the old scalar identities. It is not counted here as a new budget theorem.

The additional content is the explicit positive Fourier/Laplace mixture for the actual ratio, all its time-derivative signs, and the failure of a homogeneous pointwise generator closure even when this averaged ratio decreases. The bounded source comparison and directed searches recorded in the source ledger found no earlier statement of this particular mixture or complete monotonicity. No global literature-priority claim is made.

## 2. The unchanged original source and the singleton experiment

Start with the original zero-field spin-flip-invariant prior. In particular it may be a finite ferromagnetic Ising graph with its entire nonnegative linear source
\[
 X=\sum_x w_x\sigma_x,\qquad
 F_i=E_0[X\sigma_i],\qquad V=E_0X^2>0.
 \tag{SB1}
\]
The proof needs only boundedness and oddness of \(X\). It consequently also applies directly to a fixed bounded summable original source, without replacing its spin law by a free law on the observed set. Keep the prescribed rate array \(q\) and choose the observation set \(I=\{i\}\). Write \(q=q_i\). When the original prescription is \(q_x=w_x/\lambda\), that prescription is retained; neither \(w\) nor \(\lambda\) is recalibrated after restricting the observation.

For \(q>0\), observe
\[
 Y_i(t)=\sqrt{tq}\,\sigma_i+Z,\qquad
 h_t=\sqrt{tq}\,Y_i(t)=uS+\sqrt u\,Z,\qquad
 u=tq,\quad S=\sigma_i,
 \tag{SB2}
\]
where \(Z\) is independent standard Gaussian and \(S\) is fair. All fields outside \(I\) are zero. Spin flip and binary conditioning imply
\[
 E_0[X\mid S]=F_iS,\qquad E_hX=F_i\tanh h,\qquad
 \kappa_{4,h}(X,S,S,S)=F_i k_4(h),
 \quad
 k_4(h)=4\operatorname{sech}^2h-6\operatorname{sech}^4h.
 \tag{SB3}
\]
Indeed tilting by \(e^{hS}\) preserves the conditional law given \(S\); differentiating \(E_hX\) three times gives the cumulant. These are three occurrences of the same physical spin, not three observation channels.

The whole singleton tensor and its original normalization are therefore
\[
 \mathcal T(h)=q^3F_i^2k_4(h)^2,\qquad
 \mathcal T(0)=4q^3F_i^2,\qquad
 \mathcal Q_4(t;\{i\})=\frac{E\mathcal T(h_t)}{6V},\qquad
 J_{3,\{i\}}=\frac{4q^3F_i^2}{6V}.
 \tag{SB4}
\]
The full source variance is still \(V\), which generally differs from \(F_i^2\). The conditional-source calculation is used inside the one-source cumulant; it does not replace the observable or its normalization in the original problem.

For \(u>0\), let \(\varphi_u\) be the centered Gaussian density of variance \(u\). The actual marginal field density, with its normalizer retained, is
\[
 p_u(h)=\tfrac12\varphi_u(h-u)+\tfrac12\varphi_u(h+u)
       =e^{-u/2}\cosh(h)\varphi_u(h).
 \tag{SB5}
\]
When \(F_i\ne0\), it follows that
\[
 \frac{\mathcal Q_4(t;\{i\})}{J_{3,\{i\}}}
 =f(u):=\frac14e^{-u/2}E[g(\sqrt u Z)],\qquad
 g(h)=16\operatorname{sech}^3h-48\operatorname{sech}^5h
                        +36\operatorname{sech}^7h.
 \tag{SB6}
\]
Here \(g(h)=\cosh(h)k_4(h)^2\ge0\) and \(g(0)=4\). The factor \(\cosh h\) in SB5 is essential: the expectation in SB6 is derived from the actual signal-plus-noise law.

## 3. A self-contained positive Fourier calculation

Use \(\widehat g(\xi)=\int_{\mathbb R}e^{-i\xi h}g(h)\,dh\). To establish the needed base transform, integrate \(e^{i\xi z}/\cosh z\) on the rectangle with vertices \(-R,R,R+i\pi,-R+i\pi\). For every fixed real \(\xi\), the two vertical integrals tend to zero: their absolute values are at most \(\pi e^{\pi|\xi|}/\sinh R\). The oriented top edge contributes \(e^{-\pi\xi}\) times the bottom integral. The only pole is \(i\pi/2\), whose residue contributes \(2\pi e^{-\pi\xi/2}\). Thus, using evenness to identify the two Fourier sign conventions,
\[
 I_1(\xi):=\widehat{\operatorname{sech}}(\xi)
          =\frac{\pi}{\cosh(\pi\xi/2)}.
 \tag{SB7}
\]
This argument includes \(\xi=0\) and negative \(\xi\); no transform table or unverified special-function identity is imported.

For \(I_p=\widehat{\operatorname{sech}^p}\), differentiate twice and integrate by parts:
\[
 (\operatorname{sech}^p)''=p^2\operatorname{sech}^p
                      -p(p+1)\operatorname{sech}^{p+2},
 \qquad
 I_{p+2}=\frac{p^2+\xi^2}{p(p+1)}I_p.
\]
The exponentially decreasing boundary terms vanish. For the three powers in SB6,
\[
 I_3=\frac{1+\xi^2}{2}I_1,\quad
 I_5=\frac{(1+\xi^2)(9+\xi^2)}{24}I_1,\quad
 I_7=\frac{(1+\xi^2)(9+\xi^2)(25+\xi^2)}{720}I_1.
\]
Combining \(16I_3-48I_5+36I_7\) uses exactly
\[
 8-2(9+\xi^2)+\frac{(9+\xi^2)(25+\xi^2)}{20}
 =\frac{\xi^4-6\xi^2+25}{20}.
\]
Consequently
\[
 \boxed{\quad
 \widehat g(\xi)=
 \frac{\pi(1+\xi^2)[(\xi^2-3)^2+16]}
      {20\cosh(\pi\xi/2)}>0.
 \quad}
 \tag{SB8}
\]
The transform and every polynomial multiple of it are integrable. Fourier inversion, the Gaussian characteristic function, and Fubini now prove the exact actual-law formula
\[
 \boxed{\begin{gathered}
 f(u)=\int_{\mathbb R}e^{-u r(\xi)}\,\nu(d\xi),\qquad
 r(\xi)=\frac{1+\xi^2}{2},\\
 \nu(d\xi)=
 \frac{(1+\xi^2)[(\xi^2-3)^2+16]}
      {160\cosh(\pi\xi/2)}\,d\xi,\qquad \int\nu=1.
 \end{gathered}}
 \tag{SB9}
\]
The denominator \(160\) includes \(1/4\) from SB6 and \(1/(2\pi)\) from inversion. The probability normalization follows by inversion at zero, \(\int\nu=g(0)/4=1\). At \(u=0\), use continuity or this inversion directly, without invoking a variance-zero Gaussian density.

## 4. All-strength consequences and the independent-spin benchmark

All polynomial moments of \(\nu\) are finite. Since \((\operatorname{sech}^p)''(0)=-p\),
\[
 g''(0)=-48+240-252=-60,\qquad
 \int\xi^2\,\nu(d\xi)=-\frac{g''(0)}4=15,\qquad
 \int r\,d\nu=8.
\]
Differentiating SB9 under the integral, including right derivatives at zero, gives
\[
 \boxed{\quad
 (-1)^k f^{(k)}(u)=\int r(\xi)^k e^{-ur(\xi)}\,\nu(d\xi)>0
 \quad(k\ge0,\ u\ge0),\qquad
 f(0)=1,\quad f'(0+)=-8.
 \quad}
 \tag{SB10}
\]
This is complete monotonicity on all finite nonnegative strengths, not just an initial derivative. Jensen's inequality and \(r\ge1/2\) give
\[
 e^{-8u}\le f(u)\le e^{-u/2},\qquad u\ge0;
 \qquad f(u)\longrightarrow0\quad(u\longrightarrow\infty).
 \tag{SB11}
\]
The two bounds are strict for \(u>0\), since the rate law is nonconstant and has no atom at \(1/2\). The initial derivative in the original time is \(\mathcal Q_4'(0;\{i\})=-8q_iJ_{3,\{i\}}\). This recovers a special case of the old initial-flow calculation; the new information is the positive mixture at all strengths. No Taylor-series analyticity at zero is needed.

If \(F_i=0\) or \(q_i=0\), the singleton tensor is identically zero, and the unnormalized identity remains valid. Its normalized ratio is then \(0/0\), so SB9 is not asserted as a ratio for that channel. If \(V=0\), the normalized budgets are not defined; for a nonnegative Ising source \(V\ge\sum_xw_x^2\) makes this the zero-source case.

For a separate finite independent fair-spin prior, retain the full \(X=\sum_xw_x\sigma_x\), its \(V=\sum_xw_x^2\), and an arbitrary finite observation set \(I\) at the prescribed rates. The posterior stays a product, and a joint cumulant with variables in two independent coordinate groups vanishes. Thus the complete tensor contains only the terms with three equal observation indices:
\[
 \mathcal T(h)=\sum_{i\in I}q_i^3w_i^2k_4(h_i)^2,\qquad
 \frac{\mathcal Q_4(t;I)}{J_{3,I}}
 =\sum_{i\in I}\frac{q_i^3w_i^2}{D_I}\,f(tq_i),
 \qquad D_I=\sum_{i\in I}q_i^3w_i^2>0.
 \tag{SB12}
\]
This fixed positive mixture is again completely monotone in \(t\). Zero channels contribute zero; if \(D_I=0\), both tensor energies vanish and no ratio is defined. Unobserved source terms still contribute to the unchanged denominator \(V\). This is an exact independent-spin calibration, including the rate prescription \(q=w/\lambda\) when given. It supplies no independent-spin representation of the original interacting Ising prior.

## 5. A homogeneous pointwise generator bound fails in the same scalar experiment

Take a single fair physical spin with \(X=w\sigma\), \(w>0\), \(\lambda=w\), \(q=w/\lambda=1\), and \(V=w^2\). Source adaptation holds with equality. In a time-consistent realization, \(h_t=t\sigma+B_t^0\). Its conditional drift given the observation record is \(m(h_t)=\tanh h_t\), and subtracting this drift gives the innovations Brownian motion, as in PM2–4. Its scalar generator is therefore
\[
 \mathcal L=\tanh h\,\partial_h+\tfrac12\partial_h^2.
\]
Put \(m=\tanh h\), \(v=1-m^2\), and
\[
 K(h)=\kappa_{4,h}(X,\sigma,\sigma,\sigma)
     =-2wv(1-3m^2),\qquad T(h)=K(h)^2,\qquad
 K'(h)=8wmv(2-3m^2).
\]
At \(h_*=\operatorname{arctanh}(1/\sqrt3)\), one has \(K(h_*)=0\) and \(K'(h_*)=16w/(3\sqrt3)\). The exact chain rule gives
\[
 \boxed{\quad
 T(h_*)=0,\qquad
 \mathcal LT(h_*)=
 [\,2mKK'+(K')^2+KK''\,](h_*)
 =\frac{256w^2}{27}>0.
 \quad}
 \tag{SB13}
\]
For every fixed finite \(C\), continuity gives an open neighborhood of \(h_*\) on which \(\mathcal LT>CT\). At every positive time, SB5 is strictly positive on that neighborhood. Hence a homogeneous pointwise inequality \(\mathcal LT\le CT\) fails even for the complete one-coordinate tensor; requiring it only almost surely under the actual positive-time law does not repair it. A finite time-dependent constant fails at each fixed positive time in the same way.

This does not refute an averaged differential inequality or a bound relative to \(T(0)\). In fact SB9–11 prove decreasing averaged energy in this very experiment. The obstruction is specifically to pointwise homogeneous closure at a zero of the fourth cumulant.

## 6. The remaining interacting multi-coordinate payment

SB3 requires that the whole observation set be \(\{i\}\). It is not a formula for one diagonal entry after other coordinates have also been observed: conditioning on that background changes both the binary bias and the conditional-source coefficient. SB12 uses a product prior explicitly and does not remove this obstruction for an interacting law.

For the actual interacting multi-coordinate problem, PM28 already retains the nonpositive feature-covariance contraction. Its positive fifth-cumulant square, source-leg fourth contraction, and contraction involving two third cumulants remain a coupled positive-time integral that has not been bounded here relative to the original zero-field tensor. No dimension-independent Grönwall estimate, complete-observation passage for such an estimate, original growing-scale posterior budget, positive limiting fourth amplitude, or conformal scaling limit is claimed.

## 7. Exact source and author scope

The source ledger binds the compared own files at remote snapshot 554c225a37d738fe91c235387fdd20f64f05e7fe. Their six complete fetched bodies match the corresponding local UTF-8 texts; this identity check is not a declaration of complete mathematical reading. Fresh mathematical reading for this task was PM LF 1–100 and 427–665; NW LF 119–205; UR LF 1–105, 148–165, 223–290 and 513–539; CA LF 1–87, 135–168, 235–295 and 378–413; ST LF 1–195; SW LF 1–184. Directed search hits in other own files were used only for locating possible prior statements, not as new mathematical premises.

The root AGENTS.md was read in full. Its remote body has one fewer terminal LF than the local guide; their instructions agree, and neither was changed. AGENTS2.md was not read. No peer theorem or external primary-source mathematical input was newly adopted: the binary and Fourier calculations are proved above. Previous complete reviews of PM, ST, SW, UR or CA are not reviews of SB1–13.

The author-side partial check is batch37-single-site-partial-check.md, 6587 bytes / 120 LF, SHA256 ef3d75cd147e64627e57d723808d6a05ee15a752f804d8c51b1dfa1104051d46, Git blob dc2851074ecad4bb2ab1e2d99622b988b8829946. It was fully read by the main author. It covers the singleton calculation and pointwise obstruction, not SB12 or a complete new manuscript review. SB12 was supplied by root and checked analytically by the main author.

Mathematical programs, enumeration, simulation, symbolic or numerical checks, and legacy checker replays: zero. Tools were used only for reading, writing and text/byte identity metadata. Only new batch37 scratch files are written. The repository, remote, other units and previous frozen files are unchanged by this author task. This body and its exact source ledger require a fresh complete nonauthor review before adoption. Development 37 is excluded from the already frozen publication batch 30.
