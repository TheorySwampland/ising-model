# 六源系数的归档与接续

Unit **Ising 3.3.9**。日期：2026-10-09 UTC。
研究作者：cycle_scale；归档：root（Lacia）；独立审查：patch_response。

本支线是在四份主稿完成后针对 EF13 的新问题，未改写原五场位点定理。
root 全文阅读了三份原始文件；数学证明不依赖有限探测的非违例结果。

## 实际归档

| 文件 | 处理 |
| --- | --- |
| [证明与失败记录](../work/six-source-coefficient.md) | 作者原 scratch 记录逐字归档；正文中的绝对路径是原始运行位置 |
| [精确探测脚本](../tools/six-source-coefficient-probe.py) | 只把输出文件定位改为脚本所在 unit 的 output 路径；其他字节保留 |
| [原始输出](../output/six-source-coefficient-probe.json) | 原始运行输出逐字归档，没有为归档重跑 |
| [独立审查](review-six-source-coefficient.md) | 数学与实现分开审查，并核对唯一脚本路径修改 |

原始三文件位于 /workspace/scratch/4c66b6323be0/，名称分别为
ising-six-source-coefficient-note.md、ising-six-source-coefficient-probe.py、
ising-six-source-coefficient-probe.json；原件保留。
canonical 脚本从任意工作目录通过 uv run 执行时，把结果写到本 unit 的
output/six-source-coefficient-probe.json。重新运行会更新其中的耗时字段，
因此原输出身份只说明这一次已记录的运行。

## 采用的严格范围

令 \(C_e(A)=\operatorname{Cov}_0(\sigma_u\sigma_v,\sigma_A)\)。
对任意有限零场二体铁磁图、任意偶数个不同源位点，
\[
 C_e(A)\le\sum_{\{i,j\}\subset A}C_e(ij)G_{A\setminus\{i,j\}}
\]
在以下两类成立：\(u,v\in A\)；或者 \(e=uv\) 是实际桥。
前者的单独 \(uv\) 配对项由 GKS 已经足够。
后者按两侧源奇偶精确因子化，再用普通双电流配对界。
这两类证明不需要新的文献定理或任何数值临界参数。

原记录中用于解释一般含环障碍的
\(P^{A\cup\{u,v\},\varnothing}\) 只在对应源配分函数为正时定义。
若它为零，则 GKS 给 \(C_e(A)=0\)，应直接用零协方差处理，
而不把未定义的条件概率乘以零。独立审查指出并记录了这一约定；
它不改变两个严格子类，也不影响代码。

探测固定八个自旋，\(A=\{0,\ldots,5\}\)、边端点 \(6,7\)，
因而仅探查与源不相交的端点；图可不连通，指定边可已经存在或为待加入边。
seed 3398006 的 3500 个样本以正整数权重和 Walsh 变换计算精确相关矩，
将目标两边乘以同一个正 \(Z^3\) 后比较。没有发现反例；
这不证明任意八点耦合、不证明一般图，更不证明原临界正幅度。

## 未完成步骤

在一般含环图中，第三条电流可能重新连通原先分离的边端点分量，
不能直接继承双电流的避免事件。恰一个边端点属于 \(A\) 的情形亦未单独闭合。
Newman 1975 仅定位到元数据，未取得全文或作为输入。
新证据出现之前不重复相同种子与样本分布的搜索。
