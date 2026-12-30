# Independent inspection of the local colored source theorem and quadratic annular comparison

Research date: 2026-10-06. Ising unit 3.3.2, thirteenth batch. This is a read-only inspection of another equal-status research unit and its two accompanying reviews, followed by two explicitly separate deductions in this unit. The original three-dimensional critical Ising normalization and conformal scaling-limit problem remains open.

## 1. Frozen inputs and conclusions of the inspection

The four assigned files were fetched in full at the single repository checkpoint
\(\mathtt{e9edc94d1622c33f8b807ad1bb9c20044298184e}\), read in full, and compared with the stated Git blobs. No later version is substituted for any of these four inputs. A separately requested late-checkpoint inspection is recorded in its own addendum. The exact bytes, SHA256 digests and additional dependencies are retained in the accompanying input manifest.

All paths below have prefix
\(\mathtt{research/critical\text{-}3d\text{-}ising\text{-}conformal\text{-}limit\text{-}gpt\text{-}6\text{-}astra\text{-}pro\text{-}3.3.3/work/}\).

| Assigned input | Git blob | Independent disposition |
| --- | --- | --- |
| [local-odd-cluster-source-channel.md](https://github.com/TheorySwampland/ising-model/blob/e9edc94d1622c33f8b807ad1bb9c20044298184e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/local-odd-cluster-source-channel.md) | \(\mathtt{41eafa7271c43aad16f3ea91eda8871e404ea3f0}\) | Adopt the colored fixed-window comparison with its displayed source-cardinality budget; retain qualitative pair-current moduli. |
| [review-local-odd-cluster-source-channel.md](https://github.com/TheorySwampland/ising-model/blob/e9edc94d1622c33f8b807ad1bb9c20044298184e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-local-odd-cluster-source-channel.md) | \(\mathtt{8d7b75965270e289e91b09e7abed087358f3beea}\) | Its cautions concerning color retention, normalization, finite records and DLR scope are confirmed. Its existence does not substitute for the reconstruction below. |
| [quadratic-annular-source-comparison.md](https://github.com/TheorySwampland/ising-model/blob/e9edc94d1622c33f8b807ad1bb9c20044298184e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/quadratic-annular-source-comparison.md) | \(\mathtt{69250e88477e475c0659aa22615b92fb5910a8e0}\) | Adopt the inverse-scale-count exterior bound, including \(\rho_M(N)/g_*(M)\), its normalized chain mixture and fixed-window finite-volume passage. |
| [review-quadratic-annular-source-comparison.md](https://github.com/TheorySwampland/ising-model/blob/e9edc94d1622c33f8b807ad1bb9c20044298184e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-quadratic-annular-source-comparison.md) | \(\mathtt{9d0619d4d044790c9eabdecbafa1bb3e2cda46fd}\) | The retained-color conditional gain and the far-source factor's cancellation after normalization are valid. No stronger radial or first-order conclusion is imported. |

The accompanying new proofs are:

- [full-taylor-local-current-limit.md](full-taylor-local-current-limit.md): complete odd Taylor source local IIC, and complete even Taylor source vacuum-record comparison. The source occurrence list is never replaced by its parity set in a label observable.
- [annular-current-tail.md](annular-current-tail.md): a two-point majorant for the single-current outer tail. In the previously specified, still conditional Gaussian regular-variation regime, it gives an \(O(1/\log N)\) exterior comparison.

These are distinct advances. The first controls local current laws without regular variation. The second concerns a far exterior when one nearby source moves and requires regular variation for its displayed growing-scale rate. Neither supplies the macroscopic signed radial primitive.

## 2. Objects and normalizers that must remain distinct

Write
\[
 w(n)=\prod_e J_e^{n_e}/n_e!,\qquad
 Z_A=\sum_{\partial n=A}w(n),\qquad
 g_A=Z_A/Z_\varnothing,\qquad G_{ab}=g_{\{a,b\}}.
\tag{PR1}
\]
Finite identities begin in a connected zero-field ferromagnetic graph with positive couplings. Their application is the specified nearest-neighbor critical free state on \(\mathbb Z^3\). Every source set is finite before exhaustion. A current means its entire nonnegative integer edge vector; passing to parity is a separate explicitly stated operation.

There are three different observation types:

| Observation | Data retained | Available comparison |
| --- | --- | --- |
| Fixed inner window | Both current colors on internal edges, sometimes jointly with exterior total current | The odd-source colored theorem |
| Far exterior | One current's integer counts on every edge not wholly in the observation box, including crossing edges | The quadratic theorem |
| Complete rooted record | All finite single-current components meeting a specified vertex set, their counts and incident zero edges | The even-source exchange and its new Taylor average |

A local current test is not automatically a local spin test. A spin correlation ratio is represented only after deriving its bounded parity-toggle score.

## 3. Odd sources: the exact biased mixture

Fix an odd distinct remote set \(P\), \(|P|=k\), and \(x\notin P\). Use the sourced color first:
\[
 Q_x=\mu_{\{x\}\cup P}\otimes\mu_\varnothing,\quad
 f_x=g_{\{x\}\cup P},\quad
 K_x=|P\cap C_x(n_1+n_2)|,\quad \Omega_x=E_{Q_x}K_x.
\]
For \(p\in P\),
\[
 B_p=P\setminus\{p\},\quad h_p=g_{B_p},\quad
 S_x=\sum_{p\in P}G_{xp}h_p,\quad
 a_{x,p}=G_{xp}h_p/S_x,\quad
 \gamma_{x,p}=\mu_{xp}\otimes\mu_{B_p}.
\tag{PR2}
\]
Ordinary switching is an identity for total-current observables:
\[
 G_{xp}h_p\,E_{\gamma_{x,p}}F
 =f_x E_{Q_x}[F\,1_{\{x\leftrightarrow p\}}].
\]
The compatibility condition is precisely \(x\leftrightarrow p\): after changing from \(\{x\}\cup P\) to \(B_p\), each total component still has even source parity exactly when \(x,p\) are in the same component. Therefore
\[
 S_x=f_x\Omega_x,\qquad
 \frac{d\lambda_x^{\rm total}}{dQ_x^{\rm total}}=\frac{K_x}{\Omega_x},
 \quad \lambda_x=\sum_pa_{x,p}\gamma_{x,p}.
\tag{PR3}
\]
The density in (PR3) is not an equality of colored laws. It is also not equal to one. Since \(1\le K_x\le k\), its inverse can be bounded; that alone supplies no small error.

### 3.1 A switch that preserves the local colors

Let \(S\) be the inner vertex window. For a total current \(N\), define \(\mathcal E_p^S\) by existence of a subcurrent \(b\le N\) with \(\partial b=B_p\) and \(b=0\) on \(E(S)\). Choose a feasible subset of labeled strands using only the total multigraph, independently of the color assignment. Toggle the chosen strands.

This changes the two source sectors \((xp,B_p)\) to \((\{x\}\cup P,\varnothing)\), keeps the whole total current, and changes neither color on \(E(S)\). Thus, with all partition functions retained, it gives the colored identity on \(\mathcal E_p^S\). Feasibility implies \(x\leftrightarrow p\), since the complementary subcurrent has sources \(xp\).

Put \(L_S=\sum_{p\in P}1_{\mathcal E_p^S}\le K_x\). The mixture and the colored \(K_x/\Omega_x\)-biased law have a common positive submeasure of mass \(E L_S/\Omega_x\). Consequently their TV distance, even retaining the local colors and exterior total current together, is at most
\[
 \rho_S=\frac{E(K_x-L_S)}{\Omega_x}.
\tag{PR4}
\]
This common-submeasure argument is the additional colored statement absent from (PR3).

Under \(\gamma_{x,p}\), feasibility holds if the components of the single \(B_p\)-current meeting \(B_p\) avoid \(S\). To bound failure one may add an independent vacuum to this *single-current* event. One may not delete an arbitrary other sourced current from a union event.

For an even remote source set \(B\), rootless source-hit switching gives
\[
 Q^{B,\varnothing}(y\in C_B)
 \le\sum_{\{s,t\}\subset B}
 \frac{G_{st}g_{B\setminus\{s,t\}}}{g_B}
 \frac{G_{ys}G_{yt}}{G_{st}}.
\tag{PR5}
\]
Every first factor is at most one by GKS. A nonempty source component has at least two sources; this converts the ordered source count to the unordered-pair probability bound. First entry through the inner boundary and the retained bridge estimate
\[
 \frac{G_{ys}G_{yt}}{G_{st}}
 \le C_\kappa\min(\|y-s\|_\infty,\|y-t\|_\infty)^{-\kappa},
 \qquad 0<\kappa<1/3,
\tag{PR6}
\]
therefore give
\[
 \rho_S\le C_\kappa n^2 {k-1\choose2}(m-n)^{-\kappa}.
\tag{PR7}
\]
The average over \(a_{x,p}\) contributes no extra factor \(k\).

### 3.2 Recovering the unweighted law by an exterior inverse tilt

Let \(W\supset S\cup\{x\}\) avoid all ports. Retain all edges not wholly in \(W\). Count the ports that can reach \(W\) using only those exterior edges, or equivalently after wiring \(W\):
\[
 \widehat K_W=K_x+M_W.
\tag{PR8}
\]
Here \(M_W\) counts the remote ports in nonroot total-current components meeting \(W\), once per component. The equality follows by stopping each port-to-window path at its first entrance. In particular the function is the same exterior function for every choice of root in \(W\).

Set \(h_W=1/\max(1,\widehat K_W)\), so \(1/k\le h_W\le1\), and
\[
 e_x=E_{Q_x}\frac{M_W}{\widehat K_W}.
\]
The full total-current density gives
\[
 \Omega_x\lambda_x(h_W)=1-e_x,\qquad
 \frac{h_W\lambda_x^{\rm total}}{\lambda_x(h_W)}
 =\frac{1-M_W/\widehat K_W}{1-e_x}\,Q_x^{\rm total}.
\tag{PR9}
\]
The omitted measure is positive with mass \(e_x\). Thus recovering the original law costs at most \(e_x\), without another inverse factor \(1/(1-e_x)\).

For two probabilities, a common tilt \(a\le h\le b\) has TV Lipschitz constant \(b/a\). For example, if \(P(h)\ge Q(h)\), the positive difference on any event is at most \((P-Q)(h1_F)/P(h)\). This proves the constant \(k\) here, with no unneeded extra factor two.

Combining with (PR4) costs \(e_x+k\rho_S\). Root-excluding switching removes the dangerous pairs \(\{x,p\}\) from \(e_x\). It gives
\[
 e_x\le Q_x(M_W>0)
 \le C_\kappa R^2{k\choose2}(m-R)^{-\kappa}.
\tag{PR10}
\]
The proof of the root exclusion was independently reread in the fixed-checkpoint source-multiplicity note: after the first switch, the single remaining sourced component containing the observation vertex avoids \(x\), hence contains another remote port. Only then is a fresh vacuum added for the upper bound.

### 3.3 Why the pair-current primary is sufficient

In the \(p\)-th mixture component, condition on the *entire* independent \(B_p\)-current. The tilt \(h_W\) is then a bounded exterior function of the pair current. Panis's single-pair inner/outer theorem applies to this remaining pair current. Layer-cake integration handles the bounded exterior function. Normalization uses \(\lambda_x(h_W)\ge1/k\), and costs \(k\) in the mixing term.

The independent spectator has arbitrary finite even source set; it is never itself asserted to satisfy a one-near/one-far mixing theorem. After the pair current is decoupled, the local pair-IIC approximation is averaged with positive normalized weights, so that final approximation has no extra \(k\).

The resulting bound, for a fixed inner radius \(n\), is
\[
\begin{split}
 {\rm TV}\big(\mu_{\{x\}\cup P}|_{E(\Lambda_n)},\mu_{x\infty}|_{E(\Lambda_n)}\big)
 \le{}&
 C_\kappa R^2{k\choose2}(m-R)^{-\kappa}\\
 &+C_\kappa k n^2{k-1\choose2}(m-n)^{-\kappa}
 +k\mathfrak c_n(R)+\eta_n(m).
\end{split}
\tag{PR11}
\]
The explicit constants do not hide a further dependence on \(k\). The local pair-IIC error \(\eta_n\) and inner/outer mixing coefficient \(\mathfrak c_n\) are qualitative at fixed \(n\). Their convergence is uniform over the allowed remote endpoints. Taking \(R=m^{\kappa/4}\) proves fixed-\(k\) local colored convergence. It does not give a polynomial rate for the whole right side.

### 3.4 The critical passage

For fixed finite source sets, the relevant two-current components in the critical free state are almost surely finite. Under \(Q_x\) this is the retained critical two-current input. Each split total-current law is the \(Q_x\) law conditioned on the positive-probability event \(x\leftrightarrow p\), by finite switching followed through fixed marked-component records. Thus it has the same needed finiteness.

Fix an exact finite record for the union of the components meeting the marked source set, including its internal integer counts and zero crossing edges. This is a finite-coordinate event. Every feasibility subcurrent needed above can be restricted to this union: removing contributions on components without sources leaves the same boundary. Extra exterior vacuum components cannot be needed to realize its boundary.

The finite colored switch therefore passes on every such record. Summing their probabilities, which have limiting total mass one, proves the critical identities. This avoids an infinite-strand switch and avoids treating a nonlocal connectivity condition as an ordinary cylinder.

## 4. Local spin channel, orbit identities, and the scope of the first peer review

For a fixed odd cluster \(A\), choose a finite edge set \(H\) with boundary \(A\triangle\{x\}\), and \(t_e=\tanh J_e\). Summing the even and odd factorial edge weights separately gives the bounded score
\[
 \Psi_H(n)=\prod_{e\in H}t_e^{\,1-2(n_e\bmod2)}.
\tag{PR12}
\]
It follows exactly that
\[
 \frac{g_{A\triangle P}}{g_{\{x\}\triangle P}}
 =E_{\mu_{\{x\}\triangle P}}\Psi_H.
\tag{PR13}
\]
Use symmetric differences when sets overlap. When all remote sources avoid the fixed cluster, they can be written as ordinary unions. This score is positive and bounded for each fixed \(H\), despite the fact that a general Walsh combination need not be positive.

Applying (PR11) proves the odd-cluster channel limit. The coefficient is independent of the chosen joining edges, since it is the limit of the same spin ratio. Changing its anchor is controlled by the odd-root transport theorem. GKS and pairing give the intrinsic bounds stated in the peer paper, including the sum over possible anchor pairings. Finite Walsh expansion extends the result linearly to every fixed local odd observable. For finitely many mutually escaping translated odd clusters, replace them successively; at each step the other clusters form a finite odd remote source set. For signed observables expand first, since their leading coefficient may vanish.

This does not create a bounded signed measure on the entire infinite spin space. Let \(B_R\) be the conditional magnetization at the origin given a remote boundary. The DLR identity gives \(\ell(B_R)=1\), whereas \(\|B_R\|_\infty\) is at most the finite-box plus magnetization and tends to zero at criticality. Thus the norms on increasing local algebras diverge. Every application above keeps the local observable fixed before taking the far limit.

The six-neighbor DLR expansion is also algebraically correct. For \(T_j=\tanh(j\beta_c)\), permutation and spin-flip symmetry leave three coefficients. Testing neighbor sums \(6,4,2\) gives
\[
 6a_1+20a_3+6a_5=T_6,\quad
 4a_1-4a_5=T_4,\quad
 2a_1-4a_3+2a_5=T_2,
\]
hence
\[
 a_1=(T_6+5T_2+4T_4)/32,\quad
 a_3=(T_6-3T_2)/32,\quad
 a_5=(T_6+5T_2-4T_4)/32.
\tag{PR14}
\]
The twenty triples split into eight triples with one neighbor on each axis and twelve containing an opposite pair. The six five-neighbor products are one cubic orbit. This yields the stated local amplitude relation.

For \(r_0=\sigma_0-\tanh(\beta_c\sum_{y\sim0}\sigma_y)\), conditioning outside \(0\) proves \(\langle r_0F\rangle=0\) when \(F\) avoids \(0\). Its contact term is
\[
 \langle\sigma_0r_0\rangle
 =\langle1-\tanh^2(\beta_c\sum_{y\sim0}\sigma_y)\rangle
 \ge\operatorname{sech}^2(6\beta_c)>0.
\]
Rewriting the DLR polynomial as \(a_1\Delta_{\rm lat}\sigma_0+r_0\) is valid. The vanishing leading odd amplitude of this combination does not give a scaling bound on a derivative insertion or a continuum Ward identity. The first peer review preserves this distinction correctly.

## 5. Quadratic comparison: the conditional retained-color gain

The quadratic theorem keeps a single exterior current color. Its genuinely necessary extra input beyond an unweighted two-hit inequality is a gain that stays nonnegative after conditioning on that color.

In a finite graph, fix a current \(m\) with sources \(zp\). For distinct \(x,z,p,z'\), compare an independent \(xz\)-current with a vacuum current, and define for \(0\le F(m)\le1\)
\[
 J(F)=Q^{zp,xz}[F(m)1_{\{z\leftrightarrow z'\}}]
       -Q^{zp,\varnothing}[F(m)1_{\{z\leftrightarrow z'\}}].
\]
For a component record \(T\ni z'\) avoiding \(z\), the ratio of the augmented to vacuum conditional record probabilities is
\[
 r(T)=G_{xz}^{\Gamma\setminus T}/G_{xz}^{\Gamma}
\]
if \(x\notin T\), and is zero if \(x\in T\). In the latter case the component would contain exactly one source of the second current. A positive crossing edge of the fixed \(m\) makes both record probabilities zero. Therefore the conditional gain is
\[
 j(m)=\sum_{T\ni z',\,z\notin T}
 P_{\mu_\varnothing}(C_{z'}=T\mid m)\,[1-r(T)]\ge0.
\tag{PR15}
\]
In particular \(0\le J(F)\le J(1)\). This remains true for an arbitrary test of the complete retained color, without a monotonicity assumption on \(F\).

After averaging \(m\), a record avoiding \(z\) also avoids \(p\), since its \(zp\)-current connects them. Its ratio to the double-vacuum record is \(G_{zp}^{\Gamma\setminus T}/G_{zp}^{\Gamma}\le1\). Replacing this factor by one in the nonnegative sum gives
\[
 0\le J(F)\le J(1)
 \le\frac{G_{xz'}G_{zz'}}{G_{xz}}-G_{zz'}^2.
\tag{PR16}
\]
The last equality used to identify this bound is ordinary one-hit switching. The conditional sign (PR15) must be established; the unweighted ADC gain alone would not justify inserting an arbitrary retained-color \(F\). Records containing \(x\) have been included with \(r(T)=0\).

## 6. Exterior color transfer and the double insertion

Let \(Q=\mu_{xp}\otimes\mu_\varnothing\), \(Q'=\mu_{xz}\otimes\mu_{zp}\), and \(a=G_{xz}G_{zp}/G_{xp}\). For the observed exterior edge set \(\mathcal E\), define
\[
 \mathcal G_z(N)=
 \{\exists b\le N:\partial b=zp,\ b_e=N_e\text{ on }\mathcal E\}.
\tag{PR17}
\]
Toggle a total-measurable labeled-strand choice of \(b\). This sends \((xp,\varnothing)\) to \((xz,zp)\) and transfers the old first-color exterior counts to the new second color. For any nonnegative total-current \(H\),
\[
 Q[1_{\{x\leftrightarrow z\}}HF(n_1)1_{\mathcal G_z}]
 =aQ'[HF(n_2)1_{\mathcal G_z}].
\tag{PR18}
\]
The complement has boundary \(xz\), so feasibility already forces the hit indicator on the left.

After removing \(\mathcal G_z\), both omitted nonnegative terms are bounded by the same uncolored switching mass. Their *difference* pays that mass once. For \(\mathcal E=\mathbb E\setminus E(\Lambda_N)\), if the \(xz\)-source component stays inside \(\Lambda_N\), a witness is the entire \(zp\)-color plus every sourceless \(xz\)-component carrying a positive observed edge. Its boundary is \(zp\) and it includes all observed strands. Components of different colors may overlap; no disjointness assumption is needed. Consequently the failure probability is bounded by the single-current tail \(\rho_M(N)\).

Take an inner marker \(z\) and a more distant regular marker \(z'\). A first transfer, the retained-color gain, and a second transfer yield
\[
\begin{split}
 Q[I_zI_{z'}F(n_1)]
 ={}&\frac{G_{xz}G_{zz'}G_{z'p}}{G_{xp}}\mu_{z'p}(F)
 +a_{x,p}(z)J(F)\\
 &+\varepsilon_1+a_{x,p}(z)\varepsilon_2,
\end{split}
\tag{PR19}
\]
with
\[
 |\varepsilon_1|\le a_{x,p}(z)\rho_M(N),\qquad
 |\varepsilon_2|\le a_{z,p}(z')\rho_M(N).
\tag{PR20}
\]
The second-hit indicator in the first error is retained until the stated upper bound is used. At \(F=1\), ordinary switching makes both errors exactly zero. The positive gain remains. These two facts explain the subsequent positive chain mass and its normalization.

## 7. All annular budgets and the normalization of the chain law

Use the same far-source-dependent admissible marker sets \(\mathcal A_k\) for both near roots. Put
\[
 a_x(z)=G_{xz}G_{zp}/G_{xp},\quad
 A_x(k)=\sum_{\mathcal A_k}a_x(z),\quad S_x(k)=G_{xp}A_x(k),
\]
\[
 U_k=A_x(k)^{-1}\sum_{\mathcal A_k}I_z,\quad
 U=L^{-1}\sum_kU_k,\quad B_x=\max_k|\mathcal A_k|/A_x(k).
\]
Then \(EU=1\). Let \(\Pi_x^{(1)}\) be the probability mixture with marker weights \(a_x(z)/(LA_x(k))\). Define the raw chain measure
\[
 \mathcal C_x=\frac2{L^2}
 \sum_{k<l}\sum_{z\in\mathcal A_k,z'\in\mathcal A_l}
 \frac{G_{xz}G_{zz'}G_{z'p}}{G_{xp}A_x(k)A_x(l)}\,\mu_{z'p},
 \qquad c_x=\mathcal C_x(1).
\tag{PR21}
\]
Writing \(d_x=L^{-2}\sum_k EU_k^2\) and \(\eta_x\) for the normalized sum of the positive gains in (PR19), one has exactly
\[
 EU^2=c_x+d_x+\eta_x,
\]
\[
 |E[U^2F]-\mathcal C_x(F)|
 \le d_x+\eta_x+(B_x+c_x)\rho_M(N).
\tag{PR22}
\]
The first error in (PR20), summed over the second marker, is the reason for \(B_x\). Dropping that normalizer would falsely improve the tail.

The required regular-scale bounds can be reconstructed without a higher-current theorem:

1. P1 gives \(G_{xz}\asymp g_k\), and \(G_{xz'}\asymp G_{zz'}\asymp g_l\), with \(g_k=G(R_ke_1)\). Admissibility gives the lower bound \(G_{zp}/G_{xp}\ge c\). Only this lower bound is needed for \(A_x(k)\).
2. The admissible set contains a sector of at least \(cR_k^3\) sites. To see why no regularity of the far endpoint is silently assumed, orient the maximal coordinate of \(p\) positively and choose \(z_1\in[3R_k/2,2R_k]\), with transverse coordinates of magnitude at most \(R_k/(4d)\). For \(y\in\Lambda_{R_k/d}\), the MMS cone comparison gives \(G_{yp}\le G_{zp}\). This sector is admissible.
3. P1 and susceptibility growth P3 imply \(\chi_{4R_k}\le CR_k^3g_k\), while \(A_x(k)\ge cR_k^3g_k\). In the finite two-hit upper bound, order \(z,z'\) by \(G_{zp}\le G_{z'p}\). The hit probability is at most \(CG_{zz'}a_x(z')\). Summing proves \(EU_k^2\le C\), including the repeated-marker diagonal, hence \(d_x\le C/L\).
4. From (PR16), the normalized gain for a pair \(k<l\) is at most \(Cg_l/g_k\). Successively *selected* radii are separated enough that P4 gives \(g_{k+1}\le g_k/2\). Thus \(\sum_{k<l}g_l/g_k\le L\), and \(\eta_x\le C/L\). Adjacent selected scales are included.
5. The chain coefficient divided by \(a_x(z)a_x(z')\) is
\[
 \frac{G_{xp}}{G_{zp}}\frac{G_{zz'}}{G_{xz'}}
 \le1+C R_k/R_l.
\tag{PR23}
\]
Admissibility supplies the first factor's bound, and the outer annulus P2 supplies the second. The geometric sum of \(R_k/R_l\), together with the previous two budgets, proves \({\rm Var}(U)\le C/L\).

It follows that \(|c_x-1|\le C/L\). For sufficiently many scales define the probability \(\Pi_x^{(2)}=\mathcal C_x/c_x\); the finitely many small-\(L\) cases are covered by TV \(\le1\).

The signed correction \(V=2U-U^2\) satisfies \(1-V=(U-1)^2\). It need not be positive. For \(0\le F\le1\),
\[
 |\mu_{xp}(F)-(2\Pi_x^{(1)}(F)-\Pi_x^{(2)}(F))|
 \le2({\rm Var}U+d_x+\eta_x)
 +(2+B_x+c_x)\rho_M(N).
\tag{PR24}
\]
This is the actual square-root improvement: the deviation is quadratic and costs \(1/L\), while the inserted quadratic current test is represented by two normalized mixtures plus controlled errors.

### 7.1 The far-source factor cancels only after chain normalization

Let \(h=|x-x'|/m\). P2 gives \(G_{x'z}/G_{xz}=1+O(h)\) at every marker and the same bound for \(S_{x'}(k)/S_x(k)\). The first mixture weights therefore have relative error \(O(h)\).

The raw chain weight is instead
\[
 W_x(k,z;l,z')=
 \frac2{L^2}\frac{G_{xp}G_{xz}G_{zz'}G_{z'p}}{S_x(k)S_x(l)}.
\]
Its ratio between roots has the form
\[
 W_{x'}/W_x=(G_{x'p}/G_{xp})(1+O(h)).
\tag{PR25}
\]
The far-source ratio is common to every index. Summing introduces precisely the same factor into \(c_{x'}/c_x\), so it cancels in the normalized chain probability weights. No estimate of that far ratio is required. Both mixtures have identical constituent single-current laws at the two roots, so comparing their weights proves an \(O(h)\) TV bound.

Finally \(B_x\le C/g_*(M)\). Equations (PR24)–(PR25) give the inspected result
\[
 {\rm TV}(\mu_{xp}|_{\mathcal E_N},\mu_{x'p}|_{\mathcal E_N})
 \le C\left[\frac{|x-x'|}{m}+\frac1L+
 \frac{\rho_M(N)}{g_*(M)}\right].
\tag{PR26}
\]
Here \(m\ge2dn\), \(M\ge2m\), \(N\ge2dM\), and the selected regular radii lie in \([m,M/2]\). The conclusion is uniform in the common endpoint \(p\notin\Lambda_N\). It keeps every exterior integer count, including crossing edges.

## 8. Critical and exterior limit order in the second peer review

The quadratic construction has a particularly useful finite-volume passage. At fixed \(x,x',p,m,M,N\), choose the finite marker sets using the limiting critical correlations. In each exhausting free box, keep those sets but recompute every source normalizer with that box's own correlations.

One does not need convergence of the nonlocal two-hit events. First bound every finite same-scale two-hit probability by its finite two-point formula; take limits of this finite set of spin coefficients. For ordered pairs use the exact finite mass identity and the coefficient upper bound for \(J(1)\). These yield upper limits for \(d_x,\eta_x\) and the variance. All positive denominators and chain coefficients converge.

For a test on finitely many exterior edges, the single-current expectations converge. The event that the single \(ab\)-source component exits the fixed \(\Lambda_N\) is witnessed inside \(\Lambda_{N+1}\), hence is a cylinder. There are finitely many pairs in \(\Lambda_M\). Their maximal exit probability therefore converges too. Passing (PR24) and comparing the limiting finite mixtures proves a bound independent of the chosen exterior cylinder.

To extend it to the entire exterior sigma algebra, approximate a bounded exterior function by finite-coordinate conditional expectations under the sum of the two probability measures. This preserves the uniform bound. No convergence of an arbitrary three-current union and no infinite-strand recoloring is used.

The optional FK replacement is
\[
 \rho_M(N)\le\pi_{\rm FK}(M,N)/g_*(M),
 \qquad
 \rho_M(N)/g_*(M)\le\pi_{\rm FK}(M,N)/g_*(M)^2.
\tag{PR27}
\]
It follows from domination of a single current by a *sprinkled*, source-conditioned FK law. It is an inequality, not equality of current and FK crossings. Fixed-\(M\) decay uses absence of an infinite critical FK cluster. It gives no growing-\(M\) rate.

## 9. Direct primary reading and version corrections

The following were inspected directly, beyond the peer manuscripts. Claims outside these read ranges are retained only where this unit had already separately adopted them; they are not represented as freshly reproved literature theorems.

| Primary | Freshly inspected range | Use retained here |
| --- | --- | --- |
| [Panis, arXiv:2406.15243v1](https://arxiv.org/html/2406.15243v1) | Theorem 2.4 and its three different conclusions; Proposition 2.5; Theorem 3.1 and its local-limit proof; entire Section 5, including regular-scale abundance, switching event, concentration and endpoint comparisons | Qualitative critical \(d=3\) single-pair inner/outer mixing, local IIC, exterior source transport, regular scales and the correctly conditioned FK domination |
| [Aizenman–Duminil-Copin, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4) | Section 3.2, including footnote 3; Theorem 5.12 with proof; Remark 6.5; Proposition 6.6 with its complete same-scale and ordered-scale proof; Appendix A.1–A.2, including the component-record proof and (A.10)–(A.18) | Fixed-source two-current finiteness in the stated critical setting, finite record ratios, one-/two-hit bounds, regular-scale geometry and concentration ingredients |
| [Perk, arXiv:1209.0731v4](https://arxiv.org/html/1209.0731v4) | Lemmas 3–4 with their complete proofs, equations (9)–(14) | Conditional-spin identity and six-neighbor Walsh algebra only; no high-temperature analytic continuation to criticality |

Panis's notation in the cited v1 contains several display-level problems. They must not be propagated into an application:

- In (5.10), the left switching-event indicator must be the complement when compared with the displayed right complement and the proof that follows.
- In the first line of (5.25), the step from current crossing to sprinkled FK crossing is an upper bound. The source denominator must cover the outer marked source box \(\Lambda_M\), since the intermediate source can be as far as \(M\); a minimum over only \(\Lambda_m\) is insufficient.
- The \(H_s,F_s\) labels and their associated inner/outer radii in parts of (5.23)–(5.26) should be read by their actual event definitions. A local event at the inner radius and an exterior event at the outer radius cannot be interchanged by relabeling an index.
- P1–P4 are used with Panis's numbering: annular comparability, local gradient regularity, susceptibility growth, and decay at sufficiently separated radii. ADC's intermediate numbering differs. A factor-two decay applies successively in the selected regular-scale order, not automatically at every raw dyadic index.
- A fixed ratio of intermediate radii does not ensure an arbitrarily large number of regular scales. The sufficient geometry is \(M/2\ge m^\gamma\), for fixed \(\gamma>2\), followed by the outer-tail choice. The qualitative proof chooses the inner bridge radius first, then a much larger intermediate start, sufficiently many regular scales, and finally the far exterior.

These repairs were checked against the proofs rather than treating the faulty displays as new hypotheses. The peer quadratic proof itself states the needed corrected exterior convention and scale count.

ADC's discussion after the finite two-hit bound expressly does not supply an arbitrary higher-order chain inequality. Consequently replacing \(2U-U^2\) by a higher polynomial does not by itself manufacture an inverse square logarithm or a power rate. One would need new estimates for higher insertions and their retained-color errors.

The no-infinite-two-current-component input is used exactly in the fixed-source critical state where this unit had already adopted critical continuity and the corresponding current passage. This inspection reread the relevant ADC statement and its role; it did not re-prove the entire critical-continuity literature. Likewise the bridge exponent \(\kappa<1/3\) in (PR6) is the earlier adopted adaptive spectral result, with its prior complete audit retained.

## 10. Existing projection results were checked before identifying any novelty

The following own-unit manuscripts were reread completely, including their proofs, before adding a spin corollary:

1. [local-odd-field-projection.md](local-odd-field-projection.md) already constructs the fixed-local odd coefficient \(\ell(F)\), uses finite factorial-current insertions, their exponential uniform integrability and pair-current mixing to compare separated fixed groups, and proves all-real-scale projection of every fixed local odd field onto the spin field in the stated \(L^p\) and distributional senses. Its translation cocycle and reflection argument already remove the anchor ambiguity.
2. [lipschitz-local-odd-moment-comparison.md](lipschitz-local-odd-moment-comparison.md) already gives arbitrary-odd-observable convex-order and moment bounds from the coordinate-oscillation majorant. Its proof does not infer coefficientwise moments merely from an MGF inequality. Its growing-block discussion already identifies the remaining convolution and support dependence.
3. [even-and-all-local-projection.md](even-and-all-local-projection.md) already controls every fixed even local field and combines the two parities for every fixed centered local observable. The even covariance is controlled by the square of the two-point function and the actual susceptibility growth. The all-local field projection is unconditional.

The corresponding source/adoption audit entries were checked for these scopes. In particular, no old projection hypothesis is closed by merely restating the new fixed-source colored theorem: the old fixed-observable projection theorem did not have that open hypothesis.

The new statement in [full-taylor-local-current-limit.md](full-taylor-local-current-limit.md) is different. It proves convergence of the actual sourced current after averaging the *entire* Taylor occurrence ensemble, with \(N\)-dependent geometry, an unbounded odd source count, a moving macroscopic root, and the true \(H_{N,v}(z)\) normalizer. It then obtains an explicit pointwise positive-tilt relative spin response by applying only the derived scores (PR12). The coefficient is the previously constructed \(\ell(F)\).

## 11. The new full-source mechanism and why the label estimate is essential

For the normalized Gaussian source \(f_N=w_N/\sqrt{V_N}\), let
\[
 \ell_N(v)=(G*f_N)(v),\quad
 M_N(z)=Ee^{zY_N},\quad H_{N,v}(z)=E\sigma_v\sinh(zY_N).
\]
The odd source law assigns the complete ordered list \(\mathbf p=(p_1,\ldots,p_m)\), \(m\) odd, mass
\[
 \frac{z^m\prod_i f_N(p_i)\,g_{\{v\}\triangle P(\mathbf p)}}
 {m!\,H_{N,v}(z)}.
\tag{PR28}
\]
After fixing the list, the sourced current uses \(P(\mathbf p)=\triangle_i\{p_i\}\). The count \(m\), near-root occurrences and root-component label multiplicity still use *all* indices.

Coefficientwise pairings and \(H_{N,v}(z)\ge z\ell_N(v)\) imply bounded moments of every order of \(m\), uniformly for \(0<z\le Z\). In particular one can directly average all \(k,k^2,k^3\) terms in (PR11), because \(k\le m\). No artificial source-count cutoff is needed.

The indispensable additional estimate is the occurrence intensity
\[
 E L_S
 =\frac z{H_{N,v}(z)}\sum_{y\in S}f_N(y)
 E[\sigma_v\sigma_y\cosh(zY_N)].
\]
Pairings split into the direct \(v,y\) pair and the case where both pair with source insertions. They yield
\[
 E L_S\le e^{z^2/2}\left[
 \frac{\sum_{y\in S}f_N(y)G(v-y)}{\ell_N(v)}
 +z^2\sum_{y\in S}f_N(y)\ell_N(y)\right].
\tag{PR29}
\]
For \(|v|_\infty\le AN\) and \(S=v+\Lambda_d\), the native Gaussian estimates give
\[
 P(L_S>0)\le C_{A,Z}
 \left[\frac{\chi_d}{\chi_N}+\frac{(1+d)^3}{N^3}\right].
\tag{PR30}
\]
This controls repeated labels that cancel in parity and labels coinciding with the root. A bound only on the surviving current sources would not suffice.

On \(L_S=0\), the parity set is odd, nonempty, distinct and outside the required window. Apply (PR11) to each exact list and average without dividing by the far-list probability. Taking \(d=\lfloor\sqrt N\rfloor\), \(R=\lfloor d^{\kappa/4}\rfloor\) gives the full odd local current-IIC comparison. Its unresolved moduli are still \(\mathfrak c_n(R)\) and \(\eta_n(d)\).

For the even complete Taylor ensemble, direct one-pair switching before bounding the geometry gives a stronger identity. Let \(c_y\) count all source occurrences in the total-current component of \(y\). Then
\[
 E c_y=z\ell_N(y)\,m_{N,y}(z),\qquad
 m_{N,y}(z)=H_{N,y}(z)/M_N(z)\le z\ell_N(y).
\tag{PR31}
\]
Selecting one occurrence leaves the odd series \(H_{N,y}\); replacing it by \(M_N\) would be a normalizer error.

Swap the two current colors outside the union of the total-current components meeting the parity source set. This preserves their source sectors and product weights. A local rooted record agrees with vacuum unless a parity-source component meets the observed set. Such a component contains at least two occurrence labels, so its hit indicator is at most \(c_y/2\).

Combining (PR31) with first boundary entry, and with the exact unrooted occurrence intensity, gives for \(W=v+\Lambda_r\)
\[
 {\rm TV}(\mathcal R_W(n_{\rm sourced}),\mathcal R_W(n_{\rm vacuum}))
 \le C z^2\left[
 \frac{(1+r)^3}{N^3}+\frac{(1+r)^2\chi_N}{N^3}\right].
\tag{PR32}
\]
This is uniform in all window centers and \(0\le z\le Z\), and allows \(r=o(\sqrt N)\) using the infrared susceptibility upper bound. It compares complete finite rooted current records, not their unobserved occurrence labels. The full derivation, collision cases, count-moment uniform integrability and order of limits are preserved in the separate proof.

## 12. What the quadratic mechanism does and does not supply for the original target

The exterior theorem reduces the concentration error from \(L^{-1/2}\) to \(L^{-1}\), by an exact quadratic signed identity. It also gives an explicit source-conditioned tail budget; that is a substantive improvement in the proof mechanism.

The separate tail supplement proves directly in finite nearest-neighbor boxes
\[
 \rho_M(N)\le \frac{C}{g_*(M)}
 \left(\frac{\chi_N}{N^2}\right)^2,\qquad
 \frac{\rho_M(N)}{g_*(M)}
 \le \frac{C}{g_*(M)^2}
 \left(\frac{\chi_N}{N^2}\right)^2.
\tag{PR33}
\]
The second denominator is unavoidable. Under the already specified conditional Gaussian regular variation, let \(p\in(1,3/2]\) and \(G(x)\asymp |x|^{-p}L(|x|)\). With \(M=N^\varepsilon\), \(0<\varepsilon<(p-1)/p\), and \(m\) a small fixed power of \(M\), the tail is a decaying power up to slow variation and there are \(c\log N\) regular scales. Thus the exterior comparison is \(O(1/\log N)\) in that conditional regime.

This bound is not in \(L^1(dN/N)\). Nor does it remain small after division by the lattice mesh \(1/N\). These statements concern the displayed upper bound; they do not show that the actual signed response is nonintegrable. They also do not improve \(\mathfrak c_n\) or \(\eta_n\) automatically: moving a near root while observing a far exterior is a different theorem from inner/outer decorrelation or changing a far source while observing the inner current.

The exact native radial response still observes source occurrence positions, their macroscopic radial scores, root-label multiplicity and the nonzero surplus carried by large components. Its observable is not confined to the current count window in (PR11) or the record comparison (PR32). The passage from these local laws to a convergent macroscopic signed radial primitive therefore remains a separate unresolved step.

No pure-power variance amplitude, full-sequence spin-field limit, limiting four-point anchor, non-Gaussianity at that normalization or conformal covariance is certified by these inspections. No numerical checker or simulation was needed or run. The retained conclusions are the displayed mathematical comparisons with all their source partitions, finite-window order and quantitative costs.

### 12.1 A fourth-degree correction would need cancellation of the insertion errors

The next algebraic candidate is
\[
 1-(1-U)^4=4U-6U^2+4U^3-U^4.
\tag{PR34}
\]
Even a new estimate \(E(U-1)^4\le C/L^2\) would only improve the concentration part. In the established quadratic comparison, the repeated-scale marker contribution \(d_x\) and the retained-color source-pair gain \(\eta_x\) are each \(O(1/L)\). Their coefficients do not become smaller merely by bounding a higher moment of \(U-1\).

Here is a precise sufficient insertion problem, without asserting its solution. For \(1\le r\le4\), form a candidate positive ordered-chain measure from \(r\) strictly increasing selected scales. Its unnormalized coefficient is
\[
 \frac{r!}{L^r}\,
 \frac{G_{xz_1}G_{z_1z_2}\cdots G_{z_{r-1}z_r}G_{z_rp}}
      {G_{xp}\prod_{j=1}^r A_x(k_j)}.
\tag{PR35}
\]
If its mass is positive, denote the normalized chain probability by \(\Pi_x^{(r)}\), and define the exact signed insertion remainder
\[
 S_r(F)=E[U^rF]-\Pi_x^{(r)}(F).
\]
Besides the fourth centered moment, the desired route would require the uniform retained-exterior bound
\[
 \sup_{0\le F\le1}
 |4S_1(F)-6S_2(F)+4S_3(F)-S_4(F)|
 \le C/L^2+\hbox{explicit source-normalized outer errors}.
\tag{PR36}
\]
One also needs controlled positive chain masses and a proof of each ordered insertion. Equation (PR36) could follow from an exact cancellation of the leading repeated-scale and source-pair gains; bounding their absolute values separately by \(C/L\) cannot establish it. The masses' normalization errors must enter this same signed measure calculation. Cancellation of their scalar total masses at \(F=1\) would not suffice for an arbitrary exterior test.

For three or four insertions, replacing an auxiliary \(xz\)-current by vacuum would leave differences such as
\[
 Q^{zp,xz}\!\left[F(m)\prod_{j=2}^r1_{\{z\leftrightarrow z_j\}}\right]
 -
 Q^{zp,\varnothing}\!\left[F(m)\prod_{j=2}^r1_{\{z\leftrightarrow z_j\}}\right].
\tag{PR37}
\]
The proved one-target conditional gain (PR15) does not provide a signed cancellation formula or the required bound for these multiple-target differences. New finite component-record or switching identities would have to preserve them through all later insertions. Repeated scale indices also produce real same-annulus terms; they cannot be silently omitted by restricting to the strictly ordered chains in (PR35). Successive exterior failures may introduce further powers of marker and short-source normalizers, which must be computed instead of reusing the quadratic tail coefficient.

There is one algebraic part that poses no additional far-endpoint-ratio assumption: after rewriting \(A_x=S_x/G_{xp}\), the root ratio of the raw \(r\)-chain weight is
\[
 (G_{x'p}/G_{xp})^{r-1}(1+O(r|x-x'|/m)).
\]
Its first factor is common to all \(r\)-chain indices and would cancel after that chain's own normalization, just as at \(r=2\). This observation leaves (PR36), the higher retained-color identities, the repeated-marker terms and their outer budgets genuinely unproved.
