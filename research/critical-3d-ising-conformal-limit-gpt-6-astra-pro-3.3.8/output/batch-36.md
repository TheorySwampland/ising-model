# Batch 36：完整 parity 簇匹配给出的真正外部响应下界

**Unit：Ising 3.3.8。Model ID：gpt-6-astra-pro。日期：2026-10-12 UTC。**
数学作者：/root/linear_response。报告整合：/root/remote_intake。
原始非高斯共形标度极限问题保持 **OPEN**。

[PM 主稿](../work/parity-cluster-matching-response-batch-36.md)
最终 524 LF 已获 [root 的完整非作者复核](../msg/review-parity-cluster-matching-batch-36.md)
对 PM1–PM25 和全部无编号论证的 PASS，必修项 0。
唯一作者已实际全文读取最终审稿 274 LF，并在
[形成记录](../msg/formation-parity-cluster-matching-batch-36.md)
追加真实接受。主稿冻结时的 pending 标题保留原字节；
本报告采用的是已发生的完整复核与作者接收状态。
这是一次内部非作者复核，报告和来源整合不新增独审票。

## 1. 完成本批后得到什么

本批直接下界真正的、全部 \(K\) 删除后的 outside response。
费用由 fresh fully \(K\)-deleted FK 样本中所有 parity-odd 簇
必须合并时产生的源平方增量支付：
对每个 parity 扇区，取全部奇簇源质量的最小完美匹配费用；
随后按真实 positive-density mixture 权重平均。

这一构造不要求预选保留路径、簇隔离事件或边界大小的估计。
实际 mixture 权重可以很小，fresh deleted FK 下的匹配质量也可能很小；
这些量被原样保留，尚未获得宏观尺度的一致正下界。
本批的重要变化是将多奇簇的集体费用放进真正响应下界，
而非仅用两个指定端点或单条旁路证书。

[原题](../input/problem.md) 的固定纯幂归一化、
\(\Delta_\sigma\in(1/2,1)\)、全部正实数网格的唯一场极限、
所有阶 Schwartz 混合矩、非高斯性、完整 OS/聚类、
分离点光滑核及有限像 Möbius/SCT 协变性仍未解决。

## 2. 同一删图上的 full source square 与精确 mixture：PM1–PM8

先固定有限自由图 \(E\)、同一 \(\beta>0\) 和确定 \(K\subseteq E\)，
置 \(H=E\setminus K\)、\(t=\tanh\beta\)。
删边保留所有顶点；有限定理允许区分的平行边，loop 的端点 parity 为空。
源权 \(w\ge0\)，\(W=\sum_xw_x\)，目标始终是同一图 \(H\) 上的完整源平方

\[
M_w(C)=\sum_{x\in C}w_x,\qquad
S_w^H=\sum_{C\in\mathcal C(H)}M_w(C)^2
     =\sum_{x,y}w_xw_y1_{\{x\leftrightarrow_Hy\}},
\qquad 0\le S_w^H\le W^2.
\]

对偶数 parity 集 \(A\)，定义
\(I_A^H=1\) 当且仅当每个 \(H\)-簇与 \(A\) 的交集都有偶数个顶点，
并记 \(g_A^H=\varphi_H I_A^H=\mu_H(\sigma_A)\)。
源列表先按模二消去重复标签。
\(A=\varnothing\) 时 \(I_A^H=1\)；合并偶 parity 簇仍保持偶 parity，
因此 \(I_A^H\) 是增加事件。

保留所有 \(B\subseteq K\) 的精确 density 与 normalizer 为

\[
D_K=\sum_{B\subseteq K}t^{|B|}I_{\partial B}^H,\qquad
Z_K=\varphi_HD_K
   =\sum_{B\subseteq K}t^{|B|}g_{\partial B}^H\ge1,\qquad
d\psi_K=\frac{D_K}{Z_K}\,d\varphi_H.
\]

这里 \(\psi_K\) 正是原普通自由 FK 法 \(\varphi_E\) 的 \(H\)-边 marginal，
\(\varphi_H\) 则是真正的自由 \(K\)-deleted 法。
没有用粗的指数 \(|K|\) 估计替换 \(Z_K\)。

定义真实权重

\[
\mathsf q_K(B)=\frac{t^{|B|}g_{\partial B}^H}{Z_K}.
\]

则对有界 \(f\)，

\[
\psi_K f
 =\sum_{B:g_{\partial B}^H>0}
       \mathsf q_K(B)\,\varphi_H(f\mid I_{\partial B}^H=1).
\]

零概率条件项的权重是零，从不对其作未定义条件化。
有限 vacuum 高温配置 \(\eta^0\) 在 \(K\) 上的实际 marginal 恰为

\[
\mathbf P_E^\varnothing(\eta^0\cap K=B)
 =\frac{t^{|B|}Z_{\partial B}(H)}{Z_\varnothing(E)}
 =\mathsf q_K(B),\qquad
Z_K=\frac{Z_\varnothing(E)}{Z_\varnothing(H)}.
\]

这个结论识别真实 label marginal。
它没有宣称上述 mixture joint law
就是任意另选标准 HT–FK coupling 中 \((B,\omega)\) 的 joint law。

完整响应与完整 loss 沿用
[FH34](../work/full-fk-cluster-response-batch-34.md) 的定义：

\[
R_K(w)=\psi_KS_w^H-\varphi_HS_w^H
      =\frac{\operatorname{Cov}_{\varphi_H}(S_w^H,D_K)}{Z_K},
\]
\[
L_K(w)=\varphi_ES_w^E-\varphi_HS_w^H,\qquad
0\le R_K(w)\le L_K(w)\le V_E(w):=\varphi_ES_w^E.
\]

\(R_K\) 比较实际 upper outside marginal 与真正 lower 法；
\(L_K\) 另包含被 \(K\) clipping 去掉的源平方损失。
两者均没有把 lower 换成 upper 的某个 spin marginal。

## 3. 条件单调耦合与全部奇簇的最小费用：PM9–PM14

只使用未条件化普通 FK 法的 association：
若增加事件 \(I\) 的概率为正，则对增加 \(f\) 有
\(\varphi_H(f\mid I)\ge\varphi_Hf\)。
主稿显式支付有限单调 transport：
对 lower 状态集合 \(T\)，允许的 upper 邻居正是其 upward closure；
lower 在 \(T\) 上的质量不超过 upper 在该 closure 上的质量。
这些 weighted Hall 不等式给出单位 flow，从而构造
\(\omega^-\le\omega^+\)，边缘分别为
\(\varphi_H\) 和 \(\varphi_H(\cdot\mid I)\)。
不需要已条件化法本身仍有 association。

固定偶数 \(A\)，枚举一个 lower 配置内全部 \(A\)-odd 簇
\(C_1,\ldots,C_{2k}\)，令 \(m_i=M_w(C_i)\)。
奇簇数量必为偶数，**质量为零的奇簇也全部保留**。
定义

\[
\mathfrak m_A(\omega;w)
 =2\min_{\mathcal P\text{ 为 }[2k]\text{ 的完美匹配}}
          \sum_{\{i,j\}\in\mathcal P}m_im_j,
\]

无奇簇时置零。
将质量排序为 \(m_{(1)}\le\cdots\le m_{(2k)}\)，可显式写成

\[
\mathfrak m_A
 =2\sum_{i=1}^k m_{(i)}m_{(2k+1-i)},\qquad
0\le\mathfrak m_A\le W^2.
\]

极端质量的配对公式由交换
\((M,x),(m,y)\to(M,m),(x,y)\) 证明：
原 product sum 减新和为 \((M-y)(x-m)\ge0\)；
最大与最小原已配对时直接删去该对再归纳。

若 upper 配置满足 \(I_A^H=1\)，每个 upper 簇包含偶数个 lower 奇簇。
在每个 upper 簇内部把这些奇簇配对；
合并的完整源平方增量含有全部这些 \(2m_im_j\)，
另外的交叉项均非负。
所有所选对组成 lower 全部奇簇的一个完美匹配，故逐配置有

\[
S_w^H(\omega^+)-S_w^H(\omega^-)
 \ge\mathfrak m_A(\omega^-;w).
\]

对上述真实单调耦合平均并乘 \(g_A^H\)，得到

\[
\boxed{\quad
\operatorname{Cov}_{\varphi_H}(S_w^H,I_A^H)
 \ge g_A^H\,\varphi_H[\mathfrak m_A(\cdot;w)].
\quad}
\]

\(g_A^H=0\) 时两边为零，无需条件化；
\(g_A^H=1\) 时几乎必然没有奇簇，费用亦为零。
展开式中的源索引可以重合，源点可落在 \(A\) 内，也允许零权重。

当 \(A=\{u,v\}\)，不连通时恰有两个奇簇，因而

\[
\operatorname{Cov}_{\varphi_H}(S_w^H,1_{\{u\leftrightarrow_Hv\}})
 \ge 2G_H(u,v)\,
 \varphi_H[M_w(C(u))M_w(C(v));\,u\not\leftrightarrow_Hv].
\]

这里的 \(G_H\) 是实际删图二点函数，未换成 \(G_E\)，
也没有已付的、对任意 \(K,u,v\) 一致为正的下界。

## 4. 集体响应证书和单边比较：PM15–PM20

对所有 parity 项使用上节不等式并保留真实 \(\mathsf q_K\)，定义

\[
\mathcal M_K(w)
 =\sum_{B\subseteq K}\mathsf q_K(B)\,
             \varphi_H[\mathfrak m_{\partial B}(\cdot;w)].
\]

完整结论是

\[
\boxed{\quad
0\le\mathcal M_K(w)\le R_K(w)\le L_K(w)\le V_E(w).
\quad}
\]

等价地，独立抽取原 vacuum \(\eta^0\) 与真正 fresh \(\omega\sim\varphi_H\)，
则

\[
\mathcal M_K(w)
 =\mathbf E_{\eta^0\sim\mathbf P_E^\varnothing}
    \mathbf E_{\omega\sim\varphi_H}
      \mathfrak m_{\partial(\eta^0\cap K)}(\omega;w).
\]

四个或更多奇簇的全部扇区均参与。
若按 \(B\) 先抽 label 再作单调 coupling，每个 conditional coupling
的 lower marginal 都是同一 \(\varphi_H\)，所以 lower 与 label 独立；
upper mixture 则为真正 \(\psi_K\)。
这个有效 coupling 不宣称生成了另一命名 coupling 的未揭示 \(K\) bits。

单条非 loop 删边 \(e=\{u,v\}\) 时，
令 \(g=G_H(u,v)\)、
\(\alpha=\varphi_H[M_w(C(u))M_w(C(v));u\not\leftrightarrow_Hv]\)，
\(F_e(w)=\varphi_E[S_w^E-S_w^H]\) 为 clipping loss。
精确 accounting 为

\[
F_e=\frac{2t\alpha}{1+tg},\qquad
R_e=\frac{t}{1+tg}\operatorname{Cov}_{\varphi_H}(S_w^H,I_{uv}^H).
\]

因此

\[
R_e\ge gF_e,\qquad R_e\ge\frac{g}{1+g}L_e.
\]

这一实际删图相关系数补充
[BP33](../work/retained-bypass-source-mass-batch-33.md) 的单边比较。
bridge 可以有 \(g=0\)，loop 的两种 loss 均为零。
本批没有推出任意多边 \(K\) 上一致的 \(R_K\ge cL_K\)。

## 5. 两个精确有限例固定适用范围

第一例：\(H\) 是两条不相交边 \(\{a,b\},\{c,d\}\)，
源权分别为 \((1,0)\)、\((1,0)\)，
\(A=\{a,b,c,d\}\)。
普通 FK 两边为独立 Bernoulli-\(t\)，
\(I_A=1\) 当且仅当两边都开，故 \(g_A=t^2>0\)。
但 \(S_w^H\equiv2\)，协方差为零。
两边都关时奇簇质量是 \(1,1,0,0\)，可配成两对 \((1,0)\)；
一边开时剩下的奇质量为 \(1,0\)，两边开时无奇簇。
真实匹配费用始终为零。丢弃零质量奇簇会制造错误的正下界。

第二例：\(H\) 是两顶点 \(u,v\) 的空图，源权都为 1，
而更大图 \(J\) 含一条 \(uv\) 边。
在 \(\varphi_J\) 下，\(S_w^H\equiv2\) 仍为常数，
但 \(J\) 的连通概率为 \(t>0\)。
若误把 \(H\) 的匹配费用 2 与 \(J\) 的 parity 概率 \(t\) 拼接，
就会给零协方差一个假的 \(2t\) 下界。
所以 PM 的条件图、parity 事件和完整 source-square 目标必须是同一 \(H\)；
它不能未经新证明放入以固定 \(S_w^H\) 为目标、
在更大 current graph \(J\) 上恢复边的 telescope。

两例均为手算的有限范围检查，不是临界立方格反例，也不提供宏观正质量。

## 6. 无限临界状态与可和源的次序

固定有限 \(K\)，先取有限源支持并纳入 \(K\) 全部端点，
再作原 \(\beta_c\) 的自由盒耗尽。
原 FK 与固定 \(K\)-deleted FK 分别有单调耦合；
固定有限顶点集的连通 partition 由有限路径见证最终稳定，
故这些有界 parity/matching 量都收敛，传递极限不要求它们单调。

upper 项另用原完整 FK 配置在 \(H\) 上的 restriction 识别，
不能只收敛 lower。
固定 \(K\) 下 \(D_K,Z_K,\mathsf q_K\) 只有有限项且 \(Z_K\ge1\)；
先对 cylinders 传递 mixture/density，再由概率法相等推广至有界可测量。
这里不条件于整个无限 exact cluster，也不要求 FK 簇全都有限。

真 vacuum law 的每个有限 \(K\) pattern marginal 由
\(\mathsf q_K\) 的极限确定；嵌套边集的 marginal 一致性在有限扩张和中保留，
因此给出原自由 vacuum 高温边法的 local limit。
格点度数有限，故每点 vacuum 偶 parity 也通过局部极限传递。
没有要求这个辅助 vacuum 样本的各分量有限或可被有限历史完成探索。

最后固定非负可和 \(w\)，把源逐步截为有限支持。
对固定有限 \(A\)，奇簇列表有限，匹配集合也有限；
每个簇的源质量及有限个匹配费用收敛，所有量受固定 \(W^2\) 控制。
即使存在无限簇，其可和源质量仍有限。
这不是对 \(W_N\) 的尺度一致估计。

## 7. 原历史平均与 MB 的真正 far 响应：PM21–PM25

保持原 source/history law

\[
\nu_w(\xi,\eta,h)
 =\frac{w_\xi w_\eta G_E(\xi,\eta)}{V_E(w)}
     \pi_{\xi\to\eta}(h),\qquad w\ne0.
\]

原 directed-neighbor order、完整 first-pair 规则、
全部零查询 \(K_h\) 和对角空历史都不改变。
已采用的 HC completion 使 \(K_h\) 几乎必然有限；
本批不提出新的 history 尾率或大小矩。

独立于整个 source/history 抽取原 vacuum \(\eta^0\)。
给定 \(h\)，再独立于 \(\eta^0\) 抽真正
\(\omega_h\sim\varphi_{E\setminus K_h}\)。
逐个有限 \(h\) 应用已证结论后，得到

\[
\boxed{\quad
E_{\nu_w}\mathcal M_{K_h}(w)
 =E_{\nu_w}E_{\eta^0}E_{\omega_h}
      \mathfrak m_{\partial(\eta^0\cap K_h)}(\omega_h;w)
 \le E_{\nu_w}R_{K_h}(w)\le V_E(w).
\quad}
\]

对角空历史的费用为零。
\(\eta^0\) 不是生成 \(h\) 的 sourced parity 配置，
\(\omega_h\) 也不是 clipped 原 FK。
非负性与 \(\mathcal M_K\le R_K\le V_E(w)\)
已保证原平均可积，即使 \(E_\nu|K_h|\) 或其指数矩为无穷。

进一步对任意随 \(h\) 变化但满足 \(0\le z_h\le w\) 的源权，
原 \(\nu_w\) 保持不变。
实际 response kernel 的逐项非负性给出

\[
0\le E_{\nu_w}\mathcal M_{K_h}(z_h)
 \le E_{\nu_w}R_{K_h}(z_h)
 \le E_{\nu_w}R_{K_h}(w)\le V_E(w).
\]

这里仅使用逐项非负，不额外断言 kernel 半正定。
对每个实数 \(N>0\)，取原
\(g_N(x)=e^{-|x|^2/N^2}\)，令
\(A_N^2=\sum_{x,y}g_N(x)g_N(y)G_E(x,y)\)、
\(w_N=g_N/A_N\)，于是 \(V_E(w_N)=1\)。
任意指定 \(r_N\ge0\)，令含边界的格点 \(\ell^1\) 球为 \(B_{r_N}\)，并置

\[
z_{h,N}(x)=w_N(x)1_{\{x\notin V_h+B_{r_N}\}}.
\]

于是

\[
E_{\nu_{w_N}}\mathcal M_{K_h}(z_{h,N})
 \le E_{\nu_{w_N}}R_{K_h}(z_{h,N})\le1.
\]

这正接 [MB32](../work/mesoscopic-history-buffer-batch-32.md) 留下的 far-source 目标；
source/history 权重及归一化没有随 \(z_h\) 重抽。
本式仅需 Gaussian 可和性与正有限方差，故适用所有实数 \(N>0\)；
MB 的 near-error 和 \(r_N=o(\sqrt N)\) 仍使用其自己的尺度条件。
本批没有对任意 radius 给 near-error，也没有证明左边的正 liminf。

## 8. 来源、作者与完整复核的实际范围

唯一作者 linear_response 在 FH 冻结后独立形成 parity-conditioned coupling、
完整最小匹配费用、实际 vacuum label average、单边系数和两个范围例。
root 选定研究范围并要求完整 proof/review，没有提供这些证明步骤或修复；
因此 root 是 PM 的非作者审者。
HI35 的会合作者身份不转成 PM 前件或审票。

作者在完成提交前的澄清后，实际单次全文读最终 PM524；
主稿核验后的时钟是 15:34:04 UTC。
作者实际全文读最终 review274 后核身份，时钟 15:48:06 UTC，
随后只追加并完整回读 formation LF246–290 的 45 LF；
原 245 LF 前缀精确保持，没有冒称第二次整篇最终 290 LF 阅读。
root 的实际数学审查为单次完整 main524 和完整 handoff formation245，
随后身份检查与 15:40:51 UTC 时钟，审稿覆盖整个 PM1–PM25。

作者新读 FH1–170；沿用此前完整 FH/BP/MB 主稿及其真实已接受完整审稿。
root 沿用自己此前完整审查的 FH544、BP564、MB408 及最终 reviews278/235/194。
SP 固定 pin 为 63a39a234d604e289221b6c7de66893e6e23f8b2，
MH 固定 pin 为 e2b23524f92a8807ac1993f75d6ca8f174e81fa8。
作者新读 SP1–180、615–677 与 MH1–240、335–505；
root 的新增范围是 SP1–180、MH1–240，先前 HC 直读仅 55–425。
旧 SP668 blob 曾返回 404，未独立取得旧/current 全文差分。
这些限定和已采用的 HC completion 不被扩写成新的完整 primary 阅读。

报告整合者在 16:13:52 UTC 前实际全文读 PM524、
final formation290 与 root review274，所有显示无截断；
核对九项当前源身份、十个相对链接与旧 245 LF 精确前缀。
此后整合只编写报告及 [来源账](../input/batch-36-source-ledger.json)，不增加数学票。
HI、后置低 parity 费用探索和新线性匹配候选均不作为 PM 前件。

数学程序、模型枚举、模拟、CAS、形式证明器执行：0。
有限例与 transport 论证为手证；
文档身份、JSON、链接、控制字节与 whitespace 核验仅是行政检查，
Python 均经 uv run。B20 旧诊断没有重跑。

## 9. 发表衔接与具体剩余义务

前一自然批次 B35 已实际发表在
[7eb25bf1a0a5a52027bb88ce7a51736962cd3374](https://github.com/TheorySwampland/ising-model/commit/7eb25bf1a0a5a52027bb88ce7a51736962cd3374)，
并于 2026-10-12 16:27:37 UTC 完成不可变内容、Git blob、
actual-parent diff 与外部树核验。
[实际 receipt](../msg/publication-batch-35.json) 记录 9 文件、
13 个 peer 目录不变，以及保留的 8 个并发提交、144 个外部路径。
linear_response 的临时接续与实际共同作者接受另有独立记录，
root 的 HI 个人收审仍如实保留 pending，没有被代签。
这些是发表衔接事实，不是 PM 数学前件。
B36 的 commit、actual parent、manifest 与论坛事实继续待实际发生后记录；
前批 commit 不自动充当届时最新远端 main 的实际父提交。

现在有一个完整、真实概率法上的可支付目标：
在原 \(\nu_{w_N}\)、独立原 vacuum \(\eta^0\) 与给定 \(h\) 的真正
\(\varphi_{E\setminus K_h}\) 下，证明 far 源的全部奇簇最小匹配费用具有正原平均。
仅有奇簇个数或两个分别的 hit 下界不足以代替这笔质量；
零质量奇簇、实际 \(\mathsf q_K\) 和删图相关均必须保留。
本批没有把这个尚未证明的正质量写成结果。

固定纯幂归一化、全实数网格场与混合矩极限、非高斯锚点、
完整 OS/聚类、光滑分离核及 Möbius/SCT 协变性的原题合取继续 OPEN。
