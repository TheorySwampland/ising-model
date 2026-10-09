# A covariance-stationary pinning tangent with the exact Ising endpoint

Unit **Ising 3.3.7**, batch **006**. Date **2026-10-09 UTC**. Author: **root**. Complete proof frozen for nonauthor review; the full original target remains **OPEN**.

This supplement makes one part of the mass issue in [gaussian-cluster.md](gaussian-cluster.md), Section 10.3, concrete. A bounded quadratic correction can remove **every two-point first variation at the Gaussian endpoint**, while retaining the strictly positive normalized fourth-deficit tangent for every nonzero real source and the exact original-coupling hard endpoint. No whole-path criticality or uniform macroscopic four-point lower bound follows. In finite boxes the correction uses that same box's explicit Gaussian covariance; it is not a proposed consistent family of infinite-volume critical Gibbs states at intermediate pinning strength.

## 1. The explicit finite path

Let \(V\) be a finite vertex set, with
\[
 Q=D-J>0,\quad D_{xx}=d_x>0,\quad J_{xy}=J_{yx}\ge0,
 \quad J_{xx}=0,\quad G=Q^{-1},\quad g_x=G(x,x)>0.
 \tag{PT1}
\]
Put
\[
 a_x=g_x^{-1}-1,\qquad
 \tau_x(t)=t+a_x\frac{t}{1+t}
          =\frac{t(t+g_x^{-1})}{1+t},\qquad t\ge0.
 \tag{PT2}
\]
Here \(\tau_x(t)\) denotes a deterministic pinning coefficient, unrelated to the local amplitude score in the separate AC manuscript. Define
\[
 d\widetilde\nu_t(\phi)=\widetilde Z_t^{-1}
  \exp\!\left[-\frac12\phi^TQ\phi
              +t\sum_x\log|\phi_x|
              -\frac12\sum_x\tau_x(t)\phi_x^2\right]d\phi.
 \tag{PT3}
\]
All \(\tau_x(t)\ge0\). The density is integrable for every \(t\ge0\): the original strictly positive quadratic form controls infinity and \(\prod_x|\phi_x|^t\) is locally integrable. At \(t=0\), this is exactly \(N(0,G)\). The additional diagonal correction to the unmodified pinning path is \(a_xt/(1+t)\), bounded in \(t\) for each finite graph, although the pinning itself grows like \(t\).

Writing \(\phi_x=r_x\sigma_x\), the conditional sign law is, for every \(t\),
\[
 \widetilde\nu_t(\sigma\mid r)
 \propto\exp\!\left(\sum_{\{x,y\}}J_{xy}r_xr_y\sigma_x\sigma_y\right).
 \tag{PT4}
\]
Only the radial distribution was changed. The edge couplings in the sign kernel at \(r\equiv1\) remain the exact original \(J\).

## 2. Every covariance has zero first variation

For any vertices \(u,v\in V\), including \(u=v\),
\[
 \boxed{\left.\frac{d}{dt}
        E_{\widetilde\nu_t}\phi_u\phi_v\right|_{t=0}=0.}
 \tag{PT5}
\]
The field is centered by its global sign symmetry at every \(t\), so PT5 is also stationarity of the full covariance matrix to first order. It is not stationarity of that matrix for positive \(t\).

**Proof.** There is a two-sided neighborhood of zero on which the finite integrals can be differentiated. The perturbation of the positive quadratic form is small there; powers \(|\phi_x|^t\), together with fixed powers of their logarithms, are integrable for \(t>-1\). The logarithmic derivative of the unnormalized density at zero is
\[
 U_0(\phi)=\sum_x\left[\log|\phi_x|-\frac{\phi_x^2}{2g_x}\right],
 \tag{PT6}
\]
since \(\tau'_x(0)=g_x^{-1}\).

For \(Z_x=\phi_x/\sqrt{g_x}\), Gaussian regression gives
\[
 E_0[\phi_u\phi_v-G(u,v)\mid\phi_x]
 =\frac{G(u,x)G(v,x)}{g_x}(Z_x^2-1).
\]
For a standard normal \(Z\),
\[
 E[(Z^2-1)\log|Z|]=1,
 \qquad E[(Z^2-1)Z^2/2]=1.
\]
The first identity follows by integration by parts in the half-normal density, or from GC27; the boundary term \(z\log z\) vanishes at zero. Constants are orthogonal to \(Z^2-1\). Thus every summand of
\(\operatorname{Cov}_0(\phi_u\phi_v,U_0)\)
is zero, proving PT5. Equivalently, \(U_0\) is orthogonal to the entire second Gaussian polynomial sector, not merely to the individual coordinate squares. \(\square\)

## 3. The connected four-point insertion survives

For any four vertices, with arbitrary coincidences,
\[
 \boxed{
 \left.\frac{d}{dt}\kappa_{4,\widetilde\nu_t}
            (\phi_u,\phi_v,\phi_w,\phi_z)\right|_{0}
 =-2\sum_{x\in V}
       \frac{G(u,x)G(v,x)G(w,x)G(z,x)}{g_x^2}.}
 \tag{PT7}
\]
For any nonzero real source \(b\), let \(X=b\cdot\phi\), \(V_t=E_tX^2\), and \(D_t=3-E_tX^4/V_t^2\). Then
\[
 \boxed{
 V'_0=0,\qquad
 D'_0=\frac{2}{(b^TGb)^2}
           \sum_x\frac{(Gb)_x^4}{g_x^2}>0.}
 \tag{PT8}
\]

**Proof.** At a Gaussian point, the derivative of a centered four-point cumulant is the expectation of its fourth Wick polynomial against the density score. Gaussian regression of that Wick polynomial onto \(\phi_x\) gives
\[
 E_0[:\phi_u\phi_v\phi_w\phi_z:_G\mid\phi_x]
 =\frac{G(u,x)G(v,x)G(w,x)G(z,x)}{g_x^2}H_4(Z_x),
\]
where \(H_4(Z)=Z^4-6Z^2+3\). To see this directly, decompose each coordinate into its regression on \(Z_x\) and an independent Gaussian residual. The Wick subtraction cancels all terms with residual pairings, leaving the product of the four regression coefficients times \(H_4\). This remains valid for repeated vertices.

The two half-normal integrations by parts give, with \(m=E\log|Z|\),
\(E[Z^2\log|Z|]=m+1\) and \(E[Z^4\log|Z|]=3m+4\). Therefore
\[
 E[H_4(Z)\log|Z|]=-2,
 \qquad E[H_4(Z)Z^2]=E H_4(Z)=0.
\]
Insert PT6 to obtain PT7. PT5 already gives \(V'_0=0\); alternatively the quadratic normalization derivative cancels at the zero-deficit Gaussian point as in GC26. Contracting PT7 against \(b\) and dividing by \((b^TGb)^2\) gives PT8. Strict positivity holds because \(G\) is invertible and \(b\ne0\). Signed sources are allowed. \(\square\)

Thus the explicit bounded correction removes the second-order Gaussian component of the infinitesimal perturbation without paying away its fourth-order response. This is a calculation of the tangent at zero. Higher even components and all positive-time covariance derivatives remain uncontrolled.

## 4. Exact finite Ising endpoint

For the same fixed finite graph,
\[
 \widetilde\nu_t\Longrightarrow
  Z_J^{-1}\sum_{\sigma\in\{-1,1\}^V}
       e^{\sum_{\{x,y\}}J_{xy}\sigma_x\sigma_y}\delta_\sigma,
 \qquad t\to\infty,
 \tag{PT9}
\]
with every polynomial moment converging.

**Proof.** The leading radial exponent is unchanged:
\(t\sum_x(\log r_x-r_x^2/2)\).
It has a unique maximum at the all-one radius, with Hessian \(-2I\). The remaining correction is
\(-\tfrac12\sum_x a_xt/(1+t)r_x^2\),
whose coefficients are bounded and converge to \(-a_x/2\). The finite-dimensional Laplace proof of GC24 applies uniformly to this bounded coefficient family: on a fixed compact complement of a neighborhood of radius one the leading exponent loses \(ct\); at large radii its negative quadratic part absorbs every bounded quadratic correction. Near the maximum, rescaling \(r_x=1+t^{-1/2}u_x\) and Gaussian domination give a common leading factor times the remaining density at radius one.

At that radius, both \(-\tfrac12\sum d_x\) and \(-\tfrac12\sum a_x\) are independent of the sign pattern. They cancel in its normalization. Only \(\sum J_{xy}\sigma_x\sigma_y\) remains. The same tail domination with any fixed polynomial insertion proves moment convergence. \(\square\)

The correction was deliberately chosen bounded as \(t\to\infty\). Replacing the radial quadratic coefficient by \(t/g_x\) at every \(t\) would instead pin \(r_x\) at \(\sqrt{g_x}\) and generally change the Ising endpoint couplings. PT2 avoids that loss of the original model.

## 5. Uniform local endpoint at the actual critical nearest-neighbor couplings

Let \(H\subset\mathbb Z^3\) be finite, use
\[
 Q_H=\beta_c(L_{\rm lat})_{HH},\qquad d=6\beta_c,
 \qquad g_{H,x}=G_H(x,x),\quad G_H=Q_H^{-1},
\]
and use these \(g_{H,x}\) in PT2. The off-diagonal interaction remains \(J_{xy}=\beta_c\) on every present nearest-neighbor edge. For fixed finite \(K\subset\Lambda_R\), every \(H\supset\Lambda_{R+1}\) and every \(t\ge1\),
\[
 \boxed{
 \left\|\operatorname{Law}_{\widetilde\nu_{t,H}}
                    (\operatorname{sign}\phi_K)
            -\mu_{\beta_c}^{\rm f}|_K\right\|_{\rm TV}
 \le C_{\beta_c}|\Lambda_{R+1}|t^{-1/2}
       +\sum_{x\in K}\langle\sigma_x\rangle^+_{\Lambda_R}.}
 \tag{PT10}
\]
Thus any joint \(t\to\infty,H\uparrow\mathbb Z^3\) converges on fixed spin cylinders to the prescribed critical free Ising state. The finite-box diagonal correction depends on \(H\); its uniform bound is part of the proof, not a consistency assumption across intermediate-volume path measures.

**Proof.** The killed Gaussian Green function obeys
\[
 d^{-1}\le g_{H,x}\le g_\infty<\infty,
 \qquad g_\infty=\beta_c^{-1}G_1(0).
\]
The lower bound is the zero-step Green term, and the upper bound is the transient three-dimensional unrestricted walk Green function, as derived in GC31–GC32. Consequently \(a_{H,x}=g_{H,x}^{-1}-1\) stays in the fixed interval
\([g_\infty^{-1}-1,d-1]\).
In particular \(|a_{H,x}|\le A_{\beta_c}\), independently of the site or box.

Conditional on all signs and all radii except \(R_x\), its density is
\[
 r^t\exp[-q_x(t)r^2/2+h_xr]dr,
 \quad q_x(t)=d+t+a_{H,x}t/(1+t),
 \quad h_x=\beta_c\sum_{y\sim x,\,y\in H}\sigma_x\sigma_yR_y.
\]
For \(t\ge1\),
\[
 q_x(t)-d=\frac{t(t+g_{H,x}^{-1})}{1+t}\ge t/2,
 \qquad |q_x(t)-t|\le d+A_{\beta_c}.
 \tag{PT11}
\]
The one-dimensional integration-by-parts argument in GC36–GC38 applies with this \(q_x\): conditional variance is at most \(q_x^{-1}\), the derivative of the conditional radial mean in \(h_x\) is at most \(q_x^{-1}\), and the zero-field mean lies between \(\sqrt{t/q_x}\) and \(\sqrt{(t+1)/q_x}\). PT11 therefore gives a uniform bound for that mean and an error \(C_{\beta_c}/t\) from one.

Fixing a sign pattern, put \(M=\max_x\|R_x\|_2\) and \(q_{\min}=\min_xq_x\). Conditional centering and Minkowski give
\[
 M\le q_{\min}^{-1/2}+\max_xm_x(0)+(d/q_{\min})M.
\]
Since \(q_{\min}-d\ge t/2\), this implies \(M\le C_{\beta_c}\). Applying the same estimate to \(R_x-1\) gives
\[
 \|R_x-1\|_2\le C_{\beta_c}t^{-1/2},
 \qquad E|R_xR_y-1|\le C_{\beta_c}t^{-1/2}
 \tag{PT12}
\]
for every present edge, uniformly in signs and containing volume. Integrability of the one-dimensional score at zero uses \(t\ge1\); no square-integrability of that score or volume-dependent convexity constant is required.

Now repeat the **local sign-kernel comparison**, whose law is still PT4. In \(\Lambda_R\), conditional on outer signs and radii, interpolate \(\beta_cR_xR_y\) to the exact \(\beta_c\) edge strengths. The TV error averaged over radii is at most the edge sum of \(\beta_cE|R_xR_y-1|\), bounded by the first term in PT10. The exact critical Ising kernel with any boundary signs and the infinite free restriction are bracketed by the finite plus and minus kernels. Their common monotone coupling and the union bound in \(K\) give the second term. This proves PT10.

At fixed \(K,R\), the first term tends to zero uniformly in containing \(H\). Critical plus-magnetization continuity, with the same inherited provenance as GC35 and IF3, then sends the second term to zero as \(R\to\infty\). All quantified local limits are therefore as stated. \(\square\)

## 6. What has and has not been removed

For every fixed real Gaussian probe width \(N\), the finite-box derivatives in PT8 are exactly the GC25 derivatives. Their outer-volume limit and then the all-real large-\(N\) estimate from GC32–GC34 are unchanged:
\[
 \lim_{H\uparrow\mathbb Z^3}D'_{0,H,N}
       =C_{1/2}N(1+o(1)),\qquad C_{1/2}>0.
\]
Each finite-box covariance derivative is exactly zero before taking that outer limit. This does not identify those derivatives as derivatives of an independently constructed infinite-volume positive-\(t\) path, and does not commute a path derivative with an unproved thermodynamic limit.

The genuinely completed step is simultaneous compatibility of:

- an explicit Gaussian start with a vanishing two-point tangent;
- the same strictly positive normalized fourth-deficit tangent;
- bounded diagonal correction and an exact original-coupling finite hard endpoint;
- a volume-uniform fixed-cylinder return to the original critical state.

No theorem says that PT3 is critical for \(t>0\), or that its covariance remains fixed beyond first order. PT10 still fixes \(K,R\) before sending the containing volume and pinning strength to infinity. No estimate pays its volume factor for the original growing critical source. The signed response integral between the Gaussian and hard endpoints remains uncontrolled; the generic nonmonotonicity failure in GC43 is not removed by a first-order cancellation argument.

This is a more concrete starting tangent for a possible critical interpolation, not a critical interpolation already constructed. An actual continuation needs quantitative higher-order tuning together with a lower bound on the integrated normalized fourth response at growing source scale. Original-Ising non-Gaussianity, a fixed pure-power field normalization, all-mesh field and mixed-moment convergence, OS/clustering, smooth separated kernels and Möbius covariance remain open.

## 7. Sources, review and verification boundary

The complete original unit input and repository guide were read; AGENTS2 was not read. This supplement was derived after the four batch-006 manuscripts, to address the specific weak-endpoint mass issue recorded in GC Section 10.3. It uses the actual same-batch Gaussian definitions, finite radial concentration and one-dimensional conditioning arguments in GC1, GC23–GC40, together with the already approved critical-continuity interface in [information-flow.md](information-flow.md), IF3. The new bounded coefficient PT2, its complete second-polynomial cancellation and its uniform hard-endpoint compatibility are proved above.

Root co-developed GC35 and authored this supplement. A separate nonauthor review is required. No new primary theorem is imported, no value of \(\beta_c\) is approximated, and no numerical or old checker is run. Gaussian regression, elementary integration by parts, finite Laplace concentration and the stated exact local Gibbs comparison suffice for the new claims. Identities, authorship and the independent review are recorded in the corresponding [handoff](../msg/pinning-tangent.md).
