# Gaussian covariance and axial curvature

Date: 2026-10-12. Status: a conditional covariance reduction and an exact lattice amplitude certificate, with complete derivations below. Neither certificate's missing premise has been proved for the actual critical model. The complete [target](../input/problem.md) remains unresolved.

The entry and problem were read in full. This exploration uses the Markdown style skill, reads other units only as input, and makes no new independent certification of inherited theorems.

## Result

Let \(G(x)=\mathbb E_{\beta_c}^{\mathrm f}\sigma_0\sigma_x\), \(q_n=G(ne_1)\), and

\[
\psi(x)=e^{-|x|^2/2},\qquad
V(N)=\mathbb E\left[\sum_x\psi(x/N)\sigma_x\right]^2,\qquad
X_N(f)=V(N)^{-1/2}\sum_xf(x/N)\sigma_x.
\tag{1}
\]

Two deductions sharpen the inherited normalization route.

* Convergence of just \(V(2N)/V(N)\) and \(V(3N)/V(N)\), as real \(N\to\infty\), is equivalent to convergence of the whole Gaussian-normalized covariance on every Schwartz pair. The new ingredient is that the inherited Euclidean tangent theorem makes the Gaussian variance profile an injective radial Laplace transform. It identifies the covariance and excludes a contact atom.
* For any proposed \(p>0\), a logarithmically summable defect in the original axial nearest-separation curvature implies \(q_n\sim A n^{-p}\), with \(0<A<\infty\). The defect only uses \(q_{n-1},q_n,q_{n+1}\). An exact discrete Wronskian bounds the entire remaining multiplicative amplitude drift by the defect's tail.

The first deduction is a necessary-and-sufficient covariance criterion. The second is a sufficient quantitative route to the constant amplitude; its exact signed identity is retained so that cancellation is not silently discarded. Neither is a full-law uniqueness or non-Gaussianity theorem.

## Input

The substantial inherited input is the [Euclidean tangent adoption](../../critical-3d-ising-conformal-limit-2/msg/euclidean-tangent-adoption-review.md), which records its primary theorem at commit `310a201e41443893bdcdaf640c5eebd1eaa7b2d3`. It gives strong Schwartz-dual tightness, mixed-moment uniform integrability, and Euclidean invariance for susceptibility-normalized and comparable positive-smear normalized tangents. A tangent covariance is a nonnegative radial tempered measure of the form

\[
C=c_0\delta_0+k(z)\,dz,\qquad k\ge0,
\tag{2}
\]

with \(k\) locally integrable. No contact exclusion is assumed here.

The previous [normalization flow](../../critical-3d-ising-conformal-limit/work/normalization-flow.md) already proves the positive ratio bounds, the two-scale regular-variation reduction, and the need for a separate constant amplitude. The [axial route](../../critical-3d-ising-conformal-limit-2/msg/scale-conformal.md) already proves axial pure power equivalent to the complete Riesz covariance target, and the corresponding transfer-spectrum threshold equivalence. Those are not claimed as new results here.

Native inputs are axial monotonicity, MMS comparison, \(c n^{-2}\le q_n\le Cn^{-1}\), and critical bubble divergence. They are available in [Duminil-Copin–Panis, equations (1.6)–(1.7), footnote 1, and Theorem 1.8](https://arxiv.org/html/2404.05700v2). The positive axial transfer representation is inherited from the source-scoped [axial route](../../critical-3d-ising-conformal-limit-2/msg/scale-conformal.md#spectral-threshold-equivalence). The exponent's existence is not among these inputs.

## Gaussian determination

Write \(Q_N(f,g)=\mathbb E X_N(f)X_N(g)\). The following are equivalent:

1. \(Q_N(f,g)\) has a limit for every real Schwartz pair \(f,g\).
2. \(V(2N)/V(N)\) and \(V(3N)/V(N)\) have limits.
3. For some real \(\kappa\), \(V(\lambda N)/V(N)\to\lambda^{2\kappa}\) for every \(\lambda>0\).

Every limit in item 2 is automatically finite and positive. When these conditions hold,

\[
\frac94\le\kappa\le\frac52,\qquad p=6-2\kappa\in[1,3/2],
\tag{3}
\]

and

\[
Q_N(f,g)\longrightarrow
\frac1{J_p}\iint f(x)g(y)|x-y|^{-p}\,dx\,dy,
\quad
J_p=2^{4-p}\pi^{5/2}\Gamma\left(\frac{3-p}{2}\right).
\tag{4}
\]

### Proof

Gaussian variance normalization is comparable to the inherited compact positive-smear normalization. A fixed nonzero compact plateau lying below a constant multiple of \(\psi\) gives one direction by covariance positivity. The inherited uniform Schwartz covariance bound gives the other. Its tightness, moment bounds, and Euclidean tangent conclusion therefore apply to \(X_N\): on a subsequence, also select convergence of the bounded positive ratio of normalizers. No full-sequence convergence of that ratio is required for this transfer.

Set \(\psi_\lambda(x)=\psi(x/\lambda)\). The exact identities are

\[
Q_N(\psi_\lambda,\psi_\lambda)=\frac{V(\lambda N)}{V(N)},\qquad
\frac{V(\lambda\rho N)}{V(N)}
=\frac{V(\lambda\rho N)}{V(\rho N)}\frac{V(\rho N)}{V(N)}.
\tag{5}
\]

Item 1 implies item 2. For item 2 implying item 3, the same positive ratio bound applies uniformly on compact \(\lambda\)-intervals, including reciprocals. The cocycle gives limits on the dense multiplicative subgroup generated by 2 and 3. The Gaussian weights increase with \(N\), so covariance positivity makes \(V\) nondecreasing. Monotonicity forces the subgroup limit to be one power and extends it, by upper and lower squeezing, to every \(\lambda>0\). This is the inherited two-scale argument; it uses no field-law uniqueness.

The infrared estimate gives \(V(N)\le CN^5\), hence \(2\kappa\le5\). The Gaussian plateau and MMS give \(q_n\le Cn^{-6}V(n)\). If \(2\kappa<9/2\), regular variation supplies a power upper bound on \(q_n\) with exponent strictly larger than \(3/2\). MMS and shell counting would then make the critical bubble finite. This proves (3).

The new step is item 3 implying item 1. Take any field-law subsequential limit, with radial covariance measure \(C\) as in (2). Mixed-moment convergence and (5) imply

\[
Q(\psi_\lambda,\psi_\lambda)=\lambda^{2\kappa}.
\tag{6}
\]

Gaussian convolution evaluates the left side exactly:

\[
\pi^{3/2}\lambda^3\int e^{-|z|^2/(4\lambda^2)}\,dC(z)
=\lambda^{2\kappa}.
\tag{7}
\]

Push \(C\) forward by \(z\mapsto u=|z|^2\), obtaining a locally finite measure \(\rho\). Put \(\alpha=\kappa-3/2=(3-p)/2>0\). With \(s=(4\lambda^2)^{-1}\), (7) becomes

\[
\int_0^\infty e^{-su}\,d\rho(u)
=\pi^{-3/2}2^{-2\alpha}s^{-\alpha}.
\tag{8}
\]

Uniqueness of the Laplace transform identifies

\[
d\rho(u)=\frac{\pi^{-3/2}2^{-2\alpha}}{\Gamma(\alpha)}
u^{\alpha-1}\,du.
\tag{9}
\]

Uniqueness can be reduced to finite measures by damping both candidates by \(e^{-s_0u}\); their transforms agree at every positive argument. Rotational invariance then identifies \(C=J_p^{-1}|z|^{-p}dz\). Equation (9) excludes \(c_0\delta_0\) as a conclusion, rather than assuming it away. The normalization constant follows either by polar integration or by (7) at \(\lambda=1\).

Every field-law tangent has the same covariance. Tightness and uniform mixed-moment integrability then imply full covariance convergence, proving (4). This last step does not identify the higher moments or the limiting law.

### Constant amplitude

For fixed \(p\in(0,3)\), the single scalar condition

\[
\boxed{\frac{V(N)}{N^{6-p}}\longrightarrow v\in(0,\infty)}
\tag{10}
\]

is equivalent to the full Schwartz second-moment target at exponent \(\Delta=p/2\), with

\[
c=\sqrt{J_p/v}.
\tag{11}
\]

Sufficiency follows from (3)–(4); in this model the hypothesis automatically restricts \(p\) to \([1,3/2]\). Necessity is simply the target covariance evaluated at \(\psi,\psi\). Thus all angular and contact questions at second order are already discharged by a scalar Gaussian variance asymptotic, conditional on the inherited tangent theorem.

This does not make regular variation imply (10). For \(V(N)=N^{2\kappa}L(N)\), the scalar \(L(N)\) still must converge to a finite positive value.

## Axial amplitude certificate

This subsection uses only the native monotonicity and positivity of \(q_n\), not the Euclidean tangent theorem. Fix \(p>0\), put \(v_n=n^{-p}\), and for \(n\ge2\) define

\[
e_p(n)=n^2\left[
\frac{q_{n+1}-2q_n+q_{n-1}}{q_n}
-\frac{v_{n+1}-2v_n+v_{n-1}}{v_n}
\right].
\tag{12}
\]

This is an original-lattice observable at three neighboring axial separations. The reference term satisfies

\[
n^2\frac{v_{n+1}-2v_n+v_{n-1}}{v_n}
=p(p+1)+O_p(n^{-2}).
\tag{13}
\]

Consequently replacing that reference term by \(p(p+1)\) does not change logarithmic absolute summability.

**Certificate.** If

\[
T_N:=\sum_{n>N}\frac{|e_p(n)|}{n}<\infty
\quad\text{for one, hence every, sufficiently large }N,
\tag{14}
\]

then \(q_n\sim A n^{-p}\) for some \(A\in(0,\infty)\). More precisely, whenever \(T_N\le1/2\),

\[
\left|\log\frac{A}{N^pq_N}\right|\le2T_N.
\tag{15}
\]

For the target's candidate range \(1<p<3/2\), the inherited axial covariance theorem then gives the full pure-power Schwartz covariance, with \(c=A^{-1/2}\). The strict range here incorporates the inherited endpoint non-Gaussian exclusion; the Wronskian implication itself holds for every \(p>0\).

### Proof

Define the exact discrete Wronskian

\[
W_n=q_{n+1}v_n-q_nv_{n+1}.
\tag{16}
\]

Direct subtraction yields

\[
W_n-W_{n-1}=\frac{q_nv_n}{n^2}e_p(n).
\tag{17}
\]

Since \(0<q_n\le1\) and \(v_n\to0\), \(W_n\to0\). Under (14) the following tail is absolutely convergent, so telescoping (17) gives

\[
W_n=-\sum_{k>n}\frac{q_kv_k}{k^2}e_p(k).
\tag{18}
\]

Put \(a_n=q_n/v_n=n^pq_n\). The exact signed scale increment is therefore

\[
\frac{a_{n+1}}{a_n}-1
=-\frac1{q_nv_{n+1}}
\sum_{k>n}\frac{q_kv_k}{k^2}e_p(k).
\tag{19}
\]

The actual monotonicity \(q_k\le q_n\) for \(k>n\) is useful before estimating the sum. It gives

\[
\left|\frac{a_{n+1}}{a_n}-1\right|
\le(n+1)^p\sum_{k>n}k^{-p-2}|e_p(k)|.
\tag{20}
\]

Sum over \(n\ge N\) and use \(\sum_{n=N}^{k-1}(n+1)^p\le k^{p+1}\):

\[
\boxed{\sum_{n\ge N}\left|\frac{a_{n+1}}{a_n}-1\right|\le T_N.}
\tag{21}
\]

The positive multiplicative sequence \(a_n\) consequently has a finite strictly positive limit. Indeed, once \(T_N\le1/2\), every increment in (21) has absolute value at most \(1/2\), and \(|\log(1+r)|\le2|r|\). Summing proves existence and (15). No previously existing exponent, slowly varying asymptotic, or amplitude is assumed.

If the computable curvature in (12) has \(|e_p(n)|\le Cn^{-\omega}\), then (15) supplies \(q_n=A n^{-p}[1+O(n^{-\omega})]\). If instead the curvature is centered only at \(p(p+1)\), the resulting rate is \(O(n^{-\min(\omega,2)})\), by (13).

### Signed version

For the native transfer-positive sequence, (18) also holds without (14). In fact, \(\Delta^2q_n\ge0\), \(q_n\) is decreasing, and \(\sum_n\Delta^2q_n<\infty\). Thus

\[
\sum_n\left|q_nv_n e_p(n)/n^2\right|
\le\sum_nv_n\Delta^2q_n+\sum_nq_n\Delta^2v_n<\infty.
\tag{22}
\]

Let \(R_n\) denote the right side of (19). It is an explicit tail average of the native curvature, and \(1+R_n=a_{n+1}/a_n>0\). The exact necessary-and-sufficient amplitude condition is convergence to a finite real value of

\[
\sum_{n\ge N}\log(1+R_n).
\tag{23}
\]

Absolute summability (14) is a stronger usable sufficient condition, not a claimed necessity. Equation (23) preserves signed cancellation in the original observable. It is not estimated by the present input.

## Spectral meaning and quantitative gap

Use the actual positive axial transfer measure, with

\[
Q(t)=\int e^{-ts}\,d\mu(s),\qquad Q(n)=q_n,\qquad
d\mu_n(s)=e^{-ns}d\mu(s)/q_n.
\tag{24}
\]

Then the native curvature is exactly

\[
n^2\frac{\Delta^2q_n}{q_n}
=\mathbb E_{\mu_n}\left[2n^2(\cosh s-1)\right].
\tag{25}
\]

Under \(q_n\sim A n^{-p}\), the tilted variable \(ns\) tends to the gamma law with shape \(p\) and unit rate. This follows from

\[
\mathbb E_{\mu_n}e^{-zns}=\frac{Q((1+z)n)}{Q(n)}\longrightarrow(1+z)^{-p},\qquad z>-1,
\tag{26}
\]

where monotonic interpolation extends integer asymptotics to real arguments. A fixed negative \(z\in(-1,0)\) gives the exponential moment bound needed for moment convergence. In particular the limiting second moment is \(p(p+1)\), exactly the centering in (13). The amplitude criterion asks for an integrable approach to this second spectral moment; convergence alone gives no such rate.

For comparison, the unconditional native envelopes only give

\[
0\le n^2\frac{\Delta^2q_n}{q_n}\le C(1+\log n)^2.
\tag{27}
\]

Here is a short derivation. Monotonic interpolation of \(c n^{-2}\le q_n\le Cn^{-1}\) gives the same bounds for \(Q(t)\). If \(U=ns\) under \(\mu_n\), then

\[
\mathbb P(U>u)\le e^{-u/2}\frac{Q(n/2)}{Q(n)}
\le Cn e^{-u/2}.
\tag{28}
\]

Integrating this tail, capped at one, yields \(\mathbb E U^2\le C(1+\log n)^2\). The replacement of \(U^2\) by the expression in (25) costs \(O(n^{-1})\): use \(2(\cosh s-1)-s^2\le Cs^4e^s\) and

\[
\int s^4e^{-(n-1)s}\,d\mu(s)
\le Cn^{-4}Q((n-1)/2)\le Cn^{-5}.
\tag{29}
\]

After multiplication by \(n^2/q_n\le Cn^4\), this gives the stated error. Thus (27) is an unconditional estimate on the exact original curvature. Its logarithmic bound is far from (14).

A slowly varying amplitude shows the scale of the missing improvement. For the illustrative sequence \(q_n=n^{-p}(\log n)^\gamma\), direct differentiation followed by the central-difference remainder gives

\[
e_p(n)=-\frac{(2p+1)\gamma}{\log n}
+O((\log n)^{-2})+O(n^{-2}).
\tag{30}
\]

Hence the defect tends to zero but its logarithmic sum diverges when \(\gamma\ne0\), exactly as required by the nonconstant amplitude. This is an illustration of the criterion, not an asserted Ising asymptotic or a counterexample to the problem.

The inherited Duminil-Copin–Panis lower inequality is already quantified in the [axial route](../../critical-3d-ising-conformal-limit-2/msg/scale-conformal.md#what-the-native-estimate-actually-gives): after insertion of \(q_n\sim A n^{-p}\), its left side grows as a positive constant times \(n^{3-2p}\) throughout \(1<p<3/2\). It becomes increasingly slack there. No bound from that inequality controls the signed curvature in (19), or makes (14) finite.

## Route boundary

The search checked the recent primary sources [Panis, *Mass scaling of the near-critical Ising model in dimensions \(d\ge4\)*](https://arxiv.org/abs/2608.24868) and [Shapoval et al., *Seven- and eight-loop critical exponents of the three-dimensional Ising model*](https://arxiv.org/abs/2607.07776). The first's main mass result has a higher-dimensional hypothesis; the second resums perturbative series. Neither supplies the native three-dimensional amplitude or full-law convergence premise used here.

The current route can therefore target an explicit original-model quantity: the signed, tail-averaged curvature in (19), or the stronger logarithmic summability (14). An estimate on these would resolve the entire two-point normalization after the inherited radial theorem. Independently, the two Gaussian ratios in (5) provide a minimal scalar test for normalized covariance uniqueness. Neither ratio convergence nor curvature summability is currently proved.

Even successful control of these quantities leaves the same higher-order obligations: uniqueness of the full field law, a nonvanishing normalized fourth defect or another non-Gaussian witness, and special-conformal covariance of all separated even-point functions. The inherited normalized tangents already carry Euclidean invariance, reflection positivity, clustering, and separated regularity at their stated scope. No new implication from covariance uniqueness to the missing higher-order assertions is claimed.
