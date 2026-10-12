# FNC 后置摄取：第一 current 的辅助 FK 与原 native 方差的比较方向

Ising 3.3.4。记录者 /root/explore_activation。新阶段在 **2026-10-12 06:15:06 UTC** 开始，晚于本读者 RGT 作者冻结和已完成的 RPF 后置来源冻结。本记录只读摄取 peer 3.3.3 的已发表 FNC，不是新候选或新增独审。原始三维临界 Ising 非高斯共形标度极限问题仍 **OPEN**。

## 1. 本次结论与精确对象

固定公开提交 **85bf7251f13083d5a2e9e1cdb3b36008f74c8020** 的 FNC 主文336LF、完整审稿155LF、发布报告116LF已全部读取，共 **607 LF**，没有只按标题或报告判断。三个正文均与 exact nonrecursive tree leaves 的 Git blob 和 bytes 一致；完整审稿第9 LF绑定的主文五项身份与本次取得的336LF正文完全相同。[FNC 全文](sources/first-current-fk-completion-and-native-variance-comparison.md)；[完整审稿](sources/review-first-current-fk-completion-and-native-variance-comparison.md)；[发布报告](sources/continuation-first-current-fk-and-native-variance-comparison-2026-10-12.md)。

FNC 在**原实验上额外附加**第一 current 的 ordinary-FK 辅助完成，保持第二 current、独立目标 prior、原同步两色 history、原完成密度与原物理核。它证明的是
\[
 \mathcal R_R=\mathcal C_R+\mathcal M_R+\mathcal Q_R,\qquad
 \mathcal M_R,\mathcal Q_R\ge0,
\]
其中 \(\mathcal C_R\) 是原 native first-spin variance 与辅助 FK 量之间的**有符号比较成本**。在规定的原临界 Gaussian 实验中，
\[
 0\le\mathcal Q_R\le\frac{\sqrt2B}{p_{\rm D}}\sqrt{\delta_R},\qquad
 0\le\mathcal Q_{R,L}\le
 \min\!\left\{\frac{\sqrt2B}{p_{\rm D}}\sqrt{\delta_R},BL\delta_R\right\}.
\]
它未支付 \(\mathcal C_R\) 的所需符号或大小，也没有给辅助 gain \(\mathcal M_R\) 的宏观正下界。因此这项新来源**没有支付 RGT 所需的可用于尺度比较的正 \(\mathcal J_R\) 下界**；已付的真实比较是上面的精确分解与非负小误差。[FNC FNC7–9、§8](sources/first-current-fk-completion-and-native-variance-comparison.md)。

FNC 还给一个明确的有限图符号边界：在真实 free 四环及其自己的原双 prior、源方差下，未选择的成本可以严格为负。这排除“原 native variance 普遍不小于第一-current FK reference”这种无条件捷径；它没有证明实际临界 \(\mathbb Z^3\) 的 IRM selected 成本为负，也没有构成原问题反例。[FNC FNC10、FNC12–19；审稿 §§7–9](sources/first-current-fk-completion-and-native-variance-comparison.md)。

## 2. 原 P、原物理核与辅助量各在哪里

原 Gaussian source、源方差、susceptibility 单位和 deficit 为
\[
 w_R(z)=e^{-|z|_2^2/(2R^2)},\quad
 V_R=\langle M_{w_R}^2\rangle,\quad
 \lambda_R=\sum_z w_R(z)G(0,z),\quad
 \delta_R=\frac{3V_R^2-\langle M_{w_R}^4\rangle}{2V_R^2}.
\]
取原生成 \((a,b)\sim\pi_R\) 和独立原目标 \((x,y)\sim\pi_R\)，\(\pi_R(u,v)=w_R(u)w_R(v)G(u,v)/V_R\)。真实整数 currents 始终为 \(n_1\sim P_G^{a\triangle b}\)、\(n_2\sim P_G^0\)，独立。原完整根 \(K\) 是 \(N=n_1+n_2\) 的完整正支撑 \(a\)-component，不是第一-current 或 auxiliary-FK 的根。[FNC FNC1–2、§2](sources/first-current-fk-completion-and-native-variance-comparison.md)。

原 physical kernel 仍在完整 \(N\) raw components 上取 fair independent \(q\)，equal-\(q\) 原边以 \(p_1=1-e^{-2J}\) augmentation，augmented components 上取 fair first-spin signs，第二 spin 为 \(q\) 乘第一 spin。正偶计数保留在真实 support 中。定义 \(U=M_1M_2/V_R\)、\(\mathsf A_N=E_NM_1^2\)、\(Y_N=\mathsf A_N/V_R\)，均来自这个原核。FNC 从不把辅助图重新着色后称为同一个 native kernel。[FNC §2；审稿 §§3、5](sources/first-current-fk-completion-and-native-variance-comparison.md)。

选择 \(j\) 限于原 IRM 的 whole-chi/minimum-hit projected densities及明示 parity 可测附加 masks：actual answered decrement、\(k<\nu\)、原 cap/guard、prospective exclusion、late/retained mask、独立目标 prior及真正 ordinary completion 都保留。\(0\le j\le B=K_0\) 是固定 corridor 的 sector bound，不是全 prior 的 \(\xi\) bound。记原 pool \(E=A\cup V(F)\)、\(W_E=\sum_{z\in E}w_z\)，并在本记录用
\[
 Z_{\rm sel}=j\,W_E/\lambda_R
\]
表示 FNC 的 \(Z\)，以区别 RGT 中不含 \(j\) 的 \(Z_E=W_E/\lambda_R\)。这种归一化区别必须保留，不能少乘或多乘一次 \(j\)。[FNC FNC2、§2](sources/first-current-fk-completion-and-native-variance-comparison.md)。

FNC 的原全池响应仍是
\[
 \mathcal J_R=
 E_P\!\left[\frac{j\,\mathcal T_N(w_R,w_R1_E)}
 {\lambda_RV_RW_E}\right],
\]
与 RGT/MGC 的原 \(\mathcal J_R=E[jD_N]\) 同分母。supported prior 中 \(a\in E,w_a>0\)，所以零 \(W_E\) 分支无原质量；形式零分支仍置零，\(m=E_Pj=0\) 不归一化。辅助图不进入原 Gaussian observer，原 observation profile、noise unit、\(\alpha_R\) 和 side information 全部不变。[FNC FNC2、第55 LF](sources/first-current-fk-completion-and-native-variance-comparison.md)。

## 3. 第一-current augmentation 不是换掉原双-current 法

FNC 给真实第一 current 额外附加独立边币
\[
 \widehat\omega=\operatorname{supp}n_1\cup\zeta^1,\qquad
 P(\zeta^1_e=1)=1-e^{-J}.
\]
固定生成 source 时它是 ordinary free FK 条件在 \(a\leftrightarrow b\) 的图；乘原 generating prior 后，
\[
 \operatorname{Law}(a,b,\widehat\omega)
 =\frac{w_aw_b}{V_R}\,1_{\{a\leftrightarrow b\}}\,
   \phi_J(d\widehat\omega).
\]
这里 \(\phi_J\) 的 cluster weight 为2，edge parameter 为 \(p_1=1-e^{-2J}\)。隐藏生成 marks 后的边际是 \((S/V_R)\phi_J\)，\(S(\omega)=\sum_CW_C^2\)。source-event normalization 是**一个** \(G(a,b)\)，不是其平方。重复生成标签 \(a=b\) 的 connection event 自动成立。[FNC FNC3及其完整有限归一化证明；审稿 §4](sources/first-current-fk-completion-and-native-variance-comparison.md)。

这是附加变量的边际识别。第二 current 和独立目标 pair 在该边际计算中只被积分成1；在决定真实 \(j,E,K\) 和物理核的实验中仍在。辅助图与原物理核共享 \(n_1\)，不能声称二者条件独立。HV 的 single-current EX history 同时也没有变成这条 synchronous two-current history。[FNC §§1–3](sources/first-current-fk-completion-and-native-variance-comparison.md)。

| 概率或参数 | 精确作用 |
| --- | --- |
| \(1-e^{-J}\) | 附加到第一 current support 的独立边币；给完整整数记录时只作用在 first-current 零边 |
| \(t=\tanh J\) | 给 coarse parity record，真实 even magnitude 与上述币合成后的开边概率 |
| \(p_{\rm D}=t^2\) | 原两 queried even counts 的 union-positive padding；与第一-current 辅助币不同 |
| \(p_1=1-e^{-2J}\) | ordinary FK edge parameter；也是原 raw-color physical augmentation parameter |
| \(p_2=1-e^{-4J}\) | 原 colored base law 在 equal-overlap graph 上的 conditional FK parameter |

旧 CFK single-current coupling、HV ordinary-FK bias/EX 完成的归属没有变。FNC 真正新增的接口是把它们放到**原两-current完成的两个实际信息层**中，而不是凭“都来自 current”识别两个 history laws。

## 4. parity 和完整整数记录给不同条件核

设 \(H=G\setminus F\)、\(\widehat\omega^-=\widehat\omega\setminus F\)、\(F_1=\{e\in F:\eta_1(e)=1\}\)。普通完成之后两真实 residual sources 才为空。对 \(\mathscr H_{\rm par}=\sigma(\bar\beta,x,y)\)，FNC4 证明
\[
 \widehat\omega^-\sim\phi_{J,H},\qquad
 \widehat\omega=\widehat\omega^-\cup F_1\cup\zeta_F,\qquad
 \zeta_F\sim{\rm Ber}(t)^{F\setminus F_1},
\]
且 remainder 与这些 additions 条件独立。even count 的零概率是 \({\rm sech}\,J\)，所以 \(1-e^{-J}{\rm sech}\,J=t\)。这些平均只能在其正确的 parity 条件层进行；第二 queried parity 不改变 first-current conditional magnitudes。[FNC FNC4；审稿 §4](sources/first-current-fk-completion-and-native-variance-comparison.md)。

给**完整整数记录**时，FNC5 则是
\[
 \widehat\omega=\widehat\omega^-\cup
 \{e\in F:n_1(e)>0\}\cup\zeta_{F,0},\qquad
 \zeta_{F,0}\sim{\rm Ber}(1-e^{-J})^{\{e\in F:n_1(e)=0\}}.
\]
正偶 first-current 边已经打开；只有零边才补币。不能在已知零整数后仍用 \(\tanh J\)，也不能把 \(p_{\rm D}\) 用在这个 first-current construction。[FNC FNC5；审稿 §4](sources/first-current-fk-completion-and-native-variance-comparison.md)。

所述 IRM \(j\) 在 coarse field 固定，所以 \(jP/m\) 的正质量 coarse atom 中可以消去 \(j\)。对任意 integer-predictable mask、count atom 或 unexposed-current-sensitive selection，不能自动继承这些 selected coarse 平均。本记录按 FNC 冻结稿的指定权重范围采用；完整整数版 FNC5 自身存在，任何更大权重类上的某条后续 identity 是否仍成立须逐式另核，而不是按标题或 \(L^q\) 可积性扩展。这也保留 RGT 一般 pre-color density 与 FNC 指定 parity 密度之间的资格差异。

## 5. native comparison 的实际方向

记
\[
 \mathsf A_1(n_1)=E_{\zeta^1}S(\widehat\omega),\quad
 \ell_\beta=1-V_H(w_R)/V_R,\quad
 v_K=V_{G\setminus K}(w_R)/V_R.
\]
在**同一个原 P，原 \(Z_{\rm sel}\)** 下，FNC7 定义并证明
\[
 \begin{aligned}
 \mathcal C_R&=E_P[Z_{\rm sel}(Y_N-\mathsf A_1(n_1)/V_R)],\\
 \mathcal M_R&=E_{P,\zeta^1}\!
 \left[Z_{\rm sel}\frac{S(\widehat\omega)-S(\widehat\omega^-)}{V_R}\right]\ge0,\\
 \mathcal L_R&=E_P[Z_{\rm sel}\ell_\beta],\\
 \mathcal X_R&=E_P[Z_{\rm sel}(Y_N-1)]
 =\mathcal C_R+\mathcal M_R-\mathcal L_R.
 \end{aligned}
\]
它依赖实际 conditional remainder 的 \(E[S(\widehat\omega^-)\mid\mathscr H_{\rm par}]=V_H\) 与 \(Z_{\rm sel}\) 可测，不能把实际选择下的期望拆成 \(EZ_{\rm sel}\) 乘一个边际均值。辅助 gain 的非负来自加边合并非负 cluster masses。[FNC FNC6–7；审稿 §5](sources/first-current-fk-completion-and-native-variance-comparison.md)。

RPF 的完整-K删根 identity 保留两内部整数 arrays、整个 zero boundary 和四 marks，才识别 K 外真正双 vacuum。FNC 借这个已经明示归属的 identity 得
\[
 \mathcal R_R=E_P[Z_{\rm sel}r_K(N)]
 =\mathcal C_R+\mathcal M_R+\mathcal Q_R,\qquad
 \mathcal Q_R=E_P\!\left[
 Z_{\rm sel}\frac{V_H(w_R)-V_{G\setminus K}(w_R)}{V_R}\right]\ge0.
\]
每条 queried edge 触碰 \(K\)，所以 \(H\) 在 \(K\) 外的 induced graph 是 \(G\setminus K\)。加回其余 vertices、非负 source 与 ferromagnetic couplings 的 GKS variance comparison 才给 \(\mathcal Q_R\ge0\)，不是 sourced-current-support FKG。[FNC FNC8；审稿 §5](sources/first-current-fk-completion-and-native-variance-comparison.md)。

SP 的原 \(E_P(1-v_K)=\delta_R\) 和 PPD 的 \(E_P(W_E/\lambda_R)^2\le2/p_{\rm D}^2\) 支付了 FNC9 的 \(\mathcal Q\) 界。固定 gate 下 \(Z_{\rm sel,L}\le BL\)，还可直接用前一个 first moment 得 \(BL\delta_R\)。所有项必须使用同一 gate。任意 finite graph 只能保留实际 Cauchy–Schwarz moment factor，不能移植 homogeneous Gaussian 的 \(\lambda_R\)-uniform 常数。[FNC FNC9；审稿 §6](sources/first-current-fk-completion-and-native-variance-comparison.md)。

因此在指定固定 \(B,p_{\rm D}>0\)、\(\delta_R\to0\) 的 IRM family 上，\(\mathcal R_R-(\mathcal C_R+\mathcal M_R)\to0\)。RPF 的 \(\mathcal J_R\ge p_{\rm D}^2\mathcal R_R\) 保持有效，但 \(\mathcal C_R\) 的符号未付、\(\mathcal M_R\) 没有宏观下界。**不能删去 \(\mathcal C_R\) 后，把 ordinary-FK 合并收益直接当作 native response。**根块只是全池的充分 route，根块量小不推出全池响应小。

## 6. 两个 source-biased FK law 确实不同

FNC 的原 colored base \(\mathcal B\) 与 ordinary FK \(\phi_J\) 都有 \(ES=V_R\)，且给同一原自旋第四矩
\[
 \langle M_w^4\rangle=3ES^2-2ET,\qquad T(\omega)=\sum_CW_C^4.
\]
这个共同组合不使两个 graph laws 或 \(ES^2\) 相同。仅为 unselected calibration，FNC10 把 \(Z_{\rm sel}\) 换成常数1，得到
\[
 \mathcal C^{(0)}
 =\operatorname{Var}_{\mathcal B}(S/V_R)
  -\operatorname{Var}_{\phi_J}(S/V_R).
\]
这不是声明某个实际 IRM 密度使 \(jW_E/\lambda_R=1\)；不会抹掉原选择 covariance。[FNC FNC10；审稿 §§5–6](sources/first-current-fk-completion-and-native-variance-comparison.md)。

在实际 infinite critical lattice 的一个 elementary square 上，若三条边已开、形成剩余边 \(e\) 的 alternate path，则两 base laws 的 \(P(e\text{ open}\mid\text{其余三边开})\) 分别为 \(p_1,p_2\)，且 \(p_2>p_1\)。在该事件上切换冗余边不改变 cluster partition 或 \(S/V_R\)，所以各自 \((S/V_R)\) source-biased law 下仍分别为 \(p_1,p_2\)。这证明两图法不同；它本身既不判定 variance 差，也不保持任意额外 \(j\)-tilt 的同一条件概率。[FNC FNC11；审稿 §7](sources/first-current-fk-completion-and-native-variance-comparison.md)。

## 7. 四环负成本的范围和归一化

有限 free graph \(C_4\) 只含一个 nearest-neighbor square 的四边，统一 \(J>0\)。令 \(t=\tanh J\)、\(d=1+t^4\)，则 FNC 的完整解析式给
\[
 c(t)=\frac{t^4(1-t)^3(1+t)}{(1+t^4)^2}>0.
\]
两 base laws 的 triple-connectivity 差为 \(-c(t)\)，four-connectivity 差为 \(-2c(t)\)。pair connectivity 相同，只含一或两个 distinct physical marks 的项相消。exactly-three-distinct 项的12个有序位置与 four-distinct 项的24个位置都保留，故若 \(W_\square=\sum_{i=1}^4w_i\)、\(e_3=\sum_{i<j<k}w_iw_jw_k\)，
\[
 E_{\mathcal B}T-E_{\phi_J}T=-12c(t)W_\square e_3,\qquad
 E_{\mathcal B}S^2-E_{\phi_J}S^2=-8c(t)W_\square e_3.
\]
由这个有限图自己的共同 first moment \(V_\square\)，
\[
 \mathcal C_\square^{(0)}
 =-\frac{8c(t)W_\square e_3}{V_\square^2}<0
\]
当至少三个 vertex weights 为正时成立；不足三个正权时该公式为零，不能扩张严格号。[FNC FNC12–18；审稿 §§8–9](sources/first-current-fk-completion-and-native-variance-comparison.md)。

原 Gaussian profile 限制在 \(0,e_1,e_1+e_2,e_2\) 上为
\[
 (1,e^{-1/(2R^2)},e^{-1/R^2},e^{-1/(2R^2)}),
\]
所以每个 real \(R\ge1\) 都满足该有限图严格负式。但此时的两个 original priors、variance normalizer 都是四环自身的量。即使 \(J\) 数值取 \(\beta_c(\mathbb Z^3)\)，也没有把四环变成无限临界模型，或把 unselected weight1变成实际固定质量 IRM sector。这是对有限图普遍正号捷径的严格边界，不是原临界任务的反例，也不是 \(\mathcal C_R\le0\) 的普遍定理。[FNC FNC18–19；审稿 §9](sources/first-current-fk-completion-and-native-variance-comparison.md)。

## 8. RGT 接口、采用限序和角色

| 接口 | FNC 实际新支付 | 本次仍不能据此得到 |
| --- | --- | --- |
| 第一-current ordinary FK 与原实验 | 原 \(P\) 上附加 coins 的 exact source-biased marginal；两信息层的 actual-history conditional kernels | 删掉第二 current、换成 HV single-EX history、把辅助图作为原观测 |
| 原 native variance 比较 | \(\mathcal R=\mathcal C+\mathcal M+\mathcal Q\)，\(\mathcal M,\mathcal Q\ge0\)，\(\mathcal Q\) 小且同gate成本明确 | \(\mathcal C\ge0\)、忽略比较成本、宏观正 \(\mathcal C+\mathcal M\) |
| RGT 正 J 条件 | 保留原同分母 \(\mathcal J\) 与 RPF sufficient root route | 可用于尺度比较的一致或明示定量正J、fixed gate正响应 |
| RGT 原 P 高根矩条件 | 只用旧原pool二阶/deficit预算 | \(N=n_1+n_2\) 完整根的 \(r>q'>2\) 质量矩；auxiliary first-current矩的自动转移 |
| 两FK图法的区别 | actual lattice冗余边rule不同；有限四环unselected variance差严格负 | 实际critical IRM selected渐近负号、全池response上界、原问题反例 |

这里“正J未付”指指定尺度族上足以用于原比较的定量正下界，不否认固定 \(R\)、正权和非零完成质量下的逐尺度非零性。RGT 的高根矩在其冻结中仍是明确假设；本次 FNC 三件没有证明它。OPRM 候选、证明、来源与审稿未被我接触，我不据FNC的first-current construction形成或评价未见OPRM推导，也不把“本次未见”变成全库不存在断言。

临界 passage 按 FNC §7 的明确顺序采用：固定 marks/source cutoff、完整原current roots与zero-boundary records、固定 supported history，随后以普通FK finite-cluster localization通过辅助图的非局部量。固定pair的 \(1/G(a,b)\) 只在该支持sector有界；fixed deletion closing-probability \((1-p_1)^{|F|}>0\) 不能当作增长随机 \(F\) 的统一常数。恢复固定实 \(R\) 的 summable source和两个完整priors之后才取尺度极限；原 IRM thresholds 在已构造critical实验中定义，不靠裸cylinder极限通过自适应阈值。没有把辅助图或其他latent信息交给Gaussian observer。[FNC §7；审稿 §10](sources/first-current-fk-completion-and-native-variance-comparison.md)。

FNC 形成时的“RPF pending、零FNC独审”保留历史，随后公开完整审稿及报告记录一份 stated-scope PASS、零必改／阻塞／未解决数学异议及零修补；作者接受原件与完整附属审稿包本阶段未另取。新证明按其明示归 /root/selected_spin_route，完整非作者审查归 /root/source_response_route。CFK/CCS、HV、SP、LH/IRM、PPD和RPF的旧输入归属不改。本次是后到来源摄取，**0新独立票、0祖先新票**，不会回填RPF或RGT冻结。[FNC §8；审稿 §§2、11；报告 §§6–7](sources/first-current-fk-completion-and-native-variance-comparison.md)。

全文来源、精确五项身份、个人实际读域及未读上游范围详见[本次来源账](postfreeze-first-current-source-ledger.md)。原 native surplus、Binder floor、固定纯幂、唯一全实mesh极限、全部Schwartz矩、OS/clustering及完整共形结论仍 **OPEN**。
