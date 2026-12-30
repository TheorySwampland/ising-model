# Finite-source intersection in a growing observation window

Unit **Ising 3.3.8**, batch 11. Author: **geometry11**.
Date: 2026-10-09 UTC. Status: original analytic continuation prepared
for complete nonauthor review.

The new result is a quantitative intersection estimate for **two
independent finite-source pair-plus-vacuum current experiments** in the
prescribed critical free state. Each experiment keeps its complete
Gaussian ordered endpoint prior and is then translated to its sampled
first endpoint. The source widths may be different and arbitrarily far
apart. All connecting witnesses in the new lower bound lie in specified
finite boxes. No IIC limit is taken in its proof.

The useful new localization cost is
\(\ell_R/(H b_R)\), where \(\ell_R=\sum w_RG\) and
\(b_R=\sum w_RG^2\). Independence between the two entire experiments
lets a return failure be weighted by the other component's one-point
hit probability. This pays a Gaussian observation width
\(R=S^{2/3}\) inside a path window of radius \(H=\lfloor S\rfloor\),
uniformly for both source widths at least \(S\). The power \(2/3\)
specifies a proved observation window; it is not a critical exponent.

The finite-current law, Gaussian translation estimate, absolute
single-component return bound, squared-kernel contraction, and critical
bubble lower bound are credited antecedents of 3.3.3. They are not
counted again as new theorems. The increment is their finite-source,
two-width, growing-window combination with the correlation-weighted
return payment. A separate elementary source-prior calculation pays
the volume cost of keeping two physical roots close.

**A positive limiting fourth defect has not been proved.** The
experiments here use four currents and prescribed relative roots.
The original fourth switching identity uses two sourced currents
with their physical ordered marks. The differences in both current
law and source sampling remain explicit throughout.

## 1. Original state, objects, and inherited theorem

The repository AGENTS.md and this unit's ENTRY.md, input/problem.md,
and input/README.md were read completely. AGENTS2.md was not read.
The state is exactly the infinite-volume limit of critical free-box,
zero-field, unit nearest-neighbor Ising measures on \(\mathbb Z^3\):
\[
 G(y)=E_0\sigma_0\sigma_y,\qquad G(0)=1,\qquad
 G\ge0,\qquad G(-y)=G(y).
 \tag{GD1}
\]
The function \(G\) is positive definite. No covariance exponent,
scale-limit assumption, selected scale sequence, or defect-collapse
hypothesis is imposed.

For every real \(s>0\), let
\[
 w_s(a)=e^{-|a|_2^2/(2s^2)},\qquad
 V_s=\sum_{a,b}w_s(a)w_s(b)G(a-b),\qquad
 \pi_s(a,b)=\frac{w_s(a)w_s(b)G(a-b)}{V_s}.
 \tag{GD2}
\]
The original ordered physical marks \(a,b\) are drawn with law
\(\pi_s\). Given those marks, draw independent currents with sources
\((\{a\}\triangle\{b\},\varnothing)\) in the same infinite critical
free state. Translate both complete integer-current records by \(-a\).
Call the resulting rooted law \(\mathcal Q_s\), and let \(C_s\) be its
positive-union component of \(0\). Thus the source parity is empty
when \(a=b\), but the physical root is retained.

This is precisely the relative-root law of 3.3.3's [AR] and [GM].
Its construction first takes genuine free outer-volume limits at
fixed physical sources, then restores the full summable source
weights. The complete fixed-source components and the bounded
descendant passage were constructed and reviewed in their inherited
FE/ID chain. We adopt that stated law through the complete AR/GM
proofs and their complete reviews. No new reading of every FE/ID
ancestor is claimed. Each \(C_s\) is finite almost surely at fixed
source width. It is not an FK cluster.

For \(y\in\mathbb Z^3\), put
\[
 K_s(y)=\sum_{a,b}w_s(a)w_s(b)G(a+y-b),\qquad
 k_s(y)=K_s(y)/V_s,\qquad
 p_s(y,z)=\mathcal Q_s(y,z\in C_s).
 \tag{GD3}
\]
The following are the actual adopted old statements:
\[
 \begin{split}
 &0\le k_s(y)\le1,\qquad
 p_s(y,y)=G(y)k_s(y),\\
 &p_s(y,z)\le
 G(y-z)\{G(y)k_s(z)+G(z)k_s(y)\},\\
 &p_s(y,z)\le
 {\cal K}_0(y,z):=
 \min\{G(y),G(z),G(y-z)[G(y)+G(z)]\},\\
 &0\le1-k_s(y)\le
 C\min\{1,|y|_2^2/s^2\}\qquad(s\ge1).
 \end{split}
 \tag{GD4}
\]
The one- and two-hit identities follow from ADC Proposition A.3
and the exact finite-source polarization in GM6--GM7.
The third line also uses event inclusion. The fourth line is AR16
for \(|y|\le s\), extended by \(0\le k_s\le1\) for larger \(y\).
It is an already established Gaussian translation estimate.

For an integer \(H\ge1\), use the actual lattice cube
\(B_H=[-H,H]^3\cap\mathbb Z^3\), and define
\[
 C_s^{\,H}=\{y:0\leftrightarrow_{B_H}y
       \text{ in the same total current}\}.
 \tag{GD5}
\]
Only edges with both endpoints in \(B_H\) may witness this connection.
The currents themselves are not resampled in \(B_H\).
The set \(C_s^{\,H}\) is a deterministic function of the original
record, and \(C_s^{\,H}\subseteq C_s\).
The old AR11 bound is
\[
 r_{s,H}(y):=
 \mathcal Q_s(y\in C_s\setminus C_s^{\,H})
 \le C/H
 \quad\text{if }H\ge2|y|_\infty+2,
 \tag{GD6}
\]
uniformly over every \(s>0\). The root return error is zero.
This is an absolute, original-source averaged estimate obtained
by short-source switching and the reflected free-graph screen.

The remaining covariance input is
\[
 \begin{split}
 &{\cal E}_{\rm tr}(x):=
 \sum_y[G(y-x)-G(y)]^2\le C_{\rm tr}|x|_2
 \quad(x\ne0),\qquad {\cal E}_{\rm tr}(0)=0,\\
 &G(y)\le C/(1+|y|_\infty),\qquad
 \sum_{|y|_\infty\le R}G(y)^2\ge c\log(2+R)
 \quad(R\ge1).
 \end{split}
 \tag{GD7}
\]
The translation-energy theorem is BI13 of [BI]. Its proof applies
Plancherel only below \(\beta_c\), uses the uniform infrared bound,
and takes the critical free limit by pointwise convergence and
Fatou. It never squares a possibly singular critical spectral
measure. The last inequality is the older H2 of [H], derived by
summing Duminil-Copin--Panis Theorem 1.3 through a bounded discrete
Hardy operator. The complete H proof and its actual review were
read. That review discloses the reviewer's earlier participation;
it is not relabeled as a blind review here. The literal primary
Remark 1.9 bounds the *square* of the bubble; H2 retains its own
attribution as a further consequence.

The original task still asks for one fixed pure power and constant,
all real meshes, strong \(\mathcal S'\) law and every finite real
Schwartz mixed moment, a non-Gaussian witness, full scalar OS including
Euclidean invariance and clustering, smooth separated kernels with
the standard two-point normalization, and every finite-image Möbius
map including special conformal maps. The auxiliary normalizers in
this note do not replace that target.

## 2. Deterministic covariance estimates and the old contraction

For a real observation width \(R\ge1\), write
\[
 b_R=\sum_y w_R(y)G(y)^2,\qquad
 \ell_R=\sum_yw_R(y)G(y),\qquad
 h_R(x)=\sum_yw_R(y)G(y)G(y-x).
 \tag{GD8}
\]
Here \(\ell_R\) is a Gaussian susceptibility sum, not a Lee--Yang
root. All sums are finite, and \(b_R\ge1\).

For clarity, the elementary Gaussian facts needed below are
\[
 \begin{gathered}
 0\le\sum_yw_R(y)G(y-x)^2\le b_R,\qquad
 0\le (G*w_R)(x)\le\ell_R,\qquad 0\le h_R(x)\le b_R,\\
 b_{\alpha R}\le\alpha^3b_R,\qquad
 \ell_{\alpha R}\le\alpha^3\ell_R
 \quad(\alpha\ge1),\\
 c\log(2+R)\le b_R\le CR,\qquad
 \ell_R^2\le CR^3b_R.
 \end{gathered}
 \tag{GD9}
\]
They are deterministic consequences of the same covariance.
Indeed \(G^2\) is positive definite by the Schur product property.
The torus Fourier transform of the lattice Gaussian is nonnegative:
\[
 \widehat w_R(p)=(2\pi)^{3/2}R^3
 \sum_{n\in\mathbb Z^3}e^{-R^2|p+2\pi n|_2^2/2}.
 \tag{GD10}
\]
Thus convolution with \(w_R\) preserves positive definiteness.
A positive-definite function has absolute value at any point
at most its value at zero. The convolution sums are also
nonnegative. This proves the first two inequalities in GD9;
weighted Cauchy proves the third.

Termwise comparison in GD10 gives
\(\widehat w_{\alpha R}\le\alpha^3\widehat w_R\).
Integration against the finite positive spectral measure of \(G\),
or of \(G^2\), proves the two dilation inequalities.
This spectral argument is the old GW/GM/BI mechanism, reproduced
here to specify exactly the observer class and constants being used.
It requires no critical Fourier density.

On \(B_R\), \(w_R\ge e^{-3/2}\), so H2 gives the lower \(b_R\)
bound. The real-space infrared estimate in GD7, summed in Gaussian
shells, gives \(b_R\le CR\). Finally,
\[
 \ell_R^2
 \le\Big(\sum_yw_R(y)\Big)
       \Big(\sum_yw_R(y)G(y)^2\Big)
 \le CR^3b_R,
 \tag{GD11}
\]
where the last Gaussian lattice sum is bounded by \(CR^3\)
for \(R\ge1\). It is GD11, rather than only
\(\ell_R\le CR^2\), that will enlarge the paid observation window.

The BI translation argument gives
\[
 0\le b_R-h_R(x)
 \le\sqrt{b_R{\cal E}_{\rm tr}(x)}
 \le \sqrt{C_{\rm tr}|x|_2b_R}.
 \tag{GD12}
\]
The sign of the sum comes from GD9; the individual summands
need not have that sign. Cauchy supplies the absolute-value
upper bound before GD7 is used.

We also need a polynomial observer estimate:
\[
 \begin{split}
 \sum_yw_R(y)|y|_2^2G(y)G(y-x)&\le CR^2b_R,\\
 \sum_yw_R(y)|y-x|_2^2G(y)G(y-x)
     &\le C(R^2+|x|_2^2)b_R .
 \end{split}
 \tag{GD13}
\]
For the first, apply Cauchy to the two factors under \(w_R\).
The squared first factor is bounded using
\[
 |y|_2^4w_R(y)\le CR^4w_{\sqrt2R}(y),
 \qquad b_{\sqrt2R}\le2\sqrt2\,b_R.
 \tag{GD14}
\]
The squared second factor is at most \(b_R\) by GD9. For the
second inequality in GD13 use
\(|y-x|^2\le2|y|^2+2|x|^2\) and \(h_R(x)\le b_R\).

For later reference, set
\[
 {\cal K}_r(y,z)={\cal K}_0(y-r,z-r),\quad
 {\cal D}_R(x)=\sum_{y,z}w_R(y)w_R(z)
                        {\cal K}_0(y,z){\cal K}_x(y,z).
 \tag{GD15}
\]
The existing BI8--BI9 contraction is
\[
 {\cal D}_R(x)\le4b_R^2.
 \tag{GD16}
\]
Here is its complete short calculation, with its attribution kept.
For \(A=G^2\), the third term of the minimum in GD4 yields
\[
 \begin{split}
 \sum_{y,z}w_R(y)w_R(z){\cal K}_r(y,z)^2
 &\le4\sum_yw_R(y)G(y-r)^2(A*w_R)(y)\\
 &\le4b_R\sum_yw_R(y)G(y-r)^2\le4b_R^2.
 \end{split}
 \tag{GD17}
\]
Cauchy between the \(r=0\) and \(r=x\) sums proves GD16.
The constant four and this squared-kernel mechanism are BI's,
not a new independent-IIC theorem of this unit. The present use
will be for the exact finite-source probabilities \(p_s,p_t\)
dominated by those kernels in GD4.

## 3. Two independent finite sources before localization

Draw independently one complete record with law \(\mathcal Q_s\)
and one with law \(\mathcal Q_t\), and translate the second by a
specified lattice vector \(x\). Denote this product experiment
by \(\mathbf P_{s,t,x}\). Each record has its own vacuum current.
Even if \(s=t\) and \(x=0\), the two records remain independent.
Define
\[
 J_{s,t;R}(x)=
 \sum_yw_R(y)\mathbf1_{\{y\in C_s\cap(x+C_t)\}}.
 \tag{GD18}
\]
The global expectation and second moment satisfy
\[
 \begin{split}
 \mu_{s,t;R}(x):=EJ_{s,t;R}(x)
 &=\sum_yw_R(y)G(y)G(y-x)k_s(y)k_t(y-x),\\
 EJ_{s,t;R}(x)^2
 &=\sum_{y,z}w_R(y)w_R(z)
                      p_s(y,z)p_t(y-x,z-x)
 \le4b_R^2.
 \end{split}
 \tag{GD19}
\]
These are literal first- and second-moment sums under two independent
experiments. Hits within either one experiment are not assumed
independent. The diagonal \(y=z\) and repeated source marks remain.

For all \(s,t,R\ge1\), GD4 and GD13 give the finite-width comparison
\[
 \begin{split}
 0\le h_R(x)-\mu_{s,t;R}(x)
 &\le Cb_R\left(\frac{R^2}{s^2}
                  +\frac{R^2+|x|_2^2}{t^2}\right),\\
 \mu_{s,t;R}(x)&\le h_R(x)\le b_R .
 \end{split}
 \tag{GD20}
\]
Indeed, \(1-k_s(y)k_t(y-x)\) is at most
\([1-k_s(y)]+[1-k_t(y-x)]\), since both \(k\)'s are in \([0,1]\).
Their quadratic bounds followed by GD13 prove GD20.
No limiting current law, far-endpoint asymptotic, or assertion
uniform in a growing local event was used.

The new scope of GD19--GD20 is the simultaneous finite-source
application with two different widths. The old source translation
bound and old contraction have been stated separately so that
this application is not misreported as rediscovery of either one.

## 4. New localization payment by the other component's hit probability

Now keep the same records and define
\[
 J^{\,H}_{s,t;R}(x)=
 \sum_yw_R(y)\mathbf1_{\{y\in C_s^{\,H}
                           \cap(x+C_t^{\,H})\}}.
 \tag{GD21}
\]
It is a finite sum, measurable from the two original current
restrictions to \(B_H\) and \(x+B_H\), after the specified
root translation. Every vertex counted has an internal path
to each root in that root's box. The statement does not require
all possible connecting paths to remain inside.

### Theorem GD1: a correlation-weighted return bound

There are model constants \(C,c>0\) such that, for every
\(s,t>0\), \(R\ge1\), integer \(H\ge8\), and
\(|x|_\infty\le H/8\),
\[
 \boxed{\quad
 0\le E[J_{s,t;R}(x)-J^{\,H}_{s,t;R}(x)]
 \le C\frac{\ell_R}{H}
       +C e^{-cH^2/R^2}b_R .
 \quad}
 \tag{GD22}
\]

**Proof.** For each \(y\), write
\[
 a_y=\mathcal Q_s(y\in C_s),\quad
 a_y^H=\mathcal Q_s(y\in C_s^H),\quad
 d_y=\mathcal Q_t(y-x\in C_t),\quad
 d_y^H=\mathcal Q_t(y-x\in C_t^H).
 \tag{GD23}
\]
Independence between the two complete experiments gives exactly
the difference \(a_yd_y-a_y^Hd_y^H\). It obeys
\[
 a_yd_y-a_y^Hd_y^H
 \le r_{s,H}(y)G(y-x)+G(y)r_{t,H}(y-x),
 \tag{GD24}
\]
using \(a_y,d_y\le G(y),G(y-x)\) from GD4.

If \(|y|_\infty\le H/4\), then
\(|y-x|_\infty\le3H/8\).
The integer condition \(H\ge8\) implies
\(H\ge2|y|_\infty+2\) and
\(H\ge2|y-x|_\infty+2\).
Apply the original AR11 bound GD6 to both return probabilities.
Summation of GD24 on this region gives at most
\[
 \frac CH\sum_yw_R(y)[G(y)+G(y-x)]
 \le \frac{2C\ell_R}{H},
 \tag{GD25}
\]
by the convolution maximum in GD9.
The improvement over a count of tested sites occurs in this line:
the other component still has to hit the site.

For the remaining region use
\(a_yd_y-a_y^Hd_y^H\le G(y)G(y-x)\).
If \(|y|_\infty>H/4\), then
\[
 w_R(y)\le e^{-H^2/(64R^2)}w_{\sqrt2R}(y).
 \tag{GD26}
\]
Its sum therefore costs at most
\[
 e^{-H^2/(64R^2)}h_{\sqrt2R}(x)
 \le 2\sqrt2\,e^{-H^2/(64R^2)}b_R.
 \tag{GD27}
\]
The two bounds prove GD22. Positivity and summability justify
the sums. The proof remains valid at coinciding roots and for
the empty parity-source channels. \(\square\)

The use of independence here is precise. Replacing the product
of two complete experiments by currents sharing a vacuum,
a target-conditioned experiment, or a common posterior output
would require a separate calculation of GD24. This theorem
does not assert that factorization in any of those laws.

## 5. New finite-window overlap theorem

Combine GD12, GD19--GD20 and GD22. Choose a fixed model constant
large enough in
\[
 \begin{split}
 \eta(s,t;R,H,x)=C\bigg[
 &\sqrt{\frac{|x|_2}{b_R}}
 +(R^2+|x|_2^2)(s^{-2}+t^{-2})\\
 &+\frac{\ell_R}{Hb_R}
 +e^{-cH^2/R^2}\bigg].
 \end{split}
 \tag{GD28}
\]
The first term is zero when \(x=0\). All terms are nonnegative.

### Theorem GD2: two source widths, one finite observation window

For all real \(s,t,R\ge1\), integer \(H\ge8\), and
\(|x|_\infty\le H/8\),
\[
 \boxed{\quad
 (1-\eta)_+b_R
 \le E J^{\,H}_{s,t;R}(x)\le b_R,\qquad
 E(J^{\,H}_{s,t;R}(x))^2\le4b_R^2.
 \quad}
 \tag{GD29}
\]
For every threshold \(u\ge0\),
\[
 \boxed{\quad
 \mathbf P_{s,t,x}(J^{\,H}_{s,t;R}(x)\ge u)
 \ge\frac14\left(1-\eta-\frac{u}{b_R}\right)_+^2.
 \quad}
 \tag{GD30}
\]
In particular a fixed upper bound on \(\eta\) strictly below
one pays a nonzero fraction of the bubble with positive probability.

**Proof.** The mean follows from the cited inequalities and
nonnegativity. Since \(0\le J^H\le J\), its second moment is
bounded by GD19. For a nonnegative square-integrable \(Z\),
\[
 E Z-u\le E[Z\mathbf1_{\{Z\ge u\}}]
 \le (EZ^2)^{1/2}P(Z\ge u)^{1/2}.
 \tag{GD31}
\]
Use the positive part of the left side, then substitute the
mean lower bound and second-moment upper bound in GD29.
When the displayed positive part is zero the probability
bound is simply zero. This proves GD30 without any passage
of an infinite-intersection event through a weak limit. \(\square\)

### Corollary GD3: a universal growing observation width

Let \(S\to\infty\) through **all real values**. Allow any two
source widths \(s(S),t(S)\ge S\), with no upper bound and no
assumed ratio limit. Take
\[
 R(S)=S^{2/3},\qquad H(S)=\lfloor S\rfloor,\qquad
 |x_S|_2=o(b_{R(S)}),\quad x_S\in\mathbb Z^3.
 \tag{GD32}
\]
Then
\[
 \frac{EJ^{\,H(S)}_{s(S),t(S);R(S)}(x_S)}{b_{R(S)}}\longrightarrow1,
 \qquad
 \liminf_{S\to\infty}
 \mathbf P_{s(S),t(S),x_S}
     (J^{\,H(S)}_{s(S),t(S);R(S)}(x_S)\ge\theta b_{R(S)})
 \ge\frac{(1-\theta)^2}{4}
 \quad(0<\theta<1).
 \tag{GD33}
\]
The assertions are uniform on any family satisfying the displayed
quantitative error condition. For any nonnegative deterministic
\(u_S=o(b_{R(S)})\), the liminf probability at threshold \(u_S\)
is at least \(1/4\). The same probability bound holds with the weighted
intersection mass replaced by the number of its common vertices,
since \(0<w_R\le1\).

**Proof.** GD9 gives \(b_R\le CR\). Hence the assumption on
\(x_S\) implies \(|x_S|=o(R)=o(S)\), so the condition
\(|x_S|_\infty\le H/8\) holds eventually. The source error in
GD28 is \(O(S^{-2/3})\). By GD11 and \(H\ge S/2\),
\[
 \frac{\ell_R}{Hb_R}
 \le C\frac{R^{3/2}}{S\sqrt{b_R}}
 =C b_R^{-1/2}\longrightarrow0.
 \tag{GD34}
\]
The tail in GD28 is at most \(Ce^{-cS^{2/3}}\).
The translation term tends to zero by hypothesis. Thus
\(\eta\to0\). GD29 and GD30 prove GD33 and its threshold
variant. No source-width limit was interchanged with free-volume
exhaustion. \(\square\)

Using the explicit H2 lower bound, the concrete sufficient
moving-root range is
\[
 |x_S|_2=o(\log S).
 \tag{GD35}
\]
More precisely, for roots in that range the error obeys
\[
 \eta\le
 C\sqrt{\frac{1+|x_S|_2}{\log(2+S)}}+
 C S^{-2/3}+Ce^{-cS^{2/3}}
 \tag{GD36}
\]
for sufficiently large \(S\). In particular there are fixed
\(c_0,c_1>0\) such that, for every fixed root displacement and
all sufficiently large real \(S\), uniformly in \(s,t\ge S\),
the two internal components have at least \(c_0\log S\) common
vertices with probability at least \(c_1\).

The numerical choice \(R=S^{2/3}\) is one paid tradeoff, not an
optimality claim. More generally GD28 allows any growing \(R,H\)
for which its four displayed error terms tend to zero.
The proof is a finite-source moving-window theorem derived
directly from finite-source hit and return estimates.
It is not total-variation convergence of a growing current
record to an IIC record, which has not been shown.

## 6. The physical root prior has a separate volume cost

The re-rooting in GD2 must not be confused with conditioning a
native fourth source experiment on a prescribed separation.
Here is an exact estimate in the unshifted original endpoint
prior that makes this distinction quantitative.

Let \(A_s\) be the first physical mark sampled from \(\pi_s\).
Its marginal is
\[
 \rho_s(a)=\frac{w_s(a)F_s(a)}{V_s},\qquad
 F_s(a)=(G*w_s)(a).
 \tag{GD37}
\]

### Proposition GD4: close physical roots have vanishing prior mass

There are model constants \(c,C>0\) such that, for all real
\(s\ge2\),
\[
 \rho_s(a)\le Cs^{-3}\quad\text{for all }a,\qquad
 \rho_s(a)\ge cs^{-3}\quad\text{when }|a|_\infty\le s.
 \tag{GD38}
\]
If \(A_s,\widetilde A_s\) are independent such physical marks,
then for every real \(0\le r\le s/2\),
\[
 \boxed{\quad
 c\left(\frac{r+1}{s}\right)^3
 \le P(|A_s-\widetilde A_s|_\infty\le r)
 \le C\left(\frac{r+1}{s}\right)^3.
 \quad}
 \tag{GD39}
\]
These estimates refer to the original source prior only.
They make no conditional assertion about its current geometry.

**Proof.** Completing the Gaussian square gives exactly
\[
 \sum_a w_s(a)w_s(a+z)
 =e^{-|z|_2^2/(4s^2)}
       \sum_a e^{-|a+z/2|_2^2/s^2}.
 \tag{GD40}
\]
The shifted last sum is between \(cs^3\) and \(Cs^3\),
uniformly in the lattice vector \(z\) and \(s\ge1\).
For example, tile Euclidean space by unit cubes around
the shifted lattice and compare the Gaussian on each cube
with fixed enlargements of its width. The same comparison
bounds ordinary Gaussian lattice sums at every real \(s\ge1\).
Consequently
\[
 V_s\asymp s^3\ell_{\sqrt2s}\asymp s^3\ell_s.
 \tag{GD41}
\]
The final comparison uses GD9 and
\(\ell_s\le\ell_{\sqrt2s}\).
The convolution maximum gives \(F_s(a)\le\ell_s\).
As \(w_s\le1\), this proves the upper GD38 bound.

For \(|a|_\infty\le s\), the inequality
\(|z+a|_2^2\le2|z|_2^2+2|a|_2^2\) yields
\[
 F_s(a)=\sum_zG(z)w_s(z+a)
 \ge e^{-3}\ell_{s/\sqrt2}
 \ge c\ell_s,\qquad w_s(a)\ge e^{-3/2}.
 \tag{GD42}
\]
Together with the upper half of GD41 this proves the lower GD38
bound.

For the upper GD39 bound sum first over
\(\widetilde a\in a+B_r\), using the upper density bound
and \(|B_r|\le C(r+1)^3\), and then use \(\sum_a\rho_s(a)=1\).
For the lower bound restrict \(a\) to \(B_{s/2}\) and
\(\widetilde a\) to \(a+B_r\subseteq B_s\).
Both densities are bounded below by \(cs^{-3}\);
there are at least \(cs^3\) first marks and
at least \(c(r+1)^3\) second marks for each one.
All real-radius roundings are included in these elementary
lattice counts. This proves GD39. \(\square\)

Thus a small-root-separation sector of radius \(r=o(s)\)
carries a vanishing part of the unshifted two-pair prior.
For the concrete range \(r=O(\log s)\) this prior mass is
\(O((\log s/s)^3)\).
Even the more general range \(r=o(b_{s^{2/3}})\) is at most
of order \(s^{2/3}\), by GD9, and its prior mass tends to zero.
This is an upper bound on the amount of native prior supported
by such a sector, not an upper bound on the full fourth defect.

There is another distinction before any such weighting can
be performed: \(\mathcal Q_s\) is an average over the sampled
root before translation. Fixing its translated root to zero
does not assert a uniform theorem conditional on every
unshifted value \(A_s=a\). GD39 is therefore not silently
multiplied into GD30 to manufacture a claim under a different
conditional current law.

## 7. Why this still does not supply a non-Gaussian floor

For the unnormalized scalar \(M_s=\sum_aw_s(a)\sigma_a\), put
\[
 D_s=-\kappa_4(M_s),\qquad
 \delta_s^{\rm cur}=\frac{D_s}{2V_s^2}.
 \tag{GD43}
\]
The factor \(2\) is part of the current convention.
The unit-variance scalar defect is \(D_s/V_s^2=2\delta_s^{\rm cur}\);
the fixed-reference defect used in SV10 differs by the squared
variance ratio. These normalizations are not interchangeable.

The ordinary fourth switching identity, averaged over two
independent ordered pairs drawn with \(\pi_s\), expresses
\(\delta_s^{\rm cur}\) as the probability that their source
components connect in the union of **two sourced currents**.
It includes physical endpoint coincidences, with their parity
cancellation convention. This is ADC (3.11) with its original
pair prefactors, followed by the nonnegative source sum.
One can first use finite sources in finite free boxes and
then the fixed-source free limit. No observation window is
inserted in that identity.

In GD18--GD33 there are instead **four currents**: one sourced
and one vacuum for each independent experiment. Their added
vacua can enlarge the components. The two roots have also
been re-centered independently and then placed at the specified
separation \(x\). Neither operation preserves the native fourth
switching experiment.

For the same physical marks, [ADC] (3.13) gives a comparison in
the direction
\[
 P^{ab,cd}(\text{native source connection})
 \ \le\
 P^{ab,cd,\varnothing,\varnothing}
 \bigl(C(n_1+n_3,a)\cap C(n_2+n_4,c)\ne\varnothing\bigr).
\]
Thus even a lower bound on that augmented event with the physical
marks still present would be in the wrong direction to prove a
native lower bound using this comparison alone. This is a
probability comparison from switching; no deterministic
inclusion between those two differently decomposed union events
is assumed.

The pre-existing [LCN] investigation records the exact finite-graph
augmented-collision minus partition-compensation formula and the
failed attempts to absorb its loop compensation. That complete
attempt record was read for route selection and deduplication;
its other-unit ancestors were not newly read or adopted as
premises of GD1--GD42. The present theorem does not estimate
that compensation, remove the two vacua, or pay the physical
macroscopic-root sector.

The new finite-source localization does address one specific old
gap: it avoids trying to pass an infinite IIC intersection event
backwards through local convergence. It proves a growing finite
intersection in the finite-source law directly. It leaves the
remaining law and root-separation gaps intact.

The own-unit MR07 finite defect bound and SV10's faithful response
criterion were read in their stated scopes. They remain valid:
the fourth defect can have a decaying finite-scale lower bound,
while Gaussian degeneration, positive-source response collapse,
and the actual scalar-query Fisher criterion remain linked as
already proved in batch 10. No estimate above supplies a positive
floor for any of those three quantities or a signed centered
scale primitive.

## 8. Source, novelty boundary, and continuation

All peer sources below were fetched in full UTF-8 at the immutable
repository snapshot
**3f4424e14234e47fa5fc8c49252d5959a7e515cd**.
AR, GM, BI and H and their complete available reviews were
actually read. Their complete source bodies and returned blob
identities are preserved in the branch's scratch intake; public
exact identities, actual source scopes, and display repairs
are recorded in the [author log](../msg/geometry-attempts-batch-11.md).
No old peer or own-unit file was changed.

| Source | Adopted scope here | Boundary retained |
| --- | --- | --- |
| [AR] and [AR review] | Original finite-source law, AR11 return bound, AR16 Gaussian translation estimate | AR's IIC limit and one-point theorem are not needed in GD19--GD36 |
| [GM] and [GM review] | GM6--GM7 finite-source one-/two-hit identities with all collisions and the stated infinite-law passage | No infinite-complement covariance identity is imported |
| [BI] and [BI review] | BI8--BI9 squared-kernel contraction and BI13 critical translation energy | BI16's global IIC event is not passed to finite sources |
| [H] and [H review] | H2 and its complete Hardy/shell proof, from the stated DCP Theorem 1.3 | H3 annular and H21 matrix statements are not premises |
| [RBC] and [RBC review] | Read for route selection only | Single-current containment and FK attachment do not remove either gap in §7 |
| [LCN] | Complete failure record, for deduplication only | No loop-compensation bound or conditional power law is adopted |

The official [ADC] v4 primary reading covered the §3.2 statements
(3.11) and (3.13), complete §5.2, and the Proposition A.3 two-hit
statement/proof at the precise rendered ranges in the log.
[DCP] v2 reading covered the original
model and MMS/infrared conventions, the sharp-length condition,
Theorem 1.3 with its displayed derivation, and Theorem 1.8 with
Remark 1.9. These are focused primary reads, not whole-paper
reproofs. The already reviewed positive-quadratic repair of the
off-axis spectral shorthand is not turned into an independent
new off-axis positive-measure premise.

New mathematical programs: **zero**. Old checker reruns:
**zero**. The proof is analytic. Python was used through
uv run python only for exact UTF-8/LF/SHA256/Git-blob
identity records and file preservation.

The next meaningful geometric target is now precise. It is either
a comparable bound in the native two-sourced-current law with
physical roots at separation comparable to the source width,
or an original averaged inequality controlling the augmented
loop compensation while preserving that source prior.
Another unlocalized moment of the same two independent augmented
experiments would not resolve these targets. The pure-power,
full-sequence, non-Gaussian, OS, and complete conformal task
remains unproved and unrefuted.

[AR]: https://github.com/TheorySwampland/ising-model/blob/3f4424e14234e47fa5fc8c49252d5959a7e515cd/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/short-source-switching-and-gaussian-return.md
[AR review]: https://github.com/TheorySwampland/ising-model/blob/3f4424e14234e47fa5fc8c49252d5959a7e515cd/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-short-source-switching-and-gaussian-return.md
[GM]: https://github.com/TheorySwampland/ising-model/blob/3f4424e14234e47fa5fc8c49252d5959a7e515cd/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/gaussian-root-mass-in-the-original-current-iic.md
[GM review]: https://github.com/TheorySwampland/ising-model/blob/3f4424e14234e47fa5fc8c49252d5959a7e515cd/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-gaussian-root-mass-in-the-original-current-iic.md
[BI]: https://github.com/TheorySwampland/ising-model/blob/3f4424e14234e47fa5fc8c49252d5959a7e515cd/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/independent-iic-intersections-and-bubble-growth.md
[BI review]: https://github.com/TheorySwampland/ising-model/blob/3f4424e14234e47fa5fc8c49252d5959a7e515cd/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-independent-iic-intersections-and-bubble-growth.md
[H]: https://github.com/TheorySwampland/ising-model/blob/3f4424e14234e47fa5fc8c49252d5959a7e515cd/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/critical-bubble-hardy-growth.md
[H review]: https://github.com/TheorySwampland/ising-model/blob/3f4424e14234e47fa5fc8c49252d5959a7e515cd/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-critical-bubble-hardy-growth.md
[RBC]: https://github.com/TheorySwampland/ising-model/blob/3f4424e14234e47fa5fc8c49252d5959a7e515cd/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/fixed-root-block-current-confinement-and-response.md
[RBC review]: https://github.com/TheorySwampland/ising-model/blob/3f4424e14234e47fa5fc8c49252d5959a7e515cd/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-fixed-root-block-current-confinement-and-response.md
[LCN]: https://github.com/TheorySwampland/ising-model/blob/3f4424e14234e47fa5fc8c49252d5959a7e515cd/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/critical-fourth-lower-bound-attempt.md
[ADC]: https://arxiv.org/html/1912.07973v4
[DCP]: https://arxiv.org/html/2404.05700v2
