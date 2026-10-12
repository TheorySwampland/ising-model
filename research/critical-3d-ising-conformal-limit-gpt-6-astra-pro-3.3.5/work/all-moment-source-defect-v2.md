# All moments and path tails of the actual source defect

Ising 3.3.5 continuation, 2026-10-12 UTC. Author candidate by /root/advance_relative_transport. Root supplied the proposed scalar moment recursion in the assignment. The proof, the initial tensor norm and maximal extensions, the weighted source operator, and the inverse-moment boundary below are author work in this subtask. An independent nonauthor review of v1 requested a zero-energy scope correction; this v2 awaits verification of that repair. No repository unit has been modified.

This note extends the second-moment source-defect result SD. It preserves the original prior, full source, rates, complete ordered observer tensor, actual output law and zero-field tensor normalization. The new bound controls the source defect in a tensor frozen at zero field. It does not control the moving posterior tensor. Section 7 gives a precise operator remainder for that distinction.

## 1. The unchanged finite experiment and the local input

Take a finite zero-field ferromagnetic pair-Ising law with finite couplings. Let
\[
 X=\sum_i w_i\sigma_i,\quad w_i\ge0,\qquad
 F=Gw,\quad G_{ij}=E_0\sigma_i\sigma_j,\quad
 Q=\operatorname{diag}(q_i),\qquad q_iF_i\le\alpha w_i .
 \tag{AM1}
\]
The same fixed observation set and rates define
\[
 dO_i(t)=\sqrt{q_i}\sigma_i\,dt+dB_i(t),\qquad
 h_i(t)=\sqrt{q_i}O_i(t).
\]
Write \(\mathcal F_t\) for the actual observation filtration and \(W\) for its innovation Brownian motion. Coordinates with \(q_iF_i=0\) do not enter the source defect and are omitted from divisions. Every retained physical coordinate has its original single observation channel. Set
\[
 c_i(t)=\operatorname{Cov}_{h(t)}(X,\sigma_i),\quad
 \ell_i(t)=1-c_i(t)/F_i,\quad
 a_i=q_iF_i,\quad d_i(t)=a_i\ell_i(t).
 \tag{AM2}
\]
The coefficient vector \(a=QF\) is the original initial source-leg contraction, and \(a-d(t)=Qc(t)\). Neither is given newly calibrated observation rates.

The inherited NH20/NH27 and the SD deficit refinement give
\[
 \begin{split}
 &0\le\ell_i(t)<1,\qquad \ell_i(0)=0,\\
 &d\ell_i=b_i\,dt+\zeta_i\cdot dW,\qquad
 0\le b_i\le\alpha(1-\ell_i),\\
 &\|\zeta_i\|^2\le4\rho\,\ell_i(1-\ell_i),\qquad 0\le\rho\le\alpha .
 \end{split}
 \tag{AM3}
\]
All inequalities are pointwise in the actual record. No independence between different \(\ell_i\) is asserted.

Here is the input reconstruction. FKG and DSS give \(0<c_i\le F_i\). The positive complete-component covariance formula makes \(\log c_i\) semiconvex with Hessian at least \(-2\rho I\) in observation coordinates. The capped-log argument therefore gives
\[
 \|\nabla c_i\|^2
 \le4\rho c_i^2\log(F_i/c_i)
 \le4\rho c_i(F_i-c_i).
\]
The exact covariance filter is
\[
 dc_i=\nabla c_i\cdot dW-J_i\,dt,\qquad
 J_i=\sum_jq_jc_j\operatorname{Cov}_h(\sigma_i,\sigma_j),
 \quad 0\le J_i\le\alpha c_i.
\]
Divide these statements by \(F_i\) or \(F_i^2\). This proves AM3 from the stated inherited current, covariance and filtering inputs. It does not differentiate a covariance inequality. On a finite graph the bounded-spin derivatives justify every expectation and stopping argument used below.

## 2. Exact moment envelope and a Gamma exponential bound

Assume \(\alpha>0\); if \(\alpha=0\), the actual active source defect vanishes. For integers \(p\ge1\), define
\[
 \lambda_p=p\{\alpha+2\rho(p-1)\},\quad
 z_0(t)=1,\quad z_p(0)=0,\quad
 z'_p(t)=\lambda_p\{z_{p-1}(t)-z_p(t)\}.
 \tag{AM4}
\]
Itô's formula applied to \(\ell_i^p\) gives, with \(m_{p,i}=E\ell_i^p\),
\[
 \begin{split}
 m'_{p,i}
 &\le p\alpha E[\ell_i^{p-1}(1-\ell_i)]
     +2\rho p(p-1)E[\ell_i^{p-1}(1-\ell_i)]\\
 &=\lambda_p(m_{p-1,i}-m_{p,i}).
 \end{split}
 \tag{AM5}
\]
Integrating the scalar inequality with factor \(e^{\lambda_pt}\), and then inducting on \(p\), proves
\[
 \boxed{\qquad E\ell_i(t)^p\le z_p(t)
 \le A_p t^p,\qquad
 A_p=\prod_{j=0}^{p-1}(\alpha+2\rho j).\qquad}
 \tag{AM6}
\]
The last bound follows directly from the convolution recurrence:
\[
 z_p(t)=\lambda_p\int_0^t e^{-\lambda_p(t-s)}z_{p-1}(s)\,ds
 \le\frac{\lambda_pA_{p-1}}p\,t^p=A_pt^p.
\]
For \(p=2\), AM4 is exactly the SD envelope
\[
 z_2(t)=1-\frac{2\alpha+4\rho}{\alpha+4\rho}e^{-\alpha t}
          +\frac{\alpha}{\alpha+4\rho}e^{-(2\alpha+4\rho)t}.
 \tag{AM7}
\]

There is also a useful elementary representation. Let \(E_j\) be independent exponential random variables of rates \(\lambda_j\), introduced solely to describe a deterministic comparison function. Convolving their densities proves
\[
 z_p(t)=P(E_1+\cdots+E_p\le t).
 \tag{AM8}
\]
These auxiliary variables are not added to the observation experiment.

Summing AM6 with nonnegative exponential-series coefficients gives, for \(\rho>0\),
\[
 \boxed{\quad
 E e^{\theta\ell_i(t)}
 \le(1-2\rho t\theta)^{-\alpha/(2\rho)},
 \qquad 0\le\theta<(2\rho t)^{-1}.
 \quad}
 \tag{AM9}
\]
For \(\rho=0\), the right side has the limit \(e^{\alpha t\theta}\). AM9 follows from the binomial series, not from a distributional assertion that \(\ell_i/t\) is Gamma. For any deterministic probability vector \(\pi\), Jensen gives the same bound for \(\sum_i\pi_i\ell_i\). No number of sites or observations enters these estimates.

For the original adaptation, take the valid caps \(\alpha=\rho=1\). Then
\[
 A_p=(2p-1)!!,\qquad
 E e^{\theta\ell_i(t)}\le(1-2t\theta)^{-1/2}.
 \tag{AM10}
\]
For every integer \(p\), the leading coefficient in AM10's moment bound is sharp within these finite-experiment assumptions. For one isolated unbiased spin with \(w=q=1\),
\(\ell(t)=\tanh^2(t\sigma+\sqrt t\,Z)\). Under this actual signal-plus-noise law,
\[
 \lim_{t\downarrow0}t^{-p}E\ell(t)^p=EZ^{2p}=(2p-1)!!.
 \tag{AM11}
\]
The bound \(|\tanh(\sqrt t[Z+\sqrt t\sigma])|/\sqrt t\le |Z|+1\), for \(t\le1\), supplies dominated convergence. This is an exact calculation, not an enumeration or a lattice scaling claim.

## 3. The complete initial fourth-tensor norm retains every moment

Use the original linear map
\[
 K_0b=U_0(b),\qquad
 (U_h(b))_{jkl}
 =-\sqrt{q_jq_kq_l}\,
   \kappa_{4,h}\Big(\sum_i b_i\sigma_i,\sigma_j,\sigma_k,\sigma_l\Big),
 \quad \mathcal T_0(b)=\|K_0b\|_2^2.
 \tag{AM12}
\]
All ordered observer triples, including every repeated physical label, are included. The coefficients of \(K_0\) are nonnegative by the zero-field fourth-Ursell sign. Write the following quantities, with the expression for \(\nu_i\) used only when \(Z_0>0\):
\[
 H=K_0^{\mathsf T}K_0,\qquad
 Z_0=\mathcal T_0(a),\qquad
 \nu_i=\frac{a_i(Ha)_i}{Z_0}.
 \tag{AM13}
\]
If \(Z_0=0\), positivity and \(0\le d\le a\) imply \(K_0d=0\). Its unnormalized norm, energy and integral moment bounds are then zero; no normalized quantity obtained by dividing by \(Z_0\) or \(\sqrt{Z_0}\) is defined, and AM20's non-strict tail event is not covered. For the normalized arguments below, assume \(Z_0>0\). Then \(H\) is positive semidefinite with nonnegative entries, \(\nu_i\ge0\), and \(\sum_i\nu_i=1\).

Put \(N_t=\|K_0d(t)\|_2/\sqrt{Z_0}\). For every real \(p\ge2\),
\[
 N_t^p
 \le\sum_i\nu_i\ell_i(t)^p.
 \tag{AM14}
\]
Indeed \(\gamma_{ij}=a_iH_{ij}a_j/Z_0\) is a symmetric probability array, with row sum \(\nu_i\), and
\[
 N_t^p
 =\left(\sum_{ij}\gamma_{ij}\ell_i\ell_j\right)^{p/2}
 \le\sum_{ij}\gamma_{ij}(\ell_i\ell_j)^{p/2}
 \le\frac12\sum_{ij}\gamma_{ij}(\ell_i^p+\ell_j^p).
\]
Consequently, for integers \(p\ge2\),
\[
 \boxed{\quad E N_t^p\le z_p(t)\le A_pt^p,\qquad
 E N_t\le\sqrt{z_2(t)}.\quad}
 \tag{AM15}
\]
This is a moment bound for the norm of the complete tensor, not for one tensor entry compared with its own initial entry. It keeps one shared record inside every product.

The first-moment distinction matters. The assertion \(E N_t\le z_1(t)\) does not follow and is false in general. For \(n\) independent unbiased spins with \(w_i=q_i=1\),
\[
 N_t^2=\frac1n\sum_{i=1}^n\tanh^4(t\sigma_i+\sqrt t\,Z_i).
\]
For fixed \(n\), \(E N_t/t\) tends to
\(E[(n^{-1}\sum_i Z_i^4)^{1/2}]\). As \(n\to\infty\), this tends to \(\sqrt3\), by the law of large numbers and the uniform second-moment bound for these square roots. Thus the universal leading coefficient \(\sqrt3\) in \(E N_t\le\sqrt3\,t\) cannot be reduced. For each integer \(p\ge2\), the one-spin example AM11 instead shows sharpness of the coefficient \(A_p\) in AM15.

More generally, the same elementary argument controls every deterministic polynomial in the defect with nonnegative coefficients. If \(P\) is homogeneous of degree \(m\), \(P(a)>0\), \(r\ge1\), and \(mr\) is an integer, Jensen over its normalized monomial coefficients followed by Hölder gives
\[
 E\left(\frac{P(d(t))}{P(a)}\right)^r\le z_{mr}(t).
 \tag{AM16}
\]
This extension concerns a fixed positive polynomial. It does not allow its coefficients to depend on the observed field without an additional estimate.

## 4. A whole-path bound without a site-count factor

Each \(d_i\) is a nonnegative submartingale under the actual filtration, because AM3 has nonnegative drift. The positive linear map \(K_0\) preserves coordinatewise conditional submartingale inequalities. Conditional Jensen, followed by the monotonicity of the Euclidean norm in the positive orthant, therefore shows that \(N_t\) is a nonnegative submartingale. The same is true of \(e^{\theta N_t}\), for \(\theta\ge0\). These are finite-experiment statements about the original record.

Doob's \(L^p\) inequality and AM15 give
\[
 E\sup_{0\le s\le T}N_s^p
 \le\left(\frac p{p-1}\right)^p z_p(T),
 \qquad p\in\{2,3,\ldots\}.
 \tag{AM17}
\]
In particular, under the original caps,
\[
 E\sup_{s\le T}\mathcal T_0(d(s))
 \le4z_2(T)\mathcal T_0(a)
 \le12T^2\mathcal T_0(w).
 \tag{AM18}
\]
The last inequality uses \(a=QF\le w\) and zero-field positivity, not a positive-time source comparison.

For an explicit exponential maximal tail, sum AM15 and use its separate first-moment bound. If \(0\le\theta<(2T)^{-1}\), then
\[
 E e^{\theta N_T}
 \le(1-2T\theta)^{-1/2}+(\sqrt3-1)T\theta.
 \tag{AM19}
\]
The nonnegative submartingale maximal inequality applied to \(e^{\theta N}\), with \(\theta=(4T)^{-1}\), yields
\[
 \boxed{\quad
 P\left(\sup_{s\le T}\|U_0(d(s))\|_2
       \ge4Tu\sqrt{\mathcal T_0(a)}\right)
 \le C_*e^{-u},\qquad
 C_*=\sqrt2+\frac{\sqrt3-1}{4}<2,\quad Z_0>0,\ u\ge0,\ T>0.
 \quad}
 \tag{AM20}
\]
The upper bound may of course be replaced by its minimum with one. The restrictions \(Z_0>0\) and \(T>0\) are part of AM20: if either is zero, its non-strict event is certain, so this tail bound is not asserted. In those degeneracies only the vanishing tensor and its unnormalized moment bounds are used. This controls a norm with fixed positive coefficients and has no union bound over sites. It does not control \(\max_i\ell_i\).

For completeness, any nonnegative integrable deterministic time weight \(g\) satisfies, for integer \(p\ge1\),
\[
 E\left[\int_0^T g(s)\mathcal T_0(d(s))\,ds\right]^p
 \le A_{2p}\mathcal T_0(a)^p
       \left[\int_0^T g(s)s^2\,ds\right]^p.
 \tag{AM21}
\]
This is Minkowski's integral inequality and AM15 with exponent \(2p\). For \(g=1\), its right side is \(A_{2p}(T^3/3)^p\mathcal T_0(a)^p\). The case \(p=1\) recovers SD's \(T^3\mathcal T_0(a)\) upper bound. Again the integrated tensor is frozen at zero field.

## 5. Passage to the original fixed-scale full source and record

Fix any real \(R\ge1\) in the prescribed critical free state, and keep exactly
\[
 w_i=e^{-|i|^2/(2R^2)},\quad
 X=\sum_iw_i\sigma_i,\quad
 \lambda=(G*w)_0,\quad q_i=w_i/\lambda.
 \tag{AM22}
\]
The existing DE/FD calibration gives \(F_i\le\lambda\), and hence the same caps \(\alpha=\rho=1\) can be used throughout genuine free-box exhaustion. Both \(w\) and \(\sqrt q\) are summable at this fixed \(R\). The source, rates, variance and normalizer in the final claim are those in AM22.

Here the path assertions require one small extension of SD's fixed-time Fatou argument. On the common Wiener reference used in NH §7, the terminal density for observations through time \(T\) is
\[
 L_T=e^{-T\sum_iq_i/2}\,\mu_0(e^{h(T)\cdot\sigma}).
\]
The finite observation path has the same terminal sufficient statistic and hence this same terminal density for every nonnegative functional of its whole path. First fix a finite observed set. The finite free-box priors and bounded full-source moments converge uniformly for fields in each compact set of that finite field space: there are finitely many observed spin patterns, and the source tails are uniformly summable. Each Brownian path on \([0,T]\) has compact field range. Thus its covariance-defect contractions converge uniformly in time. The established NH/RM exponential path envelope identifies the limiting terminal density and supplies the existing common integrability bound.

Next increase the observed set. Almost surely on that reference,
\[
 \sum_i\sqrt{q_i}\sup_{s\le T}|B_i(s)|<\infty,
\]
because its expectation is the finite constant
\(E\sup_{s\le T}|B_1(s)|\sum_i\sqrt{q_i}\). Hence the field truncations converge in \(C([0,T];\ell^1)\). Normalized tilted moments of the bounded source are continuous on these compact field paths. The bound \(0\le d_i\le q_iF_i\le w_i\) controls the source sum uniformly. The elementary bounded-spin fourth-cumulant bound and \(\sum_iq_i<\infty\) control the Hilbert–Schmidt observer tail. These facts identify the limiting defect tensor uniformly in time.

Apply Fatou on the common reference to the nonnegative path functionals times \(L_T\). The initial tensor energies converge by positive-coefficient monotone convergence as in SD, and by the same fixed-source summable bound during free-box exhaustion. This proves AM6, AM15, AM17, AM19 and AM21 for the unchanged full record, with \(Z_0>0\) required for every normalized quantity. When \(Z_0>0\) and \(T>0\), the exponential maximal probability bound follows by passing the finite maximal bound at a smaller threshold and then increasing that threshold to the desired value. This preserves AM20's displayed constant and inequality on its stated domain.

For clarity about this last probability passage: uniform path convergence gives \(N^{(n)}_*\to N_*\) whenever the nonzero initial normalization converges. For \(x>0\), apply the finite bound to threshold \(x-\varepsilon\); the indicator of \(N_*>x-\varepsilon/2\) is eventually bounded by the finite event indicator at \(x-\varepsilon\). Pass with the terminal densities and then let \(\varepsilon\downarrow0\) to obtain the bound for \(N_*\ge x\). The case \(x=0\) is trivial. Equivalently one may first prove the strict-threshold bound and use monotonicity from smaller thresholds. A zero initial energy has a vanishing defect tensor and zero unnormalized energy moments by positivity; no instance of AM20's non-strict event is invoked in that case.

No infinite-dimensional stochastic differential equation, exchange of a time derivative with a record limit, or uniform-in-\(R\) approximation rate is asserted. The constants are independent of \(R\), while each passage fixes \(R\).

## 6. Why all these moments still do not pay an inverse normalization

The exact moment envelope exposes a limitation that the polynomial upper bound alone can hide. Suppose \(\alpha>0\) and \(\rho>0\). Then
\[
 \sum_{p\ge1}\lambda_p^{-1}<\infty.
\]
For the auxiliary independent waiting times in AM8, \(S_\infty=\sum_{p\ge1}E_p<\infty\) almost surely. Moreover
\[
 \delta(t):=P(S_\infty\le t)>0\quad\text{for every }t>0.
 \tag{AM23}
\]
To verify positivity, choose \(n\) so the expected tail \(\sum_{p>n}E_p\) is at most \(t/4\). That tail is at most \(t/2\) with probability at least \(1/2\), by Markov's inequality. Independently, the first \(n\) waiting times are each at most \(t/(2n)\) with strictly positive probability. The intersection has positive probability.

Consequently
\[
 z_p(t)\downarrow\delta(t)>0\quad\text{as }p\to\infty.
 \tag{AM24}
\]
Fix such a time. For \(0<\varepsilon<1\), let \(L_\varepsilon\) equal \(1-\varepsilon\) with probability \(\delta(t)\) and zero otherwise. This is solely a test of the information contained in the moment estimates; it is not proposed as an Ising posterior or a solution of AM3. For every integer \(p\ge1\),
\[
 E L_\varepsilon^p
 =\delta(t)(1-\varepsilon)^p\le z_p(t),
\]
so it satisfies the entire exact moment hierarchy and all scalar exponential consequences. Nevertheless, for any \(r>0\),
\[
 E(1-L_\varepsilon)^{-r}
 =1-\delta(t)+\delta(t)\varepsilon^{-r}\longrightarrow\infty.
 \tag{AM25}
\]
Thus these moment estimates, even together with strict \(L_\varepsilon<1\), imply no uniform inverse moment of \(c_i/F_i=1-\ell_i\). This does not refute an inverse estimate that uses additional Ising structure. It specifies why one cannot remove a root normalization, an exterior partition ratio, or an actual shared-output denominator merely by citing AM6 or AM9.

## 7. A source metric with an explicit moving-tensor remainder

Return here to the finite experiment and assume \(Z_0>0\) throughout this section. The defect estimates can be attached to an exact operator expression without taking any inverse of the full initial Gram matrix. Restrict source columns to the active support \(a_i>0\) and keep \(Z_0,H,\nu\) from AM13. Then \(\nu_i>0\) on this support: the ordered observer triple \((i,i,i)\) is retained, and its coefficient of source \(\sigma_i\) at zero field is \(2q_i^{3/2}>0\). Hence \(a_i(Ha)_i>0\).

Define a linear map from this weighted source space to the complete observer tensor by
\[
 \mathcal A_t
 =Z_0^{-1/2}U_{h(t)}
       \operatorname{diag}\left(\frac{a_i}{\sqrt{\nu_i}}\right),
 \qquad
 \xi_i(t)=\sqrt{\nu_i}\ell_i(t).
 \tag{AM26}
\]
All source columns in this formula refer to the same original posterior and rates. At zero field,
\[
 (\mathcal A_0^{\mathsf T}\mathcal A_0)_{ij}
 =\frac{\gamma_{ij}}{\sqrt{\nu_i\nu_j}},\qquad
 \mathcal A_0^{\mathsf T}\mathcal A_0\sqrt\nu=\sqrt\nu.
\]
This matrix is symmetric, positive semidefinite, and entrywise nonnegative. Its weighted row sum is one, so the same Schur argument as in SD proves
\[
 \|\mathcal A_0\|_{\mathrm{op}}=1.
 \tag{AM27}
\]
This exact normalization includes all source cross terms. It is not an entrywise comparison with an individual initial tensor entry.

The source defect and the tensor motion obey the pathwise identities
\[
 \frac{U_0(d(t))}{\sqrt{Z_0}}=\mathcal A_0\xi(t),\qquad
 \frac{(U_{h(t)}-U_0)(d(t))}{\sqrt{Z_0}}
       =(\mathcal A_t-\mathcal A_0)\xi(t).
 \tag{AM28}
\]
For every integer \(k\ge2\), Jensen gives
\(E\|\xi(t)\|_2^k\le z_k(t)\). The norm \(\|\xi(t)\|_2\) has the same nonnegative-submartingale and maximal-tail arguments as \(N_t\). Let
\[
 K_t=\|\mathcal A_t-\mathcal A_0\|_{\mathrm{op}}.
\]
For integer \(p\ge2\), with \(p'=p/(p-1)\), Hölder now gives the precise sufficient estimate
\[
 \boxed{\quad
 E\|(U_{h(t)}-U_0)(d(t))\|_2^2
 \le Z_0\,z_{2p}(t)^{1/p}
        \big(E K_t^{2p'}\big)^{1/p'}
 \le Z_0 A_{2p}^{1/p}t^2
        \big(E K_t^{2p'}\big)^{1/p'}.
 \quad}
 \tag{AM29}
\]
If \(K_t\) instead has a deterministic essential bound, AM29 holds with \(p=1\), \(z_2(t)\), and that squared essential bound. For any square-integrable random observer tensor \(Y_t\) in the same actual experiment, Cauchy--Schwarz gives
\[
 \left|E\left\langle Y_t,(U_{h(t)}-U_0)(d(t))\right\rangle\right|
 \le\sqrt{E\|Y_t\|_2^2\,Z_0}\;
 z_{2p}(t)^{1/(2p)}
 \big(EK_t^{2p'}\big)^{1/(2p')}.
 \tag{AM30}
\]
No independence of \(K_t,\xi(t)\), or \(Y_t\) has been used. Every moving factor stays inside its actual expectation.

AM29 is a reduction, not a payment of its last factor. The initial value \(K_0=0\) and \(\|\mathcal A_0\|_{\rm op}=1\) do not give a common positive-time bound on \(EK_t^{2p'}\). Such an operator estimate would need to control transport between different observer tensor entries; the previously proved two-spin failure of a same-entry comparison cannot be ignored. The operator here concerns the observed source support \(a=QF\), and a bound for it alone is also not yet a bound for \(U_h(w)\) with the original full source. The remaining fifth-cumulant energy and other terms in the exact PM balance are not removed by AM29.

The annealed zero-field multilayer bound MT controls a different expectation. Its exact bridge retains \(\mathcal L_{\Lambda\setminus C}(t)/\mathcal L_\Lambda(t)\); neither AM6 nor AM29 compares that law with the actual output law or removes this factor. The shared-output inverse likelihood and moving Hessian of the original RP kernel remain explicit downstream obligations. The original relative posterior upper and the three-dimensional non-Gaussian conformal scaling-limit problem remain open.

## 8. Source, reading and execution ledger

- Inherited current/filtering source at remote main 66db65ab170ca7b90a0975f4200100c215edb10d: own Ising 3.3.5 work/nonisolated-root-hessian-payment.md, connector-reported blob 5a80f20f4e0acaf9ce9d592f4369fcf6e47c089f. In this subtask, its NH12–28 region and complete §7 were read. NH20/NH27 and the original fixed-scale common-reference construction are used. Its whole manuscript and predecessor RM were not freshly reaudited.
- Scratch source-defect-frozen-tensor.md by root and survey_scale, SHA256 ac248363561ca8642ebd2c214d5eccf430ffdb4af543f2a54951b7c4bff2ded8: full mathematical body SD1–24 was read. Its second-moment argument is extended, and its distinction between frozen and moving tensors is retained. This note does not assign an independent-review status to that candidate.
- Scratch multilayer-fourth-tensor-transport.md by survey_response, SHA256 4e492bacbab180f1de52b67533ce031530cca14e4f37f42333ddf28383c8c695: full body MT1–21 was read. Sections 2–11 of its matching review were visible and read in the combined source output, including the retained exterior-factor corollary; the review's opening was truncated in that output. MT is used only to identify the unproved bridge, not as a premise for AM4–30.
- Own work/posterior-martingale-budget.md, connector-reported blob ac18ce1658750fbb4e1071f61c1de743b9381451: selected source-filtering context, PM28–30 and the two-spin conclusion PM34 were read in this subtask. The complete original proof and its other higher-order conversion claims were not freshly reaudited.
- All new conclusions AM4–30 were derived in written analysis from the displayed inputs. No finite-spin enumeration, simulation, symbolic package or numerical fit was used for mathematical evidence. File creation and subsequent hash/size checks are bookkeeping, not validation of the theorem.
- Failed route recorded: promoting small actual covariance deficits, even with all the proved moments, to control of an inverse normalization is not justified; AM23–25 show the exact moment-information obstruction. Positive-time source/tensor order is not asserted. No proof uses the independently circulating zero-field sixth-tensor draft.
