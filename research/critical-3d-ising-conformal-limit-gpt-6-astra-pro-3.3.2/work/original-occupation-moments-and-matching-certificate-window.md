# Original-current occupation moments and a matching-certificate window

**Unit Ising 3.3.2. Formation author and writer: /root (Lacia).**
**Date: 2026-10-12 UTC. Complete analytic manuscript; full nonauthor review PASS.**
Actual author acceptance and reviewer verification are complete; see the [full reception reader](review-original-occupation-moments-and-matching-certificate-window.md).
The original non-Gaussian conformal scaling-limit problem remains OPEN.

The original susceptibility endpoint row has a useful probability
normalization for calculations: its complete component has mean size
exactly the susceptibility and a controlled second moment. This gives
a fixed positive fraction of large components in that same row.
The mean Gaussian touch cost is small, so a positive fraction can
simultaneously have large size and small touch cost. Applying MD on
this event removes its previously unpaid event-mass premise for this
particular choice of thresholds.

The conclusion concerns the touch and matching upper certificates
for the true inverse loss. Their lower bounds do not lower-bound the
true inverse loss. The matching conclusion becomes a divergence
statement only under an explicit scale condition; the touch
certificate diverges without that additional condition.

## 1. Unchanged physical law and normalization

Fix real \(R\ge1\), \(s>0\), with
\[
 w_x=e^{-|x|^2/(2R^2)},\quad W=\sum_xw_x,\quad
 C_R=E_{\beta_c}^{\rm f}\Big(\sum_xw_x\sigma_x\Big)^2,\quad
 \lambda=C_R/W,\quad
 \beta=\beta_c-\frac{s}{6\lambda}\in(0,\beta_c).
 \tag{OT1}
\]
All currents and auxiliary laws in this paper are at this fixed
strictly subcritical \(\beta\); \(C_R\) remains the critical variance.
Write \(G(x,y)=G_\beta(x,y)\) and
\(\chi=\sum_yG(0,y)<\infty\).

For every original endpoint \(y\), the two independent factorial
currents have sources \(\varnothing\) and
\(\{0\}\triangle\{y\}\), each with its actual source partition.
Let \(C\) be the complete positive-union component of the physical
root 0, including positive even counts and the root when \(y=0\).
The [EFNR](https://github.com/TheorySwampland/ising-model/blob/a55f101d6bedfb2343391a50de0b8e6659af19f8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/exterior-field-normalizer-loss-and-subcritical-response.md) fixed-subcritical construction makes \(C\) finite almost
surely. Retain
\[
 \nu=\lambda^{-1}\sum_yG(0,y)
       P_\beta^{\varnothing,\,\{0\}\triangle\{y\}},\qquad
 D_\chi=\nu(1)=\chi/\lambda,\qquad Q=\nu/D_\chi .
 \tag{OT2}
\]
The probability \(Q\) is used only to state moment identities.
Every conclusion for the original row restores \(D_\chi\).
No factor \(w_y\), changed source, FK history prior or cost tilt is
inserted in the original measure.

## 2. The primary two-visit input, including its subtraction

The primary input is Aizenman--Duminil-Copin,
[arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4),
Appendix A, Lemma A.1 and Proposition A.3, specifically
A.10, A.12 and A.13. Their complete relevant displayed proofs were
read directly. These finite-current statements are dimension
independent; the paper's four-dimensional scaling theorem is not
an input. [OSMP12](https://github.com/TheorySwampland/ising-model/blob/462b7549abcd3e884526f2bce83735e16363dd64/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/one-sided-current-mass-payment.md) already uses their weaker two-chain consequence.
The extra subtraction below is retained from A.13, with consistent
physical labels.

On a finite connected positive-coupling graph, put
\(H(a,v)=\{a\leftrightarrow v\}\) in the union of the two currents.
For currents with sources \(a\triangle b,a\triangle c\), A.13 says
\[
 P^{a\triangle b,a\triangle c}(H(a,v))
 \le P^{a\triangle b,\varnothing}(H(a,v))
    +P^{\varnothing,a\triangle c}(H(a,v))
    -P^{\varnothing,\varnothing}(H(a,v)).
 \tag{OT3}
\]
Its finite proof decomposes the component of \(v\) on the
disconnection event. The exact exterior source-partition ratio
lies in \([0,1]\) by GKS. Applying the same decomposition twice
gives the subtraction in OT3. This use requires neither FKG for
currents nor a comparison of arbitrary increasing current events.

Switching on the event that \(u\) is visited changes the two source
sets to \(0\triangle u,u\triangle y\), without changing their union.
Use OT3 with common root \(u\), and then the one-visit identity
on its three right-hand terms. The result is
\[
\begin{split}
 G(0,y)P^{\varnothing,0\triangle y}(u,v\in C)
 \le{}&
 G(0,v)G(v,u)G(u,y)
 +G(0,u)G(u,v)G(v,y)\\
 &-G(0,u)G(u,y)G(u,v)^2 .
\end{split}
\tag{OT4}
\]
The one-visit identity used here is
\[
 G(0,y)P^{\varnothing,0\triangle y}(u\in C)
       =G(0,u)G(u,y).
 \tag{OT5}
\]
The source sets use symmetric difference throughout. With common
root \(u\), the vacuum term from OT3 equals \(G(u,v)^2\).
It is not a new independent current probability. Coincident
roots, endpoints and visits are
included. If \(u=v\), OT4 is exactly OT5; if \(u=0\), its first
and last terms cancel. Empty-source cases of OT3 reduce to an
identity. These checks preserve the diagonals needed for size
moments.

For finite graphs with a zero source correlation the undivided
term is assigned zero. Equivalently these inequalities follow by
positive-coupling approximation; no undefined divided law is used.
The original infinite lattice has positive correlation at each
fixed endpoint by a finite positive path.

## 3. Occupation moments in the actual endpoint probability

Let \(h:\mathbb Z^3\to[0,\infty)\) be bounded, and define
\[
\begin{split}
 Z_h(C)&=\sum_{u\in C}h_u,\qquad
 F_h(u)=\sum_vG(u,v)h_v,\\
 A_h&=\sum_uG(0,u)h_uF_h(u),\\
 B_h&=\sum_{u,v}G(0,u)h_uh_vG(u,v)^2 .
\end{split}
\tag{OT6}
\]
Boundedness of \(h\) and \(\chi<\infty\) imply
\(F_h\le\|h\|_\infty\chi\) and
\(A_h,B_h\le\|h\|_\infty^2\chi^2\).
The choice \(h=1\) is an occupation observable of the finite
component, not a nonsummable magnetization field.

Divide OT5 by \(\chi\) and sum in \(y\); its left side is
exactly \(Q(u\in C)\).
Translation invariance gives \(\sum_yG(u,y)=\chi\), and hence
\(Q(u\in C)=G(0,u)\).
Sum OT4 in the same way. This gives the actual two-site bound
\[
 Q(u,v\in C)
 \le G(0,v)G(v,u)+G(0,u)G(u,v)-G(0,u)G(u,v)^2 .
 \tag{OT7}
\]
Every term in each of the three sums below is absolutely summable.
Multiplication by \(h_uh_v\), Tonelli for the nonnegative terms,
and interchange of \(u,v\) in the first term yield
\[
 \boxed{\quad E_QZ_h=F_h(0),\qquad
             E_QZ_h^2\le2A_h-B_h\le2A_h. \quad}
 \tag{OT8}
\]
One may first sum over finite sets and then increase them; the
separate finite bounds just displayed justify the subtraction.
Thus no unbounded observable has been passed through cylinder
convergence without a majorant.

For \(N=|C|\) and \(B=\sum_vG(0,v)^2\), the exact simplifications are
\[
 1\le B\le\chi,\qquad
 \boxed{\ E_QN=\chi,\quad
         E_QN^2\le2\chi^2-\chi B,\quad
         \operatorname{Var}_Q N\le\chi(\chi-B).\ }
 \tag{OT9}
\]
The physical root gives \(N\ge1\). Neither an exponential size tail
nor any higher-step extension of the two-visit inequality is used.

For any nonnegative square-integrable \(Z\) of positive mean and
\(0<\theta<1\), split its mean at \(\theta EZ\) and use
Cauchy--Schwarz to get
\((1-\theta)EZ\le (EZ^2\,Q(Z\ge\theta EZ))^{1/2}\).
Applying this elementary inequality to OT9 proves
\[
 Q(N\ge\theta\chi)\ge
 \frac{(1-\theta)^2}{2-B/\chi}\ge\frac{(1-\theta)^2}{2}.
 \quad\text{In particular}\quad
 \nu(N\ge\chi/2)\ge D_\chi/8 .
 \tag{OT10}
\]
Closed thresholds include their atoms and impose no integrality
assumption on the real number \(\theta\chi\).

For general \(h\) with \(F_h(0)>0\), OT8 also gives
\[
 Q(Z_h\ge\theta F_h(0))
 \ge\frac{(1-\theta)^2F_h(0)^2}{2A_h}
 \ge\frac{(1-\theta)^2F_h(0)}{2\sup_uF_h(u)} .
 \tag{OT11}
\]
This weighted occupation statement is separate from the later
matching application.

## 4. Fixed-parameter thermodynamic meaning of these moments

Use free boxes containing 0, with the same fixed \(\beta\) and
the same infinite critical \(\lambda\) in the row denominator.
The finite row has endpoint factor \(G_\Lambda(0,y)/\lambda\).
EFNR gives convergence on complete finite component vertex sets
at each fixed \(\beta,y\). In particular the one- and two-visit
probabilities converge.

For the first-moment sum over \(y,u\), OT5 is dominated by
\(\|h\|_\infty G(0,u)G(u,y)/\lambda\), whose total is
\(\|h\|_\infty\chi^2/\lambda\).
For the second-moment sum over \(y,u,v\), drop the subtraction
in OT4 and dominate by
\[
 \frac{\|h\|_\infty^2}{\lambda}
 [G(0,v)G(v,u)G(u,y)+G(0,u)G(u,v)G(v,y)] .
 \tag{OT12}
\]
Its total is \(2\|h\|_\infty^2\chi^3/\lambda<\infty\).
Free-volume GKS supplies these same infinite-volume majorants
for every finite box. Countable dominated convergence therefore
passes the actual first and second finite-row moments, not just
their upper bounds. The finite row masses converge to
\(D_\chi\), and their probability normalizations converge to \(Q\).
No third moment, rate uniform in \(y\), or changing-temperature
limit is required.

This argument treats each fixed \(R,s,\beta\) first. Only the
already infinite-volume resulting inequalities will later be
applied to a varying real-scale family.

## 5. Gaussian occupation and the exact touch mean

Write \(F_u=F_w(u)\) and \(F_0=F_w(0)\). Two full-Gaussian facts are
\[
 0<F_u\le F_0,\qquad F_u\ge w_uF_0,\qquad
 1\le F_0\le2^{3/2}\lambda .
 \tag{OT13}
\]
For the first upper bound, the summable translation-invariant
covariance has nonnegative Fourier transform, and the lattice
Gaussian has nonnegative Fourier transform by Gaussian
periodization. Their convolution is positive definite, so its
absolute value is at most its value at 0; it is positive in
position space. For the lower bound, write
\(F_u=w_u\sum_zG(0,z)w_z\cosh(u\cdot z/R^2)\).
These are the same full-source facts used in [EG13](https://github.com/TheorySwampland/ising-model/blob/3c981e22bf05d7edd743811f451065a16d0f712d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/endpoint-confinement-and-original-inverse-loss-bound.md) and [SX](https://github.com/TheorySwampland/ising-model/blob/388e0d5856a451fe6857237ffcade012a7a1a895/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/original-susceptibility-row-sixth-cumulant-bound.md)/[GT](https://github.com/TheorySwampland/ising-model/blob/4c14d330620cd5d8a42b44c25f04377767e7d44c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/growing-component-small-loss-and-finite-amplitude-hybrid.md).

For clarity, the last constant retains the original temperature
and variance normalization. The lower bound on \(F_u\) gives
\(V_\beta(w)\ge F_0 W_{R/\sqrt2}\).
Gaussian periodization writes
\[
 W_t=(\sqrt{2\pi}t)^3
             \sum_{k\in\mathbb Z^3}e^{-2\pi^2t^2|k|^2}.
 \tag{OT14}
\]
The last sum decreases with \(t>0\), so
\(W_R/W_{R/\sqrt2}\le2^{3/2}\).
As \(V_\beta(w)\le C_R=\lambda W_R\), OT13 follows.
There is no cutoff of the Gaussian tail.
In particular OT11 gives
\(Q(Z_w\ge\theta F_0)\ge(1-\theta)^2/2\).

For a fixed complete vertex hole \(C\), use the actual free
induced graph on \(D=\mathbb Z^3\setminus C\), and the original
ordered-pair touch contribution
\[
\begin{split}
 T_C&=\sum_{\{u,v\}\cap C\ne\varnothing}w_uw_vG(u,v)
       =2A_C-V_\beta(w1_C),\\
 A_C&=\sum_{u\in C}w_uF_u,\qquad
 A_R=\sum_uw_uF_uG(0,u).
\end{split}
\tag{OT15}
\]
The first sum is over ordered pairs and includes all diagonals.
All summands are nonnegative and
\(V_\beta(w1_C)\le A_C\), hence \(A_C\le T_C\le2A_C\).
Using the exact first occupation probabilities from OT8 gives
\[
 \boxed{\quad
 E_QT_C=2A_R-E_QV_\beta(w1_C),\qquad
 A_R\le E_QT_C\le2A_R\le2F_0^2 .
 \quad}
 \tag{OT16}
\]
The final inequality uses \(F_u\le F_0\) and
\(\sum_uw_uG(0,u)=F_0\). These are expectations under the original
endpoint probability, without any matching or field reweighting.

Define the touch certificate using this same \(T_C\):
\[
 J_{\rm touch}=\nu\big((T_C/C_R)^{-1/2}\big).
 \tag{OT17}
\]
The root diagonal gives \(T_C\ge1\), so this finite quantity is
well-defined. Convexity of \(x^{-1/2}\), OT16 and OT13 imply
\[
 \boxed{\quad
 J_{\rm touch}\ge
 D_\chi\sqrt{\frac{C_R}{2A_R}}
 \ge\frac{D_\chi\sqrt{C_R}}{\sqrt2F_0}
 \ge\frac{D_\chi}{4}\sqrt{\frac W\lambda}.
 \quad}
 \tag{OT18}
\]
This is a lower bound for a specified upper certificate.

## 6. The elementary susceptibility lower mass bound

Here is a finite-free proof of the usual mean-field susceptibility
lower bound, included to keep the original mass visible.
For a finite nearest-neighbor graph \(\Lambda\), let
\(\chi_\Lambda(x)=\sum_zG_\Lambda(x,z)\) and
\(M_\Lambda(\beta)=\max_x\chi_\Lambda(x)\).
The finite zero-field Lebowitz derivative bound, retained as [HU3](https://github.com/TheorySwampland/ising-model/blob/3c981e22bf05d7edd743811f451065a16d0f712d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/homogeneous-deletion-loss-inverse-half-row.md),
gives, after summing \(z\) and unordered lattice edges,
\[
 0\le\frac d{d\beta}\chi_\Lambda(x)
 \le\sum_{\{a,b\}\in E_\Lambda}
       [G_\Lambda(x,a)\chi_\Lambda(b)
        +G_\Lambda(x,b)\chi_\Lambda(a)]
 \le6M_\Lambda\chi_\Lambda(x).
 \tag{OT19}
\]
The degree bound is six and each unoriented edge is counted once.
The finite maximum of analytic functions is locally Lipschitz.
At almost every point its derivative is a derivative of a
maximizing function, so \(M_\Lambda'\le6M_\Lambda^2\).
Since \(M_\Lambda\ge1\), integration gives
\[
 \frac1{M_\Lambda(\beta)}
 \le\frac1{M_\Lambda(\beta_c)}+6(\beta_c-\beta).
 \tag{OT20}
\]
For increasing free boxes, \(M_\Lambda(\beta)\le\chi_\beta\) by
GKS and translation invariance of the infinite free state, while
\(M_\Lambda(\beta)\ge\chi_\Lambda(0)\to\chi_\beta\).
At \(\beta_c\), the retained critical susceptibility divergence
gives \(M_\Lambda(\beta_c)\to\infty\). Passing OT20 proves
\[
 \chi_\beta\ge\frac1{6(\beta_c-\beta)},\qquad
 \boxed{D_\chi\ge1/s.}
 \tag{OT21}
\]
Only this lower mass bound is obtained. No scale-uniform upper
bound on \(D_\chi\) is asserted. There is no infinite-volume
susceptibility derivative or change of current boundary law in
this proof.

The retained all-real Gaussian/source bounds through EFNR are
\(W_R\asymp R^3\), \(\lambda_R\to\infty\) and
\(\lambda_R\le L R^2\) for some fixed \(L<\infty\).
Combining them with OT18--OT21 gives, at every fixed \(s>0\)
on the sufficiently large admissible real-\(R\) tail,
\[
 \boxed{\qquad J_{\rm touch}\ge c_s\sqrt R\longrightarrow\infty .
 \qquad}
 \tag{OT22}
\]
The actual inverse loss satisfies \(J\le J_{\rm touch}\), so
OT22 supplies no lower bound on \(J\).

## 7. A positive original-current event for the MD application

Use the fixed-hole [MD](https://github.com/TheorySwampland/ising-model/blob/462b7549abcd3e884526f2bce83735e16363dd64/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/matching-cost-dilution-upper-bound.md) cost at the same \(\beta\):
\[
 M_C=E_{\eta\ {\rm original\ vacuum}}\,
     E_{\omega\ {\rm fresh\ free\ deleted\ FK}}
       \mathfrak m_{\partial(\eta\cap K_C)}(\omega;w1_D).
 \tag{OT23}
\]
All odd clusters, including zero source mass, remain in its
minimum matching. \(K_C\) contains every edge incident to \(C\).
This is a conditional auxiliary mean, never a samplewise loss
lower bound. PM/[PML](https://github.com/TheorySwampland/ising-model/blob/e294524bac94a08eba8a95aebb31375137c06ab3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/complete-current-deletion-parity-matching-bridge.md) gives
\(T_C+M_C\le\Delta_C\le C_R\).
MD supplies
\[
 \frac{M_C}{C_R}\le
 \frac{K_\beta W}{\lambda(1+|C|^{2/3})},\qquad
 K_\beta=500e^{12\beta}
              \frac{1+\tanh^4\beta}{\tanh^4\beta}.
 \tag{OT24}
\]
This use of MD includes its actual vacuum, fixed-hole and original
complete-component passages. The finite FK reciprocal mechanism
is credited to the separately received PMB/PW sources as well.

Choose the following actual event and positive real bounds:
\[
\begin{split}
 \tau_R&=\frac{32F_0^2}{C_R},\qquad
 E_R=\{N\ge\chi/2,\ T_C/C_R\le\tau_R\},\\
 h_R&=\frac{K_\beta W}
                {\lambda[1+(\chi/2)^{2/3}]},\qquad
 q_R=\min\{1,\tau_R+h_R\}\in(0,1].
\end{split}
\tag{OT25}
\]
OT10 gives \(Q(N\ge\chi/2)\ge1/8\).
Markov's inequality and OT16 give
\(Q(T_C/C_R>\tau_R)\le1/16\).
Taking their difference proves the unconditional finite-parameter
statement
\[
 \boxed{\quad Q(E_R)\ge1/16,\qquad \nu(E_R)\ge D_\chi/16. \quad}
 \tag{OT26}
\]
No independence between size and touch is assumed. The argument
uses the strict complement of the closed touch threshold, so
atoms are preserved. If \(\tau_R\ge1\), that complement is empty
and the same lower bound remains valid.

Write \(a_C=(T_C+M_C)/C_R\) and
\(J_{\rm match}=\nu(a_C^{-1/2})\).
On \(E_R\), OT24 gives \(a_C\le q_R\), while everywhere
\(C_R^{-1}\le a_C\le1\).
Split the inverse integral over \(E_R\) and its complement:
\[
 \boxed{\qquad
 J_{\rm match}\ge
 D_\chi\left[1+\frac{q_R^{-1/2}-1}{16}\right],
 \qquad J\le J_{\rm match}\le J_{\rm touch}.
 \qquad}
 \tag{OT27}
\]
Thus the event-mass premise of MD33 is paid for the particular
thresholds in OT25. This does not establish arbitrary MD event
masses or an upper tail estimate for the actual deletion loss.

## 8. The exact conditional scale obstruction

Fix \(s>0\). Since \(\lambda_R\to\infty\), eventually
\(\beta_R(s)\in[\beta_c/2,\beta_c)\), where \(K_\beta\) is bounded.
OT13 gives \(\tau_R\le256\lambda_R/W_R\to0\).
Consequently the explicit condition
\[
 \frac{W_R}{\lambda_R\chi_{\beta_R(s)}^{\,2/3}}
        \longrightarrow0
 \tag{OT28}
\]
implies \(q_R\to0\). OT21 and OT27 then imply
\(J_{\rm match}\to\infty\), in addition to
\(J_{\rm match}/D_\chi\to\infty\).
The susceptibility upper mass gate is not needed for this
one-sided certificate obstruction.

Using only the proved lower \(\chi\ge\lambda/s\), a sufficient
condition for OT28 is
\[
 \frac{W_R}{\lambda_R^{5/3}}\longrightarrow0,
 \quad\text{equivalently, using }W_R\asymp R^3,\quad
 \frac{\lambda_R}{R^{9/5}}\longrightarrow\infty .
 \tag{OT29}
\]
This condition is not established here. For illustration only,
if a specified family had \(\lambda_R\ge cR^p\) with
\(9/5<p\le2\), the displayed bound would imply
\(J_{\rm match}\ge c_s'R^{5p/6-3/2}\) eventually.
Indeed \(\lambda/W=O(R^{-1})\),
\(W/\lambda^{5/3}=O(R^{3-5p/3})\), and the latter decays no
faster than \(R^{-1/3}\) in this \(p\)-range. Constants may
depend on the stated family and on \(s\).
No pure-power law, exponent value or such family is inferred.

In particular even a diverging matching certificate cannot be
substituted as a lower bound for \(J\): its direction is
\(J\le J_{\rm match}\). Nor does it upper-bound the surviving-pair
loss \(d_C\), since the known relation is \(M_C\le d_C\).
The true deletion loss can exceed the auxiliary costs used here.
The new positive event is an event of size and touch, not an
event of small true loss.

## 9. Contribution, source scope and remaining obligations

The work here takes the primary one-/two-visit relations into the
unchanged susceptibility endpoint probability, including the
vacuum subtraction, and proves the actual first/second moment
passage. OT16--OT22 identify the touch certificate's behavior.
OT25--OT27 then give a fixed positive original-current event for
MD and its precisely conditional scale obstruction.
The two-visit theorem and the mean-field susceptibility bound are
credited inputs/mechanisms, not priority claims.

The full primary Lemma A.1 and Proposition A.3 proof sections were
actually read at the fixed v4 URL. OSMP was read completely as a
source locator and comparison; its query/history law and later
results are not new premises. Its acceptance status was not
newly established by this locator read and is not used as proof authority.
The exact EFNR/LNR and HU/EG/SX/GT source bodies, complete reviews
and actual acceptance records are retained at their previously
recorded personal reading scopes. No source author's reading
becomes this author's reading.
The new MD main and full independent report were actually read,
as was the later 353-LF peer reception report. Its actual 219-LF
author acceptance, 93-LF reviewer verification and 161-LF formation
record were subsequently read in full, with the separate root
reception recorded after its 18:18:38 UTC identity checkpoint.
That source's fresh-FK reciprocal mechanism
overlap is explicitly credited, without importing the peer
critical history probability.

The [source/formation ledger](../input/batch125-source-index.json) will bind the exact direct objects
and distinguish prior full reading, new full reading, selected
primary sections and identity-only checks. It will not claim
a new whole audit of all cited ancestors, an independent vote
for an author's own work, or a literature-wide priority result.
No coefficient in the original model, normalization, endpoint
measure, complete deletion or full Gaussian has been changed.

The original task still requires the fixed positive pure-power
normalization and exponent, the unique all-real-mesh field law
and all real Schwartz mixed moments, non-Gaussianity, the full
stated OS/clustering conditions, smooth separated Schwinger
functions and full Möbius covariance including special conformal
transformations. These results pay none of the outstanding
positive Binder, susceptibility upper mass, true joint small-loss
tail or conformal/uniqueness requirements. The already proved
field-law-to-required-moment transfer remains available.

All proofs and deductions are analytic. No mathematical program,
enumeration, simulation, symbolic checker, old checker or received
mathematical helper was executed. Document operations are limited
to retrieval, full text, exact copies, links, JSON and cryptographic
identities. Only new files in this formation directory were written;
other units and all frozen prior bodies remain unchanged.
