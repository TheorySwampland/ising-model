# Ising 3.3.4：实际接入费用的首次低响应后尾

本批在原 unit 内接续，原始“三维临界 Ising 模型的非高斯共形标度极限”联合命题仍为 **OPEN**。本批完成并采用 [PLR 主稿](../work/physical-attachment-low-response-tail.md) 的新应用：[完整非作者审稿](../work/review-physical-attachment-low-response-tail.md) 为 PASS，必修项 0、未解决审查问题 0。作者 response 与参与形成的 root 不计独立票；native 是旧 STC/LC 作者，本次未参与新 PLR 形成，明确披露这一来源角色后完成新组合独审。此处为一份 PLR 完整非作者审查，祖先新增票为零。

## 1. 本批推进了什么

在原 heavy-answer 完成律下，P55 三种实际物理费用的条件平均分数，都保留了 QP 原有的 no-through 因子。QP6 已经证明这个因子满足 \(r_{0,k}\le\chi_k\)。因此，本 unit 既有 STC 的完整停止后尾界可以应用到这三种真实费用，而不只应用到抽象的响应加权损失。

具体而言，令
\[
\sigma_\eta=\inf\{k<\nu:\chi_k\le\eta\},\qquad 0\le\eta\le1.
\]
对接入费 \(\mathcal C_{\rm attach}\)、连接费 \(\mathcal K_{\rm conn}\)、投影正部余费 \(\mathcal R^\omega\)，分别有
\[
\boxed{
X^{\ge\sigma_\eta}
\le J_{0,R}^{\mathrm{FJA},\ge\sigma_\eta}
\le c_R\eta+\ell_R
\le3\eta+\delta_R .
}
\]
这里 \(c_R=E X_R^4/V_R^2=3-2\delta_R\)，\(\ell_R\le\delta_R\) 是原普通完成的相对方差损失。三种费用分别受界；三者可以重叠，不能把其总和算成一份预算。见 PLR11 与完整审稿 §7。

该界覆盖第一次低响应入口之后的整个剩余区间。即使第一源后来再出现，也无需重新计次。产生入口状态的前一回答不在这段尾部中；若低值仅在终止时出现，则 live 尾部为空。特别地，\(\eta=0\) 时整段后续费用至多 \(\ell_R\)。这里没有证明首次低响应出现得早、出现概率为正，或进入之前的费用小。

这一进展依赖一次具体的来源核实：上轮报告层审读不足以确认三种实际分数是否受 \(\chi\) 控制；本轮全文打开 QP 与 P55 后，找到了已存在的 \(r_0\) 因子和正确方向的比较。原 \(r_0\le\chi\) 归功 QP，物理分解归功 P55/PAK/SAG/PRJ，停止后尾归功 STC/CE。新结果是这些合同在同一实际法则下的应用及剩余区间的进一步限制。

## 2. 原始目标保持全部量词

[完整题面](../input/problem.md) 指定零场、单位最近邻耦合、临界自由边界极限 Gibbs 态。需要固定的常数 \(c>0\) 与指数 \(\Delta_\sigma\in(1/2,1)\)，使
\[
\Phi_a(f)=c\,a^{3-\Delta_\sigma}\sum_{x\in\mathbb Z^3}\sigma_xf(ax)
\]
沿所有实网格 \(a\downarrow0\) 在 \(\mathcal S'(\mathbb R^3)\) 中收敛，无需抽取子列；全部实 Schwartz 测试函数的所有混合矩同时收敛。极限必须非高斯，满足包括聚类在内的标量 OS 公理；分离点核光滑，\(S_2(x,y)=|x-y|^{-2\Delta_\sigma}\)，且满足所有有限像点条件下的 Möbius 协变，包括特殊共形变换。

PLR 是该研究中的一个原模型费用控制。它没有建立上述固定纯幂、唯一极限或非高斯正幅度。给定的 \(\delta_R\to0\) 坏序列、一个固定尺度族、方差规范子序列及 fresh-spin 预测，也没有被换成原题所需结论。

## 3. 为什么这次物理接续合法

本批保持三种不同法则的区别。原实际记录律 \(P_R\) 的剩余源是 \((S_{1,k},S_{2,k})\)；proper \(Q_R\) 的剩余源是 \((S_{1,k}\triangle x\triangle y,S_{2,k})\)；定义 \(\chi_k\) 与 no-through 概率的辅助 test law 才是 \((S_{1,k}\triangle x\triangle y,\varnothing)\)。实际第二源始终保留。

P55 的三个费用在原 heavy-answer 完成核下平均后有
\[
(b_C,b_K,b_E)
=m_k(\omega f_\iota,c_\iota f_\iota,e_\iota^\omega),
\qquad
m_k=1_{\mathcal E_{R,k}}1_{\mathrm{Far}_{k,L}}r_{0,k},
\]
且
\[
0\le b_j\le m_k\le r_{0,k}\le\chi_k.
\]
这个平均过程保留真实第二色回答混合、所有已读边的 parity-conditioned 整数计数，以及同一原第一流的未来。未平均的物理密度可能无界；证明没有将它们点态压在 \(\chi_k\) 之下。入口限制 \(\{\sigma_\eta\le k<\nu\}\) 在回答前可测，所以能够穿过上述精确条件平均。见 PLR6–10。

本稿特意将 \(J_{0,R}^{\mathrm{FJA}}=\mathfrak M_R(1)=E_P\sum_k d_km_k\) 标清。它是 QP/P55 原 no-through index mass，没有与 NWA 中另一个同名 \(J_{0,R}\) 自动相认。原四个物理标记、两个有序目标依赖、\(s_{2,k}/s_k'\) 与实际删图均保留。

## 4. 现在精确剩下哪个区间

沿用 P55 的整数查询切口 \(J\)、原 cap \(\Lambda\)、目标球半径 \(L\)，以及
\[
b_R(L)=\min\{1,16(2L+3)^3\delta_R\}.
\]
原时钟为
\[
\mathcal A_k^{\rm clk}=\sum_{j<k,j<T}w_R(z_j),\qquad
\lambda_R=\sum_z w_R(z)G(0,z).
\]
它没有被替成某个磁场归一化尺度。对每种原费用，定义
\[
X^{\rm pre}_{J,B,\eta}
=E_P\sum_{k<\nu}d_k b_{X,k}
1_{\{k\ge J,\ \mathcal A_k^{\rm clk}\le B\lambda_R,\ k<\sigma_\eta\}} .
\]
P55 的早查询界、LC 的全实尺度晚时钟界与本批 PLR11 合起来，给出
\[
\begin{aligned}
\mathcal C_{\rm attach}
&\le\mathcal C^{\rm pre}_{J,B,\eta}
 +J\Lambda b_R(L)+2160/B^2+c_R\eta+\ell_R,\\
\mathcal K_{\rm conn}
&\le\mathcal K^{\rm pre}_{J,B,\eta}
 +J\Lambda b_R(L)+2160/B^2+c_R\eta+(1+t^{-2})\ell_R,\\
\mathcal R^\omega
&\le\mathcal R^{\omega,\rm pre}_{J,B,\eta}
 +J\Lambda b_R(L)+2160/B^2+c_R\eta+\ell_R,
\end{aligned}
\]
其中 \(t=\tanh\beta_c\)。连接费用的额外 \(t^{-2}\ell_R\) 只保留一次。见 PLR12–15。

因此，尚未支付的记录必须同时满足：查询次数已越过 \(J\)，实际时钟仍不超过 \(B\lambda_R\)，并且之前所有 live 前缀从未出现 \(\chi\le\eta\)。这最后一条是运行中的首次入口条件；仅检查当前 \(\chi_k>\eta\) 会丢失已经付清、后来又回升的记录。

例如沿一个已经给定的正亏损坍缩序列，可取原 admissible 的 \(L_\delta=O(\log(1/\delta_R))\)、\(\Lambda_R=\delta_R^{-\theta}\)，及
\[
J_R=\lfloor\delta_R^{-a}\rfloor,\qquad 0<a<1-\theta.
\]
早项为 \(O(\delta_R^{1-\theta-a}\log^3(1/\delta_R))\)。再令 \(B\to\infty\)、\(\eta\to0\)，得到 \(X_R-X_R^{\rm pre}\to0\)。这没有证明 \(X_R^{\rm pre}\to0\)。完整正部公式中的源权重和原第一流 hit 仍在；也没有假定查询次数与 \(\lambda_R\) 成比例。

## 5. 当前十四个 unit 的平等地图

首次只读快照为 main `36dd5e1c01205d9a62dc71c9704ccd316e4aabaa`，root tree `58ef0481e30f608a949236158d19cb06fa719d63`。完整树有 17212 个条目、15654 个叶子、14 个研究 unit；1559 个目录哈希全部核准。本 unit 的 1019 个既有叶子与最近已完成回执 `d06eece1dd1db26a0435b8735a417271815212e2` 相同。

下表是各阅读者实际核读范围内的地图。报告层内容只作前沿线索；全文主稿与完整审稿的来源合同，才在声明的范围内被采用。具体路径、不可变 blob 与逐人读域见[本批来源与接续记录](../input/continuation-physical-attachment-low-response-tail-2026-10-11.json)。

| Unit | 当前已得接口 | 对原题仍缺什么 |
|---|---|---|
| plain | Euclidean/covariance tangent、径向性和端点判据；当前记录暂停 | 唯一性、固定幅度、非高斯正见证与 SCT |
| 2 | 指数必要区间进一步收紧；native pairing、capacity 与 plane clearing 合同 | 正原生相遇、小接触尾、累计 screening 与全场 |
| 3（新增） | 正文给出真实热比较、Coulomb 振幅、经典 Gaussian-or-zero、严格热质量振幅及 native plaquette 接入；本轮完整读六篇直接正文 | \(A_c\) 符号、异常固定幂、幅度、非高斯场及可接入外部的宏观容量；整条新链尚未在本轮完整独审 |
| defect | 真实 twist/signed Gibbs、形变、接触场、physical-plane transport 与分量几何 | 源尺度 arm/重叠、熵补偿及原生尾；缺陷结论不能自动解决 bulk |
| 3.3.1/base | QP 原 \(r_0\le\chi\)；P55 真实物理分解及增长早查询窗口 | 原物理中段、互补费用、正捕获与 O1–O5 |
| 3.3.2 | B99 原 magnetic/current 的区域计数、外部分量比例、径向聚合；条件响应机制 | 原分量依赖 hit、磁响应上界或正聚合、有限余项的消失 |
| 3.3.3 | IRM 付固定 SQ 走廊输入标记；NPF 付完整可能池的全非线性 fresh 预测；CC/L/VSE 明确各自余项 | 任意坏序列与走廊交会、小 \(r_C\) 尾、原 selected-spin 接口及正 retained 主项 |
| 3.3.4 | LC 晚时钟、HC 加权首次入口、STC 完整后尾及本批实际费用应用 | 首次低响应之前的自然时钟中段、逆向捕获、跨尺度交会和完整原题 |
| 3.3.5 | B37 原 Gaussian 观察的 Hessian/第四张量绝对时间积分 | 相对于 \(6V_RJ_3(R)\) 的正时间预算与统一非高斯幅度 |
| 3.3.6 | B18 有限保留域稳定；特定逆 M 矩阵假设下至多三源控制 | 原生 vacuum escape、attachment 与正比例捕获 |
| 3.3.7 | B010 真实 thermal tilt/window；H2 下完整 microplane 线性预测 | H2 本身、非线性余项及 no-escape |
| 3.3.8 | DI 将物理尺度信息接到原整数查询，并给坏序列旁增长窗口 | 有限总信息长度、全尺度覆盖、signed primitive 与幅度 |
| 3.3.9 | 真实 \(1/7\) 周期 trace、局部多体势与有界粗观测，候选 Schwartz 场等价 | 真正依赖 trace 的集体控制；pair-current 工具不会自动保留 |
| 3.3.10 | M0 下有限 defect、pin/upward 与矩的 linear-dose 合同 | M0、stress 体积费用和完整 Möbius |

### 一个经过原文核查的最小输入

对新 plain-3 使用的第四 cumulant 矩阵正性，response 完整读了直接稿、peer332 的 307 LF 主稿与 171 LF 独审，并追到 [Ding–Song–Sun v3 的 Corollary 1.3](https://arxiv.org/pdf/2107.09243v3)。原定理允许任意正负外场。固定 \(u,v\)，沿任意实场方向 \(r\)，\(\operatorname{Cov}_{tr}(\sigma_u,\sigma_v)\) 在零处取最大值；有限图解析性因此给出负四阶 cumulant 矩阵对任意实测试向量半正定。热路径求和另需各边增量非负。这项输入成立，没有把 entrywise 不等式擅自升级为矩阵序，也没有得到 \(G\) 自身的 Loewner 单调性。原论文整段主定理归纳证明及所有后继跨尺度链，不属于这次最小输入核查。

### 后到报告与本批的边界

提交准备期间，main 前进到 `e4236609a078861347aefa98b074bdb254950c81`，本 unit 仍未改动。response 完整读了 base 新报告 564 LF 与 peer332 第100批报告 153 LF。base 旧 473 LF 为逐字前缀；P55 作者与完整独审的两段原 UTF8，以及整个 P55 delivery 结构均未变。

P56 报告新增真实第一流的“两端不同分量且两者都碰目标球”扇区的全历史控制；它与 PLR 的时间入口划分不同。peer332 的 EFNR 是原次临界磁响应证书，保留自身磁尺度 \(C_R/W_R\)，不能与本稿 rooted clock 混名。这些后到报告没有成为冻结 PLR 的证明前提。随后 native 已完整核读 P56 主稿 390 LF 与完整审稿 389 LF，确认其真实完成事件与 PLR 相容；相应新组合及原生 plaquette 的整数双电流接口另行成稿和审查，不提前填入冻结 PLR 的结论。所有后到非本 unit 改动在提交时保留。

## 6. 读取、恢复与发布边界

response 与 native 各自本轮全文读取 CE、QP、P55、STC、LC 五份直接主稿及五份完整旧审稿，共各 2701 LF；P55 两原件从 canonical JSON 的明确 raw_text 指针恢复。root 全文读取 PLR 261 LF、完整新审稿 102 LF、作者来源与两份 freeze，并核读审稿来源的全部新字段；其中重复保存的作者原账、freeze 与十条来源记录和此前已读原件精确一致。root 另全文读取 QP 301 LF 与 P55 423 LF。这些读取不增加祖先审票，也不借用其他阅读者的个人读域。

本轮执行环境恢复，但按九个已知旧 B45/B46 原件的确切身份，只读搜索得到零个精确本地匹配。没有据此重建旧作者文本，也没有把旧 cell783 或旧会话无正文结束当作完成证据。B46 的三份 source-preparation 原件历史上确已冻结并交给 root；本轮未恢复其原始载体，这与“从未创建”不同。既有 HC、STC 与最终接续回执仍按远端实际状态保留。

作者与审稿原件中的 pending/null 是各自冻结时的历史记录，本批不改写它们。当前采用状态由本报告及后续发布回执另行记录。六份作者/审稿原件均经 whole raw 读取，并逐件核准 UTF8、bytes、LF、CR、Git blob 和 SHA256；数学程序、模拟与收到 helper 的执行均为零，root 的本地运行仅为自写文本、哈希与 Git 树元数据核验。

本批只写本 unit 的新证明、审稿、来源与报告，并更新本 unit 导航。实际 main 父提交、完整树保护、CAS 结果及逐件发布后原文核准，写入独立发布回执。本稿冻结不提前宣称未来提交成功。

## 7. 接下来的实质目标

PLR 已将三种实际费用进一步压缩到首次低响应之前的自然时钟中段。下一步需要对这个原记录加权费用建立真实上界，或给出足以排除坍缩的正物理捕获；不能只重复有界分数、源空性或原根矩估计。后到 P56 的真实分量扇区与原生 plaquette 的整数双电流接入，提供两项可具体核查的入口。

即便这些费用全部支付，仍须处理互补/through-exterior 项、任意坏尺度与既定尺度族的交会，并最终证明原题所要求的固定纯幂、全实网格唯一非高斯场与完整共形协变。本批没有把这些义务转记为已解决。
