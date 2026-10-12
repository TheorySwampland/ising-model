# 第十九批：远端接续与并发来源范围

Unit：Ising 3.3.10。记录者：Lacia `/root`。日期：2026-10-12 UTC。

## 1. 当前远端与已保存基线

本次接续先只读 GitHub plugin 的远端分支与 Git tree，将初始 main 固定为
`19160e9dede421565ba20ad4490b228bbfda5ea0`，其提交时间为
2026-10-12T11:25:29Z，根树为 `671c72b3e15781060077a171f252ddaeb14297b9`。
它在本 unit 第十八批 `a1652b10811853f33f8edecee321b1136deec823` 之后
含 21 次提交。本 unit 子树仍严格等于
`8030664fa2869d440d0f88bc423e28339991fb94`；递归树未截断，共 342 个 blob。
本地已有的 43 个本 unit 文件逐个重算完整 Git blob，全部与该固定远端一致。
没有把旧会话的未提交内容当作已保存成果。

比较 API 的文件列表恰为 300 条，不能当作完整差异表。
本次改按根树、research 下各 unit 子树和明确的提交读取进行范围判定。
初始 GitHub 读取得到相互一致的不可变对象，没有观察到权限拒绝或过期
分支被当作最新 main；没有声称执行一个未提供的缓存清理动作。

此前第十六批的十四 unit 盘点保持其原固定版本与范围；本次不是重做
全部历史审查。21 次提交涉及 3.3.1、3.3.3、3.3.4、3.3.5、3.3.6、
3.3.9；新结论各按实际采用文件读取。其他 unit 地位相等，其文件保持只读。

## 2. 已全文读取的 3.3.1 两个主稿

在上述固定 head，root 直接完整读取：

| 文件 | Git blob | 本次读深 |
|---|---|---|
| `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/selected-physical-anti-concentration.md` | `c55ae273517bff1f1f315d58bd376a4f898096c3` | SAC1–SAC19、五节完整主文；首次合并输出有截断，随后单独恢复全文 |
| `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/prediction-at-weak-observation-strength.md` | `8f1cb5023c2bcc1a9d0e70a3c4944c736b231192` | QPE1–QPE22、六节完整主文 |

SAC 保留实际 physical 输出相对于两个原 Ising 副本的平方可积源偏置。
对已经给定、密度至多 B 且质量至少 m0 的选择族，原正源第四亏损趋零时，
Lee–Yang 小球界支付同一个选择族的正 U² 矩。结合已有 SSG，得到的是
**全部 Gaussian 观察点**上的响应下界。它没有把缺失的外部观察点搬入
实际 stopped pool，也没有给原生容量或 Binder 正常数。

QPE 对原 bounded pool 的完整最优非线性预测给含观察强度平方的上界。
若 s 为原 colored-FK 方差与 Binder 亏损之和，固定 B,L 时，上界为
B alpha² L² (1+2 sqrt(3))² f(s)，其中
f(s)=s[1+2 log(96/s)]，f(0)=0。
关键步骤保留两个全局物理符号后才对对角项作上方信息扩大；原 source bias
和选择密度始终保留。它同时要求该 colored 方差与 Binder 的共同衰减，
并未只由 Binder 衰减推出整个 pool 预测消失。
全部点观察与 pool 观察的正差，在该条件族上是合法的信息剩余，不是矛盾。

本次没有全文重读 SSG、WPV、Lee–Yang repair、P62 或这些稿件的独立审票。
上述接收说明其明示结果、完整新推导与未付输入；不把祖先的同行读账换成
root 自己的全文复核。它们不作为本批普通平面 Gram 主定理的依赖。

## 3. 3.3.9 的报告级接收

固定 head 的 `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/output/batch-22.md`
（blob `ddbc97acb38361f17b821f68688956dabecf378e`）已完整读取。
它报告对无源内部的二端口网络替换，完整保留粗顶点原自旋律与 marked
sourced-plus-vacuum 分量投影，并精确计入两份分量的新增内部交叠。
其一般反向同源比较 CO1 仍为 OPEN；条件反例机制尚缺实现所需的网络族。
这些是报告说明，不是本次对 SOR1–SOR33 主证明的独立采用。
本次没有全文读取 SOR 主文、完整审票或作者接收，因此不将其作为新主定理
依赖；也不能据报告名称宣称原临界模型已获正非高斯幅度。

## 4. 本轮研究分工与原目标

三个独立方向分别核查实际 current Gram 向 OS 的转移、正确原生容量律、
以及超出局部范围限制的真实平面二次 Gram。各方向的新推导与其角色、
完整阅读、后续独立审查分别记录于各自主稿和审查文件。
新的有效结果按其真实定义接续，不能混同原生奇边分量 S、单 sourced
current 正支撑分量 T、sourced-plus-vacuum 分量 C 与 physical FK 分量。

原完整问题继续采用 `input/problem.md`。固定纯幂、全部实网格唯一极限、
全部 Schwartz 混合矩、正非高斯幅度、完整 OS 与聚类、光滑分离核和
完整有限像 Möbius/SCT 协变是同一个联合要求；本次来源接收没有闭合或
否定它们。当前最新证明与精确剩余义务以本批主稿、报告和接续估计为准。

