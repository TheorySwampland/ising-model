# Independent review of the uniform weighted four-label endpoint

Date: 2026-10-06. Ising 3.3.2, thirteenth batch. Reviewer: source branch. **The complete UE1–UE15 manuscript passes, in its stated native-model scope.** The reviewed frozen file is `batch13-uniform-four-label-endpoint.md`, 6,966 bytes, SHA256 `c5d468fbe2430a5d85352d10470bdc007101f54bc3e59b6dcf143ca9d426ce6d`. Its entire text was read. No edit to that manuscript is required.

The full SW and ST proofs were also read. The amplitude audit was freshly read only from its beginning through Section 5, including R1–R24 and the complete limit-passage paragraph. Its later center and heat sections are not claimed as freshly read. The exact inputs and smaller native-source readings are pinned in the accompanying JSON.

## 1. The common space and exact sector measures

Work in the prescribed infinite-volume free, zero-field, critical nearest-neighbor Ising state on \(\mathbb Z^3\). At every real \(N\ge1\), retain the positive source \(f_N=b_Nw_N\), where \(b_N=V_N^{-1/2}\), so that \(v_{f_N}=1\). For a general nonzero nonnegative \(\ell^1\) source \(f\), define the finite positive measure on the sector with even list length \(m\)
\[
 d\nu_{f,m}(P,n_0,n_1,I)
 =\frac{\prod_{j=1}^m f(p_j)}{m!}
 g_{A(P)}(c_I-2)
 d(\mu_\varnothing\otimes\mu_{A(P)})(n_0,n_1),
 \quad I\in\{1,\ldots,m\}.
\tag{UR1}
\]
Counting measure on the ordered lists and on the selected index is understood. Here \(A(P)=\triangle_j\{p_j\}\), while \(c_I\) counts every occurrence in the component of \(p_I\). Source boundaries alone are reduced modulo two. Each component containing a label has an even positive label count, hence \(c_I-2\ge0\). In particular four repeated labels at one site contribute surplus eight, exactly as four distinct connected marks do.

The disjoint union over even \(m\ge4\), all finite lists and selected indices, with the two full current configuration spaces, is a single measurable record space for every \(z>0\) at this fixed \(N\). Connectivity between finitely many marks is measurable; no claim that the infinite current configuration space itself is countable is required. The source coefficient changes with \(z\); the conditional current measures do not.

The complete ordered-pair switching calculation gives
\[
 W_f(z)=\sum_{m\ge4,\ m\ {\rm even}}z^m\nu_{f,m}(\Omega)
 =z^2v_fM_f(z)-zM_f'(z).
\tag{UR2}
\]
This was independently checked in the native ES1–ES10 proof. Its finite-graph partition cancellation is \(g_A\mu_0\mu_A=w(n_0)w(n_1)/Z_\varnothing^2\); choosing two ordered indices contributes \(m(m-1)/m!=1/(m-2)!\). Subtracting the one-index intensity gives \(c_I-2\) and the actual variance coefficient \(v_f\). There is no missing source partition function, one-half factor or MGF factor.

The zero-field Taylor expansion gives
\[
 \nu_{f,4}(\Omega)=\frac{3v_f^2-EY_f^4}{6}
 =\frac{B_f}{6}>0.
\tag{UR3}
\]
All higher coefficients are nonnegative. Equivalently, the retained four-label switching identity has \(-\kappa_4=2g_A P(\text{all four connected})\), and the surplus on that event is eight; its Taylor factor is \(8/4!=1/3\), giving precisely \(B_f/6\).

Thus
\[
 \mathcal R_{N,z}=\frac1{W_{f_N}(z)}\sum_mz^m\nu_{f_N,m},
 \qquad
 \mathcal R_{N,0}=\frac6{B_N}\nu_{f_N,4}.
\tag{UR4}
\]
On the four-label sector, the first law is exactly \(p_4\mathcal R_{N,0}\), with \(p_4=z^4B_N/(6W_{f_N}(z))\). On its complement the endpoint law is zero. This is an identity of full record measures, including arbitrary measurable functions of both complete integer currents, rather than only of their cylinder marginals.

The exact unweighted TV identity and bound were already stated in the amplitude audit R13, and the fixed-N endpoint itself was already present in native ES16–ES20. They are correctly credited by UE. The current improvement is the uniform weighted variation statement derived below.

## 2. Source enlargement and the two necessary scalar bounds

Put
\[
 Q_N(P)=\sum_{j=1}^m|p_j|^2/N^2,
 \qquad g_N=b_Nw_{\sqrt2N},
\]
with the same old \(b_N\). Then exactly
\[
 e^{Q_N/4}d\nu_{f_N,m}=d\nu_{g_N,m}.
\tag{UR5}
\]
The identity holds before integrating out either current or the selected index. It only modifies the product of source weights. In particular \(v_{g_N}\) is its actual variance, not one.

For completeness, the ST convolution argument supplies one common numerical \(D\ge1\). With \(p_N=w_N/\sum_xw_N(x)\), square completion gives
\[
 (p_N*w_N)(x)=w_{\sqrt2N}(x)
 \frac{\sum_y e^{-|y-x/2|^2/N^2}}{\sum_yw_N(y)}.
\]
The fraction has a uniform positive lower bound for all real \(N\ge1\) and every lattice phase. Hence \(g_N\le D(p_N*f_N)\). The positive covariance norm contracts under probability mixtures of integer translates. The positive-source fourth root \(Q(f)=(-\kappa_4(f\cdot\sigma))^{1/4}\) is monotone and subadditive on the nonnegative cone, so the same convolution contracts it. Consequently
\[
 v_{g_N}\le D^2,\qquad B_{g_N}\le D^4B_N.
\tag{UR6}
\]
The fourth-root argument uses the retained marked-pair inequality \(-\kappa_4(r,r,a,b)\ge0\) for signed \(r\) and nonnegative \(a,b\). This gives convexity of the fourth defect on the positive cone; homogeneity proves subadditivity of its fourth root, and its first derivative in a positive direction proves monotonicity. It is not a norm assertion for signed sources. The native proof and its stated arbitrary-real-field covariance-domination input were reopened at the precise ranges listed in the metadata. Countable translation mixtures pass by \(\ell^1\) continuity at each fixed scale.

The variance-one canonical product gives \(p_4\ge e^{-z^2/2}\), either directly from \(W_f\le z^4B_f e^{z^2/2}/6\) or by the already proved source-order domination. Therefore
\[
 0\le1-p_4\le1-e^{-z^2/2}\le z^2/2.
\tag{UR7}
\]
For every nonnegative source \(g\), its own-variance canonical product and positive series give
\[
 0\le W_g(t)-t^4B_g/6
 \le\frac{t^4B_g}{6}\bigl(e^{v_gt^2/2}-1\bigr),
 \qquad t\ge0.
\tag{UR8}
\]
Indeed \(M_g(t)\le e^{v_gt^2/2}\) and \(D_g(t)\le t^4B_g/6\), while the quartic coefficient of \(W_g=M_gD_g\) is exactly the subtracted quantity. This checks UE8 with its correct general variance.

The manuscript's denominator bound UE9 is valid. Positivity of the full series even gives the stronger elementary inequality \(W_{f_N}(z)\ge z^4B_N/6\). This optional sharpening only improves the numerical constant below and requires no change to UE's proof.

## 3. Exact weighted Hahn decomposition

Let \(H_\theta=e^{\theta m+Q_N/4}\), \(\theta\ge0\). The signed difference \(\mathcal R_{N,z}-\mathcal R_{N,0}\) is nonpositive on the four-label sector and nonnegative on every higher sector. Equations UR3–UR5 therefore give the exact identity
\[
\begin{split}
 \int H_\theta\,|d\mathcal R_{N,z}-d\mathcal R_{N,0}|
 ={}&e^{4\theta}(1-p_4)\frac{B_{g_N}}{B_N}\\
 &+\frac{W_{g_N}(e^\theta z)-e^{4\theta}z^4B_{g_N}/6}
 {W_{f_N}(z)}.
\end{split}
\tag{UR9}
\]
This formula checks both UE10 and the order-weighted extension in UE12. In particular the quartic subtraction gains \(e^{4\theta}\), not \(e^\theta\), and the denominator remains the original \(W_{f_N}(z)\). It is essential to subtract the complete quartic sector after replacing the source and tilt.

Using UR6–UR8 and the stronger positive-series denominator gives, for \(0<z\le Z\),
\[
 \int H_\theta\,|d\mathcal R_{N,z}-d\mathcal R_{N,0}|
 \le \frac{D^4e^{4\theta}}2
 \left[1+D^2e^{2\theta}
 e^{D^2e^{2\theta}Z^2/2}\right]z^2.
\tag{UR10}
\]
Using UE9 instead simply inserts the extra factor \(1+Z^2/2\) in the second summand, exactly as in the author manuscript. In either calculation the factor \(z^4B_N\) cancels before any estimate uniform in \(N\) is taken. No lower rate for \(B_N\) and no conditional independence of source order, spatial geometry or currents is used.

The absolute variation measure in UR9 has total mass twice the convention \(\sup_A|P(A)-Q(A)|\) when the weight is one. The unweighted exact formula is therefore \(2(1-p_4)\) for the variation measure and \(1-p_4\) for TV. UE states both conventions correctly.

## 4. Limit passage and allowed observables

At fixed finite list, the previously retained finite-source critical-current construction supplies the two current laws and finite-component passage of their connectivity coefficients. This is a finite-source assertion; neither a growing-source theorem nor an IIC law is being inserted. Once those full current measures are defined, all identities above are identities of their positive mixtures on the common record space.

At fixed real \(N,z\), keep \(b_N\) unchanged while increasing spatial source cutoffs for both \(f_N\) and \(g_N\). Every coefficient in UR2 and UR5 increases. The scalar limits exist because the sources converge in \(\ell^1\), hence their spin sums converge uniformly and their MGFs, derivatives, variances and fourth moments converge. Tonelli and monotone convergence then give UR5 and UR9 without an a priori integrability assumption for \(e^{Q_N/4}\). The finite upper bound UR10 proves the required weighted integrability. These passages precede any \(N\to\infty\) or \(z\downarrow0\) limit.

For any measurable complete-record test with \(|F_N|\le H_\theta\), integration against the variation measure proves UE13. Both expectations are well defined: ST17 bounds the positive-tilt weighted moment, and the endpoint moment is \(e^{4\theta}B_{g_N}/B_N\le e^{4\theta}D^4\). Every fixed polynomial in \(m,Q_N\) is bounded by a fixed multiple of \(H_\theta\) for a suitable \(\theta>0\).

For the selected radial score, \(|p_I|^2/N^2\le Q_N\) and \(Q_N e^{-Q_N/4}\le4/e\), so UR10 directly proves the first estimate in UE14. On the endpoint sector, \(1/m=1/4\), and \(1/m\) is bounded everywhere; this gives the second estimate. These corollaries do not require the discrete center approximation, the heat equation or its error divided by \(B_N\).

## 5. Status and precise proof scope

All UE1–UE15 formulas and accompanying prose pass. The old fixed-scale four-label endpoint and the amplitude audit's uniform unweighted full-record R13 are preserved as previous results. The weighted approach is a valid new consequence of the complete positive series and source-convolution contraction; its proof applies to both complete current configurations because the sector measures themselves agree, not because a local-current convergence theorem was upgraded.

Nothing here controls the large-scale law of the four-label endpoint. Uniform small-tilt approximation alone does not yield a limit along \(N\to\infty\), and a fixed \(O(z^2)\) error is not integrable over an infinite logarithmic scale interval. The signed radial primitive in UE15 and the separate centered variance-amplitude primitive remain unresolved. No persistent Binder defect, full joint field law or conformal covariance is inferred.

Primary inputs are retained at exactly their previously audited scope: ordinary switching and finite-source critical-current passage, the positive-source Lee–Yang product, and arbitrary-real-field scalar covariance domination for the marked-pair theorem. This review freshly reads the named native proof sections and independently checks their applications and the new algebra; it does not claim a new complete reading of those primary papers. No numerical experiment or mathematical checker was used. All existing repository files, other units, SW, ST, the amplitude review and UE remained read only.

