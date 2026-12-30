# A positive clock integral for the full scalar deletion bound

Unit Ising 3.3.2. Formation author: /root/inverse_loss_frontier.
Date: 2026-10-12 UTC. Status: unchanged author-v1 with completed independent review.
The [complete independent review and actual author acceptance](review-clock-positive-integral-scalar-deletion-bound.md)
are preserved with this unchanged mathematical body. The original non-Gaussian
conformal scaling-limit problem remains open.

This route uses the normalized clock-character comparison already
proved in the Defect unit, and the finite positive-real-source
Lee--Yang product explicitly proved in P336 MR. The new step is a
positive integral of the logarithm of an actual two-replica transform.
It proves the previously proposed scalar full-hole inequality for
arbitrary nonnegative sources on arbitrary finite ferromagnetic graphs.
The proof does not require individual Lee--Yang zeros to move
monotonically, or a higher-Ursell coupling sign.

The investigation grew from the coordinating investigator's dyadic
clock observation. The author found the positive integral below while
checking which aggregate of the same clock transforms controls the
full Gaussian deficit. This and subsequent coordination are formation
contributions, not independent review. The separately frozen LR and
DY manuscripts are unchanged and are not used as unreviewed premises.

## 1. Ordered finite endpoint theorem

Let \(H\) be a common finite vertex set and let
\(0\le J^0_e\le J^1_e<\infty\) be two unordered-pair coupling
families. Missing edges are represented by zero coupling.
Let \(0\le f_i^0\le f_i^1\) be two real source profiles.
All spin states below have zero external field and free boundary.
For either endpoint, define
\[
 X_f=\sum_i f_i\sigma_i,\qquad
 L_{J,f}(t)=E_J e^{tX_f},\qquad
 V_{J,f}=E_JX_f^2,\qquad
 B_{J,f}(t)=\frac{t^2V_{J,f}}2-\log L_{J,f}(t).
 \tag{CP1}
\]
The transform and its denominator are normalized in the actual
zero-field probability law.

**Theorem 1.** For every real \(t\),
\[
 \boxed{\quad
 0\le B_{J^0,f^0}(t)\le B_{J^1,f^1}(t),\qquad
 0\le\log L_{J^1,f^1}(t)-\log L_{J^0,f^0}(t)
       \le\frac{t^2}{2}(V_{J^1,f^1}-V_{J^0,f^0}).
 \quad}
 \tag{CP2}
\]
In particular, for fixed \(f\), finite analyticity gives the genuine
normalized coupling-derivative inequality
\[
 0\le\partial_{J_e}\log L_{J,f}(t)
       \le\frac{t^2}{2}\partial_{J_e}V_{J,f}
       \qquad(J_e\ge0),
 \tag{CP3}
\]
with a right derivative at zero. Every physical source repetition
in moment expansions and every coincidence with the edge endpoints
is included. No restriction on the number of source sites, graph
cycles, or coupling magnitude is imposed.

The proof pays CP2 by an order between actual positive functions,
rather than by termwise signs of higher cumulants or by a coefficientwise
raw recursion on six distinct sites.

## 2. An actual positive clock transform

Use two independent copies \(\sigma,\tau\) of the same zero-field
Ising law at \(J\), and set
\[
 z_i=e^{i\theta_i}
    =\frac{1-i}{2}\sigma_i+\frac{1+i}{2}\tau_i,\qquad
 Z_f=\sum_i f_i z_i,\qquad
 2\cos(\theta_i-\theta_j)
       =\sigma_i\sigma_j+\tau_i\tau_j .
 \tag{CP4}
\]
Thus \(\theta_i\) takes the four clock values, and the normalized
clock state has exponent \(2\sum_eJ_e\cos(\theta_{e_-}-\theta_{e_+})\).
It is exactly the product of the two actual Ising probability laws.

The directly read Defect normalized-character theorem states that,
for every integer charge vector \(q\),
\[
 0\le E_{J^0}^{\rm clk}\cos\Bigl(\sum_iq_i\theta_i\Bigr)
       \le E_{J^1}^{\rm clk}\cos\Bigl(\sum_iq_i\theta_i\Bigr)
       \qquad(0\le J^0\le J^1).
 \tag{CP5}
\]
Reflection \(\theta\mapsto-\theta\) preserves each clock law,
so the corresponding sine expectation is zero.
In particular, for every ordered physical list
\((x_1,\ldots,x_n)\),
\[
 E_J^{\rm clk}\prod_{\ell=1}^n z_{x_\ell}
  =E_J^{\rm clk}\cos\Bigl(\sum_{\ell=1}^n\theta_{x_\ell}\Bigr)
  \ge0
\]
and this quantity increases with the couplings.
Repeated physical vertices merely add their integer charges.

For \(v\ge0\), define
\[
 \begin{split}
 \Phi_{J,f}(v)
   &:=E_J^{\rm clk}e^{\sqrt2\,v Z_f}\\
   &=L_{J,f}(e^{-i\pi/4}v)\,
                     L_{J,f}(e^{i\pi/4}v)
    =|L_{J,f}(e^{i\pi/4}v)|^2 .
 \end{split}
 \tag{CP6}
\]
The equality is the exact two-replica factorization in CP4.
There is no unnormalized clock or spin partition function on either
side.

To check its order, expand the first line of CP6:
\[
 \Phi_{J,f}(v)
 =\sum_{n=0}^{\infty}\frac{(\sqrt2\,v)^n}{n!}
        \sum_{x_1,\ldots,x_n}
           f_{x_1}\cdots f_{x_n}
            E_J^{\rm clk}z_{x_1}\cdots z_{x_n}.
 \tag{CP7}
\]
Every coefficient is real and nonnegative by CP5.
Since \(|z_i|=1\), the absolute series is bounded by
\(e^{\sqrt2\,v\sum_i f_i}\).
Termwise comparison is therefore legitimate.
The empty term is one; both the source coefficients and the
normalized character expectations have the required orders.
Consequently
\[
 \boxed{\quad
 1\le\Phi_{J^0,f^0}(v)\le\Phi_{J^1,f^1}(v)
 \qquad(v\ge0,\ J^0\le J^1,\ 0\le f^0\le f^1).
 \quad}
 \tag{CP8}
\]
Taking logarithms preserves this order. This is a comparison of
positive real values of the complete transform. It does not compare
individual zeros, and it does not assert nonnegative Taylor
coefficients for \(\log\Phi\).

## 3. An elementary positive integral

For \(z\ge0\), let \(b(z)=z-\log(1+z)\).
The identity needed here is
\[
 \boxed{\quad
 b(z)=\frac1\pi\int_0^\infty
          \frac{r^2}{1+r^2}
                    \log\left(1+\frac{z^2}{r^2}\right)\,dr .
 \quad}
 \tag{CP9}
\]
A direct proof avoids any unrecorded inversion theorem.
Use
\(\log(1+z^2/r^2)=\int_0^z2u/(r^2+u^2)\,du\)
and nonnegative Tonelli. For \(u\ge0\),
\[
 \int_0^\infty
       \frac{r^2\,dr}{(r^2+1)(r^2+u^2)}
           =\frac{\pi}{2(1+u)} .
 \tag{CP10}
\]
For \(u>0\), \(u\ne1\), this follows by partial fractions and
\(\int_0^\infty(r^2+a^2)^{-1}dr=\pi/(2a)\).
The cases \(u=0,1\) follow directly or by the continuous limit.
The right side of CP9 is therefore
\(\int_0^z u/(1+u)\,du=b(z)\).
Every integrand used in this calculation is nonnegative.

For a finite strictly positive real source, the credited MR
finite Lee--Yang product is
\[
 L_{J,f}(t)=\prod_j(1+a_jt^2),\qquad
 a_j>0,\quad \sum_j a_j<\infty,\qquad
 V_{J,f}=2\sum_j a_j,\qquad
 K_{J,f}:=3V_{J,f}^2-E_JX_f^4=12\sum_j a_j^2 .
 \tag{CP11}
\]
This product is valid for arbitrary real positive weights.
MR Lemma 2.1 proves disk nonvanishing by finite incidence-variable
contraction; substituting \(e^{-2tf_i}\) works when \(\Re t>0\)
without integer weights. Spin flip gives the other half-plane.
The bounded finite sum is entire of order at most one.
Paired Hadamard factors at the imaginary zeros give CP11;
evenness removes the linear exponential and order at most one
excludes a quadratic Gaussian factor. Multiplicities remain.
The complete proof, not only its statement, was directly read.

By CP6 and CP11,
\[
 B_{J,f}(t)=\sum_j b(a_jt^2),\qquad
 \Phi_{J,f}(v)=\prod_j(1+a_j^2v^4).
 \tag{CP12}
\]
Apply CP9 term by term and use nonnegative Tonelli:
\[
 \boxed{\quad
 B_{J,f}(t)=\frac1\pi\int_0^\infty
       \frac{r^2}{1+r^2}
          \log\Phi_{J,f}(|t|/\sqrt r)\,dr .
 \quad}
 \tag{CP13}
\]
This retains the exact full transform, not its quartic approximation.
The integral is finite. In fact,
\[
 0\le \frac{r^2}{1+r^2}
          \log\Phi_{J,f}(|t|/\sqrt r)
 \le\frac{t^4\sum_j a_j^2}{1+r^2}
 =\frac{K_{J,f}t^4}{12(1+r^2)}.
 \tag{CP14}
\]
This one integrable bound controls both endpoints of the \(r\)-integral.
It also recovers \(B_{J,f}(t)\le K_{J,f}t^4/24\), but that relaxation
is not used for the order in CP2.

If some \(f_i=0\), replace all coefficients on the fixed finite
graph by \(f_i+\varepsilon\). The finite moments and transforms
converge as \(\varepsilon\downarrow0\), as do the complex transforms
in CP6 at each fixed argument. Their fourth deficits are bounded
by \(2(\sum_i(f_i+\varepsilon))^4\).
Equation CP14 consequently gives a common integrable bound, so
CP13 passes by dominated convergence.
This proves the representation for every nonnegative finite source,
including zero source and isolated vertices, without tracking zeros.

## 4. Proof of the ordered theorem and the genuine full hole

For ordered \(J^0,J^1,f^0,f^1\), CP8 gives a pointwise order
between the positive logarithms under CP13's positive integration
weight. It follows immediately that
\(B_{J^0,f^0}(t)\le B_{J^1,f^1}(t)\).
Nonnegativity follows either from the same representation or
from ordinary Wick domination. This proves the first part of CP2.

For completeness, \(L_{J^0,f^0}(t)\le L_{J^1,f^1}(t)\)
also follows from the actual even spin moment expansion:
GKS makes every even correlation nonnegative and coupling-monotone,
and every ordered source coefficient is nonnegative and
coordinatewise increasing. Spin flip removes odd moments.
The finite exponential series converges absolutely, so the
same orders hold for its sum at every real \(t\).
Rearrange the just proved \(B\)-comparison to obtain the upper
logarithmic bound in CP2. Finite analyticity then gives CP3.
No termwise higher-cumulant comparison is taken from this
nonnegative function inequality.

Now fix any deterministic \(C\subseteq H\).
To represent its actual induced free complement \(D=H\setminus C\)
on the same vertex set, cut all edges with at least one endpoint
in \(C\), including internal \(C\) edges, and set the source
coefficients on \(C\) to zero. The removed vertices are isolated
with no source and contribute exactly one to the normalized
transform. Thus this lower endpoint has
\(L_{J^0,f^0}=L_D(tf_D)\) and \(V_{J^0,f^0}=V_D(f_D)\).
Its couplings and source are coordinatewise below the original ones.
Putting
\[
 \Delta_C(f)=V_H(f)-V_D(f_D),\qquad
 {\cal R}_{H,tf}(C)=\frac{L_D(tf_D)}{L_H(tf)}
\]
in CP2 proves
\[
 \boxed{\quad
 0\le\log\frac{L_H(tf)}{L_D(tf_D)}
       \le\frac{t^2}{2}\Delta_C(f),\qquad
 e^{-t^2\Delta_C(f)}\le{\cal R}_{H,tf}(C)^2\le1 .
 \quad}
 \tag{CP15}
\]
Every ordered variance pair and every removed physical source is
included in \(\Delta_C\). This is the complete loss, not the
exterior-only covariance loss or a conditional prediction.
Empty holes, empty complements, zero couplings and arbitrary
disconnected removed sets are included.

## 5. Fixed summable sources and arbitrary fixed infinite holes

The representation and ordered theorem pass to zero-field free
states on any countable locally finite graph with finite nonnegative
couplings, for any fixed ordered pair of nonnegative summable
sources. Both sets of couplings are restricted to common finite
induced exhaustions before passage.

Here is the full fixed-parameter argument.
Every fixed even spin correlation has its increasing bounded GKS
limit under free exhaustion; odd moments vanish.
The corresponding finite Walsh probabilities converge consistently
and define the free state, independently of the chosen cofinal
exhaustion. The same construction applies to either ordered
coupling family and to every induced hole graph.

For \(f\in\ell^1\), \(|X_f|\le W=\sum_i f_i\).
A finite source cutoff of omitted mass \(q\) changes the \(k\)-th
power by at most \(kW^{k-1}q\), and changes the exponential at a
fixed complex \(z\) by at most \(|z|e^{|z|W}q\).
First pass a fixed finite source support using the local free
limits and then let the deterministic tail decrease to zero.
This passes \(V,K,L(z)\), and therefore the actual \(\Phi(v)\)
of CP6 at each real \(v\), to their full-source values.
All finite \(\Phi(v)\ge1\); logarithms pass continuously.

The bound \(K\le2V^2\le2W^4\) follows from
\(E X^4\ge(E X^2)^2\) and holds uniformly in all containing graphs.
Thus CP14 is uniformly bounded by a fixed multiple of
\(t^4/(1+r^2)\).
Dominated convergence passes the exact positive integral CP13.
This does not assume an infinite-volume zero product.
Alternatively CP2 follows directly by passing its finite
variances and transforms, whose real values are at least one.

For a fixed \(C\), possibly infinite, take
\(D_n=H_n\setminus(C\cap H_n)\). This sequence is cofinal in the
actual induced graph \(D=H\setminus C\).
The same source-tail argument passes \(V_D(f_D)\) and \(L_D(tf_D)\),
so CP15 holds for this full induced complement.
The proof fixes the full coupling families, summable sources and
amplitude before exhaustion. It does not interpolate over infinitely many cut edges,
differentiate an infinite partition function, or require
subcritical susceptibility. At a fixed finite \(\beta\), it
therefore includes the prescribed critical free state.

## 6. Original full Gaussian component and all-amplitude comparison

For every real \(R\ge1\), retain
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\quad
 W_R=\sum_xw_R(x),\quad C_R=E_{\beta_c}^{\rm f}X_{w_R}^2,\quad
 \lambda_R=C_R/W_R,\quad
 \beta=\beta_R(s)=\beta_c-\frac{s}{6\lambda_R}>0,\quad s>0 .
 \tag{CP16}
\]
Every current, spin field and hole below is evaluated at this same
strictly subcritical \(\beta\), while \(C_R\) remains critical.
For each endpoint \(y\), sample the actual independent zero-field
currents with sources \(\varnothing,\{0\}\triangle\{y\}\), their
factorial weights and their respective source partition functions.
Let \(\mathcal C\) be the complete positive union component of the
physical root zero. Positive even counts remain; at \(y=0\), the
physical root is retained although the source set is empty.

Use the original finite measure and its exact mass
\[
 \nu(F)=\frac1{\lambda_R}\sum_yG_\beta(0,y)
      E_\beta^{\varnothing,\{0\}\triangle\{y\}}F(\mathcal C),
 \qquad D_\chi=\nu(1)=\frac{\chi_\beta}{\lambda_R},\qquad
 r(\mathcal C)=\frac{\Delta_{\beta,\mathcal C}(w_R)}{C_R}.
 \tag{CP17}
\]
The full Gaussian belongs to \(\ell^1\) at this fixed \(R\);
there is no support truncation in these definitions.
The full loss uses the genuine infinite induced complement.
The root and GKS give \(C_R^{-1}\le r\le1\).

At any \(u>0\), CP15 supplies the pointwise actual-component bound
\[
 \boxed{\qquad
 e^{-u^2r(\mathcal C)}
       \le {\cal R}_{\beta,\,uw_R/\sqrt{C_R}}(\mathcal C)^2
       \le1 .
 \qquad}
 \tag{CP18}
\]
There is no fourth-error budget or amplitude restriction in CP18.
It is a lower bound on the ratio square. A larger homogeneous
field cannot be substituted in this lower bound with the same
Gaussian loss.

Define the actual localized-field row
\[
 S_{\rm loc}(u)=\frac1{\lambda_R}\sum_y
  \operatorname{Cov}_{\beta,\,uw_R/\sqrt{C_R}}(\sigma_0,\sigma_y)
      =\nu({\cal R}_{\beta,\,uw_R/\sqrt{C_R}}^2),
 \qquad 0<S_{\rm loc}(u)\le D_\chi .
 \tag{CP19}
\]
The equality is the credited EFNR14 identity with the exact
zero-field source normalizers and the full component.
At fixed \(\beta,R,y\), EFNR18--20 provide convergence of the
complete component in total variation on finite vertex sets.
For each such fixed set, the spin and hole transforms pass by
Section 5. Their ratios lie in \([0,1]\); a finite-set restriction
then pays the component tail. Finally \(G_\beta(0,y)\) is a
summable endpoint dominating function.
Thus CP19 and the averaged CP18 hold before any parameter is
allowed to vary. No total variation limit of all infinite
current counts or uniformity near \(\beta_c\) is asserted.

## 7. Consequences for the actual small-loss and inverse rows

Averaging CP18 gives the genuine Laplace comparison and its
small-loss consequence
\[
 \boxed{\quad
 S_{\rm loc}(u)\ge\nu(e^{-u^2r}),\qquad
 \nu(r\le\eta)\le e^{u^2\eta}S_{\rm loc}(u),\qquad
 \nu(r\le\eta)\le e\,S_{\rm loc}(\eta^{-1/2})
 \quad(\eta>0).
 \quad}
 \tag{CP20}
\]
Every formula uses the same finite measure \(\nu\).
In the probability law \(P_\chi=\nu/D_\chi\), both sides of the
small-loss inequality are divided by the actual \(D_\chi\).
The comparison now reaches every positive loss threshold, including
the original lower endpoint \(C_R^{-1}\); there is no leftover
\(\sqrt\epsilon\) threshold from the fourth-error method.

For the original inverse-half-loss row
\(\mathcal J_R(s)=\nu(r^{-1/2})\), nonnegative Tonelli yields
\[
 \frac{\sqrt\pi}{2}\mathcal J_R(s)
    =\int_0^\infty\nu(e^{-u^2r})\,du
    \le\int_0^\infty S_{\rm loc}(u)\,du
    \le D_\chi\sqrt{C_R}<\infty .
 \tag{CP21}
\]
The last estimate is the already available root cosh payment from D4--5,
not a new uniform bound. Indeed, cut all couplings involving a finite
realized component while retaining its source. The actual cut transform
is \(L_D\prod_{x\in\mathcal C}\cosh(tw_R(x))\).
GKS coupling restoration increases \(L_H\); hence the full ratio
is at most \(\operatorname{sech}(t)\), because \(0\in\mathcal C\)
and \(w_R(0)=1\). The fixed-source passage gives
\(S_{\rm loc}(u)\le D_\chi\operatorname{sech}^2(u/\sqrt{C_R})\).
Integrating proves the last part of CP21.
This coarse last bound alone does not improve the original elementary
\(\mathcal J\le\sqrt{C_R}D_\chi\).

There is also the literal layer-cake certificate
\[
 \boxed{\quad
 \mathcal J_R(s)\le D_\chi+\frac12
   \int_{C_R^{-1}}^1\eta^{-3/2}
      \min\{D_\chi,e\,S_{\rm loc}(\eta^{-1/2})\}\,d\eta .
 \quad}
 \tag{CP22}
\]
The equality underlying this is
\(\mathcal J=D_\chi+\frac12\int_{C_R^{-1}}^1
 \eta^{-3/2}\nu(r\le\eta)\,d\eta\).
It is not an inverse of the mean loss.

These are upper certificates for the original inverse moment in
terms of a specified actual-model field response. No sufficiently
small upper bound on that response or its integral is proved here.
The known \(S_{\rm loc}\le D_\chi\) still gives only
\(\mathcal J\le\sqrt{C_R}D_\chi\) through CP22.
The localized covariance row is not the integrated homogeneous
magnetization response \(m_\beta(h)/(h\lambda_R)\);
field ordering does not supply the needed upper replacement.
No scale-uniform inverse moment, joint loss/cardinality estimate,
or Binder floor is inferred.

## 8. Direct inputs, comparison and limits of adoption

The complete Defect normalized-clock proof was directly read from
its raw object at commit
070dcdf05c3784093e896738009e50a0c6670f56:
[work/signed-energy-product.md](https://github.com/TheorySwampland/ising-model/blob/070dcdf05c3784093e896738009e50a0c6670f56/research/critical-3d-ising-conformal-limit-defect/work/signed-energy-product.md).
Its Git blob is
4b31d0e121b4678328a042b8ca4518afc62bb4b0,
11241 bytes / 303 LF, SHA-256
2a3c6eef0db2f492692cfa6b7361482433ebbaad7b013b422488c223f8add4f5.
The original literal CR is preserved.
The only needed conclusion is its normalized finite character
comparison for arbitrary integer charges. The proof keeps both
normalizers and applies to arbitrary finite nonnegative couplings.

The complete P336 real-source product proof was freshly read at
bc175f5bff3d515466877fba44e8a886c1953bf3:
[work/batch15-spatial-magnetic-response.md](https://github.com/TheorySwampland/ising-model/blob/bc175f5bff3d515466877fba44e8a886c1953bf3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch15-spatial-magnetic-response.md),
24531 bytes / 398 LF, blob
656b67288e43c8fc86d6941276f735e669c8e25b, SHA-256
0325b79f5b61f358f6d1fdab30d575b72dff853bc34b4a6fc194c36474a3cb16.
Only its finite Lemma 2.1 product and its full proof are adopted.
The spatial random-domain, magnetic-continuity, and conditional
Binder conclusions of that manuscript are not inputs here.
The entire own GFR335 and LNR197 bodies were also read, preserving
their attribution of that real-source product.

The complete EFNR source was freshly read at
388e0d5856a451fe6857237ffcade012a7a1a895:
[work/exterior-field-normalizer-loss-and-subcritical-response.md](https://github.com/TheorySwampland/ising-model/blob/388e0d5856a451fe6857237ffcade012a7a1a895/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/exterior-field-normalizer-loss-and-subcritical-response.md),
25009 bytes / 333 LF, blob
33db3c7b16e49cdc48149081f70bf2f6e1fd7d93, SHA-256
c8126f562d72a7341afd45f45f0af11d6b9d439f934aaf87f99af11d5ece74e9.
It supplies the actual complete-component identity and its
fixed-subcritical component/row passage used in CP19.

Own M396, D123 and HF682 were completely reread at that same
388e0d58 pin during the immediately preceding full-source work.
M Section 7 and the completely read published WR46 leave the
unrestricted unit-factor scalar inequality unpaid in those bodies.
HF18--20 already use the all-even Wick increment for raw
moments/transforms. The present proof instead integrates the log
of the positive clock transform CP6. The new scalar proof is
independent of their unproved coefficientwise raw recursion.
In particular, it does not establish that general six-site raw
recursion or any higher-Ursell coupling monotonicity.

This is a bounded source comparison, not an exhaustive priority claim.
No claim about individual Lee--Yang zero motion is used.
No event-filtered or field-weighted zero-field kernel is declared
positive semidefinite. No current law is changed, and no physical
source mark is removed by parity cancellation.

No mathematical program, symbolic calculation, numerical probe,
simulation or graph scan was executed for this derivation.
Source scripts only retrieved and identified complete text.
The full-source scalar inequality and its actual-row consequences
have completed independent review and author reception. The required quantitative
small-loss upper control, original non-Gaussian continuum limit,
fixed pure power, full-mesh uniqueness and conformal covariance
remain open.
