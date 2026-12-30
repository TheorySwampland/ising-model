# 第127批：原四标记 Q 的根簇高阶矩与重叠尺度

Unit 仍为 **Ising 3.3.3**。本批采用 [QOM](../../../../work/proper-q-root-moments-through-replica-overlap.md) 和[完整非作者审查](../../../../work/review-proper-q-root-moments-through-replica-overlap.md)。新结论在原四标记 proper-Q 整数电流实验中控制每个整数阶根簇质量矩；已付 SQ 包络把它转为相对于原 \(\lambda_R\) 的显式对数损失。**所需的尺度一致高矩、平方一致可积性、剩余源倒数及原始非高斯共形极限仍未解决。**

## 1. 真正支付的界

对有限自由零场铁磁图、非零非负源 \(w\)，令
\[
 X=\sum_iw_i\sigma_i,\quad V=EX^2,\quad c=EX^4/V^2,\qquad
 \mathcal B(w)=\sum_{i,j}w_iw_jG_{ij}^2.
\]
\(\mathcal B\) 是带原源权的双副本重叠方差，与自旋方差 \(V\) 及无权 bubble 不同。原标记概率为
\[
 Q(a,b,x,y)=\frac{w_aw_bw_xw_y\,g(a\triangle b\triangle x\triangle y)}{cV^2},
 \qquad(n_1,n_2)\mid(a,b,x,y)\sim P^{abxy,0}.
\]
全部有序物理标记及重复均保留。\(K_a\) 是完整整数正支撑并集中的根簇，正偶数边也在其中，\(M_a=\sum_{i\in K_a}w_i\)。

对每个整数 \(p\ge1\)，
\[
 E_QM_a^p\le\frac{\sqrt{105}}c(2p-1)!!\,\mathcal B(w)^{p/2}.
\]
两根质量 \(M_w=M_a+M_b\) 在相同簇时双计，其界有额外 \(2^p\)。对任意实际 Q 扩展记录上的 \(0\le U\le1\)、实数 \(1\le k<p\)，
\[
 E_Q[M_a^kU]\le
 \left[\frac{\sqrt{105}}c(2p-1)!!\right]^{k/p}
 \mathcal B(w)^{k/2}(E_QU)^{1-k/p}.
\]
这个 \(U\) 可以依赖完整历史，但概率必须仍是同一 Q；该式不声称任意信息成本或源倒数受根质量控制。

固定非负 \(\ell^1\) 源先经真实临界完整根记录及源截断过限后，上式适用于原临界无限晶格。特别是每个固定实 Gaussian 宽度均有一般界。沿**已有的同一个 SQ 序列**，
\[
 \mathcal B_R\le C\lambda_R^2\log(2+R).
\]
再与旧二阶界 \(E_Q(M_a/\lambda_R)^2\le15/c_R\) 插值，任意固定 \(s>2,\varepsilon>0\) 得
\[
 E_Q(M_a/\lambda_R)^s
 \le C_{s,\varepsilon}[\log(2+R)]^{(s-2)/2+\varepsilon}.
\]
此处固定一个足够大的有限整数矩阶后才得到常数，不把阶乘常数取 \(p\to\infty\) 极限。

## 2. 证明中保留原四标记求和的原因

给完整总电流每个簇独立公平着色，记颜色场为 \(\eta\)。固定电流后，除根簇外的符号均值为零，凸性给 \(M_a^p\le E_\epsilon|\sum_iw_i\eta_i|^p\)。

关键是完成**原四标记求和后**的真实颜色边缘：
\[
 E_QE_\epsilon f(\eta)=
 \frac{E_{\sigma,\sigma'}[X(\sigma)^4 f(\sigma\sigma')]}{EX^4},
\]
其中两个自旋副本分别服从原自由 Ising 概率。对每个有限字符，整数电流的可行边界分配数给出无除法 switching 恒等式，四标记求和才产生非负的 \(X^4\) 倾斜。不能把单个有符号自旋插入当成概率，也没有识别给定原电流历史后的自旋条件律。

非负源 Wick 上界给 \(EX^8\le105V^4\)。双副本重叠偶矩逐项受两个 Gaussian 副本的双线性型控制；协方差矩阵的平方迹恰为 \(\mathcal B\)，条件 Gaussian 矩和凸性给双阶乘平方常数。一次 Cauchy–Schwarz 便给原 \(cV^2\) 归一化下的根矩界。

旧 SQ 的 \(3/2\) 近距离包络平方后，三维壳求和产生一个对数。完整 Gaussian 尾及同点项都保留；不能用尚未证明的临界指数去删除该对数。

## 3. 审查、出处与没有改变的历史费用

NI 为 QOM 唯一新证明作者；TGT 在双件冻结后首次取得证明，完整非作者审查 QOM1–19 和全部限序/法则/归属段，结论 **PASS，必改0，未决0**。作者在实际完整读回审稿及元数据后接受；两原作者对象未改。Root 完整接收四件 1254 LF，另亲读原后续停止点卡 122 LF，不增加第二票。各角色、来源实际读取深度、不可变对象与收发时间见[来源账](../../../proper-q-overlap-moments/source-identities.json)。

已有 switching、簇着色、Wick、SQ/SB、FE/CQT 和原 proper-Q 二阶界均保留原作者信用。HM/TCM/DCI 已给真正同律的高矩接口；QOM 没有把 switched 五标记 \(\Pi\)、FK 质量偏置法则或随机删图双单流核替换为 Q。TCM v1 到 v2 只有两处显示修复，旧审票未扩成新票。

特别地，DCI 给的是
\[
 E_QM_a^3\le90\lambda_R^3/c_R+Y_R/(c_RV_R^2).
\]
即使左边获得上界，也不能反推右边 \(Y_R\) 的上界。同一双真空配置的有序分量、真实条件外域和源求和后才取的正部都不能删除。

[原后续卡](../../../proper-q-overlap-moments/postfreeze-continuation-card.json)记录三条实际尝试的停止点：丢掉 DCI 的负容量项仍只得 \(W_R/\lambda_R\) 损失；Gaussian 根质量不能控制完整无权查询时钟；新 P47 的删图查询根双单流重新求和还保留逆剩余源费用。P47 已付的带上限近目标误差明确归 P47，不重复申报为本批成果。卡中的各作者实际读取属于各自范围，root 未继承其尚未亲读的全部原文或祖先。

这些是已尝试方法的边界，不是所需临界平均界的不可能性。随后仍要寻找真正保留原历史权的估计。原固定纯幂归一化、唯一全实网格极限、全部 Schwartz 矩、非高斯 OS/Euclidean/clustering 及 Möbius/SCT 目标仍为 OPEN。

## 4. 发布范围

本批只在本 unit 增加新原件、canonical、报告、来源账、上批实际回执，并对三个导航作可逆插入；其他 unit 与同 unit 并行接续的未声明叶全部保护。[发布清单](../../../../output/continuation-proper-q-overlap-moments-publication-2026-10-09.json)记录真正采用的父提交、完整树与非强制条件更新；本批安装[第126批真实回执](../../../publication-batch126.json)，后续回执只记录已发生的不可变正文回读。数学程序、枚举、模拟、符号计算及收到 helper 执行均为零。

