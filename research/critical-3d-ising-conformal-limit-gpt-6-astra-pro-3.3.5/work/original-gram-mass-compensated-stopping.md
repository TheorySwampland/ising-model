# Mass-compensated stopping under the original Gram and output laws

**Unit:** Ising 3.3.5. **Date:** 2026-10-13 UTC.
**Mathematical authors:** /root and /root/resume_slp_reception.
**Writing author:** /root/resume_slp_reception.
**Status:** new finite analytical author manuscript, **zero independent
review votes**. Root's direction and author-side checks supply zero
independent votes. The earlier SLP review is a review of that frozen
predecessor, not a review of this extension. A fresh complete nonauthor
review is required before adopting this manuscript.
The original three-dimensional critical non-Gaussian conformal full
scaling-limit problem remains **OPEN**.

SLP proved a stopped first-moment bound by discarding a favorable
negative mass term in the exact original-output likelihood drift.
Here that term is retained. For every real \(p\ge1\), set
\(c_p=p(4p-1)\). With the original component pair and observation
experiment kept unchanged, the resulting \(p\)-moment bound has the
same exponential budget coefficient as its uncompensated version,
but permits a later stopping time. More significantly, a separately
defined **first positive return** gives a nontrivial random window at
zero budget:
\[
 \mathbf E[K_{t\wedge\sigma^+_{p,0}}^p\mid U]\le1,
 \qquad 0<\sigma^+_{p,0}<\infty\quad\text{almost surely}
                                                               \tag{MCS1}
\]
for each fixed finite nondegenerate model and each finite \(t\ge0\).
The positivity and finiteness concern a random window in each fixed
model. No common deterministic window or paid original weighted exit
term is inferred.

## 1. Exact finite setting and unchanged initial law

Use a finite loopless graph \(\Lambda\), finite pair couplings
\(J_e\ge0\), free boundary and zero-field spins \(\sigma_i\in\{-1,1\}\).
Retain the full finite source and original observation rates:
\[
 X=\sum_xw_x\sigma_x,\quad w_x\ge0,\qquad
 G_{ij}=E_0\sigma_i\sigma_j,\quad F=Gw,\qquad
 q_i\ge0,\quad q_iF_i\le w_i .                              \tag{MCS2}
\]
The observation space is all of \(I=\{i:q_i>0\}\), including any
source-free blocks. Put \(s_i=\sqrt{q_i}\sigma_i\) on \(I\),
\(q_\Sigma=\sum_{i\in I}q_i<\infty\), and use normalized partitions
\[
 Z_V(h)=2^{-|V|}\sum_{\sigma_V}
 \exp\left(\sum_{e\subset V}J_e\sigma_e+\sum_{i\in V}h_i\sigma_i\right),
 \qquad Z_\varnothing=1.
\]
Physical fields are \(h_i=\sqrt{q_i}z_i\) on \(I\) and zero elsewhere.
For a complete original current component \(C\), set
\[
 \zeta_V(z)=Z_V(h)/Z_V(0),\qquad
 R_C(z)=\zeta_{\Lambda\setminus C}(z)/\zeta_\Lambda(z),\qquad
 M_C=\sum_{i\in C}q_i .                                    \tag{MCS3}
\]
Every partition is finite and strictly positive, and \(R_C(0)=1\).
All complement vectors and matrices are extended by zero on \(C\).

For an active root \(k\), \(q_k>0,F_k>0\), retain SLP's exact
complete two-current law and original Gram law:
\[
 \begin{split}
 \alpha_C&=Z_{\Lambda\setminus C}(0)/Z_\Lambda(0),\qquad
 Q_k(C)=\frac{\alpha_C^2}{F_k}\sum_xw_xW_{xk}(C),\\
 B_C&=\operatorname{Cov}_0(s)-\operatorname{Cov}_{0,\Lambda\setminus C}(s),
 \qquad \tau_C=\operatorname{tr}(B_C^2)=\|B_C\|_{\rm HS}^2,\\
 f_k&=\sqrt{q_k}F_k,\qquad
 P_{kij}=-\kappa_{4,0}(X,s_k,s_i,s_j)=2f_kE_{Q_k}(B_C)_{ij},\\
 T_0&=\|P\|_{\rm HS}^2,\qquad
 g_k(C,D)=\langle B_C,B_D\rangle_{\rm HS},\\
 \Pi_0(k,C,D)&=\frac{4f_k^2}{T_0}Q_k(C)Q_k(D)g_k(C,D).
 \end{split}                                                \tag{MCS4}
\]
The law uses complete unions of two integer currents with sources
\((\{x\}\triangle\{k\},\varnothing)\). Positive even occupations,
both marks, all ordered indices and every physical coincidence are
retained; \(W_{kk}(\{k\})=1\). Zero-correlation channels retain zero
unnormalized weight, without division by \(G_{xk}\). These are the
previous RP/SLP identities, not new current-expansion claims.

The symmetric \(B_C\) is entrywise nonnegative with diagonal
\(q_i1_{\{i\in C\}}\), but need not be positive semidefinite.
On the supported active-root pairs,
\[
 g_k(C,D)\ge q_k^2>0,\quad T_0>0,\qquad
 \mathfrak m:=M_C+M_D\ge2q_k>0.                             \tag{MCS5}
\]
If there is no active root, the weighted source tensor vanishes and
no normalized \(\Pi_0\) or \(T_0\)-ratio is formed. Bare \(Q_k\)
can still exist when \(F_k>0,q_k=0\), but contributes no active
Gram root. Independent positive-coupling blocks with \(F=0\) have
no positive source, cannot meet a supported source-root component,
and cancel from \(R_C\) and its score difference. Thus their
\(B_C\) rows vanish; the full observations remain present. No spectral
cap on an unrelated source-free block is imposed. [SLP, §§1–2; PT, §1]

## 2. Actual common observation, filtration and the power drift

Choose \(U=(k,C,D)\sim\Pi_0\) independently at time zero of the
one original spin vector and a standard Brownian motion \(B^{\rm raw}\).
Observe the same path for both components:
\[
 O_t=t s+B^{\rm raw}_t,\qquad
 \mu(z)=E_hs,\qquad \mu_C(z)=E_{h,\Lambda\setminus C}s,\qquad
 d_C(z)=\mu(z)-\mu_C(z).                                    \tag{MCS6}
\]
The scores are already weighted by \(\sqrt q\). Use the usual
completed, right-continuous filtration \(\mathscr F_t\) obtained by
enlarging the observation filtration with \(U\) at time zero.
The innovation
\[
 W_t=O_t-\int_0^t\mu(O_u)\,du
\]
is Brownian in this filtration, also conditionally on each supported
\(U\). This is SLP's finite Gaussian-mixture filtering identity;
the raw noise and innovation are not identified with each other.
Conditioning on \(U\) leaves the original spin and observation law
unchanged. Components are not independent under \(\Pi_0\).

SLP's actual-direction likelihood identity is
\(\Lambda_C(t)=e^{tM_C/2}R_C(O_t)\), the deleted-output law relative
to the original-output law on the deterministic-time observation
filtration. Its exact stochastic differential is
\[
 \frac{dR_C(O_t)}{R_C(O_t)}
   =-\frac{M_C}{2}\,dt-d_C(O_t)\cdot dW_t .                 \tag{MCS7}
\]
In particular all expectations below use the original output law.
No denominator is replaced by a centered Gaussian or by a stopped
endpoint density. [SLP, SLP3–7 and their finite Bayes proof]

Write, on this single path,
\[
 \begin{split}
 K_t&=R_C(O_t)^2R_D(O_t)^2,\qquad K_0=1,\\
 Y_t&=\|d_C(O_t)\|^2+\|d_D(O_t)\|^2,\quad
 h_t=d_C(O_t)\cdot d_D(O_t),\quad J_t=\int_0^tY_u\,du .
 \end{split}                                                \tag{MCS8}
\]
SLP's product rule yields
\(dK_t/K_t=(-\mathfrak m+Y_t+4h_t)dt
-2(d_C+d_D)\cdot dW_t\).
Fix a deterministic real \(p\ge1\). Since \(K\) is strictly
positive, Itô's formula for \(x^p\) gives the exact identity
\[
 \frac{dK_t^p}{K_t^p}
 =\left[-p\mathfrak m+p(2p-1)Y_t+4p^2h_t\right]dt
       -2p(d_C+d_D)\cdot dW_t.                             \tag{MCS9}
\]
Indeed the added quadratic-variation drift is
\(2p(p-1)(Y_t+2h_t)\); adding it to
\(p(-\mathfrak m+Y_t+4h_t)\) gives precisely MCS9.
The inequality \(2h_t\le Y_t\) therefore implies
\[
 a_p(t):=-p\mathfrak m+p(2p-1)Y_t+4p^2h_t
 \le-p\mathfrak m+c_pY_t,\qquad c_p=p(4p-1)>0.              \tag{MCS10}
\]
The coefficient \(-p\mathfrak m\) is retained from this point on.
No optimality of \(c_p\) is asserted.

For each fixed finite model, \(|d_{C,i}|\le2\sqrt{q_i}\), hence
\(Y_t\le8q_\Sigma\) and
\(\|-2p(d_C+d_D)\|^2\le64p^2q_\Sigma\).
Thus, for each finite \(t\) and supported \(U\), Novikov's
integrability condition is bounded by
\(\exp(32p^2q_\Sigma t)<\infty\). Consequently
\[
 \mathcal E_t^{(p)}
 =\exp\left[-2p\int_0^t(d_C+d_D)\cdot dW
            -2p^2\int_0^t\|d_C+d_D\|^2\,du\right]           \tag{MCS11}
\]
is a true positive martingale, conditionally on \(U\), on each
bounded time interval. The exact stochastic-exponential solution
and MCS10 give, pathwise,
\[
 K_v^p=\mathcal E_v^{(p)}\exp\left(\int_0^v a_p(u)\,du\right)
 \le\mathcal E_v^{(p)}\exp(c_pJ_v-p\mathfrak m v),
 \qquad v\ge0 .                                            \tag{MCS12}
\]
The finite Novikov bound justifies the martingale and bounded optional
sampling; its \(q_\Sigma\)-dependent value is not a uniform research
budget and will not appear as the final fee.

## 3. Positive budgets with the negative mass retained

Let \(b(U)\) be any finite nonnegative \(\mathscr F_0\)-measurable
budget depending only on \(U\). Define the continuous adapted process
and its first upper-level hitting time
\[
 \mathcal F_p(v)=J_v-\frac{\mathfrak m v}{4p-1},\qquad
 \sigma_{p,b}=\inf\{v\ge0:\mathcal F_p(v)\ge b(U)\},\qquad
 \theta_{p,b}(t)=t\wedge\sigma_{p,b}.                       \tag{MCS13}
\]
Use \(\inf\varnothing=\infty\). The process \(\mathcal F_p\)
need not be monotone. Nevertheless its first hitting time is a
stopping time; this follows from continuity, after conditioning on
the initial finite-valued component pair. If \(b>0\), the process
starts below the level and, at any finite first hit, equals the
level. Before that hit it stays strictly below. If \(b=0\), this
definition gives \(\sigma_{p,0}=0\). In every case, including an
infinite hitting time and \(t=0\),
\[
 \mathcal F_p(\theta_{p,b}(t))\le b(U),\qquad
 c_pJ_{\theta_{p,b}(t)}-p\mathfrak m\theta_{p,b}(t)
 \le c_pb(U).                                               \tag{MCS14}
\]
Apply MCS12 at this bounded stopping time and condition on \(U\).
The stopped martingale in MCS11 has expectation one, so
\[
 \boxed{\quad
 \mathbf E[K_{\theta_{p,b}(t)}^p\mid U]\le e^{c_pb(U)},
 \qquad
 \mathbf E K_{\theta_{p,b}(t)}^p\le E_{\Pi_0}e^{c_pb(U)}.
 \quad}                                                     \tag{MCS15}
\]
Here \(\mathbf E\) denotes the joint law of the independent initial
\(U\) and original observation experiment. No independence between
\(C,D\) is used. Conditional \(L^p\) monotonicity also gives
\(\mathbf E[K_{\theta_{p,b}(t)}\mid U]
\le e^{(4p-1)b(U)}\).

Compare the old uncompensated energy stopping time
\(\sigma^{J}_b=\inf\{v\ge0:J_v\ge b(U)\}\).
Applying MCS12 at \(t\wedge\sigma^J_b\) also gives the fee
\(e^{c_pb}\), since \(J\le b\) there and the discarded mass term
is nonpositive. Thus the two rules have the same proved budget fee.
Since \(\mathcal F_p(v)\le J_v\) at every \(v\),
\[
 \sigma^{J}_b\le\sigma_{p,b}\quad\text{pathwise}.             \tag{MCS16}
\]
For \(b>0\), on \(\{\sigma^J_b<\infty\}\), continuity gives
\(J_{\sigma^J_b}=b\), \(\sigma^J_b>0\), and
\(\mathcal F_p(\sigma^J_b)<b\). In view of MCS16 and continuity,
the inequality between these two times is then strict, allowing
\(\sigma_{p,b}=\infty\). At \(p=1\), MCS15 costs the same
\(e^{3b}\) as SLP, on this later window. The next section replaces
the trivial zero-budget convention by a distinct stopping rule.

## 4. Zero budget: a first positive return, not the time-zero hit

Define separately
\[
 \sigma^+_{p,0}
   =\inf\{v>0:\mathcal F_p(v)\ge0\},\qquad
 \theta^+_p(t)=t\wedge\sigma^+_{p,0}.                        \tag{MCS17}
\]
This is not the \(b=0\) substitution in MCS13, which is identically
zero. To verify the stopping-time property at the open left endpoint,
let
\(\tau_n=\inf\{v\ge1/n:\mathcal F_p(v)\ge0\}\).
For each \(n\), continuity makes \(\tau_n\) a stopping time:
for \(t\ge1/n\), the event of a hit in \([1/n,t]\) is the event
that the maximum of \(\mathcal F_p\) on that compact interval is
nonnegative. That maximum is measurable in \(\mathscr F_t\).
The \(\tau_n\) decrease, and their limit equals the infimum in
MCS17, including an empty hitting set. Indeed any positive member
of the hitting set belongs to \([1/n,\infty)\) for all sufficiently
large \(n\), while every \(\tau_n\) is at least that set's infimum.
For a decreasing limit \(\tau\), the events
\(\{\tau<t\}=\bigcup_n\{\tau_n<t\}\) are in \(\mathscr F_t\).
Then \(\{\tau\le t\}=\bigcap_{j\ge1}\{\tau<t+1/j\}\)
is in \(\bigcap_{j\ge1}\mathscr F_{t+1/j}=\mathscr F_t\).
This is where the usual right continuity of the filtration is used.

Zero field gives \(d_C(0)=d_D(0)=0\). The finite partition functions
are smooth, and the observation path is continuous from \(O_0=0\).
Consequently \(Y_v\to0\) almost surely as \(v\downarrow0\), and
\[
 \frac{J_v}{v}\longrightarrow0,\qquad
 \frac{\mathcal F_p(v)}v
 \longrightarrow-\frac{\mathfrak m}{4p-1}<0 .                \tag{MCS18}
\]
For every such sample path there is a strictly positive, possibly
path- and model-dependent interval on which \(\mathcal F_p(v)<0\).
Thus \(\sigma^+_{p,0}>0\) almost surely, conditionally on every
supported \(U\). When the first positive return is finite, continuity
and its separation from zero give \(\mathcal F_p(\sigma^+_{p,0})=0\).
Prior to it, \(\mathcal F_p<0\). If it is infinite, that strict
inequality holds at every finite positive time. Hence always
\(\mathcal F_p(\theta^+_p(t))\le0\). The same bounded optional
sampling as in §3 proves
\[
 \boxed{\quad
 \mathbf E[K_{\theta^+_p(t)}^p\mid U]\le1,\qquad
 \mathbf E K_{\theta^+_p(t)}^p\le1 .
 \quad}                                                     \tag{MCS19}
\]
At \(t=0\) equality holds. The strict positivity of \(\mathfrak m\)
on the active Gram support is essential to the proof of a nontrivial
window. It is supplied by MCS5, rather than imposed on a zero or
undefined Gram channel.

## 5. Finite-model end of the zero-budget window

One can also prove \(\sigma^+_{p,0}<\infty\) for each fixed finite
model. This assertion supplies neither a uniform upper bound nor a
moment bound for this time. Here is the complete finite-alphabet proof.

Almost surely \(O_t/t\to s\), since each coordinate of the finitely
many raw Brownian coordinates divided by \(t\) tends to zero. The
zero-field prior assigns positive probability to every spin assignment
because all couplings are finite. Its marginal prior on the observed
finite alphabet \(\{(\sqrt{q_i}\epsilon_i)_{i\in I}:\epsilon_i=\pm1\}\)
therefore assigns every atom positive weight. All its atoms have
squared norm \(q_\Sigma\). Conditional observation likelihoods have
the common factor \(e^{-tq_\Sigma/2}\), so their posterior ratios are
their fixed positive prior ratios times
\(\exp((a-s)\cdot O_t)\). For any wrong atom \(a\ne s\),
\[
 \frac{(a-s)\cdot O_t}{t}
 \longrightarrow(a-s)\cdot s
 =-2\sum_{i:a_i\ne s_i}q_i<0.                              \tag{MCS20}
\]
Every wrong-atom posterior ratio tends to zero; the finite posterior
mean \(\mu(O_t)\) tends to the true \(s\).

The complement model also has finite couplings and full prior support
on its observed sites \(I\setminus C\). Each of its observed signal
atoms has the same squared norm \(q_\Sigma-M_C\). Applying exactly
the preceding finite ratio argument to those coordinates of the same
actual \(O_t\) gives
\(\mu_C(O_t)\to s1_{I\setminus C}\), with zero extension on \(C\).
This argument does not require the actual prior marginal outside \(C\)
to equal the complement prior: it uses the latter's fixed strictly
positive atom weights and the actual convergence \(O_t/t\to s\).
If there are no observed complement sites, the complement vector is
identically zero and the assertion is immediate. The identical argument
applies to \(D\). Thus, almost surely,
\[
 d_C(O_t)\to s1_C,\qquad d_D(O_t)\to s1_D,\qquad
 Y_t\to\mathfrak m,\qquad \frac{J_t}{t}\to\mathfrak m,\qquad
 \frac{\mathcal F_p(t)}t
 \to\mathfrak m\left(1-\frac1{4p-1}\right)>0.               \tag{MCS21}
\]
The average convergence follows directly from the convergence of the
bounded integrand \(Y_t\). Since \(\mathcal F_p\) is negative just
after zero and eventually positive, continuity supplies a finite
positive first return. In fact MCS21 also makes every finite positive
level in MCS13 eventually reached. All statements remain conditional
on each supported \(U\), which was independent of the original
experiment. This proves the almost-sure assertions in MCS1.

For fixed \(p>1\), MCS19 provides uniform integrability of the
stopped variables \(K_{\theta^+_p(t)}\), including across the stated
finite class and all finite \(t\). For each fixed model, continuity
and the finite return give convergence to \(K_{\sigma^+_{p,0}}\)
almost surely and in \(L^1\) as \(t\to\infty\). Fatou also gives
\(\mathbf E K_{\sigma^+_{p,0}}^p\le1\). No infinite-volume law or
unstopped likelihood bound is obtained from this stopped statement.

## 6. Exact applications of the already-paid PT parameter domains

These are substitutions in the existing PT25 and PT27 fees, not new
moment or current-network priority claims. Retain
\[
 \eta_*=(\pi^4/12)^{1/3},\quad
 a_r(\eta)=\frac{3\eta^3}{4r^4},\quad
 B_r(\eta)=1+2\sec^4(r)\frac{a_r(\eta)}{1-a_r(\eta)},        \tag{MCS22}
\]
where \(\eta\ge0\), \(0<r<\pi/2\), and \(a_r(\eta)<1\).
Each \(0\le\eta<\eta_*\) admits such a radius. Use a separately
admissible radius for each component; neither independence nor an
endpoint or optimality assertion is involved.

For deterministic \(b_0\ge0\), \(0\le\eta,\zeta<\eta_*\), choose
\(r,s\) with \(a_r(\eta)<1,a_s(\zeta)<1\), and set
\(b=b_0+(\eta\tau_C^{1/3}+\zeta\tau_D^{1/3})/c_p\).
Then MCS15 and the unchanged PT25 imply
\[
 \mathbf E K_{\theta_{p,b}(t)}^p
 \le25e^{c_pb_0}B_r(\eta)B_s(\zeta).                        \tag{MCS23}
\]
For the combined budget
\(b=b_0+u_C\sqrt{M_C}+u_D\sqrt{M_D}
       +v_C\tau_C^{1/3}+v_D\tau_D^{1/3}\), the explicit sufficient
domain is
\[
 0\le u_C,u_D<\frac{\pi}{2\sqrt2c_p},\qquad
 0\le v_C,v_D<\frac{\eta_*}{2c_p},\qquad
 a_r(2c_pv_C)<1,\quad a_s(2c_pv_D)<1,\quad 0<r,s<\pi/2.
\]
Substitute \((\alpha,\beta,\eta,\zeta)
=(c_pu_C,c_pu_D,c_pv_C,c_pv_D)\) in PT27. This gives exactly
\[
 \mathbf E K_{\theta_{p,b}(t)}^p
 \le10e^{c_pb_0}\sec^2(\sqrt2c_pu_C)\sec^2(\sqrt2c_pu_D)
       \sqrt{B_r(2c_pv_C)B_s(2c_pv_D)}.                     \tag{MCS24}
\]
All coefficients are nonnegative, including zero. At \(p=1\) these
are precisely SLP's sufficient parameter domains, on the compensated
window. If a selected budget is zero, MCS13 still means the time-zero
stop; MCS17 is the separately defined nontrivial alternative. No
uniform positive linear exponential moment of \(M\) or \(\tau\)
is claimed or needed for these applications.

## 7. The exact remaining weighted exit, and priority

For either stopping rule above, write \(\sigma\) for that rule and
\(\theta=t\wedge\sigma\). The original deterministic-time quantity
\(\mathcal L(t)=\mathbf E K_t\) satisfies only the decomposition bound
\[
 \mathcal L(t)
 \le\mathbf E K_\theta+\mathbf E[K_t1_{\{\sigma\le t\}}].    \tag{MCS25}
\]
Indeed \(K_\theta=K_t\) on \(\{\sigma>t\}\); on the other event
all quantities are nonnegative. For \(p>1\), the new \(p\)-moment
does control the stopped variable on an exit event:
\[
 \mathbf E[K_\theta1_{\{\sigma\le t\}}]
 \le(\mathbf E K_\theta^p)^{1/p}
       \mathbf P(\sigma\le t)^{1-1/p}.                     \tag{MCS26}
\]
For the zero-budget positive return, the first factor is at most one.
In each fixed finite model, its exit probability tends to zero as
\(t\downarrow0\), since \(\sigma^+_{p,0}>0\) almost surely.
Neither statement bounds the different weight \(K_t\) on the exit
event in MCS25. There is no comparison of \(K_t\) with \(K_\sigma\)
after exit, no model-uniform exit-probability estimate, and no passage
from a small initial Gram tail to a paid original weighted exit.

At a fixed deterministic time, the actual factor still has SLP's form
\(p_tK_t=e^{-t\mathfrak m}(p^0_{C,t})^2(p^0_{D,t})^2/p_t^3\).
Here \(p_t\) is the original output density and \(p^0_{C,t}\) is
the complement output density on the full observation space, with
zero signal on deleted sites; \(D\) has the identical convention.
Its common original denominator remains unchanged. The pair-dependent
stopping time does not create one common component-mean-square identity
at a deterministic time. The moving signed Hessian contraction with
the original Gram factor, MC9/AC23's actual-output payment and the
original full scaling-limit goal remain **OPEN**.

SLP retains priority for the finite filtering/Radon–Nikodym identities,
the exact \(p=1\) common-noise drift, its uncompensated stopped budget,
and its score-energy identity and fixed-model short-time expansion.
PT retains priority for the initial Gram trace and mixed mass/trace
fees used in §6; RP, PG, HM, DC and their source history retain the
underlying current, tensor and lower-order priorities. This manuscript
does not independently reprove or recertify that entire ancestor chain.
Its new author work is MCS9–21 and the stated consequences: the general
\(p\ge1\) drift, retained-mass compensation, strictly later positive
budget window, rigorous nontrivial zero-budget first return, and its
finite-model end. The PT substitutions and Hölder application are
explicit applications, not new external theorem claims.

The writing author derived the general power drift and compensation,
constructed and proved the positive-time return rule, and wrote the
finite-alphabet long-time argument. Root supplied the research direction,
checked the power coefficient and conditional finite Novikov constant,
and required the zero-time distinction, decreasing stopping-time limit,
active-root mass, infinite-time convention and original exit boundary.
Both are mathematical authors; neither supplies an independent vote.
The companion source and freeze record exact local reading and binding
boundaries. All mathematics is hand reasoning using finite sums,
Gaussian Bayes, continuous paths, Itô's formula, bounded optional
sampling and the explicitly retained PT premises. No mathematical
program, simulation, enumeration or symbolic software is used. Python
through `uv run` is reserved for file and JSON administration. Writes
are confined to `occupation_research/drift_stopping_followup/`; all
frozen predecessors and other units remain unchanged, and AGENTS2 is
not read.
