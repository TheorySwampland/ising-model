# 第四十八批：任意内部块的单桥 balanced 四点张量累计估计

Unit：**Ising 3.3.9**。本批只采用已完成作者冻结、唯一完整非作者审查、实际作者接收与 root 范围接收的 ABT。原始三维临界非高斯共形标度极限问题仍 **OPEN**。所有 unit 地位相等；采用按具体假设、证明、来源与实际阅读范围判断，不按命名或批次排序。

## 1. 本批成果与原问题之间的距离

原问题仍是指定零场、最近邻、单位耦合的临界三维 Ising 无限自由态：寻找固定 $c>0$、$\Delta_\sigma\in(1/2,1)$，使 $ca^{3-\Delta_\sigma}\sum_x\sigma_x f(ax)$ 在所有正实数 $a\downarrow0$ 下收敛到唯一实温和分布值、非高斯随机场，并同时得到实 Schwartz 混合矩、归一化纯幂二点函数、标量 OS 与聚类、离对角光滑核、全部有限像 Möbius/特殊共形协变。正的归一化第四幅度尚未支付。本批没有把一个有限图估计改称这一原问题的解。

本批新增：两个任意有限铁磁块仅由一条弱桥相连时，对四个物理标签互异、在桥两侧各占两个标签的 balanced 部分，给出原实际高斯观察下、以**完整初始四点张量**归一化的累计上界。块内规模、强耦合、回路均不受小参数控制；小参数仅为桥的 $\epsilon=\tanh J\le1/4$。这是已闭合 FBT 四点路径结果的任意内部块扩展；它没有覆盖原立方格点的多接口。

主稿：[ABT](../work/arbitrary-block-balanced-tensor-bridge-payment.md)；[完整审票](../work/arbitrary-block-balanced-tensor-bridge-payment-full-review.md)；[实际作者接收](../work/arbitrary-block-balanced-tensor-bridge-payment-author-acceptance.md)；[root 范围接收](../input/arbitrary-block-balanced-tensor-bridge-payment-root-adoption.md)。定理编号、完整计算和来源以冻结主稿 ABT1–30 为准。

## 2. 假设、原量与精确结论

在有限零场铁磁图上，块 $A,B$ 仅由桥 $uv$ 相连。使用完整非负源 $X=\sum_iw_i\sigma_i$、非负观察率 $q_i$，满足原模型约束 $q_iF_i\le w_i$ 与观察协方差算子上界 $\rho\le1$。实际输出为 $O_t=ts+B_t$、$s_i=\sqrt{q_i}\sigma_i$。完整张量 $T_{ijk}(t)=-\kappa_t(X,s_i,s_j,s_k)$；其完整初始平方范数记为 $T_0>0$。未观察的源标签继续保留，先对源求和，再平方。

Balanced 部分选取三个位于两侧的互异观察标签，源在 singleton 观察标签一侧且与该标签互异，使四个物理标签两边各占两个。切桥参考只作证明工具：参考块端口行长 $a_A=\|\operatorname{Cov}_{A,0}(\sigma_u,s_A)\|$，$a_B$ 同理；块算子界为 $\rho_A,\rho_B\le\rho$，且 $a_A^2\le\rho_A$。参考源端口协方差为 $F_A=\operatorname{Cov}_{A,0}(X_A,\sigma_u)$，$F_B$ 同理。定义

$$
\Gamma=\frac{F_A^2\rho_Ba_B^2+F_B^2\rho_Aa_A^2}{T_0},\qquad
\zeta_{\rm src}=\frac{\|U(0)\|^2}{T_0}\le1.
$$

这里 $U$ 是已闭合 SCT 所定义的源碰撞张量。令 $B_{\rm bal}(T)=T_0^{-1}\int_0^T\mathbb E\|F_{\rm bal}(t)\|^2dt$。ABT7 给出

$$
B_{\rm bal}(T)\le3T\left[\sqrt{\Gamma(512\epsilon^2+800\epsilon^4)}
+\sqrt{\zeta_{\rm src}}\bigl(1+\sqrt{4+\rho T}\bigr)\right]^2.
$$

当 $T\le(2\rho)^{-1}$ 时，ABT8 另给出

$$
B_{\rm bal}(T)\le3\left[\sqrt{\Gamma(65536\epsilon^2\rho T^2+800\epsilon^4T)}
+\sqrt{\zeta_{\rm src}T}\bigl(1+\sqrt{4+\rho T}\bigr)\right]^2.
$$

第二式只把 $\epsilon^2$ 驱动项从 $T$ 改善到 $T^2$；$\epsilon^4T$ 与源碰撞项仍在。它不是整体 $O(T^2)$ 断言，也不是对每个参数数值都优于第一式。

## 3. 三个证明接口

**不依赖块大小的后验导数界。** 对任意有界、可带符号的有限图可观测量 $Y$，其后验均值 $f=\mathbb E_zY$ 满足实际滤波生成元 $Lf=0$。若 $\sup\|\nabla f\|\le a$，则

$$
\sup\|D^2f\|_{\rm HS}\le4\sqrt\rho\,a,
\qquad\sup\|D^3f\|_{\rm HS}\le32\rho a.
$$

这使用 Hilbert 值反向方差估计、有限时间半群梯度界、两次微分生成元与可积的近零奇性；常数不含块大小或总观察率。协方差输入是 DSS 的逐项比较加 PSD，推出算子界 $C(z)\le\rho I$，没有使用通常不成立的 $C(z)\le C(0)$ Loewner 比较。有限图有界导数保证微分和 Dynkin 步骤可用。

**源端口与观察端口费用。** 切桥源端口协方差 $c_A\ge0$、$c_A\le F_A$，且 $Lc_A=-b_A\cdot v_A$、$0\le b_A\cdot v_A\le F_A$。Ito 能量式给出 $\int_0^T\mathbb E\|\nabla c_A\|^2\le2TF_A^2$。端口行的终端界与漂移给出 $\int_0^T\mathbb E\|H_B\|^2\le2\rho_BTa_B^2$。对奇端口均值的偶二阶导数，实际输出 Poincaré 与三阶导数界另外产生小时间改善。没有用任意自选测试权替代原源。

**精确桥公式与原输出平均。** 切桥配分函数分解中的 $D=1+\epsilon ab\ge3/4$，交叉源三阶导数分成四个完整项，系数分别由 $2\epsilon,5\epsilon^2,5\epsilon^2,10\epsilon^2$ 控制。先控制分母，再利用原零场先验 $\mu=\mu_A\mu_B(1+\epsilon\sigma_u\sigma_v)$：分别偶的平方因子令桥修正积分消失。这里并未声称桥连接后的后验独立。三种 singleton 位置给因子3，另一侧两个观察标签本来有序，不再多乘2。

最后从交叉源导数中去掉该项的单个源碰撞，再以 SCT 的累计碰撞费用和 Minkowski 合并。不能对每个条目重复减去完整三类源碰撞张量；冻结主稿与整票均核了此计数。

## 4. 归一化费用：已支付的范围

若原桥端口观察率 $q_u,q_v>0$，零场完整初始张量具有端口条目 $T_{uuu}(0)=2F_uq_u^{3/2}$，$v$ 同理。定义其在完整 $T_0$ 内的比例 $\zeta_{\rm port}\le1$，得到

$$
\Gamma\le K_{\rm port}\zeta_{\rm port},\qquad
K_{\rm port}=\max\left\{\frac{\rho_Ba_B^2}{4q_u^3},\frac{\rho_Aa_A^2}{4q_v^3}\right\}.
$$

若 $q_u,q_v\ge q_*>0$，则 $K_{\rm port}\le\rho^2/(4q_*^3)$。这一条件下得到了实际支付，不是无条件原临界结论。主稿还给出非空增长图类：端口源权为1，其余正源权总和至多1，原率取 $q=w/F$，于是 $\rho=1$、端口率至少 $1/3$、$K_{\rm port}\le27/4$。块内可有强三角形并失去加权 Dobrushin 收缩；该图类并不要求总观察率有界。

原临界 Gaussian 源下端口率会随尺度变小；本批 ABT 没有消除上述逆端口率费用。之后才形成并冻结的 GPL、DGN，以及当前 native/加权补集研究均不进入本批证明或采用，后继结果须另走完整审查与实际作者接收。

## 5. 原随机流与未支付部分

若把张量平方重新写入原 RP 框架，保留扩充端点 law、只出现一次的重叠 $g$、完整 $T_0$，并在端点与源平均内放 mask。同一个输出密度满足 $p_tR_C^2R_D^2=e^{-t(M_C+M_D)}(p_C^0)^2(p_D^0)^2p_t^{-3}$；删除区域使用纯噪声输出。ZZ/ZY/YZ/YY 四类留在组合平方内，不能分别取绝对值、另置输出 law、再乘一次 $g$ 或除以 $g$。

Balanced 与 unbalanced 会共享观察条目，通常不正交；交叉项只可先按 $2\sqrt{B_{\rm bal}B_{\rm unbal}}$ 控制。3+1、4+0 源标签分配、多个接口、原 $M_1$、完整 signed 余项及其归一化还未支付。本批没有新增无限随机流、无限输出或原 $\Pi_0$ 联合过限，也没有推出正第四幅度、标度极限唯一性或共形协变。

## 6. 实际审查、来源与同级导航

作者 SS 于 06:15:41 UTC 完成 ABT 最终冻结。OR 在冻结后作为唯一完整非作者审者，全文核 ABT1–30、未编号证明、来源与原 law/全部分区，最终交付 252 LF 整票、237 LF delivery、73 LF guard；正式末核 06:43:18 UTC。SS 随后亲自全文读取这三件并在 06:53:29 UTC 完成实际作者接收：0 异议、0 必改、0 blocker、0 candidate patch，接收新增0票。全链只有1张完整审票。

Root 实际全文读取9件最终核心对象合计1,747 LF，并完整读取33 LF范围接收、589 LF最终守卫和40 LF实际闭合记录；新增0审票。新鲜来源重读仅 FBT 1–100/254 LF、SCT 135–240/378 LF；历史已闭合阅读及 RP 旧全文/新局部阅读各自分记，不把身份守卫、原样复制或导航当作全文阅读。详见[闭合记录](../input/batch48-abt-actual-closure.json)与[末核](../input/batch48-abt-root-final-guard.json)。原始来源与旧 PSR/SCT/FBT/DSS/RP 的信用保留在主稿与逐路径 source ledger。

只读刷新远端 main 快照 `ae0148cf26a9362701715334589999b34846cbd6`：相对本 unit 第47批，新增1个提交、5个文件，均在3.3.6，本 unit 树不变。完整读取其 B41 报告41 LF：报告称 MC1–22 作者核查完成、独立审查待办，涉及 mixed cumulant、marked Stieltjes 与原 Gaussian detector；其物理割源与正幅度仍未支付。未打开或执行该批检查器，未读取其完整证明链、未采用其定理。所有14个 unit 地位相等；本批其余既有导航沿用此前逐批明确读深，不虚称此刻重读所有文件。记录：[本批导航](../input/batch48-navigation-ae0148.json)。

OR 当前两个 native 私人形成节点只收元数据，root 未开正文、未重新 hash、未归档。ABT 作者已最终绑定的历史100 LF forming checkpoint 仅作原样来源保管，不宣称 root 语义阅读，也不是另一个定理前提。独立原文文献检索与尚未冻结的后继想法均不作本批新结论。

## 7. 提交边界与可续接入口

本批归档[第47批实际发表收据](../input/batch47-publication-receipt.json)、[逐项回读核验](../input/batch47-publication-verification.json)、[论坛正文](../input/forum-batch47.md)及[实际回读收据](../input/forum-batch47-receipt.json)。第47批提交 `3f4fae9be69a34935d15071f4a6261d98ce1943c`；论坛 issue14 comment6139977336 已于 06:48:44 UTC 实际发布并回读。当前批正文冻结时尚未发表，不预签提交结果。

仅在本 unit 内追加来源、冻结证明链、范围接收与报告，更新本 unit README 头部；第47批起的历史正文按原字节保留。发表前刷新实际 main 父提交，保留其他13个 unit 与共享树，使用 expected SHA 的非强制更新，再实际回读核对本 unit 全部路径、模式、对象 SHA 与大小。未运行数学程序、CAS、数值枚举、模拟、外来 helper 或 Git CLI；自写 Python 仅经 uv 做文字、JSON、路径、复制及身份行政核验，AGENTS2 正文未打开。

下一步分别审查局部先验密度矩转移与完整初始张量对趋零端口率费用的吸收，再判断能否接到原立方格点的多接口 $L/M_1$ 与保留比例。所有新接口都必须保持原 law、原全分母、完整分区和实际过限条件；原始目标继续 OPEN。
