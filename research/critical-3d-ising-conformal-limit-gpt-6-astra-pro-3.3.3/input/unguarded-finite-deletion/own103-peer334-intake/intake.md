# 同 unit 103 与 peer334 batch28 的固定版本只读接入

接入者 /root/new_unit_intake，2026-10-09 UTC；unit 仍为 Ising 3.3.3。此包是有界来源接入，**0 新独审票、0 数学程序**，没有修改任何研究稿、unit 或远端。UG 完整独审已经先行冻结；本接入未作为其证明前提，也没有读取尚未冻结的 DG。

固定 commit 为 a2987e7758971981e5e54d410fc81885e17b1cd6，实际 commit API 返回 true tree 为 5a8b6d9376fe6e0ec936f057ae774ae08b990cb9，parent 为 0afe8224e3f75770ee7a3dade2fef47bfcbbdc0b。此为 peer334 batch28 回执提交，不把它称为三份数学证明共同创作时点。此次新 GET 该 commit 并完整解析；树成员核对复用 root 的完整非截断 ck-payment-initial-parent.json，没有声称新抓全树。随后从这个 immutable ref 实际 GET 14 件原文，逐件核 UTF-8 字节数与 Git blob。来源索引保存原路径、URL、SHA256 和 LF。

## 1. 读取范围与实际对象

以下十件 Markdown 均完整读取，合计 2050 个不同源 LF；其中三主稿及三审稿为 1485 LF，报告/采用审计为 565 LF。正文读取、元数据和既有审稿票分开。

| 本包副本 | 原对象 / blob | 完整 LF | 实际用途 |
|---|---|---:|---|
| sources/own103-main.md | TIP source-distance 主稿，6c6ab5c53c642bec4abfe321f9b5ed14db27ece5 | 288 | TSD1–24 与全部 law、极限、角色说明 |
| sources/own103-review.md | 完整 TSD 审稿，cca0993266790f6cf59e6915bbbf2751df175a7c | 278 | 原冻结对象、独立角色、逐式限域 |
| sources/own103-report.md | 第103批报告，2d8dea084a318c724b840df26c41d208fa240802 | 175 | 同批采用和后出来源边界 |
| sources/own103-audit.md | 第103批来源审计，24fc1d45ea900b6d0c539736ef8143753552a0cd | 35 | 原串/规范导航映射和真实作者关系 |
| sources/HF-main.md | H-family canonical v2，74b1f8100a2167ac1cc0be1221b9be807fdcdbde | 214 | HS1–14 全文，固定 H 与校准范围 |
| sources/HF-review.md | 完整 HS v2 独审，4cd058890ae1cec5ce2213fc4cc21160cfc22dd8 | 148 | 版本、归属、量词和证明范围 |
| sources/JA-main.md | joint-prefix affinity，43d2fbb988a6fea33e01db1363fc5d45d3982687 | 330 | JPA1–20 全文，原联合法则与剩余总和 |
| sources/JA-review.md | 完整 JPA 独审，2f9dca2044a9835a64267b0e43679f58c19e810b | 227 | 原 law、平方根因子、临界限序 |
| sources/peer334-report.md | 第28批报告，521287908dd6c767c8924117b1df41bb41b1d75f | 308 | 汇总采用与 report-only 前沿 |
| sources/peer334-adoption.md | 第28批采用范围，551db2ddb0fa7ce04a6acd24dbc9949a703778ae | 47 | 主稿/审稿/历史版本的精确限域 |

HS 完整版本 JSON53 LF 与实际 diff22 LF 另完整读，属于 75 LF 版本材料。HS v1 211 LF 实际下载、hash 并用来重建 diff，**不称本轮新全文阅读**。TSD 原始档案的四对象全部字节核验并保存；其主286 LF与审276 LF由规范全文逆删导航后逐字相同，因而不再重复计算阅读行数。两个原 metadata212/1090 LF只提取身份和角色字段、保留完整原串，不称完整语义读完。

曾有两次聚合显示中段截断，已明确补读 HF-review135–148、JA-main1–28，以及 peer334-report105–230；这些补读只填全范围，不增加独立 LF。没有用未显示的中段冒称全文。诸稿作者/审者列出的 GW/DC/DS、RCF/TPC、KS/IH 等深层来源不是本次自己的新全文阅读。此包不重新审核这些整条祖先链。

## 2. 规范原稿与版本映射

TSD 规范主稿仅在 H1 后增加导航两 LF。实际删除 canonical LF3–4 后，与档案原作者主稿 23239 B /286 LF、blob 5f638596a6822393d8f2f9d4ee6995d0e6551b92、SHA256 4d23f60ba852831f57260786402e9082fc4db1240efd2de161bda84b3208e6eb 整串相同。规范审稿同样逆删 LF3–4 后，与原 35167 B /276 LF、blob fdb72e65d606a4731d6002a9743237ccdd587324、SHA256 9f963f729b3e4af1d5daf7c0e18102a4991e8dc6fcd08bfb4f4f815665abd1d4 完全相同。全部映射由本包 canonical-mapping.json 的直接字节结果记录。

四个原对象在 originals/ 中保留，原档案本身也保留。原稿“尚待独审”、审稿“内存组装”等历史状态没有被改成后出的采用状态；当前采用由原审稿及报告说明，各自身份并列。

HS canonical 与其 v2 冻结对象同 blob、同 SHA；v1 另存。用实际 v1、v2 重建 unified diff 与已发表22 LF diff 完全相同。改动为 DS 已有更强有界分支归属、实际 DS 阅读范围、贡献句收窄三处文字；没有改 HS1–14 或 gap/window/calibration 证明。JPA canonical 与完整审稿所列唯一作者冻结对象同一身份，无另一次作者数学修订。

TSD 作者为 review_native_initial_cost，完整非作者 reviewer 为 native_query_intake。后者是旧 TPC 作者，但原审稿明确未贡献 TSD 冻结前推导；前者的旧 TPC 审稿票仍只属于 TPC。HS 作者 audit_native，reviewer audit_response；root选题和要求 DS 归属，不是新证明作者。JPA 作者 audit_scale，reviewer audit_native；后者上游 N/AF/NC/NCS 作者角色保持披露。各名称中的 root 是相应工作流身份，不自动与本会话 root 合并。此次只读接入不新增以上任何票。

## 3. TSD 真正支付的是同一 TIP 观察中的完整 good KL

TSD 的原模型和完整 Gaussian 源与本研究目标相同，但其**第一色优先 TIP 策略**不同于 CP/CO/UG/JPA 的原同步 NS 策略。TIP 在第一 nominal source 非空时优先查询它，否则查询第二色；从而第一 nominal source 保持为空或一对。Q 仍用同一 nominal TIP 选择下一条边，不能改由移源后的实际四源驱动。

P 的两对初始 marks 独立原 \(\pi\)；Q 的四源密度为 \(w_aw_bw_xw_yg_G(ab\triangle xy)/(cV^2)\)。有限测度 \(N=cQ\) 的密度记 R，因此本会话 normalized Z 与之相差 c；条件于初始 marks 的历史 likelihood 还要除初始 \(\xi\)。相同 prior 不使不同策略的终末 record law 相同。

原 T 在 nominal 完成或下一删除分离 targets 时停止，分离答案不读。TSD 保持 TPC 的原 \(\nu_{\Lambda,\rho}\)：先检查 \(R_k>\Lambda\)，再检查 T，再检查 prospective covariance fraction 是否小于 rho。最后一次造成 likelihood crossing 的允许回答仍计费；会跌破 prospective covariance guard 的下一答案本来不读。它不是 UG 的无协方差 guard 观察。

在整个 queried component \(C_k\) 上，nominal 第一源为空或 \(\{u,z\}\)，其源距离为查询前剩余图的 \(\operatorname{dist}_{C_k}(u,z)\)，空源为0。它不是欧氏距离、下一边删后的 detour 或移源四标记的距离。SFN/RCF 的原有限 minor，加 TIP 自己的 prefix 密度和原 loss telescope，给 \(cE_Q\sum I_ks_k^2|q-p|\le l\le\delta\)。取整个分量作为 core，branch ratio 精确为1；不付一个人为的 \(\Lambda/\rho\) 代价。

GKS 的有限 joining path 给 \(s_k\ge t^{d_k^{src}}\)。对于实际 secant \(\alpha_k=\min\{2\ell_k\log(1/t),C(p_k)\}\)，整个单步 KL \(h_k\le\alpha_k|q-p|\)。因此在同一个原 \(\nu\) 上：
\[
I_{\rm good}:=E_Q1_A\sum 1_{\{\alpha\le K,\ d^{src}\le L\}}h_k
\le Kt^{-2L}l/c.
\]
这是完整实际 KL，而非只有 determinant 或辅助通道。空第一源时第二色仍可能查询；这部分用 s=1 支付，不能先断言其 KL 为零。

在同一个固定 H 常数的 \(\delta_R\to0\) 分支，固定 \(0<\theta,\rho<1\)、\(0<a<\theta/[2\log(1/t)]\)，取
\[
\Lambda_R=\delta_R^{-\theta},\quad K_R=\delta_R^{-(1-\theta)},\quad
L_R=\lfloor a\log(1/\delta_R)\rfloor.
\]
则 \(I_{\rm good}\le\delta_R^{\theta-2a\log(1/t)}/c\to0\)。对 retained separation-response 初始质量 \(\eta_{A_R}\ge\eta_0>0\)，其原 crossing mass \(n_A\) 和初始 H 矩给 \(I_{\rm long}+I_{\rm tail}\ge(2\theta\eta_A/3)\log(1/\delta_R)-O(1)\)，所有 c 和初始熵扣除仍保留。

整分量 core 的 branch 为零。long 类 canonical allowance 另付 \(Kt^{-2}l/c\)，因此相同必要对数成本留在 **long-source true core + 全部 \(\alpha>K\) tail**。高系数必须同时满足 \(\ell>K/[2\log(1/t)]\) 与 \(\min(p,1-p)<e^{-K/2}\)。这两个是条件，不是其概率、发生次数或平均费用上界。初始 diffuse pair 本来就可能是 long source；没有证明 short 类捕获所需成本。

TSD 有限固定 R 论证不依赖 total entropy 预先可积；这不构成真实 guarded TIP 无限熵例子。它只在非负分解中扣除有限项，不减两个无穷。报告提到后的 GI/TIP 兼容推导只是另卡作者侧、未作为 TSD 新独审结果采用；此接入没有改写这一边界。

## 4. HS 改的是固定 H 接口，不是所有 SQ 都变全实

HS2 的 \(\mathcal H_A\) 是满足 SL-H、IM-H、PR-H 两区原 covariance 包络的**最大**尺度集合，A 为一个固定有限常数。仅依赖该包络的定理可以在 \(\mathcal H_A\) 采用；不能令 \(A=A_R\to\infty\) 后仍保留先验矩、初始 affinity、固定 flags 或 RA 的旧常数。HS 没有把其他有额外 record/profile 要求的结论改成只依赖 H。

新显式 thickening 为 \(R\in\mathcal H_A,\ B^{-1}R\le S\le BR\Rightarrow S\in\mathcal H_{2^{3/2}AB^3}\)，B 固定。它使用原 \(\lambda_R\le\lambda_{bR}\le b^3\lambda_R\)，内区、跨边界区和外区分别估计，含实 R 与原点。增长的 B 不是无代价的。

旧积分记录 \(J_n/\sqrt n\)、轴振幅 SQ 和别的 susceptibility record 是不同列表；它们满足某些共同包络不意味着列表相等。若实际 \(J_n/\sqrt n\) 有界，则旧 RC 加 fixed-ratio extension 给全部大实半径的固定 H；更强的两侧 \(G(z)\asymp(1+|z|)^{-3/2}\)、全实 Gaussian normalization 与条件 \(c/\log^3R\) Binder floor 已由 peer335 DS 给出。HS v2 明确归还该成果。实际模型是否属于有界分支仍未证；这个可趋零的 Binder floor 不是正固定幅度。

已付 scalar deficit transfer 归 peer335 GW：反向 \(\delta_r\le C_7(R/r)^7\delta_R\)，正向 \(\delta_{bR}\le64\delta_R^{1/(2b^2-1)}\)。对坏序列 \(R_n,\delta_{R_n}\to0\)，L为 \(\log(1/\delta_{R_n})\)，足够的是在一个固定 \(\mathcal H_A\) 找到发散的 \(s_n\)，前侧满足 \(L_n-7\log(R_n/s_n)\to\infty\)，后侧满足 \(L_n(R_n/s_n)^2\to\infty\)。HS8 将其写成 GW 已付充分窗口。该交会在无界分支仍未证；只搬标量亏损，不运输异尺度 current laws。

HS11–14 对 DC 修订谱校准的新贡献是：即使用最大 \(\mathcal H_A\)，每个固定 A 仍有大空窗，并可在先固定 A 后选择单独标量 mask，使 H 上标量为正、坏尺度却趋零且避开充分窗口。它不是 Ising covariance/四阶 cumulant 联合实现；其 Gaussian 实现的真四累积量为0，构造的非零 scalar 是另一个对象。没有实际 DLR/current/有限域近临界族，也没有一个 mask 同时适配全部 A 的结论。

因此 HS 对本 unit 的实际提醒是：PR/initial entropy 等纯 H 输入可用最大固定 H_A；QT/plane 原 SQ 结论仍要逐项检查其真实前提。TSD 明确其旧 SQ 是 H 的一个已证子族，未证明任意塌缩子序列与它相交。UG 则固定 R 的路径/高斯界本来不需 H，HS 没有为其无权尺度费用增加支付。

## 5. JPA 是原 NS 联合振幅精确式，剩余平均仍在

JPA 在原同步 NS 的合法 marked-prefix tree 使用 P 和 proper first-shift Q，原 source、第二 residual source、targets、停时 T 和 masks 都保留。它不是 TIP，也不是 HG 的第二色 shift、response-selected K/m 或 CP 的 killed reference。有限图先精确求和整数 current 奇偶的 cosh/sinh 因子；没有截断 current counts。

记 \(\mathfrak a_k=cQ/P\)、\(\mathcal R_\omega=\prod_{i<k}t^{\xi_{1,i}+\xi_{2,i}}/(1+t\gamma_i)^2\)。原 generating prior 先与 initial current normalizer 相消后，仍留下第二源、原 target covariance 和两个 vacuum 归一化。非桥一步，令 \(N=a+tb,N'=a'+tb',N_2=A+tB,d=1+t\gamma\)，非负 Gram 差 \(\mathcal F=\sqrt{NN'}-\sqrt{aa'}-t\sqrt{bb'}\)。JPA10 为
\[
P[\mathbf u,\omega]\sqrt{\mathfrak a_k}\,h_{1,k}^2
=\frac{2w_aw_bw_xw_y\sqrt{G_0(x,y)}}{V^2}
\frac{\mathcal R_\omega N_2}{d^2}\mathcal F.
\]
第一源分母在**整个联合 affinity node 贡献**中相消；不意味着条件 h、likelihood 或线性 variation 都无分母。NC 的线性式仍留下 \(N_2/N\)。\(\mathcal R_\omega\) 单独不是节点概率，不能删源因子后假设参考 exposure 有界。查询分量之外的 \(u_1u_2\)、第二色 \(N_2\)、原 \(\sqrt{G_0(x,y)}\) 全保留。

有限 deleted component 的 SFN 辅助总流给 signed minor \(C(\vartheta_+-\vartheta_-)\)，其中 \(C=g(uv\triangle xy)-g(uv)g(xy)\)，两可行性在连接失败事件上互斥，和至多1。JPA17 保留其差的平方而非粗放大到1；但未证明其原 annealed 平均小。辅助 currents 每个 deleted component 另建，不能当原 NS conditional law；无限 auxiliary connectivity 没有新定理，主式只需 fixed-source spin-polynomial limits。

其实际临界限序为固定 marks/有限 prefix，固定 R 与 horizon n 去完整 Gaussian mark tail，最后在真正 proper P/Q 上令 n增长。每层 marked square-root tail 为 \(2n\sqrt c\sqrt{P_0(A)Q_0(A)}\)，平方根 likelihood 尾 ≤c/K 给 AF 原 telescope。结果只是 \(\mathcal H^\sigma_{1,m}\le2\sqrt c\)，无有限平均寿命要求；不证明 NC/CP killed reference 终末质量1。

JPA20 希望真实联合节点和 ≤\((C/2)V^2l\)，从而 affinity ≤Cl；它在主稿、review、report 均明确是**未证**。点态 square-root drop 不能只靠一阶普通损失 telescope 累加，仍需 reference exposure 或真实联合 cancellation。IF 初始矩不能代替 cost-selected later history 的逆源矩。此稿给有用的新精确表达，不给一个新的已付非空 core 子类。

## 6. 对正在接续的原目标意味着什么

| 结果 | 已付更新 | 不可移除的条件或剩余量 |
|---|---|---|
| TSD | TIP 同 \(\nu\) 的短 nominal source/低系数完整 KL 趋零；long canonical 也付 | 第一色优先策略；原 prospective guard；long true core + 全系数 tail 的真实平均上界仍缺 |
| HS v2 | 共同 H 包络 fixed-ratio thickening；最大 H 族校准；有界分支接口归属澄清 | 任意坏尺度的固定 H 交会或 all-real initial-law 替代未付；不把所有 SQ 列表合并 |
| JPA | 原 NS 完整联合前缀 affinity 的精确相消及 feasibility asymmetry | 原第二色、target、外部 source、prefix exposure 仍在；JPA20 不因恒等式成立而成立 |
| 本批前已冻 UG | 任意固定正 extra discount 付 actual deleted-target KL secant，含允许末次 lowcov 回答 | 仍带 \(s_B^2e^{-\epsilon C^B}\) 或 \(w^{2/3}e^{-(2/3+\epsilon)C^B}\)，且高斯粗界有 \(R^5\) |

这三份新来源没有把 UG 的 inverse-discount、CP 的 core 费用或 KR/CO 原参考到 Q 的换权支付掉；也不能把 TIP 的一对 nominal source 不变量拷给 NS。可以在后续真正证明中研究相同法则上的联合振幅/剩余费用，但不能在本接入里把一个建议作为新定理。

此次没有重新打开全仓数学审查，没有把所有报告所指新底稿认作全文已读。旧 source-card 内的候选状态、后出主稿的采用状态、作者与审稿角色均保留历史层级。原固定纯幂、全实 mesh 唯一场及全部 Schwartz 混合矩、同一非高斯性、OS/聚类、分离点光滑相关及完整 Möbius/SCT 协变仍 OPEN。

## 7. 执行及可复核范围

实际新网络动作只有1次 immutable commit GET与14次固定 ref raw GET；未跟进浮动 main、未修改远端。只用本地 uv-run Python 处理 JSON、UTF-8/LF/SHA/Git blob、规范导航逆映射和 text diff。没有执行收到的 helper、数学 checker、枚举、模拟或计算程序。读取带历史执行记录的审稿，不等于重跑那些检查。

所有 source 原串保留；新包只含本次下载、原稿映射、语义接入、read-scope 和 freeze。原 UG 审稿、所有旧作者包以及仓库无修改。本接入可供下一个自然批次引用，不构成对三稿再加独审票。
