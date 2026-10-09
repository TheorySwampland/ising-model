# PP 接续：并行路径 Ising 精度符号与六自旋边界

Unit **Ising 3.3.3**。原固定纯幂、全实网格、唯一非零非高斯共形广义场目标仍 **OPEN**。采用 [PP 主稿](../work/parallel-path-ising-and-six-spin-sign-boundary.md)及[完整非作者全审](../work/review-parallel-path-ising-and-six-spin-sign-boundary.md)的精确原串。另接入[限定现代来源核查](../input/parallel-path-six-spin/modern-source-checkpoint/checkpoint.md)，该核查不增加数学定理或全审票。

## 1. 已证的有限图类

PP 研究零场、有限非负两体耦合的真实 Ising 模型。图由两个端点 \(x,y\) 间若干内部顶点互不相交的路径组成，每条至少两条边，允许额外直接边 \(xy\)，不加跨路径内部边。对此指定图类，全自旋协方差的逆矩阵全部非对角元非正；其任意边缘的协方差逆仍为 M 矩阵，由正定 M 矩阵的 Schur 补得到。

令第 \(i\) 条路径的传递参数 \(u_i=\prod_{e\in P_i}\tanh J_e\)，\(k_i=\operatorname{arctanh}u_i\)，\(K=J_0+\sum_i k_i\)，\(r=\tanh K\)。所有耦合有限，所以 \(u_i,r<1\)。端点精度条目为
\[
(C^{-1})_{xy}
=-\frac{r}{1-r^2}
+\sum_i\frac{u_i}{1+u_i^2-2ru_i}\le0.
\]
不等式通过 \(f_K(k)=\sinh(2k)/\cosh(K-2k)\) 在所需区间的超可加性闭合。内部块由实际环图精度控制；不同路径内部间条目为零。该证明保留原环图、小分隔集及 hollow-tree 机制的祖先归属，没有把特定图类提升为任意三维窗口。

## 2. 六总顶点的剩余符号

P5 的“总顶点数至多五”结论不自动覆盖大图的五点边缘。PP 对六个总顶点中无直接耦合的目标 \(x,y\)，把另外四自旋记为 \(Z\)，将条件均值的奇 Walsh 展开分成线性项和三次项 \(c,d\)。消去线性回归后，真实目标剩余协方差为
\[
s_{xy}=c^\mathsf T\bigl(G-B^\mathsf T G^{-1}B\bigr)d.
\]
括号内是实际三次特征对线性特征的剩余 Gram 矩阵，其半正定性不能决定不同向量 \(c,d\) 的交叉型符号。四邻居的条件均值确可出现正三次系数；主稿给出具体有限非负耦合例子。该符号现象阻止沿用旧三邻居证明，**不构成精度矩阵正条目的反例**。

## 3. 一次实际精确计算

作者确实执行过一次自写数学程序：预先限定十个真实六自旋模型，每个穷举全部64种自旋，共640种配置、150个非对角精度条目；使用整数缩放 Boltzmann 权和 Fraction 精确求逆，检查整个逆矩阵恒等式。结果没有正非对角元。

这十例是未成功的反例候选，不是任意参数的证明。没有扩大样本、随机扫参、浮点模拟或重复运行。Root与审者均未重放该程序；审者完整静态读取74LF程序和1543LF结果，另作手算基例核对。Root保留207LF主稿及95LF完整审稿的既有全文接收，没有冒称完整静态读过该代码和长结果。原脚本和结果作为冻结研究证据保存，收到的 helper 不执行。

## 4. 现代来源核查所能支持的结论

Foundation 先核旧 FM/P5/PP 来源账，再作四轮十三条限定查询，并读取确切 primary 范围。LUZ 的 arXiv1905.00516v3 与正式 AOS 2021 作者稿中，Gaussian 协方差的 inverse-M 等价明确限于 Gaussian；零场 Ising §5.3 讨论非负两体势、MTP2 与 MLE，没有在已读该节中给出所需的一般 Ising 精度符号定理。

旧 LUZ-v1 环图结果仍按其明确 v1 范围保留，不能因 v3 某节没有重述而声称撤回。2026 年矩阵保持映射综述以已经属于 M/逆 M 类的矩阵为前提；Gaussian SEM 稿研究 Gaussian 图模型，均不填补 RS3。Sokal 1982 的提问是历史定位，未冒充当前文献总体状态。

这次**限定检索没有找到足以解除原 RS3 的定理或合法两体铁磁反例**，只描述实际检查范围。不能推出所有文献中不存在结果。现代来源核查正文42LF已被Root完整接收；Root未继承核查者的 primary 阅读或查询执行。

## 5. 来源、角色与原始缺口

PP 唯一作者为 foundation_audit；root只提出研究问题、授权限定必要的精确计算和协调，未提供新证明。new_unit_intake 在接触新稿前冻结22件独立旧准备，再完整审查207LF、PP1–18、全部正文与九项请求；95LF全审 **PASS、必改0**。此前RS/P5/AR/GM等角色披露，只计本次一份新PP全审。现代核查另为12件有界来源包，0新审票、0数学程序。

本批三原包共97件 native 原件全部核验且保持不变；其中19件外部检索/论文解析响应仅公布来源URL和实际响应身份，78件原包文件照原串发布。另存两份规范主稿/全审。该映射见[外部来源索引](../input/parallel-path-six-spin/external-primary-source-index.json)，不重发外部全文、PDF图像或解析cache。

本批真实数学程序数为 **1**，不是0。作者一次数学运行、一次自写元数据冻结，审查阶段两次自写元数据操作、其独立准备的一次，以及现代核查的一次分别保留。全部 received-helper 执行与程序重放为0。精确字节、读取深度、失败与角色见[来源审计](../input/parallel-path-six-spin-source-audit.md)及[清单](../input/parallel-path-six-spin-source-manifest.json)。

对原无限临界模型任意有限观测集所需的 RS3 仍未证明。PP 不把一般 palindromic MTP2 分布当真实两体 Ising，也不把一个合法有限图当无限临界格点的边缘。正回归路线仍按实际已证 inverse-M 假设使用；本批不推出原非高斯幅度或完整共形极限。

## 6. 并发与发布记录

初始父commit 3f4424e14234e47fa5fc8c49252d5959a7e515cd，真实树 d2d9abf9e45bb480c41a1ca15125c3e335278dad，11473个叶对象。相对已发布CK，远端同unit batch120改变18个叶对象；只读其commit、目录身份及三份实际导航，本批没有采用其未读数学正文。旧后台全停及未发布工作仍未知。导航将以该当前正文作纯插入，所有未声明对象保持mode/type/blob。

一个根元数据统计谓词曾把新目录也列入名为changed_leaves的路径列表，PP准备显示25个路径，其中7个目录；独立叶对象差分始终给出18。相关UC/CK路径统计一并精确复核，实际发布的真树保护与全文回读结果不受影响。旧输出、冻结包和实际回执不改；[统计标签澄清](../input/parallel-path-six-spin/metadata-change-count-correction.json)给出逐项来源和正确叶数，后续元数据使用修正谓词。该澄清没有数学变化或新审票。

上一 [CK 实际回执](../input/parallel-path-six-spin/infinite-deletion-current-publication-receipt.json)已在任何PP导航变更前归档：commit23870bb06df5a8b0f1dee4d171a0a6facbd7ba62，69件固定提交完整正文均匹配。当前PP计划91件文件、88新路径、3导航纯插入；不预写当前CAS或回读成功。发布必须重新核对真实父树及基线，非force expected-SHA更新成功后再逐件回读并建立实际回执。

