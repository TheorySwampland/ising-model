# CEA: conditional original-Gram exit amplification on finite trees

**Unit:** Ising 3.3.5. **Natural-batch candidate:** 65.
**Mathematical authors:** /root and /root/batch59_adoption_resume.
**Status:** author manuscript; **0 independent mathematical votes**.
A new full nonauthor review and subsequent actual author acceptance are pending.
The original three-dimensional critical non-Gaussian conformal scaling-limit
problem remains **OPEN**.

This result identifies a limitation of the MCS/STPL stopping route. It constructs
actual supported component records and actual positive ordered Gram labels for
which both unstopped exit costs are arbitrarily large, while the stopped
likelihood and stopped two-port loss retain their proved uniform bounds.
The conclusion is conditional on a possibly rare original record. It asserts
neither divergence of the original Gram average nor failure on critical
three-dimensional lattices.

## 1. Precise statement and unchanged objects

Use the original finite zero-field, free-boundary ferromagnetic experiment,
source, complete current law, once-Gram law and notation of MCS2–9 and ST2–11.
In particular, with the full observed signal \(s_i=\sqrt{q_i}\sigma_i\),
\[
G_{ij}=E_0[\sigma_i\sigma_j],\quad F=Gw,\quad
A=\operatorname{Cov}_0(s),\quad \rho=\|A\|_{\rm op},
\]
\[
R_C(z)=\frac{\zeta_{V\setminus C}(z)}{\zeta_V(z)},\quad
K_t=R_C(O_t)^2R_D(O_t)^2,\quad
O_t=t s+B_t^{\rm raw},
\]
and all original observations use this one common actual output.
Write \(d_C=\mathbf m-\widetilde{\mathbf m}_{V\setminus C}\),
\(Y_t=\|d_C(O_t)\|^2+\|d_D(O_t)\|^2\), and
\(\mathfrak m=M_C+M_D\).
The stopping rule is exactly MCS's \(p=2\) first positive return:
\[
\sigma=\inf\left\{v>0:\int_0^vY_u\,du-\mathfrak m v/7\ge0\right\},
\qquad \theta(t)=t\wedge\sigma.                                  \tag{CEA1}
\]
It is not the time-zero hit or a new stopping rule.

**Theorem.** For every previously fixed deterministic \(t>0\) and every finite
\(L\ge0\), there exists a finite connected tree, finite strictly positive edge
couplings, source \(w_x=1\) at every vertex and strictly positive rates at every
vertex, satisfying
\[
qF\le w,\qquad 0<\rho\le3/4,\qquad 0<\mathfrak m\le1/3,          \tag{CEA2}
\]
and a supported original component record \((k,C,D)\), with \(D=C\), such that:

1. The active root has \(q_k=1/12>0\), \(F_k>0\), and
   \(\Pi_0(k,C,C)>0\).
2. There are distinct physical vertices \(i,j\), with
   \(B_C(i,j)B_D(i,j)>0\), so the original ordered-label probability
   \(B_C(i,j)B_D(i,j)/g(C,D)\) is strictly positive.
3. The physical two-port region \(B=V\setminus\{i,j\}\) and its genuine
   ST7 interaction loss \(\mathsf e\) satisfy
   \(0\le\mathsf e\le\kappa_0\), where the same finite constant
   \(\kappa_0=\tfrac12\log\cosh(2J)\) may be fixed for all examples.
4. For the supported extended record \(U=(k,C,C,i,j)\),
\[
 E[K_t\mathbf1_{\{\sigma\le t\}}\mid U]>L,\qquad
 E[K_t\mathsf e(O_t)\mathbf1_{\{\sigma\le t\}}\mid U]>L.          \tag{CEA3}
\]
5. Nevertheless, for every finite \(v\ge0\), the existing MCS/STPL bounds apply:
\[
 E[K_{\theta(v)}^2\mid U]\le1,\qquad
 E[K_{\theta(v)}\mathsf e(O_{\theta(v)})\mid U]
 \le \frac{\sqrt6}{2}\rho v.                                  \tag{CEA4}
\]
The same example satisfies both inequalities in CEA3. Every final model has
all rates and all tree-edge couplings strictly positive. Zero auxiliary
parameters occur only inside the proof of finite-model continuity.

## 2. Connected tree, complete spectral cap and original adaptation

Fix \(a=1/12\) and any fixed \(J>0\), for example \(J=1\).
There are \(n\ge2\) three-vertex blocks
\(\{c_r,u_r,v_r\}\), \(1\le r\le n\).
Join \(c_r\) to each of its two leaves \(u_r,v_r\) with coupling \(J\).
Join consecutive centers \(c_r,c_{r+1}\) with coupling \(\delta>0\).
This is a finite connected tree. Put
\[
q_{u_r}=q_{v_r}=a,\quad q_{c_1}=a,\quad
q_{c_r}=\varepsilon>0\ (r\ge2),\qquad w_x=1,
\]
\[
0<\varepsilon\le \frac{a}{n-1},\qquad
0<\tanh\delta\le\frac12,\qquad
C=D=\{c_1,\ldots,c_n\},\quad k=c_1.                            \tag{CEA5}
\]
Thus \(q_x\le a\), \(M_C=a+(n-1)\varepsilon\le2a\), and
\(\mathfrak m=2M_C\le4a=1/3\).

For completeness, the zero-field tree correlation formula is elementary:
choose one root spin and the edge products \(\sigma_x\sigma_y\) as coordinates.
This is a bijection, and the Gibbs weight factors into independent edge
products with mean \(\tanh J_e\). Therefore \(G_{xy}\) is the product of
\(\tanh J_e\) along the unique path from \(x\) to \(y\).
If \(x\) belongs to block \(r\) and \(y\) to block \(s\), this gives
\(0\le G_{xy}\le b^{|r-s|}\), where \(b=\tanh\delta\).
The within-block bound is \(G_{xy}\le1\), including \(x=y\).
Consequently every full-graph row satisfies
\[
F_x=\sum_yG_{xy}
\le3\sum_{s=1}^n b^{|r-s|}
\le3\frac{1+b}{1-b}\le9.                                     \tag{CEA6}
\]
In particular \(q_xF_x\le9a=3/4\le w_x\) on every vertex.
Also \(A_{xy}=\sqrt{q_xq_y}G_{xy}\) has every row sum at most \(9a\).
Its symmetric nonnegative matrix norm is at most this maximum row sum,
so the complete observation covariance satisfies \(\rho\le3/4\).
Since \(A_{kk}=a>0\), its norm is positive.
No observed block is omitted, and no source-free spectral exception is used.

## 3. Supported complete current event and positive ordered label

The component \(C\) in CEA5 has positive probability under the original \(Q_k\).
One explicit event uses the source term \(x=k\), whose coefficient is \(w_k=1\).
In the first current, put occupation exactly \(2\) on every center-chain edge
and \(0\) on every leaf edge; put the second current identically \(0\).
All current boundaries are empty, as required by
\((x\triangle k,\varnothing)=(\varnothing,\varnothing)\).
Every center-chain edge has strictly positive current weight
\(\delta^2/2!\). The complete positive-support component of the retained
physical root \(k\) is exactly \(C\).
This uses positive even occupancies and the coincident physical source/root;
it does not erase the root or reduce the integer currents modulo two.
The positive complement partition factor and \(F_k>0\) then give \(Q_k(C)>0\).

The original Gram support is also positive. Indeed
\(B_C(k,k)=q_k=a\), so \(g(C,C)=\|B_C\|_{\rm HS}^2\ge a^2>0\).
The active coefficient \(f_k=\sqrt a F_k\) is positive, and the original
finite \(T_0\) is positive. Thus
\(\Pi_0(k,C,C)=4f_k^2Q_k(C)^2g(C,C)/T_0>0\).
This proves support without claiming that its probability is uniformly large.

Select the ordered pair \(i=u_1,j=v_1\). The zero-field tree formula gives
\(G_{ij}=r:=\tanh^2J>0\), independent of \(n,\delta,\varepsilon\).
After deleting all centers, all leaves are independent isolated zero-field
spins. Consequently
\[
B_C(i,j)=a r>0,\qquad
\pi(i,j\mid k,C,C)=\frac{a^2r^2}{g(C,C)}>0.                    \tag{CEA7}
\]
This is precisely the original conditional ordered label from ST24;
there is no new tilt or second Gram factor. Conditioning on this initial
record leaves the actual spin/output experiment unchanged.

## 4. The genuine two-port observable

Take \(B=V\setminus\{u_1,v_1\}\). Every physical edge from \(B\) to its
complement ends at \(u_1\) or \(v_1\); these are distinct leaves in the same
connected physical graph. There is no direct edge between them.
Thus this is a valid ST7 region, not a condition on sampled-current support.

Integrate all internal spins other than \(c_1\). Because the remaining tree
is attached to \(c_1\) alone, its two positive pinned weights can be written
as a positive constant times \(\exp(\lambda(z)\sigma_{c_1})\).
Let \(H(z)=h_{c_1}+\lambda(z)\). The four endpoint weights, after removing
their irrelevant common factor, are
\(\cosh(H(z)+J(\epsilon_i+\epsilon_j))\).
Their interaction coefficient is therefore
\[
\begin{split}
\kappa(H)
&=\frac14\log
\frac{\cosh(H+2J)\cosh(H-2J)}{\cosh^2H}\\
&=\frac14\log\left(1+\frac{\sinh^2(2J)}{\cosh^2H}\right).
\end{split}                                                   \tag{CEA8}
\]
At zero output, flip symmetry gives \(H(0)=0\), so
\(\kappa_0=\kappa(0)=\tfrac12\log\cosh(2J)=\operatorname{arctanh}r\).
The real two-port loss is exactly
\[
\mathsf e(z)=\kappa_0-\kappa(H(z)),\qquad
0\le\mathsf e(z)\le\kappa_0.                                  \tag{CEA9}
\]
It is strictly positive whenever \(H(z)\ne0\).
All internal observations are retained inside \(\lambda(z)\).
The endpoint fields cancel from the cross ratio, but their outputs remain
in the actual observation law and in \(K_t\).

In addition to this elementary formula, the STPL finite physical-region
bounds apply unchanged:
\(\eta\le2\rho\), \(\|\nabla\mathsf e\|^2\le\rho\mathsf e\),
and \(\mathscr L\mathsf e\le\eta/2\), with the complete actual generator.
These are adopted ST8 conclusions, not newly claimed comparisons of
deletion matrices or signed fields.

## 5. Strict one-block amplification and finite tensorization

Temporarily set \(\delta=0\), and set \(\varepsilon=0\) on centers \(r\ge2\);
keep \(q_{c_1}=a\). These auxiliary limits are finite graphs with fixed \(n\).
The blocks and their actual outputs are then independent. Deleting \(C\)
leaves all \(2n\) leaves isolated, so \(R_C\) and \(K=R_C^4\) factor by block.

For a block \(r\ge2\), only its two leaves are observed with rate \(a\).
Their original prior has correlation \(r=\tanh^2J\); their deleted prior is
independent. Let \(p_t\) and \(p_t^0\) be their strictly positive actual and
deleted output densities on the two leaf coordinates.
Both signals have squared norm \(2a\), hence their common Gaussian factors
cancel and
\[
R_0=\frac{p_t^0}{p_t}
=\frac{1}{1+r\tanh(h_u)\tanh(h_v)},\qquad
E_{\rm actual}R_0=1.                                         \tag{CEA10}
\]
This ratio is bounded between \(1/(1+r)\) and \(1/(1-r)\).
It is not almost surely constant when \(t>0\): for instance,
\(E_{\rm actual}[O_uO_v]=t^2ar>0\), whereas the deleted output has
zero cross moment. Therefore strict convexity of \(x\mapsto x^4\) gives
\[
b_t:=E_{\rm actual}R_0^4>1,\qquad b_t<\infty.                  \tag{CEA11}
\]
This is an expectation under the original output; the deleted law only
identifies the correctly directed likelihood ratio.

In block \(1\), let \(R_1\) be its deletion ratio with all three rates equal
to \(a\). In the decoupled limit, \(H=h_{c_1}=\sqrt a O_{c_1}\).
At fixed \(t>0\) this field has a continuous strictly positive Gaussian
mixture density, so \(P(H=0)=0\). CEA8–9 show that its loss
\(\mathsf e_1\) is strictly positive almost surely. Thus the constants
\[
d_t:=E[R_1^4]>0,\qquad
\alpha_t:=E[R_1^4\mathsf e_1]>0                               \tag{CEA12}
\]
are finite. They depend on \(t,a,J\), not on \(n\).
Independence of the finitely many blocks now yields the exact auxiliary
identities
\[
E K_t=d_t b_t^{\,n-1},\qquad
E[K_t\mathsf e(O_t)]=\alpha_t b_t^{\,n-1}.                     \tag{CEA13}
\]
Both diverge with \(n\), since \(b_t>1\).
No independent-output substitution has been made within either factor
of \(K_t=R_C(O_t)^2R_D(O_t)^2\).

## 6. Returning to strictly positive rates and a connected tree

For each chosen finite \(n\), both expectations in CEA13 are continuous
as \((\delta,\varepsilon)\to(0,0)\) through positive values.
Here is an explicit finite justification, avoiding a claim of uniform
continuity across \(n\).

Keep a raw Brownian vector on all \(3n\) coordinates, even at rate zero,
and write the fixed-time expectation as the finite sum over spin assignments
with prior weights \(\mu_\delta(\sigma)\), followed by Gaussian integration of
\(O_t=t\sqrt q\,\sigma+B_t^{\rm raw}\).
The finite prior weights are continuous in \(\delta\), and every normalized
partition ratio is a continuous function of \(\delta,\sqrt\varepsilon\)
and this output. Pure-noise coordinates at rate zero cancel from the
likelihood ratios. The four positive pinned weights defining \(\mathsf e\)
are also continuous.

For domination, put \(S_J=2nJ+(n-1)\delta\). The normalized zero-field prior
has density relative to uniform spins at least \(e^{-2S_J}\).
Consequently
\[
\zeta_V(h)\ge e^{-2S_J}\prod_{x\in V}\cosh h_x,\qquad
\zeta_{V\setminus C}(h)=\prod_{\text{leaves }x}\cosh h_x,
\]
\[
0<R_C(h)\le e^{2S_J}\prod_{c\in C}\operatorname{sech}h_c
\le e^{2S_J},\qquad K_t\le e^{8S_J}.                           \tag{CEA14}
\]
For fixed \(n\) and bounded \(\delta\), this is a finite deterministic
dominating constant. Together with \(0\le\mathsf e\le\kappa_0\), it proves
both expectation continuities by dominated convergence of the finite sum
of Gaussian integrals.

Given the prescribed \(t,L\), choose \(n\ge2\) so large that CEA13 gives
\[
d_t b_t^{\,n-1}>L+2,\qquad
\alpha_t b_t^{\,n-1}>L+\frac{3\sqrt6}{8}t+1.                  \tag{CEA15}
\]
Then choose strictly positive \(\delta,\varepsilon\) sufficiently small
to preserve
\[
E K_t>L+1,\qquad
E[K_t\mathsf e(O_t)]>L+\frac{3\sqrt6}{8}t,                    \tag{CEA16}
\]
while also imposing the parameter restrictions in CEA5.
All conditions can hold simultaneously because those restrictions allow
arbitrarily small positive parameters at this fixed \(n\).
This completes the construction inside the class of final strictly
positive connected models. The possibly tiny value \(Q_k(C)\) remains
strictly positive by the explicit even-current event in §3.

## 7. Actual exit costs and the scope of the obstruction

Apply MCS19 with \(p=2\) to this supported record.
It gives \(0<\sigma<\infty\) almost surely and the first bound in CEA4.
Conditional Cauchy–Schwarz implies \(E K_{\theta(t)}\le1\).
Since \(K_t=K_{\theta(t)}\) on \(\{t<\sigma\}\),
\[
E[K_t\mathbf1_{\{t<\sigma\}}\mid U]\le1,\qquad
E[K_t\mathbf1_{\{\sigma\le t\}}\mid U]\ge E[K_t\mid U]-1>L.
                                                                    \tag{CEA17}
\]
For the actual positive two-port loss, ST18 and nonnegativity give
\[
E[K_t\mathsf e(O_t)\mathbf1_{\{t<\sigma\}}\mid U]
\le E[K_{\theta(t)}\mathsf e(O_{\theta(t)})\mid U]
\le\frac{\sqrt6}{2}\rho t\le\frac{3\sqrt6}{8}t.                \tag{CEA18}
\]
Subtract CEA18 from CEA16 to obtain the second inequality in CEA3.
These are deterministic-time original \(K_t\) exit costs. There is no
replacement of \(K_t\) by \(K_\sigma\) on exited paths and no
purported stopped-endpoint density \(p_\sigma\).

Thus no finite upper bound depending only on the fixed time and the
uniform constants in CEA2, CEA4, CEA9 and the ST8 potential bounds can
control either conditional exit cost for all supported records in this
finite class. In particular, a pointwise-in-record closing step based
solely on stopped \(L^2\), bounded two-port loss and its existing gradient/
generator estimates is false, even for positive ordered Gram labels.

This is not an obstruction to every proof using more information.
The construction does not estimate the small original probability of
the selected record or its label. It therefore does not show that
\(E_{\Pi_0}E[K_t\mathbf1_{\{\sigma\le t\}}\mid U]\), or the corresponding
loss average, is unbounded. The original once-Gram average, relationships
between record rarity and likelihood amplification, and special critical
three-dimensional geometry remain possible routes. No replacement law,
changed rate schedule for an already fixed experiment, or conclusion
about the original infinite-volume scaling limit is inferred.

## 8. Direct dependencies and actual author roles

MCS supplies the original laws, likelihood direction, true \(p=2\) stopping
rule, strict positive finite return and stopped \(L^2\) result.
STPL supplies the actual physical two-port definition, adopted ST8 bounds
and ST18's stopped loss estimate. Their equations are used at their
stated finite hypotheses, all verified here.
The tree correlation formula, positive current support event, strict
one-block fourth-moment amplification, finite continuity construction,
positive original ordered label and CEA3 are proved in this manuscript.

The writing author /root/batch59_adoption_resume devised the connected
star-block amplification and its nonzero same-component ordered loss,
and supplied the hand proof. Root directed the exit-payment research,
required an actual supported finite-model obstruction, suggested the
explicit coincident-source positive-even current event, and clarified the
conditional-versus-Gram-average boundary. Both are mathematical authors;
neither supplies an independent review vote.
Previous MCS/STPL reviewers and their votes are not transferred to CEA.

At formation, MCS has a recorded complete nonauthor PASS and actual root
author acceptance. STPL has a recorded complete nonauthor PASS; its actual
author acceptance is still pending at the source snapshot. This manuscript
does not pre-sign that acceptance or CEA's own review.
Only the direct files and actual reading depths listed in the compact
source are bound. No mathematical program, enumeration, simulation or CAS
was used. Python through uv is reserved for byte/JSON/text administration.
Other units and frozen predecessors are unchanged; AGENTS2 was not read.
