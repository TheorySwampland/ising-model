# Growing real spin records: conditional field laws and reconstruction

**Unit:** Ising 3.3.10.  
**Batch:** 12, 2026-10-11 UTC.  
**Author:** /root.  
**Read baseline:** 36dd5e1c01205d9a62dc71c9704ccd316e4aabaa.  
**Status:** PASS after complete nonauthor review by /root/history_stress;
the author has read back the entire review.  
**Reviewed mathematical freeze:** 4a0cb8a80504093e6bb0c1df4fa40bee01e5cc23,
27243 bytes, 653 lines.  
**Independent review:** [growing-record-response-review.md](growing-record-response-review.md),
Git blob e4b09acdb945117a22c80c9b9b726c7a364b1432,
20462 bytes, 416 lines. This status update does not change GR1--GR33.

The squared-attachment inequality FT15 controls the conditional
expectation of each fixed Lipschitz field observable. This paper
supplies the additional compactness argument needed to control the
whole random conditional field law, gives a quantitative rate for
each fixed polynomial, and proves an actual spin-sampling
reconstruction bound in the opposite query regime. These are
statements about the original free field, or a displayed downward
free state. They do not construct its critical scaling limit.

All mesh assertions retain exactly the original mesh set and
normalization of M0. In particular, no all-small-mesh premise is
created from a sampled-mesh bound. A later, separately specified
fresh graph experiment is not identified with a physical current
posterior. The distinction between weak-law and total-variation
control is proved by an example inside the actual Ising model.

## 1. Premises and the one adopted prediction inequality

Let \(\mathcal A\subset(0,1/4]\) accumulate at zero. Let
\(b_a\ne0\), and use the original critical, zero-field, unit
nearest-neighbor free Gibbs state \(\mu\) on \(\mathbb Z^3\).
Assume M0 on \(\mathcal A\): for one fixed nonnegative Schwartz
bump \(f_0\ge1\) on \([-2,2]^3\),
\[
 \sup_{a\in\mathcal A}
 \mu\!\left[\left(b_a\sum_x\sigma_xf_0(ax)\right)^2\right]
 \le\mathfrak M<\infty .
 \tag{GR1}
\]
At each mesh, a deterministic comparison state \(\mu_{K_a}\)
may have couplings \(0\le K_{a,e}\le\beta_c\), with only finitely
many differing from \(\beta_c\). It is always the corresponding
infinite-volume free, zero-field state. Put
\[
 \Phi_a=b_a\sum_{x\in\mathbb Z^3}\sigma_x\delta_{ax},
 \qquad q_a=\frac{a^3}{|b_a|}.
 \tag{GR2}
\]
The unmodified state is included. The number of changed edges may
grow with the mesh; no field or pinning is hidden in \(K_a\).

Fix an integer \(m>3\). Write \(H_{k,m}\) for the completion of
\(C_c^\infty(\mathbb R^3;\mathbb R)\) under
\[
 \|f\|_{H_{k,m}}^2
 =\sum_{|\alpha|\le k}\int_{\mathbb R^3}
                (1+|z|^2)^m|\partial^\alpha f(z)|^2\,dz .
 \tag{GR3}
\]
Set \(H_0=H_{2,m}\), \(E_0=H_0^*\). DS24--DS30 give a fixed
nonnegative envelope \(\rho_0(z)\ge\|\delta_z\|_{E_0}\) with
finite macroscopic box-supremum norm \(\mathcal W(\rho_0)\).
They also give constants \(C_0,C_H<\infty\), depending only on
the displayed M0 and fixed space, such that, uniformly in all
these meshes and downward states,
\[
 \mu_{K_a}\|\Phi_a\|_{E_0}^2\le C_0,\qquad
 h_a(u):=|b_a|\sum_x\rho_0(ax)G_{K_a}(x,u)
                   \le C_H q_a .
 \tag{GR4}
\]
The field sum converges absolutely in \(E_0\), for every spin
configuration at each fixed mesh. This is more than an almost
sure definition.

A record \(\mathcal R_a\) is either a fixed finite collection of
actual spins, or the following spin-only adaptive transcript.
An independent seed in a standard Borel space is drawn first;
each query site \(U_i\) is a measurable function of that seed and
previous actual spin answers. The terminal time \(T\) is an
almost surely finite stopping time for this filtration. The
record contains the seed, query sites, terminal time and answers.
Repeat queries are allowed. Define the actual attachment budget
\[
 \varepsilon_a
   =E_{K_a}\sum_{i\le T}h_a(U_i)^2
   \le C_H^2q_a^2E_{K_a}T .
 \tag{GR5}
\]
The left side may be finite even when the right side is not.
Repeat queries may be omitted from the left side, because their
martingale increments vanish. Deterministic finite records are
the special case of a deterministic query list.

The adopted FT15 theorem, including its finite-box and stopping
proof, is
\[
 \operatorname{Var}_{K_a}
 \bigl(E_{K_a}[F(\Phi_a)\mid\mathcal R_a]\bigr)
 \le \operatorname{Lip}_{E_0}(F)^2\varepsilon_a .
 \tag{GR6}
\]
It holds for every fixed real Lipschitz \(F\). Its external input
is exactly the single-pin use of Ding--Song--Sun Theorem 1.1
proved in FT1--FT9; the rest is an exact Doob decomposition.
The record conditions are part of the theorem. An auxiliary
current history selecting sites is not automatically such a record.

## 2. A common compact embedding, with no assumed field limit

Use a weaker field space, obtained by strengthening the test norm:
\[
 H_1=H_{3,m+1},\qquad E=H_1^*,\qquad
 J:E_0\longrightarrow E .
 \tag{GR7}
\]
The inclusion \(H_1\hookrightarrow H_0\) is dense, continuous of
norm at most one, and compact. Here are the compactness details.
On a fixed ball, the \(H_1\) bound is an ordinary \(H^3\) bound;
local Rellich compactness gives convergence in \(H^2\) on that
ball, after restriction to a slightly larger ball. Outside radius
\(R\), the sum of weighted squared derivatives of order at most
two in the \(H_0\) norm is at most
\((1+R^2)^{-1}\|f\|_{H_1}^2\). A diagonal subsequence on integer
balls, followed by this uniform tail bound for differences, is
Cauchy in \(H_0\). Density follows because the common
\(C_c^\infty\) core is dense in \(H_0\).

The dual \(J\) is therefore compact, injective and of norm at
most one. For each \(L>0\), the set
\[
 C_L=J\{v\in E_0:\|v\|_{E_0}\le L\}
 \quad\hbox{is compact in }E,\qquad
 \sup_{a,K_a}\Pr(J\Phi_a\notin C_L)\le C_0/L^2 .
 \tag{GR8}
\]
To see that this image of the closed ball is closed as well as
relatively compact, take a weakly convergent subsequence in the
reflexive Hilbert space \(E_0\). Compactness of \(J\) makes its
images converge strongly to the image of that weak limit, which
still lies in the ball. The probability bound is GR4 and Markov.
Below \(\Phi_a\) denotes its image in \(E\) as well.

Both \(E_0\) and \(E\) inject continuously into the strong dual
\(\mathcal S'(\mathbb R^3)\). Indeed, every bounded subset of
Schwartz functions has bounded \(H_0\) and \(H_1\) norms, which
controls each strong-dual seminorm by the field Hilbert norm.
Schwartz density makes these injections injective.
GR8 thus supplies a concrete common tightness space. A second
moment bound in \(E_0\) alone would not make its norm balls
compact; this additional embedding is essential.

## 3. The whole random conditional law

Let \(\mu_a\) be the \(E\)-law of \(\Phi_a\) under the specified
deterministic state, and let
\(\nu_a=\operatorname{Law}_E(\Phi_a\mid\mathcal R_a)\).
The transcript and \(E\) are standard Borel, so a regular
conditional probability kernel exists. For probabilities on \(E\)
write
\[
 d_{\rm BL}(\nu,\mu)
 =\sup_{F\in{\rm BL}_1(E)}|\nu F-\mu F|,\qquad
 {\rm BL}_1(E)=\{F:|F|\le1,\ \operatorname{Lip}_E(F)\le1\}.
 \tag{GR9}
\]
This metric determines weak convergence on the separable Hilbert
space \(E\).

There is no unmeasurable supremum in GR9. Fix a countable dense
set \(D\subset E\). Restrictions of \({\rm BL}_1(E)\) to \(D\)
form a compact metrizable subset of \([-1,1]^D\): they are exactly
the closed Lipschitz constraints, with unique continuous extension
to \(E\). Choose a countable dense family of such restrictions
and their extensions. Every bounded Lipschitz function is a
pointwise limit on \(E\) of this family, by density of \(D\) and
the common Lipschitz bound. Bounded convergence shows that GR9
equals the supremum over this countable family. In particular,
it is measurable for the random conditional kernel.

For \(L>0\) and \(\eta>0\), compactness of \(C_L\) gives a finite
\(\eta\)-net for restrictions of \({\rm BL}_1(E)\) in the uniform
norm, by the elementary Arzela--Ascoli criterion. Choose actual
representatives \(F_1,\ldots,F_{N(L,\eta)}\) from
\({\rm BL}_1(E)\). The cardinal depends on the fixed compact set
and accuracy, not on the mesh or graph. For every \(F\) choose a
representative within \(\eta\) on \(C_L\); since both functions
are bounded by one,
\[
 d_{\rm BL}(\nu_a,\mu_a)
 \le \max_{j\le N(L,\eta)}|(\nu_a-\mu_a)F_j|
       +2\eta+2\nu_a(C_L^c)+2\mu_a(C_L^c).
 \tag{GR10}
\]
The restriction \(F_j\circ J\) is 1-Lipschitz on \(E_0\).
GR6 gives \(E|(\nu_a-\mu_a)F_j|^2\le\varepsilon_a\).
The mean of the conditional tail is the unconditional tail.
Taking expectations in GR10 consequently yields
\[
 \boxed{\quad
 E\,d_{\rm BL}(\nu_a,\mu_a)
 \le \sqrt{N(L,\eta)\varepsilon_a}
          +2\eta+\frac{4C_0}{L^2} .
 \quad}
 \tag{GR11}
\]
First let \(a\to0\) along \(\mathcal A\), then take \(L\) large
and \(\eta\) small. It follows that
\[
 \varepsilon_a\longrightarrow0
 \quad\Longrightarrow\quad
 E\,d_{\rm BL}\!\left(
  \operatorname{Law}_E(\Phi_a\mid\mathcal R_a),
  \operatorname{Law}_E(\Phi_a)\right)\longrightarrow0 .
 \tag{GR12}
\]
Thus the entire random conditional weak law concentrates around
the unconditioned mesh law. That law need not have a known limit.
The argument asserts no polynomial rate for this infinite
dimensional metric: no rate for \(N(L,\eta)\) has been supplied.

This also pays tests chosen after reading the record. If
\(F(r,x)\) is jointly measurable and \(F(r,\cdot)\in{\rm BL}_1(E)\)
for every \(r\), then, with \(\mu_a\) left unconditioned,
\[
 \left|E F(\mathcal R_a,\Phi_a)
      -E\int F(\mathcal R_a,x)\,\mu_a(dx)\right|
 \le E\,d_{\rm BL}(\nu_a,\mu_a)\longrightarrow0 .
 \tag{GR13}
\]
This conclusion does not come from exchanging an expectation
with the original uncountable supremum in FT. It uses GR8--GR11.

If records are represented in one fixed Polish space and their
laws and \(\mu_a\) converge along a common sequence, GR13 applied
to product-space bounded Lipschitz functions makes the joint law
converge to the product of the two marginal limits. One may use
the bounded product metric
\((d_{\mathcal R}\wedge1)+(\|\cdot\|_E\wedge1)\).
Its 1-Lipschitz tests have the required field sections. This
conditional independence statement assumes the marginal
convergences; it does not prove full-mesh field convergence or
uniqueness. Continuous embedding into strong \(\mathcal S'\)
preserves any such weak-law limit.

## 4. An exactly specified fresh graph and spin transcript

There is a useful extension whose probability experiment is
explicit. First draw a countably valued graph label \(\Gamma\).
Given \(\Gamma=\gamma\), draw a fresh spin sample from the
displayed downward free state \(\mu_{K^\gamma_a}\). Then make
spin-only queries using a conditionally independent seed. Let
\(D^\gamma_a=\sum_e(\beta_c-K^\gamma_{a,e})<\infty\), and write
\(\varepsilon^\gamma_a\) for the actual expected budget GR5
inside that graph fiber. The full record contains \(\Gamma\).
Let \(\widehat\nu_a\) be its conditional field kernel and
\(\mu_a^\circ\) the original unmodified field law.

All graph fibers have the same compact sets and tail bound GR8.
The finite-net argument averaged over \(\Gamma\) therefore gives
the first three terms below for comparison to the unconditional
law in the actual graph fiber. DS30 pays the remaining graph
change, with its original common second marginal:
\[
 \begin{split}
 E\,d_{\rm BL}(\widehat\nu_a,\mu_a^\circ)
 &\le\sqrt{N(L,\eta)E_\Gamma\varepsilon^\gamma_a}
         +2\eta+\frac{4C_0}{L^2}\\
 &\qquad+\sqrt2\,C_Hq_a E_\Gamma\sqrt{D^\gamma_a}.
 \end{split}
 \tag{GR14}
\]
Indeed \(d_{\rm BL}\le W_1(E)\le W_2(E_0)\) after applying \(J\)
to the DS coupling, and \(\|J\|\le1\). Consequently
\[
 E_\Gamma\varepsilon^\gamma_a\to0,\qquad
 q_aE_\Gamma\sqrt{D^\gamma_a}\to0
 \tag{GR15}
\]
are sufficient for the whole conditional-law conclusion relative
to the original field. A convenient stronger sufficient condition
is \(q_a^2E(T+D^\Gamma_a)\to0\).

For the precise EX25 experiment use the complete-history label
with its stated mass, or the explicit original-state fallback.
The deleted dose is \(\beta_c\) times the actual deleted-edge
count. GR14 then controls any added genuine spin-only transcript
in the fresh sample whose displayed budget is paid. It supplies
neither that actual history budget nor a posterior interpretation
for the original current. The graph-mean term in GR14 is needed
for nonlinear observables even though each graph's linear spin
field still has mean zero.

## 5. A rate for every fixed Schwartz polynomial

Return to a deterministic downward state and its genuine spin
record. Fix real \(f_1,\ldots,f_d\in\mathcal S\), and set
\(X_a=(\Phi_a(f_1),\ldots,\Phi_a(f_d))\).
M13--M16 and downward domination give
\[
 E_{K_a}\exp(t\Phi_a(f_j))
       \le \exp(v_jt^2/2),\qquad
 v_j=\mathfrak M\,\mathcal W(|f_j|)^2 .
 \tag{GR16}
\]
This is a sub-Gaussian upper bound, not a Gaussian-law assertion.
For \(v_*=\max_jv_j>0\), Chernoff and a union bound imply
\[
 \Pr(\|X_a\|_{\mathbb R^d}>R)
       \le 2d\exp[-R^2/(2dv_*)] .
 \tag{GR17}
\]
If every \(v_j=0\), all these field coordinates vanish almost
surely and the following assertion is trivial.

Let \(P\) be a fixed real polynomial of degree \(s\ge1\).
Choose a fixed smooth cutoff \(0\le\chi\le1\), equal to one on
the unit ball and zero outside the ball of radius two, and put
\(P_R(x)=P(x)\chi(x/R)\), for \(R\ge1\). Direct differentiation
gives \(\operatorname{Lip}(P_R)\le C_P(1+R)^{s-1}\).
The evaluation map \(E_0\to\mathbb R^d\) has operator norm at most
\((\sum_j\|f_j\|_{H_0}^2)^{1/2}\). GR6 therefore applies to
\(P_R(X_a)\). Uniform fourth polynomial moments and GR17 give
\[
 \|P(X_a)-P_R(X_a)\|_2\le C_Pe^{-cR^2},
 \tag{GR18}
\]
with \(c>0\) fixed. For completeness, use
\((E|P(X_a)|^4)^{1/4}\Pr(\|X_a\|>R)^{1/4}\);
the cutoff error is supported on that tail and is bounded by
\(|P(X_a)|\). These fourth polynomial moments follow from M15.

Conditional expectation contracts \(L^2\). Subtracting the
unconditional mean, and bounding the centered cutoff error by
twice its \(L^2\) norm, gives
\[
 \|E[P(X_a)\mid\mathcal R_a]-E P(X_a)\|_2
 \le C_P(1+R)^{s-1}\sqrt{\varepsilon_a}
                         +2C_Pe^{-cR^2}.
 \tag{GR19}
\]
Taking \(R\ge1\) of order
\(\sqrt{\log(e/\varepsilon_a)}\), large enough for the last term,
yields, for \(0<\varepsilon_a\le1/2\),
\[
 \boxed{\quad
 \|E[P(X_a)\mid\mathcal R_a]-E P(X_a)\|_2
 \le C_P\sqrt{\varepsilon_a}
       [\log(e/\varepsilon_a)]^{(s-1)/2}.
 \quad}
 \tag{GR20}
\]
The constant depends on the fixed polynomial and test family, not
the mesh, graph or record. When \(\varepsilon_a=0\), letting
\(R\to\infty\) in GR19 gives zero. Constant polynomials have zero
prediction fluctuation without an estimate. Cauchy--Schwarz turns
GR20 into the same bound times \(\sqrt{\operatorname{Var}Z_a}\)
for covariance against any square-integrable record \(Z_a\).

For \(b_a=ca^{3-\Delta}\) and \(ET=O(a^{-1})\),
\(\Delta>1/2\), every fixed degree-\(s\) polynomial has the rate
\[
 O\!\left(a^{\Delta-1/2}
       [\log(1/a)]^{(s-1)/2}\right).
 \tag{GR21}
\]
M0 remains an assumption. The estimate is not uniform in degree
and does not replace the sharper even local estimates of MI for
a fixed microscopic observable.

## 6. Actual spin sampling reconstructs at the opposite scale

There is an elementary reverse experiment which uses real
spins and works for every spin law, without M0. Fix real Schwartz
functions \(f_1,\ldots,f_d\), and, at a fixed mesh, put
\[
 \rho_a(x)=\sum_{j=1}^d|f_j(ax)|,\qquad
 L_a=\sum_x\rho_a(x)<\infty,\qquad
 p_a(x)=\rho_a(x)/L_a .
 \tag{GR22}
\]
If \(L_a=0\), the entire field vector is zero and needs no
queries. Otherwise draw \(n\ge1\) sites independently with
replacement from \(p_a\), independently of the whole spin
configuration, and observe their actual spins. Positions are
included in the record. Define the vector estimator
\[
 \widehat X_a
  =\frac{b_a L_a}{n}\sum_{i=1}^n
       \sigma_{U_i}
       \frac{(f_1(aU_i),\ldots,f_d(aU_i))}{\rho_a(U_i)} .
 \tag{GR23}
\]
Only sites with positive \(\rho_a\) are sampled. Conditional on
the entire spin configuration, the samples in this estimator are
independent and their mean is exactly \(X_a\). Moreover
\(\sum_j|f_j(ax)|^2/\rho_a(x)^2\le1\). Conditional variance and
then averaging over the spins give the exact bound
\[
 E\|\widehat X_a-X_a\|_{\mathbb R^d}^2
 \le \frac{b_a^2L_a^2}{n}
 \le \frac{C_{\boldsymbol f}}{nq_a^2}.
 \tag{GR24}
\]
The last inequality follows by counting at most \(C a^{-3}\)
lattice sites in each unit macroscopic cube and summing its
Schwartz supremum. Thus \(L_a\le C_{\boldsymbol f}^{1/2}a^{-3}\)
uniformly for \(a\le1/4\). No spatial decorrelation is used.

Let \(m_a=E[X_a\mid\mathcal R_a]\) for this exact record. The
conditional mean is the orthogonal \(L^2\) projection onto
record-measurable random vectors, so
\[
 E\|X_a-m_a\|^2\le E\|X_a-\widehat X_a\|^2
                      \le\frac{C_{\boldsymbol f}}{nq_a^2}.
 \tag{GR25}
\]
All variables are square integrable at each fixed mesh since
the field's absolute Schwartz sum is deterministic and finite.
For one test function, the conditional variance calculation is
even exact:
\[
 E[(\widehat X_a-X_a)^2\mid\sigma]
     =\frac{b_a^2 L_a^2-X_a^2}{n}.
 \tag{GR26}
\]
The sampling seed is independent of the spins, so the same
experiment also falls within FT15/GR5. Repeats reveal no new
information and may still be overcounted in the upper budget.

These two bounds locate a meaningful query scale for every fixed
field observable. Under M0, if \(nq_a^2\to0\), GR6 or FT12 gives
\(\operatorname{Var}(E[\Phi_a(f)\mid\mathcal R_a])\to0\).
If \(nq_a^2\to\infty\), the explicit sampler gives
\(E\operatorname{Var}(\Phi_a(f)\mid\mathcal R_a)\to0\) by GR25,
without needing M0. When the original variances stay bounded
away from zero, the latter implies a nonvanishing prediction
variance, using
\[
 \operatorname{Var}\Phi_a(f)
 =\operatorname{Var}(E[\Phi_a(f)\mid\mathcal R_a])
       +E\operatorname{Var}(\Phi_a(f)\mid\mathcal R_a).
 \tag{GR27}
\]
Nondegeneracy is an additional premise for that last conclusion.
No positive limiting variance has been proved here.

For the proposed pure power, the separating order is
\[
 q_a^{-2}=c^2a^{-2\Delta}.
 \tag{GR28}
\]
Thus \(O(a^{-1})\) genuine spin queries are below the proven
invisibility scale when \(\Delta>1/2\). This is a statement about
the small-budget and large-budget regimes and an explicit
successful sampler. It is not a sharp constant threshold at
\(nq_a^2\asymp1\), nor an assertion that every sampling strategy
above that scale reconstructs the field.

## 7. Why the conditional-law result is a weak-law statement

At every fixed mesh with \(b_a\ne0\), the distribution \(\Phi_a\)
determines each spin exactly. Choose a compactly supported smooth
test equal to one at \(au\) and zero at every other lattice
point; its pairing with \(\Phi_a\) is \(b_a\sigma_u\).
Each such pairing is a continuous linear functional on \(E\).
For a fixed finite deterministic record set \(S\), let
\(p_\eta=\Pr(\sigma_S=\eta)\). Its field fibers are disjoint.
With total variation defined as the supremum of probability
differences over measurable events,
\[
 \begin{split}
 d_{\rm TV}\bigl(
  \operatorname{Law}(\sigma_S,\Phi_a),
  \operatorname{Law}(\sigma_S)\otimes\operatorname{Law}(\Phi_a)
                  \bigr)
 &=\sum_\eta p_\eta(1-p_\eta)\\
 &=1-\sum_\eta p_\eta^2.
 \end{split}
 \tag{GR29}
\]
Indeed the unconditional field law decomposes into its
disjoint record fibers; the conditional field law on one such
fiber has total-variation distance \(1-p_\eta\) from the full
law. The same calculation gives the expected conditional
total-variation distance.

In any of the stated nearest-neighbor downward Gibbs states,
the DLR single-site probability lies in
\([p_*,1-p_*]\), where
\(p_*=(1+\exp(12\beta_c))^{-1}>0\). Conditioning on fewer
other spins preserves this bound by the tower property.
The chain rule therefore gives
\[
 p_\eta\le(1-p_*)^{|S|},\qquad
 d_{\rm TV}\ge1-(1-p_*)^{|S|}.
 \tag{GR30}
\]
In particular this distance tends to one for growing deterministic
records. For one spin it is exactly one half by zero-field
symmetry. These are examples in the actual model and its allowed
downward class, not comparison-model counterexamples.

GR12 remains compatible with GR29--GR30. Its topology tests the
field on fixed scales with a common Lipschitz bound in a fixed
weak Hilbert space. The exact spin-recovery tests depend on the
mesh, and their localized test norms, divided by \(|b_a|\),
are unbounded for the proposed pure-power scaling. Total
variation permits all such tests and cannot be substituted for
the metric in GR12.

## 8. A budget tending to zero in probability is enough for weak laws

For bounded weak-law tests, an expected query budget is stronger
than necessary. In the deterministic-graph experiment of Section 1,
let the actual pathwise budget be
\(V_a=\sum_{i\le T}h_a(U_i)^2\); thus \(EV_a=\varepsilon_a\).
Fix \(\delta>0\). Run the same spin-only algorithm, but, before
answering its next query, halt if adding that query's predictable
cost would exceed \(\delta\). First check whether the original
algorithm has already completed. Record a separate completed or
budget-halt flag. The halted transcript is a measurable function
of the full transcript and its accumulated cost is at most
\(\delta\). It is almost surely finite because the original
terminal time is.

The event \(A=\{\hbox{budget halt}\}\) is measurable in this
stopped transcript, and is exactly \(\{V_a>\delta\}\). On \(A^c\)
the stopped transcript recovers the whole original transcript.
The two conditional field kernels consequently agree on \(A^c\):
restricted to that event the two record sigma fields coincide.
This argument is why the completion flag is included. Applying
GR11 to the stopped algorithm and using \(d_{\rm BL}\le2\) on
the exceptional event gives
\[
 \boxed{\quad
 E d_{\rm BL}(\nu_a,\mu_a)
 \le \sqrt{N(L,\eta)\delta}+2\eta+\frac{4C_0}{L^2}
                         +2\Pr(V_a>\delta).
 \quad}
 \tag{GR31}
\]
There is no expectation of \(V_a\) on the right. At fixed
\(L,\eta,\delta\), let the mesh tend to zero; then let
\(\delta\downarrow0\), \(L\uparrow\infty\), \(\eta\downarrow0\).
Thus \(V_a\to0\) in probability suffices for GR12--GR13.
In particular \(q_a^2T_a\to0\) in probability suffices, even
when \(ET_a=\infty\) at every mesh. No such stronger moment-free
rate has been asserted for the quantitative polynomial bound GR20.

Apply the identical stopping construction separately inside each
fresh graph fiber of Section 4. Its stopped budget is bounded by
\(\delta\) in every fiber. Averaging the common finite net and
then comparing each graph law to the original law yields
\[
 \begin{split}
 E d_{\rm BL}(\widehat\nu_a,\mu_a^\circ)
 &\le\sqrt{N(L,\eta)\delta}+2\eta+\frac{4C_0}{L^2}
       +2\Pr(V_a>\delta)\\
 &\quad+E_\Gamma\min\{2,\sqrt2\,C_Hq_a\sqrt{D^\Gamma_a}\}.
 \end{split}
 \tag{GR32}
\]
The truncated last term uses both the genuine DS coupling and
the diameter bound two for \(d_{\rm BL}\). Hence the sufficient
conditions improve to
\[
 V_a\longrightarrow0\ \hbox{in probability},\qquad
 q_a^2D^\Gamma_a\longrightarrow0\ \hbox{in probability}.
 \tag{GR33}
\]
The bounded last integrand converges to zero in probability, so
its expectation tends to zero. All statements keep the displayed
fresh spin law and do not condition original spins on a current.

For example, let the graph-label probability law be fixed across
the meshes, with finite deterministic envelopes
\(D^\gamma_a\le D^\gamma<\infty\) and
\(T_a\le N^\gamma<\infty\) in each fiber. If \(q_a\to0\),
GR4 makes both quantities in GR33 tend to zero in probability.
No first moment of \(D^\Gamma\), \(N^\Gamma\), or their square
roots is required. This covers a fixed law of finite deletion
graphs followed by all the prescribed finite real-spin records.
An application to the full infinite EX history law additionally
needs its finite histories to exhaust probability one. That is
a separate completion theorem, not proved or imported in GR.
Macroscopic sources varying with the mesh need their own
probability-budget estimate; this fixed-label observation does
not supply it.

## 9. Sources, proof roles and retained failures

The adopted new prerequisite is
[frontier-transfer-response.md](frontier-transfer-response.md),
FT1--FT26, author freeze
d79759fe7847955eada1c69cbb5a1e489947f56f.
I read that complete main and handoff and supplied its
[complete nonauthor review](frontier-transfer-response-review.md).
Its later status-only author readback has the identical
mathematical body. The FT author contributed the DSS/Doob
mechanism before this manuscript; that author cannot be this
manuscript's independent reviewer.

The external theorem used through FT is J. Ding, J. Song and
R. Sun, *A new correlation inequality for Ising models with
external fields*, arXiv:2107.09243v3, Theorem 1.1, equation (1.3),
printed page 2:
https://arxiv.org/pdf/2107.09243v3 .
I read the finite setup, extended fields, complete theorem and
adjacent corollary/remarks in the primary. The complete Section 2
proof reading belongs to the FT author. No stronger mixing or
critical exponent statement from that paper is adopted.

The older inputs are the operative M1--M18 proofs in
[moment-transfer.md](moment-transfer.md), DS24--DS30 in
[deletion-stability-response.md](deletion-stability-response.md),
and EX25--EX28 in
[source-exterior-response.md](source-exterior-response.md).
I reread those stated scopes in this batch, including the
absolute field tails, higher moments, exact graph mixture and
common Hilbert coupling. Their entire broader source chains
were not newly reviewed here. Local Rellich compactness,
Hilbert duality and conditional expectation are used in the
forms explicitly proved or specified above.

The GR7--GR33 compactness, conditional-kernel, truncation,
importance-sampling and total-variation arguments are derived
here by /root. Before this freeze, the FT author independently
warned that an \(E_0\) second moment does not imply norm-tightness
and suggested a coordinate-topology alternative. This manuscript
instead supplies the explicit stronger-test compact embedding
and its finite-net proof; the warning is credited as pre-draft
collaboration, not an independent review. The history-stress
graphical budget and SCT source-projection proofs are not
premises of GR and were developed by their respective authors.
Section 8 was derived by /root after the first GR1--GR30 freeze:
stop before exceeding a predictable budget, keep the observable
halt flag, and bound the exceptional event in the bounded metric.
Its reviewer received this extension for a separate full check
before giving a final verdict. No history-completion result was
used as a prerequisite for the abstract stopping argument.

The failed shortcuts are now explicit: taking a supremum over
all field tests directly in FT; treating Hilbert moment bounds
as compactness in the same norm; dropping nonlinear graph means
from a fresh mixture; claiming nondegeneracy from a reconstruction
estimator; or replacing weak conditional laws by total variation.
None is used. No simulation, numerical enumeration or old
checker replay was performed for these mathematical proofs.
Structural file checks are not mathematical verification.

M0, a nonzero field limit with the required fixed pure
normalization, full-mesh convergence, local stress construction,
the unpaid Ward/SCT estimate, non-Gaussianity and the other
original target assertions remain OPEN.

### Author readback of the complete independent review

After both author freezes, /root/history_stress read the entire
first main, every added and revised section in the second main,
and verified that the earlier mathematical body was unchanged.
The reviewer independently reconstructed all GR1--GR33 arguments
and operative inputs, including the probability-budget extension.
I, /root, read the complete 416-line review and accept its PASS.
No mathematical revision was requested. Its clerical handoff
reference to the moved source section was corrected to Section 9.
This author readback is not an additional independent review.

### Post-review prior-work attribution

Galicza--Pete, *Sparse reconstruction in spin systems II: Ising and
other factor of IID measures*, [arXiv:2406.09232v2](https://arxiv.org/html/2406.09232v2),
Section 3.1 (Lemma 3.1, Proposition 3.2 and Corollary 3.3), already
uses independent spin sampling and average correlations to reconstruct
magnetization. Root and the FT author read that complete section and
its short proofs after this manuscript's review. This overlaps with
the reconstruction mechanism here. We claim an independent derivation
in this unit's weighted-field interfaces, not global priority for
sparse reconstruction. No newly screened long proof is an input;
GR1--GR33 and their reviewed mathematical body are unchanged.
