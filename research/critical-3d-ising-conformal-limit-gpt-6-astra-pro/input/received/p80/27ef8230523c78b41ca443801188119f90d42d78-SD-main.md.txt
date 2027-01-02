# A common fourth-defect scale for all Schwartz probes

Research batch 21, 2026-10-08 (Asia/Shanghai). Unit: **Ising 3.3.2**.

## 1. Purpose and adopted input

The prescribed model is the critical infinite free, zero-field, unit-coupling nearest-neighbor Ising state on \(\mathbb Z^3\). Let
\[
g(u)=e^{-|u|^2/2},\quad w_N(x)=g(x/N),\quad
V_N=E M_{w_N}^2,\quad
\Psi_N(f)=V_N^{-1/2}\sum_x f(x/N)\sigma_x,
\quad B_N=-\kappa_4(\Psi_N(g))>0.
\tag{SD1}
\]
Every scale \(N\ge1\) is real. \(B_N=3-E\Psi_N(g)^4\), so \(0<B_N\le2\). A different probe is not independently standardized unless that is explicitly stated.

This note extends the already proved positive-source comparison and positive polarization to one test-uniform Schwartz envelope. It gives two-sided comparison of the independently standardized fourth defects of every fixed nonzero positive Schwartz probe, a common complex analyticity radius for signed finite cylinders, and a nonzero normalized fourth-kernel subsequential limit even along a Gaussianizing branch. The last object measures the first correction to the prelimit Gaussian covariance; it does not constitute the non-Gaussian spin-field limit asked for in the original problem.

The proof inputs, retained with their original attribution, are:

* [The fourth-cumulant matrix proof](fourth-cumulant-matrix-and-field-comparison.md), (1.2), (1.3), and §7: differentiating Ding–Song–Sun's arbitrary-real-field covariance maximum gives the positive fixed-pair Hessian. Consequently the raw positive-source fourth root is monotone, subadditive, and invariant under integer translations. The finite deduction and its passage to the actual infinite state were previously independently reviewed. The primary [DSS Corollary 1.3, (1.4), arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3) was reopened in this batch; no arbitrary signed-field Loewner maximum is substituted for it.
* [Uniform real-tilt cumulant control](uniform-real-tilt-cumulant-control.md), UC16–UC24: the positive-source scalar Lee–Yang power sum and positive polarization, with a factorial bound uniform in the order. That argument already controls higher mixed cumulants for its Gaussian-gradient sources. Its method is reused, not claimed new.
* [Lee–Yang coordinates](lee-yang-coordinates.md), §2, and [Newman (1975), Proposition 2, Theorem 3 and (2.4)](https://fig.if.usp.br/~marchett/rg/inequalities-ising-models-field-theories-which-obey-lee-yang-theorem_newman.pdf): for a positive summable source, the paired scalar product, possibly with a Gaussian entire factor after taking limits, gives the cumulant bound below. These primary passages were reopened in this batch, as were Theorems 8–10 on mixed fields and Gaussianity. The fixed-source finite-support/free-volume passages are the same as in UC16. No signed-source Lee–Yang theorem is presumed.
* The ordinary zero-field pairing inequality bounds the even moments of a signed linear spin sum by those of its absolute source and then by its variance proxy. This is the same moment input as the unit's retained compactness theorem.

The concurrent [3.3.3 Gaussian heat/scale bridge](https://github.com/TheorySwampland/ising-model/blob/18cfbfb38e5737cf6ed73278376a59634ab1a7a2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/gaussian-heat-scale-bridge.md), Git blob `e6ef035f99f0058436c54cf3563d6a8c9a8a991e`, proves compactness of the Gaussian-weighted positive two/four-endpoint probability and the reverse heat comparison. Its full GHSC1–GHSC33 was read. The present statement concerns the unweighted tempered four-kernel and arbitrary signed Schwartz cylinders; its proofs below do not require a heat gap, a positive lower limit of \(B_N\), or the selected-scale plane theorems.

All source inequalities are applied to finite sources and finite free graphs first. The free-volume limit is taken at a fixed finite source, followed by the source cutoff at fixed real \(N\). Translation invariance is used only in the resulting original infinite state. No corresponding translation-invariant estimate is asserted inside a random remainder.

## 2. A test-uniform positive envelope using integer translations

For a nonnegative summable lattice source \(a\), put
\[
v(a)=\big(E M_a^2\big)^{1/2},\qquad
q(a)=\big[-\kappa_4(M_a)\big]^{1/4}.
\tag{SD2}
\]
Both are monotone on the nonnegative cone, positively homogeneous, subadditive, and invariant under integer translations. For \(v\), monotonicity uses \(G\ge0\), and subadditivity is the spin \(L^2\) triangle inequality. For \(q\), these are the adopted fourth-root results. Neither assertion calls \(q\) a norm on arbitrary signed sources.

Fix \(s>3\), and write
\[
p_s(f)=\sup_{u\in\mathbb R^3}(1+|u|)^s|f(u)|.
\]
There exists \(A_s<\infty\) such that, for every real or complex Schwartz \(f\) and every real \(N\ge1\), a nonnegative summable lattice source \(H_{N,f}\) satisfies
\[
|f(x/N)|\le H_{N,f}(x),\qquad
H_{N,f}=\sum_{k\in\mathbb Z^3}a_{N,k}\,w_N(\,·-L_Nk),
\quad L_N=\lfloor N\rfloor,
\quad \sum_k a_{N,k}\le A_s p_s(f).
\tag{SD3}
\]

Here is a direct construction with constants uniform in \(N\). Partition the lattice into the disjoint cubes
\(L_Nk+\{0,\ldots,L_N-1\}^3\). On the cube indexed by \(k\),
\[
w_N(x-L_Nk)\ge e^{-3/2},\qquad
1+|x/N|\ge c(1+|k|),
\]
because \(1/2\le L_N/N\le1\). Choose
\(a_{N,k}=C_s p_s(f)(1+|k|)^{-s}\), with \(C_s\) large enough. The term indexed by that cube alone proves the pointwise domination. The sum of the coefficients is finite since \(s>3\). Tonelli gives \(H_{N,f}\in\ell^1\). Increasing finite partial sums converge in \(\ell^1\); hence all norm comparisons pass to the displayed countable sum.

Consequently
\[
\boxed{
v(|f(\,·/N)|)\le A_s p_s(f)\sqrt{V_N},\qquad
q(|f(\,·/N)|)\le A_s p_s(f)V_N^{1/2}B_N^{1/4}.
}
\tag{SD4}
\]
These bounds also hold for continuous functions with finite \(p_s\); being Schwartz is only needed for the later field interpretation. There is no comparison between independently varying lattice states or Gaussian normalizers in SD3–SD4.

### 2.1 The reverse comparison for every fixed positive probe

Let \(f\in\mathcal S(\mathbb R^3)\) be real, nonnegative and nonzero. There exist \(u_0,r,b\), with \(r,b>0\), such that \(f\ge b\) on \(u_0+[-r,r]^3\). For all sufficiently large real \(N\), choose an integer translate of a cube of side
\(J_N=\lfloor rN/4\rfloor\) inside \(N(u_0+[-r,r]^3)\). By integer translation invariance and monotonicity,
\[
b\,v(\mathbf1_{C_N})\le v(f(\,·/N)),\qquad
b\,q(\mathbf1_{C_N})\le q(f(\,·/N)),
\quad C_N=\{0,\ldots,J_N-1\}^3.
\tag{SD5}
\]

Tile the lattice by \(C_N+J_Nk\). The Gaussian is dominated by
\(\sum_k d_{N,k}\mathbf1_{C_N+J_Nk}\), with
\[
d_{N,k}=\sup_{x\in C_N+J_Nk}w_N(x),\qquad
\sum_k d_{N,k}\le C_r.
\]
Indeed \(J_N/N\) lies in a fixed positive compact interval once \(N\) is large, and the displayed supremum is bounded by a summable Gaussian in \(|k|\), with constants depending only on \(r\). Applying the two triangle inequalities and SD5 gives the reverse to SD4. Thus, with constants depending on \(f\) but not \(N\),
\[
\boxed{
c_f V_N\le V_{f,N}:=E M_{f(\,·/N)}^2\le C_f V_N,
}
\tag{SD6}
\]
\[
\boxed{
c_f V_N^2B_N\le-\kappa_4(M_{f(\,·/N)})
\le C_f V_N^2B_N.
}
\tag{SD7}
\]
The constants in different displays may be enlarged or reduced. In particular, for the independently standardized source
\(Y_{f,N}=M_{f(\,·/N)}/\sqrt{V_{f,N}}\),
\[
\boxed{
c_fB_N\le 3-EY_{f,N}^4\le C_fB_N.
}
\tag{SD8}
\]
No power law for \(G\), critical exponent, regular variation or native-current estimate is used in this comparison. A fixed positive bump and the two translation-invariant positive-source triangle inequalities suffice. It follows that vanishing, a positive liminf, and a positive limsup of the standardized fourth defect are equivalent for all fixed nonzero positive Schwartz probes, with the same scale sequence in each assertion. The constants are not uniform as the positive bump degenerates.

## 3. Uniform signed mixed cumulants at every order

For a positive summable source \(a\), the retained scalar product has
\[
E e^{zM_a}=e^{\gamma_a z^2/2}\prod_j(1+\alpha_{j,a}z^2),
\quad \alpha_{j,a}\ge0,
\quad q(a)^4=12\sum_j\alpha_{j,a}^2.
\]
Therefore, for \(n=2m\ge4\),
\[
|\kappa_n(M_a)|
=\frac{n!}{m}\sum_j\alpha_{j,a}^m
\le\frac{n!}{m}12^{-n/4}q(a)^n.
\tag{SD9}
\]
The Gaussian factor cancels. This is UC16, reused verbatim as a mathematical input.

Consider first positive sources \(a_1,\ldots,a_n\) with \(q(a_i)\le A_sB_N^{1/4}\). Positive polarization gives
\[
\kappa_n(M_{a_1},\ldots,M_{a_n})
=\frac1{n!}\sum_{S\subseteq[n]}(-1)^{n-|S|}
\kappa_n\left(M_{\sum_{i\in S}a_i}\right).
\tag{SD10}
\]
Every subset sum has fourth root at most \(nA_sB_N^{1/4}\). SD9, the \(2^n\) subsets, and \(n^n\le e^n n!\) bound SD10. A signed source is the difference of its positive and negative parts; expanding every slot costs at most \(2^n\). SD4 bounds the fourth root of each part of
\(V_N^{-1/2}f_i(\,·/N)/p_s(f_i)\). Zero probes are immediate. Hence there is one \(K_s=4eA_s12^{-1/4}\), independent of \(m,N\) and the probes, such that
\[
\boxed{
\left|\kappa_{2m}(\Psi_N(f_1),\ldots,\Psi_N(f_{2m}))\right|
\le\frac{(2m)!}{m}K_s^{2m} B_N^{m/2}
\prod_{i=1}^{2m}p_s(f_i),\qquad m\ge2.
}
\tag{SD11}
\]
Odd cumulants vanish by spin-flip symmetry. This is an all-order magnitude bound for signed slots, not an alternating signed-slot inequality. The factorial and constant are uniform in the order, which is required before summing a logarithmic generating series.

Write
\[
C_N(f,h)=E\Psi_N(f)\Psi_N(h),\qquad
T_N(f_1,f_2,f_3,f_4)
=-\kappa_4(\Psi_N(f_1),\ldots,\Psi_N(f_4))/B_N.
\tag{SD12}
\]
The covariance Cauchy inequality and SD4 give
\[
|C_N(f,h)|\le A_s^2p_s(f)p_s(h),\qquad
|T_N(f_1,f_2,f_3,f_4)|\le12K_s^4\prod_i p_s(f_i).
\tag{SD13}
\]
Moreover \(C_N(g,g)=1\) and \(T_N(g,g,g,g)=1\) exactly. The latter normalization remains meaningful even when \(B_N\to0\).

## 4. A complex cylinder radius without a signed Lee–Yang premise

Fix a finite family of real Schwartz probes \(f_1,\ldots,f_k\), and for \(z\in\mathbb C^k\) set
\[
F_z=\sum_{i=1}^k z_i f_i,\quad
r(z)=\sum_i|z_i|p_s(f_i),\quad
u_N(z)=K_s^2 r(z)^2\sqrt{B_N},\quad
\mathcal M_N(z)=E\exp\left(\sum_i z_i\Psi_N(f_i)\right).
\tag{SD14}
\]
The covariance and cumulant forms in this section are complex multilinear, with no conjugation. \(\mathcal M_N\) is entire at fixed \(N\), since each lattice source is summable and all spins are bounded. Its value at zero is one.

On the balanced convex region \(u_N(z)<1\), the series
\[
\mathcal L_N(z)=\tfrac12 C_N(F_z,F_z)
+\sum_{m\ge2}\frac{\kappa_{2m}(\Psi_N(F_z))}{(2m)!}
\tag{SD15}
\]
converges locally uniformly by SD11, because the absolute value of its \(m\)-th term is at most \(u_N(z)^m/m\). Near zero it is the ordinary joint cumulant series, so \(e^{\mathcal L_N}=\mathcal M_N\) there. The identity theorem on the connected region extends that equality throughout \(u_N<1\). In particular the generating function is zero free there and \(\mathcal L_N\) is its normalized holomorphic logarithm. This proves the radius; it is not obtained by applying scalar positive-source Lee–Yang directly to a signed or complex source.

Extracting the fourth term gives the explicit bound
\[
\boxed{
\mathcal L_N(z)
=\tfrac12 C_N(F_z,F_z)
-\frac{B_N}{24}T_N(F_z,F_z,F_z,F_z)+\mathcal R_N(z),
\quad
|\mathcal R_N(z)|\le\frac{u_N(z)^3}{3[1-u_N(z)]}.
}
\tag{SD16}
\]
For any fixed \(r(z)\le R\), this remainder is \(O_{s,R}(B_N^{3/2})\) once \(B_N\) is sufficiently small. Thus the guaranteed cylinder radius grows as \(B_N^{-1/4}\), whereas the quartic truncation has the stated small-error range. No quartic-only approximation is asserted at a radius comparable to \(B_N^{-1/4}\), where all terms in SD15 can matter.

The corresponding Wick expansion at any fixed even moment order is
\[
\begin{split}
E\prod_{i=1}^{2m}\Psi_N(f_i)
={}&\operatorname{Wick}_{C_N}(f_1,\ldots,f_{2m})\\
&-B_N\sum_{\substack{I\subseteq[2m]\\|I|=4}}
T_N((f_i)_{i\in I})\,
\operatorname{Wick}_{C_N}((f_j)_{j\notin I})
+O_{m,s,\{f_i\}}(B_N^{3/2}).
\end{split}
\tag{SD17}
\]
The Wick value on an empty set is one. Formula SD17 follows directly from the moment/cumulant partition identity. The retained partitions consist of pairs only or one four-block and pairs. Every other nonzero partition has either a block of size at least six, costing at least \(B_N^{3/2}\), or at least two four-blocks, costing \(B_N^2\). The finitely many remaining factors are uniformly bounded by SD11 and SD13; \(B_N\le2\) absorbs higher powers into the displayed bound. At order four the formula is exact.

The Gaussian covariance in SD16–SD17 is the **prelimit** \(C_N\). Substituting a limiting covariance with an error \(o(B_N)\) would need that additional rate. Plain covariance convergence does not justify such a substitution in a first-correction formula.

## 5. A nonzero tempered fourth-kernel subsequential limit

The bounds SD13 give simultaneous sequential compactness of \(C_N\) and \(T_N\) as forms on all Schwartz probes. One elementary construction is to choose a countable set dense for \(p_s\) in Schwartz space, extract convergence of all pairs and all quadruples from this set, and extend by SD13 and multilinearity. Such a dense set exists because \(f\mapsto(1+|\,·|)^s f\) embeds Schwartz space into the separable space \(C_0(\mathbb R^3)\) with the uniform norm. The same subsequence then works for every pair and quadruple, and defines continuous forms \(C,T\). In particular
\[
C(g,g)=1,\qquad T(g,g,g,g)=1.
\tag{SD18}
\]

There is an equivalent positive tempered measure description of the fourth object. Define
\[
\mathfrak T_N
=\frac1{V_N^2B_N}
\sum_{x_1,\ldots,x_4\in\mathbb Z^3}
[-\kappa_4(\sigma_{x_1},\ldots,\sigma_{x_4})]
\,\delta_{(x_1/N,\ldots,x_4/N)}.
\tag{SD19}
\]
The coefficients are nonnegative, including repeated points. Each compact set contains only finitely many terms. To check uniform tempered control, choose \(s>3\) and \(a(u)=(1+|u|^2)^{-s/2}\). SD3–SD4 hold for this positive continuous function as well, since its \(p_s\) is finite. Consequently
\[
\int\prod_{i=1}^4a(u_i)\,d\mathfrak T_N(u_1,\ldots,u_4)
\le C_s.
\tag{SD20}
\]
This implies uniformly bounded mass on every compact set and a fixed polynomial weighted bound. Vague diagonal extraction gives a positive Radon limit; the same weighted estimate and a stronger Schwartz decay bound control its tails and upgrade convergence to Schwartz tests on \(\mathbb R^{12}\). More explicitly, for a Schwartz test \(F\), the supremum of \(|F|/\prod_i a\) outside an expanding product cube tends to zero, so SD20 bounds the omitted integral uniformly. The limit's integrals against product tests equal the previously constructed \(T\). The bound SD13, or a cutoff approximation to \(g\) in \(p_s\), preserves SD18. Thus the limiting measure is nonzero.

The following structures survive:

1. Permutation symmetry in the four coordinates and cubic lattice rotations/reflections.
2. Invariance under every simultaneous continuum translation.
3. Positivity on nonnegative four-variable tests. For any nonnegative Schwartz \(f,h\) and any real Schwartz \(r\), the fixed-pair Hessian also gives \(T(f,h,r,r)\ge0\).

For item 2, let \(\tau_a f(u)=f(u-a)\) and choose \(z_N\in\mathbb Z^3\) with \(|z_N-Na|\le\sqrt3/2\). Simultaneous translation by \(z_N\) preserves the lattice cumulant exactly. The remaining source shift has size \(O(N^{-1})\); the mean-value theorem gives
\[
p_s(\tau_a f-\tau_{z_N/N}f)
\le C_{s,a}N^{-1}\sum_{|\alpha|=1}p_s(\partial^\alpha f).
\]
Applying SD13 in each changed slot proves translation invariance of the limit, with an error uniform after division by \(B_N\). Product-test density extends it to the full kernel. No division of an absolute lattice error by a possibly vanishing defect is hidden in this argument.

Neither full Euclidean rotation invariance, smoothness away from all partial diagonals, conformal covariance, nor uniqueness is established for \(\mathfrak T\). In particular, a normalized fourth kernel along a Gaussianizing sequence is not the fourth Schwinger cumulant of the limiting Gaussian field. It is the defect-normalized first correction, whose normalization is changing with \(N\).

## 6. Consequence on a Gaussianizing branch

Suppose a sequence of real scales \(N_j\to\infty\) satisfies \(B_{N_j}\to0\). Choose a further subsequence on which \(C_{N_j}\to C\) and \(T_{N_j}\to T\) as above. Then SD16 implies for every finite family and every fixed complex \(z\), locally uniformly in \(z\),
\[
\mathcal M_{N_j}(z)\longrightarrow
\exp\{\tfrac12 C(F_z,F_z)\},
\tag{SD21}
\]
and, keeping the original covariance in the subtraction,
\[
\boxed{
\frac{e^{-C_{N_j}(F_z,F_z)/2}\mathcal M_{N_j}(z)-1}{B_{N_j}}
\longrightarrow-\frac1{24}T(F_z,F_z,F_z,F_z).
}
\tag{SD22}
\]
Indeed SD16 has remainder divided by \(B_N\) of order \(\sqrt{B_N}\), and exponentiating its quartic term adds only \(O(B_N^2)\) on a fixed compact set. Uniform bounds and convergence of the forms make the convergence locally uniform. Formula SD17 gives the same first correction to every fixed mixed moment.

The already retained variance-normalized field tightness and moment bounds apply because SD4 gives their common Schwartz covariance seminorm. They allow the same subsequence to converge in \(\mathcal S'\); SD21 identifies each finite cylinder, hence that field limit is the centered Gaussian field with covariance \(C\). This is a conditional conclusion on a sequence with \(B_N\to0\), not a proof that such a sequence exists. Gaussianity from a vanishing truncated function is the classical Lee–Yang field principle in Newman's Theorems 8 and 10; the contribution here is the same original-source quantitative comparison, kernel normalization and first-correction bound, not a new general Gaussianity principle.

Conversely, for any already convergent normalized field sequence, moment convergence on the positive Gaussian test gives convergence of \(B_N\). If its limit is zero, SD21 makes the full field Gaussian; if its limit is positive, the Gaussian test itself has a strictly negative fourth cumulant, so the field is non-Gaussian. By SD8 every fixed nonzero nonnegative Schwartz probe then has a non-Gaussian standardized limit as well. In particular a positive limsup of \(B_N\) supplies a non-Gaussian field subsequence by tightness, and a positive liminf makes every field subsequence non-Gaussian. These are witness-transfer implications; neither positive lower assertion is proved here.

### 6.1 The scale relation still contains both unknown normalizers

For \(\lambda>0\), let \(f_\lambda(u)=f(u/\lambda)\). At every real scale with \(N,\lambda N\ge1\), direct substitution gives
\[
\begin{split}
C_N((f_1)_\lambda,(f_2)_\lambda)
&=\frac{V_{\lambda N}}{V_N}C_{\lambda N}(f_1,f_2),\\
T_N((f_1)_\lambda,\ldots,(f_4)_\lambda)
&=\left(\frac{V_{\lambda N}}{V_N}\right)^2
\frac{B_{\lambda N}}{B_N}T_{\lambda N}(f_1,\ldots,f_4).
\end{split}
\tag{SD23}
\]
There is no rounding error because the observation scale itself is real. Compactness of \(T_N\) does not set either ratio in this exact relation, and it does not choose a unique limit of the family. A fixed exponent and a finite nonzero pure-power amplitude still require the original variance primitive; the all-scale law problem still requires comparison of different scales. The full OS/conformal target also retains its separate requirements.

## 7. Scope of the advance

The old positive-source Minkowski and all-order polarization are explicitly reused. The new common envelope makes their bounds simultaneous on a Schwartz class; the reverse tiling makes every fixed positive probe's standardized fourth defect comparable to the same original Gaussian defect. The signed complex-cylinder conclusion uses a proved power-series domain rather than a signed Lee–Yang assertion. The resulting nonzero tempered fourth-kernel extraction and the first correction relative to the prelimit covariance keep information that disappears in a Gaussian field limit.

This identifies a precise all-probe consequence of either branch of the original Gaussian witness. It supplies no uniform positive \(B_N\), no sign or integrable bound for GS12, no covariance or fourth-kernel uniqueness, and no fixed-power conformal limit. Those remain the substantive original-target estimates.
