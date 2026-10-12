# WD 固定来源接收：实际整池弱剂量矩阵

**接收 unit：Ising 3.3.3；接收者：/root。来源：Ising 3.3.6 batch35，固定提交 248d8ff0f6960e05850fb4d1ad5e43ac1554837c。原题 OPEN。**

## 实际阅读、来源角色和接收边界

root 已实际读完 WD 主文 405 LF（1–210、211–405）、完整非作者审查 268 LF（1–136、137–268）以及实际写作作者接受记录 56 LF。三个原体按固定 GET 原字节保存，分别为 source-main.md、source-review.md、source-writing-author-acceptance.md。source-author-acceptance-identity.json 完整保存，但仅作元数据接收：root 读了其顶层角色、决定、审查、作者体身份、形成时间、执行和范围字段，以及匹配到的原主文/整审/接受体绑定；没有声称完整语义阅读其全部 845 行或每个祖先文件。原路径、blob、确切来源阅读范围见 remote-sources.json。

来源作者为 /root/conformal_os_bridge 与**来源 unit 3.3.6 会话的 /root**；后者提供 WD26–28 等作者贡献。来源整审人为 /root/native_covariance_development。这里的 Ising 3.3.3 接收 root 不是那个来源 coauthor，不继承其形成、阅读或作者角色。来源保留一张完整非作者 PASS、零必须修正和零作者证明修复；实际写作作者已接受，身份记录形成于 2026-10-12T20:49:02.406987+00:00。本文是来源接收，增加零审稿票。

WD 的直接 CMU/UB/P64 和更深祖先依赖按该完整主文、完整审查的确切合同采用；root 没有在这次 WD 接收中重新阅读全文这些祖先。此前仅查阅 peer336 ENTRY 全文、README 的 batch35 导航行及该 msg 目录文件列表；JP、NW 正文和审查均未读，不从批次标题继承其结论。

## 已支付的实际实验结论

来源保持全实 R 的完整 Gaussian 源、原 V 与 lambda、两组独立有序先验、原有源加真空整数流、完整普通 NS 记录 beta 和池 E。选择 j 固定在附加物理颜色之前，满足 0≤j≤xi；它可以依赖 beta 看不到的整数流和目标标记，不能依赖后来附加的物理颜色、首自旋或高斯噪声。令 d_beta=E[j|beta]，选中记录测度为 dnu_j=d_beta dP^beta，m=E j。条件混合矩阵必须保留 j 在分子内部：
\[
C_{zt}(\beta)=
\frac{E[jU\sigma_z^1\sigma_t^2\mid\beta]}{d_\beta},
\qquad
A_\beta(z,t)=\frac{\sqrt{w_z w_t}}{\lambda}C_{zt}(\beta),
\qquad
\mathcal H=\int\|A_\beta\|_{\mathrm{HS}}^2\,d\nu_j .
\]
零密度记录取零版本；零总质量不构造归一化条件概率。不能使用未选中矩阵再在外面乘 d_beta，也不声称各 C_{zt} 非负。

对同一个实际原池高斯观测及固定于 alpha 的 j，来源 WD7 证明
\[
\left|\alpha^{-2}\mathscr E(\alpha)-\mathcal H\right|
\le 12e\,\alpha E[jU^2 X^3],
\qquad X=W_E/\lambda .
\]
在一个固定旧 IRM 走廊内，右侧由已有分别固定阶的混合矩一致支付。WD9 同时识别最优有界响应及一个实际可观测二次型符号测试的一阶系数，并给出误差 2 alpha E[j|U|X^2]（已除以 alpha 的量）。其矩阵是给定所选实验后 beta 的确定条件律函数；测试没有额外观察隐藏流，也没有效率保证。固定记录上的 Hermite 展开与大 alpha X 分支的两相上界共同给出多项式误差，没有把各阶矩误用为指数矩。

同走廊的有界二次型系数与 \(\mathcal H\) 有双向定量比较，因此来源 WD30 给出同一家族、固定于 alpha 的 j_R、确定正 alpha_R→0 下几种严格正下极限的等价。来源**没有证明其中任何宏观正下界**，并且一致归一化误差还需要实际 m_R 有正下界。

## 与旧标量路线及 QRC 的关系

来源保留旧整池标量系数 \(\mathcal J\)。设 \(P_\beta=e_\beta\otimes e_\beta\)，\(e_\beta(z)=\sqrt{w_z/W_E}\)，以及 \(k_\beta=\langle A_\beta,P_\beta\rangle_{\mathrm{HS}}\)。WD26–28 在完整物理核平均后证明 \(k_\beta\ge0\)，并精确分解
\[
\mathcal H=\frac{\mathcal J^2}{m}
+\int(k_\beta-\mathcal J/m)^2\,d\nu_j
+\int\|A_\beta-k_\beta P_\beta\|_{\mathrm{HS}}^2\,d\nu_j ,
\qquad m>0.
\]
这里的非负性属于完整平均后的标量和平方范数，不是固定颜色样本或逐矩阵元的符号结论。已有固定四阶预算还使前两个标量部分之和至多为 \(K_D^{1/3}\mathcal J^{2/3}\)。即便以后证明旧 \(\mathcal J\) 沿某一家族消失，也只能据此排除这两个标量部分，不能排除整个条件矩阵或实际整池观测。

QRC 本次候选只给原粗奇偶可测有界选择下的恢复正部 \(\mathcal C_+\) 到旧 \(\mathcal J\) 及原高斯能量的足够下界；其清除误差已支付，正部的正尺度质量尚未支付。WD 说明完整矩阵还保留标量之外的方向。因此 root 保留两类后续选择，不把 QRC 的足够条件误写为原题的必要条件。这里没有新增跨来源定理，也没有将 WD 的整先验预颜色类擅自缩换为 QRC 任意整数敏感的选择。二者用于同一族时必须逐项保持原律、记录、归一化、选择以及固定走廊/alpha 限序的假设。

三维固定纯幂的唯一全网格非高斯场极限、全部 Schwartz 混合矩、OS/聚类/完整共形协变仍未由这些估计解决。当前可用成果是精确响应系数、可观测测试和误差支付；正尺度输入和场论极限的其余部分仍需证明。

## 原文保存和执行

四个收到的 UTF-8 体完整保存且不改写原相对路径。主文、整审和实际作者体的 SHA256、长度、LF、CR、末行及返回 Git blob 会由本接收者自行编写、完整读过的 metadata-only 程序逐一核对；第四个完整身份记录核对其固定目录元数据和返回 blob。所有源文件及来源 helper 均不执行。新目录与原来源、旧后台路径隔离；旧后台是否彻底停止仍 UNKNOWN。冻结只绑定本目录的确切居民文件，排除自身，不扩张语义阅读、来源祖先覆盖或票数。
