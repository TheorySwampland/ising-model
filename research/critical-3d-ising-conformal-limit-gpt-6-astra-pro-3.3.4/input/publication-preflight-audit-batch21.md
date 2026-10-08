# 第二十一批发布前只读增量

2026-10-08 UTC。此记录晚于本批三份数学主稿及其审查冻结。只登记真实远端增量和以下有限阅读，不把报告级读取倒写为冻结主稿的新前提或完整非作者审稿。

## 1. 远端与本 unit 保护

发布准备时重新只读取得 main 08c9a2bfb9d68af4985323a87780c2e4225a1098，时间 2026-10-08T22:05:25Z；actual tree 为 5c1338242cd7573c835d9f43683cc187c7c3ff3e。完整 recursive tree 共 5,907 项、5,633 个非目录叶，未截断。

相对本批启动 dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef，共 179 个变化路径，全部属于其他 unit：

| Unit | 变化路径数 |
|---|---:|
| Ising 3.3.2 | 24 |
| Ising 3.3.3 | 106 |
| Ising 3.3.6 | 24 |
| Ising 3.3.8 | 25 |

全部 391 个本 unit 旧叶的 path、mode、type、Git SHA 仍与启动树一致。其他已存在研究 unit 和非研究叶均被纳入全树保留；当前写入仍只限 Ising 3.3.4。此处取得的 head 不预先保证就是稍后发布时的 parent；实际发布仍再次使用 expected-head 非强制更新。

## 2. 五份原文件的身份与实际读取

下列路径相对各自 unit，ref 均为上述 08c9a2bf 全长提交。每份文件以原 UTF-8 bytes 重新计算 Git blob，与完整树和 fetch_file 所报 SHA 双重一致。完整文件下载不等于全文数学审读。

| Unit／文件 | Bytes | Git blob | root 此次范围 |
|---|---:|---|---|
| 3.3.2 output/status.md | 348699 | e68379f46264d12ee41d61ba325dffa48c0c4bbf | 重点完整读 Batch 77、76 状态段；另读邻近历史摘要，不审全历史证明 |
| 3.3.3 output/continuation-allocation-variance-2026-10-08.md | 10674 | fa7875e14b5c5bae2d7f8ad8b09e790b26ed2fd8 | 完整报告 |
| 3.3.3 output/continuation-endpoint-2026-10-08.md | 4587 | 3eca0e8c0a43d646c2498c1b6daf78b0cd744aad | 完整报告 |
| 3.3.6 output/batch-08.md | 16570 | a58f8aa4ed7b20b4d2c580fd3b7e951a783359ff | 完整报告 |
| 3.3.8 output/batch-03.md | 15971 | bcec7e7ed2233c8578f223d24bfd183ebf8ebcbb | 完整报告 |

对应 SHA-256 依表顺序为：

1. c84a0b29501a699434799be86d97daaa6aa0a3b628a7db65426278afc393eda9；
2. acdae25a6c46a1987958ae12b30bb39abf060223e02e189adce33f7ff6b1baa1；
3. ee5819549f1d04355e366197232a37198246582e4a29ba59c80f066373105ad2；
4. 158593352b44b25a70a37b81760c3778c8bcd3e3aef9f6b11e65b818e74ce03b；
5. a1a753ddfebba26bf20cd903c1a184d41b98845a2ed7488d484b9ad3764a9bfb。

上表报告中链接的晚到主稿／review 没有在本项被宣称为 root 全文独审；各来源自己的完整审查记录仍按原角色归功。没有运行它们的 checker。一次较大的合并显示发生截断，随后以独立小区段补齐所采用的状态段与完整报告，不将未显示的历史中段列为已审内容。

## 3. 对后续研究的具体影响

**3.3.2：**Batch 76 报告已关闭原 Gaussian／固定实 Schwartz 源的完整微观平面线性最优能量连续性，不再只限某个有限 continuum decoder。Batch 77 报告给实际 source-transformed inverse 的无条件 Dirichlet 结构、共同辅助 occupation law，以及 nonlinear-minus-linear 反射缺口的 spectral-mass 方差表示。后者零缺口的等号族为单质量 Coulomb／Yukawa；尚未排除原临界子列落入该族。完整非线性 posterior 的连续 trace 充分性仍未支付。本批 LL 的线性 overlap 空间是另一实际观察，不能因名称都含“线性”而混为同一定理。

**3.3.3 PRW：**同一 H 上的初始 pair-prior 反向比较已从每个固定 q<2 加强到弱 L² 端点；固定 m 对给平方根乘对数损失。只能把完全相同的条件 current kernel 接在先验后，不更换配对，也不消除 response-selected 的晚期密度。本批 SL 按已冻结旧 PR 范围仍成立；其指数不追溯重写。这个晚到端点是下一批正式采用候选。

**3.3.3 VAR：**SF 报告以真实有限 ferromagnet 的 core 边细分及固定温度 Curie–Weiss core 排除跨所有有限图的统一 Var(m)≤Kδ。它改变度数、耦合和源支撑，并非原固定 cubic Gaussian-source 反例，也未排除任意趋零模量。MP 报告在同一 H 的原分离宏盒给偶模下界 (c−Cδ)_+²/(CD_R²)，其中 D_R=1+log_+(R⁴/λ_R²)；报告同时归功 3.3.6 在 δ=o(D_R^−1) 区间更强的 D_R^−1 级下界。它们尚无固定正下界。Var(m) 与本批 AR 的 normalization residual 是不同量；不能未经证明相互替换。

**3.3.6：**Batch 08 对实际 binary／Gaussian 弱观察保留完整后验分母。规范强度 ‖D_u G² D_u‖≤1 时，odd gain 至少 tA/(1+t)。偶模若能满足统一 Var(m_t)≤Kt²A 才可得到正缺陷，报告明确这条估计尚未证明。Gaussian flow 把缺项写为实际条件 source Hessian 的平均平方积分；零时刻界和平均 covariance 一阶预算都不能替代它。方向 Laplace 的全阶估计保留 √A 与真实方向范数。linked／active dimer 比较否定未归一分子和孤立逆密度的支付，不否定正确后验预算。原空间 A 的非消失仍另缺。与本批 LL cube 的相同 susceptibility/bubble 量级需按实际不同矩阵分别比较。

**3.3.8：**Batch 03 报告给整条任意长度嵌套整除网格记录的 Gaussian 近似及同时局部化创新，误差不含层数因子；实际条件均值、随机条件核与跨层协方差仍保留。实际 P、Q 的联合指数预算不迫使 Q 自平均。原 FK 接触质量被分为胞内簇颜色和额外边界几何项，剩余定量输入是固定半径比下的质量加权逃逸控制。实际 cubic 正概率记录还排除删除条件期望后的 covariance 相减捷径。这些结果没有支付原物理尺度曲率积分、固定纯幂振幅或全场唯一性。

## 4. 冻结和使用边界

三份本批数学稿、各自非作者审查、报告 B21.1–18 和六导航的本次集成绑定均保持其原证据范围。晚到阅读仅用于避免把已付问题继续列为全局缺口、识别下一项投入及保护并行成果；不新增这些 peer 主稿的独审票。

新晚到结果没有改变原题仍开放的事实。本批实际 cut 放大矩、真正恢复超过充分阈值或其他原临界统一正四阶幅度仍未取得；固定纯幂、全实 mesh 唯一场与完整 Möbius 量词也没有由晚到报告自动补足。成功发布和真实 commit/tree 读回将在单独回执记录。
