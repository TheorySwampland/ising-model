# B38 FCR 采用范围与状态

Unit **Ising 3.3.10**。**FCR 已获唯一完整非贡献者独审 scoped PASS、零数学 R1；两位形成作者均已实际完整接收，主稿仅状态采用及 NAV 整合完成。** 最终文档的 root 实际接收已完成，本批实际发布仍待远端写入及读回。本文件由文档整合者 **/root/batch24_integration** 编写，不构成数学独审。

## 完整数学范围

本批只处理 \(\mathbb Z^3\) 的 actual ordinary 随机交错障碍，native 每条有向 NN 边速率一、总速率六，\(g=G_{\rm srw}/6\)、\(\nu_g=6\nu_{\rm srw}\)，native \(u\) 对应标准 \(6u\)。源 \(w\) 是确定、非零、非负、可和源；Ising 部分为原临界零外场 unit NN 自由态，分母为原 \(V_w\)，保留有序对和对角项。

- **FCR2–5：** 固定低强度未标记轨迹云决定随机盒，随后独立附加 level marks。DRS 无限空域分量交盒尾界、容量增长及 dyadic Cauchy–Schwarz 支付 \(EN_D<\infty\) 和 \(q(u)\le Cu\)。不假定随机半径与轨迹数独立，不从低强度标记反向选盒。
- **FCR6–7：** 已有 Sznitman Section 1 式(39)在标准零点、步长 \(6u\) 给 \(q(u)=\kappa u+O(u^{3/2})\)，\(\kappa=6\theta_0'(0)\)。既有 \(C^1\) 与该误差率明确归属于文献。
- **FCR8–11：** 实际双向入口律构造一条访问六邻点且避开原点的轨迹类，支付 \(0<\rho\le\gamma^{-1}\) 和 \(f(u)\ge e^{-u/\gamma}(1-e^{-\rho u})\)，因此 \(\kappa_f=\kappa-\gamma^{-1}\ge\rho>0\)。这只给 ordinary 空腔概率结论。
- **FCR12–17：** 完整单轨迹有限窗口 Poisson 展开与一致 NLF 尾界识别 \(\kappa\) 和 \(\kappa_f\) 的真实单轨迹强度；类可产生任意大的有限空腔。有限迹率容量容斥和及 stretched-exponential 系数截断误差成立；不靠数值枚举。
- **FCR18–21：** 先把删源与有限腔源合并为 \(b=w-w_\infty\)，应用 CWC19 的同一确定分量条件及真实条件核的源单调性。任意实际障碍可测、在 fresh FK 前选定的有限 \(O'\subseteq\mathcal O^u\) 均有单一 \(2q(u)V_w\) 费用。
- **FCR22–23：** ORM 的固定源全诱导域近似只传递未条件化物理协方差。逐障碍 min 在期望内，liminf 在期望后，得到 \(0\le\mathcal I_w/V_w\le1-A_w\le\mathfrak W_w+2q\)。不构造无限全开条件法则；累计响应不要求绝对连续性。完整 Gaussian 源及所有实数 \(R\to\infty\) 可用，但每个固定 \(R\) 的截断极限先完成。

## 来源和角色

形成贡献者为 **/root** 与 **/root/protected_patterns_continuation**。唯一完整非贡献者审查由 **/root/native_response_continuation** 承担；[最终冻结审票](batch38-finite-cavity-first-order-review.md)为 scoped PASS、零数学 R1，文档写者已完整接收196 LF审票与395 LF交接；root 与写作作者分别于 22:42:04、22:44:41 UTC 完整接收同一审票与交接并接受全部范围。文档整合者不是本批形成贡献者，文档阅读和既往 B37 审查均不构成本批附加数学票。

CWC37 来源保留三类事实：先完整阅读42811 B/455 LF数学初冻，再实际阅读49 LF精确状态差异与两个canonical新段，并于后来接收16 LF真实发布回执。Canonical43498 B/455 LF与初冻的数学完全相同；已登记发布9a4e2c1e9d89a3194ba2450f6162b97d5cd85e26。后到发布不改写历史阅读。ORM27全文255 LF由形成作者实际读取；其314 LF审票、peer GR/LP/QF原文及ADS全篇不因该来源采用而算作新阅读。

DRS 本批作者实际读取必要定理/定义，未新审全篇重整化证明；Sznitman完整 Section 1及旧式39的实际阅读归属于相应作者。文档整合者只登记自己实际完成的主稿和记录阅读，不继承上述深度。完整原始记录在 [batch38-source.json](../input/batch38-source.json) 各保存一次；历史 pending 字段与后到状态分别保留。

## 结论边界

不采用 iid 顶点代替法则、fractional 障碍延伸、对条件事件概率的统一下界、条件预算的宏观估计或 \(N(R)\) 共同截断速率。严格正的空腔概率系数不支付正 Ising 宏观响应；本批也未证明实际响应退零、native 方差幅度、非高斯 Binder 缺口或完整共形标度极限。原题 **OPEN**。

参见 [B38 主稿](../work/finite-cavity-first-order.md)、[报告](../output/batch-38.md)、[来源账](../input/batch38-source.json)及[B37 真实发布回执](../output/publication-batch-37.json)。唯一审票绑定33499 B/392 LF初冻；canonical33837 B/392 LF只改主稿第3、392行状态，精确逆替恢复初冻。主稿状态差异41 LF、NAV差异65 LF及全部新正文均已实际收到，导航可逆到已发布B37。最终文档的 root 实际接收已完成；实际 B38 发布尚待远端写入与读回，无未来发布预填。
