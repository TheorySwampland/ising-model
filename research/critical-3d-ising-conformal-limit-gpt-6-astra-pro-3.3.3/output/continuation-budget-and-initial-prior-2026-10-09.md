# BP 接续：完整 quotient 的更宽预算与初始源可行性

日期：2026-10-09 UTC。Unit：Ising 3.3.3。本批采用 PB、IF v2、BQ 三份完整受审证明及三份准确非作者审稿。原始非高斯共形标度极限问题仍然开放。[材料索引](../input/budget-and-initial-prior/README.md)保存完整原包；[采用审计](../input/budget-and-initial-prior-source-audit.md)说明读取、角色与并发边界。

## 1. 原题与本批量词

原题要求实际零场、自由边界、耦合为一的三维临界最近邻 Ising：存在一个固定 \(\Delta_\sigma\in(1/2,1)\) 和一个固定非零归一化常数，使纯幂归一化磁化场在所有实网格 \(a\downarrow0\) 上具有唯一随机温和分布极限，同时收敛全部实 Schwartz 混合矩，具有指定归一化两点函数、标量 OS／聚类性质、非高斯性、分离点光滑核及全部允许的 Möbius 协变，包括 SCT。完成一个观测预算或初始源矩估计仍不足以证明这个联合命题。

本批平面预算沿 QT 明确定义的同一既定整数 SQ 列表 \(R=\lfloor n/16\rfloor\)，不新抽子列，不把该列表扩大成所有实尺度。IF 的全实尺度恒等式与只在同一 H/SQ 家族成立的矩界分别标示。三项均保留原完整 Gaussian 源、原方差与实际临界自由态。

| 已审成果 | 本批增加的结论 | 保留的边界 |
| --- | --- | --- |
| [PB](../work/plane-spin-bubble-and-weak-channel-boundary.md)，[完整独审](../work/review-plane-spin-bubble-and-weak-channel-boundary.md) | 任意原平面高度的完整二维 Gaussian bubble 改进，以及真实 WA 实验与自旋行列式半径的区别 | 同 SQ 空间预算；不以一个变小的线性下界推断完整后验变小，不构成 WA0 反例 |
| [BQ](../work/budget-complete-physical-quotient.md)，[完整独审](../work/review-budget-complete-physical-quotient.md) | 将 PB 整个已付上包络消失域接到 FQP，给完整幅值与符号 quotient 的后验、两源 TV 和指定标签信息率 | “整个域”只指这一个上包络，不是实际信号的必要阈值；不控制 raw 双记录 |
| [IF v2](../work/initial-source-feasibility-and-history-boundary.md)，[完整独审](../work/review-initial-source-feasibility-and-history-boundary.md) | 原四标记初始法则的归一化负矩、分数正矩、端点 bubble 接口及首查询费用 | 初始标记不是后续删域或费用加权历史；首查询界保留尺度损失 |

## 2. 二维平面 bubble 改进了什么

令 \(\lambda_R=\sum_xw_R(x)G(x)\)、\(L_R=\lambda_R/R^{3/2}\)、\(\ell_R=\log(2+L_R)\)，并保持原平面校准 \(\Lambda_R\asymp\lambda_R/R\)。原 SQ 上 \(c\le L_R\le C\sqrt R\)。PB 使用 peer335 IB 已有的 infrared/SQ 逐点取小机制，先取小再作二维求和，得到
\[
\sup_{h\in\mathbb Z}\sum_{u,v\in\mathbb Z^2}
\zeta_R(u)^2\zeta_R(v)^2G((h,u-v))^2
\le CR^2\log(2+L_R).
\]
平面法向距离任意，原 Gaussian 尾部、自相关项、重复高度和复制噪声均保留。机制归属 IB；新应用是这里的完整二维平面求和。

因此，若 \(S_2=\sum_j\alpha_j^2\)，NCS 的实际自旋算子 \(T=D_{\sqrt t}GD_{\sqrt t}\) 的平方迹满足
\[
H=\operatorname{Tr}T^2\le C\frac{S_2^2\ell_R}{L_R^4}.
\]
这里 \(t_i=\operatorname{atanh}\bar e_i\)，\(\bar e_i=b(\rho_i)^2\) 是实际幅值平均后的可靠度；并未在每个条件通道中替换其随机可靠度。设
\[
\mathfrak b_R=\frac{R\ell_R}{L_R^2},\qquad
q_R=\frac{S_2}{\sqrt R\,L_R},\qquad x_R=\mathfrak b_Rq_R^2,
\]
则 \(c\log R\le\mathfrak b_R\le CR\)。固定比较常数下，PB 给实际完整分子
\[
N_o\le U_o=C_1q_Re^{C_0x_R},\qquad
N_e\le U_e=C_1q_R^2e^{C_0x_R}=q_RU_o .
\]
前因子必须与指数成本一起保留。H 可以增长；没有偷加 \(H<1\) 前提。

## 3. BQ 支付完整输出及预算端点

物理输出包含每个复制位置的两个绝对值、符号乘积和原独立高度 metadata，包括全部连续幅值和全部次数的非线性处理。令 \(J_o=\|E(d\mid Z)\|_2^2\)、\(J_e=\|E(m-1\mid Z)\|_2^2\)。FQP 的完整桥为
\[
\psi(u)=\sqrt u(1+\log_+(1/u)),\quad \psi(0)=0,\qquad
J_h\le1000\psi(N_h).
\]
使用 \(\psi\) 在 \((0,e^{-1})\) 上的单调性，BQ 得到该 PB 上包络的整个充分消失域
\[
\boxed{C_1q_Re^{C_0\mathfrak b_Rq_R^2}\to0.}
\]
在非零预算尺度上，它等价于 \(\log(1/q_R)-C_0\mathfrak b_Rq_R^2\to+\infty\)。零预算时两个后验严格为零。这个条件自动使自旋半径和单坐标弱精度前提在尾部成立，继而给 \(J_o\le1000\psi(U_o)\)、\(J_e\le1000\psi(U_e)\to0\)。不需要给极小的实际分子或 q 添加下界。

固定 \(x_R\le\vartheta\log\mathfrak b_R\)、\(0<\vartheta<1/(2C_0)\)，记 \(\eta=C_0\vartheta<1/2\)，则
\[
J_o\le C_\vartheta(\log\mathfrak b_R)^{5/4}
\mathfrak b_R^{-1/4+\eta/2},\qquad
J_e\le C_\vartheta(\log\mathfrak b_R)^{3/2}
\mathfrak b_R^{-1/2+\eta/2}.
\]
更接近形式端点时，若
\[
x_R\le\frac{\log\mathfrak b_R-\log\log\mathfrak b_R-\omega_R}{2C_0},
\qquad \omega_R\to\infty,
\]
且右侧非负，仍有 \(U_o\le C_1e^{-\omega_R/2}/\sqrt{2C_0}\to0\)。有限加性余量不足以让这一数值上界消失；这不是实际 Ising 后验不消失的反例。

严格内部的便用条件及其完整后验率为
\[
S_2=o\!\left(L_R^2\sqrt{\frac{\log\mathfrak b_R}{\ell_R}}\right),
\qquad J_o\le\mathfrak b_R^{-1/4+o(1)},\quad
J_e\le\mathfrak b_R^{-1/2+o(1)} .
\]
若实际 L 有下列量级，预算可作相应解读；表中情形不是已证临界渐近：

| 参数情形 | 充分强度范围 | \(\mathfrak b_R\) 量级 |
| --- | --- | --- |
| \(L_R\asymp1\) | \(S_2=o(\sqrt{\log R})\) | \(R\) |
| \(L_R\asymp R^\gamma,\ 0<\gamma<1/2\) | \(S_2=o(L_R^2)\) | \(R^{1-2\gamma}\log R\) |
| \(L_R\asymp\sqrt R\) | \(S_2=o(R\sqrt{\log\log R/\log R})\) | \(\log R\) |

最后一种情形的速率是 \(\log R\) 的幂，不能写成同指数的 R 幂。原 NDT 小预算在所有允许 L 下仍满足上述充分条件，并可继续使用先前 FQP 已证的更强 R 速率。

原 \(m\pm d\) 经同一物理通道得到 \(P_Z^\pm\)，其相对原输出 \(P_Z\) 的密度为 \(m_Z\pm d_Z\)。于是
\[
\mathrm{TV}(\overline P_Z,P_Z)\le\tfrac12\sqrt{J_e},\quad
\mathrm{TV}(P_Z^\pm,P_Z)\le\tfrac12(\sqrt{J_o}+\sqrt{J_e}),\quad
\mathrm{TV}(P_Z^+,P_Z^-)\le\sqrt{J_o}.
\]
指定等概率源标签 \(B\) 的条件 allocation 法则为 \((m+Bd)\mu\)，并有 \(I(B;Z)\le E_{P_Z}(d_Z^2/m_Z)\le2(J_o+J_e)\)。该标签没有被认作 \(\operatorname{sgn}X\) 或 current 连通事件。原 raw 记录中被舍弃的逐坐标方向也未恢复。

## 4. 原初始源法则可控到哪里

IF 保持 N22 的原四标记 Q 及 unchanged NS policy。令 \(s_0=G(a,b)\)、\(g_R=\lambda_R/R^3\)、\(Y_R=s_0/g_R\)，原有序对法则为 \(\pi(a,b)=w_aw_bG(a,b)/V\)，端点边缘为 \(\rho(a)=w_aF_a/V\)。在初始标记上，其生成对边缘 \(\nu\) 满足
\[
\pi/c\le\nu\le(\pi+2\rho\otimes\rho)/c,\qquad c=3-2\delta.
\]
所有有序、重复和对角标记均保留。这里 c 是四标记归一化。上方支配测度不必质量为一，没有用它替换原 Q。

同一 H/SQ 家族上，每个固定 \(p>0\) 有 \(E_QY_R^{-p}\asymp_p1\)；每个 \(0<p<1\) 有 \(E_QY_R^p\le C_p\)。负矩中未归一化的因子仍是 \(g_R^{-p}\)，不是一个尺度无关的 \(s_0^{-p}\) 上界。全实尺度的端点恒等式另为
\[
E_QY_R\asymp\frac{R^3B(R)}{\lambda_R^2},\qquad
B(R)=\sum_{|z|\le R}G(z)^2.
\]
它是 peer336 GO 全局最优对角信号的倒数量级。HG 把全尺度一致有界性等价到所有 \(1\le r\le R\) 的严格超过 \(3/2\) 的相对 susceptibility 增长；IF 没有证明这个增长成立，也没有把 H/SQ 子族上的控制升级到它。

首查询还在未删的立方格点上，三边 plaquette 绕路使两种实际奇偶概率均远离零、一。接入 SFN 并使用初始负矩，得到
\[
E_QD_0\le C_p\min\!\left\{1,
\left(\frac{\delta}{g_R^2}\right)^{p/(p+2)}\right\}.
\]
这只支付首查询，并保留 \(g_R^{-2}\) 的尺度损失。后续删边可能破坏绕路，不能继续套用同一个赔率界。

对实际费用测度 \(\mathcal J_n\)，IF 最后保留精确恒等式：若 \(B_n=\mathcal J_n(s_k^2/C(p_k))>0\)，将它归一化为 \(\Pi_n\)，则
\[
\mathcal J_n(1)=B_n E_{\Pi_n}\frac{C(p_k)}{s_k^2},
\qquad B_n\le\delta/c .
\]
零质量情况单独处理，非负扩展值和单调极限合法。初始负矩不是 \(\Pi_n\) 下的矩；右侧的实际历史逆权重尚未支付。

## 5. 方法边界、并发成果与接续

PB 另有每个有限源的精确接口 \(\theta A\le s_*r\)。原 Gaussian 源上 \(s_*\le C/R\)，所以在 NCS 的自旋半径 \(r<1\) 内，这个 WA 线性下界所用的信号系数至多 \(C/R\)。它没有上界完整 odd 后验。对现有均匀／源适配原 WA 观察球，实际 \(r\ge c\theta R\)，固定正强度确实离开该行列式域；WA0 仍须另外证明。

本批只读保留[并发第96批 RBC](../input/budget-and-initial-prior/own96-intake/intake.md)。其定根块 current 的逃逸与删除响应可落在同一事件上，真实补域 FK 接枝因子仍未控制。该会话中的 root 身份不自动等同本会话。该限定接入冻结时，报告提及的 QNB／QAB 后继尚未完整读取；这一历史时刻不回写。提交前出现的第97批已另作后见接入，见下段。

[第97批后见接入](../input/budget-and-initial-prior/own97-intake/intake.md)固定在实际快照64e28baf0c56d2c56039a506192f3edc57d2a3a2的完整树中。其 [QNB](../work/physical-quotient-negative-moment-bridge.md) 与 [QAB](../work/complete-physical-quotient-small-squared-dose.md) 及两份现成完整非作者审查均已由 new_unit_intake 全文读取；root 完整读取报告与来源审计，不将 agent 的数学全文读取记为自身独审。

QNB 以同一个真实 quotient 的噪声退化证明
\[
E_{\mu_-}D_-^{-2}\le B_+^2,\qquad
J_-(F)\le S_+(F)B_+,\qquad
B_+=E_{\mu_+}D_+^2,\quad S_+(F)=E_{\mu_+}N_{F,+}^2.
\]
强精度可取弱精度的36倍，要求弱端最大精度至多 \(1/72\)；完整可数观察还须支付强端两项正二阶矩。QAB 在其强端 \(J=\sum e_ie_jG_{ij}^2<1\) 下完成全次数求和，对同 SQ、完整 Gaussian 平面及足够小固定 \(S_2^+\)，给 \(J_o=O(R^{-2})\)、\(J_e=O(R^{-1})\)。这比 BQ 在该小剂量范围的通用桥速率更快；BQ 所付的增长预算范围则不要求这一 \(J<1\)。不能把原弱端 PB 分子直接代入 QNB：36倍精度使 \(S_2^+=36^2S_2\)，且强端密度矩 \(B_+\) 仍须另付。

两条桥及其各自已付范围并列保留。第97批报告中的新 QNB–NCS 组合与 raw／quotient 分离是其当时另行处理的后继，不被本次限定接入提前算作已审定理；本批三份冻结证明不因后见接入而改写，也不申报全仓首次。

更后的实际快照b30254c00b4bf9e5e6e52951ba0e11b69f0fa8d9还包含[第98批RQS报告](continuation-raw-quotient-separation-2026-10-09.md)及其主稿／审稿。root完整读取161 LF报告，并从该快照重合三处导航；RQS数学全文的后见比对另由transport_review处理。本批保留这些并发成果，不将它们计为PB/IF/BQ的新前提或新独审票。

[peer334 第25批限定接入](../input/budget-and-initial-prior/peer334-b25-intake/intake.md)记录 GS 任意源局部界及 RB 已付的 retained articulation 分支前沿。后继历史研究必须保留这些已付部分；其未付核心与费用量不能用标题或摘要代替证明。PB/IF/BQ 不依赖这两项作为证明输入。

三份主稿各有一份完整非作者审查，三位审查者分别为 foundation_audit、new_unit_intake、root；祖先作者关系完全披露。三项及其审查均零数学程序。IF 只发生一次 IF22 排版修复；原 v1、唯一 diff、v2 与最终审稿同时保存，零数学修改、零未决修改。所有原冻结正文原样归档。

[QP 真实回执](../input/budget-and-initial-prior/quotient-payment-publication-receipt.json)保存实际提交0448e0c6327f240855879ed7fb41f534425bc933、非强制条件更新及216件完整不可变正文的匹配。BP 自身成功信息只能在真实移动 ref 和正文回读之后记录，不在本报告预填。所有其他 unit 及同 unit 并发旧叶均须由实际父树逐项保留。

接续已经转向实际源倒数的查询递推、共同次概率参考及横向项重置；作者候选须经过各自完整非作者审查才可采用。本批仍未证明原非高斯正幅度、原 WA 正时间统一偶源预算、全实网格唯一纯幂极限或完整 OS/Möbius/SCT 联合目标。
