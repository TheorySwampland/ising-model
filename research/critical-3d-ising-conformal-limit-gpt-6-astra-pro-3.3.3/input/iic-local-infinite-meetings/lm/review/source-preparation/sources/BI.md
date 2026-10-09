# Independent IIC intersections and the critical bubble

Ising 3.3.3. Author: transport_review. Written 2026-10-09 UTC. This is a new analytic continuation awaiting complete nonauthor review. Root posed the problem but supplied no formula or proof step. The author also wrote the reviewed AR and GM antecedents. Their frozen objects are unchanged; no self-review or new ancestor vote is being recorded.

GM left a deterministic diagram ratio for overlap of two independent pair-plus-vacuum IICs. This note pays it for coinciding roots, for every fixed root separation, and uniformly for separations small compared with the Gaussian bubble. Together with the actual critical bubble divergence, it gives a probability of at least \(1/4\) of infinitely many common vertices for every specified pair of roots. This is a statement about two independent full IIC experiments. It neither localizes their first intersection at the root-separation scale nor transfers the event to finite-source currents or native histories.

## 1. Law, old inputs and notation

The spin covariance is always
\[
 G(y)=E_{\beta_c}^{\mathrm f}\sigma_0\sigma_y
 \quad\hbox{on the nearest-neighbor zero-field Ising model on }\mathbb Z^3 .
 \tag{BI1}
\]
It is nonnegative, positive definite, even, and \(G(0)=1\). All present edges have the prescribed positive coupling \(\beta_c\). For each fixed \(x\in\mathbb Z^3\), sample independently two complete current experiments with laws \(P^{0\infty,\varnothing}\) and \(P^{x\infty,\varnothing}\). Each has its own sourced IIC current and its own independent vacuum current. Write their root components as \(C_0,C_x\) and the product law as \(\mathbf P_x\). Even at \(x=0\) the two samples remain independent. No common vacuum, output record, target conditioning, or proper four-source law is used.

We use GM's already reviewed one-point and two-hit conclusions:
\[
 \mathbf P(y\in C_r)=G(y-r),\qquad
 \mathbf P(y,z\in C_r)\le K_r(y,z),
\]
\[
 K_r(y,z)=\min\!\left\{G(y-r),G(z-r),
       G(y-z)[G(y-r)+G(z-r)]\right\}.
 \tag{BI2}
\]
The finite two-hit mechanism comes from ADC A.3 and source polarization; AR/GM supply its stated three-dimensional complete-IIC interpretation. It is not reproved or newly attributed here.

For \(R>0\) put
\[
 w_R(y)=e^{-|y|_2^2/(2R^2)},\quad
 A(y)=G(y)^2,\quad b_R=\sum_yw_R(y)A(y),\quad
 h_R(x)=\sum_yw_R(y)G(y)G(y-x),
\]
\[
 J_R(x)=\sum_yw_R(y)\mathbf1_{\{y\in C_0\cap C_x\}},\qquad
 N_x=|C_0\cap C_x|\in\mathbb N\cup\{\infty\}.
 \tag{BI3}
\]
Thus \(b_R\) is a Gaussian bubble, not \(\lambda_R=\sum w_RG\). GM16 gives \(E_xJ_R(x)=h_R(x)\), including all diagonal sites. Every fixed-width sum is finite. By Duminil-Copin--Panis v2 Theorem1.8,
\[
 \sum_yG(y)^2=\infty,\qquad b_R\uparrow\infty\quad(R\to\infty).
 \tag{BI4}
\]
The old unit Hardy theorem H2 further gives the all-real box-bubble bound \(\sum_{|y|_\infty\le R}G(y)^2\ge c\log(2+R)\) for \(R\ge1\). Hence
\[
 b_R\ge c_1\log(2+R)\quad(R\ge1),
 \tag{BI5}
\]
because the Gaussian is at least \(e^{-3/2}\) on that cube. H2 is an older consequence of the DCP unsquared lower inequality. It is not the literal statement of DCP Remark1.9, whose displayed bound in dimension three concerns the square of the box bubble. BI4 suffices for the infinite-intersection conclusion; BI5 is used only for an explicit growing-root range.

## 2. A squared-kernel payment of the GM diagram

First permit a deterministic observer \(f\ge0\), \(f\in\ell^1(\mathbb Z^3)\), whose Fourier transform is nonnegative. Assume \(f\not\equiv0\); the zero case consists of zero unnormalized sums and no ratios. Write
\[
 b_f=\sum_y f_yA(y),\quad
 b_f(r)=\sum_yf_yA(y-r),\quad
 h_f(x)=\sum_yf_yG(y)G(y-x).
 \tag{BI6}
\]
The squared covariance \(A=G^2\) is positive definite by the Schur product property, or by convolving the two finite positive spectral measures of \(G\). Multiplication of its spectral measure by the nonnegative Fourier transform of \(f\) proves that \(A*f\) is positive definite. Therefore
\[
 0\le(A*f)(r)=b_f(r)\le b_f,\qquad
 G(x)b_f\le h_f(x)\le b_f .
 \tag{BI7}
\]
The last upper bound is weighted Cauchy--Schwarz and \(b_f(x)\le b_f\). For the lower bound, GKS applied to \(\sigma_0\sigma_x\) and \(\sigma_0\sigma_y\) gives \(G(y-x)\ge G(x)G(y)\); sum against \(f_yG(y)\). Also \(b_f>0\): a nonzero positive-definite \(f\) has \(f_0>0\), and \(A(0)=1\). All fixed-distance \(G(x)\) are positive by a finite-path lower bound.

The Gaussian and every nonzero finite nonnegative mixture of centered Gaussians satisfy these observer hypotheses. More generally a nonnegative summable autocorrelation \(v*\widetilde v\), with \(v\ge0\) summable and \(\widetilde v(y)=v(-y)\), is an example. These are deterministic observers of the same IIC law, not replacements for its source prior.

Define
\[
 S_f(r)=\sum_{y,z}f_yf_zK_r(y,z)^2,\qquad
 \mathscr D_f(x)=\sum_{y,z}f_yf_zK_0(y,z)K_x(y,z).
\]
The third term in BI2 and \((u+v)^2\le2(u^2+v^2)\) give
\[
 \begin{split}
 S_f(r)
 &\le2\sum_{y,z}f_yf_zA(y-z)
       [G(y-r)^2+G(z-r)^2]\\
 &=4\sum_yf_yG(y-r)^2(A*f)(y)
 \le4b_fb_f(r).
 \end{split}
 \tag{BI8}
\]
Cauchy--Schwarz on the finite measure with weights \(f_yf_z\) now yields
\[
 \boxed{\quad
 \mathscr D_f(x)\le\sqrt{S_f(0)S_f(x)}
 \le4b_f^{3/2}\sqrt{b_f(x)}\le4b_f^2 .
 \quad}
 \tag{BI9}
\]
The sums include \(y=z\); no factorial moment or distinctness convention is used. Summability of \(f\) and \(K_r\le1\) justify all rearrangements and limiting finite sums.

Let \(J_f(x)=\sum_yf_y\mathbf1_{\{y\in C_0\cap C_x\}}\). Independence between the two experiments, and GM's exact two-hit product formula, give
\[
 E_xJ_f(x)=h_f(x),\qquad
 E_xJ_f(x)^2\le\mathscr D_f(x)\le4b_f^2,
\]
\[
 \boxed{\quad
 \frac{\mathscr D_f(x)}{h_f(x)^2}\le\frac4{G(x)^2},\qquad
 \mathbf P_x(J_f(x)\ge\theta h_f(x))
 \ge\frac{(1-\theta)^2}4
       \left(\frac{h_f(x)}{b_f}\right)^2
 \ge\frac{(1-\theta)^2G(x)^2}4
 \quad(0<\theta<1).
 \quad}
 \tag{BI10}
\]
The coinciding-root case has \(h_f(0)=b_f\) and constant four. For each fixed \(x\), BI10 is uniform over the stated observer class. Its explicit \(G(x)^{-2}\) is not a constant uniform in a root whose distance tends to infinity.

## 3. A legitimate critical translation-energy estimate

The old Fourier infrared inequality, ADC v4 Section5.2 (5.9)--(5.14), gives for \(\beta_c/2\le\beta<\beta_c\)
\[
 0\le\widehat G_\beta(p)\le C/\mathcal E(p),\qquad
 \mathcal E(p)=2\sum_{j=1}^3(1-\cos p_j),
 \tag{BI11}
\]
almost everywhere on the torus. Constants absorb the fixed coupling/Fourier normalization. At these subcritical temperatures \(G_\beta\) is summable, and the periodic finite-volume estimate passes to the unique infinite state as specified there. No summability of the critical covariance is asserted.

For a nonzero lattice vector \(x\), put \(a=|x|_2\ge1\). Subcritical Plancherel and \(\mathcal E(p)\ge c|p|_2^2\) on the fundamental torus show
\[
 \begin{split}
 \sum_y[G_\beta(y-x)-G_\beta(y)]^2
 &=\int |e^{ip\cdot x}-1|^2\widehat G_\beta(p)^2\,\frac{dp}{(2\pi)^3}\\
 &\le C\int_{|p|\le\pi\sqrt3}
           \frac{\min(4,a^2|p|^2)}{|p|^4}\,dp
 \le C_{\rm tr}a .
 \end{split}
 \tag{BI12}
\]
Indeed radial integration split at \(a^{-1}\) costs at most a constant times \(a^2a^{-1}+\int_{a^{-1}}^{\pi\sqrt3}r^{-2}dr\le Ca\). This controls the translation difference, not the unshifted critical \(\ell^2\) norm.

For completeness the pointwise passage to the prescribed critical free state uses only monotone free-volume correlations and finite-volume continuity:
\[
 G_{\beta_c}^{\mathrm f}(y)
 =\sup_H G_{H,\beta_c}^{\mathrm f}(y)
 =\sup_H\sup_{\beta<\beta_c}G_{H,\beta}^{\mathrm f}(y)
 =\sup_{\beta<\beta_c}G_\beta^{\mathrm f}(y).
\]
Consequently \(G_\beta(y)\uparrow G(y)\) as \(\beta\uparrow\beta_c\). Fatou on the counting measure in BI12 proves
\[
 \boxed{\quad
 \mathcal E_{\rm tr}(x):=\sum_y[G(y-x)-G(y)]^2
 \le C_{\rm tr}|x|_2\quad(x\ne0),\qquad \mathcal E_{\rm tr}(0)=0 .
 \quad}
 \tag{BI13}
\]
This procedure does not square a possibly singular critical Fourier measure, swap a critical susceptibility sum with a limit, or invoke four-dimensional triviality.

## 4. Fixed roots and growing roots on the Gaussian observation scale

Since \(0<w_R\le1\), weighted Cauchy--Schwarz, BI7 and BI13 give
\[
 0\le b_R-h_R(x)
 =\sum_yw_R(y)G(y)[G(y)-G(y-x)]
 \le\sqrt{b_R\mathcal E_{\rm tr}(x)}.
\]
The individual summands need not be nonnegative; the upper bound applies to the absolute value of their sum. The sum's lower sign comes from BI7, independently. Thus
\[
 \boxed{\quad
 \left(1-\sqrt{C_{\rm tr}|x|_2/b_R}\right)_+
 \le h_R(x)/b_R\le1 .
 \quad}
 \tag{BI14}
\]
For \(x=0\) the lower bound is exactly one. If \(q=C_{\rm tr}|x|_2/b_R<1\), BI9 and Paley--Zygmund imply the finite-scale payment
\[
 \frac{\mathscr D_{w_R}(x)}{h_R(x)^2}
 \le\frac4{(1-\sqrt q)^2},\qquad
 \mathbf P_x(J_R(x)\ge\theta h_R(x))
 \ge\frac{(1-\theta)^2}4(1-\sqrt q)^2 .
 \tag{BI15}
\]
All real \(R>0\) are covered whenever the stated condition holds. Combining the estimates yields the following distinct ranges.

* For the same root \(x=0\), the constant-four payment holds for every \(R>0\).
* For each fixed \(x\), BI4 and BI14 give \(h_R(x)/b_R\to1\), and the limiting upper ratio is at most four. BI10 remains an explicit all-\(R\) estimate before that limit.
* For a deterministic moving family \(x_R\) with \(|x_R|_2=o(b_R)\), the same convergence is uniform over that stated family. BI5 supplies the concrete sufficient range \(|x_R|_2=o(\log R)\), without choosing a new subsequence. A sufficiently small model-dependent constant times \(\log R\) gives the bounded-ratio version of BI15.
* If \(|x_R|\asymp R\), this argument gives a uniform payment only under an additional quantitative condition, such as \(b_R\ge cR\) with a sufficiently small separation-to-observer ratio. Such a lower bound for the actual \(b_R\) is not proved here. Bubble divergence alone does not supply it.

The last statement is a limit on this proof's quantified criterion, not a counterexample to macroscopic intersection. In particular the old real-space infrared bound only gives \(b_R\le CR\) for \(R\ge1\), by summing Gaussian shells against \(G(y)^2\le C/(1+|y|)^2\). It does not reverse that inequality. The observation width and root separation must remain distinct.

## 5. The actual implication of bubble divergence for full intersection

Fix \(x\) once and use the same two independent IIC samples for every \(R\). Then \(J_R(x)\uparrow N_x\) pointwise as \(R\to\infty\). BI4 and BI14 imply \(h_R(x)\to\infty\) and \(h_R(x)/b_R\to1\). For each integer \(m\) and \(0<\theta<1\), choose arbitrarily large \(R\) for which \(\theta h_R(x)\ge m\). BI10 therefore gives
\[
 \mathbf P_x(N_x\ge m)
 \ge \limsup_{R\to\infty}
       \mathbf P_x(J_R(x)\ge\theta h_R(x))
 \ge(1-\theta)^2/4.
\]
Taking \(m\to\infty\), then \(\theta\downarrow0\), proves
\[
 \boxed{\qquad
 \mathbf P_x(|C_0\cap C_x|=\infty)\ge\tfrac14
 \qquad\hbox{for every specified }x\in\mathbb Z^3 .
 \qquad}
 \tag{BI16}
\]
The same constant applies to each fixed \(x\). This quantifier gives a uniform bound for the *global event* over all finite separations, but it supplies no uniform radius in which intersections occur. For moving \(x_R\), BI16 may be applied separately to each global experiment; it cannot be read as a bound on \(J_R(x_R)\) in the matching observation window.

For comparison, if the same one-point laws had a finite bubble \(b_\infty=\sum_yG(y)^2\), then
\[
 E_xN_x=\sum_yG(y)G(y-x)\le b_\infty<\infty
 \tag{BI17}
\]
by Cauchy--Schwarz, so \(N_x<\infty\) almost surely. In the present three-dimensional model BI4 rules out that case. Infinite mean by itself would not prove BI16; it is the paid second-moment diagram, together with the translation estimate, that supplies a positive probability. Without the translation estimate, BI10 and GKS already give the weaker positive bound \(G(x)^2/4\) by the same argument.

No zero-one law is supplied, so BI16 is not upgraded to probability one. The argument uses neither one-endedness nor stability of root components under arbitrary finite current edits. At the finite-source stage the inherited complete pair-plus-vacuum components are finite; their intersections therefore have zero probability of being infinite. Local IIC convergence cannot transfer the event in BI16 back to that stage. This is an explicit reason to retain the limit order and not infer a finite-source Binder/capture payment.

## 6. Scope and source boundary

All mass/overlap estimates are on the already constructed full critical IIC law. At a fixed \(R\), the complete deterministic Gaussian observer is restored by Tonelli; its sum is bounded by \(\sum_yw_R(y)\). The GM complete-event passage and its finite-free/full-source order remain unchanged. BI12's auxiliary subcritical Fourier calculation concerns spin correlations only and is passed to the critical free covariance before use with IIC observables. It does not alter the IIC prior or create a new scale family.

The only bubble-rate input beyond divergence is old H2, used explicitly in BI5 and the logarithmic moving-root corollary. Its Hardy proof and DCP ancestry are retained as old results. The Schur product/Gaussian Fourier maximum mechanism is also inherited. The additions here are the squared-kernel contraction of GM's specific diagram, its legitimate translation-energy refinement, and the resulting quantified independent-IIC intersection consequences. No literature-wide priority claim is made.

A bounded rereading of Panis v2's high-dimensional susceptibility/avoidance discussion finds a different event under two sourced IIC currents combined in one union, with a \(d>4\) localization estimate. Those formulas are not substituted for our four-current product of two sourced-plus-vacuum experiments. Nor are RP's one-output likelihood denominators, proper-\(Q\) target conditions, native policies, or source-root posterior observers replaced by this product law.

These results do not establish a uniformly positive intersection in a box of size comparable to a macroscopically separated root pair, an actual finite-source non-Gaussian amplitude, or any field scaling/conformal conclusion. The original research problem remains open. No mathematical program or received helper was executed; exact source scopes, primary returns, and author history are bound separately.
