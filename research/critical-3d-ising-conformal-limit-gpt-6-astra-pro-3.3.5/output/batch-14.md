# 第十四批：完整后验尾、原 reserve 成本与真实各向异性压强

2026-10-08 UTC。独立研究继续；[完整题面](../input/problem.md) 中的非 Gaussian 共形全标度极限仍未证明。

本批把上一批留下的三个接口向前推进：完整弱观测的非线性尾、原不连接接受平均中的接触成本，以及真实无迹键源的指数可积性。四份新主证明均经过不同作者的完整复核；来源、有限校准和失败机制分开保存。晚到的其他 unit 匹配参照路线进一步改善了固定观测强度的范围，已另行核读并用于调整下一批重点，没有改写四份冻结稿的来源历史。

## 1. 本批结论与原目标的距离

最直接的新结果是：对原 Ising 完整 Gaussian 观测，真正的三次多项式已经能以 \(CQT^2\) 的均方误差逼近完整后验；在同一 SQ 序列上，这给显式的 Binder 依赖和完整 erasure 转移。当 \(\delta_R=o(\alpha)\) 时，原 native 子记录会丢掉至少主阶线性信息，不能借删除单调性把完整记录的非线性结论搬过去。

原电流方面，辅助 reserve 揭示产生准确的指数预算。由此可用原连接概率支付规定深度内的直接接触成本，深度代价仅线性增长；真正待估的是剩下的深层接触和原局部消息。

应力方面，实际两点函数定义的有符号 Gaussian 参照具有小算符范数，但有限铁磁四环明确否定常数一的原 Ising 压强支配。原 Gibbs 单次奇偶消去另外给出了同参数、包括端点的压强比较，留下一个准确的奇子格二次加四次源。

| 分支 | 完整证明 | 非作者独审 | 已证明范围 |
| --- | --- | --- | --- |
| PT | [posterior tail](../work/posterior-tail-response.md) | [PT review](../work/posterior-tail-review.md) | 完整后验多项式余项、全线性消去及稠密弱观测窗口 |
| OP | [odd prediction](../work/odd-prediction-response.md) | [OP review](../work/odd-prediction-review.md) | 显式次数代价、稀疏完整后验、原 native 删除成本 |
| NR | [native recovery](../work/native-recovery-response.md) | [NR review](../work/native-recovery-review.md) | 原两 sourced currents 的 reserve 捕获及接受接触预算 |
| RR | [residual recovery](../work/residual-recovery-response.md) | [RR review](../work/residual-recovery-review.md) | 有符号 Gaussian 参照、原倾斜缺陷积分和真实单次消去 |

原目标仍要求同一固定 \(c>0\)、\(\Delta_\sigma\in(1/2,1)\)，全部实网格的非零强 \(S'\) law 全极限、全部 Schwartz 矩、OS、单位 Riesz 二点、同一 law 的非 Gaussian 性，以及每个有限可容许 Möbius 变换的协变。现有条件性标量归约见 [scalar limit reduction](../work/scalar-limit-reduction.md)：一旦相应非零固定幂全 law 已存在，已有 OS 和二点传递可复用。当前没有构造这个初始全极限，也没有得到正 Binder 下界或特殊共形协变。

## 2. 起点、依赖和同尺度约束

本批起点 main 为 3e02da8521761cc4eb9cde1e75f6026c16565fb2，完整 tree 为 45fb2888826361d9261de65d627c3f58cff23fbf，共 3430 项；242 个本单元原有文件与第十三批记录一致。第十三批数学提交为 [3b4b2841](https://github.com/TheorySwampland/ising-model/commit/3b4b2841bb510f558d2b5cb12cfe517d3673e23d)，记录提交为 fd5316950557f887abd76f943ceccea0662ee659。记录到本批起点之间的两项外部变化不改变所用数学前提。

本批实际采用的 peer 固定奇次数 FO、平方根尺度 SQ、三次 Binder 张量 SB、全次数 Schur DS、Appell AP 及 likelihood GLM，均绑定明确 ref/blob。OP 作者完整重读这些主稿和独审；PT 只采用其实际所需的 SQ、SB、GLM 部分，并重建有限通道步骤。root 的复核读取与作者读取不相互冒领。完整身份和范围见 [batch14-source](../input/batch14-source.json) 及四组 author/review source。

观测分支共同保留原自由临界态和正 Gaussian 源：
\[
 w_x=e^{-|x|^2/(2R^2)},\quad W=\sum_xw_x,\quad
 X=\sum_xw_x\sigma_x,\quad V=EX^2,\quad
 \mathcal X=X/\sqrt V,\quad
 \lambda=E[X\sigma_0],\quad
 \delta_R=-\kappa_4(X)/(2V^2).
 \tag{B14.1}
\]
精细空间估计只在同一既有 SQ 序列 \(R_j=\lfloor n_j/16\rfloor\) 上使用：

- \(W\asymp R^3\)、\(cR^{3/2}\le\lambda\le CR^2\)、\(V\asymp W\lambda\)。
- \(0\le F_i=E[X\sigma_i]\le\lambda\)，且有全空间归一化 \(3/2\) 协方差包络。
- 所有原始标签重复和 Gaussian 源外尾均保留。

这条 SQ 序列没有与另一条 Gaussianizing 序列擅自求交。以下“若 \(\delta_R\to0\)”始终指同一 SQ 列表中的一条子序列，并不证明它存在。

两种完整观测使用
\[
 s_i=\alpha w_i/\lambda,\qquad
 Y_i=\sqrt{s_i}\sigma_i+Z_i,\qquad
 \pi_i=\frac{s_i}{1+s_i},\qquad B=\{i:\xi_i=1\}.
 \tag{B14.2}
\]

\(Z_i\) 是独立标准 Gaussian 噪声，\(\xi_i\) 是独立原 mask，均独立于原自旋。\(P_G,P_E\) 表示归一化目标 \(\mathcal X\) 的完整后验能量；\(q_{1,G},q_{1,E}\) 分别表示各自完整最佳线性预测能量。erasure 的线性系数允许依赖已知 mask。

## 3. PT：真正的完整后验尾

### 3.1 有限实验中的维数无关结论

令 \(K=\sqrt S G\sqrt S\)、\(T=\operatorname{Tr}K^2\)、\(v=E[\mathcal X\sqrt S\sigma]\)、\(Q=\|v\|^2\)。相对独立 Gaussian 噪声的实际 likelihood 为 \(\ell\)，后验分子为 \(n\)，完整后验为 \(M=n/\ell\)。按标准 Hermite 分解记 \(\ell_{2r},n_{2r+1}\)。则真正的三次多项式
\[
 P_3=n_1+n_3-n_1\ell_2
\]
在 \(T\le10^{-2}\) 时满足
\[
 E_{\rm actual}|M-P_3|^2\le CQT^2.
 \tag{B14.3}
\]

该估计控制的是完整后验，包含全部高次数；不是只给出三次系数的形式展开。证明见 PT5–PT15，主要有三步。

第一步对全部有序、可重复的标签使用普通铁磁 Wick 上界。正源展开后，每个分子系数也非负，因而可合法平方并用匹配 Gaussian 参照求和。副本积分给
\[
 \|\ell_{2r}\|_2^2\le\frac{(1/2)_r}{r!}T^r,
 \qquad
 \|n_{2r+1}\|_2^2\le Q\frac{(3/2)_r}{r!}T^r.
 \tag{B14.4}
\]
Gaussian 只用于非负系数包络，原自旋先验未替换。

第二步使用固定 \(L^8\) 的 density 尾和固定 \(L^4\) 的 numerator 尾，再以实际 likelihood 的逆二阶矩换回原输出 law。逆矩由已核 GLM/DSS 的 Hessian 控制、两次 Poincaré 和负参数积分重建。所用 signed-field 定理原文为 [Ding–Song–Sun](https://arxiv.org/html/2107.09243v3)，OU 规范见 [Hariya](https://arxiv.org/html/1707.03163v2)；具体采用范围另在 source 中注明。

第三步先作准确抵消：
\[
 \ell P_3-n
 =n_1(\ell-1-\ell_2)
 +(\ell-1)(n_3-n_1\ell_2)
 -(n-n_1-n_3).
\]
三个项的 \(L^4\) 范数均为 \(O(\sqrt Q\,T)\)。这避免把仅有的无权 \(L^2\) 尾直接乘以 likelihood 逆矩。

对每个固定 \(m\ge1\)，有限递推还给次数至多 \(2m-1\) 的多项式，使均方余项不超过 \(C_mQT^m\)，且仍使用同一个 \(T\le10^{-2}\) 阈值。高阶矩只作用于有限多项式；真正无穷尾始终保持固定 \(L^8/L^4\)。这里没有取得 \(C_m\) 的增长控制，故这条 PT 推论自身不允许次数随尺度任意增长。

### 3.2 消去全部线性空间后的三次增益

令 \(a=(I+K)^{-1}v\)，并把线性回归造成的 spin 部分写成
\(\widetilde{\mathcal X}=\mathcal X-a\cdot\sqrt S\sigma\)。与 covariance-normal-ordered 三次多项式的相关张量为
\(r_{ijk}=\sqrt{s_is_js_k}\,\kappa_4(\widetilde{\mathcal X},\sigma_i,\sigma_j,\sigma_k)\)。
条件于自旋后，最高三次噪声 chaos 不可能被任何线性项消去，故实际 Schur 补给
\[
 0\le q_{3,G}-q_{1,G}\le\frac1{3!}\sum_{i,j,k}r_{ijk}^2.
 \tag{B14.5}
\]
重复指标和 \(1/3!\) 均保留；normal ordering 本身没有被误当作已完成线性正交化。

SQ 上 \(Q\le\alpha\)、\(T\le C\alpha^2L_R\)，其中 \(L_R=1+\log R\)。对有符号回归根保留逐点正源包络，结合已经归属给 peer SB16 的强四阶平方估计，得到
\[
 \frac{P_G-q_{1,G}}{\alpha^3}
 \le C\{\delta_R^{2/3}+\alpha^2L_R^2\}.
 \tag{B14.6}
\]
固定 \(\alpha_0<1\)，允许 \(0<\alpha\le\alpha_0\) 且 \(T\le10^{-2}\)。常数中的 SQ 记录参数固定，不随 \(R,\alpha\) 改变。

### 3.3 完整 erasure 的正确线性基准

PT26 证明
\[
 q_{1,E}\ge q_{1,G}.
 \tag{B14.7}
\]
这里仅构造同协方差的辅助 Gaussian 目标来比较两个线性空间。给定混合背景，若剩余自旋坐标的条件方差为 \(c\le1\)、目标协方差为 \(b\)，一次 erasure 与一次 Gaussian 线性增益之差为
\(\pi b^2(1-c)/[c(1+sc)]\ge0\)；\(c=0\) 时两者皆零。逐坐标交换后得到 B14.7。实际非线性后验始终来自 Ising。

原 Ising signed-pin 半跳与 binary filtering 另给完整能量比较。归一化后
\[
 \frac{P_E-q_{1,E}}{\alpha^3}
 \le C\left\{\delta_R^{2/3}+\alpha^2L_R^2+
                 \frac{\sqrt{L_R}}{\alpha R}\right\}.
 \tag{B14.8}
\]
取明确日程 \(\alpha_R=L_R^{-2}\)，两种完整非线性增益除以 \(\alpha_R^3\) 后分别不超过
\[
 C\{\delta_R^{2/3}+L_R^{-2}\},\qquad
 C\{\delta_R^{2/3}+L_R^{-2}+L_R^{5/2}/R\}.
 \tag{B14.9}
\]
此时 \(E|B|\asymp\alpha_RW/\lambda\ge cR/L_R^2\to\infty\)。因此这是观测数发散的完整记录结论。若同一 SQ 子序列上 \(\delta_R\to0\)，两个 \(\alpha_R^3\) 归一后的非线性增益都趋零；反过来，若能构造这个日程下的正 \(\alpha_R^3\) 增益，则会给该 SQ 上正 Binder 下界。当前没有构造这样的正见证。

有限图先取固定源与固定观测；自由外盒极限后，用完整 \(V\) 移除正源截断，再取 countable 完整观测，最后才取尺度和强度日程。Gaussian likelihood 和 numerator 的一致 martingale 及固定次数 tensor 极限都在 PT §9 与独审 §8 中写出；erasure mask 在固定 \(R\) 几乎处处有限。

## 4. OP：次数可增长，但 native 删除要付真实代价

### 4.1 显式高阶预算

对任意有限正源 \(Y=\sum a_i\sigma_i\)，令 \(v=EY^2\)、\(d=-\kappa_4(Y)\)。OP 由有限 Lee–Yang 乘积、普通 Wick 上界和全部偶分割计数证明，对每个整数 \(m\ge2\)
\[
 \sum_{i_1,\ldots,i_{2m}}\prod_{j=1}^{2m}a_{i_j}
 |\kappa_{2m}(i_1,\ldots,i_{2m})|
 \le (2m)!16^{m-1}v^{m-2}d.
 \tag{B14.10}
\]
这包括每一种物理标签重复。有限 Lee–Yang 原文核对见 [Fröhlich–Rodriguez, Theorem 1](https://arxiv.org/pdf/1205.6643)。标量乘积本身没有被未经证明极化为任意有符号 tensor 支配；普通绝对 cumulant 的归纳和分割成本另行保留。

记 \(P_{d,B}\) 为原 mask \(B\) 上次数至多 \(d\) 的全部自旋多项式的实际 \(L^2\) 投影，系数允许依赖 mask，并定义
\[
 D_m=E_B\{\|P_{2m-1,B}X\|_2^2-\|P_{1,B}X\|_2^2\}.
\]
细算 FO 的 matching family、分数图的最小 cluster 余量和全部低次消去，得到显式界
\[
 \frac{D_m}{\alpha^3V}
 \le e^{Cm^2\log(m+1)}
       \{\delta_R^{1/(m+1)}+R^{-1}\},\qquad m\ge2.
 \tag{B14.11}
\]
这是同一 SQ、同一个初始尺度尾和固定小强度范围的定量结论。于是若 \(\delta_R\to0\)，充分条件
\(m^3\log(m+1)=o(\log\delta_R^{-1})\)、\(m^2\log(m+1)=o(\log R)\)
允许 \(m\to\infty\)。未使用新的场全极限或未知临界指数。

完整原 erasure 后验另有准确基数余项：若 \(G_\infty\) 是其超过 mask 最佳线性的未归一化能量，则
\[
 0\le G_\infty-D_m
 \le V\frac{(\alpha W/\lambda)^{2m+1}}{(2m+1)!}.
 \tag{B14.12}
\]
在 \(|B|\le2m\) 时，奇后验已经是次数至多 \(2m-1\) 的完整函数，故余项只在真实 mask 尾上。固定 \(\epsilon>0\)、\(m>1+3/(2\epsilon)\) 和
\(\alpha\le(\lambda/W)^{1+\epsilon}\) 给一个稀疏完整记录窗口。它与 PT 的观测数发散窗口互补，不能单靠基数估计互相替代。

### 4.2 非线性增益不随删坐标单调

若 \(A\subset B\)，以同一给定目标定义次数至多 \(d\) 的增益 \(D_d(A),D_d(B)\)，各自扣除各自的最佳线性空间；这里下标 \(d\) 是原始多项式次数。记 \(\mathcal L_1(A,B)\) 为线性预测能量损失。实际 Hilbert 空间只保证
\[
 \sqrt{D_d(A)}\le\sqrt{D_d(B)}+
                         \sqrt{\mathcal L_1(A,B)}.
 \tag{B14.13}
\]
原三叶铁磁星图给准确反例：目标为中心与三叶自旋之和，完整四点记录的增益为零，而只保留三叶时
\(D_3=4t^6(1-t^2)/[(1+3t^2)(1+2t^2)]>0\)，\(t=\tanh J\)。
因此删除后增益可以上升，即使叶子相关行很弱也一样。

对本题原 native 记录，沿用已审 NPR 的构造：几何记录来自独立 current，随后在该记录选择的坐标观察一套独立的新鲜自旋，重复根保留。其完整后验能量上界仍为
\(\theta_R=2\delta_R-\delta_R^2\)。完整 erasure 的线性下界则在全部实尺度成立。对两者的原耦合，归一化线性删除成本满足
\[
 E\mathcal L_1(A,B)\ge
       \frac{c\alpha}{(1+\alpha)^2}-(2\delta_R-\delta_R^2).
 \tag{B14.14}
\]
当 \(\delta_R=o(\alpha)\) 时，这是主阶 \(\alpha\) 的损失，不能当作三次尺度 \(o(\alpha^3)\) 误差。强行对完整 \(B\) 线性空间正交化一个 native 见证，还会改变它的 native 可测性。今后的正见证必须在原可测记录和正确线性基准内构造。

## 5. NR：用原连接概率支付浅层接触

### 5.1 原概率空间中的指数等式

固定有限自由图、原非负源、原 partner 权和原根对混合。令 \(r\) 为两条物理 sourced currents 的标记根连接概率，\(\mu\) 为不连接次概率，质量为 \(1-r\)。它与保留全部内部记录的 \(W^2Q^xQ^y\) 表示准确一致；没有另加两条物理 vacuum。

给定两条 current 的完整奇偶，至少一条为奇的边都强制开启，记它们的并集为 \(O\)。这里用并集，双奇边也保留。其余双偶边的正支撑为独立 Bernoulli，参数 \(p_e=\tanh^2J_e\)。将这个同一支撑写成 base 参数 \(\eta p_e\) 和 reserve 参数 \((1-\eta)p_e/(1-\eta p_e)\) 的 OR，\(0\le\eta<1\)。

令 \(r_\eta\) 为 base 已连接概率。对 base 尚未连接的记录，删掉目标根的完整 base 分量 \(C\)，揭示其外的全部 reserve，所得起点分量为 \(K^\circ\)。只剩 cut \(E(K^\circ,C)\) 的 reserve 未读；其 hazard 为 \(Y_\eta\)。首次进入 \(C\) 的路径论证给
\[
 \int(e^{Y_\eta}-1)\,d\mu=r-r_\eta.
 \tag{B14.15}
\]
这不是把接受 law 归一化后再估计；没有出现逆接受概率 \(1/(1-r)\)。已经 base 连接的通道按 \(r_\eta\) 准确扣除，所有未带标记的 base 分量也参与探索。

返回最终不连接内部记录后，每条双偶正边以独立概率 \(\eta\) 保留为 base 边。若 \(\kappa_{\eta,L}(v)\) 为 \(v\) 被目标根捕获的概率，\(\ell_e=\log\cosh J_e\)，则
\[
 \int\sum_{e=\{u,v\}\in E(K,L)}
       \ell_e\kappa_{\eta,L}(v)\,d\mu
 \le\frac{r-r_\eta}{2(1-\eta)}.
 \tag{B14.16}
\]

### 5.2 线性深度代价与未支付余项

收缩 \(L\) 内全部 \(O\) 分量，以双偶正边数定义从目标根到 \(v\) 的距离 \(d_L(v)\)。对整数 \(D\ge0\)，若 \(T_D\) 是跨 \(K,L\) 的、目标侧深度至多 \(D\) 的直接接触成本，则
\[
 \int T_D\,d\mu\le c_Dr,\qquad
 c_0=\tfrac12,\qquad
 c_D=\frac{(D+1)^{D+1}}{2D^D}\le\frac{e(D+1)}2\quad(D\ge1).
 \tag{B14.17}
\]
证明取 \(\kappa_{\eta,L}(v)\ge\eta^{d_L(v)}\)，再优化 \(\eta=D/(D+1)\)。距离零直接取 \(\eta=0\)，不以未定义的商处理。对全部深度还可积分得到 \((d+1)^{-1}(d+2)^{-1}\) 权重下的 \(r/2\) 预算。若采用“两侧任一侧浅”的事件，则需额外因子二。

与旧 AD 的原部分域插入成本、AC 的原接受坏历史尾接合，令 \(h\) 为对应独立完整簇相交概率，\(\mathcal R_{D,\epsilon}\ge0\) 为好历史内深层直接接触加全部原 AD 偶消息，则
\[
 r\ge
 \frac{[h-2\mathcal R_{D,\epsilon}-2\epsilon]_+}
      {1+2c_D-2\epsilon},\qquad 0<\epsilon<1/2.
 \tag{B14.18}
\]
浅层直接接触现已支付，分子是否严格正仍未知。\(D,\epsilon\) 应先固定再取尺度极限；让深度随尺度增长会付增长分母。AC 的尾只在其原混合 law 内使用，不能搬成任意固定奇偶纤维的相同尾。

失败记录说明两个限制有实质内容。空奇偶路径上的准确成本/连接比随 \(D+1\) 增长，排除一般图上深度无关的常数。另一合法立方盒记录由奇 plaquette 与双偶短走廊交替组成，每个正偶分量最多三点，抽稀距离仍可任意大。它是正权但可能很稀有的记录，不是对原临界平均的反例；作用是阻止把“小偶装饰”误当作逐点深度控制。

## 6. RR：有符号 Gaussian 成功后，仍须原 Gibbs 压强

### 6.1 小核来自实际有符号梯度结构

保留原无迹键源 \(F_N=\sum_e b_{N,e}\sigma_{e_-}\sigma_{e_+}\)，系数是固定 Schwartz profile 的中心边平均，幅度 \(N^{-3/2}\)，非零方向系数 \(u\) 满足 \(\sum_i u_i=0\)。其 \(\sum_e b_e=0\)，故原 Ising 上可准确写成带符号梯度平方。对同两点函数的 Gaussian 场必须额外保留 \(\sum_xd_x\varphi_x^2\)，其中 \(d_x=\frac12\sum_{e\ni x}b_e=O(N^{-7/2})\) 带 Schwartz 衰减。

实际 Fourier 红外二次型界来自 [Aizenman–Duminil-Copin–Sidoravicius](https://arxiv.org/pdf/1311.1937v3) 中的已发表输入；先亚临界周期极限、去零模式，再取自由临界左极限。它不能由逐点绝对 IR 包络随意替代。梯度 Fourier 乘子消掉分母，对角补偿也受控，最终 Gaussian 二次型核满足
\[
 \|K_N^{G}\|_{\rm op}=O(N^{-3/2}),\qquad
 \|K_N^{G}\|_{\mathsf S_2}^2=O(1),\qquad
 \operatorname{Tr}K_N^{G}=0.
 \tag{B14.19}
\]
这与上一批发散的绝对端点包络是不同对象。

Gaussian 压强 \(\Gamma_N(t)=-\frac12\log\det(I-2tK_N^G)\) 的高阶余项因此消失；同参照方差有严格正极限系数
\(\kappa_G=2\int[\sum_i u_i(1-\cos k_i)]^2g(k)^2\,dk/(2\pi)^3\)。得到的是辅助 Gaussian law、固定阶矩与固定有限参数 Laplace 极限，没有识别它与原 Ising 的 \(\kappa\)。

### 6.2 原模型不能由常数一 Gaussian 支配

同耦合自由四环上取 \(Q=(\sigma_a-\sigma_d)(\sigma_b-\sigma_c)\)，令 \(c=\cosh4\beta\)。原 law 和准确同协方差 Gaussian 参照分别满足
\[
 \operatorname{Var}_{I}Q=\frac{16}{c+3},\qquad
 \operatorname{Var}_{G}Q^G=\frac{64}{(c+3)^2},\qquad
 \operatorname{Var}_{I}Q-\operatorname{Var}_{G}Q^G
 =\frac{16(c-1)}{(c+3)^2}>0\quad(\beta>0).
 \tag{B14.20}
\]
这里每行 signed 系数和本来就为零；失败不是遗漏对角补偿造成。它排除普遍常数一比较，未排除非最优常数或三维临界中特殊的统一指数界。

令原压强 \(\Pi_N(t)=\log E_Ie^{tF_N}\)，\(\mathcal D_N=\Pi_N-\Gamma_N\)。固定 \(s>0\)，并取 \(2s\|K_N^G\|_{\rm op}<1\) 的尺度；每个固定 \(s\) 在所有充分大 \(N\) 上满足此条件。两个参数方向都满足准确公式
\[
 \mathcal D_N(\pm s)
 =\int_0^s(s-r)\left\{
     \operatorname{Var}_{I,\pm r}(F_N)
     -2\operatorname{Tr}\!\left[(K_N^G)^2(I\mp2rK_N^G)^{-2}\right]
                       \right\}\,dr.
 \tag{B14.21}
\]
大尺度上原绝对指数矩一致有界等价于两端 \(\mathcal D_N(\pm s)\) 一致有界；有界尺度区间由原有界源补齐。若实际倾斜方差超额的正部积分有统一预算，便可关闭原指数接口。零倾斜的全部固定矩或二阶极限本身不足以证明它；RR 保留了所有固定矩良好而任意指数矩发散的抽象罕见尖峰例，未称其为原 Ising 反例。

### 6.3 原 Gibbs 单次奇偶消去

条件于全部奇自旋，偶点独立。写 \(B_x=\sum_{y\sim x}b_{xy}\sigma_y\)，\(m_x=\tanh(\beta_c\sum_{y\sim x}\sigma_y)\)，\(M_N=E[F_N\mid\sigma_{\rm odd}]=\sum_{x\ {\rm even}}m_xB_x\)。从准确 \(\log\cosh\) 条件压强直接得到，对每个实 \(t\)，
\[
 0\le\Pi_N(t)-\log Ee^{tM_N}
 \le3t^2\sum_e b_{N,e}^2=O(t^2).
 \tag{B14.22}
\]
参数不损失，所以这里包括同参数端点的绝对指数矩等价。它比先用 Hölder 比较旧 Gram residual 的开指数半径更强，但 \(M_N\) 所需的统一指数矩仍待证明。

减去每个 star 的系数均值，仅使条件预测 \(M_N\) 改变 \(O(N^{-1/2})\) 的一致误差，得到零 star 和的 \(M_N^0\)。六点 Walsh 恒等式把它准确写成二次和四次项，其系数分别为
\((2\tanh2\beta+\tanh4\beta)/8\) 和 \((\tanh4\beta-2\tanh2\beta)/8\)。后者为负，不能丢掉。原奇子格边缘包含多体相互作用，不能再把它当作近邻 pair Ising 重复使用同一个条件独立论证。精确的剩余对象因此已经明确：真实奇边缘下这个二次加四次源的压力。

## 7. 晚到 peer 进展改变了观测路线的下一步

有界晚期刷新固定于 main 26ebc3e8e93ce3faa28c11520a2e28e4aba868c7，完整 tree 6ec83cf6e6d01aa934d2c44a650fbce18c035067，共 3480 项；本单元原有 242 个 blob 仍全部一致。该快照相对起点的外部变化由完整 tree 差记录，不把全部变化都称为全文阅读。

3.3.3 的 [matched-reference complete posterior](https://github.com/TheorySwampland/ising-model/blob/26ebc3e8e93ce3faa28c11520a2e28e4aba868c7/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/matched-reference-complete-posterior.md) 和 [独审](https://github.com/TheorySwampland/ising-model/blob/26ebc3e8e93ce3faa28c11520a2e28e4aba868c7/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-matched-reference-complete-posterior.md) 已由 root 完整读完并重建新有限通道论证；另一个非作者分支核读匹配 likelihood 主稿及独审。精确范围和归属见 [late screen](../input/batch14-late-screen.md)。

这条路线以同协方差 Gaussian 为参照，利用准确 Fisher 消去把控制量从 \(\operatorname{Tr}K^2\) 换成 SQ 上 \(O(\alpha^3)\) 的 \(\operatorname{Tr}K^3\)。更强的原 Gaussian 观测与较弱观测之间的 Mehler 传递必须保留梯度修正；它给完整 matched numerator 的加权指数 Hermite 尾。固定次数再用已发表 FO 的绝对 source-fold 控制。

其已审结论是：每个固定小正 \(\alpha\)，同一 SQ 上每个固定 \(m\ge2\)，归一化目标下
\[
 \frac{P_G-q_{1,G}}{\alpha^3}
 \le C_m\delta_R^{1/(m+1)}
       +C\alpha^{-2}(2/3)^{2m};
 \tag{B14.23}
\]
完整 erasure 超过同一个确定线性 score 的能量另加 \(C\sqrt{L_R}/(\alpha R)\)。这个 erasure 基准不等同于 mask 自适应最佳线性，但后者能量至少一样大，故同样给其非线性增益上界。

先固定 \(m,\alpha\)，在同一 SQ 子列取 \(\delta_R\to0\) 的尺度极限，再令 \(m\to\infty\)，完整归一化增益趋零。该结论不要求 PT 的对数缩弱日程，因而固定强度的后验次数尾不再作为本单元下一批的开放任务。PT 保留更直接的显式三次误差和 \(\delta^{2/3}\) 定量窗口；OP 保留已明确算出的次数成本和原 native 删除障碍。新的主要问题是同一原记录中正见证或几何平均，不是继续重复已经关闭的完整通道上界。

四份冻结稿的主定理不依赖这份晚到链。这里的复用没有把“若 Binder 消失则完整后验趋线性”改写成“Binder 已严格正”，也没有把固定强度次序换成任意变化强度的统一极限。

## 8. 复核、有限校准与失败记录

作者/审者分工为：root 写 PT、审 OP；nonlinear_frontier 写 OP、审 PT；accepted_geometry 写 NR、审 RR；spectral_coercivity 写 RR、审 NR。四份完整复核均为 PASS，范围按各 source 保留。OP source 的一个论文题名在 root 核对时更正，正文未变；该单字段逆变准确再现旧 blob。PT 初次来源脚本发现本地 root AGENTS 比远端多一个末尾 LF，校验停止后改用远端准确字节，没有修改 root 文件。

最终结构检查还发现 RR 作者稿一处 even 子格内联求和中的字面 CR。作者仅作可逆 TeX 字节修复，非作者核对逆变与原证明一致，再更新 author/review 来源及最终绑定审计；没有改变数学公式或重跑有限实验。

[source binding audit](../input/batch14-source-binding-audit.json) 对 16 个最终对象、8 份 source、其递归身份记录和全部 author/review 绑定作核对；33 个唯一固定 ref/path/blob 均与起点树匹配。它是身份与链接审计，不扩大任何人的数学阅读范围。晚到材料另立记录，不逆写进原冻结源。

七组有限校准保存于 [check](../check/README.md)。

| 校准 | 实际检查 | 范围边界 |
| --- | --- | --- |
| PT 作者 | 11 层 Hermite、6 个三次 Schur、72 个二自旋线性比较 | Fraction 精确代数，含重复标签 |
| OP 作者 | 分割生成常数至 \(m=12\)，四组十六态星图 | 有限次数/有限原模型，不替代次数增长证明 |
| NR 作者 | 46656 个指数等式、212992 个捕获距离不等式 | 条件 Bernoulli 边环境，允许比合法 current 纤维更广的强制图 |
| RR 作者 | 四环、64 个梯度恒等式、768 个 Walsh、3072 个条件压强例 | 精确代数与浮点诊断分列；显式 torus Gaussian 不冒称原临界协方差 |
| PT 非作者 | \(m=1,\ldots,8\) 形式商对独立 \(\tanh\) ODE 系数 | 低阶残差准确消零，三次首误差常数 \(84/5\) |
| NR 非作者 | 552 个原 \(W^2\) 内部记录、192 个捕获等式 | 6116 物理状态、49700 标签状态；原有限正源混合，整数计数解析求和 |
| RR 非作者 | 四环、960 个 Walsh、原八自旋立方图 240 个条件矩母函数 | 原有限 Gibbs law；非三维临界模拟，部分对数比较为浮点校准 |

归档的路径修补、原输出和实际执行者见 [check integration](../input/batch14-check-integration.json)。三个脚本只改输出定位后运行可接续副本，其余逐字保存；重新执行同一有限算法不被登记为新的数学独审。四环、星图、路径、plaquette 和罕见尖峰分别针对明确的推理跳跃，均未被外推为本题模型的反例。

## 9. 可接续的下一批

优先级按本批证据调整如下。

1. **原接受几何。** 固定 \(D,\epsilon\)，估计 B14.18 中 \(\mathcal R_{D,\epsilon}\)，或寻找与它同一个原 source/partner/\(W^2\) law 的正概率 reserve 证书。现在浅层接触已经有预算，需避免把资源继续投入只改善单个偶分量尾。
2. **原 native 可测正见证。** 完整后验上界已更强，但在 \(\delta_R=o(\alpha)\) 时，删除成本仍至少为主阶 \(\alpha\)。应直接构造在原记录内的非线性方向和可控制范数，或证明实际删域/连接平均有严格正余量；先保留它的可测性与最佳线性基准。
3. **真实各向异性倾斜。** 研究 B14.21 的原倾斜方差超额，或 B14.22 之后的真实奇边缘四次源。Gaussian 小核和原 Gibbs 一次消去均可复用，常数一 signed 比较及重复 pair-decimation 已有明确失败理由。
4. **全题量词。** SQ 上的局部接口不能替代全部实网格、固定纯幂和唯一 law。所有可能产生正缺陷的步骤继续检验其源和尺度是否与原场归一相容；Ward、接触减项和 Möbius 路线仍须在同一实际 law 上接通。

准确发布回执只在实际提交、预期父提交的非强制更新及远端回读后生成；本报告不预填未来提交。论坛如有交流，将链接实际发布的证明和独审并保存原文，不等待回复才继续原研究。
