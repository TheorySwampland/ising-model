# Uniform Gaussian-enveloped target prediction

Adopted in Ising 3.3.3, batch 80, with the [complete independent nonauthor review](../../../../../../work/review-gaussian-enveloped-target-prediction.md). The frozen 294-LF manuscript is unchanged. Its original same-SQ Binder-defect-zero hypothesis, original w calibration, deterministic target envelope and fixed multiplier ceiling remain required; all-strength conclusions concern full bulk only. [Sources and exact scope](../../../../../uniform-target-prediction-source-audit.md).

2026-10-08 UTC. Ising 3.3.3. Authors: retained_profile_continuation and the coordinating root. This is a new author candidate after the frozen FP manuscript. It has not received an independent nonauthor review. FP and AS remain unchanged.

The theorem extends actual Gaussian-versus-linear prediction from one fixed positive source target to every deterministic signed target in a Gaussian coefficient envelope, including arrays that vary with the scale. Observation precision is still calibrated by the original source \(w\). For positive targets, a finite positive measure on the full original marked-current space avoids any lower bound on the target's own variance. A direct actual-channel data-processing argument, noticed after FP froze, supplies the small anisotropic likelihood input from published DX alone. This proof does not depend on adoption of FP or AS.

## 1. Fixed original normalization and target classes

Keep the original critical zero-field nearest-neighbor free Ising state, exactly its prescribed SQ radii, and
\[
 w_i=e^{-|i|^2/(2R^2)},\quad W=\sum_iw_i,\quad
 \lambda=(G*w)_0,\quad q_i=w_i/\lambda,\quad
 X_w=\sum_iw_i\sigma_i,\quad V_w=EX_w^2,\quad
 \delta_R=-\kappa_4(X_w)/(2V_w^2).
 \tag{UT1}
\]
The existing SQ inputs are \(G*w\le\lambda\), \(c_0\le V_w/(\lambda W)\le1\), \(W\asymp R^3\), the normalized covariance envelope
\(G(i,j)\le C(\lambda/W)\max\{1,(R/(1+|i-j|_\infty))^{3/2}\}\),
and the critical infrared bound \(G(i,j)\le C/(1+|i-j|_\infty)\) recorded in [DX]/[SHF]. The limiting hypothesis is a specified branch of this same SQ list with \(\delta_R\to0\). Its existence is not proved. None of \(q,\lambda,V_w,\delta_R\) is redefined for a new target or observer.

Fix \(0\le B<\infty\). Let \(b=(b_i)\) be a deterministic real array with \(|b_i|\le Bw_i\), and set \(X_b=\sum_i b_i\sigma_i\), \(V_b=EX_b^2\). The sum is absolutely convergent at each fixed \(R\). The nonnegative covariance entries give \(0\le V_b\le B^2V_w\), also for signed \(b\), by comparison with \(|b|\). All targets have mean zero.

For a deterministic diagonal \(D=\operatorname{diag}(d_i)\), \(0\le D\le MI\), \(0\le M<\infty\), use the actual complete record
\[
 Y_{D,i}=\sqrt{q_id_i}\,\sigma_i+Z_i,\quad
 \mathcal G_D=\sigma(Y_{D,i}:i\in\mathbb Z^3),\quad
 \Delta_{b,R}(D)=
 \frac{E|E[X_b\mid\mathcal G_D]|^2-P_{\rm lin}(D;X_b)}{V_w}.
 \tag{UT2}
\]
The \(Z_i\) are independent standard Gaussians, independent of spins and all current geometry. Here \(P_{\rm lin}\) is projection energy onto the closed deterministic linear span of those same physical outputs. Independent Gaussian coordinates with \(d_i=0\) contribute no information. Both \(b\) and \(D\) may depend on \(R\) and on each other as deterministic arrays, but not on sampled currents, spins, native geometry, vacancies or outputs.

For \(0\le b\le Bw\), Section 2 defines a finite positive original-current measure \(\mathfrak Q_b\). With \(C\) its complete positive-union component and \(M_D(C)=\sum_{i\in C}q_id_i\), set
\[
 L_{b,R}(D)=\int e^{-M_D}\,d\mathfrak Q_b,\quad
 \mathcal E_{b,R}(D)=
 \int e^{-M_D}\,[\Xi_C(D)-1]\,d\mathfrak Q_b .
 \tag{UT3}
\]
The true likelihood second moment \(\Xi_C(D)\) compares the genuine free deleted-model output with the original output, both using \(q_id_i\) and zero signals on deleted sites. It is independent of the choice of target \(b\). Section 3 proves its actual complete-record meaning at every fixed finite ceiling \(M\).

**Theorem.** On the specified \(\delta_R\to0\) branch, for every fixed \(0\le B,M<\infty\),
\[
 \sup_{\substack{|b_i|\le Bw_i\\0\le D\le MI}}\Delta_{b,R}(D)\to0,\qquad
 \sup_{\substack{0\le b_i\le Bw_i\\0\le D\le MI}}\mathcal E_{b,R}(D)\to0 .
 \tag{UT4}
\]
For the full bulk record \(D=tI\), every finite \(t\ge0\) is allowed, and
\[
 \begin{split}
 \sup_{\substack{|b_i|\le Bw_i\\t\ge0}}\Delta_{b,R}(tI)&\to0,&
 \sup_{\substack{|b_i|\le Bw_i\\t>0}}t^{-3}\Delta_{b,R}(tI)&\to0,\\
 \sup_{\substack{0\le b_i\le Bw_i\\t\ge0}}\mathcal E_{b,R}(tI)&\to0,&
 \sup_{\substack{0\le b_i\le Bw_i\\t>0}}t^{-2}\mathcal E_{b,R}(tI)&\to0 .
 \end{split}
 \tag{UT5}
\]
No division by \(V_b\) occurs. There is no claim for a signed current measure or a positive likelihood excess indexed by signed \(b\). All \(t\)'s in UT5 are finite, and no observation at \(t=\infty\) is constructed.

## 2. Domination on the complete original marked-current space

Let \(\mathcal Q_w\) be [ID]'s actual full summable-source ordered-pair-plus-vacuum law. Its record retains ordered physical endpoints \(a,a'\), including repetitions, and both colors' complete integer-current data in their marked positive-union component \(C\). Its endpoint weights are \(w_aw_{a'}G(a,a')/V_w\); conditional on the marks, the first current has sources \(a\triangle a'\) and the second is vacuum. It is independent of the new target spins and noises. This is not the one-current native record, a collision-conditioned four-source law, an independent vacancy law or an escort.

Because every \(w_i>0\), for \(0\le b\le Bw\) define directly on this space
\[
 \Theta_b(a,a')=\frac{b_ab_{a'}}{w_aw_{a'}},\qquad
 d\mathfrak Q_b=\Theta_b\,d\mathcal Q_w,\qquad
 0\le\mathfrak Q_b\le B^2\mathcal Q_w,\qquad
 \mathfrak Q_b(1)=m_b:=V_b/V_w\le B^2 .
 \tag{UT6}
\]
The mass identity is the original two-point sum, with all repeated marks. If \(V_b>0\), this finite measure equals \((V_b/V_w)\mathcal Q_b\), where \(\mathcal Q_b\) has endpoint source \(b\) and the same conditional current law. That identification is not used to divide an estimate by \(V_b\). For \(b=0\), UT6 simply gives the zero measure.

The complete marked record matters in UT6: its Radon–Nikodym density is an explicit endpoint function. Marginalizing to \(C\) preserves the domination, though that marginal density need not be the same endpoint expression. No equality of endpoint marginals is being used to substitute a different joint current law.

For a genuine finite free box \(H\), retain the full denominator \(V_w\) and use targets \(b|_H,w|_H\). The exact finite measure is
\[
 d\mathfrak Q_{b,H}
 =\frac{V_{w,H}}{V_w}\Theta_b\,d\mathcal Q_{w,H},
 \qquad \mathfrak Q_{b,H}(1)=V_{b,H}/V_w .
 \tag{UT7}
\]
[ID], ID10/ID13, gives complete marked-record TV convergence of \(\mathcal Q_{w,H}\), and full-source summability gives \(V_{w,H}\to V_w\). The bounded density \(\Theta_b\le B^2\) therefore passes UT7 in total variation to UT6 at fixed \(R\). Equivalently it is ID's original finite-positive-measure construction with the two mark weights \(b_ab_{a'}/V_w\). This retains the actual free current laws, their physical coincidences and all source marks. No lower bound for \(V_b/V_w\), or a uniform outer threshold as \(R\) varies, is needed.

## 3. Published DX, actual data processing, and full output likelihoods

Let \(P_{0,D}\) be the original output law and \(P_{C,D}\) the output from the genuine free state on \(\mathbb Z^3\setminus C\), with zero spin signals on \(C\). Define probability measures
\(\mathsf P_{0,D}=\mathcal Q_w(d\omega)P_{0,D}(dy)\) and
\(\mathsf P_{1,D}=\mathcal Q_w(d\omega)P_{C(\omega),D}(dy)\),
where \(\omega\) is the full original marked record. Published [DX], DX20, gives a fixed \(t_*>0\) and \(\varepsilon_R\to0\) such that, in both directions,
\[
 \chi^2(\mathsf P_{1,tI}\Vert\mathsf P_{0,tI}),\quad
 \chi^2(\mathsf P_{0,tI}\Vert\mathsf P_{1,tI})
 \le t^2\varepsilon_R,\qquad 0<t\le t_* .
 \tag{UT8}
\]
DX formulates the likelihood after retaining \(C\); adjoining the rest of \(\omega\) changes neither density nor divergence, since the alternative output depends only on \(C\). Its original \(w,q,V_w,\delta_R\) and same-SQ inputs remain in force.

For any \(0\le D\le tI\), keep \(\omega\) and apply the same product-coordinate Markov kernel in both experiments:
\[
 Y_D=\sqrt{D/t}\,Y_{tI}+(I-D/t)^{1/2}Z' .
 \tag{UT9}
\]
Conditional on the surviving spins, its independent noise has covariance \(I\), and its signal is exactly \(\sqrt{qD}\,\zeta\). Deleted signals remain zero. At \(d_i=0\) the new coordinate is pure independent noise, and at \(d_i=t\) it is unchanged. The countable kernel is defined coordinatewise on the product space and never requires \(Y\in\ell^2\).

For clarity, chi-square contracts here by an exact conditional expectation. On the strong original joint experiment extended by this kernel, let \(L_t=d\mathsf P_{1,tI}/d\mathsf P_{0,tI}\). Its weak likelihood is \(E[L_t\mid\omega,Y_D]\), as follows by testing every bounded function of \((\omega,Y_D)\). Jensen for \((x-1)^2\) bounds the weak chi-square by \(E(L_t-1)^2\). Repeat under the strong alternative measure with its reverse density for the other direction. Thus
\[
 \sup_{\substack{0<t\le t_*\\0\le D\le tI}}t^{-2}
 \chi^2(\mathsf P_{1,D}\Vert\mathsf P_{0,D}),\quad
 \sup_{\substack{0<t\le t_*\\0\le D\le tI}}t^{-2}
 \chi^2(\mathsf P_{0,D}\Vert\mathsf P_{1,D})
 \le\varepsilon_R .
 \tag{UT10}
\]
This is a proof directly from published DX, not an assertion of monotonicity of nonlinear-minus-linear prediction. It also does not invoke an anisotropic matched-reference matrix, a different covariance normalization, or the unadopted FP theorem.

We need the actual likelihood at all fixed bounded \(D\), beyond UT10's small range. At each fixed \(R\), \(Q_R^{\rm tot}=\sum_iq_i<\infty\). For any original or genuine deleted finite-observer signal \(\eta_i=\sqrt{q_id_i}\zeta_i\), its zero-field law has \(E\eta=0\) and \(|\eta|^2\le MQ_R^{\rm tot}\). Jensen and an independent copy \(\eta'\) give
\[
 p(y)\ge\varphi_I(y)e^{-MQ_R^{\rm tot}/2},\quad
 \int p^2/\varphi_I=E e^{\eta\cdot\eta'}\le e^{MQ_R^{\rm tot}},\quad
 \int p_1^2/p_0,\ \int p_0^2/p_1\le e^{3MQ_R^{\rm tot}/2}.
 \tag{UT11}
\]
This constant is used only at fixed \(R,M\), not multiplied into a scale error. For each fixed finite observer \(I\), put \(Q_I=\sum_{i\in I}q_i\). The additional upper bound \(p_k(y)\le\varphi_I(y)e^{\sqrt{MQ_I}|y|}\) gives a common integrable majorant for both quotients, uniform over \(H,C\). Fixed-\(C\) genuine free spin-marginal convergence and [ID]'s complete original-current TV therefore pass their averages through true free outer boxes.

On the consistent actual countable output spaces, reveal all of \(\omega\) and successively \(Y_{I_n}\). Finite ratios \(p_{C,I_n,D}/p_{0,I_n,D}\) are a mean-one likelihood martingale under \(\mathsf P_{0,D}\), bounded in \(L^2\) by UT11. Its \(L^2\) limit defines the actual alternative on every finite cylinder, hence is the full alternative density. The reverse argument gives mutual absolute continuity. Denote its disintegrated second moment by \(\Xi_C(D)\). In the small range UT10 supplies the sharper bound. In particular
\[
 0\le\mathcal E_{b,R}(D)\le B^2\mathcal E_{w,R}(D)
       \le B^2t^2\varepsilon_R
 \quad(0\le D\le tI,\ 0<t\le t_*),
 \tag{UT12}
\]
where the first comparison uses the finite-measure domination UT6 and the nonnegative integrand, and the last uses \(e^{-M_D}\le1\) and UT10. The common true output denominator and original geometry law have not been changed.

## 4. Exact source-dependent split with a fixed denominator

For a finite graph and \(b\ge0\), the [NW] signed-field identity uses the internal positive weights
\(W_b(C)=\sum_{a,a'\in C}b_ab_{a'}W_{aa'}(C)\), and gives
\[
 \operatorname{Var}_hX_{b|H}=\sum_CW_b(C)r_C(h)^2,\quad
 \mathfrak Q_{b,H}(C)=W_b(C)a_C^2/V_w,\quad
 \frac{p_{C,D}}{p_{0,D}}=e^{M_{D|I}(C)/2}r_C(h)/a_C .
 \tag{UT13}
\]
Here \(a_C=Z_{H\setminus C}(0)/Z_H(0)\), \(r_C(h)=Z_{H\setminus C}(h)/Z_H(h)\), \(h_i=\sqrt{q_id_i}Y_i\), and \(Z_A(h)=2^{-|A|}\sum_{\sigma_A}\exp(\sum_{e\subset A}J_e\sigma_e+\sum_{i\in A}h_i\sigma_i)\). These are the same actual output ratios for every \(b\); only the positive source weight changes. Repeated physical source labels are included in \(W_b\). The signed-field switching identity is algebraic and absolutely convergent, not a signed-current probability.

Multiplying the two original partition factors gives the exact finite identity
\[
 \frac{E\operatorname{Var}(X_{b|H}\mid Y_I)}{V_w}
       =\int e^{-M_{D|I}(C)}\Xi_{C,I}(D)\,d\mathfrak Q_{b,H}.
 \tag{UT14}
\]
It remains true with zero source, without normalizing \(\mathfrak Q_{b,H}\). At fixed \(R,I,b,D\), UT7, UT11 and the common quotient majorant pass the right side exactly. The target tail is bounded by \(B\sum_{i\notin J}w_i\), uniformly over outer boxes. \(L^2\) contraction of conditional expectations and finite-target mixture convergence pass the left side, first at finite target and then as \(J\) increases. Next increase the observer \(I_n\): predictors converge in \(L^2\), likelihood squares in \(L^1(\mathsf P_{0,D})\), and \(e^{-M_{D|I_n}}\) boundedly. Multiplication by \(\Theta_b\le B^2\) preserves that convergence. Thus
\[
 \frac{{\rm MMSE}_{G,R}(D;X_b)}{V_w}
       =L_{b,R}(D)+\mathcal E_{b,R}(D)
 \quad(b\ge0)
 \tag{UT15}
\]
holds with equality for the actual full record.

Let \(K=\sqrt qG\sqrt q\), \(u_b=b/\sqrt q\), \(v_b=K^{1/2}u_b\). The original Schur bound gives \(0\preceq K\preceq I\), and
\[
 \|u_b\|^2\le B^2\lambda W,\qquad
 \|v_b\|^2=V_b,\qquad C_D=I+\sqrt D K\sqrt D .
\]
The \(L^2\) series \(a\cdot Y_D\), \(a\in\ell^2\), has covariance \(C_D\) between \(I\) and \((1+M)I\). Its range is the closed finite-coordinate linear span. The target/output covariance is \(\sqrt D Ku_b\). The usual projection formula and
\(I-A^*(I+AA^*)^{-1}A=(I+A^*A)^{-1}\), with \(A=\sqrt D K^{1/2}\), give
\[
 H_{b,R}(D):=\frac{{\rm MMSE}_{\rm lin,R}(D;X_b)}{V_w}
 =\frac{\langle v_b,(I+K^{1/2}DK^{1/2})^{-1}v_b\rangle}{V_w}.
 \tag{UT16}
\]
No inverse of \(K\), commutation of \(D,K\), or infinite whitening is used. Combining actual projection energies with UT15 yields
\[
 H_{b,R}(D)-L_{b,R}(D)
       =\Delta_{b,R}(D)+\mathcal E_{b,R}(D)\ge0
 \quad(b\ge0).
 \tag{UT17}
\]
Both \(H,L\) lie between zero and \(m_b=V_b/V_w\).

Fix once an admissible positive \(\beta\) from published [SHF], SHF22–SHF25. Its bounded original-\(w\) error \(e_R\) tends to zero on the stated branch, and its constant \(C_\beta\) is independent of target, graph and observer. That result supplies for all real \(|b|\le Bw\), zero multipliers and arbitrary observers,
\[
 \Delta_{b,R}(D)\le C_\beta t^3e_R
       \sum_i b_i^2/(q_iV_w)
 \le C_\beta B^2 t^3e_R,
 \quad 0\le D\le tI,\quad 0<t\le t_* ,
 \tag{UT18}
\]
after decreasing the fixed \(t_*\) to its declared range if needed. Its coefficient norm is bounded by \(B^2\lambda W/V_w\le B^2/c_0\). This uses the original \(w\)-deficit and rates; no \(\delta_b\) appears. Together with UT12 it bounds UT17 by \(B^2(t^2\varepsilon_R+C_\beta t^3e_R)\), uniformly over all positive targets and profiles in that range.

## 5. Finite-measure scalar rays and varying targets

For \(0\le F=\operatorname{diag}(f_i)\le I\), let \(M_F(C)=\sum_iq_if_i1_{\{i\in C\}}\) and \(B_F=K^{1/2}FK^{1/2}\), so \(0\preceq B_F\preceq I\). The one-visit identity [NW], NW21 including its diagonal, gives without source normalization
\[
 \int M_F\,d\mathfrak Q_b
   =\frac{\sum_iq_if_i(Gb)_i^2}{V_w}
   =\frac{\langle v_b,B_Fv_b\rangle}{V_w}
   \le m_b\le B^2 .
 \tag{UT19}
\]
It passes at fixed \(R\) from the finite positive measures UT7: \(M_F\le Q_R^{\rm tot}\), and \((Gb)_i\le B\lambda\) and summable \(q\) dominate the single sum. No uniform-in-\(R\) moment-passage bound is presumed.

Define finite positive measures, not probabilities,
\[
 \begin{split}
 \mu_{b,F}&=(M_F)_*\mathfrak Q_b,\\
 \nu_{b,F}(A)&=\langle v_b,\mathbf1_A(B_F)v_b\rangle/V_w
                       \quad(A\subset[0,1]\text{ Borel}),\\
 \rho_{b,F}(E)&=\int_{[0,1]}P(\kappa E_0\in E)\,\nu_{b,F}(d\kappa),
                 \qquad E_0\sim{\rm Exp}(1).
 \end{split}
 \tag{UT20}
\]
Each measure has total mass \(m_b\), possibly zero. Their scalar Laplace transforms satisfy
\[
 L_{b,R}(sF)=\int e^{-sx}\,\mu_{b,F}(dx),\qquad
 H_{b,R}(sF)=\int(1+s\kappa)^{-1}\nu_{b,F}(d\kappa)
           =\int e^{-sx}\,\rho_{b,F}(dx).
 \tag{UT21}
\]
This reference is allowed to have a zero atom. No common exponential-mixture representation across target/profile choices is asserted.

Consider any sequence of radii on the given branch and any sequences \(0\le b_R\le Bw_R\), \(0\le F_R\le I\). The finite measures \(\mu_{b_R,F_R}\) have uniformly bounded masses and first moments by UT19, hence are tight. The spectral measures have bounded masses on compact \([0,1]\). Jointly extract weak finite-measure limits \(\mu,\nu\). One may formally reduce this standard compactness statement to probabilities by adding the missing mass, after division by \(B^2\), at an isolated cemetery point; \(B=0\) is trivial. Because the original finite masses match, their limiting masses match as well.

The bounded-continuous map \(\kappa\mapsto E\phi(\kappa E_0)\), including at \(\kappa=0\), shows that \(\rho_{b_R,F_R}\Rightarrow\rho\), the exponential kernel applied to \(\nu\). UT12/UT18 applied at \(D=sF_R\) show equality of the limiting Laplace transforms of \(\mu,\rho\) for every \(0<s<t_*\). This identifies the finite measures. Indeed, around each \(a>0\), the expansion of \(e^{-(a+h)x}\) is dominated by \(e^{-(a-|h|)x}\le1\) for \(|h|<a\), and the measures have finite mass. Thus the transforms are real analytic and equality extends to all \(s>0\). Their pushforwards under \(x\mapsto e^{-x}\) on \([0,1]\) have equal moments, including total mass; Bernstein polynomial approximation identifies those measures and then their inverse images. A zero limiting mass simply gives \(\mu=\rho=0\); it has never been divided out.

Consequently the bounded-Lipschitz distance between these two finite measures tends to zero uniformly over all \(b,F\) in the stated classes: any bad sequence would have the preceding common weak limit. Their first moments are bounded by \(B^2\), so their transforms are \(B^2\)-Lipschitz in \(s\ge0\). For any fixed \(T<\infty\), another bad-sequence argument, extracting \(s_R\to s\) in \([0,T]\), proves
\[
 \sup_{\substack{0\le b_i\le Bw_i\\0\le F\le I,\ 0\le s\le T}}
      [H_{b,R}(sF)-L_{b,R}(sF)]\to0 .
 \tag{UT22}
\]
These subsequences are only a proof device. The conclusion holds on the full specified branch with no fixed continuum covariance limit, no fixed limiting target variance and no new SQ selector. Taking \(s=M,F=D/M\) proves UT4 for positive targets and its nonnegative excess. For \(M=0\) the outputs are pure noise and the errors are zero.

For signed targets, let \(\mathcal R_D\) be the difference between projection onto the full output \(L^2\) space and projection onto its closed linear subspace. Since the latter is contained in the former, \(\mathcal R_D\) is a linear orthogonal projection, and \(\Delta_{b,R}(D)=\|\mathcal R_D X_b\|_2^2/V_w\). Decompose \(b=b^+-b^-\), with \(0\le b^\pm\le Bw\), on the same actual experiment. Then
\[
 \Delta_{b,R}(D)
 \le2\Delta_{b^+,R}(D)+2\Delta_{b^-,R}(D).
 \tag{UT23}
\]
This proves the signed assertion of UT4. It does not introduce signed source-current probabilities. The same small-norm UT18 and the compact-ceiling theorem also give
\(\sup_{|b|\le Bw,\ D\ge0,\ 0<\|D\|\le M}\|D\|^{-3}\Delta_{b,R}(D)\to0\) for each fixed \(M>0\); for positive targets the analogous \(\|D\|^{-2}\mathcal E_{b,R}\) follows from UT12. The split is at the fixed \(t_*\), not at a target-variance-dependent threshold.

## 6. Full bulk at all finite strengths

At each fixed \(R,t>0\), for any signed \(|b|\le Bw\), the original full bulk record admits the ordinary \(L^2\) linear statistic
\[
 \widehat X_b(t)=t^{-1/2}\sum_i\frac{b_i}{\sqrt{q_i}}\,Y_{tI,i}
       =X_b+t^{-1/2}\sum_i\frac{b_i}{\sqrt{q_i}}Z_i,\qquad
 E|\widehat X_b(t)-X_b|^2
       =t^{-1}\sum_i b_i^2/q_i .
 \tag{UT24}
\]
Finite sums converge because \(u_b\in\ell^2\), the spin sum has a summable coefficient envelope, and the noises are independent. The noise term is independent of the target. This estimator belongs to the actual closed linear output span. Its error proves
\[
 0\le\Delta_{b,R}(tI)\le H_{b,R}(tI)
       \le \frac{B^2}{c_0t};
 \qquad
 0\le\mathcal E_{b,R}(tI)\le H_{b,R}(tI)
       \le \frac{B^2}{c_0t}\quad(b\ge0).
 \tag{UT25}
\]
For signed \(b\), \(H_b\) is still the actual linear MMSE divided by \(V_w\); no current representation for it is used. For positive \(b\), the second inequality uses \(L_b\ge0\) in UT17. These are uniform original-model bounds and do not require \(\delta_R\to0\).

UT4 controls \(0\le t\le T\) uniformly in the targets for each fixed \(T\); UT25 controls \(t>T\). Taking the scale limit with \(T\) fixed and then \(T\to\infty\) proves the first and third assertions of UT5. For the homogeneous assertions, use UT12/UT18 on \(0<t\le t_*\); on \([t_*,T]\), divide the compact error by the fixed lower power of \(t_*\); on \(t>T\), UT25 gives tails at most \(B^2/(c_0T^4)\) for \(t^{-3}\Delta\) and \(B^2/(c_0T^3)\) for \(t^{-2}\mathcal E\). This proves all of UT5 without a rate for \(e_R,\varepsilon_R\), a lower bound for \(V_b/V_w\), or an exchange of an infinite-strength observation with a scale limit.

## 7. What has changed, and what remains outside the result

[MP] and its full review prove the earlier fixed-small-positive-strength Gaussian and erasure excess theorem for the original target \(X_w\). [SHF] already supplies all signed-envelope targets at small bounded multipliers, including complete arbitrary observer subsets. The new step here is the finite-positive-source-measure domination and uniform scalar-ray continuation that retain the original \(w\)-calibrated experiment while allowing every varying target \(b_R\), followed by the direct full-bulk large-strength estimate.

The older [UE] theorem and its complete review concern finite smooth-record sufficiency for nonlinear bounded-Lipschitz target functions, with an observable-support condition for its all-strength extension. They do not identify Gaussian-versus-linear prediction energy for the target class in UT4. The existence of an explicit large-strength estimator is reused as an elementary principle, not claimed as a new idea. [OR] already gives a limiting occupation-measure resolvent under stronger fixed-kernel Gaussian-candidate assumptions. This text uses its credited scalar resolvent perspective but does not claim its whole-measure theorem from the present inputs.

The scalar AS precursor and bounded-profile FP precursor are separate frozen author objects with their own review histories. After FP v1 froze, this writer noticed the direct data-processing proof UT9–UT10, which root independently checked. It is an alternative proof from published DX, not a retrospective change to FP's longer matched-reference proof. All new continuation steps in this manuscript are written in full, using finite positive measures with denominator \(V_w\); neither AS nor FP is an unreviewed mathematical premise.

The all-strength assertion is for the full bulk record \(tI\). For profiles with zeros, the estimator UT24 need not be available, so only fixed multiplier ceilings are asserted. A natural microscopic plane has the different calibration \(q_{\rm pl}\) whose ratio to the original bulk \(q\) is of order \(R\) on the specified compact plane profile, as recorded in [DX]/[QT]. Such heights are outside every fixed ceiling. No microscopic hard-boundary recovery, plane high-strength tail, random adaptive observer, erasure-channel extension, large-strength unweighted chi-square convergence, or arbitrary nonlinear-target Gaussian-versus-linear conclusion has been proved here.

These implications remain conditional on the original Binder-vanishing branch and supply no positive native lower bound or positive Binder floor. They do not solve the original non-Gaussian conformal scaling-limit problem, construct a unique full real-scale field limit, or prove conformal covariance.

## 8. Source and contribution record

The source ledger records exact immutable objects and separates complete retained personal readings from this round's targeted rereads. The direct mathematical inputs are published DX20, published SHF22–SHF25, the actual original marked law in ID10/ID13, and the finite/current identities and one-visit formula in NW. Their complete existing reviews are retained as upstream validation, not counted as independent reviews of this new proof. MP/UE/OR are scope and attribution comparison; QT is only the stated natural-plane calibration. No new primary-paper theorem, current-count cutoff, or numerical mathematical search is used.

Root proposed the endpoint domination with \(V_w\) normalization, the finite-positive-measure continuation for varying targets, the signed decomposition, and the unbiased full-bulk large-strength bound. This writer independently reconstructed the full marked-law domination and finite outer normalization, developed the complete fixed-record passage and finite-measure compactness including zero-mass limits, noticed the post-FP direct chi-square data-processing route, and wrote this manuscript. Root checked that route at the actual joint-record level. Both are coauthors, not new independent reviewers. This writer's prior NG independent-review and upstream IH roles, and the shared DX/SHF/AS/FP author roles, are disclosed rather than converted into new review votes. No peer file or prior frozen object is changed.

[DX]: https://github.com/TheorySwampland/ising-model/blob/49750f735354bbf8060266fbb64bbda159d47dee/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/actual-original-current-output-chi-square.md
[SHF]: https://github.com/TheorySwampland/ising-model/blob/a90af0420fb0806ecde26ca486c8c398ee2bb63a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/strength-homogeneous-fisher-and-subset-prediction.md
[ID]: https://github.com/TheorySwampland/ising-model/blob/d7ce0b949db860c7a5d6458c148b97fc6431edb0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/summable-critical-current-deletion.md
[NW]: https://github.com/TheorySwampland/ising-model/blob/d7ce0b949db860c7a5d6458c148b97fc6431edb0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/native-witness-response.md
[MP]: https://github.com/TheorySwampland/ising-model/blob/4a6e7dfd0cdcba20d8a7716adf48150a04f3817a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/matched-reference-complete-posterior.md
[UE]: https://github.com/TheorySwampland/ising-model/blob/0eb10c152860aa4cde9131324bb10ef709541679/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/all-strength-smooth-record-energy.md
[OR]: https://github.com/TheorySwampland/ising-model/blob/a90af0420fb0806ecde26ca486c8c398ee2bb63a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/source-occupation-resolvent.md
[QT]: https://github.com/TheorySwampland/ising-model/blob/d7ce0b949db860c7a5d6458c148b97fc6431edb0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/sq-plane-trace-and-profile-height.md
