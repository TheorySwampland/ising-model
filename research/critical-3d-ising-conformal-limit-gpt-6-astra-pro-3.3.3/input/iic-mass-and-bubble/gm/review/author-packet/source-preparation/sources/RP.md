# Original root pairs for the posterior fourth tensor: author exploration

2026-10-09 UTC. Ising 3.3.5, development 35. Authors: root and complex_strip_author. This is a finite author candidate prepared for a separate complete nonauthor review; the development number does not assign a natural publication batch. It is excluded from natural publication 30. Root supplied the original NW/NL direction and required retention of the mean square. The new calculations below concern a finite analytic representation, two polarized payments, and a precise obstruction to one intermediate estimate. They do not establish the missing original relative posterior budget. The original conformal scaling-limit goal remains **OPEN**.

## 1. Scope and the promising route

Keep the original zero-field free Ising law on a finite loopless graph with finite couplings \(J_e\ge0\), a nonnegative source \(X=\sum_xw_x\sigma_x\), \(G_{ij}=E[\sigma_i\sigma_j]\), \(F_k=E[X\sigma_k]\), \(V=EX^2\), and fixed nonnegative observation rates \(q\). For the eventual original lattice application the rates stay \(q_i=w_i/\lambda_R\), with the original full-source \(V_R\); nothing below recalibrates them or supplies an infinite nonlocal component-law passage.

Use NW/NL's original source-plus-vacuum **complete union root component**, not a single current's marked odd component. Explicitly, for an induced vertex set \(U\), use
\[
 Z_U(h)=2^{-|U|}\sum_{\sigma_U}
 \exp\left\{\sum_{e\subset U}J_e\sigma_e+
                    \sum_{i\in U}h_i\sigma_i\right\},
 \qquad Z_\varnothing=1.
\]
The prior weight \(W_{xk}(C)\) sums two currents on the induced graph \(C\), with sources \((\{x\}\mathbin{\triangle}\{k\},\varnothing)\), their full union connected on all of \(C\), and both marked physical endpoints in \(C\). Each current has the original weight \(\prod_eJ_e^{n_e}/n_e!\). The weight is zero if \(C\) misses an endpoint. When \(x=k\), the parity source cancels but the marked root remains; in particular \(W_{kk}(\{k\})=1\). Put \(M_{X,k}(C)=\sum_xw_xW_{xk}(C)\). The old NL1 partition decomposition gives \(\sum_CM_{X,k}(C)a_C^2=F_k\).

For each \(F_k>0\), abbreviate the NL2 law by \(Q_k\):
\[
 Q_k(C)=\frac{M_{X,k}(C)a_C^2}{F_k},\qquad
 a_C=\frac{Z_{\Lambda\setminus C}(0)}{Z_\Lambda(0)},\qquad
 R_C(h)=\frac{r_C(h)}{a_C},\qquad
 r_C(h)=\frac{Z_{\Lambda\setminus C}(h)}{Z_\Lambda(h)}.
\]
The normalized partitions are exactly those of NW/NL. Every component in \(Q_k\) contains the marked root \(k\), including the double-vacuum repeated-endpoint channel.

The proposed route is to retain **two independent components under this same original root law before estimating the tensor square**. Their zero-field deletion-covariance inner product gives a positive auxiliary probability measure whose normalizing mass is exactly the initial tensor energy. It changes neither the actual spin/noise law nor the prior component law; the additional measure is an explicit weighted average used to state an identity.

## 2. Finite posterior Hessian identity

Extend complement spins' means and covariances by zero on \(C\). At any real signed field \(h\), set
\[
 \delta_i^C(h)=m_i(h)-\widetilde m_i^C(h),\qquad
 B_{C,h}(i,j)=\operatorname{Cov}_h(\sigma_i,\sigma_j)
                  -\operatorname{Cov}_{\Lambda\setminus C,h}(\sigma_i,\sigma_j).
\]
At zero field, \(\delta^C=0\) and \(B_{C,0}=B_C\) is entrywise nonnegative by the zero-field domain comparison. No entrywise sign or positive-semidefinite order is asserted for \(B_{C,h}\) at mixed fields.

The existing NL polarized covariance identity is
\[
 \operatorname{Cov}_h(X,\sigma_k)=F_k E_{Q_k}R_C(h)^2.
\]
Since \(\partial_i\log R_C=-\delta_i^C\) and
\(\partial_j\delta_i^C=B_{C,h}(i,j)\), direct differentiation gives, including all repeated physical labels,
\[
 \boxed{\quad
 \kappa_{4,h}(X,\sigma_k,\sigma_i,\sigma_j)
 =-2F_k E_{Q_k}\!\left[
 R_C(h)^2\{B_{C,h}(i,j)-2\delta_i^C(h)\delta_j^C(h)\}\right].
 \quad}
 \tag{RP1}
\]
This is a finite partition identity; no sign of the posterior fourth cumulant is inserted.

Let \(D_q=\operatorname{diag}(q_i)\), and define matrices
\[
 \mathsf B_C=\sqrt{D_q}B_C\sqrt{D_q},\qquad
 \mathsf H_C(h)=\sqrt{D_q}
       [B_{C,h}-2\delta^C(h)(\delta^C(h))^\mathsf T]\sqrt{D_q}.
\]
Write
\(\mathcal T_q(h)=\sum_{i,j,k}q_iq_jq_k
\kappa_{4,h}(X,\sigma_i,\sigma_j,\sigma_k)^2\) and
\(\mathcal T_0=\mathcal T_q(0)\), always over ordered physical labels with all coincidences. Use only roots with \(q_kF_k^2>0\). Roots with \(F_k=0\) have zero unnormalized covariance and cumulant channels by NL's nonnegative weights. RP1 yields
\[
 \mathcal T_q(h)
 =4\sum_k q_kF_k^2
       \left\|E_{Q_k}[R_C(h)^2\mathsf H_C(h)]\right\|_{\rm HS}^2,
 \quad
 \mathcal T_0
 =4\sum_k q_kF_k^2\|E_{Q_k}\mathsf B_C\|_{\rm HS}^2.
 \tag{RP2}
\]
The expectation remains inside the square.

## 3. An exact positive initial root-pair measure and its unpaid kernel

For two independent components \(C,D\sim Q_k\), put
\[
 g_k(C,D)=\langle\mathsf B_C,\mathsf B_D\rangle_{\rm HS}\ge0.
\]
For an active root, \(B_C(k,k)=B_D(k,k)=1\) and \(q_k>0\), so in fact \(g_k(C,D)\ge q_k^2>0\). When there is at least one active root, the repeated diagonal gives \(\mathcal T_0>0\), and \(V\ge F_k^2>0\) makes the source normalization valid. Define
\[
 \Pi_0(k,C,D)=
 \frac{4q_kF_k^2}{\mathcal T_0}
       Q_k(C)Q_k(D)g_k(C,D).
 \tag{RP3}
\]
By RP2 this is a probability measure. It is an auxiliary measure determined entirely at zero field by the initial tensor. It is **not the law of actual posterior components**, and is not substituted for the actual output law. If there is no active root, the tensor is identically zero and no normalized measure or ratio is formed.

For every finite \(t\ge0\), use the actual Gaussian record \(Y_i(t)=\sqrt{tq_i}\sigma_i+Z_i\), with independent standard noises independent of the same original spin sample, and \(h_i(t)=\sqrt{tq_i}Y_i(t)\). Let \(I=\{i:q_i>0\}\), extend \(h(t)\) by zero outside \(I\), and note that adding zero-rate pure-noise coordinates leaves every identity unchanged. Write
\(\varphi_I(y)=(2\pi)^{-|I|/2}\exp(-|y|^2/2)\).
All \(p\)'s below are **Lebesgue densities on the same \(\mathbb R^I\)**, and \(P_t(dy)=p_t(y)\,dy\) is the one actual output law. Direct Gaussian completion gives
\[
 p_t(y)=\varphi_I(y)e^{-t\sum_Iq_i/2}
                   \frac{Z_\Lambda(h(t,y))}{Z_\Lambda(0)}.
\]
For a fixed auxiliary component \(C\), let \(p_{C,t}^0\) be precisely NW's deleted output: the induced complement Ising signal and **zero signal**, hence pure Gaussian noise, on \(I\cap C\). With \(q(C)=\sum_{i\in C\cap I}q_i\), the density on that same space and reference is
\[
 p_{C,t}^0(y)=\varphi_I(y)e^{-t\sum_{I\setminus C}q_i/2}
       \frac{Z_{\Lambda\setminus C}(h(t,y))}
            {Z_{\Lambda\setminus C}(0)}.
\]
This is a normalized auxiliary likelihood, not a replacement prior for \(X\) or for the actual experiment. The partition fields in the numerator are merely restricted to the induced complement. The densities are everywhere positive. Taking their quotient gives, with no vertex-normalization factor omitted,
\[
 D_C(t,y):=\frac{p_{C,t}^0(y)}{p_t(y)}
 =e^{tq(C)/2}
       \frac{Z_{\Lambda\setminus C}(h)}{Z_\Lambda(h)}
       \frac{Z_\Lambda(0)}{Z_{\Lambda\setminus C}(0)}
 =e^{tq(C)/2}\frac{r_C(h)}{a_C},
\]
\[
 R_C(h(t,y))=e^{-tq(C)/2}D_C(t,y).
\]
These are precisely NW5's ratios. To display the common-density cancellation explicitly, abbreviate
\(L_{C,D}(y)=\langle\mathsf H_C(h(t,y)),\mathsf H_D(h(t,y))\rangle_{\rm HS}\).
Then
\[
 \begin{aligned}
 E_{P_t}[R_C^2R_D^2 L_{C,D}]
 &=\int p_t(y)R_C(h(t,y))^2R_D(h(t,y))^2L_{C,D}(y)\,dy\\
 &=e^{-t(q(C)+q(D))}
     \int p_t(y)
       \left(\frac{p_{C,t}^0(y)}{p_t(y)}\right)^2
       \left(\frac{p_{D,t}^0(y)}{p_t(y)}\right)^2L_{C,D}(y)\,dy\\
 &=e^{-t(q(C)+q(D))}
     \int\frac{[p_{C,t}^0(y)]^2[p_{D,t}^0(y)]^2}{p_t(y)^3}
               L_{C,D}(y)\,dy.
 \end{aligned}
\]
There is one expectation under \(P_t\), not two independent output samples. \(C,D\) are independent only under their initial \(Q_k\otimes Q_k\) law before the explicit RP3 weighting. The power three in the denominator is the remaining power after one factor of \(p_t\) from this single actual expectation cancels one of the four quotient factors.

Consequently the actual budget ratio has the exact finite representation
\[
 \boxed{\quad
 \frac{\mathcal Q_4(t)}J
 =E_{\Pi_0}\Psi_{k,C,D}(t),\qquad
 \mathcal Q_4(t)=\frac{E_{P_t}\mathcal T_q(h(t))}{6V},
 \quad J=\frac{\mathcal T_0}{6V},
 \quad}
 \tag{RP4}
\]
where
\[
 \Psi_{k,C,D}(t)=
 \frac{e^{-t(q(C)+q(D))}}{g_k(C,D)}
 \int
 \frac{[p_{C,t}^0(y)]^2[p_{D,t}^0(y)]^2}{p_t(y)^3}
 \langle\mathsf H_C(h(t,y)),\mathsf H_D(h(t,y))\rangle_{\rm HS}\,dy.
 \tag{RP5}
\]
The kernel can have either sign; only the initial measure is asserted positive. At \(t=0\), \(\Psi_{k,C,D}(0)=1\). All displayed finite integrals exist: there are finitely many spin atoms and components, Gaussian shifts are finite, and \(R_C\le1/a_C\) by NW9.

RP5 isolates the pending issue. A scale-uniform upper estimate must retain the joint deleted-output factor \(p_C^2p_D^2/p^3\) and the posterior Hessian/score contraction, or pay their cancellation after averaging under \(\Pi_0\). An original \(Q_k\) bound on \(q(C)\) does not directly control this joint likelihood, the factor \(g_k(C,D)^{-1}\), or the newly weighted \(\Pi_0\) average. No estimate on RP5 is proved here.

## 4. Two exact polarized payments that can be retained

First multiply old NW21 by \(V\) before replacing \(X\) by \(X+\varepsilon\sigma_k\). The current weight changes as
\(W_{X+\varepsilon\sigma_k}=W_X+2\varepsilon M_{X,k}+\varepsilon^2W_{kk}\),
whereas \(F_i\) changes to \(F_i+\varepsilon G_{ik}\). Comparing the linear coefficients gives the source-pinned form
\[
 \boxed{\quad
 Q_k(i,j\in C)+E_{Q_k}B_C(i,j)^2
 =\frac{G_{ij}(F_iG_{jk}+F_jG_{ik})}{F_k}.
 \quad}
 \tag{RP6}
\]
No \(V_\varepsilon\) or \(F_{k,\varepsilon}\) is treated as constant during this calculation. The diagonal recovers old NL6.

Put \(\Gamma_C(q)=\|\mathsf B_C\|_{\rm HS}^2\). If \(q_iF_i\le w_i\), old NL6 and RP6 imply, **for each fixed root with \(F_k>0\)**,
\[
 E_{Q_k}q(C)=\frac{\sum_iq_iF_iG_{ik}}{F_k}\le1,
\]
\[
 E_{Q_k}[q(C)^2+\Gamma_C(q)]
 =\frac{2}{F_k}F^\mathsf T D_qG D_qG_{\cdot k}\le2.
 \tag{RP7}
\]
For the last inequality, \(D_qF\le w\) gives
\(F^\mathsf T D_qGD_qG_{\cdot k}
\le w^\mathsf T GD_qG_{\cdot k}
=F^\mathsf T D_qG_{\cdot k}
\le w^\mathsf TG_{\cdot k}=F_k\).
All comparisons here are entrywise zero-field comparisons, not a matrix order for \(B_C\).

Second, keep \(h,q\) fixed while polarizing the old all-real-field identity NW15 in the same observable direction. Its linear coefficient, after cancelling the common factor two, is
\[
 \sum_C M_{X,k}(C)r_C(h)^2
        [(\delta_i^C(h))^2-\mathbf1_{\{i\in C\}}]
 =-\operatorname{Cov}_h(X,\sigma_i)
       \operatorname{Cov}_h(\sigma_k,\sigma_i).
\]
Sum with \(q_i\), use \(M_{X,k}r_C^2=F_kQ_k(C)R_C^2\), and divide by the fixed zero-field \(F_k\). This gives the pointwise cancellation
\[
 \boxed{\quad
 E_{Q_k}\!\left[
 R_C(h)^2
 \left\{q(C)-\sum_iq_i[\delta_i^C(h)]^2\right\}\right]
 =
 \frac1{F_k}\sum_iq_i
 \operatorname{Cov}_h(X,\sigma_i)
 \operatorname{Cov}_h(\sigma_k,\sigma_i)\ge0.
 \quad}
 \tag{RP8}
\]
The final sign follows from ferromagnetic covariance nonnegativity at arbitrary real fields and \(w\ge0\); here it also follows directly from the same NW/NL covariance representation with its nonnegative component weights. This pays the score square only **after the original component average with the actual \(R_C(h)^2\) weight**. It neither asserts the inequality component by component nor replaces this weighted mass by its zero-field moment. Thus it is a cancellation worth retaining while estimating RP5, but is not yet the fourth-tensor payment.

## 5. Hand counterexample to paying Jensen's loss by component-mass bounds

This example tests a proposed stronger intermediate inequality on the general finite adapted ferromagnetic class. It is not a replacement of the original three-dimensional Gaussian model and does not refute its posterior budget.

Take a star with center \(0\), \(N\ge2\) leaves, and every edge \(\tanh J=\theta=N^{-2}\). Use the positive full source
\[
 w_0=\theta,\quad w_i=1\ (i\ne0),\quad
 \lambda=1+N\theta^2,\quad q_i=w_i/\lambda .
\]
Then \(F_i=\lambda\) at a leaf and \(F_0=(N+1)\theta\). Adaptation holds at every site: leaves have equality, and
\(\lambda-F_0=(1-\theta)(1-N\theta)\ge0\).

Under the specified original \(Q_0\), the endpoint is uniformly distributed over the center and the \(N\) leaves. A chosen leaf forces its edge into the union root component. Every other edge has two independent vacuum currents and its union is occupied with probability \(\theta^2\), independently on this tree. Thus each leaf belongs to \(C\) with probability
\[
 p=\frac{1+N\theta^2}{N+1}=\frac{\lambda}{N+1}.
\]
Deleting the center leaves independent surviving leaves. Hence
\(B_C(i,i)=1_{\{i\in C\}}\),
\(B_C(i,j)=\theta^2\) for distinct leaves,
\(B_C(0,i)=\theta\), and \(B_C(0,0)=1\).
Keeping the ordered off-diagonal counts gives exactly
\[
 E_{Q_0}\Gamma_C=
 \frac{N}{\lambda(N+1)}
 +\frac{\theta^2+2N\theta^3+N(N-1)\theta^4}{\lambda^2}
 \ge\frac13,
\]
\[
 \overline\Gamma:=
 \|E_{Q_0}\mathsf B_C\|_{\rm HS}^2
 =
 \frac{N}{(N+1)^2}
 +\frac{\theta^2+2N\theta^3+N(N-1)\theta^4}{\lambda^2}
 \le\frac3N .
 \tag{RP9}
\]
The final estimate follows, for example, by bounding the second numerator by \(N^{-4}(1+1/N)^2\), using \(N\ge2\) and \(\lambda\ge1\). Therefore \(E\Gamma_C/\overline\Gamma\ge N/9\).

Nevertheless, every fixed exponential moment of the component mass under this same \(Q_0\) is uniformly bounded. Couple the forced-edge construction with \(B\sim\operatorname{Bin}(N,\theta^2)\); then \(q(C)\le(\theta+1+B)/\lambda\). For every fixed \(s\ge0\),
\[
 E_{Q_0}e^{sq(C)}
 \le\exp\{5s/4+(e^s-1)/8\},
 \tag{RP10}
\]
since \(\theta\le1/4\), \(N\theta^2=N^{-3}\le1/8\), and \(\lambda\ge1\).

Thus common component-mass moment or exponential-moment **upper bounds** do not yield a uniform finite constant in
\(E_{Q_k}\Gamma_C\le C\|E_{Q_k}\mathsf B_C\|_{\rm HS}^2\)
on this finite adapted class. The displayed exponential bound is for the specified center root \(Q_0\); no assertion about all other roots is needed. This does not disprove an inequality using the full exact moment sequence, a different signed argument, the summed posterior tensor ratio, or the original cubic-lattice problem.

## 6. Actual intake and author boundary

Freshly read, in full and without truncated output: own NW main, own NL main, and the 134-LF peer-window comparison. The needed source identities are NW3, NW5, NW9, NW15, NW20--21 and NL2--3/NL6--7. RP1 is direct finite differentiation; RP6--8 are explicit polarizations of paid identities, with their normalization retained. No broader NW infrared or SQ consequence is adopted here.

The peer comparison's Curie--Weiss density-floor and centered all-degree mechanism is background motivation only. Its peer manuscripts and external primary papers were not newly read or adopted in this exploration, and no one-dimensional mixture representation is asserted for the original cubic state.

The delegated strip_smalltime_audit agent independently hand-checked the specified star construction, exact counts, adaptation, Jensen-loss ratio and exponential upper bound. Its response was a conditional local check, not a complete review of this note or its original source chain. Root and complex_strip_author remain on the author side; future adoption requires a separate complete nonauthor review.

All calculations were analytic. No mathematical program, enumeration, simulation, symbolic checker or legacy checker was run. Only new batch35-* scratch artifacts were written. No canonical file, peer unit, remote ref or old CS32/SL33 freeze was modified.
