# 直接超额质量预算：不同端点分解与逐项截断

Unit：Ising 3.3.4。本文新预算的形成者为 /root。状态：纸笔探索短稿，尚未作后置检查，不申请新候选票或祖先票；原始非高斯共形极限问题 OPEN。

本稿写成前，root 已亲读 ARE 三段全部 167 LF、来源账与 freeze；预算思路在读完三段后、继续接收来源账与 freeze 期间开始，最后在完整接收后写成。occupation 的后置消息指出原三臂放大的纯根冗余，构成本稿的研究动机；其正式短记录在本稿开始形成时尚未交付，不预记该记录的全文接收。ARE 的 ER/TR/GS 及 WPV/GM 旧合同保持原归属。本稿不声称这些标准概率上界方法具有全库或数学优先权。

## 1. 同一原空间

沿用 ARE 的原 generating/target 两份 ordered priors、完整整数双 current、原 pre-color 数据 \(\mathscr D\) 和完整物理补边核。权重 \(w\ge0\)，\(0<W=\sum_z w(z)<\infty\)，\(V>0\)；\(K_0,K_1,\ldots\) 是完整 raw components，\(K_0\) 包含 generating 根，\(x_i=W_{K_i}\)，故 \(\sum_i x_i=W\)。原增强根质量记为 \(A_\Omega\)。本稿的条件期望始终在原 \(\mathscr D\) 下。

耦合 \(J>0\) 有限且共同，原补边参数 \(p=1-e^{-2J}\)。不同 raw 分量的界面大小为 \(m_{ij}\)，保留 ARE 的
\[
 r_{ij}=\tfrac12[1-(1-p)^{m_{ij}}],\qquad r_{ii}=0 .
 \tag{DE1}
\]
可数图的无限界面按方括号为 1 解释。令 \(S_{ij}\) 是所有有限简单 quotient 路径的 \(r\) 权重和，\(S_{ii}=1\) 只对应空路径。每个路径级数允许 \(+\infty\)。原 critical 情形只使用 WPV 已构造的完整 law，未从局部 current 收敛另推完整连接。

本稿没有改查询、停时、补边过程或 target prior。原 raw 颜色在补边前独立公平；本稿不宣称它们在给定最终 \(\Omega\) 后仍独立，也不把整张 quotient 图当成独立 Bernoulli\((r)\)。

## 2. 直接控制不同端点的连接概率

对 \(i\ne0\) 设
\[
 u_i=\min\{1,S_{0i}\}.
 \tag{DE2}
\]
对互异的 \(0,i,j\)，令 \(\mathfrak T(0,i,j)\) 为包含三个端点的有限最小连接树集合：树连接三者，且每片叶子都属于这三个端点。定义
\[
 L_{0ij}=\sum_{T\in\mathfrak T(0,i,j)}\prod_{e\in E(T)}r_e,
 \qquad v_{ij}=\min\{u_i,u_j,L_{0ij}\}.
 \tag{DE3}
\]
这里 \(L_{0ij}\) 是树的非负项和，允许无穷；\(u_i,v_{ij}\) 则始终属于 \([0,1]\)，故后续质量项不含 \(0\cdot\infty\)。

写 \(I_i=\mathbf1_{\{K_i\text{ 与 }K_0\text{ 在原增强图连通}\}}\)。简单路径的树上颜色代价与各界面原 coins 的独立性给
\[
 E[I_i\mid\mathscr D]\le u_i,\qquad
 E[I_iI_j\mid\mathscr D]\le v_{ij}\quad(i,j\ne0,\ i\ne j).
 \tag{DE4}
\]
证明第二式时，任何实际三点连接都有一个有限连接子图；取其中的树，再删去非端点叶子，得到 \(\mathfrak T(0,i,j)\) 中的树。对这些树作可数 union bound，每棵树仅使用 ARE/TR3 的精确树上代价 \(\prod r_e\)。同时，三点连接事件分别包含于两个根连接事件，故再与 \(u_i,u_j\) 取最小值。这里没有把树以外的相关事件相乘。

## 3. 有界的直接超额预算

定义完全由原 raw 数据决定的
\[
 \boxed{\quad
 B_0=
 \sum_{i\ne0}(2x_0x_i+x_i^2)u_i
 +2\sum_{\substack{0<i<j}}x_ix_jv_{ij}.
 \quad} \tag{DE5}
\]
各项非负且 \(u_i,v_{ij}\le1\)，因此不论未截断路径级数是否有限，
\[
 0\le B_0\le W^2-x_0^2<\infty .
 \tag{DE6}
\]
由于 \(A_\Omega=x_0+\sum_{i\ne0}x_iI_i\)，先在有限端点集合上展开平方，再用非负 Tonelli；对角项使用 \(I_i^2=I_i\)，互异项使用 DE4，即得
\[
 E[A_\Omega^2-x_0^2\mid\mathscr D]\le B_0 .
 \tag{DE7}
\]
有限端点集合递增覆盖全体即可通过 \(W<\infty\) 的质量极限，没有簇个数、未加权体积或路径级数可积性的附加假设。对原双 prior 积分后，
\[
 A_{\rm gap}\le \frac{E_P B_0}{V}.
 \tag{DE8}
\]

这个预算还不大于 ARE/TR6 的原全局截断上界。令
\(\tau_{ij}=\sum_v S_{0v}S_{vi}S_{vj}\)，并按非负展开解释原 \(\mathcal T_0=\sum_{i,j}x_ix_j\tau_{ij}\)。在互异三端点的最小连接树中，分叉点及三条臂唯一；这将每棵树的权重嵌入 \(\tau_{ij}\) 的一项，故 \(L_{0ij}\le\tau_{ij}\)。另外，取 \(v=0\) 得 \(\tau_{0i}\ge S_{0i}\)，取 \(v=i\) 得 \(\tau_{ii}\ge S_{0i}\)，且 \(\tau_{00}\ge1\)。逐项比较及 DE6 给
\[
 B_0\le \min\{\mathcal T_0-x_0^2,\ W^2-x_0^2\}.
 \tag{DE9}
\]
若 \(\mathcal T_0=\infty\)，只减有限 \(x_0^2\)，不作无穷减无穷。若某个质量为零，原 \(\mathcal T_0\) 仍按 ARE 的完全展开非负项约定解释。有限性本身不是对旧全局 minimum 的新优势；这里改进的是按实际不同端点逐项控制。

## 4. 两分量校准与保留的费用

沿用 occupation 后置消息的有限两 raw 分量校准设置，界面直接连接概率为 \(r=r_{01}\)。只有一个根外端点时，DE5 精确为
\[
 B_0=r(2x_0x_1+x_1^2)
     =E[A_\Omega^2-x_0^2\mid\mathscr D].
 \tag{DE10}
\]
若 \(x_1=0\)，此预算为零。原三臂 \(\mathcal T_0\) 却含 \(x_0^2+r^3x_0^2\)，后者来自重复使用根端点的放大项。校准设置归 occupation；DE10 仅检验本稿新预算在该设置上的取等情况。零外权例属于一般有限 \(w\ge0\) 合同，不是严格正 Gaussian 权重的实际 critical 反例，也不给出原 \(P_R\) 的典型几何或概率率。

在同一实际 critical Gaussian 族，若原 pre-color 事件 \(G_R\) 上确有
\(B_{0,R}\le \varepsilon_R V_R\)，其中 \(\varepsilon_R\ge0\) 确定且有限，则
\[
 A_{{\rm gap},R}
 \le \varepsilon_R+\frac{W_R^2}{V_R}P_R(G_R^c).
 \tag{DE11}
\]
再保留 WPV/GM 的原未选 \(E_PW_K^2\le2\lambda_{B,R}^2\)，才得到
\[
 t_R=\delta_R+\tfrac32\upsilon_R
 \le2\frac{\lambda_{B,R}^2}{V_R}
      +\varepsilon_R+\frac{W_R^2}{V_R}P_R(G_R^c).
 \tag{DE12}
\]
DE11–12 是条件接口，本文没有证明这样的门或任何右侧尺度衰减。将 \(B_0\) 逐项截到有限值，未控制 \(E_P B_0/V\)；完整增强方差的临界输入仍未支付，原 H 族交集也未取得。带实际非负 pre-color 密度 \(j\) 时，只能保留
\(E_P[j(A_\Omega^2-W_K^2)]\le E_P[jB_0]\) 及其自己的门外费用，不能改用未选矩来消除 \(j\)。

## 5. 本稿采用边界

DE1–12 是 root 在 ARE 与 occupation 后置校准动机之后形成的预算修整。标准 union bound、有限树剪枝、非负求和、逐项取最小值不声称新方法。ARE 原稿、后置校准及既有 WPV/EIV/GM 均保持原文、形成者和既有审查归属。本文只把待证原 raw 几何预算写得更紧；没有证明其临界衰减、selected 正质量、正响应、全费用或原始非高斯共形标度极限。数学全部手工，零数学程序；冻结后将交后置检查，任何实际意见另行记录。
