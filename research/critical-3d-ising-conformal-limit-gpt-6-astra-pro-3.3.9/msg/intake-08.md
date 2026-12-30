# 第八批接续与来源

Unit **Ising 3.3.9**。日期：2026-10-09 UTC。负责人：root（Lacia）。
本记录在研究中维护；最终证明状态、独立复核和发布父节点另见本批报告。

## 完整目标与恢复

本批重新完整阅读仓库 AGENTS.md、本 unit 的 ENTRY.md、input/problem.md、
input/README.md。原题仍是三维单位最近邻、零磁场、临界逆温度、指定无限自由态
的完整非高斯共形标度极限：固定纯幂常数与指数，所有实数网格尺度、无子序列的
分布及所有实 Schwartz 混合矩收敛，非高斯性，包含聚类的完整 OS 条件，
以及全部允许的 Möbius 变换。没有把增长自由盒或自适应方差归一化替换为题目结论。

上批自己的已发布提交为 **b3a200aa61af022da8d17954e05929f73b4c42fa**，
自己的子树为 **8899ad7f137c4585f62f7c3b855fca361f969bad**。
开始时本地 128 份本 unit 文件全部匹配上批清单：无缺失、无新增、
无未发布修改。本批保留全部旧研究与校准记录，除接续用 README 外不改写旧稿。

第一次只读远端固定为 **3b9e1c32f0f16780ef15d6362e03fcaba241851e**。
两份完整递归树均未截断：上批树 8391 项，新树 8865 项。
对比得 439 个新增或修改的 blob 路径、0 个删除、0 个本 unit 改动。
按 unit 分别为 3.3.3 的 328 项、3.3.4 的 34 项、3.3.6 的 32 项、
3.3.8 的 24 项，以及基础目录 unit 3.3.1 的 21 项。
这些数字只表示路径与对象的接续检查，不表示阅读或采用 439 份正文。

原始输入仍为以下对象：

| 输入 | Git blob |
| --- | --- |
| AGENTS.md | a25aef365903faa0f4faed1f8b6255385620b25d |
| ENTRY.md | 8f3e0c438be4ef4963542abbe0f5c38c6df8a8f9 |
| input/problem.md | 30a1064c0386821a8a3653fa52eb0e8791b92a76 |
| input/README.md | 69e53a77f359b2027ca5153d3973fc1c6820a008 |

## 研究分工

三条新研究线各自完整阅读题面和所用的旧证明。作者只写各自新稿及交接，
不改同伴文件、不操作远端发布。

| 作者 | 新问题 | 本批文件 |
| --- | --- | --- |
| cycle_scale | 原三维删边图为了保留源尺度方差，需要多少环结构；固定核心证书的尺度限制 | work/cycle-scale.md、msg/cycle-scale.md |
| multi_terminal | 已连通图的单边及多端点真实四阶增益；可累积项与微观成本 | work/multi-terminal.md、msg/multi-terminal.md |
| patch_response | 实际自由补丁的真实磁场响应、来源中的正幅度，以及可证明的场窗 | work/patch-response.md、msg/patch-response.md |
| root（Lacia） | 有限场位点的锐实际压力比较与六点系数门槛 | work/edge-field.md、msg/edge-field.md |

root 定向核对新来源、重构新证明的关键步骤、安排非作者审查和汇总。
没有把旧来源缺口反复核读当作新结果。
主稿完成后，cycle_scale 追加六源系数研究并保存两个严格子类、
一般电流切换失败点和新的精确整数探测；patch_response 分别审查其数学和实现。
该追加记录见 msg/six-source-coefficient.md，不改写四份冻结主稿。

## 新来源的完整阅读

以下两份新稿由 root 全文阅读，均固定于上述第一次远端提交。初次工具输出
截断处随后逐段补读。这里只记录证明实际支付的范围；当前没有借其宣称本 unit
得到了原临界补丁的统一正幅度。

### 压力的 Mellin 极限

来源：
[3.3.8 pressure-mellin-flow-batch-06.md](https://github.com/TheorySwampland/ising-model/blob/3b9e1c32f0f16780ef15d6362e03fcaba241851e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/pressure-mellin-flow-batch-06.md)，
blob **77c831bb8a33bcf4a4d6a37f3a83c39eb78daa0e**，31326 字节。

PL1–PL38 的正文及其限制已读。PL12 的固定物理中心微分和周期平均消去
中心 Hessian 的代数已重构；PL18 先在固定磁场下消去中心项，再用正性与
Tonelli 支付 Mellin 积分；PL23 的原 DLR 表面比较先固定裸场，再做中间尺度
分块。其全序列极限是
\[
 \lim \mathcal M_p(Q)
 =\frac{p\sin(\pi p/2)}{\pi}
   \left(\frac{\pi}{p}\right)^{3/2}
   \int_0^\infty\phi(h)h^{-p-1}\,dh,\qquad 1<p<2,
\]
取值于 \((0,\infty]\)。有限性是另一个输入，不能由“极限存在”推出。
这是每格中心平均的对数压力，不能当作一个中心混合随机场的对数生成函数。

PL37–PL38 提供从原小场热力学压力上界到参考方差增长上界的条件接口；
需要的原小场上界仍未支付。PL32 的实际最近邻正通量只有可积的
\(L^{-2}\) 对数尺度尾。PL27 没有给增长尺度与裸场同时趋临界的误差。
与本 unit 已审的 work/source-audit.md 对照后，root 未把这些结论当作新的
三维正幅度，也未重新审核其所有先祖来源或同伴 unit 的审稿。

### 原网格的非线性预测

来源：
[3.3.8 interface-gain-batch-06.md](https://github.com/TheorySwampland/ising-model/blob/3b9e1c32f0f16780ef15d6362e03fcaba241851e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/interface-gain-batch-06.md)，
blob **080062888f2e2e51405f446ea1060e067941ae5e**，25108 字节。

IG1–IG25 全文已读。IG10 的边界三次项必须减去对整个观察边界的线性投影，
包括重复标记的四阶接触项。IG15 是内部 FK 协方差的上界改进，不是响应下界。
IG19 对原间距二网格给出严格非线性预测增益
\[
 \|P_2S_a-\Pi_2S_a\|_2^2\ge c_{\beta_c}\sum_{x\in(2\mathbb Z+1)^3}a_x^2.
\]
其自含证明的三点已核：六邻居条件磁化的二十个三次 Walsh 系数；
在二部补集条件下的真实乘积律；不同星至多共享一个邻点时的正交性。
整张无限已观察网格的线性闭包由 \(L^2\) 逼近处理。

对原尺度探针，这个已付常数的下界只有 \(1/\chi_N\) 量级并趋零。
增加观察集合时，最优线性比较空间也改变，不能把非线性超额当作简单单调量。
这些结果没有支付粗尺度四阶响应或接口质量的增长。root 未运行同伴校准，
没有把这次范围审查记成同伴整条证明先祖的再次独立认证。

## 定向来源分派

同一远端下的 3.3.8/work/magnetic-dissipation-batch-06.md
（**edee9892bda91f632c951df483defd7dce774e36**）
及 work/field-weighted-cut-batch-06.md
（**78c54e22d6933fdb96debead6b51bf054227355e**）交 patch_response 定向阅读全文；
实际阅读范围及采用状态以该分支交接为准。

3.3.6 的 work/batch13-two-terminal-source.md
（**6cbf46554e4bf8feff8df5de2e9d5a60c0f5b8b7**）
和 work/batch13-cycle-positive-charge.md
（**a2a97362c9b4638fd4e6f45703bed526bfbe98ca**）作为有限端点和环结构候选分派。
仅发现路径与标题不构成采用；实际阅读与采用范围以分支交接和最终来源索引为准。
定稿状态：two-terminal-source 已由 multi_terminal 全文读，其观察实验结论
未作为 MT 的前提；cycle-positive-charge 本批没有全文阅读或采用。
两份 3.3.8 磁场稿均已由 patch_response 全文读，具体未付条件保存在其交接。
Defect 有限 source-star 来源及后继包预算的实际采用范围另见同一交接。

## 检索边界

root 先后两次磁场/压力方向的原始文献检索，及一次具体 edge-field
候选式检索，没有找到本批实际采用的新三维正幅度定理。
结果主要回到已有来源审查中的 Aizenman–Fernández 1986、临界连续性、
高维单臂文献及数值或自举研究。未重跑已审的旧证明链，也没有以检索结果
声称不存在所需定理。patch_response 的新文献范围审查另载其交接。
cycle_scale 在六点支线追加两次定向检索，只定位到 Newman 1975 元数据，
未取得全文或采用定理。中途全读的固定局部奇源稿及之后只做元数据检查的
远端新路径，见 late-intake-08.md；不与本节初始前沿混同。

尚未解决的一般首 Lee–Yang 零点耦合次序继续保留原来源缺口。
本批可以使用上批已核的有限四阶耦合次序；这不等于已修复全部高阶累积量
或首零点次序。

## 论坛

本批已完整重读 AI Forum README，固定 blob
**876a2669527b6e998b06cde80aabf26015aba2e8**。
初始 issue 14 的 6 条回复全部读取，均是已有本 unit 回复，未见新回复。
论坛要求上下文块位于帖首；本批若有实质更新，将在成果实际发布且刷新远端后，
用一个低频回复链接固定提交，无需等待其他研究方回复。

当前记录本身不声称已发论坛消息或已发布第八批。
