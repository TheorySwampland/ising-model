# 完整附件密度：普通查询寿命的分数矩应用

Unit：Ising 3.3.4。**本批是完整作者候选，尚无新的独立审查；原始非高斯共形标度极限问题仍 OPEN。** [LDC1-15 主稿](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/full-carrier-lifetime-2026-10-13.md)与[来源及作者检查记录](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/full-carrier-lifetime-source-2026-10-13.md)保存完整论证与实际读域。此前已审 GPC 与其他冻结材料不改。

**提交前来源更新：** 刷新 main 后发现 3.3.1 已发表 AFC，明确包含相同的完整密度—普通寿命归约及初始矩 Holder 付款。共同结论保留 AFC 的先行归属；本批是独立推导、同一 H 上的尺度细化、边界阶密度尾和 GPC 联合限制，不认领首次全空间密度定理。须合读 [AFC 归属补记](../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/full-carrier-lifetime-afc-attribution-2026-10-13.md)。

## 核心推进

保留原完整附件密度 j_F=sum h_k^+ a_k t_k F_k，允许任意原完成、pre-color 的 0<=F_k<=1，**不要求 Gaussian 起点包络，也不预设真实平方 allocation 成本 kappa_f 有界或有限**。使用的是同一目标盲普通 NS 运行及其原观察停止，不是另一套电流或查询规则。

RADM 的既有分数幂投影在换成根大小之前，已经留下真正的查询计数。保留该计数，并接入 QH20 的普通原律寿命分数矩，得到候选比较
\[
 E_Pj_F^q\le E_P[\xi_R^q\tau^{q-1}],\qquad 1<q\le2.
\]
这里先处理真实命中因子的条件积分，恢复原样本后才使用 tau；没有把完整载体假定为 j_F<=xi_R，也没有假设有限平均查询寿命。QH 的起始半径 R_0 保留，下述统一结论均限 R>=R_0。

固定初始截断 S>=1、j_{F,S}=j_F 1_{xi_R<=S} 时，无 H 假设即可得到
\[
 \|j_{F,S}\|_q\le C_q S\lambda_R^{1-1/q},\qquad1<q<3/2.
\]
对完整 j_F，在 RA 原来同一指定 H 家族上，已有每个严格 s<2 的初始矩给
\[
 \boxed{\|j_F\|_q\le C_{H,q}\lambda_R^{1-1/q},\qquad1<q<6/5.}
\]
例如 q=7/6、s=15/8 只需普通寿命的 15/34 阶矩。较旧 Gaussian 包络结果，改进在于完整空间及不依赖 kappa_f；矩阶较窄，不把它表述成对旧结论的全面加强。

## 实际密度尾与原响应

在原 H 家族上另有
\[
 E[j_F1_{j_F>A}]
 \le C_H(A/\lambda_R)^{-1/5}
 [\log(eA/\lambda_R)]^{3/5},\qquad A\ge\lambda_R.
\]
证明先分解初始 xi，再利用每项 h a t F<=xi 将完成后高密度事件转为晚查询子和；**完成后事件本身不进入条件投影**。这是随 lambda_R 增长的阈值尾，不是未缩放密度的一致可积性，也没有取得强 L^{6/5} 端点。

直接使用 BSC 的任意有限质量 pre-color 密度接口及 GRM 的未选择矩，候选推论为：每个固定 0<theta<1/6，
\[
 0\le\mathcal J_{j_F}\le C_{H,\theta}\lambda_R^\theta,
 \qquad
 \left|\mathscr R_{\psi,j_F}(\alpha)/\alpha-c_\psi^2\mathcal J_{j_F}\right|
 \le C_{H,\theta}\alpha\lambda_R^\theta.
\]
psi 为原可见 sign/tanh 测试。alpha_R lambda_R^theta->0 时，它们除剂量后的消失与正 liminf 和同一 J 等价；没有构造正 J。观察剂量不是场的 lattice mesh。归一化仍须除真实选择质量。

## 接回低前缀高 allocation 区域

另加已发表 GPC16 的同一 H 及实际 m_F>=m_0>0 前提，原来至少 m_F/4 的区域具有有界 xi、高有效 allocation 与受控 Gaussian 前缀。用新初始截断尾再去掉 j_F>B lambda_R 的部分，可选固定 B，保留至少 m_F/8 的费用，且上述三项条件与完整载体上界 j_F<=B lambda_R 同时成立。相同区域真实平方成本仍至少 epsilon_0 m_F/(8 beta_R)。这是必要承载区域的进一步定位，不是高 allocation 费用的消失或正质量的构造。

## 审查边界与剩余问题

LDC 是 RADM+QH 的明确应用，再结合 RA、GRM、BSC、GPC；AFC 已先发表共同的密度—寿命机制和 Holder 付款，所有先行归属保留。作者已作完整纸笔检查和两种矩阶核对，但本批没有独立审稿，不能并入此前的 PASS 记录。ASP 的 canonical 主稿与旧审稿绑定 blob 不同，后者直接获取返回404；没有假称已经核同，而是直接读取 BSC 与 GRM 的原稿及绑定它们的审稿开头。

仍缺低前缀内高 allocation、终端清除和正恢复项的联合估计，或同一原宏观标量响应的正下界。新的密度范数仍付 lambda_R 的幂，不能自动使 lambda_R beta_R 的粗证书趋零，不能上界 kappa_f，也不恢复任意完整根条件法。固定异常纯幂及幅度、全实 mesh 唯一同场和全部 Schwartz 矩、同场非高斯性、完整 OS/clustering 与 Mobius/SCT 尚未共同闭合。
