# Sparse upward bonds: an original-correlation resolvent controls the entire field

**Unit:** Ising 3.3.10. **Batch:** 11. **Author:** Lacia (/root).
Date: 2026-10-09 UTC. Read baseline:
**3f4424e14234e47fa5fc8c49252d5959a7e515cd**.

**Status:** SU1–SU37 passed complete nonauthor review; see
[review](sparse-upward-response-review.md).
The original normalization and one-bump premise remain conditional.
The result allows a genuinely upward part of a sparse NN perturbation;
it does not establish a Ward amplitude or a conformal scaling limit.

## 1. Original model and two distinct hypotheses

Let \(\mu=\mu_{\beta_c}^{\mathrm f}\), \(\beta=\beta_c>0\), and
\[
 G(x,y)=\mu(\sigma_x\sigma_y)=G(y-x),\qquad
 \Phi_a(f)=b_a\sum_x f(ax)\sigma_x,\quad b_a\ne0.
\tag{SU1}
\]
For field estimates only, impose precisely WM2 on an arbitrary original
mesh set \(\mathcal A\subset(0,1/4]\):
a fixed real Schwartz bump \(\rho\ge0\), equal to at least one on
\([-2,2]^3\), has
\[
 \sup_{a\in\mathcal A}\mu[\Phi_a(\rho)^2]\le\mathfrak M<\infty.
 \qquad q_a=\frac{a^3}{|b_a|},\quad
 \mathcal W(f)=\sum_{k\in\mathbb Z^3}
                 \sup_{z\in k+[0,1)^3}|f(z)|.
\tag{SU2}
\]
If the starting bump is merely nonnegative and nonzero, the existing
M18 transfer is used only on sufficiently small original meshes.
No additional mesh or pointwise decay is used in Sections 2--6.

At each fixed mesh, let \(K_e\ge0\) differ from \(\beta\) on finitely
many actual NN edges. Define
\[
 \delta_e^+=(K_e-\beta)_+,\quad
 \delta_e^-=(\beta-K_e)_+,\quad
 D_\pm=\sum_e\delta_e^\pm,\quad
 K^-=\min(K,\beta),\quad K^+=\max(K,\beta).
\tag{SU3}
\]
Zero couplings are allowed. The support may grow with the mesh and need
not remain in a fixed macroscopic region. Every changed free state is
the fixed-mesh finite-density perturbation
\[
 \mu_K(F)=
 \frac{\mu[F\exp\{\sum_e(K_e-\beta)\sigma_e\}]}
      {\mu[\exp\{\sum_e(K_e-\beta)\sigma_e\}]} .
\tag{SU4}
\]
Finite free boxes give this state after the outer-box limit. The finite
density is bounded above and below at fixed mesh; a mesh-uniform density
bound is neither assumed nor used.

Let \(U\) consist of the endpoints of edges with \(\delta_e^+>0\).
On this finite vertex set put
\[
 \Gamma_{uv}=G(u,v),\qquad
 A_{uv}=
 \begin{cases}\delta_{\{u,v\}}^+,&\{u,v\}\text{ is NN},\\0,&\text{otherwise}.
 \end{cases}
 \qquad B=\Gamma A .
\tag{SU5}
\]
\(A\) is entrywise nonnegative and symmetric; it is not asserted to be
positive semidefinite. All comparisons below are entrywise, not Loewner
operator comparisons.

The general finite matrix hypothesis is
\[
                     \operatorname{spr}(B)<1.
\tag{SU6}
\]
A simpler sufficient condition, used for the explicit dose bound, is
\[
 \lambda=\|B\|_{\infty\to\infty}
 =\max_{u\in U}\sum_{\{p,q\}}\delta_{\{p,q\}}^+
                       \{G(u,p)+G(u,q)\}<1 .
\tag{SU7}
\]
If \(U\) is empty, set \(\lambda=0\), \(D_+=0\), and every matrix
quadratic term below to zero. The hypotheses are about the original
critical correlation function, not the unknown changed correlations.

## 2. A finite-dimensional Riccati majorant for the actual Ising response

The finite-current inequality already proved in BW/DS is
\[
 0\le\operatorname{Cov}_J(\sigma_x\sigma_y,\sigma_p\sigma_q)
 \le G_J(x,p)G_J(y,q)+G_J(x,q)G_J(y,p).
\tag{SU8}
\]
It holds for all finite zero-field nonnegative couplings and all
repeated labels, including zero couplings by the finite current proof
or continuity. The lower bound implies correlation monotonicity.
There is no Gaussian approximation in SU8.

First consider \(J_t=\beta+t\delta^+\), \(0\le t\le1\), in a finite
free box containing \(U\). For its complete correlation matrix \(X_t\),
extend \(A\) by zero outside \(U\). Exact differentiation and SU8 give
\[
                  0\le\dot X_t\le X_t A X_t .
\tag{SU9}
\]
The two orientations of each edge in \(A\) give exactly the two crossed
products in SU8; there is no missing factor two.

For \(x\) in the box write \(g_x=(G(u,x))_{u\in U}\), using the
infinite-volume reference correlation. The finite matrix formula
\[
 \mathcal G_t(x,y)
 =G(x,y)+t\,g_x^{\,T}A(I-t\Gamma A)^{-1}g_y
\tag{SU10}
\]
is well-defined on \(0\le t\le1\) under SU6. Its inverse is the
entrywise nonnegative Neumann series. It is symmetric because
\(A(I-t\Gamma A)^{-1}=(I-tA\Gamma)^{-1}A\).
Direct multiplication or differentiation of the convergent series gives
\[
       \dot{\mathcal G}_t=\mathcal G_t A\mathcal G_t,\qquad
       \mathcal G_t|_{U\times U}=(I-t\Gamma A)^{-1}\Gamma.
\tag{SU11}
\]
No inverse of \(\Gamma\) and no infinite-space inverse is required.

Here is an explicit justification of the differential comparison.
For two nonnegative finite matrices \(X,Y\), with
\(\dot X\le XAX\), \(\dot Y=YAY\), and \(X_0\le Y_0\), set
\(D=X-Y\). The algebraic identity
\[
                 XAX-YAY=DAX+YAD
\tag{SU12}
\]
shows that the upper right derivative of the maximum positive part
of an entry of \(D\) is at most a locally bounded constant times
that maximum. The coefficients \(A,X,Y\) are nonnegative and bounded
on the fixed finite interval where \(Y\) exists. Gronwall gives
\(D\le0\). The standard positive-part argument can equivalently be
applied entry by entry and summed; no strict-contact assumption is
needed.

Finite-box reference correlations satisfy \(X_0\le G\) entrywise:
enlarging the free box adds nonnegative edges, and SU8 supplies
monotonicity. Thus SU12 applies with \(Y=\mathcal G\).
Taking the fixed-mesh free outer-box limit yields
\[
        G_{J_t}(x,y)\le\mathcal G_t(x,y).
\tag{SU13}
\]
The lower comparison \(G\le G_{J_t}\) follows from the same monotonicity.
All inverses remain finite-dimensional and all parameters are fixed
during this outer-box limit.

More generally, if \(0\le L\le\beta\) is a finite modification and
\(J_t=L+t\delta^+\), then \(J_t\le\beta+t\delta^+\), so SU13 still
majorizes \(G_{J_t}\). Differentiation followed by SU8, SU11 and
integration gives the stronger increment comparison
\[
 0\le G_{L+\delta^+}(x,y)-G_L(x,y)
 \le\int_0^1(\mathcal G_t A\mathcal G_t)(x,y)\,dt
 =g_x^T A(I-\Gamma A)^{-1}g_y .
\tag{SU14}
\]
This is an increment bound proved by the derivative; it is not obtained
by subtracting two unrelated upper bounds. In particular it applies
to \(L=K^-\), for which \(L+\delta^+=K\).

## 3. A source-weighted resolvent budget

For a real source \(f\), or a nonnegative cube-summable envelope, define
the finite vector
\[
 h_{a,f}(u)=|b_a|\sum_xG(u,x)|f(ax)|,\qquad u\in U.
\tag{SU15}
\]
The WM same-mesh translated-box bound gives
\[
             \|h_{a,f}\|_\infty
             \le\mathfrak M q_a\,\mathcal W(f).
\tag{SU16}
\]
It uses translation invariance only for the original \(G\).
At endpoints in \(U\), SU10 also gives
\[
 |b_a|\sum_xG_{L+t\delta^+}(u,x)|f(ax)|
 \le[(I-t\Gamma A)^{-1}h_{a,f}]_u
 \le\frac{\mathfrak M q_a\mathcal W(f)}{1-t\lambda}
\tag{SU17}
\]
under SU7. The last estimate is not needed under the more general SU6.

Set
\[
 \mathcal Q_a(f,g)
   =h_{a,f}^{\,T}A(I-\Gamma A)^{-1}h_{a,g}\ge0 .
\tag{SU18}
\]
The form is symmetric. Nonnegativity here uses its nonnegative
entries and the nonnegative vectors; it is not a claim that its matrix
is positive semidefinite on arbitrary signed vectors.
SU14, absolute summability and positivity imply
\[
 \left|\mu_{L+\delta^+}[\Phi_a(f)\Phi_a(g)]
                 -\mu_L[\Phi_a(f)\Phi_a(g)]\right|
                         \le\mathcal Q_a(f,g).
\tag{SU19}
\]
For nonnegative sources the difference is also nonnegative.
Fixed-mesh sums are legitimate since correlations are at most one
and the original source sums are absolutely convergent.

Under SU7, \((I-\Gamma A)^{-1}h_{a,g}\le
(1-\lambda)^{-1}\|h_{a,g}\|_\infty{\bf1}\) and
\({\bf1}^TA{\bf1}=2D_+\). Consequently
\[
 \boxed{\quad
 \mathcal Q_a(f,g)\le
 \frac{2D_+}{1-\lambda}\,
       \mathfrak M^2q_a^2\mathcal W(f)\mathcal W(g).
 \quad}
\tag{SU20}
\]
The denominator is the first power. Squaring the uniform terminal
attachment bound and forgetting its parameter dependence would lose
an unnecessary second power. Equivalently,
\(\int_0^1(1-t\lambda)^{-2}dt=(1-\lambda)^{-1}\).

Combining SU19 for \(K^-\to K\) with the DS downward comparison
for \(\beta\to K^-\) proves
\[
 \begin{split}
 &|\mu_K[\Phi_a(f)\Phi_a(g)]-\mu[\Phi_a(f)\Phi_a(g)]|\\
 &\quad\le
 2D_-\mathfrak M^2q_a^2\mathcal W(f)\mathcal W(g)
                         +\mathcal Q_a(f,g)\\
 &\quad\le
 2\mathfrak M^2q_a^2\mathcal W(f)\mathcal W(g)
              \left(D_-+\frac{D_+}{1-\lambda}\right).
 \end{split}
\tag{SU21}
\]
The last line uses SU7; the first two lines only require SU6.
In contrast to the older finite positive-density comparison, there
is no exponential in the total upward dose \(D_+\).

## 4. The same budget controls the entire random field

Use the fixed real Hilbert space of DS24:
for an integer \(m_0>3\), complete \(C_c^\infty(\mathbb R^3)\) in
\[
 \|f\|_H^2=
 \sum_{|\alpha|\le2}\int(1+|z|^2)^{m_0}
                              |\partial^\alpha f(z)|^2\,dz .
\tag{SU22}
\]
The already proved local point-evaluation estimate is
\(\|\delta_z\|_{H^*}\le\rho_H(z)
=C_{m_0}(1+|z|^2)^{-m_0/2}\), with
\(\mathcal W(\rho_H)<\infty\).
At each fixed mesh, \(\Phi_a=b_a\sum_x\sigma_x\delta_{ax}\)
converges absolutely in \(H^*\), uniformly over all configurations.
It is a continuous map from the compact spin configuration space
to the norm topology of \(H^*\).

The finite ordered-FK coloring calculation DS15--DS18 applies to
any two ordered nonnegative finite-graph couplings, not just to
a downward perturbation of a homogeneous graph. For completeness,
fine cluster vectors \(v_i\) with positive weights \(w_i\ge\|v_i\|\)
are colored by independent uniform signs. In a coarse cluster,
an anchor is chosen independently with probability \(w_i/W\),
\(W=\sum_iw_i\), and its sign colors the coarse cluster.
Both coloring marginals are correct. With anchor \(i\),
the mean square difference is at most
\[
                 (W-w_i)^2+\sum_{j\ne i}w_j^2 .
\]
Its weighted average is exactly \(W^2-\sum_iw_i^2\).
Distinct coarse-cluster differences have conditional mean zero.
Thus the total mean square Hilbert cost is at most the difference
of the two positive-envelope variances.

Take \(v_x=b_a\delta_{ax}\), \(w_x=|b_a|\rho_H(ax)\).
For the ordered pair \(K^-\le K\), SU19 gives
\[
 W_2(\operatorname{Law}_{K^-}\Phi_a,
                  \operatorname{Law}_K\Phi_a;H^*)
                         \le\sqrt{\mathcal Q_a(\rho_H,\rho_H)}.
\tag{SU23}
\]
The ordered pair \(K^-\le\beta\) has the previous downward cost
\(\sqrt{2D_-}\mathfrak M q_a\mathcal W(\rho_H)\).
These are probability laws with finite second \(H^*\) moments
at every fixed mesh. The Wasserstein triangle inequality therefore
gives, under SU6,
\[
 \boxed{\quad
 W_2(\operatorname{Law}_K\Phi_a,\operatorname{Law}_\mu\Phi_a;H^*)
 \le \sqrt{2D_-}\mathfrak M q_a\mathcal W(\rho_H)
                   +\sqrt{\mathcal Q_a(\rho_H,\rho_H)}.
 \quad}
\tag{SU24}
\]
The fixed-mesh infinite-volume coupling is obtained from finite
free-box spin couplings by compactness and the uniform \(H^*\) tails.
No infinite-FK cluster-coloring or uniqueness theorem is imported.

Under SU7 this yields the explicit two-sided sparse-defect bound
\[
 \begin{split}
 W_2(H^*)&\le
 \sqrt2\,\mathfrak M\mathcal W(\rho_H)q_a
          \left(\sqrt{D_-}+\sqrt{\frac{D_+}{1-\lambda}}\right)\\
 &\le
 2\mathfrak M\mathcal W(\rho_H)q_a
          \sqrt{D_-+\frac{D_+}{1-\lambda}} .
 \end{split}
\tag{SU25}
\]
For purely upward or purely downward perturbations, the first line
retains the sharper \(\sqrt2\) constant. The upward matrix uses only
upward endpoints; arbitrarily located downward edges do not enlarge
\(\lambda\).

## 5. Mixed moments and distribution-valued limit transfer

Define
\[
 \epsilon_a=
 \sqrt{2D_-}\mathfrak M q_a\mathcal W(\rho_H)
                  +\sqrt{\mathcal Q_a(\rho_H,\rho_H)} .
\tag{SU26}
\]
Suppose SU6 holds at every original mesh and \(\epsilon_a\to0\).
This includes SU7 with
\[
 q_a^2\left(D_-+\frac{D_+}{1-\lambda_a}\right)\longrightarrow0.
\tag{SU27}
\]
No uniform gap below one is necessary if the displayed weighted dose
still tends to zero.

All fixed field moments are uniformly bounded along this family.
Indeed \(K\le K^+\), so for a nonnegative envelope,
\[
 \mu_K[\Phi_a(\rho_H)^2]
 \le\mu_{K^+}[\Phi_a(\rho_H)^2]
 \le\mu[\Phi_a(\rho_H)^2]
                  +\mathcal Q_a(\rho_H,\rho_H).
\tag{SU28}
\]
The first term is bounded by the old same-mesh box argument, which
requires only \(\mathcal W(\rho_H)<\infty\) for this explicit spin sum.
For a Schwartz \(f\), point evaluation in \(H\) implies
\(|f(z)|\le\|f\|_H\rho_H(z)\). The finite-graph ordinary Ising pairing
bound, followed by the fixed-mesh free limit, controls every fixed
even moment by the corresponding envelope variance:
\[
 \mu_K|\Phi_a(f)|^{2r}
 \le(2r-1)!!\,\|f\|_H^{2r}
                    \{\mu_K[\Phi_a(\rho_H)^2]\}^{r}.
\tag{SU29}
\]
This does not replace the actual limiting law by a Gaussian law.

Under a whole-field coupling whose quadratic cost approaches SU24,
telescope any fixed product. Put its changed factor in \(L^2\)
and its other factors in \(L^{2(n-1)}\). SU29 controls each by its
own marginal; independence is not used. Consequently
\[
 \left|\mu_K\prod_{j=1}^n\Phi_a(f_j)
                    -\mu\prod_{j=1}^n\Phi_a(f_j)\right|
              \le C_{n,\mathbf f,\mathfrak M,\sup_a\epsilon_a}
                          \epsilon_a .
\tag{SU30}
\]
The sufficiently small mesh tail has bounded \(\epsilon_a\);
no boundedness on unused coarse meshes is needed.
Degree two has the sharper SU21. Odd total degree is zero by
spin reversal, for both zero-field states.

The distribution-valued statement uses the same rigorous topology
argument as DS31--DS34. SU28--SU29 imply a uniform second moment
bounded by a fixed Schwartz seminorm: \(\|f\|_H\le Cp_M(f)\)
for a finite Schwartz seminorm \(p_M\).
For Hermite functions \(h_\alpha\),
\(p_M(h_\alpha)\le C(1+|\alpha|)^r\).
With \(s>r+3/2\),
\[
 \sup_a E\sum_{\alpha\in\mathbb N^3}
    (1+|\alpha|)^{-2s}|\Phi_a(h_\alpha)|^2<\infty .
\tag{SU31}
\]
The inclusion into the negative Hermite space with exponent \(s+1\)
is compact, since its tail singular values are bounded by
\((1+|\alpha|)^{-1}\). Markov gives tightness there, hence in strong
\(\mathcal S'\). Uniform \(H^*\) second moments alone are not used
as a strong-tightness assertion.

SU24 makes all fixed Hermite-coordinate vectors asymptotically equal
in law. On the common weaker separable Hermite Hilbert space these
coordinates generate the Borel sigma-algebra. Tight subsequential
limits are therefore identical. In particular, if the original field
converges in \(\mathcal S'\) along a given mesh sequence, the changed
field converges along that sequence to the same law. SU30 transfers
every fixed mixed-moment limit as well.
No original limit, uniqueness across different original sequences,
non-Gaussianity, or conformal covariance is established here.

## 6. External mixtures and the distinction from a selected-graph posterior

For finite or countable externally prescribed mixtures of coupling
fields satisfying SU6, the ordered field couplings may be mixed.
The original marginal is the same \(\mu\) in every term.
Thus \(E\epsilon_a(K)^2\to0\), together with the corresponding
averaged moment budgets when unbounded mixing is allowed, supplies
the quadratic field comparison. For uniformly bounded SU28 budgets,
the fixed mixed-moment conclusion follows by the same coupling
argument. A simpler sufficient version assumes these budgets
uniformly in the mixture support and \(E\epsilon_a(K)^2\to0\).

This statement specifies an experiment that first chooses \(K\)
externally and then samples its free Ising state. It does not
identify the conditional law after a current-selected path,
source completion, a spin event or a stopping history.
Nor does the small \(H^*\) field distance compare a microscopic
stress record \(D(\sigma)\), its diagonal companion, or an
extensive raw stress sum. The independent EX and MI investigations
address those separate interfaces; no unreviewed result from them
is used in this proof.

## 7. When a macroscopic one-dimensional upward defect is allowed

This section gives explicit sufficient geometries, with any extra
critical input stated separately.

### 7.1 Fixed small strength: an additional all-small-mesh premise

Assume now SU2 holds on every sufficiently small real mesh and
\(b_a=ca^{3-\Delta}\), \(1/2<\Delta<1\).
The already proved Theorem 4.1 of
[bubble-from-spin-normalization.md](bubble-from-spin-normalization.md)
uses MMS and precisely these additional hypotheses to give
\[
             G(x,y)\le C_G(1+\|x-y\|_\infty)^{-2\Delta}.
\tag{SU32}
\]
This is not deduced from a sparse mesh set.

Suppose the actual upward endpoint sets satisfy a uniform counting
condition for \(u\in U_a\), \(R\ge1\):
\[
 \#\{v\in U_a:\|v-u\|_\infty\le R\}
             \le C_U(1+R)^\alpha,\qquad \alpha<2\Delta .
\tag{SU33}
\]
Let \(w(v)=\sum_{e\ni v}\delta_e^+\le w_*\).
Separating the unit ball and dyadic annuli gives
\[
 \begin{split}
 \lambda_a
 &\le w_*\sup_{u\in U_a}\sum_{v\in U_a}G(u,v)\\
 &\le C_{G,U,\alpha,\Delta}w_*,
 \end{split}
\tag{SU34}
\]
because \(\sum_{j\ge0}2^{j(\alpha-2\Delta)}<\infty\).
Thus a sufficiently small fixed positive \(w_*\), independent of the
mesh and total length, ensures \(\lambda_a\le\lambda_*<1\).

For a fixed finite union of actual coordinate-line segments,
SU33 holds with \(\alpha=1\), uniformly in mesh, locations and lengths:
each segment contributes at most \(2\lfloor R\rfloor+3\) vertices
to any cube of radius \(R\). An edge increment at most \(\delta_*\)
has \(w_*\le6\delta_*\). If the total number of upward edges is
\(O(a^{-1})\), then \(D_+=O(a^{-1})\). Additional downward changes
with total dose \(D_-=O(a^{-1})\) are also permitted.
SU25--SU30 yield
\[
 W_2(H^*)=O(a^{\Delta-1/2}),\qquad
 |\text{fixed mixed-moment difference}|=O(a^{\Delta-1/2}),
 \quad |\text{two-field difference}|=O(a^{2\Delta-1}).
\tag{SU35}
\]
The positive-strength model is an actual NN Ising perturbation.
It is not asserted to be at the critical point of an infinite
inhomogeneous system. Its perturbation set is finite at each mesh.
More general curves are covered only after their actual endpoint
counting condition is verified; no blanket geometric claim is made.

### 7.2 A logarithmically small strength on an arbitrary original mesh set

The critical real-space infrared bound for the reference model,
\[
                       G(x,y)\le C_{\rm IR}/(1+\|x-y\|_\infty),
\tag{SU36}
\]
gives, on a fixed finite union of coordinate-line segments with
\(O(a^{-1})\) upward edges,
\(\lambda_a\le C\delta_a\log(2+a^{-1})\).
To see this even when a segment is far from \(u\), restrict its
coordinate parameter relative to the nearest point to \(u\);
the largest sum of \(1/(1+\|\cdot-u\|_\infty)\) over a segment
of \(N\) sites is bounded by \(C\log(2+N)\).

Choosing \(\delta_a\le c_*/\log(2+a^{-1})\), with \(c_*\) sufficiently
small, ensures a fixed \(\lambda_*<1\).
For purely upward changes, the dose and SU25 give
\[
 D_+=O\!\left(\frac{a^{-1}}{\log(2+a^{-1})}\right),\qquad
 W_2(H^*)=
 O\!\left(\frac{a^{\Delta-1/2}}{\sqrt{\log(2+a^{-1})}}\right).
\tag{SU37}
\]
This version only assumes the original-mesh SU2 and the stated
pure-power normalization on that set; the real-space IR bound is
an established property of the reference critical NN model.
It does not fill gaps between the original meshes.

## 8. Failure boundary and relation to the original Ward problem

1. The positive resolvent condition is sufficient, not a necessary
   physical stability threshold. Even on a two-vertex graph,
   the majorant has \(\operatorname{spr}(\Gamma A)
   =\delta(1+\tanh\beta)\), while the actual correlation
   \(\tanh(\beta+t\delta)\) stays regular for every finite positive
   \(\delta\). A pole of this majorant is not a phase transition.
   Fixed finitely many large increments can still be treated by
   the older finite-dose exponential comparison.
2. A small total fraction of changed edges alone does not prove SU7.
   Their original critical correlations and arrangement matter.
   Fixed-strength surface- or volume-filling supports are not
   covered by SU34 when their counting dimension reaches \(2\Delta\).
3. The full-mesh premise in SU32 is essential to this derivation
   of a uniform fixed-strength line criterion. The IR/logarithmic
   alternative has a separately stated scope.
4. Extending the downward FK coloring mechanism alone was insufficient:
   the upward variance increase first needed the actual Ising
   response majorant SU14. Positivity of the perturbed couplings
   does not by itself give the original M0 under each changed law.
5. The matrix calculation uses entrywise positivity, not an invalid
   positive-semidefinite claim about the edge matrix or its resolvent.
6. No conclusion about a dense annealed AS realization, a microscopic
   stress record, a current-selected graph posterior, or a common
   nonzero \(Z_T\) follows solely from SU25.

The new interface controls genuine positive as well as negative
sparse NN bond changes at the original field normalization.
The full Ward hierarchy and signed SCT shell require their own
actual angular response estimates, and the complete original
non-Gaussian conformal-limit problem remains open.

## 9. Source and collaboration record

- AGENTS and the unit ENTRY, input/problem, input/README were read
  completely at the fixed baseline. AGENTS2 was not read.
- SU8 is the already fully proved and independently reviewed
  BW26/DS5 finite-current covariance bound, retaining zero couplings
  and repeated labels. Root reread DS Section 2 in this batch;
  BW's complete proof and the M10--M15 finite-current/pairing source
  were fully reconstructed by root during batch10.
- SU16 uses WM2--WM7 at their original-mesh scope. Their complete
  argument was read in batch10; it is not upgraded to all meshes.
- The finite FK coloring calculation, weighted \(H^2\) evaluation,
  fixed-mesh compactness and Hermite tightness are the proved DS
  arguments. Root authored DS, with the credited bond_ward
  contribution to its whole-field section; the complete DS proof
  received independent fusion_current review in batch10.
  This note applies its finite ordered-coupling calculation to
  the newly controlled upward variance increase.
- For SU32, root read Sections 1--4 through the complete proof
  of Theorem 4.1, and Sections 7--8, of the owned bubble note.
  No bubble estimate or arbitrary-subsequence pointwise bound
  from its later sections is used.
- The actual primary reference for MMS and real-space IR is
  H. Duminil-Copin and R. Panis, *New lower bounds for the (near)
  critical Ising and \(\varphi^4\) models' two-point functions*,
  [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2),
  version 10 January 2025. Root read the model/free-limit
  definitions (1.1)--(1.3), the norm convention, footnote 1
  with the exact MMS comparison, and (1.6) with its
  \(\beta\le\beta_c\) real-space upper-bound scope. The original
  MMS/infrared papers cited there were not freshly reread.
- A literature screen for resolvent/coupling/line-defect connections
  did not supply a new theorem premise. The finite matrix
  comparison and all new perturbation bounds are derived here;
  no novelty priority over the full literature is claimed.
- The Riccati candidate and its row-sum criterion were sent to the
  three simultaneous branches before this draft. EX handles
  source-completion laws, MI microscopic insertions, and SK
  nonseparable SCT profiles. No unreviewed branch conclusion
  is used above; later cross-review is not represented as blind.
- No numerical test or old checker was run. The new mathematical
  risks are the comparison order, increment subtraction,
  resolvent power, ordered-coloring marginals and mesh quantifiers.
