# 完整擦除通道全小强度上界的完整非作者复核

2026-10-08 UTC，第十四批。复核者：root；作者：erasure14。**结论：EC1–EC32 通过，按原稿列明的同一 SQ 输入及 US/MP 依赖接纳。** 我在作者稿冻结后完整阅读 351 行，独立重构 likelihood/Walsh、正图展开、完整线性残差、全次数 Gaussian 矩母函数和强度分割。native14 另行完成 [EC factorial 重点独审](review-erasure-factorial-batch14.md)；我已全文阅读该 175 行审稿。两项复核分工及实际来源深度分别保留。

## 1. 绑定对象、原测度和实际目标

对象为 [erasure-complete-small-strength-batch14.md](erasure-complete-small-strength-batch14.md) 的冻结数学 v1：**24110 UTF-8 bytes / 351 LF**，SHA-256 为 8578af6903ca7c6b04190018bb39ee07f720f73702b3cf8dc61b99dc9665be38，Git blob 为 c8f05dee49f7c6e326feee4252a8048acf50ca44。

同一临界自由无限态、全正高斯源 \(w\)、同一预定 SQ 半径列保持不变：

\[
X=\sum_iw_i\sigma_i,\quad F_i=E[X\sigma_i],\quad
\lambda=F_0,\quad W=\sum_iw_i,\quad
V=EX^2,\quad \delta=-\kappa_4(X)/(2V^2).
\tag{ER1}
\]

原始独立掩码的概率始终是
\(\pi_i=(\alpha w_i/\lambda)/(1+\alpha w_i/\lambda)\)。
每个实际有限掩码 \(B\) 的线性空间包含其全部单自旋，允许系数依赖完整掩码：

\[
\Delta_B=\|E[X\mid\sigma_B]\|_2^2-\|P_{1,B}X\|_2^2,\qquad
A_E=\frac{E_B\Delta_B}{\alpha^3V}.
\tag{ER2}
\]

标记未入选的 flags 留在实验中。独立掩码本身没有目标信息，故逐掩码直接积分就是完整记录的上述基线。不存在先换成某个 Gaussian 线性量再声称减去完整 erasure 线性的步骤。

核心新断言 EC6 是：每个固定 \(M<\infty\)，当
\(0<\alpha\le\alpha_*\) 且 \(\alpha^2W/\lambda\le M\) 时，

\[
A_E\le C_M\{\delta^{2/3}+R^{-1}+\alpha^2(1+\log R)^2\}.
\tag{ER3}
\]

尺度阈值只可依赖 \(M\) 和固定模型常数，不依赖所选正强度。EC7 在整个 \(0<\alpha\le R^{-3/4}\) 上适用；EC8–EC9 再与已有 US 组合为全固定小区间的一致正向蕴含。这不是任何 erasure 下界；后续 EL 的接续及其来源另审。

## 2. 读取和来源边界

本批 peer 固定点为 6e7c48b5a02105e248f7ca77c085e90682216006。原 SB 完整字符串为 24761 bytes / 380 LF，blob b8d267416c47a9aa9f248b79839e96772333d1fd，与当前完整树相符。我本批实际新读 SB 190–380 行，完整重构其原 good row、重复指标和 SB28–SB32 坏掩码机制；SB 1–210 的 source/weak-moment 证明保留上一批已读取并审计的输入。本次还按 EC 的新权重重新核算每个空间量和幂次。这个范围声明不是对 SB 全部历史上游论文的再次审查。

Ding–Song–Sun 的 [v3 原文](https://arxiv.org/html/2107.09243v3) 本批重开模型与 Theorem 1.1 的实际 signed/infinite-field 条件，重点读取 introduction 48–77 行。单钉半跳跃的适用条件由原文直接核对；没有宣称重新证明其完整双重归纳。native14 独审也分别进行了这一原文核对。Gaussian 与 erasure 的 US 比较、US/MP 的固定次数上界保持第十三批完整审查的依赖与量词；没有把 MP 更高 Ursell 输入从组合定理中删除。

以下新论证的三次及全 raw-moment 小强度部分，只用四阶非正性、普通 Ising 偶矩 Wick 上界、零场 GKS 和 DSS 单钉比较；不需要六阶及以上 Ursell 的符号。源张量和空间估计仍按 EC4–EC5 明确继承。

## 3. 钉点密度和带 good 条件的正图展开

依次揭示掩码中的不同自旋，记新自旋的条件均值为 \(m_i\)。单调性和 spin flip 把实际正负 pins 的绝对均值夹在全 plus pins 的均值之下。添加一个 plus pin \(j\) 的均值增量等于其半跳跃 \(a_{ij}\) 乘 \(1-m_j\)；在全 plus 背景 \(m_j\ge0\)。DSS 以新位置作无穷大扰动、旧共同 pins 作零扰动，给 \(0\le a_{ij}\le G_{ij}\)。由零背景开始，得到
\(|m_i|\le\sum_{j\text{ 已揭示}}G_{ij}\)。

另由最近邻有限能量，未被钉住的 \(i\) 始终满足 \(|m_i|\le t_*<1\)。对 \(c_*=-\log(1-t_*)/t_*\)，有
\(-\log(1-u)\le c_*u\) 于 \(0\le u\le t_*\)。所以原自旋边际相对独立公平符号的密度满足

\[
\ell_B=\prod_i(1+\varepsilon_i m_i)\ge e^{-c_*\tau_B},
\qquad \tau_B=\sum_{\{i,j\}\subset B}G_{ij}.
\tag{ER4}
\]

每个无序 pair 只出现一次。此处若退化成 \(e^{-C|B|}\)，将不能取得需要的 \(\alpha^2W/\lambda\) 尺度；作者确实保留了 pair 量。

对称 \(G\in[0,1]\)、\(G_{ii}=1\)、原概率满足 \(\sup_i\sum_j\pi_jG_{ij}\le\alpha\)。在 hereditary good event
\(\max_{i\in B}\sum_{j\in B\setminus i}G_{ij}\le q_0<1\)
上，展开 \(e^{c\tau_B}\) 为正边图。每个连通支持 \(S\) 在删去其余点后仍 good，故内部 pair 总和至多 \(q_0|S|/2\)。先保留这一限制，再对 connected graph 选 spanning tree 并补足所有非树边，得到

\[
\mathbf1_{\mathsf G(S)}
\sum_{\text{connected }H\text{ on }S}\prod_{e\in H}(e^{cG_e}-1)
\le e^{cq_0|S|/2}(ce^c)^{|S|-1}
       \sum_{\text{trees }T\text{ on }S}\prod_{e\in T}G_e.
\tag{ER5}
\]

固定 \(k\)-label tree，留下最后一条边不积分，其余 \(k-2\) 片叶各支付 \(\alpha\)。最后两个端点保留 distinct，其总权重为 \(2B_2\)，其中 \(B_2=\sum_{i<j}\pi_i\pi_jG_{ij}\)。Cayley 树数和无序支持的 \(k!\) 给
\(2k^{k-2}B_2\alpha^{k-2}/k!\)。
因此固定足够小的 \(\alpha\) 使所有 \(k\) 的树活动可和。把原图分解成互不相交连通支持后，独立 flags 给各支持的乘积概率；之后才去掉互不相交限制并作指数上界。结论为

\[
E_\pi[\mathbf1_{\mathsf G}e^{c\tau_B}]\le e^{C_cB_2}.
\tag{ER6}
\]

这不是任意吸引格气的无条件指数矩声明。native14 的独审另给了显式小强度阈值和几何级数常数。

强制 \(T\subset B\) 时，其余 bits 保持原始独立律。在 good event 上
\(\tau_B-\tau_{B\setminus T}\le q_0|T|\)，且 \(B\setminus T\) 仍 good。由此直接得到

\[
E_\pi[\mathbf1_{\mathsf G}e^{c\tau_B}\mathbf1_{\{T\subset B\}}]
\le e^{C_cB_2}K_c^{|T|}\pi_T,\qquad K_c=e^{cq_0}.
\tag{ER7}
\]

不用额外的 rooted-cluster 假设。重复 flags 必须先用 \(\xi_i^r=\xi_i\) 化简，每个 distinct union site 再支付一次 \(K_c\pi_i\)。令 \(p_i=K_c\pi_i\)，取共同小强度使 \(p_i\le1\)，所有固定正系数多项式便由该辅助独立律控制。最后
\(B_2\le\alpha^2V/(2\lambda^2)\le C\alpha^2W/\lambda\)，所以 ER3 的前提恰好把总指数费用限制在 \(C_M\)。

## 4. 完整线性减除与三次指标校准

在 good mask 上 \(G_B=I+C_B\)、\(\|C_B\|_\infty\le q_0\)。绝对 Neumann 级数给
\[
b_B=G_B^{-1}F_B,\quad
|b_{B,i}|\le\lambda/(1-q_0),\quad
Y_B=X-b_B\cdot\sigma_B .
\]
不需要 \(G_B^{-1}\) 的逐项非负性。

令
\(r_B(\varepsilon)=E[Y_B\prod_{i\in B}(1+\varepsilon_i\sigma_i)]\)。
其 Walsh 系数为 \(r_{B,S}=E[Y_B\sigma_S]\)。奇偶性去掉偶次数，完整 normal equations 去掉所有单点项。原 likelihood 恒等式及 Parseval 给

\[
\Delta_B=E_{\rm fair}\frac{r_B(\varepsilon)^2}{\ell_B(\varepsilon)}
\le e^{c_*\tau_B}
       \sum_{\substack{S\subset B\\ |S|\ge3\ {\rm odd}}}r_{B,S}^2.
\tag{ER8}
\]

这里先减真实 complete linear，再作绝对值和正多项式界。没有在 mask-dependent 有符号逆矩阵上直接施加 ER7。

对 distinct triple \(S=\{i,j,k\}\)，Wick pair 项由 \(E[Y_B\sigma_i]=0\) 精确抵消：
\[
r_{B,S}=-U_X(i,j,k)+\sum_{\ell\in B}b_{B,\ell}U(\ell,i,j,k).
\tag{ER9}
\]

我分别重算 outside mean、outside repeated index 与 inside feature index：

1. 源项用 \(A_3=\sum w_iw_jw_kU_X^2\le CW\lambda^4\delta^{2/3}\)，支付三次 \(p_i\le C\alpha w_i/\lambda\)，得 \(C\alpha^3V\delta^{2/3}\)。outside mean 由同一正源控制，多一个 \(\alpha^2\)。
2. outside 平方的对角项只有一个新的 \(\pi_\ell\)，所以费用为
   \(\lambda^2(\alpha/\lambda)^4 A_4\le C\alpha^4\lambda^2\)，除以 \(\alpha^3V\) 后为 \(C\alpha\lambda/W\)。
3. inside 用 \(U(i,i,j,k)=2G_{ij}G_{ik}\)，保持三个原 feature flags。平方和至多
   \(C\alpha^3WR^2/\lambda\)，归一后为 \(C(R/\lambda)^2\)。

这给 EC23。除以完整原始归一化后，所有 \(\alpha\)、\(\lambda\)、\(W\)、\(V\) 的幂都相符。此处未调用 top-degree Schur coercivity；真正全次数尾在下一节处理。

## 5. 全奇次数尾：Gaussian 生成函数的独立核算

对奇数 \(|S|\ge5\)，令 \(M(T)=E\sigma_T\) 于偶集合、\(H(S)=E[X\sigma_S]\)。GKS 保证这些原始矩非负。先把 \(|b_{B,\ell}|\) 换成其 good-mask 上界，再平方并按原 union flags 求期望，得到 EC25 的三组正项：

\[
\begin{aligned}
&(1+\alpha^2)\sum_{\substack{|S|\ge5\\\text{odd}}}p_SH(S)^2,\\
&\lambda^2\sum_{\substack{|T|\ge6\\\text{even}}}|T|p_TM(T)^2,\\
&\lambda^2\Big(\sum_i p_i\Big)
          \sum_{\substack{|T|\ge4\\\text{even}}}(|T|+1)p_TM(T)^2 .
\end{aligned}
\tag{ER10}
\]

第二项的 \(|T|\) 是 outside diagonal 指标加入原奇集合的选择数；第三项的 \(|T|+1\) 是 inside 平方的 Cauchy 因子，删去的那个 inside 点另付一次总 inclusion mass。这些因子不随实际 \(|B|\) 无控制增长。native14 也独立核对了这个 flag 接口。

取实际半正定协方差 \((V,F,G)\) 的辅助 Gaussian 向量 \((g_X,g_i)\) 及独立副本，允许目标在观测线性空间中而使联合协方差退化。\(A=\sqrt P G\sqrt P\)、\(v=\sqrt P F\)。普通 Ising Wick domination 允许把上述正矩平方逐项由 Gaussian 矩平方控制，包括重复物理标签。直接 Gaussian 积分给

\[
\mathcal D(t)
=E\exp\!\Big(t\sum_i p_i g_i g_i'\Big)
=\det(I-t^2A^2)^{-1/2},
\]
\[
\mathcal N(t)
=E\!\left[g_Xg_X'\exp\!\Big(t\sum_i p_i g_i g_i'\Big)\right]
=\mathcal D(t)\,t\,v^{\mathsf T}(I-t^2A^2)^{-1}v .
\tag{ER11}
\]

我另由条件 Gaussian 回归核对第二式：两份观测 Gaussian 在耦合指数倾斜下的交叉协方差为
\(tG\sqrt P(I-t^2A^2)^{-1}\sqrt P G\)；
将两侧目标回归系数代入，剩下正是显示的 \(v\) 二次型。目标的独立回归残差没有跨副本贡献。

指数展开的有序 \(k\)-tuples 带 \(1/k!\)。所有 distinct tuples 恰给 ER10 中的无序集合系数，其余重复 tuples 只为这个非负 Gaussian 上界添加项。它们不是把重复的 erasure bits 当成了不同独立 bits。

写 \(\kappa=\|A\|\)、\(T_2=\operatorname{Tr}A^2\)。当 \(\kappa\le1/4\)、\(T_2\le1\) 时，
\(\log\mathcal D(t)=\frac12\sum_{j\ge1}t^{2j}\operatorname{Tr}A^{2j}/j\)，并有
\(\operatorname{Tr}A^{2j}\le T_2\kappa^{2j-2}\)。
所有系数非负，在 \(t=2\) 处控制尾并用 \(k\le2^k\) 支付次数，得到

\[
\begin{aligned}
\sum_{k\ge4}(k+1)[t^k]\mathcal D
   &\le C(T_2+\kappa^2)^2,\\
\sum_{k\ge6}k[t^k]\mathcal D
   &\le C(T_2+\kappa^2)^3,\\
\sum_{k\ge5}[t^k]\mathcal N
   &\le C|v|^2(T_2+\kappa^2)^2.
\end{aligned}
\tag{ER12}
\]

例如首个四阶尾包含 \(T_2^2+T_2\kappa^2\)，六阶尾包含 \(T_2^3+T_2^2\kappa^2+T_2\kappa^4\)；\(\mathcal N\) 的 resolvent 再给 \(\kappa^{2j}|v|^2\)。因此上述幂并未漏掉一个较低阶项，也没有未经控制的随 degree 增长的常数。

原 spatial package 和 \(\pi_i\le\alpha w_i/\lambda\) 给
\[
\kappa\le C\alpha,\quad T_2\le C\alpha^2L,\quad
|v|^2\le C\alpha V,\quad
\sum_i p_i\le C\alpha W/\lambda,\qquad L=1+\log R.
\]
ER3 的前提还给 \(\alpha^2\le C_M/R\)，故同一个尺度阈值保证 ER12 的小范数条件。代入 ER10 得
\(C_M(\alpha^5VL^2+\lambda^2\alpha^6L^3)\)。
除以 \(\alpha^3V\) 后，最后一项为
\(C_M\alpha^3(\lambda/W)L^3\le C_M\alpha^2L^2\)，因为 \(\lambda/W\le C/R\) 且 \(\alpha\) 有固定上界。这核对了 EC29 的完整全次数余项。

## 6. 原始坏掩码费用和整个强度区间

我本批新读并重构 SB28–SB32。其 \(q_0=1-\eta/2\) 正是 EC 使用的 good row；不同点 \(G_{ij}\le1-\eta\)。令 \(\ell=\lceil R^{1/12}\rceil\)。若一个已入选 root 的行超标，则它要么有两个不同近邻同时入选，要么远尾超过固定阈值。前者支付 root 加两个邻点的三份原 flags。后者使用

\[
\prod_j(1+\xi_j(e^{sa_j}-1))-1-\sum_j\xi_j(e^{sa_j}-1)
\]

这个从二次 distinct flags 开始的非负 factorial remainder；其远尾概率为 \(C\alpha^2\ell^2e^{-c\ell}\)。root 不在远和中，与其独立，求和时再保留 \(\sum_z\pi_z\le\alpha W/\lambda\)。于是

\[
P_\pi(\mathsf G^c)
\le C\alpha^3\left(
\frac{W\ell^6}{\lambda^3}
+\frac{W\ell^2}{\lambda}e^{-c\ell}\right)
\le C\alpha^3R^{-1}.
\tag{ER13}
\]

指数 Markov 的尺度阈值对所有 \(0<\alpha\le\alpha_*\) 一致；countable 非严格阈值事件用非负 factorial 展开的极限处理，不能误写成有限窗口阈值事件的直接并。

坏掩码上使用 \(0\le\Delta_B\le V\)，不需要逆矩阵或 \(e^{c\tau_B}\) 的坏集矩。坏集费用属于原 \(\pi\) 律，辅助 \(p=K\pi\) 仅用于 good-mask 正系数上界。ER8–ER13 遂证明 ER3。

若 \(0<\alpha\le R^{-3/4}\)，则 \(\alpha^2W/\lambda\le C\)，且 \(\alpha^2L^2\le CR^{-1}\)，给 EC7。若 \(\alpha>R^{-3/4}\)，已有 US 比较给
\(A_E\le A_G+C\sqrt L/(\alpha R)\)，所以误差至多 \(CR^{-1/4}\sqrt L\)。结合 US 的任意固定 \(m\) 上界，得到

\[
\sup_{0<\alpha\le\alpha_0}A_E
\le C_m\delta^{1/(m+1)}+C(2/3)^m+CR^{-1/4}\sqrt L.
\tag{ER14}
\]

低强度部分的 \(\delta^{2/3}\) 可由 \(\delta^{1/(m+1)}\) 吸收，因 \(0\le\delta\le1\)。先固定 \(m\)，在任意同一 SQ 子序列令 \(R\to\infty\)，再令 \(m\to\infty\)，便得 EC9。没有评估沿尺度变化的 \(C_m\)，没有换源、换掩码或相交另一列。本文正向证明不需要 native Binder floor；把 ER14 的空间余项用该 floor 吸收是 EL 另行明确的组合。

## 7. 完整记录与计算范围

有限 pins 的 likelihood、矩及 Walsh 恒等式先在有限自由盒成立。原 infinite-state \(G\) 可以逐项支配该盒的单钉影响和 good row。先取固定源与固定观测支持的自由体积极限，有限 pin atoms 有正概率，有限 Gram 逆连续。再以确定性 \(\ell^1\) 尾去掉目标源截断；投影和条件期望的 \(L^2\) 收缩使能量传递对掩码一致。只有得到真正无限态全源后才使用其 SQ 张量预算，不假设四阶 Ursell 对外盒单调。

固定 \(R,\alpha>0\) 下 \(\sum_i\pi_i<\infty\)，原完整 mask 几乎必然有限；增加观测窗口最终与这个同一 mask 完全相等。能量由 \(V\) 支配，正图及正矩级数用单调收敛，坏集用有界收敛。所有步骤先于尺度/强度日程极限，不要求外盒收敛率。

我全文读取了 [checker](../check/erasure_complete_small_strength_batch14.py) 及其 JSON，并在 scratch 的逐字节副本上用 uv run 独立重跑一次，以免覆盖作者捕获。结果与原 JSON 逐字节一致。它在路径、可嵌入立方格的六叶星和单位立方体三种真实有限 Ising 模型上，用精确有理数核对 112 个掩码、1053 个后验 atoms 的完整线性/Walsh 恒等式，以及 4785 个包含重复标签的普通 Wick 不等式和 Gaussian 生成函数到 degree 8 的系数。存在 13 个非零五次及以上系数，尾校准不全退化为零。

pin 密度指数和有限图指数不等式部分采用浮点并声明容差；它们不是精确渐近证明。有限校准不替代本稿解析审查、不验证临界空间估计，也不证明任何正的原始增益。

## 8. 接纳范围

新 complete posterior 上界及其 all-small-strength 正向蕴含通过；完整线性减除、所有剩余奇次数和任意快速趋零的强度均已保留。native14 的独立重点复核与这里的完整重构相容，没有必须修改的作者数学项。

这解决了上一批 erasure 比较在极小 \(\alpha\) 下的误差缺口。该结论仍允许 \(\delta_R\to0\)，不构造这样的子列，也不产生一个与尺度无关的正四点振幅。固定纯幂、全 mesh 唯一场和完整非高斯共形协变仍是原始未完成目标。
