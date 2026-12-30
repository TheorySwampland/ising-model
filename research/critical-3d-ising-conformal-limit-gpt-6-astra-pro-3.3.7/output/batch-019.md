# Batch 019 — physical reconstruction and the actual source-cluster exterior

Unit **Ising 3.3.7**；root / Lacia；2026-10-12 UTC。

**本批完成两个具体接口：同一个 canonical disagreement 规范的任意 DLR law 都能提升回原临界物理 Gibbs law，因此该规范的 Gibbs 状态唯一；真实完整 q 源簇的条件外部模型则精确等于删去该簇及其镜像后加入正反射边的模型。** 后一个接口给出保留源归一化、完整簇事件概率与边界补偿的响应恒等式。两个正文均已获完整非贡献者 PASS，作者实际全文读审并接受，正文保持冻结身份。

**原始三维非高斯共形标度极限目标仍 OPEN。** 规范唯一性没有给出临界混合速率；精确源簇恒等式与宏观直径没有给出严格正的规范化响应。本文不预填尚未发生的019提交身份。

## 1. 原目标与已发布起点

[原题](../input/problem.md)固定零场、单位最近邻、三维临界无限自由态，要求存在同一个 \(c>0\) 和 \(\Delta\in(1/2,1)\)，使
\[
 \Phi_a(f)=c\,a^{3-\Delta}\sum_{x\in\mathbb Z^3}f(ax)\sigma_x
\]
沿全部正实网格 \(a\downarrow0\) 收敛于同一 \(\mathcal S'(\mathbb R^3)\) 场律，且全部实 Schwartz 混合矩收敛。极限须非高斯，满足完整标量 OS 公理和聚类，具有光滑分离点相关核、规范二点函数 \(|x-y|^{-2\Delta}\)，并对所有有限像 Möbius 变换、包括 SCT 协变。每个条件均按原题保留。

本批接续实际已发布 [018](batch-018.md)，commit [cbb6ae895b3b2ada957bc01530535a8687419e25](https://github.com/TheorySwampland/ising-model/commit/cbb6ae895b3b2ada957bc01530535a8687419e25)，own tree **7461e1d794b2f8021315efde7bdd53b704dbb692**、378 个 blob。[实际018回执](../msg/publication-018.md)在本批归档。初始全部十四 unit 的模型、成果与缺口见 [audit015](../input/remote-main-audit-015.md)；它是当时明确快照的只读审计，不被称作每次新 main 的全库重审。

继续使用同一份物理配置的反射 \(\theta x=(-x_1,x_2,x_3)\)，\(H=\{x_1>0\}\)、\(P=\{x_1=0\}\)。上半空间
\[
 q_x=(\sigma_x-\sigma_{\theta x})/2,\quad
 t_x=(\sigma_x+\sigma_{\theta x})/2,\quad
 D=\{x:q_x^2=1\},\quad \rho=\operatorname{Law}_\mu(D).
\]
Agreement 变量 \(r\) 在 H 上为 t、在 P 上为原自旋。q 图仅在 D 上，HH 耦合为 \(2\beta_c\)；t 图在 \((H\setminus D)\cup P\)，HH/HP 为 \(2\beta_c\)，PP 为 \(\beta_c\)。CC、FE、FSC、DS 已付的实际 law、典型 hidden 唯一性、完整 FK 和全输入有限块规范分别保留原信用。

## 2. DPL：任意规范 Gibbs law 的物理提升

[完整 DPL 正文](../work/disagreement-physical-lift.md)采用 DS 对每个确定 D 定义的 canonical zero-field free product
\(\kappa_D=\nu_D^{q,\mathrm f}\otimes\nu_D^{t,\mathrm f}\)。
设任意 membership 概率 law \(\nu\) 满足所有有限 \(B\subset H\) 的
\(\nu\Gamma_B=\nu\)。这里不预设 \(\nu\ll\rho\)，也不预设 \(\nu\) 支持在两 hidden 图唯一的典型集合。

对 exterior \(\eta\subset H\setminus B\)、模式 \(A\subset B\)，DPL7 的有限插入恒等式对每个完整 \(\eta\) 成立：
\[
 \kappa_{\eta\cup A}(d\zeta,ds)
 =\frac{e^{V_A(\zeta,s)}}{w_B(A;\eta)}
       \kappa^{\rm cav}_{\eta,B}(d\zeta)\,c_A(ds).
\]
这里 \(c_A\) 是新增 signs 的计数测度；\(V_A\) 含全部实际 incident 边，\(|V_A|\le12\beta_c|B|\)；\(w_B\) 是 DS 的 raw sign-sum cavity 期望。有限新点先附加公平 signs 的因子会与归一化相消，不能同时把 \(c_A\) 当概率测度而保留上述同一个 \(w_B\)。

将 \(\Gamma_B(A\mid\eta)=w_B(A;\eta)/\sum_Cw_B(C;\eta)\) 乘入，模式分母逐项抵消。实际 outside-sign 边缘仍为
\[
 \frac{Z_{\rm loc}(\zeta)}
      {Z_{\rm cav}(\eta)}
     \kappa^{\rm cav}_{\eta,B}(d\zeta),\qquad
 Z_{\rm loc}(\zeta)=\sum_{A,s}e^{V_A(\zeta,s)};
\]
它不是未加权 cavity law。给定实际外部 signs 后，内部 \((A,s)\) 的概率恰为 \(e^{V_A}/Z_{\rm loc}\)。这与原物理反射成对块 \(B\cup\theta B\) 的 \(4^{|B|}\) 个自旋模式一一对应，原 incident 能量也是同一个 \(V_A\)。因此提升 law 满足全部这样的物理块 DLR 方程。

Upper 和 lower singleton 由成对块条件化取得。Plane singleton 由实际 t 核的局部场取得：
\[
 \beta_c\sum_{\substack{j\sim i\\j\in P}}r_j
       +2\beta_c r_{i+e_1}
 =\beta_c\sum_{j\sim i}\sigma_j .
\]
这些是积分 Borel 核恒等式，不依赖给不可数 exterior 任意选取兼容 RCP 版本。每个 physical singleton 的两种值均有统一正概率。给定任意有限物理块的外部，单点翻转比例遂等于原 Gibbs 比例；由有限超立方体连通性，整个块的条件 law 就是原物理 Gibbs kernel。

既有原模型临界 plus 磁化为零，通过 plus/minus 单调耦合给原 Gibbs-state 集合唯一，包含非平移不变 states。提升因此必为 \(\mu\)，其 membership 投影必为 \(\rho\)。结合 DS 的存在性，
\[
 \boxed{\mathcal G(\Gamma)=\{\rho\}.}
\]
DPL1–19 不需要 H2、\(E_\Delta\)、Gaussian 分支或 FK。它没有断言所有确定 hidden 图唯一、规范 everywhere quasilocal 或具有有限范围势；也不付任何临界速率。经典 constrained-system/reconstruction 方法已在来源表署名。

## 3. FCS：真实源归一化与完整簇的外部 law

[完整 FCS 正文](../work/folded-cluster-source-law.md)从 FSC 已构造的实际 \((D,\omega^q,\omega^t)\) 及公平 component signs 出发。固定非零有限、非负 upper 源 w，记
\[
 Q_w=\sum_xw_xq_x,\quad z_w=E_\mu Q_w^2>0,\quad
 W_C=\sum_{x\in C}w_x,\quad
 M_w=\sum_{C\in\mathcal C_q}W_C^2,\quad
 A_w(D)=E_{\nu_D^q}Q_w^2 .
\]
有 \(E M_w=E A_w=z_w\)。实际 ordered q marks 的联合密度为
\[
 \frac{w_xw_y\,\mathbf1_{\{x,y\ {\rm active\ and\ connected\ in}\ \omega^q\}}}
      {z_w}.
\]
记上述实际 marked law 为 \(\mathbb Q_w\)（FCS 的同一 \(\widehat{\mathbb B}_w\)）。完整几何边缘的密度是 \(M_w/z_w\)，D 边缘是 \(A_w/z_w\)。重复 mark 保留其 activity。它与原物理 \(Q_w^2/z_w\) 倾斜具有相同的 D、t-sign 和 t-edge 边缘；整个 q-sign kernel 则不能因此等同于公平 coloring。反射校准给 ordered mark prior
\[
 \frac{w_xw_y}{2z_w}\,[G(x,y)-G(x,\theta y)].
\]
FCS7–8 保留单份物理 \(Z_\Lambda z_w\)，不是独立 replica 的平方归一化。有限辅助 q-current 仍保留其 sourceless-current 分母；完整 current 或所选路径不能只用一个硬包含事件替代原 allocation likelihood。

固定一个可能的非空有限完整 q component \(C\subset H\)，记其事件为 \(E_C\)。该事件包括内部连通和所有可用出边关闭。定义
\[
 a_C=2e^{2\beta_c|E_H(C)|}
       {\bf P}_{p_q}^{E_H(C)}(\text{connected on }C),
 \quad p_q=1-e^{-4\beta_c},
\]
\[
 h_C(y)=\beta_c\,\#\{x\in C:x\sim y\},\qquad y\in H\setminus C,
 \quad H_C^{\rm bd}=\sum_yh_C(y).
\]
删去原物理 \(C\cup\theta C\)，保留所有其余原边，再对每个 \(h_C(y)>0\) 加正反射边 \(y\leftrightarrow\theta y\)、系数 \(h_C(y)\)。该 exterior law 记为 \(\nu_C^h\)，未加边的 hole law 记为 \(\nu_C^0\)。有限盒中精确地有
\[
 {\bf P}(E_C)=a_Ce^{-H_C^{\rm bd}}
       \frac{Z_{\Lambda_C}^{h_C}}{Z_\Lambda},
 \qquad
 \operatorname{Law}(\text{outside spins}\mid E_C)=\nu_{\Lambda_C}^{h_C}.
\]
跨 upper 边的三个 sign/activity 情形给共同 penalty
\(e^{-2\sum_yh_C(y)\mathbf1_{\{y\in D\}}}
=e^{-H_C^{\rm bd}}e^{\sum_yh_C(y)\sigma_y\sigma_{\theta y}}\)。
C 到 plane 的两条原边则相消；plane 不增加该反射边或场，PP 仍只计一次。内部完整边图、共同 q sign 或 C 内 marks 的进一步条件化不改 exterior；咨询外部数据的 selector 不在该结论内。

固定 C 后，\(E_C\) 是有限 spin/edge cylinder、概率严格正。原物理 Gibbs 唯一性经有限有界相互作用倾斜保留，故有限 hole 与有限反射边修改有唯一 Gibbs law；reverse ES 和固定 cylinder 极限给实际无限条件法 \(\nu_C^h\)，无需无限配分函数。完整有限 components 的已证 mass-one 使
\[
 \boxed{\pi_w(C)=W_C^2{\bf P}(E_C)/z_w,\qquad \sum_C\pi_w(C)=1}
\]
成为真实 marked component law。固定 C 的原盒极限、可数全质量与有限原子截断支付其 TV passage。

非负 \(\ell^1\) 源在每个固定尺度由截断传递。取包含固定 \(A_0\) 的有限源截断 \(w^A\)，保留正 activity 分母
\(c_0=\sum_{x\in A_0}w_x^2E q_x^2>0\)，则
\[
 \|\mathbb Q_w-\mathbb Q_{w^A}\|_{\rm TV}
 =1-z_{w^A}/z_w
 \le\big[(\sum w)^2-(\sum_Aw)^2\big]/c_0.
\]
这些次序没有产生增长源的统一远簇尾。

## 4. 实际响应、补偿及连接损失

令 \(U_w=\sum_Hw_x\sigma_x\)、\(\mathcal B\) 为完整 plane spin 信息，
\(v_w=\operatorname{Var}(U_w\mid\mathcal B)\)。对 bounded plane observable W，
\(B_W=-\operatorname{Cov}_{\mathcal B}(v_w,W)\)。
CC 和实际 conditional product 给 FCS20：
\[
 \boxed{
 B_W=-2\operatorname{Cov}_\rho(A_w,H_W)
     =2z_w\left[\mu W-\sum_C\pi_w(C)\nu_C^h(W)\right],
 \quad H_W(D)=\nu_D^tW.}
\]
对非负系数的有限 even plane monomial 组合，包括非负源的 plane square，
\[
 d_W(C)=\mu W-\nu_C^0W\ge0,\quad
 c_W(C)=\nu_C^hW-\nu_C^0W\ge0,\quad
 \boxed{B_W/(2z_w)=E_{\pi_w}d_W-E_{\pi_w}c_W.}
\]
已付的是平均差非负；没有逐 C 的 \(d_W\ge c_W\)。丢掉补偿只会给上界，不能通过只保留某些“好簇”得到下界。

有限边倾斜给确切补偿积分。对 \(T_\ell=\sum_{i\in P}\ell_i\sigma_i\)、非负可和 \(\ell\)，Lebowitz 给
\[
 c_{T_\ell^2}(C)
 \le2\sum_yh_C(y)\int_0^1
       \left(\sum_{i\in P}\ell_i
                 \nu_C^{s h_C}(\sigma_i\sigma_y)\right)^2ds.
\]
此处必须用实际 hole-plus-reflection-edge correlations；正增边使其不能被原 homogeneous G 自动从上界替换。若另外证明
\(E_{\pi_w}d\ge\delta z_\ell\) 和 \(E_{\pi_w}c\le(1-\varepsilon)E_{\pi_w}d\)，才得到
\(B\ge2z_wz_\ell\delta\varepsilon\)。这两条宏观几何估计尚未支付。

FCS27–30 另构造辅助单调 coupling：D 源倾斜 \(A_w/z_w\) 支配原 \(\rho\)，相应 t-FK 图可取
\(\omega_1^t\subset\omega_0^t\)。随后按原 t 图上 ordered plane marks 的真实密度加权，得到
\[
 {\bf P}(\text{原 plane marks 的连接在第二图丢失})
     =\frac{B_{T_\ell^2}}{2z_w z_\ell},
 \qquad z_\ell=\mu T_\ell^2.
\]
支持上的零源权、有限共同更新、无穷 coupling 的真实边缘以及后来 plane marking 改变的 joint law 均保留。此 coupling 不是新增 native current observation；它表达所缺正幅度，没有证明丢失概率的正下界。

FCS26 还给旧 PO pair sign 的直接源矩阵上界细化：
\[
 0\preceq B_e\preceq g_eK,\quad
 K=2E\mathbf Q\mathbf Q^{\mathsf T},\quad g_e=\mu(\sigma_i\sigma_j).
\]
Order 作用在有限个实、有限支撑的 upper-half-space source 的指标；signed plane coefficients 或任意 higher even products 不被扩展进旧 pair-sign 定理。

## 5. 尺度费用、Gaussian 分支和 .8 的新来源

以下 FCS 尺度结论显式假设尚未证明的 \(E_\Delta\) 幂律包络与 H2 的同一固定 \(c,\Delta\) 全实网格 Riesz 二点极限；本节最后的 .8 来源使用其另述的原始前件。取 \(1/2<\Delta<1\)、固定非零非负 \(f\in C_c^\infty(H)\) 且离 plane 正距离，以及固定非零非负 \(h\in C_c^\infty(P)\)，
\(w_{a,x}=ca^{3-\Delta}f(ax)\)、\(\ell_{a,i}=ca^{2-\Delta}h(ai)\)。
旧 BS 接口给
\[
 z_{w_a}\to z_->0,\qquad z_{\ell_a}\to z_P>0.
\]
旧 WC/BS 的 absolute-covariance moment envelope 与条件 Jensen 给 FCS33 的每个固定有限 p 的三个密度 \(A_w/z_w,M_w/z_w,H_{T_\ell^2}/z_\ell\) 的统一 \(L^p\) 界。这不是 density 趋一、小熵费用或完整 current selector 的统一成本。

实际 ordered marks 的 close-pair shell 计数给
\[
 {\mathbb Q}_{w_a}(a|x-y|\le\epsilon)
 \le C(\epsilon+a)^{3-2\Delta}/z_{w_a},
 \qquad
 \pi_{w_a}(a\,\operatorname{diam}C\le\epsilon)
 \le C(\epsilon+a)^{3-2\Delta}/z_{w_a},
\]
plane marks 的对应界为 \(C(\epsilon+a)^{2-2\Delta}/z_{\ell_a}\)。重复 marks 也包括在内。源加权的宏观直径不会自动成为三维阻断面、容量或两臂下界。

加上另一个独立未证前提 G，即该 bulk 分支 Gaussian，BS/PK 的联合固定 trace passage 与反射使极限 antisymmetric bulk 与 plane trace 独立。高阶一致矩遂给
\[
 \frac{B_{T_{\ell_a}^2}}{2z_{w_a}z_{\ell_a}}
 =1-E_\rho\left[\frac{A_{w_a}}{z_{w_a}}
                     \frac{H_{T_{\ell_a}^2}}{z_{\ell_a}}\right]\longrightarrow0.
\]
因此上述精确 law、有限密度矩和宏观直径结论与该额外 Gaussian 分支兼容。不能把 microscopic \(q_xr_x=0\) 直接传为 continuum collision-product identity；独立原 replica 的 product theorem 含另一个确切 covariance factorization 与 UV passage。

本批还归档 [只读 .8 batch032 来源核查](../msg/remote-update-019.md)，固定 pin **da95b0429269775d7b7aa3119791f7d595e0b2fa**。它取 Gaussian 形状测试源 \(g_N(x)=e^{-|x|^2/N^2}\)、\(A_N^2=G_E(g_N,g_N)\)、\(w_N=g_N/A_N\)，故 \(V_N=1\)；此 Gaussian 指测试函数形状，不是场的 Gaussian 分支。对该源的原 source-pair/history law，半径 \(r_N\ge1\) 为抽样前确定的整数时，完整真实 near loss 和 retained-FK response 的误差满足
\[
 \varepsilon_{N,r}
 =\min\left\{1,\,
 2\left[\frac{|B_{r-1}|}{c_GN^3}
             +\frac{4r^2+2}{c_{\rm eff}N}\right]\right\}\to0
 \quad(r=o(\sqrt N),\ N\ge4\text{ 为实数}).
\]
根异常付 volume、连通 trail 入球付 sphere，prior 和零 query partition costs 均未重置。完整 MB/report/review 及具体 SP/BH/PB/LM 前件的实际选读范围逐项记录；proper infinite completion HC 与实际 full covariance 的 spectral prior 没有新做全篇重审。该结论没有付正的 far-response floor；已有 \(N^{-5}\) 下界不能减去当前 \(N^{-1}\) 量级误差得到正 far 余项。它也不能不经 law 比较就套到 FCS 的另一种 marked component 实验。

## 6. 完整审查与来源信用

| 对象 | 冻结 Git blob | 实际角色 |
| --- | --- | --- |
| DPL 正文，23,951 B /267 LF | ec4e19d5d2bbce898edb353439e39aeea252e146 | root、scale 贡献；scale 成文 |
| DPL 完整独审，20,228 B /180 LF | c044967b9a30f91961bce975c4ce19c45eab0089 | response 完整12节 PASS，无必须修改项 |
| DPL 最终交接，15,279 B /82 LF | 18b94244960a0ab0b2528e9c77104b45fb57c00c | scale 实际全文读审并接受；正文不改 |
| FCS 正文，37,217 B /422 LF | b27882ccca618b9bbcddd89154c21323a71d9fd4 | root、response 贡献；response 成文 |
| FCS 完整独审，31,378 B /191 LF | 0a83c267d18bdbc3d37c4587a95098a71feafd70 | geometry 完整16节 PASS，无必须修改项 |
| FCS 最终交接，15,034 B /97 LF | 219997d17c91841e126631146b33494f38429536 | response 实际全文读审并接受；正文不改 |

两票分别绑定正式正文和审前交接；实际接受在各自 handoff 中追加。Geometry 曾贡献旧 FE/FSC 和直接两点校准，没有参与新的 FCS source/exterior/compensation 形成；该票是明确非盲范围的新稿非贡献者审查。Root 已实际完整读取两正文、两完整评审及两最终交接，作为贡献者不另计数学票。总装检查若完成，只审摘要与范围，不补数学票。

Base Ginibre 的完整簇条件化、正边修复与补偿警告是明确先行机制，root、response、geometry 都实际完整读取了精确旧 blob；本批另付单份 physical fold 的 crossing 系数及 fixed-C 无限条件法。Base product passage、peer CCS/CFK/D、P67 与经典 Gibbs 变换方法均按 [source019](../input/source-019.json) 和逐稿 handoff/review 的实际读域署名。源记录的读回不伪装成 root 新阅读全文。各 unit 地位平等；空检索不用于新颖性或不存在结论。

## 7. 发布边界与后续缺口

仅修改本 unit README 并新增019白名单；保留018全部377个非 README blob、README 从 “Batch 018 starts from the actually published” 起的历史，以及 actual fresh parent 的其他 unit 和根目录兄弟项。形成中的020边界混合候选和未成文的 collision/单点 cavity 探索排除在外。GitHub 更新采用 expected-head、non-force、即时读回和实际 compare；结果只在成功后记录。

原目标仍缺固定纯幂指数和振幅、全实网格同一场律及全部矩、一个合法非高斯见证，以及完整共形协变等联合要求。DPL 的唯一性属于辅助 membership 规范；FCS 的确切连接损失仍可能随尺度趋零。下一步须支付原 law 下完整删除和反射边补偿之间的定量差，或证明其他足以排除 Gaussian 的真实估计，不能用重复的条件法身份替代。

本批没有运行数学程序、模拟、枚举、CAS、形式 checker 或旧测试；uv 仅做文档与字节身份。没有修改其他 unit、共享规则，也没有读取旧会话最后记录时间。没有新增019 Forum 帖的预记。
