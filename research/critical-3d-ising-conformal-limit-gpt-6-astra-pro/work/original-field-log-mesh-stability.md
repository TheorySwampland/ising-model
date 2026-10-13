# Original-field mesh stability and the connected tangent alternative

**Candidate MST-v1 — author:** /root/plane_core_successor, unit Ising 3.3.1. Formed independently on 2026-10-13 UTC. This is a handwritten bounded contribution to O2, pending complete independent review. It does not assert the prescribed pure-power limit, a scaling exponent, non-Gaussianity, or conformal covariance.

## 1. Original objects, result, and credited input

Use exactly the infinite critical free, zero-field, unit-coupling nearest-neighbor Ising state on \(\mathbb Z^3\) in the [original problem](../input/problem.md). All random variables below are defined on **one copy of that original spin probability space**. For every real \(N\ge1\), put
\[
 g(u)=e^{-|u|^2/2},\quad M_N(f)=\sum_{x\in\mathbb Z^3}f(x/N)\sigma_x,
 \quad V_N=E M_N(g)^2,\quad X_N(f)=\frac{M_N(f)}{\sqrt{V_N}}.
 \tag{MST1}
\]
The lattice sums are absolutely convergent at every fixed scale. Since the covariance is nonnegative, \(V_N\ge\sum_xg(x/N)^2>0\). No unknown power replaces this actual variance. In particular, \(EX_N(g)^2=1\).

There are fixed separable Hilbert spaces \(\mathcal H_*\subset\mathcal H\subset\mathcal S'(\mathbb R^3)\), with compact first inclusion and continuous second inclusion into the **strong** Schwartz dual, and constants \(C,\eta>0\), such that
\[
 \sup_{N\ge1}\|X_N\|_{L^p(\mathcal H_*)}\le C\sqrt p,\qquad p\ge1,
 \tag{MST2}
\]
and, whenever \(N,e^hN\ge1\) and \(|h|\le\eta\),
\[
 \|X_{e^hN}-X_N\|_{L^p(\mathcal H_*)}
       \le C\sqrt p\,|h|,\qquad p\ge1.
 \tag{MST3}
\]
The difference in MST3 uses the same original spins, with each scale's true normalization. Thus this is a coupling estimate, not a comparison of unrelated marginal fields.

Let \(\mu_N\) be the law of \(X_N\) on \(\mathcal H\). These laws have compact closure in the topology of convergence in every finite-order Wasserstein distance on \(\mathcal H\). Their tangent set as \(N\to\infty\) is nonempty, compact and connected in that topology. It is the same set of laws as the strong-\(\mathcal S'\) tangent set. Consequently it is either a singleton or contains uncountably many laws; if it is countable, then the whole family converges, with all Schwartz mixed moments, in this actual variance normalization. **Countability is not proved.**

Moreover, every increasing unbounded deterministic sequence \(N_j\) with \(\log(N_{j+1}/N_j)\to0\) retains this entire tangent set. No thinning or interpolation hypothesis is inserted into the original lattice law.

The positive Gaussian-translate envelope used below is the variance half of unit 3.3.2 [SD3–SD4](../input/received/p80/27ef8230523c78b41ca443801188119f90d42d78-SD-main.md.txt), whose [whole independent review](../input/received/p80/ab843aa560dba860a0c352a738500e84d7a189dc-SD-review.md.txt) and actual [root reconstruction/adoption](../input/received/p80/a4ccbd611cd97782f3dcfc9a0f63f75d9108404e-SD-root-adoption.md.txt) were personally read in full. Its variance proof is repeated for a self-contained normalization check. The fourth-root triangle inequality, DSS theorem, Lee–Yang expansion and normalized fourth-kernel conclusions of SD are **not** inputs to this manuscript. The current unit's [ACT](axial-cone-tangent-rotation.md) already gives strong-dual tightness, moment convergence along tangents and separate Euclidean symmetry; those old results are not new here. We do not invoke ACT's cone, insertion, rotation, or analytic-continuation arguments.

The functional-analytic source used below is Biermé–Durieu–Wang, [Generalized random fields and Lévy's continuity theorem](https://idpoisson.fr/bierme/Recherche/Publications/LevyTheorem.pdf): the characteristic-functional law description in §2 and the Hermite description and equivalence of Schwartz seminorms in §3.1. Our Hilbert conventions are specified in §4 below. We give the relevant compactness and law-topology arguments explicitly. Connectedness of a compact omega-limit set of a continuous half-line is elementary topology, not a new general dynamical theorem.

## 2. Original positive envelope and repeated-label moment bound

Fix \(s=4\), and write \(p_s(f)=\sup_u(1+|u|)^s|f(u)|\). For a nonnegative summable lattice source \(a\), \(v(a)=(EM_a^2)^{1/2}\) is monotone, subadditive and invariant under integer translations in the original infinite state. Monotonicity uses \(G(x,y)\ge0\); subadditivity is the ordinary spin \(L^2\) triangle inequality.

Set \(L=\lfloor N\rfloor\). Then \(1/2\le L/N\le1\). On the lattice cube \(Lk+\{0,\ldots,L-1\}^3\),
\[
 g((x-Lk)/N)\ge e^{-3/2},\qquad
 |k|\le2|x/N|+\sqrt3.
 \tag{MST4}
\]
Therefore a fixed \(A<\infty\), independent of \(N\) and \(f\), gives a positive translate envelope
\[
 |f(x/N)|\le\sum_{k\in\mathbb Z^3}a_k g((x-Lk)/N),
 \quad a_k=C_s p_s(f)(1+|k|)^{-s},\quad
 \sum_k a_k\le A p_s(f).
 \tag{MST5}
\]
The whole source is summable at fixed \(N\). Applying \(v\) to increasing finite partial sums, then passing in \(\ell^1\), proves the old envelope estimate
\[
 v(|f(\cdot/N)|)\le A p_s(f)\sqrt{V_N}.
 \tag{MST6}
\]
This proof uses integer translation invariance only in the infinite state. It makes no corresponding assertion inside a random remainder graph.

For clarity, the usual Ising pairing bound retains all repeated labels. Use the finite-volume current definition and switching identity in Aizenman–Duminil-Copin, [§3.1, Lemma 3.3 and (3.5)–(3.9)](https://arxiv.org/html/1912.07973v4). These are dimension-independent finite-graph identities; no four-dimensional triviality estimate is used. On a finite connected free box at the original positive coupling, for an even set \(A_0\) of distinct sources and \(x\in A_0\), all source normalizers are positive and switching against a vacuum current gives
\[
 \langle\sigma_x\sigma_y\rangle
 \langle\sigma_{A_0\setminus\{x,y\}}\rangle
 =\langle\sigma_{A_0}\rangle
       \mathbb P^{A_0,\varnothing}(x\leftrightarrow y).
 \tag{MST7}
\]
Here \(\mathbb P^{A_0,\varnothing}\) is the product of the two source-conditioned current laws, and connectivity is in their sum. To obtain MST7 from switching, take the two source sets \(A_0\setminus\{x,y\}\) and \(\{x,y\}\); a subcurrent with the latter boundary exists exactly when \(x\) and \(y\) are connected. The source-current component of \(x\) contains another source. Summing MST7 over \(y\in A_0\setminus\{x\}\) and using the union bound proves the pairing recursion. If an occurrence list repeats a site, cancel an equal pair on the left; the Wick sum on the right contains the equal-pair term, and induction applies to the remaining occurrence list. Odd spin moments vanish. Expanding a signed source, taking absolute coefficients, and applying this recursion yields
\[
 E M_a^{2k}\le(2k-1)!!\,v(|a|)^{2k}.
 \tag{MST8}
\]
Take the finite free-volume limit for finite sources, then source cutoffs at a fixed real \(N\). Bounded spins and summable coefficients justify these passages. Thus, for any real continuous summable sampled profile with finite \(p_s\),
\[
 E e^{tX_N(f)}\le
 \exp\!\left(\frac{A^2t^2p_s(f)^2}{2}\right),\qquad
 \|X_N(f)\|_{L^p}\le C\sqrt p\,p_s(f),\quad p\ge1.
 \tag{MST9}
\]
The exponential estimate follows by summing the even series; the fixed-scale variable is bounded, so termwise expectation is legitimate. For the \(L^p\) bound, take an even integer \(2k\ge p\) with \(2k\le p+2\) and use \((2k-1)!!\le(2k)^k\). These are finite-current/positive-envelope consequences, not a signed-source Lee–Yang theorem.

## 3. Pay the actual changing normalization

Write \(f_\lambda(u)=f(u/\lambda)\), \(\mathcal Df(u)=u\cdot\nabla f(u)\), and
\[
 r_s(f)=p_s(f)+p_s(\mathcal Df).
 \tag{MST10}
\]
For \(|h|\le1\), differentiation of the deterministic profile gives
\[
 p_s(f_{e^h})\le e^s p_s(f),\qquad
 p_s(f_{e^h}-f)\le e^s|h|p_s(\mathcal Df).
 \tag{MST11}
\]
Indeed the derivative is \(-(\mathcal Df)_{e^h}\), and
\((1+|u|)/(1+e^{-h}|u|)\le e^{|h|}\). This proves the displayed estimates without differentiating a limiting field or a normalization limit.

At every real scale, the exact substitution in MST1 gives
\[
 X_{e^hN}(f)=b_N(h)^{-1}X_N(f_{e^h}),\qquad
 b_N(h)=\sqrt{\frac{V_{e^hN}}{V_N}}
       =\|X_N(g_{e^h})\|_2.
 \tag{MST12}
\]
The \(L^2\) reverse triangle inequality, MST6 and MST11 imply
\[
 |b_N(h)-1|\le A e^s p_s(\mathcal Dg)|h|=:K|h|.
 \tag{MST13}
\]
Choose \(\eta\le1\) with \(K\eta\le1/2\). Uniformly in all defined scales with \(|h|\le\eta\), \(1/2\le b_N(h)\le3/2\). In particular the inverse of the **actual** normalization ratio is paid here.

The same-spin difference is the signed linear statistic \(X_N(k_{N,h,f})\), where
\[
 k_{N,h,f}=b_N(h)^{-1}f_{e^h}-f,\qquad
 p_s(k_{N,h,f})\le C|h|r_s(f).
 \tag{MST14}
\]
To check the last bound, split \(k=b^{-1}(f_{e^h}-f)+(b^{-1}-1)f\), use \(b^{-1}\le2\) and \(|b^{-1}-1|\le2K|h|\). Applying MST9 **to this signed difference source itself** proves
\[
 E\exp\{t[X_{e^hN}(f)-X_N(f)]\}
 \le\exp\!\left(\frac{C^2t^2h^2r_s(f)^2}{2}\right),
 \quad
 \|X_{e^hN}(f)-X_N(f)\|_p
 \le C\sqrt p\,|h|r_s(f).
 \tag{MST15}
\]
There is no independence assertion between the two fields.

The same argument and a telescoping product with Hölder yield, for each fixed order \(n\),
\[
 \left|E\prod_{i=1}^nX_{e^hN}(f_i)
          -E\prod_{i=1}^nX_N(f_i)\right|
 \le C_n|h|\prod_{i=1}^n r_s(f_i).
 \tag{MST16}
\]
Each changed factor uses MST15 at order \(n\), and all other factors use MST9 at the relevant scale. For \(n=1\) both means vanish. Thus all Schwartz mixed moments have an actual uniform local log-mesh modulus.

## 4. A common Hilbert realization, including the increments

Let \((h_\nu)_{\nu\in\mathbb N^3}\) be the product Hermite basis and \(\omega_\nu=\prod_{i=1}^3(1+\nu_i)\). Use the Hilbert norms
\[
 \|f\|_m^2=\sum_\nu\omega_\nu^{2m}|\langle f,h_\nu\rangle|^2.
 \tag{MST17}
\]
The equivalence with Schwartz seminorms in the primary source's §3.1 implies that, for one integer \(m\ge0\) and one constant \(C_0\),
\[
 r_s(f)\le C_0\|f\|_m,\qquad
 r_s(h_\nu)\le C_0\omega_\nu^m.
 \tag{MST18}
\]
This is an existence of a fixed sufficiently weak Hilbert topology, not an optimal field-regularity exponent.

Put \(r=m+1\). Define \(\mathcal H_*\) by
\(\|F\|_*^2=\sum_\nu\omega_\nu^{-2r}|F(h_\nu)|^2\), and \(\mathcal H\) by the same expression with \(r+1\). Since
\(\sum_\nu\omega_\nu^{-2}=(\sum_{j\ge0}(1+j)^{-2})^3<\infty\), Minkowski in \(L^{p/2}\), MST9, MST15 and MST18 give, for \(p\ge2\),
\[
 \begin{split}
 \|\|X_N\|_*\|_p^2
 &\le\sum_\nu\omega_\nu^{-2r}\|X_N(h_\nu)\|_p^2
 \le C p,\\
 \|\|X_{e^hN}-X_N\|_*\|_p^2
 &\le\sum_\nu\omega_\nu^{-2r}
       \|X_{e^hN}(h_\nu)-X_N(h_\nu)\|_p^2
 \le C p h^2.
 \end{split}
 \tag{MST19}
\]
Use \(p=2\) for \(1\le p<2\), enlarging \(C\). This proves MST2–MST3.

These series also settle the realization issue. Finite expected squared norm makes each coefficient sequence an \(\mathcal H_*\)-valued random variable almost surely; finite Hermite truncations give measurability. Its action on Schwartz functions equals the original \(X_N\), because the Hermite expansion converges in Schwartz space and the original fixed-scale lattice functional is continuous there. The increment equality uses the same coordinate realizations.

The embedding \(\mathcal H_*\to\mathcal H\) is compact: outside a finite coordinate box, its squared norm ratio is bounded by \(\sup\omega_\nu^{-2}\), which tends to zero. The embedding \(\mathcal H\to\mathcal S'\) is strongly continuous, since for every bounded set \(B\subset\mathcal S\),
\[
 \sup_{f\in B}|F(f)|
 \le \|F\|_{\mathcal H}\sup_{f\in B}\|f\|_{r+1}<\infty.
 \tag{MST20}
\]
Neither white-noise contacts nor a possibly degenerate covariance on some tests cause a difficulty. The Gaussian test still has variance one.

## 5. Compactness in all finite-order Wasserstein distances

For \(p\ge1\), \(W_p\) below is the Wasserstein distance on the separable Hilbert space \(\mathcal H\), with cost \(\|F-F'\|_{\mathcal H}^p\). The original same-spin coupling and MST19 give
\[
 W_p(\mu_{e^hN},\mu_N)\le C\sqrt p\,|h|
 \quad(N,e^hN\ge1,\ |h|\le\eta).
 \tag{MST21}
\]
This controls a specified norm on the whole distribution, not merely each finite cylinder.

Here are direct compactness details. Let \(P_J\) keep the Hermite indices in \(\{0,\ldots,J\}^3\). For every \(p\ge1\),
\[
 \sup_N\|(I-P_J)X_N\|_{L^p(\mathcal H)}
 \le \varepsilon_J\,C\sqrt p,\qquad \varepsilon_J\downarrow0.
 \tag{MST22}
\]
This follows pointwise from the compact diagonal embedding and MST2. For a sequence of scales, the finite-dimensional laws of \(P_JX_N\) are tight; the uniform higher moments make their \(p\)-cost tails uniformly integrable. Diagonal extraction therefore gives convergence of all these finite-dimensional laws in each \(W_k\), \(k\) a positive integer. For completeness, finite-dimensional weak convergence plus a uniform \(2k\)-moment bound gives \(W_k\) convergence by partitioning a large bounded cube into small cells with limit-null boundaries, coupling the common mass within each cell, and bounding unmatched and outside mass by Hölder and the \(2k\)-moment tail. This does not assume a coupling of different scales.

The triangle inequality and MST22 now make the extracted full laws Cauchy in each \(W_k\). Completeness can be seen by choosing a subsequence with successive \(W_k\) distances summable, gluing the successive couplings, and taking the resulting \(L^k(\mathcal H)\) limit; the intervening Cauchy sequence has the same limit. The weak law limit is unique, so the limits for all \(k\) agree. This proves sequential precompactness in the metric
\[
 d_{\mathrm{all}}(\mu,\nu)
       =\sum_{k=1}^{\infty}2^{-k}\min\{1,W_k(\mu,\nu)\}.
 \tag{MST23}
\]
Convergence for all integer orders implies convergence for every real finite \(p\ge1\), since \(W_p\le W_{\lceil p\rceil}\). The closure is compact: every sequence in that closure can be approximated within \(1/j\) in \(d_{\mathrm{all}}\) by a sequence of original laws, to which the preceding extraction applies. MST21 also shows
\(d_{\mathrm{all}}(\mu_{e^hN},\mu_N)\le C'|h|\), since \(\sum 2^{-k}\sqrt k<\infty\).

All Schwartz evaluations are continuous on \(\mathcal H\). Convergence in every \(W_k\) consequently gives convergence of all Schwartz mixed moments, by Hölder applied to a coupling in a sufficiently high \(L^k\), or by finite-dimensional convergence and uniform higher moments. Each law in the closure has \(EX(g)^2=1\).

The compact closure just constructed corresponds exactly to the closure of these laws for weak convergence on the strong Schwartz dual. Pushforward under MST20 is continuous for the respective law topologies. It is injective: the Hermite coordinate cylinders determine a probability law on the separable Hilbert space, and those coordinates are Schwartz evaluations. The strong-dual probability-law topology is Hausdorff on this image, since distinct image laws are separated by a characteristic-functional evaluation. Thus continuous pushforward is a homeomorphism from the compact metric closure onto its compact image. The same characteristic-functional uniqueness for tempered-distribution laws shows that this image is closed in the ambient law space and hence is exactly the closure of the original family. Equivalently, every sequence with a strong-dual law limit has a further \(d_{\mathrm{all}}\)-convergent subsequence; the two limits have the same characteristic functional, and the subsequence principle gives convergence in \(d_{\mathrm{all}}\). This proves the asserted equivalence on this particular compact law class, without claiming that either ambient probability-law space is globally metrizable by MST23.

## 6. Connected tangent set and exact mesh preservation

Define
\[
 \mathcal K=\bigcap_{T\ge0}
 \overline{\{\mu_{e^t}:t\ge T\}}^{\,d_{\mathrm{all}}}.
 \tag{MST24}
\]
The curve \(t\mapsto\mu_{e^t}\) is continuous by MST21. Each tail is connected, hence its closure is connected. These closures are nonempty nested compact sets inside the compact closure from §5. Their intersection is nonempty and connected. To see the last assertion directly, a separation of the intersection by disjoint open neighborhoods could, by compactness, be enlarged to contain some entire late tail closure; that connected closure still meets both neighborhoods, a contradiction. Sequential compactness also shows that MST24 is exactly the set of subsequential laws with \(N\to\infty\), rather than an enlarged closure containing finite-scale laws by definition.

Thus two distinct tangent laws cannot be the only two alternatives, or be two components separated in \(d_{\mathrm{all}}\). More precisely, any non-singleton compact connected metric space is uncountable: for distinct \(\mu,\nu\), the continuous function \(\lambda\mapsto d_{\mathrm{all}}(\lambda,\mu)\) has image containing the interval from \(0\) to \(d_{\mathrm{all}}(\nu,\mu)\). If \(\mathcal K\) is a singleton, compactness forces the whole \(\mu_N\) family to converge to it, in every \(W_p\), strongly-\(\mathcal S'\) law, and all Schwartz mixed moments. No premise implying that singleton alternative has been proved here.

Let \(N_j\uparrow\infty\) with \(a_j=\log(N_{j+1}/N_j)\to0\). For \(N_j\le N<N_{j+1}\), MST21 gives, on a sufficiently late tail,
\[
 W_p(\mu_N,\mu_{N_j})\le C\sqrt p\,a_j,\qquad
 d_{\mathrm{all}}(\mu_N,\mu_{N_j})\le C'a_j.
 \tag{MST25}
\]
Every continuous-scale tangent is therefore a tangent along \(N_j\); the reverse inclusion is immediate. The same bounds and MST16 control all mixed moments in this interpolation. In particular integer scales retain the entire tangent set because \(\log((j+1)/j)\to0\). This result does not apply to an arbitrary sparse geometric subsequence with a fixed positive logarithmic gap.

An additional precise consequence is useful when comparing proposed limit laws. On \(\mathcal K\), every fixed Schwartz mixed moment is continuous. If two tangent laws give different values to such an observable, all intermediate values occur on tangent laws in the same \(\mathcal K\). If the laws differ but that particular moment does not distinguish them, some characteristic-functional evaluation does, and the corresponding real or imaginary part has the same interval property. This is a statement about the actual normalized tangent class, not a construction of a distinct Ising critical state.

## 7. Scope, source boundary, and remaining task

The estimate paid here is local in the **relative mesh change**, uniformly over all real scales and with the changing original Gaussian variance included. The compact Hilbert realization promotes that paid estimate to a compact connected alternative for the original normalized field laws and to exact preservation under logarithmically dense mesh selection. The elementary positive envelope, finite-current pairing, Hilbert compactness and connected-intersection mechanisms retain their prior/general credit.

There is no estimate forcing a fixed nonzero scale change to disappear as \(N\to\infty\), no Cauchy bound summable over the entire logarithmic half-line, and no determination of \(V_N/N^{6-2\Delta}\). A continuum of tangent laws is still allowed. Neither a dilation fixed point nor a conformally invariant tangent is asserted. The result is also compatible with Gaussian tangents; it gives no lower fourth amplitude. O1, full O2, O3, the final-field O4 conjunction, and O5 remain open.

The Gaussian variance normalization in MST1 is auxiliary and already used in SD. It is not substituted for the fixed constant and fixed power demanded by the original problem. The earlier PS16 experiment, its source prior, dense gate, full \(q\), overflow, cemetery and actual \(\Gamma\) remain unchanged and unpaid. This is a separate O2 route, complementary to actual-attachment and growing-core fee work.

The complete SD author, complete SD nonauthor review and actual root reconstruction/adoption were read from immutable bodies. The adoption record is not relabelled as a distinct later formal author-acceptance document, and none of its other proofs or underlying primary reads is inherited. ACT was read in full as own-unit context; its historical self-review statement is not converted into an independent vote. The similarly named eleventh publication review concerns different BR/FS work and is explicitly nonoperative. The primary Hilbert source was read only in the declared relevant domains. Full personal reading/identity details belong to the accompanying ledger.

No mathematical program, CAS, simulation, enumeration, checker, certificate or received helper was run. All mathematics above was derived by hand. Only text/JSON/byte/hash/time administration used self-written offline Python. All previously frozen objects and all peer/shared/canonical files remain unchanged. Root supplied the O2 target and preservation/order only; no formula, parameter, proof or repair in this candidate came from root. No potential reviewer received this unfrozen mathematical manuscript.
