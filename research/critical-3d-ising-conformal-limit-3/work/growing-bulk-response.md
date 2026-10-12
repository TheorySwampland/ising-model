# An explicit growing-strength bulk record

Date: 2026-10-12, from batch baseline `354c8512`. The [entry](../ENTRY.md) was reread in full. This note supplies a quantitative continuation estimate, rather than selecting a diverging strength by a diagonal argument. It applies to the actual critical state and uniformly to its zero-field ferromagnetic weakenings, including the entire actual variance-crossover cooling path.

Let \(d_N\) be the original, explicitly defined envelope fourth cumulant in (2). For every deterministic strength sequence satisfying

\[
\alpha_N\longrightarrow\infty,\qquad
\alpha_N\log(2+\alpha_N)
=o\!\left(\log\log(1/d_N)\right),
\tag{1}
\]

the complete native record at site precision \(\alpha_N/N^2\) is asymptotically Gaussian in total variation. The Gaussian reference uses its **exact current lattice covariance**. A separate quantitative covariance condition is required to replace it by a continuum operator.

The proved strength window is slow. It does not meet the existing sufficient energy-reconstruction estimate and does not bound the temperature derivative of the growing record. No amplitude selection or Gaussian exclusion follows.

## Actual envelope and record

Fix a bounded observation box \(D\), and choose one \(g\in C_c^\infty(\mathbb R^3)\), \(g\ge0\), with \(g\ge1\) on a neighborhood of \(\overline D\). In the original critical infinite-volume free law \(\mu\), retain

\[
X_N(g)=N^{-5/2}\sum_xg(x/N)\sigma_x,\qquad
d_N=-\kappa_{4,\mu}(X_N(g))
=3(\mu X_N(g)^2)^2-\mu X_N(g)^4.
\tag{2}
\]

No variance renormalization is made. The [full classical field theorem](classical-field-limit.md) and its moment convergence imply \(d_N\to0\), on both \(A_c>0\) and \(A_c=0\). The ordinary repeated-label fourth inequality also gives

\[
d_N\ge 2N^{-10}\sum_xg(x/N)^4\ge c_gN^{-7}>0
\tag{3}
\]

for all sufficiently large real \(N\). The last inequality uses a positive plateau of \(g\); every term in the fourth-defect tensor is nonnegative, and its all-equal-site value is two.

Let \(\nu\) be any actual zero-field free Ising law obtained by weakening original pair couplings, with all resulting couplings in \([0,\beta_c]\). Finite local weakenings suffice for the application below. Free-exhaustion limits of such weakenings are also allowed. Define \(\varphi_N(u)=N^{1/2}\sigma_x\) on each retained cell \(Q_{N,x}\subset D\), zero on the remaining strip. Its covariance operator under \(\nu\) is \(C_{N,\nu}\).

The complete record, its exact white-reference density, and its Gaussian comparator are

\[
Y_{N,x}^{\alpha}=\frac{\sqrt\alpha}{N}\sigma_x+\xi_x,
\qquad x\in D_N,
\]

\[
L_{N,\nu,\alpha}(W)
=E_\nu\exp\left\{\sqrt\alpha W(\varphi_N)
-\frac{\alpha|D_N|}{2N^2}\right\},
\]

\[
P_{N,\nu,\alpha}=L_{N,\nu,\alpha}\gamma,
\qquad
\Gamma_{N,\nu,\alpha}=N(0,I+\alpha C_{N,\nu}).
\tag{4}
\]

The independent white complement is appended as in [bulk-observation-response.md](bulk-observation-response.md). Thus (4) is exactly the full finite observation experiment. Write \(q_{N,\nu,\alpha}=d\Gamma_{N,\nu,\alpha}/d\gamma\). All spins outside the observed box remain in the original weakened prior.

There are constants \(c_0,H_0,A,V\), independent of \(N\) and of the weakening, with

\[
\|C_{N,\nu}\|_{\rm op}\le c_0,\qquad
\|C_{N,\nu}\|_{\rm HS}\le H_0,\qquad
\|C_{N,\nu}(\cdot,\cdot)\|_{L^{5/2}(D^2)}\le A,
\qquad E_\nu X_N(g)^2\le V.
\tag{5}
\]

Take these constants at least one. Indeed GKS and the critical infrared bound give the physical-kernel envelope

\[
0\le C_{N,\nu}(u,v)
\le \frac{C_D}{|u-v|+N^{-1}}.
\tag{6}
\]

Its \(q\)-th power is uniformly integrable on \(D^2\) for every \(q<3\); all diagonal cells are included.

The inherited ordered raw fourth-remainder comparison gives

\[
0\le -\kappa_{4,\nu}(X_N(g))\le d_N.
\tag{7}
\]

This is the fourth-order case of the adopted [normalized Wick comparison](../../critical-3d-ising-conformal-limit-defect/work/wick-increment-comparison.md). Only that case is used for the weakening comparison. All higher scalar bounds below instead use the corrected Lee--Yang product inequality. Fixed-support free-volume passage preserves (5)--(7).

## A quantitative complete small-strength anchor

For \(m\ge2\), let \(\mathcal S_{2m}\) be the raw moment kernel of \(\varphi_N\), let \(\mathcal W_{2m}\) be the Gaussian Wick kernel of \(C_{N,\nu}\), and put

\[
\mathcal R_{2m}=\mathcal W_{2m}-\mathcal S_{2m},
\qquad
\gamma_m=(2m-1)!!,\qquad
b_m=\frac{m(m-1)}6\gamma_m.
\tag{8}
\]

Ordinary repeated-label Wick domination gives \(0\le\mathcal R_{2m}\le\mathcal W_{2m}\). Since \(g\ge1\) on the observed cells, its full positive source dominates the spatial integral of this remainder. The [corrected positive Lee--Yang source lemma, equation (5)](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/lee-yang-fourth-defect-repair.md#2-positive-source-lemma) therefore gives

\[
\|\mathcal R_{2m}\|_1
\le b_m d_N V^{m-2}.
\tag{9}
\]

The Gaussian factor in this scalar inequality is retained; no smaller actual Ising moment is substituted for it.

Every Wick pairing uses disjoint pairs of integration variables. Hence (5), the triangle inequality, and \(0\le\mathcal R_{2m}\le\mathcal W_{2m}\) give

\[
\|\mathcal R_{2m}\|_{5/2}
\le \|\mathcal W_{2m}\|_{5/2}
\le\gamma_m A^m.
\tag{10}
\]

Interpolating between \(L^1\) and \(L^{5/2}\), with weights \(1/6\) and \(5/6\), proves the same power of \(d_N\) at every degree:

\[
\boxed{
\|\mathcal R_{2m}\|_2^2
\le \gamma_m^2
\left[\frac{m(m-1)}6\right]^{1/3}
d_N^{1/3} V^{(m-2)/3}A^{5m/3}.
}
\tag{11}
\]

Choose one fixed \(\alpha_0>0\) so small that

\[
\alpha_0c_0<\frac14,\qquad
\alpha_0^2V^{1/3}A^{5/3}\le\frac14.
\tag{12}
\]

The exact Wiener-chaos coefficient of degree \(2m\) of the likelihood difference in (4) is \(-\alpha_0^m\mathcal R_{2m}/(2m)!\). The degrees zero and two agree, and odd degrees vanish. Thus

\[
\|L_{N,\nu,\alpha_0}-q_{N,\nu,\alpha_0}\|_2^2
=\sum_{m\ge2}\frac{\alpha_0^{2m}}{(2m)!}
\|\mathcal R_{2m}\|_2^2.
\tag{13}
\]

This is a convergent \(L^2\) expansion: the independent-replica Wick determinant bound at \(\alpha_0c_0<1\) pays the native likelihood norm, while ordinary Gaussian integration pays the comparator norm. The original diagonal kernel normalizer in (4) is unchanged.

There is no uncontrolled factorial growth in (13), because

\[
\frac{\gamma_m^2}{(2m)!}
=\frac{\binom{2m}{m}}{4^m}\le1.
\tag{14}
\]

Equations (11)--(14) bound the sum by a constant times
\(d_N^{1/3}\sum_{m\ge2}m^{2/3}4^{-m}\). Consequently

\[
\boxed{
\sup_\nu
\|L_{N,\nu,\alpha_0}-q_{N,\nu,\alpha_0}\|_{L^2(\gamma)}
\le C_0d_N^{1/6}.
}
\tag{15}
\]

This is a quantitative all-chaos anchor for the complete record, with its exact current covariance. It uses more than weak field convergence or a finite set of Hermite coefficients.

## A strength-dependent Sobolev budget

The direct white-density estimate in [bulk-posterior-response.md, WI1--WI7](bulk-posterior-response.md#direct-positive-and-inverse-white-density-budget) gives a polynomially shrinking positive moment interval. Fix

\[
q_*=\min\left\{\frac18,\frac1{64(1+c_0^2)}\right\},
\qquad
q_\alpha=\frac{q_*}{(1+\alpha)^2},
\qquad
p_\alpha=1+\frac{q_\alpha}{4}.
\tag{16}
\]

Then, uniformly in \(N,\nu,\alpha\ge0\),

\[
E_\gamma L_{N,\nu,\alpha}^{\,1+q_\alpha}\le M_0<\infty.
\tag{17}
\]

Indeed \(2c_0^2\alpha^2(q_\alpha+2q_\alpha^2)\) stays strictly below one, and the exponent \(H_0^2/(4c_0^2)\) is fixed.

The same estimate holds for \(q_{N,\nu,\alpha}\). One may either integrate the Gaussian density or use the same innovation proof with Gaussian signal covariance \(C_{N,\nu}\): its posterior covariance is \(C_{N,\nu}(I+tC_{N,\nu})^{-1}\), with the same operator and Hilbert--Schmidt budgets. Localization justifies the finite Gaussian martingales if this latter proof is used.

For the native posterior mean \(m_\alpha=E_\nu[\varphi_N\mid Y^\alpha]\), the exact white gradient and the radial-moment estimate are

\[
\nabla L_{N,\nu,\alpha}
=\sqrt\alpha\,m_\alpha L_{N,\nu,\alpha},
\qquad
E_{P_{N,\nu,\alpha}}\|m_\alpha\|^4
\le \alpha^2H_0^2(H_0^2+2c_0^2).
\tag{18}
\]

For \(p=p_\alpha<2\), Hölder under the true output gives

\[
\begin{aligned}
E_\gamma\|\nabla L_{N,\nu,\alpha}\|^p
&=\alpha^{p/2}
E_{P_{N,\nu,\alpha}}
[L_{N,\nu,\alpha}^{p-1}\|m_\alpha\|^p]\\
&\le\alpha^{p/2}
(E_\gamma L_{N,\nu,\alpha}^{\,1+2(p-1)})^{1/2}
(E_{P_{N,\nu,\alpha}}\|m_\alpha\|^{2p})^{1/2}
\le C^p\alpha^p .
\end{aligned}
\tag{19}
\]

The Gaussian comparator obeys the same bound. Therefore, for
\(F_{N,\nu,\alpha}=L_{N,\nu,\alpha}-q_{N,\nu,\alpha}\),

\[
\boxed{
\|F_{N,\nu,\alpha}\|_{p_\alpha}\le M,\qquad
\|\nabla F_{N,\nu,\alpha}\|_{p_\alpha}\le C\alpha,
}
\tag{20}
\]

with fixed \(M,C\), independent of \(\alpha,N,\nu\). This is the quantitative input that is lost if one only invokes fixed-strength Sobolev boundedness.

## Quantitative backward continuation

Write \(\mathcal P_t\) for the standard Gaussian OU semigroup. The exact diagonal observation identity and its Gaussian counterpart give

\[
\mathcal P_tF_{N,\nu,\alpha}
=F_{N,\nu,\alpha e^{-2t}}.
\tag{21}
\]

For \(\alpha>\alpha_0\), put

\[
t_0=\frac12\log(\alpha/\alpha_0),\qquad
p=p_\alpha,\qquad
\phi_p=\arccos|1-2/p|,\qquad
a_p=\frac{\phi_p}{2},\qquad
\beta_p=\frac{\pi}{2a_p}=\frac{\pi}{\phi_p}.
\tag{22}
\]

The symmetric OU semigroup is a holomorphic contraction in the sector
\(|\arg z|<\phi_p\). This is the same semigroup input used in the inherited continuation proof; the precise contraction statement is [Carbonaro--Dragičević, Proposition 5 and Proposition 41](https://arxiv.org/pdf/1609.03226). The smaller sector \(|\arg z|<a_p\) keeps its boundary strictly inside that sector.

Here is the explicit continuation estimate. For \(0<r<t_0\), define

\[
\omega_p(r,t_0)
=\frac2\pi\arcsin\!\left((r/t_0)^{\beta_p}\right).
\tag{23}
\]

If \(F\in L^p(\gamma)\), \(\|F\|_p\le M\), and
\(\|\mathcal P_{t_0}F\|_p\le\delta\le M\), then

\[
\boxed{
\|\mathcal P_rF\|_p
\le M^{1-\omega_p(r,t_0)}\delta^{\omega_p(r,t_0)}.
}
\tag{24}
\]

To prove it, fix a complex dual functional of norm one and apply it to
\(\mathcal P_zF\). The resulting scalar holomorphic function has modulus at most \(M\) in the sector and at most \(\delta\) on the slit \([t_0,\infty)\), by real-time contraction. The map \(w=(z/t_0)^{\beta_p}\) takes the slit sector to the right half-plane cut along \([1,\infty)\). On that domain,

\[
u(w)=\frac2\pi\operatorname{Re}\arcsin w
\tag{25}
\]

is bounded harmonic, has boundary value zero on the imaginary axis and one on the slit, and at \(w=(r/t_0)^{\beta_p}\) equals (23). The two-constants maximum principle for the logarithm of the scalar modulus gives (24). Exhaustion handles the unbounded domain and zeros. Taking the supremum over the dual unit ball gives the displayed Banach-norm bound.

The inherited Gaussian rotation estimate, whose proof integrates the gradient along
\(Z\cos s+Z'\sin s\), gives

\[
\|F-\mathcal P_rF\|_p
\le (E|Z_1|^p)^{1/p}\arccos(e^{-r})\|\nabla F\|_p.
\tag{26}
\]

For \(p\le2\) and \(r\le1\), the prefactor is at most a constant times \(\sqrt r\). Applying (15), (20), (21), and (24)--(26) yields the fully quantitative finite estimate

\[
\boxed{
\|F_{N,\nu,\alpha}\|_1
\le C\alpha\sqrt r+
M\left(\frac{\min\{M,C_0d_N^{1/6}\}}M\right)^{
\omega_{p_\alpha}(r,t_0)}
}
\tag{27}
\]

for \(0<r<\min\{1,t_0\}\). Every constant is independent of the lattice scale, weakening, and target strength. No fixed-strength convergence statement has been differentiated or assigned an unproved convergence rate.

## Explicit growing window

For all sufficiently large \(\alpha\), take

\[
r_\alpha=(1+\alpha)^{-4}.
\tag{28}
\]

Since \(p_\alpha-1=q_*/[4(1+\alpha)^2]\), the identity
\(\phi_p=2\arctan\sqrt{p-1}\) for \(1<p\le2\) implies
\(\beta_{p_\alpha}\le C(1+\alpha)\). Also \(t_0\asymp\log(2+\alpha)\). Hence

\[
\omega_{p_\alpha}(r_\alpha,t_0)
\ge \exp\{-C\alpha\log(2+\alpha)\},
\tag{29}
\]

after changing a fixed constant. For sufficiently small \(d_N\), (27) consequently implies

\[
\boxed{
\sup_\nu\|P_{N,\nu,\alpha}-\Gamma_{N,\nu,\alpha}\|_{\rm TV}
\le \frac{C}{1+\alpha}
+C\exp\!\left\{
-c\,e^{-C\alpha\log(2+\alpha)}\log(1/d_N)
\right\}.
}
\tag{30}
\]

The convention for total variation only changes the constants. Condition (1) makes both terms tend to zero. For example the explicit choice

\[
\boxed{
\alpha_N=\sqrt{\log\log(e^e+d_N^{-1})}
}
\tag{31}
\]

tends to infinity and satisfies (1). It is determined by the original critical envelope cumulant, with no subsequence or unspecified diagonal choice.

The Gaussian reference in (30) has the actual covariance \(C_{N,\nu}\). For the original critical law alone, let
\(\varepsilon_N=\|C_{N,\mu}-C\|_{\rm HS}\to0\). If additionally

\[
\alpha_N\varepsilon_N\longrightarrow0,
\tag{32}
\]

then \(\Gamma_{N,\mu,\alpha_N}\) can be replaced by the common continuum Gaussian \(N(0,I+\alpha_NC)\). Indeed its relative covariance perturbation is

\[
S_N=(I+\alpha_NC)^{-1/2}
\alpha_N(C_{N,\mu}-C)(I+\alpha_NC)^{-1/2},
\qquad
\|S_N\|_{\rm HS}\le\alpha_N\varepsilon_N.
\tag{33}
\]

Both its Hilbert--Schmidt and operator norms tend to zero. The Gaussian relative-entropy formula, obtained first on finite projections, is at most \(C\|S_N\|_{\rm HS}^2\) once \(\|S_N\|_{\rm op}<1/2\). Thus the Gaussian reference distance tends to zero in total variation. A completely specified choice meeting both (1) and (32) is the minimum of (31) and \(\varepsilon_N^{-1/2}\), with the latter interpreted as infinity when \(\varepsilon_N=0\).

No continuum covariance is identified for a general weakening in the uniform statement (30).

## Actual crossover and remaining energy cost

For the existing thermal path, retain every edge meeting the buffered source box and its original bounded local normalizer:

\[
E_B=\beta_c\sum_{e:\,e\cap B_N\ne\varnothing}\sigma_e,\qquad
dQ_s=\frac{e^{-sE_B}}{\mu e^{-sE_B}}\,d\mu,
\qquad 0\le s\le1.
\tag{34}
\]

Let \(s_N^*\) be the actual variance crossover of the unchanged normalized source, as in [crossover-energy-response.md](crossover-energy-response.md). Because all these laws are zero-field weakenings, (30) gives in particular

\[
\boxed{
\sup_{0\le s\le s_N^*}
\|P_{N,Q_s,\alpha_N}
-N(0,I+\alpha_NC_{N,Q_s})\|_{\rm TV}
\longrightarrow0
}
\tag{35}
\]

for (1). The covariance in (35) is allowed to move through the crossover. The original energy, cooling parameter, and Gibbs normalizer in (34) are not replaced by an effective quadratic interaction.

This uniform endpoint statement does not control the derivative with respect to \(s\). In particular it gives no upper bound on the posterior energy score, its Fisher length, or the low-frequency heat-bath energy component targeted in the crossover note.

The scale comparison is explicit. From (3),

\[
\log\log(1/d_N)\le \log\log N+O(1).
\tag{36}
\]

Thus every strength satisfying (1) is much smaller than \(\log\log N\). By contrast, the inherited finite posterior FKG estimate for the original energy gives

\[
E_{Q_s}\operatorname{Var}_{Q_s}
\bigl(s_N^*E_B\mid Y^{\alpha_N}\bigr)
\le C\,\frac{(s_N^*)^2N^5}{\alpha_N},
\tag{37}
\]

provided the observation covers all energy endpoints. It follows by taking the spin-flip Lipschitz coefficients of \(s_N^*E_B\), each at most \(C s_N^*\), and the site precision \(\alpha_N/N^2\). For \(E_B/N^2\), the corresponding sufficient bound is \(CN/\alpha_N\). These are sufficient recovery estimates, not asserted necessary thresholds.

The growing window (1) does not make either sufficient bound small at the known crossover scale. The unresolved step remains a response or recovery estimate for that actual energy, beyond static Gaussianization of the complete record. The proof above supplies a quantitative, uniform growing-strength statement, but it does not bridge that scale gap or resolve the original conformal-limit target.
