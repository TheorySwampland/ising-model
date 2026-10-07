# A single-coordinate raising certificate for the raw-degree flag

Reviewed proof, 2026-10-07. Complete non-author review and root reconstruction passed. This is a finite ordinary \(L^2\) statement. It does not identify an OS operator and does not prove the coordinate-sum estimate needed for a raw-degree Jackson inequality. The candidate quotient route was proposed by the root agent; the proof and norm bookkeeping below were independently completed by the native-reflection branch. The old-unit branch separately investigates the coordinate sum.

## 1. Flag, multiplication, and exact kernels

Let \(\nu\) have full support on \(\{-1,1\}^n\). Write
\[
 V_i=\operatorname{span}\{\sigma_S:|S|\le i\},\qquad
 E_i=V_i\ominus V_{i-1},\qquad P_i=P_{E_i}.             \tag{RA1}
\]
Set \(V_{-1}=0\), \(E_i=0\) outside \(0\le i\le n\).
Fix a coordinate \(v\), and let \(M_v f=\sigma_vf\). It is a self-adjoint unitary. Since \(M_vV_i\subseteq V_{i+1}\), self-adjointness also implies
\[
 P_jM_vP_i=0\quad\hbox{if }|j-i|>1.                   \tag{RA2}
\]
Thus define
\[
 A_{v,i}=P_iM_vP_{i-1}:E_{i-1}\longrightarrow E_i,
 \qquad B_{v,i}=P_iM_vP_i.                            \tag{RA3}
\]
For \(1\le i\le n\), put
\[
 W_{v,i}=V_{i-1}+M_vV_{i-1},\qquad
 D_{v,i}=W_{v,i}\cap E_i.                             \tag{RA4}
\]
Use \(D_{v,0}=0\) and \(D_{v,n}=E_n\). These are the same drop subspaces as DF9.

The exact range and kernel are
\[
 \operatorname{range}A_{v,i}=D_{v,i},\qquad
 \ker A_{v,i}=D_{v,i-1}.                             \tag{RA5}
\]
For the range, projection onto \(E_i\) of \(M_vV_{i-1}\) spans \(D_{v,i}\), while \(M_vV_{i-2}\subseteq V_{i-1}\). Hence only the input layer \(E_{i-1}\) matters.

For the kernel, full support makes the multilinear spin expansion unique. A polynomial of degree at most \(i-1\) is multiplied into degree at most \(i-1\) by \(M_v\) precisely when all of its degree-\((i-1)\) monomials not containing \(v\) vanish. Equivalently, it belongs to \(V_{i-2}+M_vV_{i-2}\). Intersecting with \(E_{i-1}\) proves the kernel identity. The same statement at \(i=n+1\), with \(A_{v,n+1}=0\), reads \(\ker A_{v,n+1}=D_{v,n}=E_n\).

In particular
\[
 \dim D_{v,i}=\binom{n-1}{i-1},\qquad
 R_{v,i}:=E_i\ominus D_{v,i}
 \quad\hbox{satisfies}\quad \dim R_{v,i}=\binom{n-1}{i}. \tag{RA6}
\]

## 2. Uniform lower bound from one-site conditional variance

Assume only that
\[
 \operatorname{Var}_\nu(\sigma_v\mid\sigma_{\ne v})\ge c_v>0
 \quad\hbox{at every conditioning configuration}.     \tag{RA7}
\]
Then for every \(1\le i\le n\),
\[
 A_{v,i}^{*}A_{v,i}
       \succeq c_v P_{R_{v,i-1}},\qquad
 A_{v,i}A_{v,i}^{*}\succeq c_v P_{D_{v,i}}.            \tag{RA8}
\]
Both operators vanish on the complementary kernels. The constant has no dependence on the degree or the number of observed spins.

Here is the quotient proof with the two norms distinguished. Denote the \(n-1\) remaining spins by \(y\), and their marginal by \(\nu_{-v}\). Represent a quotient class by a polynomial \(b(y)\) of degree at most \(i-1\). Its domain norm in
\[
 V_{i-1}/(V_{i-2}+M_vV_{i-2})
       \simeq E_{i-1}/D_{v,i-1}
       \simeq R_{v,i-1}
\]
is exactly
\[
 {\cal N}_{\rm in}(b)^2
  =\inf_{\deg a,\deg c\le i-2}
       \|b(y)+a(y)+\sigma_v c(y)\|_{L^2(\nu)}^2.      \tag{RA9}
\]
For \(i=1\), the spaces of degree at most \(-1\) are zero. The displayed description of the denominator follows by separating every polynomial into its terms that contain \(v\) and those that do not.

The output \(A_{v,i}\) depends only on this class. Its norm is exactly
\[
 {\cal N}_{\rm out}(b)^2
  =\inf_{\substack{\deg d_0\le i-1\\\deg d_1\le i-2}}
       \|\sigma_v(b(y)-d_1(y))-d_0(y)\|_{L^2(\nu)}^2. \tag{RA10}
\]
Indeed this is the distance of \(M_vb\) from \(V_{i-1}\).

Let \(m_v(y)=E_\nu[\sigma_v\mid y]\). Conditional squaring gives the exact identity
\[
 E_\nu[(\sigma_v(b-d_1)-d_0)^2\mid y]
   =(1-m_v(y)^2)(b-d_1)^2
       +(m_v(y)(b-d_1)-d_0)^2.                       \tag{RA11}
\]
Consequently
\[
 {\cal N}_{\rm out}(b)^2
 \ge c_v\inf_{\deg d_1\le i-2}
           \|b-d_1\|_{L^2(\nu_{-v})}^2
 \ge c_v\,{\cal N}_{\rm in}(b)^2.                    \tag{RA12}
\]
The final direction is essential: RA9 permits choosing \(c=0\), so its infimum is no larger than the middle no-\(v\) quotient norm. No inequality between two unrelated Gram quotients is assumed.

The restricted map \(A_{v,i}:R_{v,i-1}\to D_{v,i}\) is bijective by RA5. RA12 proves a lower bound \(c_v\) on the squares of all its singular values, which gives both statements in RA8. Since \(M_v\) and the projections are contractions, the corresponding upper bounds are the identity on the indicated subspaces.

## 3. Block identities and the zero-field simplification

Compressing \(M_v^2=I\) onto \(E_i\) gives
\[
 A_{v,i}A_{v,i}^{*}
  +B_{v,i}^{\,2}
  +A_{v,i+1}^{*}A_{v,i+1}=I_{E_i}.                  \tag{RA13}
\]
Its block from \(E_i\) to \(E_{i+1}\) gives
\[
 A_{v,i+1}B_{v,i}+B_{v,i+1}A_{v,i+1}=0.              \tag{RA14}
\]
Since \(D_{v,i}=\ker A_{v,i+1}\), RA14 shows that \(B_{v,i}\) preserves \(D_{v,i}\). Self-adjointness then makes it preserve \(R_{v,i}\) as well. Thus RA13 strengthens to
\[
 \begin{split}
 A_{v,i}A_{v,i}^{*}&=(I-B_{v,i}^{\,2})P_{D_{v,i}},\\
 A_{v,i+1}^{*}A_{v,i+1}&=(I-B_{v,i}^{\,2})P_{R_{v,i}}.
 \end{split}                                        \tag{RA15}
\]
The identities include \(i=0,n\) with the stated zero-space conventions.

Using the lower bound RA8 on both subspaces in RA13 yields the additional uniform bound
\[
 \|B_{v,i}\|_{\rm op}\le\sqrt{1-c_v}
 \qquad (0\le i\le n).                              \tag{RA16}
\]
This conclusion alone concerns a single-coordinate compression; summing its square over \(v\) would still cost the number of coordinates.

If \(\nu\) is invariant under the simultaneous spin flip, every vector in \(E_i\) has parity \((-1)^i\). Indeed its component of the opposite parity has degree at most \(i-1\), and therefore must vanish by orthogonality. Multiplication by \(\sigma_v\) reverses this parity, so
\[
 B_{v,i}=0,\qquad
 A_{v,i}A_{v,i}^{*}=P_{D_{v,i}},\qquad
 A_{v,i+1}^{*}A_{v,i+1}=P_{R_{v,i}}.                 \tag{RA17}
\]
These exact partial-isometry statements hold for every full-support spin-flip symmetric law; they require neither ferromagnetism nor weak dependence.

## 4. Actual Ising scope and what remains

For any finite nearest-neighbor zero-field Ising graph with degree at most \(D\) and couplings at most \(J_*\), any observed marginal and any fixed external spin pins satisfy
\[
 \operatorname{Var}(\sigma_v\mid\hbox{other observed spins})
       \ge \operatorname{sech}^2(DJ_*).              \tag{RA18}
\]
To see this, condition first on all other original spins. The field at \(v\) has absolute value at most \(DJ_*\), so its conditional mean lies between \(\pm\tanh(DJ_*)\). Averaging over remaining hidden spins preserves that interval. This uses bounded couplings and fixed spin pins, not unbounded external magnetic fields.

For the CR-clipped observation set \(T\) in the original zero-field law, the normalized DSS majorant gives the stronger bound
\[
 |E[\sigma_v\mid\sigma_{T\setminus\{v\}}]|
       \le\sum_{w\in T\setminus\{v\}}C_{vw}\le q_v,
 \qquad c_v=1-q_v^2.                                \tag{RA19}
\]
For completeness, telescope the one-spin conditional mean from all-minus to all-plus pins. Each pin changes it by at most \(2C_{vw}\). Spin-flip symmetry makes the endpoint means opposite; ferromagnetic monotonicity brackets every other pin configuration between them. Thus RA19 holds uniformly, and remains valid after any further pins within this same \(T\). The majorant row includes the coordinates already pinned. One cannot derive \(c_v=1-q_v^2\) from a Dobrushin row bound alone for an arbitrary biased product law.

At fixed finite \(T\), all these statements pass to free-volume limits: finite energy keeps its spin law full support; every fixed raw Gram, projection, and inverse in the proof converges. The constants in RA18 or RA19 are unchanged. Geometry-dependent masks cause no difficulty when the mask is fixed before drawing the spins. This statement does not assert convergence of arbitrary spin-adaptive coefficients or change the outer-volume / mesh order.

If \(c_v\ge c_0>0\), RA8 and contraction give
\[
 c_0\sum_vP_{D_{v,i}}
 \preceq \sum_vA_{v,i}A_{v,i}^{*}
 \preceq \sum_vP_{D_{v,i}}.                          \tag{RA20}
\]
Hence a bound on the raising sum by \(C iI\) would imply the desired frame bound with constant \(C/c_0\). In the unpinned zero-field law the two sums are exactly equal by RA17.

The raising-sum bound is not proved here. At \(i=1\), its nonzero spectrum in zero field is the spin covariance spectrum, which can be of order \(|T|\) in strongly correlated laws despite the positive uniform finite-energy constant RA18. Uniform conditional variance alone therefore cannot replace the row / pinned Poincaré input in any attempted coordinate-sum proof.

The established output is RA8, RA15–RA17, and their actual finite/volume-limit scope. No claim follows here about a degree tail, CP17, full boundary information, F, or the original non-Gaussian conformal limit.



## Adoption record

The frozen author is 9,130 bytes / 165 lines, SHA256 5d40a050e9ba2a2f43e8a859df82ed129f42d2aa68b7ba14a9fbe033af09953c, Git blob 69a97935846aab190f7358c29a066ba088aaea87. [Complete review](review-single-coordinate-raising-certificate.md) and [root chain review](review-raw-degree-operator-chain.md) are attached. Adoption changes only opening status and this provenance record; all displayed mathematical statements, proofs, hypotheses and limits are unchanged. No mandatory mathematical correction was found. The historical DF checkpoint is archived in [input/raw-degree](../input/raw-degree/down-up-source-and-drop-frame.md); its numerical observation is not a theorem.

The [source audit](../input/raw-degree-operator-source-audit.md) and [manifest](../input/raw-degree-operator-source-manifest.json) record exact author/reviewer identities, participation and actual reading scope. All-layer/all-allowed-pinning frame control, a full posterior tail, CP17 and the original non-Gaussian conformal limit remain open.
