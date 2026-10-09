# Centered source Hessians in near-complete deterministic windows

Ising 3.3.3. NC-v1, 2026-10-09 UTC. Authors: the coordinating root and foundation_audit. This is a new author candidate requiring complete independent nonauthor review. Root supplied the substantive source-splitting, covariance-range, partial-MMSE and compact/tail proof seed. Foundation checked the actual sources, reconstructed the estimates and their finite/free/countable limits, and wrote this manuscript. No older frozen object is changed.

The conclusion extends the already paid complete-bulk centered-Hessian theorem to all deterministic observation sets whose omitted part of the original Gaussian source has vanishing original variance fraction. WTC already proves an all-strength fourth-tensor theorem for exactly this near-completeness criterion. The addition here pays the second source slot and the conditional-variance error under the same partial record. It preserves the full original source and normalization and does not extend AE's best-linear-square theorem.

## 1. Original law, inherited inputs and statement

Use the original critical zero-field nearest-neighbor free Ising state on the cubic lattice. At each fixed real \(R\ge1\), keep
\[
 w_x=e^{-|x|^2/(2R^2)},\quad W=\sum_xw_x,\quad
 X=\sum_xw_x\sigma_x,\quad V=EX^2,\quad
 \lambda=(G*w)_0,\quad \nu_x=w_x/\lambda,\quad S_x=\sqrt{\nu_x}\sigma_x .
 \tag{NC1}
\]
Every source sum is over the full lattice. WS4--5 give
\[
 w_x\lambda\le (G*w)_x\le\lambda,\qquad
 0\preceq K=D_{\sqrt\nu}GD_{\sqrt\nu}\preceq\mathrm{Id},\qquad
 1\le\ell_R:=\lambda W/V\le\ell_*<\infty .
 \tag{NC2}
\]
The last constant is numerical and valid for every real \(R\ge1\), since \(V\ge\lambda\sum w_x^2\) and the Gaussian sum ratio \(W_R/W_{R/\sqrt2}\) is bounded. This uses no power-law assumption.

For a deterministic finite or countable set \(I\), use the actual record
\[
 {\cal O}_I(t)=\sigma(Z_x(t):x\in I),\qquad Z_x(t)=\sqrt t\,S_x+N_x,\quad
 0\le t<\infty ,
 \tag{NC3}
\]
with independent standard Gaussian noises independent of the spins. Put
\[
 \begin{split}
 X_I&=\sum_{x\in I}w_x\sigma_x,\quad X_{\rm out}=X-X_I,\quad V_I=EX_I^2,\\
 r_I&=EX_{\rm out}^2/V,\quad L_I=\lambda\sum_{x\in I}w_x/V,\quad
 \beta_I=(V-V_I)/V,\\
 v_{t,I}&=\operatorname{Var}(X\mid{\cal O}_I(t)),\quad
 \mu_{t,I}=E[X\mid{\cal O}_I(t)],\quad P_{t,I}=E\mu_{t,I}^2,\\
 H_{t,I}&=v_{t,I}-V,\qquad
 \Phi_R(t,I)=\operatorname{Var}(v_{t,I})/V^2
            =E|(H_{t,I}+P_{t,I})/V|^2 .
 \end{split}\tag{NC4}
\]
All unconditional expectations here use the original state and noises. Positivity gives \(0\le r_I,\beta_I\le1\), \(L_I\le\ell_R\), and \(\beta_I\le r_I+2\sqrt{r_I}\). The original \(V\) is never replaced by \(V_I\).

For any absolutely summable real coefficients \(b\), use precisely WTC3's tensor
\[
 {\cal Q}_b(t;I)=\frac1{6V}E\sum_{i,j,k\in I}
 |\kappa_4(X_b,S_i,S_j,S_k\mid{\cal O}_I(t))|^2,\qquad X_b=\sum_xb_x\sigma_x .
 \tag{NC5}
\]
Triples are ordered, with repetitions. Write \({\cal Q}_w\) for the full target and
\[
 C_1(t)=\frac{e^{2t}-1}{2t},\quad C_1(0)=1,\qquad
 \Psi_R(T)=\sup_{\substack{J\text{ finite}\\0\le t\le T}}{\cal Q}_w(t;J).
 \tag{NC6}
\]
The following two bounds hold at every fixed real radius, without a deficit assumption:
\[
 \boxed{\quad
 \sqrt{\Phi_R(t,I)}
 \le \sqrt{6L_I}\,t C_1(t)
       \{\sqrt{{\cal Q}_w(t;I)}+\sqrt{864r_I}\}+\frac{\beta_I}{2},
 \qquad 0\le t<\infty ,
 \quad}\tag{NC7}
\]
\[
 \boxed{\qquad
 \Phi_R(t,I)\le r_I+\frac{L_I}{t}\qquad(t>0).
 \qquad}\tag{NC8}
\]
At zero strength the actual \(\Phi_R(0,I)\) is zero. Both estimates include the empty and complete sets.

Fix exactly the same SQ list and specified branch as UT/PAT, with original radii \(R=\lfloor n/16\rfloor\) and original \(\delta_R=-\kappa_4(X)/(2V^2)\to0\). Its existence is not asserted. In particular retain UT1's normalized covariance envelope, critical infrared bound, original Gaussian calibrations and its already paid same-branch inputs. PAT5 proves \(\Psi_R(T)\to0\) for each fixed finite \(T\). On this branch, for every prescribed deterministic \(\epsilon_R\ge0\) with \(\epsilon_R\to0\),
\[
 \boxed{\quad
 \sup_{\substack{I\text{ deterministic, finite or countable}\\r_I\le\epsilon_R\\0\le t<\infty}}
 E\left|\frac{H_{t,I}+P_{t,I}}V\right|^2\longrightarrow0 .
 \quad}\tag{NC9}
\]
This is a supremum of deterministic expected errors, not an expectation of a random supremum. The sets and finite strengths can vary with the radius subject to the displayed condition, but cannot depend on sampled spins, outputs or native geometry.

## 2. The supported target and the second source slot

Begin with a finite observer \(I\). All conditional quantities in this section are conditioned on this one \({\cal O}_I(t)\). WTC12, including its signed-target scope and unchanged denominator \(6V\), gives
\[
 {\cal Q}_{w1_{I^c}}(t;I)\le864r_I,\qquad
 \sqrt{{\cal Q}_{w1_I}(t;I)}
 \le\sqrt{{\cal Q}_w(t;I)}+\sqrt{864r_I}.
 \tag{NC10}
\]
The second inequality is the triangle inequality in \(L^2(\Omega;\ell^2(I^3))\), using first-slot multilinearity. It compares targets under the same record, not conditional tensors under two different records. WTC's constant follows from its actual reverse-channel comparison with \(h=1/2\): the transfer constant is \(384\), and the corrected target has norm at most \((3/2)\sqrt{\operatorname{Var}X_b}\). Thus \(384(3/2)^2=864\). That substantive reverse-kernel/Appell proof is credited to WTC/PAT.

Let \(u_k=w_k/\sqrt{\nu_k}=\sqrt{\lambda w_k}\) on \(I\), so \(X_I=\sum_{k\in I}u_kS_k\) and \(\sum_Iu_k^2=VL_I\). Pointwise conditional Cauchy--Schwarz, followed by summation and expectation, gives
\[
 \begin{split}
 E\sum_{i,j\in I}|\kappa_4(X_I,X_I,S_i,S_j\mid{\cal O}_I)|^2
 &\le \left(\sum_{k\in I}u_k^2\right)
 E\sum_{i,j,k\in I}|\kappa_4(X_I,S_k,S_i,S_j\mid{\cal O}_I)|^2\\
 &=6V^2L_I\,{\cal Q}_{w1_I}(t;I).
 \end{split}\tag{NC11}
\]
There is no missing second-source term because this auxiliary target is supported on the actual observed set. No auxiliary observation, source prior or normalization was introduced.

The actual output Poincare theorem IFP15/AH6 has constant \(C_1(t)\) here. Indeed its original spin covariance is \(K_I\preceq\mathrm{Id}\), and the finite-field DSS/FKG comparison bounds every tilted covariance by \(\mathrm{Id}\) through absolute quadratic forms, not by \(K_I\) in Loewner order. The output law is even under \(z\mapsto-z\). The function \(v^I(z)=\operatorname{Var}(X_I\mid Z_I=z)\) is even, so each first derivative has mean zero. Exact posterior differentiation gives \(\partial_{ij}v^I=t\kappa_4(X_I,X_I,S_i,S_j\mid z)\). Applying that same scalar Poincare inequality twice, as in IFP16/AH11, yields
\[
 \frac{\sqrt{\operatorname{Var}(v^I)}}{V}
 \le\sqrt{6L_I}\,tC_1(t)\sqrt{{\cal Q}_{w1_I}(t;I)} .
 \tag{NC12}
\]
No curvature threshold \(t<1\), higher-cumulant sign, or new innovation theorem is assumed. At zero strength the supported conditional variance is constant.

## 3. A conditional covariance interval pays the omitted target

For a finite true observation vector \(z\), the posterior has a finite real external field at the observed sites. The adopted finite-field FKG and DSS comparison is entrywise
\[
       0\le \operatorname{Cov}_z(\sigma_x,\sigma_y)\le G(x,y).
 \tag{NC13}
\]
Both \(X_I\) and \(X_{\rm out}\) have nonnegative coefficients. Expanding their conditional variance and covariance, and applying NC13 term by term, gives the exact deterministic interval
\[
 \begin{split}
 0\le v_{t,I}-v^I
 &=\operatorname{Var}_z(X_{\rm out})
                 +2\operatorname{Cov}_z(X_I,X_{\rm out})\\
 &\le EX_{\rm out}^2+2E(X_I X_{\rm out})=V-V_I=V\beta_I .
 \end{split}\tag{NC14}
\]
These inequalities are first proved for finite sources in genuine finite free boxes. For fixed observer and field, pass the finite free state to the original infinite state; then restore summable sources. The upper bound is the original infinite-volume zero-field covariance sum. No claim that the marginal on \(I\) is itself an induced free pair-Ising model is used.

If \(0\le D\le a\), then \(\operatorname{Var}D\le E(D-a/2)^2\le a^2/4\). The triangle inequality for centered \(L^2\) variables therefore gives
\[
 \frac{\sqrt{\operatorname{Var}(v_{t,I})}}V
 \le\frac{\sqrt{\operatorname{Var}(v^I)}}V+\frac{\beta_I}{2}.
 \tag{NC15}
\]
Combining NC10, NC12 and NC15 proves NC7 for finite \(I\). The elementary original-source estimate
\[
 \beta_I=r_I+\frac{2E(X_I X_{\rm out})}V
       \le r_I+2\sqrt{r_I}
 \tag{NC16}
\]
uses \(V_I\le V\). Thus the last term in NC7 is at most \(\sqrt{r_I}+r_I/2\). Retaining the exact \(\beta_I/2\) avoids interpreting a source-tail bound as a comparison of posterior laws.

## 4. The actual partial-record large-strength error

NC13 with the full nonnegative source gives \(0\le v_{t,I}\le V\). For \(t>0\), consider the actual estimator
\[
 \widehat X_{t,I}=t^{-1/2}\sum_{i\in I}u_iZ_i(t)
       =X_I+t^{-1/2}\sum_{i\in I}u_iN_i .
 \tag{NC17}
\]
Its full-target error is \(X_{\rm out}-t^{-1/2}\sum_Iu_iN_i\). The two summands are centered and independent before observation, so
\[
 E(X-\widehat X_{t,I})^2=Vr_I+\frac{VL_I}{t},\qquad
 Ev_{t,I}\le Vr_I+\frac{VL_I}{t}.
 \tag{NC18}
\]
The second inequality is conditional-expectation optimality in the original experiment. Since \(\operatorname{Var}(v_{t,I})\le Ev_{t,I}^2\le VEv_{t,I}\), NC8 follows. This is a full-target MMSE bound from a partial trial estimator; it does not claim that the omitted target was itself observed or exactly recovered.

## 5. Countable observers and the uniform limit

Fix \(R\), a deterministic countable \(I\), and a finite strength. Take finite \(J_n\uparrow I\). All records live on the same original spin/noise space. Conditional expectations of bounded \(X,X^2\) converge in \(L^2\) along this observation filtration. The squared posterior means also converge in \(L^2\), since they are uniformly bounded by \(W^2\). Consequently \(v_{t,J_n}\to v_{t,I}\) in \(L^2\). At this fixed radius \(X_{J_n}\to X_I\) uniformly in spin configurations, so \(V_{J_n}\to V_I\), \(r_{J_n}\to r_I\) and \(L_{J_n}\to L_I\).

WTC16 gives strong \(L^2(\Omega;\ell^2)\) convergence of the zero-padded tensors for the fixed full target, from \({\cal O}_{J_n}(t)\) to \({\cal O}_I(t)\). Its bound is finite at fixed \(R\), uniformly on compact strength intervals, and includes repeated labels. Thus \({\cal Q}_w(t;J_n)\to{\cal Q}_w(t;I)\). Passing the already proved finite-\(J_n\) NC7 proves NC7 for this \(I\). This argument changes the auxiliary target from \(X_{J_n}\) to \(X_I\) only through the displayed uniform source limit; it never supposes that a finite \(J_n\) contains an infinite auxiliary target.

Similarly, \(0\le v_{t,I}\le V\) passes by the conditional-moment limit. The series in NC17 is a genuine \(L^2\) series on a countable \(I\): \(\sum_Iu_i^2=VL_I<\infty\), its signal part is \(X_I\), and its noise series is the usual independent Gaussian series. Hence NC18 and NC8 also hold directly for countable \(I\). No white-noise sample in \(\ell^2\), infinite-field application of DSS, or infinite-dimensional output density is required.

For fixed \(T>0\), WTC16 also passes the common bound \({\cal Q}_w(t;J)\le\Psi_R(T)\) to every countable \(I\) and every \(0\le t\le T\). The function \(tC_1(t)=(e^{2t}-1)/2\) is increasing. Therefore NC7--8 give the explicit uniform estimate
\[
 \begin{split}
 &\sup_{\substack{I\text{ deterministic}\\r_I\le\epsilon\\0\le t<\infty}}\Phi_R(t,I)\\
 &\quad\le
 \max\left\{
 \left[\sqrt{6\ell_R}\,TC_1(T)
       \{\sqrt{\Psi_R(T)}+\sqrt{864\epsilon}\}
       +\sqrt\epsilon+\frac\epsilon2\right]^2,\quad
       \epsilon+\frac{\ell_R}{T}
 \right\},\qquad \epsilon\ge0 .
 \end{split}\tag{NC19}
\]
Finite and countable sets are included. The full observer belongs to the class even if \(\epsilon=0\). Empty \(I\) has \(r_I=1,L_I=0\) and a constant full conditional variance, so causes no exception. Zero time has already been defined separately.

With \(\epsilon=\epsilon_R\to0\), PAT5 and NC2 make the compact-strength term tend to zero at every fixed \(T\). The limit superior of NC19 is at most \(\ell_*/T\). Let \(T\to\infty\) only after the original SQ branch limit. This proves NC9. There is no required rate relationship between the missing source variance, the original deficit, or a chosen finite strength. Free-box passage, restoration of the full source and countable completion all precede this scale argument.

## 6. Retained raw-even term, geometry and boundaries

Put \(Q_{t,I}=E[X^2\mid{\cal O}_I(t)]-V\). The exact original identity is
\[
 Q_{t,I}-(\mu_{t,I}^2-P_{t,I})=H_{t,I}+P_{t,I}.
 \tag{NC20}
\]
Thus NC9 is equivalently the same uniform \(L^2/V\) approximation of the actual raw even posterior by its centered actual posterior-mean square. This quadratic term remains. There is no vanishing theorem for \(Q_{t,I}\), no absolute-Hessian conclusion, and no replacement by the square of a Gaussian surrogate or of a best linear predictor.

The already proved WTC15 bound \(r_I\le\ell_R\sum_{I^c}w/W\) gives explicit examples. WTC17's lattice Gaussian tail implies that every prescribed deterministic \(I_R\) containing a cube of radius \(L_R\), with \(L_R/R\to\infty\), satisfies NC9. This spatial criterion and its tail constant belong to WTC/CM; only the centered-Hessian consequence is added here. A single microscopic plane does not satisfy the criterion: by \(G*w\le\lambda\), \(\operatorname{Cov}(X_I,X)/V\le\lambda\sum_Iw/V=O(R^{-1})\), and hence \(r_I\ge1-O(R^{-1})\). The claim concerns the original bulk-calibrated rates, not a new natural plane calibration.

AE's complete-bulk best-linear-square theorem is not extended by NC20. Its uniform sixth-moment payment uses the complete source vector \(d=Ku\) in \(t(t+1)\|(\mathrm{Id}+tK)^{-1}Ku\|^2\le\|u\|^2\). The full target observed only on \(I\) has covariance vector \(\Pi_I Ku\), which need not equal \(K_Iu_I\). NC18 is an \(L^2\) error bound and alone supplies no corresponding uniform sixth moment for that partial best linear predictor. This manuscript neither claims this gap is impossible nor imports the missing estimate.

The theorem does not treat random or adaptive windows, earlier hard-spin pinning, native transcripts, arbitrary missing-positive-variance windows, general weight profiles, an operator-normalized BSC budget, or an expectation of a pathwise time supremum. It supplies no new SQ selection, existence of a deficit-collapse branch, quantitative defect rate, positive Binder amplitude, unique scaling covariance, scaling exponent or conformal law. The original non-Gaussian conformal-limit conjunction remains open.

## 7. Exact overlap and contributions

The fixed own106 IFP/WTC main texts and both complete reviews were actually read in full before this manuscript: IFP249/review125, WTC188/review68 at commit 9d7a97e419f894315d7f5bdb63cc441cda47dfc8, true tree 9658c00a29cbe8fb988defb3e9c86efb1c2a1e2e. WTC owns the near-complete all-strength tensor criterion, its general-target bound and countable completion. IFP and AH independently present the same finite-time endpoint Poincare/complete-bulk centered-Hessian contract, by Euler and semigroup arguments respectively. Both are credited without priority or duplication claims. PAT owns the compact-strength window-uniform tensor theorem; UT owns its Gaussian-enveloped scalar input; WS owns the all-real calibration. These are equal-status mathematical sources, not ranked by unit label or authorship.

The precise addition NC7--9 is the combination of the supported second-source contraction, the same-record covariance interval and the partial full-target MMSE tail. Root sent these substantive proof steps before this author reconstruction. Root is therefore a coauthor and cannot provide the new independent review. Foundation previously reviewed AH/RH and authored AE and other history/geometry work; those roles are disclosed, confer no source priority, and add no new ancestor review vote. AE's independent PASS arrived before this candidate and is preserved at its actual scope. Its reported publication commit is not treated as a completed readback receipt.

The bounded comparison covers the actually read IFP/WTC/AH/PAT/AE and their recorded review scopes, not an exhaustive latest-repository or primary-literature priority search. A fixed-tree filename search is metadata only. A combined source display was truncated; omitted portions needed for this proof were reread separately, and the source ledger distinguishes actual full, selected and retained reading. No mathematical program, enumeration, integration, simulation or received helper was executed. New copies and identity hashes are metadata work. No repository, remote ref, peer unit or old frozen object was modified. This candidate has zero new independent review votes pending its separate complete review.
