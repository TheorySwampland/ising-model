# CKG: component killing, the original Gram square and a martingale envelope

**Unit:** Ising 3.3.5. **Natural-batch candidate:** 67.
**Mathematical authors:** /root and /root/batch59_adoption_resume.
**Status:** author manuscript, zero independent mathematical review votes.
A fresh complete nonauthor review and actual author acceptance remain pending.
The original complete three-dimensional critical non-Gaussian conformal
scaling-limit problem remains **OPEN**.

The component stopping rule below preserves a common-path component-mean
square under the original once-Gram law. Its killed likelihood average has
a continuous positive true-martingale envelope, which gives uniform
all-time maximal tails and moments. The original unstopped exit difference
is retained exactly and remains unpaid. No supermartingale property of the
killed average itself is asserted.

## 1. Original finite model, components and observation

Use the finite loopless zero-field free-boundary pair ferromagnet of MCS:
finite couplings \(J_e\ge0\), full source \(w\ge0\), finite rates \(q_i\ge0\),
\[
G_{ij}=E_0\sigma_i\sigma_j,\qquad F=Gw,\qquad q_iF_i\le w_i.
\tag{CK1}
\]
Keep every original physical vertex. On the full observed set
\(I=\{i:q_i>0\}\), put \(s_i=\sqrt{q_i}\sigma_i\) and
\(q_\Sigma=\sum_{i\in I}q_i<\infty\).
The one actual observation is
\[
O_t=t s+B_t^{\rm raw},\qquad
dO_t=\mathbf m(O_t)\,dt+dW_t,\qquad \mathbf m(z)=E_zs,
\tag{CK2}
\]
where \(W\) is the innovation Brownian motion in the usual completed,
right-continuous original observation filtration \((\mathscr F_t^O)\).
Raw noise and innovation are not identified.

For each complete original component \(C\), let
\[
M_C=\sum_{i\in C}q_i,\quad
R_C(z)=\frac{\zeta_{V\setminus C}(z)}{\zeta_V(z)},\quad
d_C(z)=\mathbf m(z)-\widetilde{\mathbf m}_{V\setminus C}(z),
\]
\[
A=\operatorname{Cov}_0(s),\qquad
B_C=A-\widetilde{\operatorname{Cov}}_{0,V\setminus C}(s).
\tag{CK3}
\]
Here \(\zeta_H(z)=Z_H(\sqrt q\,z)/Z_H(0)\) uses the normalized spin
partition, and complement vectors/matrices are extended by zero.
\(B_C\) is the fixed zero-field deletion matrix, symmetric and entrywise
nonnegative. It need not be positive semidefinite.
The complete observation vector is used even on source-free blocks;
no additional spectral cap is required for this result.

Retain the original complete source-plus-vacuum two-current law \(Q_k\)
from MCS4, including positive even occupations and repeated physical marks.
For active roots \(k\), meaning \(f_k=\sqrt{q_k}F_k>0\), put
\[
T_0=4\sum_{k:f_k>0}f_k^2
       \left\|E_{Q_k}B_C\right\|_{\rm HS}^2,\qquad
g(C,D)=\langle B_C,B_D\rangle_{\rm HS},
\]
\[
\Pi_0(k,C,D)=\frac{4f_k^2}{T_0}Q_k(C)Q_k(D)g(C,D).
\tag{CK4}
\]
Assume at least one active root. Each supported component contains \(k\),
so \(M_C\ge q_k>0\), \(g(C,D)\ge q_k^2>0\), and \(T_0>0\).
Expanding the squared means proves \(\sum_{k,C,D}\Pi_0(k,C,D)=1\).
Every ordered matrix entry and every diagonal is retained.
There is only the original single factor \(g\).

Let \(\mathscr C\) be the finite union of component supports over the active
roots. If current counts or source labels are additionally retained in an
initial record, first sum them according to their original conditional law.
The objects used here depend only on \(k,C,D\), so this leaves CK4 unchanged.
No independence of \(C,D\) under \(\Pi_0\) is claimed.

All components will be evaluated on the same actual path \(O\).
An auxiliary initial draw \(U=(k,C,D)\sim\Pi_0\), independent of that path's
original spin and raw noise, may be used to interpret conditional
expectations. Integrating over this draw is a finite deterministic sum of
path functionals; it does not change the actual output law.

## 2. Component first positive returns

Fix one deterministic real \(p>1\) for the entire construction and set
\(c_p=p(4p-1)\).
For every \(C\in\mathscr C\), define
\[
J_C(t)=\int_0^t\|d_C(O_u)\|^2\,du,\qquad
H_C(t)=J_C(t)-\frac{M_Ct}{4p-1},
\]
\[
\sigma_C=\inf\{t>0:H_C(t)\ge0\},\qquad
I_C(t)=\mathbf1_{\{t<\sigma_C\}}.
\tag{CK5}
\]
The symbol \(J_C(t)\) here denotes an integrated score energy, not a
coupling or the static cubic trace denoted \(J_C\) in other manuscripts.
The stopping rule depends on \(C,p\) and the original path, not on a
second component or on the root by which \(C\) was sampled.

**Lemma 1.** Each \(\sigma_C\) is an \(\mathscr F^O\)-stopping time and
\[
0<\sigma_C<\infty\quad\hbox{almost surely},\qquad
H_C(t\wedge\sigma_C)\le0\quad(t\ge0).
\tag{CK6}
\]
These statements can hold simultaneously for all \(C\in\mathscr C\).

**Proof.** Zero field gives \(d_C(0)=0\). The score is smooth and \(O\)
continuous, so \(J_C(t)=o(t)\) almost surely at zero. Since \(M_C>0\),
\(H_C(t)/t\to-M_C/(4p-1)<0\). Every path in this event has a positive
initial interval with \(H_C<0\).
For the stopping-time property, use the decreasing sequence
\(\inf\{t\ge1/n:H_C(t)\ge0\}\). Continuity makes each a stopping time
through the maximum on each compact interval. Their decreasing limit
equals CK5; right continuity of the filtration makes the limit a stopping
time, including a possibly empty hit set.

The finite-alphabet argument in MCS20–21 applies separately to each
component. Almost surely \(O_t/t\to s\). The original posterior identifies
this observed signal, while the induced-complement posterior identifies
its restriction, because both finite priors have strictly positive weights
on their own observed signal alphabets. The complement prior need not
equal the actual marginal prior outside \(C\).
Thus \(d_C(O_t)\to s\mathbf1_C\) and
\(J_C(t)/t\to M_C\). It follows that
\[
\frac{H_C(t)}t\longrightarrow M_C\left(1-\frac1{4p-1}\right)>0.
\]
Together with the initial negative interval, this proves a finite positive
first return. Continuity gives \(H_C(\sigma_C)=0\) and negativity before it,
hence CK6. The collection of components is finite. \(\square\)

No common deterministic lower bound or uniform time moment follows.
For \(C,D\in\mathscr C\) on original support, put
\[
\tau_{CD}=\sigma_C\wedge\sigma_D,\qquad
\theta_{CD}(t)=t\wedge\tau_{CD}.
\tag{CK7}
\]
At this time the sum of the two component budgets is nonpositive:
\[
c_p[J_C(\theta_{CD})+J_D(\theta_{CD})]
-p(M_C+M_D)\theta_{CD}\le0.
\tag{CK8}
\]
The new pair time is no later than the MCS first positive return of
\(J_C(t)+J_D(t)-(M_C+M_D)t/(4p-1)\): that sum is strictly negative before
\(\tau_{CD}\). Restoring component factorization may therefore use an
earlier window; no enlargement of the old pair window is claimed.

## 3. Same-path pair exponent and stopped moment

For every fixed original pair write
\[
K_{CD,t}=R_C(O_t)^2R_D(O_t)^2,\quad
Y_{CD,t}=\|d_C(O_t)\|^2+\|d_D(O_t)\|^2,\quad
h_{CD,t}=\langle d_C(O_t),d_D(O_t)\rangle.
\tag{CK9}
\]
The exact MCS9–12 identity on the same original innovation is
\[
\frac{dK_{CD,t}^p}{K_{CD,t}^p}
=a_{CD,p}(t)\,dt-2p(d_C+d_D)\cdot dW_t,
\]
\[
a_{CD,p}=-p(M_C+M_D)+p(2p-1)Y_{CD}+4p^2h_{CD}
\le-p(M_C+M_D)+c_pY_{CD}.
\tag{CK10}
\]
Only \(2h_{CD}\le Y_{CD}\) is used; no sign or independence of the two
scores is imposed.
Define the associated exponential
\[
\mathcal E_{CD,t}^{(p)}
=\exp\left\{-2p\int_0^t(d_C+d_D)\cdot dW
            -2p^2\int_0^t\|d_C+d_D\|^2\,du\right\}.
\tag{CK11}
\]
For each fixed finite model, \(|d_{C,i}|\le2\sqrt{q_i}\), so the squared
stochastic-integral coefficient is at most \(64p^2q_\Sigma\).
Novikov on any finite interval \(0\le t\le T\) is bounded by
\(\exp(32p^2q_\Sigma T)<\infty\). Thus CK11 is a continuous positive true
martingale in the original observation filtration on each finite horizon.
This finite-model legality bound does not enter any uniform conclusion below.

The exact exponential solution and CK8 give, simultaneously in \(t\),
\[
K_{CD,\theta_{CD}(t)}^p
\le\mathcal E_{CD,\theta_{CD}(t)}^{(p)},\qquad
E_{\rm actual}K_{CD,\theta_{CD}(t)}^p\le1.
\tag{CK12}
\]
The second assertion is bounded optional sampling of the true martingale.
Equivalently it holds conditionally on the supported initial \(U\).
On alive paths \(t<\tau_{CD}\), the stopped and actual values agree; on
exited paths the killed variable is zero. Therefore the more useful
pathwise inequality is
\[
K_{CD,t}^p I_C(t)I_D(t)
\le\mathcal E_{CD,t\wedge\tau_{CD}}^{(p)}.
\tag{CK13}
\]
The nonzero right side is retained after killing.
There is no comparison here between unstopped \(K_{CD,t}\) and
\(K_{CD,\tau_{CD}}\) on exited paths.

## 4. Restored original Gram square

For each active root define the matrix-valued path functional
\[
V_k(t)=E_{Q_k}\!\left[
 R_C(O_t)^2B_C I_C(t)\right],
\]
\[
\mathcal G_t
=E_{\Pi_0}[K_{CD,t}I_C(t)I_D(t)].
\tag{CK14}
\]
Here \(E_{\Pi_0}\) averages only the initial components and root, not the
actual observation path. Since the killing indicator factors by \(C,D\),
the unchanged once-Gram weight gives the exact pathwise identity
\[
\boxed{\quad
\mathcal G_t=\frac4{T_0}\sum_{k:f_k>0}f_k^2
                         \|V_k(t)\|_{\rm HS}^2\ge0.
\quad}
\tag{CK15}
\]
Indeed the Hilbert–Schmidt square expands as a finite
\(Q_k(C)Q_k(D)\) sum with the coefficient
\(\langle B_C,B_D\rangle=g(C,D)\).
No extra factor \(g\), no additional normalization, and no output
independence has been introduced. All diagonal matrix entries remain.
This is a full-path identity; \(V_k(t)\) has not been shown to be a
function of \(O_t\) alone.

The matrices \(V_k\) are adapted and càdlàg, continuous between the finitely
many component death times. At a death time, their jumps are sums of
\(-Q_k(C)R_C(O_t)^2B_C\) over components dying at that time.
Every entry therefore decreases across the jump, including simultaneous
deaths, and stays nonnegative. Consequently
\[
\Delta\|V_k(t)\|_{\rm HS}^2\le0,\qquad \Delta\mathcal G_t\le0.
\tag{CK16}
\]
This conclusion uses entrywise nonnegativity, not \(B_C\succeq0\).
It concerns jumps only; no drift sign or monotonicity between deaths is
inferred. In particular, CK16 is not a proof that \(\mathcal G\) is a
supermartingale.

## 5. Continuous martingale envelope and maximal bounds

Define, on the original observation filtration,
\[
\mathcal M_t
=E_{\Pi_0}\mathcal E_{CD,t\wedge\tau_{CD}}^{(p)}.
\tag{CK17}
\]
The finite deterministic coefficients in this sum are exactly the
probabilities CK4. Each stopped summand is a continuous positive true
martingale on every finite horizon. Thus \(\mathcal M\) is a continuous
positive true martingale with \(\mathcal M_0=1\) and \(E\mathcal M_t=1\).
The components being driven by the same path does not affect linearity of
conditional expectation. Extra count records need no infinite-mixture
interchange because they were first merged into their finite components.

Convexity of \(x^p\) under the probability \(\Pi_0\), followed by CK13, gives
the simultaneous pathwise envelope
\[
\boxed{\quad
\mathcal G_t^p
\le E_{\Pi_0}[K_{CD,t}^p I_C(t)I_D(t)]
\le\mathcal M_t,\qquad t\ge0.
\quad}
\tag{CK18}
\]
In particular, \(E\mathcal G_t^p\le1\) and \(E\mathcal G_t\le1\)
for each deterministic finite \(t\).

For every \(0\le T<\infty\) and every \(u>0\), the nonnegative martingale
maximal inequality yields
\[
P_{\rm actual}\!\left(\sup_{0\le t\le T}\mathcal G_t\ge u\right)
\le\min\{1,u^{-p}\}.
\tag{CK19}
\]
For clarity, the needed martingale inequality follows by stopping
\(\mathcal M\) at its first crossing of \(u^p\), capped at \(T\);
bounded optional sampling and nonnegativity give
\(u^pP(\sup_{t\le T}\mathcal M_t\ge u^p)\le1\).
Continuity of \(\mathcal M\) supplies the crossing value.
CK18 then implies CK19 even if the càdlàg killed average reaches a
supremum only as a left limit.

Let \(S=\sup_{t\ge0}\mathcal G_t\), a measurable random variable since
\(\mathcal G\) is càdlàg. Increasing finite horizons and, if necessary,
approaching a threshold from below extend CK19 to \(T=\infty\).
For every \(0<r<p\), integration of this tail gives
\[
\boxed{\quad
P(S\ge u)\le\min\{1,u^{-p}\},\qquad
E S^r\le 1+r\int_1^\infty u^{r-p-1}\,du
       =\frac{p}{p-r}.
\quad}
\tag{CK20}
\]
These constants are independent of graph size, \(q_\Sigma\), source,
individual rates, couplings and time horizon within the stated finite class.
The \(r=p\) endpoint is not asserted. No uniform integrability of
\(\mathcal M\) at infinite time or equality \(E\mathcal M_\infty=1\) is used.
There is one process for each chosen \(p\); changing \(p\) changes the
component stopping rules.

In each fixed finite model every \(\sigma_C\) is finite and there are only
finitely many relevant components. Thus \(\mathcal G_t=0\) for all
sufficiently large path-dependent \(t\), almost surely. CK20 also gives
\(\mathcal G_t\to0\) in \(L^r\) for each \(0<r<p\) in that fixed model,
by domination with \(S^r\). This does not supply a uniform killing time.

## 6. Exact original exit difference

Set \(W_k(t)=E_{Q_k}[R_C(O_t)^2B_C]\), without killing. The original
pathwise Gram average and its exact difference are
\[
\mathcal G_t^{\rm full}=E_{\Pi_0}K_{CD,t}
=\frac4{T_0}\sum_k f_k^2\|W_k(t)\|_{\rm HS}^2,
\]
\[
\boxed{\quad
\mathcal G_t^{\rm full}-\mathcal G_t
=E_{\Pi_0}[K_{CD,t}(1-I_C(t)I_D(t))]
=E_{\Pi_0}[K_{CD,t}\mathbf1_{\{\tau_{CD}\le t\}}]\ge0.
\quad}
\tag{CK21}
\]
This identity is before actual-output expectation. That expectation leaves
the original deterministic-time \(K_t\)-weighted exit fee.
Equivalently, \(D_k=W_k-V_k\) is entrywise nonnegative and
\(\|W_k\|^2-\|V_k\|^2=2\langle V_k,D_k\rangle+\|D_k\|^2\).
None of these nonnegative difference terms is bounded by CK20.

At a deterministic time, the joint original density factor is still
\(p_tK_{CD,t}=e^{-t(M_C+M_D)}(p^0_{C,t})^2(p^0_{D,t})^2/p_t^3\).
Displaying the killed average with endpoint integration requires the
conditional path survival probability
\(P(t<\sigma_C\wedge\sigma_D\mid O_t=z)\).
Pathwise factorization of \(I_CI_D\) does not imply factorization of these
conditional endpoint probabilities: both deaths use the same path.
No density \(p_{\sigma_C}\), endpoint-only killed square, independent
observations, or original unstopped budget is inferred.

If there is no active root, \(T_0=0\) and the corresponding unnormalized
Gram expression is zero. The normalized quantities in CK4 and CK14–21
are then not formed. Zero observation rates on other vertices cause no
illegal division and remain part of the original graph.

## 7. Provenance, actual authorship and remaining work

The direct mathematical predecessor is the actually accepted MCS package.
MCS supplies the original component/Gram law and same-path likelihood
equations, exact power drift and finite-alphabet posterior limit.
Its earlier SLP/RP/current priorities remain unchanged.
The new steps here are the component-specific positive-return rule and
minimum pair time, the resulting full-path square with component killing,
the common continuous martingale envelope, and its all-time maximal bounds.
The component stopping-time proof and finite mixture arguments have been
written out; no recursive ancestor proof replay is claimed.

Root proposed the componentwise factorization and the finite-pair
martingale envelope, Jensen and maximal-tail interface.
The writing author /root/batch59_adoption_resume checked the stopping-time
and pair compensation details, common-filtration envelope, jumps and
all-time moment proof, and formed this manuscript. Both are mathematical
authors and supply zero independent votes. A different actual nonauthor
must judge the formally frozen result.

No STPL two-port extension or independent review is imported into this
manuscript. CEA and THC are separate results, not mathematical inputs here.
The unchanged positive exit difference CK21, the full moving signed
Hessian/remainder, the original positive-time relative fourth budget and
the complete three-dimensional critical non-Gaussian conformal limit
remain OPEN. In particular the all-time bound controls the killed
quantity, which eventually vanishes in each fixed finite model.

All mathematical work is hand analysis. No mathematical program,
enumeration, simulation, CAS or old mathematical checker is used.
Python through uv is reserved for text, JSON, paths, bytes, hashes and time.
Only new files in this component-killing directory and its formation
controls are written; frozen MCS files and other units remain unchanged.
AGENTS2 is not read. Final full author reads, freezing and actual
external handoff must precede the fresh complete nonauthor review;
none is presigned at this manuscript save.
