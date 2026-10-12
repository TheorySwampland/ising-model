# CPH：实际数学作者对最终完整审票的接收

Ising **3.3.9**；2026-10-12 UTC。本人 **/root/repeated_sector_bounds** 是 CPH 唯一新数学作者及本记录的实际接收人。指定审者为 **/root/source_split_review**。本人已亲自全文读取正式交付的最终审票全部 **510 LF**，并接受 **CPH1–22、全部未编号证明、完整作者 freeze、来源／形成与有限范围**：**0 异议、0 必须数学修订、0 blocker、0 候选修补。**

本件仅为实际作者全文接收，增加 **0 张数学审票**。主稿、作者 freeze、最终审票及所有既有冻结对象保持原字节；它们各自历史时点的状态不回填。

## 1. 精确三个对象与实际阅读

完整前缀为 /workspace/scratch/8adc72944d9b/。

| 对象 | Bytes / LF / CR | SHA256 | Git blob |
| --- | ---: | --- | --- |
| cut-prior-hypercontractive-gram-transfer.md | 25,817 / 284 / 0 | 84cb6ac682a00daaacb08e546bf4737768e98fb9aa572a5efa6a3ad5c0e5f99e | ad0aabb1c5ceb48dc202ee14e9c67a9ff342c37d |
| cut-prior-hypercontractive-gram-transfer-author-freeze.json | 18,780 / 333 / 0 | 256328fa3d9da7c6f0025727a263892a9325c37fffded744d44137c143527e60 | 7b8d44d895a779a4ef19e266d67acb45e2b1c50e |
| cut-prior-hypercontractive-gram-transfer-review.md | 49,485 / 510 / 0 | 4e3e398279338581cdda78e3bed4b29eec3bfc776ab186dd75a9a8226bb73761 | 5679ac5099ad52ae1a4a1d4fc0529b7eaad2502c |

正式票交付后，本人先核五身份，再以 **1–170、171–340、341–510** 三次完整返回，首次全文读取该最终审票；全部无截断，完成不晚于 **2026-10-12T18:04:40.146096+00:00**。本接收没有把 PASS 消息、局部段落或审者阅读当成自己的全文阅读。

首次预读脚本曾因本人转录的审票 Git 期望字符串漏字符而报断言；按审者正式交付字符串改正这个本地检查后，三个对象五身份逐一吻合，时间为 **18:04:19.350160 UTC**。这没有改动任何文件，也不是候选修订或来源失配。

本人在 **18:04:56.472388 UTC** 重核 freeze 中 main、17 件直接来源、3 件保护对象，共 **21 个不同路径**；再核 freeze 自身与最终审票，共 **23 个不同既有对象，0 mismatch**。身份核验不冒称这 23 件都在本次重新全文阅读。来源正文读深仍按本人原 freeze 和实际历史记录；审者的不同读深则保持其最终票 §8 的原范围。

## 2. 全部条号与未编号证明的实际接受

| 范围 | 本人接受的准确内容 |
| --- | --- |
| CPH1–2；审票 §2.1–2.2 | 有限自由零场铁磁 prior，全部原源／率及完整观察空间谱界；适配不被用来丢弃无源观察块。原完整 sourced-plus-vacuum 分量保留两份外部 vacuum、正偶边、环、分支及重复根。原有序重复张量标签、一次 \(g_k\)、平方内均值和完整 \(T_0\) 保留；无活跃根只处理 raw 零，不归一化。 |
| CPH3–4；审票 §2.3 | 原常平方范数 signal 的一份实际输出，完整 posterior 和删除信号 density；重叠质量按两次计，原 \(p_t^{-3}\) 不变。full cut output 与 deleted-signal output 是不同辅助对象；\(t=0\) 用原 ratio 定义处理。 |
| CPH5–6；审票 §3 | DSS 全实场 truncated covariance 与正关联给 \(C_z\preceq\rho I\)，不声称 \(C_z\preceq A\)。完整有限 segment 积分与 entropy 变分给 \(\lvert E_\nu s-m_z\rvert^2\le2\rho D(\nu\Vert\mu_z)\)，允许任意 \(\nu\ll\mu_z\) 而不假定其为铁磁 prior。Chen–Eldan 的既有机制归属保留。 |
| CPH7；审票 §4.1 | 固定隐藏函数的 conditional-expectation martingale，实际过滤 innovation 与原独立 Brownian noise 的区别，常平方范数所给 quotient-generator 取消，梯度及 exponent entropy 的精确式。 |
| CPH8–9；审票 §4.2 | \(a(t)=p-(p-1)e^{-\rho(T-t)}\) 由初端 \(\alpha_p(T)\) 降到一，导数 \(a'=-\rho(p-a)\) 符号正确；空间 quadratic variation 和 moving-exponent 两项都保留。有限严格正函数的上下界支付实际 martingale、可微及期望交换。 |
| CPH10；审票 §4.3 | 原 hidden-spin input 到实际 observation output 的时间范数转移，包含不归一化 \(r\)、非负 \(r\) 的有限极限、\(p=1,T=0\) 端点及每个有限终时。没有改用 AC 固定 pair-density 的 Langevin semigroup。 |
| CPH11–12；审票 §5.1 | 全顶点 full cut prior、原内部耦合与每条无序 crossing edge 一次的 \(V_C\)；一侧翻转对称，正确的 reverse entropy、归一化 density 和全部 power moments。\(r_C^a\mu\) 可非铁磁，但论证不对它调用 DSS/FKG。 |
| CPH13；审票 §5.2 | 同一 signal 范数的 full cut output ratio 等于后验 \(E_{\mu_z}r_C\)，且 \(\ell_C=\zeta_C R_C\ge R_C\)。空 cut、全 cut 与零 interaction 均保留准确 ratio；全 cut 的 \(R_C\) 不被误设成恒一。 |
| CPH14–15；审票 §5.3 | \(p=4\) 时的 \(u_t=3(1-e^{-\rho t})\)、输入 moment 指数及同一输出 Cauchy–Schwarz。原 \(\Pi_0\) 的一次 Gram、完整根和全部组件重合仍保留。 |
| CPH16；审票 §5.3 | 在闭区间 \(0\le\rho t\le\log(3/2)\) 上用 \(\log\Xi_C(u)\le u\log\Xi_C(1)\)，准确得到 \(\kappa_\rho(t)=4u_t/(1+u_t)\)、端点二及首阶 \(12\rho t\)。没有因 \(q_\Sigma\) 未出现而自动支付该随机费用。 |
| CPH17；审票 §6.1–6.2 | 临界 \(J_{ij}=1/N,w_i=1,q_N=1/\chi_N\) 的原有限族；所有 deleted blocks 保留 \(1/N\) 与原率。normalized Ising partition 的 diagonal factors 完全抵消，得到真实 \(\Xi_C(1)\) 比。 |
| CPH18–19；审票 §6.3 | 原 critical partition 的 quartic 上界、整段 \(0\le m\le N/2\) 的有限区间积分下界、两侧对称及原 susceptibility 界。所得 \(\Xi_C(1)\le K\sqrt{1+S_C}\) 覆盖所有集合和尺寸，没有将 compact-window 渐近外推到大组件。 |
| CPH20；审票 §6.4 | 旧 CWS 真 \(Q_k\) 好窗的非对角 Gram gap 与点态上界支付 \(d_0\le D_N\)、\(g\le c_0\)；有限早期尺寸用原共同根正对角处理。\(T_0=4N\chi_ND_N\)，不是删掉归一化。 |
| CPH21–22；审票 §6.5 | 全原 Gram 律的 \(\Xi_C(1)\Xi_D(1)\) 二阶矩不超过 \(\mathcal M=4K^4c_0/d_0\)，独立性只在显式 \(Q_k\otimes Q_k\) 基础律上使用。原 reverse-entropy 指数费及 actual mass 在所给闭时间区间统一有界；小时间费用统一趋一。 |
| 全部未编号及整个 freeze | 有限正则性、零率与空／全 cut、实际源读深、形成历史和原问题范围均接受；不新增一般 \(\Pi_0\) payment、infinite law 或 moving tensor theorem。 |

## 3. 明确接收的主要实际量与常数

对任意有限非负固定隐藏函数 \(r\)、\(p>1,T\ge0\)，本人采用
\[
 E_{P_T}\big(E_{\mu_{O_T}}r\big)^p
 \le\big(E_\mu r^{\alpha_p(T)}\big)^{p/\alpha_p(T)},
 \qquad
 \alpha_p(T)=p-(p-1)e^{-\rho T}.
\]
\(r\) 不必为概率 density；用于 cut prior 时才取 \(r_C=d\nu_C/d\mu\)。这是真实原 input/output 范数不等式，没有替换 full prior、实际 posterior 或输出律。

令 \(I_C=D(\nu_C\Vert\mu)=\log\Xi_C(1)\)。精确原费用与其简化为
\[
 K_C(t)=
   [\Xi_C(1)^{u_t}\Xi_C(u_t)]^{2/(1+u_t)},\qquad
 \mathcal L(t)\le E_{\Pi_0}K_C(t)K_D(t)
 \le E_{\Pi_0}e^{\kappa_\rho(t)(I_C+I_D)}
\]
其中最后一项要求 \(0\le\rho t\le\log(3/2)\)。这里 CPH 的 \(K_C(t)\) 与旧 CIG 静态线性耦合费用 \(K_C\) 只是不同时稿的记号，各精确定义不相互替换。\(I_C\) 是 free-cut prior 相对原 prior 的 reverse relative entropy，不是原两块 mutual information，也不是无需支付的边界 bits。

在指定 critical Curie–Weiss 原族上，\(\rho=1\)，令辅助标量 \(Y_{C,D}=\Xi_C(1)\Xi_D(1)\ge1\)，避免与原源 observable \(X\) 混淆。本人接受
\[
 \sup_{N\ge2}E_{\Pi_0}Y_{C,D}^2\le\mathcal M<\infty,\qquad
 1\le E_{\Pi_0}e^{\kappa_1(t)(I_C+I_D)}
       \le\mathcal M^{\kappa_1(t)/2},
 \quad0\le t\le\log(3/2).
\]
该确定性上界同时上界原 actual \(\mathcal L_N(t)\)，但不把它误作 \(\mathcal L_N(t)\) 的下界。常数只对该准确有限族一致，既不是 sharp constant，也不是一般图常数。

## 4. 接收端点解释与不得扩张的范围

本人明确接受审票 §7 的澄清：**\(\kappa=2\) 时只已证明统一二阶／费用上界，不宣称 \(\{Y_{C,D}^2\}\) 一致可积。** 本人早先交付消息的 “all-size UI” 摘要不增加冻结 CPH21–22 没有写出的端点 UI。作者已在审查期间确认这一解释，且无需修改冻结正文。

每个固定 \(0<\kappa<2\) 的内点确有
\[
 E_{\Pi_0}\!\left[Y^\kappa
      \mathbf1_{\{Y^\kappa>H\}}\right]
 \le\mathcal M H^{1-2/\kappa}\longrightarrow0 .
\]
\(\kappa=0\) 恒一；\(t\downarrow0\) 时费用在所有 \(N\) 上统一趋一由上下界直接夹出，不需要端点 UI。没有固定正时间 \(N\to\infty\) 的期望极限结论，也没有宣称 actual \(\mathcal L_N(t)\to1\)。

旧 OGM19–20 对全部有限均匀耦合完全图已经给 \(0\le t\le1/16\) 的 actual 统一界 \(\exp[(3/16)(\log2-1/2)]\)。CPH 不重计“存在 complete-graph 小时间 actual 界”；本稿限定增量是新的 reverse-entropy 费用及对准确 critical \(J=1/N\) 族证明的较大闭时间区间，没有声称两个常数谁更 sharp。

旧 CWS 对同一 critical 族的 SCF soft fee 发散仍成立。两项费用是不同确定性函数和时间系数；支付本稿费用不反驳 SCF 的充分不等式，也不给普遍点态费用排序。GL22 森林实际 score 支付、MC moving \(H_C(h)\) 与初始 \(B_C\) 的区别，以及 general curl 未付范围，全部保留原归属。

原三维所选 full Gaussian、原 \(q=w_R/\lambda_R\)、规定无限自由态、全 source/current/observation passage 没有由 critical 完全图替代。本稿未支付一般原 \(\Pi_0\) entropy moment、原 moving tensor 或正非高斯振幅。完整 all-real-Schwartz、纯幂、全正实 mesh、OS/clustering 与完整共形协变的原目标仍 **OPEN**。同期另写的 OLC 是后继独立对象，不在 CPH 证明或本票内；其候选与审票不反向成为本稿前提。

## 5. 来源归属、交叉角色和真实历史

本人接受最终票 §8 的逐来源实际读深：全文、定向段、此前本人实际读取与仅五身份核准分别保留。审者没有为所有 OGM/SCF main 或完整旧 review 作本次全文重读；我不将自己的旧全文记录复制为审者的阅读，也不将 navigation helper 的五篇旧正文读取复制给任一人。RP/QTM、OGM、SCF/CWS、MC 和所有祖先都增加零张票。

审者本人直接读取的 Chen–Eldan v2 是其列明的 Definition 29／Fact 30／Lemma 31、§3.2.3／Proposition 39／Lemma 40 等必要段；DSS 是有限模型、Theorem 1.1、Corollary 1.3 及其微分证明。两人各自 primary-scope 记录彼此独立，不称全篇原始论文审计，不能把失败的截图请求算成视觉阅读，也不把有限 keyword 查重写成全库或全球优先权证明。CPH 的有限 entropy 与 observation 推导在主稿和本票中直接写出。

审者是 QTM/CGE 等旧源作者、CWS/BIP 审者；本人此前为 CGE 完整非作者审者。这些交叉关系如实披露。本张仍是一位**没有参与 CPH 形成**的指定非作者、非盲完整审票，不能称两人完全无关系或外部盲审。旧 helper locator、读深与路线去重没有成为本稿新公式或证明步骤。

审查沿已授权续程在 root 发生 stream 中断时分派；root 后来实际恢复并要求完成该审查。这两项时间事实同时保留。CPH freeze 时尚未交付的 CIG 审票在其后由真实 root 审者交付，本人已另行完成 CIG 实际接收；它仍不是 CPH 前提，本审者没有打开或哈希它。本记录不代写 root 对 CPH 的全文采用，不认证其 repo/remote 发布。

## 6. 最终保护与接收处置

本件是唯一新写入的 scratch 作者接收。原主稿、freeze、最终票、checkpoint、CIG 两件保护对象、17 件直接来源及其它 unit／repo／remote 均保持原字节。本次接收与记录未运行数学程序、CAS、枚举、quadrature 或 simulation；Python 仅用于文本、JSON 和文件五身份。

本记录写成后本人将实际全文自读，再核绑定既有对象，最终交付本件 bytes/LF/CR/SHA256/Git blob 与实际完成时间；这些后续动作在本句不提前冒称发生。**实际作者最终处置：接受完整 CPH PASS，0 异议、0 必改、0 blocker、0 候选修补；本接收增加 0 独审票。**

