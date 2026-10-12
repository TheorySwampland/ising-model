# Small geometric cuts under the target Gaussian variance scale

Ising 3.3.1; GBC-v1 author manuscript; 2026-10-12 UTC. Sole new-proof author: /root. The source-preparation task given to peer_audit_b concerned only old published Gaussian, original-root and pool contracts. No candidate formula, outline, geometry proof or parameter was supplied to that agent before this manuscript's separate freeze. Root also authored the earlier frozen CB candidate; that authorship is not an independent review of CB.

There is a conditional obstruction to the collective boundary-covariance certificate. On the unchanged original current and NS law, an elementary Gaussian boundary estimate bounds the certificate across an actual hole cut by its edge count and the original raw root's Gaussian mass. If V_R=o(R^5), every fixed-size geometric-cut certificate tends to zero, uniformly in the actual permitted bounded selectors, every pool gate and the source-distance cutoff. Bounded second moments under the original target's pure-power normalization with Delta_sigma>1/2 already imply this additional variance hypothesis.

The variance hypothesis is not proved here for the actual critical model. The conclusion is an upper bound for this covariance certificate, not for the actual boundary-hit integral or the original response. The original non-Gaussian conformal-limit problem remains OPEN.

## 1. Original experiment and the exact object bounded

Use the prescribed infinite-volume free, zero-field, nearest-neighbor critical Ising state on Z^3. For real R>=1 retain
\[
 w_R(z)=e^{-|z|_2^2/(2R^2)},\quad W_R=\sum_z w_R(z),\quad
 F_R(z)=(G*w_R)(z),\quad \lambda_R=F_R(0),\quad
 V_R=\sum_z w_R(z)F_R(z),\quad q_R=\lambda_R^2/V_R .
 \tag{GBC1}
\]
The original P_R draws the two independent ordered physical pairs under pi_R(a,b)=w_R(a)w_R(b)G(a,b)/V_R and has generating currents with sources (a triangle b, empty). K is the full finite positive-union component of the physical generating root a. Both internal integer arrays, all double-zero boundary answers and all four physical marks are retained in the original complete-root disintegration. The second target pair integrates to one only in the unselected root moments below. There is no re-rooting, IIC replacement or new source prior.

Keep the actual completed NS pool E and BCR/FCB's permitted j=j^chi or j^min, including their original restrictions, with 0<=j<=B for a fixed B. Put
\[
 X_R=W_E/\lambda_R,\qquad
 Z_\Lambda=jX_R1_{\{X_R\le\Lambda\}},\quad
 0<\Lambda\le\infty,\qquad
 \|X_R\|_{L^2(P_R)}\le c_p:=\sqrt2/p_D,\quad
 p_D=\tanh^2\beta_c .
 \tag{GBC2}
\]
The last bound is the old original-law pool budget, explicitly retained in NB7 and FCB20. It does not require a selected padding argument. None of the quantities is divided by the selected mass.

For any actual induced side L, finite boundary set A contained in L and nonnegative summable analytical weight f on L, define
\[
 Q_L^+(A;f)=
 \sup_{\substack{a_u\ge0,\ u\in A\\a\ne0}}
 \frac{\operatorname{Cov}_{\mu_L}(M_f,M_a)}
      {\sqrt{\operatorname{Var}_{\mu_L}(M_a)}} ,
 \qquad Q_L^+(\varnothing;f)=0 .
 \tag{GBC3}
\]
Here mu_L is the original-temperature free spin law on that induced side. This repeats CB's unsquared collective quotient, not FCB's sum of sitewise squared projections. Nonnegative coefficients and GKS give Var(M_a)>=sum a_u^2>0. On the simplex sum a_u=1 the quotient is continuous; its supremum equals the supremum on a countable dense set and is measurable.

Set H_K=Z^3 minus K, A(K)=partial_out K, and f_(K,r)(z)=w_R(z)1_{z not in K+[-r,r]^3}, for an integer r>=0. For a finite S contained in H_K put T=H_K minus S, Gamma=partial_(H_K)S, and A_L=A(K) intersect L. Define
\[
 \mathscr Q_{R,t,r}(K)=\frac1{V_R}
 \sup_{\substack{S\subset H_K\ {\rm finite}\\|\partial_{H_K}S|\le t}}
 Q_S^+(A_S;f_{K,r})\,Q_T^+(A_T;f_{K,r}),
 \qquad t\ge0.
 \tag{GBC4}
\]
Restrictions of f to the indicated side are understood. Empty sides give zero. The supremum is over a countable family; Gamma is specified before the exterior physical graph is sampled. It counts no edge from S to K. All root, source and pool objects remain those in GBC1–2.

The main quantitative conclusion is
\[
 \boxed{\quad
 E_{P_R}[Z_\Lambda\mathscr Q_{R,t,r}]
 \le Bc_p\min\left\{\frac12,\
   \sqrt{2C_0\,R q_R\left(6+\frac t{\lambda_R}\right)}\right\},
 \qquad C_0=1+\sqrt{\pi/2}.
 \quad}
 \tag{GBC5}
\]
It holds at every real R>=1 and every finite real t>=0, uniformly in r, the gate and the permitted selector. Its proof uses no assumption on a critical power exponent.

## 2. An elementary lattice Gaussian boundary estimate

Let z_R=sum_{n in Z}exp(-n^2/(2R^2)), nu_R(n)=exp(-n^2/(2R^2))/z_R, and H_R(k)=sum_{n<=k}nu_R(n). For every integer k,
\[
 H_R(k)(1-H_R(k))
 \le C_0R\min\{\nu_R(k),\nu_R(k+1)\}.
 \tag{GBC6}
\]
For k>=0, write n=k+1+m in the upper tail. Since (k+1+m)^2>=(k+1)^2+m^2,
\[
 1-H_R(k)
 \le \nu_R(k+1)\sum_{m\ge0}e^{-m^2/(2R^2)}
 \le \nu_R(k+1)\left(1+R\sqrt{\pi/2}\right)
 \le C_0R\nu_R(k+1).
\]
The integral bound uses that the summand decreases on [0,infinity). Multiply by H_R(k)<=1. The smaller endpoint mass is nu_R(k+1) in this case. For k<=-1, reflection n to -n gives the same argument for H_R(k), with smaller endpoint mass nu_R(k). This includes k=0 and k=-1; no central edge is excluded.

Let mu_R be the deterministic probability w_R/W_R=nu_R tensor nu_R tensor nu_R on Z^3. For any vertex set D, use independent X,Y with this product law. Replace the coordinates of X by those of Y one at a time. Within each coordinate replacement, walk along the integer interval between its endpoints. The triangle inequality for 1_D bounds its endpoint difference by the number of boundary edges crossed by these three coordinate paths.

At a specified coordinate line, the other two coordinates still have their independent nu_R laws. The probability that the replaced coordinate crosses the edge from k to k+1, in either direction, is exactly 2H_R(k)(1-H_R(k)). Thus GBC6 and Tonelli give
\[
 \begin{split}
 2\mu_R(D)(1-\mu_R(D))
 &=E|1_D(X)-1_D(Y)|\\
 &\le \frac{2C_0R}{W_R}
       \sum_{\{x,y\}\in\partial_{\mathbb Z^3}D}
                  \min\{w_R(x),w_R(y)\}.
 \end{split}
 \tag{GBC7}
\]
This is a computation under a deterministic product Gaussian measure used for geometry only. It introduces no probabilistic comparison of that product measure with Ising or current variables. If the boundary sum is infinite the bound remains valid by Tonelli; the application below has finite D and boundary.

For 0<=p<=1, min(p,1-p)<=2p(1-p). Multiplying GBC7 by W_R therefore proves
\[
 \min\{W_R(D),W_R(D^c)\}
 \le 2C_0R
       \sum_{\{x,y\}\in\partial_{\mathbb Z^3}D}
                  \min\{w_R(x),w_R(y)\}.
 \tag{GBC8}
\]
No Euclidean isoperimetric theorem, continuum approximation or unproved discrete Gaussian functional inequality is an input.

## 3. Keeping the edges to the actual hole

For a finite S contained in H_K, its full lattice boundary is the disjoint union of Gamma=partial_(H_K)S and the edges from S to K. On Gamma each minimum weight is at most one. Each vertex of K is incident to at most six edges, and the minimum along an edge to K is at most the weight of its K endpoint. Consequently, if |Gamma|<=t,
\[
 \sum_{\partial_{\mathbb Z^3}S}\min(w_R(x),w_R(y))
 \le t+6W_R(K),\qquad
 \min\{W_R(S),W_R(T)\}
 \le 2C_0R\bigl(t+6W_R(K)\bigr).
 \tag{GBC9}
\]
For the second inequality use T contained in S^c and then GBC8. The term 6W_R(K) is essential. A cavity screened by K can have zero actual exterior cut and large depth; GBC9 does not discard that boundary or assert a deterministic diameter bound. The additional edges are used only in this analytic upper estimate; the true paid closing cut remains Gamma.

Let v_L=Var_(mu_L)(M_(f_(K,r))) for L=S,T. Cauchy gives (Q_L^+)^2<=v_L. Domain GKS, f_(K,r)<=w_R and GM5's exact homogeneous bound F_R<=lambda_R give
\[
 v_L\le\sum_{z\in L}w_R(z)F_R(z)
       \le\lambda_R W_R(L),\qquad v_S+v_T\le V_R .
 \tag{GBC10}
\]
The last inequality follows by adding the two within-side sums and comparing their nonnegative terms with the full original covariance sum. Fourier positivity is used only for the already constructed homogeneous G, not for a random hole covariance.

It follows that Q_S^+Q_T^+/V_R<=1/2. Also,
\[
 \begin{split}
 \left(\frac{Q_S^+Q_T^+}{V_R}\right)^2
 &\le\frac{v_Sv_T}{V_R^2}
 \le\frac{\min(v_S,v_T)}{V_R}\\
 &\le\frac{\lambda_R}{V_R}\min\{W_R(S),W_R(T)\}.
 \end{split}
\]
Take the supremum over exactly the finite cuts in GBC4, using GBC9. This yields the pointwise estimate
\[
 0\le\mathscr Q_{R,t,r}(K)
 \le\min\left\{\frac12,\
       \sqrt{\frac{2C_0R\lambda_R}{V_R}
                    \bigl(t+6W_R(K)\bigr)}\right\}.
 \tag{GBC11}
\]
This proof would also upper-bound the same quotient with other finite anchor subsets. It makes no claim about a supremum over realized exterior clusters or a graph-dependent separator chosen after that graph is observed.

## 4. The original unshifted root first moment

The diagonal i=j=z of the old fixed-source GM6 identity, including all physical collisions, gives
\[
 P^{a\triangle b,\varnothing}(z\in K_a)
       =\frac{G(a,z)G(z,b)}{G(a,b)}.
 \tag{GBC12}
\]
Indeed B_(K_a)(z,z)=1_{z in K_a}; the two left terms of GM6 coincide and its two right terms also coincide. Division by two gives GBC12, including a=b and z equal to a source. This uses the original finite complete-root law and its credited fixed-source passage, not the IIC one-point formula in GM4.

Multiply GBC12 by the original pi_R(a,b) and sum the retained generating marks. The independent target prior and ordinary completion kernel each have total mass one for this unselected observable. The original normalizer V_R remains:
\[
 P_R(z\in K)=\frac{F_R(z)^2}{V_R},\qquad
 E_{P_R}W_R(K)
 =\frac1{V_R}\sum_z w_R(z)F_R(z)^2
 \le\lambda_R .
 \tag{GBC13}
\]
The last inequality uses F_R<=lambda_R and sum w_RF_R=V_R. All sums are nonnegative, and the full Gaussian observer is summable. The equality is for an observer at the original fixed origin, not a Gaussian translated to the sampled root. Only the final first-moment upper bound is used below; no complete-component equality is inferred from cylinder convergence alone.

Now Z_Lambda<=BX_R. Apply Cauchy on the same original P_R, using the actual pool bound in GBC2 and GBC11–13:
\[
 \begin{split}
 E[Z_\Lambda\mathscr Q_{R,t,r}]
 &\le B\|X_R\|_2\,\|\mathscr Q_{R,t,r}\|_2\\
 &\le Bc_p\sqrt{
     \frac{2C_0R\lambda_R}{V_R}
                  \bigl(t+6E W_R(K)\bigr)}\\
 &\le Bc_p\sqrt{2C_0 Rq_R(6+t/\lambda_R)}.
 \end{split}
 \tag{GBC14}
\]
The other half of GBC5 follows from mathscr Q<=1/2 and E X_R<=c_p. The selected weight and its correlation with K have not been replaced by a product of independent means; Cauchy is precisely the fee paid for that dependence.

## 5. The additional scale balance and what the original target implies

Since lambda_R>=w_R(0)G(0)=1, GBC5 implies, on any specified unbounded family satisfying Rq_R->0,
\[
 E_{P_R}[Z_{\Lambda_R}\mathscr Q_{R,t,r_R}]
       \longrightarrow0
       \quad\hbox{for every fixed finite }t .
 \tag{GBC15}
\]
The convergence is uniform in the original gates, r_R and permitted selectors with the same B. More generally finite t_R may vary if Rq_R(6+t_R/lambda_R)->0. The old statement q_R->0 alone does not pay this additional balance, and a bound q_R<=C/R gives only boundedness of Rq_R.

Here is a sufficient variance condition using the very same source. Completing a square gives, for every z in Z^3,
\[
 (w_R*w_R)(z)=e^{-|z|_2^2/(4R^2)}
      \sum_{x\in\mathbb Z^3}e^{-|x-z/2|_2^2/R^2}
 \ge c_G R^3 w_R(z),\qquad c_G=e^{-3/4}/8 .
 \tag{GBC16}
\]
To verify the lower bound, in each coordinate choose all integers within distance R/2 of z_i/2. An interval of length R contains at least floor(R) integers, and floor(R)>=R/2 for R>=1. The resulting box contains at least R^3/8 lattice points, each with exponential weight at least e^{-3/4}. Also e^{-|z|^2/(4R^2)}>=w_R(z). This proves GBC16 at every real R>=1 with its displayed constant.

Translation invariance and Tonelli give V_R=sum_zG(z)(w_R*w_R)(z). Hence
\[
 V_R\ge c_G R^3\lambda_R,\qquad
 Rq_R\le \frac{\lambda_R}{c_G R^2}
       \le\frac{V_R}{c_G^2R^5}.
 \tag{GBC17}
\]
In particular V_R=o(R^5) suffices for GBC15.

The fixed original target requires, for some fixed c>0 and Delta_sigma>1/2, finite limiting second moments of Phi_a(g) for the real Schwartz function g(x)=exp(-|x|^2/2). With a=1/R its exact lattice variance is c^2 R^{-6+2Delta_sigma}V_R. Even boundedness of those second moments, a weaker assumption than their required convergence, implies
\[
 V_R=O(R^{6-2\Delta_\sigma})=o(R^5),
 \qquad Rq_R=O(R^{1-2\Delta_\sigma})\longrightarrow0 .
 \tag{GBC18}
\]
Thus the original target, if true, is incompatible with a positive fixed-t liminf of this collective covariance certificate. This is a conditional implication from the target, not a proof of its normalization, exponent or moment convergence. No pointwise power law for G is assumed or derived.

## 6. Closing costs and the precise route consequence

CB's finite-spin probe converts GBC4 into a sufficient lower certificate for the actual mixed response, with coefficient
\[
 L_R(t,r,\Lambda)=p_D^2p_1^2c_\tau^2
     a_{\beta_c}(t)\,
     E_{P_R}[Z_\Lambda\mathscr Q_{R,t,r}],\quad
 a_{\beta_c}(t)=\frac{e^{-2\beta_ct}}{2\cosh^2(\beta_ct)},
 \quad p_1=1-e^{-2\beta_c}.
 \tag{GBC19}
\]
Here a fixed 0<tau<sqrt(2log2) gives c_tau=tau(2-exp(tau^2/2))>0. This equation names the displayed lower certificate only; the proof of GBC5 does not require CB's lower-bound theorem. CB's complete proof and separate review govern adoption of that lower-bound direction.

Under Rq_R->0 the value in GBC19 tends to zero for every deterministic finite-valued t_R>=0, even if t_R is neither bounded nor convergent, and uniformly in r_R and the gate. For a fixed T>0, scales with t_R<=T are bounded by GBC5 with T and therefore tend to zero. On the remaining scales use E Z mathscr Q<=Bc_p/2 and a_(beta_c)(t_R)<=a_(beta_c)(T). Taking limsup and then T to infinity proves the claim. The same argument applies to the uncolored k_(beta_c)(t)=exp(-beta_ct)/cosh^2(beta_ct) multiplier. It does not prove an unmultiplied growing-t limit without the balance stated after GBC15.

FCB and CB specify a geometric cut before integrating the exterior. Their covariance quotients are sufficient lower bounds inside that integral. The vanishing of the displayed lower quantity does not upper-bound U_far, Xi, the actual full-pool mixed response J, or its optimal predictor. Graph-dependent component separators, exact joint boundary-hit mass, the real source-response and P60.28 attachment fees retain their original unresolved requirements.

BCV's earlier all-real vanishing theorem concerned FCB's different product of sitewise squared projection masses, without the extra variance hypothesis. Neither theorem is substituted for the other. The new point is the explicit Gaussian geometry fee for the collective quotient, including the edges incident to K and their original unselected first moment, and its incompatibility with a positive fixed-cut certificate under the target's own second-moment scale.

## 7. Limit order, sources and contribution limits

GM5–6 and NB7 are used through their exact complete main/review contracts. GM5 supplies the homogeneous Gaussian convolution ceiling; the diagonal of GM6 supplies GBC12 with all repeated labels. NB7 records the actual unselected pool L2 estimate. FCB fixes the original full-root field, real cut and actual selectors; the separately frozen CB object identifies the collective certificate. Original input/problem.md is read directly for the target implication. These are separate sources with their original credit; no IIC mass bound or current law is imported into GBC13 by analogy.

First use the existing fixed-source complete integer-current construction and finite-hole free spin laws. Restore the full summable Gaussian source at each fixed real R. The deterministic Gaussian boundary calculation takes place on the full lattice at that R, while domain GKS bounds the actual induced sides by the already constructed homogeneous state. All moment sums use nonnegative terms or the deterministic bound W_R(K)<=W_R. The actual complete NS selectors are evaluated in that law; no finite-volume continuity of cap or equality thresholds is asserted.

The inequalities are uniform over the countable finite cuts only after each fixed-domain covariance comparison is valid. The original complete-root K is finite almost surely under the adopted fixed-source construction. Subsequent R, r_R, gates and t_R may vary exactly as stated; no growing cut is interchanged with an outer-volume limit. Zero B or selected mass gives zero unnormalized quantities. No probability is normalized at zero mass.

The bounded overlap check concerns the listed old root/cut and Gaussian-source files. Gaussian square completion and an R^3 lambda_R lower comparison already occur in old source contracts; GBC16 includes its own elementary constant and does not claim a new overlap mechanism. The source-preparation map was received after the new geometry argument had been written, and is not a substitute for a missing proof. This is not a repository-wide or literature-wide novelty claim. All new derivations above were written analysis. Tools were used for read-only source retrieval and inspection, actual clocks, and self-written text/JSON/byte metadata; no mathematical program, enumeration, simulation, CAS, formal checker or received helper was run. Peer files and older frozen candidates remain unchanged. A complete noncontributor review and actual author reception are required before this new manuscript is adopted as reviewed work.
