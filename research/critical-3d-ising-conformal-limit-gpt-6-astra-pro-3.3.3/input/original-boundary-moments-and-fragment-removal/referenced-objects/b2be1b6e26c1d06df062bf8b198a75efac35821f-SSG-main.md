# Selected physical spins and Gaussian observations in the fixed current–FK joint

Ising 3.3.3, 2026-10-11 UTC. SSG-v1. Author of this reconstruction and the new calculations: `/root/selected_spin_route`. This is an unreviewed candidate; no PASS is recorded. Old-source preparation was separately frozen as `preparation-freeze.json`, SHA256 `5d97b7bb72a6f7d739c57ed82dd6a694e37040b1abd37eb71e6e2b7668026630`. No other current candidate was read during that preparation or this derivation.

After the preparation freeze and the writing of the initial, unfrozen 319-LF draft, root disclosed a summary of the older unpublished FA/SCL candidate `actual-current-selected-spins-and-terminal-freshening.md`: 178 LF, SHA256 `5858ec1e9dd75b950c9d3d8cc921b29569f0a662b8ba1fac3f4c9a67c1bffb0e`, Git blob `1097bb9fb85743e743e765c712cb0ac0980e8e25`. Its complete body and old review package were unavailable; our post-freeze read-only blob GET returned 404. The disclosed old result already contains the actual integer posterior, ordinary/fresh distinction, monochromatic completed path, a stronger whole-path hard-TV estimate and hard-spin oracle/trial formulas. Their priority is retained below. They are reconstructed here with proofs and are not presented as new SSG discoveries or as a received PASS. The exact disclosure, unsuccessful recovery, source scopes and preserved initial draft are recorded separately in this package.

## 1. Result and original boundary

We retain the actual current–q–FK–physical-spin joint already constructed in CCS/CFK and used by NFK. We first reconstruct the conditional-kernel distinction previously reached in the unpublished SCL: after every supported integer answer, the unqueried currents have their two actual residual sources, but the physical-spin kernel still uses the original graph, its revealed positive support, and its original augmentation coins. Ordinary completion clears both residual sources; it does not remove that revealed support from the physical-spin construction.

This also reconstructs a non-rare hard-spin distinction from fresh terminal spins. Under every nonzero original mismatch completion, the two distinct generating marks carry the same spin in each physical replica. A fresh free spin on the terminal deleted graph disagrees at those marks with probability at least a fixed finite-energy constant. This two-mark bound is weaker than the whole-path estimate in the disclosed SCL and is used only as setup for the exact Gaussian pair calculation. It does not contradict NPF's normalized fresh-prediction upper bound, nor prove a macroscopic field discrepancy.

The new calculations in this draft are the root-component q-flip response, exact Gaussian pair tests, exact conditional predictions from a certified monochromatic selected block, and a positive Gaussian-only test for the unchanged observable
\(T_{\rm spin}=M(\sigma^{(1)})M(\sigma^{(2)})/V\). The block formulas explicitly retain current-record side information. The Gaussian-only test does not use the record or the marks in its coefficients. Its actual profile is the original \(s_z=\alpha w_R(z)/\lambda_R\), not a dose selected after seeing marks. We give its exact noise cost, a lower bound retaining the selected second/sixth moments, and a uniform sixth-moment ceiling under an actually bounded completed density. All estimates keep the actual source bias and completed density. Their positive selected second-moment payment remains unresolved; the original fixed-power, full-real-mesh, all-Schwartz-moment, non-Gaussian Mobius/SCT problem is **OPEN**.

Direct old premises are CCS, CFK, NFK, IH, OC, LH and NPF with the reading scopes in the preparation. After that freeze, EG Section 8 and GLM Section 5 were fetched at the same fixed ref solely to verify the original Gaussian intensity definition. Their prior-specific comparison and likelihood theorems are not imported into the selected law. Existing conditional-law, coloring, finite-current completion, source-restoration and Wick ceilings keep their original attribution. The root-color response and elementary Gaussian calculations do not constitute a new current coupling or a general channel-simulation theorem. A bounded source search cannot establish literature-wide novelty.

## 2. One fixed natural joint and its source prior

Initially let \(G=(\mathcal V,\mathcal E)\) be a finite connected graph with free boundary, zero field and finite positive edge couplings \(J_e\). Let \(w\ge0\), \(w\ne0\), and put
\[
 M(\sigma)=\sum_z w_z\sigma_z,\quad
 V=E_{\mu_G}M^2,\quad c_4=E_{\mu_G}M^4/V^2,\quad
 \delta=(3-c_4)/2,\qquad
 \pi(a,b)=w_aw_bG_G(a,b)/V.
 \tag{SSG1}
\]
Repeated physical labels are retained. Sample the ordered generating pair \((a,b)\) with \(\pi\), then the original independent currents
\(n_1\sim P_G^{a\triangle b}\), \(n_2\sim P_G^\varnothing\). Independently sample the ordered targets \((x,y)\) with the same \(\pi\). Thus the record-generating four-mark law is exactly \(P=\mu_{\rm current}\otimes\pi\), not proper four-source Q. The query policy is the old deterministic first-charged/first-unread synchronous NS policy, continued to its ordinary completion \(\tau\). Proper observation remains the old \(\nu\le T\), excluding the answer to the prospective target-separating query.

The physical pair is appended by the existing natural kernel. Set \(N=n_1+n_2\), color every complete component of \(\operatorname{supp}N\), including isolated vertices, independently and fairly to obtain \(q\). On \(H(q)=\{uv:q_u=q_v\}\), add independent coins of probability \(p_e=1-e^{-2J_e}\), and let \(\Omega\) be their union with \(\operatorname{supp}N\). Give each complete \(\Omega\)-component an independent fair first-spin sign, denoted \(\sigma^{(1)}\), and set \(\sigma_z^{(2)}=q_z\sigma_z^{(1)}\). The symbol \(\tau\) remains exclusively the ordinary stopping time. Augmentation coins may equivalently be sampled independently on every original edge before q is known, and then used only on eligible agreement edges; this realization is used in the root-color proof below.

Write this kernel as \(\mathscr C_G(N;d\sigma^{(1)}d\sigma^{(2)})\). To make its content explicit, on the finite graph its probability mass is
\[
\begin{split}
\mathscr C_G(N;s,t)
={}&2^{-k(N)}\sum_{q:\,q\text{ constant on }N}
 \mathbf1_{\{t=qs\}}
 \sum_{\operatorname{supp}N\subseteq\omega\subseteq H(q)}
 2^{-k(\omega)}\mathbf1_{\{s\text{ constant on }\omega\}}\\
&\hspace{8mm}\times
 \prod_{e\in\omega\setminus\operatorname{supp}N}p_e
 \prod_{e\in H(q)\setminus\omega}(1-p_e).
\end{split}
\tag{SSG2}
\]
The component counts include every original vertex. Coins on already positive current edges have been integrated out with total factor one. Each of the three sequential kernels is normalized, so SSG2 is a probability. It depends on the total current, while the actual two separate currents and their source law are retained. In particular it is not a newly chosen free-spin kernel on a deleted graph.

Let \(\eta=\mu_G\otimes\mu_G\) be the original unweighted two-spin reference and \(\mathcal B\) its colored-FK extension. CFK/NFK give the exact fixed-pair spin density
\[
 h_{ab}(s,t)=\frac{\kappa_{ab}(s,t)}{G_G(a,b)},\qquad
 \kappa_{ab}(s,t)=P_{\mathcal B}(a\leftrightarrow b\text{ in }\Omega\mid s,t).
 \tag{SSG3}
\]
Hence, after hiding the generating marks, the physical-spin marginal of this very joint is \(h_w\eta\), where
\[
 h_w(s,t)=\frac1V\sum_{a,b}w_aw_b\kappa_{ab}(s,t)
 =E_{\mathcal B}[\rho\mid s,t],\qquad
 \rho=V^{-1}\sum_{D\in\mathcal C(\Omega)}W_D^2,\quad W_D=\sum_{z\in D}w_z.
 \tag{SSG4}
\]
Thus \(E_\eta h_w=1\) and \(E_\eta h_w^2\le E_{\mathcal B}\rho^2\le c_4\le3\). SSG3–4 are inherited CFK/NFK identities. This physical prior is neither silently replaced by \(\eta\) nor by the different unmarked quadratic lift \((M(s)^2+M(t)^2)/(2V)\). The second independent original target prior remains present when a completed weight depends on \((x,y)\).

## 3. Integer answers, ordinary completion and the actual physical kernel

Let \(b_k\) be a supported finite NS record with the four physical marks, queried set \(F\), and both integer values \(z^1_e,z^2_e\) on every queried edge. Set \(H=G\setminus F\), retain all vertices, and define
\[
 S_1=(a\triangle b)\triangle\partial z^1_F,
 \qquad S_2=\partial z^2_F.
 \tag{SSG5}
\]
Because the policy and stop flags are deterministic functions of the marks and the observed parities, conditioning on this supported record adds no hidden constraint to unqueried counts. The finite current weight factorization gives
\[
\begin{gathered}
 P(n^i|_H=m_i\ (i=1,2)\mid b_k)
   =P_H^{S_1}(m_1)P_H^{S_2}(m_2),\\
 P(n^1_F=z^1,n^2_F=z^2\mid a,b,x,y)
 =\left(\prod_{e\in F,i=1,2}\frac{J_e^{z_e^i}}{z_e^i!}\right)
 \frac{\mathcal Z_{S_1}(H)\mathcal Z_{S_2}(H)}
 {\mathcal Z_{a\triangle b}(G)\mathcal Z_\varnothing(G)}.
\end{gathered}
\tag{SSG6}
\]
The second formula is for the cylinder associated with the specified legal record, conditional on its initial marks. Every displayed denominator is positive on its stated support. Its critical use is through actual finite-deletion kernels and cylinder limits, not infinite partition sums.

Consequently the exact conditional physical-spin law is
\[
\boxed{\quad
 \nu_{b_k}(d\mathbf s)
 =\int P_H^{S_1}(dm_1)P_H^{S_2}(dm_2)\,
 \mathscr C_G(z^1_F+z^2_F+m_1+m_2;d\mathbf s).
 \quad}
 \tag{SSG7}
\]
The graph in \(\mathscr C_G\) is the original G. Both queried counts, their positive support and original couplings enter SSG2. This is more than a reference to an unspecified conditional kernel: SSG2, SSG5 and SSG6 supply all its finite factors and source constraints.

If only the parity record is retained, integrate SSG7 over its actual count law. On each queried edge and in each color, independently conditional on all recorded parities, this law is
\[
 P(z_e=j\mid z_e\bmod2=r)
 =\begin{cases}J_e^j/(j!\cosh J_e),&r=0,\ j\text{ even},\\
 J_e^j/(j!\sinh J_e),&r=1,\ j\text{ odd},\\0,&\text{otherwise}.
 \end{cases}
 \tag{SSG8}
\]
This follows from the same product weights: the residual sources depend only on parity. The old IH ancillary-magnitude statement therefore remains exact. No newly resampled support is substituted for actual queried magnitudes.

At ordinary completion \(S_1=S_2=\varnothing\). Formula SSG7 then has two fresh vacuum currents on H as its integration law, but still the full \(\mathscr C_G\) with the fixed exposed current. A different construction that discards that exposed current and uses \(\mathscr C_H(m_1+m_2)\) has physical-spin law \(\mu_H\otimes\mu_H\) by the vacuum CFK identity. This latter law is exactly the fresh terminal law used by NPF. Equality of the two residual-current source sets does not equate those two spin kernels.

For clarity, ordinary completion and proper completion are not interchanged. At an intermediate proper prefix the original second residual source is generally nonempty. Under proper four-source Q the first residual source is \(S_1\triangle x\triangle y\); that experiment also has its different original mark prior. Neither its source nor its prior appears in place of SSG6–7.

## 4. Actual answered completion weights and retained selection

Use the exact OC/LH construction. On the original record, \(L_0=\mathbf1_A\xi\), \(L_{k+1}=L_k\min(1,q_k(z_k)/p_k(z_k))\), and it is frozen after \(\nu\). An allowed nonnegative completed weight is a submeasure of
\[
 d\mathfrak F(k,b_\tau,x,y)
 =\mathbf1_{\{k<\nu\}}(L_k-L_{k+1})\,g_k(b_\tau,x,y)\,dP,
 \qquad 0\le g_k\le1.
 \tag{SSG9}
\]
For the original LH lift, \(g_k\) includes its actual predictable \(\gamma_k\chi_k\), and integrating its independent normalized auxiliary hit restriction supplies another factor in \([0,1]\). This retains the original-heavy mismatch answer and the unchanged original future to \(\tau\). Its complete-record projection has density
\(j=\sum_{k<\nu}(L_k-L_{k+1})g_k\), with \(0\le j\le\mathbf1_A\xi\). In any actually stipulated bounded sector or capped experiment keep its actual bound \(j\le B\); no unconditional fixed B is asserted.

Append the same natural physical kernel to this selected original experiment. Since the projected j depends on the full recorded data and not on the newly appended physical colors or Gaussian noises, the physical-spin law conditional on the full record remains SSG7 or its parity mixture. Its unconditional, unnormalized physical density is instead
\[
 h_{\mathfrak F}(\mathbf s)
 =h_w(\mathbf s)E_{\rm natural}[j\mid\mathbf s],\qquad
 \mathfrak F(1)=m=E_\eta h_{\mathfrak F},\qquad
 0\le h_{\mathfrak F}\le B h_w\quad(j\le B).
 \tag{SSG10}
\]
The conditional expectation includes the original generating marks, targets and original completion. This source/selection density cannot be discarded when comparing to an original-spin Gaussian theorem under \(\eta\).

At an earlier record the selection changes the future law. In particular the selected physical kernel there is the zero-safe Bayes ratio
\[
 \frac{E_P[j\,\mathscr C_G(N;d\mathbf s)\mid b_k]}
 {E_P[j\mid b_k]}
 \tag{SSG11}
\]
on a positive denominator, where the expectation includes the original future and unqueried currents. It is not SSG7 without the future factor. Similarly the next-answer law acquires \(E_P[j\mid b_k,z]/E_P[j\mid b_k]\). Only predictable scalar scores permit OC's compensator \(L_k\operatorname{TV}(p_k,q_k)\). All integrations below use j against the complete original record, so this distinction is never bypassed.

Here and in SSG11, P denotes the original mark/current law extended to its complete unqueried currents, with the deterministic record as its measurable image. It does not mean a record marginal without the current variables needed by \(\mathscr C_G\).

LH's exact completed intensity and source factors remain unchanged: \(s_2\), \(G_0L\chi/s'\), \(g_{D\setminus U}(S\setminus U)^2\), the cancellation coefficient and both ordered partner evaluations are not replaced by any spin correlation below. No inequality here identifies the LH auxiliary hit with physical prediction.

## 5. An averaged physical-spin distinction, with an exact Gaussian test

For \(a\ne b\), the two source marks belong to the same complete N-component almost surely. This is elementary finite source parity and, at criticality, the old complete-component passage. They therefore belong to one \(\Omega\)-component. Under every supported record, including after the current-only selections in Section 4,
\[
\begin{gathered}
 \sigma^{(1)}_a=\sigma^{(1)}_b,\qquad
 \sigma^{(2)}_a=\sigma^{(2)}_b,\qquad
 (\sigma^{(1)}_a,\sigma^{(2)}_a)\text{ are independent fair signs},\\
 \left\|\nu_{b_\tau}^{(1)}|_{\{a,b\}}
             -\mu_{H_{b_\tau}}|_{\{a,b\}}\right\|_{\rm TV}
 =\frac{1-G_{H_{b_\tau}}(a,b)}2.
\end{gathered}
\tag{SSG12}
\]
The fair root pair follows because q on its N-component is fair, while its first-spin sign is fair conditional on q and \(\Omega\). Global flip of either physical replica preserves the entire current record and every permitted selection. For the TV calculation, the natural pair is uniform on \(++\) and \(--\); the fresh zero-field pair has probabilities \((1+g st)/4\), \(g=G_H(a,b)\). The missing mass on unequal signs is exactly \((1-g)/2\), which equals total variation.

In the critical nearest-neighbor cubic model, every terminal H has degree at most six and coupling \(\beta_c\). Conditioning its fresh spin at a on all other spins gives, for distinct b,
\[
 G_H(a,b)\le\tanh(6\beta_c),\qquad
 \varepsilon_c:=\frac{1-\tanh(6\beta_c)}2
              =\frac1{1+e^{12\beta_c}}>0.
 \tag{SSG13}
\]
The same bound follows in every finite free box and passes to the fixed-deletion state. No random-domain covariance envelope is needed. An a=b initial record has \(\tau=0\) and no mismatch decrement, so every nonzero measure SSG9 is supported on a different from b. The possible terminal pool E includes both marks. Therefore, if \(m=\mathfrak F(1)>0\),
\[
 \frac1m\int
 \left\|\nu_{b_\tau}^{(1)}|_{E_{b_\tau}}
       -\mu_{H_{b_\tau}}|_{E_{b_\tau}}\right\|_{\rm TV}
 \,d\mathfrak F^{\rm record}\ge\varepsilon_c.
 \tag{SSG14}
\]
This bound uses every selected record. It concerns conditional selected-spin laws in the stated natural joint. The older SCL summary supplies the prior whole-path obstruction; SSG12–14 are a self-contained weaker reconstruction, not a claimed new obstruction. They do not compare the original marginal \(\mu_G\) with \(\mu_H\), disprove an arbitrary alternative joint, or give a normalized macroscopic source-prediction lower bound.

Now fix a deterministic Gaussian intensity profile \(s_z\ge0\), before drawing marks or currents. In this same joint append
\[
 Y_z^{(i)}=\sqrt{s_z}\,\sigma_z^{(i)}+Z_z^{(i)},\qquad i=1,2,
 \tag{SSG15}
\]
with all standard normal noises independent of the entire natural joint. Reading the coordinates selected by a record does not change their intensities. For the one-replica pair a,b define \(d(s)=2\Phi(\sqrt s)-1\), with \(d(0)=0\). Applying this identical channel to the natural conditional pair and the fresh pair gives
\[
\boxed{\quad
 \|\mathcal L_{\nu_{b_\tau}}(Y_a^{(1)},Y_b^{(1)})
       -\mathcal L_{\mu_H}(Y_a^{(1)},Y_b^{(1)})\|_{\rm TV}
 =\frac{1-g}2\,d(s_a)d(s_b).
 \quad}
 \tag{SSG16}
\]
The nonnegative test \(\mathbf1_{\{Y_a^{(1)}Y_b^{(1)}>0\}}\) attains this difference. Indeed the difference of the equal-sign and unequal-sign Gaussian mixtures is one half the tensor product of the two differences between the \(+\sqrt{s_z}\) and \(-\sqrt{s_z}\) normal densities. Its sign is the sign of \(Y_aY_b\); one half of its absolute integral, the total variation of those two mixtures, equals \(d(s_a)d(s_b)\). The fresh mixture puts weight \((1-g)/2\) on the unequal hidden pair. This proves both equality and optimality, including zero intensities.

Equation SSG16 is an exact legal Gaussian test with record/mark side information explicitly retained. It gives lower bound \(\varepsilon_c d(s_a)d(s_b)\). Since \(d(s)\le\min(1,\sqrt{2s/\pi})\), its value is also at most \(\sqrt{s_as_b}/\pi\). In particular if an original deterministic profile has \(s_*:=\sup_z s_z\to0\), this particular Gaussian discrepancy is at most \(s_*/\pi\), even though SSG14 stays positive. Assigning a fixed dose to the two already selected marks would be a different profile and is not used to assert a macroscopic original-channel separation.

## 6. Exact same-target response and conditional Gaussian prediction

Let \(B_b\) be a finite record-measurable set containing a and certified, in the actual conditional current law, to lie in the complete source N-component \(K_a(N)\). The set \(\{a,b\}\) is always allowed. A set attached to these marks by revealed positive paths is also allowed. The full possible pool E, containing endpoints of zero queries, is not automatically such a set. Put \(W_B=\sum_{z\in B_b}w_z\) and \(t_B=\sum_{z\in B_b}s_z\).

Use the same fixed physical observable \(U=T_{\rm spin}=M(\sigma^{(1)})M(\sigma^{(2)})/V\). Define on the actual conditional law
\[
 A_b=E_{\nu_b}[M(\sigma^{(1)})\sigma_a^{(1)}],\qquad
 R_b=E_{\nu_b}[U\,\sigma_a^{(1)}\sigma_a^{(2)}].
 \tag{SSG17}
\]
The following bounds retain the natural source bias:
\[
 A_b=E\left[\sum_z w_z\mathbf1_{\{z\leftrightarrow a\text{ in }\Omega\}}\mid b\right]
 \ge E[W_{K_a(N)}\mid b]\ge W_B,
 \qquad
 R_b\ge E[W_{K_a(N)}^2/V\mid b]\ge W_B^2/V.
 \tag{SSG18}
\]
The A identity follows by averaging the independent first-spin cluster signs. Here is a direct proof for R, which avoids an unproved source-monotonicity statement for currents. Fix the complete original N and its source component K, of weight W. Expose all other independent N-component q-colors and all augmentation coins. When q on K is switched from minus to plus, the augmented graph outside K is unchanged. Let \(C_i^+\), respectively \(C_j^-\), be its distinct plus, respectively minus, components joined to K by at least one successful augmentation coin, with masses \(c_i\), respectively \(d_j\). Set \(C=\sum_i c_i\), \(D=\sum_j d_j\).

After first-spin signs are integrated out, \(VU\) has conditional mean \(\sum_{D'}q_{D'}W_{D'}^2\). The difference of this mean when q(K) is plus versus minus is exactly
\[
 (W+C)^2-\sum_i c_i^2+(W+D)^2-\sum_j d_j^2\ \ge\ 2W^2.
 \tag{SSG19}
\]
Only the components attached through K change; all other terms cancel. Multiplication by the fair root color and averaging gives one half of this difference. This proves R at fixed N, then SSG18 by the actual conditional current law. Every term is a mass with the original nonnegative w. Neither current support FKG nor a changed current coupling is invoked.

Let
\(Q(t)=E[\tanh^2(t+\sqrt t Z)]\), \(Q(0)=0\). For a fair sign observed at strength t this is its exact prediction energy. Its useful elementary bounds are
\[
 \frac{t}{1+t}\le Q(t)\le\min(t,1).
 \tag{SSG20}
\]
The lower bound is the linear-regression Rayleigh quotient. The posterior identity also gives \(Q(t)=E\tanh(t+\sqrt t Z)\); subtract \(E\tanh(\sqrt t Z)=0\) and use the one-Lipschitz property for the upper bound t.

All spins of either replica in \(B_b\) equal that replica's root sign. The sufficient Gaussian statistic on this block is
\(L_i=\sum_{z\in B_b}\sqrt{s_z}Y_z^{(i)}\), of conditional law \(t_B\sigma_a^{(i)}+\sqrt{t_B}Z_i\). Root signs are independent and fair conditional on b. Independent global flips of the two replicas imply
\(E[M(\sigma^{(1)})\mid b,\sigma_a^{(1)},\sigma_a^{(2)}]=A_b\sigma_a^{(1)}\) and \(E[U\mid b,\sigma_a^{(1)},\sigma_a^{(2)}]=R_b\sigma_a^{(1)}\sigma_a^{(2)}\). Therefore
\[
\begin{gathered}
 E[M(\sigma^{(1)})\mid b,Y_{B_b}^{(1)}]=A_b\tanh L_1,
 \qquad V^{-1}E[E(M\mid b,Y_{B_b}^{(1)})^2\mid b]=A_b^2Q(t_B)/V,\\
 E[U\mid b,Y_{B_b}^{(1)},Y_{B_b}^{(2)}]
   =R_b\tanh L_1\tanh L_2,
 \qquad E[E(U\mid b,Y_{B_b}^{(1)},Y_{B_b}^{(2)})^2\mid b]
   =R_b^2Q(t_B)^2.
\end{gathered}
\tag{SSG21}
\]
These energies lower-bound prediction with the complete Gaussian output when the same record b is available as side information. The bounded positive probe \((1+\tanh L_1\tanh L_2)/2\) has conditional U-response \(R_bQ(t_B)^2/2\). Thus a concrete same-joint positive probe and its actual response have been supplied, rather than an auxiliary current-event label. Record side information has not been claimed to be recoverable from Gaussian observations alone.

For completeness, the one-replica full conditional Gaussian energy has the explicit oracle upper bound
\[
 \frac1V E\!\left[E(M\mid b,Y^{(1)})^2\mid b\right]
 \le\frac1V E\!\left[\sum_{D\in\mathcal C(\Omega)}W_D^2
                Q\!\left(\sum_{z\in D}s_z\right)\middle|b\right]
 \le V^{-1}E[M^2\mid b].
 \tag{SSG22}
\]
Reveal q and \(\Omega\) as additional information to prove this inequality. Conditional on them and b, the first-spin component signs are independent fair signs; different component statistics have zero cross mean. No oracle is used in the lower bound or mistaken for an allowed simulation. The corresponding hard-observation oracle mechanism was already present in the old SCL. For the hard observation of \(\sigma^{(1)}_{E_b}\), it gives lower bound \(A_b^2/V\) if a is in E, and upper bound \(V^{-1}E[\sum_{D:D\cap E_b\ne\varnothing}W_D^2\mid b]\); the new displayed variant retains the component Gaussian doses and Q factors.

In the bounded completed sector, all these actual conditional energies and responses may be integrated against j without changing their kernels. In particular
\[
 \int R_b^2Q(t_B)^2\,d\mathfrak F^{\rm record}
 \ge\int\frac{W_B^4}{V^2}\left(\frac{t_B}{1+t_B}\right)^2d\mathfrak F^{\rm record}.
 \tag{SSG23}
\]
This is an actual completed Gaussian-prediction lower bound with every weight retained. It supplies no lower bound for its right side independent of scale. By Cauchy–Schwarz \(R_b^2\le E[U^2\mid b]\). Moreover the original moment ceiling gives
\[
 E_{\rm natural}U^2=E_\eta[h_wU^2]
 \le(E_\eta h_w^2)^{1/2}(E_\eta U^4)^{1/2}
 \le c_4^{3/2}\le3\sqrt3,
 \qquad
 \int E[U^2\mid b]d\mathfrak F^{\rm record}\le Bc_4^{3/2}\quad(j\le B).
 \tag{SSG24}
\]
Here \(E_\eta U^4=c_4^2\) uses the original independent reference replicas; the natural selected replicas themselves were not assumed independent. This yields a genuine uniform finite upper bound, not a deficit-small one.

## 7. A positive Gaussian-only probe with no current side information

### 7.1 Exact bounded probes, including a bounded Lipschitz probe

The block formulas above do not remove b. There is also a direct legal Gaussian-only test. Suppose the already fixed profile in SSG15 has \(s_z>0\) on the source and
\(\mathcal A=\sum_z w_z^2/s_z<\infty\). This is an explicit profile condition, not a new choice made after sampling. Write \(M_i=M(\sigma^{(i)})\). The deterministic nonnegative-coefficient statistics and probes are
\[
\begin{gathered}
 S_i=\sum_z\frac{w_z}{\sqrt{s_z}}Y_z^{(i)}
     =M_i+\sqrt{\mathcal A}\,Z_i,\qquad T_i=S_i/\sqrt{\mathcal A},\\
 F_\psi(Y)=\frac{1+\psi(T_1)\psi(T_2)}2,
 \qquad \psi\in\{\operatorname{sign},\tanh\}.
\end{gathered}
\tag{SSG25}
\]
The noise sums converge in L2. Their coefficients in T have squared sum one. These statistics read neither b nor any generating or target mark. The tanh version is in [0,1], and every finite-coordinate approximation is 1-Lipschitz in the Euclidean observation coordinates: the two coordinate coefficient vectors each have norm at most one, and each partial derivative of \((1+\tanh t_1\tanh t_2)/2\) has absolute value at most 1/2. The complete-record statistic is their L2 limit. No claim that the countable Gaussian noise sequence belongs to l2 is needed.

For any conditional law \(\nu_b\), the unselected natural law, or any normalized selected law \(\mathfrak F/m\) with m>0, let \(E_*\) denote expectation in that same law. Put
\(a_{\psi,\mathcal A}(u)=E_Z\psi(u/\sqrt{\mathcal A}+Z)\). This is odd and has the sign of u. For sign it equals \(2\Phi(u/\sqrt{\mathcal A})-1\). Independent replica flips give \(E_*U=0\), \(E_*F_\psi=1/2\), and
\[
\begin{gathered}
 \mathcal R_{*,\psi}:=2E_*[UF_\psi(Y)]
 =\frac1V E_*[M_1M_2\,a_{\psi,\mathcal A}(M_1)a_{\psi,\mathcal A}(M_2)]\ge0,\\
 E_*[E_*(U\mid Y)^2]\ge\mathcal R_{*,\psi}^2,
 \qquad
 \mathcal R_{*,\psi}\le\min\!\left\{\sqrt{E_*U^2},
                  \frac{L_\psi^2 V}{\mathcal A}E_*U^2\right\},
 \quad L_{\rm sign}=\sqrt{2/\pi},\quad L_{\tanh}=1.
\end{gathered}
\tag{SSG26}
\]
The first integrand is nonnegative termwise. The mean-zero test \(2F_\psi-1\), whose second moment is at most one, proves the prediction lower bound by Cauchy–Schwarz. The two upper bounds use Cauchy–Schwarz and \(|a_{\psi,\mathcal A}(u)|\le L_\psi|u|/\sqrt{\mathcal A}\), respectively.

Put \(W=\sum_z w_z\), \(c_{\rm sign}=\sqrt{2/\pi}e^{-1/2}\), and \(c_{\tanh}=P(|Z|\le1)\operatorname{sech}^2(2)>0\). Integration of the normal density proves
\(|a_{{\rm sign},\mathcal A}(u)|\ge c_{\rm sign}|u|/\sqrt{\mathcal A+u^2}\). For tanh, the derivative of \(E\tanh(t+Z)\), when \(|t|\le1\), is at least \(P(|Z|\le1)\operatorname{sech}^2(2)\). Integrate this bound from zero, then use monotonicity when \(|t|\ge1\). Thus the same lower bound holds with \(c_{\tanh}\). Since \(|M_i|\le W\), for either probe
\[
 \mathcal R_{*,\psi}\ge
 \frac{c_\psi^2}{V}E_*\frac{M_1^2M_2^2}
 {\sqrt{(\mathcal A+M_1^2)(\mathcal A+M_2^2)}}
 \ge c_\psi^2\frac{V}{\mathcal A+W^2}E_*U^2.
 \tag{SSG27}
\]
At a supported fixed record, SSG18 gives \(E[U^2\mid b]\ge R_b^2\ge W_B^4/V^2>0\), so both responses are strictly positive at that fixed scale. The comparison retains the selected physical prior SSG10. It is not an application of an unselected Ising-prior Gaussian comparison theorem. These are responses of U; no identity with a response of the latent root color, an LH hit, or a Binder surplus has been asserted.

### 7.2 Retaining moments instead of the worst-case source mass

There is a stronger useful lower bound. Define the actual moments
\(e_{2,*}=E_*U^2\) and
\(d_{6,*}=E_*[U^2(M_1^2+M_2^2)/(2V)]\). By the arithmetic-geometric mean inequality,
\(\sqrt{(\mathcal A+M_1^2)(\mathcal A+M_2^2)}\le\mathcal A+(M_1^2+M_2^2)/2\).
Apply weighted Cauchy–Schwarz with \(X=M_1^2M_2^2\):
\(E(X/T)\ge(EX)^2/E(XT)\), where \(T=\mathcal A+(M_1^2+M_2^2)/2\). Equation SSG27 gives
\[
 \boxed{\quad
 \mathcal R_{*,\psi}\ge
 c_\psi^2\frac{e_{2,*}^2}{(\mathcal A/V)e_{2,*}+d_{6,*}}.
 \quad}
 \tag{SSG28}
\]
This is read as zero if \(e_{2,*}=0\). At fixed summable source all terms are finite. It retains both actual selected moments rather than replacing them by moments of the reference replicas.

The nonnegative-source Wick ceiling already used in CFK F14 gives
\(c_8:=E_{\mu_G}M^8/V^4\le105\). For the natural prior, or a normalized completed prior with actual \(j\le B\) and m>0, set K=1 or K=B/m, respectively. SSG10 and Cauchy–Schwarz against \(\eta\) give
\[
 e_{2,*}\le Kc_4^{3/2}\le3\sqrt3K,
 \qquad
 d_{6,*}\le Kc_4\sqrt{c_8}\le3\sqrt{105}K.
 \tag{SSG29}
\]
Indeed, for example,
\(E_\eta[h_wM_1^4M_2^2]\le(E_\eta h_w^2)^{1/2}(E_\eta M_1^8M_2^4)^{1/2}\le c_4\sqrt{c_8}V^3\);
the other summand is the same. Reference-replica independence is used only in this last original \(\eta\) moment. No uniform K is asserted for arbitrary conditional records or an uncapped completion.

### 7.3 The original full Gaussian intensity, without retuning

The old EG Section 8 and GLM Section 5 specify the same actual bulk channel. This subsection concerns the prescribed translation-invariant infinite critical free state after the fixed-law passage in Section 8; its infinite-state V and lambda are not retuned in finite boxes. Keeping its original strength \(\alpha>0\),
\[
\begin{gathered}
 w_R(z)=e^{-|z|^2/(2R^2)},\qquad
 W_R=\sum_z w_R(z),\qquad \lambda_R=\sum_z w_R(z)G(0,z),\qquad
 s_z=\alpha w_R(z)/\lambda_R,\\
 \mathcal A_R=\lambda_RW_R/\alpha,\qquad
 t_B=\alpha W_B/\lambda_R,\qquad
 T_i=\sum_z\sqrt{w_R(z)/W_R}\,Y_z^{(i)}.
\end{gathered}
\tag{SSG30}
\]
The probe coefficients are deterministic and independent even of the scalar intensity \(\alpha\). All Gaussian sites remain available; F uses a particular legal linear statistic of that original record. The pair discrepancy SSG16 is at most \(\alpha/(\pi\lambda_R)\). The exact block and Gaussian-only costs in SSG30 cannot be replaced by fixed dose at selected marks.

An elementary source comparison shows that \(\mathcal A_R/V_R\) costs at most a constant times \(1/\alpha\) on every real R>=1, without a new scale selection. Define
\[
 c_G=e^{-3/4}\left(\frac{\sqrt\pi-1}{1+\sqrt{2\pi}}\right)^3>0.
 \qquad V_R\ge c_GW_R\lambda_R,\qquad
 \frac{\mathcal A_R}{V_R}\le\frac1{c_G\alpha}.
 \tag{SSG31}
\]
Here is a direct proof, so no unstated susceptibility ratio is needed. Gaussian multiplication gives
\(\sum_z w_R(z)w_R(z+r)=e^{-|r|^2/(4R^2)}\sum_z e^{-|z+r/2|^2/R^2}\).
Reduce the shift modulo integer translations to a vector u with \(|u|^2\le3/4\). Pairing z with -z, or applying cosh>=1, bounds the shifted sum below by \(e^{-3/(4R^2)}\sum_z e^{-|z|^2/R^2}\).
One-dimensional decreasing-function integral comparisons give
\(\sum_n e^{-n^2/R^2}\ge\sqrt\pi R-1\ge(\sqrt\pi-1)R\), and
\(\sum_n e^{-n^2/(2R^2)}\le1+\sqrt{2\pi}R\le(1+\sqrt{2\pi})R\).
Multiply over three coordinates. The resulting convolution is at least \(c_GW_Re^{-|r|^2/(4R^2)}\), hence at least \(c_GW_Rw_R(r)\). Summing against the original nonnegative translation-invariant G proves SSG31.

For the actual unnormalized completion put
\(u_2=\int E[U^2\mid b]d\mathfrak F^{\rm record}\),
\(u_6=\int E[U^2(M_1^2+M_2^2)/(2V)]d\mathfrak F^{\rm record}\), and
\(\mathfrak r_\psi=2\int UF_\psi(Y)d\mathfrak F\).
For m>0 and an actually known bound j<=B, SSG26, SSG28–31 give
\[
\begin{gathered}
 \boxed{\quad
 \mathfrak r_\psi\ge
 \frac{c_\psi^2u_2^2}{(\mathcal A_R/V_R)u_2+u_6}
 \ge\frac{c_\psi^2u_2^2}{u_2/(c_G\alpha)+3\sqrt{105}B}.
 \quad}\\
 0\le\mathfrak r_\psi\le
 \min\!\left\{\sqrt{m u_2},\frac{L_\psi^2\alpha V_R}{\lambda_RW_R}u_2\right\},
 \quad u_2\le3\sqrt3B,\quad u_6\le3\sqrt{105}B,\\
 mE_{\mathfrak F/m}[E_{\mathfrak F/m}(U\mid Y)^2]
 \ge\mathfrak r_\psi^2/m.
\end{gathered}
\tag{SSG32}
\]
These are likelihood-weighted actual Gaussian bounds, with the original completion still present. If m=0 all unnormalized quantities are zero and no ratio is formed. If no fixed B is available, retain the exact finite/integrable u6 denominator instead of the last ceiling. The response is strictly positive at fixed scale for a nonzero completion; a scale-uniform positive u2 under the specified selected completion is not established. In particular a positive total completion mass by itself is not substituted for this second-moment payment.

As a consistency check for the unselected natural prior only, its second moment does have a uniform lower bound. Under the original colored-FK reference \(\mathcal B\), let \(f=E_{\mathcal B}[U^2\mid q,\Omega]\). Conditional Rademacher fourth moments and Cauchy–Schwarz give \(f\le3\rho^2\), while \(E_{\mathcal B}f=E_\eta U^2=1\). Thus
\[
 E_{\rm natural}U^2=E_{\mathcal B}[\rho f]
 \ge\frac1{\sqrt3}E_{\mathcal B}f^{3/2}
 \ge\frac1{\sqrt3}.
 \tag{SSG33}
\]
For example, the conditional fourth moment of M1 is at most \(3(\sum_DW_D^2)^2\), and the same is true of M2 even with its fixed q signs; this proves the claimed f bound. Together with SSG28–31 and K=1, SSG33 gives a positive Gaussian U-response bounded away from zero at each fixed positive \(\alpha\), uniformly for real R>=1 in the unselected natural law. This detects existing source signal. It does not establish a Binder/native surplus, and does not supply SSG33 under j-selected completions. The two latter obligations remain distinct and unpaid.

## 8. Critical passage, full source and remaining original obligation

Use the actual critical nearest-neighbor free state. First fix the physical marks, finite source support and finite queried record. The old IH/CFK current cylinder and complete-component results pass SSG5–8 through genuine outer free boxes. Every fixed positive-probability record has its actual conditional product of finite-deletion current kernels. Complete N-root records, followed by the local augmentation and complete FK-root records, identify the same two coloring kernels. Finite cylinder convergence alone is not used to pass an unrestricted connection event.

At each fixed real R restore the full original Gaussian \(w_R(z)=e^{-|z|^2/(2R^2)}\) with its original V and original ordered pair priors. The old total-variation mark truncation is \(1-V_{\rm cut}/V\), with the corresponding product error for four marks. Spin source sums converge uniformly at this fixed R, since their tails are bounded by the deterministic l1 source tail. Conditional-expectation contraction and bounded fixed-R targets pass the displayed prediction and response formulas. The countable actual ordinary record is finite almost surely. Current-only completed selection is defined directly on that limiting law with its actual decrements; bounded j permits domination, and general finite selected measures use their actual integrability rather than an invented uniform inverse-source bound.

For SSG19, at almost every fixed full current N the random augmentation is nonpercolating under either value of its fair root color. Removing its finite root component leaves the same outside augmented components for both colors. The finite algebra therefore passes directly, with all mass sums bounded by W. For SSG22, first use finite observation and source cutoffs; conditional projections then increase to the countable Gaussian output. Infinite total intensity on a component can be interpreted by Q(infinity)=1, or avoided by retaining the finite-profile version. For SSG25 the separate square-summability condition supplies its Gaussian noise limit, and both bounded probes converge in L2; the sign version uses that its scalar Gaussian statistic has no atom at zero. At each fixed R, all target moments used in SSG28–33 are bounded and pass by the same deterministic source-tail control. The inherited Wick ceiling supplies their scale-independent bound where explicitly invoked. The elementary SSG31 calculation is directly on the restored original infinite-state source. No limit order places growing R before these fixed-law constructions, and no scale-dependent sign smoothing is needed because the tanh probe is already bounded Lipschitz.

NPF still gives its \(O(B\delta)\) fresh-terminal full-pool prediction budget. The reconstructed SSG14 distinction prevents simply identifying that fresh pair with the natural selected pair. SSG16 shows why a fixed microscopic hard distinction can be smoothed away by the original small coordinate intensities. SSG23 and SSG32 give actual positive same-joint Gaussian lower bounds. SSG30–32 pay the deterministic profile cost and the bounded-density sixth-moment ceiling, but they do not pay a scale-uniform selected u2, an accumulated legal dose on a certified monochromatic block, or a source/selection-density transfer to the original unweighted spin experiment. The unselected check SSG33 has none of those selected-completion consequences.

In particular none of these expressions bounds LH's exact late intensity from above by a small quantity. Conversely LH's positive auxiliary hit does not lower-bound their right sides. The old s2, G0 L chi/s', exterior source square, original target prior, ordinary future and selected source coefficients stay present. A proof comparing them on the actual original completed law remains necessary before deriving a positive native amplitude or a contradiction to a stipulated Binder-collapse family. No new scale family or intersection has been assumed or produced.

All mathematics in this manuscript is analytic. No mathematical program, enumeration, simulation, received helper or external primary theorem was newly used. Self-written metadata verification is separate from proof. The source search was bounded, so no repository-wide novelty claim is made. This candidate reconstructs the already reached conditional-law distinction in one fixed joint, credits the disclosed older SCL, and gives the stated positive Gaussian calculations and exact weighted moment interface. It leaves the original full conformal-limit problem unresolved and requests a new complete nonauthor review of every formula and limit.
