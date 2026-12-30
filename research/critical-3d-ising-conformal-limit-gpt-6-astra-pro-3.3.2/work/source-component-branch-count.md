# Induced branch counts in the original source component

Research batch 26, **Ising 3.3.2**, continuing the verified batch-25 publication 0114906b853b3c24112d5ec7b465352d0a11ee36. The original critical three-dimensional non-Gaussian conformal-limit proposition remains open.

The low-induced-branch activity theorem AI2 of unit 3.3.5 and this unit's weighted-clock source-mass theorem concern exactly the same ordered sourced-plus-vacuum component law. Their combination controls the lower tail of the total number of induced branch vertices at the original susceptibility scale, at every sufficiently large real Gaussian width. It also gives a Laplace bound, bounded fractional negative moments after adding one, and the sharp order of higher regularized negative moments. A singleton component has a quantitatively nonzero probability, which identifies the necessary regularization and the higher-moment obstruction.

These assertions count degrees in the graph induced by the complete component's vertex set. An edge in this induced graph may carry no current. The theorem gives no location of the counted vertices, no native-current capacity, and no surviving-pair fourth response.

## 1. Sources, laws and finite-graph inputs

The new external mathematical input is [accepted-interaction-response.md, AI2 and AI11–AI29](https://github.com/TheorySwampland/ising-model/blob/1ceed41df13de010e0050c2f52e16c7a84474de0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/accepted-interaction-response.md), Git blob a47a6371f109c67a4e20d37ed7e4e600166f5905. Root and the source auditor read the complete AI1–AI39 proof, including the actual-degree tree recursion, arbitrary-source averaging and accepted-subprobability qualifications. The finite low-branch budget is credited to that unit. Its earlier activity/IP inputs remain credited upstream results; this batch does not rerun the retained critical-temperature certificate or claim a new full review of its primary-source chain.

The other mathematical input is the published [weighted-clock proof, WC2, WC9 and §4](weighted-clock-source-mass.md), unchanged since batch 21. The source auditor first recorded the short finite connection for sources at most one in [the batch-26 peer intake](../input/batch26-335-intake.md). The present proof uses the scale-invariant normalization for arbitrary nonnegative sources and develops the Laplace, singleton and moment consequences. A separate [non-author review](review-source-component-branch-count.md) checks the complete argument.

Let H be any finite simple graph of maximum degree six. All its edges have the same finite coupling \(\beta>0\), with
\[
0<\tanh\beta\le q:=13/50.
\tag{BN1}
\]
There is no reflection-positivity or full-collar assumption on H. Let w be nonzero and nonnegative. Write
\[
F=G_Hw,\quad V=\sum_xw_xF_x,\quad W=\sum_xw_x,\quad
m=\max_xw_x,\quad
\mathsf S=\frac{V}{mW},\quad e_w=\frac{\sum_xw_x^2}{V}.
\tag{BN2}
\]
Here \(V,W,m,\mathsf S\) are strictly positive. In particular
\[
e_w\mathsf S=\frac{\sum_xw_x^2}{mW}\le1.
\tag{BN3}
\]
Both \(e_w\) and \(\mathsf S\) are invariant under multiplying w by a positive constant.

Choose ordered endpoints x,y with probabilities \(w_xw_yG_H(x,y)/V\), and then two independent full integer currents with boundaries \(x\triangle y,\varnothing\). Let K be the complete component of the marked x in their combined positive support. Denote its law by \(Q_{w,H}\). Equal endpoints remain present; their two currents are both sourceless. Every attached vacuum component is retained. This is WC2. It is also precisely AI's root law \(\nu(x)=w_xF_x/V\), followed by its partner law \(w_yG_H(x,y)/F_x\).

Use the following notation only in this note:
\[
b_H(K)=\#\{z\in K:\deg_{H[K]}z\ge3\},\qquad
M_w(K)=\sum_{z\in K}w_z,\qquad
\mathcal A_H=\{b_H(K)\le\varepsilon |K|\}.
\tag{BN4}
\]
Our \(b_H\) is AI2's induced branch-vertex count \(B_H\); it is not the edge-boundary variable also denoted \(b_H\) in AI6. It is unrelated to the normalized spin fourth deficit \(B_N\).

AI2 supplies constants \(\varepsilon,c_0,C_0>0\), fixed for the whole range BN1, such that
\[
E_Q[e^{c_0|K|};\mathcal A_H]\le C_0e_w.
\tag{BN5}
\]
We may decrease \(\varepsilon\), so assume \(0<\varepsilon<1\). In particular
\[
Q(\mathcal A_H)\le C e_w,\qquad
E_Q[|K|;\mathcal A_H]\le C e_w.
\tag{BN6}
\]
The second bound follows from \(u\le C_{c_0}e^{c_0u}\), not from a supposed bound on the total component mean.

The source-proportional clock theorem WC9 on the same finite graph says
\[
E_Q\exp\left[-t\,\frac{M_w}{m\mathsf S}\right]\le\frac1{1+t},
\qquad
Q\left(\frac{M_w}{m\mathsf S}\le a\right)\le a e^{1-a}
\quad(0<a\le1).
\tag{BN7}
\]
Every normalizer here belongs to H and its original w. No infinite-state variance is inserted in a finite experiment.

## 2. The branch-count lower tail and Laplace bound

**Theorem 1.** Uniformly over the graphs and sources of §1, for \(0<a\le1\) and \(t\ge0\),
\[
\boxed{\;
Q\{b_H(K)\le\varepsilon a\mathsf S\}
\le a e^{1-a}+C e_w ,
\;}
\tag{BN8}
\]
\[
\boxed{\;
E_Q\exp\left[-t\,\frac{b_H(K)}{\varepsilon\mathsf S}\right]
\le\frac1{1+t}+C e_w\min\{1,t/\mathsf S\}.
\;}
\tag{BN9}
\]
The right side of either bound may exceed one, which causes no issue.

On \(\mathcal A_H^c\),
\[
b_H(K)>\varepsilon |K|\ge\frac{\varepsilon}{m}M_w(K).
\tag{BN10}
\]
Thus the event in BN8 is contained in \(\mathcal A_H\) together with \(\{M_w/(m\mathsf S)\le a\}\). Equations BN6–BN7 prove BN8.

For BN9, the difference of the two bounded exponentials in question is nonpositive on \(\mathcal A_H^c\). On \(\mathcal A_H\) its positive part is bounded by
\[
1-\exp\left[-t\,\frac{M_w}{m\mathsf S}\right]
\le\min\{1,t|K|/\mathsf S\}.
\]
Integrating and using both bounds in BN6 gives the error in BN9. Applying BN7 to the remaining mass exponential proves the assertion. This argument does not differentiate an additive constant at zero.

The exact one-point occupation identity, also retained as AI3, gives
\[
E_Q M_w=\frac1V\sum_z w_zF_z^2
\ge\frac{V}{W}=m\mathsf S,
\tag{BN11}
\]
where the inequality is weighted Cauchy–Schwarz. Combining BN10, BN6 and BN11 proves the additional mean lower bound
\[
E_Q b_H(K)\ge\varepsilon(\mathsf S-Ce_w).
\tag{BN12}
\]
In an infinite-volume application this is an extended-expectation lower bound. It does not assert that the unweighted branch count has a finite first moment.

## 3. Regularized negative moments

Let \(R=\mathsf S/(1+b_H(K))\); in particular \(0<R\le\mathsf S\). For \(0<r<1\), the gamma integral, Tonelli and the weaker error \(Ce_w\) in BN9 give
\[
\begin{split}
E_Q\left[\left(\frac{\varepsilon\mathsf S}{1+b_H(K)}\right)^r\right]
&=\frac1{\Gamma(r)}\int_0^\infty
 t^{r-1}e^{-t/(\varepsilon\mathsf S)}
 E_Qe^{-t b_H(K)/(\varepsilon\mathsf S)}\,dt\\
&\le \Gamma(1-r)+C e_w(\varepsilon\mathsf S)^r.
\end{split}
\tag{BN13}
\]
The first integral was enlarged by dropping its extra exponential and using
\(\int_0^\infty t^{r-1}/(1+t)\,dt=\Gamma(r)\Gamma(1-r)\).
For \(\mathsf S\ge1\), BN3 bounds the error by \(C\varepsilon^r\mathsf S^{r-1}\le C\varepsilon^r\). For \(\mathsf S<1\), use \(R\le\mathsf S<1\) directly. Consequently
\[
\boxed{\quad
\sup_{H,w}E_Q\left[\left(\frac{\mathsf S}{1+b_H(K)}\right)^r\right]
\le C_r,\qquad 0<r<1.
\quad}
\tag{BN14}
\]
The supremum is restricted to §1. Constants may depend on r and the fixed q, never on H or w.

For completeness the same integral identifies the other ranges. If \(\mathsf S\ge1\), set \(A=\varepsilon\mathsf S\). For \(r>1\),
\[
\frac1{\Gamma(r)}\int_0^\infty
\frac{t^{r-1}e^{-t/A}}{1+t}\,dt
\le\frac{A^{r-1}}{r-1}.
\]
The error contributes at most \(C e_w A^r\). If \(r=1\), splitting the first integral at 1 and at \(A\vee1\) gives \(C[1+\log(1+A)]\), while \(e_wA\le\varepsilon\). Thus
\[
E_Q R^r\le
\begin{cases}
C\log(2+\mathsf S),&r=1,\\
C_r\mathsf S^{r-1},&r>1,\ \mathsf S\ge1.
\end{cases}
\tag{BN15}
\]
For \(\mathsf S<1\) the elementary bound \(E_QR^r\le\mathsf S^r\) applies. BN15 does not assert a uniform endpoint bound at \(r=1\).

One useful logarithmic consequence of BN14 is
\[
E_Q\log^+\frac{\mathsf S}{1+b_H(K)}\le C_r/r.
\tag{BN16}
\]
Indeed \(\log^+u\le u^r/r\). In particular \(E_Q\log(1+b_H(K))\ge\log\mathsf S-C_r/r\), with the expectation allowed to be positive infinity. The controlled quantity is the negative logarithmic deviation; no positive-logarithm integrability is inferred.

The source auditor additionally observed a sharper logarithmic consequence, independently reconstructed here. Put \(Z=M_w/(m\mathsf S)\). Its logarithm is integrable: Z has a deterministic finite upper bound, and WC9's fractional negative moments control its negative logarithm. Jensen and WC9 imply
\[
E\log Z\ge-\frac{\log E Z^{-r}}r
\ge-\frac{\log\Gamma(1-r)}r\longrightarrow-\gamma_{\rm E}
\quad(r\downarrow0),
\]
where \(\gamma_{\rm E}\) is Euler's constant. Pointwise,
\[
\log(1+b_H)\ge \log(\varepsilon M_w/m)
-1_{\mathcal A_H}\log^+(\varepsilon |K|).
\]
On the complement of \(\mathcal A_H\) this follows from BN10; on \(\mathcal A_H\) the right side is at most zero. The expected subtracted term is at most \(Ce_w\) by BN6. Hence
\[
E_Q\log(1+b_H)\ge\log(\varepsilon\mathsf S)-\gamma_{\rm E}-Ce_w.
\tag{BN16a}
\]
This is again a lower bound for an extended expectation, with no positive-logarithm integrability claim. The same argument applies after the full-source passage in §5.

## 4. The zero-branch atom is a real part of the law

Let \(Z_H\) denote the sourceless current partition function, equivalently the spin partition function divided by \(2^{|H|}\). A singleton component \(K=\{x\}\) requires equal source endpoints. Conditional on that pair, both currents must vanish on every edge incident to x. Summing all other sourceless currents gives the exact finite identity
\[
Q_{w,H}(|K|=1)
=\frac1V\sum_{x\in H}w_x^2
  \left(\frac{Z_{H\setminus\{x\}}}{Z_H}\right)^2.
\tag{BN17}
\]
Isolating x adds an independent normalized spin factor one. Restoring its \(d_H(x)\le6\) incident edges multiplies each Boltzmann factor by at most \(e^{\beta d_H(x)}\). Therefore
\[
e^{-\beta d_H(x)}
\le Z_{H\setminus\{x\}}/Z_H\le1.
\]
The upper bound also follows from the positive-current subseries. With the universal constant \(c_*=\exp[-12\operatorname{arctanh}(q)]>0\), BN17 and BN6 yield
\[
\boxed{\quad
c_*e_w\le Q_{w,H}(|K|=1)
\le Q_{w,H}(b_H=0)\le C e_w .
\quad}
\tag{BN18}
\]
Every singleton belongs to \(\mathcal A_H\), and so does every component with zero induced branch count. This explains the last inequality.

For every nonzero finite source, \(e_w>0\). Hence the unregularized variable \((\mathsf S/b_H)^r\), with its usual infinite value when \(b_H=0\), has infinite expectation for every \(r>0\). One cannot remove the error in BN9 uniformly in t either: its left side tends to \(Q(b_H=0)>0\) as \(t\to\infty\). These are statements about the actual experiment, not about an abstract comparison model.

## 5. Passage to the full original Gaussian source

Fix the original critical free nearest-neighbor state on \(\mathbb Z^3\). Use
\[
w_N(x)=e^{-|x|^2/(2N^2)},\quad
W_N=\sum_xw_N(x),\quad V_N=\sum_{x,y}w_N(x)w_N(y)G_c(x,y),
\]
\[
\mathsf S_N=V_N/W_N,\qquad
e_N=\frac{\sum_xw_N(x)^2}{V_N}.
\tag{BN19}
\]
Here \(m=1\). The retained IP critical-temperature result \(\beta_c<13/50\) implies BN1 at \(\beta_c\), since \(\tanh\beta_c<\beta_c\). The adoption of that quantitative input and its exact rational activity margin is the one already recorded in AI; this batch does not replace it by a numerical estimate of \(\beta_c\).

The complete-component step is necessary. Local convergence of currents by itself does not pass the event \(\mathcal A_H\), because unobserved branches could escape from every fixed window. The following uses the unconditional free-graph screen in [the original unit's white-source-occupation.md, (7)–(11)](https://github.com/TheorySwampland/ising-model/blob/1ceed41df13de010e0050c2f52e16c7a84474de0/research/critical-3d-ising-conformal-limit/work/white-source-occupation.md), blob 61fdeddfa35fc7f014c18f5e737ce4c904ee103a, and the already adopted finite-pair current convergence described in WC §4. It does not assume the white-tangent hypothesis elsewhere in that file.

First fix N and a finite source cutoff \(w_{N,L}=w_N1_{\Lambda_L}\), with the origin in \(\Lambda_L\). Exhaust induced free outer boxes H. For a larger localization cube \(\Lambda_R\), the reflected screen bounds the complete-component escape probability by
\[
Q_{N,L,H}(K\not\subseteq\Lambda_R)
\le\frac{2}{V_{N,L,H}}
\sum_{x,y\in\Lambda_L}w_N(x)w_N(y)
\sum_{j=1}^{6}G_c(x-\theta_j y)
\le \frac{C_{N,L}}R
\tag{BN20}
\]
on a sufficiently large outer-box tail. The six \(\theta_j\) reflect the partner across the six faces. At fixed N,L the variance denominator converges to a positive number, and the infrared estimate bounds the reflected correlations by \(C/R\). This is a fixed-source bound, not a bound asserted uniformly over N,L.

For each fixed finite vertex set S, the event that the complete marked component is exactly S is determined by finitely many edge counts: the inside edges and all edges crossing its collar. Finite-pair current convergence gives convergence of its atom. The screen puts arbitrarily large probability on the finite collection of vertex sets contained in a chosen \(\Lambda_R\). Hence the probability laws on the countable set of finite vertex sets converge in total variation. Equivalently, sum the convergent atoms over that finite collection and then bound both tails. Each infinite finite-pair component is almost surely finite. Once H contains a given finite S, its induced graph \(H[S]\) is exactly \(\mathbb Z^3[S]\).

It follows that the bounded event \(\mathcal A\), the zero-branch event and the singleton event all pass to the finite-source infinite-state component law. For the exponential quantity in BN5, first replace \(e^{c_0|K|}1_{\mathcal A}\) by its minimum with a finite constant, use total variation, and then use monotone convergence. The bound passes with \(e_{N,L}\). No unbounded observable is passed directly by total variation.

Next send the source cutoff \(L\to\infty\), still at this fixed N. The infinite-state truncated endpoint law is exactly the full endpoint law conditioned on both endpoints lying in \(\Lambda_L\). Thus
\[
\|\pi_{N,L}-\pi_N\|_{\rm TV}
=1-\frac{V_{N,L}}{V_N}\longrightarrow0,\qquad
\|Q_{N,L}-Q_N\|_{\rm TV}
\le1-\frac{V_{N,L}}{V_N}.
\tag{BN21}
\]
Here total variation is the supremum over events. The second inequality uses the same finite-pair current probability kernel on both endpoint mixtures. It identifies the result with the canonical one-step full-Gaussian law of WC. Passing bounded truncations as above gives BN5–BN6 and BN18 in that law with \(e_N\). The source mass satisfies
\[
\sup_K|M_{w_N}(K)-M_{w_{N,L}}(K)|
\le\sum_{x\notin\Lambda_L}w_N(x)\longrightarrow0.
\]
This is the deterministic estimate already used to pass WC19. Consequently BN7 holds for the full source with \(\mathsf S_N\).

Apply the arguments of §§2–4 directly to these now established infinite-state statements. This proves BN8–BN18 for \(Q_N,b(K),\mathsf S_N,e_N\), including the unbounded moments via their own nonnegative integral representations. We did not pass a moving integer threshold \(\varepsilon a\mathsf S_{N,L,H}\) through a limit, or construct an infinite adaptive deletion history. The order is fixed N, fixed source cutoff and outer-box limit, then source removal, and only afterwards large real N.

## 6. All-real-scale conclusions and the precise moment threshold

The retained Gaussian comparisons WC17 give
\[
\mathsf S_N\asymp\chi_{\lfloor N\rfloor},\qquad W_N\asymp N^3.
\]
The original unit's strict susceptibility theorem, already completely adopted in [review-susceptibility-growth-adoption.md](review-susceptibility-growth-adoption.md), gives
\(\chi_R/R^{4/3}\to\infty\). In particular
\[
\mathsf S_N/N^{4/3}\longrightarrow\infty,\qquad
e_N\le1/\mathsf S_N=o(N^{-4/3})
\tag{BN22}
\]
along all real \(N\to\infty\). These conclusions do not assert a pure-power susceptibility law.

Gaussian Riemann sums give the additional identity and limit
\[
e_N\mathsf S_N
=\frac{\sum_x e^{-|x|^2/N^2}}{\sum_x e^{-|x|^2/(2N^2)}}
\longrightarrow 2^{-3/2}.
\tag{BN23}
\]
Indeed the numerator divided by \(N^3\) tends to \(\pi^{3/2}\), and the denominator divided by \(N^3\) tends to \((2\pi)^{3/2}\); the integrable Gaussian tail controls these Riemann sums for arbitrary real widths.

**Corollary 2.** There are fixed positive constants \(\varepsilon,c,C\) such that all the following hold for the original one-step full-Gaussian component law, at every sufficiently large real N:

* \(Q_N\{b(K)\le\varepsilon a\mathsf S_N\}\le a e^{1-a}+Ce_N\), for every \(0<a\le1\). Thus
  \(\lim_{a\downarrow0}\limsup_{N\to\infty}Q_N\{b(K)/\mathsf S_N\le a\}=0\).
* \(E_{Q_N}e^{-t b(K)/(\varepsilon\mathsf S_N)}
  \le(1+t)^{-1}+Ce_N\min\{1,t/\mathsf S_N\}\), for every \(t\ge0\).
* \(c/\mathsf S_N\le Q_N\{b(K)=0\}\le C/\mathsf S_N\). The same order bounds the low-density probability \(Q_N(\mathcal A)\), since a singleton is in that class and BN6 bounds it from above.
* For \(0<r<1\),
  \[
  \limsup_{N\to\infty}
  E_{Q_N}\left[\left(\frac{\varepsilon\mathsf S_N}{1+b(K)}\right)^r\right]
  \le\Gamma(1-r).
  \tag{BN24}
  \]
  The finite-N error in BN13 is at most \(C_r\mathsf S_N^{r-1}\), which tends to zero.
* For each fixed \(r>1\),
  \[
  c_r\mathsf S_N^{r-1}
  \le E_{Q_N}\left[\left(\frac{\mathsf S_N}{1+b(K)}\right)^r\right]
  \le C_r\mathsf S_N^{r-1}.
  \tag{BN25}
  \]
  The upper bound is BN15. For the lower bound retain only \(b(K)=0\) and use BN18 and BN23.
* At \(r=1\) this proof gives only a positive constant lower bound and the upper bound \(C\log(2+\mathsf S_N)\). It does not settle boundedness or divergence at that endpoint. For every \(r>0\), the negative moment without the added one is infinite.

The lower-tail tightness and the regularized moment bounds are therefore all-scale actual-law statements. They require no selected radius, no particular tangent, no small or positive fourth-defect assumption, and no prior field-law limit. There is no upper-tail tightness statement for \(b(K)/\mathsf S_N\): BN12 and BN16 are lower statements, and do not produce a finite nonzero subsequential count law.

### 6.1 The complete critical branch count has infinite mean

There is a further actual-law consequence of the already known critical bubble divergence. The source auditor reopened [Duminil-Copin–Panis, arXiv:2404.05700v2, Theorem 1.8](https://arxiv.org/html/2404.05700v2). Root independently read its model definitions (1.1)–(1.3), Theorem 1.3 and the complete proof (1.35)–(1.41). The theorem applies to the prescribed nearest-neighbor critical free state without a white-tangent, exponent-existence or Gaussianization hypothesis. Its conclusion in dimension three is \(\sum_zG_c(z)^2=\infty\).

To check the relevant implication of its proof, assuming a finite bubble would bound the denominator in (1.13) by \(C n^{3/2}\) via two Cauchy–Schwarz estimates and MMS. This would force \(G_c(ne_1)\ge c n^{-3/2}\); the MMS comparison of the bubble to \(\sum_n n^2G_c(ne_1)^2\) then contradicts the harmonic series. The primary reflection argument underlying Theorem 1.3 remains its established source input; no new proof of that primary theorem is claimed here.

For every fixed real \(N\ge1\), the full-source occupation identity and Tonelli give
\[
E_{Q_N}|K|=\frac1{V_N}\sum_zF_N(z)^2
\ge\frac1{V_N}\sum_zG_c(z)^2=\infty ,
\]
since \(w_N(0)=1\) and all source coefficients and correlations are nonnegative. BN6 gives \(E_{Q_N}[|K|;\mathcal A]<\infty\). Using BN10 on its complement now proves
\[
\boxed{\qquad E_{Q_N}b(K)=\infty
\quad\text{for each fixed real }N\ge1.\qquad}
\tag{BN26}
\]
This uses the occupation identity in the already established infinite law, not convergence of finite-box means. It is consistent with K and b(K) being finite almost surely. In particular the full count cannot satisfy a finite-mean comparison \(E b(K)\asymp\mathsf S_N\). Infinite means at fixed N do not by themselves decide tightness of \(b(K)/\mathsf S_N\) as N grows.

## 7. Consequence for the accepted interaction budget, and the remaining gap

AI32–AI39 already control the contribution of the low-induced-branch class to the actual accepted subprobability. Equation BN22 sharpens their \(O(1/\chi_{\lfloor N\rfloor})\) error from the displayed \(O(N^{-1})\) consequence to \(o(N^{-4/3})\), with their law and limit order unchanged. Under a root density \(\rho\le D_\rho\nu\otimes\nu\), the stated \(D_\rho\) factor remains. Under their fixed heat-root comparison, its prescribed \(t^{-3/2}/b_N(t)\) factor also remains; one obtains the stated rate only when those factors are bounded in the specified fixed-time comparison. The unweighted two-step deletion bound AI34 retains its additional original fourth-deficit term \(\delta_N\).

For every fixed confidence tolerance \(\eta>0\), one can choose a sufficiently small fixed \(c_\eta>0\) such that \(\liminf_{N\to\infty}Q_N\{b(K)\ge c_\eta\mathsf S_N\}\ge1-\eta\). A single fixed fraction with probability tending to one is not asserted. The zero-branch exception has a calibrated probability, while the complete unweighted count has infinite mean. These statements give no lower bound on contact count between two independent or surviving components. They also give no upper bound on the accepted partition-interaction cost between two dense components. In particular they do not make
\(h_{\rm dense,N,t}^{-}-2J_{\rm dense,N,t}^{+}\)
uniformly positive.

The source-mass and branch-count results are for one complete component. The fourth response needs an estimate for the correct pair experiment with its deletion/acceptance factors. The original positive fourth amplitude, fixed pure-power normalization, unique full-mesh field law, full-boundary posterior recovery, signed GS12 estimate and final Möbius/OS conjunction all remain open. No proof label or computation is substituted for those missing estimates.
