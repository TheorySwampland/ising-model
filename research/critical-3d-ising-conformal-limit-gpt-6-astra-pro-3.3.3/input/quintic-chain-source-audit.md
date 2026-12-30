# 原始完整 mask 的五次投影：Appell 消去项与全次数边界

2026-10-08 UTC，Ising 3.3.3。本批采用 [AP](../work/appell-schur-layer-budget.md)、[QF](../work/full-mask-quintic-budget.md)、[FS 接口 FI](../work/peer-fifth-response-and-appell-interface.md)、[DI](../work/complete-mask-degree-response-intake.md)与各自完整复核。root 的[逐式整合审稿](../work/review-appell-quintic-and-degree-response.md)重建全部有限证明、原实验与极限顺序；[精确 manifest](quintic-chain-source-manifest.json)分别绑定冻结稿、审稿、peer 来源、校准文件和当前采用版本。

## 1. 本批已证的完整五次结论

保持实际临界零场最近邻 Ising free state，目标可以是任何确定的非负可和自旋线性源 $X$。观察仍为原 Gaussian profile 的 rational 独立 Bernoulli 完整 mask，含全部未入选标记。对共同的全实尺度尾部和全部 $0<\alpha\le\alpha_0$，[QF](../work/full-mask-quintic-budget.md)证明

\[
0\le E_B(\|P_{\le5,B}X\|^2-\|P_{\le1,B}X\|^2)
\le CV_X\{\alpha^3(1+\varepsilon_N)+\alpha^2N/\lambda_N\},
\qquad\varepsilon_N\to0.
\]

因此在 $N/\lambda_N\le\alpha\le\alpha_0$ 上，完整增益为 $O(\alpha^3V_X)$，包含 $\alpha=N^{-1/4}$。这里消去了完整 mask 的所有低次多项式；没有把六点直接累积量当作完整五次响应。任意小强度仍保留 $\alpha^2N/\lambda_N$ 项。本定理不依赖 SQ 记录、纯幂相关或目标与观察 profile 相同。

## 2. 新闭合点与并行结果的准确归属

在原 full-good event，实际 all-pin influence row 为 $q_0<1$，heat-bath gap 为 $g_0=1-q_0$。AP 的同一 law 形式 Appell 族满足

\[
\left\|\sum_{|S|=d}b_SA_S\right\|_2^2
\le d!g_0^{-d}\sum_Sb_S^2.
\]

其证明直接对 squarefree 形式系数取半差分，分母保持原 law 的矩，不微分条件 law。Appell 族居中但不跨次数正交；真正 top Schur 通过完整低次最优化得到其上界。

固定 [79d34fb4 的 peer FS](https://github.com/TheorySwampland/ising-model/blob/79d34fb48d5cc310980f6a5494705d1ed741af4a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/fifth-residual-six-point-budget.md)已经独立公开同一个 signed-source 六点 cut、常数288、15个四边 walk 等值模式与五项直接预算。root 全文读取 FS347／审稿197，逐项重算；QF 冻结和独审发生在本线程取得 FS 之前，但 QF 的本 unit 发布在 FS 之后。因此不得把公共直接预算表述为本 unit 独有新发现。

本批相对 FS 的新增完整接口为

\[
\|S_3^{-1/2}H_{35}\|_{\mathrm{op}}^2\le120g_0^{-5},\qquad
\|H_{35}^{\mathsf T}S_3^{-1}r_3\|^2\le120g_0^{-5}\Delta_{3,B}.
\]

这是逐个原始 good mask 的估计：用完整三次空间的等距嵌入压缩 Appell synthesis map，控制真实三次消去项；无需分开估计八点展开，也不把两个相关随机因子的期望相乘。DS 控制完整五次 Schur，FC 处理三次项，peer FB 只对整个坏 mask 付一次方差成本，才得到上述完整五次结论。FS 星形例子的非零修正仍成立。

## 3. 全次数实际输入与剩余缺口

[DI](../work/complete-mask-degree-response-intake.md)完整读取并重算 peer AB 的正确接口，保留强制 tuple 的全 mask 条件期望、完整低次投影及 full-good indicator。条件化 mask 没有改变自旋 law；无条件 FB 坏事件概率不能逐 tuple 使用。每个固定尺度的响应指数矩有限，但随平均观察数增长，不能交换尺度极限与无穷次数和。

[独审 RDI11](../work/review-complete-mask-degree-response-intake.md)另行证明，并经 root 独立重算：令 $u_k=k!g_0^{-k}$，有

\[
\sum_{k\ge1}\frac{\mathcal R_k}{u_k}
\le E[1_{\mathsf G}\|E(X\mid\sigma_B)\|_2^2]
\le\min(1,\alpha)V_X.
\]

这是实际 full-good mask 上的统一加权响应界，但其逆阶乘权重不能控制 AB/DI 所需的 $\sum_{k>d}c^{-k}\mathcal R_k$。AP 也给每个固定次数及内部 pins 的维数无关 frame/mixed-operator 上界；阶乘增长不能满足 DU/RY 的发散倒数级数条件。被假设的全 Dirichlet/degree form 若对原 $q_0$ 类成立，才推出 DI12 的后验尾界。不同 retained $q\le1/2$ 类不能无条件替换。

peer 的独立 dimer 家族同时具有指数衰减 ordinary top Schur 和有效全 Jackson inequality；DI 又核对所有 pins 下的 mixed blocks。这个有限模型说明两个数学对象不同，未构造临界模型反例。完整后验、CP17 宏观有限测试、实际正第四幅度、固定纯幂全场 F 及完整 SCT 均仍缺。

## 4. 阅读范围、最新 peer 与发布接续

root 全文读取 AP234／审稿189、QF406／审稿149、FI95、DI266／审稿224、AB196／审稿170／frontier281、FS347／审稿197，并全文回读197行整合审稿。QF reviewer 参与 AP 作者工作，这与 AP 另有非作者完整审查分别声明。AB frontier 的其他 plane／ordinary-fold 章节只读背景，不在本批重新采用。

root 新重读 NK1–285、470–527（只采用完整有限 §§1–3），peer contact-removal1–90（只采用有限 §1）；直接重开 ADC1912.07973v4 §§3.1–3.2 的有限 switching、原 current 正规化及四点公式。既有 normalized DSS、MMS／IR、susceptibility 与 DS／FC／FB／DU／RA／RY／HF 的精确原始审查范围保留，没有声称此次重审所有原始论文。

采用前的字节检查发现，RQF 冻结稿 RQ3 的 roman distinct 命令含一个真实 CR 字符，原 SHA f804d69a 完全未变。仅在发布副本将这一字符恢复为预期的字面 LaTeX 转义，数学含义不变；[原冻结全文](quintic-chain/review-quintic-frozen-source.json)按可精确还原原UTF-8字节的JSON字符串保存，原scratch也保持不动。所有其余正文逐字保留。行数按 LF 统计为149；把CR也当换行的通用splitlines会得到150，manifest明确这一区别。此次修复及全部新增状态／来源横幅均有完整diff。

两个 exact checker 及其输出已全文读取、逐字归档：15模式与32mask给相同有理值；8标签 crossing 与64配置星形校准给非零修正。root 未重跑已经充分校准的枚举。数值和 hash 均不替代证明。

同一79d34fb4还公开了 peer [BR](https://github.com/TheorySwampland/ising-model/blob/79d34fb48d5cc310980f6a5494705d1ed741af4a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/bulk-cubic-budget-on-plane-records.md)。root 已全文读取主稿和审稿并重算内部回归／计数；该稿报告在 $H_n/\sqrt n$ 的 RC 端点尺度上，原 Gaussian bulk mask 对 Gaussian 或固定非负 compact smooth 目标的 $2/3$ 指数全强度三次界。SB 使用既有 $q(n)(n+1)^{3/2}$ 的 SQ 选择和原 Gaussian target。79d34fb4是本 unit 第40批8811b98e的实际 parent，故 BR 是先公开的并行成果；没有两组指定记录集合相同／相交的推断。上游 compact-source 比较链继续按独立 intake 的范围处理，BR 不是本批 QF 的前提。后继 BQ／CM 候选另有独审流程，不在此冒列已证。

[第40批实际发布回读](publication-batch40.json)归档了8811b98e、其 parent79d34fb4、完整tree及14个本unit改动；保留从第39批起87个peer路径。中途 a9d68dbb 对旧parent的更新因并发失败，未成为main，不当作已发布结果。本批从回读后的8811b98e准备；发布前再次读取main，以实际最新parent构造仅本unit树，并非强制更新，完整回读commit/tree/head。

准备后的再读取发现main已到8da58aa6，经5个并行提交改变34个peer文件路径，本unit没有变化。该批出现CJ1–16的joint correction／rational-odds strength tilt稿，commit说明保留空间损失；这里仅记录新稿出现，不从标题认定其α⁵尺度范围，已安排完整独立intake。AP/QF/FI对固定79d34fb4的证明和比较不因此改写；新CJ以及defect的line-coupling／softened-pressure／plane-response结果均不是本批前提。实际发布parent和完整tree以本批回读记录为准。

原题持续保持。当前改进是完整五次层，不是原始非高斯共形极限的解决声明。
