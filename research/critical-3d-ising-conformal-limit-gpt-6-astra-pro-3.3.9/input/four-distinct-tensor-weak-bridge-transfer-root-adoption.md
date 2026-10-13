# FBT：实际作者接收后的有限范围采用

Ising 3.3.9，/root（Lacia），2026-10-13 UTC。

采用 FBT1–29 及全部未编号证明在其精确有限图范围内的结论。唯一数学作者 source_split_review、唯一完整非作者审者 repeated_sector_bounds；审者在正式冻结后才指定，没有参与 FBT 形成。旧 SCT/ROT/TCI 作者与交叉审查关系已披露，故非盲，独立性针对本候选形成。实际作者已完整接收最终整票，0 异议、0 必改、0 修补。此 root 范围采用新增 **0** 审票。

## 实際读取与身份

root 的主稿全254LF分1–135 afc5e0、136–254 678e33实际读完；freeze127与author guard61在bd8b3e完整读；inputs330在28e60a完整读。最终审票286在bfd4ac完整读；delivery126与review guard47在a942f8完整读；真实作者接受64与reception guard65在6bff8d完整读。合计九件1360LF均无截断。收到交接摘要没有替代正文读取。

作者主稿 SHA256 cad48ec6a909e9e32fb5cecfa31c6e65eeb0fea14f248609029db43e7e0ce1e7，Git988f27dc2c283fe2f78cfc0b7cb58c9d65252f06。最终实际接受 Git483cfd5b365c8656d2e2f34bbff997d7f94cba31。完整原输入、作者件、最终票、真实接收七身份在伴随 root guard 绑定；核 hash 不增加语义阅读。

本轮没有把审者新读 RP266、SCT378、ROT360、TCI385–565 自动算作 root 新读。root 自己旧已闭合 SCT/ROT/TCI 与 RP 阅读仍按各实际记录保留；本轮另实际回读 ROT225–335 仅为另一个候选的常数核对。未重新审查保护清单中的全部祖先、UC/CV 或各 peer 链，不作全库优先权声明。

## 采用的数学内容

在四顶点路径上，两个外边 tanh 耦合为1/2，中桥为 epsilon∈[0,1/4]，原完整源 w=1，全部原观测率 q=2/[3(1+epsilon)]。该族满足 qF<=w 与完整 rho<=1。四个不同物理标签的完整累积量平方能量为 E_F(t)=24q^3 E[K_epsilon(h_t)^2]，完整零时归一分母始终为原 T0。

全实场桥分区函数恒等式给 K_epsilon=4epsilon abcd+E_epsilon、|E_epsilon|<=12epsilon^2。实际 interacting prior 相对原两独立二聚体的密度为1+epsilon sigma2 sigma3；两个偶函数因子的奇修正恰好抵消。这是同一个实际输出下的恒等式，不是把 interacting posterior 假设成独立。

由此采用

\[
\mathcal E_F(t)\le1152\mathcal E_F(0)
 +3\epsilon^2\min(25t^2/36,1)\mathcal E_U(0),
\]

以及同一个 T0 下的累计界

\[
B_F(T)\le1152T\frac{\mathcal E_F(0)}{T_0}
 +\epsilon^2\min(25T^3/36,3T)
                \frac{\mathcal E_U(0)}{T_0}.
\]

源 onsite 的初始比例属于旧 SCT，并非本次新发现。新界明确允许由这一已控制的部分驱动四不同指标部分；既有 ROT/SCT 的完整符号交叉通过 Hilbert 空间 Cauchy 保留。有限个独立此类块可逐块相加，常数不随块数变；加入块间耦合后的图不在证明内。

实际极限还给出：任意固定正时间或正有限区间，四不同指标能量与其自身零时能量之比按 epsilon^-2 发散。因此不能对该整个有限族仅用自身初始能量作齐次统一控制。但原完整 T0趋56/3，实际四不同指标能量按epsilon^2趋零，故不是完整归一能量发散，更不是原 actual M1 或临界三维模型的反例。

## 原法与边界

完整源、所有正率、物理重合根、原 endpoint/current mixture、一次 g/fullT0、同一实际输出及 p^-3 全部保持。ZZ、ZY、YZ、YY 的完整符号和未删；本结果没有单独控制这四项的绝对值，也没有改变 Gram 分母或条件化稀有事件。

原固定临界三维模型上的一般四不同指标估计、一般 actual M1、无限 current/output 通过、统一正第四振幅、固定纯幂与全实网格收敛、全部 Schwartz 混合矩、OS/聚类以及完整 Möbius 协变仍未解决。OSQ 和 NCC 此时另行审查，不作为本采用的前提或既得结论。

采用只新增本记录；冻结正文、独审、接收、旧来源及其他 unit 均不改。数学为人工推导；代码只作自写 uv 文本/JSON/路径/身份管理。实际发布尚待后续远端检查，不预签成功。
