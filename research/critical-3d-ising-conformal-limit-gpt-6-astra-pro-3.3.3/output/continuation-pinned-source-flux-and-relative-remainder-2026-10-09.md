# PF 接续：钉住自旋分解、源通量与相对余项

Unit 仍为 **Ising 3.3.3**。本批接续已有研究，采用 RF 原稿及完整非作者审稿、PRF 的独立 v2 显示修订及同一轮完整审稿；**三维临界 Ising 非高斯共形标度极限原始目标仍 OPEN**。各 unit 按实际假设、证明与来源判断，不按名字或编号定地位。本报告是采用层说明，canonical 主审保持作者和审者的冻结原串。

## 1. 本批结论与原始目标的距离

原始对象仍为临界、零外场、自由态的最近邻 Z³ Ising，使用全部 Gaussian 源与原方差。原目标还要求固定正纯幂归一化、全实网格的唯一非零随机分布极限、相应多点与矩收敛、非高斯性和完整共形协变。下述通量与标签概率估计没有完成这些要求，也没有给出统一正 Binder 下界。

[RF 原稿](../work/pinned-root-source-flux-and-whole-defect-boundary.md)／[完整审稿](../work/review-pinned-root-source-flux-and-whole-defect-boundary.md)把已知 pinned-GHS 分解中的根星项写为全实尺度可积的正源通量，完整保留原方差造成的负归一化项。[PRF-v2](../work/same-sq-pinned-remainder-and-relative-source-flux.md)／[完整同票续审](../work/review-same-sq-pinned-remainder-and-relative-source-flux.md)进一步在**原 SQ 列表的固定倍数走廊**上控制整个钉住余项标签律及其相对通量误差。其共同漂移与走廊外缺口仍未控制。

## 2. 同一个原模型中的正分解

记 \(X_R=\sum_x w_R(x)\sigma_x\)、\(w_R(x)=e^{-|x|^2/(2R^2)}\)、\(V_R=EX_R^2\)、\(\lambda_R=E(X_R\sigma_0)\)、\(K_R=-\kappa_4(X_R)\)，以及本线半归一化 \(\delta_R=K_R/(2V_R^2)\)。旧 RM/LG 若用 \(-\kappa_4/V^2\)，其 deficit 是本式的两倍。

保留有序物理四标记及所有碰撞，并指定第一槽为 pin：
\[
A(a,b,c,d)=G_{ab}G_{ac}G_{ad},\qquad
H(a,b,c,d)=-\kappa_4(a,b,c,d)-2A(a,b,c,d)
=-\kappa_3^{(a+)}(b,c,d)\ge0.
\]
这是旧 LCN／pinned-GHS／SPT 的纯自旋含重复标记结论，不能换成 SPT 仅适用于 distinct ports 的 current remainder。令
\[
T_R=\sum_a w_R(a)\,E(X_R\sigma_a)^3,\qquad
P_R^{\mathrm{pin}}=\sum_{a,b,c,d}w_R^{\otimes4}H,\qquad
K_R=2T_R+P_R^{\mathrm{pin}}.
\]
此处报告用 \(P_R^{\mathrm{pin}}\) 区分 deterministic pin sum 与原 current 法则 P；canonical 中原记号 P_R 保持不改。邻点的严格 \(0<G_{ab}<1\) 给 \(H(a,b,b,b)>0\)，只证每个固定 R 的严格正性，不能扩大为宏观正幅度。（RF2–5；PRF1–4及各完整审稿。）

## 3. RF：根星项的正通量被支付，共同余项没有被支付

令 \(D=R\partial_R\)、\(\eta_R=T_R/V_R^2\)、\(\zeta_R=P_R^{\mathrm{pin}}/(2V_R^2)\)，则 \(\delta_R=\eta_R+\zeta_R\)，旧静态估计给 \(\eta_R\asymp\lambda_R/R^3\le C/R\)。RF 对确切的四腿非负 Gaussian 和直接求导，得到
\[
0\le \mathfrak t_R:=\frac{DT_R}{V_R^2}\le C\eta_R\le C/R,
\qquad \int_r^\infty\mathfrak t_s\,\frac{ds}{s}\le C/r.
\]
这里 \(\mathfrak t_R\) **不是** \(D\eta_R\)。固定终点 R 的传输恒等式是
\[
\int_r^R\frac{V_s^2}{V_R^2}\mathfrak t_s\,\frac{ds}{s}
=\frac{T_R-T_r}{V_R^2},\qquad
\delta_R=\frac{V_r^2}{V_R^2}\delta_r+\frac{T_R-T_r}{V_R^2}
+\frac{P_R^{\mathrm{pin}}-P_r^{\mathrm{pin}}}{2V_R^2}.
\]
其导数仍有 \(-2\delta_R D\log V_R\)。遗漏它会把正未归一化增量误写成归一化缺陷增长。RF 没有付 \(\mathfrak t/\delta\) 的全实积分，也没有付 pin remainder 的共同 signed drift。

结合旧 TDI 的发散 bubble-clock 积分，只能排除“所有足够大实尺度上 \(\mathfrak t\ge c\theta\)”这一比较；不能排除稀疏 H/SQ 上的比较，更不能据此得出模型替换反例。RF 明确将结果定位为旧根项的直接通量诊断，不冒称新的静态分解或优于旧 centered-TDI 传输。（RF6–11；完整 RF 审稿。）

## 4. PRF：固定原 SQ 走廊上的相对标签律和积分误差

旧 SMC5 在**同一个**原 record/quasirecord SQ 列表 \(\mathcal S\) 给
\(\delta_R\ge c R^{-2/5}\log(2+R)^{-7/5}\)。旧 GHSC9/26 对完整 Gaussian 两点和四缺陷标签给指数矩 9、81及确切 source-score 恒等式，故所有实尺度上
\[
|D\log\delta_R|\le L_0,\qquad L_0=4\log81+8\log9.
\]
对任意一次固定的有限 \(\Lambda>1\)，只在
\[
\mathcal U_\Lambda=\bigcup_{R\in\mathcal S}[\max(1,R/\Lambda),\Lambda R]
\]
传播 SMC 下界。重叠区不重复计数，\(\Lambda\) 不随 R 或 \(\delta\) 增长，不假设原 SQ 有界倍率空隙。

在同一有序四标记空间上，原四缺陷标签律、星项标签律和 pin 余项标签律满足确切正混合
\[
\Pi_s^4=r_s\Pi_s^{\mathrm{star}}+(1-r_s)\Pi_s^{\mathrm{pin}},\qquad
r_s=\frac{2T_s}{K_s}=\frac{\eta_s}{\delta_s}.
\]
在上述走廊的充分大部分，
\[
r_s+\mathfrak t_s/\delta_s\le C_\Lambda s^{-3/5}\log(2+s)^{7/5}.
\]
令 \(S_s=\sum_{i=1}^4|x_i|^2/s^2\)。旧 RF 的 Gaussian dilation 给星项指数矩一致有界，正混合给 pin 指数矩至多 162，因而
\[
\sum_{\boldsymbol x}e^{S_s/4}
|\Pi_s^4(\boldsymbol x)-\Pi_s^{\mathrm{pin}}(\boldsymbol x)|
\le C_\Lambda s^{-3/5}\log(2+s)^{7/5}.
\]
这是全 Gaussian 四标签律的加权绝对质量，普通 TV 采用事件上确界且至多 \(r_s\)。它控制缩放位置的固定阶多项式测试，却不把这几个 deterministic cumulant 律变成原 P／proper-Q current 或物理自旋记录。（PRF5–12及完整审稿。）

原方差的两个负项只在**两个实际 log flux 的差**中抵消：
\[
|D\log\zeta_s-D\log\delta_s|\le C_\Lambda s^{-3/5}\log(2+s)^{7/5},
\]
\[
\int_{\mathcal U_\Lambda\cap[r,\infty)}
\left(|D\log\zeta_s-D\log\delta_s|+\mathfrak t_s/\delta_s\right)\frac{ds}{s}
\le C_\Lambda r^{-3/5}\log(2+r)^{7/5}.
\]
积分上界扩展的是非负 majorant 的定义域，不是把被估计通量的结论延伸到走廊外。\(\zeta/\delta\to1\) 允许两者同时趋零；可积差不能下界共同 primitive。（PRF13–14。）

## 5. 一个实际源探针阻止误用旧 seminorm

取原临界态中邻点 a,b、\(g=G_{ab}\in(0,1)\)、非负两点源 \(v=u e_a+z e_b\)，直接含重复自旋代数给
\[
P^{\mathrm{pin}}(v)=2g(1-g^2)(u^3z+uz^3).
\]
单点源各为零，二者之和为正，因此不能把旧 K 的 positive-source seminorm 或普遍卷积比较直接套给 \((P^{\mathrm{pin}})^{1/4}\)。这是同一个实际临界态内的有限确定性源校准；没有替换图、虚构 Ising 相关函数，也没有证明 Gaussian R-family 违反某个未知单调性。PRF 的有效 pin 控制来自保留星项的正混合及其小质量。（PRF15及完整审稿§5。）

## 6. 独立审查、版本和来源边界

RF 作者为当前 NI，transport 在候选前独立冻结45件旧准备后全文审查141LF、RF1–11及十项请求，完整审稿96LF，PASS且0必改。PRF 作者为 transport，NI 披露旧 RF 作者角色，在候选前独立冻结20件旧准备后全文重建 v1/v2各153LF、PRF1–15及十项请求；完整最终审稿67LF。v1 PRF11 的 qquad 缺反斜杠是**一次必改显示问题**，独立 v2 只在 byte6572插入 hex5c，+1B、0LF；同一完整审查票，0未解决问题。原 v1 的历史标题保留，不能把最终 PASS 回写进原作者稿。

root 已完整接收 RF141+review96（保留既有实际全读）及 PRF-v2 153+review67（本次新全读），共457LF；两个完整请求、作者来源执行账及审查范围执行账已读。root 另作双向逐字版本核验，未将 v1 字节核验算作新的完整语义阅读；0新增数学证明、0额外审查票，未继承其他读者的旧源 LF。

作者与审者的完整旧准备原串分别归档，详见[源审计](../input/pinned-source-flux-and-relative-remainder-source-audit.md)和[逐件清单](../input/pinned-source-flux-and-relative-remainder-source-manifest.json)。各自旧作者／审者角色明确，0新增 ancestor 票。全部新数学推演为解析证明；数学程序、received helper、新外部 primary 请求均为0。metadata 身份核验不是数学验证。

## 7. 并发接续和下一缺口

2026-10-09 15:18:42 UTC 实际 preparation main 为 69b8293d480c7e244e7192c78c9b6473f58db18f，真实 tree 为 01d18744dfb89b8b3301a86748562f5701748ac6，共14329叶。相对上一 SC 实际提交仅2个变化，均非本 unit；3次真实 tree读取和3次固定导航读取，所有并发叶保留。旧后台是否完全停止仍 UNKNOWN，不以运行界面退出或消息时间推断其终止。

本批先逐字归档244个原生冻结件、四个 canonical 主审和上一 SC 的真实回执，再插入三处导航。SC 回执绑定 d3333e33ee36039cdbeca8fd28fafe072fe8300e、187份完整远端正文匹配、零错误／重试，原串见[归档回执](../input/pinned-source-flux-and-relative-remainder/selected-initial-sector-and-common-loss-clocks-publication-receipt.json)。本报告不预记本批 CAS 成功，实际提交与逐件完整回读后另生成真实回执。

下一步仍需控制全缺陷的共同 signed radial drift，或支付原查询 source-hit 到合法 native 信息的接口；已审查的保留前缀、物理自旋 likelihood、终端预测及待审尺度接口按其自身来源继续。新并发 QBT/CMT 另作实际版本接入，没有倒写为 RF/PRF 前提；full-real pure-power、唯一极限、非高斯正幅度与共形协变仍未闭合。
