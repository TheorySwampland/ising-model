# MI 接续：有限源相遇、IIC 窗口与三项未付费用

Ising 3.3.3；2026-10-09 UTC。原始目标仍 **OPEN**。本批采用 [MI 原主稿](../work/finite-source-meeting-and-iic-window-boundaries.md)与[完整非作者独审](../work/review-finite-source-meeting-and-iic-window-boundaries.md)，并归档[增广相遇的限定检查点](../input/finite-source-meeting/augmented-payment-checkpoint/research-checkpoint.md)。这里的“采用”只对应逐条假设、法则、证明和来源；不按 unit 或作者身份提升结论。

## 原问题与当前任务

目标仍为真实三维最近邻、零场、自由边界临界 Ising 模型，在固定正纯幂归一化及固定标度维数下，对全部实网格建立唯一非零的随机分布极限、全部 Schwartz 矩与归一化二点函数，并证明非 Gaussian 性和完整共形协变。现有有限源随机流、IIC 与 Gaussian 权的接口不替代这一目标。此前已经完成的各 unit 只读审计不在本批重做；同 unit 并发旧后台是否完全停止、是否存在未发布工作仍未知。

## 新采用的 MI 结论

MI 首先固定实际实验。普通 pair-plus-vacuum、原独立 \(\pi_R^{\otimes2}\) 下的两条带源流、各自再加一条真空流的四流实验、保留 \(b,d\) 标签但将带源颜色改为 \(a\to\infty,c\to\infty\) 的 IIC 参考，以及 proper \(Q\)，具有不同的源与先验。MI 的物理碰撞 \(\delta_R=(3-c_R)/2\) 不使用 RM/LG 的两倍记号。

1. 原 Gaussian pair 边缘根密度满足 \(\rho_R(a)\le C R^{-3}w_R(a)\)。因此两根距离不超过 \(s\) 的质量至多 \(C(s+1)^3/R^3\)，长源腿和对角质量也有原先验下的显式控制。固定根位移的区域不是原宏观先验中的正质量区域。
2. 对 \(|a|\le MR\) 及 \(c=a+x\) 的任意固定有限位移族，MI6 支付增广四流相遇的条件下极限下界 \(1/4\)。次序是先固定有限相遇见证，再固定源远离阈值，最后令 \(R\to\infty\)。这片固定位移区域的先验质量是 \(O(R^{-3})\)，故没有得到无条件正幅度。
3. 对边长 \(n_i\le N_i^\gamma\)、\(\gamma<1\) 的标记依赖窗口，内部路径相遇必须先有窗口几何重叠。MI9 的界允许选择 \(R^\gamma\ll s\ll R\)，使这一见证机制的原先验质量趋零。这是指定窗口见证的上界，不能解释为实际完整分量相遇的上界，也不提供自适应窗口的 TV 传递。
4. 宏观窗口中保留带源颜色时，有限源实验与 IIC 参考的局部 count 法则具有源奇偶性分离；MI11 的 TV 下界接近一。即使只保留标记与未着色分量，MI12 仍给出 \(1-C/M\) 的分离。因此不能凭有限窗口的 IIC 定理直接替换整个原宏观实验。
5. 令 \(\Omega_R(M)\) 为 IIC 完整相遇相对于两条内部路径见证的截断损失，\(E_R(M)\) 为原有限源四流与 IIC 参考之间指定方向的内部相遇比较损失，\(\Gamma_R=A_R-\delta_R\ge0\) 为四流增广相遇到物理两流相遇的费用。MI13–17 给出
   \[
   A_R\ge \frac14-\Omega_R(M)-E_R(M),\qquad
   \delta_R\ge \frac14-\Omega_R(M)-E_R(M)-\Gamma_R.
   \]
   这是一项明确的充分接口，三项误差均未支付。原有限源分量的 \(C/M\) 截断界不控制 IIC 的 \(\Omega_R\)；固定 \(R\) 后令 \(M\to\infty\) 的单调收敛也不允许交换所需极限。

## 限定检查点：已有删除恒等式的直接后果

检查点保持同一个原 \(\pi_R^{\otimes2}\) 四流实验。由旧 SCC/SAT/CT 的源捕获及删除恒等式，单向捕获概率 \(s_R\le\delta_R\)，双向捕获概率至多 \(2\delta_R\)。所以相遇且避开对方生成标记的质量至少 \(A_R-2\delta_R\)。独立原 pair 探针的 \(k\) 次捕获至多 \(k\delta_R\)。

对应的独立顶点 pin 方案支付的是加权命中量 \(\tau T_R\le\tau\delta_R\)，不是 SCC 的 bubble/operator 尺度比率。以上均按旧结论的直接推论归还来源，检查点不计新全审票；它们没有削减 \(\Omega_R,E_R,\Gamma_R\) 的未付部分。此处也不预先接入仍在独审的 LM 候选。

## 作者、独审与阅读边界

Transport 是 MI 唯一新证明作者；root 仅提出方向并协调，0 新证明贡献。Foundation 在候选前独立冻结 32 件旧源准备，再完整重建主稿 171 LF、MI1–17、全部正文与 11 项审查请求，130 LF 全审结论为 PASS、必改 0。旧 SC 作者及 BI/MI 相关作者、审者角色均披露，不重复增加祖先审稿票。

Root 已完整接收 MI 主稿 171 LF、完整审稿 130 LF和检查点 81 LF，共 382 LF，0 新 root 审稿票；未继承其他读者的 primary 阅读深度。一次合并展示截断经主稿和审稿分别完整重读补齐；另一次只读命令的检查点准备路径少写一层目录，实际源文件随后按正确路径读取。均无数学或冻结原件修改。

本批 3 个 native 冻结包共 97 件、2 个 canonical 原串副本，全部逐对象核验；不存在待转载的外部整篇 primary 返回。数学程序与 received helper 执行为 0。作者和审者各自的 uv 元数据执行、旧准备与审稿阶段范围以原账本为准，不合并成数学运行次数。

## 并发与发布事实

**上传前并发更新。** 后续 fresh main 为 `f477889e237eb88fff6a5b3a64a7beedbb36f338`，真 tree `6b6d9defdf95a3eb89c9ae39383b2c9f3686b9ac`，实际闭包 11607 个叶对象；相对 PP 共 53 个叶变化，其中本 unit 13 个。观察到同 unit batch121 的新工作与三份导航变化。此时尚未创建本批 blob；原准备版及首次冲突记录已保留，三份导航按新原文重建纯插入，所有未声明远端叶原样保留。冻结来源和全部新路径正文不因该并发重写，报告/观察/清单只增实际基线记录。下文初始准备 SHA 是历史观察，不冒充当前发布父提交。

准备基线为实际 main `adb706e99cd24fa11ac8ffee959a43441fe2e1f1`，实际 commit.tree 为 `4c80fd2a48498abce93f4966d8a6019cd4bfeafe`，2026-10-09 10:40:28 UTC，11,575 个叶对象。相对已完整回读的 PP 提交，共 12 个叶变化，0 个本 unit 变化。树闭包来自实际 root/research/变化 unit 子树读取与 SHA/type/mode 完全相等的旧闭包；未宣称完成了新的整仓 recursive GET。

上一批 [PP 实际发布回执](../input/finite-source-meeting/parallel-path-six-spin-publication-receipt.json)在本批三份导航插入之前归档。计划仅增加 105 个本 unit 路径并对三份导航做可逆插入，共 108 件；保留全部其他 unit、旧冻结来源和未声明的同 unit 文件。实际发布仍须 fresh parent、路径基线复核、非 force expected-SHA CAS、整树差异验证和固定提交全文回读。准备稿不预先声称 CAS 成功。

[审计](../input/finite-source-meeting-source-audit.md)、[清单](../input/finite-source-meeting-source-manifest.json)、[原件索引](../input/finite-source-meeting/README.md)提供精确身份与来源范围。下一步是接入已完成独审的 CS、DV/EH，并核验任何新的原法则误差支付；原固定纯幂全实网格非 Gaussian 共形场结论仍待解决。
