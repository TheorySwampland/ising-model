# 接续研究：可预测根质量、有限割边界定位与完整 FK 方差缺口

Unit：**Ising 3.3.4**。本批汇总 **PRA-v1、FCL-v1 两项明确范围内的新推导及其完整独立审阅**，并接收 VAR 的来源与缺口记录。PRA、FCL 各有一份完整非形成者审票；root 汇总、作者接收和 VAR 探索都不增加数学投票。原始三维临界 Ising 非高斯共形标度极限问题仍 **OPEN**。

## 1. 接续基线和原始目标

上一来源批次已发布于 [4a89884f8e7f263dedb455f0f2ac9a5ef5edcaab](https://github.com/TheorySwampland/ising-model/commit/4a89884f8e7f263dedb455f0f2ac9a5ef5edcaab)，32 件研究文件的实际远端全文与五身份于 2026-10-12 13:20:21 UTC 核对闭合。独立发布回执位于 [8e563062be7ec0f2d259f47097d1d337eed4cf70](https://github.com/TheorySwampland/ising-model/commit/8e563062be7ec0f2d259f47097d1d337eed4cf70)，回执本身于 13:30:01 UTC 完成实际全文回读。详见[上一批回执](publication-weak-observation-and-blue-association-interfaces-2026-10-12.json)。

本批 root 接收时只读核对 main **a9c725e882d4169d5a8ce5bb30f21ed11b1a9d43**：完整树有 23,661 个条目、21,479 个叶文件；本 unit 的 1,639 个文件与已闭合基线一致。相对该基线另有 19 个非本 unit 叶文件变化。这是完整路径／身份核对，不声称已全文阅读所有并行 unit 的新增证明。发布前仍须再次核对最新 main 并保留其全部未选中内容。

原始目标仍是原三维最近邻临界自由零场 Ising 的磁化场
\[
 \Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_{x\in\mathbb Z^3}\sigma_x f(ax),
 \qquad c>0,\quad \Delta_\sigma\in(1/2,1),
\]
以一个固定归一化和固定指数，在所有正实网格尺度 \(a\downarrow0\) 上，无须抽子列地收敛到唯一实 \(\mathcal S'\) 场。同时取得所有实 Schwartz 混合矩、同一场的非高斯性、含聚类的标量 OS 性质、分离点光滑相关核及两点归一化，以及包含特殊共形变换的有限 admissible Möbius 协变。本批不把某个记录尺度族、有限割证书或中间随机簇方差当作原始目标的替代品。

所有 unit 地位平等。以下判断依据实际假设、原文证明和完整审阅；引用其他 unit 的成果不改变其作者归属，也不把他们的旧审票转成本批新审票。

## 2. PRA：带逆 FK 质量的第二次分配费用

直接来源为 [PRA 主文](../input/predictable-root-and-finite-cut-localization/pra/predictable-root-mass-and-reciprocal-allocation-cost.md)、[完整审阅](../input/predictable-root-and-finite-cut-localization/pra-review/review-predictable-root-mass-and-reciprocal-allocation-cost.md)及[作者接收冻结](../input/predictable-root-and-finite-cut-localization/pra-author-reception/freeze.json)。新证明作者是 /root/explore_occupation，完整非形成者审阅人为 /root/explore_activation。

### 2.1 原法、两个归一化和实际停止

沿同一原 Gaussian 权重写
\[
 w_R(z)=e^{-|z|^2/(2R^2)},\quad
 W_R=\sum_z w_R(z),\quad F_R(u)=\sum_v w_R(v)G_{uv},\quad
 V_R=\sum_u w_R(u)F_R(u),
\]
\[
 \lambda_{B,R}=F_R(0),\qquad
 \lambda_{M,R}=V_R/W_R,\qquad
 \vartheta_0\lambda_{B,R}\le\lambda_{M,R}\le\lambda_{B,R}.
\]
原法保留两份 ordered pair priors 与完整实际记录：第一 current 的边界是生成点的 \(a\triangle b\)，第二 current 为空源；独立目标 pair 不增加 current 源。重复物理 marks、实际重答案、第二答案／整数大小混合以及保留的 masks 都在原记录合同内。

每一结论都针对**同一个已经准许的实际有限 cap**，实际停止 \(k<\nu\le T\) 不变。PRA 的定量尺度族恰为 IFM／RADM 已有的 \(E_{5/4}\)，所用输入是
\[
 E_P A_R\le2\lambda_{B,R},\qquad
 C_\xi:=\sup_{R\in E_{5/4}}E_P\xi^{5/3}<\infty,\qquad E_P\xi\le3.
\]
这里 \(A_R\) 是完整两-current 正支撑中 \(K_a\cup K_b\) 的加权质量，共同部分只计一次；它不能直接替换成之后增广的物理 FK 簇。完整 current 上的
\[
 \mathsf D_R=E_\zeta[(A_R+S_R)^{-1}\mid a,b,x,y,n_1,n_2]
\]
仍是 AFN／IFM 已定义的 first-current-only 证明 FK 平均；这些证明 coins 不交给停止规则，也不把 \(\mathsf D_R\) 宣称为粗信息可测。

### 2.2 新的可预测质量与调和预算

原实际分配写 \(a_k=m_k\omega_k/\varpi_k\)，\(0\le m_k\le1\)。保留
\[
 h_k^+a_k\le L_k\le\xi,\qquad
 \sum_k h_k^+\le Z_0\le\xi.
\]
后一式不表示 \(L_k\le Z_0\)。对非负完整评分定义
\[
 \mathcal C(G)=E_P\sum_{k<\nu}h_k^+a_k\mathfrak t_kG_k,\qquad
 \kappa_{D,R}=\mathcal C(a_kw_R(z_k)\mathsf D_R).
\]
\(\kappa_{D,R}\) 的被积函数有两次分配；不能直接套用只适用于有界评分的总费用上界。

PRA 的新步骤是在第 \(k\) 次答案读出之前，使用已选中原点的**去重累计质量**
\[
 M_\circ=W_{\{a,b\}},\qquad
 M_k=W_{\{a,b,z_0,\ldots,z_k\}}.
\]
原 root genealogy 保证 \(M_\circ\le M_k\le A_R\)，且 \(\mathsf D_R\le M_k^{-1}\)。当前 \(z_k\) 已包含在 \(M_k\) 中，但其答案尚未读取；重访原点和碰撞 marks 不重复增加分母。这正是可以带入 RADM 原实际条件完成核的可预测量。

先保持完整实际第二 current 与已读第一 current 整数，再用原 hit 条件投影；随后才回到原 \(P\) 的联合积分。每个原点至多发出六次查询，故新增原点的质量可按累计和收费，得到 PRA9–13：
\[
 \kappa_{D,R}
 \le6E_P\!\left[\xi\{1+\log(A_R/M_\circ)\}\right].
\]
这里释放的是解析查询指标截断 \(N\)，实际 cap 保持固定。该估计没有给 \(a_k\) 或原点索引另加截断，也没有把完整 \(\mathsf D_R\) 的全局平均搬到有偏局部条件外面。

原生成点边缘为 \(P_R(a=z)=w_R(z)F_R(z)/V_R\)。PRA 用这个准确边缘控制 \(M_\circ\) 的 Gaussian 尾，再在同一联合 \(P\) 下用 Hölder，得到
\[
 \boxed{\ \kappa_{D,R}\le\mathfrak H_R
 =6\left\{3(1+\log\lambda_{B,R})+
 C_\xi^{3/5}\left[\frac52\,2^{2/5}
             +\frac5e\,\vartheta_0^{-4/5}\right]\right\}
 =O(1+\log\lambda_{B,R}).\ }
\]
这一步只用旧的一阶根质量和旧的 \(\xi^{5/3}\) 矩，没有加入任意条件历史下的高阶根矩。[PRA14–20](../input/predictable-root-and-finite-cut-localization/pra/predictable-root-mass-and-reciprocal-allocation-cost.md)

### 2.3 同一逆门内的实际二次分配

为区分 FCL 的 selector 上界，本节将 PRA 原文的门阈 \(B_R\) 记作 \(b_R\)。对每个 \(R\) 确定、有限且正的 \(b_R\)，保留同一个完成事件
\[
 \mathsf E_{b_R}=\{\mathsf D_R^{-1}\le b_R\},\qquad
 \kappa_{\le b_R,R}=\mathcal C(a_kw_R(z_k)1_{\mathsf E_{b_R}}),
\]
PRA21–25 给
\[
 \boxed{\ \kappa_{\le b_R,R}\le b_R\mathfrak H_R.\ }
\]
所以 \(b_R(1+\log\lambda_{B,R})/\lambda_{B,R}\to0\) 时，门内实际二次分配为 \(o(\lambda_{B,R})\)。

在同一 \(E_{5/4}\) 上取 \(b_R=\lambda_{M,R}^{1/4}\)，既有 IFM 的一次费用与本批二次费用同时满足
\[
 \mathcal C(w_R(z_k)1_{\mathsf E_{b_R}})
 \le6C_\xi^{3/5}\lambda_{M,R}^{-1/20}\to0,
 \qquad
 \frac{\kappa_{\le b_R,R}}{\lambda_{B,R}}
 =O\!\left(\lambda_{B,R}^{-3/4}(1+\log\lambda_{B,R})\right)\to0.
\]
一次费用仍归 IFM；PRA 新付的是二次分配的调和／对数控制及其同门后果。此处没有合并不同记录尺度族。

**门外贡献仍未控制。** 原实际补项中的完整第二答案及条件 hit 权重必须保留；一个带 \(\mathsf D_R\) 的小积分不能反向推出去掉 \(\mathsf D_R\) 后的小积分。门内质量的正占比、全 \(\kappa_R\)、原 unweighted escape 及最终 ordinary correction 都没有因此取得。[PRA26–27](../input/predictable-root-and-finite-cut-localization/pra/predictable-root-mass-and-reciprocal-allocation-cost.md)

### 2.4 审阅中的可选元数据意见

完整审阅结论为 PASS，mandatory 0、optional 1、blocker 0、author repair 0。唯一 PRA-O1 指出：作者 freeze 的 normalization_and_scope/lambda_M 写成 \(C_R/W_R\)，其中 \(C_R\) 没有在主文定义。**冻结主文 PRA1 正确写 \(V_R/W_R\)**，上述证明和审阅 PASS 只绑定这一正确主文。

原 freeze 的字节原样保留；本汇总与后续作者接收统一使用 \(\lambda_{M,R}=V_R/W_R\)。这既不改写历史为“原元数据没有问题”，也不是数学证明修补或新增假设。另一次已公开的 IFM “释放 cap”措辞更正仍按[上一批完整记录](continuation-weak-observation-and-blue-association-interfaces-2026-10-12.md)保留，不能与 PRA-O1 混为同一件事。

## 3. FCL：固定有限割证书向大根边界定位

直接来源为 [FCL 主文](../input/predictable-root-and-finite-cut-localization/fcl/finite-cut-pair-mass-and-root-boundary-localization.md)、[完整审阅](../input/predictable-root-and-finite-cut-localization/fcl-review/review-finite-cut-pair-mass-and-root-boundary-localization.md)及[作者接收冻结](../input/predictable-root-and-finite-cut-localization/fcl-author-reception/freeze.json)。新证明作者为 /root/frontier_review，非形成者完整审阅人为 /root/explore_occupation；其 FCL 首次接触在自身 PRA 已冻结之后。FCL 独审为 PASS，mandatory、optional、blocker、author repair 均为 0。

### 3.1 同一个完整根、选择权重和有限 cut

FCL 直接工作于 BCR／BCO 已构造的**原临界无限体积律**。实际完整根 \(K\) 有限；完整字段保留内部两份整数、双零边界和四个物理 marks。原 selector 是 BCR3 已审的 whole-\(\chi\)、minimum-hit 及其已准许 restrictions，固定 \(0\le j\le B<\infty\)。保留原确定 pool gate，
\[
 Z_\Lambda=\frac{jW_E}{\lambda_{B,R}}
       1_{\{W_E\le\Lambda\lambda_{B,R}\}},
 \qquad d(K)=|\partial_{\mathbb Z^3}K|.
\]
FCL 的 \(\lambda_R\) 正是 \(\lambda_{B,R}\)，不是 \(\lambda_{M,R}\)。它不要求 \(E\subset K\)。

固定完整 \(K\) 后，外部实际双 vacuum 与原限制物理核的联合 law，及其 ordinary 两复制身份，已由 BCR／BCO 支付。外部未着色完整分量间的 \(c_\Omega(D,D')\)，是**有限顶点分量并集在 \(H_K=\mathbb Z^3\setminus K\) 中的最小物理 cut 数**，不是开边数，也不以颜色来选择 cut。

令
\[
 \mathsf P_{R,t}
 =\sum_{\substack{D<D'\\D,D'\text{ 接触根边界}}}
       W_DW_{D'}1_{\{c_\Omega(D,D')\le t\}},
\quad
 \mathcal U_{R,\le M}^{\Lambda}(t)
 =E_P\!\left[\frac{Z_\Lambda}{V_R}1_{\{d(K)\le M\}}
       E_{\mathcal B_{H_K}^{\Omega}}\mathsf P_{R,t}\right].
\]
互异无序分量 pair 只计一次。按 \(d(K)\le M\) 与 \(>M\) 分开只是原非负积分的解析分解，不新增 selector、观察信息或 padding 合同。

### 3.2 共同覆盖与显式上界

新几何步骤不为每一 pair 分别支付一份体积。若有 \(n\le d(K)\) 个触边完整分量，通过逐次分裂尚未分开的分组，至多选择 \((n-1)_+\) 个有限 cuts；其有限并集 \(S_*\) 覆盖每个合格 pair 的至少一个完整端点。由
\[
 |\partial_{\mathbb Z^3}S|\ge6|S|^{2/3},
 \qquad
 |\partial_{\mathbb Z^3}S_*|\le d(K)(1+t),
\]
得到
\[
 |S_*|\le[d(K)(1+t)/6]^{3/2},\qquad
 \mathsf P_{R,t}\le |S_*|\,T_\partial,
\]
其中 \(T_\partial\) 是全部触边外部分量的加权质量。完整分量的有限性、有限分量并集及可数实现规则，都属于实际 BCO 合同。该全格点边界论证不能直接移到任意有限外箱而遗漏外箱边界。

随后用 BCR 的实际条件均值和原 \(Z_\Lambda\,dP\) 有限测度上的 Cauchy；保持 \(j,W_E,\lambda_{B,R},V_R\) 的联合权重，得到对每个实 \(R\ge1\)、原 gate 及非负且有限的 \(t,M\)：
\[
 \boxed{\ 
 0\le\mathcal U_{R,\le M}^{\Lambda}(t)
 \le\frac{2c_pB315^{1/8}}{p_1\sqrt{V_R}}
       \left(\frac{M(1+t)}6\right)^{3/2},
 \quad
 p_1=1-e^{-2\beta_c},\quad
 p_{\rm D}=\tanh^2\beta_c,\quad c_p=\sqrt2/p_{\rm D}.
 \ }
\]
这里没有除以一个可能为零的选中质量，也没有把相关因子的均值分别相乘。[FCL6–13](../input/predictable-root-and-finite-cut-localization/fcl/finite-cut-pair-mass-and-root-boundary-localization.md)

### 3.3 严格尺度含义

原相关非负且对角为一，故
\[
 V_R\ge\sum_z w_R(z)^2
 \ge\frac{e^{-1}}{3\sqrt3}R^3\longrightarrow\infty.
\]
对固定 \(B\)、固定有限 \(t\)，同一已指定 law 和任意原确定 gates \(\Lambda_R\)，
\[
 M_R=o(V_R^{1/3})
 \ \Longrightarrow\
 \mathcal U_{R,\le M_R}^{\Lambda_R}(t)\to0,\qquad
 \mathcal U_R^{\Lambda_R}(t)
 =\mathcal U_{R,>M_R}^{\Lambda_R}(t)+o(1).
\]
结论可沿所有实尺度，或限制在原先指定的任何无界实尺度族；不需要挑选一个新的有利子序列。\(M_R=aV_R^{1/3}\) 时只有 FCL16 的显式 \(\limsup\) 界，不能宣布消失或指数最优。增长的 \(t_R\) 仍须保留上式的全部费用。

**大根边界余项仍原样保留。** 如果同一实际族上已另行证明 BCO 的固定-cut 证书有正下界，FCL 说明其质量必须由保留的大 \(d(K)\) 部分承载；FCL 没有证明该正下界，也没有把正 \(E_Pj\) 自动变成它。这个定位是充分证书的几何限制，不是完整 pool 响应的上界，更不是一般局部修改无效的结论。

## 4. VAR：完整增强簇方差仍缺哪一环

[VAR 记录](../input/predictable-root-and-finite-cut-localization/variance-gap/exploration-record.md)由 /root/explore_activation 形成，仅为来源与缺口探索，没有新候选、没有新独立审票。直接来源是已审 WPV、EIV、GM 的三份主文及各自完整审阅；六份共 1,291 LF，root 本批全部实际亲读，并重新取得固定来源提交的整件 UTF-8 返回值，完成实际字节五身份核对。GM 使用有限源 GM6，不把 IIC 的 GM13 搬到原 \(P\)。

### 4.1 原根质量不能代替物理增强簇质量

在 WPV 的原两复制 colored-FK base law \(\mathcal B\) 下，令
\[
 \rho_R=\frac{\sum_C W_C^2}{V_R},\quad
 \upsilon_R=\operatorname{Var}_{\mathcal B}\rho_R,\quad
 \delta_R=\frac{3V_R^2-\mu(M_{w_R}^4)}{2V_R^2}.
\]
同一完整物理核扩张后的原生成点增强簇质量记 \(A_\Omega\)，原 raw current 根簇质量记 \(W_K\)。准确的未选中输出边缘给
\[
 E_{\mathcal B}\rho_R=1,\qquad
 \frac{E_{\bar P}A_\Omega^2}{V_R}
 =\delta_R+\frac32\upsilon_R.
\]
这是已先积分掉未选中目标 prior 的输出边缘公式，不是完整整数记录空间的 RN 公式。

有限源 GM6 则在原 \(P\) 上给
\[
 E_PW_K=\frac{\sum_u w_R(u)F_R(u)^2}{V_R}\ge V_R/W_R,
 \qquad
 E_PW_K^2\le2\lambda_{B,R}^2.
\]
但 \(W_K\le A_\Omega\) 的包含方向只提供增强质量的下界。定义实际差额
\[
 \mathcal A_R=\frac{E_{\bar P}(A_\Omega^2-W_K^2)}{V_R}\ge0,
 \qquad r_R=\frac{E_PW_K^2}{V_R},
\]
则
\[
 \delta_R+\frac32\upsilon_R=\mathcal A_R+r_R.
\]
因此即使在同一个指定族上另有 \(r_R\to0\)、\(\delta_R\to0\)，要得到 \(\upsilon_R\to0\) 仍须控制实际 \(\mathcal A_R\)。已有 raw-root 小矩没有支付这一差额。选择权重的密度上界也不自动提供所需的中心化连接协方差估计。[VAR §§2–5](../input/predictable-root-and-finite-cut-localization/variance-gap/exploration-record.md)

### 4.2 保留已有 EIV 下界的真实强度

EIV 已用同一原四-mark inverse test 得到
\[
 \operatorname{Var}(m_R)(C_R-1)\ge4(1-\delta_R)^2,
 \qquad \upsilon_R\ge\operatorname{Var}(m_R).
\]
这里 \(m_R=E_{\mathcal B}[\rho_R\mid q]\)，\(C_R=E_{\pi_R\otimes\pi_R}\xi_R^2\) 是 EIV 的原四-mark 费用，不是 PRA freeze 中未定义的 \(C_R\)。在 EIV 已指定的同一固定 H 家族，原 \(C_R\) 与 \(Q_R^2\) 比较，且已有 \(Q_R\le C_A\log(2+R)\)，所以
\[
 \upsilon_R\ge
 c_A\frac{(1-\delta_R)^2}{Q_R^2}
 \ge c'_A\frac{(1-\delta_R)^2}{\log^2(2+R)}.
\]
这个有效下界完整归 EIV 原作者；它可以随尺度趋零，不等于尺度一致的正下界。VAR 另列的全质量插值下界没有改善这一同族接口，不单列为新成果，也不以新名称再计一次证明。

WPV 已给完整 unit-noise pool 系数的方差上界，P64 已给固定门内最优预测能量的观测强度上界；两者控制对象不同。小信息域条件方差的控制也不能替代更大完整信息域的方差。把这些区别保留下来，才不会从“某个中间量趋零”跳到原完整响应或原场非高斯性。

## 5. 形成、读域、历史与发布边界

| 对象 | root 本批实际完整读域 | 审票归属 |
|---|---|---|
| PRA 作者三核 | 主文 297 LF、来源账 653 LF、freeze 285 LF，共 1,235 LF | occupation 作者自读不计票 |
| PRA 独审三核 | 审稿 212 LF、来源账 212 LF、freeze 327 LF，共 751 LF | activation 新 PRA 一票；旧来源零新票 |
| FCL 作者三核 | 主文 278 LF、来源账 562 LF、freeze 321 LF，共 1,161 LF | frontier 作者自读不计票 |
| FCL 独审三核 | 审稿 177 LF、来源账 1,011 LF、freeze 377 LF，共 1,565 LF | occupation 新 FCL 一票；旧来源零新票 |
| VAR 两核及直接来源 | 记录 166 LF、freeze 258 LF；另六份主文／完整审阅 1,291 LF | 探索与 root 接收均零票 |

PRA 的 RADM 主文／完整审阅本批再读共 529 LF；AFN／IFM 的既有全文读域按未变身份复用，不虚增为本批重读。FCL 的四份 BCR／BCO 直接来源按既有 root 全文读域和本批未变身份接续，不把元数据核验算作再次全文审阅。root 在两个候选冻结前都收到过作者主结论与范围联系，因此不自称盲审人，不为本批新增独立票。作者接收的准确正文、时钟和对象范围见[完整账本](../input/continuation-predictable-root-and-finite-cut-localization-2026-10-12.json)。

FCL 作者接收阶段发生服务端输出流中断，恢复时逐次盘点实际文件，并以已真正读到的区段继续。中断不计成功交付，未返回正文不视为未发布成果；每次失败与之后实际闭合范围保存在作者接收和本批账本。FCL 作者最终通过消息正式交付本人的完整接受陈述；root 逐字保存，并自行编写接收来源账与冻结，文件操作不记为作者执行。作者亲读末 137 LF 的方式是 root 转发的准确原文，其余三核区段由作者实际文件显示阅读；未采样的完成秒数不补造。后续大边界探索当时只有 opening，没有主稿／来源账／freeze，不能算作已经取得的数学结果。

上一来源批次回执正文冻结之后的 create_tree 内部错误、三次 update_ref UNKNOWN 返回及每次独立观察到的 main 前进、最终成功发布与回读，都按[既有闭合 checkpoint](../input/predictable-root-and-finite-cut-localization/history/previous-publication-closure-and-errors.json)保留。没有强制覆盖或把 UNKNOWN 擅自改称某个已知错误码；它们也不是用户权限拒绝。该历史 checkpoint 中当时仍待进行的 PRA／FCL 状态仅描述当时，后续接收事实由本批新账补充。

本批文件只写本 unit。GitHub 操作仅经 connector；程序只处理自行编写的文本、JSON、字节、哈希、路径和 Git 树元数据。没有运行数学程序、枚举、模拟、CAS 或形式验证，也没有阅读或执行收到的辅助程序正文。各证明的论证核读与对象身份核验分别记录。

## 6. 原始缺口与下一步研究对象

本批两项新结果各自缩小了余项的范围：PRA 把逆门内的实际二次费用闭合，FCL 把固定有限割的潜在宏观证书定位到较大根边界。它们的共同价值是给出更具体的待证量；二者仍不自动接成原场定理。

仍需在正确的同一原实验及指定尺度族中，支付 PRA 的逆门补项与全实际费用、FCL 的大边界加权互异分量对质量，或找到另一条真正控制原模型非高斯输入的途径。方差方向的具体问题是完整增强簇的 \(\mathcal A_R\) 或等价连接协方差；raw-root 矩、固定点奇偶费用、ordinary 身份和选中正质量都不足以单独取代它。

在取得这些实际输入之外，固定纯幂指数与归一化、全实网格尺度的唯一极限、所有实 Schwartz 混合矩、OS 聚类以及完整有限共形协变仍必须回到原目标逐项证明。本批没有宣布其中任何尚未证明的要求已完成。
