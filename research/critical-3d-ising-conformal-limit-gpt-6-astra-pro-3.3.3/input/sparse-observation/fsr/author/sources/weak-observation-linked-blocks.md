# Exact block cancellation in the noisy allocation denominator

Unit: Ising 3.3.6. Date: 2026-10-09, Asia/Shanghai. Developer: query-bridge contributor. Complete nonparticipant review: **PASS**.

This is an actual finite ferromagnetic Ising calibration of two specific failed estimates for the weak binary observation problem. With a fixed original source, the observation covariance remains spectrally normalized while the separate inverse output density and the unweighted squared even numerator grow exponentially in the number of irrelevant physical blocks. The correct posterior cancels those blocks exactly. The example does not contradict the proposed uniform even-mode bound.

## 1. Original physical model and channel

Let the free finite graph be the disjoint union of \(n\ge1\) edges, all with the same positive coupling \(J\), and write
\[
\kappa=\tanh J\in(0,1),\qquad c=\kappa^2.
\tag{LB1}
\]
The original Ising blocks are independent. Take two independent original replicas and their allocation \(q=\sigma\tau\). In block \(b\), label its vertices \(b1,b2\). The allocation moments are
\[
Eq_{b1}=Eq_{b2}=0,\qquad Eq_{b1}q_{b2}=c,
\]
and distinct allocation blocks are independent. Thus the complete allocation covariance is block diagonal with blocks
\[
c_{\rm block}=\begin{pmatrix}1&c\\c&1\end{pmatrix}.
\tag{LB2}
\]

The physical source is supported only on the first edge:
\[
X=\sigma_{11}+\sigma_{12},\qquad
C=EX^2=2(1+\kappa).
\]
It is unchanged as new disjoint edges are added. Direct spin moments give
\[
EX^4=8(1+\kappa),\qquad
\delta=\frac{3C^2-EX^4}{2C^2}
=\frac{1+3\kappa}{2(1+\kappa)}.
\tag{LB3}
\]
Use the same source in the second replica and the original even allocation density
\[
m=E[(X^2+Y^2)/(2C)\mid q].
\]
Because the full original model is a product over its edges, this density depends only on the first allocation block.

Observe all \(2n\) allocation bits through independent binary symmetric channels with
\[
E(\xi_{bj}\mid q)=\sqrt t\,u\,q_{bj},\qquad
u^2=\frac1{1+c},\qquad 0<t<1.
\tag{LB4}
\]
This is exactly the actual channel of the weak-allocation manuscript. On every block the matrix \(D_ucD_u\) has eigenvalues \(1\) and \((1-c)/(1+c)\); hence its full operator norm is one for every \(n\).

The original one-coordinate source coefficients are
\[
s_{11}=s_{12}=s_0=\frac{1+\kappa}{2},
\qquad s_{bj}=0\quad(b\ge2).
\]
The zero values follow from independence and zero spin means in distinct original blocks. Consequently
\[
A=\sum_{bj}u^2s_{bj}^2
=\frac{(1+\kappa)^2}{2(1+\kappa^2)},
\tag{LB5}
\]
also independent of \(n\). This is the uniform row normalization on the complete observation window. The source-adapted convention that sets \(u_i=0\) when \(s_i=0\) would omit these additional outputs; this example does not claim otherwise.

## 2. Output density and even numerator

Let \(\nu\) be the uniform law on all output signs, and put
\[
r=tu^2=\frac{t}{1+c},\qquad z=rc,\qquad
\varepsilon_b=\xi_{b1}\xi_{b2}.
\]
The variables \(\varepsilon_b\) are independent fair signs under \(\nu\). Averaging the block likelihood
\((1+\sqrt r\,\xi_{b1}q_{b1})(1+\sqrt r\,\xi_{b2}q_{b2})\)
gives the exact block output density
\[
Z_b=1+z\varepsilon_b,\qquad
Z_n=\prod_{b=1}^n Z_b.
\tag{LB6}
\]
In particular \(EZ_b=1\) under its uniform output reference, and \(Z_b>0\). The actual output law is \(Z_n\nu\).

Let \(E_n=E[(m-1)L_t(q,\xi)]\) be the even numerator in (WA11), with expectation over the original allocation. The coefficient in the first block is
\[
\ell=E[(m-1)q_{11}q_{12}]
=\frac{\kappa\,\operatorname{Cov}(X^2,\sigma_{11}\sigma_{12})}{C}
=\kappa(1-\kappa).
\tag{LB7}
\]
To verify the last equality directly, \(E(X^2\sigma_{11}\sigma_{12})=2(1+\kappa)=C\), so that the covariance is \(C(1-\kappa)\). The empty coefficient of \(m-1\) vanishes, and its two one-coordinate coefficients vanish by global color reversal. Therefore its complete first-block likelihood average is \(r\ell\varepsilon_1\). Independence of the remaining physical blocks yields
\[
E_n=r\ell\varepsilon_1\prod_{b=2}^nZ_b,\qquad
m_t-1=\frac{E_n}{Z_n}
=\frac{r\ell\varepsilon_1}{Z_1}.
\tag{LB8}
\]
The cancellation is exact at each output transcript. Observing an independent block leaves the original source posterior unchanged.

## 3. Separate factors grow; the actual variance does not

Under the uniform reference, direct two-point averages give
\[
E_\nu Z_n^{-1}=(1-z^2)^{-n},
\qquad
E_\nu E_n^2=(r\ell)^2(1+z^2)^{n-1}.
\tag{LB9}
\]
For every fixed \(\kappa\in(0,1)\) and \(t\in(0,1)\), both quantities grow exponentially with \(n\), although the operator normalization, the source, \(\delta\), and \(A\) are unchanged. In particular neither a uniform bound on \(E_\nu Z_n^{-1}\) nor a bound \(E_\nu E_n^2\le Kt^2A\) with fixed \(K\) can hold at this scope.

The posterior variance must instead be integrated against the actual output law. Using (LB8) and \(E_\nu Z_b=1\),
\[
\begin{aligned}
\operatorname{Var}(m_t)
&=E_\nu\frac{E_n^2}{Z_n}\\
&=(r\ell)^2
 E_\nu\!\left[\frac1{Z_1}\prod_{b=2}^nZ_b\right]
=\frac{(r\ell)^2}{1-z^2}.
\end{aligned}
\tag{LB10}
\]
This is independent of \(n\). For completeness its ratio to the proposed even-mode scale is
\[
\frac{\operatorname{Var}(m_t)}{t^2A}
=
\frac{2\kappa^2(1-\kappa)^2}
{(1+\kappa^2)(1+\kappa)^2
 \left[1-t^2\kappa^4/(1+\kappa^2)^2\right]}.
\tag{LB11}
\]
For fixed \(\kappa\), this remains bounded over \(0<t<1\), uniformly in the number of added blocks. No divergence of the actual even-mode quantity has been demonstrated.

## 4. What this closes, and what it leaves open

The identities explain a concrete obstruction to treating the full unweighted numerator and the inverse density as separate uniformly controlled scalar factors. The physical denominator removes source-independent output likelihoods. A proof for growing observation windows must retain that cancellation, or establish an equivalent estimate for the connected contribution. The all-order zero-field source coefficient bounds remain valid in this model; they do not by themselves make the two separate quantities in (LB9) uniformly bounded.

This example uses a disconnected finite graph with zero couplings between blocks. It is an actual ferromagnetic Ising model, but it is not the homogeneous critical cubic model, a growing smooth bulk source, or a connected-graph counterexample. The additional blocks have exactly zero one-coordinate source coefficients. The source-adapted observation can omit them, as noted above. Accordingly the example only rejects the two stated separate-factor estimates and a direct unweighted Parseval bound at the full admissible-window scope. It does not reject the uniform bound for the correct posterior, the source-adapted bridge, or any claimed critical spatial lower estimate.

The underlying noisy source definitions are those of [weak-allocation-observation.md](weak-allocation-observation.md). No Gaussian-channel result, numerical experiment, or repeated tree scan is used. This calibration was developed independently by the query-bridge contributor; the coordinator requested its preservation after the complete example was communicated and did not provide its proof. The coordinator's complete [nonparticipant review](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/weak-observation-linked-blocks-review.md) of (LB1)–(LB11) passed without mathematical revision. Only review metadata was updated afterward.
