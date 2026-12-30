# Independent review: native path capacity and fourth-defect lower bounds

Date: 2026-10-06. Reviewer: source_audit.
Complete reviewed draft: native-path-capacity-anchor.md.
Final reviewed SHA256: **98bc30e068c2dd2ea0a84f1e748df07b7adebf1a7d8360ee392cdc0278b9a6a3**.

The complete original draft was read and all displayed arguments were independently recalculated. Two precision corrections were requested, incorporated by the author, and reread: the distinction between repeated original and switched source labels in §2.1, and removal of an unused, undefined bubble/mass notation in §7. No proof or assumption was altered to avoid an obstruction. Other units remained read-only.

## Verdict

The finite capacity inequalities, the actual-model source-distance bound (4.7), the intrinsic-separation bound (5.2), the axial consequence (5.5), the composition with strict third-radial-moment growth, and the stated Lee–Yang consequences pass independent review.

The strongest unconditional combined conclusion is
\[
N^{3/4}\log(2+N)\,\delta_{f,N}\longrightarrow\infty,
\qquad
r_{1,N}=o\!\left(N^{3/8}\sqrt{\log(2+N)}\right),
\]
for every fixed nonzero nonnegative Schwartz f, along all sufficiently large real N. Here \(\delta_{f,N}\) is half the variance-normalized fourth deficit and \(r_{1,N}\) is the first positive imaginary MGF zero distance.

The result is a quantitative lower bound tending to zero in its displayed scale. It gives no positive limiting defect, no bounded first zero, no unique scaling law, and no fixed pure-power normalization. The final geometric discussion correctly identifies an additional random capacity estimate still needed.

## 1. Laws are preserved

The finite graph H is connected, free, zero-field and ferromagnetic, with finite positive couplings. With nonnegative nonzero weights w,
\[
V=\sum_{a,b}w_aw_bG_H(a,b),\qquad F_x=\sum_aw_aG_H(a,x).
\]
The ordered pair law is exactly \(w_aw_bG_H(a,b)/V\).

The native S is the marked component of the odd edges of one current with boundary \(\{a\}\triangle\{b\}\). Since the parity graph has that same boundary, distinct a,b belong to the same finite odd component. When a=b, the parity boundary cancels but the marked vertex remains part of the record; it is not discarded.

The independent K repeats the same ordered-pair experiment and adds a sourceless current on all of H, taking the complete positive-support component in the union. It is not a current restricted to S or to a deleted graph. The independent marks and the independent vacuum current do not modify the law of S.

The only comparison of those two laws is the already adopted finite peer theorem
\[
\delta\le\theta^{na}\le2\delta-\delta^2\le2\delta.
\]
Its fixed-commit source is [unit 2, native-augmented-collision.md](https://github.com/TheorySwampland/ising-model/blob/21bffd256553e5c1d07b0ba5a71c80418b238a84/research/critical-3d-ising-conformal-limit-2/msg/native-augmented-collision.md). Our prior complete finite audit explicitly separated this theorem from the unreviewed portions of the full-record localization package. The current proof needs only that finite theorem. No comparison involving two augmented components is substituted.

## 2. Augmented visit estimates: complete primary proof check

I directly reopened [Aizenman–Duminil-Copin, arXiv:1912.07973v4, Proposition A.3, equations (A.10)–(A.16)](https://arxiv.org/html/1912.07973v4#A2), including the proof through the deleted-component comparison. This is an arbitrary finite-graph current argument, valid here in dimension three; it is not an invocation of the paper's four-dimensional Gaussian theorem.

For fixed a,b and query x, same-domain switching gives
\[
G_H(a,b)P^{ab,\varnothing}(x\in K_a)
 =G_H(a,x)G_H(x,b).
\]
Keeping another query y in the same component gives
\[
G_H(a,b)P^{ab,\varnothing}(x,y\in K_a)
 =G_H(a,x)G_H(x,b)P^{ax,xb}(x\leftrightarrow y).
\tag{2.1}
\]
The two switched source pairs share x, so their union contains both original marks in the x component. Repeated labels are counted as labels while their parity sources cancel.

The comparison for the last probability can be independently checked without the inconsistent dummy labels in a few primary intermediate displays. Explore the complete component \(C_y\) under two sourceless currents and work on \(I=\{x\notin C_y\}\). Set
\[
\alpha=G_{H\setminus C_y}(a,x)/G_H(a,x),\qquad
\gamma=G_{H\setminus C_y}(x,b)/G_H(x,b),
\]
with a ratio zero when its other mark has been deleted. Both are in [0,1] by GKS. The nonconnection record densities relative to the double-vacuum record are
\(I\alpha\gamma,I\alpha,I\gamma,I\).
This follows by factoring the two exterior current partition functions; every edge crossing the full component has zero count. Thus
\[
I\alpha\gamma\ge I\alpha+I\gamma-I
\]
proves the complementary connection inequality
\[
P^{ax,xb}(x\leftrightarrow y)
 \le P^{ax,\varnothing}(x\leftrightarrow y)
   +P^{\varnothing,xb}(x\leftrightarrow y)
   -P^{\varnothing,\varnothing}(x\leftrightarrow y).
\tag{2.2}
\]
The indicator I is part of this integration and is not replaced by one.

If x=y, the nonconnection event is empty and the connection inequality is an equality. If a=x or b=x, the corresponding canceled switched pair gives a ratio equal to one on I. If the original marks satisfy a=b≠x, the two ratios are equal, but need not be one. The author's final text now states these cases correctly. The algebra works in all of them.

The one-visit identity in (2.1), including its double-vacuum specialization, identifies the three probabilities on the right of (2.2). Averaging with the unchanged pair weights cancels \(G_H(a,b)\) exactly and yields
\[
P(x\in K)=F_x^2/V,
\]
\[
P(x,y\in K)
 \le\frac{2G_H(x,y)F_xF_y-G_H(x,y)^2F_x^2}{V}.
\tag{2.3}
\]
The coarser upper bound drops the subtraction. Reversing x,y gives the stated optional maximum in that subtraction. No higher-visit extension follows from this argument, and none is used.

## 3. Capacity and adaptation to S

The denominator of the nonnegative capacity is positive for every nonzero admissible v because of the positive diagonal and nonnegative entries. The covariance Cauchy–Schwarz inequality gives
\[
(F\cdot v)^2
 =\operatorname{Cov}(M_w,M_v)^2
 \le V\,v^{\mathsf T}G_Hv.
\]
Thus this capacity is at most V. Measurability is harmless on a finite graph: after normalization \(\sum v=1\), the admissible domain for each vertex set is compact and the denominator stays positive.

Conditioning on a native record does not change the independent law of K. In the connected positive-coupling graph, every \(F_x>0\). For
\(Z=\sum_{x\in S}(v_x/F_x)\mathbf1_{\{x\in K\}}\),
\[
EZ=(F\cdot v)/V,\qquad
EZ^2\le(2/V)v^{\mathsf T}G_Hv.
\]
Also \(\{Z>0\}\subseteq\{K\cap S\ne\varnothing\}\). The second-moment inequality and the supremum over v prove the conditional hit bound. Averaging and using \(\theta\le2\delta\) gives
\[
\delta\ge\frac{E\operatorname{Cap}_{G_H}(F;S)}{4V}.
\]
The test can depend on the native record, including its marks, because only K is used for the conditional second moment.

Retaining (2.3) gives a valid improvement. After dividing by \(F_xF_y\) and symmetrizing the sum, the subtracted factor contains
\[
\frac12(F_x/F_y+F_y/F_x)\ge1.
\]
Therefore \(EZ^2\le V^{-1}v^{\mathsf T}L_Hv\), with the entrywise kernel
\(L_H=2G_H-G_H^2\).
For Ising spins \(0\le G_H\le1\), hence \(G_H\le L_H\le2G_H\). Nonnegative quadratic denominators stay positive. The proof neither needs nor asserts positive semidefiniteness of this entrywise kernel.

## 4. Native paths and their energy

The native odd component is connected in the nearest-neighbor graph and contains the retained marks. Let \(d=\|a-b\|_\infty\). Along any path from a to b, take the first vertex x_j on each radial shell j=0,…,d. One lattice step changes that radius by at most one, so these vertices exist and are distinct. The reverse triangle inequality gives
\(\|x_i-x_j\|_\infty\ge|i-j|\).

With
\[
\Gamma(j)=\sup_{\|z\|_\infty\ge j}G(z),\qquad
\mathscr R(d)=1+2\sum_{j=1}^d\Gamma(j),
\]
finite free-state domination \(G_H(x,y)\le G(y-x)\) yields
\[
\sum_{i,j}G_H(x_i,x_j)
 \le(d+1)+2\sum_{j=1}^d(d+1-j)\Gamma(j)
 \le(d+1)\mathscr R(d).
\]
The indicator test on these vertices therefore gives capacity at least
\(F_*^2(d+1)/\mathscr R(d)\) when the source potential on them is at least \(F_*\).

Only the selected shell vertices must remain in \(a+\Lambda_d\). The full native path or component may make arbitrary larger excursions; the argument does not require confinement. For coincident marks, the singleton marked vertex gives exactly the stated d=0 estimate.

## 5. Positive plateau and order of volume limits

A fixed nonzero nonnegative Schwartz f is positive on some fixed cube. The author's choice of an eight-times wider cube leaves more than enough room for:

- the inner set of first source marks;
- displacements z of size at most \(R=\lfloor\rho N\rfloor\);
- all selected shell vertices of their paths;
- the additional radius-R translate used to bound their source potential.

Thus \(F_x\ge m\chi_R\) uniformly on a deterministic finite set containing every possible selected vertex. This set is finite at each fixed N regardless of the native record.

The source \(w_{N,x}=f(x/N)\) is absolutely summable at each fixed N. In increasing finite free boxes, every fixed \(F_{L,x}\) increases to \(F_x\). The finitely many sites just described consequently satisfy \(F_{L,x}\ge m\chi_R/2\) for all sufficiently large L; the threshold may depend arbitrarily on N.

The spin moments through degree four converge at fixed N by dominated summation over label tuples. The dominating sum is \(\|w_N\|_1^k\), since spin correlations are bounded by one. In particular \(V_L\to V_{f,N}>0\) and \(\delta_L\to\delta_{f,N}\). No convergence of the native record, K, or a nonlocal current event is being inferred.

Averaging capacity only over the ordered pairs \(a\in I_N,b=a+z\) gives
\[
\delta_L\ge
 \frac{m^4\chi_R^2}{16V_L^2}
 \sum_{a\in I_N}\sum_{z\in\Lambda_R}
 G_{H_L}(a,a+z)\lambda(\|z\|_\infty).
\]
The constants and both variance factors are correct: one comes from the capacity-to-defect bound, the other from the source-pair probability. Coincident marks contribute the legitimate z=0 term.

The right side is a deterministic finite sum. Pass L to infinity first, then use \(|I_N|\ge c_fN^3\),
\(V_{f,N}\le C_fN^3\chi_{\lfloor N\rfloor}\), and
\(\chi_R\ge c_f\chi_{\lfloor N\rfloor}\).
The final comparison is the correct direction of the all-ratio sliding infrared inequality. It yields exactly (4.7).

The Schwartz variance estimate follows from the autocorrelation envelope and dyadic displacement shells; decay exponent greater than two suffices because the susceptibility grows at most quadratically relative to the reference scale. The rounded positive cube and \(R\asymp N\) comparisons are uniform for all large real N. No finite-volume lower bound uniform jointly in L and N is required.

## 6. Derived rates

For the intrinsic-separation bound, \(\chi_r\le C(1+r)^2\) allows a fixed small \(\varepsilon\) and
\(r=\lfloor\varepsilon\sqrt{\chi_R}\rfloor\)
with \(1\le r\le R\) and \(\chi_r\le\chi_R/2\) at large N. The path denominator is at most \(C\log(2+d)\), and \((d+1)/\log(2+d)\) is increasing. At least half the radial susceptibility lies beyond r. This gives
\[
\delta_{f,N}\ge
 c_f\chi_N^{3/2}/[N^3\log(2+\chi_N)].
\]
The interpretation as a positive fraction of the original source-pair law is justified by the plateau lower weights and the same upper bound on V. It does not require separation proportional to N.

The outer-shell bound separately gives
\[
\delta_{f,N}\ge c_fNq(3\lfloor\rho N\rfloor)/\log(2+N).
\]
The previously independently reviewed strict axial theorem then gives \(N\delta_{f,N}\to\infty\). The draft correctly avoids claiming that the susceptibility bound alone proves this conclusion.

The composition with
\(A_3(L)/L^{9/4}\to\infty\)
has its own complete weighted-moment review. Shell j supplies a lower term of order \((j+1)^3q(3j)\), and grouping the A₃ indices in blocks of three supplies the reverse comparison needed here. The direction uses q decreasing and requires no scale ratio of q. It proves
\[
N^{3/4}\log(2+N)\delta_{f,N}\to\infty.
\]
The matching Lee–Yang rate follows from
\[
2\delta_{f,N}=3\sum_jp_{j,N}^2,\quad
\sum_jp_{j,N}\le1,\quad
p_{1,N}\ge2\delta_{f,N}/3.
\]
Thus \(r_{1,N}\le\sqrt{3/\delta_{f,N}}\), giving both the weaker \(o(\sqrt N)\) and the strongest displayed bound. These calculations require no assertion that a single canonical factor is a probability MGF.

Under the explicitly additional envelope with \(1<p\le3/2\), the path energy denominator is bounded because \(\sum_jj^{-p}<\infty\). The outer shell then gives \(\delta_{f,N}\ge c_fN^{1-p}\) and the stated zero bound. At p=1, the same reasoning keeps the logarithm. No stronger envelope is silently supplied by the actual-model inputs.

## 7. Geometric limitation

The deterministic example also passes. An even-sided grid cube has a Hamiltonian cycle; successive layers can be spliced using alternating disjoint matching edges while preserving one cycle. Attaching an outward straight path at a boundary cycle vertex creates odd degree only at that attachment vertex and the remote endpoint. Setting count one on these edges and zero elsewhere realizes a positive-weight finite current with that native odd component.

With cube side \(r\asymp N^{p/3}\), the component has order \(N^p\) vertices and diameter of order N. Capacity for a nonnegative kernel is subadditive over a union: split a nonnegative test into disjoint pieces, discard nonnegative cross energy, and apply scalar Cauchy–Schwarz. The diagonal bounds path capacity above by its number of vertices. The lower power envelope bounds cube capacity above by \(Cr^p\). Therefore
\[
\operatorname{Cap}_G(T_N)
 \le C(N+N^{p^2/3})\le C'N,
\]
while the path itself gives a lower bound of order N.

This is a valid counterexample to a deterministic inference of capacity \(N^p\) from native admissibility, mass \(N^p\), and diameter N. It is not a probabilistic counterexample for the critical source law. The final text appropriately assumes that mass only for purposes of this geometry argument, and imports no unreviewed native-mass theorem.

## 8. Evidence boundary

The proof uses finite source switching, finite deleted-component factorization, the already reviewed finite native–augmented comparison, actual-state MMS/infrared inputs, and ordinary convergence of spin moments. It does not need IIC localization, complete-record convergence, a near-critical response estimate, or a current coupling across macroscopic scales.

The finite exact checker is a separate regression artifact. I read its definitions to verify that its native and augmented records match those in this proof; its numerical or exact test outputs are not used in place of the analytic arguments above.

The new result is a substantive quantitative lower bound. The missing non-Gaussian anchor has been reduced further to macroscopic capacity under the actual native law, but that positive-order capacity statement has not been proved. The source normalization, full-sequence law, and conformal target remain open.

