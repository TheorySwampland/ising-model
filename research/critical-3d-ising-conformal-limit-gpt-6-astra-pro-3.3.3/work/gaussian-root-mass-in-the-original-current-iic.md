# Gaussian root mass in the original double-current IIC

Ising 3.3.3. Author: transport_review. Written 2026-10-09 UTC. This is an analytic continuation awaiting complete nonauthor review. Root posed the research question and has received progress announcements; no proof step from root or another investigator is used. The author also wrote the separately reviewed AR precursor. Earlier frozen objects are unchanged.

For the original pair-source-plus-vacuum current IIC in three dimensions, let \(M_R\) be the complete root component's mass against the Gaussian \(w_R\). We prove \(EM_R=\lambda_R\) and \(EM_R^2\le2\lambda_R^2\). This is an application of AR's complete-event return control and older two-hit identities, not a new switching mechanism. We also retain an exact prelimit deletion-square defect and give a deterministic diagram ratio sufficient for overlap of two explicitly independent IICs. That diagram ratio is not paid uniformly at separated macroscopic roots here. No original native capture, positive Binder amplitude, scaling-limit uniqueness, or conformal conclusion is asserted.

## 1. Objects and inherited inputs

Use the prescribed critical, zero-field, nearest-neighbor free Ising state on \(\mathbb Z^3\). Write
\[
 G(x,y)=G(y-x)=E\sigma_x\sigma_y,\quad
 w_s(x)=e^{-|x|_2^2/(2s^2)},\quad
 \lambda_s=\sum_xw_s(x)G(x),\quad
 V_s=\sum_{a,b}w_s(a)w_s(b)G(a,b).
 \tag{GM1}
\]
All widths are real and positive. The covariance is nonnegative, at most one, translation invariant and positive definite. Let
\[
 K_s(y)=\sum_{a,b}w_s(a)w_s(b)G(a+y,b),\qquad
 \pi_s(a,b)=w_s(a)w_s(b)G(a,b)/V_s .
 \tag{GM2}
\]
The physical ordered marks are retained when \(a=b\); the corresponding parity source is empty. Choose \((a,b)\) under this precise \(\pi_s\), then independent currents with sources \((ab,\varnothing)\). Let \(C_a\) be their complete positive-union component rooted at \(a\). Translate this record by \(-a\); denote its law by \(\mathcal Q_s\). It is the original AR law, not a proper four-source \(Q\), an independently chosen target law, or an FK cluster law.

For a fixed finite complete component \(C\), define
\[
 B_C(i,j)=G(i,j)-G_{\mathbb Z^3\setminus C}(i,j),
 \tag{GM3}
\]
where the latter is the actual induced zero-field free covariance, extended by zero on deleted vertices. Thus \(0\le B_C(i,j)\le1\). For each fixed finite pair of physical sources, the old FE/ID construction and CT's recalled law give the finite complete-component distribution and the bounded-descendant free-volume passage. We use CT14's exact identities in that already constructed infinite law.

To specify the weights used below, \(W_{ab}(C)\) is the sum of the two integer-current weights on the finite induced graph \(C\), with sources \((ab,\varnothing)\) and connected positive union \(C\); it is zero unless both physical marks lie in \(C\). The singleton convention is \(W_{aa}(\{a\})=1\). Put \(W_c(C)=\sum_{a,b}c_ac_bW_{ab}(C)\) and \(a_C=E\exp[-\beta_c\sum_{e:e\cap C\ne\varnothing}\sigma_{e^-}\sigma_{e^+}]\), each incident edge counted once. Then the old unnormalized component weight is \(W_{ab}(C)a_C^2\), of total mass \(G(a,b)\). This defines \(a_C\) as a finite spin reweighting, not an infinite partition quotient.

Let \(\mathsf I=P^{0\infty,\varnothing}\) be Panis's current IIC, with one sourced IIC current and an independent vacuum current. Let \(C_0^\infty\) be the complete positive-union component of \(0\) under this law. We use the following separately established AR conclusions:
\[
 \begin{split}
 &\mathcal Q_s\!\left(0\leftrightarrow_{\Lambda_L}y\right)
       \longrightarrow \mathsf I\!\left(0\leftrightarrow_{\Lambda_L}y\right)
       \quad(s\to\infty,\ L,y\hbox{ fixed}),\\
 &0\le\mathcal Q_s(0\leftrightarrow y)
       -\mathcal Q_s(0\leftrightarrow_{\Lambda_L}y)
       \le 2S_L(y)\le C/L
       \quad(L\ge2|y|_\infty+2),\\
 &\mathsf I(y\in C_0^\infty)=G(y),\qquad
   0\le K_s(y)/V_s\le1,\qquad K_s(y)/V_s\longrightarrow1
       \quad(y\hbox{ fixed}).
 \end{split}
 \tag{GM4}
\]
Here \(\Lambda_L=[-L,L]^3\cap\mathbb Z^3\); an internal connection uses edges with both endpoints in that cube. In GM4, \(S_L(y)\) is AR's sum \(\sum_{j=1}^6G(0,\theta_{j,L}y)\), with reflections in the six external coordinate planes at \(\pm(L+1)\). The local convergence uses Panis's Theorem 3.1 at a fixed window; AR supplies the nonlocal return control. The root event at \(y=0\) is certain and its return error is zero. CT4's Gaussian Fourier argument also gives
\[
 0\le (G*w_R)(y)\le\lambda_R
 \tag{GM5}
\]
for every \(R>0\) and \(y\). Its Fourier-positivity argument itself has this range, although CT's additional power comparisons are stated for \(R\ge1\). No large-scale susceptibility exponent or Binder-collapse assumption is used below.

## 2. The old polarized identity in the original relative-root law

For any fixed physical marks \(a,b,i,j\), the old source-polarized identity gives
\[
 P^{ab,\varnothing}(i,j\in C_a)
  +E^{ab,\varnothing}B_{C_a}(i,j)^2
  =\frac{G(i,j)}{G(a,b)}
       \left[G(a,i)G(b,j)+G(a,j)G(b,i)\right].
 \tag{GM6}
\]
There is no distinctness restriction. Here is an explicit way to obtain exactly that scope from the sources actually used. CT14, multiplied by \(V(c)\), states
\[
 \sum_C W_c(C)a_C^2
       [\mathbf1_{\{i,j\in C\}}+B_C(i,j)^2]
       =2(G*c)(i)G(i,j)(G*c)(j).
\]
For \(a\ne b\), substitute \(c=u\delta_a+v\delta_b\) with \(u,v\ge0\) and compare the coefficient of \(uv\). The left coefficient is twice the unnormalized physical \((a,b)\) component law, whose mass is \(G(a,b)>0\). This gives GM6. For \(a=b\), substitute \(c=\delta_a\) instead; the two displayed terms on the right coincide. Coincidences of \(i,j\) with each other or the sources remain in CT14. In particular, \(B_C(i,i)=\mathbf1_{\{i\in C\}}\), and diagonal factors of two are correct. The coefficient comparison takes place in finite polynomials; it uses no differentiation of an infinite source series. The finite-graph derivation and the fixed-source CT bounded-descendant passage give the same identity.

This is RP6 specialized to a single endpoint source. Its upper bound after dropping the nonnegative square is the older ADC Proposition A.3, (A.11), already used in this unit's growing-window pair-source IIC manuscript, §4. Neither result is new here. RP's one-output posterior formula, initial root-pair reweighting, and common Gaussian likelihood denominator are not used.

Set \(i=a+y,\ j=a+z\), multiply GM6 by the original \(\pi_s(a,b)\), and sum. Translation invariance and the definitions in GM2 give the exact identity
\[
 \begin{split}
 p_s(y,z)+D_s(y,z)
 &=G(y-z)\left[G(y)\frac{K_s(z)}{V_s}
                     +G(z)\frac{K_s(y)}{V_s}\right],\\
 p_s(y,z)&=\mathcal Q_s(y,z\in C_0),\\
 D_s(y,z)&=\sum_{a,b}\pi_s(a,b)
           E^{ab,\varnothing}B_{C_a}(a+y,a+z)^2\ge0 .
 \end{split}
 \tag{GM7}
\]
The observer in this last line follows the physical root. This is a literal summation of the fixed-mark identity, not a substitution of a random observer into a deterministic-observer small-budget theorem. The full original source normalizer \(V_s\) remains present. Every summand is bounded, and the original endpoint weights sum to one, so all sums are legitimate. The zero-length path and repeated physical sources have not been removed.

## 3. Complete two-hit events and their IIC limit

For \(L\) containing \(y,z\), let \(p_{s,L}(y,z)\) be the probability of both internal connections from the root in \(\Lambda_L\). The difference from \(p_s\) is bounded by the sum of the two return events:
\[
 0\le p_s(y,z)-p_{s,L}(y,z)
 \le 2S_L(y)+2S_L(z)\le C/L
 \quad(L\ge2\max(|y|_\infty,|z|_\infty)+2).
 \tag{GM8}
\]
The internal joint event is local. Thus Panis/AR convergence at fixed \(L\) gives its IIC probability as \(s\to\infty\). As \(L\to\infty\), these joint internal events increase to \(\{y,z\in C_0^\infty\}\): any two finite witnessing paths lie together in a finite box. Taking the two limits in this order in GM8 proves
\[
 p_s(y,z)\longrightarrow p_\infty(y,z)
 :=\mathsf I(y,z\in C_0^\infty).
 \tag{GM9}
\]
No growing-window local theorem is used. In fact a one-sided local argument suffices for the upper bound below; GM8 pays the stronger complete-event convergence and makes the defect's limit literal.

Combining GM7, GM4 and GM9 yields
\[
 \boxed{\quad
 p_\infty(y,z)\le
 K_0(y,z):=\min\{G(y),G(z),\,G(y-z)[G(y)+G(z)]\},
 \quad}
 \tag{GM10}
\]
and the exact nonnegative defect limit
\[
 D_s(y,z)\longrightarrow
 D_\infty(y,z):=G(y-z)[G(y)+G(z)]-p_\infty(y,z)\ge0 .
 \tag{GM11}
\]
The two one-point terms in GM10 follow simply by event inclusion and AR17. For \(y=z\), \(p_\infty(y,y)=G(y)\) and \(D_\infty(y,y)=G(y)\). For \(y=0\), \(p_\infty(0,z)=G(z)\) and \(D_\infty(0,z)=G(z)^2\), consistent with deleting the physical root at every finite \(s\).

GM11 does **not** identify \(D_\infty(y,z)\) with \(E_{\mathsf I}B_{C_0^\infty}(y,z)^2\). A fixed-width component is finite; the IIC root component is infinite. A covariance on the random infinite complement is a further nonlocal functional. Neither local current convergence nor GM8 for two specified connection events passes that functional. The square was retained as its explicitly defined prelimit expectation and no infinite-component partition quotient is formed.

## 4. Complete Gaussian root mass

For a nonnegative deterministic \(f\in\ell^1(\mathbb Z^3)\), write
\[
 M_f=\sum_y f_y\mathbf1_{\{y\in C_0^\infty\}},\qquad
 \mu_f=\sum_y f_yG(y).
\]
Then \(0\le M_f\le\|f\|_1\). Monotone convergence and GM10 give
\[
 EM_f=\mu_f,\qquad
 EM_f^2\le
 \sum_{y,z}f_yf_zK_0(y,z)
 \le 2\sum_y f_yG(y)(G*f)(y).
 \tag{GM12}
\]
This is a deterministic observer of the IIC rooted at zero. It is not a bound for an observer later chosen from its sampled component. Applied to \(f=w_R\), GM5 proves the all-real statement
\[
 \boxed{\quad
 EM_R=\lambda_R,\qquad
 \lambda_R^2\le EM_R^2\le2\lambda_R^2,
 \quad M_R=\sum_yw_R(y)\mathbf1_{\{y\in C_0^\infty\}}.
 \quad}
 \tag{GM13}
\]
The lower bound is Jensen. For \(0<\theta<1\) and \(A>0\), Paley--Zygmund and Markov therefore yield
\[
 \mathsf I(M_R\ge\theta\lambda_R)\ge(1-\theta)^2/2,\qquad
 \mathsf I(M_R\ge A\lambda_R)\le\min(1,2/A^2).
 \tag{GM14}
\]
For the first assertion one may first use the strict event \(M_R>\theta\lambda_R\); the displayed weak event only enlarges it. These estimates concern mass at its own susceptibility normalization. They neither determine that normalization's power nor imply a field-law scaling limit.

There is also a quantitative spatial tail for this weighted mass, different from escape of the entire infinite component. Let \(T_{R,L}=\sum_{|y|_\infty>LR}w_R(y)\mathbf1_{\{y\in C_0^\infty\}}\), \(R>0,L\ge0\). Pointwise \(w_R\mathbf1_{\{|y|_\infty>LR\}}\le e^{-L^2/4}w_{\sqrt2R}\). The inherited spectral comparison GW4 gives \(\lambda_{\sqrt2R}\le2\sqrt2\lambda_R\) at every real \(R>0\). Applying GM13 at \(\sqrt2R\) therefore proves
\[
 ET_{R,L}\le2\sqrt2 e^{-L^2/4}\lambda_R,\qquad
 ET_{R,L}^2\le16e^{-L^2/2}\lambda_R^2 .
 \tag{GM15}
\]
This does not say the infinite IIC component stays in a bounded box.

## 5. Two independent IICs: an explicit remaining diagram

Here, and only here, take a product experiment: independent copies \(C_0^\infty,C_x^\infty\), the second translated to root \(x\). They have separate sourced and vacuum currents. There is no shared vacuum, common posterior output, or four-source conditioning. For \(f\ge0\) summable, put
\[
 J_f(x)=\sum_y f_y\mathbf1_{\{y\in C_0^\infty\cap C_x^\infty\}},\qquad
 H_f(x)=\sum_y f_yG(y)G(y-x),\qquad
 K_x(y,z)=K_0(y-x,z-x).
\]
Independence of the two entire experiments, not of hits within one component, gives
\[
 EJ_f(x)=H_f(x),\qquad
 EJ_f(x)^2
 =\sum_{y,z}f_yf_zp_\infty(y,z)p_\infty(y-x,z-x)
 \le\mathscr D_f(x):=\sum_{y,z}f_yf_zK_0(y,z)K_x(y,z).
 \tag{GM16}
\]
Both sums are finite, since \(K_0,K_x\le1\). If \(f\not\equiv0\), then \(H_f(x)>0\) in this connected positive-coupling model, and \(\mathscr D_f(x)>0\). Consequently
\[
 \mathsf P(J_f(x)\ge\theta H_f(x))
 \ge(1-\theta)^2\,\frac{H_f(x)^2}{\mathscr D_f(x)}
 \quad(0<\theta<1).
 \tag{GM17}
\]
A uniform upper bound on \(\mathscr D_{w_R}(x)/H_{w_R}(x)^2\) for a prescribed separated-root family would pay this particular product-IIC overlap interface. GM13 alone is not such a bound: it controls each component's mass, whereas GM16 retains the common spatial overlap and the two-hit correlations. No uniform bound for this ratio on \(|x|\asymp R\) is established here. Even payment of that product-IIC diagram would need another justified transfer to any original finite-source or native capture experiment.

## 6. Limit order, ancestry and scope

The finite source identity is first interpreted in finite free boxes, with all physical source collisions retained. At fixed marked pair, the existing complete-component and bounded-descendant passage supplies its infinite free version. At each fixed Gaussian width \(s\), endpoints are summed with their full original coefficients; \(\sum_{a,b}w_s(a)w_s(b)<\infty\) bounds the endpoint truncation error, while \(V_s>0\). This is not a claim of translation-invariant Fourier bounds in finite free boxes.

Only then, for fixed \(L,y,z\), \(s\to\infty\) gives the local IIC event. GM8 permits \(L\to\infty\) afterwards. The test width \(R\) in GM13 is fixed until the IIC law and all fixed-site probabilities have been obtained. Summation over its full Gaussian observer uses Tonelli; the bounded majorant \(M_R\le\sum_yw_R(y)\) also justifies finite observer exhaustion. GM13 and GM15 hold for every real \(R>0\), using GW4's spectral dilation comparison. Any passage along the original SQ family is a restriction of these assertions and selects no new subsequence.

The old finite two-hit mechanism is explicitly due to ADC A.3 and is already present in the earlier unit manuscript. RP6 supplies the exact polarized square identity and CT14 its needed infinite fixed-source interpretation. AR, written by this author and reviewed separately, supplies the new-to-this-chain three-dimensional complete-event passage. The present mathematical application is the literal IIC second-moment/defect/observer consequence and its product-IIC overlap interface. This bounded source comparison is not a claim of exhaustive literature novelty.

RP4--5 remain outside the conclusion: their two auxiliary components feed one actual output, with a joint likelihood denominator and signed score kernel. Independence introduced in §5 cannot factor that denominator. Proper four-source \(Q\), target-conditioned occupations, source-root-adapted posterior observers, and completed native histories retain their own laws. No assertion in this note pays their dynamic amplitude.

The proof is analytic. No numerical current enumeration, mathematical checker, simulation, or received helper was run. Exact source copies, actual reading ranges (including the repaired truncated RP-review display), primary returns, and contribution history are recorded separately. The original three-dimensional non-Gaussian conformal-limit problem remains open.
