# 第十八批：单顶点块的精确归约、叶严格性边界与 star 全阶张量

**Ising 3.3.9；2026-10-12 UTC。** 接续 [第十七批](batch-17.md)，本批整理并采用第十六批自由 cube 定理之后已经完成解析审查的有限图研究。研究对象和最终要求仍是 [原始完整题面](../input/problem.md)。**三维临界 Ising 模型的非高斯共形标度极限保持 OPEN，未被否定。**

本批有两个精确结论：首零定量锥性质等价于每个单顶点块分别具有该性质；任意非均匀有限 star 的全部允许阶数都具有显式的单次逆协方差累积量公式。前一结论同时保留逐坐标残差的精确计算，后一结论提供允许自由指标与源点重合的解析基准。有限搜索记录随程序归档，其未发现反例的结果仅用于说明已尝试的范围。

## 1. 固定模型、首零与既有输入

先固定一个有限连通、自由边界、零场的 pair-Ising 图，每条存在的边有有限正耦合。令

\[
G_{xy}=E\sigma_x\sigma_y,\qquad Q=G^{-1},\qquad
F(\theta)=E\cos(\theta\cdot\sigma).
\]

在非零非负源 \(w\) 的第一正径向零 \(\theta=\rho_1(w)w\) 处，取 \(b=-\nabla F(\theta)>0\)。记 \(\mathsf C(H)\) 为这个固定图对**所有**这样的源都满足

\[
Qb\ge \operatorname{diag}(\sin^2\theta)b\ge0
\]

的性质。这里 \(G\) 始终是当前完整有限自旋律的协方差。

base unit 的 [cactus 稿 (19)–(25)](https://github.com/TheorySwampland/ising-model/blob/29b5113e6cea30791a528bbb1d042bc81406edce/research/critical-3d-ising-conformal-limit/work/cactus-zero-response.md) 已经证明任意单顶点拼接的**定量保持性**，其拼接定理并不限于环块。原有 pinned phase、逆矩阵拼接公式和正弦平方不等式均保留该来源的归属。原有 [tree／三源稿](https://github.com/TheorySwampland/ising-model/blob/29b5113e6cea30791a528bbb1d042bc81406edce/research/critical-3d-ising-conformal-limit/work/first-zero-covariance-cone.md) 也已经给出树的锥与三源四阶张量等价关系。

本 unit 的 [第十六批 CU 定理](../work/cube-all-source-cone.md) 新支付了自由八点 cube 的全部源与全部统一耦合 \(J>0\)。本批用这项块输入扩大既有拼接定理的可用家族，不把旧保持性或旧 star／tree 首零锥再计为新证明。

## 2. 单顶点拼接的精确残差与充要条件

设 \(H_1,\ldots,H_m\) 只共有一个顶点 \(o\)，其余顶点不重合，不同分支间没有额外边。给定 \(\sigma_o\) 后的独立性与零场翻转对称性保证每个 \(H_i\) 的边缘律仍是原自由块律，并给出

\[
G_{xy}=G_i(x,o)G_j(o,y)\quad(i\ne j),\qquad
Q_H=\sum_i\operatorname{emb}Q_i-(m-1)e_oe_o^{\mathsf T}.
\]

把每块固定根为正后的特征函数写为 \(A_i e^{i\alpha_i}\)，取从零连续展开的相位。原有 pinned-amplitude 与实零导数定理给出 \(A_i>0\)、\(\partial_x\alpha_i>0\)。并图第一零处

\[
\theta_o+\sum_i\alpha_i=\frac\pi2,\qquad \alpha_i\ge0.
\]

块 \(i\) 的有效根相位是 \(\phi_i=\pi/2-\alpha_i\)。其余相位不变。这个有效非负相位向量本身处于该块的**第一**径向零；并图梯度限制到块上满足 \(b|_{H_i}=c_i b^{(i)}\)，其中 \(c_i=(\prod_jA_j)/A_i>0\)。

定义归一化残差

\[
\mathcal R_H(x)=\frac{(Q_Hb)_x}{b_x}-\sin^2\theta_x,
\qquad
\mathcal R_i(x)=\frac{(Q_ib^{(i)})_x}{b_x^{(i)}}
-\sin^2\vartheta_x^{(i)}.
\]

[VG1–VG19 完整稿](../work/one-vertex-cone-preservation.md) 给出精确等式

\[
\boxed{
\mathcal R_H(x)=\mathcal R_i(x)\ (x\in H_i\setminus\{o\}),\qquad
\mathcal R_H(o)=\sum_i\mathcal R_i(o)+\Xi,
}
\]

\[
\Xi=\sin^2\left(\sum_i\alpha_i\right)-\sum_i\sin^2\alpha_i\ge0.
\]

非根的归一化残差没有额外比例；原始未除以 \(b_x\) 的残差则必须乘 \(c_i\)。根的原始残差等于各块原始残差乘各自 \(c_i\) 后之和，再加 \(b_o\Xi\)。

新增的反向必要性得到

\[
\boxed{\mathsf C\left(\bigcup_iH_i\right)
\iff \mathsf C(H_i)\text{ 对每个 }i\text{ 成立}.}
\]

证明时只在一个块放置任意非零非负源，其他分支源置零。该块的特征函数及第一零保持不变。其他分支的梯度为 \(b_x=G_j(x,o)b_o\)，应用其逆矩阵后只剩根项，恰与并图逆矩阵中的根修正相消。故整个 \(Q_Hb_H\) 只是该块 \(Q_ib_i\) 的零延拓，对角正弦项也如此；任意原块负残差都会原样保留。

沿有限块割树迭代，一般有限图问题因此归约到没有割点的块，桥边与单顶点按通常约定作为基本块。结合已支付输入，边块、任意正耦合环块和每个 cube 内统一耦合的自由 cube 块，可在单顶点处组合；不同 cube 块的共同耦合值可以不同。

## 3. 严格性究竟能保留到哪里

根附加项 \(\Xi\) 的全部等号情况已在 VG 稿核对：至多一个正分支相位时为零；恰两个正相位时

\[
\Xi=2\sin\theta_o\sin\alpha_1\sin\alpha_2,
\]

其严格性等价于 \(\theta_o>0\)；至少三个正分支相位时 \(\Xi>0\)，包括 \(\theta_o=0\)。在各块残差非负的前提下，根的严格性正好由某个有效块根残差严格为正或 \(\Xi>0\) 决定；非根严格性与对应有效块完全一致。

对任意图接一片正耦合叶子 \(\ell\)，直接条件计算证明在**每个实零**均有

\[
\boxed{(Qb)_\ell=b_\ell\sin^2\theta_\ell.}
\]

因此第十六批 cube 的“至少三处正源则每个坐标残差严格正”不能在接叶后保持。九点最近邻自由图
\(\{0,1\}^3\cup\{(-1,0,0)\}\)，全部边耦合取 \(\beta_c\)、全部源权取一，就是精确例子：叶残差仍为零，定量非负锥则由单顶点保持性成立。这只否定每坐标严格性的加强，不否定本批的非负锥。

单顶点假设也不能扩成两点重叠。两个长度二路径共享两端点时，并图是四环；原路径的端点相关由 \(t^2\) 变为 \(2t^2/(1+t^4)\)。这表明原块边缘律和逆矩阵公式已经改变。四环自身仍有既有环定理，但不能使用错误的原路径逆矩阵证明它。沿边或沿面拼接 cube、进而覆盖三维增长盒子，仍在 VG 结论之外。

## 4. 非均匀 star 的全阶解析公式

在有限 star 上取中心 \(0\)、叶集 \(L\)、\(t_i=\tanh J_{0i}\in(0,1)\)，令

\[
c_m=\left.\frac{d^{2m}}{dz^{2m}}\log\cosh z\right|_{z=0}.
\]

对于任意互异源集合 \(B\subseteq\{0\}\cup L\)，\(|B|=2m-1\ge3\)，[AT3–AT4](../work/amputated-tensor-reconnaissance.md) 与 [独立审查](../work/review-star-tensor.md) 证明

\[
\boxed{
U_{2m}(\cdot,B)=c_m\left(\prod_{i\in B\setminus\{0\}}t_i\right)G(\cdot,0),
\qquad
QU_{2m}(\cdot,B)=c_m\left(\prod_{i\in B\setminus\{0\}}t_i\right)e_0.
}
\]

自由指标可以与源点重合，重复出现仍按累积量位置处理。由 \((\tanh z)'=1-\tanh^2z\) 的系数递推，\((-1)^{m-1}c_m>0\)；故 signed tensor 在中心严格正，在每片叶子精确为零。结论对全部允许阶数和全部有限正的非均匀耦合成立。

证明将对数母函数分解成各叶的单变量项与

\[
\log\cosh\!\left(h_0+\sum_i\operatorname{atanh}(t_i\tanh h_i)\right).
\]

至少三个互异源坐标消掉全部单变量项；每个叶最多被微分两次，内函数二阶导数在零处为零，所以多元链式法则只保留一阶斜率的乘积。最后只用同一模型的 \(QG=I\)，不假定 \(Q\) 保持逐坐标非负。

范围限制不可删除。\(m=1\) 时叶的单变量项不再消失；例如 \(QU_2(\cdot,i)=e_i\)。如果源列表本身重复，叶可被微分三次以上，当前公式同样不能套用；例如 \(QU_4(\cdot,i,i,i)=-2e_i\)。这也解释了为何把接叶源移到相邻核心顶点后，不能直接用“互异源”归纳。star 的已有首零锥归属旧树定理，本批新采用的是更精确的全阶张量基准。

## 5. 有界侦察记录与代码的审查地位

一般有限图的

\[
(-1)^{m-1}QU_{2m}(\cdot,B)\ge0
\]

仍是未决候选。已知原始混合累积量符号不自动经 \(Q\) 保持；即使另有耦合单调性，\(\partial_J(QA)=Q\partial_JA-Q(\partial_JG)QA\) 也有额外项。本批解析结果不使用 AT 原稿讨论的有争议的一般耦合单调性证明路线。

两份原程序原字节归档在同一 `work/` 目录，以保留相对导入：

| 程序 | 归档的预定运行范围 | 记录的结果与边界 |
| --- | --- | --- |
| [amputated_tensor_scout.py](../work/amputated_tensor_scout.py) | seed 3391601；80 个五点、50 个六点、25 个七点图；图含必选环；枚举全部允许的互异三源、五源，以及七点图的七源集合 | 原作者报告完成 155 图、未发现超过候选阈值的负坐标。浮点最小值约 \(-5.28\times10^{-14}\)，不构成精确反例或正性证书。 |
| [degree3_precision_scout.py](../work/degree3_precision_scout.py) | seed 3391621；400 个七点、200 个八点图；根恰有三邻点；检查根的非邻点逆协方差行 | 原作者报告完成 600 图，最大原始浮点值约 \(1.99\times10^{-12}\)，没有超过相对 \(10^{-8}\) 候选阈值，未进入精确重建分支。 |

第二个程序使用 base 已有的度三恒等式 \(RQ_{xy}=-\gamma T_y\)（\(y\) 在闭邻域外，\(R,\gamma>0\)，\(T=-QU_4(\cdot,n_1,n_2,n_3)\)）。真正正的非邻点 \(Q_{xy}\) 会给出对应的四阶负坐标；该诊断式的归属仍在 base cactus 稿 (26)–(28)。

两份程序遇到超过阈值的浮点候选才进入有理 `Fraction` 计算，使用原图的精确矩、完整协方差求解及实际累积量，并核对线性方程。浮点扫描本身不能排除低于阈值的反例。打包时已完整读取两份代码，核对参数、连接性、重复标签、阈值与停止分支；**未重新运行搜索，未扩大图族，未为这些数值观察出具数学 PASS**。两份原代码均依赖 NumPy；在具备该依赖的仓库环境中可用以下命令重现各自预定运行：

```bash
uv run python research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/amputated_tensor_scout.py
uv run python research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/degree3_precision_scout.py
```

AT 原稿另记录一次 uniform \(K_{2,n}\) 的定点调用及约 \(-5.71\times10^{-14}\) 的浮点最小值。那次临时调用没有单独冻结的入口与输出文件，**不包含在上述两个 `main()` 的可复现范围中**；保留为原作者的有界历史观察，不据此增加排除结论。

## 6. 冻结原件、角色与接受范围

七份原件保持字节与历史状态句。VG 原稿作者为 `/root/survey_legacy_forum`；原指定非作者 `/root/survey_structure` 对完整 VG1–VG19 及来源范围给出 PASS。之后 `/root/block_tensor_adoption` 完整读取正文、审票及固定 base cactus 来源，写出采用记录。该记录明确由采用责任人签署，不代签原作者接受。

AT 原稿及两份侦察程序由 `/root/survey_structure` 产生；`/root/block_tensor_adoption` 完整读取 AT 原稿，对 **AT3–AT4 的任意 star 全阶公式**完成独立解析审查并给出 PASS。其审查没有把有限搜索、一般图 AT1、文献搜索完备性或耦合单调性认证为定理。

Lacia 已完整阅读上述正文和审查，按该明确范围在外层接受采用。没有编造原作者后来读过审查或签署新接受记录；原稿中“尚未指定审查”的句子保留其冻结时的历史含义，当前采用状态由本报告、[索引](../README.md) 和单独审票给出。本批采用准备未运行数学程序；使用的文件散列和字节核对仅属于出版校验。

固定来源和每份精确版本列于 [source-18.json](../input/source-18.json)。本次采用准备直接全文读取 base cactus 全稿（Git blob `5a281c84a2c07358a1143ad453c22246661dc464`）、base first-zero 全稿（Git blob `f81af58d24963696f402537663cabd1626bf222e`）、已发布 CU 稿与第十六批报告；旧 local Lee–Yang 祖先及原始文献保留已有来源链，没有冒称本批重新完成其全部审查。

## 7. 原始问题仍缺什么，接下来由什么结果推进

原题是 **\(\mathbb Z^3\) 上零场最近邻 Ising 的无限体积临界自由态**。必须证明存在一个固定 \(c>0\) 和 \(\Delta_\sigma\in(1/2,1)\)，使

\[
\Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_{x\in\mathbb Z^3}\sigma_xf(ax)
\]

沿全部实 \(a\downarrow0\) 无子列抽取地在 \(\mathcal S'(\mathbb R^3)\) 收敛，并对每个阶数与每组实 Schwartz 函数有全部混合矩收敛。同一个实极限场需要非高斯、完整 scalar OS 及聚类、分离点光滑核、\(S_2(x,y)=|x-y|^{-2\Delta_\sigma}\)，以及对所有有限像点组的 Möbius 共变，包括特殊共形变换。

本批所有图操作与张量公式均使用有限自由图的真实自旋律。即使把图上的边耦合取为 \(\beta_c\)，它也不等于无限临界态的同点集边缘律。VG 的块归约没有支付共享边／面后的完整律变化；AT 的 star 公式没有支付一般无割点块或增长盒子的逆协方差符号。已有首零锥即便将来扩到增长盒子，仍需独立的宏观归一化零点漂移估计，且不能由首零控制所有后续零点。

[第十七批](batch-17.md) 直接针对原磁场响应 Palm 律的相对位置和实际连接路径增长，提供了另一组不同范围的原模型下界；本批有限图结果没有把这些趋零阶下界提升为尺度一致的正接触／四阶亏损振幅，也没有支付固定纯幂、唯一全标度极限或共形性。

后续自然问题已被收窄：在首零路线中，需要对没有割点且含实际重叠回路的图建立新的原律恒等式或找到精确反例；有效公式必须允许这里证明的叶零残差，并正确处理边缘律与重复源。对原磁场响应路线，仍需在实际响应法则上取得不消失的非高斯幅度，并补上全尺度与共形要求。继续重复单顶点保持性或扩大无候选浮点样本不会单独支付这些缺口。
