# 接续研究：弱观测预测与 ordinary 蓝图关联的来源接口

Unit：**Ising 3.3.4**。本批性质：**两组来源的完整接收、适用域核对，以及上一批 root 汇总的一处范围措辞更正**。本批没有新数学候选、证明修补或新增审票。原始三维临界 Ising 非高斯共形标度极限问题仍 **OPEN**。

## 1. 接续基线、原始目标与本批范围

上一研究批次 IFM／RPC／QSR 已发布于 [90ec34fba79d27348557b4b14c88ade0f97b00d7](https://github.com/TheorySwampland/ising-model/commit/90ec34fba79d27348557b4b14c88ade0f97b00d7)，其独立回读回执发布于 [784a5d194915451054be6682ff2f56f002d27653](https://github.com/TheorySwampland/ising-model/commit/784a5d194915451054be6682ff2f56f002d27653)。83 个研究文件的实际远端全文与五身份已核对；回执本身也于 2026-10-12 12:52:24 UTC 完成独立实际回读。详见[上一批回执](publication-inverse-fee-parity-and-root-self-response-2026-10-12.json)。

原始目标保持不变：原三维最近邻临界自由零场 Ising 的磁化场，以一个固定归一化和一个固定 \(\Delta_\sigma\in(1/2,1)\)，在所有正实网格尺度 \(a\downarrow0\) 上无须抽子列地收敛到唯一实 \(\mathcal S'\) 场；同时取得所有实 Schwartz 混合矩、同一极限场的非高斯性、含聚类的标量 OS 性质、分离点光滑相关核与两点归一化，以及包含特殊共形变换的有限 admissible Möbius 协变。有限图恒等式、条件预测估计、来源审票或路径归约均不替代这些原模型输入。

本批开始时只读核对 main **1804f7e859f8b826ba9716b6400ff9e972ef1d8d**：本 unit 1,608 个既有文件与已闭合基线一致，其他 unit 有 26 个叶文件变化。P64 的四个 canonical 对象、WB 的五个 canonical 对象均仍与固定来源提交 **138771bd0623311841c4b16b6e0436b8aa64bab5** 的 blob 一致。这里只对这九件做了最新树身份核对，不声称重新全文审查了所有并行 unit 的新增内容。

所有 unit 地位平等；下文依对象的假设、证明和实际来源判断。新的来源准备冻结均晚于 IFM、RPC、QSR 候选冻结，不作为它们此前形成或独审的回填输入。

## 2. 必须公开更正的上一批汇总措辞

上一批 root 汇总 LF45 写了“再依次释放 cap 与截断”。IFM 正文 IFM13 的完整证明明确区分两种解析截断与实际实验 cap：先 \(N\to\infty\)（查询指标截断），再 \(M\to\infty\)（\(D\wedge M\) 截断），**同一个 admitted finite cap 始终固定**。[IFM 原文](../input/inverse-fee-parity-and-root-self-response/ifm/inverse-fk-mass-moment-control-of-actual-attachment-fees.md)

**/root/explore_occupation** 于本轮 13:00:24 UTC 开始的 IFM／AFN 重读中发现该范围措辞，并明确撤回其先前受限文案核读中对这一句的“未发现问题”判断。root 随后定点亲读 IFM LF120–138 和已发布汇总 LF36–52，确认需要更正。这不是 IFM 冻结证明的错误；冻结作者稿、独审与作者接收均保持原样，数学 PASS 不变。

本批仅在[上一研究汇总](continuation-inverse-fee-parity-and-root-self-response-2026-10-12.md)中把该句改成“先令 \(N\to\infty\)、后令 \(M\to\infty\)；实际实验的有限 cap 始终固定”。已发布的完整旧正文另存为[历史副本](../input/weak-observation-and-blue-association-interfaces/history/previous-research-report-before-query-horizon-wording-correction.md)，原提交以及此前核读记录保留。历史文案确认不会被重新描述为没有漏检；本次不增加候选证明修补或审票。

## 3. P64：保留观测强度的池内预测上界

直接读域为 [P64 主文](../input/weak-observation-and-blue-association-interfaces/p64/sources/p64-main.md) QPE1–QPE22、[完整审查](../input/weak-observation-and-blue-association-interfaces/p64/sources/p64-review.md)、[作者来源账](../input/weak-observation-and-blue-association-interfaces/p64/sources/p64-author-source.json)和[采用账](../input/weak-observation-and-blue-association-interfaces/p64/sources/p64-adoption.json)。四件正文共 852 LF，root 都已实际全文亲读，且用自己重新取得的固定提交整件 UTF-8 返回值绑定。来源准备、账本和冻结也全部读完；见[接收说明](../input/weak-observation-and-blue-association-interfaces/p64/source-preparation.md)。

### 3.1 同一实际实验、选择权重与分母

P64 从原有序双 prior 实验出发：第一份为双源 current，第二份为 vacuum current；完成后的整数、四个物理 marks、原 \(\beta/E\)（保留被查询的零端点及生成点 \(a\)）都在 precolor 记录中。允许 \(0\le j\le B\) 对这个完成记录可测，但不能依赖后来生成的颜色、自旋符号或高斯噪声。它使用同一个物理核扩张 \(\bar P\)。

令 \(X=W_E/\lambda_B\)、\(j_L=j1_{\{X\le L\}}\)、\(m_L=E_Pj_L\)，并以有限测度 \(F_L=j_L\bar P\) 定义池内预测。两个 replica 的通道均为单位噪声，
\[
 Y_z^{(i)}=\sqrt{\alpha w_z/\lambda_B}\,\sigma_z^{(i)}+Z_z^{(i)},\qquad
 \mathcal O=\sigma(\beta,Y_E^{(1)},Y_E^{(2)}).
\]
对 \(U=M_w^{(1)}M_w^{(2)}/V\)，其未归一化预测能量为
\[
 \mathcal E_{j,L}(\alpha)
 =\int\!\left(E_{F_L/m_L}[U\mid\mathcal O]\right)^2dF_L ,
\]
零质量时按来源定义为零。若改用概率能量，须再除以真正的 \(m_L\)；完成记录 \(j\) 本身不必由原 observer 看见。

主文的 \(\rho\)-偏置出现在隐藏原 marks／currents 后的特定输出边缘；不能把它解释为完整原实验或实际选中测度。它与下面 WB 使用的 disagreement 自旋 \(q\) 也不是同一个对象。

### 3.2 QPE7 实际提供了什么

按 P64 的基准图变量，写 \(r_C=W_C^2/V\)、\(\rho=\sum_Cr_C\)、\(d=\sum_Cq_Cr_C\)、\(T_4=\sum_Cr_C^2\)，则
\[
 s=E d^2=\delta+\upsilon,\qquad
 t=E T_4=\delta+\tfrac32\upsilon,\qquad
 \upsilon=\operatorname{Var}(\rho),\qquad s\le t\le\tfrac32s .
\]
这里的期望是 P64 指定的基准边缘，不能换成 \(jP\)。令 \(f(0)=0\)、\(f(x)=x[1+2\log(96/x)]\)，QPE7 给出
\[
 \boxed{\;
 \mathcal E_{j,L}(\alpha)
 \le B\alpha^2L^2(1+2\sqrt3)^2 f(s)
 \quad(\alpha\ge0).\;}
\]
对于固定 \(B,L\)，如果**同一族**确有 \(s_R\to0\)，则任何正的 \(\alpha_R\) 序列都满足 \(\mathcal E_{j,L}(\alpha_R)/\alpha_R^2\to0\)。若 \(B,L\) 随 \(R\) 改变，须保留 \(B_RL_R^2f(s_R)\)；概率归一化还须保留 \(m_{R,L}^{-1}\)。

其证明分别为对角项和异分量项采用不同的上界信息域：前者保留两个独立全局符号的观测成本，后者才额外暴露相对颜色、完整分量信息；在共同的 \(L^2(F_L)\) 中先用三角不等式。不能先合并两个更大信息域，再假定前者的 \(\alpha^2\) 成本仍自动成立。实际 \(\rho\)-偏置由来源的指数矩与截断论证支付。

### 3.3 尾部与额外观测仍须分开

QPE20 在其原临界通行范围内给 \(E_PX^2\le2/p_{\mathrm D}^2\)，所以固定 \(B,m_0>0\)、\(E_Pj\ge m_0\) 时可选固定 \(L\) 保留正的真实 \(jP\) 质量。QPE21 又控制去掉池大小门后的预测尾部，但这个尾界**没有整体 \(\alpha^2\) 因子**。当 \(\alpha_R\downarrow0\) 时，不能把尾部除以 \(\alpha_R^2\) 后仍直接丢弃。

QPE22 还在其明列的 P63 原临界 all-site probe 输入以及同一正质量、\(s_R\to0\) 族上，给出额外池外观测的正 innovation 证书。本批把它作为 P64 明确列出的带前提结论接收；没有因此新增一次 P63 深层来源阅读或审票。这个结论并未提供原池本身的宏观预测下界，也没有更换原物理核造成矛盾。

最小缺口之一因此十分具体：已有 \(\delta_R\to0\) 的族，还须在**同一实际族**支付 \(\upsilon_R\to0\)。仅有 Binder deficit 崩塌，并不由 P64 的两个恒等式自动给出这个额外输入。

## 4. P64 与本 unit 既有密度的接口

以下是已读合同的范围核对，不是一份新证明。

| 对象 | 可以保留的既有合同 | 不可省掉的核对 |
|---|---|---|
| BCR／RPC 指定 \(j_\chi,j_{\min}\) | 它们的既定奇偶记录可测性满足 P64 的完成记录 precolor 可测性；原双 prior、物理核、\(\beta/E\)、\(\lambda_B,V\) 可以逐项对照。 | 固定 \(B\)、同一族的实际 \(E_Pj\ge m_0\)、新增限制后的质量和 \(\upsilon_R\to0\) 都须单独保留。 |
| AFN／IFM 的完成记录 \(D\) | 原先额外 FK coins 积掉以后得到的 \(D\) 是完成记录的函数；不能仅因依赖整数就把它排除在 P64 外。 | 有界原 score \(w_D\) 不等于实际 attachment 密度 \(j_{w_D}\) 有一个固定上界；已知 \(j_w\le6\xi A\) 不能直接代替 \(B\)。 |
| 逆质量及 pool gate | \(\lambda_M=V/W\) 与 \(\lambda_B\) 的已知比较可以带常数使用。 | \(A/S\)、\(D^{-1}\) 和 \(W_E\) 是不同量；不能把逆门费用尾部直接当作 QPE21 的原池预测尾部。 |
| RPC 的条件权重 | RPC 保留真正的 \(Z=jX1_{\{X\le L\}}\)、\(\Theta=E[Z\mid\mathscr K]\) 及其外部联合积分。 | 即使 \(Z\le BL\)，改用 \(Z\bar P\) 也改变了预测测度；P64 的 \(j\bar P\) 结论不会无条件保持原分母与 observer。 |

来源分别为 [BCR 主文](../input/physical-fk-fees-boundary-colors-and-gate-range/bco/sources/BCR-main.md)、[BCR 完整审查](../input/physical-fk-fees-boundary-colors-and-gate-range/bco/sources/BCR-review.md)、[RPC](../input/inverse-fee-parity-and-root-self-response/rpc/root-parity-connectivity-conditioning-of-selected-boundary-weights.md)、[IFM](../input/inverse-fee-parity-and-root-self-response/ifm/inverse-fk-mass-moment-control-of-actual-attachment-fees.md)和各批既有完整接收记录。较宽的 P64 可测性范围，不会反向扩大 BCR 的原 padding 合同。

## 5. WB：ordinary 两复制法的允许 pins 关联性

本批直接读 [WB 主文](../input/weak-observation-and-blue-association-interfaces/wb/sources/BBA-main.md) WB1–WB23、[完整审查](../input/weak-observation-and-blue-association-interfaces/wb/sources/BBA-review.md)、[作者来源账](../input/weak-observation-and-blue-association-interfaces/wb/sources/BBA-source-ledger.md)、[manifest](../input/weak-observation-and-blue-association-interfaces/wb/sources/BBA-source-manifest.json)及准确抽出的作者冻结、审查回执、作者接收三件。[来源准备](../input/weak-observation-and-blue-association-interfaces/wb/source-preparation.md)明列接收边界。root 对这七件共 1,062 LF 全文亲读；大 formation 包整件作了实际 canonical 字节绑定，但只对其三个 WB 对象及必要 schema 作语义阅读，不声称读完其中其他 SQ／PV 内容。

对有限图上两份独立 ordinary 自由零场铁磁 Ising 自旋 \(\sigma,\sigma'\)，WB 令
\[
 q=(\sigma-\sigma')/2,\qquad t=(\sigma+\sigma')/2,\qquad D=\{q\ne0\}.
\]
在同一非零符号的允许边上使用 \(p_e=1-e^{-4J_e}\) 独立 coins。混合偏序为 \(D\) 增加、\(q\)-边增加、\(t\)-边减少。允许条件是预先固定的有限 membership 以及正概率的有限 **open-edge pins**，两颜色的强制端点相容；不包含 closed-edge pins。

WB6 在这个具体条件法上对两个混合递增的有界测试给非负协方差。WB21 说明只加入一种颜色的 membership／open pins 时的相应方向；同时加入两种相反方向 pins，没有一个自动统一的排序结论。

有限证明保留真实 allocation 权重及其归一化分母：给定 allocation 后两个自由 Ising sector 的耦合是 \(2J\)，开放 pins 转成真实正强度 equality 约束。有限 GKS 插值给分区函数超模性，再结合被钉住的 FK 条件核单调性与全协方差分解。此处没有把观察到的 closed edge 当作删边，也没有给完整未着色图重新涂独立公平颜色。

WB22 的临界通行是原 \(\mathbb Z^3\) 两复制自由态加局部 coins、固定有限正概率 pins、bounded cylinders 及指定单调极限。它不声称随尺度增长 pins 的一致性，也不要求或给出任意无限 allocation 的 \(2\beta_c\) Gibbs 态唯一性。WB23 引用的既有有限 closed-pin 反例与上述允许 pin 定理不冲突；本批未另开那个祖先的全文阅读或新审票。

## 6. WB 与 BCR／BCO：已经识别的外部法，仍未识别的测试类

### 6.1 固定完整根条件后的 ordinary 身份已经支付

这里的 \(\mathscr K\) 必须是**完整**有限根记录：整个 \(K\)、内部两份 current 的全部整数、双零边界和四个物理 marks。只知道 \(K\) 的形状不够。BCR5 与完整 review 明列：在真实受支持的完整 atom 上，外部就是 \(G\setminus K\) 上两份独立且正确归一化的 vacuum currents。

[BCO §2／BCO3 及其证明](../input/physical-fk-fees-boundary-colors-and-gate-range/bco/original-boundary-color-odds-and-cut-budget.md)和[完整审查](../input/physical-fk-fees-boundary-colors-and-gate-range/bco-review/review-original-boundary-color-odds-and-cut-budget.md)进一步识别其原限制物理核的联合图／颜色律：独立 \(\sigma,\tau\sim\mu_{G\setminus K}\)，overlap 为 \(\sigma\tau\)，两副本都沿边同号时以 \(p_2=1-e^{-4J}\) 开边。WB 的 disagreement 恰对应负 overlap 颜色，另一色对应正 overlap。因而**有限固定外图上的 ordinary 身份不是仍缺的假设**。

BCR／BCO 还已经允许把真正 \(\mathscr K\)-可测的 \(Z_\Lambda\) 抽出条件外部积分，再按原 \(P\) 积分。这个已付条件分解没有把整个原双 prior 或全局 \(jP\) 都改成 ordinary 法。根跨边 \(p_1=1-e^{-2J}\) 和 padding \(p_{\mathrm D}=\tanh^2J\) 仍分别保留。

固定 hole 的临界自由体积通行已在 BCR §9、BCO §5 及其审查列出。具体引用 WB22 时仍应逐项识别 fixed-hole 自由体积族、bounded-cylinder 测试和固定 pins 的正概率；WB22 写出的未挖洞标题不能充当随机增长 hole 的一致定理。这是应用域核对，不是重新欠缺有限条件外部法的身份。

### 6.2 distinct pair 和 closed cut 尚不能进入 WB 的测试类

BCR／BCO 所需量同时保留触及根边界、两个**互异完整分量**、质量乘积、颜色或实际 cut 权重。加入一条某色开边可以把原来被计数的两个完整分量合并，原 pair 随之不再是 distinct pair。仅凭每个 summand 非负，不能宣称整个 pair observable 递增。两个颜色的对称和、或未着色图上的 pair 量，也没有由 WB 的混合偏序自动取得统一方向。

BCO 的 cut 选取要求分隔集合是**完整 \(\Omega\)-分量的有限并集**。一个固定集合属于这种并集，就保留了其 cut 上的闭边信息；BCO10 正是用真实 closed-cut 事件计算局部翻色费用。“cut 数不超过固定 \(t\)”并不把它变成 WB 允许的 open／membership pins。随机挑选完整分量及最小 cut，也不等同于预先固定有限 pins。

因此，给定整个 \(\Omega\) 后的真实商图反铁磁颜色律、BCO 的 cut odds 和其归一化分母仍须保留。WB 不会免费消掉这项条件化费用。

### 6.3 当前最小未付量

BCO12 仍保留同一原 \(P\)、指定 \(j\)、原 pool gate 下的真实 distinct boundary-pair 加权量 \(\mathcal U_\Lambda(t)\)。既有下界为
\[
 \mathcal J_\Lambda
 \ge p_{\mathrm D}^2p_1^2\,\ell_J(t)\mathcal U_\Lambda(t),
 \qquad \ell_J(t)=(1+e^{2Jt})^{-1},
\]
且其固定切割质量判据的完整假设和量词仍以 BCO 为准。要从这里得到宏观正响应，仍须支付某个**固定有限 \(t\)** 下实际选中质量的正下界，不能只用 \(E_Pj>0\)，也不能让 \(t\) 随尺度增大后忽略 \(\ell_J(t)\)。

本次接口核对因而精确移动了缺口的位置：固定完整根后的法身份已知；实际选择权重与 distinct pair 质量的联合正性、cut 门，以及所需 observable／pins 的合法识别尚未由 WB 支付。

## 7. 已探索但不升级为新结果的联立方向

**/root/explore_activation** 在 QSR 冻结、审查之后才接触 QSR 主文、账本、冻结，并重读其已掌握的 PPD 主文与完整审查；其角色是后置接口探索，没有参加 QSR 形成或新增审票。它检查了以同一 \(F_L\) 下实际单位噪声 pool witness 的 Cauchy–Schwarz 下界联立 P64 的可能性。

得到的判断是：如果只代入目前 QSR 的自项证书 \(\mathcal J_R^{L_0}\gtrsim(\lambda_BV)^{-1}\)，这个联立给出的 \(f(s_R)\) 底线已经被 P64 原定义中逐点四次质量的平凡贡献支配，没有取得新的有效 Binder／\(\upsilon_R\) 约束。更强的真实 \(\mathcal J_R^{L_0}\) 将来可能使同一接口有用，但不能据当前弱证书声称突破。

这里只按 actor 记录这一探索与不立候选的决定，未收入一份新的已证明命题；root 本批也没有因这份说明新增 PPD 深层全文阅读。P64 与 QSR 的原始冻结字节、来源时间和审票均保持原样。

## 8. 阅读、来源角色与发布边界

P64 接收：root 全读四件 canonical 正文 852 LF、来源准备三件核心 623 LF 及 canonical binding 103 LF；自己的四件整件 UTF-8 返回值与副本逐字符相等。WB 接收：root 全读七件直接正文 1,062 LF、来源准备三件核心 1,606 LF；五件 canonical 整体字节及三件抽取对象均用自己的实际返回值核对。两组来源准备共 27 个冻结文件逐件五身份已校验。

P64 首次主文显示因输出预算发生过截断，实际 connector 全文仍完整缓存；root 重新分段显示并全文读完后才记录完成。WB 的来源准备保存了自身大对象传输的先前尺寸保护及恢复过程；root 没有把大 formation 的整件字节校验说成其中全部语义阅读。上游原始论文的 renderer 限制、不同 PIMS 版本以及旧共同形成角色仍照原来源账保留，均不冒充本批 root 的直接论文阅读。

P64 原有一份明确范围的完整非共同形成审查；WB 也有其明列的完整审查和作者接收，后者公开 reviewer 的旧 GS／SF 接触历史。本 unit 的接收、接口比较与本次汇总更正均不增加它们的票数，也不把来源准备者改列为证明作者。所有 received helper 正文阅读／执行、数学程序、CAS、枚举、模拟、新形式验证均为零；只使用自写的文本、五身份和 Git 树元数据工具。

本批预计选择 32 个文件：27 个冻结来源文件、一个旧汇总历史副本、三个新的或更新的来源报告／账本／ENTRY，以及一个当前旧汇总的定点更正版。其中只有 ENTRY 和上一 root 汇总是已有路径更新；其余路径均新建。正式提交前以实际最新 main 再核对自身基线与完整树，保存其他 unit 的全部变化；正式数量、提交、全量实际 canonical 回读结果以独立发布回执为准。此前 IFM／RPC／QSR 回执发布中发生的一次 create_blob 内部错误及同字节成功重试也在账中如实保留，它不是来源读取失败或新的数学修补。

## 9. 原始问题尚未支付的输入

接续工作仍围绕三个具体对象，而非把上述来源当作完成证明：一是同一真实选中族上的 \(\upsilon_R\) 控制和相应非高斯输入；二是 BCO／RPC 所保留的固定有限 cut、真实条件权重和 distinct boundary-pair 质量的联合正性；三是 IFM 逆门补集、未加权实际成本、残余源条件下的 \(\kappa\) 及第二 allocation。新的不等式若不能落到这些实际积分，就不能消除当前缺口。

即使这些局部通路得到补强，固定 \(\Delta_\sigma\)、全实尺度唯一性、所有 Schwartz 混合矩、OS 聚类以及完整有限共形协变也仍须按原始合同逐项证明。本批没有把任何一项开放的原模型结论改写为已解决。
