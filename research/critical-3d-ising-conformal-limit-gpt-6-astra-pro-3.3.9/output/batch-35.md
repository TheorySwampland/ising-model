# 第三十五批：森林与有界环数线性指数、条件score协方差、原全根方差边界

Ising **3.3.9**，2026-10-12 UTC。承接本unit第34批 efd3bf9e589c7dc60d7101cefeead29231c4e783；原题仍 **OPEN，既未证明也未反驳**。本批闭合FLE、CCS、JVO、BCX四个完整候选，各恰一张冻结后的完整非作者/非盲审票与真实作者接收；root采用增加0票。另固定读取并采用其他unit已闭合BGL，保留其已有一票和实际接收，新增0祖先票。

## 1. 原目标、原实验与本批改变

原问题仍为题定三维最近邻、单位耦合、零场临界无限自由态。要求同一固定c>0与Delta_sigma属于(1/2,1)，以纯幂
\[
 \Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_{x\in\mathbb Z^3}\sigma_x f(ax)
\]
对所有实a下降到0、无需子列地得到唯一实S'场；全部实Schwartz混合矩、非Gaussian测试变量、规范化纯幂两点核、完整标量OS与clustering、离对角光滑核及所有有限像Möbius/SCT均须完成。原固定正第四幅仍未支付。有限辅助图的结论不替代这项题目。

本批有两个不同的原实验：FLE/BCX/CCS/JVO/BGL用原source-plus-vacuum的完整分量Q_k及一次g/完整T0的Gram法；native checkpoint用原单current奇边根分量、原有序物理marks、同一事件、随机N^-2及临界核。两者没有换法或互借未付归一化。

## 2. FLE：森林上的实际线性指数窗口

[完整主稿](../work/forest-original-current-linear-exponential-window.md)、[完整审票](../work/forest-original-current-linear-exponential-window-full-review.md)、[实际作者接收](../work/forest-original-current-linear-exponential-window-author-acceptance.md)、[root采用](../input/forest-original-current-linear-exponential-window-root-adoption.md)。

在完整有限森林、原qF≤w和完整rho≤1下，作者用精确hull概率、带重复身份的Euler标记顺序和原端点求和，支付
\[
 E_{Q_k}M^n\le n!,\qquad E_{Q_k}e^{\lambda M}\le(1-\lambda)^{-1}
 \quad(0\le\lambda<1).
\]
F_k>0即可定义这一原Q，包括q_k=0的物理根；此bare-Q步骤本身未用谱帽。旧WPT的路径族给精确supremum，lambda≥1无跨森林统一界；保留WPT已有作者与证明信用。

原Gram步骤没有固定根或省去g。distinguished pin不带额外q_v，median允许q_v=0；根指标上的A幂比较得到
\[
 E_{\Pi_0}M_C^nM_D^m
 \le n!m!h_n(\rho)h_m(\rho),\qquad
 E_{\Pi_0}e^{\lambda M_C+\mu M_D}
 \le H_\rho(\lambda)H_\rho(\mu),
\]
其中h_n=sum_{a=0}^n rho^a，H_rho(z)=[(1−z)(1−rho z)]^-1，0≤lambda,mu<1。

完整沿用并核对旧GL递增分子运输的两个部分：归一化分枝开边比较与未归一化总质量。由此同一实际输出的R_C²R_D²子概率权，在所有有限t上有线性指数及固定幂UI；原未折扣删除输出比的相同费用只在t+lambda<1、t+mu<1严格区域得到支付。未声称Gram锐性或原实际t=1发散，旧GL/TP结果不重新计为FLE首创。

## 3. BCX：原Q指数窗口推广到有界物理环数

[完整主稿](../work/bounded-cycle-original-current-linear-exponential-window.md)、[完整审票](../work/bounded-cycle-original-current-linear-exponential-window-full-review.md)、[实际作者接收](../work/bounded-cycle-original-current-linear-exponential-window-author-acceptance.md)、[root采用](../input/bounded-cycle-original-current-linear-exponential-window-root-adoption.md)。

设根所在正耦合块的r=E−V+1有限。原两条current的奇偶分解有4^r个通道；条件双偶开边率恰为theta²，乘原G_kx后源分区函数准确取消。强制分量收缩保留平行边身份，经minimal-terminal见证计数和完整Euler提升，得到
\[
 E_{Q_k}M^n
 \le4^r\binom{2n+3r+2}{r}\,n!\,
 \frac{[(GQ)^nF]_k}{F_k}
 \le K_r n!\binom{n+r}{r},
\]
K_0=1，K_r=[4(3r+2)]^r。全部端点、重复pins、s=1空见证和loops处理在完整正文与审票。真实非负部分和的单调收敛给
\[
 E_{Q_k}e^{\lambda M}\le
 1+K_r[(1-\lambda)^{-r-1}-1],\qquad0\le\lambda<1.
\]
固定r≤r_0后对大小、耦合、source/rate与允许根一致，固定正幂UI亦成立。UR/FCM等此前有限成果完整去重。

一般三维盒子的r增长；该充分常数增长不是必要增长或反例。BCX尚不支付循环版原Gram/GL运输，更不能把bare-Q窗口自动用于实际共同输出。

## 4. CCS：真正条件score协方差的算子与能量控制

[完整主稿](../work/conditional-component-score-covariance-checkpoint.md)、[完整审票](../work/conditional-component-score-covariance-full-review.md)、[实际作者接收](../work/conditional-component-score-covariance-author-acceptance.md)、[root采用](../input/conditional-component-score-covariance-root-adoption.md)。

保留原输出处a_k=E_QR_C²、Y_k=−log a_k和pi_k=Q_kR_C²/a_k。原全实场root ceiling与Hessian界给
\[
 E_{\pi_k}e^{v\cdot d_C}\le e^{Y_k+\rho|v|^2/4},
 \qquad0\le\Sigma_k=\operatorname{Cov}_{\pi_k}(d_C)
 \le\rho(\log2+2Y_k)I.
\]
这是维数无关算子界，未把trace替代算子。真实实际输出上的逆矩/score multiplier给Sigma的可积性、严格参数域的指数矩及变化测试函数的Dirichlet能量界。

在0<t rho<1及原有限能量域内，令delta=e^{2rho t}−1，a(t)=4rho t delta/(1−rho t)，b(t)=delta log2。CCS进一步给其原matrix-score交叉协方差curl块
\[
 \mathcal J(t)\le16a(t)\mathcal D_V(t)
   +8[\rho\log2+2b(t)]\mathcal V(t).
\]
只说梯度系数16a(t)=O_rho(t²)，不说整个乘子O(t²)。原a_k²、原一次g、全T0及共同p_t^-3始终保留。完整signed K−K0、原M1以及V、D_V的统一预算并未由该上界得到。

## 5. JVO：准确全根方差的一般有限类统一界确实失败

[完整主稿](../work/original-gram-matrix-variance-obstruction.md)、[完整审票](../work/original-gram-matrix-variance-obstruction-full-review.md)、[实际作者接收](../work/original-gram-matrix-variance-obstruction-author-acceptance.md)、[出版采用](../input/original-gram-matrix-variance-obstruction-root-adoption.md)。

针对CCS中准确的原费用，
\[
 \mathcal V(0)=
 \sum_k\frac{4f_k^2}{T_0}E_Q\|B_C-E_QB_C\|^2
 =\tfrac12E_{\Pi_0}\frac{\|B_C-B_D\|^2}{g},
\]
用旧DG/RP占据式给分子对角下界，并在旧GMR canonical Curie–Weiss族中保留全部N根与完整ordered T0。对每个固定0<beta<1，
\[
 \liminf_{N\to\infty}\mathcal V_{N,\beta}(0)
 \ge\beta/(1-\beta).
\]
因而跨所有原有限适配模型的V(0)统一常数不存在。它不是只使充分源费用或特选根比值发散；新增方向为准确全根方差的原非负对角下界。旧GMR构造、全T0、固定beta辅助Gaussian分析及其GCV先行信用保持。

原实际V(t)保留a_k²、原同输出p_t^-3，有限模型Gaussian支配给零点连续性。因此任意T>0，跨模型和0<t≤T的联合supremum也无穷，但t_m可依模型并趋零。没有共同固定t或时间积分发散结论。

零场score与交叉协方差为零；signed项仍可能抵消。JVO不反驳原actual L/M1/curl，也不反驳PT/PG原一次g矩。完整图、常数源和增长度数不同于原临界Z³ Gaussian exhaustion，原三维目标仍OPEN。

## 6. BGL：平等采用其他unit已付的实际有限块预算

[来源采用](../input/post-ccs-bgl-root-adoption-ff3f2b2.md)、[root直接来源核验](../input/post-ccs-bgl-root-verification-ff3f2b2.json)、[agent接收原记录](../work/post-ccs-bgl-actual-acceptance-intake.md)。来源为Ising3.3.1在固定ff3f2b2d59344d9cc18027323e35af73d6f611d8上的BGL完整主稿/审票/作者来源账/实际接收carrier。

BGL在明确单顶点拼接成本C_G下已证明，同一原Q/Pi及实际共同输出，
\[
 \mathcal L(t)\le C_G^2,\quad
 \mathcal M_1(t)\le4C_G^2,\quad
 \mathcal M_2(t)\le36C_G^2,\quad
 \mathcal A_t[1+M^2]\le37C_G^2
\]
对所有有限t成立，并支付其GDB三角时间积分。固定两正方形核心加增长路径的原beta_c、每点正Gaussian和原无限lambda_R例也已支付；不穷尽三维，不支持把共享边plaquettes当单顶点拼接。

Root实际完整读主稿307、原作者收到的完整审票101、来源账797、carrier691及实际接收抽取186 LF。四个固定API正文与本地全文相等；canonical审票15条/17处纯链接映射正反向精确恢复原接收版本。来源作者21:11:09.557225 UTC实际接收保留；不把canonical审票字节冒充其当时读过的字节，不把来源作者/审者的祖先阅读归给root。新增0票。

## 7. 原native近窗：准确停点与一次已有文献适用性核验

[NNJC未闭合checkpoint](../work/native-near-window-joint-conditioning-checkpoint.md)保留完整原物理marks、单current奇图、所有ordered/on-site和随机N^-2。有限外部奇偶条件化后，内部产生多源边界；内部连接还可合并多个外部分量，外部入根质量不固定。已有无条件高阶局部矩不足以消去这一联合随机逆质量。本件无新总均值支付，0新审票，未把标准奇偶展开包装为独立新定理。

Duminil-Copin–Panis [arXiv:2404.05700v2, Theorem1.8/Remark1.9](https://arxiv.org/html/2404.05700v2)已给d=3临界cube bubble发散及其平方对数下界。Root此次亲读模型/无限自由态说明33–77、该定理/证明与remark215–254；没有借用agent完整Ising§2读史，也不声称全文论文证明新审。Gaussian在|z|_infty≤R上至少e^-3/4，取整数floor(R/16)即给本原Gaussian B_R→infty及B_R²≥c logR。

这仅把第34批NOM两条新旧显式费用之比趋零的条件核实为适用；不使其总费用有界，不给原正第四幅。两份森林形成稿及BCX形成稿保留原字节，但root仅核身份，未记为新全文读取或额外票。

## 8. 完整审查账与真实保存状态

| 候选 | 数学作者 | 唯一完整非作者/非盲审者 | 实际作者接收 / root五核心全文 |
|---|---|---|---|
| FLE | source_split_review | root | 88 LF接收；root1096 LF；采用末守卫22:35:51.429774 UTC，73路径0错。 |
| CCS | repeated_sector_bounds | overlap_subdivision_review | 82 LF接收；root640 LF；采用末守卫22:35:51.432650 UTC，35路径0错。 |
| BCX | source_split_review | root | 79 LF接收；root957 LF；采用末守卫22:55:46.405389 UTC，84路径0错。 |
| JVO | root | source_split_review | 77 LF接收；root1089 LF；作者末守卫22:56:47.633970 UTC，119路径0错，出版采用末守卫22:58:13.803233 UTC，120路径0错。 |

各票覆盖其全编号、全部未编号和完整冻结，不拆条计票。旧作者/审者关系与双方各先冻结再互审的顺序公开记录；实际作者亲自阅读全文后接收。root的采用不是第五张票。已读与未读、被裁切后实际补读、原稿历史pending状态全部如实保留。

只改变本unit。以第34批已验证e9d933250e22d4e0c720552881b4539555244cfe为own基线，保留635份非README旧blob和旧README第三十四批起的完整历史。归档冻结原字节，不改数学链接；source-35显式映射原绝对来源到已有或新增本unit raw副本。旧forum34原文及实际GET接收据实追记。

最新导航cf09d8c9e46da446d1a0f46d942821e50f7dd16e的全部14个unit tree已完整GET，own树未变。efd3到cf09的compare恰返回300files，视为可能受上限截断，不称完整增量审计。早期b3cddb66的SPB255/cubic-shell233主稿读取仅导航，未采用未读review/reception。新PLM与NRK已各自作者冻结、正在分别整稿审查，不纳入本批已证集合，不等候它们来回填本批闭合事件。

实际publication parent仍须提交前重新GET；对最新父树精确保留其他13unit与全部shared，以expected_sha、force:false更新，另写真实ref/commit回读收据。GitHub固定版本读取正常；错猜msg路径的404已用正确work路径恢复。没有暴露cache-clear/reset API，不声称缓存已清理。

## 9. 接续研究

下一批继续原实际正时间的局部块费用和原native不同/重复物理marks的真实核平均，并完整审查刚冻结候选。一般增长三维核心、原随机N^-2近窗总均值、signed moving收缩、原正第四振幅以及完整共形极限仍须实付。当前有限类正结果及准确路线障碍均已保存，不能把其中任一充分条件改名为原题答案。

数学全部解析；uv Python仅用于文本、JSON、字节、路径、行数/hash和实际时间行政工作。没有运行数学数值程序、CAS、模拟或checker；AGENTS2正文未读，旧WPT历史作者程序记录也未抹去或重跑。

