# Survival-weighted occupation transport on a native random hole

Ising 3.3.1. Research date: 2026-10-06. Read-only remote baseline: `b0c16379e27c23b0c4860848a411c60edbe00f27`. Original obligation investigated: O3. The original fixed-lattice CFT proposition remains unresolved.

The preceding [defect-controlled hole theorem](defect-controlled-native-hole-neutrality.md) gives total-variation error at most the original fourth defect, but explicitly excludes unbounded occupation observables. This note supplies the missing integrability estimate for the **surviving-variance-weighted experiment**. Its new finite ingredient is an exact four-source submeasure reconstruction. A rooted Gaussian majorant then gives exponential occupation tails with the original squared-covariance budget. Consequently all fixed occupation moments and a measure-valued transport cost have error of order `delta [1+log(1/delta)]^q`, without a volume prefactor. Under explicit critical two-sided powers, this is the natural `N^(3-p)` mass scale.

An application yields a positive mass quantile on physical nonmeeting configurations whenever the original defect is sufficiently small. The component in that statement is the full union component of the second source pair, not an individual native odd component. Its growth therefore does not by itself force positive physical meeting. No independent contact lower bound is obtained.

[Source record](../input/sources/survival-weighted-occupation-transport.json) | [Exact check](../checks/check_survival_weighted_occupation_transport.py) | [Self-review](review-survival-weighted-occupation-transport.md)

## 1. Exact experiment and the surviving weight

Let H be a finite free zero-field Ising graph, with arbitrary finite nonnegative pair couplings K_e. Current weights are `w_U(n)=product_e K_e^(n_e)/n_e!`, source partitions are Z_U(A), and Z_U=Z_U(empty). Retain ordered labels even when sources cancel. Fix nonzero coefficients w>=0 and write

\[
M=\sum_xw_x\sigma_x,\qquad V=E_HM^2>0,\qquad
\delta=\frac{3V^2-E_HM^4}{2V^2}\in[0,1],\qquad F_x=(G_Hw)_x.
\tag{1}
\]

Choose an ordered source pair a,b with mass w_aw_b G_H(a,b)/V and its single sourced current. Its marked **odd-edge** component has full native record r_0=(a,b,S,xi), distributed according to the original Q_w. Put D=H minus S, V_D=E_D M_(w|D)^2, and s(S)=V_D/V. This s is a source-variance ratio, not a current count or an edge parameter.

For V_D>0, M_S is the mixed law: choose c,d with mass w_cw_d G_D(c,d)/V_D, then draw a sourced n_D on D and an independent sourceless m_H on H. A_S is the corresponding pair with both currents on D and the SAME correct V_D source normalizer. K always denotes the full marked union component of c, allowing H edges in M_S. Complete records retain c,d,K and both internal integer currents. On the V_D=0 branch use one common cemetery output.

Define two probability experiments as follows. First draw r_0 from Q_w. With probability s(S) make the M_S or A_S query; with probability 1-s(S) return the cemetery output of zero occupation. The survival coin is independent of the query conditional on r_0. Denote these laws by P_M and P_A. Their noncemetery submeasures are

\[
\nu_M=Q_w(dr_0)s(S)M_S,\qquad
\nu_A=Q_w(dr_0)s(S)A_S.
\tag{2}
\]

Both have mass 1-bar_ell, where bar_ell=E_Q[1-s]. They are NOT the unweighted query laws Q_w M_S and Q_w A_S. The distinction is material even though their probability-law distances to the corresponding killed experiments are at most bar_ell.

Let e(S) be the bare M_S probability that K meets S. The preceding theorem, whose source switch and complete-record factorization are recalled in Section 6, gives

\[
\|M_S-A_S\|_{\rm TV}=e(S),\qquad
r:=\|P_M-P_A\|_{\rm TV}=E_Q[s(S)e(S)]
\le\delta-\bar\ell\le\delta.
\tag{3}
\]

Total variation of probabilities is sup over events. The absolute signed measure `|nu_M-nu_A|` has mass 2r. Conditional maximal couplings can preserve the first record and the survival coin; they agree on the whole second record except with probability r.

## 2. Bubble budget and main finite conclusion

Fix a deterministic observation envelope h>=0 on H. A chosen h_(r_0) may depend arbitrarily on the first native record, provided `0<=h_(r_0)<=h`; it cannot depend on the auxiliary currents before their sampling. Put

\[
Z(K,r_0)=\sum_{x\in K}h_{r_0,x},\qquad Z(\partial)=0,
\]
\[
B_h=\sum_{x,y}h_xh_yG_H(x,y)^2,\qquad b_h=\sqrt{B_h},\qquad
A_h=\frac1V\sum_xh_xF_x^2.
\tag{4}
\]

If h=0 all conclusions are zero. Otherwise B_h>0. Source covariance Cauchy--Schwarz gives A_h<=b_h, as proved below. No bound on sum_x h_x is imposed.

**Theorem 1.** In the experiments (2),

\[
\boxed{
E_{P_M}[Z\cosh(Z/(2b_h))]\le18A_h,\qquad
E_{P_A}[Z\cosh(Z/(2b_h))]\le4A_h.
}
\tag{5}
\]

For every real q>=1 and 0<r<=1, set

\[
\Psi_q(r)=3\,2^q r\,[q+\log(64/r)]^q,\qquad \Psi_q(0)=0.
\]

Then

\[
\boxed{
\int Z^q\,|\nu_M-\nu_A|\le b_h^q\Psi_q(r)
\le b_h^q\Psi_q(\delta).
}
\tag{6}
\]

In particular `Psi_q(delta)=O_q(delta [1+log(1/delta)]^q)` as delta tends to zero. The bound includes all the original hole probabilities; it does not condition on a typical hole or omit empty surviving sources. It retains the explicit survival weight in (2).

For occupation measures `mu_K=sum_(x in K) h_(r_0,x) delta_x` and their cemetery value zero, one coupling gives

\[
E\|\mu_M-\mu_A\|_{\rm var}^q
\le2^{q-1}b_h^q\Psi_q(\delta).
\tag{7}
\]

Here the variation norm of a signed measure is its full absolute mass, not the half-normalized probability distance. Moving sites to deterministic rescaled locations preserves this bound. It controls Wasserstein transport on the finite measures with this ground metric. Every fixed product of q integer-order occupation probes bounded in absolute value by one has expectation difference at most the right side of (6). This is a statement about occupation measures, not about the Ising spin field law.

## 3. Four-source reconstruction: a positive submeasure, not a probability

Introduce the positive measure on four ordered marks and two full-H currents

\[
\mathfrak Q_4(a,b,c,d,n,m)
=\frac{w_aw_bw_cw_d}{V^2Z_H^2}w_H(n)w_H(m),
\quad \partial n=a\triangle b\triangle c\triangle d,\quad \partial m=\varnothing.
\tag{8}
\]

Its total mass is E M^4/V^2=3-2delta, which is generally NOT one. Let C_c be the full component of c in n+m. Within (8), restrict to the event that the marked odd component S of a contains b and that c,d both lie outside S. This includes repeated a=b and c=d with their retained marks.

**Exact reconstruction.** Project that restricted measure to the first native record and the bare mixed pair obtained from n restricted to D=H minus S and m on H. Its full marked component record has exactly the submeasure nu_M in (2).

To prove this, fix the first native odd record. In the original sourced-current law its unmarked exterior on D is sourceless, all n counts crossing S to D are independent even counts, and the internal counts have the prescribed odd-edge pattern. The original record normalization contributes 1/(V Z_H), with its exterior partition Z_D. Multiply by V_D/V and by the mixed source law `w_cw_d w_D(n_D)w_H(m)/(V_D Z_D Z_H)`. Both V_D and Z_D cancel. Filling in the internal counts and the independent even crossings leaves precisely the raw four-mark weight (8). Conversely, a configuration in its stated restricted event has a unique marked odd record of a and the indicated decomposition. This is an equality of positive count-resolved measures, not an equality merely of total masses.

Adding back the discarded first-current internal and crossing edges can only enlarge C_c. Since h_(r_0)<=h, every nonnegative increasing function of Z under nu_M is bounded by its counterpart for `sum_(x in C_c) h_x` under the unrestricted measure (8). There is no random-current stochastic monotonicity assertion here: this is an explicit same-configuration inclusion and a positive submeasure restriction.

The survival factor is indispensable to the cancellation. Without it the reconstructed weight acquires V/V_D depending on the hole. Small V_D cannot be ignored in an unbounded-observable estimate.

## 4. Rooted source coloring and the Gaussian majorant

Give each component of n+m an independent fair sign q_C and put X_h=sum_x h_x q_x. Conditional on the component geometry, with root-component mass Z and other masses z_j,

\[
E_q[q_c\sinh(tX_h)]
=\sinh(tZ)\prod_j\cosh(tz_j)\succeq\sinh(tZ).
\tag{9}
\]

The symbol preceq/succeq denotes coefficientwise order of nonnegative power series. For an odd labelled tuple L=(x_1,...,x_(2j+1)), switching its parity together with c between the currents in (8) yields the exact source-averaged coefficient

\[
\int E_q[q_c\prod_{x\in L}q_x]d\mathfrak Q_4
=\frac{E[M^3\sigma_L]E[M\sigma_L]}{V^2}.
\tag{10}
\]

Indeed the sign moment is the indicator that every total-current component contains an even number of the c-plus-L marks. Switching that parity set transforms the source sets to `(a triangle b triangle d triangle L, c triangle L)`. On the switched side the current with the latter boundary makes the component parity constraint automatic. Sum the original nonnegative four mark weights. Labels are cancelled only in spin/current parity products, not deleted from the source sums.

Ordinary Ising Wick domination bounds each factor in (10) by the Gaussian expression with covariance G_H. Only its upper moment bound is used; no quantitative higher-moment deficit formula is imported. A direct finite justification of this ordinary bound is the recursive switching inequality `E sigma_(x_1)...sigma_(x_2k) <= sum_(j>1) G(x_1,x_j) E sigma_(remaining labels)`: the switched sum counts at least one possible partner in the total-current component of the first mark, which contains an even positive number of labelled occurrences. Induction gives Wick domination including repetitions. Nonnegative w and h permit its source contraction.

Let phi,psi be independent centered Gaussian vectors with covariance G_H. For W_phi=sum w phi and W_psi=sum w psi, (9)--(10) therefore give

\[
\int\sinh(tZ)d\nu_M
\preceq \frac1{V^2}E[W_\phi^3W_\psi\exp(t\phi^{\mathsf T}\operatorname{diag}(h)\psi)].
\tag{11}
\]

This is an auxiliary Gaussian integral, not a Gaussian assumption about Ising spins.

Set P=diag(sqrt h) G_H diag(sqrt h), a=diag(sqrt h)F, R_t=(I-t^2P^2)^(-1), and D_t=det(I-t^2P^2)^(-1/2). Gaussian integration gives normalization D_t, tilted source variance `V+t^2 a^T P R_t a`, and tilted cross covariance `t a^T R_t a`. The Gaussian source insertion `E W_phi^3 W_psi` is three times their product. Thus the right side of (11) is exactly

\[
\boxed{\mathcal F_4(t)
=\frac{3t}{V^2}
 (V+t^2a^{\mathsf T}PR_ta)(a^{\mathsf T}R_ta)D_t.}
\tag{12}
\]

The related same-domain two-mark calculation has numerator `E[M sigma_L]^2` and gives

\[
\mathcal F_2(t)=\frac{t}{V}(a^{\mathsf T}R_ta)D_t.
\tag{13}
\]

For A_S, multiplication by V_D/V removes its source denominator. GKS bounds its remaining source-contracted even moments by those on H, including removal of observations on S, and averaging Q_w preserves the bound. Hence `int sinh(tZ)dnu_A preceq F_2(t)`.

The source-color method and two-mark occupation exponential estimate were already present in [source-occupation-resolvent.md](source-occupation-resolvent.md), equation (2). The determinant-resolvent method also appears in [mixed-rooted-contact-resolvent.md](mixed-rooted-contact-resolvent.md). The four-source reconstruction and its three-plus-one rooted insertion (12) are the additional ingredients here; these inherited mechanisms are not claimed as newly invented.

### Uniform scalar bound and derivative constants

Cauchy--Schwarz in the spin covariance space gives aa^T<=VP. If a is nonzero, testing along a implies A_h=|a|^2/V<=lambda_max(P)<=b_h. For every j>=0,

\[
\frac{a^{\mathsf T}P^{2j}a}{V}\le A_hB_h^j,\qquad
\frac{a^{\mathsf T}P^{2j+1}a}{V}\le B_h^{j+1},\qquad
\operatorname{tr}P^{2j}\le B_h^j\quad(j\ge1).
\]

Using the positive log determinant series therefore proves the coefficientwise bounds

\[
\boxed{\mathcal F_4(t)\preceq3tA_h(1-B_ht^2)^{-5/2},
\qquad \mathcal F_2(t)\preceq tA_h(1-B_ht^2)^{-3/2}.}
\tag{14}
\]

Differentiate these coefficientwise comparisons, which is legitimate unlike differentiating an arbitrary pointwise inequality. At t=1/(2b_h), their derivatives are at most `6 A_h(4/3)^(7/2)<18 A_h` and `(3/2)A_h(4/3)^(5/2)<4 A_h`, respectively. This proves (5). If A_h=0 both occupation variables vanish; no division by A_h is made. Finite graph power series converge on the Gaussian interval used above. Singular P from zero observation weights is handled without an inverse covariance.

## 5. From exponential mass control to unbounded transport

Put lambda=|nu_M-nu_A|. Its mass is 2r and (5), together with exp(z)<=2cosh(z) for z>=0, gives

\[
\int (Z/b_h)\exp(Z/(2b_h))\,d\lambda\le44A_h/b_h\le44.
\tag{15}
\]

For r>0 and q>=1 choose T=2[q+log(64/r)]. Write Y=Z/b_h. On Y<=T the qth moment is at most 2rT^q. Since T>=2(q-1), the function y^(q-1)exp(-y/2) decreases for y>=T. Equation (15) bounds the remaining moment by `44T^(q-1) exp(-T/2)<=rT^q`. This proves (6). The function `r[q+log(64/r)]^q` is increasing for 0<r<=1, so replacing r by delta is valid. At r=0 the two measures agree and the integral is zero.

In a conditional maximal coupling, only the residual positive and negative measures are unmatched. There the occupation variation distance is at most Z_M+Z_A. Apply `(x+y)^q<=2^(q-1)(x^q+y^q)` and integrate the two residual measures to obtain (7). For a mixed product of integer degree q, the absolute value of the corresponding common-record observable is at most Z^q; direct integration against the signed measure proves its moment bound. No number of observations growing with the system size is licensed at a fixed q-dependent constant.

Without integrability, total variation alone would instead allow a factor `(sum h)^q`, which is larger than B_h^(q/2) at critical scales. The improvement in (6) depends on the positive four-source reconstruction, not on changing the normalization of the error after it is estimated.

## 6. A physical nonmeeting application

In the original two-sourced-current experiment both pairs use w and the original V. Let rho(S) be its conditional meeting probability after the first native record. Source transfer on nonmeeting gives

\[
1-\rho(S)=s(S)(1-e_\times(S)),\qquad
\delta=E_Q(1-s)+E_Q[s e_\times],\qquad e<=e_\times.
\tag{16}
\]

Here e_cross includes the first current's independent **even** counts across D-to-S edges. They are retained. This is the finite identity reconstructed in [defect-controlled-native-hole-neutrality.md](defect-controlled-native-hole-neutrality.md), equations (5)--(7), and originally supplied by the equal-status second unit's native boundary interaction proof.

More precisely, after that switch, the complete component K of the second pair on nonmeeting has density relative to s(S)A_S equal to

\[
\alpha(S,K)=
\frac{Z_{H\setminus K}/Z_H}{Z_{D\setminus K}/Z_D}
\prod_{e:K\leftrightarrow S}\operatorname{sech}K_e\le1.
\tag{17}
\]

The numerator is the mixed complete-component exterior factor; the final product enforces zero independent even crossings. Current-partition vertex log-supermodularity proves the inequality. This is an identity of the nonmeeting submeasure, not an identification of the source-switched and physical experiments on meeting configurations.

Write nu_nc for this source-switched image of the joint first-native/second-component record law on physical nonmeeting; the component vertices and occupation mass are unchanged by the switch. It is a positive submeasure of nu_A with mass 1-delta. Therefore `nu_A-nu_nc` has mass delta-bar_ell and is controlled by the same exponential estimate. A looser version of (6) gives

\[
0\le\int Z\,d\nu_A-E_{\rm physical}[1_{\rm nonmeeting}Z]
\le b_h\Psi_1(\delta).
\tag{18}
\]

Take h=w and the deterministic query on all vertices. Pad F_D=G_D(w|D) by zero on S. Since 0<=F_D<=F entrywise,

\[
\int Z\,d\nu_A=\frac1V E_Q\sum_x w_xF_D(x)^2,
\]
\[
0\le A_w-\int Z\,d\nu_A
\le\frac{2\max_xF_x}{V}E_Q\sum_xw_x(F_x-F_D(x))
=2(\max_xF_x)\bar\ell.
\tag{19}
\]

Combining gives a statement in the ORIGINAL physical experiment:

\[
\boxed{
E_{\rm physical}[1_{\rm nonmeeting}\sum_{x\in K_2}w_x]
\ge A_w-2(\max_xF_x)\delta-b_w\Psi_1(\delta).
}
\tag{20}
\]

K_2 is the marked component of the second pair in the full union of the two original sourced currents. It includes unmarked pieces of the first current. It is not the second single-current component or its odd component. On nonmeeting it is disjoint from the first marked union component; the two components are not independent. This distinction prevents using (20) as a positive native-meeting theorem.

## 7. Critical passage and the natural mass scale

All finite results pass to the prescribed critical nearest-neighbor free state at fixed finite w and h. The prior hole theorem proves total-variation convergence of its countable full-record experiments and selected free finite-hole complements. At fixed h every Z is bounded by the finite sum h, so its exponential and fixed moments pass without an additional uniform tail assertion. V, A_h and B_h are finite spin contractions and converge. Alternatively apply bounded truncations and then the uniform estimates above. Only after this passage may w,h grow with N.

No infinite four-source current geometry theorem is needed: (8)--(14) are used only in finite outer graphs, with their limiting inequalities passed through the already constructed M/A records. The physical nonmeeting submeasure is dominated recordwise by nu_A; at a fixed finite record its acceptance (17) converges because each partition ratio is a finite spin tilt on a graph with finitely many vertices removed. This domination gives tightness on the countable record space and passes its mass 1-delta and its occupation expectations. Its physical identification is the same nonmeeting source switch, not an assumption about an arbitrary infinite four-source component. No uniqueness is assumed on all random-domain Gibbs states. The inherited critical passage uses critical Gibbs uniqueness and the d>2 reflected/infrared inputs; their four-dimensional Gaussian limiting theorem is not used.

Now ADD the two-sided power assumption, with fixed constants and fixed 1<p<3/2,

\[
c(1+|x|)^{-p}\le G(x)\le C(1+|x|)^{-p}.
\tag{21}
\]

Let w_(N,x)=f(x/N), for fixed nonzero nonnegative f in C_c^infinity, and h=w_N. Put a_N=N^(3-p). Elementary near/far shell sums and a positive plateau of f give

\[
V_N\asymp N^{6-p},\quad \max F_N\le C_fa_N,
\quad A_{w_N}\asymp a_N,\quad B_{w_N}\asymp a_N^2.
\tag{22}
\]

For B, the upper bound is the support volume times `sum_(|z|<=CN)(1+|z|)^(-2p)=O(N^(3-2p))`; the lower bound retains two positive-plateau sets separated by order N. For A, F_N is at least ca_N on a positive plateau and at most Ca_N everywhere. These are source and lattice sums, not a limiting critical exponent theorem.

Consequently every fixed q>=1 obeys

\[
\boxed{
\int (Z/a_N)^q|\nu_{M,N}-\nu_{A,N}|
\le C_{f,p,q}\delta_N[1+\log(1/\delta_N)]^q.
}
\tag{23}
\]

Use zero at delta_N=0. The same order controls the qth transport cost and all fixed integer-order occupation moment differences. Thus delta_N->0 implies natural-scale moment transport in this **explicitly survival-weighted** random-hole experiment. Neither the power assumption nor delta_N->0 has been proved for the actual model here. At p=3/2 the raw observation bubble instead has an additional log N; this note does not remove that factor or invoke the separate endpoint Gaussianity proof.

Equation (20) gives constants delta_0,eta,c_0>0 such that whenever delta_N<=delta_0 and N is sufficiently large,

\[
\boxed{
P_{\rm physical}(\text{nonmeeting and }\sum_{x\in K_2}w_{N,x}\ge c_0a_N)\ge\eta.
}
\tag{24}
\]

Indeed (20)--(22) give a positive mean of order a_N once delta_0 is sufficiently small. The second moment on nonmeeting is bounded by Ca_N^2, since nu_nc<=nu_A and (5) gives that moment bound. Apply Paley--Zygmund to the mass killed on meeting. This is a conditional growing-scale mass quantile for the original physical union experiment, not for an independently sampled native odd component. It supplies no contradictory estimate forcing those two marked components to meet.

## 8. Evidence and next obstruction

The new finite checker imports the pinned existing spin/current enumeration oracle. An independently constructed four-source measure is projected record by record to the weighted mixed law; source-weighted spin-pair sums independently verify the component-sign identity. Gaussian Wick recursion is compared with coefficients of the determinant-resolvent (12). Current multiplicities are summed in exact zero/positive-even/odd classes, not truncated. Low-degree checks test the general all-order derivation but are not its proof. Missing-survival normalization is retained as a failing negative control. The first moment potential inequality (19) is also checked separately.

The research attempt has not produced the requested independent positive contact mechanism. It has removed the raw volume penalty for the stated weighted occupation observables and identified a physical nonmeeting mass consequence. The remaining task is spatial overlap or a source-preserving comparison converting such mass into physical/native meeting. Treating K_2 in (24) as a native component, ignoring the first-current pieces it includes, or dropping the survival weight in (23) would falsely close that gap. Further applications must prove the needed spatial comparison rather than rename this integrability result as non-Gaussianity.

Review is proof self-review and independent finite oracles, not an independent-agent audit or formal certification. Only Ising 3.3.1 paths are written. Peers are equal-status and read-only. Ordinary local Git transport failed DNS at initialization; any publication uses a refreshed non-forced expected-head update. A complete checkout and the full repository consistency checker are unavailable here; no inventory fallback or changed verification rule is substituted. Central generated registry views are not claimed regenerated. The delivered manifest records actual publication and read-back checks separately.
