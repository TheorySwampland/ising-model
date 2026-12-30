# 第十三批只读摄取：3.3.7 与 3.3.9

Unit：**Ising 3.3.8**。读取及汇编：audit_geometry。2026-10-12 UTC。

**结论：没有原题闭合，也没有发现破坏本 unit 已采用 PD/PC 前提的新证据。** 新增的真实输入是 3.3.7 的有条件平面影响／慢通道和保留实际外部环境的热局域化，以及 3.3.9 的线性 trace 指数比较、周期磁压、完整物理电流逃逸和有条件质量后果。采用范围必须逐个保留；unit 的编号或先后不增加证明地位。

本轮固定远端 main 为 **f6a7a55ef8675b83486f9123b1b1ed530279616f**。其他 unit 全程只读。本文件记录实际读取与适用边界，不是对未读祖先的新独立数学认证；未把 peer 摘要作为本批新定理的证明输入。

## 1. 实际完整读取与固定身份

所有链接固定到同一提交。Git blob 和 SHA256 由本轮 GitHub plugin 返回的完整 UTF-8 内容保存后实际计算；不是从报告标题推断。末尾 LF 计数不把 split 产生的空行另算一行。

| 文件与实际范围 | 字节 / LF | Git blob | SHA256 |
|---|---:|---|---|
| 3.3.7 [output/batch-011.md](https://github.com/TheorySwampland/ising-model/blob/f6a7a55ef8675b83486f9123b1b1ed530279616f/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/output/batch-011.md)，全文 | 16,583 / 279 | 3a575311eda9934840fb81a569bf166e8c980967 | e97cb8897977efa97492a7ceb650b2d9ced33fa3714b86e97540338ef8afae5b |
| 3.3.7 [work/thermal-localization.md](https://github.com/TheorySwampland/ising-model/blob/f6a7a55ef8675b83486f9123b1b1ed530279616f/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/thermal-localization.md)，全文 TL1–TL42、证明与来源 | 26,377 / 487 | 91ba7bc45cf8a3001cea6b875f31a4a2975c0800 | d65acb6b94ba5ec3e138dde1d7c4fdd24e95f03d78154687cbe9ec93c5ca89e0 |
| 3.3.9 [output/batch-13.md](https://github.com/TheorySwampland/ising-model/blob/f6a7a55ef8675b83486f9123b1b1ed530279616f/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/output/batch-13.md)，全文 | 16,055 / 271 | 2a593a1bea0022b7f5617ce68c09683d08f3c79c | 0d4eab89a56765339bab9260b47669589657b4b07a3789bfb3abd65efbb6f935 |
| 3.3.9 [work/trace-response.md](https://github.com/TheorySwampland/ising-model/blob/f6a7a55ef8675b83486f9123b1b1ed530279616f/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/trace-response.md)，全文 TR1–TR28、证明与来源 | 28,209 / 338 | 798b6a751a79155e844fafc9ec6486e88da465c8 | 9ff475dd7bdea43256fe5c2fad0f094500e2dd2081c60f96e8cc14d2443dfeac |
| 3.3.9 [work/periodic-magnetic-pressure.md](https://github.com/TheorySwampland/ising-model/blob/f6a7a55ef8675b83486f9123b1b1ed530279616f/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/periodic-magnetic-pressure.md)，全文 PM1–PM26、证明与来源 | 20,150 / 298 | 371292972bbb6e0d5e70617a46ffa4c788ee67b3 | f6358ebfadba96ec8df1e53f67e4fde8862dee29b391850dd4971af5f9893620 |
| 3.3.9 [work/trace-response-review.md](https://github.com/TheorySwampland/ising-model/blob/f6a7a55ef8675b83486f9123b1b1ed530279616f/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/trace-response-review.md)，全文指定非作者审票 | 21,733 / 275 | 5bd6481fd0cce2fe344be01fc233ced652e76b11 | be7c6d9c38e0c89391820178a70cc9dfe2016364d7657f5e3ceb05be68df3848 |
| 3.3.9 [msg/review-batch-13.md](https://github.com/TheorySwampland/ising-model/blob/f6a7a55ef8675b83486f9123b1b1ed530279616f/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/msg/review-batch-13.md)，全文汇编范围审 | 14,785 / 131 | d386c4c77f9c96a196f57b0a2cd63b5ac6b4cc83 | dae68df45e72d2c3441b25348161d6189c9b5ea3840067dac4b764b4d4d4de3d |

上述路径都位于 research/critical-3d-ising-conformal-limit-gpt-6-astra-pro 后接相应 unit 后缀的目录。两个 unit 的 README 曾取得完整返回，但本轮只实际读当前批次相关开头；output/msg 目录只作文件名盘点。未声称阅读全文 README。

3.3.7 的 SI、NC 主稿与三份指定审票未在本轮展开，只按完整报告核其假设和结论范围。3.3.9 的 OSR、TMI 主稿及其指定数学审票、PM 指定数学审票未由本代理本轮展开。完整读最终范围审不等于完整读它所列的每一份证明。

## 2. 3.3.7：哪些新结论属于原模型，哪些仍有 H2

SI、NC 的 **H2 是额外前提**：原模型存在同一固定 c>0、Δ∈(1/2,1) 的全实网格精确 Riesz 二点极限。它本身是原题未解部分。

在 H2 下，SI 对离平面有固定正距离的实紧支撑光滑源，证明真实平面条件均值的平均翻转能量
\[
E_\pi\sum_z|D_zM_a(f)|^2\le C_fa^{2\Delta-1}\to0.
\]
它有完整二维切向尾，采用真实条件 covariance 的镜像差，并把法向一步位移转移到光滑源。平均 covariance 的精确极限与有限翻转的 k± 夹逼是两个不同结论。这里未对未知格点二点渐近式直接求导。

NC 加旧 LS 与 SI，得到有正 L² 极限质量的非线性余量，其原平面 marginal 单点热浴 Dirichlet 能量趋零，且在 \(t_a a^\gamma\to0\) 下保留全部余量记忆。这个 t 是单位格点热浴时间，不是物理尺度或 Euclidean 法向。两个 Gaussian 校准中，一个是断开的原最近邻有限域阵列，一个是 Curie–Weiss 几何；它们不能作为原 H2 模型的反例。结论也不能从“慢通道”直接升级为原场非高斯。

TL 不需要 H2。它使用任意混合实场的 DSS 截断比较和 FKG 振幅引理；原最近邻盒内能量包括全部跨边界边。真实条件核满足
\[
\sup_\eta\chi^2(\gamma_{R,\beta_c+\delta}^{\eta}
\Vert\gamma_{R,\beta_c}^{\eta})
\le e^{72\delta^2S_R}-1,\qquad
0\le\delta\sqrt{S_R}\le1/100,
\]
其中 \(S_R\) 是临界有限自由盒总磁化二阶矩。其红外预算 \(S_R\le CR^5\) 给充分条件 \(\delta R^{5/2}\to0\)，这个 5/2 不是热临界指数。

若上侧 \(\nu_N\) 已是真正无限 Gibbs 态，TL 保留其实际外部自旋分布，把同环境下的 DLR 核降回临界；所得临界核混合不等于原 \(\mu_c\)。全 Schwartz 混合矩和 strong S′ 场律转移仍要求
\[
R_N/N\to\infty,\qquad
\delta_N\sqrt{S_{R_N}}\to0,\qquad
(N^3/\Gamma_N)a_{\lfloor R_N/2\rfloor}\to0.
\]
这里 \(a_r=\mu_{\Lambda_r,\beta_c}^{+}(\sigma_0)\) 只有已知趋零，不能删掉，也没有已知有用幂率。TL40 的窗口确定、非空且包含所有实尺度，但没有 \(R_N\) 的多项式上界；它没有产生无条件 \(N^{-q}\) 的上侧温度宽度。

TL 完整正文虽保留作者形成时的“待审”头部，报告明示最终指定 PASS。此记录分开保存两者时点，不把头部误当最新审查状态，也不伪称本代理重做了 peer 的非作者审查。

## 3. 3.3.9：线性真 trace 已超过 PD/PC 的哪部分

TR 的核心是对同一原临界无限自由态、固定
\[
S=\{x:x_1+2x_2+3x_3=0\pmod7\},
\]
以及每个实 Schwartz f、每个实 N≥1，
\[
\log E_{\mu_c}\exp\!\left[t\left(
M_N(f)-7\sum_{s\in S}f(s/N)\sigma_s\right)\right]
\le C\mathfrak q(f)^2N^3t^2/2.
\]
它用 FSS 的真正指数 Gaussian domination，周期 mask 的有界离散 primitive，以及另行支付的慢变余项。仅有二点红外界不足以推出这个指数结论。无限状态 passage 使用原临界唯一性；FSS 的共同单点测度范围不允许任意不均匀背景场。

因此半径零、密度倒数恰为 7 的线性 retained-spin observable 已能承接原候选场。TR 已支付：

- 在共同原方差下有限实 Schwartz 联合源的固定混合矩和指数控制；
- 对非负线性源的实际 Lee–Yang、第四亏损与固定复变换，误差 \(O(\chi^{-1/2})\)；
- 固定有限阶磁响应及明确的有限 profile 全实压力窗口；
- 任意固定候选 c、Δ 下 \(L^p\) 场差 \(O(a^{3/2-\Delta})\)，并在固定负 Hermite 范数趋零；
- \(g_0-A_N=E(M_N-A_N\mid\sigma_S)\)，以及旧非线性 PD 观测到线性 trace 的集体平滑源比较。

这里磁响应导数是源强度导数。TR 没有把有限源变换收敛与物理尺度的 law derivative 可积性混为一谈。以上都是原场与真 trace 的等价接口，不产生任一方的固定纯幂紧性、全序列极限或正非高斯幅度。

PM 是另一种对象：先在固定均匀 h 下取热力学极限，按每个原格点计算压力：
\[
0\le P_{\beta,S}(7h)-P_\beta(h)\le\frac{3h^2}{7\beta}.
\]
其周期场 Gibbs 态唯一性有独立证明；S、Q 相位磁化差 \(O(h)\)。临界 pressure 和 magnetization 的奇异部分超过二次／一次 cell 成本，故比值趋一；存在的指数、regular variation、幅度可以转移，但它们未被证明存在。亚临界完整可和 susceptibility 才有
\[
0\le7\chi_\beta^S-\chi_\beta\le6/(7\beta).
\]
不能相减两个临界无穷和。把移动 \(h_N\) 代入已经完成热力学极限的压力，成本 \(O(t^2/\chi)\)；这不能替换 TR 有限空间 profile 的 \(O(t^2/\sqrt\chi)\) 误差。

OSR 的报告和最终范围审保留实际完整整数电流、正偶边、原归一化与正确 odd-incidence Palm。它得到小于宏观的格点逃逸，未证明正连续直径或多奇点相遇。TMI 的无条件质量比较与严格小量／热指数推论分开；后两者仍有额外临界假设。其 ADC A.21 打印总质量界 caveat 不否定正谱表示，也不影响本 unit PC 已明确避开的该式。

## 4. 本轮去重与原题缺口

候选形成、公式和停止原因见 [periodic-attempt-batch-13.md](periodic-attempt-batch-13.md)。主体是将旧 RE 的完整磁统计实验接口用于 PD 的真周期条件核；即使给 actual trace 与 canonical conditional-mean tilt 的 C¹ half-density 误差加上一个显式名字，也没有新增跨尺度物理机制。因此本批不为这条线新增 theorem 主稿。

仍须支付的是诱导多自旋 trace 与另一物理尺度原模型的实际匹配，以及可以反复使用的尺度流控制。一次 degree-five 条件消元不会使 trace 自己成为下一次可用的 degree-five pair-Ising。可积比较误差只保留共同磁统计信息，不使共同 physical Fisher 速度可积。完整配置上的磁倾斜 Fisher 与高斯卷积后场律的物理导数 Fisher 也不是同一对象。

本轮没有得到同一固定 c、Δ 的纯幂存在、全实网格唯一法则与全部混合矩极限、实 Schwartz 非高斯见证、完整 OS/聚类、分离点光滑 Schwinger 核、精确二点规范或含特殊共形变换的完整有限像 Möbius 共变。**原题仍 OPEN。**

## 5. 工具、失败与非主张

一次猜测 msg/review-trace-response.md 返回 404，随后只读目录找到正确的 work/trace-response-review.md；失败不计阅读。一次合并输出截断，TR/PM 随后分段读完；本表全文范围以补读完成为准。另一次请求工具元数据误带嵌套全文、输出截断，只是重复内容；不计新增阅读。当前本地工作目录只缓存自身 unit，尝试本地 peer/根指南路径未找到后，没有据此推断远端文件不存在。

根 exploration 指南与原题沿用本轮 root 已完成的入口核查及此前授权范围；本代理没有读 AGENTS2。零远端写入、零论坛发送、零其他 unit 修改。

数学程序新增运行 **0 次**。未重跑旧 checker、Watson、模拟、枚举或证明助手。uv run Python 只计算文本字节、LF、SHA256 与 Git blob；这些身份统计不构成数学证明。
