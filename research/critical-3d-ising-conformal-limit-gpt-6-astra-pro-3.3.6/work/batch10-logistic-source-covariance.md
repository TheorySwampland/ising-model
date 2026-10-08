# B10: logistic source covariance, a proved source class, and a physical boundary

Unit: Ising 3.3.6. Developer: query contributor. Complete nonparticipant review by the energy contributor: **PASS**, LC1–LC25, with no mathematical revision. All B9 files remain frozen.

This manuscript keeps the actual Ising source functions and proves their required bounded-observation covariance sign for a source with one dominant weight. It also disproves the stronger assertion for all odd bounded observations, using a connected finite free path and its original uniform source. The counterexample does not refute the fixed weak, source-aligned linear logistic channel: an exact upper bound shows that channel has strictly negative source covariance on the same long-path family.

## 1. Original source and the particular open claim

Use a finite free zero-field pair ferromagnet with nonnegative couplings, two independent original replicas \(\sigma,\tau\), and a nonzero nonnegative source \(w\). Set
\[
X=\sum_xw_x\sigma_x,\quad X'=\sum_xw_x\tau_x,\quad
C=EX^2,\quad q=\sigma\tau,
\]
\[
m=E(X^2/C\mid q),\quad d=E(XX'/C\mid q),\quad
f=m+d,\quad g=m-d,\quad
\delta=1-E(fg).
\tag{LC1}
\]
The reviewed allocation law is associated and satisfies the lattice condition; \(f\) is increasing, \(g\) decreasing, and \(d\) increasing. Global allocation flip makes \(m,fg\) even and \(d\) odd.

For any odd function \(h(q)\in[-1,1]\), use the normalized bit
\[
P(Y=y\mid q)=\frac{1+yh(q)}2,\qquad b_h=E[d\,h(q)].
\]
Parity alone gives
\[
E(m\mid Y=y)=1,\quad E(d\mid Y=y)=yb_h,\quad
\boxed{\operatorname{Cov}(f,g\mid Y=y)=b_h^2-\delta.}
\tag{LC2}
\]
No posterior lattice condition is assumed in this identity.

For the particular LD channel, let
\[
s_i=(EX\sigma_i)^2/C,\quad
M_{ij}=u_iu_jG_{ij}^2,\quad 0\preceq M\preceq I,\quad
A=\sum_i u_i^2s_i^2>0,
\]
\[
T=\frac1{\sqrt A}\sum_i u_i^2s_iq_i,\qquad
h(q)=\tanh(T/3).
\tag{LC3}
\]
All strengths are nonnegative. The reviewed [LD proof](low-dimensional-allocation-observation.md) gives \(b_h\ge2\sqrt A/9\). The general desired sign in (LC2) for this particular channel is still open.

## 2. A dominant source gives the full covariance sign

Fix a site \(o\) such that
\[
w_o\ge\sum_{x\ne o}w_x.
\tag{LC4}
\]
Then \(X\sigma_o\ge0\) for every spin configuration, including ties. In the two-copy law,
\[
q_o d(q)
=E[(X\sigma_o)(X'\tau_o)/C\mid q]\ge0.
\]
Consequently
\[
E|d|=E[dq_o]=\frac{(EX\sigma_o)^2}{C}=s_o.
\tag{LC5}
\]
This is a special feature of the original quadratic source. It does not follow from abstract density symmetry.

For completeness, the reviewed one-coordinate deficit bound is
\[
\delta\ge s_o^2.
\tag{LC6}
\]
Indeed allocation spin flip gives fair \(q_o\), \(E(m\mid q_o)=1\), and \(E(d\mid q_o)=s_oq_o\). Pinning one allocation coordinate preserves the lattice condition and hence the nonpositive covariance of increasing \(f\) and decreasing \(g\). Since \(fg\) is even, \(E(fg\mid q_o)=Efg=1-\delta\). The conditional covariance inequality is precisely (LC6).

For every odd bounded \(h\), whether or not it is increasing,
\[
\boxed{
|b_h|\le E|d|=s_o,\qquad
\operatorname{Cov}(f,g\mid Y=y)=b_h^2-\delta\le0.
}
\tag{LC7}
\]
In particular the LD channel satisfies
\[
\boxed{\delta\ge b_{1/3}^2\ge\frac4{81}A}
\quad\text{under (LC4).}
\tag{LC8}
\]
This covers every nonnegative source supported on one or two physical sites, on any finite graph with arbitrary ferromagnetic background interactions: choose a site of largest source weight. It does not restrict the graph to those source sites.

There is a useful graph-dependent sufficient variant. Let \(C_o^{(2)}\) be the variance of \(\sum_{x\ne o}w_x\sigma_x\) in the free Ising model on the graph with \(o\) deleted, with all remaining couplings doubled. If
\[
w_o^2\ge C_o^{(2)},
\tag{LC9}
\]
the same conclusions hold. Given complete allocation, the two color domains have independent free Ising laws at doubled coupling. The variance in the domain containing \(o\) is at least \(w_o^2\) by nonnegative correlations; the other domain's variance is at most \(C_o^{(2)}\) by ferromagnetic domain monotonicity. Their difference is \(C d\) with the sign \(q_o\), proving (LC5). Since \(C_o^{(2)}\le(\sum_{x\ne o}w_x)^2\), (LC9) includes (LC4). This graph-dependent version is stated as a finite-volume sufficient condition; no infinite doubled-coupling specification is being assumed.

## 3. A quantitative failure-of-dominance residual

For an arbitrary source and site \(o\), put
\[
F_o=EX\sigma_o,\quad
\rho_o=E[(q_od)_-],\quad
\varepsilon_o=E[(X\sigma_o)_-].
\]
The exact identity and conditional Jensen bound are
\[
E|d|=s_o+2\rho_o,\qquad
0\le\rho_o\le\frac{2\varepsilon_o(F_o+\varepsilon_o)}{C}.
\tag{LC10}
\]
For the second statement, use independent copies \(W=X\sigma_o\), \(W'=X'\tau_o\). Then
\(E(WW')_-=2EW_+EW_-=2(F_o+\varepsilon_o)\varepsilon_o\).
Thus, for every odd bounded bit,
\[
b_h^2-\delta
\le 4s_o\rho_o+4\rho_o^2-(\delta-s_o^2).
\tag{LC11}
\]
The final parenthesis is nonnegative by (LC6). One may also use the deterministic estimate
\[
\varepsilon_o\le
\left(\sum_{x\ne o}w_x-w_o\right)_+.
\]
This provides an explicit near-dominance error, not a scale-uniform estimate for a diffuse source.

For a full Gaussian spatial source with an increasing radius, its largest weight does not dominate the sum of the remaining weights. The deterministic error above is therefore not small. No argument here proves that the actual \(\varepsilon_o\) or \(\rho_o\) vanishes at the required scale. Consequently (LC8) has not been extended to the intended diffuse macroscopic source.

## 4. A stronger generic covariance claim is false in the actual model

Consider the stronger candidate
\[
(E|d|)^2\le\delta.
\tag{LC12}
\]
It is equivalent to \(b_h^2\le\delta\) for every odd \(|h|\le1\): the upper bound follows from \(|b_h|\le E|d|\), and \(h=\operatorname{sign}d\), with sign zero defined to be zero, attains equality. This maximizing \(h\) is also increasing, since \(d\) is increasing. We now give a rigorous finite-path counterexample family to (LC12).

Take the free path \(1,\ldots,N\), uniform coupling \(J>0\), and the original uniform source \(X_N=\sum_{i=1}^N\sigma_i\). Put
\[
t=\tanh J\in(0,1),\quad
p=\frac{1+t^2}{2},\quad r=1-p,\quad
a=\tanh(2J)=\frac{2t}{1+t^2},\quad
\chi=\frac{1+t}{1-t}.
\tag{LC13}
\]
The actual \(q\) chain has independent edge signs \(q_iq_{i+1}\) with stay probability \(p\), and an independent fair initial sign. Given \(q\), the conditional spin coupling is \(2J\) within a constant-color run and zero between runs. These are the exact original two-replica laws, as in the independently reviewed [chain calibration](physical-even-mode-calibration.md).

If a run has length \(\ell\), its source variance is
\[
A_t(\ell)
=\ell+2\sum_{j=1}^{\ell-1}(\ell-j)a^j
=\chi^2\ell-\beta_t(1-a^\ell),\qquad
\beta_t=\frac{2a}{(1-a)^2}.
\tag{LC14}
\]
Here \(\beta_t\) is just a reward coefficient, not inverse temperature. In particular
\(0\le A_t(\ell)\le\chi^2\ell\).
Cross-run conditional spin correlations vanish. Therefore, if the finite path's runs have lengths \(\ell_1,\ldots,\ell_K\) and signs \(\eta_j\),
\[
\boxed{D_N:=C_Nd_N=\sum_{j=1}^K\eta_j A_t(\ell_j).}
\tag{LC15}
\]
The run signs alternate. The last run may be truncated by the path endpoint.

### 4.1. Independent-cycle central limit theorem, with its boundary justified

Extend the edge process indefinitely to the right. Its full run lengths \(L_j\) are independent geometric variables:
\[
P(L_j=\ell)=r p^{\ell-1},\qquad \ell\ge1.
\]
Group adjacent runs into cycles with
\[
S_j=L_{2j-1}+L_{2j},\qquad
R_j=A_t(L_{2j-1})-A_t(L_{2j}).
\]
The pairs \((S_j,R_j)\) are iid, with
\[
ES_j=2/r,\quad ER_j=0,\quad
\operatorname{Var}R_j=2\operatorname{Var}(A_t(L)).
\tag{LC16}
\]

The moments required for an explicit calculation are
\[
\operatorname{Var}L=\frac p{r^2},\quad
Ea^L=\frac{ra}{1-pa},\quad
Ea^{2L}=\frac{ra^2}{1-pa^2},\quad
E(La^L)=\frac{ra}{(1-pa)^2}.
\]
Substitution gives
\[
\operatorname{Cov}(L,a^L)=-\frac{t}{1+t^2},\quad
\operatorname{Var}(a^L)=\frac{t^2(1-t)^2}{(1+t^2)^2},
\]
\[
\boxed{\operatorname{Var}(A_t(L))
=\frac{2(1+4t+5t^2)}{(1-t)^4}.}
\tag{LC17}
\]
All these quantities are finite at each fixed \(t<1\).

Let \(K_N\) be the number of complete cycles by site \(N\). The law of large numbers gives \(K_N/N\to r/2\). The iid central limit theorem applies to the rewards summed up to \(\lfloor rN/2\rfloor\). Replacing that deterministic index by \(K_N\) costs \(o_P(\sqrt N)\): on \(|K_N-rN/2|\le\epsilon N\), Kolmogorov's maximal inequality applied to the forward and backward reward increments bounds the probability of a discrepancy exceeding \(\zeta\sqrt N\) by a constant times \(\epsilon/\zeta^2\). First let \(N\) grow, then \(\epsilon\) decrease. This argument does not assume independence between the reward and cycle length.

The unfinished cycle consists of at most one preceding complete run and the present partial run. The present run's age has geometric tail bounded by \(p^{k-1}\). Conditional on that age and a preceding flip, the preceding run length has the same geometric tail, truncated if it meets the left boundary. The sum of these two lengths consequently has a uniform exponential tail, and (LC14) bounds the unfinished reward by \(\chi^2\) times that sum. Its second moment is bounded uniformly in \(N\), at fixed \(t\). This proves that the finite-path endpoint remainder is \(o_P(\sqrt N)\). The independent initial sign only multiplies the whole reward and does not change its limiting centered normal law.

It follows that
\[
\frac{D_N}{\sqrt N}\ \Longrightarrow\
\mathcal N\!\left(0,r\operatorname{Var}(A_t(L))\right).
\]
The original source variance is \(C_N=\chi N+O_t(1)\), hence
\[
\boxed{
\sqrt N\,d_N\ \Longrightarrow\ \mathcal N(0,v_t),
\qquad v_t=\frac{1+4t+5t^2}{1-t^2}.}
\tag{LC18}
\]

### 4.2. Absolute first moment and a strict finite-model contradiction

The reviewed chain calculation gives
\[
N\delta_N\longrightarrow
k_t:=\frac{1+4t+t^2}{1-t^2},\qquad
N\operatorname{Var}(m_N)\longrightarrow\frac{4t^2}{1-t^2}.
\]
The exact physical identity \(Ed_N^2=\delta_N+\operatorname{Var}(m_N)\) therefore gives
\(NEd_N^2\to v_t\). In particular \(\sqrt N\,d_N\) is uniformly integrable in absolute first moment. Combining this with (LC18) proves
\[
\sqrt N\,E|d_N|\longrightarrow\sqrt{2v_t/\pi},\qquad
\boxed{
\frac{(E|d_N|)^2}{\delta_N}
\longrightarrow
\frac2\pi\frac{1+4t+5t^2}{1+4t+t^2}.}
\tag{LC19}
\]
This uses the previously proved second-moment asymptotics once; no new numerical approximation to the source law is involved.

Set \(t=9/10\), equivalently \(J=\tfrac12\log19\). The last limit is
\[
\frac{1730}{541\pi}>1,
\tag{LC20}
\]
since \(\pi<22/7\) and \(1730\cdot7>541\cdot22\). Thus **every sufficiently long finite path at this fixed coupling** violates (LC12). This is a rigorous eventual finite-family counterexample; no explicit smallest path length is claimed.

For \(h_N=\operatorname{sign}d_N\), the normalized bit in (LC2) is a legitimate odd increasing observation and has
\[
\operatorname{Cov}(f_N,g_N\mid Y=y)
=(E|d_N|)^2-\delta_N>0
\]
on those finite paths. If a smooth kernel is desired, for each such fixed path,
\(h_{N,\lambda}=\tanh(\lambda d_N)\) tends boundedly to \(\operatorname{sign}d_N\). Therefore the strict inequality persists at a sufficiently large finite \(\lambda\). This is a logistic function of the **nonlinear source predictor** \(d_N\), not the fixed weak linear statistic in (LC3).

## 5. The proposed harmonic intermediate bound also fails physically

The actual source has \(m>0\), for instance from its conditional diagonal variance contribution, and \(Em=1\). Cauchy–Schwarz yields
\[
(E|d|)^2
=\left(E\frac{|d|}{\sqrt m}\sqrt m\right)^2
\le E\frac{d^2}{m}.
\]
Consequently the same finite paths disprove
\[
E[d^2/m]\le\delta.
\tag{LC21}
\]
Since \(fg=m^2-d^2\), they equivalently satisfy
\[
E[fg/m]<Efg.
\tag{LC22}
\]
These are counterexamples in the original physical source class, not examples satisfying only abstract FKG or moment axioms. They do not disprove every constant comparison with \(\delta\).

## 6. The original weak linear logistic channel survives this calibration

A simple companion to the LD lower bound is an exact upper bound. For its nonnegative aligned linear \(T\), let \(B(s)=E[d\mathbf1_{\{T>s\}}]\ge0\). The same tail formula as LD8 gives
\[
b_\theta=2\theta\int_0^\infty
\operatorname{sech}^2(\theta s)B(s)\,ds
\le2\theta\int_0^\infty B(s)\,ds
=\theta E(dT)=\theta\sqrt A.
\]
Together with LD9,
\[
\boxed{\theta(1-3\theta^2)\sqrt A\le b_\theta\le\theta\sqrt A}
\quad(0\le\theta<1/\sqrt3).
\tag{LC23}
\]
The upper inequality is valid for all \(\theta\ge0\). It needs no pointwise assertion about the sign of \(dT\).

For the same length-\(N\) path, choose the entire path as observation set and the explicit strengths
\[
u_i^2=B_t^{-1},\qquad
B_t=\sum_{k\in\mathbb Z}t^{2|k|}
=\frac{1+t^2}{1-t^2}.
\]
Every finite row sum of \(c_{ij}=t^{2|i-j|}\) is at most \(B_t\), so this choice satisfies \(\|D_ucD_u\|_{\mathrm{op}}\le1\). Write
\(F_i=\sum_{j=1}^Nt^{|i-j|}\).
Its deviation from \(\chi\) has a summable boundary bound. Thus
\[
\sum_{i=1}^NF_i^4=\chi^4N+O_t(1),\qquad
NA_N\longrightarrow\chi^2/B_t.
\]
Combining with the deficit limit,
\[
\frac{A_N}{\delta_N}
\longrightarrow
\frac{(1+t)^4}{(1+t^2)(1+4t+t^2)}
\le\frac43.
\tag{LC24}
\]
The final inequality follows after clearing denominators from
\[
4(1+t^2)(1+4t+t^2)-3(1+t)^4
=(1-t)^2(t^2+6t+1)\ge0.
\]
Therefore the particular LD channel at \(\theta=1/3\) obeys
\[
\boxed{\limsup_{N\to\infty}
\frac{b_{1/3,N}^2}{\delta_N}\le\frac4{27}<1.}
\tag{LC25}
\]
For each fixed \(0<t<1\), its source covariance is strictly negative on every sufficiently long path with this stated normalization. No joint channel central limit theorem is needed for this separation. In particular the counterexample of (LC20) does not test the unresolved channel by silently replacing its statistic or strength.

## 7. Scope, provenance, and next gap

The dominant-source theorem and the residual (LC10)–(LC11) keep the original model and source. The elementary dominance condition and pointwise sign pass directly to the actual critical free state for a fixed nonnegative summable source: \(X\) is bounded, the pointwise source inequality survives, and the reviewed allocation pinning identity gives (LC6). The resulting LD consequence is at each fixed finite observation window. The graph-dependent doubled-coupling criterion (LC9) is only asserted at its stated finite scope.

The path counterexample is connected, uses positive source weight at every site, and includes no vacuum component amplification. A free path embeds as an induced path in the cubic lattice but lacks the surrounding lattice edges, and its coupling \(J=\tfrac12\log19\) is not the prescribed critical cubic experiment. Hence it refutes universal stronger covariance statements, not the original three-dimensional proposition or the fixed LD channel in its intended setting.

The chain's even-variance and original-deficit limits are inherited from the separately reviewed earlier calibration. The new work here is the odd run-reward central limit theorem, its absolute-moment consequence and physical covariance counterexample, the dominant-source covariance proof, the explicit residual, and the distinction from the weak linear logistic channel. Root suggested checking the stronger absolute-source and harmonic candidates and separately suggested distinguishing the fixed weak channel by a joint CLT; the proof of that distinction here instead uses (LC23) and exact first-row asymptotics. This development interaction is disclosed and is not an independent-review vote. The energy contributor's [complete nonparticipant review](../msg/batch10-logistic-source-review.md) passed LC1–LC25 at mathematical freeze SHA256 1e7231e2339dbfd3033a29d404cfc7c7a1db847b5ce05595c615839e2a5c9fe8, with no mathematical revision. Its earlier LD development and chain-input review are disclosed as shared background, not participation in this new proof. The review also records the coordinator's withdrawn auxiliary-moment objection: independent reconstruction confirmed the original LC17 formulas, and no manuscript correction occurred.

No generic graph sweep, repeated posterior-face test, or new numerical model test was used. The uniform bound \(\delta\ge cA\) for diffuse original sources, the sign of (LC2) for the fixed weak aligned channel on general connected models, and the intended macroscopic Gaussian-source application remain unresolved.
