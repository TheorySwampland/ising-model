# GPL：root 的实际范围接收，新增0审票

Ising 3.3.9，2026-10-13 UTC。Root/Lacia 仅负责本次范围采用；GPL 唯一数学作者 RS，唯一完整非作者、非盲审者 OR。OR 在正式作者冻结后指定；root 此前仅分派方向，未提供 GPL 公式、证明或修补。本记录不是第二张完整票，也不替代实际作者接收。

## 已经发生的读取与接收

Root 先核作者四件七身份（1a0288），实际全文读主稿376 LF（81db01/7ba87c）、inputs268（506e47）、freeze54 与 final guard93（f43d63）。OR 正式最终交票后先核三件（9df7b6），再全文读整票184（e83243）、delivery454（f9fcf2/b97d4d）、review guard89（b97d4d）。RS 之后实际全文接收最终三件，终核时间为07:23:39.470963 UTC；root 再独立核其两件（9be567）并完整读 acceptance51 与 reception guard71（931f76）。九件最终核心合计1,640 LF，无未补截断。

OR 整票覆盖 GPL1–21、全部未编号、四作者记录、来源与角色及原law/限序；0必改、0blocker、0candidate patch。RS 接受全部范围，0异议/修改/修补，实际接收新增0票。本 root 采用新增0票；全链 GPL 只有1张完整非作者票，所有祖先新增0票。角色澄清保持：root 是 GPI 作者与 SFA 旧审者；GTR 唯一旧审者为 OR，root 的 GTR 接收不是审票。

## 采用的精确结果

有限原 ferro prior、任意有限实 base field 与固定非负 q 下，对仅依赖有限物理集合 A 的任意非负归一化改权 f，保留同一原输出 law。D_f=E[f|O_t]，H_q(A)=(sum_a sqrt(sum_i q_iG0(i,a)^2))²。采用正矩 E D_f^p<=exp(2p(p−1)tH)、逆矩 E D_f^(−p)<=exp(2p(p+1)tH)，p>=1；有限 L²/TV 和预先固定 f,A 的有限路径 Doob 后果同时成立。不要求最小 pin pattern 概率或跨模型的 f 上界，不允许免费输出后自适应选择。

GPL 的原创新漂移和 Novikov 由全 pin 条件均值的凸包直径给出，辅助 nu 不被假设 ferro。原 Gaussian w_R、无限和 lambda_R、q=w_R/lambda_R 在有限自由盒不重调；旧 SFA/GPI 给 d_q^V(a)<=delta_R=B_R/lambda_R->0。于是 H<=|A|²delta_R，t_R|A_R|²delta_R->0 时得相对输出密度的实际 L² 与固定阶正/逆矩收敛。这不同于 GPI 的一次 cardinality 绝对 KL 界，不宣称处处改进旧费用。

固定 R,t,A,f 后，先 finite free volume 中有限输出 mixture/Fatou，再在真正无限 spin/noise 实验增加观察坐标。正矩 bounded convergence、逆矩扩展 Fatou 排除零密度，确认完整输出 RN 身份；可数独立 Brownian bridges 恢复固定 horizon 信息。没有形式无限维 Ito、无限 current/Pi0 构造或体积/尺度互换。

切图仅作 full-vertex prior 比较。采用旧 CPH quotient R_C=D_cut/zeta_C<=D_cut（零场），共同输出联合四次乘积给 N_CD<=exp(12t[H_q(P_C)+H_q(P_D)])。原删除纯噪声坐标与 e^(−t(M_C+M_D))(p_C^0)²(p_D^0)²p^(−3) 全留。原 Q_k sourced-plus-vacuum、物理重复端点、一次 g、完整 T0、全部根/源求和与未归一化静态 sector 保持。

在 E_R={|P_C|²+|P_D|²<=b_R²} 上，采用真实 L_E<=exp(12Tdelta_Rb_R²)Pi0(E_R)、M1_E<=4exp(12Tdelta_Rb_R²)。旧 GM9 的初始质量4由原根张量收缩支付：一个根leg、0<=comparison tensor<=original tensor、source-active算子帽，以及entrywise三项乘积非负，均未替换为错误PSD删除序。不是逐根质量4，不是条件化sector。

## 来源范围和保留缺口

本轮root新鲜全读GM main245及其旧整票154（ae6b43），其245 LF raw-main身份精确吻合；没有新定位GM作者接收或给其祖先新票。CPH120–170/284、CBG95–160/426新鲜部分读取022259；BIP在本轮仅有限关键词定位，不冒称新全文。GPI为root自身已闭合完整作者/实际接收历史，SFA/RP/CBG/CPH等旧读深依各历史记录，不复制RS或OR的全文/原文阅读。DSS原文是此前root在GPI阶段实际窄读，不宣称本轮新全文。身份核验和原样复制不能扩大读深。

没有证明Pi0(E_R)的正下界，也没有支付真实加权补事件、完整L/M1、逆两点函数损失、低谱余项或全signed tensor累计。上界趋初始常数不等于原整体L趋一。没有正的归一化第四幅度、全实mesh唯一非高斯场、全部Schwartz矩或完整OS/共形结论；原题仍OPEN。

OR两份当前private native forming只见交付元数据，root未开正文、未新hash、未归档。Root在GPL正式作者冻结与最终整票之后独立开始的移动协方差后继仍为私人形成，未向潜在审者交换公式，不是GPL形成贡献，不进入第49批。DGN为另一条独立接收链，不回填本稿。

本接收写成后还需root全文自读及末核，再记录实际闭合。只用自写uv文字/JSON/hash行政步骤；没有数学程序、CAS、模拟/枚举、外来helper、GitCLI或AGENTS2正文读取。旧冻结对象和其它unit保持原样；不预签本批远端发表。
