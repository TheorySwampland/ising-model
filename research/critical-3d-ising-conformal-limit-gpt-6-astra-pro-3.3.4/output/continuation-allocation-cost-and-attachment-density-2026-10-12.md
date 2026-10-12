# Ising 3.3.4：原分配成本、命中支撑与 attachment 密度二阶成本

2026-10-12 UTC。Unit 仍为 **Ising 3.3.4**。本批在同一原概率下支付 Gaussian 查询位置加权的分配成本，并据实际命中支撑得到局部 attachment 上界；接着把保留命中分数的真实完成密度接到已审的 raw-current 矩估计。**原始三维临界非高斯共形标度极限问题仍 OPEN。**

[AGO 完整非作者审查](../work/review-physical-allocation-cost-and-gaussian-occupation.md)与 [AD2 完整非作者审查](../work/review-attachment-density-second-moment-and-certificate-cost.md)均已冻结并由作者实际完整接收：各一份 stated-scope **PASS**，各自必改 0、可选 0、稿件阻塞 0、作者修补 0。两票各覆盖各自全文，不给任何祖先或后续新稿加票。

完整成果分别为 [AGO 主文](../work/physical-allocation-cost-and-gaussian-occupation.md)、[AGO 来源账](../input/physical-allocation-cost-and-gaussian-occupation-source-ledger.md)，以及 [AD2 主文](../work/attachment-density-second-moment-and-certificate-cost.md)、[AD2 来源账](../input/attachment-density-second-moment-and-certificate-cost-source-ledger.md)。本报告记录准确采用与剩余费用；各自冻结时的 pending 状态保留历史语义。

## 1. 接续位置与原始目标

本轮从只读 main daa9de820bce9fc90b2a2e055a5bd7ec77c19199 开始，原 1066 个本 unit 旧叶完全不变；各平等 unit 的当前状态和具体读域已存 [MWA 接续报告](continuation-multi-witness-reliability-2026-10-12.md)。随后 MWA 研究提交 **070dcdf05c3784093e896738009e50a0c6670f56** 已实际发布，12 件完整原文共 **327238 B / 6041 LF** 全部回读核同；回执提交 **7ba29d5ef91d706ed84c3a845880e4b312dd9a67** 已于 **04:47:39 UTC** 完整验证。本 unit 变为 **1078 leaves**，子树 **bc56f77db01be44f5e700bad8918e2f0fbe1a62f**。[MWA 实际发布回执](publication-multi-witness-reliability-2026-10-12.json)

本次仍只在既有本 unit 目录新增文件并更新当前 ENTRY。真正提交以重新读取的 main 为父，其他 unit 的最新变化完整保留；不把上述已验证旧树当成允许覆盖并行改动的依据。

发布准备阶段只读 main 又核到 **40fb5e264b34821eef1c6ff3fc630fa392466b93**；相对上述已验证回执，本 unit 的 1078 leaves 和子树完全相同，另有 peer333 的 171 处 leaf 差异。root 完整读取其 [后到 MGC 报告](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/output/continuation-pool-response-mass-gate-2026-10-12.md) 124 LF，当前 ENTRY 只读 1–20 LF，未因此宣称读过 MGC 主文或完整审稿。该报告已明确支付 bounded 原密度下的大池响应尾与 fixed-q 密度的 mixed-pool 成本；真实正响应和 native comparison 仍欠缺。它与 AD2 的实际命中密度范数是不同接口，不能把通用 MCE/Hölder 成本再署为新定理，也不能用本批 q≤2 自动替代其响应尾所需的 q>2 条件。peer3310 的 batch15 全文摄取在另一只读任务继续，尚不计本批 root 的直接正文阅读。

[原题](../input/problem.md)要求临界自由零场最近邻 \(\mathbb Z^3\) Ising 存在一个固定 \(c>0\)、\(\Delta_\sigma\in(1/2,1)\)，沿所有正实 \(a\downarrow0\) 得到唯一的实 \(\mathcal S'\) 非高斯场及全部实 Schwartz 混合矩，满足标量 OS（含 clustering）、分离光滑核、规范化二点函数和完整有限可容许 Möbius/SCT 协变。下文离散费用界没有完成这个合取。

## 2. 原概率与确切分配成本

保持原 Gaussian 权、原方差和有序 pair prior：
\[
 w_R(z)=e^{-|z|_2^2/(2R^2)},\quad
 X_R=\sum_z w_R(z)\sigma_z,\quad
 V_R=E X_R^2,\quad
 \lambda_R=\sum_z w_R(z)G_0(0,z),
 \qquad \pi_R(a,b)=\frac{w_aw_bG_0(a,b)}{V_R}.
\]
原 \(P\) 先抽生成 pair，再抽源为 \((a\triangle b,\varnothing)\) 的完整整数 currents，独立目标 pair 也取原 \(\pi_R\)，保留原记录、实际第二残源及普通完成。所有实 \(R\ge1\) 均按这个原概率解释。

在 supported actual heavy 分支，设
\[
 \mathfrak a_k=\frac{m_k\omega_k}{\varpi_k},\qquad
 \widehat\rho_k=\frac{(1-r_k)\omega_k}{\varpi_k}\le1,\qquad
 h_k^+=\mathbf1_{\mathscr I_+}h_k,\qquad
 \sum_kh_k^+\le Z_{0,R}=\mathbf1_{\mathcal A}\min(\xi,\Lambda).
\]
这里 \(\widehat\rho\) 是既有 allocation 比例，**不同于 MWA 的连接可靠性 \(\rho\)**。成本 \(\mathfrak a\) 可无界。每一个零分母分支先按原规定置零，再计算商。

实际 heavy decrement 与成本相乘，正好消去一个 \(1-r_k\)：
\[
 h_k^+\mathfrak a_k
 =\mathbf1_{\mathscr I_+}\mathbf1_{\{\eta_{1,k}=\eta_k\}}
 L_kq_{1-\eta_k}m_k\widehat\rho_k.
\]
这给出有用的可预测上界，但它本身不允许把整个原完成法改成 proper \(Q\)。

## 3. 支付 Gaussian 权下的原成本

AGO 先把 \(\min(n,\mathfrak a_k f(z_k))\) 送入 AEV 的精确粗投影，再用非负单调收敛恢复无界成本。需要保留的原密度已先在正确的第一流因子上平均；任意完成样本上的额外 \([0,1]\) 限制先由正性删去，不能固定在随后换测度的前缀里。

然后才积分原 heavy 答案，保留真实概率 \(p_{\eta_k}\)，并只对 \(k<\nu\) 使用 LC-v2 的 \(L_k\le\mathcal R_k\)：
\[
 E_P\sum_{k<\nu}h_k^+\mathfrak a_k f(z_k)
 \le c_R E_{Q_R}\sum_{k<\nu}f(z_k),\qquad
 c_R=\frac{E X_R^4}{V_R^2}=3-2\delta_R.
\]
右侧 \(Q_R\) 是 LC/OQ 精确的四源 proper law。这个转移仅用于可预测 majorant，没有把隐藏命中事件、完整 \(P\) 未来或末端 root 分量改成 \(Q_R\) 的对象。

用 OQ 的原 query-origin 预算，得到
\[
 \boxed{\quad
 \mathcal X(b\,\mathfrak a\,w_R(z)),\quad
 E_P\Omega_R(w_R),\quad
 E_P\sum_{k<\nu}h_k^+\mathfrak a_k w_R(z_k)
 \ \le K_R:=2\Delta c_R\lambda_R\le36\lambda_R ,
 \quad}
\]
其中 \(\Delta=6\)，\(\mathcal X=\mathcal C,\mathcal K,\mathcal E\) **每一项分别**成立，\(b\) 为原可预测 \([0,1]\) 限制。原 CCL \(\Omega_R\) 仍指其真实历史占用，可保留原允许的 eligibility。这里没有 \(\Lambda\)、\(H\)、IPH 或塌缩前提，也没有为三个费用之和共用一个常数的声称。

对任意确定性 \(f\ge0\)，对应成本至多
\[
 K(f)=\frac{6\Delta}{V_R}\sum_z f(z)F_R(z)^2,\qquad
 F_R(z)=E(X_R\sigma_z).
\]
无限和允许为无穷。单点成本至多 \(48\Delta\delta_R\)，但不能把无穷多个单点界相加后声称全空间有限。关于 target 的版本保留 proper \(Q_R\) 的真实 target marginal，也没有换成原 \(\pi_R\)。

以上新组合依赖 CCL 的 allocation、AEV 的原投影与修正后 \(h^+\)、LC-v2 的 alive-prefix 限制及 peer333 OQ 的实际 proper-\(Q\) 占用。固定源 switching 与原构造归这些来源；本批不重新署名这些既有原理。

## 4. 实际命中支撑支付整个低成本 attachment

令 \(K=K_a\cup K_b\) 为原完整 current 联合支持里的物理根分量，设
\[
 \mathsf H_L=\{K\cap B_L\ne\varnothing\},\qquad
 M_L=E_P[Z_{0,R}\mathbf1_{\mathsf H_L}]
 \le\Lambda b_R(L).
\]
AGO 直接检查所有实际 post-source 顶点：旧源沿 queried odd genealogy 连回原根；当当前第一答案为奇时，恢复其实际正奇边接回新端点。辅助命中测试 \(\mathfrak t_k\) 又要求在**同一个原剩余第一流**中从 post-source 到 \(B_L\) 的有限路径，所以
\[
 \mathfrak t_k\le\mathbf1_{\mathsf H_L}.
\]
辅助 partner current 只定义这个测试，未替代物理第二流。该证明不需借用更强的旧源分量奇偶定理。

原 attachment 精确恢复为
\[
 \mathcal C(F)=E_P\sum_{k<\nu}h_k^+\mathfrak a_k\mathfrak t_kF_k.
\]
故对任意完成样本上的 \(0\le F_k\le1\)，
\[
 \mathcal C(F\mathbf1_{\{\mathfrak a\le H\}})\le H M_L.
\]
这覆盖整个低成本 attachment，不需短见证、split、可见性或 cell eligibility。

更直接地，在“原样本＋query index”的有限测度
\(d\vartheta_R=h_k^+\mathfrak t_k\,dP\) 下，
\[
 \vartheta_R(1)\le M_L,\qquad
 \int\mathfrak a^2w_R\,d\vartheta_R
 =\mathcal C(\mathfrak a w_R)\le K_R.
\]
同一有限测度内的 Cauchy–Schwarz 因而给出
\[
 \boxed{\quad
 \mathcal C(F)\le
 \min\{J_{0,R}^{\mathrm{FJA}},\sqrt{K_Re^{s^2/2}M_L}\},
 \qquad 0\le F_k\le\mathbf1_{\{|z_k|_2\le sR\}} .
 \quad}
\]
常数 \(1\) 来自直接平方估计。逐个优化“低＋高”两项只能给常数 \(2\)，不能把两种论证混同。

还有全空间有权 score \(\mathcal C(\sqrt{w_R})\le\sqrt{K_RM_L}\)，以及有限确定性 \(D\) 上的 \(\mathcal C(F)\le\sqrt{K_D M_L}\)。这些 bounded-score 界由 \(\mathcal E\le\mathcal C\) 传给 \(\mathcal E\)；\(\mathcal K\) 仅在最终有界分数上加一次既有 \(t^{-2}\ell_R\)，不对无界输入 \(\mathfrak a w_R\) 使用 ordinary comparison。

AGO 的另一条有限 \(U(x,y)\) 结论在原 full-exterior 条件命中概率至少 \(p>0\) 的 eligibility 上给
\[
 \mathcal C_{\rm eligible}(\mathfrak a\le H)\le HM_U/p,\qquad
 \mathcal C_{\rm eligible}(F)
 \le2\sqrt{K_Re^{s^2/2}M_U/p}.
\]
每个 index 各自用塔式性质，不要求这些 exterior 信息域构成 filtration。对 \(U=B_L\)，前面的全支撑、常数 \(1\) 的界已经更强。

## 5. 从 index 测度转到实际完成密度的二阶成本

AD2 研究的是真实 pre-color 完成密度
\[
 j_F=\sum_{k<\nu}h_k^+\mathfrak a_k\mathfrak t_kF_k,\qquad
 \mathfrak m_F=E_Pj_F=\mathcal C(F)\le3.
\]
\(F\) 可依赖全部原 marks、currents 和完成记录，但不依赖随后添加的物理颜色、augmentation 或 Gaussian noise。它保留 \(\mathfrak t\)，所以没有被重命名为删掉命中分数的 raw \(\Omega_R\)。

若 \(F_k^2\le f(z_k)\)，令
\[
 Y_f=\sum_{k<\nu}h_k^+\mathfrak a_k^2\mathfrak t_k f(z_k),
 \qquad \kappa_f=E_PY_f=\mathcal C(\mathfrak a f).
\]
在每个原样本上先对有限 query 和应用 Cauchy–Schwarz，再取非负极限：
\[
 j_F^2\le
 \left(\sum_{k<\nu}h_k^+\mathfrak t_k\right)Y_f
 \le Z_{0,R}Y_f.
\]
因此
\[
 \boxed{\quad E_P(j_F^2/Z_{0,R})\le\kappa_f,\qquad
 \|j_F\|_{L^2(P)}^2\le\Lambda\kappa_f.\quad}
\]
\(Z_0=0\) 时所有相关项为零，商按 \(0/0=0\) 定义。没有不同 query 之间的独立性或寿命矩假设，所有交叉项已经在逐样本有限和里处理。

| 分数范围 | 有效的二阶成本 |
|---|---|
| \(F_k\le\sqrt{w_R(z_k)}\) | \(\|j_F\|_2^2\le\Lambda K_R\) |
| \(F_k\le\mathbf1_{\{\lVert z_k\rVert_2\le sR\}}\) | \(\|j_F\|_2^2\le e^{s^2/2}\Lambda K_R\) |
| \(F_k\le\mathbf1_{\{z_k\in D\}}\)，\(D\) 有限确定 | \(\|j_F\|_2^2\le\Lambda K_D\) |

原概率上的初始扇区 \(E\subset\{Z_0\le B\}\) 给
\(\|\mathbf1_Ej_F\|_2^2\le B\kappa_f\)；这是限制密度，没有免费条件化并除去事件概率。对 \(1\le q\le2\)，
\[
 \|j_F\|_q\le
 \mathfrak m_F^{2/q-1}(\Lambda\kappa_f)^{1-1/q}.
\]
只有 \(\mathfrak m_F>0\) 才可再除以该真实质量。零质量单独按零积分处理。

## 6. 接入 MCE：概率相同，成本保留

peer333 [MCE 主文](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/current-certificate-exponential-tail-and-density-cost.md)及 [完整审稿](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-current-certificate-exponential-tail-and-density-cost.md)中的生成 prior、\((a\triangle b,\varnothing)\) 全整数 currents、独立目标 prior 及普通完成，逐项同上述原 \(P\)。后加物理核 \(K_G(N)\) 不改变 pre-color 边缘和 \(j_F\) 的范数。

写 \(X_N=C_N/V_R\)、\(d_R=E_PX_N\)，其中 \(C_N\) 是完整原支持分量 Gaussian 质量平方之和；令 \(Y_N\) 为 MCE 的归一化条件物理方差。取 \(q=2\)，其已审矩定理与上述**已给出成本**的原密度给
\[
 \boxed{\begin{aligned}
 E_P[j_FX_N^2]
 &\le\sqrt{A_4\Lambda\kappa_fd_R}\,[\log(e/d_R)]^{3/2},\\
 E_P[j_FX_NY_N]
 &\le\sqrt{D_2\Lambda\kappa_fd_R}\,[\log(e/d_R)]^{3/2},
 \end{aligned}\qquad 0<d_R\le1.}
\]
显式 \(A_p,D_r\)、固定 \(1<q\le2\) 形式及 \(d_R=0\)、\(d_R>1\) 分支在 AD2 原文保留。MCE 的全部矩、指数尾和原 \(d_R\) 速率归原作者，本批的新衔接是这个具体 attachment 完成密度的范数。

充分趋零条件仍为
\[
 \Lambda K(f)d_R[\log(e/d_R)]^3\to0.
\]
若采用 MCE/MPC 的全实数 \(d_R\le CR^{-1/3}\)，一个较强充分条件是
\(\Lambda K(f)=o(R^{1/3}/(\log R)^3)\)。**这些平衡没有对实际 Gaussian 成本 \(K_R\) 证明。** 不能单独上界对数，也不能把固定 \(q\) 的常数视为随 \(q\downarrow1\) 一致。

原 raw square 是实际被选 \(U^2\) 的下证书；控制该下证书的上界，仍不能上界整个被选 \(U^2\) 或 native prediction surplus。要应用混合式支付具体物理余项，还须另证该余项在同一原法则下被 \(C_NA_N/V_R^2\) 支配。

## 7. 仍未支付什么

AGO 的局部费用趋零要求实际
\(\lambda_Re^{s_R^2/2}M_L\to0\)，或其更强的
\(\lambda_Re^{s_R^2/2}\Lambda b_R(L)\to0\)。单独 \(\delta_R\to0\) 不给这个平衡，也未支付 query origin 逃出所选球的全空间尾。

AD2 的初始高质量尾只有
\[
 E_P[j_F\mathbf1_{\{Z_0>B\}}]
 \le\sqrt{\kappa_f M_{L,>B}},\qquad
 M_{L,>B}=E_P[Z_0\mathbf1_{\mathsf H_L}\mathbf1_{\{Z_0>B\}}].
\]
仅凭 \(E\xi\le3\) 与加权二阶式不能抹去它。主文的 \(Z_n=j_n=n\mathbf1_{E_n}\)、\(P(E_n)=1/n\) 校准只反驳这种一般概率推断，不是一个 Ising 反例。仓库另有指定尺度上的初始高矩结果；它们若被接入，必须继续保留各自原 prior、尺度集和交集要求，本批没有据此宣称全尺度一致尾。

MWA 的低可靠性联合余项、一般受保护核心的原费用覆盖、完整无权源费用、同一正质量 family 上的宏观响应，以及原幂归一化、全 mesh 唯一场和完整共形合取，继续保持各自未付状态。

## 8. 完整审查、作者接收与发表边界

AGO 的数学形成归 /root/explore_occupation 与 root，先前只有细胞 eligibility 的作者发展稿保留原字节。/root/explore_activation 在 AGO 完成冻结后才接到稿件，未参与这条新成本／支撑／有限测度证明的形成。其完整审查于 **04:36:11 UTC** 冻结：一份 AGO 新非作者票，必改 0、可选 0、阻塞 0。完整审稿 213 LF，完整来源账 817 LF，freeze 132 LF；其九对新直接来源共 3844 LF，另有本人此前完整读取的 AEV 445 LF，均不被代计为 root 的阅读。

AD2 的数学形成同归 /root/explore_occupation 与 root，作者冻结时刻为 **04:34:50 UTC**。/root/frontier_review 于冻结后 **04:37:18 UTC** 开始整稿审查，最终于 **04:51:29 UTC** 冻结一份 AD2 完整非作者 PASS，必改 0、可选 0、阻塞 0、作者修补 0。完整审稿 272 LF、完整来源账 1090 LF、freeze 190 LF；其八件新直接正文／审查 1973 LF 加本人此前完整读过的 AEV 两件 445 LF，共 2418 LF，均只归其本人。AGO 的分析判定在 **04:29:42 UTC**，正式审稿冻结在 **04:36:11 UTC**，两者不可混成一个时点；AD2 形成时尚未收到 AGO 最终审稿的旧文字保留。

原作者现已实际全文接收 [AGO 213＋817＋132 LF 的最终审查包](../input/allocation-cost-and-density/ago/author-acceptance.json)，读取阶段 **04:49:14–04:51:18 UTC**，接收记录 183 LF 于 **04:52:31 UTC** 组装；其 [AD2 272＋1090＋190 LF 的最终审查包接收](../input/allocation-cost-and-density/ad2/author-acceptance.json)在 **04:56:00–04:56:45 UTC** 完成，417 LF 记录于 **04:57:48 UTC** 组装，并在 **04:58:10 UTC** 前完整自读。两份作者接收都保持候选冻结字节不变，均增加零票。

root 完整读取 AGO 主文 457 LF、来源账 159 LF，以及上述三件审查；完整读取 AD2 主文 201 LF、来源账 103 LF、作者 freeze 88 LF，并为概率衔接直接全文读取 MCE 主文 307 LF 和完整审查 231 LF，逐一重算身份并与固定远端 source leaf 核同。root 的形成、来源读取与采用不增加独立票。更深原论文、CFK/MPC 等祖先只按所声明的直接合同接入，没有继承其他人的原文亲读。

root 另已完整读取 AD2 最终审稿 272 LF、来源账 1090 LF、freeze 190 LF 和两份作者接收记录 183／417 LF，并独立重算相应 bytes、LF、CR、Git blob、SHA256。AGO 作者初稿、AGO 审者措辞前稿、AD2 审者 locator 前稿及其未冻结来源账只作完整身份与保存核对，未虚报 root 对历史全文的语义阅读。AD2 审者的五处来源行定位、Markdown 和原积分措辞澄清属于同一未冻结审查的自修，保留两件旧文；没有改动作者稿，没有第二张票。确切冻结对象、重定位映射、root 读域及未读域见 [本批采用账](../input/continuation-allocation-cost-and-attachment-density-2026-10-12.json)。

本批保留 AGO 初稿、未冻结审稿一处 7-byte 纯措辞澄清前文本及所有 source/status 时间线；它们不代表作者必改或额外投票。作者、审者和 root 各自的显示补读、metadata 故障及恢复按实际原记录保存。程序仅作自写文本、JSON、路径、字节与树 metadata；Python 经 uv，数学程序、模拟、枚举、形式化检查、收到 helper 执行、Git CLI 和其他 unit 写入均为零。

所有新路径及 ENTRY 的确切范围、非强制 expected-parent 更新与完整原文回读结果，将由实际发布回执记录；本报告不预填尚未发生的成功。
