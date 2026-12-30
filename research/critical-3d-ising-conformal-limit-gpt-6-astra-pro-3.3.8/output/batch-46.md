# Ising 3.3.8：第 46 批研究报告

## 本批推进与原题状态

本批把实际删图外部响应写成一个非负的有限边、有限时间积分，并证明在每个固定源和有限删边集下，对保留边与辅助时间作穷尽会恢复完整响应。积分的初始密度始终是原 full FK 在保留边上的实际限制密度；因此它保留上方配置的实际分布，而不是仅记录满足奇偶约束的最低修复成本。

从场论量看，已有 VB19 将四阶 Gaussian 缺损与原 source-pair 历史下的方差损失相连。本批提供的是该损失的一族单调增加的正下界：若以后能在原历史平均中对某个有限边、有限时间选择建立统一宏观正幅度，就能沿既有界获得正四阶缺损。目前没有证明那个幅度估计。

**完整原题仍 OPEN。** 固定常数与纯幂归一化、全实网格的唯一场极限、所有 Schwartz 混合矩、非高斯场、完整 OS／clustering、离对角光滑 Schwinger 函数与完整有限像 Möbius 协变均未由本批解决。本批时间是辅助 FK 重采样时间；它不等于物理尺度或 continuum dynamics。

主稿为 [HB1–HB26](../work/retained-fk-relaxation-response-batch-46.md)。[完整独立审查](../msg/review-retained-fk-relaxation-response-batch-46.md) 对所有编号和未编号论证给出 PASS、必修 0；数学作者已实际完整读回并接受，见[形成与实际接收](../msg/formation-retained-fk-relaxation-response-batch-46.md)。本报告记录这些已发生的事实，不提前填写本批远端提交。

## 1. 原分布与真正更新的坐标

固定有限连通最近邻图 \(E\) 与任意有限 \(\beta>0\)，或原三维临界完整立方晶格的 canonical free 态。令 \(K\subset E\) 有限、\(H=E\setminus K\)，所有顶点和非负可和源权重 \(w\) 都保留。记

\[
f=S_H(w),\quad V=\phi_E S_E(w),\quad
d_K=\frac{D_K}{Z_K},\qquad
D_K=\sum_{B\subset K}t^{|B|}I_{\partial B},
\quad Z_K=\phi_HD_K.
\]

这里 \(t=\tanh\beta\)、\(I_A\) 为每个下方 FK 簇含偶数个 \(A\) 标记的事件。既有 PM36／GR42 给出

\[
\psi_K=d_K\phi_H,
\qquad R_K(w)=\operatorname{Cov}_{\phi_H}(S_H(w),d_K),
\qquad 0\le R_K\le L_K\le V.
\]

\(\psi_K\) 是完整图 FK 的实际保留边限制。密度有界、递增、均值一；真正 vacuum 权重 \(q_K\) 已包含在这个密度里，不能再换成均匀标签或有利标签。

HB5 先证明 canonical infinite free 态的单边条件概率：边 \(e=\{u,v\}\) 的两个端点在 off-edge 配置已连接时为 \(p=1-e^{-2\beta}\)，否则为 \(t\)。证明由单调有限自由图逼近、有限连接见证、有界收敛及单调类完成。它使用实际 free 态的条件分布。

只对有限 \(J\subset H\) 的边设独立 rate-one Poisson 时钟，得到

\[
L_J=\sum_{e\in J}(P_e-I),\qquad P_s^J=e^{sL_J}.
\]

删掉的 \(K\) 始终不更新；图外无限多时钟无需构造。核保存 \(\phi_H\)、递增函数和随机序，且在 \(L^2(\phi_H)\) 自伴。实际演化分布为

\[
\psi_{K,J,s}=(P_s^Jd_K)\phi_H.
\]

## 2. 精确非负积分及全簇源质量

对保留边 \(e=\{u,v\}\)，令 \(C_u^e,C_v^e\) 为 off-edge 下方簇，\(M_w(C)=\sum_{x\in C}w_x\)。HB8–HB10 给出

\[
\begin{aligned}
\mathcal B_{K,J,T}(w)
&:=\psi_Kf-\psi_{K,J,T}f\\
&=2t(1-t)\sum_{e=\{u,v\}\in J}\int_0^T
\phi_H\!\left[
M_w(C_u^e)M_w(C_v^e)
1_{\{u\not\leftrightarrow v\ {\rm off}\ e\}}
\nabla_e(P_s^Jd_K)\right]ds.
\end{aligned}
\]

系数来自 rate-one 条件重采样的精确 Dirichlet 双线性式，没有额外二分之一。开边会合并两个不同簇，故可观测量梯度恰为两簇全源质量乘积的两倍。即使更新边靠近历史，簇质量仍包含任意远处的测试源；不能把它当作局部源质量。

因为 \(P_s^Jd_K\) 递增，每一被积项非负。对实际 \(\phi_H\) 下的事件或时间子集限制积分仍给下界，但事件的真实概率须保留。精确剩余项是

\[
R_K=\mathcal B_{K,J,T}
+\operatorname{Cov}_{\phi_H}(f,P_T^Jd_K),
\qquad 0\le\mathcal B_{K,J,T}\le R_K\le V.
\]

这说明有限参数证书不超过实际响应；它不把最低修复几何增量视为实际上方配置的完整分布。

## 3. 经典 censoring 的本模型应用

Peres–Winkler 的 [*Can extra updates delay mixing?*](https://arxiv.org/abs/1112.0603)（v1，Theorem 1.1 和 Section 2）是递增初始密度 censoring 的明确主源。主稿重复证明所需单比特论证，应用于这里的真实 FK 核与密度；不主张发明 censoring，也不采用该论文的混合速率结果。

若当前分布相对 \(\phi_H\) 有递增密度 \(g\)，一次条件更新降低它的随机序，因为对递增 \(a\)，

\[
\mu a-\mu P_ea
=\phi_H[\operatorname{Cov}(a,g\mid\text{off }e)]\ge0.
\]

公共后续核保存随机序。对有限更新序列逐次删除更新，再对 Poisson 边标签序列平均，得到

\[
\phi_H\preceq\psi_{K,J_2,T_2}
\preceq\psi_{K,J_1,T_1}\preceq\psi_K,
\qquad J_1\subset J_2,\quad T_1\le T_2.
\]

所以 \(\mathcal B\) 对空间边集和时间均单调增加。此结论属于边际分布与期望；单条 heat-bath 轨迹仍可开边或闭边。

## 4. 固定块时间误差与自由态空间穷尽

固定 \(m=|J|\ge1\)。在一个单位时间区间中，要求每个时钟恰响一次，且所有更新均匀变量都大于 \(p\)，其概率是

\[
\delta_m=[e^{-1}(1-p)]^m>0.
\]

这会让共享更新的任意两份块内状态在区间末同为全闭，从而耦合。HB15–HB17 证明固定 \(K,J\) 的时间误差

\[
0\le\mathcal B_{K,J,\infty}-\mathcal B_{K,J,T}
\le V_H\frac{(1+t)^{|K|}-1}{Z_K}
(1-\delta_m)^{\lfloor T\rfloor}.
\]

空 \(J\) 时两项均零。此式不能未经证明就历史平均：它有指数 \(K\) 因子，且 \(\delta_m\) 随块大小变小。本批没有建立查询数矩或可用的物理尺度混合率。

无限时间极限是既有静态条件协方差分解在这个具体动力核下的实现：

\[
\mathcal B_{K,J,\infty}
=\phi_H[\operatorname{Cov}(f,d_K\mid\mathcal G_J)],
\quad
R_K-\mathcal B_{K,J,\infty}
=\operatorname{Cov}_{\phi_H}
(\phi_H[f\mid\mathcal G_J],\phi_H[d_K\mid\mathcal G_J])\ge0.
\]

这里 \(\mathcal G_J\) 是 \(H\setminus J\) 坐标的 sigma 场。静态式本身已在 B26 的 BH26（信用 CF6–CF9）得到；本批不重复列作新成果。

HB18 对 countable locally finite 图的 canonical free FK 态证明远方坐标条件均值趋于常数：若 \(J_n\uparrow H\)，则对任何 \(a\in L^2(\phi_H)\)，

\[
\phi_H[a\mid\mathcal G_{J_n}]
\longrightarrow\phi_Ha\quad\text{in }L^2.
\]

先对递增柱函数利用条件边界配分的自由下界，再用自由图极限和递减闭子空间投影，最后以柱单项式线性张成及密度推广。证明不引入有限簇体积均值、infinite-volume heat-bath 遍历率或物理动力学。

由此得到完整实际响应的精确穷尽：

\[
R_K(w)=\sup_{J\subset H\ {\rm finite},\ T<\infty}
\mathcal B_{K,J,T}(w)
=\lim_{n\to\infty}\mathcal B_{K,J_n,n}(w).
\]

这里 \(K,w\) 固定；最后的 \(n\) 是辅助穷尽参数。

## 5. 统一源裁剪与解析校准

VB44 已证明

\[
\phi_E e^{sS_E(w)/V}\le(1-2s)^{-1/2},
\quad 0\le s<1/2,
\quad
\phi_E(S_E/V>u)\le\sqrt2e^{-u/4}.
\]

把观测量裁剪为 \(f_r=\min(f,rV)\)，HB21 在所有有限 \(K,J,T\) 与可和非负 \(w\) 上给出

\[
0\le\mathcal B_{K,J,T}-\mathcal B_{K,J,T}^{[r]}
\le V\min\{1,4\sqrt2e^{-r/4}\}.
\]

证明使用 \(f_r\) 和剩余正部的递增性、真正 full-state restriction，及对指数尾积分。它也通过时间／空间穷尽和历史平均。这里裁剪的是本核中的源可观测量，不是 PT16 的可预测停止操作；故本批不声称由此改善 PT 的不同停止误差。

有限最近邻矩形周界校准使用 \(K\) 为闭合边、\(H\) 为 \(L\) 边路径，只有前两个相邻顶点有单位源。若它们间的路径边 \(e_1\in J\)，则

\[
\mathcal B_{K,J,T}=(1-e^{-T})R_K;
\]

否则该值为零。这里 \(R_K=2(1-t)t^{L+1}/(1+t^{L+1})\)。这是精确的实际密度、速率和系数检验；响应本身随 \(L\) 衰减，未给出原完整临界晶格的宏观幅度。

## 6. 原历史积分与仍需支付的幅度

采用原来的

\[
\nu_w(x,y,h)=w_xw_yG_E(x,y)\pi_{x\to y}(h)/V.
\]

所有零查询保留，真正对角历史为空。既有 GR42／SP／HC 保证每个固定源下 \(K_h\) 几乎处处有限。选择有限 \(J(h)\subset E\setminus K_h\) 与有限 \(T(h)\ge0\) 必须先于 fresh FK 和更新随机变量；允许使用完整历史、确定源，或先条件独立种子。

HB24–HB25 给出

\[
0\le\mathbb E_{\nu_w}\mathcal B_{K_h,J(h),T(h)}(w)
\le\mathbb E_{\nu_w}R_{K_h}(w)\le V,
\]

以及对每个固定 \(w\) 的精确身份

\[
\mathbb E_{\nu_w}R_{K_h}(w)
=\lim_{n\to\infty}
\mathbb E_{\nu_w}\mathcal B_{K_h,J_n(h),n}(w).
\]

单调收敛和上界 \(V\) 足以通过历史积分，无需历史大小矩。若在 fresh FK 前选择 \(0\le z_h\le w\)，同一证明适用，并用 \(V_E(w)\) 作共同包络归一化。远方源簇可能触及近边；不能把 near edge 和 near test position 混同。

VB19 的既有任意源接口为

\[
\delta(w)=3V^2-\mu_E X_w^4
=3V\mathbb E_{\nu_w}L_{K_h}(w)+e(w),
\quad 0\le e(w)\le18F_*^2V.
\]

因此本批的有限参数证书满足

\[
\delta(w)/V^2
\ge\frac3V\mathbb E_{\nu_w}
\mathcal B_{K_h,J(h),T(h)}(w).
\]

对原 Gaussian 方差一源 \(w_N\)，上述不等式在每个实 \(N\ge4\) 成立。未来若证得右方对所有足够大实 \(N\) 一致严格正，则既有矩预算可把正四阶缺损传至标量弱极限。本批没有建立这个正下界。逐个固定源的穷尽也不提供把辅助参数 \(n\) 取作 \(N\) 或其规定幂的速率。

## 7. 完整独立审查与真实作者接收

数学作者是 root。新非作者审查者 review_resume 未形成、提供或修改 HB 论证；它对确切 528-LF 主稿和提交时 187-LF formation 全文读取后，重新审查 HB1–HB26、全部未编号证明、校准和来源／量词边界。

审查结论为 **PASS，必修 0，完整内部非作者票 1**。review_resume 的主稿读取为 1–270／271–528，formation187 单次全读，二身份检查后时点为 2026-10-13 00:59:41 UTC。其最终 387-LF 审查全文自读及三对象检查后时点按实际接收记录为 01:03:09 UTC。

root 随后实际单次完整读取 387-LF review，复核主稿、review、formation 身份后，于 **01:03:37 UTC** 接受全部审查结论。该接收由数学作者本人完成；整合者没有代替作者接受。

formation 保留原 187 LF／10,443 字节，追加真实接收 44 LF／2,383 字节。root 实际完整读完新增 44 行，验证原前缀精确保持及最终身份，时点为 **01:04:13 UTC**。这是旧 187 加新 44 的实际读范围，不冒称作者再次全读合并后的 231。主稿和 review 在审后未变。

| 对象 | LF／字节 | SHA-256 | Git blob |
|---|---:|---|---|
| HB 主稿 | 528／22470 | 08f868c4ad9ae4fdddb937884441876f2a386027c7855e330bd455680d2f6e60 | 7cf32c0e3fcda3488e6d8486ae4dbfad7bfbd453 |
| 完整 review | 387／22778 | a1ed7108dc1b6c6ff0e7580959ae02b14154fd6c9ea856547f2917fedac5e158 | 034fba5583f3e6afb522c12811a2c7324e1d2a91 |
| 最终 formation | 231／12826 | 7da9912dc347eea2ec6d769db386eac87804ff40e17ef805565bc17881de852a | 99a4dc265237fdbc0b9dfb5ef1f9a4c3a9a4f48a |

整合者 publication_resume 的新实际主稿阅读为完整 1–270／271–528，随后完整读取提交 formation187，检查后时点为 00:59:07 UTC。最终 review387 和最终 formation231 又各在单次无截断显示中实际完整读完；三对象身份和旧 187／新增 44 切片核验后时点为 **01:06:42 UTC**。整合者承担来源绑定、报告和发布，不增加数学审票。

## 8. 已用来源与未扩大的阅读范围

来源身份与 actor 各自的读取范围见[本批来源账](../input/batch-46-source-ledger.json)，必要的角色区分如下。

| 来源 | 数学作者实际读范围／责任 | 新审查者实际读范围 | 本批作用 |
|---|---|---|---|
| GR42 | coauthor；已完整读593并实际接收完整476审查 | 新完整1–300／301–593 | 真正限制密度、同图响应及原历史接口 |
| VB44 | 原作者；已完整读475并接收完整414审查 | 新完整1–260／261–475 | GHS／coloring 指数预算和既有任意源四阶接口 |
| PT16 | 106–304，旧时点不重造 | 新106–304再1–105，即完整1–304 | 已有离散揭示／停止预算信用，非本批新增 |
| B26／BH26 | 420–460 | 新420–460 | 已有正条件协方差分解，保留 CF 信用 |
| CT10 | 250–430 | 新250–430 | 区分已有 spin-parity 核，不引入其谱前提 |
| Peres–Winkler v1 | Theorem 1.1及Section 2；00:54:28 UTC后核对 | 独立取得v1并读相同定理和完整Section 2 | 经典递增密度 censoring 信用，无外部混合率 |

PM36 通过 GR42 作为实际密度来源，SP／HC proper-history 通过既有 GR 接口采用；GHS、SP／NI／PB 通过已读 VB 的明确来源边界采用。没有把这种采用改写为本批每个 actor 都新读了所有底层文件。整合者本批没有新增 primary 或 peer 正文阅读，也未重做初始十四 unit 普查。

Peres–Winkler 的确切主源是 arXiv:1112.0603v1。作者及 reviewer 的目标范围是 extraction 149–157 的 Theorem 1.1 和 403–605 的完整 Section 2，不是全 15 页。reviewer 记录了首次显式 v1 URL 请求失败、从 abstract 页实际 PDF 链接成功，另一个导航所见的较早 PDF 未替代 v1。来源版本和失败记录保留，不扩大来源读取或发明优先权。

主稿保留冻结时的 candidate／pending-review 状态文字作为形成历史；最终已通过的地位由后续完整 review 与真实作者接收决定。它们均未被整合者回写改造。

## 9. 上一实际提交与本批发布边界

上一自然批 B45 已真实发布于 [059e033e](https://github.com/TheorySwampland/ising-model/commit/059e033ed4edc88ef60543e76cf798532231ace4)，实际父 d9ea249ca01a28459682bcc92ef90f91e955cb2f，本 unit 子树 40cdd0f9c92269b88ad7ce801191e75636ef397e。旧 publisher 的发布验证为 **2026-10-12 20:59:58 UTC**，本地精确镜像提交 fa30628a19af85ff839de0fe5fd9e76cb91f5530，未推送 scaffold 历史。

[actual receipt45](../msg/publication-batch-45.json) 已由本次整合者完整读完 282 LF，再核身份：14,835 字节，SHA-256 4ad5b1771c1b5d370374f2a0ed97d8de0a1ad1ddaee742a4314364160ae7bfa7，Git blob 82e4fc747869d65b4803434b7072ab208ec32cda。它是 B45 发布后实际生成，随本批保存，不在它所记录的 B45 中。

本次只读恢复又 fresh 核验了 B44、B45 的不可变提交父、全部 root／research 外部项、每批精确 7 文件父差及各文件 payload 对应 Git blob；每批均完整保持 13 peer 子树。00:49:33 UTC 恢复核验观察 main 为 4a2fa9db8b57b2f19580f3bb1c9721cb17beb668，own tree 仍精确 B45。该旧观察不充作本批未来实际父。

计划 payload 为本 unit README、HB 主稿、完整 review、最终 formation231、本报告、来源账及 actual receipt45，共 7 个文件。本批实际提交、父、ref、完整正文／blob 回读及全树核验必须在执行后记录，当前报告不预填这些结果。发布将从新的实际远端父树精确增量建树，expected-parent 非强制更新，并核对全部 13 peer 与其他外部条目。

GitHub plugin 的本次恢复读取正常；没有可调用的 cache 清理能力，也没有执行或声称执行 cache 清理。正常并发 main 前进和 compare 路径上限不被写作权限或缓存故障。本批不含新 Forum 文件，不重复既有帖子。

所有数学检验为解析检查，无模拟、CAS、数值枚举或可执行定理检查器。Python 仅经 uv run 作身份、切片、格式、链接和发布管理核验。未读 AGENTS2 正文；其他 unit、共享文件和冻结前驱内容均未改动。对完整原题的已证范围仍严格限于本报告开头和第 6 节所述。

