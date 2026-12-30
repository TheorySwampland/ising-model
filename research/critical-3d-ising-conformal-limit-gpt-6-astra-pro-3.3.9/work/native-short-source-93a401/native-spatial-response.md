# Source-potential cancellation for native occupation and a localized capacity quantile

Unit **Ising 3.3.10**. Contribution by `/root/native_route`, 2026-10-12 UTC. Mathematical source checkpoint: `19160e9dede421565ba20ad4490b228bbfda5ea0`. The complete independent non-contributor review by `/root/native_review` has passed; see [the exact-byte review](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/msg/batch20-native-spatial-review.md). It binds the 40,300-byte / 499-LF mathematical freeze, Git blob `666c9631245d3bfe7e665104914cd39eb83f324c` and SHA-256 `1ff4f9a9e4ba177cb6fc2c2545babafe2b879ee8bc0cb5e6c542d6d59ed9e890`. The author has read the complete review and accepts all its model, normalization, source, scope and limit-order boundaries. This canonical integration changes this publication-status text only; the mathematical body remains unchanged. Root supplied the checkpoint and research direction; `/root/stress_route` supplied the pointer to SPC. Those routing acts are not a claim that either agent proved the results below.

## 1. Result, credit, and the remaining original target

The original target remains the non-Gaussian conformal scaling limit of the critical nearest-neighbor three-dimensional Ising model. The native-capacity route would need a scale-independent lower bound
\[
 E_{Q_w}\operatorname{Cap}_G(F;S)\ge cV,
 \qquad F=Gw,\quad V=w^{\mathsf T}Gw,
 \tag{NSR1}
\]
for a suitable actual source family, followed by the other field-limit and conformal obligations. This note does not prove NSR1. Every random set below is identified by its actual law.

The finite result is a source-uniform quadratic comparison. Put
\[
 K_{xy}=G_{xy}^{\,2},\qquad
 H_{xy}=\frac{2G_{xy}^{\,2}}{1+G_{xy}},\qquad
 \delta=\frac{3V^2-E M_w^4}{2V^2},\qquad
 \kappa=2\delta-\delta^2.
\]
For every deterministic nonnegative vertex test \(g\), under the original native law,
\[
 \boxed{\quad
 \left(E_{Q_w}\sum_{x\in S}g_x\right)^2
 \le E_{Q_w}\frac{\operatorname{Cap}_G(F;S)}{V}
          \ g^{\mathsf T}Hg
 \le\kappa\,g^{\mathsf T}Hg .\quad}
 \tag{NSR2}
\]
The source potential cancels inside the averaged trial energy. This removes a lower bound on the source potential from this occupation upper bound. It does not replace a random normalized mass denominator by its mean.

Combining NSR2 with the already proved native-decoration comparison [ND, (8)][ND] yields a finite two-point-only lower bound. If \(h_x=w_x/F_x\) on \(\{w_x>0\}\), and zero elsewhere, then
\[
 \boxed{\quad
 E_{Q_w}\frac{\operatorname{Cap}_G(F;S)}{V}
 \ge\frac1{(Kh)^{\mathsf T}H(Kh)},\qquad
 \delta\ge1-\sqrt{1-\frac1{(Kh)^{\mathsf T}H(Kh)}}
 \ge\frac1{4h^{\mathsf T}K^3h}.\quad}
 \tag{NSR3}
\]
Here \(K^3\) is the ordinary matrix product. No positivity of the full quadratic form of \(H\) on signed vectors is asserted or used. Its entries are nonnegative and its diagonal is one.

For the prescribed infinite critical state and the full Gaussian source at every sufficiently large **real** scale \(R\), a second result concerns the actual native odd component \(S\). Define
\[
 w_R(x)=e^{-|x|_2^2/(2R^2)},\quad
 \lambda_R=(G*w_R)(0),\quad V_R=w_R^{\mathsf T}Gw_R,
 \quad \mathcal B_R=\sum_z e^{-|z|_2^2/(4R^2)}G(z)^2.
\]
There are constants \(M,c,\eta>0\), independent of real \(R\), such that
\[
 \boxed{\quad
 Q_{w_R}\left(S\subset Q_{MR},\quad
    \frac{\operatorname{Cap}_G(F_R;S)}{V_R}
    \ge c\,\frac{\lambda_R^2}{R^3\mathcal B_R^3}\right)
 \ge\eta .\quad}
 \tag{NSR4}
\]
This is a localized positive-probability capacity statement for \(S\), not a replacement of \(S\) by a larger component. It uses ND's conditional comparison, NP's two-visit estimate, and CT's all-real complete-component containment. SPC already proved the same numerical mean-capacity/Binder floor for the larger first-current positive component \(T\). Under a two-sided power law, NA already proved the numerical Binder rates obtained by evaluating NSR4. Those rates and the square-root dependence on \(\delta\) are therefore not claimed as new. The new statements presented here are NSR2's source-uniform weighted form, its deterministic convolution consequence, and NSR4's quantified statement for the native random set.

## 2. Exact finite objects and adopted proved interfaces

Let \(\Lambda\) be a finite graph with finite nonnegative pair couplings and zero field. All edges and all source normalizers are those of this graph. Write \(G_{xy}=E_\mu\sigma_x\sigma_y\). Fix a nonzero nonnegative source \(w\), set \(M_w=\sum_xw_x\sigma_x\), \(F=Gw\), and \(V=E M_w^2>0\).

Choose ordered physical source marks \((a,b)\) with probability \(w_aw_bG_{ab}/V\), and sample the original current with parity source \(\{a\}\triangle\{b\}\). Let

- \(S\) be the vertex set of the complete marked **odd-edge** component, and \(\xi\) its odd edge set;
- \(T\) be the complete marked positive-support component of that same single current;
- \(C\) be the complete marked positive-support component after adding one independent full-domain vacuum current.

They can be constructed together so that \(S\subseteq T\subseteq C\). The native record is \(\mathscr N=(a,b,S,\xi)\), with law \(Q_w\); it does not retain even counts or a background current. Diagonal marks remain physically marked even though their parity source cancels. In particular the empty odd graph with coincident marks has a marked singleton. A pair with \(G_{ab}=0\) has zero source probability; unnormalized identities cover it without defining a conditional current law with zero normalizer.

For a deterministic vertex set \(A\), define
\[
 \operatorname{Cap}_G(F;A)
 =\sup_{\substack{b\ge0,\ b\ne0\\\operatorname{supp}b\subseteq A}}
       \frac{(F\cdot b)^2}{b^{\mathsf T}Gb},
 \qquad c_w(A)=\frac{\operatorname{Cap}_G(F;A)}V,
 \tag{NSR5}
\]
with value zero for the empty set. Finite-coupling Ising has full spin support, so \(G_A\) is strictly positive definite for every nonempty finite \(A\). Cauchy–Schwarz in the spin covariance space gives \(0\le c_w(A)\le1\). These are the original spin covariance and source potential, with no identification with a reflected Hilbert kernel or an FK cluster weight.

Three proved interfaces are used. Their complete operative source texts were read at the stated checkpoint; Section 8 records exact source identities and the limits of this source audit.

**Prediction/capacity upper bound.** The source here is specifically [native-prediction-hit-kernel.md][NP], not the older file native-path-capacity-anchor.md, which also uses equation labels beginning with NP. In the former file NP7 defines the signed linear prediction energy \(\mathcal L_w(A)\), and NP9–NP10 give
\[
 \operatorname{Cap}_G(F;A)\le\mathcal L_w(A)
 \le\mathcal P_w(A)
 :=\operatorname{Var}_\mu(E_\mu[M_w\mid\sigma_A])
 \le V\,p_w(A).
 \tag{NSR6}
\]
Here \(p_w(A)\) is the probability that an independently sampled augmented \(w\)-component hits the deterministic set \(A\). First calculate this deterministic spin-prediction function of \(A\); then evaluate it at a separately sampled native \(S\). NP13 gives, after averaging the original native record,
\[
 \delta\le E_{Q_w}p_w(S)\le2\delta-\delta^2=\kappa.
 \tag{NSR7}
\]
Thus \(E_{Q_w}c_w(S)\le\kappa\). NP14 itself is stated for the normalized mean prediction energy \(\mathfrak P\), as \(\delta\ge1-\sqrt{1-\mathfrak P}\ge\mathfrak P/2\); NP15 uses the standardized fourth deficit \(B_w=2\delta\). The capacity assertion here is the explicit consequence of NP7–NP15, not a quotation identifying their prediction energy with positive capacity.

For law precision, the native/augmented comparison in NP13 retains the full conditional current factors. If \(D=\Lambda\setminus S\), \(\ell=1-V_D/V\), \(a\) is the exterior partition-ratio quotient and \(b\) the product of the crossing \(\operatorname{sech}\) factors, the conditional formulas are
\[
 1-p_w(S)=(1-\ell)E a^2,\qquad
 1-\rho(S)=(1-\ell)E(ab),\qquad 0<a\le b\le1.
\]
Cauchy–Schwarz gives \(p_w(S)\le2\rho(S)-\rho(S)^2\), and the original physical meeting identity gives \(E\rho=\delta\). The cemetery case \(V_D=0\) has \(\ell=\rho=p_w=1\). No equality of native and augmented laws enters NSR7.

**Sharpened augmented two-visit upper bound.** NP19 and NP24 imply, for distinct \(x,y\) and \(g_0=G_{xy}<1\),
\[
 \begin{split}
 P(x,y\in C)
 &\le\frac{2g_0F_xF_y-g_0^2(F_x^2+F_y^2)}{V(1-g_0^2)}\\
 &\le\frac{F_xF_y}{V}\frac{2G_{xy}}{1+G_{xy}}.
 \end{split}
 \tag{NSR8}
\]
The first line retains the exact two-observation posterior remainder from NP19; the second uses \(F_x^2+F_y^2\ge2F_xF_y\). For \(x=y\), the singleton switching identity is exactly
\[
 P(x\in C)=F_x^2/V.
 \tag{NSR9}
\]
Use NSR9 directly on the diagonal, rather than substituting \(g_0=1\) in a singular quotient. For distinct vertices with \(G_{xy}=0\), both sides of NSR8 vanish. All repeated source marks remain present. The matrix with entries \(2G_{xy}/(1+G_{xy})\), and the matrix \(H\), are not asserted to be positive semidefinite.

**Native conditional completion upper bound.** ND's Proposition 1, equation (3), states, for every deterministic query set \(J\),
\[
 P(C\cap J\ne\varnothing\mid\mathscr N)
 \le P_{\Lambda}^{0,0}(S\longleftrightarrow J).
 \tag{NSR10}
\]
On the right \(S\) is the now fixed native set and the probability uses an independent pair of vacuum currents on the same **full** graph. ND proves this by revealing the complete query components and retaining the crossing \(\operatorname{sech}\) factors in the exact conditional avoidance sum; even-partition vertex log-supermodularity supplies the termwise comparison. It is not a claim that the added vacuum is sampled on \(\Lambda\setminus S\). Querying one vertex and using the vacuum switching identity and a union bound gives
\[
 P(z\in C\mid\mathscr N)\le\sum_{x\in S}G_{zx}^2.
 \tag{NSR11}
\]
In particular, if \(q_x=Q_w(x\in S)\) and \(r_z=F_z^2/V\), then the already proved ND8 is
\[
 Kq\ge r\quad\hbox{entrywise}.
 \tag{NSR12}
\]
This is an upper comparison on conditional completion followed by an averaged lower requirement on native occupation. Neither direction supplies the augmented singleton formula for native occupation itself.

## 3. Proof of the weighted native occupation comparison

Fix \(g\ge0\). A vertex in \(S\) is connected by positive-coupling edges to a source mark of positive weight; hence \(F_x>0\) for every \(x\in S\). This also handles disconnected finite graphs. Set \(g_x/F_x=0\) when \(F_x=0\); those vertices have zero native occupation.

For each native set put
\[
 m_g(S)=\sum_{x\in S}g_x,\qquad
 I_g(S)=V\sum_{x,y\in S}
          \frac{g_xg_yG_{xy}}{F_xF_y}.
 \tag{NSR13}
\]
Take \(b_x=g_x\mathbf1_{\{x\in S\}}/F_x\) in NSR5. If \(m_g=0\), the next inequality is immediate; otherwise this is an admissible nonzero nonnegative test and gives the samplewise inequality
\[
 m_g(S)^2\le c_w(S)I_g(S).
 \tag{NSR14}
\]
Because \(S\subseteq C\), NSR8–NSR9 imply
\[
 \begin{split}
 E_{Q_w} I_g(S)
 &=V\sum_{x,y:F_xF_y>0}
       \frac{g_xg_yG_{xy}}{F_xF_y}
          P(x,y\in S)\\
 &\le\sum_{x,y:F_xF_y>0}g_xg_y
             \frac{2G_{xy}^2}{1+G_{xy}}
 \le g^{\mathsf T}Hg.
 \end{split}
 \tag{NSR15}
\]
The last extension of the sum uses entrywise nonnegativity. This is the cancellation of \(F_xF_y/V\). Apply Cauchy–Schwarz to NSR14 under the **unchanged native law**:
\[
 E m_g\le E\sqrt{c_w(S)I_g(S)}
      \le\sqrt{E c_w(S)}\sqrt{E I_g(S)}.
\]
Together with NSR7 and NSR15 this proves NSR2. There is no assumed independence between mass and energy, no division by a native mean, and no use of the augmented law to assert a native lower quantile.

Equivalently, define the nonnegative-test functional
\[
 \mathcal C_{H,+}(q)
 =\sup_{g\ge0,\ g\ne0}
       \frac{(g\cdot q)^2}{g^{\mathsf T}Hg}.
\]
Since \(H_{xx}=1\) and \(H\ge0\) entrywise, its denominator is positive for every such test. NSR2 says
\[
 \mathcal C_{H,+}(q)\le E_{Q_w}c_w(S)\le\kappa.
 \tag{NSR16}
\]
This definition and proof only use the nonnegative cone; no signed-kernel capacity theorem is being invoked.

### 3.1 Consequence from an upper envelope alone

In the original infinite critical state, suppose only the additional upper bound
\(G(x)\le C(1+|x|)^{-p}\), where \(0<p\le3/2\). Fix \(L>0\). For every real \(R\ge1\) and \(D\subseteq Q_{LR}\), the deterministic lattice sum satisfies
\[
 \mathbf1_D^{\mathsf T}H\mathbf1_D
 \le2\sum_{x,y\in Q_{LR}}G(x-y)^2
 \le C_L\begin{cases}
 R^{6-2p},&p<3/2,\\
 R^3\log(2+R),&p=3/2.
 \end{cases}
\]
Apply NSR2 after the fixed-source passage in Section 6 and use \(\kappa\le2\delta\):
\[
 E_{Q_w}|S\cap D|
 \le C_L\begin{cases}
 R^{3-p}\sqrt\delta,&p<3/2,\\
 R^{3/2}\sqrt{\delta\log(2+R)},&p=3/2.
 \end{cases}
 \tag{NSR17}
\]
The source may be any nonzero nonnegative summable \(w\); its defect \(\delta\) is always calculated for that very source. No lower variance or local lower bound on \(F\) is a premise of NSR17. The usual critical infrared upper bound \(p=1\) therefore gives \(E|S\cap Q_{LR}|\le C_LR^2\sqrt\delta\). This is an upper bound and does not produce macroscopic native mass. NA15 and the square-root supplement to NT already proved the corresponding square-root dependence for the specified source families under a two-sided power bound; the weakened source/potential hypotheses and weighted quadratic form are what is added here.

### 3.2 Finite local attenuation as an application

Let \(t'_e=s_et_e\), \(0<s_e\le1\), for a deterministic finite set of edges, with the same source \(w\). Denote the perturbed native law and its own variance by \(Q'_w,V'\). NT1–NT4 give the exact record density, using \(J_U=Z_U^{\rm ev}(t')/Z_U^{\rm ev}(t)\),
\[
 \frac{dQ'_w}{dQ_w}(\mathscr N)
  =\frac{\left(\prod_{e\in\xi}s_e\right)J_{\Lambda\setminus S}}
         {J_\Lambda(V'/V)},\qquad
 J_{\Lambda\setminus S}\ge J_\Lambda.
\]
The product is over changed odd edges only. With \(W(\mathscr N)=\prod_{e\in\xi}s_e\), one has \(E W\le V'/V\le1\) and \(dQ'_w/dQ_w\ge W\). Hence, for \(\|P-Q\|_{\rm TV}=\sup_A|P(A)-Q(A)|\),
\[
 \max\{1-V'/V,\ \|Q'_w-Q_w\|_{\rm TV}\}
 \le E(1-W)\le\sum_e(1-s_e)Q_w(e\in\xi).
\]
Set \(g_x=\tfrac12\sum_{e\ni x}(1-s_e)\). Both endpoints of an edge in \(\xi\) belong to \(S\), so the final sum is at most \(E\sum_{x\in S}g_x\). Therefore
\[
 \max\{1-V'/V,\ \|Q'_w-Q_w\|_{\rm TV}\}
 \le\min\{1,\sqrt{\kappa\,g^{\mathsf T}Hg}\}.
 \tag{NSR18}
\]
The density theorem is credited to NT and its Laplace input, not introduced here. NSR18 is its direct combination with NSR2, valid without a lower source-potential hypothesis. It controls the native parity record, not all even integer counts or an FK configuration. The actual critical infinite-state version for fixed positive attenuation on finitely many edges follows in the established order: fix the source and perturbation, exhaust the free outer graphs using NT's bounded record density, then vary the source scale.

## 4. Deterministic convolution lower bounds

Let \(h\ge0\) be any deterministic finite-graph test and set \(g=Kh\ge0\). Symmetry of \(K\) and NSR12 give
\[
 h\cdot r\le h^{\mathsf T}Kq=(Kh)\cdot q.
\]
Apply NSR2 to this \(g\):
\[
 \boxed{\quad
 (h\cdot r)^2
 \le E_{Q_w}c_w(S)\,(Kh)^{\mathsf T}H(Kh)
 \le\kappa\,(Kh)^{\mathsf T}H(Kh).\quad}
 \tag{NSR19}
\]
All quantities on the outside are computed from the original two-point function and deterministic tests. No posterior, alternative component law, or unknown native mean occurs in their denominator.

Choose \(h_x=w_x/F_x\) on the positive support of \(w\), and zero elsewhere. Since \(F_x\ge w_x>0\) there,
\[
 h\cdot r=\frac1V\sum_xw_xF_x=1.
\]
Set \(\mathcal I=(Kh)^{\mathsf T}H(Kh)\). NSR19 and \(E c_w(S)\le1\) imply \(\mathcal I\ge1\); thus the square root in NSR3 is real. The map \(u\mapsto2u-u^2\) increases on \([0,1]\), so
\[
 \delta\ge1-\sqrt{1-1/\mathcal I}
       \ge\frac1{2\mathcal I}.
\]
Entrywise \(H\le2K\), and \(Kh\ge0\), whence
\[
 \mathcal I\le2(Kh)^{\mathsf T}K(Kh)=2h^{\mathsf T}K^3h.
\]
This proves NSR3, including its constants and the ordinary, rather than entrywise, cube.

**Scope of the denominator.** Every finite-graph cost in this argument is finite and defined explicitly. An infinite-graph version is valid if the displayed nonnegative sums are finite, by first truncating the deterministic tests and then using monotone convergence. Finiteness is a hypothesis to be paid, not a consequence of the notation. For a compactly supported \(h\), the upper envelope \(G(x)\lesssim(1+|x|)^{-p}\) with \(p>1\) makes the far double integral of three squared kernels summable; its simultaneous far-scale shell has order \(L^{6-6p}\). Under only the infrared envelope \(p=1\), that majorant has a logarithmic far-scale divergence. The infrared estimate alone consequently does not bound the infinite \(K^3\) cost. This statement concerns failure of that majorant to pay the cost; it does not assert divergence of the actual critical Ising cost.

The elementary independent-spin example checks the law and normalization without serving as evidence for a critical lower amplitude: if \(G=I\), then \(S\) is the singleton mark with law \(q_x=w_x^2/V\), \(H=K=I\), and \(E c_w(S)=\sum_xq_x^2=\mathcal C_{H,+}(q)\). The first inequality in NSR16 is exact in this example. The further \(\kappa\) comparison is not claimed to be exact.

## 5. An all-real localized native capacity quantile

Return to the prescribed critical zero-field nearest-neighbor free state on \(\mathbb Z^3\). All infinite components in this section use its established source-current-plus-full-vacuum law. Let \(Q_s=\{x:|x|_\infty\le s\}\), with real radii rounded by this definition. Write \(w=w_R\), \(\lambda=\lambda_R\), \(F=Gw\), \(V=V_R\), \(W=\sum_xw_x\), and \(\mathcal B=\mathcal B_R\).

### 5.1 Gaussian inputs and complete-component containment

CT4 supplies, at every real \(R\ge1\),
\[
 W\asymp R^3,\qquad F_x\le\lambda,\qquad
 cW\lambda\le V\le W\lambda.
 \tag{NSR20}
\]
These bounds require no selected scale or lower power law. For the lower potential bound needed only in this section, evenness of \(G\) gives directly
\[
 \begin{split}
 F_x
 &=w_x\sum_zG(z)w_z e^{x\cdot z/R^2}\\
 &=w_x\sum_zG(z)w_z\cosh(x\cdot z/R^2)
 \ge\lambda w_x.
 \end{split}
 \tag{NSR21}
\]
The sums converge absolutely at each fixed \(R,x\). In particular this is a Gaussian identity/inequality, not an assumption of a matching power envelope.

CT9 proves constants \(C_{\rm CT},R_0\) such that, uniformly over all real \(R\ge R_0\), \(M\ge4\),
\[
 P(C\not\subset Q_{MR})\le C_{\rm CT}/M.
 \tag{NSR22}
\]
Its law is the complete pair-source-plus-vacuum positive component. Precisely, CT6 first proves an **unnormalized** escape-mass bound in every finite induced free outer graph \(U\) containing \(Q_{MR}\) and its external vertex boundary. Put \(w^{(U)}=w_R\mathbf1_U\) and \(V_{R,U}=\operatorname{Var}_U(M_{w^{(U)}})\). In this notation that finite bound is
\[
 \frac{V_{R,U}}{V_R}\,
 Q^{U}_{w^{(U)}}(C\not\subset Q_{MR})\le C_{\rm CT}/M.
\]
It uses the retained reflected screen, MMS averaging, the sliding infrared inequality and the full Gaussian tail, with no SQ input. At each fixed \(R,M\), \(V_{R,U}\to V_R\) and complete-record TV yield the infinite normalized probability NSR22. No uniform lower bound on \(V_{R,U}/V_R\) over all such outer graphs is assumed. Since \(S\subseteq C\), NSR22 also bounds the escape probability of the native set; it does not equate their laws.

### 5.2 A conditional argument gives a native mass quantile

Define positive random measures
\[
 \mu_S(x)=\frac{w_x}{\lambda}\mathbf1_{\{x\in S\}},\qquad
 \mu_C(x)=\frac{w_x}{\lambda}\mathbf1_{\{x\in C\}},
 \qquad m_S=\sum_x\mu_S(x),\quad m_C^0=\mu_C(Q_R).
\]
By the singleton identity, NSR20 and NSR21,
\[
 E m_C^0=\frac1{\lambda V}\sum_{x\in Q_R}w_xF_x^2
 \ge\frac{\sum_{x\in Q_R}w_x^3}{W}\ge a_0>0,
 \tag{NSR23}
\]
where \(a_0\) is a fixed constant, decreased if necessary so that \(a_0\le1\). The last comparison is the elementary count of lattice points in \(Q_R\) and \(W\asymp R^3\). The unsharpened consequence \(P(x,y\in C)\le2G_{xy}F_xF_y/V\), together with \(F\le\lambda\), gives
\[
 E(m_C^0)^2\le E\mu_C(\mathbb Z^3)^2
 \le\frac2{V\lambda^2}\sum_{x,y}w_xw_yG_{xy}F_xF_y
 \le2.
 \tag{NSR24}
\]
Choose once and for all \(M\ge4\) so large that
\(\sqrt{2C_{\rm CT}/M}\le a_0/2\). Let
\[
 E_M=\{S\subset Q_{MR}\},\qquad Z=m_C^0\mathbf1_{E_M}.
\]
Since \(E_M^c\subseteq\{C\not\subset Q_{MR}\}\), Cauchy–Schwarz with NSR22–NSR24 yields
\[
 E Z\ge a_0/2,\qquad E Z^2\le2.
 \tag{NSR25}
\]

The conditional completion inequality NSR11, in the integrated infinite-law form justified in Section 6, implies
\[
 E[Z\mid\mathscr N]
 \le\mathbf1_{E_M}\sum_{x\in S}\sum_{z\in Q_R}
                  \frac{w_z}{\lambda}G(z-x)^2.
 \tag{NSR26}
\]
On \(E_M\), all displacements in this double sum lie in \(Q_{(M+1)R}\). Define fixed constants
\[
 e_M=e^{-3M^2/2},\quad b_M=e^{3(M+1)^2/4},\quad A_M=b_M/e_M.
\]
Then
\[
 \sum_{u\in Q_{(M+1)R}}G(u)^2\le b_M\mathcal B,
 \qquad |S|/\lambda\le m_S/e_M\quad\hbox{on }E_M.
\]
Consequently
\[
 E[Z\mid\mathscr N]\le Y:=A_M\mathcal B\,m_S\mathbf1_{E_M}.
 \tag{NSR27}
\]
For \(a=a_0/4\), the event \(\{Y\le a\}\) is native-record measurable. Using conditional expectation on that event and Cauchy–Schwarz on its complement gives
\[
 E Z\le a+\sqrt{E Z^2\,P(Y>a)}.
\]
NSR25 therefore proves
\[
 Q_w\left(E_M,\ m_S>\frac{b_0}{\mathcal B}\right)\ge\eta_0,
 \qquad b_0=\frac{a_0}{4A_M},\quad\eta_0=\frac{a_0^2}{32}.
 \tag{NSR28}
\]
This is a constant-probability statement under the original native law. It is obtained from the conditional upper bound and the augmented second moment, rather than from a native mean lower bound alone. ND9a already introduced this conditional-quantile mechanism; the present calculation keeps all-real Gaussian normalization and containment.

### 5.3 Pay the actual native energy on the same event

For the preceding \(\mu_S\), put
\[
 I_R(S)=V\sum_{x,y}\frac{\mu_S(x)\mu_S(y)G_{xy}}{F_xF_y}.
\]
The exact same samplewise capacity test as NSR14 gives
\[
 c_w(S)\ge m_S^2/I_R(S).
 \tag{NSR29}
\]
Here \(m_S>0\) always, including diagonal singleton marks, and \(I_R>0\). NSR15 applied to \(g=w/\lambda\), first with finite observation cutoffs, yields
\[
 E I_R(S)\le\frac1{\lambda^2}\sum_{x,y}w_xw_yH_{xy}
 \le\frac2{\lambda^2}\sum_{x,y}w_xw_yG(x-y)^2.
\]
Completing the square gives the exact convolution identity
\[
 \sum_xw_xw_{x-z}
 =e^{-|z|_2^2/(4R^2)}
       \sum_x e^{-|x-z/2|_2^2/R^2}.
\]
The shifted Gaussian sum is at most \(C R^3\), uniformly in \(z\in\mathbb Z^3\) and real \(R\ge1\). Thus
\[
 E I_R(S)\le C_E\frac{R^3\mathcal B}{\lambda^2}.
 \tag{NSR30}
\]
This is the actual source-capacity energy, averaged under \(Q_w\). The Gaussian energy algebra is the same one used in SPC for \(T\), and is credited as such.

By Markov's inequality,
\[
 Q_w\left(I_R(S)>\frac{2C_E}{\eta_0}
                  \frac{R^3\mathcal B}{\lambda^2}\right)
 \le\eta_0/2.
\]
Intersect its complement with the event in NSR28. The intersection has native probability at least \(\eta_0/2\), and on it NSR29 gives
\[
 c_w(S)\ge\frac{b_0^2\eta_0}{2C_E}
                  \frac{\lambda^2}{R^3\mathcal B^3}.
\]
This proves NSR4 with \(\eta=\eta_0/2\). The expectation of native capacity also has this lower bound times \(\eta\), and NSR7 converts it to a Binder lower bound with a further factor at most two. The localization, mass event and energy event all concern the same \(S\) under the same law; independence of these events is not assumed.

### 5.4 Calibration and why positive amplitude is still unpaid

If one additionally assumes the two-sided power law \(G(x)\asymp(1+|x|)^{-p}\), then elementary shell sums give
\[
 \lambda_R\asymp R^{3-p},\qquad
 \mathcal B_R\asymp
 \begin{cases}R^{3-2p},&1<p<3/2,\\\log(2+R),&p=3/2.\end{cases}
\]
The level in NSR4 is correspondingly \(R^{4p-6}\) or \(\log(2+R)^{-3}\). These numerical Binder floors already appear in NA16 and SPC; the older native path-capacity result can give a better power in part of the range. No improvement of the best known repository Binder exponent is claimed here.

The proven level still tends to zero in these regimes. The constant probability in NSR4 consequently does not imply a constant capacity level. In NSR3 the precise unclosed quantity is the deterministic convolution cost; in NSR4 it is the scale of the actual source-energy payment relative to the native mass quantile. The calculations neither prove a scale-independent response lower bound nor establish a counterexample to one. They give additional exact comparisons under the correct probability law with the unpaid cost explicitly visible.

## 6. Fixed-source passage to the actual infinite law

All finite formulas use one finite free graph before any scale limit. The infinite current law needed here is the existing critical free-state law with complete marked components, not a new law defined by an infinite partition quotient. NP Section 7 gives the finite-observation and nonnegative summable source passage for the prediction and two-visit interfaces. The direct law sources have also been read completely: [FE15–FE18][FE] pass the local full integer counts to complete marked-record TV, using their fixed-source screen tail; [ID10][ID] extends this to nonnegative summable endpoint coefficients by finite tuple truncation and a uniformly bounded coefficient tail. ID13 identifies its pair-source-plus-vacuum instance with the original law. CT Section 1 recalls precisely these law inputs; CT6 proves its unnormalized escape-mass bound uniformly in the containing free graph, and the fixed-scale normalization passage gives CT9.

At fixed real \(R\), restrict the unchanged \(w_R\) to an increasing free outer graph. Its covariance and source normalizer converge to \(G,F_R,V_R\) by monotone/absolute summation. The full internal integer records of \(C\) determine \(\mathscr N=(a,b,S,\xi)\), so complete-record TV for \(C\) also passes its native pushforward. This assertion does not require total variation for two entire infinite currents.

For the conditional step, no formal infinite conditional current partition function is needed. Start in the finite graph with NSR11, multiply by a bounded nonnegative native-record function \(\varphi(\mathscr N)\) supported on \(\{S\subset K_0\}\), with \(K_0\) a deterministic finite set, and sum against a finite nonnegative observation test \((a_z)_{z\in J}\). The resulting integrated inequality is
\[
 E\left[\varphi(\mathscr N)\sum_{z\in J}a_z\mathbf1_{\{z\in C\}}\right]
 \le E\left[\varphi(\mathscr N)
             \sum_{x\in S,z\in J}a_zG(z-x)^2\right].
 \tag{NSR31}
\]
Both sides are bounded functions of the complete record at fixed \(K_0,J,\varphi\); the right side uses only finitely many entries of the covariance. Complete-record TV and entrywise covariance convergence pass NSR31. Restoring the fixed summable source uses its established endpoint-mixture passage, not a new source prior. Taking \(K_0=Q_{MR}\), \(J=Q_R\), \(a_z=w_z/\lambda\), and arbitrary bounded \(\varphi\) supported on \(E_M\) gives exactly the conditional inequality NSR26 by the defining property of conditional expectation.

For NSR2 with a finite observation test, truncate observations first and use the bounded finite-set capacity/prediction comparisons. On every fixed finite component the covariance entries and source potentials converge. The capacity remains bounded by one after normalization, so complete-record tightness passes its expectation. Nonnegative increasing observation cutoffs then pass NSR15 by monotone convergence. The finite value of NSR30 justifies the full Gaussian test \(w_R/\lambda_R\). For general nonnegative tests, the resulting statements are asserted only when the indicated deterministic quadratic sums are finite; otherwise they are extended nonnegative inequalities without a quantitative conclusion.

The order throughout is: fix the original source scale and any finite localization parameters, take the actual free outer-volume/component-law limit, remove the indicated summable observation/source cutoffs, and then vary \(R\). No estimate requires an outer-volume threshold uniform in growing \(R\). CT6's finite **unnormalized mass** inequality is uniform in the outer graph; at every fixed scale its normalizer converges to the original \(V_R\), which preserves the all-real constants in the resulting infinite-law probability NSR22. A uniform finite-graph normalized probability bound is not needed or asserted here.

## 7. Concurrent peer intake and route selection

At the checkpoint, the parent identified no new mathematical commits in peers 3.3.2 and 3.3.8 since own publication `a1652b10811853f33f8edecee321b1136deec823`. The present targeted main-proof intake read the following concurrent operative manuscripts completely; it did not treat their status receipts as proofs.

| Main proof | What its actual formula establishes | Relevance to the selected route |
|---|---|---|
| ACW, actual attachment cost and whole-pool variance | Under the original probability law, the actual attachment density pays an \(L^q\) cost against the full pool norm and the colored variance plus fourth defect. Its source factors and the response measure remain present. | It supplies an upper response inequality and a necessary cost if positive response is assumed. It does not prove a native spatial lower bound or pay the total attachment cost. |
| GCV, Curie–Weiss Gaussian field and colored-variance gap | In its actual near-critical complete-graph model, scalar Gaussian magnetization and vanishing fourth defect coexist with nonvanishing full colored FK conditional variance. The exterior covariance/color term cannot simply be deleted. | This is a model-specific obstruction to that general deletion, not a cubic critical Ising counterexample. Its external random-graph theorem was not independently re-proved in this intake. |
| AFN, physical-FK normalization of actual attachment fees | The actual FK mass and the double-current component mass enter different normalizations. The integrated reciprocal mass is a legal pre-color score, with the retained inverse-normalization cost explicit. | The weighted fee bound does not pay its own unnormalization or a native-capacity lower bound. A bounded inverse gate has an explicitly small original-law probability. |
| BCO, original boundary-color odds and cut budget | Conditional colors use the actual antiferromagnetic quotient interaction with closed-edge multiplicities. A finite cut gives an explicit finite-energy odds bound. | A bounded-cut positive weighted pair mass would suffice for the stated response gate, but that positive mass is not proved. The worst-cut estimate tending to zero is not an upper bound on actual response. |

The later peer 3.3.4 selected-weight/response-measure continuation declares itself a mapping/interface record with no new paid mathematical candidate. Its large JSON was inspected only in the narrative and selected metadata fields, not audited completely. No theorem here is adopted from that receipt. Similarly, an empty plugin search result was not treated as an absence theorem.

These reads leave the original actual-response cost open. The selected path therefore uses the stronger **already proved** native conditional completion inequality and the retained source-potential factors, where an exact new quadratic cancellation is available. It does not replace native by augmented, first-current positive, FK, or four-current collision-conditioned occupation.

## 8. Exact source identities and reading scope

All links below are fixed to head `19160e9dede421565ba20ad4490b228bbfda5ea0`. The listed SHA-1 values are the Git blobs returned for the canonical source files at that head. A full reading means the complete operative manuscript, including its qualifications, was read in this contribution; it does not claim a recursive fresh audit of every ancestor reference or an endorsement based on its review label. This note's proofs reproduce their own new combination and state every adopted interface above.

| ID | Canonical source | Git blob SHA-1 | Reading and adopted scope |
|---|---|---|---|
| NP | [native-prediction-hit-kernel.md][NP] | `fe778f350455c9d04d3357d7e81571d00ab7e121` | Complete. NP7–NP15 for actual native prediction/capacity; NP19/NP24 and singleton degeneracies; Section 7 fixed-source passage. This is the unique NP label used for those numbered formulas here. |
| ND | [native-decoration-capacity.md][ND] | `2186d695c361b01366f7b1431bf7e6ab36b7c829` | Complete. Conditional avoidance factorization and retained hyperbolic factors, (3)/(8), conditional quantile (9a), and limitations of the deleted/full kernel lower comparison. |
| CT | [component-containment-and-reflected-hilbert-tails.md][CT] | `2b6493be12992cd915ec327625fee959b443fab1` | Complete. CT3/CT4 Gaussian inputs, CT6/CT9 complete-component containment and full-source law passage. Reflected Hilbert tails are read but not used as a native kernel identity. |
| FE | [fixed-source-current-exhaustion.md][FE] | `ad7106aa37f4f4c93936551281544bfd02c55d45` | Complete direct-source reading after the first author freeze. FE15–FE18 prove the fixed-source complete integer-record passage; the adopted reflected screen and older primary inputs retain their own source scopes. |
| ID | [summable-critical-current-deletion.md][ID] | `51b5f5bd5bd6abdff94a53ffdcde40e1b77c54e3` | Complete direct-source reading after the first author freeze. ID10 supplies summable marked-record TV; the first experiment in ID13 is the original pair-source-plus-vacuum law. Its deletion generator is not substituted for native factorization. |
| SPC | [single-positive-component-capacity.md][SPC] | `950e634ffc6b50741c7e857a4304aa2934ba6e39` | Complete. Credited first-current positive-component mean floor, Gaussian energy calculation, and its SQ consequences. \(T\) is not replaced by \(S\) without the separate ND proof used here. |
| NA | [native-augmented-collision.md][NA] | `2054dd3117b45bc616415c53e01df5fb7f92c416` | Complete. Correct-law comparison with retained crossing factors; pre-existing square-root mass bound and numerical Binder floors. |
| NT | [native-thermal-stability.md][NT] | `061dd86b6e29d1aa0fbcb857847657b730da735a` | Complete, including dated square-root supplement. Exact record density and TV/variance comparison are inherited inputs; their source-scale window exponent is not new. |
| NL | [native-component-laplace.md][NL] | `5a655cef5f95786339d43bf84fb954cc78f46f44` | Complete. Native parity factorization, domain comparison under attenuation and the distinction from a full integer-current record. |
| ACW | [actual-attachment-cost-and-whole-pool-variance.md][ACW] | `cd8a62fcce214b1eae8f87f5dade191779e21ec0` | Complete concurrent main-proof intake; not a premise of NSR2–NSR4. |
| GCV | [curie-weiss-gaussian-field-and-colored-variance-gap.md][GCV] | `0c4761b4d7522d223a55bf22239ac72d1452e5c8` | Complete concurrent main-proof intake; external random-graph ancestor proof not freshly audited. |
| AFN | [physical-fk-normalization-of-actual-attachment-fees.md][AFN] | `ee33ae620d2d2a628ea7c5194f5569b7bd90dd12` | Complete concurrent main-proof intake; no adoption of an unpaid inverse mass or attachment gate. |
| BCO | [original-boundary-color-odds-and-cut-budget.md][BCO] | `eb69bd48d821d8b898b9794ecf67932244188051` | Complete concurrent main-proof intake; original color law and cut hypothesis retained. |

Additional complete bounded deduplication reads were: peer 3.3.2 native-path-capacity-anchor.md (`8dc8f628fd6fa2c43707e0d29645d638d53ac6fd`), native-adaptive-cover-mass.md (`11cbf42d195f9d7c043238bbdbcaf39ee78b4436`), native-thermal-response-and-even-remainder.md (`4ecd4d23b52fc9326c8d4e9a282d04e1aca5e241`), signed-native-energy-geometric-obstruction.md (`14084a4d111471ea6214b54fd8a2af88fd424c72`), gaussian-rv-native-path-lower-bound.md (`cd01758e1dd36d06ce2cb3ec02dcad1da93c2942`); peer 3.3.3 occupied-energy-and-native-prediction-interface.md (`bf4bbfe71cf89deeeff27189ce5060a77aa0820f`); and unit-2/msg/native-capacity.md (`32998b974c7a06e130d0c59549b2e682b873f3c8`). They show that a native path floor, a stronger NP prediction coefficient, square-root consequences, some probabilistic clump exclusions, and the larger-component/occupied-measure interfaces already exist. No unrestricted absence claim is based on this bounded intake.

The following were read only in the indicated initial parts for deduplication and are **not** operative premises: unit-2 native-energy-independence.md (`530bc66a90153e7e40cdc0d022284f44e5160ab1`, first 220 lines); peer 3.3.2 affine-native-component-block-penalties.md (`f7bbb2df5a3564f5a1886cceb7c6ca329ee80406`, first 120 lines), spatial-collision-occupation-and-mean-collapse.md (`cbbf0c0813361691976d3af43d9387f3dbaae21b`, first 120 lines), one-sided-current-mass-payment.md (`e872f5b2539c484169ac7a2141d4195d68015a7e`, first 100 lines), pairing-invariant-native-intersection-window.md (`cec625796675662cd8a6987d219ea9427e5178db`, first 100 lines), and native-gaussian-convolution-obstruction.md (`4eae57179211bd18988db6198775a22d4c5444af`, first 100 lines). The large selected-weight/response interface JSON has blob `f675753174c1a3682d6f6690b49221c07661c500` and was not fully read. In particular the absence of NSR2 or NSR4 from every repository file is not asserted.

### Review questions for a separately assigned non-contributor

The essential checks are the normalization in the samplewise trial NSR14; the distinction between NP's prediction energy and positive capacity in NSR6–NSR7; the exact NP19/NP24 source for the factor \(1+G\); the same-law use of \(S\subseteq C\) only for an upper expectation; the finite \(h=w/F\) normalization in NSR19; the conditional, rather than mean-only, transfer in NSR26–NSR28; and the fixed-source integrated passage NSR31. Review should also check that no already known Binder exponent or square-root factor is claimed as new and that every final claim remains below the unpaid positive-amplitude target NSR1.

[NP]: https://github.com/TheorySwampland/ising-model/blob/19160e9dede421565ba20ad4490b228bbfda5ea0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/native-prediction-hit-kernel.md
[ND]: https://github.com/TheorySwampland/ising-model/blob/19160e9dede421565ba20ad4490b228bbfda5ea0/research/critical-3d-ising-conformal-limit-2/msg/native-decoration-capacity.md
[CT]: https://github.com/TheorySwampland/ising-model/blob/19160e9dede421565ba20ad4490b228bbfda5ea0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/component-containment-and-reflected-hilbert-tails.md
[FE]: https://github.com/TheorySwampland/ising-model/blob/19160e9dede421565ba20ad4490b228bbfda5ea0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/fixed-source-current-exhaustion.md
[ID]: https://github.com/TheorySwampland/ising-model/blob/19160e9dede421565ba20ad4490b228bbfda5ea0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/summable-critical-current-deletion.md
[SPC]: https://github.com/TheorySwampland/ising-model/blob/19160e9dede421565ba20ad4490b228bbfda5ea0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/single-positive-component-capacity.md
[NA]: https://github.com/TheorySwampland/ising-model/blob/19160e9dede421565ba20ad4490b228bbfda5ea0/research/critical-3d-ising-conformal-limit-2/msg/native-augmented-collision.md
[NT]: https://github.com/TheorySwampland/ising-model/blob/19160e9dede421565ba20ad4490b228bbfda5ea0/research/critical-3d-ising-conformal-limit-2/msg/native-thermal-stability.md
[NL]: https://github.com/TheorySwampland/ising-model/blob/19160e9dede421565ba20ad4490b228bbfda5ea0/research/critical-3d-ising-conformal-limit-2/msg/native-component-laplace.md
[ACW]: https://github.com/TheorySwampland/ising-model/blob/19160e9dede421565ba20ad4490b228bbfda5ea0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/actual-attachment-cost-and-whole-pool-variance.md
[GCV]: https://github.com/TheorySwampland/ising-model/blob/19160e9dede421565ba20ad4490b228bbfda5ea0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/curie-weiss-gaussian-field-and-colored-variance-gap.md
[AFN]: https://github.com/TheorySwampland/ising-model/blob/19160e9dede421565ba20ad4490b228bbfda5ea0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/physical-fk-fees-boundary-colors-and-gate-range/afn/physical-fk-normalization-of-actual-attachment-fees.md
[BCO]: https://github.com/TheorySwampland/ising-model/blob/19160e9dede421565ba20ad4490b228bbfda5ea0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/physical-fk-fees-boundary-colors-and-gate-range/bco/original-boundary-color-odds-and-cut-budget.md
