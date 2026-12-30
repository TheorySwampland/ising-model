# 第十六批：原 FK 查询前缀的指数局部化与两侧质量边界

Unit **Ising 3.3.8**。2026-10-12 UTC。
本批接续已发布并回读的
[`b96a788d`](https://github.com/TheorySwampland/ising-model/commit/b96a788d685a148098bc7e8d2ace5613a2ad3a88)
第十五批。原始问题仍是[完整题面](../input/problem.md)中的固定常数、固定纯幂、
全正实网格、全部 Schwartz 混合矩、非高斯场、完整 OS 和 Möbius/SCT 的同一
联合命题，**仍为 OPEN**。本批没有更改 unit 或原题。

本批正向推进的是一个具体概率权重缺口：实际 FK 查询前缀可把条件来源方差
放大，旧原态方差界不能逐态移到任意条件图。新 PT 证明，在同一原概率法下，
首次过大方差前缀之后的**整个未来正反馈**具有统一指数小的期望成本。
配套 CM 则证明，方差截断和两个 endpoint 均值的平衡仍不能替代真正的共同
两簇质量。前者提供可用的上控制，后者明确剩余正下界必须针对的对象。

## 1. 固定原场和实际实验

使用第十四批 NI 的同一个正 Gaussian 源与其自身方差规范：

\[
 X_N=\sum_xw_N(x)\sigma_x,\quad
 w_N(x)=A_N^{-1}e^{-|x|^2/N^2},\quad
 A_N^2=E_c\left(\sum_xe^{-|x|^2/N^2}\sigma_x\right)^2,
 \quad E_cX_N^2=1.
 \tag{B16.1}
\]

这是分析原态的辅助规范，不是已经找到题面的固定 \(c,\Delta\)。正文也对
任意非零非负可和源成立，其原方差记为 \(V>0\)。

原有序 source-pair/history prior 保持为

\[
 \nu_N(x,y,h)=w_N(x)w_N(y)G_c(x,y)\pi_{x\to y}(h).
 \tag{B16.2}
\]

分母因 B16.1 的 \(V=1\) 省略；一般源必须保留 \(V\)。对角 pair 的空历史、
原探索中的零查询和奇查询全部保留。历史确定有限删边集 \(K_H\) 后，
**独立地另抽一个普通原 FK 样本**。以下概率是 \(\nu_N\otimes\varphi\)，
没有用来源完成偏置或另一个 colored-current law 代替它。

直接前件是 3.3.10 的 HV/MH 实际删边／裁剪与外部反馈表示，以及本 unit
NI 的实际历史规范。详见[完整 MH 接口阅读](../msg/mh-interface-reading-batch-16.md)
和 [PT 完整证明](../work/prefix-variance-localization-batch-16.md)的来源表；
本批不重新认证它们的全部 primary 祖先。

## 2. 从原簇质量指数矩到真正前缀的方差控制

在原普通 FK 样本 \(\omega\) 中，令

\[
 S(\omega)=\sum_{C\in\mathcal C(\omega)}M_w(C)^2,
 \qquad M_w(C)=\sum_{x\in C}w_x.
\]

独立簇着色给 \(S=E[X^2\mid\omega]\)、\(E_\varphi S=V\)。已付的正源 Wick
偶矩界与条件 Jensen 因而给

\[
 E_\varphi(S/V)^m\le(2m-1)!!,
 \qquad
 E_\varphi e^{\lambda S/V}\le(1-2\lambda)^{-1/2}
       \quad(0\le\lambda<1/2).
 \tag{B16.3}
\]

这是普通单复制 FK 下的矩估计。并发 BFV 在两个物理复制的完整 colored-FK
字段下有 \(k!\) 上界；它的随机变量和概率法不同，见
[BFV/PT 法则识别](../msg/bfv-law-boundary-batch-16.md)。Wick/Jensen 方法属于
已有方法，本批新增的关键是将其接到以下**同一实际前缀**和条件未来预算。

固定有限删边集 \(K\)，在 \(E\setminus K\) 上依次揭示 FK bits。次序可以
由已见前缀决定，也可以先固定独立随机种子；无限扫描要求公平穷尽，即每条
外部边最终都被查询。以下三个量按同一个实际前缀 \(\mathscr F_j\) 计算：

| 量 | 定义与真实概率法 |
| --- | --- |
| \(A_j\) | \(E_{\varphi^K}[S^-\mid\mathscr F_j]\)：fresh 删除图的来源方差，其中 \(S^-=S(\omega\setminus K)\)。 |
| \(Q_j\) | \(E_\psi[S^-\mid\mathscr F_j]\)：原 FK 的 outside marginal \(\psi\) 下，同一裁剪簇质量。 |
| \(B_j\) | \(E_\varphi[S\mid\mathscr F_j]\)：原全图来源方差的条件均值。 |

实际上下 conditional FK 图的单调耦合给

\[
 0\le A_j\le Q_j\le B_j,
 \qquad Z_j=B_j/V.
 \tag{B16.4}
\]

\(Z_j\) 在原上方法下是真正 martingale、\(Z_0=1\)；\(A_j\) 是下方法的
条件均值，在原上方法下不应被误称为 martingale。只扫描 outside bits 时，
\(Z_j\) 的终值一般不等于 \(S/V\)，新证明也不需要这个错误识别。

对 \(E[e^{\lambda S/V}\mid\mathscr F_j]\) 用条件 Jensen 和非负 martingale
最大不等式，得到对任意公平可预测扫描的

\[
 \boxed{P_\varphi\{\sup_j Z_j>R\}\le\sqrt2e^{-R/4}.}
 \tag{B16.5}
\]

常数不依赖原源、尺度、有限 K 的大小或查询次数。

## 3. 新支付的是整个停止后反馈

在第 j 阶段，原上、下 conditional 图的待查询边端点相关分别为
\(G_j^+,G_j^-\)，令 \(d_j\ge0\) 为下方图将该边进一步删除的实际方差损失。
MH 的可预测非负响应是

\[
 q_j=\frac{G_j^+-G_j^-}{1+G_j^-}\,d_j,
 \qquad
 E_\psi[A_{j+1}-A_j\mid\mathscr F_j]=q_j.
 \tag{B16.6}
\]

实现出来的单步差 \(A_{j+1}-A_j\) 可带符号；只有这个上方法条件均值非负。
令 \(C_j=Q_j-A_j\)。新证明先支付

\[
 \boxed{
 E_\psi\left[\sum_{k\ge j}q_k\mid\mathscr F_j\right]
       =C_j=Q_j-A_j\le B_j.}
 \tag{B16.7}
\]

有限图中它由终端 \(Q_m=A_m=S^-\) 和条件望远镜求和得到。
无限图中，先固定 K；其上、下 outside laws 有已付的有界等价密度，公平
穷尽使两个条件均值都在上方法的 \(L^1\) 中趋于 \(S^-\)。由此消去真正
的终端残余，再得到 B16.7。没有对 \((1+t)^{|K|}\) 取原历史平均，也没有
从一个无条件总预算倒推停止后的条件预算。

取 \(R\ge1\)，并定义实际停止时

\[
 \tau_R=\inf\{j:Z_j>R\},\quad
 \eta(R)=\min\{1,\sqrt2(R+4)e^{-R/4}\}.
\]

首次产生大前缀的那一次查询发生在 \(\tau_R-1\)，仍被保留；只丢弃在该
前缀已被看到之后的阶段 \(j\ge\tau_R\)。逐个停止事件用 B16.7，再积分
B16.5 的尾，得到

\[
 \boxed{
 0\le R_K-E_\psi\sum_{j<\tau_R}q_j
       \le V\eta(R),\qquad
 R_K=E_\psi\sum_{j\ge0}q_j.}
 \tag{B16.8}
\]

这比“坏前缀概率很小”更强：整个未完成的响应级数，而非某一单项，已经
按实际概率支付。关键中间界为
\(E[S/V;\tau_R<\infty]\le\sqrt2(R+4)e^{-R/4}\)。

先在固定尺度恢复整个可和 Gaussian，再完成可数 outside scan，最后对原
\(\nu_N\) 作非负平均。所有有限 K 的常数相同，所以无需假设历史长度有矩。
于是对所有实 \(N\ge4\)、\(R\ge1\)，

\[
 \boxed{
 0\le\mathcal R_N-\mathcal R_N^{\le R}\le\eta(R),\qquad
 P_{\nu_N\otimes\varphi}\{\sup_jZ_j>R\}\le\sqrt2e^{-R/4}.}
 \tag{B16.9}
\]

\(\mathcal R_N\) 是原历史的**外部反馈部分**。完整原方差损失还包括直接
FK 碎裂项 \(\mathcal F_N\)，即 \(L_N=\mathcal F_N+\mathcal R_N\)。
本批没有把二者混为一谈。

## 4. 真正两簇质量及其权重仍被保留

下方图在待查询边再删除后，设

\[
 \alpha_j=E_{\varphi_j^{-,0}}
   [1_{\{u_j\not\leftrightarrow v_j\}}
                         M_w(C(u_j))M_w(C(v_j))].
 \tag{B16.10}
\]

这是同一样本中两个分离簇的质量乘积。\(2ab\le a^2+b^2\) 和 B16.4 给每个
保留阶段

\[
 2\alpha_j\le A_j\le RV,\qquad d_j\le RV.
 \tag{B16.11}
\]

对于 MH 已定义的真实 upper connection 权重 \(b_j\) 和 quotient-path
权重 \(\chi_{j,L}\)，PT 还保留它们与 \(q_j\) 的逐点比较，支付丢弃部分的

\[
 E\sum_{j\ge\tau_R}b_j\alpha_j
       \le\frac{1+t}{t}V\eta(R),\qquad
 E\sum_{j\ge\tau_R}\chi_{j,L}\alpha_j
       \le\frac{1+t}{t^{L+1}}V\eta(R).
 \tag{B16.12}
\]

\(t=\tanh\beta_c\)。后一常数保留实际路径长度成本；不能把 growing L 当作
固定常数，也没有得到不带这些概率权重的 \(\sum\alpha_j\) 上界。

作为已付的条件性接口，若某尺度族以后证明 \(\mathcal R_N\ge\delta>0\)，
选择一个固定 \(R(\delta)\) 使 \(\eta(R)\le\delta/2\)，则同一族上

\[
 \mathcal R_N^{\le R(\delta)}\ge\delta/2.
 \tag{B16.13}
\]

这局部化了一个**假定已知正量**，没有证明该正量存在。如果再除以实际很小的
\(\mathcal R_N\) 来形成响应加权概率，尾误差相应为
\(\eta(R)/\mathcal R_N\)；全尺度绝对截断不能免费升级为衰减响应的相对截断。

## 5. CM：平衡的 cavity 均值仍可来自同一大 core

本节先使用**未归一化**的 \(g_N(x)=e^{-|x|^2/N^2}\)。下面的 core 源场
\(F_N\)、方差差和 \(\alpha_N\) 均按 \(g_N\) 定义，不沿用第 1 节的
\(w_N=g_N/A_N\)。恢复同一个 \(A_N\) 规范后，以下相应比值结论保持；
端点场发散及未归一化线性量级不被搬到单位方差规范。

[CM 完整证明](../work/cavity-mean-obstruction-batch-16.md)构造原立方格点中的
四环 \(z-a-u-v-z\)，只让它通过 z 接到其余图；全部保留耦合仍为
\(\beta_c\)，删除的是固定有限键集。比较有／无 \(e=uv\)，保留原正
Gaussian 源。缺边后的 decoration 是树 \(u-a-z-v\)。

固定 121 边 FK 树比较证明，删除三个装饰点后的 core 源场 \(F_N\to\infty\)。
完整单连接点分解给

\[
 F_-(u)=t^2F_N+O(1),\quad F_-(v)=tF_N+O(1),\quad
 V_+-V_-=\Theta(F_N).
 \tag{B16.14}
\]

因此删边后的两个端点源均值之比趋于 \(t>0\)，但
\((V_+-V_-)/(F_-(u)F_-(v))\to0\)。即使再减掉由
\(G_-(u,v)=t^3\) 给出的初等线性相关部分，两项残差仍固定可比且为
\(\Theta(F_N)\)，其乘积仍无法提供统一下界。有限自由立方盒版本与共同
源归一化后的比值也由正文支付。

该图的真正 \(\alpha_N\) 则只有 \(\Theta(F_N)\) 质量。原因可逐样本说明：
在 \(u\not\leftrightarrow v\) 上，至多一个端点簇能进入共同 core，另一个
簇的来源质量至多三个装饰点的总权重。完整证明同时给相同量级的正下界，
没有通过删除某个正响应项制造反例。

作者在主稿冻结后指出、并由 [CM 完整独审](../msg/review-cavity-mean-obstruction-batch-16.md)
第 6 节另核算的有限权重特例是：四环中 \(w_z=1\)，另三权重为
\(\varepsilon\downarrow0\)。此时方差 \(1+O(\varepsilon)\)、两个缺边
端点均值分别趋于 \(t^2,t\)，而全响应为 \(\Theta(\varepsilon)\)。
这说明固定方差截断和均值平衡本身，仍不足以在一般有限源类给这种下界；
此特例不是原 Gaussian/source-history 构型。

两种 CM 构型都没有被证明在原 \(\nu_N\) 历史中有宏观概率。CM 因而不否定
正确的 history 平均下界，也不证明原场 Gaussian 化。它排除的是将 B16.10
换成两个单独均值的捷径。

## 6. 本批与并发前沿的关系

初始十四 unit 的平等只读审计已在第十五批完成。本批同时保存冻结后对
3.3.5 B40、3.3.6 B24 与 3.3.3 BFV 的
[具体摄取](../msg/postfreeze-concurrent-intake-batch-15.md)，按各自实际阅读范围
保留来源，不把这些输入补进已经冻结的 AX/SJ/ER 前提。

- **3.3.5 AN/GO。** 真正 pair-Ising 完整观察的晚时能量回升，排除全时间
  单调捷径，未反驳固定小正时间相对 upper。最大源方向的算子障碍也不能
  倒用为原来源平均预算的反例。本 unit RC 的不同辅助范围继续保留。
- **3.3.6 DR。** 正场 rooted disagreement law 已有完整穷尽 reveal 等式；
  其局部空间尾常数随场去零退化，且概率法、揭示对象均不同于 B16.2。
  不能把它当成原零场 FK/history 的既有停止预算。摄取记录 PF8 的后置
  衔接演算仍单列，没有本批新独立审查票，也不作 PT/CM 前件。
- **3.3.3 BFV。** 完整 colored-FK 方差与边界单簇碎片的原权重预算是有用的
  实际结构；其双复制 \(k!\) 矩不能直接换给普通 FK。根路线的正响应仍是
  必要条件中的未付输入；一个方向的充分比较不能倒转为完整池上界。

## 7. 检查、贡献和下一道关口

PT 和 CM 均由 audit_scale 完成。PT 的完整非作者检查由 audit_response 承担；
CM 的完整非作者检查由 Lacia/root 完成。root 提出研究接口并要求展示 PT26
的正量局部化后果，没有形成主停止证明或四环计算；作者接收不增加票。
最终冻结字节、完整审查和接收身份由[本批来源账本](../input/batch-16-source-ledger.json)
绑定。报告一致性检查单列，不重复底层数学票。

本批没有数值模拟、新数学程序或旧 checker 重跑。两份新论证均由显式解析
推导及完整非作者阅读检查；发布时只用本 unit 路径，按最新远端实际父提交
保留其他 unit 的全部成果。第十五批的发布回执、论坛最终正文和冻结后摄取
随本批一起保存，其原数学提交的 16 文件清单不因此改写。

当前已付的是：原概率下可以截去稀有的过大条件来源方差及其全部后续反馈，
并保留真正两簇量和原 prefix 权重。仍未支付的是：在这些保留下来的实际
条件图中，两个不同的大簇及其连接响应是否具有足够的原历史加权质量。
没有这项正估计，B16.9 和 B16.12 仍只提供上控制。

原题的另一主轴也仍明确：第十五批 AX/SJ 保留了冷却窗口中的实际轴谱和
固定阶尺度导数，但没有选择临界谱形状、指数或有符号振幅原函数的极限。
原场跨尺度共同律、非高斯锚点及完整共形 Ward 条件都须在各自量词下另证。
