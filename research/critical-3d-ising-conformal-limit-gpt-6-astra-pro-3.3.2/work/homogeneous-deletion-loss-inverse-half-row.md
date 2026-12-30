# A homogeneous deletion-loss inverse-half bound in the unchanged susceptibility row

Unit Ising 3.3.2. Formation author: /root/inverse_loss_frontier,
2026-10-12 UTC. This is the complete independently reviewed author-v2,
using the separately reviewed and actually accepted CP scalar comparison.
The [HU report and actual author acceptance](review-homogeneous-deletion-loss-inverse-half-row.md) are preserved; this manuscript is not a review of CP.
HU alone leaves the original Gaussian inverse-loss upper bound open.
The original non-Gaussian conformal-scaling-limit problem remains open.

There is a genuine nonnegative full-minus-hole covariance sum for the
nonsummable homogeneous source at every fixed subcritical coupling and
every fixed finite hole. It is obtained by a summable cut-edge majorant,
not by subtracting two infinite variances. CP's finite scalar theorem
then passes to the true homogeneous-field normalizer. Integrating its
lower bound in the unchanged susceptibility endpoint row yields an
inverse-half bound with constant \(2/\sqrt\pi\). The loss in that bound
is larger than the original full-Gaussian loss, a distinction retained
in Section 5.

## 1. Fixed subcritical law and a summable deletion kernel

Work on the infinite nearest-neighbor cubic lattice at a fixed
\(0<\beta<\beta_c\), in the zero-field free state. Let
\[
 G_\beta(i,j)=E_\beta[\sigma_i\sigma_j],\qquad
 \chi_\beta=\sum_jG_\beta(0,j)<\infty.
 \tag{HU1}
\]
Translation invariance makes the sum independent of its first mark.
No estimate uniform as \(\beta\uparrow\beta_c\) is used.

Let \(C\) be a fixed finite vertex set, and \(D=\mathbb Z^3\setminus C\)
its actual induced free complement. Extend \(G_{\beta,D}\) by zero if
either mark is in \(C\). Let \(E_C\) contain every lattice edge having
at least one endpoint in \(C\), counted once, including edges internal
to \(C\). Its cardinality is at most \(6|C|\).

On a finite free containing graph \(H\), isolate the vertices in \(C\)
by cutting every edge in \(E_C\cap E(H)\). The resulting zero-field
covariance is
\[
 G_{\mathrm{cut},H}(i,j)
  =G_{\beta,H\setminus C}(i,j)
    +\mathbf1_{\{i=j\in C\}}.
 \tag{HU2}
\]
The isolated \(C\) spins are independent symmetric spins. In particular,
their diagonal remains one until the source is removed.

Restore the cut edges along nonnegative couplings. For an edge \(ab\),
the finite exact derivative and the ordinary fourth-order Lebowitz
bound give
\[
 0\le\partial_{J_{ab}}G_H(i,j)
 =G_H(i,j,a,b)-G_H(i,j)G_H(a,b)
 \le G_H(i,a)G_H(j,b)+G_H(i,b)G_H(j,a).
 \tag{HU3}
\]
All repeated physical labels are permitted; the actual repeated-label
spin algebra is retained. Every interpolated two-point function is
bounded above by the full infinite \(G_\beta\), by finite nonnegative
coupling GKS and free exhaustion. Integrating the restored edges,
each of total length \(\beta\), proves the pointwise majorant
\[
\begin{split}
 0\le d_{H,C}(i,j)
 &:=
 G_{\beta,H}(i,j)-G_{\beta,H\setminus C}(i,j)\\
 &\le \mathbf1_{\{i=j\in C\}}
 +\beta\sum_{ab\in E_C}
   [G_\beta(i,a)G_\beta(j,b)+G_\beta(i,b)G_\beta(j,a)].
\end{split}
 \tag{HU4}
\]
If either mark lies outside \(H\), take the finite kernel to be zero.
The same displayed majorant, denoted \(M_C(i,j)\), is summable:
\[
 \sum_{i,j}M_C(i,j)
 =|C|+2\beta|E_C|\chi_\beta^2
 \le(1+12\beta\chi_\beta^2)|C|<\infty.
 \tag{HU5}
\]

For every fixed pair \(i,j\), the free full and induced-complement
correlations converge separately along any cofinal containing exhaustion.
They give the actual nonnegative kernel
\[
 d_{\beta,C}(i,j)=G_\beta(i,j)-G_{\beta,D}(i,j).
\]
Dominated convergence with HU4--HU5 proves
\[
\begin{split}
 \Delta_{\beta,C}^{\mathrm{hom}}
 &:=\sum_{i,j\in\mathbb Z^3}d_{\beta,C}(i,j)
   =\lim_{H\uparrow\mathbb Z^3}
     \left[
       E_{\beta,H}\Big(\sum_{i\in H}\sigma_i\Big)^2
       -E_{\beta,H\setminus C}
            \Big(\sum_{i\in H\setminus C}\sigma_i\Big)^2
     \right],\\
 |C|&\le\Delta_{\beta,C}^{\mathrm{hom}}
       \le|C|+2\beta|E_C|\chi_\beta^2.
\end{split}
 \tag{HU6}
\]
The lower bound is HU2 and the nonnegative covariance increment
under restoring edges. HU6 is a finite difference limit and an
absolutely convergent kernel sum. Neither infinite variance is defined
separately. No \(\ell^1\) property of the homogeneous source is claimed.
The empty hole has loss zero; later current components are nonempty.

## 2. The actual homogeneous-field ratio has a local expression

Only in the partition notation of this section, use the unnormalized
finite partition sum
\[
 Z_U(h)=\sum_{\sigma\in\{-1,1\}^U}
       \exp\!\left(\beta\sum_{ab\in E(U)}\sigma_a\sigma_b
                         +h\sum_{x\in U}\sigma_x\right).
\]
This differs from EFNR's \(2^{-|U|}\)-normalized partition convention
by a constant factor; every normalized \(L_U(h)=Z_U(h)/Z_U(0)\)
and the actual ratio below are unchanged. It fixes the powers of two
in the explicit local calculation.

Let \(h\ge0\) be fixed and finite. On any containing \(H\) which includes
\(C\) and all its neighbors, write
\[
 U_C(\sigma)=\beta\sum_{ab\in E_C}\sigma_a\sigma_b,\qquad
 S_C(\sigma)=\sum_{x\in C}\sigma_x.
\]
The true zero-field-normalized finite ratio satisfies
\[
 \mathcal R_{H,h}(C)
 :=\frac{Z_{H\setminus C}(h)/Z_{H\setminus C}(0)}
          {Z_H(h)/Z_H(0)}
 =\frac{E_{H,h\mathbf1}e^{-U_C-hS_C}}
        {E_{H,0}e^{-U_C}}.
 \tag{HU7}
\]
To verify the normalizers, the numerator on the right is
\(2^{|C|}Z_{H\setminus C}(h)/Z_H(h)\): deleting the incident
couplings and the field on \(C\) leaves independent uniform \(C\)
spins. The denominator is
\(2^{|C|}Z_{H\setminus C}(0)/Z_H(0)\). Their powers of two cancel.

Both observables in HU7 depend on the same fixed finite neighborhood
of \(C\), and are bounded at fixed \(C,\beta,h\). The denominator is
strictly positive, bounded below by \(e^{-\beta|E_C|}\).
Free states with nonnegative homogeneous field have the required local
limits: their finite spin moments are bounded and monotone under
domain/ferromagnetic coupling enlargement by nonnegative-field GKS;
Walsh inversion gives every finite marginal probability. Thus HU7
passes to the genuine local expression
\[
 \mathcal R_{\beta,h}(C)
 =\frac{E_{\beta,h\mathbf1}^{\mathrm f}e^{-U_C-hS_C}}
        {E_{\beta,0}^{\mathrm f}e^{-U_C}}.
 \tag{HU8}
\]
No quotient of infinite partition functions appears.
At \(h=0\), this ratio is exactly one. The finite positive-field
comparison gives \(0<\mathcal R_{\beta,h}(C)\le1\).
This is the homogeneous full normalizer obtained from EFNR's finite
ratio, with the fixed-hole passage proved here, not an exterior-only
likelihood.

## 3. Passing the finite CP comparison without an infinite source product

The separately frozen CP manuscript proposes, for every finite
ferromagnetic graph, nonnegative source and actual full induced hole,
\[
 0\le\log\frac{L_H(tf)}{L_{H\setminus C}(tf_{H\setminus C})}
   \le\frac{t^2}{2}\,[V_H(f)-V_{H\setminus C}(f_{H\setminus C})].
 \tag{HU9}
\]
Its full proof is in that frozen candidate. The present use is
conditional on independent acceptance of that exact finite theorem;
no additional extension is hidden in HU9.

Use HU9 only on finite graphs, with \(f=\mathbf1_H\) and \(t=h\).
Pass its finite variance difference by HU6 and its actual ratio by
HU7--HU8. The result is
\[
 \boxed{\quad
 0\le\log\frac1{\mathcal R_{\beta,h}(C)}
       \le\frac{h^2}{2}\Delta_{\beta,C}^{\mathrm{hom}},
 \qquad
 e^{-h^2\Delta_{\beta,C}^{\mathrm{hom}}}
       \le\mathcal R_{\beta,h}(C)^2\le1.
 \quad}
 \tag{HU10}
\]
This holds for every fixed finite \(C\), fixed strictly subcritical
\(\beta\), and every finite \(h\ge0\). The proof uses only a fixed
finite-hole limit. It asserts no homogeneous-source theorem at
criticality, where HU5 need not be summable, and no general infinite-hole
homogeneous loss.

## 4. The unchanged current row gives an inverse-half bound

For each endpoint \(y\), use the genuine independent zero-field currents
of sources \(\varnothing,\{0\}\triangle\{y\}\) and their complete positive
union component \(C_0^{12}\) of the physical root. Every positive even
count remains. For \(y=0\), the root remains despite the empty source
parity set. Fixed-subcritical EFNR shows that the complete component
is finite almost surely, so HU6--HU10 apply to every realized component.

Keep the original, unnormalized susceptibility endpoint measure
\[
 \mu_\beta(F)=\sum_yG_\beta(0,y)
    E_\beta^{\varnothing,\{0\}\triangle\{y\}}F(C_0^{12}),
 \qquad \mu_\beta(1)=\chi_\beta.
 \tag{HU11}
\]
This is exactly \(\lambda_R\nu_R^s\) when the original \(R,s\)
are later chosen with \(\beta=\beta_R(s)\). It is not a profile-pair
prior, a double-sourced law, or a probability measure.

EFNR's finite full-field identity, its complete-component convergence,
and the fixed-hole ratio limit HU8 together give
\[
 \Sigma_\beta(h)
 :=\sum_y\operatorname{Cov}_{\beta,h\mathbf1}
                     (\sigma_0,\sigma_y)
 =\mu_\beta(\mathcal R_{\beta,h}^2).
 \tag{HU12}
\]
For clarity, the field source is genuinely homogeneous in HU12.
The fixed Gaussian-field row from CP is a different response.

Here is the full fixed-field row passage. For each fixed endpoint \(y\),
EFNR20 gives total variation of the complete finite component law on
the countable space of finite vertex sets. On each fixed finite set
\(C\), HU8 passes its actual homogeneous ratio; every squared ratio is
in \([0,1]\). Restricting first to finitely many component sets and
then using total variation pays the expectation limit. The finite
EFNR identity, the zero-field limit of \(G_H(0,y)\), and the local
positive-field spin limits therefore identify the limit as
\(\operatorname{Cov}_{\beta,h\mathbf1}(\sigma_0,\sigma_y)\).
Finally the finite nonnegative covariance is at most \(G_H(0,y)\),
by that same ratio identity, and
\(G_H(0,y)\le G_\beta(0,y)\) with \(\sum_yG_\beta(0,y)<\infty\).
This proves both the convergent full row and HU12, at each fixed
\(\beta,h\). It uses HU8's new homogeneous ratio passage together
with EFNR's component theorem, rather than attributing the full
homogeneous row limit to the prior text alone.

Let \(m_\beta(h)=E_{\beta,h\mathbf1}^{\mathrm f}\sigma_0\).
On every finite free graph,
\[
 m_{\beta,H}(a)-m_{\beta,H}(0)
   =\int_0^a\sum_{y\in H}
       \operatorname{Cov}_{\beta,H,t\mathbf1}(\sigma_0,\sigma_y)\,dt
 \qquad(a<\infty).
\]
At each fixed \(t\), the preceding argument gives convergence of the row, with bound
\(\sum_yG_\beta(0,y)=\chi_\beta\). This constant is also an integrable
majorant on the fixed interval \(0\le t\le a\). Passing the finite
identity, using zero-field spin-flip symmetry, yields
\[
 m_\beta(a)=\int_0^a\Sigma_\beta(t)\,dt.
\]
Nonnegative-field GKS gives
\(\tanh a\le m_\beta(a)\le1\); hence \(m_\beta(a)\to1\) as
\(a\to\infty\). Nonnegativity and monotone integration therefore prove
\[
 \boxed{\quad\int_0^\infty\Sigma_\beta(h)\,dh=1.\quad}
 \tag{HU13}
\]
This is obtained after all finite-parameter thermodynamic passages.
There is no need to posit differentiability of an infinite partition
function or to interchange a growing interval with a volume limit.

Since every component contains the physical root,
\(\Delta_{\beta,C_0^{12}}^{\mathrm{hom}}\ge1\).
Use HU10, HU12, positive Tonelli and the elementary Gaussian integral:
\[
\begin{split}
 \frac{\sqrt\pi}{2}\,
 \mu_\beta\big((\Delta_{\beta,C_0^{12}}^{\mathrm{hom}})^{-1/2}\big)
 &=\mu_\beta\left(\int_0^\infty
             e^{-h^2\Delta_{\beta,C_0^{12}}^{\mathrm{hom}}}\,dh\right)\\
 &\le\int_0^\infty\mu_\beta(\mathcal R_{\beta,h}^2)\,dh
 =1.
\end{split}
\]
Thus the proposed CP comparison has the precise consequence
\[
 \boxed{\quad
 \sum_yG_\beta(0,y)\,
 E_\beta^{\varnothing,\{0\}\triangle\{y\}}
   [(\Delta_{\beta,C_0^{12}}^{\mathrm{hom}})^{-1/2}]
 \le\frac2{\sqrt\pi}
 \qquad(0<\beta<\beta_c).
 \quad}
 \tag{HU14}
\]
The constant is independent of \(\beta\), although its proof uses
\(\chi_\beta<\infty\) at each fixed coupling. For the probability
measure \(\mu_\beta/\chi_\beta\), the right side becomes
\(2/(\sqrt\pi\chi_\beta)\). Without that division, the measure on
the left still has mass \(\chi_\beta\).

## 5. Exact comparison with the original Gaussian question

Restore the original definitions explicitly:
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\quad W_R=\sum_xw_R(x),\quad
 C_R=E_{\beta_c}\Big(\sum_xw_R(x)\sigma_x\Big)^2,\quad
 \lambda_R=C_R/W_R,\quad
 \beta=\beta_R(s)=\beta_c-\frac{s}{6\lambda_R}\in(0,\beta_c),
\]
where \(R\ge1\) and \(s>0\) are fixed and admissible. Keep
\[
 \Delta_{\beta,C}(w_R)
 =\sum_{i,j}w_R(i)w_R(j)d_{\beta,C}(i,j),\qquad
 r(C)=\Delta_{\beta,C}(w_R)/C_R,
\]
and introduce only for comparison
\[
 r^{\mathrm{hom}}(C)
       =\Delta_{\beta,C}^{\mathrm{hom}}/C_R.
\]
Since \(0<w_R\le1\) and \(d_{\beta,C}\ge0\),
\[
 \Delta_{\beta,C}(w_R)\le\Delta_{\beta,C}^{\mathrm{hom}},\qquad
 (r^{\mathrm{hom}}(C))^{-1/2}\le r(C)^{-1/2}.
 \tag{HU15}
\]
There is no upper bound \(r^{\mathrm{hom}}\le1\); it is a different loss.

HU14, with the exact original \(\nu=\mu_\beta/\lambda_R\), reads
\[
 \boxed{\quad
 \nu((r^{\mathrm{hom}})^{-1/2})
 \le\frac2{\sqrt\pi}\frac{\sqrt{C_R}}{\lambda_R}
 =\frac2{\sqrt\pi}\frac{W_R}{\sqrt{C_R}}.
 \quad}
 \tag{HU16}
\]
However, HU15 puts this bounded quantity below the actual target
\(\mathcal J_R(s)=\nu(r^{-1/2})\). An upper bound on the smaller
quantity is not an upper bound on \(\mathcal J_R(s)\).
No uniform deterministic reverse comparison of these losses, and no
sufficient actual-law averaged replacement, has been proved here.

HU14 is therefore a positive homogeneous-loss result in the exact
original endpoint/current measure. It does not remove the original
Gaussian small-loss sector or pay the D joint cardinality/loss remainder.
The missing profile comparison is part of the conclusion, not an
assumption silently imported from finite source summability or from
a change of endpoint law.

## 6. Sources and adoption status

The CP body used only for HU9 is
[clock-positive-integral-scalar-deletion-bound.md](clock-positive-integral-scalar-deletion-bound.md),
frozen 2026-10-12 14:25:04 UTC, 21,296 bytes / 522 LF, Git blob
\(\mathtt{d672225695cf09bb814de8f6e96ecfd10dbc0a0b}\), SHA-256
\(\mathtt{348d1db2ce2f2d7b89e2bc8a03998af8d8b78c45cc0f703500d27983943c6d62}\).
The present formation author also authored CP and cannot independently
review it. Its [complete independent report and actual author reception](review-clock-positive-integral-scalar-deletion-bound.md)
preceded the complete independent HU review and actual reception.

The complete EFNR body was actually read from
[the immutable original-field-normalizer source](https://github.com/TheorySwampland/ising-model/blob/388e0d5856a451fe6857237ffcade012a7a1a895/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/exterior-field-normalizer-loss-and-subcritical-response.md),
Git blob \(\mathtt{33db3c7b16e49cdc48149081f70bf2f6e1fd7d93}\),
25,009 bytes / 333 LF. Its finite arbitrary-nonnegative-field identity
and complete-subcritical-component total variation are the adopted
inputs for HU11--HU12. The actual homogeneous ratio limit is HU8;
Section 4 explicitly combines it with those inputs and the summable
zero-field endpoint majorant to prove the whole homogeneous row limit.
EFNR already proves the finite full loss and the exact
second-field-derivative connection. HU6's nonsummable-source difference
passage is separately justified above.

For HU3, only the ordinary finite fourth-order Lebowitz bound and GKS
are used, including repeated marks. The complete self-contained
[Defect signed-energy-product source](https://github.com/TheorySwampland/ising-model/blob/070dcdf05c3784093e896738009e50a0c6670f56/research/critical-3d-ising-conformal-limit-defect/work/signed-energy-product.md),
blob \(\mathtt{4b31d0e121b4678328a042b8ca4518afc62bb4b0}\),
11,241 bytes / 303 LF with its literal CR retained, was actually fully
read. No general higher-Ursell monotonicity is invoked.

The complete M, D, LNR and HF bodies were actually read for the preceding
full-source comparison and its bounded deduplication. They already
supply the original Gaussian inverse-loss question, the independent
vertex factor and the retained true normalizer machinery; no novelty
is claimed for those inputs or for elementary magnetic integration.
HU14 is the deduction proposed here after explicitly making the
homogeneous variance difference finite. No repository-wide priority
claim is made.

No mathematical numerical program, graph scan, simulation or symbolic
calculation was executed for this derivation. Neither another unit nor
a frozen predecessor was modified. This full manuscript has its
own [complete independent review and actual reception](review-homogeneous-deletion-loss-inverse-half-row.md) after CP's reception, and asserts no
original Binder floor, non-Gaussian continuum law, fixed exponent,
full-sequence uniqueness or conformal covariance.
