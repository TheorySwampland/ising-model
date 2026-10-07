# Original Gaussian source: a local observation heat criterion and the subpower-window limitation

Research batch 20, 2026-10-07. Unit: Ising 3.3.2. The new equal-status peer input is 3.3.4 `deletion-transfer.md`, blob `b66744db36854cf9c1e79ea23b843d9969c9b0c5` at `36721ad31a54f84965e18069de05c8c2c9e664d6`. Its full proof was independently reconstructed in [the fixed-source peer audit](../input/batch20-peer-3.3.4-audit.md). This note adapts that argument to the **unchanged original summable Gaussian magnetic source**, using a smooth cutoff only on observation coordinates. It then connects the resulting criterion to the own batch-19 surviving-pair response. No required macroscopic response estimate is proved here.

## 1. Actual Gaussian quantities and the infinite trace-class matrix

For every real \(N\ge1\), use the prescribed critical free, zero-field cubic Ising state and set
\[
w_N(x)=e^{-|x|^2/(2N^2)},\quad
M_N=\sum_xw_N(x)\sigma_x,\quad
V_N=E M_N^2,\quad F_N(x)=E[M_N\sigma_x],
\quad\delta_N={-\kappa_4(M_N)\over2V_N^2}.
\tag{GH1}
\]
The sum is uniformly absolutely convergent in the spin configuration at each fixed \(N\). In particular it is bounded, all fixed-source moments exist, and source cutoffs converge uniformly in the spin configuration.

Define, on all lattice observation coordinates,
\[
L_N(x,y)={-\kappa_4(M_N,M_N,\sigma_x,\sigma_y)\over2V_N},
\qquad
\mathcal C_N(x,y)=\operatorname{Cov}(M_N^2,\sigma_x\sigma_y).
\tag{GH2}
\]
The peer's DSS-Hessian proof first applies to finite magnetic source and finite free volume. Fix the source cutoff and observation coordinates, take the free-volume limit, then remove the magnetic source cutoff in \(\ell^1\). Uniform convergence of \(M_N\) justifies every fixed cumulant limit. Thus every finite principal matrix obeys
\[
L_N\succeq0,\quad0\le L_N(x,y)\le F_N(x)F_N(y)/V_N,
\quad L_N(x,x)=F_N(x)^2/V_N,
\quad w_N^TL_Nw_N=\delta_NV_N.
\tag{GH3}
\]
Every \(F_N(x)>0\), by the original positive path correlation from the source site zero. The last infinite sum follows either by bounded multilinearity or by nonnegative convergence, retaining the actual \(V_N\).

Write
\[
u_N(x)=\sqrt{w_N(x)F_N(x)},\qquad
\nu_N(x)={w_N(x)F_N(x)\over V_N},
\qquad
\mathcal A_N(x,y)=
\sqrt{{w_N(x)w_N(y)\over F_N(x)F_N(y)}}L_N(x,y).
\tag{GH4}
\]
The two distinct symbols are intentional: \(u_N\) is the square-root vector and \(\nu_N\) is the original endpoint probability measure. Every finite compression of \(\mathcal A_N\) is positive and has trace at most one. Its quadratic form therefore extends to a bounded positive operator on \(\ell^2(\mathbb Z^3)\), and the summable diagonal makes it trace class. Moreover
\[
\operatorname{Tr}\mathcal A_N=\sum_x\nu_N(x)=1,
\qquad
\|\mathcal A_N\|_{\mathrm{HS}}^2
=\sum_{x,y}\mathcal A_N(x,y)^2\le\delta_N.
\tag{GH5}
\]
Indeed GH3 bounds each square by \(w_N(x)w_N(y)L_N(x,y)/V_N\); summing gives exactly \(\delta_N\). No diagonalized spectral state or homogeneous torus source has replaced the original spin model. This argument also gives strict positivity of \(\delta_N\) at each fixed \(N\), since a positive trace-one operator has nonzero Hilbert–Schmidt norm.

## 2. A deterministic observation cutoff with a positive trace mass

Fix \(\chi\in C_c^\infty((-2,2)^3)\), \(0\le\chi\le1\), with \(\chi=1\) on \([-1,1]^3\). Put \(\chi_{N,x}=\chi(x/N)\),
\[
\mathcal A_N^\chi=\operatorname{diag}(\chi_N)\mathcal A_N
                       \operatorname{diag}(\chi_N),\qquad
q_N(x)=\chi_{N,x}u_N(x),\qquad
m_N=\operatorname{Tr}\mathcal A_N^\chi=\nu_N(\chi_N^2).
\tag{GH6}
\]
These are a finite observation matrix, vector and scalar. **The magnetic source in \(M_N,F_N,V_N,L_N,\mathcal C_N\) is still the full \(w_N\).** In particular no field covariance or current source law has been recomputed with \(\chi_Nw_N\).

There is \(m_*>0\), independent of real \(N\ge1\), such that
\[
m_*\le m_N\le1,\qquad
\|q_N\|_2^2=V_Nm_N,
\qquad\|\mathcal A_N^\chi\|_{\mathrm{HS}}^2\le\delta_N.
\tag{GH7}
\]
For an elementary proof of the lower bound, set \(L=\lfloor N\rfloor\) and let \(\Gamma_L^2\) denote the original block variance on \(Q_L\). The fixed-unit-cube tiling estimate gives, for every sampled Schwartz profile \(h\),
\(\operatorname{Var}\sum h(x/L)\sigma_x\le p(h)^2\Gamma_L^2\), where \(p\) is the sum of unit-cube suprema. Since \(L/N\in[1/2,1]\), the seminorms of the Gaussian profiles \(e^{-(L/N)^2|\cdot|^2/2}\) are uniformly bounded. Hence \(V_N\le C\Gamma_L^2\). On \(Q_L\), \(\chi_N=1\) and \(w_N\ge e^{-3/2}\). Keeping just pairs in \(Q_L\) in the numerator of \(m_N\) gives \(m_NV_N\ge e^{-3}\Gamma_L^2\). This proves GH7. The same argument gives \(V_N\asymp\Gamma_L^2\), without a critical exponent. The Hilbert–Schmidt bound follows termwise from \(0\le\chi_N\le1\).

## 3. The geometric energy stays bounded for the original Gaussian

Choose the auxiliary box \(\Lambda_N=\{-\lceil3N\rceil,\ldots,\lceil3N\rceil\}^3\) and its deterministic positive Dirichlet Laplacian
\[
H_N=N^2\Delta_{\Lambda_N}^{\mathrm D}.
\tag{GH8}
\]
The Ising correlations are not changed. The observation vector has a fixed physical margin from this box boundary. There is \(C_\chi<\infty\) such that
\[
{\langle q_N,H_Nq_N\rangle\over V_N}\le C_\chi,
\qquad
{\langle q_N,H_N^sq_N\rangle\over V_N}
\le C_\chi^s m_N^{1-s}\le C_{\chi,s},
\quad0<s\le1.
\tag{GH9}
\]

Here is a proof covering the summable source rather than a compact-source substitution. Set \(g_N=\sqrt{w_N}\). Translation invariance gives
\(F_N(x)=\sum_zG(z)g_N(x+z)^2\). Each corresponding vector belongs to \(\ell^2(G)\), since \(G\le1\) and the squared Gaussian is summable. Thus the reverse triangle inequality gives
\[
(\sqrt{F_N(x)}-\sqrt{F_N(x+e)})^2
\le\sum_zG(z)[g_N(x+z)-g_N(x+e+z)]^2.
\tag{GH10}
\]
A direct mean-value Gaussian bound, valid uniformly for \(N\ge1\), is
\[
[g_N(x+e)-g_N(x)]^2\le C N^{-2}h(x/N),
\qquad h(y)=e^{-|y|^2/4}.
\tag{GH11}
\]
Expand \(u_N=g_N\sqrt{F_N}\) by the two-term square inequality. The sum of its first gradient term is bounded by \(CN^{-2}\sum_xh(x/N)F_N(x)\). The second, using GH10–GH11 and Tonelli, is bounded by \(CN^{-2}\operatorname{Cov}(M_N(h),M_N(\text{one-step translated source}))\). The fixed-profile tiling estimate and \(V_N\asymp\Gamma_{\lfloor N\rfloor}^2\) bound both covariances by \(CV_N\). The translated source has exactly the same variance \(V_N\). Therefore
\[
\sum_{x,i}[u_N(x+e_i)-u_N(x)]^2\le CN^{-2}V_N.
\tag{GH12}
\]
All rearranged sums are nonnegative and finite; summability of the critical two-point function is not assumed. Multiplying by the smooth cutoff adds at most \(CN^{-2}\sum_xu_N(x)^2=CN^{-2}V_N\), because its one-step difference is \(O(N^{-1})\). The whole-lattice edge sum of the zero-extended \(q_N\) is exactly its Dirichlet form, proving the first bound in GH9. The second is spectral concavity, with probability weights \(|\langle q_N,e_k\rangle|^2/(V_Nm_N)\).

## 4. Fractional response, heat trace and the actual surviving-pair lower criterion

Define
\[
\eta_N(x,y)={\mathcal C_N(x,y)\over F_N(x)F_N(y)}
=2\left[1-{V_NL_N(x,y)\over F_N(x)F_N(y)}\right].
\tag{GH13}
\]
The original-source GKS and GH3 give \(0\le\eta_N\le2\), \(\eta_N(x,x)=0\). Equivalently it is the squared Gram distance for the unit-diagonal matrix in square brackets before subtraction. It is not an ordinary spin two-point distance or an overlap marginal.

For \(0<s\le1\), put \(J_{N,s}(x,y)=-(H_N^s)_{xy}\ge0\) for \(x\ne y\) and
\[
\begin{aligned}
\mathcal T_{N,s}^\chi
&={1\over2V_N}\sum_{x\ne y}J_{N,s}(x,y)q_N(x)q_N(y)\eta_N(x,y)\\
&={1\over2V_N}\sum_{x\ne y}J_{N,s}(x,y)\chi_{N,x}\chi_{N,y}
\sqrt{{w_N(x)w_N(y)\over F_N(x)F_N(y)}}\,\mathcal C_N(x,y).
\end{aligned}
\tag{GH14}
\]
The fractional sign follows from the positive killed-walk subordination formula; at \(s=1\), \(J=N^2\mathbf1_{x\sim y}\). This is an ordered-pair sum. Direct cumulant expansion gives exactly
\[
\mathcal E_{N,s}:=\operatorname{Tr}(H_N^s\mathcal A_N^\chi)
={\langle q_N,H_N^sq_N\rangle\over V_N}+\mathcal T_{N,s}^\chi.
\tag{GH15}
\]
The minus sign in the covariance part of \(\mathcal A_N^\chi\) and the nonpositive off-diagonal of \(H_N^s\) produce the positive sign in GH15. The diagonal covariance is zero, so no diagonal correction is discarded.

The complete Dirichlet sine spectrum has \(\lambda_k\ge c|k|^2\) uniformly in real \(N\ge1\). Therefore \(\operatorname{Tr}e^{-tH_N^s}\le C_s t^{-3/(2s)}\) for \(0<t\le2\). Applying Jensen to the trace-normalized positive matrix \(\mathcal A_N^\chi/m_N\), followed by Hilbert–Schmidt Cauchy, gives
\[
m_Ne^{-t\mathcal E_{N,s}/m_N}
\le\operatorname{Tr}(\mathcal A_N^\chi e^{-tH_N^s})
\le\sqrt{\delta_N}\,
 (\operatorname{Tr}e^{-2tH_N^s})^{1/2}.
\tag{GH16}
\]
This trace normalization is a deterministic matrix estimate, not a renormalized magnetic source or current experiment. Take \(t=m_N/(m_N+\mathcal E_{N,s})\). Since \(m_N\ge m_*\), GH9 and GH15 yield
\[
\boxed{\delta_N\ge c_{\chi,s}(1+\mathcal T_{N,s}^\chi)^{-3/(2s)},
\qquad0<s\le1.}
\tag{GH17}
\]
All magnetic-source entries in this bound are the full original Gaussian ones.

Let \(\Gamma_N^{\mathrm{surv}}\) denote any of the fixed-\(N\) scalar responses allowed by own `true-deletion-horizon.md`, H28–H35: the expected relative covariance decrease for pairs whose endpoints both survive the actual component deletion, obtained through the specified bounded-statistic limits. That theorem gives \(0\le\delta_N-\Gamma_N^{\mathrm{surv}}\le C/N\). Consequently every such response satisfies
\[
\boxed{\Gamma_N^{\mathrm{surv}}
\ge c_{\chi,s}(1+\mathcal T_{N,s}^\chi)^{-3/(2s)}-C/N.}
\tag{GH18}
\]
The right side may be replaced by its positive part. A uniform bound on one \(\mathcal T_{N,s}^\chi\) would therefore give both the missing uniform Gaussian fourth deficit and a positive surviving-pair response for all sufficiently large scales. No such bound has been proved.

## 5. A fixed physical heat time and the same noncommuting limits

For \(P_{N,t}=e^{-tH_N}\), define the original-variance-normalized quantities
\[
b_N^\chi(t)={q_N^TP_{N,t}q_N\over V_N},\qquad
\mathcal F_N^\chi(t)={1\over V_N}\sum_{x,y}P_{N,t}(x,y)
                  q_N(x)q_N(y)\eta_N(x,y).
\tag{GH19}
\]
Then
\[
\operatorname{Tr}(\mathcal A_N^\chi P_{N,t})
=b_N^\chi(t)-\tfrac12\mathcal F_N^\chi(t),\qquad
m_N-C_\chi t\le b_N^\chi(t)\le m_N,\qquad
0\le\mathcal F_N^\chi(t)\le2b_N^\chi(t).
\tag{GH20}
\]
The same Hilbert–Schmidt bound implies, for \(0<t\le1\),
\[
\boxed{\delta_N\ge c t^{3/2}
[m_N-C_\chi t-\tfrac12\mathcal F_N^\chi(t)]_+^2.}
\tag{GH21}
\]
Subtracting \(C/N\) gives the corresponding lower criterion for every \(\Gamma_N^{\mathrm{surv}}\). One fixed time and a uniform strictly positive bracket would suffice; it is not necessary to control every time or every fractional energy.

If \(\delta_{N_j}\to0\), then
\[
0\le2b_{N_j}^\chi(t)-\mathcal F_{N_j}^\chi(t)
\le C\sqrt{\delta_{N_j}}t^{-3/4}.
\tag{GH22}
\]
Since \(m_N\ge m_*\), division by this **observation trace mass**, followed by GH20, gives
\[
\lim_{t\downarrow0}\liminf_j {\mathcal F_{N_j}^\chi(t)\over m_{N_j}}
=\lim_{t\downarrow0}\limsup_j {\mathcal F_{N_j}^\chi(t)\over m_{N_j}}=2,
\qquad
\lim_{t\downarrow0}{\mathcal F_N^\chi(t)\over m_N}=0
\quad(N\text{ fixed}).
\tag{GH23}
\]
No convergence of \(m_{N_j}\) or \(b_{N_j}^\chi(t)\) is assumed. The fixed-\(N\) limit uses the finite observation matrix, \(P_{N,t}\to I\), and the exact zero diagonal of \(\eta_N\).

For \(0<s<1\), nonnegative subordination gives
\[
\mathcal T_{N,s}^\chi={s\over2\Gamma(1-s)}
\int_0^\infty\mathcal F_N^\chi(t)t^{-1-s}\,dt.
\tag{GH24}
\]
Thus a uniform estimate \(\mathcal F_N^\chi(t)/m_N\le Ct^\gamma\) at small times would suffice for every \(0<s<\min(1,\gamma)\). The peer's pointwise fusion hypothesis need only be supplied on the observation support: if \(\eta_N(x,y)\le C\min((|x-y|/N)^\alpha,1)\) whenever \(\chi_{N,x}\chi_{N,y}>0\), with \(0<\alpha\le2\), its killed-walk second-moment argument gives this with \(\gamma=\alpha/2\). The square \(M_N^2\) in \(\eta_N\) still contains the complete Gaussian source.

## 6. The direct heat weight of a subpower root window

This last estimate quantifies the geometric limitation independently of any current-transfer theorem. For \(h\ge0\), let \(\mathcal F_N^\chi(t;h)\) be the GH19 sum restricted to \(|x-y|_\infty\le h\). Then
\[
\boxed{0\le{\mathcal F_N^\chi(t;h)\over m_N}
\le C t^{-3/2}\left({h+1\over N}\right)^3,
\qquad0<t\le1.}
\tag{GH25}
\]

The killed heat kernel is bounded by the whole-lattice kernel at time \(N^2t\). Its elementary Fourier integral, using the quadratic lower bound for \(\sin^2(\theta/2)\) on \([-\pi,\pi]\), gives
\(\sup_{x,y}P_{N,t}(x,y)\le C(N^2t)^{-3/2}\).
This bound is also valid when \(N^2t<1\), as its right side then exceeds a fixed constant. Each row has at most \(C(h+1)^3\) sites in the restricted cube. Finally \(\eta_N\le2\), symmetry and \(2q_xq_y\le q_x^2+q_y^2\) give
\[
\mathcal F_N^\chi(t;h)
\le2m_N\sup_x\sum_{|x-y|_\infty\le h}P_{N,t}(x,y),
\]
which proves GH25 with the exact original variance retained.

For every fixed \(t>0\) and every \(\zeta<1\), setting \(h=N^\zeta\) makes this contribution vanish at order \(O_t(N^{-3(1-\zeta)})\) when \(\zeta\ge0\) (and at least \(O_t(N^{-3})\) when \(\zeta<0\)). If an estimate is used only to improve this strip's direct contribution in GH19, its gain is at most GH25. A macroscopic conclusion from such local information must additionally propagate it to pairs outside the strip.

The Gram structure in GH13 leaves that propagation possible: on a chain of \(k\) short jumps with \(\eta_N\le\varepsilon_N\) on each jump, the Hilbert-space triangle inequality gives \(\eta_N\le k^2\varepsilon_N\) between the two endpoints. Exact zero on every nearest-neighbour edge of a connected observation support therefore forces zero between all its points. Where chains of \(O(N/h)\) jumps are available, the direct triangle estimate would yield macroscopic flatness from \(\varepsilon_N=o((h/N)^2)\). Thus GH25 is a bound on a restricted heat sum, not an impossibility theorem for all local-to-global arguments.

This is not a lower bound on the true response and not an Ising counterexample. It identifies the additional spatial propagation needed when a current/IIC input controls only near pairs. The existing complete-Taylor transport compares near roots at one magnetic-source scale. It does not yet prove the even-channel estimate outside the subpower strip, nor identify the original-source heat average with the old overlap marginal. Increasing a subpower window exponent while leaving it below one does not alone resolve this direct-mass limitation; the current complete-Taylor bound has not yet been converted into a bound on \(\eta_N\) or into the stronger chain estimate just described.

## 7. Adoption boundary

The adaptation retains all original Gaussian magnetic weights, both occurrences of that source in the even response, and its true variance. The observation cutoff is explicit and has a proved positive trace mass. The argument applies to real source scales \(N\ge1\); the auxiliary box can change at integer thresholds because no derivative of that operator in \(N\) is taken.

The new conclusions are GH17–GH18, GH21–GH25 and their explicitly conditional non-Gaussian implication. They have not produced a uniform response bound, a signed radial forcing primitive, law uniqueness, a fixed pure-power amplitude or conformal covariance. The full-source trace-class passage, the smooth observation energy, the surviving-pair normalization and the heat-mass quantifiers are explicit parts of the proof. No numerical test is used in the derivation.
