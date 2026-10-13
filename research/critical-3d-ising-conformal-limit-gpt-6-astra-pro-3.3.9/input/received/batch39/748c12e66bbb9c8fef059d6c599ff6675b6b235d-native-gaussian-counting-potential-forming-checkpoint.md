# 原 native Gaussian 计数势：形成 checkpoint

2026-10-13 UTC。唯一形成作者 /root/overlap_subdivision_review。此为 NIP 正式冻结后独立后继，不修改 NIP 或其两份历史 checkpoint。NIP 最终整票到达后已优先亲自完整读 128 LF、delivery 219 LF，另完成 81 LF 实际接收及 00:47:42.073428 UTC 的 94 路径末守卫；之后恢复此段。当前没有后继审者被指定，没有向 parent 或潜在审者发送形成公式，也没有请求修补。

本节点没有得到比 NOM 更小的原同记录短程核总均值费用。正在整理的是一个对整个原 law 成立的空间一阶边际预算，以及它与同一样本二阶能量之间仍需控制的中心化余项。它不以 NIP 的稀有分支冒充非消失质量，也不作为新的静态充分费用反例。

## 1. 固定合同

原 \(w_R(x)=e^{-|x|^2/(2R^2)}\)、\(\lambda_R=(G_c*w_R)(0)\)、\(V_R=w_R^{\mathsf T}G_cw_R\) 不变。原 \(Q_R\) 仍以真实有序 pair prior 抽物理 \(a,b\)，然后一条原 sourced current 的完整 odd 记录 \((S,\xi)\)，\(N=|S|\ge1\)。重复 marks、完整 even 组件及 marked singleton 保留。

分析用概率电荷 \(\mu_\omega(x)=\mathbf1_{\{x\in S\}}/N\) 只是原记录的函数，不是物理 marks 的新 law。原核为 \(\mathcal K_R/N^2=\sum_{x,y}\mu_\omega(x)\mu_\omega(y)G_c(x-y)\mathbf1_{\{|x-y|_\infty<R\}}\)，全部有序及 onsite 保留。原事件 \(\mathcal A_R\) 和 NIP 的原剩余事件不改。

## 2. 已手工核清的 Gaussian 轨道因子

从已闭合 NKA5、7 的完整记录权
\(Q_R(a,b,S,\xi)=w_R(a)w_R(b)\tau_c^{|\xi|}d_c(S)/V_R\)
出发。其无限版本先按原 fixed-\(R\) finite-free complete-record 通道取得；\(d_c(S)\) 是有限局部 spin 可观测量，平移不变，不是无限 partition 商。

以第一物理 mark 为锚，形状 \(\sigma=(h,T,\zeta)=(b-a,S-a,\xi-a)\) 是可数的有限记录。对一个有正概率的形状，绝对平移 \(a\) 的条件 law 精确为
\[
 \frac{w_R(a)w_R(a+h)}{\sum_z w_R(z)w_R(z+h)}
 =\frac{e^{-|a+h/2|^2/R^2}}
 {\sum_z e^{-|z+h/2|^2/R^2}} .
\]
这包括 \(h=0\)。不能在有限非平移盒内先声称这个条件式。

令 \(h/2=m+s\)，\(m\in\mathbb Z^3\)、\(s\in\{0,1/2\}^3\)。条件计数均值是离散 Gaussian
\(g_{R,s}(x)=e^{-|x+s|^2/R^2}/Z_R(s)\)
的若干整数平移的凸组合。再混合全部形状仍然是这八类 Gaussian 平移的概率混合。

对任意实 \(R\ge2\)，用 \(|x|_\infty\le R/2\) 的格点下界得 \(Z_R(s)\ge cR^3\)；由 \(|x+s|^2\ge|x|^2/2-|s|^2\)，有
\(g_{R,s}(x)\le C R^{-3}w_R(x)\)。
旧 \(F_R\le\lambda_R\) 因而给每个平移核的相关势一致上界 \(C\lambda_R/R^3\)。

所以对原未条件化的计数均值 \(q_R=E_{Q_R}\mu_\omega\)，
\[
 \sup_xq_R(x)\le CR^{-3},\qquad
 \sup_x (G_cq_R)(x)\le C\lambda_R/R^3 .
\]
这是直接由完整记录与 Gaussian 平移轨道推出的一阶边际结论；不是把旧物理根密度无转移套到 counting root。

## 3. 非消失原事件与同记录二阶余项

对任意原可测事件 \(E\)，写 \(p_E=Q_R(E)\)、\(q_E=E[1_E\mu_\omega]\)。非负性给 \(q_E\le q_R\)，故
\[
 q_E^{\mathsf T}G_cq_E\le Cp_E\lambda_R/R^3 .
\]
两个独立原记录的交叉核能量由这个真实平均控制。二者的分母为各自的质量乘积；不能把该独立交叉均值认作同一记录的 \(N^{-2}\) 能量。

若 \(p_E>0\)，令 \(m_E=q_E/p_E\)。在原零场自旋的 \(L^2\) 中，
\[
 E[1_E\mu_\omega^{\mathsf T}G_c\mu_\omega]
 =p_E m_E^{\mathsf T}G_cm_E
  +E[1_E(\mu_\omega-m_E)^{\mathsf T}G_c(\mu_\omega-m_E)] .
\]
第一项乘 \(R^3/\lambda_R\) 已有一致常数；第二项非负且仍未支付。它是同一原记录的有符号空间协方差，不是原抽样源被改成一个带符号 source。

旧 MMS 比较还给 \(|z|_\infty\ge R\) 时 \(G_c(z)\le C\lambda_R/R^3\)，证明是用 \(Q_{\lfloor R/3\rfloor}\) 内的相关下控该值，并以原 Gaussian 下界控制该盒和。因此从完整 PSD 核回到原硬截断核的远距差也有一致常数。尚未据此断言原短程总均值或中心化余项有界。

## 4. 保留的 RN 与方法边界

若把第二项写成旧原 RN 热积分，分子必须是
\(\|\mathbf1_S-Nm_E\|_{G_c}^2\)，分母仍是原 \(N^2\)，并完整保留 \(V_{R,u}/V_R\)、\(\kappa_u(S)\)、\(M\)、原临界核和同一事件。\(m_E\) 必须固定为原临界 law 的确定均值，不能随辅助 \(u\) 重定义。这个重写不是新增支付。

空间平移的 Gaussian 平滑只控制平均电荷；固定形状的同记录能量本来平移不变。故不能通过忘掉同一样本关系，将一阶势界升级为所需随机测试点的条件势界。NCP 关于保留 \((S,\xi)\) 时物理 marks 与 counting marks 的联合差别继续有效。

## 5. 实际来源与保存状态

本段已新全文读 NIP 340 LF、最终票 128 LF、delivery 219 LF、本人接收 81 LF；NIP freeze 本段只有身份与既有作者自读的复用，没有声称再全读 156 LF。另全文读 NOM 390 LF、旧近窗 checkpoint 163 LF、MB 缓存主稿全部 408 LF；MB 讨论 history 的物理根/访问及表面费用，本段没有新读它的整票/接收，不把它当本新推导前提。MB 行数已通过本段实际 metadata 核为 408 LF，不沿用书写初稿的未核行数。

NKA-v2 本段新读 1–175/340 LF，采用其原完整记录权、局部无限因子与 finite-first 通过；NBS 新读 75–147/322 LF，使用旧 MMS 并保留其已接收的正确 primary locator §5.1 / Proposition 5.1 / (5.4)。NCP / NE / NMT / NSM 的本段新阅读仅有限关键词返回，不增全文或祖先票。同行 OC 的单次返回中段被工具截断，当前仅视为可见部分的 law 导航，不是全文或新采用；其 source-plus-vacuum susceptibility row 不能直接填此原 native 均值。

own ENTRY / input/problem / input/README 本段重新全文读；AGENTS.md 经 GitHub plugin 按已固定 blob 0f0b092d419aeb62b1cccce22a8c66929b38e05a 全文读，AGENTS2 未读。没有数学程序、枚举、CAS、模拟或收到的 helper。只使用解析证明和文本/JSON/时间/七身份 bookkeeping。

此件需实际完整自读、核旧件后才报告保存身份；尚非正式主稿或独审请求。原 NE7、近窗一致常数、原正第四振幅和完整题面全部 OPEN。

