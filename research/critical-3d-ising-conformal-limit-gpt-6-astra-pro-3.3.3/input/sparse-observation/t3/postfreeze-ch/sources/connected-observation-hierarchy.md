# Connected observation hierarchy: component reduction and the first source cumulant gap

Unit: Ising 3.3.6. Date: 2026-10-09, Asia/Shanghai. Developer: query-bridge contributor. Complete nonparticipant review: **PASS**. This file is separate from the frozen weak-observation batch.

The first result is an exact reduction of the desired even-posterior estimate to connected physical components. The next result differentiates the actual Gaussian posterior one level beyond its reviewed covariance flow. Its initial cubic correction is nonpositive. At the following order, a specific connected source tensor appears. A dimension-independent bound for that tensor has not been proved here. All expansions below are fixed-experiment statements, not uniform remainder estimates.

## 1. Exact reduction over physical components

Consider a finite free zero-field ferromagnetic Ising graph, and let \(V_b\) be its connected components after zero-coupling edges are deleted. Write the nonnegative source as
\[
X=\sum_b X_b,\qquad X_b=\sum_{x\in V_b}w_x\sigma_x,\qquad
C_b=EX_b^2,\quad C=\sum_bC_b>0,\quad p_b=C_b/C.
\tag{CH1}
\]
If \(C_b=0\), then \(X_b=0\) almost surely. At this scope \(C_b\ge\sum_{x\in V_b}w_x^2\), so this means all source weights on that component vanish. Such components are omitted from the source sums below. Observing them independently has no effect on the source posterior.

Original spin components are independent and centered. Thus
\[
EX^4=\sum_bEX_b^4+6\sum_{b<a}C_bC_a,\qquad
\boxed{\delta=\sum_b p_b^2\delta_b},
\quad
\delta_b=\frac{3C_b^2-EX_b^4}{2C_b^2}.
\tag{CH2}
\]
For two independent original replicas and \(q=\sigma\tau\), conditioning on all \(q\) preserves the product disintegration over components. Simultaneous spin flip of both replicas within each component preserves its conditional law. Therefore
\[
E(X_b\mid q)=E(Y_b\mid q)=0
\]
and every cross-component conditional quadratic term vanishes. For the original even and odd allocation variables,
\[
m=E[(X^2+Y^2)/(2C)\mid q],\qquad d=E(XY/C\mid q),
\]
this proves
\[
\boxed{m=\sum_b p_bm_b,\qquad d=\sum_b p_bd_b.}
\tag{CH3}
\]
The component definitions use \(C_b\), with \(Em_b=1\) and \(Ed_b=0\).

Fix a finite observation window and deterministic coordinate strengths. Either independent BSC coordinates or independent Gaussian observation paths act separately on the physical components. The actual base output law factors across components, and the posterior expectation of each component source function depends only on that component's outputs. The global source-tilted output need not factor. Hence
\[
\boxed{
V_m(t)=\sum_b p_b^2V_{m_b}(t),\qquad
Ed_t^2=\sum_b p_b^2Ed_{b,t}^2,\qquad
\mathcal D(t)=\sum_b p_b^2\mathcal D_b(t).
}
\tag{CH4}
\]
Here \(\mathcal D=Ed_t^2-V_m(t)\). These statements use the actual output measure, not its unweighted likelihood reference.

Let \(s_i=(EX\sigma_i)^2/C\), and \(s_i^{(b)}=(EX_b\sigma_i)^2/C_b\) on a positive-source component. Independence gives
\[
s_i=p_b s_i^{(b)}\quad(i\in V_b),\qquad c=G\circ G=\bigoplus_b c_b.
\]
Consequently, for any strengths \(u\),
\[
\|D_ucD_u\|_{\rm op}=\max_b\|D_{u_b}c_bD_{u_b}\|_{\rm op},
\qquad
\boxed{A(u)=\sum_b p_b^2A_b(u_b).}
\tag{CH5}
\]
Strengths on zero-source components contribute zero to \(A\) and do not affect (CH4).

For the source-adapted choice, the scale \(p_b\) cancels:
\[
u_i^2=\frac{s_i}{(cs)_i}
=\frac{s_i^{(b)}}{(c_bs^{(b)})_i},
\qquad
A_{\rm ad}=\sum_b p_b^2A_{{\rm ad},b}.
\tag{CH6}
\]
As usual, zero-response coordinates are assigned zero strength. In a component with \(C_b>0\), every vertex has positive response: a positive-coupling path to a vertex of positive source weight has positive correlation, for instance by reducing to that path using ferromagnetic monotonicity. Thus \(A_b=0\) means every observed strength there is zero, and then \(V_{m_b}(t)=0\).

For \(A>0\), (CH4)–(CH5) express \(V_m(t)/(t^2A)\) as a convex combination of the component ratios with weights \(p_b^2A_b/A\). Therefore a uniform even-posterior estimate on connected graphs implies the identical estimate on all finite graphs, both for general admissible strengths and for the source-adapted choice. Any violation on a disjoint union would already occur on one of its positive-source connected components. This is a reduction of the proposed estimate, not a proof of it.

## 2. Actual Gaussian posterior and notation

Now work in one fixed actual finite experiment; connectedness is not needed for the formulas. Put \(Z_i=u_iq_i\) on the finite observation set \(I\), and observe
\[
dO_i(t)=Z_i\,dt+dB_i(t).
\]
The innovations \(W_i\) are independent Brownian motions in the observation filtration. Since \(Z_i^2=u_i^2\) is constant, the conditional law of \(q\) is its actual base law tilted by \(\exp(O(t)\cdot Z)\); the usual time-dependent quadratic likelihood factor is independent of \(q\).

Use the finite-dimensional exponential-family functions
\[
\psi(h)=\log E e^{h\cdot Z},\qquad
F(h)=\frac{E[m e^{h\cdot Z}]}{E e^{h\cdot Z}}.
\]
At \(h=O(t)\), define
\[
z_i=\partial_i\psi,\quad
R_{ij}=\partial_{ij}\psi,\quad
T_{ijk}=\partial_{ijk}\psi,\quad Q_{ijkl}=\partial_{ijkl}\psi,
\]
\[
b_i=\partial_iF,\quad H_{ij}=\partial_{ij}F,\quad
J_{ijk}=\partial_{ijk}F,\quad L_{ijkl}=\partial_{ijkl}F.
\tag{CH7}
\]
Thus \(H=\operatorname{cum}_t(m,Z_i,Z_j)\), and \(L=\operatorname{cum}_t(m,Z_i,Z_j,Z_k,Z_l)\), with all cumulants under the actual posterior. These include repeated indices. In particular \(L\) is not the raw fourth Fourier numerator coefficient.

All posterior derivatives of fixed order are bounded for the fixed finite experiment, since \(m\) and all \(Z_i\) are bounded. This justifies Itô calculations, differentiation of expectations, and the finite-order right Taylor expansions at zero. Constants in higher-order remainder bounds may depend on the experiment.

## 3. Exact next-level evolution

The identities \(Z_i^2=u_i^2\) give
\[
\partial_{ii}F=-2z_i\partial_iF.
\]
Differentiating this identity and using \(dO=dW+z\,dt\) yields the general source-derivative recursion
\[
dF_I=\sum_jF_{I,j}\,dW_j
-\sum_{\varnothing\ne A\subseteq I}\sum_j
 \psi_{j,A}\,F_{j,I\setminus A}\,dt.
\tag{CH8}
\]
Here \(I\) in (CH8) is a labelled list of derivative positions, so subsets retain their multiplicities. It is distinct from the fixed observation set. For the empty list, the drift sum is empty.

In particular the reviewed equation \(db=H\,dW-Rb\,dt\) is recovered, and the next equation is
\[
\boxed{
dH_{ij}=\sum_kJ_{ijk}\,dW_k
-\left[(RH+HR)_{ij}+\sum_kT_{ijk}b_k\right]dt.
}
\tag{CH9}
\]
Likewise the conditional covariance obeys
\[
dR_{ij}=\sum_kT_{ijk}\,dW_k-(R^2)_{ij}\,dt.
\]
Its derivation follows by differentiating
\(\psi_{ii}=u_i^2-z_i^2\) twice and applying the same generator. These equations keep the posterior cumulants; no zero-field covariance is substituted after observing the field.

Write
\[
H:T b=\sum_{ijk}H_{ij}T_{ijk}b_k.
\]
For \(V(t)=\operatorname{Var}(m_t)\), the already reviewed identity is
\(V''=E\|H\|_{\rm HS}^2-2E(b^TRb)\).
Applying Itô to the two terms gives
\[
\frac{d}{dt}E\|H\|_{\rm HS}^2
=E\{\|J\|_{\rm HS}^2-4\operatorname{tr}(RH^2)-2H:T b\},
\]
\[
\frac{d}{dt}E(b^TRb)
=E\{\operatorname{tr}(RH^2)-3b^TR^2b+2H:T b\}.
\]
Consequently
\[
\boxed{
V'''(t)=E\{\|J\|_{\rm HS}^2-6\operatorname{tr}(RH^2)
+6b^TR^2b-6H:T b\}.
}
\tag{CH10}
\]
This identity is valid at the fixed experiment. The terms on its right do not all have a common sign at positive time.

## 4. Initial cubic sign and the fourth derivative

The zero-field allocation law is invariant under \(q\mapsto-q\), and \(m\) is even. Thus
\[
b_0=0,\qquad T_0=0,\qquad J_0=0.
\]
With \(M=R_0=D_ucD_u\) and \(H_0\) as in (CH7), (CH10) gives
\[
\boxed{V'''(0)=-6\operatorname{tr}(MH_0^2)\le0.}
\tag{CH11}
\]
Since \(M\succeq0\), the sign uses only the positivity of a covariance matrix. Under the normalization \(M\preceq I\), the reviewed physical Lebowitz estimate gives \(\|H_0\|_{\rm HS}^2\le4A\), so
\[
-24A\le V'''(0)\le0.
\]
Together with \(V(0)=V'(0)=0\),
\[
V(t)=\frac{t^2}{2}\|H_0\|_{\rm HS}^2
-t^3\operatorname{tr}(MH_0^2)+O_I(t^4).
\tag{CH12}
\]
The remainder is still only a fixed-experiment remainder.

Differentiate (CH10) once more at zero. The four required initial generator values are
\[
\begin{aligned}
\mathcal L\|J\|_{\rm HS}^2\big|_0&=\|L_0\|_{\rm HS}^2,\\
\mathcal L\operatorname{tr}(RH^2)\big|_0
&=-3\operatorname{tr}(M^2H_0^2)-2\operatorname{tr}(MH_0MH_0),\\
\mathcal L(b^TR^2b)\big|_0&=\operatorname{tr}(M^2H_0^2),\\
\mathcal L(H:T b)\big|_0&=\sum_{ijkl}(H_0)_{ij}(Q_0)_{ijkl}(H_0)_{kl}.
\end{aligned}
\]
For the last line, the only surviving term is the quadratic variation between the \(T\) noise, whose coefficient is \(Q_0\), and the \(b\) noise, whose coefficient is \(H_0\). Thus
\[
\boxed{
V''''(0)=\|L_0\|_{\rm HS}^2
+24\operatorname{tr}(M^2H_0^2)
+12\operatorname{tr}(MH_0MH_0)
-6Q_0[H_0,H_0].
}
\tag{CH13}
\]
No Gaussian law for the latent allocation was used.

The overlap cumulant contraction has the exact quadratic-variance expression
\[
Q_0[H_0,H_0]
=\operatorname{Var}(Z^TH_0Z)
-2\operatorname{tr}(MH_0MH_0)
\ge-2\operatorname{tr}(MH_0MH_0).
\]
Using \(0\preceq M\preceq I\) in (CH13) therefore yields the proved upper bound
\[
\boxed{V''''(0)\le\|L_0\|_{\rm HS}^2+48\|H_0\|_{\rm HS}^2
\le\|L_0\|_{\rm HS}^2+192A.}
\tag{CH14}
\]
In particular the sign of an arbitrary overlap fourth cumulant is not assumed.

## 5. The connected source tensor that remains

At zero field, (CH7) expands to
\[
(L_0)_{ijkl}
=E[(m-1)Z_iZ_jZ_kZ_l]
-\sum_{\{a,b\}\subset\{1,2,3,4\}}
 (H_0)_{i_ai_b}M_{i_ci_d},
\tag{CH15}
\]
where \(i_1,i_2,i_3,i_4=i,j,k,l\), and \(c,d\) denote the two complementary derivative positions. There are six terms, including their multiplicities when sites coincide. The first term is a source moment; the whole expression is the connected cumulant. Its cancellation must be retained before taking a squared tensor norm.

An explicit next target is
\[
\|L_0\|_{\rm HS}^2\le K_4 A
\tag{CH16}
\]
with \(K_4\) independent of the intended graph, source, and observation window. This is not proved here, and no actual Ising counterexample to it is given. Such a bound would control the initial fourth derivative through (CH14); it would still not control the positive-time hierarchy or yield the uniform even estimate by itself.

The earlier all-order physical moment bounds do not establish (CH16) by subtracting upper bounds. Cumulant cancellation can be essential even on independent physical components. By (CH3), cumulant multilinearity and independence show that \(L_0\) vanishes unless all four observation indices lie in the same positive-source component; on such a component it equals \(p_b L_0^{(b)}\). Its squared norm therefore tensorizes as
\[
\|L_0\|_{\rm HS}^2=\sum_b p_b^2\|L_0^{(b)}\|_{\rm HS}^2.
\tag{CH17}
\]
The same fact holds for every source cumulant derivative. This is compatible with (CH5), and again reduces the proposed zero-field tensor estimate to connected physical components. It does not bound that connected contribution.

## 6. BSC cubic comparison

There is a parallel fixed-experiment cubic sign for the actual binary channel. Let
\[
(H_0)_{ij}=u_iu_jE[(m-1)q_iq_j],\qquad
K=D_ucD_u,\qquad K_{\rm off}=K-D_u^2.
\]
The diagonal of \(H_0\) is zero because \(q_i^2=1\). In the reviewed likelihood expansion, the even numerator has degrees two, four, and higher, while \(Z_t=1+tZ_2+\cdots\). Walsh orthogonality kills the degree-two/degree-four cross term at cubic order. The remaining contribution is
\(-E_\nu(E_2^2Z_2)\), where
\[
E_2=\sum_{i<j}(H_0)_{ij}\xi_i\xi_j,\qquad
Z_2=\sum_{i<j}K_{ij}\xi_i\xi_j.
\]
Only triangles of three distinct coordinates contribute, giving
\[
\boxed{
V_{\rm BSC}(t)=\frac{t^2}{2}\|H_0\|_{\rm HS}^2
-t^3\operatorname{tr}(H_0^2K_{\rm off})+O_I(t^4).
}
\tag{CH18}
\]
In the actual ferromagnetic source, the entries of \(H_0\) and the off-diagonal entries of \(K\) are nonnegative, so this cubic coefficient is nonpositive. Also
\[
0\le\operatorname{tr}(H_0^2K_{\rm off})
\le\operatorname{tr}(H_0^2K)\le\|H_0\|_{\rm HS}^2\le4A.
\]
The Gaussian cubic coefficient in (CH12) includes the diagonal part of \(M\). The BSC formula does not, because a coordinate appears at most once in its likelihood polynomial. The two channels must not be identified at this order. Neither cubic sign supplies a uniform bound on the next remainder.

## 7. Scope and continuation record

The component reduction is a finite free zero-field result with a fixed observation window and independent coordinate channels. The Gaussian derivative identities hold directly for every fixed bounded even source observable under an actual flip-symmetric allocation law on a finite observation set. Thus they also apply to the already constructed actual critical source at each fixed nonnegative summable source and finite window: its \(m\) is bounded, and the finite-dimensional conditional derivatives are bounded at each fixed order. The physical zero-field moment identities and \(\|H_0\|^2\le4A\) are inherited reviewed inputs. No uniform limit of a growing window is asserted.

The reviewed Gaussian observation flow, especially (GA12)–(GA20), supplies the preceding covariance layer. This manuscript derives the next layer explicitly and does not count that inherited layer as a new result. The [BSC manuscript](../../author/sources/weak-allocation-observation.md) supplies its likelihood convention. The fixed-source and active-source block calibrations motivate keeping the actual denominator; no failed separate-factor estimate is reused as a premise.

Completed here: exact component tensorization, the next actual posterior cumulant recursion, the initial Gaussian cubic sign and fourth derivative, an explicit connected-tensor gap, and the distinct BSC cubic formula. Open: a bound for the connected source tensor in (CH16), control of the positive-time hierarchy, and a scale-independent even-posterior estimate. No higher moment upper bound has been promoted to a cumulant upper bound by subtraction. No graph sweep, repeated tree scan, or numerical test was used.

The coordinator completed the full [nonparticipant review](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/connected-observation-hierarchy-review.md) of (CH1)–(CH18), with verdict **PASS**. One sentence was clarified to specify factorization of the base output law, rather than of the globally source-tilted output; no formula or mathematical argument changed. Following that clarified mathematical freeze, only this review metadata and the header status were updated. The proposed estimate (CH16) remains explicitly unproved.
