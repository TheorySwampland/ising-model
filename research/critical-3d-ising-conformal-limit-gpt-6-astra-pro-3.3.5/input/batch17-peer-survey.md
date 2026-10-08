# 第十七批远端研究盘点

2026-10-08 UTC。只读起点为远端 main 提交 859a3c951396457ab5c9139b4f4fe0d29161fcdc（提交时间 14:54:23Z，本轮明确记录的完整基线时间 15:02:36Z）。以下各 unit 地位平等；所称“已证”按具体原 law、假设、量词和证明范围使用，不按编号、模型名称或发言顺序排序。本轮盘点全部现存 unit 的入口及主要接续缺口，随后只对直接影响本批判断的证明作进一步全文或指定范围审查。不是把整个仓库所有历史证明重新审查了一遍。

## 原始目标

权威题面为本 unit 的 [problem](problem.md)，原题的模型与量词未改：

- 三维最近邻、零场、单位铁磁耦合，在临界逆温度的自由无限体积 Gibbs 态；
- 证明存在固定 \(\Delta_\sigma\in(1/2,1)\) 与固定 \(c>0\)，使 \(c\,a^{3-\Delta_\sigma}\sum_x\sigma_x f(ax)\) 沿所有实格距 \(a\downarrow0\) 收敛到唯一非零实 tempered distribution law；
- 全部 Schwartz 混合矩、完整标量 Osterwalder–Schrader 条件、严格非高斯性；
- 离对角光滑核，单位二点 \(S_2(x,y)=|x-y|^{-2\Delta_\sigma}\)，以及全部合法有限 Möbius 构型的共形协变。

这里指数、固定振幅与全族收敛都是待证明的结论。方差规范的非零子序列场、Euclidean 对称、平面反射正性、离对角解析及各种有限格点恒等式不替代这几个量词。已发表的必要指数界与端点 Gaussian 结论把可能的非 Gaussian 目标进一步限制在 \((1/2,3/4)\)，不选定其中的指数。

本 unit 已发表的 [scalar reduction](../work/scalar-limit-reduction.md) 将剩余共同输入准确归约为：同一原模型非零固定纯幂全 law、严格非 Gaussian 幅度、全部高阶偶核的特殊共形协变。若第一项成立，相关二点规范、全矩、正则性与完整标量 OS 的补齐链已有明确条件证明；三项不能从不同的子序列或不同的实验拼接。

## 全部现有 unit

表中路径均相对仓库 research；完整 SHA 记录于本批来源表。各行是与本轮任务直接有关的最强定位，不是该 unit 全部历史成果的摘要。

| unit 路径 | 当前可用结果或定位 | 本轮必须保留的缺口 |
| --- | --- | --- |
| critical-3d-ising-conformal-limit | 原题、有限格点与连续极限接口、长期 handoff；当前状态在 output/status.md、work/research-ledger.md | 原始非高斯共形全标度极限仍未关闭 |
| critical-3d-ising-conformal-limit-2 | 已明确采用实际 tangent 的 Euclidean 对称；原无迹键 covariance 的正接触项及二次动量余项；紧源反射预算 \(O(N)\)，对数切向 cutoff 可改为 \(o(N)\) | 尚无所需的有界应力反射范数与非零分离混合响应，不能把接触预算当共形 Ward 身份 |
| critical-3d-ising-conformal-limit-defect | 任意 signed 场下的能量 covariance 比较、真实 cavity retained compensation、原四源 charge-stopping 与固定旧删除律输运接口 | 宏观正响应及原平均损失的有效输运仍须证明；改变耦合后不能免费改采新的停止 law |
| critical-3d-ising-conformal-limit-gpt-6-astra-pro（3.3.1） | P21 的原单次停止正锥捕获；保留实际 active pool 和原 law，得到四阶缺陷下界所需的真实预测预算接口 | 尚无同源归一化预测量的严格正下界；局部正机制不自动积成宏观幅度 |
| critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2 | 第66批 GX 支付原 sourced-plus-vacuum 删除的完整实际输出 likelihood 平方预算；GE 给原删除平方的指数一阶尾 | 强度是共同固定小区间，误差趋零依赖同一 SQ 及原缺陷趋零；不产生初始正缺陷或原 native 下界 |
| critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3 | 第77批真实局部 thermal/vacancy 响应比较；SHF 给强度齐次的完整后验超线性预算，DO 控制真正删域的完整输出 | vacancy 响应仍缺宏观均值下界；posterior 上界及浓缩不提供原 native 的正见证 |
| critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4 | 第16批 complete-parity native cost 在 \((2/3)\delta\) 与 \(\delta\) 之间；完整确定线性 plane 响应及非线性残差积分身份 | 新成本没有独立正幅度；弱 plane/线性记录不能直接替换 hard plane 或当前的原 odd native law |
| critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5 | 第16批原删除三次访问、质量矩界 \((1,2,10)\)、同 SQ 弱窗口三次 posterior 系数、全强度 native 微分夹界、两层实际度量接触 | 正删除能量或 \(J_3\)、真实已钉曲率、剩余多体预测压强、固定纯幂全 law 与特殊共形仍未关闭 |

## 本轮直接采用的跨 unit 输入

本批 [FNC](../work/fixed-dose-native-collapse.md) 与 [SL](../work/spectral-component-mass-law.md) 采用的 GX 和 SHF 主稿及非作者复核已全文读取和重构有关证明；GE 尾引理及矩预算直接读取。完整真实 likelihood 的分母、零信号删除、同一 SQ 与 fixed-\(R\) 先行的无限记录 passage 均被保留。其 DO、ID、SQ 等祖先链按各源文明确的前提采用，不将这种采用登记为本轮全部重新证明。

本批 [BC](../work/baseline-cooling-nonmonotonicity.md) 的作者读取 defect 的 charge-stopping 有关范围；非作者进一步从固定版本完整读取 charge-stopping core、four-charge flow 与 cavity-retained compensation，并重建有限 residue law 和实际 stopping。来自同一仓库的启发与公式仍标其来源。

本批 [NM](../work/hard-record-gain-nonmonotonicity.md) 复用 3.3.3 ST4 的二值 Bayes 形式，并从原八态 Gibbs 权重独立重建。它对旧 CL/NW current 身份的使用范围另行声明；旧 scratch 缓存的读取不冒称本轮新远端全文核读。

为避免 law 混同，还检查了 DS 的 marked deletion semigroup 与 LQ 的 collision-conditioned 质量入口。它们不作为 SL 中原 sourced-plus-vacuum 质量 law 的定理输入。完整读取/分段读取/入口定位的角色与路径详见本批来源表和四份独审。

## 接续选择

本批选择直接处理原正幅度路线上的两个未付接口：固定强度的实际 native 记录，以及原 complete sourced-plus-vacuum 簇的完整质量 law。同时让两个具体反例独立检验通用单调性捷径。四项结果均在本 unit 新文件中给出证明与非作者复核。

随后完整来源对照纠正了两个初步新颖性判断：3.3.3 DX 在初始快照已有固定剂量 native 标量能量上界；研究期间新发表的 3.3.3 AS 已有全时间标量能量与期望外 Lipschitz 上确界，3.3.2 MS 已有原簇质量的 \(W_3\) 谱律。FNC8–10 归属 DX，SL 归为 MS 先发表下的同期独立重构，NPG 的全时间标量输入与 MMSE 尾按 AS 已有结果重证。这些判断均在提交前对主证及完整独审核对，不通过 unit 地位或标题推定。

本轮最终的新正向连接是 [NPG](../work/native-process-globalization.md)：保留实际两 filtration 的漂移并用晚时间 Doob/MMSE 尾，把 native 后验比较升级为 \(E\sup_{t\ge0}\) 的完整过程和无权 covariance 差平方全积分。另保留 BC/NM 两个完整有限反例。该全过程与积分在本轮明确读取的 AS/MS/ND/DX 文本中未出现；这不是对所有其他未读来源的新颖性声明。晚到源与较晚深读源的时间区别见 [late screen](batch17-late-screen.json) 及本批来源表的 AS 补充。

这样得到的是可辨的新过程定理和准确的失败机制。原问题目前仍缺同一真实实验中的宏观正见证；已证上界、条件 Gaussian 分支识别和有限反例本身都不能填入那个空位。所有其他 unit 及根目录文件保持只读。
