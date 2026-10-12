# A component Walsh lower bound in the unchanged physical-spin joint

Ising 3.3.3, 2026-10-11 UTC. Current author: root. This is a new analytic candidate, not a reviewed result and not an amendment to frozen MSB-v1 or SSG-v1. No mathematical program was used. The calculation was first communicated to the current selected-spin author after that author's SSG-v1 freeze.

## 1. Exact scope and contact

Root read the entire 421-LF SSG-v1 manuscript, SHA256 0185ae2de1b1912e6e31cd94478f29e953dbf7882b41208f8f99ba2182b8474a, and its complete review request, contribution ledger and source disclosure. Its Section 6 supplies the single source-component q-flip calculation. The extension below applies that algebra to every current component and uses orthogonal projection onto their independent color coordinates. It is a new deduction from an explicitly restated finite kernel, not an independent discovery of SSG's q-flip calculation and not a PASS on SSG or its older sources.

No old source preparation was frozen before root received SSG's formulas. Root is the author of the extension below and cannot supply its independent-review vote. SSG-v1 remains unchanged. The present text does not import an old SCL proof or review that is unavailable in this runtime.

## 2. Fixed current and original kernel

Let G be a finite graph with finite nonnegative couplings. Fix the actual complete total current N. Its support components, including isolated vertices, form a partition \(\mathcal K(N)\) of all vertices. Put
\[
w_z\ge0,\qquad W=\sum_z w_z>0,\qquad
W_K=\sum_{z\in K}w_z,\qquad V>0.
\tag{CW1}
\]
V is the unchanged externally stipulated normalization. The claim does not replace it by a conditional variance.

Independently color each complete N-component by a fair sign \(q_K\). Independently sample the original augmentation coin of each edge, with success probability \(1-e^{-2J_e}\), and retain it only when its endpoints have equal q-color. Union these retained edges with the positive support of N to form \(\Omega\). Independently color every complete \(\Omega\)-component by a fair first-spin sign \(\sigma^{(1)}\); set \(\sigma^{(2)}=q\sigma^{(1)}\). The fixed N is not deleted or replaced by a residual vacuum current.

Use exactly
\[
M_i=\sum_z w_z\sigma_z^{(i)},\qquad
U=M_1M_2/V.
\tag{CW2}
\]
All expectations conditional on N in this note use this same kernel.

## 3. Every first-degree q coefficient has a positive lower bound

After first-spin cluster signs have been integrated out,
\[
E[VU\mid N,q,\Omega]=\sum_{D\in\mathcal C(\Omega)}q_DW_D^2.
\tag{CW3}
\]
Define \(F_N(q)=E[VU\mid N,q]\), also integrating the independent original augmentation coins. For every \(K\in\mathcal K(N)\), let
\[
a_K(N)=E_q[F_N(q)q_K\mid N].
\tag{CW4}
\]
Then
\[
\boxed{a_K(N)\ge W_K^2.}
\tag{CW5}
\]

Here is the finite proof, including the single-component algebra retained from SSG. Hold all q-colors outside K and all augmentation coins fixed. The augmented graph outside K is the same for q(K)=+ and q(K)=-. Let its distinct plus components attached to K by successful original coins have weights \(c_i\), and its distinct minus components attached to K have weights \(d_j\). Define \(C=\sum_i c_i\) and \(D=\sum_jd_j\). The value of the right side of CW3 for q(K)=+ minus its value for q(K)=- is exactly
\[
(W_K+C)^2-\sum_i c_i^2
 +(W_K+D)^2-\sum_jd_j^2
\ \ge\ 2W_K^2.
\tag{CW6}
\]
Each attached outside component is counted once, regardless of the number of successful edges to K. Components not attached in either case cancel. Both inequalities \(C^2\ge\sum_i c_i^2\) and \(D^2\ge\sum_jd_j^2\) use the stated nonnegative source. Averaging the fair root color multiplies the difference by one half. Averaging the remaining independent colors and original coins proves CW5 for every K, not just a marked source component.

## 4. Orthogonality gives a completed geometric lower bound

The random variables \(q_K\) are orthonormal in \(L^2\) of the product color law conditional on N. Conditional Jensen and Bessel's inequality therefore imply
\[
\begin{split}
V^2E[U^2\mid N]
&\ge E_q[F_N(q)^2\mid N]\\
&\ge \sum_{K\in\mathcal K(N)}a_K(N)^2
\ge \sum_{K\in\mathcal K(N)}W_K^4.
\end{split}
\tag{CW7}
\]
In particular,
\[
\boxed{
E[U^2\mid N]\ge V^{-2}\sum_KW_K^4.
}
\tag{CW8}
\]
No independence of q conditional on \(\Omega\) is asserted. Orthogonality is used before conditioning on the augmented graph, under the original independent N-component color law. Also no independence of the two selected physical replicas is needed.

Now use any actual original current experiment and an integrable nonnegative completed weight j depending only on its marks, current record and current variables, before q, augmentation, physical signs and observation noises are drawn. The actual NS/LH completion is an instance when its auxiliary variables have been disintegrated as in its own definition. The optional root for an auxiliary lift is sampled through its normalized conditional kernel before these physical colors; its projection onto the original completed current data is the actual j. Conditional application of CW8 gives
\[
\boxed{
\int E[U^2\mid N,\text{original marks and current data}]\,j\,dP
\ge
\frac1{V^2}\int j\sum_{K\in\mathcal K(N)}W_K^4\,dP.
}
\tag{CW9}
\]
At fixed summable source all conditional moments are bounded by \(W^4/V^2\), so integrability of j is enough. An actually available bound \(j\le B\) may be retained but is not needed for this inequality. No complete-record j is moved outside an earlier-prefix compensator.

## 5. Countable version and unpaid input

The same argument holds on a countable locally finite graph under an already constructed conditional kernel with independent colors on the complete N-components, independent original coins, and the stated fair coloring of complete \(\Omega\)-components, with \(w\in\ell^1\) nonnegative. To avoid asserting a new percolation passage, suppose the current and augmented components used for the root-color operation are almost surely finite, as in the precise old critical-kernel construction if that premise has been independently paid.

For each fixed K its finite root-color comparison is valid with the same outside components and original coins. Every mass sum is bounded by W. First apply Bessel to an arbitrary finite set of N-components, then increase that set. All quantities are dominated by \(W^4\), and
\(\sum_KW_K^4\le W^4\). This proves CW7–9 directly in that stipulated countable kernel. It does not establish the existence or identification of that kernel from finite-current cylinders; that is a separate old-source obligation.

The coefficient one in CW8 cannot be enlarged as a universal fixed-kernel claim: when one complete current component contains the whole source, \(U=q_KW^2/V\), and equality holds.

For the real critical Gaussian source this is a usable, explicitly weighted sufficient condition:
\[
\liminf_R
\frac1{V_R^2}\int j_R
\sum_{K\in\mathcal K(N)}W_{R,K}^4\,dP_R>0
\quad\Longrightarrow\quad
\liminf_R u_{2,R}>0.
\tag{CW10}
\]
It does not prove the left side. Even replacing the selected source component by all current components leaves a genuine geometric fourth-mass payment. Positive completed mass, a hard marked path, small fresh-terminal prediction, or an unselected natural second moment is not silently substituted for it.

In particular the stronger expression \((\sum_KW_K^2)^2/V^2\) is not proved here. No monotonicity of conditional U-squared under insertion of an augmentation edge is used. The original full-mesh fixed-power non-Gaussian conformal-limit problem remains OPEN.
