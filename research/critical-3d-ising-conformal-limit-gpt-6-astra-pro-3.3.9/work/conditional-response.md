# Actual boundary tilt and the conditional response cost

Research date: 2026-10-08 UTC. Unit **Ising 3.3.9**, second batch. This note keeps the original magnetic tilt and the original distribution of the observed boundary. It proves a quantitative cost for replacing that distribution by its zero-field law, and an exact finite Ising obstruction to using the boundary predictor's second moment as a replacement for the previous worst-boundary amplitude.

The new conclusion is an interface and an obstruction, not a positive continuum four-point amplitude. At a boundary choice whose deleted free interior has at most half of the original variance, the boundary reweighting changes the normalized response by an order-one amount. Making the conditional interior error small transfers the unresolved nonlinear response to the boundary record; it does not make that record's tilt negligible.

## 1. Source, adopted input, and comparison with existing work

The probability measure is the prescribed zero-field infinite critical free Ising state. Fix a finite nonzero source \(w\ge0\), and write

\[
M=\sum_xw_x\sigma_x,\qquad
L(h)=Ee^{hM},\qquad m(h)=\partial_h\log L(h),
\]
\[
V=EM^2,\qquad D=3V^2-EM^4,\qquad K=D/V^2.
\tag{1.1}
\]

The dimensionless source field appears as \(hM\) in the Gibbs exponent. The original normalization and source are unchanged.

The finite mixed-field input is Ding--Song--Sun, [arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3), Theorem 1.1 and Corollary 1.3. If \(G_A^{\mathrm f}\) is the zero-field free covariance of a finite ferromagnetic pair-Ising graph \(A\), then for every real background field \(g\),

\[
0\le\operatorname{Cov}_{A,g}(\sigma_x,\sigma_y)
\le G_A^{\mathrm f}(x,y).
\tag{1.2}
\]

The first inequality is FKG. The second does not assert monotonicity along a mixed-sign field ray; that stronger assertion is false, as the paper explains in Remark 1.4 and Appendix A. The source's graph and field convention, the full induction in Section 2 including Lemma 2.1, and the two deductions of Corollary 1.3 in Section 3 were inspected. The theorem is a cited finite-model result, not a new theorem proved here.

The complete peer note [Ising 3.3.8, amplitude-mechanism.md](https://github.com/TheorySwampland/ising-model/blob/74cbd4b46942c393345d1d760e64bcfbc5b38af8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/amplitude-mechanism.md), Git blob

0641ddbb052f865b888ba03927bf1573dc36a0a0,

was read. Its Sections 2--4 and 6 already prove the conditional residual subgaussian estimate, the pressure sandwich for the conditional predictor, and their original-model grid bounds, including signed Schwartz probes. Those results are adopted below with their proof mechanism reconstructed where needed. They are not claimed as a new increment of Ising 3.3.9. The additional statements here concern the actual tilted boundary measure, its reverse relative entropy, and the failure of a second-moment amplitude substitution.

The original positive-source Lee--Yang estimates retained from [the first response note](real-response.md) are

\[
0\le\frac{Vh^2}{2}-\log L(h)\le\frac{Dh^4}{24},
\qquad
m(h)\ge\frac{Vh}{1+Dh^2/(6V)}.
\tag{1.3}
\]

Also \(0\le K\le2\): the upper bound follows from \(EM^4\ge V^2\); the lower bound is the ferromagnetic fourth-defect inequality. All uses below are for the original positive source, where the cited Lee--Yang derivation applies.

## 2. A common observed boundary

Let \(A\) be a finite set of unobserved spins. Let \(B\), disjoint from \(A\), contain every external neighbor of \(A\), and assume that the source support lies in \(A\cup B\). Write

\[
\mathcal F=\sigma(\sigma_b:b\in B),\qquad
\eta=(\sigma_b)_{b\in B},\qquad
\nu=\operatorname{Law}_{\mu}(\eta).
\tag{2.1}
\]

The conditional law on \(A\) is the original pair-Ising model on its internal edges, with the signed boundary field

\[
g_x(\eta)=\beta_c\sum_{\substack{b\in B\\b\sim x}}\eta_b.
\]

This follows directly from DLR. The set \(A\) may be disconnected. In that case its components are conditionally independent.

Keep both pieces of the source:

\[
M=M_A+M_B,\qquad
M_B(\eta)=\sum_{b\in B}w_b\eta_b.
\tag{2.2}
\]

Define

\[
F_\eta(h)=E[e^{hM}\mid\mathcal F]
=e^{hM_B(\eta)}
\frac{Z_A(g(\eta)+hw_A)}{Z_A(g(\eta))},
\]
\[
m_\eta(h)=\partial_h\log F_\eta(h),\qquad
P(\eta)=m_\eta(0)=E[M\mid\mathcal F].
\tag{2.3}
\]

The factor \(e^{hM_B}\) is essential when the observed boundary itself carries source weight. Omitting it changes the magnetic experiment.

The deterministic deleted-interior comparator is

\[
C=\sum_{x,y\in A}w_xw_yG_A^{\mathrm f}(x,y),\qquad
L_A^{\mathrm f}(h)=E_A^{\mathrm f}e^{hM_A}.
\tag{2.4}
\]

Its field is restricted to \(A\); observed spins have been removed from this comparator. The target \(L,V,D\) still belong to the original full source and original state.

## 3. What the mixed-field comparison does prove

DSS and the nonnegative source imply, for every boundary realization and every real \(h\),

\[
0\le m_\eta'(h)=
\operatorname{Var}_{A,g(\eta)+hw_A}(M_A)\le C.
\tag{3.1}
\]

Hence, for \(h\ge0\),

\[
0\le m_\eta(h)-P(\eta)\le Ch.
\tag{3.2}
\]

Centering the conditional source gives

\[
a_\eta(h):=\log F_\eta(h)-hP(\eta)
=\log E[e^{h(M-P)}\mid\mathcal F],
\]
\[
\boxed{\quad 0\le a_\eta(h)\le Ch^2/2.\quad}
\tag{3.3}
\]

The lower bound is conditional Jensen. For the upper bound, \(a_\eta(0)=a_\eta'(0)=0\), and (3.1) bounds its second derivative. This is the finite-support case of the adopted Ising 3.3.8 conditional concentration theorem.

Let \(\mu_h=e^{hM}\mu/L(h)\), and let \(\nu_h\) be its marginal on the same observed spins. Bayes' formula gives the exact likelihood

\[
\boxed{\quad
\frac{d\nu_h}{d\nu}(\eta)=\frac{F_\eta(h)}{L(h)}.
\quad}
\tag{3.4}
\]

Consequently

\[
m(h)=E_{\nu_h}m_\eta(h),
\qquad
\boxed{\quad
E_{\nu_h}P\le m(h)\le E_{\nu_h}P+Ch.
\quad}
\tag{3.5}
\]

The first term is not \(E_\nu P=0\). Formula (3.4) retains all boundary reweighting, including the source already on \(B\).

There is a useful precise replacement for the incorrect frozen-boundary approximation. Define the predictor tilt

\[
\frac{d\pi_h}{d\nu}=
\frac{e^{hP}}{L_P(h)},\qquad L_P(h)=E_\nu e^{hP}.
\tag{3.6}
\]

Then

\[
\frac{d\nu_h}{d\pi_h}
=\frac{e^{a_\eta(h)}}{E_{\pi_h}e^{a_\eta(h)}}.
\tag{3.7}
\]

Put \(\ell=Ch^2/2\). Since \(a_\eta\) lies in an interval of length at most \(\ell\),

\[
e^{-\ell}\le\frac{d\nu_h}{d\pi_h}\le e^\ell,
\]
\[
\boxed{\quad
D_{\rm KL}(\nu_h\Vert\pi_h),\
D_{\rm KL}(\pi_h\Vert\nu_h)\le\ell^2/8,
\qquad
\|\nu_h-\pi_h\|_{\rm TV}\le\ell/4.
\quad}
\tag{3.8}
\]

Here total variation is \(\sup_E|\nu_h(E)-\pi_h(E)|\).

For the entropy bound, let
\(k(s)=\log E_{\pi_h}e^{s a_\eta}\). Under this auxiliary bounded tilt,
\(k''(s)=\operatorname{Var}_s(a_\eta)\le\ell^2/4\).
The two entropies are
\(k'(1)-k(1)=\int_0^1s k''(s)\,ds\) and
\(k(1)-k'(0)=\int_0^1(1-s)k''(s)\,ds\).
Pinsker gives the displayed total-variation bound. This argument is an elementary bounded-likelihood calculation, with no Ising assertion about the marginal \(\nu\).

Thus a small conditional error makes the actual boundary measure close to the **tilted predictor law**. It does not make it close to its zero-field law.

## 4. Frozen-boundary response and reverse relative entropy

Define the frozen-boundary logarithmic response and its derivative:

\[
\Psi(h)=E_\nu\log F_\eta(h),
\qquad
\overline m(h)=\Psi'(h)=E_\nu m_\eta(h).
\tag{4.1}
\]

Spin-flip symmetry of \(\nu\) and DSS Theorem 1.1 give

\[
\boxed{\quad
0\le\overline m(h)\le m_A^{\mathrm f}(h)
\quad(h\ge0).
\quad}
\tag{4.2}
\]

To verify the comparison, pair \(\eta\) and \(-\eta\). The source on \(B\) cancels, and

\[
m_\eta(h)+m_{-\eta}(h)
=\sum_{x\in A}w_x
\big(
\langle\sigma_x\rangle_{g(\eta)+hw_A}
-\langle\sigma_x\rangle_{g(\eta)-hw_A}
\big).
\tag{4.3}
\]

Each difference is nonnegative by FKG. DSS bounds it by the same symmetric difference at zero background field, which is twice the free magnetization with field \(hw_A\). Sum with \(w_x\ge0\), then average. No GHS statement at a mixed-sign background is used.

Integrating (4.2), and applying the zero-field free response upper bound, gives

\[
0\le\Psi(h)\le\log L_A^{\mathrm f}(h)\le Ch^2/2.
\tag{4.4}
\]

All three expressions are even, so this is valid for every real \(h\).

The reverse relative entropy of the actual boundary tilt is

\[
H(h):=D_{\rm KL}(\nu\Vert\nu_h)
=E_\nu\log\frac{d\nu}{d\nu_h}.
\]

Substitute (3.4):

\[
\boxed{\quad H(h)=\log L(h)-\Psi(h).\quad}
\tag{4.5}
\]

In particular,

\[
\boxed{\quad
0\le\log L(h)-H(h)
\le\log L_A^{\mathrm f}(h)\le Ch^2/2.
\quad}
\tag{4.6}
\]

This is a comparison in the original source experiment. It differs from replacing the boundary by an independent random sign or by a different replica allocation.

Differentiation gives

\[
H'(h)=m(h)-\overline m(h).
\tag{4.7}
\]

For \(h\ge0\), this derivative is nonnegative: both \(F_\eta(h)\) and \(m_\eta(h)\) are increasing in the observed spin configuration, and the original boundary marginal is associated. Therefore
\(\operatorname{Cov}_\nu(F_\eta(h),m_\eta(h))\ge0\), which is precisely \(H'(h)\ge0\) after division by \(L(h)\).

## 5. The exact second-order budget

Set

\[
Q=E_\nu P^2,\qquad
v_\eta=\operatorname{Var}(M\mid\mathcal F).
\]

Orthogonal projection and (3.1) give

\[
V=Q+E_\nu v_\eta,\qquad
0\le E_\nu v_\eta\le C,
\]
\[
\boxed{\quad V-C\le Q\le V.\quad}
\tag{5.1}
\]

The second derivative of the boundary entropy is therefore

\[
H''(0)=V-\Psi''(0)=V-E_\nu v_\eta=Q.
\tag{5.2}
\]

For each fixed finite source,

\[
H(h)=Qh^2/2+O(h^4).
\tag{5.3}
\]

The remainder is not claimed uniform in a scaling family. If \(C/V\le\theta<1\), the boundary predictor necessarily retains at least \(1-\theta\) of the variance. An estimate \(Q=O(V)\) is automatic and does not provide the missing nonlinear amplitude.

The fourth-order cancellation also remains visible. With
\(S_\eta=E[M^2\mid\mathcal F]\) and
\(T_\eta=E[M^4\mid\mathcal F]\), total expectation gives the exact identity

\[
\boxed{\quad
D=E_\nu(3S_\eta^2-T_\eta)-3\operatorname{Var}_\nu(S_\eta).
\quad}
\tag{5.4}
\]

The final term is subtracted. An average conditional even-sector quantity is not a positive lower bound for the original fourth defect. This identity applies even when a conditional law is nonsymmetric; the quantities in it are raw conditional moments.

## 6. Reweighting is quantitatively nonnegligible

Put \(r=C/V\) and \(h=t/\sqrt V\), with \(t>0\). Symmetry and
\(\cosh x\ge1+x^2/2\) imply
\(L(h)\ge1+Vh^2/2\). Hence (4.6) gives

\[
\boxed{\quad
H(t/\sqrt V)\ge
\log(1+t^2/2)-rt^2/2.
\quad}
\tag{6.1}
\]

When the right side is negative it can of course be replaced by zero. Retaining the fourth-defect input in (1.3) gives the complementary form

\[
H(t/\sqrt V)\ge
\frac{(1-r)t^2}{2}-\frac{Kt^4}{24}.
\tag{6.2}
\]

Likewise, (4.2) and (1.3) imply

\[
\boxed{\quad
\frac{H'(t/\sqrt V)}{\sqrt V}
\ge \frac{t}{1+Kt^2/6}-rt
\ge \frac{t}{1+t^2/3}-rt.
\quad}
\tag{6.3}
\]

Thus, whenever \(C/V\le1/2\), the fixed normalized field \(h=1/\sqrt V\) satisfies

\[
\boxed{\quad
H(h)\ge\log(3/2)-1/4>0,
\qquad
m(h)-\overline m(h)\ge\sqrt V/4.
\quad}
\tag{6.4}
\]

Freezing the typical boundary discards at least one quarter of the standard deviation from the real magnetization response at this field. This is an unconditional lower bound for the reweighting cost, not a lower bound for \(K\).

There is also a direct total-variation consequence. From (3.5),

\[
E_{\nu_h}P\ge\sqrt V
\left(\frac{t}{1+t^2/3}-rt\right).
\]

Conditional Jensen and the original fourth-moment bound give
\(E_\nu P^4\le EM^4\le3V^2\).
The original subgaussian bound \(L(2h)\le e^{2Vh^2}\) then gives

\[
E_{\nu_h}P^2
=\frac{E[P^2e^{hM}]}{L(h)}
\le \sqrt3\,V e^{t^2},
\qquad E_\nu P^2\le V.
\]

For any two laws and an integrable observable \(Y\),
\[
|E_{\nu_h}Y-E_\nu Y|^2
\le2\|\nu_h-\nu\|_{\rm TV}
(E_{\nu_h}Y^2+E_\nu Y^2).
\]
This follows by Cauchy--Schwarz with dominating measure
\(\nu_h+\nu\), followed by
\((d\nu_h-d\nu)^2/(d\nu_h+d\nu)\le|d\nu_h-d\nu|\).
Applying it to \(P/\sqrt V\) proves

\[
\|\nu_h-\nu\|_{\rm TV}\ge
\frac{[\,t/(1+t^2/3)-rt\,]_+^2}
{2(1+\sqrt3 e^{t^2})}.
\tag{6.5}
\]

In particular, the half-variance condition and \(t=1\) imply

\[
\boxed{\quad
\|\nu_{1/\sqrt V}-\nu\|_{\rm TV}
\ge\frac{1}{32(1+\sqrt3 e)}>0.
\quad}
\tag{6.6}
\]

The likelihood remains strictly different from the zero-field law at a quantitative macroscopic level.

## 7. Application to the original critical grid record

For a fixed nonzero \(f\ge0\) in \(C_c^\infty(\mathbb R^3)\), let
\(M_N=\sum_x f(x/N)\sigma_x\), \(V_N=EM_N^2\), and observe the cubic grid

\[
\Sigma_R=\{x\in\mathbb Z^3:
\text{some }x_i\in R\mathbb Z\}.
\]

For each fixed \(N,R\), only finitely many cells meet the source; take \(A\) to be their union and take \(B\) to include their grid boundary and every grid source site. The finite-dimensional observed law has precisely the conditional structure above. Conditioning on the full grid yields the same predictor and likelihood because DLR makes these functions depend only on this finite boundary.

The complete adopted peer proof gives

\[
C_{N,R}\le\chi_R\sum_xf(x/N)^2,\qquad
V_N\asymp_f N^3\chi_N,
\]
\[
\frac{C_{N,R}}{V_N}
\le C_f\frac{\chi_R}{\chi_N}
\le C_f'\frac{R^2}{N^{4/3}}.
\tag{7.1}
\]

These statements use the original critical infinite-state susceptibility and hold for all large real \(N\). They do not replace it by a finite free-box susceptibility. For fixed \(0<\delta<2/3\), choosing
\(R_N=\max(2,\lfloor N^{2/3-\delta}\rfloor)\) gives

\[
r_N:=C_{N,R_N}/V_N=O_f(N^{-2\delta}).
\tag{7.2}
\]

The observed grid has vanishing lattice density, but its walls become dense in physical coordinates. It is not the boundary of one fixed continuum region.

For every fixed real \(t\), (4.6) now proves the actual information comparison

\[
\boxed{\quad
0\le
\log Ee^{tM_N/\sqrt{V_N}}
-D_{\rm KL}(\nu_N\Vert\nu_{N,t/\sqrt{V_N}})
\le r_Nt^2/2\longrightarrow0.
\quad}
\tag{7.3}
\]

The corresponding actual tilted boundary law is within
\(r_Nt^2/8\) in total variation of the tilt by its conditional predictor, by (3.8). Nevertheless, (6.4) and (6.6) apply for every sufficiently large real \(N\). The tilt is uniformly separated from the original boundary law.

Equation (7.3) quantifies where the original magnetic pressure goes when cell interiors are eliminated: it remains in the change of law of the observed record. It does not establish a scaling limit or a non-Gaussian defect. The peer's proof already shows that this record carries essentially all original variance and all limiting moment information.

## 8. Exact finite Ising calibration

The following family directly tests the proposed substitution of a typical second moment for a worst-boundary squared amplitude. It was suggested by the root after the local-boundary calculation, and independently reconstructed here.

Take \(n\) independent ferromagnetic dimers \((\sigma_i,\tau_i)\), all with
\(\tanh J=1/2\), equivalently \(e^{2J}=3\). Let

\[
M_n=\sum_{i=1}^n(\sigma_i+\tau_i),
\qquad
\mathcal F_n=\sigma(\tau_1,\ldots,\tau_n).
\]

The \(\tau_i\) are independent symmetric spins, and
\(E[\sigma_i\mid\tau_i]=\tau_i/2\). Therefore

\[
P_n=E[M_n\mid\mathcal F_n]
=\frac32\sum_i\tau_i,\qquad
Q_n=\frac94 n.
\]

After deleting the observed spins, the free comparator consists of \(n\) independent source spins, so \(C_n=n\). Exact one-dimer moments are

\[
EM_1^2=3,\qquad EM_1^4=12,\qquad D_1=15.
\]

Independence then gives

\[
V_n=3n,\qquad D_n=15n,\qquad
\boxed{\quad
\frac{C_n}{V_n}=\frac13,\quad
\frac{Q_n}{V_n}=\frac34,\quad
K_n=\frac{5}{3n}\longrightarrow0.
\quad}
\tag{8.1}
\]

The true conditional residual variance is \(3n/4\), so the variance decomposition is exact. Every graph here is a genuine zero-field ferromagnetic pair-Ising graph, and all DSS and conditional likelihood statements apply.

Consequently, no universal positive lower bound on \(K\) follows from
\(C/V\le1/2\) and \(Q/V\le A_*\) with fixed \(A_*\), even for a common conditional projection. In particular, replacing \(B^2\) by \(Q\) in the old bound \(2V/(15B^2)\) would predict \(K_n\ge8/45\); it already fails at \(n=10\), where \(K_n=1/6\).

The full boundary reweighting can also be seen exactly. For one dimer and a positive real field,

\[
F_{\tau}(h)
=e^{h\tau}\big(\cosh h+\tfrac12\tau\sinh h\big),
\]
\[
L_1(h)=\tfrac14+\tfrac34\cosh(2h).
\tag{8.2}
\]

The observed spin is tilted by the effective field

\[
u(h)=h+\operatorname{arctanh}\big(\tfrac12\tanh h\big),
\]
\[
D_{\rm KL}(\nu_n\Vert\nu_{n,h})
=n\log\cosh u(h).
\tag{8.3}
\]

At \(h=s/\sqrt{3n}\), for each fixed \(s\),

\[
\log L_n(h)\longrightarrow s^2/2,\qquad
D_{\rm KL}(\nu_n\Vert\nu_{n,h})
\longrightarrow3s^2/8.
\tag{8.4}
\]

Thus an order-one typical-boundary entropy cost coexists with a Gaussian limit and a vanishing fourth deficit.

A single rational calibration at \(e^{2h}=3\) records the exact distinction between frozen and actual boundaries:

| One-dimer quantity | Exact value |
| --- | --- |
| \(F_+(h),F_-(h)\) | \(5/2,\ 1/2\) |
| \(L_1(h)\) | \(3/2\) |
| \(\nu_h(\tau=+1),\nu_h(\tau=-1)\) | \(5/6,\ 1/6\) |
| \(m_+(h),m_-(h)\) | \(9/5,\ -1\) |
| Frozen response \(\overline m(h)\) | \(2/5\) |
| Actual response \(m(h)\) | \(4/3\) |
| \(E_{\nu_h}P\) | \(1\) |
| \(e^{2H(h)}\) | \(9/5\) |
| \(e^{2\Psi(h)}\) | \(5/4\) |

The companion [exact check](../check/conditional_response.py) enumerates the four configurations, verifies this likelihood calculation and the moments with rational arithmetic, and records the \(n=10\) failed substitution. The resulting [record](../output/conditional-response-check.json) is a calibration of a specific proposed shortcut, not a numerical study of three-dimensional criticality. The dimers are disconnected and at a declared noncritical coupling; the family does not refute any inequality using additional original-lattice geometry.

## 9. The remaining input and failed shortcut

The exact entropy interface yields the sufficient condition

\[
K\ge
\frac{24}{t^4}
\left[
\frac{t^2}{2}
-\log L_A^{\mathrm f}(t/\sqrt V)
-H(t/\sqrt V)
\right]_+.
\tag{9.1}
\]

To obtain a nonvanishing original fourth amplitude, an independent upper bound must make the bracket uniformly positive at a fixed normalized field. The small local conditional error by itself gives the opposite kind of information: it forces the boundary tilt to retain the original pressure.

The following attempted shortcuts have therefore been separated:

1. Mixed-sign GHS was not used. DSS supplies the valid arbitrary-field covariance and symmetric-response comparisons.
2. The conditional residual estimate and predictor Laplace sandwich were already proved in Ising 3.3.8. Repeating them does not supply a new amplitude.
3. Freezing the zero-field boundary law loses the explicitly positive costs in (6.4)--(6.6).
4. Replacing the worst-boundary squared amplitude by \(Q=E(E[M\mid\mathcal F])^2\) is false as a universal finite-Ising mechanism, by (8.1).
5. Discarding the even-sector variance subtraction in (5.4) has the wrong direction for a lower bound.
6. The boundary marginal and its nonlinear predictor are not asserted to be a pair-Ising model. No Lee--Yang or GHS statement is applied directly to that marginal.

The original nearest-neighbor critical state, fixed positive probe, and outer-volume-before-source-scale order have been retained. All conditional statements can first be proved in a finite outer free box containing \(A\cup B\). At fixed \(A,B,w,h\), the relevant finite local laws and strictly positive likelihoods converge to those of the prescribed infinite free state. Source scale is sent to infinity only after this limit.

No fixed pure-power normalization, full field limit, nonzero continuum fourth amplitude, or special-conformal transformation law is proved by this note.
