# Fixed-noise thermal response on the compensated path

Written 2026-10-12, from batch baseline \(\texttt{b17d894d}\). The complete [entry](../ENTRY.md) was reread. This note continues the actual path in [intermediate-compensation.md](intermediate-compensation.md). Every observation below retains a fixed independent Gaussian noise level \(\varepsilon>0\).

The native thermal Fisher lower bound survives as a lower bound on information **lost** by the noisy collective record:

\[
\boxed{
\inf_{k\in\mathbb R}
E_{t,\theta}\operatorname{Var}(E_B-kX_N^2\mid X_N+\varepsilon G)
\ge c_{\varepsilon,f,M}N^3,
\qquad tq_N\le M.
}
\tag{1}
\]

This holds on the actual compensated path without a Gaussian-limit assumption. Conditioning on the record adds an antiferromagnetic rank-one term, but the native parity proof needs only bounded conditional fields and remains valid.

There is nevertheless compulsory visible cooling response. The variance constraint forces the projected thermal score to have a nonzero quadratic component. On a hypothetical Gaussianizing branch, its accumulated profile is explicitly quadratic, with a controlled quartic correction. The net observable score is the difference of the magnetic and thermal projections; no positive lower bound for that residual is obtained without a collective fourth-response input.

The fixed-noise laws themselves admit a quantitative comparison. If two variance-one positive-source Lee–Yang laws have deficits \(D_P,D_Q\), then

\[
\boxed{
D_{\mathrm{KL}}(P_\varepsilon\Vert Q_\varepsilon)
=\frac{(D_P-D_Q)^2}{48(1+\varepsilon^2)^4}
+O_\varepsilon((D_P+D_Q)^3).
}
\tag{2}
\]

The reverse direction has the same formula. This is a global distance formulation of the inherited scalar Lee–Yang/Hermite calibration, proved below with its denominator and tail control. Applied at two bounded compensated times, it gives endpoint record entropy \(O_{\varepsilon,T}(D_{N,0}^2)\). It does not imply a small instantaneous parameter Fisher information.

## Record and native score

Keep one fixed nonzero \(f\ge0\) in \(C_c^\infty(\mathbb R^3)\), all sufficiently large real \(N\), and the original critical free state \(\mu\). As in the preceding note, write

\[
w_x=f(x/N),\quad S_N=\sum_xw_x\sigma_x,\quad
V_N=\mu S_N^2,\quad X_N=S_N/\sqrt{V_N},\quad
a_x=w_x/\sqrt{V_N},\quad q_N=\sum_xa_x^2.
\]

The source region is contained in \(B_N\), and

\[
E_B=\beta_c\sum_{e:\,e\cap B_N\ne\varnothing}\sigma_e,\qquad
dP_{t,\theta}\propto e^{tX_N^2/2-\theta E_B}\,d\mu.
\tag{3}
\]

Along the actual compensation \(\theta=\theta_N(t)\), \(E_tX_N^2=1\) and \(D_t=3-E_tX_N^4\). Put

\[
A=X_N^2/2,\quad
a=\operatorname{Var}_t(A),\quad
c=\operatorname{Cov}_t(A,E_B),\quad
R=\operatorname{Var}_t(E_B)-c^2/a.
\tag{4}
\]

Then \(\theta'=a/c\). With an independent \(G\sim N(0,1)\), observe

\[
Z=X_N+\varepsilon G,\qquad v=1+\varepsilon^2.
\tag{5}
\]

Let \(p_t\) be its density. Its exact parameter score is

\[
u_t(z)=\partial_t\log p_t(z)
=\frac12E_t[X_N^2-1\mid Z=z]-\theta'(t)b_t(z),
\]

\[
b_t(z)=E_t[E_B\mid Z=z]-E_tE_B,\qquad
I_\varepsilon(t)=E_tu_t(Z)^2.
\tag{6}
\]

These are derivatives in the deformation parameter, not derivatives in the observation coordinate. The full-spin Fisher information is \(\theta'^2R\).

An exact scalar readout does not automatically represent only collective information: at a fixed finite support, weights without a nontrivial signed integer relation make the spin configuration recoverable from \(X_N\) itself. The fixed \(\varepsilon\) in (5) is part of the observation throughout; no shrinking-noise conclusion is asserted.

## Extensive information remains hidden after noise

The [native parity argument](intermediate-compensation.md#native-residual-energy-variance) extends to the posterior law given \(Z=z\). At fixed \(N\), that law is exactly

\[
dP_{t,\theta}(\sigma\mid Z=z)
\propto
\exp\left\{
\frac{t-\varepsilon^{-2}}2X_N^2
+\frac z{\varepsilon^2}X_N-\theta E_B
\right\}d\mu.
\tag{7}
\]

Its collective coefficient \(\lambda=t-\varepsilon^{-2}\) may be negative. No GKS, GHS, or zero-field inequality is used in this posterior argument.

Pack \(c_fN^3\) separated two-site cells into a positive plateau of \(f\), with a positive fraction nearest-neighbor edges and another positive fraction distance-two nonedges. No native edge joins distinct cells. On \(|z|\le K\), each pair conditional probability is bounded below by a uniform \(\delta_{\varepsilon,f,M,K}>0\): the native field is bounded by \(6\beta_c\), the collective field by \(C_f|\lambda|q_N\), and the observation field by \(K\varepsilon^{-2}a_{\max}\). For large \(N\), \(q_N\le1\), so

\[
|\lambda|q_N\le M+\varepsilon^{-2},\qquad a_{\max}\le1.
\tag{8}
\]

For each pair \(e=(u,v)\), its inverse conditional parity score \(T_e^{\,z}\) extracts the coefficient of \(\sigma_u\sigma_v\) in a quadratic polynomial, exactly as before. The same off-diagonal Gram estimate now has \(\lambda^2\) in place of \(t^2\):

\[
|E(T_e^{\,z}T_j^{\,z}\mid Z=z)|
\le\delta^{-1}\lambda^2a_ua_v(a_p+a_r)^2,
\qquad j=(p,r).
\tag{9}
\]

Since \(\sum_j(a_p+a_r)^2\le2q_N\), its Gram operator norm is uniformly bounded using (8). For \(F=E_B-kX_N^2\), the extracted coefficients remain \(\beta_c-2ka_ua_v\) on edge cells and \(-2ka_ua_v\) on nonedge cells. The plateau bounds imply that, for every \(k\), one of those two families has coefficients uniformly separated from zero. The same coefficient-vector Cauchy–Schwarz argument therefore proves

\[
\inf_k\operatorname{Var}_{t,\theta}(E_B-kX_N^2\mid Z=z)
\ge c_{\varepsilon,f,M,K}N^3
\quad (|z|\le K).
\tag{10}
\]

Take \(K=\sqrt{2v}\). The variance constraint gives \(E_tZ^2=v\), so the event in (10) has probability at least \(1/2\). Integration proves (1).

For the actual thermal regression coefficient \(k=c/(2a)\), conditional variance is unchanged by centering and by reversing the sign. Thus

\[
\boxed{
\theta'(t)^2R-I_\varepsilon(t)
\ge c_{\varepsilon,f,M}N^3\theta'(t)^2.
}
\tag{11}
\]

Equivalently, in the \(\theta\) parameter the lost Fisher information is at least \(cN^3\). This proves a positive hidden component, not a fixed fraction of all thermal information: \(R/N^3\) is not bounded above here.

### Direct visibility of the parity witness

There is also an explicit contraction estimate for the unconditioned native parity insertion

\[
T_e=\frac{\sigma_u\sigma_v}
{4p_e(\sigma_u,\sigma_v\mid\sigma_{e^c})},
\qquad p_e\ge\delta_{f,M}>0.
\]

It satisfies

\[
\boxed{
\|E_t[T_e\mid Z]\|_2
\le\frac{a_ua_v}{\sqrt{\delta_{f,M}}\varepsilon^2}.
}
\tag{12}
\]

To prove this, reveal the pair exterior and split \(\varepsilon G\) into two independent noises of variance \(\nu^2=\varepsilon^2/2\). Observe each pair contribution separately, \(W_1=a_u\sigma_u+\nu G_1\), \(W_2=a_v\sigma_v+\nu G_2\). The original \(Z\) is a function of this richer record, so its projection norm is no larger. Define

\[
m_a(x)=\tfrac12[\phi_{\nu^2}(x-a)+\phi_{\nu^2}(x+a)],
\qquad
n_a(x)=\tfrac12[\phi_{\nu^2}(x-a)-\phi_{\nu^2}(x+a)].
\]

The conditional joint density is at least \(4\delta m_{a_u}m_{a_v}\), while its \(T_e\)-weighted numerator is \(n_{a_u}n_{a_v}\). Hence its projected norm squared is at most

\[
\frac1{4\delta}J(a_u,\nu)J(a_v,\nu),\qquad
J(a,\nu)=\int\frac{n_a^2}{m_a}
\le\min\{1,a^2/\nu^2\}.
\tag{13}
\]

For the second bound use \((u-v)\log(u/v)\ge2(u-v)^2/(u+v)\) and the sum of the two Gaussian relative entropies. Equation (12) follows.

One can balance the edge and nonedge cells with bounded coefficients \(\alpha_e\) so that

\[
H=\sum_e\alpha_eT_e,\qquad
\sum_e\alpha_ea_ua_v=0,\qquad
\operatorname{Cov}(H,X_N^2)=0,\qquad
\operatorname{Cov}(H,E_B)\asymp_f N^3.
\tag{14}
\]

For example take coefficient one on edges and minus the ratio of the two sums of \(a_ua_v\) on nonedges. Both sums are comparable by the plateau bounds. The native Gram bound gives \(\operatorname{Var}(H)\le C_fN^3\), whereas (12) gives

\[
\|E_t[H\mid Z]\|_2\le C_{\varepsilon,f,M}q_N\longrightarrow0.
\tag{15}
\]

Thus the same native witnesses certifying extensive energy variance become invisible to this fixed-noise scalar record. The inverse conditional-density extraction method is inherited from [metric-source-projection.md, MP25–MP26](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/metric-source-projection.md); its noisy projection and the posterior use above are the additional deductions.

## Global scalar likelihood calibration

For this section let \(X\) be any variance-one symmetric positive-source Lee–Yang variable, with \(D=3-EX^4\). Set

\[
s=v^{-1},\qquad \eta=1-s,\qquad
Y=\frac{X+\varepsilon G}{\sqrt v}
=\sqrt sX+\sqrt\eta G,\qquad
r_s=\frac{d\mathcal L(Y)}{d\gamma},
\tag{16}
\]

where \(\gamma\) is standard Gaussian. The probabilists' Hermite polynomial is \(H_4(y)=y^4-6y^2+3\).

The local \(H_4/H_6\) likelihood expansion, its scalar posterior interpretation, and spatial Fisher asymptotics were already proved in [scalar-lee-yang-posterior-calibration.md, Sections 2–3](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/scalar-lee-yang-posterior-calibration.md). The following proof records the global \(L^2\) and entropy formulation needed here, without claiming a new Edgeworth mechanism.

### Complex bound

The inherited canonical product has the normalization

\[
M(z)=Ee^{zX}
=e^{gz^2/2}\prod_j(1+p_jz^2/2),\qquad
g+\sum_jp_j=1,\qquad
3\sum_jp_j^2=D.
\tag{17}
\]

Write \(F(z)=e^{-z^2/2}M(z)\). For \(z=x+iy\),
\(|M(z)|\le M(x)\le e^{x^2/2}\), so

\[
|F(z)|\le e^{y^2/2}.
\tag{18}
\]

On \(D|z|^4\le3\), one has \(p_{\max}|z|^2/2\le1/2\), and the logarithm continuous from zero obeys

\[
|\log F(z)|\le D|z|^4/12\le1/4,\qquad
\left|\log F(z)+Dz^4/24\right|
\le\frac{D^{3/2}|z|^6}{36\sqrt3}.
\tag{19}
\]

These follow by summing the logarithmic remainder after its linear or quadratic term, using \(\sum p_j^3\le(D/3)^{3/2}\). Exponentiation controls the extra quadratic remainder. On the complementary set, (18) and \(D|z|^4>3\) absorb the constant and quartic terms. In particular the following convenient global bounds hold:

\[
\boxed{
|F(z)-1|\le\frac23D|z|^4e^{y^2/2},\qquad
|F(z)-1+Dz^4/24|
\le D^{3/2}|z|^6e^{y^2/2}.
}
\tag{20}
\]

For the second estimate, inside the small disk the two constants are at most \(1/(36\sqrt3)+e^{1/4}\sqrt3/288<1\); outside they are at most \(2/(3\sqrt3)+1/(24\sqrt3)<1\). Thus no uncontrolled complex tail is used.

### Fock norm and fourth Hermite coefficient

The density ratio belongs to \(L^2(\gamma)\) before using its Hermite expansion. In fact the sub-Gaussian kernel calculation gives

\[
0<r_s(y)\le\eta^{-1/2}.
\tag{21}
\]

For example, in the unstandardized variable complete the square as
\(\phi_{\varepsilon^2}(z-X)
=e^{-hz+\varepsilon^2h^2/2}e^{hX}
\phi_{\varepsilon^2}(z-\varepsilon^2h-X)\),
bound the last density by its maximum, use \(M(h)\le e^{h^2/2}\), and take \(h=z/v\).

Put \(c_m=EH_m(X)\). The Gaussian generating identity gives \(EH_m(Y)=s^{m/2}c_m\). Parseval and complex Gaussian monomial orthogonality therefore yield

\[
\chi^2(\mathcal L(Y)\Vert\gamma)
=\sum_{m\ge1}\frac{s^mc_m^2}{m!}
=\frac1\pi\int_{\mathbb C}
|F(\sqrt s\,z)-1|^2e^{-|z|^2}\,d^2z.
\tag{22}
\]

The complex integral identity can first be proved on circles by Parseval and then integrated radially using Tonelli. Equation (21) independently justifies the density-side expansion, so (22) is not circular.

The global bounds (20) are square-integrable in (22): the imaginary Gaussian exponent retains the positive coefficient \(1-s=\eta\). They give

\[
\frac{D^2}{24v^4}
\le\chi^2(\mathcal L(Y)\Vert\gamma)
\le C_\varepsilon D^2,\qquad
C_\varepsilon=\frac{32}{3}\frac{\sqrt v}{\varepsilon^9}.
\tag{23}
\]

For the upper constant, expand \((x^2+y^2)^4\); the integral is at most \(24\eta^{-9/2}\), and multiply by \(4s^4/9\). The lower bound is the single fourth-Hermite term, since \(c_4=-D\).

The second bound in (20) gives the stronger global expansion

\[
\boxed{
r_s(y)=1-\frac{D}{24v^2}H_4(y)+\mathcal R_s(y),
\qquad
\|\mathcal R_s\|_{L^2(\gamma)}
\le A_\varepsilon D^{3/2}.
}
\tag{24}
\]

One may take \(A_\varepsilon^2=720s^6\eta^{-13/2}\). The remainder is exactly orthogonal to \(H_4\), because its fourth coefficient has already been subtracted. Consequently

\[
\chi^2(\mathcal L(Y)\Vert\gamma)
=\frac{D^2}{24v^4}+O_\varepsilon(D^3).
\tag{25}
\]

Equivalently, dominated convergence in (22), using the first bound in (20), identifies \((r_s-1)/D\to-H_4/(24v^2)\) strongly in \(L^2(\gamma)\). This explicitly controls the full Hermite tail.

### Polynomial control and entropy

The exact complex-Gaussian reconstruction

\[
r_s(y)=E_{G_1}F(\sqrt s(y+iG_1))
\tag{26}
\]

follows by a one-dimensional Gaussian integral, with absolute Fubini justified by (18). Applying (20) inside (26) gives global polynomial bounds

\[
|r_s(y)-1|\le C_\varepsilon D(1+|y|^4),\qquad
|\mathcal R_s(y)|\le C_\varepsilon D^{3/2}(1+|y|^6).
\tag{27}
\]

For example the first bound can retain the exact polynomial
\(\frac23Ds^2\eta^{-1/2}
[y^4+2y^2/\eta+3/\eta^2]\).
Thus the remainders are controlled in every Gaussian-weighted \(L^p\) norm needed below.

Jensen in the Gaussian mixture also gives

\[
r_s(y)\ge
\eta^{-1/2}\exp\!\left[-\frac{s(1+y^2)}{2\eta}\right],
\qquad
|\log r_s(y)|\le C_\varepsilon(1+y^2).
\tag{28}
\]

This is the required control near a small likelihood denominator.

For two laws, write \(r_P=1+h\), \(r_Q=1+k\), in the common standardized record. Both ratios satisfy (21), (27), and (28). Taylor expansion on \(|h|,|k|\le1/2\), followed by the same bounds on the complement, yields the global integrated estimate

\[
D_{\mathrm{KL}}(P_\varepsilon\Vert Q_\varepsilon)
=\frac12\int(h-k)^2\,d\gamma
+O_\varepsilon((D_P+D_Q)^3).
\tag{29}
\]

Here are the tail details. The forward entropy remainder
\((1+h)\log(1+h)-h-h^2/2\)
is bounded by \(C_\varepsilon|h|^3\), including \(h\downarrow-1\). For the logarithm of \(1+k\), its remainder after \(k-k^2/2\) is bounded by \(C_\varepsilon(1+y^2)|k|^3\): on \(|k|\ge1/2\), use (28), and on the complement use the ordinary Taylor bound. The extra product term is bounded by \(C|h||k|^2\). Equations (27) and Gaussian polynomial integrability make their integrals \(O_\varepsilon((D_P+D_Q)^3)\).

In (24) the two remainders are both orthogonal to \(H_4\), so

\[
\int(h-k)^2\,d\gamma
=\frac{(D_P-D_Q)^2}{24v^4}
+O_\varepsilon((D_P+D_Q)^3).
\tag{30}
\]

Equations (29)–(30) prove (2), including the reverse direction. They also give a uniform upper bound \(C_\varepsilon(D_P+D_Q)^2\). Taking \(Q\) Gaussian proves, with all denominators paid,

\[
D_{\mathrm{KL}}(P_\varepsilon\Vert N(0,v)),
\ D_{\mathrm{KL}}(N(0,v)\Vert P_\varepsilon)
=\frac{D^2}{48v^4}+O_\varepsilon(D^3).
\tag{31}
\]

Thus the factor \(1/2\) relative to (25) follows from actual remainder control, not from \(\chi^2\) smallness alone. Similarly, for \(H^2(P,Q)=\int(\sqrt{dP}-\sqrt{dQ})^2\),

\[
H^2(P_\varepsilon,N(0,v))
=\frac{D^2}{96v^4}+O_\varepsilon(D^3),\qquad
\|P_\varepsilon-N(0,v)\|_{\mathrm{TV}}
=\frac{D}{48v^2}E|H_4(G)|+O_\varepsilon(D^{3/2}).
\tag{32}
\]

## Actual bounded-time record comparison

The adopted polynomial transfer gives, at every admissible time,

\[
D_{N,t}\le\sqrt3(1+t)^4D_{N,0}.
\tag{33}
\]

On every fixed interval \(0\le t\le T\), all times are admissible for all sufficiently large real \(N\). If a hypothetical original branch has \(D_{N,0}\to0\), equations (2) and (33) imply, uniformly over \(s,t\in[0,T]\),

\[
\boxed{
D_{\mathrm{KL}}(P_{N,t}^{\,Z}\Vert P_{N,s}^{\,Z})
=\frac{(D_{N,t}-D_{N,s})^2}{48v^4}
+O_{\varepsilon,T}(D_{N,0}^3).
}
\tag{34}
\]

Both directions are \(O_{\varepsilon,T}(D_{N,0}^2)\), and the record total variation is \(O_{\varepsilon,T}(D_{N,0})\). The same upper bounds with the explicit factor from (33) apply on growing admissible horizons whenever \((1+T_N)^4D_{N,0}\to0\); the fixed-\(T\) notation in (34) is not used to conceal uniformity on arbitrary growing times.

This conclusion concerns endpoints of the noisy record law. It does not bound its parameter Fisher \(I_\varepsilon(t)\) from above and does not permit differentiating the error in (34) with respect to time.

## Visible cooling and the residual fourth response

The cooling component in (6) has a forced quadratic projection. Since \(E_t[X_N^2]=1\),

\[
\theta'\operatorname{Cov}_t(b_t(Z),Z^2)
=\theta'\operatorname{Cov}_t(E_B,X_N^2)
=1-D_t/2.
\]

Also \(\operatorname{Var}_t(Z^2)=2v^2-D_t\). Therefore

\[
\boxed{
\theta'^2E_tb_t(Z)^2
\ge\frac{(1-D_t/2)^2}{2v^2-D_t}.
}
\tag{35}
\]

Along a Gaussianizing branch and any fixed \(T\), its projected thermal Fisher length obeys

\[
\int_0^T\theta'(t)\sqrt{E_tb_t(Z)^2}\,dt
\ge\frac{T}{\sqrt2\,v}-C_{\varepsilon,T}D_{N,0}.
\tag{36}
\]

This visible component must cancel the magnetic component in the net record response; it is consistent with (34).

There is a direct certificate for a residual response that would remain visible. The variance constraint gives \(E_tu_t(Z)=0\) and \(\operatorname{Cov}_t(u_t(Z),Z^2)=0\), while

\[
D_t'=-\operatorname{Cov}_t(u_t(Z),Z^4).
\]

Projecting the quartic observable off constants and the quadratic yields

\[
\boxed{
I_\varepsilon(t)\ge\frac{(D_t')^2}{J_t},\qquad
J_t=\operatorname{Var}_t(Z^4)
-\frac{\operatorname{Cov}_t(Z^4,Z^2)^2}
{\operatorname{Var}_t(Z^2)}.
}
\tag{37}
\]

The Gaussian noise makes \(J_t>0\). With \(\kappa_j=\kappa_j(X_N)\), moment expansion gives

\[
J_t=
24v^4-72v^2D_t+34D_t^2+16v\kappa_6+\kappa_8
-\frac{(\kappa_6-8vD_t)^2}{2v^2-D_t}.
\tag{38}
\]

The Lee–Yang product bounds \(\kappa_6=O(D_t^{3/2})\), \(\kappa_8=O(D_t^2)\), so \(J_t=24v^4+O_\varepsilon(D_t)\). Universally \(J_t\le E_tZ^8\le105v^4\), by the coefficientwise Gaussian moment bound. Thus

\[
\int_s^t\sqrt{I_\varepsilon(u)}\,du
\ge\frac{|D_t-D_s|}{\sqrt{105}\,v^2}.
\tag{39}
\]

In the thermal coordinate the relevant native residual is exactly

\[
\Gamma_\theta=\frac{dD}{d\theta}
=\operatorname{Cov}(X_N^4,E_B)
-\frac ca\operatorname{Cov}(X_N^4,A).
\tag{40}
\]

Equation (37) then reads \(I_{\varepsilon,\theta}\ge\Gamma_\theta^2/J_\theta\). A collective lower bound on \(\Gamma_\theta\), or on its integrated effect, would supply visible residual information. Neither (1) nor the microscopic parity coefficient extraction supplies such a bound.

## Integrated native thermal profile

There is more information than endpoint closeness alone. Put \(e=\varepsilon^2\), \(y=z/\sqrt v\), and

\[
C_\varepsilon(z)=
\frac{e}{6v^3}H_4(y)
+\frac{e(e+2)}{4v^3}H_2(y).
\tag{41}
\]

For any fixed \(T,R_0<\infty\), uniformly over \(0\le s\le t\le T\), \(|z|\le R_0\), on a branch \(D_{N,0}\to0\),

\[
\boxed{
\begin{aligned}
\int_s^t\theta'(u)b_u(z)\,du
={}&\frac{t-s}{2v}H_2(y)
+\frac{D_t-D_s}{24v^2}H_4(y)\\
&-C_\varepsilon(z)\int_s^tD_u\,du
+O_{\varepsilon,R_0,T}(D_{N,0}^{3/2}).
\end{aligned}
}
\tag{42}
\]

In particular the accumulated native cooling score approaches
\((t-s)(z^2-v)/(2v^2)\), with error \(O_{\varepsilon,R_0,T}(D_{N,0})\).

Here is a derivation that does not differentiate a time-asymptotic error. Gaussian convolution gives the exact identity

\[
E_t[X_N^2\mid Z=z]
=z^2+e+2ez\,\frac{p_t'(z)}{p_t(z)}
+e^2\frac{p_t''(z)}{p_t(z)}.
\tag{43}
\]

The scalar expansion (24) holds also in every fixed compact \(C^k\) norm. One way to see this directly is to use (26) and Cauchy's integral formula on a fixed complex circle for the remainder in (20); its imaginary Gaussian domination remains integrable. Therefore, after dividing by the positive compact Gaussian density,

\[
\frac{p_t(z)}{\phi_v(z)}
=1-\frac{D_t}{24v^2}H_4(y)+O_{\varepsilon,R_0}(D_t^{3/2})
\quad\text{in compact }C^2.
\tag{44}
\]

Inserting (44) into (43) gives

\[
\frac12E_t[X_N^2-1\mid Z=z]
=\frac{H_2(y)}{2v}
-D_tC_\varepsilon(z)
+O_{\varepsilon,R_0}(D_t^{3/2}).
\tag{45}
\]

For example the derivative of \(-H_4(y)/(24v^2)\) is \(-H_3(y)/(6v^{5/2})\), and its second derivative is \(-H_2(y)/(2v^3)\); these give the two coefficients in (41).

Finally integrate the exact score identity (6) and subtract only the endpoint logarithms:

\[
\log\frac{p_t(z)}{p_s(z)}
=-\frac{D_t-D_s}{24v^2}H_4(y)
+O_{\varepsilon,R_0}(D_t^{3/2}+D_s^{3/2}).
\tag{46}
\]

Use (33) to control the time integral of the remainders in (45). This proves (42). The profile is a time-integrated statement; it does not imply that the instantaneous residual \(u_t\) vanishes in \(L^2(p_t)\).

## Scope and provenance

The fixed-noise scalar Hermite mechanism and spatial Fisher asymptotic are inherited from the original-unit [scalar Lee–Yang calibration](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/scalar-lee-yang-posterior-calibration.md), whose product and local-density Sections 2–3 were read. The global Fock calculation, polynomial likelihood control and pair entropy formulation above record the estimates required for this actual-path application.

The predecessor [thermal-noisy-record.md](../../critical-3d-ising-conformal-limit-2/msg/thermal-noisy-record.md) was read through its statement and complete proof. It already establishes invisibility of appropriately normalized bare-energy vectors in a complete weak bulk Gaussian record on a hypothetical strict-power Gaussian branch. Its hypotheses, normalization and observation differ from the present compensated rank-one path. That result is not re-proved or claimed here.

The native contribution of this note is the unconditional extensive posterior residual (1), explicit noisy contraction of the actual parity witnesses, and the projected cooling identities and integrated profile on the actual compensated law. Together they distinguish a compulsory quadratic thermal cancellation from the still-uncontrolled collective residual. No microscopic information lower bound is promoted to a continuum-visible lower bound. The original non-Gaussian amplitude and the complete conformal-limit target remain unresolved.
