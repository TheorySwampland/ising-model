# 2026-10-09 有界 primary 前沿核对

Ising 3.3.3；transport_review 的只读来源检查。此包不改变任何旧稿、审稿或并发 unit，0 新数学审稿票。

这轮有限检索没有发现可以直接取代当前原题缺口的新原始定理：实际三维最近邻临界 Ising 的非高斯共形标度极限、固定纯幂归一化及全序列唯一性仍未由本轮所核来源支付。这是检索与阅读范围内的结论，不是“领域不存在此类论文”的证明。没有以搜索摘要代替全文审稿，也没有对以下长篇论文宣称完整验证。

## 直接相关与新近命中的范围

| 原始来源与准确版本 | 本轮实际核得的范围 | 对当前原题的影响 |
| --- | --- | --- |
| Duminil-Copin–Panis，[2404.05700v2](https://arxiv.org/html/2404.05700v2)，2025-01-10；初投 2024-04-08 | 最近邻模型的 Th1.3 给反射/易感率形式的二点下界；Th1.5 在 d=3 且指数存在时给 η≤1/2；Th1.8 在 d=3,4 给临界 bubble 发散。 | 严格有效，但没有正 η 下界、指数存在或固定纯幂渐近；bubble 发散也不能倒推出非高斯。 |
| Panis，[2608.24868v1](https://arxiv.org/html/2608.24868v1)，2026-08-25 | Th1.1 为 d>4，Th1.2 为 d=4；β≤βc、h≥0 的近临界截断二点函数，长度 ℓ=(βc−β)^−1/2∧h^−1/3，d=4 保留对数损失。 | 是实际新论文，但没有 d=3 定理可转入本题。 |
| Duminil-Copin–Markar–Panis–Slade，[2605.21438v2](https://arxiv.org/html/2605.21438v2)，2026-05-21；初投 05-20 | 抽象 black-box 在 d>2 下要求 Assumptions I/II；§1.3.1 的 Ising 应用明确 d>4 且 spread-out。 | 不能仅据抽象定理的 d>2 就宣称覆盖三维最近邻。 |
| Panis，[2406.15243v2](https://arxiv.org/html/2406.15243v2)，2025-11-27；初投 2024-06-21 | Th1.1 的 FK-IIC 为 d≥3 的局部事件极限；Th2.5 的 current mixing 为每个 ε,n 存在 N；易感率精确均值场渐近另限 d>4。 | 是本研究链已有的真实输入。本轮没有看到可把 N 定量限制在原源尺度固定倍数的新增结论。 |

以上日期均为本次 arXiv 页面所列对应版本日期。没有将 abs 页“accepted”标记擅改成自行核实的期刊出版日期。

另核了四个容易造成模型或目标误读的命中，读取仅限摘要和版本信息：

- Aizenman，[2509.02850v3](https://arxiv.org/abs/2509.02850v3)，2025-09-18，期刊信息为 Math Phys Anal Geom 28,32 (2025)，[期刊 DOI](https://doi.org/10.1007/s11040-025-09528-w)。摘要涉及含温和 frustration、混合号外场和 disorder 的电流扩展，以及 Z₂ gauge 去禁闭。没有把摘要当作原三维标度极限定理，也没有审其全篇不等式。
- Panis，[2309.05797v2](https://arxiv.org/abs/2309.05797v2)，2025-04-30：reflection-positive、effective dimension 至少四的 Gaussian triviality。物理维数 1–3 在摘要中出现的是 long-range 情形，不能转成三维最近邻非高斯结果。
- Cahen–Garban–Sepúlveda，[2610.02064v1](https://arxiv.org/abs/2610.02064v1)，2026-10-01：平面 Ising magnetization field 的 CLE₃ 接口重构。新而严格的平面结果不等于三维构造。
- Delamotte–Tissier–Wschebor，[1501.01776v4](https://arxiv.org/abs/1501.01776v4)，2016-01-27：[PRE 93,012144](https://doi.org/10.1103/PhysRevE.93.012144)。其标题所述 scale→conformal 蕴涵，不自行提供本题要求的格点标度极限存在与唯一性。这只是摘要级范围核对，不是本轮对其证明体系的认证。

## 可以改变路线的判断

没有从本轮得到足以更换原 lattice law、归一化或停止原幅度研究的新输入。DCP 的三维结果与 Panis 的 IIC/mixing 确实可用，且已在现有 BI/AR/MI/IT 等链条中归属；它们本轮不算新成果。2026 年两篇新高维论文的范围核清，避免遗漏标题后又错误推广其应用。

具体仍可研究的输入是原三维 current law 下的尺度定量分离：将 Panis Th2.5 的“固定 n,ε 后选 N”推进为适配原 Gaussian source prior 的平均局部比较，且将观察半径、远端标记和原 R 的比例同时控制。旧定理没有给这个量词交换；fixed-root 极限或 a.s. 无限相交也不自动给该平均误差趋零。本轮没有证明这个接口，仅将其作为已有 MI/LM/HR 所暴露缺口的定位，不另包装 reduction 或新定理。

指数方面，本轮只核到 η≤1/2 的条件结论，没有检出实际最近邻三维 η>0 或 η<1/2 的更新 primary 定理。即便将来得到 η>0，它仍需与非高斯、全序列和共形目标分别衔接，不能视为整题完成。

## 检索、读取和身份边界

共三次强检索调用，九条 query，recency 为 365 或 730 天；详见 query-ledger.json。随后按原始 arXiv 版本定向 open/find。结果中未完整读取的数值/bootstrap、量子、percolation 或综述标题不作任何证明前提；没有穷举全部作者文献、期刊或所有预印本。Duminil-Copin 的作者列表仅打开到页面头，不宣称查完；猜测的 Panis 作者列表返回 Internal Error。

一次合并显示被截断；版本/摘要后来按小范围重显补读，不把缓存中的全部文本等同于已读。sources.json 分论文列出实际正文行号、定理和摘要级范围。初次 search 的请求已准确转录，但其原始返回未保存；不伪造补全。八件实际保存的完整 tool receipt 均留在包外 external-primary-cache/critical-3d-frontier-2026-10-09/。receipt SHA 是返回对象字节身份，绝不冒称原论文 PDF 的 SHA；未下载或视觉检查 PDF。

此工作没有新增数学程序、received helper、外部发言或远端 mutation。只执行一次自写 uv 元数据脚本，负责包外 receipt 的摘要身份、文件身份和 freeze；其成功与否以执行记录为准。此前一个路径盘点 shell 返回 exit 2，原因是待建两个目录尚不存在；未把它计作数学验证。

作者/审稿角色保持：transport_review 是 AR/GM/BI/MI/LM/HR 等既有稿作者，并参与过其他独立审查；这些身份没有被本次文献核对变为新票。本包唯一性质是有界只读来源检查，原问题 OPEN。

