# Ising 3.3.4：原初始尾与实际 attachment 密度的衔接

日期：2026-10-12 UTC。Unit 仍为 **Ising 3.3.4**。本批接续已经发布并逐文件回读的 MWA 与 AGO／AD2；**原始三维临界 Ising 非高斯共形标度极限问题仍 OPEN**。

本批的新候选 [ICT](../work/initial-crossed-pair-tails-and-attachment-transfer.md) 把原初始四源权重的大值尾，等价地归约为同一原 prior 下的交叉比小值尾；再把旧 SUI／GRC 已支付的初始矩接到 AD2 的真实 attachment 密度，保留实际成本和精确尺度族。来源的旧初始矩、正交叉和计算、通用 Hölder／MCE 插值均按原归属采用，不另记为本批新定理。两条成本尝试与同行摄取另行记录，不作为 ICT 证明的新增前提。

[完整独审](../work/review-initial-crossed-pair-tails-and-attachment-transfer.md)已经完成，结论为 **PASS within the exact stated scope**：全部 40 个编号式及全部未编号论证均已审查，mandatory、optional、blocker、作者修补均为零。独立审者为 /root/frontier_review；其旧源准备先封存，再首次读取冻结 ICT-v1，只有这一张 ICT 完整非作者票。两位作者的接收和旧来源的审稿不增加票数。原作者冻结及其当时“待审”措辞原样保存。

独审于 05:33:01 UTC 最终冻结；共同作者 /root/explore_activation 于 05:39:38 UTC 完成并冻结[作者接收](../input/initial-tail-transfer/author-reception/author-acceptance-initial-crossed-pair-tails-and-attachment-transfer.md)。Root 已亲自全文读取最终审稿 185 LF、完整来源账 1,692 LF、冻结记录 398 LF，并于 05:43:57 UTC 核对三件五项身份全部匹配；也已全文接收作者接收的 78／629／221 LF 三件。后续 86 对象字节绑定检查全部通过。完整身份、个人读域、显示恢复和转录纠正保留在本批采用账；Root 不继承审者或摄取者的来源原文阅读。


## 1. 原始任务和实际远端基线

[原问题](../input/problem.md) 要求在临界、零场、自由态、单位最近邻三维 Ising 模型上，存在一个固定常数 \(c>0\) 和一个固定指数 \(\Delta_\sigma\in(1/2,1)\)，使
\[
 \Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_{x\in\mathbb Z^3}\sigma_x f(ax)
\]
在 **所有正实网格 \(a\downarrow0\)** 上收敛，不选择子序列。目标是同一个唯一实随机分布场及全部实 Schwartz 混合矩，且该场非 Gaussian，满足包括聚类在内的标量 OS 要求，有光滑分离点相关函数、规范化二点核 \(|x-y|^{-2\Delta_\sigma}\)，并满足所有有限可容许 Möbius 变换，特别是特殊共形变换的协变。任何条件定理、有限图校准、指定尺度族或辅助概率上的估计，都不能单独完成这个原目标。

本会话开始时已经只读盘点 14 个现有 unit，并逐项区分假设、证明和来源；各 unit 地位平等。[第一批摄取记录](../input/frontier-source-audit-2026-10-12.md)和 [MWA 接续报告](continuation-multi-witness-reliability-2026-10-12.md)保留初始固定 main daa9de82 的完整边界。没有假定旧会话有未发表成果。

本批承接 [AGO／AD2 实际发布回执](publication-allocation-cost-and-attachment-density-2026-10-12.json)：研究提交 4f339042、回执提交 27f4e12a；24 件研究文件均已完整 canonical 字节回读，回执也已实际验证。本 unit 在该回执有 1,102 个叶文件。05:19:06 UTC 再次只读核对时，main 为 76ceb465，19,958 项树元数据、18,084 个叶、1,875 个目录哈希全部吻合；相对回执，仅其他 unit 的 11 个叶变化，本 unit 无变化，AGENTS 原字节不变。这是当时的真实读切片，最终提交仍须另作最新父节点核对和非强制条件更新。

## 2. 原初始尾的精确交叉比归约

始终使用原有序双 pair prior
\[
 P_U(a,b,x,y)=\frac{w_aw_bw_xw_yG_{ab}G_{xy}}{V_R^2},
 \qquad w_z=e^{-|z|^2/(2R^2)},\qquad
 V_R=\sum_{u,v}w_uw_vG_{uv}.
\]
所有重复标记均保留。完整原概率 \(P\) 是给这个 prior 附加其原 conditional current／record probability kernel；没有重新配对实际电流，没有把它换成 proper \(Q\)。

设
\[
 A=G_{ab}G_{xy},\quad B=G_{ax}G_{by},\quad C=G_{ay}G_{bx},
 \qquad U_1=B/A,\quad U_2=C/A,\quad \xi=g_4(a,b,x,y)/A .
\]
GKS 和 Lebowitz 给出 \(\max(1,U_1,U_2)\le\xi\le1+U_1+U_2\)。在四标记求和中交换 \(b,x\)，得到
\[
 E_{P_U}[U_1 f(U_1,U_2,\xi)]
 =E_{P_U}[f(U_1^{-1},U_2/U_1,\xi/U_1)]
\]
对非负可测 \(f\) 成立，包括扩展非负和。这个换位只作用于标记求和；若给换位后的标记重新采另一种 current kernel，将是不同论证，本批没有这样做。[ICT (1)–(6)]

令
\[
 H_R(K)=E_{P_U}[\xi1_{\{\xi>K\}}],
 \qquad \Psi_R(u)=P_U(U_1<u).
\]
新证明给出
\[
 \boxed{\quad \Psi_R(1/K)\le H_R(K)\le6\Psi_R(3/K),
                   \qquad K\ge3.\quad}
\]
下界用 \(\xi\ge U_1\) 和交叉比的精确加权换位；上界用
\[
 \xi1_{\{\xi>K\}}\le
 3\bigl(U_1 1_{\{U_1>K/3\}}+U_2 1_{\{U_2>K/3\}}\bigr)
\]
及 \(U_1,U_2\) 的同分布性。因此，在任意明确指定的尺度族上，原 \(\xi\) 一致可积，当且仅当原 \(U_1\) 在零附近的一致小值概率趋零。[ICT (7)–(11)]

对固定 \(\epsilon>0\)，还得到
\[
 D_\epsilon(R):=E_{P_U}U_1^{-\epsilon}
 =E_{P_U}U_1^{1+\epsilon}
 =\frac1{V_R^2}\sum_{a,b,x,y}w_aw_bw_xw_y
   \frac{(G_{ab}G_{xy})^{1+\epsilon}}
        {(G_{ax}G_{by})^\epsilon},
\]
\[
 D_\epsilon(R)\le E_{P_U}\xi^{1+\epsilon}
                \le3^{1+\epsilon}D_\epsilon(R).
\]
这给出了原分母问题的精确位置；尚未证明其在所有实 \(R\) 上一致有界。正向交叉矩在原 prior 中的消去和 Gaussian 积分已有 SUI16／GRC21，本批保留旧归属。[ICT (12)–(15)]

主文还给出一个实际有限 Ising 路径的解析校准：固定正耦合、端点权重和原有序配对 prior 可满足 \(E\xi_n\le2\)，但对每个固定 \(K>1\)，\(E[\xi_n1_{\{\xi_n>K\}}]\to1\)，全部 \(p>1\) 的矩发散。这说明通用有限源正性和有界一阶矩本身不足以推出任意系统族的 UI。该校准改变了图和权重，不是原无限临界三维 Gaussian 实验的反例；没有运行枚举程序。[ICT (16)–(19)]

## 3. 旧 SUI／GRC 已经支付的尺度输入

本批实际完整读取并核对 [SUI 正文](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/initial-gaussian-likelihood-moments-on-positive-density-scales.md)、[其已有复核](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-initial-gaussian-likelihood-moments-on-positive-density-scales.md)、[GRC 正文](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/susceptibility-growth-and-completed-clock-powers.md)和 [其已有复核](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-susceptibility-growth-and-completed-clock-powers.md)。Root 亲自全文读取四件，共 865 LF；两件 canonical 主文的两行出版前缀已精确剥离为原审稿对象的全部字节，五项身份匹配。没有继承其更深祖先文献的阅读或重新增加审票。

GRC 沿同一个 strict-record 规则的 \(E_\eta\)，已证明
\[
 0<\eta<3/2,\qquad 1<s<\frac3{3-\eta}
 \quad\Longrightarrow\quad
 \sup_{R\in E_\eta}E_{P_U}\xi^s<\infty .
\]
上对数密度下界为 \((3/2-\eta)/(3-\eta)\)；当 \(\eta<4/3\) 时，下对数密度下界为 \((4/3-\eta)/(3-\eta)\)。SUI 的原 \(\eta<1\) 范围和 GRC 的扩大范围分开归属。GRC 已修复 \(\eta\ge1\) 所需的 on-site 下界，其原协方差下包络不适用于任意删图或条件孔洞。

这里的矩定理本来就已支付，不能继续列作“尚无初始高矩”。但其对象仅是这一精确尺度族和固定的严格内部指数，不是所有实尺度，不是临界端点，也不保证与任意预设亏损塌缩序列或另一好尺度族相交。[ICT (20)–(21)]

## 4. 新衔接：真实 attachment 密度的范数和初始尾

使用 [AD2](../work/attachment-density-second-moment-and-certificate-cost.md) 的原实际密度
\[
 j_F=\sum_k h_k^+\mathfrak a_k\mathfrak t_kF_k,\qquad
 Y_f=\sum_k h_k^+\mathfrak a_k^2\mathfrak t_k f(z_k),
 \qquad \kappa_f=E_PY_f .
\]
保留 \(h^+\) 的原支持、\(k<\nu\)、真实 heavy 第二答混合、唯一一次原 allocation 因子、实际命中分数和原有限 cap。假设仍为 \(0\le F_k\le1\)、\(F_k^2\le f(z_k)\)、实际 \(\kappa_f<\infty\)。\(j_F\) 可依赖完整原电流和记录，但在后来物理着色前定义。

AD2 已有的逐样本 Cauchy 不等式是
\[
 j_F^2\le Z_{0,R}Y_f,\qquad 0\le Z_{0,R}\le\xi .
\]
本批在同一个原 \(P\) 上由此得到
\[
 \boxed{\quad
 \|j_F\|_{L^{q_s}(P)}
 \le\|\xi\|_{L^s(P)}^{1/2}\sqrt{\kappa_f},
 \qquad q_s=\frac{2s}{s+1}>1 .
 \quad}
\]
并且
\[
 \boxed{\quad
 E_P[j_F1_{\{\xi>B\}}]
 \le\sqrt{\kappa_f H_R(B)}
 \le\sqrt{6\kappa_f\Psi_R(3/B)},\qquad B\ge3 .
 \quad}
\]
其中 \(P_U\to P\) 只用原条件核总质量为一；不要求 \(j_F,\xi,Y_f\) 独立，也没有转到 \(c_RQ\)。若采用原根命中支撑，可在相同样本的 Cauchy 中保留该事件，但它仍是关于原目标立方体 \(Q_L(x)\cup Q_L(y)\) 的原完成事件。[ICT (22)–(29)]

因此取固定 \(\eta=5/4,\ s=3/2\)，沿 GRC 已支付的下对数密度至少 \(1/21\) 的 \(E_{5/4}\)，
\[
 \|j_F\|_{6/5}\le C\sqrt{\kappa_f},\qquad
 E_P[j_F1_{\{\xi>B\}}]\le C\sqrt{\kappa_f}\,B^{-1/4}.
\]
上界不再显式含 \(\Lambda\)，但每个对象仍按原有限 cap 构造；没有由此构造 \(\Lambda=\infty\) 的过程。若 \(\kappa_f\) 随尺度增长，也不能从显示的尾界宣称实际 \(j_F\) 的一致可积性。正规化选择只有在实际质量 \(\mathfrak m_F=E_Pj_F>0\) 时定义，所有正规化上界再除以该质量；质量零时 \(j_F=0\) 几乎处处，不创造新的正规化法。[ICT (30)–(34)]

[AGO](../work/physical-allocation-cost-and-gaussian-occupation.md) 的成本保持原样：Gaussian 包络给 \(K_R=2\Delta c_R\lambda_R\le36\lambda_R\)；固定原点宏观球带 \(e^{r^2/2}K_R\)；有限确定区域带相应 \(\sum F_R^2/V_R\) 成本。它不是无权全空间的统一有限成本。此处的新范数估计确实支付了一部分 density 接口，同时也明确暴露了其余代价。

## 5. 接入已有 MCE 证书时保留的费用

在同一原完成法上，旧 MCE 的 \(X_R=C_N/V_R\)、物理条件方差 \(Y_R\) 及 \(d_R=E_PX_R\) 已有固定阶矩和指数矩。Root 在前一批亲自完整读取 MCE 正文 307 LF 与已有完整复核 231 LF，其旧通用密度插值和原概率合同保持归属。

令 \(\alpha_s=(s-1)/(2s)\)。将本批的实际 \(j_F\) 范数代入那些既有矩界，在 \(0<d_R\le1\) 时得到各自明确常数下
\[
 E_P[j_FX_R^2],\ E_P[j_FX_RY_R]
 \ \le C_s\|\xi\|_s^{1/2}\sqrt{\kappa_f}\,
 d_R^{\alpha_s}[\log(e/d_R)]^{2-\alpha_s}.
\]
这里两项常数来自其各自的 MCE 固定阶矩，不能偷偷共用不同矩的常数。\(d_R=0\) 和 \(d_R>1\) 分支分别按零量与旧全局矩处理。[ICT (35)–(37)]

充分的实际成本平衡是
\[
 \kappa_f d_R^{2\alpha_s}[\log(e/d_R)]^{4-2\alpha_s}\longrightarrow0
\]
在同一个准许尺度族上成立。旧 MPC 已有的全实 \(d_R\lesssim R^{-1/3}\) 可以代入整个小 \(d\) 单调函数，不改变原归属。例如 \(s=3/2\) 时，一个充分条件为
\[
 \kappa_f=o\!\left(R^{1/9}/(\log R)^{11/3}\right).
\]
**这个实际成本条件尚未证明。** 不能把只有 \(O(\lambda_R)\) 的 Gaussian 上界直接读成所需衰减。CMS 中 raw square 是物理条件矩的下证书；上界下证书不能上界整个 native prediction surplus。[ICT (38)–(40)]

MGC／P61 的大池响应 \(\mathcal J_R\) 含另一随机池质量分母。其固定 \(q>2\) 响应尾输入与这里 \(q_s<2\) 的实际密度范数不同；本批没有据此支付大池响应尾或正 \(\mathcal J_R\)。已经存在的 IRM 指定有界保留族有其旧固定密度预算，仍按原范围保留。

## 6. 成本探索的明确未闭合量

[联合命中成本检查点](../work/joint-hit-cost-checkpoint-2026-10-12.md)与 [其来源回执](../input/joint-hit-cost-checkpoint-2026-10-12.json)是独立记录的作者探索，新增独审票为零，不作为 ICT 的证明前提。它先在原 \(P\) 中积分真实 heavy 完成，保留
\[
 \theta_{k,B}=
 \frac{E_P[\mathfrak t_k B_k\mid\text{原 prefix, heavy}]}{\varpi_k}
\]
再转写允许的可预测前缀。真正未付的量是
\[
 E_P\sum_{k<\nu} L_k\,1_{\mathscr I_+}
 p_{\eta,k}q_{{\rm op},k}m_k^2\rho_k\omega_k\theta_{k,B}u_k .
\]
原支持只给 \(\theta_{k,B}\le\min(\theta_{k,1},H_k^\eta/\varpi_k)\)。没有已证不等式把单独的 occupation 上界和单独的全局命中概率相乘，也不能把这个原条件函数替换成 proper \(Q\) 完整未来的命中事件。

有限查询指标 \(\kappa_J\le c_RJ\)、相应 \(\sqrt{c_RJ M_L}\) attachment 上界保留为已有前缀／Cauchy 接口的直接推论；取 \(J\) 与 \(\lambda_R\) 同阶仍要支付原 \(\lambda_RM_L\) 平衡。目标相对窗退回 POS／AEV 已有范围，不计新缺口突破。Root 已完整读取 147 LF 检查点和 56 LF 完整回执，但不继承探索者额外原文阅读。

[Likelihood 损失与分配熵检查点](../work/likelihood-loss-allocation-entropy-checkpoint-2026-10-12.md)及 [其完整回执](../input/likelihood-loss-allocation-entropy-checkpoint-2026-10-12.json)进一步尝试用信息耗散支付上述价格。它保留原 \(P\) 的 heavy 混合后，定位了含 \(\epsilon_k\log(1/\epsilon_k)\) 或 \(\epsilon_k^{1-\alpha}\) 的真实可预测联合项；没有得到优于既有 Gaussian \(K_R\) 插值的衰减。有限查询域的损失拆分恒等式给出的是原损失质量分割的 Shannon 熵，因此只得到 \(c_R\log(N+1)\) 或 \(c_RN^\alpha\)，不是总损失质量的统一上界。

该检查点的 near-balanced Bernoulli 解析校准比较了二次 KL 成本与上述非线性价格，说明所列 scalar 合同没有提供统一逐点线性支付；它没有把这个代数参数选择宣称为实际 Ising prefix、反例或平均估计不可能性。Root 已全文读取 168 LF 检查点和 46 LF 完整回执；两份成本检查点均为零新增独审票的未闭合探索，不扩大 ICT 的采用范围。

## 7. 同行新成果：按实际读域保留来源和限制

本批封存 [3.3.10 第十五批只读摄取](../input/peer3310-batch15-intake-2026-10-12.md)。专门摄取者实际完整读取 MH／GG／CS 三篇正文、三份既有完整复核及该批报告，共 4,612 LF，并另读原问题 18 LF；保留其旧 HV／LY 读域。这不是新独审投票。Root 全文读取摄取稿 277 LF、来源账 1,057 LF、回执 311 LF，重新核对 21 件绑定对象及 12 个固定 canonical 叶；这不等于 Root 本人读过 MH／GG／CS 的全部正文。

| 来源 | 实际采用的摄取结论 | 未付范围 |
|---|---|---|
| MH | 原单 pair 全 parity 历史加独立原 FK 外边实验的正预算 \(Q_K^{\rm out}\le2V\)，主正预算不需要 M0 | 与本 unit 原双 pair current 实验的比较、宏观条件质量正下界仍缺；M0 的向下删图界不能直接用于 wired 已开前缀 |
| GG | 在 sampled M0／MMS 下控制实际无序 pair 的 Gram 差；反向检测还需同一纯幂和逐点幂界 | 有限六个 SCT 窗不等于全分离窗；元素正差不是 Loewner 正性，stress 范数和谱稳定率未付 |
| CS | 有限逐 label 立方标量 local record 分类与原正 frame 截断接口 | 共同非零应力规范化、Ward／trace 条件、所需范数增长上界 \(\kappa<2\Delta\) 和最终距离趋零未证 |

摄取明确保留原测度、归一化和实际读域；没有把有限解析例子当作原临界模型反例，也没有运行同行程序。若主文含当前状态前缀，摄取者未另取其旧 raw 文本验证全字节差分的地方，来源账如实保留边界。

在 76ceb465 固定切片，Root 另全文读取 3.3.2 的 batch103 报告 85 LF，仅按报告记录其有界局部 \(R^{-2}\) 耦合扰动下的双向 \(\chi^2\)／熵／TV 连续性结果；没有新读其 LHC 正文、review 或检查程序，不将其作为本批证明前提。Root 同时读取 plain 3.3.1 当前归档的 P61 新附录 LF1191–1359：报告主动记录了与 MGC 的实质重合，并保留既定 IRM 有界保留族旧 \(K\) 已付、一般未截断费用成本与正响应未付的范围。该附录读取不等于对其中所有嵌入作者／审稿对象或更深来源的独立全文复核。

### 7.1 后置原池矩来源检查

[后置来源检查](../work/postfreeze-original-pool-moment-source-check-2026-10-12.md)与[完整来源账](../input/postfreeze-original-pool-moment-source-ledger-2026-10-12.md)独立保存 ICT 作者冻结之后的实际摄取。摄取者在固定 76ceb465 亲自完整读取 PPD／MGC／GM／FRA 八件 main／review，共 1,609 LF，另对其早已全文读过的 GRC 仅重读 LF40–121。Root 全文接收这份 144 LF 检查、82 LF 来源账和 183 LF freeze，核对全部八个 canonical 叶及冻结身份；不由此继承八件原文的全文阅读。

这次摄取准确保留了已付的原概率二阶池预算。原单根两命中恒等式先按原 prior 积分得到 \(E_PW_K^2\le2\lambda_R^2\)，再经真正的 \(\mathscr H_{\rm par}\) 条件 padding 得 \(E_PW_E^2\le2\lambda_R^2/p^2\)。它们是 GM／PPD 旧成果。条件 \(C_N/V_R\) 推往高阶时仍有
\[
 E_P(W_E/\lambda_R)^r
 \le p^{-r}(V_R/\lambda_R^2)^{r/2}E_P(C_N/V_R)^{r/2}.
\]
FRA 的高矩使用 FK 质量偏置律和 \(\sqrt{V_R}\) 归一化，GRC 的高根矩使用 proper 四源 \(Q\)；均不能直接重命名为原双 prior、sourced-plus-vacuum 完整正支持上的同归一化高池矩。

对 MGC 的普通三因子 Hölder 响应尾路线，本批 \(q_s<2\) 需要一个实际原池矩阶 \(r>q_s'=2s/(s-1)\) 以及真实成本控制；仅有等号端点处有界矩也不自动给尾的一致可积性。\(s=3/2\) 时所需阶严格大于 6。该来源诊断仅限所读八件合同，不声称全库不存在更强结果，更不声称该估计不可证明。它未产生新独审票，没有回填 ICT 原账的 MGC-report-only 历史，也没有把后置结论充作 ICT 原冻结前的证明输入。


## 8. 冻结身份、实际接收和发布边界

ICT 作者为 Root 与 /root/explore_activation。作者于 05:13:05 UTC 冻结 427 LF 主文、203 LF 完整来源账及冻结记录；原文保留“尚待独审”的当时状态。来源账绑定 37 件对象，作者新增远端完整阅读为 14 件、3,092 LF；它不表示 Root 继承了这些全部原文阅读。Root 另外完整读取主文、来源账、冻结记录，重新计算三件及五件辅助元数据的 bytes／LF／CR／Git blob／SHA256，全部一致。作者自读、Root 接收和既有 AGO／AD2／SUI／GRC 复核都不增加 ICT 独立票。

非作者审者 /root/frontier_review 先于 05:18:25 UTC 封存旧源准备，再开始读取 ICT 冻结稿；其来源准备的三篇正文与三份既有复核共 1,320 LF。Root 亲自全文读取该准备的 86 LF 说明、343 LF 完整账和 139 LF 回执。最终审查、接收时间与确切对象身份在本批 [采用和来源账](../input/continuation-initial-tails-and-attachment-transfer-2026-10-12.json)另行记录，不回填旧历史，不把一项持续审查拆成多票。

本批只计划写入既有 Ising 3.3.4 前缀：保留冻结原文与既有历史、增加本批报告和来源记录、在 ENTRY 前置新的当前入口。其他 unit 和共享文件保持远端父节点原样。只使用 GitHub connector；发布采用新父树、确切文件清单及 expected-parent 非强制 ref 更新，并在成功后逐文件完整 canonical 回读和校验五项身份。实际提交与验证结果由随后形成的出版回执记录；本报告不预记未来成功。

所有本批证明均为解析推导。Root 和三名协作者没有执行数学程序、数值实验、模拟、枚举、CAS／形式检查或收到的 helper；自写程序仅处理文本、JSON、路径、哈希和 Git 树元数据。显示截断的已恢复范围、作者阶段文本错误及其他工具事件在各自原来源账及本批采用账中保留，未恢复的正文不得计作全文读取。

## 9. 接续后的原始缺口

本批新增的是原初始尾的精确测试量，以及沿旧已证尺度族可用的实际密度范数和证书费用。继续研究仍需支付原 \(\Psi_R\) 的全实尺度小值尾、真实 \(\kappa_f\) 与位置覆盖／逃逸、原物理响应的正值和 native 比较等接口。已有指定尺度上的 \(\xi\) 高矩、有限 cap 下 AD2 二阶成本、AGO Gaussian occupation 和 IRM 指定有界族的密度预算不再列作全然未知。

原始固定纯幂 \(c,\Delta_\sigma\)、唯一全实网格随机分布场及全部实 Schwartz 混合矩、同一场的非 Gaussian 性、完整标量 OS／聚类、光滑归一化分离层级和完整 Möbius／SCT 协变，仍须对原模型完成。当前推导没有证明它们，也没有反驳原命题。
