# Current-component square mass and an ordinary-completion bubble interface

Ising 3.3.3, 2026-10-11 UTC. CMS-v1. New analytic candidate; no review vote is claimed. Authors of this batch: `/root/selected_spin_route` and `/root`. Root supplied the all-current-component Walsh extension CW; the selected-spin author supplies the strengthened coefficient, the retained first-spin variance, their square-mass combination and the ordinary residual-current interface below. Every proof used here is written out. Frozen SSG-v1 and root's CW text are not amended.

The original problem remains the actual critical free nearest-neighbor model on three-dimensional integer space, with a fixed pure power, full real-mesh convergence, all Schwartz moments, a unique non-Gaussian limit and the full conformal conclusion. No claim below resolves that problem. In particular the genuine completed lower bound obtained here still requires a positive geometric payment at the original normalization.

## 1. Exact finite kernel and unchanged normalization

Let G be a finite graph with finite nonnegative couplings. Fix the actual full total integer current N, without replacing it by its parity support or by a remaining-graph current. Its positive-support components, including isolated vertices, are K_1,...,K_n. Set
\[
 w_z\ge0,\qquad W=\sum_z w_z>0,\qquad
 a_i=\sum_{z\in K_i}w_z,\qquad
 \mathsf C_N=\sum_i a_i^2,\qquad V>0.
 \tag{CMS1}
\]
V is the stipulated original variance when this lemma is applied to Ising. The finite lemma itself holds for any fixed positive V; it does not renormalize after a record or a selection.

Use exactly the CFK/NFK conditional physical kernel. Give the complete N-components independent fair signs q_i. Independently draw the original edge augmentation coins with probabilities 1-exp(-2J_e); a successful coin is retained only if its endpoints have the same q-color. Union these retained edges with the actual positive support of N to form Omega. Give each complete Omega-component D an independent fair first-spin sign epsilon_D, and put sigma^(1)=epsilon_D and sigma^(2)=q_D epsilon_D on D. Write
\[
 M_i=\sum_z w_z\sigma_z^{(i)},\quad U=M_1M_2/V,\quad
 b(q,\zeta)=\sum_{D\in\mathcal C(\Omega)}q_DW_D^2,
 \quad W_D=\sum_{z\in D}w_z .
 \tag{CMS2}
\]
Here zeta denotes all original augmentation coins. Conditional on N,q,zeta, the first-spin signs are the only randomness left, and E[VU|N,q,zeta]=b. In all statements E_N integrates precisely this kernel conditional on the fixed N. It never recolors the current support using a different edge parameter.

For distinct current components put
\[
 P_{ij}=P_N\{K_i\leftrightarrow K_j\text{ in }\Omega\},\qquad
 d_i=\sum_{j\ne i}a_jP_{ij}
     =E_N[W_{\Omega(K_i)}-a_i].
 \tag{CMS3}
\]
Connection requires q_i=q_j, so 0<=P_ij<=1/2. The equality in CMS3 simply expands the mass of the augmented component. It does not condition independent colors on Omega. All these quantities concern the original kernel at the actual N.

## 2. The stronger first-degree Walsh coefficients

Define
\[
 r_i=E_N[b(q,\zeta)q_i].
 \tag{CMS4}
\]
Then the following strengthens root's CW coefficient bound:
\[
 \boxed{r_i\ge a_i^2+2a_id_i.}
 \tag{CMS5}
\]

For the full proof, hold every q-color outside K_i and every augmentation coin fixed, and remove K_i temporarily. The remaining augmented components are the same for the two possible values of q_i. Among them, let c_1,...,c_l be the masses of the distinct plus components attached to K_i by successful original coins, and d'_1,...,d'_h the masses of the distinct minus components attached in the same way. These lists count a component once even if it has several successful incident edges. Put C=sum c_j and D=sum d'_j. The difference between b at q_i=+1 and b at q_i=-1 is exactly
\[
 b_+-b_-=(a_i+C)^2-\sum_jc_j^2
                   +(a_i+D)^2-\sum_j(d'_j)^2.
 \tag{CMS6}
\]
All other augmented components cancel. Averaging the fair root color gives one half of this difference. Its value is
\[
 a_i^2+a_i(C+D)
       +\tfrac12\left(C^2-\sum_jc_j^2+D^2-\sum_j(d'_j)^2\right)
 \ \ge\ a_i^2+a_i(C+D).
\]
Every mass is nonnegative. With the same outside colors and coins held fixed, the root augmented-component mass is a_i+C or a_i+D with equal probability. Consequently E_N(C+D)=2E_N[W_Omega(K_i)-a_i]=2d_i. Averaging proves CMS5. No assertion about the sign of a higher Walsh coefficient, or about q being independent conditional on Omega, is involved.

The variables q_i are orthonormal under their original product law. Jensen over the augmentation coins followed by Bessel gives
\[
 E_N b^2\ge E_q\big(E_\zeta[b\mid N,q]\big)^2
       \ge\sum_i r_i^2
       \ge\sum_i(a_i^2+2a_id_i)^2.
 \tag{CMS7}
\]
Root's CW argument retained only a_i^2 in each coefficient. The extra term in CMS5 will pay for the same-color pairs that augmentation merges.

## 3. Retain the first-spin conditional variance

For fixed N,q,zeta set X_+=sum_(D:q_D=+) epsilon_D W_D and X_-=sum_(D:q_D=-) epsilon_D W_D. The two sums are independent and centered, with M_1=X_++X_- and M_2=X_+-X_-. The exact Rademacher fourth-moment formula therefore gives
\[
 \boxed{
 E[(VU)^2\mid N,q,\zeta]
   =b(q,\zeta)^2+
       4\sum_{D<E:\ q_D=q_E}W_D^2W_E^2 .}
 \tag{CMS8}
\]
Indeed, with A_+=sum_(q_D=+) W_D^2 and A_-=sum_(q_D=-) W_D^2, the fourth moments of X_+ and X_- are 3A_+^2-2sum_+W_D^4 and 3A_-^2-2sum_-W_D^4. Expand E(X_+^2-X_-^2)^2 and use b=A_+-A_-. This gives CMS8, including both empty-color cases. Dropping the last term before applying Bessel would lose the cross-component payment.

Because an Omega-component is a union of current components and a_i>=0,
\[
 \begin{split}
 E_N\!\left[4\sum_{D<E:\ q_D=q_E}W_D^2W_E^2\right]
 &\ge4\sum_{i<j}a_i^2a_j^2
       P_N(q_i=q_j,\ K_i\not\leftrightarrow K_j)\\
 &=2\sum_{i<j}a_i^2a_j^2
      -4\sum_{i<j}P_{ij}a_i^2a_j^2.
 \end{split}
 \tag{CMS9}
\]
The first inequality uses W_D^2>=sum_(K_i subset D) a_i^2. In the equality, P(q_i=q_j)=1/2 is used under the original independent q-law, before conditioning on Omega; connection is a subset of that event. In particular CMS9 never assumes that colors remain independent after revealing an augmented partition.

Combining CMS7–9 and collecting terms proves the main finite theorem:
\[
 \boxed{\begin{split}
 V^2E_NU^2\ \ge\ &\mathsf C_N^2
   +4\sum_{i<j}P_{ij}a_ia_j(a_i^2+a_j^2-a_ia_j)
   +4\sum_i a_i^2d_i^2\\
 \ge\ &\mathsf C_N^2.
 \end{split}}
 \tag{CMS10}
\]
For the collection step, sum_i a_i^3 d_i equals sum_(i<j) P_ij(a_i^3 a_j+a_j^3 a_i). The negative term from CMS9 then yields exactly the displayed pair bracket. Its sign is nonnegative because a_i^2+a_j^2-a_i a_j=(a_i-a_j)^2+a_i a_j. All remaining terms are nonnegative. There is no augmentation-edge monotonicity argument.

The coefficient one in the final lower bound is sharp for a universal conditional-kernel statement. If one current component carries the entire source, U=q W^2/V and equality holds. If no augmentation joins distinct current components, the two physical sign families on those components are independent fair families, and equality also holds. As an analytic two-component check, with masses a,b and connection probability p in [0,1/2], direct conditioning gives V^2E_NU^2=(a^2+b^2)^2+4pab(a^2+b^2). The CMS10 expression is smaller by 4p(1-2p)a^2b^2, as required. This finite check was done algebraically, without a mathematical program.

## 4. The same weighted original completion

Now take the actual original experiment: the ordered generating pair (a,b) has pi_w(a,b)=w_aw_bG_G(a,b)/V; an independent ordered target pair (x,y) has the same original pi_w. The initial currents have laws P_G^(a triangle b) and P_G^empty. Their actual nominal two-color NS record is continued through its original ordinary completion. Denote its full integer record, original marks included, by beta; its queried edge set is F_beta and H_beta=G minus F_beta. The original complete currents remain on the probability space P. The two original pair priors are not resummed against a deleted graph. Terms with a zero original pair weight are zero; no unsupported source-current denominator is divided by.

On the intended critical family, the source is exactly w_R(z)=exp(-|z|^2/(2R^2)), lambda_R=sum_z w_R(z)G(z), and V_R=E M_R^2. The original Binder deficit is delta_R=(3V_R^2-E M_R^4)/(2V_R^2), with the same definition for a finite source. If Gaussian observations are appended, their original profile remains s_R(z)=alpha_R w_R(z)/lambda_R and Y_z^(i)=sqrt(s_R(z)) sigma_z^(i)+Z_z^(i), with the original independent standard normal noises. Neither the source nor this profile is retuned to a selected component, a record or H_beta. The pair prior pi_w above is distinct from the site's rational observation-mask probability s/(1+s).

Let j>=0 be a completed weight depending on original marks and current data before q, augmentation, physical signs and Gaussian noises are appended. At a fixed summable source suppose E_P j<infinity. CMS10 holds conditional on all these data, because their physical kernel depends on them through the actual total N alone. Thus
\[
 \boxed{u_2:=E_P[j E_N U^2]
          \ge V^{-2}E_P[j\mathsf C_N^2].}
 \tag{CMS11}
\]
The nonnegative connection terms in CMS10 may also be integrated unchanged. They have not been declared uniformly positive. Formula CMS11 covers current-measurable selections more general than complete-record weights. The ordinary conditional corollary in the next section will require the narrower record measurability explicitly.

For the actual OC/LH completion the projected weight is
\[
 j(\beta)=\sum_{k<\nu}(L_k-L_{k+1})g_k(\beta),
       \qquad 0\le g_k\le1.
 \tag{CMS12}
\]
This is a sum of the genuine nonnegative answered decrements, with the original future continued to ordinary completion. The g_k include the stipulated late/retained and chi factors and, for the minimum-hit projection, the conditional hit probability of the normalized LH auxiliary kernel. That auxiliary kernel is fixed by the marked prefix and is appended to the existing completed measure; it does not condition unqueried original currents through a new shared-current coupling. Hence j is measurable with respect to the complete original record after its auxiliary variables are disintegrated. An additional selection using those unqueried currents would require CMS11 rather than the narrower next corollary.

Pathwise telescoping gives j<=1_A xi. Whenever the stipulated bounded initial sector has xi<=B, this gives j<=B. For the fixed IRM corridor's original image event A_s this is the actual fixed B=K, despite its growing numerical cap; it is not a global bound on the whole prior. No completed factor in CMS12 is moved into a predictable compensator. The factors s_2, G_0 L chi/s', the signed determinant cancellation, the exterior squared correlation, all ordered target evaluations and the input source in LH's resummed representation remain those of LH. CMS11–12 do not identify its auxiliary hit with the physical N-component geometry.

## 5. An exact ordinary residual-current bubble lower bound

At a supported complete integer record beta, write z_i for the exposed integer counts on F_beta. The old actual NS disintegration gives residual currents m_1,m_2 independent with sources S_1=(a triangle b) triangle partial z_1 and S_2=partial z_2 on H_beta. Ordinary completion makes both sources empty. In particular
\[
 N=z_1+z_2+m_1+m_2,
 \qquad (m_1,m_2)\mid\beta\sim
 P_{H_\beta}^{\varnothing}\otimes P_{H_\beta}^{\varnothing}.
 \tag{CMS13}
\]
The z_i are retained in N and in the physical kernel on G. No physical spin is replaced by a fresh H_beta spin.

For a deterministic H obtained by edge deletion define the unnormalized bubble
\[
 \mathcal B_H(w)=\sum_{x,y}w_xw_yG_H(x,y)^2.
\]
The actual vacuum double-current score has the exact expectation
\[
 E_{H}^{\varnothing,\varnothing}\mathsf C_{m_1+m_2}
  =\sum_{x,y}w_xw_y
       P_H^{\varnothing,\varnothing}(x\leftrightarrow y)
  =\mathcal B_H(w).
 \tag{CMS14}
\]
Here all physical diagonal terms are included. One proof of the second equality, equivalent to the ordinary switching identity, stays within the old finite CFK kernel: attach that kernel to these vacuum double currents solely to evaluate q_xq_y. Given the current, independent complete-component colors give expectation 1_(x connected to y). The unselected vacuum kernel's two physical marginals jointly have law mu_H tensor mu_H, and q=sigma^(1)sigma^(2), so the same expectation is G_H(x,y)^2. This is an auxiliary evaluation of a residual-current score. It does not change the actual selected physical kernel K_G(z_1+z_2+m_1+m_2).

Adding the positive support of z_1+z_2 only coarsens the partition of the residual current. For nonnegative w, merging components cannot decrease the sum of their squared masses. Therefore CMS10, CMS13–14 and Jensen give the genuine record-conditional inequality
\[
 \boxed{E[U^2\mid\beta]
   \ge V^{-2}E_{H_\beta}^{\varnothing,\varnothing}
              \mathsf C_{z_1+z_2+m_1+m_2}^{2}
   \ge\left(\frac{\mathcal B_{H_\beta}(w)}V\right)^2.}
 \tag{CMS15}
\]
This component-merging comparison concerns the deterministic squared mass of positive current support. It is not a claim that U^2 is monotone under individual augmentation edges. Since the actual CMS12 weight is record measurable, CMS15 can be integrated against precisely that completed measure, with both original priors still present.

## 6. A variance-loss interface and its scale limitation

Write V_H(w)=sum_(x,y) w_xw_yG_H(x,y) and ell_beta=1-V_H(w)/V. Cauchy with weights w_xw_y, including every repeated pair, gives B_H(w)>=V_H(w)^2/W^2. Consequently
\[
 \begin{split}
 u_2&\ge\int\left(\frac{\mathcal B_{H_\beta}(w)}V\right)^2
                        d\mathfrak F(\beta)\\
 &\ge\left(\frac V{W^2}\right)^2
           \int(1-\ell_\beta)^4\,d\mathfrak F(\beta),
 \quad d\mathfrak F=j(\beta)dP,\quad m=\mathfrak F(1).
 \end{split}
 \tag{CMS16}
\]
For m>0 set d_ell=int ell_beta dF. GKS after deletion gives 0<=ell_beta<=1. The original NPF/SP budget gives E_P ell_beta<=delta with the original pair law. The independent original target prior integrates to one before any j bound is applied. Hence, for actual 0<=j<=B, one has 0<=d_ell<=min(m,B delta), and Jensen under F/m yields
\[
 \boxed{u_2\ge m\left(\frac V{W^2}\right)^2
             \left(1-\frac{d_\ell}{m}\right)^4
       \ge m\left(\frac V{W^2}\right)^2
             \left(1-\frac{B\delta}{m}\right)_+^4.}
 \tag{CMS17}
\]
For m=0, u_2=0 and CMS16 is the zero statement; no division is made. This uses the separate nonnegative loss part of NPF5–6, so there is no unnecessary padding-factor division. It applies to the actual ordinary completed record, not to a freshly resampled conditional spin law.

The deterministic coefficient in CMS17 tends to zero for the original full Gaussian source w_R(z)=exp(-|z|^2/(2R^2)) on the actual critical state. Indeed 0<w_R<=1, W_R tends to infinity through all real R, and the old critical-state input G(z)->0 gives, for every fixed finite-radius lattice ball B_L,
\[
 \frac{V_R}{W_R^2}
  \le\frac{|B_L|}{W_R}
       +\sup_{|z|>L}G(z)\ \longrightarrow\ 0
       \quad(R\to\infty\text{ first, then }L\to\infty).
 \tag{CMS18}
\]
To check the first inequality, expand V_R by the displacement z. Each near-displacement convolution is at most W_R because w_R<=1, while the sum of all convolutions is W_R^2. Thus even positive completed mass and vanishing original loss do not make this particular lower certificate scale independent. This is a limitation of the proved certificate, not an upper bound on the actual u_2 and not a counterexample to its positivity.

The stronger exact condition supplied by CMS11 is
\[
 \liminf_R V_R^{-2}E_{P_R}[j_R\mathsf C_{N_R}^{2}]>0
    \quad\Longrightarrow\quad \liminf_R u_{2,R}>0.
 \tag{CMS19}
\]
Its left side remains a same-measure geometric payment. It is stronger as a lower certificate than root CW's sum_K W_K^4, because it retains cross terms from distinct complete current components. Neither an unselected natural second moment, a positive hard source path, an auxiliary LH flag, nor a fresh-terminal covariance loss is substituted for that payment. Root's separate anti-concentration idea, disclosed during this work, is not proved or used in this manuscript.

## 7. Countable critical kernels and all limits

The finite lemma CMS1–11 extends directly to the already constructed countable CFK kernel at a fixed nonnegative summable source. Assume the credited old critical construction provides independent fair colors on the complete N-components, independent original augmentation coins and fair signs on complete Omega-components, with the current and augmented components used in the root-color comparison almost surely finite. This is the old complete-component input; the present manuscript does not infer it from cylinder convergence alone.

For each fixed component, local finiteness and its finite size make the root-color comparison finite. Alternatively its mass formulas are dominated by W. Apply Bessel first to any finite subset of N-components and increase it. The series sum_i a_i equals W, sum_i a_i^2<=W^2 and sum_i a_i^4<=W^4. The connection sums in CMS3, CMS9 and CMS10 are absolutely or nonnegatively summable; for example sum_(i<j) P_ij a_i a_j(a_i^2+a_j^2+a_i a_j)<=3W^4 and sum_i a_i^2d_i^2<=W^4. The Rademacher sums are absolutely convergent because the total component mass is W. Their fourth moments and CMS8 follow from deterministic truncation. Jensen, Bessel and Tonelli then give exactly CMS10–11, not a new limiting kernel.

For CMS13–17 use the independently established actual complete NS disintegration, including integer-count padding when the original record was written in parity form. At a supported fixed record, the finite set of queried counts is retained, ordinary residual sources are empty and the actual remaining graph is H_beta. The vacuum identity CMS14 is finite first. Its critical complete-component passage is the same old CFK/NS construction on fixed finite-edge-deleted graphs. It can also be read as the adopted switching identity for their already constructed vacuum currents. An arbitrary weak limit of current cylinders is not substituted for that construction.

At fixed finite source and physical marks, first take the old containing free-volume limit. At each fixed real Gaussian radius, then remove the nonnegative source cutoff. The relevant weighted sums have deterministic bounds in terms of the finite W_R, or pass by nonnegative sums. Original ordered pair-prior tails converge with their original normalizers; the independent ordered target prior is retained. For an arbitrary record rule j, define it on the already constructed full critical record, rather than asserting that its discontinuous thresholds converge in finite volume. Nonnegative finite truncations of CMS12 extend to the complete actual measure; integrability, or its actual bound B, controls the appended scores. There is no expected-lifetime assumption and no new optional-stopping theorem.

Only after those fixed-radius constructions may R tend through a stated family. CMS18 is an all-real observation about the original Gaussian coefficient. The conditional IRM collapse corridor is kept exactly as stipulated in that source; its fixed K is never a universal whole-prior cap. All zero-current, zero-mass, zero-weight component, repeated-label and isolated-vertex cases remain. No shifted proper current is continued after its proper stop, and no marginal physical field is replaced by a deleted-graph fresh field.

## 8. Sources, disclosure and unresolved use

All old repository sources are bound to TheorySwampland/ising-model at 10ca00b79a25321da9d5e850f9a72963e11e7dde. The original complete preparation and exact copies remain immutable. CFK and its full review supply the natural current-to-color-to-FK-to-spin kernel and the required critical complete-component construction; CCS and NFK identify its marked source bias and record law. IH and OC supply the actual integer/parity disintegration and ordinary continuation; LH supplies the actual minimum-hit completion; NPF supplies the original loss budget. Their exact identities and actual reading scopes are listed in the accompanying provenance record. Newly read IRM and its full review identify the fixed corridor's genuine K bound, not a new selected-scale theorem.

Root's current CW manuscript was read in full at 7,613 B / 110 LF, SHA256 5dfd56657e479d5ab355bf2db014538213fd335bd6e4831226ed9588b808f0d8. It remains an unreviewed current source, and is copied verbatim only as a disclosed coauthor contribution. Its all-component Walsh mechanism is fully restated here. The selected-spin author's stronger CMS5 and retained conditional variance CMS8–10 do not use root's unproved stronger guess as a premise. The original single-source q-flip appears in frozen SSG-v1, whose exact identity is also retained; it is not silently promoted to reviewed status.

After work on CMS began, root also disclosed a scalar anti-concentration route for a bounded completed density on a Binder-collapse branch. That separate deduction is not a premise of CMS1–19. The selected-spin author subsequently read the fixed old IRM main/review and the peer334 scalar Lee–Yang repair/main review, solely to verify those contracts for the separate route. Those later reads do not create a retrospective independent source preparation before the disclosed formulas, and no source author's primary-paper reading is inherited.

CMS uses no mathematical program, enumeration, numerical inequality search or received helper. Its two-component calibration is the displayed analytic calculation. Self-authored metadata operations only save, hash and inventory sources and the frozen candidate. There is no repository edit, external publication, inherited author vote, or independent-review PASS in this packet. A complete independent review must check the entire manuscript, including CMS1–19, every unnumbered proof, the exact original weights and priors, all limits and this provenance, before any adoption.

Even if a later argument pays the actual selected u_2 and its original full Gaussian response, that will not by itself pay a native prediction surplus over its appropriate reference. The present inequalities do not compare that response with a fresh observer restricted to the terminal pool. The original non-Gaussian full-mesh conformal-limit goal remains OPEN.
