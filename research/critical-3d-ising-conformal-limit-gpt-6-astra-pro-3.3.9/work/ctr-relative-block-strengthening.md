# A two-source finite-energy strengthening of the paid contact bound

**Scratch analytical candidate; author /root/survey_scale; 2026-10-12 UTC.**
This companion strengthens CRB4 in ctr-relative-block-scout.md. It is not yet a designated-review theorem. The earlier scout remains unchanged. No mathematical program or simulation was run.

Use exactly CRB1–CRB2: the full Gaussian source on the original infinite critical free nearest-neighbor Ising state, its original variance \(V_N\), the actual complete Palm occurrence law, and the unchanged contact probability \(q_N(u)\). In particular the augmented source record includes the reattached marked root, so its even count \(J\) is governed by CRB9.

## 1. Stronger bound and resulting relative block

Define the explicit positive constants
\[
 h_\beta=e^{-1/2}\tanh\beta_c,\qquad
 \rho_\beta=\frac{h_\beta}{1+h_\beta},\qquad
 k_\beta^{\rm edge}=1-\operatorname{sech}\beta_c,
\]
\[
 c_1=k_\beta^{\rm edge}\rho_\beta\,
       \frac{e^{-1}(\pi/2)^{3/2}}{16}>0.
 \tag{CRS1}
\]
Then the candidate strengthening is
\[
 \boxed{\quad
 q_N(u)\ge c_1 e^{-U^2/2}\frac{u^2}{V_N},
 \qquad N\ge1,\quad 0<u\le U.
 \quad}
 \tag{CRS2}
\]
This uses the already adopted critical fixed-source current-component finiteness in addition to the inputs of the first scout.

Combining CRS2 with the independently proved marked whole-record and center tail CRB5 gives
\[
 \widehat{\mathsf Q}_{N,u}
   (H_{\rm con},\mathcal R>RN)
 \le q_N(u)\frac{6e^{U^2}V_N}{\alpha c_1}
                    e^{-(R-2)^2/4},
 \qquad R\ge2,\quad \alpha=1-3e^{-4}.
 \tag{CRS3}
\]
Since \(V_N\le16^2N^6\), the radius
\[
 \widetilde R_{N,U,\delta}
 =2+2\sqrt{\log\!\left(
       1+\frac{6\cdot16^2e^{U^2}N^6}
                 {\alpha c_1\delta}\right)}
 \tag{CRS4}
\]
satisfies, uniformly for \(0<u\le U\),
\[
 \widehat{\mathsf Q}_{N,u}
  (H_{\rm con},\mathcal R\le N\widetilde R_{N,U,\delta})
 \ge (1-\delta)q_N(u),\qquad 0<\delta<1.
 \tag{CRS5}
\]
The scale exponent inside the logarithm improves from nine to six. The radius is still \(N\,O(\sqrt{\log N})\). Physical current paths and component diameter remain uncontrolled.

## 2. One edge of a genuine two-source current

For distinct sites \(y,z\), the adopted actual law \(\mathbb P_0^{\{y,z\}}\) has finite physical components almost surely, by CC39 and its zero-field fixed-source proof. Every finite component has an even number of physical odd-degree vertices. Consequently \(y\) and \(z\) are in the same physical component almost surely.

If \(r\) is a nearest neighbor of \(y\), then
\[
 \mathbb P_0^{\{y,z\}}\{n_{\{r,y\}}>0\}
 \ge1-\operatorname{sech}\beta_c=k_\beta^{\rm edge}.
 \tag{CRS6}
\]
To justify the bound, first work in a finite free graph containing the edge. Conditional on all other edge counts, the admissible count on this edge has one fixed parity and mass proportional to \(\beta_c^n/n!\). If the parity is odd it is certainly positive. If the parity is even its zero probability is \(1/\cosh\beta_c\). Averaging proves the same lower bound in finite volume. The fixed-source one-edge distribution converges to the actual infinite current, so CRS6 follows there as well. Equivalently, the zero-count probability is bounded above by \(\operatorname{sech}\beta_c\), an exact-count cylinder statement.

In particular, when \(r,y,z\) are distinct, on the event in CRS6 the entire triple belongs to the root component. There is no insertion of an independent bond: the positive-edge event is evaluated under the actual source-conditioned integer-current law.

## 3. Pay the removal of the two forbidden occurrence sites

For each \(r\), choose
\[
 y=y(r)=r+s_1e_1,\qquad s_1\in\{-1,1\},\qquad s_1r_1\le0,
\]
using a fixed choice when \(r_1=0\). Then
\[
 w_N(y)\ge e^{-1/2}w_N(r),\qquad N\ge1.
 \tag{CRS7}
\]
Let \(F_N(y)=\sum_z w_N(z)G(y,z)\), and put
\[
 T_N(r)=\sum_{z\notin\{r,y\}}w_N(z)G(y,z),\qquad
 E_N(r)=w_N(y)+w_N(r)G(y,r).
\]
Thus \(F_N(y)=T_N(r)+E_N(r)\). We claim
\[
 T_N(r)\ge\rho_\beta F_N(y).
 \tag{CRS8}
\]

Choose \(s_2\in\{-1,1\}\) so \(s_2r_2\le0\), and define
\[
 z_1=y+s_2e_2,\qquad z_2=r+s_2e_2.
\]
These are distinct and neither is \(r\) or \(y\). Their weights satisfy
\[
 w_N(z_1)\ge e^{-1/2}w_N(y),\qquad
 w_N(z_2)\ge e^{-1/2}w_N(r),
\]
because \(y_2=r_2\). Ferromagnetic two-point comparison with a single edge gives
\[
 G(y,z_1)\ge\tanh\beta_c,\qquad
 G(r,z_2)\ge\tanh\beta_c.
\]
The second Griffiths inequality applied to the spin products \(\sigma_y\sigma_r\) and \(\sigma_r\sigma_{z_2}\) gives
\[
 G(y,z_2)\ge G(y,r)G(r,z_2)
                \ge G(y,r)\tanh\beta_c.
\]
Keeping these two distinct terms in \(T_N(r)\) proves
\[
 T_N(r)\ge e^{-1/2}\tanh\beta_c
                 [w_N(y)+w_N(r)G(y,r)]
           =h_\beta E_N(r).
\]
Since \(F_N(y)=T_N(r)+E_N(r)\), this is exactly CRS8. It is a pointwise source-weight comparison at every lattice root, including far Gaussian tails; it uses neither susceptibility growth nor a critical power law.

## 4. Sum the actual four-occurrence contact contribution

Retain in the actual Palm law CRB9 only \(J=4\), \(X_1=r\), and residual tuples which are permutations of \((r,y(r),z)\), where \(z\notin\{r,y(r)\}\). The six permutations cancel \(3!\). The complete tuple has root \(r\) twice, physical parity \(\{y,z\}\), and residual odd set \(\{r,y,z\}\). By CRS6 and the connectedness of the two physical source sites,
\[
 q_N(u)\ge
 \frac{k_\beta^{\rm edge}a^4}{L_N(u)M_1}
     \sum_r w_N(r)^2 w_N(y(r)) T_N(r).
 \tag{CRS9}
\]
For fixed \(r\), different allowed \(z\)'s give distinct residual multisets. Different distinguished roots are disjoint in the augmented law. The root-dependent choice of \(y(r)\) is used only to select a nonnegative subseries for this lower bound; no translation-invariance assertion about the selected subevent is required.

The already proved original Gaussian envelope GHSC2 states
\[
 F_N(y)\ge w_N(y)F_N(0),\qquad
 V_N\le F_N(0)W_{1,N}\le16N^3F_N(0).
\]
Therefore CRS7–CRS8 give
\[
 \begin{split}
 \sum_r w_N(r)^2w_N(y(r))T_N(r)
 &\ge\rho_\beta F_N(0)
                \sum_r w_N(r)^2w_N(y(r))^2\\
 &\ge\rho_\beta e^{-1}F_N(0)\sum_rw_N(r)^4\\
 &\ge\rho_\beta e^{-1}F_N(0)(\pi/2)^{3/2}N^3\\
 &\ge \rho_\beta\frac{e^{-1}(\pi/2)^{3/2}}{16}\,V_N.
 \end{split}
 \tag{CRS10}
\]
The lattice Gaussian sum lower bound is CRB16. Inserting \(a^4=u^4/V_N^2\) and \(L_N(u)M_1\le u^2e^{U^2/2}\) in CRS9 proves CRS2.

## 5. Provenance and remaining limits

The marked factorial law, repeated-occurrence convention, and complete physical current are the same own OSR/CC/CTR inputs as in the earlier scout. The additional complete fixed-source finiteness input is [own CC39 and §6](https://github.com/TheorySwampland/ising-model/blob/29b5113e6cea30791a528bbb1d042bc81406edce/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/component-contact.md). The Gaussian source envelope and lattice sum bound are [peer 3.3.3 GHSC2 and GHSC4](https://github.com/TheorySwampland/ising-model/blob/29b5113e6cea30791a528bbb1d042bc81406edce/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/gaussian-heat-scale-bridge.md); the entire pinned GHSC manuscript was freshly read for this scout. The Griffiths comparisons are the same standard finite positive-coupling inequalities already used throughout those sources, passed at fixed sites to the original state. The one-edge parity calculation is explicitly proved above.

At each fixed \(r,z\), the current with boundary \(\{y(r),z\}\) is the adopted actual infinite-current law. Its two-source connectedness is used only after the proved finite-component property. No connectivity-at-infinity conclusion is inferred from finite-box convergence alone. The countable positive tuple sum then passes by Tonelli at fixed \(N,u\).

CRS2 is still a vanishing microscopic lower bound, now using one actual edge attachment to an otherwise unrestricted two-source current. It does not establish a scale-uniform positive contact probability. CRS5 controls all ghost occurrences relative to their barycenter at a logarithmically enlarged radius, including the root and all residual odd source sites. It does not bound physical paths, their diameter, a fixed-\(RN\) relative source block, or the original conformal-limit amplitude. Those stronger claims remain open.
