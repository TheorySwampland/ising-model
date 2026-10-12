# Native energy variance and local fourth-response curvature

Written 2026-10-12 from batch baseline `464bf526`. The complete [entry](../ENTRY.md) was reread. This completes the interrupted development checkpoint. The two deductions below are author proofs using the already adopted marked-edge matrix and finite-clock positivity inputs; they have not received a separate independent review.

On the positive classical-amplitude alternative \(A_c>0\), the actual native energy satisfies

\[
\boxed{\operatorname{Var}_\mu(E_B)
\le C N^3\sqrt{1+\mathcal A_N^{\rm env}}
\le C\left[N^3+N^4(D_N^{\rm env})^{1/4}\right]
=o(N^4).}
\tag{1}
\]

Here the envelope source and its critical normalizer are fixed below, and \(\mathcal A_N^{\rm env}\) is its actual native thermal response. This proves that every fixed local cooling \(\theta=t/N^2\) is invisible in both relative-entropy directions and total variation on the full infinite spin configuration. The proof pays the required negative exponential moments explicitly. It does not extend (1) to the larger, actual variance-crossover scale \(\theta_N^*\).

There is also a one-sided bound for the local even insertion of [low-frequency-energy.md](low-frequency-energy.md). With that note's exact fourth-regression numerator,

\[
\boxed{(4\mathcal K_T-\mathcal B_T-\rho C_T)_+
\le\left(\frac{C_f}{N}+C_\varepsilon D_{N,0}\right)C_T}
\tag{2}
\]

uniformly through \(\theta_N^*\), for every fixed observation noise \(\varepsilon>0\). This makes the positive fourth response negligible relative to the quadratic response. It neither bounds the negative part nor proves a positive shape-response floor. The original non-Gaussian conformal-limit target remains unresolved.

## Actual energy and inherited input

Keep \(\mu=\mu_{\beta_c}^{\mathrm f}\), the original fixed smooth nonnegative source \(f\), its containing buffered cube \(B_N\), and all sufficiently large real \(N\). Write

\[
F_B=\{e=\{u,v\}:u\sim v,\ e\cap B_N\ne\varnothing\},
\qquad E_B=\beta_c\sum_{e\in F_B}\sigma_e,
\qquad \sigma_{\{u,v\}}=\sigma_u\sigma_v,
\]

\[
\frac{dQ_\theta}{d\mu}
=\frac{e^{-\theta E_B}}{\mu e^{-\theta E_B}},
\qquad 0\le\theta\le1.
\tag{3}
\]

Every edge meeting the cube is retained, including edges crossing its boundary. At each fixed \(N\), (3) is a bounded local tilt of the prescribed infinite state. Its native couplings are \((1-\theta)\beta_c\) on \(F_B\) and \(\beta_c\) elsewhere. All remain nonnegative.

Choose one fixed \(g\in C_c^\infty(\mathbb R^3)\), nonnegative and bounded below by a positive constant on a cube containing every endpoint of \(F_B\) after division by \(N\). Define the additional envelope probe using its original critical variance:

\[
V_N^{\rm env}=\mu\left(\sum_ug(u/N)\sigma_u\right)^2,
\qquad c_u=\frac{g(u/N)}{\sqrt{V_N^{\rm env}}},
\qquad X_N^{\rm env}=\sum_uc_u\sigma_u,
\]

\[
D_N^{\rm env}=3-\mu(X_N^{\rm env})^4,
\qquad
\mathcal A_N^{\rm env}
=\operatorname{Cov}_\mu((X_N^{\rm env})^2,E_B).
\tag{4}
\]

The original probe \(X_N\) and its normalizer are unchanged. Neither probe is renormalized under cooling. Using the original probe's critical variance also for the envelope would only change fixed constants; (4) makes the envelope variance exactly one at \(\theta=0\).

On \(A_c>0\), the adopted [classical field theorem](classical-field-limit.md) and [Coulomb-endpoint native thermal estimate](collective-shape-response.md#native-thermal-scale-at-the-coulomb-endpoint) give

\[
G(x):=\mu\sigma_0\sigma_x\asymp(1+|x|)^{-1},
\qquad V_N^{\rm env}\asymp N^5,
\qquad D_N^{\rm env}\longrightarrow0,
\]

\[
0\le\mathcal A_N^{\rm env}
\le C N^2\sqrt{D_N^{\rm env}}=o(N^2).
\tag{5}
\]

For the last inequality, apply that note's original native-component mass estimate and attenuation inequality to this envelope and the same edge set \(F_B\), then differentiate at zero. The perturbation set need only lie in a fixed macroscopic cube. It need not surround the envelope's entire support. The exact original and cooled source partition functions in the inherited attenuation comparison are retained.

The other substantial inherited input is the [DSS marked-pair matrix theorem](native-scale-comparison.md#finite-record-theorem): for each fixed pair \(a,b\), the matrix

\[
Q^e_{uv}=-\kappa_4(\sigma_u,\sigma_v,\sigma_a,\sigma_b)
\tag{6}
\]

is positive semidefinite on every finite list of sites. This is the adopted matrix statement, not a promotion of entrywise GKS to matrix order. Its free-volume passage is already recorded in the cited note. The proof below uses (6) only at the original critical law.

## Marked-edge dispersion

Fix \(e=\{a,b\}\in F_B\). Since \(a\sim b\), GKS gives, with \(\tau=\tanh\beta_c>0\),

\[
G(a-b)\ge\tau,
\qquad
G(u-a)\ge G(u-b)G(a-b),
\qquad
G(u-b)\ge G(u-a)G(a-b).
\tag{7}
\]

All correlations here are positive. Put

\[
H_u=\sqrt{G(u-a)G(u-b)},
\qquad r_u=\sqrt{G(u-a)/G(u-b)}.
\]

Then

\[
\sqrt\tau\le r_u\le\tau^{-1/2},
\qquad H_u\asymp(1+|u-a|)^{-1},
\qquad Q^e_{uu}=2H_u^2.
\tag{8}
\]

On the finite union of the envelope support and the energy endpoints, (6) therefore has unit Gram vectors \(v_u\) satisfying

\[
Q^e_{uv}=2H_uH_v\langle v_u,v_v\rangle.
\]

The fourth-cumulant identity now gives the exact decomposition

\[
\begin{aligned}
\operatorname{Cov}_\mu(\sigma_e,\sigma_u\sigma_v)
&=G(u-a)G(v-b)+G(u-b)G(v-a)-Q^e_{uv}\\
&=H_uH_v\left[
\|v_u-v_v\|^2+\frac{(r_u-r_v)^2}{r_ur_v}\right].
\end{aligned}
\tag{9}
\]

Thus, for \(z_u=(v_u,r_u)\) in the direct-sum real Hilbert space, (8) implies

\[
c H_uH_v\|z_u-z_v\|^2
\le\operatorname{Cov}_\mu(\sigma_e,\sigma_u\sigma_v)
\le C H_uH_v\|z_u-z_v\|^2.
\tag{10}
\]

The constants are independent of \(e,N,u,v\). The scalar ratio in (9) is essential; no regularity estimate for a discrete derivative of \(G\) has been assumed.

Set

\[
w_u=c_uH_u,\qquad W_e=\sum_uw_u,
\qquad \bar z_e=W_e^{-1}\sum_uw_uz_u,
\qquad A_e=\operatorname{Cov}_\mu((X_N^{\rm env})^2,\sigma_e).
\]

There are order \(N^3\) envelope sites with \(c_u\ge cN^{-5/2}\), all within distance \(CN\) of \(a\). Hence

\[
W_e\ge cN^{-1/2}.
\tag{11}
\]

Contracting (10) with the nonnegative coefficients \(c_uc_v\), and using the Hilbert-space barycenter identity, proves

\[
A_e\ge c\sum_{u,v}w_uw_v\|z_u-z_v\|^2
=2cW_e\sum_uw_u\|z_u-\bar z_e\|^2.
\tag{12}
\]

This is the positive dispersion controlled by the actual source response.

## Near–far energy estimate

Fix \(R\ge1\). Call \(f=\{u,v\}\in F_B\) far from \(e\) when both endpoints have distance greater than \(R\) from \(a\). For those edges, \(H_u,H_v\le C/R\). The squared triangle inequality in (10) and the degree-six bound give

\[
\begin{aligned}
\sum_{f\text{ far}}\operatorname{Cov}_\mu(\sigma_e,\sigma_f)
&\le\frac CR\sum_{u\in V(F_B)}H_u\|z_u-\bar z_e\|^2\\
&\le\frac{CN^{5/2}}R
\sum_uw_u\|z_u-\bar z_e\|^2\\
&\le\frac{CN^{5/2}}{RW_e}A_e
\le\frac{CN^3}{R}A_e.
\end{aligned}
\tag{13}
\]

The second step uses \(c_u\ge cN^{-5/2}\) at every energy endpoint. This is why the envelope covers the full boundary shell.

For a near edge, the ordinary Lebowitz bound and (5) give

\[
0\le\operatorname{Cov}_\mu(\sigma_e,\sigma_f)
\le G(a-u)G(b-v)+G(a-v)G(b-u)
\le\frac C{(1+\operatorname{dist}(a,f))^2}.
\]

Three-dimensional shell counting therefore gives

\[
\sum_{f\text{ near}}\operatorname{Cov}_\mu(\sigma_e,\sigma_f)
\le CR.
\tag{14}
\]

This includes edges sharing a vertex and the edge \(e\) itself. Combining (13)–(14), summing over the marked edge, and using \(|F_B|\le CN^3\) and \(\mathcal A_N^{\rm env}=\beta_c\sum_eA_e\), proves

\[
\boxed{\operatorname{Var}_\mu(E_B)
\le C N^3\left[R+\frac{\mathcal A_N^{\rm env}}R\right],
\qquad R\ge1.}
\tag{15}
\]

The inequality remains true if \(R\) exceeds the box diameter, when the far sum is empty. Taking \(R=\sqrt{1+\mathcal A_N^{\rm env}}\), which is \(o(N)\) by (5), gives (1). In particular, the actual centered energy obeys

\[
Y_N:=\frac{E_B-\mu E_B}{N^2}\longrightarrow0
\quad\text{in }L^2(\mu),
\qquad
\epsilon_N:=\mu Y_N^2
\le C\left[N^{-1}+(D_N^{\rm env})^{1/4}\right].
\tag{16}
\]

No assertion about a generic even observable or a postulated continuum mass operator enters this estimate.

## Full-spin cooling entropy

The critical estimate (16) alone would not control finite exponential tilts. The additional negative exponential bound follows from the entire actual cooling path.

For \(0\le\theta\le1\), GKS gives \(0\le G_\theta(u,v)\le G(u-v)\). Applying Lebowitz in \(Q_\theta\), then using this entrywise order, gives

\[
\begin{aligned}
\operatorname{Var}_{Q_\theta}(E_B)
&\le\beta_c^2\sum_{e=\{a,b\},\,f=\{u,v\}\in F_B}
\left[G(a-u)G(b-v)+G(a-v)G(b-u)\right]\\
&\le CN^4.
\end{aligned}
\tag{17}
\]

The last step is the same shell sum as (14), now through distance \(CN\), for each of order \(N^3\) marked edges. No monotonicity of energy variance is claimed.

Let

\[
\ell_N(s)=\log\mu e^{-sY_N},\qquad 0\le s\le N^2.
\]

The tilted law is exactly \(Q_{s/N^2}\), since the centering constant cancels in its normalizer. Thus

\[
\ell_N(0)=\ell_N'(0)=0,
\qquad
\ell_N''(s)=N^{-4}\operatorname{Var}_{Q_{s/N^2}}(E_B)\le C,
\]

\[
0\le\ell_N(s)\le Cs^2/2.
\tag{18}
\]

For \(t\ge0\) with \(2t\le N^2\), Cauchy–Schwarz and (18) give the required weighted first-moment bound:

\[
\mu\bigl[|Y_N|e^{-tY_N}\bigr]
\le\sqrt{\epsilon_N}\bigl(\mu e^{-2tY_N}\bigr)^{1/2}
\le\sqrt{\epsilon_N}e^{Ct^2}.
\tag{19}
\]

In particular the negative exponential density, and the energy weighted by that density, have the required uniform integrability on every fixed bounded \(t\)-interval. The nonnegative tail of \(Y_N\) needs only its original second moment.

Because \(\mu e^{-tY_N}\ge1\), the exact entropy identities yield

\[
\begin{aligned}
D_{\rm KL}(\mu\Vert Q_{t/N^2})&=\ell_N(t),\\
D_{\rm KL}(Q_{t/N^2}\Vert\mu)&=t\ell_N'(t)-\ell_N(t),\\
D_{\rm KL}(\mu\Vert Q_{t/N^2})
+D_{\rm KL}(Q_{t/N^2}\Vert\mu)
&=-tE_{Q_{t/N^2}}Y_N
\le t\sqrt{\epsilon_N}e^{Ct^2}.
\end{aligned}
\tag{20}
\]

Both entropies are nonnegative, so (20) controls them separately. The elementary estimate
\(|e^{-ty}-1|\le t|y|(1+e^{-ty})\) also gives

\[
\boxed{\|Q_{t/N^2}-\mu\|_{\rm TV}
\le t\sqrt{\epsilon_N}(1+e^{Ct^2}).}
\tag{21}
\]

Consequently both entropy directions and full-spin total variation tend to zero, uniformly for \(0\le t\le T\), for every fixed \(T<\infty\). These are probabilities on \(\{-1,1\}^{\mathbb Z^3}\), with their actual bounded local likelihood. They require no observation noise, field projection, or replacement by a native-component record.

There is a modest growing sufficient window. Put \(a_N=N^{-1}+(D_N^{\rm env})^{1/4}\). If \(t_N\to\infty\) and

\[
t_N^2=o(\log(1/a_N)),
\tag{22}
\]

then (20)–(21) still tend to zero at \(\theta=t_N/N^2\). Since \(a_N\ge N^{-1}\), the required \(2t_N\le N^2\) holds eventually. No defect rate is assumed.

At every fixed \(N\), all identities above may be differentiated directly in the infinite state because \(E_B\) is bounded and local. Alternatively, finite free boxes first give (17); their fixed-\(N,\theta\) limits give exactly (3). The scale limit is taken only afterward.

## Local fourth-response bound through the actual crossover

This deduction retains the original probe

\[
X=\frac{\sum_xf(x/N)\sigma_x}{\sqrt{V_N}},
\qquad V_N=\mu\left(\sum_xf(x/N)\sigma_x\right)^2,
\qquad D_{N,0}=3-\mu X^4.
\]

Let \(b(\theta)=E_\theta X^2\), and let \(\theta_N^*\) be the unique actual cooling parameter at which \(b=b_*\), for a fixed \(b_*\in(0,1)\), as in [renormalized-thermal-response.md](renormalized-thermal-response.md#actual-variance-clock). The inherited result \(\theta_N^*\to0\) places this interval inside the following fixed local coefficient regime for large \(N\).

Use the all-boundary insertion from [collective-composite-response.md](collective-composite-response.md). For \(\alpha=(y,i)\), where \(y\) runs over every endpoint of \(F_B\) and \(i\sim y\), put \(L_\alpha=\mathcal N(y)\setminus\{i\}\). The conditional influence and insertion have the exact forms

\[
M_\alpha=c_{\alpha,\varnothing}
+\sum_{\substack{P\subset L_\alpha\\|P|=2}}c_{\alpha,P}\sigma_P
+\sum_{\substack{C\subset L_\alpha\\|C|=4}}c_{\alpha,C}\sigma_C,
\qquad T_\theta=-\sum_\alpha M_\alpha.
\tag{23}
\]

For every \(0\le\theta\le\theta_0\), the already proved boundary-uniform coefficients obey

\[
0<c_{\alpha,C}\le1,
\qquad
r_{\alpha,P}:=-c_{\alpha,P}
-\sum_{C\supset P}c_{\alpha,C}E_\theta\sigma_{C\setminus P}
\ge d_*/2>0.
\tag{24}
\]

The upper coefficient bound follows also from the Fourier coefficient bound for \(0\le M_\alpha\le1\). Every boundary pattern of cooled and unchanged native bonds is included in (24). No bulk-only star replacement is made.

At a fixed \(\theta\), keep these coefficients fixed and use the genuinely normalized quadratic heating

\[
dQ_{\theta,t}
=\frac{e^{tX^2/2}}{E_\theta e^{tX^2/2}}\,dQ_\theta.
\tag{25}
\]

Abbreviate \(b=E_\theta X^2\), \(\Delta=3b^2-E_\theta X^4\), and define, exactly as in the preceding curvature note,

\[
A_P=\operatorname{Cov}_\theta(\sigma_P,X^2),
\qquad
C_P=\left.\frac d{ds}[-\kappa_{4,Q_\theta^{P,s}}(X)]\right|_{s=0},
\qquad
dQ_\theta^{P,s}=\frac{e^{s\sigma_P}}{E_\theta e^{s\sigma_P}}\,dQ_\theta,
\]

\[
W_C(t)=\sum_{\{P,Q\}\in\mathcal P_2(C)}
E_{\theta,t}\sigma_P\,E_{\theta,t}\sigma_Q
-E_{\theta,t}\sigma_C.
\tag{26}
\]

Here \(\mathcal P_2(C)\) has three pair partitions. GKS and the inherited fourth-only clock comparison give \(A_P,C_P,W_C'(0)\ge0\). The needed new local inequality is

\[
\boxed{W_C''(0)\le2bW_C'(0)
+2\sum_{\{P,Q\}\in\mathcal P_2(C)}A_PA_Q.}
\tag{27}
\]

### Finite-clock proof of the local inequality

Take two independent replicas \(\sigma,\tau\) of the actual law at this fixed \(\theta\), and put

\[
\xi_C=\operatorname{Re}\prod_{i\in C}(\sigma_i+i\tau_i),
\qquad
\xi_X=\operatorname{Re}(X_\sigma+iX_\tau)^4.
\]

For the exact four-state clock variable
\(z_i=e^{-i\pi/4}(\sigma_i+i\tau_i)/\sqrt2=e^{i\vartheta_i}\), every four-label product has real part \(-4\cos(\sum_i\vartheta_i)\). Thus \(\xi_C\) is a negative multiple of a real clock character, and \(\xi_X\) is a negative nonnegative-weight sum of such characters, including repeated labels.

The finite-group positivity lemma in the inherited [signed energy product proof, equation (2)](../../critical-3d-ising-conformal-limit-defect/work/signed-energy-product.md#positivity-on-the-four-state-group) gives

\[
\operatorname{Cov}^{\rm clk}(f_q,f_r)\ge0
\tag{28}
\]

for arbitrary real characters. Indeed, insert the two difference factors
\((f_q(\vartheta)-f_q(\varphi))(f_r(\vartheta)-f_r(\varphi))\) in the product of two identical positive-coupling clock Gibbs weights, expand the exponent in character sums, and apply that lemma termwise. The actual squared partition function divides this nonnegative sum. Finite-state absolute convergence justifies the expansion. Therefore
\(\operatorname{Cov}(\xi_C,\xi_X)\ge0\).

Write \(p_P=\sigma_P-E\sigma_P\), \(Y=X^2-b\), and

\[
V_C=\sigma_C
-\sum_{\substack{P\subset C\\|P|=2}}(E\sigma_{C\setminus P})\sigma_P
+\sum_{\{P,Q\}\in\mathcal P_2(C)}(E\sigma_P)(E\sigma_Q),
\qquad
H=X^4-6bX^2+3b^2+\Delta.
\]

The exact centered replica decompositions are

\[
\xi_C-E\xi_C
=(V_C-EV_C)(\sigma)+(V_C-EV_C)(\tau)
-\sum_{\substack{P\subset C\\|P|=2}}p_P(\sigma)p_{C\setminus P}(\tau),
\]

\[
\xi_X-E\xi_X=H(\sigma)+H(\tau)-6Y(\sigma)Y(\tau).
\]

Replica independence cancels the cross terms and gives

\[
0\le\operatorname{Cov}(\xi_C,\xi_X)
=2\operatorname{Cov}(V_C,X^4-6bX^2)
+12\sum_{\{P,Q\}\in\mathcal P_2(C)}A_PA_Q.
\tag{29}
\]

The exact differentiated normalized-tilt identity from [low-frequency-energy.md, equation (32)](low-frequency-energy.md#the-local-even-insertions-fourth-response-curvature) is

\[
\operatorname{Cov}(V_C,X^4-6bX^2)
=2\sum_{\{P,Q\}}A_PA_Q-4W_C''(0)+8bW_C'(0).
\tag{30}
\]

Substitution in (29) proves (27). This uses the finite-clock covariance inequality, not a conjectured eighth-cumulant sign or general cumulant monotonicity. All expressions are bounded at fixed \(N\). Finite free-volume identities therefore pass to \(Q_\theta\), and to (25), with their actual normalizers.

### Exact regression numerator and its one-sided estimate

Retain the preceding note's quantities

\[
\begin{aligned}
C_T&=\operatorname{Cov}_\theta(T_\theta,X^2)
=\sum_{\alpha,P}r_{\alpha,P}A_P
+2\sum_{\alpha,C}c_{\alpha,C}W_C'(0),\\
\mathcal K_T&=\sum_{\alpha,C}c_{\alpha,C}W_C''(0),\\
\mathcal B_T&=\sum_{\alpha,P}r_{\alpha,P}C_P
+\sum_{\alpha,C}c_{\alpha,C}
\left[2\sum_{\{P,Q\}\in\mathcal P_2(C)}A_PA_Q+8bW_C'(0)\right].
\end{aligned}
\tag{31}
\]

The fixed-coefficient regrouping and (27) give

\[
4\mathcal K_T-\mathcal B_T
\le-\sum_{\alpha,P}r_{\alpha,P}C_P
+6\sum_{\alpha,C}c_{\alpha,C}
\sum_{\{P,Q\}\in\mathcal P_2(C)}A_PA_Q.
\tag{32}
\]

Let \(a_*\) be the maximum of \(A_P\) over the star pairs in this sum. In each five-neighbor set, a pair belongs to three quartets. Since
\(A_PA_Q\le(a_*/2)(A_P+A_Q)\), (24) and (31) imply

\[
\sum_{\alpha,C}c_{\alpha,C}\sum_{\{P,Q\}}A_PA_Q
\le\frac32a_*\sum_{\alpha,P}A_P
\le\frac{3a_*}{d_*}C_T.
\tag{33}
\]

For \(Z=X+\varepsilon G\), with independent standard Gaussian \(G\), put

\[
v=b+\varepsilon^2,\qquad L=2v^2-\Delta>0,
\qquad \rho=\frac{\kappa_6(X)-8v\Delta}{L}.
\]

The exact fourth-regression numerator is \(4\mathcal K_T-\mathcal B_T-\rho C_T\). The scalar Lee–Yang sign \(\kappa_6(X)\ge0\), together with \(\Delta\le2b^2\) and \(b\le1\), gives

\[
-\rho\le\frac{8v\Delta}{2v^2-\Delta}
\le\frac{4(1+\varepsilon^2)}{\varepsilon^4}\Delta.
\tag{34}
\]

In particular no \(\varepsilon>1\) restriction is needed here. Combining (32)–(34) proves the quantitative one-sided inequality

\[
\boxed{4\mathcal K_T-\mathcal B_T-\rho C_T
\le-\sum_{\alpha,P}r_{\alpha,P}C_P
+\left[\frac{18a_*}{d_*}
+\frac{8v\Delta}{2v^2-\Delta}\right]C_T.}
\tag{35}
\]

On \(A_c>0\), cooling domination and the original normalization give, uniformly in \(i\) and \(0\le\theta\le1\),

\[
F_i:=E_\theta(\sigma_iX)
\le C_fN^{-5/2}\sum_{x\in\operatorname{supp}f(\cdot/N)}(1+|x-i|)^{-1}
\le C_fN^{-1/2}.
\]

Lebowitz yields \(0\le A_{\{i,j\}}\le2F_iF_j\), hence \(a_*\le C_f/N\). The inherited fourth-only ordered comparison gives \(0\le\Delta(\theta)\le D_{N,0}\). Equation (35) therefore proves (2) uniformly for \(0\le\theta\le\theta_N^*\).

The already proved positive integrated quadratic response makes the following ratio well defined for all large \(N\):

\[
\boxed{
\frac{\displaystyle\int_0^{\theta_N^*}
(4\mathcal K_T-\mathcal B_T-\rho C_T)_+\,d\theta}
{\displaystyle\int_0^{\theta_N^*}C_T\,d\theta}
\le\frac{C_f}{N}+C_\varepsilon D_{N,0}\longrightarrow0.}
\tag{36}
\]

An absolute vanishing bound for the numerator would additionally require an upper bound for that denominator. The strict negative term in (35) has no proved lower bound at the needed collective scale. Neither point is removed by (36).

## Scope and provenance

The new energy deduction is the weighted marked-edge dispersion comparison (9)–(15), followed by the full-spin local-cooling entropy estimate (18)–(21). Its substantial inputs are the inherited DSS marked-pair matrix theorem, the original Coulomb branch, and the original native thermal response estimate. The new local-curvature deduction is the finite-clock covariance contraction (29), its consequence (27), and the one-sided response estimate (35)–(36). It retains the all-boundary insertion and exact regression correction of the preceding note.

The fresh 3.3.8 [homogeneous-cooling comparison](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/homogeneous-cooling-window-batch-13.md) concerns actual homogeneous temperatures, original-normalized covariance, and field moments. Its [cooling-relative-information note](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/cooling-relative-information-batch-13.md), especially CR19–CR22, controls noisy finite records and their physical scores through a field-and-velocity coupling; it explicitly does not compare full infinite spin configurations by relative entropy. Those useful comparisons are compatible with (20), whose perturbation is a bounded local energy and whose conclusion concerns the entire spin law. No homogeneous infinite-volume likelihood is asserted here.

At the actual variance crossover, the inherited lower bound forces \(N^2\theta_N^*\sqrt{D_{N,0}}\ge c\). The present \(N^{-2}\)-normalized critical energy bound and growing window (22) do not control \(\theta_N^*(E_B-E_\theta E_B)\), its slow spectral mass, or its uniform integrability throughout that crossover. Likewise (2) excludes a positive fourth response of order \(C_T\) but supplies no lower bound on the absolute regression residual. Those remain the energy and shape requirements identified in [low-frequency-energy.md](low-frequency-energy.md#remaining-energy-requirement). No conclusion about the sign of \(A_c\), a non-Gaussian original field, an anomalous exponent, or Möbius covariance follows from this note.
