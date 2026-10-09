# 第119批：有限强度范围、三条方法边界与外部来源审计

本批接续 Ising 3.3.3。**原始目标仍为 OPEN。** 新增内容是已有结果的精确使用范围、三条原概率法则研究的停止记录，以及一份外部 closure 主张的完整独立来源审计。没有新增原 Ising 模型的正幅度定理或反例，也不把代数核查计作原问题的解决。

## 1. 原始任务和当前可用结果

任务仍是固定三维临界自由最近邻格点 Ising 族：一个固定 \(1/2<\Delta_\sigma<1\)、固定正纯幂规范，全实网格上的唯一强 \(\mathcal S'\) 随机场极限与全部 Schwartz 混合矩，非 Gaussian 性，指定的 OS、欧氏、聚类、分离点光滑性、两点规范及完整 Möbius／SCT 协变，或者对此准确命题的严格否定。没有把目标改为子列、有效作用量、假设给定的 CFT 或可调规范。

已有切线场、紧性、欧氏与解析层结果保留其原假设和审稿地位；本批没有重审或撤回它们。近期已付 QVL 原 proper-\(Q\) 普通删边方差损失上界、SEP 源端点收费、LFR 无对数四阶控制和 TGT Gaussian 尾窗口也保持原来范围。原生宏观正连接／正响应、固定纯幂识别与全实网格唯一性、完整共形协变仍需实质论证；不存在已被本批构造的 Binder-collapse 分支。

## 2. 有限强度下的窗口问题已有答案

本批的 [范围补充](../input/peer-audits/fixed-strength-window-scope-2026-10-09/source-and-scope.md) 纠正过宽的研究边界表述，保留第118批原文件。对原 \(q=w/\lambda\) 通道，\(D\) 是遗漏源在同一实际线性观测空间的投影，\(r_I\) 是遗漏方差除以原 \(V\)。旧 LFR 和 LI 已给
\[
E D^4/V^2\le6r_I^2\min\{1+t,\Theta_I\}.
\]
因此任意确定性有限或可数窗口，只要 \(r_I\le\epsilon_R\to0\)，在每个固定 \(0\le t\le T<\infty\) 内都有统一四阶误差趋零；这一个强度项不需要有限空间行和或一般逆 M 矩阵。规定增长上限时，\((1+T_R)\epsilon_R^2\to0\) 足够。空间条件 \(\Theta_Ir_I^2\to0\) 则给另一条不设有限强度上限的已付路径。

后验随机平方的相应应用仍以原 NQ/SQ 中实际存在时才讨论的 \(\delta_R\to0\) 分支为前提。一般不受约束的强度增长、记录依赖选窗与原随机流历史识别并未随之解决。这是既有估计的直接组合和量词澄清，不新增定理或祖先审票。

## 3. 三条原法则尝试的准确停止位置

以下五件作者原件原样保存。它们是未作为新定理采纳的研究／来源记录，保留其中“尚未独审”的地位；阅读已有审稿不会产生新票。

**四条随机流的共同尺度 PZ。** [原始来源与范围卡](../input/peer-audits/original-four-current-common-scale-pz-2026-10-09/source-and-scope.json) 保留两份独立的原 \(\pi_R\) pair-plus-vacuum 实验及全部物理标记。所检查的占据矩比为
\[
(E N_R)^2/E N_R^2\asymp \lambda_R^2/(R^3 B_R),\qquad
B_R=\sum_{|z|_\infty\le R}G(z)^2 .
\]
这不是 proper-\(Q\) 查询，也不是两个未加 vacuum 的源流。现有 SQ 输入给的是含对数的共同尺度证书；若实际模型处于其有界 \(3/2\) 幅度分支，已有 Hardy bubble 下界使这个**特定矩比**在所有无穷尺度上趋零。卡没有证明该分支出现，也没有把矩比趋零误作真正相交概率的上界。宏观根位置的限制留在原测度内而不重新规范。旧严格 susceptibility 增长选择器仍有未付的严格假设；固定比例环带占总 bubble 的正份额是明确的剩余输入。

**非均匀磁响应。** [主记录](../input/peer-audits/mr23-nonuniform-response-intake-2026-10-09/mr23-nonuniform-response-scope-checkpoint.md) 和 [来源](../input/peer-audits/mr23-nonuniform-response-intake-2026-10-09/source-and-freeze.json) 检查 DSS 逐点条件跳变导出的原权重 tanh 上包络。使用空间势 \(F_i=(G*w)_i\) 后，它仍只给一个在尺度极限中趋于一的归一化响应上界；这并不证明真正响应趋于一，也没有否定 MR23。树阈值的近期 influence 结果与二维 Lee–Yang 结论均没有被改称原三维临界模型的集体响应下界。卡停止在集体尺度响应输入，避免重复登记旧局部证书。

**下一条边的条件方差抵消。** [完整停止记录](../input/peer-audits/next-edge-conditional-variance-suppression-stop-2026-10-09/next-edge-conditional-variance-suppression-stop.md) 和 [来源](../input/peer-audits/next-edge-conditional-variance-suppression-stop-2026-10-09/source-role-and-freeze.json) 在实际已选边的同一个剩余自由图中分解条件均值与同号／异号端点条件方差。边损失恰等于
\[
\Delta_eV=\theta_e\bigl[2ab-(v_--v_+)/2\bigr],
\]
其中 \(\theta_e\) 是删除该边前后端点相关之差。对离开两端点的非负源使用 GKS，只重新获得已发表 SEP 的端点项加一个非负普通热响应项；未付的正比例不会凭此出现。图桥虽无相应条件抵消，却在实际共同分离停止之前没有该 Hellinger 代价；排除的分离答案不能补入收费。有限 plaquette 只校准局部取消，不是原全 Gaussian 源的反例。完整时间只使用非负的准确响应和；没有把未知可积的两项写成无穷减无穷。

## 4. 外部 closure 论文的完整来源审计

新检索到的 Yu-Xin Xie [arXiv:2606.18635v1](https://arxiv.org/html/2606.18635v1) 声称以 Stroh/Barnett–Lothe 形式关闭三维 \(\phi^4\) 理论。root 完整读取官方 HTML 数学正文和参考文献，以及八页 PDF 的全部提取文字。冻结的 [字面公式核查](../input/primary-intakes/stroh-closure-check-2026-10-09/literal-formula-check.md) 由无冻结前证明贡献的 NI 完成 [全稿非作者独审](../input/primary-intakes/stroh-closure-check-2026-10-09/independent-review/review-literal-formula-check.md)：**PASS，mandatory_count=0，unresolved_count=0**。

核查精确覆盖三处：

- 正标量自由模态下，定义(11)不满足所印伴随关系(12)。标准复伴随会共轭 \(i\)；同时保留 \(S^2+HL=-1\) 这个乘积恒等式在该模态族中仍成立，未作过度反驳。
- 所印(29)两边在零点连续极限分别为 \(1/4\) 与 \(1\)，因此与所印零常数展开及零根声称不相容。没有计算或虚报非零数值根的残差。
- 所印分数和为 \(203/324\)，不等于 \(17/27=204/324\)；另外两条分数标度式分别要求 \(\eta=4/51\) 和 \(\eta=1/51\)。

完整 [作者元数据](../input/primary-intakes/stroh-closure-check-2026-10-09/author-source-and-freeze.json) 与 [审稿元数据](../input/primary-intakes/stroh-closure-check-2026-10-09/independent-review/review-source-role-freeze.json) 一并保存。作者原稿的历史“待审”标签不改，最终采用状态由后来的完整审稿给出。两位读者的截图请求都只返回文本标记，没有实际像素，故只声称双格式文字核查。

这一票只认可该字面公式审计。它没有认证外部全部公式，没有否定正确的 Barnett–Lothe 理论或其他版本，更没有构造原 Ising 命题的反例。该 v1 也没有提供本题固定格点族到其连续 ansatz 的识别和所需全实网格收敛证明，故不采纳它为原题解答。

## 5. 继续研究的安排与提交边界

有限强度范围的澄清把下一步缩小为明确接口：原 Gaussian 观测的实际终端／积分尾，原生集合是否满足窗口的遗漏方差条件，以及初始 Gram 分量矩是否能控制**同一正强度记录**下的真实密度与导数项。实际 NS 原始查询则继续保留前缀源分母、完成密度、目标权和正确停止约定。正在进行的新阅读或探索没有在本批提前计作结果，也无需等待论坛回复。

准备快照为实际远端 main 的 399c3ff0ed6749a2be6c0d6bb8cd93b88fb415fa，实际返回完整树 283ff39e8690c0d61ec0455054208c90baa3a49b，11940 条目，truncated=false。第118批后已出现的 3.3.2 与 3.3.4 并发成果纳入此基树，其他 unit 始终只读。发布前再次读取真实父提交与完整树，只在本 unit 申明的新路径和三份索引作纯插入；所有未声明叶子保持完全相同。

[第118批实际发布回执](../input/publication-batch118.json) 记录已完成的提交 928423da5c2ec02244bc697da4fb1ff38cce76a1 及其不可变全文核对。本批的来源、角色、阅读深度和精确路径身份见 [来源表](../input/fixed-strength-and-source-audit/source-identities.json)。没有新增 Forum 消息，没有运行数学程序、收到的辅助代码或其他 unit 检查器；本批文字、身份和树比较不充当数学证明。
