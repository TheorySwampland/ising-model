# Original-Gram marked mixture and a divergent cap-entropy fee (MM77)

Unit: Ising 3.3.5. Mathematical coauthors: /root/resume_slp_reception and /root.
Writing author: /root/resume_slp_reception. Date: 2026-10-13 UTC.
Natural-batch candidate: 77. This is the author manuscript; actual final
coauthor reading, source/freeze and new complete nonauthor review follow.
Both authors have zero independent votes. No future review verdict or
author acceptance is recorded. Root supplied the positive-time target, the existing marked-cap
pointer, and substantive author-side checks of the Curie–Weiss scale,
repeated pins and the necessary first Laplace correction.
All calculations below are manual; no mathematical program, simulation
or enumeration was used.

## 1. Target and directly used prior statements

BSR76 defines the unchanged original once-Gram average
\[
 \overline U(t)=E_{\Pi_0}E K_{CD}(t),\qquad
 \mathcal H(t,t)=E_{\Pi_0}E K_{CD}(t)
       (\|\Delta_C(O_t)\|_{HS}^2+\|\Delta_D(O_t)\|_{HS}^2).
 \tag{W1}
\]
Here \(d_C=\mu-\mu_C\), \(\Delta_C=\mathsf C-\mathsf C_C\),
\(K_{CD}=R_C^2R_D^2\), and all fields are evaluated on the single actual
complete observation. The desired uniform relative bound
\(\mathcal H(t,t)\le C\overline U(t)\) remains unproved.
No fixed-model Taylor expansion is used to infer a uniform positive-time
window.

The direct inputs are BSR76 BS1–4, BS7, BS21a–c and BS22;
the original component identity \(P_{kij}=2f_kE_{Q_k}(B_C^0)_{ij}\);
the old DSS covariance cap as used in BSR76 and NH48; and the already paid
initial mass/HS fee in PT/DC, recalled by BSR76 BS28–36.
NH48 §4 supplies the existing capped-log-curvature gradient estimate.
The source is still the full original \(X=\sum_xw_x\sigma_x\), with
\(qF\le w\). No new source or observation is substituted.

This manuscript gives two finite results:

1. An exact positive-time decomposition, under the actual original
   averaged weight, into a marked mean-curvature square and a nonnegative
   conditional curvature variance.
2. A genuine finite adapted Ising family for which an auxiliary
   cap-to-initial-value logarithmic fee diverges under the actual
   initial tensor-square label law.

The second result obstructs that fee as a uniform method. It does not
disprove W1's desired HS estimate, or any statement for the original
Gaussian spatial profile or the critical three-dimensional model.

## 2. Exact ordered-label expansion of the original average

Retain every ordered label \(\ell=(k,i,j)\), including all physical
coincidences. For an active root set
\[
 a_{\ell,C}=2f_kQ_k(C)(B_C^0)_{ij},\quad
 a_\ell=\sum_Ca_{\ell,C}=P_{kij},\quad
 \Xi_\ell(z)=\sum_Ca_{\ell,C}R_C(z)^2 .
 \tag{W2}
\]
All these coefficients are nonnegative. If \(a_\ell=0\), each coefficient
vanishes and the entire label is a raw zero channel; no conditional law or
logarithm is formed there. If \(a_\ell>0\), positivity of every finite ratio
gives \(\Xi_\ell(z)>0\) for every real \(z\). Define the finite proof law
\[
 \pi_{\ell,z}(C)=a_{\ell,C}R_C(z)^2/\Xi_\ell(z).
 \tag{W3}
\]
It is the algebraic conditional law after expanding the original one Gram
factor into its ordered matrix entries. It is not a replacement current
experiment or a resampling of the actual observation.

Indeed, directly from the unchanged definition of \(\Pi_0\),
\[
 \Pi_0(k,C,D)=\frac1{T_0}\sum_{i,j}a_{(k,i,j),C}a_{(k,i,j),D}.
 \tag{W4}
\]
Thus, for the actual endpoint density \(p_t\), including its complete
original shared-density normalization,
\[
 \overline U(t)=\frac1{T_0}\sum_{\ell:a_\ell>0}
                   \int p_t(z)\Xi_\ell(z)^2\,dz,
\]
\[
 \boxed{\mathcal H(t,t)=\frac2{T_0}\sum_{\ell:a_\ell>0}
      \int p_t(z)\Xi_\ell(z)^2
                  E_{\pi_{\ell,z}}\|\Delta_C(z)\|_{HS}^2\,dz.}
 \tag{W5}
\]
The factor two comes from exchanging the identically weighted components.
Conditional on this particular ordered label and endpoint, the component
sums factor into \(\pi_{\ell,z}\otimes\pi_{\ell,z}\). This is compatible
with their failure to be independent under the unexpanded \(\Pi_0\).
Nothing was divided by an individual Gram entry. No active root means
the raw source tensor is zero and no normalized law is formed.

Let
\[
 m_\ell=E_{\pi_{\ell,z}}d_C,\qquad
 S_\ell=\operatorname{Cov}_{\pi_{\ell,z}}(d_C),\qquad
 V_\ell=E_{\pi_{\ell,z}}
          \|\Delta_C-E_{\pi_{\ell,z}}\Delta_C\|_{HS}^2 .
\]
Differentiating the finite positive sum, using
\(\nabla\log R_C^2=-2d_C\) and
\(\nabla^2\log R_C^2=-2\Delta_C\), gives exactly
\[
 \nabla\log\Xi_\ell=-2m_\ell,\qquad
 \nabla^2\log\Xi_\ell=-2E_{\pi_{\ell,z}}\Delta_C+4S_\ell .
 \tag{W6}
\]
The Hilbert-space mean/variance identity then gives
\[
 \boxed{
 E_{\pi_{\ell,z}}\|\Delta_C\|_{HS}^2
 =\left\|2S_\ell-\tfrac12\nabla^2\log\Xi_\ell\right\|_{HS}^2
     +V_\ell .}
 \tag{W7}
\]
W5 and W7 are the exact marked-mixture diagonal reduction. One must not
replace the component squared norm by the squared norm of its mean or
drop \(V_\ell\). Both terms retain the actual full-weight/root average
\(p_t\Xi_\ell^2/T_0\).

At time zero, \(d_C(0)=0\), so \(S_\ell(0)=0\) and
\(\nabla^2\log\Xi_\ell(0)=-2E_{\pi_{\ell,0}}B_C^0\).
W7 still has the generally nonzero conditional variance of \(B_C^0\).
The existing initial HS estimate controls the sum of the two terms,
not merely its marked mean-curvature part.

## 3. The old cap and a precise associated logarithmic fee

On the relevant original source component use \(\rho=\rho_*\le1\).
The old field covariance comparison gives
\[
 0\le(B_C^0)_{ij}\le A_{ij},\qquad
 E_{Q_k}R_C(z)^2=r_k(z)/f_k\le1.
\]
Consequently
\[
 0<\Xi_\ell(z)\le c_\ell:=2f_kA_{ij}
 \quad(a_\ell>0),\qquad
 \nabla^2\log\Xi_\ell\succeq-2\rho I.
 \tag{W8}
\]
For the latter, each summand has log-Hessian
\(-2\Delta_C=2\mathsf C_C-2\mathsf C\succeq-2\rho I\);
a positive sum adds a positive semidefinite gradient covariance.
Source-free observation blocks factor exactly as in BSR76.
The pre-existing capped-log-curvature estimate therefore reads
\[
 |\nabla\Xi_\ell(z)|^2
 \le4\rho\,\Xi_\ell(z)^2\log(c_\ell/\Xi_\ell(z)).
 \tag{W9}
\]
For a self-contained proof, an active model has \(\rho>0\). Put
\(b=\nabla\log\Xi_\ell(z)\). Integrating the Hessian lower bound along
the segment from \(z\) to \(z+b/(2\rho)\) gives
\[
 \log\Xi_\ell(z+b/(2\rho))
 \ge\log\Xi_\ell(z)+|b|^2/(4\rho).
\]
The left side is at most \(\log c_\ell\). Multiplying the resulting
\(|b|^2\le4\rho\log(c_\ell/\Xi_\ell(z))\) by \(\Xi_\ell(z)^2\)
proves W9. Thus this old elementary estimate is proved here directly;
no stronger NH48 result is imported. The no-active case is raw zero,
already treated before any normalization or logarithm.

This manuscript does not prove the stronger comparison
\(\Xi_\ell(z)\le\Xi_\ell(0)\). A local curvature counterexample for a
general component mark does not establish a global counterexample for
this particular fixed mark \(B_C^0(i,j)\). The latter comparison remains
unresolved here.

Consider the auxiliary initial entropy-like cost
\[
 \mathcal E_0=
 \frac1{T_0}\sum_{\ell:a_\ell>0}
               a_\ell^2\log(c_\ell/a_\ell).
 \tag{W10}
\]
This is exactly the original ordered-label marginal at time zero:
\(\Pr_{\Pi_0}(\ell)=a_\ell^2/T_0\) after the expansion W4.
It is not a uniform-in-record supremum or a bare-\(Q_k\) average.
The next section proves W10 has no universal constant bound over the
finite adapted class. Trying to pay the marked cap logarithm by such an
initial constant therefore cannot close W9 uniformly.

## 4. A full-source adapted Curie–Weiss family

For integers \(N\ge4\), take the finite complete graph with
\[
 J_{xy}=\beta_N/N\ (x\ne y),\qquad
 \epsilon_N=N^{-1/3},\qquad \beta_N=1-\epsilon_N,\qquad
 X=S_N=\sum_{x=1}^N\sigma_x,\quad w_x=1 .
 \tag{W11}
\]
These are finite positive couplings on a loopless graph. The usual
\(\exp(\beta_NS_N^2/(2N))\) form differs only by an irrelevant constant.
Write \(g_N=E\sigma_1\sigma_2\) for distinct vertices and
\[
 \chi_N=E(S_N\sigma_1)=1+(N-1)g_N,\qquad q_x=1/\chi_N .
 \tag{W12}
\]
The complete original adaptation is exact: \(qF=w\). All coordinates and
all source coefficients are positive. Moreover
\[
 f_x=\sqrt{\chi_N},\quad
 A_{xx}=\chi_N^{-1},\quad
 A_{xy}=g_N/\chi_N\ (x\ne y),\quad \|A\|_{op}=1 .
 \tag{W13}
\]
The last claim follows from constant row sum one and covariance positive
semidefiniteness. No rate changes after the final model is selected.

### 4.1. A dominated first Laplace correction

The elementary Gaussian integral represents the Gibbs law by a real
auxiliary variable \(x\) with density proportional to
\[
 \exp\{-Nx^2/(2\beta_N)+N\log\cosh x\}.
\]
Conditional on \(x\), all spins are independent with mean \(\tanh x\).
This representation calculates the original finite prior; it does not
alter the actual observation or the current law.

Put
\[
 a_N=\frac{\beta_N}{N\epsilon_N},\qquad
 u_N=Na_N^2=\frac{\beta_N^2}{N\epsilon_N^2},\qquad x=\sqrt{a_N}\,y .
\]
The \(y\) density relative to a standard Gaussian is proportional to
\[
 e^{r_N(y)},\qquad
 r_N(y)=N[\log\cosh(\sqrt{a_N}y)-a_Ny^2/2].
\]
Here \(a_N\asymp N^{-2/3}\), \(u_N\asymp N^{-1/3}\).
The global elementary inequalities
\[
 z^2/2-z^4/12\le\log\cosh z\le z^2/2
\]
follow by integrating \(|\tanh z|\le|z|\) and
\(\tanh z\ge z-z^3/3\) for \(z\ge0\).
The latter follows by differentiation since \(z^2-\tanh^2z\ge0\).
The sixth derivative of \(\log\cosh\) is a bounded polynomial in
\(\tanh z\). Taylor's theorem therefore gives, globally,
\[
 -u_Ny^4/12\le r_N(y)\le0,\qquad
 |r_N(y)+u_Ny^4/12|\le CNa_N^3|y|^6 .
\]
Since \(0\le e^r-1-r\le r^2/2\) for \(r\le0\), integration against any
fixed Gaussian polynomial gives
\[
 E_\gamma[y^j e^{r_N(y)}]
 =E_\gamma y^j-\frac{u_N}{12}E_\gamma y^{j+4}
      +O_j(u_N^2+Na_N^3).
 \tag{W14}
\]
This is a global dominating-polynomial remainder; no unproved tail
replacement or merely qualitative central limit statement is used.

After normalization, Gaussian integration by parts gives
\[
 E_Ny^2=1-u_N+O(u_N^2+Na_N^3),\qquad
 E_Ny^4=3-8u_N+O(u_N^2+Na_N^3).
 \tag{W15}
\]
The constants 1 and 8 are respectively
\((15-3)/12\) and \((105-9)/12\).
Every fixed higher \(y\) moment used below is uniformly bounded by the
same argument. In particular
\[
 E_Ny^4-3(E_Ny^2)^2=-2u_N+O(u_N^2+Na_N^3).
 \tag{W16}
\]
This first non-Gaussian term is essential: a central limit theorem alone
does not identify this small fourth cumulant.

### 4.2. Distinct pins without cancellation of extensive cumulant sums

Set \(m_{2,N}=E_N\tanh^2(\sqrt{a_N}y)=g_N\) and
\(m_{4,N}=E_N\tanh^4(\sqrt{a_N}y)\).
Global bounded Taylor remainders give
\[
 m_{2,N}=a_NE_Ny^2+O(a_N^2),\qquad
 m_{4,N}=a_N^2E_Ny^4+O(a_N^3).
\]
For four distinct physical vertices the connected fourth moment is exactly
\[
 c_{4,N}=m_{4,N}-3m_{2,N}^2
 =-2a_N^2u_N+O(a_N^2u_N^2+Na_N^5+a_N^3).
 \tag{W17}
\]
The remainder relative to \(a_N^2u_N\) is
\(O(u_N+Na_N^3/u_N+a_N/u_N)=O(N^{-1/3})\).
Consequently
\[
 g_N=N^{-2/3}(1+O(N^{-1/3})),\quad
 \chi_N=N^{1/3}(1+O(N^{-1/3})),\quad
 c_{4,N}=-2N^{-5/3}(1+O(N^{-1/3})).
 \tag{W18}
\]
This computes the distinct-pin connected correlation directly and avoids
subtracting much larger terms in an extensive \(\kappa_4(S_N)\).

For three distinct pins \(k,i,j\), full source linearity gives
\[
 \kappa_4(S_N,\sigma_k,\sigma_i,\sigma_j)
       =(N-3)c_{4,N}-6g_N^2.
 \tag{W19}
\]
Each of the \(N-3\) other source sites gives a fourth distinct pin.
Each of the three coinciding source sites gives exactly \(-2g_N^2\).
For exactly two equal pins and three equal pins the exact identities are
\[
 \kappa_4(S_N,\sigma_k,\sigma_i,\sigma_i)=-2\chi_Ng_N
       \quad(k\ne i),\qquad
 \kappa_4(S_N,\sigma_i,\sigma_i,\sigma_i)=-2\chi_N .
 \tag{W20}
\]
They follow directly by inserting \(\sigma_i^2=1\) in the four-cumulant
formula. The first coefficient is two, not six; the three positions of
the repeated pair are counted later as separate ordered labels.

### 4.3. Actual tensor energy and the marked cap logarithm

The original weighted source tensor has three values:
\[
 \begin{array}{c|c|c}
 \text{ordered label type}&P_{kij}&\text{number}\\ \hline
 k=i=j&2\chi_N^{-1/2}&N\\
 \text{exactly two equal}&2g_N\chi_N^{-1/2}&3N(N-1)\\
 \text{all distinct}&-\chi_N^{-3/2}[(N-3)c_{4,N}-6g_N^2]
                                  &N(N-1)(N-2).
 \end{array}
 \tag{W21}
\]
The corresponding energy contributions are respectively
\[
 4N^{2/3}(1+O(N^{-1/3})),\qquad
 O(N^{1/3}),\qquad
 4N^{2/3}(1+O(N^{-1/3})),
\]
so
\[
 T_0=8N^{2/3}(1+O(N^{-1/3})).
 \tag{W22}
\]
For all-distinct labels,
\[
 c_\ell=2g_N/\sqrt{\chi_N}
        =2N^{-5/6}(1+O(N^{-1/3})),\qquad
 a_\ell=2N^{-7/6}(1+O(N^{-1/3})),
\]
and
\[
 \log(c_\ell/a_\ell)=\tfrac13\log N+O(N^{-1/3}).
 \tag{W23}
\]
These labels have asymptotically half of the true \(a_\ell^2/T_0\) mass.
All-equal labels have \(c_\ell/a_\ell=1\).
Among the exactly-two-equal labels, the two root-repeated classes also
have ratio one. The observer-repeated class \(i=j\ne k\) has ratio
\(1/g_N\), but its normalized energy is \(O(N^{-1/3})\);
its W10 contribution is \(O(N^{-1/3}\log N)\).
Therefore
\[
 \boxed{\mathcal E_0=(\tfrac16+o(1))\log N\longrightarrow\infty.}
 \tag{W24}
\]
This uses the actual original full source, all rates, all ordered physical
labels and the once-Gram normalization. No component event is replaced
by its supremum, and no Gram factor is removed.

## 5. Interpretation and the remaining unpaid terms

W24 rules out a uniform bound for the particular logarithmic cost W10,
even with the exact adapted spectral cap \(\rho=1\).
The existing initial HS bound still holds. At zero every
\(\nabla\Xi_\ell\) is zero, while the right-hand logarithm in the cap
estimate W9 is already large on an order-one fraction of tensor energy.
Thus that scalar cap estimate can have a quantitatively loose fee on
relevant marked labels.

For W1, the actual unnormalized weight \(p_t\Xi_\ell^2/T_0\) in W5 remains
essential. W7 identifies its two unpaid contributions. This manuscript bounds
neither the marked mean-curvature square nor \(V_\ell\) uniformly at
positive time. It makes no inference from W24 to failure of
\(\mathcal H(t,t)\le C\overline U(t)\), and no claim about the particular
Gaussian source/rate schedule or critical three-dimensional scaling.

Useful payment must exploit more actual source/current structure than
separate per-label scalar caps and log-semiconvexity, retaining cancellation
or rarity inside the marked mixture while controlling its conditional
curvature variance. No uniform window, undamping estimate, nonlinear
posterior budget or original scaling-limit solution is obtained here.

## 6. Finite premises, priority and scope

BSR76 supplies the precise unchanged model, original current/once-Gram
normalization, all-real-field covariance identity, actual-output objects,
source-component factorization and separately stated DSS spectral caps.
Only these finite statements are needed for W1–8 and their interpretation.
Its positive-time relative HS bound is explicitly open and is not a premise.
The initial DC/PT fee is recalled only to distinguish it from the new
logarithmic obstruction; no all-order moment claim is used in W11–24.

The capped-log-curvature gradient argument W9 retains its earlier RM/NH48
priority and is re-proved above. The original complete source/current identity
and covariance comparison retain their sources as recorded in BSR76.
PG, CEA and GL were consulted during exploration but are not mathematical
premises of the new marked decomposition or the Curie–Weiss obstruction.
The exact direct files and actual reading ranges are recorded in the
companion source; earlier exploratory reading is not a new independent vote.

W11–24 are self-contained finite Curie–Weiss calculations from the Gaussian
integral, bounded Taylor remainders and the elementary fourth-cumulant
formula. They retain the full source, all three weighted tensor slots and
every repeated physical label. They do not assert a property of the fixed
Gaussian spatial source schedule, or of critical three-dimensional graphs.

The new scope is W5/W7 and W24, with all supporting identities and boundary
statements above. The moving HS, original positive-time undamping, posterior
nonlinear budgets and complete non-Gaussian conformal scaling limit remain
OPEN. No mathematical program, received helper, AGENTS2 read, frozen-file
edit, other-unit edit or remote action was used. Actual final author reading
and any later review must be recorded by their real actors, not pre-signed.
