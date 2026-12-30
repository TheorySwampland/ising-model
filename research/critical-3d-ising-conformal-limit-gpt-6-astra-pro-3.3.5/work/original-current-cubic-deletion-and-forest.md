# Cubic current occupation: deletion covariance, the full-source average, and the sharp forest bound

Ising 3.3.5, 2026-10-12 UTC. Mathematical authors:
/root/advance_current_occupation (CO) and /root.
This is a new finite author candidate. Its separate complete nonauthor
review has not yet occurred: **zero independent review votes**.
The original three-dimensional critical non-Gaussian conformal full
scaling-limit problem remains **OPEN**.

## 1. Results and the three distinct laws

Keep a finite loopless zero-field free pair ferromagnet with finite
couplings \(J_e\ge0\). Use the unchanged full nonnegative source and rates
\[
 X=\sum_xw_x\sigma_x,\qquad G_{ij}=E_0\sigma_i\sigma_j,\qquad
 F=Gw,\qquad q_i\ge0,\qquad q_iF_i\le w_i.
 \tag{CF1}
\]
For each \(F_k>0\), \(Q_k\) is the original full source-plus-vacuum
two-current union root-component law, defined in Section 2. In particular,
it includes repeated endpoints and every positive even current count.
The root need not be observed: \(q_k=0\) is allowed throughout.

For an induced deletion set \(C\), write
\[
 T^C=\widetilde G^{\Lambda\setminus C},\qquad \beta^C=G-T^C,\qquad
 A=\sqrt{D_q}G\sqrt{D_q},\qquad B_C=\sqrt{D_q}\beta^C\sqrt{D_q},
\]
\[
 M_C=\operatorname{tr}B_C=\sum_{i\in C}q_i,\qquad
 \tau_C=\operatorname{tr}(B_C^2),\qquad
 J_C=\operatorname{tr}(AB_C^2).
 \tag{CF2}
\]
The superscript \(C\) always means that \(C\) is deleted; \(T^C\) is
unweighted and is zero on deleted rows and columns. The symbol \(J_C\)
in this note denotes the displayed trace, not an edge coupling.
Both \(A\) and \(B_C\) are entrywise nonnegative at zero field.
No positive-semidefinite order for \(B_C\) is asserted or needed.

Set, for three independently labelled spin slots,
\[
 P_y(a,b,c)=-\tfrac12\kappa_4(\sigma_y,\sigma_a,\sigma_b,\sigma_c),
 \qquad P_X(a,b,c)=\sum_xw_xP_x(a,b,c),
\]
\[
 U_k=4\sum_{a,b,c}q_aq_bq_cP_k(a,b,c)P_X(a,b,c),\qquad
 H_{3,k}=[(GD_q)^3F]_k.
 \tag{CF3}
\]
All sums are ordered and include every physical coincidence. We reuse
the separately frozen, reviewed, and author-accepted OC3 exact identity
\[
 F_kE_{Q_k}[M_C^3+3M_C\tau_C+6J_C]=6H_{3,k}+U_k.
 \tag{CF4}
\]
Its derivation is algebraic before adaptation is used; Sections 3 and 5
state the exact point-source and zero-channel conventions needed here.
The earlier bound \(E_{Q_k}M_C^3\le10\) is OC3's result, not a new claim.
The still earlier DE5 mixed-source retained identity and NW2 double-source
component law likewise retain their prior authorship; see Section 11.

The first new conclusion, on every finite graph, is the exact defect
\[
 \boxed{\quad F_kE_{Q_k}J_C-\frac{U_k}{4}=\mathcal S_k,\qquad
 \mathcal S_k=
 \sum_{a,b,c:G_{ab}>0}q_aq_bq_cG_{ab}^2
 \operatorname{Cov}_{D\sim Q_{ab}}
       \bigl(T^D_{kc},(T^Dw)_c\bigr).\quad}
 \tag{CF5}
\]
The auxiliary \(Q_{ab}\) is the same original two-current law with
fixed marked endpoints \(a,b\). It is used in an equality obtained by
exploring disjoint components; it does not replace \(Q_k\).
Terms with \(G_{ab}=0\) are unnormalized zero terms.

The second new conclusion uses the original full-source variance
\(V_X=w^{\mathsf T}Gw>0\) and a different, explicitly specified root law:
\[
 \overline Q_X(k,C)=\frac{w_kF_k}{V_X}Q_k(C).
\]
For this original double-source component law on every finite graph,
\[
 \boxed{\quad
 E_{\overline Q_X}[M_C^3+3M_C\tau_C+2J_C]
 =\frac{6w^{\mathsf T}(GD_q)^3Gw
       -4\displaystyle\sum_{a,b,c:G_{ab}>0}q_aq_bq_cG_{ab}^2
          \operatorname{Var}_{Q_{ab}}((T^Dw)_c)}{V_X}
 \le6.\quad}
 \tag{CF6}
\]
This follows from a positive-semidefinite covariance matrix identity,
not from the sign of each scalar covariance in CF5.
No sharpness assertion is made for the bare third moment under
\(\overline Q_X\).

The third new conclusion is rootwise and requires the additional
hypothesis that the positive-coupling graph is a forest:
\[
 \boxed{\quad U_k\le4F_kE_{Q_k}J_C,\qquad
 E_{Q_k}[M_C^3+3M_C\tau_C+2J_C]\le6H_{3,k}/F_k\le6.\quad}
 \tag{CF7}
\]
Consequently the uniform bare third-moment constant on this finite
forest class is exactly \(6\). The lower constant is supplied by
Ising 3.3.9's already proved WPT path family; it is not new here.
The new upper bound retains the entire original full source on an
arbitrary finite forest and all root locations.

The general-graph fixed-root bound \(E_{Q_k}M_C^3\le6\), and the
sufficient general-graph inequality \(\mathcal S_k\ge0\), remain
**OPEN** here. Section 6 gives an admissible full-positive-source
counterexample to a proposed termwise sign shortcut, not to either
aggregate assertion. Neither \(Q_k\) nor \(\overline Q_X\) is the
original Gram pair law \(\Pi_0\). No new \(\Pi_0\) or positive-time
posterior estimate is inferred from CF6 or CF7.

## 2. Exact integer-current contract and zero channels

For any induced vertex set \(U\), let
\[
 Z_U(h)=2^{-|U|}\sum_{\sigma_U}
   \exp\left\{\sum_{e\subset U}J_e\sigma_e+\sum_{i\in U}h_i\sigma_i\right\},
 \qquad Z_\varnothing=1.
\]
At zero field, the current weight and source-restricted sums are
\[
 \omega(n)=\prod_e\frac{J_e^{n_e}}{n_e!},\qquad
 Z_U^A=\sum_{\partial n=A}\omega(n),\qquad Z_U^\varnothing=Z_U(0).
 \tag{CF8}
\]
Thus \(Z_U^{\{u\}\triangle\{v\}}/Z_U(0)=G^U_{uv}\) when the
marked endpoints are in \(U\), including \(u=v\). If a marked endpoint
is outside \(U\), the corresponding marked expression is assigned zero.
This last convention keeps a repeated endpoint physically marked even
when its parity source cancels.

Let \(W_{uv}(C)\) sum two current weights on the induced graph \(C\),
with sources \((\{u\}\triangle\{v\},\varnothing)\), whose complete
union is connected on \(C\) and contains both marked endpoints.
In particular \(W_{uu}(\{u\})=1\). Put \(Z=Z_\Lambda(0)\). Then
\[
 G_{uv}Q_{uv}(C)=W_{uv}(C)\frac{Z_{\Lambda\setminus C}(0)^2}{Z^2},
 \qquad
 F_kQ_k(C)=\sum_xw_xG_{kx}Q_{kx}(C).
 \tag{CF9}
\]
The first identity is interpreted without forming \(Q_{uv}\) when
\(G_{uv}=0\). It is the exact component partition decomposition of
the two original currents. The second is exactly the full source
mixture \(w_xG_{kx}/F_k\), including \(x=k\).

Positive correlations occur precisely within positive-coupling
connected components. If \(F_k>0\), the positive-weight source
endpoints and the full root component in CF9 lie in the coupling
component of \(k\), and \(F_i>0\) there. Deleting that component
changes no covariance in a separate source-free coupling component.
Consequently rates in such other components contribute zero to
the mass and deletion traces in this root law, even if those rates
are large. We never divide by \(q_k\), \(\sqrt{q_k}\), or \(F_i\)
on a source-free component.

Every current sum used below converges absolutely for the finite
couplings and has nonnegative weights. Decomposing by vertex
components and interchanging such sums is legitimate. This does
not truncate current counts or identify the union with odd support.

## 3. The local repeated-slot identity with its exact coefficients

Fix \(k,x\) with \(g_{kx}=G_{kx}>0\), temporarily suppress the full
source mixture, and use physical fields \(h\). The old RP covariance
identity is
\[
 g_{kx}E_{Q_{kx}}H_C(h)=\operatorname{Cov}_h(\sigma_k,\sigma_x),
 \quad H_C=R_C^2,\quad
 R_C(h)=\frac{Z_{\Lambda\setminus C}(h)/Z_\Lambda(h)}
              {Z_{\Lambda\setminus C}(0)/Z_\Lambda(0)}.
 \tag{CF10}
\]
During differentiation, \(g_{kx}\) and \(Q_{kx}\) are fixed zero-field
data. The finite sum over vertex sets \(C\) can be differentiated
termwise. The two consequences of RP1/RP7 used below are
\[
 P_{uvij}:=-\tfrac12\kappa_4(\sigma_u,\sigma_v,\sigma_i,\sigma_j)
     =G_{uv}E_{Q_{uv}}\beta^C_{ij},\qquad
 G_{uv}Q_{uv}(c\in C)=G_{uc}G_{vc}.
 \tag{CF11}
\]
The diagonal repeated-spin formula proves the second from the first:
\(-\kappa_4(u,v,c,c)/2=G_{uc}G_{vc}\), while
\(\beta^C_{cc}=1_{\{c\in C\}}\). Both formulas remain unnormalized
equalities on zero channels and hold in every induced subgraph.

For clarity, the repeated-spin formulas needed for the next derivative
are recorded with their multiplicities:
\[
 -\kappa_4(a,b,c,c)=2G_{ac}G_{bc},
\]
\[
 \kappa_6(Y_1,Y_2,Y_3,Y_4,\sigma_c,\sigma_c)
 =2\sum_{\nu=1}^4
  \operatorname{Cov}(Y_\nu,\sigma_c)
  [-\kappa_4(Y_1,\ldots,\widehat Y_\nu,\ldots,Y_4,\sigma_c)].
 \tag{CF12}
\]
Give the four \(Y\)'s independently labelled auxiliary fields, even
if some observables coincide physically. For their log generating
function \(K\), the spin identity is
\(\partial_c^2K+(\partial_cK)^2=1\).
Differentiate in the four auxiliary directions and set all fields
to zero. Spin flip leaves the four \(1+3\) distributions and their
four reverses between the two factors \(\partial_cK\). This gives
the coefficient \(2\) in CF12. It is the old HM/OC3 repeated-spin
identity, restated here, not a higher-cumulant sign assumption.

Write \(\phi_C=\log R_C\) and \(\chi_c=1_{\{c\in C\}}\).
At zero, \(\phi_{ab}=-\beta_{ab}\), and
\[
 \phi_{abcc}
 =-\kappa_4^\Lambda(a,b,c,c)+\kappa_4^{\Lambda\setminus C}(a,b,c,c)
 =2(G_{ac}G_{bc}-T^C_{ac}T^C_{bc}).
\]
A deleted pin is the zero observable in the complement, so the same
formula applies without exceptions. Since \(H=e^{2\phi}\), its full
fourth derivative, with four labelled slots \(a,b,c,c\), is
\[
 \begin{aligned}
 H_{abcc}(0)
 &=2\phi_{abcc}
   +4(\beta_{ab}\beta_{cc}+2\beta_{ac}\beta_{bc})\\
 &=4\bigl[G_{ac}\beta_{bc}+G_{bc}\beta_{ac}
             +\chi_c\beta_{ab}+\beta_{ac}\beta_{bc}\bigr].
 \end{aligned}
 \tag{CF13}
\]
The three pair partitions remain three labelled partitions when
their physical values coincide. For example \(a=b=c\) still gives
the ordinary fourth derivative, without adding or deleting a
factorial.

Differentiate CF10 in \(a,b,c,c\). By CF12, its right side is
\[
 4\bigl[G_{kc}P_x(a,b,c)+G_{xc}P_k(a,b,c)
        +G_{ac}P_{kxbc}+G_{bc}P_{kxac}\bigr].
\]
The first two terms of CF13, averaged using CF11, cancel exactly
the last two displayed terms. Divide by \(4\). The resulting
local identity is
\[
 \boxed{\quad
 G_{kx}E_{Q_{kx}}
       [\chi_c\beta^C_{ab}+\beta^C_{ac}\beta^C_{bc}]
   =G_{kc}P_x(a,b,c)+G_{xc}P_k(a,b,c).\quad}
 \tag{CF14}
\]
No rate, source, or adaptation has been changed in proving this
finite identity. Nonnegative linear combination in \(x\) gives its
full-source form with \(G_{kx}\) replaced by \(F_k\), \(G_{xc}\)
by \(F_c\), and \(P_x\) by \(P_X\).

## 4. Exact exploration of two disjoint marked components

Fix \(a,b\) with \(g=G_{ab}>0\), and first retain \(G_{kx}>0\).
The quantity
\[
 G_{kx}E_{Q_{kx}}[\chi_cT^C_{ab}]
 =\frac1{Z^2}
    \sum_{\substack{C\ni k,x,c\\a,b\notin C}}
       W_{kx}(C)Z_{\Lambda\setminus C}(0)
                    Z_{\Lambda\setminus C}^{\{a\}\triangle\{b\}}
 \tag{CF15}
\]
has an exact two-current interpretation. Take the two currents on
the full graph with sources
\((\{k\}\triangle\{x\},\{a\}\triangle\{b\})\). Require that their
union component containing the marked \(k,x\) be \(C\), contain
\(c\), and be disjoint from the marked \(a,b\) component.
Inside \(C\), the source sets are \((kx,\varnothing)\); on its
complement they are \((\varnothing,ab)\). Summing there gives
precisely the two partition factors in CF15.

Now explore the marked \(a,b\) component \(D\) first. Inside \(D\)
the sources are \((\varnothing,ab)\). Interchanging the names of
these two currents on \(D\) leaves their product weight unchanged,
so the internal sum is \(W_{ab}(D)\). On \(U=\Lambda\setminus D\)
the currents have sources \((kx,\varnothing)\) and the marked
root component must contain \(c\). Their unnormalized sum is
\[
 Z_U(0)^2\,G^U_{kx}Q^U_{kx}(c\in C)
   =Z_U(0)^2\,G^U_{kc}G^U_{xc},
\]
by the induced-graph version of CF11. If \(k,x\), or \(c\) is
deleted, both marked expressions are zero by the convention in
Section 2. Sum over \(D\) and use CF9:
\[
 \boxed{\quad
 G_{kx}E_{Q_{kx}}[\chi_cT^C_{ab}]
     =G_{ab}E_{D\sim Q_{ab}}[T^D_{kc}T^D_{xc}].\quad}
 \tag{CF16}
\]

This is a disjoint-component exploration identity. It does not
split a generic hit under the source-plus-vacuum law into two
independent sourced components. It inserts no extra vacuum
current. In particular, switching a generic hit through \(c\)
does not remove the alternating vacuum branches of the original
union component; no such first-hit factorization is used here.

All repeated endpoint cases are included. If \(k=x\), \(C\) is
the component of its retained vacuum-pair root. If \(a=b\), \(D\)
is likewise the component of its retained root, and \(T^C_{aa}\)
enforces that root's exclusion from \(C\). If marked endpoints
from the two groups coincide, the required disjoint event is
empty; the appropriate zero-extended factor on the right also
vanishes. If \(c=a\) or \(c=b\), the two sides are zero.
Thus parity cancellation never discards a mark.

By symmetry of the fourth cumulant and CF11, define
\[
 \alpha_k=gG_{kc}-P_k(a,b,c)=gE_{Q_{ab}}T^D_{kc},\qquad
 \alpha_x=gG_{xc}-P_x(a,b,c)=gE_{Q_{ab}}T^D_{xc}.
 \tag{CF17}
\]
Substitute \(\beta_{ab}=g-T^C_{ab}\) in CF14 and use
\(G_{kx}E\chi_c=G_{kc}G_{xc}\). Multiply by \(g\) and rearrange:
\[
 G_{kx}gE\beta_{ac}\beta_{bc}-P_kP_x
       =gG_{kx}E[\chi_cT^C_{ab}]-\alpha_k\alpha_x.
\]
Using CF16 and CF17 gives the exact individual-channel defect
\[
 \boxed{\quad
 G_{kx}G_{ab}E_{Q_{kx}}[\beta^C_{ac}\beta^C_{bc}]
      -P_k(a,b,c)P_x(a,b,c)
 =G_{ab}^2\operatorname{Cov}_{Q_{ab}}(T^D_{kc},T^D_{xc}).\quad}
 \tag{CF18}
\]

When \(G_{kx}=0\), \(k\) and \(x\) are in different independent
coupling components. A connected fourth cumulant cannot have
nonzero values with all three shared pins in both components,
so \(P_kP_x=0\). For each \(D\), only the covariance block of
its own coupling component can change; the covariance on the
right is also zero. When \(G_{ab}=0\), the fourth cumulants
containing the independent \(a,b\) blocks are zero. These facts
extend CF18 to raw zero channels without normalization.

Finally multiply CF18 by \(w_xq_aq_bq_c\) and sum over all
physical labels. The weighted trace has exactly the contraction
\[
 J_C=\sum_{a,b,c}q_aq_bq_cG_{ab}\beta^C_{bc}\beta^C_{ca}.
\]
The left terms become \(F_kE_{Q_k}J_C-U_k/4\); source linearity
turns the second random variable into \((T^Dw)_c\). This proves
CF5 with the entire original \(w\) retained.

## 5. A positive-semidefinite matrix defect and the full-source average

For every pair of original physical vertices \(k,x\), define
\[
 \mathcal K_{kx}
 =\sum_{a,b,c:G_{ab}>0}q_aq_bq_cG_{ab}^2
      \operatorname{Cov}_{Q_{ab}}(T^D_{kc},T^D_{xc}).
 \tag{CF19}
\]
For fixed \(a,b,c\), this is a nonnegative scalar times the
covariance matrix of the real random vector
\((T^D_{kc})_{k\in\Lambda}\). Therefore \(\mathcal K\succeq0\).
This PSD statement concerns \(\mathcal K\), not \(B_C\).
It supplies no entrywise sign for \(\mathcal K\) or for
\((\mathcal K w)_k=\mathcal S_k\).

Define symmetric matrices using unnormalized zero channels:
\[
 \mathcal V_{kx}=G_{kx}E_{Q_{kx}}J_C,\qquad
 \mathcal U_{kx}=4\sum_{a,b,c}q_aq_bq_cP_k(a,b,c)P_x(a,b,c).
\]
The pair-component law is symmetric in the marked endpoints:
if they differ, the source current connects them, so they
belong to the same union component. Equation CF18 gives
\[
 \boxed{\quad \mathcal V-\tfrac14\mathcal U=\mathcal K\succeq0.\quad}
 \tag{CF20}
\]
For all finite \(q\ge0\), let
\[
 \mathcal R_{kx}
 =G_{kx}E_{Q_{kx}}[M_C^3+3M_C\tau_C+2J_C],\qquad
 \mathcal H=GD_qGD_qGD_qG.
\]
The equality portion of old OC3 gives
\[
 \boxed{\quad \mathcal R=6\mathcal H-4\mathcal K,\qquad
                 \mathcal R\preceq6\mathcal H.\quad}
 \tag{CF21}
\]
To be precise about the point-source use: OC3's finite identities
OC7--OC16, through its exact cancellation, do not use \(qF\le w\).
That inequality first enters its final chain estimate OC18.
Thus the equality proof applies to each point-source column
with arbitrary finite \(q\), including when that point source
would not itself be an adapted experiment. Alternatively,
apply the same displayed finite derivative identities directly
with \(X=\sigma_x\); they give the same column formula.
The new averaged probability statement below uses only the
original adapted full source in CF1.

CF21 is an inequality between symmetric matrices. No separate
claim that \(\mathcal R\) is PSD is made. In particular, one
cannot simply remove retained fees from this matrix inequality
in Loewner order. Removing them below is a scalar operation
under a positive component probability law.

If \(w\ge0\) is nonzero, \(V_X=w^{\mathsf T}Gw>0\). Terms with
\(w_k>0\) have \(F_k\ge w_k>0\), and
\(\sum_kw_kF_k=V_X\), so \(\overline Q_X\) in Section 1 is a
well-defined probability measure. Equivalently its component
marginal has the old double-source partition form
\[
 \overline Q_X(C)=\frac{Z_{\Lambda\setminus C}(0)^2}{V_XZ^2}
                   \sum_{k,x}w_kw_xW_{kx}(C).
\]
It samples an ordered pair of original source endpoints with
mass \(w_kw_xG_{kx}/V_X\), then their original source-plus-vacuum
component. Repeated endpoints retain their marked root.

The quadratic defect is exactly
\[
 w^{\mathsf T}\mathcal K w
 =\sum_{a,b,c:G_{ab}>0}q_aq_bq_cG_{ab}^2
       \operatorname{Var}_{Q_{ab}}((T^Dw)_c)\ge0.
 \tag{CF22}
\]
Moreover
\[
 E_{\overline Q_X}[M_C^3+3M_C\tau_C+2J_C]
       =\frac{w^{\mathsf T}\mathcal Rw}{V_X},\qquad
 GD_qF\le Gw=F,\qquad (GD_q)^3F\le F.
 \tag{CF23}
\]
The last iteration is entrywise and uses nonnegative \(GD_q\).
Therefore \(w^{\mathsf T}\mathcal H w\le V_X\). Substitute CF21
and CF22 in CF23 to prove CF6, including the retained variance
defect, then drop the nonnegative component fees to obtain
\(E_{\overline Q_X}M_C^3\le6\).
The rate constraints or the source are not reoptimized for
this averaging. This result is uniform over the stated full
finite-graph class, but its root law is \(\overline Q_X\).

## 6. A full-positive-source obstruction to a termwise sign shortcut

Take the five distinct physical vertices with bipartition
\(\{k,x\}\) and \(\{a,b,c\}\), all six edges of \(K_{2,3}\),
and the same fixed finite \(J>0\) on each edge. There are no
other edges. Write \(u=\tanh J\in(0,1)\). Under the original
\(D\sim Q_{ab}\), the marked vertices \(a,b\) must be joined
in \(D\). Every such path uses \(k\) or \(x\). Thus at least
one of these two vertices is deleted, giving
\[
 T^D_{kc}T^D_{xc}=0\quad\hbox{for every }D.
\]
Both means are nevertheless strictly positive. The component
\(D=\{a,b,x\}\) has positive original integer-current weight:
choose count one on \(ax,bx\) in its sourced current and
zero elsewhere in its two internal currents. The two vacuum
currents on the complement and the zero crossing counts
contribute positive weight in CF9. The complement is then
the positive edge \(kc\), so \(T^D_{kc}=u>0\).
The component \(\{a,b,k\}\) similarly gives \(T^D_{xc}=u>0\).
Consequently
\[
 \mu_k=E_{Q_{ab}}T^D_{kc}>0,\qquad
 \mu_x=E_{Q_{ab}}T^D_{xc}>0,\qquad
 \operatorname{Cov}_{Q_{ab}}(T^D_{kc},T^D_{xc})
       =-\mu_k\mu_x<0.
 \tag{CF24}
\]
These facts include all integer and even counts; selecting a
single positive-weight configuration only proves positivity
of the displayed component event and does not replace its law.

A point source at \(x\) alone would make observation rates at
\(a,b,c\) zero under adaptation. To obtain a genuinely active
summand in the stated original full-positive class, define
\[
 \varepsilon=\frac{\mu_k\mu_x}{10}>0,\qquad
 w=\delta_x+\varepsilon\mathbf1_{\Lambda},\qquad
 F=Gw,\qquad q_i=\frac{w_i}{F_i}>0.
 \tag{CF25}
\]
This is one fixed finite full-positive source, with exactly
its own \(qF=w\). Since \(0\le T^D_{kc}\le1\) and
\(0\le(T^D\mathbf1)_c\le5\), each of
\(E[T^D_{kc}(T^D\mathbf1)_c]\) and
\(E T^D_{kc}\,E(T^D\mathbf1)_c\) belongs to \([0,5]\).
Hence the absolute covariance is at most \(5\), and CF24 gives
\[
 \begin{aligned}
 \operatorname{Cov}_{Q_{ab}}(T^D_{kc},(T^Dw)_c)
 &=-\mu_k\mu_x+
   \varepsilon\operatorname{Cov}_{Q_{ab}}
                       (T^D_{kc},(T^D\mathbf1)_c)\\
 &\le-\tfrac12\mu_k\mu_x<0.
 \end{aligned}
 \tag{CF26}
\]
The corresponding multiplier \(q_aq_bq_cG_{ab}^2\) is strictly
positive. Thus this is an admissible strictly negative summand
in CF5. All rates also satisfy \(q_i\le1\). If the true spectral
cap is included in the finite contract, it holds exactly:
\(v=\sqrt{D_q}F>0\) has \(Av=v\). Symmetry and
\(2|z_iz_j|\le z_i^2v_j/v_i+z_j^2v_i/v_j\) give
\(\|A\|_{\rm op}\le1\); the eigenvalue gives equality.

The example disproves the proposed association assertion for
these two deleted correlations and the individual-label
strong payment in CF18. It does not prove that the sum
\(\mathcal S_k\) is negative: all the other ordered labels,
including repeated labels, remain present. It does not
disprove \(U_k\le4F_kEJ_C\), the weaker fee comparison discussed
in Section 10, or the general-graph bare bound \(6\).
It is fully compatible with the PSD matrix statement CF20.

## 7. Exact integration of the original currents on a forest

Now suppose that the positive-coupling graph is a forest.
Fix \(k\) with \(F_k>0\) and a source endpoint \(x\) with
positive mixture weight. Work first in their common positive
tree. For each edge \(e\), write \(u_e=\tanh J_e\in(0,1)\),
and let \(K=[k,x]\) be the unique path, a singleton if \(k=x\).

Cut any edge of the tree. The sum modulo two of the source
parities on one side determines that edge's parity. Therefore
the first original current has odd count exactly on \(K\)
and even count elsewhere, while the vacuum current is even
on every edge. These parities impose all constraints on a
tree. Since the original weights are products, summing the
counts with those fixed parities leaves independence across
edges. On \(K\) the union is occupied with probability one.
On each other edge the exact occupied-union probability is
\[
 1-\Pr(n_e^{(1)}=0\mid{\rm even})
       \Pr(n_e^{(2)}=0\mid{\rm even})
 =1-\cosh(J_e)^{-2}=u_e^2.
 \tag{CF27}
\]
These outside occupancies are independent. This is an exact
integration of all original integer weights, including every
positive even multiplicity. It is not a substitution of a
different cluster model for the currents. The complete root
component contains \(K\) and all branches connected to it
through these occupied edges; disconnected occupied edges
elsewhere do not belong to the root component.

The free zero-field spin correlations on a tree are
\(G_{uv}=\prod_{e\in[u,v]}u_e\). This follows from a fair
reference spin and independent edge bonds of means \(u_e\).
On the induced complement of a connected \(C\),
\[
 T^C_{uv}=G_{uv}\mathbf1_{\{[u,v]\cap C=\varnothing\}},\qquad
 \beta^C_{uv}=G_{uv}\mathbf1_{\{[u,v]\cap C\ne\varnothing\}}.
\]
For \(u=v\), the path is the singleton and the formula gives
exactly the required diagonal deletion indicator.

Give three marked slots \(a,b,c\), allowing physical
coincidences, and let \(v\) be their median in the tree.
The common segment of \([c,a]\) and \([c,b]\) is
\(I=[c,v]\). A connected vertex set \(C\) meeting both paths
must meet \(I\): the path between its two intersection
vertices is contained in \(C\) and meets their common segment.
The converse is immediate. Thus \(C\) meets both paths if
and only if it meets \(I\).

If \(K\) and \(I\) intersect, the event is certain. Otherwise
there is one bridge path between these two disjoint connected
sets. The root component hits \(I\) if and only if all bridge
edges are occupied. By CF27 its probability is the product
of their \(u_e^2\)'s. With an empty bridge product equal to one,
\[
 \boxed{\quad
 E_{Q_{kx}}[\beta^C_{ac}\beta^C_{bc}]
     =G_{ac}G_{bc}\prod_{e\in{\rm bridge}(K,I)}u_e^2.\quad}
 \tag{CF28}
\]
There is no factor for branches outside this bridge. Those
branches are integrated with their full original law.

## 8. Four labelled spins and the complete edge comparison

For four labelled spin slots \(y_1,y_2,y_3,y_4\) in this tree,
choose either side of each edge \(e\), and let \(t_e\) count
the number of slots on that side, with multiplicity. Then
\[
 -\tfrac12\kappa_4(y_1,y_2,y_3,y_4)
       =\prod_eu_e^{f(t_e)},\qquad
 f(t)=\min(t,4-t),\quad t=0,1,2,3,4.
 \tag{CF29}
\]
Here is a direct proof that includes repeated physical pins.
The independent bond expansion gives exponent one for an
edge cutting an odd number of the four slots and exponent
zero for an even cut in the four-spin moment. For a product
of two pair correlations, that edge's exponent is the
number of paired paths crossing it.

All edges with a \(2+2\) cut, if any exist, induce the same
unordered partition of the four labelled slots. Indeed two
different \(2+2\) partitions would cross, whereas edge cuts
of a tree are compatible. Choose the pairing within that
common partition. It has exponent zero on every \(2+2\)
edge and exponent one on every \(1+3\) edge, so its product
equals the four-spin moment. The other two pairings each
have exponent two on every \(2+2\) edge and exponent one
on every \(1+3\) edge. They coincide and each equals the
product in CF29. Subtracting all three pair products from
the four-spin moment proves CF29. If no \(2+2\) edge
exists, all three pair products equal the four-spin moment,
and the same formula follows.

This argument counts labelled slots, not distinct physical
vertices. Coincident slots always fall on the same side
of every edge, so the cut and pairing proof still applies.
It gives, for example, \(-\kappa_4(u,u,u,u)/2=1\) and
\(-\kappa_4(u,u,v,v)/2=G_{uv}^2\), with no limiting
argument or additional physical vertices.

For a fixed edge, let \(r\in\{0,1,2,3\}\) count the slots
\(a,b,c\) on its chosen side; write
\(s=\mathbf1_{\{k\text{ on that side}\}}\) and
\(t=\mathbf1_{\{x\text{ on that side}\}}\).
Let \(\delta_e=1\) when that edge separates the entire
path \(K\) from the entire path \(I\), equivalently when
it is a bridge edge in CF28. The two products to compare
have the following exponents:
\[
 \begin{array}{c|c}
 P_k(a,b,c)P_x(a,b,c)& f(r+s)+f(r+t)\\
 G_{kx}G_{ab}G_{ac}G_{bc}
        \displaystyle\prod_{e\in{\rm bridge}(K,I)}u_e^2&
 |s-t|+r(3-r)+2\delta_e.
 \end{array}
 \tag{CF30}
\]
The term \(r(3-r)\) counts the three pair paths between
the labelled observation slots, including their repeated
physical values.

If \(s\ne t\), the path \(K\) crosses the edge, so
\(\delta_e=0\). For \(r=0,1,2,3\), both exponents are
respectively \(1,3,3,1\).

If \(s=t=0\), both root endpoints lie on the other side.
The median lies on the chosen side exactly when at least
two of the observation slots lie there. For \(r=0,1,2,3\),
\(\delta_e\) is respectively
\(0,0,\mathbf1_{\{c\text{ on that side}\}},1\).
In the \(r=1\) case, \(I\) either stays on the other side
or crosses the edge, so it is not wholly separated from
\(K\). In the \(r=2\) case, \(I\) is wholly on the chosen
side precisely when \(c\) is on that side.
Thus the exact comparison is

| \(r\) | \(f(r)+f(r)\) | \(r(3-r)+2\delta_e\) |
|---:|---:|---:|
| 0 | 0 | 0 |
| 1 | 2 | 2 |
| 2 | 4 | \(2+2\mathbf1_{\{c\text{ on that side}\}}\) |
| 3 | 2 | 2 |

The left exponent is at least the right exponent in every
case. If \(s=t=1\), choose the complementary side of the
edge and use the same table. These cases exhaust every
labelled configuration; no enumeration program is used.

More precisely the only extra exponent is two on an edge
which separates both \(a,b\) from all three \(k,x,c\).
Let \(\mathcal E_{ab\mid kxc}\) denote these edges. CF28--30
give the following exact product identity and inequality:
\[
 \begin{aligned}
 P_k(a,b,c)P_x(a,b,c)
 &=G_{kx}G_{ab}E_{Q_{kx}}[\beta^C_{ac}\beta^C_{bc}]
                    \prod_{e\in\mathcal E_{ab\mid kxc}}u_e^2\\
 &\le G_{kx}G_{ab}E_{Q_{kx}}[\beta^C_{ac}\beta^C_{bc}],
 \end{aligned}
 \tag{CF31}
\]
because \(0<u_e<1\). If coincident pins make the stated
separation impossible, its edge set is simply empty.

For a forest, positive-weight source endpoints are in
the root's positive tree. If any observation slot is
outside that tree, both sides of CF31 are zero: connected
cumulants cannot join independent components, and the
root deletion changes no covariance in the other tree.
Zero-coupling edges may therefore be removed first.
Singleton trees and zero-rate roots require no separate
continuity argument.

Multiply CF31 by the original nonnegative
\(w_xq_aq_bq_c\) and sum over every ordered triple and
every original source endpoint. The trace contraction
following CF18 gives
\[
 U_k/4\le F_kE_{Q_k}J_C,\qquad
 F_kE_{Q_k}[M_C^3+3M_C\tau_C+2J_C]\le6H_{3,k}.
 \tag{CF32}
\]
The first comparison proves the strong payment.
The second follows by subtracting \(4F_kEJ_C\) from
the old exact identity CF4. Iterating \(GD_qF\le F\)
gives \(H_{3,k}\le F_k\).
Finally \(M_C,\tau_C,J_C\ge0\): the last sign follows
from its explicit sum of nonnegative matrix entries.
This proves CF7 and its bare third-moment consequence.

## 9. Sharpness on forests from the previously proved WPT family

The Ising 3.3.9 WPT main, complete review, and actual
author acceptance were originally obtained through the
GitHub plugin at the fixed commit
4df1a13a71a6d8f7d496d51d2186f4be167560b3.
They have been freshly read again from those unchanged
local exact-byte caches for this note.
WPT is used only for the lower constant and the stated
scope boundary, not for CF5, CF6, or the upper CF7.

Fix one \(u\in(0,1)\). On the path \(0,\ldots,N\), use the
same finite edge coupling \(\operatorname{arctanh}u\) for
all \(N\), root \(0\), and the original full positive data
\[
 w_i=u^{N-i},\qquad
 F_i=w_i\left(N-i+\sum_{d=0}^{i}u^{2d}\right),\qquad
 q_i=\left(N-i+\sum_{d=0}^{i}u^{2d}\right)^{-1}.
 \tag{CF33}
\]
WPT4--7 prove \(q_iF_i=w_i\), \(F_0>0\), \(q_0>0\),
and the true spectral norm exactly one.
WPT8--12 prove that the source endpoint is uniform,
its path is forced, and the full two-vacuum extension
uses the exact outside probability \(u^2\).
These are members of the forest class of CF7.

WPT20 proves convergence of the unrescaled original
mass to \({\rm Exp}(1)\). Its WPT21 finite estimate, for
every fixed \(0<\theta<1\), is
\[
 \sup_N E_{Q_0}e^{\theta M_C}
 \le\frac1{1-\theta}+\frac{e^\theta}{1-u^2}.
\]
This bound yields actual uniform integrability of
\(M_C^3\), and WPT22 consequently gives
\[
 \lim_{N\to\infty}E_{Q_0}M_C^3=\Gamma(4)=6,\qquad
 \sup_{\text{finite adapted forests},\,F_k>0}
                         E_{Q_k}M_C^3=6.
 \tag{CF34}
\]
The equality of the supremum combines WPT's old lower
example with this note's upper bound; only the latter
and this combination are new here.
This does not assert a corresponding lower constant
for the differently weighted \(\overline Q_X\).

## 10. The remaining general-root payment and research boundary

Combining CF4 and CF5 on a general finite graph gives
the exact rewritten equality
\[
 F_kE_{Q_k}[M_C^3+3M_C\tau_C+2J_C]
          =6H_{3,k}-4\mathcal S_k.
\]
The strong desired fee comparison \(U_k\le4F_kEJ_C\)
is exactly \(\mathcal S_k\ge0\). The weaker sufficient
comparison proposed by root,
\[
 U_k\le F_kE_{Q_k}[3M_C\tau_C+6J_C],
\]
is exactly
\[
 4\mathcal S_k+F_kE_{Q_k}[3M_C\tau_C+2J_C]\ge0.
\]
Either would imply the bare fixed-root bound \(6\);
the weaker comparison need not imply the stronger one.
The general-graph PSD result pays the quadratic full-source
average, whereas a fixed root requires an individual
coordinate \((\mathcal K w)_k\). PSD alone does not pay
that coordinate. CF26 blocks a term-by-term association
proof but is not a counterexample to the aggregated target.

The old estimate \(U_k\le4H_{3,k}\) cannot be relabelled
as payment by the retained component fees. Likewise,
a first-hit source switch leaves the full alternating
source/vacuum branches and does not by itself yield
a Hamiltonian-chain or Kac recursion. This note neither
assumes that recursion nor supplies it.

The proof adds no general fixed positive parameter bound
for \(E_{Q_k}e^{\lambda M_C}\), no universal factorial
recursion, and no new limit construction. WPT already
excludes a full-class uniform bound at \(\lambda\ge1\);
the positive range below one remains unproved here.
The independently developed OC4/OM all-moment and PG/PT
Gram results keep their own scopes and are not premises
of this note. The Gaussian-source application retains
its original source and rates; the forest upper bound
does not change the cubic lattice into a forest.

Neither the fixed-root nor the double-source law is
the original Gram root-pair law with its inner-product
weight. Even in the equality case \(qF=w\), the exact
coincidence \(w_kF_k=q_kF_k^2\) only identifies the
unnormalized root factor. With the old RP definitions
\[
 g_k(C,D)=\langle B_C,B_D\rangle_{\rm HS},\qquad
 \mathcal T_0=4\sum_kq_kF_k^2\|E_{Q_k}B_C\|_{\rm HS}^2,
\]
the nonzero-tensor case has the exact relation
\[
 \Pi_0(k,C,D)=\frac{4V_X}{\mathcal T_0}\,
       \overline Q_X(k,C)Q_k(D)g_k(C,D)\qquad(qF=w).
\]
The second component and its full Gram weight remain.
Neither CF6 nor the matrix inequality CF21 removes them.
None of CF5--7 bounds the common actual-output
factor \((p_C^0)^2(p_D^0)^2/p^3\), its inverse Gram
factor, or its moving Hessian/score contraction.
The original positive-time relative posterior budget
and full three-dimensional conformal scaling-limit
goal remain **OPEN**.

## 11. Exact provenance, actual reading, and formation roles

The direct mathematical predecessors are this unit's
[RP original component and covariance identities](https://github.com/TheorySwampland/ising-model/blob/66db65ab170ca7b90a0975f4200100c215edb10d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/root-pair-posterior-budget.md)
and the unchanged
[OC3 exact third-order cancellation](https://github.com/TheorySwampland/ising-model/blob/8349ed84188ebcb93e17beaa57fd9a6627b8887b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/original-current-occupation-third.md).
The local RP file has one additional terminal LF compared
with its recorded canonical blob; the source manifest
binds both identities without altering either convention.
The actual OC3 acceptance supplies its one existing
complete nonauthor vote; that vote is not transferred.
The HM repeated-spin formula is credited through its
explicit OC3 restatement and the proof in Section 3.
No CJN or all-order deletion monotonicity premise is
needed for any new result here.

The WPT inputs are the unchanged fixed-commit
[main](https://github.com/TheorySwampland/ising-model/blob/4df1a13a71a6d8f7d496d51d2186f4be167560b3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/weighted-current-path-threshold.md),
[complete review](https://github.com/TheorySwampland/ising-model/blob/4df1a13a71a6d8f7d496d51d2186f4be167560b3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/weighted-current-path-threshold-review.md),
and [actual author acceptance](https://github.com/TheorySwampland/ising-model/blob/4df1a13a71a6d8f7d496d51d2186f4be167560b3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/weighted-current-path-threshold-acceptance.md).
Their mathematical author remains the WPT author
/root/source_split_review in Ising 3.3.9.
Their independent review is historical to that work
and adds no vote for this note.

CO freshly read OC3 main LF 1--240 and 241--460,
its source JSON LF 1--307, its actual author acceptance
LF 1--107, and RP main LF 1--267. CO freshly read the
WPT main LF 1--220 and 221--440, its complete review
LF 1--132, and its actual author acceptance LF 1--78.
Each adopted final range was displayed without an unread
truncated middle. One preliminary aggregate display
was truncated; the affected source/acceptance readings
were recovered by complete subsequent displays.
HM/DC author lines LF 1--4 were freshly read for
attribution; their older complete readings are recorded
in OC3, not represented as new complete readings here.

Targeted filename and text searches of the available own
work and occupation caches found the OC3 third-moment
identity/bound and the earlier low/Gram moments, but no
same double-source cubic-six statement. This is a
limited local priority check, not an exhaustive search
of the literature or a new complete NW/NL ancestor audit.
The double-source law and the earlier one-/two-point
identities retain their earlier authorship.
Only the source manifest's explicitly recorded ranges
are claimed as new reading.

Root separately performed a targeted immutable-source
priority audit during the file-service interruption.
Root read deletion-energy-response.md in full, LF
1--170 and 171--371, and native-witness-response.md
only at LF 1--35 and 170--300. Root found the
mixed-source retained coefficient-six identity already
in DE5, the earlier bounds ten in DE7/DE19, the
unpaid pure-six third-moment problem in DE17 and its
final section, and the original double-source law in
NW2. Those identities, laws, and earlier bounds are
not new contributions of this note. This is root's
actual reading, not CO's, and is used for priority
and scope attribution; the new proofs above use the
explicitly stated, fully CO-read OC3/RP interfaces.
The source record identifies the received exact
remote cache and root reading record.

CO derived CF14--18, the fixed-channel covariance
defect, the original \(K_{2,3}\) negative covariance,
the forest bridge formula, and the complete edge
comparison. Root supplied the stronger retained-fee
research direction, identified the positive-source
adaptation issue in the point-source counterexample,
and supplied its full-positive perturbation repair.
CO checked that repair with the explicit epsilon in
CF25. After receiving the general defect, root supplied
the PSD matrix construction and the original full-source
variance-weighted averaging argument in CF19--23.
CO hand-checked their constants, zero channels, and
law before incorporating them.

Root's checks or further contributions before freeze
remain on the author side. Earlier RP/HM/DC/OC3,
matrix-mark, Gram, or peer WPT authorship and review
roles do not become an independent vote here. No
additional helper beyond the two named authors
participated in forming this candidate.
No mathematical program, enumeration, simulation,
CAS, floating check, or old test was run. Python,
only through uv, is used for text/identity administration.
AGENTS2 was not read. Only new files in this note's
own occupation_research subdirectory are written by
CO for this task. No older frozen mathematical input,
other unit, or remote ref is modified by this
candidate's file operations.

The main and its companion source must be actually
read back in full and then bound by a separate freeze
manifest. That subsequent record will state the
actual identities and readback coverage. Adoption
requires a new complete nonauthor review and true
author reception. Author checks contribute zero
independent votes.
