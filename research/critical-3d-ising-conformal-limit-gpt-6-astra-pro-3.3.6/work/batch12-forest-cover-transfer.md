# Forest response covers: an exact transfer and a critical obstruction

Unit: Ising 3.3.6. Developer: root. Date: 2026-10-09, Asia/Shanghai. Submitted for complete nonparticipant review. This manuscript is new; all earlier proofs remain unchanged.

A positive cover of the **unnormalized** source response by lower-coupling forests transfers the reviewed forest fourth-deficit budget to a cyclic graph. The cover need not preserve the full spin law. The precise constant is given below. A second theorem then proves that no bounded-mass cover of this particular physical kind can dominate the Gaussian source in the full critical nearest-neighbour cubic model: every individual subforest has uniformly bounded susceptibility.

The cover idea was prompted by the linear branch's independently developed two-cut unicyclic construction. Its full UC proof is not a premise of this note. The finite transfer below instead uses the separately credited general clock monotonicity, LF and VO. The obstruction is for forests using the original physical vertices, nearest-neighbour edges and no larger couplings; it makes no statement about representations with changed couplings or extra vertices.

## 1. Original graph, source and adopted inputs

Let \(\mathsf H=(V,E,J)\) be a finite free zero-field pair ferromagnet, with finite \(J_e\ge0\). Fix a nonzero \(w\ge0\), retain
\[
 X=\sum_{x\in V}w_x\sigma_x,\quad
 C_H=E_HX^2>0,\quad
 F_H(i)=E_HX\sigma_i,\quad
 p_H(i)=F_H(i)^2,
 \tag{FC1}
\]
and define
\[
 K_H=-\frac12\kappa_{4,H}(X)
 =\frac{3C_H^2-E_HX^4}{2},\qquad
 \delta_H=K_H/C_H^2.
 \tag{FC2}
\]
For a finite observation subset \(I\subset V\),
\[
 c_{H,I}(i,j)=G_H(i,j)^2,\quad s_{H,I}=p_{H,I}/C_H,\quad
 \mathcal O_H(I)=
 \max_{\substack{a\ge0\\a^Tc_{H,I}a\le1}}(a^Ts_{H,I})^2.
 \tag{FC3}
\]
The empty subset gives zero. Finite energy gives strict positive definiteness for every nonempty \(c_{H,I}\). By [VO](batch11-positive-linear-optimization.md), (FC3) is also the original diagonal-design optimum and the obstacle minimum. No signed-coefficient optimum is substituted.

A comparison forest \(T\) is a zero-field free Ising law on the **same** finite vertex set, with \(0\le J^T_e\le J_e\) and with acyclic positive-edge support. Isolated vertices, zero couplings and zero source weights are allowed. The source vector \(w\) remains exactly the same. Write \(F_T,p_T,C_T,K_T,c_T\) for its own moments.

Three adopted facts are used, with their original scopes:

1. The full forest theorem [LF](batch11-linear-forest-budget.md) gives
   \[
   p_T^Tc_T^{-1}p_T\le2K_T.
   \tag{FC4}
   \]
   The inverse here is on the complete finite vertex set. An observation vector is extended by zero outside \(I\); this avoids any unproved principal-charge assertion.
2. GKS gives \(0\le G_T(i,j)\le G_H(i,j)\).
3. The normalized finite clock comparison, fully read and reconstructed in [the new source audit](../msg/batch12-clock-source-audit.md), gives pointwise fourth-Ursell monotonicity. Nonnegative source smearing therefore gives
   \[
   0\le K_T\le K_H.
   \tag{FC5}
   \]
   This is raw fourth-deficit monotonicity. It does not assert \(\delta_T\le\delta_H\).

The source variances in the forests may differ from \(C_H\). Equations (FC4)–(FC5) are deliberately written before dividing by any source variance.

## 2. Quadratic response-cover theorem

**Theorem FC-A.** Suppose finitely many comparison forests \(T_1,\ldots,T_m\) and deterministic coefficients \(\eta_j\ge0\) satisfy
\[
 p_H(i)\le\sum_{j=1}^{m}\eta_jp_{T_j}(i)
 \quad(i\in I).
 \tag{FC6}
\]
Put \(B=\sum_j\eta_j\). Then
\[
 \boxed{\mathcal O_H(I)\le2B^2\delta_H.}
 \tag{FC7}
\]
The coefficients and the selected forests may depend on the original finite graph, \(w\) and \(I\), but (FC6) concerns ordinary source responses in their respective free laws. It is not a configurationwise change of the original conditional experiment.

**Proof.** Fix a nonnegative vector \(a\) supported on \(I\) with \(a^Tc_Ha\le1\). Entrywise domination of the two nonnegative correlation matrices gives
\[
 a^Tc_{T_j}a\le a^Tc_Ha\le1.
\]
This uses \(a\ge0\); it is not a Loewner comparison of \(c_H-c_{T_j}\). Cauchy–Schwarz in the positive definite matrix \(c_{T_j}\), (FC4) and (FC5) yield
\[
 \begin{aligned}
 0\le a^Tp_{T_j}
 &\le
 \sqrt{a^Tc_{T_j}a}\,
 \sqrt{p_{T_j}^Tc_{T_j}^{-1}p_{T_j}}\\
 &\le\sqrt{2K_{T_j}}\le\sqrt{2K_H}.
 \end{aligned}
 \tag{FC8}
\]
Multiply (FC6) by \(a_i\), sum over \(i\), and then use (FC8):
\[
 a^Tp_H\le B\sqrt{2K_H}.
\]
Divide by the **original** \(C_H\), square, and maximize over the same admissible \(a\). This proves (FC7). If \(B=0\), (FC6) forces \(p_{H,I}=0\), so the conclusion remains valid without division by \(B\). \(\square\)

The same argument permits a positive finite measure over comparison forests. Pointwise (FC6) is then an integral, \(B\) is its total mass, and nonnegative integration of (FC8) proves the result. At fixed finite \(V\), every response is bounded by \(\|w\|_1\), so no measurability or integrability assumption beyond a measurable coupling family and finite mass is hidden.

### 2.1 A linear response cover

If instead \(\alpha_j\ge0\) and
\[
 F_H(i)\le\sum_j\alpha_jF_{T_j}(i)\quad(i\in I),
 \qquad S=\sum_j\alpha_j,
 \tag{FC9}
\]
then the weighted scalar Cauchy–Schwarz inequality gives
\[
 F_H(i)^2
 \le S\sum_j\alpha_jF_{T_j}(i)^2.
\]
Thus (FC6) holds with \(\eta_j=S\alpha_j\) and \(B=S^2\), proving
\[
 \boxed{\mathcal O_H(I)\le2S^4\delta_H.}
 \tag{FC10}
\]
The case \(S=0\) again means a zero response on \(I\). This explains the fourth power of the cover mass; it is not a source renormalization or a count of observation sites.

No identity of \(c_H\) with a mixture of forest covariances is needed. Nor does (FC10) transfer a full allocation posterior from one graph to another. Its output is an inequality for the original \((C_H,\delta_H,c_H,s_H)\).

### 2.2 What a bounded cover would pay

For the original two-replica law, keep \(q_i=\sigma_i\tau_i\),
\(m=E[X^2/C_H\mid q]\), \(d=E[XX'/C_H\mid q]\). The reviewed general nonnegative linear-source bound gives, for \(T_a=a^Tq_I\) with \(a^Tc_Ha\le1\), \(\ell_a=E(dT_a)=a^Ts_H\),
\[
 0\le b_\theta(a):=E[d\tanh(\theta T_a)]\le\theta\ell_a,
\]
and
\[
 b_\theta(a)\ge\theta(1-3\theta^2)\ell_a
 \quad(0\le\theta\le1/\sqrt3).
 \tag{FC11}
\]
For completeness, the lower bound follows from the nonnegative tail kernel
\(H(r)=E[d\,1_{\{T_a>r\}}]\), global-flip symmetry, and
\[
 b_\theta=2\theta\int_0^\infty\operatorname{sech}^2(\theta r)H(r)\,dr,\quad
 \ell_a=2\int_0^\infty H(r)\,dr,\quad
 E(dT_a^3)=6\int_0^\infty r^2H(r)\,dr\le9\ell_a.
\]
Use \(\operatorname{sech}^2x\ge1-x^2\). These are the existing VO/LF logistic ingredients, not a new posterior-FKG assertion.

If (FC6) holds, set \(\theta=[2\max(1,B)]^{-1}\le1/2\). Equations (FC7) and (FC11) give, for every admissible nonnegative \(a\),
\[
 b_\theta(a)^2\le\frac12\delta_H,\qquad
 \operatorname{Cov}(m+d,m-d\mid Y=y)
 =b_\theta(a)^2-\delta_H\le-\frac12\delta_H.
 \tag{FC12}
\]
Here \(P(Y=y\mid q)=[1+y\tanh(\theta T_a)]/2\) is the actual common binary channel. An optimizer of (FC3), which exists by VO, also has
\[
 b_\theta(a_*)^2\ge\frac{\theta^2}{16}\mathcal O_H(I).
 \tag{FC13}
\]
If the optimum is zero, take \(a_*=0\). Thus a uniform finite cover mass would give a fixed positive observation strength and a constant-order source signal. Nothing in this theorem constructs such a cover in the critical lattice.

## 3. Every physical cubic subforest is uniformly summable

Now let \(T\) be any finite or infinite forest whose vertices lie in \(\mathbb Z^3\), whose edges are nearest-neighbour lattice edges, and whose couplings obey
\[
 0\le J_e^T\le\beta_c<\infty,\qquad
 t=\tanh\beta_c\in(0,1).
\]
Use its zero-field free state. For two connected vertices, the exact forest two-point function is the product of edge tangents along the unique path. If they are disconnected, it is zero. The path contains at least \(|x-y|_1\) edges, so
\[
 0\le G_T(x,y)\le t^{|x-y|_1}.
 \tag{FC14}
\]
For an infinite forest, this is obtained by finite free exhaustion: any fixed connecting path is eventually contained in the exhaustion, and there is no alternate path outside the forest. The estimate therefore needs no claim about other infinite-volume boundary prescriptions.

The lattice sum is explicit:
\[
 \sup_{T,x}\sum_yG_T(x,y)
 \le L_\beta:=
 \sum_{z\in\mathbb Z^3}t^{|z|_1}
 =
 \left(\frac{1+t}{1-t}\right)^3<\infty.
 \tag{FC15}
\]
This bound is independent of volume, forest shape, choice of root and number of components. It uses the ambient physical distance, so the exponential growth of an abstract regular tree is not a counterexample to it.

For the same full Gaussian weights
\[
 w_R(y)=e^{-|y|^2/(2R^2)},\qquad R\ge1,
\]
\(0\le w_R\le1\), hence every such forest has
\[
 F_{T,R}(0)=\sum_yw_R(y)G_T(0,y)\le L_\beta.
 \tag{FC16}
\]
Vertices absent from a finite forest may be regarded as isolated; this leaves (FC14)–(FC16) valid.

## 4. The full critical source forces a diverging cover mass

In the prescribed homogeneous critical free state, \(F_{H,R}(0)=\lambda_R\), where \(\lambda_R=\sum_yw_R(y)G(y)\) is the original quantity from GO and WS.

**Theorem FC-B.** If a positive linear forest response cover of the form (FC9) dominates this critical response even just at the origin, its total mass satisfies
\[
 \boxed{S_R\ge\lambda_R/L_\beta.}
 \tag{FC17}
\]
If the quadratic cover (FC6) is used instead, then
\[
 \boxed{B_R\ge\lambda_R^2/L_\beta^2.}
 \tag{FC18}
\]
Both statements allow arbitrarily many forests, \(R\)-dependent forest choices and weights, or a positive finite mixture. They follow simply by substituting (FC16) into the required domination at \(i=0\). Thus increasing the number of forests without controlling their **total** mass does not evade the obstruction.

For the actual critical model, the already inspected Duminil-Copin–Panis input in [B10, SP11–SP12](batch10-spatial-response-bridge.md) gives
\[
 \lambda_R\ge
 c\,\frac{R^{3/2}}{\sqrt{\mathcal B(2R)}}.
\]
The classical infrared envelope, used in that same proof, gives \(\mathcal B(2R)\le CR\). Therefore
\[
 \lambda_R\ge cR,\qquad
 S_R\ge c_\beta R,\qquad B_R\ge c_\beta R^2.
 \tag{FC19}
\]
The fixed primary source for the first input is Duminil-Copin–Panis, arXiv:2404.05700v2, PDF equation (1.40), with the MMS and Gaussian-convolution comparison recorded in SP11–SP12. This note uses that previously inspected theorem and its existing review scope; it does not claim a fresh full proof of the external reflected-current theorem.

The obstruction already occurs in genuine finite free boxes. Fix \(R\). The finite-box response with source \(w_R1_\Lambda\) increases to \(\lambda_R\) as \(\Lambda\uparrow\mathbb Z^3\). Choose any sufficiently large box for which it is at least \(\lambda_R/2\). Every lower-coupling physical forest in that box still satisfies (FC16), so
\[
 S_{\Lambda,R}\ge\lambda_R/(2L_\beta),\qquad
 B_{\Lambda,R}\ge\lambda_R^2/(4L_\beta^2).
 \tag{FC20}
\]
This order of quantifiers requires no uniform outer-box depth as \(R\) varies.

Consequently, the particular forest-cover proof (FC7) cannot deliver a scale-uniform fourth-deficit comparison on the intended full critical source with \(I\) containing the origin: its required cover mass diverges at least quadratically in \(R\). Equivalently, the strength certified by (FC12) decreases with that mass. This does not assert that \(\mathcal O/\delta\) itself diverges, or that another proof cannot compare them. It rules out the bounded-mass hypothesis needed for this transfer.

## 5. Interpretation, scope and retained alternatives

The finite transfer and the critical obstruction describe the same physical issue. Forest comparison keeps a unique propagation path with the original edge attenuation. Critical susceptibility accumulates many alternative paths. A positive sum of physical forest responses can reproduce that accumulation only by paying increasing total mass; the raw fourth monotonicity does not remove this response loss.

A finite heterogeneous unicyclic graph can admit a two-cut cover of bounded mass, as developed independently in [the UC manuscript](batch12-linear-unicyclic-budget.md). Such a graph does not have the growing full-cubic response in (FC19). Its constant-order result and (FC17) are compatible.

This theorem does not cover hidden-spin replacements that change the coupling graph or strengthen effective interactions, signed linear combinations of forest responses, or a construction that preserves a source law by a different exact identity. None of those alternatives is asserted to work. It also does not apply a stochastic forest sampled from the original configuration as if it had the ordinary free forest law used in (FC4).

All source denominators, covariance constraints and weak-channel statements in Sections 1–2 refer to the original finite graph. Sections 3–4 add only the precisely stated physical cubic subforest restriction. No non-Gaussian scaling limit, critical exponent, full-mesh convergence, OS package or Möbius covariance is obtained.

## 6. Evidence and review boundary

The proof uses no numerical scans, symbolic programs or model simulations. LF, VO and SP11–SP12 are accepted earlier inputs; their original proofs and reviews remain read-only. The newly adopted clock premise is archived with its complete original review and the independent finite reconstruction in CKI. No general inverse-covariance M-matrix claim is used.

Root received the linear branch's two-cut candidate before developing this general transfer; this motivating contribution is explicit. Root did not provide a step used in the frozen UC proof, and UC is not assumed here. The physical subforest summability and its Gaussian-source obstruction were derived in this note. A distinct nonparticipant reviewer is requested for the complete FC1–FC20 manuscript, including the signed/positive distinction and the limits in FC20.

