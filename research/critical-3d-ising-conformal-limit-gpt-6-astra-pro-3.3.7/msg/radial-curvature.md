# Radial-curvature branch handoff — batch 007

**Unit:** Ising 3.3.7.  
**Author:** radial_curvature007.  
**Date:** 2026-10-09 UTC.  
**State:** complete proof and one new exact checker frozen for independent review. Original full target remains **OPEN**. No remote mutation was performed by this branch.

## 1. Frozen deliverables

| File | Bytes | SHA256 | Git blob |
|---|---:|---|---|
| [work/radial-curvature.md](../work/radial-curvature.md) | 31664 | `510c805f430f10b975b62af7fc7baf19c16050ad798ea0483c0d12bac8d5cb40` | `37ff7629ee6bbc59519d5ad415e3f85471929c98` |
| [check/radial_curvature.py](../check/radial_curvature.py) | 6619 | `ee0c8de92ed3c7173d4352105766da5b1d165072e741cd9bb0e9638ea2bcdc96` | `f3af74bae1e3ff1e2f37bf39364124861612bd13` |
| [check/radial_curvature.json](../check/radial_curvature.json) | 1187 | `bc9e7f67ee89ce4594704922203d3f03758dcec7b0d98cce1447c10a0a3905a8` | `f0f118b3d48e2396ff2a89c8886e9b6cf5628749` |

The proof contains RC1–RC28, four named propositions/theorems, and the finite row-sum identity RC17. Every display and inline math delimiter was checked for balance; UTF-8, final newline and absence of unexpected control characters were checked. The new checker was statically parsed after its single run, without rerunning it. This handoff does not hash itself and does not claim a nonauthor review has already passed.

## 2. Main complete result

For a finite ferromagnetic Gaussian precision \(Q=D-J>0\), let \(G=Q^{-1}\), \(g_x=G_{xx}\), and use density
\[
 d\nu_t\propto e^{-\phi^TQ\phi/2}
       \prod_x|\phi_x|^t e^{-\tau_x(t)\phi_x^2/2}\,d\phi.
\]
Write \(C(t)=E_t\phi\phi^T\), \(P(t)=C(t)^{-1}\). The complete first variation is
\(C'(0)=G\operatorname{diag}(g^{-1}-\tau'(0))G\), so simultaneous first-order stationarity forces \(\tau'_x(0)=g_x^{-1}\).

Set \(\eta_x=\tau''_x(0)\), \(\rho_{xy}=G_{xy}/\sqrt{g_xg_y}\), and
\[
 B(r)=\frac{\arcsin r}{\sqrt{1-r^2}}-r
      =\frac23r^3+\frac8{15}r^5+O(r^7).
\]
Then
\[
 C''(0)=G(M-\operatorname{diag}\eta)G,\qquad
 P''(0)=\operatorname{diag}\eta-M,
\]
where
\[
 M_{xy}=\frac{2B(\rho_{xy})}{\sqrt{g_xg_y}}\ (x\ne y),\qquad
 M_{xx}=-\frac2{g_x}\sum_{y\ne x}\rho_{xy}B(\rho_{xy}).
\]
Thus **every off-diagonal precision curvature is independent of the entire local quadratic second jet**, and is strictly negative on distinct pairs in a connected component. Diagonal counterterms cannot preserve the full covariance to second order when any interaction is present. Precision curvature here means inverse-covariance curvature; it is not the microscopic Gibbs precision of the non-Gaussian positive-time law.

The scalar identity behind the proof is
\[
 E[f(X)f(Y)]=\tfrac12[(\arcsin\rho)^2-\rho^2],
 \qquad f(z)=\log|z|-z^2/2-E(\log|Z|-Z^2/2).
\]
Its Hermite coefficients are derived from the finite half-normal recurrence. Marked Gaussian generating functions give the full quadratic projection. The coincident-site contribution is exactly zero, derived from the exactly constant one-site variance under \(|z|^t e^{-(1+t)z^2/2}\). The singular \(r=1\) limit of the distinct-site formula is never used, and \(1/Z\) is not treated as an absolutely integrable random variable.

## 3. Constructive tuning statements

1. RC13 is an explicit nonnegative coefficient realizing **arbitrary finite real second jets** while preserving the first stationary jet and the exact same-coupling Ising hard endpoint. It has \(\tau_x(t)=t+O(1)\) as \(t\to\infty\). If the Gaussian diagonals and second jets are uniformly bounded, RC14 gives \(\tau_x(t)\ge ct\), \(|\tau_x(t)-t|\le C\); the already proved PT local endpoint argument therefore retains a uniform fixed-cylinder bound.
2. Proposition 3 uses the invertible Jacobian \(-(G\circ G)\) to construct a unique finite smooth branch keeping **every separate variance** \(E_t\phi_x^2=g_x\) on a small interval. Its second jet is \((G\circ G)^{-1}\operatorname{diag}(GMG)\). The positive-time local branch can be joined to the original PT path without changing the finite hard endpoint. The full covariance remains unmatched.
3. The two-site calculation RC16 leaves strictly positive pair-covariance curvature after this exact local variance matching.
4. Choosing \(\eta_x=\sum_yM_{xy}\) instead makes \(P''(0)\) the weighted Laplacian of the positive nonlocal weights \(M_{xy}\). Every source variance then has nonpositive second curvature, as the exact Dirichlet form RC17 shows. This is a finite algebraic row-sum subtraction; no criticality condition is being asserted.

## 4. Actual cubic specialization and quantified failure

Use exactly \(Q_L=\beta_c(L_{\mathrm{lat}})_{\Lambda_L\Lambda_L}\), retaining diagonal \(6\beta_c\). At hard radius one the sign endpoint is the original free Ising model on that box.

The normalized Gaussian correlations of any distinct pair remain uniformly below one: conditioning gives \(g_{L,x}(1-\rho_{L,xy}^2)\ge(6\beta_c)^{-1}\), and the transient Green diagonal is uniformly bounded. Consequently
\(M_{L,xy}\asymp_{\beta_c}G_L(x,y)^3\) off the diagonal, while \(|M_{L,xx}|\le C_{\beta_c}\).

The upper Green bound is the actual GC9 dyadic Fourier argument at its nearest-neighbor endpoint. The lower bound is proved anew from three independent one-dimensional differences of Poisson variables and elementary factorial estimates. The killed-walk exit identity then gives a fixed-fraction interior bound \(G_L(x,y)\ge c/(1+|x-y|)\). No unexamined precise Green asymptotic or local central limit theorem is imported.

The complete resulting statements are:

- **Entrywise outer limit:** \(M_{L,0z}\to w(z)=2g^{-1}B(G_\infty(z)/g)\) for each fixed nonzero \(z\), with
  \(w(z)=4G_\infty(z)^3/(3g^4)+O(G_\infty(z)^5)\asymp|z|^{-3}\).
- **Logarithmic row mass:** \(\sum_{0<|z|\le R}w(z)\asymp\log R\). The finite central row has the same logarithmic order. The diagonal second-loop coefficient converges absolutely, controlled by the summable fourth Green power.
- **Fixed continuous-coordinate variance curvature:** for every family \(\sup_{L,x}|\eta_{L,x}|\le K\),
  \[
  \left.\partial_t^2E_{t,L}\phi_0^2\right|_0\asymp_{\beta_c,K}L\log L.
  \]
  The positive contribution is a bulk shell of \(L^3\) center sites, two external Green factors of order \(L^{-2}\), and a logarithmic sum of relative separations. Every diagonal counterterm with bounded coefficient contributes only \(O(L)\). The upper estimate is a symmetric row-sum bound times \(\sum_xG_L(0,x)^2=O(L)\).
- **Necessary local curvature cost:** even matching only that one continuous variance to second order forces \(\max_x\eta_{L,x}\ge c\log L-C\). The IFT matching branch therefore has no bounded second-jet family; the row-sum subtraction also costs logarithmically in the bulk.

The old PT coefficients have \(\eta_{L,x}=2(1-g_{L,x}^{-1})\), hence are in the bounded family. This makes the new infrared failure specific to the actual original coupling specialization of that published path.

This does **not** show divergence of the variance at a fixed positive parameter. The finite Taylor remainder has no uniform volume estimate. It rules out a volume-uniform second-derivative bound for bounded jets and invalidates an unjustified interchange of two derivatives with the thermodynamic limit. No positive-time infinite-volume path, critical surface, mass subtraction prescription, original-spin non-Gaussianity, or full scaling limit is claimed.

## 5. Reading, provenance, and independent-review interface

The parent supplied initial remote context `3b9e1c32f0f16780ef15d6362e03fcaba241851e`, previous research commit `5fa73a7e3079761966bf8a038d6a049b78c35dc0`, and receipt `c09e02d03b9eaff525c1b4a86efbad2700c62493`. This agent used the local snapshot and did not independently fetch or alter remote GitHub state. The relevant actual local dependency identities are:

| Dependency | Actual reading | Bytes | SHA256 |
|---|---|---:|---|
| work/pinning-tangent.md | Complete PT1–PT12 and all prose | 14055 | `dae4248120f2ef5bbc0553c2fb57427dcc4308c39c03e2d694222116e617ce0d` |
| msg/pinning-tangent-review.md | Complete nonauthor review, including its extra corrected-path failure | 17511 | `f185df11b33dd7b073313d6883d4d3bb49146f6f325da95b1b3a899581650354` |
| work/gaussian-cluster.md | Complete Sections 2–3, Section 4.1 with its definition/normalization context, Section 7, Sections 9–11 | 47436 | `43dc04db079e75efec5b650263ba970f3f70178b025bfbf1ab06766f58e8e846` |

The repository AGENTS.md and the three complete own-unit mandatory input files were also read. AGENTS2.md was never read. No other unit's mathematical result is adopted. The root's prior authorship of PT is preserved; the new curvature calculation and cubic estimates in this branch were developed by radial_curvature007. Parent task framing and early-result communication do not constitute an independent review of this manuscript.

An exploratory web search used the queries `"log" "arcsin" "Gaussian" "covariance" absolute` and `three dimensional phi4 sunset self energy logarithmic infrared massless perturbation theory arxiv`. Returned materials were mostly about different objects or spacetime settings. No article was opened or theorem adopted from that search, and no absence or novelty claim is based on it. The three-propagator structure stated in the manuscript is obtained directly from the fourth Hermite pairing, not from an imported field-theory approximation.

The most consequential independent-review targets are RC10's marked-leg coefficients and diagonal sign, the distinction between coincident and distinct score sites, the endpoint realization RC13, the nondegenerate IFT Jacobian, the killed-Green interior lower bound, and the shell count giving RC25. In particular, review should ensure that neither the coefficient outer limit nor the finite Taylor expansion is represented as a derivative of an already constructed positive-time infinite-volume law.

## 6. Exact new check and preservation record

The new checker ran once at `2026-10-09T04:45:33.189527+00:00` with Python's standard-library `Fraction`, through `uv run --no-project --python "$CODEX_PRIMARY_RUNTIME_PYTHON" python check/radial_curvature.py`.

It reported **PASS**, with 351 exact equalities: 300 bivariate marked polynomial pairings; 19 logarithmic Hermite coefficient recurrences; 20 independently convolved arcsine-kernel coefficients; four formal-constant coincident-site cancellations; and eight two-site matrix identities. The pairing expectation is computed by explicit cross-pair counts of bivariate Gaussian monomials, independently of the marked-leg formula used for comparison. The arcsine series is multiplied from its binomial coefficients and compared to the Wick-series coefficients. These checks address finite fragile identities only. They do not prove the logarithmic or thermodynamic estimates and do not substitute a numerical value of \(\beta_c\).

The original proof and checker were read after creation; the proof was updated only to replace its provisional checker sentence with the actual completed run count and output links. No mathematical correction was needed in the author check. No old checker, simulation, numerical scan, git operation, or forum operation was run. Only the four assigned new branch files were written. Old manuscripts, shared files, other-unit files, and all concurrent work were preserved.

The retained continuation target is quantitative control of a scale-dependent continuation after this curvature calculation, together with the original growing-source fourth-response integral. The entire original non-Gaussian conformal-limit problem remains open.
