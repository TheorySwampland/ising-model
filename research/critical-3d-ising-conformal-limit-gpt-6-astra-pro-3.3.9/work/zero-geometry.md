# FK phase and zero localization

Ising 3.3.9, batch 04. Research date: 2026-10-09, Asia/Shanghai. Read-only repository checkpoint: `3a3508a4335e81173eb42b3517cce6b2e4fddad2`. The [complete problem](../input/problem.md) remains the target. This note concerns actual positive sources on finite free critical cubes, with exact finite-graph calibrations used only to test proposed general implications.

## 1. Result and disposition

The new finite interface is a projection onto a selected collection of **ordinary physical FK clusters**. If the discarded clusters carry an expected fraction \(r\) of the source variance, the normalized characteristic function differs from the retained-cluster cosine product by at most \(t^2r/2\). Its fourth moment differs from the retained observable's fourth moment by at most the already proved stop-loss modulus \(\Psi(r)\). Combining this with the physical-radius boundary estimate produces an explicit same-box certificate, (ZG9) below.

A second estimate gives a necessary geometric condition for a bounded normalized zero: it forces a positive probability of a physical cluster whose source mass is comparable with the source standard deviation. The converse cannot be inferred from that probability alone. The actual Curie–Weiss compensation family already published by equal-status Ising 3.3.7 has a largest normalized FK mass tending to an absolute Gaussian while all normalized Lee–Yang zeros escape. That exact overlap was found before claiming the independently rediscovered family as new. Section 5 records its adoption and a simpler primary-source reconstruction.

No scale-uniform negative retained-cluster cosine transform, strict retained fourth-moment gap, or corresponding positive non-Gaussian amplitude is obtained for the prescribed growing cubic source. The finite projection is an accessible geometric interface, not a solution of this missing estimate.

## 2. Retaining physical clusters costs only their discarded variance

Let \(H\) be a finite graph with zero field, free boundary and finite pair couplings \(J_e\ge0\). Fix \(w_x\ge0\), not identically zero, and put
\[
 M=\sum_xw_x\sigma_x,\qquad V=EM^2,\qquad X=M/\sqrt V.
 \tag{ZG1}
\]
Let \(\phi\) be its ordinary Edwards–Sokal FK law, with \(p_e=1-e^{-2J_e}\). For each physical cluster define
\[
 a_C=\frac1{\sqrt V}\sum_{x\in C}w_x,
 \qquad Q=\sum_Ca_C^2,\qquad A=\max_Ca_C.
 \tag{ZG2}
\]
Given the physical edges, the signs \(\epsilon_C\) are independent fair signs and
\[
 X=\sum_Ca_C\epsilon_C,\qquad E_\phi Q=1,
 \qquad \varphi_X(t)=E_\phi\prod_C\cos(t a_C).
 \tag{ZG3}
\]
These statements follow directly by expanding an edge weight as
\(e^{J_e\sigma_x\sigma_y}=e^{-J_e}[1+(e^{2J_e}-1)\mathbf1_{\{\sigma_x=\sigma_y\}}]\).
There is no real-field tilt in (ZG3).

Choose a collection \(\mathcal R(\omega)\) of physical clusters, measurably from the FK edge configuration alone. For example, retain the largest \(k\) source masses, resolving ties by a deterministic vertex order. The selection must not depend on the cluster colors. Set
\[
 Z=\sum_{C\in\mathcal R}a_C\epsilon_C,\qquad
 r=E_\phi\sum_{C\notin\mathcal R}a_C^2=1-EZ^2.
 \tag{ZG4}
\]
Conditioning on the edges and the retained signs gives
\[
 E[X\mid\omega,(\epsilon_C)_{C\in\mathcal R}]=Z,
 \quad E[X\mid Z]=Z,
 \quad E(X-Z)^2=r.
 \tag{ZG5}
\]
In particular \(0\le r\le1\); if a positive-mass cluster is always retained, then \(r<1\).

**Projection estimate.** For every real \(t\), every \(z\in\mathbb C\), and \(u=\operatorname{Re}z\),
\[
 \boxed{
 \left|\varphi_X(t)-E_\phi\prod_{C\in\mathcal R}\cos(t a_C)\right|
 \le \frac{t^2r}{2},
 }
 \tag{ZG6}
\]
\[
 \boxed{
 |Ee^{zX}-Ee^{zZ}|\le |z|\sqrt r\,e^{u^2}.
 }
 \tag{ZG7}
\]
Indeed the linear term in the second-order expansion of \(e^{it(X-Z)}\) has conditional mean zero by (ZG5), and \(|e^{iv}-1-iv|\le v^2/2\). This proves (ZG6). Conditional Jensen and the original positive-source Ising bound give \(Ee^{sZ}\le Ee^{sX}\le e^{s^2/2}\) for all real \(s\). Apply Cauchy–Schwarz to
\[
 e^{zX}-e^{zZ}
 =z(X-Z)\int_0^1 e^{z[(1-v)Z+vX]}\,dv
\]
and use Hölder to bound the squared exponential factor by \(e^{2u^2}\). This proves (ZG7).

The same martingale admits the fourth-moment estimate
\[
 \boxed{0\le EX^4-EZ^4\le\Psi(r),\qquad
 \Psi(r)=12r[1+\log(2/r)],\quad\Psi(0)=0.}
 \tag{ZG8}
\]
This is an application of the stop-loss argument already proved in [boundary-scale.md](boundary-scale.md), BS23f–BS23j. The only hypotheses used in those displays are a bounded symmetric martingale pair, second-moment difference \(r\), and the Gaussian exponential envelope for the larger variable. They all hold in (ZG5). Explicitly, \(c(x)=E(X-x)_+-E(Z-x)_+\) is nonnegative and even, has integral \(r/2\), and obeys \(c(x)\le x^{-1}e^{-x^2/2}\) for \(x>0\). Hence
\(EX^4-EZ^4\le6B^2r+24e^{-B^2/2}\); take \(B^2=2\log(2/r)\). This also covers \(r=1\); \(r=0\) is immediate from (ZG5).

No Lee–Yang property is asserted for the retained observable \(Z\). It need not be the magnetization of any Ising model. Its cosine transform and its moments are auxiliary quantities evaluated under the actual zero-field FK law. In particular, no ordered real-MGF inequality is differentiated to obtain a response inequality.

### Same-box certificate for the original critical source

Use the notation of [boundary-scale.md](boundary-scale.md): \(w_N(x)=f(x/N)\) for one fixed nonzero nonnegative compact smooth \(f\); \(V_N\) is the original infinite free-state variance; \(v_{N,R}\) is the variance of the same full source in the actual finite free cube \(\Lambda_R\) at \(\beta_c\). Put
\(\delta_{N,R}=(V_N-v_{N,R})/V_N\le C_fN/R\).
Apply (ZG1)–(ZG8) **inside that finite cube**, normalizing its cluster masses by \(\sqrt{v_{N,R}}\). Write \(r_{N,R}\) and \(Z_{N,R}\) for the retained-cluster error and observable.

The established scalar boundary estimate and (ZG6) give the sufficient condition
\[
 \boxed{
 E_{\phi_{N,R}}\prod_{C\in\mathcal R}\cos(t a_C)
       +t^2\left(\delta_{N,R}+\frac{r_{N,R}}2\right)<0
 \quad\Longrightarrow\quad K_N\ge\frac{12}{t^4}.
 }
 \tag{ZG9}
\]
Here \(t>0\), \(K_N=3-E(M_N/\sqrt{V_N})^4\), and the final implication uses the already established Lee–Yang zero sum rule for the original source. The strict sign gives an actual zero below \(t\).

Likewise (ZG8) and BS23l give
\[
 \boxed{
 K_N\ge
 \big[3-EZ_{N,R}^4-\Psi(r_{N,R})-\Psi(\delta_{N,R})\big]_+.
 }
 \tag{ZG10}
\]
For the single largest physical cluster these become a cosine-transform input \(E\cos(tA)\), a fourth-moment input \(EA^4\), and the explicit variance cost
\[
 r=1-EA^2.
 \tag{ZG11}
\]
Keeping several clusters accommodates, for example, a limiting two-cluster law whose characteristic function never becomes negative.

The error \(\delta_{N,R}\) now has independent physical-radius control. The quantities \(r_{N,R}\) and the retained-cluster distribution still require original cubic geometry. A lower bound on the probability that \(A\) exceeds a constant does not bound \(r\) from above or place the retained cosine transform below zero.

## 3. A bounded zero forces macroscopic physical source mass

Fix \(0<\alpha<\pi/2\), and define
\[
 c_\alpha=\frac{-\log\cos\alpha}{\alpha^2}.
\]
The elementary function \(-\log\cos u/u^2\) is increasing on \((0,\pi/2)\). For a direct check, the numerator of its derivative has the sign of \(u\tan u+2\log\cos u\); the derivative of this last expression is \(u\sec^2u-\tan u\), itself nonnegative because its derivative is \(2u\sec^2u\tan u\ge0\) and its value at zero is zero. Consequently
\[
 \cos u\ge e^{-c_\alpha u^2}\qquad(|u|\le\alpha).
\]
On \(\{|t|A\le\alpha\}\), every cluster factor in (ZG3) is positive and
\(\prod_C\cos(t a_C)\ge e^{-c_\alpha t^2Q}\). On the complement the product is at least \(-1\). Jensen's inequality, using \(E Q=1\), therefore proves
\[
 \boxed{
 \varphi_X(t)\ge e^{-c_\alpha t^2}
              -2\phi(A>\alpha/|t|),\qquad t\ne0.
 }
 \tag{ZG12}
\]
The factor two pays both the potentially negative product and the removed positive exponential on the exceptional event.

If \(\varphi_X(t)\le-b\) with \(b\ge0\), then
\[
 \phi(A>\alpha/|t|)\ge\frac{e^{-c_\alpha t^2}+b}{2}.
 \tag{ZG13}
\]
In particular, a normalized zero at some \(0<t\le T\) forces
\[
 \boxed{
 \phi(A>\alpha/T)\ge\frac12e^{-c_\alpha T^2}.
 }
 \tag{ZG14}
\]
For \(\alpha=\pi/3\), the right side is \(\tfrac12\exp[-(9\log2/\pi^2)T^2]\). This is a necessary cluster-mass input for zero localization. It does not assert the converse. Section 5 gives an actual finite ferromagnetic family in which every fixed positive threshold for \(A\) has a nonzero limiting exceedance probability while the normalized zeros escape.

## 4. A geometric phase-band input that is sufficient

One can evaluate (ZG9) with less information than the full cluster-mass law if the positive and negative cosine contributions can be separately controlled. The following finite criterion keeps that payment explicit.

Fix \(t>0\), \(0<\alpha<\pi/2\), \(0<\varepsilon<\pi/2\), \(q,q_0\ge0\), and \(b_0\in[0,\pi/2]\). In the actual FK law let \(G\) be the event that there is one cluster \(C_*\) such that
\[
 t a_{C_*}\in[\pi/2+\varepsilon,3\pi/2-\varepsilon],\qquad
 t a_C\le\alpha\ (C\ne C_*),\qquad
 \sum_{C\ne C_*}a_C^2\le q.
 \tag{ZG15}
\]
This cluster is unique by the phase inequalities. Let \(S\) be the disjoint event
\[
 tA\le\pi/2,\qquad Q\ge q_0,\qquad tA\ge b_0,
 \tag{ZG16}
\]
and let \(B\) be the complement of \(G\cup S\). Write \(p_G,p_S,p_B\) for their probabilities. On \(G\),
\[
 \prod_C\cos(t a_C)
 \le-\sin\varepsilon\,e^{-c_\alpha t^2q}.
\]
On \(S\), all factors are nonnegative; \(\cos u\le e^{-u^2/2}\) on \([0,\pi/2]\), so their product is at most both \(e^{-t^2q_0/2}\) and \(\cos b_0\). On \(B\) use the upper bound one. Thus
\[
 \boxed{
 \varphi_X(t)\le
 -p_G\sin\varepsilon\,e^{-c_\alpha t^2q}
 +p_S\min\{e^{-t^2q_0/2},\cos b_0\}+p_B.
 }
 \tag{ZG17}
\]
A uniform positive difference between the negative term's magnitude and the other two terms is a sufficient negative-characteristic margin. This is a condition on the original zero-field cluster law; no field-tilted or frozen substitute law occurs. The criterion also shows why a bare lower bound for \(p_G\), without a payment for \(S\) and \(B\), is insufficient for this argument.

No estimate proving the required difference positive at the variance field in growing critical cubes was obtained. In particular, the uniform upper tail for \(A\) in [magnetic-cluster.md](magnetic-cluster.md) is not the required lower or phase-band estimate.

## 5. Adopted Gaussian compensation and an independent source reconstruction

### Exact overlap and adopted scope

Equal-status Ising 3.3.7 has already proved the relevant actual finite-model counterexample in:

- [mean-field-cancellation.md](https://github.com/TheorySwampland/ising-model/blob/3a3508a4335e81173eb42b3517cce6b2e4fddad2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/mean-field-cancellation.md), blob `e31e8b8ca5eae064d11e44ce64a80f9ff09e2184`;
- [cluster-stein.md](https://github.com/TheorySwampland/ising-model/blob/3a3508a4335e81173eb42b3517cce6b2e4fddad2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/cluster-stein.md), blob `7719d98be73535d7c7c001197adbba883947cdf3`.

Both complete texts were read. The family and finite Gaussian/FK compensation are adopted and credited, not claimed as a new mechanism of this unit. The independent rediscovery was stopped on finding the exact same window. The alternative derivation below verifies the finite asymptotic conclusion and its implication for complex zeros. The peer's zero-bias endpoint comparison, heat-bath construction and infinite-volume FK completion are not premises here.

Use a complete graph with
\[
 J_{ij}=\frac{1-\epsilon_n}{n},\qquad
 \epsilon_n\downarrow0,\qquad
 n\epsilon_n^2\longrightarrow\infty,
 \qquad n\epsilon_n^3\longrightarrow0.
 \tag{ZG18}
\]
The peer chooses \(\epsilon_n=n^{-\gamma}\), \(1/3<\gamma<1/2\), and additionally computes the leading normalized fourth deficit. The argument here needs only the three displayed limits; using this larger class does not change the obstruction mechanism. Every pair coupling is finite and strictly positive for all sufficiently large \(n\). These graphs have growing degree and are not the target cubic lattice.

### Gaussian entire functions by a scaled Hubbard integral

Put \(\beta_n=1-\epsilon_n\), \(s_n=\sqrt{n/\epsilon_n}\), \(M_n=\sum_i\sigma_i\), and \(\widetilde X_n=M_n/s_n\). Relative to independent fair spins, the actual spin weight is \(\exp(\beta_n M_n^2/(2n))\), up to a constant. The Gaussian integral gives the unnormalized source function
\[
 H_n(z)=\frac1{\sqrt{2\pi}}\int_{\mathbb R}e^{-u^2/2}
 \cosh\!\left(\sqrt{\frac{\beta_n}{n}}u+rac z{s_n}\right)^n du.
\]
Set \(v=\sqrt{\epsilon_n}u\). Then
\[
 \sqrt{\epsilon_n}H_n(z)
 =\frac1{\sqrt{2\pi}}\int_{\mathbb R}
 e^{-v^2/(2\epsilon_n)}
 \cosh\!\left(\frac{\sqrt{\beta_n}v+z\epsilon_n}
                    {\sqrt{n\epsilon_n}}\right)^n dv.
 \tag{ZG19}
\]
For fixed \(v,z\), the quadratic part of the exponent is exactly
\[
 -\frac{v^2}{2}+z\sqrt{\beta_n}v+\frac{z^2\epsilon_n}{2},
\]
and the quartic remainder tends to zero because \(n\epsilon_n^2\to\infty\). For \(|\operatorname{Re}z|\le T\), the elementary inequalities \(|\cosh(x+iy)|\le\cosh x\) and \(\log\cosh x\le x^2/2\) bound the integrand by
\(\exp[-v^2/2+T|v|+T^2/2]\).
This is integrable and independent of large \(n\). Dominated convergence, locally uniformly in complex \(z\), yields
\[
 \sqrt{\epsilon_n}H_n(z)\longrightarrow e^{z^2/2},
 \qquad E e^{z\widetilde X_n}=H_n(z)/H_n(0)
        \longrightarrow e^{z^2/2}.
 \tag{ZG20}
\]
Cauchy's formula passes every fixed derivative. In particular \(V_n/s_n^2\to1\), and for \(X_n=M_n/\sqrt{V_n}\) the same locally uniform entire limit holds. Thus \(X_n\) Gaussianizes, all fixed moments converge, \(K_n\to0\), and every normalized zero escapes every fixed disk. The final assertion follows by uniform convergence on a disk and the positive minimum modulus of \(e^{z^2/2}\) there.

This gives the complex consequence directly. It is not an adoption of the questioned general coupling monotonicity of higher Ursell functions.

### Physical FK mass from a simpler primary random-graph theorem

Given \(M_n=m\), the two spin classes carry independent Erdős–Rényi graphs with
\[
 p_n=1-e^{-2\beta_n/n},\qquad N_\pm=(n\pm m)/2.
\]
Fix \(0<a<b<\infty\), and restrict temporarily to
\(a\sqrt{V_n}\le |m|\le b\sqrt{V_n}\).
For the majority class \(N=(n+|m|)/2\), set \(\eta=Np_n-1\). Uniformly over these feasible magnetizations,
\[
 \eta=|m|/n-\epsilon_n-\epsilon_n|m|/n+O(n^{-1})
       \sim |m|/n,
 \quad \eta\to0,
 \quad N\eta^3\asymp(n\epsilon_n^3)^{-1/2}\to\infty,
 \quad 2\eta N\sim |m|.
 \tag{ZG21}
\]
The ratio \(\epsilon_n/(|m|/n)\) tends to zero precisely because \(n\epsilon_n^3\to0\).

Bollobás–Riordan, [arXiv:1207.6209v1](https://arxiv.org/pdf/1207.6209), Theorem 1, states that for \(p=(1+\eta)/N\), \(\eta\to0\) and \(N\eta^3\to\infty\), the largest ER component has size \((2+o_{\mathbb P}(1))\eta N\). Its complete eight-page proof was read, including the branching-process comparison, large-component concentration and sprinkling. This supplies the only random-graph asymptotic theorem used in this reconstruction. It avoids the stronger young-giant contiguity theorem used in the peer proof; no moment statement is inferred from a high-probability theorem.

Uniformity in the stated magnetization band follows by contradiction: a sequence of feasible \(m\)'s with nonvanishing conditional error would still satisfy every deterministic hypothesis in (ZG21). Write \(L_n^+\) for that majority component. The Gaussian limit, first with fixed \(a,b\), then \(a\downarrow0\), \(b\uparrow\infty\), gives
\[
 L_n^+/\sqrt{V_n}-|X_n|\longrightarrow0
 \quad\hbox{in probability}.
 \tag{ZG22}
\]

The rest of the peer's argument is particularly useful and is adopted with its proof. Conditional Jensen gives \(E Q_n^k\le E X_n^{2k}\le(2k-1)!!\). Since \((L_n^+/\sqrt{V_n})^2\le Q_n\), these moment bounds upgrade (ZG22) to every fixed moment distance. Hence \(E(L_n^+)^2/V_n\to1\). The nonnegative remainder
\[
 Q_n-(L_n^+)^2/V_n
\]
has expectation tending to zero because \(E Q_n=1\); the higher moment bounds upgrade this to every fixed \(L^r\). The squared and fourth masses of every other cluster therefore vanish in the required mean. In particular, for the largest physical cluster \(A_n\),
\[
 \boxed{
 A_n-|X_n|\to0,\quad Q_n-X_n^2\to0,
 \quad \sum_Ca_C^4-X_n^4\to0
 \quad\text{in every fixed moment distance}.
 }
 \tag{ZG23}
\]
It follows that
\[
 A_n\Rightarrow |Z_0|,\quad r_n=1-EA_n^2\to0,
 \quad E\sum_Ca_C^4\to3,\quad\operatorname{Var}Q_n\to2,
 \quad Z_0\sim N(0,1).
 \tag{ZG24}
\]
No minority-graph estimate is needed: exact source variance and uniform integrability pay for all discarded clusters at once.

The projection criterion is correctly silent here. Although retaining the largest cluster loses asymptotically no variance,
\[
 E\cos(tA_n)\longrightarrow E\cos(t|Z_0|)=e^{-t^2/2}>0,
 \qquad EA_n^4\to3.
\]
Every fixed positive threshold for \(A_n\) has a strictly positive limiting exceedance probability. Thus that lower probability, even combined with \(r_n\to0\), does not force a non-Gaussian limit across finite ferromagnets. A shape or compensation estimate specific to the original cubic model remains essential.

## 6. Simple bounded zeros can have vanishing negative depth

There is a separate, exact connected-lattice calibration for the distinction between zero localization and a negative characteristic margin. Consider a nearest-neighbor path \(0,1,\ldots,\ell\) embedded in \(\mathbb Z^3\), with free boundary and the same fixed \(J>0\) on every edge. One may take \(J=\beta_c\), but the path graph is still not a three-dimensional free cube. Source only its endpoints:
\[
 M_\ell=\sigma_0+\sigma_\ell,
 \qquad c_\ell=(\tanh J)^\ell\in(0,1).
\]
The bond variables \(\sigma_{j-1}\sigma_j\) are independent with mean \(\tanh J\). Thus the two endpoint spins have correlation \(c=c_\ell\),
\[
 V=2(1+c),\qquad
 \varphi_\ell(t)=\frac{1-c}{2}
                  +\frac{1+c}{2}\cos\frac{2t}{\sqrt V}.
 \tag{ZG25}
\]
Equivalently, the FK endpoints are connected with probability \(c\), and
\(\varphi_\ell(t)=c\cos(2t/\sqrt V)+(1-c)\cos^2(t/\sqrt V)\).
Directly,
\[
 \boxed{
 y_{1,\ell}=\sqrt{2(1+c)}\arctan(c^{-1/2})\longrightarrow\pi/\sqrt2,
 \quad K_\ell=\frac{1+3c}{1+c}\longrightarrow1,
 \quad\inf_{t\in\mathbb R}\varphi_\ell(t)=-c\longrightarrow0.
 }
 \tag{ZG26}
\]
Every finite zero is simple. At the first normalized zero,
\[
 |\varphi_\ell'(y_{1,\ell})|=\sqrt{\frac{2c}{1+c}},
 \qquad y_{2,\ell}-y_{1,\ell}
      =2\sqrt{2(1+c)}\arctan\sqrt c.
 \tag{ZG27}
\]
The first pair of positive zeros approaches a double zero of the limiting function \(\cos^2(t/\sqrt2)\). Therefore connectedness, fixed positive nearest-neighbor couplings, finite-source zero simplicity, and a bounded normalized first zero do not imply a uniform negative depth across growing graphs.

Zeros in the source weights are not essential to this calibration. Give each interior site the positive weight \(\ell^{-2}\). The added raw source is bounded by \(\ell^{-1}\), so variance, fourth moment and normalized entire functions converge to the same limits on every compact set. Rouché's theorem near \(\pi/\sqrt2\), together with the zero-free smaller disks of the limit and the ordinary positive-source Lee–Yang property, gives the same first-zero limit. On every fixed real compact interval the negative depth tends to zero. This is still not a fixed smooth cubic source, and makes no assertion about such a family.

The simplicity statement for actual connected finite sources is already stronger in the baseline [local-lee-yang-response.md](https://github.com/TheorySwampland/ising-model/blob/3a3508a4335e81173eb42b3517cce6b2e4fddad2/research/critical-3d-ising-conformal-limit/work/local-lee-yang-response.md), blob `bc0b49c9bae37464bab9ce40a2b45bfe0979f885`. That complete proof was read and its edge algebra checked. Its positive slope and spacing constants depend on a walk visiting the source support and can deteriorate with that support. The calibration above tests exactly this missing uniformity; it does not claim a new simplicity theorem.

## 7. Source audit and next usable estimate

The thermodynamic first-zero theorem of Jiang–Newman, [arXiv:2210.03602v2](https://arxiv.org/pdf/2210.03602), was checked at its actual homogeneous-field model and the proof of Proposition 2, equations (25)–(32). The bound
\[
 |\kappa_{2k}(M_\Lambda)|
 \le\frac{4|\Lambda|(2k)!}{k}\,\alpha_1(\Lambda)^{-2k}
\]
gives at \(k=1\) only \(\alpha_1\le\sqrt{8|\Lambda|/V_\Lambda}\). Its variance-normalized upper bound grows as \(\sqrt{|\Lambda|}\). This was already identified in this unit's [source-audit.md](source-audit.md); the reread added no new amplitude and the route was stopped. The full monotonicity argument, which uses a separately questioned general Ursell theorem, is not adopted here.

Hou–Jiang–Newman, [arXiv:2208.00917v1](https://arxiv.org/pdf/2208.00917), Proposition 1, states connected-graph simplicity for uniform fields and refers the proof to Nishimori–Griffiths, *Structure and motion of the Lee–Yang zeros*, J. Math. Phys. 24 (1983), 2637–2647, DOI `10.1063/1.525638`. The DOI and publisher retrieval returned errors; the author's bibliography confirmed the locator but did not supply the full text. This is a new bounded source attempt, not a reopened Newman/Shlosman search. No unverified weighted-source extension of that cited theorem is used. The baseline's explicit finite-support proof and the exact path calculation supply the relevant statements here.

A useful next geometric input is now concrete: for some fixed retained-cluster rule and fixed normalized \(t\), obtain in the same growing finite free critical cubes either
\[
 \limsup_N\left[
 E\prod_{C\in\mathcal R}\cos(t a_C)+\tfrac12t^2r_{N,R}
 \right]<-t^2 C_f/L,
 \qquad R=\lceil LN\rceil,
\]
or the strict fourth-moment inequality in (ZG10). The necessary macroscopic mass in (ZG14), the phase-band payment in (ZG17), and the Gaussian compensation in (ZG24) identify different parts of that obligation. None is silently replaced by an unknown positive Binder constant.

No original-model positive amplitude is proved in this note. Even obtaining one would leave the fixed pure-power normalization, all-real-mesh field convergence, all Schwartz mixed moments, OS/clustering, separated smooth kernels and full Möbius covariance of the complete target to be proved.
